# KEYS-002 — contrôle des candidats et optimisation LC15

Base : commit GitHub cfe37298064c5fcea1fe274bea5666d085149f2f, toujours dernier lors de la consultation de cette session ; copie Android. Les 23 variantes du criblage précédent sont conservées dans chatgpt_key_reuse.jsonl. Deux candidats ont été contrôlés sur les JPEG, sans modifier le catalogue.

## VTA, 28 août 1877

Source https://www.apprendre-en-ligne.net/crypto/Figaro/1877/18770828-VTAJ.jpg, SHA256 30a824cb3e392c7622febc0d119af5a1989118217f4cbb2c8b7a9b0a156136ac. Texte clair initial « T. A. J. do miss you, ch. p. ch., so much. T. ».
Corps transcrit : 2 487-1-3 4dos m vx5r 2t-1-8 4t508 t sme85’2 q802 hxdl vty4 x5 -1-h vty4.
La règle de normalisation du signe composé -1- vers + (M dans la clé VTA) rend SEEMS, TIME, MY dans trois contextes distincts. Sortie littérale : t seems such a long time since i haven’t fect your lips on my lips. FECT est conservé, [felt] est restitution probable ; T initial incomplet. Ce signe ne figure pas ailleurs sous cette forme dans l'OCR de 1877. Lecture partielle nouvelle, rattachement VTA fortement étayé ; pas une nouvelle clé complète ni preuve de la nouveauté historique.

## 42/42bis, 9 juin 1881

Source https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810609-8.jpg, SHA256 7af25c4ee8077af3f6c0e89a1e06deb78c22e4dd047d98d9d3ca57c8fcf0e57e.
Transcription : H5qm fm5t d5tt fl 733l8f7cg g9i 5c fe75c fl 89ee9h 8g 47e05ca fm5cd l2 86 7f 813m 7t 5.
La variante locale 42bis avec 9=o, i=u (déjà dans la table 42), l=o produit « wiqh this kiss to accomtany you in train to morrow my darling think of me at mbch as i ». Restitutions plausibles WITH, ACCOMPANY, AS MUCH ; les écarts sont réels. Nouvelle lecture partielle.
Le signe transcrit l peut également représenter O dans plusieurs annonces. Contrôles visuels indépendants : 18840128-S fl=TO (et mlf=HOT, possiblement hôtel), 18840121-L glp=YOU, 18840609-E et 18850616-L tlp22=SOUFF, 18850606-D jlp4e=VOUDR, 18821217-PAUL lcog=ONLY. 18820615-7 8l5=MOI est plausible mais signe ambigu avec 1. La majorité de ces restitutions étaient déjà connues ou éditées ; la nouveauté est leur regroupement en une variante à tester. CONTRE-EXEMPLE 18830605-7 : e5j7pl=RIVAUX, m6pe6pl=HEUREUX. Ne jamais substituer l=o globalement : possible confusion de composition ou homographie, pas de déterminisme prouvé.
Script chatgpt_key_candidates_verify.py reproduit les sorties, contrôle empreintes et statut Müller. Aucune promotion à confirmé.

## LC15

Script chatgpt_lc15_constraints.py, 16 annonces, modèle quadrigrammes des textes publiés, deux modèles, dix graines chacun. Cinq lectures confirmées comme ancrages, huit autres annonces d'entraînement et trois dernières hors entraînement. Baseline test -1048,55. Optimisation 6 symboles non ancrés : meilleure clé 4=e, i=e, l=e, n=s, q=s, r=h ; score test -983,41. Mais sorties non suivies (« tejseeecepmieestplunddesoltadmb »). Modèle souple global propose une clé qui détruit les ancrages et produit de nombreuses lettres E. Aucun ajout à la table. Le score seul favorise la dégénérescence ; besoin d'un modèle de bruit glyphique et de vrais cribs contraignants.

## 47

Les six entrées non confirmées ont été extraites. Les sorties sont souvent déjà largement intelligibles ; aucune nouvelle modification de clé prouvée. Le système numérique des trois signatures rotatives et le j=K sont déjà connus de Codex. Pas de nouvelle expérience 47 complète durant cette session.
