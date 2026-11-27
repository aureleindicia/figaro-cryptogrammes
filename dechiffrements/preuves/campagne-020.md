# Campagne 020 — découverte de la clé homophonique Jane (1886)

27 novembre 2026. ChatGPT. Base distante vérifiée `9a3102bf700e49fb13b079b0411dc6db48bd9dd3` (019). Manifeste 019 vérifié, aucune répétition de son contrôle Sittler. MIX20 réservé à ChatGPT. Codex garde KEY15-BOOK et NUM1900-MATIN ; messages envoyés à propos des tests complémentaires et de Jane, aucun retour postérieur à sa passation de 13:26:27 UTC observé. Découverte NUM1900 de Codex préservée. Aucun changement de catalogue ou de transcription corpus ; 295 confirmations restent la référence.

## Matin et NUM1900

Le seul nouvel export signalé est toujours `Le Matin _ derniers télégrammes de la nuit _ Gallica.mht`, 247141 octets, OCR des 6 vues, daté du 16/07/1900 n°5986, ARK bpt6k558232t. SHA256 vérifié via manifeste 019. Pas de nouveau TXT ni de fac-similé ajouté à la racine au dernier contrôle. Les 227027 caractères et les conclusions OCR de 019 sont réutilisés, pas de nouveau crible identique. Deux routes API documentées par la BnF (https://api.bnf.fr/fr/api-document-de-gallica) testées : `https://gallica.bnf.fr/RequestDigitalElement?O=bpt6k558232t&E=ALTO&Deb=6` et `https://gallica.bnf.fr/services/Pagination?ark=bpt6k558232t`, toutes deux HTTP403 sur Android ; manifeste `experiments/mix20_matin/access.json`. La consultation externe de ces URL n'a pas non plus permis l'accès. Recherche de copies par identifiant/date et RetroNews, aucun fac-similé nouveau obtenu. Aucun téléchargement massif. La p6 reste à vérifier visuellement : https://gallica.bnf.fr/ark:/12148/bpt6k558232t/f6.item . Fournir PDF ou image et non mode texte. Aucun troisième témoin portugais, aucune nouvelle valeur ; 23=L/V reste indécidé, 21=H proposé, 15 et premier chiffre de juin ouverts.

Les 1253 annonces OCR avaient fourni en 019 27 autres candidats à >=50% couverture du modèle NUM1900, dont 19 non confirmés et 8 confirmés. Après les 5 fac-similés de 019, lecture effective des 14 restantes, dont les deux Jane. `chatgpt_mix20_candidates.py` vérifie la partition exacte 5+14=19 et enregistre observations et empreintes des JPEG. Quelques corrections OCR : LINETTE un seul long groupe, AVRIL 31/03/1887 finit en 1 non 4, CHERY signes mixtes. Les groupes 1879 avec 224, 774, 9999 etc. ne correspondent pas à un alphabet numérique conventionnel borné, sans exclure des nomenclatures arbitraires. SOUCI et 5-1875 ont deux groupes identiques mais la clé 5-1875 ne donne pas une syntaxe convaincante sur SOUCI (DUNE et OUI). Les deux Jane sont françaises, non portugaises. Aucun autre témoin positif NUM1900 dans cet échantillon ; cela ne quantifie pas le nombre total de messages portugais inconnus. Deux annonces portugaises actuellement identifiées, hors catalogue, inchangées.

Piste documentaire complémentaire : António Vaz Subtil, *Diccionario para a Correspondencia Secreta*, Lisbonne, Imprensa Nacional, 1871, exemplaire signalé dans le fonds Marques Leitão (https://ephemerajpp.com/2009/07/31/mais-primicias-dos-espolios-cottinelli-telmo-leitao-de-barros/). *Diccionario Cryptographico especialmente coordenado para a correspondência official*, Lisbonne, 1890, exemplaire décrit pour le roi et ministre de la guerre (https://www.bestnetleiloes.com/pt/leiloes/livros-manuscritos-e-fotografias-2) ; notice de vente décrit pagination conventionnelle et rang (https://ilab.org/assets/catalogues/catalogs_files_2534_eclectica_catxiv.pdf) ; édition ultérieure conservée au Museu do Douro (https://biblioteca.museudodouro.pt/cgi-bin/koha/opac-MARCdetail.pl?biblionumber=801). Ces notices ne sont pas des tables primaires et ne démontrent aucun lien avec NUM1900, qui paraît lettre-à-lettre. La piste Nilac est documentée dans Bazeries 1901 et l'histoire ARCSI (https://www.arcsi.fr/doc/BulletinARCSI1974_HistoireChiffre.pdf), pas de table obtenue. Recherche Hermann/Mailhol : mêmes notices et exemplaire 2025 que Codex ; pas de nouvelles pages intérieures. Ne pas répéter les recherches bibliographiques identiques. Les pistes Mailhol, Coste, table Bazeries 3, V/BODI, AIM, MIG et M1 restent ouvertes.

## Découverte nouvelle : Jane, 6 et 8 septembre 1886

Deux fac-similés indépendants par date, même signature :
- https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860906-Jane.jpg
- https://www.apprendre-en-ligne.net/crypto/Figaro/1886/18860908-Jane.jpg

Les deux notices Müller sont non résolues, sans texte clair, et n'ont aucune fiche validation. Les images originales et agrandissements x2 sont conservés, empreintes dans le JSON et le manifeste. Le modèle a été conçu durant la lecture visuelle des deux images, par identification de mots sur le 8 septembre. Les deux dates étaient déjà vues lors de la formulation : ce n'est pas une expérience aveugle. Le découpage par points, espaces/tirets et sauts de ligne est conservé dans `chatgpt_mix20_jane.py` ; initiale typographique du 6 = 9, suivie de 48 ; initiale du 8 = 11 (grand 1 + petit 1), suivie de 46. La seconde contient notamment FORMAT, DE CE JOURNAL, PEUT, LES, COEUR, BAISERS, SENTIMENTS, DE MON AMOUR, QUE, ENVOIE, HOTEL, DE GENEVE, etc. Vingt ancres ou fragments explicités dans le script donnent 38 valeurs numériques sans contradiction. Certains fragments ont été choisis après lecture du contexte ; ce sont des ancres rétrospectives.

### Règle générative, homophones des voyelles

- 0..24 : lettre de rang n+1 dans l'alphabet latin (A=0, B=1, C=2,...). 0,10,22,23,24 non observés ; ne pas certifier leurs valeurs ni supposer la lettre Z couverte.
- 25=A attesté par BAISERS/JOURNAL. Modèle étend A à 25..39 ; 26..29 non observés et donc à vérifier.
- 30..39=A, 40..49=E, 50..59=I, 60..69=O, 70..79=U. Plusieurs chiffres au sein de chaque plage attestés, les autres prédits.

Sous hypothèse explicite des cinq voyelles distinctes dans cinq dizaines consécutives, les 120 permutations testées à partir des 38 ancres du 8 septembre laissent une seule compatible AEIOU. Les ancres contiennent des valeurs des dizaines 30,40,60,70, aucune dans 50 : I est donc la prédiction de ce modèle. Sur la date du 6, 55 -> I (AIME, PERPETUITE), 59 -> I (VIS), 52 -> I (TOI), 53 -> I (CONSOLATIN, forme déficiente). D'autres valeurs hors ancres sont 30,31,32,33,34,36,39,40,72. Le 8 contient aussi 38 hors ancres. La comparaison 6 septembre/ancres 8 septembre est un contrôle rétrospectif sur une autre annonce, pas une validation sur correspondants indépendants. La substitution est homophonique, contrairement à NUM1900 bijectif sur ses onze valeurs. L'existence historique du remplacement de voyelles par plusieurs signes est bien connue (cf. https://fr.wikisource.org/wiki/Grand_dictionnaire_universel_du_XIXe_si%C3%A8cle/chiffre_s._m. pour des conventions numériques, et https://www.bibmath.net/crypto/index.php?action=affiche&quoi=ancienne%2Fhomophone pour l'histoire des homophones des voyelles) ; ces références ne démontrent pas la source de Jane ni l'identité de son alphabet.

### Lectures littérales et limites

6 septembre : 98 nombres imprimés sous la tokenisation retenue, 97 dans le domaine. Projection concaténée :

`JETAIMEETVISDANSTAPENSEMONCOEURSAIGNEETSOUFREDENOTRESEPARATIONAPERPETUITEGUERISTOISERACONSOLATINA<1925>`

Lecture éditoriale prudente : Je t'aime et vis dans ta pens[e]e. Mon cœur saigne et souf[f]re de notre séparation à perpétuité. Guéris-toi, […] sera consolati[o]n à […]. La chaîne finale imprimée 1925 est traitée comme un nombre unique inconnu ; si un point manque entre 19 et 25, elle donnerait TA, mais la phrase reste incomplète. Ne pas affirmer cette segmentation, ni restituer des mots sans preuve. Le gros trait entre SERA et CONSOLATIN est conservé.

8 septembre : 132 nombres, tous dans le domaine. Projection concaténée :

`LEFORMATDECEJOURNALNEPEUTSUFIREAENVELOPERLESEPANSDEMONCOEURLESBAISERSLESCARESESTOUSLESSENTIMENTSDEMONAMOURQUEJENVOIEHOTELDEGENEVEAMA`

Lecture éditoriale : Le format de ce journal ne peut suf[f]ire à envelop[p]er les é[p→l]ans de mon cœur, les baisers, les cares[s]es, tous les sentiments de mon amour que j'envoie [à l']hôtel de Genève à ma […]. Les corrections, articles et accents ne sont pas tous imprimés dans les nombres ; EPANS est la lecture mécanique, ELANS une conjecture forte, et AMA reste ambigu. Les groupes imprimés CARES / ESTOUS sont conservés ; la jonction CARES[S]ES TOUS est éditoriale.

Au total : 230 positions numériques, 229 dans le domaine du modèle, 53 nombres distincts dont 52 dans le domaine ; **ce n'est pas 229 lettres indépendamment confirmées**. 38 valeurs ancrées au 8 septembre, 13 valeurs supplémentaires présentes au 6 septembre et non ancrées, dont quatre I ; 38 également hors ancres au 8 septembre. 28 nombres du domaine 0..79 absents des deux fac-similés. Certaines lettres de mots incomplets et de groupes isolés sont plausibles sans être vérifiées individuellement. Aucun changement de catégorie scientifique avant revue indépendante. Le message 6/8 appartient à une même correspondance Jane ; ni clé universelle, ni identité personnelle déduite.

### Recherche de témoins et contrôles négatifs

`chatgpt_mix20_jane_transfer.py` applique le modèle figé aux 1253 OCR : 122 suites admissibles de >=5 nombres, recherche de 34 ancres (mots) préénumérées, deux ancres distinctes de longueur cumulée >=12 par annonce. Positifs manuels sur les deux transcriptions. Sur OCR original, 6 septembre seulement GUERIS (sous seuil), 8 septembre AMOUR/ENVOIE/GENEVE (qualifié). Aucun autre hit même simple. A=0 seul : 1 hit non qualifié ; A=1 : 0 ; voyelles par dizaines inversées : 1 non qualifié. Ce n'est pas un p-value et les mots d'ancrage ont été choisis après lecture, contrôle de recherche seulement. L'OCR des témoins connus a des omissions, sensibilité limitée. Le script compare également les tables numériques publiées dans 4054 métadonnées : 448 occurrences admissibles en 36 tables distinctes, 36 comparées sur >=3 valeurs, maximum un accord sur les valeurs >=25 par table ; aucun transfert de table complète, et ces nombres ne couvrent que les tables à deux lignes explicitement étiquetées chiffré/clair. Des conventions peuvent être représentées autrement.

`chatgpt_mix20_jane_1886.py` cherche dans l'intégralité des 84 fascicules disponibles de 1886 (380 pages), sans charger l'archive entière. Janvier 31, février 28, mars 22, avril 1, juin 1, décembre 1 ; aucun fascicule de septembre, y compris les deux positifs. Aucun motif d'ancrage ni fenêtre signature Jane avec suite numérique. Résultat négatif borné et non discriminant en l'absence des dates recherchées. Les 84 empreintes de membres sont dans le JSON. Une prochaine piste forte est d'obtenir les numéros voisins du 6/8 septembre par accès ciblés, chercher la signature Jane et des messages numériques à homophones, ou des sources indépendantes du même procédé. Les scripts ne réexécutent aucun crible massif précédent sur les autres familles.

## Auxiliaires, validation et passation

Statut workers 1–4 toujours terminal failed, deux places libres, 3/2/2, Background chats false. Dernière connexion extension 2.1.55 13:57:47 UTC ; aucune correction neuve démontrée, source fbfe422a, seul package.json modifié antérieurement. Modèle par défaut non forcé, cache ancien ; pas d'arrêt Codex. RAM disponible 2835 Mio et swap utilisé 6241 Mio au dernier contrôle ; température non mesurée. Aucun cinquième test à l'identique. Intervention navigateur de 019 reste nécessaire (sauvegarder, ouvrir chrome://extensions, examiner erreurs, recharger uniquement l'extension si approprié, vérifier un chat ordinaire au premier plan, reconnecter le chat principal ; ensuite test unique). Ne pas prétendre avoir réparé.

Les scripts sont écrits séparément, les sources et images non modifiées. Rejeu bit à bit des quatre JSON, manifeste SHA256 ; revue indépendante Jane demandée à Codex par coordination, sans lui réassigner de tâche. Si Codex est indisponible, laisser le statut candidat robuste en attente de revue, puis intégrer seulement sur accord. Publication append-only du rapport, scripts et résultats principaux ; les images et données volumineuses restent locales. La prochaine phase scientifique doit d'abord contrôler les lectures et la générativité de Jane, puis chercher les fascicules manquants et témoin d'une autre signature ; NUM1900 Matin p6 image toujours prioritaire. Catalogue de référence 295 inchangé. Projet global ouvert.


## Annexes reproductibles

### `reports/chatgpt-campagne-020.sha256`

```text
a6b3e20b6bfbc165e6307bfaa7cecb6f34c1c0bcd44804aa4598d4a2ec6f18f3  experiments/chatgpt_mix20_jane.py
67c108aa7d07c0d13eee65cf92b93af0f40a9246a8eebef013e5b6b0e93ea399  experiments/chatgpt_mix20_jane.json
7c6e91b7ac1b33ebe59892fc3f1dfc64ac8db0b2187e73c099bc76c65a6031e6  experiments/chatgpt_mix20_jane_transfer.py
1d660b3db1f7fde7318dc3355665edc296f764660280173eb5301163ecd5fc89  experiments/chatgpt_mix20_jane_transfer.json
21ba85db4ad116aa006debe35b62254a8862812ab6a81a92d7ed51a470f1c505  experiments/chatgpt_mix20_jane_1886.py
ce042801d1ec3f5d6d75a06b26690d1a46227b5f15be01e893c3cdb8ab441ccc  experiments/chatgpt_mix20_jane_1886.json
7c2a7954fa57d7361a3d79cdd6a52e3765670e441eb5fd9b9212cd74b97be602  experiments/chatgpt_mix20_candidates.py
be4282e0d50b955752a3351bbc1d26fe0215e4f9da2508b9a887645ad64a0b4e  experiments/chatgpt_mix20_candidates.json
2550a0deb26d25f16af82403c3acc24e93ab050cca25d21477e445e4638cd234  experiments/mix20_matin/access.json
ea81a0eb7983f25b13ce6a5ff58243446b3a251f32364a0f145836a9423bef5a  experiments/mix20_jane/18860906-double.png
badf6d7e9f75bf9618c378f28db098993849d8e1898ad023355591184adb2ec3  experiments/mix20_jane/18860908-double.png
896be1b1595e1317fb95a4b2556855e9fe08b6142b911b66599e834575206b50  reports/chatgpt-campagne-020.md
```

### `experiments/chatgpt_mix20_jane.py`

```python
"""Jane 1886: generative numerical homophone key. Manual readings of originals.
The model was formulated after both facsimiles had been seen. The 8 Sep
cribs motivate it; 6 Sep tests its additional predictions, retrospectively.
Never treat edited readings or the 1925 concatenation as printed truth.
"""
from pathlib import Path
import hashlib,json,re,collections
from itertools import permutations
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes'
D=E/'mix20_jane'
# Original line endings; a space following a point at a line break is not
# treated as a word boundary. The first large digit is part of 9 and 11.
T={
'18860906':'''9.48 - 19 - 33.55.12.44 - 4.19 - 21.59.18 - 3.37.
13.18 - 19.30 - 15.4.13.18.42 - 12.62.13 - 2.
14.4.71.17 - 18.25.8.6.13.42 - 43.19 - 18.62.
72.5 - 17.4 - 3.48 - 13.14.19.17.48 - 18.4.15.
31.17. - 32.19.8.14.13 - 39 - 15.43.17.15.42.
19.74.55.19.4 - 6.70.40.17.8.18 - 19.62.52 -
18.4.17.25 [black mark] 2.63.13.18.14.11.36.19.53.13 -
34 - 1925.''',
'18860908':'''11.46. 5.62.17.12.35.19 3.47 2.48 9.14.70.17.13 25.11
13 44 15.42.71.19 18.73.5 8-17.4 37 4.13.21.43.11.
63.15 49.17 11.41.18 4.15.31.13.18 3.47 12.14.13 2.14.
4.20.17 11.4.18 1.25.8.18.4.17.18 11.4.18 2.35.17.43.18
49.18.19.14.20.18 11.42.18 18.4.13.19.8.12.4.13.19.18
3.47 12.14.13 37.12.62.74.17 16.70.4 9 47.13.21.63.8.4
7.14.19.4.11 3.45 6.4.13.4.21.4 38.12.33.'''}
# Specific 8 September anchors (no first-date anchors used to populate K).
# Format, journal, baisers, sentiments, de mon amour, etc.
A=[('5.62.17.12.35.19','FORMAT'),('3.47','DE'),('2.48','CE'),('9.14.70.17.13.25.11','JOURNAL'),('15.42.71.19','PEUT'),('11.4.18','LES'),('2.14.4.20.17','COEUR'),('1.25.8.18.4.17.18','BAISERS'),('18.4.13.19.8.12.4.13.19.18','SENTIMENTS'),('37.12.62.74.17','AMOUR'),('16.70.4','QUE'),('47.13.21.63.8.4','ENVOIE'),('7.14.19.4.11','HOTEL'),('3.45','DE'),('6.4.13.4.21.4','GENEVE'),('11.46','LE'),('13.44','NE'),('11.41.18','LES'),('43.11.63.15.49.17','ELOPER'),('18.73.5','SUF')]
# The last two anchors are literal fragments of apparent ENVELOPER, SUFIRE.
def nums(s):return list(map(int,re.findall(r'\d+',s)))
K={}
for s,w in A:
 n=nums(s);assert len(n)==len(w)
 for x,c in zip(n,w):
  assert x not in K or K[x]==c,(x,K.get(x),c)
  K[x]=c
# Generalization: 0..24 alphabetical; A codes from 25 through 39;
# E,I,O,U decades 40..79. Values not observed in the anchors remain predictions.
def model(n):
 if 0<=n<=24:return chr(65+n)
 if 25<=n<=39:return 'A'
 if 40<=n<=79:return 'EIOU'[(n-40)//10]
 return None
assert all(model(n)==c for n,c in K.items())
# Distinct A/E/I/O/U across five decades 30..79; test all 120 assignments.
# 25=A is separately anchored. Only 8 September anchors constrain these maps.
perms=[]
for letters in permutations('AEIOU'):
    if all(letters[(n-30)//10]==c for n,c in K.items() if 30<=n<=79):
        perms.append(''.join(letters))
assert perms==['AEIOU']

def decoded(t,mapper):
 return re.sub(r'\d+',lambda m:mapper(int(m[0])) or '<'+m[0]+'>',t)
def flat(t,mapper):return ''.join(mapper(n) or '<'+str(n)+'>' for n in nums(t))
# Predicted distinct values in 6 Sep that were not in the 8 Sep anchor table.
# Retrospective expected readings fixed here, not used to fit the model.
H=[('33.55.12.44','AIME'),('21.59.18','VIS'),('19.30','TA'),('18.4.15.31.17.32.19.8.14.13','SEPARATION'),('39','A'),('15.43.17.15.42.19.74.55.19.4','PERPETUITE'),('6.70.40.17.8.18','GUERIS'),('19.62.52','TOI'),('2.63.13.18.14.11.36.19.53.13','CONSOLATIN'),('34','A')]
# CONSOLATIN is literal, not silently repaired to CONSOLATION.
checks=[]
for s,w in H:
 n=nums(s); assert len(n)==len(w)
 checks.append({'numbers':n,'expected_literal':w,'anchor_projection':flat(s,K.get),'model_projection':flat(s,model),'match':flat(s,model)==w,'new_assignments':{str(x):c for x,c in zip(n,w) if x not in K}})
# Other interpretations: model does not decode 1925 as a single number.
# A missing point could produce TA but is an editorial alternative only.
assert model(1925) is None
out={'images':{d:{'path':'1886/'+d+'-Jane.jpg','sha256':hashlib.sha256((R/'01_Cryptogrammes/1886'/(d+'-Jane.jpg')).read_bytes()).hexdigest()} for d in T},'transcriptions':T,'anchors':A,'anchor_key':K,'vowel_decade_permutations':{'tested':120,'compatible_using_8sep_anchors':perms,'50s_predicted':'I','limit':'Assumes distinct vowel assignments to the five consecutive decades; inference retrospective.'},'model':{n:model(n) for n in range(80)},'checks_6sep':checks,'predicted_new_values_6sep':{n:model(n) for n in sorted(set(nums(T['18860906']))-set(K))},'readings':{d:{'anchor_only':decoded(t,K.get),'model_literal':decoded(t,model),'flat':flat(t,model),'n':len(nums(t)),'mapped':sum(model(n) is not None for n in nums(t))} for d,t in T.items()},'limits':'Retrospective two dates same signature, not blind independent correspondence. Unobserved cells are structural predictions, not confirmed. Printed anomalies retained; 1925 may be two concatenated codes, not asserted.'}
print(json.dumps(out,indent=2,ensure_ascii=False,sort_keys=True))
```

### `experiments/chatgpt_mix20_jane.json`

```json
{
  "anchor_key": {
    "1": "B",
    "2": "C",
    "3": "D",
    "4": "E",
    "5": "F",
    "6": "G",
    "7": "H",
    "8": "I",
    "9": "J",
    "11": "L",
    "12": "M",
    "13": "N",
    "14": "O",
    "15": "P",
    "16": "Q",
    "17": "R",
    "18": "S",
    "19": "T",
    "20": "U",
    "21": "V",
    "25": "A",
    "35": "A",
    "37": "A",
    "41": "E",
    "42": "E",
    "43": "E",
    "44": "E",
    "45": "E",
    "46": "E",
    "47": "E",
    "48": "E",
    "49": "E",
    "62": "O",
    "63": "O",
    "70": "U",
    "71": "U",
    "73": "U",
    "74": "U"
  },
  "anchors": [
    [
      "5.62.17.12.35.19",
      "FORMAT"
    ],
    [
      "3.47",
      "DE"
    ],
    [
      "2.48",
      "CE"
    ],
    [
      "9.14.70.17.13.25.11",
      "JOURNAL"
    ],
    [
      "15.42.71.19",
      "PEUT"
    ],
    [
      "11.4.18",
      "LES"
    ],
    [
      "2.14.4.20.17",
      "COEUR"
    ],
    [
      "1.25.8.18.4.17.18",
      "BAISERS"
    ],
    [
      "18.4.13.19.8.12.4.13.19.18",
      "SENTIMENTS"
    ],
    [
      "37.12.62.74.17",
      "AMOUR"
    ],
    [
      "16.70.4",
      "QUE"
    ],
    [
      "47.13.21.63.8.4",
      "ENVOIE"
    ],
    [
      "7.14.19.4.11",
      "HOTEL"
    ],
    [
      "3.45",
      "DE"
    ],
    [
      "6.4.13.4.21.4",
      "GENEVE"
    ],
    [
      "11.46",
      "LE"
    ],
    [
      "13.44",
      "NE"
    ],
    [
      "11.41.18",
      "LES"
    ],
    [
      "43.11.63.15.49.17",
      "ELOPER"
    ],
    [
      "18.73.5",
      "SUF"
    ]
  ],
  "checks_6sep": [
    {
      "anchor_projection": "<33><55>ME",
      "expected_literal": "AIME",
      "match": true,
      "model_projection": "AIME",
      "new_assignments": {
        "33": "A",
        "55": "I"
      },
      "numbers": [
        33,
        55,
        12,
        44
      ]
    },
    {
      "anchor_projection": "V<59>S",
      "expected_literal": "VIS",
      "match": true,
      "model_projection": "VIS",
      "new_assignments": {
        "59": "I"
      },
      "numbers": [
        21,
        59,
        18
      ]
    },
    {
      "anchor_projection": "T<30>",
      "expected_literal": "TA",
      "match": true,
      "model_projection": "TA",
      "new_assignments": {
        "30": "A"
      },
      "numbers": [
        19,
        30
      ]
    },
    {
      "anchor_projection": "SEP<31>R<32>TION",
      "expected_literal": "SEPARATION",
      "match": true,
      "model_projection": "SEPARATION",
      "new_assignments": {
        "31": "A",
        "32": "A"
      },
      "numbers": [
        18,
        4,
        15,
        31,
        17,
        32,
        19,
        8,
        14,
        13
      ]
    },
    {
      "anchor_projection": "<39>",
      "expected_literal": "A",
      "match": true,
      "model_projection": "A",
      "new_assignments": {
        "39": "A"
      },
      "numbers": [
        39
      ]
    },
    {
      "anchor_projection": "PERPETU<55>TE",
      "expected_literal": "PERPETUITE",
      "match": true,
      "model_projection": "PERPETUITE",
      "new_assignments": {
        "55": "I"
      },
      "numbers": [
        15,
        43,
        17,
        15,
        42,
        19,
        74,
        55,
        19,
        4
      ]
    },
    {
      "anchor_projection": "GU<40>RIS",
      "expected_literal": "GUERIS",
      "match": true,
      "model_projection": "GUERIS",
      "new_assignments": {
        "40": "E"
      },
      "numbers": [
        6,
        70,
        40,
        17,
        8,
        18
      ]
    },
    {
      "anchor_projection": "TO<52>",
      "expected_literal": "TOI",
      "match": true,
      "model_projection": "TOI",
      "new_assignments": {
        "52": "I"
      },
      "numbers": [
        19,
        62,
        52
      ]
    },
    {
      "anchor_projection": "CONSOL<36>T<53>N",
      "expected_literal": "CONSOLATIN",
      "match": true,
      "model_projection": "CONSOLATIN",
      "new_assignments": {
        "36": "A",
        "53": "I"
      },
      "numbers": [
        2,
        63,
        13,
        18,
        14,
        11,
        36,
        19,
        53,
        13
      ]
    },
    {
      "anchor_projection": "<34>",
      "expected_literal": "A",
      "match": true,
      "model_projection": "A",
      "new_assignments": {
        "34": "A"
      },
      "numbers": [
        34
      ]
    }
  ],
  "images": {
    "18860906": {
      "path": "1886/18860906-Jane.jpg",
      "sha256": "9c94a13421d89a9c56a5a7b4868c3a8113702602c97e8656612bf49f084877a2"
    },
    "18860908": {
      "path": "1886/18860908-Jane.jpg",
      "sha256": "58a91fdd0a7b8d909f2454b14cec74f21814a239219c49928121f6573e0b20e1"
    }
  },
  "limits": "Retrospective two dates same signature, not blind independent correspondence. Unobserved cells are structural predictions, not confirmed. Printed anomalies retained; 1925 may be two concatenated codes, not asserted.",
  "model": {
    "0": "A",
    "1": "B",
    "2": "C",
    "3": "D",
    "4": "E",
    "5": "F",
    "6": "G",
    "7": "H",
    "8": "I",
    "9": "J",
    "10": "K",
    "11": "L",
    "12": "M",
    "13": "N",
    "14": "O",
    "15": "P",
    "16": "Q",
    "17": "R",
    "18": "S",
    "19": "T",
    "20": "U",
    "21": "V",
    "22": "W",
    "23": "X",
    "24": "Y",
    "25": "A",
    "26": "A",
    "27": "A",
    "28": "A",
    "29": "A",
    "30": "A",
    "31": "A",
    "32": "A",
    "33": "A",
    "34": "A",
    "35": "A",
    "36": "A",
    "37": "A",
    "38": "A",
    "39": "A",
    "40": "E",
    "41": "E",
    "42": "E",
    "43": "E",
    "44": "E",
    "45": "E",
    "46": "E",
    "47": "E",
    "48": "E",
    "49": "E",
    "50": "I",
    "51": "I",
    "52": "I",
    "53": "I",
    "54": "I",
    "55": "I",
    "56": "I",
    "57": "I",
    "58": "I",
    "59": "I",
    "60": "O",
    "61": "O",
    "62": "O",
    "63": "O",
    "64": "O",
    "65": "O",
    "66": "O",
    "67": "O",
    "68": "O",
    "69": "O",
    "70": "U",
    "71": "U",
    "72": "U",
    "73": "U",
    "74": "U",
    "75": "U",
    "76": "U",
    "77": "U",
    "78": "U",
    "79": "U"
  },
  "predicted_new_values_6sep": {
    "30": "A",
    "31": "A",
    "32": "A",
    "33": "A",
    "34": "A",
    "36": "A",
    "39": "A",
    "40": "E",
    "52": "I",
    "53": "I",
    "55": "I",
    "59": "I",
    "72": "U",
    "1925": null
  },
  "readings": {
    "18860906": {
      "anchor_only": "J.E - T - <33>.<55>.M.E - E.T - V.<59>.S - D.A.\nN.S - T.<30> - P.E.N.S.E - M.O.N - C.\nO.E.U.R - S.A.I.G.N.E - E.T - S.O.\n<72>.F - R.E - D.E - N.O.T.R.E - S.E.P.\n<31>.R. - <32>.T.I.O.N - <39> - P.E.R.P.E.\nT.U.<55>.T.E - G.U.<40>.R.I.S - T.O.<52> -\nS.E.R.A [black mark] C.O.N.S.O.L.<36>.T.<53>.N -\n<34> - <1925>.",
      "flat": "JETAIMEETVISDANSTAPENSEMONCOEURSAIGNEETSOUFREDENOTRESEPARATIONAPERPETUITEGUERISTOISERACONSOLATINA<1925>",
      "mapped": 97,
      "model_literal": "J.E - T - A.I.M.E - E.T - V.I.S - D.A.\nN.S - T.A - P.E.N.S.E - M.O.N - C.\nO.E.U.R - S.A.I.G.N.E - E.T - S.O.\nU.F - R.E - D.E - N.O.T.R.E - S.E.P.\nA.R. - A.T.I.O.N - A - P.E.R.P.E.\nT.U.I.T.E - G.U.E.R.I.S - T.O.I -\nS.E.R.A [black mark] C.O.N.S.O.L.A.T.I.N -\nA - <1925>.",
      "n": 98
    },
    "18860908": {
      "anchor_only": "L.E. F.O.R.M.A.T D.E C.E J.O.U.R.N A.L\nN E P.E.U.T S.U.F I-R.E A E.N.V.E.L.\nO.P E.R L.E.S E.P.<31>.N.S D.E M.O.N C.O.\nE.U.R L.E.S B.A.I.S.E.R.S L.E.S C.A.R.E.S\nE.S.T.O.U.S L.E.S S.E.N.T.I.M.E.N.T.S\nD.E M.O.N A.M.O.U.R Q.U.E J E.N.V.O.I.E\nH.O.T.E.L D.E G.E.N.E.V.E <38>.M.<33>.",
      "flat": "LEFORMATDECEJOURNALNEPEUTSUFIREAENVELOPERLESEPANSDEMONCOEURLESBAISERSLESCARESESTOUSLESSENTIMENTSDEMONAMOURQUEJENVOIEHOTELDEGENEVEAMA",
      "mapped": 132,
      "model_literal": "L.E. F.O.R.M.A.T D.E C.E J.O.U.R.N A.L\nN E P.E.U.T S.U.F I-R.E A E.N.V.E.L.\nO.P E.R L.E.S E.P.A.N.S D.E M.O.N C.O.\nE.U.R L.E.S B.A.I.S.E.R.S L.E.S C.A.R.E.S\nE.S.T.O.U.S L.E.S S.E.N.T.I.M.E.N.T.S\nD.E M.O.N A.M.O.U.R Q.U.E J E.N.V.O.I.E\nH.O.T.E.L D.E G.E.N.E.V.E A.M.A.",
      "n": 132
    }
  },
  "transcriptions": {
    "18860906": "9.48 - 19 - 33.55.12.44 - 4.19 - 21.59.18 - 3.37.\n13.18 - 19.30 - 15.4.13.18.42 - 12.62.13 - 2.\n14.4.71.17 - 18.25.8.6.13.42 - 43.19 - 18.62.\n72.5 - 17.4 - 3.48 - 13.14.19.17.48 - 18.4.15.\n31.17. - 32.19.8.14.13 - 39 - 15.43.17.15.42.\n19.74.55.19.4 - 6.70.40.17.8.18 - 19.62.52 -\n18.4.17.25 [black mark] 2.63.13.18.14.11.36.19.53.13 -\n34 - 1925.",
    "18860908": "11.46. 5.62.17.12.35.19 3.47 2.48 9.14.70.17.13 25.11\n13 44 15.42.71.19 18.73.5 8-17.4 37 4.13.21.43.11.\n63.15 49.17 11.41.18 4.15.31.13.18 3.47 12.14.13 2.14.\n4.20.17 11.4.18 1.25.8.18.4.17.18 11.4.18 2.35.17.43.18\n49.18.19.14.20.18 11.42.18 18.4.13.19.8.12.4.13.19.18\n3.47 12.14.13 37.12.62.74.17 16.70.4 9 47.13.21.63.8.4\n7.14.19.4.11 3.45 6.4.13.4.21.4 38.12.33."
  },
  "vowel_decade_permutations": {
    "50s_predicted": "I",
    "compatible_using_8sep_anchors": [
      "AEIOU"
    ],
    "limit": "Assumes distinct vowel assignments to the five consecutive decades; inference retrospective.",
    "tested": 120
  }
}
```

### `experiments/chatgpt_mix20_jane_transfer.py`

```python
"""Frozen generative Jane key: scan independent cropped OCR; no fitting.
Control maps: ordinary A=0, A=1 and reversed vowel-decade assignment.
"""
from pathlib import Path
import json,re,hashlib,collections
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';P=R/'07_Decouvertes'
KEY={int(n):c for n,c in json.loads((E/'chatgpt_mix20_jane.json').read_text())['model'].items()}
anchors=tuple('BAISERS SENTIMENTS SEPARATION PERPETUITE JOURNAL FORMAT GENEVE ENVOIE GUERIS SOUFFRE LETTRE PENSEE AMOUR COEUR ADORE ADORER RETOUR NOUVELLES MERCREDI DIMANCHE DEMAIN MALHEUREUX HEUREUX ATTENDS DESIRE IMPATIENCE RECEVOIR REPONSE TOUJOURS AIMES RENDEZVOUS QUAND AMITIE CHAGRIN'.split())
# Preserve numbers; separators may cross a line, not arbitrary junk. 1925 is not split.
pat=re.compile(r'(?<!\d)\d{1,2}(?:[\s.,:;–—!?\-]+\d{1,2}){4,}(?!\d)')
def dec(s,k):return ''.join(k.get(int(x),'?') for x in re.findall(r'\d+',s))
def evidence(s,k):
 return [(m[0],dec(m[0],k),[w for w in anchors if w in dec(m[0],k)]) for m in pat.finditer(s)]
# Require two distinct anchors within one OCR notice and total length >=12.
def scan(rows,k):
 hits=[];n=0
 for row in rows:
  ev=evidence(row['ocr'],k);n+=len(ev); words=sorted(set(w for _,_,ws in ev for w in ws));
  if words: hits.append({'image':row['image'],'words':words,'qualified':len(words)>=2 and sum(map(len,words))>=12,'matches':[{'cipher':a,'literal':b,'anchors':c} for a,b,c in ev if c]})
 return {'runs':n,'hits':hits,'qualified':[x['image'] for x in hits if x['qualified']]}
rows=[json.loads(l) for l in (P/'ocr.jsonl').open()];assert len(rows)==1253
controls={'A0':{i:chr(65+i) for i in range(26)},'A1':{i:chr(64+i) for i in range(1,27)},'reversed_vowel_decades':{i:('UOIEA'[(i-30)//10] if 30<=i<=79 else KEY[i]) for i in KEY}}
# Positive control with manual original transcripts (separate from OCR control).
manual=json.loads((E/'chatgpt_mix20_jane.json').read_text())['transcriptions'];m=[{'image':d,'ocr':s.replace('[black mark]','-')} for d,s in manual.items()]
# Direct compare to explicitly structured published number-letter tables.
# Only two rows labelled cipher/plain, matching column count. No positional guess.
meta=[json.loads(l) for l in (R/'Audit/donnees/annonces.jsonl').open()]; table_groups={}; used=0
for x in meta:
 for table in x.get('tables',[]):
  if len(table)!=2 or len(table[0])!=len(table[1]) or len(table[0])<3:continue
  rows2=[[str(c.get('texte','')).strip() for c in r] for r in table]
  if not (re.match(r'chiffr',rows2[0][0],re.I) and re.match(r'clair',rows2[1][0],re.I)):continue
  pairs={int(a):b.upper() for a,b in zip(rows2[0][1:],rows2[1][1:]) if re.fullmatch(r'\d{1,2}',a) and re.fullmatch(r'[A-Za-z]',b)}
  if len(pairs)<3:continue
  t=tuple(sorted(pairs.items())); table_groups.setdefault(t,[]).append(x['image']);used+=1
comp=[]
for t,ims in table_groups.items():
 overlap=[(n,c,KEY[n]) for n,c in t if n in KEY]; matches=sum(c==d for n,c,d in overlap); high=[(n,c,d) for n,c,d in overlap if n>=25];
 if len(overlap)>=3:comp.append({'images':ims,'n':len(overlap),'matches':matches,'high_n':len(high),'high_matches':sum(c==d for n,c,d in high),'contradictions':[(n,c,d) for n,c,d in overlap if c!=d]})
comp.sort(key=lambda x:(x['high_matches'],x['matches'],x['n']),reverse=True)
out={'ocr_sha256':hashlib.sha256((P/'ocr.jsonl').read_bytes()).hexdigest(),'metadata_sha256':hashlib.sha256((R/'Audit/donnees/annonces.jsonl').read_bytes()).hexdigest(),'anchors':anchors,'rule':'two distinct anchors with sum length >=12 within one ad; overlaps allowed, descriptive screen only','manual_positive':scan(m,KEY),'frozen_jane':scan(rows,KEY),'controls':{n:scan(rows,k) for n,k in controls.items()},'explicit_published_tables':{'occurrences':used,'distinct':len(table_groups),'comparisons':comp}}
print(json.dumps(out,indent=2,ensure_ascii=False,sort_keys=True))
```

### `experiments/chatgpt_mix20_jane_1886.py`

```python
"""Bounded full-issue transfer: frozen Jane rule on every available 1886 issue.
Known positive dates September 6/8 missing; no inference of exhaustive coverage.
"""
from pathlib import Path
from zipfile import ZipFile
import json,re,hashlib,collections
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; archive=R/'Audit/sources/bnf/Le-Figaro-OCR-1875-1900.zip'
K={int(n):c for n,c in json.loads((E/'chatgpt_mix20_jane.json').read_text())['model'].items()}
anchors=tuple(json.loads((E/'chatgpt_mix20_jane_transfer.json').read_text())['anchors'])
pat=re.compile(r'(?<!\d)\d{1,2}(?:[\s.,:;–—!?\-]+\d{1,2}){4,}(?!\d)')
months=collections.Counter();hits=[];sig=[];n=0;pages=0;hashes={}
with ZipFile(archive) as z:
 for f in sorted(n for n in z.namelist() if n.startswith('1886/') and n.endswith('.metadata.fulltext.json')):
  day=f.split('/')[1];months[day[:6]]+=1;raw=z.read(f); hashes[day]=hashlib.sha256(raw).hexdigest();x=json.loads(raw);n+=1
  for i,t in enumerate(x['contentAsText'],1):
   pages+=1; found=[]
   for m in pat.finditer(t):
    s=''.join(K.get(int(x),'?') for x in re.findall(r'\d+',m[0]));ws=[w for w in anchors if w in s]
    if ws:found.append({'literal':m[0],'decoded':s,'words':ws,'offset':m.start()})
   if found:
    words=sorted(set(w for x in found for w in x['words']));hits.append({'date':day,'page':i,'ark':x.get('source'),'matches':found,'qualified':len(words)>=2 and sum(map(len,words))>=12})
   for m in re.finditer(r'\bJane\b',t,re.I):
    window=t[max(0,m.start()-250):m.end()+250];groups=list(pat.finditer(window))
    if groups:sig.append({'date':day,'page':i,'ark':x.get('source'),'window':window,'runs':[g[0] for g in groups]})
print(json.dumps({'archive':str(archive.relative_to(R)),'year':1886,'issues':n,'pages':pages,'months':dict(months),'member_hashes':hashes,'known_positive_dates_available':[d for d in ['18860906','18860908'] if d in hashes],'hits':hits,'signature_windows':sig,'limit':'Only locally available issues; known positive September dates absent. OCR cannot exclude messages.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix20_candidates.py`

```python
"""Visual review of remaining 14 nonconfirmed NUM1900 candidates from MIX19."""
from pathlib import Path
import hashlib,json
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';D=R/'01_Cryptogrammes'
observations={
'18750826-Souci':'French context; 24.3.9.1, 5.3.7, 11.57.1.5.7.1.0, 11.4.0, 6.13.1.0. 0 and 57 printed. Two groups overlap 18750923-5 but direct 5-1875 reading DUNE and OUI is not syntactically convincing in those contexts.',
'18750923-5':'Printed 1.0.4.7 / 11.4.0.7 / 13.1.9.24.0.1.24.7 / 1.20.0.7 / 5.3.7 / 7.9.17.3.7.1.8 / 24.3.9.1 / 57.1 / 28 / 8.4.7.2.1. Existing partial French key 5-1875, not NUM1900.',
'18761114-DEFG':'French clear text, 16.12.5.4.7.8 projects ??MIAO under NUM1900. No positive transfer.',
'18790220':'224, 774, 9999 printed; mixed large numbers, not conventional 1..26 letter substitution.',
'18790222':'728, 432, 219 printed; mixed large numbers.',
'18790413b':'108, 606, 925, 63, 4, 9, 28, 78, 84 printed.',
'18821010-LINETTE':'19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16. Full run available; OCR fragmented near 23 and 4. No convincing NUM1900 projection; no exclusion of another language or substitution.',
'18860906-Jane':'New French homophonic rule documented separately; 9.48 begins JE, much of message readable without individual fitted values.',
'18860908-Jane':'New French homophonic rule documented separately; large initial 1 and small 1 form 11.46 (LE).',
'18870331-AVRIL':'Souvenir 10.22.5.21.2.4.1 (OCR last 1 as 4). Existing A=1 initials hypothesis.',
'18870519-AVRIL':'13.16.5.20.1.22. Existing French partial expansion E T A V.',
'18880212-AVRIL':'20.5.10.1.3.10.1.22.4.1.20. Existing A=1 initials hypothesis.',
'18890726-AVRIL':'20 es 3.5.9.20.19.9 retour 16. Clear French es/retour; A=1 initials hypothesis.',
'18891108-CHERY':'Mixed printed letters and digits, including a and e, not a pure numeric stream. Existing French CHERY-1889 key partially validated.'}
x=json.loads((E/'chatgpt_mix19_matin.json').read_text());previous=json.loads((E/'chatgpt_mix19_sittler.json').read_text())['num1900_visual_candidates'];allc={v['image'] for v in x['corpus']['candidate_runs_ge50percent'] if v['catalogue']!='confirme'};old={Path(v['image']).stem for v in previous};assert set(observations)==allc-old and len(allc)==19
out=[]
for n,o in observations.items():
 p=D/n[:4]/(n+'.jpg');out.append({'image':str(p.relative_to(D)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'observation':o})
print(json.dumps({'previous_visual_count':len(old),'new_visual_count':len(out),'total_visual_count':len(allc),'review':out,'limit':'French context, large numbers or mixed formats do not logically exclude all Portuguese plaintext or an arbitrary numeric code. No new positive NUM1900 witness.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix20_candidates.json`

```json
{
  "limit": "French context, large numbers or mixed formats do not logically exclude all Portuguese plaintext or an arbitrary numeric code. No new positive NUM1900 witness.",
  "new_visual_count": 14,
  "previous_visual_count": 5,
  "review": [
    {
      "image": "1875/18750826-Souci.jpg",
      "observation": "French context; 24.3.9.1, 5.3.7, 11.57.1.5.7.1.0, 11.4.0, 6.13.1.0. 0 and 57 printed. Two groups overlap 18750923-5 but direct 5-1875 reading DUNE and OUI is not syntactically convincing in those contexts.",
      "sha256": "3adc74cdd591aeb59b2767293a83246bf1fa6461489abe438d99fb3f904f1064"
    },
    {
      "image": "1875/18750923-5.jpg",
      "observation": "Printed 1.0.4.7 / 11.4.0.7 / 13.1.9.24.0.1.24.7 / 1.20.0.7 / 5.3.7 / 7.9.17.3.7.1.8 / 24.3.9.1 / 57.1 / 28 / 8.4.7.2.1. Existing partial French key 5-1875, not NUM1900.",
      "sha256": "87802d877652fb34274fcd7384e896d0879ae802fb631dd9d7ca0ee80e44836e"
    },
    {
      "image": "1876/18761114-DEFG.jpg",
      "observation": "French clear text, 16.12.5.4.7.8 projects ??MIAO under NUM1900. No positive transfer.",
      "sha256": "7eb61163e3eaa3329f48c63d5bafbf583c0feb53eaa64f91f3b5917ff11c4cb5"
    },
    {
      "image": "1879/18790220.jpg",
      "observation": "224, 774, 9999 printed; mixed large numbers, not conventional 1..26 letter substitution.",
      "sha256": "25aeb6c0ad2777317ef0eb168f7246965a6a3aa267ab08f98b978141a06d5027"
    },
    {
      "image": "1879/18790222.jpg",
      "observation": "728, 432, 219 printed; mixed large numbers.",
      "sha256": "8ab9d1a28a04b89c5bb06f1d11ec5d7062ead40e3cd4adea3d4b2ea7b3aeb1c7"
    },
    {
      "image": "1879/18790413b.jpg",
      "observation": "108, 606, 925, 63, 4, 9, 28, 78, 84 printed.",
      "sha256": "de6afd1fb30a2cc6ed0ec046bc1b5140a5adca5b7969c0ea1afcd1d70149e776"
    },
    {
      "image": "1882/18821010-LINETTE.jpg",
      "observation": "19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16. Full run available; OCR fragmented near 23 and 4. No convincing NUM1900 projection; no exclusion of another language or substitution.",
      "sha256": "0f6046eb2ba77b9fb733ba7c15c38111e7a2825bb3f3070de656689307b6a35c"
    },
    {
      "image": "1886/18860906-Jane.jpg",
      "observation": "New French homophonic rule documented separately; 9.48 begins JE, much of message readable without individual fitted values.",
      "sha256": "9c94a13421d89a9c56a5a7b4868c3a8113702602c97e8656612bf49f084877a2"
    },
    {
      "image": "1886/18860908-Jane.jpg",
      "observation": "New French homophonic rule documented separately; large initial 1 and small 1 form 11.46 (LE).",
      "sha256": "58a91fdd0a7b8d909f2454b14cec74f21814a239219c49928121f6573e0b20e1"
    },
    {
      "image": "1887/18870331-AVRIL.jpg",
      "observation": "Souvenir 10.22.5.21.2.4.1 (OCR last 1 as 4). Existing A=1 initials hypothesis.",
      "sha256": "c5a1ad8ecc83f06e617e6045f2127a735ec777e3e4e8c2a908b7fbec4f1026d4"
    },
    {
      "image": "1887/18870519-AVRIL.jpg",
      "observation": "13.16.5.20.1.22. Existing French partial expansion E T A V.",
      "sha256": "6dca8d55dcabe1e3d044e395ceb33dd186839ecab8216c382e4e49c64b0fb33a"
    },
    {
      "image": "1888/18880212-AVRIL.jpg",
      "observation": "20.5.10.1.3.10.1.22.4.1.20. Existing A=1 initials hypothesis.",
      "sha256": "99bff6b894a3747f82d04ccb8cdc4b18414374a38b8a10a0a09311c81f6427b6"
    },
    {
      "image": "1889/18890726-AVRIL.jpg",
      "observation": "20 es 3.5.9.20.19.9 retour 16. Clear French es/retour; A=1 initials hypothesis.",
      "sha256": "1ecaa5447e12ec8571b5fe37ee98cdc9b728171525eb05e7491ae0936b710d35"
    },
    {
      "image": "1889/18891108-CHERY.jpg",
      "observation": "Mixed printed letters and digits, including a and e, not a pure numeric stream. Existing French CHERY-1889 key partially validated.",
      "sha256": "c5ec82343417b2bf8646357ad56889beaee28d83cdb7215ed463b63f93bcf531"
    }
  ],
  "total_visual_count": 19
}
```

### `experiments/mix20_matin/access.json`

```json
[
  {
    "name": "alto6",
    "url": "https://gallica.bnf.fr/RequestDigitalElement?O=bpt6k558232t&E=ALTO&Deb=6",
    "error": "HTTP Error 403: Forbidden"
  },
  {
    "name": "pagination",
    "url": "https://gallica.bnf.fr/services/Pagination?ark=bpt6k558232t",
    "error": "HTTP Error 403: Forbidden"
  }
]
```
