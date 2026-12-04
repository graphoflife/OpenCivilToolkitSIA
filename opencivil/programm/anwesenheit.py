"""
opencivil/programm/anwesenheit.py -- ob noch ein Fenster offen ist.

VERANTWORTUNG:
Das Programm beendet sich, wenn kein Fenster mehr offen ist. Ob eines offen
ist, weiss nur die Seite darin: sie meldet sich, solange sie offen ist, alle
halbe Minute (``web/js/programm.js``), und meldet sich ab, wenn sie geht.
:class:`Anwesenheit` fuehrt darueber Buch.

DREI FRISTEN:
- Nach dem Start, und wann immer ein neues Fenster aufgeht, wartet das
  Programm bis zu :data:`WARTEN_S` auf eine neue Seite: ein Browser, der
  erst startet, braucht seine Zeit.
- Hat sich die letzte Seite abgemeldet, bleibt es noch :data:`NACHLAUF_S`:
  wer die Seite neu laedt, meldet sie ab und gleich wieder an.
- Eine Seite, die sich :data:`STILLE_S` lang nicht meldet, gilt als zu --
  etwa nach einem Absturz, der keine Abmeldung mehr schickte. Fuenf Minuten,
  weil Browser die Uhr einer Seite im Hintergrund bis auf einmal je Minute
  drosseln.

Gemessen wird mit ``time.monotonic``: unter Linux und macOS steht diese Uhr
still, solange der Rechner schlaeft -- nach dem Aufwachen gilt keine Seite
als zu, nur weil sie geschlafen hat.

ZU IST ZU:
Hat :meth:`Anwesenheit.verlassen` einmal ja gesagt, nimmt sie keine Seite
und kein Fenster mehr an. So endet das Programm nie, waehrend ein zweiter
Start gerade ein Fenster bei ihm bestellt hat: der bekommt ein Nein und
startet nach ihm ein neues.
"""

from __future__ import annotations

import threading
import time
from typing import Any, Callable, Dict, Optional

#: So lange wartet das Programm auf die Seite eines neuen Fensters, in Sekunden.
WARTEN_S = 120.0
#: So lange bleibt es, nachdem sich die letzte Seite abgemeldet hat.
NACHLAUF_S = 15.0
#: So lange darf eine Seite schweigen, bevor sie als zu gilt.
STILLE_S = 300.0


class Anwesenheit:
    """Welche Seiten offen sind -- und ob das Programm noch gebraucht wird (:meth:`verlassen`)."""

    def __init__(self, *, warten: float = WARTEN_S, nachlauf: float = NACHLAUF_S,
                 stille: float = STILLE_S, uhr: Callable[[], float] = time.monotonic) -> None:
        self._warten, self._nachlauf, self._stille, self._uhr = warten, nachlauf, stille, uhr
        #: Je Seite, wann sie sich zuletzt gemeldet hat.
        self._seiten: Dict[str, float] = {}
        #: Bis wann das Programm auch ohne Seite bleibt.
        self._bis = uhr() + warten
        self._zu = False
        self._schloss = threading.Lock()

    def hier(self, seite: str) -> bool:
        """
        Die Seite ``seite`` ist offen -- False, wenn das Programm schon endet.
        Ist sie neu, ist sie die erwartete: die Frist fuer sie ist um.
        """
        with self._schloss:
            if self._zu:
                return False
            jetzt = self._uhr()
            if seite not in self._seiten:
                self._bis = jetzt
            self._seiten[seite] = jetzt
            return True

    def weg(self, seite: str) -> None:
        """Die Seite ``seite`` geht. War sie die letzte, bleibt das Programm noch den Nachlauf lang."""
        with self._schloss:
            self._seiten.pop(seite, None)
            self._frist(self._nachlauf)

    def abtreten(self) -> bool:
        """
        Ein anderes Programm will laufen: ist keine Seite offen, endet dieses
        jetzt, auch in einer Frist -- True. Sonst bleibt es, und die Seiten
        darin auch.
        """
        with self._schloss:
            self._aufraeumen()
            self._zu = self._zu or not self._seiten
            return self._zu

    def erwarten(self) -> bool:
        """Ein neues Fenster geht auf: das Programm wartet auf seine Seite -- False, wenn es schon endet."""
        with self._schloss:
            if not self._zu:
                self._frist(self._warten)
            return not self._zu

    def verlassen(self) -> bool:
        """Ob keine Seite mehr offen ist und keine Frist mehr laeuft -- dann fuer immer."""
        with self._schloss:
            self._aufraeumen()
            self._zu = self._zu or (not self._seiten and self._uhr() >= self._bis)
            return self._zu

    def _aufraeumen(self) -> None:
        """Vergisst die Seiten, die zu lange geschwiegen haben."""
        jetzt = self._uhr()
        self._seiten = {s: t for s, t in self._seiten.items() if jetzt - t < self._stille}

    def _frist(self, dauer: float) -> None:
        self._bis = max(self._bis, self._uhr() + dauer)


def seite_von(rumpf: Any) -> Optional[str]:
    """
    Die Kennung der Seite in einer Anfrage ``{"seite": …}`` -- ``None``, wenn
    keine taugt. Jede Seite waehlt ihre selbst (``web/js/programm.js``).
    """
    seite = rumpf.get("seite") if isinstance(rumpf, dict) else None
    return seite if isinstance(seite, str) and 0 < len(seite) <= 100 else None
