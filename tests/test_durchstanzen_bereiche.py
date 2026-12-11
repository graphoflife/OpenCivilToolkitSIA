"""
Plattenbereiche mit eigener Dicke beim Durchstanzen (opencivil.durchstanzen.bereiche
und .stufen): d an der Stütze, ψ aus der dünnsten Stelle, der Schnitt an jeder
Stufe nach SIA 262:2025, 4.3.6.2.7, Figur 24a und 24c, je mit eigenem Urteil,
die Kennzahl über alle Schnitte, die Prüfungen beim Einlesen und was die
Oberfläche davon zu sehen bekommt. Bereiche neben der Stütze prüft
tests.test_durchstanzen_weg, die Leisten mit Bereichen
tests.test_durchstanzen_leisten_bereiche.

Das Beispiel des Plans vom 2026-11-27: Innenstütze 400 × 400 mm, Platte
240 mm, Bereich 1200 × 1200 mm mit 320 mm, C30/37, B500B, Näherungsstufe 1,
c = 30 mm.
"""

import copy
import math
import unittest

from opencivil.durchstanzen.bereiche import Dicken, Plattenbereich, Seite
from opencivil.durchstanzen.schnitt import Stuetzenflaeche, kandidaten_stuetze, nachweisschnitt
from opencivil.projekt import Projekt
from opencivil.web import dienst
from opencivil.web.durchstanzdaten import situation
from tests.test_durchstanzen import F_YD, E_S, MIT, TAU_CD, projekt, rechnen, texte
from tests.test_durchstanzen_kennzahl import kennzahl
from tests.unfertig import meldung

#: k_g mit D_max = 32 mm und C30/37 -- die Untergrenze 1.2 (4.3.3.2.1).
K_G = 1.2

#: ψ in Näherungsstufe 1 mit d der Platte, 194 mm: r_s = 0.22 · 7 m.
PSI = 1.5 * 0.22 * 7.0 / 0.194 * F_YD / E_S


def quadrat(halb):
    """Ein Quadrat um die Stützenachse, in mm."""
    return [[-halb, -halb], [halb, -halb], [halb, halb], [-halb, halb]]


def mit_bereich(seite=Seite.STUETZE, halb=600.0, h_B=320.0, **felder):
    """Das Beispiel des Plans, mit einem Bereich um die Stütze."""
    p = projekt(**{"b_x": 400, "b_y": 400, "stufe": "1", "V_d": 300.0, "h": 240.0, **felder})
    p.durchstanzstellen[0].plattenbereich(quadrat(halb), h_B, seite)
    return p


def k_r(d):
    """k_r (59) mit ψ der Platte und d in m."""
    return min(2.0, 1.0 / (0.45 + 0.18 * PSI * d * 1e3 * K_G))


