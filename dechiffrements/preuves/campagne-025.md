# Campagne 025 — moteur généraliste hors VTA et candidat anglais du 9 juin 1881

## État et provenance

MIX25, ChatGPT, 27 novembre 2026. Reprise de la tête distante 024 b623ed71b361113c98099c2f5247f1f081987d26, vérifiée; MIX24 done, MIX25 revendiquée. AGENTS/README/ETAT relus, anciennes campagnes 021–024 non rejouées. Catalogue contrôlé: 295 confirmations, 477 lignes, aucun changement de catalogue ni de transcription historique. NUM1900-MATIN et KEY15-BOOK restent réservées à Codex; NUM1900 attribué à Codex. Aucun retour indépendant observé.

## 1. Nouveau candidat fort : 8, 09/06/1881

Source primaire: https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810609-8.jpg
SHA256 7af25c4ee8077af3f6c0e89a1e06deb78c22e4dd047d98d9d3ca57c8fcf0e57e.
Müller: non-resolus, aucun clair publié ni système indiqué. Absent du catalogue. Pas de résultat de cette image dans les rapports 001–024 consultés, ni résultat positif known13/validation 023; cela ne prouve pas qu'aucun autre essai historique n'a eu lieu. L'ancien OCR est très corrompu (fm5t lu [mbt, d5tt lu dbtt, etc.); la nouvelle lecture est faite sur le fac-similé, non sur OCR.

Transcription manuelle, en conservant les glyphes ambigus:

    H5qm fm5t d5tt fl 733l8f7cg g9i 5c fe75c fl
    89ee9h 8g 47e05ca fm5cd l2 86 7f 813m 7t 5.

La table 42 est déjà publiée chez Müller, et 42-1881 existe dans les lectures partielles du laboratoire: 42 avec a=g, o=l, q=s. La table 42b et les variantes 42bis sont aussi connues. Comparaison gelée sur la transcription, sans ajustement initial:

- 42, 66/68 caractères couverts: WI?H THIS KISS TX ACCXMTANY YOU IN TRAIN TX MORROW MY DARLIN? THINK XF ME AT MBCH AS I.
- 42-1881, 68/68 couverts: WISH THIS KISS TX ACCXMTANY YOU IN TRAIN TX MORROW MY DARLING THINK XF ME AT MBCH AS I.
- 42b, 42bis, 42bis-q: respectivement 62, 63, 64/68 couverts, projections conservées dans JSON.

L'anglais est identifiable avec la clé préexistante. Il ne faut pas confondre couverture et exactitude réelle. Deux hypothèses locales après lecture:

1. l=O (au lieu de X), quatre occurrences, offsets 16,21,42,68 dans la chaîne avec espaces. Donne TO deux fois, OF, ACCOMTANY. Plusieurs occurrences cohérentes dans le même encart; pas de témoin indépendant.
2. 1=U (au lieu de B), une occurrence dans 813m. Donne MUCH au lieu de MBCH. Si le signe imprimé est en réalité i, la table connue i=U suffit, sans changer 1. Si l et 1 sont un même glyphe, leur attribuer O et U simultanément est impossible sous une substitution fixe. Hypothèses alternatives enregistrées.

Lecture littérale conditionnelle:

    WISH THIS KISS TO ACCOMTANY YOU IN TRAIN TO MORROW MY DARLING THINK OF ME AT MUCH AS I

Edition proposée: « Wish this kiss to accom[p]any you in train tomorrow, my darling. Think of me a[s] much as I. » Les substitutions T→P dans ACCOMTANY et T→S dans AT sont éditoriales et non démontrées: il faudrait lire b plutôt que f et t plutôt que f, ou une coquille. Ne pas ajouter silencieusement I initial ou THE. Traduction indicative: « [Je] souhaite que ce baiser t'accompagne dans le train demain, mon amour. Pense à moi autant que [je pense à toi]. »

Contrôle mécanique: 68/68 signes appartiennent à leur classe inverse sous la clé locale; l'inverse homophonique n'est pas unique. Contre-exemple décisif à une modification universelle: 18811208-42, 173d=BACK avec 1=B, deviendrait UACK avec 1=U. Ce témoin partiel déjà catalogué donne aussi m7bbg 749e6 g9i=HAPPY ADORE YOU sous 42-1881. Il étaye la convention et l'emploi de l'anglais, mais pas l'identité ni l'indépendance des correspondants, ni les valeurs locales l/1. Trois permutations de paires de valeurs connues sont conservées comme négatifs descriptifs, non p-value.

Statut: candidat fort presque complet, clé historique réemployée et hypothèses locales, PAS de nouvelle confirmation. Revue indépendante demandée à Codex par coord.py: glyphes l/1/i, f/b et 7f/7t, avant intégration. Le petit agrandissement PIL a expiré (3 s), n'a fourni aucune preuve; fac-similé original revu. L'incertitude est conservée.

## 2. Développements généralistes

Nouveaux modules indépendants des versions figées, aucun écrasement:

- chatgpt_mix25_scope.py et audit: passerelle de données, exclusion par ID, signature, système et copie exacte de clair normalisé. L'archive VTA 024 contient 19 images, 19 lignes catalogue et 19 lignes métadonnées, toutes retrouvées identiques aux sources. Une variante historique VTA-1877-6nov se trouve sous Valentin (26/12/1878); mise en quarantaine conservatrice des deux autres signatures Valentin (10/10/1878 et 14/01/1879), sans les déclarer VTA résolues. Métadonnées: 4033 admises/21 exclues sur 4054; catalogue: 458/19 sur 477. Archive originale inchangée, SHA256 e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151. Les filtres sont réversibles; toute nouvelle optimisation doit passer par cette passerelle. Les anciens scripts restent historiquement intacts et ne doivent pas être relancés comme banc généraliste non filtré. Les alias non identifiés et quasi-doublons nécessitent encore revue.
- chatgpt_mix25_factor.py: facteur de score conditionnel par fenêtre, regroupement des fenêtres identiques, incidence par variable. Exact: max-marginal de préfixe admissible, branch-and-bound, domaines et injection, table_limit et node_limit, top-k déterministe. Beam: score partiel de log-potentiels non positifs, pas de table dense, troncature explicite. Local: recuit déterministe avec réévaluation des seuls facteurs affectés, échange injectif ou remplacement homophonique, paramètres et budget explicites. Période minimale normalisée. Les meilleurs top-k ne sont pas toutes les clés équivalentes; pas de garantie de convergence heuristique. Somme des valeurs en cache encore recalculée lors d'acceptation; aucun gain natif de temps affirmé.
- chatgpt_mix25_lm.py: modèle conditionnel sparse à lissage récursif, ordres 1..n avec débuts de messages et documents distincts, pas de tableau dense 26^4; refus d'entrée exclue. Des scores de langues différentes restent à calibrer sur données indépendantes.
- chatgpt_mix25_words.py: CSP à cohérence par paires, contraintes d'injectivité et répétitions, MRV, caps distincts nœuds/compatibilités/solutions; impossible seulement sans troncature et dans classe lexicale déclarée. Pas de réparation arbitraire du texte.
- chatgpt_mix25_segments.py: trie des tokens, DAG top-k exact sous objectif additif, dénominateur longueur chiffrée fixe au lieu de longueur claire variable; état contexte/longueur, chemin, couverture, inconnus avec grammaire de spans, politiques never/fallback/all. Caps d'arêtes et de chemins en file (pas une garantie RSS), aucun classement retourné sur cap. Les scores ne sont pas directement comparables au score moyen MIX24.
- chatgpt_mix25_engine.py: passerelle intégrée périodique et substitution/homophonie, domaines/ancres, trois méthodes de recherche, filtre VTA, refus de train/test même image ou langue sur cible, inconnus de test explicites, équivalence sur ajustement et projections test parmi clés retenues. Option de pénalité des fusions homophoniques. Règles des tableaux et transpositions 024 conservées; pas de nouveau moteur natif complet ni de KL incrémental. rank_frozen compare langues et clés gelées sans ajuster aux références.
- chatgpt_mix25_manifest.py: refus d'ID dupliqués, correspondance entre partitions, duplicats exacts de clair/chiffre, VTA et test final sans attestation d'exposition. Les attestations ne sont pas vérifiées par la seule fonction; aucun vrai manifeste final revendiqué.

## 3. Tests et comparaisons réellement exécutés

