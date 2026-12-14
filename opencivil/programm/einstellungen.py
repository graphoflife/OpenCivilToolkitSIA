"""
opencivil/programm/einstellungen.py -- die Einstellungen des Programms: je Tat ein Weg.

VERANTWORTUNG:
Zwei Teile der Einstellungen haben einen Stand und Taten: was das Programm
im Menue und in Claude einrichtet
(:class:`~opencivil.programm.einrichtung.Einrichtung`) und wie es neue
Fassungen holt (:class:`~opencivil.programm.aktualisieren.Aktualisierung`).
Hier werden daraus die Wege des Servers (:func:`wege`): ``GET
/programm/<teil>`` gibt den Stand, ``POST /programm/<teil>/<tat>`` tut.

EINE TAT:
Eine Tat ist eine Methode mit Unterschrift, wie eine Anfrage des
Rechendienstes (:class:`~opencivil.web.anfrage.Anfrage`): ihre Parameter
sind die Felder des Rumpfs -- ``holen`` nimmt ``{"nummer": "1.2"}``,
``ins_menue`` ``{"an": true}``, ``pruefen`` nichts. Zurueck gibt sie in
einem Satz, was geschehen ist, oder ``None``. Jede antwortet gleich: mit
dem neuen Stand und dem Satz in ``meldung``; passt der Rumpf nicht, mit 400
und dem, was fehlt; geht die Tat nicht, mit 409 und dem Grund.

Bis 2026-12-11 nahm jeder Teil ein Objekt mit einem einzigen Schluessel,
suchte die Tat darin selbst und zaehlte in seiner Meldung alle Taten auf;
Taten ohne Satz gaben einen leeren zurueck, nur damit es passte.
"""

from __future__ import annotations

from functools import partial
from typing import Any, Callable, Dict, Optional, Protocol, Tuple, Type

from opencivil.core.sprache import T, meldung_von
from opencivil.web.anfrage import Anfrage, DienstFehler
from opencivil.web.dienst import Antwort
from opencivil.web.server import Weg
from opencivil.web.umschlag import fehlerdaten


class Teil(Protocol):
    """Ein Teil der Einstellungen."""

    #: Wo die Seite ihn findet: ``/programm/<WEG>``.
    WEG: str

    #: Was ``GET`` sagt, wo das Programm aus dem Quellcode laeuft: dort gibt es den Teil nicht.
    OHNE_PAKET: str

    #: Was eine Tat wirft, wenn sie nicht geht -- ihr Satz geht mit 409 zur Seite.
    FEHLER: Tuple[Type[Exception], ...]

    def stand(self) -> Dict[str, Any]:
        """Was die Seite zeigt, in Saetzen."""

    def taten(self) -> Tuple[Callable[..., Optional[str]], ...]:
        """Was die Seite tun kann, je Tat eine Methode mit Unterschrift."""


def wege(art: Type[Teil], teil: Optional[Teil]) -> Dict[Tuple[str, str], Weg]:
    """
    Die Wege eines Teils der Art ``art``. Ohne Paket gibt es ihn nicht
    (``teil`` ist ``None``): dann sagt ``GET`` nur ``art.OHNE_PAKET``, und
    es gibt nichts zu tun.
    """
    weg = f"/programm/{art.WEG}"
    if teil is None:
        return {("GET", weg): lambda _rumpf: Antwort({"paket": None, "satz": art.OHNE_PAKET})}
    gefunden: Dict[Tuple[str, str], Weg] = {("GET", weg): lambda _rumpf: Antwort(teil.stand())}
    for tat in map(Anfrage.aus, teil.taten()):
        gefunden[("POST", f"{weg}/{tat.name}")] = partial(_tun, teil, tat)
    return gefunden


def _tun(teil: Teil, tat: Anfrage, rumpf: Any) -> Antwort:
    """Tut ``tat`` mit den Feldern des Rumpfs und antwortet mit dem neuen Stand."""
    try:
        if not isinstance(rumpf, dict):
            raise DienstFehler(400, T("Die Anfrage «{name}» nimmt ein Objekt.", name=tat.name))
        meldung = tat(rumpf)
    except DienstFehler as fehler:
        return Antwort(fehlerdaten(meldung_von(fehler)), fehler.status)
    except teil.FEHLER as fehler:
        return Antwort(fehlerdaten(meldung_von(fehler)), 409)
    return Antwort({**teil.stand(), "meldung": meldung})
