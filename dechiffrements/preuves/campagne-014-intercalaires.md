# Campagne 014 — intercalaires AIM et contrôle des régimes
27 novembre 2026. Reprise partielle après 8d4c47648e0ee3037ce57b80ee5227fbcc0e22c3. Aucun changement de catalogue, aucune campagne 015.

## Sources et résultats

Quatre fac-similés effectivement relus dans /download/Figaro/01_Cryptogrammes/1882 : 18820120-AIM.jpg, 18820125-AIM.jpg, 18820210-AIM.jpg, 18820216-AIM.jpg. Empreintes historiques préexistantes, non recalculées lors de cette reprise : 20 janvier a4b1e8c72d13b9c390c835a4b09a44b82fc83604c5bf8c5a5aaf6f429aa2f717 ; 10 février 5ad8cc5c5feacb4adff1f8168d1a014a8e547f251adcb1646083a050c443ed6b ; 16 février fbe585fb9adc406ca8e273c344e145fe464b30db16b70cc896dba53d2c1b966d. 25 janvier : empreinte non récupérée dans cette passe. Conserver 448?14 le 20 janvier, 436a? le 10 février et 329,25 le 16 février : pas de restauration arbitraire des séparateurs ou du rang.

Nouvelle observation structurelle, sans utilisation du mot clair : chacune des 24 lettres isolées se trouve entre deux coordonnées et chacune des 24 frontières de ce type contient exactement une lettre. 36 occurrences numériques, 51 frontières internes après retrait des intercalaires. Répartition :

| Date | Coordonnées | Frontières internes | Frontières N-N | Lettres sur N-N |
|---|---:|---:|---:|---:|
| 20/01 | 8 | 13 | 4 | 4 |
| 25/01 | 9 | 12 | 6 | 6 |
| 10/02 | 7 | 14 | 3 | 3 |
| 16/02 | 12 | 12 | 11 | 11 |

Contradiction d'une affectation fixe de la lettre à la coordonnée suivante : 163a17 précédé de r puis m le même jour ; 448.14 précédé de d ou r selon la date. 448.14 suivi de b ou m. Cela ne réfute pas un code dépendant du contexte, ni une fonction grammaticale. La segmentation N-I-N est un mécanisme partiel de format, non une nouvelle clé sémantique. Les lettres ne doivent pas être supprimées des transcriptions diplomatiques ; une lecture conditionnelle peut les traiter comme intercalaires sans valeur lexicale prouvée.

Nul conditionnel indépendant : placements uniformes aux frontières internes, nombres de lettres fixés par annonce. Probabilité descriptive 1/2885762880. Alternative : rotation circulaire commune des quatre masques d'intercalaires, conservant tailles, regroupements et un décalage partagé entre dates ; 1/1092 rotations atteint 24, p=0.0009157509157509158. Ce second benchmark n'implique pas que les correspondants sont indépendants. Hypothèse dégagée après relecture, choix des dates rétrospectif, pas de correction globale des comparaisons de la campagne ; aucune inférence prospective ni preuve de lettres sémantiquement muettes.

Deux contrôles rétrospectifs tirés des transcriptions précédemment conservées (31/12/1881 et 07/01/1882, non revus physiquement lors de cette passe) : 5 et 4 frontières N-N sans intercalaire, donc réfutation d'une règle universelle imposant une lettre entre deux coordonnées AIM. Ne pas généraliser à toute la correspondance. Les deux régimes sont attestés dans les transcriptions, non deux clés indépendantes.

Trois nouvelles pages matériellement lues, générées en 1800 pixels à partir du Landais local (PDF page imprimée +14) : experiments/landais14_rules_pages/42.png, 43.png, 319.png. Colonnes cibles transcrites entièrement (36, 36, 33 débuts de vedettes, sous réserve de relecture des formes hors rangs cibles). 42.14 Attendre ; 43a18 Aujourd'hui ; 319a14 Jusque ou Jusques. Correspondent au clair déjà publié du 25 janvier ; zéro prédiction indépendante. Génération supplémentaire initiée pour 565,380,442,436,258,437,373,163,448,406,411,353,401,535,15,534,329 ; terminaison et contenu non vérifiés, ne pas les compter comme vues examinées.

