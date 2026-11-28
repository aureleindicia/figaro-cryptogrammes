# MIX25k — coefficients signés, divisibilité et archive CPU Landais

28 novembre 2026. Calculs mathématiques exécutés en JavaScript distant, aucun calcul scientifique Android. Sources historiques inchangées : index partiel Landais 1345 coordonnées, annexe cc8d106e6e4fad985624a4bea07dffbe7ac098ef (blob 4f3db0550816211f8a4b2a16444ab7ee8c5e7d6a) ; transcriptions série38 du commit 4ba28c489e286370ec9f8f57af70a85100faa115, blob 86aabcd2ffc6426b32cdea2457c671504b1e09e8, lignes 671–709 de campagne-025-compilation-serie38.md. Six annonces, 65 occurrences, 56 distincts. Aucune nouvelle inspection des fac-similés.

## Notebook MIX25h version 1 réconcilié

Notebook privé existant aurlegourdon/figaro-mix25h-landais-private : statut KernelWorkerStatus.COMPLETE effectivement retourné, résultat et journal téléchargés sans nouvelle soumission. JSON 319103 octets ASCII, SHA256 6afb848523a134ae32660478bc4c9d7f86aeb9f5514a42ac347a87720dbdbc11, reconstitué et SHA256 recalculé en JS avant publication. [Archive brute](https://github.com/aureleindicia/figaro-cryptogrammes/blob/cc555b4d2cb9cc4b36cab9981b67d38b93014958/dechiffrements/preuves/annexes/mix25h-landais-transfer.json), commit cc555b4d2cb9cc4b36cab9981b67d38b93014958, blob 935363dde377f4e60ca06790d58bb0422b5318ed, relecture exacte. Journal local 2479 octets, SHA256 c3794eb9272ea87c1efc30a0a03b9dc6bf73e32e5f29c89542e88972c6665525 (empreinte locale, journal brut non archivé à ce commit). Protocole MIX25h-landais-transfer-v1, OK, 4 CPU, 3.3580225209999996 s CPU Python. SHA de l'index embarqué 86604baaf2cba852a6e2b867a5d53ec8ad635c074d8f4a647ba6e91e5dde54dd, source déclarée 628272ec6efb8ab2657d89393c3f2f134cd21da4c438b0284b79c3393edf6caf. Les 12 quadruplets (train_max, training_max_ties, optimistic_test_max, transfer_gate) concordent avec cc8d106. 0/12 modèles historiques satisfont le critère de transfert, 2/32 permutations du dernier chiffre négatives satisfont ce critère dans au moins un modèle. Ces contrôles ne sont pas une distribution nulle historique et ce n'est pas une p-valeur. L'archive conserve tous les offsets et détails produits par le notebook; aucune nouvelle conclusion lexicale. Pas de nouveau job. Pas de benchmark de performance locale.

## 18 variantes signées supplémentaires

Modèle x=C+B*s_q*q+s_r*r, B entier >=1, s_q,s_r chacun dans {-1,+1}. Les coordonnées q,r sont (p,r), (2p+c,r) ou (p,2r+c), dans les deux orientations ; c=0/1 selon point/a. Chaque signe négatif peut être remplacé par la réflexion q -> max(q)-q (ou r), avec translation absorbée dans C. Le test d'intervalle de MIX25j (a12b75c94c1ae8b7ce288888a6d66af5e6f7b34d) reste donc exact pour l'objectif >=15/16 de l'annonce du 18 octobre ; les spans P,R ne changent pas. Les trois combinaisons supplémentaires de signes sont testées pour chaque disposition. L'algorithme parcourt l'enveloppe des intervalles de B associés aux 16 suppressions possibles et ancre deux paires disjointes; au moins une est intacte si au plus un code distinct est omis. Toutes les bases des intervalles finis ont été parcourues. Les 18 témoins positifs perturbés (six valeurs générées à B=137,C=12345 puis une valeur ajoutée) atteignent chacun >=6/7.

| Disposition | Inversée | Bornes B | Bases par signe | Offsets ancrés (-,+) / (+,-) / (-,-) | Couverture >=15/16 |
|---|---|---|---:|---|---|
|page_rank|non|58–603|546|9565 / 9572 / 9576|aucune|
|page_rank|oui|864–1331|468|41028 / 41020 / 41261|aucune|
|pagecolumn_rank|non|29–603|575|9146 / 9146 / 9090|aucune|
|pagecolumn_rank|oui|848–2448|1601|89272 / 89249 / 89659|aucune|
|page_rankcolumn|non|58–640|583|12498 / 12491 / 12514|aucune|
|page_rankcolumn|oui|432–1331|900|73620 / 73609 / 73714|aucune|

Avec les six cas (+,+) déjà prouvés, 24 dispositions signées sont exclues pour cette annonce seule, même avec une omission. Il ne s'agit pas de 24 clés indépendantes : certaines variantes peuvent être équivalentes par symétrie du répertoire.

Reproduction : appliquer robustFit de la preuve a12b75c au groupe 18/10 (miss=1), après réflexion des coordonnées par la fonction ci-dessous, pour les 6 dispositions déclarées et trois signes supplémentaires. Le balayage exécuté utilise les mêmes bornes, ancrages et vérification de couverture que cette preuve.

```js
function reflect(rows,sq,sr){
 const Q=Math.max(...rows.map(r=>r[0])),R=Math.max(...rows.map(r=>r[1]));
 return rows.map(([q,r])=>[sq===1?q:Q-q,sr===1?r:R-r]);
}
```

## Invariant indépendant de l'index et du radix

Pour un modèle plus général x=C_i+Uq+Vr, U,V entiers (pas tous deux nuls), g=gcd(|U|,|V|) divise chaque différence interne à une annonce, même lorsque C_i dépend de l'annonce. Si les coordonnées sont entières, ce résultat est indépendant du répertoire, du signe, du radix et du découpage décimal. Pour chaque annonce de série38, le PGCD des différences à son plus petit code vaut 1. Par conséquent les deux coefficients doivent être premiers entre eux. En particulier, tout modèle x=C_i+A*(B*s_q*q+s_r*r) avec A entier >1 est impossible.

Cette conclusion est robuste à une omission dans l'annonce du 18 octobre. Les 16 valeurs distinctes sont listées dans a12b75c. Il suffit des quatre premiers nombres 1569,2527,3686,4452. Pour toute suppression parmi eux, les deux différences au premier restant sont respectivement :
- suppression 1569 : 1159,1925 ;
- suppression 2527 : 2117,2883 ;
- suppression 3686 : 958,2883 ;
- suppression 4452, ou tout autre code : 958,2117.
Chacun de ces quatre couples a PGCD 1. Il existe donc toujours trois codes conservés dont les différences imposent g=1. Les 16 suppressions ont aussi été vérifiées par calcul.

Pour autoriser une omission par annonce de manière générale, pour chaque suppression possible prendre le PGCD de toutes les différences du sous-ensemble retenu. Les facteurs d'échelle admissibles sont l'union des diviseurs positifs de ces PGCD au sein d'une annonce, puis l'intersection entre annonces. C'est exact pour la relaxation de congruence (et seulement nécessaire pour le vrai répertoire). La preuve ne réfute pas les coefficients premiers entre eux tous deux de valeur absolue >1, les coordonnées rationnelles, les autres transformations, ni un mécanisme variable à l'intérieur d'une annonce. Les omissions concernent des valeurs numériques distinctes, pas une analyse des erreurs typographiques physiques.

```js
function gcd(a,b){while(b){[a,b]=[b,a%b]}return Math.abs(a)}
function scales(groups,miss){
 let common=null;
 for(const g of groups){
  const a=[...new Set(g)].sort((x,y)=>x-y),d=new Set();
  for(let i=miss?0:-1;i<(miss?a.length:0);i++){
   const s=a.filter((_,j)=>j!==i);let h=0;
   for(let j=1;j<s.length;j++)h=gcd(h,s[j]-s[0]);
   if(!h)throw Error("degenerate");
   for(let k=1;k*k<=h;k++)if(h%k===0){d.add(k);d.add(h/k)}
  }
  common=common===null?d:new Set([...common].filter(x=>d.has(x)));
 }
 return [...common].sort((a,b)=>a-b);
}
let n=0;
for(let a=1;a<=5;a++)for(let b=a+1;b<=8;b++)for(let c=b+1;c<=10;c++)for(let d=c+1;d<=12;d++){
 const g=[0,a,b,c],h=[1,a+1,b+1,d+1];
 for(const miss of [0,1]){
  const expected=[];
  for(let s=1;s<=12;s++)if([g,h].every(z=>z.some(v=>z.filter(x=>(x-v)%s===0).length>=z.length-miss)))expected.push(s);
  const out=scales([g,h],miss);
  if(JSON.stringify(expected)!==JSON.stringify(out))throw Error("scale oracle mismatch");
  n++;
 }
}
if(n!==830)throw Error("count");
```

830 cas comparés à un oracle indépendant par classes résiduelles et 0 divergence. Sur la série38, scales(groups,0)=[1], scales(groups,1)=[1], scales([groups[3]],1)=[1]. Entrées triées/dédupliquées, au moins 3+miss valeurs par groupe; code de reproduction interne, pas une interface de production.

## Limites et suite

Ce résultat transforme la divisibilité en filtre précoce indépendant de la base et de l'index. Le port Python et son adaptateur de reprise sont préparés localement, pas validés par exécution dans cette phase. Ne pas traiter une congruence satisfaite comme une clé. Priorité scientifique suivante : témoins positifs et lexicaux, index physiques nouveaux, ou coefficient copremier non unitaire avec discriminant nouveau. Jane troisième témoin toujours requis : le corpus local de septembre 1886 ne présente que deux images signées Jane, aucun troisième témoin établi; la recherche des fascicules manquants reste ouverte. Ne pas relancer le crible OCR historique. VTA et Valentin exclus, 8338→HEURES conjectural, Codex non sollicité. 295 confirmations inchangées, MIX25-BENCH/FAMILIES ouvertes.
