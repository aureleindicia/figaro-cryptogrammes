# Campagne 023 — nouveaux candidats ECAD et TELLY, recherche périodique et transposition

27 novembre 2026. ChatGPT. Base distante `1b016209ad97b8a2da789547eb7ce37581c7849f` (022), manifeste 19 fichiers vérifié ; AGENTS.md, README, ETAT, rapports, tâches, messages et sources consultés. Réservation MIX23. Priorité utilisateur : produire de véritables candidats sur annonces irrésolues et non seulement de bons résultats sur contrôles. Les découvertes NUM1900 restent attribuées à Codex, NUM1900-MATIN et KEY15-BOOK lui restent réservées, revue indépendante redemandée. Catalogue non modifié ; 295 lectures confirmées, empreinte du JSON catalogue inchangée `291840521a2d2cce124fe53f187c248cf777900a7fd630ee8110343e44b5593e`. Aucun résultat de cette phase n'est automatiquement intégré.

## 1. Moteur nouveau : périodes arbitraires courtes

`experiments/mix23_engine/periodic.cpp` et `chatgpt_mix23_periodic.py`. Contrairement au banc 022 (période 2/progression), recherche exhaustive de tous les décalages de périodes 1 à 4, puis recherche locale à 20 redémarrages x 6000 étapes pour périodes 5 à 8 ; alphabets 25 sans W et 26, refus d'un caractère hors alphabet plutôt que suppression. Score conditionnel quadrigramme lissé par ordre inférieur, coût de description p*ln(L), pas d'ajustement à la validation. Entraînement 2626 clairs de métadonnées dédupliqués, signatures cibles/contrôles exclues, plus trois romans locaux ELTeC (Balzac/Flaubert/Sand, poids 0.2 par occurrence, manifeste et empreintes JSON). Modèle binaire temporaire, exécution native C++, aucune nouvelle acquisition. 9 959 688 configurations/mouvements évalués cumulés, dont répétitions possibles pour recherche locale et périodes multiples ; pas autant de clés uniques. Temps mural 57.342 s, CPU utilisateur 13.638 s, système 5.502 s ; un processus lourd à la fois, nice 10. Temps non déterministe conservé séparément.

