"""
tests/test_massgebend.py -- das Massgebende waehlt der Kern an einer Stelle.

Zwei gleich knappe Nachweise unterscheiden sich oft nur im Rest des Rechnens,
und der ist unter Windows ein anderer als unter Linux: mit ``min`` und ``max``
entscheidet dann der Rechner, was als massgebend dasteht. So scheiterte die
erste Freigabe der Fassung 1.6 (2026-12-26). Darum waehlen
:func:`~opencivil.core.einheiten.kleinstes` und
:func:`~opencivil.core.einheiten.groesstes`, und hier steht, dass niemand
daran vorbei waehlt.
"""

import ast
import unittest
from pathlib import Path

from opencivil.core.einheiten import glatt, groesstes, kleinstes

KERN = Path(__file__).resolve().parent.parent / "opencivil"

#: Woran man eine gerechnete Groesse erkennt: Erfuellungsgrade, Ausnuetzungen,
#: Kraefte und Widerstaende.
GERECHNET = {"grad", "eta", "erfuellungsgrad", "alpha", "verhaeltnis", "F", "H", "T", "V_Rd", "si",
             "kontakt", "groesste", "k_red"}
RECHNET = {"anteil", "betrag"}


def rohe_wahlen(quelle: str):
    """Die Zeilen, in denen ``min``, ``max`` oder ``sorted`` nach einer gerechneten Groesse waehlt."""
    for knoten in ast.walk(ast.parse(quelle)):
        if not (isinstance(knoten, ast.Call) and isinstance(knoten.func, ast.Name)
                and knoten.func.id in ("min", "max", "sorted")):
            continue
        for wort in knoten.keywords:
            if wort.arg != "key":
                continue
            drin = list(ast.walk(wort.value))
            namen = {k.id for k in drin if isinstance(k, ast.Name)}
            # Auf feste Stellen gerundet ist auch gut: null und fast null zählen dann gleich.
            if not namen & {"glatt", "round"} and (
                    namen & RECHNET
                    or any(isinstance(k, ast.Attribute) and k.attr in GERECHNET for k in drin)):
                yield knoten.lineno


class TestWahl(unittest.TestCase):
    #: Gleich bis auf die letzte Stelle: 0.1 + 0.2 ist nicht 0.3.
    FAST = [("a", 0.1 + 0.2), ("b", 0.3)]

    def test_bei_gleichem_das_erste(self):
        for paare in (self.FAST, self.FAST[::-1]):
            for wahl in (kleinstes, groesstes):
                with self.subTest(wahl=wahl.__name__, zuerst=paare[0][0]):
                    self.assertIs(wahl(paare, lambda p: p[1]), paare[0])

    def test_was_sich_unterscheidet(self):
        paare = [("a", 2.0), ("b", 1.0), ("c", float("inf"))]
        self.assertEqual(kleinstes(paare, lambda p: p[1])[0], "b")
        self.assertEqual(groesstes(paare, lambda p: p[1])[0], "c")

    def test_ohne_eines(self):
        self.assertIsNone(kleinstes([], glatt, default=None))
        with self.assertRaises(ValueError):
            groesstes([], glatt)


class TestNiemandWaehltRoh(unittest.TestCase):
    def test_die_probe_erkennt_eine_rohe_wahl(self):
        self.assertEqual(list(rohe_wahlen("min(orte, key=lambda o: o.vergleich.grad)")), [1])
        self.assertEqual(list(rohe_wahlen("max(a, key=lambda o: (o.rang, glatt(o.grad)))")), [])
        self.assertEqual(list(rohe_wahlen("sorted(a, key=lambda o: o.name)")), [])

    def test_im_kern(self):
        roh = [f"{datei.relative_to(KERN.parent)}:{zeile}" for datei in sorted(KERN.rglob("*.py"))
               for zeile in rohe_wahlen(datei.read_text(encoding="utf-8"))]
        self.assertEqual(roh, [], "mit kleinstes oder groesstes waehlen (opencivil/core/einheiten.py)")


if __name__ == "__main__":
    unittest.main()
