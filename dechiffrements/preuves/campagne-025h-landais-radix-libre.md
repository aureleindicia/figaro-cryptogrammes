# MIX25h — extension aux bases entières libres sur l'index physique Landais

28 novembre 2026. Calcul exécuté à distance en JavaScript sur l'index figé publié au commit cc8d106e6e4fad985624a4bea07dffbe7ac098ef, blob 4f3db0550816211f8a4b2a16444ab7ee8c5e7d6a, [annexe complète](https://github.com/aureleindicia/figaro-cryptogrammes/blob/cc8d106e6e4fad985624a4bea07dffbe7ac098ef/dechiffrements/preuves/campagne-025h-landais-transfert-index-partiel.md). Source des six annonces : commit 4ba28c489e286370ec9f8f57af70a85100faa115, blob 86aabcd2ffc6426b32cdea2457c671504b1e09e8, lignes 671–709 de campagne-025-compilation-serie38.md. 1345 coordonnées, 56 nombres distincts. Aucune nouvelle inspection de fac-similé, aucun nouveau notebook ou calcul scientifique Android.

## Hypothèse et preuve d'exhaustivité

Pour une disposition fixée des coordonnées (page/rang, page et colonne/rang, page/rang et colonne), dans les deux orientations, chaque code x doit être représentable par x=C+Bq+r avec une même base entière B>=1, un même C et (q,r) pris dans l'index physique partiel transformé. Pas d'hypothèse de découpage décimal canonique. Les collisions de coordonnées sont autorisées : on ne rejette pas en exigeant une injectivité injustifiée.

Soit P=max(q)-min(q), R=max(r)-min(r), S=max(x)-min(x). Pour une représentation de tous les codes, S<=BP+R. Si P>0 et S>R, B>=ceil((S-R)/P). Pour tout écart d>R, les deux représentations satisfont d=B*delta_q+delta_r, |delta_r|<=R ; delta_q>=1, donc B<=d+R. Le minimum de ces majorants est une borne supérieure finie. Pour chaque base de l'intervalle, l'ensemble V des valeurs Bq+r est calculé. Tout décalage compatible doit être C=min(x)-v pour un v de V. On teste d'abord le second code puis tous les autres. Aucun décalage compatible ne peut être ignoré. Une base ou un décalage n'est pas sélectionné en fonction d'un texte clair conjectural.

## Résultats

| Disposition | Inversée | B min | B max | Bases testées | Décalages passant les deux premiers codes | Couverture intégrale |
|---|---|---:|---:|---:|---:|---|
|page_rank|non|63|76|14|8092|impossible|
|page_rank|oui|934|1131|198|24750|impossible|
|pagecolumn_rank|non|31|76|46|30660|impossible|
|pagecolumn_rank|oui|918|2265|1348|129448|impossible|
|page_rankcolumn|non|62|151|90|27522|impossible|
|page_rankcolumn|oui|467|1131|665|53098|impossible|

