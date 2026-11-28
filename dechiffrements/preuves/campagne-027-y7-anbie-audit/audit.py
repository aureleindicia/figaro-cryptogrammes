from pathlib import Path
from PIL import Image
import base64, hashlib, io, json, re

P=Path(__file__).parent
ALPH="ABCDEFGHIJKLMNOPQRSTUVXYZ"
KEY=dict(zip(ALPH,ALPH[::-1])); KEY["3"]="M"
def decode(s):
    out=[]
    for c in s:
        if c.isalpha():
            v=KEY.get(c.upper(),c)
            out.append(v if c.isupper() else v.lower())
        elif c=="3": out.append("M")
        else: out.append(c)
    return "".join(out)
rows=[json.loads(x) for x in (P/"corpus-1882-ocr.jsonl").read_text().splitlines() if x.strip()]
assert len(rows)==53
assert all(not any("VTA" in str(y).upper() for y in r["systems"]) for r in rows)
assert not any(any(q in r["image"] for q in ("18781010","18790114","18781226-Valentin")) for r in rows)
lex=set("""a au aux avec avoir bien bon bonne bonjour ce cela ces cet cette chez comme comment dans de des du elle en et etre eux faire fait femme fils fleur fois fort grand grande heureux ici il ils jamais je joli jour jours la le les lettre lettres leur lui ma mais mal me mes moi mon ne ni nos notre nous on ou par pas pendant peu pitié pitie plus pour pourquoi quand que qui quoi sa sans se ses si son sont sous suis sur ta te tes toi ton toujours tout toute tres très tu un une venir vie vite vous votre vos aimer aime amour coeur demain ecrire ecris ecrit ecrir inutile inut triste souffre souffrir attendre merci penser pensee pense esperer espoir yeux doux baiser baisers amitie cher chere cherie adieu revoir encore nouvelle nouvelles personne paris monsieur madame""".split())
targets={"18820406.jpg","18820413.jpg","18820418.jpg"}
out=[]
for r in rows:
    dec=decode(r["ocr"])
    toks=re.findall(r"[A-Za-zÀ-ÿ]+",dec.lower())
    hits=[w for w in toks if w in lex and len(w)>=2]
    out.append({"image":r["image"],"muller_classification":r["classification"],"muller_systems":r["systems"],"ocr":r["ocr"],"atbash_25_literal":dec,"lexicon_hits":hits,"is_known_y7_control":"Y7" in r["systems"],"is_new_target":r["image"].split("/")[-1] in targets})
for name,expected_hash in [
 ("18820402.jpg","19e76556c7fb22a491faa70925d56fd8c9c5178850f588a93131397b19258db2"),
 ("18820407-G.jpg","b52fd886a5d7601fab018681e4c23e7f481043c9dce0fd636077a506d5c6cfc1")]:
    p=P/"images"/name
    actual=hashlib.sha256(p.read_bytes()).hexdigest()
    assert actual==expected_hash,(name,actual,expected_hash)
    im=Image.open(p).convert("L")
    crop=im.resize((im.width*4,im.height*4),Image.Resampling.NEAREST)
    buf=io.BytesIO();crop.save(buf,format="PNG")
    print("CROP_"+name.replace(".","_")+"_4X_B64="+base64.b64encode(buf.getvalue()).decode())
summary={"corpus_count":len(rows),"known_y7_controls":sum(x["is_known_y7_control"] for x in out),"new_y7_targets":sum(x["is_new_target"] for x in out),"non_y7_controls":sum(not x["is_known_y7_control"] and not x["is_new_target"] for x in out),"image_hashes":"verified from source files on runner","key":"Atbash 25 letters excluding W; ciphertext 3 maps to plaintext M","discovery_limit":"OCR is used only to rank candidates. No OCR-derived string is a decryption or proof. Every hit requires image review.","records":out}
print("AUDIT_JSON="+json.dumps(summary,ensure_ascii=False,separators=(",",":")))
