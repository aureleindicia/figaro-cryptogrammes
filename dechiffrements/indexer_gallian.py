"""Transforme le fac-similé Gallian (1874) en index OCR par groupe de lettres."""

import argparse
import csv
import io
import os
import re
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from string import ascii_lowercase
from zipfile import ZipFile

from PIL import Image


def numero(groupe):
    a, b, c = map(ascii_lowercase.index, groupe)
    return (a * 26 + b) * 26 + c


def lettres(rang):
    d, c = divmod(rang, 26)
    a, b = divmod(d, 26)
    return ''.join(ascii_lowercase[i] for i in (a, b, c))


def lancer_ocr(contenu, tessdata):
    with Image.open(io.BytesIO(contenu)) as scan:
        image = scan.convert('L').resize((scan.width * 3, scan.height * 3), Image.Resampling.LANCZOS)
    source = io.BytesIO()
    image.save(source, format='PNG')
    commande = ['tesseract', 'stdin', 'stdout', '-l', 'fra', '--psm', '6',
                '-c', 'load_system_dawg=0', '-c', 'load_freq_dawg=0', 'tsv']
    if tessdata:
        commande[1:1] = ['--tessdata-dir', str(tessdata)]
    resultat = subprocess.run(commande, input=source.getvalue(), capture_output=True,
                              env=dict(os.environ, OMP_THREAD_LIMIT='1'), check=True)
    return resultat.stdout.decode('utf-8')


def lire_ocr(tsv):
    for ligne in csv.DictReader(io.StringIO(tsv), delimiter='\t', quoting=csv.QUOTE_NONE):
        texte = (ligne.get('text') or '').strip()
        if ligne['level'] == '5' and texte:
            yield (int(ligne['left']) / 3, int(ligne['top']) / 3,
                   int(ligne['width']) / 3, texte)


def ancres_colonne(mots, debut_x, fin_x):
    candidats = [(x, y, numero(texte), texte) for x, y, largeur, texte in mots
                 if debut_x <= x <= fin_x and 71 <= y <= 849 and 9 <= largeur <= 31
                 and re.fullmatch('[a-z]{3}', texte)]
    meilleur = []
    for x0, y0, rang0, _ in candidats:
        voisins = [a for a in candidats if abs(a[0] - x0) <= 5]
        suivants = [a for a in voisins if 4 <= a[2] - rang0 <= 51 and a[1] > y0]
        for _, y1, rang1, _ in suivants:
            pas = (y1 - y0) / (rang1 - rang0)
            if not 13 <= pas <= 26:
                continue
            alignes = [a for a in voisins if abs(a[1] - y0 - pas * (a[2] - rang0)) <= 5]
            if len(alignes) > len(meilleur):
                meilleur = alignes
    if len(meilleur) < 4:
        return []
    ancres = sorted(meilleur, key=lambda a: a[1])
    x_min, x_max = min(a[0] for a in ancres) - 4, max(a[0] for a in ancres) + 5
    voisins = sorted((a for a in candidats if x_min <= a[0] <= x_max), key=lambda a: a[1])
    # Les en-têtes, les lignes inclinées et les locutions sur plusieurs lignes
    # interrompent parfois la progression régulière des rangs.
    for ancre in voisins:
        _, y, rang, _ = ancre
        precedent = next((a for a in reversed(ancres) if a[1] <= y), None)
        suivant = next((a for a in ancres if a[1] >= y), None)
        relations = [(y - precedent[1], rang - precedent[2])] if precedent else []
        if suivant:
            relations.append((suivant[1] - y, suivant[2] - rang))
        if all(0 < dr <= 52 and 13 * dr - 4 < dy < 52 * dr + 7 for dy, dr in relations):
            ancres.append(ancre)
            ancres.sort(key=lambda a: a[1])
    return ancres


def valeurs_ligne(mots, x, y, borne_x):
    return ' '.join(texte for mot_x, mot_y, _, texte in mots
                    if x + 23 < mot_x < borne_x and abs(mot_y - y) <= 6
                    and re.search(r'\w', texte))


def extraire(tsv, folio):
    mots = sorted(lire_ocr(tsv))
    for debut_x, fin_x, borne_x in ((39, 123, 253), (255, 347, 545)):
        ancres = ancres_colonne(mots, debut_x, fin_x)
        if not ancres:
            continue
        x_min, x_max = min(a[0] for a in ancres) - 3, max(a[0] for a in ancres) + 7
        lignes = [(rang, x, y, texte, 'ocr') for x, y, rang, texte in ancres]
        # Entre deux ancres, retrouver aussi les groupes dont l'OCR a mal lu une lettre.
        for (x, y, rang, _), (_, fin_y, fin_rang, _) in zip(ancres, ancres[1:]):
            if not 2 <= fin_rang - rang <= 6:
                continue
            pas = (fin_y - y) / (fin_rang - rang)
            if not 14 <= pas <= 19:
                continue
            for intermediaire in range(rang + 1, fin_rang):
                estime = y + pas * (intermediaire - rang)
                groupe = [(abs(mot_y - estime), mot_x, mot_y, texte)
                          for mot_x, mot_y, largeur, texte in mots
                          if x_min <= mot_x <= x_max and abs(mot_y - estime) <= 5
                          and 9 <= largeur <= 38]
                if groupe:
                    _, mot_x, mot_y, texte = min(groupe)
                    lignes.append((intermediaire, mot_x, mot_y, texte, 'rang'))
        for rang, x, y, lu, methode in lignes:
            sens = valeurs_ligne(mots, x, y, borne_x)
            if sens:
                yield lettres(rang), folio, round(x), round(y), lu, methode, sens


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, help='Gallian-1874-facsimiles.zip')
    parser.add_argument('sortie', type=Path)
    parser.add_argument('--cache', type=Path)
    parser.add_argument('--tessdata-dir', type=Path)
    args = parser.parse_args()
    index = defaultdict(list)
    if args.cache:
        args.cache.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.archive) as archive:
        manifeste = archive.read('manifest.tsv').decode('utf-8')
        # À partir du folio 203, les groupes sont laissés en blanc.
        pages = [ligne for ligne in csv.DictReader(io.StringIO(manifeste), delimiter='\t')
                 if re.fullmatch(r'PA\d+', ligne['folio']) and int(ligne['folio'][2:]) <= 202]

        def traiter(page):
            folio = page['folio']
            cache = args.cache / f'{folio}.tsv' if args.cache else None
            if cache is not None and cache.exists():
                tsv = cache.read_text(encoding='utf-8')
            else:
                tsv = lancer_ocr(archive.read(page['fichier']), args.tessdata_dir)
                if cache is not None:
                    cache.write_text(tsv, encoding='utf-8')
            return list(extraire(tsv, folio))

        with ThreadPoolExecutor(max_workers=4) as pool:
            for entrees in pool.map(traiter, pages):
                for entree in entrees:
                    index[entree[0]].append(entree)
    with args.sortie.open('w', encoding='utf-8', newline='') as fichier:
        ecrire = csv.writer(fichier, delimiter='\t', lineterminator='\n').writerow
        ecrire(['groupe', 'folio', 'x', 'y', 'groupe_ocr', 'methode', 'definition_ocr'])
        for _, entrees in sorted(index.items()):
            if len(entrees) == 1:
                ecrire(entrees[0])
    print(f'{sum(len(v) == 1 for v in index.values())} groupes indexés sans collision')


if __name__ == '__main__':
    main()
