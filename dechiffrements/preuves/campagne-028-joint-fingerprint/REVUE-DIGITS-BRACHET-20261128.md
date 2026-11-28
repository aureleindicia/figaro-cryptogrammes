# Campagne 028 — exclusion du Brachet imprimé direct par alphabet numérique (28 novembre 2026)

**Résultat nouveau et borné** : workflow distant `46153335071` réussi; `digit_alphabet_gate.py`, résultats `digit-gate-results-46153335071.json` (commit archive `cdaca68b7d35da008a3c0593c34aeb84742da3c7`). Brachet, *Dictionnaire chiffré* (1851), exemplaire Google Books `b6NAAAAAcAAJ` : rangs imprimés sur **chiffres 1–9 sans zéro** (numération sans zéro). Les pages matérielles 276–277 et fenêtres préservées `brachet-diplomatic-windows.tsv` attestent notamment `47969 Supplier`, `47977 Supposer`, `47993 Surannée`. Ceci est **une exclusion de l'identité des codes imprimés**, et non de toutes les transformations d'un registre de Brachet.

## Corpus et correction matérielle

Les 32 annonces numériques historiques (9 en 1879, 23 en 1886) sont tirées des TSV `campagne-026-affine-historique/5225-444-transcriptions.tsv` et `77-90-transcriptions.tsv`. SHA-256/tailles des TSV figés dans le JSON source : respectivement `07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a` / 2572 octets et `910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68` / 6300 octets. L'erratum du 19/07/1886 est retiré des *tokens de message chiffré* : « Le 17 lis 64835, non 64325 » est du métatexte imprimé. Le message du 17/07 est corrigé en `64835` pour la mesure. L'erratum lui-même reste conservé et authentique.

| Période | Tokens analysés | Contiennent un zéro interne après retrait du remplissage initial | Codes distincts avec zéro interne |
|---|---:|---:|---:|
| 1879 | 95 | 49 | 40 |
| 1886 | 221 | 102 | 75 |
| Total | **316** | **151** | **103** distincts sur les deux périodes |

Les 151 occurrences (47,78 %) constituent un **certificat d'incompatibilité** avec le modèle strict « chaque groupe Figaro est exactement un numéro imprimé dans Brachet 1851, sans modification ». La quantité de 103 codes distincts compte l'union inter-années, et non la somme 40+75. Dans les deux annonces de 1879-07-03 et 1886-09-07, `41005` et `22805` comportent chacun un zéro **interne** : les enlever comme simples zéros de gauche ne peut pas produire un numéro Brachet original valide. `69536`, `64814` et `64835` n'ont pas cet obstacle alphabétique, sans constituer pour autant des lectures identifiées.

## Mécanismes non réfutés

Les variantes avec renumérotation des entrées, permutation et transformation des chiffres, sous-répertoire dérivé, coordonnées de pages ou colonnes, homonymes, renvois et reblocage latent **ne sont pas réfutées** ici. La convention 1879 de remplissage à cinq chiffres n'autorise pas de supprimer les zéros à l'intérieur du nombre. Une source dérivée de Brachet pourrait utiliser un alphabet décimal complet, mais il faudrait identifier et geler sa règle avant toute validation sur témoins indépendants.

Les 49 annonces nº1, codées en coordonnées `page,rang`, forment un domaine distinct et ne doivent pas être déclarées exclues à partir de cette seule preuve. La contradiction des pages 388–390 nécessitant au moins 40 entrées pour nº1 reste acquise. Zéro nouveau clair démontré; 295 confirmations inchangées.

## Reproductibilité

Code et résultats archivés sur `main`; run CI `46153335071`, CPU utilisateur `0,01 s`, RSS maximal `17 328 Kio` (`resource` rapporte 17 200 Kio). Le run `46153272489` avait échoué uniquement à cause du fixture qui comptait 223 nombres en 1886, y compris les deux nombres de l'erratum métatextuel; la correction ciblée aligne ce corpus sur 221 tokens et ne cache pas le négatif antérieur. Aucune hypothèse lexicale ajustée pour produire ce résultat.
