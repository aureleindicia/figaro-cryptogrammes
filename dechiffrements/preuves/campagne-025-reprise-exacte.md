# Complément MIX25 — reprise exacte incrémentale et série 38 (1881)

27 novembre 2026. Tête distante initiale 876592ad47473c274f65de5b0f0518e851e7c278 vérifiée. MIX25-BENCH et MIX25-FAMILIES restent réservées à ChatGPT et non terminées. Codex absent selon l'utilisateur; aucune nouvelle sollicitation, aucune réassignation; NUM1900-MATIN et KEY15-BOOK restent réservées. AGENTS/ETAT, ordonnanceur et composants nécessaires relus, sans rejeu 021–025. Référence 295 confirmations, aucun changement de catalogue ni des originaux.

## Moteur: reprise exacte sans réduction du domaine

Nouveaux modules chatgpt_mix25c_resume.py et chatgpt_mix25c_gateway.py. Les versions antérieures et l'ordonnanceur publié sont inchangés.

- ResumableExact: propagation des singletons injectifs, ordre de variables explicite; même score factorisé et borne admissible que MIX25b. La préparation des tables de max-marginal est elle-même découpée en unités (une affectation de facteur), avec curseur, table partielle et tables terminées. Le parcours DFS conserve la pile des préfixes à visiter, les meilleurs top-k, les compteurs, le dernier préfixe et les bornes. À la transition d'un préfixe au suivant, seules les bornes incidentes aux variables changées sont actualisées, puis fsum intégral pour éviter une dérive cumulative.
- Les budgets table_limit et node_limit sont globaux au job, pas remis à zéro à chaque lot; sortie tronquée distincte de l'exhaustion. Une sortie tronquée est finale pour ce manifeste, pas une preuve d'impossibilité. Un nouveau budget nécessite une migration de checkpoint explicitement étudiée, non fournie. Le fractionnement ne change pas les domaines ni les critères de score. Les clés ex aequo conservent le tri déterministe.
- L'appel scheduled_batch utilise réellement Scheduler.run_one avec un worker coopératif. Le guard est appelé avant copie du checkpoint et à chaque unité. Le checkpoint d'entrée n'est pas modifié; en cas d'interruption le lot non validé peut être rejoué. Les résultats restent internes jusqu'au commit. Pas de CLI, daemon, faux capteur en production ou lancement de travail lourd.
- Gateway prepare: construction d'un petit modèle de substitution/homophonie à partir d'une spécification explicite et figée, domaines déclarés, modèle de langue conditionnel ordre 3. StrictScope obligatoire, empreinte de l'archive VTA vérifiée, quarantaine Valentin conservée. Refus de même ID en ajustement et témoin, d'un ciphertext exactement identique même sous ID différent, de clair réservé fourni au moteur, de document de langue sur cible et des entrées exclues. Manifeste lie spécification, sources du moteur, archive, alphabet, budgets et ordre des symboles; l'ancien ordonnanceur bloque une reprise sous manifeste différent. Les inconnus des témoins ne reçoivent pas de lettre inventée.
- Limite de compilation prototype 2048 signes au total; refus complet si dépassée, jamais découpage silencieux des documents ni limitation implicite des domaines. La compilation du modèle est encore en mémoire et non checkpointée. Pour un grand corpus, il faut une compilation incrémentale, vérification des versions d'environnement, limites de mémoire/temps et stockage efficace des tables. Le checkpoint JSON actuellement recopié et réécrit peut devenir coûteux. Ne pas utiliser cette version pour de gros calculs.

## Vérification réellement exécutée

Commande bornée: (ulimit -t 1; PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 5 python experiments/chatgpt_mix25c_test.py)

Oracle de comparaison: ancien sparse_exact sur un problème synthétique injectif (une variable fixée, trois libres). Les deux clés valides et leurs scores [-1, -3] sont strictement identiques après parcours continu, découpage en unités et sérialisation JSON, et après sept lots du vrai Scheduler avec capteur/horloge fictifs dans un répertoire temporaire. 13 évaluations de table, 7 nœuds, 2 feuilles dans les deux versions; 14 consultations de bornes ancien moteur, 15 moteur reprenable. Une première version du nouveau moteur recalculait les quatre bornes par nœud (28 consultations); l'ajout du cache du dernier préfixe a réduit ce nombre à 15. Il s'agit d'une amélioration du prototype, pas d'une accélération de MIX25b. 20 lots d'une unité et 7 lots de trois unités, aucune réévaluation des tables terminées. Les caps de tables/nœuds, singleton contradictoire, interruption sans mutation et marqueur PAUSE sont testés.

Gateway synthétique: deux clés classées, témoin AB?C pour première et AC?B pour seconde, couverture 3/4, symbole 4 inconnu. Même spécification => même manifeste, domaine différent => manifeste différent. Rejet Valentin, duplication du ciphertext et clair réservé vérifié. Pas de référence historique indépendante. CPU du dernier test complet 0,177373 s, RSS maximal 22648 KiB. Ne pas extrapoler à un corpus. Les résultats antérieurs 602/790 évaluations, 5748→1168 consultations et les dégradations de clés sous modèle miniature restent inchangés; aucun nouveau gain global ni taux de faux positifs établi.

