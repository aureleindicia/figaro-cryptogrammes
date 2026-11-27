# Complément MIX25e — fusion linguistique reprenable et discriminants numériques

27 novembre 2026. Tête de départ 4ba28c489e286370ec9f8f57af70a85100faa115 confirmée. MIX25-BENCH et MIX25-FAMILIES restent revendiquées par ChatGPT; NUM1900-MATIN et KEY15-BOOK restent réservées à Codex, absent. Aucune sollicitation, réassignation, nouvelle campagne ou reprise des validations 021–025. AGENTS/ETAT, nouveaux modules et JSON utiles examinés. Dernière mesure utilisateur 33 °C, capteur natif 0 octet et marqueur PAUSE présent. Aucun calcul lourd autorisé ou lancé, aucun auxiliaire relancé. Catalogue de référence 295 confirmations, aucune édition de l'original ni de l'archive VTA.

## Fusion des modèles linguistiques

Nouveaux modules chatgpt_mix25e_fusion.py et chatgpt_mix25e_gateway.py. Les fichiers publiés antérieurement restent intacts.

- Fusion consomme les deltas immuables de la compilation 25d, partitionnés par longueur du n-gramme et deux premiers caractères du contexte. Toutes les continuations d'un contexte demeurent dans le même bloc. Le curseur des deltas, les retenues de fusion par niveau, les blocs finalisés, les totaux de caractères et les compteurs d'opérations sont scellés dans le checkpoint. Fusion par retenues binaires des blocs d'une même partition; un lot disperse un delta borné, traite une retenue, ou finalise une partition. Addition d'entiers sans modification de l'objectif. Pas de nouveau comptage de textes ni de fusion intégrale en mémoire à chaque reprise.
- ShardedLM charge les partitions à la demande, vérifie leurs SHA256 et calcule les totaux de contexte au chargement, conserve un LRU borné. Même formule de lissage que HistoricalLM; une partition absente de l'inventaire signifie zéro compte, un fichier référencé manquant/corrompu est une erreur. Identité scellée du corpus compilé et des paramètres; refus de modèle incomplet. Le modèle garde le nombre de signes et les IDs de langue.
- La passerelle 25e réemploie le filtrage strict 25d, l'archive VTA vérifiée, le manifeste des domaines et des sources, et intègre le modèle partitionné au solveur exact compact. L'identité de recherche lie manifeste, compilation et fusion. Nouvelle garde à chaque lot; cache effacé entre lots pour ne pas masquer une corruption survenue entre commits. Les anciens formats de compilation 25d et de recherche 25c ne sont pas modifiés; fusion sur un état compilé 25d, pas de migration silencieuse d'un état de recherche vers un nouveau manifeste.
- L'ordonnanceur est effectivement appelé pour la fusion et la recherche, mais uniquement testé avec horloge/capteur fictifs. L'interruption ne modifie pas le checkpoint entrant. Les blocs orphelins éventuels ne sont pas effacés.

Limites : une partition peut dépasser la limite de taille du magasin, auquel cas refus complet et non troncature; subdivision supplémentaire nécessaire pour un grand alphabet/ordre ou gros contexte. Un lot de dispersion peut écrire plusieurs blocs, fusionner deux blocs entiers, et copier un pointeur de taille croissante; durée et RAM non garanties pour de grandes entrées. Le modèle charge les blocs par nombre et non budget exact d'octets; coût d'E/S et de fsync potentiellement supérieur. L'inventaire des documents et la normalisation restent bornés comme en 25d; la garde est coopérative, non une préemption. Les empreintes détectent la corruption accidentelle et ne sont pas une authentification hostile; l'intégrité de tous les blocs est vérifiée à leur lecture, non par un audit global à chaque reprise. Validation réelle du stockage Android, du capteur et d'un grand corpus toujours absente. Ne pas activer un lot lourd.

## Contrôle effectivement exécuté

Commande : (ulimit -t 1; PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 6 python experiments/chatgpt_mix25e_test.py).
Premier essai avec deux messages historiques entiers et davantage de lectures interrompu par Killed, code 137, sans sortie valide. Cause exacte non démontrée (plafond CPU imposé, environnement et ressources possibles). Ne pas relancer ce test ni augmenter les bornes thermiques. Réduction du jeu de vérification uniquement, pas du domaine de recherche du moteur. Second essai réussi, JSON conservé.

Onze lettres historiques (JEUDI extrait de VE 01/11/1887; LETTRE extrait de 70-71 07/05/1897), deux sources distinctes et déjà connues. Sept lots de compilation; 46 lots de fusion (horloge simulée au premier lot réel de l'ordonnanceur, autres lots appelés directement pour l'oracle). Quinze partitions, cinq fusions, 49 entrées lues et 47 écrites selon compteurs instrumentés (comptes de dictionnaire, pas octets ni E/S physiques). Les 29 fenêtres contrôlées, incluant toutes les fenêtres observées et cinq fenêtres ajoutées, donnent exactement les probabilités du modèle en mémoire. Rejet modèle inachevé, état préservé en cas de garde interrompue, rejet Valentin et bloc altéré. Les tests de migration et de corruption plus étendus de 25d ne sont pas rejoués.

Recherche synthétique restreinte sur trois symboles : mêmes trois clés classées, scores exacts (dont ex aequo à -27,618831975690288), 28 évaluations de table, 10 nœuds, 6 feuilles, 38 consultations, 5 lots des deux côtés, statut exhaustif dans ce domaine. Aucune accélération revendiquée.

