"""Rejoue le déchiffrement des transcriptions et vérifie leurs références."""
import csv
import hashlib
import json
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ALPHABET_SANS_W = "abcdefghijklmnopqrstuvxyz"


def corpus():
    if (ROOT / "images").is_dir():
        return ROOT / "audit/donnees", ROOT / "images"
    return ROOT / "Audit/donnees", ROOT / "01_Cryptogrammes"


DONNEES, IMAGES = corpus()
ANNONCES = {
    Path(row["image"]).stem: row
    for row in map(json.loads, (DONNEES / "annonces.jsonl").read_text(encoding="utf8").splitlines())
}
SYSTEMES = {
    row["nom"]: row
    for row in json.loads((DONNEES / "systemes.json").read_text(encoding="utf8"))
}


def mapping(cle):
    if cle == "AIM-Landais":
        return {
            "15a28": "ajustement", "50a5": "baiser", "61.21": "bidet",
            "102.2": "châsse", "163a17": "demi", "258a17": "gelée",
            "329.25": "lèvre", "353.12": "merci", "373.3": "neuf",
            "400.10": "partout", "401a19": "pâté", "406a7": "pensée",
            "411a6": "petit", "437.6": "probable", "448.14": "quatre",
            "534.23": "tendrement", "535a24": "terrine", "565.21": "vendredi",
            "575a4": "vous",
        }
    if cle == "DJA-point-virgule":
        table = mapping("DJA")
        return table | {"2;": table["2,"], "8;": table["8,"]}
    if cle == "DJA-o":
        return mapping("DJA") | {"o": "r"}
    if cle == "DIX-soignez":
        return mapping("DIX") | {"s": "g", "5": "z"}
    if cle == "5-1875":
        signes = "0 1 2 3 4 5 7 8 9 11 13 17 20 24".split()
        return dict(zip(signes, "remuaoitnpvqcd", strict=True)) | {"28": "⟨28⟩", "57": "⟨57⟩"}
    if cle == "4747":
        return {str(i): lettre for i, lettre in enumerate(ALPHABET_SANS_W, 3)}
    if cle == "CHERY-1889":
        return {str(n): ALPHABET_SANS_W[(n - 12) % len(ALPHABET_SANS_W)]
                for n in range(1, len(ALPHABET_SANS_W) + 1)}
    if cle == "18800803-plus":
        return mapping("18800803") | {"z": "b", "t": "k"}
    if cle == "J-E-1880":
        return dict(zip("bdfgjklnopqtvwxz", "cfhimnorstuaevjp", strict=True))
    if cle == "E-G-1893":
        signes = "7 14 18 19 25 26 27 28 29".split()
        return dict(zip(signes, "einorstuv", strict=True))
    if cle == "12-1885":
        return dict(zip("dfgijloqru", "jomsuirtae", strict=True))
    if cle == "47-18790810":
        return mapping("47") | {"j": "k"}
    if cle == "47-numerique":
        return {str(n): lettre for n, lettre in enumerate(ALPHABET_SANS_W, 7)}
    if cle == "7-complet-1880":
        signes = [str(num) for num in (*range(8, 33, 2), *range(31, 6, -2))]
        return dict(zip(signes, "abcdefghijklmnopqrstuvwxyz", strict=True))
    if cle == "FL-1895":
        return dict(zip("1 2 3 4 5 6 8 9 10 11 13 15 16 18 19 22 23".split(),
                        "notrepuisacmfldhb", strict=True))
    if cle in ("VTA-1877", "VTA-1877-6nov"):
        signes = "h d x m 5 p 2 f t s y o l 4 8 v 9 + n r 7 e 6 u q 0 c 3 g 1 a"
        table = dict(zip(signes.split(), "yuoandtwihpcrselfmbgevkifcrsltq", strict=True))
        if cle == "VTA-1877-6nov":
            table["u"] = "k"
        return table
    if cle == "AVRIL-initiales":
        return {str(i): lettre for i, lettre in enumerate("abcdefghijklmnopqrstuvwxyz", 1)}
    if cle == "R-1879":
        signes = "9 7 08 09 05 3 001 03 002 2 6 04 1 5 003 02 01 8 06 4 07"
        return dict(zip(signes.split(), "eirsnatludomcbvjgfphq", strict=True)) | {"h": "h", "x": "x"}
    if cle == "LC15":
        return dict(zip("9670mo3g5iu82dyshptqalnr4b", "trisesanmgjplumbcdoxqhzffg", strict=True))
    if cle == "Pierre":
        return {c: c for c in "cdghlmnqrstvyz"} | dict(zip("bfpjkx", "aeojiu", strict=True))
    if cle == "numeros-1887":
        return dict(zip("misna42jekohb586prgc3vdl", "tenvboaismfchrdujoylkwpe", strict=True))
    if cle == "miroirGO":
        return {c: chr(97 + (23-i) % 26) for i, c in enumerate("abcdefghijklmnopqrstuvwxyz")} | {"z": "a"}
    if cle == "voyelles-Iy":
        return {c: c for c in "bcdfghjklmnpqrstvwxyz"} | dict(zip("12345", "aeiou", strict=True))
    if cle == "42-hybride":
        return mapping("42") | {"o": "l", "b": "e", "B": "p", "Q": "s"}
    if cle == "42-1881":
        return mapping("42") | {"a": "g", "o": "l", "q": "s"}
    if cle == "Lili-1890":
        return mapping("222a") | {"0": "n"}
    if cle == "ZZ1-enrichie":
        return mapping("ZZ1") | {"p": "h", "t": "y"}
    if cle == "B-correspondance":
        return dict(zip("0123456789", "ulmnrsaeio", strict=True)) | {c: c for c in "bcdfghjpstvxz"}
    if cle == "42bis":
        return mapping("42b") | {"a": "g", "o": "l"}
    if cle == "42bis-q":
        return mapping("42bis") | {"q": "s"}
    if cle == "42bis-18820309":
        return mapping("42bis") | {"9": "y", "b": "e"}
    if cle == "Y7-nov":
        alphabet = ALPHABET_SANS_W
        return {c: alphabet[(i+14) % len(alphabet)] for i, c in enumerate(alphabet)} | {"3": "m"}
    table = SYSTEMES[cle]["tables"][0]
    return {
        token: clair["texte"]
        for chiffre, clair in zip(*table)
        for token in chiffre["texte"].split("/")
        if chiffre["texte"] != "chiffré" and clair["texte"]
    }


