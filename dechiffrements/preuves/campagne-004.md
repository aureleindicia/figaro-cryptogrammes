# Campagne 004 — structure collective, 27 novembre 2026

## État et provenance

Base GitHub 75b182da3d4667fc80e1358f096ec835a75e2154 (précédent 0e091eb21a39b22eb8db4004d1dc37b18dfbb567). Les quatre blobs locaux et distants contrôlés sont identiques : v-corps.tsv 85d5e843b20116936c6256d29baa01640a738c4c ; p-c-1896.tsv c448cc8b6ebdb9d61a39cac9225c07fdee5a84fa ; mig-bma-numeros.tsv 144400a1a8e54e62be0010277431a2d02e4a16a9 ; lectures.jsonl 6c813f779557fcb0a6b0fe10ea6d60c5d568daaa. Cela ne prouve pas une identité intégrale du corpus. Les scripts et sorties sont dans experiments/ du laboratoire Android. Aucun nouveau clair intégral ni nouvelle clé lexicale confirmée ; 295 confirmations inchangées.

## VP3 : contraintes syllabiques et calendaires

Sur 61 formes distinctes de V, 56/61 voyelles finales correspondent au mode par rangée, contre 45,4594/61 en moyenne et 53/61 au maximum sur 10 000 permutations. Le préfixe prédit les trois formes inédites du test chronologique (40 encarts d'entraînement, 15 de test), FLEGO, FRALA, FRAJA : 8/8 occurrences. Voyelle O seule : 1/3 types ; dernière consonne seule : 0/3. Quatre collisions du squelette consonantique (GALBO/GALBE, DRIJO/DRIJA, LARJO/LARJA, DRILO/DRILA) ont des variantes rares vérifiées sur les fac-similés ; ne pas supprimer automatiquement les voyelles. Les règles CV alternantes de Boucherville 1889 ne couvrent que 1/374 groupes V et 0/58 P-C du sous-ensemble testé ; cela réfute une application directe, pas une adaptation. Scripts chatgpt_v_vowel_constraints.py et chatgpt_v_parallel_constraints.py. Les associations DRIXO–MIJO et DRIZO–MILO, présentes en apprentissage, se retrouvent en test (3/6 non conditionné, 3/3 conditionné aux seules deux formes suivantes, p permutation 0,3385) ; indice faible, sans traduction certaine.

Le calendrier existant à base 17 impose BA…O, BE…A, BI…U, BO…I, alphabet consonantique bcdfgjklmnprstvxz, origine 5 août 1896. En masquant uniquement la quatrième lettre, les deux anomalies du corpus sont BIGN et BIJO, qui prédisent BIGU (rang 38, 12 septembre) et BIJU (rang 39, 13 septembre). Les dates n'interviennent pas dans la prédiction de la forme. Les anomalies sont effectivement imprimées sur https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960912-V.jpg (SHA256 9a70034f31a19b3f405811bd16f57248a2c51f27441344ffc094163ff437b6c5). Corrections proposées, non substituées à la transcription ; si retenues, 48→50 groupes calendaires et 37→38 encarts. Script chatgpt_v_calendar_repairs.py.

Dans P-C, avec origine proposée 27 juin, six occurrences de ABADO/ABAGO/ABALO donnent des dates relatives -1,-1,-3,0,-3,-4 jours, contre -1,0,2,0,1,4 pour six occurrences sans A initial. Les deux témoins postérieurs au 4 juillet prédisent le 4 juillet (7 juillet Jean « Merci deux lettres reçues abalo » et 8 juillet P « Avant abalo »). A pourrait signaler le passé/présent, effectif minuscule ; sens non confirmé. Script chatgpt_pc_date_prefix.py.

## MIG2 : segmentation et grammaire commune

Segments composés uniquement de 1,3,5,9, sans traverser les séparations / du corpus : MIG 180 segments, 136/138 changements aux séparateurs contre 163/886 à l'intérieur ; BMA 42 segments, 51/52 contre 18/216. Total 187/190 contre 181/1102. Permutations 10 000 par série : moyenne 45,0557 et 15,3689 aux séparateurs, zéro résultat aussi élevé. Les trois exceptions ont été vérifiées sur images : MIG 14 décembre 1888 (impression difficile), MIG 2 février 1889 (« 1.1. », probablement valeurs numériques dans une annonce de programme), BMA 22 janvier 1890 (« 555 1111.1111 »). Ne pas fusionner systématiquement les répétitions séparées. Script chatgpt_mig_boundaries.py.

Une grammaire de transitions entraînée sur 103 MIG (alphabet 1359, retrait du 3 initial, exclusion des 3 internes, réduction des répétitions), testée sur 23 BMA distinctes, produit sur 108 transitions un score logarithmique moyen de -0,70016 contre -0,89027 nats pour le modèle sans contexte, avec mêmes symboles admissibles et lissage +1. 21/23 encarts s'améliorent. Script chatgpt_mig_run_grammar.py. Indice de structure commune, pas de sens attribué aux chiffres.

## M1 : B4/M9

14 extraits contrôlés sur 11 images : G4 « du 12 » (B4 25 juillet 1888), « du 2 » (M9 17 mai 1889), « g4 qui me don. esp. » (M9 6 juillet), « g4 merci » (7 juin, 13 juillet). G4 est compatible avec une référence nominale datée, possiblement une correspondance ; G2 « mon g2 », « près de G2 », « av. D et G2 ». G2/G4 peuvent coexister. Les références réciproques B4/M9 sont attestées notamment les 21 juillet 1888, 13 juillet, 24 et 31 octobre 1889. Aucune identité ni expansion lexicale certaine. « seul. » peut être une abréviation de seulement ; ne pas en déduire le genre. Script chatgpt_m1_context_constraints.py.

Revue indépendante Codex : six images contrôlées, cinq témoins MOC positifs. Le 10 octobre 1889, absent de l'OCR, contient « Paris moc 12 N ». Avec N=novembre, D=décembre, les cinq dates cibles sont le 12 novembre (+33 jours), le 2 décembre (+46), puis le 26 novembre (+33,+26,+18). Les 12 et 26 novembre sont des mardis. Le 3 octobre est négatif. MOC et les initiales de mois restent hypothétiques. Voir codex-revue-m1-moc.md et codex_m1_moc_temoins.tsv. Codex M1-EXT : 1 184 OCR hors B4/M9, nouvel OCR de 249 images, aucun nouvel encart confirmé ; contrôle SOL 1891 et deux témoins internes retrouvés (24 novembre 1888 et 9 octobre 1890). Voir codex-m1-extension.md. Les 69 transcriptions manuelles intégrales restent à faire ; tâche M1-TEXT non terminée.

## KEYS3 : LC15 et revue des variantes

LC15 : 6m5 apparaît six fois sur quatre encarts. 5=M demeure nécessaire dans MAIS (5370) et MBMB (5sys). Une substitution locale 5→V dans quatre passages donne REVENU PARIS (7 octobre 1879), REVEN MILB (21 octobre 1879), REV BIEN NT PAR (5 septembre 1880), REV PAR (10 octobre 1880). Deux autres occurrences donnent une lecture incohérente ou détruisent MAIS. Quatre fac-similés contrôlés ; pas de règle globale ni de nouvelle lecture confirmée. Script chatgpt_lc15_rev.py. Revue indépendante demandée à Codex (REVUE-V-LC15), résultat non reçu au moment de ce rapport. REVUE-KEYS-002 valide les deux lectures partielles déjà publiées, VTA -1-→M local et 42bis l=O local (l=X dans d'autres témoins). Le q reste inconnu dans WI⟨q⟩H ; ne pas le transcrire comme Q déchiffré. Aucun essai distinct nouveau sur 47.

## BOOK2/BOOK3 : pagination réelle

Landais 1860 : PDF numérisé, décalage index de page PDF +14. Ancres réelles p336 lundi, p406 penser/pensée, p503 seul, p575 vouloir/vous/vôtre, p282 heure, p474 résoudre, p504 silence, p364 mot contrôlées sur images ; p532 te et p46 avec tirées de l'OCR sans contrôle visuel. Sur 77/90, ajustement linéaire par trois ancres (10→15,69→61,137→114), erreur absolue moyenne de 12,4731 pages sur huit autres ancres. Nº1 : trois ancres (10→15,74→114,186→282), erreur moyenne 12,0550 sur cinq autres. Pas d'alignement affine exact sous ces hypothèses. Script chatgpt_landais_real_pages.py.

Boiste 1835 et 1851 : les vraies p10 ACIE–ACRA et p701 TENU–TERN, après correction de la confusion entre index numérique et page imprimée, ne cadrent pas avec AIME/VIE. Scans : https://archive.org/download/dictionnaireuni00bois/page/n37_medium.jpg et n728_medium.jpg ; https://archive.org/download/dictionnaireuniv00bois/page/n57_medium.jpg et n748_medium.jpg. Codex BOOK3 : 37 pages avec manifestes ; Hocquart 1837 et Larousse 1863 échouent aux pages imprimées du nº1, Noël–Chapsal 1826 échoue pour 5225/444/77/90. Hocquart 1837 a les entrées AIMER/PENSÉE/RÉSOUDRE/SILENCE/VOULOIR aux pages 13/322/384/411/470 contre 10/271/323/343/391 ; décalage non constant. Hocquart 1824 et Beaujean 1875 non contrôlés. Voir codex-book-003.md. Aucun dictionnaire identifié ; résultats conditionnels aux ancres proposées, non réfutation de toute la famille de dictionnaires.

## Suite et reproduction

Les sorties JSON et rapports sont conservés sans écrasement dans Figaro_collab/experiments et reports. Exécuter les scripts dans une copie propre (sorties créées en mode x). Les confirmations historiques restent inchangées : zéro nouvelle solution intégrale. Priorité : transcription manuelle M1, nouvelles éditions réelles, modèle de rangées V avec cribs indépendants, contraintes de sens MIG, revue des deux variantes locales. Les expériences antérieures (Louis 240 000 géométries, Gallian, modèles alphabétiques et clés communes) ne sont pas de nouveaux résultats de cette campagne.

## Annexes reproductibles

Copier chaque script dans `dechiffrements/experiments/` du dépôt ; les chemins du corpus ont été adaptés à cette disposition. Les chemins de ressources bibliographiques externes peuvent nécessiter les scans locaux du laboratoire. Les sorties sont exclusives (mode x).

### chatgpt_v_vowel_constraints.py

```python
"""V. and P-C: learn vowel redundancy from consonant skeletons, by unique type.
No language scores. Held-out occurrences are strictly later than training.
Compare alternating CV structure documented by Boucherville with actual tokens.
"""
import csv,re,collections,json,math,random,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
P=ROOT/"dechiffrements/preuves"
C="bcdfgjklmnprstvxz";V="aeiou"
def load(f):return list(csv.DictReader((P/f).open(),delimiter="\t"))
def token(w):
    # Closed, explicit family definition; omit suspected ordinary language.
    return bool(re.fullmatch(r"(?:dri|lar|fra|gal|fle|ca[gpb]|des|dib)["+C+r"]["+V+r"]s?",w))
def main():
    rows=load("v-corps.tsv")
    occ=[(i,r["image"],w.rstrip("s")) for i,r in enumerate(rows) for w in re.findall("[a-z]+",r["chiffre"].lower()) if token(w)]
    train=collections.Counter(w for i,_,w in occ if i<40)
    test=collections.Counter(w for i,_,w in occ if i>=40 and w not in train)
    keys={
       "row":lambda w:w[:3],
       "column":lambda w:w[3],
       "skeleton_first_two":lambda w:"".join(c for c in w if c in C)[:2],
       "first_vowel":lambda w:next(c for c in w if c in V),
       "skeleton":lambda w:"".join(c for c in w if c in C),
    }
    out={}
    for label,key in keys.items():
        counts=collections.defaultdict(collections.Counter)
        for w in train:counts[key(w)][w[-1]]+=1
        pred={k:c.most_common(1)[0][0] for k,c in counts.items()}
        held=[(w,pred[key(w)],test[w]) for w in test if key(w) in pred]
        n=sum(w[-1]==q for w,q,_ in held)
        print(label,"train types",len(train),"new test types",len(test),"covered",len(held),"correct",n,"details",held)
        out[label]={"pred":pred,"held":held,"correct":n}
    print("train modal vowel",collections.Counter(w[-1] for w in train))
    # All observations, compare to strongest model dropping vowels. Counterexamples
    # need facsimile review before treating variants as distinct code units.
    skeletons=collections.defaultdict(set)
    for _,_,w in occ:skeletons[keys["skeleton"](w)].add(w)
    collisions={k:sorted(v) for k,v in skeletons.items() if len(v)>1}
    print("skeleton collisions",collisions)
    for k,ws in collisions.items():
        print(k,[(ident,w) for _,ident,w in occ if w in ws])
    print("Boucherville alternating CV (long vowel s allowed)")
    for tag,rs in (("V",rows),("PC",load("p-c-1896.tsv"))):
        ww=[w for r in rs for w in re.findall("[a-z]+",r["chiffre"].lower()) if token(w)] if tag=="V" else [w for r in rs for w in re.findall("[a-z]+",r["chiffre"].lower()) if w in set("acaro acamo acapo adivo guro guxo guvo cosio corno caron gwendo retan lemon cobro colmo ibis abalo abago".split())]
        pat=re.compile(r"^(?:[bcdfgl mnp][aeiou]s?)+[aeiou]?$".replace(" ",""))
        print(tag,len(ww),sum(bool(pat.fullmatch(w)) for w in ww))
        out[tag]={"occ":len(ww),"Boucherville_compatible":sum(bool(pat.fullmatch(w)) for w in ww)}
    out["collisions"]=collisions
    with Path(__file__).with_name("chatgpt_v_vowel_constraints.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### chatgpt_v_parallel_constraints.py

```python
"""V: independent parallel-pair predictions and structural row-vowel dependence.
The first 40 encarts are calibration; the last 15 are held out.
Neither test assigns a French plaintext to any unit.
"""
import csv, re, collections, random, json, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
P=ROOT/"dechiffrements/preuves"
C="bcdfgjklmnprstvxz"
def main():
    rows=list(csv.DictReader((P/"v-corps.tsv").open(),delimiter="\t"))
    assert len(rows)==55
    seqs=[re.findall(r"[a-z]+",r["chiffre"].lower()) for r in rows]
    for r in rows:
        assert hashlib.sha256((ROOT/"images/1896"/(r["image"]+".jpg")).read_bytes()).hexdigest()==r["sha256"]
    # Preexisting repeated pairs from v-corps.md; test prospectively on final 15.
    pred={"drixo":"mijo","drizo":"milo"}
    out={}
    for label,lo,hi in [("train",0,40),("test",40,55)]:
        observed=[]
        for r,ws in zip(rows[lo:hi],seqs[lo:hi]):
            for a,b in zip(ws,ws[1:]):
                if a in pred:observed.append((r["image"],a,b))
        eligible=[x for x in observed if x[2] in pred.values()]
        allmatch=sum(pred[a]==b for _,a,b in observed)
        paired=sum(pred[a]==b for _,a,b in eligible)
        print(label,"all",allmatch,len(observed),"conditioned",paired,len(eligible))
        print(observed)
        # Exact null: randomly allocate observed M tokens to D tokens, preserving counts.
        rng=random.Random(1896);a=[x[1] for x in eligible];b=[x[2] for x in eligible];n=0
        for _ in range(10000):
            rng.shuffle(b);n+=sum(pred[x]==y for x,y in zip(a,b))>=paired
        out[label]={"observed":observed,"eligible":len(eligible),"matched":paired,"p":n/10000}
    # Unique forms, not repeated tokens, are the units for row-vowel test.
    pat=re.compile(r"^(?:dri|lar|fra|gal|fle|ca[gpb]|des|dib)["+C+r"][aeiou]s?$")
    forms=sorted({w.rstrip("s") for ws in seqs for w in ws if pat.fullmatch(w)})
    def purity(items):
        counts=collections.defaultdict(collections.Counter)
        for stem,vowel in items:counts[stem][vowel]+=1
        return sum(c.most_common(1)[0][1] for c in counts.values())
    items=[(w[:3],w[-1]) for w in forms];actual=purity(items)
    rng=random.Random(1700);vs=[v for _,v in items];null=[]
    for _ in range(10000):
        rng.shuffle(vs);null.append(purity(zip((s for s,_ in items),vs)))
    print("row purity",actual,len(items),"null mean/max",sum(null)/len(null),max(null))
    out["row_vowel"]={"forms":forms,"purity":actual,"n":len(items),"null_mean":sum(null)/len(null),"null_max":max(null),"p":sum(x>=actual for x in null)/len(null)}
    with Path(__file__).with_name("chatgpt_v_parallel_constraints.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### chatgpt_v_calendar_repairs.py

```python
"""Use the existing base-17 B calendar to propose minimal suffix repairs.
The predicted form uses only the first three printed letters, not the date.
Never silently change source transcriptions; compare predicted dates separately.
"""
import csv,re,datetime,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
    rows=list(csv.DictReader((ROOT/"dechiffrements/preuves/v-corps.tsv").open(),delimiter="\t"))
    C="bcdfgjklmnprstvxz"; suffix={"ba":"o","be":"a","bi":"u","bo":"i"}
    origin=datetime.date(1896,8,5);out=[]
    for r in rows:
        words=re.findall(r"[a-z]+",r["chiffre"].lower())
        pub=datetime.date.fromisoformat(r["image"][:8])
        for i,w in enumerate(words):
            if len(w)!=4 or w[:2] not in suffix or w[2] not in C:continue
            expected=w[:3]+suffix[w[:2]]
            if w==expected:continue
            rank=17*list(suffix).index(w[:2])+C.index(w[2])
            target=origin+datetime.timedelta(days=rank)
            assert hashlib.sha256((ROOT/"images/1896"/(r["image"]+".jpg")).read_bytes()).hexdigest()==r["sha256"]
            out.append(dict(image=r["image"],position=i,printed=w,proposed=expected,rank=rank,target=str(target),delta=(target-pub).days))
    print("repairs",out)
    assert {(x["printed"],x["proposed"],x["delta"]) for x in out} >= {("bign","bigu",0),("bijo","biju",1)}
    with Path(__file__).with_name("chatgpt_v_calendar_repairs.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### chatgpt_pc_date_prefix.py

```python
"""Calendar prefix A in P-C: evaluate against previously established origin.
Dates are hypotheses, not confirmed lexical readings. Separate calibration dates.
"""
import csv,re,datetime,json,hashlib,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
    rows=list(csv.DictReader((ROOT/"dechiffrements/preuves/p-c-1896.tsv").open(),delimiter="\t"))
    orig=datetime.date(1896,6,27); C="bcdfgjklmnprstvxz";out=[]
    for r in rows:
        ident=r["image"]
        pub=datetime.date.fromisoformat(ident[:8])
        for m in re.finditer(r"\b(a?)ba(["+C+r"])o\b",r["chiffre"].lower()):
            target=orig+datetime.timedelta(days=C.index(m[2]))
            assert hashlib.sha256((ROOT/"images/1896"/(ident+".jpg")).read_bytes()).hexdigest()==r["sha256"]
            out.append(dict(image=ident,encart=r["encart"],code=m[0],prefix=bool(m[1]),target=str(target),delta=(target-pub).days))
    for flag in (True,False):
        x=[r for r in out if r["prefix"]==flag]
        print("A-prefixed" if flag else "bare",len(x),"future",sum(r["delta"]>0 for r in x),"deltas",[r["delta"] for r in x])
    held=[r for r in out if r["image"][:8]>"18960704"]
    print("later than calibration",held)
    with Path(__file__).with_name("chatgpt_pc_date_prefix.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### chatgpt_mig_boundaries.py

```python
"""MIG/BMA: test whether printed separators coincide with symbol changes.
Permutation null preserves each numeric segment, number of printed separators.
Only adjacent groups in the same numeric segment (not across French prose).
"""
import csv,re,random,collections,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
    rows=list(csv.DictReader((ROOT/"dechiffrements/preuves/mig-bma-numeros.tsv").open(),delimiter="\t"))
    stats={}
    for family in ("MIG","BMA"):
        segments=[]
        for r in rows:
            if not r["image"].endswith("-"+family):continue
            for block in r["groupes"].split("/"):
                groups=re.findall(r"\d+",block)
                if not groups or not set("".join(groups))<=set("1359"):continue
                s="".join(groups)
                if len(s)<2:continue
                cuts=[];i=0
                for g in groups[:-1]:
                    i+=len(g);cuts.append(i-1)
                changes=[int(a!=b) for a,b in zip(s,s[1:])]
                segments.append((r["image"],groups,changes,cuts))
        observed=sum(sum(ch[i] for i in cuts) for _,_,ch,cuts in segments)
        boundaries=sum(len(cuts) for _,_,ch,cuts in segments)
        within=sum(sum(ch)-sum(ch[i] for i in cuts) for _,_,ch,cuts in segments)
        within_n=sum(len(ch)-len(cuts) for _,_,ch,cuts in segments)
        same=[(im,g,[(g[j],g[j+1]) for j,i in enumerate(cuts) if not ch[i]]) for im,g,ch,cuts in segments if any(not ch[i] for i in cuts)]
        rng=random.Random(1359);null=[]
        for _ in range(10000):
            null.append(sum(sum(ch[i] for i in rng.sample(range(len(ch)),len(cuts))) for _,_,ch,cuts in segments if cuts))
        print(family,"segments",len(segments),"boundary change",observed,boundaries,"within",within,within_n,"null mean",sum(null)/len(null),"p",sum(x>=observed for x in null)/len(null))
        print("same-symbol boundary witnesses",same[:10])
        stats[family]=dict(segments=len(segments),observed=observed,boundaries=boundaries,within=within,within_n=within_n,null_mean=sum(null)/len(null),p=sum(x>=observed for x in null)/len(null),same_symbol_witnesses=same)
    with Path(__file__).with_name("chatgpt_mig_boundaries.json").open("x") as f:json.dump(stats,f,indent=2)
if __name__=="__main__":main()
```

### chatgpt_mig_run_grammar.py

```python
"""Predict reduced numeric run order in BMA using a model trained on MIG.
Comparison with context-independent next-symbol probabilities, excluding
identical adjacent run labels by definition. Does not assign plaintext.
"""
import csv,re,collections,math,json,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
    rows=list(csv.DictReader((ROOT/"dechiffrements/preuves/mig-bma-numeros.tsv").open(),delimiter="\t"))
    seqs=collections.defaultdict(list)
    for r in rows:
        s=re.sub(r"\D","",r["groupes"])
        if not s or set(s)-set("1359") or "3" in s.removeprefix("3"):continue
        s=re.sub(r"(\d)\1+",r"\1",s.removeprefix("3"))
        if s:seqs[r["image"].rsplit("-",1)[1]].append((r["image"],s))
    symbols="159$";start="^"
    counts=collections.defaultdict(collections.Counter);marg=collections.Counter()
    for _,s in seqs["MIG"]:
        for a,b in zip(start+s,s+"$"):
            counts[a][b]+=1;marg[b]+=1
    def score(s,conditional):
        tot=0
        for a,b in zip(start+s,s+"$"):
            allowed=[x for x in symbols if x!=a and not(a==start and x=="$")]
            c=counts[a] if conditional else marg
            tot+=math.log((c[b]+1)/sum(c[x]+1 for x in allowed))
        return tot
    outcomes=[]
    for i,s in seqs["BMA"]:
        a=score(s,False);b=score(s,True)
        outcomes.append(dict(image=i,pattern=s,baseline=a,conditional=b,improvement=b-a))
    n=sum(len(x["pattern"])+1 for x in outcomes)
    a=sum(x["baseline"] for x in outcomes);b=sum(x["conditional"] for x in outcomes)
    print("train",len(seqs["MIG"]),"test",len(outcomes),"predictions",n,"nats baseline",a/n,"conditional",b/n,"positive ads",sum(x["improvement"]>0 for x in outcomes))
    with Path(__file__).with_name("chatgpt_mig_run_grammar.json").open("x") as f:json.dump(dict(train=len(seqs["MIG"]),test=outcomes,n=n,baseline=a/n,conditional=b/n,counts={k:dict(v) for k,v in counts.items()}),f,indent=2)
if __name__=="__main__":main()
```

### chatgpt_m1_context_constraints.py

```python
"""Manually reviewed M1 contexts; preserve grammatical constraints, no literal key."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
WITNESSES=[
 ("1888/18880725-B4.jpg","g4 du 12. c6 le 12","G4 dated reference"),
 ("1889/18890517-M9.jpg","g4 du 2 et g5","G4 dated reference"),
 ("1889/18890706-M9.jpg","g2, g4 qui me don. esp.","G2 and G4 distinct slots; G4 nominal antecedent"),
 ("1889/18890713-M9.jpg","b4, g4 merci, sois sans inq. let. en rég.","G4 correspondence context"),
 ("1889/18890607-M9.jpg","g4 merci g6 cet pens.","G4 correspondence/thanks context"),
 ("1889/18890607-M9.jpg","que D. me g. mon g2","G2 masculine possessive"),
 ("1889/18890911-M9.jpg","touj. près de G2","G2 designation"),
 ("1889/18891108-M9.jpg","av. D. et G2","G2 designation"),
 ("1888/18881006-B4.jpg","en toi seule ai espoir et foi","feminine addressee"),
 ("1889/18890706-M9.jpg","en toi seul. esp.","ambiguous seul/seulement; not a gender proof"),
 ("1888/18880721-B4.jpg","viens m9, g2","M9 inside B4"),
 ("1889/18890713-M9.jpg","M9, b4, g4 merci","B4 inside M9"),
 ("1889/18891024-B4.jpg","B4, m9, tes 2 chér. let.","M9 inside B4"),
 ("1889/18891031-M9.jpg","moc 26 N, b4, m8","B4 inside M9"),
]
def main():
    out=[]
    for image,excerpt,role in WITNESSES:
        p=ROOT/"images"/image
        out.append(dict(image=image,excerpt=excerpt,role=role,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    print("verified excerpts",len(out),"distinct images",len(set(x["image"] for x in out)))
    with Path(__file__).with_name("chatgpt_m1_context_constraints.json").open("x") as f:json.dump(out,f,ensure_ascii=False,indent=2)
if __name__=="__main__":main()
```

### chatgpt_lc15_rev.py

```python
"""Audit local LC15 5→V hypothesis, preserve 5=M and all counterexamples.
No automatic edits or global substitution. Compare recurring 6m5 prefix.
"""
import json,re,hashlib,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"dechiffrements"))
import verifier as v
def main():
    rows=[r for r in map(json.loads,(ROOT/"dechiffrements/preuves/lectures.jsonl").open()) if r["cle"]=="LC15"]
    t=v.mapping("LC15")
    assert t["5"]=="m"
    out=[]
    for r in rows:
        s=re.sub("[^a-z0-9]","",r["chiffre"].lower())
        p="".join(t.get(c,"?") for c in s)
        for m in re.finditer("6m5",s):
            i=m.start()
            x=dict(image=r["image"],sha256=r["sha256"],offset=i,cipher=s[max(0,i-10):i+15],baseline=p[max(0,i-10):i+15],local_variant=p[max(0,i-10):i+2]+"v"+p[i+3:i+15])
            assert hashlib.sha256((ROOT/"images"/r["image"]).read_bytes()).hexdigest()==r["sha256"]
            out.append(x);print(x)
    print("occurrences",len(out),"announcements",len(set(x["image"] for x in out)))
    # Negative controls: MAIS and MBMB use 5=M; do not infer V just from 6m5.
    assert any("remais" in x["baseline"] for x in out)
    assert "".join(t[c] for c in "5370")=="mais"
    assert "".join(t[c] for c in "5sys")=="mbmb"
    with Path(__file__).with_name("chatgpt_lc15_rev.json").open("x") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
```

### chatgpt_landais_real_pages.py

```python
"""Real printed pages in Landais 1860, not synthetic Littré ranks.
Hypothetical cribs and page numbers from the existing scan's OCR; selected
new headwords checked visually. Fit three early anchors, then predict the rest.
"""
import json,statistics
from pathlib import Path
def fit(train):
    a=statistics.mean(p for p,q,w in train);b=statistics.mean(q for p,q,w in train)
    slope=sum((p-a)*(q-b) for p,q,w in train)/sum((p-a)**2 for p,q,w in train)
    return slope,b-slope*a
def main():
    data={
      "77-90":([(10,15,"aimer"),(69,61,"bien-aimé"),(137,114,"cœur")],[(230,193,"écrire"),(405,336,"lundi"),(438,364,"mot"),(496,406,"penser"),(624,503,"seul"),(659,532,"te"),(701,570,"vie"),(708,575,"vous")]),
      "n1":([(10,15,"aimer"),(74,114,"cœur"),(186,282,"heure")],[(33,46,"avec"),(271,406,"pensée"),(323,474,"résoudre"),(343,504,"silence"),(391,575,"vouloir")])
    }
    out={}
    for k,(train,test) in data.items():
        slope,off=fit(train);res=[dict(code=p,page=q,word=w,pred=slope*p+off,error=q-(slope*p+off)) for p,q,w in test]
        mae=statistics.mean(abs(x["error"]) for x in res)
        print(k,"slope",slope,"offset",off,"test MAE",mae,"errors",[(x["word"],round(x["error"],2)) for x in res])
        out[k]=dict(train=train,test=res,slope=slope,offset=off,MAE=mae)
    with Path(__file__).with_name("chatgpt_landais_real_pages.json").open("x") as f:json.dump(out,f,ensure_ascii=False,indent=2)
if __name__=="__main__":main()
```
