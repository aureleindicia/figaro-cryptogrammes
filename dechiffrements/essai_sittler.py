"""Compare les sept annonces aux index OCR des éditions locales de Sittler."""
import csv
import json
import math
import re
from collections import Counter
from itertools import permutations
from zipfile import ZipFile

from criblage import norm
from verifier import DONNEES, HERE

EDITION_1879 = (
    {"PT1": 43, "RA2-PA49": 76, "RA3-PA49": 84, "RA4-PA49": 92,
     "RA4-PT1": 0, "RA4-PT2": 1, "RA5-PT1": 19, "PA99-IA2": 30, "PA99-IA8": 34},
    (("PA", 42, 49, -7), ("PA", 91, 99, -71), ("RA1-PA", 17, 48, 27),
     ("RA2-PA", 42, 48, 35), ("RA3-PA", 42, 48, 43),
     ("RA4-PA", 42, 48, 51), ("RA5-PA", 33, 49, 69)),
)
EDITION_1889 = (
    {"PA84": 42, "RA2-PA49": 59, "RA3-PA49": 67, "RA3-PA48-IA1": 75},
    (("PA", 76, 83, 58), ("PA", 91, 99, 34), ("PA", 109, 114, 34),
     ("RA2-PA", 42, 48, 18), ("RA3-PA", 42, 48, 26), ("RA3-PA", 58, 99, 18),
     ("RA3-PT", 1, 7, 17)),
)


def numero_manuscrit(folio, reperes, plages):
    if folio in reperes:
        return reperes[folio]
    for prefixe, premier, dernier, decalage in plages:
        match = re.fullmatch(prefixe + r"(\d+)", folio)
        if match and premier <= int(match[1]) <= dernier:
            return (int(match[1]) + decalage) % 100
    return None


def indexer_edition(annee, pagination):
    archive = DONNEES.parent / "sources/bibliographie/codes" / f"Sittler-{annee}-facsimiles.zip"
    with ZipFile(archive) as fichier:
        pages = sorted(map(json.loads, fichier.read("ocr-index.jsonl").splitlines()),
                       key=lambda page: page["id"])
    resultat = {}
    for page in pages:
        cellules = page["cellules"]
        folio = page["id"].split("-", 1)[1]
        numero = numero_manuscrit(folio, *pagination)
        if numero is not None and len(cellules) >= 50 and len(cellules) > len(resultat.get(numero, {})):
            resultat[numero] = {int(ligne): texte for ligne, texte in cellules.items()}
    return resultat


def charger_groupes():
    with (HERE / "preuves/groupes-quatre-chiffres.tsv").open(encoding="utf8", newline="") as fichier:
        annonces = list(csv.DictReader(fichier, delimiter="\t"))
    resultat = []
    for annonce in annonces:
        texte = annonce["chiffre"].replace("938126 / 011584e", "938126011584e")
        suites = re.findall(r"(?<![\d?])[0-9]{4,}(?![\d?])", texte)
        resultat.append([groupe for suite in suites if len(suite) % 4 == 0
                         for groupe in re.findall(r".{4}", suite)])
    return resultat


def charger_frequences():
    mots = Counter()
    paires = Counter()
    with (DONNEES / "annonces.jsonl").open(encoding="utf8") as fichier:
        for annonce in map(json.loads, fichier):
            if annonce["texte_clair"]:
                texte = re.findall("[a-z]+", norm(annonce["texte_clair"]))
                mots.update(texte)
                paires.update(zip(texte, texte[1:]))
    return mots, paires


def evaluer(annonces, qualites, frequences):
    total = 0.0
    for annonce in annonces:
        precedent = None
        for cellule in annonce:
            if cellule not in qualites:
                precedent = None
                continue
            premier, dernier, poids = qualites[cellule]
            total += poids
            if precedent:
                total += math.log1p(frequences[precedent, premier])
            precedent = dernier
    return total


def main():
    livres = {1879: indexer_edition(1879, EDITION_1879), 1889: indexer_edition(1889, EDITION_1889)}
    print("Pages situées", {annee: len(livre) for annee, livre in livres.items()})
    mots, paires = charger_frequences()
    cellules = {v for livre in livres.values() for page in livre.values() for v in page.values()}
    qualites = {}
    for texte in cellules:
        elements = re.findall("[a-z]+", norm(texte))
        if elements:
            moyenne = sum(math.log1p(mots[mot]) for mot in elements) / len(elements)
            qualites[texte] = (elements[0], elements[-1], min(1.8, .16 * moyenne))
    annonces = charger_groupes()
    essais = []
    for annee, livre in livres.items():
        for ordre in permutations(range(4)):
            a, b, c, d = ordre
            positions = [[(int(g[a] + g[b]), int(g[c] + g[d])) for g in annonce]
                         for annonce in annonces]
            for decalage_page in range(100):
                for decalage_ligne in (-1, 0, 1):
                    clairs = [[livre.get((p + decalage_page) % 100, {}).get((l + decalage_ligne) % 100, "")
                               for p, l in annonce] for annonce in positions]
                    essais.append((evaluer(clairs, qualites, paires), annee, ordre,
                                   decalage_page, decalage_ligne, clairs))
    print("Combinaisons testées", len(essais))
    for score, annee, ordre, page, ligne, clairs in sorted(essais, reverse=True)[:8]:
        print(round(score, 2), annee, ordre, page, ligne)
        for annonce in clairs:
            print(" | ".join(cellule or "…" for cellule in annonce))


if __name__ == "__main__":
    main()
