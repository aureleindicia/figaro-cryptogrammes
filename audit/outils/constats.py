from collections import Counter
import csv
import json
import re
from zipfile import ZipFile

from PIL import Image
from pypdf import PdfReader

from collecte import ROOT

DATA = ROOT/"donnees"
BNF_SOURCE = ROOT/"sources/bnf/le_figaro.zip"
LEHNING = "https://www.arcsi.fr/doc/jeux_mathematiques_2020/Les_messages_chiffres_du_Figaro_en_1890.pdf"

DATE_TESTS = {
    "1885/18850402-22.jpg": ("Gknpsb", "I am so sad"),
    "1886/18860624-52.jpg": ("Part san avo donné nouv", "cet aband"),
    "1889/18890210-MIG.jpg": ("Rassuré par", "551111"),
    "1891/18910103-M.jpg": ("Do rend v", "jsoenc"),
    "1895/18950110-Loute.jpg": ("ador a binto", "18 mile car"),
    "1897/18970122-70-71.jpg": ("dnauq iom sid", "ennodrap"),
    "1900/19000625-2.jpg": ("15 7 9 2 1 8 2 17", "9 2 13 7 5"),
}

def normalized(text):
    return re.sub(r"\W","",text.lower())

def issue(archive, date):
    key=date.replace("-","")
    try:
        bnf = json.loads(archive.read(f"{key[:4]}/{key}/{key}.metadata.fulltext.json"))
    except KeyError:
        return None, []
    ark = next(x.replace("http:","https:",1) for x in bnf["source"] if "gallica.bnf.fr" in x)
    return ark, "\n".join(bnf["contentAsText"]).splitlines()

def date_evidence(archive, date, terms):
    ark, lines = issue(archive,date)
    keys=[normalized(t) for t in terms]
    for line in lines:
        flat=normalized(line)
        if all(term in flat for term in keys):
            return ark, line
    return ark, None

def main():
    items=list(map(json.loads,(DATA/"annonces.jsonl").read_text(encoding="utf-8").splitlines()))
    by_image={r["image"]:r for r in items}
    evidence=[]
    with ZipFile(BNF_SOURCE) as archive:
        for name, terms in DATE_TESTS.items():
            row=by_image[name]
            src=row["date"]
            file=name.split("/")[1]
            file_date=f"{file[:4]}-{file[4:6]}-{file[6:8]}"
            ark1, excerpt1=date_evidence(archive,file_date,terms)
            ark2, excerpt2=date_evidence(archive,src,terms)
            matches=[(d,a) for d,a,t in [(file_date,ark1,excerpt1),(src,ark2,excerpt2)] if t]
            assert len(matches)<=1, name
            evidence.append(dict(image=name,date_muller=src,date_nom=file_date,
                date_corroborée_par_ocr=matches[0][0] if matches else None,
                fascicule_date_nom=ark1, fascicule_date_muller=ark2,
                indices_visibles=list(terms), extrait_ocr_date_nom=excerpt1, extrait_ocr_date_muller=excerpt2))
        supplement_ark, lines=issue(archive,"1890-01-12")
    (DATA/"dates-divergentes.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

    reviewed={r["image"]:r for r in evidence}
    list_fields=("image","date_muller","date_recherche","etat_date","gallica_fascicule_corroboré")
    with (DATA/"dates-de-recherche.csv").open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list_fields)
        writer.writeheader()
        for row in items:
            e=reviewed.get(row["image"])
            corroborated=(e or {}).get("date_corroborée_par_ocr")
            state="corroboree_par_ocr" if corroborated else "divergence_a_verifier" if e else "date_source"
            writer.writerow(dict(zip(list_fields, (row["image"], row["date"], corroborated or row["date"], state,
                e["fascicule_date_nom"] if corroborated and corroborated==e["date_nom"] else ""))))

    supplement=ROOT/"complements-au-catalogue"
    supplement.mkdir(exist_ok=True)
    pdf=PdfReader(ROOT/"sources/bibliographie/etudes/Lehning-Figaro-1890.pdf")
    figure=next(image.image for image in pdf.pages[0].images if image.image.size==(300,135))
    figure.crop((3,73,299,101)).save(supplement/"18900112-LILI-Lehning.png")
    excerpt=next(line for line in lines if "Vot pens ne me quitte pas" in line)
    rows=[r["image"] for r in items if r["date"]=="1890-01-12"]
    extra=dict(date="1890-01-12",identifiant="LILI",fichier="18900112-LILI-Lehning.png",
               statut="solution publiée pour le passage chiffré",
               provenance="Reproduction BnF dans Lehning, page 1, puis commentaire et solution publiés page 2.",
               source_etude=LEHNING,source_gallica=supplement_ark,extrait_OCR=excerpt,
               correspondance_muller="Aucune fiche LILI à cette date",autres_images_du_jour=rows)
    (supplement/"annonces.json").write_text(json.dumps([extra],ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Dates corroborées",[(r["image"],r["date_corroborée_par_ocr"]) for r in evidence])

if __name__=="__main__":
    main()
