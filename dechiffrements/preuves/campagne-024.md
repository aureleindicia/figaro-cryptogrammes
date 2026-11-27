# Campagne 024 — audit borné, segmentation et séparation VTA

## Périmètre et état

27 novembre 2026, MIX24, ChatGPT. Base distante initiale 8f4b87f4f81ad268ed3065be2ef16c7ce796384f. Manifeste 023 déjà contrôlé avant compaction. Catalogue de référence 295 confirmations, aucune modification ni intégration. Jane, ECAD, TELLY, CH1886/1884 et NUM1900 restent candidats à revue. NUM1900 et KEY15-BOOK/NUM1900-MATIN sont attribués à Codex; aucun empiétement.

## Exécuté : moteur

Nouveaux modules indépendants des versions 022–023 figées.

- chatgpt_mix24_primitives.py : DFS de segmentation avec propagation immédiate des contraintes de correspondance et d'injectivité, bornes de longueur résiduelle, déduplication des tables complètes. Cap de nœuds ou de solutions signalé comme truncated; aucune table de préfixe n'est présentée comme solution. L'impossibilité et l'unicité ne sont interprétables que dans la classe déclarée et sans troncature.
- Décodeur DAG top-k de chemins, contexte de trois caractères ET longueur de sortie dans l'état, préservation des tokens et de la couverture, classement par score moyen incluant EOS. Le fallback inconnu consomme un caractère seulement quand aucun token connu ne commence à cette position; ce n'est pas une exploration de tous les modèles open-set. Le cap renvoie une recherche non concluante, pas un classement partiel.
- Six routes validées dont TELLY, inverses explicites et erreur sur route inconnue. Équivalence sur ajustement conservant toutes les prédictions distinctes hors ajustement. Pas de sélection de clé par référence claire du témoin.
- Test synthétique contre oracle exhaustif minuscule, contradiction, caps, homophonie, trois chemins dont deux de même clair, inconnus, token vide, 78 aller-retours (6 routes x 13 longueurs), rechiffrement TELLY exact et deux clés équivalentes sur train mais divergentes sur témoin. Exécution locale bornée à 3 s, retour 0, durée outil 1,10 s.

Commande : PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 3 python experiments/chatgpt_mix24_test.py

Ces tests établissent les propriétés mécaniques dans leur périmètre, pas un gain de vitesse ou de taux de déchiffrement sur corpus réel. DFS Python récursif : réservé aux petits cas et bornes explicites, pas un nouveau moteur natif optimisé validé. Le protocole prospectif précise les comparaisons à budget égal et la mesure des gains. Aucun gros recalcul des modèles.

## VTA — nouvelle consigne utilisateur

Exclusion temporaire de VTA du réglage, des cibles et des métriques du moteur généraliste; ne pas laisser ce cas atypique orienter ses hyperparamètres. chatgpt_mix24_scope.py filtre les identifiants, signatures et systèmes; test synthétique réussi. chatgpt_mix24_vta_archive.py exporte un instantané séparé, sans toucher aux originaux : 19 identifiants d'images, 19 lignes du catalogue, 19 lignes de métadonnées et les cas VTA complets des JSON recuit 022 V1/V2, dans chatgpt_mix24_vta_specialized.json (43 Kio environ). Les fac-similés restent aux chemins originaux référencés. Le futur banc doit appliquer aussi l'exclusion par identifiant de cet instantané et auditer les alias. Aucun entraînement nouveau exécuté; les anciens solveurs et leurs résultats restent intacts.

VTA spécialisé différé : 22/159 puis 21/159 positions correctes en homophonie, 27 symboles dans l'ancien cas, injection impossible dans alphabet 26. Pas de conclusion sur la vraie classe cryptographique. Ne pas supprimer la famille ni compter son exclusion comme une amélioration algorithmique. AGENTS.md complété, consigne transmise à tous via coord.py.

## Contrôles de sources et nouveaux résultats

