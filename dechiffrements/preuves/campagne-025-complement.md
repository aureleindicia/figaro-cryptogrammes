# Complément MIX25 — bornes incrémentales et L. B. 48 (31 juillet 1881)

27 novembre 2026. Tête de départ ba188478917aa64b9b3fad8238558dd16b4845eb vérifiée; MIX25 done. Reprise des deux réservations MIX25-BENCH et MIX25-FAMILIES, sans nouvelle campagne ni duplication. AGENTS/ETAT, nouveaux messages et fichiers utiles consultés; pas de rejeu 021–025. Aucun changement de catalogue/transcriptions. Référence 295 confirmations. NUM1900-MATIN et KEY15-BOOK restent à Codex, auquel les candidats ont été transmis pour revue. Pas de retour indépendant constaté.

## Nouveau candidat fort : L. B. 48, 31/07/1881

Source https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810731-LB48.jpg ; SHA256 851a98ad4d4c75953c86919cb6050c564a8908ac75ba6014503093680969bb59. Métadonnées Müller non-resolus, aucun clair/système publié, absent du catalogue. Le fac-similé a été examiné deux fois. En-tête L. B. 48 et préfixe St- (S suivi d'un t supérieur) laissés en clair; corps:

    Ezovib, xzfc, ifv wf szei,v nzrhlm
    xzkrgzrmv Irasvi.

Atbash canonique sur 26 lettres, a↔z, b↔y, etc., sans réglage de clé:

    St-valery, caux, rue du havr,e maison capitaine rizher.

41 lettres du corps, rechiffrement exact après normalisation de casse (la ponctuation est conservée). La lecture éditoriale « Saint-Valéry-en-Caux, rue du Havre, maison [du] capitaine Rizher » reste une interprétation, particulièrement la graphie du nom final. Ne pas déplacer la virgule dans le littéral ni ajouter EN ou DU silencieusement. Ni l'identité ni l'adresse historique du capitaine n'ont été vérifiées. Alphabet sans W et réflexions décalées ±1 échouent; chiffrer également St donnerait HG, ce qui justifie la séparation du préfixe clair.

La table Atbash publiée dans systemes.json a une anomalie d→y au lieu de w, alors que le canon inverse donne d→w. Aucun d chiffré dans ce corps ni dans le contrôle ci-dessous: les deux tables donnent exactement les mêmes projections; ne pas prétendre avoir testé d. Le canon est involutif, la table source avec anomalie ne l'est pas.

Témoin documentaire distinct, déjà déchiffré par Müller: 1897/18970507-70-71.jpg, SHA256 f0ab4f0bd217bc68e4d4191cae7ee8da7b2c4cf1eb6a4e93eca88a53eee1cab1. Fac-similé revu; Ezh Kivmwiv Ovggiv Ifv Nzihloorvi → VAS PRENDRE LETTRE RUE MARSOLLIER. Signature différente et 16 ans plus tard, preuve de réemploi de la convention, pas preuve d'identités différentes ni de récupération aveugle d'une clé inconnue. Revue indépendante demandée à Codex. Candidat fort, non intégré.

## Nouveau contrôle du candidat anglais 18810609-8

Relecture du fac-similé d'origine 7af25c4ee8077af3f6c0e89a1e06deb78c22e4dd047d98d9d3ca57c8fcf0e57e. Le f de 733l8f7cg et celui de 7f semblent être des f; le t de 7t est distinct. Ambiguïtés l/1/i non tranchées. Les 68 signes donnent avec 42-1881:

    WISH THIS KISS TX ACCXMTANY YOU IN TRAIN TX MORROW MY DARLING THINK XF ME AT MBCH AS I

Comparaison à l'hypothèse éditée ACCOMPANY/AS MUCH (même longueur): 7 écarts avec clé historique (l quatre fois, 1 une fois, f deux fois), puis 2 après l=O et 1=U. Le même f devrait donner T cinq fois, P une fois et S une fois. Minimum deux conflits pour TOUTE substitution fixe sur cette transcription si l'édition proposée est imposée. Ce sont des contraintes conditionnelles, pas une preuve du texte édité. Conserver ACCOMTANY et AT dans le littéral, sans changement silencieux de glyphes.

Nouveau contre-exemple à l'extension universelle l=O: fac-similé 1883/18830605-7.jpg, 2f001a0d764b2b84e3c15ceba99f161259b8f1763f34cde69949197a77739d84, catalogue confirmé sous 42bis. e5j7pl m6pe6pl = RIVAUX HEUREUX, deviendraient RIVAUO HEUREUO. Différente signature/date, indépendance de personnes inconnue. Précédent contre-exemple 1=U universel, 173d=BACK→UACK (18811208-42), maintenu. Aucune nouvelle valeur universelle ni confirmation. Revue Codex toujours demandée.

## Moteur: changements et tests exécutés

Nouveaux modules chatgpt_mix25b_engine.py et chatgpt_mix25b_exact.py, intégrés dans une passerelle stricte fit_tokens (exact, beam, anneal) et periodic_classes. Les versions 025 figées ne sont pas modifiées.

- Exact: propagation des singletons injectifs, retrait des variables fixées du parcours, max-marginal par facteur et mise à jour des seules bornes incidentes, fsum complet pour éviter dérive numérique. Top-k déterministe, table_limit/node_limit, impossibilité seulement dans la classe déclarée; toutes les clés retenues comparées au score intégral. Pas de nouveau coût natif chronométré à grande échelle.
- Cache LRU borné, désactivable (capacity=0), compteur appels réels/hits/évictions. Mêmes propositions, objectifs et résultats que l'ancien local. Non imposé: le surcoût domine sur les petites tailles. Les fonctions de score doivent être pures/stables.
- Compteurs de fréquence pondérée et multiplicité de clés: delta du N*KL et pénalité de collision (1,25 et 0,65 par défaut) uniquement pour lettres touchées, changements simultanés et rejets réversibles; réancrage par somme complète des pénalités sur acceptation. 25 comparaisons à oracle indépendant réussies. Pas de promesse de gain de temps ni de native KL.
- Classes périodiques: seules les positions observées sur ajustement sont recherchées; domaines des slots non observés conservés symboliquement, nombre exact des extensions et des projections distinctes sur ciphertext réservé. Sur exemple 2 slots observés/4 totaux, 4 classes, 4 extensions et 4 projections par classe, 16 projections totales; limite de matérialisation 2 donne symbolic_only, sans inventer une clé. Top-k classes, pas toutes les classes si top-k limité. Hypothèse: décalages périodiques et phase remise à zéro par annonce.
- Passerelle: StrictScope obligatoire, séparation des objectifs (score LM exact vs score pénalisé recuit), symboles inconnus en test conservés, oracle AB?C, beam width1 tronqué, recuit heuristique, cas de propagation injective forcée et contradiction, caps testés. Anciennes primitives de segmentation/CSP de MIX24/25 réutilisables; pas de nouvel essai exhaustif de corpus.

### Mini-benchmark historique (exécuté)

chatgpt_mix25b_bench.py, contrôles 42bis, B-correspondance, LC15: première annonce train et première annonce test de chaque liste 022 V2; clé initiale V2 déjà exposée, réduite aux symboles effectivement vus dans ce petit train. Trois documents français et un anglais historiques, ordre 3, liste et résultats dans JSON. Tous filtrés hors VTA. 40 propositions par famille, même seed 25021 et température 3→0,1. Ce n'est pas une évaluation prospective, ni une récupération aveugle; petits textes, une annonce par split, les clés initiales ont bénéficié d'un ancien entraînement plus large. Aucune sélection sur clair réservé.

| Cas | Facteurs | Appels avec/sans cache | Train signes | Test correct / total, initial → local → pénalisé |
|---|---:|---:|---:|---|
| 42bis | 76 | 489/499 | 77 | 70→54→63 /77 |
| B | 66 | 505/533 | 71 | 31→30→30 /34 |
| LC15 | 30 | 185/201 | 31 | 21→16→17 /30 |

Total 1179/1233 appels réels, soit 4,38% d'évaluations économisées, pas un speedup. Premier microtest cache plus lent sur 2/3 cas; dernier rejeu, 3/3 plus lents (CPU de quelques ms, bruit important). Les classements/scores et nombres d'acceptations avec ou sans cache sont identiques; avec pénalités nulles, nouvelle boucle = ancien résultat. Avec pénalités, deux cas s'améliorent par rapport au petit local non pénalisé mais restent inférieurs à la clé initiale. Un score de langue entraîné sur quatre petits textes peut dégrader un bon déchiffrement; ne pas sélectionner automatiquement cette configuration ni conclure à la supériorité du recuit. Couverture réservée respectivement 73/77, 31/34, 29/30, inconnus préservés.

Recherche exacte restreinte sur les mêmes trois cas: 3 symboles fréquents libres, chacun 3 valeurs (initiale, +1,+2 modulo26), autres fixés. 27 clés par cas, mêmes domaines et même modèle, top3 strictement identiques à MIX25 et vérifiés au score complet. Pas de sélection de clé sur le clair test.

| Cas | Nœuds ancien/nouveau | Consultations des bornes ancien/nouveau | Évaluations de table (inchangées) |
|---|---:|---:|---:|
| 42bis | 39/22 | 2964/547 | 306 |
| B | 29/16 | 1914/438 | 352 |
| LC15 | 29/16 | 870/183 | 156 |

Total 5748→1168 consultations (-79,68%), 97→54 nœuds, 814 évaluations de table de chaque côté. Ancien nombre dérivé exactement de nodes*nombre de facteurs; nouveau compteur instrumenté y compris racine. Gain de consultation, pas de coût temporel global: fsum complet encore effectué à chaque nœud. Exactitude du meilleur sur test 70/77,24/34,16/30, soit dégradation sur deux cas par rapport à l'initiale, nouveau contre-exemple à la sélection par score seul. Aucun gain de taux de déchiffrement revendiqué. Dernier test complet CPU 0,204 s, RSS 22300 KiB.

## Isolation VTA et Valentin

Archive 19 entrées conservée inchangée SHA256 e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151. StrictScope ajoute le rejet de copies exactes de ciphertext normalisé, y compris token list, sous un autre ID. Tests positifs/négatifs réussis. Pas de réécriture des sources, filtre réversible, pas de prétention à détecter toute paraphrase/alias. Inspection des trois fac-similés Valentin isolée dans chatgpt_mix25b_vta_quarantine.json, jamais utilisée pour entraînement, réglage, score ou benchmark généraliste. Trois groupes communs visibles entre 26/12/1878 (archive connue) et 14/01/1879: 2sm5u4, ftvg, v8217l (ambiguïté finale l/1). Cela renforce la parenté documentaire sans établir une clé identique. Le 10/10/1878 a une signature et un répertoire graphique compatibles mais pas ce même témoin discriminant. Les deux quarantaines restent séparées, aucune promotion ni suppression.

## A14 et autres cibles

A14 63 paires, 57 secondes coordonnées distinctes. Si la seconde identifie un mot et la première une lettre de ce mot, 28/57 mots doivent avoir au moins 15 lettres, 14/57 au moins 20; maximum nécessaire 26. Six secondes coordonnées réutilisées avec rangs différents: 74 (23,24),335 (5,14),340 (16,20),355 (7,8),439 (8,9),516 (3,15). Comparateur sur les 1345 coordonnées Landais acquises (aucun rescannage): premiers mots alphabétiques, 10≥15 lettres, 0≥20, maximum 18. Ce sont des préfixes physiques non aléatoires, composés/expressions peuvent être plus longs; le contraste défavorise l'hypothèse simple rang de lettre/mot, ne prouve pas le vrai répertoire ni ne permet un rejet statistique général. Aucun mot attribué. Prioriser un mécanisme ligne/page ou rang/page si un témoin historique discriminant devient disponible. Ne pas répéter les anciennes projections Landais.

Fac-similés supplémentaires sans clair ni catalogue: Favte 09/04/1881 et 83 18/06/1881, variantes 42 gelées négatives; 23/05/1881 (Bonic do ...), Atbash et cinq routes fixes sans lecture cohérente; JN22 03/12/1881, suite 5 1 13 50 75 100 90 40, les deux derniers grands codes 100/90 hors domaine Jane 0..79 (aucune parenté affirmée). Les projections et empreintes sont conservées. Pas de nouvelle attribution sur OPQ, Linette, 5/Souci, MIG/BMA, M1, V/BODI, autres séries: pas de discriminant nouveau sûr ni calcul lourd autorisé.

Jane: 229/230, 52 observées, 38 ancres,14 supplémentaires,28 absentes, 1925 non segmenté, troisième témoin requis. NUM1900 Codex: 11 valeurs, 23=L/V,21=H proposé,15 inconnu et chiffre détérioré, lettre du Matin non retrouvée. Aucun ancien criblage répété; réservations intactes.

## Thermique, coordination et suite

native-sample.json toujours 0 octet, daté 15:43 UTC; aucune température réelle vérifiable. Tests individuels limités à 1 s CPU et 5 s wall, nice 15, aucun gros traitement, téléchargement, changement de navigateur ou arrêt de Codex. Dernière RAM dispo 2718 Mio, swap 6450 Mio. Quatre workers failed, non revivable, deux slots libres; les dernières traces du prime montrent des appels réussis, pas de nouveau signal discriminant sur les auxiliaires. L'absence de nouvelles erreurs dans l'extrait ciblé n'établit pas une réparation. Aucun lancement. Les précédentes erreurs réseau sont conservées; pas de preuve de cause exacte. 

Reproduction: (ulimit -t 1; PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 5 python experiments/chatgpt_mix25b_bench.py), puis individuellement targets.py et vta_quarantine.py avec mêmes bornes. Aucun lancement lourd autorisé sur simple snapshot. Les deux tâches MIX25-BENCH/FAMILIES restent réservées, non terminées: benchmark indépendant et ablation complète, modèles linguistiques historiques calibrés, calculs natifs/checkpoints, nouvelles familles et revues sont toujours différés. Ne pas déclarer une performance prospective. Ne pas modifier le catalogue sans revue indépendante et accord utilisateur. Projet global ouvert.

## Annexes reproductibles (scripts, sorties et manifeste)

### experiments/chatgpt_mix25b_engine.py

````python
"""MIX25 follow-up: bounded cache, incremental count penalties, periodic
equivalence classes. Historical MIX25 files remain immutable.
"""
from collections import Counter, OrderedDict
from itertools import product
import math, random
from chatgpt_mix25_factor import Factors, language_factors, minimal_period
from chatgpt_mix25_scope import Scope, canon
from chatgpt_mix25_lm import HistoricalLM
from chatgpt_mix25_engine import require_case
from chatgpt_mix25b_exact import exact as sparse_exact

class StrictScope(Scope):
    """Also quarantine exact copies of archived ciphertext under other IDs.
    Does not identify paraphrases or prove family identity."""
    def __init__(self,archive):
        super().__init__(archive)
        self.ciphers=frozenset(canon(r[f]) for r in archive["catalogue"]+archive["metadata"]
                              for f in ("chiffre","cipher") if isinstance(r.get(f),str) and canon(r[f]))
    def blocked(self,row):
        if super().blocked(row):return True
        c=[row.get("cipher"),row.get("chiffre")]
        if isinstance(row.get("tokens"),(tuple,list)) and all(isinstance(t,str) for t in row["tokens"]):
            c.append("".join(row["tokens"]))
        return any(isinstance(v,str) and canon(v) in self.ciphers for v in c)

class CachedFactors(Factors):
    """Same objective and move generator as MIX25. Only actual underlying
    function evaluations are reduced; bounded cache, no persistent state."""
    def __init__(self,base,capacity=1024):
        if not isinstance(capacity,int) or capacity<0:raise ValueError("invalid capacity")
        super().__init__(base.domains,base.terms,base.injective)
        self.capacity=capacity;self.cache=OrderedDict();self.calls=0;self.misses=0;self.evictions=0
    def value(self,j,key):
        scope,fn=self.terms[j];k=(j,tuple(key[i] for i in scope));self.calls+=1
        if k in self.cache:
            self.cache.move_to_end(k);return self.cache[k]
        v=super().value(j,key);self.misses+=1
        if self.capacity:
            self.cache[k]=v
            if len(self.cache)>self.capacity:self.cache.popitem(last=False);self.evictions+=1
        return v
    def stats(self):
        return {"requests":self.calls,"actual_factor_calls":self.misses,"hits":self.calls-self.misses,
                "evictions":self.evictions,"cache_entries":len(self.cache),"capacity":self.capacity}

class Counts:
    """Incremental N*KL and key collision penalty. Changes are reversible.
    Cipher-symbol frequencies are fixed on train; no holdout used."""
    def __init__(self,key,frequencies,prior,kl=1.25,pair=.65):
        if len(key)!=len(frequencies) or not key or not prior or any(
            not isinstance(n,int) or n<0 for n in frequencies):
            raise ValueError("bad frequency vector")
        if not all(math.isfinite(x) and x>0 for x in prior) or not math.isclose(sum(prior),1,abs_tol=1e-10):
            raise ValueError("invalid prior")
        if not all(math.isfinite(x) and x>=0 for x in (kl,pair)):raise ValueError("bad weights")
        if any(not isinstance(x,int) or not 0<=x<len(prior) for x in key):raise ValueError("bad key")
        self.key=list(key);self.freq=tuple(frequencies);self.prior=tuple(prior);self.n=sum(frequencies)
        if not self.n:raise ValueError("empty train")
        self.kl=kl;self.pair=pair;self.hist=Counter();self.mult=Counter();self.cells=0
        for x,n in zip(key,frequencies):self.hist[x]+=n;self.mult[x]+=1
    def cell(self,x,h,m):
        self.cells+=1
        return -(self.kl*h*math.log(h/(self.n*self.prior[x])) if h else 0.)-self.pair*m*(m-1)/2
    def full(self):
        return math.fsum(self.cell(x,self.hist[x],self.mult[x]) for x in range(len(self.prior)))
    def propose(self,changes):
        if any(not isinstance(i,int) or not 0<=i<len(self.key) or not isinstance(v,int) or not 0<=v<len(self.prior) for i,v in changes.items()):
            raise ValueError("bad move")
        dh=Counter();dm=Counter()
        for i,v in changes.items():
            old=self.key[i];dh[old]-=self.freq[i];dh[v]+=self.freq[i];dm[old]-=1;dm[v]+=1
        touched=sorted(x for x in dh.keys()|dm.keys() if dh[x] or dm[x])
        delta=math.fsum(self.cell(x,self.hist[x]+dh[x],self.mult[x]+dm[x])-self.cell(x,self.hist[x],self.mult[x]) for x in touched)
        return delta,dh,dm
    def commit(self,changes,dh,dm):
        self.hist.update(dh);self.mult.update(dm)
        for i,v in changes.items():self.key[i]=v

def anneal(base,initial,frequencies,prior,*,moves=120,seed=2502,start=3.,end=.1,top=5,kl=1.25,pair=.65,capacity=1024):
    """Bounded local optimizer with optional count penalties and cache.
    Exact full score for retained candidates; heuristic, not exhaustive.
    Uses same proposal and acceptance sequence as MIX25 when penalties zero
    (up to floating point near-ties)."""
    if not base.valid(initial) or min(moves,top)<1 or not all(math.isfinite(x) and x>0 for x in (start,end)):
        raise ValueError("invalid configuration")
    model=CachedFactors(base,capacity);rng=random.Random(seed);key=list(initial)
    cnt=Counts(key,frequencies,prior,kl,pair);pen=cnt.full()
    vals=[model.value(j,key) for j in range(len(model.terms))]
    best={tuple(key):math.fsum(vals)+pen};attempts=accepted=0
    for t in range(moves):
        i=rng.randrange(len(key));v=rng.choice(model.domains[i])
        if v==key[i]:continue
        changes={i:v}
        if model.injective and v in key:
            j=key.index(v)
            if key[i] not in model.domains[j]:continue
            changes[j]=key[i]
        attempts+=1
        delta_p,dh,dm=cnt.propose(changes)
        affected=sorted({j for i in changes for j in model.incidence[i]})
        old={i:key[i] for i in changes}
        for i,v in changes.items():key[i]=v
        new={j:model.value(j,key) for j in affected}
        delta=math.fsum(new[j]-vals[j] for j in affected)+delta_p
        temp=start*(end/start)**(t/max(1,moves-1))
        if delta>=0 or rng.random()<math.exp(delta/temp):
            accepted+=1;cnt.commit(changes,dh,dm)
            for j,v in new.items():vals[j]=v
            # Re-anchor penalties exactly on acceptance to avoid cumulative drift.
            pen=cnt.full();score=math.fsum(vals)+pen;best[tuple(key)]=score
            if len(best)>top:
                worst=min(best,key=lambda k:(best[k],tuple(-v for v in k)));del best[worst]
        else:
            for i,v in old.items():key[i]=v
    return {"status":"heuristic","keys":sorted(((s,k) for k,s in best.items()),key=lambda z:(-z[0],z[1])),
            "attempts":attempts,"accepted":accepted,"count_cell_calls":cnt.cells,
            "cache":model.stats(),"final_key":tuple(key)}

def periodic_classes(scope,train,test,docs,alphabet,domains,*,top=5,table_limit=3000,node_limit=500,prediction_limit=32):
    """Exact top-k *training projection classes*, not arbitrary completions.
    With reset-at-message periodic shifts, only a prefix of key slots is
    observed if all training messages are shorter than the period.
    Unobserved slots are left symbolic; holdout projections never select keys.
    """
    if not isinstance(scope,StrictScope):raise ValueError("strict generalist scope required")
    ids=require_case(scope,train,test,docs)
    if not alphabet or len(set(alphabet))!=len(alphabet) or not domains or prediction_limit<1:
        raise ValueError("invalid periodic model")
    domains=tuple(tuple(d) for d in domains)
    if any(not d or len(set(d))!=len(d) or any(not isinstance(x,int) or not 0<=x<len(alphabet) for x in d) for d in domains):
        raise ValueError("invalid domains")
    def seq(row):
        s=canon(row["cipher"])
        if not s or any(c not in alphabet for c in s):raise ValueError("mixed or empty cipher")
        return [alphabet.index(c) for c in s]
    tr=[seq(r) for r in train];te=[seq(r) for r in test];p=len(domains)
    active=min(p,max(map(len,tr)))
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    model=language_factors(tr,domains[:active],alphabet,lm.step,order=3)
    out=sparse_exact(model,top=top,table_limit=table_limit,node_limit=node_limit)
    # Different active keys always produce distinct train projections.
    def decode(s,k):
        return "".join(alphabet[(v-k[i%p])%len(alphabet)] if k[i%p] is not None else "?" for i,v in enumerate(s))
    classes=[]
    visible=min(p,max(map(len,te),default=0))
    unknown=range(active,max(active,visible))
    n_predictions=math.prod(len(domains[i]) for i in unknown)
    for score,active_key in out["keys"]:
        symbolic=active_key+(None,)*(p-active)
        predictions=[]
        if n_predictions<=prediction_limit:
            for vals in product(*(domains[i] for i in unknown)):
                k=list(symbolic)
                for i,v in zip(unknown,vals):k[i]=v
                predictions.append({"test": [decode(s,k) for s in te],
                                    "visible_extension":list(vals)})
        classes.append({"score":score,"active_key":list(active_key),
                        "key_domains":[list(d) for d in domains[active:]],
                        "full_key_count":math.prod(map(len,domains[active:])),
                        "train":[decode(s,symbolic) for s in tr],
                        "test_symbolic":[decode(s,symbolic) for s in te],
                        "distinct_test_count":n_predictions,"test_predictions":predictions,
                        "test_predictions_status":"exhaustive" if n_predictions<=prediction_limit else "symbolic_only"})
    return {"search":{k:v for k,v in out.items() if k!="keys"},"classes":classes,"active_slots":active,"period":p,
            "limits":"Exact top-k classes only if search exhaustive. Symbolic slots are not inferred. No plaintext test used."}

def fit_tokens(scope,train,test,docs,alphabet,*,allowed=None,anchors=None,injective=True,
               method="exact",initial=None,top=5,**budget):
    """Scope-checked entry point for prespecified tokenization and domains.
    Exact objective = conditional LM; count-penalty objective uses annealing,
    not comparable to the exact unpenalized score. Unknown test tokens remain ?.
    """
    if not isinstance(scope,StrictScope):raise ValueError("strict generalist scope required")
    ids=require_case(scope,train,test,docs)
    if not alphabet or len(set(alphabet))!=len(alphabet):raise ValueError("invalid alphabet")
    if any(not isinstance(r.get("tokens"),(list,tuple)) or not r["tokens"] or
           any(not isinstance(x,str) or not x for x in r["tokens"]) for r in train+test):
        raise ValueError("invalid tokens")
    symbols=sorted({x for r in train for x in r["tokens"]});ix={x:i for i,x in enumerate(symbols)}
    allowed=allowed or {};anchors=anchors or {}
    if not (set(allowed)|set(anchors))<=set(symbols):raise ValueError("domain outside train")
    domains=[]
    for x in symbols:
        values=set(allowed.get(x,alphabet))
        if x in anchors:values&={anchors[x]}
        if not values or not values<=set(alphabet):raise ValueError("empty or invalid domain")
        domains.append([alphabet.index(c) for c in alphabet if c in values])
    seqs=[[ix[x] for x in r["tokens"]] for r in train]
    lm=HistoricalLM(docs,scope,excluded_ids=ids,alphabet=alphabet,order=3)
    model=language_factors(seqs,domains,alphabet,lm.step,mode="substitution",order=3,injective=injective)
    if method=="exact":
        out=sparse_exact(model,top=top,**budget);objective="conditional LM"
    elif method=="beam":
        out=model.beam(top=top,**budget);objective="conditional LM"
    elif method=="anneal":
        if initial is None or set(initial)!=set(symbols):raise ValueError("initial key required")
        counts=Counter(x for s in seqs for x in s)
        out=anneal(model,[alphabet.index(initial[x]) for x in symbols],
                   [counts[i] for i in range(len(symbols))],[lm.probability(c) for c in alphabet],
                   top=top,**budget);objective="conditional LM minus configured KL/collision penalties"
    else:raise ValueError("invalid search method")
    keys=[]
    for score,k in out["keys"]:
        mapping={x:alphabet[v] for x,v in zip(symbols,k)}
        def decode(rows):
            return [{"image":r["image"],"literal":"".join(mapping.get(x,"?") for x in r["tokens"]),
                     "n":len(r["tokens"]),"covered":sum(x in mapping for x in r["tokens"])} for r in rows]
        keys.append({"mapping":mapping,"score":score,"train":decode(train),"test":decode(test)})
    return {"objective":objective,"search":{k:v for k,v in out.items() if k!="keys"},"keys":keys,
            "training_ids":lm.ids,"limits":"No heldout plaintext used; exact top-k only for declared domains; no automatic mechanism selection."}
````

### experiments/chatgpt_mix25b_exact.py

````python
"""Exact restricted-domain search with singleton propagation and incremental
max-marginal bounds. No objective change, no heuristic pruning. Counts include
all bound lookups, including root. Table and node limits are separate.
"""
import math
from itertools import product

def exact(model,top=5,table_limit=3000,node_limit=500):
    if min(top,table_limit,node_limit)<1:raise ValueError("invalid limits")
    domains=[list(d) for d in model.domains];n=len(domains)
    if model.injective:
        # All-different singleton propagation. Other Hall constraints are
        # handled by search, not presumed satisfied.
        while True:
            singles=[d[0] for d in domains if len(d)==1]
            if len(singles)!=len(set(singles)):
                return {"status":"impossible","reason":"singleton_collision","keys":[],"nodes":0,"table_evals":0,"bound_lookups":0}
            used=set(singles);changed=False
            for i,d in enumerate(domains):
                if len(d)==1:continue
                v=[x for x in d if x not in used]
                if not v:return {"status":"impossible","reason":"empty_domain","keys":[],"nodes":0,"table_evals":0,"bound_lookups":0}
                if v!=d:domains[i]=v;changed=True
            if not changed:break
    fixed={i:d[0] for i,d in enumerate(domains) if len(d)==1}
    order=sorted((i for i in range(n) if i not in fixed),key=lambda i:(len(domains[i]),-len(model.incidence[i]),i))
    rank={i:j for j,i in enumerate(order)}
    key=[fixed.get(i) for i in range(n)];tables=[];evals=0
    for scope,fn in model.terms:
        axes=sorted((i for i in scope if i in rank),key=lambda i:rank[i])
        pos={i:j for j,i in enumerate(axes)};maxima={}
        for vals in product(*(domains[i] for i in axes)):
            if evals>=table_limit:
                return {"status":"truncated","reason":"table_limit","keys":[],"table_evals":evals,"nodes":0,"bound_lookups":0}
            v=fn(tuple(fixed[i] if i in fixed else vals[pos[i]] for i in scope));evals+=1
            if not math.isfinite(v):raise ValueError("nonfinite factor")
            for d in range(len(axes)+1):
                p=vals[:d];maxima[p]=max(maxima.get(p,-math.inf),v)
        tables.append((axes,maxima))
    bound=[t[()] for a,t in tables];lookups=len(bound)
    best=[];nodes=pruned=leaves=0;stop=False
    def walk(depth,used):
        nonlocal nodes,pruned,leaves,stop,lookups
        if nodes>=node_limit:stop=True;return
        nodes+=1
        # Full fsum avoids accumulation error from successive bound deltas.
        ub=math.fsum(bound)
        if len(best)>=top and ub<best[-1][0]-1e-10*max(1,abs(ub)):
            pruned+=1;return
        if depth==len(order):
            leaves+=1;best.append((ub,tuple(key)));best.sort(key=lambda t:(-t[0],t[1]));del best[top:];return
        i=order[depth];inc=model.incidence[i];old=[bound[j] for j in inc]
        for v in domains[i]:
            if model.injective and v in used:continue
            if nodes>=node_limit:stop=True;break
            key[i]=v
            for j in inc:
                axes,t=tables[j];p=tuple(key[k] for k in axes if rank[k]<=depth)
                bound[j]=t[p];lookups+=1
            walk(depth+1,used|{v} if model.injective else used)
            if stop:break
        key[i]=None
        for j,v in zip(inc,old):bound[j]=v
    walk(0,set(fixed.values()) if model.injective else set())
    return {"status":"truncated" if stop else ("exhaustive" if best else "impossible"),
            "reason":"node_limit" if stop else None,"keys":best,"nodes":nodes,"pruned":pruned,
            "leaves":leaves,"table_evals":evals,"bound_lookups":lookups,
            "fixed_variables":len(fixed),"free_variables":len(order)}
````

### experiments/chatgpt_mix25b_bench.py

````python
"""Tiny historical replay on saved controls (not prospective).
Compare identical objectives/proposals with and without bounded memoization.
No large model or search: 3 controls, 40 proposed moves each.
"""
from pathlib import Path
import json,re,time,resource,math,random,hashlib
from collections import Counter
from chatgpt_mix25b_engine import StrictScope,CachedFactors,Counts,anneal,periodic_classes,fit_tokens
from chatgpt_mix25_factor import language_factors,Factors
from chatgpt_mix25b_exact import exact as sparse_exact
from chatgpt_mix25_lm import HistoricalLM
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro";ABC="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def load(p):return json.loads(p.read_text())
def read_wanted(p,want):
    out={}
    with p.open() as f:
        for line in f:
            r=json.loads(line)
            if r["image"] in want:out[r["image"]]=r
            if len(out)==len(want):break
    assert set(out)==set(want)
    return out
def tokens(r):return re.findall(r"[a-z0-9+]",r["chiffre"].lower())
def truth(r):return "".join(c for c in r["clair_litteral"].upper() if c in ABC)
def evaluate(r,k):
    t=tokens(r);p="".join(k.get(x,"?") for x in t);q=truth(r)
    return {"image":r["image"],"n":len(t),"covered":len(p)-p.count("?"),
            "correct":sum(a==b for a,b in zip(p,q)) if len(p)==len(q) else None,
            "exact":p==q,"literal":p,"reference":q}
def main():
    start=time.process_time()
    archive=load(E/"chatgpt_mix24_vta_specialized.json");scope=StrictScope(archive)
    assert scope.blocked({"image":"unrelated-id","cipher":archive["catalogue"][0]["chiffre"]})
    assert scope.blocked({"image":"unrelated-id","tokens":list(archive["catalogue"][0]["chiffre"])})
    assert scope.blocked({"image":"1879/18790114-Valentin.jpg"})
    assert not scope.blocked({"image":"toy","cipher":"ABCDE"})
    d=load(E/"chatgpt_mix22_anneal_v2.json")["cases"];cases=["42bis","B-correspondance","LC15"]
    ids={i for name in cases for i in d[name]["train_ids"][:1]+d[name]["test_ids"][:1]}
    rows=read_wanted(R/"07_Decouvertes/preuves/lectures.jsonl",ids)
    fr=["1875/18750110-DIVA.jpg","1875/18750117-Emma.jpg","1875/18750314-AVR.jpg"]
    en=["1885/18850621-G16.jpg"]
    docs=read_wanted(R/"Audit/donnees/annonces.jsonl",set(fr+en))
    assert not any(scope.blocked(r) for r in list(rows.values())+list(docs.values()))
    lm=HistoricalLM([docs[i] for i in fr+en],scope,excluded_ids=ids,order=3)
    prior=[lm.probability(c) for c in ABC];out={}
    for name in cases:
        c=d[name];train=[rows[i] for i in c["train_ids"][:1]];test=[rows[i] for i in c["test_ids"][:1]]
        t=tokens(train[0]);syms=sorted(set(t));old=c["models"]["homophonic"]["key"]
        assert set(syms)<=set(old)
        ix={x:i for i,x in enumerate(syms)};freq=Counter(t)
        initial=tuple(ABC.index(old[x]) for x in syms)
        # 40 proposals, same seed, same model, same start. Not fitted to test.
        model=language_factors([[ix[x] for x in t]],[range(26)]*len(syms),ABC,lm.step,mode="substitution",order=3)
        opts=dict(moves=40,seed=25021,start=3.,end=.1,top=3)
        a0=time.process_time();before=model.local(initial,**opts);a1=time.process_time()
        cached=CachedFactors(model,capacity=1024)
        after=cached.local(initial,**opts);a2=time.process_time()
        assert before==after
        assert cached.stats()["requests"]==before["factor_evals"]
        assert cached.misses<=cached.calls
        # Same new optimizer, penalties zero vs 1.25/0.65, fixed budget.
        # This is a tiny development contrast, not parameter selection.
        f=[freq[x] for x in syms]
        zero=anneal(model,initial,f,prior,kl=0,pair=0,capacity=1024,**opts)
        assert zero["keys"]==before["keys"] and zero["accepted"]==before["accepted"]
        penalized=anneal(model,initial,f,prior,capacity=1024,**opts)
        # Restrict three frequent symbols to three choices each; all others
        # fixed from the old key. Same exact objective and candidate space.
        free=sorted(range(len(syms)),key=lambda i:(-f[i],i))[:3]
        domains=[sorted({v,(v+1)%26,(v+2)%26}) if i in free else [v]
                 for i,v in enumerate(initial)]
        restricted=Factors(domains,model.terms)
        old_exact=restricted.exact(top=3,table_limit=3000,node_limit=500)
        new_exact=sparse_exact(restricted,top=3,table_limit=3000,node_limit=500)
        assert old_exact["status"]==new_exact["status"]=="exhaustive"
        assert old_exact["keys"]==new_exact["keys"]
        assert all(math.isclose(restricted.score(k),s,abs_tol=1e-10) for s,k in new_exact["keys"])
        old_lookups=old_exact["nodes"]*len(restricted.terms)
        def pred(k):return [evaluate(r,{x:ABC[v] for x,v in zip(syms,k)}) for r in test]
        out[name]={"train_ids":[r["image"] for r in train],"test_ids":[r["image"] for r in test],
            "train_symbols":len(t),"key_symbols":len(syms),"distinct_factors":len(model.terms),
            "baseline":before,"cache":cached.stats(),"same_trajectory_summary":True,
            "baseline_cpu":a1-a0,"cached_cpu":a2-a1,"initial_test":pred(initial),
            "baseline_test":pred(before["keys"][0][1]),"penalized":penalized,
            "penalized_test":pred(penalized["keys"][0][1]),
            "restricted_exact":{"old":old_exact,"new":new_exact,"old_bound_lookups":old_lookups,
                               "space":27,"free_symbols":[syms[i] for i in free],
                               "test":pred(new_exact["keys"][0][1])}}
    # Independent count oracle under simultaneous replacements and swaps.
    rng=random.Random(251);key=[0,0,1,2];f=[9,4,3,7];pr=[.4,.3,.2,.1]
    cnt=Counts(key,f,pr);checks=0
    def oracle(k):
        hist=Counter();mult=Counter(k)
        for x,n in zip(k,f):hist[x]+=n
        return -1.25*sum(n*math.log(n/(sum(f)*pr[x])) for x,n in hist.items() if n)-.65*sum(n*(n-1)/2 for n in mult.values())
    for i in range(25):
        change={j:rng.randrange(4) for j in rng.sample(range(4),2)};new=list(key)
        for j,v in change.items():new[j]=v
        delta,dh,dm=cnt.propose(change)
        assert math.isclose(delta,oracle(new)-oracle(key),abs_tol=1e-10)
        if i%2==0:
            cnt.commit(change,dh,dm);key=new
        assert math.isclose(cnt.full(),oracle(key),abs_tol=1e-10);checks+=1
    # Deliberately underdetermined periodic fragment: 2 observed slots, 4 total.
    tr=[{"image":"toy-short","cipher":"BC"}];te=[{"image":"toy-long","cipher":"BCDA"}]
    toy=[{"image":"toy-language","texte_clair":"ABABABABABAB"}]
    eq=periodic_classes(scope,tr,te,toy,"ABCD",[[0,1]]*4,top=4)
    assert eq["search"]["status"]=="exhaustive" and len(eq["classes"])==4
    assert all(x["full_key_count"]==4 and x["distinct_test_count"]==4 and len(x["test_predictions"])==4 for x in eq["classes"])
    assert len({tuple(p["test"]) for x in eq["classes"] for p in x["test_predictions"]})==16
    eqcap=periodic_classes(scope,tr,te,toy,"ABCD",[[0,1]]*4,top=4,prediction_limit=2)
    assert all(x["test_predictions_status"]=="symbolic_only" and not x["test_predictions"] for x in eqcap["classes"])
    assert periodic_classes(scope,tr,te,toy,"ABCD",[[0,1]]*4,table_limit=1)["search"]["status"]=="truncated"
    # Singleton propagation, including forced chains and contradictions.
    force=Factors([[0],[0,1],[1,2]],[],injective=True)
    assert sparse_exact(force)["keys"]==[(0.,(0,1,2))]
    assert sparse_exact(Factors([[0],[0]],[],injective=True))["status"]=="impossible"
    assert sparse_exact(Factors([[0,1],[0,1]],[],injective=True),node_limit=1)["status"]=="truncated"
    gtrain=[{"image":"toy-token-train","tokens":["1","2","1","3"]*2}]
    gtest=[{"image":"toy-token-test","tokens":["1","2","4","3"]}]
    gdocs=[{"image":"toy-token-doc","texte_clair":"ABACABACABACABAC"}]
    gateway=fit_tokens(scope,gtrain,gtest,gdocs,"ABC",anchors={"1":"A"},top=2)
    assert gateway["search"]["status"]=="exhaustive"
    assert gateway["keys"][0]["test"][0]["literal"]=="AB?C"
    assert fit_tokens(scope,gtrain,gtest,gdocs,"ABC",method="beam",width=1)["search"]["status"]=="truncated"
    aa=fit_tokens(scope,gtrain,gtest,gdocs,"ABC",method="anneal",injective=False,
                  initial={"1":"A","2":"B","3":"C"},moves=8,capacity=0)
    assert aa["search"]["status"]=="heuristic"
    result={"cases":out,"count_oracle_checks":checks,"equivalence":eq,"gateway_test":gateway,
            "scope_archive_sha256":hashlib.sha256((E/"chatgpt_mix24_vta_specialized.json").read_bytes()).hexdigest(),
            "training_docs":lm.ids,"cpu_seconds":time.process_time()-start,
            "maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "limits":"Real ciphertext fragments but exposed controls and initial keys learned historically. Tiny mixed language corpus, one train/test ad per family. Same move budget is not equal wall time. Cache calls vs function evaluations distinct. No prospective validation or thermal measurement."}
    print(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25b_bench.json

````json
{
  "cases": {
    "42bis": {
      "baseline": {
        "accepted": 9,
        "attempts": 38,
        "factor_evals": 499,
        "full_rescore_evals": 2964,
        "keys": [
          [
            -207.242422513384,
            [
              18,
              2,
              3,
              8,
              4,
              0,
              12,
              4,
              19,
              13,
              13,
              19,
              21,
              19,
              21,
              7,
              12,
              12,
              14,
              18
            ]
          ],
          [
            -210.909485075784,
            [
              18,
              2,
              3,
              8,
              4,
              0,
              12,
              4,
              19,
              13,
              13,
              19,
              21,
              17,
              21,
              7,
              12,
              12,
              14,
              18
            ]
          ],
          [
            -213.5124183962643,
            [
              18,
              2,
              3,
              8,
              4,
              0,
              12,
              18,
              19,
              13,
              13,
              19,
              21,
              17,
              21,
              7,
              12,
              12,
              14,
              18
            ]
          ]
        ],
        "status": "heuristic"
      },
      "baseline_cpu": 0.0037784619999999824,
      "baseline_test": [
        {
          "correct": 54,
          "covered": 73,
          "exact": false,
          "image": "1883/18830228-7.jpg",
          "literal": "MADEME?EA?EMSOMNEIN?ETMOIDONCSI?EMENNMIESITEMNNEVENINSOMNEASVTESAVOINSOMSSNIN",
          "n": 77,
          "reference": "MADEMEJEALEUSOURGIRLETMOIDONCSIJEMENNUIESIPEURREVENIRSOUNEASYTESAVOIRSOUFFRIR"
        }
      ],
      "cache": {
        "actual_factor_calls": 489,
        "cache_entries": 489,
        "capacity": 1024,
        "evictions": 0,
        "hits": 10,
        "requests": 499
      },
      "cached_cpu": 0.009229384000000007,
      "distinct_factors": 76,
      "initial_test": [
        {
          "correct": 70,
          "covered": 73,
          "exact": false,
          "image": "1883/18830228-7.jpg",
          "literal": "MADEME?EA?EUSOURGIR?ETMOIDONCSI?EMENNUIESIPEURREVENIRSOUNEASETESAVOIRSOUSSRIR",
          "n": 77,
          "reference": "MADEMEJEALEUSOURGIRLETMOIDONCSIJEMENNUIESIPEURREVENIRSOUNEASYTESAVOIRSOUFFRIR"
        }
      ],
      "key_symbols": 20,
      "penalized": {
        "accepted": 3,
        "attempts": 37,
        "cache": {
          "actual_factor_calls": 490,
          "cache_entries": 490,
          "capacity": 1024,
          "evictions": 0,
          "hits": 12,
          "requests": 502
        },
        "count_cell_calls": 252,
        "final_key": [
          18,
          2,
          3,
          8,
          4,
          0,
          12,
          4,
          15,
          13,
          17,
          19,
          4,
          20,
          21,
          7,
          11,
          1,
          14,
          18
        ],
        "keys": [
          [
            -227.57831199686643,
            [
              18,
              2,
              3,
              8,
              4,
              0,
              12,
              4,
              15,
              13,
              17,
              19,
              4,
              20,
              21,
              7,
              11,
              1,
              14,
              18
            ]
          ],
          [
            -228.57539700719073,
            [
              18,
              2,
              3,
              8,
              4,
              0,
              12,
              4,
              15,
              13,
              17,
              19,
              4,
              20,
              21,
              7,
              11,
              20,
              14,
              18
            ]
          ],
          [
            -231.9081955884617,
            [
              18,
              2,
              3,
              8,
              4,
              0,
              12,
              6,
              15,
              13,
              17,
              19,
              4,
              20,
              21,
              7,
              11,
              20,
              14,
              18
            ]
          ]
        ],
        "status": "heuristic"
      },
      "penalized_test": [
        {
          "correct": 63,
          "covered": 73,
          "exact": false,
          "image": "1883/18830228-7.jpg",
          "literal": "MADEME?EA?EBSOBREIR?ETMOIDONCSI?EMENNBIESIPEBRREVENIRSOBNEASETESAVOIRSOBSSRIR",
          "n": 77,
          "reference": "MADEMEJEALEUSOURGIRLETMOIDONCSIJEMENNUIESIPEURREVENIRSOUNEASYTESAVOIRSOUFFRIR"
        }
      ],
      "restricted_exact": {
        "free_symbols": [
          "f",
          "5",
          "7"
        ],
        "new": {
          "bound_lookups": 547,
          "fixed_variables": 17,
          "free_variables": 3,
          "keys": [
            [
              -218.8768647007158,
              [
                18,
                2,
                3,
                8,
                4,
                0,
                12,
                6,
                15,
                13,
                17,
                19,
                4,
                17,
                21,
                7,
                11,
                20,
                14,
                18
              ]
            ],
            [
              -233.07452097320945,
              [
                18,
                2,
                3,
                8,
                4,
                0,
                12,
                6,
                15,
                13,
                17,
                21,
                4,
                17,
                21,
                7,
                11,
                20,
                14,
                18
              ]
            ],
            [
              -235.70506921959156,
              [
                18,
                2,
                3,
                8,
                4,
                0,
                12,
                6,
                15,
                13,
                17,
                20,
                4,
                17,
                21,
                7,
                11,
                20,
                14,
                18
              ]
            ]
          ],
          "leaves": 5,
          "nodes": 22,
          "pruned": 10,
          "reason": null,
          "status": "exhaustive",
          "table_evals": 306
        },
        "old": {
          "keys": [
            [
              -218.8768647007158,
              [
                18,
                2,
                3,
                8,
                4,
                0,
                12,
                6,
                15,
                13,
                17,
                19,
                4,
                17,
                21,
                7,
                11,
                20,
                14,
                18
              ]
            ],
            [
              -233.07452097320945,
              [
                18,
                2,
                3,
                8,
                4,
                0,
                12,
                6,
                15,
                13,
                17,
                21,
                4,
                17,
                21,
                7,
                11,
                20,
                14,
                18
              ]
            ],
            [
              -235.70506921959156,
              [
                18,
                2,
                3,
                8,
                4,
                0,
                12,
                6,
                15,
                13,
                17,
                20,
                4,
                17,
                21,
                7,
                11,
                20,
                14,
                18
              ]
            ]
          ],
          "leaves": 5,
          "nodes": 39,
          "pruned": 10,
          "reason": null,
          "status": "exhaustive",
          "table_evals": 306
        },
        "old_bound_lookups": 2964,
        "space": 27,
        "test": [
          {
            "correct": 70,
            "covered": 73,
            "exact": false,
            "image": "1883/18830228-7.jpg",
            "literal": "MADEME?EA?EUSOURGIR?ETMOIDONCSI?EMENNUIESIPEURREVENIRSOUNEASETESAVOIRSOUSSRIR",
            "n": 77,
            "reference": "MADEMEJEALEUSOURGIRLETMOIDONCSIJEMENNUIESIPEURREVENIRSOUNEASYTESAVOIRSOUFFRIR"
          }
        ]
      },
      "same_trajectory_summary": true,
      "test_ids": [
        "1883/18830228-7.jpg"
      ],
      "train_ids": [
        "1882/18820307-42.jpg"
      ],
      "train_symbols": 77
    },
    "B-correspondance": {
      "baseline": {
        "accepted": 5,
        "attempts": 39,
        "factor_evals": 533,
        "full_rescore_evals": 2640,
        "keys": [
          [
            -168.69880739129582,
            [
              20,
              19,
              13,
              17,
              18,
              0,
              4,
              8,
              14,
              1,
              0,
              3,
              13,
              15,
              19,
              21
            ]
          ],
          [
            -170.77678710709463,
            [
              20,
              8,
              13,
              17,
              18,
              0,
              4,
              8,
              14,
              1,
              0,
              3,
              13,
              15,
              19,
              21
            ]
          ],
          [
            -171.29576457783068,
            [
              20,
              11,
              13,
              17,
              18,
              0,
              4,
              8,
              14,
              1,
              0,
              3,
              13,
              15,
              19,
              21
            ]
          ]
        ],
        "status": "heuristic"
      },
      "baseline_cpu": 0.00397753900000003,
      "baseline_test": [
        {
          "correct": 30,
          "covered": 31,
          "exact": false,
          "image": "1883/18830119-B.jpg",
          "literal": "AOURA?ETADORE?ABSENTESA?EDIBAISERS",
          "n": 34,
          "reference": "COURAGETADOREMABSENTESAMEDIBAISERS"
        }
      ],
      "cache": {
        "actual_factor_calls": 505,
        "cache_entries": 505,
        "capacity": 1024,
        "evictions": 0,
        "hits": 28,
        "requests": 533
      },
      "cached_cpu": 0.008067231000000008,
      "distinct_factors": 66,
      "initial_test": [
        {
          "correct": 31,
          "covered": 31,
          "exact": false,
          "image": "1883/18830119-B.jpg",
          "literal": "COURA?ETADORE?ABSENTESA?EDIBAISERS",
          "n": 34,
          "reference": "COURAGETADOREMABSENTESAMEDIBAISERS"
        }
      ],
      "key_symbols": 16,
      "penalized": {
        "accepted": 3,
        "attempts": 39,
        "cache": {
          "actual_factor_calls": 491,
          "cache_entries": 491,
          "capacity": 1024,
          "evictions": 0,
          "hits": 28,
          "requests": 519
        },
        "count_cell_calls": 260,
        "final_key": [
          20,
          19,
          13,
          17,
          18,
          0,
          4,
          8,
          14,
          1,
          0,
          3,
          13,
          15,
          19,
          21
        ],
        "keys": [
          [
            -196.5211709428677,
            [
              20,
              19,
              13,
              17,
              18,
              0,
              4,
              8,
              14,
              1,
              0,
              3,
              13,
              15,
              19,
              21
            ]
          ],
          [
            -196.91606183195177,
            [
              20,
              11,
              13,
              17,
              18,
              0,
              4,
              8,
              14,
              1,
              0,
              3,
              13,
              15,
              19,
              21
            ]
          ],
          [
            -199.2986699164518,
            [
              20,
              11,
              13,
              17,
              18,
              0,
              4,
              8,
              14,
              1,
              2,
              3,
              13,
              15,
              19,
              21
            ]
          ]
        ],
        "status": "heuristic"
      },
      "penalized_test": [
        {
          "correct": 30,
          "covered": 31,
          "exact": false,
          "image": "1883/18830119-B.jpg",
          "literal": "AOURA?ETADORE?ABSENTESA?EDIBAISERS",
          "n": 34,
          "reference": "COURAGETADOREMABSENTESAMEDIBAISERS"
        }
      ],
      "restricted_exact": {
        "free_symbols": [
          "5",
          "7",
          "4"
        ],
        "new": {
          "bound_lookups": 438,
          "fixed_variables": 13,
          "free_variables": 3,
          "keys": [
            [
              -173.10685302016984,
              [
                20,
                11,
                13,
                18,
                19,
                0,
                4,
                8,
                14,
                1,
                2,
                3,
                7,
                15,
                19,
                21
              ]
            ],
            [
              -174.62277385798927,
              [
                20,
                11,
                13,
                18,
                18,
                0,
                4,
                8,
                14,
                1,
                2,
                3,
                7,
                15,
                19,
                21
              ]
            ],
            [
              -175.36775184512845,
              [
                20,
                11,
                13,
                17,
                19,
                0,
                4,
                8,
                14,
                1,
                2,
                3,
                7,
                15,
                19,
                21
              ]
            ]
          ],
          "leaves": 5,
          "nodes": 16,
          "pruned": 6,
          "reason": null,
          "status": "exhaustive",
          "table_evals": 352
        },
        "old": {
          "keys": [
            [
              -173.10685302016984,
              [
                20,
                11,
                13,
                18,
                19,
                0,
                4,
                8,
                14,
                1,
                2,
                3,
                7,
                15,
                19,
                21
              ]
            ],
            [
              -174.62277385798927,
              [
                20,
                11,
                13,
                18,
                18,
                0,
                4,
                8,
                14,
                1,
                2,
                3,
                7,
                15,
                19,
                21
              ]
            ],
            [
              -175.36775184512845,
              [
                20,
                11,
                13,
                17,
                19,
                0,
                4,
                8,
                14,
                1,
                2,
                3,
                7,
                15,
                19,
                21
              ]
            ]
          ],
          "leaves": 5,
          "nodes": 29,
          "pruned": 6,
          "reason": null,
          "status": "exhaustive",
          "table_evals": 352
        },
        "old_bound_lookups": 1914,
        "space": 27,
        "test": [
          {
            "correct": 24,
            "covered": 31,
            "exact": false,
            "image": "1883/18830119-B.jpg",
            "literal": "COUSA?ETADOSE?ABTENTETA?EDIBAITEST",
            "n": 34,
            "reference": "COURAGETADOREMABSENTESAMEDIBAISERS"
          }
        ]
      },
      "same_trajectory_summary": true,
      "test_ids": [
        "1883/18830119-B.jpg"
      ],
      "train_ids": [
        "1882/18820520.jpg"
      ],
      "train_symbols": 71
    },
    "LC15": {
      "baseline": {
        "accepted": 7,
        "attempts": 37,
        "factor_evals": 201,
        "full_rescore_evals": 1140,
        "keys": [
          [
            -66.03316296416594,
            [
              8,
              11,
              0,
              19,
              17,
              17,
              19,
              20,
              4,
              8,
              4,
              18,
              13,
              4,
              19,
              21
            ]
          ],
          [
            -67.3984978438029,
            [
              8,
              11,
              0,
              15,
              17,
              17,
              19,
              20,
              4,
              8,
              4,
              18,
              13,
              4,
              14,
              21
            ]
          ],
          [
            -68.06022494575224,
            [
              8,
              11,
              0,
              19,
              17,
              17,
              19,
              20,
              4,
              8,
              4,
              18,
              13,
              4,
              14,
              21
            ]
          ]
        ],
        "status": "heuristic"
      },
      "baseline_cpu": 0.004094307000000019,
      "baseline_test": [
        {
          "correct": 16,
          "covered": 29,
          "exact": false,
          "image": "1880/18801003-LC15.jpg",
          "literal": "VERILETAVRANTRREETRLUEN?ARTEVE",
          "n": 30,
          "reference": "MERCLETAMIADORRENTRLUNDPARMBMB"
        }
      ],
      "cache": {
        "actual_factor_calls": 185,
        "cache_entries": 185,
        "capacity": 1024,
        "evictions": 0,
        "hits": 16,
        "requests": 201
      },
      "cached_cpu": 0.005104769000000009,
      "distinct_factors": 30,
      "initial_test": [
        {
          "correct": 21,
          "covered": 29,
          "exact": false,
          "image": "1880/18801003-LC15.jpg",
          "literal": "VERILETAVMADORRENTRLUND?AREEVE",
          "n": 30,
          "reference": "MERCLETAMIADORRENTRLUNDPARMBMB"
        }
      ],
      "key_symbols": 16,
      "penalized": {
        "accepted": 8,
        "attempts": 37,
        "cache": {
          "actual_factor_calls": 188,
          "cache_entries": 188,
          "capacity": 1024,
          "evictions": 0,
          "hits": 8,
          "requests": 196
        },
        "count_cell_calls": 382,
        "final_key": [
          8,
          11,
          0,
          15,
          17,
          17,
          19,
          20,
          4,
          3,
          4,
          18,
          13,
          20,
          14,
          21
        ],
        "keys": [
          [
            -86.12434414925099,
            [
              8,
              11,
              0,
              15,
              17,
              17,
              19,
              20,
              4,
              3,
              4,
              18,
              13,
              20,
              14,
              21
            ]
          ],
          [
            -88.34188881206033,
            [
              8,
              11,
              0,
              15,
              17,
              17,
              19,
              20,
              4,
              8,
              4,
              18,
              13,
              2,
              14,
              21
            ]
          ],
          [
            -88.36897429543406,
            [
              8,
              11,
              0,
              15,
              17,
              17,
              19,
              20,
              4,
              3,
              4,
              18,
              13,
              2,
              14,
              21
            ]
          ]
        ],
        "status": "heuristic"
      },
      "penalized_test": [
        {
          "correct": 17,
          "covered": 29,
          "exact": false,
          "image": "1880/18801003-LC15.jpg",
          "literal": "VERDLETAVRANORREETRLUEN?ARPUVU",
          "n": 30,
          "reference": "MERCLETAMIADORRENTRLUNDPARMBMB"
        }
      ],
      "restricted_exact": {
        "free_symbols": [
          "m",
          "6",
          "9"
        ],
        "new": {
          "bound_lookups": 183,
          "fixed_variables": 13,
          "free_variables": 3,
          "keys": [
            [
              -75.05828875181187,
              [
                8,
                11,
                0,
                4,
                19,
                12,
                19,
                20,
                13,
                8,
                4,
                18,
                3,
                4,
                14,
                21
              ]
            ],
            [
              -78.79187092246097,
              [
                8,
                11,
                0,
                4,
                17,
                12,
                19,
                20,
                13,
                8,
                4,
                18,
                3,
                4,
                14,
                21
              ]
            ],
            [
              -82.52264291688209,
              [
                8,
                11,
                0,
                4,
                17,
                12,
                21,
                20,
                13,
                8,
                4,
                18,
                3,
                4,
                14,
                21
              ]
            ]
          ],
          "leaves": 5,
          "nodes": 16,
          "pruned": 6,
          "reason": null,
          "status": "exhaustive",
          "table_evals": 156
        },
        "old": {
          "keys": [
            [
              -75.05828875181187,
              [
                8,
                11,
                0,
                4,
                19,
                12,
                19,
                20,
                13,
                8,
                4,
                18,
                3,
                4,
                14,
                21
              ]
            ],
            [
              -78.79187092246097,
              [
                8,
                11,
                0,
                4,
                17,
                12,
                19,
                20,
                13,
                8,
                4,
                18,
                3,
                4,
                14,
                21
              ]
            ],
            [
              -82.52264291688209,
              [
                8,
                11,
                0,
                4,
                17,
                12,
                21,
                20,
                13,
                8,
                4,
                18,
                3,
                4,
                14,
                21
              ]
            ]
          ],
          "leaves": 5,
          "nodes": 29,
          "pruned": 6,
          "reason": null,
          "status": "exhaustive",
          "table_evals": 156
        },
        "old_bound_lookups": 870,
        "space": 27,
        "test": [
          {
            "correct": 16,
            "covered": 29,
            "exact": false,
            "image": "1880/18801003-LC15.jpg",
            "literal": "VETILETAVMADOTTENTTLUND?ATEEVE",
            "n": 30,
            "reference": "MERCLETAMIADORRENTRLUNDPARMBMB"
          }
        ]
      },
      "same_trajectory_summary": true,
      "test_ids": [
        "1880/18801003-LC15.jpg"
      ],
      "train_ids": [
        "1879/18790917-LC15.jpg"
      ],
      "train_symbols": 31
    }
  },
  "count_oracle_checks": 25,
  "cpu_seconds": 0.20410485399999995,
  "equivalence": {
    "active_slots": 2,
    "classes": [
      {
        "active_key": [
          1,
          1
        ],
        "distinct_test_count": 4,
        "full_key_count": 4,
        "key_domains": [
          [
            0,
            1
          ],
          [
            0,
            1
          ]
        ],
        "score": -1.2144441041932312,
        "test_predictions": [
          {
            "test": [
              "ABDA"
            ],
            "visible_extension": [
              0,
              0
            ]
          },
          {
            "test": [
              "ABDD"
            ],
            "visible_extension": [
              0,
              1
            ]
          },
          {
            "test": [
              "ABCA"
            ],
            "visible_extension": [
              1,
              0
            ]
          },
          {
            "test": [
              "ABCD"
            ],
            "visible_extension": [
              1,
              1
            ]
          }
        ],
        "test_predictions_status": "exhaustive",
        "test_symbolic": [
          "AB??"
        ],
        "train": [
          "AB"
        ]
      },
      {
        "active_key": [
          0,
          1
        ],
        "distinct_test_count": 4,
        "full_key_count": 4,
        "key_domains": [
          [
            0,
            1
          ],
          [
            0,
            1
          ]
        ],
        "score": -2.1388649621506364,
        "test_predictions": [
          {
            "test": [
              "BBDA"
            ],
            "visible_extension": [
              0,
              0
            ]
          },
          {
            "test": [
              "BBDD"
            ],
            "visible_extension": [
              0,
              1
            ]
          },
          {
            "test": [
              "BBCA"
            ],
            "visible_extension": [
              1,
              0
            ]
          },
          {
            "test": [
              "BBCD"
            ],
            "visible_extension": [
              1,
              1
            ]
          }
        ],
        "test_predictions_status": "exhaustive",
        "test_symbolic": [
          "BB??"
        ],
        "train": [
          "BB"
        ]
      },
      {
        "active_key": [
          0,
          0
        ],
        "distinct_test_count": 4,
        "full_key_count": 4,
        "key_domains": [
          [
            0,
            1
          ],
          [
            0,
            1
          ]
        ],
        "score": -4.08477511120595,
        "test_predictions": [
          {
            "test": [
              "BCDA"
            ],
            "visible_extension": [
              0,
              0
            ]
          },
          {
            "test": [
              "BCDD"
            ],
            "visible_extension": [
              0,
              1
            ]
          },
          {
            "test": [
              "BCCA"
            ],
            "visible_extension": [
              1,
              0
            ]
          },
          {
            "test": [
              "BCCD"
            ],
            "visible_extension": [
              1,
              1
            ]
          }
        ],
        "test_predictions_status": "exhaustive",
        "test_symbolic": [
          "BC??"
        ],
        "train": [
          "BC"
        ]
      },
      {
        "active_key": [
          1,
          0
        ],
        "distinct_test_count": 4,
        "full_key_count": 4,
        "key_domains": [
          [
            0,
            1
          ],
          [
            0,
            1
          ]
        ],
        "score": -4.1588830833596715,
        "test_predictions": [
          {
            "test": [
              "ACDA"
            ],
            "visible_extension": [
              0,
              0
            ]
          },
          {
            "test": [
              "ACDD"
            ],
            "visible_extension": [
              0,
              1
            ]
          },
          {
            "test": [
              "ACCA"
            ],
            "visible_extension": [
              1,
              0
            ]
          },
          {
            "test": [
              "ACCD"
            ],
            "visible_extension": [
              1,
              1
            ]
          }
        ],
        "test_predictions_status": "exhaustive",
        "test_symbolic": [
          "AC??"
        ],
        "train": [
          "AC"
        ]
      }
    ],
    "limits": "Exact top-k classes only if search exhaustive. Symbolic slots are not inferred. No plaintext test used.",
    "period": 4,
    "search": {
      "bound_lookups": 10,
      "fixed_variables": 0,
      "free_variables": 2,
      "leaves": 4,
      "nodes": 7,
      "pruned": 0,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 6
    }
  },
  "gateway_test": {
    "keys": [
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
            "image": "toy-token-test",
            "literal": "AB?C",
            "n": 4
          }
        ],
        "train": [
          {
            "covered": 8,
            "image": "toy-token-train",
            "literal": "ABACABAC",
            "n": 8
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
            "image": "toy-token-test",
            "literal": "AC?B",
            "n": 4
          }
        ],
        "train": [
          {
            "covered": 8,
            "image": "toy-token-train",
            "literal": "ACABACAB",
            "n": 8
          }
        ]
      }
    ],
    "limits": "No heldout plaintext used; exact top-k only for declared domains; no automatic mechanism selection.",
    "objective": "conditional LM",
    "search": {
      "bound_lookups": 20,
      "fixed_variables": 1,
      "free_variables": 2,
      "leaves": 2,
      "nodes": 5,
      "pruned": 0,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 15
    },
    "training_ids": [
      "toy-token-doc"
    ]
  },
  "limits": "Real ciphertext fragments but exposed controls and initial keys learned historically. Tiny mixed language corpus, one train/test ad per family. Same move budget is not equal wall time. Cache calls vs function evaluations distinct. No prospective validation or thermal measurement.",
  "maxrss_kib": 22300,
  "scope_archive_sha256": "e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151",
  "training_docs": [
    "1875/18750110-DIVA.jpg",
    "1875/18750117-Emma.jpg",
    "1875/18750314-AVR.jpg",
    "1885/18850621-G16.jpg"
  ]
}
````

