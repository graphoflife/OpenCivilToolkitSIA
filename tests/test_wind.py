"""
Die Windlast nach SIA 261:2020, Kap. 6 und Anhang C, gegen Werte von Hand:
der Staudruck, die Reduktionsfaktoren, die Wahl der Tabelle, die
Bezugsflächen. Und die Gegenprobe der abgelesenen Beiwerte: die Drücke der
grossen Flächen, über das Gebäude ihrer Tabelle summiert, geben deren
Kraftbeiwerte.
"""

import math
import unittest

from opencivil.einwirkungen import wind
from opencivil.einwirkungen.schnee import Dach, Dachform
from opencivil.einwirkungen.wind import (
    Beiwertwahl, Gelaende, Undichtheit, Windort, c_d_ist_eins, c_h, c_red, c_red_bei, rechne,
)
from opencivil.einwirkungen.windbeiwerte import DACH, STREIFEN, TABELLEN, UNDICHT, WAENDE, naechste


def halle(links=20.0, rechts=45.0, b=30.0, d=15.0):
    return Dach(Dachform.SATTEL, b=b, d=d, alpha=(links, rechts))


def flach(b, d):
    return Dach(Dachform.FLACH, b=b, d=d)


def mittel(paar):
    return sum(paar) / 2.0


def summiert(tabelle, zeile):
    """
    Die Kraftbeiwerte aus den Drücken: jede Fläche mal ihr Anteil quer, längs
    und lotrecht, am Gebäude der Tabelle. Der Innendruck hebt sich auf.
    """
    h = tabelle.h[1]
    links, rechts = (math.tan(math.radians(abs(a))) for a in tabelle.neigung)
    c = {f: mittel(zeile.c_pe[f]) for f in (*WAENDE, *DACH)}
    dach_links, dach_rechts = (c["E"] + c["F"]) / 2.0, (c["G"] + c["H"]) / 2.0
    if tabelle.neigung[0] < 0.0:
        # Das Pultdach fällt von A nach B; E und F sind seine hohe Hälfte.
        quer = (c["A"] * h - c["B"] * (h - rechts)
                - (dach_links + dach_rechts) / 2.0 * rechts) / h
        return quer, c["C"] - c["D"], (dach_links + dach_rechts) / 2.0
    first = rechts / (links + rechts) if links + rechts else 0.5
    hoch = first * links
    quer = (c["A"] * (h - hoch) - c["B"] * (h - hoch) + dach_links * hoch - dach_rechts * hoch) / h
    return quer, c["C"] - c["D"], dach_links * first + dach_rechts * (1.0 - first)


