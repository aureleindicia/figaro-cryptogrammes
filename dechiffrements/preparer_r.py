"""Convertit les symboles R. de longueur variable en symboles pour le recuit."""
import re
from collections import Counter
from itertools import chain
from pathlib import Path

source = Path(__file__).resolve().parent / "preuves/entree-R-1879.txt"
tokens = [
    re.findall(r"0+[1-9]|[1-9]|0+", group)
    for group in source.read_text(encoding="utf8").split()
]
alphabet = Counter(chain.from_iterable(tokens))
codes = {token: chr(65 + rank) for rank, (token, _) in enumerate(alphabet.most_common())}
print(" ".join("".join(codes[token] for token in group) for group in tokens))
