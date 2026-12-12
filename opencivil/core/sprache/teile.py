"""
opencivil/core/sprache/teile.py -- die Sätze einer Sprache, aus ihren Teilen.

VERANTWORTUNG:
Die Übersetzungen einer Sprache stehen in ihrem Paket unter ``saetze/``, je
Gebiet des Codes eine Datei: ``projekt.py`` für die Sätze aus
``opencivil/projekt/``, ``seite_bs.py`` für die aus ``web/js/bs_*.js``
(``werkzeug/sprachquellen.py``, ``gebiet``). Jede Datei hat ihr ``SAETZE``;
:func:`saetze_aus` legt sie zusammen. So wächst keine Datei auf Tausende
Zeilen, und wer die Sätze einer App sucht, findet sie an einem Ort.

Ein Teil hat keinen Docstring: er erklärt nichts, und das Notizbuch zeigt
nur Module, die etwas erklären (:mod:`opencivil.notizbuch.bibliothek`).

Ein Satz in zwei Teilen ist ein Fehler, schon beim Laden: welche
Übersetzung gälte, hinge sonst an der Reihenfolge der Dateien.
"""

from __future__ import annotations

import importlib
import pkgutil
from typing import Dict

from opencivil.core.sprache.text import T


def saetze_aus(paket: str) -> Dict[str, str]:
    """Die ``SAETZE`` aller Teile unter ``<paket>.saetze``, zusammengelegt."""
    ordner = importlib.import_module(f"{paket}.saetze")
    alle: Dict[str, str] = {}
    for teil in sorted(pkgutil.iter_modules(ordner.__path__), key=lambda t: t.name):
        saetze = importlib.import_module(f"{ordner.__name__}.{teil.name}").SAETZE
        doppelt = sorted(alle.keys() & saetze.keys())
        if doppelt:
            raise ValueError(T("{paket}: «{satz}» steht in zwei Teilen, einer davon «{teil}».",
                               paket=paket, satz=doppelt[0], teil=teil.name))
        alle.update(saetze)
    return alle


def neu_laden(paket: str) -> None:
    """Lädt die Teile und das Paket neu -- für Werkzeuge, die eben einen Teil schrieben."""
    import sys
    for name in sorted(n for n in sys.modules if n.startswith(f"{paket}.saetze.")):
        importlib.reload(sys.modules[name])
    importlib.invalidate_caches()
    importlib.reload(importlib.import_module(f"{paket}.saetze"))
    importlib.reload(importlib.import_module(paket))
