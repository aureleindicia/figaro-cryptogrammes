# Campagne 013 — redécouverte transversale et extension AIM-Landais
Base : main e5118530d369e382f0030b5cb72dc5d287b511c3 (012, rapport publié). Catalogue inchangé, 295 confirmations. Les vérifications officielles 012 étaient positives et leurs entrées n'ont pas été modifiées.
## Périmètre et provenance
906 annonces sans clair publié ni confirmation, 902 OCR ; 559 après mise à l'écart de cinq ensembles saturés (nº1, 77/90/5225/444, V, B4/M9, MIG/BMA). Corpus réel Audit/donnees/annonces.jsonl et OCR de 07_Decouvertes, 295 confirmations lectures.jsonl. Empreintes au manifeste. Les OCR ne sont pas des transcriptions garanties ; les quatre annonces sans OCR sont désormais relues. Aucun fichier de catalogue ou transcription antérieur modifié.
## Expériences exécutées
- cross13 : tokens alphanumériques >=4, incidence <=20 documents, paires sur 559. R 14/10/1876 et P 15/10 quasi republication (12 tokens admissibles communs) ; P 4/11 partage g1p3go, g7u3, p1u1o53o (3, une relation indépendante). 1000 permutations de caractères des types de mots, graine 13013, 0 atteignent 3 ; non corrigé pour la sélection parmi toutes les paires, pas une p-value globale. Autres paires au plus 1 token. Quatre scans R/P/P5P5 lus. Les l/1 et 0/o peuvent être ambigus. R 4/11 possède un clair publié séparé et est un message à coupures artificielles ; pas de preuve qu'il traduit P. Alignement direct normalisé : 26 accords majoritaires /81 caractères chiffrés, longueur claire 101 (inclut marqueurs éditoriaux), non probant. P5P5 2/12 sans lien rare admissible.
- rp13_validate : 85 négatifs OCR comparables, aucun token rare commun à R. Recherche par faisceau largeur 300, vocabulaire des clairs hors 1876 (fréquence >=2), motifs bijectifs, ajustement sur octobre, novembre réservé. Tables produisent au plus des mots isolés et des fragments incohérents ; pas de clé. Le faisceau n'est pas exhaustif ; trois motifs absents du vocabulaire filtré ne réfutent pas la substitution générale. La piste R/P est fermée pour cette passe faute d'ancrage sémantique ou témoin indépendant supplémentaire.
- pattern13 : 559 annonces, 3151 documents clairs (incluent textes source avec éventuelles notes), 12087 motifs indexés de six mots, >=24 caractères, >=12 distincts ; zéro correspondance non triviale. Aucune table à valider.
- stream13 : mêmes documents, 173813 motifs de 28 caractères, >=11 symboles distincts, coupes initiales 0/1/2 mots, identité/inversion/entrelacements et inverses 2..5 ; 373136 fenêtres, zéro correspondance non triviale. Limité aux clairs présents et transformations spécifiées.
- homophone13 : six mots, >=24 caractères, >=12 répétitions, >=8 symboles distincts, 493 alignements, zéro table non bijective cohérente, aucune validation. Pas de réfutation générale de l'homophonie.
- known13 : 902 annonces, 28 tables à >=12 entrées caractère->lettre, 110900 fenêtres de 22 caractères complètement décodables, zéro fragment exact non trivial attesté dans un autre document. Ne teste pas toutes les clés ni les clairs inédits.
- group13 et group13_final : zéro table admissible. Les clés des 295 confirmations n'incluent pas AIM-Landais, qui figure dans les lectures partielles. Les tables historiques SYSTEMES sont principalement des substitutions de lettres, les deux valeurs multiples de 420 sont alternatives de lettres et non des mots. Les deux essais n'ont donc aucune portée de réfutation.
- landais13 : table AIM-Landais de 19 entrées de aim-landais.md incluse explicitement, OCR de 902, 559 ciblées, séparateur point/a conservé ; un seul hit 575a4 du 7/1/1882. Aucun document à deux coordonnées distinctes de la table ; 1000 permutations de pages 1..575 (graine 13019), zéro également. Critère collectif non discriminant, mais hit vérifié sur scan : A.I.M. réellement imprimé alors que métadonnées sans identifiant. Ce n'est pas une nouvelle famille.
- landais13_validate : lecture physique des neuf pages 15,114,406,46,66,419,543,98,575 de Napoléon Landais, Petit dictionnaire des dictionnaires français illustré, Didier, 1860, PDF historique SHA256 au manifeste, vue PDF = page imprimée +14, gauche point, droite A, rang des entrées en gras à partir de 1. Reproduction des images : pdftoppm -f P+14 -l P+14 -r 140 -png -singlefile PDF P ; détails 230 dpi pour 15,114,98,575. Sept valeurs nouvelles physiquement relevées : 15.28 aimer, 114a27 coeur, 406a9 penser, 46.7 avec, 66a2 bonheur, 419.5 plaire, 543a1 toujours. 98.9 chagrin est conditionnelle (impression 98 9, séparateur incertain). 575a4 vous déjà établi. A.I.M. 7/1/1882 : Merci de tout ce que vs avez fait pr. moi. Vous aimer de tout coeur penser à vs avec bonheur tâcherai de vous plaire toujours souhaite pas de [chagrin]. R.Y. Le scan contient aussi l'annonce distincte PARC, ne pas fusionner. La règle physique est antérieure, attestée sur les autres AIM (notamment 20/1,25/1,16/2,27/6) par aim-landais.md ; ce nouveau message est un témoin indépendant du mécanisme, non une nouvelle clé. Recherche exacte dans les 1253 OCR : aucun autre document portant les nouvelles coordonnées exactes, 46.7/66a2 fusionnés par OCR, 98.9 absent. Pas de validation supplémentaire interannonces des valeurs nouvelles. Sept occurrences documentaires nouvelles dans une annonce, une candidate ; conserver au niveau partiel sans modifier le catalogue.
## Quatre annonces hors OCR
18750527-B : « Ouvre le Dictionnaire de la conversation à la page 237, 4e ligne de la 2e colonne, page de gauche. » Tome/édition non indiqués ; aucune valeur proposée.
18861101-ArH : erratum du journal, transposition d'une ligne du 27 octobre attribuée à Ar H à tort ; ne pas déduire une clé.
18870424 : « MEUNIER à BERGÈRE. — Désesp. Recevrez brochure Swift. Rapprochez dans l'ordre de lecture lettres marquées d'un point en dessous. » Procédé stéganographique explicitement décrit, brochure annotée non identifiée ; aucune extraction possible sans exemplaire marqué. Pas de réfutation.
18881101-01 : « 01. Auras sunday. Parti 2 jours. C.J.T.FNPJ. » Abréviation non résolue.
Recherche locale OCR et métadonnées de mentions exactes de Swift/Conversation/Meunier non concluante ; aucune nouvelle source externe acquise. Ces indications sont des preuves documentaires, pas des clés reconstruites.
## Bilan et limites
10 scripts/10 JSON, huit tests avec données admissibles et deux exécutions vides (group13 et final). 902 annonces OCR et 4 scans sans OCR, 559 dans les expériences ciblées. 9 pages imprimées Landais (13 rendus, 4 détails), 9 scans d'annonces relus. Zéro nouvelle clé complète ou partielle indépendante ; extension d'une clé existante : 7 valeurs documentaires nouvelles, une candidate, 7 occurrences +1 conditionnelle, une annonce nouvellement éclaircie partiellement. Zéro annonce nouvellement confirmée intégralement, 295 confirmations. Les sept candidats 007 (20 occurrences,12 annonces) et toutes autres hypothèses antérieures restent non confirmés. R/P un rapprochement indépendant sans clair. Limites : OCR, sélection de multiples paires, modèles nuls locaux, fenêtres de clairs attestés, non-exhaustivité du faisceau. Aucun résultat de worker revendiqué. V-EXTERNAL réservé à Codex, LC15-SEG done. Pas de réouverture des familles saturées.
Reproduction depuis Figaro_collab : python experiments/chatgpt_<nom>13.py (les JSON sont créés en mode exclusif, employer copie de travail). Les scripts héritent de la préparation cross13 ; les chemins relatifs et empreintes des corpus sont conservés. Le rapport distant contient scripts et manifeste, données originales restent localement. Priorité future : autres témoins AIM avec nouvelles coordonnées, identifier tome/édition du Dictionnaire de la conversation, retrouver brochure Swift annotée ou parallèle, meilleurs OCR pour petits alphabets ; ne pas confondre absence de texte source avec réfutation cryptographique.