V_JOURS = {
    "abo": "mardi",
    "aco": "mercredi",
    "ado": "jeudi",
    "afo": "vendredi",
    "ago": "samedi",
    "ajo": "dimanche",
}

V_CESAR = frozenset("yhliony muay mudy utay zuvly zyl zlcmyol wbuox xicanm hycay pcyh vihbyom lyjim".split())
P_CESAR = frozenset(("sdagotk", "oazctqdu", "ymdcquemf"))


def decode_louis_paris(chiffre):
    cases = {
        (int(ligne["page"]), int(ligne["ligne"]), int(ligne["colonne"])): ligne["entree"]
        for ligne in read_tsv(HERE / "preuves/louis-paris-cases.tsv")
    }

    def lire(match):
        groupe = match[0]
        if len(groupe) != 5:
            return f"⟨{groupe}⟩"
        position = (int(groupe[:2]) - 1, int(groupe[2:4]), (int(groupe[4]) + 4) % 10)
        return cases[position]

    return re.sub(r"\d+", lire, chiffre)


def decode(cle, chiffre):
    if cle == "Louis-PARIS":
        return decode_louis_paris(chiffre)
    if cle == "abrégé":
        return chiffre
    if cle in ("2-1898", "alphabet-decale", "4747", "5-1875"):
        rang = 2
        if cle == "alphabet-decale":
            signature = re.match(r"⟦([1-9][0-9]*)\.⟧ ", chiffre)
            if signature is None:
                raise ValueError("Signature numérique absente de la transcription.")
            rang = int(signature[1])
        table = (mapping(cle) if cle in ("4747", "5-1875") else
                 {str(i): lettre for i, lettre in enumerate("abcdefghijklmnopqrstuvwxyz", rang)})

        def lire_groupe(match):
            groupe = match[0]
            if groupe.startswith("⟦"):
                return groupe[1:-1]
            return "".join(table[nombre] for nombre in groupe.split())

        clair = re.sub(r"⟦[^⟧]*⟧|[0-9]+(?: [0-9]+)*", lire_groupe, chiffre)
        return clair.replace(" / ", " ") if cle == "4747" else clair
    if cle in ("47-signature", "47-numerique"):
        fin = re.search(r"\b(?:1847|8471|4718|7184)\.$", chiffre)
        if not fin:
            raise ValueError("Signature 47 absente de la transcription.")
        corps = chiffre[:fin.start()].rstrip()
        signature = decode("47", fin[0])
        if cle == "47-signature":
            return f"⟨{corps}⟩ {signature}"
        table = mapping(cle)

        def lire_groupe(match):
            groupe = match[0]
            signes = re.findall(r"1[0-9]|2[0-9]|3[01]|[789]", groupe)
            if "".join(signes) != groupe:
                raise ValueError(f"Groupe numérique incompatible avec la clé 47 ({groupe}).")
            return "".join(table[signe] for signe in signes)

        return f"{re.sub(r'[0-9]+', lire_groupe, corps)} {signature}"
    if cle == "AIM-Landais":
        table = mapping(cle)
        return re.sub(r"\d+[.a]\d+|(?<!\w)[bdmprx](?!\w)",
                      lambda match: table.get(match[0], f"⟨{match[0]}⟩"), chiffre)
    if cle == "Mm-alternance":
        letters = chiffre.lower().rstrip(".")
        return letters[::2] + " / " + letters[1::2][::-1]
    if cle == "miroir-SALAM":
        return " ".join(token[1:-1] if token.startswith("⟦") else token[::-1]
                        for token in re.findall(r"⟦[^⟧]*⟧|\S+", chiffre))
    if cle == "CHERY-1889":
        table = mapping(cle)
        return re.sub(r"[0-9]+|[.^]", lambda match:
                      "" if match[0] in ".^" else table.get(match[0], f"⟨{match[0]}⟩"),
                      chiffre.lower())
    if cle == "V-jours":
        return " ".join(V_JOURS.get(token, f"⟨{token}⟩")
                        for token in chiffre.lower().split())
    if cle in ("V-1896", "P-1896-YMS"):
        if cle == "V-1896":
            alphabet = "abcdefghijklmnopqrstuvwxyz"
            correspondances = dict(zip(alphabet, alphabet[6:] + alphabet[:6], strict=True))
            mots, calendrier = V_CESAR, V_JOURS
        else:
            correspondances = mapping("YMS")
            mots, calendrier = P_CESAR, {}
        decalage = str.maketrans(correspondances)

        def lire_mot(match):
            mot = match[0]
            if mot.startswith("⟦"):
                return mot[1:-1]
            code = mot.lower()
            if code in calendrier:
                return calendrier[code]
            if code in mots:
                return code.translate(decalage)
            return f"⟨{mot}⟩"

        return re.sub(r"⟦[^⟧]*⟧|[^\W\d_]+", lire_mot, chiffre)
    if cle == "25-alterne-reprise":
        premier, nom, suite = chiffre.split(maxsplit=2)
        debut = decode("25-alterne-2", f"{premier} {nom}")
        return f"{debut} {decode('25-alterne-2', suite)}"
    if cle in ("25-alterne-2", "25-alterne-3"):
        alphabet = ALPHABET_SANS_W
        shift = int(cle[-1])
        plain = []
        for symbol in chiffre.lower():
            if symbol in alphabet:
                plain.append(alphabet[(alphabet.index(symbol) - shift) % len(alphabet)])
                shift = 5 - shift
            else:
                plain.append(symbol)
        return "".join(plain)

    table = mapping(cle)
    tokens = "|".join(re.escape(x) for x in sorted(table, key=len, reverse=True))
    if cle == "R-1879":
        tokens = r"0*[1-9]|0+"
    garder_casse = cle == "42-hybride"
    autres_signes = r"[A-Za-z0-9]" if garder_casse else r"[a-z0-9]"
    pattern = re.compile(f"{tokens}|{autres_signes}")
    return "".join(
        part[1:-1] if part.startswith("⟦") else pattern.sub(
            lambda match: table.get(match[0], f"⟨{match[0]}⟩"),
            part if garder_casse else part.lower(),
        )
        for part in re.split(r"(⟦[^⟧]*⟧)", chiffre)
    )


