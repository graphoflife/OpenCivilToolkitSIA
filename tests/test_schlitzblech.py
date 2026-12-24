"""
Das Schlitzblech gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012).

Der Zugstab GL24h 160 × 240 mit zwölf Stabdübeln ⌀12 und einem Blech 8 × 200
(Plan vom 2026-12-22) und der Balken C24 140 × 240 mit vier übereinander.
"""

import math
import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.mittel.stabduebel import (
    Holzlagen, Lochwand, Schlitztrag, Stabduebelgroesse, Stift, verschiebungsmodul,
)
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

EIGENE = {"abstaende": "eigene", "a_1": 84.0, "a_2": 60.0, "a_3": 90.0}


def schlitzblech(sorte="GL24h", stabduebel=None, stossartig=False, felder=None, **kraefte):
    """Ein Projekt mit einem Schlitzblech, das Blech aus S235, und einer Kombination."""
    p = Projekt(name="Probe")
    v = p.verbindung("Knoten", art="schlitzblech", stahl_blech=p.baustahl("S235").kennung,
                     holz=p.holz(sorte).kennung,
                     schlitzblech={**(felder or {}), "stabduebel": stabduebel or {}})
    v.kombination("GZT", **{"V": 0.0, **kraefte}, stossartig=stossartig)
    return p, v


def zugstab(**felder):
    return schlitzblech(stabduebel=EIGENE, felder=felder, N=120.0)


def balken(a_2=48.0, **felder):
    """Vier Stabdübel übereinander, 100 mm hinter dem Gelenk, V = 12 kN."""
    return schlitzblech("C24", V=12.0, felder={"b": 140.0, "u": 10.0, **felder}, stabduebel={
        **EIGENE, "a_2": a_2, "reihen": 4, "spalten": 1})


class TestStabduebel(unittest.TestCase):

    def trag(self, lagen, alpha=0.0, n=4):
        stift = Stift(Stabduebelgroesse.D12, 360e6)
        return Schlitztrag(stift, lagen, (Lochwand(12.0, 380.0, False, n, 0.084, alpha),))

    def test_ein_stabduebel_am_schlitzblech(self):
        t = self.trag(Holzlagen(1, 0.075, 0.0))
        self.assertAlmostEqual(t.M_u, 69071, delta=1)
        self.assertAlmostEqual(t.k_red, 0.796, delta=0.001)
        self.assertAlmostEqual(12 * t.R / 1e3, 133.0, delta=0.3)
        self.assertTrue(t.duktil)

    def test_quer_zur_faser_traegt_er_weniger(self):
        lagen = Holzlagen(1, 0.075, 0.0)
        werte = [self.trag(lagen, math.radians(w), 1).R for w in (0, 30, 60, 90)]
        self.assertEqual(werte, sorted(werte, reverse=True))

    def test_hinter_dem_seitenholz_gibt_es_nicht_fuer_jede_teilung_eine_formel(self):
        self.assertFalse(self.trag(Holzlagen(2, 0.040, 0.080)).ohne_formel)
        self.assertTrue(self.trag(Holzlagen(2, 0.055, 0.070)).ohne_formel)

    def test_zwei_bleche_tragen_mehr_als_eines(self):
        eines = self.trag(Holzlagen(1, 0.090, 0.0)).R
        zwei = self.trag(Holzlagen(2, 0.0425, 0.085)).R
        self.assertGreater(zwei, 1.3 * eines)

    def test_verschiebungsmodul(self):
        """Zwölf Stabdübel mit je zwei Fugen: 191.8 kN/mm."""
        self.assertAlmostEqual(24 * verschiebungsmodul(12.0, 380.0) / 1e3, 191.8, delta=0.1)


