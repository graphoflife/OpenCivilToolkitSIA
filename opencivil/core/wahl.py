"""
opencivil/core/wahl.py -- was ein Wahlfeld annehmen kann.

VERANTWORTUNG:
Die Grundlage jeder Wahl im Projekt: Rechenart, Wertesatz, Zugseite,
Rissanforderung und die übrigen. Ein Mitglied ist zugleich sein Text --
``Rechenart.BLOCK == "block"``, und ``json.dumps`` schreibt ``"block"`` --,
und es gibt sich als dieser Text aus, in Meldungen und in Formeln. Ein
Text, den es nicht gibt, meldet sich mit den möglichen Werten.

Bis 2026-10-17 trug jede Wahl ihr eigenes ``__str__`` oder keines: acht von
zwölf schrieben sich in einer Meldung als «Rechenart.BLOCK».

Wie die Oberfläche die Stellungen ihres Schalters bekommt, sagt
:func:`stellungen`, für jede Wahl gleich.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Any, Callable, Dict, Iterable, List


class Wahl(StrEnum):
    """Eine Wahl: das Mitglied ist sein Text."""

    @classmethod
    def _missing_(cls, wert: object) -> "Wahl":
        raise ValueError(f"{wert!r} gibt es als {cls.__name__} nicht. Möglich sind: "
                         f"{', '.join(m.value for m in cls)}.")

    @property
    def beschriftung(self) -> str:
        """Das Wort auf dem Knopf; ohne eigenes der Text selbst, etwa die Zone «Z2»."""
        return self.value

    @property
    def erklaerung(self) -> str:
        """Was die Stellung heisst, im Titel ihres Knopfs; ohne eigene keine."""
        return ""


def stellungen(wahlen: Iterable[Wahl], bild: str = "",
               **mehr: Callable[[Any], Any]) -> List[Dict[str, Any]]:
    """
    Die Stellungen eines Schalters, wie die Oberfläche sie bekommt --
    ``wahlen`` eine Wahl oder einige ihrer Stellungen: je der Text, das Wort
    auf dem Knopf und, wo es eine gibt, die Erklärung als Titel. Mit
    ``bild`` zeigt jede ihr Sinnbild, ``bild-text`` (``zeichen``): «halt»
    gibt «halt-fest» (``web/js/sinnbilder.js``). Dazu je Schlüssel in
    ``mehr``, was die Funktion zur Stellung sagt, etwa ``kurz=lambda w:
    w.kurz``; ein Schlüssel in ``mehr`` ersetzt einen der übrigen.

    Bis 2026-12-11 baute jede Stelle diese Liste selbst, gut vierzigmal, und
    an drei Orten stand dafür eine eigene Funktion; den Namen des Bilds
    setzte die Seite zusammen, und welche es geben muss, stand im Test noch
    einmal.
    """
    return [{"wert": w.value, "beschriftung": w.beschriftung,
             **({"titel": w.erklaerung} if w.erklaerung else {}),
             **({"zeichen": f"{bild}-{w.value}"} if bild else {}),
             **{schluessel: angabe(w) for schluessel, angabe in mehr.items()}}
            for w in wahlen]
