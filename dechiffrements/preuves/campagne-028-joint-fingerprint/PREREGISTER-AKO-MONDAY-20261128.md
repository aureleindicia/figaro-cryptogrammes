# Prédiction gelée — AKO = lundi sous un alphabet hebdomadaire à 7 états

Date de gel : commit GitHub, 28 novembre 2026. **Prédiction structurelle préalablement à la nouvelle inspection de l'image 18960811b-V.jpg.** Cette cible et la transcription `Ako` étaient déjà connues dans `v-corps.tsv` : il s'agit d'une prédiction de jour à partir d'une règle élaborée séparément, **pas** d'une découverte à l'aveugle du texte chiffré.

## Construction sur preuves antérieures uniquement

Le test précédent `v_weekday_cycle.py` a établi 35/35 correspondances avant le 15/09 pour la sous-série Abo, Aco, Ado, Afo, Ago, Ajo = mardi, mercredi, jeudi, vendredi, samedi, dimanche. La nouvelle reconstruction ordinale B `v_rank_base17.py` a identifié un alphabet consonantique `BCDFGJKLMNPRSTVXZ` (rang 0..16). Les six codes hebdomadaires sont précisément ses six premières consonnes 0..5 avec suffixe `A?O`. Il reste la **septième consonne K**, permettant de compléter le codage des jours : **AKO = lundi** (rang 6), cycle `Abo → Aco → Ado → Afo → Ago → Ajo → Ako → Abo`.

L'unique ligne déjà connue commençant par `Ako` dans le corpus est `18960811b-V`, datée du mardi 11 août 1896. Le modèle **prédit explicitement que `Ako` renvoie au lundi 10 août 1896**, soit un message rédigé, émis ou fixé la veille et publié le mardi. La nature du délai n'est pas établie; cela ne prouve pas que le Figaro publiait ces notices le lundi ou non.

## Critères gelés avant inspection

1. Vérifier visuellement que le premier groupe du fac-similé du 11/08b est réellement **Ako** et non un produit d'OCR, avec SHA-256 et taille sur original.
2. Enregistrer toute discordance sans corriger la lecture. Si le symbole imprimé diffère, échec de la prédiction de présence. S'il est bien Ako, la relation jour-source/lundi reste **conditionnelle**, faute de date de rédaction ou de dépôt indépendante.
3. Ne pas modifier les quatre exceptions attestées du modèle « jour = publication » : 15/09 Ago mardi, 30/09 Abo mercredi, 03/10 Afo samedi, 04/10 Ago dimanche. Si le préfixe désigne un jour d'émission antérieur, elles correspondent à retards candidats 3,1,1,1 jours; le document daté du 11 août candidate à 1 jour.
4. Si plusieurs `A?O` sont présents dans une même annonce, retenir uniquement le premier token **de la forme exacte A + consonne BCDFGJK + O** comme candidat à l'en-tête hebdomadaire. Aucun `AGO` interne, tel que dans V/A16 `FRATA ATT AGO MIVO`, ne peut être considéré comme date sans preuve du mécanisme à cette position.
5. Les 55 encarts sont des sources de construction / stress test, **pas** une validation hors échantillon de la valeur « lundi ». Il faut une attestation indépendante de date d'émission pour confirmer le clair temporel.

Aucune modification de `lectures.jsonl`, des 295 confirmations, de PAUSE ou des réservations.
