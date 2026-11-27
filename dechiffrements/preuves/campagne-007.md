# Campagne 007 — nouveaux ancrages numériques et extension du recensement V

## Périmètre et état
Reprise du commit a827e35ac17bd8905669d5445059cdc57efa08e5. Codex a achevé LC15-SEG et commencé V-EXTERNAL avant l'épuisement de son quota signalé par l'utilisateur. Les deux nouveaux workers CoS (MIG et M1) ont échoué après prise en charge : aucun résultat n'a été reçu. Aucune modification du catalogue ni des tables.

## LC15
Le rapport Codex, la sortie et le script sont publiés dans debcc5092f38717b41efae69ce6ffe12fee15676. Reproduction avec cmp, relecture du fac-similé : 6mh2m9609m smg93p5sys6m5s7m g 9 836. Les expansions TR[I]STE et B[I]EN demandent une omission de I; REV reste conditionnel à la variante locale 5→V. Pas de nouvelle clé confirmée.

## VP6 — V, témoins indépendants
chatgpt_v_phrase_anchors.py vérifie les empreintes des 55 encarts, exclut le 4 octobre comme témoin V, cherche neuf fenêtres de 1–2 groupes entourées de mots clairs plausibles dans 2797 champs du recensement résolus par Müller. Deux fenêtres seulement retrouvent des expressions dans le corpus historique, aucune ne donne une équivalence discriminante. Certaines ancres claires et restitutions César sont des hypothèses : aucune confirmation ne repose sur elles. Les collocations unilatérales sont trop peu spécifiques. Aucun progrès littéral sur FRATA, DRIZO, FLEBO.

Codex a repéré dans le fascicule BnF du 25 septembre 1896, page 6, immédiatement avant Andrée, l'OCR « V: Bodi temps bien long triste à quand t.endr. V. ». Le script chatgpt_v_calendar_external.py retrouve indépendamment cette occurrence à partir de la règle des groupes B, sans exiger des groupes syllabiques : 123 fascicules de juillet à octobre, 19 occurrences compatibles (18 aux dates des encarts déjà connus, une à la date nouvelle). BODI vaut rang 53, soit le 27 septembre, +2 jours. La transcription OCR brute, identifiant du membre ZIP et SHA-256 sont conservés dans le JSON. Deux ZIP locaux contiennent les mêmes notices textuelles, pas les images. Les cinq accès Gallica testés ont tous échoué HTTP 403. [Fascicule, p.6](https://gallica.bnf.fr/ark:/12148/bpt6k2837802/f6.item). Il s'agit d'une extension candidate du recensement, non d'un 56e encart vérifié. Réservation V-EXTERNAL laissée à Codex, recherche complémentaire conservée sous préfixe chatgpt. Son fichier de sortie est vide; ne pas en conclure que son expérience entière a fini.

## BOOK6 — chaîne lexicale du livre présumé nº1
Les 49 fac-similés sont contrôlés par empreinte. Les extraits des 17 février, 19 février, 5 mars, 20 mars, 16 juin, 6 juillet et 9 juillet ont été revus visuellement. Les anciennes preuves signalent déjà la répétition de 28,11 et 388,8 sans leur attribuer de valeur exacte et proposent « du vôtre » pour 391,23. Les nouveaux candidats ci-dessous ne sont pas des déchiffrements.

| Couple | Candidat | Occurrences | Indice |
|---|---|---:|---|
| 28,11 | attendre | 4 | J' 28,11 v (17 février), j. v. 28,11 en 388,8 (6 juillet), J. v. 28,11 228,5 en 388,8 (9 juillet) |
| 291,17 | près/proche | 2 | M 74,21 est 291,17 du 391,23 (17 février), après 388,8 avant 21 (6 juillet) |
| 388,8 | voiture/ville/voyage | 3 | deux emplois après en; après 33,27 379,6 (20 mars) |
| 379,6 | un/une | 2 | il y en a 379,6 (5 mars); 33,27 379,6 388,8 (20 mars) |
| 377,17 | trouver | 1 | V m 377,17 au 316,32 (20 mars) |
| 316,32 | rendez-vous/rencontre, autres noms en re- possibles | 7 | au 316,32 (20 mars); à v 316,32 (19 février) |
| 388,4 | voir | 1 | si 287,9 p 388,4 (19 février) |

