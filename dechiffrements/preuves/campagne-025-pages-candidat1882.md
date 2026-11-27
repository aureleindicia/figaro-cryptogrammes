# MIX25f — pagination, inverse ambigu et candidat du 2 avril 1882

27 novembre 2026. Tête de départ 399f91e5cb6f013062ada85b126be11389e5ab75. Les neuf fichiers techniques et les trois JSON ont été retrouvés; aucune réexécution des solveurs à la consolidation. MIX25-BENCH et MIX25-FAMILIES restent ouvertes. KEY15-BOOK et NUM1900-MATIN réservées à Codex, auquel les résultats et consignes ont été transmis lors de son retour annoncé; pas de réponse nouvelle observée. PAUSE présente, capteur natif vide; dernière mesure humaine 33 °C, non renouvelable. Aucun lot intensif ni auxiliaire relancé.

## Pagination et intégration
Pages réutilise le magasin immuable SHA256 de 25d, JSON canonique, pages de couples triés [clé,valeur], descripteurs première/dernière clé, hash et taille en entrées. Défauts 16384 octets, 256 entrées et 65536 pages par run. Lecture directe au plus page_bytes+1, contrôle empreinte, ordre strict, valeurs numériques finies, bornes et descripteur. Refus plutôt que troncature des entrées trop grandes et index excessifs. from_mapping trie un dictionnaire entier; calcul incrémental de taille des couples. Fusion triée additive, une page de sortie par étape, deux pages sources au maximum dans le cache local, curseurs persistants; interruption coopérative laisse l'état entrant intact. Blocs précédents non réécrits. Reader: dichotomie index puis page, LRU borné en octets sérialisés, compteurs loads/bytes/peak_bytes; bloc absent ou corrompu est une erreur et non un zéro.

PagedFusion reprend les deltas de compilation 25d ou convertit une fusion 25e terminée sans relire les textes. Vérifie état, curseurs et totaux, identité liée aux paramètres, source et état legacy. Clés C:ngramme et T:contexte distinctes; retenues binaires, état scellé (cursor, levels, pending, merge, merge_level, phase, characters, final, merge_pages, read, written). Une entrée, retenue, page de fusion ou finalisation par étape. scheduled_batch utilise Scheduler et identité manifeste/fusion. Refus modèle incomplet. PagedLM applique exactement le lissage HistoricalLM: unigramme (count+1)/(characters+len(alphabet)), contextes (count+alpha*p)/(context_total+alpha), log pour step; compatible language_factors.

PagedTables adapte les tables terminées de ResumableExact, un Reader actif à la fois, deepcopy sans copier les blocs. PagedExact scelle état codec2 et table_runs; initial, batch, result, scheduled_batch; garde LM actualisée et cache vidé avant/après lot. Migration état brut 25c testée; codec1 25d implémenté par lecture d'une table à la fois, non testé ici. Migration réservée à même objectif/manifeste vérifié; pas de transfert automatique de job. prepare réutilise 25e/25d, StrictScope, contrôle archive, séparation train/test, refus clairs réservés, domaines explicites. Manifeste lie nouveaux modules, paramètres pages/cache; build reconstruit compilateur vérifié, fusion, LM, facteurs et solveur; identité liée à compilation et fusion. Aucun espace de clés ni objectif réduit.

Limites: delta source entier, index de pages et métadonnées encore en mémoire; table max-marginal partielle et frontière DFS monolithiques. Les octets JSON ne bornent pas RSS, objets Python ni index. Coût I/O, fsync et stockage cumulé non caractérisés; pas de CLI, daemon, capteur réel ou validation du stockage partagé. Aucun gain global de vitesse, exactitude ou mémoire démontré.

## Validations sauvegardées
Tests minuscules réussis précédemment sous ulimit -t 1, PYTHONDONTWRITEBYTECODE=1, nice -n 15, timeout 6 (pages) ou 5 (targets, inverse). JSON conservés. AB/AC, 4 caractères; page 40 octets/3 entrées, cache 80. 10 lots fusion, 3 pages finales, 3 pages produites en fusion, 10 entrées lues/7 écrites (compteurs logiques). Plus grande page 33 octets; ancien dictionnaire combiné 58 octets; pic cache sérialisé 74/80, non RSS. 9/9 probabilités identiques; conversion 25e mêmes descripteurs. Interruption garde laisse entrée intacte, fusion c=3, altération par espace rejetée puis bloc restauré, Valentin rejeté, modèle inachevé refusé. Scheduler avec capteur/horloge fictifs: PAUSE temporaire bloque, premier lot checkpointé et repris; autres lots directs. Ancien/nouveau/migration brute 25c: mêmes résultats exhaustifs, 5 évaluations de table, 3 nœuds, 2 feuilles, 0 coupe, 7 consultations, 2 lots, frontière 0. Clés (0,1) et (0,2) score -2.8075967468946166. CPU 0.318997281 s, RSS max 24732 KiB. Pas de preuve de réduction RSS globale.

## Décodeur à inverse ambigu
decode(scope,row,lm,forward,top,proposal_limit,state_limit,unknown,guard): table clair→chiffré fixée, inverse multivalué, StrictScope, canon, DP top-k par contexte d'ordre LM-1. Chemins distincts, ordre déterministe, Fraction.from_float pour somme exacte des incréments binaires flottants. Pas de recherche de clé; plafonds explicites; troncature sans classement, signe inconnu refusé ou conservé '?' avec reset contexte. Couverture et nombre de séquences du modèle déclaré, non de tous les clairs possibles. Garde coopérative, pas de checkpoint propre ni ordonnanceur réel; fractions potentiellement coûteuses. Scores non comparables à objectifs/couvertures différents sans protocole.
Oracle XXYXX, A/B→X, C→Y, LM ABACABAC ordre2: 16 séquences, 34 propositions, top4 et scores fractionnaires identiques à brute-force: BACAB, AACAB, BACAA, AACAA. Cap 1 tronqué sans classement. Signe inconnu couverture 1/2, preserve deux séquences terminant '?'; Valentin rejeté. CPU 0.0014110769999999828 s, RSS 17204 KiB. Aucun nouveau texte historique classé par ce décodeur.

## Candidat fort partiel — 2 avril 1882
Source 1882/18820402.jpg, SHA256 19e76556c7fb22a491faa70925d56fd8c9c5178850f588a93131397b19258db2, https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820402.jpg. Fac-similé vu deux fois dans la phase précédente, métadonnées Müller sans clair publié, absent du catalogue lors du ciblage.
Transcription: Teonb. ic iabmenab inlinlnt ei ie tenab ebcène ie gnelne ie oab gat ne tnl macame lnaci eo cemaoce négnoct mnb ce tlbie. Anbie.
Lecture proposée: [HENRI ?] [ic irrésolu] T'AIMERAI TOUJOURS ET JE SERAI FIDÈLE JE PLEURE JE N'AI PAS LE SOU MADAME [lnaci irrésolu] EN DEMANDE RÉPONDS-MOI DE SUITE [ALICE ?].
Table centrale clair→chiffré (15→11): A:A D:C E:E F:E I:B J:I L:N M:M N:O O:N P:G R:N S:T T:I U:L.
Inverse: A:A B:I C:D E:E/F G:P I:J/T L:U M:M N:L/O/R O:N T:S. Substitution non injective dans le sens clair→chiffré, distincte de l'homophonie classique (inverse univoque). Calcul canon normalise les accents; transcription imprimée conservée.
Ancrages 58 lettres: iabmenab/TAIMERAI, inlinlnt/TOUJOURS, ei/ET, ie/JE, tenab/SERAI, ebcène/FIDELE, ie/JE, gnelne/PLEURE, ie/JE, oab/NAI, gat/PAS, ne/LE, tnl/SOU, macame/MADAME. Table figée ensuite: eo/EN, cemaoce/DEMANDE, négnoct/REPONDS, mnb/MOI, ce/DE, tlbie/SUITE: 26/26, total 84/101. Le début et la fin étaient visibles et intuitivement reconnus: contrôle rétrospectif, pas aveugle ni indépendant. 3456 inverses admissibles pour la fin avant contraintes linguistiques, hors lettres claires inconnues. Aucun témoin indépendant; pas de confirmation.
Teonb/HENRI et Anbie/ALICE 4/5 chacun; extensions H→T et C→I déduites d'une seule position, conjecturales. ic inverse [J,T]D, contre-crib JE prédit IE 1/2. lnaci inverse U[L,O,R]AD[J,T], contre-crib LUNDI prédit NLOCB 1/5. Ne pas corriger arbitrairement la transcription.
Inverse univoque fixe: au moins 13 conflits sur noyau 84. Périodes 1..8, phase continue (incluant groupes non résolus): 13,12,10,8,7,8,7,5 conflits; phase reset par mot: 13,9,9,9,9,8,8,8. Réfutation seulement des classes testées sous ces cribs. Perturbations R/T 24/26, D/N 19/26, A/I 23/26 vs 26/26; pas de taux de faux positifs.
Autres fac-similés sans clair publié: 18820406 jqfqu lux 1/8; 18820413 qlef uxhqh 2/9; 18820418 21 ke 28 jz 5 lq 12 jnefk zdzl 5 rue 6/18; 18820304-ABM 3an1821d10x42172u6329 2/5 lettres. Empreintes complètes dans targets.json. Couverture des signes observés seulement; aucune extension réfutée universellement, aucune parenté ni lecture nouvelle.

