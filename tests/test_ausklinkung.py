"""
Ein ausgeklinkter Träger: sein Rest von Hand gerechnet, der Block bis zur Kante
der Ausklinkung, was nicht zusammenpasst, und dass er am Hauptträger Platz findet.
"""

import math
import unittest

from opencivil.projekt import Projekt
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

RISS, REST = "Riss durch die Löcher", "Träger an der Ausklinkung"


def anschluss(art="fahnenblech", V=100.0, N=0.0, tragend="IPE 500", ausklinkung="oben", l_A=100.0,
              h_o=40.0, h_u=40.0, **masse_der_art):
    """Ein IPE 300 am Steg eines Hauptträgers, alles aus S235."""
    p = Projekt(name="Probe")
    s = p.baustahl("S235").kennung
    v = p.verbindung("Träger", art=art, traeger="IPE 300", tragend=tragend, stahl_traeger=s,
                     stahl_blech=s, stahl_tragend=s, **{art: {
                         **{"anschluss": "traegersteg", **masse_der_art},
                         "traegerende": {"ausklinkung": ausklinkung, "l_A": l_A, "h_o": h_o,
                                         "h_u": h_u}}})
    v.kombination("GZT", V=V, N=N)
    return p, v


def grad(name, **angaben):
    p, v = anschluss(**angaben)
    return urteile(gerechnet(p), v)[name]


class TestVonHand(unittest.TestCase):

    def test_oben_ausgeklinkt_bleibt_ein_t(self):
        """
        Steg 249.3 × 7.1 und Flansch 150 × 10.7: A = 3375 mm², z_s = 186.5 mm,
        I = 2341 cm⁴, W = 125.5 cm³. M = 100 · (10 + 100) = 11 kNm, σ = 87.6,
        τ = 56.5, zusammen 131.4 N/mm² gegen 223.8.
        """
        self.assertAlmostEqual(grad(REST), 223.8 / 131.4, delta=0.005)

    def test_beidseits_bleibt_der_steg(self):
        """220 × 7.1: W = 57.3 cm³, σ = 192.1, τ = 64.0, zusammen 221.8 N/mm²."""
        self.assertAlmostEqual(grad(REST, ausklinkung="beidseits"), 223.8 / 221.8, delta=0.005)

    def test_die_stirnplatte_rechnet_ab_ihrer_flaeche(self):
        """Mit t = 10 mm derselbe Hebelarm wie beim Fahnenblech mit g = 10 mm."""
        self.assertAlmostEqual(grad(REST, art="stirnplatte"), grad(REST), places=9)

    def test_eine_normalkraft_liegt_neben_dem_schwerpunkt(self):
        """Sein Schwerpunkt liegt 40 + 186.5 − 150 = 76.5 mm unter der Achse."""
        sigma = 40e3 / 3375.0 + (11e6 + 40e3 * 76.47) / 125533.0
        erwartet = 223.8 / math.sqrt(sigma ** 2 + 3.0 * 56.5 ** 2)
        self.assertAlmostEqual(grad(REST, N=40.0), erwartet, delta=0.005)

    def test_der_block_reisst_bis_zur_kante_der_ausklinkung(self):
        """
        Ab der untersten Schraube 60 mm unter der Achse: 60 + 110 = 170 mm.
        0.9 · 360 · (40 − 11) · 7.1 + 235/√3 · 170 · 7.1, durch 1.25.
        """
        block = (0.9 * 360.0 * 29.0 * 7.1 + 235.0 / math.sqrt(3.0) * 170.0 * 7.1) / 1.25e3
        self.assertAlmostEqual(grad(RISS), block / 100.0, delta=0.005)
        an = {"anschluss": "stuetzenflansch", "tragend": "HEA 200"}
        self.assertGreater(grad(RISS, ausklinkung="keine", **an), grad(RISS, **an))


class TestAufbau(unittest.TestCase):

    def test_ohne_ausklinkung_kein_nachweis(self):
        p, v = anschluss(ausklinkung="keine", g=100.0)
        self.assertNotIn(REST, staende(gerechnet(p), v))

    def test_ausgeklinkt_hat_der_traeger_platz(self):
        """Zwischen den Flanschen: IPE 330 271 mm, IPE 300 249; oben ausgeklinkt bleiben 260, beidseits 220."""
        for tragend, ausklinkung, teil in (
                ("IPE 330", "keine", "er braucht 300 mm"), ("IPE 330", "oben", None),
                ("IPE 300", "oben", "er braucht 260 mm"), ("IPE 300", "beidseits", None)):
            with self.subTest(tragend=tragend, ausklinkung=ausklinkung):
                p, v = anschluss(tragend=tragend, ausklinkung=ausklinkung, V=20.0)
                if teil is None:
                    self.assertEqual(unfertig(p), {})
                    self.assertEqual(staende(gerechnet(p), v)[REST], "erfuellt")
                else:
                    [(grund, falsch)] = unfertig(p).values()
                    self.assertTrue(falsch)
                    self.assertIn(teil, grund)

    def test_was_nicht_zusammenpasst_ist_falsch(self):
        eigene = {"lage": "eigene", "a_o": 40.0}
        for angaben, teil in (
                ({"h_o": 20.0}, "mindestens 26 mm tief"),
                ({"l_A": 50.0, "tragend": "IPE 330"}, "mindestens 67 mm lang"),
                ({"h_o": 60.0}, "auf den ausgeklinkten Steg"),
                ({**eigene, "schrauben": {"abstaende": "eigene", "e_1": 25.0, "groesse": "M16",
                                          "p_1": 55.0}, "h_o": 45.0}, "ausgeklinkten Steg")):
            with self.subTest(angaben):
                p, _ = anschluss(**angaben)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                self.assertIn(teil, grund)

    def test_bild_und_was_offen_bleibt(self):
        for art in ("fahnenblech", "stirnplatte"):
            with self.subTest(art):
                z = zeichnung(*anschluss(art=art))
                self.assertAlmostEqual(masse(z)["l_A"]["wert"], 100.0)
                self.assertTrue(any("Beulen des Stegs" in s for s in z["nicht_geprueft"]))


if __name__ == "__main__":
    unittest.main()
