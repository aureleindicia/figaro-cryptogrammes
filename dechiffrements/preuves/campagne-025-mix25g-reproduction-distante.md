# MIX25g — reproduction indépendante des résultats CPU et obstruction affine

## État et provenance

28 novembre 2026. Vérification réalisée à distance en JavaScript sur les transcriptions historiques déjà publiées. Aucun nouveau calcul sur Android, aucun nouveau notebook Kaggle. Ne remplace pas l'archivage du JSON brut du notebook, actuellement inaccessible via Core. MIX25-BENCH et MIX25-FAMILIES restent ouvertes. Aucun nouveau déchiffrement confirmé ; référence 295 inchangée.

Notebook privé existant : aurlegourdon/figaro-mix25g-cpu-private, version 1. Le précédent relevé Core de `experiments/kaggle_mix25g/main.py` (74 lignes) et du journal `experiments/kaggle_mix25g/output/figaro-mix25g-cpu-private.log` (8 lignes) a montré le protocole MIX25g-cpu-geometry-v1, status OK, 4 CPU, temps CPU Python 0,09403518799999999 s, Linux 6.18.55+ x86_64/glibc2.39. Le journal contient affine_pair_conflict_min=5 et affine_exact=[] ; les avertissements de conversion HTML ne sont pas un échec du calcul. Pas de GPU. Ce temps ne mesure ni les délais du service Kaggle, ni un gain de vitesse global. Le JSON brut de 83,7 Ko, précédemment récupéré, n'a pas été relu intégralement dans cette intervention ; aucune empreinte de ce fichier n'est affirmée ici.

