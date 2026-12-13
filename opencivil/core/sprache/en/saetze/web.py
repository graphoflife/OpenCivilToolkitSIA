# Die Sätze aus opencivil/web/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " – {urteil}, ": " – {urteil}, ",
    "'{kennung}' ist kein Balkensystem.": "“{kennung}” is not [Balkensystem:a].",
    "'{kennung}' ist kein Fachwerkmodell.": "“{kennung}” is not [Fachwerkmodell:a].",
    "Baustahl – elastisch-plastisch": "[Baustahl:Sg] – elastic-plastic",
    "Bemessungswert {d} oder charakteristischer {k}":
        "[Bemessungswert:Sg] {d} or [charakteristischer Wert:sg] {k}",
    "Beton – Parabel-Rechteck-Beziehung": "[Beton:Sg] – parabola-rectangle relationship",
    "Betonstahl – bilineare Beziehung": "[Betonstahl:Sg] – bilinear relationship",
    "Der Anfrage «{name}» {n:fehlt|fehlen} {fehlt}.":
        "The request “{name}” is missing {n:the field|the fields} {fehlt}.",
    "Der Einsetzpunkt muss zwei Zahlen haben.": "The insertion point must have two numbers.",
    "Der Wert des Schnitts ist keine Zahl: {wert!r}.":
        "The value of the cut is not a number: {wert!r}.",
    "Der äquivalente E-Modul der Platte oder Querschnittsanalyse bei N und M":
        "The equivalent E-modulus of the [Platte:sg] or [Querschnittsanalyse:sg] at N and M",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt keine.":
        "The request “{name}” does not know {fremd} – it takes none.",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt {namen}.":
        "The request “{name}” does not know {fremd} – it takes {namen}.",
    "Die Masse einer Vorlage müssen Zahlen sein.": "The dimensions of [Vorlage:a] must be numbers.",
    "Die Stahlfläche der ganzen Linie, von Hand":
        "The steel area of the whole line, entered by hand",
    "Drillmoment m_xy": "Twisting [Moment:sg] m_xy",
    "E_cm des Betons, den der Querschnitt mitbringt":
        "E_cm of the [Beton:sg] that comes with the [Querschnitt:sg]",
    "Ein Balkensystem lässt sich «teilen» oder «umkehren», nicht «{aktion}».":
        "[Balkensystem:A] can be “teilen” (split) or “umkehren” (reversed), not “{aktion}”.",
    "Ein Profil dreht sich um {drehungen} Grad.": "[Profil:A] rotates by {drehungen} degrees.",
    "Ein Punkt zum Teilen hat hier {soll} Zahlen, nicht {ist}.":
        "A splitting point has {soll} numbers here, not {ist}.",
    "Eine Liste von Einträgen «{liste}» hat ein Projekt nicht.":
        "[Projekt:A] has no list of [Eintrag:pl] “{liste}”.",
    "Einen Fall «{fall}» gibt es in «{teil.eintrag.name}» nicht. Gerechnet sind: {gerechnet}.":
        "There is no case “{fall}” in “{teil.eintrag.name}”. Calculated: {gerechnet}.",
    "Erforderlicher Biegewiderstand m_xu, unten: m_x + |m_xy|":
        "Required [Biegewiderstand:sg] m_xu, bottom: m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m_yu, unten: m_y + |m_xy|":
        "Required [Biegewiderstand:sg] m_yu, bottom: m_y + |m_xy|",
    "Erforderlicher Biegewiderstand m′_xu, oben: −m_x + |m_xy|":
        "Required [Biegewiderstand:sg] m′_xu, top: −m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m′_yu, oben: −m_y + |m_xy|":
        "Required [Biegewiderstand:sg] m′_yu, top: −m_y + |m_xy|",
    "Es halten {wer}.": "Holding: {wer}.",
    "Es zählt der Lastfall {lastfall}.": "[Lastfall:Sg] {lastfall} governs.",
    (
        "F = {F} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad F / γ_R = {grad} – "
        "{urteil}."):
        (
            "F = {F} with the [Bemessungswert:pl] of the strength, [Erfüllungsgrad:sg] F / γ_R = "
            "{grad} – {urteil}."),
    "Geschnitten wird bei {groessen}, nicht bei '{fest}'.":
        "The cut is made at {groessen}, not at “{fest}”.",
    (
        "Gezeichnet für Drähte und Stäbe, E_p = {E_p:.0f} N/mm². Litzen steigen mit E_p = "
        "{E_litze:.0f} N/mm² flacher an und fliessen ab ε_pd = {eps_litze:.2f} ‰ statt "
        "{eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."):
        (
            "Drawn for wires and bars, E_p = {E_p:.0f} N/mm². [Litze:Pl] rise less steeply with "
            "E_p = {E_litze:.0f} N/mm² and yield from ε_pd = {eps_litze:.2f} ‰ instead of "
            "{eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."),
    "Hauptquerkraft v_0": "Principal [Querkraft:sg] v_0",
    "Holz – linear bis zum Bruch": "[Holz:Sg] – linear up to [Bruch:sg]",
    "In der Anfrage «{name}» muss «{feld.name}» {feld.art.wort} sein, nicht {wert}.":
        "In the request “{name}”, “{feld.name}” must be {feld.art.wort}, not {wert}.",
    "Lager längs": "Longitudinal [Auflager:sg]",
    "Lager quer": "Transverse [Auflager:sg]",
    "Lager quer y": "Transverse [Auflager:sg] y",
    "Lager quer z": "Transverse [Auflager:sg] z",
    "Lagerkräfte": "[Auflagerkraft:Pl]",
    "Längs der Linie: fest oder gebettet": "Along the line: fixed or on [Bettung:a]",
    "Massgebend: {nachweis}, {fall} – {urteil}, ": "Governing: {nachweis}, {fall} – {urteil}, ",
    "Moment M": "[Moment:Sg] M",
    "Moment M_y": "[Moment:Sg] M_y",
    "Moment M_z": "[Moment:Sg] M_z",
    "Moment m_x": "[Moment:Sg] m_x",
    "Moment m_y": "[Moment:Sg] m_y",
    "Normalkraft N": "[Normalkraft:Sg] N",
    "Ohne Kombination kein Nachweis.": "No combination, no [Nachweis:sg].",
    "OpenCivilToolkitSIA – Berechnung nach den Normen des SIA":
        "OpenCivilToolkitSIA – [Berechnung:sg] to the SIA [Norm:pl]",
    "Profilblechstahl – elastisch-plastisch": "[Profilblechstahl:Sg] – elastic-plastic",
    (
        "Quer zur Linie, auf der Seite der gestrichelten Faser: fest – der Stab biegt sich nicht "
        "–, oder gebettet"):
        (
            "Transverse to the line, on the side of the dashed fibre: fixed – the [Stab:sg] does "
            "not bend –, or on [Bettung:a]"),
    "Quer zur Linie, in y des Stabs: fest oder gebettet":
        "Transverse to the line, in y of the [Stab:sg]: fixed or on [Bettung:a]",
    "Quer zur Linie, in z des Stabs – zur gestrichelten Faser: fest oder gebettet":
        (
            "Transverse to the line, in z of the [Stab:sg] – towards the dashed fibre: fixed or on"
            " [Bettung:a]"),
    "Querkraft V": "[Querkraft:Sg] V",
    "Querkraft V_y": "[Querkraft:Sg] V_y",
    "Querkraft V_z": "[Querkraft:Sg] V_z",
    "Querkraft v_x": "[Querkraft:Sg] v_x",
    "Querkraft v_y": "[Querkraft:Sg] v_y",
    "Spannstahl – bilineare Beziehung": "[Spannstahl:Sg] – bilinear relationship",
    "Stäbe ⌀ im Abstand s über die Länge L, verschmiert: L/s · π⌀²/4":
        "Bars ⌀ at spacing s over the length L, smeared: L/s · π⌀²/4",
    "Torsionsmoment T": "[Torsionsmoment:Sg] T",
    "Um {d}° gegen den Uhrzeigersinn gedreht": "Rotated by {d}° anticlockwise",
    "Unbekannte Ziele: {ziele}": "Unknown targets: {ziele}",
    "Verdrehung": "[Verdrehung:Sg]",
    "Verdrehung φ": "[Verdrehung:Sg] φ",
    "Verschiebung": "[Verschiebung:Sg]",
    (
        "Wo das Bauteil plastisch stauchen kann ({referenz}): bei f_c,0,d waagrecht bis ε_cu = "
        "{eps_cu:.2f} ‰."):
        (
            "Where the [Bauteil:sg] can shorten plastically ({referenz}): horizontal at f_c,0,d up"
            " to ε_cu = {eps_cu:.2f} ‰."),
    "Zum Teilen fehlt die Stelle: «stelle», «anteil» oder «punkt».":
        "The position for splitting is missing: “stelle”, “anteil” or “punkt”.",
    "auf Druck elastisch-plastisch": "elastic-plastic in compression",
    "ein Objekt": "an object",
    "ein Projekt (ein Objekt)": "[Projekt:a] (an object)",
    "ein Text": "a text",
    "eine Liste, je Eintrag {wort}": "a list, each [Eintrag:sg] {wort}",
    "eine Zahl": "a number",
    "eine ganze Zahl": "an integer",
    "längs": "longitudinal",
    "true oder false": "true or false",
    "vereinfacht (Spannungsblock)": "simplified ([Spannungsblock:sg])",
    "{grund} → kein Nachweis.": "{grund} → no [Nachweis:sg].",
    "{name} mit ΔR_d = {delta} kN/m": "{name} with ΔR_d = {delta} kN/m",
    "{wer}: {urteil}, {grad}": "{wer}: {urteil}, {grad}",
    "{wo} hat keine Lastfälle.": "{wo} has no [Lastfall:pl].",
    "«{teil.eintrag.name}» hat keine Bilder je Fall.":
        "“{teil.eintrag.name}” has no images per case.",
    "η_t = {eta:g}: eine Einwirkung, die nicht stossartig ist":
        "η_t = {eta:g}: [Einwirkung:a] that is not impact-like",
    (
        "σ = 0 bis {blockanteil:.2f}·ε_c2d, darüber f_cd. Entspricht der Druckzone {BLOCKANTEIL}·x"
        " der Handrechnung."):
        (
            "σ = 0 up to {blockanteil:.2f}·ε_c2d, f_cd beyond. Corresponds to the [Druckzone:sg] "
            "{BLOCKANTEIL}·x of the [Handrechnung:sg]."),
    "⌀ und Teilung": "⌀ and [Teilung:sg]",
}
