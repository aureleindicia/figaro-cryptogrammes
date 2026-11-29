# MI, septembre–octobre 1893 — nouvelle table alphanumérique

Notebook `aurlegourdon/figaro-flexible-families-private`, sortie `experiments/kaggle_flexible_families_20261129/output_v1/joint_results.jsonl`. Deux graines de MI_raw_words convergent au même score -327.742248253 sur la table suivante :

```text
0=h 2=m 3=e 5=s 6=u 7=t 8=s 9=l a=p b=q d=o e=n f=m g=l i=j j=i l=g n=e o=d p=c q=b r=a
```

La table fusionne la casse, autorise l'homophonie. Les deux graines ne sont pas des témoins indépendants. Une partie des homophones peut refléter les erreurs de lecture des glyphes. Aucune valeur inutilisée reconstruite.

## 14 septembre

https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930914-MI.jpg

`and in 7nfq9 on gr 7n7n 763 ajno8 r5 gdel r99n7 r on63 87r7jde8 B6j fo freB qnr6p`
→ `and JE TEMBL DE LA TETE TUE PIEDS AS LONG ALLET A DEUE STATIONS QUI MD MANQ BEAUC`.

La phrase « Je tremble de la tête aux pieds » est fortement plausible mais TUE est le littéral. Les groupes LONG ALLET et DEUE sont conservés sans correction arbitraire. STATIONS QUI ... MANQ BEAUC est suivi et lisible. Le mot anglais and est une seconde couche non résolue.

## 4 octobre

https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18931004-MI.jpg

`Lu chois — navré n7re78ng i68B 8rfnoj — 8jB6jo fr90 3 ede 2 — où v. t. d. sil — and.`
→ `Lu chois — navré ETANTSEL JUSQ SAMEDI — SIQUID MALH E NON M — où v. t. d. sil — and.`

La première phrase chiffrée est majoritairement intelligible (« étant seul jusqu'à samedi »). SEL est le littéral abrégé, la seconde tranche demeure incertaine ; le sens de solitude et de rendez-vous est établi, non le détail de la suite.

## Prédiction réservée au recuit

La partition MI_holdlast_raw_words exclut le 23 septembre. Deux graines donnent la même table (différences 5=v, g=s, l=t) et la projection `n8a ed65 gn7 → ESP NOUV SET` hors échantillon. Le candidat conjoint donne ESP NOUS LET. Le contexte imprimé « Dra de sam — n8a.ed65 — gn7 » soutient ESP NOUV LET, mais cette dernière projection combine les variantes après consultation du témoin : ne pas la présenter comme prédiction aveugle exacte. Les 3 code-mots Bar, Dra, Bran ne sont pas résolus. Ce témoin reste ouvert. Le 29 septembre donne BON TE LET LU SIED SIT ou BON TE LET LU VIED VIT, insuffisant pour clôture.

Les quatre témoins de juillet portent des groupes séparés par des tirets, plusieurs mots anglais (and, Bar, Bean, Butt, Cod, Coals). Le 14 septembre et le 4 octobre conservent and en dehors des spans alphanumériques, établissant la coexistence des deux procédés dans cette signature. Ne pas assimiler ces mots à la table de substitution et ne pas les déclarer déchiffrés.

Deux lectures avec réserves ajoutées ; 83 fiches attendues, 295 stricts inchangés.

```tsv
id	famille	statut	lecture_resumee	reserves	origine
18930914-MI	MI	dechiffree_avec_reserves	[and] Je trembl[e] de la tête [aux] pieds, […] à deux stations qui me manq[uent] beaucoup.	JE TEMBL DE LA TETE TUE PIEDS AS LONG ALLET A DEUE STATIONS QUI MD MANQ BEAUC ; TUE/AS/ALLET/DEUE/MD réservés, restitution grammaticale non littérale ; and est un code-mot distinct non résolu.	Deux graines du recuit homophonique raw à frontières de mots convergent ; table commune avec le 4 octobre ; fac-similé contrôlé.
18931004-MI	MI	dechiffree_avec_reserves	Lu [Choiseul ?]. Navré, étant seul jusqu'à samedi. […] Où v. t. d. sil. [and].	ETANTSEL JUSQ SAMEDI SIQUID MALH E NON M ; SEUL est expansion de SEL ; SIQUID et E NON M non développés ; CHOIS et and réservés.	Table commune du 14 septembre, deux graines concordantes ; fac-similé contrôlé ; le 23 septembre réservé au recuit donne ESP NOUV SET.
```
