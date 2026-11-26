"""Classe les lectures Gallian sous une clé commune aux deux annonces Nᴱ."""

import argparse
import csv
import math
import re
from heapq import nlargest
from itertools import permutations
from pathlib import Path

from criblage import norm
from essai_sittler import charger_frequences
from indexer_gallian import numero

NOMBRE_GROUPES = 26 ** 3
ANNONCES = (
    ('1894/18940706-NE.jpg', 'ple hki wsl yfs kcu pba nwd kjc zxl mks zzl oez izt imp anc gps'),
    ('1895/18950803-NE.jpg', 'czq axs tzc kic kzr udc jrh vps ymy blx qlv lqe'),
)


def charger_index(path):
    index = [''] * NOMBRE_GROUPES
    with path.open(encoding='utf-8', newline='') as fichier:
        for ligne in csv.DictReader(fichier, delimiter='\t'):
            index[numero(ligne['groupe'])] = ligne['definition_ocr']
    return index


def preparer_notes(index):
    mots, paires = charger_frequences()
    notes = []
    for texte in index:
        elements = re.findall('[a-z]+', norm(texte))
        if elements:
            poids = sum(math.log1p(mots[mot]) for mot in elements) / len(elements)
            notes.append((elements[0], elements[-1], poids))
        else:
            notes.append(('', '', -1.5))
    transitions = {(a, b): math.log1p(n) for (a, b), n in paires.items()}
    return notes, transitions


def noter(groupes, notes, transitions):
    score = 0.0
    dernier = ''
    for rang in groupes:
        debut, fin, poids = notes[rang]
        score += poids
        score += 1.8 * transitions.get((dernier, debut), 0)
        dernier = fin
    return score / len(groupes)


def clefs(annonces):
    # Rangs circulaires et déplacements dans l'alphabet décrits par Gallian.
    for ordre in permutations(range(3)):
        ternaires = [[tuple(ord(groupe[i]) - ord('a') for i in ordre) for groupe in annonce]
                     for annonce in annonces]
        rangs = [[(a * 26 + b) * 26 + c for a, b, c in annonce] for annonce in ternaires]
        for decalage in range(NOMBRE_GROUPES):
            yield (ordre, 'rang', decalage), [
                [(rang + decalage) % NOMBRE_GROUPES for rang in annonce] for annonce in rangs
            ]
        for decalage in range(1, 26):
            for masque in range(1, 8):
                offsets = tuple(decalage if masque & (1 << i) else 0 for i in range(3))
                yield (ordre, 'lettres', offsets), [
                    [(((a + offsets[0]) % 26) * 26 + (b + offsets[1]) % 26) * 26
                     + (c + offsets[2]) % 26 for a, b, c in annonce]
                    for annonce in ternaires
                ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('index', type=Path)
    args = parser.parse_args()
    index = charger_index(args.index)
    notes, transitions = preparer_notes(index)
    annonces = [texte.split() for _, texte in ANNONCES]

    def essais():
        for cle, groupes in clefs(annonces):
            scores = tuple(noter(annonce, notes, transitions) for annonce in groupes)
            yield min(scores), scores, cle, groupes

    for image, groupes in ANNONCES:
        print(image, ' | '.join(index[numero(g)] or '…' for g in groupes.split()))
    for score, scores, cle, groupes in nlargest(8, essais()):
        print(round(score, 3), tuple(round(s, 3) for s in scores), cle)
        for annonce in groupes:
            print(' | '.join(index[rang] or '…' for rang in annonce))


if __name__ == '__main__':
    main()
