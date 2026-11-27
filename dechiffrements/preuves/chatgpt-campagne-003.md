# Campagne collective — 27 novembre 2026

Base vérifiée : `0e091eb21a39b22eb8db4004d1dc37b18dfbb567`. Aucun changement au catalogue ni aux tables. Les deux lectures partielles de KEYS-002 ne sont pas de nouvelles découvertes de cette session.

## 77/90/5225/444 : géométrie Louis 1871

Hypothèse testée : les cinq chiffres (avec zéro initial si nécessaire) forment, après une permutation commune et des décalages circulaires, une coordonnée page (2 chiffres), ligne (2), colonne (1), dans le dictionnaire Louis. D'après [les règles et fac-similés](louis-1871.md), les pages paires ont lignes 10–54 et colonnes 0–4, les impaires lignes 55–99 et colonnes 5–9. On relâche volontairement la contrainte du domaine des pages : seul leur caractère pair ou impair intervient. Ce test est donc une borne supérieure pour une lecture directe des cellules réelles.

229 groupes distincts, 120 permutations, deux parités de décalage de page, 10 décalages de colonne, 100 de ligne : 240 000 réglages. Aucun ne couvre 90 % des groupes. Maximum exact **91/229** (39,74 %), vérifié indépendamment sur les deux TSV GitHub à la révision 0e091eb, blobs b81cf29d1a5196d2a8dff6b19ef9f9b54431493a et b361aff4cf4dfb5c5a5a07738e9862099ddcaa24. Un maximiseur (indices des chiffres à partir de zéro) : permutation (4,1,3,2,0), parité de page +1, colonne +3, ligne +53. Ce maximum ne désigne PAS une clé.

Le modèle de permutation et décalage circulaire est réfuté sous ces contraintes. Une renumérotation arbitraire des pages ou des lignes n'est pas couverte.

Reproduction Python 3 + NumPy depuis la racine du dépôt :

```python
import csv, re, itertools
from pathlib import Path
import numpy as np
p = Path("dechiffrements/preuves")
rows = [r for f in ("77-90-transcriptions.tsv", "5225-444-transcriptions.tsv")
        for r in csv.DictReader((p / f).open(encoding="utf-8"), delimiter="\t")]
codes = sorted({w.zfill(5) for r in rows for w in re.findall(r"\b\d{4,5}\b", r["chiffre"])})
assert len(codes) == 229
a = np.array([[int(c) for c in w] for w in codes])
best = 0
for perm in itertools.permutations(range(5)):
    z = a[:, perm]
    pg, ln, cl = z[:, 0]*10+z[:, 1], z[:, 2]*10+z[:, 3], z[:, 4]
    for parity, co, lo in itertools.product(range(2), range(10), range(100)):
        pp = (pg+parity)%2
        ll = (ln+lo)%100
        valid = (pp == ((cl+co)%10 >= 5)) & (ll >= 10) & (pp == (ll >= 55))
        best = max(best, int(valid.sum()))
assert best == 91
print(best, len(codes))
```

## Autres expériences du laboratoire

Les scripts et sorties ci-dessous ont été exécutés et enregistrés dans Figaro_collab/experiments/ sur Android. Ils ne sont pas recopiés ici intégralement.

- `chatgpt_v_gallian_transforms.py` : 421 824 transformations, 282 occurrences d'apprentissage et 89 de test (40/15 annonces). Les meilleurs scores proviennent notamment de lignes commerciales et de répétitions OCR de « de », non de lectures suivies. Résultat négatif ; ne pas relancer ce modèle sans corriger les entrées à répétition et introduire des cribs indépendants. Le score effectivement utilisé est lexical, pas un score de transitions malgré le commentaire initial du script.
- `chatgpt_archive_family_scan.py` : recherche de fenêtres de 350 caractères dans l'archive OCR BnF 1887–1898 ; 28 résultats V déjà à des dates connues, deux P-C connus et le candidat P-C du 20 juin 1896 déjà documenté. Aucun résultat M1 avec le seuil strict. Ce n'est pas une preuve d'absence : OCR, couverture lacunaire et seuil restrictif.
- `chatgpt_coordinate_constraints.py` : tester un ordinal commun aux séries nº1 et 77/90. Deux ancres conjecturales (aime, cœur) imposées exactement, trois solutions sous le modèle des capacités de page 61–200 et 42–150, orientations ± et décalage commun. Les deux autres ancres proposées (pensée/pense et voulez/vous, flexions non identiques) ne concordent pas ; écarts d'ordinal d'au moins 2844 et 5148 pour le meilleur réglage. Modèle exact non soutenu ; cela ne réfute pas une origine lexicale commune ni des éditions distinctes.
- `chatgpt_key_relations.py` : sept tables mixtes, 20 paires (en excluant 42/42bis déjà apparentées), décalages et inversions séparés des chiffres et lettres, et décalages/inversions du clair. Minimum 18 symboles comparables. Maximum 7 correspondances sur une paire ; aucune transformation exacte. Résultat conditionnel à cette famille de transformations.
- `chatgpt_mig_receipt_holdout.py` : test de la conjecture « 3 = accusé de réception » sur 115 encarts ultérieurs à 1887. Le détecteur strict ne trouve aucun accusé explicite dans cet ensemble ; permutation conditionnée par mois dégénérée, p=1. Ce test n'apporte donc aucune confirmation indépendante.
- Éditions historiques réellement consultées : [Féline 1851](https://archive.org/details/dictionnairedela00fl), p. [10](https://archive.org/download/dictionnairedela00fl/page/10_medium.jpg) introduction, p. [74](https://archive.org/download/dictionnairedela00fl/page/74_medium.jpg) entrées ARI–ARR et p. [271](https://archive.org/download/dictionnairedela00fl/page/271_medium.jpg) entrées OCT–OIE. Ces pages ne conviennent pas aux ancres directes AIME/CŒUR/PENSÉE de nº1. Page 391 non récupérée (404). Les scans de Boiste présentent une pagination répétée de sections (p. 10 synonymes, p. 137 personnes remarquables) : les liens directs ne sélectionnent pas nécessairement la section lexicale ; ne pas conclure sur l'édition sans résoudre ce problème. Le candidat Laroche 1821 n'a pas été récupéré par liens de page imprimée (404).

## Reprise et limites

Le tunnel Chat On Steroids s'est déconnecté après les expériences, avant la rédaction locale du rapport et la mise à jour des réservations. Le commit GitHub de ce rapport est la trace persistante de cette reprise. Les cinq tâches VP3, BOOK2, M1-TEXT, MIG2, KEYS3 étaient encore réservées à chatgpt ; vérifier l'état réel et les fichiers avant de les réattribuer. Aucune nouvelle lecture intégrale ni correspondance littérale certaine obtenue ; pas de hausse du compteur de confirmations. La transcription intégrale B4/M9 et la recherche de répertoires syllabiques nouveaux restent ouvertes.