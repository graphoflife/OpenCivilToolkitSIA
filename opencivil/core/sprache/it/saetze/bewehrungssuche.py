# Die Sätze aus opencivil/bewehrungssuche/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Grundbew. mit Kräften": "[Grundbewehrung:Sg] con forze",
    "Grundbew. ohne Kräfte": "[Grundbewehrung:Sg] senza forze",
    "Grundbew. ohne Kräfte, Zulage mit Kräften":
        "[Grundbewehrung:Sg] senza forze, [Zulage:sg] con forze",
    "Teilung {ergebnis.beste.teilung:.0f} mm, {ergebnis.beste.stahlflaeche:.0f} mm² – {wahl}.":
        (
            "[Teilung:Sg] {ergebnis.beste.teilung:.0f} mm, {ergebnis.beste.stahlflaeche:.0f} mm² –"
            " {wahl}."),
    (
        "Duktilität nicht erfüllt: «{bewertung.nachweis}» bei {bewertung.grad:.2f} → dickere "
        "Platte; gesucht ohne Duktilität."):
        (
            "[Duktilität:Sg] non soddisfatta: «{bewertung.nachweis}» a {bewertung.grad:.2f} → "
            "[Platte:sg] più spessa; ricerca senza [Duktilität:sg]."),
    "Bis {hoechstens:.0f} mm keine Dicke, bei der alles aufgeht ({versuche}).":
        "Fino a {hoechstens:.0f} mm nessuno spessore per cui tutto è soddisfatto ({versuche}).",
    "Die Suche braucht mindestens eine Teilung.": "La ricerca richiede almeno [Teilung:un].",
    "Duktilität erfüllt.": "[Duktilität:Sg] soddisfatta.",
    "Eine Teilung muss grösser als null sein, angegeben sind {teilung:g} mm.":
        "[Teilung:Un] deve essere maggiore di zero, sono indicati {teilung:g} mm.",
    "Grundbewehrung ohne Kräfte geht nicht auf: {grund}":
        "[Grundbewehrung:Il] senza forze non è soddisfatta: {grund}",
    "Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis.":
        "[Bügel:Nessun] della lista e degli [Teilung:pl] soddisfa [Nachweis:il] [Querkraft:al].",
    (
        "Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis. Unter ρ_w,min = "
        "{rho:.3f} % ({stelle}) und darum nicht versucht: {liste}."):
        (
            "[Bügel:Nessun] della lista e degli [Teilung:pl] soddisfa [Nachweis:il] "
            "[Querkraft:al]. Sotto ρ_w,min = {rho:.3f} % ({stelle}) e quindi non provate: {liste}."),
    (
        "Mehr Stahl hilft nicht: «{bewertung.nachweis}» bleibt bei {bewertung.grad:.2f} → dickere "
        "Platte oder festerer Beton."):
        (
            "Più acciaio non aiuta: «{bewertung.nachweis}» resta a {bewertung.grad:.2f} → "
            "[Platte:sg] più spessa o [Beton:sg] più resistente."),
    "Mit keiner Teilung gehen alle eingeschalteten Nachweise auf – {gruende}":
        "[Teilung:Nessun] soddisfa tutte [Nachweis:i] attivate – {gruende}",
    "Nach {runden} Runden keine Lösung.": "Nessuna soluzione dopo {runden} cicli.",
    "Obergrenze {grenze:.0f} mm²/m je Lage erreicht":
        "limite superiore di {grenze:.0f} mm²/m per strato raggiunto",
    "Ohne Bügel erfüllt.": "Soddisfatto senza [Bügel:pl].",
    (
        "Schon die Grundbewehrung mit Mindestdurchmesser liegt über der Obergrenze {grenze:.0f} "
        "mm²/m je Lage."):
        (
            "Già [Grundbewehrung:il] con il diametro minimo supera il limite superiore di "
            "{grenze:.0f} mm²/m per strato."),
    (
        "Schon mit Mindestdurchmesser bleibt zwischen den Stäben zu wenig lichter Abstand "
        "({stelle})."):
        "Già con il diametro minimo resta troppo poca distanza libera tra le barre ({stelle}).",
    "alle Durchmesser ausgeschöpft": "tutti i diametri esauriti",
    "die einzige Lösung": "l’unica soluzione",
    "h = {h:.0f} mm ({versuche}).": "h = {h:.0f} mm ({versuche}).",
    "kleinste Stahlfläche von {n} Lösungen": "area d’acciaio minima tra {n} soluzioni",
    "lichter Abstand bei dickeren Stäben zu klein ({stelle})":
        "distanza libera troppo piccola con barre più spesse ({stelle})",
    "s = {s:g} mm: {grund}": "s = {s:g} mm: {grund}",
    "{ausgeschoepft}; schlechtester Grad {bewertung.grad:.2f} ({bewertung.nachweis}).":
        "{ausgeschoepft}; grado peggiore {bewertung.grad:.2f} ({bewertung.nachweis}).",
    "über s_max = {s_max} mm ({stelle}).": "oltre s_max = {s_max} mm ({stelle}).",
}
