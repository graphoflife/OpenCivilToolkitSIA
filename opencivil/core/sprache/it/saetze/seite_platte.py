# Die Sätze aus web/js/platte*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Ausserhalb von α_min und α_max ist die Kurve blass gezeichnet.":
        "Al di fuori di α_min e α_max la curva è disegnata sbiadita.",
    "Betonstahl der Platte – aller Lagen und der Bügel":
        "[Betonstahl:Sg] [Platte:del] – di tutti gli strati e [Bügel:dei]",
    "Bügel-⌀ in mm; leer oder 0: keine Bügel": "⌀ [Bügel:dei] in mm; vuoto o 0: nessuna [Bügel:sg]",
    "Bügelteilung x in mm": "[Teilung:Sg] [Bügel:dei] x in mm",
    "Bügelteilung y in mm": "[Teilung:Sg] [Bügel:dei] y in mm",
    "Bügelzahl je b": "Numero di [Bügel:pl] per b",
    "Erfüllungsgrad α_eff = {grad} ({massstab})": "[Erfüllungsgrad:Sg] α_eff = {grad} ({massstab})",
    "Für k_g der Querkraft ohne Bügel und den lichten Abstand der Stäbe":
        "Per k_g [Querkraft:del] senza [Bügel:pl] e la distanza libera tra le barre",
    "Geometrie fehlt.": "Geometria mancante.",
    "Gilt für N_Ed = {n}, gezeigt ist {gezeigt}.": "Vale per N_Ed = {n}, mostrato: {gezeigt}.",
    "Gleiche Oberkante, der dünnere Stab rückt nach oben":
        "Allineate in alto, la barra più sottile sale",
    "Gleiche Oberkante, jeder um seinen Halbmesser eingerückt":
        "Allineate in alto, ciascuna rientrata del proprio raggio",
    "Gleiche Unterkante, der dünnere Stab rückt nach unten":
        "Allineate in basso, la barra più sottile scende",
    "Gleiche Unterkante, jeder um seinen Halbmesser eingerückt":
        "Allineate in basso, ciascuna rientrata del proprio raggio",
    "Grundbewehrung der {nummer}. Lage entfernen":
        "Rimuovere [Grundbewehrung:il] dello strato {nummer}",
    "Grösstkorn → k_g der Querkraft ohne Bügel, lichter Abstand der Stäbe":
        "[Grösstkorn:Sg] → k_g [Querkraft:del] senza [Bügel:pl], distanza libera tra le barre",
    "K: {name}": "I: {name}",
    "Kein Momentenwiderstand bei diesem N → keine Kurve.":
        "Nessuna [Biegewiderstand:sg] con questo N → nessuna curva.",
    "Kein Neigungsbereich.": "Nessun campo di inclinazione.",
    "Keine Resistenzlinie.": "Nessuna curva di interazione.",
    "Knicken – {name}": "[Knicken:Sg] – {name}",
    "Knicken: {linie}": "[Knicken:Sg]: {linie}",
    "M-N-Interaktionsdiagramm": "[Diagramm:Sg] di interazione M-N",
    (
        "N in {einheit}, Zug positiv; leer: die des ersten Falls. Nur Punkte mit genau diesem N "
        "liegen auf der Kurve."):
        (
            "N in {einheit}, trazione positiva; vuoto: quello del primo caso. Solo i punti con "
            "esattamente questo N stanno sulla curva."),
    "N_Rd = {n} bei M = {m}": "N_Rd = {n} con M = {m}",
    "Nachweise und Analysen": "[Nachweis:Pl] e analisi",
    (
        "Normalzug: α_min = {alpha} – unter Zug mindestens 40°. Ausserhalb der Grenzen ist die "
        "Kurve blass gezeichnet."):
        (
            "Trazione assiale: α_min = {alpha} – in trazione almeno 40°. Al di fuori dei limiti la"
            " curva è disegnata sbiadita."),
    "OK|kante": "Sup.",
    "Plattenquerschnitt": "[Querschnitt:Sg] della [Platte:sg]",
    "Querkraft über Moment – {name}": "[Querkraft:Sg] in funzione [Moment:del] – {name}",
    "Querkraft über Neigung – {name}": "[Querkraft:Sg] in funzione dell’inclinazione – {name}",
    "Querkraftbewehrung (Abstand wie Teilung y)":
        "[Querkraftbewehrung:Sg] (distanza pari [Teilung:al] in y)",
    "Querkraftbewehrung entfernen": "Rimuovere [Querkraftbewehrung:il]",
    "Querkraftwiderstand über dem Moment": "[Querkraftwiderstand:Sg] in funzione [Moment:del]",
    "Querkraftwiderstand über der Neigung der Druckdiagonalen":
        "[Querkraftwiderstand:Sg] in funzione dell’inclinazione [Druckdiagonale:dei]",
    "Resistenzlinie: {linie} (massgebend)": "Curva di interazione: {linie} (determinante)",
    "Stabzahl je b": "Numero di barre per b",
    "Stk": "pz",
    "Streifen in x: A_s, M und N je b. y: je 1000 mm":
        "Striscia in x: A_s, M e N per b. y: per 1000 mm",
    "Teilung in mm oder Stabzahl je b – Klicken schaltet um":
        "[Teilung:Sg] in mm o numero di barre per b – clic per cambiare",
    (
        "Tragrichtung der {nummer}. Lage – die {partner}. bekommt die Gegenrichtung. Klicken "
        "schaltet um."):
        (
            "Direzione portante dello strato {nummer} – lo strato {partner} prende la direzione "
            "opposta. Clic per cambiare."),
    "UK|kante": "Inf.",
    "V_Ed = {v} bei α = {alpha}": "V_Ed = {v} con α = {alpha}",
    "V_Rd,c (Druckdiagonale)": "V_Rd,c ([Druckdiagonale:sg])",
    "V_Rd,s (Bügel)": "V_Rd,s ([Bügel:pl])",
    "Wie Grund und Zulage dieser Lage zueinander liegen":
        "Posizione reciproca [Grundbewehrung:del] e [Zulage:del] di questo strato",
    "Zug oben": "Trazione in alto",
    "Zug unten": "Trazione in basso",
    "Zulage zur Grundbewehrung": "[Zulage:Sg] rispetto [Grundbewehrung:al]",
    "Zulagebewehrung der {nummer}. Lage entfernen": "Rimuovere [Zulage:il] dello strato {nummer}",
    "blasser = Zulage": "più chiaro = [Zulage:sg]",
    "gilt für N_Ed =": "vale per N_Ed =",
    "günstig": "favorevole",
    "ungünstig": "sfavorevole",
    "v_Rd bei {m}": "v_Rd con {m}",
    "v_Rd nach Fliessbeginn": "v_Rd dopo l’inizio dello snervamento",
    "von unten nach oben": "dal basso verso l’alto",
    "x-Richtung (angeschnitten)": "direzione x (tagliata)",
    "y-Richtung (durchgezogen, in der Schnittebene)":
        "direzione y (continua, giacente [Schnitt:nel])",
    "{lage}. Grund {menge} ({richtung})": "{lage}. [Grundbewehrung:Sg] {menge} ({richtung})",
    "{lage}. Zulage {menge} ({richtung})": "{lage}. [Zulage:Sg] {menge} ({richtung})",
    "{linie} (nur Vergleich)": "{linie} (solo confronto)",
    "{nummer}. Lage": "Strato {nummer}",
    "{zeichen} – Neigung der Druckdiagonalen [{einheit}]":
        "{zeichen} – inclinazione [Druckdiagonale:dei] [{einheit}]",
    "– – –  gemessener Weg zur Linie": "– – –  percorso misurato fino alla curva",
    "⌀ in mm; leer oder 0: keine Bewehrung": "⌀ in mm; vuoto o 0: nessuna [Bewehrung:sg]",
    "dazu ΔN = {zug} aus der Querkraft → N = {n}":
        "più ΔN = {zug} dovuta alla [Querkraft:sg] → N = {n}",
}
