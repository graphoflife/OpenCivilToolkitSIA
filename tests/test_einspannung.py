"""
Der eingespannte Stützenfuss gegen Zahlen, die von Hand gerechnet sind (SIA 262:2025, SIA 263:2013).

Eine HEB 200 aus S235 auf einer Platte 400 × 300 × 30, 30 mm Mörtel mit
f_ck = 50 N/mm² und C25/30 (Unterlagen, «An Beton», Beispiel 2): c = 60.1 mm,
z_c = 92.5 mm, z_t = 150 mm. Mit N = −400 kN und M = 100 kNm ziehen die Anker
259.8 kN, und unter dem anderen Flansch drücken 659.8 kN gegen 753 kN.
"""

import math
import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.einspannung import druck_und_zug
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

DRUCK, ZUG, PLATTE, SCHUB, NAHT = (
    "Druck unter dem Flansch", "Anker auf Zug", "Biegung der Fussplatte", "Querkraft am Fuss",
    "Kehlnähte am Fuss")


def einspannung(N=-400.0, V=45.0, M=100.0, **felder):
    """Ein Projekt mit einer Einspannung, S235, C25/30 und B500B, und einer Kombination."""
    p = Projekt(name="Probe")
    stahl = p.baustahl("S235").kennung
    v = p.verbindung("Fuss", art="einspannung", stahl_stuetze=stahl, stahl_blech=stahl,
                     beton=p.beton("C25/30").kennung, betonstahl=p.stahl("B500B").kennung,
                     einspannung=felder)
    v.kombination("GZT", N=N, V=V, M=M)
    return p, v


def ist(**angaben):
    p, v = einspannung(**angaben)
    return urteile(gerechnet(p), v)


def stand(**angaben):
    p, v = einspannung(**angaben)
    return staende(gerechnet(p), v)


class TestGleichgewicht(unittest.TestCase):

    Z_C, Z_T = 0.0925, 0.150

    def test_das_beispiel(self):
        C, T = druck_und_zug(400e3, 100e3, self.Z_C, self.Z_T)
        self.assertAlmostEqual(T, 259.8e3, delta=100)
        self.assertAlmostEqual(C, 659.8e3, delta=100)

    def test_n_und_m_sind_im_gleichgewicht(self):
        """Mit einer Seite auf Druck: C − T = P und C · z_c + T · z_t = M."""
        for P, M in ((400e3, 100e3), (0.0, 30e3), (-50e3, 60e3)):
            C, T = druck_und_zug(P, M, self.Z_C, self.Z_T)
            self.assertAlmostEqual(C - T, P, places=3)
            self.assertAlmostEqual(C * self.Z_C + T * self.Z_T, M, places=3)

    def test_ohne_sprung_von_einem_zustand_in_den_naechsten(self):
        for P, grenze in ((400e3, 400e3 * self.Z_C), (-200e3, 200e3 * self.Z_T)):
            knapp = [druck_und_zug(P, grenze * f, self.Z_C, self.Z_T) for f in (1 - 1e-9, 1 + 1e-9)]
            for a, b in zip(*knapp):
                self.assertAlmostEqual(a, b, delta=1.0)


