"""
Betonierfuge und Bewehrungsanschluss gegen Zahlen, die von Hand gerechnet sind (SIA 262:2025).

Ein Meter einer glatten Fuge von 250 mm Dicke in C25/30, ⌀12 alle 150 mm an
beiden Seiten: A_s = 1508 mm². In der Fuge zählen 0.5 · 16.67 = 8.33 N/mm² und
0.8 · 435 = 348 N/mm², die Stäbe zusammen also 524.5 kN.
"""

import math
import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.fuge import Fuge, Fugenflaeche, Stabende, Stablage, Staebe, gleichgewicht
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile, zeichnung

MN, SCHUB, LAENGE = "Normalkraft und Moment in der Fuge", "Schub in der Fuge", "Länge der Stäbe"
F_YD = 500.0 / 1.15


def fuge(art="betonierfuge", N=0.0, V=0.0, M=0.0, oben="C25/30", **felder):
    """Ein Projekt mit einer Fuge und einer Kombination."""
    p = Projekt(name="Probe")
    unten = p.beton("C25/30").kennung
    v = p.verbindung("Fuge", art=art, beton=unten, betonstahl=p.stahl("B500B").kennung,
                     beton_2=unten if oben == "C25/30" else p.beton(oben).kennung, **{art: felder})
    v.kombination("GZT", N=N, V=V, M=M)
    return p, v


def anschluss(**angaben):
    return fuge("bewehrungsanschluss", **angaben)


def grund(paar):
    """Warum sie nicht rechnet -- rot."""
    [(satz, falsch)] = unfertig(paar[0]).values()
    assert falsch
    return satz


def ist(paar):
    p, v = paar
    return urteile(gerechnet(p), v)


def stand(paar):
    p, v = paar
    return staende(gerechnet(p), v)


def l_bd(D, c_d, f_ck=25.0, sigma=F_YD):
    return (50.0 * D * (sigma / 435.0) ** 1.5 * math.sqrt(25.0 / f_ck) * (D / 20.0) ** (1.0 / 3.0)
            * math.sqrt(1.5 * D / c_d))


class TestGleichgewicht(unittest.TestCase):

    def baustein(self, lage=Stablage.BEIDSEITS):
        c = 0.035 if lage is Stablage.BEIDSEITS else 0.119
        return Fuge(1.0, 0.25, Fugenflaeche.GLATT, 25e6 / 3.0,
                    Staebe(0.012, 0.15, lage, c, 0.45, 0.45, Stabende.GERADE), 0.8 * F_YD * 1e6, False, False)

    def test_n_und_m_sind_im_gleichgewicht(self):
        """Der Block drückt mit Z + P, um die Mitte: (Z + P) · (d − x)/2 + Z · z_s = M."""
        for lage in Stablage:
            f = self.baustein(lage)
            for N, M in ((-100e3, 30e3), (0.0, 25e3), (80e3, 12e3)):
                w = gleichgewicht(f, N, 0.0, M)
                C = w.x * f.b * f.f_c
                self.assertAlmostEqual(C - w.Z, -N, places=3)
                self.assertAlmostEqual(C * (f.d - w.x) / 2.0 + w.Z * f.z_s, M, places=3)

    def test_ohne_sprung_von_einem_zustand_in_den_naechsten(self):
        f = self.baustein()
        # Druck: bis M = P · (d/2 − P/(2·b·f)) hält der Beton allein; Zug: bis M = N · z_s drückt nichts.
        for N, M in ((-200e3, 200e3 * (0.125 - 200e3 / (2.0 * f.b * f.f_c))), (100e3, 100e3 * f.z_s)):
            knapp = [gleichgewicht(f, N, 0.0, M * k) for k in (1 - 1e-9, 1 + 1e-9)]
            self.assertAlmostEqual(knapp[0].Z, knapp[1].Z, delta=1.0)
            self.assertAlmostEqual(knapp[0].x, knapp[1].x, delta=1e-6)

    def test_was_nicht_geht(self):
        f = self.baustein()
        for N, M in ((-2200e3, 0.0), (0.0, 60e3), (530e3, 0.0), (300e3, 30e3)):
            self.assertIsNone(gleichgewicht(f, N, 0.0, M).Z, (N, M))


