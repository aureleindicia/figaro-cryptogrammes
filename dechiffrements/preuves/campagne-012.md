# Campagne 012 — contraintes historiques et validation collective

Base distante avant publication : 0f79c33a869f30db42dfff891577dd7f51b9a743 (011).
Campagne expérimentale clôturable, projet global non résolu. Aucun changement de catalogue.

## Corpus et méthode
49 annonces nº1, 574 occurrences, 431 coordonnées distinctes ; 32 annonces 77/90/5225/444, 316 occurrences, 228 distinctes. Correction de transcription analytique 64835 non 64325 (erratum imprimé 19 juillet 1886 appliqué au 17, erratum exclu du flux). 55 V + A16 apparenté, 69 B4/M9, 147 MIG/BMA. Les parsers hérités vérifient les SHA256 des fac-similés ; le manifeste 012 fixe scripts, résultats et dépendances. Aucun travail antérieur écrasé.

## Numérique
- generator : 15360+13440 configurations nº1, 16576+13440 seconde famille, soit 58816. Rang Brachet en base 9, domaine décimal, lignes de 1–8 unités, 1–4 colonnes, capacité fixe jusqu'à 300, ou capacité minimale observée + plancher 1–80 et marge 0–20. Aucun ajustement conjoint aux ancres de sélection. Réfutation conditionnelle aux cribs, pas du mécanisme général. Les 23 entrées et la borne 51851 proviennent de 011 ; la contradiction 40/26 est celle du modèle de rangs Littré filtrés de 010, non de toute pagination.
- prefaces : 44/44 scans SHA vérifiés ; manifeste book12_prefaces/manifest.json. Brachet PR10–14 (usage et fragments), PR16–17 (transposition globale, intercalation ou addition de mots parasites, carré de chiffres). Brunswik PR4–5 (groupes grammaticaux, locutions), PR11–15 (transposition globale et arithmétique), PR18–19 (changements datés et flexions). PR désigne l'index Google, non une pagination arabe. PR13 Brachet = XIII imprimé, PR10 sans numéro visible. Sources volumes b6NAAAAAcAAJ et TzpWAAAAcAAJ.
- stream : groupes ramenés à cinq chiffres, annonces d'au moins quatre groupes, coupures 1..4 chiffres dans la transposition globale à deux bandes, décalage mod 100000 libre par annonce ; 11/46 et 7/27 compatibles, 55 échecs. Intercalation période 2 ou 3, une phase authentique, autres ignorées : 46/46 et 19/27, huit échecs. Ne réfute pas toute transposition ou toute insertion ; la mise à plat des virgules du nº1 est une hypothèse.
- shared_final : 23+23 et 13+14 annonces, périodes 2..8, phase et décalage communs, ou masques par résidu. 70 enregistrements par famille (35 phases cover et 35 périodiques redondants : 7 modèles périodiques distincts). Aucun calibré ; pas de validation positive possible. Le script shared initial avait une énumération incomplète selon la revue de session ; conserver les deux, seule version finale fait foi. Les résultats persistés de la version finale donnent les effectifs exacts.
- dates : 5 fonctions de date x 6 coefficients, 30 par famille ; aucun modèle calibré. Masque libre par position absolue, commun et redémarré à chaque annonce : 6 positions impossibles nº1 et 14 seconde famille.
- physical : départ variable feature*stride+i, 5 caractéristiques x 5 espacements. 24/25 apprentissage nº1, 0/25 seconde famille. Jour*3 : 82 positions partagées, zéro conflit, 15 occurrences inédites non testées. Ce sont des ensembles de possibilités, non des prédictions de mots.
- physical_validate : impose des valeurs parasites admissibles Brachet (addition/soustraction mod 100000), 10 configurations par famille. Deux survivants nº1 (soustraction, jour*5 ou *10), aucune valeur de clé unique en apprentissage ; zéro seconde famille. Jour*3 libre : 79/100 permutations des jours à l'intérieur des partitions sans conflit conjoint (graine 12012) ; résultat non discriminant. Deuxième famille 0/100, modèle réel également incompatible.
- textkey : dernière contrainte, suites authentiques des exemples PR10 et PR13 (9 et 12 codes, relus visuellement), répétition cyclique avec toutes origines, facteurs 5/10 ; 42 modèles par famille, aucun calibré. Suites consécutives du répertoire Brachet (ordre numérique des codes admissibles, toutes origines sans bouclage), deux facteurs, aucune origine calibrée. La continuité d'un autre livre de prose, un texte-clé non identifié, les sous-entrées et locutions d'autres éditions demeurent ouvertes. Les tests ne sont pas un déchiffrement de Brunswik.

