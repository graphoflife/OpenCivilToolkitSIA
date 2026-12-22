"""
Die Rissgrössen an einer Stelle (opencivil.nachweis.rissgroessen).

Die Regeln hat der Benutzer am 2026-10-17 entschieden: unter Biegung reisst
ein Drittel der Höhe in Biegerichtung, unter Zug die kleinere Abmessung,
wahlweise höchstens 500 mm, und nie mehr als die dünnste Wand im gezogenen
Teil (SIA 262:2025, 4.4.1.3; seit 2026-12-22); das Rissmoment ist das Moment unter reiner
Biegung, bei dem f_ct,eff zum ersten Mal irgendwo erreicht wird -- mit I_yz,
einachsig mit waagrechter Nulllinie.
"""

import dataclasses
import math
import unittest

from opencivil.nachweis.rissgroessen import (
    DICKENGRENZE, Bruttoquerschnitt, Ecke, beiwert_dicke, rissaktive_dicke, rissmoment,
    rissmoment_rechteck,
)
from opencivil.querschnitt.biegung import EINACHSIG, SCHIEF
from opencivil.querschnitt.wanddicke import waende


def rechteck(b: float, h: float, f_ctm: float = 2.9e6) -> Bruttoquerschnitt:
    """Ein Rechteck b × h um seinen Schwerpunkt, in m."""
    ecken = tuple(Ecke(y=y, z=z, punkt=((y + b / 2) * 1e3, (z + h / 2) * 1e3),
                       stoff=None, f_ctm=f_ctm)
                  for y, z in ((-b / 2, -h / 2), (b / 2, -h / 2), (b / 2, h / 2), (-b / 2, h / 2)))
    return Bruttoquerschnitt(I_y=b * h ** 3 / 12, I_z=h * b ** 3 / 12, I_yz=0.0, ecken=ecken)


class TestRissaktiveDicke(unittest.TestCase):
    def test_unter_biegung_ein_drittel_der_hoehe(self):
        self.assertAlmostEqual(rissaktive_dicke(h=0.6, b=0.3, zug=False), 0.2)

    def test_unter_zug_die_kleinere_abmessung(self):
        self.assertEqual(rissaktive_dicke(h=0.6, b=0.3, zug=True), 0.3)
        self.assertEqual(rissaktive_dicke(h=0.3, b=0.6, zug=True), 0.3)

    def test_wahlweise_hoechstens_500_mm(self):
        self.assertEqual(rissaktive_dicke(h=0.8, b=0.9, zug=True, begrenzt=True), DICKENGRENZE)
        self.assertEqual(rissaktive_dicke(h=0.8, b=0.9, zug=True), 0.8)

    def test_die_platte_reisst_unter_zug_ueber_ihre_dicke(self):
        """Ihre Breite ist ein Streifen, keine Abmessung -- auch ein schmaler zählt nicht."""
        self.assertEqual(rissaktive_dicke(h=0.6, zug=True), 0.6)


def kasten(y0: float, z0: float, y1: float, z1: float):
    """Ein Rechteck als Polygon, in mm."""
    return ((y0, z0), (y1, z0), (y1, z1), (y0, z1))


def kreis(r: float, n: int = 64):
    return tuple((r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n))
                 for i in range(n))


#: Der Steg 200 × 800 unter der Platte 600 × 200, in mm; Schwerpunkt bei z = 614.
PLATTENBALKEN = ((200.0, 0.0), (400.0, 0.0), (400.0, 800.0), (600.0, 800.0), (600.0, 1000.0),
                 (0.0, 1000.0), (0.0, 800.0), (200.0, 800.0))