class TestSchub(unittest.TestCase):

    def test_mit_staeben_und_druck(self):
        """0.27 · 1.0 · 250 000 + 0.6 · (100 + 524.5) = 442.2 kN."""
        self.assertAlmostEqual(ist(fuge(N=-100.0, V=200.0))[SCHUB], 442.2 / 200.0, delta=0.006)

    def test_ohne_staebe(self):
        """Nur Haftung 67.5 kN, mit Druck dazu 0.6 · 100; Zug öffnet die Fuge."""
        self.assertAlmostEqual(ist(fuge(V=50.0, bewehrt=False))[SCHUB], 67.5 / 50.0, delta=0.006)
        self.assertAlmostEqual(ist(fuge(N=-100.0, V=50.0, bewehrt=False))[SCHUB], 127.5 / 50.0, delta=0.006)
        s = stand(fuge(N=5.0, V=10.0, bewehrt=False))
        self.assertEqual((s[MN], s[SCHUB], s[LAENGE]), ("verfehlt", "verfehlt", "ohne"))

    def test_zug_nimmt_haftung_und_staebe_weg(self):
        """0.6 · (524.5 − 50) = 284.7 kN, ohne Haftung."""
        self.assertAlmostEqual(ist(fuge(N=50.0, V=100.0))[SCHUB], 2.847, delta=0.006)

    def test_die_obere_grenze(self):
        """0.30 · 8.33 · 250 000 = 625 kN: auch verzahnt trägt sie nicht mehr."""
        w = ist(fuge(N=-900.0, V=500.0, flaeche="formschluessig"))
        self.assertAlmostEqual(w[SCHUB], 625.0 / 500.0, delta=0.006)

    def test_je_rauer_desto_mehr(self):
        werte = [ist(fuge(V=300.0, flaeche=f.value))[SCHUB] for f in Fugenflaeche]
        self.assertEqual(werte, sorted(werte))

    def test_der_schwaechere_beton_zaehlt(self):
        self.assertEqual(ist(fuge(N=-100.0, V=200.0, oben="C50/60"))[SCHUB], ist(fuge(N=-100.0, V=200.0))[SCHUB])
        self.assertLess(ist(fuge(N=-100.0, V=200.0, oben="C12/15"))[SCHUB], ist(fuge(N=-100.0, V=200.0))[SCHUB])

    def test_mit_moment_zaehlt_nur_was_uebrig_ist(self):
        """
        M = 30 kNm ohne N: x = 209 − √(209² − 2 · 30e6/8333) = 17.98 mm, Z = 149.8 kN.
        V_Rd = 0.27 · 17 980 + 0.6 · (524.5 − 149.8) = 229.7 kN.
        """
        self.assertAlmostEqual(ist(anschluss(V=60.0, M=30.0))[SCHUB], 229.7 / 60.0, delta=0.01)