Relu JSON Jane et NUM1900, sans réexécuter leurs recherches. Image Jane 06/09/1886 : 1925 imprimé sans séparateur, ambiguïté conservée; aucune lecture nouvelle. Image nº23 18/09/1896 : première lettre r visible, donc RAIME reste littéral en extraction impaire, UNIQUEMENT sur deuxième groupe; canal pair non expliqué. Ne pas corriger r en t silencieusement. Aucun nouveau témoin indépendant, aucun nouveau déchiffrement proposé. NUM1900 : 11 valeurs Codex, 21=H proposé, 23=L/V, 15 inconnu; lettre Matin non retrouvée. Aucun nouveau fac-similé Matin vérifié.

## Température et auxiliaires

Demande humaine ur_sz5p5p4nae2f marquée DONE, mais experiments/thermal/native-sample.json est vide (0 octet, 15:43:43 UTC). Ce n'est pas une mesure. Pas de nouvelle tentative identique, aucun traitement intensif ou prolongé. chatgpt_mix24_thermal.py ajoute une politique pure avec fraîcheur monotone, hystérésis, rejet de valeur invalide/future/périmée et échec fermé. Douze cas synthétiques réussis, dont pause à 40 et maintien de pause à 39,5. Pas de capteur réel, passerelle native, watchdog ni garantie physique; la température maximale n'a pas été mesurée. Limite 40,5 C, pause 40, reprise <=39. AGENTS.md explicite que le contrôle manuel ponctuel n'autorise pas de lot lourd. Le plafond réel reste non vérifiable.

RAM disponible 3049 Mio, swap utilisé 6779 Mio au dernier contrôle. Aucun arrêt de Codex, aucun redémarrage, aucun nouveau navigateur. Quatre auxiliaires toujours failed/non revivable, deux slots libres; logs 15:49:33 et 15:50:09 UTC : core tunnel poll transport failed (network_error), compteurs 42/43. Indice réseau, pas preuve de la cause des échecs initiaux. Aucun cinquième essai. Aucun nouveau retour Codex observé; la boîte contient le message diffusé MIX24.

## Préparé mais non exécuté

chatgpt_mix24_protocol.md : exclusion VTA, inventaire d'exposition avant split prospectif, ablation score/KL/pénalité homophone/température, métriques macro par famille, budget égal, négatifs, clés gelées et cibles nouvelles. Le manifeste prospectif des témoins n'est pas encore construit; la sélection finale n'est donc pas prétendue indépendante. Le recuit, les recherches exhaustives larges, modèles natifs incrémentaux/checkpoints et les expériences nouvelles restent à implémenter/exécuter lorsque la mesure réelle renouvelée est disponible. Ne pas réexécuter les 021–023 à l'identique.

Phase bornée d'audit et de préparation achevée, recherche globale ouverte. Priorité reprise : acquisition fiable de température, développement généraliste hors VTA, puis véritables annonces irrésolues et revue indépendante. Pas de hausse artificielle du compteur.

## Annexes reproductibles

### experiments/chatgpt_mix24_primitives.py

````python
"""Bounded constraint and decoding primitives, separate from frozen MIX22/23.
No linguistic corpus loaded by this module. Scores are conditional rankings.
"""
from collections import defaultdict
import math

def learn_segments(pairs, maxlen=3, injective=True, node_limit=10000, solution_limit=128):
    """Exact DFS within explicit bounds; only fully consistent keys returned.
    A truncated result never establishes uniqueness or impossibility.
    A node is an attempted token assignment (including rejected assignments).
    """
    pairs = sorted(pairs, key=lambda x:(abs(len(x[0])-len(x[1])),len(x[0]),x))
    if min(maxlen,node_limit,solution_limit)<1 or any(not c or not p for c,p in pairs):
        raise ValueError("invalid bounds or empty alignment")
    nodes=0
    solutions=set()
    stop=None
    def visit(i,pos,j,key,rev):
        nonlocal nodes,stop
        if stop: return
        if i==len(pairs):
            signature=tuple(sorted(key.items()))
            if signature not in solutions:
                if len(solutions)>=solution_limit:
                    stop="solution_limit"
                else: solutions.add(signature)
            return
        cipher,plain=pairs[i]
        if j==len(plain):
            if pos==len(cipher): visit(i+1,0,0,key,rev)
            return
        left=len(plain)-j-1
        for size in range(max(1,len(cipher)-pos-left*maxlen),min(maxlen,len(cipher)-pos-left)+1):
            if nodes>=node_limit:
                stop="node_limit"; return
            nodes+=1
            token=cipher[pos:pos+size]; ch=plain[j]
            if token in key and key[token]!=ch: continue
            if injective and ch in rev and rev[ch]!=token: continue
            if token in key:
                visit(i,pos+size,j+1,key,rev)
            else:
                key[token]=ch
                if injective: rev[ch]=token
                visit(i,pos+size,j+1,key,rev)
                del key[token]
                if injective: del rev[ch]
            if stop: return
    visit(0,0,0,{}, {})
    return {"keys":[dict(k) for k in sorted(solutions)],"nodes":nodes,
            "status":"truncated" if stop else ("exhaustive" if solutions else "impossible"),
            "limit":stop,"exhaustive":stop is None}

