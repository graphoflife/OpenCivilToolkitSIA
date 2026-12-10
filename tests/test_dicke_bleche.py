"""
Baustahl ueber 40 mm: die rechte Spalte von SIA 263:2013, Tabelle 1, im
gezeichneten Querschnitt wie im Stahlbau (Durchsicht vom 2026-12-10, Punkt
1.1). Bis dahin rechnete der Querschnitt -- Interaktion, Spannungen,
Knicken -- jedes Blech mit ``f_y``, der Stahlbau desselben Querschnitts mit
``f_y^{t>40}``.

Von Hand, S355: der Flachstahl 200 x 50 mit 335/1.05 = 319.05 N/mm², der
200 x 20 mit 355/1.05 = 338.10 N/mm²; charakteristisch 335 und 355. Eine
frei gezeichnete Flaeche rechnet nach ihrer kleinsten Breite: 300 x 45 dick,
300 x 40 nicht -- die rechte Spalte gilt ueber 40 mm.
"""

import unittest

from opencivil.core.protokoll import Protokoll
from opencivil.bericht.markdown import protokoll_zeilen
from opencivil.querschnitt.werkstoffe import KENNWERTE
from opencivil.spannungsanalyse.analysen import analysen
from opencivil.stahlbau.querschnitt import Stahlquerschnitt
from tests.test_stahlprofile_qa import analyse, projekt


def rechteck(y, z, b, h):
    return [[y, z], [y + b, z], [y + b, z + h], [y, z + h]]


def gebaut(satz="bemessung", **zusatz):
    """Eine Analyse aus FL 200 x 50 und FL 200 x 20, dazu ``zusatz``; ihr Bauteil, Aufbau und Loesung."""
    p = projekt()
    a = analyse(p, (0, 0, "FL 200 x 50", {}), (0, 300, "FL 200 x 20", {}), **zusatz)
    a.werkstoffsaetze = {"st1": satz}
    aufbau = p.aufbauen()
    teil = aufbau.teile[a.kennung].objekt
    ids = [s.id_von(k) for s in teil.baustoffe for k in KENNWERTE[s.art]]
    return teil, aufbau, a, aufbau.werk.loese(*ids)


def festigkeiten(teil, loesung, wahl=None):
    """Je Werkstoff des Querschnitts sein Name und seine Streckgrenze in N/mm²."""
    werte = {k: w.groesse.si for k, w in loesung.werte.items()}
    werkstoffe, _ = teil.werkstoffe(werte.__getitem__, wahl or teil.wahl)
    return {w.name: round(w.gesetz.f_yd / 1e6, 2) for w in werkstoffe}


class TestDickeBleche(unittest.TestCase):

    def test_mit_bemessungswerten(self):
        teil, _, _, loesung = gebaut()
        self.assertEqual(festigkeiten(teil, loesung),
                         {"S355, t > 40 mm": 319.05, "S355": 338.1})

    def test_charakteristisch(self):
        teil, _, _, loesung = gebaut("charakteristisch")
        self.assertEqual(festigkeiten(teil, loesung), {"S355, t > 40 mm": 335.0, "S355": 355.0})

    def test_freie_flaeche_nach_ihrer_kleinsten_breite(self):
        teil, *_ = gebaut(polygone=[(rechteck(0, 600, 300, 45), "st1"),
                                    (rechteck(0, 700, 300, 40), "st1")])
        self.assertEqual([(f.name, f.dicke, f.gruppe.dick) for f in teil.flaechen
                          if f.profil is None],
                         [("Polygon 1", 45.0, True), ("Polygon 2", 40.0, False)])

    def test_eine_regel_fuer_querschnitt_und_stahlbau(self):
        """Der Stahlbau bildet seine Gruppen aus denselben Flaechen -- dieselben, in derselben Folge."""
        teil, *_ = gebaut()
        stahl = Stahlquerschnitt(teil.flaechen, teil.eltern)
        self.assertEqual([(g.name, g.dick) for g in stahl.gruppen],
                         [(g.name, g.dick) for g in teil.gruppen])

    def test_ohne_dickes_blech_wie_bisher(self):
        """Nur Bleche bis 40 mm: eine Gruppe je Baustoff, wie vor 2026-12-10."""
        p = projekt()
        a = analyse(p, (0, 0, "HEB 300", {}))
        teil = p.aufbauen().teile[a.kennung].objekt
        self.assertEqual([(g.name, g.dick) for g in teil.gruppen], [("S355", False)])

    def test_herleitung(self):
        """Die Spannung-Dehnung-Analyse leitet f_yd^{t>40} her und schreibt je Gruppe ihr Gesetz."""
        p = projekt()
        a = analyse(p, (0, 0, "FL 200 x 50", {}), (0, 300, "FL 200 x 20", {}))
        a.spannungsfall("M-χ", art="moment_kruemmung", N_Ed=0.0)
        aufbau = p.aufbauen()
        prot = Protokoll()
        analysen(aufbau, aufbau.werk.loese(*aufbau.alle_ziele()), prot)
        text = "\n".join(protokoll_zeilen(prot))
        self.assertIn(r"f_{yd}^{t>40} = \frac{f_y^{t>40}}{\gamma_{M1}}", text)
        self.assertIn("Werkstoffgesetz S355, t \\> 40 mm, Bemessungswerte", text)
        self.assertIn("Werkstoffgesetz S355, Bemessungswerte", text)


if __name__ == "__main__":
    unittest.main()
