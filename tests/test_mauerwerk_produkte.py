"""
Die Wand aus Mauerwerk, Schritt 14g: ihre Produkte -- Sturzbretter über den
vorfabrizierten Stürzen, Lagerfugenbewehrung unter den Brüstungen und
Anschlussanker an den gehaltenen Rändern, je mit Masse, Menge und Quelle --
und wo die Liste steht: in der Antwort an die Oberfläche und im Bericht.
"""

import unittest

from opencivil.bericht.markdown import als_markdown
from opencivil.mauerwerk import produkte
from opencivil.mauerwerk.modell import Anforderung, Seitenrand, Sturzart, Wand
from opencivil.mauerwerk.produkte import STURZBRETTER, bretter, laenge
from opencivil.projekt import Projekt
from opencivil.projekt.mauerwerk import rechteck
from opencivil.web import dienst
from tests.karten import arten, block, saetze
from tests.test_mauerwerk import WAND, oeffnung

#: Ein Fenster mit vorfabriziertem Sturz, 1.2 m breit, die Brüstung 0.9 m hoch.
FENSTER = oeffnung("O2", 2.8, 0.9, 4.0, 2.1, sturz=Sturzart.VORFABRIZIERT)


def breiten(t):
    """Welche Bretter die Dicke ``t`` in mm decken, ihre Breiten in mm."""
    return [round(b.breite * 1e3) for b in bretter(t / 1e3)]


def liste(*oeffnungen, t=175, **felder):
    """Die Stückliste der Wand des Beispiels, 6 × 2.7 m, mit diesen Öffnungen."""
    return produkte.stueckliste(Wand(umrisse=(WAND,), oeffnungen=oeffnungen, **felder), t / 1e3)


def zeilen(stueckliste, produkt):
    """Die Zeilen, deren Produkt so beginnt: Wo, Masse, Menge."""
    return [(z.ort, z.masse, z.menge) for z in stueckliste.zeilen if z.produkt.startswith(produkt)]


def zeile(stueckliste, produkt):
    """Die erste Zeile, deren Produkt so beginnt."""
    return next(z for z in stueckliste.zeilen if z.produkt.startswith(produkt))


def meldungen(stueckliste):
    """Je Meldung ihr Text und ob sie rot ist."""
    return [(m.text, m.fehler) for m in stueckliste.meldungen]


