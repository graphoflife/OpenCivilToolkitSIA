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
}
