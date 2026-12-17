"""
opencivil/algebra/gauss.py -- lineare Gleichungen mit Polynomen, genau.

VERANTWORTUNG:
Loest ``K · x = f`` genau, fuer mehrere rechte Seiten auf einmal -- im
Balkensystem analytisch je Lastfall und Zeichen eine. Die Eintraege sind
Polynome, Brueche oder Zahlen mit Wurzel.

UEBER EINEM NENNER:
Die Loesung (:class:`Loesung`) ist ungekuerzt: je Unbekannte ein Polynom
ueber der Determinante. So rechnet weiter, wer aus ihr etwas bildet, und
kuerzt erst am Ende -- auch nach einem Grenzwert Ω → ∞, fuer den nur die
Leitkoeffizienten in Ω zaehlen (:func:`~opencivil.algebra.quotient.grenzwert`).
Gekuerzt vor dem Grenzwert kostete es einen ggT in Ω und allen anderen
Veraenderlichen; danach bleiben die anderen.

OHNE BRUECHE (BAREISS):
Gerechnet wird nicht mit Bruechen, deren Kuerzen je Schritt einen ggT
kostet, sondern mit Polynomen allein. Nach dem Schritt k steht in Zeile i,
Spalte j der Minor aus den Zeilen 0…k und i, den Spalten 0…k und j:

    a_ij ← (p_k · a_ij − a_ik · a_kj) / p_(k−1)

mit dem Pivot p_k und dem davor; die Teilung geht immer auf (Sylvester).
Die Zeilen werden vorher mit dem Hauptnenner ihrer Koeffizienten
malgenommen: dann bleiben alle Zahlen ganz. Am Ende ist p_(n−1) die
Determinante D, ``D·x`` hat Polynome (Cramer), und erst jede Loesung wird
einmal gekuerzt.

DUENN BESETZT, NACHGEZOGEN:
Eine Steifigkeitsmatrix ist duenn: ein Stab koppelt nur die Unbekannten
seiner Enden. Jede Zeile ist ein dict ihrer Spalten, die nicht null sind.
Eine Zeile, die im Schritt k in der Spalte k nichts hat, aendert sich nur
um den Faktor p_k/p_(k−1); das wird nicht gerechnet, sondern nachgeholt,
wenn sie wieder gebraucht wird: vom Stand t auf k−1 mal p_(k−1) durch p_t.
So kostet eine Elimination, was die Bandbreite verlangt, nicht n³.

DAS PIVOT:
Die Diagonale, sonst die erste Zeile darunter, die in der Spalte nicht
null ist -- genau null, nicht bis auf Rundung. Steht keine da, bestimmen
die Gleichungen diese Unbekannte nicht (:class:`Singulaer`): das System ist
beweglich.

DIE GRENZE:
Allgemein gerechnet wachsen die Eintraege mit jeder Elimination. Hat einer
mehr Glieder als ``grenze``, bricht die Rechnung ab (:class:`ZuGross`),
statt die Seite minutenlang anzuhalten.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Mapping, Optional, Sequence, Union

from opencivil.algebra.polynom import EINS, NULL, Polynom, ggt, teilen
from opencivil.algebra.quotient import Quotient, als_quotient
from opencivil.algebra.zahl import Zahl
from opencivil.core.sprache import T

__all__ = ["Loesung", "Singulaer", "ZuGross", "loese"]

#: Eine Zeile oder rechte Seite: dicht als Folge oder duenn als Spalte → Wert.
Zeile = Union[Sequence[object], Mapping[int, object]]


class Singulaer(ArithmeticError):
    """Die Gleichungen bestimmen eine Unbekannte nicht: ``unbekannte`` ist ihre Nummer."""

    def __init__(self, unbekannte: int) -> None:
        super().__init__(T("Die Gleichungen bestimmen die Unbekannte {nummer} nicht.",
                           nummer=unbekannte + 1))
        self.unbekannte = unbekannte


class ZuGross(ArithmeticError):
    """Ein Eintrag hat mehr Glieder, als die Grenze erlaubt."""

    def __init__(self, glieder: int, grenze: int) -> None:
        super().__init__(T("Die Formeln werden zu gross: ein Ausdruck unterwegs hat {glieder} Glieder, "
                           "erlaubt sind {grenze}.", glieder=glieder, grenze=grenze))
        self.glieder, self.grenze = glieder, grenze


@dataclass
class Loesung:
    """
    ``x = zaehler/nenner`` (UEBER EINEM NENNER): ``zaehler[s][i]`` fuer die
    rechte Seite ``s`` und die Unbekannte ``i``, ``nenner`` die Determinante
    -- bis auf einen Faktor.
    """

    nenner: Polynom
    zaehler: List[List[Polynom]]

    def quotient(self, s: int, i: int) -> Quotient:
        """Die Unbekannte ``i`` der rechten Seite ``s``, gekuerzt."""
        return Quotient(self.zaehler[s][i], self.nenner)

    def quotienten(self) -> List[List[Quotient]]:
        """Alle, gekuerzt -- je rechte Seite eine Liste."""
        return [[Quotient(w, self.nenner) for w in zs] for zs in self.zaehler]


def loese(matrix: Sequence[Zeile], rechte_seiten: Sequence[Zeile],
          grenze: Optional[int] = None) -> Loesung:
    """
    ``x`` mit ``K · x = f`` fuer jede rechte Seite ``f``, ueber einem Nenner.
    ``K`` ist quadratisch, je Zeile dicht oder duenn; ebenso jede rechte
    Seite.
    """
    n, r = len(matrix), len(rechte_seiten)
    roh: List[Dict[int, Quotient]] = [_duenn(z) for z in matrix]
    for s, f in enumerate(rechte_seiten):
        for i, w in _duenn(f).items():
            roh[i][n + s] = w
    zeilen = [_ohne_nenner(z) for z in roh]

    stand = [-1] * n          # nach welchem Schritt eine Zeile steht
    pivot = {-1: EINS}        # p_k; p_(-1) = 1

    def nachziehen(i: int, ziel: int) -> None:
        t = stand[i]
        if t != ziel:
            zeilen[i] = {j: teilen(w * pivot[ziel], pivot[t]) for j, w in zeilen[i].items()}
            stand[i] = ziel

    for k in range(n):
        p = k if k in zeilen[k] else next((i for i in range(k + 1, n) if k in zeilen[i]), None)
        if p is None:
            raise Singulaer(k)
        zeilen[k], zeilen[p] = zeilen[p], zeilen[k]
        stand[k], stand[p] = stand[p], stand[k]
        nachziehen(k, k - 1)
        oben = zeilen[k]
        pk = pivot[k] = oben[k]
        for i in range(k + 1, n):
            if k not in zeilen[i]:
                continue
            nachziehen(i, k - 1)
            zeile = zeilen[i]
            f = zeile.pop(k)
            neu = {}
            for j in zeile.keys() | oben.keys():
                if j == k:
                    continue
                w = pk * zeile.get(j, NULL) - f * oben.get(j, NULL)
                if w:
                    neu[j] = teilen(w, pivot[k - 1])
            zeilen[i], stand[i] = neu, k
            if grenze is not None:
                groesste = max((len(w.terme) for w in neu.values()), default=0)
                if groesste > grenze:
                    raise ZuGross(groesste, grenze)

    # Rueckwaerts, ohne Brueche: y = D·x hat Polynome.
    d = pivot[n - 1] if n else EINS
    y: List[List[Polynom]] = [[NULL] * n for _ in range(r)]
    for k in reversed(range(n)):
        zeile = zeilen[k]
        for s in range(r):
            w = d * zeile.get(n + s, NULL)
            for j, a in zeile.items():
                if k < j < n:
                    w = w - a * y[s][j]
            y[s][k] = teilen(w, zeile[k])
    return Loesung(nenner=d, zaehler=y)


def _duenn(zeile: Zeile) -> Dict[int, Quotient]:
    paare = zeile.items() if isinstance(zeile, Mapping) else enumerate(zeile)
    heraus = {}
    for j, w in paare:
        q = als_quotient(w)
        if q:
            heraus[j] = q
    return heraus


def _ohne_nenner(zeile: Dict[int, Quotient]) -> Dict[int, Polynom]:
    """
    Die Zeile mal dem Hauptnenner ihrer Eintraege -- Polynome mit ganzen
    Koeffizienten, wo keine Wurzel darin steht. Die Loesung aendert das nicht.
    """
    nenner = EINS
    for w in zeile.values():
        if w.nenner != EINS and nenner != w.nenner:
            nenner = nenner * teilen(w.nenner, ggt(nenner, w.nenner))
    polynome = {j: w.zaehler * teilen(nenner, w.nenner) for j, w in zeile.items()}
    koeffizienten = [c for p in polynome.values() for c in p.terme.values()]
    if koeffizienten and not any(isinstance(c, Zahl) for c in koeffizienten):
        faktor = math.lcm(*(c.denominator for c in koeffizienten))
        if faktor != 1:
            polynome = {j: p * faktor for j, p in polynome.items()}
    return polynome
