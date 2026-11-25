from pathlib import Path
from urllib.parse import urljoin
from lxml import html, etree
import requests

BASE = "https://transfert.bnf.fr/link/e88c3dfd-8bc4-4e1d-aa47-42633ec97615"
ROOT = Path(__file__).resolve().parents[1]

def form_fields(form):
    return {i.get("name"): i.get("value", "") for i in form.xpath('.//input[@type="hidden"]') if i.get("name")}

def listing(session, folder):
    start = session.get(BASE, timeout=20)
    start.raise_for_status()
    form = html.fromstring(start.content).xpath('//form[@id="fileList"]')[0]
    node = form.xpath(f'.//a[normalize-space(text())="{folder}"]')[0].get("id")
    action = urljoin(start.url, form.get("action"))
    data = form_fields(form)
    data.update({"javax.faces.partial.ajax":"true", "javax.faces.source":node, "javax.faces.partial.execute":"@all",
                 "javax.faces.partial.render":"breadcrumbForm fileList toolbarForm messages", node:node})
    response = session.post(action, data=data, headers={"Faces-Request":"partial/ajax","X-Requested-With":"XMLHttpRequest"}, timeout=20)
    response.raise_for_status()
    (ROOT/"sources/bnf"/f"europeana-{folder}.xml").write_bytes(response.content)
    xml = etree.fromstring(response.content)
    listing = html.fromstring(xml.xpath('//update[@id="fileList"]')[0].text)
    current = listing.xpath('//form[@id="fileList"]')[0]
    data = form_fields(current)
    data["javax.faces.ViewState"] = xml.xpath('//update[contains(@id,"javax.faces.ViewState")]/text()')[-1]
    return action, data, current

def get_archive(session, folder, file, stream=True):
    action, data, form = listing(session, folder)
    node = form.xpath(f'.//a[normalize-space(text())="{file}"]')[0].get("id")
    data[node] = node
    return session.post(action, data=data, stream=stream, timeout=(10,90))

if __name__ == "__main__":
    with requests.Session() as session:
        action, data, form = listing(session, "metadonnees")
        print([x.text_content().strip() for x in form.xpath('.//tr[td]')][:30], flush=True)
        with get_archive(session, "json", "le_figaro.zip") as response:
            print(response.status_code, response.headers, flush=True)
            response.raise_for_status()
            chunks=response.iter_content(1024*1024)
            first=next(chunks)
            print(len(first), first[:60], flush=True)
            if not first.startswith(b"PK\x03\x04"):
                raise ValueError("Archive ZIP attendue")
            dest=ROOT/"sources/bnf/le_figaro.zip"
            with dest.with_suffix(".part").open("wb") as stream:
                stream.write(first)
                for block in chunks:
                    stream.write(block)
                    if stream.tell() // 100_000_000 != (stream.tell()-len(block)) // 100_000_000:
                        print(stream.tell(), flush=True)
            dest.with_suffix(".part").replace(dest)
