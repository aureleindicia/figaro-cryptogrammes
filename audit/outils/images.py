from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from collections import defaultdict
import json
import re
import threading
import time

from PIL import Image, ImageOps
import requests

AUDIT = Path(__file__).resolve().parents[1]
LOCAL = AUDIT.parent / "images"
MOBILE = Path("/sdcard/Download/Figaro/01_Cryptogrammes")
BASE = "https://www.apprendre-en-ligne.net/crypto/Figaro/"
THREAD = threading.local()

def bits(pairs):
    return format(int("".join("1" if a > b else "0" for a, b in pairs), 2), "016x")

def examine(data):
    with Image.open(BytesIO(data)) as image:
        image.verify()
    with Image.open(BytesIO(data)) as image:
        image.load()
        grey = image.convert("L")
        extrema = grey.getextrema()
        if image.format == "JPEG" and not data.endswith(b"\xff\xd9"):
            raise ValueError("JPEG sans marqueur final")
        small = list(grey.resize((9, 8), Image.Resampling.LANCZOS).getdata())
        horizontal = bits((small[i], small[i+1]) for i in range(72) if i % 9 != 8)
        small = list(grey.resize((8, 9), Image.Resampling.LANCZOS).getdata())
        vertical = bits((small[i], small[i+8]) for i in range(64))
        return dict(format=image.format, largeur=image.width, hauteur=image.height,
                    niveaux=extrema, dhash=horizontal+vertical,
                    pixels_sha256=sha256(image.convert("RGB").tobytes()).hexdigest())

def scan(path):
    row = {"image": path}
    data = None
    for key, root in [("local", LOCAL), ("android", MOBILE)]:
        try:
            content = (root / path).read_bytes()
            row[key] = sha256(content).hexdigest()
            if key == "local":
                data = content
                row["taille"] = len(content)
        except OSError as error:
            row[key+"_erreur"] = str(error)
    if data is not None:
        try:
            row.update(examine(data))
        except (OSError, ValueError, SyntaxError) as error:
            row["decodage_erreur"] = str(error)
    return row

def verify_remote(path):
    if not hasattr(THREAD, "session"):
        THREAD.session = requests.Session()
        THREAD.session.headers["User-Agent"] = "Mozilla/5.0"
    row = {"image": path}
    for attempt in range(3):
        try:
            res = THREAD.session.get(BASE + path, timeout=(10, 30))
            row["http"] = res.status_code
            res.raise_for_status()
            data = res.content
            row.update(sha256=sha256(data).hexdigest(), taille=len(data))
            local = LOCAL / path
            if not local.exists() or sha256(local.read_bytes()).hexdigest() != row["sha256"]:
                examine(data)
                target = AUDIT / "corrections" / "images" / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                row["copie_source"] = str(target.relative_to(AUDIT))
            row.pop("erreur", None)
            time.sleep(0.15)
            break
        except (requests.RequestException, OSError, ValueError) as error:
            row["erreur"] = str(error)
            if row.get("http") in (403, 404, 410):
                break
            time.sleep(2 ** attempt)
    return row

def save(rows, dest):
    with dest.open("w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False)+"\n")
            stream.flush()

def paths(root):
    return {str(path.relative_to(root)) for path in root.rglob("*") if path.is_file()}

def online_paths():
    found = set()
    for page in (AUDIT / "sources/muller/tous").glob("*.html"):
        found.update(x.decode("ascii") for x in re.findall(rb'<img\s+src=["\']?(\d{4}/[^\s"\'>]+)', page.read_bytes(), re.I))
    return found

if __name__ == "__main__":
    import sys
    online = online_paths()
    local, mobile = paths(LOCAL), paths(MOBILE)
    inventory = set(json.loads((AUDIT.parent/"image_inventory.json").read_text()))
    if sys.argv[1:] == ["web"]:
        with ThreadPoolExecutor(max_workers=4) as pool:
            save(pool.map(verify_remote, sorted(online)), AUDIT/"donnees/images-web.jsonl")
    else:
        (AUDIT/"donnees/ecarts-inventaires.json").write_text(json.dumps({
            key: {"manquants": sorted(online-values), "en_plus": sorted(values-online)}
            for key, values in [("local",local),("android",mobile),("inventaire",inventory)]
        }, indent=2))
        save(map(scan, sorted(online|local|mobile)), AUDIT/"donnees/images-locales.jsonl")
