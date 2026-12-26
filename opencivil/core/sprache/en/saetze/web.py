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
    " ({bruch})": " ({bruch})",
    "; in «{name}» ": "; in “{name}” ",
    "Alle Nachweise erfüllt, kleinstes {alpha}.": "All [Nachweis:pl] satisfied, smallest {alpha}.",
    "Am Schnitt {weg} {V_d}, {V_Rd}.": "At [Schnitt:sg] {weg} {V_d}, {V_Rd}.",
    "An der Stufe von {bereich} kein eigener Schnitt: innerhalb ist kein Platz für ihn.":
        "No separate [Schnitt:sg] at the step of {bereich}: there is no room for it inside.",
    "An der Stufe von {bereich} {V_d}, {V_Rd}.": "At the step of {bereich} {V_d}, {V_Rd}.",
    "Auf Druck {R_a} und {R_i}, auf Zug {R_a_zug} und {R_i_zug}.":
        "In compression {R_a} and {R_i}, in tension {R_a_zug} and {R_i_zug}.",
    "Aus dem Versuch {R_druck} auf Druck und {R_zug} auf Zug.":
        "From the test {R_druck} in compression and {R_zug} in tension.",
    "Beton {beton}, Längsbewehrung {stahl}.": "[Beton:Sg] {beton}, [Längsbewehrung:sg] {stahl}.",
    "Blass: Punkte mit anderem N.": "Pale: points with a different N.",
    (
        "Daneben je Richtung die Querkraft V und das Moment M des Kerns, unter jedem Geschoss; der"
        " Kragarm ist unten eingespannt. Angeschrieben ist der Wert am Fuss, M am Fuss ist {M_0}."):
        (
            "Beside it, for each direction, the [Querkraft:sg] V and the [Moment:sg] M of the "
            "[Kern:sg], below each [Geschoss:sg]; the [Kragarm:sg] is fixed at the bottom. The "
            "value at the base is labelled; M at the base is {M_0}."),
    (
        "Davon zählen {zaehlen} in (68); die übrigen {nicht}, blass, queren den Schnitt, wo er "
        "nicht zählt (Figur 23a)."):
        (
            "Of these, {zaehlen} count in (68); the remaining {nicht}, pale, cross the "
            "[Schnitt:sg] where it does not count (Figure 23a)."),
    "Der Zustand der Suche ist nicht lesbar.": "The state of the search cannot be read.",
    (
        "Die Leiste mit den meisten Ankern, längs geschnitten, massstäblich bis auf die Köpfe: "
        "Anker {phi} aus {stahl}, {h_A}."):
        (
            "The rail with the most studs, cut lengthwise, to scale except for the heads: studs "
            "{phi} made of {stahl}, {h_A}."),
    (
        "Die Leiste steht in {bereich}, {h} mm dick; rechts seine Stufe, dahinter {h_stufe:.0f} "
        "mm. Von der Stufe bleibt sie c_nom weg."):
        (
            "The rail lies in {bereich}, {h} mm thick; on the right its step, beyond it "
            "{h_stufe:.0f} mm. It stays c_nom away from the step."),
    (
        "Die Leiste steht in {bereich}, {h} mm dick; seine Stufe liegt weiter draussen. Von der "
        "Stufe bleibt sie c_nom weg."):
        (
            "The rail lies in {bereich}, {h} mm thick; its step lies further out. It stays c_nom "
            "away from the step."),
    (
        "Die Linie mit den meisten Bügelschenkeln, längs geschnitten, massstäblich bis auf die "
        "Biegungen: Bügelschenkel {phi} aus {stahl}, {h_A}."):
        (
            "The line with the most [Bügel:sg] legs, cut lengthwise, to scale except for the "
            "bends: [Bügel:sg] legs {phi} made of {stahl}, {h_A}."),
    (
        "Die Linie steht in {bereich}, {h} mm dick; rechts seine Stufe, dahinter {h_stufe:.0f} mm."
        " Von der Stufe bleibt sie c_nom weg."):
        (
            "The line lies in {bereich}, {h} mm thick; on the right its step, beyond it "
            "{h_stufe:.0f} mm. It stays c_nom away from the step."),
    (
        "Die Linie steht in {bereich}, {h} mm dick; seine Stufe liegt weiter draussen. Von der "
        "Stufe bleibt sie c_nom weg."):
        (
            "The line lies in {bereich}, {h} mm thick; its step lies further out. It stays c_nom "
            "away from the step."),
    (
        "Die Linie zeigt {J} über die Tiefe: {formel}. Am Fuss der untersten Schicht noch "
        "{J_fuss}; darunter gilt der Baugrund als unzusammendrückbar."):
        (
            "The line shows {J} over the depth: {formel}. At the bottom of the lowest layer still "
            "{J_fuss}; below it the [Baugrund:sg] is taken as incompressible."),
    "Die übrigen Nachweise erfüllt, kleinstes {alpha}.":
        "The other [Nachweis:pl] satisfied, smallest {alpha}.",
    (
        "Durchstanzbewehrung an der Stufe von {bereich}: {name} im Abstand {abstaende} von der "
        "Stufe."):
        (
            "[Durchstanzbewehrung:Sg] at the step of {bereich}: {name} at a distance of "
            "{abstaende} from the step."),
    "Durchstanzbewehrung: {name} im Abstand {abstaende} vom Rand der Stütze.":
        (
            "[Durchstanzbewehrung:Sg]: {name} at a distance of {abstaende} from the [Rand:sg] of "
            "the [Stütze:sg]."),
    "Durchstanzbewehrung: {name} im Abstand {abstaende} vom Rand des Pilzes.":
        (
            "[Durchstanzbewehrung:Sg]: {name} at a distance of {abstaende} from the [Rand:sg] of "
            "the [Stahlpilz:sg]."),
    (
        "Es trägt nur das Tragglied aus {stahl}, aussen um die Abrostung {dt} verkleinert: "
        "gestrichelt (SIA 267:2013, 9.5.2.4.8)."):
        (
            "Only the steel element made of {stahl} carries, reduced on the outside by the "
            "[Abrostung:sg] {dt}: dashed (SIA 267:2013, 9.5.2.4.8)."),
    "Es trägt nur das Tragglied aus {stahl}; ohne Abrostung, {dt}.":
        "Only the steel element made of {stahl} carries; without [Abrostung:sg], {dt}.",
    (
        "Gestrichelt, so weit sie ins Bild fallen, die Grenzen: neben M und V der Widerstand des "
        "Pfahls mit der Normalkraft in derselben Tiefe, neben p der Erdwiderstand {p_E}."):
        (
            "Dashed, where they fall within the figure, the limits: next to M and V the "
            "[Widerstand:sg] of the [Pfahl:sg] with the [Normalkraft:sg] at the same depth, next "
            "to p the [Erdwiderstand:sg] {p_E}."),
    (
        "Gestrichelt, was nicht zählt: weiter als {grenze} von den Ecken grosser Stützen und "
        "entlang von Wänden, und was hinter Aussparungen liegt."):
        (
            "Dashed, what does not count: further than {grenze} from the [Ecke:pl] of large "
            "[Stütze:pl] and along [Wand:pl], and what lies behind [Aussparung:pl]."),
    "Getönt die Plattenbereiche mit ihrer Dicke; an der Stütze gilt {d}.":
        "Shaded: the [Platte:sg] zones with their thickness; at the [Stütze:sg], {d} applies.",
    "Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr":
        "[Gleitkörper:Sg] according to Prandtl: {H} below the [Fundamentsohle:sg], {L} beside it",
    "Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr – gezeichnet für {ohne}":
        (
            "[Gleitkörper:Sg] according to Prandtl: {H} below the [Fundamentsohle:sg], {L} beside "
            "it – drawn for {ohne}"),
    (
        "Hinterlegt, wo sie zählen: von {von} bis {bis} vom Rand der gestützten Fläche – {n} je "
        "Leiste (Gleichung (68))."):
        (
            "Highlighted where they count: from {von} to {bis} from the [Rand:sg] of the supported"
            " area – {n} per rail (equation (68))."),
    (
        "Hinterlegt, wo sie zählen: von {von} bis {bis} vom Rand der gestützten Fläche – {n} je "
        "Linie (Gleichung (68))."):
        (
            "Highlighted where they count: from {von} to {bis} from the [Rand:sg] of the supported"
            " area – {n} per line (equation (68))."),
    (
        "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
        "rechts und y nach oben: {wo}. Am Fuss die Nummern seiner getrennten Teile, wo er aus "
        "mehreren besteht."):
        (
            "For each [Geschoss:sg] its [Kern:sg] in [Grundriss:sg], reduced and all at the same "
            "scale, x to the right and y upwards: {wo}. At the base the numbers of its separate "
            "parts, where it consists of several."),
    (
        "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
        "rechts und y nach oben: «{kern}» in jedem. Am Fuss die Nummern seiner getrennten Teile, "
        "wo er aus mehreren besteht."):
        (
            "For each [Geschoss:sg] its [Kern:sg] in [Grundriss:sg], reduced and all at the same "
            "scale, x to the right and y upwards: “{kern}” in each. At the base the numbers of its"
            " separate parts, where it consists of several."),
    "Leer: die des ersten Falls, «{name}».": "Hollow: those of the first case, “{name}”.",
    "Leer: ohne Fall N = 0.": "Hollow: without a case, N = 0.",
    "Links der Stahlpilz {pilz}: an ihm setzen die Bügel an.":
        "On the left the [Stahlpilz:sg] {pilz}: the [Bügel:pl] start from it.",
    "Links der Stahlpilz {pilz}: an ihm setzen die Leisten an.":
        "On the left the [Stahlpilz:sg] {pilz}: the rails start from it.",
    "Länge des Fundaments {L}, senkrecht zum Bild.":
        "Length of the [Fundament:sg] {L}, perpendicular to the figure.",
    "Länge des Fundaments {L}, senkrecht zum Schnitt.":
        "Length of the [Fundament:sg] {L}, perpendicular to the [Schnitt:sg].",
    (
        "Mantel {R_s} und Fuss {R_b}: {R_a}. Rechts der Achse die Mantelreibung {q_s} je Stück, "
        "unten der Spitzendruck {q_b}."):
        (
            "Shaft {R_s} and toe {R_b}: {R_a}. To the right of the [Achse:sg] the "
            "[Mantelreibung:sg] {q_s} per segment, at the bottom the [Spitzendruck:sg] {q_b}."),
    "Masse in mm, massstäblich.": "Dimensions in mm, to scale.",
    "Mit charakteristischen Werten der Festigkeit F = {F}.":
        "With [charakteristischer Wert:pl] of the [Scherfestigkeit:sg] F = {F}.",
    "Nachweisschnitt im Abstand {abstand} um die gestützte Fläche; wirksam {u} mit {k_e}.":
        (
            "[Nachweisschnitt:Sg] at a distance of {abstand} around the supported area; effective "
            "{u} with {k_e}."),
    "Nicht alle Nachweise erfüllt, kleinstes {alpha}.":
        "Not all [Nachweis:pl] satisfied, smallest {alpha}.",
    "Nicht gerechnet.": "Not calculated.",
    "Ohne Bewehrung {vergleich}.": "Without [Bewehrung:sg] {vergleich}.",
    "Ohne Schicht keine Setzung.": "No layer, no [Setzung:sg].",
    "Quer, in «{name}» ": "Transverse, in “{name}” ",
    "Querkraft und Torsion sind nicht nachgewiesen → kein Schubfluss.":
        "[Querkraft:Sg] and [Torsion:sg] are not verified → no [Schubfluss:sg].",
    "Richtung {r}: {vergleich}{urteil}{grad} (39).":
        "Direction {r}: {vergleich}{urteil}{grad} (39).",
    (
        "Schnitt an der Stufe von {bereich} ({farbe}) im Abstand {abstand} ausserhalb des "
        "Bereichs, mit {d_v} der dünneren Platte."):
        (
            "[Schnitt:Sg] at the step of {bereich} ({farbe}) at a distance of {abstand} outside "
            "the zone, with {d_v} of the thinner [Platte:sg]."),
    (
        "Schnitt an der Stufe von {bereich} ({farbe}) im Abstand {abstand} innerhalb des Bereichs,"
        " mit {d_v} der dünneren Platte."):
        (
            "[Schnitt:Sg] at the step of {bereich} ({farbe}) at a distance of {abstand} inside the"
            " zone, with {d_v} of the thinner [Platte:sg]."),
    (
        "Schnitt {weg} ({farbe}): der schwächste um die Stütze; jedes Stück zählt mit {k_r_d_v} "
        "seiner Stelle."):
        (
            "[Schnitt:Sg] {weg} ({farbe}): the weakest around the [Stütze:sg]; each segment counts"
            " with the {k_r_d_v} at its location."),
    (
        "Stahlpilz: {pilz}. Seine gestützte Fläche reicht bis an die Enden der Stege; der Schnitt "
        "um sie (violett) liegt {abstand} weit aussen. Den Widerstand des Pilzes selbst bestätigt "
        "der Hersteller."):
        (
            "[Stahlpilz:Sg]: {pilz}. Its supported area extends to the ends of the [Steg:pl]; the "
            "[Schnitt:sg] around it (violet) lies {abstand} further out. The [Widerstand:sg] of "
            "the [Stahlpilz:sg] itself is confirmed by the manufacturer."),
    (
        "Tragsicherheit, mit {E_sd}; der Kopf eingespannt. Die Tiefe z ab Terrain, die Querkraft H"
        " in Richtung von y, das Moment dreht wie H über dem Kopf."):
        (
            "[Tragsicherheit:Sg], with {E_sd}; the head fixed. The depth z below the [Boden:sg] surface,"
            " the [Querkraft:sg] H in the direction of y, the [Moment:sg] turns like H above the "
            "head."),
    (
        "Tragsicherheit, mit {E_sd}; der Kopf frei drehbar. Die Tiefe z ab Terrain, die Querkraft "
        "H in Richtung von y, das Moment dreht wie H über dem Kopf."):
        (
            "[Tragsicherheit:Sg], with {E_sd}; the head free to rotate. The depth z below the [Boden:sg]"
            " surface, the [Querkraft:sg] H in the direction of y, the [Moment:sg] turns like H "
            "above the head."),
    "Um den Pilz ohne Bewehrung: {V_d}, {V_Rd}.":
        "Around the [Stahlpilz:sg] without [Bewehrung:sg]: {V_d}, {V_Rd}.",
    "Um die Stütze {V_d}, {V_Rd}.": "Around the [Stütze:sg] {V_d}, {V_Rd}.",
    "Undrainiert: kein Gleitkörper gezeichnet.": "Undrained: no [Gleitkörper:sg] drawn.",
    "blau": "blue",
    "braun": "brown",
    "gehalten": "held",
    "grün": "green",
    "keine Einwirkung": "no [Einwirkung:sg]",
    "türkis": "turquoise",
    "{S_d}, {F_d}, {M_0} – mit q = 1.0 für Abheben und Kippen (16.5.1.9): {F_d_1}, {M_0_1}.":
        (
            "{S_d}, {F_d}, {M_0} – with q = 1.0 for uplift and overturning (16.5.1.9): {F_d_1}, "
            "{M_0_1}."),
    "{geschosse}: {grund}.": "{geschosse}: {grund}.",
    "{gruende} Die Nachweise mit Durchstanzbewehrung sind darum nicht geführt.":
        (
            "{gruende} The [Nachweis:pl] with [Durchstanzbewehrung:sg] are therefore not carried "
            "out."),
    (
        "{name}: {N_Ed} · {T_Ed} · {delta_R} – die Kräfte im Verhältnis zueinander, nicht im "
        "Massstab der Längen"):
        (
            "{name}: {N_Ed} · {T_Ed} · {delta_R} – the forces in proportion to one another, not to"
            " the scale of the lengths"),
    "{raster}; es zählen {zaehlen}.": "{raster}; {zaehlen} count.",
    "{titel} ({figur})": "{titel} ({figur})",
    "{urteil}: {gruende}.": "{urteil}: {gruende}.",
    "«{kern}» in {geschosse}": "“{kern}” in {geschosse}",
    "Äusserer Schnitt (orange) im Abstand {abstand} um die äussersten Anker: {u}, {V_d}, {V_Rd}.":
        (
            "Outer [Schnitt:sg] (orange) at a distance of {abstand} around the outermost studs: "
            "{u}, {V_d}, {V_Rd}."),
    (
        "Äusserer Schnitt (orange) im Abstand {abstand} um die äussersten Bügelschenkel: {u}, "
        "{V_d}, {V_Rd}."):
        (
            "Outer [Schnitt:sg] (orange) at a distance of {abstand} around the outermost "
            "[Bügel:sg] legs: {u}, {V_d}, {V_Rd}."),
    "normal": "normal",
    "stossartig": "impact-like",
    "{erklaerung} η_w = {eta_w:g} ({tabelle}).": "{erklaerung} η_w = {eta_w:g} ({tabelle}).",
    "{erklaerung} – γ_f = {gamma_f:.1f}": "{erklaerung} – γ_f = {gamma_f:.1f}",
    "{stellung}, η_w = {eta_w:g}": "{stellung}, η_w = {eta_w:g}",
    "η_t = {eta:g}: stossartig, {beispiele} ({referenz})":
        "η_t = {eta:g}: impact-like, {beispiele} ({referenz})",
    "Schlaff: gerechnet unter der Mitte – dort ist die Setzung am grössten (Kap. 8.10).":
        "Flexible: calculated below the centre – the [Setzung:sg] is greatest there (ch. 8.10).",
    (
        "Starr: gerechnet im Punkt K, {x} längs {L} und {y} längs {B} von einer Ecke – seine "
        "Setzung ist die mittlere des Fundaments (Kap. 8.10, Bild 8.15)."):
        (
            "Rigid: calculated at point K, {x} along {L} and {y} along {B} from a [Ecke:sg] – its "
            "[Setzung:sg] is the mean [Setzung:sg] of the [Fundament:sg] (ch. 8.10, Figure 8.15)."),
    "Form mit {bezuege}": "Shape with {bezuege}",
    "Verschiebung u_x": "[Verschiebung:Sg] u_x",
    "Verschiebung u_z": "[Verschiebung:Sg] u_z",
    "eine Zahl oder ein Bruch als Text wie «1/3»": "a number or a fraction as text, such as “1/3”",
    "{wo} hat keine Schichten.": "{wo} has no layers.",
    "Aussen daran der Wasserdruck.": "Outside it, the water pressure.",
    "Beim Ruhedruck gleitet der Boden nicht – es gibt keinen Gleitkeil.":
        "At rest, the [Boden:sg] does not slide – there is no [Gleiten:sg] wedge.",
    "Bemessungswerte je Meter Wand: {werte}.":
        "[Bemessungswert:Pl] per metre of [Wand:sg]: {werte}.",
    "Charakteristisch {E_h} und {E_v}, in der Tiefe {z}.":
        "[charakteristischer Wert:Pl] {E_h} and {E_v}, at depth {z}.",
    "Das Wasser {W}, in der Tiefe {z}.": "The water {W}, at depth {z}.",
    "Heller der Teil aus der veränderlichen Auflast.":
        "Lighter: the part from the variable [Auflast:sg].",
    "Links der Erddruck waagrecht, charakteristisch, in kN/m².":
        "On the left, the [Erddruck:sg], horizontal, characteristic, in kN/m².",
    "Links der Erdwiderstand waagrecht, charakteristisch, in kN/m².":
        "On the left, the [Erdwiderstand:sg], horizontal, characteristic, in kN/m².",
    "Ausmittig um {e_b} und {e_L}: gerechnet auf {b} und {L}, wo die Last mittig steht.":
        (
            "Eccentric by {e_b} and {e_L}: calculated on {b} and {L}, where the [Last:sg] is "
            "centred."),
    "Ausmittig um {e_b}: gerechnet auf {b}, wo die Last mittig steht.":
        "Eccentric by {e_b}: calculated on {b}, where the [Last:sg] is centred.",
    (
        "Starr: gerechnet im Punkt K, {y} vom Rand des Streifens – seine Setzung ist die mittlere "
        "des Fundaments (Kap. 8.10, Bild 8.15)."):
        (
            "Rigid: calculated at point K, {y} from the [Rand:sg] of the strip – its [Setzung:sg] "
            "is the mean [Setzung:sg] of the [Fundament:sg] (ch. 8.10, Figure 8.15)."),
    "Streifen, senkrecht zum Bild unendlich lang: Kräfte und Widerstände je Meter.":
        (
            "Strip, infinitely long perpendicular to the figure: forces and [Widerstand:pl] per "
            "metre."),
    "Streifen, senkrecht zum Schnitt unendlich lang.":
        "Strip, infinitely long perpendicular to the [Schnitt:sg].",
    (
        "Auf der Schräge wird weiter geschnitten: im Schnitt kurze Striche an ihr, im Grundriss "
        "zart die weiteren Nachweisschnitte."):
        (
            "Further [Schnitt:pl] are taken on the sloping part: short marks on it in the "
            "[Schnitt:sg], the further [Nachweisschnitt:pl] faint in the [Grundriss:sg]."),
    (
        "Gestrichelt die Schnitte der Biegung, strichpunktiert die der Querkraft; die Pressung mit"
        " dem Gewicht von Fundament und Auflast."):
        (
            "Dashed: the [Schnitt:pl] for [Biegung:sg]; dash-dotted: those for [Querkraft:sg]; the"
            " contact pressure with the weight of the [Fundament:sg] and the [Auflast:sg]."),
    "Im Grundriss die Nachweisschnitte des Durchstanzens, der erste d_v/2 um die Stütze.":
        (
            "In the [Grundriss:sg], the [Nachweisschnitt:pl] for [Durchstanzen:sg], the first at "
            "d_v/2 around the [Stütze:sg]."),
    "In der Bodenplatte ihr Schnitt, 0.5·d_v innerhalb der Vertiefung, wo die Platte einspringt.":
        (
            "In the base [Platte:sg], its [Nachweisschnitt:sg], 0.5·d_v inside the thickening, "
            "where the [Platte:sg] steps back."),
    "Streifen, senkrecht zum Schnitt unendlich lang: Kräfte und Pressung je Meter.":
        (
            "Strip [Fundament:sg], infinitely long perpendicular to the [Schnitt:sg]: forces and "
            "contact pressure per metre."),
    "{name}, {faktor}: {N} – die Resultierende liegt nicht innerhalb der Sohle, keine Pressung.":
        (
            "{name}, {faktor}: {N} – the resultant does not lie within the [Fundamentsohle:sg], no"
            " contact pressure."),
    "{name}, {faktor}: {N}, {sigma}": "{name}, {faktor}: {N}, {sigma}",
    "Die Stäbe {stab} enden gerade: {l_g} bis vor den Rand fassen {l_bd}.":
        "The bars {stab} end straight: {l_g} up to the [Rand:sg] accommodate {l_bd}.",
    "Die Stäbe {stab} sind am Rand aufgebogen und oben weitergeführt, {l_o}; {l_bd}.":
        (
            "The bars {stab} are bent up at the [Rand:sg] and continued along the top, {l_o}; "
            "{l_bd}."),
    "Die Stäbe {stab} sind am Rand aufgebogen, {l_s}; {l_bd}.":
        "The bars {stab} are bent up at the [Rand:sg], {l_s}; {l_bd}.",
    "Charakteristische Schneelasten in kN/m² Grundriss; auf dem Gelände liegen {s_k}.":
        "Characteristic [Schneelast:pl] in kN/m² of [Grundriss:sg]; on the terrain lie {s_k}.",
    (
        "Lastmodell 2: Der Wind hat von einer Seite die Hälfte des Schnees weggetragen. Jedes der "
        "drei Bilder kann massgebend sein."):
        (
            "[Last:Sg] model 2: the [Wind:sg] has carried off half of the [Schnee:sg] from one "
            "side. Any of the three pictures can govern."),
    "Neben dem höheren Bau liegen {q}, das Dreieck reicht {l_s} weit.":
        "Next to the taller [Gebäude:sg] lie {q}, and the triangle extends {l_s}.",
    "Reduktionsbeiwerte {psi_0}, {psi_1} und {psi_2}.":
        "Reduction factors {psi_0}, {psi_1} and {psi_2}.",
    "Kragt das Dach aus, kommt an seinem Rand der Überhang dazu: {Q}.":
        (
            "If the [Dach:sg] extends beyond the [Wand:sg], the [Schnee:sg] overhang is added at "
            "its [Rand:sg]: {Q}."),
    "Beiwerte der Tabelle {nummer}: {form}.": "Coefficients of table {nummer}: {form}.",
    "Charakteristische Winddrücke in kN/m², Druck positiv, Sog negativ; der Staudruck ist {q_p}.":
        (
            "Characteristic [Wind:sg] pressures in kN/m², pressure positive, suction negative; the"
            " [Staudruck:sg] is {q_p}."),
    "Kräfte auf das ganze Gebäude: {Q_1} quer, {Q_2} längs, {Q_3} lotrecht.":
        "Forces on the whole [Gebäude:sg]: {Q_1} across, {Q_2} along, {Q_3} vertical.",
    (
        "Die Pfeile sind die Gewichte, charakteristisch; unter der Sohle die Pressung mit den "
        "Beiwerten des gewählten Falls und wo ihre Resultierende steht. Alles je Meter Mauer."):
        (
            "The arrows are the weights, characteristic; below the [Fundamentsohle:sg] the contact"
            " pressure with the factors of the selected case and where its resultant acts. "
            "Everything per metre of retaining [Wand:sg]."),
    (
        "Gestrichelt die gedachte Ebene am Ende der Fussplatte, rechts daran der Erddruck "
        "waagrecht, charakteristisch, in kN/m²; heller der Teil aus der veränderlichen Auflast."):
        (
            "Dashed, the imaginary plane at the end of the base [Platte:sg]; to its right the "
            "horizontal [Erddruck:sg], characteristic, in kN/m²; lighter, the part from the "
            "variable [Auflast:sg]."),
    "{fall}: {N}, {T}, {M} – die Resultierende liegt nicht innerhalb der Sohle, keine Pressung.":
        (
            "{fall}: {N}, {T}, {M} – the resultant is not within the [Fundamentsohle:sg], no "
            "contact pressure."),
    "{fall}: {N}, {T}, {M}, {e}, {sigma}": "{fall}: {N}, {T}, {M}, {e}, {sigma}",
    "Kern|sohle": "[Querschnittskern:Sg]",
    "Gewicht ungünstig": "Weight unfavourable",
    "Gewicht günstig": "Weight favourable",
    (
        "Bewehrung: Wand hinten {wh}, vorn {wv}; Fussplatte oben {po}, unten {pu}; längs {l} auf "
        "jeder Seite."):
        (
            "[Bewehrung:Sg]: stem rear {wh}, front {wv}; base [Platte:sg] top {po}, bottom {pu}; "
            "longitudinal {l} on each face."),
    (
        "An der Rückseite der Erddruck waagrecht, charakteristisch, in kN/m²; heller der Teil aus "
        "der veränderlichen Auflast."):
        (
            "At the rear face the horizontal [Erddruck:sg], characteristic, in kN/m²; lighter, the"
            " part from the variable [Auflast:sg]."),
    "Unbewehrter Beton, die Betonierfugen: {flaeche}.":
        "Unreinforced [Beton:sg], [Betonierfuge:pl]: {flaeche}.",
    "γ {gamma:.2f} · ψ₀ {psi_0:.2f} · ψ₁ {psi_1:.2f} · ψ₂ {psi_2:.2f}":
        "γ {gamma:.2f} · ψ₀ {psi_0:.2f} · ψ₁ {psi_1:.2f} · ψ₂ {psi_2:.2f}",
    "γ {sup:.2f} oder {inf:.2f}": "γ {sup:.2f} or {inf:.2f}",
    "Eine Grösse «{groesse}» hat dieses System nicht. Möglich sind: {groessen}.":
        "This system has no quantity “{groesse}”. Possible are: {groessen}.",
    "Eine Umhüllende gibt es nur im Balkensystem und im 3D-Balkensystem.":
        "An envelope exists only in the [Balkensystem:sg] and the 3D [Balkensystem:sg].",
    "Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den Schrauben.":
        (
            "The most heavily loaded [Schraube:sg] is in “{name}”: {F}, with {M} in the "
            "[Schraube:pl]."),
    "Der Hebelarm von der Naht zu den Schrauben ist {z}.":
        "The [Hebelarm:sg] from the [Naht:sg] to the [Schraube:pl] is {z}.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben Flansch und Steg reicht sie höchstens {c}"
        " weit."):
        (
            "Highlighted is the area in compression: beside [Flansch:sg] and [Steg:sg] it extends "
            "{c} at most."),
    "In der Mitte belastet trägt sie {N}.": "Loaded at the centre, it carries {N}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube trägt das "
        "Knotenblech auf der Breite {b}."):
        (
            "The dash-dotted line is the [Systemlinie:sg]. At the rearmost [Schraube:sg] the "
            "[Knotenblech:sg] carries over the width {b}."),
    "Am meisten bekommt eine Schraube in «{name}»: {F}.":
        "[Schraube:A] receives the most in “{name}”: {F}.",
    "Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.":
        (
            "The [Stirnplatte:sg] is {b} wide and extends {a} beside the [Steg:sg] up to the "
            "[Schraube:pl]."),
    "Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in allen zusammen.":
        (
            "At the [Steg:sg] of the [Träger:sg], [Schraube:a] gets the most in “{name}”: {F}, "
            "with {M} in all together."),
    (
        "Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in den Schrauben "
        "eines Winkels."):
        (
            "At the supporting [Bauteil:sg], it gets the most in “{name}”: {F}, with {M} in the "
            "[Schraube:pl] of one [Winkelprofil:sg]."),
    "Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen zusammen.":
        "One fastener receives most in “{name}”: {F}, with {M} in all of them together.",
    "Der Hebelarm vom Gelenk zu den Stiften ist {z}.":
        "The [Hebelarm:sg] from the [Gelenk:sg] to the fasteners is {z}.",
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf einer Seite.":
        "[Schraube:A] takes the most in “{name}”: {F}, with {M} in all on one side.",
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Bolzen "
        "ist {z}."):
        (
            "The right half of the splice is shown. The [Hebelarm:sg] from its middle to the "
            "[Schraube:pl] is {z}."),
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.":
        "[Schraube:A] takes the most in “{name}”: {F}, with {M} in all together.",
    "Hervorgehoben ist die Fläche, die drückt: {b} breit und {l} lang.":
        "Highlighted is the area that presses: {b} wide and {l} long.",
    "Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.":
        "The end face that presses is highlighted. The projection fails in [Schub:sg] over {a}.",
    "Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, {F} je Anker.":
        (
            "The [Ankerschraube:pl] get the most tension in “{name}”: {T_Ed} on one side, {F} per "
            "[Ankerschraube:sg]."),
    "Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.":
        "Highlighted are the strips that press under the [Flansch:pl]: each carries {C}.",
    "Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.":
        "Through the joint go {A} in the strip, all layers together.",
    "Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt.":
        "The post base is not drawn: its shape is in the data sheet.",
    "Die Anker sind nur angedeutet: ihre Form steht im Datenblatt.":
        "The anchors are only indicated: their shape is in the data sheet.",
    "Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.":
        "Under the [Schwelle:sg], [Mörtel:sg] and [Beton:sg] carry {N} in the strip.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} weit."
        " Sie trägt {N}."):
        (
            "Highlighted is the area in compression: beside the [Stütze:sg] it extends at most "
            "{c}. It carries {N}."),
    (
        "Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
        "wirkt dann {V}."):
        (
            "[Flansch:A] of the [Träger:sg] gets the most in “{name}”: {H}. {V} then acts in the "
            "[Schubfeld:sg] of the [Stütze:sg]."),
    (
        "Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
        "bleiben {V} und {M}."):
        (
            "The [Lasche:pl] at one [Flansch:sg] get the most in “{name}”: {F}. The [Schraube:pl] "
            "at the [Steg:sg] are left with {V} and {M}."),
    (
        "In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und "
        "tragen das Moment {M}."):
        (
            "In “{name}” {N} goes through the contact faces from piece to piece. The [Lasche:pl] "
            "hold {V} crosswise and carry the [Moment:sg] {M}."),
    "Am meisten bekommen die Schrauben in «{name}»: {druck} Druck je Schraube.":
        "The screws receive the most in “{name}”: {druck} of compression per screw.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug je Schraube.":
        "The screws receive the most in “{name}”: {zug} of tension per screw.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug und {druck} Druck je Schraube.":
        (
            "The screws receive the most in “{name}”: {zug} of tension and {druck} of compression "
            "per screw."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen "
        "zusammen."):
        (
            "The two nails of one position receive most in “{name}”: {F}, with {M} in all of them "
            "together."),
    "Der Hebelarm vom Gelenk zu den Nägeln ist {z}. Ein Nagel steckt {s} tief im Holz.":
        (
            "The [Hebelarm:sg] from the [Gelenk:sg] to the nails is {z}. A nail goes {s} into the "
            "[Holz:sg]."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen auf "
        "einer Seite."):
        (
            "The two nails of one position receive most in “{name}”: {F}, with {M} in all on one "
            "side."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Nägeln "
        "ist {z}. Ein Nagel steckt {s} tief im Stab."):
        (
            "The right half of the splice is shown. The [Hebelarm:sg] from its middle to the nails"
            " is {z}. A nail goes {s} deep into the [Stab:sg]."),
    (
        "Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
        "im Datenblatt."):
        (
            "The metal part is only indicated: how thick it is and where exactly its nails sit is "
            "given in the data sheet."),
    "Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.":
        (
            "Highlighted is the area that presses: it carries {N}. The [Steg:sg] above introduces "
            "{F}."),
    (
        "In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das "
        "Zugband mit {A}. Die Bügel sind nicht gezeichnet."):
        (
            "In the elevation, the line shows how the [Last:sg] goes into the [Stütze:sg]; at the "
            "top the [Zugband:sg] with {A} holds it. The [Bügel:pl] are not drawn."),
    (
        "In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese"
        " haben zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet."):
        (
            "In the elevation, the line shows how the [Auflagerkraft:sg] goes up to the "
            "[Bügel:pl]. These have {A} in total, the [Zugband:sg] of the nib {B}. The other "
            "[Bügel:pl] are not drawn."),
    (
        "Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und "
        "der Beton bricht mit ihnen bis {c} daneben aus."):
        (
            "In the [Schnitt:sg], the line shows where the [Querkraft:sg] acts. The studs hold {h}"
            " deep, and the [Beton:sg] breaks out with them up to {c} beside them."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
        "die zwei Kräfte liegen {z} auseinander."):
        (
            "At the top, the [Stütze:sg] presses against the [Wand:sg] over a height of {h}, and "
            "likewise at the bottom on the other side: the two forces are {z} apart."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
        "Platte: die zwei liegen {z} auseinander."):
        (
            "At the top, the [Stütze:sg] presses against the [Wand:sg] over a height of {h}; at "
            "the bottom, the force goes into the [Platte:sg] at its foot: the two are {z} apart."),
    "Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.":
        "Below the joint, {N} acts in the [Stütze:sg]; between the attachments at most {V}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech"
        " auf der Breite {b}."):
        (
            "The dash-dotted line is the [Systemlinie:sg]. At the start of the [Rohr:sg] the "
            "[Knotenblech:sg] carries over the width {b}."),
    "Am meisten geht in «{name}» durch eine Fuge: {F}.":
        "In “{name}”, the most that goes through one fastening is {F}.",
}
