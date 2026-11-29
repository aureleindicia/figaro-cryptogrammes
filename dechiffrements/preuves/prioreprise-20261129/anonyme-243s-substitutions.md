# Deux substitutions locales : ANONYME et 243S

Calcul distant Kaggle : `aurlegourdon/figaro-manual-long2-private`, sortie conservée dans `experiments/kaggle_manual_long2_20261129/output_v1/joint_results.jsonl`. Deux graines (20261129 et 20261130) convergent vers les mêmes projections dans chaque classe de modèle. 48 cas, 720 millions de mouvements pour le lot entier, non pour chaque annonce. Les fac-similés sont contrôlés de nouveau après calcul. Ces deux lectures sont des clôtures avec réserves, pas des confirmations strictes ni des preuves de transférabilité.

## 18810701-ANONYME

Transcription de travail : `el bjd sjglh rkln kij br hlbieala thpreti elnhd bsj pleaievi gijxijh rtdlj`.

Clé injective (chiffré → clair) : `a:s b:p d:i e:n g:t h:r i:o j:u k:v l:e n:c p:m r:a s:l t:d v:g x:j`.

Projection littérale : `ne pui luter avec vou pa reponses drmando necri plu mensongo toujour adieu`.

Score -167.155657411 pour les deux graines. La variante homophonique de meilleur score linguistique brut (-160.213073602) dégrade plusieurs mots bien reconnaissables : auser, repenses, mensente, seuleur. La projection injective est retenue pour sa cohérence globale, sans prétendre que le score brut constitue une preuve. Les finales i/l sont visuellement ambiguës ; ne pas normaliser silencieusement. La mention A.30.12 et le texte final « Plusieurs lettres t'attendent à la poste » restent en clair.

## 18910605-243S

Segments chiffrés transcrits : `tro1t 5iywgx|pxzr yzb90|brz9x o3pw7x ecrz y4 5xzt x50txr|rx47i4tr 070|tw4t 7yz5ror bw01xr1 6yz1 pwrtyzt 8zx91|px41x2|1iz5x4t`.

Clé homophonique (chiffré → clair) : `0:i 1:s 2:z 3:m 4:n 5:v 6:f 7:c 8:q 9:l b:b c:a e:p g:g i:o o:i p:p r:r t:t w:a x:e y:o z:u`.

Projection littérale : `trist vooage | peur oubli | brule impace paru on veut eviter | rencontr ici | tant couvrir baisers fous partout quels | pensez | souvent`.

Score -215.762685232 pour les deux graines. La projection injective concurrente (-250.068712328) conserve de nombreux mots, avec TRYST VX OAGE, YMPACE, DJRU, RENCXNTR, COUVRYR, SXUVENT. Les mots imprimés tjrs, espr btot ltr, nt, vdrs, sovrs et vs sont insérés séparément dans la lecture éditoriale ; ils ne sont pas traités comme des résultats de déchiffrement. Les fragments incertains restent explicitement marqués. Pas de témoin indépendant à ce stade.

## Limites

HD et LABUNOW du même lot : aucune lecture majoritaire suffisamment étayée. Aucune augmentation du catalogue strict.

## Fiches

id	famille	statut	lecture_resumee	reserves	origine
18810701-ANONYME	ANONYME	dechiffree_avec_reserves	Ne puis lutter avec vous. Pas de réponse [demandée ?]. N'écris plus. Mensonges toujours. Adieu.	NE PUI LUTER AVEC VOU PA REPONSES DRMANDO NECRI PLU MENSONGO TOUJOUR ADIEU ; DRMANDO et MENSONGO réservés, restitution grammaticale non littérale. Texte final en clair : Plusieurs lettres t'attendent à la poste.	Fac-similé contrôlé ; substitution injective, deux graines concordantes ; pas de témoin indépendant.
18910605-243S	243S	dechiffree_avec_reserves	Triste voyage, toujours peur d'oubli, espère bientôt lettre. Brûle [impatience ?], […] on veut éviter […] rencontre ici. Voudrais tant couvrir de baisers fous partout […]. Souvenirs, pensez-vous souvent ?	TRIST VOOAGE | PEUR OUBLI | BRULE IMPACE PARU ON VEUT EVITER | RENCONTR ICI | TANT COUVRIR BAISERS FOUS PARTOUT QUELS | PENSEZ | SOUVENT ; mots imprimés en clair réinsérés ; IMPACE PARU et QUELS réservés ; VOYAGE restitution.	Fac-similé contrôlé ; deux graines homophoniques concordantes, projection injective voisine ; clé locale non transférée.