20 occurrences dans 12 encarts pour les sept nouveaux couples. Les formes lexicales exactes, notamment flexions, restent inconnues. Le fragment hypothétique du 20 mars est « Vous me trouv[erez] au rendez-vous avec une voiture »; il combine les candidats avec 33,27=avec déjà proposé. La lecture est cohérente, mais ses composants se soutiennent mutuellement et ne constituent pas cinq preuves indépendantes. Pour 291,17, l'autre contexte est plus elliptique. Pour 28,11, les alternatives assurer et avertir restent possibles, et le 16 juin n'a pas d'interprétation complète. Pour 316,32, plusieurs des sept emplois sont opaques. Le modèle lexical ne permet pas de trancher.

Le script chatgpt_book6_anchors.py interpole les rangs de 75 851 entrées du Littré sur sept ancres antérieures conjecturales. Les premiers candidats des nouveaux groupes, avec 391,23=votre (déjà proposé), sont monotones avec ces ancres, sans inversion. Les candidats sont sélectionnés sous hypothèse alphabétique, donc cette monotonie n'est pas une validation indépendante. Le résidu d'insertion attendu favorise même ville par rapport à voiture et assurer par rapport à attendre. Aucun modèle de page exact n'est démontré. 270,16 (9 occurrences) reste ambigu, entre peine et penser, etc. Les rangs de voir et voiture diffèrent de 11 entrées dans le Littré et ceux de votre et vouloir de 9, compatibles qualitativement avec des coordonnées proches mais pas avec une identification exacte. Un/une sont des rangs d'insertion, absents comme lemmes exacts de cette extraction.

chatgpt_book6_triangulation.py compare 22 alternatives sur 2797 annonces résolues : « en voiture » apparaît trois fois, « en ville » une fois, « en voie » une fois, « en voyage » zéro. Aucun des 22 mots n'apparaît après avec un/une; le corpus n'atteste aucun « il y en a un/une » exact. Ce test n'apporte donc pas de preuve indépendante. Les conjectures ne sont pas promues.

## Dictionnaires bilingues
Test d'une classe différente (dictionnaires français/anglais), dix pages imprimées relues. Identifiants Google Books et étiquettes de travail, années/titres à vérifier sur pages de titre; pas d'attribution bibliographique définitive.
- KlbIN-cQyeEC (étiquette Nugent-1814) p10 ANN–APA, p74 EQU–ESC, p388 VOL–WAK (anglais), p391 WHE–WHI (anglais).
- GxFbAAAAcAAJ (Harmoniere-1837) p10 ANT–APP, p74 EPU–ESC.
- ydfYEP4NtoQC (Poche-1887) p10 AGO–AIG, p74 CON–COP.
- giTvV3iXTgUC (Contanseau-1891) p10 AMBI–AMPL, p74 DESE–DESO.
Aucun des quatre exemplaires n'aligne simultanément les deux ancres proposées AIMER page 10 et CŒUR page 74. Six pages 388/391 non récupérées (StopIteration) ne sont pas évaluées. Le manifeste d'origine a un décalage de colonnes pour les lignes d'erreur : le champ page contient l'ID Google et le champ lecteur le numéro demandé, à interpréter explicitement. Les dix scans et empreintes sont conservés. L'API Google Books a ensuite répondu 429; tentative Archive.org n'a pas renvoyé le champ response attendu. Pas d'exclusion supplémentaire sur ces erreurs.

## MIG5-GAP
chatgpt_mig_gap.py vérifie les 147 empreintes et teste si neuf mesures de longueur/comptage, avec signe et décalage (jours/semaines), prédisent l'intervalle de publication précédent/suivant. 540 modèles par direction, entraînement MIG et test BMA. Préserver la ponctuation dans la longueur des runs. Précédent : meilleur modèle maximum de répétition 5 = intervalle en jours, 20/103 MIG, 0/22 BMA. Suivant : maximum de répétition 9 +2 = intervalle, 22/102 MIG, 3/22 BMA. La baseline modale MIG (3 jours) est 0/22 BMA pour les deux directions. En prenant la date du catalogue pour 18890210-MIG, scores MIG 19/103 et 21/102, scores BMA inchangés. Cette classe de modèles ne fournit aucune règle déterministe transférable. Un intervalle à un événement privé n'est pas testé.

