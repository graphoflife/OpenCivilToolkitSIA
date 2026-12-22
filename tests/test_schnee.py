"""
Die Schneelast nach SIA 261:2020, Kap. 5, gegen Werte von Hand: Gelände,
Dachformbeiwert an den Knicken der Figuren 2 und 4, Lastmodelle,
Höhensprung, Überhang und die ψ der SIA 260:2013, Tabelle 2.
"""

import unittest

from opencivil.einwirkungen.herleitung import lastbilder
from opencivil.einwirkungen.schnee import (
    Dach, Dachform, Hoehenzuschlag, Schneefang, Schneeort, Windlage, psi, rechne, s_k,
)


def satteldach(links, rechts, **felder):
    return Dach(Dachform.SATTEL, b=30.0, d=15.0, alpha=(links, rechts), **felder)


def flachdach(b, d, **felder):
    return Dach(Dachform.FLACH, b=b, d=d, **felder)


def mu(dach):
    """Die Dachformbeiwerte eines Dachs auf 600 m, je Seite."""
    return [round(s.mu, 6) for s in rechne(Schneeort(600.0), dach).seiten]


class TestGelaende(unittest.TestCase):
    def test_von_hand(self):
        """(1 + (600/350)²) · 0.4 = 1.576; bei 400 m 0.922, bei 1000 m 3.665."""
        for h_0, soll in ((400.0, 0.9224), (600.0, 1.5755), (1000.0, 3.6653)):
            with self.subTest(h_0=h_0):
                self.assertAlmostEqual(s_k(h_0), soll, places=4)

    def test_nie_unter_dem_kleinsten_wert(self):
        """Bei 350 m gäbe die Formel 0.8, bei 391 m erreicht sie 0.9."""
        self.assertEqual(s_k(350.0), 0.9)
        self.assertEqual(s_k(391.0), 0.9)
        self.assertGreater(s_k(392.0), 0.9)

    def test_der_zuschlag_zaehlt_zur_hoehe(self):
        ort = Schneeort(600.0, Hoehenzuschlag.PLUS_400)
        self.assertEqual(ort.h_0, 1000.0)
        self.assertAlmostEqual(rechne(ort, flachdach(10.0, 10.0)).s_k, 3.6653, places=4)

    def test_ueber_2000_m_nicht(self):
        """Massgebend ist die Meereshöhe, nicht die Bezugshöhe."""
        dach = flachdach(10.0, 10.0)
        self.assertTrue(rechne(Schneeort(2000.0, Hoehenzuschlag.PLUS_500), dach).gerechnet)
        befund = rechne(Schneeort(2001.0, Hoehenzuschlag.MINUS_200), dach)
        self.assertFalse(befund.gerechnet)
        self.assertIn("5.1.4", befund.meldungen[0].text)

    def test_ohne_bezugshoehe_nicht(self):
        """100 m mit −200 m gäbe h_0 = −100 m, und die ψ hätten keinen Sinn."""
        befund = rechne(Schneeort(100.0, Hoehenzuschlag.MINUS_200), flachdach(10.0, 10.0))
        self.assertFalse(befund.gerechnet)
        self.assertIn("-100", befund.meldungen[0].text.replace("−", "-"))


