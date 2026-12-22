"""
Von wo bis wo sich ein Balken durchbiegt.

Die Norm misst gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1). Geprüft wird
gegen geschlossene Lösungen, und dass es nicht darauf ankommt, wie der Balken
gezeichnet ist: mit einem Knoten im Feld, mit gedrehten Stäben, im Raum.
"""

import unittest

from opencivil.projekt import Projekt


def system(*linien, lager, last=None, art="balkensystem", gelenk=()):
    """
    Ein System aus Linien ``(von, bis)`` und Lagern ``(Ort, Art)``, die
    10 kN/m auf den Linien ``last`` (Nummern, ohne Angabe alle). Jeder Stab
    300/300 aus C30/37, EI = 22 693 kNm².
    """
    p = Projekt(name="Felder")
    p.beton("C30/37")
    p.stahl("B500B")
    s = getattr(p, art)("S")
    q = s.querschnitt("R", "rechteck", b=300.0, h=300.0)
    m = s.beton("b1")
    fall = s.lastfall("G")
    for i, (von, bis) in enumerate(linien):
        linie = s.linie(von, bis, querschnitt=q, material=m, gelenk_ende=i in gelenk)
        if last is None or i in last:
            s.stablast(fall, linie, wert=10.0)
    for ort, wie in lager:
        s.lager_an(ort, wie)
    e = p.rechnen()
    e.bericht()
    return e.balkensystem(s.kennung)


def gemessen(befund, stab, groesse="f_z"):
    """``(|f| in mm, Feld)`` an der massgebenden Stelle eines Stabs."""
    v = befund.verlaeufe("G")[stab]
    x, f = v.extrem(groesse).massgebend
    return abs(f) * 1e3, v.feld(groesse, x)


