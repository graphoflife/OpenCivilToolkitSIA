"""
Holz drückt auf Holz: gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012).

Eine Stütze C24 140 × 140 auf einer Schwelle C24 140 × 140 und ein Träger C24
140 × 240 auf einem Unterzug, wie sie die Maske vorgibt; dazu seine
Ausklinkung am Auflager.
"""

import unittest

from opencivil.projekt import Projekt
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

DRUCK = "Druck zwischen den Hölzern"
KERBE = "Querkraft an der Ausklinkung"


def druck(art, stoffe=("C24", "C24"), felder=None, **kraefte):
    """Ein Projekt mit einer Verbindung der Art und einer Kombination."""
    p = Projekt(name="Probe")
    holz = p.holz(stoffe[0]).kennung
    anderes = holz if stoffe[1] == stoffe[0] else p.holz(stoffe[1]).kennung
    v = p.verbindung("Druck", art=art, holz=holz, holz_2=anderes, **{art: felder or {}})
    v.kombination("GZT", **{"V": 0.0, **kraefte})
    return p, v


def traegt(art, thema=DRUCK, stoffe=("C24", "C24"), felder=None, stossartig=False):
    """Was die Verbindung trägt, kN: der Erfüllungsgrad unter 10 kN, mal 10."""
    kraft = {"N": -10.0} if art == "schwelle" else {"V": 10.0}
    p, v = druck(art, stoffe, felder, stossartig=stossartig, **kraft)
    return 10.0 * urteile(gerechnet(p), v)[thema]


def _grund(p, v):
    """Warum sie nicht rechnet -- rot."""
    grund, falsch = unfertig(p)[v.kennung]
    assert falsch
    return grund


class TestSchwelle(unittest.TestCase):

    def gleich(self, soll, **felder):
        self.assertAlmostEqual(traegt("schwelle", felder=felder), soll, delta=0.15)

    def test_mit_vorholz(self):
        """2.3 · 140 · 140 = 45.1 kN; darf es sich stärker eindrücken, 2.9: 56.8 kN."""
        self.gleich(45.1)
        self.gleich(56.8, eindrueckung="groesser")

    def test_ohne_vorholz_gilt_der_allgemeine_wert(self):
        """1.8 · 140 · 140 = 35.3 kN -- auch, wo es nur auf einer Seite fehlt."""
        self.gleich(35.3, v_l=0.0)
        self.gleich(35.3, v_r=99.0, eindrueckung="groesser")
        self.gleich(45.1, v_r=100.0)

    def test_nach_dem_anhang(self):
        """l_ef = 140 + 2 · 30 = 200: 1.5 · 140 · 200 = 42.0 kN, mit k_c,90 = 1.25 52.5 kN."""
        self.gleich(42.0, verfahren="anhang_c")
        self.gleich(52.5, verfahren="anhang_c", eindrueckung="groesser")
        # Die nächste Stütze steht näher als 2 · h_2 = 280 mm: k_c,90 = 1.
        self.gleich(42.0, verfahren="anhang_c", eindrueckung="groesser", l_1=270.0)
        # Ohne Vorholz links, und rechts nur l_1/2 = 20: l_ef = 160.
        self.gleich(33.6, verfahren="anhang_c", v_l=0.0, l_1=40.0)

    def test_die_schmalere_breite_zaehlt(self):
        """b_2 = 100: 2.3 · 100 · 140 = 32.2 kN."""
        self.gleich(32.2, b_2=100.0)

    def test_die_stirn_auf_hartem_holz(self):
        """Auf Eiche trägt die Schwelle 7.0 · 196 = 137 kN, die Stirn aus C24 0.8 · 12 · 196 = 188."""
        self.assertAlmostEqual(traegt("schwelle", stoffe=("C24", "D30")), 137.2, delta=0.3)
        # Nass und stossartig gehen beide mit: 0.8 · 1.4 = 1.12.
        self.assertAlmostEqual(traegt("schwelle", stossartig=True, felder={"feuchteklasse": "2"}),
                               45.08 * 1.12, delta=0.15)

    def test_zug_bleibt_offen(self):
        p, v = druck("schwelle", N=5.0)
        self.assertEqual(staende(gerechnet(p), v)[DRUCK], "offen")

    def test_eine_querkraft_steht_rot_da(self):
        p, v = druck("schwelle", V=5.0, N=-10.0)
        self.assertTrue("Querkraft" in _grund(p, v))


