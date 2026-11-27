# Campagne 019 — témoin Matin et contrôle historique Sittler

27 novembre 2026. ChatGPT ; découverte NUM1900 attribuée à Codex, relecture 018 inchangée. Base main 5e306ee23880630ca2c3556d8af2aa6673bf4644, manifeste 018 vérifié (12 entrées). MIX19 réservé à chatgpt. Aucun message Codex postérieur à sa passation de 13:26:27 UTC au dernier contrôle ; NUM1900-MATIN et KEY15-BOOK restent réservées à Codex. Aucun changement de catalogue, de clé NUM1900 ou de transcriptions du corpus. Aucun téléchargement massif.

## Le Matin : acquisition décisive grâce à l'utilisateur

L'utilisateur a fourni le fichier local `Le Matin _ derniers télégrammes de la nuit _ Gallica.mht`, 247141 octets, SHA256 `8f1ed6a9aee05368030dfd9af1a5cc15d9764fa5b9a9a25e9fffa8be56a28d4e`. C'est un export HTML MIME du mode texte de Gallica, non un fac-similé. Les métadonnées du document confirment 16 juillet 1900, n°5986, 6 vues, ARK **bpt6k558232t**. Source : https://gallica.bnf.fr/ark:/12148/bpt6k558232t/f1.image/f1n6.texteBrut . La séparation par sept balises HR délimite notice, six pages, fin. Les 227027 caractères textuels des six pages sont examinés séparément. Le fichier utilisateur est conservé sans modification, non publié dans le dépôt. Le contenu textuel et les empreintes des pages sont conservés localement. Un essai ciblé IIIF `https://gallica.bnf.fr/iiif/ark:/12148/bpt6k558232t/f6/full/1000,/0/default.jpg` a retourné 403 ; aucune image n'a été obtenue. La BnF annonce un index titre/date/ARK de 4 Mo sur https://api.bnf.fr/fr/documents-de-presse-numerises-en-mode-article-du-projet-europeana-newspapers ; l'index n'est plus nécessaire pour ce numéro. Une requête de transfert a affiché le dossier metadonnees, un autre essai DNS a échoué. Aucun ZIP de 1,9 Go téléchargé.

Crible `experiments/chatgpt_mix19_matin.py` : clé de juin à 11 valeurs figée (1=C,2=N,4=I,5=M,6=U,7=A,8=O,9=E,10=R,13=S,17=T) ; les valeurs 21=H, 23=L/V et 15 inconnue ne sont pas introduites. Recherche de suites d'au moins cinq petits nombres, séparateurs stricts ponctués ou élargis aux espaces ; recherche des six motifs ENCONTREI, ESTOU, IMMENSAMENTE, TRISTE, CARTA, MATIN et variantes à une erreur numérique pour motifs de longueur >=6. Contrôles positifs synthétiques IMMENSAMENTE et MATIN. Liste explicite de mots portugais et titres de rubriques recherchés. Résultat : 0 suite stricte sur six pages, 2 suites élargies toutes deux p4 dans les cotations financières (8 60 98 65 3 1 et 20 25 21 25 90), 0 motif exact, 0 motif à une erreur, 0 mot portugais dans la liste. Une compagnie ferroviaire portugaise p4 et deux occurrences non pertinentes de correspondance (p2 archives Thiers, p6 cours par correspondance). Les petites annonces et leur tarif se trouvent **p6**, rubriques commerciales dont DIVERS. Aucun intitulé Correspondance personnelle dans l'OCR. La lecture de cette page en image est prioritaire : https://gallica.bnf.fr/ark:/12148/bpt6k558232t/f6.item . Si l'utilisateur peut fournir la page 6 en PDF/image, la revue visuelle permettra de rechercher les notices omises/altérées, y compris les messages en clair ou sous signature. Si rien n'apparaît, examiner les autres pages, les numéros voisins et l'éventualité d'une autre édition ou d'une annonce non publiée. La prédiction n'est ni confirmée ni définitivement réfutée. Aucun troisième témoin ni nouvelle valeur NUM1900 n'est établi.

## Corpus portugais et candidats