def read_tsv(path):
    with path.open(encoding="utf8", newline="") as data:
        return list(csv.DictReader(data, delimiter="\t"))



def decode_fl(ident, chiffre, segments):
    table = mapping("FL-1895")
    tokens = chiffre.split()
    records = segments[ident]
    if tokens != [item["groupe_imprime"] for item in records]:
        raise ValueError(f"Groupes FL divergents pour {ident}")
    result = []
    for item in records:
        imprime, texte = [], []
        for signe in item["signes"].split():
            if signe.startswith("⟦") and signe.endswith("⟧"):
                imprime.append(signe[1:-1])
                texte.append(signe[1:-1])
            else:
                imprime.append(signe)
                if signe not in {".", "’"}:
                    texte.append(table.get(signe, signe))
        if "".join(imprime) != item["groupe_imprime"].lower():
            raise ValueError(f"Découpage FL divergent pour {ident}")
        plain = "".join(texte)
        if plain != item["clair"]:
            raise ValueError(f"Clair FL divergent pour {ident}")
        result.append(plain)
    return " / ".join(result)


def rechiffrer_pierre(plain):
    voyelles = {lettre: signe for signe, lettre in mapping("Pierre").items()
                if signe != lettre}
    return lettres_ascii(plain).translate(str.maketrans(voyelles))


