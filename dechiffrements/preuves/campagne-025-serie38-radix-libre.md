# Campagne 025 — complément indépendant : radix entier libre, série 38

## Statut et provenance

28 novembre 2026. Travail distant, sans accès Android ni exécution sur le téléphone. Aucun nouveau déchiffrement ; 295 confirmations demeurent la référence, sans modification du catalogue. Ce complément ne remplace pas MIX25g (sorties Kaggle encore à relire et publier) ni les tests de l'adaptateur thermique. MIX25-BENCH et MIX25-FAMILIES restent ouvertes.

Source primaire de cette vérification documentaire : annexe de transcriptions manuelles déjà publiée dans [campagne-025-compilation-serie38.md](https://github.com/aureleindicia/figaro-cryptogrammes/blob/4ba28c489e286370ec9f8f57af70a85100faa115/dechiffrements/preuves/campagne-025-compilation-serie38.md#L671-L709), commit 4ba28c489e286370ec9f8f57af70a85100faa115, blob 86aabcd2ffc6426b32cdea2457c671504b1e09e8. Lignes des six transcriptions : 676, 682, 688, 694, 700, 706. L'empreinte SHA256 du JSON local rapportée précédemment est e702333bf1564c75b471f3a77bab130b937552d3b00642b58a7f2052351854cc ; les octets du JSON local n'ont pas été relus ici. Les six transcriptions ont été extraites du texte distant à cette révision et les groupes de quatre ou cinq chiffres comptés : 65 occurrences, 56 distincts. Aucune nouvelle inspection des fac-similés ; résultat conditionnel à ces lectures et aux bornes testées.

## Modèle exactement réfuté

Pour chaque code numérique x, supposer x = C + B q + r, où C est un décalage commun, B un entier strictement positif commun (radix libre, pas nécessairement décimal), q un entier entre 1 et P, r un entier entre 1 et R. Tester l'enveloppe observée A14 dans les deux orientations (P,R)=(26,549) et (549,26). Aucune exigence d'injectivité, de bijection, ni d'ordre alphabétique n'est ajoutée. Pas de restriction a priori B>=R : les preuves ci-dessous impliquent des bornes plus fortes. Le résultat ne couvre pas un radix variable par code, une transformation non affine, une autre enveloppe, des coordonnées à trois dimensions, ou un décalage différent entre annonces.

Pour S = max(x)-min(x), on a S <= (P-1)B+(R-1). Ainsi B >= ceil((S-(R-1))/(P-1)). Tout écart positif d entre deux codes doit être de la forme kB+e avec k entier et |e|<=R-1. Si B>R-1, un écart strictement supérieur à R-1 exige k>=1, donc d>=B-(R-1).

## Orientation 26 × 549 : témoin dans UNE annonce

Le 18 octobre 1881 contient 1569 et 36427, donc S >= 34858. Par conséquent B >= ceil((34858-548)/25)=1373. La même annonce contient 3686 et 4452, d=766. Comme 766>548, k>=1, donc d>=1373-548=825. Contradiction 766<825.

Il suffit de ces quatre codes dans une seule annonce. Aucun rapprochement entre deux correspondants n'est nécessaire pour cette orientation, sous le modèle déclaré.

## Orientation 549 × 26 : témoin collectif

L'ensemble des six annonces contient 1331 et 36427, S=35096, donc B>=ceil((35096-25)/548)=64. Les codes 1342 et 1381 (23 octobre) ont d=39>25. Il faut B<=39+25=64. Ainsi B=64 est la seule possibilité restante.

Les codes 1342 (23 octobre) et 1569 (18 octobre) ont d=227. Les multiples les plus proches de 64 sont 192 et 256 ; distances 35 et 29, toutes deux >25. Aucun k entier ne convient, contradiction.

Cette seconde conclusion suppose le même B et le même C dans les six annonces. Les variantes graphiques d'en-tête, déjà signalées, empêchent de certifier la parenté des correspondants ; si les décalages diffèrent, le témoin collectif ne s'applique pas.

## Vérification calculée et contrôles

Le calcul a été exécuté dans un environnement JavaScript distant indépendant du téléphone, à partir de la plage de source GitHub ci-dessus. Il a vérifié l'inventaire 6/65/56, la présence des quatre témoins dans l'annonce du 18 octobre, et des cinq témoins collectifs. Les valeurs calculées sont 1373, 766, 825 ; 64, 64, 39, reste 35, distance minimale 29.

Contrôle synthétique : pour P,R dans 2..4, B dans 1..7, x dans 0..16 et y dans x+1..18, un oracle indépendant énumère tous les décalages admissibles puis les coordonnées q,r des deux codes. Pour tout cas réalisable, les deux conditions nécessaires ont été vérifiées. 10 710 cas, aucun faux rejet. Il s'agit de contrôles mathématiques minuscules, non d'une mesure de performance du moteur ni d'un benchmark historique. Une condition nécessaire ne devient pas suffisante.

Code reproductible (Node.js ou JavaScript standard, sans dépendance ; les témoins historiques sont explicitement donnés ci-dessus et leur appartenance doit être vérifiée dans la source) :

```js
function lower(xs,P,R) {
  return Math.max(1,Math.ceil((Math.max(...xs)-Math.min(...xs)-(R-1))/(P-1)));
}
function intervalPossible(d,B,R) {
  const k=Math.floor(d/B);
  return Math.min(d-k*B,(k+1)*B-d)<=R-1;
}
function assert(v,msg) {if(!v) throw Error(msg);}
const forward=[1569,36427,3686,4452];
assert(lower(forward,26,549)===1373,"forward lower");
assert(4452-3686>548 && 4452-3686<1373-548,"forward gap");
const reverse=[1331,36427,1342,1381,1569];
assert(lower(reverse,549,26)===64,"reverse lower");
assert(1381-1342>25 && 1381-1342+25===64,"reverse upper");
assert(!intervalPossible(1569-1342,64,26),"reverse residual");

function oracle(xs,P,R,B) {
  const min=Math.min(...xs),max=Math.max(...xs);
  for(let o=max-(P*B+R);o<=min-(B+1);o++) {
    if(xs.every(x=>{
      for(let q=1;q<=P;q++) {
        const t=x-o-B*q;
        if(t>=1 && t<=R) return true;
      }
      return false;
    })) return true;
  }
  return false;
}
let n=0;
for(let P=2;P<=4;P++)
for(let R=2;R<=4;R++)
for(let B=1;B<=7;B++)
for(let x=0;x<=16;x++)
for(let y=x+1;y<=18;y++) {
  const xs=[x,y];
  const necessary=B>=lower(xs,P,R)&&intervalPossible(y-x,B,R);
  if(oracle(xs,P,R,B)) assert(necessary,"false rejection");
  n++;
}
assert(n===10710,"control count");
assert(oracle([12,14,22],3,3,10),"positive control");
assert(!oracle([12,17],3,3,10),"negative gap control");
console.log({n,forward:true,reverse:true});
```

## Conséquences et reprise

Cette exclusion analytique complète les découpages directs de MIX25f et les radix décimaux testés dans les campagnes précédentes. Elle ne suppose aucun résultat nouveau du notebook Kaggle. Ne pas répéter un balayage de toutes les bases entières positives pour ce modèle. Pour tout nouveau répertoire à deux coordonnées, réutiliser ces inégalités avant un criblage ; si les dimensions sont différentes, calculer de nouveaux témoins sans les choisir à partir de lectures conjecturales. Rechercher ensuite un répertoire réel, une autre structure numérique ou un témoin indépendant discriminant.

8338→HEURES demeure conjectural. Aucun ajustement du modèle généraliste à ces chiffres. Les 19 VTA restent exclues ; les deux Valentin restent en quarantaine ; réservations KEY15-BOOK/NUM1900-MATIN intactes. Aucun nouveau calcul sur le téléphone, aucun notebook dupliqué. Aucun changement de AGENTS.md, ETAT.md, manifestes ou PAUSE locaux ne peut être confirmé tant que le tunnel est inaccessible. À la reconnexion, réconcilier ce complément avec les sorties MIX25g et reporter le commit, le blob et la longueur vérifiés, sans clôturer les tâches ouvertes.
