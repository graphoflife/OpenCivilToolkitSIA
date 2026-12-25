"""
Ein Balkenschuh gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012, 2.2.1 und Anhang D.2).

Der Nebenträger 100 × 200 am Hauptträger 140 × 240, beide C24, oben bündig, im
Schuh von 150 mm mit R_ab,k = 20 kN, wie ihn die Maske vorgibt.
"""

import unittest

from opencivil.projekt import Projekt
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

SCHUH, DRUCK, QUERZUG = "Formteil nach Datenblatt", "Druck zwischen den Hölzern", "Querzug im Holz"


def schuh(felder=None, stossartig=False, **kraefte):
    """Ein Projekt mit einem Balkenschuh aus einem erfundenen Datenblatt, und einer Kombination."""
    p = Projekt(name="Probe")
    holz = p.holz("C24").kennung
    v = p.verbindung("Schuh", art="balkenschuh", holz=holz, holz_2=holz,
                     balkenschuh={"datenblatt": "Muster", **(felder or {})})
    v.kombination("GZT", stossartig=stossartig, **{"V": 0.0, **kraefte})
    return p, v


def grade(**k):
    p, v = schuh(**k)
    return urteile(gerechnet(p), v)


def stand(**k):
    p, v = schuh(**k)
    return staende(gerechnet(p), v)


class TestWiderstand(unittest.TestCase):

    def test_kennzeichnend(self):
        """20/1.7 = 11.76 kN gegen 8; in der Feuchteklasse 2 mal 0.8, stossartig mal 1.4."""
        self.assertAlmostEqual(grade(V=8.0)[SCHUH], 11.765 / 8.0, delta=0.01)
        self.assertAlmostEqual(grade(V=8.0, felder={"feuchteklasse": "2"})[SCHUH], 9.412 / 8.0, delta=0.01)
        self.assertAlmostEqual(grade(V=8.0, stossartig=True)[SCHUH], 16.47 / 8.0, delta=0.01)

    def test_ein_bemessungswert_bleibt(self):
        felder = {"wert": "bemessung", "R_ab": 12.0}
        for mehr in ({}, {"feuchteklasse": "2"}):
            self.assertAlmostEqual(grade(V=8.0, felder={**felder, **mehr})[SCHUH], 1.5, delta=0.01)

    def test_zwei_richtungen_zusammen(self):
        """5/11.76 + 2/(6/1.7) = 0.425 + 0.567 = 0.992."""
        self.assertAlmostEqual(grade(V=5.0, N=2.0, felder={"R_N": 6.0})[SCHUH], 1 / 0.992, delta=0.01)

    def test_ohne_widerstand_bleibt_es_offen(self):
        for k in ({"V": -2.0}, {"V": 5.0, "N": 1.0}, {"V": 5.0, "felder": {"R_ab": 0.0}},
                  {"V": 5.0, "felder": {"datenblatt": " "}}):
            with self.subTest(k):
                self.assertEqual(stand(**k)[SCHUH], "offen")

    def test_nur_druck_geht_nicht_durch_den_schuh(self):
        """100 × 200 mm · 1.8 N/mm² = 36 kN gegen 10."""
        self.assertEqual(stand(N=-10.0)[SCHUH], "ohne")
        self.assertAlmostEqual(grade(N=-10.0)[DRUCK], 3.6, delta=0.01)


class TestQuerzug(unittest.TestCase):

    def test_hoch_genug(self):
        """(40 + 130)/240 = 0.71: ab 0.7 braucht es nichts. 5 mm tiefer schon."""
        self.assertEqual(stand(V=8.0)[QUERZUG], "ohne")
        self.assertEqual(stand(V=8.0, felder={"z_o": 125.0})[QUERZUG], "offen")

    def test_verstaerkt(self):
        """a/h = 120/240: 1 − 3 · 0.25 + 2 · 0.125 = 0.5, also 4 kN gegen 6."""
        felder = {"z_o": 80.0, "verstaerkung": "eigene", "R_90": 6.0}
        self.assertAlmostEqual(grade(V=8.0, felder=felder)[QUERZUG], 1.5, delta=0.01)

    def test_abheben_reisst_beide(self):
        """
        Der Nebenträger bis zum obersten Nagel, 130/200 = 0.65: 1 − 1.2675 + 0.54925 = 0.2818.
        Der Hauptträger bis zum untersten, 180/240 = 0.75: nichts. Also 0.563 kN gegen 2.
        """
        felder = {"R_auf": 9.0, "verstaerkung": "eigene", "R_90": 2.0}
        self.assertAlmostEqual(grade(V=-2.0, felder=felder)[QUERZUG], 2.0 / 0.5635, delta=0.02)


class TestEintrag(unittest.TestCase):

    def test_was_nicht_geht_steht_rot(self):
        for felder, satz in (
                ({"o": 60.0}, "Der Nebenträger reicht 20 mm unter den Hauptträger"),
                ({"h_S": 210.0}, "Der Schuh ist höher als der Nebenträger: höchstens 200 mm"),
                ({"z_o": 160.0}, "Der oberste Nagel sitzt über dem Schuh: höchstens 150 mm"),
                ({"z_u": 140.0}, "Der unterste Nagel sitzt über dem obersten")):
            with self.subTest(satz=satz):
                p, _ = schuh(felder, V=5.0)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                self.assertIn(satz, str(grund))

    def test_ein_niedriger_schuh_sagt_dass_er_nicht_haelt(self):
        satz = "Der Schuh reicht über 50 % der Höhe"
        self.assertIn(satz, str(gerechnet(schuh({"h_S": 100.0, "z_o": 80.0}, V=5.0)[0])))
        self.assertNotIn("Der Schuh reicht über", str(gerechnet(schuh(V=5.0)[0])))

    def test_das_bild(self):
        p, v = schuh(V=5.0)
        z = zeichnung(p, v)
        m = masse(z)
        for zeichen, mm in (("h_S", 150.0), ("h", 200.0), ("h_2", 240.0), ("z_o", 130.0), ("z_u", 20.0)):
            self.assertAlmostEqual(m[zeichen]["bis"] - m[zeichen]["von"], mm)
        self.assertTrue(all(any(t["rolle"] == "blech" for t in s["teile"]) for s in z["sichten"]))


if __name__ == "__main__":
    unittest.main()
