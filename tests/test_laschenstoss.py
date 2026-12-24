"""
Der Laschenstoss gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012).

Ein Stab C24 120 × 200, gestossen mit zwei Laschen C24 von 60 mm und je Seite
sechs Bolzen M16 4.6, wie ihn die Maske vorgibt.
"""

import unittest

from opencivil.material.holz import Holzart
from opencivil.projekt import Projekt
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.mittel.holz_an_holz import Laschenlagen, Laschentrag
from opencivil.verbindungen.mittel.stabduebel import Bolzengroesse, Lochwand, Stift
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung


def stoss(stab="C24", laschen="C24", bolzen=None, felder=None, **kraefte):
    """Ein Projekt mit einem Laschenstoss und einer Kombination."""
    p = Projekt(name="Probe")
    holz = p.holz(stab).kennung
    zweites = holz if laschen == stab else p.holz(laschen).kennung
    v = p.verbindung("Stoss", art="laschenstoss", holz=holz, holz_2=zweites,
                     laschenstoss={**(felder or {}), "bolzen": bolzen or {}})
    v.kombination("GZT", **{"V": 0.0, **kraefte})
    return p, v


class TestBolzen(unittest.TestCase):

    def trag(self, t_1, t_2, rho_1=350.0, rho_2=350.0, n=3):
        return Laschentrag(
            Stift(Bolzengroesse.M16, 400e6), Laschenlagen(t_1, t_2),
            tuple(Lochwand(16.0, rho, False, n, 0.115, 0.0) for rho in (rho_1, rho_2)))

    def test_ein_bolzen_durch_drei_gleiche_hoelzer(self):
        """
        f_h = 0.082·0.84·350 = 24.11 in beiden, β = 1, Grunddicke
        √(400/24.11)·16^0.8 = 37.43 mm. Seitenholz: t_1,1 = 0.44·1.7071·37.43
        = 28.1, t_1,2 = 80.5; mit 60 mm k = √2·(0.6 + 0.4·31.9/52.4) = 1.193.
        Mittelholz: t_2,2 = 66.7 < 120. R = 0.73·0.825·2·1.193·7908 N.
        """
        t = self.trag(0.060, 0.120)
        self.assertAlmostEqual(t.beta, 1.0)
        self.assertAlmostEqual(t.t_knick, 28.1, delta=0.1)
        self.assertAlmostEqual(t.t_voll, 80.5, delta=0.1)
        self.assertAlmostEqual(t.t_voll_innen, 66.7, delta=0.1)
        self.assertAlmostEqual(t.k_aussen, 1.193, delta=0.001)
        self.assertAlmostEqual(t.k_innen, 2 ** 0.5, delta=1e-9)
        self.assertAlmostEqual(t.R / 1e3, 11.36, delta=0.02)

    def test_zwei_verschiedene_hoelzer(self):
        """Der Stab fester als die Laschen: β = 420/350 = 1.2, k_β = √(4.8/2.2) = 1.477."""
        t = self.trag(0.200, 0.200, rho_2=420.0)
        self.assertAlmostEqual(t.beta, 1.2, delta=1e-9)
        self.assertAlmostEqual(t.k_aussen, 1.477, delta=0.001)
        self.assertAlmostEqual(t.k_innen, 1.477, delta=0.001)

    def test_ohne_sprung_am_knick(self):
        """Am Knick gilt 0.6 von beiden Seiten; darunter geht es geradlinig gegen null."""
        knick = self.trag(0.060, 0.120).t_knick / 1e3
        voll = 2 ** 0.5
        self.assertAlmostEqual(self.trag(knick, 0.120).k_aussen, 0.6 * voll, delta=1e-9)
        self.assertAlmostEqual(self.trag(knick * 1.0001, 0.120).k_aussen, 0.6 * voll, delta=1e-3)
        self.assertAlmostEqual(self.trag(knick / 2.0, 0.120).k_aussen, 0.3 * voll, delta=1e-9)

    def test_das_mittelholz_zaehlt_wo_es_duenner_ist(self):
        t = self.trag(0.100, 0.0333)
        self.assertLess(t.k_innen, t.k_aussen)
        self.assertAlmostEqual(t.k_summe, 2.0 * t.k_innen, delta=1e-9)
        self.assertFalse(t.duktil)


