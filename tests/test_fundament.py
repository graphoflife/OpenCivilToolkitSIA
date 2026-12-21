"""
tests/test_fundament.py -- Einzel- und Streifenfundamente aus Stahlbeton: Form, Pressung, Ausmitte.

Die Proben kommen aus dem Buch (Lang, Huder, Amann, Puzrin, «Bodenmechanik
und Grundbau», 8. Aufl. 2007): das Beispiel 17.11 für den Streifen, die
Tabelle G nach Pohl für die klaffende Fuge unter einer Platte. Dazu das
Gleichgewicht: die Pressung muss N und beide Momente genau halten, auch wo
die Fuge zweiachsig klafft.
"""

from __future__ import annotations

import math
import unittest

from opencivil.fundament.geometrie import Form, Geometrie, Querschnittsform
from opencivil.fundament.pressung import momente, rechteck, sohlpressung, steifigkeit
from opencivil.geotechnik.ausmitte import (
    KERN, KIPPGRENZE, bezogene_ausmitte, kernausmitte, wirksame_breite,
)
from opencivil.querschnitt.platte import Richtung


def _numerisch(funktion, x0, x1, y0, y1, n=400):
    """∫∫ funktion über das Rechteck, Mittelpunktregel -- für die Probe der Volumen."""
    dx, dy = (x1 - x0) / n, (y1 - y0) / n
    return sum(funktion(x0 + (i + 0.5) * dx, y0 + (j + 0.5) * dy)
               for i in range(n) for j in range(n)) * dx * dy


class TestPressungBuch(unittest.TestCase):
    """Beispiel 17.11 des Buchs: ein Streifen 12 m × 1.2 m unter P = 1900 kN."""

    def test_mittig(self):
        p = sohlpressung(1900e3, 0.0, 0.0, 12.0, 1.2)
        self.assertAlmostEqual(p.sigma_0 / 1e3, 131.9, delta=0.05)
        self.assertFalse(p.klafft)

    def test_trapez(self):
        """e = 1 m liegt im Kern (l/6 = 2 m): 197.9 und 66.0 kN/m²."""
        p = sohlpressung(1900e3, 1900e3 * 1.0, 0.0, 12.0, 1.2)
        self.assertAlmostEqual(p.maximum / 1e3, 197.9, delta=0.05)
        self.assertAlmostEqual(p.minimum / 1e3, 66.0, delta=0.05)

    def test_steifigkeit(self):
        """K_A ≈ 0.1003 (starr) mit M_E = 3300 kN/m², K_B ≈ 0.00165 mit 200 000 kN/m²."""
        K_A = steifigkeit(E=2e10, M_E=3.3e6, d=0.7, l=12.0)
        K_B = steifigkeit(E=2e10, M_E=200e6, d=0.7, l=12.0)
        self.assertAlmostEqual(K_A, 0.1003, delta=0.0001)
        self.assertAlmostEqual(K_B, 0.00165, delta=0.00001)


def pohl_w(e_x_bezogen: float, e_y_bezogen: float) -> float:
    """
    Der Beiwert w der Tabelle G des Buchs: die grösste Pressung, bezogen auf
    N/A, bei der Ausmitte ``e_x/B_x``, ``e_y/B_y``.
    """
    return sohlpressung(1.0, e_x_bezogen, e_y_bezogen, 1.0, 1.0).maximum


class TestPohl(unittest.TestCase):
    """Tabelle G des Buchs: die grösste Pressung, bezogen auf N/A, bei klaffender Fuge."""

    WERTE = {(0.16, 0.0): 1.96, (0.12, 0.12): 2.48, (0.20, 0.10): 2.99, (0.24, 0.16): 4.18,
             (0.04, 0.04): 1.48, (0.28, 0.0): 3.03, (0.08, 0.16): 2.48, (0.24, 0.24): 5.55}

    def test_tabelle(self):
        for (a, b), w in self.WERTE.items():
            with self.subTest(e_a=a, e_b=b):
                self.assertAlmostEqual(pohl_w(a, b), w, delta=0.006)

    def test_vertauschbar(self):
        """e_a und e_b sind austauschbar."""
        self.assertAlmostEqual(pohl_w(0.20, 0.10), pohl_w(0.10, 0.20), places=9)