## Annexe : chatgpt_campagne13_manifest.tsv

```text
adc714cffc1d3253d311af6bed5a00df148620f2956625fe194145573af61692	experiments/chatgpt_cross13.py
6585d01e2255b11086d52e7254d9f8d81fb57e9aa74744f151fd413f9fcbfa22	experiments/chatgpt_group13.py
392812b19e0cc0ad9ea7ed6a4caeb93d29e74242e232790a5ec0debdc014200f	experiments/chatgpt_group13_final.py
ea42e4b1f6f13d2d1750815888f2d54355f597f239eb567b6ec8a0a3b2580692	experiments/chatgpt_homophone13.py
8c537f586a91e5431ff73ff0a9f00a7fd4f7466b9a7614082628e80a032d09a7	experiments/chatgpt_known13.py
b8e94ea343ba664f90e0aac23722cfac991026f6a0202c73efcda8eac8ca3e47	experiments/chatgpt_landais13.py
332080b3b321528c29fcee595a5f4356909fbc6e33e44cfeac51e4e452a77c4b	experiments/chatgpt_landais13_validate.py
02f8070015f873c95f646f33ced42dc0cbd399adf62775e4a168cd5d43f6487b	experiments/chatgpt_pattern13.py
02fd779b809cedaa479d31cd2a2bba98c628bdc9f5eb6626cb3c070cc720a66b	experiments/chatgpt_rp13_validate.py
7a63c9f0b77c19432c88fc0d60daaf26f6f8773466dc090afa100173951ad00f	experiments/chatgpt_stream13.py
6e528581bd0b98d8d3936bd197f0ef632f6b3b63617431ead6b951d21c0345fa	experiments/chatgpt_cross13.json
8adb6231c18f150f7ce35f1b2c7737a2e10cf58a57aff49b875f0edce1a47286	experiments/chatgpt_group13.json
5d68a65f85484e61f31775a0ba418114aad55800a70494a8c802881979871f23	experiments/chatgpt_group13_final.json
56f64726a581cecfaafb9c01f0539202b69d8b025fed278797ce99b733b59440	experiments/chatgpt_homophone13.json
9f11e986476c3c93cd95eb8fc6b206354ee04554e68ac7b9e76b5df6c2040134	experiments/chatgpt_known13.json
b2d402ab051a533ef226be59ed1da2049528f07473dbed7f5f755eb41071d3cb	experiments/chatgpt_landais13.json
dfd02eb6c200e10a5220a4f3e514a0f43b3695f2e82460e4972b12ced3d365c8	experiments/chatgpt_landais13_validate.json
c651875f1a72483aef44d585b3ad4a32c935991febca7018eb007a216d44d1ce	experiments/chatgpt_pattern13.json
a211ed888944482a5d3dcc032041f7a520070b87d34c9bea4f08e7d010339589	experiments/chatgpt_rp13_validate.json
4b8cad0f7ab4f8676b461d224899ff7a28d9d1cd536bbaa91e195600d05df9f5	experiments/chatgpt_stream13.json
048f1629a13359bb7f872bd0c5badf0129a681d7b9677892235e4235671a59ba	experiments/landais13_pages/114-detail.png
ae19182fbc501e4b07f10f5615a9c8a9ee2b7faf0f01a1fa8eeccfa16a1a1653	experiments/landais13_pages/114.png
2de172aefb2fe8e00c8cc074183dc1de17d14cc32305dd2f0330ef9111cdcf30	experiments/landais13_pages/15-detail.png
69cb73c247c131596ebbfa044003e24a6d0d58ac3ce8116363c55e27b2ac47a2	experiments/landais13_pages/15.png
b601df3d5e16e1b42875709e309db576404baf8b80f2416395e7205d20c73e6b	experiments/landais13_pages/406.png
8527fde88937e2f4e9df31ec780898d8a8d9dc1ae915dd07032175f47d8f2c67	experiments/landais13_pages/419.png
0b27d9fa7ccfa20b0d753bb3713c340eb6e3645bdc8a5a618c545e95cd5d668c	experiments/landais13_pages/46.png
160e6674b64d933f347a3c635882dc39aa133c49b887e430d6fd9ed6ba79318c	experiments/landais13_pages/543.png
146174708d1ceaf9156457ce08538d7e514782f55cf659617d69cbc348a2ccce	experiments/landais13_pages/575-detail.png
b9f9a7b87f9648419119524bc225b17e01abd80fe3a944facc46f5c0c4b87c72	experiments/landais13_pages/575.png
94ad6e20d35f4775f6da7adf436d0447aec82fdc3245736987bb4c63cce8586c	experiments/landais13_pages/66.png
6182d03f1957de6db42449ba32b950e2a1a72b09c5c1e1dae7ef441f385c7219	experiments/landais13_pages/98-detail.png
c6546018839710caee119179b139438fd0d38936508439d63cd63def69df6df8	experiments/landais13_pages/98.png
e2fc9c374f6179c9f9fdcacbefc56a0298c9270501ba752b4e2db95517b8ff6e	../Figaro/07_Decouvertes/ocr.jsonl
291840521a2d2cce124fe53f187c248cf777900a7fd630ee8110343e44b5593e	../Figaro/07_Decouvertes/preuves/lectures.jsonl
f68d1b57b2c696304c498d235352f0f97905ce3ba53dd33e74918de441ba3e07	../Figaro/07_Decouvertes/preuves/aim-landais.md
433b81172c7e48deee23ff36ad264080303979d43fe9742dc3927431dfc0a6fa	../Figaro/07_Decouvertes/verifier.py
a8cbafcf2f8eae2cc6550e1b0116c88951ddf98900bb7cce96389a6055742bdc	../Figaro/Audit/donnees/annonces.jsonl
e6946a386667f4c480fb76fd0ab83fcc3fe26eef5063f6345d7ab8e191d1339e	../Figaro/Audit/donnees/systemes.json
febed5ae4b78e549d75564ab7907bacc07827e110e85ed5439bda530d993abc6	../Figaro/Audit/sources/bibliographie/lexiques/Landais-Petit-dictionnaire.pdf
288c1006a65cbe03fe0363e8d7c3673927a26a6d19fbe4afb0c28b3e3d3b2e05	experiments/codex_m1_transcriptions.tsv
5e07850636468da26379bc3e56e657846e724f27bd3ac100bfe1e0ae77541cbd	../Figaro/07_Decouvertes/preuves/livre-1892-1893.tsv
910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68	../Figaro/07_Decouvertes/preuves/77-90-transcriptions.tsv
07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a	../Figaro/07_Decouvertes/preuves/5225-444-transcriptions.tsv
3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8	../Figaro/07_Decouvertes/preuves/v-corps.tsv
4edb6c661520568cdfa800e0e7898d6786ee1eb5326ea3870e7651929c0c891c	../Figaro/07_Decouvertes/preuves/mig-bma-numeros.tsv
faf747ab3278fdd23204cdfe17aad098c1c7ee15967cd8d803456965d5569b9a	../Figaro/01_Cryptogrammes/1876/18761014-R.jpg
efeb788dae01bb1f8dbc07084c49d66ed8f812b1f29a594290255792791bb884	../Figaro/01_Cryptogrammes/1876/18761015-P.jpg
57bc8b92d46b2f18565fc7a155477f45c999768d3cbaa621c08da7bb97387f7f	../Figaro/01_Cryptogrammes/1876/18761104-P.jpg
d0bf0386738c6b164918c135c4a6a900d7c24aaba4a732c388151edd20667971	../Figaro/01_Cryptogrammes/1876/18761202-P5P5.jpg
1082b926fd4ec2e7b3a924aca3a24f09adb4bd825238943ea1aaaecf26689783	../Figaro/01_Cryptogrammes/1875/18750527-B.jpg
b8ad57ed4a6625441895122ab8bb42d1c3178245e0cb4c240bf941db92a93df3	../Figaro/01_Cryptogrammes/1886/18861101-ArH.jpg
6ace51da4c1c55c57a06058a2049f0de238709ee89c549705cbe401383997585	../Figaro/01_Cryptogrammes/1887/18870424.jpg
bc68da8ffdedef50f03db0f53e8b284da7fbc7730394702ff9dc74ed578df99f	../Figaro/01_Cryptogrammes/1888/18881101-01.jpg
34fcede388952314b3efe4998f748eecd8e69ad673781cd53eb5ce23eb2d1dc7	../Figaro/01_Cryptogrammes/1882/18820107.jpg
```

