"""
Der geschweisste Rahmenknoten gegen Zahlen, die von Hand gerechnet sind (SIA 263:2013, 4.6 und 6.6).

IPE 300 an HEA 200, beide S235: f_y/γ_M1 = 235/1.05 = 223.8 N/mm².
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from tests.test_holz_beton import _bloecke
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

MOMENT, SCHUB = "Biegung im Knoten", "Schubfeld in der Stütze"
AM_FLANSCH, AM_STEG = "Kehlnaht am Flansch", "Kehlnaht am Steg"
RIPPEN, STEGBLECHE = "Nähte der Rippen", "Naht der Stegbleche"

F = 235.0 / 1.05
#: Die Flansche des Trägers von Achse zu Achse, und der Teil des Stegs, kNm.
Z = 0.3 - 0.0107
M_W = 7.1 * 289.3 ** 2 / 6.0 * F / 1e6


def knoten(M=-55.0, V=0.0, N=0.0, traeger="IPE 300", tragend="HEA 200", stahl="S235", **felder):
    p = Projekt("Rahmen")
    s = p.baustahl(stahl).kennung
    v = p.verbindung("Knoten", art="rahmenknoten", traeger=traeger, tragend=tragend, stahl_traeger=s,
                     stahl_tragend=s, stahl_blech=s, rahmenknoten=felder)
    v.kombination("GZT", N=N, V=V, M=M)
    return p, v


def grade(**angaben):
    p, v = knoten(**angaben)
    return urteile(gerechnet(p), v)


def stand(**angaben):
    p, v = knoten(**angaben)
    return staende(gerechnet(p), v)


def saetze(art, **angaben):
    return " ".join(b.get("text", "") for b in _bloecke(gerechnet(knoten(**angaben)[0])["protokoll"])
                    if b.get("art") == art)


def _befund(p):
    """Der Befund der einen Verbindung des Projekts."""
    aufbau = p.aufbauen()
    (teil,) = aufbau.teile.values()
    return aufbau.befund_im_aufbau(teil)


class TestOhneRippen(unittest.TestCase):

    def test_der_steg_der_stuetze_begrenzt_das_moment(self):
        """(14): (10.7 + 10 · 10) · 6.5 · f_yd = 161.0 kN; M_Rd = 161.0 · 0.2893 + 22.2 = 68.7 kNm."""
        F_w = 110.7 * 6.5 * F / 1e3
        self.assertAlmostEqual(F_w, 161.0, delta=0.1)
        self.assertAlmostEqual(grade()[MOMENT], (F_w * Z + M_W) / 55.0, delta=0.005)

    def test_zug_unten_ist_dasselbe(self):
        self.assertEqual(grade(M=55.0), grade(M=-55.0))

    def test_das_schubfeld(self):
        """A_v der HEA 200 = 1808 mm², τ_y = 135 N/mm²: 232.5 kN gegen M/z."""
        A_v = 5383.0 - 2 * 200 * 10 + (6.5 + 36.0) * 10
        V_Rd = A_v * 135.0 / 1.05 / 1e3
        self.assertAlmostEqual(grade()[SCHUB], V_Rd / (55.0 / Z), delta=0.005)
        # Dazu die Hälfte einer Normalkraft.
        self.assertAlmostEqual(grade(N=-40.0)[SCHUB], V_Rd / (55.0 / Z + 20.0), delta=0.005)

    def test_eine_normalkraft_nimmt_dem_flansch_weg(self):
        """N = 40 kN: dem gezogenen Flansch bleiben 161.0 − 20 kN."""
        M_Rd = (161.03 - 20.0) * Z + M_W
        self.assertAlmostEqual(grade(N=40.0)[MOMENT], M_Rd / 55.0, delta=0.005)
        # Ohne Moment: je Flansch die Hälfte.
        self.assertAlmostEqual(grade(M=0.0, N=100.0)[MOMENT], 161.03 / 50.0, delta=0.01)
        # Zu viel N: das Moment kommt gar nicht mehr dazu.
        self.assertEqual(stand(M=-1.0, N=400.0)[MOMENT], "verfehlt")

    def test_ein_schlanker_steg_weicht_aus(self):
        """IPE 550 an HEA 500: (15) mit β₁ β₂ β₃ β₄ von Hand, am gedrückten Flansch."""
        b, h, t_w, t_f, s_s = 300.0, 490.0, 12.0, 23.0, 17.2
        beta = ((b / 2 / (5 * t_f)) ** 0.25 * math.sqrt(60 * t_w / (h - t_f)) * (1 + s_s / (h - t_f)) * 0.5)
        frei = 0.5 * t_w ** 2 * 235 * math.sqrt(210000 / 235 * t_f / t_w) * beta / 1.05 / 1e3
        fliesst = (s_s + 10 * t_f) * t_w * F / 1e3
        self.assertLess(frei, fliesst)
        z = 0.55 - 0.0172
        M_w = 11.1 * (z * 1e3) ** 2 / 6 * F / 1e6
        ist = grade(M=-200.0, traeger="IPE 550", tragend="HEA 500")[MOMENT]
        self.assertAlmostEqual(ist, (frei * z + M_w) / 200.0, delta=0.005)
        # Mit wenig Druck in der Stütze doppelt so viel: dann fliesst er vorher.
        ist = grade(M=-200.0, traeger="IPE 550", tragend="HEA 500", eta_S=0.5)[MOMENT]
        self.assertAlmostEqual(ist, (min(2 * frei, fliesst) * z + M_w) / 200.0, delta=0.005)

    def test_am_ende_der_stuetze(self):
        """Endet sie bündig mit dem Träger, trägt oben nur (10.7 + 5 · 10) · 6.5."""
        F_o = 60.7 * 6.5 * F / 1e3
        ist = grade(M=-30.0, stuetzenende="endet", c_o=0.0, flanschnaht="voll")[MOMENT]
        self.assertAlmostEqual(ist, (F_o * Z + M_W) / 30.0, delta=0.01)
        # 60 mm darüber ist die ganze Breite da, auf Zug.
        self.assertAlmostEqual(grade(M=-30.0, stuetzenende="endet", c_o=60.0)[MOMENT],
                               grade(M=-30.0)[MOMENT], delta=0.005)

    def test_die_naehte(self):
        """Am Flansch: H = (55 − M_w,Ed)/z auf 2 · 106.5 − 7.1 − 2 · 15 = 175.9 mm."""
        M_Rd = 161.03 * Z + M_W
        M_wEd = M_W * 55.0 / M_Rd
        H = (55.0 - M_wEd) / Z
        self.assertAlmostEqual(grade()[AM_FLANSCH], self._widerstand(6.0) / (H * 1e3 / 175.9), delta=0.01)
        # Am Steg: zwei Nähte von 278.6 mm unter V und M_w,Ed.
        l = 300.0 - 2 * 10.7
        q = math.hypot(80e3 / (2 * l), M_wEd * 1e6 * 6 / (2 * l * l))
        self.assertAlmostEqual(grade(V=80.0)[AM_STEG], self._widerstand(4.0) / q, delta=0.01)

    @staticmethod
    def _widerstand(a):
        """(87) an der Wurzel und (88) am Schenkel, je Länge, S235 und f_uE = 510."""
        return min(0.6 * 510.0, math.sqrt(2.0) * 0.8 * 235.0) / 1.25 * a

    def test_durchgeschweisst_ohne_eigenen_nachweis(self):
        ist = grade(flanschnaht="voll")
        self.assertNotIn(AM_FLANSCH, ist)
        self.assertIn(AM_STEG, stand(flanschnaht="voll"))


class TestVerstaerkt(unittest.TestCase):

    def test_mit_rippen_traegt_der_ganze_flansch_des_traegers(self):
        """Rippen 90 × 10: jeder Flansch gibt 150 · 10.7 · f_yd = 359.2 kN ab, der Steg der Stütze reicht."""
        F_f = 150.0 * 10.7 * F / 1e3
        self.assertAlmostEqual(grade(M=-100.0, rippen="beide")[MOMENT], (F_f * Z + M_W) / 100.0, delta=0.005)

    def test_duenne_rippen_knicken(self):
        """
        IPE 300 an IPE 500 mit Rippen 60 × 5 und dem Streifen 25 · 10.2 mm: A = 3201 mm², i = 14.3 mm,
        L_K = 0.75 · 484 = 363 mm, Kurve c.
        """
        A = 2 * 60.0 * 5.0 + 255.0 * 10.2
        i = math.sqrt((5.0 * 130.2 ** 3 + 250.0 * 10.2 ** 3) / 12.0 / A)
        lam = 0.75 * 484.0 / (math.pi * i) * math.sqrt(235.0 / 210000.0)
        phi = 0.5 * (1.0 + 0.49 * (lam - 0.2) + lam ** 2)
        chi = 1.0 / (phi + math.sqrt(phi ** 2 - lam ** 2))
        p, v = knoten(tragend="IPE 500", rippen="beide", b_R=60.0, t_R=5.0)
        rippe = _befund(p).bausteine.unten.druck[1]
        self.assertAlmostEqual(rippe.N / 1e3, chi * A * F / 1e3, delta=0.5)

    def test_schmale_rippen_fliessen(self):
        """30 × 6: 161.0 + 2 · (30 − 18) · 6 · f_yd = 193.3 kN."""
        F_w = 161.03 + 2 * 12.0 * 6.0 * F / 1e3
        ist = grade(rippen="beide", b_R=30.0, t_R=6.0)[MOMENT]
        self.assertAlmostEqual(ist, (F_w * Z + M_W) / 55.0, delta=0.005)

    def test_ein_stegblech(self):
        """(89): 232.5 + 8 · 130 · 135/1.05 = 366.2 kN."""
        for bleche, V_Rd in (("ein_blech", 366.2), ("zwei_bleche", 499.9)):
            self.assertAlmostEqual(grade(verstaerkung=bleche)[SCHUB], V_Rd / (55.0 / Z), delta=0.005)

    def test_nur_die_naehte_die_es_gibt(self):
        self.assertEqual({RIPPEN, STEGBLECHE} & set(grade()), set())
        self.assertIn(RIPPEN, grade(rippen="beide"))
        self.assertIn(STEGBLECHE, grade(verstaerkung="ein_blech"))

    def test_die_naht_des_stegblechs(self):
        """Der Schub im Blech, 190.1 kN · 133.7/366.2 = 69.4 kN, auf 130 mm."""
        q = 55.0 / Z * 133.71 / 366.17 * 1e3 / 130.0
        self.assertAlmostEqual(grade(verstaerkung="ein_blech")[STEGBLECHE],
                               TestOhneRippen._widerstand(5.0) / q, delta=0.01)

    def test_was_nicht_passt(self):
        for felder, satz in ((dict(rippen="beide", b_R=100.0), "b_R darf höchstens 96 mm"),
                             (dict(stuetzenende="endet", c_o=0.0), "c_o muss mindestens 9 mm"),
                             (dict(rippen="beide", b_R=15.0), "b_R muss mehr als 18 mm"),
                             (dict(rippen="beide", t_R=6.0), "t_R muss mindestens 6.5 mm"),
                             (dict(verstaerkung="ein_blech", b_S=140.0), "b_S darf höchstens 134 mm"),
                             (dict(verstaerkung="ein_blech", t_S=3.0), "t_S muss mindestens 3.3 mm")):
            (ist, falsch), = unfertig(knoten(**felder)[0]).values()
            self.assertIn(satz, ist)
            self.assertTrue(falsch)


class TestSaetze(unittest.TestCase):

    def test_schubfeld_und_steg_zugleich(self):
        self.assertIn("zugleich über die Hälfte", saetze("hinweis"))
        self.assertNotIn("zugleich", saetze("hinweis", M=-20.0))
        self.assertNotIn("zugleich", saetze("hinweis", rippen="beide"))

    def test_ohne_kraefte(self):
        self.assertEqual(set(stand(M=0.0).values()), {"ohne"})


if __name__ == "__main__":
    unittest.main()