class TestZugstab(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.p, cls.v = zugstab()
        cls.ist = urteile(gerechnet(cls.p), cls.v)

    def test_die_stabduebel(self):
        self.assertAlmostEqual(self.ist["Stabdübel im Holz"], 133.0 / 120.0, delta=0.006)

    def test_das_holz(self):
        """Der Block: an der Stirn 172.8 kN auf Zug, mehr als seine Flanken auf Abscheren."""
        self.assertAlmostEqual(self.ist["Holz im Anschluss"], 172.8 / 120.0, delta=0.006)

    def test_das_blech(self):
        self.assertAlmostEqual(self.ist["Lochleibung"], 66.4 / 10.0, delta=0.01)
        self.assertAlmostEqual(self.ist["Riss durch die Löcher"], 333.8 / 120.0, delta=0.01)
        self.assertAlmostEqual(self.ist["Spannung im Blech"], 358.1 / 120.0, delta=0.01)

    def test_nur_zug_reisst_nicht_quer(self):
        self.assertEqual(staende(gerechnet(self.p), self.v)["Querzug im Holz"], "ohne")

    def test_feuchtes_holz_traegt_weniger(self):
        p, v = zugstab(feuchteklasse="2")
        ist = urteile(gerechnet(p), v)
        self.assertAlmostEqual(ist["Stabdübel im Holz"], 0.8 * 133.0 / 120.0, delta=0.006)
        self.assertAlmostEqual(ist["Spannung im Blech"], self.ist["Spannung im Blech"], delta=0.001)

    def test_stossartig_traegt_es_mehr(self):
        p, v = schlitzblech(stabduebel=EIGENE, stossartig=True, N=120.0)
        self.assertGreater(urteile(gerechnet(p), v)["Holz im Anschluss"],
                           self.ist["Holz im Anschluss"])


class TestBalken(unittest.TestCase):

    def test_das_moment_bis_zu_den_stabduebeln(self):
        """Der äusserste: F_x = 7.50, F_z = 3.0, also 8.08 kN unter 21.8°; R = 11.96 kN."""
        p, v = balken()
        self.assertAlmostEqual(urteile(gerechnet(p), v)["Stabdübel im Holz"], 11.96 / 8.08,
                               delta=0.01)

    def test_ein_moment_am_gelenk_zaehlt_dazu(self):
        """V = 12 kN bei z = 100 mm und 1.2 kNm am Gelenk ohne V geben denselben Anteil des Moments."""
        p, v = balken()
        [k] = v.kombinationen
        mit_v = urteile(gerechnet(p), v)["Stabdübel im Holz"]
        k.V, k.M = 0.0, 1.2
        nur_m = urteile(gerechnet(p), v)["Stabdübel im Holz"]
        self.assertGreater(nur_m, mit_v)
        k.V, k.M = 12.0, -1.2
        self.assertGreater(urteile(gerechnet(p), v)["Stabdübel im Holz"], nur_m)

    def test_nahe_am_rand_verlangt_der_querzug_eine_verstaerkung(self):
        """Nie «erfüllt» ohne Quelle: erst ein Widerstand macht aus offen ein Urteil."""
        niedrig = {"h": 400.0, "lage": "eigene", "a_o": 60.0}
        p, v = balken(**niedrig)
        self.assertEqual(staende(gerechnet(p), v)["Querzug im Holz"], "offen")
        p, v = balken(**niedrig, verstaerkung="eigene", R_90=30.0)
        self.assertEqual(staende(gerechnet(p), v)["Querzug im Holz"], "erfuellt")
        p, v = balken(**niedrig, verstaerkung="eigene", R_90=1.0)
        self.assertEqual(staende(gerechnet(p), v)["Querzug im Holz"], "verfehlt")


class TestEintrag(unittest.TestCase):

    def grund(self, p, v):
        [(satz, falsch)] = unfertig(p).values()
        self.assertTrue(falsch)
        return satz

    def test_zu_kleine_abstaende(self):
        p, v = schlitzblech(stabduebel={**EIGENE, "a_3": 50.0}, N=60.0)
        self.assertIn("a_3", self.grund(p, v))
        self.assertEqual(masse(zeichnung(p, v))["a_3"]["mindestens"], 84.0)

    def test_unter_druck_darf_das_hirnholz_naeher_sein(self):
        p, v = schlitzblech(stabduebel={**EIGENE, "a_3": 60.0}, N=-60.0)
        self.assertEqual(unfertig(p), {})

    def test_ein_stabduebel_allein_haelt_nicht(self):
        p, v = schlitzblech(stabduebel={"reihen": 1, "spalten": 1}, N=10.0)
        self.assertIn("mindestens zwei", self.grund(p, v))

    def test_das_blech_passt_in_den_schlitz_und_daneben_bleibt_holz(self):
        self.assertIn("Schlitz", self.grund(*zugstab(t=12.0)))
        self.assertIn("kein Holz", self.grund(*zugstab(b=30.0, bleche="3")))

    def test_ohne_holz_fehlt_es_nur(self):
        p, v = zugstab()
        v.holz = ""
        [(_, falsch)] = unfertig(p).values()
        self.assertFalse(falsch)

    def test_ein_wechsel_der_art_aendert_keine_zahl(self):
        p, v = zugstab()
        vorher = p.als_dict()
        v.art = type(v.art)("fahnenblech")
        v.art = type(v.art)("schlitzblech")
        self.assertEqual(p.als_dict(), vorher)

    def test_ein_fahnenblech_sagt_dass_es_kein_moment_traegt(self):
        p = Projekt.beispiel()
        v = p.verbindungen[0]
        v.kombinationen[0].M = 5.0
        [(satz, falsch)] = unfertig(p).values()
        self.assertTrue(falsch)
        self.assertIn("Moment", satz)

    def test_mehrere_bleche_im_bild(self):
        p, v = zugstab(b=200.0, bleche="2")
        m = masse(zeichnung(p, v))
        self.assertAlmostEqual(abs(m["t_1"]["von"] - m["t_1"]["bis"]), 45.0)
        self.assertAlmostEqual(abs(m["t_2"]["von"] - m["t_2"]["bis"]), 90.0)


if __name__ == "__main__":
    unittest.main()
