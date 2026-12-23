# Die Sätze aus opencivil/stahlprofile/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstand der Stelle von t_f vom Rücken": "Distance of the point of t_f from the back",
    "Abstand des Schwerpunkts vom Rücken": "Distance of the [Schwerpunkt:sg] from the back",
    "Ausrundung": "Root radius",
    "Ausrundung am Steg": "Root radius at the [Steg:sg]",
    "Breitflanschträger": "Wide-[Flansch:sg] [Balken:sg]",
    "Breitflanschträger, leichte Reihe": "Wide-[Flansch:sg] [Balken:sg], light series",
    "Breitflanschträger, verstärkte Reihe": "Wide-[Flansch:sg] [Balken:sg], heavy series",
    "Dicke": "Thickness",
    "Durchmesser des Kreises im Knoten von Steg und Flansch":
        "Diameter of the circle at the junction of [Steg:sg] and [Flansch:sg]",
    "Flachstahl": "Flat bar",
    "Flanschdicke am Steg": "[Flansch:Sg] thickness at the [Steg:sg]",
    "Flanschdicke an der Spitze": "[Flansch:Sg] thickness at the tip",
    "I-Träger, schmale Flansche": "I-[Balken:sg], narrow [Flansch:pl]",
    "Kasten": "Box",
    "Neigung der Flansche": "Inclination of the [Flansch:pl]",
    "Radius aussen": "Outer radius",
    "Radius innen": "Inner radius",
    "Rechteckrohr, kaltgefertigt": "Rectangular [Rohr:sg], cold-formed",
    "Rechteckrohr, warmgefertigt": "Rectangular [Rohr:sg], hot-finished",
    "Rundrohr": "Circular [Rohr:sg]",
    "Rundstahl": "Round bar",
    "Rundung an der Flanschspitze": "Radius at the [Flansch:sg] tip",
    "Steg": "[Steg:Sg]",
    "U-Profil mit geneigten Flanschen": "U-[Profil:sg] with tapered [Flansch:pl]",
    "U-Profil mit parallelen Flanschen": "U-[Profil:sg] with parallel [Flansch:pl]",
    "Vierkantstahl": "Square bar",
    "Das Profil «{name}» geht nicht: {grund}": "The [Profil:sg] “{name}” is not possible: {grund}",
    "Ein Profil «{name}» gibt es nicht – ein {reihe} heisst wie «{beispiel}», mit {masse} in mm.":
        (
            "There is no [Profil:sg] “{name}” – a {reihe} is named like “{beispiel}”, with {masse}"
            " in mm."),
    "Ein Profil «{name}» gibt es nicht – es heisst «{richtig}».":
        "There is no [Profil:sg] “{name}” – it is called “{richtig}”.",
    "Ein Profil «{name}» gibt es nicht.": "There is no [Profil:sg] “{name}”.",
    (
        "Ein Stahlprofil zählt mit seinem Umriss: die Ausrundungen als Vieleck, ein Rohr mit "
        "seinem Loch als Aussparung. Fläche und Trägheitsmomente weichen so höchstens ein halbes "
        "Prozent von den Kennwerten ab, mit denen das Balkensystem dasselbe Profil rechnet."):
        (
            "A steel [Profil:sg] counts with its outline: the root radii as a polygon, [Rohr:a] "
            "with its hole as [Aussparung:a]. Area and [Trägheitsmoment:pl] thus deviate by at "
            "most half a percent from the [Kennwert:pl] with which the [Balkensystem:sg] "
            "calculates the same [Profil:sg]."),
    "I-Profil": "I-[Profil:sg]",
    "Kreis aus Vollstahl": "Solid steel circle",
    "Rechteck aus Vollstahl": "Solid steel rectangle",
    "Rechteckrohr mit runden Ecken": "Rectangular [Rohr:sg] with rounded [Ecke:pl]",
    "Steg und Flansche": "[Steg:Sg] and [Flansch:pl]",
    "Vollstahl": "Solid steel",
    "{vorlage}: Steg und Flansche gibt es genau bei der Bauart «{bauart}».":
        "{vorlage}: [Steg:sg] and [Flansch:pl] exist only for the type “{bauart}”.",
    "Flansch oben": "Top [Flansch:sg]",
    "Flansch unten": "Bottom [Flansch:sg]",
    "Flansch links": "Left [Flansch:sg]",
    "Flansch rechts": "Right [Flansch:sg]",
    "Flansch oben, links": "Top [Flansch:sg], left",
    "Flansch oben, rechts": "Top [Flansch:sg], right",
    "Flansch unten, links": "Bottom [Flansch:sg], left",
    "Flansch unten, rechts": "Bottom [Flansch:sg], right",
    "Flansch links, oben": "Left [Flansch:sg], top",
    "Flansch links, unten": "Left [Flansch:sg], bottom",
    "Flansch rechts, oben": "Right [Flansch:sg], top",
    "Flansch rechts, unten": "Right [Flansch:sg], bottom",
    "Wand oben": "Top [Wand:sg]",
    "Wand unten": "Bottom [Wand:sg]",
    "Wand links": "Left [Wand:sg]",
    "Wand rechts": "Right [Wand:sg]",
    "gespiegelt": "mirrored",
    "um {grad}° gedreht": "rotated by {grad}°",
    "einseitig": "one side",
    "Einen Winkel «{name}» gibt es nicht.": "There is no [Winkelprofil:sg] “{name}”.",
}
