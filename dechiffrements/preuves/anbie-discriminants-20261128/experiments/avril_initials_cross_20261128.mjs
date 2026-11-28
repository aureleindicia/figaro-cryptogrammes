// Reproduce on a remote environment: node avril_initials_cross_20261128.mjs lectures.jsonl avril_initials_cross_20261128.json
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import assert from "node:assert/strict";
const bytes=readFileSync(process.argv[2]);
const data=JSON.parse(readFileSync(process.argv[3],"utf8"));
assert.equal(createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex"),data.source_blob);
const rows=bytes.toString("utf8").trim().split("\n").map(JSON.parse).filter(x=>x.niveau==="confirme"&&!/vta|valentin/i.test(x.cle+" "+x.image));
assert.equal(rows.length,281);
const norm=s=>(s.toUpperCase().replace(/Œ/g,"OE").normalize("NFKD").replace(/\p{M}/gu,"").match(/[A-Z]+/g)||[]);
const enc=(words,tokens)=>words.map((w,i)=>typeof tokens[i]==="number"?w.charCodeAt(0)-64:w);
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const search=tokens=>rows.flatMap(row=>{const words=norm(row.lecture_editee||row.clair_litteral||"");return words.flatMap((_,i)=>{const part=words.slice(i,i+tokens.length);return part.length===tokens.length&&eq(enc(part,tokens),tokens)?[{image:row.image,text:part.join(" ")}]:[]})});
const computed={...data,results:data.results.map(x=>({...x,candidates:x.candidates.map(c=>{const e=enc(norm(c.plain),x.tokens);return {plain:c.plain,reencoded:e,exact:eq(e,x.tokens)}}),hits:search(x.tokens)})),tails:data.tails.map(x=>({...x,hits:search(x.tokens)}))};
assert.deepEqual(computed,data);
console.log("AVRIL: 281 controls; exact recorded output reproduced");