## V, B4/M9, MIG/BMA
- struct12 : 24 couples adjacents DRI/MI finissent tous par O (11 août, 13 ensuite) ; concordance triviale. Transfert B4 vers M9 de liens code-code N6→N8 5/6 et C8→C9 1/2, contre-exemples. Vocabulaire de blocs MIG avant 1889 : 101/102 blocs BMA segmentables, 28 partitions uniques, 89 déjà connus. 55111111 : 90 partitions ; 711551111555111 impossible.
- struct12_final : recherche de cadres immédiats identiques hors 4 octobre, zéro ancrage clair indépendant pour FRATA/ET, DRIZO/ÊTRE, FLEBO/RET[OUR], FRAPA/DE ; FRAPA DE attesté 14 octobre. ATT/MIVO cinq témoins anciens conservés, aucune traduction nouvelle. Les marges de voyelles donnent un modèle nul à probabilité 1 pour la concordance. Sur M1, prédiction du successeur conditionnée au dernier tiers (B4→M9, y compris successeurs clairs) : pas d'explication générale des exceptions ; M2→N8 terminal 4/12 apprentissage et 1/1 test, insuffisant. D8/D6/G6/MOC restent ouverts, aucune contrainte nouvelle justifiant une autre énumération. Sur MIG, alphabet de six chiffres, vocabulaire répété 21 unités ou complet 63 unités : même couverture 101/102. Minimisation du nombre d'unités pour 55111111 : 4 partitions optimales (3 avec vocabulaire répété), alphabet seul 8 unités. 7 absent de l'apprentissage ; pas de sens attribué. Aucun modèle génératif discriminant supplémentaire identifié ; clôture de la passe sans réintroduire les règles réfutées.
- Contrôles visuels 012 : BMA 9 janvier 1890 (7 initial), BMA 5 mars 1890 (six 1), V 14 octobre 1896 (FRAPA DE, DRIXO MIJO, DRIZO MILO), M9 6 juillet 1889 (N6 M2 N8), 5225 3 juillet 1879 (64814,69536,60911), nº1 27 novembre 1892 (flux numérique). Empreintes au manifeste ; scans originaux préservés. Pas de nouvelle vérification visuelle exhaustive des 55 échecs de transposition, ni des huit échecs de couverture. Les conclusions sont conditionnelles aux transcriptions et parsers.
- 42bis/VTA/LC15/47 : non rouverts.

## Bilan et limites
Zéro clé complète ou partielle démontrée, zéro nouvelle correspondance lexicale confirmée, zéro occurrence nouvellement déchiffrée, zéro fragment nouveau confirmé, zéro annonce nouvellement résolue partiellement ou entièrement. Sept candidats 007 : 20 occurrences /12 annonces, trois 009 : 8 occurrences ; trois V du 4 octobre : 37 occurrences /30 annonces, tous anciens et conditionnels, non additionnés à 295. VOITURE, SAMEDI, SUPPLIER, VENIR et autres cribs restent conjecturaux. L'erratum 64835 est un fait de transcription, non une traduction.
Vérificateurs officiels exécutés dans ../Figaro avant les dernières expériences sans modification de corpus : verifier.py | cmp - preuves/lectures.jsonl : verifier_OK ; catalogue.py | cmp - CATALOGUE.md : catalogue_OK ; ## Lectures confirmées (295). Sorties identiques, aucun changement des entrées depuis.
Reproduction : depuis Figaro_collab, python experiments/<script>.py ; les sorties JSON sont créées en mode exclusif, employer une copie de travail pour reproduire. Dépendances locales héritées 011 et corpus voisins nécessaires. Manifeste experiments/chatgpt_campagne12_manifest.tsv. Les résultats JSON originaux et 44 scans restent dans le laboratoire ; publication textuelle ciblée avec scripts et empreintes.
Prochaine priorité : identifier un répertoire réel dont la structure physique satisfait les contraintes de capacité, obtenir un témoin clair indépendant, ou établir un texte-clé historiquement relié aux correspondants. Pas de nouvelle clé par simple compatibilité.
Coordination : BOOK12 et STRUCT12 à clore après publication ; V-EXTERNAL reste Codex, LC15-SEG done. Aucun worker relancé ni résultat de worker revendiqué.

## Annexe : chatgpt_campagne12_manifest.tsv