Neuf extraits de 12 positions des projections historiques sauvegardées dans MIX25b (42bis, B-correspondance, LC15; initiale/local/pénalisée), scores exactement identiques entre HistoricalLM et ShardedLM. Les inconnus interrompent le contexte; ne pas comparer des scores de couverture différente. Ce ne sont ni de nouveaux déchiffrements ni des témoins prospectifs; corpus minuscule délibérément non calibré. Les références et les résultats antérieurs sur la totalité des annonces restent inchangés. Par exemple, B initiale 31/34 corrects, local/pénalisé 30/34, mais les trois extraits reçoivent le même score; le score miniature ne départage pas ces clés. Aucun nouveau taux de faux positifs établi. CPU 0,410265 s, RSS 24440 KiB sur ce second test. Pas de gain chronométré à grande échelle.

## Série 38 : nouvelles contraintes, pas de lecture confirmée

Réemploi strict du JSON 25d (65 occurrences, 56 codes, six fac-similés déjà transcrits). Un contrôle de suffixes de fichier n'a pas identifié de septième image nommée 38; ce n'est pas un criblage des alias ou des journaux non disponibles.

Les six annonces sont connectées par un graphe de sept paires de dates partageant au moins un code. Les sept codes partagés entre dates restent ceux déjà documentés; la paire 30/09–18/10 partage 2527, 3686, 23267. Le 29/09 relie notamment le 24/10 par 2428, le 13/10 est relié par 36427 au 18/10. Ce réseau renforce une parenté documentaire, pas la preuve d'une clé ou de correspondants indépendants. Test rétrospectif de mise à l'écart d'une date : respectivement 3/7, 4/15, 1/10, 4/16, 2/12, 1/4 codes distincts revus dans une autre annonce; 15 incidences sur 64 distinctes par annonce. Ce n'est pas une prédiction de texte ni un taux de réussite indépendant.

Nouveau mécanisme discriminé : segmentation exhaustive, sans score linguistique, de chaque groupe de chiffres en valeurs alphabétiques 1–26 sous trois conventions déclarées.

| Convention | Codes impossibles /56 | Codes à plusieurs segmentations |
|---|---:|---:|
| 1–26 sans zéro initial | 12 | 33 |
| 1–26, zéros initiaux optionnels | 7 | 39 |
| 1–25, zéros initiaux optionnels | 7 | 35 |

Sept contre-exemples communs aux conventions avec zéro initial : 5240, 9005, 9060, 17240, 23010, 35003, 35370. Cela élimine précisément ces grammaires si tous les groupes sont des concaténations de valeurs alphabétiques; cela n'élimine pas toutes les compositions numériques, les valeurs zéro signifiantes, les répertoires de mots ou les transformations. Dans les trois conventions 8338 n'a que la segmentation 8/3/3/8 (HCCH sous 1=A). Une règle plus générale de tokens non vides de chiffres donnant chacun une seule lettre ne peut produire HEURES (six lettres pour quatre chiffres). Donc HEURES, si confirmé, implique une expansion, un mot/phrase entier ou un autre mécanisme; il ne constitue pas un ancrage confirmé et reste unique.

Nouveau discriminant conditionnel de préfixe : 23267 (deux J'), 26352 (J'), 24146 et 21055 (Je) partagent le premier chiffre 2. Si ce chiffre détermine l'initiale du mot et si Je/J' respectent strictement l'élision, les deux classes imposent une exception ou H (distinction h aspiré/muet). On ne peut donc pas simplement assigner une consonne ou voyelle ordinaire à ce préfixe. Abréviations et mots composés possibles, pas de rejet de tous les répertoires. Les contraintes alphabétiques conditionnelles de 25d restent conservées; aucun mot attribué. Les 1345 coordonnées Landais n'ont pas été rescannées, aucun nouvel indice de livre justifiant une répétition.

## Deux nouveaux fac-similés voisins de 1881

Ciblage métadonnées/cataloque: sans clair publié et absents du catalogue au ciblage. Contrôle de clés figées, aucun réglage local, l/1/i incertains. Empreintes/transcriptions/projections dans chatgpt_mix25e_targets.json.

- 07/10/1881, https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811007.jpg : Nljr sjvpla 17. ladedm ? lmjdt. sivqivqt. vq lrjrcl. t. p. m. (en-tête non inclus). Atbash et 42-1881 négatifs. 17 n'est pas supposé chiffré sans preuve; le projecteur Atbash marque ses chiffres inconnus.
- LC15 18/10/1881, https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811018-LC15.jpg : w2o7l4t9b8eiv9otw4pasdde7btnte9vo. LC15 et 42-1881 gelées négatives, pas de nouvelle valeur. Ne pas conclure à l'impossibilité d'une autre variante.

Script de série et cibles CPU 0,006584 s, RSS 21684 KiB, aucune recherche prolongée. Aucun nouveau candidat fort. Anglais 09/06/1881 et LB48 restent en attente; le transfert négatif 42 supplémentaire ne tranche pas l→O et 1→U, dont les contre-exemples antérieurs sont maintenus. Jane 229/230, 52 observées, 38 ancres,14 supplémentaires,28 absentes, 1925 non segmenté; troisième témoin indépendant nécessaire. NUM1900: 11 correspondances Codex,23=L/V,21=H proposé,15 inconnu et chiffre détérioré, lettre du Matin non retrouvée. A14, OPQ, Linette,5/Souci,MIG/BMA,M1,V/BODI,AIM et autres familles: acquis préservés, aucune nouvelle preuve indépendante dans cette phase. Ne pas refaire les criblages réfutés. VTA et Valentin exclus, aucune donnée spécialisée dans la compilation ou les scores.

## Reprise différée

