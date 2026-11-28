# MIX25j — robustesse de l'exclusion Landais : décalages par annonce et un code erroné

28 novembre 2026. Calculs distants en JavaScript; aucun test Python Android, aucun nouveau notebook. Prolongement des preuves cc8d106e6e4fad985624a4bea07dffbe7ac098ef (index figé, blob 4f3db0550816211f8a4b2a16444ab7ee8c5e7d6a) et cc2c45a26a0550af19775c84f11428dfdc1bbffa (radix libre commun). Transcriptions: 4ba28c489e286370ec9f8f57af70a85100faa115, blob 86aabcd2ffc6426b32cdea2457c671504b1e09e8, campagne-025-compilation-serie38.md lignes 671–709. 1345 coordonnées, 6 annonces, 65 occurrences, 56 distincts. Aucune nouvelle inspection de fac-similés.

## Décalage indépendant par date

x=C_i+Bq+r, coordonnées prises dans l'index physique PARTIEL, même B entier positif pour toutes les annonces, C_i libre. Pour chaque annonce, avec P=max(q)-min(q), R=max(r)-min(r), span S, on doit avoir B>=ceil((S-R)/P) si S>R et P>0. Pour tout écart d>R, B<=d+R. Intersection des bornes de chaque annonce; pour chaque B, calcul des valeurs physiques et de tous les offsets alignant le premier code, test des autres. Une seule annonce sans solution suffit à exclure cette base. Les collisions de coordonnées sont autorisées.

| Disposition | Inversée | B min | B max | Bases | Maximum d'annonces intégralement couvertes à une même base |
|---|---|---:|---:|---:|---:|
|page_rank|non|62|76|15|0|
|page_rank|oui|927|1131|205|0|
|pagecolumn_rank|non|31|76|46|0|
|pagecolumn_rank|oui|912|2267|1356|1|
|page_rankcolumn|non|62|223|162|0|
|page_rankcolumn|oui|464|1131|668|1|

Les 6 puis 2 bases couvrant une annonce dans les deux lignes à maximum 1 concernent uniquement le 24 octobre. Ceci n'est pas une preuve de couverture d'une annonce sur son propre intervalle de bases: le tableau utilise l'intervalle commun nécessaire à la couverture de toutes.

