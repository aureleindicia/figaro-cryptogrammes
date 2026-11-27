# Complément MIX25 — compilation incrémentale, blocs de reprise et série 38

27 novembre 2026. Tête initiale a8ea1f899a995d5571e0853ecc1c0df3190cee0c vérifiée. MIX25-BENCH et MIX25-FAMILIES restent réservées à ChatGPT et ouvertes; NUM1900-MATIN et KEY15-BOOK à Codex, momentanément absent. Aucune nouvelle sollicitation, réassignation ou reprise des tâches terminées. AGENTS/ETAT, compilation et recherche reprenable relus sans rejouer 021–025. Dernière mesure humaine actualisée de 37,6 à 33 °C par l'utilisateur; ce n'est pas une surveillance automatique. PAUSE intensive présente et capteur natif 0 octet au contrôle de reprise; aucun calcul intensif ni auxiliaire lancé. Aucun changement de catalogue: 295 confirmations de référence.

## 1. Architecture intégrée

- chatgpt_mix25d_lm.py: Compiler compte les n-grammes par morceaux bornés, en conservant le document actif, le curseur, les empreintes des textes normalisés distincts, les IDs, le nombre de signes et les références des deltas de comptage. Le contexte précédent est repris dans le même document, jamais entre documents. L'ordre des documents, le filtrage de l'alphabet, la déduplication et la formule de lissage restent ceux de HistoricalLM. Une compilation incomplète ne peut pas produire un modèle utilisable. Empreinte de la source/configuration dans le checkpoint, refus de réutilisation avec une autre source.
- chatgpt_mix25d_store.py: blocs adressés par SHA256 du JSON canonique, taille maximale explicite (1 Mio par défaut), lecture bornée et vérification d'intégrité. Écritures par fichier temporaire, fsync, remplacement atomique et verrou de publication partagé non bloquant. Les blocs existants sont vérifiés et réutilisés, pas écrasés par les writers coopératifs. Un bloc orphelin créé avant interruption est sans effet tant que le checkpoint ne le référence pas. Le pointeur de reprise contient sa propre empreinte, détecte une modification accidentelle du corps; il ne constitue pas une signature ni une protection contre un écrivain malveillant.
- CompactExact utilise le moteur exact 25c sans le modifier: les tables terminées sont stockées une fois sous références; les tables sont chargées à la demande (cache LRU de deux tables), la table partielle, la frontière, les scores, les bornes, les compteurs et le curseur restent dans l'état. Les budgets globaux et les statuts exhaustif/tronqué sont inchangés. Le codec peut emballer un ancien état version 1 du même moteur et de la même configuration, sans modifier l'original. Il n'autorise pas une migration automatique entre manifestes ou une extension silencieuse de budget; l'état de confiance doit être vérifié avant toute conversion réelle.
- chatgpt_mix25d_gateway.py: préparation explicite de la compilation et de la recherche, StrictScope et empreinte de l'archive VTA vérifiées. Manifestes liant données, domaines, code, configuration du compilateur et checkpoint de compilation terminé; refus d'IDs cibles en langue, duplication de ciphertext train/test et référence claire de test fournie au solveur. Les deux appels scheduled_batch utilisent l'ordonnanceur existant et ses contrôles coopératifs. Les inconnus des témoins restent inconnus. Le modèle conditionnel et les domaines sont identiques au contrôle 25c.

**Limites honnêtes:** le prototype conserve encore la liste d'entrée et ses empreintes en mémoire, normalise un document entier borné à la fois (65 536 caractères maximum), puis matérialise les deltas dans une table de comptage en mémoire à la fin. Les cibles sont bornées à 2 048 tokens, refus complet plutôt que troncature. Pas de compilation volumineuse, ni de fusion finale reprenable sur grand corpus. Le chargement de tables à la demande peut coûter des E/S supplémentaires; un grand bloc ou un grand pointeur peut encore être trop coûteux. Les gardes sont coopératives, pas des préemptions. Le verrou, fsync et remplacement doivent être validés sur le véritable stockage partagé avant activation. Aucune mesure de vitesse réelle sur grand corpus, aucun nouveau taux de faux positifs ou de déchiffrement établi.

## 2. Contrôle déterministe effectivement exécuté

Commande bornée: (ulimit -t 1; PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 5 python experiments/chatgpt_mix25d_test.py).

Premier essai: échec concret, module os de cet environnement sans os.link. Remplacement de la publication par hard-link par verrou non bloquant et os.replace; second essai réussi. Le répertoire utilisé est temporaire, pas une validation du stockage Android partagé. Aucune reprise d'une charge réelle.

Résultats sauvegardés dans chatgpt_mix25d_test.json:

- Compilation de 12 signes issus de deux documents distincts (troisième document duplicat après normalisation des accents). Neuf lots, reprise à partir d'un checkpoint persistant; compteurs, totaux de contexte et IDs strictement égaux à HistoricalLM classique, huit probabilités exactement égales. Modèle inachevé et autre source refusés, Valentin exclu, entrée préservée après interruption.
- Passerelle complète de substitution injective: trois meilleures clés et scores, 28 évaluations de table, 8 nœuds, 3 feuilles, 2 coupes, 32 consultations, 12 lots, résultat exhaustif dans le domaine déclaré. Tous les résultats égaux au solveur 25c. Témoin AB?C pour première clé, AC?B et AB?D pour suivantes, 3/4 signes couverts; aucune lettre inventée pour le signe non appris. Le test et son corpus sont synthétiques, pas un témoin historique indépendant.
- Conversion d'un état 25c avec table achevée (64 affectations d'une table à trois variables de quatre valeurs). Recherche poursuivie des deux côtés avec résultats strictement identiques, original non modifié. JSON canonique ancien 1 288 octets, pointeur scellé 410 octets, bloc immuable 1 053 octets. Diminution de la représentation réécrite de 878 octets (68,2 %), mais stockage cumulé pointeur+bloc 1 463 octets > ancien checkpoint unique; pas de promesse de gain disque, CPU ou RAM. Les futures sauvegardes peuvent réutiliser le bloc au lieu de le réécrire. Un pointeur modifié, un bloc absent, un bloc altéré et un dépassement de taille sont refusés; aucune reprise silencieuse à zéro. Cache et fichiers d'état à confiance locale, pas une protection absolue contre corruption simultanée ou coupure matérielle.
- CPU dernier test complet 0,143693 s, RSS maximal 24 132 KiB. Le premier échec est conservé dans ce rapport. Aucun calcul thermique sur capteur réel; les essais utilisent une horloge et des mesures fictives. Les mesures de la campagne 025 et 25b (602/790 facteurs, 5748→1168 consultations) restent des résultats distincts et ne sont pas extrapolées.

