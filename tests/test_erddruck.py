"""
Der Erddruck auf eine Wand (opencivil.geotechnik.erddruck, opencivil.erddruck).

Die Beiwerte nach Coulomb gegen Tabelle 10.6 und die Beispiele des Buches
(Kap. 14.5, 17.14, 17.16, 17.17), die Neigung der Gleitfläche gegen eigene
Kontrollwerte und gegen den Beiwert, den derselbe Keil gibt; der
Ruhedruckbeiwert gegen SIA 261:2020, Gl. (5). Dann die Wand: Verlauf und
Resultierende gegen Formeln von Hand, die Zugzone in beiden Stellungen,
undrainiert, erhöht aktiv als Mittel, Wasser, Bemessung, Gleitkeil, die
Grenzen mit ihren Meldungen und die Herleitung.
"""

import math
import unittest
from dataclasses import replace

from opencivil.bericht.konsole import protokoll_zeilen
from opencivil.core.protokoll import HinweisBlock, Protokoll, StillesProtokoll, TabellenBlock
from opencivil.erddruck import herleitung
from opencivil.erddruck.wand import (
    Befund, Erddruckart, Schicht, Wand, Wandreibung, Zugzone, rechne, spannungen,
)
from opencivil.geotechnik import erddruck as regeln
from opencivil.geotechnik.verhalten import Verhalten

r = math.radians

#: Tabelle 10.6 des Buches: φ' → K_a (δ = 0), K_ah (δ = 1/2, 2/3, 1 · φ'), K_p (δ = 0),
#: K_ph nach Coulomb (δ = −1/3, −1/2, −2/3 · φ').
TABELLE_10_6 = {
    15.0: (0.59, (0.54, 0.52, 0.50), 1.70, (1.89, 1.99, 2.10)),
    17.5: (0.54, (0.49, 0.47, 0.45), 1.86, (2.10, 2.27, 2.42)),
    20.0: (0.49, (0.44, 0.43, 0.40), 2.04, (2.40, 2.60, 2.81)),
    22.5: (0.45, (0.40, 0.38, 0.36), 2.24, (2.72, 2.95, 3.30)),
    25.0: (0.41, (0.36, 0.35, 0.32), 2.46, (3.09, 3.46, 3.91)),
    27.5: (0.37, (0.32, 0.31, 0.29), 2.72, (3.54, 4.06, 4.70)),
    30.0: (0.33, (0.29, 0.28, 0.26), 3.00, (4.08, 4.81, 5.74)),
    32.5: (0.30, (0.26, 0.25, 0.23), 3.32, (4.74, 5.76, 7.15)),
    35.0: (0.27, (0.24, 0.22, 0.21), 3.69, (5.56, 7.02, 9.15)),
    37.5: (0.24, (0.21, 0.20, 0.18), 4.11, (6.60, 8.71, 12.1)),
    40.0: (0.22, (0.19, 0.18, 0.16), 4.60, (7.93, 11.1, 16.7)),
    45.0: (0.17, (0.15, 0.14, 0.13), 5.83, (12.0, 19.8, 39.9)),
}

#: Wo Tabelle 10.6 von Coulomb um gut 1 % abweicht: (φ', Anteil) → was Coulomb gibt.
#: Die Nachbarn der Zeile passen auf ±0.01; die beiden Werte sind im Buch zu klein.
ABWEICHUNGEN = {(17.5, 1.0 / 3.0): 2.127, (22.5, 0.5): 2.989}

#: Eigene Kontrollwerte von ϑ in Grad: (φ', δ, α, β) → ϑ_a, dann ϑ_p.
THETA_AKTIV = {(30, 0, 0, 0): 60.00, (30, 20, 0, 0): 55.98, (33, 22, 6, 13): 52.75,
               (35, 0, 10, 15): 54.94, (30, 20, -10, 10): 55.73, (25, 16, 5, -10): 53.77}
THETA_PASSIV = {(30, 0, 0, 0): 30.00, (30, -15, 0, 0): 20.65, (22, -11, -8, 20): 43.60}


def sand(dicke=20.0, phi=32.5, gamma=20.0, gamma_g=20.4, name="Sand", c=0.0):
    return Schicht(name, dicke, gamma, gamma_g, phi_k=phi, c_k=c)