class TestFelder(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        eins = system(((0, 0), (6, 0)), lager=[((0, 0), "gelenkig"), ((6, 0), "verschieblich")])
        cls.ganz, cls.feld_ganz = gemessen(eins, "L1")

    def test_ein_stab_von_lager_zu_lager(self):
        self.assertAlmostEqual(self.ganz, 7.436, places=2)
        self.assertEqual((self.feld_ganz.laenge, self.feld_ganz.kragarm), (6.0, False))
        self.assertAlmostEqual(self.feld_ganz.verhaeltnis(self.ganz / 1e3), 807, delta=1)

    def test_ein_knoten_im_feld_aendert_nichts(self):
        """Bis 2026-12-22 zeigten beide Hälften 1.60 mm."""
        for linien in (((0, 0), (3, 0)), ((3, 0), (6, 0))), (((0, 0), (3, 0)), ((6, 0), (3, 0))):
            with self.subTest(linien=linien):
                b = system(*linien, lager=[((0, 0), "gelenkig"), ((6, 0), "verschieblich")])
                for stab in ("L1", "L2"):
                    f, feld = gemessen(b, stab)
                    self.assertAlmostEqual(f, self.ganz, places=6)
                    self.assertEqual((feld.laenge, feld.name), (6.0, "L1–L2"))

    def test_kragarm_mit_der_doppelten_laenge(self):
        """q·L⁴/(8·EI) -- bis 2026-12-22 zeigte er 0.14 mm."""
        b = system(((0, 0), (2, 0)), lager=[((0, 0), "eingespannt")])
        f, feld = gemessen(b, "L1")
        # Aus dem Einfeldträger: 5/384·6⁴ zu 1/8·2⁴.
        self.assertAlmostEqual(f, self.ganz * (2 ** 4 / 8) / (5 * 6 ** 4 / 384), places=6)
        self.assertEqual((feld.laenge, feld.kragarm), (4.0, True))

    def test_auskragung_zaehlt_ab_dem_auflager(self):
        b = system(((0, 0), (6, 0)), ((6, 0), (8, 0)), last=(1,),
                   lager=[((0, 0), "gelenkig"), ((6, 0), "verschieblich")])
        _, innen = gemessen(b, "L1")
        _, aussen = gemessen(b, "L2")
        self.assertEqual((innen.laenge, innen.kragarm), (6.0, False))
        self.assertEqual((aussen.laenge, aussen.kragarm), (4.0, True))

    def test_eine_stuetze_auf_dem_traeger_verdeckt_nichts(self):
        """Der Abfangträger: die Stütze steht auf ihm und trägt ihn nicht."""
        b = system(((0, 0), (3, 0)), ((3, 0), (6, 0)), ((3, 0), (3, 3)), last=(0, 1),
                   lager=[((0, 0), "gelenkig"), ((6, 0), "verschieblich")])
        f, feld = gemessen(b, "L1")
        self.assertAlmostEqual(f, self.ganz, places=6)
        self.assertEqual(feld.laenge, 6.0)

    def test_eine_stuetze_darunter_teilt_das_feld(self):
        b = system(((0, 0), (3, 0)), ((3, 0), (6, 0)), ((3, 0), (3, -3)), last=(0, 1),
                   lager=[((0, 0), "gelenkig"), ((6, 0), "verschieblich"), ((3, -3), "gelenkig")])
        _, feld = gemessen(b, "L1")
        self.assertEqual((feld.laenge, feld.name), (3.0, "L1"))

    def test_kein_feld_ueber_ein_lager_hinweg(self):
        """Auch wo ein Stab über das Lager in seiner Mitte durchläuft."""
        b = system(((0, 0), (12, 0)), ((6, 0), (6, 3)), last=(0,),
                   lager=[((0, 0), "gelenkig"), ((6, 0), "verschieblich"), ((12, 0), "verschieblich")])
        f, feld = gemessen(b, "L1")
        self.assertEqual(feld.laenge, 6.0)
        # Zweifeldträger: q·L⁴/(185·EI).
        self.assertAlmostEqual(f, self.ganz / (5 / 384) / 184.6, places=2)

    def test_ein_gelenk_beendet_das_feld_nicht(self):
        """Gerberträger: das Gelenk senkt sich, und das zählt."""
        b = system(((0, 0), (2, 0)), ((2, 0), (6, 0)), gelenk=(0,),
                   lager=[((0, 0), "eingespannt"), ((6, 0), "verschieblich")])
        self.assertEqual(gemessen(b, "L1")[1].laenge, 6.0)
        am_gelenk = b.verlaeufe("G")["L1"].bei(2.0)
        self.assertGreater(abs(am_gelenk["f_z"]), 1e-4)
        self.assertAlmostEqual(am_gelenk["f_z"], am_gelenk["w"], places=12)

    def test_fachwerk_senkt_sich_als_ganzes(self):
        """Der Untergurt misst von Lager zu Lager, nicht von Knoten zu Knoten."""
        unten = [((i, 0), (i + 1, 0)) for i in range(4)]
        oben = [((i, 1), (i + 1, 1)) for i in range(4)]
        stege = [((i, 0), (i, 1)) for i in range(5)] + [((i, 0), (i + 1, 1)) for i in range(4)]
        b = system(*unten, *oben, *stege, last=(4, 5, 6, 7),
                   lager=[((0, 0), "gelenkig"), ((4, 0), "verschieblich")])
        _, feld = gemessen(b, "L2")
        self.assertEqual((feld.laenge, feld.name), (4.0, "L1–L4"))

    def test_im_raum_dasselbe(self):
        lager = [((0, 0, 0), "eingespannt"), ((6, 0, 0), "eingespannt")]
        eins = system(((0, 0, 0), (6, 0, 0)), lager=lager, art="balkensystem3d")
        zwei = system(((0, 0, 0), (3, 0, 0)), ((6, 0, 0), (3, 0, 0)), lager=lager, art="balkensystem3d")
        f, feld = gemessen(eins, "L1")
        self.assertGreater(f, 0.1)
        for stab in ("L1", "L2"):
            g, feld = gemessen(zwei, stab)
            self.assertAlmostEqual(g, f, places=6)
            self.assertEqual(feld.laenge, 6.0)


if __name__ == "__main__":
    unittest.main()