## Nouvelles investigations: série 38 des 29 et 30 septembre 1881

Sources fac-similés:
- https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810929-38.jpg SHA256 1edaab723e8ffe6bd4c3cc483a27ea80206e4d7614f5c30280f561c60d6f146c.
- https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810930-38.jpg SHA256 819643f0cb4fe5e76c8dd035c78a1cb7acb449b3be3ff530d0964e8dabe5e1bd.

Les deux sont non résolues dans les métadonnées source, sans clair ni système fourni, absentes du catalogue au ciblage. Le deuxième en-tête semble porter des glyphes supplémentaires/superposés; ne pas certifier la même identité d'auteur. Transcriptions manuelles:

    2596 3686 2428, 24146 35003 9060 21695.
    3686 2527 31047; à 6 8338 pas 6207; j 13045 25565 ou 20214;
    moi pas 18486 av.11609 s.;mais 10353 6428 13045 14447; j'23267 enc. 5141.

23 occurrences de groupes 4–5 chiffres, 21 distincts. 3686 répété entre les deux annonces (deux dates consécutives, pas deux correspondants indépendants attestés). 13045 répété dans la seconde. Aucun code partagé avec les transcriptions sauvegardées 77/90 ou 5225/444 après neutralisation des zéros initiaux. 12/21 groupes hors intervalle de finale 01–42 de cette famille; 6/21 hors 01–61 de la série nº1 si concaténation simple; 7/21 incompatibles avec l'hypothèse A14 premier rang 1..26 puis trois chiffres 1..549. Ces incompatibilités réfutent uniquement les transferts directs de ces formats tels que déclarés, pas toute transformation ni l'hypothèse générique de dictionnaire.

Réemploi des 1345 coordonnées Landais, découpage suffixe 2/3 chiffres, ordre direct/inversé, colonne gauche/droite: six projections sans hit; deux inversées à suffixe 3, 10353→353.10 MERCENAIREMENT, 2428→428a2 POSSESSIF et 6428→428a6 POSSIBLE. Entrées éparses et pas de texte continu; aucune attribution au livre, aucun mot confirmé. Les deux colonnes donnent des hits différents, ne pas les combiner opportunément. L'inventaire physique partiel ne permet pas de rejeter l'intégralité du Landais.

Nouvelles prédictions faibles, gelées pour un futur témoin: 8338 pourrait désigner HEURES dans « à 6 8338 pas 6207 », autre unité possible; 23267 pourrait être un verbe à initiale vocalique si l'apostrophe de j' est une élision littérale. Aucun de ces éléments ne donne une lecture défendable au niveau catalogue. Rechercher une autre occurrence avec contexte réellement discriminant; ne pas apprendre un répertoire arbitraire sur ces deux annonces.

## Deux autres fac-similés

- BAB 18/08/1881, https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810818.jpg. Corps c48f318c2 1372 t45j459s. 42 et 42-1881 donnent ndmtcbmnf bcaf sdivdioq.; 42b/42bis donnent ndmtcbmnf bcaf sdivdi?q. Aucun clair cohérent. Les clés historiques sont gelées, aucun ajustement local pour fabriquer un texte.
- AMI 02/09/1881, https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810902-AMI.jpg. Corps b. p. mais. un. p. t. p q. p. q. te. sc. te se. b. e. t. di. tou. sui. a. C 26. Mélange d'abréviations possibles et de clair, pas de segmentation ou expansion unique. 26 n'est pas supposé chiffré sans preuve.

chatgpt_mix25c_targets.py et JSON contiennent transcriptions, empreintes primaires, empreintes des tables et TSV, projections et négatifs. Commande bornée analogue au test ci-dessus, CPU 0,019170 s, RSS 25060 KiB. Les quatre cibles étaient absentes du catalogue au ciblage, aucune nouvelle confirmation. Les fac-similés ont été vus, pas d'OCR.

## Continuité scientifique et thermique

Candidats anglais 09/06/1881 et LB48 31/07/1881 maintenus sans promotion; aucun nouveau témoin indépendant sur l→O ou 1→U, les deux contre-exemples antérieurs et conflits f restent valides. BAB constitue un nouveau transfert négatif 42, pas une réfutation de toute la famille. Jane 229/230, 52 valeurs, 38 ancres,14 nouvelles observées,28 absentes, 1925 non segmenté; aucun troisième témoin. NUM1900: 11 valeurs Codex, 23=L/V,21=H proposé,15 inconnu et chiffre détérioré; lettre Matin non retrouvée, tâches Codex préservées. OPQ/Linette/5-Souci, MIG/BMA, M1, V/BODI, AIM et autres séries demeurent ouverts selon le protocole 025b; pas de nouveau résultat sur ces familles revendiqué. A14 comparateur de format ci-dessus, pas de réexécution des essais antérieurs.