## Série 38
Six annonces 29–30 septembre, 13/18/23/24 octobre 1881; 65 occurrences, 56 codes distincts, sept codes interdates, J'23267. Connectivité non preuve de clé commune. Réemploi JSON 25d SHA256 e702333bf1564c75b471f3a77bab130b937552d3b00642b58a7f2052351854cc. Découpage en deux entiers positifs, zéros initiaux permis. Enveloppe A14 rang≤26/page≤549: 19/56 impossibles, 10 ambigus; inverse 37/56 impossibles, 3 ambigus. Même orientation choisie par code: 16 impossibles (14591,15581,16674,18633,21638,21695,22587,25565,26582,26589,29038,29327,31047,34069,35370,36427). Enveloppes élargies 99/999 et 999/99: zéro impossible, 24 et 26 ambigus. Exclusion de formats directs déclarés, pas de tout répertoire. 8338: A14 direct [8,338], inverse impossible; élargi direct [8,338]/[83,38], inverse [83,38]/[833,8]. Landais 1345 coordonnées: 338.8,338a8,833.8,833a8 absentes de l'inventaire partiel, contrôle ciblé en partie déjà couvert; pas preuve d'absence du livre. HEURES conjectural, aucune nouvelle valeur. Éliminations 25e maintenues. Test targets final CPU 0.017149464000000003 s, RSS 22316 KiB.

## Reprise
Catalogue de référence 295 confirmations; aucun ajout demandé. VTA 19 exclues et Valentin deux quarantaines séparées, StrictScope rejette IDs/alias, clairs identiques et copies exactes normalisées, pas tous alias inconnus/paraphrases. JSON spécialisé jamais entraînement. Jane 229/230, exception 1925, troisième témoin indépendant indispensable; LB48, anglais 18810609-8, NUM1900, ECAD, TELLY, CH1886 restent non intégrés. Respecter les réservations Codex. Prochaines étapes: pagination des tables partielles et frontière, identité des jobs, validation des anciens formats et stockage réel, recherche d'une règle génératrice de la table 1882 et témoin indépendant, série38 contraintes discriminantes. Bench prospectif hors VTA, ablations, coûts I/O/RSS/CPU et validation thermique réelle différés, non exécutés. Ne pas augmenter les limites pour contourner PAUSE; code137 antérieur sans cause démontrée. Quatre échecs auxiliaires, aucun nouvel essai sans preuve.

## Annexes intégrales

### `reports/chatgpt-mix25f-pages-candidat1882.sha256`

````text
5cf563a03e33ad6476dd10a91a88b3005e74255d3f16c971a994830767136b93  experiments/chatgpt_mix25f_ambiguous.py
d27f463b07fef07fd8d82aaec30c8c15411fc9e47ffea1b87bf9012ef6d8496a  experiments/chatgpt_mix25f_ambiguous_test.json
5f8e238f254855c6f159b9b08b4727637be128cec9606b03b5e1fa51a0bb870a  experiments/chatgpt_mix25f_ambiguous_test.py
da2d2e880d9d2149ca510586fd3f4d2d238f3c5a238765212fff0530842c836d  experiments/chatgpt_mix25f_gateway.py
0eaffb419cffdccc3fd01e78fc95d4716d6143f8a93097c784535f63142128d0  experiments/chatgpt_mix25f_pages.py
484769820678556b9cc1f9d100fd5d5ce87d62f5f60aba4614c513c3c1792529  experiments/chatgpt_mix25f_targets.json
5b71f5a254c3c97c9959c23c99465c74c7c16a29c8166946ae0669e0b4763d62  experiments/chatgpt_mix25f_targets.py
0d579a92f52c2b5d7226ad6158102f31db617db6862abf795e7266731c0956ed  experiments/chatgpt_mix25f_test.json
a314da1eb829cce2c1d5d47717d787a7f9ca438542ad6df6f2c32d2b87603a40  experiments/chatgpt_mix25f_test.py
a33c265a4731b9c5fdf59d49396ef1455d13739d7848a0491c6db96966212d87  reports/chatgpt-mix25f-pages-candidat1882.md
````

### `experiments/chatgpt_mix25f_pages.py`

````python
"""MIX25f: bounded serialized pages and resumable sorted-run addition.
No live launcher. Only page payloads are byte-bounded; Python RSS, indexes,
input deltas and checkpoint metadata are not a hard memory bound.
"""
from bisect import bisect_left,bisect_right
from collections import Counter,OrderedDict
from copy import deepcopy
import math,json
from chatgpt_mix25d_store import seal,unseal,encode,digest

class Pages:
    def __init__(self,store,*,page_bytes=16384,page_entries=256,max_pages=65536):
        if any(type(x) is not int or x<1 for x in (page_bytes,page_entries,max_pages)) or page_bytes>store.max_bytes:
            raise ValueError("invalid page budget")
        self.store=store;self.page_bytes=page_bytes;self.page_entries=page_entries;self.max_pages=max_pages
    def fits(self,rows):
        return len(rows)<=self.page_entries and len(encode(rows))<=self.page_bytes
    def write(self,rows,guard):
        guard()
        if not rows or not self.fits(rows) or any(a[0]>=b[0] for a,b in zip(rows,rows[1:])):
            raise ValueError("invalid or oversized page")
        return [rows[0][0],rows[-1][0],self.store.put(rows),len(rows)]
    def read(self,desc,guard):
        guard()
        with self.store.path(desc[2]).open("rb") as f:raw=f.read(self.page_bytes+1)
        if len(raw)>self.page_bytes or digest(raw)!=desc[2]:raise ValueError("page size or integrity failure")
        rows=json.loads(raw)
        if not isinstance(rows,list) or not rows or not self.fits(rows) or len(rows)!=desc[3]:
            raise ValueError("invalid page")
        if any(not isinstance(row,list) or len(row)!=2 or not isinstance(row[0],str)
               or type(row[1]) not in (int,float) or not math.isfinite(row[1]) for row in rows):
            raise ValueError("invalid page row")
        if rows[0][0]!=desc[0] or rows[-1][0]!=desc[1] or any(a[0]>=b[0] for a,b in zip(rows,rows[1:])):
            raise ValueError("page descriptor mismatch")
        return rows
    def validate_run(self,run):
        if len(run)>self.max_pages:raise ValueError("page index cap")
        for i,d in enumerate(run):
            if len(d)!=4 or not isinstance(d[0],str) or not isinstance(d[1],str) or d[0]>d[1] or type(d[3]) is not int or not 1<=d[3]<=self.page_entries:
                raise ValueError("invalid page index")
            if i and run[i-1][1]>=d[0]:raise ValueError("overlapping pages")
    def from_mapping(self,mapping,guard):
        # Input mapping is bounded by the previous block limit, not streamed.
        out=[];rows=[];size=2
        for k,v in sorted(mapping.items()):
            guard();row=[k,v]
            n=len(encode(row))
            if len(rows)>=self.page_entries or size+n+bool(rows)>self.page_bytes:
                if not rows:raise ValueError("one entry exceeds page cap")
                if len(out)>=self.max_pages:raise ValueError("page index cap")
                out.append(self.write(rows,guard));rows=[];size=2
            if n+2>self.page_bytes:raise ValueError("one entry exceeds page cap")
            size+=n+bool(rows);rows.append(row)
        if rows:
            if len(out)>=self.max_pages:raise ValueError("page index cap")
            out.append(self.write(rows,guard))
        self.validate_run(out);return out
    def merge_initial(self,a,b):
        self.validate_run(a);self.validate_run(b)
        return {"a":a,"b":b,"pa":[0,0],"pb":[0,0],"out":[],"read":0,"written":0,"done":False}
    def merge_page(self,state,guard):
        """One output page per call; input page cursors survive interruption."""
        guard();s=deepcopy(state)
        if s["done"]:return s
        cache={}
        def peek(which,pos):
            i,j=pos
            if i==len(s[which]):return None
            if not 0<=i<len(s[which]):raise ValueError("cursor")
            if which not in cache or cache[which][0]!=i:
                cache[which]=(i,self.read(s[which][i],guard))
            rows=cache[which][1]
            if not 0<=j<len(rows):raise ValueError("offset")
            return rows[j]
        def advance(which,pos):
            i,j=pos
            return [i+1,0] if j+1==s[which][i][3] else [i,j+1]
        rows=[];size=2
        while len(rows)<self.page_entries:
            guard();x=peek("a",s["pa"]);y=peek("b",s["pb"])
            if x is None and y is None:break
            take_a=y is None or x is not None and x[0]<=y[0]
            take_b=x is None or y is not None and y[0]<=x[0]
            row=[x[0],x[1]+y[1]] if take_a and take_b else list(x if take_a else y)
            n=len(encode(row))
            if size+n+bool(rows)>self.page_bytes:
                if not rows:raise ValueError("one merged entry exceeds page cap")
                break
            size+=n+bool(rows);rows.append(row)
            if take_a:s["pa"]=advance("a",s["pa"]);s["read"]+=1
            if take_b:s["pb"]=advance("b",s["pb"]);s["read"]+=1
        if rows:
            if len(s["out"])>=self.max_pages:raise ValueError("page index cap")
            s["out"].append(self.write(rows,guard));s["written"]+=len(rows)
        s["done"]=s["pa"][0]==len(s["a"]) and s["pb"][0]==len(s["b"])
        return s

