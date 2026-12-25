"""
Schräge Vollgewindeschrauben: gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012, 6.5.3).

Zwei gekreuzte Paare ⌀ 8 unter 45° zwischen einem Nebenträger 140 × 200 und
einem Hauptträger 140 × 240 aus C24, je 120 mm Gewinde in beiden.
"""

import math
import unittest

from opencivil.verbindungen.mittel.vollgewinde import f_ax_k, f_v_alpha
from tests.test_druckstoss import _grund, druck
from tests.test_verbindung_app import gerechnet, masse, staende, urteile, zeichnung

GEWINDE, STAHL = "Gewinde im Holz", "Zug und Knicken der Schrauben"
FUGE, QUERZUG = "Druck zwischen den Hölzern", "Querzug im Holz"
PAARE = {"alpha": 45.0, "l_1": 120.0, "l_2": 120.0, "spalten": 2, "a_y": 56.0, "c": 12.0,
         "produkt": "datenblatt", "datenblatt": "Zulassung"}
ZUG = {**PAARE, "stellung": "zug"}
HOCH = {**PAARE, "h": 400.0, "h_2": 440.0, "b_2": 160.0, "l_1": 160.0, "l_2": 160.0}


def rechnen(felder, stoffe=("C24", "C24"), **last):
    p, v = druck("vollgewinde", stoffe, felder, **last)
    return gerechnet(p), v


def traegt(felder, thema=GEWINDE, **last):
    """Welche Querkraft die Verbindung trägt, kN: der Erfüllungsgrad unter 10 kN, mal 10."""
    return 10.0 * urteile(*rechnen(felder, V=10.0, **last))[thema]


class TestGewinde(unittest.TestCase):

    def test_die_festigkeiten(self):
        """0.52 · 8^-0.5 · 120^-0.1 · 350^0.8 = 12.35; unter 45° 0.62 · 12.35/(π · 1.1) = 2.22 N/mm²."""
        self.assertAlmostEqual(f_ax_k(8.0, 120.0, 350.0), 12.35, delta=0.01)
        self.assertAlmostEqual(f_v_alpha(12.35, 45.0), 2.216, delta=0.001)
        self.assertAlmostEqual(f_ax_k(6.0, 120.0, 350.0), 12.35 * 0.75 * math.sqrt(8.0 / 6.0), delta=0.01)

    def test_gekreuzt(self):
        """π · 8 · 120 · 2.216 = 6.68 kN, in der Gruppe 6.68 · 4^-0.1 = 5.82: 4 · 5.82 · sin 45° = 16.5 kN."""
        self.assertAlmostEqual(traegt(PAARE), 16.46, delta=0.06)

    def test_das_kuerzere_gewinde_zaehlt(self):
        """95 mm im Hauptträger, rechtwinklig zur Faser: 0.62 · 12.65 · 8 · 95 · 4^-0.1 = 5.19 kN: 14.7 kN."""
        self.assertAlmostEqual(traegt({**PAARE, "l_2": 95.0}), 14.67, delta=0.06)

    def test_nur_auf_zug(self):
        """Zwei Schrauben: 2 · 6.68 · 2^-0.1 · sin 45° = 8.82 kN."""
        self.assertAlmostEqual(traegt(ZUG), 8.82, delta=0.06)

    def test_zwei_reihen(self):
        """Acht Schrauben: 8 · 6.68 · 8^-0.1 · sin 45° = 30.7 kN."""
        felder = {**PAARE, "h": 300.0, "h_2": 340.0, "reihen": 2, "a_z": 80.0}
        self.assertAlmostEqual(traegt(felder), 30.71, delta=0.06)

    def test_feucht_und_stossartig(self):
        self.assertAlmostEqual(traegt({**PAARE, "feuchteklasse": "2"}), 16.46 * 0.8, delta=0.06)
        self.assertAlmostEqual(traegt(PAARE, stossartig=True), 16.46 * 1.4, delta=0.06)

    def test_mit_normalkraft(self):
        """Ein Paar unter 30°: 5/(2 · 0.5) + 2/(2 · 0.866) = 6.15 kN in der einen, 3.85 in der anderen."""
        p, v = druck("vollgewinde", V=5.0, N=2.0)
        k = v.form().bausteine().kraefte(5e3, 2e3)
        self.assertAlmostEqual(k.zug, 6155.0, delta=1.0)
        self.assertAlmostEqual(k.druck, 3845.0, delta=1.0)

    def test_im_gleichgewicht(self):
        """Die Schrauben und der Druck in der Fuge geben zusammen V und N."""
        for felder in ({}, {"spalten": 3, "reihen": 2}, {"stellung": "zug", "spalten": 2}):
            _, v = druck("vollgewinde", felder=felder, V=5.0)
            s = v.form().bausteine()
            for V, N in ((5e3, 0.0), (5e3, 2e3), (4e3, -3e3)):
                k = s.kraefte(V, N)
                hoch, quer = math.sin(s.alpha), math.cos(s.alpha)
                self.assertAlmostEqual(s.je_richtung * (k.zugschraube - k.druckschraube) * hoch, V, places=6)
                self.assertAlmostEqual(
                    s.je_richtung * (k.zugschraube + k.druckschraube) * quer - k.kontakt, N, places=6)