Dernière température humaine 37,6 °C, pas de nouvelle mesure automatique. native-sample.json 0 octet, PAUSE intensive présente. Aucune charge intensive, aucun redémarrage, aucune sollicitation Codex, aucun auxiliaire lancé. RAM disponible 2617 Mio, swap utilisé 6948 Mio au contrôle ponctuel. Quatre workers failed, deux slots libres; aucun nouvel indice discriminant dans l'extrait ciblé des journaux, pas de réparation démontrée. Ne pas relancer. Plafond réel 40,5 °C, suspension à 40,0 °C, reprise intensive <=39 °C avec mesure renouvelable. Les tests de Scheduler avec capteur simulé ne sont pas une validation physique.

Suite: préparer un adaptateur natif réellement vérifiable (acquisition batterie horodatée à la source, délai borné, mesure renouvelée, vérification avant/pendant/après lot, aucune mesure CPU ni timestamp reconstruit); le capteur existant n'a pas été réinterrogé inutilement. Intégrer ensuite une compilation linguistique incrémentale, des checkpoints plus compacts et contrôles sur stockage partagé, cadence fixe et verrou partagé validé, puis une évaluation indépendante hors VTA. Les lots lourds, bench prospectif et nouvelles revues restent différés et non exécutés. Ne pas clore MIX25-BENCH/FAMILIES. 295 confirmations inchangées.

## Annexes reproductibles

### experiments/chatgpt_mix25c_resume.py

````python
"""Checkpointable exact factor search. No live launcher and no sensor override.
Finite integer key domains; objective identical to a supplied Factors model.
Budget is total across batches, not silently reset. JSON state is for trusted
local checkpoints. A manifest must bind the exact model and all code/inputs.
"""
import math
from copy import deepcopy
from itertools import product

def digits(index,domains):
    out=[]
    for d in reversed(domains):
        index,r=divmod(index,len(d));out.append(d[r])
    if index:raise ValueError("index outside domain")
    return tuple(reversed(out))

class ResumableExact:
    def __init__(self,model,top=5,table_limit=3000,node_limit=500):
        if any(type(x) is not int or x<1 for x in (top,table_limit,node_limit)):
            raise ValueError("invalid budgets")
        self.model=model;self.top=top;self.table_limit=table_limit;self.node_limit=node_limit
        ds=[list(d) for d in model.domains];self.impossible=False
        if any(type(x) is not int for d in ds for x in d):raise ValueError("integer domains required")
        if model.injective:
            while True:
                single=[d[0] for d in ds if len(d)==1]
                if len(single)!=len(set(single)):
                    self.impossible=True;break
                changed=False;used=set(single)
                for i,d in enumerate(ds):
                    if len(d)==1:continue
                    a=[x for x in d if x not in used]
                    if not a:self.impossible=True;break
                    changed|=a!=d;ds[i]=a
                if self.impossible or not changed:break
        self.domains=ds
        self.fixed={i:d[0] for i,d in enumerate(ds) if len(d)==1}
        self.order=sorted((i for i in range(len(ds)) if i not in self.fixed),
                          key=lambda i:(len(ds[i]),-len(model.incidence[i]),i))
        self.rank={i:j for j,i in enumerate(self.order)}
        self.axes=[sorted((i for i in scope if i in self.rank),key=self.rank.get)
                   for scope,fn in model.terms]
    def initial(self):
        return {"version":1,"phase":"done" if self.impossible else "tables",
                "status":"impossible" if self.impossible else "in_progress",
                "reason":"singleton_conflict" if self.impossible else None,
                "factor":0,"offset":0,"tables":[],"partial":{},
                "stack":[],"best":[],"last_prefix":None,"bounds":[],
                "table_evals":0,"nodes":0,"pruned":0,
                "leaves":0,"bound_lookups":0}
    @staticmethod
    def tag(vals):
        return ",".join(map(str,vals))
    def batch(self,checkpoint,guard,units=16):
        """One short cooperative batch. No partial external writes.
        Each unit evaluates one table assignment or visits one prefix.
        Table preparation is checkpointed too. A guard interruption leaves
        input state unchanged; replay starts at the last committed checkpoint.
        """
        if type(units) is not int or units<1:raise ValueError("invalid batch size")
        guard()
        s=deepcopy(checkpoint)
        if s["version"]!=1:raise ValueError("wrong checkpoint version")
        def stop(status,reason=None):
            s.update(phase="done",status=status,reason=reason)
        def ready():
            if s["factor"]==len(self.axes):
                s["phase"]="search";s["stack"]=[[]]
        for _ in range(units):
            if s["phase"]=="done":break
            guard()
            if s["phase"]=="tables":
                ready()
                if s["phase"]=="search":continue
                if s["table_evals"]>=self.table_limit:
                    stop("truncated","table_limit");break
                j=s["factor"];axes=self.axes[j]
                ds=[self.domains[i] for i in axes]
                vals=digits(s["offset"],ds)
                by=dict(zip(axes,vals));scope,fn=self.model.terms[j]
                v=fn(tuple(self.fixed[i] if i in self.fixed else by[i] for i in scope))
                if not math.isfinite(v):raise ValueError("nonfinite factor")
                for k in range(len(vals)+1):
                    tag=self.tag(vals[:k]);old=s["partial"].get(tag)
                    if old is None or v>old:s["partial"][tag]=v
                s["offset"]+=1;s["table_evals"]+=1
                if s["offset"]==math.prod(map(len,ds)):
                    s["tables"].append(s["partial"]);s["partial"]={}
                    s["factor"]+=1;s["offset"]=0;ready()
            elif s["phase"]=="search":
                if not s["stack"]:
                    stop("exhaustive" if s["best"] else "impossible");break
                if s["nodes"]>=self.node_limit:
                    stop("truncated","node_limit");break
                prefix=s["stack"].pop();depth=len(prefix);s["nodes"]+=1
                key=dict(self.fixed);key.update(zip(self.order,prefix))
                previous=s["last_prefix"]
                if previous is None:
                    affected=range(len(self.axes))
                    s["bounds"]=[0.]*len(self.axes)
                else:
                    common=0
                    while common<min(len(previous),depth) and previous[common]==prefix[common]:
                        common+=1
                    changed=self.order[common:max(len(previous),depth)]
                    affected=sorted({j for i in changed for j in self.model.incidence[i]})
                for j in affected:
                    s["bounds"][j]=s["tables"][j][self.tag(key[i] for i in self.axes[j] if i in key)]
                    s["bound_lookups"]+=1
                s["last_prefix"]=prefix
                ub=math.fsum(s["bounds"])
                if len(s["best"])>=self.top and ub<s["best"][-1][0]-1e-10*max(1,abs(ub)):
                    s["pruned"]+=1
                elif depth==len(self.order):
                    s["leaves"]+=1;s["best"].append([ub,[key[i] for i in range(len(self.domains))]])
                    s["best"].sort(key=lambda z:(-z[0],z[1]));del s["best"][self.top:]
                else:
                    used=set(key.values()) if self.model.injective else set()
                    i=self.order[depth]
                    s["stack"].extend(prefix+[v] for v in reversed(self.domains[i]) if v not in used)
                if not s["stack"]:stop("exhaustive" if s["best"] else "impossible")
            else:raise ValueError("unknown checkpoint phase")
        return s,s["phase"]=="done"
    def result(self,s):
        return {k:s[k] for k in ("status","reason","nodes","pruned","leaves","table_evals","bound_lookups")}|{
            "keys":[(v,tuple(k)) for v,k in s["best"]],"frontier":len(s["stack"])}
    def scheduled_batch(self,scheduler,job,manifest_sha,units=16):
        # Scheduler holds the lock and refuses real PAUSE/no sensor.
        return scheduler.run_one(job,manifest_sha,self.initial(),
                                 lambda cp,guard:self.batch(cp,guard,units))