Commandes: PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 3/5 python experiments/chatgpt_mix25_*.py (scripts individuels, pas un glob d'exécution); dernier contrôle gateway et revue avec ulimit -t 1. Les sorties JSON sont conservées et hashées. Pas de gros corpus linguistique ni recuit réel prolongé.

Tests synthétiques:

- test.py: oracle périodique 16 clés (20 fenêtres brutes, 9 facteurs distincts), top3 exact identique; 132 évaluations de table, 17 nœuds, 6 branches coupées, 7 feuilles. Cas séparable 4^5=1024 clés: 20 évaluations de table, 21 nœuds, 15 branches coupées, 1 feuille, optimum exact. Recuit: 78 propositions non triviales, 13 acceptées, 602 évaluations de facteurs vs 790 pour rescoring intégral des mêmes propositions (23,8% de moins, pas un gain de temps). Toutes clés retournées comparées au score intégral, répétabilité déterministe. CSP: 2 solutions exactes vs oracle, 7 nœuds, 112 vérifications, 10 candidats éliminés. Caps, contradictions, homophonie, normalisation des probabilités, période minimale et filtre testés. CPU 0,042 s et RSS 16652 KiB sur premier test.
- segments_test.py: 90 cas de comparaison à une énumération indépendante, trois politiques d'inconnus, cas de span inconnu, roundtrip et caps. Exemple trie: 3 sondes de caractères vs 102 vérifications de tokens (unités différentes; pas un speedup chronométré). CPU 0,009 s, RSS 14772 KiB.
- gateway_test.py: injection, ancre, AB?C avec 3/4 couverts et symbole test inconnu, homophonie/pénalité, capacité impossible, beam tronqué, rejet VTA et 4 négatifs de manifeste. Premier timeout 3 s sans sortie, deuxième test avec plafond CPU 1 s et wall 5 s réussi, RSS 16740 KiB. Aucun nouveau lot lourd.

Contrôle réel miniature integration.py (rétrospectif): CEAD connu, domaines ±1 autour de [2,4,0,3], 81 configurations (pas récupération aveugle). Quatre courts textes français historiques explicitement identifiés, aucun texte cible en ajustement de langue; CH 29/06/1886 en ajustement, VE 01/11/1887 en témoin distinct, déjà exposés dans 023. Exact et beam largeur81: même top5, CEAD premier, TACHEZEVITERSANSREFUSEZ et témoin SERAIJEUDISEPTHEURESAUCLUB exact. Exact 579 évaluations de table/88 nœuds/40 coupes/19 feuilles; beam81 3252 évaluations/120 nœuds; beam4 356 évaluations/36 nœuds/21 préfixes abandonnés, même premier mais tronqué. Quatre autres clés retenues ne prédisent pas le témoin exact (négatifs conditionnels, non taux global). CPU 0,200 s, RSS 17144 KiB, pour toute l'intégration incluant diagnostic de langues. Gains en opérations dépendants de la classe et du budget, pas une accélération de corpus mesurée.

Diagnostic de langue sur 18810609-8, deux petits documents anglais historiques (G16 21/06/1885 et Times 1866 Clay 1561) et quatre annonces françaises 1875, trigrammes lissés, dénominateur 68 signes. Anglais: clé locale l/1 -2,8995, l seule -2,9221, permutation 5/6 -3,0556, 42-1881 -3,0760, permutation f/m -3,1759, 42 -3,2013 nats/signe. Français: meilleure locale -3,5261. La permutation 5/6, manifestement moins cohérente au niveau des mots, dépasse la clé historique non corrigée en anglais: contre-exemple à une confiance dans le score miniature. Modèles inégalement calibrés, variantes locales ajustées sur cible, aucun seuil probant ni p-value. Nécessité d'une calibration multilingue et de critères de structure.

Audit saved JSON 022 V1/V2, hors VTA, trois familles avec test littéral (42bis, B, LC15), KP sans test exclu des agrégats. 1101 positions, 17 annonces de test, mêmes témoins déjà exposés. Pas de nouvel ajustement:

| Mode | Macro V1 | Macro V2 | Micro V1 | Micro V2 |
|---|---:|---:|---:|---:|
| Homophone | 42,47% | 85,87% | 34,33% | 92,55% |
| Injectif | 92,93% | 94,62% | 95,82% | 94,91% |

42bis injectif V1 849/880 > V2 835/880, alors que LC15 52/60 < 56/60. B 154/161 (7 inconnus, 0 erreur couverte) dans les deux injectifs. V2 homophone 824+154+41=1019/1101, 9 inconnus, 73 erreurs couvertes; 2/17 annonces exactes. V1 homophone 378/1101, 9 inconnus, 714 erreurs couvertes, 0/17 exactes. V1 injectif 1055/1101, 9 inconnus, 37 erreurs couvertes, 3/17 exactes; V2 1045/1101, 9 inconnus, 47 erreurs couvertes, 2/17 exactes. Ne pas remplacer uniformément V1 par V2; sélectionner sur développement indépendant. Audit CPU 0,829 s/RSS 74460 KiB. VTA isolé dans les deux JSON de départ, aucune donnée VTA utilisée dans les métriques ci-dessus.

## 4. Autres investigations réelles

Nouveaux fac-similés hors catalogue: 3 LC15 tardifs 16/08, 30/08, 18/09/1881. Application gelée LC15 et 42-1881, respectivement couvertures 20/24,17/26,23/31 et 16/24,20/26,26/31; aucune lecture cohérente, toutes projections conservées. Pas de rejet universel de LC15, changement de mécanisme possible. J 16/10/1881 et M 14/07/1882: transcription et clés gelées 42-1881/J-E-1880 ou 42, négatifs. Pas de modification de clé pour produire une phrase.

A.14.1–4, 25,26,29,31/03/1876: quatre fac-similés, long corps mixte clair/coordonnées le 25, 74 groupes; trois corps courts répétés « 23,547 Figaro 10,202 21,545 13,216 ». La paire 21,545 13,216 figure deux fois dans le long corps, également dans les trois republications. 86 occurrences, 63 paires distinctes, première coordonnée 1..26, seconde 19..549. Piste de rang/page inversés, pas de lettre ou mot attribué. Réemploi direct des 1345 coordonnées Landais: 0 hit dans chaque projection directe gauche/droite; 2/74 dans chaque projection inversée (gauche 523.18 Surabondance, 329.2 Leur; droite 397a2 Parasol, 329a2 Levûre). Aucun hit court, pas de lecture convaincante (ex. « il n'en est Parasol »). Couverture physique parcellaire, ni identité ni rejet total du livre. Les trois réimpressions ne sont pas des témoins indépendants. Hypothèse rang/page intéressante à départager par document réel, pas une nouvelle reconstitution Landais.

25 16/12/1891: en-tête 2 exposant 5, corps numérique/alphanumérique mixte, conservé dans JSON; impossible de l'assimiler à l'alphabetique 25-alterne-2 sans hypothèse supplémentaire. Autres images consultées J 03/01/1875, B 27/05/1875 (instruction Dictionnaire de la conversation, page 237, 4e ligne, 2e colonne, page gauche), GA 16/10/1880 (romains et arabes), G 07/04/1882 (chiffres au-dessus de lettres), 9 27/01/1891 (mixte); pas de nouveau mécanisme validé. P-C 25/26 juin 1896 revus puis identifiés comme déjà couverts par le dossier P-C: aucune répétition d'expérience.

## 5. Familles et suite différée

Jane: 229/230 positions, 52 observées, 38 ancres,14 supplémentaires,28 absentes, 1925 non segmenté; aucun troisième témoin. NUM1900: 11 valeurs Codex, 23=L/V,21=H proposé,15 inconnu et chiffre détérioré, Matin lettre non trouvée. Réservations Codex préservées, aucune répétition des 210 complétions ni scans. OPQ/Linette/5-Souci: ancien modèle lexical strict insuffisant, préparer grammaire morphologique et segmentation au lieu de relancer 98 252 cas; pas de nouvelle lecture. MIG/BMA: signal 26/94 nonterminaux (022), pas de sens; M1/B4/M9: ancien transfert n-grammes négatif, contraintes de table et contexte à tester, aucun nouveau sens. V/BODI: aucun nouveau témoin, données conservées. AIM/Landais: nouveau test A14 ci-dessus, anciens essais non répétés. Détails et protocoles reproductibles dans chatgpt_mix25_protocol.md. Ne pas prétendre avoir exécuté ablation complète, nouveau benchmark prospectif, native KL/checkpoints ou recherche lourde. Pas de promesse de compteur.

## 6. Thermique et fonctionnement

Dernier native-sample.json toujours 0 octet, 15:43 UTC; aucune mesure batterie exploitable, aucune mesure physique durant tests, pas de preuve du plafond. Suspension des traitements lourds maintenue. 40,5 C plafond, pause 40, reprise <=39. Tests courts basse priorité avec caps; aucune nouvelle charge intensive, téléchargement massif, redémarrage, modification de profil ou interruption Codex. RAM disponible au dernier relevé 2385 Mio, swap utilisé 5967 Mio. Quatre auxiliaires toujours failed/non revivable, deux slots libres; logs 16:06–16:08 UTC, erreurs core tunnel network_error 44 à 48, timeout de connexion. Indice réseau persistant, pas preuve de la cause précise des échecs workers; aucun nouveau lancement. Pas de nouvelle manipulation risquée. Aucun retour indépendant Codex constaté.

Phase bornée exécutée et documentée; programme scientifique et gros calculs restent ouverts. Priorité reprise: mesure batterie réellement renouvelable, validation indépendante du candidat anglais, benchmark prospectif hors VTA, nouvelles familles identifiables. Les scripts et preuves de MIX25 sont séparés des anciens; catalogue 295 inchangé.

## Annexes reproductibles (scripts, sorties et manifeste)

### experiments/chatgpt_mix25_audit.json

````json
{
  "confirmed_catalogue": 295,
  "cpu_seconds": 0.8291609830000001,
  "limits": "VTA alias quarantine is conservative, reversible. No new corpus training; V1/V2 had shared evaluation data, macro contrast is descriptive not prospective. Duplicate normalization catches exact plaintext copies, not all paraphrases.",
  "maxrss_kib": 74460,
  "retrospective": {
    "chatgpt_mix22_anneal": {
      "excluded_cases": [
        "VTA-1877"
      ],
      "general_cases": [
        "42bis",
        "B-correspondance",
        "Jane",
        "KP",
        "LC15",
        "LINETTE",
        "OPQ"
      ],
      "macro_accuracy": {
        "homophonic": 0.42470198883242366,
        "injective": 0.9293203776899429
      },
      "metrics": {
        "homophonic": {
          "42bis": {
            "accuracy": 0.25681818181818183,
            "ads": 10,
            "correct": 226,
            "covered": 880,
            "exact_ads": 0,
            "n": 880,
            "unknown": 0,
            "wrong_covered": 654
          },
          "B-correspondance": {
            "accuracy": 0.9006211180124224,
            "ads": 5,
            "correct": 145,
            "covered": 154,
            "exact_ads": 0,
            "n": 161,
            "unknown": 7,
            "wrong_covered": 9
          },
          "LC15": {
            "accuracy": 0.11666666666666667,
            "ads": 2,
            "correct": 7,
            "covered": 58,
            "exact_ads": 0,
            "n": 60,
            "unknown": 2,
            "wrong_covered": 51
          }
        },
        "injective": {
          "42bis": {
            "accuracy": 0.9647727272727272,
            "ads": 10,
            "correct": 849,
            "covered": 880,
            "exact_ads": 2,
            "n": 880,
            "unknown": 0,
            "wrong_covered": 31
          },
          "B-correspondance": {
            "accuracy": 0.9565217391304348,
            "ads": 5,
            "correct": 154,
            "covered": 154,
            "exact_ads": 1,
            "n": 161,
            "unknown": 7,
            "wrong_covered": 0
          },
          "LC15": {
            "accuracy": 0.8666666666666667,
            "ads": 2,
            "correct": 52,
            "covered": 58,
            "exact_ads": 0,
            "n": 60,
            "unknown": 2,
            "wrong_covered": 6
          }
        }
      },
      "micro_accuracy": {
        "homophonic": 0.34332425068119893,
        "injective": 0.9582198001816531
      }
    },
    "chatgpt_mix22_anneal_v2": {
      "excluded_cases": [
        "VTA-1877"
      ],
      "general_cases": [
        "42bis",
        "B-correspondance",
        "Jane",
        "KP",
        "LC15",
        "LINETTE",
        "OPQ"
      ],
      "macro_accuracy": {
        "homophonic": 0.8587395696091349,
        "injective": 0.9462395696091348
      },
      "metrics": {
        "homophonic": {
          "42bis": {
            "accuracy": 0.9363636363636364,
            "ads": 10,
            "correct": 824,
            "covered": 880,
            "exact_ads": 1,
            "n": 880,
            "unknown": 0,
            "wrong_covered": 56
          },
          "B-correspondance": {
            "accuracy": 0.9565217391304348,
            "ads": 5,
            "correct": 154,
            "covered": 154,
            "exact_ads": 1,
            "n": 161,
            "unknown": 7,
            "wrong_covered": 0
          },
          "LC15": {
            "accuracy": 0.6833333333333333,
            "ads": 2,
            "correct": 41,
            "covered": 58,
            "exact_ads": 0,
            "n": 60,
            "unknown": 2,
            "wrong_covered": 17
          }
        },
        "injective": {
          "42bis": {
            "accuracy": 0.9488636363636364,
            "ads": 10,
            "correct": 835,
            "covered": 880,
            "exact_ads": 1,
            "n": 880,
            "unknown": 0,
            "wrong_covered": 45
          },
          "B-correspondance": {
            "accuracy": 0.9565217391304348,
            "ads": 5,
            "correct": 154,
            "covered": 154,
            "exact_ads": 1,
            "n": 161,
            "unknown": 7,
            "wrong_covered": 0
          },
          "LC15": {
            "accuracy": 0.9333333333333333,
            "ads": 2,
            "correct": 56,
            "covered": 58,
            "exact_ads": 0,
            "n": 60,
            "unknown": 2,
            "wrong_covered": 2
          }
        }
      },
      "micro_accuracy": {
        "homophonic": 0.9255222524977293,
        "injective": 0.9491371480472298
      }
    }
  },
  "scope": {
    "archive_records": 19,
    "archive_sha256": "e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151",
    "catalogue": {
      "accepted": 458,
      "excluded": 19
    },
    "extra_quarantine": [
      "1878/18781010-Valentin.jpg",
      "1879/18790114-Valentin.jpg"
    ],
    "metadata": {
      "accepted": 4033,
      "excluded": 21
    },
    "original_archive_rows_match": true
  }
}
````

### experiments/chatgpt_mix25_audit.py

````python
"""Audit only saved outputs and lightweight metadata; no fit or recuit."""
from pathlib import Path
import json,collections,hashlib,time,resource
from chatgpt_mix25_scope import load_scope
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
def load(p):return json.loads(Path(p).read_text())
def rows(p):
    with p.open() as f:return [json.loads(l) for l in f]
def main():
    start=time.process_time();scope=load_scope(E);archive=load(E/"chatgpt_mix24_vta_specialized.json")
    meta=rows(R/"Audit/donnees/annonces.jsonl")
    cat=rows(R/"07_Decouvertes/preuves/lectures.jsonl")
    a,b=scope.partition(meta);c,d=scope.partition(cat)
    assert len(a)+len(b)==len(meta) and len(c)+len(d)==len(cat)
    assert {r["image"] for r in b}>=scope.ids and {r["image"] for r in d}>=scope.ids
    for field,items in (("metadata",meta),("catalogue",cat)):
        by={r["image"]:r for r in items}
        assert all(by[r["image"]]==r for r in archive[field])
    assert not any(scope.blocked(r) for r in a+c)
    result={"scope":{"metadata":{"accepted":len(a),"excluded":len(b)},
                     "catalogue":{"accepted":len(c),"excluded":len(d)},
                     "archive_records":len(scope.ids),
                     "extra_quarantine":sorted({r["image"] for r in b+d}-scope.ids),
                     "original_archive_rows_match":True,
                     "archive_sha256":hashlib.sha256((E/"chatgpt_mix24_vta_specialized.json").read_bytes()).hexdigest()}}
    # No new parameter selection from these already-exposed results. Compute
    # only same-case V1/V2 contrasts, excluding KP with no heldout reference.
    results={}
    for version in ("chatgpt_mix22_anneal","chatgpt_mix22_anneal_v2"):
        data=load(E/(version+".json"));general,special=scope.cases(data["cases"])
        assert "VTA-1877" in special and "VTA-1877" not in general
        metrics={}
        for case,z in general.items():
            for model,m in z["models"].items():
                test=[r for r in m["test"] if r.get("expected") is not None]
                if not test:continue
                n=sum(r["n"] for r in test);correct=sum(r["correct"] for r in test)
                covered=sum(r["covered"] for r in test)
                metrics.setdefault(model,{})[case]={"n":n,"correct":correct,"covered":covered,
                    "wrong_covered":covered-correct,"unknown":n-covered,"exact_ads":sum(r["exact"] for r in test),
                    "ads":len(test),"accuracy":correct/n}
        results[version]={"general_cases":sorted(general),"excluded_cases":sorted(special),"metrics":metrics,
            "macro_accuracy":{m:sum(r["accuracy"] for r in fam.values())/len(fam) for m,fam in metrics.items()},
            "micro_accuracy":{m:sum(r["correct"] for r in fam.values())/sum(r["n"] for r in fam.values()) for m,fam in metrics.items()}}
    result["retrospective"]=results
    # Small saved cross-family structural controls: report original result,
    # no new plaintext assignment or repeated computation.
    result["confirmed_catalogue"]=sum(r["niveau"]=="confirme" for r in cat)
    assert result["confirmed_catalogue"]==295
    result["limits"]="VTA alias quarantine is conservative, reversible. No new corpus training; V1/V2 had shared evaluation data, macro contrast is descriptive not prospective. Duplicate normalization catches exact plaintext copies, not all paraphrases."
    result["cpu_seconds"]=time.process_time()-start
    result["maxrss_kib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25_engine.py

````python
"""Scope-checked generalist gateway, small deterministic jobs only by default.
Real large batches require a verified renewed battery measurement and separate
checkpoint orchestration; this module is a library, not an unattended launcher.
"""
import math
from chatgpt_mix25_scope import canon
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25_factor import Factors,language_factors,minimal_period
from chatgpt_mix25_words import solve as solve_words

def require_case(scope,train,test,docs):
    rows=train+test
    if not train or any(not r.get("image") or scope.blocked(r) for r in rows):
        raise ValueError("missing or excluded case ID")
    ids={r["image"] for r in rows}
    if ids & {r["image"] for r in docs}:raise ValueError("target in language data")
    if {r["image"] for r in train}&{r["image"] for r in test}:
        raise ValueError("train/test image overlap")
    return ids

def fit_periodic(scope,train,test,docs,alphabet,domains,method="exact",top=5,**budget):
    ids=require_case(scope,train,test,docs)
    if len(set(alphabet))!=len(alphabet) or not alphabet:raise ValueError("bad alphabet")
    def sequence(r):
        s=canon(r["cipher"])
        if not s or any(c not in alphabet for c in s):raise ValueError("not a pure alphabetic cipher")
        return [alphabet.index(c) for c in s]
    tr=[sequence(r) for r in train];te=[sequence(r) for r in test]
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    model=language_factors(tr,domains,alphabet,lm.step,order=3)
    if method=="exact":out=model.exact(top=top,**budget)
    elif method=="beam":out=model.beam(top=top,**budget)
    elif method=="local":out=model.local(top=top,**budget)
    else:raise ValueError("unknown search method")
    def decode(s,k):
        return "".join(alphabet[(x-k[i%len(k)])%len(alphabet)] for i,x in enumerate(s))
    classes={}
    keys=[]
    for score,k in out["keys"]:
        a=tuple(decode(s,k) for s in tr);b=tuple(decode(s,k) for s in te)
        keys.append({"key":k,"minimal_period":minimal_period(k),"score":score,
                     "train":a,"test":b})
        classes.setdefault(a,{}).setdefault(b,[]).append(k)
    return {"search":{k:v for k,v in out.items() if k!="keys"},"keys":keys,
        "train_equivalence":[{"train":a,"holdout_predictions":[{"test":b,"keys":ks} for b,ks in variants.items()]}
                             for a,variants in classes.items()],
        "training_ids":lm.ids,"test_ids":[r["image"] for r in test],
        "limits":"Top-k retained keys only; exhaustion means exact top-k in declared domains, not all equivalent keys. No holdout plaintext used."}

def rank_frozen(scope,target,docs_by_language,keys,unknown_penalty=8.):
    """Same fixed denominator across languages and keys. No fitting of keys.
    Raw conditional likelihood is diagnostic: different small corpora may
    have unequal calibration. Do not interpret as language posterior.
    """
    if scope.blocked(target) or not target.get("image"):raise ValueError("excluded target")
    raw=canon(target["cipher"])
    if not raw:raise ValueError("empty cipher")
    results=[]
    for lang,docs in sorted(docs_by_language.items()):
        model=HistoricalLM(docs,scope,excluded_ids=[target["image"]],order=3)
        for name,key in sorted(keys.items()):
            p="".join(key.get(c.lower(),"?").upper() for c in raw)
            if len(p)!=len(raw):raise ValueError("not a single-letter key")
            value=0.;ctx=""
            for c in p:
                if c=="?":value-=unknown_penalty;ctx=""
                else:
                    value+=model.step(ctx+c);ctx=(ctx+c)[-2:]
            results.append({"language":lang,"key":name,"mean_score":value/len(raw),
                            "covered":len(p)-p.count("?"),"n":len(raw),"literal":p})
    return sorted(results,key=lambda r:(-r["mean_score"],r["language"],r["key"]))

def fit_substitution(scope,train,test,docs,alphabet,anchors=None,injective=True,
                     method="exact",top=5,pair_penalty=0.,allowed=None,**budget):
    """Token-level substitution/homophony; unknown test tokens stay unknown.
    Explicit pre-segmentation. Domain restrictions and anchors apply to train
    only, and the same frozen mapping is projected onto heldout tokens.
    """
    ids=require_case(scope,train,test,docs)
    if not alphabet or len(set(alphabet))!=len(alphabet) or not math.isfinite(pair_penalty) or pair_penalty<0:
        raise ValueError("invalid alphabet/penalty")
    symbols=sorted({x for r in train for x in r["tokens"]})
    if not symbols or any(not isinstance(x,str) or not x for x in symbols):raise ValueError("invalid tokens")
    anchors=anchors or {};allowed=allowed or {}
    if not (set(anchors)|set(allowed))<=set(symbols):raise ValueError("anchor outside train")
    domains=[]
    for x in symbols:
        vals=set(allowed.get(x,alphabet))
        if x in anchors:vals&={anchors[x]}
        if not vals or not vals<=set(alphabet):raise ValueError("invalid symbol domain")
        domains.append([alphabet.index(c) for c in alphabet if c in vals])
    if injective and len(symbols)>len(alphabet):
        return {"search":{"status":"impossible","reason":"alphabet_capacity"},"keys":[]}
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    ix={x:i for i,x in enumerate(symbols)}
    model=language_factors([[ix[x] for x in r["tokens"]] for r in train],
                           domains,alphabet,lm.step,mode="substitution",order=3,injective=injective)
    if not injective and pair_penalty:
        terms=model.terms+[((i,j),lambda v:-pair_penalty*int(v[0]==v[1]))
                           for i in range(len(symbols)) for j in range(i+1,len(symbols))]
        model=Factors(domains,terms,False)
    if method=="exact":out=model.exact(top=top,**budget)
    elif method=="beam":out=model.beam(top=top,**budget)
    elif method=="local":out=model.local(top=top,**budget)
    else:raise ValueError("unknown search method")
    keys=[]
    for score,k in out["keys"]:
        mapping={x:alphabet[v] for x,v in zip(symbols,k)}
        def projections(rows):
            return [{"image":r["image"],"literal":"".join(mapping.get(x,"?") for x in r["tokens"]),
                     "n":len(r["tokens"]),"covered":sum(x in mapping for x in r["tokens"])} for r in rows]
        keys.append({"mapping":mapping,"score":score,"train":projections(train),"test":projections(test)})
    return {"search":{k:v for k,v in out.items() if k!="keys"},"keys":keys,"training_ids":lm.ids,
            "symbols":symbols,"limits":"Retained keys only; no holdout plaintext used. Unknowns not assigned."}
````

### experiments/chatgpt_mix25_factor.py

````python
"""Shared factor scoring for periodic and substitution keys.
All scores are additive log-potentials, not correctness probabilities.
Exact search bounded in table evaluations AND tree nodes. Local search has a
fixed move budget and retains the best visited keys, never claims exhaustion.
"""
from collections import defaultdict,Counter
from itertools import product
import math,random

class Factors:
    def __init__(self,domains,terms,injective=False):
        self.domains=tuple(tuple(d) for d in domains)
        if not self.domains or any(not d or len(set(d))!=len(d) for d in self.domains):
            raise ValueError("empty or duplicate domain")
        self.terms=list(terms); self.injective=injective
        self.incidence=[[] for _ in domains]
        for j,(scope,fn) in enumerate(self.terms):
            if tuple(sorted(set(scope)))!=scope or any(i<0 or i>=len(domains) for i in scope):
                raise ValueError("invalid scope")
            for i in scope: self.incidence[i].append(j)
    def value(self,j,key):
        scope,fn=self.terms[j]
        v=fn(tuple(key[i] for i in scope))
        if not math.isfinite(v): raise ValueError("nonfinite factor")
        return v
    def valid(self,key):
        return len(key)==len(self.domains) and all(x in d for x,d in zip(key,self.domains)) and (
            not self.injective or len(set(key))==len(key))
    def score(self,key):
        if not self.valid(key): raise ValueError("invalid key")
        return math.fsum(self.value(j,key) for j in range(len(self.terms)))
    def exact(self,top=5,table_limit=10000,node_limit=10000):
        if min(top,table_limit,node_limit)<1: raise ValueError("invalid limits")
        order=sorted(range(len(self.domains)),key=lambda i:(len(self.domains[i]),-len(self.incidence[i]),i))
        rank={v:i for i,v in enumerate(order)}
        prefixes=[]; tables=0
        # Max marginal of each factor for every assignment prefix. Admissible
        # even when different factors' maximizing extensions are inconsistent.
        for scope,fn in self.terms:
            positions=sorted(range(len(scope)),key=lambda j:rank[scope[j]])
            axes=[scope[j] for j in positions]; maxima={}
            for vals in product(*(self.domains[i] for i in scope)):
                if tables>=table_limit:
                    return {"status":"truncated","reason":"table_limit","keys":[],"table_evals":tables,"nodes":0}
                tables+=1;v=fn(vals)
                if not math.isfinite(v): raise ValueError("nonfinite factor")
                ordered=tuple(vals[j] for j in positions)
                for n in range(len(ordered)+1):
                    p=ordered[:n];maxima[p]=max(maxima.get(p,-math.inf),v)
            prefixes.append((axes,maxima))
        best=[];nodes=pruned=leaves=0;stopped=False;key=[None]*len(order)
        def walk(depth,used):
            nonlocal nodes,pruned,leaves,stopped
            if nodes>=node_limit: stopped=True;return
            nodes+=1
            ub=math.fsum(t[tuple(key[i] for i in axes if rank[i]<depth)] for axes,t in prefixes)
            # Strict bound preserves deterministic tie ordering.
            if len(best)>=top and ub<best[-1][0]-1e-10*max(1,abs(ub)):
                pruned+=1;return
            if depth==len(order):
                leaves+=1;best.append((ub,tuple(key)));best.sort(key=lambda t:(-t[0],t[1]));del best[top:];return
            i=order[depth]
            for v in self.domains[i]:
                if self.injective and v in used:continue
                key[i]=v
                walk(depth+1,used|{v} if self.injective else used)
                if stopped:return
        walk(0,set())
        return {"status":"truncated" if stopped else ("exhaustive" if best else "impossible"),
                "reason":"node_limit" if stopped else None,"keys":best,
                "table_evals":tables,"nodes":nodes,"pruned":pruned,"leaves":leaves}
    def local(self,initial,moves=1000,seed=25,start=3.,end=.1,top=5):
        if not self.valid(initial) or moves<1 or top<1 or min(start,end)<=0:
            raise ValueError("invalid local configuration")
        rng=random.Random(seed); key=list(initial)
        vals=[self.value(j,key) for j in range(len(self.terms))]
        best={tuple(key):math.fsum(vals)}; evaluations=len(vals);accepted=0;attempts=0
        for t in range(moves):
            i=rng.randrange(len(key));v=rng.choice(self.domains[i])
            if v==key[i]:continue
            changes={i:v}
            if self.injective and v in key:
                j=key.index(v)
                if key[i] not in self.domains[j]:continue
                changes[j]=key[i]
            attempts+=1
            affected=sorted(set(j for i in changes for j in self.incidence[i]))
            old={i:key[i] for i in changes}
            for i,v in changes.items():key[i]=v
            updates={j:self.value(j,key) for j in affected};evaluations+=len(updates)
            delta=math.fsum(updates[j]-vals[j] for j in affected)
            temp=start*(end/start)**(t/max(1,moves-1))
            if delta>=0 or rng.random()<math.exp(delta/temp):
                accepted+=1
                for j,v in updates.items():vals[j]=v
                s=math.fsum(vals);best[tuple(key)]=s
                if len(best)>top:
                    worst=min(best,key=lambda k:(best[k],tuple(-v for v in k)))
                    del best[worst]
            else:
                for i,v in old.items():key[i]=v
        return {"status":"heuristic","keys":sorted(((s,k) for k,s in best.items()),key=lambda t:(-t[0],t[1])),
                "attempts":attempts,"accepted":accepted,"factor_evals":evaluations,
                "full_rescore_evals":len(self.terms)*(attempts+1)}

    def beam(self,width=32,node_limit=10000,top=5):
        """Bounded prefix beam for nonpositive log-potentials.
        No dense factor table; evaluate a factor when its final variable is
        assigned. Any dropped prefix makes the result explicitly truncated.
        """
        if min(width,node_limit,top)<1:raise ValueError("invalid limits")
        order=sorted(range(len(self.domains)),key=lambda i:(len(self.domains[i]),-len(self.incidence[i]),i))
        rank={v:i for i,v in enumerate(order)}
        ending=[[] for _ in order];base=0.
        for j,(scope,fn) in enumerate(self.terms):
            if scope:ending[max(rank[i] for i in scope)].append(j)
            else:
                v=fn(())
                if not math.isfinite(v) or v>0:raise ValueError("beam needs nonpositive factors")
                base+=v
        states=[(base,())];nodes=evaluations=0;dropped=0
        for depth,i in enumerate(order):
            new=[]
            for value,prefix in states:
                for v in self.domains[i]:
                    if self.injective and v in prefix:continue
                    if nodes>=node_limit:
                        return {"status":"truncated","reason":"node_limit","keys":[],"nodes":nodes,"factor_evals":evaluations,"dropped":dropped}
                    nodes+=1;p=prefix+(v,);key=[None]*len(order)
                    for j,x in enumerate(p):key[order[j]]=x
                    vals=[self.value(j,key) for j in ending[depth]]
                    if any(x>0 for x in vals):raise ValueError("beam needs nonpositive factors")
                    evaluations+=len(vals);new.append((value+math.fsum(vals),p))
            new.sort(key=lambda t:(-t[0],t[1]))
            dropped+=max(0,len(new)-width);states=new[:width]
            if not states:break
        keys=[]
        for _,p in states:
            if len(p)!=len(order):continue
            k=tuple(p[rank[i]] for i in range(len(order)))
            keys.append((self.score(k),k));evaluations+=len(self.terms)
        keys.sort(key=lambda t:(-t[0],t[1]))
        return {"status":"truncated" if dropped else ("exhaustive" if keys else "impossible"),
                "reason":"beam_width" if dropped else None,"keys":keys[:top],
                "nodes":nodes,"factor_evals":evaluations,"dropped":dropped}

def language_factors(messages,domains,alphabet,step,mode="periodic",order=4,injective=False):
    """Compile repeated conditional windows once; reset at each message.
    messages: lists of cipher indices for periodic, variable IDs for substitution.
    step receives a tuple of decoded letters (up to order), including current.
    For substitutions, domains are indices into alphabet, not necessarily injective.
    """
    if mode not in ("periodic","substitution") or order<1 or not alphabet or len(set(alphabet))!=len(alphabet):
        raise ValueError("invalid model")
    n=len(domains);L=len(alphabet);windows=Counter()
    for seq in messages:
        seq=list(seq)
        if any(not isinstance(x,int) or not 0<=x<(L if mode=="periodic" else n) for x in seq):
            raise ValueError("symbol outside domain")
        for i in range(len(seq)):
            j=max(0,i-order+1)
            signature=tuple((p%n,seq[p]) if mode=="periodic" else (seq[p],0) for p in range(j,i+1))
            windows[signature]+=1
    terms=[]
    for signature,count in sorted(windows.items()):
        scope=tuple(sorted({i for i,x in signature})); offsets={v:j for j,v in enumerate(scope)}
        def score(vals,signature=signature,count=count,offsets=offsets):
            letters=tuple(alphabet[(x-vals[offsets[i]])%L] if mode=="periodic" else alphabet[vals[offsets[i]]] for i,x in signature)
            return count*step(letters)
        terms.append((scope,score))
    if any(not isinstance(v,int) or not 0<=v<L for d in domains for v in d):raise ValueError("invalid key value")
    return Factors(domains,terms,injective)

def minimal_period(key):
    return next(tuple(key[:p]) for p in range(1,len(key)+1) if len(key)%p==0 and all(x==key[i%p] for i,x in enumerate(key)))
````

### experiments/chatgpt_mix25_gateway_test.json

````json
{
  "cpu_seconds": 0.021639691999999988,
  "homophonic": {
    "keys": [
      {
        "mapping": {
          "1": "A",
          "2": "B",
          "3": "C"
        },
        "score": -5.294258898106096,
        "test": [
          {
            "covered": 3,
            "image": "toy-test",
            "literal": "AB?C",
            "n": 4
          }
        ],
        "train": [
          {
            "covered": 12,
            "image": "toy-train",
            "literal": "ABACABACABAC",
            "n": 12
          }
        ]
      },
      {
        "mapping": {
          "1": "A",
          "2": "C",
          "3": "B"
        },
        "score": -5.388815283021085,
        "test": [
          {
            "covered": 3,
            "image": "toy-test",
            "literal": "AC?B",
            "n": 4
          }
        ],
        "train": [
          {
            "covered": 12,
            "image": "toy-train",
            "literal": "ACABACABACAB",
            "n": 12
          }
        ]
      },
      {
        "mapping": {
          "1": "A",
          "2": "C",
          "3": "C"
        },
        "score": -10.326692077008602,
        "test": [
          {
            "covered": 3,
            "image": "toy-test",
            "literal": "AC?C",
            "n": 4
          }
        ],
        "train": [
          {
            "covered": 12,
            "image": "toy-train",
            "literal": "ACACACACACAC",
            "n": 12
          }
        ]
      }
    ],
    "limits": "Retained keys only; no holdout plaintext used. Unknowns not assigned.",
    "search": {
      "leaves": 9,
      "nodes": 28,
      "pruned": 10,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 111
    },
    "symbols": [
      "1",
      "2",
      "3"
    ],
    "training_ids": [
      "toy-lang"
    ]
  },
  "injective": {
    "keys": [
      {
        "mapping": {
          "1": "A",
          "2": "B",
          "3": "C"
        },
        "score": -5.294258898106096,
        "test": [
          {
            "covered": 3,
            "image": "toy-test",
            "literal": "AB?C",
            "n": 4
          }
        ],
        "train": [
          {
            "covered": 12,
            "image": "toy-train",
            "literal": "ABACABACABAC",
            "n": 12
          }
        ]
      },
      {
        "mapping": {
          "1": "A",
          "2": "C",
          "3": "B"
        },
        "score": -5.388815283021085,
        "test": [
          {
            "covered": 3,
            "image": "toy-test",
            "literal": "AC?B",
            "n": 4
          }
        ],
        "train": [
          {
            "covered": 12,
            "image": "toy-train",
            "literal": "ACABACABACAB",
            "n": 12
          }
        ]
      }
    ],
    "limits": "Retained keys only; no holdout plaintext used. Unknowns not assigned.",
    "search": {
      "leaves": 2,
      "nodes": 6,
      "pruned": 0,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 28
    },
    "symbols": [
      "1",
      "2",
      "3"
    ],
    "training_ids": [
      "toy-lang"
    ]
  },
  "limits": "Synthetic only; no real prospective attestation.",
  "manifest_negative_tests": 4,
  "maxrss_kib": 16740,
  "status": "OK"
}
````

### experiments/chatgpt_mix25_gateway_test.py

````python
from pathlib import Path
import json,time,resource
from chatgpt_mix25_scope import load_scope
from chatgpt_mix25_engine import fit_substitution
from chatgpt_mix25_manifest import verify_manifest
E=Path(__file__).resolve().parent

def main():
    start=time.process_time();scope=load_scope(E)
    docs=[{"image":"toy-lang","texte_clair":"ABACABACABACABACABAC"}]
    train=[{"image":"toy-train","tokens":["1","2","1","3"]*3}]
    test=[{"image":"toy-test","tokens":["1","2","4","3"]}]
    e=fit_substitution(scope,train,test,docs,"ABC",anchors={"1":"A"},top=3)
    assert e["search"]["status"]=="exhaustive" and e["keys"][0]["mapping"]=={"1":"A","2":"B","3":"C"}
    assert e["keys"][0]["test"][0]["literal"]=="AB?C" and e["keys"][0]["test"][0]["covered"]==3
    h=fit_substitution(scope,train,test,docs,"ABC",injective=False,pair_penalty=.65,top=3)
    assert h["search"]["status"]=="exhaustive"
    assert fit_substitution(scope,train,test,docs,"AB")["search"]["status"]=="impossible"
    assert fit_substitution(scope,train,test,docs,"ABC",method="beam",width=1)["search"]["status"]=="truncated"
    rows=[{"image":"toy-lang","partition":"language","correspondence":"x","texte_clair":"ABAC"},
          {"image":"toy-dev","partition":"development","correspondence":"y","cipher":"1234"},
          {"image":"toy-final","partition":"final","correspondence":"z","cipher":"4321",
           "exposure":"unseen_attested","attestation":"synthetic example only"}]
    assert verify_manifest(scope,rows)["rows"]==3
    for replacement in ({"correspondence":"x"},{"cipher":"1234"},{"exposure":"unknown"},
                        {"image":"1879/18790114-Valentin.jpg"}):
        try:verify_manifest(scope,rows[:2]+[rows[-1]|replacement])
        except ValueError:pass
        else:raise AssertionError("manifest leakage accepted")
    try:fit_substitution(scope,train,[{"image":"1877/18770901-VTA.jpg","tokens":["1"]}],docs,"ABC")
    except ValueError:pass
    else:raise AssertionError("VTA accepted")
    print(json.dumps({"status":"OK","injective":e,"homophonic":h,"manifest_negative_tests":4,
       "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
       "limits":"Synthetic only; no real prospective attestation."},indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25_integration.json

````json
{
  "cpu_seconds": 0.20043223299999996,
  "language_diagnostic": {
    "en_ids": [
      "1885/18850621-G16.jpg",
      "external/TIMES18660907-Clay1561"
    ],
    "fr_ids": [
      "1875/18750110-DIVA.jpg",
      "1875/18750117-Emma.jpg",
      "1875/18750228-23.jpg",
      "1875/18750314-AVR.jpg"
    ],
    "limit": "Tiny uneven historical corpora. Local variants derived on target; diagnostic only, not validation or calibrated language selection.",
    "rank": [
      {
        "covered": 68,
        "key": "local_l_o_1_u",
        "language": "en",
        "literal": "WISHTHISKISSTOACCOMTANYYOUINTRAINTOMORROWMYDARLINGTHINKOFMEATMUCHASI",
        "mean_score": -2.899534804492234,
        "n": 68
      },
      {
        "covered": 68,
        "key": "local_l_o",
        "language": "en",
        "literal": "WISHTHISKISSTOACCOMTANYYOUINTRAINTOMORROWMYDARLINGTHINKOFMEATMBCHASI",
        "mean_score": -2.922094129488507,
        "n": 68
      },
      {
        "covered": 68,
        "key": "swap_5_6",
        "language": "en",
        "literal": "WESHTHESKESSTXACCXMTANYYOUENTRAENTXMORROWMYDARLENGTHENKXFMIATMBCHASE",
        "mean_score": -3.0555532334779767,
        "n": 68
      },
      {
        "covered": 68,
        "key": "42-1881",
        "language": "en",
        "literal": "WISHTHISKISSTXACCXMTANYYOUINTRAINTXMORROWMYDARLINGTHINKXFMEATMBCHASI",
        "mean_score": -3.0759781590383475,
        "n": 68
      },
      {
        "covered": 68,
        "key": "swap_f_m",
        "language": "en",
        "literal": "WISTHTISKISSHXACCXMHANYYOUINHRAINHXMORROWMYDARLINGHTINKXFMEAHMBCTASI",
        "mean_score": -3.1758681982137325,
        "n": 68
      },
      {
        "covered": 66,
        "key": "42",
        "language": "en",
        "literal": "WI?HTHISKISSTXACCXMTANYYOUINTRAINTXMORROWMYDARLIN?THINKXFMEATMBCHASI",
        "mean_score": -3.201314420289279,
        "n": 68
      },
      {
        "covered": 68,
        "key": "local_l_o_1_u",
        "language": "fr",
        "literal": "WISHTHISKISSTOACCOMTANYYOUINTRAINTOMORROWMYDARLINGTHINKOFMEATMUCHASI",
        "mean_score": -3.526077458352496,
        "n": 68
      },
      {
        "covered": 68,
        "key": "local_l_o",
        "language": "fr",
        "literal": "WISHTHISKISSTOACCOMTANYYOUINTRAINTOMORROWMYDARLINGTHINKOFMEATMBCHASI",
        "mean_score": -3.534099681613582,
        "n": 68
      },
      {
        "covered": 68,
        "key": "swap_5_6",
        "language": "fr",
        "literal": "WESHTHESKESSTXACCXMTANYYOUENTRAENTXMORROWMYDARLENGTHENKXFMIATMBCHASE",
        "mean_score": -3.6488876074522794,
        "n": 68
      },
      {
        "covered": 68,
        "key": "42-1881",
        "language": "fr",
        "literal": "WISHTHISKISSTXACCXMTANYYOUINTRAINTXMORROWMYDARLINGTHINKXFMEATMBCHASI",
        "mean_score": -3.7141775843034974,
        "n": 68
      },
      {
        "covered": 66,
        "key": "42",
        "language": "fr",
        "literal": "WI?HTHISKISSTXACCXMTANYYOUINTRAINTXMORROWMYDARLIN?THINKXFMEATMBCHASI",
        "mean_score": -3.771912223978175,
        "n": 68
      },
      {
        "covered": 68,
        "key": "swap_f_m",
        "language": "fr",
        "literal": "WISTHTISKISSHXACCXMHANYYOUINHRAINHXMORROWMYDARLINGHTINKXFMEAHMBCTASI",
        "mean_score": -3.811067241371429,
        "n": 68
      }
    ]
  },
  "limits": "81-key neighborhood around known CEAD; old exposed witnesses, no new independent key recovery.",
  "maxrss_kib": 17144,
  "periodic_control": {
    "candidate_space": 81,
    "domains": [
      [
        1,
        2,
        3
      ],
      [
        3,
        4,
        5
      ],
      [
        0,
        1,
        24
      ],
      [
        2,
        3,
        4
      ]
    ],
    "exact": {
      "keys": [
        {
          "key": [
            2,
            4,
            0,
            3
          ],
          "minimal_period": [
            2,
            4,
            0,
            3
          ],
          "score": -64.96890078189617,
          "test": [
            "SERAIJEUDISEPTHEURESAUCLUB"
          ],
          "train": [
            "TACHEZEVITERSANSREFUSEZ"
          ]
        },
        {
          "key": [
            2,
            4,
            0,
            2
          ],
          "minimal_period": [
            2,
            4,
            0,
            2
          ],
          "score": -70.38511408919035,
          "test": [
            "SERBIJEVDISFPTHFURETAUCMUB"
          ],
          "train": [
            "TACIEZEXITESSANTREFVSEZ"
          ]
        },
        {
          "key": [
            3,
            4,
            0,
            3
          ],
          "minimal_period": [
            3,
            4,
            0,
            3
          ],
          "score": -71.66916638496677,
          "test": [
            "RERAHJEUCISEOTHETRESZUCLTB"
          ],
          "train": [
            "SACHDZEVHTERRANSQEFUREZ"
          ]
        },
        {
          "key": [
            1,
            4,
            0,
            3
          ],
          "minimal_period": [
            1,
            4,
            0,
            3
          ],
          "score": -73.55712870599446,
          "test": [
            "TERAJJEUEISEQTHEVRESBUCLVB"
          ],
          "train": [
            "UACHFZEVJTERTANSSEFUTEZ"
          ]
        },
        {
          "key": [
            2,
            4,
            1,
            2
          ],
          "minimal_period": [
            2,
            4,
            1,
            2
          ],
          "score": -74.8856490411954,
          "test": [
            "SEQBIJDVDIRFPTGFURDTAUBMUB"
          ],
          "train": [
            "TABIEZDXITDSSAMTREEVSEY"
          ]
        }
      ],
      "limits": "Top-k retained keys only; exhaustion means exact top-k in declared domains, not all equivalent keys. No holdout plaintext used.",
      "search": {
        "leaves": 19,
        "nodes": 88,
        "pruned": 40,
        "reason": null,
        "status": "exhaustive",
        "table_evals": 579
      },
      "test_exact": [
        true,
        false,
        false,
        false,
        false
      ],
      "test_ids": [
        "1887/18871101-VE.jpg"
      ],
      "train_equivalence": [
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "SERAIJEUDISEPTHEURESAUCLUB"
              ]
            }
          ],
          "train": [
            "TACHEZEVITERSANSREFUSEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  0,
                  2
                ]
              ],
              "test": [
                "SERBIJEVDISFPTHFURETAUCMUB"
              ]
            }
          ],
          "train": [
            "TACIEZEXITESSANTREFVSEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  3,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "RERAHJEUCISEOTHETRESZUCLTB"
              ]
            }
          ],
          "train": [
            "SACHDZEVHTERRANSQEFUREZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  1,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "TERAJJEUEISEQTHEVRESBUCLVB"
              ]
            }
          ],
          "train": [
            "UACHFZEVJTERTANSSEFUTEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  1,
                  2
                ]
              ],
              "test": [
                "SEQBIJDVDIRFPTGFURDTAUBMUB"
              ]
            }
          ],
          "train": [
            "TABIEZDXITDSSAMTREEVSEY"
          ]
        }
      ],
      "training_ids": [
        "1875/18750110-DIVA.jpg",
        "1875/18750117-Emma.jpg",
        "1875/18750228-23.jpg",
        "1875/18750314-AVR.jpg"
      ]
    },
    "expected_test": "SERAIJEUDISEPTHEURESAUCLUB",
    "historical_key": [
      2,
      4,
      0,
      3
    ],
    "narrow_beam": {
      "keys": [
        {
          "key": [
            2,
            4,
            0,
            3
          ],
          "minimal_period": [
            2,
            4,
            0,
            3
          ],
          "score": -64.96890078189617,
          "test": [
            "SERAIJEUDISEPTHEURESAUCLUB"
          ],
          "train": [
            "TACHEZEVITERSANSREFUSEZ"
          ]
        },
        {
          "key": [
            2,
            4,
            0,
            2
          ],
          "minimal_period": [
            2,
            4,
            0,
            2
          ],
          "score": -70.38511408919035,
          "test": [
            "SERBIJEVDISFPTHFURETAUCMUB"
          ],
          "train": [
            "TACIEZEXITESSANTREFVSEZ"
          ]
        },
        {
          "key": [
            3,
            4,
            0,
            3
          ],
          "minimal_period": [
            3,
            4,
            0,
            3
          ],
          "score": -71.66916638496677,
          "test": [
            "RERAHJEUCISEOTHETRESZUCLTB"
          ],
          "train": [
            "SACHDZEVHTERRANSQEFUREZ"
          ]
        },
        {
          "key": [
            1,
            4,
            0,
            3
          ],
          "minimal_period": [
            1,
            4,
            0,
            3
          ],
          "score": -73.55712870599446,
          "test": [
            "TERAJJEUEISEQTHEVRESBUCLVB"
          ],
          "train": [
            "UACHFZEVJTERTANSSEFUTEZ"
          ]
        }
      ],
      "limits": "Top-k retained keys only; exhaustion means exact top-k in declared domains, not all equivalent keys. No holdout plaintext used.",
      "search": {
        "dropped": 21,
        "factor_evals": 356,
        "nodes": 36,
        "reason": "beam_width",
        "status": "truncated"
      },
      "test_exact": [
        true,
        false,
        false,
        false
      ],
      "test_ids": [
        "1887/18871101-VE.jpg"
      ],
      "train_equivalence": [
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "SERAIJEUDISEPTHEURESAUCLUB"
              ]
            }
          ],
          "train": [
            "TACHEZEVITERSANSREFUSEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  0,
                  2
                ]
              ],
              "test": [
                "SERBIJEVDISFPTHFURETAUCMUB"
              ]
            }
          ],
          "train": [
            "TACIEZEXITESSANTREFVSEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  3,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "RERAHJEUCISEOTHETRESZUCLTB"
              ]
            }
          ],
          "train": [
            "SACHDZEVHTERRANSQEFUREZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  1,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "TERAJJEUEISEQTHEVRESBUCLVB"
              ]
            }
          ],
          "train": [
            "UACHFZEVJTERTANSSEFUTEZ"
          ]
        }
      ],
      "training_ids": [
        "1875/18750110-DIVA.jpg",
        "1875/18750117-Emma.jpg",
        "1875/18750228-23.jpg",
        "1875/18750314-AVR.jpg"
      ]
    },
    "wide_beam": {
      "keys": [
        {
          "key": [
            2,
            4,
            0,
            3
          ],
          "minimal_period": [
            2,
            4,
            0,
            3
          ],
          "score": -64.96890078189617,
          "test": [
            "SERAIJEUDISEPTHEURESAUCLUB"
          ],
          "train": [
            "TACHEZEVITERSANSREFUSEZ"
          ]
        },
        {
          "key": [
            2,
            4,
            0,
            2
          ],
          "minimal_period": [
            2,
            4,
            0,
            2
          ],
          "score": -70.38511408919035,
          "test": [
            "SERBIJEVDISFPTHFURETAUCMUB"
          ],
          "train": [
            "TACIEZEXITESSANTREFVSEZ"
          ]
        },
        {
          "key": [
            3,
            4,
            0,
            3
          ],
          "minimal_period": [
            3,
            4,
            0,
            3
          ],
          "score": -71.66916638496677,
          "test": [
            "RERAHJEUCISEOTHETRESZUCLTB"
          ],
          "train": [
            "SACHDZEVHTERRANSQEFUREZ"
          ]
        },
        {
          "key": [
            1,
            4,
            0,
            3
          ],
          "minimal_period": [
            1,
            4,
            0,
            3
          ],
          "score": -73.55712870599446,
          "test": [
            "TERAJJEUEISEQTHEVRESBUCLVB"
          ],
          "train": [
            "UACHFZEVJTERTANSSEFUTEZ"
          ]
        },
        {
          "key": [
            2,
            4,
            1,
            2
          ],
          "minimal_period": [
            2,
            4,
            1,
            2
          ],
          "score": -74.8856490411954,
          "test": [
            "SEQBIJDVDIRFPTGFURDTAUBMUB"
          ],
          "train": [
            "TABIEZDXITDSSAMTREEVSEY"
          ]
        }
      ],
      "limits": "Top-k retained keys only; exhaustion means exact top-k in declared domains, not all equivalent keys. No holdout plaintext used.",
      "search": {
        "dropped": 0,
        "factor_evals": 3252,
        "nodes": 120,
        "reason": null,
        "status": "exhaustive"
      },
      "test_exact": [
        true,
        false,
        false,
        false,
        false
      ],
      "test_ids": [
        "1887/18871101-VE.jpg"
      ],
      "train_equivalence": [
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "SERAIJEUDISEPTHEURESAUCLUB"
              ]
            }
          ],
          "train": [
            "TACHEZEVITERSANSREFUSEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  0,
                  2
                ]
              ],
              "test": [
                "SERBIJEVDISFPTHFURETAUCMUB"
              ]
            }
          ],
          "train": [
            "TACIEZEXITESSANTREFVSEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  3,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "RERAHJEUCISEOTHETRESZUCLTB"
              ]
            }
          ],
          "train": [
            "SACHDZEVHTERRANSQEFUREZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  1,
                  4,
                  0,
                  3
                ]
              ],
              "test": [
                "TERAJJEUEISEQTHEVRESBUCLVB"
              ]
            }
          ],
          "train": [
            "UACHFZEVJTERTANSSEFUTEZ"
          ]
        },
        {
          "holdout_predictions": [
            {
              "keys": [
                [
                  2,
                  4,
                  1,
                  2
                ]
              ],
              "test": [
                "SEQBIJDVDIRFPTGFURDTAUBMUB"
              ]
            }
          ],
          "train": [
            "TABIEZDXITDSSAMTREEVSEY"
          ]
        }
      ],
      "training_ids": [
        "1875/18750110-DIVA.jpg",
        "1875/18750117-Emma.jpg",
        "1875/18750228-23.jpg",
        "1875/18750314-AVR.jpg"
      ]
    }
  }
}
````