## Bilan
295 confirmations conservées. Sept nouveaux couples numériques candidats, 20 occurrences / 12 encarts; un candidat de recensement V, pas de nouveau déchiffrement confirmé ni clé complète. LC15, résultat antérieur de Codex intégré, sans confirmation globale. M1/42bis/VTA/47 n'ont pas reçu de nouveau test substantiel dans cette passe; workers M1/MIG indisponibles. Les scripts sont des passes expérimentales, pas une résolution. 


## Annexe : experiments/chatgpt_v_phrase_anchors.py

```python
"""Search independent French phrase templates for lexical anchors in V.
No inferred reading of the 4 October witness is used. Templates match
resolved Müller texts; a phrase match is not a cryptographic proof.
"""
import csv,json,re,unicodedata,hashlib,collections,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
P=ROOT/"07_Decouvertes/preuves"
def toks(s):
    return re.findall(r"[a-z]+",unicodedata.normalize("NFKD",s.lower().replace("œ","oe")).encode("ascii","ignore").decode())
# Unambiguous printed full French words, and mechanically decoded Caesar forms.
clear=set("et de sur avec apres midi merci continue ange donc plaisir que pourrais un confiance plein tout seul bon meme aussi moi mais cruel ador avoir dans jaloux verite desires tu plutot crois avant une sec mieux maint cher prie exist rien gardant pour etern depeche fait nouveau".split())
caesar=dict(zip("yhliony muay zuvly zyl zlcmyol wbuox xicanm hycay lyjim".split(),"enroute sage fabre fer friseur chaud doigts neige repos".split()))
# Only exact decryption; corrected spellings handled in a separate conditional pass.
repairs={"mudy":"sage","utay":"ange","vihbyom":"bonheur"}
prefix=re.compile(r"^(?:(?:dri|lar|fra|gal|fle|ca[gpb]|des|dib|mi|er|es|nu|ru|ar|or|al|ap|ax|az|am|an|en|ce|co)[bcdfgjklmnprstvxz][aeiou]s?)$")
rows=list(csv.DictReader((P/"v-corps.tsv").open(),delimiter="\t"))
for r in rows:
    im=r["image"]
    assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
source=[r for r in map(json.loads,(ROOT/"Audit/donnees/annonces.jsonl").open()) if r.get("statut_source")=="resolus" and r.get("texte_clair") and not re.search(r"1896.*(?:-V|-A)\\.jpg",r["image"],re.I)]
corpus=[(r["image"],toks(r["texte_clair"])) for r in source]
# Only 1 wildcard slot bounded by attested words, or two code slots bounded
# by clear words. Avoid crossing punctuation for the code templates.
ng=collections.defaultdict(collections.Counter)
examples=collections.defaultdict(list)
for im,w in corpus:
    for i in range(len(w)):
        for n in range(1,5):
            if i+n>=len(w):break
            key=(w[i],w[i+n],n-1)
            ng[key][tuple(w[i+1:i+n])]+=1
            if len(examples[key])<20:examples[key].append((im," ".join(w[i:i+n+1])))
hits=[]
for r in rows:
    if r["image"]=="18961004-V":continue
    for segment in re.split(r"[.;,!?]",r["chiffre"]):
        w=toks(segment)
        for i in range(len(w)):
            for gap in (1,2):
                j=i+gap+1
                if j>=len(w):continue
                a,b=w[i],w[j]; c=w[i+1:j]
                if not all(prefix.fullmatch(x) and x not in clear for x in c):continue
                conditional=a in repairs or b in repairs
                a=caesar.get(a,repairs.get(a,a));b=caesar.get(b,repairs.get(b,b))
                if a not in clear|set(caesar.values())|set(repairs.values()) or b not in clear|set(caesar.values())|set(repairs.values()):continue
                opts=[]
                for length in range(gap,4):
                    k=(a,b,length); counter=ng[k]
                    if counter:
                        opts.append({"length":length,"total":sum(counter.values()),"candidates":counter.most_common(12),"examples":examples[k]})
                hits.append({"image":r["image"],"template":[a,*c,b],"conditional":conditional,"matches":opts})
# Additional independent one-sided collocates for explicit code spans.
# Count both exact following/preceding context types in historical corpus.
queries=[("drilo","sage"),("drilo","ange"),("drilo","un"),("frapa","confiance"),("frapa","mieux"),("flebo","avant"),("flebo","en"),("flego","une"),("larpo","mais")]
pairs={}
for target,anchor in queries:
    dirs=collections.Counter()
    for r in rows:
        if r["image"]=="18961004-V":continue
        w=[caesar.get(x,repairs.get(x,x)) for x in toks(r["chiffre"])]
        for a,b in zip(w,w[1:]):
            if (a,b)==(target,anchor):dirs["left"]+=1
            if (a,b)==(anchor,target):dirs["right"]+=1
    for side in dirs:
        cc=collections.Counter()
        for im,w in corpus:
            for a,b in zip(w,w[1:]):
                if side=="left" and b==anchor:cc[a]+=1
                if side=="right" and a==anchor:cc[b]+=1
        pairs[f"{target}:{side}:{anchor}"]={"v_occurrences":dirs[side],"historical_total":sum(cc.values()),"top":cc.most_common(20)}
out={"source_count":len(corpus),"templates":hits,"collocates":pairs}
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(out,f,indent=2,ensure_ascii=False)
print("resolved historical texts",len(corpus))
for h in hits:print(h["image"]," ".join(h["template"]),h["conditional"],[(o["length"],o["total"],o["candidates"][:5]) for o in h["matches"]])
for k,v in pairs.items():print(k,v)

```