## Annexe : chatgpt_cross13.py

```python
"""Cross-signature rare exact tokens and bijective word-shape alignments.
OCR only for discovery, manually checked R/P transcriptions below."""
import json,re,collections,hashlib,random,itertools,unicodedata
from pathlib import Path
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes'
a=list(map(json.loads,(R/'Audit/donnees/annonces.jsonl').open()))
o={r['image']:r['ocr'] for r in map(json.loads,(P/'ocr.jsonl').open())}
known={r['image'] for r in map(json.loads,(P/'preuves/lectures.jsonl').open()) if r['niveau']=='confirme'}
excluded=set()
import csv
for f in ('livre-1892-1893','77-90-transcriptions','5225-444-transcriptions','v-corps','mig-bma-numeros'):
 for r in csv.DictReader((P/'preuves'/f'{f}.tsv').open(),delimiter='\t'):excluded.add(r['image'])
for r in csv.DictReader((E/'codex_m1_transcriptions.tsv').open(),delimiter='\t'):excluded.add(r['image'])
def norm(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
def words(s):return re.findall('[a-z0-9]+',norm(s))
u={r['image']:words(o[r['image']]) for r in a if not r['texte_clair'] and r['image'] not in known and Path(r['image']).stem not in excluded and r['image'] in o}
manual={'18761014-R':'5p5 1f6o3 v5pl4fa g8l1 eg8lz3g3 p 85g 91nfi3co5o p7di2 3p3v g7u3 g1p3go 6i5p5a f8v2g53 fgo1l3ov 1l2 p1u1o53o','18761015-P':'5p5 1f6o3 v5pl4fa g8l1 eg8lz3g3 p 85g g1nfi3co5o p7di2 3p3v g7u3 g1p3go 6i5p5a f8v2g53 fgo1l3ov 1l2 p1u1o53o','18761104-P':'5p5 i3ov5 beo g1p3go gei7cao 1ge1 v5 p fez g8l1pu1 3v5p55l cie 1 f2 pv2g53 1l2 p1u1o53o p3v g7u3 8s p3go','18761202-P5P5':'5p5 mgle1 vel2 mv3c6i2g8l1 i3ml3 l3si2 gep3p9f5 osf8i15p g8s3co5 s5sf3z5o 6c8sp3go 3vclesi3i3 f3m1bp8'}
for k,s in manual.items():u['1876/'+k+'.jpg']=s.split()
# first two are dependent duplicate; train Oct 14, validate November and December.
def rare(w):return len(w)>=4 and any(c.isdigit() for c in w) and any(c.isalpha() for c in w)
ix=collections.defaultdict(set)
for im,w in u.items():
 for t in set(w):
  if rare(t):ix[t].add(im)
edges=collections.defaultdict(list)
for t,ims in ix.items():
 if len(ims)<=20:
  for x,y in itertools.combinations(sorted(ims),2):edges[x,y].append(t)
rank=sorted(((len(ts),sum(map(len,ts)),x,y,sorted(ts)) for (x,y),ts in edges.items()),reverse=True)
# null: shuffle token characters within each word preserving its length and multiplicity.
rng=random.Random(13013)
train=set(manual['18761014-R'].split()); hold=manual['18761104-P'].split()
def overlap(w):return len({t for t in w if rare(t)}&train)
obs=overlap(hold); null=[]
for _ in range(1000):
 m={}
 for t in set(hold):
  z=list(t);rng.shuffle(z);m[t]=''.join(z)
 null.append(overlap([m[t] for t in hold]))
# test same-day plaintext: exact character length and bijective aligned substitution.
r=next(r for r in a if r['image']=='1876/18761104-R.jpg')
plain=words(r['texte_clair'].split('\n\n\n')[-1])
cipher=manual['18761104-P'].split()[1:]
cs=''.join(cipher);ps=''.join(plain)
def consistency(c,p):
 pairs=collections.defaultdict(collections.Counter)
 for x,y in zip(c,p):pairs[x][y]+=1
 return sum(max(v.values()) for v in pairs.values()),len(c),len(p)
out=dict(corpus=len(u),excluded=len(excluded),manual=manual,rank=rank[:150],rp_overlap=obs,null_ge=sum(n>=obs for n in null),null_n=len(null),r_text=r['texte_clair'],alignment=consistency(cs,ps),rp_hits=[x for x in rank if any('18761014-R' in t or '18761104-P' in t or '18761202-P5P5' in t for t in x[2:4])],hashes={str(p.name):hashlib.sha256(p.read_bytes()).hexdigest() for p in (P/'ocr.jsonl',P/'preuves/lectures.jsonl',R/'Audit/donnees/annonces.jsonl')})
with (E/'chatgpt_cross13.json').open('x') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print('corpus',len(u),'overlap',obs,'null',out['null_ge'],'alignment',out['alignment']);print('R plain',r['texte_clair']);print('top',*rank[:20],sep='\n');print('RP',out['rp_hits'][:15])
```