def e_h(befund: Befund, z: float, unten: bool = True) -> float:
    """e_h mit der veränderlichen Auflast in der Tiefe z -- an einer Grenze die Strecke darunter oder darüber."""
    for s in befund.strecken:
        if ((s.oben - 1e-9 <= z < s.unten - 1e-9) if unten
                else (s.oben + 1e-9 < z <= s.unten + 1e-9)):
            t = (z - s.oben) / (s.unten - s.oben)
            oben, unten_ = s.e_h[0] + s.e_h_q[0], s.e_h[1] + s.e_h_q[1]
            return oben + t * (unten_ - oben)
    s = befund.strecken[-1]
    return s.e_h[1] + s.e_h_q[1]


def wert_bei(befund: Befund, z: float, feld: str) -> float:
    """Ein Wert einer Strecke in der Tiefe z, linear dazwischen -- die Strecke darunter."""
    for s in befund.strecken:
        if s.oben <= z < s.unten or s is befund.strecken[-1]:
            a, b = getattr(s, feld)
            return a + (b - a) * (z - s.oben) / (s.unten - s.oben)
    raise ValueError(z)


class TestCoulomb(unittest.TestCase):
    """Die Beiwerte gegen das Buch."""

    def test_tabelle_10_6(self):
        """Coulomb gibt Tabelle 10.6 auf ±0.01, über 10 auf 1 % -- ausser zwei Stellen."""
        for phi, (k_a, k_ah, k_p, k_ph) in TABELLE_10_6.items():
            p = r(phi)
            werte = [(regeln.aktiv(p, 0.0, 0.0, 0.0), k_a, None)]
            for anteil, soll in zip((0.5, 2.0 / 3.0, 1.0), k_ah):
                d = anteil * p
                werte.append((regeln.Beiwert(regeln.aktiv(p, d, 0.0, 0.0), d, 0.0).h, soll, None))
            werte.append((regeln.passiv(p, 0.0, 0.0, 0.0), k_p, None))
            for anteil, soll in zip((1.0 / 3.0, 0.5, 2.0 / 3.0), k_ph):
                d = -anteil * p
                werte.append((regeln.Beiwert(regeln.passiv(p, d, 0.0, 0.0), d, 0.0).h, soll,
                               ABWEICHUNGEN.get((phi, anteil))))
            for ist, soll, coulomb in werte:
                with self.subTest(phi=phi, soll=soll):
                    if coulomb is not None:
                        self.assertAlmostEqual(ist, coulomb, delta=0.001)
                        self.assertAlmostEqual(ist, soll, delta=0.04)
                    elif soll < 10.0:
                        self.assertAlmostEqual(ist, soll, delta=0.01)
                    else:
                        self.assertAlmostEqual(ist / soll, 1.0, delta=0.01)

    def test_rankine(self):
        """α = β = δ = 0: K_a = tan²(45° − φ/2), K_p = tan²(45° + φ/2)."""
        self.assertAlmostEqual(regeln.aktiv(r(30), 0, 0, 0), 1.0 / 3.0, places=12)
        self.assertAlmostEqual(regeln.passiv(r(30), 0, 0, 0), 3.0, places=12)

    def test_gabionen_17_14(self):
        """Kap. 17.14: φ' = 36°, δ_a = 24°: K_a = 0.235, K_ah = 0.215, K_av = 0.096."""
        k = regeln.Beiwert(regeln.aktiv(r(36), r(24), 0.0, 0.0), r(24), 0.0)
        self.assertAlmostEqual(k.K, 0.235, delta=0.0005)
        self.assertAlmostEqual(k.h, 0.215, delta=0.0005)
        self.assertAlmostEqual(k.v, 0.096, delta=0.0005)

    def test_wand_17_16(self):
        """Kap. 17.16: φ' = 32.5°: K_ah = 0.25, K_ph = 1.6 · 3.60, K_p = 1.5 · 2.21."""
        phi = r(32.5)
        d = regeln.delta_aktiv(phi)
        self.assertAlmostEqual(regeln.Beiwert(regeln.aktiv(phi, d, 0, 0), d, 0).h, 0.25,
                               delta=0.005)
        d = regeln.delta_passiv(phi)
        self.assertAlmostEqual(regeln.Beiwert(regeln.passiv(phi, d, 0, 0), d, 0).h, 1.6 * 3.60,
                               delta=0.01)
        self.assertAlmostEqual(regeln.passiv(phi, 0, 0, 0), 1.5 * 2.21, delta=0.01)

    def test_keil_14_5(self):
        """Kap. 14.5: ϑ_a = 52.75°; K_p = 5.06, mit β = 0 2.57, 2 · c' · √K_p = 45.0 und 32.1."""
        theta = regeln.gleitwinkel(r(33), r(22), r(6), r(13), aktiv=True)
        self.assertAlmostEqual(math.degrees(theta), 52.75, delta=0.005)
        k_p = regeln.passiv(r(22), r(-11), r(-8), r(20))
        self.assertAlmostEqual(k_p, 5.06, delta=0.005)
        k_p_eben = regeln.passiv(r(22), r(-11), r(-8), 0.0)
        self.assertAlmostEqual(k_p_eben, 2.57, delta=0.005)
        self.assertAlmostEqual(regeln.kohaesionsglied(10.0, k_p), 45.0, delta=0.05)
        self.assertAlmostEqual(regeln.kohaesionsglied(10.0, k_p_eben), 32.1, delta=0.05)

    def test_gleitwinkel(self):
        """ϑ gegen eigene Kontrollwerte, und der Keil unter ϑ gibt genau den Beiwert der Formel."""
        for faelle, aktiv, formel in ((THETA_AKTIV, True, regeln.aktiv),
                                      (THETA_PASSIV, False, regeln.passiv)):
            for (phi, delta, alpha, beta), soll in faelle.items():
                with self.subTest(phi=phi, delta=delta, alpha=alpha, beta=beta):
                    winkel = r(phi), r(delta), r(alpha), r(beta)
                    theta = regeln.gleitwinkel(*winkel, aktiv=aktiv)
                    self.assertAlmostEqual(math.degrees(theta), soll, delta=0.005)
                    keil = regeln.keilkraft(*winkel, theta, aktiv=aktiv)
                    self.assertAlmostEqual(2.0 * keil, formel(*winkel), places=9)

    def test_gleitwinkel_undrainiert(self):
        """Ohne Reibung zählt die Kohäsion: ϑ = 45° − α/2, aktiv wie passiv."""
        for alpha in (0.0, 10.0, -10.0):
            for aktiv in (True, False):
                theta = regeln.gleitwinkel(0.0, 0.0, r(alpha), 0.0, aktiv=aktiv)
                self.assertAlmostEqual(math.degrees(theta), 45.0 - alpha / 2.0, delta=1e-5)

    def test_auflastfaktor(self):
        """Die Auflast am Keil: q · d gibt unter demselben ϑ q · H · K / (1 − tan α · tan β)."""
        phi, delta, alpha, beta = r(30), r(20), r(10), r(15)
        theta = regeln.gleitwinkel(phi, delta, alpha, beta, aktiv=True)
        d = (1.0 - math.tan(theta) * math.tan(alpha)) / (math.tan(theta) - math.tan(beta))
        e_q = d * math.sin(theta - phi) / math.cos(theta - phi - delta + alpha)
        k = regeln.aktiv(phi, delta, alpha, beta)
        self.assertAlmostEqual(e_q / k, regeln.auflastfaktor(alpha, beta), places=9)
        self.assertEqual(regeln.auflastfaktor(0.0, beta), 1.0)
        self.assertEqual(regeln.auflastfaktor(alpha, 0.0), 1.0)

    def test_ruhedruck(self):
        """SIA 261:2020, Gl. (5): K_0(30°, β = 20°) = 0.7141; waagrecht 1 − sin φ'."""
        self.assertAlmostEqual(regeln.ruhe(r(30), r(20)), 0.7141, delta=0.0001)
        self.assertAlmostEqual(regeln.ruhe(r(30), 0.0), 0.5, places=12)

    def test_grenzen(self):
        """β > φ' aktiv, |δ_p| > φ'/2 und β < −φ' passiv, β > φ' Ruhedruck: je ein Satz."""
        self.assertIsNone(regeln.grenze_aktiv(r(30), r(20), 0.0, r(30)))
        self.assertIn("β ≤ φ'_k", regeln.grenze_aktiv(r(30), r(20), 0.0, r(31)))
        self.assertIsNone(regeln.grenze_passiv(r(30), r(-15), 0.0, 0.0))
        self.assertIn("φ'_k / 2", regeln.grenze_passiv(r(30), r(-16), 0.0, 0.0))
        self.assertIn("β ≥ −φ'_k", regeln.grenze_passiv(r(30), r(-15), 0.0, r(-31)))
        self.assertIsNone(regeln.grenze_ruhe(r(30), r(30)))
        self.assertIn("β ≤ φ'_k", regeln.grenze_ruhe(r(30), r(31)))
        self.assertIn("α + β", regeln.grenze_wand(r(50), r(45)))

    def test_caquot_kerisel(self):
        """Tabelle 10.6 nach Caquot-Kérisel: an den Zeilen abgelesen, dazwischen linear."""
        self.assertEqual(regeln.caquot_kerisel(30.0, 0.5), 4.63)
        self.assertEqual(regeln.caquot_kerisel(45.0, 1.0), 24.2)
        self.assertAlmostEqual(regeln.caquot_kerisel(31.25, 2.0 / 3.0), (5.18 + 6.23) / 2.0)
        self.assertIsNone(regeln.caquot_kerisel(14.0, 0.5))
        self.assertIsNone(regeln.caquot_kerisel(30.0, 0.4))


