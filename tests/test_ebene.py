"""
Die ebene Geometrie aller Apps an einer Stelle (Umbau 3.12, 2026-12-11):
:mod:`opencivil.core.ebene` -- Fläche, Schwerpunkt, Lage eines Punkts,
Kreuzung, Abschneiden, Hülle. Bis dahin stand das meiste zwei- bis viermal
da, in Querschnitt, Decke, Durchstanzen, Böschung und im Bild der Druckzone.
"""

import math
import unittest

from opencivil.core import ebene

QUADRAT = [(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0)]

#: Ein L, gegen den Uhrzeigersinn: nicht konvex.
WINKEL = [(0.0, 0.0), (3.0, 0.0), (3.0, 1.0), (1.0, 1.0), (1.0, 3.0), (0.0, 3.0)]


class TestFlaeche(unittest.TestCase):

    def test_das_vorzeichen_sagt_den_umlaufsinn(self):
        self.assertEqual(ebene.flaeche(QUADRAT), 4.0)
        self.assertEqual(ebene.flaeche(QUADRAT[::-1]), -4.0)
        self.assertEqual(ebene.gegen_uhrzeiger(QUADRAT[::-1]), QUADRAT)
        self.assertEqual(ebene.flaeche(WINKEL), 5.0)

    def test_schwerpunkt(self):
        self.assertEqual(ebene.schwerpunkt(QUADRAT, 1e-9), (1.0, 1.0))
        x, y = ebene.schwerpunkt(WINKEL, 1e-9)
        self.assertAlmostEqual(x, (3.0 * 1.5 + 2.0 * 0.5) / 5.0)
        self.assertAlmostEqual(y, (3.0 * 0.5 + 2.0 * 2.0) / 5.0)

    def test_ohne_flaeche_das_mittel_der_ecken(self):
        """Ein Punkt ist sein eigener Schwerpunkt, eine Strecke hat ihn in der Mitte."""
        self.assertEqual(ebene.schwerpunkt([(1.0, 2.0)], 1e-9), (1.0, 2.0))
        self.assertEqual(ebene.schwerpunkt([(0.0, 0.0), (4.0, 2.0)], 1e-9), (2.0, 1.0))


class TestAbschneiden(unittest.TestCase):

    def test_halbebene(self):
        links = ebene.halbebene(QUADRAT, (1.0, 0.0), 0.5)
        self.assertEqual(ebene.flaeche(links), 1.0)
        self.assertEqual(ebene.halbebene(QUADRAT, (1.0, 0.0), -1.0), [])
        self.assertEqual(ebene.halbebene(QUADRAT, (1.0, 0.0), 5.0), QUADRAT)

    def test_eine_ecke_auf_der_geraden_zaehlt_einmal(self):
        """Läuft die Gerade durch zwei Ecken, kommt keine doppelt zurück."""
        teil = ebene.halbebene(QUADRAT, (1.0, 1.0), 2.0)
        self.assertEqual(teil, [(0.0, 0.0), (2.0, 0.0), (0.0, 2.0)])
        self.assertEqual(len(set(teil)), len(teil))

    def test_auch_ein_vieleck_das_nicht_konvex_ist(self):
        """Zerfällt der Teil, heben sich die Kanten auf der Geraden in der Fläche auf."""
        oben = ebene.halbebene(WINKEL, (0.0, -1.0), -0.5)
        self.assertAlmostEqual(ebene.flaeche(oben), 5.0 - 3.0 * 0.5)

    def test_in_konvex(self):
        dreieck = [(1.0, 1.0), (5.0, 1.0), (1.0, 5.0)]
        self.assertAlmostEqual(ebene.flaeche(ebene.in_konvex(QUADRAT, dreieck)), 1.0)
        weit_weg = [(10.0, 10.0), (11.0, 10.0), (10.0, 11.0)]
        self.assertEqual(ebene.in_konvex(QUADRAT, weit_weg), [])

    def test_konvexe_huelle(self):
        huelle = ebene.konvexe_huelle(WINKEL + [(0.5, 0.5), (2.0, 0.0)])
        self.assertEqual(huelle, ((0.0, 0.0), (3.0, 0.0), (3.0, 1.0), (1.0, 3.0), (0.0, 3.0)))
        self.assertEqual(ebene.konvexe_huelle([(1.0, 1.0)]), ((1.0, 1.0),))


