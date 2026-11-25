from pathlib import Path
from lxml import html

from collecte import ROOT, run
from ressources import PDF, ZIP, HTML

SOURCE = ROOT/"sources/bibliographie/codes"
jobs = [
    ("https://archive.org/download/cihm_00889/cihm_00889.pdf", "codes/Boucherville-1889.pdf", PDF),
    ("https://archive.org/download/cihm_00889/cihm_00889_djvu.txt", "codes/Boucherville-1889-OCR.txt", rb"[^\s]"),
    ("https://blogs.futura-sciences.com/lehning/2018/03/10/messages-chiffres-figaro-1890/", "etudes/Lehning-2018-original.html", HTML),
    ("https://openlibrary.org/books/OL563477M/Dictionnaire_abr%C3%A9viatif_chiffre%CC%81", "codes/Sittler-1879-OpenLibrary.html", HTML),
    ("https://www.hachettebnf.fr/livre/dictionnaire-pour-la-correspondance-telegraphique-secrete-2e-ed-9782011929815/", "codes/Brunswik-1869-HachetteBnF.html", HTML),
]
for fn,label in [
    ("Sittler-1879-Google-notice.html","Sittler-1879"),
    ("Louis-Google-notice.html","Louis-Dictionnaire-francais-chiffre"),
    ("Gallian-Google-notice.html","Gallian-1874"),
]:
    tree = html.fromstring((SOURCE/fn).read_bytes())
    for extension,check in [("pdf",PDF),("epub",ZIP)]:
        links=tree.xpath(f'//a[contains(@href,"/books/download/") and contains(@href,"output={extension}")]/@href')
        if links:
            jobs.append((links[0], f"codes/{label}.{extension}", check))

if __name__ == "__main__":
    run([(url, "sources/bibliographie/"+name, None, check) for url,name,check in jobs],"ouvrages")
