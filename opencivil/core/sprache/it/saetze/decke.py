# Die Sätze aus opencivil/decke/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "am Rand": "[Rand:al]",
    "Das Linienlager «{l.name}» liegt neben den Platten – es trägt nichts.":
        "[Auflager:Il] lineare «{l.name}» si trova fuori [Platte:dai] – non porta nulla.",
    "Das Linienlager «{w.name}» hat keine Länge.":
        "[Auflager:Il] lineare «{w.name}» non ha lunghezza.",
    "Das Linienlager «{w.name}» hält weder Höhe noch Drehung – es trägt nichts.":
        (
            "[Auflager:Il] lineare «{w.name}» non trattiene né [Verschiebung:il] verticale né "
            "[Verdrehung:il] – non porta nulla."),
    "Das Netz folgt {fehlend} Stücken einer Linie nicht genau – eine Ecke ist zu spitz.":
        (
            "La maglia non segue esattamente {fehlend} tratti di una linea – [Ecke:un] è troppo "
            "acuto."),
    (
        "Das gäbe {len_feld} Streifen – mehr als {STREIFEN_HOECHSTENS}. Bitte die Streifenbreite "
        "grösser wählen."):
        (
            "Ne risulterebbero {len_feld} strisce – più di {STREIFEN_HOECHSTENS}. Scegliere una "
            "larghezza della striscia maggiore."),
    "Der Beton der Platte «{p.name}» braucht einen Elastizitätsmodul.":
        "[Beton:Il] [Platte:del] «{p.name}» richiede [Elastizitätsmodul:un].",
    "Der Durchlaufträger steht nicht im Gleichgewicht: am Ende V = {V:.6g} N, M = {M:.6g} Nm.":
        (
            "[Durchlaufträger:Il] non è in [Gleichgewicht:sg]: all’estremità V = {V:.6g} N, M = "
            "{M:.6g} Nm."),
    "Der Rand der Platte «{p.name}» schneidet sich selbst.":
        "[Rand:Il] [Platte:del] «{p.name}» si interseca.",
    "Der Rand der Zone «{z.name}» schneidet sich selbst.":
        "[Rand:Il] della zona «{z.name}» si interseca.",
    "Der Träger «{u.name}» hat keine Länge.": "[Träger:Il] «{u.name}» non ha lunghezza.",
    "Der Träger «{u.name}» heisst wie ein Feldstreifen – bitte umbenennen.":
        "[Träger:Il] «{u.name}» ha lo stesso nome di una striscia di [Feld:sg] – rinominarla.",
    "Der Träger «{u.name}» liegt auf keiner Platte.":
        "[Träger:Il] «{u.name}» non poggia su [Platte:nessun].",
    "Die Einzellast «{last.name}» braucht eine Verteilfläche.":
        "[Einzellast:Il] «{last.name}» richiede una superficie di ripartizione.",
    "Die Flächenlast «{last.name}» hat keine Fläche.":
        "[Flächenlast:Il] «{last.name}» non ha superficie.",
    "Die Last «{last.name}» liegt auf der Platte «{last.platte}», die es nicht gibt.":
        "[Last:Il] «{last.name}» poggia [Platte:sul] «{last.platte}», che non esiste.",
    (
        "Die Last «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt "
        "niemand."):
        (
            "[Last:Il] «{name}» si trova in parte fuori [Platte:dai]: {kn_abs_gesamt_getragen} kN "
            "non sono portati da nulla."),
    (
        "Die Linienlast «{last.name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} "
        "kN trägt niemand."):
        (
            "[Linienlast:Il] «{last.name}» si trova in parte fuori [Platte:dai]: "
            "{kn_abs_gesamt_getragen} kN non sono portati da nulla."),
    "Die Platte linear elastisch und ungerissen, mit finiten Elementen – auch die Durchbiegung":
        (
            "[Platte:Il] elastica lineare e non fessurata, agli elementi finiti – anche "
            "[Durchbiegung:il]"),
    "Die Platte «{p.name}» hat keine Fläche.": "[Platte:Il] «{p.name}» non ha superficie.",
    "Die Platten «{a}» und «{b}» überlappen sich.": "[Platte:I] «{a}» e «{b}» si sovrappongono.",
    (
        "Die Probe geht nicht auf: die Lager tragen {self_lagerkraft:.6g} kN, {worauf} liegen "
        "{self_summe_self_daneben:.6g} kN."):
        (
            "Il controllo non torna: [Auflager:i] portano {self_lagerkraft:.6g} kN, mentre "
            "{worauf} gravano {self_summe_self_daneben:.6g} kN."),
    "Die Stütze «{s.name}» steht neben den Platten – sie trägt nichts.":
        "[Stütze:Il] «{s.name}» si trova fuori [Platte:dai] – non porta nulla.",
    "Die Träger «{a.name}» und «{b.name}» liegen parallel übereinander.":
        "[Träger:I] «{a.name}» e «{b.name}» sono sovrapposte in parallelo.",
    "Die Zone «{namen[0]}» zählt": "La zona «{namen[0]}» conta",
    "Die Zonen {namen} zählen": "Le zone {namen} contano",
    "Die Zonen «{a}» und «{b}» überlappen sich.": "Le zone «{a}» e «{b}» si sovrappongono.",
    "Eigengewicht {p.name}": "[Eigengewicht:Sg] {p.name}",
    "Eigengewicht {u.name}": "[Eigengewicht:Sg] {u.name}",
    (
        "Eine Stütze hält als Punkt: über ihr wachsen die Momente mit feinerem Netz ohne Grenze, "
        "und ihre Werte dort hängen von der Netzweite ab."):
        (
            "[Stütze:Un] trattiene [Platte:il] in un solo punto: sopra di esso [Moment:i] crescono"
            " senza limite con una maglia più fine, e i loro valori lì dipendono dalla dimensione "
            "della maglia."),
    "Jede Last in Streifen zweier Richtungen, für die Tragsicherheit":
        "Ogni [Last:sg] in strisce in due direzioni, per [Tragsicherheit:il]",
    (
        "Mit der Netzweite {decke.netzweite:g} m hätte das Netz etwa {zahl} Knoten – mehr als "
        "{KNOTEN_HOECHSTENS}. Bitte die Netzweite mindestens {_weite_fuer_decke:g} m wählen."):
        (
            "Con una dimensione della maglia di {decke.netzweite:g} m la maglia avrebbe circa "
            "{zahl} [Knoten:pl] – più di {KNOTEN_HOECHSTENS}. Scegliere una dimensione della "
            "maglia di almeno {_weite_fuer_decke:g} m."),
    "Noch keine Platte – mit «Platte» zeichnen.":
        "Ancora [Platte:nessun] – disegnare con «[Platte:Sg]».",
    (
        "Platte {platte}: auf {fest_a} m² gibt {wer} {fest_anteil} % der Last in {r}, aber {wo} – "
        "dieser Teil fällt aus."):
        (
            "[Platte:Sg] {platte}: su {fest_a} m², {wer} assegna il {fest_anteil} % [Last:del] a "
            "{r}, ma {wo} – questa parte va persa."),
    (
        "Platte {platte}: auf {fest_a} m² trägt keine Richtung – {wo}. Dort fällt die Last aus; es"
        " fehlt ein Lager oder ein Träger."):
        (
            "[Platte:Sg] {platte}: su {fest_a} m² nessuna direzione porta – {wo}. Lì [Last:il] va "
            "perso; manca [Auflager:un] o [Träger:un]."),
    "Streifenmethode": "[Verfahren:Sg] delle strisce",
    "{was} «{name}» liegt zum Teil neben den Platten: {kn_abs_gesamt_getragen} kN trägt niemand.":
        (
            "{was} «{name}» si trova in parte fuori [Platte:dai]: {kn_abs_gesamt_getragen} kN non "
            "sono portati da nulla."),
    "{wer} auf keiner Platte.": "{wer} su [Platte:nessun].",
    "{wer} nur in der Streifenmethode: die FEM teilt die Last nicht auf.":
        "{wer} solo [Verfahren:nel] delle strisce: la FEM non ripartisce [Last:il].",
    "Überall derselbe Anteil in Richtung 1 – ausser in den Zonen":
        "Ovunque la stessa quota in direzione 1 – tranne nelle zone",
    "über Stützen": "[Stütze:sui]",
    (
        "Je Stelle nach ihren Lagern: zum nahen Rand, sonst mehr in die kürzere Spannweite (Folie "
        "31) – mit Bändern durch die Stützen und an offenen Rändern"):
        (
            "In ogni punto secondo i suoi [Auflager:pl]: verso [Rand:il] vicino, altrimenti di più"
            " [Spannweite:nel] più corta (lucido 31) – con fasce attraverso [Stütze:i] e [Rand:ai]"
            " aperti"),
    "Decke: {name}": "[Decke:Sg]: {name}",
}
