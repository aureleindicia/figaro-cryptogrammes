"""Fetch original page images via documented public BnF IIIF routes, no OCR."""
import hashlib, json, time, urllib.error, urllib.request, io
from pathlib import Path
from PIL import Image
OUT=Path("/kaggle/working")
TARGETS=[("18820402","bpt6k278157z",3),("18820407","bpt6k278162d",4)]
results=[]
for date,ark,page in TARGETS:
    url=f"https://gallica.bnf.fr/iiif/ark:/12148/{ark}/f{page}/full/3000,/0/native.jpg"
    row=dict(date=date,ark=ark,page=page,url=url)
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Figaro historical research (public IIIF)"}),timeout=45) as r:
            data=r.read(30*1024*1024)
            row["http_status"]=r.status
        im=Image.open(io.BytesIO(data));im.verify()
        im=Image.open(io.BytesIO(data));row["size"]=list(im.size)
        row["sha256"]=hashlib.sha256(data).hexdigest()
        filename=f"{date}-f{page}.jpg";(OUT/filename).write_bytes(data);row["filename"]=filename
    except Exception as e:
        row["error"]=repr(e)
        if isinstance(e,urllib.error.HTTPError):row["http_status"]=e.code
    results.append(row)
    time.sleep(2)
(OUT/"originals_access.json").write_text(json.dumps(results,indent=2))
print(json.dumps(results))
