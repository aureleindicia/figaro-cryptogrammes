from collecte import BASE, run

PDF = rb"^%PDF-"
HTML = rb"<!DOCTYPE html|<html|<HTML"
JPG = rb"^\xff\xd8\xff"
PNG = rb"^\x89PNG"
ZIP = rb"^PK\x03\x04"
jobs = [
    ("https://www.apprendre-en-ligne.net/auteur/articles/HistoCrypt_2024.pdf", "bibliographie/etudes/HistoCrypt-2024-Figaro.pdf", PDF),
    ("https://dspace.ut.ee/bitstreams/52228d95-64f1-42fa-ad4f-12c343cae552/download", "bibliographie/etudes/HistoCrypt-2024-Tartu.pdf", PDF),
    ("https://www.arcsi.fr/doc/jeux_mathematiques_2020/Les_messages_chiffres_du_Figaro_en_1890.pdf", "bibliographie/etudes/Lehning-Figaro-1890.pdf", PDF),
    ("https://dspace.ut.ee/server/api/core/bitstreams/244f000b-8bf0-4ec7-b23a-03a00bad8274/content", "bibliographie/etudes/HistoCrypt-Sittler.pdf", PDF),
    ("https://www.arcsi.fr/doc/Tant/DictAbrevChiffre.pdf", "bibliographie/codes/ARCSI-Sittler.pdf", PDF),
    ("https://www.didiermuller.ch/crypto/codes/sittler.html", "bibliographie/codes/Muller-Sittler.html", HTML),
    ("https://upload.wikimedia.org/wikipedia/commons/0/0b/Les_chiffres_secrets_d%C3%A9voil%C3%A9s%2C_%C3%89tienne_Bazeries%2C_1901.pdf", "bibliographie/traites/Bazeries-1901.pdf", PDF),
    ("https://www.apprendre-en-ligne.net/crypto/bibliotheque/PDF/De_la_cryptographie.pdf", "bibliographie/traites/Viaris-De-la-cryptographie.pdf", PDF),
    ("https://search.itu.int/history/HistoryDigitalCollectionDocLibrary/4.22.57.fr.206.pdf", "bibliographie/codes/UIT-Paris-1890.pdf", PDF),
    ("https://catalogue.bnf.fr/ark:/12148/cb31374854k", "bibliographie/codes/Sittler-1896-notice-BnF.html", HTML),
    ("https://books.google.com/books/download/Dictionnaire_abr%C3%A9viatif_chiffr%C3%A9.pdf?id=lFZ9RQuvWCMC&output=pdf", "bibliographie/codes/Sittler-Google.pdf", PDF),
    ("https://books.google.com/books/download/Le_dictionnaire_fran%C3%A7ais_chiffr%C3%A9.pdf?id=sdKXD3rwCTUC&output=pdf", "bibliographie/codes/Dictionnaire-francais-chiffre.pdf", PDF),
    ("https://gallica.bnf.fr/ark:/12148/bpt6k164245m.pdf", "bibliographie/codes/Brunswik-Gallica.pdf", PDF),
    ("https://archive.org/metadata/bub_gb_nST0CrtfIkEC", "bibliographie/lexiques/Petit-Larousse-notice.json", rb'^\{"'),
    ("https://jmcvey.net/cable/codescan_notes.htm", "bibliographie/codes/Catalogue-McVey.html", HTML),
    ("https://codeload.github.com/COST-ELTeC/ELTeC-fra/zip/refs/tags/v1.0.1", "bibliographie/langue/ELTeC-fra-v1.0.1.zip", ZIP),
    ("https://catalogue.bnf.fr/ark:/12148/cb30824717s", "bibliographie/lexiques/Littre-notice.html", HTML),
    ("https://www.gutenberg.org/ebooks/54658", "bibliographie/etudes/Clay-notice.html", HTML),
    ("https://api.bnf.fr/fr/api-document-de-gallica", "bnf/API-Document.html", HTML),
    ("https://catalogue.bnf.fr/ark:/12148/cb34355551z", "bnf/notice-Figaro.html", HTML),
    ("https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica", "bnf/conditions-Gallica.html", HTML),
    ("https://www.apprendre-en-ligne.net/blog/index.php/2022/06/02/4292-les-petites-annonces-chiffrees-du-figaro", "bibliographie/etudes/Muller-2022.html", HTML),
    ("https://scienceblogs.de/klausis-krypto-kolumne/2022/06/12/eine-musikalische-zeitungsanzeige/", "bibliographie/etudes/Schmeh-2022.html", HTML),
    ("https://www.didiermuller.ch/crypto/references/livres.html", "bibliographie/codes/Bibliographie-Muller.html", HTML),
    ("https://www.retronews.fr/journaux/figaro", "bnf/retronews-figaro.html", HTML),
    ("https://www.lefigaro.fr/histoire/archives/a-1-franc-50-la-ligne-il-y-a-150-ans-la-naissance-des-petites-annonces-du-figaro-20250118", "bibliographie/etudes/Lestienne-2025.html", HTML),
]
muller = [("stat_annonces.png", PNG), ("stat_annonces_cassees.png", PNG), ("1899/prix.jpg", JPG),
          ("titre.JPG", JPG), ("merci.gif", rb"^GIF"), ("travaux.gif", rb"^GIF"), ("loupe.gif", rb"^GIF")]
jobs += [(BASE+name, f"muller/{name}", check) for name, check in muller]
for year in range(1875,1901):
    jobs.append((f"https://gallica.bnf.fr/services/Issues?ark=ark:/12148/cb34355551z/date&date={year}",
                 f"bnf/fascicules/{year}.xml", rb"<issues|<issue"))

if __name__ == "__main__":
    run([(url, "sources/"+name, None, check) for url, name, check in jobs], "ressources")
