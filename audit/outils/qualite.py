from collections import Counter
from pathlib import Path
import itertools
import json

from PIL import Image, ImageDraw

from collecte import ROOT

DATA = ROOT/"donnees"
IMAGES = ROOT.parent/"images"

def read(name):
    return list(map(json.loads,(DATA/name).read_text(encoding="utf-8").splitlines()))

def sheet(path, files):
    width=1150
    canvas=Image.new("RGB",(width, len(files)*128),"#ffffff")
    draw=ImageDraw.Draw(canvas)
    for index,(label,file) in enumerate(files):
        with Image.open(IMAGES/file) as image:
            image.thumbnail((width-20,98))
            y=index*128
            draw.text((10,y+4),label, fill="black")
            canvas.paste(image,(10,y+23))
            draw.line((10,y+124,width-10,y+124), fill="#bbbbbb")
    canvas.save(path)

def main():
    local=read("images-locales.jsonl")
    web={r["image"]:r for r in read("images-web.jsonl")}
    dates=[r for r in read("annonces.jsonl") if not Path(r["image"]).name.startswith(r["date"].replace("-",""))]
    hashes=[int(r["dhash"],16) for r in local]
    pairs=[]
    for i,j in itertools.combinations(range(len(hashes)),2):
        distance=(hashes[i]^hashes[j]).bit_count()
        if distance<=10:
            a,b=local[i],local[j]
            pairs.append(dict(a=a["image"],b=b["image"],distance=distance,
                              rapport_a=a["largeur"]/a["hauteur"],rapport_b=b["largeur"]/b["hauteur"]))
    pairs.sort(key=lambda pair:pair["distance"])
    recap=dict(total=len(local), web=len(web), android_conformes=sum(r["local"]==r["android"] for r in local),
        web_conformes=sum(r["local"]==web.get(r["image"],{}).get("sha256") for r in local),
        erreurs_decodage=[r for r in local if "decodage_erreur" in r], formats=Counter(r["format"] for r in local),
        min_max={c:[min(r[c] for r in local),max(r[c] for r in local)] for c in ("largeur","hauteur","taille")},
        contraste_min=min(r["niveaux"][1]-r["niveaux"][0] for r in local),
        doublons_octets=len(local)-len({r["local"] for r in local}),
        doublons_pixels=len(local)-len({(r["largeur"],r["hauteur"],r["pixels_sha256"]) for r in local}),
        proches=pairs, dates_divergentes=[dict(image=r["image"],date_source=r["date"],date_nom=Path(r["image"]).name[:8]) for r in dates])
    (DATA/"bilan-images.json").write_text(json.dumps(recap,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    base=ROOT/"controle-visuel"
    base.mkdir(exist_ok=True)
    sheet(base/"dates-divergentes.png",[(r["date"]+" | "+r["image"], r["image"]) for r in dates])
    short=sorted(local,key=lambda r:r["hauteur"])[:8]
    low=sorted(local,key=lambda r:r["niveaux"][1]-r["niveaux"][0])[:8]
    sheet(base/"hauteurs-minimales.png",[(r["image"]+" | "+str(r["hauteur"])+" px",r["image"]) for r in short])
    sheet(base/"contrastes-les-plus-faibles.png",[(r["image"]+" | "+str(r["niveaux"]),r["image"]) for r in low])
    candidates=[(f"{p['distance']} bits | {p[k]}",p[k]) for p in pairs for k in ("a","b")]
    for index in range(0,len(candidates),12):
        sheet(base/f"images-proches-{index//12+1:02d}.png",candidates[index:index+12])

if __name__=="__main__":
    main()
