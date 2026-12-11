"""
Der Nachweisschnitt um die gestützte Fläche (SIA 262:2025, 4.3.6.2.2 und
4.3.6.2.3): die Fälle der Figuren 22 und 23 gegen ihre Formeln von Hand.
"""

import math
import unittest

from opencivil.durchstanzen.schnitt import (
    Halbebene, Stuetzenflaeche, kandidat_wandecke, kandidat_wandende, kandidaten_stuetze,
    nachweisschnitt,
)

D_V = 0.25


def rechteck(b_x, b_y):
    return Stuetzenflaeche(((-b_x / 2, -b_y / 2), (b_x / 2, -b_y / 2),
                            (b_x / 2, b_y / 2), (-b_x / 2, b_y / 2)))


def schnitt(stuetze, raender=(), aussparungen=()):
    return nachweisschnitt(kandidaten_stuetze(stuetze, D_V / 2, 1.5 * D_V, raender),
                           d_v=D_V, achse=stuetze.achse, aussparungen=aussparungen)


class TestInnenstuetze(unittest.TestCase):
    def test_rechteck(self):
        """Figur 22b: u = 2·(b_x + b_y) + π·d_v."""
        self.assertAlmostEqual(schnitt(rechteck(0.4, 0.4)).u, 1.6 + math.pi * D_V, places=3)

    def test_rund(self):
        """Figur 22a: u = π·(D + d_v)."""
        rund = Stuetzenflaeche(((0.0, 0.0),), 0.2)
        self.assertAlmostEqual(schnitt(rund).u, math.pi * (0.4 + D_V), places=3)

    def test_umschlossene_flaeche(self):
        """Stütze, Streifen der Breite d_v/2 rundum und vier Viertelkreise."""
        n = schnitt(rechteck(0.4, 0.4))
        self.assertAlmostEqual(n.massgebend.flaeche,
                               0.16 + 1.6 * D_V / 2 + math.pi * (D_V / 2) ** 2, places=4)

    def test_grosse_stuetze_zaehlt_nur_neben_den_ecken(self):
        """Figur 23a: von einer Seite über 3·d_v zählen nur 1.5·d_v neben jeder Ecke."""
        n = schnitt(rechteck(1.2, 0.3))
        self.assertAlmostEqual(n.u, 2 * 3 * D_V + 2 * 0.3 + math.pi * D_V, places=3)
        self.assertAlmostEqual(n.massgebend.an_ecken, 2 * (1.2 - 3 * D_V), places=3)


class TestRand(unittest.TestCase):
    def test_am_rand_endet_der_schnitt(self):
        """Figur 22d: drei Seiten und zwei Viertelkreise; die Stütze steht am Rand."""
        rand = Halbebene((0.0, -1.0), 0.2)
        self.assertAlmostEqual(schnitt(rechteck(0.4, 0.4), [rand]).u,
                               3 * 0.4 + math.pi * D_V / 2, places=3)

    def test_zum_rand_nur_wenn_kuerzer(self):
        """Weit weg vom Rand gilt der geschlossene Schnitt, nah am Rand der zum Rand."""
        weit = Halbebene((0.0, -1.0), 0.2 + 2.0)
        self.assertEqual(schnitt(rechteck(0.4, 0.4), [weit]).massgebend.kandidat.name,
                         "geschlossen")
        nah = Halbebene((0.0, -1.0), 0.2 + 0.3)
        n = schnitt(rechteck(0.4, 0.4), [nah])
        self.assertEqual(n.massgebend.kandidat.name, "zum Rand")
        self.assertAlmostEqual(n.u, 2 * (0.4 + 0.3) + 0.4 + math.pi * D_V / 2, places=3)

    def test_ecke(self):
        """Eckstütze in der Ecke: zwei Seiten und ein Viertelkreis."""
        raender = [Halbebene((0.0, -1.0), 0.2), Halbebene((-1.0, 0.0), 0.2)]
        n = schnitt(rechteck(0.4, 0.4), raender)
        self.assertAlmostEqual(n.u, 2 * 0.4 + math.pi * D_V / 4, places=3)
        self.assertEqual(n.massgebend.kandidat.name, "zu beiden Rändern")


class TestWand(unittest.TestCase):
    def test_wandende(self):
        """Figur 23b: das Ende, zwei Viertelkreise und je 1.5·d_v entlang der Wand."""
        k = kandidat_wandende(0.25, D_V / 2, D_V)
        n = nachweisschnitt([k], d_v=D_V, achse=(0.125, 0.0))
        self.assertAlmostEqual(n.u, 0.25 + 3 * D_V + math.pi * D_V / 2, places=3)

    def test_wandecke(self):
        """Figur 23c: ein Viertelkreis um die äussere Ecke und je 1.5·d_v entlang jeder Wand."""
        k = kandidat_wandecke(0.25, D_V / 2, D_V)
        n = nachweisschnitt([k], d_v=D_V, achse=(0.125, 0.125))
        self.assertAlmostEqual(n.u, 3 * D_V + math.pi * D_V / 4, places=3)


