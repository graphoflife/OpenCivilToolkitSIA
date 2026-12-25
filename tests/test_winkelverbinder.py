"""
Winkel zwischen zwei Hölzern gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012, 2.2.1 und Anhang D.2).

Ein Holz 100 × 200 quer auf 140 × 200, beide C24, mit zwei Winkeln zu R_k = 6 kN gegen
Abheben und 4 kN längs, wie sie die Maske vorgibt.
"""

import unittest

from opencivil.projekt import Projekt
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

WINKEL, DRUCK, QUERZUG = "Formteil nach Datenblatt", "Druck zwischen den Hölzern", "Querzug im Holz"
VERSTAERKT = {"verstaerkung": "eigene", "R_90": 5.0}


def winkel(felder=None, unten="C24", stossartig=False, **kraefte):
    """Ein Projekt mit Winkeln aus einem erfundenen Datenblatt, und einer Kombination."""
    p = Projekt(name="Probe")
    oben = p.holz("C24").kennung
    v = p.verbindung("Winkel", art="winkelverbinder", holz=oben,
                     holz_2=oben if unten == "C24" else p.holz(unten).kennung,
                     winkelverbinder={"datenblatt": "Muster", **(felder or {})})
    v.kombination("GZT", stossartig=stossartig, **{"V": 0.0, **kraefte})
    return p, v


def grade(**k):
    p, v = winkel(**k)
    return urteile(gerechnet(p), v)


def stand(**k):
    p, v = winkel(**k)
    return staende(gerechnet(p), v)


class TestWinkel(unittest.TestCase):

    def test_zwei_tragen_doppelt(self):
        """2 · 6/1.7 = 7.06 kN gegen 4; einer allein 3.53."""
        self.assertAlmostEqual(grade(V=-4.0)[WINKEL], 7.059 / 4.0, delta=0.01)
        self.assertAlmostEqual(grade(V=-4.0, felder={"anzahl": "1"})[WINKEL], 3.529 / 4.0, delta=0.01)

    def test_feucht_und_stossartig(self):
        self.assertAlmostEqual(grade(V=-4.0, felder={"feuchteklasse": "3"})[WINKEL], 0.6 * 7.059 / 4.0, delta=0.01)
        self.assertAlmostEqual(grade(V=-4.0, stossartig=True)[WINKEL], 1.4 * 7.059 / 4.0, delta=0.01)

    def test_abheben_und_schub_zusammen(self):
        """4/7.06 + 1/4.71 = 0.567 + 0.213 = 0.779, in beiden Richtungen längs."""
        for N in (1.0, -1.0):
            self.assertAlmostEqual(grade(V=-4.0, N=N)[WINKEL], 1 / 0.779, delta=0.01)

    def test_nach_unten_traegt_das_holz(self):
        """100 × 140 mm · 1.8 N/mm² = 25.2 kN gegen 12; die Winkel und der Querzug bleiben aus."""
        self.assertAlmostEqual(grade(V=12.0)[DRUCK], 2.1, delta=0.01)
        ist = stand(V=12.0)
        self.assertEqual((ist[WINKEL], ist[QUERZUG]), ("ohne", "ohne"))

    def test_das_schwaechere_holz_zaehlt(self):
        """Auf Eiche bleibt es beim oberen Holz aus C24."""
        self.assertAlmostEqual(grade(V=12.0, unten="D30")[DRUCK], 2.1, delta=0.01)

    def test_ohne_widerstand_bleibt_es_offen(self):
        for k in ({"V": -2.0, "felder": {"R_auf": 0.0}}, {"V": 5.0, "N": 1.0, "felder": {"R_H": 0.0}},
                  {"V": -2.0, "felder": {"datenblatt": ""}}):
            with self.subTest(k):
                self.assertEqual(stand(**k)[WINKEL], "offen")


class TestQuerzug(unittest.TestCase):

    def test_beide_hoelzer(self):
        """
        Oben a/h = 80/200: 1 − 3 · 0.16 + 2 · 0.064 = 0.648. Unten 60/200: 1 − 0.27 + 0.054 = 0.784,
        also 3.136 kN gegen 5.
        """
        self.assertEqual(stand(V=-4.0)[QUERZUG], "offen")
        self.assertAlmostEqual(grade(V=-4.0, felder=VERSTAERKT)[QUERZUG], 5.0 / 3.136, delta=0.01)
        self.assertAlmostEqual(grade(V=-4.0, felder={**VERSTAERKT, "z_u": 140.0})[QUERZUG], 5.0 / 2.592, delta=0.01)


class TestEintrag(unittest.TestCase):

    def test_was_nicht_geht_steht_rot(self):
        for felder, satz in (({"z_o": 210.0}, "Der oberste Nagel sitzt über dem oberen Holz: höchstens 200 mm"),
                             ({"h_2": 50.0}, "Die Nägel schauen unten aus dem unteren Holz: höchstens 50 mm")):
            with self.subTest(satz=satz):
                [(grund, falsch)] = unfertig(winkel(felder, V=5.0)[0]).values()
                self.assertTrue(falsch)
                self.assertIn(satz, str(grund))

    def test_ein_einzelner_sagt_was_er_braucht(self):
        satz = "Ein einzelner Winkel zieht neben der Mitte"
        self.assertIn(satz, str(gerechnet(winkel({"anzahl": "1"}, V=-2.0)[0])))
        self.assertNotIn(satz, str(gerechnet(winkel(V=-2.0)[0])))

    def test_das_bild(self):
        """Im Schnitt je Winkel zwei Schenkel."""
        for anzahl, schenkel in (("1", 2), ("2", 4)):
            z = zeichnung(*winkel({"anzahl": anzahl}, V=5.0))
            m = masse(z)
            for zeichen, mm in (("z_o", 80.0), ("z_u", 60.0), ("h", 200.0), ("h_2", 200.0), ("b_2", 140.0)):
                self.assertAlmostEqual(m[zeichen]["bis"] - m[zeichen]["von"], mm)
            self.assertEqual(sum(t["rolle"] == "blech" for t in z["sichten"][1]["teile"]), schenkel)


if __name__ == "__main__":
    unittest.main()
