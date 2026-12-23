"""
Der Stützenfuss gegen Zahlen, die von Hand gerechnet sind (SIA 262:2025, SIA 263:2013).

Eine HEB 200 aus S235 auf einer Platte 300 × 300 × 25, 30 mm Mörtel mit
f_ck = 50 N/mm² und C25/30 (Plan vom 2026-12-22): f = 18.57 N/mm²,
c = 50.1 mm, A_eff = 76 690 mm², N_Rd = 1424 kN. Darunter eine Knagge
HEB 100, die 100 mm im Beton steckt.
"""

import math
import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.fuss import Aufstand, Naht
from opencivil.stahlprofile.tabelle import profil
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung

DRUCK, SCHUB, NAHT = "Druck unter der Fussplatte", "Querkraft am Fuss", "Kehlnähte am Fuss"


def stuetzenfuss(N=-1200.0, V=40.0, M=0.0, **felder):
    """Ein Projekt mit einem Stützenfuss, Stahl S235 und Beton C25/30, und einer Kombination."""
    p = Projekt(name="Probe")
    stahl = p.baustahl("S235").kennung
    v = p.verbindung("Fuss", art="stuetzenfuss", stahl_stuetze=stahl, stahl_blech=stahl,
                     beton=p.beton("C25/30").kennung, stuetzenfuss=felder)
    v.kombination("GZT", N=N, V=V, M=M)
    return p, v


def ist(**angaben):
    p, v = stuetzenfuss(**angaben)
    return urteile(gerechnet(p), v)


def stand(**angaben):
    p, v = stuetzenfuss(**angaben)
    return staende(gerechnet(p), v)


class TestAufstand(unittest.TestCase):

    #: Die wirksame Fläche der HEB 200, in m.
    FLAECHE = Aufstand(0.300, 0.1151, 0.1092, 0.0698)

    def test_ohne_den_streifen_liegt_der_schwerpunkt_bei_e(self):
        """Statisches Moment um die Mitte: A_red · e = Streifen · (Hebelarm bis zur Mitte)."""
        a = self.FLAECHE
        for laengs in (True, False):
            for e in (0.002, 0.010):
                s = a.ohne_pressung(e, laengs)
                weg = s.breite * s.delta
                self.assertAlmostEqual((a.A - weg) * e, weg * (s.hoehe - s.delta) / 2.0, places=9)

    def test_weit_neben_der_mitte_geht_es_nicht_mehr(self):
        self.assertIsNone(self.FLAECHE.ohne_pressung(0.120, True))
        self.assertIsNone(self.FLAECHE.ohne_pressung(0.120, False))

    def test_eine_volle_platte_drueckt_bis_an_ihren_rand(self):
        """Ein Rechteck 300 × 300, 100 mm neben der Mitte: es bleiben 100 mm."""
        voll = Aufstand(0.300, 0.150, 0.300, 0.0)
        for laengs in (True, False):
            self.assertAlmostEqual(voll.ohne_pressung(0.100, laengs).delta, 0.200)

    def test_die_naht_ringsum(self):
        naht = Naht(profil("HEB 200"))
        self.assertAlmostEqual(naht.umfang, 1.151, delta=0.001)
        self.assertAlmostEqual(naht.am_steg, 0.268)
        self.assertAlmostEqual(naht.am_flansch, 0.355)


class TestReibung(unittest.TestCase):

    def test_druck_reibung_und_naht(self):
        """Die Naht: 1042 und 149 N/mm zusammen 1053, sie trägt 1063.5."""
        w = ist()
        self.assertAlmostEqual(w[DRUCK], 1424 / 1200, delta=0.006)
        self.assertAlmostEqual(w[SCHUB], 0.2 * 1200 / 40, delta=0.006)
        self.assertAlmostEqual(w[NAHT], 1063.5 / math.hypot(1042.5, 149.3), delta=0.006)

    def test_eine_dickere_platte_traegt_mehr_und_nie_mehr_als_ganz(self):
        """Ab 50 mm drückt die ganze Platte: 0.09 m² · 18.57 N/mm² = 1671 kN."""
        self.assertGreater(ist(t=30.0)[DRUCK], ist()[DRUCK])
        self.assertAlmostEqual(ist(t=60.0)[DRUCK], 1671 / 1200, delta=0.006)

    def test_starker_moertel_dann_zaehlt_der_beton(self):
        """Ein Sockel wie die Platte: k_c = 1, f_cd = 16.5 N/mm², c = 53.2 mm, 1332 kN."""
        w = ist(L=300.0, B=300.0)
        c = 25.0 * math.sqrt(235 / 1.05 / (3 * 16.5))
        d, l = 15.0 + 50.0 + c, 170.0 - 2 * c
        N_Rd = (2 * 300.0 * d + (9.0 + 2 * c) * l) * 16.5 / 1e3
        self.assertAlmostEqual(w[DRUCK], N_Rd / 1200, delta=0.006)

    def test_ohne_druck_keine_reibung(self):
        self.assertEqual(stand(N=0.0)[SCHUB], "verfehlt")
        self.assertEqual(stand(N=0.0)[DRUCK], "ohne")

    def test_zug_bleibt_offen(self):
        """Nie «erfüllt» ohne Quelle: die Anker sind nicht geprüft."""
        self.assertEqual(stand(N=60.0, V=0.0), {DRUCK: "offen", SCHUB: "ohne", NAHT: "erfuellt"})

    def test_ueber_kontakt_haelt_die_naht_nur_quer(self):
        """V = 10 kN, mindestens aber 2.5 % von 1200 = 30 kN auf 268 mm: 112 N/mm."""
        self.assertAlmostEqual(ist(V=10.0, druckweg="kontakt")[NAHT], 1063.5 / 111.9, delta=0.01)

    def test_zug_geht_auch_mit_kontakt_ueber_die_naht(self):
        self.assertEqual(ist(N=200.0, V=0.0, druckweg="kontakt")[NAHT],
                         ist(N=200.0, V=0.0)[NAHT])

    def test_die_richtung_von_V(self):
        """Längs der Flansche sind die Nähte 710 mm lang statt 268."""
        self.assertAlmostEqual(ist(richtung="flansch")[NAHT],
                               1063.5 / math.hypot(1042.5, 40e3 / 710.0), delta=0.006)