## Annexe : chatgpt_group13_final.py

```python
"""Authenticated multi-symbol lexical tables, preserving punctuation.
Apply unchanged maps to OCR; 3 distinct consecutive entries must decode
to an attested phrase. Shuffle values within each fixed table as null."""
from pathlib import Path
import collections,json,random,re,sys
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
sys.path.insert(0,str(P));import verifier as v
knownrows=[r for r in map(json.loads,(P/'preuves/lectures.jsonl').open()) if r['niveau']=='confirme']
tables={}
for k in sorted({r['cle'] for r in knownrows}|set(v.SYSTEMES)):
 try:m=v.mapping(k)
 except (KeyError,IndexError,TypeError,ValueError):continue
 m={x.lower():words(y)[0] for x,y in m.items() if re.fullmatch(r'[a-z0-9]+(?:[.,;:/-][a-z0-9]+)*',x.lower()) and len(x)>=2 and len(words(y))==1 and len(words(y)[0])>=2}
 if len(m)>=3:tables[k]=m
phrases=collections.defaultdict(set)
for im,w in [(r['image'],words(r['texte_clair'])) for r in a if r['texte_clair']]+[(r['image'],words(r['clair_litteral'])) for r in knownrows]:
 for i in range(len(w)-2):phrases[tuple(w[i:i+3])].add(im)
all_u={r['image']:re.findall(r'[a-z0-9]+(?:[.,;:/-][a-z0-9]+)*',norm(o[r['image']])) for r in a if not r['texte_clair'] and r['image'] not in known and r['image'] in o}
rng=random.Random(13017);hits=[];eligible=[];null=[];coverage=collections.Counter()
for key,m in tables.items():
 for im,w in all_u.items():
  coverage[key]+=sum(c in m for c in w)
  for i in range(len(w)-2):
   z=w[i:i+3]
   if len(set(z))!=3 or not all(c in m for c in z):continue
   eligible.append((key,im,i,z))
   p=tuple(m[c] for c in z)
   if phrases.get(p,set())-{im}:hits.append((key,im,i,z,p,sorted(phrases[p]-{im})))
for _ in range(100):
 maps={}
 for k,m in tables.items():
  vals=list(m.values());rng.shuffle(vals);maps[k]=dict(zip(m,vals))
 null.append(sum(bool(phrases.get(tuple(maps[k][c] for c in z),set())-{im}) for k,im,i,z in eligible))
out=dict(corpus=len(all_u),tables={k:len(m) for k,m in tables.items()},coverage=coverage,eligible=eligible,hits=hits,null=null)
with (E/'chatgpt_group13_final.json').open('x') as f:json.dump(out,f,indent=2)
print('corpus',len(all_u),'tables',out['tables'],'coverage',coverage,'eligible',len(eligible),'hits',hits[:20],'null max',max(null))
```

