from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
import csv
import json
import re
import unicodedata
from zipfile import ZipFile, ZIP_DEFLATED

from collecte import ROOT

DATA = ROOT / "donnees"
BNF = ROOT / "sources/bnf"
ISSUE = re.compile(r"^(18(?:7[5-9]|[89]\d)|1900)/(\d{8})/[^/]+\.metadata\.fulltext\.json$")
HEADINGS = re.compile(r"\b(?:petite\s+correspondance|correspondances?\s+(?:personnelles?|particulieres?)|arrivees\s*[-–—. ]+\s*departs\s*[-–—. ]+\s*renseignements)\b",re.I)

def fold(value):
    return "".join(c for c in unicodedata.normalize("NFD",value) if not unicodedata.combining(c))

def jsonlines(file):
    with file.open(encoding="utf-8") as stream:
        yield from map(json.loads,stream)

def write_csv(file, rows):
    with file.open("w",encoding="utf-8",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def index_issues(archive, subset_path):
    issues = defaultdict(list)
    member_count = 0
    with ZipFile(archive) as full, ZipFile(subset_path, "w", compression=ZIP_DEFLATED, compresslevel=4) as subset:
        for member in full.namelist():
            matched=ISSUE.fullmatch(member)
            if not matched:
                continue
            original=full.read(member)
            row=json.loads(original)
            parsed_date, = row["date"]
            arks = [url.replace("http://","https://",1) for url in row["source"] if "gallica.bnf.fr/ark:/" in url]
            contents = "\n".join(row.get("contentAsText", []))
            headings = sorted(set(m.group() for m in HEADINGS.finditer(fold(contents))))
            issues[parsed_date].append(dict(date=parsed_date, fascicule_gallica="; ".join(arks),
                numero=" / ".join(row.get("description",[])).replace("\n"," "), ocr=" / ".join(row.get("format",[])),
                rubrique_ocr="; ".join(headings), fichier_ocr=member, longueur_ocr=len(contents)))
            subset.writestr(member, original)
            member_count+=1
        subset.writestr("le_figaro.metadata.json", full.read("le_figaro.metadata.json"))
    return issues,member_count

def main():
    issues,n = index_issues(BNF/"le_figaro.zip", BNF/"Le-Figaro-OCR-1875-1900.zip")
    source = list(jsonlines(DATA/"annonces.jsonl"))
    date_counts = Counter(row["date"] for row in source)
    baseline = date(1875,1,1)
    calendar = []
    for offset in range((date(1901,1,1)-baseline).days):
        day = (baseline+timedelta(days=offset)).isoformat()
        for issue in issues.get(day) or [{}]:
            calendar.append(dict(date=day, annonces_repertoriees=date_counts[day],
                 fascicule_gallica=issue.get("fascicule_gallica",""), numero=issue.get("numero",""),
                 ocr=issue.get("ocr",""), rubrique_ocr=issue.get("rubrique_ocr",""),
                 fichier_ocr=issue.get("fichier_ocr",""), longueur_ocr=issue.get("longueur_ocr","")))
    joined = []
    for row in source:
        candidates = issues[row["date"]]
        joined.append(dict(image=row["image"], date=row["date"],
           fascicules_gallica=" | ".join(item["fascicule_gallica"] for item in candidates),
           taille_ocr=" | ".join(str(item["longueur_ocr"]) for item in candidates),
           rubrique_ocr=" | ".join(item["rubrique_ocr"] for item in candidates),
           fichiers_ocr=" | ".join(item["fichier_ocr"] for item in candidates),
           etat="fascicule_du_meme_jour" if candidates else "date_absente_de_l_export_BnF"))
    write_csv(DATA/"fascicules-bnf.csv",calendar)
    write_csv(DATA/"annonces-vers-bnf.csv", joined)
    summary = dict(fascicules=n, jours_calendaires=len({r["date"] for r in calendar}),
                   jours_couverts=sum(bool(rows) for rows in issues.values()), dates_annonces=len(date_counts),
                   annonces_liees=sum(r["etat"]=="fascicule_du_meme_jour" for r in joined),
                   annonces_rubrique_ocr=sum(bool(r["rubrique_ocr"]) for r in joined),
                   fascicules_rubrique_ocr=sum(bool(r["rubrique_ocr"]) for r in calendar),
                   dates_annonces_absentes={d:date_counts[d] for d in sorted(date_counts) if not issues[d]})
    (DATA/"bilan-bnf.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print(summary)

if __name__ == "__main__":
    main()
