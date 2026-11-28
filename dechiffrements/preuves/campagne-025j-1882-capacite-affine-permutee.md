# MIX25j — contrainte de capacité affine après permutation inconnue, candidat 1882

28 novembre 2026. Calcul et oracle exécutés en JavaScript distant, sans calcul Android. Source: campagne-025-pages-candidat1882.md, commit 012ccdc6a12f34e7d0e94e44d16c7fd4ed06dd02, blob c2c946fa56227715cff0b9b933e262a50de2779e, lignes 23–28 et annexe des probes contemporains. La table reste candidate, aucune nouvelle inspection de fac-similé.

## Modèle strictement déclaré

Alphabet clair fini de N lettres, indexation 0..N-1 après une permutation arbitraire inconnue. Puis transformation a*x+b modulo un entier m positif et renommage injectif des résidus occupés. Table stable entre lettres et messages. La relation d'égalité est congruence modulo p=m/gcd(a,m), indépendante de b. Si p>=N, aucune collision entre lettres distinctes (impossible ici). Pour p<=N, les p classes d'indices ont des capacités floor(N/p) ou ceil(N/p).

La table proposée A:A D:C E:E F:E I:B J:I L:N M:M N:O O:N P:G R:N S:T T:I U:L induit 11 classes observées: tailles 3,2,2 et huit fois 1. L'égalité des symboles observés exige que chacune de ces classes soit injectivement affectée à une classe de résidus, avec une capacité au moins égale à son nombre de lettres. C'est nécessaire et suffisant pour la seule existence d'une permutation et d'une transformation de cette forme compatible avec la table partielle: affecter les classes par taille décroissante aux capacités décroissantes, remplir arbitrairement les positions restantes avec les lettres non observées, choisir m=p,a=1,b=0 et renommer les résidus. Cette suffisance n'établit aucune clé historique particulière. Un symbole chiffré supplémentaire exige une classe de résidus non encore affectée.

Les bornes simples sont p>=11 et ceil(N/p)>=3, soit p< N/2. Le test complet des capacités donne:
| N | p admissible | Nouveaux symboles possibles au maximum |
|---:|---|---:|
|24|11|0|
|25|11,12|1|
|26|11,12|1|

Les 101 lettres de la transcription normalisée (NFKD, majuscules, A–Z) contiennent exactement ABCEGILMNOT, soit les 11 symboles de la table. Le contrôle n'explique pas le clair des 17 positions restantes, ni les groupes ic/lnaci; il n'améliore pas le score 84/101. Les 3456 alternatives antérieures restent conservées.

## Prédiction conditionnelle et fragments historiques

Si une autre annonce est chiffrée avec la même permutation, la même transformation et le même renommage injectif, et si ses symboles alphabétiques relèvent effectivement de ce mécanisme, elle ne peut introduire plus de p-11 nouveaux symboles, donc au plus un pour N<=26. Appliquer cette condition aux fragments déjà transcrits, sans sélectionner la clé à partir de leur lecture claire:

| Fragment | Nouveaux symboles alphabétiques | p encore compatible (N=26) |
|---|---|---|
|1882/18820406.jpg, jqfqu lux|F J Q U X|aucun|
|1882/18820413.jpg, qlef uxhqh|F H Q U X|aucun|
|1882/18820418.jpg, 21 ke 28 jz 5 lq 12 jnefk zdzl 5 rue|D F J K Q R U Z|aucun|
|1882/18820304-ABM.jpg, 3an1821d10x42172u6329|D U X|aucun|

Les chiffres ne sont pas interprétés; la condition est limitée aux lettres chiffrées sous la règle déclarée. Un fragment mixte, une erreur de transcription, une autre clé, un alphabet de plus de 26 lettres, un renommage non injectif, une règle positionnelle ou un autre mécanisme échappent à cette conclusion. Ne pas traiter ces fragments comme témoins indépendants positifs, ni les rejeter pour toute famille de chiffrement. C'est une contrainte falsifiable sur une classe de clés, pas une preuve d'identité ou de non-identité des correspondants.

## Calcul reproductible et oracle

```js
function capacityFilter(N,F,observed=""){
 const freq=new Map();
 for(const x of Object.values(F))freq.set(x,(freq.get(x)||0)+1);
 const counts=[...freq.values()].sort((a,b)=>b-a),newSymbols=[...new Set(observed)].filter(x=>!freq.has(x)).sort();
 let periods=[];
 for(let p=1;p<=N;p++){
  const sizes=Array.from({length:p},(_,i)=>Math.floor((N-1-i)/p)+1).sort((a,b)=>b-a);
  if(p<counts.length+newSymbols.length||!counts.every((x,i)=>x<=sizes[i]))continue;
  periods.push(p);
 }
 return {periods,newSymbols};
}
function perms(a){
 if(!a.length)return [[]];
 return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]));
}
let cases=0;
for(let N=3;N<=5;N++){
 const ps=perms(Array.from({length:N},(_,i)=>i));
 for(const a of "XYZ")for(const b of "XYZ")for(const c of "XYZ")for(const extra of ["","Q","QR"]){
  const F={A:a,B:b,C:c},obs=[a,b,c],p0=[];
  for(let p=1;p<=N;p++)if(ps.some(v=>{
   for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)
    if((v[i]%p===v[j]%p)!==(obs[i]===obs[j]))return false;
   return new Set(v.map(x=>x%p)).size-new Set(obs).size>=extra.length;
  }))p0.push(p);
  const out=capacityFilter(N,F,extra);
  if(JSON.stringify(out.periods)!==JSON.stringify(p0))throw Error("oracle mismatch");
  cases++;
 }
}
if(cases!==243)throw Error("count");
```

243 cas testés, zéro divergence; oracle exhaustif sur toutes les permutations de 3 à 5 lettres, toutes les affectations des trois lettres connues à XYZ, et 0/1/2 symboles supplémentaires. La fonction renvoie des périodes possibles dans 1..N; p>N est équivalent à l'absence de collision, non pertinent pour cette table comportant des collisions. Ce code interne utilise des entrées contrôlées, pas un solveur général de clés.

Aucune modification de catalogue, 295 confirmations inchangées. VTA et Valentin exclus, réservations Codex préservées. MIX25-BENCH et MIX25-FAMILIES ouvertes.
