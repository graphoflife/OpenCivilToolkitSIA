"""
Holzstütze und Schwelle auf Beton gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012, SIA 262:2025).
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

HOLZ, UNTEN, HALT = "Druck im Holz", "Druck auf Mörtel und Beton", "Querkraft und Abheben am Holz"


def verbindung(art, N=-100.0, V=0.0, M=0.0, stossartig=False, **felder):
    p = Projekt("Holz auf Beton")
    v = p.verbindung("Fuss", art=art, holz=p.holz("C24").kennung, beton=p.beton("C25/30").kennung,
                     stahl_blech=p.baustahl("S235").kennung, **{art: felder})
    v.kombination("GZT", N=N, V=V, M=M, stossartig=stossartig)
    return p, v


def grade(art, **angaben):
    p, v = verbindung(art, **angaben)
    return urteile(gerechnet(p), v)


def stand(art, **angaben):
    p, v = verbindung(art, **angaben)
    return staende(gerechnet(p), v)


#: f_cd des Mörtels mit f_ck = 50: η_fc = (40/50)^(1/3); 0.6 davon trägt er. N/mm².
MOERTEL = 0.6 * (40.0 / 50.0) ** (1.0 / 3.0) * 50.0 / 1.5


class TestStuetze(unittest.TestCase):

    def test_die_stirn_traegt_auf_stahl_die_ganze_festigkeit(self):
        """140 × 140 mit f_c,0,d = 12 N/mm²: 235.2 kN, ohne den Beiwert 0.8 für Holz auf Holz."""
        self.assertAlmostEqual(grade("holzstuetze")[HOLZ], 235.2 / 100.0, delta=0.01)

    def test_feuchtes_und_gestossenes_holz(self):
        eins = grade("holzstuetze")[HOLZ]
        self.assertAlmostEqual(grade("holzstuetze", feuchteklasse="2")[HOLZ], 0.8 * eins, delta=0.01)
        self.assertAlmostEqual(grade("holzstuetze", stossartig=True)[HOLZ], 1.4 * eins, delta=0.02)

    def test_die_platte_verteilt_den_druck(self):
        """Der Mörtel ist schwächer als der umschnürte Beton; c = t · √(f_yd/(3f))."""
        c = 5.0 * math.sqrt(235.0 / 1.05 / (3.0 * MOERTEL))
        R = (140.0 + 2.0 * c) ** 2 * MOERTEL / 1e3
        ist = grade("holzstuetze", b_p=260.0, h_p=260.0, t=5.0)[UNTEN]
        self.assertAlmostEqual(ist, R / 100.0, delta=0.01)
        # Dick genug, drückt die ganze Platte.
        ist = grade("holzstuetze", t=40.0)[UNTEN]
        self.assertAlmostEqual(ist, 180.0 ** 2 * MOERTEL / 1e5, delta=0.01)

    def test_reibung(self):
        """0.20 · 100 kN gegen 8 kN."""
        self.assertAlmostEqual(grade("holzstuetze", V=8.0)[HALT], 2.5, delta=0.01)
        self.assertEqual(stand("holzstuetze")[HALT], "ohne")

    def test_reibung_haelt_keinen_zug(self):
        ist = stand("holzstuetze", N=5.0, V=1.0)
        self.assertEqual(ist, {HOLZ: "ohne", UNTEN: "ohne", HALT: "offen"})
        self.assertEqual(stand("holzstuetze", N=0.0, V=1.0)[HALT], "verfehlt")

    def test_ein_produkt(self):
        werte = dict(halt="produkt", V_R=12.0, Z_R=20.0)
        self.assertAlmostEqual(grade("holzstuetze", V=6.0, **werte)[HALT], 2.0, delta=0.01)
        self.assertAlmostEqual(grade("holzstuetze", N=10.0, **werte)[HALT], 2.0, delta=0.01)
        # 6/12 + 10/20 = 1.0
        self.assertAlmostEqual(grade("holzstuetze", V=6.0, N=10.0, **werte)[HALT], 1.0, delta=0.01)
        self.assertEqual(stand("holzstuetze", N=10.0, **{**werte, "Z_R": 0.0})[HALT], "offen")

    def test_zu_kleine_masse_rechnen_nicht(self):
        for felder, zeichen in (({"b_p": 120.0}, "b_p"), ({"h_p": 100.0}, "h_p"), ({"B": 150.0}, "B"),
                                ({"L": 150.0}, "L")):
            p, _ = verbindung("holzstuetze", **felder)
            (satz, falsch), = unfertig(p).values()
            self.assertIn(f"{zeichen} muss", satz)
            self.assertTrue(falsch)

    def test_kein_moment(self):
        for art in ("holzstuetze", "schwellebeton"):
            p, _ = verbindung(art, M=2.0)
            (satz, falsch), = unfertig(p).values()
            self.assertIn("trägt keines", satz)
            self.assertTrue(falsch)


class TestSchwelle(unittest.TestCase):

    def test_ein_meter(self):
        """140 × 1000 mm quer zur Faser mit f_c,90,d = 1.8 N/mm²: 252 kN; der Beton f_cd = 16.7 N/mm²."""
        ist = grade("schwellebeton")
        self.assertAlmostEqual(ist[HOLZ], 2.52, delta=0.01)
        self.assertAlmostEqual(ist[UNTEN], 140.0 * min(25.0 / 1.5, MOERTEL) / 100.0, delta=0.05)

    def test_die_anker_im_streifen(self):
        """Alle 500 mm einer: im Meter zwei, 2 · 8 kN gegen 10 kN."""
        werte = dict(halt="produkt", V_R=8.0, Z_R=12.0, s_A=500.0)
        self.assertAlmostEqual(grade("schwellebeton", V=10.0, **werte)[HALT], 1.6, delta=0.01)
        self.assertAlmostEqual(grade("schwellebeton", V=8.0, N=6.0, **werte)[HALT], 1.0 / 0.75, delta=0.01)


def _bloecke(x):
    """Jeder Block der Herleitung, wie tief er auch steht."""
    if isinstance(x, dict):
        yield x
        x = list(x.values())
    if isinstance(x, list):
        for y in x:
            yield from _bloecke(y)


class TestHinweise(unittest.TestCase):

    @staticmethod
    def hinweise(art, **felder):
        p, _ = verbindung(art, **felder)
        return [b["text"] for b in _bloecke(gerechnet(p)["protokoll"]) if b.get("art") == "hinweis"]

    def test_ohne_quelle_und_dicke_fuge(self):
        saetze = " ".join(self.hinweise("holzstuetze", halt="produkt", t_m=40.0))
        self.assertIn("woher er kommt", saetze)
        self.assertIn("15 % ihrer Breite", saetze)
        saetze = " ".join(self.hinweise("schwellebeton", halt="produkt", datenblatt="Produkt X"))
        self.assertNotIn("woher er kommt", saetze)
        self.assertNotIn("15 % ihrer Breite", saetze)


if __name__ == "__main__":
    unittest.main()
