"""
opencivil/algebra/text.py -- eine genaue Zahl als Text, und zurueck.

VERANTWORTUNG:
Was jemand als genaue Zahl eintippt -- «2», «0.25», «1/3», «1/3 + 1/4»,
«−1/2» --, als Bruch (:func:`bruch`), ein Bruch als Text
(:func:`bruchtext`) und beides zusammen: wie eine genaue Zahl abgelegt
wird (:func:`gekuerzt`). Das Balkensystem analytisch speichert seine
Zahlen so: ein Drittel bleibt ein Drittel, in der Datei wie in der
Rechnung, und wird nicht zu 0.333… gerundet.

GEKUERZT ABGELEGT:
Was getippt ist, steht danach gekuerzt da -- «0.25» als «1/4», «1/3 + 1/4»
als «7/12». Dieselbe Zahl, nur einmal geschrieben: umgedeutet wird nichts,
und wer «0.333» tippt, sieht «333/1000», nicht 1/3. So liest die Zeichnung
der Seite jede Zahl ohne diesen Leser, als ``p/q``.

WAS GELESEN WIRD:
Eine Summe von Gliedern, jedes mit oder ohne Vorzeichen («+», «-» oder
«−»), jedes eine Zahl oder ein Bruch zweier Zahlen. Eine Zahl hat Ziffern,
vielleicht einen Dezimalpunkt -- «.» oder «,» -- und einen Exponenten
(«1e-3»). Leerzeichen zaehlen nicht. Wo es erlaubt ist, heisst «∞»
unendlich -- getippt auch «inf», abgelegt «∞» --; heraus kommt dann ``None``. Mehr nicht: kein Produkt, keine
Klammer -- wer «2·1/3» meint, schreibt «2/3».

Was sich nicht lesen laesst, wirft :class:`Unlesbar`, mit einem Satz, der
sagt, was ginge. Umgedeutet wird nichts: «0.3333» ist 3333/10000, nicht 1/3.
"""

from __future__ import annotations

import re
from fractions import Fraction
from typing import Optional

from opencivil.core.sprache import T

__all__ = ["UNENDLICH", "Unlesbar", "bruch", "bruchtext", "gekuerzt"]

#: Wie unendlich geschrieben wird.
UNENDLICH = "∞"

#: Wie unendlich getippt werden darf -- «∞» hat kaum eine Tastatur.
_UNENDLICH_GETIPPT = (UNENDLICH, "inf")

#: Eine Zahl: Ziffern, vielleicht mit Dezimalpunkt, vielleicht mit Exponent.
_ZAHL = r"(?:\d+(?:[.,]\d*)?|[.,]\d+)(?:[eE][+-]?\d+)?"

#: Ein Glied: Vorzeichen, Zahl, vielleicht ein Bruchstrich und eine zweite Zahl.
_GLIED = re.compile(rf"([+-]?)({_ZAHL})(?:/({_ZAHL}))?")


class Unlesbar(ValueError):
    """Ein Text, der keine genaue Zahl ist -- ``grund`` sagt, was ginge, klein beginnend."""

    def __init__(self, grund: str) -> None:
        super().__init__(grund)
        self.grund = grund


def _zahl(text: str) -> Fraction:
    return Fraction(text.replace(",", "."))


def bruch(text: str, *, unendlich: bool = False) -> Optional[Fraction]:
    """
    Der Bruch, den ``text`` meint -- ``None`` fuer «∞», wenn ``unendlich``
    es erlaubt. Siehe Dateikopf.
    """
    roh = "".join(text.split()).replace("−", "-")
    if roh.lower() in _UNENDLICH_GETIPPT:
        if unendlich:
            return None
        raise Unlesbar(T("unendlich («∞») geht hier nicht."))
    if not roh:
        raise Unlesbar(T("noch keine Zahl."))
    summe, stelle = Fraction(0), 0
    while stelle < len(roh):
        glied = _GLIED.match(roh, stelle)
        # Nach dem ersten Glied braucht jedes ein Vorzeichen: «1/3 1/4» ist keine Summe.
        if glied is None or (stelle and not glied[1]):
            raise Unlesbar(T("«{text}» ist keine Zahl – möglich sind etwa 2, 0.25, 1/3 oder "
                             "1/3 + 1/4.", text=text.strip()))
        oben = _zahl(glied[2])
        unten = _zahl(glied[3]) if glied[3] is not None else Fraction(1)
        if unten == 0:
            raise Unlesbar(T("«{text}» teilt durch null.", text=text.strip()))
        summe += (-1 if glied[1] == "-" else 1) * oben / unten
        stelle = glied.end()
    return summe


def bruchtext(wert: Optional[Fraction]) -> str:
    """
    Ein Bruch als Text, den :func:`bruch` wieder liest: «2», «-1/3», «∞» fuer
    ``None`` -- immer gekuerzt, eine ganze Zahl ohne Bruchstrich.
    """
    if wert is None:
        return UNENDLICH
    wert = Fraction(wert)
    return str(wert.numerator) if wert.denominator == 1 else f"{wert.numerator}/{wert.denominator}"


def gekuerzt(text: str, *, unendlich: bool = False) -> str:
    """
    Wie eine getippte genaue Zahl abgelegt wird: gekuerzt -- «0.25» als
    «1/4», «1/3 + 1/4» als «7/12», «∞», wo ``unendlich`` es erlaubt (siehe
    Dateikopf). Was sich nicht lesen laesst, wirft :class:`Unlesbar` wie
    :func:`bruch`.
    """
    return bruchtext(bruch(text, unendlich=unendlich))