## Documentaire

Duckett tome II Ame-Apo 1832 : nouvelle route https://play.google.com/store/books/details/Dictionnaire_de_la_conversation_et_de_la_lecture?id=SyVCAAAAcAAJ donne notice 492 pages et ebook gratuit. Même identifiant Google Books, non nouvel exemplaire. https://books.google.com/books?id=SyVCAAAAcAAJ&pg=PA237 non accessible depuis le navigateur de recherche ; aucune comparaison de ligne nouvelle. La collection Illinois indique une couverture 1870–1942 (https://www.library.illinois.edu/hpnl/newspapers/results_full.php?bib_id=602), sans accès vérifié au fac-similé recherché. RetroNews présente Le Figaro, mais aucune page du 30 mai 1875 effectivement obtenue. Aucune exclusion générale.

Swift : notice BnF https://catalogue.bnf.fr/ark:/12148/cb34643872k décrit un fac-similé Ruyant 1979 de l'édition T. Lefèvre et E. Guérin 1887, [24] pages et [10] feuillets de planches, 25 cm. Ce témoin bibliographique confirme la plausibilité d'un format bref, pas sa mise en vente avant le 24 avril 1887 et pas l'exemplaire annoté. Aucune page nouvelle inspectée ni marque extraite.

## Blocage et reprise

Le tunnel CoS a cessé de répondre après la lecture des quatre annonces et des trois pages Landais ; plusieurs appels ultérieurs (lecture, commande, update_plan) ont échoué avec NOT_FOUND : Tunnel-client did not poll. Aucun worker relancé. Les deux expériences ci-dessous ont été exécutées dans le conteneur de secours, pas sur Termux. Impossible de mettre à jour ETAT.md, coord.py, le manifeste local et la mémoire Codex par le tunnel ; ne pas marquer les objectifs ouverts comme terminés. Le plan affiché a été mis à jour avec succès jusqu'à la deuxième étape en cours ; les tentatives suivantes ont échoué. Vérifier la génération des pages, récupérer les fichiers et leurs empreintes dès que le tunnel est disponible. Ne pas refaire les tests déjà conservés. Le catalogue reste inchangé à 295 confirmations ; vérificateurs non relancés. V-EXTERNAL, LC15-SEG, CROSS13 et toutes les campagnes antérieures préservés.

Bilan : 2 tests structurels exécutés, 4 fac-similés relus, 3 nouvelles pages matériellement lues, 24 occurrences d'intercalaires, 9 frontières négatives sur 2 transcriptions antérieures, 3 concordances lexicales historiques, 1 mécanisme de segmentation partiel, 0 validation indépendante, 0 nouvelle clé, 0 annonce nouvellement résolue. Duckett, Swift et Ar H restent ouverts, aucune nouvelle comparaison matérielle Duckett/Swift et aucun nouveau test Ar H. Les résultats ne justifient pas de clôture scientifique de la campagne.

## Script exécuté : landais14_intercalaires.py