- Vérifier le verrou, les écritures atomiques, fsync, les interruptions et le contrôle de mesure sur stockage partagé avant toute charge lourde. Pas de nouveau diagnostic invasif du capteur; il reste absent. Développer une subdivision de partition et une fusion de blocs bornée en octets, sans réduire les espaces; mesure d'E/S, octets réécrits, taille cumulée et CPU/RSS sur mêmes corpus, sans comparer scores de couverture/objectifs différents.
- Manifeste de correspondances et attestations de non-exposition avant sélection; corpus multilingue calibré, benchmark prospectif et ablations (caches, KL, collision, recuit) non exécutés. Évaluation de la convergence, faux positifs et transferts, pas de promotion des modèles miniatures. Toutes les tâches différées restent ouvertes.
- Pour 38, rechercher une nouvelle occurrence réellement discriminante de 8338, 23267, 3686, ou un témoin historique de composition numérique; préserver l'incertitude d'en-tête. Ne pas assimiler répétition à valeur. Reprendre les protocoles des autres familles selon hypothèse nouvelle, revue indépendante requise pour tout candidat.
- Aucun indice concret nouveau des auxiliaires, aucun essai ou nouveau profil. Codex absent et réservé; pas de message. Dernière mesure humaine 33 °C, capteur natif vide; pause intensive maintenue, seuils 40/40,5/39. 295 confirmations inchangées; programme ouvert.

## Annexes reproductibles

### experiments/chatgpt_mix25e_fusion.py

````python
"""Checkpointed reduction of MIX25d language deltas into context shards.
Pure integer addition; preserves HistoricalLM smoothing and document boundaries.
No live launcher. Large shards fail closed, never drop counts.
"""
from collections import OrderedDict,Counter
from copy import deepcopy
import math
from chatgpt_mix25d_store import seal,unseal,encode,digest

class Fusion:
    def __init__(self,compiler,compiled):
        s=unseal(compiled)
        if not s["finished"] or s["source_id"]!=compiler.source_id or s["active"] is not None or s["doc"]!=len(compiler.rows):
            raise ValueError("unfinished or foreign compilation")
        self.store=compiler.store;self.order=compiler.order;self.alphabet=compiler.alphabet
        self.alpha=compiler.alpha;self.ids=list(s["ids"]);self.characters=s["characters"]
        self.refs=tuple(s["deltas"]);self.source=compiled["sha256"]
        self.identity=digest(encode({"source":self.source,"version":1,"order":self.order,
             "alphabet":self.alphabet,"alpha":self.alpha}))
    def initial(self):
        return seal({"version":1,"identity":self.identity,"cursor":0,"pending":[],
            "levels":{},"final":{},"characters":0,"unigrams":0,"phase":"scatter",
            "merges":0,"entries_read":0,"entries_written":0})
    def validate(self,cp):
        s=unseal(cp)
        if s.get("version")!=1 or s.get("identity")!=self.identity:raise ValueError("foreign fusion state")
        return s
    def shard(self,g):
        # All continuations of a given context go in the same shard.
        return str(len(g))+":"+(g[:-1][:2] or "_")
    def scatter(self,ref,guard):
        d=self.store.get(ref);buckets={}
        if type(d["characters"]) is not int or d["characters"]<1 or len(d["counts"])!=self.order:
            raise ValueError("invalid delta")
        for n,counts in enumerate(d["counts"],1):
            for g,v in counts.items():
                guard()
                if len(g)!=n or any(c not in self.alphabet for c in g) or type(v) is not int or v<1:
                    raise ValueError("invalid count")
                buckets.setdefault(self.shard(g),{})[g]=v
        u=sum(d["counts"][0].values())
        if u!=d["characters"]:raise ValueError("unigram total mismatch")
        return buckets,d["characters"],u
    def merge(self,a,b,guard):
        x=self.store.get(a);y=self.store.get(b)
        if not isinstance(x,dict) or not isinstance(y,dict):raise ValueError("invalid shard")
        out=Counter(x)
        for k,v in y.items():
            guard();out[k]+=v
        guard()
        return self.store.put(dict(out)),len(x)+len(y),len(out)
    def batch(self,cp,guard):
        guard();s=deepcopy(self.validate(cp))
        if s["phase"]=="done":return cp,True
        if s["phase"]=="scatter":
            # A pending carry is represented by (shard, level, ref).
            # Each batch performs at most one carry or scatters one bounded delta.
            if s["pending"]:
                bucket,level,ref=s["pending"].pop(0)
                slots=s["levels"].setdefault(bucket,{})
                tag=str(level)
                if tag in slots:
                    h,n,m=self.merge(slots.pop(tag),ref,guard)
                    s["pending"].insert(0,[bucket,level+1,h])
                    s["merges"]+=1;s["entries_read"]+=n;s["entries_written"]+=m
                else:slots[tag]=ref
            elif s["cursor"]<len(self.refs):
                b,n,u=self.scatter(self.refs[s["cursor"]],guard)
                for k,v in sorted(b.items()):
                    guard();s["pending"].append([k,0,self.store.put(v)])
                    s["entries_written"]+=len(v)
                s["entries_read"]+=sum(map(len,b.values()))
                s["cursor"]+=1;s["characters"]+=n;s["unigrams"]+=u
            else:
                if s["characters"]!=self.characters or s["unigrams"]!=self.characters:
                    raise ValueError("inconsistent corpus totals")
                s["phase"]="finalize"
        elif s["phase"]=="finalize":
            todo=sorted(s["levels"])
            if not todo:
                s["phase"]="done"
            else:
                k=todo[0];slots=s["levels"][k]
                levels=sorted(slots,key=int)
                if len(levels)==1:
                    s["final"][k]=slots[levels[0]];del s["levels"][k]
                else:
                    a,b=levels[:2];h,n,m=self.merge(slots[a],slots[b],guard)
                    del slots[a];slots[b]=h
                    s["merges"]+=1;s["entries_read"]+=n;s["entries_written"]+=m
        else:raise ValueError("unknown fusion phase")
        return seal(s),s["phase"]=="done"
    def model(self,cp,guard,capacity=4):
        s=self.validate(cp)
        if s["phase"]!="done" or s["cursor"]!=len(self.refs) or s["pending"] or s["levels"]:
            raise ValueError("incomplete fusion")
        if s["characters"]!=self.characters:raise ValueError("wrong character count")
        return ShardedLM(self,s["final"],guard,capacity)
    def scheduled_batch(self,scheduler,job,manifest_sha):
        identity=digest(encode({"manifest":manifest_sha,"fusion":self.identity}))
        return scheduler.run_one(job,identity,self.initial(),self.batch)