class TestKnagge(unittest.TestCase):

    def test_beton_flansche_steg_und_naht(self):
        """V = 40 kN bei 80 mm: M = 3.2 kNm. Der Beton trägt 80 kN, der Steg mit τ_y = 135 N/mm² 61.7 kN."""
        w = ist(schub="knagge")
        self.assertAlmostEqual(w[SCHUB], 61.7 / 40, delta=0.01)

    def test_der_druck_rueckt_neben_die_mitte(self):
        """e = 2.67 mm, der Streifen 4.5 mm: 1399 kN statt 1424."""
        self.assertAlmostEqual(ist(schub="knagge")[DRUCK], 1398.6 / 1200, delta=0.006)

    def test_mit_wenig_druck_braucht_es_anker(self):
        self.assertEqual(stand(schub="knagge", N=-30.0)[DRUCK], "offen")
        self.assertEqual(stand(schub="knagge", N=0.0)[DRUCK], "offen")

    def test_die_reibung_zaehlt_nicht_dazu(self):
        self.assertEqual(ist(schub="knagge", N=-1200.0)[SCHUB],
                         ist(schub="knagge", N=-600.0)[SCHUB])

    def test_eine_lange_knagge_biegt_sich_mehr(self):
        """l_K = 400: der Beton trägt mehr, aber M = V · 215 mm geht in Flansche und Naht."""
        kurz, lang = ist(schub="knagge", V=60.0), ist(schub="knagge", V=60.0, l_K=400.0)
        self.assertLess(lang[DRUCK], kurz[DRUCK])


class TestEintrag(unittest.TestCase):

    def grund(self, falsch=True, **angaben):
        p, _ = stuetzenfuss(**angaben)
        [(satz, ist_falsch)] = unfertig(p).values()
        self.assertEqual(ist_falsch, falsch)
        return satz

    def test_was_nicht_passt(self):
        self.assertIn("Fussplatte ist zu klein: b_p", self.grund(b_p=200.0))
        self.assertIn("schmaler", self.grund(L=250.0))
        self.assertIn("im Mörtel", self.grund(schub="knagge", l_K=30.0))
        self.assertIn("ganzen Beton", self.grund(schub="knagge", l_K=600.0))
        self.assertIn("keinen Platz", self.grund(schub="knagge", knagge="HEB 300"))
        self.assertIn("I-Profil", self.grund(stuetze="RRW 200 x 100 x 10"))

    def test_eine_knagge_die_nicht_wirkt_stoert_nicht(self):
        p, _ = stuetzenfuss(knagge="HEB 300", l_K=10.0)
        self.assertEqual(unfertig(p), {})

    def test_ein_moment_traegt_er_nicht(self):
        self.assertIn("Moment", self.grund(M=5.0))

    def test_ohne_beton_fehlt_er_nur(self):
        p, v = stuetzenfuss()
        v.beton = ""
        [(_, falsch)] = unfertig(p).values()
        self.assertFalse(falsch)

    def test_das_bild(self):
        """Die Masse stimmen, und die Fläche steht erst da, wenn gerechnet ist."""
        p, v = stuetzenfuss(schub="knagge")
        z = zeichnung(p, v)
        m = masse(z)
        self.assertAlmostEqual(abs(m["h_n"]["bis"] - m["h_n"]["von"]), 100.0)
        self.assertAlmostEqual(abs(m["l_K"]["bis"] - m["l_K"]["von"]), 130.0)
        self.assertTrue(z["legende"])
        p, v = stuetzenfuss(b_p=200.0)
        z = zeichnung(p, v)
        self.assertAlmostEqual(masse(z)["b_p"]["mindestens"], 214.1, delta=0.1)
        self.assertFalse(z.get("legende"))


if __name__ == "__main__":
    unittest.main()