class TestGleichgewicht(unittest.TestCase):
    """Die Pressung hält N und beide Momente genau -- im Kern, einachsig und zweiachsig klaffend."""

    FAELLE = [(1000e3, 100e3, 50e3, 2.0, 1.6),     # im Kern
              (1000e3, 450e3, 0.0, 2.0, 1.6),      # klafft in x
              (1000e3, 0.0, 350e3, 2.0, 1.6),      # klafft in y
              (1000e3, 300e3, 200e3, 2.0, 1.6),    # klafft zweiachsig
              (800e3, -500e3, 250e3, 2.4, 1.8),
              (500e3, 380e3, -280e3, 2.0, 2.0)]

    def test_resultierende(self):
        for N, Mx, My, Bx, By in self.FAELLE:
            with self.subTest(N=N, M_x=Mx, M_y=My):
                p = sohlpressung(N, Mx, My, Bx, By)
                F, X, Y = p.ueber(p.sohle)
                self.assertAlmostEqual(F / N, 1.0, places=8)
                self.assertAlmostEqual(X / (N * Bx), Mx / (N * Bx), places=8)
                self.assertAlmostEqual(Y / (N * By), My / (N * By), places=8)
                # Nirgends Zug, und auf dem Rand der gedrückten Fläche null.
                self.assertGreaterEqual(min(p.sigma(x, y) for x, y in p.sohle), 0.0)

    def test_dreieck_wie_im_buch(self):
        """Ausserhalb des Kerns auf einer Achse: q_max = 2·N/(3·b·(l/2 − e))."""
        N, e, l, b = 1900e3, 2.5, 12.0, 1.2
        p = sohlpressung(N, N * e, 0.0, l, b)
        self.assertTrue(p.klafft)
        self.assertAlmostEqual(p.maximum, 2.0 * N / (3.0 * b * (l / 2.0 - e)), delta=1e-6)
        # Die gedrückte Länge ist 3·(l/2 − e).
        self.assertAlmostEqual(p.A_gedrueckt / b, 3.0 * (l / 2.0 - e), places=9)

    def test_ohne_gleichgewicht(self):
        self.assertIsNone(sohlpressung(0.0, 0.0, 0.0, 2.0, 2.0))
        self.assertIsNone(sohlpressung(-10e3, 0.0, 0.0, 2.0, 2.0))
        self.assertIsNone(sohlpressung(100e3, 100e3, 0.0, 2.0, 2.0))

    def test_streifen(self):
        p = sohlpressung(1000e3, 300e3, 0.0, 3.0, 1.0)
        F, X, _ = p.ueber(p.sohle)
        self.assertAlmostEqual(F, 1000e3, delta=1e-3)
        self.assertAlmostEqual(X, 300e3, delta=1e-3)

    def test_jenseits(self):
        """Querkraft und Moment jenseits eines Schnitts, gleichmässig: q·a und q·a²/2."""
        p = sohlpressung(900e3, 0.0, 0.0, 3.0, 2.0)
        q = 900e3 / 6.0
        V, M = p.jenseits(Richtung.X, 0.5, +1)
        self.assertAlmostEqual(V, q * 2.0 * 1.0, delta=1e-6)
        self.assertAlmostEqual(M, q * 2.0 * 1.0 ** 2 / 2.0, delta=1e-6)
        V, M = p.jenseits(Richtung.Y, 0.2, -1)
        self.assertAlmostEqual(V, q * 3.0 * 0.8, delta=1e-6)
        self.assertAlmostEqual(M, q * 3.0 * 0.8 ** 2 / 2.0, delta=1e-6)

    def test_momente_eines_rechtecks(self):
        m = momente(rechteck(0.0, 2.0, 0.0, 3.0))
        self.assertAlmostEqual(m.A, 6.0)
        self.assertAlmostEqual(m.S_x, 6.0)
        self.assertAlmostEqual(m.S_y, 9.0)
        self.assertAlmostEqual(m.I_xx, 3.0 * 8.0 / 3.0)
        self.assertAlmostEqual(m.I_yy, 2.0 * 27.0 / 3.0)
        self.assertAlmostEqual(m.I_xy, 4.0 / 2.0 * 9.0 / 2.0)