4054 notices, dont 1253 initialement non résolues, 1253 OCR. Validation : 295 confirmé, 146 partiel, 36 hypothèse. Les deux annonces NUM1900 (25 juin et 15 juillet) sont les deux identifications positives actuellement connues et hors catalogue. La recherche d'indices explicites dans les métadonnées retrouve seulement 18771108-R (mention française du Portugal). Zéro mot de la liste portugaise dans l'OCR des 1253, ce qui ne permet aucun dénombrement exhaustif des langues chiffrées.

Le classement exploratoire nouveau utilise la couverture de la clé de juin (>=50% des chiffres connus) dans les suites déjà proches du format de NUM1900 : 39 suites dans 27 annonces, dont 13 annonces absentes du catalogue, 3 partielles, 3 hypothèses, 8 confirmées. 29 suites dans 19 annonces non confirmées. Il recoupe le crible antérieur de Codex et ne constitue pas un nouveau crible indépendant. Cinq fac-similés de candidats non confirmés examinés, empreintes dans `chatgpt_mix19_sittler.json` : OPQ 12 avril et 6 octobre 1877, P37 21 et 26 avril 1883, 21 du 2 décembre 1891. OPQ associe français et allemand (Mit schmerzen) ; OCR 12.5.14.8 est 12.7.14.8. P37 imprime bien 109,138,120 et du texte français ; le dernier 2 de l'OCR du 26 avril est parasite. La série 21 de 1891 utilise aussi d,j,p imprimés, que l'OCR confond parfois avec des chiffres. Aucun transfert portugais établi. La restriction des codes à 1–26 ne découle pas de la clé partielle ; les grands entiers excluent uniquement un modèle à alphabet numérique conventionnel borné, pas toute substitution numérique. Les deux annonces FL de 1896 et 1900 retrouvées par le classement sont déjà confirmées en français (Rentré), donc pas de nouveau témoin.

## Nouveau contrôle positif Sittler : source publiée de Bazeries

Dans le PDF local `Bazeries-1901.pdf`, pp142–144 (vues 154–156) Bazeries reproduit explicitement son fascicule *Introduction et usage*, p5, 1893. Source originale secondaire au fascicule (l'auteur le cite et le reproduit en 1901) ; pas le manuel complet ni la table nº3. Les trois pages ont été rendues et lues visuellement, dont agrandissement du cryptogramme. La pagination réelle est décalée de +4, et l'ordre des chiffres (1,3 pour page ; 2,4 pour rang) est explicitement donné. Le texte comporte les douze groupes `2213 2379 2836 5034 6360 9051 1302 1086 7131 2394 7514 1933`. L'OCR pdftotext donnait 1036 au lieu de **1086** ; image décisive. Traduction publiée : Je désire emprunter 17 millions, pouvez-vous vous charger de les réaliser et à quelles conditions ? Les formes éditoriales ne sont pas toutes des cellules littérales.

Expérience `chatgpt_mix19_sittler.py` : règle historique figée ; calibration unique 5034 -> Million, rang 04, page physique57, recherche dans index local existant. 1879 : page manuscrite77, donc +20 par rapport au repère réel de Bazeries et +24 depuis le chiffre. 1889 : page manuscrite82, +25 réel, +29 chiffre. Les 11 autres groupes sont réservés au contrôle. 1879, 11/12 cellules dans l'index, 1889, 6/12 (absence n'est pas réfutation). En laissant également libres les 24 ordres de chiffres avec seule ancre Million, deux hypothèses sur chaque index : 1879 une seule prédit les deux contrôles littéraux Dix-sept et Emprunter, exactement ordre 1,3,2,4 +24 ; 1889 les deux cellules manquent pour le bon ordre, aucune réussite conjointe. C'est un contrôle rétrospectif avec réponse historique connue, pas une découverte aveugle ; les deux cribs sont indépendants du calibrage.