class TestWand(unittest.TestCase):
    """Die Wand gerechnet: Verlauf, Resultierende, Zugzone, Wasser, Bemessung."""

    def test_gabionen_17_14(self):
        """Kap. 17.14: H = 2.4 m, γ = 22 kN/m³: E_a = 14.9 kN/m, unter δ = 24°, auf H/3."""
        b = rechne(Wand(2.4, (Schicht("Kies", 3.0, 22.0, 22.0, phi_k=36.0),)))
        e = b.charakteristisch.boden
        self.assertAlmostEqual(math.hypot(e.h, e.v), 14.9, delta=0.05)
        self.assertAlmostEqual(math.degrees(math.atan2(e.v, e.h)), 24.0, places=9)
        self.assertAlmostEqual(e.z_h, 1.6, places=9)

    def test_wand_17_16(self):
        """Kap. 17.16: e_a in 3.2 m Tiefe 16.0 kN/m² -- das Buch mit K_ah = 0.25."""
        b = rechne(Wand(3.2, (sand(),)))
        self.assertAlmostEqual(e_h(b, 3.2), 16.0, delta=0.05)

    def test_wand_17_17(self):
        """Kap. 17.17, Bild 17.23 a: mit Auflast und Wasser; das Buch rechnet mit K_ah = 0.25."""
        b = rechne(Wand(7.8, (sand(),), q_staendig=15.0, grundwasser=2.4))
        for z, soll in ((0.0, 3.75), (2.4, 15.75), (4.0, 19.91), (5.503, 23.82), (7.8, 29.79)):
            with self.subTest(z=z):
                self.assertAlmostEqual(e_h(b, z) / soll, 1.0, delta=0.005)
        self.assertAlmostEqual(wert_bei(b, 7.8, "w"), 10.0 * (7.8 - 2.4), places=9)

    def test_resultierende_von_hand(self):
        """Ohne Kohäsion: E_h = (½ · γ · H² + q · H · f_q) · K_ah, und wo sie angreift."""
        wand = Wand(5.0, (sand(phi=30.0),), alpha=8.0, beta=12.0, q_staendig=10.0,
                    q_veraenderlich=5.0)
        b = rechne(wand)
        sw = b.schichten[0]
        k, f = sw.aktiv.h, sw.auflastfaktor
        e_gamma, e_q = 0.5 * 20.0 * 25.0 * k, 10.0 * 5.0 * f * k
        self.assertAlmostEqual(b.charakteristisch.boden.h, e_gamma + e_q, places=9)
        self.assertAlmostEqual(b.charakteristisch.auflast.h, 5.0 * 5.0 * f * k, places=9)
        self.assertAlmostEqual(b.charakteristisch.boden.z_h,
                               (e_gamma * 5.0 * 2.0 / 3.0 + e_q * 2.5) / (e_gamma + e_q), places=9)
        self.assertAlmostEqual(b.charakteristisch.boden.v / b.charakteristisch.boden.h,
                               sw.aktiv.neigung, places=12)

    def test_verlauf_von_hand(self):
        """Zwei Schichten mit Kohäsion und Wasser: der Verlauf an beliebigen Stellen wie von Hand."""
        oben, unten = sand(3.0, 25.0, 19.0, 20.0, "Lehm", c=8.0), sand(10.0, 34.0, 21.0, 22.0, "Kies")
        wand = Wand(7.0, (oben, unten), q_staendig=4.0, q_veraenderlich=6.0, grundwasser=2.0)
        b = rechne(wand)
        for z in (0.3, 1.1, 1.9, 2.6, 3.4, 5.0, 6.9):
            sigma_v, u, sigma = spannungen(wand, z)
            sw = b.schichten[0 if z < 3.0 else 1]
            k = sw.aktiv.h
            rechnerisch = k * (sigma + 10.0) - regeln.kohaesionsglied(sw.schicht.c, k)
            soll = max(rechnerisch, 5.0) if sw.schicht.c > 0 else rechnerisch
            with self.subTest(z=z):
                self.assertAlmostEqual(e_h(b, z), soll, places=9)
                self.assertAlmostEqual(wert_bei(b, z, "w"), 10.0 * max(0.0, z - 2.0), places=9)
                self.assertAlmostEqual(sigma_v - u, sigma, places=12)

    def test_gleichgewicht(self):
        """Die Resultierenden sind die Integrale des Verlaufs, auch mit Sprüngen und Zugzone."""
        lehm = sand(3.0, 25.0, 19.0, 20.0, "Lehm", c=12.0)
        ton = Schicht("Ton", 2.0, 19.0, 19.5, verhalten=Verhalten.UNDRAINIERT, s_u=25.0)
        kies = sand(10.0, 36.0, 21.0, 22.0, "Kies")
        for art in Erddruckart:
            for zugzone in Zugzone:
                wand = Wand(8.0, (lehm, ton, kies), art=art, zugzone=zugzone, q_staendig=5.0,
                            q_veraenderlich=8.0, grundwasser=2.5, alpha=4.0)
                b = rechne(wand)
                with self.subTest(art=art, zugzone=zugzone):
                    self.assertTrue(b.gerechnet, [m.text for m in b.meldungen])
                    n = 4000
                    for feld, r_ in (("e_h", b.charakteristisch.boden),
                                     ("e_h_q", b.charakteristisch.auflast),
                                     ("w", b.charakteristisch.wasser)):
                        kraft = moment = 0.0
                        for s in b.strecken:
                            a, c = getattr(s, feld)
                            for i in range(n):
                                z = s.oben + (i + 0.5) * s.laenge / n
                                e = a + (c - a) * (i + 0.5) / n
                                kraft += e * s.laenge / n
                                moment += e * z * s.laenge / n
                        self.assertAlmostEqual(r_.h, kraft, delta=1e-6 * max(1.0, abs(kraft)))
                        if abs(kraft) > 1e-9:
                            self.assertAlmostEqual(r_.z_h, moment / kraft, delta=1e-5)

    def test_zugzone_mindestdruck(self):
        """Mit Kohäsion mindestens 5 kN/m², bis der Rechenwert sie übersteigt -- ohne Sprung."""
        lehm = sand(10.0, 25.0, 20.0, 20.0, "Lehm", c=10.0)
        b = rechne(Wand(6.0, (lehm,)))
        k = b.schichten[0].aktiv.h
        z_5 = (5.0 + 2.0 * 10.0 * math.sqrt(k)) / (k * 20.0)
        self.assertTrue(any(abs(s.unten - z_5) < 1e-9 for s in b.strecken))
        self.assertAlmostEqual(e_h(b, 0.0), 5.0)
        self.assertAlmostEqual(e_h(b, z_5, unten=False), 5.0, places=9)
        self.assertAlmostEqual(e_h(b, z_5), 5.0, places=9)
        self.assertAlmostEqual(e_h(b, 6.0), k * 120.0 - 2.0 * 10.0 * math.sqrt(k), places=9)

    def test_zugzone_ohne_kohaesion(self):
        """c' = 0 bis z_0 = 2 · c' / (γ · √K_ah): darüber K_ah · σ'_v, dort ein Sprung auf null."""
        lehm = sand(10.0, 25.0, 20.0, 20.0, "Lehm", c=10.0)
        b = rechne(Wand(6.0, (lehm,), zugzone=Zugzone.OHNE_KOHAESION))
        k = b.schichten[0].aktiv.h
        z_0 = 2.0 * 10.0 / (20.0 * math.sqrt(k))
        self.assertAlmostEqual(e_h(b, z_0, unten=False), k * 20.0 * z_0, places=9)
        self.assertAlmostEqual(e_h(b, z_0), 0.0, places=9)
        self.assertAlmostEqual(e_h(b, 1.0), k * 20.0, places=9)
        self.assertAlmostEqual(e_h(b, 6.0), k * 120.0 - 2.0 * 10.0 * math.sqrt(k), places=9)

    def test_undrainiert(self):
        """Undrainiert: K_h = 1, c = s_u, totale Spannung, kein eigener Wasserdruck."""
        ton = Schicht("Ton", 8.0, 19.0, 20.0, verhalten=Verhalten.UNDRAINIERT, s_u=20.0)
        b = rechne(Wand(6.0, (ton,), grundwasser=2.0))
        self.assertEqual(b.schichten[0].aktiv.h, 1.0)
        self.assertAlmostEqual(e_h(b, 6.0), 19.0 * 2.0 + 20.0 * 4.0 - 40.0, places=9)
        self.assertAlmostEqual(e_h(b, 1.0), 5.0, places=9)
        self.assertEqual(b.charakteristisch.wasser.h, 0.0)
        b = rechne(Wand(6.0, (ton,), art=Erddruckart.PASSIV))
        self.assertAlmostEqual(e_h(b, 6.0), 19.0 * 6.0 + 40.0, places=9)
        self.assertAlmostEqual(b.gleitkeil.ecken[-1][0], 6.0, places=5)

    def test_erhoeht_ist_mittel(self):
        """Erhöht aktiv mit μ = 0.5: je Komponente das Mittel aus aktivem Erddruck und Ruhedruck."""
        schichten = (sand(4.0, 28.0, 19.0, 20.0, "Lehm", c=5.0), sand(10.0, 34.0))
        gemeinsam = dict(q_staendig=10.0, grundwasser=3.0, beta=5.0, alpha=3.0)
        aktiv = rechne(Wand(7.0, schichten, **gemeinsam))
        ruhe = rechne(Wand(7.0, schichten, art=Erddruckart.RUHE, **gemeinsam))
        erhoeht = rechne(Wand(7.0, schichten, art=Erddruckart.ERHOEHT, **gemeinsam))
        for z in (0.5, 2.0, 3.5, 4.5, 6.9):
            for feld in ("e_h", "e_v"):
                with self.subTest(z=z, feld=feld):
                    mittel = 0.5 * (wert_bei(aktiv, z, feld) + wert_bei(ruhe, z, feld))
                    self.assertAlmostEqual(wert_bei(erhoeht, z, feld), mittel, places=9)
        for feld in ("h", "v"):
            mittel = 0.5 * (getattr(aktiv.charakteristisch.boden, feld)
                            + getattr(ruhe.charakteristisch.boden, feld))
            self.assertAlmostEqual(getattr(erhoeht.charakteristisch.boden, feld), mittel,
                                   places=9)
        self.assertTrue(erhoeht.gleitkeil.gestrichelt)
        self.assertIsNone(ruhe.gleitkeil)

    def test_ruhedruck_parallel_zum_gelaende(self):
        """Der Ruhedruck an einer rauen lotrechten Wand wirkt unter β; an einer glatten waagrecht."""
        rau = rechne(Wand(4.0, (sand(phi=30.0),), art=Erddruckart.RUHE, beta=20.0))
        e = rau.charakteristisch.boden
        self.assertAlmostEqual(math.degrees(math.atan2(e.v, e.h)), 20.0, places=9)
        self.assertAlmostEqual(e.h, 0.5 * 20.0 * 16.0 * 0.5 * (1.0 + math.sin(r(20))),
                               places=9)
        glatt = rechne(Wand(4.0, (sand(phi=30.0),), art=Erddruckart.RUHE, beta=20.0,
                            wandreibung=Wandreibung.GLATT))
        self.assertEqual(glatt.charakteristisch.boden.v, 0.0)

    def test_wasser(self):
        """W = ½ · γ_w · (H − t_w)², auf zwei Dritteln unter dem Spiegel; lotrecht −tan α."""
        b = rechne(Wand(6.0, (sand(),), grundwasser=2.0, alpha=10.0))
        w = b.charakteristisch.wasser
        self.assertAlmostEqual(w.h, 0.5 * 10.0 * 16.0, places=9)
        self.assertAlmostEqual(w.z_h, 2.0 + 4.0 * 2.0 / 3.0, places=9)
        self.assertAlmostEqual(w.v, -math.tan(r(10)) * w.h, places=9)

    def test_bemessung(self):
        """Erddruck mit γ_G,Q = 1.35, Wasser mit γ_W = 1.20; Erdwiderstand durch γ_M = 1.4."""
        b = rechne(Wand(5.0, (sand(),), q_veraenderlich=10.0, grundwasser=1.0))
        k, d = b.charakteristisch, b.bemessung
        self.assertAlmostEqual(d.boden.h, 1.35 * k.boden.h, places=9)
        self.assertAlmostEqual(d.auflast.v, 1.35 * k.auflast.v, places=9)
        self.assertAlmostEqual(d.wasser.h, 1.20 * k.wasser.h, places=9)
        self.assertEqual(d.boden.z_h, k.boden.z_h)
        b = rechne(Wand(3.0, (sand(),), art=Erddruckart.PASSIV, q_veraenderlich=10.0))
        self.assertAlmostEqual(b.bemessung.boden.h, b.charakteristisch.boden.h / 1.4, places=9)
        self.assertIsNone(b.bemessung.auflast)
        self.assertLess(b.charakteristisch.boden.v, 0.0)

    def test_gleitkeil(self):
        """Der Keil: je Schicht unter ihrem ϑ, die oberste bis zum Gelände."""
        b = rechne(Wand(6.0, (Schicht("Sand", 8.0, 20.0, 20.0, phi_k=30.0),),
                        wandreibung=Wandreibung.GLATT))
        ecken = b.gleitkeil.ecken
        self.assertEqual(ecken[:2], ((0.0, 0.0), (0.0, 6.0)))
        self.assertAlmostEqual(ecken[2][0], 6.0 / math.tan(r(60)), places=5)
        self.assertAlmostEqual(ecken[2][1], 0.0, places=9)
        b = rechne(Wand(6.0, (sand(2.0, 25.0, name="Lehm"), sand(10.0, 35.0, name="Kies")),
                        beta=15.0, alpha=5.0))
        ecken = b.gleitkeil.ecken
        self.assertEqual(len(ecken), 4)
        self.assertAlmostEqual(ecken[1][0], -6.0 * math.tan(r(5)), places=12)
        self.assertAlmostEqual(ecken[2][1], 2.0, places=9)
        x, z = ecken[3]
        self.assertAlmostEqual(z, -x * math.tan(r(15)), places=9)
        unten = math.degrees(math.atan2(ecken[1][1] - ecken[2][1], ecken[2][0] - ecken[1][0]))
        self.assertAlmostEqual(unten, b.schichten[1].gleitwinkel, places=9)