class ShardedLM:
    """Lazy probability queries; bounded LRU by number of verified blocks.
    Context totals computed once on load, not by scanning each query.
    """
    def __init__(self,fusion,refs,guard,capacity):
        if type(capacity) is not int or capacity<1:raise ValueError("invalid cache")
        self.fusion=fusion;self.refs=dict(refs);self.guard=guard
        self.capacity=capacity;self.cache=OrderedDict();self.loads=0
        self.alphabet=fusion.alphabet;self.order=fusion.order
        self.alpha=fusion.alpha;self.characters=fusion.characters;self.ids=list(fusion.ids)
    def load(self,g):
        k=self.fusion.shard(g)
        if k not in self.refs:return {},{}
        if k not in self.cache:
            self.guard();counts=self.fusion.store.get(self.refs[k]);totals=Counter()
            for word,n in counts.items():
                self.guard()
                if self.fusion.shard(word)!=k or type(n) is not int or n<1 or any(c not in self.alphabet for c in word):
                    raise ValueError("corrupt shard")
                totals[word[:-1]]+=n
            self.cache[k]=(counts,totals);self.loads+=1
            if len(self.cache)>self.capacity:self.cache.popitem(last=False)
        self.cache.move_to_end(k);return self.cache[k]
    def probability(self,window):
        s="".join(window)[-self.order:]
        if not s or any(c not in self.alphabet for c in s):raise ValueError("bad window")
        c,_=self.load(s[-1]);p=(c.get(s[-1],0)+1)/(self.characters+len(self.alphabet))
        for n in range(2,len(s)+1):
            g=s[-n:];c,t=self.load(g);p=(c.get(g,0)+self.alpha*p)/(t.get(g[:-1],0)+self.alpha)
        return p
    def step(self,window):return math.log(self.probability(window))
````

### experiments/chatgpt_mix25e_gateway.py

````python
"""Integrate sharded probabilities with the existing compact exact solver.
A fresh guard is installed for every cooperative batch. No live CLI.
"""
from pathlib import Path
from chatgpt_mix25d_gateway import prepare as prepare_d
from chatgpt_mix25d_store import CompactExact,encode,digest
from chatgpt_mix25e_fusion import Fusion
from chatgpt_mix25_factor import language_factors
from chatgpt_mix25c_resume import ResumableExact
E=Path(__file__).resolve().parent

def prepare(spec,store):
    compiler,manifest,_=prepare_d(spec,store)
    manifest["code"].update({f:digest((E/f).read_bytes()) for f in
        ("chatgpt_mix25e_fusion.py","chatgpt_mix25e_gateway.py")})
    return compiler,manifest,digest(encode(manifest))

def build(compiler,compiled,fused,manifest,manifest_sha,guard,capacity=4):
    guard()
    if digest(encode(manifest))!=manifest_sha:raise ValueError("manifest changed")
    if compiler.source_id!=manifest["compiler_id"] or compiler.rows!=manifest["spec"]["docs"] or compiler.alphabet!=manifest["spec"]["alphabet"] or compiler.order!=3:
        raise ValueError("compiler mismatch")
    fusion=Fusion(compiler,compiled);lm=fusion.model(fused,guard,capacity)
    spec=manifest["spec"];symbols=manifest["symbols"];ix={x:i for i,x in enumerate(symbols)}
    model=language_factors([[ix[x] for x in r["tokens"]] for r in spec["train"]],
                           manifest["domains"],spec["alphabet"],lm.step,mode="substitution",order=3,
                           injective=spec["injective"])
    guard()
    return GuardedExact(CompactExact(ResumableExact(model,**spec["budget"]),compiler.store),lm),digest(encode({
        "manifest":manifest_sha,"compiled":compiled["sha256"],"fused":fused["sha256"],"codec":1}))

class GuardedExact:
    def __init__(self,exact,lm):self.exact=exact;self.lm=lm
    def initial(self):return self.exact.initial()
    def batch(self,cp,guard,units=16):
        # Cache is intentionally per batch: disk corruption between commits
        # must not be hidden by a stale cached block.
        self.lm.guard=guard;self.lm.cache.clear()
        try:return self.exact.batch(cp,guard,units)
        finally:self.lm.cache.clear();self.lm.guard=lambda:(_ for _ in ()).throw(RuntimeError("no batch guard"))
    def result(self,cp):return self.exact.result(cp)
    def scheduled_batch(self,scheduler,job,manifest_sha,units=16):
        return scheduler.run_one(job,manifest_sha,self.initial(),lambda cp,g:self.batch(cp,g,units))
````

### experiments/chatgpt_mix25e_test.py