Lecture physique des douze cellules 1879, en utilisant les images locales de l'archive Sittler, dont le folio exclu par le filtre OCR (RA1-PA26, 45 cellules OCR seulement). 2394 -> 53:34 Et à ; 1086 -> 42:06 De. Avec le faux 1036 on obtient 37:06 Compatir, compassion. Les douze cellules physiques sont compatibles avec la traduction historique au niveau des lemmes et locutions : Je désirer / Emprunter / Dix-sept / Million / Pouvez-vous / Vous / Charger, charge / De / Réaliser, réalisation / Et à / Quels ou quelles / Condition. L'article [les] et les flexions sont éditoriaux, pas littéralement codés. Ce contrôle valide matériellement une règle historique et montre qu'une erreur de chiffre et un seuil de complétude OCR peuvent créer de faux échecs. Il ne valide pas toutes les entrées de l'index et ne transforme pas les négatifs précédents en preuves universelles. Manifestes et scans `experiments/mix19_sittler/`.

Transfert de la règle historique exacte au corpus (pas de ré-estimation) : 7 annonces 1888–1893, 172 groupes explicites, 140 entrées OCR disponibles. Contrôles d'élision visuels des deux dates : m'5594 -> 83:54 Palpiter, palpitation ; m'5704 -> 74:74 Mardi. Deux incompatibilités sous lecture concaténative littérale, corroborées sur fac-similés. La clé de la dépêche financière de Bazeries ne transfère donc pas telle quelle à cette correspondance ; cela n'exclut ni autre clé Sittler, ni code de syllabes, ni répertoire personnel, ni changements de clés. Les permutations générales avaient déjà été testées en 015 ; ici seul le contrôle externe historique et son application figée sont nouveaux. Ne pas répéter les recherches générales.

## Autres sources et auxiliaires

La piste Hermann (4 pages, LCCN 96137174), les notices BnF/LoC de Mailhol et les indications Valerio pp30–32 (pagination régulière et unités invariantes) étaient déjà identifiées par Codex ; aucune nouvelle table complète acquise. Le fascicule d'introduction Bazeries est attesté dans la citation de 1901 et l'annonce de l'éditeur (https://upload.wikimedia.org/wikipedia/commons/0/0b/Les_chiffres_secrets_d%C3%A9voil%C3%A9s%2C_%C3%89tienne_Bazeries%2C_1901.pdf), mais l'exemplaire intégral, Mailhol, Coste, BODI restent à obtenir. Pas de nouveau témoin MIG/BMA, M1/B4/M9, AIM ni reconstruction Landais supplémentaire. Ces objectifs sont ouverts ; la présente phase ne les prétend pas résolus.

CoS : statut des quatre workers toujours failed, 2 slots libres, Background chats false et limites 3/2/2 vérifiées. Extension 2.1.55 reconnectée à 13:57:47 UTC mais aucun nouveau retour worker. Source fbfe422a, seul diff package.json (allowScripts ; non modifié ici). Trois fenêtres X11. RAM disponible 2714 Mio, swap utilisé 6902 Mio au dernier contrôle, température non accessible. Pas d'arrêt Codex, pas de modification de l'extension, pas de cinquième relance identique. Intervention requise : sauvegarder la conversation, ouvrir Chromium chrome://extensions, vérifier l'extension dépaquetée activée et examiner ses erreurs si présentes, recharger seulement cette extension, ouvrir un chat normal au premier plan et vérifier le composeur ; reconnecter le chat principal puis tester un seul auxiliaire avec retour finish. Ne lancer le second qu'après succès effectif. La cause reste indémontrée. Aucun contact externe.

## Reproduction

Depuis Figaro_collab : `python experiments/chatgpt_mix19_matin.py | cmp - experiments/chatgpt_mix19_matin.json` et `python experiments/chatgpt_mix19_sittler.py | cmp - experiments/chatgpt_mix19_sittler.json` ; résultats identiques. Les manifestes identifient les fichiers sources, aucune intégration au catalogue. Le prochain objectif précis est de lire le fac-similé p6 du Matin fourni par l'utilisateur, puis si nécessaire les dates voisines ; conserver la propriété NUM1900-MATIN Codex jusqu'à coordination. Pour Sittler, utiliser le contrôle positif avant de conclure à partir d'une absence OCR ; ne pas relancer l'ancienne exploration exhaustive sans nouvelle ancre. Projet global ouvert.