```text
a5b88e74ed7b8d3e8cb6892137336bbb5ab7632ae0f4b814c7eefd2905e91cdd	experiments/chatgpt_book12_dates.py
fb90e8c68d03d0b1e100781781754691f284e171dcd0f8197c1ef962a9d75ee0	experiments/chatgpt_book12_generator.py
03232b3d447f63fbf755327eb40fe4de6dc23e58ad55bc0d8a2f13eb7f7d9f2b	experiments/chatgpt_book12_physical.py
26bdff6a9c0f0eb488239279d7d115fcfb54af4929efd2150d76f0e2e362a26b	experiments/chatgpt_book12_physical_validate.py
df8ee51ab003a2b99ac90c592a555a097ab496a899a7e99eac28a1f3a3af6727	experiments/chatgpt_book12_prefaces.py
a8b27204436df8c27916e80fd65f8ad5427789968c441bb550b010ab636000b9	experiments/chatgpt_book12_shared.py
d28b5457a0e057f9f87a1d7cdb56cfb579f20e7cfc097e6943cb431ab52bf088	experiments/chatgpt_book12_shared_final.py
ae42b32abea4b2009ef5130a6a4c3ff52c0fb148156967f6a10560c47a7bf41e	experiments/chatgpt_book12_stream.py
d44afa622b8660efe72fac7224f0a654bb16cc09c734aa4cee26b37ea425654c	experiments/chatgpt_book12_textkey.py
412ecd9bf3a02c91efb782ad6125472bbb24c28d060f6202954a90def3858fc7	experiments/chatgpt_struct12.py
e0b16dde1df4ad07a4dcd91342ca22c34ad04017c1156097356c96ebb663d3ef	experiments/chatgpt_struct12_final.py
29b0b77cf1c1dca1e53f36bea887ed71b4cc2b60435d09da4d3014d939bbaed6	experiments/chatgpt_book12_dates.json
be9d68abd0445e2f3e1963394541687939b654097e73e7d3e1f1bdee225e9399	experiments/chatgpt_book12_generator.json
2b7feca505b0ac294ae841b14cd756ee714707108c2e975f8ff5451db63fd58a	experiments/chatgpt_book12_physical.json
fff57c7fcd18354ae7c197b8700d192fb6edd965597540dee69a80f41454431b	experiments/chatgpt_book12_physical_validate.json
33b11fe6218e3e0c94dec1734a5291fc75d2ebdc0986e3e4f1eee70b0b4c6b1f	experiments/chatgpt_book12_shared.json
33b11fe6218e3e0c94dec1734a5291fc75d2ebdc0986e3e4f1eee70b0b4c6b1f	experiments/chatgpt_book12_shared_final.json
db60db51af6e2a0edae7a4d0569bb951df328691b0101272934bbbdc362c569d	experiments/chatgpt_book12_stream.json
b79b277d715183677de0b40e411cead2760e30b07f7596394b695ceec9bad697	experiments/chatgpt_book12_textkey.json
123d2ba8ec53bcc402b083f3580c84371ddd7e20399ba07b6792ad2b5ccf954e	experiments/chatgpt_struct12.json
7b740fda2476412907bc98578f9737beedad1e7465dea4b9e30541c09ffd461c	experiments/chatgpt_struct12_final.json
b1443991aa70e66e739c5519d80b17bd22c69bda8ffb4fdd45af87d0ae41a0cc	experiments/book12_prefaces/manifest.json
2e837eb18a030598a3e6fecfb954c7a7a7dc8a46ccfbc27788be397a0164d52b	experiments/chatgpt_book11_historical.py
a6b7cda27d43a3914662941983413345f00a5cf222f0bc7107a640a730a8515f	experiments/chatgpt_vp11_spans.py
9174590f03b3ded3a7c515a5249b86eeb63906ebc1d621d7a9a33b275a1fc795	experiments/chatgpt_m1_mig11_units.py
288c1006a65cbe03fe0363e8d7c3673927a26a6d19fbe4afb0c28b3e3d3b2e05	experiments/codex_m1_transcriptions.tsv
67fd56d39708e7ec287d936419e74e0c5a39af50a1d7a501505e82aafc336fdd	experiments/chatgpt_vp7_external_review.json
5e07850636468da26379bc3e56e657846e724f27bd3ac100bfe1e0ae77541cbd	../Figaro/07_Decouvertes/preuves/livre-1892-1893.tsv
910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68	../Figaro/07_Decouvertes/preuves/77-90-transcriptions.tsv
07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a	../Figaro/07_Decouvertes/preuves/5225-444-transcriptions.tsv
3466f9ad3e50ccf51780aee34e8e576bd776e72cb0e384be519b7c14e64d83b8	../Figaro/07_Decouvertes/preuves/v-corps.tsv
4edb6c661520568cdfa800e0e7898d6786ee1eb5326ea3870e7651929c0c891c	../Figaro/07_Decouvertes/preuves/mig-bma-numeros.tsv
ae36383fa8fd648b405b53ffa70ba46de5fcad9a2b3bf7ed64c534e226a82188	../Figaro/01_Cryptogrammes/1890/18900109-BMA.jpg
7bad3e9ee8d37869cd45d320ae365c074f4bb12e1c112e9c39f75499eaccaf0b	../Figaro/01_Cryptogrammes/1890/18900305-BMA.jpg
8adb7724b586cfebca81f151c9e5cec7f3d99f8251d42c85af2a5f1e1c032f89	../Figaro/01_Cryptogrammes/1896/18961014-V.jpg
354e1ca166ebf1fb2408890e7a524cf81cae216aa72fd5cdc4ecc9f1d827abfe	../Figaro/01_Cryptogrammes/1889/18890706-M9.jpg
e409b677462509bde7ca3afe284ff1862b507904f825a997ae2aac57d3b58773	../Figaro/01_Cryptogrammes/1879/18790703-5225.jpg
da681a1bdc862d9837d6448dd5569197ed5da2f693c1e4ca1814201ba3996684	../Figaro/01_Cryptogrammes/1892/18921127.jpg
```

## Annexe : chatgpt_book12_dates.py