class TestNachweise(unittest.TestCase):

    def test_druck_und_platte(self):
        """b_t = 200 mm (der Flansch), M_Rd = 200 · 30²/4 · 235/1.05 = 10.07 kNm gegen 259.8 · 0.05."""
        w = ist(p_A=200.0, groesse="M24", D_A=26.0)
        self.assertAlmostEqual(w[DRUCK], 753.0 / 659.8, delta=0.006)
        self.assertAlmostEqual(w[PLATTE], 10.07 / 12.99, delta=0.006)

    def test_reibung_nur_mit_n(self):
        """0.2 · 400 = 80 kN gegen 45, obwohl unter dem Flansch 660 kN drücken."""
        self.assertAlmostEqual(ist()[SCHUB], 80.0 / 45.0, delta=0.006)

    def test_das_gewinde_eines_gerippten_stabs(self):
        """0.85 · 0.75 · 0.9 · 1.05 · 500 · 245 / 1.25 = 59.0 kN."""
        self.assertAlmostEqual(ist()[ZUG], 59.04 / 129.9, delta=0.006)

    def test_die_laenge_im_beton(self):
        """
        ⌀20 alle 150 mm: c_s = 110, c_d = 55 mm, l_bd = 1000 · √(30/55) = 739 mm, l_sd = 886 mm --
        unabhängig vom Zug, denn verankert wird die Fliessgrenze.
        """
        l_sd = 1.2 * 1000.0 * math.sqrt(30.0 / 55.0) * (500 / 1.15 / 435) ** 1.5
        for M in (30.0, 40.0):
            self.assertAlmostEqual(ist(N=-300.0, M=M)[ZUG], 900.0 / l_sd, delta=0.006)
        # 60 mm daneben: mehr als 50 mm, also um den Achsabstand von 80 mm länger.
        self.assertAlmostEqual(ist(N=-300.0, M=30.0, s_A=60.0)[ZUG], 900.0 / (l_sd + 80.0), delta=0.006)
        self.assertAlmostEqual(ist(N=-300.0, M=30.0, s_A=50.0)[ZUG], 900.0 / l_sd, delta=0.006)

    def test_eine_ankerschraube_bleibt_offen(self):
        """M24 8.8 trägt als Zugstange 152.5 kN gegen 129.9; reicht schon das Gewinde nicht, ist es rot."""
        felder = dict(verankerung="kopf", groesse="M24", p_A=200.0)
        self.assertEqual(stand(**felder)[ZUG], "offen")
        self.assertEqual(stand(klasse="4.6", **felder)[ZUG], "verfehlt")
        self.assertAlmostEqual(ist(klasse="4.6", **felder)[ZUG], 152.5 / 2.0 / 129.9, delta=0.006)

    def test_nach_datenblatt(self):
        self.assertAlmostEqual(ist(verankerung="produkt", N_A=150.0)[ZUG], 150.0 / 129.9, delta=0.006)

    def test_mit_viel_druck_kein_zug(self):
        """M = 20 kNm hält der Druck allein: 400/2 + 20/(2 · 0.0925) = 308 kN."""
        s = stand(M=20.0)
        self.assertEqual((s[ZUG], s[PLATTE]), ("ohne", "ohne"))
        self.assertAlmostEqual(ist(M=20.0)[DRUCK], 753.0 / 308.1, delta=0.01)

    def test_die_stuetze_zieht(self):
        """N = 100, M = 5: beide Reihen ziehen, 50 + 5/0.3 = 66.7 kN auf einer Seite."""
        s = stand(N=100.0, V=0.0, M=5.0)
        self.assertEqual((s[DRUCK], s[SCHUB]), ("ohne", "ohne"))
        w = ist(N=100.0, V=0.0, M=5.0, verankerung="produkt", N_A=100.0)
        self.assertAlmostEqual(w[ZUG], 200.0 / 66.7, delta=0.01)

    def test_das_vorzeichen_des_moments_zaehlt_nicht(self):
        self.assertEqual(ist(M=-100.0), ist(M=100.0))

    def test_die_knagge_vergroessert_das_moment(self):
        """V = 45 kN bei 80 mm: 3.6 kNm mehr, der Zug steigt um 3.6/0.2425 = 14.8 kN."""
        w = ist(schub="knagge", verankerung="produkt", N_A=150.0)
        self.assertAlmostEqual(w[ZUG], 300.0 / (259.8 + 14.85), delta=0.006)

    def test_die_naht_am_flansch(self):
        """100 kNm auf 185 mm und 355 mm Naht: 1523 N/mm, dazu 400 kN auf 1151 mm; sie trägt 1276."""
        self.assertAlmostEqual(ist()[NAHT], 1276.2 / (100e6 / 185 / 355 + 400e3 / 1151), delta=0.006)

    def test_ohne_moment_wie_der_gelenkige_fuss(self):
        """Nur Druck: jeder Flansch die Hälfte."""
        self.assertAlmostEqual(ist(N=-800.0, V=0.0, M=0.0)[DRUCK], 753.0 / 400.0, delta=0.006)


class TestEintrag(unittest.TestCase):

    def grund(self, **angaben):
        p, _ = einspannung(**angaben)
        [(satz, falsch)] = unfertig(p).values()
        self.assertTrue(falsch)
        return satz

    def test_was_nicht_passt(self):
        self.assertIn("p_A muss für M20 mindestens 45 mm", self.grund(p_A=42.0))
        self.assertIn("e_A muss", self.grund(e_A=20.0))
        self.assertIn("zu wenig Platz", self.grund(e_A=90.0))
        self.assertIn("breiter als der Flansch", self.grund(p_A=210.0))
        self.assertIn("Rand der Platte", self.grund(p_A=200.0, b_p=220.0))
        self.assertIn("passt nicht auf einen Stab", self.grund(groesse="M24"))
        self.assertIn("kein Platz für die Stäbe", self.grund(p_A=50.0, D_A=26.0))
        self.assertIn("ganzen Beton", self.grund(l_v=1000.0))
        self.assertIn("stösst an die Anker", self.grund(schub="knagge", knagge="HEB 300"))
        self.assertIn("I-Profil", self.grund(stuetze="RRW 200 x 100 x 10"))

    def test_der_betonstahl_fehlt_nur_wo_er_gebraucht_wird(self):
        for verankerung, fehlt in (("stoss", True), ("kopf", False), ("produkt", False)):
            p, v = einspannung(verankerung=verankerung)
            v.betonstahl = ""
            self.assertEqual([falsch for _, falsch in unfertig(p).values()], [False] if fehlt else [])

    def test_das_bild(self):
        p, v = einspannung()
        z = zeichnung(p, v)
        m = masse(z)
        self.assertAlmostEqual(abs(m["p_A"]["bis"] - m["p_A"]["von"]), 150.0)
        self.assertAlmostEqual(abs(m["e_A"]["bis"] - m["e_A"]["von"]), 50.0)
        self.assertEqual(len(z["legende"]), 2)
        p, v = einspannung(p_A=42.0)
        self.assertAlmostEqual(masse(zeichnung(p, v))["p_A"]["mindestens"], 45.0)


if __name__ == "__main__":
    unittest.main()