## Annexes reproductibles

### `reports/chatgpt-campagne-019.sha256`

```text
8f1ed6a9aee05368030dfd9af1a5cc15d9764fa5b9a9a25e9fffa8be56a28d4e  Le Matin _ derniers télégrammes de la nuit _ Gallica.mht
94ccc7cf9b562d1d93daaab1063bd32a1ecd2a0e9e94bc91d1d4aec4ff681d44  experiments/chatgpt_mix19_matin.py
d839aba1bea6c3339361514c26110f4a2b2dd32d345a0325e15d995e3b35ec9b  experiments/chatgpt_mix19_matin.json
439a4f9c4d712ec1b8edb67668031d4be5e6b83b5aa2b8e6eda0d4577febd2bd  experiments/chatgpt_mix19_sittler.py
4d1b6e9fb55521d9fdc0fe4bf9d8ab126682eab95ee45b5d1de092dfa5dbd2a5  experiments/chatgpt_mix19_sittler.json
498752132b100340ae899197a65e5b4074f5f45216c91249cd9425744854c2a1  experiments/mix19_sittler/manifest.json
93f3f9b5c2896e342d78516a0e68d43274dff38a6c540cd889a0bb015e1f2244  experiments/mix19_sittler/Bazeries1901-154.png
02fbe416427d22256f3601a9394f12646eba5e7beef5f05d55a390cf52a3986f  experiments/mix19_sittler/Bazeries1901-155.png
b543223e805f383d6129398bc5c239c4fa131507b42bbbb53c06eb1827383fc8  experiments/mix19_sittler/Bazeries1901-156.png
44d2ae20cbb055b8d62d63da5fc0f85c7479663179a857e2e6e088e2013f7a46  experiments/mix19_sittler/cipher-crop.png
21cab9f4bf9b935ff55d15144b973a785384bc94e9282d954a03cf9cbb554f5a  reports/chatgpt-campagne-019.md
```

### `experiments/chatgpt_mix19_matin.py`

