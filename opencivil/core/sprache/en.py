"""
opencivil/core/sprache/en.py -- die Sätze auf Englisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`), und zu jedem Begriff des Lexikons
sein Wort (:mod:`opencivil.core.sprache.lexikon`). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.formen import Wort

#: Einzahl nur bei 1 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "eins"

#: Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen
#: (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset({"a", "I"})

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("concrete", "concretes", "", quelle="Wikidata (wbgetentities) Q22657"),
    "Betonstahl": Wort(
        "reinforcing steel", "reinforcing steels", "",
        quelle="Wikidata (wbgetentities) Q150425 (rebar)"),
    "Baustahl": Wort(
        "structural steel", "structural steels", "",
        quelle="Wikidata (wbgetentities) Q725158"),
    "Spannstahl": Wort(
        "prestressing steel", "prestressing steels", "",
        quelle="Wikidata (wbgetentities) Q1305293 (en-Label «prestressed steel»)"),
    "Holz": Wort(
        "timber", "timbers", "",
        quelle=(
                   "Eurocode-Gebrauch (EN 1995: timber structures); Wikidata (wbgetentities) Q287 "
                   "(wood)"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata: «wood»; für den "
                     "Baustoff im britischen und Eurocode-Gebrauch «timber».")),
    "Profilblechstahl": Wort(
        "profiled sheet steel", "profiled sheet steels", "",
        quelle="keine Fundstelle; nach Eurocode 4 «profiled steel sheeting»",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Die Wendung selbst nicht belegt."),
    "Flüssigkeit": Wort("liquid", "liquids", "", quelle="Wikidata (wbgetentities) Q11435"),
    "Mauerwerk": Wort(
        "masonry", "masonries", "",
        quelle="Wikidata (wbgetentities) Q272999",
        unsicher="Plural «masonries» kaum gebräuchlich."),

    # Nachgeschlagen in öffentlichen Quellen (Schritt 6.8); die Seite «Lexikon» zeigt sie.
    "Wand": Wort("wall", "walls", "", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Platte": Wort(
        "slab", "slabs", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (en: plate)",
        unsicher="im mechanischen Sinn «plate» (Wikidata «Plate (structure)»)"),
    "Decke": Wort(
        "floor slab", "floor slabs", "",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff; Alternative «floor»")),
    "Stütze": Wort(
        "column", "columns", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Stab": Wort(
        "member", "members", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata-Label «bar»; im "
                     "Rahmentragwerk Eurocode-üblich «member»")),
    "Balken": Wort(
        "beam", "beams", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata verlinkt «Girder»; "
                     "«beam» ist die allgemeine Form")),
    "Träger": Wort(
        "girder", "girders", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; oft auch einfach «beam»"),
    "Pfeiler": Wort("pier", "piers", "", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Fundament": Wort(
        "foundation", "foundations", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Label «foundations»)",
        unsicher="Einzel-/Streifenfundament: «footing», «spread foundation» (EN 1997)"),
    "Pfahl": Wort(
        "pile", "piles", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Piling)"),
    "Knoten": Wort(
        "node", "nodes", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; im Stahlbau als Verbindung «joint»"),
    "Lager": Wort(
        "bearing", "bearings", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Bridge bearing)",
        unsicher="ist im Programm das statische Auflager gemeint: «support» wie Auflager"),
    "Auflager": Wort(
        "support", "supports", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Structural support)"),
    "Gelenk": Wort(
        "hinge", "hinges", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Einspannung": Wort(
        "fixed end", "fixed ends", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «fixed support», «restraint»"),
    "Kragarm": Wort(
        "cantilever", "cantilevers", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Durchlaufträger": Wort(
        "continuous beam", "continuous beams", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Label)"),
    "Rahmen": Wort(
        "frame", "frames", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Fachwerk": Wort("truss", "trusses", "", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Fachwerkmodell": Wort(
        "strut-and-tie model", "strut-and-tie models", "",
        quelle=(
                   "gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen (EN "
                   "1992 5.6.4)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Scheibe": Wort(
        "diaphragm", "diaphragms", "",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; kein einheitlicher Begriff; "
                     "Alternativen «plate loaded in its plane»,"
                     " «deep beam» (Wandscheibe), «wall»")),
    "Schubwand": Wort(
        "shear wall", "shear walls", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Kern": Wort(
        "core", "cores", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Geschoss": Wort(
        "storey", "storeys", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Gebäude": Wort(
        "building", "buildings", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Bauwerk": Wort(
        "construction works", "construction works", "",
        quelle=(
                   "gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen (EN "
                   "1990 1.5.1.1)"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; in der Oberfläche handlicher "
                     "«structure», das aber schon für Tragwerk steht")),
    "Tragwerk": Wort(
        "structure", "structures", "",
        quelle=(
                   "gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen (EN "
                   "1990; SIA 260 en: Basis of structural design)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Bauteil": Wort(
        "structural member", "structural members", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «structural element»"),
    "Querschnitt": Wort(
        "cross-section", "cross-sections", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Profil": Wort(
        "section", "sections", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «steel section», «profile»;"
                     " «section» überschneidet sich mit Querschnitt")),
    "Rohr": Wort(
        "tube", "tubes", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; als Querschnittsform «hollow "
                     "section» (CHS/RHS)")),
    "Blech": Wort(
        "plate", "plates", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata «sheet metal»; im "
                     "Stahlbau dicke Bleche «plate», dünne «sheet»")),
    "Flansch": Wort("flange", "flanges", "", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Steg": Wort(
        "web", "webs", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Rippe": Wort("rib", "ribs", "", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Gewölbe": Wort(
        "vault", "vaults", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)",
        unsicher="als Bogen «arch»"),
    "Sturz": Wort("lintel", "lintels", "", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Öffnung": Wort(
        "opening", "openings", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Aussparung": Wort(
        "recess", "recesses", "",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EN 1992 6.4.2 spricht bei "
                     "Platten von «openings» (= Öffnung)")),
    "Verbundstütze": Wort(
        "composite column", "composite columns", "",
        quelle=(
                   "gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen (EN "
                   "1994)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Blechverbunddecke": Wort(
        "composite slab", "composite slabs", "",
        quelle=(
                   "gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen (EN "
                   "1994 9)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Stützstreifen": Wort(
        "column strip", "column strips", "",
        quelle=(
                   "gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen (EN "
                   "1992 Anhang I)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Plattenrand": Wort(
        "slab edge", "slab edges", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spannweite": Wort("span", "spans", "", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Feld": Wort(
        "span", "spans", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; gleich wie Spannweite; "
                     "Alternative «bay»")),
    "Achse": Wort(
        "axis", "axes", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Rand": Wort(
        "edge", "edges", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Ecke": Wort(
        "corner", "corners", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Kante": Wort(
        "edge", "edges", "",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; gleich wie Rand"),
    "Stahlbeton": Wort(
        "reinforced concrete", "reinforced concretes", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Spannbeton": Wort(
        "prestressed concrete", "prestressed concretes", "",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Einwirkung": Wort(
        "action", "actions", "",
        quelle="SIA 261 Titel fr/it (Einwirkungen / Actions / Azioni)"),
    "Last": Wort(
        "load", "loads", "",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lastfall": Wort(
        "load case", "load cases", "",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lastkombination": Wort(
        "load combination", "load combinations", "",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Eigengewicht": Wort(
        "self-weight", "self-weights", "",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Nutzlast": Wort(
        "imposed load", "imposed loads", "",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Auflast": Wort(
        "surcharge", "surcharges", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Im Hochbau auch «superimposed "
                     "load»; «surcharge» ist der Begriff der Geotechnik.")),
    "Flächenlast": Wort(
        "area load", "area loads", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Eurocode spricht meist von "
                     "«uniformly distributed load» (kN/m²); Alternative «distributed load».")),
    "Linienlast": Wort(
        "line load", "line loads", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Einzellast": Wort(
        "point load", "point loads", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternative «concentrated load» "
                     "(Eurocode-Wortlaut).")),
    "Raumlast": Wort(
        "volume load", "volume loads", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Kein fester Fachbegriff; "
                     "Alternativen «load per unit volume», «body force».")),
    "Querlast": Wort(
        "transverse load", "transverse loads", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Wind": Wort(
        "wind", "winds", "",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Erdbeben": Wort(
        "earthquake", "earthquakes", "",
        quelle="Eurocode-Terminologie EN 1998-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Ersatzkraft": Wort(
        "equivalent static force", "equivalent static forces", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EN 1998-1 spricht von «seismic "
                     "base shear force» bzw. «lateral force»; «equivalent static force» ist "
                     "allgemein verständlich.")),
    "Ersatzkraftverfahren": Wort(
        "equivalent static force method", "equivalent static force methods", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EN 1998-1, 4.3.3.2 heisst es "
                     "«lateral force method of analysis»; Alternative «lateral force method».")),
    "Brand": Wort(
        "fire", "fires", "",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Moment": Wort(
        "moment", "moments", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Biegemoment": Wort(
        "bending moment", "bending moments", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Normalkraft": Wort(
        "axial force", "axial forces", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikipedia nennt «normal force»; "
                     "Eurocode-Englisch «axial force».")),
    "Querkraft": Wort(
        "shear force", "shear forces", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Torsion": Wort(
        "torsion", "torsion", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Torsionsmoment": Wort(
        "torsional moment", "torsional moments", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Biegung": Wort(
        "bending", "bending", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schub": Wort(
        "shear", "shear", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schubfluss": Wort(
        "shear flow", "shear flows", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Längsschub": Wort(
        "longitudinal shear", "longitudinal shear", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schnittgrösse": Wort(
        "internal force", "internal forces", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternativen «stress resultant»,"
                     " «action effect» (Eurocode für die Wirkung allgemein).")),
    "Auflagerkraft": Wort(
        "support reaction", "support reactions", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Druckkraft": Wort(
        "compressive force", "compressive forces", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Zugkraft": Wort(
        "tensile force", "tensile forces", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spannung": Wort("stress", "stresses", "", quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Schubspannung": Wort(
        "shear stress", "shear stresses", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Dehnung": Wort("strain", "strains", "", quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Krümmung": Wort(
        "curvature", "curvatures", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Verformung": Wort(
        "deformation", "deformations", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Durchbiegung": Wort(
        "deflection", "deflections", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Verschiebung": Wort(
        "displacement", "displacements", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Verdrehung": Wort(
        "rotation", "rotations", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Setzung": Wort(
        "settlement", "settlements", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Vorspannung": Wort(
        "prestressing", "prestressing", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Für die Kraft selbst auch "
                     "«prestress» (Eurocode: «prestressing force»).")),
    "Zwängung": Wort(
        "restraint", "restraints", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Auch «imposed deformation»; "
                     "«restraint» meint die behinderte Verformung und ihre Kräfte.")),
    "Kriechen": Wort(
        "creep", "creep", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Kriechzahl": Wort(
        "creep coefficient", "creep coefficients", "",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schwinden": Wort(
        "shrinkage", "shrinkage", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Grundschwingzeit": Wort(
        "fundamental period of vibration", "fundamental periods of vibration", "",
        quelle="Eurocode-Terminologie EN 1998-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Ausmitte": Wort(
        "eccentricity", "eccentricities", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Ersatzimperfektion": Wort(
        "equivalent imperfection", "equivalent imperfections", "",
        quelle="Eurocode-Terminologie EN 1993-1-1 (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Gleichgewicht": Wort(
        "equilibrium", "equilibria", "",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Erddruck": Wort(
        "earth pressure", "earth pressures", "",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Nachweis": Wort(
        "verification", "verifications", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Tragsicherheit": Wort(
        "structural safety", "structural safety", "",
        quelle=(
                   "EN 1990/EN 1992-1-1, britische Fachsprache; "
                   "https://iate.europa.eu/entry/result/1452371"),
        unsicher=(
                     "Als Grenzzustand heisst es im Eurocode «ultimate limit state»; «structural "
                     "safety» ist der Begriff der SIA 260 englisch.")),
    "Gebrauchstauglichkeit": Wort(
        "serviceability", "serviceability", "",
        quelle="https://iate.europa.eu/entry/result/1452358"),
    "Widerstand": Wort(
        "resistance", "resistances", "",
        quelle="https://iate.europa.eu/entry/result/1406084"),
    "Biegewiderstand": Wort(
        "bending resistance", "bending resistances", "",
        quelle="https://iate.europa.eu/entry/result/1486635",
        unsicher="Im Eurocode auch «moment resistance» (M_Rd)."),
    "Querkraftwiderstand": Wort(
        "shear resistance", "shear resistances", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Durchstanzwiderstand": Wort(
        "punching shear resistance", "punching shear resistances", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Normalkraftwiderstand": Wort(
        "axial resistance", "axial resistances", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache",
        unsicher=(
                     "Eurocode schreibt meist «resistance to axial force» bzw. «axial compression "
                     "resistance»; «axial resistance» als kurze Form.")),
    "Bemessungswert": Wort(
        "design value", "design values", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Mittelwert": Wort(
        "mean value", "mean values", "",
        quelle="https://iate.europa.eu/entry/result/1350502"),
    "charakteristischer Wert": Wort(
        "characteristic value", "characteristic values", "",
        quelle="https://iate.europa.eu/entry/result/1452367"),
    "Widerstandsbeiwert": Wort(
        "resistance factor", "resistance factors", "",
        quelle="concrete.ethz.ch, SIA 262 Terminology (englische Fassung, Suchauszug)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Partialfaktor": Wort(
        "partial factor", "partial factors", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Erfüllungsgrad": Wort(
        "degree of compliance", "degrees of compliance", "",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg; die Erdbebenpraxis nennt α_eff «compliance factor»."),
    "Durchstanzen": Wort(
        "punching shear", "punching shear", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Nachweisschnitt": Wort(
        "control perimeter", "control perimeters", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (EN 1992-1-1, 6.4)",
        unsicher=(
                     "SIA trennt den Schnitt von seinem Umfang u; wörtlich wäre «control section»."
                     " Eurocode: «control perimeter».")),
    "Knicken": Wort(
        "flexural buckling", "flexural buckling", "",
        quelle="https://iate.europa.eu/entry/result/1405812"),
    "Knicklänge": Wort(
        "buckling length", "buckling lengths", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (EN 1993-1-1)",
        unsicher="Auch «effective length» (IATE 1405815)."),
    "Schlankheit": Wort(
        "slenderness", "slenderness", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Kippen": Wort(
        "lateral-torsional buckling", "lateral-torsional buckling", "",
        quelle="https://iate.europa.eu/entry/result/1405826",
        unsicher=(
                     "Andere Bedeutung: Kippen als Starrkörper = «overturning» (fr «basculement», "
                     "it «ribaltamento», IATE 1390269).")),
    "Kipplänge": Wort(
        "lateral-torsional buckling length", "lateral-torsional buckling lengths", "",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg; gebildet aus «lateral-torsional buckling»."),
    "Beulen": Wort(
        "plate buckling", "plate buckling", "",
        quelle="https://iate.europa.eu/entry/result/1405830",
        unsicher="IATE 1405830: «local buckling»."),
    "Gleiten": Wort(
        "sliding", "sliding", "",
        quelle="https://iate.europa.eu/entry/result/1244451 (sliding resistance)"),
    "Grundbruch": Wort(
        "bearing capacity failure", "bearing capacity failures", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (EN 1997-1)"),
    "Riss": Wort("crack", "cracks", "", quelle="https://iate.europa.eu/entry/result/1240698"),
    "Rissbreite": Wort(
        "crack width", "crack widths", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (EN 1992-1-1, 7.3)"),
    "Rissmoment": Wort(
        "cracking moment", "cracking moments", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Mindestbewehrung": Wort(
        "minimum reinforcement", "minimum reinforcement", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (EN 1992-1-1, 7.3.2)"),
    "Duktilität": Wort(
        "ductility", "ductility", "",
        quelle="https://iate.europa.eu/entry/result/1425628"),
    "Verformungsvermögen": Wort(
        "deformation capacity", "deformation capacities", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Bruch": Wort(
        "failure", "failures", "",
        quelle="https://iate.europa.eu/entry/result/1621748",
        unsicher="Als Werkstofftrennung auch «rupture»/«fracture» (IATE 1404818)."),
    "Fliessgrenze": Wort(
        "yield strength", "yield strengths", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (f_y)"),
    "Fliessdehnung": Wort(
        "yield strain", "yield strains", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Bruchdehnung": Wort(
        "ultimate strain", "ultimate strains", "",
        quelle="https://iate.europa.eu/entry/result/1452575",
        unsicher="IATE 1580579: «elongation at rupture» (Stahl)."),
    "Druckfestigkeit": Wort(
        "compressive strength", "compressive strengths", "",
        quelle="https://iate.europa.eu/entry/result/1401627"),
    "Zugfestigkeit": Wort(
        "tensile strength", "tensile strengths", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Scherfestigkeit": Wort(
        "shear strength", "shear strengths", "",
        quelle="https://iate.europa.eu/entry/result/1401628"),
    "Elastizitätsmodul": Wort(
        "modulus of elasticity", "moduli of elasticity", "",
        quelle="https://iate.europa.eu/entry/result/1420798"),
    "Steifigkeit": Wort(
        "stiffness", "stiffnesses", "",
        quelle="https://iate.europa.eu/entry/result/1400402"),
    "Biegesteifigkeit": Wort(
        "flexural stiffness", "flexural stiffnesses", "",
        quelle="https://iate.europa.eu/entry/result/1486577"),
    "Trägheitsmoment": Wort(
        "second moment of area", "second moments of area", "",
        quelle="https://iate.europa.eu/entry/result/1622908"),
    "Widerstandsmoment": Wort(
        "section modulus", "section moduli", "",
        quelle="https://iate.europa.eu/entry/result/1452638"),
    "Schwerpunkt": Wort(
        "centroid", "centroids", "",
        quelle="https://iate.europa.eu/entry/result/3508097",
        unsicher="Für Massen «centre of gravity» (IATE 1329368)."),
    "Nulllinie": Wort(
        "neutral axis", "neutral axes", "",
        quelle="https://iate.europa.eu/entry/result/1400344"),
    "Druckzone": Wort(
        "compression zone", "compression zones", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Druckzonenhöhe": Wort(
        "depth of the compression zone", "depths of the compression zone", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache",
        unsicher="Auch «neutral axis depth» (x)."),
    "Hebelarm": Wort(
        "lever arm", "lever arms", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (z)"),
    "Druckdiagonale": Wort(
        "compression diagonal", "compression diagonals", "",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Eurocode: «concrete compression strut» (Winkel θ)."),
    "Druckstrebe": Wort(
        "strut", "struts", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (EN 1992-1-1, 6.5)"),
    "statische Höhe": Wort(
        "effective depth", "effective depths", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache"),
    "Spannungsblock": Wort(
        "rectangular stress block", "rectangular stress blocks", "",
        quelle="EN 1990/EN 1992-1-1, britische Fachsprache (EN 1992-1-1, 3.1.7)"),
    "Werkstoffgesetz": Wort(
        "constitutive law", "constitutive laws", "",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Auch «stress-strain relationship» (Eurocode)."),
    "Bewehrung": Wort(
        "reinforcement", "reinforcement", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Längsbewehrung": Wort(
        "longitudinal reinforcement", "longitudinal reinforcement", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querkraftbewehrung": Wort(
        "shear reinforcement", "shear reinforcement", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Durchstanzbewehrung": Wort(
        "punching shear reinforcement", "punching shear reinforcement", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Biegebewehrung": Wort(
        "flexural reinforcement", "flexural reinforcement", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Zugbewehrung": Wort(
        "tension reinforcement", "tension reinforcement", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EC2 sagt «tension "
                     "reinforcement»; «tensile reinforcement» ebenfalls üblich")),
    "Grundbewehrung": Wort(
        "basic reinforcement", "basic reinforcement", "",
        quelle="Dlubal RFEM (en.), Fachgebrauch; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; kein Normbegriff; auch «base "
                     "reinforcement»")),
    "Zulage": Wort(
        "additional reinforcement", "additional reinforcement", "",
        quelle="Dlubal RFEM (en.), Fachgebrauch; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; kein Normbegriff; auch "
                     "«additional bars»")),
    "Bügel": Wort(
        "stirrup", "stirrups", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; britisch auch «link»"),
    "Stabdurchmesser": Wort(
        "bar diameter", "bar diameters", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Teilung": Wort(
        "bar spacing", "bar spacings", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Betonüberdeckung": Wort(
        "concrete cover", "concrete cover", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Bewehrungslage": Wort(
        "layer of reinforcement", "layers of reinforcement", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Verbund": Wort(
        "bond", "bond", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; im Sinn Verbundbau: «composite "
                     "action» / «composite construction»")),
    "Verankerung": Wort(
        "anchorage", "anchorages", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Verankerungslänge": Wort(
        "anchorage length", "anchorage lengths", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Übergreifungsstoss": Wort(
        "lap splice", "lap splices", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; EC2 britisch meist kurz «lap»"),
    "Litze": Wort(
        "strand", "strands", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spannglied": Wort(
        "tendon", "tendons", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Dübel": Wort(
        "shear connector", "shear connectors", "",
        quelle=(
                   "EN 1994-1-1 (Eurocode 4), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Kopfbolzen: «headed stud»"),
    "Verdübelung": Wort(
        "shear connection", "shear connections", "",
        quelle=(
                   "EN 1994-1-1 (Eurocode 4), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Verdübelungsgrad: «degree of "
                     "shear connection»")),
    "Stahlpilz": Wort(
        "steel shearhead", "steel shearheads", "",
        quelle="Fachgebrauch (en.; ACI/EC2 «shearhead»); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; kein Normbegriff; auch «shearhead»"),
    "Grösstkorn": Wort(
        "maximum aggregate size", "maximum aggregate sizes", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Festigkeitsklasse": Wort(
        "strength class", "strength classes", "",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Feuchteklasse": Wort(
        "service class", "service classes", "",
        quelle=(
                   "EN 1995-1-1 (Eurocode 5), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; SIA 265 wörtlich «moisture "
                     "class»; Eurocode 5 «service class»")),
    "Faserrichtung": Wort(
        "grain direction", "grain directions", "",
        quelle=(
                   "EN 1995-1-1 (Eurocode 5), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Abrostung": Wort(
        "corrosion loss", "corrosion losses", "",
        quelle=(
                   "Fachgebrauch (en.); EN 1993-5 «loss of thickness due to corrosion»; nicht "
                   "online eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; kein fester Begriff; auch «loss "
                     "of thickness due to corrosion», «section loss»")),
    "Mauerstein": Wort(
        "masonry unit", "masonry units", "",
        quelle=(
                   "EN 1996-1-1 (Eurocode 6), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Mörtel": Wort(
        "mortar", "mortars", "",
        quelle=(
                   "EN 1996-1-1 (Eurocode 6), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lagerfuge": Wort(
        "bed joint", "bed joints", "",
        quelle=(
                   "EN 1996-1-1 (Eurocode 6), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Stossfuge": Wort(
        "perpend joint", "perpend joints", "",
        quelle=(
                   "EN 1996-1-1 (Eurocode 6), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «head joint»"),
    "Verputz": Wort(
        "plaster", "plasters", "",
        quelle="Fachgebrauch (en.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; aussen «render»; «plaster» innen"),
    "Kohäsion": Wort(
        "cohesion", "cohesion", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Reibungswinkel": Wort(
        "angle of internal friction", "angles of internal friction", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EC7 auch «angle of shearing "
                     "resistance»")),
    "Wichte": Wort(
        "unit weight", "unit weights", "",
        anlaut="konsonant",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; EC7 auch «weight density»"),
    "Bettung": Wort(
        "elastic foundation", "elastic foundations", "",
        quelle="Dlubal RFEM (en.), Fachgebrauch; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «subgrade support», "
                     "«elastic bedding»")),
    "Bettungsmodul": Wort(
        "modulus of subgrade reaction", "moduli of subgrade reaction", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Mantelreibung": Wort(
        "shaft friction", "shaft friction", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EC7 «shaft resistance»; auch "
                     "«skin friction»")),
    "Spitzendruck": Wort(
        "base resistance", "base resistances", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «end bearing»"),
    "Bohrpfahl": Wort(
        "bored pile", "bored piles", "",
        quelle="SN EN 1536 / SIA 267.104 «Bored piles» (Suchergebnis dinmedia.de)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Mikropfahl": Wort(
        "micropile", "micropiles", "",
        quelle="SN EN 14199 / SIA 267.102 «Micropiles» (Suchergebnis)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Anker": Wort(
        "ground anchor", "ground anchors", "",
        quelle="SN EN 1537 / SIA 267.105 «Ground anchors» (Suchergebnis dinmedia.de)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Erdwiderstand": Wort(
        "passive earth pressure", "passive earth pressures", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Tragfähigkeitsfaktor": Wort(
        "bearing capacity factor", "bearing capacity factors", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Böschung": Wort(
        "slope", "slopes", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Gleitfläche": Wort(
        "slip surface", "slip surfaces", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Gleitkörper": Wort(
        "sliding mass", "sliding masses", "",
        quelle="Fachgebrauch (en.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; als Keil: «sliding wedge»"),
    "Lamelle": Wort(
        "slice", "slices", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Grundwasser": Wort(
        "groundwater", "groundwater", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Grundwasserspiegel": Wort(
        "groundwater table", "groundwater tables", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; EC7 auch «groundwater level»"),
    "Baugrund": Wort(
        "ground", "ground", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; EC7 «ground»; auch «subsoil»"),
    "Baugrundklasse": Wort(
        "subsoil class", "subsoil classes", "",
        quelle=(
                   "https://api3.geo.admin.ch/rest/services/api/MapServer?searchText=gefahren&lang"
                   "=en (Ebenen FOEN, SIA 261) («Seismic subsoil classes»)"),
        unsicher="Eurocode 8 «ground type»; FOEN auch «site class»"),
    "Erdbebenzone": Wort(
        "seismic zone", "seismic zones", "",
        quelle=(
                   "https://api3.geo.admin.ch/rest/services/api/MapServer?searchText=gefahren&lang"
                   "=en (Ebenen FOEN, SIA 261)")),
    "Bauwerksklasse": Wort(
        "structure class", "structure classes", "",
        quelle="FOEN/llv.li (Suchergebnis «structure classes (I to III)»)",
        unsicher="nur aus Auszügen einer Suche belegt; Eurocode 8 «importance class»"),
    "Verhaltensbeiwert": Wort(
        "behaviour factor", "behaviour factors", "",
        quelle="EN 1998-1 (Eurocode 8), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Fundamentsohle": Wort(
        "foundation base", "foundation bases", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «underside of footing», "
                     "«foundation level»")),
    "Einbindetiefe": Wort(
        "embedment depth", "embedment depths", "",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «depth of embedment»"),
    "Projekt": Wort(
        "project", "projects", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q170584"),
    "Material": Wort(
        "material", "materials", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Material/Matériau/Materiale)"),
    "Eintrag": Wort("entry", "entries", "", quelle="Microsoft Learn (en-us), Markdown-Referenz"),
    "Bericht": Wort(
        "report", "reports", "",
        quelle=(
                   "https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/r"
                   "fem-6/002454 («Printout Reports»); Wikidata"
                   " (wbgetentities, Labels/Sitelinks)")),
    "Herleitung": Wort(
        "derivation", "derivations", "",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternativ «step-by-step "
                     "calculation»; keine Quelle gelesen.")),
    "Berechnung": Wort(
        "calculation", "calculations", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q (Calculation/Berechnung)"),
    "Datei": Wort("file", "files", "", quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q82753"),
    "Vorlage": Wort(
        "template", "templates", "",
        quelle=(
                   "https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/r"
                   "fem-6/002454 («Printout Report Template»)")),
    "Beispiel": Wort(
        "example", "examples", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q14944328"),
    "Hinweis": Wort("note", "notes", "", quelle="Microsoft Learn (en-us), Alert «Note»"),
    "Warnung": Wort("warning", "warnings", "", quelle="Microsoft Learn (en-us), Alert «Warning»"),
    "Annahme": Wort(
        "assumption", "assumptions", "",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Formelsammlung": Wort(
        "formula collection", "formula collections", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q351244 (en: formula sheet)",
        unsicher="Wikidata: «formula sheet»; auch «collection of formulas»."),
    "Querschnittsanalyse": Wort(
        "cross-section analysis", "cross-section analyses", "",
        quelle="Dlubal en, RSECTION (cross-section properties and stress analysis)"),
    "Balkensystem": Wort(
        "beam system", "beam systems", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q3705329 (beam)",
        unsicher="Für die Rahmenberechnung auch «frame», «framework»."),
    "Einheit": Wort(
        "unit", "units", "",
        anlaut="konsonant",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q47574 (unit of measurement)"),
    "Norm": Wort(
        "standard", "standards", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Technical standard)",
        unsicher="Im Ingenieurgebrauch auch «code» (design code)."),
    "Normstelle": Wort(
        "clause", "clauses", "",
        quelle="Eurocode-Gebrauch («clause»)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Diagramm": Wort(
        "diagram", "diagrams", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q959962",
        unsicher="Für ein Datendiagramm auch «chart»."),
    "Zeichnung": Wort(
        "drawing", "drawings", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q192521 (technical drawing)"),
    "Ansicht": Wort(
        "view", "views", "",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Für die Gebäudeansicht "
                     "«elevation».")),
    "Grundriss": Wort(
        "plan view", "plan views", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q18965 (floor plan)",
        unsicher="Für ein Gebäude «floor plan»."),
    "Schnitt": Wort(
        "section", "sections", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Cross section)"),
    "Ergebnis": Wort(
        "result", "results", "",
        quelle=(
                   "https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/r"
                   "fem-6/002454 («Results Sorted by Objects»)")),
    "Eingabe": Wort(
        "input", "inputs", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Input/output)"),
    "Kennwert": Wort(
        "property", "properties", "",
        quelle="Dlubal en, RSECTION (cross-section properties)",
        unsicher="Alternative «parameter»."),
    "Sorte": Wort(
        "grade", "grades", "",
        quelle="Eurocode-Gebrauch (concrete grade, steel grade)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Werkstoff": Wort(
        "material", "materials", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Material)",
        unsicher=(
                     "Gleich wie «Material»; die Sprachen unterscheiden die beiden nicht. Wikidata"
                     " Q16829513 (Werkstoff) hat fr/it keine passende Bezeichnung.")),
    "Bemessung": Wort(
        "design", "designs", "",
        quelle="Eurocode-Gebrauch (design)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Handrechnung": Wort(
        "hand calculation", "hand calculations", "",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Näherung": Wort(
        "approximation", "approximations", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q27058"),
    "Verfahren": Wort(
        "method", "methods", "",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Method)"),
}

SAETZE: Dict[str, str] = {
    "und": "and",
    "oder": "or",
    "{art:m=Neuer|f=Neue|n=Neues} {art}":
        "New {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}":
        "Custom {art}",
    "{art:einen}":
        "{art:a}",
    "{art:keinen}":
        "no {art}",
    "{art:kein}":
        "no {art}",
    "{arten:kein}":
        "no {arten}",

    # Die Seite: die Einstellungen und die Fassung (web/js/einstellungen.js, fassung.js).
    "Einstellungen":
        "Settings",
    "Fassung":
        "Version",
    "Fassung {nummer}":
        "Version {nummer}",
    "Datenfassung {nummer}":
        "Data version {nummer}",
    "alle Fassungen":
        "all versions",
    (
        "Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren Datenfassung "
        "geht auf; eine aus einer neueren braucht eine neuere Fassung des Werkzeugs."):
        (
            (
                "The form in which [Projekt:pl] are saved. [Datei:A] from an older data version "
                "opens; one from a newer one needs a newer version of the tool.")),
    "Neu in Fassung {nummer}":
        "New in version {nummer}",
    "Sprache":
        "Language",
    "In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.":
        "The page speaks this language, and writes its [Bericht:pl] in it.",
    "Auch Claude antwortet in ihr.":
        "Claude answers in it too.",
    "Ein Wechsel lädt die Seite neu; dein Stand bleibt.":
        "Switching reloads the page; your work stays.",
    "Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.":
        "The German version is authoritative; the other languages are translations.",
    "Die Sprache der Seite – ein Wechsel lädt sie neu":
        "The language of the page – switching reloads it",
    "Sprache wechseln":
        "Switch language",
    (
        "Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als Datei "
        "gespeichert ist, wäre nach dem Wechsel weg."):
        (
            (
                "The current state cannot be stored in this browser. Whatever is not saved as "
                "[Datei:a] would be gone after switching.")),
    "Trotzdem wechseln":
        "Switch anyway",
    "Die Seite lädt neu, in der gewählten Sprache.":
        "The page reloads in the chosen language.",
    "Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.":
        "This browser cannot remember a choice – the language stays.",
    "Darstellung":
        "Appearance",
    "Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, bis du sie änderst.":
        "The page light or dark. The choice stays in this browser until you change it.",
    "hell":
        "light",
    "dunkel":
        "dark",
    "Die Seite hell oder dunkel – Klicken schaltet um":
        "The page light or dark – click to switch",
    "Programm":
        "Program",
    "Updates":
        "Updates",
    "Alles zurücksetzen":
        "Reset everything",
    (
        "Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas behalten will, "
        "speichert es vorher als Datei; «Öffnen» holt es zurück."):
        (
            (
                "What the page has loaded for working offline stays. Whoever wants to keep "
                "something saves it as [Datei:a] first; “Open” brings it back.")),
    "Alle Projekte speichern":
        "Save all [Projekt:pl]",
    "Alles zurücksetzen …":
        "Reset everything …",
    "«{name}»":
        "“{name}”",
    "alle Projekte mit ihren Sandboxen":
        "all [Projekt:pl] with their sandboxes",
    "das Projekt {name} mit seinen Sandboxen":
        "the [Projekt:sg] {name} with its sandboxes",
    "die {n} Projekte {namen} mit ihren Sandboxen":
        "the {n} [Projekt:pl] {namen} with their sandboxes",
    "einen aufbewahrten Stand":
        "one kept state",
    "{n} aufbewahrte Stände":
        "{n} kept states",
    (
        "die Einstellungen der Oberfläche, etwa die Darstellung, wo die Werkzeuge im "
        "Zeichenfenster stehen und welche Bereiche zugeklappt sind"):
        (
            (
                "the settings of the interface, such as the appearance, where the tools sit in the"
                " [Zeichnung:sg] window and which panels are collapsed")),
    (
        "Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in deinem "
        "Browser abgelegt hat: {rest}."):
        (
            "Deletes the working state in {datei}: {projekte}. Also everything this page has "
            "stored in your browser: {rest}."),
    "Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.":
        "Deletes everything this page has stored in your browser: {alles}.",
    "Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.":
        "After that the page starts as on the first visit, light and with the [Beispiel:sg].",
    (
        "Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich nicht "
        "zurücknehmen."):
        "The current state is not yet saved as [Datei:a]. Resetting cannot be undone.",
    "Zurücksetzen lässt sich nicht zurücknehmen.":
        "Resetting cannot be undone.",
    "Zurücksetzen":
        "Reset",
    "Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.":
        (
            (
                "The working state and everything in the browser go away; the page starts over, "
                "with the [Beispiel:sg].")),
    "Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.":
        "Everything in the browser goes away; the page starts over, with the [Beispiel:sg].",
}

#: Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher
#: Satz hat sich geändert, und die Übersetzung zog mit
#: (``werkzeug/sprache_nachziehen.py``). Sie gilt weiter; fertig ist die
#: Sprache erst, wenn hier nichts mehr steht.
ZU_PRUEFEN: FrozenSet[str] = frozenset()
