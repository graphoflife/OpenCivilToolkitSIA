"""
Der Versatz: gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012, 6.9.2).

Eine Strebe C24 140 × 160 unter 45° auf einem Gurt C24 140 × 200, 40 tief
eingeschnitten, mit 250 Vorholz -- wie sie die Maske vorgibt.
"""

import math
import unittest

from opencivil.verbindungen.mittel.versatz import Versatz, schief
from tests.test_druckstoss import druck, _grund
from tests.test_verbindung_app import gerechnet, masse, staende, urteile, zeichnung

DRUCK = "Druck am Versatz"
GURT = "Gurt am Versatz"
DOPPELT = {"versatz": "doppelt"}


def traegt(thema, stoffe=("C24", "C24"), stossartig=False, **felder):
    """Was der Versatz trägt, kN: der Erfüllungsgrad unter 10 kN Druck, mal 10."""
    p, v = druck("versatz", stoffe, felder, N=-10.0, stossartig=stossartig)
    return 10.0 * urteile(gerechnet(p), v)[thema]


class TestEinfach(unittest.TestCase):

    def test_schraeg_zur_faser(self):
        """9.6 · 1.8/(9.6 · sin² + 1.8 · cos²): bei 22.5° 5.87, bei 45° 3.03 N/mm²."""
        self.assertAlmostEqual(schief(12.0, 1.8, math.radians(22.5)), 5.87, delta=0.01)
        self.assertAlmostEqual(schief(12.0, 1.8, math.radians(45.0)), 3.03, delta=0.01)
        self.assertAlmostEqual(schief(12.0, 1.8, 0.0), 9.6)

    def test_die_stirn(self):
        """5.873 · 140 · 40/cos 45° = 46.5 kN."""
        self.assertAlmostEqual(traegt(DRUCK), 46.5, delta=0.1)

    def test_unter_der_strebe(self):
        """Eine niedrige Strebe: 3.032 · 140 · 80 = 34.0 kN, weniger als die Stirn."""
        self.assertAlmostEqual(traegt(DRUCK, d=80.0), 34.0, delta=0.1)

    def test_das_vorholz(self):
        """a = 250 + 40 · tan 22.5° = 266.6: 0.6 · 1.5 · 140 · 266.6/cos 45° = 47.5 kN."""
        self.assertAlmostEqual(traegt(GURT), 47.5, delta=0.1)

    def test_der_rest_des_gurts(self):
        """
        Je kN 0.707 kN Zug: 0.707/179.2 + 0.707 · 0.020/8.363 = 0.00564, also
        177 kN. Damit er zählt, ist das Vorholz lang.
        """
        self.assertAlmostEqual(traegt(GURT, a_v=1500.0), 177.4, delta=0.5)

    def test_die_schmalere_breite_zaehlt(self):
        self.assertAlmostEqual(traegt(DRUCK, b=70.0), 46.5 / 2.0, delta=0.1)
        self.assertAlmostEqual(traegt(DRUCK, b_2=70.0), 46.5 / 2.0, delta=0.1)

    def test_brettschichtholz_schert_spaeter_ab(self):
        """GL24h: 0.8 · 1.8 · 140 · 266.6/cos 45° = 76.0 kN."""
        self.assertAlmostEqual(traegt(GURT, stoffe=("GL24h", "GL24h")), 76.0, delta=0.1)

    def test_das_schwaechere_holz_zaehlt(self):
        """Eine Strebe aus C24 auf einem Gurt aus GL24h trägt an der Stirn nicht mehr als C24."""
        self.assertAlmostEqual(traegt(DRUCK, stoffe=("C24", "GL24h")), 46.5, delta=0.1)
        self.assertGreater(traegt(DRUCK, stoffe=("GL24h", "GL24h")), 50.0)

    def test_feucht_und_stossartig(self):
        self.assertAlmostEqual(traegt(DRUCK, feuchteklasse="2"), 46.5 * 0.8, delta=0.1)
        self.assertAlmostEqual(traegt(DRUCK, stossartig=True), 46.5 * 1.4, delta=0.1)


class TestDoppelt(unittest.TestCase):

    def test_beide_stirnen(self):
        """α = 33.75°, f = 4.107, t = 25 + 45 = 70: 4.107 · 140 · 70/cos 45° = 56.9 kN."""
        self.assertAlmostEqual(traegt(DRUCK, **DOPPELT), 56.9, delta=0.1)

    def test_das_vorholz(self):
        """a = 250 + 160/(2 · sin 45°) + 45 · tan 45° = 408.1: 72.7 kN."""
        self.assertAlmostEqual(traegt(GURT, **DOPPELT), 72.7, delta=0.1)


class TestGrenzen(unittest.TestCase):

    def grund(self, **felder):
        p, v = druck("versatz", felder=felder, N=-10.0)
        return _grund(p, v)

    def test_die_tiefe_haengt_vom_winkel_ab(self):
        """h/4 bis 50°, h/6 ab 60°, dazwischen linear."""
        for grad, soll in ((45.0, 50.0), (50.0, 50.0), (55.0, 41.67), (60.0, 33.33), (75.0, 33.33)):
            v = Versatz(0.14, 0.16, 0.2, math.radians(grad), 0.25, 0.04, None, "")
            self.assertAlmostEqual(v.grenzen()[0] * 1e3, soll, delta=0.01)
        self.assertIn("50 mm", self.grund(t_v=51.0))
        self.assertIn("33 mm", self.grund(beta=60.0))

    def test_das_vorholz_ist_mindestens_150_lang(self):
        self.assertIn("150 mm", self.grund(a_v=149.0))
        p, v = druck("versatz", felder={"a_v": 100.0}, N=-10.0)
        rote = [m for m in masse(zeichnung(p, v)).values() if m["mindestens"]]
        self.assertEqual([(m["zeichen"], round(m["mindestens"], 6)) for m in rote], [("a_v", 150.0)])

    def test_der_hintere_einschnitt_liegt_tiefer(self):
        self.assertIn("10 mm", self.grund(t_1=25.0, t_2=35.0, **DOPPELT))
        self.assertIn("33 mm", self.grund(t_1=34.0, t_2=50.0, **DOPPELT))

    def test_die_einschnitte_brauchen_platz(self):
        self.assertIn("höhere Strebe", self.grund(d=60.0, **DOPPELT))

    def test_zug_bleibt_offen_und_v_steht_rot_da(self):
        p, v = druck("versatz", N=5.0)
        self.assertEqual(set(staende(gerechnet(p), v).values()), {"offen"})
        p, v = druck("versatz", N=-5.0, V=2.0)
        self.assertIn("Querkraft", _grund(p, v))


class TestBild(unittest.TestCase):

    def test_je_stirn_ein_streifen(self):
        for felder, zahl in (({}, 1), (DOPPELT, 2)):
            p, v = druck("versatz", felder=felder, N=-10.0)
            ansicht = zeichnung(p, v)["sichten"][0]
            self.assertEqual(sum(t["rolle"] == "wirksam" for t in ansicht["teile"]), zahl)
            self.assertIn("a_v", masse(zeichnung(p, v)))


if __name__ == "__main__":
    unittest.main()
