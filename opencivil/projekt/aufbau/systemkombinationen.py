"""
opencivil/projekt/aufbau/systemkombinationen.py -- die Kombinationen eines Balkensystems für ein anderes Bauteil.

VERANTWORTUNG:
Was eine Querschnittsanalyse (:mod:`.aus_system`) und eine Verbindung
(:mod:`.von_stabenden`) gleich tun, wenn sie Schnittgrössen eines
Balkensystems nehmen: das System finden und rechnen (:func:`gewaehltes`,
:func:`kombinationen`), sagen, warum nichts kommt, und jeder Stelle als Fall
einen Namen geben, den es noch nicht gibt (:func:`benannt`).

OHNE SYSTEM KEIN FEHLER:
Gibt es das System nicht mehr, rechnet es nicht oder hat es keine
Kombination, ist das ein grauer Satz am Ort, kein Fehler des Projekts
(Benutzer, 2026-11-19).
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, NamedTuple, Optional, Sequence, Tuple, TypeVar

from opencivil.core.sprache import T, aufgezaehlt, verbunden
from opencivil.core.wert import kennung_aus
from opencivil.einwirkungen.kombinationen import Grenzzustand

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil

_S = TypeVar("_S")


class Systemwahl(NamedTuple):
    """Das gewählte Balkensystem -- ohne ``teil`` sagt ``ohne``, warum nichts von ihm kommt."""

    name: str
    """Wie ihn die Liste der Balkensysteme zeigt; leer, wenn es das System nicht mehr gibt."""

    teil: Optional[Bauteil] = None
    ohne: str = ""


def gewaehltes(aufbau: Aufbau, kennung: str) -> Systemwahl:
    """Das Balkensystem mit der ``kennung``, gebaut -- oder warum nicht."""
    teil = aufbau.teile.get(kennung)
    if teil is not None:
        return Systemwahl(teil.name, teil)
    unfertig = aufbau.unfertige.get(kennung)
    if unfertig is None:
        return Systemwahl("", ohne=T("Das gewählte Balkensystem gibt es nicht mehr – ein anderes "
                                     "wählen."))
    return Systemwahl(unfertig.name, ohne=_rechnet_nicht(unfertig.name))


def _rechnet_nicht(name: str) -> str:
    """Der graue Satz, wenn das Balkensystem ``name`` nicht rechnet."""
    return T("Das Balkensystem «{name}» rechnet nicht – warum, steht bei ihm.", name=name)


def kombinationen(aufbau: Aufbau,
                  teil: Bauteil) -> Tuple[Dict[Grenzzustand, List[Tuple[str, Any]]], str]:
    """
    Je Art die Kombinationen des Systems, ``(Name, je Stab sein Verlauf)`` --
    ohne eine dazu der Satz, warum.
    """
    befund = aufbau.befund_im_aufbau(teil)
    if befund is None or not befund.ergebnis.faelle:
        return {}, _rechnet_nicht(teil.name)
    je_art: Dict[Grenzzustand, List[Tuple[str, Any]]] = {}
    for k in befund.gerechnet.kombinationen:
        je_art.setdefault(k.art, []).append((k.name, befund.verlaeufe(k.name)))
    return je_art, "" if je_art else T("Das Balkensystem «{name}» hat noch keine Kombination.",
                                       name=teil.name)


def ohne_tragsicherheit(name: str) -> str:
    """Der graue Satz, wenn das Balkensystem ``name`` nur Kombinationen des Gebrauchs hat."""
    return T("Das Balkensystem «{name}» hat noch keine Kombination der Tragsicherheit.", name=name)


def kein_stab_mehr(staebe: Sequence[str]) -> str:
    """Der graue Satz zu gewählten Linien, die gelöscht sind oder keinen Querschnitt mehr haben."""
    return T("{staebe} {n:ist|sind} im System kein Stab mehr.", staebe=aufgezaehlt(staebe),
             n=len(staebe))


def benannt(stellen: Sequence[_S], vergeben: Iterable[str]) -> List[Tuple[str, _S]]:
    """
    Je Stelle ihr Name als Fall. Die Nachweise führen einen Fall
    unter der Kennung seines Namens (:func:`~opencivil.core.wert.kennung_aus`);
    gäbe es die schon, bekommt er eine Nummer dazu.
    """
    belegt = {kennung_aus(n) for n in vergeben}
    heraus = []
    for s in stellen:
        name, n = s.name, 1
        while kennung_aus(name) in belegt:
            n += 1
            name = verbunden((s.name, f"({n})"), " ")
        belegt.add(kennung_aus(name))
        heraus.append((name, s))
    return heraus