class TestDuennsteWand(unittest.TestCase):
    """Die kleinste Abmessung des gezogenen Teils (SIA 262:2025, 4.4.1.3)."""

    def test_ein_voller_querschnitt_hat_keine(self):
        for name, punkte in (("Rechteck", kasten(0, 0, 300, 600)), ("Kreis", kreis(400.0)),
                             ("Trapez", ((0, 0), (400, 0), (300, 500), (100, 500)))):
            with self.subTest(name):
                self.assertIsNone(waende((punkte,), (None,), (True,)))

    def test_eine_kleine_kerbe_macht_keine_wand(self):
        nut = ((0, 0), (140, 0), (140, 15), (160, 15), (160, 0), (300, 0), (300, 600), (0, 600))
        self.assertIsNone(waende((nut,), (None,), (True,)))

    def test_am_plattenbalken_zaehlt_der_steg_oder_die_platte(self):
        w = waende((PLATTENBALKEN,), (None,), (True,))
        self.assertAlmostEqual(w.duennste(lambda p: 614.0 - p[1]), 200.0)
        self.assertAlmostEqual(w.duennste(lambda p: p[1] - 614.0), 200.0)
        # Auch wenn die Nulllinie in der Platte liegt und ihre Unterseite gedrückt ist.
        self.assertAlmostEqual(w.duennste(lambda p: p[1] - 900.0), 200.0)

    def test_am_hohlkasten_nur_was_gezogen_ist(self):
        """Stege 150, Bodenplatte 250, Deckplatte 200 mm."""
        w = waende((kasten(0, 0, 1000, 1200), kasten(150, 250, 850, 1000)), (None, 0),
                   (True, False))
        self.assertAlmostEqual(w.duennste(), 150.0)
        self.assertAlmostEqual(w.duennste(lambda p: 600.0 - p[1]), 150.0)
        # Liegt die Nulllinie in der Bodenplatte, ist kein Steg gezogen.
        self.assertAlmostEqual(w.duennste(lambda p: 100.0 - p[1]), 250.0)

    def test_wo_zwei_betone_aneinandergrenzen_ist_kein_rand(self):
        """Derselbe Plattenbalken aus zwei Polygonen: der Steg geht durch die Platte weiter."""
        w = waende((kasten(200, 0, 400, 800), kasten(0, 800, 600, 1000)), (None, None),
                   (True, True))
        self.assertAlmostEqual(w.duennste(lambda p: 614.0 - p[1]), 200.0)

    def test_ein_rohr_ist_so_dick_wie_sein_ring(self):
        w = waende((kreis(500.0), kreis(300.0)), (None, 0), (True, False))
        self.assertAlmostEqual(w.duennste(), 200.0, delta=1.0)

    def test_sie_begrenzt_die_rissaktive_dicke(self):
        self.assertAlmostEqual(rissaktive_dicke(h=1.0, wand=0.2, zug=False), 0.2)
        self.assertAlmostEqual(rissaktive_dicke(h=0.45, wand=0.2, zug=False), 0.15)
        self.assertAlmostEqual(rissaktive_dicke(h=1.0, b=0.6, wand=0.2, zug=True), 0.2)

    def test_am_gebaeudekern_zaehlt_die_wand_nicht_das_haus(self):
        """Vier Wände von 250 mm auf 12 × 10 m: k_t = 0.889, nicht 0.17 aus t = 10 m."""
        from opencivil.nachweis.rissgroessen import bruttoquerschnitt
        from opencivil.projekt import Projekt
        aufbau = Projekt.beispiel().aufbauen()
        analyse = aufbau.querschnittsanalysen["a2"]
        loesung = aufbau.werk.loese(*aufbau.ziele_von("a2"))
        brutto = bruttoquerschnitt(analyse, lambda kid: loesung.werte[kid].groesse.si)
        for moment in ((1.0, 0.0), (0.0, 1.0)):
            with self.subTest(moment):
                self.assertAlmostEqual(rissmoment(brutto, *moment).k_t, beiwert_dicke(0.25))


class TestRissmoment(unittest.TestCase):
    def test_der_bruttoquerschnitt_rechnet_wie_seine_analyse(self):
        """«einachsig» steht an der Analyse; der Bruttoquerschnitt trägt es weiter."""
        from opencivil.nachweis.rissgroessen import bruttoquerschnitt
        from opencivil.projekt import Projekt
        for einachsig in (False, True):
            with self.subTest(einachsig=einachsig):
                projekt = Projekt.jeder_nachweis()
                eintrag = projekt.querschnittsanalysen[0]
                eintrag.einachsig = einachsig
                aufbau = projekt.aufbauen()
                analyse = aufbau.querschnittsanalysen[eintrag.kennung]
                loesung = aufbau.werk.loese(*aufbau.ziele_von(eintrag.kennung))
                brutto = bruttoquerschnitt(analyse, lambda kid: loesung.werte[kid].groesse.si)
                self.assertIs(brutto.biegung.einachsig, einachsig)

    def test_am_rechteck_wie_bei_der_platte(self):
        q = rechteck(0.3, 0.5)
        for biegung in (SCHIEF, EINACHSIG):
            with self.subTest(einachsig=biegung.einachsig):
                riss = rissmoment(dataclasses.replace(q, biegung=biegung), 1.0, 0.0)
                self.assertAlmostEqual(
                    riss.M_Riss, rissmoment_rechteck(h=0.5, b=0.3, f_ctm=2.9e6).M_Riss,
                    delta=1e-6)
                self.assertAlmostEqual(riss.k_t, beiwert_dicke(0.5 / 3))

    def test_einachsig_bleibt_die_nulllinie_waagrecht(self):
        """Mit I_yz kippt sie, und eine Ecke weit aussen reisst früher: W = I/v ist mehr."""
        q = rechteck(0.3, 0.5)
        schief = Bruttoquerschnitt(I_y=q.I_y, I_z=q.I_z, I_yz=0.4 * math.sqrt(q.I_y * q.I_z),
                                   ecken=q.ecken)
        gekippt = rissmoment(schief, 1.0, 0.0)
        waagrecht = rissmoment(dataclasses.replace(schief, biegung=EINACHSIG), 1.0, 0.0)
        self.assertAlmostEqual(waagrecht.W, q.I_y / 0.25, delta=1e-12)
        self.assertLess(gekippt.M_Riss, waagrecht.M_Riss)

    def test_bei_zwei_betonen_reisst_zuerst_der_schwaechere_an_seiner_grenze(self):
        """Nicht die gezogenste Ecke zählt, sondern die, die zuerst ihre Zugfestigkeit erreicht."""
        q = rechteck(0.3, 0.5)
        unten_rechts, unten_links = q.ecken[1], q.ecken[0]
        schwach = Ecke(y=0.0, z=-0.2, punkt=(150.0, 50.0), stoff="schwach", f_ctm=1.0e6)
        q = Bruttoquerschnitt(I_y=q.I_y, I_z=q.I_z, I_yz=0.0,
                              ecken=(unten_links, unten_rechts, schwach) + q.ecken[2:],
                              biegung=EINACHSIG)
        riss = rissmoment(q, 1.0, 0.0)
        self.assertEqual(riss.ecke.stoff, "schwach")
        self.assertAlmostEqual(riss.W, q.I_y / 0.2, delta=1e-12)


if __name__ == "__main__":
    unittest.main()