Les codes répétés induisent les arêtes 29/09–30/09 (3686), 29/09–18/10 (3686), 29/09–23/10 (24146), 29/09–24/10 (2428), 30/09–18/10 (2527,3686,23267), 30/09–23/10 (5141), 13/10–18/10 (36427). Sept valeurs interdates, sept arêtes, graphe connexe. Si une valeur répétée doit représenter *la même valeur physique Bq+r* aux deux dates, alors C_i=C_j sur chaque arête, donc tous les offsets sont égaux. Cette implication est conditionnelle à un codebook stable; une simple répétition graphique (même J'23267) ne prouve pas cette hypothèse. L'exclusion ci-dessus ne l'impose pas.

## Une erreur de code distinct tolérée, annonce du 18 octobre

Les 16 nombres distincts sont 1569,2527,3686,4452,5240,8216,10135,15357,15581,16674,17240,20048,23267,26589,34069,36427. On autorise au moins 15/16 couvertures, B et C libres pour cette seule annonce.

Pour chaque suppression possible d'un code, calculer les bornes précédentes sur les 15 restants. Tout modèle couvrant au moins 15 appartient à au moins un intervalle admissible; balayer l'enveloppe (min des minima, max des maxima) de ces intervalles est un sur-ensemble sûr. Si une borne supérieure est infinie, renvoyer inconclusive, jamais impossible. Pour chaque B, parmi les deux paires disjointes (a0,a1) et (a2,a3), au moins une est entièrement présente dans toute solution avec au plus une omission. Énumérer tous les offsets qui alignent une de ces paires avec les valeurs physiques, puis compter les 16 codes. Ce filtrage est exhaustif pour l'objectif >=15, pas pour un maximum inférieur. Les maxima partiels ci-dessous ne sont pas des maxima globaux.

| Disposition | Inversée | B min | B max | Bases | Offsets ancrés testés (somme par B) | Max vu | >=15 |
|---|---|---:|---:|---:|---:|---:|---|
|page_rank|non|58|603|546|9576|4|non|
|page_rank|oui|864|1331|468|41276|6|non|
|pagecolumn_rank|non|29|603|575|9090|4|non|
|pagecolumn_rank|oui|848|2448|1601|89678|6|non|
|page_rankcolumn|non|58|640|583|12501|5|non|
|page_rankcolumn|oui|432|1331|900|73732|7|non|

Tous les intervalles sont finis, tous les B ont été parcourus. Le rejet demeure donc valide même si un des 16 codes distincts est une erreur et doit être ignoré. Une erreur affectant plusieurs valeurs, d'autres encodages, d'autres répertoires, coordonnées manquantes, une base différente à l'intérieur d'une annonce ou plusieurs omissions ne sont pas couverts.

Contrôles: 1890 cas de triples couverts sur quatre codes, index synthétique (sous-ensembles 3×2), comparés à un oracle exhaustif indépendant; 0 divergence, 0 cas non borné. Six contrôles positifs physiques avec 6 codes générés à B=137,C=12345 plus un code perturbé (supérieur au maximum de la série générée), tous retrouvent au moins 6/7; des témoins différents du générateur sont autorisés et ne prouvent pas l'unicité. Aucun critère lexical. Ces chiffres ne constituent pas une p-valeur.

## Code de reproduction

Entrées: coordonnées de l'annexe cc8d106, transformées en (p,r), (2p+c,r), (p,2r+c) et inverses (c=0 pour point, 1 pour a); groupes triés et dédupliqués des six transcriptions. La fonction scan reproduit le tableau 1; robustFit(groups[3],rows,1) le tableau 2. Domaines historiques entiers de petite taille, fonctions internes, pas d'API générique non validée. Les bornes de scan sont équivalentes à celles du calcul exécuté; l'assemblage ci-dessous n'a pas été relancé comme fichier autonome.

```js
function envelope(xs,rows,miss=0){
 const a=[...new Set(xs)].sort((a,b)=>a-b);
 if(![0,1].includes(miss)||a.length<3+miss)throw Error("unsupported domain");
 const q=rows.map(r=>r[0]),r=rows.map(r=>r[1]),P=Math.max(...q)-Math.min(...q),R=Math.max(...r)-Math.min(...r);
 function bounds(s){
  const S=s.at(-1)-s[0];
  if(S<=R)return {lo:1,hi:Infinity};
  if(!P)return {lo:1,hi:0};
  let hi=Infinity;
  for(let i=0;i<s.length;i++)for(let j=i+1;j<s.length;j++)if(s[j]-s[i]>R)hi=Math.min(hi,s[j]-s[i]+R);
  return {lo:Math.max(1,Math.ceil((S-R)/P)),hi};
 }
 const bs=miss?a.map((_,i)=>bounds(a.filter((_,j)=>i!==j))):[bounds(a)];
 const feasible=bs.filter(b=>b.lo<=b.hi);
 if(!feasible.length)return {lo:1,hi:0,a};
 return {lo:Math.min(...feasible.map(b=>b.lo)),hi:Math.max(...feasible.map(b=>b.hi)),a};
}
function robustFit(xs,rows,miss=0,cap=10000){
 const {a,lo,hi}=envelope(xs,rows,miss);
 if(!Number.isFinite(hi))return {status:"inconclusive_unbounded",lo};
 let tested=0,anchors=0,maxSeen=0;
 for(let B=lo;B<=hi;B++){
  if(tested>=cap)return {status:"truncated",lo,hi,tested,anchors,maxSeen};
  tested++;
  const values=[...new Set(rows.map(([q,r])=>B*q+r))],set=new Set(values),seen=new Set();
  for(let i=0;i<=2*miss;i+=2)for(const v of values){
   const C=a[i]-v;
   if(!set.has(a[i+1]-C)||seen.has(C))continue;
   seen.add(C);anchors++;
   const matched=a.filter(x=>set.has(x-C));
   maxSeen=Math.max(maxSeen,matched.length);
   if(matched.length>=a.length-miss)return {status:"compatible",lo,hi,tested,anchors,B,C,matched};
  }
 }
 return {status:"impossible",lo,hi,tested,anchors,maxSeen};
}
function scan(groups,rows,cap=10000){
 const q=rows.map(r=>r[0]),r=rows.map(r=>r[1]),P=Math.max(...q)-Math.min(...q),R=Math.max(...r)-Math.min(...r);
 const bs=groups.map(xs=>envelope(xs,rows,0));
 const lo=Math.max(...bs.map(x=>x.lo)),hi=Math.min(...bs.map(x=>x.hi));
 if(!Number.isFinite(hi))return {status:"unbounded",P,R,lo};
 if(hi-lo+1>cap)return {status:"truncated",P,R,lo,hi};
 let feasible=groups.map(()=>0),maxTogether=0,common=[],hist=Array(groups.length+1).fill(0);
 for(let B=lo;B<=hi;B++){
  const values=[...new Set(rows.map(([q,r])=>B*q+r))],set=new Set(values);
  const hits=groups.map(a=>values.some(v=>a.every(x=>set.has(x-a[0]+v))));
  hits.forEach((v,i)=>{if(v)feasible[i]++});
  const n=hits.filter(Boolean).length;hist[n]++;maxTogether=Math.max(maxTogether,n);
  if(n===groups.length)common.push(B);
 }
 return {status:common.length?"compatible":"impossible",P,R,lo,hi,feasible,maxTogether,hist,common};
}
function selftest(){
 let cases=0,skip=0;
 for(let mask=1;mask<64;mask++){
  const rr=Array.from({length:6},(_,i)=>[Math.floor(i/2),i%2]).filter((_,i)=>mask>>i&1);
  for(let x=1;x<5;x++)for(let y=x+1;y<6;y++)for(let z=y+1;z<=7;z++){
   const xs=[0,x,y,z],out=robustFit(xs,rr,1);
   if(out.status==="inconclusive_unbounded"){skip++;continue}
   let brute=false;
   for(let B=1;B<=z+1;B++)for(const [q,r] of rr)for(const x of xs){
    const C=x-B*q-r;
    if(xs.filter(x=>rr.some(([q,r])=>x===C+B*q+r)).length>=3)brute=true;
   }
   if((out.status==="compatible")!==brute)throw Error("oracle mismatch");
   cases++;
  }
 }
 return {cases,skip};
}
```

Aucun nouveau déchiffrement confirmé. 8338→HEURES conjectural. 19 VTA exclues et Valentin en quarantaine. Codex arrêté, réservations conservées. MIX25-BENCH et MIX25-FAMILIES restent ouvertes. À intégrer à la passerelle Python sous StrictScope, avec budget explicite et tests; pas de rejet général des codes dont la segmentation ou provenance n'est pas établie.
