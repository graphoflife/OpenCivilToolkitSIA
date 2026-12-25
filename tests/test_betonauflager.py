"""
Das ausgeklinkte Ende eines Trägers aus Beton gegen Zahlen, die von Hand gerechnet sind (SIA 262:2025).
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

LAST, STREBE, BAND, LAENGE = "Druck an der Lagerplatte", "Schräge Strebe", "Zugband", "Verankerung des Zugbands"
BUEGEL, UNTEN, UNTEN_LANG = "Aufhängebewehrung", "Stäbe unten im Träger", "Verankerung der Stäbe unten"

#: C30/37 und B500B, N/mm².
F_CD, F_CK, F_YD = 20.0, 30.0, 500.0 / 1.15


def auflager(V=200.0, N=0.0, M=0.0, **felder):
    p = Projekt("Auflager")
    v = p.verbindung("Auflager", art="betonauflager", beton=p.beton("C30/37").kennung,
                     betonstahl=p.stahl("B500B").kennung, betonauflager=felder)
    v.kombination("GZT", V=V, N=N, M=M)
    return p, v


def grade(**angaben):
    p, v = auflager(**angaben)
    return urteile(gerechnet(p), v)


def kreis(n, D):
    return n * math.pi * D ** 2 / 4.0


def von_hand(F, H, e_h=115.0):
    """a, z in mm und T in kN: die Nase von 350 mm, das Lager 100 mm vor der Ausklinkung."""
    d = 350.0 - 35.0 - 7.0
    a = 100.0 + e_h + (350.0 - d) * H / F
    y = d - math.sqrt(d ** 2 - 2.0 * F * 1e3 * a / (300.0 * 0.55 * F_CD))
    z = d - y / 2.0
    return a, z, F * max(a / z, 0.4) + H


class TestNachweise(unittest.TestCase):

    def test_die_nase_ist_eine_konsole_auf_dem_kopf(self):
        """Der Hebelarm geht bis zur Mitte der vier Bügel, 40 + 1.5 · 50 = 115 mm hinter der Ausklinkung."""
        a, z, zug = von_hand(200.0, 40.0)
        ist = grade(N=40.0)
        self.assertAlmostEqual(ist[BAND], kreis(4, 14.0) * F_YD / 1e3 / zug, delta=0.01)
        theta, u = math.atan(z / a), 2.0 * 42.0
        breite = (200.0 + u) * (100.0 * math.sin(theta) + u * math.cos(theta))
        self.assertAlmostEqual(ist[STREBE], breite * 0.55 * F_CD * math.sin(theta) / 200e3, delta=0.01)
        self.assertAlmostEqual(ist[LAST], 100.0 * 200.0 * 0.8 * F_CD / 200e3, delta=0.01)

    def test_die_buegel_tragen_die_ganze_kraft(self):
        """Vier Bügel ⌀10 mit je zwei Schenkeln."""
        self.assertAlmostEqual(grade()[BUEGEL], 2 * kreis(4, 10.0) * F_YD / 200e3, delta=0.01)

    def test_unten_zieht_dieselbe_kraft(self):
        self.assertAlmostEqual(grade()[UNTEN], kreis(3, 16.0) * F_YD / 200e3, delta=0.01)

    def test_die_verankerung_unten(self):
        """Guter Verbund und Haken: 3 ⌀16 zwischen der Stirne und dem Ende der Aufhängung, 2 · 115 − 35 mm."""
        sigma = 230e3 / kreis(3, 16.0)
        c_d = min(0.5 * (300.0 - 70.0 - 48.0) / 2.0, 35.0, 3.75 * 16.0)
        l_bd = (50.0 * 16.0 * (sigma / 435.0) ** 1.5 * (25.0 / F_CK) ** 0.5 * (16.0 / 20.0) ** (1.0 / 3.0)
                * (1.5 * 16.0 / c_d) ** 0.5)
        self.assertAlmostEqual(grade(V=230.0)[UNTEN_LANG], 195.0 / max(l_bd - 240.0, 160.0), delta=0.01)

    def test_im_traeger_ist_das_zugband_gerade(self):
        """Vorn zählt der Haken, 175 mm; im Träger braucht es die volle Länge hinter den Bügeln."""
        sigma = von_hand(200.0, 40.0)[2] * 1e3 / kreis(4, 14.0)
        l_bd = (50.0 * 1.2 * 14.0 * (sigma / 435.0) ** 1.5 * (25.0 / F_CK) ** 0.5 * (14.0 / 20.0) ** (1.0 / 3.0)
                * (21.0 / 29.0) ** 0.5)
        self.assertAlmostEqual(grade(N=40.0)[LAENGE], 175.0 / (l_bd - 210.0), delta=0.01)
        self.assertAlmostEqual(grade(N=40.0, l_S=500.0)[LAENGE], (500.0 - 230.0) / l_bd, delta=0.01)

    def test_eine_aufhaengung_weiter_hinten_schadet(self):
        self.assertLess(grade(e_1=100.0)[BAND], grade()[BAND])


class TestGrenzen(unittest.TestCase):

    def test_was_offen_bleibt(self):
        for V, N, erster in ((-5.0, 0.0, "offen"), (0.0, 20.0, "offen"), (0.0, 0.0, "ohne")):
            with self.subTest(V=V, N=N):
                p, v = auflager(V=V, N=N)
                ist = staende(gerechnet(p), v)
                self.assertEqual(ist.pop(LAST), erster)
                self.assertEqual(set(ist.values()), {"ohne"})

    def test_eine_zu_lange_nase(self):
        p, v = auflager(a_c=300.0, l_K=400.0)
        self.assertEqual(staende(gerechnet(p), v)[STREBE], "offen")

    def test_ein_moment_traegt_sie_nicht(self):
        p, v = auflager(M=5.0)
        self.assertIn("ein Moment", unfertig(p)[v.kennung][0])

    def test_masse_die_nicht_passen(self):
        for felder, satz in ((dict(h=650.0), "h muss unter 650 mm"),
                             (dict(a_c=40.0), "a_c muss mindestens 50 mm"),
                             (dict(a_c=240.0), "l_N muss mindestens 290 mm"),
                             (dict(b_P=320.0), "b muss mindestens 320 mm"),
                             (dict(c=180.0, b=700.0, e_1=200.0), "zu hoch"),
                             (dict(n=17), "b muss mehr als 308 mm"),
                             (dict(n_u=15), "b muss mehr als 310 mm"),
                             (dict(e_1=30.0), "e_1 muss mindestens 40 mm"),
                             (dict(s_h=10.0), "s_h muss mehr als 10 mm"),
                             (dict(l_S=230.0), "l_S muss mehr als 230 mm")):
            with self.subTest(satz):
                p, v = auflager(**felder)
                self.assertIn(satz, unfertig(p)[v.kennung][0])

    def test_dichte_staebe(self):
        p, _ = auflager(n_u=8)
        saetze = " ".join(str(b.get("text")) for b in gerechnet(p)["protokoll"] if b["art"] == "hinweis")
        self.assertIn("8 Stäbe ⌀16 liegen dicht", saetze)


if __name__ == "__main__":
    unittest.main()
