"""
Ein Träger mit kurzer Stirnplatte: ein Anschluss von Hand gerechnet, was Zug
und Druck bewirken, wo die Platte keinen Platz hat, und sein Bild.
"""

import math
import unittest

from opencivil.projekt import Projekt
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

ABSCHEREN, LOCH, RISS, BLECH, NAHT, KRAFT = (
    "Abscheren der Schrauben", "Lochleibung", "Riss durch die Löcher", "Spannung im Blech",
    "Kehlnaht", "Normalkraft am tragenden Bauteil")


def anschluss(V=100.0, N=0.0, traeger="IPE 300", tragend="HEA 200", **stirnplatte):
    """Ein Projekt mit einer Stirnplatte, alles aus S235."""
    p = Projekt(name="Probe")
    s = p.baustahl("S235").kennung
    v = p.verbindung("Träger", art="stirnplatte", traeger=traeger, tragend=tragend,
                     stahl_traeger=s, stahl_blech=s, stahl_tragend=s, stirnplatte=stirnplatte)
    v.kombination("GZT", V=V, N=N)
    return p, v


def widerstaende(**angaben):
    """Je Nachweis, welche Querkraft der Anschluss in kN trägt."""
    p, v = anschluss(**angaben)
    return {n: 100.0 * grad for n, grad in urteile(gerechnet(p), v).items()}


class TestVonHand(unittest.TestCase):
    """
    IPE 300 an HEA 200, Platte 190 × 200 × 10 mit 2 × 3 M20 8.8, p = 60,
    e_1 = e_2 = 40, w = 110, Kehlnaht 4 mm, alles S235.
    """

    def test_was_er_traegt(self):
        """
        Abscheren 6 · 94.1 = 564; Lochleibung am Rand der Platte 6 · 89.0 = 534;
        die beiden Lochreihen 0.9 · 360 · 2 · (200 − 66) · 10 / (√3 · 1.25) = 401;
        der Steg 200 · 7.1 · 235 / (√3 · 1.05) = 183.5; die Naht
        2 · 200 · 850.5 = 340 kN.
        """
        R = widerstaende()
        for name, zahl in ((ABSCHEREN, 564.5), (LOCH, 534.1), (RISS, 401.1), (BLECH, 183.5),
                           (NAHT, 340.2)):
            with self.subTest(name):
                self.assertAlmostEqual(R[name], zahl, delta=1.0)
        self.assertNotIn(KRAFT, R)

    def test_ein_block_reisst_aus(self):
        """Mit e_1 = 30 mm: 0.9 · 360 · (2 · 40 − 22) · 10 + 235/√3 · 2 · 150 · 10, durch 1.25."""
        eigene = {"abstaende": "eigene", "e_1": 30.0, "p_1": 70.0, "reihen": 2, "groesse": "M12",
                  "e_2": 15.0}
        block = (0.9 * 360.0 * (30.0 - 14.0) * 10.0
                 + 235.0 / math.sqrt(3.0) * 2.0 * 100.0 * 10.0) / 1.25e3
        reihen = 0.9 * 360.0 * 2.0 * (130.0 - 28.0) * 10.0 / (math.sqrt(3.0) * 1.25e3)
        self.assertLess(block, reihen)
        self.assertAlmostEqual(widerstaende(schrauben=eigene)[RISS], block, delta=0.6)

    def test_die_platte_biegt_sich_in_ihrer_ebene(self):
        """
        Dünn und niedrig, die Schrauben weit weg vom Steg: je Hälfte V/2 mit dem
        Hebelarm (150 − 15) / 2 im Rechteck 6 × 140 -- mehr als der dicke Steg des HEB 400.
        """
        R = widerstaende(traeger="HEB 400", tragend="HEB 300", t=6.0,
                         schrauben={"reihen": 2, "w": 150.0})
        t_w = 13.5
        sigma = 0.5 * (150.0 - t_w) / 2.0 / (6.0 * 140.0 ** 2 / 6.0)
        tau = 0.5 / (6.0 * 140.0)
        erwartet = 235.0 / 1.05 / math.sqrt(sigma ** 2 + 3.0 * tau ** 2) / 1e3
        self.assertAlmostEqual(R[BLECH], erwartet, delta=0.6)