class TestDachform(unittest.TestCase):
    def test_die_knicke_der_figur_2(self):
        self.assertEqual(mu(satteldach(0.0, 30.0)), [0.8, 0.8])
        self.assertEqual(mu(satteldach(45.0, 60.0)), [0.4, 0.0])
        self.assertEqual(mu(satteldach(37.5, 75.0)), [0.6, 0.0])

    def test_mit_schneefang_bei_jeder_neigung(self):
        self.assertEqual(mu(satteldach(45.0, 70.0, schneefang=Schneefang.MIT)), [0.8, 0.8])

    def test_grosse_daecher_nach_figur_4(self):
        """Es zählt die längere Seite, aber erst, wenn beide über 20 m sind."""
        for b, d, soll in ((40.0, 20.0, 0.8), (22.5, 21.0, 0.9), (21.0, 25.0, 1.0),
                           (60.0, 40.0, 1.0)):
            with self.subTest(b=b, d=d):
                self.assertEqual(mu(flachdach(b, d)), [soll])

    def test_gross_nur_fast_waagrecht(self):
        gross = dict(b=40.0, d=40.0)
        self.assertEqual(mu(Dach(Dachform.SATTEL, alpha=(9.0, 9.0), **gross)), [1.0, 1.0])
        self.assertEqual(mu(Dach(Dachform.SATTEL, alpha=(9.0, 10.0), **gross)), [0.8, 0.8])

    def test_die_last_auf_dem_dach(self):
        """0.8 · 1.2 · 0.9 · 1.5755 = 1.361 kN/m²."""
        ort = Schneeort(600.0, windlage=Windlage.GESCHUETZT, C_T=0.9)
        [seite] = rechne(ort, Dach(Dachform.PULT, b=10.0, d=8.0, alpha=(12.0,))).seiten
        self.assertAlmostEqual(seite.q, 1.3612, places=4)


class TestLastbilder(unittest.TestCase):
    def test_satteldach(self):
        """1.26 und 0.63 kN/m², dann je eine Seite halbiert."""
        bilder = lastbilder(rechne(Schneeort(600.0), satteldach(20.0, 45.0)))
        self.assertEqual([[round(q, 3) for q in lasten] for _, lasten in bilder],
                         [[1.26, 0.63], [0.63, 0.63], [1.26, 0.315]])

    def test_eine_seite_hat_nur_eines(self):
        self.assertEqual(len(lastbilder(rechne(Schneeort(600.0), flachdach(10.0, 10.0)))), 1)


class TestSprungUndUeberhang(unittest.TestCase):
    def test_das_dreieck(self):
        """Doppelt an der Wand, nach 2 · 3 m = 6 m ist der Überschuss weg."""
        befund = rechne(Schneeort(600.0), satteldach(20.0, 45.0, delta_h=3.0))
        self.assertAlmostEqual(befund.sprung.q_max, 2.0 * befund.seiten[0].q)
        self.assertEqual((befund.sprung.l_s, befund.sprung.q_rand), (6.0, 0.0))

    def test_ueber_das_dach_hinaus(self):
        """l_s = 10 m auf einem Dach von 8 m: am Rand bleibt ein Fünftel."""
        befund = rechne(Schneeort(600.0), flachdach(10.0, 8.0, delta_h=5.0))
        self.assertAlmostEqual(befund.sprung.q_rand, befund.seiten[0].q / 5.0)

    def test_ohne_schnee_an_der_wand_kein_dreieck(self):
        self.assertIsNone(rechne(Schneeort(600.0), satteldach(65.0, 20.0, delta_h=3.0)).sprung)

    def test_der_ueberhang_erst_ueber_800_m(self):
        """1000 m: q = 2.932, h_S = 0.977 m, Q = (0.977/2)² · 3 = 0.717 kN/m."""
        dach = flachdach(10.0, 10.0)
        self.assertIsNone(rechne(Schneeort(800.0, Hoehenzuschlag.PLUS_500), dach).ueberhang)
        ueberhang = rechne(Schneeort(1000.0), dach).ueberhang
        self.assertAlmostEqual(ueberhang.h_S, 0.9774, places=4)
        self.assertAlmostEqual(ueberhang.Q, 0.7165, places=4)


class TestPsi(unittest.TestCase):
    def test_von_hand(self):
        self.assertEqual([round(x, 4) for x in psi(1000.0)], [0.94, 0.75, 0.0])
        self.assertEqual([round(x, 4) for x in psi(1250.0)], [0.952, 0.8, 0.2])

    def test_nie_unter_null(self):
        self.assertEqual(psi(50.0), (0.0, 0.0, 0.0))


if __name__ == "__main__":
    unittest.main()