class TestGeraden(unittest.TestCase):

    def test_kreuzung(self):
        u, k = ebene.kreuzung((0.0, 0.0), (2.0, 2.0), (0.0, 2.0), (2.0, 0.0))
        self.assertEqual((u, k), (0.5, 0.5))
        # Ausserhalb der Strecken: die Anteile sagen es.
        u, k = ebene.kreuzung((0.0, 0.0), (1.0, 0.0), (3.0, -1.0), (3.0, 1.0))
        self.assertEqual((u, k), (3.0, 0.5))

    def test_parallel_kreuzt_nicht(self):
        self.assertIsNone(ebene.kreuzung((0.0, 0.0), (1.0, 1.0), (0.0, 1.0), (5.0, 6.0)))
        self.assertIsNone(ebene.kreuzung((0.0, 0.0), (1.0, 0.0), (2.0, 0.0), (3.0, 0.0)))

    def test_gerade_im_rechteck(self):
        rechteck = (0.0, 0.0, 4.0, 2.0)
        self.assertEqual(ebene.gerade_im_rechteck((1.0, 1.0), (1.0, 0.0), rechteck),
                         ((0.0, 1.0), (4.0, 1.0)))
        a, b = ebene.gerade_im_rechteck((0.0, 0.0), (1.0, 1.0), rechteck)
        self.assertEqual((a, b), ((0.0, 0.0), (2.0, 2.0)))
        self.assertIsNone(ebene.gerade_im_rechteck((0.0, 3.0), (1.0, 0.0), rechteck))

    def test_abstand_zur_strecke(self):
        self.assertEqual(ebene.abstand_zur_strecke((1.0, 1.0), (0.0, 0.0), (2.0, 0.0)), 1.0)
        self.assertEqual(ebene.abstand_zur_strecke((5.0, 4.0), (0.0, 0.0), (2.0, 0.0)), 5.0)
        punkt = ebene.naechster_auf_strecke((1.0, 1.0), (0.0, 0.0), (0.0, 0.0))
        self.assertEqual(punkt, (0.0, 0.0))


class TestLage(unittest.TestCase):

    def test_innen_rand_aussen(self):
        self.assertEqual(ebene.lage((0.5, 0.5), WINKEL, 1e-9), 1)
        self.assertEqual(ebene.lage((2.0, 2.0), WINKEL, 1e-9), -1)
        self.assertEqual(ebene.lage((1.0, 2.0), WINKEL, 1e-9), 0)

    def test_die_toleranz_ist_die_des_fragenden(self):
        """Ein Tausendstel neben dem Rand: in mm liegt er darauf, in m nicht."""
        p = (1.0 + 1e-3, 2.0)
        self.assertEqual(ebene.lage(p, WINKEL, 1e-2), 0)
        self.assertEqual(ebene.lage(p, WINKEL, 1e-6), -1)

    def test_ein_strahl_durch_eine_ecke_zaehlt_einmal(self):
        raute = [(0.0, -1.0), (1.0, 0.0), (0.0, 1.0), (-1.0, 0.0)]
        self.assertEqual(ebene.lage((-0.5, 0.0), raute, 1e-9), 1)
        self.assertEqual(ebene.lage((-2.0, 0.0), raute, 1e-9), -1)
        self.assertTrue(math.isclose(ebene.abstand_zum_rand((0.0, 0.0), raute), math.sqrt(0.5)))


if __name__ == "__main__":
    unittest.main()
