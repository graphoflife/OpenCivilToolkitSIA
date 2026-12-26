"""
Ein Stab an einem Knotenblech: die Winkelprofile gegen die Werte ihrer Quelle,
ein Anschluss von Hand gerechnet, wo seine Kraft liegt, und was nicht geht.
"""

import math
import unittest

from opencivil.projekt import Projekt
from opencivil.projekt.aufbau import aufbauen
from opencivil.stahlprofile.winkel import WINKEL, winkel
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

ABSCHEREN, LOCH, RISS, BLECH, KNICKEN, NAHT = (
    "Abscheren der Schrauben", "Lochleibung", "Riss durch die Löcher", "Spannung im Blech",
    "Knicken des Knotenblechs", "Kehlnaht")


def stab(N=100.0, stahl="S235", V=0.0, **knotenblech):
    """Ein Projekt mit einem Stab am Knotenblech, alles aus demselben Stahl."""
    p = Projekt(name="Probe")
    s = p.baustahl(stahl).kennung
    v = p.verbindung("Verband", art="knotenblech", stahl_stab=s, stahl_blech=s, stahl_tragend=s,
                     knotenblech=knotenblech)
    v.kombination("GZT", V=V, N=N)
    return p, v


def widerstaende(**knotenblech):
    """Je Nachweis, was der Anschluss in kN trägt -- auf ein Kilonewton."""
    p, v = stab(**knotenblech)
    return {n: 100.0 * grad for n, grad in urteile(gerechnet(p), v).items()}


class TestWinkelprofile(unittest.TestCase):

    def test_wie_die_quelle(self):
        """A in cm² und der Schwerpunkt in cm, längs des längeren und des kürzeren Schenkels."""
        for name, A, lang, kurz in (
                ("L 40 x 40 x 4", 3.08, 1.12, 1.12), ("L 80 x 80 x 8", 12.3, 2.26, 2.26),
                ("L 100 x 100 x 10", 19.2, 2.82, 2.82), ("L 150 x 150 x 15", 43.0, 4.25, 4.25),
                ("L 200 x 200 x 24", 90.6, 5.84, 5.84), ("L 100 x 65 x 8", 12.7, 3.27, 1.55),
                ("L 120 x 80 x 10", 19.1, 3.92, 1.95), ("L 150 x 100 x 12", 28.7, 4.89, 2.42),
                ("L 200 x 100 x 15", 43.0, 7.16, 2.22)):
            with self.subTest(name):
                w = winkel(name)
                self.assertAlmostEqual(w.A / 100.0, A, delta=0.006 * A)
                self.assertAlmostEqual(w.schwerpunkt() / 10.0, lang, delta=0.006)
                self.assertAlmostEqual(w.schwerpunkt(False) / 10.0, kurz, delta=0.006)

    def test_der_umriss_hat_seine_flaeche(self):
        for w in WINKEL.values():
            with self.subTest(w.name):
                p = w.umriss()
                A = 0.5 * abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])))
                self.assertAlmostEqual(A, w.A, delta=0.003 * w.A)


class TestVonHand(unittest.TestCase):
    """
    L 80 × 80 × 8 mit zwei M20 8.8, p = 60, e_1 = 40, w = 45, an einem Blech
    von 10 mm unter 45°, alles S235.
    """

    ZWEI = {"schrauben": {"anzahl": 2}}

    def test_die_kraft_auf_den_schrauben(self):
        """
        Abscheren 2 · 94.1 = 188.2; Lochleibung im Schenkel 2 · 71.2 = 142.4;
        im Blech der Streifen 2 · 60 · tan 30° = 69.3: netto
        0.9 · 360 · (69.3 − 22) · 10 / 1.25 = 122.6, voll 155.1; die Naht
        2 · 260 · 851 = 442 kN, ob längs oder quer.
        """
        R = widerstaende(linie="schrauben", **self.ZWEI)
        for name, zahl in ((ABSCHEREN, 188.2), (LOCH, 142.4), (RISS, 122.6), (BLECH, 155.1),
                           (NAHT, 442.3)):
            with self.subTest(name):
                self.assertAlmostEqual(R[name], zahl, delta=0.6)

    def test_ein_block_reisst_aus_dem_winkel(self):
        """Mit 12 mm trägt das Blech 147.1, der Block (0.9 · 360 · 24 · 8 + 135.7 · 800) / 1.25."""
        block = (0.9 * 360.0 * 24.0 * 8.0 + 235.0 / math.sqrt(3.0) * 800.0) / 1.25e3
        self.assertAlmostEqual(block, 136.6, delta=0.05)
        self.assertAlmostEqual(widerstaende(t=12.0, **self.ZWEI)[RISS], block, delta=0.6)

    def test_auf_der_schwerachse_kommt_ein_moment_dazu(self):
        """Die Schrauben sitzen 45 − 22.6 = 22.4 mm daneben: je N · 22.4 / 60 quer, 0.5 · N längs."""
        F = math.hypot(0.5, (45.0 - winkel("L 80 x 80 x 8").schwerpunkt()) / 60.0)
        self.assertAlmostEqual(widerstaende(**self.ZWEI)[ABSCHEREN], 94.1 / F, delta=0.6)

    def test_zwei_winkel_scheren_zweimal(self):
        einer, zwei = widerstaende(linie="schrauben"), widerstaende(linie="schrauben",
                                                                    stabzahl="zwei")
        self.assertAlmostEqual(zwei[ABSCHEREN], 2.0 * einer[ABSCHEREN], delta=1.0)
        # Jetzt drücken die Schrauben am stärksten auf das Blech von 10 mm: 3 · 89.0.
        self.assertAlmostEqual(zwei[LOCH], 267.0, delta=1.0)

    def test_ein_flachstahl_fliesst_im_vollen_querschnitt(self):
        """60 × 6 in S355: voll 121.7, netto 0.9 · 510 · 38 · 6 / 1.25 = 83.7 kN."""
        R = widerstaende(stahl="S355", stabform="flachstahl", b_s=60.0, t_s=6.0)
        self.assertAlmostEqual(R[RISS], 83.7, delta=0.6)
        # Mit kleinen Löchern in breitem S235 zählt der volle Querschnitt: 100 · 6 · 235 / 1.05.
        R = widerstaende(stabform="flachstahl", b_s=100.0, t_s=6.0, t=20.0,
                         schrauben={"groesse": "M12", "anzahl": 4})
        self.assertAlmostEqual(R[RISS], 134.3, delta=0.6)

    def test_die_naht_neben_der_systemlinie(self):
        """Senkrecht, 20 mm daneben: N / (2 · 200) + 3 · N · 20 / 200² je Naht."""
        R = widerstaende(alpha=90.0, l_K=200.0, e_N=20.0, linie="schrauben")
        je = 1.0 / 400.0 + 3.0 * 20.0 / 200.0 ** 2
        self.assertAlmostEqual(R[NAHT], 0.8505 / je, delta=1.0)