def lettres_ascii(text):
    return "".join(re.findall("[a-z]", unicodedata.normalize("NFD", text.lower())))


NUMERIQUE_MIROIR = ("a", "jtu", "isv", "hrx", "gq", "fp", "eo", "dn", "cm", "bl")


def decode_numerique_miroir(chiffre, lecture, niveau):
    groupes = chiffre.split()
    mots = lecture.split()
    if len(groupes) != len(mots) or (niveau == "confirme" and "?" in mots):
        raise ValueError(f"Lecture numérique incomplète ou mal alignée ({chiffre}).")
    table = {lettre: str(i) for i, classe in enumerate(NUMERIQUE_MIROIR) for lettre in classe}
    resultat = []
    for groupe, mot in zip(groupes, mots, strict=True):
        if mot == "?":
            resultat.append(f"⟨{groupe}⟩")
            continue
        rechiffre = "".join(table[lettre] for lettre in reversed(mot))
        if rechiffre != groupe.replace("g", "9"):
            raise ValueError(f"Le groupe {groupe} ne se rechiffre pas depuis {mot}.")
        resultat.append(mot)
    return " ".join(resultat)


def generate():
    transcriptions = read_tsv(HERE / "transcriptions.tsv")
    validation = read_tsv(HERE / "validation.tsv")
    by_id = {item["image"]: item for item in validation}
    ids = {item["image"] for item in transcriptions}
    if len(ids) != len(transcriptions) or len(by_id) != len(validation) or ids != by_id.keys():
        raise ValueError("Les transcriptions et les validations doivent se correspondre une à une.")
    archives = {item["image"]: item["fascicules_gallica"] for item in read_archive_index()}
    fl_segments = {}
    for group in read_tsv(HERE / "preuves/fl-segmentation.tsv"):
        fl_segments.setdefault(group["image"], []).append(group)
    temoins_numeriques = {
        row["image"]: row for row in read_tsv(HERE / "preuves/numeriques-1887-1888.tsv")
    }
    lectures_numeriques = {
        row["image"]: row["lecture"] for row in read_tsv(HERE / "preuves/numeriques-1887-1888-lectures.tsv")
    }
    result = []
    for item in transcriptions:
        identifiant = item["image"]
        annonce = ANNONCES[identifiant]
        controle = by_id[identifiant]
        if annonce["statut_source"] != "non-resolus" or controle["niveau"] not in {"confirme", "partiel", "hypothese"}:
            raise ValueError(f"Statut invalide pour {identifiant}")
        image = annonce["image"]
        cle = item["cle"]
        if cle == "Pierre" and controle["niveau"] == "confirme":
            if rechiffrer_pierre(controle["lecture_editee"]) != lettres_ascii(item["chiffre"]):
                raise ValueError(f"Rechiffrement de Pierre divergent pour {identifiant}")
        facsimile_hash = hashlib.sha256((IMAGES / image).read_bytes()).hexdigest()
        if cle == "numerique-miroir":
            temoin = temoins_numeriques[identifiant]
            if item["chiffre"] != temoin["chiffre"] or facsimile_hash != temoin["sha256"]:
                raise ValueError(f"Témoin numérique divergent pour {identifiant}.")
            clair = decode_numerique_miroir(item["chiffre"], lectures_numeriques[identifiant],
                                           controle["niveau"])
        elif cle == "FL-1895":
            clair = decode_fl(identifiant, item["chiffre"], fl_segments)
        else:
            clair = decode(cle, item["chiffre"])
        result.append({
            "image": image,
            "date_muller": annonce["date"],
            "source": annonce["url_image"],
            "gallica": archives.get(image) or annonce["gallica_date"],
            "sha256": facsimile_hash,
            "classement_muller": annonce["classement"],
            "niveau": controle["niveau"],
            "cle": item["cle"],
            "chiffre": item["chiffre"],
            "clair_litteral": clair,
            "lecture_editee": controle["lecture_editee"],
            "note": controle["note"],
        })
    return result


def read_archive_index():
    with (DONNEES / "annonces-vers-bnf.csv").open(encoding="utf8", newline="") as data:
        return list(csv.DictReader(data))


if __name__ == "__main__":
    for row in generate():
        print(json.dumps(row, ensure_ascii=False))
