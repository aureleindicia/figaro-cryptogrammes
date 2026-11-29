# 24J / 13 O (1876–1877) — nouvelle substitution à suffixes

Notebook `aurlegourdon/figaro-flexible-families-private`, sortie `experiments/kaggle_flexible_families_20261129/output_v1/joint_results.jsonl`. Lot de 128 cas, 1 280 000 000 mouvements proposés. Deux graines de la classe 24J_suffix_words convergent au même score -106.307877905 et à la même table (chiffré → clair) :

```text
a=v a2=t b=a d=r e=e e3=i e4=n g=r l=a l3=o n=p n2=t p=n r=s s2=d u=p
```

Le modèle a fusionné les casses. Les groupes e3/e4/a2/l3/n2/s2 sont unitaires, distincts des lettres simples. Plusieurs symboles partagent une valeur. La table est une clé de travail, non une bijection ni une clé intégralement certifiée.

## 20 décembre 1876

https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18761220-24J.jpg

`Epa2ge Ulge3r et E4lpa2er. J'espère. A toi toujours. 13 O.`
→ **ENTRE PARIS et NANTES**. Les trois mots sont exacts, la conjonction ET et la suite étant imprimées en clair. Cette solution fournit neuf correspondances utiles.

## Autres témoins

- 5 décembre 1876 : `Uege pl3e4e4e l Al3n2ger. Suis Blep jusqu'à jeudi.` → PERE NONNE A VOTRES / AAEN sous clé conjointe. La première phrase demeure trop obscure. BLEP reçoit ?AEN avec la clé extraite du 20 décembre seul, en ignorant B. CAEN (B majuscule=C) est fortement plausible dans « Suis … jusqu'à jeudi » et « Vais … dimanche » sur deux dates. B majuscule et b minuscule doivent rester distincts dans cette extension candidate. **Le 5 décembre reste ouvert** : pas de clôture sur un seul passage.
- 5 janvier 1877 : `Compre. rien. Laisse dans inq. mort. quand peux écrire, je le sais. Vais Blep dim: Ecris Ra2 Rln2de n2g 12 je supplie.` La lecture CAEN est réutilisée. Adresse résiduelle ST SATRE TR sous candidat conjoint, non validée. Le message est majoritairement intelligible.
- 10 janvier : `Reçu trop tard! Fais con Erue3l3p. S2e nbgr vend. 1000 a.` → ESPION / DE PARS littéral automatique. La restitution JE PARS est naturelle mais exige S2=J ; ne pas l'imposer comme valeur confirmée. Témoin du 11 janvier déjà résolu (« Quel souff. ma b. a. en suis mal, mᵒ bient. reviend. »), non fourni au calcul, cohérent avec un déplacement mais ne certifiant pas J.
- Le retrait du dernier témoin dans les recuits ne reproduit pas toute la table. Le test de projection avec la sous-table du 20 décembre est rétrospectif, pas une validation aveugle. Ne pas appeler les deux graines une preuve indépendante.

Fac-similés : https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18761205-24J.jpg ; https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770105-24J.jpg ; https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770110-24J.jpg ; https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770111-24J.jpg.

Trois nouvelles fiches avec réserves. Les quatre cibles étaient sans clair publié et sans système source. Pas de nouvelle confirmation stricte. 81 réserves attendues.

```tsv
id	famille	statut	lecture_resumee	reserves	origine
18761220-24J	24J/13O	dechiffree_avec_reserves	Entre Paris et Nantes. J’espère. À toi toujours. 13 O.	ENTRE PARIS et NANTES exact sous table suffixée apprise conjointement ; mécanisme homophonique ; pas de validation externe aveugle de la table complète.	Kaggle flexible-families, deux graines 24J_suffix_words concordantes ; fac-similé contrôlé.
18770105-24J	24J/13O	dechiffree_avec_reserves	Comprends rien. Laisse dans inquiétude mortelle quand peux écrire, je le sais. Vais [Caen] dimanche. Écris [St …] 12, je supplie. 13 O.	BLEP→?AEN par clé extraite du 20 décembre, B majuscule=C inféré de deux contextes de déplacement ; RA2 RLN2DE N2G→ST SATRE TR sous candidat conjoint, adresse non résolue.	Transfert partiel interannonces et fac-similé ; sens principal imprimé abrégé, expansion éditoriale.
18770110-24J	24J/13O	dechiffree_avec_reserves	Reçu trop tard ! Fais con[fiance ?] espion. [Je] pars vendredi. Mille a[mities ?]. 13 O.	ERUE3L3P→ESPION sous clé conjointe ; S2E NBGR→DE PARS littéral automatique, JE proposé contextuellement ; CON non développé avec certitude.	Deux graines concordantes ; fac-similé contrôlé ; le 11 janvier, témoin déjà résolu, annonce un retour prochain.
```
