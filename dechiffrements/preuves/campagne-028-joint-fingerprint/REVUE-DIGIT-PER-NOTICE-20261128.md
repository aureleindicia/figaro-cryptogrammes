# Campagne 028 — deux certificats matériels contre une clé Brachet fixe par annonce

Revue ciblée du 28 novembre 2026 ; **nouvelle réfutation à granularité annonce**, non un déchiffrement lexical. Source `campagne-026-affine-historique/77-90-transcriptions.tsv`, 6 300 octets, SHA-256 `910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68`, sur les 23 annonces de 1886. Script `digit_per_notice.py`, workflow **`46156503775` réussi**, sortie source archivée à la suite. Examen indépendant des deux témoins minimaux par `digit_per_notice_witness.py`, workflow **`46156587232` réussi**, JSON complet `digit-notice-witness-46156587232.json`, commit `a1977b10cd737815bb94396a2c7d64d86fa1cd1a`.

## Hypothèse exactement exclue

Si chaque chiffre d'un code-source historique était l'un des **neuf** caractères 1 à 9 du Brachet 1851, et si les cinq positions étaient transformées par une permutation fixe et cinq fonctions déterministes `f_i` restant **constantes au cours d'une annonce**, alors aucune position chiffrée significative ne pourrait présenter **dix** caractères distincts dans cette annonce (principe des tiroirs, au plus 9 images par fonction).

Cette borne s'applique **également** aux substitutions bijectives avec décalage mod 10 fixe dans l'annonce, aux substitutions non injectives, et à une clé propre à chaque annonce mais fixe au cours de celle-ci. Une clé changeant selon les tokens, une addition avec retenue, une opération mélangeant les chiffres, une renumérotation des numéros ou un répertoire à alphabet décimal complet ne sont **pas exclus**.

Sur les 32 annonces numériques (316 tokens au total dont 253 à cinq chiffres significatifs), **2 annonces** donnent une contradiction à cette classe de mécanismes à clé constante par annonce : 17 juillet 1886, série 90, et 28 août 1886, série 77. Les 30 autres ne constituent **pas** une validation positive du modèle : il leur manque simplement dix caractères à une position.

## Deux contre-exemples authentiques

Les images originales ont été ouvertes visuellement et leurs empreintes vérifiées par commande légère Android; aucune sortie OCR n'est une preuve.

| Image source | Octets | SHA-256 | Codes à cinq chiffres significatifs | Positions où les 10 glyphes 0–9 figurent |
|---|---:|---|---:|---|
| `1886/18860717-90.jpg` | 117 244 | `4efe7697e205d97819a6732ca718babc1d1a265208e5cd3bf2b6f91bd1a3efcf` | 25 | **3 et 5** |
| `1886/18860828-77.jpg` | 78 552 | `a224a3c6ef2aed52d5480a824b224f672048b66141a7edda7814cc98e26d3324` | 17 | **3** |

Extrait de la liste des **dix codes témoin, un par chiffre à la position 3** du 17 juillet, en ordre de glyphe 0→9 :

`40020, 15105, 12210, 46307, 62425, 36526, 50622, 15704, 43802, 14923`.

Pour le 28 août, dans le même ordre de glyphe de position 3 :

`23033, 49126, 43216, 48309, 63421, 12509, 25618, 13720, 51811, 32918`.

Les deux témoins sont **indépendants comme annonces et signatures**, mais appartiennent au même corpus transcrit sélectionné. Les codes `13720` et leurs autres contextes ont déjà été étudiés séparément; leur présence ne valide aucune traduction du chiffre.

## Sensibilité obligatoire à l'erratum authentique

Le cliché original du 17 juillet imprime **64325**. Le journal du 19 juillet corrige matériellement : **« Le 17 lis 64835, non 64325 »**. Le programme teste **les deux variantes sans en omettre aucune** : 25 codes de cinq chiffres dans chaque cas, positions 3 et 5 présentant toujours chacune les chiffres 0–9. Le remplacement de 64325 par 64835 ne change donc **ni le certificat ni le verdict**. Aucun chiffre n'a été remplacé silencieusement pour améliorer le résultat.

## Mesures, limites et portée

- Workflow `46156503775` : CPU utilisateur **0,01 s**, RSS max **17 420 Kio** ; recensement de 32 annonces, 2 contradictions intra-annonce.
- Workflow `46156587232` : CPU utilisateur mesuré **0,01 s**, RSS max **17 368 Kio** ; 30 codes témoins positionnels (10 pour 17/07 pos3, 10 pour 17/07 pos5, 10 pour 28/08 pos3) et sensibilité à l'erratum.
- Scripts et JSON sur `main`; aucun Python scientifique Android exécuté. Les autres preuves, y compris les quatre occurrences authentiques de 69536, les deux témoins du couple 41005/22805, la série nº1 et ses ≥40 entrées nécessaires sur les pages 388–390, sont préservées, non retestées ici.
- Ce certificat exclut une **classe de clés**, pas une édition de dictionnaire entière, et ne démontre ni l'identité de la source ni une entrée lexicale. Un modèle à **au moins deux états effectifs intra-annonce** serait requis pour imiter cette classe 9→10, mais le mécanisme historique réel pourrait être d'une autre nature (page/rang, répertoire renuméroté, etc.).

**Niveau de confiance : élevé pour l'exclusion conditionnelle, aucune confiance nouvelle à accorder aux lectures ATTENDRE, VENIR, VOITURE, SAMEDI, SUPPLIER, SUPPOSER, SURANNÉE. Aucun nouveau clair ; catalogue 295 inchangé.**