````

### experiments/chatgpt_mix25c_gateway.py

````python
"""Frozen small-job adapter for the checkpointed solver. No live CLI.
Large corpus compilation is not supported by this prototype: reject rather
than truncate. Any live scheduler needs independently validated battery input.
"""
from pathlib import Path
import hashlib,json
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25_engine import require_case
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25_factor import language_factors
from chatgpt_mix25c_resume import ResumableExact
E=Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
def prepare(spec):
    # Freeze caller data before model compilation and manifest generation.
    spec=json.loads(json.dumps(spec,ensure_ascii=False,allow_nan=False))
    archive=(E/"chatgpt_mix24_vta_specialized.json").read_bytes()
    if sha(archive)!="e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151":
        raise ValueError("archive changed; audit required")
    scope=StrictScope(json.loads(archive))
    train=spec["train"];test=spec["test"];docs=spec["docs"];alphabet=spec["alphabet"]
    if sum(len(r["tokens"]) for r in train+test)+sum(len(r["texte_clair"]) for r in docs)>2048:
        raise ValueError("prototype compilation cap; no partial fit")
    ids=require_case(scope,train,test,docs)
    if not alphabet or len(set(alphabet))!=len(alphabet):raise ValueError("invalid alphabet")
    if any(not isinstance(r["tokens"],list) or not r["tokens"] or any(not isinstance(x,str) or not x for x in r["tokens"]) for r in train+test):
        raise ValueError("invalid token list")
    if {"".join(r["tokens"]) for r in train}&{"".join(r["tokens"]) for r in test}:
        raise ValueError("duplicate ciphertext across fit and test")
    if any(any(r.get(f) for f in ("texte_clair","clair_litteral","lecture_editee","expected")) for r in test):
        raise ValueError("heldout plaintext must not be supplied")
    symbols=sorted({x for r in train for x in r["tokens"]})
    if not symbols:raise ValueError("empty train symbols")
    allowed=spec["allowed"]
    if set(allowed)!=set(symbols):raise ValueError("explicit domains required")
    domains=[]
    for symbol in symbols:
        chars=allowed[symbol]
        if not chars or len(set(chars))!=len(chars) or any(c not in alphabet for c in chars):raise ValueError("invalid domain")
        domains.append([alphabet.index(c) for c in chars])
    if type(spec["injective"]) is not bool:raise ValueError("invalid injection flag")
    ix={x:i for i,x in enumerate(symbols)}
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    model=language_factors([[ix[x] for x in r["tokens"]] for r in train],domains,alphabet,lm.step,
                           mode="substitution",order=3,injective=spec["injective"])
    solver=ResumableExact(model,**spec["budget"])
    files=["chatgpt_mix25c_gateway.py","chatgpt_mix25c_resume.py","chatgpt_mix25b_engine.py",
           "chatgpt_mix25_engine.py","chatgpt_mix25_factor.py","chatgpt_mix25_lm.py",
           "chatgpt_mix25_scope.py","chatgpt_mix24_scope.py","thermal/scheduler.py"]
    manifest={"spec":spec,"archive_sha256":sha(archive),"code":{f:sha((E/f).read_bytes()) for f in files},
              "symbols":symbols,"language_ids":lm.ids,"objective":"conditional order-3; no penalties"}
    digest=sha(json.dumps(manifest,sort_keys=True,ensure_ascii=False,allow_nan=False).encode())
    return solver,manifest,digest

