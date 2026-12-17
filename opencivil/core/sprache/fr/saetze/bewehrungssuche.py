# Die Sätze aus opencivil/bewehrungssuche/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Grundbew. mit Kräften": "[Grundbewehrung:Sg] avec efforts",
    "Grundbew. ohne Kräfte": "[Grundbewehrung:Sg] sans efforts",
    "Grundbew. ohne Kräfte, Zulage mit Kräften":
        "[Grundbewehrung:Sg] sans efforts, [Zulage:sg] avec efforts",
    "Teilung {ergebnis.beste.teilung:.0f} mm, {ergebnis.beste.stahlflaeche:.0f} mm² – {wahl}.":
        (
            "[Teilung:Sg] {ergebnis.beste.teilung:.0f} mm, {ergebnis.beste.stahlflaeche:.0f} mm² –"
            " {wahl}."),
    (
        "Duktilität nicht erfüllt: «{bewertung.nachweis}» bei {bewertung.grad:.2f} → dickere "
        "Platte; gesucht ohne Duktilität."):
        (
            "[Duktilität:Sg] non satisfaite : « {bewertung.nachweis} » à {bewertung.grad:.2f} → "
            "[Platte:sg] plus épaisse ; recherche sans [Duktilität:sg]."),
    "Bis {hoechstens:.0f} mm keine Dicke, bei der alles aufgeht ({versuche}).":
        (
            "Jusqu’à {hoechstens:.0f} mm, aucune épaisseur pour laquelle tout est satisfait "
            "({versuche})."),
    "Die Suche braucht mindestens eine Teilung.": "La recherche nécessite au moins [Teilung:un].",
    "Duktilität erfüllt.": "[Duktilität:Sg] satisfaite.",
    "Eine Teilung muss grösser als null sein, angegeben sind {teilung:g} mm.":
        "[Teilung:Un] doit être supérieur à zéro ; {teilung:g} mm sont indiqués.",
    "Grundbewehrung ohne Kräfte geht nicht auf: {grund}":
        "[Grundbewehrung:Le] sans forces n’est pas satisfaite : {grund}",
    "Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis.":
        (
            "[Bügel:Aucun] de la liste et des [Teilung:pl] ne satisfait [Nachweis:le] à "
            "[Querkraft:le]."),
    (
        "Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis. Unter ρ_w,min = "
        "{rho:.3f} % ({stelle}) und darum nicht versucht: {liste}."):
        (
            "[Bügel:Aucun] de la liste et des [Teilung:pl] ne satisfait [Nachweis:le] à "
            "[Querkraft:le]. En dessous de ρ_w,min = {rho:.3f} % ({stelle}) et donc pas essayés : "
            "{liste}."),
    (
        "Mehr Stahl hilft nicht: «{bewertung.nachweis}» bleibt bei {bewertung.grad:.2f} → dickere "
        "Platte oder festerer Beton."):
        (
            "Plus d’acier n’aide pas : « {bewertung.nachweis} » reste à {bewertung.grad:.2f} → "
            "[Platte:sg] plus épaisse ou [Beton:sg] plus résistant."),
    "Mit keiner Teilung gehen alle eingeschalteten Nachweise auf – {gruende}":
        "[Teilung:Aucun] ne satisfait toutes [Nachweis:les] activées – {gruende}",
    "Nach {runden} Runden keine Lösung.": "Aucune solution après {runden} tours.",
    "Obergrenze {grenze:.0f} mm²/m je Lage erreicht":
        "limite supérieure de {grenze:.0f} mm²/m par nappe atteinte",
    "Ohne Bügel erfüllt.": "Satisfait sans [Bügel:pl].",
    (
        "Schon die Grundbewehrung mit Mindestdurchmesser liegt über der Obergrenze {grenze:.0f} "
        "mm²/m je Lage."):
        (
            "Déjà [Grundbewehrung:le] avec le diamètre minimal dépasse la limite supérieure de "
            "{grenze:.0f} mm²/m par nappe."),
    (
        "Schon mit Mindestdurchmesser bleibt zwischen den Stäben zu wenig lichter Abstand "
        "({stelle})."):
        (
            "Déjà avec le diamètre minimal, la distance libre entre [Stab:les] est trop faible "
            "({stelle})."),
    "alle Durchmesser ausgeschöpft": "tous les diamètres épuisés",
    "die einzige Lösung": "la seule solution",
    "h = {h:.0f} mm ({versuche}).": "h = {h:.0f} mm ({versuche}).",
    "kleinste Stahlfläche von {n} Lösungen": "plus petite aire d’acier parmi {n} solutions",
    "lichter Abstand bei dickeren Stäben zu klein ({stelle})":
        "distance libre trop faible avec des [Stab:pl] plus épaisses ({stelle})",
    "s = {s:g} mm: {grund}": "s = {s:g} mm : {grund}",
    "{ausgeschoepft}; schlechtester Grad {bewertung.grad:.2f} ({bewertung.nachweis}).":
        "{ausgeschoepft} ; pire degré {bewertung.grad:.2f} ({bewertung.nachweis}).",
    "über s_max = {s_max} mm ({stelle}).": "au-dessus de s_max = {s_max} mm ({stelle}).",
}