class TestKraefte(unittest.TestCase):

    def test_die_lasche_sieht_den_stoss_von_der_anderen_seite(self):
        """In der Mitte des Stosses bekommt jede Lasche die Hälfte von V, N und M."""
        p, v = stoss(V=0.0)
        f = v.form()
        lasche, stab = f.bausteine(lambda rolle: Holzart.NADELHOLZ).stifte.hoelzer
        V, N, M = 6e3, 40e3, 2e3
        s = Schnittkraefte(N, V, M + V * f.z)
        mitte = lasche.schnitte(lasche.kraefte(s))[-1]
        self.assertAlmostEqual(mitte.N, N / 2.0, delta=1e-6)
        self.assertAlmostEqual(mitte.V, -V / 2.0, delta=1e-6)
        self.assertAlmostEqual(mitte.M, M / 2.0, delta=1e-6)
        hinten = stab.schnitte(stab.kraefte(s))[-1]
        self.assertAlmostEqual(hinten.N, N, delta=1e-6)
        self.assertAlmostEqual(hinten.V, V, delta=1e-6)


class TestZugstoss(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.p, cls.v = stoss(N=50.0)
        cls.ist = urteile(gerechnet(cls.p), cls.v)

    def test_die_bolzen(self):
        self.assertAlmostEqual(self.ist["Bolzen im Holz"], 6 * 11.36 / 50.0, delta=0.005)

    def test_die_lasche_biegt_sich_quer(self):
        """
        A = 60·(200 − 2·17) = 9960 mm². Zug 25 kN gegen 8·9960 = 79.7 kN, quer
        25·0.030 = 0.75 kNm gegen 14·60·9960/6 = 1.394 kNm: zusammen 0.852.
        """
        self.assertAlmostEqual(self.ist["Holz im Anschluss"], 1.0 / 0.852, delta=0.005)

    def test_nur_zug_reisst_nicht_quer(self):
        self.assertEqual(staende(gerechnet(self.p), self.v)["Querzug im Holz"], "ohne")


class TestEintrag(unittest.TestCase):

    def test_kein_nachweis_am_stahl(self):
        p, v = stoss(N=50.0)
        self.assertEqual(set(staende(gerechnet(p), v)),
                         {"Bolzen im Holz", "Holz im Anschluss", "Querzug im Holz"})

    def test_ohne_verstaerkung_bleibt_der_querzug_offen(self):
        p, v = stoss(V=3.0)
        self.assertEqual(staende(gerechnet(p), v)["Querzug im Holz"], "offen")

    def test_festere_laschen(self):
        """Zwei verschiedene Hölzer: der Bolzen trägt mehr als in zweimal C24."""
        p, v = stoss(laschen="GL28h", N=50.0)
        self.assertGreater(urteile(gerechnet(p), v)["Bolzen im Holz"], 6 * 11.36 / 50.0)

    def test_was_nicht_geht_steht_rot(self):
        for felder, bolzen, satz in (
                ({}, {"reihen": 1, "spalten": 1}, "mindestens zwei"),
                ({"h": 100.0}, {}, "zu nah am Rand"),
                ({}, {"abstaende": "eigene", "a_3": 60.0}, "Der Abstand a_3 ist für M16 zu klein")):
            with self.subTest(satz=satz):
                p, _ = stoss(felder=felder, bolzen=bolzen, V=5.0)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                self.assertIn(satz, str(grund))

    def test_das_bild(self):
        """Ansicht und Schnitt; die Lasche ragt um a_3 über die letzte Spalte hinaus."""
        p, v = stoss(N=50.0)
        z = zeichnung(p, v)
        self.assertEqual([s["titel"] for s in z["sichten"]],
                         ["Ansicht", "Schnitt durch die Bolzen"])
        t = masse(z)["t_L"]
        self.assertEqual(abs(t["bis"] - t["von"]), 60.0)


if __name__ == "__main__":
    unittest.main()
