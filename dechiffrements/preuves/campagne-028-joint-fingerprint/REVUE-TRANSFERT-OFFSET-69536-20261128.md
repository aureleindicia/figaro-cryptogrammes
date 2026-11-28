# Campagne 028 — transfert chronologique de clés additives autour de 69536

Résultats GitHub Actions `46157553803` **réussi** ; script `digit_offset_transfer.py` et JSON intégral `digit-transfer-results-46157553803.json` archivé au commit `cb73f78e3f6552ff5a2e822c8101a1e673d1f70b`. Cette expérience teste une classe de mécanismes historiques **encore non exclue par les premières correspondances lexicales**, et ne présuppose pas de clair pour `69536`.

## Épreuve définie avant exécution

Chaque nombre à cinq chiffres chiffré `C` serait une étiquette source `S` du type Brachet 1851 (cinq chiffres choisis dans 1..9), avec une **addition décimale modulo 100000** : `C=(S+k)%100000`. Une clé `k` constante dans l'annonce peut aussi être conservée entre dates si le même émetteur utilise réellement un système fixe. La construction est la **série 5225 du 3 juillet 1879** (14 codes significatifs) ; les témoins chronologiques testés séparément sont les **10, 17, 24 et 31 juillet 1879**. Une expérience indépendante prend la **série 90 du 21 juillet 1886** et contrôle le **31 juillet 1886**. Ce sont des témoins chiffrés déjà transcrits, **pas** des clairs réservés à l'aveugle.

Les clés sont énumérées exhaustivement par intersections de bitsets 100000 bits sur les **9^5 = 59049** sources à cinq chiffres sans zéro. Les hypothèses alternatives à clé variable, répertoire renuméroté, chiffres à état, page/rang/colonne, homonymes et renvois restent ouvertes.

## Résultats

| Construction | Clés compatibles avec la construction | Contrôle indépendant | Clés communes |
|---|---:|---|---:|
| 3 juillet 1879, 5225 | **191** | 10 juillet, 5225 | **0** |
| 3 juillet 1879, 5225 | 191 | 17 juillet, 5225 | **0** |
| 3 juillet 1879, 5225 | 191 | **24 juillet, 5225** | **36** |
| 3 juillet 1879, 5225 | 191 | 31 juillet, 5225 | **0** |
| 21 juillet 1886, 90 | **1020** | **31 juillet, 90** | **160** |

Le maintien d'une unique clé additive commune à toute la séquence des cinq dates 5225 de juillet 1879 est **impossible dans le domaine déclaré**. Mais le couple 3/24 juillet conserve **36 clés possibles**, et le couple 21/31 juillet 1886 en conserve **160**. Les clés survivantes sont seulement des solutions à une **condition nécessaire** de morphologie numérique. Elles ne constituent ni attribution réelle au dictionnaire Brachet, ni translation littérale.

Le code `69536` apparaît sur les quatre dates centrales étudiées (3 et 24 juillet 1879, 21 et 31 juillet 1886). Sous les 191 clés du 3 juillet, son numéro-source prend 191 valeurs possibles. La réutilisation d'une clé commune entre le 3 et le 24 juillet pourrait réduire ce domaine à **36** valeurs si les deux notices emploient réellement la même règle. De même, le couple 1886 pourrait le limiter à **160**. Ces domaines ne sont **pas** des ensembles de mots prouvés et ne démontrent pas VENIR, ni aucune autre conjecture.

Le parallèle `5521/41005/22805` entre 1879 et 1886 et l'erratum authentique `64835` restent inchangés. Cette expérience ne crée **aucun troisième témoin** du couple 41005/22805 ni aucun nouveau clair. Les falsifications sont datées et ne reposent pas sur une p-valeur.

## Reproductibilité et portée

Sources : `5225-444-transcriptions.tsv` 2 572 octets SHA-256 `07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a` ; `77-90-transcriptions.tsv` 6 300 octets SHA-256 `910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68`. Mesures GitHub Actions `46157553803` : CPU utilisateur **0,31 s**, RSS maximale **17 820 Kio**. Aucun Python scientifique Android, Kaggle ou worker. **295 lectures confirmées inchangées**.

Prochaine validation discriminante : relier une clé parmi les 36 à une entrée historique **physiquement attestée** avec préenregistrement et rechiffrement de codes supplémentaires, puis contrôler la prédiction sur une annonce indépendante. Faute de cela, la survivance de 36 clés ne doit pas être promue en nouveau déchiffrement.