### experiments/chatgpt_mix25_integration.py

````python
"""Small real-data integration; explicitly retrospective, not a new blind benchmark."""
from pathlib import Path
import json,time,resource
from chatgpt_mix25_scope import load_scope
from chatgpt_mix25_engine import fit_periodic,rank_frozen
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"

def main():
    start=time.process_time();scope=load_scope(E)
    fr=["1875/18750110-DIVA.jpg","1875/18750117-Emma.jpg","1875/18750228-23.jpg","1875/18750314-AVR.jpg"]
    en=["1885/18850621-G16.jpg"]
    want=set(fr+en);rows={}
    for line in (R/"Audit/donnees/annonces.jsonl").open():
        r=json.loads(line)
        if r["image"] in want:rows[r["image"]]=r
        if set(rows)==want:break
    assert set(rows)==want
    t=json.loads((E/"chatgpt_mix21_times.json").read_text())["clay_1561"]
    english=[rows[i] for i in en]+[{"image":"external/TIMES18660907-Clay1561","texte_clair":t["projection_reverse_JJ"]}]
    french=[rows[i] for i in fr]
    train=[{"image":"1886/18860629-CH.jpg","cipher":"Veckgd ezkyeu uenvtifyuiz"}]
    test=[{"image":"1887/18871101-VE.jpg","cipher":"uirdk neyfm shry hhxvev cz coxf"}]
    expected="SERAIJEUDISEPTHEURESAUCLUB"
    alphabet="ABCDEFGHIJKLMNOPQRSTUVXYZ"
    domains=[[1,2,3],[3,4,5],[0,1,24],[2,3,4]]
    exact=fit_periodic(scope,train,test,french,alphabet,domains,method="exact",top=5,table_limit=3000,node_limit=500)
    wide=fit_periodic(scope,train,test,french,alphabet,domains,method="beam",top=5,width=81,node_limit=500)
    narrow=fit_periodic(scope,train,test,french,alphabet,domains,method="beam",top=5,width=4,node_limit=500)
    assert exact["search"]["status"]==wide["search"]["status"]=="exhaustive"
    assert narrow["search"]["status"]=="truncated"
    assert [r["key"] for r in exact["keys"]]==[r["key"] for r in wide["keys"]]
    for result in (exact,wide,narrow):
        result["test_exact"]=[r["test"]== (expected,) for r in result["keys"]]
    # Historical 42-1881, fixed before viewing candidate. Language scores
    # only diagnostic because local variants were already proposed on this ad.
    base=dict(zip("0123456789bcdefghijlmnst","lbfcdi ea mopnkrty wuvxhjq s".replace(" ",""),strict=True))
    k=base|{"a":"g","o":"l","q":"s"}
    target=json.loads((E/"chatgpt_mix25_targets.json").read_text())["english_1881"]
    candidates={"42":base,"42-1881":k,"local_l_o":k|{"l":"o"},
                "local_l_o_1_u":k|{"l":"o","1":"u"},
                "swap_5_6":k|{"5":k["6"],"6":k["5"]},
                "swap_f_m":k|{"f":k["m"],"m":k["f"]}}
    rank=rank_frozen(scope,target,{"fr":french,"en":english},candidates)
    print(json.dumps({"periodic_control":{"domains":domains,"candidate_space":81,"historical_key":[2,4,0,3],
       "exact":exact,"wide_beam":wide,"narrow_beam":narrow,"expected_test":expected},
       "language_diagnostic":{"rank":rank,"fr_ids":fr,"en_ids":en+["external/TIMES18660907-Clay1561"],
          "limit":"Tiny uneven historical corpora. Local variants derived on target; diagnostic only, not validation or calibrated language selection."},
       "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
       "limits":"81-key neighborhood around known CEAD; old exposed witnesses, no new independent key recovery."},ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25_lm.py

````python
"""Sparse smoothed conditional model. Fit explicit authorized documents only."""
from collections import Counter
import math
from chatgpt_mix25_scope import canon

class HistoricalLM:
    def __init__(self,rows,scope,excluded_ids=(),alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ",order=4,alpha=8.):
        if not alphabet or len(set(alphabet))!=len(alphabet) or order<1 or alpha<=0:
            raise ValueError("invalid model")
        self.alphabet=alphabet;self.order=order;self.alpha=alpha
        self.count=[Counter() for _ in range(order)]
        self.total=[Counter() for _ in range(order)]
        self.ids=[];seen=set();self.characters=0
        # Reject, rather than silently include, any blocked training input.
        excluded=set(excluded_ids)
        for row in rows:
            if scope.blocked(row) or row.get("image") in excluded:
                raise ValueError("excluded training document")
            if not row.get("image"):raise ValueError("document ID required")
            s="".join(c for c in canon(row["texte_clair"]) if c in alphabet)
            if not s or s in seen:continue
            seen.add(s);self.ids.append(row["image"]);self.characters+=len(s)
            for i in range(len(s)):
                for n in range(1,min(order,i+1)+1):
                    g=s[i-n+1:i+1]
                    self.count[n-1][g]+=1;self.total[n-1][g[:-1]]+=1
        if not self.characters:raise ValueError("empty training set")
    def probability(self,window):
        s="".join(window)[-self.order:]
        if not s or any(c not in self.alphabet for c in s):raise ValueError("bad window")
        p=(self.count[0][s[-1]]+1)/(self.characters+len(self.alphabet))
        for n in range(2,len(s)+1):
            g=s[-n:];p=(self.count[n-1][g]+self.alpha*p)/(self.total[n-1][g[:-1]]+self.alpha)
        return p
    def step(self,window):return math.log(self.probability(window))
````

### experiments/chatgpt_mix25_manifest.py

````python
"""Fail-closed prospective split audit. No corpus fit or automatic execution."""
from chatgpt_mix25_scope import canon

def verify_manifest(scope,rows):
    ids=set();groups={};texts={};ciphers={}
    for r in rows:
        im=r.get("image");split=r.get("partition");corr=r.get("correspondence")
        if not im or im in ids or not corr or split not in ("language","development","final"):
            raise ValueError("missing/duplicate ID, correspondence, or partition")
        if scope.blocked(r):raise ValueError("VTA or quarantined alias")
        ids.add(im)
        if corr in groups and groups[corr]!=split:raise ValueError("correspondence leakage")
        groups[corr]=split
        if split=="final" and (r.get("exposure")!="unseen_attested" or not r.get("attestation")):
            raise ValueError("final exposure not attested")
        for field,index in (("texte_clair",texts),("cipher",ciphers)):
            if not isinstance(r.get(field),str):continue
            value=canon(r[field])
            if not value:continue
            if value in index and index[value]!=split:raise ValueError("exact duplicate leakage")
            index[value]=split
    return {"rows":len(ids),"correspondences":len(groups),"status":"structural_checks_passed",
            "limits":"Attestation must be independently verified; exact duplicates only, paraphrases/reprints still need review."}
````

### experiments/chatgpt_mix25_protocol.md

````text
# MIX25 — deferred research and prospective validation

Status: PREPARED, NOT RUN for all substantial experiments below. Battery sample
is still empty; a temperature value from CPU or a manual snapshot is insufficient.
Use one low-priority worker, genuine refreshed battery measurements, checkpoints,
pause at 40 C, resume <=39 C, ceiling 40.5 C. No autonomous sensor bridge has
been verified. No process may start a heavy job on this manifest alone.

## Data gateway and exposure
- Use chatgpt_mix25_scope.Scope with the immutable MIX24 archive. It excludes
  19 proven VTA records and quarantines two additional Valentin signature IDs.
  Keep all originals, quarantine reversible. Apply to language fitting, target
  selection, case lists, validation and aggregation, not only result filtering.
- Explicit IDs and correspondence clusters required. Use
  chatgpt_mix25_manifest.verify_manifest; reject train/final overlap, exact
  duplicate ciphertext/plaintext and unattested exposure. It cannot itself
  prove independence or attest historical exposure. Old broad corpus training
  makes retrospective data unsuitable for a claimed fresh final benchmark.
- Obtain fresh independently transcribed references; freeze full IDs, hashes,
  grouping, training corpus, model, scoring/selection criteria, seed and budgets
  before revealing references. Do not select variants on heldout plaintext.
- Split language docs by source/correspondence, include French/English and
  Portuguese when justified. Normalize conditional likelihood per fixed input
  length; calibrate across language/genre on development data only. Keep
  unknown coverage and literal exactness distinct from score.

## Generalist ablation (deferred)
- Shared engine chatgpt_mix25_engine.py: scope-checked periodic and substitution
  fitting, exact branch-and-bound, beam and seeded local moves, unknown heldout
  tokens explicit. Factor tables limited, beam truncation and local heuristic
  status explicit. Compare at same scored factor/move budgets; also measure
  wall/user CPU, RSS, accepted moves, exact ad recovery, macro family accuracy,
  covered errors, unknowns, conditional nulls and independent false positives.
- V1 versus V2 separate frequency/conditional score, homophone pair penalty
  0/0.65, KL 0/1.25, temperature schedule. KL count-update and native checkpoint
  integration still TODO; do not claim new native performance. Dense factor
  tables unsuitable for unconstrained large alphabets: use sparse/local
  scoring or reduce domains by genuine anchors.
- Report all retained keys, train equivalence versus distinct test projections.
  Exact top-k is not exhaustive enumeration of all equivalent keys. Minimal
  periods normalized, cross-period selection needs separately frozen MDL cost.
- Variable-width token segmentation via trie DAG, explicit unknown span
  grammar, fixed input normalization, capped edges/states. Compare against
  MIX24 mean-per-output-letter objective only under a common heldout metric.
  Word CSP with pairwise consistency, homophone/injective modes and explicit
  node/check/solution caps. Extend word model to contractions, omitted spaces,
  multiple words per token via frozen grammar; don't infer arbitrary lexicon.

## Family-specific discriminants (deferred beyond small executed probes)
- Jane: preserve 229/230 positions, 52 observed, 38 anchors, 14 additional,
  28 absent, unresolved printed 1925. No re-enumeration of known splits or
  1,253-ad/84-issue/256-issue scans. Third independently sourced witness
  required to constrain vowel interval boundaries.
- NUM1900: Codex owns 11 values and NUM1900-MATIN; 23=L/V, 21=H proposed,
  15 unknown, first numeral damaged. No repeat of 210 completions or 19
  image reviews. Matin 16 July 1900 #5986 image page 6 required, no claim of
  letter found.
- OPQ/Linette/5-Souci: old strict one-group=one-word results do not reject all
  substitutions. Freeze alternate morphological segmentation grammar on
  independent controls, then test cross-date constraints; no repeat of the
  98,252 affine/vowel cases or strict dictionaries.
- MIG/BMA: use observed runs, preserve separators; old 5x5 refuted by 55111111.
  Compare latent token grammar against observed-boundary models with date-
  clustered reserved ads; evaluate known nonterminal groups, not clear/end
  markers. No lexical mapping from a grammar score. M1/B4/M9: prior simple
  B4->M9 n-gram transfer failed; use constrained code-table hypotheses and
  context evidence, hold out whole correspondence when possible. Keep G2,
  G4, D8, D6, G5, N6, N8, MOC unresolved.
- V/BODI: preserve 55 ads and witness; constrain temporal/position classes
  using fixed date predictions, no forced meaning from weak score. P-C
  existing code YMS and date hypothesis not rerun.
- AIM/Landais: use 1,345 acquired coordinates, sparse physical entries; A.14
  reverse page/rank test yields only sparse hits, no match. New document
  acquisition only with discriminating page/coordinate evidence, not repeat
  Deltheil or intercalary tests. n1 and 77/90/5225/444 retain prior anchors.
- English 18810609-8: independent facsimile review of l/1/i, f/b, 7f/7t;
  local l=O supported by recurrence, 1=U only once and contradicted as
  universal rule by historical 173d=BACK. Do not integrate without review.
- Other MIX25 negative probes: three late LC15, two additional J/M,
  mixed 25 and A.14. Avoid repeating frozen keys without new evidence.
````

### experiments/chatgpt_mix25_review.json

````json
{
  "additional_fixed_key_probes": [
    {
      "cipher": "zfkqfkepkehg-33",
      "image": "1881/18811016-J.jpg",
      "projections": {
        "42-1881": "?t?st?r??rwy-cc",
        "J-E-1880": "phnuhn?tn??i-??"
      },
      "sha256": "d865590d6c152cf3420c4997c25518ec282fbec4de04f4e3d677d0851bc6f88d"
    },
    {
      "cipher": "67c2b955606117661b200613j6v423b265m42317231617 2316d6o436p474129516b4236m2006f92",
      "image": "1882/18820714-M.jpg",
      "projections": {
        "42": "eanfpoiielebbaeebpfllebcve?dfcpfeihdfcbafcbeba fcbeke?dce?dadbfoibepdfcehflletof",
        "42-1881": "eanfpoiielebbaeebpfllebcve?dfcpfeihdfcbafcbeba fcbekeldce?dadbfoibepdfcehflletof"
      },
      "sha256": "2cfc0d9ea75c4ca831884f91aa9777b4bc3960c1e06186703485baadc94fdd50"
    }
  ],
  "catalogue_status": null,
  "conflicting_known_control": {
    "cipher": "173d",
    "historical": "back",
    "image": "1881/18811208-42.jpg",
    "proposed_1_U": "uack"
  },
  "glyph_hypotheses": [
    {
      "cipher": "H5qm fm5t d5tt fl 733l8f7cg g9i 5c fe75c fl 89ee9h 8g 47e05ca fm5cd l2 86 7f 813m 7t 5",
      "hypothesis": "distinct l and 1, both local values proposed",
      "literal": "wish this kiss to accomtany you in train to morrow my darling think of me at much as i"
    },
    {
      "cipher": "H5qm fm5t d5tt fl 733l8f7cg g9i 5c fe75c fl 89ee9h 8g 47e05ca fm5cd l2 86 7f 8i3m 7t 5",
      "hypothesis": "final printed 1 could instead be i; no change to 1 needed",
      "literal": "wish this kiss to accomtany you in train to morrow my darling think of me at much as i"
    },
    {
      "cipher": "H5qm fm5t d5tt f1 73318f7cg g9i 5c fe75c f1 89ee9h 8g 47e05ca fm5cd 12 86 7f 813m 7t 5",
      "hypothesis": "l and 1 are actually same glyph; assign O to both",
      "literal": "wish this kiss to accomtany you in train to morrow my darling think of me at moch as i"
    }
  ],
  "homophone_membership_check": 68,
  "image": "1881/18810609-8.jpg",
  "limits": "Distinct glyphs not certified; 1=U conflicts with known 1=B. No correction of printed ACCOMTANY or AT. New source candidate pending independent review.",
  "source_status": "non-resolus"
}
````

### experiments/chatgpt_mix25_review.py

````python
"""Second, explicit ambiguity audit of the new 1881 English candidate.
No image enhancement/OCR; the original facsimile is retained for review.
"""
from pathlib import Path
import json,re,hashlib
from chatgpt_mix25_scope import load_scope
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
scope=load_scope(E)
x=json.loads((E/"chatgpt_mix25_targets.json").read_text())["english_1881"]
base=dict(zip("0123456789bcdefghijlmnst","lbfcdi ea mopnkrty wuvxhjq s".replace(" ",""),strict=True))
k=base|{"a":"g","o":"l","q":"s"}
def project(s,m):return "".join(m.get(c.lower(),"?") if c.isascii() and c.isalnum() else c for c in s)
ct=x["cipher"];literal=project(ct,k|{"l":"o","1":"u"})
assert literal==x["local_l_o_1_u"]["literal"]
# A local mapping is not a universal modification of the historical key.
control={"image":"1881/18811208-42.jpg","cipher":"173d","historical":project("173d",k),
         "proposed_1_U":project("173d",k|{"1":"u"})}
assert control["historical"]=="back" and control["proposed_1_U"]=="uack"
hypotheses=[
 {"hypothesis":"distinct l and 1, both local values proposed","cipher":ct,"literal":literal},
 {"hypothesis":"final printed 1 could instead be i; no change to 1 needed",
  "cipher":ct.replace("813m","8i3m"),"literal":project(ct.replace("813m","8i3m"),k|{"l":"o"})},
 {"hypothesis":"l and 1 are actually same glyph; assign O to both",
  "cipher":ct.replace("l","1"),"literal":project(ct.replace("l","1"),k|{"1":"o"})}]
# No unique inverse for homophones; membership is the appropriate mechanical
# check, not arbitrary re-encipherment choosing one homophone.
local=k|{"l":"o","1":"u"}
p=[c.lower() for c in ct if c.isascii() and c.isalnum()]
q=[local[c] for c in p]
inv={}
for c,v in local.items():inv.setdefault(v,set()).add(c)
assert all(c in inv[v] for c,v in zip(p,q))
# Two further small, facsimile-read negative probes using fixed source keys.
extra=[]
jkey=dict(zip("bdfgjklnopqtvwxz","cfhimnorstuaevjp",strict=True))
for im,s,keys in [
    ("1881/18811016-J.jpg","zfkqfkepkehg-33",{"42-1881":k,"J-E-1880":jkey}),
    ("1882/18820714-M.jpg","67c2b955606117661b200613j6v423b265m42317231617 2316d6o436p474129516b4236m2006f92",{"42-1881":k,"42":base})]:
    assert not scope.blocked_id(im)
    extra.append({"image":im,"cipher":s,"sha256":hashlib.sha256((R/"01_Cryptogrammes"/im).read_bytes()).hexdigest(),
                  "projections":{n:project(s,m) for n,m in keys.items()}})
# Verify absent from the source plaintext and catalogue at this snapshot.
meta=R/"Audit/donnees/annonces.jsonl";cat=R/"07_Decouvertes/preuves/lectures.jsonl"
source=next(r for r in map(json.loads,meta.open()) if r["image"]==x["image"])
assert source["texte_clair"] is None and source["statut_source"]=="non-resolus"
assert not any(r["image"]==x["image"] for r in map(json.loads,cat.open()))
print(json.dumps({"image":x["image"],"source_status":source["statut_source"],"catalogue_status":None,
 "glyph_hypotheses":hypotheses,"conflicting_known_control":control,"homophone_membership_check":len(p),
 "additional_fixed_key_probes":extra,
 "limits":"Distinct glyphs not certified; 1=U conflicts with known 1=B. No correction of printed ACCOMTANY or AT. New source candidate pending independent review."},ensure_ascii=False,indent=2,sort_keys=True))
````

### experiments/chatgpt_mix25_scope.py

````python
"""Generalist dataset gateway; only explicit specialized export bypasses it."""
from pathlib import Path
import json,re,unicodedata
from chatgpt_mix24_scope import specialized,is_vta

def canon(s):
    return "".join(re.findall("[A-Z0-9]+",unicodedata.normalize("NFKD",s.upper().replace("Œ","OE"))))

class Scope:
    def __init__(self,archive):
        self.ids=frozenset(archive["image_ids"])
        if len(self.ids)!=19 or len(archive["metadata"])!=19 or len(archive["catalogue"])!=19:
            raise ValueError("unexpected VTA snapshot; audit before training")
        self.texts=frozenset(canon(r[field]) for r in archive["metadata"]+archive["catalogue"]
                             for field in ("texte_clair","clair_litteral","lecture_editee")
                             if isinstance(r.get(field),str) and canon(r[field]))
        # A confirmed VTA variant appears as Valentin, not VTA, in the archive.
        # Quarantine matching signature aliases conservatively, without adding
        # them to the historical 19-record archive or claiming key identity.
        self.aliases=frozenset({"VALENTIN"})
        self.stems=frozenset(Path(i).stem.upper() for i in self.ids)
    def blocked_id(self,image):
        stem=Path(str(image)).stem.upper()
        return is_vta(image) or stem in self.stems or any(
            stem==a or stem.endswith("-"+a) for a in self.aliases)
    def blocked(self,row):
        return self.blocked_id(row.get("image","")) or specialized(row) or any(
            isinstance(row.get(f),str) and canon(row[f]) in self.texts
            for f in ("texte_clair","clair_litteral","lecture_editee"))
    def partition(self,rows):
        accepted,rejected=[],[]
        for r in rows: (rejected if self.blocked(r) else accepted).append(r)
        return accepted,rejected
    def cases(self,cases):
        """Refuse entire case if any ID/name belongs to VTA (no partial leakage)."""
        accepted,rejected={},{}
        for name,case in cases.items():
            ids=case.get("train_ids",[])+case.get("test_ids",[])
            bad=self.blocked_id(name) or any(self.blocked_id(i) for i in ids)
            (rejected if bad else accepted)[name]=case
        return accepted,rejected

def load_scope(root):
    return Scope(json.loads((Path(root)/"chatgpt_mix24_vta_specialized.json").read_text()))
````

### experiments/chatgpt_mix25_segments.py

````python
"""Trie + exact k-best DAG segmentation, explicit unknown policies.
The score is additive per input position (fixed denominator across paths).
Unknown spans are retained with their raw token and never acquire a letter.
"""
from collections import defaultdict
import math

class Trie:
    def __init__(self,key):
        self.root={}
        for token,char in sorted(key.items()):
            if not token or len(char)!=1 or char in "^$?":raise ValueError("invalid token")
            node=self.root
            for c in token:node=node.setdefault(c,{})
            node[None]=char
    def matches(self,s,i):
        node=self.root;out=[];probes=0
        for j in range(i,len(s)):
            probes+=1;node=node.get(s[j])
            if node is None:break
            if None in node:out.append((s[i:j+1],node[None],True))
        return out,probes

def decode(s,key,step,top=5,edge_limit=10000,state_limit=5000,unknown="never",
           unknown_spans=None,unknown_penalty=8.,token_penalty=0.):
    """Fixed input-length normalization, no preference from averaging by
    variable output length. EOS scored explicitly; 'all' permits unknowns
    even when known prefixes exist; 'fallback' only if no known prefix.
    unknown_spans(s,i) must yield positive lengths for the declared grammar.
    """
    if unknown not in ("never","fallback","all") or min(top,edge_limit,state_limit)<1 or not s:
        raise ValueError("invalid bounds/policy")
    if min(unknown_penalty,token_penalty)<0 or not math.isfinite(unknown_penalty+token_penalty):
        raise ValueError("invalid penalty")
    trie=Trie(key);dp=defaultdict(dict);dp[0][("^^^",0)]=[(0.,"",(),0)]
    live=1;peak=1;edges=probes=0
    def capped(reason):
        return {"status":"truncated","reason":reason,"paths":[],"edges":edges,"probes":probes,"peak_states":peak}
    for i in range(len(s)):
        states=dp.pop(i,{})
        if not states:continue
        matches,pr=trie.matches(s,i);probes+=pr
        if unknown=="all" or (unknown=="fallback" and not matches):
            sizes=sorted(set(unknown_spans(s,i) if unknown_spans else (1,)))
            if any(not isinstance(n,int) or not 1<=n<=len(s)-i for n in sizes):raise ValueError("invalid unknown span")
            matches += [(s[i:i+n],"?",False) for n in sizes]
        for (ctx,n),paths in states.items():
            live-=len(paths)
            for value,plain,tokens,covered in paths:
                for token,char,known in matches:
                    if edges>=edge_limit:return capped("edge_limit")
                    edges+=1;j=i+len(token)
                    score=value+step(ctx,char)-token_penalty-(0 if known else unknown_penalty*len(token))
                    if not math.isfinite(score):raise ValueError("nonfinite score")
                    state=((ctx+char)[-3:],n+1)
                    dest=dp[j].setdefault(state,[])
                    candidate=(score,plain+char,tokens+((token,known),),covered+(len(token) if known else 0))
                    dest.append(candidate);dest.sort(key=lambda t:(-t[0],-t[3],t[1],t[2]))
                    if len(dest)>top:dest.pop()
                    else:live+=1
                    peak=max(peak,live)
                    if live>state_limit:return capped("state_limit")
    result=[]
    for (ctx,n),paths in dp.get(len(s),{}).items():
        for v,p,t,c in paths:
            total=v+step(ctx,"$")
            if not math.isfinite(total):raise ValueError("nonfinite EOS")
            result.append({"text":p,"tokens":[x for x,b in t],"known":[b for x,b in t],
                           "covered":c,"score":total/len(s),"total":total,"roundtrip":"".join(x for x,b in t)==s})
    result.sort(key=lambda x:(-x["score"],-x["covered"],x["text"],x["tokens"],x["known"]))
    return {"status":"exhaustive" if result else "impossible","paths":result[:top],"edges":edges,"probes":probes,"peak_states":peak}
````

### experiments/chatgpt_mix25_segments_test.json

````json
{
  "oracle_cases": 90,
  "trie_probes": 3,
  "naive_token_checks": 102,
  "cpu_seconds": 0.009148077000000004,
  "maxrss_kib": 14772,
  "status": "OK",
  "limits": "Synthetic only; exact paths under fixed additive objective and declared unknown policy; probe count is not timing."
}
````

### experiments/chatgpt_mix25_segments_test.py

````python
import json,itertools,math,time,resource
from chatgpt_mix25_segments import decode,Trie

def step(ctx,c):
    return -0.5 if c=="A" else (-0.8 if c=="B" else (-1.0 if c=="$" else -2.0))

def brute(s,key,unknown):
    rows=[]
    def rec(i,ctx,v,p,t,k,coverage):
        if i==len(s):
            rows.append((v+step(ctx,"$"),coverage,p,t,k));return
        m=[(w,c,True) for w,c in sorted(key.items()) if s.startswith(w,i)]
        if unknown=="all" or unknown=="fallback" and not m:m.append((s[i],"?",False))
        for w,c,b in m:
            rec(i+len(w),(ctx+c)[-3:],v+step(ctx,c)-(0 if b else 8*len(w)),p+c,t+(w,),k+(b,),coverage+len(w)*b)
    rec(0,"^^^",0.,"",(),(),0)
    return sorted(rows,key=lambda x:(-x[0],-x[1],x[2],x[3],x[4]))

def main():
    start=time.process_time();cases=0
    for n in range(1,5):
        for z in itertools.product("12",repeat=n):
            s="".join(z);key={"1":"A","11":"A","12":"B"}
            for mode in ("never","fallback","all"):
                r=decode(s,key,step,top=3,unknown=mode)
                expected=brute(s,key,mode)[:3]
                actual=[(x["total"],x["covered"],x["text"],tuple(x["tokens"]),tuple(x["known"])) for x in r["paths"]]
                assert len(actual)==len(expected)
                for a,b in zip(actual,expected):
                    assert math.isclose(a[0],b[0],abs_tol=1e-10) and a[1:]==b[1:]
                cases+=1
    assert decode("12",{"1":"A"},step)["status"]=="impossible"
    r=decode("12",{"1":"A"},step,unknown="all",unknown_spans=lambda s,i:range(1,len(s)-i+1),top=10)
    assert any(p["tokens"]==["12"] and p["text"]=="?" for p in r["paths"])
    assert all(p["roundtrip"] for p in r["paths"])
    assert decode("1111",{"1":"A","11":"B"},step,edge_limit=1)["status"]=="truncated"
    assert decode("1111",{"1":"A","11":"B"},step,state_limit=1)["status"]=="truncated"
    # 100 irrelevant tokens demonstrate trie probes rather than repeated
    # full-table checks; not a timing benchmark.
    key={str(i):"B" for i in range(100,200)}|{"0":"A","00":"A"}
    t=Trie(key);s="00000";matches,probes=t.matches(s,0)
    assert len(matches)==2 and probes< len(key)
    print(json.dumps({"oracle_cases":cases,"trie_probes":probes,"naive_token_checks":len(key),
       "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
       "status":"OK","limits":"Synthetic only; exact paths under fixed additive objective and declared unknown policy; probe count is not timing."},indent=2))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25_targets.json

````json
{
  "25_mixed": {
    "image": "1891/18911216-25.jpg",
    "note": "Header 2 superscript 5; mixed units, not compatible as a pure alphabetic Vigenere cipher without extra assumptions.",
    "printed_body": "A X B 243 6 A X 590 34Y595 38Y519 9ABX 90 12i296 13P198 I V X 852 35 F 110 2MB461",
    "sha256": "dd2872596311b0f5f67159ce78e20de5eac63941cb4ecf831acb8441ef99e4cc",
    "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1891/18911216-25.jpg"
  },
  "A14_1876": {
    "ads": [
      {
        "groups": 74,
        "image": "1876/18760325-A.jpg",
        "projections": [
          {
            "covered": 0,
            "hits": [],
            "model": "direct-left"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "direct-right"
          },
          {
            "covered": 2,
            "hits": [
              {
                "coordinate": "523.18",
                "printed": [
                  18,
                  523
                ],
                "words": [
                  "Surabondance"
                ]
              },
              {
                "coordinate": "329.2",
                "printed": [
                  2,
                  329
                ],
                "words": [
                  "Leur (pronom)"
                ]
              }
            ],
            "model": "rank-page-left"
          },
          {
            "covered": 2,
            "hits": [
              {
                "coordinate": "397a2",
                "printed": [
                  2,
                  397
                ],
                "words": [
                  "Parasol"
                ]
              },
              {
                "coordinate": "329a2",
                "printed": [
                  2,
                  329
                ],
                "words": [
                  "Levûre"
                ]
              }
            ],
            "model": "rank-page-right"
          }
        ],
        "sha256": "ceb52bc31931befce41eda544e227951880a6459d52e3f4c341c605eb61ca7d3",
        "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760325-A.jpg",
        "transcription": "7,338 - 6,117 - 24,74 - 9,439 - 16,80 et 9,439 - 18,111 - 13,41 de si 8,162 - 16,31 - je suis 23,490 - 13,288 - 8,439 - 24,524 aille 23,74 de 20,549 - 8,152 - 16,286 il n’en est 2,397 - 12,19 du 7,355 - 24,524 - 5,352 - 16,340 finissent par 13,531 - 18,415 - 15,480 - 23,278 - 20,340 qui va me 15,516 - 20,54 - 10,334 - 14,335 - pas de 1,311 - 18,508 ni de 18,523 - 6,117 - 24,74 - 5,110 - 9,403 me serait 13,531 - 18,402 - c’est une 20,227 - je 18,497 - 9,44 qu’elle ne soit pas 13,531 - 5,335 et je 11,514 15,224 avec 8,355 - 3,516 - 24,524 - 12,360 - 23,128 qui 14,233 à 10,521 et à 12,375 - 6,117 - 16,218 - je 22,207 le 21,545 - 13,216 - 18,348 mettant 20,54 - 10,334 - 25,107 [paraîtra] 2,329 - 21,545 - 13,216 - 26,192 sait 10,438 je pourrai 9,167 - 7,376 - 22,207"
      },
      {
        "groups": 4,
        "image": "1876/18760326-A.jpg",
        "projections": [
          {
            "covered": 0,
            "hits": [],
            "model": "direct-left"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "direct-right"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "rank-page-left"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "rank-page-right"
          }
        ],
        "sha256": "b628b2ff8b91efaf7b0e1d88e165309db44691bfb737f03d59f211bba1031089",
        "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760326-A.jpg",
        "transcription": "23,547 Figaro 10,202 21,545 13,216"
      },
      {
        "groups": 4,
        "image": "1876/18760329-A.jpg",
        "projections": [
          {
            "covered": 0,
            "hits": [],
            "model": "direct-left"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "direct-right"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "rank-page-left"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "rank-page-right"
          }
        ],
        "sha256": "78f904bca16f3b4597fb4a208f8737727c96b5261a28caec8f795a20360591fe",
        "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760329-A.jpg",
        "transcription": "23,547 Figaro 10,202 21,545 13,216"
      },
      {
        "groups": 4,
        "image": "1876/18760331-A.jpg",
        "projections": [
          {
            "covered": 0,
            "hits": [],
            "model": "direct-left"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "direct-right"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "rank-page-left"
          },
          {
            "covered": 0,
            "hits": [],
            "model": "rank-page-right"
          }
        ],
        "sha256": "e293bc3c97067e46ca5700f365a6eeb44bf06c8cd688cc7a53433959ce01d5b2",
        "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760331-A.jpg",
        "transcription": "23,547 Figaro 10,202 21,545 13,216"
      }
    ],
    "distinct_pairs": 63,
    "first_range": [
      1,
      26
    ],
    "limit": "Mixed code and clear, one correspondence; short bodies are republications, not independent samples. Four fixed direct/reversed Landais projections, sparse physical entries; no dictionary identity inferred.",
    "occurrences": 86,
    "repeats": [
      {
        "count": 5,
        "pair": [
          21,
          545
        ]
      },
      {
        "count": 5,
        "pair": [
          13,
          216
        ]
      },
      {
        "count": 3,
        "pair": [
          6,
          117
        ]
      },
      {
        "count": 3,
        "pair": [
          24,
          524
        ]
      },
      {
        "count": 3,
        "pair": [
          13,
          531
        ]
      },
      {
        "count": 3,
        "pair": [
          23,
          547
        ]
      },
      {
        "count": 3,
        "pair": [
          10,
          202
        ]
      },
      {
        "count": 2,
        "pair": [
          24,
          74
        ]
      },
      {
        "count": 2,
        "pair": [
          9,
          439
        ]
      },
      {
        "count": 2,
        "pair": [
          20,
          54
        ]
      },
      {
        "count": 2,
        "pair": [
          10,
          334
        ]
      },
      {
        "count": 2,
        "pair": [
          22,
          207
        ]
      }
    ],
    "second_range": [
      19,
      549
    ],
    "shared_long_short": [
      [
        21,
        545
      ],
      [
        13,
        216
      ]
    ]
  },
  "LC15_later": [
    {
      "42-1881": "?ugj?hyush??d?cs?su?u?;gl",
      "LC15": "fgqz?engoef?f?aofogjg?;qs",
      "cipher": "rianvmgitmrv4w3trtiuik;ao",
      "coverage_42": {
        "covered": 16,
        "n": 24
      },
      "coverage_LC15": {
        "covered": 20,
        "n": 24
      },
      "image": "1881/18810816-LC15.jpg",
      "sha256": "7960cebb09367b632370800b5bd02365366fe0cabd119e15a81a29ddf14809db",
      "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810816-LC15.jpg"
    },
    {
      "42-1881": "suyu?? rsh?rnf?ru?yw?ug; gno?l",
      "LC15": "ogng?? ?oef??ld?g?nc?gq; q?t?s",
      "cipher": "Tigik? etmrec2peivghwia; ac9vo",
      "coverage_42": {
        "covered": 20,
        "n": 26
      },
      "coverage_LC15": {
        "covered": 17,
        "n": 26
      },
      "image": "1881/18810830-LC15.jpg",
      "sha256": "8a3c65549671e7d43a90efc752e2ad6090ff9c4f462415e5e01ee87056c62de2",
      "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810830-LC15.jpg"
    },
    {
      "42-1881": "ljs ?j; ?qsmrrg?orfik?f?ejkshrru?gl",
      "LC15": "szo dz; ?bxp??qft?lmu?l?rzuoe??g?qs",
      "cipher": "Ont pn; zsq8eear9e25dw2?6ndtmeeivao",
      "coverage_42": {
        "covered": 26,
        "n": 31
      },
      "coverage_LC15": {
        "covered": 23,
        "n": 31
      },
      "image": "1881/18810918-LC15.jpg",
      "sha256": "bc2354ff06a5cc4b76432360b12823418341812b53c83f889f1501390ece8986",
      "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810918-LC15.jpg"
    }
  ],
  "english_1881": {
    "cipher": "H5qm fm5t d5tt fl 733l8f7cg g9i 5c fe75c fl 89ee9h 8g 47e05ca fm5cd l2 86 7f 813m 7t 5",
    "constraints": [
      "fl repeated twice, l2, and 733l8f7cg support l=O if glyph l is correct; l originally X",
      "1=U would give MUCH but occurs once; glyph 1/I/i needs independent visual review",
      "ACCOMTANY and AT retained; ACCOMPANY and AS need printed symbol substitutions, not silent normalization",
      "capital H case-normalized; two printed lines treated as continuous groups"
    ],
    "image": "1881/18810609-8.jpg",
    "local_l_o_1_u": {
      "literal": "wish this kiss to accomtany you in train to morrow my darling think of me at much as i",
      "occurrences_1": [
        78
      ]
    },
    "local_l_to_o": {
      "literal": "wish this kiss to accomtany you in train to morrow my darling think of me at mbch as i",
      "occurrences": [
        16,
        21,
        42,
        68
      ]
    },
    "perturbations": [
      {
        "literal": "wesh thes kess tx accxmtany you en traen tx morrow my darleng thenk xf mi at mbch as e",
        "swap": [
          "5",
          "6"
        ]
      },
      {
        "literal": "wist htis kiss hx accxmhany you in hrain hx morrow my darling htink xf me ah mbct as i",
        "swap": [
          "f",
          "m"
        ]
      },
      {
        "literal": "wish this kiss tx accxotany ymu in train tx omrrmw oy darling think xf oe at obch as i",
        "swap": [
          "9",
          "8"
        ]
      }
    ],
    "published_or_catalogue_control": {
      "cipher": "m7bbg 749e6 g9i",
      "image": "1881/18811208-42.jpg",
      "limit": "Existing partial catalogue ad, same year, possible shared correspondent; no evidence of independence or local l/1 variant.",
      "literal": "happy adore you"
    },
    "sha256": "7af25c4ee8077af3f6c0e89a1e06deb78c22e4dd047d98d9d3ca57c8fcf0e57e",
    "source_url": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810609-8.jpg",
    "status": "strong English candidate under known 42 family plus uncertain local values; independent review required",
    "variants": {
      "42": {
        "covered": 66,
        "literal": "wi?h this kiss tx accxmtany you in train tx morrow my darlin? think xf me at mbch as i",
        "n": 68
      },
      "42-1881": {
        "covered": 68,
        "literal": "wish this kiss tx accxmtany you in train tx morrow my darling think xf me at mbch as i",
        "n": 68
      },
      "42b": {
        "covered": 62,
        "literal": "wi?h this kiss tx accxmtany y?? in train tx m?rr?w my darlin? think xf me at mbch as i",
        "n": 68
      },
      "42bis": {
        "covered": 63,
        "literal": "wi?h this kiss tx accxmtany y?? in train tx m?rr?w my darling think xf me at mbch as i",
        "n": 68
      },
      "42bis-q": {
        "covered": 64,
        "literal": "wish this kiss tx accxmtany y?? in train tx m?rr?w my darling think xf me at mbch as i",
        "n": 68
      }
    }
  },
  "limits": "Facsimile transcriptions, case-folding explicit; proposed variant not validated independently. No catalogue edit.",
  "sources": {
    "landais_key": "628272ec6efb8ab2657d89393c3f2f134cd21da4c438b0284b79c3393edf6caf",
    "systemes.json": "e6946a386667f4c480fb76fd0ab83fcc3fe26eef5063f6345d7ab8e191d1339e"
  }
}
````

### experiments/chatgpt_mix25_targets.py

````python
"""Frozen-key transfer on a few new facsimile transcriptions.
No fitting except two explicitly marked local hypotheses on the English ad.
No OCR, language model, broad scan, or changes to the catalogue.
"""
from pathlib import Path
import json,re,hashlib,collections
from chatgpt_mix25_scope import load_scope
E=Path(__file__).resolve().parent
R=E.parents[1]/"Figaro"
scope=load_scope(E)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def evidence(im):
    if scope.blocked_id(im):raise ValueError("excluded target")
    p=R/"01_Cryptogrammes"/im
    return {"image":im,"source_url":"https://www.apprendre-en-ligne.net/crypto/Figaro/"+im,"sha256":sha(p)}
def project(s,key):
    return "".join(key.get(c.lower(),"?") if c.isascii() and c.isalnum() else c for c in s)
def coverage(s,k):
    chars=[c.lower() for c in s if c.isascii() and c.isalnum()]
    return {"n":len(chars),"covered":sum(c in k for c in chars)}
# Explicit 42 / 42b tables are published at codes.php and stored locally.
# Copy from their tabulated rows, not from the proposed English plaintext.
base=dict(zip("0123456789bcdefghijlmnst","lbfcdi ea mopnkrty wuvxhjq s".replace(" ",""),strict=True))
b42=dict(zip("012345678bcdefghjlmnprst","lbfcdi eampnkrtywvxhj uoqs".replace(" ",""),strict=True))
# Validate against actual local published tables, no reconstructed source.
system_path=R/"Audit/donnees/systemes.json"
systems={r["nom"]:r for r in json.loads(system_path.read_text())}
def table(name):
    return {t:y["texte"] for x,y in zip(*systems[name]["tables"][0])
            for t in x["texte"].split("/") if x["texte"]!="chiffré" and y["texte"]}
assert base==table("42") and b42==table("42b")
k1881=base|{"a":"g","o":"l","q":"s"}
keys={"42":base,"42b":b42,"42-1881":k1881,
      "42bis":b42|{"a":"g","o":"l"},
      "42bis-q":b42|{"a":"g","o":"l","q":"s"}}
im="1881/18810609-8.jpg"
cipher="H5qm fm5t d5tt fl 733l8f7cg g9i 5c fe75c fl 89ee9h 8g 47e05ca fm5cd l2 86 7f 813m 7t 5"
english=evidence(im)|{"cipher":cipher,"variants":{n:{"literal":project(cipher,k),**coverage(cipher,k)} for n,k in keys.items()}}
local=k1881|{"l":"o"}
local2=local|{"1":"u"}
english["local_l_to_o"]={"literal":project(cipher,local),"occurrences":[i for i,c in enumerate(cipher) if c=="l"]}
english["local_l_o_1_u"]={"literal":project(cipher,local2),"occurrences_1":[i for i,c in enumerate(cipher) if c=="1"]}
english["constraints"]=["fl repeated twice, l2, and 733l8f7cg support l=O if glyph l is correct; l originally X",
                        "1=U would give MUCH but occurs once; glyph 1/I/i needs independent visual review",
                        "ACCOMTANY and AT retained; ACCOMPANY and AS need printed symbol substitutions, not silent normalization",
                        "capital H case-normalized; two printed lines treated as continuous groups"]
assert project("g9i",k1881)=="you" and project("m7bbg",k1881)=="happy"
english["published_or_catalogue_control"]={"image":"1881/18811208-42.jpg",
    "cipher":"m7bbg 749e6 g9i","literal":project("m7bbg 749e6 g9i",k1881),
    "limit":"Existing partial catalogue ad, same year, possible shared correspondent; no evidence of independence or local l/1 variant."}
# Perturb the frozen 42-1881 mapping by swapping each of three frequent symbol pairs.
english["perturbations"]=[]
for a,b in (("5","6"),("f","m"),("9","8")):
    p=k1881|{a:k1881[b],b:k1881[a]}
    english["perturbations"].append({"swap":[a,b],"literal":project(cipher,p)})
english["status"]="strong English candidate under known 42 family plus uncertain local values; independent review required"
# Later LC15 ads excluded from the old recuit's aligned data. Preserve unknown
# symbols, no key changes, no claim of temporal continuity.
lc=dict(zip("9670mo3g5iu82dyshptqalnr4b","trisesanmgjplumbcdoxqhzffg",strict=True))
lc_targets=[
("1881/18810816-LC15.jpg","rianvmgitmrv4w3trtiuik;ao"),
("1881/18810830-LC15.jpg","Tigik? etmrec2peivghwia; ac9vo"),
("1881/18810918-LC15.jpg","Ont pn; zsq8eear9e25dw2?6ndtmeeivao")]
lc_results=[]
for im,s in lc_targets:
    lc_results.append(evidence(im)|{"cipher":s,"LC15":project(s,lc),"42-1881":project(s,k1881),
                                   "coverage_LC15":coverage(s,lc),"coverage_42":coverage(s,k1881)})
# A.14.1 is an explicitly mixed clear/code text; the neighboring short
# A.14.2/3/4 repeat the same body. Transcribed from the four facsimiles.
A=[
("1876/18760325-A.jpg","7,338 - 6,117 - 24,74 - 9,439 - 16,80 et 9,439 - 18,111 - 13,41 de si 8,162 - 16,31 - je suis 23,490 - 13,288 - 8,439 - 24,524 aille 23,74 de 20,549 - 8,152 - 16,286 il n’en est 2,397 - 12,19 du 7,355 - 24,524 - 5,352 - 16,340 finissent par 13,531 - 18,415 - 15,480 - 23,278 - 20,340 qui va me 15,516 - 20,54 - 10,334 - 14,335 - pas de 1,311 - 18,508 ni de 18,523 - 6,117 - 24,74 - 5,110 - 9,403 me serait 13,531 - 18,402 - c’est une 20,227 - je 18,497 - 9,44 qu’elle ne soit pas 13,531 - 5,335 et je 11,514 15,224 avec 8,355 - 3,516 - 24,524 - 12,360 - 23,128 qui 14,233 à 10,521 et à 12,375 - 6,117 - 16,218 - je 22,207 le 21,545 - 13,216 - 18,348 mettant 20,54 - 10,334 - 25,107 [paraîtra] 2,329 - 21,545 - 13,216 - 26,192 sait 10,438 je pourrai 9,167 - 7,376 - 22,207"),
("1876/18760326-A.jpg","23,547 Figaro 10,202 21,545 13,216"),
("1876/18760329-A.jpg","23,547 Figaro 10,202 21,545 13,216"),
("1876/18760331-A.jpg","23,547 Figaro 10,202 21,545 13,216")]
landais=json.loads((E/"chatgpt_key15_landais_key.json").read_text())
assert landais["coordinates"]==1345
Aresults=[];counts=collections.Counter()
for im,s in A:
    pairs=[tuple(map(int,m)) for m in re.findall(r"(\d+),(\d+)",s)]
    counts.update(pairs)
    projections=[]
    for label,reverse,sep in (("direct-left",False,"."),("direct-right",False,"a"),("rank-page-left",True,"."),("rank-page-right",True,"a")):
        coords=[f"{b if reverse else a}{sep}{a if reverse else b}" for a,b in pairs]
        entries=[list(landais["entries"].get(c,{})) for c in coords]
        projections.append({"model":label,"covered":sum(bool(v) for v in entries),
                            "hits":[{"printed":list(p),"coordinate":c,"words":v} for p,c,v in zip(pairs,coords,entries) if v]})
    Aresults.append(evidence(im)|{"transcription":s,"groups":len(pairs),"projections":projections})
# No exhaustive page-offset/coordinate permutation or re-acquisition of Landais.
assert A[1][1]==A[2][1]==A[3][1]
# Distinguish the three repeat printings from three independent witnesses.
numeric={"ads":Aresults,"distinct_pairs":len(counts),"occurrences":sum(counts.values()),
         "first_range":[min(a for a,b in counts),max(a for a,b in counts)],
         "second_range":[min(b for a,b in counts),max(b for a,b in counts)],
         "shared_long_short":[list(p) for p in ((21,545),(13,216))],
         "repeats":[{"pair":list(p),"count":n} for p,n in counts.most_common() if n>1],
         "limit":"Mixed code and clear, one correspondence; short bodies are republications, not independent samples. Four fixed direct/reversed Landais projections, sparse physical entries; no dictionary identity inferred."}
# Similar numeric signature 25 is not evidence of the known periodic alphabet.
mixed=evidence("1891/18911216-25.jpg")|{"printed_body":"A X B 243 6 A X 590 34Y595 38Y519 9ABX 90 12i296 13P198 I V X 852 35 F 110 2MB461",
    "note":"Header 2 superscript 5; mixed units, not compatible as a pure alphabetic Vigenere cipher without extra assumptions."}
# Only frozen keys, no new model fitting.
print(json.dumps({"english_1881":english,"LC15_later":lc_results,"A14_1876":numeric,"25_mixed":mixed,
                  "sources":{"systemes.json":sha(system_path),"landais_key":sha(E/"chatgpt_key15_landais_key.json")},
                  "limits":"Facsimile transcriptions, case-folding explicit; proposed variant not validated independently. No catalogue edit."},ensure_ascii=False,indent=2,sort_keys=True))
````

### experiments/chatgpt_mix25_test.json

````json
{
  "cpu_seconds": 0.041776228000000026,
  "limits": "Tiny synthetic tests; evaluation count not a corpus-level runtime gain. No thermal sensor.",
  "local": {
    "accepted": 13,
    "attempts": 78,
    "factor_evals": 602,
    "full_rescore_evals": 790
  },
  "maxrss_kib": 16652,
  "periodic": {
    "brute_keys": 16,
    "distinct_factors": 9,
    "exact": {
      "keys": [
        [
          -20.306762880761028,
          [
            1,
            1
          ]
        ],
        [
          -20.402002668609658,
          [
            1,
            2
          ]
        ],
        [
          -21.514486464052585,
          [
            1,
            0
          ]
        ]
      ],
      "leaves": 7,
      "nodes": 17,
      "pruned": 6,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 132
    },
    "raw_windows": 20
  },
  "pruning": {
    "exact": {
      "keys": [
        [
          0.0,
          [
            0,
            0,
            0,
            0,
            0
          ]
        ]
      ],
      "leaves": 1,
      "nodes": 21,
      "pruned": 15,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 20
    },
    "full_keys": 1024
  },
  "status": "OK",
  "word": {
    "checks": 112,
    "nodes": 7,
    "pruned": 10,
    "solutions": 2
  }
}
````

### experiments/chatgpt_mix25_test.py

````python
"""Tiny independent oracles. No large language corpus and no heavy search."""
import json,math,itertools,random,time,resource
from pathlib import Path
from chatgpt_mix25_scope import load_scope
from chatgpt_mix25_factor import Factors,language_factors,minimal_period
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25_words import solve
from chatgpt_mix24_primitives import segment_decode
E=Path(__file__).resolve().parent

def run():
    start=time.process_time()
    scope=load_scope(E)
    assert scope.blocked({"image":"1878/18781226-Valentin.jpg"})
    assert scope.blocked({"image":"1879/18790114-Valentin.jpg"})
    assert scope.blocked({"image":"alternate.jpg","family":"V. T. A."})
    assert not scope.blocked({"image":"toy-42.jpg"})
    x,y=scope.cases({"good":{"train_ids":["toy"]},"alias":{"test_ids":["18781226-Valentin"]}})
    assert list(x)==["good"] and list(y)==["alias"]
    alphabet="ABCD"; rows=[{"image":"toy-1","texte_clair":"ABACABACABAC"},
                            {"image":"toy-2","texte_clair":"ABACABADABAC"}]
    lm=HistoricalLM(rows,scope,alphabet=alphabet,order=3)
    for ctx in ("","A","AB","DD"):
        assert abs(sum(lm.probability(ctx+c) for c in alphabet)-1)<1e-12
    try: HistoricalLM(rows+[{"image":"1877/18770901-VTA.jpg","texte_clair":"ABCD"}],scope,alphabet=alphabet)
    except ValueError:pass
    else:raise AssertionError("VTA accepted")
    # Independent reference scorer, including boundaries and repeated windows.
    seqs=[[1,3,1,1,1,3,1,1,1,3,1,1],[1,3,1,2,1,3,1,1]]
    d=[range(4)]*2
    f=language_factors(seqs,d,alphabet,lm.step,order=3)
    def score(key):
        return math.fsum(lm.step(p[max(0,i-2):i+1]) for seq in seqs
                         for p in [[alphabet[(x-key[i%2])%4] for i,x in enumerate(seq)]]
                         for i in range(len(p)))
    brute=sorted(((score(k),k) for k in itertools.product(*d)),key=lambda t:(-t[0],t[1]))
    exact=f.exact(top=3)
    assert exact["status"]=="exhaustive" and [k for s,k in exact["keys"]]==[k for s,k in brute[:3]]
    assert all(abs(s-t)<1e-10 for (s,k),(t,l) in zip(exact["keys"],brute))
    assert f.exact(table_limit=1)["status"]=="truncated"
    assert f.exact(node_limit=1)["status"]=="truncated"
    # Factor branch pruning on a separable synthetic objective, with exact oracle.
    g=Factors([range(4)]*5,[((i,),lambda v:-float(v[0])) for i in range(5)])
    b=g.exact(top=1)
    assert b["keys"]==[(0.,(0,0,0,0,0))] and b["pruned"]>0
    assert g.exact(top=1,node_limit=2)["status"]=="truncated"
    assert Factors([[0],[0]],[],injective=True).exact()["status"]=="impossible"
    # Incremental recuit: verify every returned key against full score.
    sub=language_factors([[0,1,0,2]*4,[3,1,3,2]*3], [range(4)]*4,alphabet,lm.step,mode="substitution",order=2,injective=True)
    loc=sub.local((0,1,2,3),moves=120,seed=2501)
    assert loc["status"]=="heuristic" and loc["factor_evals"]<loc["full_rescore_evals"]
    assert all(sub.valid(k) and abs(sub.score(k)-s)<1e-10 for s,k in loc["keys"])
    assert loc==sub.local((0,1,2,3),moves=120,seed=2501)
    homo=language_factors([[0,1,2,0,1,2]],[range(4)]*3,alphabet,lm.step,mode="substitution",order=2)
    assert homo.valid((0,0,1)) and not sub.valid((0,0,1,2))
    assert minimal_period((4,2,0,3)*2)==(4,2,0,3)
    # Word constraint solver against all injections; lexicon independent of solver.
    groups=[(1,2,1),(2,3),(3,1)];lex=["ABA","ACA","BC","CA","AB","BA","CB"]
    def words(k):return ["".join(k[x-1] for x in g) for g in groups]
    expected={tuple(zip((1,2,3),k)) for k in itertools.permutations("ABC") if all(w in lex for w in words(k))}
    c=solve(groups,lex)
    assert c["status"]=="exhaustive" and {tuple(sorted(k.items())) for k in c["keys"]}==expected
    assert solve([(1,1)],["AB"])["status"]=="impossible"
    assert solve([(1,2)],["AA"],injective=False)["keys"]==[{1:"A",2:"A"}]
    assert solve([(1,2)],["AA"],injective=True)["status"]=="impossible"
    assert solve(groups,lex,check_limit=1)["status"]=="truncated"
    assert solve(groups,lex,node_limit=1)["status"]=="truncated"
    # A realistic failure of a fixed-word model: a plausible fragment is not evidence.
    assert solve([(1,2,3)],["A","AB"])["status"]=="impossible"
    out={"status":"OK","periodic":{"exact":exact,"brute_keys":len(brute),"distinct_factors":len(f.terms),"raw_windows":sum(map(len,seqs))},
         "pruning":{"full_keys":4**5,"exact":b},"local":{"factor_evals":loc["factor_evals"],"full_rescore_evals":loc["full_rescore_evals"],"attempts":loc["attempts"],"accepted":loc["accepted"]},
         "word":{"solutions":len(expected),"nodes":c["nodes"],"checks":c["checks"],"pruned":c["pruned"]},
         "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
         "limits":"Tiny synthetic tests; evaluation count not a corpus-level runtime gain. No thermal sensor."}
    return out
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
````

### experiments/chatgpt_mix25_words.py

````python
"""Exact bounded word constraints with arc consistency and shared-token domains."""
from collections import defaultdict
def mapping(g,w,injective):
    d={};r={}
    for x,c in zip(g,w):
        if x in d and d[x]!=c or injective and c in r and r[c]!=x:return None
        d[x]=c;r[c]=x
    return d

def solve(groups,lexicon,injective=True,node_limit=1000,check_limit=10000,solution_limit=100):
    if min(node_limit,check_limit,solution_limit)<1:raise ValueError("invalid bounds")
    groups=tuple(dict.fromkeys(tuple(g) for g in groups))
    bank=defaultdict(list)
    for w in sorted(set(lexicon)):bank[len(w)].append(w)
    pools={};checks=nodes=pruned=0;stop=None;solutions=set()
    for g in groups:
        pool=[]
        for w in bank[len(g)]:
            if checks>=check_limit:return {"status":"truncated","reason":"check_limit","keys":[],"checks":checks,"nodes":0}
            checks+=1;d=mapping(g,w,injective)
            if d is not None:pool.append(d)
        pools[g]=pool
    def compatible(a,b):
        nonlocal checks,stop
        if checks>=check_limit:stop="check_limit";return False
        checks+=1
        if any(x in b and b[x]!=v for x,v in a.items()):return False
        return not injective or len(set((a|b).values()))==len(a|b)
    def walk(pools,key):
        nonlocal nodes,pruned,stop
        if stop:return
        if nodes>=node_limit:stop="node_limit";return
        nodes+=1
        pools={g:list(p) for g,p in pools.items()}
        # Pairwise consistency, including all-different conflicts across disjoint groups.
        changed=True
        while changed:
            changed=False
            for g in pools:
                old=pools[g];new=[]
                for a in old:
                    if compatible(a,key) and all(any(compatible(a,b) for b in pools[h]) for h in pools if h!=g):new.append(a)
                    if stop:return
                if len(new)!=len(old):changed=True;pruned+=len(old)-len(new);pools[g]=new
                if not new:return
        if not pools:
            k=tuple(sorted(key.items()))
            if k not in solutions and len(solutions)>=solution_limit:stop="solution_limit";return
            solutions.add(k);return
        g=min(pools,key=lambda g:(len(pools[g]),-len(g),g))
        rest={h:p for h,p in pools.items() if h!=g}
        for a in pools[g]:
            walk(rest,key|a)
            if stop:return
    walk(pools,{})
    return {"status":"truncated" if stop else ("exhaustive" if solutions else "impossible"),"reason":stop,
            "keys":[dict(k) for k in sorted(solutions)],"nodes":nodes,"checks":checks,"pruned":pruned}
````

### reports/chatgpt-campagne-025.sha256

````text
21a5aa69d1729bfee78849e190eeed29f5f379245162f1516d76e0e59b45a188  experiments/chatgpt_mix25_audit.json
124292b7c588e4779f322491afc4058bce151b9f23f2cbdcff8214f3c20e82a9  experiments/chatgpt_mix25_audit.py
dac7e55b70b4533cc19df5641cb2db9861c19224bda3eadffda614831db4a9cb  experiments/chatgpt_mix25_engine.py
17596abce072cc621fc77fe8f041017010287e755b6d8fc2f49a802e33a4ce54  experiments/chatgpt_mix25_factor.py
742ea29125c83750704e931a1c3cf4335087c1bd8088adbfcbb549f7393b6841  experiments/chatgpt_mix25_gateway_test.json
a9e21b90b82ac7ca5557c8ee06cf47fbd81a1ee47ab94b216e974006ca8ec9e8  experiments/chatgpt_mix25_gateway_test.py
d8dd4f1ad33a9a2e98771a3b540a436da7507745de1bf509f8fd1f46e08b1aa5  experiments/chatgpt_mix25_integration.json
1acc9a2bc113883fafb4eea1a99f7a5a1dc2a2063383fd22bc321bd2478040d7  experiments/chatgpt_mix25_integration.py
027e8a619c4d98d43f99634820d20bb2786199548dcb351bdc3190825cd1cb1a  experiments/chatgpt_mix25_lm.py
c86843373cfdb85f152a0197d5f82b0a19fba91af3c8322e615d86a370377abe  experiments/chatgpt_mix25_manifest.py
9b8a14f0c12b34cc31ac74242962d9b0664ebf1d79c1a212d3c927251e588f5e  experiments/chatgpt_mix25_protocol.md
ff9ee640e2494dd87880f5aa091d39614a58355ab81c05f7df644824e62dba4d  experiments/chatgpt_mix25_review.json
b2d4af584b7e1bfe16a16c14b2ef9f5bf657f26ab8491dedbbb33bf1cd690b01  experiments/chatgpt_mix25_review.py
5b721b192c833734c5a4680a80fa4f3db3bfc117cd776b7af40282eff028b614  experiments/chatgpt_mix25_scope.py
cd42d35649c8c61df8dafe249e6b20641f97660f688b4a5e9b9deafd5f112320  experiments/chatgpt_mix25_segments.py
68f120e72dfb91f775d5a65dc087e98e20056cb457f76a4058844af8a0924778  experiments/chatgpt_mix25_segments_test.json
7f33c0632d33ebc8c4de631291c6bb8f5183ea7c92b5f572dfbfc8382f52c241  experiments/chatgpt_mix25_segments_test.py
9c8704910afdeb71e06ead6152cfa967bceed78eb74694cea52e455769fdd9f4  experiments/chatgpt_mix25_targets.json
a7cb1cba040179c3ffb1139c28ff70e0acaedff0097815c3cbf7df2bbbb64724  experiments/chatgpt_mix25_targets.py
44b755aa65cf84ea3482ae92075900687557c55ea9c44a25b886ec57d2070d04  experiments/chatgpt_mix25_test.json
7d55e81c9b552e26587477552dd58a596a935b8c23031e9dd4fcd94bf7f9d5e2  experiments/chatgpt_mix25_test.py
eb615e6880aa91f70f714c87ccb5e229d21e676dcf687191a28b34b9396309c3  experiments/chatgpt_mix25_words.py
ef732893ed668b00eeba40e05fb3e28170f3dbbc9a8757ecb5f2575256ec9fc6  reports/chatgpt-campagne-025.md
````