class Reader:
    def __init__(self,pages,run,guard,cache_bytes=32768):
        pages.validate_run(run)
        if type(cache_bytes) is not int or cache_bytes<pages.page_bytes:raise ValueError("invalid cache bytes")
        self.pages=pages;self.run=run;self.starts=[d[0] for d in run]
        self.guard=guard;self.cache_bytes=cache_bytes;self.cache=OrderedDict()
        self.bytes=0;self.peak_bytes=0;self.loads=0
    def clear(self):self.cache.clear();self.bytes=0
    def get(self,k,default=None):
        i=bisect_right(self.starts,k)-1
        if i<0 or k>self.run[i][1]:return default
        if i not in self.cache:
            rows=self.pages.read(self.run[i],self.guard);size=len(encode(rows))
            while self.cache and self.bytes+size>self.cache_bytes:
                _,(_,_,n)=self.cache.popitem(last=False);self.bytes-=n
            self.cache[i]=([r[0] for r in rows],rows,size);self.bytes+=size
            self.peak_bytes=max(self.peak_bytes,self.bytes);self.loads+=1
        self.cache.move_to_end(i)
        keys,rows,_=self.cache[i];j=bisect_left(keys,k)
        return rows[j][1] if j<len(keys) and keys[j]==k else default
    def __getitem__(self,k):
        v=self.get(k)
        if v is None:raise KeyError(k)
        return v

class PagedFusion:
    """Reduce existing MIX25d deltas by binary carries over sorted runs.
    Counts and context totals have distinct keys; a query need not scan
    all continuations. Input deltas are still bounded legacy JSON blocks.
    """
    def __init__(self,compiler,compiled,pages,legacy=None):
        from chatgpt_mix25e_fusion import Fusion
        self.old=Fusion(compiler,compiled);self.pages=pages
        if pages.store is not compiler.store:raise ValueError("store mismatch")
        self.legacy=legacy is not None
        if self.legacy:
            old=self.old.validate(legacy)
            if old["phase"]!="done" or old["cursor"]!=len(self.old.refs) or old["pending"] or old["levels"] or old["characters"]!=self.old.characters:
                raise ValueError("incomplete legacy fusion")
            self.refs=tuple(sorted(old["final"].items()))
        else:self.refs=self.old.refs
        self.identity=digest(encode({"source":self.old.identity,"codec":2,
            "legacy":legacy["sha256"] if self.legacy else None,
            "page_bytes":pages.page_bytes,"page_entries":pages.page_entries,"max_pages":pages.max_pages}))
    def initial(self):
        return seal({"version":2,"identity":self.identity,"cursor":0,"levels":{},
          "pending":None,"merge":None,"merge_level":None,"phase":"input","characters":0,
          "final":None,"merge_pages":0,"read":0,"written":0})
    def validate(self,cp):
        s=unseal(cp)
        if s.get("version")!=2 or s.get("identity")!=self.identity:raise ValueError("foreign paged state")
        return s
    def delta_run(self,ref,guard):
        if self.legacy:
            shard,h=ref;counts=self.old.store.get(h);m=Counter();n=0
            for g,v in counts.items():
                guard()
                if not 1<=len(g)<=self.old.order or self.old.shard(g)!=shard or type(v) is not int or v<1 or any(c not in self.old.alphabet for c in g):
                    raise ValueError("invalid legacy count")
                m["C:"+g]+=v;m["T:"+g[:-1]]+=v
                if len(g)==1:n+=v
            return self.pages.from_mapping(m,guard),n
        d=self.old.store.get(ref);m=Counter()
        if type(d["characters"]) is not int or d["characters"]<1 or len(d["counts"])!=self.old.order:raise ValueError("invalid delta")
        if sum(d["counts"][0].values())!=d["characters"]:raise ValueError("wrong unigram total")
        for n,counts in enumerate(d["counts"],1):
            for g,v in counts.items():
                guard()
                if len(g)!=n or any(c not in self.old.alphabet for c in g) or type(v) is not int or v<1:
                    raise ValueError("invalid count")
                m["C:"+g]+=v;m["T:"+g[:-1]]+=v
        return self.pages.from_mapping(m,guard),d["characters"]
    def batch(self,cp,guard):
        guard();s=deepcopy(self.validate(cp))
        if s["phase"]=="done":return cp,True
        if s["merge"] is not None:
            m=self.pages.merge_page(s["merge"],guard);s["merge"]=m;s["merge_pages"]+=1
            if m["done"]:
                s["read"]+=m["read"];s["written"]+=m["written"]
                s["pending"]=[s["merge_level"],m["out"]];s["merge"]=None;s["merge_level"]=None
        elif s["pending"] is not None:
            level,run=s["pending"];s["pending"]=None;tag=str(level)
            if tag in s["levels"]:
                s["merge"]=self.pages.merge_initial(s["levels"].pop(tag),run)
                s["merge_level"]=level+1
            else:s["levels"][tag]=run
        elif s["phase"]=="input":
            if s["cursor"]<len(self.refs):
                run,n=self.delta_run(self.refs[s["cursor"]],guard)
                s["cursor"]+=1;s["characters"]+=n;s["pending"]=[0,run]
            else:
                if s["characters"]!=self.old.characters:raise ValueError("wrong total")
                s["phase"]="finalize"
        elif s["phase"]=="finalize":
            levels=sorted(s["levels"],key=int)
            if not levels:raise ValueError("empty fusion")
            if len(levels)==1:s["final"]=s["levels"].pop(levels[0]);s["phase"]="done"
            else:
                a,b=levels[:2];s["merge"]=self.pages.merge_initial(s["levels"].pop(a),s["levels"].pop(b))
                s["merge_level"]=int(b)
        else:raise ValueError("unknown phase")
        return seal(s),s["phase"]=="done"
    def model(self,cp,guard,cache_bytes=32768):
        s=self.validate(cp)
        if s["phase"]!="done" or s["cursor"]!=len(self.refs) or s["characters"]!=self.old.characters or s["pending"] is not None or s["merge"] is not None or s["levels"]:
            raise ValueError("incomplete fusion")
        return PagedLM(self,Reader(self.pages,s["final"],guard,cache_bytes))
    def scheduled_batch(self,scheduler,job,manifest_sha):
        identity=digest(encode({"manifest":manifest_sha,"fusion":self.identity}))
        return scheduler.run_one(job,identity,self.initial(),self.batch)

