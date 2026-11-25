from collecte import run
from ressources import HTML,PDF,ZIP

jobs = [
    ("https://archive.org/download/BR43743/BSG_BR43743.pdf", "traites/Delastelle-1893.pdf", PDF),
    ("https://archive.org/download/8VSUP3207b/8VSUP3207.pdf", "traites/Delastelle-1902.pdf", PDF),
    ("https://archive.org/download/lacryptographie00kercgoog/lacryptographie00kercgoog.pdf", "traites/Kerckhoffs-1883.pdf", PDF),
    ("https://archive.org/download/bub_gb_nST0CrtfIkEC/bub_gb_nST0CrtfIkEC.pdf", "lexiques/Landais-Petit-dictionnaire.pdf", PDF),
    ("https://archive.org/download/bub_gb_nST0CrtfIkEC/bub_gb_nST0CrtfIkEC_djvu.txt", "lexiques/Landais-Petit-dictionnaire-OCR.txt", rb"D[A-Z ]*I[A-Z ]*C[A-Z ]*T"),
    ("https://upload.wikimedia.org/wikipedia/commons/2/20/The_agony_column_of_the_%22Times%22_1800-1870_%28IA_agonycolumnoftim00clay%29.pdf", "etudes/Clay-Agony-Column.pdf", PDF),
    ("https://github.com/myersm0/deep-littre/releases/download/v0.3.0/littre.tei.xml.gz", "lexiques/Deep-Littre-v0.3.0.tei.xml.gz", rb"^\x1f\x8b"),
    ("https://github.com/myersm0/deep-littre/releases/download/v0.3.0/SHA256SUMS", "lexiques/Deep-Littre-v0.3.0-SHA256SUMS.txt", rb"[a-f0-9]{64}"),
    ("https://www.cijm.org/pdf/maths_express/2016_Maths_Societe_Express.pdf", "etudes/Lehning-CIJM-2016.pdf", PDF),
    ("https://www.arcsi.fr/doc/ARCSI-13es_rencontres_Lehning.pdf", "etudes/Lehning-ARCSI-rencontres.pdf", PDF),
    ("https://www.bibmath.net/forums/viewtopic.php?pid=104082", "etudes/Bibmath-Figaro.html", HTML),
    ("https://www.jmcvey.net/cable/boucher_1889/index.htm", "codes/Boucher-Boucherville-McVey.html", HTML),
    ("https://ep.liu.se/ecp/158/ecp19158.pdf", "etudes/DECODE-2019.pdf", PDF),
    ("https://www.de-crypt.org/", "etudes/DECRYPT.html", HTML),
    ("https://gallica.bnf.fr/ark:/12148/bpt6k9610980p.pdf", "codes/Gallian-Gallica.pdf", PDF),
    ("https://books.google.com/books?id=d0kIDWY86PEC", "codes/Gallian-Google-notice.html", HTML),
    ("https://books.google.com/books?id=sdKXD3rwCTUC", "codes/Louis-Google-notice.html", HTML),
    ("https://books.google.com/books?id=lFZ9RQuvWCMC", "codes/Sittler-1879-Google-notice.html", HTML),
    ("https://epotec.univ-nantes.fr/s/seguin/item/29560", "codes/Brunswik-Nantes-notice.html", HTML),
    ("https://babel.hathitrust.org/cgi/pt?id=nyp.33433019287253&seq=10", "codes/Coste-1888-HathiTrust.html", HTML),
    ("https://www.arcsi.fr/doc/emergence_cryptomilitaire.pdf", "etudes/Emergence-cryptomilitaire.pdf", PDF),
    ("https://api.bnf.fr/fr/texte-des-documents-de-presse-du-projet-europeana-newspapers-xixe-xxe-siecles", "../bnf/Notice-OCR-Europeana.html", HTML),
]
if __name__ == "__main__":
    run([(url, "sources/bibliographie/"+name, None, check) for url, name, check in jobs], "complements")