Source des six transcriptions : [compilation série 38, lignes 671–709](https://github.com/aureleindicia/figaro-cryptogrammes/blob/4ba28c489e286370ec9f8f57af70a85100faa115/dechiffrements/preuves/campagne-025-compilation-serie38.md#L671-L709), commit 4ba28c489e286370ec9f8f57af70a85100faa115, blob 86aabcd2ffc6426b32cdea2457c671504b1e09e8. Extraction à cette révision : 6 annonces, 65 occurrences de groupes de 4–5 chiffres, 56 nombres distincts. Aucune nouvelle inspection des fac-similés. Références SHA256 embarquées dans le notebook, non recalculées ici sur les fichiers Android : MIX25d e702333bf1564c75b471f3a77bab130b937552d3b00642b58a7f2052351854cc ; candidat 1882 19e76556c7fb22a491faa70925d56fd8c9c5178850f588a93131397b19258db2.

## Géométrie décimale canonique avec translation

Pour B=100 ou 1000, x-s=Bq+r, 0<=s<B, 0<=r<B. Un code est couvert si 1<=r<=R et si 1<=q-t<=P pour un même t entier. Pour un résidu s fixé, chaque code admissible impose t dans [q-P,q-1]. Au lieu de la fenêtre glissante de quotients du script Python, un balayage indépendant des événements +1 au début et -1 après la fin des intervalles obtient le maximum de couverture et les intervalles complets. Le décalage global est C=s+Bt. Attention : les classes de résidus ne sont pas des nombres de clés. R effectif est min(R,B-1). Ce modèle canonique n'est pas le modèle radix libre non canonique du complément précédent, notamment quand R>=B.

| B | P | R | Maximum sur 56 | Classes s maximales | Classes s couvrant tout |
|---:|---:|---:|---:|---:|---:|
|100|26|549|8|92|0|
|100|549|26|23|1|0|
|100|99|999|21|80|0|
|100|999|99|56|55|55|
|1000|26|549|41|10|0|
|1000|549|26|6|23|0|
|1000|99|999|56|946|946|
|1000|999|99|13|2|0|

Les huit triples (maximum, nombre de résidus maximaux, nombre de résidus complets) concordent avec les résultats historiques MIX25g conservés dans le contexte. Pour B=100,P=549,R=26, unique meilleur s=26. Pour B=1000,P=26,R=549, meilleurs s=125..134. Pour B=1000,P=999,R=99, meilleurs s=329,330. Pour B=100,P=999,R=99, première classe complète [0,-635,12], dernière [99,-636,11]. Pour B=1000,P=99,R=999, première [0,-63,0], dernière [999,-64,-1]. Les enveloppes élargies compatibles ne prouvent aucun répertoire réel ; A14 reste réfuté dans les deux orientations pour ces bases et, par les compléments précédents, dans le modèle radix entier libre déclaré.

## Candidat du 2 avril 1882 : obstruction plus générale

Table clair vers chiffré proposée (non confirmée) : A:A D:C E:E F:E I:B J:I L:N M:M N:O O:N P:G R:N S:T T:I U:L. Le notebook a testé 350 paires (m,a), m=2..26, a=0..m-1, pour la relation d'égalité induite par a*x modulo m, avec relabeling injectif des résidus occupés. Le recalcul ci-dessous remplace la comparaison directe des résidus par la période d'égalité m/gcd(a,m). Résultat : minimum 5 désaccords de paires, 84 paramètres ex aequo, aucun exact. Le terme « contiguous cipher bins » dans un commentaire du notebook ne décrit pas correctement la relation réellement testée ; il s'agit d'égalité de résidus avec renommage injectif.

**Nouveau résultat analytique :** si les 15 correspondances proposées sont exactes et si les lettres sont indexées dans l'ordre A=0,...,Z=25, E et F sont consécutives et produisent le même symbole E. Sous x -> a*x+b modulo m puis un renommage injectif, cela impose a congru à 0 modulo m, quel que soit m entier positif. Alors tous les résidus seraient identiques, ce que contredisent par exemple A:A et D:C. Le modèle est donc incompatible pour tout m positif, et non seulement m<=26. Aucun besoin de recherche supplémentaire de m pour ce modèle précis. L'argument ne réfute pas un renommage non injectif, une permutation préalable de l'alphabet, une règle dépendant de la position, un mécanisme non affine, ni une correction de transcription ou de lecture proposée. Les 84/101 caractères expliqués, les 3456 alternatives et ic/lnaci irrésolus ne changent pas. Aucune validation indépendante de la table.

## Reproduction du calcul

JavaScript standard, sans dépendance. Pour reproduire la géométrie historique, passer les 56 codes distincts extraits des six transcriptions de la source citée à geometry. Les 12 contrôles synthétiques effectués comparent indépendamment le résultat à une énumération des décalages entiers sur des exemples finis. Aucun écart. Le test affine compare les résultats du calcul par période au minimum et au nombre de solutions exactes rapportés dans le journal ; pas de comparaison octet à octet du JSON Kaggle.

```js
function geometry(xs,B,P,R){
  let best=-1,shifts=[],full=[];
  for(let s=0;s<B;s++){
    let events=new Map(),lo=-Infinity,hi=Infinity,n=0;
    for(const x of xs){
      const q=Math.floor((x-s)/B),r=x-s-q*B;
      if(r<1||r>R)continue;
      n++;
      const l=q-P,h=q-1;
      events.set(l,(events.get(l)||0)+1);
      events.set(h+1,(events.get(h+1)||0)-1);
      lo=Math.max(lo,l);hi=Math.min(hi,h);
    }
    let count=0,max=0;
    for(const [,d] of [...events].sort((a,b)=>a[0]-b[0])){
      count+=d;max=Math.max(max,count);
    }
    if(max>best){best=max;shifts=[s];}
    else if(max===best)shifts.push(s);
    if(n===xs.length&&lo<=hi)full.push([s,lo,hi]);
  }
  return {B,P,R,best,shifts,full};
}
function affineByGcd(F){
  const letters=Object.keys(F).sort(),gcd=(a,b)=>b?gcd(b,a%b):a;
  let results=[];
  for(let m=2;m<=26;m++)for(let a=0;a<m;a++){
    let period=m/gcd(a,m),bad=0;
    for(let i=0;i<letters.length;i++)for(let j=0;j<i;j++){
      let delta=letters[i].charCodeAt(0)-letters[j].charCodeAt(0);
      if((delta%period===0)!==(F[letters[i]]===F[letters[j]]))bad++;
    }
    results.push([bad,m,a]);
  }
  const min=Math.min(...results.map(x=>x[0]));
  return {tested:results.length,min,best:results.filter(x=>x[0]===min),
          exact:results.filter(x=>!x[0])};
}
const F={A:"A",D:"C",E:"E",F:"E",I:"B",J:"I",L:"N",M:"M",N:"O",O:"N",
         P:"G",R:"N",S:"T",T:"I",U:"L"};
const a=affineByGcd(F);
if(a.tested!==350||a.min!==5||a.exact.length||a.best.length!==84)
  throw Error("affine");
let tests=0;
for(const xs of [[11,13,22],[11,19,21],[7,15,34]])
for(const B of [5,10])for(const [P,R] of [[2,3],[4,4]]){
  let brute=0;
  for(let C=Math.min(...xs)-B*(P+1);C<=Math.max(...xs)+1;C++){
    let n=xs.filter(x=>{
      let q=Math.floor((x-C)/B),r=x-C-q*B;
      return q>=1&&q<=P&&r>=1&&r<=R;
    }).length;
    brute=Math.max(brute,n);
  }
  if(brute!==geometry(xs,B,P,R).best)throw Error("oracle");
  tests++;
}
if(tests!==12)throw Error("test count");
```

## Instructions de reprise

Ne pas redémarrer le notebook version 1 pour reproduire des résultats déjà obtenus. À la prochaine disponibilité sûre du téléphone : relire JSON brut, vérifier empreinte et concordance complète des résultats, conserver le script et journal exacts dans les annexes appropriées, vérifier les nouveaux manifestes. Le filtre radix libre publié au commit 0a94abf0b184c71f5a636bb9685adc93dccb5502 (blob f1dffa841693c993c79ed320801583964a46db66) reste à intégrer dans le moteur Python ; il ne remplace pas ce modèle canonique. Ne pas modifier le catalogue. Maintenir 8338→HEURES conjectural, 19 VTA exclues et deux Valentin en quarantaine. Préserver KEY15-BOOK/NUM1900-MATIN, Codex arrêté, PAUSE et checkpoints. Aucun changement de fichiers Android ni de tâches locales attesté dans cette intervention. L'appel agents status a échoué au niveau du tunnel ; aucun agent relancé.