class TestStuetzenkopf(unittest.TestCase):
    """Zur Stütze hin dicker (Figur 24a): an der Stütze d des Bereichs, an der Kante der Platte."""

    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.loesung, cls.befund, cls.urteil = rechnen(mit_bereich())

    def test_an_der_stuetze_335_4_kn(self):
        """d = 194 + 80 = 274 mm; der Schnitt d_v/2 um die Stütze zählt ganz."""
        self.assertAlmostEqual(self.befund.d, 0.274)
        u = 0.9 * (4 * 0.400 + 2 * math.pi * 0.137)
        self.assertAlmostEqual(self.befund.V_Rd_c, k_r(0.274) * TAU_CD * 1e6 * 0.274 * u, delta=5.0)
        self.assertAlmostEqual(self.befund.V_Rd_c / 1e3, 335.4, delta=0.05)

    def test_an_der_kante_366_1_kn(self):
        """
        0.5 · 194 mm ausserhalb des Bereichs, mit d der Platte; von jeder
        Seite zählen 1.5 · d_v an den Ecken (nach Vorgabe), dazu die Bögen.
        """
        stufe, = self.befund.stufen
        self.assertEqual(stufe.stufe.bereich.name, "B1")
        self.assertAlmostEqual(stufe.stufe.d, 0.194)
        u = 0.9 * (4 * 2 * 1.5 * 0.194 + 2 * math.pi * 0.097)
        self.assertAlmostEqual(stufe.V_Rd_c, k_r(0.194) * TAU_CD * 1e6 * 0.194 * u, delta=5.0)
        self.assertAlmostEqual(stufe.V_Rd_c / 1e3, 366.1, delta=0.05)

    def test_ohne_bereich_275_4_kn(self):
        befund = rechnen(projekt(b_x=400, b_y=400, stufe="1", V_d=300.0, h=240.0))[2]
        self.assertEqual(befund.stufen, ())
        self.assertAlmostEqual(befund.V_Rd_c / 1e3, 275.4, delta=0.05)

    def test_psi_aus_der_platte(self):
        """ψ rechnet mit d der Platte, auf der sicheren Seite -- die Herleitung sagt es."""
        self.assertAlmostEqual(self.befund.psi, PSI, places=4)
        self.assertIn("ψ rechnet mit d der Platte ausserhalb der Bereiche", texte(self.loesung))

    def test_je_schnitt_ein_urteil(self):
        urteile = [u for u in self.loesung.urteile if u.raum == self.urteil.raum]
        self.assertEqual([u.fall for u in urteile],
                         ["ohne Durchstanzbewehrung", "an der Stufe von Bereich B1"])
        self.assertTrue(all(u.erfuellt for u in urteile))

    def test_kennzahl_um_die_stuetze(self):
        self.assertAlmostEqual(kennzahl(mit_bereich())[2], 335.4, delta=0.05)


class TestGegenseite(unittest.TestCase):
    """Auf der Gegenseite dicker (Figur 24c): der Schnitt liegt 0.5 · d_v innerhalb der Stufe."""

    def test_weit_genug_d_des_bereichs_und_ein_schnitt_innen(self):
        """Der Bereich reicht 400 mm über die Stütze hinaus, mehr als d_v = 274 mm."""
        befund = rechnen(mit_bereich(Seite.GEGENSEITE))[2]
        self.assertAlmostEqual(befund.d, 0.274)
        self.assertAlmostEqual(befund.V_Rd_c / 1e3, 335.4, delta=0.05)
        stufe, = befund.stufen
        u = 0.9 * 4 * 2 * 1.5 * 0.194
        self.assertAlmostEqual(stufe.V_Rd_c, k_r(0.194) * TAU_CD * 1e6 * 0.194 * u, delta=5.0)

    def test_zu_knapp_gilt_d_der_platte(self):
        """
        Nur 200 mm über die Stütze hinaus: der Riss endete jenseits der Stufe
        -- an der Stütze gilt d der Platte (nach Vorgabe), wie ohne Bereich.
        """
        _, loesung, befund, _ = rechnen(mit_bereich(Seite.GEGENSEITE, halb=400.0))
        self.assertAlmostEqual(befund.d, 0.194)
        self.assertAlmostEqual(befund.V_Rd_c / 1e3, 275.4, delta=0.05)
        self.assertIn("reicht aber nicht d_v über die Stütze hinaus", texte(loesung))

    def test_ohne_platz_kein_eigener_schnitt(self):
        """50 mm über die Stütze hinaus: innerhalb der Stufe kein Schnitt 0.5 · d_v neben ihr."""
        _, loesung, befund, urteil = rechnen(mit_bereich(Seite.GEGENSEITE, halb=250.0))
        stufe, = befund.stufen
        self.assertIsNone(stufe.stufe.pruefung)
        self.assertIsNone(stufe.V_Rd_c)
        self.assertIn("kein Platz für einen eigenen Schnitt", texte(loesung))
        self.assertEqual([u.fall for u in loesung.urteile if u.raum == urteil.raum], list(MIT))

    def test_kennzahl_an_der_stufe(self):
        """Die Stufe hält weniger als die Stütze: dort liegt der Schnittpunkt, 290.1 kN."""
        V = kennzahl(mit_bereich(Seite.GEGENSEITE))[2]
        self.assertAlmostEqual(V, 290.1, delta=0.05)
        for V_d, erfuellt in ((V - 0.1, True), (V + 1.0, False)):
            with self.subTest(V_d=V_d):
                _, loesung, befund, urteil = rechnen(mit_bereich(Seite.GEGENSEITE, V_d=V_d))
                an_stufe = next(u for u in loesung.urteile if u.raum == urteil.raum
                                and u.fall == "an der Stufe von Bereich B1")
                self.assertEqual(an_stufe.erfuellt, erfuellt)