class TestJeStelle(unittest.TestCase):
    def test_wie_viel_wo_zaehlt(self):
        """
        Wer sagt, wessen d an einem Punkt gilt, bekommt den Schnitt je Stelle:
        rechts der Stütze die Seite und zwei Viertelkreise, 0.4 + π·d_v/2.
        """
        stuetze = rechteck(0.4, 0.4)
        n = nachweisschnitt(kandidaten_stuetze(stuetze, D_V / 2, 1.5 * D_V, ()), d_v=D_V,
                            achse=stuetze.achse,
                            stelle=lambda p: "rechts" if p[0] > 0.2 else "links")
        je = n.massgebend.je_stelle
        self.assertAlmostEqual(sum(l for _, l in je), n.u, places=9)
        self.assertAlmostEqual(sum(l for wo, l in je if wo == "rechts"),
                               0.4 + math.pi * D_V / 2, places=3)
        self.assertEqual(schnitt(stuetze).massgebend.je_stelle, ())

    def test_an_der_grenze_genau(self):
        """
        Wo die Grenze zweier Dicken den Schnitt kreuzt, teilt er genau dort:
        über die Seiten oben und unten (x = 0.1234567) und über die Bögen
        rechts (x = 0.3, also cos θ = 0.8). Bis 2026-12-11 entschied die Mitte
        eines Teilstücks von 1 mm.
        """
        stuetze, R = rechteck(0.4, 0.4), D_V / 2
        for grenze, rechts in ((0.1234567, 0.4 + math.pi * R + 2 * (0.2 - 0.1234567)),
                               (0.3, 0.4 + 2 * R * math.acos(0.8))):
            with self.subTest(grenze=grenze):
                n = nachweisschnitt(kandidaten_stuetze(stuetze, R, 1.5 * D_V, ()), d_v=D_V,
                                    achse=stuetze.achse,
                                    stelle=lambda p: "rechts" if p[0] > grenze else "links")
                je = n.massgebend.je_stelle
                self.assertAlmostEqual(sum(l for wo, l in je if wo == "rechts"), rechts, places=9)
                self.assertAlmostEqual(sum(l for _, l in je), n.u, places=9)


class TestAussparung(unittest.TestCase):
    AUSSPARUNG = [(0.5, -0.2), (0.9, -0.2), (0.9, 0.2), (0.5, 0.2)]

    def test_hinter_der_aussparung_zaehlt_nichts(self):
        """
        Figur 23d: die Strahlen von der Achse an den Ecken (0.5; ±0.2) vorbei
        treffen die Seite bei x = 0.325 auf ±0.325·0.4 -- 0.26 m zählen nicht.
        """
        n = schnitt(rechteck(0.4, 0.4), aussparungen=[self.AUSSPARUNG])
        self.assertAlmostEqual(n.massgebend.hinter_aussparungen, 2 * 0.325 * 0.4, places=3)
        self.assertAlmostEqual(n.u, 1.6 + math.pi * D_V - 0.26, places=3)

    def test_weit_weg_mindert_nichts(self):
        """Weiter als 5·d_v vom Schnitt mindert eine Aussparung nicht."""
        weit = [(x + 1.5, y) for x, y in self.AUSSPARUNG]
        self.assertAlmostEqual(schnitt(rechteck(0.4, 0.4), aussparungen=[weit]).u,
                               1.6 + math.pi * D_V, places=3)


class TestGenau(unittest.TestCase):
    """
    Wo der Schnitt einen Plattenrand kreuzt oder einen Strahl am Rand eines
    Schattens, ist er dort geteilt, und seine Länge stimmt genau. Bis
    2026-12-11 zählte dort ein Teilstück von 1 mm ganz oder gar nicht.
    """

    R = D_V / 2

    def test_der_rand_schneidet_zwei_boegen(self):
        """
        Der Rand bei x = 0.3 schneidet die Bögen um die Ecken (0.2; ±0.2), wo
        cos w = 0.1/0.125 = 0.8. Geschlossen zählen drei Seiten, zwei
        Viertelkreise und zwei Bögen von arccos 0.8 bis π/2; zum Rand zwei
        Seiten bis an den Rand, eine Seite und zwei Viertelkreise.
        """
        n = schnitt(rechteck(0.4, 0.4), [Halbebene((1.0, 0.0), 0.3)])
        geschlossen = next(a for a in n.alle if a.kandidat.name == "geschlossen")
        bogen = self.R * (math.pi / 2 - math.acos(0.8))
        self.assertAlmostEqual(geschlossen.u, 1.2 + math.pi * self.R + 2 * bogen, places=9)
        self.assertAlmostEqual(n.u, 2 * 0.5 + 0.4 + math.pi * self.R, places=9)

    def test_ein_strahl_trifft_die_seite_einer_den_bogen(self):
        """
        Die Aussparung (0.6…0.8; 0.45…0.65) wirft ihren Schatten von
        w₁ = atan(0.45/0.8) bis w₂ = atan(0.65/0.6). w₁ trifft die Seite
        x = 0.325 auf der Höhe 0.325·tan w₁, w₂ den Bogen um M = (0.2; 0.2).
        """
        loch = [(0.6, 0.45), (0.8, 0.45), (0.8, 0.65), (0.6, 0.65)]
        n = schnitt(rechteck(0.4, 0.4), aussparungen=[loch])
        w_1, w_2 = math.atan2(0.45, 0.8), math.atan2(0.65, 0.6)
        # Wo der Strahl w₂ den Kreis um M verlässt: |s·e − M| = R, die grössere Lösung.
        e = (math.cos(w_2), math.sin(w_2))
        b = 0.2 * (e[0] + e[1])
        s = b + math.sqrt(b * b - 0.08 + self.R ** 2)
        auf_bogen = math.atan2(s * e[1] - 0.2, s * e[0] - 0.2)
        self.assertAlmostEqual(n.massgebend.hinter_aussparungen,
                               0.2 - 0.325 * math.tan(w_1) + self.R * auf_bogen, places=9)


if __name__ == "__main__":
    unittest.main()