## Annexe : chatgpt_group13.py

```python
"""Known nomenclator reuse independent of word boundaries in plaintext:
learn exact cipher-group -> word pairs from confirmed aligned readings only;
require 3 consecutive distinct groups to predict an attested phrase.
No new maps inferred from target. Compare shuffled group-to-word maps."""
from pathlib import Path
import collections,json,random,re,sys
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
sys.path.insert(0,str(P));import verifier as v
knownrows=[r for r in map(json.loads,(P/'preuves/lectures.jsonl').open()) if r['niveau']=='confirme']
tables={}
for k in sorted({r['cle'] for r in knownrows}):
 try:m=v.mapping(k)
 except (KeyError,IndexError,TypeError,ValueError):continue
 # Preserve full multi-character code groups, not per-character mappings.
 m={x.lower():words(y)[0] for x,y in m.items() if re.fullmatch('[a-z0-9]+',x.lower()) and len(x)>=2 and len(words(y))==1 and len(words(y)[0])>=2}
 if len(m)>=3:tables[k]=m
phrases=collections.defaultdict(set)
for im,w in [(r['image'],words(r['texte_clair'])) for r in a if r['texte_clair']]+[(r['image'],words(r['clair_litteral'])) for r in knownrows]:
 for i in range(len(w)-2):phrases[tuple(w[i:i+3])].add(im)
all_u={r['image']:words(o[r['image']]) for r in a if not r['texte_clair'] and r['image'] not in known and r['image'] in o}
for k,z in manual.items():all_u['1876/'+k+'.jpg']=z.split()
rng=random.Random(13017);hits=[];eligible=[];null=[]
for key,m in tables.items():
 for im,w in all_u.items():
  for i in range(len(w)-2):
   z=w[i:i+3]
   if len(set(z))!=3 or not all(c in m for c in z):continue
   eligible.append((key,im,i,z))
   p=tuple(m[c] for c in z)
   if phrases.get(p,set())-{im}:hits.append((key,im,i,z,p,sorted(phrases[p]-{im})))
for _ in range(100):
 maps={}
 for k,m in tables.items():
  vals=list(m.values());rng.shuffle(vals);maps[k]=dict(zip(m,vals))
 null.append(sum(bool(phrases.get(tuple(maps[k][c] for c in z),set())-{im}) for k,im,i,z in eligible))
out=dict(corpus=len(all_u),tables={k:len(m) for k,m in tables.items()},eligible=eligible,hits=hits,null=null)
with (E/'chatgpt_group13.json').open('x') as f:json.dump(out,f,indent=2)
print('corpus',len(all_u),'tables',out['tables'],'eligible',len(eligible),'hits',hits[:20],'null max',max(null))
```

## Annexe : chatgpt_homophone13.py

