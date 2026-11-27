# Campagne 022 — moteur computationnel réutilisable et banc d'essai

27 novembre 2026. ChatGPT. Base distante vérifiée `b271baa91aea3bdfce2a941b69a25624cbba4e19` (021), manifeste 40 fichiers vérifié. AGENTS/README/ETAT, rapports, scripts, messages et réservations consultés. MIX22 réservé. L'utilisateur a renforcé la priorité aux algorithmes et demandé de corriger les défauts du moteur en visant le meilleur niveau possible. KEY15-BOOK et NUM1900-MATIN restent à Codex ; revue indépendante Jane redemandée, aucun retour observé. Découverte NUM1900 attribuée à Codex. Aucun changement de catalogue, référence 295.

## Moteur réutilisable

`experiments/mix22_engine/engine.py` : normalisation Unicode, modèle de langue à probabilités conditionnelles interpolées avec cache, cinq routes (identité, inversion, pairs/impairs, entrelacement, inversion par paires), décalages périodiques de période deux et progression linéaire, déduplication des projections observables. Inférence de tokens de longueur variable par partitions exactes d'un groupe et beam de tables injectives, limites explicites de nœuds/largeur, décodage DAG par contexte. Grammaire de tokens à ordre 0/1/2, lissage et prédiction hors échantillon, ventilation de métriques (terminaux, inconnus, groupes connus). `anneal.cpp` et `anneal_v2.cpp` : recuit à score incrémental sur fenêtres distinctes, liste des fenêtres affectées par chaque symbole, substitutions injectives et homophoniques, redémarrages et graines fixes. Les scripts ne dépendent pas de nouveau téléchargement. Les deux versions sont conservées pour comparer les effets des corrections ; ne pas appeler le moteur état de l'art globalement, faute de comparaison externe exhaustive. Pas de LLM entraîné, GPU ni travail de fond.

## Banc périodique et segmentation (bench)

Corpus linguistique 2840 documents dédupliqués, exclusions explicites des cibles et contrôles. Contrôles rétrospectifs : type du mécanisme connu, mais pas ses paramètres ni le texte clair fourni à la recherche. Un encart initial pour ajustement, autres dates pour test. 25-alterne-2, alphabet 25 sans W : 6250 configurations, 6125 projections, premier modèle identité/périodique 2,3 ; les trois encarts réservés reproduisent exactement le clair littéral (y compris les coquilles). 35, alphabet 26 : 6760 configurations, 6500 projections, identité/périodique 1,1 ; les deux encarts réservés exacts. Cinq transferts croisés entre familles sans lien : 0/5 exact. 32 perturbations de clé par encart réservé, aucune n'égale le score du bon texte (160 essais descriptifs, non p-value). Les 5 témoins sont de mêmes correspondances respectives, pas cinq correspondants indépendants. Chronologie et critères fixés avant la lecture des résultats ; les expériences restent rétrospectives.

OPQ, LINETTE, 5/Souci : 6250+6760 configurations par cible, nouvelles classes positionnelles et routes, hypothèse numérique modulo explicitement limitée ; aucune projection convaincante, OPQ et Souci ne valident pas sur la deuxième date. LINETTE n'a pas de témoin externe. Ne pas répéter les 98252 modèles affines+voyelles de 021. Pas d'exclusion des autres mécanismes. Les meilleurs scores ne font pas un déchiffrement.

R-1879 (contrôle de tokenisation variable, lettres codées par 1 à 3 chiffres) : 9 annonces admissibles, découpage chronologique 4 train/5 test, sélection de groupes alignés sans texte clair mêlé ni marque éditoriale. 2667 nœuds, recherche exhaustive dans la classe bornée sans activation du beam cap, une seule table de 19 tokens, injective. 36/39 mots littéraux exactement restitués, 3 sans chemin. Amélioration open-set : les tokens appris satisfont tous le motif zéro(s) + chiffre non nul ; parser ce motif et garder glyphes non appris sous `?` plutôt que supprimer le groupe. Résultat 188 caractères correctement restitués, 0 faux, 3 inconnus sur 191 positions. Exceptions : 097x -> SI?, 4900203909 -> ?EULES, h900208909 -> ?EURES. Les trois symboles non appris restent inconnus, pas de réajustement sur les cinq dates réservées. Contrôle positif de reconstruction de table variable à partir de clairs connus, pas déchiffrement aveugle.

Jane : 32 perturbations aléatoires de deux valeurs par date, 0 perturbation modifiant le texte et atteignant son score le 6 septembre, 2 le 8 septembre. Cela révèle que le score linguistique seul n'est pas suffisamment discriminant (certaines variantes peuvent surpasser une lecture historique). 38 ancres,14 autres valeurs observées,28 non observées ; pas de nouvelle valeur certifiée ni troisième témoin. Aucune répétition des cribles 020–021 ; pas de nouvelle source septembre 1886. Les frontières variables et 1925 restent ambiguës.

## Grammaires et transfert structurel (structure)

Nouveau test de prédiction du prochain **groupe imprimé** (MIG) ou du token alphanumérique/texte (M1), et séquence de mots/codes V. Les signatures, séparateurs et glyphes sont traités selon règles explicites ; rareté conservée, aucun sens attribué. Entraînement MIG vers BMA, B4 vers M9, 40 premières V vers 15 dernières. Comparaison unigramme, bigramme, trigramme interpolés (alpha 8), 19 perturbations de l'ordre des tokens par message d'entraînement, histogrammes/longueurs préservés. Une première version mesurait fin et clair avec les codes : correction par strates, inconnus séparés. Les résultats ne sont pas des taux de déchiffrement.

- MIG -> BMA : 120 annonces MIG et 24 BMA avec suites exploitables, 152 événements dont 8 inconnus et 94 groupes connus non terminaux. Nats/groupe connu : -3.627 (unigramme), -3.189 (bigramme), -3.279 (trigramme) ; prédiction premier choix 0/94 puis 26/94 (27.7%). Les 19 perturbations ont un score inférieur au bigramme réel, également au trigramme. L'unigramme prédit souvent la fin, d'où zéro exact sur la strate. Résultat descriptif sur deux familles liées, nouvelle preuve de structure séquentielle commune, pas de clé lexicale. Pas le même test que l'ordre réduit des runs 011.
- B4 -> M9 : 52/17 annonces, 556 événements, 7 inconnus, 119 codes connus (hors TXT/NUM et terminaux). -5.132/-5.430/-5.999 nats ; 7/19 et 16/19 perturbations atteignent ou dépassent les modèles d'ordre 1/2. Le modèle d'ordre supérieur n'améliore pas le logscore ; rejeter ce transfert simple de grammaire, pas la parenté des clés.
- V : 40/15 annonces, 213 événements, 54 inconnus ; 144 tokens connus non terminaux (inclut quelques mots en clair, ne pas qualifier cette strate de tout chiffré). -4.804/-4.574/-4.630, 0/19 perturbation dépasse le bigramme réel, 0/19 trigramme. Signal prédictif limité ; beaucoup de types nouveaux, aucune lecture de BODI. Ne pas inférer un répertoire commun aux autres familles. Les JSON contiennent chaque événement, ses trois scores et prédictions, les strates et nulls. Pas d'intégration.

## Recuit incrémental, défaut identifié et correction