````python
"""One tiny deterministic fusion/integrity and historical score replay test."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,time,resource,math
from chatgpt_mix25d_store import Blocks,encode,unseal
from chatgpt_mix25e_gateway import prepare,build
from chatgpt_mix25d_gateway import build_search
from chatgpt_mix25e_fusion import Fusion
from chatgpt_mix25_lm import HistoricalLM
from thermal.scheduler import Scheduler,Paused,read_json
E=Path(__file__).resolve().parent

def reject(fn,errors=(ValueError,FileNotFoundError)):
    try:fn()
    except errors:return
    raise AssertionError("unexpected success")

def finish(worker,cp,units=None):
    for i in range(500):
        cp,done=worker.batch(cp,lambda:None) if units is None else worker.batch(cp,lambda:None,units)
        cp=json.loads(encode(cp))
        if done:return cp,i+1
    raise AssertionError("batch cap")

def run():
    start=time.process_time()
    # Two short known historical messages, not new independent benchmark.
    docs=[{"image":"1887/18871101-VE.jpg","texte_clair":"JEUDI"},
          {"image":"1897/18970507-70-71.jpg","texte_clair":"LETTRE"}]
    spec={"train":[{"image":"toy-fit","tokens":["1","2","1","3"]*2}],
          "test":[{"image":"toy-heldout","tokens":["1","2","4","3"]}],
          "docs":docs,"alphabet":"ABCDEFGHIJKLMNOPQRSTUVWXYZ",
          "allowed":{"1":"A","2":"BCD","3":"BCD"},"injective":True,
          "budget":{"top":3,"table_limit":100,"node_limit":100}}
    with TemporaryDirectory() as d:
        root=Path(d);store=Blocks(root)
        compiler,manifest,mid=prepare(spec,store)
        compiled,compile_batches=finish(compiler,compiler.initial(),4)
        f=Fusion(compiler,compiled)
        reject(lambda:f.model(f.initial(),lambda:None))
        clock=[100.]
        def sensor():
            clock[0]+=.001
            return {"temperature":33.,"monotonic":clock[0]}
        scheduler=Scheduler(root,sensor,clock=lambda:clock[0])
        (root/"PAUSE").touch()
        reject(lambda:f.scheduled_batch(scheduler,"fusion",mid),(Paused,))
        (root/"PAUSE").unlink()
        assert f.scheduled_batch(scheduler,"fusion",mid)["status"]=="checkpointed"
        cp=read_json(root/"fusion.checkpoint.json",None)["checkpoint"]
        snapshot=encode(cp)
        reject(lambda:f.batch(cp,lambda:(_ for _ in ()).throw(Paused("interrupt"))),(Paused,))
        assert encode(cp)==snapshot
        # reconstruct from same immutable compilation, resume in tiny units
        f=Fusion(compiler,compiled);done,batches=finish(f,cp)
        lm=f.model(done,lambda:None,capacity=32)
        ref=HistoricalLM(docs,compiler.scope,alphabet=spec["alphabet"],order=3)
        assert lm.characters==ref.characters and lm.ids==ref.ids
        # Every observed ngram and several unseen contexts, exact probability.
        words=set().union(*(set(c) for c in ref.count))|{"ZZZ","ABC","AAA","X","AX"}
        for w in sorted(words):assert lm.probability(w)==ref.probability(w)
        # Reuse saved historical projections; no key fitting or test selection.
        old=json.loads((E/"chatgpt_mix25b_bench.json").read_text())["cases"]
        replays={}
        def score(m,text):
            ctx="";v=0.;n=0
            for c in text.upper():
                if c not in spec["alphabet"]:
                    ctx="";continue
                ctx=(ctx+c)[-3:];v+=m.step(ctx);n+=1
            return v,n
        for name in ("42bis","B-correspondance","LC15"):
            rows=[]
            for kind in ("initial_test","baseline_test","penalized_test"):
                r=old[name][kind][0];p=r["literal"][:12]
                a=score(ref,p);b=score(lm,p);assert a==b
                rows.append({"kind":kind,"image":r["image"],"score":a[0],"prefix":p,"scored_letters":a[1],
                    "saved_correct":r["correct"],"saved_covered":r["covered"],"n":r["n"]})
            replays[name]=rows
        # A missing immutable shard is an error, not an unseen context.
        h=unseal(done)["final"]["1:_"];path=store.path(h);raw=path.read_bytes()
        path.write_bytes(raw+b" ")
        reject(lambda:f.model(done,lambda:None).probability("A"))
        path.write_bytes(raw)
        reject(lambda:prepare(dict(spec,test=[{"image":"1879/18790114-Valentin.jpg","tokens":["1"]}]),store))
        # Same exact search, same original score objective, no live launch.
        a,aid=build(compiler,compiled,done,manifest,mid,lambda:None)
        b,bid=build_search(compiler,compiled,manifest,mid,lambda:None)
        ca,na=finish(a,a.initial(),8);cb,nb=finish(b,b.initial(),8)
        ra=a.result(ca);rb=b.result(cb)
        assert ra==rb and ra["status"]=="exhaustive"
        fs=unseal(done)
        return {"status":"OK","language":{"characters":ref.characters,"ids":ref.ids,
           "probability_checks":len(words),"compile_batches":compile_batches,"fusion_batches":batches+1,
           "shards":len(fs["final"]),"merges":fs["merges"],"entries_read":fs["entries_read"],"entries_written":fs["entries_written"]},
           "exact":{"result":ra,"sharded_batches":na,"old_batches":nb},
           "historical_score_replays":replays,"cpu_seconds":time.process_time()-start,
           "maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
           "limits":"Tiny historical language sample and exposed historical projections, same score only; no accuracy improvement or independent final test. Unknowns reset context; do not compare scores across different coverage. Fake sensor and temporary filesystem only."}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
````

### experiments/chatgpt_mix25e_test.json

````json
{
  "cpu_seconds": 0.41026507900000003,
  "exact": {
    "old_batches": 5,
    "result": {
      "bound_lookups": 38,
      "frontier": 0,
      "keys": [
        [
          -27.618831975690288,
          [
            0,
            1,
            3
          ]
        ],
        [
          -27.618831975690288,
          [
            0,
            2,
            3
          ]
        ],
        [
          -27.73661501134667,
          [
            0,
            3,
            1
          ]
        ]
      ],
      "leaves": 6,
      "nodes": 10,
      "pruned": 0,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 28
    },
    "sharded_batches": 5
  },
  "historical_score_replays": {
    "42bis": [
      {
        "image": "1883/18830228-7.jpg",
        "kind": "initial_test",
        "n": 77,
        "prefix": "MADEME?EA?EU",
        "saved_correct": 70,
        "saved_covered": 73,
        "score": -28.767217819129467,
        "scored_letters": 10
      },
      {
        "image": "1883/18830228-7.jpg",
        "kind": "baseline_test",
        "n": 77,
        "prefix": "MADEME?EA?EM",
        "saved_correct": 54,
        "saved_covered": 73,
        "score": -30.658068191001753,
        "scored_letters": 10
      },
      {
        "image": "1883/18830228-7.jpg",
        "kind": "penalized_test",
        "n": 77,
        "prefix": "MADEME?EA?EB",
        "saved_correct": 63,
        "saved_covered": 73,
        "score": -30.658068191001753,
        "scored_letters": 10
      }
    ],
    "B-correspondance": [
      {
        "image": "1883/18830119-B.jpg",
        "kind": "initial_test",
        "n": 34,
        "prefix": "COURA?ETADOR",
        "saved_correct": 31,
        "saved_covered": 31,
        "score": -34.44720087848727,
        "scored_letters": 11
      },
      {
        "image": "1883/18830119-B.jpg",
        "kind": "baseline_test",
        "n": 34,
        "prefix": "AOURA?ETADOR",
        "saved_correct": 30,
        "saved_covered": 31,
        "score": -34.44720087848727,
        "scored_letters": 11
      },
      {
        "image": "1883/18830119-B.jpg",
        "kind": "penalized_test",
        "n": 34,
        "prefix": "AOURA?ETADOR",
        "saved_correct": 30,
        "saved_covered": 31,
        "score": -34.44720087848727,
        "scored_letters": 11
      }
    ],
    "LC15": [
      {
        "image": "1880/18801003-LC15.jpg",
        "kind": "initial_test",
        "n": 30,
        "prefix": "VERILETAVMAD",
        "saved_correct": 21,
        "saved_covered": 29,
        "score": -35.56230868589347,
        "scored_letters": 12
      },
      {
        "image": "1880/18801003-LC15.jpg",
        "kind": "baseline_test",
        "n": 30,
        "prefix": "VERILETAVRAN",
        "saved_correct": 16,
        "saved_covered": 29,
        "score": -35.68009172154986,
        "scored_letters": 12
      },
      {
        "image": "1880/18801003-LC15.jpg",
        "kind": "penalized_test",
        "n": 30,
        "prefix": "VERDLETAVRAN",
        "saved_correct": 17,
        "saved_covered": 29,
        "score": -35.79787475720624,
        "scored_letters": 12
      }
    ]
  },
  "language": {
    "characters": 11,
    "compile_batches": 7,
    "entries_read": 49,
    "entries_written": 47,
    "fusion_batches": 46,
    "ids": [
      "1887/18871101-VE.jpg",
      "1897/18970507-70-71.jpg"
    ],
    "merges": 5,
    "probability_checks": 29,
    "shards": 15
  },
  "limits": "Tiny historical language sample and exposed historical projections, same score only; no accuracy improvement or independent final test. Unknowns reset context; do not compare scores across different coverage. Fake sensor and temporary filesystem only.",
  "maxrss_kib": 24440,
  "status": "OK"
}
````

### experiments/chatgpt_mix25e_targets.py

````python
"""New structural discriminants on six saved 38 ads and two facsimiles.
No lexical fitting, no broad search, no catalogue changes."""
import json,re,hashlib,collections,string,time,resource
from pathlib import Path
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25_scope import canon
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def parses(s,bank):
    # Number of complete segmentations, plus one example. No language score.
    dp=[0]*(len(s)+1);dp[0]=1;example={0:[]}
    for i in range(len(s)):
        if not dp[i]:continue
        for t in (s[i:i+1],s[i:i+2]) if i+1<len(s) else (s[i:i+1],):
            if t not in bank:continue
            j=i+len(t);dp[j]+=dp[i]
            example.setdefault(j,example[i]+[t])
    return {"paths":dp[-1],"example":example.get(len(s))}
def main():
    start=time.process_time()
    src=E/"chatgpt_mix25d_series38.json";data=json.loads(src.read_text())
    scope=StrictScope(json.loads((E/"chatgpt_mix24_vta_specialized.json").read_text()))
    ads=data["ads"];sets=[]
    for r in ads:
        assert not scope.blocked({"image":r["image"],"cipher":r["transcription"]})
        sets.append(set(re.findall(r"\b\d{4,5}\b",r["transcription"])))
    codes=sorted(set.union(*sets),key=int)
    assert len(codes)==56
    models={}
    for name,bank in (("canonical_1_26",{str(i) for i in range(1,27)}),
                      ("one_or_two_padded_1_26",{str(i) for i in range(1,27)}|{f"{i:02}" for i in range(1,27)}),
                      ("one_or_two_padded_1_25",{str(i) for i in range(1,26)}|{f"{i:02}" for i in range(1,26)})):
        rows={c:parses(c,bank) for c in codes}
        models[name]={"impossible":[c for c,r in rows.items() if not r["paths"]],
                      "ambiguous":sum(r["paths"]>1 for r in rows.values()),"8338":rows["8338"]}
    # 8338 has at most four letters under any nonempty digit-token -> one
    # letter grammar. Cannot be HEURES (6), even with arbitrary digit values.
    assert len("8338")<len("HEURES")
    # Leave-one-document-out structural transfer: exact code identity only.
    # All six documents already exposed; no blind prospective test.
    held=[]
    for i,a in enumerate(sets):
        rest=set.union(*(s for j,s in enumerate(sets) if j!=i))
        held.append({"image":ads[i]["image"],"distinct":len(a),"seen_in_other_dates":sorted(a&rest,key=int)})
    edges=[];adj=[set() for _ in sets]
    for i,a in enumerate(sets):
        for j in range(i+1,len(sets)):
            shared=sorted(a&sets[j],key=int)
            if shared:edges.append({"a":ads[i]["image"],"b":ads[j]["image"],"codes":shared});adj[i].add(j);adj[j].add(i)
    reached={0};front=[0]
    while front:
        i=front.pop()
        for j in adj[i]-reached:reached.add(j);front.append(j)
    # Strictly literal French subject spelling, conditional initial class.
    # H aspiré / H muet can share H: no overclaim of impossibility.
    context=[{"code":"23267","printed":"J'","dates":2},{"code":"26352","printed":"J'","dates":1},
             {"code":"24146","printed":"Je","dates":1},{"code":"21055","printed":"Je","dates":1}]
    prefix={"context":context,"all_first_digit":"2",
        "limit":"If the leading digit encodes a single initial letter and subject elision is literal, the mixed classes force H (mute/aspirated distinction) or an exception. Not a rejection of arbitrary prefixes; abbreviated Je/J' possible."}
    # Two new unresolved facsimiles. Use fixed pre-existing tables only.
    base=dict(zip("0123456789bcdefghijlmnst","lbfcdi ea mopnkrty wuvxhjq s".replace(" ",""),strict=True))
    k=base|{"a":"g","o":"l","q":"s"}
    lc=dict(zip("9670mo3g5iu82dyshptqalnr4b","trisesanmgjplumbcdoxqhzffg",strict=True))
    mirror=dict(zip(string.ascii_lowercase,string.ascii_lowercase[::-1]))
    def project(s,m):return "".join(m.get(c.lower(),"?") if c.isascii() and c.isalnum() else c for c in s)
    new=[]
    for im,s,keys in [("1881/18811007.jpg","Nljr sjvpla 17. ladedm ? lmjdt. sivqivqt. vq lrjrcl. t. p. m.",{"42-1881":k,"Atbash":mirror}),
                      ("1881/18811018-LC15.jpg","w2o7l4t9b8eiv9otw4pasdde7btnte9vo",{"42-1881":k,"LC15":lc})]:
        assert not scope.blocked({"image":im,"cipher":s})
        p=R/"01_Cryptogrammes"/im
        new.append({"image":im,"sha256":sha(p),"transcription":s,
            "note":"Manually read; l/1 and i glyphs uncertain. Header not included. No editorial corrections.",
            "projections":{n:project(s,m) for n,m in keys.items()}})
    print(json.dumps({"series38":{"source_sha256":sha(src),"codes":len(codes),"digit_grammar":models,
       "conditional_8338":"HEURES cannot be generated by a nonempty digit-token -> exactly one letter grammar without insertion, expansion or another mechanism. This does not reject a codebook.",
       "heldout_structural":held,"edges":edges,"connected_count":len(reached),"prefix_constraint":prefix},
       "new_targets":new,"cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
       "limits":"No new literal value or independent validation. Digit grammars are specific, not all numeric encodings; retrospective reuse only."},ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25e_targets.json

````json
{
  "cpu_seconds": 0.0065839159999999675,
  "limits": "No new literal value or independent validation. Digit grammars are specific, not all numeric encodings; retrospective reuse only.",
  "maxrss_kib": 21684,
  "new_targets": [
    {
      "image": "1881/18811007.jpg",
      "note": "Manually read; l/1 and i glyphs uncertain. Header not included. No editorial corrections.",
      "projections": {
        "42-1881": "jxv? qv??xg ba. xgkrkh ? xhvks. qu?su?ss. ?s x?v?nx. s. ?. h.",
        "Atbash": "moqi hqekoz ??. ozwvwn ? onqwg. hrejrejg. ej oiqixo. g. k. n."
      },
      "sha256": "8be236e8bdf151419738afb1d78000f24c80af1927c11358fc24fc19071c1ab9",
      "transcription": "Nljr sjvpla 17. ladedm ? lmjdt. sivqivqt. vq lrjrcl. t. p. m."
    },
    {
      "image": "1881/18811018-LC15.jpg",
      "note": "Manually read; l/1 and i glyphs uncertain. Header not included. No editorial corrections.",
      "projections": {
        "42-1881": "?flaxdsopmru?ols?d?gqkkrapsjsro?l",
        "LC15": "?lsihfotgp?g?tso?fdqbuu?igozo?t?s"
      },
      "sha256": "b22bc696ccdafb49709a20729aec22687b5d4a238913c61a966c524cadd4b852",
      "transcription": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo"
    }
  ],
  "series38": {
    "codes": 56,
    "conditional_8338": "HEURES cannot be generated by a nonempty digit-token -> exactly one letter grammar without insertion, expansion or another mechanism. This does not reject a codebook.",
    "connected_count": 6,
    "digit_grammar": {
      "canonical_1_26": {
        "8338": {
          "example": [
            "8",
            "3",
            "3",
            "8"
          ],
          "paths": 1
        },
        "ambiguous": 33,
        "impossible": [
          "5240",
          "9005",
          "9060",
          "11609",
          "13045",
          "17240",
          "20048",
          "23010",
          "29038",
          "34069",
          "35003",
          "35370"
        ]
      },
      "one_or_two_padded_1_25": {
        "8338": {
          "example": [
            "8",
            "3",
            "3",
            "8"
          ],
          "paths": 1
        },
        "ambiguous": 35,
        "impossible": [
          "5240",
          "9005",
          "9060",
          "17240",
          "23010",
          "35003",
          "35370"
        ]
      },
      "one_or_two_padded_1_26": {
        "8338": {
          "example": [
            "8",
            "3",
            "3",
            "8"
          ],
          "paths": 1
        },
        "ambiguous": 39,
        "impossible": [
          "5240",
          "9005",
          "9060",
          "17240",
          "23010",
          "35003",
          "35370"
        ]
      }
    },
    "edges": [
      {
        "a": "1881/18810929-38.jpg",
        "b": "1881/18810930-38.jpg",
        "codes": [
          "3686"
        ]
      },
      {
        "a": "1881/18810929-38.jpg",
        "b": "1881/18811018-38.jpg",
        "codes": [
          "3686"
        ]
      },
      {
        "a": "1881/18810929-38.jpg",
        "b": "1881/18811023-38.jpg",
        "codes": [
          "24146"
        ]
      },
      {
        "a": "1881/18810929-38.jpg",
        "b": "1881/18811024-38.jpg",
        "codes": [
          "2428"
        ]
      },
      {
        "a": "1881/18810930-38.jpg",
        "b": "1881/18811018-38.jpg",
        "codes": [
          "2527",
          "3686",
          "23267"
        ]
      },
      {
        "a": "1881/18810930-38.jpg",
        "b": "1881/18811023-38.jpg",
        "codes": [
          "5141"
        ]
      },
      {
        "a": "1881/18811013-38.jpg",
        "b": "1881/18811018-38.jpg",
        "codes": [
          "36427"
        ]
      }
    ],
    "heldout_structural": [
      {
        "distinct": 7,
        "image": "1881/18810929-38.jpg",
        "seen_in_other_dates": [
          "2428",
          "3686",
          "24146"
        ]
      },
      {
        "distinct": 15,
        "image": "1881/18810930-38.jpg",
        "seen_in_other_dates": [
          "2527",
          "3686",
          "5141",
          "23267"
        ]
      },
      {
        "distinct": 10,
        "image": "1881/18811013-38.jpg",
        "seen_in_other_dates": [
          "36427"
        ]
      },
      {
        "distinct": 16,
        "image": "1881/18811018-38.jpg",
        "seen_in_other_dates": [
          "2527",
          "3686",
          "23267",
          "36427"
        ]
      },
      {
        "distinct": 12,
        "image": "1881/18811023-38.jpg",
        "seen_in_other_dates": [
          "5141",
          "24146"
        ]
      },
      {
        "distinct": 4,
        "image": "1881/18811024-38.jpg",
        "seen_in_other_dates": [
          "2428"
        ]
      }
    ],
    "prefix_constraint": {
      "all_first_digit": "2",
      "context": [
        {
          "code": "23267",
          "dates": 2,
          "printed": "J'"
        },
        {
          "code": "26352",
          "dates": 1,
          "printed": "J'"
        },
        {
          "code": "24146",
          "dates": 1,
          "printed": "Je"
        },
        {
          "code": "21055",
          "dates": 1,
          "printed": "Je"
        }
      ],
      "limit": "If the leading digit encodes a single initial letter and subject elision is literal, the mixed classes force H (mute/aspirated distinction) or an exception. Not a rejection of arbitrary prefixes; abbreviated Je/J' possible."
    },
    "source_sha256": "e702333bf1564c75b471f3a77bab130b937552d3b00642b58a7f2052351854cc"
  }
}
````

### reports/chatgpt-mix25e-fusion-serie38.sha256

````text
416ebbc6f0b1ede4d37b47e421cfd3481f3f8be56022f1d448e237d14b9b619a  experiments/chatgpt_mix25e_fusion.py
34c948de98f5867099d6570807557425d0edeb14d86c80fadf23c25284e4730f  experiments/chatgpt_mix25e_gateway.py
b6f876f78a1a6765b47e52d5a8e3866fa42ef5ac933740e4c3648b3d385037aa  experiments/chatgpt_mix25e_test.py
32dfb7cc95689a694d939800569a996f7c51b598165d5ac7d7684ddf4f67a8b0  experiments/chatgpt_mix25e_test.json
b443a6a414476b1fe4229da895e8088d8fbf9454501e06d40af2ea2961a6ebfc  experiments/chatgpt_mix25e_targets.py
bb1da41028f086c92925227ae7214fba26f987be6f107c6b8a6745b1a5b6b0ec  experiments/chatgpt_mix25e_targets.json
e5935b6de79ca0f2a0f0a06d48cd8d57ec73c047ab3d1989caa0f55f780b197e  reports/chatgpt-mix25e-fusion-serie38.md
````

