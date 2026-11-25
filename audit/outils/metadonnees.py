from lxml import html
from collecte import BASE, ROOT, run

def options(name):
    tree = html.fromstring((ROOT/"sources/muller/index.php.html").read_bytes().decode("cp1252"))
    return [(o.get("value"), o.text_content().strip()) for o in tree.xpath(f'//select[@name="{name}"]/option')]

def jobs(name, label):
    for index, (value, _) in enumerate(options(name)):
        if value == "0":
            continue
        payload = dict(jour="0", mois="0", annee="0", auteur="0", auteur2="0",
                       systeme="0", **{"break": "1", "unbreak": "1", "decrypt": "1", "table": "1"}, Valider="Afficher les petites annonces")
        payload[name] = value.encode("cp1252")
        # The filter takes the historical Windows-1252 form encoding.
        from urllib.parse import urlencode
        yield BASE+"annonces.php", f"sources/muller/{label}/{index:03d}.html", urlencode(payload), rb"\d+ occurrences?"

if __name__ == "__main__":
    import sys
    name, label = sys.argv[1:]
    run(list(jobs(name,label)), label, workers=3)
