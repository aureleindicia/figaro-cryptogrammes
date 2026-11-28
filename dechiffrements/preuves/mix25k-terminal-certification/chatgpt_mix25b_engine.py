"""Test-only StrictScope shim; numeric/physical solver code remains unmodified."""
class StrictScope:
    def __init__(self, archive):
        self.ids=set(archive.get("image_ids",()))
        self.stems=set()
        self.aliases=set()
        self.ciphers=set()
        self.texts=set()
    def blocked(self, row):
        fields=[row.get("image",""),row.get("cle",""),row.get("family","")]
        fields.extend(row.get("systemes_source",[]) or [])
        fields.extend(row.get("identifiants_source",[]) or [])
        return any("VTA" in str(x).upper() or "VALENTIN" in str(x).upper() for x in fields)
