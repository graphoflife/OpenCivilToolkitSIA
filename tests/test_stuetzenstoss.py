"""
Der Stützenstoss gegen Zahlen, die von Hand gerechnet sind (SIA 263:2013, 5.1.2 und 6.5.2).

HEB 200 in S235, Laschen 200 × 12 aussen und zwei am Steg, 8 mm, Schrauben M20 8.8, der Druck durch Kontakt.
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from tests.test_holz_beton import _bloecke
from tests.test_traegerstoss import F, F_V, SCHEREN, ZUG, DRUCK, _wirkung
from tests.test_verbindung_app import gerechnet, staende, urteile

KONTAKT = "Kontakt in der Fuge"
Z = 0.185
#: Der Teil des Moments, der durch den Steg geht: 9 · 170³/12 gegen 200 · 15 · 185²/2.
K_M = 9.0 * 170.0 ** 3 / 12
K_M /= K_M + 200.0 * 15.0 * 185.0 ** 2 / 2


def stoss(N=-800.0, V=0.0, M=0.0, **felder):
    p = Projekt("Stoss")
    s = p.baustahl("S235").kennung
    v = p.verbindung("Stoss", art="stuetzenstoss", stahl_stuetze=s, stahl_blech=s, stuetzenstoss=felder)
    v.kombination("GZT", N=N, V=V, M=M)
    return p, v


def grade(**angaben):
    p, v = stoss(**angaben)
    return urteile(gerechnet(p), v)


def stand(**angaben):
    p, v = stoss(**angaben)
    return staende(gerechnet(p), v)


def protokoll(**angaben):
    return " ".join(b.get("text", "") for b in _bloecke(gerechnet(stoss(**angaben)[0])["protokoll"]))


class TestKontakt(unittest.TestCase):

    def test_der_druck_geht_durch_die_fuge(self):
        """A = 7808 mm²: N_Rd = 1747.5 kN."""
        self.assertAlmostEqual(grade()[KONTAKT], 7808.0 * F / 1e3 / 800.0, delta=0.005)
        w = _wirkung(stoss()[0])
        self.assertEqual((w.kontakt, w.N, w.zug, w.druck), (800e3, 0.0, 0.0, 0.0))

    def test_quer_mindestens_ein_vierzigstel(self):
        """2.5 % von 800 kN sind 20 kN: am Steg ganz, an den Flanschen je zur Hälfte."""
        w = _wirkung(stoss(V=5.0)[0])
        self.assertAlmostEqual(w.V, 20e3, delta=1.0)
        self.assertAlmostEqual(w.schrauben[1].V, 10e3, delta=1.0)
        self.assertAlmostEqual(_wirkung(stoss(V=-35.0)[0]).V, 35e3, delta=1.0)

    def test_der_druck_entlastet_das_moment_nicht(self):
        """Die Laschen bekommen das ganze Moment, mit und ohne Druck."""
        for N in (-800.0, 0.0):
            w = _wirkung(stoss(N=N, M=40.0)[0])
            self.assertAlmostEqual(w.zug / 1e3, 40.0 * (1 - K_M) / Z, delta=0.1)

    def test_abscheren_am_flansch(self):
        """Sechs Schrauben, längs aus M und quer 10 kN, die ein Moment von 10 · e_f dazu bringen."""
        kraft = 60.0 * (1 - K_M) / Z
        g = grade(M=60.0)[SCHEREN]
        self.assertLess(g, F_V / (kraft / 6))
        # e_f = 40 + 60 = 100 mm, Σr² = 6 · 55² + 4 · 60² = 32 550 mm²; die äusserste Schraube:
        m = 10.0 * 100.0
        laengs, quer = kraft / 6 + m * 55.0 / 32550.0, 10.0 / 6 + m * 60.0 / 32550.0
        self.assertAlmostEqual(g, F_V / math.hypot(laengs, quer), delta=0.01)

    def test_zug_geht_durch_die_laschen(self):
        zug = stand(N=200.0)
        self.assertEqual((zug[KONTAKT], zug[ZUG]), ("ohne", "erfuellt"))
        self.assertEqual(_wirkung(stoss(N=200.0)[0]).N, 200e3)

    def test_ohne_kontakt_wie_ein_traegerstoss(self):
        """Der ganze Druck in den Laschen, und kein Nachweis der Fuge."""
        laschen = grade(druckweg="laschen")
        self.assertNotIn(KONTAKT, laschen)
        w = _wirkung(stoss(druckweg="laschen")[0])
        self.assertAlmostEqual(2 * w.druck / 1e3 - w.steg.N / 1e3, 800.0, delta=0.01)
        self.assertLess(laschen[DRUCK], grade(M=1.0)[DRUCK])

    def test_was_die_herleitung_sagt(self):
        self.assertIn("nur dort erlaubt, wo die Stütze gleich neben dem Stoss", protokoll())
        self.assertNotIn("nur dort erlaubt", protokoll(druckweg="laschen"))


if __name__ == "__main__":
    unittest.main()