~~~python
"""Retrospective structural test, four original Figaro crops read 2026-11-27.
Spacing normalized only; ? means illegible or missing separator, comma retained.
No decoded words used in the test. Conditional null is a descriptive benchmark.
"""
import collections, fractions, hashlib, json, math, re
ADS = {
 '18820120':'258a17 pas 102.2 x 437.6 serai 565.21 d 373.3 r 163a17 et 448?14 m 163a17 faites votre possible',
 '18820125':'Moi 42.14 t 43a18 de 173.6 r 163a17 m 319a14 d 448.14 b 565a15 si avez 380.5 x 442.12',
 '18820210':'Ma 411a6 m 436a? tâchez de 565a15 r 448.14 m 282a8 Je vs 10.18 ne 406a9 qu’à vs',
 '18820216':'vs 406a7 b 411a6 m 353.12 b 401a19 d 535a24 m 575a4 b 15a28 x 61.21 r 534.23 p 50a5 m 329,25 b 400.10',
}
# Complete headword-start lists, newly transcribed from p42,43,319 images.
COLS = {
 '42.': 'Attacher|Attaquable|Attaquant|Attaque|Attaquer|Attarder|Atteindre|Atteinte|Attelage|Atteler|Attelle|Attenant (adj.)|Attenant (adv.)|Attendre|Attendrir|Attendrissant|Attendrissement|Attendu|Attentat|Attentatoire|Attente|Attenter|Attentif|Attention|Attentionné|Attentivement|Atténuant|Atténuation|Atténuer|Atterrage|Atterrer|Atterrir|Atterrissage|Atterrissement|Attestation|Attester',
 '43a': 'Audition|Auditoire|Auffe|Auge|Augée|Auger|Auget|Augment|Augmentatif|Augmentation|Augmenter|Augural|Augure|Augurer|Auguste|Augustin|Augustin (Saint-)|Aujourd’hui|Aulique|Aumailles|Aumée|Aumône|Aumôner|Aumônerie|Aumônier|Aumônière|Aumusse ou Aumuce|Aunage|Aunaie|Aune (arbre)|Aune (mesure)|Aunée (plante)|Aunée (mesurage)|Auner|Aunette|Auneur',
 '319a': 'Jureur|Juridiction|Juridictionnel|Juridique|Juridi­quement|Jurisconsulte|Jurisprudence|Juriste|Juron|Jury|Jus|Jusant|Jusée|Jusque ou Jusques|Jusquiame|Jussion|Justaucorps|Juste|Justement|Justesse|Justice|Justiciable|Justicier (nom)|Justicier (verbe)|Justifiable|Justifiant|Justificatif|Justification|Justifier|Juteux|Juvénil|Juxtaposer (se)|Juxtaposition',
}
COLS = {k:v.replace('\u00ad','').split('|') for k,v in COLS.items()}
def kind(t):
 return 'N' if re.fullmatch(r'\d+[.a?,][\d?]+',t) else 'I' if len(t)==1 else 'W'
rows={}; masks={}; nxt=collections.defaultdict(list); prv=collections.defaultdict(list)
for date,s in ADS.items():
 t=s.split(); k=list(map(kind,t)); base=[a for a in k if a!='I']; g=len(base)-1
 eligible=sum(a==b=='N' for a,b in zip(base,base[1:])); L=k.count('I')
 edges=[]
 for i,a in enumerate(k):
  if a=='I':
   assert 0<i<len(t)-1
   edges.append([t[i-1],t[i],t[i+1]])
   nxt[t[i+1]].append([date,t[i]]); prv[t[i-1]].append([date,t[i]])
 hits=sum(kind(a)==kind(b)=='N' for a,_,b in edges)
 target=[a==b=='N' for a,b in zip(base,base[1:])]
 observed=[False]*g
 j=-1
 for a in k:
  if a=='I': observed[j]=True
  else: j+=1
 masks[date]=(target,observed)
 p=fractions.Fraction(math.comb(eligible,L),math.comb(g,L)) if eligible>=L else fractions.Fraction(0)
 rows[date]={'coordinates':k.count('N'),'letters':L,'all_gaps':g,'NN_gaps':eligible,'NN_hits':hits,'edges':edges,'conditional_uniform_gap_p':str(p)}
assert all(r['letters']==r['NN_gaps']==r['NN_hits'] for r in rows.values())
p=math.prod(fractions.Fraction(r['conditional_uniform_gap_p']) for r in rows.values())
# One shared cyclic shift across messages preserves within-message clustering
# and links the randomization of the four dates, rather than assuming independent shifts.
period=math.lcm(*(len(t) for t,_ in masks.values()))
def score(shift):
 return sum(sum(t[i] and o[(i-shift)%len(t)] for i in range(len(t))) for t,o in masks.values())
obs=score(0); exceed=sum(score(k)>=obs for k in range(period))
out={'rows':rows,'shared_rotation_null':{'period':period,'observed':obs,'exceedances':exceed,'p':exceed/period},'total_coordinates':sum(r['coordinates'] for r in rows.values()),'total_letters':sum(r['letters'] for r in rows.values()),'joint_conditional_p_assuming_independent_placements':str(p),'joint_conditional_p_float':float(p),'variable_before_same_coordinate':{k:v for k,v in nxt.items() if len({x[1] for x in v})>1},'variable_after_same_coordinate':{k:v for k,v in prv.items() if len({x[1] for x in v})>1},'columns':COLS,'ranks':{k+str(i):COLS[k][i-1] for k,i in [('42.',14),('43a',18),('319a',14)]},'limits':'Retrospective selection; all same correspondence; conditional null not global evidence or independent validation. No semantic null-letter conclusion. No independent new plaintext. Full columns manually transcribed; source crops on disconnected phone; non-target headwords may require review.'}
print(json.dumps(out,ensure_ascii=False,indent=2))
~~~

