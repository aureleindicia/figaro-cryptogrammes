# M.D.G., 1878 — substitution numérique avec zéro terminal

Deux fac-similés contrôlés, sans clair publié ni système source. Notebook `aurlegourdon/figaro-numeric-manual-private`, 120 cas, 960 000 000 mouvements proposés, 119,61 secondes. Résultats `experiments/kaggle_numeric_manual_20261129/output_v1/`. Quatre cas conjoints (deux graines, injectif et homophonique) convergent à -203.382927337. Segmentation : chaque chiffre non nul consomme le zéro terminal éventuel, les espaces imprimés étant conservés lors de l'apprentissage mais non nécessairement lexicaux.

Clé partielle observée :

```text
1=R 2=O 3=S 4=I 5=T 6=A 7=U 8=L 9=N
10=E 30=D 40=M 50=V 60=C 80=H 90=P
```

Pas de valeur démontrée pour 20,70 et les centaines. La clé apprise sur le second témoin seulement donne BERCI PETITE ROSE CHERIE MA V RE D E TE SAVOIR BLADE MESPE RE PLUS TE V OIR ICI et prédit TU ELLE D ECEPTI OM BA ROS E AI B E E sur le premier exclu de l'apprentissage. Les erreurs M/B/N concernent deux valeurs seulement (9,40) dans le candidat injectif, et l'essentiel des mots du premier témoin est prédit sans réajustement. Le recuit conjoint les résout par les deux témoins. Ne pas présenter la table complète conjointe comme un test aveugle.

## 28 septembre 1878

https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18780928-MDG.jpg

`57 108810 30 1060109054 29 406 123 10 64 40 10 10`

Littéral : `TU ELLE D ECEPTI ON MA ROS E AI M E E`.

« [Cruelle ?] déception, ma rose aimée. » TUELLE littéral ; CRUELLE conjectural (le début ne se conforme pas à la clé). Ne pas prolonger pour ce seul résidu.

## 9 novembre 1878

https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781109-MDG.jpg

`40101604 901054510 12310 6080101410 96 50 110 30 10 510 3650241 40863010 91039010 110 90873 510 50 241 4604`

Littéral : `MERCI PETITE ROSE CHERIE NA V RE D E TE SAVOIR MLADE NESPE RE PLUS TE V OIR ICI`.

« Merci, petite rose chérie. Navré de te savoir malade. N'espère plus te voir ici. » MLADE littéral, ponctuation éditoriale.

Deux lectures avec réserves ajoutées ; total 73 attendu avec les précédentes publications, 295 stricts inchangés.

```tsv
id	famille	statut	lecture_resumee	reserves	origine
18780928-MDG	MDG	dechiffree_avec_reserves	[Cruelle ?] déception, ma rose aimée.	TU ELLE D ECEPTI ON MA ROS E AI M E E ; TUELLE littéral, CRUELLE restitution incertaine. Clé commune aux deux témoins.	Fac-similé contrôlé ; substitution numérique 1–9 suivis éventuellement de zéro, recuit conjoint et transfert partiel hors apprentissage.
18781109-MDG	MDG	dechiffree_avec_reserves	Merci, petite rose chérie. Navré de te savoir malade. N'espère plus te voir ici.	MERCI PETITE ROSE CHERIE NA V RE D E TE SAVOIR MLADE NESPE RE PLUS TE V OIR ICI ; MLADE littéral, segmentation éditoriale.	Fac-similé contrôlé ; clé conjointe injective, quatre cas convergents.
```