class TestMoment(unittest.TestCase):

    def test_biegung_allein(self):
        """Eine Lage zieht 262.3 kN: x = 31.5 mm, M_Rd = 262.3 · (209 − 15.7) = 50.7 kNm."""
        self.assertAlmostEqual(ist(anschluss(M=30.0))[MN], 50.7 / 30.0, delta=0.006)

    def test_mit_druck(self):
        """P = 100: x = 43.5 mm, 362.3 · 103.3 + 262.3 · 84 = 59.4 kNm."""
        self.assertAlmostEqual(ist(anschluss(N=-100.0, M=30.0))[MN], 59.4 / 30.0, delta=0.006)

    def test_mit_viel_druck_ziehen_die_staebe_weniger(self):
        """P = 800: Z = 0.5 · 209 · 8333 − 800 = 70.8 kN, M_Rd = 870.8 · 72.75 + 70.8 · 84 = 69.3 kNm."""
        self.assertAlmostEqual(ist(anschluss(N=-800.0, M=40.0))[MN], 69.3 / 40.0, delta=0.006)

    def test_eine_offene_fuge(self):
        """N = 100, M = 5: 50 + 5/0.168 = 79.8 kN in einer Lage."""
        w = ist(anschluss(N=100.0, M=5.0))
        self.assertAlmostEqual(w[MN], 262.3 / 79.8, delta=0.01)

    def test_das_vorzeichen_des_moments_zaehlt_nicht(self):
        self.assertEqual(ist(anschluss(N=-50.0, V=20.0, M=-30.0)), ist(anschluss(N=-50.0, V=20.0, M=30.0)))

    def test_zu_viel_laesst_auch_v_nichts_uebrig(self):
        s = stand(anschluss(V=5.0, M=70.0))
        self.assertEqual((s[MN], s[SCHUB]), ("verfehlt", "verfehlt"))

    def test_eine_betonierfuge_nimmt_kein_moment(self):
        self.assertIn("ein Moment von 5 kNm", grund(fuge(V=10.0, M=5.0)))


class TestLaengen(unittest.TestCase):

    def test_beidseits_verankert(self):
        """c_d = 35 mm: 363 mm auf beiden Seiten."""
        self.assertAlmostEqual(ist(fuge(V=50.0))[LAENGE], 450.0 / l_bd(12.0, 35.0), delta=0.006)

    def test_haken_unten(self):
        """15 · 12 = 180 mm kürzer."""
        w = ist(fuge(V=50.0, ende="haken", l_u=150.0))
        self.assertAlmostEqual(w[LAENGE], 150.0 / (l_bd(12.0, 35.0) - 180.0), delta=0.006)

    def test_der_stoss_oben(self):
        for plastisch, sigma in ((True, 1.2 * F_YD), (False, F_YD)):
            l_sd = 1.2 * l_bd(12.0, 35.0, f_ck=30.0, sigma=sigma)
            w = ist(anschluss(M=10.0, plastisch=plastisch, l_o=400.0, oben="C30/37"))
            self.assertAlmostEqual(w[LAENGE], 400.0 / l_sd, delta=0.006)

    def test_in_der_mitte_zaehlt_der_rand_der_dicke(self):
        """(250 − 12)/2 = 119 mm, c_d = 3.75 · 12 = 45 mm."""
        self.assertAlmostEqual(ist(fuge(V=50.0, lage="mitte"))[LAENGE], 450.0 / l_bd(12.0, 45.0), delta=0.006)


class TestForm(unittest.TestCase):

    def test_was_nicht_passt(self):
        for paar, satz in (
                (anschluss(M=5.0, d=90.0), "d muss mehr als 94 mm sein"),
                (anschluss(M=5.0, s=24.0), "s muss mehr als 24 mm sein"),
                (fuge(V=5.0, s=12.0), "s muss mehr als 12 mm sein"),
                (anschluss(M=5.0, l_u=500.0), "l_u muss weniger als 500 mm")):
            self.assertIn(satz, grund(paar))

    def test_die_zeichnung(self):
        p, v = anschluss(M=5.0)
        bild = zeichnung(p, v)
        self.assertEqual({m["zeichen"] for s in bild["sichten"] for m in s["masse"]},
                         {"d", "l_u", "l_o", "H", "b", "s", "c"})
        kreise = [t for t in bild["sichten"][1]["teile"] if "kreis" in t]
        self.assertEqual(len(kreise), 2 * 6)

    def test_ohne_staebe_braucht_es_keinen_stahl(self):
        p, v = fuge(V=20.0, bewehrt=False)
        v.betonstahl = ""
        self.assertEqual(stand((p, v))[SCHUB], "erfuellt")


if __name__ == "__main__":
    unittest.main()
