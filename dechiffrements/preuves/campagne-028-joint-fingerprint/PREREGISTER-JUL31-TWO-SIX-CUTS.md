# Gel des deux découpages survivants en six segments — étude des véritables frontières, 31 juillet 1886

Le contrôle `46163619674` a réfuté la segmentation exclusive par points-virgules pour 31 juillet 1886, et identifié **2 segmentations compatibles sur les 2002** possibilités de 6 segments non vides parmi 15 tokens significatifs. Avant d'énumérer leur localisation précise, fixer le test suivant :

1. Énumérer indépendamment tous les 2002 vecteurs de 5 coupures parmi les 14 frontières possibles, sans choisir d'entrée Brachet lexicale ni utiliser de clair plausible ; retenir **les deux** solutions exactes, non une seule.
2. Pour chaque frontière survivante, recopier explicitement les deux tokens chiffrés consécutifs qui l'encadrent, puis les séparateurs et le texte **déjà connus** du fac-similé du 31 juillet 1886. Tester seulement la correspondance avec les vrais points-virgules `;`, pas les milliers d'autres délimiteurs possibles inventés ensuite.
3. Comparer les vecteurs exacts aux coupures matérielles `[2,5,7,9,11]` déjà recensées ; annoncer le nombre de correspondances et les contre-exemples. Aucun changement de bornes `12111..51851` ou de l'alphabet 1–9.
4. Rapport du nombre de clés possibles **par segment** et de la valeur minimum de chaque segment, avec rechiffrement arithmétique exact et conservation des échecs. Si les deux découpages restent possibles, ne pas promouvoir de préférence sur des indices lexicaux.
5. Le test reste post-hoc au choix du modèle six segments, lui-même inspiré du nombre de clauses imprimées. **La compatibilité de seulement deux partitions n'est pas une p-value de découverte historique**. Aucun clair déclaré.

Corpus limité à `18860731-90` pour ce discriminant nouveau : les anciens tests conclusifs sur les 32 annonces ne sont pas à relancer. Aucun code historique, `lectures.jsonl`, PAUSE ou réservation ne doit être édité.
