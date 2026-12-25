"""
Genagelte Lochbleche am Holz gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012, 6.4).

Der Zugstab GL24h 120 × 200 zwischen zwei Lochblechen von 2 mm, auf jeder Seite
mit 5 × 4 Rillennägeln 4.0 × 50, wie ihn die Maske vorgibt.
"""

import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.mittel.nagel import (
    Bohrung, Nagel, Nagelgroesse, Nagellagen, Nageltrag, mindestabstaende, regelabstaende,
)
from opencivil.verbindungen.mittel.stabduebel import Lochwand
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

NAEGEL, HOLZ, QUERZUG = "Nägel im Holz", "Holz im Anschluss", "Querzug im Holz"
RISS, BLECH = "Riss durch die Löcher", "Spannung im Blech"


def anschluss(sorte="GL24h", naegel=None, felder=None, **kraefte):
    """Ein Projekt mit einem Holz zwischen zwei Lochblechen aus S235, und einer Kombination."""
    p = Projekt(name="Probe")
    v = p.verbindung("Knoten", art="lochblech", stahl_blech=p.baustahl("S235").kennung,
                     holz=p.holz(sorte).kennung,
                     lochblech={**(felder or {}), "naegel": naegel or {}})
    v.kombination("GZT", **{"V": 0.0, **kraefte})
    return p, v


class TestNagel(unittest.TestCase):

    def trag(self, l=50.0, blech=2.0, alpha=0.0, n=1, bohrung=Bohrung.OHNE, groesse=Nagelgroesse.D4,
             rho=380.0):
        return Nageltrag(Nagel(groesse, l * 1e-3, 5e-3, bohrung), Nagellagen(0.120, blech * 1e-3),
                         (Lochwand(groesse.d, rho, False, n, 0.040, alpha),))

    def test_laengs_und_quer(self):
        """4^1.7 = 10.556: längs 161 · 10.556 = 1700 N, quer 109 · 10.556 = 1151 N, je Stelle zwei Nägel."""
        self.assertAlmostEqual(self.trag().R, 2 * 1699.5, delta=1.0)
        self.assertAlmostEqual(self.trag(alpha=90.0).R, 2 * 1150.6, delta=1.0)
        self.assertAlmostEqual(self.trag(alpha=45.0).R, 1699.5 + 1150.6, delta=1.0)

    def test_die_einschlagtiefe(self):
        """Ab 9 Durchmessern 132, bis 12 geradlinig 161; darunter s/(9d), unter 6 nichts."""
        self.assertAlmostEqual(self.trag(l=38.0).R, 2 * 132 * 10.556, delta=1.0)
        self.assertAlmostEqual(self.trag(l=44.0).R, 2 * 146.5 * 10.556, delta=1.0)
        self.assertAlmostEqual(self.trag(l=29.0).R, 2 * 132 * 10.556 * 0.75, delta=1.0)
        self.assertEqual(self.trag(l=25.0).R, 0.0)

    def test_ein_duennes_blech_bringt_nicht_mehr(self):
        self.assertAlmostEqual(self.trag(blech=1.5).R, 2 * 132 * 10.556, delta=1.0)
        self.assertAlmostEqual(self.trag(l=100.0, blech=2.5, groesse=Nagelgroesse.D6).R,
                               2 * 132 * 6 ** 1.7, delta=1.0)

    def test_vorgebohrt(self):
        """√530 = 23.02: längs 8.4 · 23.02 · 10.556 = 2041 N, quer 5.7 · 23.02 · 10.556 = 1385 N."""
        self.assertAlmostEqual(self.trag(bohrung=Bohrung.MIT, rho=530.0).R, 2 * 2041.3, delta=2.0)
        self.assertAlmostEqual(self.trag(bohrung=Bohrung.MIT, rho=530.0, alpha=90.0).R, 2 * 1385.2,
                               delta=2.0)

    def test_mehrere_hintereinander(self):
        """k_red = 4^-0.1 · (40/40)^0.25 = 0.871 längs, quer 1."""
        self.assertAlmostEqual(self.trag(n=4).k_red, 0.8706, delta=1e-4)
        self.assertAlmostEqual(self.trag(n=4, alpha=90.0).k_red, 1.0, delta=1e-9)

    def test_die_abstaende(self):
        self.assertEqual(mindestabstaende(4.0, Bohrung.OHNE), (40.0, 20.0, 60.0, 40.0))
        self.assertEqual(mindestabstaende(6.0, Bohrung.OHNE), (72.0, 30.0, 90.0, 60.0))
        self.assertEqual(mindestabstaende(4.0, Bohrung.MIT), (28.0, 16.0, 48.0, 24.0))
        frei = dict(ende=False, rand=False)
        self.assertEqual(mindestabstaende(4.0, Bohrung.OHNE, dicke=50.0, **frei)[2:], (28.0, 40.0))
        self.assertEqual(mindestabstaende(4.0, Bohrung.OHNE, dicke=56.0, **frei)[2:], (28.0, 20.0))
        self.assertEqual(regelabstaende(6.0, Bohrung.OHNE), (80.0, 40.0, 90.0, 60.0))

    def test_was_den_querschnitt_schwaecht(self):
        self.assertEqual(self.trag().stift.d_holz, 0.0)
        self.assertEqual(self.trag(bohrung=Bohrung.MIT).stift.d_holz, 0.004)
        self.assertEqual(self.trag(groesse=Nagelgroesse.D6).stift.d_holz, 0.006)


