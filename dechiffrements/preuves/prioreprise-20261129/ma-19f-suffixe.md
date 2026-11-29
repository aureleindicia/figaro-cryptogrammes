# MA–19F, mécanisme suffixé (1877–1878)

Quatre fac-similés examinés, trois lectures avec réserves. Les résultats des 78 cas (624 000 000 mouvements proposés) du notebook `aurlegourdon/figaro-1876-78-joint-private` sont conservés dans `experiments/kaggle_1876_78_joint_20261129/output_v1`. Trois graines injectives et trois homophoniques de la classe MA_suffix convergent au même score -30.3357275683. Le modèle a traité une lettre suivie éventuellement d'un chiffre comme un seul symbole. Le candidat automatique est PLUS ETES UN / DANS / EN SUISSE, avec A?EN?LN sur le témoin réservé. Le contexte imprimé favorise VOUS ETES UN, et la correction H=O améliore la projection du toponyme réservé en A?EN?ON. Aucun score seul promu.

La clé partielle utilisée (en minuscules, sans distinction de casse) :

```text
a3=i c2=n e2=s g=e h=o l=a o=u t3=t u=v n=l c=c
```

N=L et C=C complètent le toponyme Alençon sur le témoin réservé : ce sont des hypothèses contextuelles fortes, pas des prédictions indépendantes. U=V et H=O remplacent le candidat automatique PLUS par VOUS, cohérent avec « Il fallait écr. … etc. comp. v. ». La restitution du lieu soutient H=O, mais elle n'est pas entièrement aveugle.

- 18770610-MA : `Uhoe2 gt3ge2 oc2` → `VOUS ETES UN`. Imprimé : « Il fallait écr. … etc. comp. v. 1000 a. 19 F. » Le nom ou adjectif est remplacé par etc. dans l'imprimé.
- 18770826-MA : `gc2 e2oa3e2e2g` → `EN SUISSE`. Imprimé : « Irai. Reçu let. … trop tard. Proverbe ment. Ecr. Paris, p. rest., pr 29 ou chez moi le 30. Touj. à t. 19 F. » La projection est exacte, et les symboles G, C2, E2, O produisent également ETES UN dans le premier texte.
- 18780418-MA : `lngc2chc2` → `ALENCON` par ajout des deux valeurs indiquées. Imprimé : « Je suis ici (…) jusq. 25. As-tu reçu let. ? Ecr. 19 F. » Le lieu demeure réservé quant aux deux symboles inférés.
- 18770620-MA : `Tlc2e2` → `?ANS`. « Merci 1000 f. Irai plus … Parti du 23 au 26. 1000 a. 19 F. » Le meilleur candidat automatique DANS ne convient pas bien au contexte. Ne pas promouvoir cette annonce ; elle reste ouverte sans recherche lettre par lettre.

Les quatre textes sont sans clair publié et sans système source dans annonces.jsonl. Fac-similés :
https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770610-MA.jpg
https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770620-MA.jpg
https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770826-MA.jpg
https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18780418-MA.jpg

Les familles 24J et 2S, structurellement similaires, ne sont pas déchiffrées : le même mécanisme peut être étudié mais la clé MA ne se transfère pas. Les classes raw/prefix/suffix et pooled ont été éprouvées, sans projection indépendante convaincante dans ces familles. MI n'a pas été résolu par les recherches monoalphabétiques (420 000 000 mouvements sur MI et 2S). Ne pas relancer à l'identique. 3 fiches réservées ajoutées, 66 réserves au total et 295 stricts inchangés.

```tsv
id	famille	statut	lecture_resumee	reserves	origine
18770610-MA	MA-19F	dechiffree_avec_reserves	Il fallait écrire. Vous êtes un… etc. Comprenez-vous ? Mille a[mities?]. 19F.	UHOE2 GT3GE2 OC2 → VOUS ETES UN ; VOUS est restitution contextuelle (PLUS était optimum automatique) ; complément omis dans imprimé. Les valeurs U=V et H=O non indépendamment établies à ce stade.	Recuit suffixe sur fac-similés puis clé partielle interannonces.
18770826-MA	MA-19F	dechiffree_avec_reserves	Irai. Reçu lettre en Suisse trop tard. Proverbe ment. Écris Paris, poste restante, pour 29 ou chez moi le 30. Toujours à toi. 19F.	GC2 E2OA3E2E2G → EN SUISSE ; les groupes suffixés sont des symboles unitaires. Les abréviations du clair imprimé sont éditées.	Convergence des six cas suffixe et cohérence avec ETES UN.
18780418-MA	MA-19F	dechiffree_avec_reserves	Je suis ici (Alençon) jusqu'au 25. As-tu reçu lettre ? Écris. 19F.	L N G C2 C H C2 → ALENCON ; A?EN?ON sous clé contextuelle antérieure, L et C inférés du toponyme, non confirmés hors témoin. Lecture du lieu fortement plausible, pas confirmation stricte.	Témoin réservé au recuit, expansion partielle contextuelle de la clé.
```
