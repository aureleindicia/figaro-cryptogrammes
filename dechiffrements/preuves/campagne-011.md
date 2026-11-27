# Campagne 011 — répertoires historiques et unités de codage

## État de départ et niveau de preuve

HEAD main vérifié : 719cc27ee3d1f7db33445191d701e7da3cae0f22 (010). LC15-SEG done Codex, V-EXTERNAL claimed Codex, préservées. Aucun résultat exploitable des huit workers en échec; pas de relance. BOOK11, VP11, M1-11, MIG11 réservées à ChatGPT. Aucun fichier de Codex écrasé. Les 295 confirmations demeurent le niveau de référence. Les ancrages lexicaux numériques restent des conjectures, même lorsqu'ils sont employés en apprentissage.

## BOOK11 — deux volumes accessibles, preuve matérielle

Recherche par Google Play livres (requête titre exact, alternative à Books API qui avait échoué), puis pages Google Books :
- Brachet, Dictionnaire chiffré : nouveau système de correspondance occulte, volume b6NAAAAAcAAJ, https://books.google.fr/books?id=b6NAAAAAcAAJ ; édition désignée 1851 par les notices. La datation n'a pas été vérifiée sur le feuillet de titre. 96 fichiers PNG, 91 numéros distincts. Dernière page imprimée 301, dernière entrée ZZ- 51851 suivie de FIN (page 300 : ZIGZAG 51822). Numérotation séquentielle sans zéros dans les échantillons, par exemple 12157, 12158, 12159, 12161. Le rang est donc calculé en base neuf sur chiffres 1 à 9, sous hypothèse de continuité. Le répertoire comporte mots, flexions, fragments, syllabes. L'ensemble 11111..51851 sans zéro est un surensemble prudent, pas une transcription intégrale du volume : l'entrée de début n'est pas affirmée. Source secondaire sur le système : https://www.dicopathe.com/dictionnaire-chiffre/ (voir aussi notice historique Kerckhoffs, La Cryptographie militaire, 1883). 
- Brunswik, Dictionnaire pour la correspondance télégraphique secrète, volume TzpWAAAAcAAJ, https://books.google.fr/books?id=TzpWAAAAcAAJ ; 47 PNG, pages distinctes. P.3 phonèmes 0000..0099, p.4–5 formes grammaticales (0100–0179 verbes, 0180–0182 formes de genre/nombre), p.10–94 vocabulaire, p.20 renvoi 1331–1334 vers p.109 Nombres, p.95 géographie, p.100 cases réservées. Plusieurs unités et renvois existent historiquement. Sept demandes infructueuses (137,148,185,200,250,275,289) ne prouvent pas l'inexistence des pages ou de l'ouvrage. P.11 AIMER 0459, p.16 AVEC 0943, p.69 PENSÉE 6230, PENSER 6231, p.87 SUPPLIER 8052, p.84 SEUL 7754. Pas de clé Figaro identifiée.

Manifeste consolidé experiments/chatgpt_book11_manifest.tsv : 143 fichiers, 138 pages distinctes, SHA-256 tous vérifiés. Scans conservés dans les sept dossiers book11_*; cinq doublons Brachet conservés, non comptés deux fois comme pages. Le script codex_book3_pages.py (fonction telecharger) est réutilisé sans modification; acquisitions ciblées, non téléchargement complet. Les URL page et image sont conservées; les signatures d'URL peuvent expirer, repartir de la page. Les numéros des pages et les entrées décisives ont été contrôlés visuellement.

### Test Brachet direct, puis mécanisme de superchiffrement

Surensemble 1..9, cinq chiffres, <=51851. Les 316 occurrences corrigées de la famille 1879–86 donnent 228 groupes distincts, 29/32 encarts avec groupes numériques. 61/228 compatibles directement, 63/228 après inversion. Aucun décalage additif décimal constant (mod 100000) pour la famille, pour chaque année et signature dans l'ordre direct ou inversé. Idem décalage fixe indépendant par chiffre sans retenue. L'erratum 64325 → 64835 est pris en compte; la phrase explicative du 19/07 est exclue des données chiffrées. Le premier essai s'arrêtait à 51822; la variante final corrige cette borne après lecture de p.301, sans écraser l'essai initial.

Énumération exacte par bitsets : 120 permutations des cinq chiffres suivies d'un décalage mod 100000, tous les décalages considérés pour chaque permutation. Zéro clé commune pour les 228 groupes, et pour 431 groupes du nº1 concaténés avec deux chiffres pour la seconde coordonnée; zéro pour 5225, 77 et 90 séparément. 444 seul : 2 permutations et 9 couples permutation/décalage compatibles avec le surensemble structurel. Validation lexicale non utilisée dans la sélection : aucune de ces 9 clés ne donne AIMER ou AIM- pour 01026, ni VOUS pour 70830. Rejet conditionnel si ces cribs sont exacts (ils ne sont pas prouvés). Même clé libre par encart : ordre direct/inversé échoue dans 25/29 encarts numériques; permutation arbitraire + décalage échoue dans 1/29 (18860717-90) et 3/49 nº1 (18930112, 18930212, 18930213). Les quatre images originales ont été relues en 011; transcription des chiffres et correction 010 conservées. Rejet strict de cette famille de transformations, conditionnel à la lecture intégrale des groupes comme codes de ce répertoire. Ne réfute pas tout usage de Brachet, ni des clés variables par groupe ou des mécanismes non étudiés.

### Répertoire ordonné, colonnes et formes