### experiments/chatgpt_mix25b_targets.py

````python
"""Targeted facsimile checks, frozen keys, no broad search or catalogue changes."""
from pathlib import Path
import json,re,hashlib,collections,string
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25_scope import canon
from chatgpt_mix24_primitives import apply_route
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
scope=StrictScope(json.loads((E/"chatgpt_mix24_vta_specialized.json").read_text()))
def evidence(im):
    if scope.blocked_id(im):raise ValueError("quarantined target")
    p=R/"01_Cryptogrammes"/im
    return {"image":im,"sha256":sha(p),"source":"https://www.apprendre-en-ligne.net/crypto/Figaro/"+im}
def project(s,k):
    return "".join(k.get(c.lower(),"?") if c.isascii() and c.isalnum() else c for c in s)
def read_wanted(p,want):
    out={}
    with p.open() as f:
        for line in f:
            r=json.loads(line)
            if r["image"] in want:out[r["image"]]=r
            if len(out)==len(want):break
    return out
def main():
    systems={r["nom"]:r for r in json.loads((R/"Audit/donnees/systemes.json").read_text())}
    def table(name):
        return {t:y["texte"] for x,y in zip(*systems[name]["tables"][0])
                for t in x["texte"].split("/") if x["texte"]!="chiffré" and y["texte"]}
    a=string.ascii_lowercase;mirror=dict(zip(a,a[::-1]));published=table("Atbash")
    mismatch={x:{"published":published.get(x),"canonical":mirror[x]} for x in a if published.get(x)!=mirror[x]}
    # The published Atbash table contains d->y, not d->w; no d occurs
    # in the candidate or the reserved source control. Preserve the defect.
    im="1881/18810731-LB48.jpg";body="Ezovib, xzfc, ifv wf szei,v nzrhlm xzkrgzrmv Irasvi."
    plain=project(body,mirror);assert plain=="valery, caux, rue du havr,e maison capitaine rizher."
    assert project(body,published)==plain
    assert project(plain,mirror)==body.lower()
    control_im="1897/18970507-70-71.jpg";control_cipher="Ezh Kivmwiv Ovggiv Ifv Nzihloorvi."
    control_plain=project(control_cipher,mirror)
    assert control_plain=="vas prendre lettre rue marsollier."
    assert project(control_cipher,published)==control_plain
    assert project(control_plain,mirror)==control_cipher.lower()
    ab25=a.replace("w","")
    mirror25=dict(zip(ab25,ab25[::-1]))
    other={"alphabet_25_no_w":project(body,mirror25),
           "plain_prefix_transformed":project("St-"+body,mirror),
           "shifted_reflection_plus_1":project(body,{x:a[(25-i+1)%26] for i,x in enumerate(a)}),
           "shifted_reflection_minus_1":project(body,{x:a[(25-i-1)%26] for i,x in enumerate(a)})}
    target=evidence(im)|{"printed_header":"L. B. 48.","printed_clear_prefix":"St-","cipher_body":body,
                         "literal":"St-"+plain,"letters":len(re.findall("[A-Za-z]",body)),
                         "roundtrip_casefold":True,"published_table_discrepancies":mismatch,
                         "competing_projections":other,"status":"strong candidate; independent review pending"}
    target["historical_control"]=evidence(control_im)|{"cipher":control_cipher,"literal":control_plain,
      "limit":"Existing Müller plaintext, other signature and 16 years later. Independent document for convention, not a proof of distinct persons or blind key recovery."}
    # C.H./42-family frozen-key conflict, a NEW negative witness for l=O.
    base=table("42");b42=table("42b")|{"a":"g","o":"l"};k=base|{"a":"g","o":"l","q":"s"}
    old=json.loads((E/"chatgpt_mix25_targets.json").read_text())["english_1881"];ct=old["cipher"]
    expected="WISH THIS KISS TO ACCOMPANY YOU IN TRAIN TO MORROW MY DARLING THINK OF ME AS MUCH AS I"
    raw=canon(ct).lower();p=canon(expected).lower();assert len(raw)==len(p)==68
    conflicts=collections.defaultdict(collections.Counter)
    for x,y in zip(raw,p):conflicts[x][y]+=1
    local=k|{"l":"o","1":"u"}
    def edits(key):return [{"position":i+1,"cipher":x,"literal":key.get(x,"?"),"editorial":y}
         for i,(x,y) in enumerate(zip(raw,p)) if key.get(x)!=y]
    edited_conflicts={x:dict(v) for x,v in conflicts.items() if len(v)>1}
    english=evidence(old["image"])|{"cipher":ct,"historical_literal":project(ct,k),"local_literal":project(ct,local),
        "editorial_hypothesis":expected,"differences_historical":edits(k),"differences_local":edits(local),
        "conflicts_under_fixed_substitution":edited_conflicts,
        "minimum_symbol_conflicts_any_fixed_mapping":sum(sum(v.values())-max(v.values()) for v in conflicts.values()),
        "visual_review":"f in 733l8f7cg and 7f appears like f, while final 7t looks distinct; l-like glyphs and 1/i remain ambiguous. No silent edits.",
        "status":"same candidate, not an additional confirmation"}
    english["new_l_O_counterexample"]=evidence("1883/18830605-7.jpg")|{
       "cipher":"e5j7pl m6pe6pl","historical_42bis":project("e5j7pl m6pe6pl",b42),
       "hypothetical_l_O":project("e5j7pl m6pe6pl",b42|{"l":"o"}),
       "limit":"Different date/signature but correspondence identity uncertain. Refutes applying local l=O to this 42bis variant, not the 1881 local reading."}
    assert english["new_l_O_counterexample"]["historical_42bis"]=="rivaux heureux"
    assert english["new_l_O_counterexample"]["hypothetical_l_O"]=="rivauo heureuo"
    # Small new negative targets, only fixed classes justified by appearance.
    negatives=[]
    for im,s in [("1881/18810409-Favte.jpg","1453cf 3m g3e3l"),
                 ("1881/18810618-83.jpg","78d3hg o4c4 b38 82ge8h8 5x738 7gbde8 f4bde4 1368eg f808hg 4 b8eh423 h3 b8c2g xc 0873g h"),
                 ("1881/18810523.jpg","Bonic do a visol liblinis car sav nin tsigat do")]:
        d=evidence(im)|{"cipher":s}
        if im.endswith("18810523.jpg"):
            seq=canon(s);d["mirror"]=project(s,mirror);d["routes"]={r:"".join(apply_route(seq,r)) for r in ("reverse","evenodd","interleave","pairs","telly")}
        else:d["frozen_keys"]={"42":project(s,base),"42-1881":project(s,k),"42bis":project(s,b42)}
        negatives.append(d)
    numeric=evidence("1881/18811203-JN22.jpg")|{"printed_clear":"Poss.","groups":[5,1,13,50,75,100,90,40],
         "outside_Jane_0_79":[100,90],"limit":"No relation asserted; fixed Jane domain cannot cover whole series without further assumptions."}
    # A14: discriminate rank/page vs repeated position in one indexed word.
    # This is a necessary word-length constraint, not another Landais lookup.
    x=json.loads((E/"chatgpt_mix25_targets.json").read_text())["A14_1876"]
    pairs=set(tuple(map(int,z)) for row in x["ads"] for z in re.findall(r"(\d+),(\d+)",row["transcription"]))
    by=collections.defaultdict(set)
    for rank,page in pairs:by[page].add(rank)
    bounds=[{"index":p,"minimum_word_length_if_letter_rank":max(v),"positions":sorted(v)}
            for p,v in sorted(by.items())]
    A={"distinct_pairs":len(pairs),"distinct_second_indices":len(by),
       "indices_minimum_length_at_least_20":sum(b["minimum_word_length_if_letter_rank"]>=20 for b in bounds),
       "indices_minimum_length_at_least_15":sum(b["minimum_word_length_if_letter_rank"]>=15 for b in bounds),
       "reused_second_indices":[b for b in bounds if len(b["positions"])>1],
       "bounds":bounds,
       "limit":"If second index denotes one word and first denotes letter position, at least these lengths are required. No historical lexicon exhaustive length test; page/rank or line/word schemes remain possible. No new Landais attribution."}
    # Empirical comparator from the already-acquired physical Landais
    # prefixes, not a rescan or a claim that Landais is the A14 keybook.
    lp=E/"chatgpt_key15_landais_key.json";landais=json.loads(lp.read_text())
    assert landais["coordinates"]==1345
    lengths=[]
    for values in landais["entries"].values():
        if len(values)!=1:continue
        w=next(iter(values));first=re.match(r"[^\W\d_]+",w,re.UNICODE)
        if first:lengths.append(len(canon(first[0])))
    A["landais_first_word_comparator"]={"coordinates":landais["coordinates"],"sha256":sha(lp),
        "n":len(lengths),"at_least_15":sum(n>=15 for n in lengths),"at_least_20":sum(n>=20 for n in lengths),
        "maximum":max(lengths),
        "limit":"Physical prefixes are biased, not a random dictionary sample. First alphabetic word only; compound words/phrases may be longer. Descriptive contrast, no statistical rejection of A14."}
    meta=R/"Audit/donnees/annonces.jsonl";cat=R/"07_Decouvertes/preuves/lectures.jsonl"
    selected={target["image"],english["image"],control_im,*[d["image"] for d in negatives],numeric["image"]}
    rows=read_wanted(meta,selected);assert set(rows)==selected
    for d in [target,english,*negatives,numeric]:
        r=rows[d["image"]];assert r["texte_clair"] is None and r["statut_source"]=="non-resolus"
        d["source_status"]=r["statut_source"]
    assert rows[control_im]["texte_clair"]=="70-71 - Vas prendre lettre rue Marsollier."
    known=read_wanted(cat,selected-{control_im});assert not known
    print(json.dumps({"LB48":target,"English1881":english,"negative_probes":negatives,
                      "JN22":numeric,"A14_length_constraints":A,"limits":"Retrospective frozen key projections; no new catalogue entries or independent review."},ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25b_targets.json

````json
{
  "A14_length_constraints": {
    "bounds": [
      {
        "index": 19,
        "minimum_word_length_if_letter_rank": 12,
        "positions": [
          12
        ]
      },
      {
        "index": 31,
        "minimum_word_length_if_letter_rank": 16,
        "positions": [
          16
        ]
      },
      {
        "index": 41,
        "minimum_word_length_if_letter_rank": 13,
        "positions": [
          13
        ]
      },
      {
        "index": 44,
        "minimum_word_length_if_letter_rank": 9,
        "positions": [
          9
        ]
      },
      {
        "index": 54,
        "minimum_word_length_if_letter_rank": 20,
        "positions": [
          20
        ]
      },
      {
        "index": 74,
        "minimum_word_length_if_letter_rank": 24,
        "positions": [
          23,
          24
        ]
      },
      {
        "index": 80,
        "minimum_word_length_if_letter_rank": 16,
        "positions": [
          16
        ]
      },
      {
        "index": 107,
        "minimum_word_length_if_letter_rank": 25,
        "positions": [
          25
        ]
      },
      {
        "index": 110,
        "minimum_word_length_if_letter_rank": 5,
        "positions": [
          5
        ]
      },
      {
        "index": 111,
        "minimum_word_length_if_letter_rank": 18,
        "positions": [
          18
        ]
      },
      {
        "index": 117,
        "minimum_word_length_if_letter_rank": 6,
        "positions": [
          6
        ]
      },
      {
        "index": 128,
        "minimum_word_length_if_letter_rank": 23,
        "positions": [
          23
        ]
      },
      {
        "index": 152,
        "minimum_word_length_if_letter_rank": 8,
        "positions": [
          8
        ]
      },
      {
        "index": 162,
        "minimum_word_length_if_letter_rank": 8,
        "positions": [
          8
        ]
      },
      {
        "index": 167,
        "minimum_word_length_if_letter_rank": 9,
        "positions": [
          9
        ]
      },
      {
        "index": 192,
        "minimum_word_length_if_letter_rank": 26,
        "positions": [
          26
        ]
      },
      {
        "index": 202,
        "minimum_word_length_if_letter_rank": 10,
        "positions": [
          10
        ]
      },
      {
        "index": 207,
        "minimum_word_length_if_letter_rank": 22,
        "positions": [
          22
        ]
      },
      {
        "index": 216,
        "minimum_word_length_if_letter_rank": 13,
        "positions": [
          13
        ]
      },
      {
        "index": 218,
        "minimum_word_length_if_letter_rank": 16,
        "positions": [
          16
        ]
      },
      {
        "index": 224,
        "minimum_word_length_if_letter_rank": 15,
        "positions": [
          15
        ]
      },
      {
        "index": 227,
        "minimum_word_length_if_letter_rank": 20,
        "positions": [
          20
        ]
      },
      {
        "index": 233,
        "minimum_word_length_if_letter_rank": 14,
        "positions": [
          14
        ]
      },
      {
        "index": 278,
        "minimum_word_length_if_letter_rank": 23,
        "positions": [
          23
        ]
      },
      {
        "index": 286,
        "minimum_word_length_if_letter_rank": 16,
        "positions": [
          16
        ]
      },
      {
        "index": 288,
        "minimum_word_length_if_letter_rank": 13,
        "positions": [
          13
        ]
      },
      {
        "index": 311,
        "minimum_word_length_if_letter_rank": 1,
        "positions": [
          1
        ]
      },
      {
        "index": 329,
        "minimum_word_length_if_letter_rank": 2,
        "positions": [
          2
        ]
      },
      {
        "index": 334,
        "minimum_word_length_if_letter_rank": 10,
        "positions": [
          10
        ]
      },
      {
        "index": 335,
        "minimum_word_length_if_letter_rank": 14,
        "positions": [
          5,
          14
        ]
      },
      {
        "index": 338,
        "minimum_word_length_if_letter_rank": 7,
        "positions": [
          7
        ]
      },
      {
        "index": 340,
        "minimum_word_length_if_letter_rank": 20,
        "positions": [
          16,
          20
        ]
      },
      {
        "index": 348,
        "minimum_word_length_if_letter_rank": 18,
        "positions": [
          18
        ]
      },
      {
        "index": 352,
        "minimum_word_length_if_letter_rank": 5,
        "positions": [
          5
        ]
      },
      {
        "index": 355,
        "minimum_word_length_if_letter_rank": 8,
        "positions": [
          7,
          8
        ]
      },
      {
        "index": 360,
        "minimum_word_length_if_letter_rank": 12,
        "positions": [
          12
        ]
      },
      {
        "index": 375,
        "minimum_word_length_if_letter_rank": 12,
        "positions": [
          12
        ]
      },
      {
        "index": 376,
        "minimum_word_length_if_letter_rank": 7,
        "positions": [
          7
        ]
      },
      {
        "index": 397,
        "minimum_word_length_if_letter_rank": 2,
        "positions": [
          2
        ]
      },
      {
        "index": 402,
        "minimum_word_length_if_letter_rank": 18,
        "positions": [
          18
        ]
      },
      {
        "index": 403,
        "minimum_word_length_if_letter_rank": 9,
        "positions": [
          9
        ]
      },
      {
        "index": 415,
        "minimum_word_length_if_letter_rank": 18,
        "positions": [
          18
        ]
      },
      {
        "index": 438,
        "minimum_word_length_if_letter_rank": 10,
        "positions": [
          10
        ]
      },
      {
        "index": 439,
        "minimum_word_length_if_letter_rank": 9,
        "positions": [
          8,
          9
        ]
      },
      {
        "index": 480,
        "minimum_word_length_if_letter_rank": 15,
        "positions": [
          15
        ]
      },
      {
        "index": 490,
        "minimum_word_length_if_letter_rank": 23,
        "positions": [
          23
        ]
      },
      {
        "index": 497,
        "minimum_word_length_if_letter_rank": 18,
        "positions": [
          18
        ]
      },
      {
        "index": 508,
        "minimum_word_length_if_letter_rank": 18,
        "positions": [
          18
        ]
      },
      {
        "index": 514,
        "minimum_word_length_if_letter_rank": 11,
        "positions": [
          11
        ]
      },
      {
        "index": 516,
        "minimum_word_length_if_letter_rank": 15,
        "positions": [
          3,
          15
        ]
      },
      {
        "index": 521,
        "minimum_word_length_if_letter_rank": 10,
        "positions": [
          10
        ]
      },
      {
        "index": 523,
        "minimum_word_length_if_letter_rank": 18,
        "positions": [
          18
        ]
      },
      {
        "index": 524,
        "minimum_word_length_if_letter_rank": 24,
        "positions": [
          24
        ]
      },
      {
        "index": 531,
        "minimum_word_length_if_letter_rank": 13,
        "positions": [
          13
        ]
      },
      {
        "index": 545,
        "minimum_word_length_if_letter_rank": 21,
        "positions": [
          21
        ]
      },
      {
        "index": 547,
        "minimum_word_length_if_letter_rank": 23,
        "positions": [
          23
        ]
      },
      {
        "index": 549,
        "minimum_word_length_if_letter_rank": 20,
        "positions": [
          20
        ]
      }
    ],
    "distinct_pairs": 63,
    "distinct_second_indices": 57,
    "indices_minimum_length_at_least_15": 28,
    "indices_minimum_length_at_least_20": 14,
    "landais_first_word_comparator": {
      "at_least_15": 10,
      "at_least_20": 0,
      "coordinates": 1345,
      "limit": "Physical prefixes are biased, not a random dictionary sample. First alphabetic word only; compound words/phrases may be longer. Descriptive contrast, no statistical rejection of A14.",
      "maximum": 18,
      "n": 1345,
      "sha256": "628272ec6efb8ab2657d89393c3f2f134cd21da4c438b0284b79c3393edf6caf"
    },
    "limit": "If second index denotes one word and first denotes letter position, at least these lengths are required. No historical lexicon exhaustive length test; page/rank or line/word schemes remain possible. No new Landais attribution.",
    "reused_second_indices": [
      {
        "index": 74,
        "minimum_word_length_if_letter_rank": 24,
        "positions": [
          23,
          24
        ]
      },
      {
        "index": 335,
        "minimum_word_length_if_letter_rank": 14,
        "positions": [
          5,
          14
        ]
      },
      {
        "index": 340,
        "minimum_word_length_if_letter_rank": 20,
        "positions": [
          16,
          20
        ]
      },
      {
        "index": 355,
        "minimum_word_length_if_letter_rank": 8,
        "positions": [
          7,
          8
        ]
      },
      {
        "index": 439,
        "minimum_word_length_if_letter_rank": 9,
        "positions": [
          8,
          9
        ]
      },
      {
        "index": 516,
        "minimum_word_length_if_letter_rank": 15,
        "positions": [
          3,
          15
        ]
      }
    ]
  },
  "English1881": {
    "cipher": "H5qm fm5t d5tt fl 733l8f7cg g9i 5c fe75c fl 89ee9h 8g 47e05ca fm5cd l2 86 7f 813m 7t 5",
    "conflicts_under_fixed_substitution": {
      "f": {
        "p": 1,
        "s": 1,
        "t": 5
      }
    },
    "differences_historical": [
      {
        "cipher": "l",
        "editorial": "o",
        "literal": "x",
        "position": 14
      },
      {
        "cipher": "l",
        "editorial": "o",
        "literal": "x",
        "position": 18
      },
      {
        "cipher": "f",
        "editorial": "p",
        "literal": "t",
        "position": 20
      },
      {
        "cipher": "l",
        "editorial": "o",
        "literal": "x",
        "position": 35
      },
      {
        "cipher": "l",
        "editorial": "o",
        "literal": "x",
        "position": 56
      },
      {
        "cipher": "f",
        "editorial": "s",
        "literal": "t",
        "position": 61
      },
      {
        "cipher": "1",
        "editorial": "u",
        "literal": "b",
        "position": 63
      }
    ],
    "differences_local": [
      {
        "cipher": "f",
        "editorial": "p",
        "literal": "t",
        "position": 20
      },
      {
        "cipher": "f",
        "editorial": "s",
        "literal": "t",
        "position": 61
      }
    ],
    "editorial_hypothesis": "WISH THIS KISS TO ACCOMPANY YOU IN TRAIN TO MORROW MY DARLING THINK OF ME AS MUCH AS I",
    "historical_literal": "wish this kiss tx accxmtany you in train tx morrow my darling think xf me at mbch as i",
    "image": "1881/18810609-8.jpg",
    "local_literal": "wish this kiss to accomtany you in train to morrow my darling think of me at much as i",
    "minimum_symbol_conflicts_any_fixed_mapping": 2,
    "new_l_O_counterexample": {
      "cipher": "e5j7pl m6pe6pl",
      "historical_42bis": "rivaux heureux",
      "hypothetical_l_O": "rivauo heureuo",
      "image": "1883/18830605-7.jpg",
      "limit": "Different date/signature but correspondence identity uncertain. Refutes applying local l=O to this 42bis variant, not the 1881 local reading.",
      "sha256": "2f001a0d764b2b84e3c15ceba99f161259b8f1763f34cde69949197a77739d84",
      "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18830605-7.jpg"
    },
    "sha256": "7af25c4ee8077af3f6c0e89a1e06deb78c22e4dd047d98d9d3ca57c8fcf0e57e",
    "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810609-8.jpg",
    "source_status": "non-resolus",
    "status": "same candidate, not an additional confirmation",
    "visual_review": "f in 733l8f7cg and 7f appears like f, while final 7t looks distinct; l-like glyphs and 1/i remain ambiguous. No silent edits."
  },
  "JN22": {
    "groups": [
      5,
      1,
      13,
      50,
      75,
      100,
      90,
      40
    ],
    "image": "1881/18811203-JN22.jpg",
    "limit": "No relation asserted; fixed Jane domain cannot cover whole series without further assumptions.",
    "outside_Jane_0_79": [
      100,
      90
    ],
    "printed_clear": "Poss.",
    "sha256": "b26f33d8049d77f6ba8f0e9e0bec60b6ddbb82860838de6c49eeac1be86804d6",
    "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811203-JN22.jpg",
    "source_status": "non-resolus"
  },
  "LB48": {
    "cipher_body": "Ezovib, xzfc, ifv wf szei,v nzrhlm xzkrgzrmv Irasvi.",
    "competing_projections": {
      "alphabet_25_no_w": "uakdqy, catx, qtd ?t gauq,d lahrnm caohsahmd qhzgdq.",
      "plain_prefix_transformed": "hg-valery, caux, rue du havr,e maison capitaine rizher.",
      "shifted_reflection_minus_1": "uzkdqx, bztw, qtd ct gzuq,d lzhrnm bzohszhmd qhygdq.",
      "shifted_reflection_plus_1": "wbmfsz, dbvy, svf ev ibws,f nbjtpo dbqjubjof sjaifs."
    },
    "historical_control": {
      "cipher": "Ezh Kivmwiv Ovggiv Ifv Nzihloorvi.",
      "image": "1897/18970507-70-71.jpg",
      "limit": "Existing Müller plaintext, other signature and 16 years later. Independent document for convention, not a proof of distinct persons or blind key recovery.",
      "literal": "vas prendre lettre rue marsollier.",
      "sha256": "f0ab4f0bd217bc68e4d4191cae7ee8da7b2c4cf1eb6a4e93eca88a53eee1cab1",
      "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1897/18970507-70-71.jpg"
    },
    "image": "1881/18810731-LB48.jpg",
    "letters": 41,
    "literal": "St-valery, caux, rue du havr,e maison capitaine rizher.",
    "printed_clear_prefix": "St-",
    "printed_header": "L. B. 48.",
    "published_table_discrepancies": {
      "d": {
        "canonical": "w",
        "published": "y"
      }
    },
    "roundtrip_casefold": true,
    "sha256": "851a98ad4d4c75953c86919cb6050c564a8908ac75ba6014503093680969bb59",
    "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810731-LB48.jpg",
    "source_status": "non-resolus",
    "status": "strong candidate; independent review pending"
  },
  "limits": "Retrospective frozen key projections; no new catalogue entries or independent review.",
  "negative_probes": [
    {
      "cipher": "1453cf 3m g3e3l",
      "frozen_keys": {
        "42": "bdicnt ch ycrcx",
        "42-1881": "bdicnt ch ycrcx",
        "42bis": "bdicnt ch ycrcx"
      },
      "image": "1881/18810409-Favte.jpg",
      "sha256": "4a9b793a204b8166d0eb7547b84abf6d7e8df138c7dc287d0ae720823b9ef8ee",
      "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810409-Favte.jpg",
      "source_status": "non-resolus"
    },
    {
      "cipher": "78d3hg o4c4 b38 82ge8h8 5x738 7gbde8 f4bde4 1368eg f808hg 4 b8eh423 h3 b8c2g xc 0873g h",
      "frozen_keys": {
        "42": "amkcwy ?dnd pcm mfyrmwm i?acm aypkrm tdpkrd bcemry tmlmwy d pmrwdfc wc pmnfy ?n lmacy w",
        "42-1881": "amkcwy ldnd pcm mfyrmwm i?acm aypkrm tdpkrd bcemry tmlmwy d pmrwdfc wc pmnfy ?n lmacy w",
        "42bis": "amkcwy ldnd pcm mfyrmwm i?acm aypkrm tdpkrd bcemry tmlmwy d pmrwdfc wc pmnfy ?n lmacy w"
      },
      "image": "1881/18810618-83.jpg",
      "sha256": "a591932240e3c28399a863b8780b6c7040547b6900a55140bb1f0ec21501fbb2",
      "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810618-83.jpg",
      "source_status": "non-resolus"
    },
    {
      "cipher": "Bonic do a visol liblinis car sav nin tsigat do",
      "image": "1881/18810523.jpg",
      "mirror": "ylmrx wl z erhlo oryormrh xzi hze mrm ghrtzg wl",
      "routes": {
        "evenodd": "BNCOVSLILNSASVITIADOIDAIOLBIICRANNSGTO",
        "interleave": "BIOSNCIACRDSOAAVVNIISNOTLSLIIGBALTIDNO",
        "pairs": "OBINDCAOIVOSLLBIILINCSRAASNVNISTGITAOD",
        "reverse": "ODTAGISTNINVASRACSINILBILLOSIVAODCINOB",
        "telly": "BOODNTIACGDIOSATVNIISNOVLALSIRBALCISNI"
      },
      "sha256": "8000add91982927582a670758ae2ba03fc152f4abe9b378a7e30f476597bbe02",
      "source": "https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18810523.jpg",
      "source_status": "non-resolus"
    }
  ]
}
````

### experiments/chatgpt_mix25b_vta_quarantine.py

````python
"""Separate operational quarantine audit. NEVER import as language/solver data.
Facsimile comparison only, no specialized key fitting or scoring."""
import hashlib,json
from pathlib import Path
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
def ev(im,groups):
    p=R/"01_Cryptogrammes"/im
    return {"image":im,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"selected_printed_groups":groups}
def main():
    archive=E/"chatgpt_mix24_vta_specialized.json";a=json.loads(archive.read_text())
    assert len(a["image_ids"])==19
    assert "1878/18781226-Valentin.jpg" in a["image_ids"]
    rows=[ev("1878/18781226-Valentin.jpg",["2sm5u4","v8217l","ftvg"]),
          ev("1879/18790114-Valentin.jpg",["2sm5u4","ftvg","v8217l"]),
          ev("1878/18781010-Valentin.jpg",["l84q7","vd5ph","-l-t5du2","q-l-l","4-l-q8","85xdrs","2sxd7tl","mvg","2t-l-8"])]
    common=sorted(set(rows[0]["selected_printed_groups"])&set(rows[1]["selected_printed_groups"]))
    assert len(common)==3
    print(json.dumps({"archive_sha256":hashlib.sha256(archive.read_bytes()).hexdigest(),
      "archive_records":19,"facsimile_selected_groups":rows,"december_january_common":common,
      "decision":"Maintain both quarantines. Three repeated groups strengthen the link to January; October only similar signature/glyph repertoire in this limited inspection. No key identity or plaintext confirmed. Original archive unchanged.",
      "limit":"l/1 glyph uncertainty retained. These results are isolated, not a generalist dataset, score or hyperparameter input."},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
````

### experiments/chatgpt_mix25b_vta_quarantine.json

````json
{
  "archive_sha256": "e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151",
  "archive_records": 19,
  "facsimile_selected_groups": [
    {
      "image": "1878/18781226-Valentin.jpg",
      "sha256": "97038fbcdde26f56716e27f0805c166dd67982065296f707269558f8401b2cde",
      "selected_printed_groups": [
        "2sm5u4",
        "v8217l",
        "ftvg"
      ]
    },
    {
      "image": "1879/18790114-Valentin.jpg",
      "sha256": "6af9b4e8b5e75937b5d4e5d5d63b3f5cadd3af34f5a1b67d4211952e9de215b6",
      "selected_printed_groups": [
        "2sm5u4",
        "ftvg",
        "v8217l"
      ]
    },
    {
      "image": "1878/18781010-Valentin.jpg",
      "sha256": "eeb15a0867144d298861d73a4729acf13b289166a64e69cf28d87fe92a04c226",
      "selected_printed_groups": [
        "l84q7",
        "vd5ph",
        "-l-t5du2",
        "q-l-l",
        "4-l-q8",
        "85xdrs",
        "2sxd7tl",
        "mvg",
        "2t-l-8"
      ]
    }
  ],
  "december_january_common": [
    "2sm5u4",
    "ftvg",
    "v8217l"
  ],
  "decision": "Maintain both quarantines. Three repeated groups strengthen the link to January; October only similar signature/glyph repertoire in this limited inspection. No key identity or plaintext confirmed. Original archive unchanged.",
  "limit": "l/1 glyph uncertainty retained. These results are isolated, not a generalist dataset, score or hyperparameter input."
}
````

### experiments/chatgpt_mix25b_deferred.md

````text
# Reprise MIX25-BENCH / MIX25-FAMILIES (non exécuté)

Les deux tâches restent réservées, non terminées. Le capteur réel n'est pas
disponible. Aucun lot intensif avant mesure fiable fraîche renouvelée pendant
le travail; pause 40,0 C, reprise <=39,0 C, plafond 40,5 C. Le script de
transition 024 est une politique synthétique, pas une surveillance.

1. Obtenir un dispositif de mesure batterie réel et vérifier son renouvellement,
   échec fermé, hystérésis, bornes temporelles des lots, checkpoints et reprise.
   Une seule charge lourde, priorité basse. Aucun snapshot manuel ne suffit.
2. Construire un manifeste de correspondances et de références indépendantes,
   avec attestation d'exposition avant ouverture des clairs finaux. Reprendre
   chatgpt_mix25_manifest.py; utiliser StrictScope (IDs, alias, clairs et
   copies exactes de ciphertext). VTA et Valentin restent exclus de toute
   sélection, modèles et métriques. Ne pas importer le JSON de quarantaine.
3. Geler corpus linguistiques séparés par document/correspondance/langue,
   normalisation, scores de référence, seuils et budgets. Comparer les
   modèles de français, anglais et portugais sur développement indépendant,
   puis tester le mélange seulement s'il est justifié. Les petits résultats
   MIX25b dégradent souvent la clé initiale, ne pas promouvoir leurs réglages.
4. Utiliser fit_tokens et periodic_classes pour petits domaines; comparer
   MIX25 exact à sparse_exact sur objectifs identiques, caps et top-k. Pour
   recuit, ablation KL 0/1,25, collision 0/0,65, cache 0/1024 et température,
   seeds fixées; inclure clés initiales et alternatives, évaluer coût réel
   CPU/RSS, appels de facteur et consultations, couverture et erreurs.
   Le cache reste optionnel; pas de native KL ni checkpoint validé. Séparer
   temps de pré-calcul et de recherche. Comparer sur témoins jamais exposés,
   avec négatifs et perturbations; ne pas comparer scores d'objectifs distincts.
5. Pour systèmes à unités mixtes, appliquer le trie DAG et les contraintes
   lexicales 024/025 sur grammaires gelées; ne pas supposer une correspondance
   arbitraire de mots. Réserver les vrais tests indépendants par correspondance.
6. Vérifier LB48 (nom final, préfixe et ponctuation) et 18810609-8 (l/1/i,
   f/b/t) avec Codex. Chercher nouvelles preuves sur A14 rang/page ou
   ligne/page, non nouveau criblage Landais. Reprendre les discriminants
   Jane, OPQ, Linette, 5/Souci, MIG/BMA, M1, V/BODI et AIM du protocole 025;
   NUM1900-MATIN et KEY15-BOOK restent à Codex. Aucun nouveau résultat
   sur ces familles n'est prétendu ici. Ne pas rejouer 021–025.

Les scripts légers MIX25b sont déjà exécutés, leurs sorties conservées; les
expériences ci-dessus sont préparées au niveau du protocole et de la
passerelle réutilisable, pas exécutées ni toutes intégrées en natif.
````

### reports/chatgpt-campagne-025-complement.sha256

````text
15f45e9c69c191728fe52d55bfe461b3d028fa2b5554cfbeedd9267c21489fa3  experiments/chatgpt_mix25b_engine.py
d5cf980b32928c46f0becd447e7dc6ef1b9e6b2c52f5b0f082fcddc9df1d69dd  experiments/chatgpt_mix25b_exact.py
f8dac5c5e8fac9f34220aed6492a1eb72ec33b0f5bd3a039a815941985bb14ce  experiments/chatgpt_mix25b_bench.py
3c999002bdb92835b2392476e0815620cba1732cfaacabe6433e9257a994258b  experiments/chatgpt_mix25b_bench.json
63cb944655f8e33323df177bf7f96dd3b62bc282d49a233dbe28522232311a37  experiments/chatgpt_mix25b_targets.py
446b7d7504550b10c5c37d71611719115b1b8ce5391b83e96a38831c889f526d  experiments/chatgpt_mix25b_targets.json
9241a53059d38404a11749784e94d4da000de6ddd033eb4413e8b66a8f6d457a  experiments/chatgpt_mix25b_vta_quarantine.py
04d94e6488120ea1dfb2bb3c6be06aeab273bb33361b5b1bec7a83f63e2f9fb1  experiments/chatgpt_mix25b_vta_quarantine.json
327040cad04a6760a735f3c306d5a713e6a60b024eb7e6c15d9a1f0594c54bc4  experiments/chatgpt_mix25b_deferred.md
b0b55ab1eeab36803a2e52fd698bdd59b2e2783a690b66a49aa7e57dd89128ca  reports/chatgpt-campagne-025-complement.md
````