class TestAufbau(unittest.TestCase):

    def test_ein_stab_auf_einer_seite_biegt_das_gedrueckte_blech(self):
        """Dafür gibt es hier keinen Nachweis: das Knicken bleibt offen, alles andere rechnet."""
        p, v = stab(N=-50.0)
        je = staende(gerechnet(p), v)
        self.assertEqual((je[KNICKEN], je[BLECH], je[ABSCHEREN]), ("offen", "erfuellt", "erfuellt"))
        p, v = stab(N=50.0)
        self.assertEqual(staende(gerechnet(p), v)[KNICKEN], "ohne")

    def test_zwei_staebe_druecken_mittig(self):
        """Der Streifen bis zur ersten Schraube, mit 1.2 seiner Länge als Knicklänge und der Kurve c."""
        p, v = stab(N=-50.0, stabzahl="zwei")
        aufbau = aufbauen(p)
        f = aufbau.befund_im_aufbau(aufbau.teile[v.kennung]).form
        lam = 1.2 * f.schrauben_x[0] * math.sqrt(12.0) / (math.pi * f.t) * math.sqrt(235.0 / 210000.0)
        phi = 0.5 * (1.0 + 0.49 * (lam - 0.2) + lam ** 2)
        R = f.t * f.b_eff * 235e6 / 1.05 / (phi + math.sqrt(phi ** 2 - lam ** 2))
        self.assertGreater(lam, 0.3)
        self.assertAlmostEqual(urteile(gerechnet(p), v)[KNICKEN], R / 50e3, delta=0.011)

    def test_eine_querkraft_steht_rot(self):
        """Sie fällt nicht still weg -- und «+ Kombination» legt eine mit N an."""
        p, v = stab(V=5.0)
        [(grund, falsch)] = unfertig(p).values()
        self.assertTrue(falsch)
        self.assertIn("Querkraft von 5 kN", grund)
        neu = v.kombination_anlegen()
        self.assertEqual((neu.V, neu.N), (0.0, 100.0))

    def test_was_nicht_zusammenpasst_ist_falsch(self):
        eigene = {"abstaende": "eigene"}
        for felder, teile in (
                ({"g": 20.0}, ("Ecke an die Naht", "58 mm")),
                ({"w": 25.0}, ("Ausrundung", "29 mm")),
                ({"w": 60.0}, ("e_2", "25 mm")),
                ({"schrauben": {**eigene, "p_1": 40.0}}, ("p_1", "45 mm")),
                ({"b_K": 20.0}, ("Rand des Knotenblechs", "25 mm")),
                ({"e_N": 300.0}, ("passen so nicht zusammen",)),
                ({"winkel": "L 81 x 80 x 8"}, ("L 81 x 80 x 8",))):
            with self.subTest(felder):
                p, _ = stab(**felder)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                for t in teile:
                    self.assertIn(t, grund)

    def test_das_bild(self):
        z = zeichnung(*stab())
        self.assertEqual([s["titel"] for s in z["sichten"]],
                         ["Ansicht", "Schnitt durch die Schrauben"])
        m = masse(z)
        self.assertEqual({k: round(m[k]["wert"]) for k in ("g", "e_1", "p_1", "e_K", "w", "b_K")},
                         {"g": 60, "e_1": 40, "p_1": 60, "e_K": 40, "w": 45, "b_K": 120})
        eng = masse(zeichnung(*stab(schrauben={"abstaende": "eigene", "e_1": 20.0})))
        self.assertAlmostEqual(eng["e_1"]["mindestens"], 30.0)

    def test_der_schenkel_am_blech(self):
        """Beim L 120 × 80 × 10 liegt je nach Wahl eine Breite von 120 oder 80 mm am Blech."""
        for schenkel, breite, e_s in (("lang", 0.120, 39.2), ("kurz", 0.080, 19.5)):
            with self.subTest(schenkel):
                _, v = stab(winkel="L 120 x 80 x 10", schenkel=schenkel, w=50.0)
                self.assertAlmostEqual(v.form().b_s, breite)
                self.assertAlmostEqual(v.form().e_s * 1e3, e_s, delta=0.06)


if __name__ == "__main__":
    unittest.main()