```python
"""User supplied public-domain Gallica OCR (not an image). Frozen June key.
Tests on six pages separately. No reconstruction of missing numbers.
"""
from pathlib import Path
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
import re, json, hashlib, csv, collections
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
class Text(HTMLParser):
 def __init__(self):super().__init__();self.parts=[]
 def handle_data(self,d):
  if d.strip():self.parts.append(d.strip())
def extract(s):p=Text();p.feed(s);return '\n'.join(p.parts)
f=next(E.parent.glob('Le Matin*.mht')); msg=BytesParser(policy=policy.default).parsebytes(f.read_bytes()); h=next(x for x in msg.walk() if x.get_content_type()=='text/html').get_payload(decode=True).decode('utf8','replace')
parts=re.split(r'<hr\b[^>]*>',h,flags=re.I);assert len(parts)==8 and '1900/07/16 (Numéro 5986).' in parts[0] and 'bpt6k558232t' in parts[0]
pages=[extract(x) for x in parts[1:7]]
K={1:'C',2:'N',4:'I',5:'M',6:'U',7:'A',8:'O',9:'E',10:'R',13:'S',17:'T'}
rev={v:k for k,v in K.items()}; anchors=['ENCONTREI','ESTOU','IMMENSAMENTE','TRISTE','CARTA','MATIN']; codes={w:[rev[c] for c in w] for w in anchors}
strict=re.compile(r'(?<!\d)\d{1,2}(?:\s*[,.:;–-]\s*\d{1,2}){4,}(?!\d)')
loose=re.compile(r'(?<!\d)\d{1,2}(?:[\s,.:;–-]+\d{1,2}){4,}(?!\d)')
pt=re.compile(r'\b(?:amanh[ãa]|encontrei|saudade\w*|immensamente|obrigad[oa]|querid[oa]|coração|corac[aã]o|não|voce|você|estou|tenho|minha|meu|teu|carta)\b',re.I)
head=re.compile(r'petites annonces|correspondance personnelle|correspondanc\w*|portug\w*',re.I)
def runs(p,pat):
 out=[]
 for m in pat.finditer(p):
  g=list(map(int,re.findall(r'\d+',m[0])));d=''.join(K.get(n,'?') for n in g)
  out.append({'offset':m.start(),'literal':m[0],'decoded':d,'context':p[max(0,m.start()-80):m.end()+80]})
 return out
out=[]
for i,p in enumerate(pages,1):
 rr=runs(p,loose); exact=[]; near=[]
 for x in rr:
  g=list(map(int,re.findall(r'\d+',x['literal'])))
  for w,c in codes.items():
   for j in range(len(g)-len(c)+1):
    n=sum(a!=b for a,b in zip(g[j:j+len(c)],c))
    if n==0:exact.append({'word':w,'run':x,'index':j})
    elif n==1 and len(c)>=6:near.append({'word':w,'run':x,'index':j})
 out.append({'page':i,'chars':len(p),'sha256_text':hashlib.sha256(p.encode()).hexdigest(),'strict_runs':runs(p,strict),'loose_runs_count':len(rr),'loose_runs':rr,'exact':exact,'one_number_mismatch_min6':near,'portuguese_word_hits':[m[0] for m in pt.finditer(p)],'headings':[{'match':m[0],'context':p[max(0,m.start()-45):m.end()+90]} for m in head.finditer(p)]})
# Positive controls: known sequences from the actual June/July transcriptions.
assert any(a['decoded']=='IMMENSAMENTE' for a in runs('4,5,5,9,2,13,7,5,9,2,17,9',strict));assert any(a['decoded']=='MATIN' for a in runs('5 7 17 4 2',loose))
meta=[json.loads(l) for l in (R/'Audit/donnees/annonces.jsonl').open()]; o=[json.loads(l) for l in (P/'ocr.jsonl').open()];v={r['image']:r['niveau'] for r in csv.DictReader((P/'validation.tsv').open(),delimiter='\t')}
known={'19000625-2','19000715'}; candidates=[]
# Rank candidate OCR groups by frozen-key coverage, not by freely filled unknowns.
for row in o:
 name=Path(row['image']).stem
 if name in known:continue
 for x in runs(row['ocr'],re.compile(r'(?<!\d)\d{1,2}(?:\s*[,.:;]\s*\d{1,2}){5,}(?!\d)')):
  d=x['decoded'];
  if (len(d)-d.count('?'))*2>=len(d):candidates.append({'image':name,'catalogue':v.get(name,'absent'),'literal':x['literal'],'projection':d})
print(json.dumps({'source':{'file':f.name,'sha256':sha(f),'snapshot':str(msg['Snapshot-Content-Location']),'pages':6},'pages':out,'corpus':{'metadata':len(meta),'source_unsolved':sum(x['statut_source']=='non-resolus' for x in meta),'ocr':len(o),'validation':collections.Counter(v.values()),'identified_portuguese':[{'image':x['image'],'status':v.get(Path(x['image']).stem,'absent')} for x in meta if Path(x['image']).stem in known],'explicit_geographic_references_unsolved':[x['image'] for x in meta if x['statut_source']=='non-resolus' and re.search(r'portug|lusitan|brésil|brazil|lisbonne|lisboa',' '.join(str(x.get(k) or '') for k in ['texte_clair','commentaire','methode','systemes_source','identifiants_source']),re.I)],'ocr_word_hits':[x['image'] for x in o if pt.search(x['ocr'])],'candidate_runs_ge50percent':candidates},'limits':'OCR only; exact or one-number mismatch motifs cannot find unknown plaintext, different systems, unprinted or OCR-omitted notices. Coverage ranking overlaps previous screen, not proof of Portuguese. No change to key or catalogue.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix19_sittler.py`

