# Die Sätze aus opencivil/stahlprofile/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstand der Stelle von t_f vom Rücken": "Distanza del punto di t_f dal dorso",
    "Abstand des Schwerpunkts vom Rücken": "Distanza [Schwerpunkt:del] dal dorso",
    "Ausrundung": "Raggio di raccordo",
    "Ausrundung am Steg": "Raggio di raccordo [Steg:al]",
    "Breitflanschträger": "[Träger:Sg] ad [Flansch:pl] larghe",
    "Breitflanschträger, leichte Reihe": "[Träger:Sg] ad [Flansch:pl] larghe, serie leggera",
    "Breitflanschträger, verstärkte Reihe": "[Träger:Sg] ad [Flansch:pl] larghe, serie rinforzata",
    "Dicke": "Spessore",
    "Durchmesser des Kreises im Knoten von Steg und Flansch":
        "Diametro del cerchio all’incrocio tra [Steg:il] e [Flansch:il]",
    "Flachstahl": "Piatto",
    "Flanschdicke am Steg": "Spessore [Flansch:del] presso [Steg:il]",
    "Flanschdicke an der Spitze": "Spessore [Flansch:del] all’estremità",
    "I-Träger, schmale Flansche": "[Träger:Sg] a I, [Flansch:pl] strette",
    "Kasten": "Cassone",
    "Neigung der Flansche": "Pendenza [Flansch:dei]",
    "Radius aussen": "Raggio esterno",
    "Radius innen": "Raggio interno",
    "Rechteckrohr, kaltgefertigt": "[Rohr:Sg] rettangolare, formato a freddo",
    "Rechteckrohr, warmgefertigt": "[Rohr:Sg] rettangolare, finito a caldo",
    "Rundrohr": "[Rohr:Sg] circolare",
    "Rundstahl": "Tondo pieno",
    "Rundung an der Flanschspitze": "Raccordo all’estremità [Flansch:del]",
    "Steg": "[Steg:Sg]",
    "U-Profil mit geneigten Flanschen": "[Profil:Sg] a U con [Flansch:pl] inclinate",
    "U-Profil mit parallelen Flanschen": "[Profil:Sg] a U con [Flansch:pl] parallele",
    "Vierkantstahl": "Quadro pieno",
    "Das Profil «{name}» geht nicht: {grund}": "[Profil:Il] «{name}» non è possibile: {grund}",
    "Ein Profil «{name}» gibt es nicht – ein {reihe} heisst wie «{beispiel}», mit {masse} in mm.":
        (
            "[Profil:Il] «{name}» non esiste – un {reihe} si chiama come «{beispiel}», con {masse}"
            " in mm."),
    "Ein Profil «{name}» gibt es nicht – es heisst «{richtig}».":
        "[Profil:Il] «{name}» non esiste – si chiama «{richtig}».",
    "Ein Profil «{name}» gibt es nicht.": "[Profil:Il] «{name}» non esiste.",
    (
        "Ein Stahlprofil zählt mit seinem Umriss: die Ausrundungen als Vieleck, ein Rohr mit "
        "seinem Loch als Aussparung. Fläche und Trägheitsmomente weichen so höchstens ein halbes "
        "Prozent von den Kennwerten ab, mit denen das Balkensystem dasselbe Profil rechnet."):
        (
            "[Profil:Un] in acciaio conta con il suo contorno: i raccordi come poligono, [Rohr:un]"
            " con il suo vuoto come [Aussparung:sg]. Area e [Trägheitsmoment:pl] si scostano così "
            "al massimo di mezzo punto percentuale dalle [Kennwert:pl] con cui [Balkensystem:il] "
            "calcola lo stesso [Profil:sg]."),
    "I-Profil": "[Profil:Sg] a I",
    "Kreis aus Vollstahl": "Cerchio in acciaio pieno",
    "Rechteck aus Vollstahl": "Rettangolo in acciaio pieno",
    "Rechteckrohr mit runden Ecken": "[Rohr:Sg] rettangolare con [Ecke:pl] arrotondati",
    "Steg und Flansche": "[Steg:Sg] e [Flansch:pl]",
    "Vollstahl": "Acciaio pieno",
    "{vorlage}: Steg und Flansche gibt es genau bei der Bauart «{bauart}».":
        "{vorlage}: [Steg:il] e [Flansch:i] esistono solo per il tipo «{bauart}».",
    "Flansch oben": "[Flansch:Sg] superiore",
    "Flansch unten": "[Flansch:Sg] inferiore",
    "Flansch links": "[Flansch:Sg] sinistra",
    "Flansch rechts": "[Flansch:Sg] destra",
    "Flansch oben, links": "[Flansch:Sg] superiore, a sinistra",
    "Flansch oben, rechts": "[Flansch:Sg] superiore, a destra",
    "Flansch unten, links": "[Flansch:Sg] inferiore, a sinistra",
    "Flansch unten, rechts": "[Flansch:Sg] inferiore, a destra",
    "Flansch links, oben": "[Flansch:Sg] sinistra, in alto",
    "Flansch links, unten": "[Flansch:Sg] sinistra, in basso",
    "Flansch rechts, oben": "[Flansch:Sg] destra, in alto",
    "Flansch rechts, unten": "[Flansch:Sg] destra, in basso",
    "Wand oben": "[Wand:Sg] superiore",
    "Wand unten": "[Wand:Sg] inferiore",
    "Wand links": "[Wand:Sg] sinistra",
    "Wand rechts": "[Wand:Sg] destra",
    "gespiegelt": "specchiato",
    "um {grad}° gedreht": "ruotato di {grad}°",
    "einseitig": "da un lato",
    "Einen Winkel «{name}» gibt es nicht.": "Non esiste [Winkelprofil:nessun] «{name}».",
}