## Annexe : experiments/chatgpt_v_calendar_external.py

```python
"""Calendar-only V candidate search, complementary to Codex's lexical search.
OCR hits are not facsimile transcriptions. Preserve raw snippets and provenance.
"""
import csv,hashlib,json,re,unicodedata,datetime
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
p=ROOT/"Audit/sources/bnf/Le-Figaro-OCR-1875-1900.zip"
rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/v-corps.tsv").open(),delimiter="\t"))
known={r["image"][:8]:[] for r in rows}
for r in rows:known[r["image"][:8]].append(r["image"])
cons="bcdfgjklmnprstvxz"
pattern=re.compile(r"\b(?:ba["+cons+r"]o|be["+cons+r"]a|bi["+cons+r"]u|bo["+cons+r"]i)\b",re.I)
origin=datetime.date(1896,8,5)
hits=[];n=0
with ZipFile(p) as z:
    for m in z.namelist():
        if not m.startswith("1896/") or not m.endswith("metadata.fulltext.json"):continue
        d=m.split("/")[1]
        if not "18960701"<=d<="18961031":continue
        n+=1
        doc=json.loads(z.read(m))
        ark=next((x for x in doc["source"] if "gallica.bnf.fr/ark:" in x),"")
        for i,s in enumerate(doc["contentAsText"],1):
            if not isinstance(s,str):continue
            for match in pattern.finditer(s):
                a,b=match.span()
                token=match[0].lower()
                rank=17*("ba","be","bi","bo").index(token[:2])+cons.index(token[2])
                date=origin+datetime.timedelta(days=rank)
                delta=(date-datetime.date.fromisoformat(d)).days
                if abs(delta)>5:continue
                snippet=s[max(0,a-100):b+160]
                # OCR colon or dot after V, with at most a few characters between
                lead=s[max(0,a-35):a]
                if not re.search(r"(?<!\w)V\s*[.:;—-]?(?:\s*\w{1,4}[.:;-]?){0,3}\s*$",lead,re.I):continue
                hits.append(dict(date=d,page=i,group=match[0],rank=rank,decoded_date=str(date),delta=delta,known=known.get(d,[]),source=ark.replace("http:","https:")+f"/f{i}.item",archive_member=m,member_sha256=hashlib.sha256(z.read(m)).hexdigest(),snippet=snippet))
out={"issues_searched":n,"hits":hits}
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(out,f,indent=2,ensure_ascii=False)
print("issues",n,"hits",len(hits))
for x in hits:print(x["date"],x["page"],x["group"],x["delta"],x["known"],repr(x["snippet"]))

```