class TestBeiwerte(unittest.TestCase):
    #: Wo die Norm rundet oder für «±» einen der beiden Werte nimmt: so weit
    #: darf die Summe daneben liegen. Überall sonst höchstens 0.03.
    GERUNDET = {(36, 15.0): 0.07, (36, 45.0): 0.07, (40, 45.0): 0.11, (41, 180.0): 0.16}

    def test_die_druecke_geben_die_kraftbeiwerte(self):
        """So fällt jede falsch gelesene Zahl der Flächen A bis H auf."""
        for tabelle in TABELLEN.values():
            for zeile in tabelle.zeilen:
                with self.subTest(tabelle=tabelle.nummer, phi=zeile.phi):
                    grenze = self.GERUNDET.get((tabelle.nummer, zeile.phi), 0.03)
                    for soll, ist in zip(zeile.c_f, summiert(tabelle, zeile)):
                        self.assertLessEqual(abs(soll - ist), grenze + 1e-9)

    def test_jede_zeile_ist_vollstaendig(self):
        self.assertEqual(list(TABELLEN), list(range(31, 42)))
        for tabelle in TABELLEN.values():
            for zeile in tabelle.zeilen:
                self.assertEqual(tuple(zeile.c_pe), (*WAENDE, *DACH, *STREIFEN))
                self.assertEqual(tuple(zeile.c_pi), UNDICHT)
                self.assertTrue(all(oben >= unten for oben, unten in
                                    (*zeile.c_pe.values(), *zeile.c_pi.values())))

    def test_von_rechts_gespiegelt(self):
        tabelle = TABELLEN[36].fuer((30.0, 30.0))
        self.assertEqual([z.phi for z in tabelle.zeilen], [0.0, 15.0, 45.0, 90.0, 180.0])
        von_links, von_rechts = tabelle.zeilen[0], tabelle.zeilen[-1]
        self.assertEqual(von_rechts.c_pe["B"], von_links.c_pe["A"])
        self.assertEqual(von_rechts.c_pe["G"], von_links.c_pe["E"])
        self.assertEqual(von_rechts.c_pi["B"], von_links.c_pi["A"])
        self.assertEqual(von_rechts.c_f, (-0.89, 0.0, -0.13))

    def test_ungleiche_seiten_mit_der_steilen_rechts(self):
        """Tabelle 41 hat 60° links; steht das Gebäude andersherum, kommt 0° aus ihren 180°."""
        gedreht = TABELLEN[41].fuer((30.0, 60.0))
        self.assertEqual([z.phi for z in gedreht.zeilen], [0.0, 90.0, 135.0, 165.0, 180.0])
        self.assertEqual(gedreht.neigung, (30.0, 60.0))
        self.assertEqual(gedreht.zeilen[0].c_f[0], 1.29)
        self.assertEqual(gedreht.zeilen[0].c_pe["A"], (0.6, 0.6))
        self.assertIs(TABELLEN[41].fuer((60.0, 30.0)), TABELLEN[41])

    def test_die_naechste_tabelle(self):
        for (h, b, d, neigung), nummer in (
                ((6.0, 40.0, 20.0, (0.0, 0.0)), 31), ((12.0, 12.0, 12.0, (0.0, 0.0)), 32),
                ((10.0, 30.0, 15.0, (20.0, 45.0)), 36), ((25.0, 10.0, 10.0, (10.0, 10.0)), 34),
                ((12.0, 40.0, 10.0, (-30.0, 30.0)), 40), ((12.0, 40.0, 10.0, (30.0, 60.0)), 41)):
            with self.subTest(nummer=nummer):
                self.assertEqual(naechste(h, b, d, neigung).nummer, nummer)

    def test_jede_tabelle_ist_sich_selbst_die_naechste(self):
        for t in TABELLEN.values():
            self.assertEqual(naechste(t.h[1], t.b, 1.0, t.neigung).nummer, t.nummer)


class TestStaudruck(unittest.TestCase):
    def test_von_hand(self):
        """Bei 10 m ist das Profil der Kategorie III auf 1.0 geeicht (6.2.1.3)."""
        for gelaende, soll in ((Gelaende.SEE, 1.460), (Gelaende.EBENE, 1.228),
                               (Gelaende.LAND, 1.003), (Gelaende.STADT, 0.739)):
            with self.subTest(gelaende=gelaende):
                self.assertAlmostEqual(c_h(gelaende, 10.0), soll, places=3)
        self.assertAlmostEqual(rechne(Windort(0.9), halle(), 10.0).q_p, 0.902, places=3)

    def test_unter_der_kleinsten_hoehe_gleich(self):
        self.assertEqual(c_h(Gelaende.LAND, 3.0), c_h(Gelaende.LAND, 5.0))
        self.assertEqual(c_h(Gelaende.STADT, 5.0), c_h(Gelaende.STADT, 10.0))
        self.assertLess(c_h(Gelaende.LAND, 5.0), c_h(Gelaende.LAND, 6.0))

    def test_ueber_30_m_gilt_in_der_stadt_das_freie_feld(self):
        self.assertLess(c_h(Gelaende.STADT, 30.0), c_h(Gelaende.LAND, 30.0))
        self.assertEqual(c_h(Gelaende.STADT, 31.0), c_h(Gelaende.LAND, 31.0))


class TestReduktionsfaktor(unittest.TestCase):
    def test_im_diagramm(self):
        """Auf den Kurven, wie im Bild abgelesen, und dazwischen."""
        for h, breite, soll in ((40.7, 40.7, 0.785), (20.7, 103.5, 0.705), (10.7, 21.4, 0.836)):
            self.assertAlmostEqual(c_red(h, breite), soll, places=3)
        self.assertTrue(c_red(20.7, 2 * 20.7) < c_red(20.7, 1.5 * 20.7) < c_red(20.7, 20.7))

    def test_faellt_mit_hoehe_und_breite(self):
        for h in (6.0, 12.0, 25.0, 50.0):
            werte = [c_red(h, h * beta) for beta in (0.05, 0.1, 0.3, 1.0, 3.0, 10.0, 40.0)]
            self.assertEqual(werte, sorted(werte, reverse=True))

    def test_schraeg_gilt_der_unguenstigere(self):
        dach = flach(30.0, 10.0)
        quer, laengs = c_red(10.0, 30.0), c_red(10.0, 10.0)
        self.assertEqual([c_red_bei(phi, dach, 10.0) for phi in (0.0, 15.0, 45.0, 90.0, 180.0)],
                         [quer, laengs, laengs, laengs, quer])