class TestVerschachtelt(unittest.TestCase):
    """B1 mit 320 mm zur Stütze hin in B2 mit 280 mm auf der Gegenseite, Platte 240 mm."""

    def test_jede_stufe_mit_dem_d_jenseits(self):
        p = mit_bereich()
        p.durchstanzstellen[0].plattenbereich(quadrat(1000.0), 280.0, Seite.GEGENSEITE)
        befund = rechnen(p)[2]
        self.assertAlmostEqual(befund.d, 0.274)
        self.assertEqual([(x.stufe.bereich.name, round(x.stufe.d, 3)) for x in befund.stufen],
                         [("B1", 0.234), ("B2", 0.194)])

    def test_dicken(self):
        """Wie weit Druck- und Zugseite je Bereich versetzt sind, gegen den äusseren."""
        b2 = Plattenbereich("B2", tuple(map(tuple, quadrat(1.0))), 0.28, Seite.GEGENSEITE)
        b1 = Plattenbereich("B1", tuple(map(tuple, quadrat(0.6))), 0.32, Seite.STUETZE)
        dicken = Dicken(0.24, 0.194, (b1, b2))
        self.assertIs(dicken.aussen(b1), b2)
        self.assertIsNone(dicken.aussen(b2))
        self.assertAlmostEqual(dicken.versatz(b1).druck, 0.04)
        self.assertAlmostEqual(dicken.versatz(b1).zug, 0.04)
        self.assertAlmostEqual(dicken.d_von(b1), 0.274)

    def test_wessen_d_an_einem_punkt(self):
        """
        B1 zur Stütze hin gilt überall in ihm; B2 auf der Gegenseite, d = 234 mm,
        nur wo er noch d/2 = 117 mm weiter reicht -- sonst das d der Platte.
        """
        b2 = Plattenbereich("B2", tuple(map(tuple, quadrat(1.0))), 0.28, Seite.GEGENSEITE)
        b1 = Plattenbereich("B1", tuple(map(tuple, quadrat(0.6))), 0.32, Seite.STUETZE)
        dicken = Dicken(0.24, 0.194, (b1, b2))
        self.assertIs(dicken.an((0.0, 0.0)), b1)
        self.assertIs(dicken.an((0.59, 0.0)), b1)
        self.assertIs(dicken.an((0.8, 0.0)), b2)
        self.assertIsNone(dicken.an((0.95, 0.0)))
        self.assertIsNone(dicken.an((1.5, 0.0)))

    def test_anteile_je_stelle(self):
        """Was je Stelle zählt, mit ihrem d: die Platte zuerst, fast nichts fällt weg."""
        b2 = Plattenbereich("B2", tuple(map(tuple, quadrat(1.0))), 0.28, Seite.GEGENSEITE)
        b1 = Plattenbereich("B1", tuple(map(tuple, quadrat(0.6))), 0.32, Seite.STUETZE)
        dicken = Dicken(0.24, 0.194, (b1, b2))
        anteile = dicken.anteile([(b2, 0.3), (None, 0.5), (b2, 0.1), (b1, 1e-9)])
        self.assertEqual([(a.wo and a.wo.name, round(a.d, 3), round(a.u_red, 3))
                          for a in anteile], [(None, 0.194, 0.5), ("B2", 0.234, 0.4)])

    def test_der_schnitt_teilt_an_der_grenze(self):
        """
        Der Schnitt d_v/2 = 125 mm um die Stütze 400 × 400 mm, ein Bereich mit
        320 mm reicht rechts bis x: zur Stütze hin gilt er bis zu seinem Rand,
        auf der Gegenseite bis d_B/2 = 137 mm davor. Rechts davon gilt das d
        der Platte: die Seite und zwei Bogenstücke -- auf 1 µm genau, so weit
        zählt ein Punkt auf dem Rand als darin. Bis 2026-12-11 auf 0.5 mm.
        """
        stuetze = Stuetzenflaeche(((-0.2, -0.2), (0.2, -0.2), (0.2, 0.2), (-0.2, 0.2)))
        d_v = 0.25
        for x, seite, grenze in ((0.2734, Seite.STUETZE, 0.2734),
                                 (0.4, Seite.GEGENSEITE, 0.4 - 0.137)):
            with self.subTest(seite=seite):
                bereich = Plattenbereich("B1", ((-0.8, -0.8), (x, -0.8), (x, 0.8), (-0.8, 0.8)),
                                         0.32, seite)
                n = nachweisschnitt(kandidaten_stuetze(stuetze, d_v / 2, 1.5 * d_v, ()),
                                    d_v=d_v, achse=stuetze.achse,
                                    stelle=Dicken(0.24, 0.194, (bereich,)).an)
                platte = sum(l for wo, l in n.massgebend.je_stelle if wo is None)
                self.assertAlmostEqual(
                    platte, 0.4 + d_v * math.acos((grenze - 0.2) / (d_v / 2)), places=5)


