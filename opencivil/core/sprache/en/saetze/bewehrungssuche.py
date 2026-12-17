# Die Sätze aus opencivil/bewehrungssuche/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Grundbew. mit Kräften": "[Grundbewehrung:Sg] with forces",
    "Grundbew. ohne Kräfte": "[Grundbewehrung:Sg] without forces",
    "Grundbew. ohne Kräfte, Zulage mit Kräften":
        "[Grundbewehrung:Sg] without forces, [Zulage:sg] with forces",
    "Teilung {ergebnis.beste.teilung:.0f} mm, {ergebnis.beste.stahlflaeche:.0f} mm² – {wahl}.":
        (
            "[Teilung:Sg] {ergebnis.beste.teilung:.0f} mm, {ergebnis.beste.stahlflaeche:.0f} mm² –"
            " {wahl}."),
    (
        "Duktilität nicht erfüllt: «{bewertung.nachweis}» bei {bewertung.grad:.2f} → dickere "
        "Platte; gesucht ohne Duktilität."):
        (
            "[Duktilität:Sg] not satisfied: “{bewertung.nachweis}” at {bewertung.grad:.2f} → "
            "thicker [Platte:sg]; searched without [Duktilität:sg]."),
    "Bis {hoechstens:.0f} mm keine Dicke, bei der alles aufgeht ({versuche}).":
        "Up to {hoechstens:.0f} mm no thickness for which everything works ({versuche}).",
    "Die Suche braucht mindestens eine Teilung.": "The search needs at least one [Teilung:sg].",
    "Duktilität erfüllt.": "[Duktilität:Sg] satisfied.",
    "Eine Teilung muss grösser als null sein, angegeben sind {teilung:g} mm.":
        "[Teilung:A] must be greater than zero, {teilung:g} mm is given.",
    "Grundbewehrung ohne Kräfte geht nicht auf: {grund}":
        "[Grundbewehrung:Sg] without forces does not work: {grund}",
    "Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis.":
        (
            "No [Bügel:sg] from the list and [Teilung:pl] satisfies the [Querkraft:sg] "
            "[Nachweis:sg]."),
    (
        "Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis. Unter ρ_w,min = "
        "{rho:.3f} % ({stelle}) und darum nicht versucht: {liste}."):
        (
            "No [Bügel:sg] from the list and [Teilung:pl] satisfies the [Querkraft:sg] "
            "[Nachweis:sg]. Below ρ_w,min = {rho:.3f} % ({stelle}) and therefore not tried: "
            "{liste}."),
    (
        "Mehr Stahl hilft nicht: «{bewertung.nachweis}» bleibt bei {bewertung.grad:.2f} → dickere "
        "Platte oder festerer Beton."):
        (
            "More steel does not help: “{bewertung.nachweis}” stays at {bewertung.grad:.2f} → "
            "thicker [Platte:sg] or stronger [Beton:sg]."),
    "Mit keiner Teilung gehen alle eingeschalteten Nachweise auf – {gruende}":
        "No [Teilung:sg] satisfies all switched-on [Nachweis:pl] – {gruende}",
    "Nach {runden} Runden keine Lösung.": "No solution after {runden} rounds.",
    "Obergrenze {grenze:.0f} mm²/m je Lage erreicht":
        "upper limit of {grenze:.0f} mm²/m per layer reached",
    "Ohne Bügel erfüllt.": "Satisfied without [Bügel:pl].",
    (
        "Schon die Grundbewehrung mit Mindestdurchmesser liegt über der Obergrenze {grenze:.0f} "
        "mm²/m je Lage."):
        (
            "Even the [Grundbewehrung:sg] with minimum diameter exceeds the upper limit of "
            "{grenze:.0f} mm²/m per layer."),
    (
        "Schon mit Mindestdurchmesser bleibt zwischen den Stäben zu wenig lichter Abstand "
        "({stelle})."):
        (
            "Even with the minimum diameter, too little clear distance remains between the bars "
            "({stelle})."),
    "alle Durchmesser ausgeschöpft": "all diameters exhausted",
    "die einzige Lösung": "the only solution",
    "h = {h:.0f} mm ({versuche}).": "h = {h:.0f} mm ({versuche}).",
    "kleinste Stahlfläche von {n} Lösungen": "smallest steel area of {n} solutions",
    "lichter Abstand bei dickeren Stäben zu klein ({stelle})":
        "clear distance too small with thicker bars ({stelle})",
    "s = {s:g} mm: {grund}": "s = {s:g} mm: {grund}",
    "{ausgeschoepft}; schlechtester Grad {bewertung.grad:.2f} ({bewertung.nachweis}).":
        "{ausgeschoepft}; worst degree {bewertung.grad:.2f} ({bewertung.nachweis}).",
    "über s_max = {s_max} mm ({stelle}).": "above s_max = {s_max} mm ({stelle}).",
}