class TestKraefte(unittest.TestCase):
    def test_die_halle_von_hand(self):
        """
        Tabelle 36: Q_1 = 0.809 · 0.89 · 0.902 · 30 · 10 = 195 kN; der Giebel
        ist 15 · (10 − 4.0/2) = 120 m² gross; Q_3 = −0.43 · 0.902 · 450.
        """
        befund = rechne(Windort(0.9), halle(), 10.0)
        self.assertEqual(befund.tabelle.nummer, 36)
        self.assertEqual([round(x, 1) for x in befund.A_ref], [300.0, 120.0, 450.0])
        self.assertEqual([round(befund.groesste(i).Q[i], 1) for i in range(3)], [194.9, 83.7, -174.6])
        self.assertEqual([befund.groesste(i).phi for i in range(3)], [0.0, 90.0, 45.0])
        self.assertEqual(befund.meldungen, ())

    def test_der_giebel_ist_die_bezugsflaeche_der_norm(self):
        """Am Gebäude der Tabelle 36 gibt er 0.71 · d · h, wie sie sagt."""
        _, giebel, _ = wind.bezugsflaechen(halle(30.0, 30.0, b=20.0, d=10.0), 5.0)
        self.assertAlmostEqual(giebel / (10.0 * 5.0), 0.71, places=2)

    def test_c_d_vergroessert_die_kraefte_nicht_die_druecke(self):
        eins, zwei = (rechne(Windort(0.9), halle(), 10.0, c_d=c) for c in (1.0, 2.0))
        self.assertAlmostEqual(zwei.bilder[0].Q[0], 2.0 * eins.bilder[0].Q[0])
        self.assertEqual(zwei.bilder[0].q_e, eins.bilder[0].q_e)


class TestInnendruck(unittest.TestCase):
    def test_aussen_weniger_innen(self):
        """Undicht in der Wand links: innen +0.6 wie aussen; dort hebt es sich auf."""
        bild = rechne(Windort(0.9), halle(), 10.0, undichtheit=Undichtheit.LINKS).bilder[0]
        self.assertAlmostEqual(bild.netto("A")[0], 0.0)
        self.assertAlmostEqual(bild.netto("B")[0], (-0.35 - 0.6) * 0.9024, places=3)

    def test_wo_er_beide_vorzeichen_hat(self):
        """Gleichmässig undicht ist es ±0.1: an der Wand links 0.7 und 0.5."""
        gross, klein = rechne(Windort(0.9), halle(), 10.0).bilder[0].netto("A")
        self.assertAlmostEqual(gross, 0.7 * 0.9024, places=3)
        self.assertAlmostEqual(klein, 0.5 * 0.9024, places=3)


class TestMeldungen(unittest.TestCase):
    def test_niedriger_als_das_dach(self):
        befund = rechne(Windort(0.9), halle(), 4.0)
        self.assertFalse(befund.gerechnet)
        self.assertTrue(befund.meldungen[0].haelt_an)
        self.assertIn("4.00 m", befund.meldungen[0].text)

    def test_die_form_passt_nicht(self):
        """Eine Halle 100 × 20 m ist fünfmal so lang wie breit, Tabelle 31 gilt für eins zu eins."""
        [meldung] = rechne(Windort(0.9), flach(100.0, 20.0), 5.0,
                           wahl=Beiwertwahl.T31).meldungen
        self.assertFalse(meldung.haelt_an)
        self.assertIn("5.00", meldung.text)

    def test_hoch_und_schlank_braucht_c_d(self):
        """36 m hoch auf 8 m: mehr als viermal so hoch wie tief (6.3.5)."""
        self.assertTrue(c_d_ist_eins(flach(4.0, 3.0), 15.0))
        self.assertTrue(c_d_ist_eins(flach(10.0, 8.0), 32.0))
        self.assertFalse(c_d_ist_eins(flach(10.0, 8.0), 36.0))
        self.assertFalse(c_d_ist_eins(flach(50.0, 50.0), 101.0))
        for c_d, soll in ((1.0, True), (1.1, False)):
            texte = " ".join(m.text for m in rechne(Windort(0.9), flach(10.0, 8.0), 36.0, c_d).meldungen)
            self.assertEqual("261/1" in texte, soll)


if __name__ == "__main__":
    unittest.main()