## Script exécuté : landais14_regimes.py

~~~python
"""Counterexamples to universal insertion. These controls are old transcriptions,
not newly inspected facsimiles. Same correspondence, retrospective comparison.
"""
import contextlib, io, json, re
with contextlib.redirect_stdout(io.StringIO()):
 from landais14_intercalaires import ADS, kind
CONTROLS={
 '18811231':'Reçu 328a23 166.9 tous 10.18 compte bien 523.14 575a4 177a4 184a18 282a8',
 '18820107':'Merci de tout ce que vs avez fait pr moi 575a4 15.28 de tout 114a27 406a9 à vs 46.7 66a2 tâcherai de vous 419.5 543a1 souhaite pas de 98?9',
}
# In January 7, standalone French preposition à is not an intercalaire.
def tag(t):
 return 'W' if t=='à' else kind(t)
def counts(s):
 k=list(map(tag,s.split())); b=[a for a in k if a!='I'];gaps=sum(a==b=='N' for a,b in zip(b,b[1:]));hits=sum(a=='I' and 0<i<len(k)-1 and k[i-1]==k[i+1]=='N' for i,a in enumerate(k));return {'NN_gaps':gaps,'NN_with_letter':hits}
rows={d:counts(s) for d,s in {**CONTROLS,**ADS}.items()}
assert all(rows[d]['NN_with_letter']==0 and rows[d]['NN_gaps']>0 for d in CONTROLS)
assert all(rows[d]['NN_with_letter']==rows[d]['NN_gaps'] for d in ADS)
print(json.dumps({'rows':rows,'control_transcriptions':CONTROLS,'control_gaps':sum(rows[d]['NN_gaps'] for d in CONTROLS),'result':'Universal mandatory letter between coordinates contradicted; local regime on four dates, not a proof of semantic nulls.','limitations':'Controls inherited from previous reports, not newly inspected. Selected retrospectively. Same correspondence; no independent validation.'},ensure_ascii=False,indent=2))
~~~

## Résultats machine : extrait JSON

~~~json
{"total_coordinates":36,"total_letters":24,"shared_rotation_null":{"period":1092,"observed":24,"exceedances":1,"p":0.0009157509157509158},"joint_conditional_p_assuming_independent_placements":"1/2885762880","joint_conditional_p_float":3.4652881805728957e-10,"ranks":{"42.14":"Attendre","43a18":"Aujourd’hui","319a14":"Jusque ou Jusques"},"regimes":{"18811231":{"NN_gaps":5,"NN_with_letter":0},"18820107":{"NN_gaps":4,"NN_with_letter":0},"18820120":{"NN_gaps":4,"NN_with_letter":4},"18820125":{"NN_gaps":6,"NN_with_letter":6},"18820210":{"NN_gaps":3,"NN_with_letter":3},"18820216":{"NN_gaps":11,"NN_with_letter":11}}}
~~~

Reproduction : copier les deux blocs Python dans des fichiers portant les noms ci-dessus, puis python landais14_intercalaires.py > landais14_intercalaires.json et python landais14_regimes.py > landais14_regimes.json. Empreintes SHA-256 des fichiers réellement exécutés et des sorties intégrales de secours :

- 811d7e4470dc450dd974d9a8d7fe16b27afb03b58f3fc899bc486a779eda6fcd landais14_intercalaires.py
- d54016bcd78b4a6021d6107d57ad0bbc450560b7d9021981c8d5c1f37382e8f1 landais14_regimes.py
- d4421d1cc8852c7797672570438f55479b294850065d39fdaab5002fba95b96f landais14_intercalaires.json
- fa239008f11f176fc1c4daeeb41fd54db9e074b47aad4c542d275cde873d482e landais14_regimes.json
