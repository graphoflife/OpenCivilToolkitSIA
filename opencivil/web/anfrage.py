"""
opencivil/web/anfrage.py -- Was eine Anfrage an den Rechendienst nimmt.

VERANTWORTUNG:
Eine Anfrage ist eine Funktion mit Unterschrift (:class:`Anfrage`): ihre
Parameter sind die Felder des Rumpfs, ihre Typen sagen, was darin stehen
darf -- eine :class:`~opencivil.core.wahl.Wahl` eine ihrer Stellungen --,
und ein Parameter ohne Vorgabe muss kommen. So auch eine Tat in den
Einstellungen des Programms (:mod:`opencivil.programm.einstellungen`).
Gelesen wird der Rumpf einmal, hier. Fehlt ein Feld, kennt die Anfrage eines nicht oder hat eines
die falsche Art, ist die Anfrage falsch: der Dienst antwortet mit 400 und
sagt, was nicht passt.

WARUM:
Bis 2026-12-10 las jede Anfrage ihren Rumpf selbst, mit ``rumpf.get(...) or
...``. Ohne «projekt» rechnete der Dienst still ein leeres Projekt und
antwortete mit 200; eine Kennung ``null`` wurde zum leeren Text, eine Stelle
"1.5" zur Zahl.

``null`` gilt als nicht gesandt: JSON kennt kein «undefined», und die Seite
schickt etwa den Zustand einer Suche, die noch nicht begonnen hat, als
``null``.

Die Sprache der Antwort steht nie im Rumpf: wer fragt, nennt sie neben ihm
(:func:`opencivil.web.dienst.bearbeite`), und eine Anfrage, die sie braucht,
bekommt sie als Parameter vom Typ :data:`Sprache`.
"""

from __future__ import annotations

import inspect
import json
import types
import typing
from collections.abc import Sequence as SequenceABC
from dataclasses import dataclass
from typing import Any, Callable, Dict, Mapping, Tuple

from opencivil.core.sprache import T, aufgezaehlt
from opencivil.core.wahl import Wahl
from opencivil.projekt import Projekt


#: Die Sprache der Antwort, als Parameter einer Anfrage: kein Feld des
#: Rumpfs, der Dienst gibt ihn selbst (:meth:`Anfrage.__call__`). Ein Feld
#: «sprache» im Rumpf kennt darum keine Anfrage.
Sprache = typing.NewType("Sprache", str)


class DienstFehler(Exception):
    """
    Fehler mit vorgegebenem Status, etwa fuer eine unbekannte Anfrage.
    ``daten`` traegt die Antwort neben der Meldung, wo die Seite mehr wissen
    muss als den Satz: welche Ziele ein Teillauf nicht kennt (``unbekannt``).
    """

    def __init__(self, status: int, meldung: str, **daten: Any) -> None:
        self.status = status
        self.daten = daten
        super().__init__(meldung)


@dataclass(frozen=True)
class Art:
    """Was in einem Feld stehen darf -- ``wort`` nennt es in der Meldung."""

    wort: str
    passt: Callable[[Any], bool]
    lesen: Callable[[Any], Any] = lambda wert: wert


def _zahl(wert: Any) -> bool:
    return isinstance(wert, (int, float)) and not isinstance(wert, bool)


#: Eine Zahl, die das Balkensystem analytisch genau liest: eine Zahl oder
#: ein Text wie «1/3» (:func:`~opencivil.algebra.text.bruch`). Gelesen wird
#: sie erst dort, wo klar ist, ob das System mit Zahlen oder genau rechnet.
GenaueZahl = typing.NewType("GenaueZahl", object)

#: Je Typ einer Unterschrift, was im Feld stehen darf und wie es gelesen
#: wird. Ein anderer Typ ist ein Fehler im Code, schon beim Laden des Dienstes.
ARTEN: Dict[Any, Art] = {
    str: Art(T("ein Text"), lambda w: isinstance(w, str)),
    int: Art(T("eine ganze Zahl"), lambda w: isinstance(w, int) and not isinstance(w, bool)),
    float: Art(T("eine Zahl"), _zahl, float),
    bool: Art(T("true oder false"), lambda w: isinstance(w, bool)),
    dict: Art(T("ein Objekt"), lambda w: isinstance(w, dict)),
    Projekt: Art(T("ein Projekt (ein Objekt)"), lambda w: isinstance(w, dict), Projekt.aus_dict),
    Any: Art("", lambda w: True),
    GenaueZahl: Art(T("eine Zahl oder ein Bruch als Text wie «1/3»"),
                    lambda w: _zahl(w) or isinstance(w, str)),
}


