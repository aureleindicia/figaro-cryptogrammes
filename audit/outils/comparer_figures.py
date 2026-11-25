from pathlib import Path
from pypdf import PdfReader
from PIL import Image, ImageOps
import numpy as np
import json

from collecte import ROOT

def fingerprint(image):
    grey = ImageOps.autocontrast(image.convert("L"))
    # Compare the shape of the typesetting after scaling to a common canvas.
    reduced = grey.resize((100, 24), Image.Resampling.LANCZOS)
    values = np.asarray(reduced, dtype=np.float32).reshape(-1)
    values -= values.mean()
    return values / max(float(np.linalg.norm(values)), 1)

if __name__ == "__main__":
    r=PdfReader(ROOT/"sources/bibliographie/etudes/HistoCrypt-2024-Figaro.pdf")
    paths=sorted((ROOT.parent/"images").rglob("*.jpg"))
    vectors=[]
    for p in paths:
        with Image.open(p) as im:
            vectors.append(fingerprint(im))
    matrix=np.stack(vectors)
    for page in (2,5):
        for index,x in enumerate(r.pages[page].images,1):
            scores = matrix @ fingerprint(x.image)
            best = np.argsort(scores)[-8:][::-1]
            print(page+68,index,[(p.parent.name+"/"+p.name,round(float(scores[i]),3)) for i in best if (p:=paths[i])])
