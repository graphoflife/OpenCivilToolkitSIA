"""
Dateien von vor dem 2026-12-04, wie die Tests der Umbauten sie bauen
(opencivil/projekt/frueher.py): ein einzelnes Projekt ohne Datenfassung,
geoeffnet durch den Uebergang 0 → 1 -- wie die Oberflaeche es oeffnet.
"""

from typing import Any, List, Tuple

from opencivil.projekt import Mappe, Projekt


def alt_oeffnen(roh: Any) -> Tuple[Projekt, List[str]]:
    """Das Projekt einer Datei von vor dem 2026-12-04 und die Saetze, was angepasst ist."""
    mappe, saetze = Mappe.oeffnen(roh)
    (projekt,) = mappe.projekte
    return projekt, saetze
