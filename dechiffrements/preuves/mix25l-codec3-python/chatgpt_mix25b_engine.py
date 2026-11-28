"""Test-only StrictScope shim; MIX25l solver sources remain unmodified."""
class StrictScope:
    def __init__(self, archive):
        self.ids=set(archive.get("image_ids",()))
        self.stems=set()
        self.aliases=set()
        self.ciphers=set()
        self.texts=set()
    def blocked(self, row):
        image=row.get("image","")
        return not isinstance(image,str) or not image or "VTA" in image.upper()
