"""
Ein geschlitztes Rohr an einem Knotenblech: von Hand gerechnet, wo der
Schubverzug gilt und wo nicht, was offen bleibt, und was nicht zusammenpasst.
"""

import math
import unittest

from opencivil.projekt import Projekt
from opencivil.stahlprofile.tabelle import profil
from opencivil.verbindungen.arten.rohr_bild import _haelfte
from opencivil.verbindungen.rohrschlitz import Rohrschlitz
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile, zeichnung

NAEHTE, ROHR, BLOCK, BLECH, KNICKEN, NAHT = (
    "Nähte am Rohr", "Rohr am Schlitz", "Block im Knotenblech", "Spannung im Blech", "Knicken des Knotenblechs",
    "Kehlnaht")


def rohr(N=100.0, V=0.0, **masse):
    """Ein Projekt mit einem Rohr am Knotenblech, alles S235."""
    p = Projekt(name="Probe")
    s = p.baustahl("S235").kennung
    v = p.verbindung("Strebe", art="rohranschluss", stahl_stab=s, stahl_blech=s, stahl_tragend=s,
                     rohranschluss=masse)
    v.kombination("GZT", V=V, N=N)
    return p, v


def widerstaende(N=100.0, **masse):
    """Je Nachweis, was der Anschluss in kN trägt."""
    p, v = rohr(N, **masse)
    return {n: abs(N) * grad for n, grad in urteile(gerechnet(p), v).items()}


def schlitz(l, H=100.0, B=100.0, rund=False):
    return Rohrschlitz(A=1873.2e-6, H=H * 1e-3, B=B * 1e-3, t_R=0.005, s=0.014, l=l * 1e-3, t=0.012, rund=rund)


class TestVonHand(unittest.TestCase):
    """RRW 100 × 100 × 5 mit einem Schlitz von 14 mm an einem Blech von 12 mm, vier Nähte 3 × 160, alles S235."""

    def zahlen(self, soll, **masse):
        R = widerstaende(**masse)
        for name, zahl in soll.items():
            with self.subTest(name):
                self.assertAlmostEqual(R[name], zahl, delta=0.006 * zahl)

    def test_unter_zug(self):
        """
        Die Nähte im Schenkelschnitt 4 · 160 · 3 · √2 · 0.8 · 235 / 1.25 = 408.4. Das Rohr: A = 1873 mm², ohne die
        Schlitze 1733; x = (100² + 2 · 100²) / 800 = 37.5, U = 0.766, also 0.9 · 360 · 0.766 · 1733 / 1.25 = 344.0.
        Der Block 12 · (0.9 · 360 · 100 + 135.7 · 320) / 1.25 = 727.9. Das Blech trägt am Anfang des Rohrs auf
        160 mm: 12 · 160 · 235 / 1.05 = 429.7.
        """
        self.zahlen({NAEHTE: 408.4, ROHR: 344.0, BLOCK: 727.9, BLECH: 429.7})

    def test_ein_rundrohr_mit_langen_naehten(self):
        """
        ROR 114.3 × 5: 160 mm sind mehr als 1.3 · 114.3 = 148.6, nichts geht ab. A = 1717 mm²: ohne die Schlitze
        1577 · 0.9 · 360 / 1.25 = 408.7, voll 1717 · 235 / 1.05 = 384.3 -- das volle Rohr entscheidet.
        """
        self.zahlen({ROHR: 384.3}, rohr="ROR 114.3 x 5", g=90.0, l_K=360.0)

    def test_unter_druck(self):
        """
        Am Schlitz 1733 · 235 / 1.05 = 387.9, ohne Schubverzug. Das Blech ist von der Naht bis zum Rohr 80 mm frei:
        L_K = 96, λ = 96 · √12 / (π · 12) · √(235 / 210000) = 0.295, χ = 0.952, also 0.952 · 429.7 = 408.9.
        """
        self.zahlen({NAEHTE: 408.4, ROHR: 387.9, KNICKEN: 408.9}, N=-100.0)
        p, v = rohr(-100.0)
        je = staende(gerechnet(p), v)
        self.assertEqual((je[BLOCK], je[BLECH], je[KNICKEN]), ("ohne", "erfuellt", "erfuellt"))

    def test_ein_duennes_langes_blech_knickt(self):
        """200 mm frei und 6 mm dick: λ = 240 · √12 / (π · 6) · 0.03345 = 1.475, χ = 0.323, b = 100 + 2 · 160 · tan 30°."""
        self.zahlen({KNICKEN: 0.323 * 6.0 * 284.8 * 235.0 / 1.05e3}, t=6.0, g=200.0, b_K=260.0, l_K=700.0, N=-50.0)


    def test_die_wand_neben_kurzen_naehten(self):
        """Mit dickeren, kürzeren Nähten entscheidet sie: 4 · 100 · 5 · 135.7 / 1.05 = 258.4."""
        self.zahlen({ROHR: 258.4}, l_S=100.0, a_R=6.0, N=-100.0)