Six contrôles positifs, obtenus en prenant six codes distincts générés par les mêmes coordonnées avec B=137 et C=12345, retrouvent une solution B=137,C=12345 dans chaque disposition. 1134 cas synthétiques (sous-ensembles d'un index 3×2, triples de codes) comparés à un oracle indépendant qui énumère bases et coordonnées sans les bornes affinées : aucune divergence. Aucun budget atteint. La procédure retourne explicitement truncated si son budget de bases est atteint, et inconclusive_degenerate pour les domaines non couverts par la démonstration de bornes.

Ce résultat exclut la couverture intégrale par l'index partiel existant sous six dispositions et toute base entière positive commune, pas le livre Landais lui-même. Il ne couvre ni les pages non indexées, ni d'autres transformations, ni un C différent par annonce. Une couverture partielle reste possible ; les maxima sous bases décimales figurent dans le rapport précédent. Aucun nouveau mot, aucune nouvelle confirmation. 8338→HEURES reste conjectural.

## Code reproductible exécuté

```js
function fullFit(xs,rows,cap=10000){
 const a=[...new Set(xs)].sort((x,y)=>x-y),q=rows.map(r=>r[0]),s=rows.map(r=>r[1]),P=Math.max(...q)-Math.min(...q),R=Math.max(...s)-Math.min(...s),span=a.at(-1)-a[0];
 if(span<=R||!P)return {status:"inconclusive_degenerate"};
 const lower=Math.max(1,Math.ceil((span-R)/P));let upper=Infinity;
 for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(a[j]-a[i]>R)upper=Math.min(upper,a[j]-a[i]+R);
 let tested=0,pairs=0,anchors=0;
 for(let B=lower;B<=upper;B++){
  if(tested>=cap)return {status:"truncated",lower,upper,tested,pairs,anchors};
  tested++;
  const values=[...new Set(rows.map(([q,r])=>B*q+r))],set=new Set(values);
  for(const v of values){
   const C=a[0]-v;
   if(!set.has(a[1]-C))continue;
   pairs++;
   let ok=true;for(let i=2;i<a.length;i++)if(!set.has(a[i]-C)){ok=false;break}
   anchors++;
   if(ok)return {status:"compatible",B,C,lower,upper,tested,pairs,anchors};
  }
 }
 return {status:"impossible_full_index",lower,upper,tested,pairs,anchors};
}
function run(data,ads){
 const coords=data.coordinates.map(x=>{const m=x.match(/^(\\d+)([.a])(\\d+)$/);if(!m)throw Error("coordinate");return [+m[1],+(m[2]==="a"),+m[3]]});
 const groups=ads.map(s=>[...new Set([...s.matchAll(/\\b\\d{4,5}\\b/g)].map(x=>Number(x[0])))].sort((a,b)=>a-b));
 const all=[...new Set(groups.flat())].sort((a,b)=>a-b);
 if(coords.length!==1345||groups.length!==6||all.length!==56)throw Error("inventory");
 const results=[];
 for(const form of ["page_rank","pagecolumn_rank","page_rankcolumn"]){
  const rows=coords.map(([p,c,r])=>form==="page_rank"?[p,r]:form==="pagecolumn_rank"?[2*p+c,r]:[p,2*r+c]);
  for(const reverse of [false,true]){
   const rr=rows.map(([q,r])=>reverse?[r,q]:[q,r]);
   const result=fullFit(all,rr);
   const positive=[...new Set(rr.map(([q,r])=>137*q+r+12345))].sort((a,b)=>a-b);
   const witness=[positive[0],...positive.slice(Math.floor(positive.length/2),Math.floor(positive.length/2)+4),positive.at(-1)];
   const p=fullFit(witness,rr);
   if(p.status!=="compatible")throw Error("positive control");
   results.push({form,reverse,...result,positive:{B:p.B,C:p.C}});
  }
 }
 return results;
}
let cases=0;
for(let mask=1;mask<64;mask++){
 const rr=Array.from({length:6},(_,i)=>[Math.floor(i/2),i%2]).filter((r,i)=>mask>>i&1);
 if(new Set(rr.map(x=>x[0])).size<2)continue;
 for(let x=2;x<=7;x++)for(let y=x+1;y<=8;y++){
  const xs=[0,x,y],out=fullFit(xs,rr);
  if(out.status==="inconclusive_degenerate")continue;
  let brute=false;
  for(let B=1;B<=y+1;B++)for(const [q,r] of rr){
   const C=-B*q-r;
   if(xs.every(x=>rr.some(([q,r])=>x===C+B*q+r)))brute=true;
  }
  if((out.status==="compatible")!==brute)throw Error("oracle mismatch");
  cases++;
 }
}
if(cases!==1134)throw Error("test count");
```

Entrées de run : objet JSON intégral dans l'annexe citée et six transcriptions de la source citée. Contrôles effectués hors Android. Le code est un outil de géométrie exact dans son domaine non dégénéré, pas un solveur de texte ni un benchmark moteur. Pas de nouvelle confirmation, VTA/Valentin exclus, Codex non sollicité, réservations conservées. MIX25-BENCH et MIX25-FAMILIES restent ouvertes.