class PagedLM:
    def __init__(self,fusion,reader):
        self.reader=reader;self.alphabet=fusion.old.alphabet;self.order=fusion.old.order
        self.alpha=fusion.old.alpha;self.characters=fusion.old.characters;self.ids=fusion.old.ids
    def probability(self,window):
        s="".join(window)[-self.order:]
        if not s or any(c not in self.alphabet for c in s):raise ValueError("bad window")
        r=self.reader;p=(r.get("C:"+s[-1],0)+1)/(self.characters+len(self.alphabet))
        for n in range(2,len(s)+1):
            g=s[-n:];p=(r.get("C:"+g,0)+self.alpha*p)/(r.get("T:"+g[:-1],0)+self.alpha)
        return p
    def step(self,window):return math.log(self.probability(window))
````

### `experiments/chatgpt_mix25f_gateway.py`

````python
"""MIX25f integration: paged LM + optionally paged completed factor tables.
No live launcher. The unfinished factor table and DFS frontier remain JSON
in memory, so a large partial table is NOT yet a bounded-memory search.
"""
from pathlib import Path
from chatgpt_mix25d_store import seal,unseal,encode,digest
from chatgpt_mix25e_gateway import prepare as prepare_e
from chatgpt_mix25f_pages import Pages,Reader,PagedFusion
from chatgpt_mix25_factor import language_factors
from chatgpt_mix25c_resume import ResumableExact
E=Path(__file__).resolve().parent

class PagedTables:
    def __init__(self,pages,refs,guard,cache_bytes):
        self.pages=pages;self.refs=list(refs);self.guard=guard
        self.cache_bytes=cache_bytes;self.last=None;self.reader=None
    def __len__(self):return len(self.refs)
    def __getitem__(self,j):
        if self.last!=j:
            self.reader=Reader(self.pages,self.refs[j],self.guard,self.cache_bytes);self.last=j
        return self.reader
    def append(self,table):
        self.guard();self.refs.append(self.pages.from_mapping(table,self.guard))
    def __deepcopy__(self,memo):
        return PagedTables(self.pages,self.refs,self.guard,self.cache_bytes)

class PagedExact:
    def __init__(self,solver,pages,lm,cache_bytes):
        self.solver=solver;self.pages=pages;self.lm=lm;self.cache_bytes=cache_bytes
    def initial(self):
        s=self.solver.initial();assert not s.pop("tables")
        return seal({"codec":2,"state":s,"table_runs":[]})
    def migrate_one_shot(self,old,guard):
        """Trusted same-objective MIX25c raw or MIX25d codec1 state.
        Intended only for small states; callers must verify old manifest.
        The source is not modified; this does not migrate a scheduler job.
        """
        guard()
        if "body" in old:
            data=unseal(old)
            if data["codec"]!=1:raise ValueError("unsupported codec")
            s=dict(data["state"])
            refs=[]
            if s["factor"]!=len(data["table_refs"]):raise ValueError("legacy mismatch")
            for h in data["table_refs"]:
                guard();refs.append(self.pages.from_mapping(self.pages.store.get(h),guard))
        else:
            s=dict(old);tables=s.pop("tables")
            if s["factor"]!=len(tables):raise ValueError("legacy mismatch")
            refs=[self.pages.from_mapping(t,guard) for t in tables]
        if s["version"]!=1:raise ValueError("legacy version")
        return seal({"codec":2,"state":s,"table_runs":refs})
    def batch(self,cp,guard,units=16):
        guard();data=unseal(cp)
        if data.get("codec")!=2:raise ValueError("unsupported codec")
        s=dict(data["state"])
        if s["factor"]!=len(data["table_runs"]):raise ValueError("table index mismatch")
        s["tables"]=PagedTables(self.pages,data["table_runs"],guard,self.cache_bytes)
        self.lm.reader.guard=guard;self.lm.reader.clear()
        try:
            nxt,done=self.solver.batch(s,guard,units);refs=nxt.pop("tables").refs
            return seal({"codec":2,"state":nxt,"table_runs":refs}),done
        finally:
            self.lm.reader.clear()
            self.lm.reader.guard=lambda:(_ for _ in ()).throw(RuntimeError("no batch guard"))
    def result(self,cp):
        return self.solver.result(unseal(cp)["state"])
    def scheduled_batch(self,scheduler,job,manifest_sha,units=16):
        return scheduler.run_one(job,manifest_sha,self.initial(),lambda cp,g:self.batch(cp,g,units))

def prepare(spec,store,*,page_bytes=16384,page_entries=256,max_pages=65536,cache_bytes=32768):
    compiler,manifest,_=prepare_e(spec,store)
    pages=Pages(store,page_bytes=page_bytes,page_entries=page_entries,max_pages=max_pages)
    if type(cache_bytes) is not int or cache_bytes<page_bytes:raise ValueError("invalid cache")
    manifest["pages"]={"page_bytes":page_bytes,"page_entries":page_entries,"max_pages":max_pages,"cache_bytes":cache_bytes}
    manifest["code"].update({f:digest((E/f).read_bytes()) for f in
        ("chatgpt_mix25f_pages.py","chatgpt_mix25f_gateway.py")})
    return compiler,pages,manifest,digest(encode(manifest))

def build(compiler,compiled,fused,manifest,manifest_sha,guard,legacy=None):
    guard()
    if digest(encode(manifest))!=manifest_sha:raise ValueError("manifest changed")
    if compiler.source_id!=manifest["compiler_id"] or compiler.rows!=manifest["spec"]["docs"] or compiler.alphabet!=manifest["spec"]["alphabet"] or compiler.order!=3:
        raise ValueError("compiler mismatch")
    cfg=dict(manifest["pages"]);cache_bytes=cfg.pop("cache_bytes")
    pages=Pages(compiler.store,**cfg)
    fusion=PagedFusion(compiler,compiled,pages,legacy=legacy)
    lm=fusion.model(fused,guard,cache_bytes)
    spec=manifest["spec"];symbols=manifest["symbols"];ix={x:i for i,x in enumerate(symbols)}
    model=language_factors([[ix[x] for x in r["tokens"]] for r in spec["train"]],
                           manifest["domains"],spec["alphabet"],lm.step,mode="substitution",order=3,
                           injective=spec["injective"])
    guard()
    search=PagedExact(ResumableExact(model,**spec["budget"]),pages,lm,cache_bytes)
    return search,digest(encode({"manifest":manifest_sha,"compiled":compiled["sha256"],
          "fused":fused["sha256"],"codec":2}))
````

### `experiments/chatgpt_mix25f_test.py`