```python
"""Historical positive control: Bazeries 1901 pp142-144, quoting 1893 p5.
The 1st/3rd digit page, 2nd/4th rank and offset +4 are historical,
not estimated from Figaro. Manuscript page labels differ by edition.
"""
from pathlib import Path
import sys,json,hashlib,csv,re,unicodedata
from itertools import permutations
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes';D=E/'mix19_sittler'
sys.path.insert(0,str(P));import essai_sittler as s
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for row in json.loads((D/'manifest.json').read_text()):assert sha(D/row['file'])==row['sha256']
# Facsimile, not PDF OCR: code 1086, not 1036.
G='2213 2379 2836 5034 6360 9051 1302 1086 7131 2394 7514 1933'.split()
def coords(g,order=(0,2,1,3),shift=0):
 return (int(g[order[0]]+g[order[1]])+shift)%100,int(g[order[2]]+g[order[3]])
manual=[('45',23,'Je désirer','1879-45.png'),('51',39,'Emprunter','1879-51.png'),('47',86,'Dix-sept','1879-47.png'),('77',4,'Million','1879-77.png'),('90',30,'Pouvez-vous','1879-90.png'),('19',1,'Vous','1879-19.png'),('34',32,'Charger, charge','1879-34.png'),('42',6,'De','1879-42-PA49.png'),('97',11,'Réaliser, réalisation','1879-97.png'),('53',34,'Et à','1879-53-RA1-PA26.png'),('95',54,'Quels ou quelles','1879-95.png'),('37',93,'Condition','1879-37.png')]
# Expected semantic units from the printed translation. Some require flexion or
# addition (De [les]); this is compatibility, not verbatim plaintext identity.
expected=['je désire','emprunter','17','millions','pouvez-vous','vous','charger','de [les]','réaliser','et à','quelles','conditions']
results={}
for year,ed in [(1879,s.EDITION_1879),(1889,s.EDITION_1889)]:
 b=s.indexer_edition(year,ed)
 # Calibration ONLY on known historical 5034->Million, at historical rank04.
 ps=[p for p,rows in b.items() if rows.get(4,'').strip(' .').lower()=='million'];assert len(ps)==1
 shift=(ps[0]-53)%100
 cells=[]
 for i,g in enumerate(G):
  p,l=coords(g,shift=shift); row={'code':g,'page':p,'rank':l,'ocr':b.get(p,{}).get(l),'expected_editorial':expected[i],'calibration':g=='5034'}
  if year==1879:
   mp,ml,label,fn=manual[i];assert (p,l)==(int(mp),ml);row.update(physical_entry=label,physical_file=fn,physical_sha256=sha(D/fn),semantic_compatibility=True)
  cells.append(row)
 # Two additional literal anchors: one calibrates the digit order only when
 # rank04 fixed and page unrestricted. Enumerate all orders from a single
 # crib; do not use Figaro. Heldout anchors: 2836 and 2379.
 hypotheses=[]
 for order in permutations(range(4)):
  pp,rank=coords('5034',order)
  for p,rows in b.items():
   if rows.get(rank,'').strip(' .').lower()!='million':continue
   d=(p-pp)%100; test=[]
   for g,word in [('2836','dix-sept'),('2379','emprunter')]:
    p2,r2=coords(g,order,d); t=b.get(p2,{}).get(r2); test.append({'code':g,'page':p2,'rank':r2,'ocr':t,'match':bool(t and word in t.lower())})
   hypotheses.append({'order':[i+1 for i in order],'shift':d,'test':test})
 results[year]={'calibration_page':ps[0],'manuscript_shift_relative_physical':(ps[0]-57)%100,'cipher_to_manuscript_shift':shift,'cells':cells,'ocr_coverage':sum(x['ocr'] is not None for x in cells),'single_crib_hypotheses':hypotheses,'both_heldout_matching':sum(all(t['match'] for t in h['test']) for h in hypotheses)}
# Transfer the actual historical key (1879 manuscript shift+24), never tuned
# on Figaro. Literal elision is necessary, not sufficient, for a word entry.
b=s.indexer_edition(1879,s.EDITION_1879)
rows=list(csv.DictReader((P/'preuves/groupes-quatre-chiffres.tsv').open(),delimiter='\t'));transfer=[]
for row in rows:
 im=row['image'];assert sha(R/'01_Cryptogrammes'/im[:4]/(im+'.jpg'))==row['sha256']
 groups=re.findall(r'(?<![\d?])\d{4}(?![\d?])',row['chiffre'])
 transfer.append({'image':im,'groups':[{'code':g,'page':coords(g,shift=24)[0],'rank':coords(g,shift=24)[1],'ocr':b.get(coords(g,shift=24)[0],{}).get(coords(g,shift=24)[1])} for g in groups]})
physical=[{'image':'18930514-R','code':'5594','entry':'Palpiter, palpitation','file':'1879-83.png'},{'image':'18930515-R1','code':'5704','entry':'Mardi','file':'1879-74.png'}]
for x in physical:
 x['page'],x['rank']=coords(x['code'],shift=24);x['sha256']=sha(D/x['file']);x['literal_elision_possible']=x['entry'][0].lower() in 'aàâäeéèêëiîïoôöuùûüyhœ'
# Independent witness candidates from NUM1900; inspected physically.
visual=[('1877/18771006-OPQ.jpg','19.24.7.4.2.7.8','French context + German Mit schmerzen; no Portuguese plaintext demonstrated'),('1877/18770412-OPQ.jpg','20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2','OCR 12.5.14.8 is actually 12.7.14.8; clear Pardon'),('1883/18830421-P37.jpg','53-4,5,6,2,3,10,15,6,9,4,109,14,138,9,4,2','109 and 138 are printed, French clear text'),('1883/18830426-P37.jpg','38,37,7,6,3,7,2,9,6,120,2,4,14,10,4,7,6,3,7,7,10,3,12,2,9,3,10,4,4,10','120 printed; OCR appended false final 2'),('1891/18911202-21.jpg','Mixed digits and letters d, j, p','OCR confused d with 4 and j with 1; literal single alphabet mapping incomplete')]
print(json.dumps({'source':{'book':'Bazeries, Les chiffres secrets dévoilés, 1901, pp142–144 (reproducing Introduction et usage 1893 p5)','pdf_sha256':sha(R/'Audit/sources/bibliographie/traites/Bazeries-1901.pdf'),'views':{f.name:sha(f) for f in D.glob('Bazeries1901-*.png')},'cipher_crop_sha256':sha(D/'cipher-crop.png'),'historical_order':[1,3,2,4],'physical_shift':4,'cipher':G,'literal_ocr_error':'1086 read 1036 by pdftotext'},'editions':results,'frozen_historical_transfer':{'ads':transfer,'literal_affix_controls':physical,'limit':'Only the published historical key, not all Sittler, not nonliteral stems or different correspondence keys; the 1889/1893 ads are not calibration.'},'num1900_visual_candidates':[{'image':f,'sha256':sha(R/'01_Cryptogrammes'/f),'literal':t,'observation':o} for f,t,o in visual]},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/mix19_sittler/manifest.json`

