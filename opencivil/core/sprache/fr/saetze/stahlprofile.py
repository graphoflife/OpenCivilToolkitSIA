# Die Sätze aus opencivil/stahlprofile/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstand der Stelle von t_f vom Rücken": "Distance du point de t_f au dos",
    "Abstand des Schwerpunkts vom Rücken": "Distance [Schwerpunkt:du] au dos",
    "Ausrundung": "Rayon de congé",
    "Ausrundung am Steg": "Rayon de congé [Steg:au]",
    "Breitflanschträger": "Poutrelle à larges [Flansch:pl]",
    "Breitflanschträger, leichte Reihe": "Poutrelle à larges [Flansch:pl], série légère",
    "Breitflanschträger, verstärkte Reihe": "Poutrelle à larges [Flansch:pl], série renforcée",
    "Dicke": "Épaisseur",
    "Durchmesser des Kreises im Knoten von Steg und Flansch":
        "Diamètre du cercle à la jonction de [Steg:le] et de [Flansch:le]",
    "Flachstahl": "Fer plat",
    "Flanschdicke am Steg": "Épaisseur [Flansch:du] côté [Steg:sg]",
    "Flanschdicke an der Spitze": "Épaisseur [Flansch:du] à l’extrémité",
    "I-Träger, schmale Flansche": "Poutrelle en I, [Flansch:pl] étroites",
    "Kasten": "Caisson",
    "Neigung der Flansche": "Pente [Flansch:des]",
    "Radius aussen": "Rayon extérieur",
    "Radius innen": "Rayon intérieur",
    "Rechteckrohr, kaltgefertigt": "[Rohr:Sg] rectangulaire, formé à froid",
    "Rechteckrohr, warmgefertigt": "[Rohr:Sg] rectangulaire, fini à chaud",
    "Rundrohr": "[Rohr:Sg] circulaire",
    "Rundstahl": "Rond plein",
    "Rundung an der Flanschspitze": "Arrondi à l’extrémité [Flansch:du]",
    "Steg": "[Steg:Sg]",
    "U-Profil mit geneigten Flanschen": "[Profil:Sg] en U à [Flansch:pl] inclinées",
    "U-Profil mit parallelen Flanschen": "[Profil:Sg] en U à [Flansch:pl] parallèles",
    "Vierkantstahl": "Carré plein",
    "Das Profil «{name}» geht nicht: {grund}":
        "[Profil:Le] « {name} » n’est pas possible : {grund}",
    "Ein Profil «{name}» gibt es nicht – ein {reihe} heisst wie «{beispiel}», mit {masse} in mm.":
        (
            "[Profil:Le] « {name} » n’existe pas – un {reihe} se nomme comme « {beispiel} », avec "
            "{masse} en mm."),
    "Ein Profil «{name}» gibt es nicht – es heisst «{richtig}».":
        "[Profil:Le] « {name} » n’existe pas – il se nomme « {richtig} ».",
    "Ein Profil «{name}» gibt es nicht.": "[Profil:Le] « {name} » n’existe pas.",
    (
        "Ein Stahlprofil zählt mit seinem Umriss: die Ausrundungen als Vieleck, ein Rohr mit "
        "seinem Loch als Aussparung. Fläche und Trägheitsmomente weichen so höchstens ein halbes "
        "Prozent von den Kennwerten ab, mit denen das Balkensystem dasselbe Profil rechnet."):
        (
            "[Profil:Un] en acier compte avec son contour : les congés comme polygone, [Rohr:un] "
            "avec son trou comme [Aussparung:un]. L’aire et [Trägheitsmoment:les] s’écartent ainsi"
            " d’au plus un demi pour cent des [Kennwert:pl] avec lesquelles [Balkensystem:le] "
            "calcule ce même [Profil:sg]."),
    "I-Profil": "[Profil:Sg] en I",
    "Kreis aus Vollstahl": "Cercle en acier plein",
    "Rechteck aus Vollstahl": "Rectangle en acier plein",
    "Rechteckrohr mit runden Ecken": "[Rohr:Sg] rectangulaire à coins arrondis",
    "Steg und Flansche": "[Steg:Sg] et [Flansch:pl]",
    "Vollstahl": "Acier plein",
    "{vorlage}: Steg und Flansche gibt es genau bei der Bauart «{bauart}».":
        "{vorlage} : [Steg:le] et [Flansch:les] n’existent que pour le type « {bauart} ».",
    "Flansch oben": "[Flansch:Sg] supérieure",
    "Flansch unten": "[Flansch:Sg] inférieure",
    "Flansch links": "[Flansch:Sg] gauche",
    "Flansch rechts": "[Flansch:Sg] droite",
    "Flansch oben, links": "[Flansch:Sg] supérieure, à gauche",
    "Flansch oben, rechts": "[Flansch:Sg] supérieure, à droite",
    "Flansch unten, links": "[Flansch:Sg] inférieure, à gauche",
    "Flansch unten, rechts": "[Flansch:Sg] inférieure, à droite",
    "Flansch links, oben": "[Flansch:Sg] gauche, en haut",
    "Flansch links, unten": "[Flansch:Sg] gauche, en bas",
    "Flansch rechts, oben": "[Flansch:Sg] droite, en haut",
    "Flansch rechts, unten": "[Flansch:Sg] droite, en bas",
    "Wand oben": "[Wand:Sg] supérieure",
    "Wand unten": "[Wand:Sg] inférieure",
    "Wand links": "[Wand:Sg] gauche",
    "Wand rechts": "[Wand:Sg] droite",
    "gespiegelt": "en miroir",
    "um {grad}° gedreht": "tourné de {grad}°",
    "einseitig": "d’un côté",
    "Einen Winkel «{name}» gibt es nicht.": "Il n’existe [Winkelprofil:aucun] « {name} ».",
}
