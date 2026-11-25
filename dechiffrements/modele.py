"""Construit un modèle français de quadrigrammes à partir d'ELTeC et des annonces publiées."""
import sys, zipfile, xml.etree.ElementTree as ET, json, re
from pathlib import Path
import numpy as np
from criblage import norm,root
def add(counts,txt,weight):
    clean=re.sub('[^a-z]+',' ',norm(txt)).strip()
    z=np.frombuffer(clean.encode(),dtype=np.uint8).astype('int32')
    z=np.where(z==32,26,z-97)
    if len(z)<4:return
    idx=((z[:-3]*27+z[1:-2])*27+z[2:-1])*27+z[3:]
    counts+=np.bincount(idx,minlength=len(counts))*weight
if __name__=='__main__':
    counts=np.zeros(27**4,dtype='int64')
    with zipfile.ZipFile(root/'audit/sources/bibliographie/langue/ELTeC-fra-v1.0.1.zip') as z:
        for n in z.namelist():
            if '/level1/' not in n or not n.endswith('.xml') or '/FRA' not in n:continue
            body=ET.fromstring(z.read(n)).find('.//{*}body')
            if body is not None:add(counts,' '.join(body.itertext()),1)
    src=[json.loads(l) for l in (root/'audit/donnees/annonces.jsonl').read_text().splitlines()]
    add(counts,' '.join(norm(r['texte_clair']) for r in src if r['texte_clair']),35)
    np.log(counts+0.35).astype('float32').tofile(sys.argv[1])