```python
"""Non-bijective word-aligned crib search: every cipher symbol must have
one plaintext value, but many symbols may represent the same letter.
Freeze candidate maps on one ad, search independent ads for exact phrases.
Use lengths and a minimum of repeated-character constraints to avoid
unconstrained alignments. No promotion without image review."""
from pathlib import Path
import collections,json,itertools
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
plain=[(r['image'],words(r['texte_clair'])) for r in a if r['texte_clair']]
plain += [(r['image'],words(r['clair_litteral'])) for r in map(json.loads,(P/'preuves/lectures.jsonl').open()) if r['niveau']=='confirme']
ix=collections.defaultdict(list)
for im,w in plain:
 for i in range(len(w)-5):
  z=w[i:i+6];q=''.join(z)
  if len(q)>=24 and q.isalpha():ix[tuple(map(len,z))].append((im,i,z))
hits=[];checks=0
for im,w in u.items():
 for i in range(len(w)-5):
  z=w[i:i+6];q=''.join(z)
  if len(q)<24 or len(q)-len(set(q))<12 or len(set(q))<8:continue
  for ref,j,p in ix.get(tuple(map(len,z)),[]):
   if ref==im:continue
   checks+=1
   m=dict(zip(q,''.join(p)))
   if ''.join(m[c] for c in q)!=''.join(p) or len(set(m.values()))==len(m) or all(k==v for k,v in m.items()):continue
   hits.append(dict(image=im,offset=i,cipher=z,ref=ref,plain=p,map=m))
# Independent 4-word phrase validation; no extension of learned mapping.
phrases={tuple(w[i:i+4]) for _,w in plain for i in range(len(w)-3) if len(''.join(w[i:i+4]))>=16}
for h in hits:
 m=h['map'];v=[]
 for im,w in u.items():
  if im==h['image']:continue
  for i in range(len(w)-3):
   z=w[i:i+4];q=''.join(z)
   if len(q)<16 or not set(q)<=m.keys():continue
   p=tuple(''.join(m[c] for c in t) for t in z)
   if p in phrases and p!=tuple(z):v.append((im,i,z,p))
 h['validation']=v
out=dict(corpus=len(u),plain=len(plain),comparisons=checks,hits=hits)
with (E/'chatgpt_homophone13.json').open('x') as f:json.dump(out,f,indent=2)
print('corpus',len(u),'comparisons',checks,'hits',len(hits),'validated',sum(bool(h['validation']) for h in hits),flush=True)
print(hits[:5])
```

## Annexe : chatgpt_known13.py

```python
"""Cross-family reuse of established tables under artificial word cuts.
Unlike direct key scoring, require exact long decoded phrases from a different
historical document. Search all 902 OCR-bearing unresolved ads; tag exclusions
rather than fitting models to the saturated families."""
from pathlib import Path
import json,collections,sys,re,hashlib
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
sys.path.insert(0,str(P))
import verifier as v
all_u={r['image']:words(o[r['image']]) for r in a if not r['texte_clair'] and r['image'] not in known and r['image'] in o}
for k,z in manual.items():all_u['1876/'+k+'.jpg']=z.split()
keys=collections.Counter(r['cle'] for r in map(json.loads,(P/'preuves/lectures.jsonl').open()) if r['niveau']=='confirme')
tables={}
for k in keys:
 try:m=v.mapping(k)
 except (KeyError,IndexError,TypeError,ValueError):continue
 m={x.lower():y.lower() for x,y in m.items() if len(x)==len(y)==1 and x.isascii() and x.isalnum() and y.isascii() and y.isalpha()}
 if len(m)>=12:tables[k]=m
N=22
ix=collections.defaultdict(set)
for r in a:
 if r['texte_clair']:
  w=''.join(words(r['texte_clair']))
  for i in range(len(w)-N+1):
   z=w[i:i+N]
   if z.isalpha():ix[z].add(r['image'])
for r in map(json.loads,(P/'preuves/lectures.jsonl').open()):
 if r['niveau']!='confirme':continue
 w=''.join(words(r['clair_litteral']))
 for i in range(len(w)-N+1):
  z=w[i:i+N]
  if z.isalpha():ix[z].add(r['image'])
hits=[];checks=0
for im,ws in all_u.items():
 q=''.join(ws)
 for key,m in tables.items():
  d=''.join(m.get(c,'?') for c in q)
  for match in re.finditer('[a-z]{22,}',d):
   w=match[0]
   for j in range(len(w)-N+1):
    z=w[j:j+N];checks+=1
    refs=ix.get(z,set())-{im}
    if refs and z!=q[match.start()+j:match.start()+j+N]:
     hits.append(dict(image=im,key=key,offset=match.start()+j,plain=z,refs=sorted(refs),saturated=Path(im).stem in excluded))
out=dict(corpus=len(all_u),focus=len(u),tables=list(tables),checks=checks,hits=hits)
with (E/'chatgpt_known13.json').open('x') as f:json.dump(out,f,indent=2)
print('corpus',len(all_u),'tables',len(tables),'windows',checks,'hits',len(hits),flush=True)
print(hits[:30])
```

## Annexe : chatgpt_landais13_validate.py