## Annexe : experiments/chatgpt_book6_anchors.py

```python
"""New conditional lexical anchors for the numeric series No. 1.
All corpus fingerprints checked. Alphabetical rank interpolation is trained
only on previously documented conjectures, not on the new ones. It measures
compatibility with the lexicon model, not the identity of the actual book.
"""
import bisect,csv,collections,gzip,hashlib,html,json,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
P=ROOT/"07_Decouvertes/preuves"
def norm(s):return re.sub("[^a-z]","",unicodedata.normalize("NFKD",s.lower().replace("œ","oe")))
rows=list(csv.DictReader((P/"livre-1892-1893.tsv").open(),delimiter="\t"))
for r in rows:
    im=r["image"]
    assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
assert len(rows)==49
old={(10,51):"aimer",(33,27):"avec",(74,21):"coeur",(186,56):"heure",(271,12):"pensee",(343,1):"silence",(391,25):"vouloir"}
new={(28,11):["attendre","assurer","avertir"],(291,17):["pres","proche"],(388,8):["voiture","ville","voyage"],(379,6):["un","une","vingt"],(377,17):["trouver"],(316,32):["rendezvous","rencontre"],(388,4):["voir"],(391,23):["votre"],(270,16):["peine","pense","penser"]}
# First seven targets are new lexical conjectures; 391,23 is already proposed;
# 270,16 is deliberately retained as an ambiguity, not a decoded entry.
lemmas=set()
with gzip.open(ROOT/"Audit/sources/bibliographie/lexiques/Deep-Littre-v0.3.0.tei.xml.gz","rt") as f:
    for line in f:
        m=re.search(r'<form type="lemma"><orth(?: [^>]*)?>(.*?)</orth>',line)
        if m:
            w=norm(html.unescape(re.sub("<[^>]+>","",m[1])))
            if w:lemmas.add(w)
lex=sorted(lemmas)
def rank(w):return bisect.bisect_left(lex,w)
def x(c):return c[0]+c[1]/64
train=sorted((x(c),rank(w)) for c,w in old.items())
def interpolate(c):
    z=x(c)
    i=min(max(bisect.bisect_right([t[0] for t in train],z)-1,0),len(train)-2)
    a,b=train[i:i+2]
    return a[1]+(z-a[0])/(b[0]-a[0])*(b[1]-a[1])
def coord(c):return f"{c[0]},{c[1]}"
occ=collections.defaultdict(list)
for r in rows:
    for m in re.finditer(r"(?<!\d)(\d+),(\d+)(?!\d)",r["chiffre"]):
        c=tuple(map(int,m.groups()))
        if c in old or c in new:
            occ[c].append({"image":r["image"],"offset":m.start(),"text":r["chiffre"],"source":r["source"]})
result={"lexicon_size":len(lex),"train":{coord(c):w for c,w in old.items()},"candidates":{}}
for c,ws in new.items():
    expected=interpolate(c)
    a=[]
    for w in ws:
        a.append({"word":w,"rank":rank(w),"present":w in lemmas,"residual":round(rank(w)-expected,1)})
    result["candidates"][coord(c)]={"expected_rank":round(expected,1),"alternatives":a,"occurrences":occ[c]}
    print(coord(c),len(occ[c]),a)
# Strict monotonicity of the first/second coordinates is not assumed to be
# established. Report all contradictions, not just successes.
primary={c:ws[0] for c,ws in new.items() if c!=(270,16)}
primary.update(old)
ordered=sorted(primary.items())
inversions=[(coord(a),wa,coord(b),wb) for (a,wa),(b,wb) in __import__("itertools").combinations(ordered,2) if wa>wb]
result["conditional_inversions"]=inversions
result["new_candidates_occurrences"]=sum(len(occ[c]) for c in new if c not in [(391,23),(270,16)])
result["new_candidates_ads"]=len({r["image"] for c in new if c not in [(391,23),(270,16)] for r in occ[c]})
result["spacing"]=[{"a":a,"b":b,"rank_difference":rank(b)-rank(a),"entries":lex[rank(a):rank(b)+1]} for a,b in [("voir","voiture"),("votre","vouloir")]]
print("inversions",inversions,"new occurrences",result["new_candidates_occurrences"],"new ads",result["new_candidates_ads"])
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(result,f,indent=2,ensure_ascii=False)

```

