"""Generalist dataset gateway; only explicit specialized export bypasses it."""
from pathlib import Path
import json,re,unicodedata
from chatgpt_mix24_scope import specialized,is_vta

def canon(s):
    return "".join(re.findall("[A-Z0-9]+",unicodedata.normalize("NFKD",s.upper().replace("Œ","OE"))))

class Scope:
    def __init__(self,archive):
        self.ids=frozenset(archive["image_ids"])
        if len(self.ids)!=19 or len(archive["metadata"])!=19 or len(archive["catalogue"])!=19:
            raise ValueError("unexpected VTA snapshot; audit before training")
        self.texts=frozenset(canon(r[field]) for r in archive["metadata"]+archive["catalogue"]
                             for field in ("texte_clair","clair_litteral","lecture_editee")
                             if isinstance(r.get(field),str) and canon(r[field]))
        # A confirmed VTA variant appears as Valentin, not VTA, in the archive.
        # Quarantine matching signature aliases conservatively, without adding
        # them to the historical 19-record archive or claiming key identity.
        self.aliases=frozenset({"VALENTIN"})
        self.stems=frozenset(Path(i).stem.upper() for i in self.ids)
    def blocked_id(self,image):
        stem=Path(str(image)).stem.upper()
        return is_vta(image) or stem in self.stems or any(
            stem==a or stem.endswith("-"+a) for a in self.aliases)
    def blocked(self,row):
        return self.blocked_id(row.get("image","")) or specialized(row) or any(
            isinstance(row.get(f),str) and canon(row[f]) in self.texts
            for f in ("texte_clair","clair_litteral","lecture_editee"))
    def partition(self,rows):
        accepted,rejected=[],[]
        for r in rows: (rejected if self.blocked(r) else accepted).append(r)
        return accepted,rejected
    def cases(self,cases):
        """Refuse entire case if any ID/name belongs to VTA (no partial leakage)."""
        accepted,rejected={},{}
        for name,case in cases.items():
            ids=case.get("train_ids",[])+case.get("test_ids",[])
            bad=self.blocked_id(name) or any(self.blocked_id(i) for i in ids)
            (rejected if bad else accepted)[name]=case
        return accepted,rejected

def load_scope(root):
    return Scope(json.loads((Path(root)/"chatgpt_mix24_vta_specialized.json").read_text()))
