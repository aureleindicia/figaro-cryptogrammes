/** MIX25 — exact feasibility filter for x=C+B*q+r, B positive integer,
 * 1<=q<=P, 1<=r<=R, shared B,C; no injectivity constraint. Coordinates alone
 * do not recover a key. Inputs bounded to keep arithmetic exact in JS.
 * status impossible is exhaustive; compatible includes a checked witness;
 * truncated is not a rejection (nextBase is diagnostic, not a resume state).
 * Standalone reusable module, not yet integrated in the Android Python solver.
 * Source: 4ba28c489e286370ec9f8f57af70a85100faa115, blob 86aabcd2ffc6426b32cdea2457c671504b1e09e8, lines 671-709.
 * Tests executed remotely on the functions below, not on Android.
 * {"oracleCases":3360,"additionalControls":11}
 * Historical results: {"forward":{"status":"impossible","reason":"contradictory bounds","lower":1373,"upper":1114,"tested":0},"reverse":{"status":"impossible","reason":"exhausted bounded radix interval","lower":64,"upper":64,"tested":1},"wide":{"status":"compatible","B":348,"C":982,"tested":0},"perAd":[[{"status":"compatible","B":1289,"lower":1282,"upper":1638,"tested":8},{"status":"compatible","B":61,"lower":60,"upper":193,"tested":2}],[{"status":"impossible","lower":1119,"upper":1614,"tested":496},{"status":"impossible","lower":52,"upper":246,"tested":195}],[{"status":"compatible","B":1522,"lower":1075,"upper":1605,"tested":448},{"status":"compatible","B":56,"lower":50,"upper":314,"tested":7}],[{"status":"impossible","lower":1373,"upper":1114,"tested":0},{"status":"impossible","lower":64,"upper":249,"tested":186}],[{"status":"compatible","B":1049,"lower":988,"upper":1535,"tested":62},{"status":"impossible","lower":47,"upper":64,"tested":18}],[{"status":"compatible","B":829,"lower":829,"upper":1645,"tested":1},{"status":"compatible","B":39,"lower":39,"upper":1122,"tested":1}]]}
 * No catalogue update, no VTA or Valentin, no new literal confirmations.
 */
function radixFilter(codes,P,R,maxBases=10000){
  const valid=(n,min,max)=>Number.isSafeInteger(n)&&n>=min&&n<=max;
  if(!Array.isArray(codes)||!codes.length||!codes.every(x=>valid(x,0,1000000000))||!valid(P,1,1000000)||!valid(R,1,1000000)||!valid(maxBases,0,1000000))throw Error("invalid domain");
  const a=[...new Set(codes)].sort((x,y)=>x-y),min=a[0],S=a.at(-1)-min,ds=a.map(x=>x-min),m=R-1;
  let tested=0;
  function fit(B,r0){
    const C=min-B-r0;
    const coordinates=a.map(x=>{const d=x-min+r0-1;const k=Math.min(P-1,Math.floor(d/B));return {x,q:k+1,r:d-k*B+1};});
    if(!coordinates.every(t=>t.q>=1&&t.q<=P&&t.r>=1&&t.r<=R&&C+B*t.q+t.r===t.x))throw Error("internal witness inconsistency");
    return {status:"compatible",B,C,coordinates,tested};
  }
  if(S<=m)return fit(1,1);
  if(P===1)return {status:"impossible",reason:"span exceeds single row",tested};
  const lower=Math.max(1,Math.ceil((S-m)/(P-1)));
  // smallest difference larger than R-1, via sorted monotone two-pointer.
  let j=0,upper=Infinity;
  for(let i=0;i<a.length;i++){j=Math.max(j,i+1);while(j<a.length&&a[j]-a[i]<=m)j++;if(j<a.length)upper=Math.min(upper,a[j]-a[i]+m);}
  if(!Number.isFinite(upper))throw Error("internal upper bound");
  if(lower>upper)return {status:"impossible",reason:"contradictory bounds",lower,upper,tested};
  // Overlapping or adjacent rows have no gaps. The span bound is sufficient.
  if(lower<=R)return {...fit(lower,1),lower,upper};
  for(let B=lower;B<=upper;B++){
    if(tested>=maxBases)return {status:"truncated",lower,upper,tested,nextBase:B};
    tested++;
    // B>R: distinct row intervals, hence lowest code can always be assigned q=1
    // by reducing all q by the same integer and shifting C.
    let allowed=[[1,R]];
    for(const d of ds){
      const windows=[];
      for(let k=Math.floor(d/B);k<=Math.floor((d+R-1)/B)&&k<P;k++){
        const lo=Math.max(1,k*B-d+1),hi=Math.min(R,k*B-d+R);
        if(lo<=hi)windows.push([lo,hi]);
      }
      const next=[];
      let i=0,j=0;
      while(i<allowed.length&&j<windows.length){
        const lo=Math.max(allowed[i][0],windows[j][0]),hi=Math.min(allowed[i][1],windows[j][1]);
        if(lo<=hi)next.push([lo,hi]);
        if(allowed[i][1]<windows[j][1])i++;else j++;
      }
      allowed=next;
      if(!allowed.length)break;
    }
    if(allowed.length)return {...fit(B,allowed[0][0]),lower,upper};
  }
  return {status:"impossible",reason:"exhausted bounded radix interval",lower,upper,tested};
}

function selftest(){
  const assert=(v,m)=>{if(!v)throw Error(m)};
  function oracle(codes,P,R){
    const a=Math.min(...codes),b=Math.max(...codes);
    // If span fits one row, base 1 works; otherwise any feasible base
    // is <= span+R-1 (from the extreme pair). Independently enumerate C and q.
    const maxB=Math.max(1,b-a+R-1);
    for(let B=1;B<=maxB;B++)for(let C=b-P*B-R;C<=a-B-1;C++){
      if(codes.every(x=>{for(let q=1;q<=P;q++)if(x-C-B*q>=1&&x-C-B*q<=R)return true;return false}))return true;
    }
    return false;
  }
  let n=0;
  for(let P=1;P<=4;P++)for(let R=1;R<=4;R++)
    for(let x=0;x<=8;x++)for(let y=x+1;y<=9;y++)for(let z=y;z<=10;z++){
      const a=[x,y,z],r=radixFilter(a,P,R),o=oracle(a,P,R);
      assert(r.status!=="truncated"&&(r.status==="compatible")===o,"oracle disagreement "+JSON.stringify({a,P,R,r,o}));n++;
    }
  for(const a of [[0],[1,1],[9,9,10],[100,110,120]]){
    const r=radixFilter(a,3,3);assert((r.status==="compatible")===oracle(a,3,3),"duplicate control");
  }
  assert(radixFilter([0,10,20],3,1,0).status==="truncated","budget");
  assert(radixFilter([0,10,20],3,1).status==="compatible","budget resume domain");
  assert(radixFilter([0,4],1,3).status==="impossible","single row");
  for(const args of [[[],2,2],[[1],0,2],[[1.5],2,2],[[1],2,2,-1]]){
    let rejected=false;try{radixFilter(...args)}catch{rejected=true}assert(rejected,"invalid input");
  }
  return {oracleCases:n,additionalControls:11};
}

export {radixFilter,selftest};
