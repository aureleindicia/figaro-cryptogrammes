# Campagne 029 — Anbie : reconstruction génératrice partielle par une phrase-clé

28 novembre 2026. **Nouvelle hypothèse de clé à forte structure linguistique, pas un clair confirmé.**

## Reconstruction

La table conditionnelle 15→11 publiée en 026 (2 avril 1882) donne, en suivant les lettres claires A..Z :

```
ABCDEFGHIJKLMNOPQRSTUVWXYZ
A??CEE??BI?NMONG?NTIL?????
ALICEESTBIENMONGENTIL
```

Le préfixe candidat `ALICE EST BIEN MON GENTIL` de 21 lettres concorde exactement avec les **15/15** relations initiales. Il prédit six relations nouvelles : B→L, C→I, G→S, H→T, K→E, Q→E. Les noms ALICE et HENRI n'ont pas servi à compléter ces 15 relations dans ce calcul; ils avaient néanmoins été conjecturés auparavant et leur compatibilité ne constitue pas un contrôle aveugle.

Ce mécanisme expliquerait pourquoi des lettres différentes du clair donnent une même lettre chiffrée : la phrase secrète peut contenir des répétitions. Sur 20 rotations non nulles du préfixe, maximum 2/15 concordances; inversion 1/15; 20 000 permutations à multiplicité conservée, maximum 7/15 (10 occurrences). Cela décrit la spécificité du préfixe proposé, **pas** une p-valeur de découverte (sélection humaine post hoc de la phrase).

## Témoin matériel

- `18820402.jpg` : 58091 octets SHA-256 `19e76556c7fb22a491faa70925d56fd8c9c5178850f588a93131397b19258db2`, https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820402.jpg.
- `18820407-G.jpg` : 45994 octets SHA-256 `b52fd886a5d7601fab018681e4c23e7f481043c9dce0fd636077a506d5c6cfc1`, https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820407-G.jpg.
- Les deux images avaient été relues lors de la reprise précédente, avant le préenregistrement du nouveau modèle. La transcription gelée des marques 026 demeure : GAT [0,0,2], MNOEV [0,2,2,0,0], EINBNE [0,0,3,0,3,0], INLIE [0,2,2,3,0], TLBI [0,0,2,3], CNAOIT [2,3,0,0,0,2], NBSOE sans marque. V imprimé non corrigé.
- Recherche ciblée dans les 30 fascicules avril 1882 de l'archive Europeana Newspapers locale (une recherche de texte, pas OCR comme preuve) : seules les deux dates connues remontent avec `anbie|anb[ií1l]e|iabmenab|mnoev|cnaoit|nbsoe`; 2 avril page 3 ark bpt6k278157z, 7 avril page 4. Le 7 avril l'OCR donne enaoit/nbsoc, ne pas les substituer aux fac-similés. La recherche Gallica SRU n'était pas accessible via le web. Aucun troisième témoin établi; la recherche n'exclut pas les variantes OCR.

## Contrainte nouvelle sur la terminaison

Le texte du 7 avril exige, **si les exposants désignent des rangs distincts dans une classe de glyphes**, que la clé comporte au moins B², C², O², N³, I³, L², T², et les symboles non marqués. Le préfixe proposé manque exactement **B, C, O et V** pour satisfaire ces multiplicités. Il reste 2880 suffixes à cinq lettres (26 lettres) et 24 à quatre lettres (25 lettres sans W). Aucune solution de clé constante et d'ordre ascendant/décroissant ne respecte les cribs conditionnels même en laissant sans label de clair le V final de MNOEV. L'ordre arbitraire stable par classe, conditionnel aux cribs sauf V, donne **588** et **6** suffixes respectivement. Les six fins du modèle 25 sont BCOV, BVOC, CBOV, CVOB, VBOC, VCOB. Elles n'ont aucun sens de mot entier dans le lexique testé.