class TestAusmitte(unittest.TestCase):
    """Kippen (SIA 267:2013, (38), (39)), Kern und wirksame Breite an ihren Grenzen."""

    def test_kippen_an_der_grenze(self):
        self.assertAlmostEqual(bezogene_ausmitte(1.0, 3.0), KIPPGRENZE)
        # Auf der Ellipse (39): (e_x/B_x)² + (e_y/B_y)² = 1/9.
        w = math.radians(30.0)
        e_x, e_y = 2.0 * math.cos(w) / 3.0, 1.5 * math.sin(w) / 3.0
        self.assertAlmostEqual(bezogene_ausmitte(e_x, 2.0, e_y, 1.5), 1.0 / 3.0)

    def test_kern_an_der_grenze(self):
        self.assertAlmostEqual(kernausmitte(0.5, 3.0), KERN)
        self.assertAlmostEqual(kernausmitte(0.2, 2.4, 0.1, 1.2), 1.0 / 6.0)

    def test_kern_ist_die_grenze_der_klaffenden_fuge(self):
        """Auf dem Rand des Kerns ist die kleinste Pressung null, gerade nicht negativ."""
        p = sohlpressung(1000e3, 1000e3 * 0.2, 1000e3 * 0.1, 2.4, 1.2)
        self.assertAlmostEqual(p.minimum / p.maximum, 0.0, places=9)
        self.assertFalse(p.klafft)

    def test_wirksame_breite(self):
        self.assertAlmostEqual(wirksame_breite(3.0, -0.3), 2.4)
        self.assertEqual(wirksame_breite(3.0, 2.0), 0.0)


