# Die Sätze aus opencivil/web/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " – {urteil}, ": " – {urteil}, ",
    "'{kennung}' ist kein Balkensystem.": "«{kennung}» non è [Balkensystem:un].",
    "'{kennung}' ist kein Fachwerkmodell.": "«{kennung}» non è [Fachwerkmodell:un].",
    "Baustahl – elastisch-plastisch": "[Baustahl:Sg] – elastico-plastico",
    "Bemessungswert {d} oder charakteristischer {k}":
        "[Bemessungswert:Sg] {d} o [charakteristischer Wert:sg] {k}",
    "Beton – Parabel-Rechteck-Beziehung": "[Beton:Sg] – legame parabola-rettangolo",
    "Betonstahl – bilineare Beziehung": "[Betonstahl:Sg] – legame bilineare",
    "Der Anfrage «{name}» {n:fehlt|fehlen} {fehlt}.":
        "Alla richiesta «{name}» {n:manca il campo|mancano i campi} {fehlt}.",
    "Der Einsetzpunkt muss zwei Zahlen haben.": "Il punto di inserimento deve avere due numeri.",
    "Der Wert des Schnitts ist keine Zahl: {wert!r}.":
        "Il valore del sezionamento non è un numero: {wert!r}.",
    "Der äquivalente E-Modul der Platte oder Querschnittsanalyse bei N und M":
        "Il modulo E equivalente [Platte:del] o [Querschnittsanalyse:del] con N e M",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt keine.":
        "La richiesta «{name}» non conosce {fremd} – non ne accetta nessuno.",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt {namen}.":
        "La richiesta «{name}» non conosce {fremd} – accetta {namen}.",
    "Die Masse einer Vorlage müssen Zahlen sein.":
        "Le dimensioni di [Vorlage:un] devono essere numeri.",
    "Die Stahlfläche der ganzen Linie, von Hand":
        "L’area d’acciaio dell’intera linea, inserita a mano",
    "Drillmoment m_xy": "[Torsionsmoment:Sg] m_xy",
    "E_cm des Betons, den der Querschnitt mitbringt": "E_cm [Beton:del] fornito [Querschnitt:dal]",
    "Ein Balkensystem lässt sich «teilen» oder «umkehren», nicht «{aktion}».":
        (
            "[Balkensystem:Un] può essere «teilen» (diviso) o «umkehren» (invertito), non "
            "«{aktion}»."),
    "Ein Profil dreht sich um {drehungen} Grad.": "[Profil:Un] ruota di {drehungen} gradi.",
    "Ein Punkt zum Teilen hat hier {soll} Zahlen, nicht {ist}.":
        "Qui un punto di suddivisione ha {soll} numeri, non {ist}.",
    "Eine Liste von Einträgen «{liste}» hat ein Projekt nicht.":
        "[Projekt:Un] non ha una lista di [Eintrag:pl] «{liste}».",
    "Einen Fall «{fall}» gibt es in «{teil.eintrag.name}» nicht. Gerechnet sind: {gerechnet}.":
        "In «{teil.eintrag.name}» non c’è nessun caso «{fall}». Casi calcolati: {gerechnet}.",
    "Erforderlicher Biegewiderstand m_xu, unten: m_x + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m_xu, lato inferiore: m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m_yu, unten: m_y + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m_yu, lato inferiore: m_y + |m_xy|",
    "Erforderlicher Biegewiderstand m′_xu, oben: −m_x + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m′_xu, lato superiore: −m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m′_yu, oben: −m_y + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m′_yu, lato superiore: −m_y + |m_xy|",
    "Es halten {wer}.": "Trattengono: {wer}.",
    "Es zählt der Lastfall {lastfall}.": "È determinante [Lastfall:il] {lastfall}.",
    (
        "F = {F} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad F / γ_R = {grad} – "
        "{urteil}."):
        (
            "F = {F} con [Bemessungswert:i] [Widerstand:del], [Erfüllungsgrad:sg] F / γ_R = {grad}"
            " – {urteil}."),
    "Geschnitten wird bei {groessen}, nicht bei '{fest}'.":
        "Il sezionamento si fa a {groessen}, non a «{fest}».",
    (
        "Gezeichnet für Drähte und Stäbe, E_p = {E_p:.0f} N/mm². Litzen steigen mit E_p = "
        "{E_litze:.0f} N/mm² flacher an und fliessen ab ε_pd = {eps_litze:.2f} ‰ statt "
        "{eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."):
        (
            "Tracciato per fili e barre, E_p = {E_p:.0f} N/mm². [Litze:I] hanno una pendenza "
            "minore con E_p = {E_litze:.0f} N/mm² e snervano a partire da ε_pd = {eps_litze:.2f} ‰"
            " invece di {eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."),
    "Hauptquerkraft v_0": "[Querkraft:Sg] principale v_0",
    "Holz – linear bis zum Bruch": "[Holz:Sg] – lineare fino [Bruch:al]",
    "In der Anfrage «{name}» muss «{feld.name}» {feld.art.wort} sein, nicht {wert}.":
        "Nella richiesta «{name}», «{feld.name}» deve essere {feld.art.wort}, non {wert}.",
    "Lager längs": "[Auflager:Sg] longitudinale",
    "Lager quer": "[Auflager:Sg] trasversale",
    "Lager quer y": "[Auflager:Sg] trasversale y",
    "Lager quer z": "[Auflager:Sg] trasversale z",
    "Lagerkräfte": "[Auflagerkraft:Pl]",
    "Längs der Linie: fest oder gebettet": "Lungo la linea: fisso o su [Bettung:sg]",
    "Massgebend: {nachweis}, {fall} – {urteil}, ": "Determinante: {nachweis}, {fall} – {urteil}, ",
    "Moment M": "[Moment:Sg] M",
    "Moment M_y": "[Moment:Sg] M_y",
    "Moment M_z": "[Moment:Sg] M_z",
    "Moment m_x": "[Moment:Sg] m_x",
    "Moment m_y": "[Moment:Sg] m_y",
    "Normalkraft N": "[Normalkraft:Sg] N",
    "Ohne Kombination kein Nachweis.": "Senza combinazione, [Nachweis:nessun].",
    "OpenCivilToolkitSIA – Berechnung nach den Normen des SIA":
        "OpenCivilToolkitSIA – [Berechnung:sg] secondo [Norm:i] SIA",
    "Profilblechstahl – elastisch-plastisch": "[Profilblechstahl:Sg] – elastico-plastico",
    (
        "Quer zur Linie, auf der Seite der gestrichelten Faser: fest – der Stab biegt sich nicht "
        "–, oder gebettet"):
        (
            "Trasversalmente alla linea, dal lato della fibra tratteggiata: fisso – [Stab:il] non "
            "si inflette –, o su [Bettung:sg]"),
    "Quer zur Linie, in y des Stabs: fest oder gebettet":
        "Trasversalmente alla linea, in y [Stab:del]: fisso o su [Bettung:sg]",
    "Quer zur Linie, in z des Stabs – zur gestrichelten Faser: fest oder gebettet":
        (
            "Trasversalmente alla linea, in z [Stab:del] – verso la fibra tratteggiata: fisso o su"
            " [Bettung:sg]"),
    "Querkraft V": "[Querkraft:Sg] V",
    "Querkraft V_y": "[Querkraft:Sg] V_y",
    "Querkraft V_z": "[Querkraft:Sg] V_z",
    "Querkraft v_x": "[Querkraft:Sg] v_x",
    "Querkraft v_y": "[Querkraft:Sg] v_y",
    "Spannstahl – bilineare Beziehung": "[Spannstahl:Sg] – legame bilineare",
    "Stäbe ⌀ im Abstand s über die Länge L, verschmiert: L/s · π⌀²/4":
        "Barre ⌀ a distanza s lungo la lunghezza L, distribuite: L/s · π⌀²/4",
    "Torsionsmoment T": "[Torsionsmoment:Sg] T",
    "Um {d}° gegen den Uhrzeigersinn gedreht": "Ruotato di {d}° in senso antiorario",
    "Unbekannte Ziele: {ziele}": "Obiettivi sconosciuti: {ziele}",
    "Verdrehung": "[Verdrehung:Sg]",
    "Verdrehung φ": "[Verdrehung:Sg] φ",
    "Verschiebung": "[Verschiebung:Sg]",
    (
        "Wo das Bauteil plastisch stauchen kann ({referenz}): bei f_c,0,d waagrecht bis ε_cu = "
        "{eps_cu:.2f} ‰."):
        (
            "Dove [Bauteil:il] può accorciarsi plasticamente ({referenz}): orizzontale a f_c,0,d "
            "fino a ε_cu = {eps_cu:.2f} ‰."),
    "Zum Teilen fehlt die Stelle: «stelle», «anteil» oder «punkt».":
        "Per la suddivisione manca la posizione: «stelle», «anteil» o «punkt».",
    "auf Druck elastisch-plastisch": "elastico-plastico a compressione",
    "ein Objekt": "un oggetto",
    "ein Projekt (ein Objekt)": "[Projekt:un] (un oggetto)",
    "ein Text": "un testo",
    "eine Liste, je Eintrag {wort}": "una lista, ogni [Eintrag:sg] {wort}",
    "eine Zahl": "un numero",
    "eine ganze Zahl": "un numero intero",
    "längs": "longitudinale",
    "true oder false": "true o false",
    "vereinfacht (Spannungsblock)": "semplificato ([Spannungsblock:sg])",
    "{grund} → kein Nachweis.": "{grund} → [Nachweis:nessun].",
    "{name} mit ΔR_d = {delta} kN/m": "{name} con ΔR_d = {delta} kN/m",
    "{wer}: {urteil}, {grad}": "{wer}: {urteil}, {grad}",
    "{wo} hat keine Lastfälle.": "{wo} non ha [Lastfall:pl].",
    "«{teil.eintrag.name}» hat keine Bilder je Fall.":
        "«{teil.eintrag.name}» non ha immagini per caso.",
    "η_t = {eta:g}: eine Einwirkung, die nicht stossartig ist":
        "η_t = {eta:g}: [Einwirkung:un] che non è di tipo impulsivo",
    (
        "σ = 0 bis {blockanteil:.2f}·ε_c2d, darüber f_cd. Entspricht der Druckzone {BLOCKANTEIL}·x"
        " der Handrechnung."):
        (
            "σ = 0 fino a {blockanteil:.2f}·ε_c2d, oltre f_cd. Corrisponde [Druckzone:al] "
            "{BLOCKANTEIL}·x [Handrechnung:del]."),
    "⌀ und Teilung": "⌀ e [Teilung:sg]",
}