```python
"""Frozen Landais coordinate rule from aim-landais.md; newly read headwords
are physical observations, not fitted to language. Search exact printed
coordinates across OCR, then separate AIM from other signatures.
No catalogue promotion; 98.9 punctuation uncertain on 7 January."""
from pathlib import Path
import json,re,hashlib,collections
E=Path(__file__).resolve().parent
R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes'
# Each entry read from the 1860 facsimile; page, column, rank explicit.
new={'15.28':'aimer','114a27':'coeur','406a9':'penser','46.7':'avec','66a2':'bonheur','419.5':'plaire','543a1':'toujours','98.9':'chagrin'}
prior={'575a4':'vous'}
rows=list(map(json.loads,(P/'ocr.jsonl').open()))
hits={c:[] for c in new|prior}
for r in rows:
 s=r['ocr'].lower()
 for c in hits:
  if re.search(r'(?<![a-z0-9])'+re.escape(c)+r'(?![a-z0-9])',s):hits[c].append(r['image'])
# Existing source's other lexical witnesses, not used to fit new entries.
source=(P/'preuves/aim-landais.md').read_text()
assert '575a4 | Vous' in source
im=R/'01_Cryptogrammes/1882/18820107.jpg'
codes=['575a4','15.28','114a27','406a9','46.7','66a2','419.5','543a1','98.9']
files=[im,R/'Audit/sources/bibliographie/lexiques/Landais-Petit-dictionnaire.pdf',P/'preuves/aim-landais.md',P/'ocr.jsonl']+sorted((E/'landais13_pages').glob('*.png'))
out=dict(new=new,prior=prior,ocr_documents=len(rows),hits=hits,ordered=[(c,(prior|new)[c]) for c in codes],uncertain=['98 9: separator not clearly visible; interpret as 98.9 only conditionally'],reading="Merci de tout ce que vs avez fait pr. moi. Vous aimer de tout coeur penser à vs avec bonheur tâcherai de vous plaire toujours souhaite pas de [chagrin]. R. Y.",sha256={str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in files})
with (E/'chatgpt_landais13_validate.json').open('x') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print('ocr',len(rows),'hits',hits,'reading',out['reading'])
```

## Annexe : chatgpt_landais13.py

```python
"""Explicit transfer of authenticated AIM-Landais coordinates.
Compare exact tokens only, preserving internal dots and a separators.
Two distinct coordinates in one independent message is the minimal candidate.
Null permutes page labels, preserving each within-page coordinate structure."""
from pathlib import Path
import collections,json,random,re,sys,hashlib
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
sys.path.insert(0,str(P));import verifier as v
m=v.mapping('AIM-Landais')
rg=r'(?<![a-z0-9])\d{1,3}(?:a|\.)\d{1,3}(?![a-z0-9])'
rows={r['image']:re.findall(rg,norm(o[r['image']])) for r in a if not r['texte_clair'] and r['image'] not in known and r['image'] in o}
hits={im:sorted(set(w)&m.keys()) for im,w in rows.items() if set(w)&m.keys()}
focus={im:w for im,w in rows.items() if Path(im).stem not in excluded}
rng=random.Random(13019)
pages=sorted({int(re.match(r'\d+',c)[0]) for c in m})
def count(key):return sum(len(set(w)&key)>=2 for w in focus.values())
null=[]
for _ in range(1000):
 q=rng.sample(range(1,576),len(pages));m2=dict(zip(pages,q))
 key={str(m2[int(re.match(r'\d+',c)[0])])+re.sub(r'^\d+','',c) for c in m}
 null.append(count(key))
out=dict(corpus=len(rows),focus=len(focus),table=m,hits=hits,focus_multiple=count(set(m)),null=null)
with (E/'chatgpt_landais13.json').open('x') as f:json.dump(out,f,indent=2)
print('corpus',len(rows),'focus',len(focus),'hits',hits,'multiple focus',out['focus_multiple'],'null max',max(null),flush=True)
```

## Annexe : chatgpt_pattern13.py

```python
"""Cross-corpus matching of exact equality patterns (unknown bijective
substitution), with chronological independent validation of learned maps."""
from pathlib import Path
import collections,json,re,itertools
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
def pat(w):
 d={};return tuple(d.setdefault(c,len(d)) for c in w)
def gram(ws):return ''.join(ws)
# Search complete 6-word windows, preserving lengths and equality across words.
# Clear texts only, including established literal decryptions.
plain=[(r['image'],words(r['texte_clair'])) for r in a if r['texte_clair']]
plain += [(r['image'],words(r['clair_litteral'])) for r in map(json.loads,(P/'preuves/lectures.jsonl').open()) if r['niveau']=='confirme']
def windows(ws):
 for i in range(len(ws)-5):
  w=ws[i:i+6];q=gram(w)
  if len(q)>=24 and len(set(q))>=12:yield i,w,(tuple(map(len,w)),pat(q))
ix=collections.defaultdict(list)
for im,w in plain:
 for i,ws,k in windows(w):ix[k].append((im,i,ws))
hits=[]
for im,w in u.items():
 for i,ws,k in windows(w):
  for ref,j,ps in ix.get(k,[]):
   if im==ref:continue
   m=dict(zip(gram(ws),gram(ps)))
   if all(x==y for x,y in m.items()):continue
   hits.append(dict(image=im,offset=i,cipher=ws,reference=ref,plain=ps,mapping=m))
# A candidate table must decode independent unseen windows, not the matched
# window. Require >=4 words, >=16 chars, all mapped, exact published phrase.
phrases=set()
for im,w in plain:
 for i in range(len(w)-3):phrases.add(tuple(w[i:i+4]))
for h in hits:
 m=h['mapping'];v=[]
 for im,w in u.items():
  if im==h['image']:continue
  for i in range(len(w)-3):
   ws=w[i:i+4]
   if len(gram(ws))<16 or not set(gram(ws))<=m.keys():continue
   d=tuple(''.join(m[c] for c in t) for t in ws)
   if d in phrases and d!=tuple(ws):v.append((im,i,ws,d))
 h['validation']=v
out=dict(corpus=len(u),plain_documents=len(plain),pattern_count=len(ix),hits=hits)
with (E/'chatgpt_pattern13.json').open('x') as f:json.dump(out,f,indent=2)
print('corpus',len(u),'plain',len(plain),'patterns',len(ix),'hits',len(hits),'validated',sum(bool(h['validation']) for h in hits));print(hits[:10])
```

