"""Génère le catalogue de consultation à partir des preuves."""
from collections import Counter
from pathlib import Path

from verifier import generate

TITRES = {
    "confirme": "Lectures confirmées",
    "partiel": "Lectures partielles",
    "hypothese": "Hypothèses à contrôler",
}


def cell(value):
    return value.replace("|", "\\|").replace("\n", " ")


def render(rows):
    counts = Counter(row["niveau"] for row in rows)
    lines = ["# Déchiffrements des petites annonces du Figaro", ""]
    for level, title in TITRES.items():
        lines += [
            f"## {title} ({counts[level]})", "",
            "| Annonce | Clé | Lecture | Réserve ou précision |",
            "|---|---|---|---|",
        ]
        for row in sorted(rows, key=lambda item: item["image"]):
            if row["niveau"] != level:
                continue
            label = Path(row["image"]).stem
            links = f"[{label}]({row['source']}) · [Gallica]({row['gallica']})"
            plain = row["lecture_editee"] or row["clair_litteral"]
            lines.append(f"| {links} | {row['cle']} | {cell(plain)} | {cell(row['note'])} |")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    print(render(generate()))