class TestWasNichtGeht(unittest.TestCase):

    def test_duenner_keine_stufe(self):
        """Ein dünnerer Bereich gibt an seiner Stufe keinen Schnitt: jenseits trägt es mehr."""
        befund = rechnen(mit_bereich(h_B=200.0))[2]
        self.assertAlmostEqual(befund.d, 0.154)
        self.assertEqual(befund.stufen, ())

    def test_an_der_wand_noch_nicht(self):
        p = projekt(lage="wandende", V_d=300.0)
        p.durchstanzstellen[0].plattenbereich(quadrat(800.0), 360.0)
        _, loesung, befund, _ = rechnen(p)
        self.assertEqual(befund.stufen, ())
        self.assertIn("rechnet das Werkzeug Plattenbereiche noch nicht", texte(loesung))

    def test_teilweise_ueberdeckt(self):
        p = mit_bereich()
        p.durchstanzstellen[0].plattenbereich([[0, 0], [900, 0], [900, 900], [0, 900]], 300.0)
        self.assertIn("Bereich B1 und Bereich B2 überlappen sich teilweise", meldung(p))

    def test_durch_die_stuetze(self):
        p = projekt(b_x=400, b_y=400, V_d=300.0)
        p.durchstanzstellen[0].plattenbereich([[0, -500], [800, -500], [800, 500], [0, 500]], 360.0)
        self.assertIn("Bereich B1 schneidet die Stütze", meldung(p))
        self.assertTrue(p.aufbauen().unfertige[p.durchstanzstellen[0].kennung].falsch)

    def test_zu_duenne_platte(self):
        """
        Überdeckung und Stäbe brauchen im Mittel 30 + ¾ · 16 + ¼ · 16 = 46 mm:
        bei 46 mm läge d auf null. Das ist falsch, nicht unfertig, und steht
        rot (Benutzer, 2026-12-03). Bis dahin kam ein negatives V_Rd,c heraus.
        """
        p = projekt(h=46.0, V_d=300.0)
        self.assertEqual(meldung(p), "Durchstanzen 'S': die Platte ist mit h = 46 mm zu dünn – "
                                     "Überdeckung und Stäbe brauchen im Mittel 46 mm, d wäre 0 mm. "
                                     "Sie muss dicker sein als 46 mm.")
        self.assertTrue(p.aufbauen().unfertige[p.durchstanzstellen[0].kennung].falsch)
        p.durchstanzstellen[0].h = 47.0
        p.durchstanzstellen[0].regeln("hier")       # d = 1 mm hält die Regel nicht auf

    def test_zu_duenner_bereich(self):
        """
        Ein Bereich hat das d der Platte, um den Unterschied der Dicke
        verschoben: er braucht dieselben 46 mm. Bis 2026-12-03 stand um die
        Stütze «erfüllt, ∞».
        """
        self.assertIn("Bereich B1 ist mit h = 40 mm zu dünn – Überdeckung und Stäbe brauchen im "
                      "Mittel 46 mm, d wäre −6 mm. Er muss dicker sein als 46 mm.",
                      meldung(mit_bereich(h_B=40.0)))