def segment_decode(s,key,lm,top=5,state_limit=10000,allow_unknown=False):
    """Exact top-k under mean log-score (including EOS), if not truncated.
    Each state includes context AND output length. Distinct token paths retained.
    Unknown fallback consumes one raw character only if no known token matches.
    On a cap return no rankings: an incomplete search is not proof.
    """
    if top<1 or state_limit<1 or any(not t or len(c)!=1 or c in "^$?" for t,c in key.items()):
        raise ValueError("invalid table or bounds")
    dp=[defaultdict(list) for _ in range(len(s)+1)]
    dp[0][("^^^",0)]=[(0., "", ())]
    nodes=0
    for i in range(len(s)):
        matches=[(t,c,True) for t,c in sorted(key.items()) if s.startswith(t,i)]
        if not matches and allow_unknown: matches=[(s[i], "?", False)]
        for (ctx,n),paths in dp[i].items():
            for value,plain,tokens in paths:
                for t,c,known in matches:
                    if nodes>=state_limit:
                        return {"paths":[],"nodes":nodes,"status":"truncated"}
                    nodes+=1
                    dest=dp[i+len(t)][((ctx+c)[-3:],n+1)]
                    score=value+lm.step(ctx,c)
                    if not math.isfinite(score): raise ValueError("nonfinite score")
                    dest.append((score,plain+c,tokens+((t,known),)))
                    dest.sort(key=lambda x:(-x[0],x[1],x[2]))
                    del dest[top:]
        dp[i].clear()
    result=[]
    for (ctx,n),paths in dp[-1].items():
        for value,plain,tokens in paths:
            total=value+lm.step(ctx,"$")
            if not math.isfinite(total): raise ValueError("nonfinite EOS score")
            result.append({"text":plain,"tokens":[t for t,k in tokens],
                "known":[k for t,k in tokens],"score":total/(n+1),"total":total,
                "covered":sum(len(t) for t,k in tokens if k),
                "roundtrip":"".join(t for t,k in tokens)==s})
    result.sort(key=lambda x:(-x["score"],x["text"],x["tokens"],x["known"]))
    return {"paths":result[:top],"nodes":nodes,"status":"exhaustive" if result else "impossible"}

def permutation(n,route):
    if n<0: raise ValueError("negative length")
    z=list(range(n)); m=(n+1)//2
    if route=="identity": p=z
    elif route=="reverse": p=z[::-1]
    elif route=="evenodd": p=z[::2]+z[1::2]
    elif route=="interleave": p=[x for i in range(m) for x in (z[i:i+1]+z[m+i:m+i+1])]
    elif route=="pairs": p=[x for i in range(0,n,2) for x in z[i:i+2][::-1]]
    elif route=="telly": p=[x for i in range(m) for x in ([i,n-1-i] if i<n-m else [i])]
    else: raise ValueError("unknown route")
    assert sorted(p)==z
    return p

def apply_route(seq,route,inverse=False):
    p=permutation(len(seq),route)
    if inverse:
        inv=[0]*len(p)
        for i,j in enumerate(p): inv[j]=i
        p=inv
    return tuple(seq[j] for j in p)

def equivalence_classes(keys,train,test,decode):
    """Retain every key and every distinct holdout prediction within train class.
    Holdout contains ciphertext only; no fit or score on its plaintext.
    """
    groups={}
    for k in keys:
        a=tuple(decode(s,k) for s in train)
        b=tuple(decode(s,k) for s in test)
        groups.setdefault(a,{}).setdefault(b,[]).append(k)
    return groups
````