class TestSchraubeUndFuge(unittest.TestCase):

    def test_nur_nach_norm_bleibt_offen(self):
        self.assertEqual(staende(*rechnen({}, V=5.0))[STAHL], "offen")

    def test_ohne_quelle_bleibt_offen(self):
        self.assertEqual(staende(*rechnen({**PAARE, "datenblatt": " "}, V=5.0))[STAHL], "offen")

    def test_nach_datenblatt(self):
        """10/(4 · sin 45°) = 3.54 kN: gegen 12 kN Zug und 7 kN Knicken zählt das Knicken, 1.98."""
        self.assertAlmostEqual(urteile(*rechnen(PAARE, V=10.0))[STAHL], 1.98, delta=0.01)
        self.assertAlmostEqual(urteile(*rechnen({**PAARE, "R_t": 5.0}, V=10.0))[STAHL], 1.41, delta=0.01)

    def test_der_druck_in_der_fuge(self):
        """V/tan 45° = 10 kN gegen 1.8 · 140 · 200 = 50.4 kN; 4 kN Zug entlasten auf 6 kN."""
        self.assertAlmostEqual(urteile(*rechnen(ZUG, V=10.0))[FUGE], 5.04, delta=0.01)
        self.assertAlmostEqual(urteile(*rechnen(ZUG, V=10.0, N=4.0))[FUGE], 8.4, delta=0.01)

    def test_gekreuzt_braucht_sie_ihn_nicht(self):
        self.assertNotIn(FUGE, urteile(*rechnen(PAARE, V=10.0)))

    def test_abheben_und_klaffen(self):
        self.assertEqual(staende(*rechnen(ZUG, V=-2.0))[FUGE], "verfehlt")
        self.assertEqual(staende(*rechnen(ZUG, V=2.0, N=3.0))[FUGE], "verfehlt")
        self.assertEqual(staende(*rechnen(PAARE, V=-2.0))[GEWINDE], "erfuellt")

    def test_nur_druck_belastet_keine_schraube(self):
        ist = staende(*rechnen(ZUG, V=0.0, N=-5.0))
        self.assertEqual((ist[GEWINDE], ist[STAHL], ist[FUGE]), ("ohne", "ohne", "erfuellt"))


class TestQuerzug(unittest.TestCase):

    def test_ueber_die_ganze_hoehe_braucht_es_nichts(self):
        self.assertEqual(staende(*rechnen(PAARE, V=5.0))[QUERZUG], "ohne")

    def test_im_hohen_traeger_bleibt_er_offen(self):
        self.assertEqual(staende(*rechnen(HOCH, V=5.0))[QUERZUG], "offen")

    def test_mit_verstaerkung(self):
        """a = 200 + 56.6 = 256.6, a/h = 0.641: 10 · 0.293 = 2.93 kN gegen 8 kN."""
        felder = {**HOCH, "verstaerkung": "eigene", "R_90": 8.0}
        self.assertAlmostEqual(urteile(*rechnen(felder, V=10.0))[QUERZUG], 2.73, delta=0.02)


class TestGrenzen(unittest.TestCase):

    def grund(self, felder, **last):
        return _grund(*druck("vollgewinde", felder=felder, **{"V": 5.0, **last}))

    def test_durch_das_hirnholz(self):
        self.assertIn("100 mm", self.grund({**PAARE, "l_1": 95.0}))
        self.assertIn("Feuchteklasse 3", self.grund({**PAARE, "feuchteklasse": "3"}))
        self.assertIn("80 mm", self.grund({**PAARE, "produkt": "norm", "spalten": 1, "c": 60.0}))

    def test_die_abstaende(self):
        """Nach der Norm 7 · 8 = 56 mm, übereinander 56/cos 45° = 80 mm."""
        self.assertIn("56 mm", self.grund({"c": 55.0}))
        self.assertIn("68 mm", self.grund({**PAARE, "a_x": 56.0, "c": 12.0, "a_y": 60.0}))
        self.assertIn("80 mm", self.grund({**PAARE, "h": 300.0, "h_2": 340.0, "reihen": 2, "a_z": 79.0}))

    def test_die_dicke(self):
        self.assertIn("96 mm", self.grund({**PAARE, "b_2": 90.0}))

    def test_keine_schaut_heraus(self):
        self.assertIn("Nebenträger", self.grund({**PAARE, "l_1": 150.0}))
        self.assertIn("hinten", self.grund({**PAARE, "l_2": 200.0, "h_2": 500.0, "o": 100.0}))
        self.assertIn("oben", self.grund({**PAARE, "l_2": 150.0}))
        self.assertIn("unten", self.grund({**PAARE, "h_2": 180.0}))

    def test_zu_nah_am_rand(self):
        """68 mm zwischen den äussersten: in 130 mm bleiben 31 mm, es braucht 32."""
        self.assertIn("32 mm", self.grund({**PAARE, "b": 130.0}))

    def test_ein_moment_traegt_sie_nicht(self):
        self.assertIn("Moment", self.grund(PAARE, M=1.0))


class TestBild(unittest.TestCase):

    def test_je_schraube_ein_streifen_und_ein_punkt(self):
        for felder, zahl in ((PAARE, 4), (ZUG, 2)):
            p, v = druck("vollgewinde", felder=felder, V=5.0)
            ansicht, fuge = zeichnung(p, v)["sichten"]
            je_reihe = 2 if zahl == 4 else 1
            self.assertEqual(sum(t["rolle"] == "schraube" for t in ansicht["teile"]), je_reihe)
            self.assertEqual(sum("kreis" in t for t in fuge["teile"]), zahl)

    def test_ein_zu_kleiner_abstand_steht_rot(self):
        p, v = druck("vollgewinde", felder={"c": 40.0}, V=5.0)
        self.assertAlmostEqual(masse(zeichnung(p, v))["c"]["mindestens"], 56.0)


if __name__ == "__main__":
    unittest.main()