class TestSturzbretter(unittest.TestCase):
    """Stahlton-Sturzbrett nach AGZ und dem Mauerwerkshandbuch, S. 21."""

    def test_unter_200_mm_das_breiteste_das_passt(self):
        self.assertEqual([breiten(t) for t in (75, 145, 175, 199)], [[75], [125], [175], [175]])

    def test_ab_200_mm_zwei_schmale(self):
        """Gleiche, wo sie die Dicke ebenso gut decken -- 240 mm decken 125 + 100 am besten."""
        self.assertEqual([breiten(t) for t in (200, 240, 250, 300, 365)],
                         [[100, 100], [125, 100], [125, 125], [150, 150], [175, 175]])

    def test_zu_duenn_fuer_jedes(self):
        self.assertEqual(breiten(60), [])

    def test_die_laenge_ab_lager(self):
        """Alle 20 cm ab 1.0 m: für 1.5 m das Brett von 1.6 m, für genau 1.6 m dasselbe."""
        self.assertEqual(laenge(bretter(0.175), 1.5), (1.6, False))
        self.assertEqual(laenge(bretter(0.175), 1.6), (1.6, False))

    def test_ueber_3_m_auf_bestellung(self):
        self.assertEqual(laenge(bretter(0.175), 3.2), (4.0, True))

    def test_keines_so_lang(self):
        self.assertEqual(laenge(bretter(0.175), 6.5), (None, False))

    def test_zwei_bretter_gibt_es_nur_in_der_laenge_beider(self):
        """Das Brett von 75 mm gibt es bis 1.6 m, das von 100 mm auch länger."""
        self.assertEqual(laenge(STURZBRETTER[:2], 1.7), (None, False))

    def test_die_zeile_eines_fensters(self):
        """1.2 m + 2 · 0.15 m = 1.5 m: das Brett von 1.6 m, 23 kg/m · 1.6 m = 36.8 kg."""
        s = liste(FENSTER)
        self.assertEqual(zeilen(s, "Stahlton"), [("O2", "L = 1.60 m", "1 Stück")])
        brett = zeile(s, "Stahlton")
        self.assertEqual(brett.produkt, "Stahlton-Sturzbrett 175/65")
        self.assertAlmostEqual(brett.gewicht, 36.8, places=6)

    def test_zwei_bretter_in_einer_zeile(self):
        brett = zeile(liste(FENSTER, t=250), "Stahlton")
        self.assertEqual((brett.produkt, brett.menge), ("Stahlton-Sturzbrett 125/65", "2 Stück"))
        self.assertAlmostEqual(brett.gewicht, 2 * 16.0 * 1.6, places=6)

    def test_ein_betonsturz_braucht_keines(self):
        s = liste(oeffnung("O2", 2.8, 0.9, 4.0, 2.1))
        self.assertEqual(zeilen(s, "Stahlton"), [])
        self.assertFalse(any("Sturzbrett" in text for text, _ in meldungen(s)))

    def test_ein_zu_kurzes_auflager_ist_rot(self):
        s = liste(oeffnung("O2", 2.8, 0.9, 4.0, 2.1, sturz=Sturzart.VORFABRIZIERT, a=0.1))
        self.assertIn(("O2: Das Sturzbrett liegt je Seite nur a = 100 mm auf; verlangt sind "
                       "150 mm (Handbuch, S. 21).", True), meldungen(s))

    def test_auf_bestellung_grau(self):
        s = liste(oeffnung("O2", 0.5, 0.9, 3.5, 2.1, sturz=Sturzart.VORFABRIZIERT))
        self.assertEqual(zeilen(s, "Stahlton"), [("O2", "L = 4.00 m", "1 Stück")])
        self.assertIn(("O2: 4.00 m lang gibt es das Sturzbrett nur auf schriftliche Bestellung "
                       "(AGZ).", False), meldungen(s))

    def test_eine_dicke_wand_deckt_es_nicht_ganz(self):
        s = liste(FENSTER, t=500)
        self.assertIn(("Die Sturzbretter decken 350 der 500 mm der Wand.", False), meldungen(s))

    def test_eine_zu_duenne_wand_ohne_brett(self):
        s = liste(FENSTER, t=60)
        self.assertEqual(zeilen(s, "Stahlton"), [])
        self.assertIn(("Für t_w = 60 mm gibt es kein Sturzbrett: das schmalste ist 75 mm breit.",
                       False), meldungen(s))


class TestLagerfugenbewehrung(unittest.TestCase):
    """Murfor und Murinox nach dem Mauerwerkshandbuch, S. 33 bis 35."""

    def test_das_breiteste_murfor_mit_15_mm_moertel_daneben(self):
        typen = {t: zeile(liste(FENSTER, t=t), "Murfor").produkt for t in (125, 175, 300)}
        self.assertEqual(typen, {125: "Murfor 4/80, feuerverzinkt",
                                 175: "Murfor 5/100, feuerverzinkt",
                                 300: "Murfor 5/250, feuerverzinkt"})

    def test_bruestungen_gleicher_hoehe_in_einem_zug(self):
        """Je 0.5 m über die Fenster hinaus: 2.3 bis 4.5 und 4.4 bis 6.0 m -- ein Zug von 3.7 m."""
        s = liste(FENSTER, oeffnung("O3", 4.9, 0.9, 5.5, 2.1))
        self.assertEqual(zeilen(s, "Murfor"), [("unter O2, O3", "L = 3.70 m", "2 Stäbe à 3.05 m")])
        self.assertAlmostEqual(zeile(s, "Murfor").gewicht, 2 * 3.05 * 0.41, places=6)

    def test_ein_stab_reicht(self):
        s = liste(oeffnung("O3", 4.9, 0.9, 5.5, 2.1))
        self.assertEqual(zeilen(s, "Murfor"), [("unter O3", "L = 1.60 m", "1 Stab à 3.05 m")])

    def test_eine_tuere_hat_keine_bruestung(self):
        self.assertEqual(zeilen(liste(oeffnung("O1", 0.8, 0, 1.8, 2.1)), "Murfor"), [])

    def test_zu_duenn_fuer_murfor(self):
        s = liste(FENSTER, t=75)
        self.assertEqual(zeilen(s, "Murfor"), [])
        self.assertIn(("Für t_w = 75 mm ist Murfor zu breit: neben dem Stab braucht es je Seite "
                       "15 mm Mörtel (SIA 266:2015, 5.2.2.3).", False), meldungen(s))

    def test_im_regen_murinox_ohne_gewicht(self):
        s = liste(FENSTER, anforderung=Anforderung.HOCH)
        murinox = zeile(s, "MURINOX")
        self.assertEqual((murinox.produkt, murinox.gewicht, murinox.quelle),
                         ("MURINOX für 175 mm, Edelstahl", None, "Ancotech; Handbuch, S. 35"))
        self.assertEqual(zeilen(s, "Murfor"), [])
        self.assertTrue(any("5.2.2.2" in text for text, _ in meldungen(s)))

    def test_murinox_nur_von_70_bis_280_mm(self):
        s = liste(FENSTER, t=300, anforderung=Anforderung.HOCH)
        self.assertEqual(zeilen(s, "MURINOX"), [])
        self.assertIn(("Murinox gibt es für Wände von 70 bis 280 mm (Ancotech), nicht für "
                       "t_w = 300 mm.", False), meldungen(s))