```json
[
  {
    "edition": 1879,
    "page_label": 37,
    "folio": "PA44",
    "file": "1879-37.png",
    "sha256": "4b95664c11ec1c7c927126d7dc6cbf4f39c87114ec70b4857ed9ad788d03f5b7"
  },
  {
    "edition": 1879,
    "page_label": 34,
    "folio": "PA99-IA8",
    "file": "1879-34.png",
    "sha256": "395667de6ddbbea8fb89ff5b29075cb94c302e2b6f82ecc14451bea1c2bedde1"
  },
  {
    "edition": 1879,
    "page_label": 45,
    "folio": "RA1-PA18",
    "file": "1879-45.png",
    "sha256": "e6d00cc57b38cea6d429ae88d9287a38f26bf9ba0475f49d2c067a8501f3474a"
  },
  {
    "edition": 1879,
    "page_label": 47,
    "folio": "RA1-PA20",
    "file": "1879-47.png",
    "sha256": "185b326c9c03611de89c277db16975c2052b325974f0f973c08d326b51acde58"
  },
  {
    "edition": 1879,
    "page_label": 51,
    "folio": "RA1-PA24",
    "file": "1879-51.png",
    "sha256": "8503c2986f71f4cfde737e6ed984257bd3c7c1a9619ccb323e9699718f0eb551"
  },
  {
    "edition": 1879,
    "page_label": 77,
    "folio": "RA2-PA42",
    "file": "1879-77.png",
    "sha256": "cad58463a4a7ed5c2a32b10c70582b58b6d99fa53677693aba9cc1f926717fa6"
  },
  {
    "edition": 1879,
    "page_label": 90,
    "folio": "RA3-PA47",
    "file": "1879-90.png",
    "sha256": "252a0031f67f50da93970d06c3f1dbba1084ed5a3761dd79380db25f636b198f"
  },
  {
    "edition": 1879,
    "page_label": 95,
    "folio": "RA4-PA44",
    "file": "1879-95.png",
    "sha256": "9b32f9d0045fed418276a2713b275db38daf7210881ba5224d75456aeece7cb0"
  },
  {
    "edition": 1879,
    "page_label": 97,
    "folio": "RA4-PA46",
    "file": "1879-97.png",
    "sha256": "6dba24d9026e7174603de1fc79d9fa117a355fd84ee6e9d4610088dd9c8c6ad4"
  },
  {
    "edition": 1879,
    "page_label": 19,
    "folio": "RA5-PT1",
    "file": "1879-19.png",
    "sha256": "c0cf5c1e53c094b5456844dfd61ddc8ca190a66e436cdd937f6482eb798e79fc"
  },
  {
    "edition": 1889,
    "page_label": 39,
    "folio": "PA81",
    "file": "1889-39.png",
    "sha256": "6c45910186ea5f078492ecce3dadaa8b177fa4eda69091cc09f849c5e69572f1"
  },
  {
    "edition": 1889,
    "page_label": 42,
    "folio": "PA84",
    "file": "1889-42.png",
    "sha256": "485e9260f32b01f07b08d1be130e089e10894124e0b6c97da0f18cf7ad1d9a4e"
  },
  {
    "edition": 1889,
    "page_label": 82,
    "folio": "RA3-PA64",
    "file": "1889-82.png",
    "sha256": "10bb5198bc0134eb850d96112414a5887db08ae0c1473ba0e1c2995587937ee7"
  },
  {
    "edition": 1889,
    "page_label": 2,
    "folio": "RA3-PA84",
    "file": "1889-02.png",
    "sha256": "1e6a35a1d33b4df418dcd98eb88913a0d4de5aa29733ba36df2d63265301e357"
  },
  {
    "edition": 1889,
    "page_label": 24,
    "folio": "RA3-PT7",
    "file": "1889-24.png",
    "sha256": "d40a12f5e30816c818f1ad0fc14e6ccbfdb70819999c575662801478a7169e42"
  },
  {
    "edition": 1879,
    "page_label": 57,
    "folio": "RA1-PA30",
    "file": "1879-57.png",
    "sha256": "8b91825d058cfe276ddd29d0aba807d40091a6aac4a0ecc87770b13698af2333"
  },
  {
    "edition": 1879,
    "page_label": 74,
    "folio": "RA1-PA47",
    "file": "1879-74.png",
    "sha256": "3fcc50c9916afebbd702b32b23d026bdd61d1aff18cfd3658b088406a7e3740a"
  },
  {
    "edition": 1879,
    "page_label": 83,
    "folio": "RA2-PA48",
    "file": "1879-83.png",
    "sha256": "9cfc869fab107764b417a5556829ba417a3b83f3053a13333b37d356a268c650"
  },
  {
    "edition": 1879,
    "page_label": 11,
    "folio": "RA5-PA42",
    "file": "1879-11.png",
    "sha256": "7cf684a297f0636283ef86db45a929328ae5c0dd1e22a418c0287b751d116ebd"
  },
  {
    "edition": 1879,
    "page_label": 42,
    "folio": "PA49",
    "file": "1879-42-PA49.png",
    "sha256": "eb3f7b6c25526907245c43f1cf7aa1c67fe69474ea6185114dabbee76e6d3bdc"
  },
  {
    "edition": 1879,
    "page_label": 53,
    "folio": "RA1-PA26",
    "file": "1879-53-RA1-PA26.png",
    "sha256": "0ae6c6fc472cd76ce4be4f208dc0d01488a4204795620cdebcbde5d1d50c0bc2"
  }
]
```