## Annexe : experiments/chatgpt_book6_triangulation.py

```python
"""Lexical triangulation for the No. 1 chain, using independent printed
contexts and the historical French corpus as a plausibility check.
The 'avec' reading and 'un/une' reading are conditional assumptions.
"""
import csv,collections,re,json,unicodedata,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
def words(s):
    return re.findall("[a-z]+",unicodedata.normalize("NFKD",s.lower().replace("œ","oe")).encode("ascii","ignore").decode())
rows=list(csv.DictReader((ROOT/"07_Decouvertes/preuves/livre-1892-1893.tsv").open(),delimiter="\t"))
for r in rows:
    im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
records=[r for r in map(json.loads,(ROOT/"Audit/donnees/annonces.jsonl").open()) if r.get("statut_source")=="resolus" and r.get("texte_clair")]
contexts=collections.defaultdict(list)
en=collections.Counter();avec=collections.Counter();un=collections.Counter()
for r in records:
    w=words(r["texte_clair"])
    for i,x in enumerate(w):
        if i and w[i-1]=="en":
            en[x]+=1
            if len(contexts["en:"+x])<5:contexts["en:"+x].append((r["image"]," ".join(w[max(0,i-4):i+5])))
        if i>=2 and w[i-2]=="avec" and w[i-1] in ("un","une"):
            avec[x]+=1
            if len(contexts["avec:"+x])<5:contexts["avec:"+x].append((r["image"]," ".join(w[max(0,i-4):i+5])))
        if i>=4 and w[i-4:i]==["il","y","en","a"] and x in ("un","une"):
            un[x]+=1;contexts["il y en a "+x].append((r["image"]," ".join(w[max(0,i-4):i+5])))
# Assume monotonic dictionary and a location/transport common noun. Include
# alternatives deliberately, including words outside the estimated page band.
alternatives=["voiture","ville","voyage","velo","wagon","train","vapeur","vogue","vie","vue","voie","vol","vacances","valse","vigilance","visite","virage","velocipede","uniforme","veste","vaisseau","vis","verite"]
observations=[{"word":w,"en":en[w],"avec_un_une":avec[w],"en_examples":contexts["en:"+w],"avec_examples":contexts["avec:"+w]} for w in alternatives]
actual={r["image"]:r["chiffre"] for r in rows}
assert "V m 377,17 au 316,32 33,27 379,6 388,8" in actual["18930320"]
assert "il y en a 379,6" in actual["18930305"]
assert "j. v. 28,11 en 388,8 291,17" in actual["18930706"]
assert "J. v. 28,11 228,5 en 388,8" in actual["18930709"]
assert "J' 28,11 v" in actual["18930217"]
out={"corpus":len(records),"alternatives":observations,"il_y_en_a_un_une":dict(un),"candidate_clause":"Vous me trouv[erez] au rendez-vous avec une voiture.","source_clause":actual["18930320"],"conditional":["33,27 = avec","379,6 = une","316,32 = rendez-vous","377,17 = trouver","388,8 = voiture"],"printed_contexts":{k:actual[k] for k in ["18930320","18930305","18930706","18930709","18930217"]}}
print("Resolved corpus",len(records),"il y en a un/une",dict(un))
for a in observations:print(a["word"],a["en"],a["avec_un_une"])
print("v... intersections",[(w,en[w],avec[w]) for w in sorted(en.keys()&avec.keys()) if w.startswith("v")])
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(out,f,indent=2,ensure_ascii=False)

```

