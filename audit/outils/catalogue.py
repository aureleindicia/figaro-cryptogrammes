from collections import Counter, defaultdict
from copy import deepcopy
from datetime import date
from pathlib import Path
from urllib.parse import urljoin
import csv
import json
import re

from bs4 import BeautifulSoup
from lxml import html

from collecte import ROOT, BASE
from metadonnees import options

MULLER = ROOT / "sources/muller"
DATA = ROOT / "donnees"
AUX = ROOT / "consultation"
ANDROID = Path("/sdcard/Download/Figaro")
STATUSES = {"resolus": ("solved", "02_Resolus"), "non-resolus": ("unsolved", "03_Non_resolus")}
AUTHOR = re.compile(r"\(\s*(?:(?:ae|ap|dm|jc|jg|mb|mvdb|pych)(?:\s*[/,+&]\s*|\s+)?)*\s*\)", re.I)

def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

def records(path, rows):
    with path.open("w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False)+"\n")

def read(path):
    raw = path.read_bytes()
    return raw.decode("cp1252")

def cells(tr):
    return tr.xpath("./td|./th")

def text(node):
    copy = deepcopy(node)
    for br in copy.xpath(".//br"):
        br.tail = "\n" + (br.tail or "")
    result = re.sub(r"[ \t]+", " ", copy.text_content())
    return "\n".join(line.strip() for line in result.splitlines()).strip()

def fragment(node):
    # Preserve the editorial typography and embedded tables.
    return re.sub(r"^<td[^>]*>|</td>$", "", html.tostring(node, encoding="unicode", with_tail=False))

def strip_parts(node, expr):
    copy = deepcopy(node)
    for element in copy.xpath(expr):
        element.drop_tree()
    return copy

def tables(node):
    return [[[dict(texte=text(cell), rowspan=cell.get("rowspan"), colspan=cell.get("colspan"))
              for cell in cells(tr)] for tr in table.xpath("./tr|./tbody/tr|./thead/tr|./tfoot/tr")]
            for table in node.xpath(".//table")]

def parse_rows(path):
    source = read(path)
    tree = html.fromstring(source)
    output = {}
    for tr in tree.xpath('//tr[td[@width="25%"]]'):
        metadata, content, system = cells(tr)
        image, = metadata.xpath(r'.//img[starts-with(@src,"18") or starts-with(@src,"1900/")]')
        file = image.get("src")
        label = metadata.xpath("./b")[0].text_content()
        day, month, year = map(int,re.search(r"(\d+)\.(\d+)\.(\d+)", label).groups())
        assert file not in output
        assert file == image.getparent().get("href")
        date_iso = date(year,month,day).isoformat()
        cleaned = strip_parts(content, './/a[starts-with(@href,"mailto:")]')
        comment_nodes = cleaned.xpath("./i")
        # The source uses a trailing italic element for editorial comments.
        comment = text(comment_nodes[-1]) if comment_nodes else ""
        plain = strip_parts(cleaned, "./i[last()]")
        plain_text = text(plain)
        author = re.search(r"(\([a-zA-Z/, +&]*\))\s*$",plain_text)
        credit = author.group(1) if author and (AUTHOR.fullmatch(author.group(1)) or comment_nodes) else ""
        if credit:
            plain_text = plain_text[:author.start()].strip()
        if not re.search(r"\w", plain_text):
            plain_text = ""
        method = text(strip_parts(system, ".//table"))
        output[file] = dict(image=file, date=date_iso, date_source=label,
            url_image=urljoin(BASE,file), texte_clair=plain_text or None,
            commentaire=comment or None, credit=credit.strip("()").strip() or None,
            methode=method or None, tables=tables(system),
            texte_commentaire_html=fragment(cleaned), methode_html=fragment(system),
            liens=[urljoin(BASE,a.get("href")) for node in (cleaned,system) for a in node.xpath(".//a[@href]")],
            images_associees=[urljoin(BASE,a.get("src")) for node in (cleaned,system) for a in node.xpath(".//img[@src]")])
    declared, = re.findall(r"(\d+) occurrences?",source)
    assert int(declared) == len(output), (path,declared,len(output))
    return output

def export_utf8(source, target, page, folder=None):
    target.mkdir(parents=True,exist_ok=True)
    encoding_source = read(source)
    normalized = re.sub(r"charset\s*=\s*iso-8859-1", "charset=utf-8", encoding_source, flags=re.I)
    if not re.search(r"<meta[^>]+charset",normalized,re.I):
        normalized = re.sub(r"<head>", '<head><meta charset="utf-8">',normalized,count=1,flags=re.I)
    def rewrite(match):
        tag, link = match.groups()
        if re.match(r"\d{4}/", link) and link != "1899/prix.jpg":
            url = ("../../../../images/" if folder else "../../images/")+link
        elif link in ("index.php","codes.php"):
            url = ("../../" if folder else "") + link + ".html"
        elif link in ("contribuer.html","remarques.html","stat.html"):
            url = ("../../" if folder else "") + link
        elif (MULLER/link).is_file() and not link.startswith("../"):
            url = ("../../../sources/muller/" if folder else "../sources/muller/")+link
        else:
            url = urljoin(BASE,link)
        return tag+'="'+url+'"'
    normalized = re.sub(r'\b(src|href|background)=["\']?([^\s"\'>]+)["\']?', rewrite, normalized, flags=re.I)
    normalized = normalized.replace('action="annonces.php"',f'action="{BASE}annonces.php"')
    (target/page).write_text(normalized,encoding="utf-8")
    soup = BeautifulSoup(encoding_source, "html.parser")
    if not folder:
        return None
    (target/"text.txt").write_text(soup.get_text("\n",strip=True),encoding="utf-8")
    raw_tables = []
    for table in soup.find_all("table"):
        raw_tables.append([[cell.get_text(" ",strip=True) for cell in row.find_all(["td","th"])]
                           for row in table.find_all("tr") if row.find(["td","th"])])
    dump(target/"tables.json",raw_tables)
    return raw_tables

def codes():
    tree = html.fromstring(read(MULLER/"codes.php.html"))
    rows = []
    for tr in tree.xpath('//table[@cellpadding="8"]/tr')[1:]:
        order,name,description,table,count,ident = cells(tr)
        rows.append(dict(ordre=text(order),nom=text(name),description=text(description),
                         table_html=fragment(table), tables=tables(table),
                         occurrences=text(count), identifiants=text(ident),
                         liens=[urljoin(BASE,a.get('href')) for a in tr.xpath('.//a[@href]')]))
    dump(DATA/"systemes.json",rows)
    return rows

def memberships(field, directory):
    memberships = defaultdict(list)
    issues = []
    for index,(value,label) in enumerate(options(field)):
        if value == "0":
            continue
        try:
            rows = parse_rows(MULLER/directory/f"{index:03d}.html")
        except (OSError,ValueError,AssertionError) as error:
            issues.append([value,label,str(error)])
            continue
        for file in rows:
            memberships[file].append({"valeur":value,"libelle":label})
    return memberships, issues

def main():
    by_system, systems_errors=memberships("systeme","systemes")
    by_ident, id_errors=memberships("auteur","identifiants")
    catalogue = {}
    counts = []
    changes = []
    compared = []
    for year in range(1875,1901):
        union = parse_rows(MULLER/"tous"/f"{year}.html")
        filtered = {}
        for status,(old_folder,copy_folder) in STATUSES.items():
            p = MULLER/status/f"{year}.html"
            original = ROOT.parent/old_folder/str(year)
            copy = ANDROID/copy_folder/str(year)
            target = AUX/status/str(year)
            raw_tables = export_utf8(p,target,"original.html",status)
            compared.append(dict(annee=year,statut=status,
                comparaison_web={f: (original/f).read_bytes()==p.read_bytes() for f in ("original.html",)},
                comparaison_android={f: (original/f).read_bytes()==(copy/f).read_bytes()
                                     for f in ("original.html","text.txt","tables.json")},
                texte_corrige=(original/"text.txt").read_bytes()!=(target/"text.txt").read_bytes(),
                tables_corrigees=json.loads((original/"tables.json").read_text())!=raw_tables))
            for file,row in parse_rows(p).items():
                assert file not in filtered and file not in catalogue
                assert row == union[file], file
                assert row["date"].startswith(str(year))
                if status == "resolus":
                    level = "resolu_selon_source" if row["texte_clair"] else "resolu_source_sans_texte_clair"
                elif row["texte_clair"]:
                    level = "partiel_texte_publie"
                else:
                    level = "sans_texte_clair_publie"
                row.update(statut_source=status, classement=level, archive_source=f"sources/muller/{status}/{year}.html",
                           systemes_source=by_system.get(file,[]), identifiants_source=by_ident.get(file,[]),
                           gallica_date=f"https://gallica.bnf.fr/ark:/12148/cb34355551z/date{row['date'].replace('-','')}")
                filtered[file] = row
        assert set(filtered)==set(union)
        catalogue.update({file:filtered[file] for file in union})
        counts.append({"annee":year,"total":len(union),**Counter(row["classement"] for row in filtered.values())})
    codes_data = codes()
    for page in ("index.php.html","codes.php.html","remarques.html","stat.html","contribuer.html"):
        export_utf8(MULLER/page,AUX,page)
    records(DATA/"annonces.jsonl",catalogue.values())
    dump(DATA/"comparaison-exports.json",compared)
    dump(DATA/"bilan-catalogue.json",dict(annees=counts, systemes=len(codes_data),
                    systemes_erreurs=systems_errors, identifiants_erreurs=id_errors,
                    references_systeme=len(by_system), references_identifiant=len(by_ident),
                    systemes_hors_corpus=sorted(set(by_system)-set(catalogue)),
                    identifiants_hors_corpus=sorted(set(by_ident)-set(catalogue))))
    with (DATA/"annonces.csv").open("w",encoding="utf-8",newline="") as file:
        keys = ["image","date","statut_source","classement","texte_clair","commentaire","credit","methode","tables",
                "systemes_source","identifiants_source","gallica_date","url_image"]
        writer = csv.DictWriter(file,fieldnames=keys,extrasaction="ignore")
        writer.writeheader()
        for row in catalogue.values():
            writer.writerow({k: json.dumps(v,ensure_ascii=False) if isinstance(v,list) else v for k,v in row.items()})

if __name__ == "__main__":
    main()