## 3. Série 38, quatre nouveaux fac-similés (octobre 1881)

Les métadonnées Müller contiennent six images exactement suffixées -38.jpg, les deux de septembre et ces quatre nouvelles:

- 13 octobre: https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811013-38.jpg
- 18 octobre: https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811018-38.jpg
- 23 octobre: https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811023-38.jpg
- 24 octobre: https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811024-38.jpg

Les six sont sans clair publié et absentes du catalogue; transcriptions manuelles et empreintes des images dans chatgpt_mix25d_series38.json. Aucun OCR. Les en-têtes des 30 septembre, 13, 18 et 23 octobre paraissent superposer un glyphe supérieur ressemblant à 7 au 3 inférieur; les 29 septembre et 24 octobre portent 38 simple. Il faut préserver cette distinction, ne pas certifier une identité de correspondant.

42 occurrences supplémentaires, 35 nouveaux groupes distincts, corpus total 65 occurrences/56 codes. Huit groupes répétés, dont sept entre dates:

| Code | Dates | Contrainte |
|---|---|---|
| 3686 | 29/09, 30/09, 18/10 | Précède Paris dans le dernier; valeur grammaticale indéterminée |
| 23267 | 30/09, 18/10 | Précédé exactement de j' dans les deux impressions |
| 24146 | 29/09, 23/10 | Suit Je le 23/10 |
| 2428 | 29/09, 24/10 | Suit p dans Ec. ici p 2428 p 1331 Paris |
| 2527 | 30/09, 18/10 | Suit alors le 18/10 |
| 36427 | 13/10, 18/10 | En tête des deux corps |
| 5141 | 30/09, 23/10 | Après enc. puis p |
| 13045 | 30/09 (deux fois) | Répétition interne |

Les recoupements entre en-têtes simples et apparemment superposés renforcent l'hypothèse d'un répertoire partagé (p. ex. 24146 et 3686), pas une preuve d'identité de personnes ni de clé transférable à un correspondant indépendant.

Le code 8338 ne figure toujours qu'une seule fois, dans « à 6 8338 pas 6207 ». HEURES demeure plausible mais non confirmé; une expression temporelle, une abréviation ou une autre unité reste possible. L'hypothèse d'élision littérale est renforcée pour 23267 (deux occurrences j'23267), et les nouvelles annonces donnent j'9005 et j'26352. Il s'agit d'une contrainte syntaxique reproductible, pas d'une lettre ou valeur attribuée.

**Discriminant nouveau, conditionnel:** si 8338=HEURES, si le code associe un seul mot français à un nombre et si l'ordre numérique des codes est alphabétique, alors les trois codes précédés de j' (9005, 23267, 26352, tous supérieurs à 8338) ne peuvent pas représenter AIME, ATTENDS, ESPÈRE ou d'autres mots sous A/E. Des formes à initiale I/O/U ou H muet convenable restent possibles; l'élision peut elle-même être une convention abrégée. De même, 3686 < 8338 impose une valeur antérieure à HEURES: QUITTE/SERAI ne conviendraient pas dans « et 3686 Paris », alors que À/DE restent possibles. Ce sont des conséquences de prémisses conjointes, aucune de ces prémisses n'est acquise. Une seule nouvelle valeur attestée en dehors de cet ordre pourrait départager ces hypothèses. Ne pas imposer l'ordre à un répertoire non alphabétique.

19/35 nouveaux codes sont hors finale 01–42, soit 31/56 avec septembre; 14/35 incompatibles avec A14 (rang 1..26 puis trois chiffres 1..549), soit 21/56 au total. Ces chiffres réfutent uniquement les formats directs, pas un livre générique. Les deux projections Landais à suffixe 3 inversé (gauche/droite) précédemment seules à produire des hits ont été testées **sur les 35 nouveaux codes uniquement**: gauche 23010 → 10.23 ADOUCIR dans « Je 21055 23010 26426 », droite aucun hit. C'est une entrée physique candidate mais isolée, pas de lecture ou attribution: ne pas sélectionner a posteriori une colonne différente pour chaque code. Les 1 345 coordonnées antérieures sont réemployées, pas reconstituées. CPU de ce contrôle 0,349304 s/RSS 22 036 KiB, y compris petite vérification métadonnées/catalogue. Aucun nouveau candidat fort ou confirmation.

## 4. Continuité et travaux explicitement non exécutés

Anglais 09/06/1881 et LB48 restent candidats en attente de revue; pas de nouvelle preuve de l→O, 1→U ou d'édition des glyphes, contre-exemples antérieurs conservés. Jane 229/230, 52 observées, 38 ancres,14 supplémentaires,28 absentes, 1925 non segmenté et troisième témoin requis. NUM1900: 11 valeurs Codex,23=L/V,21=H proposé,15 inconnu et chiffre détérioré, aucune lettre Matin retrouvée. A14, OPQ, Linette,5/Souci,MIG/BMA,M1,V/BODI,AIM, autres séries: acquis et protocoles conservés, pas de nouvel essai réfuté répété. VTA archive 19 et quarantaine Valentin restent exclues; les originales sont intactes. Aucune nouvelle preuve concernant les quatre auxiliaires en échec; pas de nouveau diagnostic ni tentative.

