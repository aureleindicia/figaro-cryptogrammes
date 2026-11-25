from pathlib import Path
from zipfile import ZipFile
from hashlib import file_digest
import csv
import json

from lxml import html
from pypdf import PdfReader
from collecte import ROOT

MIRROR = Path("/sdcard/Download/Figaro/Audit")
DATA = ROOT/"donnees"

def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream,"sha256").hexdigest()

def verify():
    checks = {}
    downloaded = []
    for p in sorted(DATA.glob("collecte-*.jsonl")):
        rows = list(map(json.loads,p.read_text().splitlines()))
        successes = [row for row in rows if "erreur" not in row]
        checks[p.name] = dict(reponses=len(rows), succes=len(successes))
        for row in successes:
            assert digest(ROOT/row["path"])==row["sha256"],row["path"]
        downloaded.extend(successes)
    pdfs={str(p.relative_to(ROOT)):len(PdfReader(p).pages) for p in (ROOT/"sources/bibliographie").rglob("*.pdf")}
    assert all(pdfs.values())
    zips={}
    for name in ("sources/bibliographie/langue/ELTeC-fra-v1.0.1.zip","sources/bnf/Le-Figaro-OCR-1875-1900.zip"):
        with ZipFile(ROOT/name) as z:
            assert z.testzip() is None
            zips[name]=len(z.namelist())
    for name in ("annonces.csv","annonces-vers-bnf.csv","dates-de-recherche.csv"):
        with (DATA/name).open(encoding="utf-8") as stream:
            assert sum(1 for row in csv.DictReader(stream))==4054,name
    for base in (ROOT,MIRROR):
        count=0
        for p in (base/"consultation").rglob("original.html"):
            tree=html.fromstring(p.read_text(encoding="utf-8"))
            for src in tree.xpath('//tr[td[@width="25%"]]/td[1]//img/@src'):
                assert (p.parent/src).is_file(),(p,src)
                count+=1
        assert count==4054
        for p in (base/"consultation").rglob("*"):
            if p.is_file():
                assert "\ufffd" not in p.read_text(encoding="utf-8"), p
    payload_files=0
    archives={}
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or p.name=="validation.json":
            continue
        rel=p.relative_to(ROOT)
        q=MIRROR/rel
        assert q.is_file(),q
        if p.is_relative_to(ROOT/"consultation") and p.name=="original.html":
            expected=p.read_text().replace("../../../../images/","../../../../01_Cryptogrammes/")
            assert expected==q.read_text(),q
        else:
            local_hash=digest(p)
            assert local_hash==digest(q),q
            if p.suffix==".zip" and p.is_relative_to(ROOT/"sources/bnf"):
                archives[p.name]=local_hash
        payload_files+=1
    report=dict(collectes=checks, reponses_recontrolees_par_sha256=len(downloaded), pdf_nombre_de_pages=pdfs,
                archives_zip_crc_verifie=zips, empreintes_archives_bnf=archives,
                liens_images_valides_par_copie=4054, fichiers_verifies_dans_les_deux_copies=payload_files)
    output=json.dumps(report,indent=2,ensure_ascii=False)+"\n"
    (DATA/"validation.json").write_text(output,encoding="utf-8")
    (MIRROR/"donnees/validation.json").write_text(output,encoding="utf-8")
    print("Livraison vérifiée",payload_files,"fichiers")

if __name__=="__main__":
    verify()