```python
"""Brunswik XVIII: dated changes of key. Test common date-derived offsets,
and Brachet XVII: successive cover-word additions with a common prefix.
No lexical anchors for the range constraints."""
from pathlib import Path
import json,datetime,hashlib
E=Path(__file__).resolve().parent
src=E/'chatgpt_book12_shared_final.py'
exec(compile(src.read_text().split('out={}')[0],str(src),'exec'),globals())
out={}
for fam in ('no1','1879-1886'):
 rows,_,_=load(fam)
 ads=sorted((r['image'],parse(r,fam)) for r in rows if parse(r,fam))
 cut=len(ads)//2;tr,te=ads[:cut],ads[cut:]
 results=[]
 for name in ('day','monthday','ordinal','dayyear','year'):
  def feature(im):
   d=datetime.datetime.strptime(im[:8],'%Y%m%d').date()
   return dict(day=d.day,monthday=d.month*100+d.day,ordinal=d.toordinal(),dayyear=d.timetuple().tm_yday,year=d.year)[name]
  for scale in (-100,-10,-1,1,10,100):
   def adjust(a):
    im,cs=a;return [(c+scale*feature(im))%N for c in cs]
   m=offsets([c for a in tr for c in adjust(a)])
   results.append(dict(feature=name,scale=scale,train=m.bit_count(),test=[(a[0],bool(m&offsets(adjust(a)))) for a in te]))
 # Unknown arbitrary shared mask at each absolute token index, no period.
 # This permits a fresh common cover-book word at every index.
 phases=[]
 for i in range(max(len(cs) for _,cs in ads)):
  a=[cs[i] for _,cs in tr if len(cs)>i];b=[cs[i] for _,cs in te if len(cs)>i]
  m=offsets(a)
  phases.append(dict(position=i,train_n=len(a),test_n=len(b),train=m.bit_count(),joint=(m&offsets(b)).bit_count()))
 out[fam]=dict(train=[a[0] for a in tr],test=[a[0] for a in te],date_models=results,nonperiodic=phases)
 print(fam,'date models',len(results),'survivors',sum(bool(r['train']) for r in results),'nonperiodic impossible indices',[r['position'] for r in phases if not r['train']],flush=True)
with (E/'chatgpt_book12_dates.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_book12_generator.py

```python
"""Fixed generative indexing: no page-specific fitted parameters.
Historical Brachet ordinal and printed decimal; train on old anchors only.
Multi-entry line model: index = A*p + B*q + C + slot, 0<=slot<B.
A,B integers, B<=8, A>=B*max observed q. Also test periodic column
interleaving by replacing q with row and column in fixed-size pages.
All lexical anchors remain conjectural.
"""
import json, hashlib, collections
from pathlib import Path
E=Path(__file__).resolve().parent
src=E/'chatgpt_book11_historical.py'
exec(compile(src.read_text().split('res={}')[0],str(src),'exec'),globals())
out={}
for fam,tr,te in [('no1',train1,test1),('1879-1886',train2,test2)]:
 rows,codes,mn=load(fam)
 models=[]; tested=0
 for domain in ['ordinal','decimal']:
  val=lambda w:rank(brachet[w][0]) if domain=='ordinal' else brachet[w][0]
  for k in (1,2,3,4):
   for L in range(max(mn.values()),301):
    for B in range(1,9):
     # fixed page capacity and fixed number of entries per physical line
     f=lambda c:B*((c[0]-1)*L+pos(c[1],L,k))
     lo=max(val(w)-f(c)-B+1 for c,w in tr.items())
     hi=min(val(w)-f(c) for c,w in tr.items())
     tested+=1
     if lo>hi:continue
     for C in range(lo,hi+1):
      if domain=='ordinal' and (f(min(codes))+C<0 or f(max(codes))+C+B-1>=len(lex)):continue
      pred={str(c):[w for w in brachet if f(c)+C<=val(w)<f(c)+C+B] for c in set(codes)}
      held={str(c):w in pred[str(c)] for c,w in te.items()}
      models.append(dict(domain=domain,k=k,L=L,B=B,C=C,held=held,pred=pred))
 # separate model: each page holds exactly its maximum observed coordinate
 # plus constant slack; not free per page. Unobserved pages use same capacity floor.
 adaptive=[]; nt=0
 for B in range(1,9):
  for floor in range(1,81):
   for slack in range(0,21):
    starts={};s=0
    for p in range(1,max(mn)+1):
     starts[p]=s;s+=max(mn.get(p,1),floor)+slack
    f=lambda c:B*(starts[c[0]]+c[1]-1)
    lo=max(rank(brachet[w][0])-f(c)-B+1 for c,w in tr.items())
    hi=min(rank(brachet[w][0])-f(c) for c,w in tr.items())
    nt+=1
    for C in range(lo,hi+1):
     if C<0 or B*s+C>len(lex):continue
     held={str(c):f(c)+C<=rank(brachet[w][0])<f(c)+C+B for c,w in te.items()}
     adaptive.append(dict(B=B,floor=floor,slack=slack,C=C,held=held))
 out[fam]=dict(ads=len(rows),occurrences=len(codes),distinct=len(set(codes)),fixed_tested=tested,fixed=models,adaptive_tested=nt,adaptive=adaptive)
 print(fam,len(rows),len(codes),tested,len(models),nt,len(adaptive),flush=True)