class TestAuflager(unittest.TestCase):

    def test_am_ende_des_traegers(self):
        """Ohne Überstand 1.8, der Unterzug mit Vorholz 2.3: der Träger zählt, 35.3 kN."""
        self.assertAlmostEqual(traegt("holzauflager"), 35.3, delta=0.1)
        # Mit 100 mm Überstand haben beide 2.3.
        self.assertAlmostEqual(traegt("holzauflager", felder={"ue": 100.0}), 45.1, delta=0.1)

    def test_brettschichtholz_hat_am_ende_denselben_wert_wie_mit_vorholz(self):
        """GL24h: 2.5 · 196 = 49.0 kN."""
        self.assertAlmostEqual(traegt("holzauflager", stoffe=("GL24h", "GL24h")), 49.0, delta=0.1)

    def test_auf_einer_stuetze_drueckt_nur_der_traeger_quer(self):
        """b_S = 100: 1.8 · 100 · 140 = 25.2 kN, die Stirn 0.8 · 12 · 14 000 = 134 kN."""
        self.assertAlmostEqual(traegt("holzauflager", felder={"unterlage": "stuetze", "b_S": 100.0}),
                               25.2, delta=0.1)

    def test_nach_dem_anhang(self):
        """Träger: l_ef = 140 + 0 + 30 = 170, 1.5 · 140 · 170 = 35.7; grösser erlaubt mal 1.5."""
        self.assertAlmostEqual(traegt("holzauflager", felder={"verfahren": "anhang_c"}), 35.7, delta=0.1)
        # Nun ist l_2 = 500 < 2 · 280: der Unterzug behält 1.5 · 140 · 200 = 42.0 kN.
        self.assertAlmostEqual(traegt("holzauflager", felder={
            "verfahren": "anhang_c", "eindrueckung": "groesser"}), 42.0, delta=0.1)
        self.assertAlmostEqual(traegt("holzauflager", felder={
            "verfahren": "anhang_c", "eindrueckung": "groesser", "l_2": 600.0}), 53.55, delta=0.1)

    def test_abheben_bleibt_offen_und_n_steht_rot_da(self):
        p, v = druck("holzauflager", V=-5.0)
        self.assertEqual(staende(gerechnet(p), v)[DRUCK], "offen")
        p, v = druck("holzauflager", V=5.0, N=3.0)
        self.assertTrue("Normalkraft" in _grund(p, v))

    def test_zu_lang_aufgelegt(self):
        p, v = druck("holzauflager", felder={"l": 200.0}, V=5.0)
        self.assertTrue("140 mm" in _grund(p, v))

    def test_ein_geaendertes_material(self):
        """Der allgemeine Wert kommt vom Material; wo ein anderer gilt, sagt es ein Hinweis."""
        for v_l, soll, gesagt in ((0.0, 19.6, False), (300.0, 45.08, True)):
            p, v = druck("schwelle", felder={"v_l": v_l}, N=-10.0)
            p.materialien[0].eigenstaendig = True
            p.materialien[0].name = "Fichte vom Hof"
            p.materialien[0].ueberschreibungen["f_c_90_d"] = 1.0
            daten = gerechnet(p)
            self.assertAlmostEqual(10.0 * urteile(daten, v)[DRUCK], soll, delta=0.1)
            self.assertIs("f_c,90,d auf 1.00 N/mm² geändert" in str(daten), gesagt)


class TestAusklinkung(unittest.TestCase):
    """140 × 240, 40 tief, c = 70 + 10 = 80: h_ef = 200, h_ef/h = 0.833, c/h = 0.333."""

    def traegt(self, **felder):
        return traegt("holzauflager", KERBE, felder={"ausklinkung": "unten", **felder})

    def test_unten(self):
        """
        √(25/240) = 0.3227; √(0.8333 − 0.6944) = 0.3727; 0.8 · 0.3333 ·
        √(1.2 − 0.6944) = 0.1896: k_red = 0.574. 0.574 · 1.5 · 140 · 200/1.5 = 16.07 kN.
        """
        self.assertAlmostEqual(self.traegt(), 16.07, delta=0.05)

    def test_brettschichtholz(self):
        """√(45/240) = 0.4330: k_red = 0.770, mal 1.8 · 140 · 200/1.5 = 25.88 kN."""
        self.assertAlmostEqual(traegt("holzauflager", KERBE, stoffe=("GL24h", "GL24h"),
                                      felder={"ausklinkung": "unten"}), 25.88, delta=0.05)

    def test_oben_ohne_minderung(self):
        """1.5 · 140 · 200/1.5 = 28.0 kN."""
        self.assertAlmostEqual(self.traegt(ausklinkung="oben"), 28.0, delta=0.05)

    def test_verstaerkt(self):
        """1.3 · (3/36 − 2/216) = 0.0963: 2 kN halten 20.8 kN, 10 kN mehr als der Rest mit 28.0."""
        self.assertAlmostEqual(self.traegt(verstaerkung="eigene", R_90=2.0), 20.77, delta=0.05)
        self.assertAlmostEqual(self.traegt(verstaerkung="eigene", R_90=10.0), 28.0, delta=0.05)

    def test_ausserhalb_der_tabelle_und_laubholz_bleiben_offen(self):
        for stoff, felder in (("C24", {"dh": 130.0}), ("C24", {"s": 30.0}), ("D30", {})):
            p, v = druck("holzauflager", (stoff, stoff), {"ausklinkung": "unten", **felder}, V=5.0)
            self.assertEqual(staende(gerechnet(p), v)[KERBE], "offen")

    def test_ohne_ausklinkung_kein_nachweis(self):
        p, v = druck("holzauflager", V=5.0)
        self.assertEqual(list(urteile(gerechnet(p), v)), [DRUCK])


class TestBild(unittest.TestCase):

    def test_die_masse(self):
        p, v = druck("schwelle", N=-10.0)
        self.assertEqual(masse(zeichnung(p, v))["h_2"]["wert"], 140.0)
        for felder in ({}, {"ausklinkung": "unten"}, {"ausklinkung": "oben", "unterlage": "stuetze"}):
            p, v = druck("holzauflager", felder=felder, V=10.0)
            gezeichnet = masse(zeichnung(p, v))
            self.assertEqual(gezeichnet["h"]["wert"], 240.0)
            self.assertIs("Δh" in gezeichnet, bool(felder))


if __name__ == "__main__":
    unittest.main()
