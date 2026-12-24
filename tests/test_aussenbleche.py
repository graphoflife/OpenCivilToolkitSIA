"""
Bleche aussen am Holz gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012).

Der Zugstab GL24h 120 × 200 mit sechs Bolzen M16 4.6 zwischen zwei Blechen von
8 mm, wie ihn die Maske vorgibt.
"""

import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.mittel.stabduebel import (
    Aussenlagen, Aussentrag, Bolzengroesse, Lochwand, Stift, blechanteil,
)
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung


def anschluss(sorte="GL24h", bolzen=None, felder=None, **kraefte):
    """Ein Projekt mit einem Holz zwischen zwei Blechen aus S235, und einer Kombination."""
    p = Projekt(name="Probe")
    v = p.verbindung("Knoten", art="aussenbleche", stahl_blech=p.baustahl("S235").kennung,
                     holz=p.holz(sorte).kennung,
                     aussenbleche={**(felder or {}), "bolzen": bolzen or {}})
    v.kombination("GZT", **{"V": 0.0, **kraefte})
    return p, v


class TestBolzen(unittest.TestCase):

    def trag(self, dicke, f_uk=400e6, n=3):
        return Aussentrag(Stift(Bolzengroesse.M16, f_uk), Aussenlagen(dicke),
                          (Lochwand(16.0, 380.0, False, n, 0.115, 0.0),))

    def test_ein_bolzen_zwischen_zwei_blechen(self):
        """
        f_h = 0.082·0.84·380 = 26.17, M_u = 0.3·400·16^2.6 = 162.1 Nm,
        t_2,2 = 1.78·√(400/26.17)·16^0.8 = 64.0 mm < 120, also k_β = √2;
        k_red = 3^-0.1·(115/160)^0.25 = 0.825. R = 0.73·0.825·2·√2·8240 N.
        """
        t = self.trag(0.120)
        self.assertAlmostEqual(t.f_h, 26.17, delta=0.01)
        self.assertAlmostEqual(t.M_u / 1e3, 162.1, delta=0.1)
        self.assertAlmostEqual(t.t_voll, 64.0, delta=0.1)
        self.assertAlmostEqual(t.k_red, 0.825, delta=0.001)
        self.assertAlmostEqual(t.R / 1e3, 14.04, delta=0.02)
        self.assertTrue(t.duktil)

    def test_duennes_holz_traegt_im_verhaeltnis(self):
        """Unter t_2,2 geradlinig durch null, und nicht mehr duktil."""
        voll, halb = self.trag(0.120), self.trag(0.032)
        self.assertAlmostEqual(halb.R / voll.R, 32.0 / voll.t_voll, delta=1e-9)
        self.assertFalse(halb.duktil)

    def test_jedes_blech_bekommt_die_haelfte(self):
        self.assertEqual(blechanteil(Aussenlagen(0.120), [self.trag(0.120)]), 0.5)

    def test_die_festere_schraube_bringt_im_dicken_holz_mehr(self):
        """8.8 statt 4.6: √2 über das Fliessmoment, solange das Holz dick genug ist."""
        self.assertAlmostEqual(self.trag(0.120, 800e6).R / self.trag(0.120).R, 2 ** 0.5, delta=1e-9)


class TestZugstab(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.p, cls.v = anschluss(N=80.0)
        cls.ist = urteile(gerechnet(cls.p), cls.v)

    def test_die_bolzen(self):
        self.assertAlmostEqual(self.ist["Bolzen im Holz"], 6 * 14.04 / 80.0, delta=0.006)

    def test_das_loch_im_holz_ist_groesser_als_der_bolzen(self):
        """Am Holz fehlen je Reihe 17 mm, nicht 16."""
        stift = Stift(Bolzengroesse.M16, 400e6)
        self.assertAlmostEqual(stift.d_holz, 0.017)
        self.assertAlmostEqual(stift.d, 0.016)

    def test_das_blech(self):
        """Je Blech 40 kN auf 145 × 8 mm: 259.5 kN auf Fliessen."""
        self.assertAlmostEqual(self.ist["Spannung im Blech"], 145 * 8 * 235 / 1.05e3 / 40.0,
                               delta=0.01)

    def test_nur_zug_reisst_nicht_quer(self):
        self.assertEqual(staende(gerechnet(self.p), self.v)["Querzug im Holz"], "ohne")


class TestEintrag(unittest.TestCase):

    def test_ohne_verstaerkung_bleibt_der_querzug_offen(self):
        p, v = anschluss(V=5.0)
        self.assertEqual(staende(gerechnet(p), v)["Querzug im Holz"], "offen")

    def test_was_nicht_geht_steht_rot(self):
        for felder, bolzen, satz in (
                ({}, {"reihen": 1, "spalten": 1}, "mindestens zwei"),
                ({"h": 100.0}, {}, "zu nah am Rand"),
                ({}, {"abstaende": "eigene", "a_3": 60.0}, "Der Abstand a_3 ist für M16 zu klein"),
                ({"e_x": 15.0}, {}, "Der Abstand e_x im Blech ist zu klein")):
            with self.subTest(satz=satz):
                p, _ = anschluss(felder=felder, bolzen=bolzen, V=5.0)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                self.assertIn(satz, str(grund))

    def test_das_bild(self):
        """Ansicht und Schnitt; im Schnitt liegt auf jeder Seite ein Blech am Holz an."""
        p, v = anschluss(N=80.0)
        z = zeichnung(p, v)
        ansicht, schnitt = z["sichten"]
        self.assertEqual(ansicht["titel"], "Ansicht")
        self.assertEqual(schnitt["titel"], "Schnitt durch die Bolzen")
        self.assertEqual(masse(z)["b"]["bis"] - masse(z)["b"]["von"], 120.0)


if __name__ == "__main__":
    unittest.main()
