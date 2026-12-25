"""
Der Trägerstoss mit Laschen gegen Zahlen, die von Hand gerechnet sind (SIA 263:2013, 5.1.2, 6.2 und 6.5).

IPE 300 in S235, Laschen 150 × 12 aussen und zwei am Steg, 8 mm, Schrauben M20 8.8 mit dem Gewinde in der Fuge.
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from tests.test_holz_beton import _bloecke
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

SCHEREN, LOCH, RISS = "Abscheren der Schrauben", "Lochleibung", "Riss durch die Löcher"
BLECH, ZUG, DRUCK = "Spannung im Blech", "Zug im Flansch am Stoss", "Druck in den Laschen"

F = 235.0 / 1.05
Z = 0.3 - 0.0107
H_W = 300.0 - 2 * 10.7
I_W, I_F = 7.1 * H_W ** 3 / 12, 150.0 * 10.7 * (Z * 1e3) ** 2 / 2
#: Der Teil des Moments und der Normalkraft, der durch den Steg geht.
K_M = I_W / (I_W + I_F)
K_N = 7.1 * H_W / (7.1 * H_W + 2 * 150.0 * 10.7)
#: Eine M20 8.8 je Fuge, Gewinde: 0.6 · 800 · 245/1.25, kN.
F_V = 0.6 * 800.0 * 245.0 / 1.25 / 1e3


def stoss(M=60.0, V=0.0, N=0.0, traeger="IPE 300", **felder):
    p = Projekt("Stoss")
    s = p.baustahl("S235").kennung
    v = p.verbindung("Stoss", art="traegerstoss", traeger=traeger, stahl_traeger=s, stahl_blech=s,
                     traegerstoss=felder)
    v.kombination("GZT", N=N, V=V, M=M)
    return p, v


def grade(**angaben):
    p, v = stoss(**angaben)
    return urteile(gerechnet(p), v)


def stand(**angaben):
    p, v = stoss(**angaben)
    return staende(gerechnet(p), v)


def saetze(**angaben):
    return " ".join(b.get("text", "") for b in _bloecke(gerechnet(stoss(**angaben)[0])["protokoll"])
                    if b.get("art") == "hinweis")


def _wirkung(p):
    """Die Kräfte der einen Kombination, wie der Kern sie verteilt."""
    aufbau = p.aufbauen()
    (teil,) = aufbau.teile.values()
    (wirkung,) = aufbau.befund_im_aufbau(teil).wirkungen.values()
    return wirkung


class TestVerteilung(unittest.TestCase):

    def test_der_steg_nimmt_seinen_teil(self):
        """κ_M = 0.16 und κ_N = 0.38: die Flansche 174.2 kN aus 60 kNm."""
        self.assertAlmostEqual(K_M, 0.160, delta=0.0005)
        w = _wirkung(stoss()[0])
        self.assertAlmostEqual(w.zug / 1e3, 60.0 * (1 - K_M) / Z, delta=0.1)
        self.assertAlmostEqual(w.steg.M / 1e3, 60.0 * K_M, delta=0.01)

    def test_flansche_und_steg_geben_zusammen_die_schnittgroessen(self):
        """Gleichgewicht: N, M und das Versatzmoment V · e_S, mit e_S = 5 + 40 + 30 = 75 mm."""
        for N, M in ((100.0, 60.0), (-100.0, 60.0), (100.0, -60.0)):
            w = _wirkung(stoss(N=N, V=80.0, M=M)[0])
            zug, druck, N_w = w.zug / 1e3, w.druck / 1e3, w.steg.N / 1e3
            self.assertAlmostEqual(zug - druck + N_w, N, delta=0.01)
            self.assertAlmostEqual((zug + druck) / 2 * Z + w.steg.M / 1e3 - 80.0 * 0.075, abs(M), delta=0.01)

    def test_nur_die_flansche(self):
        w = _wirkung(stoss(momentweg="flansche", V=80.0)[0])
        self.assertAlmostEqual(w.zug / 1e3, 60.0 / Z, delta=0.1)
        self.assertAlmostEqual(w.steg.M / 1e3, 80.0 * 0.075, delta=0.01)

    def test_das_vorzeichen_spielt_keine_rolle(self):
        self.assertEqual(grade(M=60.0, V=80.0), grade(M=-60.0, V=-80.0))


class TestNachweise(unittest.TestCase):

    def test_abscheren_am_flansch(self):
        """Sechs Schrauben je Flansch, eine Fuge -- mit Laschen innen zwei."""
        F_f = 60.0 * (1 - K_M) / Z
        self.assertAlmostEqual(grade()[SCHEREN], F_V / (F_f / 6), delta=0.01)
        self.assertAlmostEqual(grade(laschen="beidseits", n_w=2, m_w=1)[SCHEREN],
                               min(F_V / (F_f / 12), 2 * F_V / (60.0 * K_M / 0.07)), delta=0.02)

    def test_abscheren_am_steg(self):
        """Sechs Schrauben, V = 200 kN: M = 9.6 + 15 kNm auf Σr² = 25 000 mm²."""
        M = 60.0 * K_M + 200.0 * 0.075
        kraft = math.hypot(M * 70.0 / 25.0, 200.0 / 6 + M * 30.0 / 25.0)
        self.assertAlmostEqual(grade(V=200.0)[SCHEREN], 2 * F_V / kraft, delta=0.01)

    def test_der_gezogene_flansch(self):
        """Am äussersten Loch, 165 mm neben der Mitte: 0.9 · 360 · (150 − 44) · 10.7/1.25 = 294.0 kN."""
        N_net = 0.9 * 360.0 * 106.0 * 10.7 / 1.25 / 1e3
        kraft = (60.0 + 80.0 * 0.165) * (1 - K_M) / Z
        self.assertAlmostEqual(grade(V=80.0)[ZUG], N_net / kraft, delta=0.01)
        # Mit Zug dazu: je Flansch die Hälfte dessen, was nicht durch den Steg geht.
        kraft += 100.0 * (1 - K_N) / 2
        self.assertAlmostEqual(grade(V=80.0, N=100.0)[ZUG], N_net / kraft, delta=0.01)

    def test_die_lasche_reisst_vor_dem_flansch(self):
        """6 mm dünn: netto 0.9 · 360 · 106 · 6/1.25 = 164.9 kN unter 174.2 kN."""
        self.assertAlmostEqual(grade(t_L=6.0)[RISS], 164.9 / (60.0 * (1 - K_M) / Z), delta=0.01)

    def test_die_gedrueckte_lasche_knickt(self):
        """6 mm auf 90 mm ohne Schraube: λ̄ = √12 · 90/(π · 6) · √(235/210000) = 0.553, Kurve c."""
        lam = math.sqrt(12.0) * 90.0 / (math.pi * 6.0) * math.sqrt(235.0 / 210000.0)
        phi = 0.5 * (1.0 + 0.49 * (lam - 0.2) + lam ** 2)
        chi = 1.0 / (phi + math.sqrt(phi ** 2 - lam ** 2))
        sigma = 60.0 * (1 - K_M) / Z * 1e3 / (150.0 * 6.0)
        self.assertAlmostEqual(grade(t_L=6.0)[DRUCK], chi * F / sigma, delta=0.01)

    def test_die_laschen_am_steg(self):
        """2 · 8 × 220 mm in der Fuge: M_w = 9.6 kNm, V = 80 kN, von Mises."""
        sigma = 6 * 60.0 * K_M * 1e6 / (16.0 * 220.0 ** 2)
        tau = 80e3 / (16.0 * 220.0)
        self.assertAlmostEqual(grade(V=80.0)[BLECH], F / math.sqrt(sigma ** 2 + 3 * tau ** 2), delta=0.01)

    def test_reiner_druck_und_reiner_zug(self):
        """Ohne Zug kein Riss, ohne Druck kein Knicken -- «ohne», nicht «erfüllt»."""
        druck, zug = stand(M=0.0, N=-300.0), stand(M=0.0, N=300.0)
        self.assertEqual((druck[ZUG], druck[DRUCK]), ("ohne", "erfuellt"))
        self.assertEqual((zug[ZUG], zug[DRUCK]), ("erfuellt", "ohne"))
        self.assertEqual(set(stand(M=0.0).values()), {"ohne"})


class TestForm(unittest.TestCase):

    def test_was_nicht_passt(self):
        for felder, satz in ((dict(b_L=160.0), "b_L darf höchstens 150 mm"),
                             (dict(b_L=130.0), "b_L muss mindestens 140 mm"),
                             (dict(w=60.0), "w muss mindestens"),
                             (dict(p_z=40.0), "p_z ist für M20 zu klein"),
                             (dict(n_w=4), "290 mm hoch, Platz ist für 248 mm"),
                             (dict(laschen="beidseits", b_I=60.0), "b_I darf höchstens 56 mm"),
                             (dict(laschen="beidseits", b_I=50.0), "b_I muss mindestens 55 mm")):
            with self.subTest(satz):
                (ist, falsch), = unfertig(stoss(**felder)[0]).values()
                self.assertIn(satz, ist)
                self.assertTrue(falsch)

    def test_hinweise(self):
        self.assertIn("fliessen bei 201 kN, er bei 359 kN", saetze(t_L=6.0))
        self.assertNotIn("schwächer", saetze())
        self.assertIn("nicht mehr hälftig", saetze(laschen="beidseits", t_I=5.0, t_L=20.0))


if __name__ == "__main__":
    unittest.main()