## Annexe : experiments/chatgpt_mig_gap.py

```python
"""Test whether repeated MIG/BMA digits encode the gap to a publication.
Uses whole runs and separate printed components; train MIG, test BMA.
Dates are identifiers (catalogue discrepancy 18890210 handled separately).
Not a test of time until a private, unobserved event.
"""
import csv,datetime,re,collections,statistics,hashlib,json,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro"
p=ROOT/"07_Decouvertes/preuves/mig-bma-numeros.tsv"
rows=list(csv.DictReader(p.open(),delimiter="\t"))
for r in rows:
    im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
def dataset(catalogue=False):
    fams=collections.defaultdict(list)
    for r in rows:
        im=r["image"];date=datetime.date.fromisoformat(im[:8])
        if catalogue and im=="18890210-MIG":date=datetime.date(1889,2,20)
        fams[im.rsplit("-",1)[1]].append((date,im,r["groupes"]))
    out={}
    for fam,rs in fams.items():
        rs.sort()
        records=[]
        for i,(date,im,s) in enumerate(rs):
            digits="".join(re.findall(r"\d",s))
            if not digits or set(digits)-set("1359"):continue
            # Exclude internal 3 to keep the tested model comparable.
            if digits.startswith("3"):digits=digits[1:]
            if not digits or "3" in digits:continue
            parts=[g for g in re.findall(r"[159]+",s) if g]
            runs=[(k,len(list(g))) for part in parts for k,g in itertools.groupby(part)]
            counts=collections.Counter(digits)
            rec={"image":im,"previous":(date-rs[i-1][0]).days if i else None,"next":(rs[i+1][0]-date).days if i+1<len(rs) else None,"len":len(digits),"n1":counts["1"],"n5":counts["5"],"n9":counts["9"],"first":runs[0][1] if runs else 0,"last":runs[-1][1] if runs else 0}
            for c in "159":rec["max"+c]=max((n for k,n in runs if k==c),default=0)
            records.append(rec)
        out[fam]=records
    return out
def fit(data):
    out={}
    fields=("len","n1","n5","n9","first","last","max1","max5","max9")
    for direction in ("previous","next"):
        tr=[r for r in data["MIG"] if r[direction] is not None];te=[r for r in data["BMA"] if r[direction] is not None]
        # Fixed hypotheses: count plus offset = gap in days or weeks;
        # train exact-match count, evaluate unchanged on BMA.
        models=[]
        for f,unit,sign,off in itertools.product(fields,(1,7),(1,-1),range(-7,8)):
            def predict(r):return unit*(sign*r[f]+off)
            a=sum(predict(r)==r[direction] for r in tr);b=sum(predict(r)==r[direction] for r in te)
            models.append((a,f,unit,sign,off,b))
        models.sort(key=lambda t:(-t[0],t[1:5]))
        best=models[0];mode=collections.Counter(r[direction] for r in tr).most_common(1)[0][0]
        out[direction]={"train_n":len(tr),"test_n":len(te),"best":best,"mode":mode,"mode_test":sum(r[direction]==mode for r in te),"tied_train_max":sum(m[0]==best[0] for m in models),"best_tied_test_range":[min(m[-1] for m in models if m[0]==best[0]),max(m[-1] for m in models if m[0]==best[0])],"top":models[:10]}
    return out
result={str(c):fit(dataset(c)) for c in (False,True)}
print(json.dumps(result,indent=2))
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(result,f,indent=2)

```

## Annexe : experiments/book6_bilingual/manifest.tsv

