"""Der Winkelanschluss: von Hand gerechnet, und wo er nicht geht."""

import math
import unittest

from opencivil.projekt import Projekt
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

SCHEREN, LEIBUNG = "Abscheren der Schrauben", "Lochleibung"
RISS, SPANNUNG = "Riss durch die Löcher", "Spannung im Blech"
ZUG = "Normalkraft am tragenden Bauteil"


def anschluss(V=150.0, N=0.0, tragend="HEA 200", **masse):
    """Ein IPE 300 aus S235 an Winkeln L 100 x 100 x 10, drei Schrauben M20 8.8 je Schenkel."""
    p = Projekt(name="Winkel")
    p.baustahl("S235")
    v = p.verbindung("Träger", art="winkelanschluss", tragend=tragend, winkelanschluss=masse)
    v.kombination("GZT", V=V, N=N)
    return p, v


def grade(*args, **masse):
    p, v = anschluss(*args, **masse)
    return urteile(gerechnet(p), v)


class TestVonHand(unittest.TestCase):

    def test_die_schrauben(self):
        """
        Am Steg V = 150 kN mit M = 150 · 0.055 = 8.25 kNm. In der äussersten
        Schraube V/3 = 50 kN und 8.25 · 60 / 7200 mm² = 68.75 kN, zusammen
        85.0, in zwei Fugen je 42.5. Am tragenden Bauteil je Winkel die
        Hälfte von allem in einer Fuge: gleich viel.
        """
        F = math.hypot(50.0, 68.75)
        F_Rd = 0.6 * 800.0 * 245.0 / 1.25 / 1e3
        self.assertAlmostEqual(grade()[SCHEREN], F_Rd / (F / 2.0), places=2)

    def test_die_lochwand_im_traegersteg(self):
        """Der Steg, 7.1 mm: waagrecht der Rand 55 - 10 = 45 mm, lotrecht 60 - 11 = 49."""
        je = 360.0 / 1.25 * 20.0 * 7.1 / 1e3
        R_x, R_z = 0.85 * 45.0 / 22.0 * je, 0.85 * 49.0 / 22.0 * je
        self.assertAlmostEqual(grade()[LEIBUNG], 1.0 / math.hypot(68.75 / R_x, 50.0 / R_z),
                               places=2)

    def test_der_schenkel(self):
        """Ein Schenkel 200 x 10 mit 75 kN und 4.125 kNm: 61.9 und 37.5 N/mm², zusammen 89.7."""
        sigma, tau = 4.125e6 / (10.0 * 200.0 ** 2 / 6.0), 75e3 / 2000.0
        self.assertAlmostEqual(grade()[SPANNUNG],
                               235.0 / 1.05 / math.sqrt(sigma ** 2 + 3.0 * tau ** 2), places=2)

    def test_ein_einzelner_winkel(self):
        """V aus der Mitte des Stegs: 55 + 7.1/2 = 58.55 mm bis zu den Schrauben, eine Fuge."""
        F = math.hypot(60.0 / 3.0, 60.0 * 58.55 * 60.0 / 7200.0)
        self.assertAlmostEqual(grade(V=60.0, winkelzahl="einer")[SCHEREN],
                               0.6 * 800.0 * 245.0 / 1.25 / 1e3 / F, places=2)


class TestNormalkraft(unittest.TestCase):

    def test_zug_bleibt_offen(self):
        p, v = anschluss(N=20.0)
        self.assertEqual(staende(gerechnet(p), v)[ZUG], "offen")

    def test_druck_bleibt_offen(self):
        """Am Flansch einer Stütze kann nur der Schenkel knicken, am Steg biegt sich auch dieser."""
        p, v = anschluss(N=-20.0)
        ist = staende(gerechnet(p), v)
        self.assertEqual(ist[SPANNUNG], "offen")
        self.assertNotIn(ZUG, ist)
        p, v = anschluss(N=-20.0, tragend="IPE 500", anschluss="traegersteg")
        self.assertEqual(staende(gerechnet(p), v)[ZUG], "offen")


class TestPlatz(unittest.TestCase):

    def test_was_nicht_zusammenpasst(self):
        for masse, satz in (
                ({"w_1": 35.0}, "w_1 muss mindestens 40 mm"),
                ({"w_2": 35.0}, "w_2 muss mindestens 40 mm"),
                ({"w_1": 80.0}, "Abstand e_S"),
                ({"w_2": 80.0}, "Abstand e_A"),
                ({"g": 35.0}, "Abstand e_T"),
                ({"winkel": "L 1 x 1 x 1"}, "L 1 x 1 x 1"),
                ({"tragend": "IPE 360", "anschluss": "traegersteg"}, "mit seinen Winkeln nicht"),
                ({"tragend": "HEB 200", "anschluss": "stuetzensteg"}, "mit seinen Winkeln nicht")):
            with self.subTest(satz=satz):
                p, _ = anschluss(**masse)
                (grund, falsch), = unfertig(p).values()
                self.assertIn(satz, grund)
                self.assertTrue(falsch)

    def test_am_flansch_einer_schweren_stuetze(self):
        """HEB 600: 15.5/2 + 27 + 18 = 52.75 mm ab der Achse, weniger 3.55 vom Steg des Trägers."""
        self.assertEqual(unfertig(anschluss(tragend="HEB 600", w_2=50.0)[0]), {})
        (grund, _), = unfertig(anschluss(tragend="HEB 600", w_2=49.0)[0]).values()
        self.assertIn("w_2 muss mindestens 50 mm", grund)

    def test_ungleiche_schenkel(self):
        """L 120 x 80 x 10: der längere am Steg, der kürzere am tragenden Bauteil -- oder umgekehrt."""
        masse = {"winkel": "L 120 x 80 x 10", "w_1": 60.0, "w_2": 45.0}
        self.assertEqual(unfertig(anschluss(**masse)[0]), {})
        (grund, _), = unfertig(anschluss(schenkel="kurz", **masse)[0]).values()
        self.assertIn("e_S", grund)

    def test_das_bild(self):
        """Ansicht und Schnitt, darin je ein Winkel auf jeder Seite des Stegs."""
        ansicht, schnitt = anschluss()[1].form().zeichnung()
        self.assertLessEqual({"w_1", "e_T", "e_S", "g", "h_W"}, {m.zeichen for m in ansicht.masse})
        self.assertEqual({m.zeichen for m in schnitt.masse}, {"w_2", "e_A"})


if __name__ == "__main__":
    unittest.main()
