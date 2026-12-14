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
}