Prochaine intégration, non exécutée: geler un manifeste indépendant par correspondance, compiler les textes depuis un inventaire de documents individuels au lieu de charger un grand corpus; partitionner les deltas par ordre/préfixe avec fusion reprenable et sortie modèle durable, afin de ne pas rematérialiser tous les compteurs à chaque reprise; évaluer séparément coûts de fusion, consultations, lectures/écritures, stockage total, CPU/RSS et exactitude. Pour très grandes tables: subdiviser les blocs et la frontière, mesurer la taille d'un bloc avant commit et valider sur stockage partagé les fsync et verrous interprocessus; ne pas effacer d'orphelins avant inventaire des références. Vérifier provenance du manifeste et compatibilité de version avant migration réelle. Comparer les classements complets et témoins indépendants, pas des scores de fonctions différentes. Aucun benchmark réel ni lancement de ces travaux coûteux avant un capteur batterie réel, frais et renouvelable, une seule charge, seuils 40/40,5/39, basse priorité et pauses. Les 33 °C ponctuels ne lèvent pas PAUSE intensive. MIX25-BENCH et MIX25-FAMILIES restent ouvertes.

## Annexes reproductibles

### experiments/chatgpt_mix25d_store.py

````python
"""Immutable content-addressed checkpoint blocks.
Experimental: local temporary filesystem tested; Android shared storage not
validated. Old files are never deleted or overwritten. Orphans are harmless.
"""
import hashlib,json,os,tempfile,fcntl
from pathlib import Path
from collections import OrderedDict

def encode(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":")).encode()
def digest(raw):return hashlib.sha256(raw).hexdigest()

def seal(body):
    return {"body":body,"sha256":digest(encode(body))}

def unseal(envelope):
    body=envelope["body"]
    if digest(encode(body))!=envelope["sha256"]:raise ValueError("checkpoint integrity failure")
    return body