class TestGeometrie(unittest.TestCase):
    """Volumen und Querschnitte der vier Formen, gegen eine Rechnung von Hand oder numerisch."""

    def test_quader(self):
        g = Geometrie(Form.QUADER, 2.0, 1.5, 0.6, 0.4, 0.3)
        self.assertAlmostEqual(g.volumen, 1.8)
        self.assertAlmostEqual(g.auflastvolumen(0.5), 0.5 * (3.0 - 0.12))
        q = g.querschnitt(Richtung.X, 0.2)
        self.assertAlmostEqual(q.flaeche, 1.5 * 0.6)
        self.assertEqual(q.rechteck, 1.5)

    def test_trog(self):
        g = Geometrie(Form.TROG, 2.0, 1.5, 0.6, 0.4, 0.4, alpha=math.radians(60.0))
        u = 0.6 / math.tan(math.radians(60.0))
        self.assertAlmostEqual(g.u, u)
        # Der Stumpf: unten 2.0 × 1.5, oben um 2u breiter.
        a, b = 2.0, 1.5
        oben = (a + 2 * u) * (b + 2 * u)
        mitte = (a + u) * (b + u)
        self.assertAlmostEqual(g.volumen, 0.6 / 6.0 * (a * b + 4 * mitte + oben))
        q = g.querschnitt(Richtung.X, 0.2)
        self.assertAlmostEqual(q.breite(q.hoehe), 1.5 + 2 * u)
        self.assertAlmostEqual(q.flaeche, 0.6 * (1.5 + u))

    def test_anzug_volumen(self):
        g = Geometrie(Form.ANZUG, 2.4, 1.8, 0.8, 0.4, 0.3, h_R=0.3, a_A=0.05)
        numerisch = _numerisch(g.hoehe, -1.2, 1.2, -0.9, 0.9)
        self.assertAlmostEqual(g.volumen, numerisch, delta=2e-4)
        # Die Auflast füllt bis zur Höhe an der Stütze auf.
        self.assertAlmostEqual(g.auflastvolumen(0.0), 2.4 * 1.8 * 0.8 - g.volumen, delta=1e-12)

    def test_anzug_querschnitt(self):
        """Die Fläche eines Schnitts ist das Integral der Höhe längs des Schnitts."""
        g = Geometrie(Form.ANZUG, 2.4, 1.8, 0.8, 0.4, 0.3, h_R=0.3, a_A=0.05)
        for r, s in ((Richtung.X, 0.2), (Richtung.X, 0.6), (Richtung.Y, 0.15), (Richtung.Y, 0.5)):
            with self.subTest(r=r, s=s):
                q = g.querschnitt(r, s)
                b = g.B(r.gegenrichtung)
                n = 4000
                integral = sum(g.hoehe(s, -b / 2 + (i + 0.5) * b / n) if r is Richtung.X
                               else g.hoehe(-b / 2 + (i + 0.5) * b / n, s) for i in range(n)) * b / n
                self.assertAlmostEqual(q.flaeche, integral, delta=1e-5)
                self.assertAlmostEqual(g.mittlere_hoehe(r, s) * b, integral, delta=1e-5)

    def test_vertiefung(self):
        g = Geometrie(Form.VERTIEFUNG, 2.0, 2.0, 0.8, 0.4, 0.4, alpha=math.radians(45.0), h_P=0.3)
        u = 0.5
        self.assertAlmostEqual(g.u, u)
        stumpf = 0.5 / 6.0 * (4.0 + 4 * 2.5 ** 2 + 3.0 ** 2)
        self.assertAlmostEqual(g.volumen, stumpf + 3.0 ** 2 * 0.3)
        q = g.querschnitt(Richtung.Y, 0.2)
        self.assertEqual(len(q.punkte), 3)
        self.assertAlmostEqual(q.flaeche, 0.5 * (2.0 + 3.0) / 2.0 + 0.3 * 3.0)

    def test_streifen_mit_platte_auf_einer_seite(self):
        g = Geometrie(Form.VERTIEFUNG, 1.2, 1.0, 0.7, 0.3, 1.0, streifen=True,
                      alpha=math.radians(45.0), h_P=0.25, platte_minus=False)
        u = 0.45
        self.assertAlmostEqual(g.volumen, 0.45 * (1.2 + u / 2.0) + (1.2 + u) * 0.25)
        self.assertAlmostEqual(g.breite_oben(Richtung.X), 1.2 + u)

    def test_spannungsblock(self):
        """Im Rechteck reicht der Block A/b tief, sein Schwerpunkt liegt in der Mitte."""
        q = Querschnittsform(((0.0, 2.0), (0.5, 2.0)))
        a, tiefe = q.block(0.1, von_oben=True)
        self.assertAlmostEqual(a, 0.05, places=9)
        self.assertAlmostEqual(tiefe, 0.025, places=9)
        # Im Trapez, oben breiter: weniger tief als im Rechteck der unteren Breite.
        t = Querschnittsform(((0.0, 2.0), (0.5, 3.0)))
        a_t, _ = t.block(0.1, von_oben=True)
        self.assertLess(a_t, 0.05)
        self.assertAlmostEqual(t.integral(0, 0.5 - a_t, 0.5), 0.1, places=9)
        self.assertIsNone(q.block(1.01, von_oben=True))

    def test_traegheit(self):
        q = Querschnittsform(((0.0, 1.0), (0.6, 1.0)))
        self.assertAlmostEqual(q.traegheit, 0.6 ** 3 / 12.0)
        self.assertAlmostEqual(q.schwerpunkt, 0.3)


if __name__ == "__main__":
    unittest.main()
