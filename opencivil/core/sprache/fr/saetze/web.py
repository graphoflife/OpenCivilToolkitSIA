# Die Sätze aus opencivil/web/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " – {urteil}, ": " – {urteil}, ",
    "'{kennung}' ist kein Balkensystem.": "« {kennung} » n’est pas [Balkensystem:un].",
    "'{kennung}' ist kein Fachwerkmodell.": "« {kennung} » n’est pas [Fachwerkmodell:un].",
    "Baustahl – elastisch-plastisch": "[Baustahl:Sg] – élastique-plastique",
    "Bemessungswert {d} oder charakteristischer {k}":
        "[Bemessungswert:Sg] {d} ou [charakteristischer Wert:sg] {k}",
    "Beton – Parabel-Rechteck-Beziehung": "[Beton:Sg] – loi parabole-rectangle",
    "Betonstahl – bilineare Beziehung": "[Betonstahl:Sg] – loi bilinéaire",
    "Der Anfrage «{name}» {n:fehlt|fehlen} {fehlt}.":
        "{n:Il manque le champ|Il manque les champs} {fehlt} à la requête « {name} ».",
    "Der Einsetzpunkt muss zwei Zahlen haben.": "Le point d’insertion doit avoir deux nombres.",
    "Der Wert des Schnitts ist keine Zahl: {wert!r}.":
        "La valeur du découpage n’est pas un nombre : {wert!r}.",
    "Der äquivalente E-Modul der Platte oder Querschnittsanalyse bei N und M":
        "Le module E équivalent [Platte:du] ou [Querschnittsanalyse:du] sous N et M",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt keine.":
        "La requête « {name} » ne connaît pas {fremd} – elle n’en prend aucun.",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt {namen}.":
        "La requête « {name} » ne connaît pas {fremd} – elle prend {namen}.",
    "Die Masse einer Vorlage müssen Zahlen sein.":
        "Les dimensions d’[Vorlage:un] doivent être des nombres.",
    "Die Stahlfläche der ganzen Linie, von Hand":
        "L’aire d’acier de toute la ligne, saisie à la main",
    "Drillmoment m_xy": "[Torsionsmoment:Sg] m_xy",
    "E_cm des Betons, den der Querschnitt mitbringt": "E_cm [Beton:du] fourni par [Querschnitt:le]",
    "Ein Balkensystem lässt sich «teilen» oder «umkehren», nicht «{aktion}».":
        (
            "[Balkensystem:Un] peut être « teilen » (divisé) ou « umkehren » (inversé), pas "
            "« {aktion} »."),
    "Ein Profil dreht sich um {drehungen} Grad.": "[Profil:Un] tourne de {drehungen} degrés.",
    "Ein Punkt zum Teilen hat hier {soll} Zahlen, nicht {ist}.":
        "Ici, un point de division a {soll} nombres, pas {ist}.",
    "Eine Liste von Einträgen «{liste}» hat ein Projekt nicht.":
        "[Projekt:Un] ne contient pas de liste « {liste} » avec [Eintrag:des].",
    "Einen Fall «{fall}» gibt es in «{teil.eintrag.name}» nicht. Gerechnet sind: {gerechnet}.":
        (
            "Il n’y a pas de cas « {fall} » dans « {teil.eintrag.name} ». Cas calculés : "
            "{gerechnet}."),
    "Erforderlicher Biegewiderstand m_xu, unten: m_x + |m_xy|":
        "[Biegewiderstand:Sg] requise m_xu, face inférieure : m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m_yu, unten: m_y + |m_xy|":
        "[Biegewiderstand:Sg] requise m_yu, face inférieure : m_y + |m_xy|",
    "Erforderlicher Biegewiderstand m′_xu, oben: −m_x + |m_xy|":
        "[Biegewiderstand:Sg] requise m′_xu, face supérieure : −m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m′_yu, oben: −m_y + |m_xy|":
        "[Biegewiderstand:Sg] requise m′_yu, face supérieure : −m_y + |m_xy|",
    "Es halten {wer}.": "Retiennent : {wer}.",
    "Es zählt der Lastfall {lastfall}.": "[Lastfall:Le] {lastfall} est déterminant.",
    (
        "F = {F} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad F / γ_R = {grad} – "
        "{urteil}."):
        (
            "F = {F} avec [Bemessungswert:les] [Widerstand:du], [Erfüllungsgrad:sg] F / γ_R = "
            "{grad} – {urteil}."),
    "Geschnitten wird bei {groessen}, nicht bei '{fest}'.":
        "Le découpage se fait selon {groessen}, pas selon « {fest} ».",
    (
        "Gezeichnet für Drähte und Stäbe, E_p = {E_p:.0f} N/mm². Litzen steigen mit E_p = "
        "{E_litze:.0f} N/mm² flacher an und fliessen ab ε_pd = {eps_litze:.2f} ‰ statt "
        "{eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."):
        (
            "Tracé pour les fils et [Stab:les], E_p = {E_p:.0f} N/mm². [Litze:Les] présentent une "
            "pente plus faible avec E_p = {E_litze:.0f} N/mm² et s’écoulent dès ε_pd = "
            "{eps_litze:.2f} ‰ au lieu de {eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."),
    "Hauptquerkraft v_0": "[Querkraft:Sg] principal v_0",
    "Holz – linear bis zum Bruch": "[Holz:Sg] – linéaire jusqu’[Bruch:au]",
    "In der Anfrage «{name}» muss «{feld.name}» {feld.art.wort} sein, nicht {wert}.":
        "Dans la requête « {name} », « {feld.name} » doit être {feld.art.wort}, pas {wert}.",
    "Lager längs": "[Auflager:Sg] longitudinal",
    "Lager quer": "[Auflager:Sg] transversal",
    "Lager quer y": "[Auflager:Sg] transversal y",
    "Lager quer z": "[Auflager:Sg] transversal z",
    "Lagerkräfte": "[Auflagerkraft:Pl]",
    "Längs der Linie: fest oder gebettet": "Le long de la ligne : fixe ou sur [Bettung:sg]",
    "Massgebend: {nachweis}, {fall} – {urteil}, ": "Déterminant : {nachweis}, {fall} – {urteil}, ",
    "Moment M": "[Moment:Sg] M",
    "Moment M_y": "[Moment:Sg] M_y",
    "Moment M_z": "[Moment:Sg] M_z",
    "Moment m_x": "[Moment:Sg] m_x",
    "Moment m_y": "[Moment:Sg] m_y",
    "Normalkraft N": "[Normalkraft:Sg] N",
    "Ohne Kombination kein Nachweis.": "Sans combinaison, pas [Nachweis:de].",
    "OpenCivilToolkitSIA – Berechnung nach den Normen des SIA":
        "OpenCivilToolkitSIA – [Berechnung:sg] selon [Norm:les] SIA",
    "Profilblechstahl – elastisch-plastisch": "[Profilblechstahl:Sg] – élastique-plastique",
    (
        "Quer zur Linie, auf der Seite der gestrichelten Faser: fest – der Stab biegt sich nicht "
        "–, oder gebettet"):
        (
            "Transversalement à la ligne, du côté de la fibre en traitillé : fixe – [Stab:le] ne "
            "fléchit pas –, ou sur [Bettung:sg]"),
    "Quer zur Linie, in y des Stabs: fest oder gebettet":
        "Transversalement à la ligne, en y [Stab:du] : fixe ou sur [Bettung:sg]",
    "Quer zur Linie, in z des Stabs – zur gestrichelten Faser: fest oder gebettet":
        (
            "Transversalement à la ligne, en z [Stab:du] – vers la fibre en traitillé : fixe ou "
            "sur [Bettung:sg]"),
    "Querkraft V": "[Querkraft:Sg] V",
    "Querkraft V_y": "[Querkraft:Sg] V_y",
    "Querkraft V_z": "[Querkraft:Sg] V_z",
    "Querkraft v_x": "[Querkraft:Sg] v_x",
    "Querkraft v_y": "[Querkraft:Sg] v_y",
    "Spannstahl – bilineare Beziehung": "[Spannstahl:Sg] – loi bilinéaire",
    "Stäbe ⌀ im Abstand s über die Länge L, verschmiert: L/s · π⌀²/4":
        "[Stab:Pl] ⌀ espacées de s sur la longueur L, réparties : L/s · π⌀²/4",
    "Torsionsmoment T": "[Torsionsmoment:Sg] T",
    "Um {d}° gegen den Uhrzeigersinn gedreht": "Tourné de {d}° dans le sens antihoraire",
    "Unbekannte Ziele: {ziele}": "Cibles inconnues : {ziele}",
    "Verdrehung": "[Verdrehung:Sg]",
    "Verdrehung φ": "[Verdrehung:Sg] φ",
    "Verschiebung": "[Verschiebung:Sg]",
    (
        "Wo das Bauteil plastisch stauchen kann ({referenz}): bei f_c,0,d waagrecht bis ε_cu = "
        "{eps_cu:.2f} ‰."):
        (
            "Là où [Bauteil:le] peut se raccourcir plastiquement ({referenz}) : horizontale à "
            "f_c,0,d jusqu’à ε_cu = {eps_cu:.2f} ‰."),
    "Zum Teilen fehlt die Stelle: «stelle», «anteil» oder «punkt».":
        "Il manque la position de division : « stelle », « anteil » ou « punkt ».",
    "auf Druck elastisch-plastisch": "élastique-plastique en compression",
    "ein Objekt": "un objet",
    "ein Projekt (ein Objekt)": "[Projekt:un] (un objet)",
    "ein Text": "un texte",
    "eine Liste, je Eintrag {wort}": "une liste, chaque [Eintrag:sg] étant {wort}",
    "eine Zahl": "un nombre",
    "eine ganze Zahl": "un nombre entier",
    "längs": "longitudinal",
    "true oder false": "true ou false",
    "vereinfacht (Spannungsblock)": "simplifié ([Spannungsblock:sg])",
    "{grund} → kein Nachweis.": "{grund} → pas [Nachweis:de].",
    "{name} mit ΔR_d = {delta} kN/m": "{name} avec ΔR_d = {delta} kN/m",
    "{wer}: {urteil}, {grad}": "{wer} : {urteil}, {grad}",
    "{wo} hat keine Lastfälle.": "{wo} n’a [Lastfall:aucun].",
    "«{teil.eintrag.name}» hat keine Bilder je Fall.":
        "« {teil.eintrag.name} » n’a pas d’images par cas.",
    "η_t = {eta:g}: eine Einwirkung, die nicht stossartig ist":
        "η_t = {eta:g} : [Einwirkung:un] qui n’est pas de type choc",
    (
        "σ = 0 bis {blockanteil:.2f}·ε_c2d, darüber f_cd. Entspricht der Druckzone {BLOCKANTEIL}·x"
        " der Handrechnung."):
        (
            "σ = 0 jusqu’à {blockanteil:.2f}·ε_c2d, f_cd au-delà. Correspond [Druckzone:au] "
            "{BLOCKANTEIL}·x [Handrechnung:du]."),
    "⌀ und Teilung": "⌀ et [Teilung:sg]",
}
