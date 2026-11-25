from collecte import run
from ressources import PDF,HTML
jobs=[
("https://dspace.ut.ee/server/api/core/bitstreams/a7a5a58e-440e-4970-92ed-b42768aea51a/content","etudes/HistoCrypt-2024-Article-Tartu.pdf",PDF),
("https://blog.frantext.fr/informations-generales/","langue/Frantext-conditions.html",HTML),
("https://www.ifost.org.au/~gregb/solresol/sudre-book.pdf","codes/Sudre-1866-Langue-musicale-universelle.pdf",PDF),
("https://archivesdiplomatiques.diplomatie.gouv.fr/media/b53f1627-fa13-40c6-b6d6-a1a13859af7c.pdf","codes/Sittler-1886-Archives-diplomatiques-inventaire.pdf",PDF),
("https://play.google.com/store/books/details/Dictionnaire_abr%C3%A9viatif_chiffr%C3%A9?hl=fr&id=lFZ9RQuvWCMC","codes/Sittler-1879-Google-Play.html",HTML),
("https://play.google.com/store/books/details/F_J_Sittler_Dictionnaire_abr%C3%A9viatif_chiffr%C3%A9?id=EUVEmRN_BjMC","codes/Sittler-1889-Google-Play.html",HTML),
("https://education.persee.fr/doc/baip_1254-0714_1867_num_7_137_24423","codes/Sudre-rapport-1867.html",HTML),
("https://www.arcsi.fr/doc/dossier_philippe_guillot/1.%20Le%20chiffrement%20traditionnel.pdf","traites/Guillot-Chiffrement-traditionnel.pdf",PDF),
]
if __name__=="__main__":
    run([(url,"sources/bibliographie/"+name,None,check) for url,name,check in jobs],"supplements")