Le préfixe intact rend B²→I impossible en ordre alphabétique croissant : I est le premier antécédent de B. La seule modification à distance 1 parmi les six positions prédites qui permette une solution ascendante conditionnelle est G→B au lieu de G→S. Elle produit `ALICEEBTBIENMONGENTIL` (non naturel), avec 570/6 fins selon 26/25 lettres. Ne pas adopter cette modification comme lecture historique. Le V imprimé reste contradictoire à N→O pour la lecture MOYEN sous une clé unique, même si les rangs sont arbitraires.

## Discriminant lexical historique

Source indépendante de vocabulaire : Émile Littré, 1872–1877, transcription François Gannaz XMLittré réencodée par Michael J. Myers, Deep-Littré v0.3.0, CC BY-SA 4.0, https://github.com/myersm0/deep-littre/releases/tag/v0.3.0 ; TEI gzip 37342810 octets, SHA256 `15a0ab63de23743e3071a25428b9dd715bcfbde9778f8bbeed9eb9417a314aa4`. 78 599 entrées traitées, 59 223 vedettes normalisées à un mot.

| Domaine | 26 lettres | 25 sans W |
|---|---:|---:|
| CNAOIT, candidats distincts conditionnels | 206 | 24 |
| CNAOIT, vedettes Littré / pluriel régulier en S | 0 | 0 |
| NBSOE, candidats distincts conditionnels | 920 | 96 |
| NBSOE, vedettes Littré | LIGNE, VIGNE | LIGNE |
| Terminaisons matérielles, vedettes Littré | 0 / 2880 | 0 / 24 |

IC, LNACI et MNOEV n'ont aucune vedette ni pluriel régulier en S dans ces domaines. LIGNE est un **candidat déjà conjecturé**, désormais fortement resserré par la phrase-clé et le lexique; VIGNE survit avec 26 lettres. Aucun nouveau mot n'est confirmé par le Littré seul. Les formes non lemmatisées, noms propres, initiales, abréviations, erreurs réelles ou autres mécanismes ne sont pas exclus. Les fins naturelles COEUR, BIJOU, AMOUR, ANGE, CHOU ne satisfont pas les contraintes matérielles du 7 avril. La clé partielle pourrait expliquer le 2 avril sans expliquer tous les caractères du 7 avril; ne pas généraliser à toute la famille.

## Reproductibilité et portée

- Préenregistrements sur branche `figaro-anbie-phrase-key-20261128` : 5ce4ee5c10deffffbfa607bb88e70c8c62b2aaac et 8f590b7ebfed6244714d0b35a95df1329f323f6b.
- Script phrase_key.py commit 85471d98106d47ee1524a69b2afa7b8a17d02a85, workflow 46170231394 réussite, CPU utilisateur 0.21 s, RSS 18908 Kio. Source verify.py 4423 octets SHA256 c4b9056271ff618b78cd0b059d679b1b70f1cef99da7064e57dd4d3d2eb2a875. Les inverseurs vérifient que chaque candidat réencode le glyphe d'origine; les exposants sont conditionnels aux classes et aux étiquettes testées.
- Script phrase_lexical.py commit c9f9c28af97828e9ff8820016692d3e4d2492d0f, workflow 46170492302 réussite, CPU utilisateur 3.99 s, RSS 63648 Kio. JSON des résultats exacts conservés.
- Aucune attribution indépendante de la phrase ou de la fin de clé. Le rapprochement n'est ni une preuve de l'identité des correspondants ni une clé complète. La découverte est la **structure linguistique du masque de clé** et ses six prédictions nouvelles, pas une promotion de LIGNE ou des noms.
- 295 confirmations et catalogue non modifiés. Aucun VTA, aucune exécution Python Android, aucun Kaggle, aucun agent redémarré. `cos` non réparé; suspension scientifique explicitement levée. La branche est conservée; copie sélective append-only des pièces validées, sans fusion globale.
