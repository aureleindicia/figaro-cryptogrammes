# Anbie 1882 — certificats ordinaux conjoints exacts après filtrage de classe

Run GitHub Actions `46153594565` **réussi** (test initial `46153538558` échoué par crochet de liste manquant, correctif de syntaxe conservé dans l'historique); code `joint_ordinal_certificates.py`, source du solveur `ordinal_classes.py`, sorties `joint-ordinal-results-46153594565.json` archivées au commit `e8c000e54ffb505a9d70e92a0547a77399f61af3`. Le jeu original de possibilités `ordinal-results-46150425709.json` est gelé et certifié SHA-256 `4dcf86157197e9d69ecb231bd43d0e255c30b40781a14b426f4efb0d9270f90c`.

## Méthode et domaine

Le script utilise le **même constructeur ordinal** et la même programmation dynamique de masques que `ordinal_classes.py`, sans relancer les 6 minutes d'énumération de toutes les lectures individuelles. Les quatre couples auxiliaires sont figés dans le fichier avant exécution; chaque mot testé est présent dans sa liste individuelle déjà gelée. Le contrôle conjoint ajoute simultanément toutes les contraintes de rangs de `CNAOIT` et de `NBSOE`, recherche les complétions disjointes, construit pour les cas positifs une affectation explicite de classes et contrôle l'aller-retour **sur ces deux groupes**. L'exception N→O/V est limitée au modèle `single_N_alias`, sans correction du V de MNOEV.

| Couple auxiliaire CNAOIT/NBSOE | Complétions exactes « leave conflict unlabelled » | Complétions « single N alias » |
|---|---:|---:|
| GRANCS / LIGNE | **0** | **0** |
| DRANCS / LBGNE | **0** | **0** |
| GRANCS / LBGNE | **0** | **0** |
| DRANCS / LIGNE | **16 588** | **61 516** |

Un certificat d'affectation explicite pour DRANCS/LIGNE est conservé dans le JSON. Exemple en mode `leave_conflict_unlabelled` : `C=BD`, `N=LOR`, `I=CJT`, `S=G`, `T=QS`, `V=V`, les autres classes figurent dans le résultat complet. Cette construction est un **témoin mathématique du modèle conditionnel**, non une clé de l'annonce attestée. Les lectures DRANCS et LBGNE ne sont pas promues en français plausible; le nom LIGNE n'est pas attesté indépendamment.

La paire DRANCS/LBGNE avait passé le filtre global **nécessaire** sur la disjonction des classes, mais échoue au contrôle ordinal **suffisant pour le domaine testé**. Cela prouve que les 4 390 866 paires restant après le filtrage de disjonction sont seulement une **borne supérieure**, et non toutes de véritables complétions ordinales. Les résultats des 4 paires ne permettent pas d'extrapoler un pourcentage d'exclusion à l'ensemble des 4,39 millions.

## Mesures et suites

CPU utilisateur distant `0,17 s`, RSS maximal `20 656 Kio`; code Python exécuté par GitHub Actions, pas sur Android. Les 10 variantes Anbie exclues lors du run initial restent exclues selon leurs conventions. Ne pas imposer ALICE/HENRI ni réparer le V imprimé; conserver les 53 résultats 027, les contrôles négatifs et le catalogue 295. **Aucun nouveau passage littéral authentique**.

Prochaine validation : tester des clairs attestés indépendamment, si disponibles, avec le même constructeur et certificat de rechiffrement; ou calculer le filtrage ordinal complet des 4,39 millions par factorisation symbolique et pagination froide, sans refaire les candidats individuels. Ne pas confondre le certificat local conditionnel et une validation historique du répertoire.