class TestZugstab(unittest.TestCase):
    """N = 30 kN, also 1.5 kN je Stelle."""

    @classmethod
    def setUpClass(cls):
        cls.p, cls.v = anschluss(N=30.0)
        cls.gerechnet = gerechnet(cls.p)
        cls.grade = urteile(cls.gerechnet, cls.v)

    def test_die_naegel(self):
        """2 · 0.871 · 1.70 = 2.96 kN gegen 1.5."""
        self.assertAlmostEqual(self.grade[NAEGEL], 2.959 / 1.5, delta=0.01)

    def test_die_bloecke(self):
        """
        t_ef = 1.16 · √(6617/(20.56 · 4)) = 10.4 mm, b_n = 4 · 16 = 64, l_n = 180 − 14 = 166 mm:
        2 · 0.8 · 1.8 · 166 · (64 + 20.8) = 40.5 kN gegen 30.
        """
        self.assertAlmostEqual(self.grade[HOLZ], 40.55 / 30.0, delta=0.01)

    def test_die_bleche(self):
        """Fünf Löcher in 100 mm: 0.9 · 360 · 150/1.25 = 38.9 kN gegen 15; 1.5 mm wirksam: 100 gegen 224 N/mm²."""
        self.assertAlmostEqual(self.grade[RISS], 38.88 / 15.0, delta=0.01)
        self.assertAlmostEqual(self.grade[BLECH], 223.8 / 100.0, delta=0.01)

    def test_nur_zug_reisst_nicht_quer(self):
        self.assertEqual(staende(self.gerechnet, self.v)[QUERZUG], "ohne")


class TestLochblech(unittest.TestCase):

    def test_die_querkraft_biegt_das_lochblech(self):
        """
        M = 10 · 0.125 = 1.25 kNm, je Blech 0.625: 0.625e6/2500 = 250, τ = 5000/150 = 33.3:
        σ_v = 256.6 gegen 223.8 N/mm².
        """
        p, v = anschluss(V=10.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)[BLECH], 223.8 / 256.6, delta=0.01)

    def test_loecher_ohne_naegel_zaehlen(self):
        """Nur jede zweite Reihe genagelt: im Schnitt liegen trotzdem fünf Löcher."""
        p, v = anschluss(naegel={"reihen": 3, "abstaende": "eigene", "a_2": 40.0}, N=30.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)[RISS], 38.88 / 15.0, delta=0.01)


class TestEintrag(unittest.TestCase):

    def test_was_nicht_geht_steht_rot(self):
        for naegel, felder, satz in (
                ({"l": 25.0}, {}, "Die Nägel sind zu kurz: sie stecken 23 mm im Holz"),
                ({"l": 100.0}, {"b": 100.0}, "Die Nägel von beiden Seiten kommen sich zu nahe"),
                ({}, {"d_0": 3.5}, "Das Loch im Blech ist kleiner als der Nagel"),
                ({}, {"raster": 5.0}, "Das Lochraster muss grösser sein als ein Loch"),
                ({"abstaende": "eigene", "a_2": 15.0}, {}, "Der Abstand a_2 ist für 4.0 × 50 zu klein"),
                ({"abstaende": "eigene", "a_1": 180.0}, {}, "Der Abstand a_1 ist zu gross: höchstens 160 mm")):
            with self.subTest(satz=satz):
                p, _ = anschluss(naegel=naegel, felder=felder, N=20.0)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                self.assertIn(satz, str(grund))

    def test_schweres_holz_ist_vorzubohren(self):
        p, v = anschluss("D30", N=20.0)
        self.assertEqual(staende(gerechnet(p), v)[NAEGEL], "verfehlt")
        p, v = anschluss("D30", naegel={"bohrung": "mit"}, N=20.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)[NAEGEL], 2 * 0.8706 * 2.0413, delta=0.01)

    def test_neben_dem_raster(self):
        p, _ = anschluss(naegel={"abstaende": "eigene", "a_1": 45.0}, N=20.0)
        self.assertIn("Der Abstand a_1 trifft das Lochraster von 20 mm nicht.", str(gerechnet(p)))

    def test_das_bild(self):
        """Vier Spalten mit fünf Kreisen, im Schnitt je zwei Nägel mit Kopf; s = 48 mm ist angeschrieben."""
        p, v = anschluss(N=20.0)
        z = zeichnung(p, v)
        ansicht, schnitt = z["sichten"]
        self.assertEqual(sum("kreis" in f for f in ansicht["teile"]), 20)
        self.assertEqual(sum(f["rolle"] == "schraube" for f in schnitt["teile"]), 16)
        self.assertAlmostEqual(abs(masse(z)["s"]["bis"] - masse(z)["s"]["von"]), 48.0)


if __name__ == "__main__":
    unittest.main()