def projections(result,manifest):
    # No heldout plaintext consulted or used for ranking.
    alphabet=manifest["spec"]["alphabet"];out=[]
    for score,key in result["keys"]:
        k={x:alphabet[v] for x,v in zip(manifest["symbols"],key)}
        out.append({"score":score,"mapping":k,"test":[
            {"image":r["image"],"literal":"".join(k.get(x,"?") for x in r["tokens"]),
             "covered":sum(x in k for x in r["tokens"]),"n":len(r["tokens"])}
            for r in manifest["spec"]["test"]]})
    return out
````

### experiments/chatgpt_mix25c_test.py

````python
"""Tiny tests only: deterministic synthetic exact search, checkpoint equivalence,
interruption rollback, explicit limits, and cooperative scheduler integration.
"""
import json,math,time,resource
from pathlib import Path
from tempfile import TemporaryDirectory
from chatgpt_mix25_factor import Factors
from chatgpt_mix25b_exact import exact
from chatgpt_mix25c_resume import ResumableExact
from thermal.scheduler import Scheduler,Paused,read_json
from chatgpt_mix25c_gateway import prepare,projections
def run():
    start=time.process_time()
    model=Factors([[0],[0,1,2],[0,1,2],[0,1,2,3]],
                  [((1,),lambda v:-abs(v[0]-1)),((1,2),lambda v:-abs(v[0]+v[1]-3)),
                   ((2,3),lambda v:-abs(v[0]-v[1])),((0,),lambda v:0.)],injective=True)
    old=exact(model,top=3)
    search=ResumableExact(model,top=3)
    def finish(s,units):
        cp=s.initial();steps=0
        while cp["phase"]!="done":
            cp,done=s.batch(cp,lambda:None,units)
            cp=json.loads(json.dumps(cp,allow_nan=False));steps+=1
            assert steps<500
        return s.result(cp),steps
    a,steps=finish(search,1);b,_=finish(search,100)
    assert a==b and a["keys"]==old["keys"] and a["status"]==old["status"]=="exhaustive"
    assert a["table_evals"]==old["table_evals"] and a["nodes"]==old["nodes"]
    assert a["bound_lookups"]<=a["nodes"]*len(model.terms)
    assert all(math.isclose(model.score(k),v) for v,k in a["keys"])
    for kw,reason in (({"table_limit":1},"table_limit"),({"node_limit":1},"node_limit")):
        x,_=finish(ResumableExact(model,**kw),2)
        assert x["status"]=="truncated" and x["reason"]==reason
    assert ResumableExact(Factors([[0],[0]],[],injective=True)).initial()["status"]=="impossible"
    cp=search.initial();frozen=json.dumps(cp,sort_keys=True)
    def abort():raise Paused("synthetic interrupt")
    try:search.batch(cp,abort)
    except Paused:pass
    else:raise AssertionError("guard ignored")
    assert json.dumps(cp,sort_keys=True)==frozen
    # Actual scheduler library with fake clock and fake sensor only.
    with TemporaryDirectory() as d:
        root=Path(d);now=[100.]
        def clock():return now[0]
        def sensor():
            now[0]+=.001
            return {"temperature":37.6,"monotonic":now[0]}
        sched=Scheduler(root,sensor,clock=clock)
        manifest="a"*64;job="toy-exact";batches=0
        (root/"PAUSE").touch()
        try:search.scheduled_batch(sched,job,manifest,3)
        except Paused:pass
        else:raise AssertionError("pause ignored")
        (root/"PAUSE").unlink()
        while True:
            status=search.scheduled_batch(sched,job,manifest,3)
            batches+=1;now[0]+=21
            if status["status"]=="finished":break
            assert batches<100
        out=read_json(root/(job+".checkpoint.json"),None)
        assert out["finished"] and search.result(out["checkpoint"])==a
    spec={"train":[{"image":"toy-fit","tokens":["1","2","1","3"]*2}],
          "test":[{"image":"toy-heldout","tokens":["1","2","4","3"]}],
          "docs":[{"image":"toy-language","texte_clair":"ABACABACABACABAC"}],
          "alphabet":"ABC","allowed":{"1":"A","2":"ABC","3":"ABC"},
          "injective":True,"budget":{"top":2,"table_limit":100,"node_limit":100}}
    solver,manifest,digest=prepare(spec)
    sr,_=finish(solver,2)
    assert sr["status"]=="exhaustive" and projections(sr,manifest)[0]["test"][0]["literal"]=="AB?C"
    assert prepare(spec)[2]==digest
    modified=dict(spec,allowed={"1":"A","2":"B","3":"C"})
    assert prepare(modified)[2]!=digest
    try:prepare(dict(spec,test=[{"image":"1879/18790114-Valentin.jpg","tokens":["1"]}]))
    except ValueError:pass
    else:raise AssertionError("quarantine bypass")
    for bad in ([{"image":"toy-duplicate","tokens":spec["train"][0]["tokens"]}],
                [{"image":"toy-clear","tokens":["1"],"expected":"A"}]):
        try:prepare(dict(spec,test=bad))
        except ValueError:pass
        else:raise AssertionError("test leakage accepted")
    return {"status":"OK","old":old,"resumable":a,"one_unit_batches":steps,
            "gateway":{"manifest":digest,"result":sr,"projections":projections(sr,manifest)},
            "scheduler_batches":batches,"cpu_seconds":time.process_time()-start,
            "maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "limits":"Synthetic only. Cached bounds across resumed DFS prefixes; no acceleration over sparse_exact claimed. No real sensor or actual cryptanalysis scheduled."}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
````

### experiments/chatgpt_mix25c_test.json

````json
{
  "cpu_seconds": 0.17737292799999999,
  "gateway": {
    "manifest": "fec321b4b56a57898fde9669307ed910af72320fea5232d8c077cf249f085f25",
    "projections": [
      {
        "mapping": {
          "1": "A",
          "2": "B",
          "3": "C"
        },
        "score": -4.230257394914452,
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
        "score": -4.355946690783712,
        "test": [
          {
            "covered": 3,
            "image": "toy-heldout",
            "literal": "AC?B",
            "n": 4
          }
        ]
      }
    ],
    "result": {
      "bound_lookups": 21,
      "frontier": 0,
      "keys": [
        [
          -4.230257394914452,
          [
            0,
            1,
            2
          ]
        ],
        [
          -4.355946690783712,
          [
            0,
            2,
            1
          ]
        ]
      ],
      "leaves": 2,
      "nodes": 5,
      "pruned": 0,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 15
    }
  },
  "limits": "Synthetic only. Cached bounds across resumed DFS prefixes; no acceleration over sparse_exact claimed. No real sensor or actual cryptanalysis scheduled.",
  "maxrss_kib": 22648,
  "old": {
    "bound_lookups": 14,
    "fixed_variables": 1,
    "free_variables": 3,
    "keys": [
      [
        -1.0,
        [
          0,
          1,
          2,
          3
        ]
      ],
      [
        -3.0,
        [
          0,
          2,
          1,
          3
        ]
      ]
    ],
    "leaves": 2,
    "nodes": 7,
    "pruned": 0,
    "reason": null,
    "status": "exhaustive",
    "table_evals": 13
  },
  "one_unit_batches": 20,
  "resumable": {
    "bound_lookups": 15,
    "frontier": 0,
    "keys": [
      [
        -1.0,
        [
          0,
          1,
          2,
          3
        ]
      ],
      [
        -3.0,
        [
          0,
          2,
          1,
          3
        ]
      ]
    ],
    "leaves": 2,
    "nodes": 7,
    "pruned": 0,
    "reason": null,
    "status": "exhaustive",
    "table_evals": 13
  },
  "scheduler_batches": 7,
  "status": "OK"
}
````

### experiments/chatgpt_mix25c_targets.py

````python
"""Four new facsimiles, frozen numeric geometry and known 42 tables.
No lexical optimization, no new catalogue entries, no full corpus scan.
"""
from pathlib import Path
import csv,json,re,hashlib,collections,time,resource
from chatgpt_mix25b_engine import StrictScope
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
scope=StrictScope(json.loads((E/"chatgpt_mix24_vta_specialized.json").read_text()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def evidence(im,s):
    if scope.blocked({"image":im,"cipher":s}):raise ValueError("excluded")
    return {"image":im,"transcription":s,"sha256":sha(R/"01_Cryptogrammes"/im)}
def main():
    start=time.process_time()
    ads=[evidence("1881/18810929-38.jpg","2596 3686 2428, 24146 35003 9060 21695."),
         evidence("1881/18810930-38.jpg","3686 2527 31047; à 6 8338 pas 6207; j 13045 25565 ou 20214; moi pas 18486 av.11609 s.;mais 10353 6428 13045 14447; j'23267 enc. 5141.")]
    ads[1]["header_note"]="38 with apparent additional/overprinted upper glyphs; identity not certified"
    seqs=[re.findall(r"\b\d{4,5}\b",r["transcription"]) for r in ads]
    counts=collections.Counter(x for seq in seqs for x in seq)
    codes=sorted(counts,key=int)
    bank={}
    for fn in ("77-90-transcriptions.tsv","5225-444-transcriptions.tsv"):
        with (R/"07_Decouvertes/preuves"/fn).open() as f:
            bank[fn]={str(int(x)) for r in csv.DictReader(f,delimiter="\t") for x in re.findall(r"\b\d{4,5}\b",r["chiffre"])}
    bad42=[x for x in codes if not 1<=int(x[-2:])<=42]
    bad61=[x for x in codes if not 1<=int(x[-2:])<=61]
    a14bad=[x for x in codes if not (1<=int(x[:-3])<=26 and 1<=int(x[-3:])<=549)]
    landais=json.loads((E/"chatgpt_key15_landais_key.json").read_text());assert landais["coordinates"]==1345
    models=[]
    for width in (2,3):
        for rev in (False,True):
            for sep in (".","a"):
                hits=[]
                for x in codes:
                    a,b=int(x[:-width]),int(x[-width:])
                    if rev:a,b=b,a
                    tag=f"{a}{sep}{b}"
                    if tag in landais["entries"]:hits.append({"cipher":x,"coord":tag,"entry":landais["entries"][tag]})
                models.append({"suffix_width":width,"reversed":rev,"column_separator":sep,"hits":hits})
    # Two local predictions are hypotheses from clear grammar only.
    predictions=[{"group":"8338","candidate":"heures","context":"à 6 8338 pas 6207","limit":"single local context; time or other unit possible"},
                 {"group":"23267","candidate_class":"vowel-initial verb if j' is literal elision","context":"j'23267 enc. 5141","limit":"j' may be shorthand; no literal value inferred"}]
    bab=evidence("1881/18810818.jpg","c48f318c2 1372 t45j459s.")
    systems={r["nom"]:r for r in json.loads((R/"Audit/donnees/systemes.json").read_text())}
    def table(name):
        return {t:y["texte"] for x,y in zip(*systems[name]["tables"][0])
                for t in x["texte"].split("/") if x["texte"]!="chiffré" and y["texte"]}
    k=table("42");b=table("42b")
    bab["frozen_projections"]={name:"".join(m.get(c,"?") if c.isalnum() else c for c in bab["transcription"])
           for name,m in {"42":k,"42-1881":k|{"a":"g","o":"l","q":"s"},"42b":b,"42bis":b|{"a":"g","o":"l"}}.items()}
    ami=evidence("1881/18810902-AMI.jpg","b. p. mais. un. p. t. p q. p. q. te. sc. te se. b. e. t. di. tou. sui. a. C 26.")
    ami["limit"]="Abbreviation-like mixed clear fragments, no unique expansion; 26 not assumed code."
    print(json.dumps({"series38":{"ads":ads,"occurrences":sum(counts.values()),"distinct":len(codes),
        "repeat_codes":{x:n for x,n in counts.items() if n>1},"shared_between_ads":sorted(set(seqs[0])&set(seqs[1])),
        "incompatible_suffix_01_42":bad42,"incompatible_suffix_01_61":bad61,"incompatible_A14_rank_then_3digits":a14bad,
        "intersections":{f:sorted(set(codes)&c) for f,c in bank.items()},"landais_projections":models,
        "contextual_predictions":predictions,
        "limit":"Reject direct formats only, not all transformations or all book ciphers. Sparse Landais entries; no literal value proved."},
        "BAB":bab,"AMI":ami,
        "source_sha256":{str(p.relative_to(R)) if p.is_relative_to(R) else p.name:sha(p) for p in [
            R/"07_Decouvertes/preuves/77-90-transcriptions.tsv",
            R/"07_Decouvertes/preuves/5225-444-transcriptions.tsv",
            R/"Audit/donnees/systemes.json",E/"chatgpt_key15_landais_key.json"]},
        "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "limits":"Manual transcriptions; no independent review or new confirmations."},ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25c_targets.json

````json
{
  "AMI": {
    "image": "1881/18810902-AMI.jpg",
    "limit": "Abbreviation-like mixed clear fragments, no unique expansion; 26 not assumed code.",
    "sha256": "6f710b47938853a49a625a622cd49784e9f0be4727ef1af2f2aade7bc9c67658",
    "transcription": "b. p. mais. un. p. t. p q. p. q. te. sc. te se. b. e. t. di. tou. sui. a. C 26."
  },
  "BAB": {
    "frozen_projections": {
      "42": "ndmtcbmnf bcaf sdivdioq.",
      "42-1881": "ndmtcbmnf bcaf sdivdioq.",
      "42b": "ndmtcbmnf bcaf sdivdi?q.",
      "42bis": "ndmtcbmnf bcaf sdivdi?q."
    },
    "image": "1881/18810818.jpg",
    "sha256": "e98668ddd7fa25167be1ce16328da669a71852e4960cc0069b346a178ace6628",
    "transcription": "c48f318c2 1372 t45j459s."
  },
  "cpu_seconds": 0.019170458999999973,
  "limits": "Manual transcriptions; no independent review or new confirmations.",
  "maxrss_kib": 25060,
  "series38": {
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
      }
    ],
    "contextual_predictions": [
      {
        "candidate": "heures",
        "context": "à 6 8338 pas 6207",
        "group": "8338",
        "limit": "single local context; time or other unit possible"
      },
      {
        "candidate_class": "vowel-initial verb if j' is literal elision",
        "context": "j'23267 enc. 5141",
        "group": "23267",
        "limit": "j' may be shorthand; no literal value inferred"
      }
    ],
    "distinct": 21,
    "incompatible_A14_rank_then_3digits": [
      "2596",
      "3686",
      "11609",
      "21695",
      "25565",
      "31047",
      "35003"
    ],
    "incompatible_suffix_01_42": [
      "2596",
      "3686",
      "9060",
      "10353",
      "13045",
      "14447",
      "18486",
      "21695",
      "23267",
      "24146",
      "25565",
      "31047"
    ],
    "incompatible_suffix_01_61": [
      "2596",
      "3686",
      "18486",
      "21695",
      "23267",
      "25565"
    ],
    "intersections": {
      "5225-444-transcriptions.tsv": [],
      "77-90-transcriptions.tsv": []
    },
    "landais_projections": [
      {
        "column_separator": ".",
        "hits": [],
        "reversed": false,
        "suffix_width": 2
      },
      {
        "column_separator": "a",
        "hits": [],
        "reversed": false,
        "suffix_width": 2
      },
      {
        "column_separator": ".",
        "hits": [],
        "reversed": true,
        "suffix_width": 2
      },
      {
        "column_separator": "a",
        "hits": [],
        "reversed": true,
        "suffix_width": 2
      },
      {
        "column_separator": ".",
        "hits": [],
        "reversed": false,
        "suffix_width": 3
      },
      {
        "column_separator": "a",
        "hits": [],
        "reversed": false,
        "suffix_width": 3
      },
      {
        "column_separator": ".",
        "hits": [
          {
            "cipher": "10353",
            "coord": "353.10",
            "entry": {
              "Mercenairement": [
                "chatgpt_key15_landais.json"
              ]
            }
          }
        ],
        "reversed": true,
        "suffix_width": 3
      },
      {
        "column_separator": "a",
        "hits": [
          {
            "cipher": "2428",
            "coord": "428a2",
            "entry": {
              "Possessif": [
                "chatgpt_landais14_messages_extended.py"
              ]
            }
          },
          {
            "cipher": "6428",
            "coord": "428a6",
            "entry": {
              "Possible": [
                "chatgpt_landais14_messages_extended.py"
              ]
            }
          }
        ],
        "reversed": true,
        "suffix_width": 3
      }
    ],
    "limit": "Reject direct formats only, not all transformations or all book ciphers. Sparse Landais entries; no literal value proved.",
    "occurrences": 23,
    "repeat_codes": {
      "13045": 2,
      "3686": 2
    },
    "shared_between_ads": [
      "3686"
    ]
  },
  "source_sha256": {
    "07_Decouvertes/preuves/5225-444-transcriptions.tsv": "07acaca7a9dee6561a45f7466d2677ff261a720385e586d6c8e5506d18b6986a",
    "07_Decouvertes/preuves/77-90-transcriptions.tsv": "910b827bfbbffc65bf42e66ed15015fd9afe99f4e02a8931f98477a59afe3a68",
    "Audit/donnees/systemes.json": "e6946a386667f4c480fb76fd0ab83fcc3fe26eef5063f6345d7ab8e191d1339e",
    "chatgpt_key15_landais_key.json": "628272ec6efb8ab2657d89393c3f2f134cd21da4c438b0284b79c3393edf6caf"
  }
}
````

### reports/chatgpt-mix25c-reprise-exacte.sha256

````text
d56297dea0751ff81e6f1dc5126666df870ec9f5fc78802b7a5052c2fe8d7f45  experiments/chatgpt_mix25c_resume.py
1d4adf75e57f0f516ac9b160ab11991b2040f91ef76b7a49f3753414eee5cb2c  experiments/chatgpt_mix25c_gateway.py
f4126c37f57957039b57aec5f23cf21c6b274d953ff8497c7e1fa41c20a0503d  experiments/chatgpt_mix25c_test.py
975f6121c1bab028d55a45a8387f3da619d5a1c2e3e9a89850c975d023cc2dab  experiments/chatgpt_mix25c_test.json
03b901ce8e078bd6e1fbced646f7f48196f5f04985e75cf0981221396731724c  experiments/chatgpt_mix25c_targets.py
b7fdaa4f9c774e528323fc29c080cd81590dc64ac29760715aa261adaad50b82  experiments/chatgpt_mix25c_targets.json
16808e459fa6fcd33ae897063166d016f95a1a7da72798c940c17f5d4bb05416  reports/chatgpt-mix25c-reprise-exacte.md
````