### experiments/chatgpt_mix24_test.py

````python
from chatgpt_mix24_primitives import *
from itertools import product

class ToyLM:
    def step(self,ctx,c):
        return -0.2 if c=="A" else (-0.5 if c=="$" else -2.)

def run():
    # Compare exact learned keys against tiny independent brute-force oracle.
    pairs=[("010","AB"),("10","B")]
    tokens=["0","1","01","10"]
    oracle=set()
    for vals in product(("", "A","B"),repeat=len(tokens)):
        k=dict((t,c) for t,c in zip(tokens,vals) if c)
        if len(set(k.values()))!=len(k): continue
        if any(not any("".join(ts)==s and "".join(k[t] for t in ts)==p and set(ts)<=set(k)
                       for ts in product(k,repeat=len(p))) for s,p in pairs): continue
        oracle.add(tuple(sorted(k.items())))
    r=learn_segments(pairs,maxlen=2)
    assert r["exhaustive"] and {tuple(sorted(k.items())) for k in r["keys"]}==oracle
    assert learn_segments([("1","A"),("1","B")])["status"]=="impossible"
    assert learn_segments([("1234","AB")],node_limit=1)["status"]=="truncated"
    assert not learn_segments([("1234","AB")],node_limit=1)["keys"]
    assert learn_segments([("123","AB")],solution_limit=1)["status"]=="truncated"
    assert learn_segments([("1","A"),("2","A")],injective=False)["status"]=="exhaustive"
    assert learn_segments([("1","A"),("2","A")])["status"]=="impossible"
    # Two distinct segmentations share the same text and terminal context.
    lm=ToyLM()
    key={"1":"A","11":"A","2":"B"}
    r=segment_decode("111",key,lm,top=10)
    assert len(r["paths"])==3 and all(p["roundtrip"] for p in r["paths"])
    assert [p["score"] for p in r["paths"]]==sorted((p["score"] for p in r["paths"]),reverse=True)
    assert sum(p["text"]=="AA" for p in r["paths"])==2
    unknown=segment_decode("1x2",key,lm,allow_unknown=True)["paths"][0]
    assert unknown["text"]=="A?B" and unknown["covered"]==2 and unknown["roundtrip"]
    assert segment_decode("1x2",key,lm)["status"]=="impossible"
    assert segment_decode("111",key,lm,state_limit=1)["status"]=="truncated"
    try: segment_decode("1",{"":"A"},lm)
    except ValueError: pass
    else: raise AssertionError("empty token accepted")
    routes=("identity","reverse","evenodd","interleave","pairs","telly")
    for n in range(13):
        for route in routes:
            z=tuple(range(n))
            assert apply_route(apply_route(z,route),route,True)==z
    try: permutation(3,"typo")
    except ValueError: pass
    else: raise AssertionError("invalid route accepted")
    cipher="CSMLVEPOIDCIEEAOCEIJTNUPIOTDSDETIEMAUIAIEUELPSEESRERDTJRRESMRZIAATE"
    plain="CESTMALAVIEZPROMISDECRIREJETADORCEERISJETENSUPPLIEOUTEDISADIEUTAIME"
    assert "".join(apply_route(cipher,"telly"))==plain
    assert "".join(apply_route(plain,"telly",True))==cipher
    def decode(s,k): return tuple((v-k[i%2])%5 for i,v in enumerate(s))
    classes=equivalence_classes([(1,2),(1,3)],[(4,)],[(4,4)],decode)
    assert len(classes)==1 and len(next(iter(classes.values())))==2
    print("MIX24: oracle, caps, segmentation, unknown, 78 route roundtrips, TELLY, holdout equivalence OK")
if __name__=="__main__": run()
````

### experiments/chatgpt_mix24_thermal.py

````python
"""Pure fail-closed thermal policy. Not a sensor, watchdog or batch launcher.
Caller must acquire genuine battery samples, timestamp using one monotonic
clock, and keep state across checkpoints. No file polling or CPU work here.
"""
import math