class Blocks:
    def __init__(self,root,max_bytes=1048576):
        self.root=Path(root);self.max_bytes=max_bytes
        if type(max_bytes) is not int or max_bytes<1:raise ValueError("invalid block cap")
    def path(self,h):
        if not isinstance(h,str) or len(h)!=64 or any(c not in "0123456789abcdef" for c in h):
            raise ValueError("invalid hash")
        return self.root/(h+".json")
    def get(self,h):
        p=self.path(h)
        with p.open("rb") as f:raw=f.read(self.max_bytes+1)
        if len(raw)>self.max_bytes or digest(raw)!=h:raise ValueError("invalid block integrity or size")
        return json.loads(raw)
    def put(self,obj):
        raw=encode(obj)
        if len(raw)>self.max_bytes:raise ValueError("block cap; no truncated commit")
        h=digest(raw);p=self.path(h)
        # This Python environment lacks os.link. Cooperating block writers
        # share a persistent lock inode; do not remove it. Noncooperating
        # writers are outside this guarantee. No blocking lock wait.
        with (self.root/".blocks.lock").open("a+b") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            if p.exists():
                if encode(self.get(h))!=raw:raise ValueError("existing block mismatch")
                return h
            fd,tmp=tempfile.mkstemp(prefix=".block-",dir=self.root)
            try:
                with os.fdopen(fd,"wb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
                os.replace(tmp,p)
                d=os.open(self.root,os.O_RDONLY)
                try:os.fsync(d)
                finally:os.close(d)
            finally:
                if os.path.exists(tmp):os.unlink(tmp)
        return h

class TableRefs:
    """Lazy completed tables; bounded read cache. Mutable tables are not
    exposed to the solver except by read-only convention."""
    def __init__(self,store,refs,guard,capacity=2):
        if type(capacity) is not int or capacity<1:raise ValueError("invalid cache capacity")
        self.store=store;self.refs=list(refs);self.guard=guard
        self.capacity=capacity;self.cache=OrderedDict()
    def __len__(self):return len(self.refs)
    def __getitem__(self,j):
        if j not in self.cache:
            self.guard();self.cache[j]=self.store.get(self.refs[j])
            if len(self.cache)>self.capacity:self.cache.popitem(last=False)
        self.cache.move_to_end(j);return self.cache[j]
    def append(self,table):
        self.guard();self.refs.append(self.store.put(table))
    def __deepcopy__(self,memo):
        # All published tables immutable; cache may be shared for this batch.
        other=TableRefs(self.store,self.refs,self.guard,self.capacity)
        other.cache=self.cache.copy()
        return other

class CompactExact:
    """Adapter for MIX25c exact state version 1. Pointer state is committed
    by the existing Scheduler only after its final thermal check.
    Missing/corrupt blocks stop the job; never silently restart.
    """
    def __init__(self,solver,store):
        self.solver=solver;self.store=store
    def initial(self):
        return self.pack_legacy(self.solver.initial(),lambda:None)
    def pack_legacy(self,cp,guard):
        if cp.get("version")!=1 or not isinstance(cp.get("tables"),list):
            raise ValueError("unsupported legacy checkpoint")
        if cp["factor"]!=len(cp["tables"]):raise ValueError("legacy table count mismatch")
        s=dict(cp);refs=[]
        for t in s.pop("tables"):
            guard();refs.append(self.store.put(t))
        return seal({"codec":1,"state":s,"table_refs":refs})
    def batch(self,cp,guard,units=16):
        guard()
        cp=unseal(cp)
        if cp.get("codec")!=1:raise ValueError("unsupported codec")
        state=dict(cp["state"])
        if state.get("version")!=1 or state["factor"]!=len(cp["table_refs"]):
            raise ValueError("inconsistent table references")
        state["tables"]=TableRefs(self.store,cp["table_refs"],guard)
        next_state,done=self.solver.batch(state,guard,units)
        refs=next_state.pop("tables").refs
        return seal({"codec":1,"state":next_state,"table_refs":refs}),done
    def result(self,cp):
        return self.solver.result(unseal(cp)["state"])
    def scheduled_batch(self,scheduler,job,manifest_sha,units=16):
        return scheduler.run_one(job,manifest_sha,self.initial(),lambda s,g:self.batch(s,g,units))
````

### experiments/chatgpt_mix25d_lm.py

````python
"""Incremental historical LM compiler, using immutable sparse count deltas.
One bounded document normalization, then character chunks. No live CLI.
Final materialization is still in memory; no large corpus tested.
"""
from collections import Counter
import math
from copy import deepcopy
from chatgpt_mix25_scope import canon
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25d_store import encode,digest,seal,unseal

class Compiler:
    def __init__(self,scope,rows,store,*,excluded_ids=(),alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                 order=3,alpha=8.,max_doc_chars=65536):
        if not isinstance(scope,StrictScope):raise ValueError("strict scope required")
        if not alphabet or len(set(alphabet))!=len(alphabet) or type(order) is not int or not 1<=order<=8 or not math.isfinite(alpha) or alpha<=0:
            raise ValueError("invalid model")
        if type(max_doc_chars) is not int or max_doc_chars<1:raise ValueError("invalid document cap")
        self.scope=scope;self.rows=deepcopy(rows);self.store=store
        self.excluded=frozenset(excluded_ids);self.alphabet=alphabet;self.order=order
        self.alpha=alpha;self.max_doc_chars=max_doc_chars
        self.source_id=digest(encode({"rows":self.rows,"excluded":sorted(self.excluded),
            "alphabet":alphabet,"order":order,"alpha":alpha,"max_doc_chars":max_doc_chars}))
    def initial(self):
        return seal({"version":1,"source_id":self.source_id,"doc":0,"offset":0,"active":None,"seen":[],"ids":[],
                "deltas":[],"characters":0,"finished":False})
    def batch(self,cp,guard,chars=64):
        if type(chars) is not int or chars<1:raise ValueError("invalid chunk")
        guard();s=deepcopy(unseal(cp))
        def finish(done=False):return seal(s),done
        if s.get("version")!=1 or s.get("source_id")!=self.source_id:raise ValueError("invalid compiler state or source")
        if s["finished"]:return finish(True)
        # At most one document selection or one chunk per batch. Duplicate
        # documents skipped using their exact normalized content hash.
        if s["active"] is None:
            if s["doc"]==len(self.rows):
                if not s["characters"]:raise ValueError("empty corpus")
                s["finished"]=True;return finish(True)
            r=self.rows[s["doc"]]
            if not r.get("image") or r["image"] in self.excluded or self.scope.blocked(r):
                raise ValueError("excluded document")
            raw=r["texte_clair"]
            if len(raw)>self.max_doc_chars:raise ValueError("document cap; no truncation")
            normalized="".join(c for c in canon(raw) if c in self.alphabet)
            guard()
            if not normalized:s["doc"]+=1;return finish()
            ref=digest(encode(normalized))
            if ref in s["seen"]:s["doc"]+=1;return finish()
            s["active"]=self.store.put(normalized);s["seen"].append(ref)
            s["ids"].append(r["image"]);s["offset"]=0
            return finish()
        text=self.store.get(s["active"])
        lo=s["offset"];hi=min(len(text),lo+chars)
        if not 0<=lo<hi:raise ValueError("invalid offset")
        counts=[Counter() for _ in range(self.order)]
        for i in range(lo,hi):
            guard()
            for n in range(1,min(self.order,i+1)+1):counts[n-1][text[i-n+1:i+1]]+=1
        guard();s["deltas"].append(self.store.put({"counts":[dict(c) for c in counts],"characters":hi-lo}))
        s["characters"]+=hi-lo;s["offset"]=hi
        if hi==len(text):s["doc"]+=1;s["offset"]=0;s["active"]=None
        return finish()
    def materialize(self,s,guard):
        guard();s=unseal(s)
        if s.get("version")!=1 or s.get("source_id")!=self.source_id:
            raise ValueError("compiler source mismatch")
        if not s["finished"] or s["doc"]!=len(self.rows) or s["active"] is not None:
            raise ValueError("incomplete model")
        # Reuse the exact historical probability implementation. Context
        # totals derived from ngram counts, including document boundaries.
        lm=HistoricalLM.__new__(HistoricalLM)
        lm.alphabet=self.alphabet;lm.order=self.order;lm.alpha=self.alpha
        lm.count=[Counter() for _ in range(self.order)]
        lm.total=[Counter() for _ in range(self.order)];lm.ids=list(s["ids"]);lm.characters=0
        for h in s["deltas"]:
            guard();d=self.store.get(h);lm.characters+=d["characters"]
            if len(d["counts"])!=self.order:raise ValueError("invalid delta")
            for n,c in enumerate(d["counts"]):
                for g,v in c.items():
                    if len(g)!=n+1 or type(v) is not int or v<1 or any(x not in self.alphabet for x in g):
                        raise ValueError("invalid count")
                    lm.count[n][g]+=v;lm.total[n][g[:-1]]+=v
        if lm.characters!=s["characters"] or sum(lm.count[0].values())!=lm.characters:
            raise ValueError("inconsistent compiled model")
        return lm
    def scheduled_batch(self,scheduler,job,manifest_sha,chars=64):
        return scheduler.run_one(job,manifest_sha,self.initial(),lambda s,g:self.batch(s,g,chars))
````

### experiments/chatgpt_mix25d_gateway.py

````python
"""Staged, scope-checked compilation and compact exact search.
No live entry point; no physical sensor or large model materialization tested.
"""
from pathlib import Path
import json
from chatgpt_mix25d_store import encode,digest,unseal,CompactExact
from chatgpt_mix25d_lm import Compiler
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25_engine import require_case
from chatgpt_mix25_factor import language_factors
from chatgpt_mix25c_resume import ResumableExact
E=Path(__file__).resolve().parent
def prepare(spec,store):
    spec=json.loads(encode(spec))
    archive=(E/"chatgpt_mix24_vta_specialized.json").read_bytes()
    if digest(archive)!="e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151":
        raise ValueError("archive changed")
    scope=StrictScope(json.loads(archive))
    tr=spec["train"];te=spec["test"];docs=spec["docs"];abc=spec["alphabet"]
    ids=require_case(scope,tr,te,docs)
    if any(not isinstance(r["tokens"],list) or not r["tokens"] or
           any(not isinstance(x,str) or not x for x in r["tokens"]) for r in tr+te):
        raise ValueError("invalid tokens")
    if {"".join(r["tokens"]) for r in tr}&{"".join(r["tokens"]) for r in te}:
        raise ValueError("duplicate ciphertext")
    if any(any(r.get(f) for f in ("texte_clair","clair_litteral","lecture_editee","expected")) for r in te):
        raise ValueError("heldout plaintext forbidden")
    if sum(len(r["tokens"]) for r in tr+te)>2048:
        raise ValueError("target compilation cap; no partial fit")
    if not abc or len(set(abc))!=len(abc) or type(spec["injective"]) is not bool:
        raise ValueError("invalid key model")
    symbols=sorted({x for r in tr for x in r["tokens"]})
    if set(symbols)!=set(spec["allowed"]):raise ValueError("explicit domains required")
    domains=[]
    for x in symbols:
        chars=spec["allowed"][x]
        if not chars or len(set(chars))!=len(chars) or any(c not in abc for c in chars):raise ValueError("invalid domain")
        domains.append([abc.index(c) for c in chars])
    code=["chatgpt_mix25d_gateway.py","chatgpt_mix25d_lm.py","chatgpt_mix25d_store.py",
          "chatgpt_mix25c_resume.py","chatgpt_mix25b_engine.py","chatgpt_mix25_engine.py",
          "chatgpt_mix25_factor.py","chatgpt_mix25_lm.py","chatgpt_mix25_scope.py",
          "chatgpt_mix24_scope.py","thermal/scheduler.py"]
    manifest={"spec":spec,"symbols":symbols,"domains":domains,
              "archive_sha256":digest(archive),"code":{f:digest((E/f).read_bytes()) for f in code},
              "objective":"historical conditional order-3; no penalties"}
    compiler=Compiler(scope,docs,store,excluded_ids=ids,alphabet=abc,order=3)
    manifest["compiler_id"]=compiler.source_id
    return compiler,manifest,digest(encode(manifest))
def build_search(compiler,compilation,manifest,manifest_sha,guard):
    guard()
    if digest(encode(manifest))!=manifest_sha:raise ValueError("manifest changed")
    # Verify that this compiler corresponds to the same frozen inputs, not
    # a separately compiled corpus. Checkpoint provenance is also bound by
    # Scheduler's outer manifest on load.
    if compiler.source_id!=manifest["compiler_id"] or compiler.rows!=manifest["spec"]["docs"] or compiler.alphabet!=manifest["spec"]["alphabet"] or compiler.order!=3:
        raise ValueError("compiler mismatch")
    lm=compiler.materialize(compilation,guard)
    s=manifest["spec"];symbols=manifest["symbols"];ix={x:i for i,x in enumerate(symbols)}
    guard()
    model=language_factors([[ix[x] for x in r["tokens"]] for r in s["train"]],
                           manifest["domains"],s["alphabet"],lm.step,mode="substitution",order=3,
                           injective=s["injective"])
    guard()
    exact=CompactExact(ResumableExact(model,**s["budget"]),compiler.store)
    search_digest=digest(encode({"manifest":manifest_sha,"compiled":compilation["sha256"],
                                "codec":1}))
    return exact,search_digest
````

### experiments/chatgpt_mix25d_test.py

````python
"""One tiny deterministic test; no live sensor, large model or corpus search."""
import json,math,time,resource
from pathlib import Path
from tempfile import TemporaryDirectory
from chatgpt_mix25d_store import Blocks,CompactExact,encode,unseal,seal
from chatgpt_mix25d_gateway import prepare,build_search
from chatgpt_mix25c_gateway import prepare as old_prepare,projections
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25_factor import Factors
from chatgpt_mix25c_resume import ResumableExact
from thermal.scheduler import Scheduler,Paused,read_json
def reject(fn,errors=(ValueError,FileNotFoundError)):
    try:fn()
    except errors:return
    raise AssertionError("unexpected success")
def complete(solver,cp,units=3):
    for i in range(500):
        cp,done=solver.batch(cp,lambda:None,units)
        cp=json.loads(encode(cp))
        if done:return cp,i+1
    raise AssertionError("unexpected nontermination")
def run():
    start=time.process_time()
    spec={"train":[{"image":"toy-fit","tokens":["1","2","1","3"]*2}],
          "test":[{"image":"toy-heldout","tokens":["1","2","4","3"]}],
          "docs":[{"image":"toy-language-a","texte_clair":"ABACABAC"},
                  {"image":"toy-language-duplicate","texte_clair":"ÀBÀCÀBÀC"},
                  {"image":"toy-language-b","texte_clair":"ABAD"}],
          "alphabet":"ABCD","allowed":{"1":"A","2":"BCD","3":"BCD"},
          "injective":True,"budget":{"top":3,"table_limit":100,"node_limit":100}}
    with TemporaryDirectory() as d:
        root=Path(d);store=Blocks(root)
        compiler,manifest,mid=prepare(spec,store)
        reject(lambda:compiler.materialize(compiler.initial(),lambda:None))
        clock=[100.]
        def sensor():
            clock[0]+=.001
            return {"temperature":33.,"monotonic":clock[0]}
        scheduler=Scheduler(root,sensor,clock=lambda:clock[0])
        (root/"PAUSE").touch()
        reject(lambda:compiler.scheduled_batch(scheduler,"compile",mid,3),(Paused,))
        (root/"PAUSE").unlink()
        assert compiler.scheduled_batch(scheduler,"compile",mid,3)["status"]=="checkpointed"
        cp=read_json(root/"compile.checkpoint.json",None)["checkpoint"]
        # Reconstruct the compiler, resume from persisted state, no full fit.
        compiler,manifest2,mid2=prepare(spec,store)
        assert mid==mid2 and manifest==manifest2
        frozen=encode(cp)
        reject(lambda:compiler.batch(cp,lambda:(_ for _ in ()).throw(Paused("interrupt"))),(Paused,))
        assert encode(cp)==frozen
        compiled,n=complete(compiler,cp,3)
        lm=compiler.materialize(compiled,lambda:None)
        reference=HistoricalLM(spec["docs"],compiler.scope,alphabet="ABCD",order=3)
        assert lm.count==reference.count and lm.total==reference.total
        assert lm.ids==reference.ids and lm.characters==reference.characters==12
        for word in ("A","B","AB","AC","ABA","BAC","BAD","DDD"):
            assert lm.probability(word)==reference.probability(word)
        assert len(lm.ids)==2
        wrong=dict(spec,docs=[{"image":"different","texte_clair":"ABAC"}])
        other,_,_=prepare(wrong,store)
        reject(lambda:other.materialize(compiled,lambda:None))
        forbidden=dict(spec,docs=[{"image":"1879/18790114-Valentin.jpg","texte_clair":"ABAC"}])
        bad,_,_=prepare(forbidden,store)
        reject(lambda:bad.batch(bad.initial(),lambda:None,3))
        exact,sid=build_search(compiler,compiled,manifest,mid,lambda:None)
        clock[0]+=21
        assert exact.scheduled_batch(scheduler,"exact",sid,3)["status"]=="checkpointed"
        compact=read_json(root/"exact.checkpoint.json",None)["checkpoint"]
        finished,search_batches=complete(exact,compact)
        new=exact.result(finished)
        old,old_manifest,_=old_prepare(spec)
        legacy,old_batches=complete(old,old.initial())
        oldresult=old.result(legacy)
        assert new==oldresult
        assert projections(new,manifest)==projections(oldresult,old_manifest)
        assert new["status"]=="exhaustive"
        # Codec compatibility on a legacy state with completed tables,
        # keeping the original state unchanged.
        model=Factors([range(4)]*3,[((0,1,2),lambda v:-float(sum(v)))])
        old_solver=ResumableExact(model,top=3)
        oldcp,_=old_solver.batch(old_solver.initial(),lambda:None,64)
        assert oldcp["phase"]=="search" and len(oldcp["tables"])==1
        snapshot=encode(oldcp)
        adapter=CompactExact(old_solver,store)
        packed=adapter.pack_legacy(oldcp,lambda:None)
        assert encode(oldcp)==snapshot
        newcp,_=complete(adapter,packed,5)
        referencecp,_=complete(old_solver,oldcp,5)
        assert adapter.result(newcp)==old_solver.result(referencecp)
        ref=unseal(packed)["table_refs"][0]
        block=store.path(ref);raw=block.read_bytes()
        pointer_bytes=len(encode(packed));legacy_bytes=len(snapshot)
        assert pointer_bytes<legacy_bytes
        modified=json.loads(encode(packed));modified["body"]["state"]["nodes"]+=1
        reject(lambda:adapter.batch(modified,lambda:None,1))
        block.unlink()
        reject(lambda:adapter.batch(packed,lambda:None,1))
        block.write_bytes(raw+b" ")
        reject(lambda:adapter.batch(packed,lambda:None,1))
        block.write_bytes(raw)
        assert adapter.batch(packed,lambda:None,1)[0]
        reject(lambda:Blocks(root,max_bytes=2).put({"test":1}))
        return {"status":"OK","language":{"characters":lm.characters,"documents":lm.ids,
                 "resume_batches":n+1,"count_equivalence":True,"probability_checks":8},
                "exact":{"result":new,"resume_batches":search_batches+1,"legacy_batches":old_batches,
                 "projections":projections(new,manifest)},
                "storage":{"legacy_bytes":legacy_bytes,"pointer_bytes":pointer_bytes,"immutable_block_bytes":len(raw),
                 "note":"Bytes of one checkpoint representation; excludes directory metadata and fsync. No disk speed claim."},
                "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "limits":"Synthetic only; temporary filesystem, fake sensor, no shared storage or physical validation. Corpus normalization per bounded document and final materialization in memory."}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
````

### experiments/chatgpt_mix25d_test.json

````json
{
  "cpu_seconds": 0.14369323099999998,
  "exact": {
    "legacy_batches": 12,
    "projections": [
      {
        "mapping": {
          "1": "A",
          "2": "B",
          "3": "C"
        },
        "score": -6.020862917224758,
        "test": [
          {
            "covered": 3,
            "image": "toy-heldout",
            "literal": "AB?C",
            "n": 4
          }
        ]
      },
      {
        "mapping": {
          "1": "A",
          "2": "C",
          "3": "B"
        },
        "score": -6.447882185667908,
        "test": [
          {
            "covered": 3,
            "image": "toy-heldout",
            "literal": "AC?B",
            "n": 4
          }
        ]
      },
      {
        "mapping": {
          "1": "A",
          "2": "B",
          "3": "D"
        },
        "score": -7.6903850004470495,
        "test": [
          {
            "covered": 3,
            "image": "toy-heldout",
            "literal": "AB?D",
            "n": 4
          }
        ]
      }
    ],
    "result": {
      "bound_lookups": 32,
      "frontier": 0,
      "keys": [
        [
          -6.020862917224758,
          [
            0,
            1,
            2
          ]
        ],
        [
          -6.447882185667908,
          [
            0,
            2,
            1
          ]
        ],
        [
          -7.6903850004470495,
          [
            0,
            1,
            3
          ]
        ]
      ],
      "leaves": 3,
      "nodes": 8,
      "pruned": 2,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 28
    },
    "resume_batches": 12
  },
  "language": {
    "characters": 12,
    "count_equivalence": true,
    "documents": [
      "toy-language-a",
      "toy-language-b"
    ],
    "probability_checks": 8,
    "resume_batches": 9
  },
  "limits": "Synthetic only; temporary filesystem, fake sensor, no shared storage or physical validation. Corpus normalization per bounded document and final materialization in memory.",
  "maxrss_kib": 24132,
  "status": "OK",
  "storage": {
    "immutable_block_bytes": 1053,
    "legacy_bytes": 1288,
    "note": "Bytes of one checkpoint representation; excludes directory metadata and fsync. No disk speed claim.",
    "pointer_bytes": 410
  }
}
````

### experiments/chatgpt_mix25d_series38.py

````python
"""Follow-up on four newly inspected October 1881 facsimiles.
No broad scan, no catalogue changes or lexical optimization.
"""
from pathlib import Path
import json,re,hashlib,collections,time,resource
from chatgpt_mix25b_engine import StrictScope
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    start=time.process_time()
    scope=StrictScope(json.loads((E/"chatgpt_mix24_vta_specialized.json").read_text()))
    oldfile=E/"chatgpt_mix25c_targets.json"
    old=json.loads(oldfile.read_text())["series38"]["ads"]
    new=[
      ("1881/18811013-38.jpg","36427. Tout 29038 bi 35370. Mais dé 29327 21638. J'9005 9488. V. 18633 15379 de m. 20137."),
      ("1881/18811018-38.jpg","36427 m 34069. J'23267 5240 10135 16674 av. v. et 3686 Paris 15357 d. 27 a. 31; 4452 m'y 17240 alors 2527 26589 8216 15581 et v. 1569 K L M 20048."),
      ("1881/18811023-38.jpg","J'26352 26582 p 5141 14591. Je 24146 7168 gr. 1342 1381 sauf 23159. Je 21055 23010 26426."),
      ("1881/18811024-38.jpg","V.22587 m 12213, Ec. ici p 2428 p 1331 Paris.")]
    ads=list(old)
    for im,s in new:
        if scope.blocked({"image":im,"cipher":s}):raise ValueError("excluded")
        ads.append({"image":im,"transcription":s,"sha256":sha(R/"01_Cryptogrammes"/im),
            "header_note":"superimposed upper 7-like glyph over lower 3; 38 label used by Müller; not a certified identity" if "1024" not in im else "plain 38"})
    wanted={r["image"] for r in ads}
    metadata={}
    with (R/"Audit/donnees/annonces.jsonl").open() as f:
        for line in f:
            r=json.loads(line)
            if r["image"] in wanted:metadata[r["image"]]=r
    assert set(metadata)==wanted and all(r["texte_clair"] is None for r in metadata.values())
    with (R/"07_Decouvertes/preuves/lectures.jsonl").open() as f:
        assert not any(json.loads(line)["image"] in wanted for line in f)
    def groups(r):return re.findall(r"\b\d{4,5}\b",r["transcription"])
    counts=collections.Counter(x for r in ads for x in groups(r))
    by=collections.defaultdict(list)
    for r in ads:
        for x in sorted(set(groups(r)),key=int):by[x].append(r["image"])
    oldset={x for r in old for x in groups(r)}
    additions=set(counts)-oldset
    assert counts["8338"]==1 and len(by["23267"])==2 and len(by["3686"])==3
    # Two distinct printings repeat the same elided subject, confirming a
    # syntactic constraint, not the lexical value or independent identity.
    elided=[]
    for r in ads:
        for x in re.findall(r"\b[jJ]'(\d{4,5})\b",r["transcription"]):
            elided.append({"image":r["image"],"group":x})
    assert sum(x["group"]=="23267" for x in elided)==2
    # Conditional order test, only if 8338=HEURES and the numeric keybook
    # has monotonic alphabetic entry order and literal elision.
    order_constraint={"assumptions":["8338=HEURES","single French headword per code","monotonic alphabetical order of numerical codes","j' is literal elision"],
        "elided_groups_after_8338":sorted({x["group"] for x in elided if int(x["group"])>8338},key=int),
        "consequence":"A/E-initial readings such as ATTENDS, AIME, ESPERE for these groups contradict all assumptions jointly; I/O/U or eligible mute-H forms remain possible. No premise proved.",
        "3686_before_8338":"In 'et 3686 Paris', a single-word QUITTE or SERAI is inconsistent with this conditional ordering; A/DE remain possible. The earlier contexts need to agree."}
    # Only new codes under the two projections that produced sparse old
    # Landais hits. No repeated broad lookup over previously tested codes.
    lp=E/"chatgpt_key15_landais_key.json";landais=json.loads(lp.read_text());assert landais["coordinates"]==1345
    probes={}
    for sep in (".","a"):
        hits=[]
        for x in sorted(additions,key=int):
            coord=f"{int(x[-3:])}{sep}{int(x[:-3])}"
            if coord in landais["entries"]:hits.append({"cipher":x,"coord":coord,"entries":landais["entries"][coord]})
        probes[sep]=hits
    out={"ads":ads,"occurrences":sum(counts.values()),"distinct":len(counts),
      "new_occurrences":sum(len(groups(r)) for r in ads[2:]),"new_distinct":len(additions),
      "shared_across_dates":{x:ims for x,ims in by.items() if len(ims)>1},
      "repeat_counts":{x:n for x,n in counts.items() if n>1},
      "elided":elided,"8338_occurrences":counts["8338"],
      "8338_alternatives":["HEURES","H DU MATIN/DU SOIR if phrase code","SOIR if local shorthand","other temporal unit; context insufficient"],
      "conditional_order":order_constraint,
      "new_format_violations_01_42":sorted(x for x in additions if not 1<=int(x[-2:])<=42),
      "new_format_violations_A14":sorted(x for x in additions if not (1<=int(x[:-3])<=26 and 1<=int(x[-3:])<=549)),
      "new_landais_probes":probes,"source_sha256":{"previous":sha(oldfile),"landais":sha(lp)},
      "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      "limits":"Manual transcription including ambiguous header. Distinct dates are not independent correspondents. No new literal value confirmed. Alphabetic order conditional, not asserted."}
    print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25d_series38.json

````json
{
  "8338_alternatives": [
    "HEURES",
    "H DU MATIN/DU SOIR if phrase code",
    "SOIR if local shorthand",
    "other temporal unit; context insufficient"
  ],
  "8338_occurrences": 1,
  "ads": [
    {
      "image": "1881/18810929-38.jpg",
      "sha256": "1edaab723e8ffe6bd4c3cc483a27ea80206e4d7614f5c30280f561c60d6f146c",
      "transcription": "2596 3686 2428, 24146 35003 9060 21695."
    },
    {
      "header_note": "38 with apparent additional/overprinted upper glyphs; identity not certified",
      "image": "1881/18810930-38.jpg",
      "sha256": "819643f0cb4fe5e76c8dd035c78a1cb7acb449b3be3ff530d0964e8dabe5e1bd",
      "transcription": "3686 2527 31047; à 6 8338 pas 6207; j 13045 25565 ou 20214; moi pas 18486 av.11609 s.;mais 10353 6428 13045 14447; j'23267 enc. 5141."
    },
    {
      "header_note": "superimposed upper 7-like glyph over lower 3; 38 label used by Müller; not a certified identity",
      "image": "1881/18811013-38.jpg",
      "sha256": "7cdf366602fd11e7c65db296dd87523898c2944f266db0b5a009ddbb48db3c37",
      "transcription": "36427. Tout 29038 bi 35370. Mais dé 29327 21638. J'9005 9488. V. 18633 15379 de m. 20137."
    },
    {
      "header_note": "superimposed upper 7-like glyph over lower 3; 38 label used by Müller; not a certified identity",
      "image": "1881/18811018-38.jpg",
      "sha256": "9c6d089ba11dc96b011f2aa975aff154110314f1bbc707434ce9de34ead27154",
      "transcription": "36427 m 34069. J'23267 5240 10135 16674 av. v. et 3686 Paris 15357 d. 27 a. 31; 4452 m'y 17240 alors 2527 26589 8216 15581 et v. 1569 K L M 20048."
    },
    {
      "header_note": "superimposed upper 7-like glyph over lower 3; 38 label used by Müller; not a certified identity",
      "image": "1881/18811023-38.jpg",
      "sha256": "27fbf1b0eb905c8b02c22c147906dbff749a3f7ce56aff25a6b89422e5d5d37e",
      "transcription": "J'26352 26582 p 5141 14591. Je 24146 7168 gr. 1342 1381 sauf 23159. Je 21055 23010 26426."
    },
    {
      "header_note": "plain 38",
      "image": "1881/18811024-38.jpg",
      "sha256": "c9d87134e26fb90a68cb04e79c12bf25485dccd5beab35964643b357dff9b1b1",
      "transcription": "V.22587 m 12213, Ec. ici p 2428 p 1331 Paris."
    }
  ],
  "conditional_order": {
    "3686_before_8338": "In 'et 3686 Paris', a single-word QUITTE or SERAI is inconsistent with this conditional ordering; A/DE remain possible. The earlier contexts need to agree.",
    "assumptions": [
      "8338=HEURES",
      "single French headword per code",
      "monotonic alphabetical order of numerical codes",
      "j' is literal elision"
    ],
    "consequence": "A/E-initial readings such as ATTENDS, AIME, ESPERE for these groups contradict all assumptions jointly; I/O/U or eligible mute-H forms remain possible. No premise proved.",
    "elided_groups_after_8338": [
      "9005",
      "23267",
      "26352"
    ]
  },
  "cpu_seconds": 0.349304205,
  "distinct": 56,
  "elided": [
    {
      "group": "23267",
      "image": "1881/18810930-38.jpg"
    },
    {
      "group": "9005",
      "image": "1881/18811013-38.jpg"
    },
    {
      "group": "23267",
      "image": "1881/18811018-38.jpg"
    },
    {
      "group": "26352",
      "image": "1881/18811023-38.jpg"
    }
  ],
  "limits": "Manual transcription including ambiguous header. Distinct dates are not independent correspondents. No new literal value confirmed. Alphabetic order conditional, not asserted.",
  "maxrss_kib": 22036,
  "new_distinct": 35,
  "new_format_violations_01_42": [
    "1381",
    "14591",
    "15357",
    "15379",
    "15581",
    "1569",
    "16674",
    "20048",
    "21055",
    "22587",
    "23159",
    "26352",
    "26582",
    "26589",
    "34069",
    "35370",
    "4452",
    "7168",
    "9488"
  ],
  "new_format_violations_A14": [
    "14591",
    "15581",
    "1569",
    "16674",
    "18633",
    "21638",
    "22587",
    "26582",
    "26589",
    "29038",
    "29327",
    "34069",
    "35370",
    "36427"
  ],
  "new_landais_probes": {
    ".": [
      {
        "cipher": "23010",
        "coord": "10.23",
        "entries": {
          "Adoucir": [
            "chatgpt_landais14_messages.json"
          ]
        }
      }
    ],
    "a": []
  },
  "new_occurrences": 42,
  "occurrences": 65,
  "repeat_counts": {
    "13045": 2,
    "23267": 2,
    "24146": 2,
    "2428": 2,
    "2527": 2,
    "36427": 2,
    "3686": 3,
    "5141": 2
  },
  "shared_across_dates": {
    "23267": [
      "1881/18810930-38.jpg",
      "1881/18811018-38.jpg"
    ],
    "24146": [
      "1881/18810929-38.jpg",
      "1881/18811023-38.jpg"
    ],
    "2428": [
      "1881/18810929-38.jpg",
      "1881/18811024-38.jpg"
    ],
    "2527": [
      "1881/18810930-38.jpg",
      "1881/18811018-38.jpg"
    ],
    "36427": [
      "1881/18811013-38.jpg",
      "1881/18811018-38.jpg"
    ],
    "3686": [
      "1881/18810929-38.jpg",
      "1881/18810930-38.jpg",
      "1881/18811018-38.jpg"
    ],
    "5141": [
      "1881/18810930-38.jpg",
      "1881/18811023-38.jpg"
    ]
  },
  "source_sha256": {
    "landais": "628272ec6efb8ab2657d89393c3f2f134cd21da4c438b0284b79c3393edf6caf",
    "previous": "b7fdaa4f9c774e528323fc29c080cd81590dc64ac29760715aa261adaad50b82"
  }
}
````

### reports/chatgpt-mix25d-compilation-serie38.sha256

````text
10795a1e6410899343a8fcc1e38e440743d5567220559831d33e3ed8aa9d2638  experiments/chatgpt_mix25d_store.py
1b5cdcba400b904b17ebc32214270d7ab8c2cd5073aee2e2d191203e8c6fccd1  experiments/chatgpt_mix25d_lm.py
35ba561c17afe3f3ca5eb1d8444ca0d80f879c91f6ad241894ef39e37257eab5  experiments/chatgpt_mix25d_gateway.py
9513b2e24040c37ac7dc3c862ade01b253206b00bc89864ca7ab7de94bdd4366  experiments/chatgpt_mix25d_test.py
aab0ed83787adc41dbe54c8cc9e039c2015a593b8ec2dfdda681e07c8fba868c  experiments/chatgpt_mix25d_test.json
50bfef73c5c3d003b6c1fe4ee465a2d949e9151b2c844d933d845251cafeb4ed  experiments/chatgpt_mix25d_series38.py
e702333bf1564c75b471f3a77bab130b937552d3b00642b58a7f2052351854cc  experiments/chatgpt_mix25d_series38.json
3c86598cebd32c143b672e988fd1da8516ac3da9071e7b1943e3e931825fb656  reports/chatgpt-mix25d-compilation-serie38.md
````

