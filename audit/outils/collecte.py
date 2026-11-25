from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
import hashlib
import json
import re
import threading
import time

import requests

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://www.apprendre-en-ligne.net/crypto/Figaro/"
THREAD = threading.local()

def fetch(job):
    url, dest, payload, check = job
    if not hasattr(THREAD, "session"):
        THREAD.session = requests.Session()
        THREAD.session.headers.update({"User-Agent": "Mozilla/5.0", "Referer": BASE + "index.php"})
    result = {"url": url, "path": dest, "post": payload}
    for attempt in range(3):
        try:
            with THREAD.session.request("POST" if payload else "GET", url, data=payload, headers={"Content-Type":"application/x-www-form-urlencoded"} if isinstance(payload, str) else None, timeout=(10, 45)) as response:
                result.update(http=response.status_code, final_url=response.url, type=response.headers.get("Content-Type"))
                if response.status_code in (403, 404, 410):
                    raise ValueError(f"HTTP {response.status_code}")
                response.raise_for_status()
                data = response.content
            if check and not re.search(check, data, re.I):
                raise ValueError("Signature ou contenu attendu absent")
            target = ROOT / dest
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            result.update(taille=len(data), sha256=hashlib.sha256(data).hexdigest())
            result.pop("erreur", None)
            break
        except (requests.RequestException, ValueError) as error:
            result["erreur"] = str(error)
            if result.get("http") in (403, 404, 410):
                break
            time.sleep(2 ** attempt)
    return result

def run(jobs, name, workers=4):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        with (ROOT / "donnees" / f"collecte-{name}.jsonl").open("w", encoding="utf-8") as log:
            for result in pool.map(fetch, jobs):
                log.write(json.dumps(result, ensure_ascii=False) + "\n")
                log.flush()

def annual_jobs():
    for year in range(1875, 1901):
        for status, field in [("resolus", "break"), ("non-resolus", "unbreak"), ("tous", None)]:
            payload = dict(jour="0", mois="0", annee=str(year), auteur="0", auteur2="0",
                           systeme="0", decrypt="1", table="1", Valider="Afficher les petites annonces")
            payload.update({field: "1"} if field else {"break": "1", "unbreak": "1"})
            yield BASE + "annonces.php", f"sources/muller/{status}/{year}.html", payload, rb"\d+ occurrences"
    for page in ("index.php", "codes.php", "contribuer.html", "remarques.html", "stat.html",
                 "petite_corresp2.jpg", "affiche.jpg", "enveloppe.jpg", "carnet.png"):
        check = rb"<html" if page.endswith((".html", ".php")) else rb"^(?:\xff\xd8\xff|\x89PNG)"
        yield BASE + page, f"sources/muller/{page}.html" if page.endswith(".php") else f"sources/muller/{page}", None, check

if __name__ == "__main__":
    run(list(annual_jobs()), "muller")