class TestDasFeldFragt(unittest.TestCase):
    """
    Die Felder fragen den Kern, bevor sie eine Zahl nehmen (Benutzer,
    2026-12-03; seit 2026-12-11 jedes): ``eintrag_pruefen`` im Dienst sagt,
    was sich dann widerspräche -- dieselbe Regel wie vor dem Rechnen. Ändert
    man danach c oder einen Durchmesser, sagt es die Meldung am Ort.
    """

    def frage(self, p, aendern):
        """Was der Kern sagt, wenn ``aendern`` die Stelle von ``p`` so änderte."""
        alt = p.durchstanzstellen[0].als_dict()
        neu = copy.deepcopy(alt)
        aendern(neu)
        antwort = dienst.bearbeite("eintrag_pruefen", {"liste": "durchstanzstellen", "alt": alt,
                                                       "neu": neu})
        self.assertEqual(antwort.status, 200, antwort.daten)
        return antwort.daten["grund"]

    def test_eine_zu_duenne_platte(self):
        self.assertEqual(self.frage(mit_bereich(), lambda d: d.update(h=40.0)),
                         "Die Platte ist mit h = 40 mm zu dünn – Überdeckung und Stäbe brauchen "
                         "im Mittel 46 mm, d wäre −6 mm. Sie muss dicker sein als 46 mm")
        self.assertEqual(self.frage(mit_bereich(), lambda d: d.update(h=47.0)), "")

    def test_ein_zu_duenner_bereich(self):
        def duenner(d):
            d["plattenbereiche"][0]["h"] = 40.0
        self.assertTrue(self.frage(mit_bereich(), duenner).startswith(
            "Bereich B1 ist mit h = 40 mm zu dünn"))

    def test_nur_was_die_aenderung_bringt(self):
        """
        Ist der Bereich schon zu dünn, nimmt die Platte eine Dicke, die passt
        -- den Bereich sagt die Meldung am Ort --, aber keine zu dünne: die
        sagt das Feld, nicht den Bereich, der schon dastand (2026-12-11; bis
        dahin sah die Anfrage hinter ihm nichts mehr).
        """
        p = mit_bereich(h_B=40.0)
        self.assertEqual(self.frage(p, lambda d: d.update(h=250.0)), "")
        self.assertTrue(self.frage(p, lambda d: d.update(h=30.0)).startswith(
            "Die Platte ist mit h = 30 mm zu dünn"))

    def test_was_nur_fehlt_zaehlt_nicht(self):
        """Ohne Namen rechnet die Stelle nicht, aber das ist grau, kein Widerspruch."""
        self.assertEqual(self.frage(mit_bereich(), lambda d: d.update(name="")), "")


class TestWasDieOberflaecheSieht(unittest.TestCase):

    def test_bereiche_und_stufen_im_grundriss(self):
        p = mit_bereich()
        aufbau, loesung, _, _ = rechnen(p)
        s = situation(aufbau, p.durchstanzstellen[0].kennung, loesung)
        self.assertEqual(s["bereiche"], [{"name": "B1", "punkte": quadrat(600.0), "h": 320.0,
                                          "seite": "stuetze"}])
        stufe, = s["stufen"]
        self.assertEqual((stufe["name"], stufe["farbe"]), ("B1", 0))
        legende = " ".join(t.get("text", "") for zeile in s["legende"] for t in zeile)
        self.assertIn("Schnitt an der Stufe von Bereich B1 (grün)", legende)
        self.assertIn("Alle Nachweise erfüllt", legende)

    def test_datei_hin_und_zurueck(self):
        p = mit_bereich(Seite.GEGENSEITE)
        wieder = Projekt.aus_dict(p.als_dict())
        self.assertEqual(wieder.als_dict(), p.als_dict())
        b, = wieder.durchstanzstellen[0].plattenbereiche
        self.assertEqual((b.kennung, b.knoten, b.h, b.seite),
                         ("B1", ["K1", "K2", "K3", "K4"], 320.0, Seite.GEGENSEITE))


if __name__ == "__main__":
    unittest.main()