````python
"""One tiny deterministic page/merge/search test, with no physical sensor.
Uses two two-letter toy documents and one deliberately small page limit."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,time,resource
from chatgpt_mix25d_store import Blocks,encode,unseal
from chatgpt_mix25f_gateway import prepare,build
from chatgpt_mix25f_pages import PagedFusion,Reader
from chatgpt_mix25e_fusion import Fusion
from chatgpt_mix25c_gateway import prepare as old_prepare
from chatgpt_mix25_lm import HistoricalLM
from thermal.scheduler import Scheduler,Paused,read_json
def reject(fn,errors=(ValueError,FileNotFoundError)):
    try:fn()
    except errors:return
    raise AssertionError("unexpected success")
def finish(worker,cp,units=None):
    for i in range(160):
        cp,done=worker.batch(cp,lambda:None) if units is None else worker.batch(cp,lambda:None,units)
        cp=json.loads(encode(cp))
        if done:return cp,i+1
    raise AssertionError("batch cap")
def main():
    start=time.process_time()
    spec={"train":[{"image":"toy-fit","tokens":["1","2","1"]}],
          "test":[{"image":"toy-heldout","tokens":["1","2","3"]}],
          "docs":[{"image":"toy-language-a","texte_clair":"AB"},
                  {"image":"toy-language-b","texte_clair":"AC"}],
          "alphabet":"ABC","allowed":{"1":"A","2":"BC"},"injective":True,
          "budget":{"top":2,"table_limit":100,"node_limit":100}}
    with TemporaryDirectory() as d:
        root=Path(d);store=Blocks(root)
        compiler,pages,manifest,mid=prepare(spec,store,page_bytes=40,page_entries=3,cache_bytes=80)
        compiled,_=finish(compiler,compiler.initial(),2)
        f=PagedFusion(compiler,compiled,pages)
        reject(lambda:f.model(f.initial(),lambda:None,80))
        # One real scheduler call with fake time and temperature; remaining
        # tiny batches use direct calls to compare exact data.
        clock=[100.]
        def sensor():
            clock[0]+=.001
            return {"temperature":33.,"monotonic":clock[0]}
        sched=Scheduler(root,sensor,clock=lambda:clock[0])
        (root/"PAUSE").touch()
        reject(lambda:f.scheduled_batch(sched,"fusion",mid),(Paused,))
        (root/"PAUSE").unlink()
        assert f.scheduled_batch(sched,"fusion",mid)["status"]=="checkpointed"
        cp=read_json(root/"fusion.checkpoint.json",None)["checkpoint"]
        f=PagedFusion(compiler,compiled,pages)
        done,batches=finish(f,cp)
        lm=f.model(done,lambda:None,80);ref=HistoricalLM(spec["docs"],compiler.scope,alphabet="ABC",order=3)
        words={"A","B","C","AB","AC","BA","ABC","ABA","CCC"}
        for w in sorted(words):assert lm.probability(w)==ref.probability(w)
        state=unseal(done);run=state["final"]
        assert len(run)>1 and all(len(store.path(p[2]).read_bytes())<=40 for p in run)
        assert lm.reader.peak_bytes<=80
        # Old completed fusion conversion: no re-normalization or recount.
        oldf=Fusion(compiler,compiled);legacy,_=finish(oldf,oldf.initial())
        migrate=PagedFusion(compiler,compiled,pages,legacy=legacy)
        converted,_=finish(migrate,migrate.initial())
        assert unseal(converted)["final"]==run
        # Guard interruption after real merge work, not merely before entry.
        a=pages.from_mapping({"a":1,"c":1},lambda:None)
        b=pages.from_mapping({"b":1,"c":2},lambda:None)
        ms=pages.merge_initial(a,b);snapshot=encode(ms);calls=[0]
        def abort():
            calls[0]+=1
            if calls[0]==5:raise Paused("interrupt")
        reject(lambda:pages.merge_page(ms,abort),(Paused,))
        assert encode(ms)==snapshot
        m=pages.merge_page(ms,lambda:None)
        assert m["done"] and Reader(pages,m["out"],lambda:None,80)["c"]==3
        h=run[0][2];p=store.path(h);raw=p.read_bytes()
        p.write_bytes(raw+b" ")
        reject(lambda:pages.read(run[0],lambda:None))
        p.write_bytes(raw)
        reject(lambda:prepare(dict(spec,test=[{"image":"1879/18790114-Valentin.jpg","tokens":["1"]}]),store))
        new,sid=build(compiler,compiled,done,manifest,mid,lambda:None)
        old,_,_=old_prepare(spec)
        # Compare completed-table migration and normal solver.
        legacy_search,_=old.batch(old.initial(),lambda:None,4)
        assert legacy_search["factor"]>0
        imported=new.migrate_one_shot(legacy_search,lambda:None)
        migrated,_=finish(new,imported,4)
        newcp,nb=finish(new,new.initial(),4)
        oldcp,ob=finish(old,old.initial(),4)
        result=new.result(newcp)
        assert result==old.result(oldcp)==new.result(migrated) and result["status"]=="exhaustive"
        return {"status":"OK","language":{"characters":ref.characters,"probability_checks":len(words),
          "pages":len(run),"merge_pages":state["merge_pages"],"merge_entries_read":state["read"],
          "merge_entries_written":state["written"],"fusion_batches":batches+1,
          "largest_page_bytes":max(len(store.path(p[2]).read_bytes()) for p in run),
          "legacy_unpaged_count_total_bytes":len(encode({("C:"+g):v for c in ref.count for g,v in c.items()}|{("T:"+g):v for c in ref.total for g,v in c.items()})),
          "peak_serialized_cache_bytes":lm.reader.peak_bytes,"cache_budget":80,"page_budget":40,
          "legacy_migration_identical":True},
          "exact":{"result":result,"new_batches":nb,"old_batches":ob,"legacy_search_migration":True},
          "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          "limits":"Tiny synthetic model and fake sensor; no real corpus, physical safety or RSS reduction established. Page payload and cache accounting bound serialized bytes only."}
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
````

### `experiments/chatgpt_mix25f_test.json`

````json
{
  "cpu_seconds": 0.318997281,
  "exact": {
    "legacy_search_migration": true,
    "new_batches": 2,
    "old_batches": 2,
    "result": {
      "bound_lookups": 7,
      "frontier": 0,
      "keys": [
        [
          -2.8075967468946166,
          [
            0,
            1
          ]
        ],
        [
          -2.8075967468946166,
          [
            0,
            2
          ]
        ]
      ],
      "leaves": 2,
      "nodes": 3,
      "pruned": 0,
      "reason": null,
      "status": "exhaustive",
      "table_evals": 5
    }
  },
  "language": {
    "cache_budget": 80,
    "characters": 4,
    "fusion_batches": 10,
    "largest_page_bytes": 33,
    "legacy_migration_identical": true,
    "legacy_unpaged_count_total_bytes": 58,
    "merge_entries_read": 10,
    "merge_entries_written": 7,
    "merge_pages": 3,
    "page_budget": 40,
    "pages": 3,
    "peak_serialized_cache_bytes": 74,
    "probability_checks": 9
  },
  "limits": "Tiny synthetic model and fake sensor; no real corpus, physical safety or RSS reduction established. Page payload and cache accounting bound serialized bytes only.",
  "maxrss_kib": 24732,
  "status": "OK"
}
````

### `experiments/chatgpt_mix25f_targets.py`

````python
"""MIX25f: new constraints and a strong lossy-substitution candidate.
No word search, no exhaustive key fitting; manually proposed cribs audited.
"""
from pathlib import Path
import collections,json,math,re,time,resource,hashlib
from chatgpt_mix25_scope import canon
from chatgpt_mix25b_engine import StrictScope
E=Path(__file__).resolve().parent;R=E.parents[1]/"Figaro"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    start=time.process_time()
    scope=StrictScope(json.loads((E/"chatgpt_mix24_vta_specialized.json").read_text()))
    src=E/"chatgpt_mix25d_series38.json";data=json.loads(src.read_text())
    codes=sorted({x for a in data["ads"] for x in re.findall(r"\b\d{4,5}\b",a["transcription"])},key=int)
    assert len(codes)==56
    # Compare variable-width direct coordinate concatenation, including
    # padded fields (leading zeroes allowed but no zero-valued coordinate).
    def splits(s,first,second):
        return [[int(s[:i]),int(s[i:])] for i in range(1,len(s))
                if 1<=int(s[:i])<=first and 1<=int(s[i:])<=second]
    geometry={}
    for name,p,r in (("rank_page_A14",26,549),("page_rank_A14",549,26),
                     ("rank_page_expanded",99,999),("page_rank_expanded",999,99)):
        rows={c:splits(c,p,r) for c in codes}
        geometry[name]={"impossible":[c for c,v in rows.items() if not v],
            "ambiguous":sum(len(v)>1 for v in rows.values()),"8338":rows["8338"]}
    # A14's observed envelope is not a universal bound on books.
    # Per code, allow either orientation: intentionally more permissive.
    neither=[c for c in codes if not (splits(c,26,549) or splits(c,549,26))]
    landais=json.loads((E/"chatgpt_key15_landais_key.json").read_text())
    assert landais["coordinates"]==1345
    # Only new coordinate of interest under the rank/page 8338 constraint;
    # previously tested suffix-3 reverse is not re-run. Check source absence
    # or existing value by looking at the already indexed entries.
    lookup={k:landais["entries"].get(k) for k in ("338.8","338a8","833.8","833a8")}
    # New facsimile candidate. Preserve all printed words, including accents.
    im="1882/18820402.jpg"
    printed="Teonb. ic iabmenab inlinlnt ei ie tenab ebcène ie gnelne ie oab gat ne tnl macame lnaci eo cemaoce négnoct mnb ce tlbie. Anbie."
    cipher=re.findall(r"[^\W\d_]+",printed,re.UNICODE)
    assert len(cipher)==24,(len(cipher),cipher)
    # First 14 contiguous cribs after ic. These are retrospective hypotheses
    # recognized in the same ad; not a blind training split.
    anchors=["TAIMERAI","TOUJOURS","ET","JE","SERAI","FIDELE","JE","PLEURE","JE","NAI","PAS","LE","SOU","MADAME"]
    later=["EN","DEMANDE","REPONDS","MOI","DE","SUITE"]
    assert cipher[2:16]==["iabmenab","inlinlnt","ei","ie","tenab","ebcène","ie","gnelne","ie","oab","gat","ne","tnl","macame"]
    assert cipher[17:23]==["eo","cemaoce","négnoct","mnb","ce","tlbie"]
    key={};counts=collections.defaultdict(collections.Counter)
    def learn(words,clear):
        for c,p in zip(words,clear):
            s=canon(c);assert len(s)==len(p)
            for x,y in zip(p,s):
                assert x not in key or key[x]==y,(x,y,key.get(x))
                key[x]=y
                counts[y][x]+=1
    learn(cipher[2:16],anchors);frozen=dict(key)
    def enc(p,m):return "".join(m.get(x,"?") for x in p)
    def check(words,clear,m):
        out=[]
        for c,p in zip(words,clear):
            s=canon(c);pred=enc(p,m);assert len(s)==len(pred)
            out.append({"cipher":c,"proposed_plain":p,"predicted":pred,
                "matched":sum(x==y for x,y in zip(s,pred)),"covered":len(pred)-pred.count("?"),"n":len(s)})
        return out
    held=check(cipher[17:23],later,frozen)
    assert all(r["matched"]==r["n"] for r in held)
    learn(cipher[17:23],later);assert frozen==key
    core_n=sum(map(len,anchors))+sum(map(len,later))
    inv={y:sorted(x for x,v in key.items() if v==y) for y in sorted(set(key.values()))}
    lower=sum(sum(c.values())-max(c.values()) for c in counts.values())
    ambiguity=math.prod(len(inv[c]) for w in cipher[17:23] for c in canon(w))
    # Names are low-confidence extensions: each needs one unobserved plain
    # letter, and must not be used as evidence for identity or core transfer.
    names=check([cipher[0],cipher[-1]],["HENRI","ALICE"],frozen)
    extended=frozen|{"H":"T","C":"I"}
    assert all(r["matched"]==r["n"] for r in check([cipher[0],cipher[-1]],["HENRI","ALICE"],extended))
    unresolved=[{"cipher":cipher[i],"inverse_classes":[inv.get(c,[]) for c in canon(cipher[i])]} for i in (1,16)]
    # Test small periodic inverse tables by counting incompatible anchors,
    # not by optimizing keys. Unknown groups keep their printed positions.
    aligned={i:p for i,p in zip(range(2,16),anchors)}
    aligned.update({i:p for i,p in zip(range(17,23),later)})
    periodic=[]
    for period in range(1,9):
        row={"period":period}
        for reset in (False,True):
            bins=collections.defaultdict(collections.Counter);offset=0
            for i,w in enumerate(cipher):
                s=canon(w)
                if i in aligned:
                    for j,(c,p) in enumerate(zip(s,aligned[i])):
                        bins[((j if reset else offset+j)%period,c)][p]+=1
                offset+=len(s)
            row["word_reset" if reset else "continuous"]=sum(sum(v.values())-max(v.values()) for v in bins.values())
        periodic.append(row)
    # Fixed ordinary inverse substitution is incompatible with these cribs,
    # even with homophony in its usual sense (one ciphertext -> one clear).
    # Simple perturbations of the forward map as negative controls.
    pert=[]
    for a,b in (("R","T"),("D","N"),("A","I")):
        m=frozen|{a:frozen[b],b:frozen[a]}
        q=check(cipher[17:23],later,m)
        pert.append({"swap":[a,b],"matched":sum(r["matched"] for r in q),"n":sum(r["n"] for r in q)})
    # Three tiny frozen-map transfer probes on neighboring ads; unknowns
    # stay unknown, no arbitrary inverse chosen and no family identity assumed.
    targets=[("1882/18820406.jpg","jqfqu lux"),("1882/18820413.jpg","qlef uxhqh"),
             ("1882/18820418.jpg","21 ke 28 jz 5 lq 12 jnefk zdzl 5 rue"),
             ("1882/18820304-ABM.jpg","3an1821d10x42172u6329")]
    probes=[]
    for p,s in targets:
        assert not scope.blocked({"image":p,"cipher":s})
        letters=re.findall("[A-Za-z]",s.upper())
        probes.append({"image":p,"sha256":sha(R/"01_Cryptogrammes"/p),"transcription":s,
            "known_cipher_letters":sum(c in inv for c in letters),"letter_count":len(letters),
            "unknown_cipher_letters":sorted(set(letters)-set(inv)),
            "limit":"Partial cipher fragments or mixed text; no new decryption, no independent family link; unknown plaintext values may expand alphabet."})
    assert not scope.blocked({"image":im,"cipher":printed})
    candidate={"image":im,"sha256":sha(R/"01_Cryptogrammes"/im),"printed":printed,
        "core_anchors":check(cipher[2:16],anchors,frozen),"frozen_forward":frozen,
        "inverse_classes":inv,"retrospective_tail":held,"core_letters":core_n,
        "total_printed_letters":sum(len(canon(w)) for w in cipher),
        "ordinary_inverse_minimum_conflicts_on_core":lower,
        "periodic_inverse_minimum_conflicts":periodic,
        "tail_inverse_sequences_before_language_constraints":ambiguity,
        "perturbations":pert,"unresolved":unresolved,
        "name_hypotheses_frozen":names,"names_extra_values":{"H":"T","C":"I"},
        "unresolved_crib_controls":check([cipher[1],cipher[16]],["JE","LUNDI"],frozen),
        "status":"strong partial candidate, no independent review, noninjective forward mapping conditional on cribs; not confirmed"}
    print(json.dumps({"series38":{"source_sha256":sha(src),"geometry":geometry,
         "neither_A14_orientation":neither,"landais_targeted_coordinates":lookup,
         "limits":"Observed A14 envelope only, variable split with padding, not general book rejection; 8338 still unconfirmed."},
        "candidate_18820402":candidate,"other_facsimiles":probes,
        "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss},ensure_ascii=False,indent=2,sort_keys=True))
if __name__=="__main__":main()
````

### `experiments/chatgpt_mix25f_targets.json`

````json
{
  "candidate_18820402": {
    "core_anchors": [
      {
        "cipher": "iabmenab",
        "covered": 8,
        "matched": 8,
        "n": 8,
        "predicted": "IABMENAB",
        "proposed_plain": "TAIMERAI"
      },
      {
        "cipher": "inlinlnt",
        "covered": 8,
        "matched": 8,
        "n": 8,
        "predicted": "INLINLNT",
        "proposed_plain": "TOUJOURS"
      },
      {
        "cipher": "ei",
        "covered": 2,
        "matched": 2,
        "n": 2,
        "predicted": "EI",
        "proposed_plain": "ET"
      },
      {
        "cipher": "ie",
        "covered": 2,
        "matched": 2,
        "n": 2,
        "predicted": "IE",
        "proposed_plain": "JE"
      },
      {
        "cipher": "tenab",
        "covered": 5,
        "matched": 5,
        "n": 5,
        "predicted": "TENAB",
        "proposed_plain": "SERAI"
      },
      {
        "cipher": "ebcène",
        "covered": 6,
        "matched": 6,
        "n": 6,
        "predicted": "EBCENE",
        "proposed_plain": "FIDELE"
      },
      {
        "cipher": "ie",
        "covered": 2,
        "matched": 2,
        "n": 2,
        "predicted": "IE",
        "proposed_plain": "JE"
      },
      {
        "cipher": "gnelne",
        "covered": 6,
        "matched": 6,
        "n": 6,
        "predicted": "GNELNE",
        "proposed_plain": "PLEURE"
      },
      {
        "cipher": "ie",
        "covered": 2,
        "matched": 2,
        "n": 2,
        "predicted": "IE",
        "proposed_plain": "JE"
      },
      {
        "cipher": "oab",
        "covered": 3,
        "matched": 3,
        "n": 3,
        "predicted": "OAB",
        "proposed_plain": "NAI"
      },
      {
        "cipher": "gat",
        "covered": 3,
        "matched": 3,
        "n": 3,
        "predicted": "GAT",
        "proposed_plain": "PAS"
      },
      {
        "cipher": "ne",
        "covered": 2,
        "matched": 2,
        "n": 2,
        "predicted": "NE",
        "proposed_plain": "LE"
      },
      {
        "cipher": "tnl",
        "covered": 3,
        "matched": 3,
        "n": 3,
        "predicted": "TNL",
        "proposed_plain": "SOU"
      },
      {
        "cipher": "macame",
        "covered": 6,
        "matched": 6,
        "n": 6,
        "predicted": "MACAME",
        "proposed_plain": "MADAME"
      }
    ],
    "core_letters": 84,
    "frozen_forward": {
      "A": "A",
      "D": "C",
      "E": "E",
      "F": "E",
      "I": "B",
      "J": "I",
      "L": "N",
      "M": "M",
      "N": "O",
      "O": "N",
      "P": "G",
      "R": "N",
      "S": "T",
      "T": "I",
      "U": "L"
    },
    "image": "1882/18820402.jpg",
    "inverse_classes": {
      "A": [
        "A"
      ],
      "B": [
        "I"
      ],
      "C": [
        "D"
      ],
      "E": [
        "E",
        "F"
      ],
      "G": [
        "P"
      ],
      "I": [
        "J",
        "T"
      ],
      "L": [
        "U"
      ],
      "M": [
        "M"
      ],
      "N": [
        "L",
        "O",
        "R"
      ],
      "O": [
        "N"
      ],
      "T": [
        "S"
      ]
    },
    "name_hypotheses_frozen": [
      {
        "cipher": "Teonb",
        "covered": 4,
        "matched": 4,
        "n": 5,
        "predicted": "?EONB",
        "proposed_plain": "HENRI"
      },
      {
        "cipher": "Anbie",
        "covered": 4,
        "matched": 4,
        "n": 5,
        "predicted": "ANB?E",
        "proposed_plain": "ALICE"
      }
    ],
    "names_extra_values": {
      "C": "I",
      "H": "T"
    },
    "ordinary_inverse_minimum_conflicts_on_core": 13,
    "periodic_inverse_minimum_conflicts": [
      {
        "continuous": 13,
        "period": 1,
        "word_reset": 13
      },
      {
        "continuous": 12,
        "period": 2,
        "word_reset": 9
      },
      {
        "continuous": 10,
        "period": 3,
        "word_reset": 9
      },
      {
        "continuous": 8,
        "period": 4,
        "word_reset": 9
      },
      {
        "continuous": 7,
        "period": 5,
        "word_reset": 9
      },
      {
        "continuous": 8,
        "period": 6,
        "word_reset": 8
      },
      {
        "continuous": 7,
        "period": 7,
        "word_reset": 8
      },
      {
        "continuous": 5,
        "period": 8,
        "word_reset": 8
      }
    ],
    "perturbations": [
      {
        "matched": 24,
        "n": 26,
        "swap": [
          "R",
          "T"
        ]
      },
      {
        "matched": 19,
        "n": 26,
        "swap": [
          "D",
          "N"
        ]
      },
      {
        "matched": 23,
        "n": 26,
        "swap": [
          "A",
          "I"
        ]
      }
    ],
    "printed": "Teonb. ic iabmenab inlinlnt ei ie tenab ebcène ie gnelne ie oab gat ne tnl macame lnaci eo cemaoce négnoct mnb ce tlbie. Anbie.",
    "retrospective_tail": [
      {
        "cipher": "eo",
        "covered": 2,
        "matched": 2,
        "n": 2,
        "predicted": "EO",
        "proposed_plain": "EN"
      },
      {
        "cipher": "cemaoce",
        "covered": 7,
        "matched": 7,
        "n": 7,
        "predicted": "CEMAOCE",
        "proposed_plain": "DEMANDE"
      },
      {
        "cipher": "négnoct",
        "covered": 7,
        "matched": 7,
        "n": 7,
        "predicted": "NEGNOCT",
        "proposed_plain": "REPONDS"
      },
      {
        "cipher": "mnb",
        "covered": 3,
        "matched": 3,
        "n": 3,
        "predicted": "MNB",
        "proposed_plain": "MOI"
      },
      {
        "cipher": "ce",
        "covered": 2,
        "matched": 2,
        "n": 2,
        "predicted": "CE",
        "proposed_plain": "DE"
      },
      {
        "cipher": "tlbie",
        "covered": 5,
        "matched": 5,
        "n": 5,
        "predicted": "TLBIE",
        "proposed_plain": "SUITE"
      }
    ],
    "sha256": "19e76556c7fb22a491faa70925d56fd8c9c5178850f588a93131397b19258db2",
    "status": "strong partial candidate, no independent review, noninjective forward mapping conditional on cribs; not confirmed",
    "tail_inverse_sequences_before_language_constraints": 3456,
    "total_printed_letters": 101,
    "unresolved": [
      {
        "cipher": "ic",
        "inverse_classes": [
          [
            "J",
            "T"
          ],
          [
            "D"
          ]
        ]
      },
      {
        "cipher": "lnaci",
        "inverse_classes": [
          [
            "U"
          ],
          [
            "L",
            "O",
            "R"
          ],
          [
            "A"
          ],
          [
            "D"
          ],
          [
            "J",
            "T"
          ]
        ]
      }
    ],
    "unresolved_crib_controls": [
      {
        "cipher": "ic",
        "covered": 2,
        "matched": 1,
        "n": 2,
        "predicted": "IE",
        "proposed_plain": "JE"
      },
      {
        "cipher": "lnaci",
        "covered": 5,
        "matched": 1,
        "n": 5,
        "predicted": "NLOCB",
        "proposed_plain": "LUNDI"
      }
    ]
  },
  "cpu_seconds": 0.017149464000000003,
  "maxrss_kib": 22316,
  "other_facsimiles": [
    {
      "image": "1882/18820406.jpg",
      "known_cipher_letters": 1,
      "letter_count": 8,
      "limit": "Partial cipher fragments or mixed text; no new decryption, no independent family link; unknown plaintext values may expand alphabet.",
      "sha256": "6e8f1d4637f1f45c62856f3de634393eb0ab4c3fce59d4f7aa34fa5838d04964",
      "transcription": "jqfqu lux",
      "unknown_cipher_letters": [
        "F",
        "J",
        "Q",
        "U",
        "X"
      ]
    },
    {
      "image": "1882/18820413.jpg",
      "known_cipher_letters": 2,
      "letter_count": 9,
      "limit": "Partial cipher fragments or mixed text; no new decryption, no independent family link; unknown plaintext values may expand alphabet.",
      "sha256": "de10159f0b9df1263fd7ca9f110620dfe36a155e5f8ecfa21e7e58cad2ca23d8",
      "transcription": "qlef uxhqh",
      "unknown_cipher_letters": [
        "F",
        "H",
        "Q",
        "U",
        "X"
      ]
    },
    {
      "image": "1882/18820418.jpg",
      "known_cipher_letters": 6,
      "letter_count": 18,
      "limit": "Partial cipher fragments or mixed text; no new decryption, no independent family link; unknown plaintext values may expand alphabet.",
      "sha256": "36d6332129e3077a8b27c06b86e2d4f1057cf9e6d53816c5c5bc94c2e47cc1c8",
      "transcription": "21 ke 28 jz 5 lq 12 jnefk zdzl 5 rue",
      "unknown_cipher_letters": [
        "D",
        "F",
        "J",
        "K",
        "Q",
        "R",
        "U",
        "Z"
      ]
    },
    {
      "image": "1882/18820304-ABM.jpg",
      "known_cipher_letters": 2,
      "letter_count": 5,
      "limit": "Partial cipher fragments or mixed text; no new decryption, no independent family link; unknown plaintext values may expand alphabet.",
      "sha256": "fa34f0b988268b4c9be5421fd6634a7c1295db2489e6d861d33293fa457420bd",
      "transcription": "3an1821d10x42172u6329",
      "unknown_cipher_letters": [
        "D",
        "U",
        "X"
      ]
    }
  ],
  "series38": {
    "geometry": {
      "page_rank_A14": {
        "8338": [],
        "ambiguous": 3,
        "impossible": [
          "5240",
          "6428",
          "7168",
          "8338",
          "9060",
          "9488",
          "10135",
          "10353",
          "13045",
          "14447",
          "14591",
          "15357",
          "15379",
          "15581",
          "16674",
          "17240",
          "18486",
          "18633",
          "20048",
          "20137",
          "21055",
          "21638",
          "21695",
          "22587",
          "23159",
          "23267",
          "24146",
          "25565",
          "26352",
          "26582",
          "26589",
          "29038",
          "29327",
          "31047",
          "34069",
          "35370",
          "36427"
        ]
      },
      "page_rank_expanded": {
        "8338": [
          [
            83,
            38
          ],
          [
            833,
            8
          ]
        ],
        "ambiguous": 26,
        "impossible": []
      },
      "rank_page_A14": {
        "8338": [
          [
            8,
            338
          ]
        ],
        "ambiguous": 10,
        "impossible": [
          "3686",
          "11609",
          "14591",
          "15581",
          "16674",
          "18633",
          "21638",
          "21695",
          "22587",
          "25565",
          "26582",
          "26589",
          "29038",
          "29327",
          "31047",
          "34069",
          "35003",
          "35370",
          "36427"
        ]
      },
      "rank_page_expanded": {
        "8338": [
          [
            8,
            338
          ],
          [
            83,
            38
          ]
        ],
        "ambiguous": 24,
        "impossible": []
      }
    },
    "landais_targeted_coordinates": {
      "338.8": null,
      "338a8": null,
      "833.8": null,
      "833a8": null
    },
    "limits": "Observed A14 envelope only, variable split with padding, not general book rejection; 8338 still unconfirmed.",
    "neither_A14_orientation": [
      "14591",
      "15581",
      "16674",
      "18633",
      "21638",
      "21695",
      "22587",
      "25565",
      "26582",
      "26589",
      "29038",
      "29327",
      "31047",
      "34069",
      "35370",
      "36427"
    ],
    "source_sha256": "e702333bf1564c75b471f3a77bab130b937552d3b00642b58a7f2052351854cc"
  }
}
````

### `experiments/chatgpt_mix25f_ambiguous.py`

````python
"""Exact top-k decoding of a fixed many-to-one *forward* map.
No key fitting. Distinct inverse paths retained; only a complete bounded
DP returns rankings. Exact sums of the binary floating log increments
avoid rounding-dependent tie order when paths share a context.
"""
from collections import defaultdict
from fractions import Fraction
import math
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25_scope import canon

def decode(scope,row,lm,forward,*,top=5,proposal_limit=1000,state_limit=1000,unknown="reject",guard=lambda:None):
    if not isinstance(scope,StrictScope) or scope.blocked(row):raise ValueError("excluded target")
    if any(type(n) is not int or n<1 for n in (top,proposal_limit,state_limit)):
        raise ValueError("invalid budgets")
    if unknown not in ("reject","preserve"):raise ValueError("unknown policy")
    if not forward or any(len(k)!=1 or k not in lm.alphabet or not isinstance(v,str) or len(v)!=1 for k,v in forward.items()):
        raise ValueError("invalid forward map")
    inverse=defaultdict(list)
    for k,v in sorted(forward.items()):inverse[v].append(k)
    s=canon(row["cipher"])
    if not s:raise ValueError("empty target")
    missing=[i for i,c in enumerate(s) if c not in inverse]
    if missing and unknown=="reject":
        return {"status":"impossible_under_declared_map","reason":"unmapped_cipher",
                "missing":missing,"keys":[],"covered":len(s)-len(missing),"n":len(s)}
    # Unknown positions are a different score domain, reset context.
    states={"":[(Fraction(0),"")]};attempts=0;peak=1
    def output(status,reason,keys):
        return {"status":status,"reason":reason,"keys":keys,"covered":len(s)-len(missing),
                "n":len(s),"missing":missing,"proposals":attempts,"peak_contexts":peak,
                "admissible_sequences":math.prod(max(1,len(inverse[c])) for c in s)}
    for c in s:
        guard();nxt=defaultdict(list)
        for ctx,paths in sorted(states.items()):
            for p in inverse[c] or ["?"]:
                if p=="?":delta=Fraction(0);nextctx=""
                else:
                    v=lm.step(ctx+p)
                    if not math.isfinite(v):raise ValueError("nonfinite score")
                    delta=Fraction.from_float(float(v));nextctx=(ctx+p)[-(lm.order-1):] if lm.order>1 else ""
                for score,text in paths:
                    guard()
                    if attempts>=proposal_limit:return output("truncated","proposal_limit",[])
                    attempts+=1
                    if nextctx not in nxt and len(nxt)>=state_limit:return output("truncated","state_limit",[])
                    bucket=nxt[nextctx];bucket.append((score+delta,text+p))
                    bucket.sort(key=lambda t:(-t[0],t[1]));del bucket[top:]
        states=nxt;peak=max(peak,len(states))
    best=sorted((z for paths in states.values() for z in paths),key=lambda t:(-t[0],t[1]))[:top]
    return output("exhaustive",None,[{"literal":p,"score":float(v),"exact_score":[v.numerator,v.denominator]} for v,p in best])
````

### `experiments/chatgpt_mix25f_ambiguous_test.py`

````python
"""Tiny exact inverse-path oracle, no corpus processing."""
from pathlib import Path
from itertools import product
from fractions import Fraction
import json,time,resource
from chatgpt_mix25f_ambiguous import decode
from chatgpt_mix25b_engine import StrictScope
from chatgpt_mix25_lm import HistoricalLM
E=Path(__file__).resolve().parent
def main():
    start=time.process_time()
    scope=StrictScope(json.loads((E/"chatgpt_mix24_vta_specialized.json").read_text()))
    lm=HistoricalLM([{"image":"toy-doc","texte_clair":"ABACABAC"}],scope,alphabet="ABC",order=2)
    row={"image":"toy-target","cipher":"XXYXX"}
    key={"A":"X","B":"X","C":"Y"}
    def score(p):
        return sum((Fraction.from_float(float(lm.step(p[max(0,i-1):i+1]))) for i in range(len(p))),Fraction(0))
    oracle=sorted(((score("".join(p)),"".join(p)) for p in product("AB","AB","C","AB","AB")),key=lambda z:(-z[0],z[1]))
    a=decode(scope,row,lm,key,top=4)
    assert a["status"]=="exhaustive" and a["admissible_sequences"]==16
    assert [(Fraction(*r["exact_score"]),r["literal"]) for r in a["keys"]]==oracle[:4]
    b=decode(scope,row,lm,key,top=4,proposal_limit=1)
    assert b["status"]=="truncated" and not b["keys"]
    c=decode(scope,dict(row,cipher="XZ"),lm,key)
    assert c["status"]=="impossible_under_declared_map" and c["covered"]==1
    d=decode(scope,dict(row,cipher="XZ"),lm,key,unknown="preserve")
    assert d["status"]=="exhaustive" and all(r["literal"].endswith("?") for r in d["keys"])
    try:decode(scope,{"image":"1879/18790114-Valentin.jpg","cipher":"XX"},lm,key)
    except ValueError:pass
    else:raise AssertionError("quarantine bypass")
    return {"status":"OK","exact":a,"capped":b,"unmapped":c,"preserved":d,
            "cpu_seconds":time.process_time()-start,"maxrss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "limits":"Synthetic oracle, no new historical plaintext scored. Exact sum of binary float log increments; no live scheduler or long computation."}
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
````

### `experiments/chatgpt_mix25f_ambiguous_test.json`

````json
{
  "capped": {
    "admissible_sequences": 16,
    "covered": 5,
    "keys": [],
    "missing": [],
    "n": 5,
    "peak_contexts": 1,
    "proposals": 1,
    "reason": "proposal_limit",
    "status": "truncated"
  },
  "cpu_seconds": 0.0014110769999999828,
  "exact": {
    "admissible_sequences": 16,
    "covered": 5,
    "keys": [
      {
        "exact_score": [
          -10457908301916259,
          2251799813685248
        ],
        "literal": "BACAB",
        "score": -4.644244234482402
      },
      {
        "exact_score": [
          -42820181107724795,
          9007199254740992
        ],
        "literal": "AACAB",
        "score": -4.7539950984415205
      },
      {
        "exact_score": [
          -21545248435433859,
          4503599627370496
        ],
        "literal": "BACAA",
        "score": -4.78400617685756
      },
      {
        "exact_score": [
          -44079044770927477,
          9007199254740992
        ],
        "literal": "AACAA",
        "score": -4.89375704081668
      }
    ],
    "missing": [],
    "n": 5,
    "peak_contexts": 2,
    "proposals": 34,
    "reason": null,
    "status": "exhaustive"
  },
  "limits": "Synthetic oracle, no new historical plaintext scored. Exact sum of binary float log increments; no live scheduler or long computation.",
  "maxrss_kib": 17204,
  "preserved": {
    "admissible_sequences": 2,
    "covered": 1,
    "keys": [
      {
        "exact_score": [
          -887724068583513,
          1125899906842624
        ],
        "literal": "A?",
        "score": -0.7884573603642702
      },
      {
        "exact_score": [
          -5851450363177869,
          4503599627370496
        ],
        "literal": "B?",
        "score": -1.2992829841302609
      }
    ],
    "missing": [
      1
    ],
    "n": 2,
    "peak_contexts": 2,
    "proposals": 4,
    "reason": null,
    "status": "exhaustive"
  },
  "status": "OK",
  "unmapped": {
    "covered": 1,
    "keys": [],
    "missing": [
      1
    ],
    "n": 2,
    "reason": "unmapped_cipher",
    "status": "impossible_under_declared_map"
  }
}
````
