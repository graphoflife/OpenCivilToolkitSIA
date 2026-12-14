# Die Sätze aus web/js/mauerwerk*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anforderung": "Requirement",
    "Anforderung {anforderung}": "Requirement {anforderung}",
    "Brand": "[Brand:Sg]",
    "Die Dichte des Mauerwerks mal g = 10 m/s² mal die Dicke der Wand, je m² Ansicht":
        (
            "The density of the [Mauerwerk:sg] times g = 10 m/s² times the thickness of the "
            "[Wand:sg], per m² of [Ansicht:sg]"),
    "Gehaltene Ränder links und rechts tragen nur Querlast ab, über ein waagrechtes Gewölbe.":
        (
            "Restrained [Rand:pl] on the left and right carry only [Querlast:sg], through a "
            "horizontal [Gewölbe:sg]."),
    "Gemauert": "Laid",
    "Kopf und Fuss": "Top and base",
    "Kopf {kopf}, Fuss {fuss}; links {links}, rechts {rechts}":
        "Top {kopf}, base {fuss}; left {links}, right {rechts}",
    "Lasten im Brand": "[Last:Pl] in [Brand:sg]",
    "Links": "Left",
    "Links und rechts": "Left and right",
    "Noch keine Wand.": "No [Wand:sg] yet.",
    "Ob auch die Stossfugen ganz mit Mörtel gefüllt sind":
        "Whether the [Stossfuge:pl] too are completely filled with [Mörtel:sg]",
    "Ob die Wand auf beiden Seiten verputzt ist":
        "Whether the [Wand:sg] is plastered on both sides",
    "Ob die Wand zwei Brandabschnitte trennt":
        "Whether the [Wand:sg] separates two [Brand:sg] compartments",
    "Ob eine Querwand den linken Rand hält":
        "Whether a transverse [Wand:sg] restrains the left [Rand:sg]",
    "Ob eine Querwand den rechten Rand hält":
        "Whether a transverse [Wand:sg] restrains the right [Rand:sg]",
    "Raumabschliessend": "Separating",
    "Rechts": "Right",
    "So dick sind die Steine der Sorte {sorte} meist, in mm":
        "The usual thickness of the [Mauerstein:pl] of [Sorte:sg] {sorte}, in mm",
    (
        "Stockwerksverschiebung und Randdehnung je Pfeiler, wo eine Kombination des Gebrauchs in "
        "der Wandebene schiebt"):
        (
            "[Geschoss:Sg] drift and [Rand:sg] [Dehnung:sg] for each [Pfeiler:sg], where a "
            "[Gebrauchstauglichkeit:sg] combination shears in the plane of the [Wand:sg]"),
    "Stossfugen": "[Stossfuge:Pl]",
    "Tragend": "[Last:Sg]-carrying",
    "Verputz": "[Verputz:Sg]",
    "Wie die Wand oben gehalten ist": "How the [Wand:sg] is restrained at the top",
    "Wie die Wand unten gehalten ist": "How the [Wand:sg] is restrained at the base",
    "Wie die Wand über ihre Dicke gemauert ist": "How the [Wand:sg] is laid across its thickness",
    "Wie lange die Wand einem Brand widerstehen muss, in Minuten – SIA 266:2015, Tabelle 10":
        "How long the [Wand:sg] must withstand [Brand:a], in minutes – SIA 266:2015, Table 10",
    "Wie streng Rissbreite und Verformungen begrenzt sind, SIA 266:2015, Tabelle 8":
        "How strictly [Rissbreite:sg] and [Verformung:pl] are limited, SIA 266:2015, Table 8",
    "Wo die Wand steht und wie eine Decke auf ihr liegt, SIA 266:2015, 5.1.3.4":
        "Where the [Wand:sg] stands and how [Decke:a] rests on it, SIA 266:2015, 5.1.3.4",
    "Woraus die Wand gemauert ist": "What the [Wand:sg] is built of",
    "Zeichnen im Fenster mit «Wand».": "Draw in the window with “[Wand:Sg]”.",
    "an einem Knoten, etwa ein Träger; ebenso mit Ausmitte":
        "at [Knoten:a], e.g. [Träger:a]; likewise with [Ausmitte:sg]",
    (
        "das Mauerwerk zwischen zwei Öffnungen und zwischen einer Öffnung und dem Ende der Wand – "
        "Öffnungen übereinander bilden zusammen eine Lücke"):
        (
            "the [Mauerwerk:sg] between two [Öffnung:pl] and between [Öffnung:a] and the end of "
            "the [Wand:sg] – [Öffnung:pl] one above the other together form one gap"),
    "die Höhe einer Lage, Stein und Lagerfuge":
        "the height of one course, [Mauerstein:sg] and [Lagerfuge:sg]",
    (
        "die Lasten gehören zu dem, der in der Leiste über der Zeichnung gewählt ist – wie sie zu "
        "den Pfeilern kommen, sagt die Herleitung"):
        (
            "the [Last:pl] belong to the one selected in the bar above the [Zeichnung:sg] – how "
            "they reach the [Pfeiler:pl] is told by the [Herleitung:sg]"),
    "die Wand in der Ansicht: x nach rechts, y nach oben, in m":
        "the [Wand:sg] in [Ansicht:sg]: x to the right, y upwards, in m",
    (
        "die einer Kombination des Gebrauchs, quasi-ständig – ist eine tragende Wand stark "
        "ausgenutzt, muss sie dicker sein"):
        (
            "those of a [Gebrauchstauglichkeit:sg] combination, quasi-permanent – if a "
            "[Last:sg]-carrying [Wand:sg] is highly utilised, it must be thicker"),
    "ein Pfeiler unter 1 m Breite muss zudem breit genug sein":
        "[Pfeiler:a] less than 1 m wide must also be wide enough",
    (
        "ein Standardmauerwerk der SIA 266 oder ein eigenes, etwa ein deklariertes – angelegt "
        "unter «Materialien»"):
        (
            "[Norm:a] [Mauerwerk:sg] of SIA 266 or a custom one, e.g. a declared one – created "
            "under “[Material:Pl]”"),
    (
        "eine Türe oder ein Fenster, ebenso ein Rechteck; über jeder liegt ein Sturz, so breit wie"
        " sie und auf jeder Seite um a länger"):
        (
            "a door or a window, likewise a rectangle; above each lies [Sturz:a], as wide as it "
            "and longer by a on each side"),
    "eine Wand, die ausser ihrem Eigengewicht Lasten trägt: das sagen ihre Lasten, kein Schalter":
        (
            "[Wand:a] that carries [Last:pl] besides its [Eigengewicht:sg]: its [Last:pl] decide "
            "this, not a switch"),
    "frei oder gehalten – gehaltene Ränder tragen nur Querlast ab":
        "free or restrained – restrained [Rand:pl] carry only [Querlast:sg]",
    "gelenkig oder eingespannt": "pinned or fixed",
    (
        "geprüft für eine tragende Wand – eine, die ausser ihrem Eigengewicht Lasten trägt –, "
        "strenger, wo eine Last sie in ihrer Ebene schiebt (SIA 266:2015, 5.1.3.1)"):
        (
            "checked for a [Last:sg]-carrying [Wand:sg] – one that carries [Last:pl] besides its "
            "[Eigengewicht:sg] –, stricter where [Last:a] shears it in its plane (SIA 266:2015, "
            "5.1.3.1)"),
    (
        "gerechnet wird mit jeder Kombination der Art «Gebrauch», quasi-ständig – eine neue Wand "
        "hat «GZG quasi-ständig» mit g + 0.3 · q"):
        (
            "every combination of type “[Gebrauchstauglichkeit:Sg]” is computed, quasi-permanent –"
            " a new [Wand:sg] has “SLS quasi-permanent” with g + 0.3 · q"),
    (
        "ihr Umriss, ein Rechteck aus zwei Ecken – eine schräge Krone, etwa die eines Giebels, "
        "rechnet das Werkzeug noch nicht"):
        (
            "its outline, a rectangle from two [Ecke:pl] – a sloping top, such as that of a gable,"
            " is not yet computed by the tool"),
    "in der Ansicht, x nach rechts, y nach oben, m":
        "in [Ansicht:sg], x to the right, y upwards, m",
    "je Pfeiler, wo die Lagerfuge unter der Last aufgeht":
        "for each [Pfeiler:sg], where the [Lagerfuge:sg] opens under the [Last:sg]",
    (
        "jeder Pfeiler und jedes Sturzauflager in der Farbe seines Urteils, mit dem Erfüllungsgrad"
        " der ungünstigsten Kombination"):
        (
            "each [Pfeiler:sg] and each [Sturz:sg] [Auflager:sg] in the colour of its verdict, "
            "with the [Erfüllungsgrad:sg] of the most unfavourable combination"),
    "keine Anforderung": "no requirement",
    "keine Kombination des Gebrauchs": "no [Gebrauchstauglichkeit:sg] combination",
    (
        "meist so dick, wie die Steine der Sorte sind; eine andere Dicke geht auch, ein grauer "
        "Hinweis sagt es"):
        (
            "usually as thick as the [Mauerstein:pl] of the [Sorte:sg]; another thickness also "
            "works, a grey [Hinweis:sg] says so"),
    (
        "nur bei einer Aussenwand, auf der eine Decke teilweise liegt: wie tief diese einbindet "
        "(5.1.3.4)"):
        (
            "only for an exterior [Wand:sg] on which [Decke:a] partly rests: how deep it is "
            "embedded (5.1.3.4)"),
    "nur bei gelenkigem Fuss: so weit neben der Mitte der Wand steht die Normalkraft an ihm":
        (
            "only with a pinned base: the distance of the [Normalkraft:sg] from the centre of the "
            "[Wand:sg] there"),
    (
        "quer zur Wand über ihre ganze Ansicht, angelegt unter «Querlasten» – im Bild Kreise auf "
        "der Wand: mit Punkt, wo sie zum Betrachter drückt, mit Kreuz, wo von ihm weg, beides im "
        "Wechsel beim Erdbeben; ihre Werte stehen unter der Wand"):
        (
            "transverse to the [Wand:sg] over its whole [Ansicht:sg], created under "
            "“[Querlast:Pl]” – shown as circles on the [Wand:sg]: with a dot where it pushes "
            "towards the viewer, with a cross where away from them, alternating for [Erdbeben:sg];"
            " its values are below the [Wand:sg]"),
    (
        "um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind, gemessen an der "
        "Länge der Steine (5.1.1.2); im Verband auch quer zur Wand (5.1.1.3)"):
        (
            "how far the [Stossfuge:pl] of two courses are offset along the [Wand:sg], relative to"
            " the length of the [Mauerstein:pl] (5.1.1.2); in bonded [Mauerwerk:sg] also across "
            "the [Wand:sg] (5.1.1.3)"),
    "waagrecht von Punkt zu Punkt, etwa eine Decke; mit ihrer Ausmitte e quer zur Wand":
        (
            "horizontal from point to point, e.g. [Decke:a]; with its [Ausmitte:sg] e transverse "
            "to the [Wand:sg]"),
    (
        "wie lange die Wand einem Brand widerstehen muss, in Minuten – geprüft wird ihre Dicke "
        "nach SIA 266:2015, Tabelle 10"):
        (
            "how long the [Wand:sg] must withstand [Brand:a], in minutes – its thickness is "
            "checked according to SIA 266:2015, Table 10"),
    "Übliche Dicken, {sorte}": "Usual thicknesses, {sorte}",
}