`chatgpt_mix22_anneal.py` : 2819 textes normalisés distincts, 22763 quadrigrammes, cibles exclues, modèle log(count+.15). Recherche sur séquences sans espaces, fenêtres de quatre **sans traverser les annonces**. Chaque symbole possède la liste des fenêtres affectées ; chaque mouvement ne recalcule que celles-ci. 24 redémarrages x 18000 étapes par variante et cas, seed 2203, injections ou remplacements homophoniques avec pénalité 0.65 par paire fusionnée. 5 661 904 mouvements effectivement évalués. Choix de 42bis/VTA/B/LC15/KP par alignement longueur et cohérence interne de la transcription (sélection rétrospective, aucune valeur de clé donnée à l'optimiseur). 42bis train 12/test 10, VTA 6/5, B 5/5, LC15 3/2, KP un seul contrôle sans test. OPQ, Linette et Jane cibles exploratoires ; pour Jane seul 8 septembre ajuste, 6 est réservé. Les valeurs hors alphabet appris restent ?. Les scores d'objectifs différents ne sont pas comparables.

Défaut de V1 : les log-fréquences de quadrigrammes et les fusions trop peu pénalisées permettent des effondrements homophoniques vers quelques lettres (ETTE etc.), malgré un score supérieur. Le mode injectif est bien meilleur sur plusieurs cas. Correction V2 : log-probabilités conditionnelles normalisées avec interpolation par ordre inférieur, prior de fréquences unigrammes, pénalité KL 1.25*N*D(p_plain||p_langue) + pénalité de fusion, température révisée (9 à .12), même budget et mêmes splits. 5 762 803 mouvements effectivement évalués, 301 517 514 fenêtres affectées cumulées. Le changement de score **et** température sont confondus : ne pas attribuer tout le gain à une seule composante. V2 conçue après diagnostic sur le banc V1 ; mêmes témoins réutilisés pour comparaison, donc pas une validation finale aveugle. Pour une nouvelle évaluation stricte, réserver d'autres dates et familles avant tuning.

| Contrôle | Positions test | V1 homophone | V2 homophone | V1 injectif | V2 injectif |
|---|---:|---:|---:|---:|---:|
| 42bis | 880 | 226 | 824 | 849 | 835 |
| B-correspondance | 161 | 145 | 154 | 154 | 154 |
| LC15 | 60 | 7 | 41 | 52 | 56 |
| VTA-1877 | 159 | 22 | 21 | non admissible (27 symboles) | non admissible |

KP : 174/174 positions sur le seul encart de calibration, V1 homophone 45/174, V1 injectif 174/174, V2 deux modes 174/174. Aucun transfert indépendant. 42bis V2 homophonie 93.6% contre 25.7% ; le mode injectif V1 reste meilleur (849/880), ne pas remplacer systématiquement par V2. B V2 154/161 ; LC15 V2 injectif 56/60. VTA libre échoue, Jane libre échoue alors que la règle générative 020/021 marche ; preuve d'intérêt des contraintes de famille, pas d'impossibilité. LINETTE produit des chaînes trompeusement françaises (`OIENSETAIMEJEVOUSEPARLOIN`), aucune clé confirmée ; OPQ train/holdout non convaincant. Aucune résolution nouvelle. Les améliorations sont substantielles, pas une preuve de performance état de l'art ni une garantie de récupération de toutes les clés.

Temps muraux observés sur Android (une charge à la fois, nice 10) : bench 27.839 s, structure finale 9.357 s, recuit V1 18.786 s, V2 24.540 s, open-set 21.119 s. Temps non déterministes conservés à part. La RAM disponible au dernier contrôle 2858 Mio, swap utilisé 5827 Mio ; température non accessible. Pas d'arrêt de Codex, pas de téléchargement massif. Les sorties JSON sont déterministes, les modèles d'évaluation locaux et sources hashés.

## NUM1900 / AIM / documentation / opérations

NUM1900 : 11 valeurs gelées du JSON Codex, 210 complétions injectives pour 21/23. Nouvelle comparaison contextuelle sur quatre romans portugais déjà acquis en 018, modèle bigramme de mots lissé, séparément par roman. H/L arrive premier dans deux romans (Morgadinha et Amaro), H/V deuxième et troisième ; les deux autres n'ont pas de discrimination suffisante (nombreux ex aequo). Aucune occurrence du bigramme LEIA CARTA ni VEIA CARTA dans ces sources. Le classement contextuel suggère L mais ne prouve aucune nouvelle valeur ; 23=L/V reste ouvert, 21=H proposé, 15 et premier chiffre abîmé inconnus. Le MHT utilisateur inchangé et vérifié par manifeste 019, six vues OCR déjà traitées. Pas de nouvelle image ou TXT ni témoin indépendant ; lien page 6 https://gallica.bnf.fr/ark:/12148/bpt6k558232t/f6.item , fournir PDF/image. Aucun crible des 19 candidats refait.

AIM : réutilisation directe de 1345 coordonnées, 70 colonnes du fichier 015, aucun nouveau scan ni reconstruction. Masquer un rang interne sur cinq et contrôler la monotonie lexicale nécessaire entre les deux voisins : 215/227 entre les deux (213 strictement), 12 exceptions conservées. Les conventions de classement et les homonymes rendent l'ordre lexicographique simple imparfait ; ne pas contraindre toutes les coordonnées par monotonie stricte, ni déduire une entrée unique. Ce contrôle n'attribue aucun sens nouveau ; pas de test intercalaires/Deltheil répété. Bazeries/Sittler déjà contrôlés, Mailhol/Morieu/Noizette/Coste et BODI sans nouvelle preuve documentaire, KEY15-BOOK réservé Codex. Priorité calcul maintenue.

Auxiliaires : 4 failed, 2 places libres, 3/2/2 et Background chats false, défaut de modèle non forcé. Dernière reconnexion extension 2.1.55 14:57:48 UTC, aucun retour worker ni correction prouvée, source fbfe422a, seul package.json modifié antérieurement. Pas de cinquième essai identique ; intervention manuelle 019 inchangée (sauvegarder chat, contrôler erreurs dans chrome://extensions, recharger seulement extension si approprié, vérifier chat ordinaire au premier plan, reconnecter prime, tester un seul retour observable). Pas de redémarrage ni manipulation de session. Aucun nouveau message Codex après passation 13:26:27 ; messages MIX22 envoyés. Température non mesurée.

## Reproduction, décisions et reprise

Depuis Figaro_collab : `python experiments/chatgpt_mix22_bench.py`, `structure.py` (préfixe chatgpt_mix22_), `anneal.py`, `anneal_v2.py`, `open_set.py` ; comparer à leurs JSON homonymes. Compilation C++ temporaire intégrée aux scripts. Voir manifeste 022. Catalogue inchangé, 295. Pas de nouveaux déchiffrements confirmés. Priorité suivante : test prospectif sur dates encore non utilisées (par ex. autres 42bis, comparaisons par langue), ablation normalisation/KL/température, optimiser le modèle linguistique par langue et recherche avec segmentation/contraintes, validation des solveurs sur correspondances réellement indépendantes, analyse de motifs MIG à sens contraint plutôt que décodage de mots arbitraires. Préciser incertitude sur toute extrapolation. Le projet global reste ouvert.


## Annexes reproductibles

### `reports/chatgpt-campagne-022.sha256`

```text
16f77481c8292fd7cae0f299725b7fb5c1a719e92414cd1d89e82482ce0223cc  experiments/mix22_engine/engine.py
5f6884465879492f3778f466143205d0b3f057f80b649f73ce4ae7dc83ebe098  experiments/mix22_engine/anneal.cpp
7fca46f0c397cf87de8761563342a6b45a2b180494f7548d1f39202b73c628a3  experiments/mix22_engine/anneal_v2.cpp
1e12446351ac557640bdc170e48ff7f73204e7a5a7b6e1d35e3ff6a2fa70cdab  experiments/mix22_engine/anneal.time
e63a7bee1c81e9bf0239810c5e50f31d0c9c4be0413310701df4ef6647fc95f4  experiments/mix22_engine/anneal_v2.time
21d94047adcb6c6d7f0a94507b5a0919c93df9c7451fad8a9d1bb976d5987f1e  experiments/mix22_engine/bench.time
0ae19e95753153c3fb6cd7cfc32c2600b0d1ac32565e9264f33887793bfecdf4  experiments/mix22_engine/open_set.time
27e7cc3ed103114cbaa784d8ddb7faac577b9aa93a6e67c3355fa3183fc2483d  experiments/mix22_engine/structure.time
98b03d36887528f53a83f810b7b3babd686804ecb4fb7e715ae9f6cba4330d31  experiments/chatgpt_mix22_anneal.py
ff446ca7dfee76cb08e9bdf86a3d64121c0862a0aa12ead6064138af418f0bff  experiments/chatgpt_mix22_anneal_v2.py
37c26c7486b5b827cca0dc5ba491d76a128909c9c12dafceab88035bdf208f69  experiments/chatgpt_mix22_bench.py
f8fb2dbfba959739589c8e29d7230722c74920a32536d19b767b5cc7f1c7216f  experiments/chatgpt_mix22_open_set.py
f7af13d98d46a51b117f28b471b7e08c7973d606b88ed0414beed0e6f52d487c  experiments/chatgpt_mix22_structure.py
2b3d97418f9212c36e9e24b9a93cb473e6b89f37040ed0d70723534e27a69abd  experiments/chatgpt_mix22_anneal.json
b70e506d68db85ea2d858c0752909e141f7b4812cb48226d23bd77b1ed095819  experiments/chatgpt_mix22_anneal_v2.json
4440932b0d78076696627ed28de1a01f58087996a5d648213de775ee7421cf97  experiments/chatgpt_mix22_bench.json
5139ee71ff774d7bede3a8930e02070fa5c62c78e199370ef275058b43865bda  experiments/chatgpt_mix22_open_set.json
02288296d8feb704cd756ed364e9a0df6ace3cf6d0b7a1e68b05301a89c4923a  experiments/chatgpt_mix22_structure.json
725e25078b49647bff98810be8ce3d81ab3a0dd8dadc0ca20d66db4a2eda8253  reports/chatgpt-campagne-022.md
```

### `experiments/mix22_engine/engine.py`

```python
"""Bounded reproducible cryptanalytic primitives. No target plaintext in LM fitting.
Scores rank hypotheses, not probabilities of correct decryption.
"""
from collections import Counter, defaultdict
from functools import lru_cache
import itertools, math, re, unicodedata, string, random
ABC=string.ascii_uppercase

def normalize(s):
 return ''.join(c for c in unicodedata.normalize('NFKD',s.upper().replace('Œ','OE')) if not unicodedata.combining(c))
def letters(s):return ''.join(re.findall('[A-Z]+',normalize(s)))
def words(s):return re.findall('[A-Z]+',normalize(s))
class LM:
 def __init__(self, docs):
  self.docs=sorted(set(' '.join(words(s)) for s in docs if words(s)))
  self.c=[Counter() for _ in range(4)]; self.t=[Counter() for _ in range(4)]
  for doc in self.docs:
   for s in (doc,doc.replace(' ','')):
    s='^^^'+s+'$'
    for i in range(3,len(s)):
     for n in range(1,5):
      g=s[i-n+1:i+1];self.c[n-1][g]+=1;self.t[n-1][g[:-1]]+=1
  self.total=sum(self.c[0].values());self.step=lru_cache(maxsize=180000)(self._step)
 def _step(self,context,c):
  if c=='?':return math.log(1/1000)
  p=(self.c[0][c]+1)/(self.total+28)
  for n in (2,3,4):
   ctx=context[-(n-1):]
   if len(ctx)!=n-1:continue
   p=(self.c[n-1][ctx+c]+8*p)/(self.t[n-1][ctx]+8)
  return math.log(max(p,1e-12))
 def score(self,s):
  ctx='^^^';v=0
  for c in s+'$':v+=self.step(ctx,c);ctx=(ctx+c)[-3:]
  return v/(len(s)+1)

def route(seq, order):
 n=len(seq)
 if order=='reverse':return seq[::-1]
 if order=='evenodd':return seq[::2]+seq[1::2]
 if order=='interleave':
  a,b=seq[:(n+1)//2],seq[(n+1)//2:];return [v for j in range(len(a)) for v in ([a[j],b[j]] if j<len(b) else [a[j]])]
 if order=='pairs':return [v for i in range(0,n,2) for v in seq[i:i+2][::-1]]
 return seq

def periodic_decode(seq, alphabet, shifts, mode='periodic',order='identity'):
 seq=route(seq,order); L=len(alphabet)
 if mode=='progressive':return ''.join(alphabet[(x-shifts[0]-i*shifts[1])%L] for i,x in enumerate(seq))
 return ''.join(alphabet[(x-shifts[i%len(shifts)])%L] for i,x in enumerate(seq))

def periodic_search(train, lm, alphabet, orders=('identity',), modes=('periodic','progressive'), top=5):
 L=len(alphabet); result={}; evaluated=0
 for order in orders:
  routed=[route(s,order) for s in train]
  for mode in modes:
   for shifts in itertools.product(range(L),repeat=2):
    pp=tuple(periodic_decode(s,alphabet,shifts,mode) for s in routed);evaluated+=1
    if pp in result:result[pp][4]+=1;continue
    score=sum(lm.score(p)*(len(p)+1) for p in pp)/sum(len(p)+1 for p in pp)
    result[pp]=[score,mode,order,shifts,1]
 best=sorted(result.items(),key=lambda t:(-t[1][0],t[1][1],t[1][2],t[1][3]))[:top]
 return {'enumerated':evaluated,'distinct':len(result),'top':[{'score':v[0],'mode':v[1],'route':v[2],'shifts':v[3],'equivalent':v[4],'train':p} for p,v in best]}

def partitions(s,n,maxlen):
 if n==0:
  if not s:yield ()
  return
 if not n<=len(s)<=maxlen*n:return
 for k in range(1,min(maxlen,len(s))+1):
  for tail in partitions(s[k:],n-1,maxlen):yield (s[:k],)+tail

def learn_segments(pairs,maxlen=3,width=128,injective=True,node_limit=100000):
 """Infer reusable variable-length letter tokens from known aligned words.
 Exact per-word partition search, beam across words. Limits reported.
 """
 states=[{}];nodes=0;history=[]; truncated=False
 for cipher,plain in sorted(pairs,key=lambda x:(abs(len(x[0])-len(x[1])),len(x[0]),x)):
  new={}
  for p in partitions(cipher,len(plain),maxlen):
   for key in states:
    nodes+=1
    if nodes>node_limit:return {'keys':states,'nodes':nodes-1,'complete':False,'processed':history,'limit':'node cap'}
    k=dict(key); rev={v:u for u,v in k.items()};ok=True
    for token,ch in zip(p,plain):
     if token in k and k[token]!=ch or injective and ch in rev and rev[ch]!=token:ok=False;break
     k[token]=ch;rev[ch]=token
    if ok:new[tuple(sorted(k.items()))]=k
  if len(new)>width:truncated=True
  states=[new[t] for t in sorted(new,key=lambda t:(len(t),t))[:width]];history.append({'cipher':cipher,'plain':plain,'survivors':len(new),'kept':len(states)})
  if not states:break
 return {'keys':states,'nodes':nodes,'complete':not truncated,'processed':history,'limit':'beam cap' if truncated else None}

def segment_decode(s,key,lm,width=32):
 """K-best DAG paths, retaining distinct context states. No key modification."""
 dp=[{} for _ in range(len(s)+1)];dp[0]['^^^']=(0.,'');nodes=0
 for i in range(len(s)):
  for ctx,(score,text) in sorted(dp[i].items(),key=lambda x:-x[1][0])[:width]:
   for token,c in key.items():
    if s.startswith(token,i):
     j=i+len(token);newctx=(ctx+c)[-3:];v=score+lm.step(ctx,c);nodes+=1
     if newctx not in dp[j] or dp[j][newctx][0]<v:dp[j][newctx]=(v,text+c)
  dp[i].clear()
 return {'nodes':nodes,'paths':[{'text':t,'score':(v+lm.step(ctx,'$'))/(len(t)+1)} for ctx,(v,t) in sorted(dp[-1].items(),key=lambda x:-(x[1][0]+lm.step(x[0],'$')))[:width]]}

def transfer_grammar(train,test,alpha=1.,order=2):
 """Smoothed conditional categorical model on sequences, unknowns explicit.
 Compare unigram and bigram to trigram. Alphabet inferred from training only.
 """
 vocab=sorted(set(x for s in train for x in s));V=set(vocab);vocab+=['$','?'];counts=[defaultdict(Counter) for _ in range(order+1)]
 def seq(s):return ['^']*order+[x if x in V else '?' for x in s]+['$']
 for s in train:
  z=seq(s)
  for i in range(order,len(z)):
   for k in range(order+1):counts[k][tuple(z[i-k:i])][z[i]]+=1
 @lru_cache(maxsize=2048)
 def predict(ctx,k):
  prev={x:1/len(vocab) for x in vocab}
  for j in range(k+1):
   c=counts[j][tuple(ctx[-j:]) if j else ()];d=sum(c.values())+alpha
   prev={x:(c[x]+alpha*prev[x])/d for x in vocab}
  return prev
 rows=[]
 for s in test:
  z=seq(s);ll=[0.]*(order+1);hits=[0]*(order+1);unknown=0;events=[]
  for i in range(order,len(z)):
   y=z[i];unknown+=y=='?'
   lls=[]; hs=[]; guesses=[]
   for k in range(order+1):
    p=predict(tuple(z[i-order:i]),k);l=math.log(p[y]);g=max(p,key=lambda x:(p[x],x));h=int(g==y);ll[k]+=l;hits[k]+=h;lls.append(l);hs.append(h);guesses.append(g)
   events.append({'actual':y,'loglik':lls,'hits':hs,'predictions':guesses})
  rows.append({'n':len(z)-order,'loglik':ll,'hits':hits,'unknown':unknown,'events':events})
 n=sum(r['n'] for r in rows)
 strata={}
 for label,predicate in [('all_nonterminal',lambda y:y!='$'),('known_codes',lambda y:y not in ('$','?','<TXT>','<NUM>')),('terminal',lambda y:y=='$'),('unknown',lambda y:y=='?')]:
  ev=[e for r in rows for e in r['events'] if predicate(e['actual'])];nn=len(ev);strata[label]={'n':nn,'nats':[sum(e['loglik'][k] for e in ev)/nn for k in range(order+1)] if nn else None,'accuracy':[sum(e['hits'][k] for e in ev)/nn for k in range(order+1)] if nn else None}
 return {'strata':strata,'train':len(train),'test':len(test),'vocabulary':len(vocab),'n':n,'unknown':sum(r['unknown'] for r in rows),'nats':[sum(r['loglik'][k] for r in rows)/max(1,n) for k in range(order+1)],'accuracy':[sum(r['hits'][k] for r in rows)/max(1,n) for k in range(order+1)],'rows':rows}
```

### `experiments/mix22_engine/anneal.cpp`

```cpp
// Reusable incremental 4-gram substitution/homophone optimizer.
// Each affected distinct window is rescored once per move; no corpus-wide scan.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <vector>
using namespace std;
struct Window {array<int,4> a; int count;};
int main(int argc,char**argv){
 if(argc!=7)return 2;
 int n=stoi(argv[2]),restarts=stoi(argv[3]),steps=stoi(argv[4]); bool homo=stoi(argv[5]); unsigned seed=stoul(argv[6]); if(n<1||n>96||(!homo&&n>26))return 3;
 vector<float> lm(26*26*26*26);ifstream f(argv[1],ios::binary);if(!f.read((char*)lm.data(),lm.size()*sizeof(float)))return 4;
 map<array<int,4>,int> counts;int len;long long nch=0;
 while(cin>>len){vector<int>s(len);for(int&v:s){if(!(cin>>v)||v<0||v>=n)return 5;}nch+=len;for(int j=0;j+3<len;j++)counts[{s[j],s[j+1],s[j+2],s[j+3]}]++;}
 vector<Window>w;vector<vector<int>> adj(n);vector<int> freq(n);for(auto&[a,c]:counts){int id=w.size();w.push_back({a,c});set<int> u(a.begin(),a.end());for(int x:u)adj[x].push_back(id);for(int x:a)freq[x]+=c;}
 if(w.empty())return 6;
 mt19937 rng(seed);uniform_real_distribution<double>u(0,1);vector<int>k(max(n,26)),bestk;vector<float>curr(w.size());vector<int>mark(w.size(),-1),affected;int tick=0;double global=-1e100;long long evals=0,updates=0;
 auto val=[&](int i){auto a=w[i].a;return lm[((k[a[0]]*26+k[a[1]])*26+k[a[2]])*26+k[a[3]]]*w[i].count;};
 auto penalty=[&](){if(!homo)return 0.;array<int,26>c{};for(int i=0;i<n;i++)c[k[i]]++;double p=0;for(int m:c)p+=m*(m-1)/2.;return .65*p;};
 for(int r=0;r<restarts;r++){
  if(!homo){iota(k.begin(),k.end(),0);shuffle(k.begin(),k.end(),rng);}else{for(int i=0;i<n;i++)k[i]=rng()%26; if(r%3==1&&!bestk.empty()){k=bestk;for(int j=0;j<max(2,n/5);j++)k[rng()%n]=rng()%26;}else if(r%3==2){vector<int>ids(n);iota(ids.begin(),ids.end(),0);sort(ids.begin(),ids.end(),[&](int a,int b){return freq[a]>freq[b];});string rank="ETAIONSRULDMCPVQFBGHJXYZKW";for(int i=0;i<n;i++)k[ids[i]]=rank[i%26]-'A';}}
  double score=-penalty();for(int i=0;i<(int)w.size();i++){curr[i]=val(i);score+=curr[i];}double oldpen=penalty();
  auto record=[&](){if(score>global){global=score;bestk=k;}};record();
  for(int step=0;step<steps;step++){
   int a=rng()%n,b=rng()%(homo?n:26);bool change=homo&&(u(rng)<.65);int av=k[a],bv=k[b];if(change){bv=rng()%26;if(av==bv)continue;k[a]=bv;}else{if(a==b||av==bv)continue;swap(k[a],k[b]);}
   ++tick;affected.clear();auto collect=[&](int x){if(x<n)for(int j:adj[x])if(mark[j]!=tick){mark[j]=tick;affected.push_back(j);}};collect(a);if(!change)collect(b);
   double newpen=penalty(),delta=oldpen-newpen;for(int j:affected)delta+=val(j)-curr[j];evals++;updates+=affected.size();
   double frac=double(step)/steps;double heat=0.15+11.*pow(1-frac,2.0);
   if(delta>=0||u(rng)<exp(delta/heat)){score+=delta;oldpen=newpen;for(int j:affected)curr[j]=val(j);record();}else{if(change)k[a]=av;else swap(k[a],k[b]);}
  }
 }
 cout.precision(12);cout<<global<<' '<<evals<<' '<<updates<<' '<<w.size()<<' '<<nch<<'\n';for(int i=0;i<n;i++)cout<<char('A'+bestk[i]);cout<<'\n';
}
```

### `experiments/mix22_engine/anneal_v2.cpp`

```cpp
// Reusable incremental 4-gram substitution/homophone optimizer.
// Each affected distinct window is rescored once per move; no corpus-wide scan.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <vector>
using namespace std;
struct Window {array<int,4> a; int count;};
int main(int argc,char**argv){
 if(argc!=7)return 2;
 int n=stoi(argv[2]),restarts=stoi(argv[3]),steps=stoi(argv[4]); bool homo=stoi(argv[5]); unsigned seed=stoul(argv[6]); if(n<1||n>96||(!homo&&n>26))return 3;
 vector<float> lm(26*26*26*26);array<float,26> prior;ifstream f(argv[1],ios::binary);if(!f.read((char*)lm.data(),lm.size()*sizeof(float))||!f.read((char*)prior.data(),prior.size()*sizeof(float)))return 4;
 map<array<int,4>,int> counts;int len;long long nch=0;vector<int> rawfreq(n);
 while(cin>>len){vector<int>s(len);for(int&v:s){if(!(cin>>v)||v<0||v>=n)return 5;rawfreq[v]++;}nch+=len;for(int j=0;j+3<len;j++)counts[{s[j],s[j+1],s[j+2],s[j+3]}]++;}
 vector<Window>w;vector<vector<int>> adj(n);vector<int> freq(n);for(auto&[a,c]:counts){int id=w.size();w.push_back({a,c});set<int> u(a.begin(),a.end());for(int x:u)adj[x].push_back(id);for(int x:a)freq[x]+=c;}
 if(w.empty())return 6;
 mt19937 rng(seed);uniform_real_distribution<double>u(0,1);vector<int>k(max(n,26)),bestk;vector<float>curr(w.size());vector<int>mark(w.size(),-1),affected;int tick=0;double global=-1e100;long long evals=0,updates=0;
 auto val=[&](int i){auto a=w[i].a;return lm[((k[a[0]]*26+k[a[1]])*26+k[a[2]])*26+k[a[3]]]*w[i].count;};
 auto penalty=[&](){array<int,26>c{},f{};for(int i=0;i<n;i++){c[k[i]]++;f[k[i]]+=rawfreq[i];}double p=0;for(int j=0;j<26;j++){if(homo)p+=.65*c[j]*(c[j]-1)/2.;if(f[j])p+=1.25*f[j]*log((double(f[j])/nch)/prior[j]);}return p;};
 for(int r=0;r<restarts;r++){
  if(!homo){iota(k.begin(),k.end(),0);shuffle(k.begin(),k.end(),rng);}else{for(int i=0;i<n;i++)k[i]=rng()%26; if(r%3==1&&!bestk.empty()){k=bestk;for(int j=0;j<max(2,n/5);j++)k[rng()%n]=rng()%26;}else if(r%3==2){vector<int>ids(n);iota(ids.begin(),ids.end(),0);sort(ids.begin(),ids.end(),[&](int a,int b){return freq[a]>freq[b];});string rank="ETAIONSRULDMCPVQFBGHJXYZKW";for(int i=0;i<n;i++)k[ids[i]]=rank[i%26]-'A';}}
  double score=-penalty();for(int i=0;i<(int)w.size();i++){curr[i]=val(i);score+=curr[i];}double oldpen=penalty();
  auto record=[&](){if(score>global){global=score;bestk=k;}};record();
  for(int step=0;step<steps;step++){
   int a=rng()%n,b=rng()%(homo?n:26);bool change=homo&&(u(rng)<.65);int av=k[a],bv=k[b];if(change){bv=rng()%26;if(av==bv)continue;k[a]=bv;}else{if(a==b||av==bv)continue;swap(k[a],k[b]);}
   ++tick;affected.clear();auto collect=[&](int x){if(x<n)for(int j:adj[x])if(mark[j]!=tick){mark[j]=tick;affected.push_back(j);}};collect(a);if(!change)collect(b);
   double newpen=penalty(),delta=oldpen-newpen;for(int j:affected)delta+=val(j)-curr[j];evals++;updates+=affected.size();
   double frac=double(step)/steps;double heat=0.12+9.*pow(1-frac,2.0);
   if(delta>=0||u(rng)<exp(delta/heat)){score+=delta;oldpen=newpen;for(int j:affected)curr[j]=val(j);record();}else{if(change)k[a]=av;else swap(k[a],k[b]);}
  }
 }
 cout.precision(12);cout<<global<<' '<<evals<<' '<<updates<<' '<<w.size()<<' '<<nch<<'\n';for(int i=0;i<n;i++)cout<<char('A'+bestk[i]);cout<<'\n';
}
```

### `experiments/chatgpt_mix22_bench.py`

```python
"""Chronological benchmark for distinct mechanisms. Frozen search classes and thresholds.
The catalogue literals are controls, not used to fit the LM; training message
ciphertext only for periodic search, known aligned pairs for segmentation.
"""
from pathlib import Path
import sys,json,re,hashlib,random,collections,math,itertools
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes'; sys.path.insert(0,str(E/'mix22_engine'))
from engine import *
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
meta=R/'Audit/donnees/annonces.jsonl'; catalogue=P/'preuves/lectures.jsonl'; records=[r for r in map(json.loads,catalogue.open()) if r['niveau']=='confirme']; groups=defaultdict(list)
for r in records:groups[r['cle']].append(r)
for v in groups.values():v.sort(key=lambda r:r['image'])
exclude={r['image'] for k in ('25-alterne-2','35','R-1879','numerique-miroir','4747') for r in groups[k]}
train=[r['texte_clair'] for r in map(json.loads,meta.open()) if r.get('texte_clair') and r['image'] not in exclude and not re.search('Jane|OPQ|LINETTE|Souci|18750923-5|19000625|19000715',r['image'],re.I)]
lm=LM(train);rng=random.Random(2201)
# Freeze criteria BEFORE inspecting test output: exact literal match on all
# known test positions for controls; no new decryption without independent
# coherent literal. Relative linguistic rank and null rank diagnostic only.
orders=('identity','reverse','evenodd','interleave','pairs'); modes=('periodic','progressive')
def enc(s,abc):return [abc.index(c) for c in letters(re.sub(r'⟦[^⟧]*⟧','',s)) if c in abc]
def evaluate(k,abc):
 a=groups[k]; tr=a[:1]; te=a[1:]; trseq=[enc(x['chiffre'],abc) for x in tr];res=periodic_search(trseq,lm,abc,orders,modes);best=res['top'][0]
 def project(x,b):return periodic_decode(enc(x['chiffre'],abc),abc,b['shifts'],b['mode'],b['route'])
 tests=[]
 for x in te:
  t=project(x,best); expected=letters(x['clair_litteral']); # clear bracketed numerals discarded by letters()
  null=[]
  for i in range(32):
   sh=list(best['shifts']);j=i%2;sh[j]=(sh[j]+1+rng.randrange(len(abc)-1))%len(abc);null.append(lm.score(periodic_decode(enc(x['chiffre'],abc),abc,sh,best['mode'],best['route'])))
  tests.append({'image':x['image'],'literal':t,'expected':expected,'exact':t==expected,'n':len(t),'score':lm.score(t),'perturbed_scores':null,'null_at_or_above':sum(v>=lm.score(t) for v in null)})
 return {'train':[x['image'] for x in tr],'search':res,'tests':tests}
periodic={k:evaluate(k,ABC if k=='35' else ABC.replace('W','')) for k in ('35','25-alterne-2')}
# Explicit unrelated negative: transfer 35's fitted key to 25 and vice versa.
neg=[]
for src,dst in [('35','25-alterne-2'),('25-alterne-2','35')]:
 b=periodic[src]['search']['top'][0];abc=ABC if src=='35' else ABC.replace('W','')
 for x in groups[dst][1:]:
  s=periodic_decode(enc(x['chiffre'],abc),abc,b['shifts'],b['mode'],b['route']);neg.append({'source':src,'image':x['image'],'projection':s,'score':lm.score(s),'exact':s==letters(x['clair_litteral'])})
# Numeric target: modulo alphabet is an explicit assumption, no silently
# discarded symbols. Use distinct same-signature dates, not combined fitting.
num=lambda s:list(map(int,re.findall(r'\d+',s)))
targets={'OPQ':(num('20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2'),num('19.24.7.4.2.7.8 / 19.5.8.2 / 6.13.7.3.6.1')),'LINETTE':(num('19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16'),[]),'5-Souci':(num('1.0.4.7 / 11.4.0.7 / 13.1.9.24.0.1.24.7 / 1.20.0.7 / 5.3.7 / 7.9.17.3.7.1.8 / 24.3.9.1 / 57.1 / 28 / 8.4.7.2.1'),num('24.3.9.1 / 5.3.7 / 11.57.1.5.7.1.0 / 11.4.0 / 6.13.1.0'))}
numres={}
for name,(a,b) in targets.items():
 out={}
 for abc in (ABC,ABC.replace('W','')):
  result=periodic_search([a],lm,abc,orders,modes)
  for v in result['top']:v['holdout']=periodic_decode(b,abc,v['shifts'],v['mode'],v['route']) if b else None;v['holdout_score']=lm.score(v['holdout']) if b else None
  out[str(len(abc))]=result
 numres[name]=out
# Variable-length numeric token recovery on confirmed R-1879. Select whole
# ads with exact group/word alignment and no editorial or clear-text brackets.
# Freeze chronological split among eligible ads; no decoding target known key.
valid=[]
for r in groups['R-1879']:
 c=r['chiffre'];p=r['clair_litteral']
 if any(x in c+p for x in '⟦⟧⟨⟩'):continue
 a=re.findall(r'[0-9hx]+',c.lower());b=words(p)
 if len(a)==len(b) and all(1<=len(t)<=3*len(w) and len(t)>=len(w) for t,w in zip(a,b)):valid.append((r['image'],list(zip(a,b))))
cut=len(valid)//2; a=valid[:cut];b=valid[cut:]; fit=learn_segments([p for _,ps in a for p in ps],maxlen=3,width=256,node_limit=180000)
seg={'train':[x[0] for x in a],'test':[x[0] for x in b],'fit':fit,'test_predictions':[]}
if fit['keys'] and len(fit['processed'])==sum(len(v) for _,v in a):
 # choose most compact key and deterministic tie-break on fit only
 k=fit['keys'][0];seg['selected_key']=k
 for im,pairs in b:
  for c,w in pairs:
   q=segment_decode(c,k,lm,64);res=q['paths'];seg['test_predictions'].append({'image':im,'cipher':c,'expected':w,'top':res[:3],'exact_top':bool(res and res[0]['text']==w),'exact_in_beam':any(t['text']==w for t in res),'nodes':q['nodes']})
# Jane positive and 32 key perturbations: no new exhaustive search; score
# complete observed positions only, preserve unknown 1925.
j=json.loads((E/'chatgpt_mix20_jane.json').read_text());K={int(n):c for n,c in j['model'].items()};jtests={}
for d,s in j['transcriptions'].items():
 ns=num(s);plain=''.join(K.get(n,'?') for n in ns);null=[]
 for i in range(32):
  keys=sorted(set(ns)&K.keys());x,y=rng.sample(keys,2);k=dict(K);k[x],k[y]=k[y],k[x];q=''.join(k.get(n,'?') for n in ns);null.append({'swaps':[x,y],'changed':q!=plain,'score':lm.score(q)})
 jtests[d]={'score':lm.score(plain),'literal':plain,'null':null,'changed_at_or_above':sum(z['changed'] and z['score']>=lm.score(plain) for z in null)}
print(json.dumps({'sources':{str(p.relative_to(R)):sha(p) for p in (meta,catalogue)},'training_docs':len(lm.docs),'periodic_controls':periodic,'unrelated_negatives':neg,'numeric_targets':numres,'variable_length_control':seg,'jane_perturbations':jtests,'criteria':'Exact catalogue literal on heldout controls; target score only ranks models, no promotion without independent coherent plaintext. Fixed 5 routes, two modes and two alphabets. Perturbations not p-values. Catalogue controls retrospectively selected; family type known.','limits':'The search only covers period two and linear progressive shifts (and five routes). Segmentation learns from known plaintext and may be non-prefix-free; beam cap can lose correct states. Timing measured separately.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix22_structure.py`

```python
"""Frozen chronological token grammar and cross-family transfer.
No semantic word assignments. Nulls retain each message's symbol histogram.
"""
from pathlib import Path
import sys,json,re,hashlib,csv,random,collections,itertools
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes/preuves';sys.path.insert(0,str(E/'mix22_engine'));from engine import transfer_grammar
from codex_m1_contraintes import charger
rng=random.Random(2202)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
 a=list(csv.DictReader(p.open(),delimiter='\t'))
 for r in a:
  im=r['image'];assert sha(R/'01_Cryptogrammes'/im[:4]/(im+'.jpg'))==r['sha256']
 return a
m=load(P/'mig-bma-numeros.tsv');v=load(P/'v-corps.tsv');mm=charger()
# Preserve slash separation in MIG; each printed digit block a token. Rare
# numbers are retained, unlike the previous reduced 1/5/9 run-order test.
mig={f:[] for f in ('MIG','BMA')}
for r in m:
 f=r['image'].rsplit('-',1)[1]
 for s in r['groupes'].split('/'):
  t=re.findall(r'\d+',s)
  if t:mig[f].append((r['image'],t))
# M1: distinguish complete alpha-numeric tokens and literal word classes, no
# removal of internal code tokens. Terminal signature excluded explicitly.
m1={f:[] for f in ('B4','M9')}
for im,s in mm:
 s=re.sub(r'\bM\s*(?:1|\[I/1\])[,\.\s]*$','',s,flags=re.I)
 s=re.sub(r'\b([A-Za-z])\s+(\d)\b',r'\1\2',s);t=[]
 for w in re.findall(r'[A-Za-zÀ-ÿ]+\d+|[A-Za-zÀ-ÿ]+|\d+',s.lower()):
  if re.fullmatch('[a-z]\\d',w):t.append(w)
  elif w.isdigit():t.append('<NUM>')
  else:t.append('<TXT>')
 if t:m1[im.rsplit('-',1)[1]].append((im,t))
# V: whole code-word surface form with a fixed set of clear anchors; not
# row/column semantics. BODI absent from verified 55 source images.
vrows=[]; clear=set('de et a av en un une que tu pour pr sur avec mais merci cher cheri touj att'.split())
for r in v:
 t=[w if w in clear else 'C:'+w for w in re.findall('[a-z]+',r['chiffre'].lower())]
 if t:vrows.append((r['image'],t))
def shuf(s):a=list(s);rng.shuffle(a);return a
def experiment(a,b):
 a=sorted(a);b=sorted(b);tr=[s for _,s in a];te=[s for _,s in b];out=transfer_grammar(tr,te,alpha=8.,order=2)
 # Perturb training order (histogram and lengths fixed), not heldout tokens.
 # No choice of model based on null results; 19 descriptive controls.
 null=[]
 for _ in range(19):
  q=transfer_grammar([shuf(s) for s in tr],te,alpha=8.,order=2);null.append({'nats':q['nats'],'known_codes':q['strata']['known_codes']['nats']})
 out['null']=null;out['null_ge_bigram']=sum(x['nats'][1]>=out['nats'][1] for x in null);out['null_ge_trigram']=sum(x['nats'][2]>=out['nats'][2] for x in null);out['null_ge_known_bigram']=sum(x['known_codes'][1]>=out['strata']['known_codes']['nats'][1] for x in null);out['null_ge_known_trigram']=sum(x['known_codes'][2]>=out['strata']['known_codes']['nats'][2] for x in null);out['train_ids']=sorted(set(i for i,s in a));out['test_ids']=sorted(set(i for i,s in b));return out
res={'MIG_to_BMA':experiment(mig['MIG'],mig['BMA']),'B4_to_M9':experiment(m1['B4'],m1['M9']),'V_chronological':experiment(vrows[:40],vrows[40:])}
print(json.dumps({'sources':{str(p):sha(p) for p in (P/'mig-bma-numeros.tsv',P/'v-corps.tsv',E/'codex_m1_transcriptions.tsv')},'experiments':res,'limit':'Tests structural next-token predictive transfer only. Unseen types collapse to ?. Nulls descriptive and conditional; families and source transcripts known. No plaintext or key recovered. Not independent correspondents for V.'},ensure_ascii=False,sort_keys=True,indent=2))
```

### `experiments/chatgpt_mix22_anneal.py`

```python
"""Incremental free substitution and homophone search, on real controls.
Train only on ciphertext. Literal references are loaded for evaluation only.
One bounded native process at a time; model and seed fixed in advance.
"""
from pathlib import Path
import sys,json,re,hashlib,collections,math,random,array,tempfile,subprocess
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes';sys.path.insert(0,str(E/'mix22_engine'));from engine import *
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
cat=P/'preuves/lectures.jsonl';meta=R/'Audit/donnees/annonces.jsonl'; records=[r for r in map(json.loads,cat.open()) if r['niveau']=='confirme'];classes=('42bis','VTA-1877','B-correspondance','LC15','KP');exclude={r['image'] for r in records if r['cle'] in classes}; docs=sorted(set(letters(r['texte_clair']) for r in map(json.loads,meta.open()) if r.get('texte_clair') and r['image'] not in exclude and not re.search('Jane|OPQ|LINETTE|Souci|18750923-5|19000625|19000715',r['image'],re.I)));docs=[s for s in docs if len(s)>=20];
# Smoothed log joint quadrigrams, bounded dense float32 table, no target text.
c=Counter(s[i:i+4] for s in docs for i in range(len(s)-3));q=array.array('f',[math.log(.15)])*(26**4)
for g,v in c.items():
 idx=0
 for ch in g:idx=idx*26+ord(ch)-65
 q[idx]=math.log(v+.15)

def aligned(k):
 out=[]
 for r in sorted([a for a in records if a['cle']==k],key=lambda a:a['image']):
  if any(t in r['chiffre']+r['clair_litteral'] for t in '⟦⟧⟨⟩'):continue
  cs=re.findall(r'[a-z0-9+]',r['chiffre'].lower());ps=letters(r['clair_litteral'])
  if len(cs)!=len(ps):continue
  d=defaultdict(set)
  for a,b in zip(cs,ps):d[a].add(b)
  if any(len(v)>1 for v in d.values()):continue
  out.append((r['image'],cs,ps))
 return out
# Split by ads, not characters: known same-key controls, not independent correspondents.
# For KP use only a single ad as a known calibration without heldout.
cases={}
for name,cut,nt in [('42bis',12,10),('VTA-1877',6,5),('B-correspondance',5,5),('LC15',3,2),('KP',1,0)]:
 a=aligned(name);cases[name]=(a[:cut],a[cut:cut+nt])
# Numeric unresolved: actual printed groups from previous facsimile review.
ng=lambda s:re.findall(r'\d+',s)
cases['OPQ']=([('18770412-OPQ',ng('20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2'),None)],[('18771006-OPQ',ng('19.24.7.4.2.7.8 / 19.5.8.2 / 6.13.7.3.6.1'),None)])
cases['LINETTE']=([('18821010-LINETTE',ng('19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16'),None)],[])
j=json.loads((E/'chatgpt_mix20_jane.json').read_text());cases['Jane']=([('18860908',ng(j['transcriptions']['18860908']),None)],[('18860906',ng(j['transcriptions']['18860906']),None)])
# Evaluate literal on known reference, keeping unknown test symbols unknown.
def evaluate(rows,k):
 out=[]
 for im,cs,ps in rows:
  lit=''.join(k.get(x,'?') for x in cs);out.append({'image':im,'literal':lit,'expected':ps,'n':len(cs),'covered':sum(x in k for x in cs),'correct':sum(a==b for a,b in zip(lit,ps)) if ps is not None else None,'exact':lit==ps if ps is not None else None})
 return out
out={};rng=random.Random(2203)
with tempfile.TemporaryDirectory(prefix='figaro22-') as tmp:
 d=Path(tmp);binary=d/'anneal'; model=d/'q.bin';model.write_bytes(q.tobytes());subprocess.run(['c++','-O3','-std=c++17',str(E/'mix22_engine/anneal.cpp'),'-o',str(binary)],check=True)
 for name,(tr,te) in cases.items():
  symbols=sorted({x for _,s,_ in tr for x in s});ix={v:i for i,v in enumerate(symbols)};raw='\n'.join(str(len(s))+' '+' '.join(str(ix[x]) for x in s) for _,s,_ in tr)+'\n';results={}
  for homo in (False,True):
   if len(symbols)>26 and not homo:continue
   r=subprocess.run([str(binary),str(model),str(len(symbols)),'24','18000',str(int(homo)),'2203'],input=raw,text=True,capture_output=True,check=True);lines=r.stdout.splitlines();s,n,updates,w,nch=lines[0].split();k=dict(zip(symbols,lines[1]));train=evaluate(tr,k);test=evaluate(te,k)
   # Key swaps of the same symbol domain, heldout score only diagnostic.
   results['homophonic' if homo else 'injective']={'score':float(s),'moves':int(n),'window_updates':int(updates),'distinct_windows':int(w),'train_chars':int(nch),'key':k,'train':train,'test':test,'train_correct':sum(t['correct'] or 0 for t in train) if tr[0][2] is not None else None,'test_correct':sum(t['correct'] or 0 for t in test) if te and te[0][2] is not None else None}
  out[name]={'train_ids':[r[0] for r in tr],'test_ids':[r[0] for r in te],'symbols':len(symbols),'models':results}
print(json.dumps({'source_sha256':{'metadata':sha(meta),'catalogue':sha(cat),'optimizer':sha(E/'mix22_engine/anneal.cpp')},'language_docs':len(docs),'quadgram_types':len(c),'model_sha256':hashlib.sha256(q.tobytes()).hexdigest(),'budget':'24 restarts x 18000 steps per model, fixed seed 2203; incremental exact change in quadgram objective, mild homophone pair penalty 0.65','cases':out,'limits':'Heuristic search not exhaustive. Model based on mixed-language historical metadata, not neural language model. Known controls retrospectively selected for aligned literal. Heldout ads same correspondence; no candidate promoted from statistical score alone.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix22_anneal_v2.py`

```python
"""Incremental free substitution and homophone search, on real controls.
Train only on ciphertext. Literal references are loaded for evaluation only.
One bounded native process at a time; model and seed fixed in advance.
"""
from pathlib import Path
import sys,json,re,hashlib,collections,math,random,array,tempfile,subprocess
E=Path(__file__).resolve().parent; R=E.parents[1]/'Figaro'; P=R/'07_Decouvertes';sys.path.insert(0,str(E/'mix22_engine'));from engine import *
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
cat=P/'preuves/lectures.jsonl';meta=R/'Audit/donnees/annonces.jsonl'; records=[r for r in map(json.loads,cat.open()) if r['niveau']=='confirme'];classes=('42bis','VTA-1877','B-correspondance','LC15','KP');exclude={r['image'] for r in records if r['cle'] in classes}; docs=sorted(set(letters(r['texte_clair']) for r in map(json.loads,meta.open()) if r.get('texte_clair') and r['image'] not in exclude and not re.search('Jane|OPQ|LINETTE|Souci|18750923-5|19000625|19000715',r['image'],re.I)));docs=[s for s in docs if len(s)>=20];
# Normalized conditional backoff model. Separate unigram prior for the
# empirical plaintext distribution, preventing homophone collapse.
counts=[Counter(s[i:i+n] for s in docs for i in range(len(s)-n+1)) for n in range(1,5)]
c=counts[3];totals=[Counter() for _ in range(4)]
for i in range(1,4):
 for g,v in counts[i].items():totals[i][g[:-1]]+=v
prior=[(counts[0][ch]+1)/(sum(counts[0].values())+26) for ch in ABC]
probs={ch:prior[i] for i,ch in enumerate(ABC)}
for n in range(2,5):
 new={}
 for t in itertools.product(ABC,repeat=n):
  g=''.join(t);new[g]=(counts[n-1][g]+8*probs[g[1:]])/(totals[n-1][g[:-1]]+8)
 probs=new
q=array.array('f',(math.log(probs[''.join(t)]) for t in itertools.product(ABC,repeat=4)));q.extend(prior)

def aligned(k):
 out=[]
 for r in sorted([a for a in records if a['cle']==k],key=lambda a:a['image']):
  if any(t in r['chiffre']+r['clair_litteral'] for t in '⟦⟧⟨⟩'):continue
  cs=re.findall(r'[a-z0-9+]',r['chiffre'].lower());ps=letters(r['clair_litteral'])
  if len(cs)!=len(ps):continue
  d=defaultdict(set)
  for a,b in zip(cs,ps):d[a].add(b)
  if any(len(v)>1 for v in d.values()):continue
  out.append((r['image'],cs,ps))
 return out
# Split by ads, not characters: known same-key controls, not independent correspondents.
# For KP use only a single ad as a known calibration without heldout.
cases={}
for name,cut,nt in [('42bis',12,10),('VTA-1877',6,5),('B-correspondance',5,5),('LC15',3,2),('KP',1,0)]:
 a=aligned(name);cases[name]=(a[:cut],a[cut:cut+nt])
# Numeric unresolved: actual printed groups from previous facsimile review.
ng=lambda s:re.findall(r'\d+',s)
cases['OPQ']=([('18770412-OPQ',ng('20.7.3.5.2.1 / 15.2.14.20.2 / 3.2.8.6.3.7.1.2.24 / 20.7.14 / 12.7.14.8 / 7.9 / 20.7.3.2'),None)],[('18771006-OPQ',ng('19.24.7.4.2.7.8 / 19.5.8.2 / 6.13.7.3.6.1'),None)])
cases['LINETTE']=([('18821010-LINETTE',ng('19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16'),None)],[])
j=json.loads((E/'chatgpt_mix20_jane.json').read_text());cases['Jane']=([('18860908',ng(j['transcriptions']['18860908']),None)],[('18860906',ng(j['transcriptions']['18860906']),None)])
# Evaluate literal on known reference, keeping unknown test symbols unknown.
def evaluate(rows,k):
 out=[]
 for im,cs,ps in rows:
  lit=''.join(k.get(x,'?') for x in cs);out.append({'image':im,'literal':lit,'expected':ps,'n':len(cs),'covered':sum(x in k for x in cs),'correct':sum(a==b for a,b in zip(lit,ps)) if ps is not None else None,'exact':lit==ps if ps is not None else None})
 return out
out={};rng=random.Random(2203)
with tempfile.TemporaryDirectory(prefix='figaro22-') as tmp:
 d=Path(tmp);binary=d/'anneal'; model=d/'q.bin';model.write_bytes(q.tobytes());subprocess.run(['c++','-O3','-std=c++17',str(E/'mix22_engine/anneal_v2.cpp'),'-o',str(binary)],check=True)
 for name,(tr,te) in cases.items():
  symbols=sorted({x for _,s,_ in tr for x in s});ix={v:i for i,v in enumerate(symbols)};raw='\n'.join(str(len(s))+' '+' '.join(str(ix[x]) for x in s) for _,s,_ in tr)+'\n';results={}
  for homo in (False,True):
   if len(symbols)>26 and not homo:continue
   r=subprocess.run([str(binary),str(model),str(len(symbols)),'24','18000',str(int(homo)),'2203'],input=raw,text=True,capture_output=True,check=True);lines=r.stdout.splitlines();s,n,updates,w,nch=lines[0].split();k=dict(zip(symbols,lines[1]));train=evaluate(tr,k);test=evaluate(te,k)
   # Key swaps of the same symbol domain, heldout score only diagnostic.
   results['homophonic' if homo else 'injective']={'score':float(s),'moves':int(n),'window_updates':int(updates),'distinct_windows':int(w),'train_chars':int(nch),'key':k,'train':train,'test':test,'train_correct':sum(t['correct'] or 0 for t in train) if tr[0][2] is not None else None,'test_correct':sum(t['correct'] or 0 for t in test) if te and te[0][2] is not None else None}
  out[name]={'train_ids':[r[0] for r in tr],'test_ids':[r[0] for r in te],'symbols':len(symbols),'models':results}
print(json.dumps({'source_sha256':{'metadata':sha(meta),'catalogue':sha(cat),'optimizer':sha(E/'mix22_engine/anneal_v2.cpp')},'language_docs':len(docs),'quadgram_types':len(c),'model_sha256':hashlib.sha256(q.tobytes()).hexdigest(),'budget':'24 restarts x 18000 steps per model, fixed seed 2203; normalized conditional quadgrams, homophone pair penalty 0.65, unigram KL penalty 1.25*N; same search budget','cases':out,'limits':'Heuristic search not exhaustive. Model based on mixed-language historical metadata, not neural language model. Known controls retrospectively selected for aligned literal. Heldout ads same correspondence; no candidate promoted from statistical score alone.'},ensure_ascii=False,indent=2,sort_keys=True))
```

### `experiments/chatgpt_mix22_open_set.py`

```python
"""Open-set predictions: retain unknown glyphs rather than guessing their values.
Separate Portuguese contextual ranking from cryptographic evidence; reuse Landais entries.
"""
from pathlib import Path
import sys,json,re,hashlib,collections,math,itertools,xml.etree.ElementTree as ET
E=Path(__file__).resolve().parent;R=E.parents[1]/'Figaro';sys.path.insert(0,str(E/'mix22_engine'));from engine import normalize,words,letters

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# R: learn token shape solely from the previously frozen training key.
s=json.loads((E/'chatgpt_mix22_bench.json').read_text())['variable_length_control'];K=s['selected_key']; assert all(re.fullmatch(r'0*[1-9]',k) for k in K)
# Unique zero-prefix parse, unknown letters and digit tokens not imputed.
partial=[]
for t in s['test_predictions']:
 c=t['cipher']; toks=re.findall(r'0*[1-9]|[a-z]|0+',c);assert ''.join(toks)==c
 d=''.join(K.get(k,'?') for k in toks);p=t['expected'];partial.append({'image':t['image'],'cipher':c,'tokens':toks,'literal':d,'expected':p,'unknown':d.count('?'),'aligned':len(d)==len(p),'known_correct':sum(a==b for a,b in zip(d,p) if a!='?') if len(d)==len(p) else None,'known_wrong':sum(a!=b for a,b in zip(d,p) if a!='?') if len(d)==len(p) else None})
# Portuguese: per-document smoothed word bigram likelihood. Frozen 11 values,
# all injective completions for 21/23; never promote the best guess.
p=E/'codex_numbers_1900/result.json';key={int(k):v for k,v in json.loads(p.read_text())['june_key'].items()};H=((23,9,4,7),(1,7,10,17,7),(7,5,7,2,21,7),(2,8),(5,7,17,4,2));unused=sorted(set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')-set(key.values()));hyp=[]
for a,b in itertools.permutations(unused,2):
 k=key|{21:a,23:b};hyp.append({'21':a,'23':b,'words':[''.join(k[n] for n in g) for g in H]})
source=E/'mix18_portuguese';docs=[]
for f in sorted(source.glob('POR*.xml')):
 body=ET.parse(f).find('.//{http://www.tei-c.org/ns/1.0}body');w=words(' '.join(body.itertext()));u=collections.Counter(w);bi=collections.Counter(zip(w,w[1:]));tot=collections.Counter(w[:-1]);n=len(w);V=len(u)+1
 def score(s):
  ret=math.log((u[s[0]]+.1)/(n+.1*V))
  for a,b in zip(s,s[1:]):
   prior=(u[b]+.1)/(n+.1*V);ret+=math.log((bi[a,b]+8*prior)/(tot[a]+8))
  return ret
 ranks=sorted([(score(h['words']),h['21'],h['23'],h['words']) for h in hyp],key=lambda t:(-t[0],t[1],t[2]));docs.append({'file':f.name,'sha256':sha(f),'words':n,'top10':ranks[:10],'comparison':{b:{'rank':next(i+1 for i,t in enumerate(ranks) if t[1:3]==('H',b)),'score':next(t[0] for t in ranks if t[1:3]==('H',b)),'word_count':u[b+'EIA'],'bigram_count':bi[b+'EIA','CARTA']} for b in ('L','V','F','P')}})
# Landais: evaluate what lexical intervals alone can predict on existing entries.
# Mask every fifth internal rank; known adjacent ranks only, no unknown entry
# reconstruction. Candidate bank = other physical entries (a lower bound on
# possible words, not complete dictionary); target itself excluded from bank.
f=E/'chatgpt_key15_landais_key.json';d=json.loads(f.read_text());cols=collections.defaultdict(dict)
for coord,values in d['entries'].items():
 m=re.fullmatch(r'(\d+[.a])(\d+)',coord);assert len(values)==1;word=next(iter(values));cols[m[1]][int(m[2])]=word
intervals=[]
for col,rr in sorted(cols.items()):
 for rank,w in sorted(rr.items()):
  if rank%5 or rank-1 not in rr or rank+1 not in rr:continue
  # Orthographic ordering can fail for lexicographic conventions, duplicate
  # headwords and definitions; preserve exceptions. No rank inference from
  # the unknown's word. Check observed ordering only as necessary condition.
  a,b,z=map(letters,(rr[rank-1],rr[rank+1],w));intervals.append({'coord':col+str(rank),'lower':rr[rank-1],'upper':rr[rank+1],'masked':w,'between':a<=z<=b,'strict_between':a<z<b})
print(json.dumps({'R_open_set':{'input_sha256':sha(E/'chatgpt_mix22_bench.json'),'key_size':len(K),'predictions':partial},'NUM1900':{'codex_source_sha256':sha(p),'completion_count':len(hyp),'documents':docs,'limits':'Contextual likelihood on novels only; no key confirmation. 15 and damaged first numeral unresolved; no new Matin witness.'},'Landais':{'source_sha256':sha(f),'coordinates':d['coordinates'],'columns':d['columns'],'masked':len(intervals),'within':sum(x['between'] for x in intervals),'strict_within':sum(x['strict_between'] for x in intervals),'exceptions':[x for x in intervals if not x['between']],'limits':'Only tests local alphabetic monotonicity on observed prefixes. No new coordinate assignments, no intercalary tests.'}},ensure_ascii=False,indent=2,sort_keys=True))
```