def transition(previous, sample, now, max_age=5.0):
    if previous not in ("paused", "running"):
        raise ValueError("invalid state")
    def finite(x):
        return isinstance(x,(float,int)) and not isinstance(x,bool) and math.isfinite(x)
    if not isinstance(sample,dict):
        return "paused","missing sample"
    temp=sample.get("temperature")
    stamp=sample.get("monotonic")
    if not all(map(finite,(temp,stamp,now,max_age))) or max_age<=0:
        return "paused","invalid sample or clock"
    if not -10<=temp<=80 or not 0<=now-stamp<=max_age:
        return "paused","stale, future or out-of-range sample"
    if temp>=40.0:
        return "paused","preventive threshold"
    if previous=="paused" and temp>39.0:
        return "paused","wait for <=39.0"
    return "running","eligible at checkpoint only; no physical guarantee"

def selftest():
    cases=[
        ("paused",39,10,10,"running"),
        ("paused",39.1,10,10,"paused"),
        ("running",39.9,10,10,"running"),
        ("running",40,10,10,"paused"),
        ("running",40.5,10,10,"paused"),
        ("running",41.8,10,10,"paused"),
        ("running",39,4,10,"paused"),
        ("running",39,11,10,"paused"),
        ("running",True,10,10,"paused"),
        ("running",float("nan"),10,10,"paused"),
    ]
    for state,temp,stamp,now,expected in cases:
        assert transition(state,{"temperature":temp,"monotonic":stamp},now)[0]==expected
    assert transition("running",None,10)[0]=="paused"
    state,_=transition("running",{"temperature":40,"monotonic":10},10)
    assert transition(state,{"temperature":39.5,"monotonic":11},11)[0]=="paused"
    print("MIX24 thermal: 12 synthetic cases OK; no real sensor or batch tested")

if __name__=="__main__":
    selftest()
````

### experiments/chatgpt_mix24_scope.py

````python
"""MIX24 prospective generalist scope. VTA is never a tuning/evaluation input.
Historical artifacts are immutable; the specialized archive is not a training set.
"""
import re

def is_vta(value):
    return bool(re.search(r"(?<![A-Z])V[. _-]*T[. _-]*A(?![A-Z])",str(value).upper()))

def specialized(row):
    fields=[row.get("image",""),row.get("cle",""),row.get("family","")]
    fields.extend(row.get("systemes_source",[]) or [])
    fields.extend(row.get("identifiants_source",[]) or [])
    return any(map(is_vta,fields))

def split_scope(rows):
    general,special=[],[]
    for row in rows:
        (special if specialized(row) else general).append(row)
    return general,special

def general_cases(cases):
    return {name:case for name,case in cases.items() if not is_vta(name)}

def selftest():
    rows=[{"image":"1877/18770101-VTA.jpg"},{"cle":"VTA-1877"},
          {"identifiants_source":[{"valeur":"V. T. A."}]},{"image":"LC15.jpg"}]
    general,special=split_scope(rows)
    assert len(general)==1 and len(special)==3
    assert list(general_cases({"42bis":1,"VTA-1877":2,"LC15":3}))==["42bis","LC15"]
    print("MIX24 scope: VTA isolation synthetic checks OK")

if __name__=="__main__":
    selftest()
````

### experiments/chatgpt_mix24_protocol.md

````text
# MIX24 — prospective protocol (NOT RUN)

## Scope and separation
VTA is temporarily excluded from generalist language-model fitting, calibration,
parameter selection, aggregation of benchmark results and unresolved-target search.
Use chatgpt_mix24_scope.py for metadata and case filtering; audit the excluded
image IDs and propagate the exclusion across aliases before constructing splits.
Keep VTA data, facsimiles, catalogue and previous results immutable. The
specialized archive is not a source of generalist hyperparameters.

## Prospective experiment
1. Produce a manifest of every image previously used for training or evaluation
   by campaigns 021–023 and older known-control scripts. Deduplicate images,
   reprints, overlapping plaintext and correspondence IDs. Freeze fresh
   known-reference dates before training. If exposure cannot be established,
   label the result retrospective, not prospective.
2. Select separate development and final test correspondences, with fixed
   ciphertext-only target IDs. Never select hyperparameters on final witnesses.
   Compare at equal evaluated-move budgets and report CPU/RSS/wall time.
3. Factorial ablation: conditional versus frequency score; KL 0 versus 1.25;
   homophone pair penalty 0 versus 0.65; original versus revised temperature
   schedule. Change one factor for paired comparisons, same seeds and splits.
   Report macro accuracy across non-VTA families, exact ad recovery, coverage,
   collapse (unique outputs and letter entropy), and false positive rates.
   Do not pool long advertisements to hide poor family performance.