class TestAnker(unittest.TestCase):
    """Anschlussanker nach dem Mauerwerkshandbuch, S. 30 und 67."""

    def test_je_gehaltenem_rand_drei(self):
        s = liste(links=Seitenrand.GEHALTEN, rechts=Seitenrand.GEHALTEN)
        self.assertEqual(zeilen(s, "Anschlussanker"), [("Rand links", "L = 180 mm", "3 Stück"),
                                                       ("Rand rechts", "L = 180 mm", "3 Stück")])
        self.assertTrue(all(not fehler for _, fehler in meldungen(s)))

    def test_freie_raender_ohne(self):
        s = liste()
        self.assertEqual((s.zeilen, s.meldungen), ([], []))

    def test_ihre_lasten_sind_kein_widerstand(self):
        text = " ".join(t for t, _ in meldungen(liste(links=Seitenrand.GEHALTEN)))
        self.assertIn("AM an Mauerwerk, V = 1.0 kN, Z = 0.5 kN", text)
        self.assertIn("die Anker sind nicht nachgewiesen", text)


class TestDieListe(unittest.TestCase):
    """Wo die Stückliste steht -- für die Oberfläche und im Bericht."""

    @staticmethod
    def projekt():
        p = Projekt(name="Probe")
        p.mauerwerk("MK")
        w = p.wand("Wand", t=175, rechts="gehalten")
        w.wand(rechteck(0, 0, 6, 2.7))
        w.oeffnung(rechteck(2.8, 0.9, 4.0, 2.1), sturz="vorfabriziert")
        w.frische_faelle()
        return p, w

    def test_die_antwort_an_die_oberflaeche(self):
        p, w = self.projekt()
        karten = dienst.rechnen({"projekt": p.als_dict()})["zusammenfassungen"][w.kennung]
        tabelle = block(karten, "produkte")
        self.assertEqual([z["text"] for z in tabelle["kopf"]],
                         ["Produkt", "Wo", "Masse", "Menge", "Gewicht", "Quelle"])
        self.assertEqual([z[0]["text"] for z in tabelle["zeilen"]],
                         ["Stahlton-Sturzbrett 175/65", "Murfor 5/100, feuerverzinkt",
                          "Anschlussanker AM, AB oder AS"])
        self.assertEqual(tabelle["zeilen"][0][4]["text"], "37 kg")
        self.assertTrue(saetze(karten, "produkte")[-1].startswith("Quellen: AGZ, "))
        self.assertEqual(saetze(karten, "produkte", "warnung"), [])

    def test_ohne_zeichnung_keine_liste(self):
        p = Projekt(name="Probe")
        p.mauerwerk("MK")
        w = p.wand("Wand")
        karten = dienst.rechnen({"projekt": p.als_dict()})["zusammenfassungen"].get(w.kennung, [])
        self.assertNotIn("produkte", arten(karten))

    def test_im_bericht(self):
        p, w = self.projekt()
        aufbau = p.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.materialziele(), *aufbau.ziele_von(w.kennung))
        text = als_markdown(loesung, aufbau=aufbau)
        self.assertIn("**Produkte**", text)
        self.assertIn("| Stahlton-Sturzbrett 175/65 | O1 | L = 1.60 m | 1 Stück | 37 kg |", text)
        self.assertIn("> **Hinweis:** Quellen: AGZ,", text)


if __name__ == "__main__":
    unittest.main()
