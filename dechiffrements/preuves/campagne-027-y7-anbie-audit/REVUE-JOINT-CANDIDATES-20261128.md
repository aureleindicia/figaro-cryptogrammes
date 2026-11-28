# Anbie 1882 — compatibilité conjointe des mots réservés (revue 2026-11-28)

**Statut : exclusion logique conditionnelle; aucun nouveau clair.** Sources : `ordinal_classes.py`, sortie intégrale `ordinal-results-46150425709.json`, run GitHub Actions `46150425709` (réussi), commit d'archive d'origine `697bcea71aee3fb1db533c2b6d2aed25f9ef5f21`. 295 déchiffrements inchangés.

## Résultat exact

Le moteur teste 3 traitements du conflit N→O/N→V × 2 orientations alphabétiques × 2 conventions des signes non marqués. Sur 12 variantes, 10 sont exclues par le protocole et 2 subsistent : `leave_conflict_unlabelled` et `single_N_alias`, seulement en orientation croissante avec les non-marqués indéterminés. Les nombres de complétions de classes sont respectivement 13 310 364 et 34 487 076; ils mesurent des complétions du modèle conditionnel, pas des clés historiques authentifiées. Pour les deux variantes, les domaines des textes réservés demeurent de 1 337 pour `CNAOIT` et 10 718 pour `NBSOE`.

Les tests auxiliaires indépendants de `ordinal_classes.py` indiquent `GRANCS` admissible pour `CNAOIT`, `LIGNE` admissible pour `NBSOE`. **Ces deux chaînes ne sont pas admissibles ensemble** sous l'hypothèse commune de classes alphabétiques disjointes : la première exige que le symbole chiffré `C` (marqué 2) contienne le clair `G`, la seconde que le symbole chiffré distinct `S` (non marqué) contienne aussi le clair `G`. Une lettre claire ne peut appartenir à deux classes distinctes dans ce modèle. Cette contradiction vaut dans `leave_conflict_unlabelled` comme dans `single_N_alias`, dont l'unique exception de non-injectivité envisagée concerne `N` et les classes `O/V`, et non la lettre claire `G` ni `C/S`.

C'est un **contrôle de compatibilité intergroupes**, pas un nouveau texte clair ni une preuve externe. Les deux chaînes sont des candidats auxiliaires déjà visibles dans le programme, non des libellés historiques indépendants. La contradiction du `V` imprimé dans `MNOEV` n'est pas corrigée; ALICE et HENRI ne sont pas imposés. Aucun dictionnaire n'a été optimisé après lecture de ces deux propositions.

## Prochaine prédiction falsifiable

La prochaine lecture d'un témoin indépendant doit utiliser une **affectation commune** à tous les groupes, et non le produit de compatibilités individuelles. Geler les classes et la politique des non-marqués, puis vérifier une paire de clairs attestés indépendamment, si une source matérielle extérieure en fournit. Sans libellé externe indépendant, les chaînes compatibles, même françaises, restent des possibilités et non un déchiffrement.

Source de l'expérience : `https://github.com/aureleindicia/figaro-cryptogrammes/actions/runs/46150425709`. Le résultat complet est conservé sans troncature dans le JSON du dépôt.