class TestSchubverzug(unittest.TestCase):

    def test_je_laenger_die_naht_desto_mehr_traegt(self):
        werte = [schlitz(l).U for l in (100.0, 150.0, 300.0)]
        self.assertEqual(werte, sorted(werte))
        self.assertAlmostEqual(werte[0], 1.0 - 37.5 / 100.0)

    def test_kuerzer_als_das_rohr_breit_ist_gibt_es_keinen(self):
        self.assertIsNone(schlitz(99.0).U)
        self.assertIsNone(schlitz(99.0, rund=True).U)

    def test_ein_rundrohr(self):
        """Bis 1.3 · D mit x = D/π, darüber voll."""
        self.assertAlmostEqual(schlitz(120.0, rund=True).U, 1.0 - 100.0 / math.pi / 120.0)
        self.assertEqual(schlitz(130.0, rund=True).U, 1.0)

    def test_die_kuerzere_seite_am_blech(self):
        """Steht das Rohr weiter vor, trägt es am Schlitz weniger."""
        self.assertLess(schlitz(160.0, H=80.0, B=120.0).U, schlitz(160.0, H=120.0, B=80.0).U)


class TestWasOffenBleibt(unittest.TestCase):

    def test_zu_kurze_naehte(self):
        """Ohne Beiwert kein «erfüllt» -- ausser es reicht schon anderswo nicht: dann ist es rot."""
        for N, stand in ((100.0, "offen"), (500.0, "verfehlt")):
            with self.subTest(N=N):
                p, v = rohr(N, l_S=80.0)
                self.assertEqual(staende(gerechnet(p), v)[ROHR], stand)

    def test_eine_querkraft_faellt_nicht_still_weg(self):
        p, v = rohr(V=5.0)
        self.assertTrue(unfertig(p))


class TestWasNichtPasst(unittest.TestCase):

    def test_die_masse(self):
        for masse, wort in (({"s_R": 11.0}, "passt nicht in den Schlitz"), ({"g": 55.0}, "mindestens 60 mm"),
                            ({"b_K": 110.0}, "steht neben dem Rohr zu wenig vor"),
                            ({"s_R": 60.0}, "halb so breit"), ({"rohr": "IPE 200"}, "ist kein Rohr"),
                            ({"rohr": "RRW 1 x 2 x 3"}, "RRW 1 x 2 x 3")):
            with self.subTest(masse):
                (grund, falsch), = unfertig(rohr(**masse)[0]).values()
                self.assertIn(wort, grund)
                self.assertTrue(falsch)


class TestBild(unittest.TestCase):

    def test_die_haelften_haben_die_flaeche_des_rohrs(self):
        """Zwei Hälften geben zusammen A, geschlitzt A ohne die Schlitze -- bis auf die Vielecke der Rundungen."""
        for name, s in (("RRW 100 x 100 x 5", 14.0), ("RRK 120 x 80 x 5", 14.0), ("ROR 114.3 x 5", 14.0)):
            p, v = rohr(rohr=name, g=90.0, l_K=360.0)
            f = v.form()
            A = f.schlitz.A * 1e6
            for neben, soll in ((0.0, A), (s / 2.0, A - 2.0 * s * profil(name).masse["t"])):
                with self.subTest(name, neben=neben):
                    e = _haelfte(f, neben)
                    flaeche = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(e, e[1:] + e[:1])))
                    self.assertAlmostEqual(flaeche, soll, delta=0.012 * A)

    def test_ansicht_und_schnitt(self):
        p, v = rohr()
        titel = [s["titel"] for s in zeichnung(p, v)["sichten"]]
        self.assertEqual(titel, ["Ansicht", "Schnitt längs, von oben"])


class TestAmKnoten(unittest.TestCase):

    def test_sein_n_kommt_in_der_stuetze_an(self):
        """Unter 45° zieht das Rohr mit N · sin α quer an der Stütze und mit N · cos α längs."""
        p, v = rohr(100.0)
        k = p.verbindung("Knoten", art="stahlknoten", stahlknoten={
            "anschluesse": [{"verbindung": v.kennung, "seite": "rechts"}]})
        k.kombination("GZT", V=0.0, N=-200.0)
        self.assertFalse(unfertig(p))


if __name__ == "__main__":
    unittest.main()