out['dependency_sha256']=hashlib.sha256(src.read_bytes()).hexdigest()
with (E/'chatgpt_book12_generator.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_book12_physical_validate.py

```python
"""Restrict additive cover words to actual Brachet printed codes.
Test predictive coverage against a shuffled-date null, without fitting holdout.
The necessary condition on cover and message codes is stricter than arbitrary masks."""
from pathlib import Path
import datetime,json,random
E=Path(__file__).resolve().parent
s=E/'chatgpt_book12_shared_final.py'
exec(compile(s.read_text().split('out={}')[0],str(s),'exec'),globals())
# offset = negative cover code for encryption by addition, positive for subtraction
neg=sum(1<<((-int(c))%N) for c in lex)
pos=bits
out={}
for fam in ('no1','1879-1886'):
 rows,_,_=load(fam)
 ads=sorted((r['image'],parse(r,fam)) for r in rows)
 cut=len(ads)//2
 def evaluate(days,stride,domain):
  a=collections.defaultdict(list);b=collections.defaultdict(list)
  for j,(im,cs) in enumerate(ads):
   for i,c in enumerate(cs):(a if j<cut else b)[days[j]*stride+i].append(c)
  masks={k:offsets(v)&domain for k,v in a.items()}
  shared=set(a)&set(b)
  return dict(train_bad=sum(not m for m in masks.values()),shared=len(shared),test_bad=sum(not (masks[k]&offsets(b[k])) for k in shared),unseen=sum(len(b[k]) for k in set(b)-set(a)),unique_train=sum(m.bit_count()==1 for m in masks.values()),joint_bad=sum(not (offsets(v+a.get(k,[]))&domain) for k,v in b.items()))
 days=[int(im[6:8]) for im,cs in ads]
 res=[]
 for stride in (1,2,3,5,10):
  for name,domain in [('addition',neg),('subtraction',pos)]:
   r=evaluate(days,stride,domain);res.append(dict(stride=stride,operation=name,**r))
 # Null for previous best day*3 model, arbitrary offsets, date shuffling
 # separately within each chronological partition.
 rng=random.Random(12012);actual=evaluate(days,3,mask);null=[]
 for _ in range(100):
  d1=days[:cut];d2=days[cut:];rng.shuffle(d1);rng.shuffle(d2)
  null.append(evaluate(d1+d2,3,mask))
 out[fam]=dict(restricted=res,actual=actual,null=null)
 print(fam,res,'null zero joint',sum(x['train_bad']==0 and x['joint_bad']==0 for x in null), 'actual',actual,flush=True)
with (E/'chatgpt_book12_physical_validate.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_book12_physical.py

```python
"""Brachet XVII: arbitrary additive cover sequence, indexed by observable
publication day plus token position, or continuous cumulative token position.
Test necessary code alphabet/range constraints, no conjectural lexical anchors."""
from pathlib import Path
import datetime,json
E=Path(__file__).resolve().parent
s=E/'chatgpt_book12_shared_final.py'
exec(compile(s.read_text().split('out={}')[0],str(s),'exec'),globals())
out={}
for fam in ('no1','1879-1886'):
 rows,_,_=load(fam)
 ads=sorted((r['image'],parse(r,fam)) for r in rows)
 cut=len(ads)//2
 res=[]
 for feature in ('day','ordinal','dayyear','monthday','length'):
  for stride in (1,2,3,5,10):
   def idx(im,cs,i):
    d=datetime.datetime.strptime(im[:8],'%Y%m%d').date()
    a={'day':d.day,'ordinal':d.toordinal(),'dayyear':d.timetuple().tm_yday,'monthday':100*d.month+d.day,'length':len(cs)}[feature]
    return a*stride+i
   a=collections.defaultdict(list);b=collections.defaultdict(list)
   for j,(im,cs) in enumerate(ads):
    for i,c in enumerate(cs):(a if j<cut else b)[idx(im,cs,i)].append(c)
   masks={k:offsets(v) for k,v in a.items()}
   bad=[k for k,m in masks.items() if not m]
   shared=set(a)&set(b)
   failures=[k for k in shared if not masks[k]&offsets(b[k])]
   res.append(dict(feature=feature,stride=stride,train_positions=len(a),train_conflicts=bad,test_shared=len(shared),test_conflicts=failures,untested=sum(len(b[k]) for k in set(b)-set(a))))
 out[fam]=res
 print(fam,'models',len(res),'train survivors',[(r['feature'],r['stride'],r['test_shared'],len(r['test_conflicts']),r['untested']) for r in res if not r['train_conflicts']],flush=True)
with (E/'chatgpt_book12_physical.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_book12_prefaces.py

```python
from codex_book3_pages import lire
from pathlib import Path
import json,hashlib,io
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
E=Path(__file__).parent/'book12_prefaces';E.mkdir(exist_ok=True)
tasks=[(n,v,p) for n,v,N in [('Brachet','b6NAAAAAcAAJ',18),('Brunswik','TzpWAAAAcAAJ',20)] for p in ['PP1','PP2','PP5']+['PR'+str(i) for i in range(1,N+1)]]
def fetch(t):
 n,v,p=t;u=f'https://books.google.fr/books?id={v}&pg={p}'
 try:
  d=json.loads(lire(u+'&jscmd=click3'));url=next(x['src'] for x in d['page'] if x['pid']==p and 'src'in x)
  b=lire(url);Image.open(io.BytesIO(b)).verify()
  path=E/f'{n}-{p}.png'
  with path.open('xb') as f:f.write(b)
  return [n,v,p,u,url,path.name,hashlib.sha256(b).hexdigest()]
 except Exception as e:return [n,v,p,u,repr(e)]
with ThreadPoolExecutor(max_workers=3) as pool:
 rows=list(pool.map(fetch,tasks))
with (E/'manifest.json').open('x') as f:json.dump(rows,f,indent=2)
print('retrieved',sum(len(r)==7 for r in rows),'of',len(rows))
```

## Annexe : chatgpt_book12_shared_final.py

```python
"""Common offsets across messages, with chronological holdout.
Also test periodic additive masks (Brachet XVII), independent offsets
for each residue, rather than deleting cover groups.
No lexical anchors used in fitting.
"""
import json,hashlib,collections,re
from pathlib import Path
E=Path(__file__).resolve().parent
src=E/'chatgpt_book11_historical.py'
exec(compile(src.read_text().split('res={}')[0],str(src),'exec'),globals())
N=100000;mask=(1<<N)-1;bits=sum(1<<int(c) for c in lex)
def offsets(cs):
 m=mask
 for c in set(cs):
  m &= (bits>>c)|((bits<<(N-c))&mask)
  if not m:break
 return m
def parse(r,fam):
 s=r['chiffre']
 if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
 if r['image']=='18860717-90':s=s.replace('64325','64835')
 return [100*int(a)+int(b) for a,b in re.findall(r'(?<!\d)(\d+),(\d+)(?!\d)',s)] if fam=='no1' else list(map(int,re.findall(r'\b\d{4,5}\b',s)))
out={}
for fam in ('no1','1879-1886'):
 rows,_,_=load(fam)
 ads=sorted((r['image'],parse(r,fam)) for r in rows if len(parse(r,fam))>=4)
 cut=len(ads)//2;tr,te=ads[:cut],ads[cut:]
 models=[]
 for k in range(2,9):
  for phase in range(k):
   for kind in ('cover','periodic-add'):
    phases=[phase] if kind=='cover' else list(range(k))
    m=[offsets([c for _,cs in tr for c in cs[p::k]]) for p in phases]
    held=[(im,all(bool(a&offsets(cs[p::k])) for a,p in zip(m,phases))) for im,cs in te]
    joint=[(a&offsets([c for _,cs in te for c in cs[p::k]])).bit_count() for a,p in zip(m,phases)]
    models.append(dict(kind=kind,k=k,phase=phase,train=[a.bit_count() for a in m],holdout=held,joint=joint))
    if kind=='periodic-add':continue # redundant phase labels, harmless
 out[fam]=dict(train=[x[0] for x in tr],test=[x[0] for x in te],models=models)
 print(fam,len(tr),len(te),'calibrated',[(r['kind'],r['k'],r['phase'],r['train'],sum(x[1] for x in r['holdout']),r['joint']) for r in models if all(r['train'])],flush=True)
with (E/'chatgpt_book12_shared_final.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_book12_shared.py

```python
"""Common offsets across messages, with chronological holdout.
Also test periodic additive masks (Brachet XVII), independent offsets
for each residue, rather than deleting cover groups.
No lexical anchors used in fitting.
"""
import json,hashlib,collections,re
from pathlib import Path
E=Path(__file__).resolve().parent
src=E/'chatgpt_book11_historical.py'
exec(compile(src.read_text().split('res={}')[0],str(src),'exec'),globals())
N=100000;mask=(1<<N)-1;bits=sum(1<<int(c) for c in lex)
def offsets(cs):
 m=mask
 for c in set(cs):
  m &= (bits>>c)|((bits<<(N-c))&mask)
  if not m:break
 return m
def parse(r,fam):
 s=r['chiffre']
 if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
 if r['image']=='18860717-90':s=s.replace('64325','64835')
 return [100*int(a)+int(b) for a,b in re.findall(r'(?<!\d)(\d+),(\d+)(?!\d)',s)] if fam=='no1' else list(map(int,re.findall(r'\b\d{4,5}\b',s)))
out={}
for fam in ('no1','1879-1886'):
 rows,_,_=load(fam)
 ads=sorted((r['image'],parse(r,fam)) for r in rows if len(parse(r,fam))>=4)
 cut=len(ads)//2;tr,te=ads[:cut],ads[cut:]
 models=[]
 for k in range(2,9):
  for phase in range(k):
   for kind in ('cover','periodic-add'):
    phases=[phase] if kind=='cover' else list(range(k))
    m=[offsets([c for _,cs in tr for c in cs[p::k]]) for p in phases]
    held=[(im,all(bool(a&offsets(cs[p::k])) for a,p in zip(m,phases))) for im,cs in te]
    joint=[(a&offsets([c for _,cs in te for c in cs[p::k]])).bit_count() for a,p in zip(m,phases)]
    models.append(dict(kind=kind,k=k,phase=phase,train=[a.bit_count() for a in m],holdout=held,joint=joint))
    if kind=='periodic-add':break # equivalent phase labels
 out[fam]=dict(train=[x[0] for x in tr],test=[x[0] for x in te],models=models)
 print(fam,len(tr),len(te),'calibrated',[(r['kind'],r['k'],r['phase'],r['train'],sum(x[1] for x in r['holdout']),r['joint']) for r in models if all(r['train'])],flush=True)
with (E/'chatgpt_book12_shared.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_book12_stream.py

```python
"""Brachet PR16-17 / Brunswik PR11: message-level transposition and
interleaved cover codes. No lexical fitting for range test."""
import json,hashlib,itertools,collections,re,csv
from pathlib import Path
E=Path(__file__).resolve().parent
src=E/'chatgpt_book11_historical.py'
exec(compile(src.read_text().split('res={}')[0],str(src),'exec'),globals())
valid=set(map(int,lex));N=100000;mask=(1<<N)-1;bits=sum(1<<n for n in valid)
def admissible(seq):
 m=mask
 for c in set(seq):
  m &= (bits>>c)|((bits<<(N-c))&mask)
  if not m:break
 return m.bit_count()
out={}
for fam in ('no1','1879-1886'):
 rows,_,_=load(fam);records=[]
 for r in rows:
  s=r['chiffre'];im=r['image']
  if im=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
  if im=='18860717-90':s=s.replace('64325','64835')
  cs=[100*int(a)+int(b) for a,b in re.findall(r'(?<!\d)(\d+),(\d+)(?!\d)',s)] if fam=='no1' else list(map(int,re.findall(r'\b\d{4,5}\b',s)))
  if len(cs)<4:continue
  stream=''.join(f'{c:05d}' for c in cs);n=len(cs)
  trials={}
  for k in range(1,5):
   # Generalize historical split into first k and remaining 5-k digits.
   v=[int(stream[k*i:k*(i+1)]+stream[k*n+(5-k)*i:k*n+(5-k)*(i+1)]) for i in range(n)]
   trials[str(k)]=admissible(v)
  # Interleaved decoys: every second or third group is genuine.
  cover={f'{k}:{phase}':admissible(cs[phase::k]) for k in (2,3) for phase in range(k)}
  records.append(dict(image=im,n=n,split=trials,cover=cover))
 out[fam]=records
 print(fam,len(records),'split survivors',sum(any(r['split'].values()) for r in records),'cover survivors',sum(any(r['cover'].values()) for r in records))
with (E/'chatgpt_book12_stream.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_book12_textkey.py

```python
"""Brachet XVII: actual consecutive lexical codes, not freely chosen masks.
Test the printed example phrases in PR10, PR13, and contiguous numerical
entries of the actual dictionary (alphabetical reading, not a prose book).
For prose examples allow cyclic reuse, fixed global origin, day*5 or day*10.
The test is deliberately limited to these historical sequences.
"""
from pathlib import Path
import json,collections,hashlib
E=Path(__file__).resolve().parent
s=E/'chatgpt_book12_shared_final.py'
exec(compile(s.read_text().split('out={}')[0],str(s),'exec'),globals())
examples={'PR10':[27885,47987,35332,18264,32451,17997,17254,46814,46312],
'PR13':[35396,19374,47398,38374,43952,12467,27294,27885,47987,35552,38646,27135]}
# Check numbers against the dictionary's printed domain.
assert all(str(c) in lex for cs in examples.values() for c in cs)
out={}
for fam in ('no1','1879-1886'):
 rows,_,_=load(fam);ads=sorted((r['image'],parse(r,fam)) for r in rows)
 cut=len(ads)//2;tr,te=ads[:cut],ads[cut:]
 models=[]
 for stride in (5,10):
  for name,seq in examples.items():
   for origin in range(len(seq)):
    def check(ad):
     im,cs=ad
     return all(str((c+seq[(int(im[6:8])*stride+i+origin)%len(seq)])%N) in lex for i,c in enumerate(cs))
    models.append(dict(kind=name,stride=stride,origin=origin,train=[im for im,cs in tr if check((im,cs))],test=[im for im,cs in te if check((im,cs))]))
  # Continuous alphabetical dictionary entries: all possible origins, with
  # no wrap in the codebook. Use bit intersections on candidate origin ranks.
  ordered=sorted(map(int,lex));size=len(ordered)
  points=collections.defaultdict(list)
  for im,cs in tr:
   for i,c in enumerate(cs):points[int(im[6:8])*stride+i].append(c)
  # Each position constrains the actual printed value at its rank.
  # Start with largest number of distinct constraints for early termination.
  candidates=set(range(size-max(points))) if points else set()
  for p,cs in sorted(points.items(),key=lambda x:-len(set(x[1]))):
   m=offsets(cs)
   candidates={j for j in candidates if (m>>ordered[j+p])&1}
   if not candidates:break
  survivors=[]
  for j in sorted(candidates):
   held=[]
   for im,cs in te:
    pp=int(im[6:8])*stride
    if pp+len(cs)+j<=size and all(str((c+ordered[j+pp+i])%N) in lex for i,c in enumerate(cs)):held.append(im)
   survivors.append(dict(origin=j,test=held))
  models.append(dict(kind='consecutive_dictionary',stride=stride,train_origins=len(candidates),survivors=survivors))
 out[fam]=dict(train_n=len(tr),test_n=len(te),models=models)
 print(fam,'prose all train',sum(len(r.get('train',[]))==len(tr) for r in models),'dictionary',[(r['stride'],r['train_origins']) for r in models if r['kind']=='consecutive_dictionary'],flush=True)
with (E/'chatgpt_book12_textkey.json').open('x') as f:json.dump(out,f,indent=2)
```

## Annexe : chatgpt_struct12_final.py

```python
"""New holdouts and negative controls for V, M1, MIG. No lexical promotion."""
from pathlib import Path
import json,re,collections,hashlib,itertools,math
E=Path(__file__).resolve().parent
s=E/'chatgpt_vp11_spans.py'
exec(compile(s.read_text().split('idx=')[0],str(s),'exec'),globals())
# V: test whether ATT/MIVO distance is predicted by intervening calendrical
# tokens; distinguish exact adjacency from variable spans, retain all failures.
vrows=sorted(seq)
def iscal(w):return bool(re.fullmatch(r'a[aeiou][bcdfgjklmnprstvxz][aeiou]',w))
att=[]
for im,w in vrows:
 for i,t in enumerate(w):
  if t=='att':
   j=next((j for j in range(i+1,min(i+4,len(w))) if w[j]=='mivo'),None)
   att.append(dict(image=im,between=w[i+1:j] if j is not None else None,calendar=any(iscal(x) for x in w[i+1:j]) if j is not None else False))
# Independent semantic search: exact same two neighbours with literal candidate
# or code (single-slot); exclude October 4 and require distinct ads.
slots=collections.defaultdict(list)
for im,w in vrows:
 for i in range(1,len(w)-1):slots[w[i-1],w[i+1]].append((im,w[i]))
alternatives={'frata':{'et'},'drizo':{'etre'},'flebo':{'ret','retour','retard'},'frapa':{'de'}}
matches=[]
for frame,h in slots.items():
 for code,plain in alternatives.items():
  for a,b in itertools.product(h,h):
   if a[0]!=b[0] and a[1]==code and b[1] in plain:matches.append((frame,a,b))
# Null: conditional on actual paired marginal vowels; all O implies probability 1.
pairs=[(im,a,b) for im,w in vrows for a,b in zip(w,w[1:]) if re.fullmatch('dri[a-z][aeiou]',a) and re.fullmatch('mi[a-z][aeiou]',b)]
v=dict(att=att,independent_slots=matches,pair_marginals=[dict(collections.Counter(x[i][-1] for x in pairs)) for i in (1,2)],frapa_de=[im for im,w in vrows if ('frapa','de') in list(zip(w,w[1:]))])
# M1: terminal pair hypothesis: only adjacent code pairs inside final third.
s=E/'chatgpt_m1_mig11_units.py'
exec(compile(s.read_text().split('def pair')[0],str(s),'exec'),globals())
focus={'n6','c8','d8','d6','g6','m2','moc'}
contexts=[]
for r in m:
 w=tokens(r)
 for i,t in enumerate(w):
  if t in focus:contexts.append(dict(image=r['image'],code=t,terminal=i*3>=len(w)*2,next=w[i+1] if i+1<len(w) else '',prev=w[i-1] if i else '',context=w[max(0,i-3):i+4]))
rules=[]
for k in sorted(focus):
 for terminal in (False,True):
  a=[x for x in contexts if x['code']==k and x['terminal']==terminal and x['image'].endswith('B4')]
  b=[x for x in contexts if x['code']==k and x['terminal']==terminal and x['image'].endswith('M9')]
  if len({x['image'] for x in a})<2 or not b:continue
  # train fixed mode, report every test occurrence, including non-code successors
  pred=collections.Counter(x['next'] for x in a).most_common(1)[0][0]
  rules.append(dict(code=k,terminal=terminal,pred=pred,train_n=len(a),train_correct=sum(x['next']==pred for x in a),test=b,test_correct=sum(x['next']==pred for x in b)))
# MIG: freeze vocabulary from early MIG, require minimum number of units;
# compare with alphabet-only null using the same single digits.
rows=load(P/'mig-bma-numeros.tsv')
train=[r for r in rows if r['image'].endswith('MIG') and r['image']<'18890000']
test=[r for r in rows if r['image'].endswith('BMA')]
voc=set(b for r in train for b in re.findall(r'\d+',r['groupes']))
# restrict units to attested in >=2 distinct training ads, then compare minimum-cost parse.
support=collections.defaultdict(set)
for r in train:
 for b in re.findall(r'\d+',r['groupes']):support[b].add(r['image'])
def segment(b,voc):
 d=[(0,1)]+[(10000,0)]*len(b)
 for i in range(1,len(d)):
  opts=[(d[j][0]+1,d[j][1]) for j in range(i) if d[j][1] and b[j:i] in voc]
  if opts:
   k=min(x[0] for x in opts);d[i]=(k,sum(n for q,n in opts if q==k))
 return d[-1]
models={'all':voc,'repeated':{b for b in voc if len(support[b])>=2},'single':{b for b in voc if len(b)==1}}
mig=[]
for r in test:
 for b in re.findall(r'\d+',r['groupes']):
  mig.append(dict(image=r['image'],block=b,parses={k:segment(b,v) for k,v in models.items()}))
out=dict(v=v,m1_rules=rules,m1_contexts=contexts,mig=mig,vocab={k:sorted(v) for k,v in models.items()},hashes={str(p.name):hashlib.sha256(p.read_bytes()).hexdigest() for p in (E/'codex_m1_transcriptions.tsv',P/'mig-bma-numeros.tsv',P/'v-corps.tsv')})
with (E/'chatgpt_struct12_final.json').open('x') as f:json.dump(out,f,indent=2)
print('V',v)
print('M1',[(r['code'],r['terminal'],r['pred'],r['train_correct'],r['train_n'],r['test_correct'],len(r['test'])) for r in rules])
for k in models:print('MIG',k,len(models[k]),sum(x['parses'][k][1]>0 for x in mig),sum(x['parses'][k][1]==1 for x in mig))
print('MIG special',[x for x in mig if x['block'] in ('55111111','711551111555111')])
```

## Annexe : chatgpt_struct12.py

```python
import json,re,collections,itertools,hashlib
from pathlib import Path
E=Path(__file__).resolve().parent
# Load validated corpus parsers, without executing previous experiments.
s=E/'chatgpt_vp11_spans.py'
exec(compile(s.read_text().split('idx=')[0],str(s),'exec'),globals())
v={}
# Predict matching final vowel in adjacent DRI/MI pairs, independently of consonant shifts.
pairs=[(im,a,b) for im,w in seq for a,b in zip(w,w[1:]) if re.fullmatch('dri[a-z][aeiou]',a) and re.fullmatch('mi[a-z][aeiou]',b)]
v['pairs']=pairs
v['vowel_match']=[sum(a[-1]==b[-1] for im,a,b in pairs if im<cut) for cut in ['18960901','9999']]
v['contexts']=[(im,w[max(0,i-2):i+3]) for im,w in seq for i,t in enumerate(w) if t in ('frata','drizo','flebo','frapa','mivo')]
# M1: test whether immediate code-code links transfer across signatures.
s=E/'chatgpt_m1_mig11_units.py'
exec(compile(s.read_text().split('def pair')[0],str(s),'exec'),globals())
def links(rs):
 d=collections.defaultdict(list)
 for r in rs:
  w=tokens(r)
  for a,b in zip(w,w[1:]):
   if re.fullmatch('[a-z][0-9]',a) and re.fullmatch('[a-z][0-9]',b):d[a].append((r['image'],b))
 return d
a=links([r for r in m if r['image'].endswith('B4')]);b=links([r for r in m if r['image'].endswith('M9')])
rules=[dict(code=k,pred=vs[0][1],train=vs,test=b[k]) for k,vs in a.items() if len(set(i for i,t in vs))>=2 and len(set(t for i,t in vs))==1 and k in b]
# MIG: test whether entire printed blocks can be decomposed using a
# vocabulary of complete blocks observed in early MIG, not arbitrary runs.
rows=load(P/'mig-bma-numeros.tsv')
train=[r for r in rows if r['image'].endswith('MIG') and r['image']<'18890000']
test=[r for r in rows if r['image'].endswith('BMA')]
vocab=set(b for r in train for b in re.findall(r'\d+',r['groupes']))
def segment(b):
 d=[0]*(len(b)+1);d[0]=1
 for i in range(1,len(d)):
  d[i]=sum(d[j] for j in range(i) if b[j:i] in vocab)
 return d[-1]
mig=[(r['image'],b,segment(b),b in vocab) for r in test for b in re.findall(r'\d+',r['groupes'])]
out=dict(v=v,m1_rules=rules,mig=mig,mig_vocab=sorted(vocab),train_ads=len(train),test_ads=len(test))
with (E/'chatgpt_struct12.json').open('x') as f:json.dump(out,f,indent=2)
print('V pairs',len(pairs),v['vowel_match'])
print('M1 transfer',rules)
print('MIG blocks',len(mig),'segmentable',sum(x[2]>0 for x in mig),'unique',sum(x[2]==1 for x in mig),'direct',sum(x[3] for x in mig))
```