010 exigeait 40 positions entre débuts des pages 388 et 391 (8+30+2), contre 26 pour le seuil 2 du Littré filtré, dans le modèle à une entrée par position. Nouvelle alternative : ordre alphabétique vertical de k colonnes, mais numérotation horizontale; position interne pour q et capacité L : row,col=divmod(q-1,k), rank=col*(L//k)+min(col,L%k)+row. La pagination est variable, respectant maxima observés et ordre des rangs entre pages. DP exacte sur débuts/longueurs des pages. Une place peut être une forme ou un fragment dans le répertoire, pas nécessairement un lemme; aucun remplissage arbitraire.

Littré 75 851 entrées et mêmes normalisations documentées en 010, huit seuils, k=2,3,4 et capacités 42,61,80,120,200,300 filtrées par les maxima : nº1 63/120 configurations passent anciennes ancres; aucune ne conserve les 24 affectations de 009. Extension logique : ne pas imposer la monotonie au sein d'une page si les colonnes sont transposées. Réexamen des 108 affectations initiales sur les 63 modèles calibrés : zéro compatible conjointement. 1879–86 : 75/144 passent les anciennes ancres; 64835 peut être sous certains modèles SUR, SUFFIRE, SURPRISE, SURTOUT, SURVEILLE. L'ancienne exclusion de SUFFIRE ne vaut donc pas pour les coordonnées transposées. Pas de prédiction unique.

Alternative formes attestées des 71 romans ELTeC : six seuils de fréquence, k=1..4, capacités 42,61,100,150,300 avec maxima filtrés. Nº1 64/96 calibrés, zéro des 108 affectations compatible conjointement; 1879–86 95/120 calibrés. Les formes sont normalisées, UN/UNE fusionnés comme dans la comparaison précédente : ce n'est pas un inventaire exhaustif des flexions ni un vrai répertoire. Le nombre de configurations ne constitue pas un nombre d'hypothèses statistiquement indépendantes.

Brachet réindexé par rang réel, sans employer ses nombres imprimés comme codes du Figaro : 23 formes/entrées lues, calcul ordinal base neuf. Écarts VOIR 51514 → VOITURE 51524 = 9 (attendu 4), VOTRE 51592 → VOULOIR 51598 = 6 (attendu 2 ; VOTRE sans accent dans Brachet, différence de forme à garder). Nº1 16/20 modèles à pagination variable k=1..4 passent les 5 anciennes ancres, zéro conjointement sur les 4 nouveaux cribs de validation. 1879–86 28/28 modèles calibrés sur 8 anciennes ancres sont compatibles simultanément avec 60911 SAMEDI, 64814 SUPPLIER et 69536 VENIR. C'est une faisabilité, pas un déchiffrement : pagination trop flexible pour discriminer. Pour k=1, si SUPPLIER est correct, 64821 impose SUPPOSER (47977) et 64835 SURANNÉE (47993), écarts +7/+21 lus p.276–277. Ces deux prédictions restent conditionnelles, la seconde n'est pas une ancienne alternative et ne résout pas la phrase de l'erratum. Ni la plausibilité ni l'incompatibilité d'une conjecture ne valent preuve cryptographique.

Brunswik : 120 sélections/permutations de quatre des cinq chiffres du code concaténé, + offset mod10000, appris sur deux anciennes ancres (AIMER et AVEC pour nº1, AIMER et PENSER pour 1879–86). Zéro calibré pour chaque famille, donc aucune validation sur PENSÉE ou SUPPLIER. Rejet conditionnel de ce modèle de réduction, non du répertoire sous toute transformation. Les systèmes de renvois et formes grammaticales sont réellement attestés dans l'ouvrage, mais aucun emploi Figaro démontré.

## VP11 — V.1896, unités variables indépendantes du 4 octobre

55 encarts historiques et témoin 16/10-A, moins le 4 octobre expressément exclu. Empreintes contrôlées; formes douteuses A16 masquées. Comparaison exacte de fenêtres de 1 à 4 groupes entre 3 à 5 ancres communes, autorisant longueur différente et présence d'un mot clair. Cinq parallèles nominaux, mais quatre emboîtés dans les mêmes deux annonces : 08/08b et 08/10. Plus court :
- MILO [LARZO ERBO] MITO FRATA / MILO [AV] MITO FRATA.
- 11/09 DRIXO MIJO [ET FRASA GALDA DESVO] ERDO / 14/10 DRIXO MIJO [DRIZO MILO] ERDO.
Les quatre scans ont été relus. Pas d'équivalence certaine : deux passages peuvent différer en sens. LARZO ERBO = AV ne doit pas être promu. Aucun ancrage indépendant décisif pour FRATA/DRIZO/FLEBO. FRAPA DE reste visible 14/10. Apprentissage 40 annonces, test 15 : zéro règle déterministe multi-groupe d'au moins deux témoins répétés avec continuation identique. ATT/MIVO est maintenant vérifié dans les deux sens dans ce corpus : 5/5 ATT suivis de MIVO dans les 1–3 tokens, et 5/5 MIVO précédés de ATT dans les 1–3 tokens. Même cinq encarts déjà connus, pas cinq nouveaux témoins; aucune valeur sémantique. Calendrier A/B et réparations BIGU/BIJU conservés, aucun nouvel ancrage sûr. V-EXTERNAL reste à Codex.

## M1-11 — cadres et ordre terminal

69 transcriptions intégrales de Codex, empreintes des scans vérifiées. Séparation chronologique par moitié de chaque signature, règle apprise sur seuls encarts contenant N6 et N8 (dernière occurrence de chacun); dénominateurs explicites. B4 26+26 encarts : apprentissage N8<N6 10/12, prédiction 5/5 test (21 sans les deux). M9 8+9 : apprentissage N6<N8 5/5, test 2/3 (6 sans les deux); contre-exemple 31/10/1889. Total 7/8 test conditionnel à cooccurrence, pas une règle universelle ni une preuve de locuteurs différents. Prolonge statistique descriptive M1-ENDING, avec contrôle chronologique au sein des signatures.
Cadre clair n. som(m). : quatre occurrences dans le corpus complet, toutes D8 (17/05,24/05,07/06,21/06/1889 M9). Première paire puis dernière paire, 2/2 → 2/2 rétrospectif; les scans 17/05 et 21/06 relus. Forte contrainte grammaticale, expansion exacte inconnue; n. peut être nous, som(m). sommes. Inventaire exhaustif des contextes M2 G6 D8 D6 G2 G4 G5 conservé, aucune nouvelle valeur. DÉJÀ M2 5/5 acquis, MOC et O4 non modifiés. 

## MIG11 — unités répétées et séparateurs

147 transcriptions numériques, SHA-256 images vérifiés. Blocs contigus de chiffres 1,5,9 uniquement; blocs contenant autres chiffres exclus de ce test, non supprimés. Unités élémentaires apprises dans MIG à partir des seuls blocs homogènes autonomes de longueur 1..5 : 1={1,2,3,4,5}, 5={1,2,3,4}, 9={1,2,3,4,5}. Les 18 runs MIG et 5 BMA de longueur >5 sont tous composables en plusieurs unités, mais aucun ne l'est de manière unique. Ne fournit donc aucune segmentation prédictive. Hypothèse de frontières obligatoirement visibles tous les k chiffres (k=2,3,4,5) : violations MIG 203/99/43/18 et BMA 55/30/11/5; exclut cette convention fixe, pas des frontières invisibles.
Test de conservation des séparateurs à suite totale identique (trois motifs de MIG-SEM, en ôtant uniquement le préfixe 3 observé, non les 3 internes) :
- 111155511 : coupures après 4,7 dans MIG 13/07/1887 et BMA 04/12/1889.
- 1115511 : coupures après 3 dans MIG 28/06/1887 ; après 5, ou 3 et 5, dans BMA 11/12 et 18/12/1889.
- 111155551111 : coupures après 6 (MIG 04/06/1888), 4 et 8 (MIG 09/06/1888), 5 (BMA 29/01/1890). Scans 04/06 et 29/01 relus : dans le premier, 111155 puis 551111, dans le second 311115 puis 5551111. Les mots clairs diffèrent aussi. Ainsi les séparateurs ne découlent pas uniquement de la suite totale : ils peuvent distinguer des unités ou des contextes. Ne prouve pas qu'ils sont inutiles. Le 6, les trois exceptions de frontières et le chiffre 3 restent sans attribution nouvelle. Ni symétrie obligatoire ni ordre universel 4 avant 5 restauré.

## Bilan et limites

Deux volumes réellement accessibles, 138 pages distinctes avec empreintes, 23 entrées Brachet lues et numérotées. Aucun nouveau code Figaro littéralement démontré, aucune clé complète, aucune nouvelle clé partielle démontrée, zéro occurrence/fragments nouvellement déchiffrés et zéro annonce partiellement/intégralement débloquée. Les sept candidats 007 et trois candidats 009 demeurent conditionnels. 42bis/VTA/LC15/47 non réexaminés faute de nouveau témoin discriminant. Pas de transcription intégrale Brachet/Brunswik; aucune conclusion sur les mécanismes non testés, notamment ligne à plusieurs entrées non alphabétiques, index de renvois, clés par groupe. Priorités : examiner répertoires à codes en rangs de lignes, familles de clés permettant de prédire une pagination réelle sans liberté par page, rechercher des témoins V indépendants via V-EXTERNAL. Ne pas réitérer les transformations Brachet ci-dessus sans contrainte nouvelle. Scripts et JSON dans experiments, manifestes des scans, aucun catalogue modifié.


Vérifications finales 011 : verifier.py et catalogue.py reproduisent octet pour octet lectures.jsonl et CATALOGUE.md ; 295 lectures confirmées.

## Empreintes des résultats et dépendances

```text
43d0d260f282c1fcc365cb0d86bf03fc035448a0cdf180811b7aad45a2478b9c  experiments/chatgpt_book11_brachet_bitset.json
e6d4beb469334abc1240d11ea2d4dcffc81be2ffdf44b7b03024e938b25ef74b  experiments/chatgpt_book11_brachet_key.json
8333feeb1dda12ec5c52d6bf6ab1adeabeafea8f3cd452a4822fa2c8997fd526  experiments/chatgpt_book11_brachet_key_final.json
35926073eedb2dfe67ba1092b7508f20872dc6acfc50e1630dc28ef438fde69d  experiments/chatgpt_book11_columns.json
847be39eefb44350b3bbd88a02cb91ca8817eff771a8f8e8df011b850658e6aa  experiments/chatgpt_book11_historical.json
2d3d99340045f99179ecea5913a5573574f23327b44fd2046071b4035fec5ace  experiments/chatgpt_book11_surfaces.json
220ccdadea43d52eaa086f8de5eebbab0aed82998b2a540182a65da513fe5514  experiments/chatgpt_m1_mig11_units.json
74f10c3c938114499ff8e71ce161556bcb61b492fa6a1ad219537f5b9fedf7b9  experiments/chatgpt_vp11_spans.json
83809ddc64e7fba237219912e5bca3c02ffc2afb1c2ffd97ddab787a81127bd3  experiments/chatgpt_book11_brachet_bitset.py
ceacec65083d915e4a05e023d7b0df9c3ea7cbaed8cd473704ed8da62b276e9a  experiments/chatgpt_book11_brachet_key.py
5c8b14a2769fd6b7110102347fda9cb5c061697a510e35f41a6536c8037fb27f  experiments/chatgpt_book11_brachet_key_final.py
f513b41bacc08ffaebb08fd6ba8072b507b54bb42b9856ffa9b88c073b118b97  experiments/chatgpt_book11_brachet_pages.py
743191a92ecefc738678f4ac87f9838ef1dbdb8738bee83904a1a414f4a19b60  experiments/chatgpt_book11_columns.py
2e837eb18a030598a3e6fecfb954c7a7a7dc8a46ccfbc27788be397a0164d52b  experiments/chatgpt_book11_historical.py
fb4921460910a4bf5a492805a5ea0f8cb700fb3e81c4a1f9fec24cff9c203f64  experiments/chatgpt_book11_surfaces.py
9174590f03b3ded3a7c515a5249b86eeb63906ebc1d621d7a9a33b275a1fc795  experiments/chatgpt_m1_mig11_units.py
a6b7cda27d43a3914662941983413345f00a5cf222f0bc7107a640a730a8515f  experiments/chatgpt_vp11_spans.py
8ec24e4ff73a2c8b64615280fd0d05c798e5e706d5b2191b6cb1fe4e96dbfeb6  experiments/chatgpt_book11_manifest.tsv
1d049dd3f3f353c75d6858f35c45fbafe9cdee0acef81b622f952a1afcc157cf  experiments/chatgpt_book10_capacity_final.py
6003401968ffe6a51537ba919fbfcff3be234e93c253090ee479a9961d392864  experiments/chatgpt_book9_spacing.json
288c1006a65cbe03fe0363e8d7c3673927a26a6d19fbe4afb0c28b3e3d3b2e05  experiments/codex_m1_transcriptions.tsv
99e124ede25782a826b30ba32f98adebf2dc98dc8d1ef0d575327a177b5ecb10  experiments/codex_book3_pages.py
```

## Annexe : experiments/chatgpt_book11_brachet_bitset.py

```python
"""Exact bitset enumeration of Brachet additive keys, after arbitrary permutation.
No guessed words. Conservative superset of regular printed range, 11111..51851,
all five digits 1..9. No OCR. Corrected corpus 010. Test per signature, per ad.
"""
from pathlib import Path
import itertools,json,csv,re,hashlib,collections
ROOT=Path(__file__).resolve().parents[2]/"Figaro";P=ROOT/"07_Decouvertes/preuves"
orig=Path(__file__).with_name("chatgpt_book11_brachet_key_final.json")
data=json.loads(orig.read_text())["codes"]
assert sum(map(len,data.values()))==316
for r in csv.DictReader((P/"livre-1892-1893.tsv").open(),delimiter="\t"):
    im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
    data[im]=[int(a)*100+int(b) for a,b in re.findall(r"(?<!\d)(\d+),(\d+)(?!\d)",r["chiffre"])]
valid=0;N=100000;mask=(1<<N)-1
for d in itertools.product("123456789",repeat=5):
    n=int("".join(d))
    if n<=51851:valid|=1<<n
def rot(n):return (valid>>n)|((valid<<(N-n))&mask)
perms=list(itertools.permutations(range(5)))
def check(cs):
    if not cs:return None
    s=sorted({f"{c:05d}" for c in cs})
    survivors=[]
    for perm in perms:
        cand=mask
        for c in s:
            cand&=rot(int("".join(c[j] for j in perm)))
            if not cand:break
        if cand:survivors.append(dict(perm=perm,n=cand.bit_count(),first=(cand&-cand).bit_length()-1))
    return dict(n=len(s),permutations=len(survivors),keys=sum(x["n"] for x in survivors),examples=survivors[:4])
families={"no1":[i for i in data if "-" not in i],"1879-1886":[i for i in data if "-" in i]}
for sig in ("5225","444","77","90"):families[sig]=[i for i in data if i.endswith("-"+sig)]
out={fam:check([c for im in ims for c in data[im]]) for fam,ims in families.items()}
individual={im:check(cs) for im,cs in data.items() if cs}
print("global",out,flush=True)
for fam in ("no1","1879-1886"):
    rows=[(im,individual[im]) for im in families[fam] if im in individual]
    excluded=[im for im,r in rows if not r["keys"]]
    print(fam,len(rows),"excluded even per-message arbitrary permutation+offset",len(excluded),excluded,flush=True)
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(source_sha256=hashlib.sha256(orig.read_bytes()).hexdigest(),global_results=out,individual=individual,mask_size=valid.bit_count()),f,indent=2)


```

## Annexe : experiments/chatgpt_book11_brachet_key.py

```python
"""Brachet: alphabet and numerical range of the original printed code.
Use all literal cipher codes, not inferred plaintext, and test decimal additive
key as described by author (including modular wrapping). Test digitwise shifts
separately. No assumption that the first coordinate in No.1 is a decimal code.
"""
import csv,re,hashlib,collections,json,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro";P=ROOT/"07_Decouvertes/preuves"
# p1 left margin clipped: first code inferred by sequential predecessor of
# 12134 right-column start. Conservative bounds include all possible 1xxxx.
# p300 ends ZIGZAG 51822; p301 examined separately. No zero anywhere in
# regular printed sequence; treat exception digits on auxiliary page separately.
valid={int("".join(s)) for s in itertools.product("123456789",repeat=5) if 10000<=int("".join(s))<=51822}
out={}
for f in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    for r in csv.DictReader((P/f).open(),delimiter="\t"):
        im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
        s=r["chiffre"]
        if im=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
        if im=="18860717-90":s=s.replace("64325","64835")
        out[im]=[int(m) for m in re.findall(r"\b\d{4,5}\b",s)]
def variants(c,rev):
    return int(f"{c:05d}"[::-1]) if rev else c
# Surviving offsets are computed from the first observed code then intersected
# exactly with all others. No statistical score. For each family and whole group.
res={}
for name,ims in [("1879",[i for i in out if i.startswith("1879")]),("1886",[i for i in out if i.startswith("1886")]),("all",list(out))]+[(sig,[i for i in out if i.endswith("-"+sig)]) for sig in ("5225","444","77","90")]:
    codes=sorted({c for im in ims for c in out[im]})
    if not codes:continue
    for rev in (False,True):
        cs=sorted({variants(c,rev) for c in codes})
        shifts={(v-cs[0])%100000 for v in valid}
        eliminated=[]
        for c in cs[1:]:
            shifts={k for k in shifts if (c+k)%100000 in valid}
            eliminated.append((c,len(shifts)))
            if not shifts:break
        # Digitwise addition without carry. Any observed digit-position with all
        # 10 symbols is impossible even before checking alphabetic bound.
        columns=[sorted({f"{c:05d}"[j] for c in cs}) for j in range(5)]
        ds=[sorted(k for k in range(10) if all((int(v)+k)%10!=0 for v in col)) for col in columns]
        res[name+("/reverse" if rev else "/direct")]=dict(codes=len(cs),raw_valid=sum(c in valid for c in cs),shift_count=len(shifts),shifts=sorted(shifts),elimination=eliminated,digits=columns,digitwise_shifts=ds)
        print(name,rev,"codes",len(cs),"raw_valid",sum(c in valid for c in cs),"additive",len(shifts),"digitwise choices",[len(x) for x in ds],flush=True)
# Test arbitrary digit permutations with or without a constant decimal shift,
# preserving exactly the same range and alphabet. More general than reversal.
perms=[]
allcodes=sorted({c for v in out.values() for c in v})
for perm in itertools.permutations(range(5)):
    cs=sorted({int("".join(f"{c:05d}"[j] for j in perm)) for c in allcodes})
    shifts={(v-cs[0])%100000 for v in valid}
    for c in cs[1:]:
        shifts={k for k in shifts if (c+k)%100000 in valid}
        if not shifts:break
    if shifts:perms.append((perm,sorted(shifts)))
print("all permutations + additive",len(perms),flush=True)
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(source="https://books.google.fr/books?id=b6NAAAAAcAAJ",range=[10000,51822],codes=out,results=res,permutation_survivors=perms),f,indent=2)


```

## Annexe : experiments/chatgpt_book11_brachet_key_final.py

```python
"""Brachet: alphabet and numerical range of the original printed code.
Use all literal cipher codes, not inferred plaintext, and test decimal additive
key as described by author (including modular wrapping). Test digitwise shifts
separately. No assumption that the first coordinate in No.1 is a decimal code.
"""
import csv,re,hashlib,collections,json,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro";P=ROOT/"07_Decouvertes/preuves"
# p1 left margin clipped: first code inferred by sequential predecessor of
# 12134 right-column start. Conservative bounds include all possible 1xxxx.
# p301 ends ZZ 51851, FIN; p300 ends ZIGZAG 51822. No zero anywhere in
# regular printed sequence; treat exception digits on auxiliary page separately.
valid={int("".join(s)) for s in itertools.product("123456789",repeat=5) if 10000<=int("".join(s))<=51851}
out={}
for f in ("5225-444-transcriptions.tsv","77-90-transcriptions.tsv"):
    for r in csv.DictReader((P/f).open(),delimiter="\t"):
        im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
        s=r["chiffre"]
        if im=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
        if im=="18860717-90":s=s.replace("64325","64835")
        out[im]=[int(m) for m in re.findall(r"\b\d{4,5}\b",s)]
def variants(c,rev):
    return int(f"{c:05d}"[::-1]) if rev else c
# Surviving offsets are computed from the first observed code then intersected
# exactly with all others. No statistical score. For each family and whole group.
res={}
for name,ims in [("1879",[i for i in out if i.startswith("1879")]),("1886",[i for i in out if i.startswith("1886")]),("all",list(out))]+[(sig,[i for i in out if i.endswith("-"+sig)]) for sig in ("5225","444","77","90")]:
    codes=sorted({c for im in ims for c in out[im]})
    if not codes:continue
    for rev in (False,True):
        cs=sorted({variants(c,rev) for c in codes})
        shifts={(v-cs[0])%100000 for v in valid}
        eliminated=[]
        for c in cs[1:]:
            shifts={k for k in shifts if (c+k)%100000 in valid}
            eliminated.append((c,len(shifts)))
            if not shifts:break
        # Digitwise addition without carry. Any observed digit-position with all
        # 10 symbols is impossible even before checking alphabetic bound.
        columns=[sorted({f"{c:05d}"[j] for c in cs}) for j in range(5)]
        ds=[sorted(k for k in range(10) if all((int(v)+k)%10!=0 for v in col)) for col in columns]
        res[name+("/reverse" if rev else "/direct")]=dict(codes=len(cs),raw_valid=sum(c in valid for c in cs),shift_count=len(shifts),shifts=sorted(shifts),elimination=eliminated,digits=columns,digitwise_shifts=ds)
        print(name,rev,"codes",len(cs),"raw_valid",sum(c in valid for c in cs),"additive",len(shifts),"digitwise choices",[len(x) for x in ds],flush=True)
# Test arbitrary digit permutations with or without a constant decimal shift,
# preserving exactly the same range and alphabet. More general than reversal.
perms=[]
allcodes=sorted({c for v in out.values() for c in v})
for perm in itertools.permutations(range(5)):
    cs=sorted({int("".join(f"{c:05d}"[j] for j in perm)) for c in allcodes})
    shifts={(v-cs[0])%100000 for v in valid}
    for c in cs[1:]:
        shifts={k for k in shifts if (c+k)%100000 in valid}
        if not shifts:break
    if shifts:perms.append((perm,sorted(shifts)))
print("all permutations + additive",len(perms),flush=True)
# Variable message-level decimal key: preserve a single shift within each ad.
per_ad=[]
for im,cs0 in out.items():
    if not cs0:continue
    r=dict(image=im,n=len(cs0));
    for rev in (False,True):
        cs=sorted({variants(c,rev) for c in cs0});shifts={(v-cs[0])%100000 for v in valid}
        for c in cs[1:]:
            shifts={k for k in shifts if (c+k)%100000 in valid}
            if not shifts:break
        r["reverse" if rev else "direct"]=len(shifts)
    per_ad.append(r)
print("per ad",len(per_ad),"direct possible",sum(x["direct"]>0 for x in per_ad),"reverse possible",sum(x["reverse"]>0 for x in per_ad),"neither",[x for x in per_ad if not x["direct"] and not x["reverse"]],flush=True)
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(source="https://books.google.fr/books?id=b6NAAAAAcAAJ",range=[10000,51851],codes=out,results=res,permutation_survivors=perms,per_ad=per_ad),f,indent=2)


```

## Annexe : experiments/chatgpt_book11_brachet_pages.py

```python
"""Download actual Brachet pages from discovered Google Books volume.
The initial ten pages are retained separately in book11_brachet.
"""
from pathlib import Path
import csv,sys
from concurrent.futures import ThreadPoolExecutor
from codex_book3_pages import telecharger
p=Path(__file__).with_name("book11_brachet_anchors");p.mkdir(exist_ok=False)
# targeted binary-search intervals for AIMER, COEUR, LUNDI, VIE/VOIR/VOULOIR
pages=[5,8,9,11,37,50,60,65,70,75,80,170,175,180,185,190,195,196,200,285,290,295,296,297,298,299,301]
def f(i):
    try:return telecharger(("Brachet1851","b6NAAAAAcAAJ",i,p))
    except Exception as e:return (i,repr(e))
with (p/"manifest.tsv").open("x") as o,ThreadPoolExecutor(max_workers=3) as ex:
    w=csv.writer(o,delimiter="\t")
    for r in ex.map(f,pages):w.writerow(r);o.flush();print(r[1] if len(r)==6 else r,flush=True)


```

## Annexe : experiments/chatgpt_book11_columns.py

```python
"""BOOK11: test row-major coordinate numbering of alphabetically column-major
pages; ragged final row and variable page lengths. Also test weighted slots
from actual historical surface forms, not arbitrary independently padded pages.
Uses the input-loading prefix of the immutable BOOK10 script, NOT its search.
"""
from pathlib import Path
import ast,hashlib
source=Path(__file__).with_name("chatgpt_book10_capacity_final.py")
raw=source.read_text()
exec(compile(raw.split("\ndef test(")[0],str(source),"exec"))
import math
def rankpos(q,L,k):
    # Horizontal line numbering q; alphabetic reading down columns.
    row,col=divmod(q-1,k)
    return col*(L//k)+min(col,L%k)+row
def solve(lex,mn,anchors,cap,k):
    anchors={c:("un" if w=="une" else w) for c,w in anchors.items()}
    if any(w not in lex for w in anchors.values()) or max(mn.values())>cap:return False
    groups=collections.defaultdict(list)
    for (p,q),w in anchors.items():groups[p].append((q,lex[w]))
    pp=sorted(groups);first=pp[0];last=pp[-1]
    # Rank 0 is first entry. Unanchored pages have any admissible integer length.
    states=[]
    for p in pp:
        candidates=[]
        for L in range(mn[p],cap+1):
            starts={r-rankpos(q,L,k) for q,r in groups[p]}
            if len(starts)==1:
                st=starts.pop()
                if st>=0 and st+L<=len(lex):candidates.append((st,L))
        if not states:
            if p!=first:return False
            lo=sum(mn[j] for j in range(min(mn),p))
            states=[(s,L) for s,L in candidates if s>=lo]
        else:
            lo=sum(mn[j] for j in range(prev+1,p));hi=cap*(p-prev-1)
            states=[(s,L) for s,L in candidates if any(lo<=s-u-v<=hi for u,v in states)]
        if not states:return False
        prev=p
    return any(s+L+sum(mn[j] for j in range(last+1,max(mn)+1))<=len(lex) for s,L in states)
combos=json.loads((LAB/"experiments/chatgpt_book9_spacing.json").read_text())["feasible_assignments"]
out={}
for fam,(rows,codes,mn,train,held) in data.items():
    rs=[]
    for t in (0,1,2,3,5,10,20,50):
        lex={w:i for i,w in enumerate(sorted(w for w in lemmas if freq[w]>=t))}
        for k in (2,3,4):
            for cap in (42,61,80,120,200,300):
                if cap<max(mn.values()):continue
                ok=solve(lex,mn,train,cap,k)
                r=dict(threshold=t,columns=k,capacity=cap,training=ok)
                if ok:
                    r["holdout"]={str(c):[w for w in ws if solve(lex,mn,{**train,c:w},cap,k)] for c,ws in held.items()}
                    if fam=="no1":
                        r["joint"]=[d for d in combos if solve(lex,mn,{**train,(391,23):"votre",**{ast.literal_eval(c):w for c,w in d.items()}},cap,k)]
                    else:
                        # fix 64814 and derive possible exact words for corrected group by same page
                        # only among lengths which also pass all independent training anchors.
                        if "supplier" in lex:
                            rev=sorted(lex,key=lex.get)
                            preds=set()
                            for L in range(max(mn[648],35),cap+1):
                                i=lex["supplier"]+rankpos(35,L,k)-rankpos(14,L,k)
                                if 0<=i<len(rev):
                                    w=rev[i]
                                    if solve(lex,mn,{**train,(648,14):"supplier",(648,35):w},cap,k):preds.add(w)
                            r["correction_predictions"]=sorted(preds)
                rs.append(r)
    print(fam,len(rs),"train feasible",sum(r["training"] for r in rs),"joint",sum(bool(r.get("joint")) for r in rs),flush=True)
    for r in rs:
        if r.get("joint"):print("JOINT",r,flush=True)
    out[fam]=rs
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),results=out),f,indent=2,ensure_ascii=False)


```

## Annexe : experiments/chatgpt_book11_historical.py

```python
"""Exact ranks and independent printed values in two historical dictionaries.
Brachet rank uses the observed nonzero decimal digits as bijective base 9.
Brunswik test: an extra digit, deleted/permuted from a 5-digit representation,
and one constant decimal shift, calibrated on two old anchors only.
"""
import csv,re,hashlib,collections,json,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro";LAB=Path(__file__).resolve().parents[1]
P=ROOT/"07_Decouvertes/preuves"
# All manually read from printed facsimiles, with page number and raw code.
brachet={"aimer":(12991,9),"aim-":(12984,9),"attend":(14627,22),"attendre":(14629,22),"avec":(14895,25),"coeur":(19248,61),"lundi":(35846,183),"pensee":(39965,218),"penser":(39966,218),"pens-":(39962,218),"seul":(47274,270),"seule":(47275,270),"samedi":(46653,265),"supplier":(47969,276),"supposer":(47977,277),"surannee":(47993,277),"venir":(49899,293),"vie":(51255,295),"voir":(51514,297),"voiture":(51524,297),"votre":(51592,298),"vouloir":(51598,298),"vous":(51612,298)}
def rank(code):
    assert "0" not in str(code)
    return sum((int(c)-1)*9**i for i,c in enumerate(str(code)[::-1]))
# Check Brachet page layout: all entries sequential in base9 between sampled column endpoints.
# Conservative beginning 11111; last actual ZZ=51851 p301.
lex={str(c):rank(c) for c in range(11111,51852) if "0" not in str(c)}
assert max(lex.values())+1==len(lex)
def load(fam):
    if fam=="no1":files=["livre-1892-1893.tsv"]
    else:files=["5225-444-transcriptions.tsv","77-90-transcriptions.tsv"]
    codes=[];rows=[]
    for f in files:
        for r in csv.DictReader((P/f).open(),delimiter="\t"):
            im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
            rows.append(r);s=r["chiffre"]
            if fam=="no1":codes+=list(tuple(map(int,x)) for x in re.findall(r"(?<!\d)(\d+),(\d+)(?!\d)",s))
            else:
                if im=="18860719-90":s=s.replace("Le 17 lis 64835, non 64325","")
                if im=="18860717-90":s=s.replace("64325","64835")
                codes+=[divmod(int(x),100) for x in re.findall(r"\b\d{4,5}\b",s)]
    mn=collections.defaultdict(lambda:1)
    for p,q in codes:mn[p]=max(mn[p],q)
    return rows,codes,mn
# Repurpose actual Brachet order without the printed code numbers: page/column
# rebinding cannot change exact ordinal gaps. Flexible length, column transpose.
import bisect
def pos(q,L,k):
    row,col=divmod(q-1,k)
    return col*(L//k)+min(col,L%k)+row
def solve(mn,anchors,cap,k):
    groups=collections.defaultdict(list)
    for (p,q),w in anchors.items():groups[p].append((q,rank(brachet[w][0])))
    if max(mn.values())>cap:return False
    states=[];pp=sorted(groups)
    for p in pp:
        if states:
            lo=sum(mn[j] for j in range(prev+1,p));hi=cap*(p-prev-1);ends=sorted({s+L for s,L in states})
        else:lo=sum(mn[j] for j in range(min(mn),p));hi=None
        cand=[]
        for L in range(mn[p],cap+1):
            ss={r-pos(q,L,k) for q,r in groups[p]}
            if len(ss)!=1:continue
            s=ss.pop()
            if s<0 or s+L>len(lex):continue
            if hi is None:
                if s>=lo:cand.append((s,L))
            else:
                j=bisect.bisect_left(ends,s-hi)
                if j<len(ends) and ends[j]<=s-lo:cand.append((s,L))
        states=cand
        if not states:return False
        prev=p
    return any(s+L+sum(mn[j] for j in range(pp[-1]+1,max(mn)+1))<=len(lex) for s,L in states)
train1={(10,51):"aimer",(33,27):"avec",(74,21):"coeur",(271,12):"pensee",(391,25):"vouloir"}
test1={(388,4):"voir",(388,8):"voiture",(391,23):"votre",(28,11):"attendre"}
train2={(10,26):"aimer",(55,21):"attendre",(137,20):"coeur",(405,28):"lundi",(496,11):"penser",(624,24):"seul",(701,19):"vie",(708,30):"vous"}
test2={(609,11):"samedi",(648,14):"supplier",(695,36):"venir"}
res={}
for fam,tr,te in [("no1",train1,test1),("1879-1886",train2,test2)]:
    rows,codes,mn=load(fam)
    results=[]
    for cap in (42,49,61,80,98,150,300):
        if cap<max(mn.values()):continue
        for k in (1,2,3,4):
            ok=solve(mn,tr,cap,k)
            r=dict(cap=cap,k=k,train=ok)
            if ok:
                r["held"]={str(c):solve(mn,{**tr,c:w},cap,k) for c,w in te.items()}
                r["joint"]=solve(mn,{**tr,**te},cap,k)
            results.append(r)
    res[fam]=results
    print(fam,len(results),"fit",sum(x["train"] for x in results),"joint",sum(x.get("joint",False) for x in results),flush=True)
# Exact local rank differences, and the same-page correction prediction.
deltas={"voir_voiture":rank(51524)-rank(51514),"votre_vouloir":rank(51598)-rank(51592),"supplier_supposer":rank(47977)-rank(47969),"supplier_surannee":rank(47993)-rank(47969)}
print("Brachet printed ordinal deltas",deltas,flush=True)
# The nine keys in 444 passed *only* alphabet/range; validate conditional lexical anchors.
o=json.loads((LAB/"experiments/chatgpt_book11_brachet_key_final.json").read_text())
cs=sorted({c for im,vs in o["codes"].items() if im.endswith("-444") for c in vs})
valid=set(map(int,lex));N=100000;mask=(1<<N)-1;bits=sum(1<<n for n in valid)
def rotate(n):return (bits>>n)|((bits<<(N-n))&mask)
keys=[]
for perm in itertools.permutations(range(5)):
    tr=lambda c:int("".join(f"{c:05d}"[j] for j in perm))
    m=mask
    for c in cs:
        m&=rotate(tr(c))
        if not m:break
    while m:
        k=(m&-m).bit_length()-1;m&=m-1
        pred={str(c):(tr(c)+k)%N for c in (1026,5521,40528,49611,62424,70830)}
        keys.append(dict(perm=perm,k=k,pred=pred,aimer_ok=pred["1026"] in (12991,12984),vous_ok=pred["70830"]==51612))
print("444 surviving alphabet/range",len(keys),"aimer",sum(x["aimer_ok"] for x in keys),"vous",sum(x["vous_ok"] for x in keys),flush=True)
# Brunswik exact table p11,16,69,87; use two older conjectures in selection.
# Test all 120 ways to select/order four digits and a fixed additive offset.
# No claim the historical author used this specific superencipherment.
B1=[((10,51),459,"aimer"),((33,27),943,"avec"),((271,12),6230,"pensee")]
B2=[((10,26),459,"aimer"),((496,11),6231,"penser"),((648,14),8052,"supplier")]
bruns={}
for fam,anchors in [("no1",B1),("1879-1886",B2)]:
    hits=[]
    for perm in itertools.permutations(range(5),4):
        def tr(c):
            z=f"{c[0]*100+c[1]:05d}"
            return int("".join(z[j] for j in perm))
        k=(anchors[0][1]-tr(anchors[0][0]))%10000
        if (tr(anchors[1][0])+k)%10000!=anchors[1][1]:continue
        held=[dict(coord=c,word=w,actual=code,pred=(tr(c)+k)%10000,match=(tr(c)+k)%10000==code) for c,code,w in anchors[2:]]
        hits.append(dict(perm=perm,k=k,holdout=held))
    bruns[fam]=dict(anchors=anchors,models=120,calibrated=hits)
    print("Brunswik",fam,"calibrated",len(hits),hits,flush=True)
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(brachet=brachet,deltas=deltas,reblock=res,keys444=keys,brunswik=bruns),f,indent=2,ensure_ascii=False)


```

## Annexe : experiments/chatgpt_book11_surfaces.py

```python
"""BOOK11 alternative units: use actual 19th-century surface forms as entries
(including conjugations) rather than the intersection of Littré lemmas.
Also test all 108 assignments, not only the 24 monotone ones, under row-major
numbering; monotonicity within a page is no longer imposed.
"""
import ast,hashlib,bisect
from pathlib import Path
src=Path(__file__).with_name("chatgpt_book10_capacity_final.py")
raw=src.read_text()
# Only load shared data and necessary/sufficient single-column test, no old search.
exec(compile(raw.split("\nout={}")[0],str(src),"exec"))
from collections import defaultdict
def pos(q,L,k):
    row,col=divmod(q-1,k)
    return col*(L//k)+min(col,L%k)+row
def solve(lex,mn,anchors,cap,k):
    anchors={c:("un" if w=="une" else w) for c,w in anchors.items()}
    if any(w not in lex for w in anchors.values()) or max(mn.values())>cap:return False
    groups=defaultdict(list)
    for (p,q),w in anchors.items():groups[p].append((q,lex[w]))
    pp=sorted(groups);states=[]
    for p in pp:
        cand=[]
        if states:
            lo=sum(mn[j] for j in range(prev+1,p));hi=cap*(p-prev-1);ends=sorted({s+L for s,L in states})
        else:lo=sum(mn[j] for j in range(min(mn),p));hi=None
        for L in range(mn[p],cap+1):
            starts={r-pos(q,L,k) for q,r in groups[p]}
            if len(starts)!=1:continue
            s=starts.pop()
            if s<0 or s+L>len(lex):continue
            if hi is None:
                if s>=lo:cand.append((s,L))
            else:
                j=bisect.bisect_left(ends,s-hi)
                if j<len(ends) and ends[j]<=s-lo:cand.append((s,L))
        states=cand
        if not states:return False
        prev=p
    return any(s+L+sum(mn[j] for j in range(pp[-1]+1,max(mn)+1))<=len(lex) for s,L in states)
no1=data["no1"]
keys=sorted(c for c in no1[4] if c!=(391,23))
combos=[dict(zip(keys,ws)) for ws in itertools.product(*(no1[4][c] for c in keys))]
assert len(combos)==108
old=json.loads(Path(__file__).with_name("chatgpt_book11_columns.json").read_text())
out={}
# Re-evaluate only 63 calibrated column models, to include formerly excluded within-page inversions.
r0=[]
for r in old["results"]["no1"]:
    if not r["training"]:continue
    t,cap,k=r["threshold"],r["capacity"],r["columns"]
    lex={w:i for i,w in enumerate(sorted(w for w in lemmas if freq[w]>=t))}
    good=[{str(c):w for c,w in d.items()} for d in combos if solve(lex,no1[2],{**no1[3],(391,23):"votre",**d},cap,k)]
    r0.append(dict(threshold=t,capacity=cap,columns=k,joint=good))
print("all108 old columns",len(r0),"surviving models",sum(bool(x["joint"]) for x in r0),flush=True)
out["all108_columns"]=r0
for fam,(rows,codes,mn,train,held) in data.items():
    rs=[]
    for t in (1,2,3,5,10,20):
        surfaces={w for w,v in freq.items() if v>=t and w}
        for mode,words in [("surface",surfaces),("union",surfaces|{w for w in lemmas if freq[w]>=t})]:
            # surface set already contains the filtered lemma set, retain only distinct experiments
            if mode=="union":continue
            lex={w:i for i,w in enumerate(sorted(words))}
            for cap in (42,61,100,150,300):
                if cap<max(mn.values()):continue
                for k in (1,2,3,4):
                    ok=solve(lex,mn,train,cap,k)
                    r=dict(threshold=t,size=len(lex),capacity=cap,columns=k,training=ok)
                    if ok:
                        r["holdout"]={str(c):[w for w in ws if solve(lex,mn,{**train,c:w},cap,k)] for c,ws in held.items()}
                        if fam=="no1":
                            r["joint"]=[{str(c):w for c,w in d.items()} for d in combos if solve(lex,mn,{**train,(391,23):"votre",**d},cap,k)]
                        elif "supplier" in lex:
                            rev=sorted(lex,key=lex.get)
                            preds=set()
                            for L in range(max(mn[648],35),cap+1):
                                i=lex["supplier"]+pos(35,L,k)-pos(14,L,k)
                                if 0<=i<len(rev):
                                    w=rev[i]
                                    if solve(lex,mn,{**train,(648,14):"supplier",(648,35):w},cap,k):preds.add(w)
                            r["correction_predictions"]=sorted(preds)
                    rs.append(r)
    print(fam,len(rs),"calibrated",sum(r["training"] for r in rs),"joint",sum(bool(r.get("joint")) for r in rs),flush=True)
    for r in rs:
        if r.get("joint"):print("JOINT",r,flush=True)
    out[fam]=rs
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),results=out),f,indent=2,ensure_ascii=False)


```

## Annexe : experiments/chatgpt_m1_mig11_units.py

```python
"""Campaign 011: independent terminal order and explicit run segmentation.
No lexical assignment. All images checked against original transcription hashes."""
import csv,re,json,hashlib,collections,itertools,functools,unicodedata
from pathlib import Path
E=Path(__file__).parent; F=E.parents[1]/"Figaro"; P=F/"07_Decouvertes/preuves"
def load(p):
    rows=list(csv.DictReader(p.open(),delimiter="\t"))
    for r in rows:
        im=r["image"]; assert hashlib.sha256((F/"01_Cryptogrammes"/im[:4]/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
    return rows
m=load(E/"codex_m1_transcriptions.tsv");assert len(m)==69
def tokens(r):
    s=unicodedata.normalize("NFKD",r["transcription"].lower()).encode("ascii","ignore").decode()
    s=re.sub(r"\b([a-z])\s+(\d)(?!\d)",r"\1\2",s)
    w=re.findall(r"[a-z]\d\b|[a-z]+|\d+",s)
    if w and w[0] in ("b4","m9"):w=w[1:]
    if w and w[-1]=="m1":w=w[:-1]
    return w
def pair(r):
    w=tokens(r)
    if not all(x in w for x in ("n6","n8")):return None
    return "n6<n8" if len(w)-1-w[::-1].index("n6")<len(w)-1-w[::-1].index("n8") else "n8<n6"
orders={}
for sig in ("B4","M9"):
    rs=sorted([r for r in m if r["image"].endswith("-"+sig)],key=lambda r:r["image"])
    # chronological split, defined on all ads, not only ads with both groups.
    cut=len(rs)//2; a,b=rs[:cut],rs[cut:]
    counts=collections.Counter(pair(r) for r in a if pair(r))
    pred=counts.most_common(1)[0][0] if counts else None
    orders[sig]=dict(train_ads=len(a),test_ads=len(b),train=dict(counts),prediction=pred,test=[(r["image"],pair(r)) for r in b if pair(r)],test_absent=sum(pair(r) is None for r in b))
    orders[sig]["correct"]=sum(x[1]==pred for x in orders[sig]["test"])
# Check the already proposed grammatical class in every ad, without imputing an expansion.
contexts=[]
for r in m:
    w=tokens(r)
    for i in range(len(w)-2):
        if w[i]=="n" and w[i+1] in ("som","somm","sommes"):
            contexts.append((r["image"],w[i+2],w[max(0,i-2):i+5]))
# inspect all M2, G6, D8 occurrences and position, not just selected positive examples.
focus=[]
for r in m:
    w=tokens(r)
    for i,x in enumerate(w):
        if x in ("m2","g6","d8","d6","g2","g4","g5"):
            focus.append(dict(image=r["image"],token=x,position=i,total=len(w),context=w[max(0,i-2):i+3]))
print("M1 terminal",json.dumps(orders));print("M1 sommes",contexts)
# MIG / BMA literal blocks. Do not remove internal 3 or 6.
rows=load(P/"mig-bma-numeros.tsv");assert len(rows)==147
data=[]
for r in rows:
    raw=r["groupes"];blocks=re.findall(r"\d+",raw)
    if not blocks:continue
    for b in blocks:
        if set(b)<=set("159"):
            for x,g in itertools.groupby(b):
                n=len(list(g))
                data.append((r["image"],b,x,n))
# Learn allowed short atomic units only from *standalone homogeneous printed blocks* in MIG.
units=collections.defaultdict(set)
for im,b,x,n in data:
    if im.endswith("-MIG") and len(set(b))==1 and 1<=n<=5:units[x].add(n)
def decompositions(x,n):
    @functools.lru_cache(None)
    def f(k):
        if k==0:return 1
        return sum(f(k-a) for a in units[x] if a<=k)
    return f(n)
longs=[dict(image=im,block=b,digit=x,length=n,partitions=decompositions(x,n)) for im,b,x,n in data if n>5]
# For fixed contiguous chunks, every internal chunk boundary would be a printed boundary.
# Test all k, no semantic assumption: count long printed blocks contradicting visible fixed boundaries.
fixed=[]
for k in range(2,6):
    fixed.append(dict(k=k,train_violations=sum(im.endswith("-MIG") and n>k for im,b,x,n in data),test_violations=sum(im.endswith("-BMA") and n>k for im,b,x,n in data)))
# Previously reported cross-family total strings; compare actual segmentation offsets, including prose delimiters.
targets={"111155511","111155551111","1115511"}
witnesses=[]
for r in rows:
    b=re.findall(r"\d+",r["groupes"])
    # only documented leading standalone/attached 3 prefix as in MIG-SEM; separate sensitivity.
    if b and b[0].startswith("3"):b[0]=b[0][1:]
    b=[x for x in b if x]
    s="".join(b)
    if s in targets:
        witnesses.append(dict(image=r["image"],raw=r["groupes"],motif=s,offsets=list(itertools.accumulate(map(len,b)))[:-1]))
print("MIG units",dict(units));print("MIG long",len(longs),collections.Counter((x["image"].split("-")[-1],x["partitions"]>0,x["partitions"]==1) for x in longs))
print("MIG fixed",fixed);print("MIG motifs",witnesses)
out=dict(m1_orders=orders,m1_sommes=contexts,m1_focus=focus,mig_units={k:sorted(v) for k,v in units.items()},mig_long=longs,mig_fixed=fixed,mig_motifs=witnesses,source_sha256={str(p.name):hashlib.sha256(p.read_bytes()).hexdigest() for p in (E/"codex_m1_transcriptions.tsv",P/"mig-bma-numeros.tsv")})
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(out,f,indent=2,ensure_ascii=False)


```

## Annexe : experiments/chatgpt_vp11_spans.py

```python
"""V11: variable-span exact contextual parallels outside the 4 October crib.
No assumed substitution; explicit code set from repeated forms; exact Caesar
anchors only (no repairs). Compare 1..4-token replacements, not single slots.
Separately learn deterministic continuation of recurring multi-group prefixes
in early ads and test every later eligible occurrence, including failures.
"""
import csv,re,hashlib,collections,json,unicodedata,itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]/"Figaro";LAB=Path(__file__).resolve().parents[1]
P=ROOT/"07_Decouvertes/preuves"
rows=list(csv.DictReader((P/"v-corps.tsv").open(),delimiter="\t"))
for r in rows:
    im=r["image"];assert hashlib.sha256((ROOT/"01_Cryptogrammes/1896"/(im+".jpg")).read_bytes()).hexdigest()==r["sha256"]
ext=json.loads((LAB/"experiments/chatgpt_vp7_external_review.json").read_text())
assert hashlib.sha256((ROOT/"01_Cryptogrammes/1896/18961016-A.jpg").read_bytes()).hexdigest()==ext["sha256"]
rows.append(dict(image=ext["image"],chiffre=ext["literal"].replace("[driko?]","UNCERTAIN").replace("[frasa?]","UNCERTAIN")))
caesar={"yhliony":"enroute","muay":"sage","zlcmyol":"friseur","zyl":"fer","wbuox":"chaud","xicanm":"doigts","hycay":"neige","lyjim":"repos","zuvly":"fabre","pcyh":"vien"}
def words(s):
    s=unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode()
    return [caesar.get(w,w) for w in re.findall("[a-z]+",s)]
def cls(w):
    if re.fullmatch(r"(?:dri|lar|fra|gal|fle|ca[gpb]|des|dib|mi|er|es|nu|ru|ar|or|al|ap|ax|az|am|an|en|ce|co)[bcdfgjklmnprstvxz][aeiou]s?",w):return "code"
    if w in set("et etre ret de un une avant avec mais sur pour pr en av seul cher cheri touj att prie plaisir fait merci confiance supp heur mieux maint tout ce que sage ange enroute repos neige fer friseur chaud doigts fabre vien pend tous ces enc env".split()):return "clear"
    return "other"
seq=[(r["image"],words(r["chiffre"])) for r in rows if r["image"]!="18961004-V"]
idx=collections.defaultdict(list)
for im,w in seq:
    for i in range(len(w)):
        for n in range(1,5):
            if i+n>len(w):break
            v=tuple(w[i:i+n])
            if "other" in [cls(t) for t in v]:continue
            for l,r in [(1,2),(2,1),(2,2),(1,3),(3,1),(2,3),(3,2)]:
                if i<l or i+n+r>len(w):continue
                a,b=tuple(w[i-l:i]),tuple(w[i+n:i+n+r])
                if "uncertain" in a+b or not any(cls(t)=="code" for t in a+b):continue
                idx[a,b].append((im,i,v))
matches={}
for (a,b),hits in idx.items():
    for x,y in itertools.combinations(hits,2):
        if x[0]==y[0] or x[2]==y[2] or (len(x[2])==len(y[2])==1):continue
        # At least one clear token in the alternative; at least one all-code side.
        if not ((all(cls(t)=="code" for t in x[2]) and any(cls(t)=="clear" for t in y[2])) or (all(cls(t)=="code" for t in y[2]) and any(cls(t)=="clear" for t in x[2]))):continue
        k=tuple(sorted((x,y)));v=dict(left=a,right=b,x=x,y=y)
        if k not in matches or len(a+b)>len(matches[k]["left"]+matches[k]["right"]):matches[k]=v
print("independent variable-span code/clear parallels",len(matches),list(matches.values()),flush=True)
# Multi-token deterministic prefix -> next token. Include every later occurrence.
tr=seq[:40];te=seq[40:]
def count(rs):
    c=collections.defaultdict(list)
    for im,w in rs:
        for i in range(len(w)):
            for n in (1,2,3):
                if i<n:continue
                p=tuple(w[i-n:i])
                if all(cls(t)=="code" for t in p):
                    c[p].append((im,w[i]))
    return c
a,b=count(tr),count(te);rules=[]
for p,obs in a.items():
    if len(p)<2 or len({im for im,t in obs})<2 or len({t for im,t in obs})!=1 or p not in b:continue
    target=obs[0][1]
    if cls(target)!="code":continue
    h=b[p];base=collections.Counter(t for im,t in a[p[-1:]]).most_common(1)[0][0]
    rules.append(dict(prefix=p,prediction=target,baseline=base,train=obs,test=h,correct=sum(t==target for im,t in h),baseline_correct=sum(t==base for im,t in h)))
print("multi-unit rules",rules,flush=True)
# The ATT/MIVO pattern has independently predicted one late ad (A16).
# Test whether it is a bidirectional, exclusive relation and if intervening
# groups are invariably lexical/date tokens.
att=[];mivo=[]
for im,w in seq:
    for i,t in enumerate(w):
        if t=="att":att.append(dict(image=im,after=w[i+1:i+4],context=w[max(0,i-3):i+5]))
        if t=="mivo":mivo.append(dict(image=im,before=w[max(0,i-3):i],context=w[max(0,i-4):i+4]))
print("ATT/MIVO",len(att),sum("mivo" in x["after"] for x in att),len(mivo),sum("att" in x["before"] for x in mivo),flush=True)
with Path(__file__).with_suffix(".json").open("x") as f:json.dump(dict(matches=list(matches.values()),rules=rules,att=att,mivo=mivo,train=len(tr),test=len(te),corpus_sha256=hashlib.sha256((P/"v-corps.tsv").read_bytes()).hexdigest()),f,ensure_ascii=False,indent=2)


```

## Annexe : experiments/chatgpt_book11_manifest.tsv

```tsv
path	volume	page	book_url	image_url	filename	sha256
experiments/book11_brachet/Brachet1851-1.png	Brachet1851	1	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA1	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA1&img=1&zoom=3&sig=ACfU3U1GHDaK5gK881RmXZRmjYJRk8zYCQ	Brachet1851-1.png	03cb2936b349ad44a39d81ef6b6bf8a707bada609e5e7b6c2f41b274e935b60b
experiments/book11_brachet/Brachet1851-2.png	Brachet1851	2	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA2	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA2&img=1&zoom=3&sig=ACfU3U3krdEP56xlzxpzYF8VTuBczDa5Kw	Brachet1851-2.png	c457e82b0338e64a1c6445fa930ae34cdbf1f4b32bbff5a7ba9c5696083bfc35
experiments/book11_brachet/Brachet1851-10.png	Brachet1851	10	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA10	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U0wWjMim5DRqJJupgwJ0b6KxcAEZQ	Brachet1851-10.png	ff7f536dfe03d8da5f0477e61db766d4065086c8b4976ab07a8c17f29b31d62b
experiments/book11_brachet/Brachet1851-20.png	Brachet1851	20	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA20	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA20&img=1&zoom=3&sig=ACfU3U2albHEAJhukwraIj8_cNUd1QWSvg	Brachet1851-20.png	2e2724d7e590d02b85b72e226b13ca2e4d66bd3b243ea4bb8e4a2a899bdb3c30
experiments/book11_brachet/Brachet1851-50.png	Brachet1851	50	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA50	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA50&img=1&zoom=3&sig=ACfU3U0khRHRhTP6kzaLJNKA8LSXt7xNVg	Brachet1851-50.png	443123217c9a14435ad0e7bfc9bec1d7a79c5b5f784e564e45e5034ac1d6c5ab
experiments/book11_brachet/Brachet1851-100.png	Brachet1851	100	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA100	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA100&img=1&zoom=3&sig=ACfU3U16hFBemqy5xVd4ke7h5PGF9m1BvA	Brachet1851-100.png	9631c9b06ad525cdd8dc69cf9c349a62b7d62713ae61c134929af3e739979d50
experiments/book11_brachet/Brachet1851-150.png	Brachet1851	150	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA150	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA150&img=1&zoom=3&sig=ACfU3U1KcmYlzrTUOKJWscW85pE-qTni-Q	Brachet1851-150.png	f80637cc2a0fd20024cc90670880ae4eba81f180278d1cb9f3bbfb0597f568fc
experiments/book11_brachet/Brachet1851-200.png	Brachet1851	200	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA200	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA200&img=1&zoom=3&sig=ACfU3U3ybbuqsysZO_mUkPbIaJUbWlLQsA	Brachet1851-200.png	982f58cc999c33ccea254813a421a775675b5dd6510b440f8b3450dec7c426a6
experiments/book11_brachet/Brachet1851-250.png	Brachet1851	250	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA250	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA250&img=1&zoom=3&sig=ACfU3U2QUBVfCOVnxrUPiEPyNd0QTWU0hA	Brachet1851-250.png	00312e4df154252ea6b945f51cff716be702e504656bee09b50e16f1665a582b
experiments/book11_brachet/Brachet1851-300.png	Brachet1851	300	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA300	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA300&img=1&zoom=3&sig=ACfU3U0iY-IHjkcpsRlJ2BSOAojnT9dozw	Brachet1851-300.png	5dd4bb4de4e11c778aca8f0451fb05cd25cb97f847e34c161527dc5e57cf73c2
experiments/book11_brachet_anchors/Brachet1851-5.png	Brachet1851	5	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA5	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA5&img=1&zoom=3&sig=ACfU3U31_Rvx427kGIPTjDPec0L5jehKkw	Brachet1851-5.png	d1bdd6fbdaf093971430ed45dea5717196553d36b9e1e205da9b77395cd67773
experiments/book11_brachet_anchors/Brachet1851-8.png	Brachet1851	8	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA8	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA8&img=1&zoom=3&sig=ACfU3U1ok949ldLCinFbe4h0s-6-kv-EEQ	Brachet1851-8.png	08dec74023e8ebc8c855ee6db9aab73a4a72fa23a893aae4f2ce879061736105
experiments/book11_brachet_anchors/Brachet1851-9.png	Brachet1851	9	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA9	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA9&img=1&zoom=3&sig=ACfU3U1e9PHXJ4IkXEWWCgPuPkWEWZ292Q	Brachet1851-9.png	58705b66bbdf6c25b81c15e2574baaf083e51761943f65baa785527abae7fcf4
experiments/book11_brachet_anchors/Brachet1851-11.png	Brachet1851	11	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA11	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA11&img=1&zoom=3&sig=ACfU3U16pXY-eXJya4pn4TLLWt32MuRASw	Brachet1851-11.png	198eb05b7953cfbc6c4d10cad5ff1de858b2999ab7b8175c712dc517f9671963
experiments/book11_brachet_anchors/Brachet1851-37.png	Brachet1851	37	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA37	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U2y-JiRSwc23ylnAbR7dMW5Dx3hyw	Brachet1851-37.png	024e50fa6eb16e75f1fb52263d392dd3807cb942bedcf21f6d7852b5cfd8382b
experiments/book11_brachet_anchors/Brachet1851-50.png	Brachet1851	50	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA50	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA50&img=1&zoom=3&sig=ACfU3U0khRHRhTP6kzaLJNKA8LSXt7xNVg	Brachet1851-50.png	443123217c9a14435ad0e7bfc9bec1d7a79c5b5f784e564e45e5034ac1d6c5ab
experiments/book11_brachet_anchors/Brachet1851-60.png	Brachet1851	60	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA60	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA60&img=1&zoom=3&sig=ACfU3U0FOpv3OedlAtd2xjUkeGfFlJeDqA	Brachet1851-60.png	58f4bbfed2d07b804b28d5321be0a2aa7e658a775e77c980cc96864943365e01
experiments/book11_brachet_anchors/Brachet1851-65.png	Brachet1851	65	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA65	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA65&img=1&zoom=3&sig=ACfU3U01_NMoWCArdkMDq6dBUBTzthj2Xw	Brachet1851-65.png	58caa98eb6e507a55cb1e33518e116da5e31ffac027156d597a796f532929527
experiments/book11_brachet_anchors/Brachet1851-70.png	Brachet1851	70	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA70	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA70&img=1&zoom=3&sig=ACfU3U0K8IlLnHy7Ut_Oi5xm2Jjmq8DRHQ	Brachet1851-70.png	34c6ffefc04af278a7237e4db9f92f85a106f497ebef86928355cb17fd274136
experiments/book11_brachet_anchors/Brachet1851-75.png	Brachet1851	75	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA75	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA75&img=1&zoom=3&sig=ACfU3U1TIfuM4VY1xKPHs5BbbmHn2vgGqA	Brachet1851-75.png	bd60e52b7daff33d3d8a588db30d2ef35a6d49db53b9cdb8e9dc2989d96b435c
experiments/book11_brachet_anchors/Brachet1851-80.png	Brachet1851	80	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA80	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA80&img=1&zoom=3&sig=ACfU3U1a9N_TkVHzsMPwUZpbyHQ5pojEEQ	Brachet1851-80.png	b66dc2f4f07b448d16e4571f01be7027b3825b556438ffcb0c86c4cbcf294691
experiments/book11_brachet_anchors/Brachet1851-170.png	Brachet1851	170	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA170	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA170&img=1&zoom=3&sig=ACfU3U3Sf5c3PcjpcmYiwYvY809PvGSGNg	Brachet1851-170.png	01ba449d4e86a7f8f497124ea772617f705f318ac24155bd9a6533e9f1beee06
experiments/book11_brachet_anchors/Brachet1851-175.png	Brachet1851	175	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA175	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA175&img=1&zoom=3&sig=ACfU3U1J5ZDeEF130sqe-BbRBM9Rkmcjvw	Brachet1851-175.png	b2fae98961fcf62ea6891c74117900dbab267717bda96ceed25332a24e103e2e
experiments/book11_brachet_anchors/Brachet1851-180.png	Brachet1851	180	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA180	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA180&img=1&zoom=3&sig=ACfU3U2ef7eyb7Fo9eC4NsGL42rcdy3itg	Brachet1851-180.png	83e6d824a4ebf662bc3190832e928ae7c7498bd0e257d2e4663e4345341793fc
experiments/book11_brachet_anchors/Brachet1851-185.png	Brachet1851	185	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA185	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA185&img=1&zoom=3&sig=ACfU3U1IdSzV3_rPsH9KXKjWI1-jS7SHBQ	Brachet1851-185.png	b5dfc24613193ffcd7b89e44056556010a80369028c7d6b5357cf48509ab8d7b
experiments/book11_brachet_anchors/Brachet1851-190.png	Brachet1851	190	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA190	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA190&img=1&zoom=3&sig=ACfU3U2V8iLkS5XbrFdtQBfWnNwCvjyWiw	Brachet1851-190.png	60912029458fd71ab16e3fd1a3ad2bcaa2c951405b76c44f72a9e30d9b052730
experiments/book11_brachet_anchors/Brachet1851-195.png	Brachet1851	195	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA195	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA195&img=1&zoom=3&sig=ACfU3U2n6NfOuuC9ul1K0H4n1840pZnzAQ	Brachet1851-195.png	69b848b2c79c8820d47b0fca015a76949391565747eaf620b178a31477809ed5
experiments/book11_brachet_anchors/Brachet1851-196.png	Brachet1851	196	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA196	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA196&img=1&zoom=3&sig=ACfU3U11G8BDMryFAr0mIo0yoIXf3bXqrw	Brachet1851-196.png	db8ed89002ec36f57f41516cfa2ba9ec1150de99bb6e9df2dd5c35e53c1781cf
experiments/book11_brachet_anchors/Brachet1851-200.png	Brachet1851	200	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA200	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA200&img=1&zoom=3&sig=ACfU3U3ybbuqsysZO_mUkPbIaJUbWlLQsA	Brachet1851-200.png	982f58cc999c33ccea254813a421a775675b5dd6510b440f8b3450dec7c426a6
experiments/book11_brachet_anchors/Brachet1851-285.png	Brachet1851	285	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA285	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA285&img=1&zoom=3&sig=ACfU3U1iUsfsZCxxskMCVkPYBFUwpzQSqQ	Brachet1851-285.png	7fa280a8185a3b6a0840969384e5ed5d3f0f204335986234378a9a23d8b343dd
experiments/book11_brachet_anchors/Brachet1851-290.png	Brachet1851	290	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA290	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA290&img=1&zoom=3&sig=ACfU3U2PzwOCMYOX2kd2k5YFXF8qFrluvQ	Brachet1851-290.png	1d82bed8a4ac650707a11f55407a4545261215581258e3bbfd1198988a6d7e1e
experiments/book11_brachet_anchors/Brachet1851-295.png	Brachet1851	295	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA295	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA295&img=1&zoom=3&sig=ACfU3U0S02gaBDeXasB8F0--89HPvMbkvA	Brachet1851-295.png	e2bd917bfdf49bfc6ddfdc5c81675565d0d4cc5a5c3d5b2714c0948d5b7c3926
experiments/book11_brachet_anchors/Brachet1851-296.png	Brachet1851	296	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA296	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA296&img=1&zoom=3&sig=ACfU3U3cUGjAVhxedPhjjcxe6mT47n7ndQ	Brachet1851-296.png	88c860dc49b7427024c506b151a3096655c988c84883f8f75448d8c641f1ae6b
experiments/book11_brachet_anchors/Brachet1851-297.png	Brachet1851	297	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA297	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA297&img=1&zoom=3&sig=ACfU3U2gZ0DKEuQQNbzG-oSt02fD8qDrBQ	Brachet1851-297.png	ceba576fc4b72a22f2c6d181fe9212334f78e9e871514985ad0ab2eb1eecb2a0
experiments/book11_brachet_anchors/Brachet1851-298.png	Brachet1851	298	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA298	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA298&img=1&zoom=3&sig=ACfU3U2tIwvReqZphx0mOwjbkjFZC2JskA	Brachet1851-298.png	68b498d4f9e817f201b29d5fa5981b7aa409d99ee929c1b7faa1e994f8e0507b
experiments/book11_brachet_anchors/Brachet1851-299.png	Brachet1851	299	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA299	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA299&img=1&zoom=3&sig=ACfU3U1zqNq-W23aIq9TZH5OJpjWHHCEHA	Brachet1851-299.png	7519900c49121b92b315f9dd4e46a54dd5439ae65c1a6864a279302515377602
experiments/book11_brachet_anchors/Brachet1851-301.png	Brachet1851	301	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA301	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA301&img=1&zoom=3&sig=ACfU3U2rfrd3UcMtGRuvxItnTdpP_cAgmg	Brachet1851-301.png	048fea81689121795f662ffc8eb37f7670fb8b20cb6a8b658bb434ed322f8bf7
experiments/book11_brachet_extra/Brachet1851-6.png	Brachet1851	6	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA6	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA6&img=1&zoom=3&sig=ACfU3U0LXrpnBB1uhp9lz32rvzPih-aCng	Brachet1851-6.png	5e84669fb89c5e04ebe3d403d5ad0e2c96e8b619bfd6ec8ab7da313c45d78e43
experiments/book11_brachet_extra/Brachet1851-12.png	Brachet1851	12	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA12	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA12&img=1&zoom=3&sig=ACfU3U2LmNjfC_58q12g4w9reQQvThGPaQ	Brachet1851-12.png	63698eaf917f9ce5e6bc6e93745662fb26eb2a8f498706763ff369497a586612
experiments/book11_brachet_extra/Brachet1851-22.png	Brachet1851	22	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA22	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA22&img=1&zoom=3&sig=ACfU3U2BISX-Iy0skO3ERobc3p7c4psTDg	Brachet1851-22.png	11c19491653c27d41b11fd5f60a60e6b558085a7f43642c4b4e87864090acf93
experiments/book11_brachet_extra/Brachet1851-23.png	Brachet1851	23	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA23	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA23&img=1&zoom=3&sig=ACfU3U003wl-T6DLsPCo5JzvvARTceKtug	Brachet1851-23.png	3c2a1a4a3e77b22e08213c7f2b9b86117062a13946339b0eec18bb29ed62f7b1
experiments/book11_brachet_extra/Brachet1851-24.png	Brachet1851	24	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA24	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA24&img=1&zoom=3&sig=ACfU3U1WluVEyKpQfNXC2wkG1VOB8baz6w	Brachet1851-24.png	e2064497e01f00b775b244327f90bea6695ee83749695c02543e399e2c67910d
experiments/book11_brachet_extra/Brachet1851-25.png	Brachet1851	25	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA25	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA25&img=1&zoom=3&sig=ACfU3U1XJlb74Y5mq2hDqc_BJIaFPkIuKw	Brachet1851-25.png	fbe01d980d2409257173659d48cb62ed808fc5f4d1ca86c4dedf63cbb15c97f1
experiments/book11_brachet_extra/Brachet1851-61.png	Brachet1851	61	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA61	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA61&img=1&zoom=3&sig=ACfU3U0nQsclt4SvdUgpxjz7yCCC-qlqQw	Brachet1851-61.png	f806907d3973159d09d5db57de3b25d78a80f12f37b9fdeddf277e4e9cf0cfcb
experiments/book11_brachet_extra/Brachet1851-62.png	Brachet1851	62	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA62	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA62&img=1&zoom=3&sig=ACfU3U2qPnu5pC9CVvmwgGJd8cRs8HlP0Q	Brachet1851-62.png	18786b1e7bb01f9d86d999a738317f268533f9e1e00d67dfa10bc55da90a38f7
experiments/book11_brachet_extra/Brachet1851-63.png	Brachet1851	63	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA63	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA63&img=1&zoom=3&sig=ACfU3U2Aq9g8WEfzZQximjRIf1Tu8CWqXQ	Brachet1851-63.png	0015bbd559e1b6fbbe1b924bbbef1b7ff451db5c9b234f10f8e37cc5b0b5fd44
experiments/book11_brachet_extra/Brachet1851-64.png	Brachet1851	64	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA64	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA64&img=1&zoom=3&sig=ACfU3U3qSDlOoibMyLKCDEhkNp5rHoBSUQ	Brachet1851-64.png	d20f9d73a5f6e731d64d5d9fee4014a5bf3a2997cee728e0327cc0503defef4e
experiments/book11_brachet_extra/Brachet1851-181.png	Brachet1851	181	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA181	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA181&img=1&zoom=3&sig=ACfU3U3L76yKUJsUbNfDoijt0K0pcgeG_g	Brachet1851-181.png	b2ddd585f52bab41e81471107cb0f92105c6c7a4dfdb984df3eb53fe350c573b
experiments/book11_brachet_extra/Brachet1851-182.png	Brachet1851	182	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA182	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA182&img=1&zoom=3&sig=ACfU3U3uz1f6TMlzxURCYVNyHN2z5pXNKA	Brachet1851-182.png	8757c4108fcd7f94aeb300db0d030bf8957f2cd3cb936c8ec4d342d20fc18bd6
experiments/book11_brachet_extra/Brachet1851-183.png	Brachet1851	183	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA183	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA183&img=1&zoom=3&sig=ACfU3U0IomuH4IcLml94RLKr4BeNSsecaw	Brachet1851-183.png	d9770ecd96109775e2ea423da80ec70b72a90b90a7befe38b28ec72fb959ffbd
experiments/book11_brachet_extra/Brachet1851-184.png	Brachet1851	184	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA184	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA184&img=1&zoom=3&sig=ACfU3U0fe0UY09u8WHYrdNn6OHR04bOHNA	Brachet1851-184.png	f29c8710b2dedaa26555499d191d8f522752dd4e6134252c4ce80f6aaf665da4
experiments/book11_brachet_extra/Brachet1851-197.png	Brachet1851	197	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA197	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA197&img=1&zoom=3&sig=ACfU3U2NGwoItnFb_ArZny_KOcqaRk_JZw	Brachet1851-197.png	0367ce783fe695b63b2febabd1049bce0acf35c14ecf3f0b2ff96d6043385c14
experiments/book11_brachet_extra/Brachet1851-198.png	Brachet1851	198	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA198	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA198&img=1&zoom=3&sig=ACfU3U0ROIbB25QmBryLe466r9DiwYB97g	Brachet1851-198.png	0e784a2251fc72040c81c782d2c19db6ed68f61f5f9a5b2ca312feb12e9972fb
experiments/book11_brachet_extra/Brachet1851-226.png	Brachet1851	226	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA226	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA226&img=1&zoom=3&sig=ACfU3U0Ku3ed_OYVeVKeurcnC5rddSLDHg	Brachet1851-226.png	23ea1f29153a953030633e97ce56d3240c4a2722c176bdbff9f355eb2bae4ae1
experiments/book11_brachet_extra/Brachet1851-228.png	Brachet1851	228	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA228	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA228&img=1&zoom=3&sig=ACfU3U1Ly3lY_8pe_8y3O2NPHyZ4oVRcDw	Brachet1851-228.png	570905a3417676d421a71b2c1b2c261c00ed2f7e20fb5d2bbef8ed6fad6c7431
experiments/book11_brachet_extra/Brachet1851-270.png	Brachet1851	270	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA270	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA270&img=1&zoom=3&sig=ACfU3U1L0XqD1Tznc1CZ5al_PytaAv9L0g	Brachet1851-270.png	6e50be752bc0c32072be6799ae75d275d499de16ab67c79201ce58ce82588683
experiments/book11_brachet_extra/Brachet1851-271.png	Brachet1851	271	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA271	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA271&img=1&zoom=3&sig=ACfU3U1G0L8NcY67nruZ0pmP9ZzPX9__Dg	Brachet1851-271.png	d73a025cd6d1d739b074441abf18081416b7595bcded50ca9be0a2f04584c8bc
experiments/book11_brachet_extra/Brachet1851-272.png	Brachet1851	272	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA272	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA272&img=1&zoom=3&sig=ACfU3U0UhJrgG7dSwF_p4upGV1l9EMPBew	Brachet1851-272.png	cc4363e9250f0e55814d079022c150e882bc334c70c27bd8262869cabd9e5eba
experiments/book11_brachet_extra/Brachet1851-273.png	Brachet1851	273	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA273	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA273&img=1&zoom=3&sig=ACfU3U2uX-AkDz8qi_UL2da8Bydl1JPRig	Brachet1851-273.png	18eafae506ce8bec7dd79ca09737917369bc8de9d5e0b61563cff6bf5ebdcfa5
experiments/book11_brachet_extra/Brachet1851-274.png	Brachet1851	274	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA274	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA274&img=1&zoom=3&sig=ACfU3U06308Fiiz-uXaKBxCGxfsM0H3s9w	Brachet1851-274.png	26f5b0696d32232809e771ebeabbd0f7b56c4d609d92f28a00d0689364d1cb96
experiments/book11_brachet_extra/Brachet1851-275.png	Brachet1851	275	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA275	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA275&img=1&zoom=3&sig=ACfU3U1jNWu_rt60BkzgBcvRkjb4UImBUQ	Brachet1851-275.png	37bf8ae01f1b56ec65118b7f8ee5935e6d4fc5e5538c40bb521d5198fef8ae4a
experiments/book11_brachet_extra/Brachet1851-276.png	Brachet1851	276	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA276	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA276&img=1&zoom=3&sig=ACfU3U2EBw1mCFQpAxBz0nFCWYpC6fGTfA	Brachet1851-276.png	dde9bacf96191a4e078fee84c4447ed888ae5851bf908f20c47850890a8c9cbe
experiments/book11_brachet_extra/Brachet1851-277.png	Brachet1851	277	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA277	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA277&img=1&zoom=3&sig=ACfU3U1SEhmGXSRpn_AVvMgBGYFK73WnYA	Brachet1851-277.png	49a7ce0d1db2f66d3a80a6ca9e65ca2d83166bb91004ff1b62d92a14a594b2c3
experiments/book11_brachet_extra/Brachet1851-278.png	Brachet1851	278	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA278	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA278&img=1&zoom=3&sig=ACfU3U18_yv2h36xko47yWL4lNzmDnpw3Q	Brachet1851-278.png	b969c687533d69e2a61c2828bd1b6ea4172558f4d072a28bcb6b6df2f4d849bc
experiments/book11_brachet_extra/Brachet1851-279.png	Brachet1851	279	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA279	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA279&img=1&zoom=3&sig=ACfU3U2-VNfVfl9vMLdfGSIbbBnM4dELKw	Brachet1851-279.png	e49b97638cc62bc96aaa74e86a42fb5ac803ab78b334a62f498dd9c0613a54b4
experiments/book11_brachet_extra/Brachet1851-280.png	Brachet1851	280	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA280	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA280&img=1&zoom=3&sig=ACfU3U3ANdqsFxODVA7yvhLBU_ajteU8zQ	Brachet1851-280.png	b28d3344b4b6e220ddbcf4c470a0987a805501257174fb055ac4525a2deeec6a
experiments/book11_brachet_extra/Brachet1851-281.png	Brachet1851	281	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA281	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA281&img=1&zoom=3&sig=ACfU3U2jp-Bet_Cb4OTy59Rkm0NUivaiIA	Brachet1851-281.png	2f2c218c2a8796540a859d1da35ebaefb70d4270aa0fe57788d073b78c2ce274
experiments/book11_brachet_extra/Brachet1851-282.png	Brachet1851	282	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA282	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA282&img=1&zoom=3&sig=ACfU3U2vVjPE2Lf09SbTrdbQ9eApzrL2Tw	Brachet1851-282.png	a106aa7b3e4c8d1f6c00dae6f5a38acd0a3a656ef880a4a2fe9ee557bf6cc126
experiments/book11_brachet_extra/Brachet1851-283.png	Brachet1851	283	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA283	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA283&img=1&zoom=3&sig=ACfU3U0r9rAm05Oqhl3vkn46cJBXC0kRfw	Brachet1851-283.png	422f0974df2576f8d4598dd0f6ced85444c431946af2a51013ee2ca84c8f9337
experiments/book11_brachet_extra/Brachet1851-284.png	Brachet1851	284	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA284	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA284&img=1&zoom=3&sig=ACfU3U39u12pMxa2apjFcNOSLazjVqr69Q	Brachet1851-284.png	a77f58d74137de54eb4e412e0e842ae75690a724da2460abb9e429a0fe71449c
experiments/book11_brachet_extra/Brachet1851-291.png	Brachet1851	291	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA291	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA291&img=1&zoom=3&sig=ACfU3U0QOxzi5aFqkGyMzR8WPvMwi4lZTg	Brachet1851-291.png	d169c74ffd3ee1617bcd12095b4ce785678712526abd19121e64774724b293d9
experiments/book11_brachet_extra/Brachet1851-292.png	Brachet1851	292	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA292	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA292&img=1&zoom=3&sig=ACfU3U3BENcXGf02I73Y3SfIYcNzM-PaFg	Brachet1851-292.png	8ece0a47f97a1731ff40f728b683d211671162704d88f5d696bbb9753e21619d
experiments/book11_brachet_extra/Brachet1851-293.png	Brachet1851	293	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA293	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA293&img=1&zoom=3&sig=ACfU3U3XW0Of1C-3j9-9I3CUAkdWkiu6Fw	Brachet1851-293.png	42bb49db9028632a9d2e72c4517791893ad5acceacfbfa0f4bfa7d24f074bfcb
experiments/book11_brachet_extra/Brachet1851-294.png	Brachet1851	294	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA294	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA294&img=1&zoom=3&sig=ACfU3U2ALFvBatYMOz2pKvN8vlN7v54JJw	Brachet1851-294.png	e97ef1f0b132aae04b9d30c68c6656c53fb1dc2deff6db80c139273f596fe4f1
experiments/book11_brachet_focus/Brachet1851-27.png	Brachet1851	27	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA27	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA27&img=1&zoom=3&sig=ACfU3U2J-YooQ4FL7UowsF89V-WXdcT5oA	Brachet1851-27.png	83eab24fa1d49e2c4ccb408f5739ae55b93e24b3301822bc836d2632ae3a616a
experiments/book11_brachet_focus/Brachet1851-28.png	Brachet1851	28	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA28	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA28&img=1&zoom=3&sig=ACfU3U2t3eWWudrS1mnU7h8Kk2VMUGIr_Q	Brachet1851-28.png	be2c20ca98a8a4f20f86baeb4d7758a46f8b94d69888a48fef0c14fa768614f1
experiments/book11_brachet_focus/Brachet1851-29.png	Brachet1851	29	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA29	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA29&img=1&zoom=3&sig=ACfU3U3DThiAtWwZu6RTWRWBez1l0uyP5w	Brachet1851-29.png	c4ba2c38e38424d2b0ff3c6e25f74ea0b7032b697ac3f184a68faa775f8dfc7e
experiments/book11_brachet_focus/Brachet1851-30.png	Brachet1851	30	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA30	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA30&img=1&zoom=3&sig=ACfU3U2WxGINz_15tKVH_q163FEUzEjJkA	Brachet1851-30.png	10f2bd21d4a856ec15ac51f696ed7c8435407f5e33a968fe8b34dedcd22bd050
experiments/book11_brachet_focus/Brachet1851-215.png	Brachet1851	215	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA215	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA215&img=1&zoom=3&sig=ACfU3U1q65BohXsSIlGm7YNDCswBrTOzKg	Brachet1851-215.png	d2833579182eca05a586a22e7551770fe2ffd3e598d4f27b6535c26c576c3469
experiments/book11_brachet_focus/Brachet1851-216.png	Brachet1851	216	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA216	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA216&img=1&zoom=3&sig=ACfU3U3vwUwqXOoo0G6M3Elky5NPXPK1FA	Brachet1851-216.png	df3b5f490b6adf46d2815984f647b0650fcef7f7f52f1452806e0e61723ab70f
experiments/book11_brachet_focus/Brachet1851-217.png	Brachet1851	217	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA217	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA217&img=1&zoom=3&sig=ACfU3U1qGavscpe29olxZV_MLUrRIsfuuw	Brachet1851-217.png	8e8d53e4f5d9acb742949005e0ae138c1fed396b8216f3780d7dd02291653870
experiments/book11_brachet_focus/Brachet1851-218.png	Brachet1851	218	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA218	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA218&img=1&zoom=3&sig=ACfU3U3sDf1qLzwaoRa4naV3bLcL0a5F4A	Brachet1851-218.png	98a9557e971fd75c7a190aa5a2df7570429017febf729ab12918a7bd91b36e05
experiments/book11_brachet_focus/Brachet1851-219.png	Brachet1851	219	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA219	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA219&img=1&zoom=3&sig=ACfU3U1g2i-IINBJ6OEMTBbnKe-_fjJLfA	Brachet1851-219.png	b350ac0f35f82089127c6c6513c8642bb6305011bd706aea131c32cf4293c23c
experiments/book11_brachet_focus/Brachet1851-220.png	Brachet1851	220	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA220	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA220&img=1&zoom=3&sig=ACfU3U3QYn1tRxGkC8rD3hCdn2YmkmTdJw	Brachet1851-220.png	8259e6fe18ede88e68e213be3a267b95415a2f248301713a66a4101a89606d42
experiments/book11_brachet_focus/Brachet1851-261.png	Brachet1851	261	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA261	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA261&img=1&zoom=3&sig=ACfU3U3fsd00OPqBhTL4_cPEBRwzCRfBKQ	Brachet1851-261.png	8c3960c23f70f09210aaf79031093db6d151ed0dc8fd05c05f12f9465da9324e
experiments/book11_brachet_focus/Brachet1851-262.png	Brachet1851	262	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA262	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA262&img=1&zoom=3&sig=ACfU3U05EaFrZQWDs9TU6RD1biXLzF2CiA	Brachet1851-262.png	f6a9486732f06d0328e42bb1c1a56f4a9287d48c7d7289e0694f85f0b9c28e05
experiments/book11_brachet_focus/Brachet1851-263.png	Brachet1851	263	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA263	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA263&img=1&zoom=3&sig=ACfU3U2x9EUmAPRrYF9Ll1Y4GxcnhnTV0g	Brachet1851-263.png	93621dc689a159c88a614a1794b58cb304a1f0cd0f893a9976cdf04fe8d8991b
experiments/book11_brachet_focus/Brachet1851-264.png	Brachet1851	264	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA264	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA264&img=1&zoom=3&sig=ACfU3U32HS0nMio7mgkdOltEWyzgFUQYxA	Brachet1851-264.png	3251ccae0bdcf0f8e2179c19a48e1dc5ff95a8b0d2d2780c4317feef70febc31
experiments/book11_brachet_focus/Brachet1851-265.png	Brachet1851	265	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA265	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA265&img=1&zoom=3&sig=ACfU3U1KYrsR_c7Ir2zEBjbaiCtpAMZF7w	Brachet1851-265.png	79774e42eeb334fe7410ab38f5815013b9d00b5f35960c153e42c67c394bea9b
experiments/book11_brachet_focus/Brachet1851-266.png	Brachet1851	266	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA266	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA266&img=1&zoom=3&sig=ACfU3U2aU5X-TJ7f3A2ryQE-fWxx4bpnEg	Brachet1851-266.png	52bdc393a07ffde4a59ae9654071505c8139f21734d6b3ca39cbda73e2763948
experiments/book11_brachet_focus/Brachet1851-267.png	Brachet1851	267	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA267	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA267&img=1&zoom=3&sig=ACfU3U0AotPcMFWltokuqLy6aVov5qvwTw	Brachet1851-267.png	037123351c891698b1aa6bcd0822ecd95b559f14da220ceb76c6b8c6b27598a5
experiments/book11_brachet_focus/Brachet1851-268.png	Brachet1851	268	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA268	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA268&img=1&zoom=3&sig=ACfU3U2bCOpok0MOk5axCRIgn9Q-dxLWsA	Brachet1851-268.png	873acc0ac6c8e5f1de47c14a7d06180e2522b7aeb2e13b5efea77a7281a4ba1a
experiments/book11_brachet_focus/Brachet1851-269.png	Brachet1851	269	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA269	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA269&img=1&zoom=3&sig=ACfU3U3kKn0_whsL-ZQu0sTZFca46w47Bg	Brachet1851-269.png	3e3586b757eb4d8436684be77715a64b31615d575cbeae1039022cc806aa0ea3
experiments/book11_brachet_focus/Brachet1851-270.png	Brachet1851	270	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA270	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA270&img=1&zoom=3&sig=ACfU3U1L0XqD1Tznc1CZ5al_PytaAv9L0g	Brachet1851-270.png	6e50be752bc0c32072be6799ae75d275d499de16ab67c79201ce58ce82588683
experiments/book11_brachet_focus/Brachet1851-279.png	Brachet1851	279	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA279	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA279&img=1&zoom=3&sig=ACfU3U2-VNfVfl9vMLdfGSIbbBnM4dELKw	Brachet1851-279.png	e49b97638cc62bc96aaa74e86a42fb5ac803ab78b334a62f498dd9c0613a54b4
experiments/book11_brachet_focus/Brachet1851-280.png	Brachet1851	280	https://books.google.fr/books?id=b6NAAAAAcAAJ&pg=PA280	https://books.google.fr/books/content?id=b6NAAAAAcAAJ&hl=fr&pg=PA280&img=1&zoom=3&sig=ACfU3U3ANdqsFxODVA7yvhLBU_ajteU8zQ	Brachet1851-280.png	b28d3344b4b6e220ddbcf4c470a0987a805501257174fb055ac4525a2deeec6a
experiments/book11_brunswik/Brunswik-1.png	Brunswik	1	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA1	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA1&img=1&zoom=3&sig=ACfU3U1JrgWL91NbUhYRRneIuHl_XlGJ9A	Brunswik-1.png	016ad59b01cc16d2d383f834f6ccc5ff51851c3505b94a11ceb27d239ffc5efa
experiments/book11_brunswik/Brunswik-10.png	Brunswik	10	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA10	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA10&img=1&zoom=3&sig=ACfU3U3pl-yeuEool7h_JP3Y4VIcj4EXUg	Brunswik-10.png	b5de0dbcfb6aa4d77d4e1f1064187f1730eafeb3a0115777e980d4bc1a68b936
experiments/book11_brunswik/Brunswik-20.png	Brunswik	20	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA20	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA20&img=1&zoom=3&sig=ACfU3U1xjn4Fvy8M3pC_DAa13DXFcmOD0A	Brunswik-20.png	01f267104be093b99e570f002c8125f0171c3dd1c6e8ff8002870f58dcf2c3f2
experiments/book11_brunswik/Brunswik-30.png	Brunswik	30	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA30	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA30&img=1&zoom=3&sig=ACfU3U2o_4t1eJ_x94mSsiUprOAZEdOpmQ	Brunswik-30.png	b952b3acad78676cb2b3882531d5c3fda830678f321736c409ed21a0bb289178
experiments/book11_brunswik/Brunswik-37.png	Brunswik	37	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA37	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA37&img=1&zoom=3&sig=ACfU3U1N180BDGdwrweaJQeQKdDOkCgE7Q	Brunswik-37.png	10574cced79fc57e71a3b524ad6e8a26375364aa10e6ca6c13a9363a2c5125d6
experiments/book11_brunswik/Brunswik-69.png	Brunswik	69	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA69	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA69&img=1&zoom=3&sig=ACfU3U1w3sPkKQiEl2IpeGD5CgjbpNk8Jg	Brunswik-69.png	56421b252e2beee520a00a43e7e38032b7de6bb6b85ee5281025a5aac1c917b5
experiments/book11_brunswik/Brunswik-74.png	Brunswik	74	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA74	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA74&img=1&zoom=3&sig=ACfU3U0cUAvrMw65Wynob78KuQZiAqYKIQ	Brunswik-74.png	e1506a103c0e5c3e267401a2e8248803ac21d2521d97ab92c6317749fcad4d26
experiments/book11_brunswik/Brunswik-100.png	Brunswik	100	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA100	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA100&img=1&zoom=3&sig=ACfU3U1kXUN7Z4tf17_y0ZHPhX_t7lFi9w	Brunswik-100.png	c0bc1db5c646fd581f6fe69d6308471352ee62abd7cc1c56ab6d8ef75263681d
experiments/book11_brunswik_focus/Brunswik-24.png	Brunswik	24	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA24	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA24&img=1&zoom=3&sig=ACfU3U1oc3WdLshVHJoJ3z20dpsR8gbT1A	Brunswik-24.png	92881f36b192d091cc49b9e308d802e2841b645f072b1ed68454bf61cf3c3f5c
experiments/book11_brunswik_focus/Brunswik-25.png	Brunswik	25	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA25	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA25&img=1&zoom=3&sig=ACfU3U17ANPjJ5PLT2cQjXek5UL3J1I1Ag	Brunswik-25.png	be5b1734ff9398ff3e63ba02f5e2362e63db450a5ed9dde0f316fb8abc2635a6
experiments/book11_brunswik_focus/Brunswik-26.png	Brunswik	26	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA26	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA26&img=1&zoom=3&sig=ACfU3U1FlDBQNCwwXNuAUVGr-ZasDGmz3g	Brunswik-26.png	cc6731715e13aeb987f08ec1670a04f4aa9f567b386ef239f2301863f996e5c6
experiments/book11_brunswik_focus/Brunswik-27.png	Brunswik	27	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA27	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA27&img=1&zoom=3&sig=ACfU3U11R1TNAKCfp85N6V0gMZ1pb6CWFg	Brunswik-27.png	5727999a9c3071c11054d5270b6d756a3df6ca9161d40c0df2b87edb6b7394c3
experiments/book11_brunswik_focus/Brunswik-28.png	Brunswik	28	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA28	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA28&img=1&zoom=3&sig=ACfU3U2AC5yrJ5_gg6l2Y08pMk_ZO7O0Dg	Brunswik-28.png	e4d867ff47238dad3b135dff92bc18d6b1fefb8be63f81431ee3c6350d2891bd
experiments/book11_brunswik_focus/Brunswik-29.png	Brunswik	29	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA29	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA29&img=1&zoom=3&sig=ACfU3U1npWVf10EBV8ituCdbdKo4TaKwNw	Brunswik-29.png	55a8c6094d6f2a1e64be79b3eec047d63f9217952bc350fbe91bc6ee4bef1bd2
experiments/book11_brunswik_focus/Brunswik-91.png	Brunswik	91	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA91	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA91&img=1&zoom=3&sig=ACfU3U2QrJD9Vm8F4rlpbWZQBbne9ivvUg	Brunswik-91.png	96bda0af1cec5e227085ab9120724dff6168cad6855872f3e074a9a68734f958
experiments/book11_brunswik_focus/Brunswik-92.png	Brunswik	92	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA92	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA92&img=1&zoom=3&sig=ACfU3U3EHobdud8fSUURSDxQCeOITqE9Hw	Brunswik-92.png	39ce6db9afd4ed1c67504ae7f11e66a41f9e3eff26330b6689b27829f3fb9433
experiments/book11_brunswik_focus/Brunswik-93.png	Brunswik	93	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA93	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA93&img=1&zoom=3&sig=ACfU3U0Cccc3aX0yaev__h-bvjOMrNK1ZQ	Brunswik-93.png	d0767a46620386daa78629c18dd943cf8e19ae7f9af94126f3afa595a9066a8a
experiments/book11_brunswik_focus/Brunswik-94.png	Brunswik	94	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA94	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA94&img=1&zoom=3&sig=ACfU3U12brNoFy8cdIZaq6Sx542_joLYyw	Brunswik-94.png	7dd3742823a2f19b65579a28cd0737390081f4472455dffb1fd386a3b95617c5
experiments/book11_brunswik_focus/Brunswik-52.png	Brunswik	52	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA52	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA52&img=1&zoom=3&sig=ACfU3U2u1FgtPpbs7XFeyDBeQ95XRgg9bw	Brunswik-52.png	c0686206ccea2632532dbca12dc40a62246b04b661771edb4a05ad10f264229f
experiments/book11_brunswik_focus/Brunswik-53.png	Brunswik	53	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA53	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA53&img=1&zoom=3&sig=ACfU3U07g8V5AqZTVzvjr4amqP3PbYVJPQ	Brunswik-53.png	d9a4dddec3ea03512138a2e241cfafe64951e482a3feabf02e90d2816f5d6c61
experiments/book11_brunswik_focus/Brunswik-83.png	Brunswik	83	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA83	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA83&img=1&zoom=3&sig=ACfU3U2q-NOLbnOpfhrPGYrJhz3Ony6s3Q	Brunswik-83.png	37f8a52654d06aebdbf8fbdb0cb5ea7559911481db409398edd655056e8b64ea
experiments/book11_brunswik_focus/Brunswik-84.png	Brunswik	84	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA84	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA84&img=1&zoom=3&sig=ACfU3U29y9Pkw3J1vCyP1B7VNLiyHmCTYw	Brunswik-84.png	40b2318e680a36a76256cc30ffc9d3a6de5706c2c69104b61bda6adaab540b13
experiments/book11_brunswik_focus/Brunswik-86.png	Brunswik	86	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA86	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA86&img=1&zoom=3&sig=ACfU3U22_zoVZBpFaFdAo7mJD87AsE5cfw	Brunswik-86.png	1ab114a7a438233e8cd5abf8fe4c272ad56b7ba3b46591de26ea5b10be2a2545
experiments/book11_brunswik_focus/Brunswik-87.png	Brunswik	87	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA87	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA87&img=1&zoom=3&sig=ACfU3U0CgAOR0u5HN_9zykr62Sqc1pcV2A	Brunswik-87.png	150b42670d263c3e153aa345df68a5b83193eb5950049dcdf24bdb3a0aff410b
experiments/book11_brunswik_rules/Brunswik-3.png	Brunswik	3	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA3	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA3&img=1&zoom=3&sig=ACfU3U3Ue_NDsdkOX1n3BGX_Fj1btRBpsw	Brunswik-3.png	d473513f25090c5e7c3fd8ee42d6b5433b88059aaed44a25e9d195b95e2fdfc1
experiments/book11_brunswik_rules/Brunswik-4.png	Brunswik	4	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA4	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA4&img=1&zoom=3&sig=ACfU3U0aXreRLmFuelScL1Pxi8lZ12udEg	Brunswik-4.png	9585a1a59ab78a6c2c010b4924c674a771ec1d0e77e65fafccfd0b55ca65c823
experiments/book11_brunswik_rules/Brunswik-5.png	Brunswik	5	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA5	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA5&img=1&zoom=3&sig=ACfU3U3_kOKElkKg54xHzoib_2g1jOCkLw	Brunswik-5.png	44ff9b5970d5860ef26012fa8241ef4587093cc27382fe882ca3d4b05812555a
experiments/book11_brunswik_rules/Brunswik-6.png	Brunswik	6	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA6	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA6&img=1&zoom=3&sig=ACfU3U2Dswr_V_c-jyvmmm2ewbAGR9Gc7g	Brunswik-6.png	7fdcf11dc21aa67508caa3f180224e9e1607a8a69b52514b37cdafd795f06ea1
experiments/book11_brunswik_rules/Brunswik-7.png	Brunswik	7	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA7	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA7&img=1&zoom=3&sig=ACfU3U1THcVj704DlHrS6FTfPS1I6wEPWg	Brunswik-7.png	04556147f7d5e825fa59bcdd5f0eabe995733dbecb73f0fb0c2a9f187c3e2c29
experiments/book11_brunswik_rules/Brunswik-8.png	Brunswik	8	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA8	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA8&img=1&zoom=3&sig=ACfU3U2huePKYY8JRossmG4ylhLPK-qR2g	Brunswik-8.png	25343b1a0864189b94e5c2cb3174bd51752b6ba5ea2aa7e64bc1038998e1a7fd
experiments/book11_brunswik_rules/Brunswik-9.png	Brunswik	9	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA9	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA9&img=1&zoom=3&sig=ACfU3U2ahUc38adqNf9IDxb3A2V3swuSXQ	Brunswik-9.png	c991816695210b757c016d41fca621328b7e0fc12fb80b4375716414f159f3a9
experiments/book11_brunswik_rules/Brunswik-11.png	Brunswik	11	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA11	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA11&img=1&zoom=3&sig=ACfU3U2axShH2GXQTK44X2BRl_1p-WfV2A	Brunswik-11.png	85034dea32afa667a7bf1b636ae77d230083bb851880af77d465b3b05c008be7
experiments/book11_brunswik_rules/Brunswik-12.png	Brunswik	12	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA12	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA12&img=1&zoom=3&sig=ACfU3U2M10pXzAYTltnrQ131y2sYQN6QUA	Brunswik-12.png	66f33f36f00822dcabf2258cb3e91811cedcacfaf7a699b927f01d878c87b18d
experiments/book11_brunswik_rules/Brunswik-13.png	Brunswik	13	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA13	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA13&img=1&zoom=3&sig=ACfU3U165M1tXGbufnA4SboYKDBvV5UcpQ	Brunswik-13.png	23140087fe7f0a007aad79b5b47a3a2002975bf0a33904d1beb5a7139e4d47d9
experiments/book11_brunswik_rules/Brunswik-14.png	Brunswik	14	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA14	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA14&img=1&zoom=3&sig=ACfU3U1GDiULUmQ3fq76AXgKedt6qhy7Ew	Brunswik-14.png	2512979f79c05b40179aec55aaac43ce1ac60b7693edcde31f2f8b5dc935ecd1
experiments/book11_brunswik_rules/Brunswik-15.png	Brunswik	15	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA15	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA15&img=1&zoom=3&sig=ACfU3U0mCLoVO79eU4w3_49eXFaH056sKQ	Brunswik-15.png	0ea4d93ffdee5f164cefc27a57f8b0f3b505aecbe9378489eda29931901ef667
experiments/book11_brunswik_rules/Brunswik-16.png	Brunswik	16	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA16	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA16&img=1&zoom=3&sig=ACfU3U04cPj3cTGab1SKrz-VgxbHJ9yQeg	Brunswik-16.png	aa1e88a84993546fc0e2b75b1fd2a5d5a578cdbc5475e6a252b3e4b30ba1cc8e
experiments/book11_brunswik_rules/Brunswik-85.png	Brunswik	85	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA85	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA85&img=1&zoom=3&sig=ACfU3U0Mk-CmYFVacASgSqpBVAYLwnqSMg	Brunswik-85.png	da5b2f2b0fd09490e9096d7d9b74103381be45ac9022870742095640503a94fc
experiments/book11_brunswik_rules/Brunswik-90.png	Brunswik	90	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA90	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA90&img=1&zoom=3&sig=ACfU3U1bmVi1H0UltOLzGYnM3p2Ma0Vvbg	Brunswik-90.png	37d226cf1a4a2c281e6eb38c55c4a33e090bf383ea1ba0d2c5574d12ac9a7b42
experiments/book11_brunswik_rules/Brunswik-95.png	Brunswik	95	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA95	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA95&img=1&zoom=3&sig=ACfU3U0AVBFht-IN9QIsWZDw1E6WA7ni4Q	Brunswik-95.png	7cb43938fb455569d4bfe6c91cfd615435eeb0d71aa4c8881f4ba53d72feda60
experiments/book11_brunswik_rules/Brunswik-101.png	Brunswik	101	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA101	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA101&img=1&zoom=3&sig=ACfU3U1jeSD_8k6pC27gbt8MXGjdltUW2Q	Brunswik-101.png	64ad8f8a896e1d8dbfc07a1f3c3fb1678278a697bec3cf03e2491c113505635c
experiments/book11_brunswik_rules/Brunswik-102.png	Brunswik	102	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA102	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA102&img=1&zoom=3&sig=ACfU3U2JPJCXIYo4CdZGrTq1qdXgFzyYSw	Brunswik-102.png	949baa712ee2550c33b0d5b7cdc68b7b8c6f264abf14ac723300a1870ab0c3b2
experiments/book11_brunswik_rules/Brunswik-103.png	Brunswik	103	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA103	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA103&img=1&zoom=3&sig=ACfU3U0EL-u7SpxvQOcmfxXD_5nF9RCDxA	Brunswik-103.png	73167db29e7a60a8a0eaf613a36b051fb73f357b9a83d87c92bd0620f14aa9ca
experiments/book11_brunswik_rules/Brunswik-104.png	Brunswik	104	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA104	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA104&img=1&zoom=3&sig=ACfU3U0mXLqw72rb0XQhsF0EKj7OxfzfFQ	Brunswik-104.png	8538b87b683c5ec797483ee6e7f409163d3e5002048f39e8577dceada430a7e7
experiments/book11_brunswik_rules/Brunswik-105.png	Brunswik	105	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA105	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA105&img=1&zoom=3&sig=ACfU3U0I4LVuSy_eV-yexZ2tNAxM9isqZA	Brunswik-105.png	f73f35cb77699b8f012b094a40d914ca2f841a23b7bd981b4da134795aa2eb12
experiments/book11_brunswik_rules/Brunswik-106.png	Brunswik	106	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA106	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA106&img=1&zoom=3&sig=ACfU3U2WZBTgCqAXAx3nHcMj-b-moeJBOw	Brunswik-106.png	c1cfc53c324d5ae61b91d07806b43d23cbed3efb76817351bcbf1b6f3e27a9c9
experiments/book11_brunswik_rules/Brunswik-107.png	Brunswik	107	https://books.google.fr/books?id=TzpWAAAAcAAJ&pg=PA107	https://books.google.fr/books/content?id=TzpWAAAAcAAJ&hl=fr&pg=PA107&img=1&zoom=3&sig=ACfU3U2mj_UD6iifaNwt-6XiEFk_LgT_Xg	Brunswik-107.png	b93460ca82c58e602643fe2705bef4ea74997a808d7cf25d67a2ba5b45c05b71

```