4. Evaluate structured periodic/affine, constraint segmentation, and permutation
   classes separately. Rank by calibrated family-specific score plus complexity;
   retain equivalent keys and holdout disagreements. In particular use exact
   prefix pruning and bounded search rather than a free mapping of word codes.
5. On genuinely unresolved ads, freeze proposed rule and transcription before
   external witness validation. Test matched nulls, preserve all alternatives,
   verify facsimiles and request independent review before catalogue change.
   Prioritize short targets with repeated symbols or cross-ad constraints.
6. Only implement/run heavy comparisons once a renewed real battery reading is
   available. Start <=39 C, pause >=40 C, never intentionally exceed 40.5 C.
   Use one low-priority worker, short checkpointed batches with bounded RAM,
   stop on sensor failure. Synthetic gate is not a watchdog. No batch authorized
   by the current zero-byte native-sample.json.

## VTA specialized track (deferred)
Preserve original V1/V2 JSON, raw transcriptions and the subset of matching
metadata/catalogue rows. Its prior homophonic test 22/159 then 21/159 and 27
observed symbols suggest testing non-injective or structured/mixed mechanisms,
not forcing a 26-letter bijection. This is a hypothesis, not a diagnosis.
No new specialized computation during generalist optimization.
````

### experiments/chatgpt_mix24_vta_archive.py

````python
"""Export an isolated VTA snapshot without touching the historical sources."""
import json
from pathlib import Path
from chatgpt_mix24_scope import specialized, is_vta

def main():
    root=Path(__file__).resolve().parent
    corpus=root.parents[1]/"Figaro"
    records=[json.loads(line) for line in (corpus/"07_Decouvertes/preuves/lectures.jsonl").open()]
    meta=[json.loads(line) for line in (corpus/"Audit/donnees/annonces.jsonl").open()]
    ids={r["image"] for r in records+meta if specialized(r)}
    data={"image_ids":sorted(ids),"catalogue":[r for r in records if r["image"] in ids],
          "metadata":[r for r in meta if r["image"] in ids],"historical_cases":{}}
    for v in ("chatgpt_mix22_anneal","chatgpt_mix22_anneal_v2"):
        src=json.loads((root/(v+".json")).read_text())
        data["historical_cases"][v]={k:x for k,x in src["cases"].items() if is_vta(k)}
    assert ids and all(data["historical_cases"].values())
    target=root/"chatgpt_mix24_vta_specialized.json"
    with target.open("x") as f: json.dump(data,f,ensure_ascii=False,indent=2,sort_keys=True)
    print("VTA snapshot:",len(ids),"image IDs,",len(data["catalogue"]),"catalogue rows,",len(data["metadata"]),"metadata rows")

if __name__=="__main__": main()
````

### reports/chatgpt-campagne-024.sha256

````text
522e63f24078debfec3e3a748f6d65d533c90e2f51326d46abee7261032c8219  experiments/chatgpt_mix24_primitives.py
ba89a730cdcddf46e8063a77f2f30f3e47a710d619cb4acb40dfbdccbbba5dd1  experiments/chatgpt_mix24_test.py
5ed4be4ab1efbf2cef9290d0f8945de21a8e6be8e23cd570012138920ca25b37  experiments/chatgpt_mix24_thermal.py
c3c080c8d2b97cc3eed32e4660c9d1bb92d6845bae7e24b3fb36a5ae111217ff  experiments/chatgpt_mix24_scope.py
e2bf874b0c0792f13b2a8069787b87a932269778cb0913735402c2f72091c4d1  experiments/chatgpt_mix24_protocol.md
1f3ba9b19985ba848716d462280b662da97db3fce385ef772787a89a1ad34e3b  experiments/chatgpt_mix24_vta_archive.py
e751787d116ebe4bb22e6aefc3865f905c46f8c75a18a7ccebfa9ebe08807151  experiments/chatgpt_mix24_vta_specialized.json
202d5f269e96d665f824ae079938a50ccd3819db30800fc95796069ed8732d01  reports/chatgpt-campagne-024.md
````