class TestPruefen(unittest.TestCase):
    """Was nicht stimmt, hält rot an; was fehlt, grau."""

    def meldungen(self, wand):
        b = rechne(wand)
        self.assertFalse(b.gerechnet)
        return b.meldungen

    def test_grenzen_nach_coulomb(self):
        m = self.meldungen(Wand(4.0, (sand(phi=30.0),), beta=31.0))
        self.assertTrue(m[0].fehler)
        self.assertIn("β ≤ φ'_k", m[0].text)
        self.assertEqual(m[0].elemente, ("Sand",))
        m = self.meldungen(Wand(4.0, (sand(phi=30.0),), art=Erddruckart.RUHE, beta=31.0))
        self.assertIn("4.3.2.4", m[0].text)
        self.assertTrue(rechne(Wand(4.0, (sand(phi=30.0),), art=Erddruckart.PASSIV,
                                    beta=31.0)).gerechnet)

    def test_undrainiert_nur_waagrecht(self):
        ton = Schicht("Ton", 8.0, 19.0, 19.0, verhalten=Verhalten.UNDRAINIERT, s_u=20.0)
        m = self.meldungen(Wand(4.0, (ton,), beta=-5.0))
        self.assertTrue(m[0].fehler)
        self.assertIn("9.3.6", m[0].text)

    def test_was_fehlt(self):
        m = self.meldungen(Wand(4.0, ()))
        self.assertTrue(m[0].unfertig and not m[0].fehler)
        m = self.meldungen(Wand(4.0, (sand(3.0),)))
        self.assertTrue(m[0].unfertig)
        self.assertIn("3 m", m[0].text)

    def test_ein_boden_der_nicht_traegt(self):
        """
        Drainiert ohne Reibung: rot wie bei Grundbruch und Pfahl -- zu ändern
        ist der Boden oder das Verhalten --, und der Satz nennt den Boden.
        """
        m = self.meldungen(Wand(4.0, (replace(sand(phi=0.0), boden="Lehm"),)))
        self.assertTrue(m[0].fehler)
        self.assertIn("«Lehm»", m[0].text)
        self.assertEqual(m[0].elemente, ("Sand",))

    def test_falsche_zahlen(self):
        for wand in (Wand(0.0, (sand(),)), Wand(4.0, (sand(),), q_staendig=-1.0),
                     Wand(4.0, (sand(),), mu=1.5), Wand(4.0, (sand(),), grundwasser=-1.0),
                     Wand(4.0, (sand(gamma_g=9.0),), grundwasser=1.0),
                     Wand(4.0, (sand(),), alpha=60.0, beta=31.0)):
            with self.subTest(wand=wand):
                self.assertTrue(any(m.fehler for m in self.meldungen(wand)))

    def test_hinweis_steiles_gelaende(self):
        """β > φ'/2 beim aktiven Erddruck: ein Hinweis auf SIA 267:2013, 12.4.3.3, der nicht anhält."""
        b = rechne(Wand(4.0, (sand(phi=30.0),), beta=20.0))
        self.assertTrue(b.gerechnet)
        self.assertIn("12.4.3.3", b.meldungen[0].text)
        self.assertFalse(b.meldungen[0].fehler)