def _art(typ: Any) -> Art:
    """Die :class:`Art` eines Typs aus der Unterschrift -- ``Optional`` sagt nichts Neues."""
    ursprung, glieder = typing.get_origin(typ), typing.get_args(typ)
    if ursprung in (typing.Union, types.UnionType):
        (typ,) = (g for g in glieder if g is not type(None))
        return _art(typ)
    if ursprung is SequenceABC:
        glied = _art(glieder[0])
        return Art(T("eine Liste, je Eintrag {wort}", wort=glied.wort),
                   lambda w: isinstance(w, list) and all(glied.passt(g) for g in w),
                   lambda w: [glied.lesen(g) for g in w])
    if isinstance(typ, type) and issubclass(typ, Wahl):
        # Eine Stellung eines Schalters, etwa «melden»: gelesen als Mitglied.
        werte = [w.value for w in typ]
        return Art(aufgezaehlt([f"«{w}»" for w in werte], "oder"), lambda w: w in werte, typ)
    if typ not in ARTEN:
        raise TypeError(f"Ein Feld vom Typ {typ!r} kann eine Anfrage nicht lesen.")
    return ARTEN[typ]


@dataclass(frozen=True)
class Feld:
    """Ein Feld des Rumpfs: ein Parameter der Anfrage."""

    name: str
    art: Art
    noetig: bool


@dataclass(frozen=True)
class Anfrage:
    """
    Eine Anfrage des Dienstes. Aufgerufen mit einem Rumpf liest sie ihn
    (:meth:`lesen`) und ruft ihre Funktion mit den Feldern -- so auch, wer
    den Dienst aus Python fragt.
    """

    name: str
    funktion: Callable[..., Dict[str, Any]]
    felder: Tuple[Feld, ...]
    sprachfelder: Tuple[str, ...] = ()
    """Die Parameter vom Typ :data:`Sprache` -- sie stehen nicht im Rumpf."""

    @classmethod
    def aus(cls, funktion: Callable[..., Dict[str, Any]]) -> "Anfrage":
        typen = typing.get_type_hints(funktion)
        parameter = inspect.signature(funktion).parameters.values()
        return cls(funktion.__name__, funktion,
                   tuple(Feld(p.name, _art(typen[p.name]), p.default is inspect.Parameter.empty)
                         for p in parameter if typen[p.name] is not Sprache),
                   tuple(p.name for p in parameter if typen[p.name] is Sprache))

    def __call__(self, rumpf: Mapping[str, Any], sprache: str = "de") -> Dict[str, Any]:
        return self.funktion(**self.lesen(rumpf), **dict.fromkeys(self.sprachfelder, sprache))

    def lesen(self, rumpf: Mapping[str, Any]) -> Dict[str, Any]:
        """Die Felder des Rumpfs, gelesen -- was fehlt, bekommt die Vorgabe der Funktion."""
        namen = [f.name for f in self.felder]
        fremd = [k for k in rumpf if k not in namen]
        if fremd:
            if namen:
                raise DienstFehler(400, T("Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt "
                                          "{namen}.", name=self.name, fremd=_genannt(fremd),
                                          namen=_genannt(namen)))
            raise DienstFehler(400, T("Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt "
                                      "keine.", name=self.name, fremd=_genannt(fremd)))
        fehlt = [f.name for f in self.felder if f.noetig and rumpf.get(f.name) is None]
        if fehlt:
            raise DienstFehler(400, T("Der Anfrage «{name}» {n:fehlt|fehlen} {fehlt}.",
                                      name=self.name, n=len(fehlt), fehlt=_genannt(fehlt)))
        gelesen = {}
        for feld in self.felder:
            wert = rumpf.get(feld.name)
            if wert is None:
                continue
            if not feld.art.passt(wert):
                raise DienstFehler(400, T("In der Anfrage «{name}» muss «{feld.name}» "
                                          "{feld.art.wort} sein, nicht {wert}.",
                                          name=self.name, feld=feld, wert=_kurz(wert)))
            gelesen[feld.name] = feld.art.lesen(wert)
        return gelesen


def _genannt(namen: typing.Sequence[str]) -> str:
    return aufgezaehlt([f"«{n}»" for n in namen])


def _kurz(wert: Any) -> str:
    """Ein Wert, wie er im Rumpf stand -- gekuerzt, falls es ein ganzes Projekt ist."""
    text = json.dumps(wert, ensure_ascii=False)
    return text if len(text) <= 60 else f"{text[:57]}…"