## Annexe : chatgpt_rp13_validate.py

```python
"""Empirical negative controls and dictionary-pattern constraints for R/P.
Hold out November from October lexical fitting; no OCR-only promotion."""
from pathlib import Path
import json,re,collections,random,unicodedata,itertools,math
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
def pat(w):
 d={};return tuple(d.setdefault(c,len(d)) for c in w)
tr=manual['18761014-R'].split()[1:]
te=manual['18761104-P'].split()[1:]
# comparable empirical control: mixed alphanumeric ads with >=3 qualifying words.
eligible={im:{t for t in ws if len(t)>=4 and any(c.isdigit() for c in t) and any(c.isalpha() for c in t)} for im,ws in u.items() if not any(k in im for k in manual)}
eligible={im:w for im,w in eligible.items() if len(w)>=3}
train=set(tr)
counts=[(im,len(train&w)) for im,w in eligible.items()]
# Dictionary candidates from published French plaintexts, excluding 1876.
freq=collections.Counter(w for r in a if r['texte_clair'] and not r['image'].startswith('1876/') for w in words(r['texte_clair']) if w.isalpha())
vocab=collections.defaultdict(list)
for w,n in freq.items():
 if n>=2:vocab[pat(w)].append(w)
def compatible(w,p,m):
 q=dict(m);rev={v:k for k,v in q.items()}
 for x,y in zip(w,p):
  if x in q and q[x]!=y or y in rev and rev[y]!=x:return None
  q[x]=y;rev[y]=x
 return q
# Exact lexical substitution across the eight longest October words.
# Beam search approximates lexical coverage, permits skipping words.
beam=[({},0,[])]
targets=sorted(set(tr),key=lambda w:(len(vocab[pat(w)])==0,len(vocab[pat(w)]),-len(w)))
for w in targets:
 cand=vocab[pat(w)]
 nb=[]
 for m,score,assigned in beam:
  nb.append((m,score,assigned))
  for p in cand:
   q=compatible(w,p,m)
   if q is not None:nb.append((q,score+len(w)+.1*math.log(freq[p]),assigned+[(w,p)]))
 nb.sort(key=lambda x:x[1],reverse=True)
 beam=nb[:300]
results=[]
for m,sc,assigned in beam[:30]:
 held=[(w,''.join(m.get(c,'?') for c in w)) for w in te if w not in train]
 results.append(dict(mapping=m,score=sc,train=assigned,holdout=held,known_words=sum(p in freq for w,p in held)))
out=dict(eligible=len(eligible),empirical_max=max((n for _,n in counts),default=0),controls=counts,train_patterns=[(w,len(vocab[pat(w)])) for w in targets],models=results)
with (E/'chatgpt_rp13_validate.json').open('x') as f:json.dump(out,f,indent=2)
print('controls',len(eligible),out['empirical_max']);print('patterns',out['train_patterns']);print('models',results[:3])
```

## Annexe : chatgpt_stream13.py

```python
"""Look for a shared reversible rearrangement of symbols, ignoring printed
word cuts. Exact long equality patterns against plaintext windows.
A fixed transformation is required; no search over arbitrary permutations."""
from pathlib import Path
import collections,json,itertools
E=Path(__file__).resolve().parent
s=E/'chatgpt_cross13.py'
exec(compile(s.read_text().split('# first two')[0],str(s),'exec'),globals())
def pat(s):
 d={};return tuple(d.setdefault(c,len(d)) for c in s)
def transform(s):
 yield 'identity',s
 yield 'reverse',s[::-1]
 for k in (2,3,4,5):
  yield 'stride'+str(k),''.join(s[i::k] for i in range(k))
  n=len(s);lens=[len(range(i,n,k)) for i in range(k)]
  pos=list(itertools.accumulate([0]+lens))
  yield 'unstride'+str(k),''.join(s[pos[i]+j] for j in range(max(lens)) for i in range(k) if j<lens[i])
N=28
ix=collections.defaultdict(list)
plain=[(r['image'],''.join(words(r['texte_clair']))) for r in a if r['texte_clair']]
plain += [(r['image'],''.join(words(r['clair_litteral']))) for r in map(json.loads,(P/'preuves/lectures.jsonl').open()) if r['niveau']=='confirme']
for im,w in plain:
 for i in range(len(w)-N+1):
  z=w[i:i+N]
  if len(set(z))>=11:ix[pat(z)].append((im,i,z))
hits=[];tested=0
for im,ws in u.items():
 for cut in (0,1,2):
  for method,w in transform(''.join(ws[cut:])):
   for i in range(len(w)-N+1):
    z=w[i:i+N]
    if len(set(z))<11:continue
    tested+=1
    for ref,j,p in ix.get(pat(z),[]):
     if ref==im:continue
     m=dict(zip(z,p))
     if all(k==v for k,v in m.items()):continue
     hits.append(dict(image=im,cut=cut,method=method,offset=i,cipher=z,ref=ref,plain=p,mapping=m))
out=dict(corpus=len(u),plain=len(plain),patterns=len(ix),windows_tested=tested,hits=hits)
with (E/'chatgpt_stream13.json').open('x') as f:json.dump(out,f,indent=2)
print('corpus',len(u),'plain',len(plain),'patterns',len(ix),'tested',tested,'hits',len(hits),flush=True)
print(hits[:20])
```