class TestHerleitung(unittest.TestCase):
    """Die Herleitung schreibt sich für jede Art, auch für eine Wand, die nicht rechnet."""

    def schreiben(self, wand):
        p = Protokoll()
        herleitung.schreiben(p, rechne(wand), "k1")
        return p

    def test_jede_art(self):
        schichten = (sand(3.0, 25.0, 19.0, 20.0, "Lehm", c=8.0),
                     Schicht("Ton", 2.0, 19.0, 19.5, verhalten=Verhalten.UNDRAINIERT, s_u=25.0),
                     sand(10.0, 36.0))
        for art in Erddruckart:
            with self.subTest(art=art):
                p = self.schreiben(Wand(8.0, schichten, art=art, q_veraenderlich=5.0,
                                        grundwasser=2.0))
                text = "\n".join(protokoll_zeilen(p))
                self.assertIn("Bemessungswerte", text)
                self.assertEqual(art is not Erddruckart.RUHE, "Druckfehler" in text)

    def test_caquot_kerisel(self):
        """Der Erdwiderstand an einer rauen lotrechten Wand unter waagrechtem Gelände: der Vergleich."""
        p = self.schreiben(Wand(3.0, (sand(phi=30.0),), art=Erddruckart.PASSIV))
        tabelle = next(b for b in p.bloecke if isinstance(b, TabellenBlock)
                       and b.titel == "Vergleich mit gekrümmter Gleitfläche")
        self.assertEqual(tabelle.zeilen[0][3].latex, "4.63")

    def test_haelt_an(self):
        p = self.schreiben(Wand(4.0, (sand(phi=30.0),), beta=31.0))
        warnungen = [b for b in p.bloecke if isinstance(b, HinweisBlock)]
        self.assertTrue(any("β ≤ φ'_k" in b.text for b in warnungen))
        self.assertFalse(any(isinstance(b, TabellenBlock) and b.titel == "Bemessungswerte"
                             for b in p.bloecke))

    def test_still(self):
        p = StillesProtokoll()
        herleitung.schreiben(p, rechne(Wand(4.0, (sand(),))), "k1")
        self.assertTrue(p.ist_leer)


if __name__ == "__main__":
    unittest.main()