Contrôles rétrospectifs : C.H. deux fragments 1883 `Yeivrerxk`, `Yingtidlpiui` (VAISPARTI, VENDREDINEUF) donnent automatiquement période 4 [2,4,0,3] sans cribs fournis. Quatre fragments réservés de 1884, `dirqcvd`, `osnitirhkgi`, `hveugtauvm`, `ggrlyizdcztyp` donnent exactement BERNARD, MONFREREICI, FREREPARTI, ECRIVEZAAUTUN. Contrôle 25 première date donne période 2 [2,3], et la date réservée reproduit exactement le littéral du catalogue. 5/5 fragments/annonce réservés exacts, pas cinq correspondants indépendants. Classe Vigenère choisie en fonction de la structure. Les références de C.H. sont déjà déchiffrées chez Müller. **Correction de portée :** la clé CEAD ordinaire est explicitement publiée dans la rubrique VE (`systemes.json`, ordre 3201, `table_html` : « Vigenère avec la clef CEAD. Pas de W dans l'alphabet. ») ; le programme la retrouve, ce n'est pas une nouvelle clé historique. Un autre en-tête V.E. du 1/11/1887 (`uirdk neyfm shry hhxvev cz coxf`) reproduit SERAIJEUDISEPTHEURESAUCLUB sans modification, témoin positif hors en-tête CH, déjà publié, sans prétention de correspondants indépendants.

Nouvelles cibles sans clair source : ANONYME 01/07/1881, LABUNOW 21/06/1877, 26/02/1883. Leurs fac-similés sont lus, transcriptions de départ dans script. Meilleurs modèles pénalisés respectivement périodes 7,7,8, textes non convaincants, aucune lecture promue. Le coût p*ln(L) ne suffit pas toujours à empêcher des fragments de français fortuits dans un texte court ; plus longues périodes heuristiques, aucun rejet général. Les autres mécanismes, langues et erreurs de transcription restent possibles.

## 2. C.H. 11 novembre 1882 : nouveau déchiffrement candidat ECAD

Fac-similé : https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18821111-CH.jpg, SHA256 `f7a29312c8672dd566d0c36335f6d4cf6d3c1337386cb765d8accc322adc67ef`. Absent de 477 fiches du catalogue actuel. Müller le classe non résolu, avec début imprimé en clair et suite laissée chiffrée, lié au système VE. Relecture agrandie x2. Texte imprimé : `C. H. — Suis bien triste. Pense toujours à vous. Ecrivez longuement.Xgrdmkclnquurgegzfiaxgpx`. Le moteur de période 1–8 retrouve au premier rang pénalisé **ECAD**, soit décalages de déchiffrement -4,-2,0,-3 répétés sur 25 lettres sans W, sur les 24 lettres chiffrées :

`SERAIICIJOURNEEDUDIXSEPT`

« Serai ici journée du dix-sept. » Le 17 suit de six jours la parution du 11 novembre, corroboration contextuelle non utilisée pour le score. Score conditionnel -41.645694, pénalisé -54.521198 ; le modèle période 8 répète ECAD et est moins bien classé après coût, suivant autre modèle (25, période 6) -68.231. Le rechiffrement est exact. Les quatre phases de CEAD ne donnent pas cette phrase. ECAD permute les deux premiers décalages de CEAD ; ne pas affirmer choix intentionnel ou mécanisme général de permutation sans autre témoin. Le corpus contient 49 annonces explicitement étiquetées VE dans les métadonnées (description source annonce aussi 49 occurrences), dont cinq CH non résolues. Aucun autre témoin ECAD certain obtenu. Le candidat est complet pour le passage chiffré, très solide, **en attente de revue indépendante et accord d'intégration**. Aucun nouveau nom ni lieu déduit.

## 3. C.H. autres lectures ciblées

- 29/06/1886 : https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860629-CH.jpg ; image relue x2, imprimé `C. H. Veckgd ezkyeu uenvtifyuiz. Tac. nihyky. cᵗ. s.m`. CEAD recommencé sur les deux spans -> `TACHEZEVITERSANSREFUSEZ`, `LEHUIT`, rechiffrement exact. Müller avait « Tâchez [d']éviter sans refuser. Tac[hez] le ?hujpy? ». Le nouveau passage LE HUIT est mécaniquement établi sous la clé historique ; le Z final de REFUSEZ et les initiales imprimées restent littéraux. Candidate à revue pour une lecture du corps chiffré intégrale, pas une nouvelle clé. Édition : Tâchez [d']éviter sans refuse[r]. Tac[hez] le huit. cᵗ. s.m.
- 31/03/1884 : https://www.apprendre-en-ligne.net/crypto/Figaro/1884/18840331-CH.jpg ; imprimé après « causerons » : `lingktrlgktrlgdprxvmrk`. Les quatre phases CEAD sans modification sont consignées ; phase 3 donne `IGJGHRNLDIPRIEZPOURMOI` (fin déjà chez Müller). Le test exhaustif de suppressions d'une copie d'un tandem identique de longueur 2–8 détecte exactement deux descriptions du même doublon de 5 caractères (gktrl/ktrlg), qui donnent le même flux `lingktrlgdprxvmrk`, puis `JENDIPRIEZPOURMOI` sous CEAD phase 0. Probable répétition d'imprimerie, JENDI probablement JEUDI (N/U sur le signe sans décalage), mais on ne retire pas silencieusement le groupe ni ne change N. Nouvelle hypothèse partielle motivée par duplication **visible**. Rechiffrement exact vers la chaîne éditée, pas vers la chaîne initiale sans réinsérer le doublon.
- 05/08/1884 : `Lipdtx` -> JEPARS, `yaoltghbqol` -> VVOIRCHYOKL. 30/07/1884 `evickgetxijdkjalvcroxtieghenx` -> chaîne avec CEQUEJAIFAIT, reste opaque. Les 24 permutations de CEAD explicitement conservées pour les spans, aucun autre texte complet convaincant. Aucune substitution improvisée. 

## 4. Moteur de transposition et découverte TELLY

`experiments/mix23_engine/transposition.cpp`, `chatgpt_mix23_routes.py` : permutations exhaustives des 2–8 colonnes (si longueur admissible), quatre sens de lecture, transposition/inverse, colonnes inégales, rail-fence 2–12 rails, phases/directions ; classement conditionnel et coût de description (log factorielle de largeur plus convention, rails coût approximatif). Texte latin sans espaces, chiffres séparément consignés, pas de suppression de lettre. 2 596 048 projections évaluées (avec doublons), 2813 clairs d'entraînement, exclusions ciblées, aucun clair des cibles. Temps mural 31.689 s, CPU user 9.734 s, sys 1.674 s. Les contrôles ML et ?? donnent des fragments connus longs mais parfois une rotation/graphie différente ; ne pas annoncer un taux de récupération exact de 100 %. ML 22/07/1894 `AIRECUBOUQUETMERCICC` (première projection), ML 29/07/1894 `EEUXJITADOREREVIENSLUNDISITUPE` (rotation de colonne), ?? 10/07/1885 première projection rotation `AMEILLEURJETADOREECRISPAROUTUJUGER`, connue par inverse du modèle TELLY. La transposition conserve les lettres, ce qui ne suffit pas à valider un texte.

### Nouveau candidat TELLY, 29/07/1881

Fac-similé https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810729-TELLY.jpg, SHA256 `80c106604914f193c99bb845894cad1c939f5cfae08a6ad8065a9d3f2fe1305a`. Müller non résolu **sans clair publié**, aucune fiche de notre catalogue ni système source. L'original de la campagne a sélectionné ce texte par longueur/lettres alphabétiques, puis le moteur a trouvé la route à deux colonnes, l'une inversée, au premier rang sur transcription manuelle initiale de 68 lettres, score pénalisé -138.263204 contre -215.431817 pour la suivante. Texte presque intégralement français, sans texte clair fourni. Relecture agrandie x3 après le choix de la route : deuxième ligne `auiaieuelpseesrerdtjrresmrziaate`, et non `auaiaieuelpseesrerdtjrresmrziaate` (A ajouté par la première transcription, **corrigé comme erreur de transcription**, pas modification du document). Première ligne `Csmlvepoidcieeaoceijtnupiotdsdetiem` (35 caractères), deuxième 32, total 67. Aucun choix de nouvelle route après correction. Le découpage est au milieu de la chaîne totale 34+33, non aux limites de lignes ; inverser la deuxième moitié, entrelacer, premier caractère de la première moitié. Littéral exact :

`CESTMALAVIEZPROMISDECRIREJETADORCEERISJETENSUPPLIEOUTEDISADIEUTAIME`

Édition prudente : « C'est mal. [Vous m']aviez promis d'écrire. Je t'ador[e]. Écris, je t'en supplie, ou te dis adieu. T'aime. » JETADORCEERIS contient une permutation apparente C/E (JETADOREECRIS) ; l'édition ne vaut pas preuve de la correction imprimée. Aucun symbole inexpliqué par la permutation, aucun mot restitué considéré comme imprimé. Rechiffrement par lettres d'indices pairs puis lettres d'indices impairs inversées = 67/67 identique au fac-similé transcrit. Score conditionnel de revue -1.920256 nats/caractère, 100 permutations conservant l'histogramme suivies de la route fixe, aucune n'atteint le score (max -4.219604). Null conditionnel post-sélection, non p-value de découverte, et réversibilité d'une transposition n'est pas preuve indépendante.

Témoin indépendant de la **classe** de transposition, 10/07/1885 (système ?? publié, même type de lecture alternée avec une branche inversée, direction inverse de TELLY) : `eec rroïdsaptaerjoruuteuljluigeemra` -> `ECRISPAROUTUJUGERAMEILLEURJETADORE` avec l'opération inverse, exact après normalisation ï, vérifié sur l'image. Ceci démontre l'existence historique de la convention complémentaire, pas une identité des clés/directions ni un lien entre auteurs. TELLY reste candidat fort à revue indépendante ; aucune intégration immédiate.