```text
edition	page	lecteur	source_image	fichier	sha256
Nugent-1814	10	https://books.google.fr/books?id=KlbIN-cQyeEC&pg=PA10	https://books.google.fr/books/content?id=KlbIN-cQyeEC&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U2L3WYvytch7QbWG5PAMHqVH9aMiQ	Nugent-1814-10.png	7de3e18e8a4637d079e6ecf42d1697a60f085830393e8049a563672b62a8c271
Nugent-1814	74	https://books.google.fr/books?id=KlbIN-cQyeEC&pg=PA74	https://books.google.fr/books/content?id=KlbIN-cQyeEC&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U3s4bxA7RFVc6F4QfGgpBrEFFi-ig	Nugent-1814-74.png	56efa74f85d8ee6be0c5266db3ff0e85ae00ea8abb1375002d180e803a2b788b
Nugent-1814	388	https://books.google.fr/books?id=KlbIN-cQyeEC&pg=PA388	https://books.google.fr/books/content?id=KlbIN-cQyeEC&hl=fr&pg=PA388&img=1&zoom=3&sig=ACfU3U2eLOGV7iiZJwSxa-EVnDGa1Rvn2g	Nugent-1814-388.png	9f917c959f14e7124e364f4a9e86e258315c51c6eca462ee609886fc1ca5a9a8
Nugent-1814	391	https://books.google.fr/books?id=KlbIN-cQyeEC&pg=PA391	https://books.google.fr/books/content?id=KlbIN-cQyeEC&hl=fr&pg=PA391&img=1&zoom=3&sig=ACfU3U2NxgHGcqRn-n5YoKX_aXi_-XaYbw	Nugent-1814-391.png	7c2c60e86d082736e72c0dea7ffceca1bde1257ed43965197462e3b9df53b565
Harmoniere-1837	10	https://books.google.fr/books?id=GxFbAAAAcAAJ&pg=PA10	https://books.google.fr/books/content?id=GxFbAAAAcAAJ&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U04xE-L7y3yAh6sY8G9jULHnmwfXQ	Harmoniere-1837-10.png	4f690d79acb22e790b8212fde752d1da59906272ddcb1bb6cd5f24c443a471ce
Harmoniere-1837	74	https://books.google.fr/books?id=GxFbAAAAcAAJ&pg=PA74	https://books.google.fr/books/content?id=GxFbAAAAcAAJ&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U2JKIP72Ud90VugMlwO8jYpVVsuag	Harmoniere-1837-74.png	5cac34ff6665c8ed44a93e3fc948186cd3d3ac5ec6df4d0d2974724a836ddc12
Harmoniere-1837	GxFbAAAAcAAJ	388	StopIteration()		
Harmoniere-1837	GxFbAAAAcAAJ	391	StopIteration()		
Poche-1887	10	https://books.google.fr/books?id=ydfYEP4NtoQC&pg=PA10	https://books.google.fr/books/content?id=ydfYEP4NtoQC&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U09jmUmpoTcSzHO1oeD8by9O7sWOw	Poche-1887-10.png	9621f2fd297653e02605fa6d7d53142535f639767a4dc6c13868a3f2c9812309
Poche-1887	74	https://books.google.fr/books?id=ydfYEP4NtoQC&pg=PA74	https://books.google.fr/books/content?id=ydfYEP4NtoQC&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U1nUIG-Gqs4KtSLCa_24Tby9BQMIw	Poche-1887-74.png	dc4b1cbb3dccda8ee0e260cd7b8349a75d228fe42cbe12b2daa2d0386e031cbc
Poche-1887	ydfYEP4NtoQC	388	StopIteration()		
Poche-1887	ydfYEP4NtoQC	391	StopIteration()		
Contanseau-1891	10	https://books.google.fr/books?id=giTvV3iXTgUC&pg=PA10	https://books.google.fr/books/content?id=giTvV3iXTgUC&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U0N3bx_verWQS_akodbwJ_1GUb_sw	Contanseau-1891-10.png	9d68624538b3cc81006fb36dcbee26c883ef9ed46c18fb7fe2797ae9398f1608
Contanseau-1891	74	https://books.google.fr/books?id=giTvV3iXTgUC&pg=PA74	https://books.google.fr/books/content?id=giTvV3iXTgUC&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U0h9dEkdFEzrg_ipFbvLoXvG611Og	Contanseau-1891-74.png	b1a34f41f8bf3464b7cb2059ccdfdab05f3150df7abca3fff8b35f594fdf9b56
Contanseau-1891	giTvV3iXTgUC	388	StopIteration()		
Contanseau-1891	giTvV3iXTgUC	391	StopIteration()
```