class TestAufbau(unittest.TestCase):

    def test_zug_bleibt_offen_und_druck_geht_durch_kontakt(self):
        for N, stand in ((20.0, "offen"), (-20.0, None)):
            with self.subTest(N):
                p, v = anschluss(V=50.0, N=N)
                je = staende(gerechnet(p), v)
                self.assertEqual(je.get(KRAFT), stand)
                self.assertEqual(je[BLECH], "erfuellt")
                self.assertEqual(je[ABSCHEREN], "erfuellt")

    def test_neben_der_achse_bekommt_die_naht_ein_moment(self):
        """35 mm unter der Oberkante sitzt die Mitte 15 mm über der Achse."""
        _, v = anschluss(lage="eigene", a_o=35.0)
        k = v.kombinationen[0].fuer_den_kern()
        self.assertAlmostEqual(v.form().versatz, 0.015)
        self.assertEqual(v.form().wirkung(k).naht.M, 0.0)
        _, v = anschluss(N=-40.0, lage="eigene", a_o=35.0)
        w = v.form().wirkung(v.kombinationen[0].fuer_den_kern())
        self.assertAlmostEqual(w.naht.M, 600.0)
        self.assertEqual((w.schrauben[0].N, w.schrauben[0].M), (0.0, 0.0))

    def test_was_nicht_zusammenpasst_ist_falsch(self):
        eigene = {"abstaende": "eigene"}
        for angaben, teile in (
                ({"schrauben": {"w": 70.0}}, ("Muttern", "w muss mindestens")),
                ({"schrauben": {"w": 160.0}}, ("Flansch des HEA 200", "25 mm")),
                ({"schrauben": {**eigene, "e_1": 20.0}}, ("e_1", "30 mm")),
                ({"schrauben": {"reihen": 5}}, ("320 mm hoch",)),
                ({"anschluss": "traegersteg", "tragend": "IPE 300"}, ("nicht zwischen die Flansche",)),
                ({"anschluss": "stuetzensteg", "tragend": "HEA 200"}, ("nicht zwischen die Flansche",))):
            with self.subTest(angaben):
                p, _ = anschluss(**angaben)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                for t in teile:
                    self.assertIn(t, grund)

    def test_am_steg_eines_haupttraegers(self):
        p, v = anschluss(anschluss="traegersteg", tragend="IPE 500")
        self.assertEqual(set(staende(gerechnet(p), v).values()), {"erfuellt"})
        z = zeichnung(p, v)
        self.assertTrue(any("anderen Seite des Stegs" in s for s in z["nicht_geprueft"]))

    def test_druck_biegt_einen_steg_quer(self):
        """Am Flansch einer Stütze geht Druck durch Kontakt, an einem Steg bleibt er offen."""
        p, v = anschluss(V=50.0, N=-20.0, anschluss="traegersteg", tragend="IPE 500")
        self.assertEqual(staende(gerechnet(p), v)[KRAFT], "offen")

    def test_ein_duenner_steg_reisst_vor_der_platte(self):
        """IPE 400, Steg 8.6 mm: 0.9 · 360 · 2 · (200 − 66) · 8.6 / (√3 · 1.25)."""
        R = widerstaende(anschluss="traegersteg", tragend="IPE 400")
        self.assertAlmostEqual(R[RISS], 0.9 * 0.36 * 2.0 * 134.0 * 8.6 / (math.sqrt(3.0) * 1.25),
                               delta=0.6)

    def test_das_bild(self):
        z = zeichnung(*anschluss())
        self.assertEqual([s["titel"] for s in z["sichten"]], ["Ansicht", "Blick auf die Platte"])
        m = masse(z)
        self.assertEqual({k: round(m[k]["wert"]) for k in ("w", "e_2", "b_p", "e_1", "p_1", "h_p")},
                         {"w": 110, "e_2": 40, "b_p": 190, "e_1": 40, "p_1": 60, "h_p": 200})
        eng = masse(zeichnung(*anschluss(schrauben={"w": 70.0})))
        # Steg 6.5/2 + Ausrundung 18 + halbe Mutter 18, je Seite.
        self.assertAlmostEqual(eng["w"]["mindestens"], 78.5, delta=0.1)


if __name__ == "__main__":
    unittest.main()