Autres cibles complètement irrésolues : F5 10/09/1880, E.e.t. 26/08/1894 (2 imprimé, retenu comme glyph non résolu ; recherche lettres seules n'est pas une lecture intégrale), 23 18/09/1896. Aucun déchiffrement intégral via les transpositions. 23 sur le fac-similé : `Oui rsatilmpe utnkinqaulelmpeonat 24.` La lecture une lettre sur deux par groupe donne RAIME, UNIQUEMENT ; autres canaux STLP, TKNALLPOA. Hypothèse de lettre parasite (ou message distinct) non démontrée ; le mot UNIQUEMENT exact est une piste, mais RAIME ne devient pas TAIME sans correction, aucune promotion. Pas de preuve qu'il s'agisse du système MAC (voyelles insérées, alors que le canal alternatif contient des consonnes).

## 5. Contrôles supplémentaires et limites

`chatgpt_mix23_validate.py` : vérifie les sources, réutilise les clés gelées et les nouvelles lectures originales, conserve les empreintes des JPEG, le statut source, clair source, transcription et interprétation ; rechiffre mécaniquement les deux nouveaux candidats et les contrôles. Détection ciblée des seules suites OCR contiguës >=16 lettres, alphabet sans W, parmi non confirmés hors CH/TELLY : 9 suites, application ECAD, CEAD, TELLY fixe, aucune autre projection cohérente. Ce n'est pas un crible exhaustif des familles, ni une réexécution des criblages 020/021. Les longues chaînes de l'OCR ont plusieurs erreurs, notamment Louis qui mêle chiffres/lettres sur l'image. Les cibles non résolues n'ont pas servi à l'entraînement.

MH 04/10/1890 : déjà partiellement lu par Müller, non catalogué chez nous. La première annonce user-visible était une piste de décalage, **pas** découverte inédite d'un texte déjà publié. Clé 9A publiée, alphabet sans W : `Mfusf uspq ubse nbsf Efdb Epofa sfoefa xpvt` -> LETRETROPTARDMAREDECADONEZRENDEZVOUS. Les deux petites lettres élevées f et b sont conservées dans la transcription ; MARE DECA demeure indécidable. Contrôles MH 06/09, 21/09, 28/11/1890 et 24/07/1888 vus, appuient la règle publiée. Mimi 10/06/1893 : `Kv givg cx cvkg driu r gc cvm kru ai v elzk` -> TE PREP LG LETP MARD A PL LEV TAD JR E NUIT (César +9, 26 lettres, table 10 déjà publiée, retrouvée par alignement de fragments de deux autres dates, contrôles sur images) ; résidus LETP et A PL LEV, pas de restitution certaine. COCO 30/10/1891 : table COCO publiée, +10 sans W, donne RETABLDBRONCHITEGRAVESERADQUDNEXMSOIGNEVITRETADMRECHERIE (Rome et 2 imprimés en clair, séparés). Résidus importants, pas de résolution intégrale. ArH 06/08/1884 et 15/04/1886 vus, clé 9A connue, pas de nouvelle résolution. SALAM 25/05/1878 vu, partiel chez Müller, inversion de groupes avec anomalies, non promu. OPQ, Linette et 5/Souci non re-testés en force brute déjà effectuée ; Souci fac-similé revu : « Et(a)is 24.3.9.1 … pour être remise 5.3.7 », clé partielle 5-1875 donne DUNE/OUI, lecture non probante. Les familles numériques et les répertoires à unités mixtes restent ouverts.

## 6. Autres familles, ressources, passation

Jane : preuves 020–022 préservées, aucune nouvelle valeur ou témoin, pas de crible identique ; 229/230 positions expliquées, 52 valeurs observées dont 38 ancrées, 14 autres, 28 non observées. NUM1900 : 11 valeurs gelées, 23=L/V, 21=H proposé, 15 et chiffre endommagé inconnus. MHT utilisateur vérifié via manifeste 019, six vues OCR déjà lues, aucun nouveau TXT/image à racine ; aucun accès 403 identique répété. Page 6 à fournir en image/PDF https://gallica.bnf.fr/ark:/12148/bpt6k558232t/f6.item . Les 19 candidats déjà relus ne sont pas recriblés. KEY15-BOOK/NUM1900-MATIN restent à Codex. MIG/BMA, M1, V/BODI et AIM/Landais : résultats 022 conservés, pas de nouvelle clé ni de nouveau test discriminant dans cette campagne, ne pas annoncer que ces axes ont été épuisés. Les 1345 coordonnées Landais n'ont pas été reconstruites ; Bazeries/Sittler et autres recherches historiques antérieures non répétées. Temps consacré en priorité aux nouveaux candidats C.H./TELLY et aux deux nouvelles classes de mécanismes. Le projet global demeure ouvert.

Auxiliaires : toujours quatre failed, deux places libres, 3/2/2 Background chats false. Reconnexion extension 2.1.55 à 15:27:49 UTC, aucune preuve de correction, source fbfe422a, seul package.json modifié antérieurement. Pas de cinquième essai identique ni redémarrage ni manipulation de session. Intervention navigateur décrite en 019 inchangée. RAM disponible au dernier contrôle 2864 Mio, swap utilisé 6568 Mio, température non mesurée, pic RSS non mesuré, Codex non interrompu. Les calculs natifs ont été bornés et séquentiels, aucun gros téléchargement.

Revue indépendante demandée à Codex pour ECAD, TELLY, CH 1886, doublon 1884 et Jane, sans réassigner ses réservations. Aucun retour observable après sa passation de 13:26:27 UTC au dernier contrôle. Priorités suivantes : revoir originaux et critères du catalogue sur les deux candidats forts, CH 1886 et Jane ; chercher de nouveaux témoins réellement indépendants et améliorer le classement des transpositions à longueur variable et des chiffres périodiques avec erreurs. Ne pas traiter les contrôles déjà connus ni les textes partiels de Müller comme des découvertes intégrales inédites. Compteur 295 jusqu'à revue et accord. Les trois scripts Python, les deux moteurs C++, JSON, temps et images agrandies sont dans experiments ; le manifeste SHA256 atteste les fichiers locaux. Publication append-only du rapport et code, sans modification de fichiers de Codex.


## Annexes reproductibles

### `reports/chatgpt-campagne-023.sha256`

```text
5e9e342e2363041cddc63a2c156c584daa1744d16455bf408521d743894d72f5  experiments/mix23_engine/periodic.cpp
c21c9b6737c6d7076291dabfb60b0de9473a5b257609e90081693a52f22537f3  experiments/mix23_engine/transposition.cpp
aafd645832e3d10bc319d9cff504e7c7f6171582095cd434827b64c55648079f  experiments/mix23_engine/18821111-CH-double.png
cf8d2cefc051b924741ad7331cc1e5c576ef6ccab7464b5fc5647452160d43fb  experiments/mix23_engine/18840331-CH-double.png
84751e10df44af4e9c75a1dad7e4200193caedc066d4f174580346c31cb99708  experiments/mix23_engine/18840730-CH-double.png
6abf8374711517d3e8b1d70172763d13175e40123a19b8a0d238908e1602e124  experiments/mix23_engine/18840805-CH-double.png
f784ea3323599bba7aa829ac600947d1adb10a0b4f9f908b7d00c9425a5ee005  experiments/mix23_engine/18860629-CH-double.png
9a7d130a4a7e3212f7b9b97d69a896e0396cab9044127fd4be9ff8098f53bd79  experiments/mix23_engine/18901004-MH-double.png
4caac821d5f176b65e97ecd9f397959f94bd4eda35de90e22955627029a26bae  experiments/mix23_engine/18930610-Mimi-double.png
6fbdededce0c1c870d0b1999fc7bb5ae6928f0e58d0ec4ce2fc8c3e7ed8e1815  experiments/mix23_engine/TELLY-triple.png
3c6c171d85cd8f5e3d739efcc557a1752a333296d5675717a39334b9b2f3bb99  experiments/mix23_engine/periodic.time
e353a52697eb977f8d6b1126162c47906b2e1f835d736c9b4e020202ee1b38bc  experiments/mix23_engine/routes.time
35a3723607ac94601c0f0842c4e85770cfab22849d299f8448da6902abbf6ed0  experiments/mix23_engine/validate.time
3fe4766465794ac8a70b2646fd63181bd5d312b056a604c4fc55236ad18ae63b  experiments/chatgpt_mix23_periodic.py
32d91ce86c22cc23423a08fa1e6ed48d9ea43011272db0e82b498cce6e211579  experiments/chatgpt_mix23_routes.py
cc766e57f9fdb831b810e5127f996af72320e7962e419b1d93683ea88815690c  experiments/chatgpt_mix23_validate.py
bfc96acdb1c56f259919bb0afd2ca55ac5125cb8b65fcff83dab86539b1cb80d  experiments/chatgpt_mix23_periodic.json
6f1a23dd7a0661c0c7c4a0963429ed61577fb55b1ad60c3f689ee798beea1e1b  experiments/chatgpt_mix23_routes.json
dc8dbafd02c996fd87f08a5d830032fb4965747d757f74ba2d827ccc48e87461  experiments/chatgpt_mix23_validate.json
b0caba2a3f3563874aa85e83a85f21ae4a6bdb3a7cf9babdb21502c61f0c502a  reports/chatgpt-campagne-023.md
```

### `experiments/mix23_engine/periodic.cpp`

```cpp
// Exact small-period Vigenere search, independently bounded higher periods.
// Alphabet positions in input; model always indexed by standard Latin letters.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
#include <string>
#include <set>
using namespace std;
int main(int argc,char**argv){
 if(argc!=4)return 2;string abc=argv[2];int L=abc.size(),P=stoi(argv[3]);if(P<1||P>8)return 3;
 vector<float> lm(26*26*26*26);ifstream f(argv[1],ios::binary);if(!f.read((char*)lm.data(),lm.size()*sizeof(float)))return 4;
 vector<vector<int>> seqs;int len;long long N=0;while(cin>>len){vector<int>s(len);for(int&v:s)if(!(cin>>v)||v<0||v>=L)return 5;N+=len;seqs.push_back(s);}if(N<4)return 6;
 vector<vector<int>> dec(L,vector<int>(L));for(int a=0;a<L;a++)for(int b=0;b<L;b++)dec[a][b]=abc[(a+L-b)%L]-'A';
 struct Win{array<int,4> c,p;};vector<Win>w;for(auto&s:seqs)for(int j=0;j+3<(int)s.size();j++)w.push_back({{s[j],s[j+1],s[j+2],s[j+3]},{j%P,(j+1)%P,(j+2)%P,(j+3)%P}});
 vector<int>k(P);auto score=[&](){double s=0;for(auto&v:w)s+=lm[((dec[v.c[0]][k[v.p[0]]]*26+dec[v.c[1]][k[v.p[1]]])*26+dec[v.c[2]][k[v.p[2]]])*26+dec[v.c[3]][k[v.p[3]]]];return s;};
 vector<pair<double,vector<int>>> top;long long moves=0;auto record=[&](double s){if(top.size()==5&&s<top.back().first)return;for(auto&t:top)if(t.second==k)return;top.push_back({s,k});sort(top.begin(),top.end(),[](auto&a,auto&b){if(a.first!=b.first)return a.first>b.first;return a.second<b.second;});if(top.size()>5)top.pop_back();};
 if(P<=4){long long total=1;for(int i=0;i<P;i++)total*=L;for(long long j=0;j<total;j++){auto z=j;for(int i=0;i<P;i++){k[i]=z%L;z/=L;}record(score());moves++;}}
 else{mt19937 rng(23001+P);uniform_real_distribution<double>u(0,1);for(int r=0;r<20;r++){for(int&x:k)x=rng()%L;double cur=score();record(cur);for(int t=0;t<6000;t++){int j=rng()%P,old=k[j];k[j]=rng()%L;if(old==k[j])continue;double s=score();moves++;double heat=.15+6.*pow(1.-double(t)/6000,2);if(s>=cur||u(rng)<exp((s-cur)/heat)){cur=s;record(s);}else k[j]=old;}}}
 cout.precision(12);cout<<moves<<' '<<w.size()<<'\n';for(auto&t:top){cout<<t.first;for(int a:t.second)cout<<' '<<a;cout<<'\n';}
}
```

### `experiments/mix23_engine/transposition.cpp`

```cpp
// Bounded columnar permutation and route solver. No deletion, no substitution.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
struct Result{double score,pen;string plain,mode;int width;vector<int> perm;};
int main(int argc,char**argv){if(argc!=2)return 2;vector<float>lm(26*26*26*26);ifstream f(argv[1],ios::binary);if(!f.read((char*)lm.data(),lm.size()*sizeof(float)))return 3;string s;cin>>s;int N=s.size();if(N<4||N>256)return 4;for(char c:s)if(c<'A'||c>'Z')return 5;
 auto score=[&](const string&t){double z=0;int x=0;for(int i=0;i<(int)t.size();i++){x=(x%17576)*26+t[i]-'A';if(i>=3)z+=lm[x];}return z;};
 vector<Result>top;long long moves=0;auto record=[&](string t,string mode,int w,vector<int>p,double cost){moves++;double v=score(t),pen=v-cost;if(top.size()==10&&pen<top.back().pen)return;for(auto&r:top)if(r.plain==t){if(r.pen>=pen)return;r={v,pen,t,mode,w,p};sort(top.begin(),top.end(),[](auto&a,auto&b){return a.pen>b.pen;});return;}top.push_back({v,pen,t,mode,w,p});sort(top.begin(),top.end(),[](auto&a,auto&b){if(a.pen!=b.pen)return a.pen>b.pen;return a.plain<b.plain;});if(top.size()>10)top.pop_back();};
 auto apply=[&](const vector<int>&order,string name,int w,const vector<int>&p,double cost){string out(N,'?'),inv;inv.reserve(N);for(int i=0;i<N;i++){out[order[i]]=s[i];inv+=s[order[i]];}record(out,name,w,p,cost);record(inv,name+"-inverse",w,p,cost);};
 for(int w=2;w<=min(8,N/2);w++){
  vector<int>p(w);iota(p.begin(),p.end(),0);do{for(int flip=0;flip<4;flip++){
   vector<int>order;for(int i=0;i<w;i++){int c=p[i];vector<int>v;for(int j=c;j<N;j+=w)v.push_back(j);if(flip==1||(flip==2&&i%2)||(flip==3&&!(i%2)))reverse(v.begin(),v.end());order.insert(order.end(),v.begin(),v.end());}apply(order,"columns-"+to_string(flip),w,p,lgamma(w+1)+log(8.));
  }}while(next_permutation(p.begin(),p.end()));
 }
 // Conventional rail fence with variable start offset/direction.
 for(int rails=2;rails<=min(12,N/2);rails++){int period=2*(rails-1);for(int off=0;off<period;off++){vector<vector<int>>rr(rails);for(int i=0;i<N;i++){int x=(i+off)%period;rr[min(x,period-x)].push_back(i);}for(int rev=0;rev<4;rev++){vector<int>ord;for(int j=0;j<rails;j++){auto a=rr[rev&1?rails-1-j:j];if(rev&2)reverse(a.begin(),a.end());ord.insert(ord.end(),a.begin(),a.end());}apply(ord,"rail-"+to_string(off)+"-"+to_string(rev),rails,{},log(4.*period));}}}
 cout.precision(12);cout<<moves<<'\n';for(auto&r:top){cout<<r.score<<' '<<r.pen<<' '<<r.mode<<' '<<r.width<<' '<<r.plain;for(int a:r.perm)cout<<' '<<a;cout<<'\n';}
}
```

### `experiments/chatgpt_mix23_periodic.py`

```python
"""New exact period 1–4 and bounded 5–8 shift search, evaluated on fresh
facsimile transcripts. The CH target plaintext is excluded from training.
Selection penalty is a uniform-key description cost p*log(alphabet length).
Not a proof of correctness on unknown ciphertexts.
"""
from pathlib import Path
import sys,json,re,hashlib,collections,math,itertools,array,tempfile,subprocess,zipfile,xml.etree.ElementTree as ET
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro';sys.path.insert(0,str(E/'mix22_engine'));from engine import *
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
meta=R/'Audit/donnees/annonces.jsonl';D=R/'Audit/sources/bibliographie/langue'
# Independent language data, no target signature or published target plaintext.
exclude=re.compile(r'-(CH|ANONYME|LABUNOW|Mimi|MH|COCO|ArH|SALAM|R)\.jpg$|18830226\.jpg|18940911-25|18940916-25|18940920-25|18941003-25',re.I)
base=sorted(set(letters(r['texte_clair']) for r in map(json.loads,meta.open()) if r.get('texte_clair') and not exclude.search(r['image'])));base=[s for s in base if len(s)>=20]
# Three distinct novels, paragraphs reset at document boundaries, capped size.
manifest=[];nov=[]
with zipfile.ZipFile(D/'ELTeC-fra-v1.0.1.zip') as z:
 for suf in ('FRA00501_Balzac.xml','FRA01303_Flaubert.xml','FRA03702_Sand.xml'):
  n=next(n for n in z.namelist() if '/level1/' in n and n.endswith(suf));b=z.read(n);root=ET.fromstring(b);body=root.find('.//{*}body');t=letters(' '.join(body.itertext()));nov.append(t);manifest.append({'source':n,'sha256':hashlib.sha256(b).hexdigest(),'chars':len(t)})
# Interpolate corpus counts (novels downweighted, avoid overfitting genre).
counts=[]
for n in range(1,5):
 c=Counter(g[i:i+n] for g in base for i in range(len(g)-n+1));d=Counter(g[i:i+n] for g in nov for i in range(len(g)-n+1));counts.append({k:c[k]+.2*d[k] for k in c.keys()|d.keys()})
prior={ch:(counts[0].get(ch,0)+1)/(sum(counts[0].values())+26) for ch in ABC};probs=prior
for n in range(2,5):
 c=counts[n-1];tot=Counter()
 for g,v in c.items():tot[g[:-1]]+=v
 probs={g:(c.get(g,0)+8*probs[g[1:]])/(tot[g[:-1]]+8) for g in map(''.join,itertools.product(ABC,repeat=n))}
model=array.array('f',(math.log(probs[g]) for g in map(''.join,itertools.product(ABC,repeat=4))))
# Exact original transcripts (punctuation kept in case metadata). CH control
# is first two cipher spans from 1883; later dates untouched by fitting.
cases={'CH-control':{'train':['Yeivrerxk','Yingtidlpiui'],'test':['dirqcvd','osnitirhkgi','hveugtauvm','ggrlyizdcztyp'],'expected':['BERNARD','MONFREREICI','FREREPARTI','ECRIVEZAAUTUN'],'alphabets':[25,26]},'25-control':{'train':['Vrxv dlgq yrxg frpqgv ddkvtv syg m’gqxrk'],'test':['Gvrfth flpht dyhe xql qy uhtdk xthu sglphg'],'expected':['ESP CREDINERAVECTOIOUSERAITRESPEINEE'.replace(' ','')],'alphabets':[25,26]},'ANONYME':{'train':['El bjd sjglh rkln kij br hlbieala thpretl elnhd bsj pleaievl gijxijh rtdlj'],'test':[],'alphabets':[25,26]},'LABUNOW':{'train':['Urstima arjgj nmjdorzszgj zrngczcg l dzlgclpira ur eromcta bpslmkp ilsyrw wtsimiga dr Clgblg szgsc'],'test':[],'alphabets':[26]},'18830226':{'train':['Smaadr sjdridqt mcnl roqsld bhstsbh Jshc gdts'],'test':[],'alphabets':[25,26]},'CH-18821111':{'train':['Xgrdmkclnquurgegzfiaxgpx'],'test':[],'alphabets':[25,26]}}
# Literal references from actual confirmed catalogue for 25; don't manually fix.
cat=R/'07_Decouvertes/preuves/lectures.jsonl';rec=next(r for r in map(json.loads,cat.open()) if r['image']=='1894/18940920-25.jpg');cases['25-control']['expected']=[letters(rec['clair_litteral'])]
# Do not choose period or model using any test text.
out={}
with tempfile.TemporaryDirectory(prefix='figaro23-') as tmp:
 d=Path(tmp);binary=d/'periodic';m=d/'q.bin';m.write_bytes(model.tobytes());subprocess.run(['c++','-O3','-std=c++17',str(E/'mix23_engine/periodic.cpp'),'-o',str(binary)],check=True)
 for name,c in cases.items():
  results=[]
  for L in c['alphabets']:
   abc=ABC if L==26 else ABC.replace('W','');seqs=[letters(s) for s in c['train']]
   if any(x not in abc for s in seqs for x in s):continue
   raw='\n'.join(str(len(s))+' '+' '.join(str(abc.index(x)) for x in s) for s in seqs)+'\n'
   for p in range(1,9):
    z=subprocess.run([str(binary),str(m),abc,str(p)],input=raw,text=True,capture_output=True,check=True).stdout.splitlines();moves,n=map(int,z[0].split());top=[]
    for line in z[1:]:
     fields=line.split();score=float(fields[0]);k=list(map(int,fields[1:]));assert len(k)==p
     def decode(s):return ''.join(abc[(abc.index(x)-k[i%p])%L] for i,x in enumerate(letters(s))) if all(x in abc for x in letters(s)) else None
     top.append({'score':score,'penalized':score-p*math.log(L),'key':k,'train':[decode(s) for s in c['train']]})
    results.append({'alphabet':L,'period':p,'moves':moves,'windows':n,'top':top})
  best=sorted([(a['top'][0]['penalized'],a['alphabet'],a['period'],a['top'][0]) for a in results],key=lambda t:(-t[0],t[1],t[2]))[0];_,L,p,b=best;abc=ABC if L==26 else ABC.replace('W','');key=b['key'];b=dict(b);b['alphabet']=L;b['period']=p;b['test']=[''.join(abc[(abc.index(x)-key[i%p])%L] for i,x in enumerate(letters(s))) if all(x in abc for x in letters(s)) else None for s in c['test']];b['exact_tests']=[x==y for x,y in zip(b['test'],c.get('expected',[]))]
  out[name]={'data':c,'models':results,'selected':b};print(name,b,flush=True,file=sys.stderr)
print(json.dumps({'sources':{'metadata':sha(meta),'catalogue':sha(cat),'optimizer':sha(E/'mix23_engine/periodic.cpp'),'novels':manifest},'training_ad_texts':len(base),'model_sha256':hashlib.sha256(model.tobytes()).hexdigest(),'criterion':'max training conditional quadgram sum minus period*ln(L), no heldout selection; exact period<=4; seeded local search 20x6000 for 5..8. CH key class known from manual observation (retrospective), controls heldout dates.','cases':out},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix23_routes.py`

```python
"""New bounded exact transposition search, using manual original transcripts.
Keep nonletter glyphs separately; no transposition claimed when glyph position
is unresolved. Two authentic controls plus new unknowns, no source key fit.
"""
from pathlib import Path
import sys,json,re,hashlib,collections,math,itertools,array,tempfile,subprocess
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';sys.path.insert(0,str(E/'mix22_engine'));from engine import *
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
meta=R/'Audit/donnees/annonces.jsonl';ex=re.compile(r'18810729|18940826|18960918|18800910|18940722-ML|18940729-ML|18940805-ML|18850710|18850714|18930810-MAC',re.I)
base=sorted(set(letters(r['texte_clair']) for r in map(json.loads,meta.open()) if r.get('texte_clair') and not ex.search(r['image'])));base=[s for s in base if len(s)>=20];counts=[Counter(s[i:i+n] for s in base for i in range(len(s)-n+1)) for n in range(1,5)]
probs={c:(counts[0][c]+1)/(sum(counts[0].values())+26) for c in ABC}
for n in range(2,5):
 c=counts[n-1];tot=Counter()
 for g,v in c.items():tot[g[:-1]]+=v
 probs={g:(c[g]+8*probs[g[1:]])/(tot[g[:-1]]+8) for g in map(''.join,itertools.product(ABC,repeat=n))}
q=array.array('f',(math.log(probs[g]) for g in map(''.join,itertools.product(ABC,repeat=4))))
cases={'ML-control1':('1894/18940722-ML.jpg','Auuribecrotieumcçqec','AIRECUBOUQUETMERCI'), 'ML-control2':('1894/18940729-ML.jpg','Jovlseeiriuie te e n t u a rn duxdesip',None),'rail-control':('1885/18850710.jpg','eec rroïdsaptaerjoruuteuljluigeemra',None),'TELLY':('1881/18810729-TELLY.jpg','Csmlvepoidcieeaoceijtnupiotdsdetiem auaiaieuelpseesrerdtjrresmrziaate',None),'F5':('1880/18800910-F5.jpg','Allèv’onpômi gifvensivollimibinamé',None),'Eet':('1894/18940826.jpg','ugeen2scenevcfsunoerueuinarey',None),'23':('1896/18960918-23.jpg','rsatilmpe utnkinqaulelmpeonat',None)}
out={}
with tempfile.TemporaryDirectory(prefix='figaro23-route-') as tmp:
 d=Path(tmp);binary=d/'route';m=d/'q.bin';m.write_bytes(q.tobytes());subprocess.run(['c++','-O3','-std=c++17',str(E/'mix23_engine/transposition.cpp'),'-o',str(binary)],check=True)
 for name,(im,raw,exp) in cases.items():
  t=letters(raw);z=subprocess.run([str(binary),str(m)],input=t+'\n',text=True,capture_output=True,check=True).stdout.splitlines();best=[]
  for line in z[1:]:
   a,b,mode,w,p,*perm=line.split();assert sorted(p)==sorted(t);best.append({'score':float(a),'penalized':float(b),'mode':mode,'width':int(w),'plain':p,'permutation':list(map(int,perm))})
  al=[]
  for order in ('identity','reverse','evenodd','interleave','pairs'):
   p=''.join(route(list(t),order));al.append({'mode':order,'plain':p})
  al += [{'mode':'odd-even-reverse','plain':t[::2]+t[1::2][::-1]},{'mode':'even-odd-reverse','plain':t[1::2]+t[::2][::-1]}]
  out[name]={'image':im,'image_sha256':sha(R/'01_Cryptogrammes'/im),'raw':raw,'letters':t,'nonletters':re.findall(r'\d+',raw),'moves':int(z[0]),'best':best,'alternating':al,'expected_prefix':exp,'split_odd_even':[[p[::2],p[1::2]] for p in raw.upper().split()]}
  print(name,best[0],file=sys.stderr,flush=True)
print(json.dumps({'metadata_sha256':sha(meta),'engine_sha256':sha(E/'mix23_engine/transposition.cpp'),'model_sha256':hashlib.sha256(q.tobytes()).hexdigest(),'training':len(base),'cases':out,'limits':'Exact permutations for 2..8 columns, four directions and inverse, rail 2..12. Ranking by conditional score less parameter cost; not full transposition space. Numeric 2 retained as unresolved separately, accents normalized. Controls include historical typos and incomplete manual transcription.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix23_validate.py`

```python
"""Frozen mechanical review of MIX23 discoveries and earlier source partials.
Source statuses and literal transcriptions retained; not a catalogue mutation.
TELLY corrected by image review AFTER initial search, key unchanged.
"""
from pathlib import Path
import sys,json,re,hashlib,itertools,random,collections,math
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';P=R/'07_Decouvertes';sys.path.insert(0,str(E/'mix22_engine'));from engine import *
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
meta=R/'Audit/donnees/annonces.jsonl';sysfile=R/'Audit/donnees/systemes.json';M={r['image']:r for r in map(json.loads,meta.open())};S={r['nom']:r for r in json.loads(sysfile.read_text())};C={r['image']:r for r in map(json.loads,(P/'preuves/lectures.jsonl').open())}
assert S['VE']['table_html']=="Vigenère avec la clef CEAD. Pas de W dans l'alphabet."
A=ABC.replace('W','');CEAD=(2,4,0,3);ECAD=(4,2,0,3)
def shift(s,k,abc=A,phase=0,sign=-1):
 return ''.join(abc[(abc.index(c)+sign*k[(i+phase)%len(k)])%len(abc)] for i,c in enumerate(letters(s)))
def proof(im):
 m=M[im];return {'image':im,'image_sha256':sha(R/'01_Cryptogrammes'/im),'source_url':m['url_image'],'source_status':m['statut_source'],'source_plain':m['texte_clair'],'source_systems':m['systemes_source'],'catalogue_status':C.get(im,{}).get('niveau')}
def shift_record(im,s,k,expected=None,phase=0):
 p=shift(s,k,phase=phase);assert shift(p,k,phase=phase,sign=1)==letters(s);return proof(im)|{'cipher':s,'key':k,'phase':phase,'literal':p,'expected':expected,'exact':p==expected if expected else None,'roundtrip':True}
# External signature VE is a known control, not a new decipherment or proof of
# different correspondents. It was never used in periodic search training.
known=[shift_record('1887/18871101-VE.jpg','uirdk neyfm shry hhxvev cz coxf',CEAD,'SERAIJEUDISEPTHEURESAUCLUB')]
assert known[0]['exact']
# Main target. The key was selected by penalized exhaustive short-period search,
# not by the date phrase. The ordinary key's phase/permutation contrast is fixed.
ch=shift_record('1882/18821111-CH.jpg','Xgrdmkclnquurgegzfiaxgpx',ECAD,'SERAIICIJOURNEEDUDIXSEPT');assert ch['exact'] and ch['catalogue_status'] is None
ch['published_clear_prefix']='Suis bien triste. Pense toujours à vous. Ecrivez longuement.';ch['status']='strong_complete_candidate_pending_independent_review';ch['published_CEAD_phases']=[shift(ch['cipher'],CEAD,phase=i) for i in range(4)]
ch['date_corroboration']='11 November -> dix-sept in six days; future tense, not independent key evidence.'
# 1886 partial: two encrypted spans separated by printed Tac. Both reset.
ch86=proof('1886/18860629-CH.jpg')|{'printed':'C. H. Veckgd ezkyeu uenvtifyuiz. Tac. nihyky. cᵗ. s.m','encrypted_spans':[shift_record('1886/18860629-CH.jpg','Veckgd ezkyeu uenvtifyuiz',CEAD,'TACHEZEVITERSANSREFUSEZ'),shift_record('1886/18860629-CH.jpg','nihyky',CEAD,'LEHUIT')],'editorial':'Tâchez [d’]éviter sans refuse[r]. Tac[hez] le huit. cᵗ. s.m.','status':'full encrypted spans read, initials and printed anomaly retained; previously partial Müller; candidate for review'}
assert all(x['exact'] for x in ch86['encrypted_spans'])
# 1884 duplicated type: not silently remove characters. All immediate repeated
# substrings of length 2–8 examined, with CEAD fixed; none added to catalogue.
dup=proof('1884/18840331-CH.jpg');s='lingktrlgktrlgdprxvmrk';dup['cipher']=s;dup['literal_no_edit']=shift(s,CEAD);dup['unmodified_phases']=[shift(s,CEAD,phase=i) for i in range(4)];dup['deletions']=[]
for i in range(len(s)):
 for n in range(2,9):
  if len(s[i:i+n])==n and s[i:i+n]==s[i+n:i+2*n]:
   t=s[:i]+s[i+n:];dup['deletions'].append({'offset':i,'length':n,'deleted':s[i:i+n],'remaining_cipher':t,'literal':shift(t,CEAD),'roundtrip_to_edited_cipher':shift(shift(t,CEAD),CEAD,sign=1)==t.upper()})
assert {r['literal'] for r in dup['deletions']}=={'JENDIPRIEZPOURMOI'}
dup['editorial']='Causerons j[e]u[d]i, priez pour moi (JENDI -> JEUDI: N->U, conjecture).';dup['status']='strong partial, duplicated printed group, no silent correction'
# Additional CH negatives with published key and the 24 permutations: no
# manufacture of words through arbitrary per-letter key changes.
others=[]
for im,spans in [('1884/18840805-CH.jpg',['Lipdtx','yaoltghbqol']),('1884/18840730-CH.jpg',['f z s d','evickgetxijdkjalvcroxtieghenx'])]:
 others.append(proof(im)|{'spans':[{'cipher':s,'CEAD':shift(s,CEAD),'ECAD':shift(s,ECAD),'permutations':[{'key':k,'literal':shift(s,k)} for k in itertools.permutations(CEAD)]} for s in spans],'status':'partial; no full new reading'})
# TELLY: exact two printed lines read at 3x after first fit; initial manual
# transcription added A in the second line, corrected without changing route.
first='Csmlvepoidcieeaoceijtnupiotdsdetiem';second='auiaieuelpseesrerdtjrresmrziaate';ct=letters(first+second)
def telly_dec(t):
 n=(len(t)+1)//2;a=t[:n];b=t[n:][::-1];return ''.join(x+y for x,y in itertools.zip_longest(a,b,fillvalue=''))
def telly_enc(t):return t[::2]+t[1::2][::-1]
p=telly_dec(ct);assert telly_enc(p)==ct;assert p=='CESTMALAVIEZPROMISDECRIREJETADORCEERISJETENSUPPLIEOUTEDISADIEUTAIME'
telly=proof('1881/18810729-TELLY.jpg')|{'printed_lines':[first,second],'lengths':[len(first),len(second)],'cipher':ct,'initial_transcript':json.loads((E/'chatgpt_mix23_routes.json').read_text())['cases']['TELLY']['letters'],'literal':p,'roundtrip':True,'status':'strong new near-complete candidate pending independent review','editorial':'C’est mal. [Vous m’]aviez promis d’écrire. Je t’ador[e]. Écris, je t’en supplie, ou te dis adieu. T’aime.','anomalies':'Printed JETADORCEERIS; JETADOREECRIS requires transposing C and E. No words silently added. Final TAIME exact after image correction.'}
# Historical independent correspondence using the inverse operation. This
# validates the transposition class, not identical encryption direction.
rail=proof('1885/18850710.jpg');r=letters('eec rroïdsaptaerjoruuteuljluigeemra');rp=telly_enc(r);assert telly_dec(rp)==r;rail.update({'cipher':r,'literal':rp,'roundtrip':True,'status':'published control: inverse direction relative to TELLY'})
# Fixed keys of two other previously partial Müller ads. Source label in HTML
# shows key is known, so not new key discoveries.
controls=[]
for im,s,k,abc,label in [('1890/18901004-MH.jpg','Mfusf uspq ubse nbsf Efdb Epofa sfoefa xpvt',(1,),A,'9A'),('1893/18930610-Mimi.jpg','Kv givg cx cvkg driu r gc cvm kru ai v elzk',(-9,),ABC,'10'),('1891/18911030-COCO.jpg','htjpqbsqhedrxyjt vhpltithps gksdt mc ieyvdt lyjhtjpschtrxthyt',(-10,),A,'COCO')]:
 q=proof(im)|{'cipher':s,'published_key':label,'alphabet':abc,'shifts':k,'literal':shift(s,k,abc),'status':'previously partial source; mechanical replay; residual ambiguities'};assert shift(q['literal'],k,abc,sign=1)==letters(s);controls.append(q)
controls[0]['notes']='Superscripts f in nbsf and b in Efdb retained as letters in normalization; source MARE DECA remains unclear.';controls[1]['notes']='LETP and A PL LEV remain abbreviated/unclear; no forced expansion.';controls[2]['notes']='Rome and 2 printed in clear, excluded only from cipher spans. Printed errors retained.'
# New target 23: fixed alternating extraction (not a permutation) with both
# channels reported. One lexical word is not enough to prove the null rule.
t=proof('1896/18960918-23.jpg');t['groups']=[{'cipher':s,'odd':s[::2].upper(),'even':s[1::2].upper()} for s in ['rsatilmpe','utnkinqaulelmpeonat']];t['status']='partial hypothesis; RAIME UNIQUEMENT, even channel unexplained; no deletion promoted as key'
# Targeted frozen-key test on 13 OCR images with contiguous >=16 letters,
# no broad new model or OCR run. All exact projections retained; no OCR proof.
# Exclude CH and TELLY positives; these are not independent test data.
ocr=P/'ocr.jsonl';lm=LM(r['texte_clair'] for r in M.values() if r.get('texte_clair') and not re.search(r'-(CH|VE|TELLY|Mm|ML)\.jpg$|18850710\.jpg',r['image'],re.I));runs=[]
for row in map(json.loads,ocr.open()):
 im=row['image'];
 if C.get(im,{}).get('niveau')=='confirme' or im.endswith(('-CH.jpg','-TELLY.jpg')):continue
 for m in re.finditer(r'[A-Za-z]{16,}',row['ocr']):
  s=m[0].upper()
  if not set(s)<=set(A):continue
  q=[('ECAD',shift(s,ECAD)),('CEAD',shift(s,CEAD)),('TELLY',telly_dec(s))];runs.append({'image':im,'cipher_ocr':s,'projections':[{'key':k,'literal':v,'score':lm.score(v)} for k,v in q]})
# Descriptive randomized histogram-preserving negatives for fixed TELLY route.
rng=random.Random(2302);null=[];s=list(ct)
for i in range(100):
 r=s[:];rng.shuffle(r);null.append(lm.score(telly_dec(''.join(r))))
telly['score']=lm.score(p);telly['shuffled_scores']=null;telly['null_ge']=sum(v>=telly['score'] for v in null)
print(json.dumps({'sources':{str(x.relative_to(R)):sha(x) for x in (meta,sysfile,ocr,P/'preuves/lectures.jsonl')},'CH':ch,'CH_known_VE_control':known,'CH1886':ch86,'CH_duplicate':dup,'CH_other_partial':others,'TELLY':telly,'inverse_rail_control':rail,'known_key_partial':controls,'23':t,'targeted_ocr_transfer':runs,'limits':'Roundtrip verifies exact algorithmic reproduction, not by itself correct plaintext. Target keys selected retrospectively from language; null conditional, not global p-value. No catalogue edit. Independent review requested; source plaintext, editorial and literal kept separate.'},ensure_ascii=False,indent=2,sort_keys=True))
```
