"""
Genagelte Laschen gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012, 6.4).

Der Stab C24 100 × 200, gestossen mit zwei Laschen C24 von 40 mm, auf jeder
Seite des Stosses und in jeder Lasche 6 × 4 glatte Nägel 4.0 × 100, wie ihn die
Maske vorgibt.
"""

import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.mittel.nagel import (
    Bohrung, Drahtgroesse, Laschennageltrag, Nagel, Nagelart, Nagellaschen, regelabstaende,
)
from opencivil.verbindungen.mittel.stabduebel import Lochwand
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

NAEGEL, HOLZ, QUERZUG = "Nägel im Holz", "Holz im Anschluss", "Querzug im Holz"


def stoss(sorte="C24", naegel=None, felder=None, lasche=None, **kraefte):
    """Ein Projekt mit einem Stoss, und einer Kombination."""
    p = Projekt(name="Probe")
    stab = p.holz(sorte).kennung
    v = p.verbindung("Stoss", art="nagelstoss", holz=stab, holz_2=p.holz(lasche).kennung if lasche else stab,
                     nagelstoss={**(felder or {}), "naegel": naegel or {}})
    v.kombination("GZT", **{"V": 0.0, **kraefte})
    return p, v


class TestNagel(unittest.TestCase):

    def trag(self, l=100.0, t=40.0, alpha=0.0, art=Nagelart.GLATT, bohrung=Bohrung.OHNE, rho=(350.0, 350.0)):
        d = Drahtgroesse.D40
        return Laschennageltrag(Nagel(d, l * 1e-3, 4e-3, bohrung, art), Nagellaschen(t * 1e-3, 0.100),
                                tuple(Lochwand(4.0, r, False, 1, 0.040, alpha) for r in rho))

    def test_ohne_vorbohrung(self):
        """4^1.7 = 10.556: glatt überall 92 · 10.556 = 971 N, mit Rillen längs 104 · 10.556 = 1098 N."""
        self.assertAlmostEqual(self.trag().R, 2 * 971.1, delta=1.0)
        self.assertAlmostEqual(self.trag(alpha=90.0).R, 2 * 971.1, delta=1.0)
        self.assertAlmostEqual(self.trag(art=Nagelart.RILLEN).R, 2 * 1097.8, delta=1.0)
        self.assertAlmostEqual(self.trag(art=Nagelart.RILLEN, alpha=90.0).R, 2 * 971.1, delta=1.0)

    def test_vorgebohrt(self):
        """√350 = 18.71: glatt längs 6 · 18.71 · 10.556 = 1185 N, mit Rillen 5.4: 1066 N, quer 4.8: 948 N."""
        mit = dict(bohrung=Bohrung.MIT)
        self.assertAlmostEqual(self.trag(**mit).R, 2 * 1184.9, delta=1.0)
        self.assertAlmostEqual(self.trag(art=Nagelart.RILLEN, **mit).R, 2 * 1066.4, delta=1.0)
        self.assertAlmostEqual(self.trag(alpha=90.0, **mit).R, 2 * 947.9, delta=1.0)

    def test_das_leichtere_holz_zaehlt(self):
        mit = dict(bohrung=Bohrung.MIT)
        for rho in ((350.0, 530.0), (530.0, 350.0)):
            self.assertAlmostEqual(self.trag(rho=rho, **mit).R, 2 * 1184.9, delta=1.0)

    def test_das_kleinere_verhaeltnis_zaehlt(self):
        """9 d = 36 mm: 30 mm tief gibt 30/36, eine Lasche von 32 mm 32/36 -- beide zusammen das kleinere."""
        self.assertAlmostEqual(self.trag(l=70.0).k_tief, 30 / 36)
        self.assertAlmostEqual(self.trag(t=32.0).k_tief, 32 / 36)
        self.assertAlmostEqual(self.trag(t=32.0, l=62.0).k_tief, 30 / 36)
        self.assertEqual(self.trag(l=62.0).k_tief, 0.0)

    def test_die_abstaende(self):
        """Über 4 mm 12 Durchmesser: 12 · 4.5 = 54 → 55, 5 · 4.5 = 22.5 → 25; 15 · 4.5 = 67.5 → 70."""
        self.assertEqual(regelabstaende(4.5, Bohrung.OHNE, 5.0)[:3], (55.0, 25.0, 70.0))


class TestZugstab(unittest.TestCase):
    """N = 30 kN, also 1.25 kN je Stelle und 15 kN je Lasche."""

    @classmethod
    def setUpClass(cls):
        cls.p, cls.v = stoss(N=30.0)
        cls.gerechnet = gerechnet(cls.p)
        cls.grade = urteile(cls.gerechnet, cls.v)

    def test_die_naegel(self):
        """2 · 0.871 · 0.971 = 1.69 kN gegen 1.25."""
        self.assertAlmostEqual(self.grade[NAEGEL], 1.691 / 1.25, delta=0.01)

    def test_der_block(self):
        """
        f_h = 0.082 · 350 · 4^-0.3 = 18.94, t_ef = 1.16 · √(6617/(18.94 · 4)) = 10.84 mm,
        b_n = 5 · 16 = 80, l_n = 180 − 14 = 166 mm: in jeder Lasche ein Block,
        0.6 · 1.5 · 166 · (80 + 21.7) = 15.19 kN gegen 15.
        """
        self.assertAlmostEqual(self.grade[HOLZ], 15.19 / 15.0, delta=0.01)

    def test_nur_zug_reisst_nicht_quer(self):
        self.assertEqual(staende(self.gerechnet, self.v)[QUERZUG], "ohne")


class TestStoss(unittest.TestCase):

    def test_duenne_laschen(self):
        """30 von 36 mm: die Nägel tragen 30/36."""
        p, v = stoss(felder={"t_L": 30.0}, naegel={"l": 90.0}, N=30.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)[NAEGEL], 1.691 * 30 / 36 / 1.25, delta=0.01)

    def test_was_nicht_geht_steht_rot(self):
        for naegel, felder, satz in (
                ({}, {"t_L": 24.0}, "Die Laschen sind zu dünn für diese Nägel: 24 mm, es braucht mindestens 28 mm"),
                ({"bohrung": "mit"}, {"t_L": 20.0}, "es braucht mindestens 24 mm"),
                ({"l": 60.0}, {}, "Die Nägel sind zu kurz: sie stecken 20 mm im Holz"),
                ({"l": 130.0}, {}, "Die Nägel von beiden Seiten kommen sich zu nahe"),
                ({"abstaende": "eigene", "a_2": 15.0}, {}, "Der Abstand a_2 ist für 4.0 × 100 zu klein")):
            with self.subTest(satz=satz):
                p, _ = stoss(naegel=naegel, felder=felder, N=20.0)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                self.assertIn(satz, str(grund))

    def test_auch_eine_schwere_lasche_ist_vorzubohren(self):
        p, v = stoss(lasche="D30", N=10.0)
        self.assertEqual(staende(gerechnet(p), v)[NAEGEL], "verfehlt")

    def test_das_bild(self):
        """24 Kreise; im Schnitt je Spalte zwei Nägel mit Kopf, die 60 mm im Stab stecken."""
        p, v = stoss(N=20.0)
        z = zeichnung(p, v)
        ansicht, schnitt = z["sichten"]
        self.assertEqual(sum("kreis" in f for f in ansicht["teile"]), 24)
        self.assertEqual(sum(f["rolle"] == "schraube" for f in schnitt["teile"]), 16)
        self.assertAlmostEqual(abs(masse(z)["s"]["bis"] - masse(z)["s"]["von"]), 60.0)


if __name__ == "__main__":
    unittest.main()
