"""
Eine kurze Konsole aus Beton gegen Zahlen, die von Hand gerechnet sind (SIA 262:2025).
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.stabwerk import Stabwerk, Zugband, gleichgewicht
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

LAST, STREBE, BAND, LAENGE = "Druck an der Lagerplatte", "Schräge Strebe", "Zugband", "Verankerung des Zugbands"

#: C30/37 und B500B, N/mm².
F_CD, F_CK, F_YD = 20.0, 30.0, 500.0 / 1.15


def konsole(V=250.0, N=0.0, M=0.0, **felder):
    p = Projekt("Konsole")
    v = p.verbindung("Konsole", art="konsole", beton=p.beton("C30/37").kennung,
                     betonstahl=p.stahl("B500B").kennung, konsole=felder)
    v.kombination("GZT", V=V, N=N, M=M)
    return p, v


def grade(**angaben):
    p, v = konsole(**angaben)
    return urteile(gerechnet(p), v)


def stand(**angaben):
    p, v = konsole(**angaben)
    return staende(gerechnet(p), v)


def von_hand(F, H, *, b=300.0, h=400.0, D=14.0, c=35.0, a_c=150.0):
    """a, z und T in mm und kN, wie auf Papier."""
    f_c, d = 0.55 * F_CD, h - c - D / 2.0
    a = a_c + F * 1e3 / (b * f_c) / 2.0 + (h - d) * H / F
    y = d - math.sqrt(d ** 2 - 2.0 * F * 1e3 * a / (b * f_c))
    z = d - y / 2.0
    return a, z, F * max(a / z, 0.4) + H


class TestStabwerk(unittest.TestCase):

    def test_die_kraefte_sind_im_gleichgewicht(self):
        """Waagrecht: T − H = b · y · f_c. Um den unteren Knoten: F · Hebel + H · Hebel = T · z."""
        s = Stabwerk(0.3, 0.4, 0.358, 0.15, 0.15, 0.2, 0.19, 16e6, 11e6,
                     Zugband(4, 0.014, 0.035, 0.35, Stabende.HAKEN, Stabende.HAKEN))
        F, H = 250e3, 50e3
        k = gleichgewicht(s, F, H)
        self.assertAlmostEqual(k.T - H, 0.3 * k.y * 11e6, delta=1.0)
        self.assertAlmostEqual(k.a_1, F / (0.3 * 11e6))
        self.assertAlmostEqual(F * (0.15 + k.a_1 / 2.0) + H * (k.z + s.h_a), k.T * k.z, delta=1.0)

    def test_nichts_geht_still_verloren(self):
        """Strebe und Zugband geben unter der Last wieder F und H."""
        p, v = konsole(N=50.0)
        a, z, zug = von_hand(250.0, 50.0)
        druck = 250.0 / math.sin(math.atan(z / a))
        self.assertAlmostEqual(druck * math.cos(math.atan(z / a)) + 50.0, zug, delta=0.01)
        self.assertAlmostEqual(4 * math.pi * 49.0 * F_YD / 1e3 / zug, urteile(gerechnet(p), v)[BAND], delta=0.01)


class TestNachweise(unittest.TestCase):

    def test_unter_der_last(self):
        """0.8 · f_cd auf 150 × 200."""
        self.assertAlmostEqual(grade()[LAST], 150.0 * 200.0 * 0.8 * F_CD / 250e3, delta=0.01)

    def test_die_strebe_unter_der_last(self):
        a, z, _ = von_hand(250.0, 0.0)
        theta, u = math.atan(z / a), 2.0 * 42.0
        breite = min(300.0, 200.0 + u) * (150.0 * math.sin(theta) + u * math.cos(theta))
        self.assertAlmostEqual(grade()[STREBE], breite * 0.55 * F_CD * math.sin(theta) / 250e3, delta=0.01)

    def test_eine_kraft_laengs_zaehlt_in_beiden_richtungen(self):
        zug = von_hand(250.0, 40.0)[2]
        for N in (40.0, -40.0):
            self.assertAlmostEqual(grade(N=N)[BAND], 4 * math.pi * 49.0 * F_YD / 1e3 / zug, delta=0.01)

    def test_eine_sehr_steile_strebe_braucht_trotzdem_zug(self):
        """Hoch und mit der Last dicht an der Stütze: 0.4 · F statt F · a/z."""
        masse = dict(h=900.0, a_c=80.0, b=600.0)
        a, z, zug = von_hand(250.0, 0.0, **masse)
        self.assertLess(a / z, 0.4)
        self.assertAlmostEqual(zug, 100.0)
        self.assertAlmostEqual(grade(**masse)[BAND], 4 * math.pi * 49.0 * F_YD / 1e5, delta=0.02)

    def test_die_staebe_in_der_konsole(self):
        """(108) mit mässigem Verbund, 15 Durchmesser weniger für den Haken, 190 mm hinter der Last."""
        sigma = von_hand(250.0, 50.0)[2] * 1e3 / (4 * math.pi * 49.0)
        c_d = min(0.5 * (300.0 - 70.0 - 4 * 14.0) / 3.0, 35.0, 3.75 * 14.0)
        l_bd = (50.0 * 1.2 * 14.0 * (sigma / 435.0) ** 1.5 * (25.0 / F_CK) ** 0.5 * (14.0 / 20.0) ** (1.0 / 3.0)
                * (1.5 * 14.0 / c_d) ** 0.5)
        self.assertAlmostEqual(grade(N=50.0)[LAENGE], 190.0 / max(l_bd - 210.0, 140.0), delta=0.01)

    def test_zu_kurz_in_der_stuetze(self):
        """Mindestens zehn Durchmesser, 140 mm, brauchen auch wenig ausgenützte Stäbe."""
        self.assertAlmostEqual(grade(V=100.0, l_S=70.0)[LAENGE], 0.5, delta=0.01)

    def test_gerade_staebe_brauchen_mehr(self):
        self.assertLess(grade(N=50.0, ende="gerade")[LAENGE], grade(N=50.0)[LAENGE])


class TestGrenzen(unittest.TestCase):

    def test_was_offen_bleibt(self):
        ohne = {STREBE: "ohne", BAND: "ohne", LAENGE: "ohne"}
        self.assertEqual(stand(V=-5.0), {LAST: "offen", **ohne})
        self.assertEqual(stand(V=0.0, N=20.0), {LAST: "offen", **ohne})
        self.assertEqual(stand(V=0.0), {LAST: "ohne", **ohne})

    def test_ein_kragarm_ist_keine_konsole(self):
        """Die Strebe wäre flacher als 45°: offen, nie erfüllt."""
        self.assertEqual(stand(a_c=330.0, l_K=450.0)[STREBE], "offen")

    def test_ohne_gleichgewicht_ist_nichts_erfuellt(self):
        self.assertEqual(stand(h=200.0, h_v=200.0, V=300.0),
                         {LAST: "erfuellt", STREBE: "verfehlt", BAND: "verfehlt", LAENGE: "verfehlt"})

    def test_ein_moment_traegt_sie_nicht(self):
        p, v = konsole(M=5.0)
        self.assertIn("ein Moment", unfertig(p)[v.kennung][0])

    def test_masse_die_nicht_passen(self):
        for felder, satz in ((dict(h_v=500.0), "h_v darf höchstens 400 mm"),
                             (dict(a_c=60.0), "a_c muss mindestens 75 mm"),
                             (dict(a_c=260.0), "l_K muss mindestens 335 mm"),
                             (dict(b_P=320.0), "b muss mindestens 320 mm"),
                             (dict(c=200.0, b=700.0), "zu tief"),
                             (dict(n=17), "b muss mehr als 308 mm"),
                             (dict(l_S=450.0), "l_S darf höchstens 400 mm")):
            with self.subTest(satz):
                p, v = konsole(**felder)
                self.assertIn(satz, unfertig(p)[v.kennung][0])

    def test_hinweise(self):
        """Acht Stäbe in 300 mm, und vorn weniger als halb so hoch."""
        p, _ = konsole(n=8, h_v=150.0)
        saetze = " ".join(str(b.get("text")) for b in gerechnet(p)["protokoll"] if b["art"] == "hinweis")
        self.assertIn("liegen dicht", saetze)
        self.assertIn("weniger als halb so hoch", saetze)


if __name__ == "__main__":
    unittest.main()
