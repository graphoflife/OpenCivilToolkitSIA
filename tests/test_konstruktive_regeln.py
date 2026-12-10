"""
Die konstruktiven Regeln der Platte (Benutzer, 2026-12-03: «drei fest, zwei
als Hinweis»): Teilung (SIA 262:2025, 5.5.3.1), lichter Abstand (5.2.3.2) und
Bügelgehalt (5.5.3.4 mit Gl. (116)) sind Nachweise, rot, wo sie fallen; dicke
Stäbe (5.2.1) und eine schwache Querbewehrung (5.5.3.2) nur graue Hinweise.
Die Suche hält die drei Regeln ein, statt gegen sie zu suchen.
"""

import math
import unittest

from opencivil import bewehrungssuche as suche
from opencivil.bewehrungssuche.bewertung import Regeln
from opencivil.bewehrungssuche.buegel import buegel_suchen
from opencivil.nachweis.konstruktive_regeln import (
    Stabreihe, buegelgehalt, groesste_teilung, kleinster_buegelgehalt,
    kleinster_lichter_abstand, lagenabstaende,
)
from opencivil.projekt import PostenEintrag, Projekt
from opencivil.projekt.eintraege import KombinationEintrag
from opencivil.querschnitt.geometrie import Linienart
from opencivil.web.zeichendaten import zeichendaten

THEMA = "Konstruktive Regeln – "


def platte(M: float = 0.0, V: float = 0.0, **felder) -> Projekt:
    """
    Eine Platte aus C30/37 und B500B, h = 300 mm, ⌀12@150 in jeder Lage,
    b = 1 m, D_max = 32 mm -- die x-Lagen innen, also die 2. und 3.
    """
    p = Projekt(name="Regeln")
    p.beton("C30/37")
    p.stahl("B500B")
    angaben = dict(h=300, x=(12, 12), y=(12, 12), teilung=150)
    angaben.update(felder)
    q = p.platte("Platte", **angaben)
    if M or V:
        q.kombinationen = [KombinationEintrag(name="LF", M_Ed=M, V_Ed=V)]
    return p


def rechnen(p: Projekt):
    aufbau = p.aufbauen()
    return aufbau, aufbau.werk.loese(*aufbau.alle_nachweisziele())


def befund(p: Projekt):
    aufbau, loesung = rechnen(p)
    return loesung.befund(aufbau.feld("konstruktion")["q1"])


def grade(p: Projekt):
    """Je Regel und Lage ihr Grad, ohne das Thema davor."""
    _, loesung = rechnen(p)
    return {u.name.removeprefix(THEMA): u.erfuellungsgrad.si
            for u in loesung.urteile if u.name.startswith(THEMA)}


def buegel(p: Projekt, durchmesser: float, s_x: float, *, s_y: float = 0.0,
           n_y: float = 0.0) -> Projekt:
    b = p.querschnitt("q1").querkraftbewehrung
    b.durchmesser, b.abstand_x = durchmesser, s_x
    if n_y:
        b.art_y, b.anzahl_y = Linienart.ANZAHL, n_y
    else:
        b.abstand_y = s_y or s_x
    return p


class TestRegeln(unittest.TestCase):
    """Die Regeln selbst -- dieselben Funktionen für Nachweis und Suche."""

    def test_groesste_teilung(self):
        """min(1.2 h; 300 mm): h = 200 mm gibt 240 mm, ab h = 250 mm gelten 300 mm."""
        self.assertAlmostEqual(groesste_teilung(0.200), 0.240)
        self.assertAlmostEqual(groesste_teilung(0.250), 0.300)
        self.assertAlmostEqual(groesste_teilung(0.400), 0.300)

    def test_kleinster_lichter_abstand(self):
        """max(D_max; ⌀; 20 mm)."""
        self.assertAlmostEqual(kleinster_lichter_abstand(0.032, [0.020, 0.018]), 0.032)
        self.assertAlmostEqual(kleinster_lichter_abstand(0.016, [0.012]), 0.020)
        self.assertAlmostEqual(kleinster_lichter_abstand(0.016, [0.026, 0.012]), 0.026)

    def test_kleinster_buegelgehalt(self):
        """Gl. (116): 0.1 % bei C30 und B500, mit √f_ck und 1/f_yk."""
        self.assertAlmostEqual(kleinster_buegelgehalt(30e6, 500e6), 0.001)
        self.assertAlmostEqual(kleinster_buegelgehalt(40e6, 500e6), 0.001 * math.sqrt(4 / 3))
        self.assertAlmostEqual(kleinster_buegelgehalt(30e6, 700e6), 0.001 * 5 / 7)
        a_8 = math.pi / 4 * 0.008 ** 2
        self.assertAlmostEqual(buegelgehalt(a_8, 0.3, 0.3), 0.000559, places=6)

    def test_eine_reihe(self):
        """⌀16@150: Achsabstand 150 mm, licht 134 mm."""
        weit, licht = lagenabstaende([Stabreihe(0.016, 0.150)])
        self.assertAlmostEqual(weit, 0.150)
        self.assertAlmostEqual(licht, 0.134)

    def test_grund_und_zulage_gleich_geteilt(self):
        """⌀20@100 + ⌀18@100 abwechselnd: 50 mm Achsabstand, licht 50 − 19 = 31 mm."""
        weit, licht = lagenabstaende([Stabreihe(0.020, 0.100), Stabreihe(0.018, 0.100)])
        self.assertAlmostEqual(weit, 0.050)
        self.assertAlmostEqual(licht, 0.031)

    def test_grund_und_zulage_verschieden_geteilt(self):
        """
        ⌀16@150 + ⌀16@300: jeder zweite Zwischenraum bekommt einen Stab, die
        Teilung bleibt 150 mm, licht 75 − 16 = 59 mm.
        """
        weit, licht = lagenabstaende([Stabreihe(0.016, 0.150), Stabreihe(0.016, 0.300)])
        self.assertAlmostEqual(weit, 0.150)
        self.assertAlmostEqual(licht, 0.059)


class TestNachweis(unittest.TestCase):
    def test_teilung_ueber_s_max(self):
        """Das Beispiel der Frage: h = 200 mm, s = 250 mm > 240 mm, Grad 0.96."""
        g = grade(platte(h=200, teilung=250, y=(10, 10)))
        self.assertAlmostEqual(g["Teilung 2. Lage"], 0.96)
        self.assertAlmostEqual(g["Teilung 3. Lage"], 0.96)
        # Die Teilung gilt der Hauptbewehrung, nicht den y-Lagen.
        self.assertNotIn("Teilung 1. Lage", g)
        self.assertNotIn("Teilung 4. Lage", g)
        fall = befund(platte(h=200, teilung=250, y=(10, 10))).ergebnisse[0]
        self.assertFalse(fall.erfuellt)
        self.assertEqual(fall.begruendung, "2. Lage: Stäbe 250 mm auseinander > s_max = "
                                           "240 mm (SIA 262:2025, 5.5.3.1).")

    def test_teilung_genau_s_max(self):
        """s = 240 mm bei h = 200 mm: Grad 1, erfüllt."""
        g = grade(platte(h=200, teilung=240, y=(10, 10)))
        self.assertAlmostEqual(g["Teilung 2. Lage"], 1.0)
        _, loesung = rechnen(platte(h=200, teilung=240, y=(10, 10)))
        self.assertTrue(loesung.alle_nachweise_erfuellt)

    def test_teilung_aus_der_stabzahl(self):
        """5 Stäbe auf b = 1000 mm: s = 200 mm > 1.2 · 150 mm = 180 mm."""
        p = platte(h=150)
        p.querschnitt("q1").lagen[1].grund = PostenEintrag(
            durchmesser=12, anzahl=5, art=Linienart.ANZAHL)
        g = grade(p)
        self.assertAlmostEqual(g["Teilung 2. Lage"], 0.9)
        self.assertAlmostEqual(g["Lichter Abstand 2. Lage"], (200 - 12) / 32)

    def test_lichter_abstand_mit_zulage(self):
        """
        ⌀20 + ⌀18 @100: licht 31 mm < D_max = 32 mm, Grad 31/32. Mit
        D_max = 16 mm gelten 20 mm, und es geht auf.
        """
        g = grade(platte(x=(20, 12), x_zulage=(18, 0), teilung=100))
        self.assertAlmostEqual(g["Lichter Abstand 2. Lage"], 31 / 32)
        self.assertAlmostEqual(g["Lichter Abstand 3. Lage"], 88 / 32)
        g = grade(platte(x=(20, 12), x_zulage=(18, 0), teilung=100, d_max=16))
        self.assertAlmostEqual(g["Lichter Abstand 2. Lage"], 31 / 20)

    def test_kein_platz_zwischen_den_staeben(self):
        """
        ⌀26 + ⌀26 @40: licht 20 − 26 = −6 mm. Ein Vergleich hiesse hier
        «unendlich erfüllt»; die Regel fällt mit Grad 0, und offen ist sie nicht.
        """
        p = platte(x=(26, 12), x_zulage=(26, 0), teilung=40)
        _, loesung = rechnen(p)
        urteil = next(u for u in loesung.urteile if u.name == THEMA + "Lichter Abstand 2. Lage")
        self.assertFalse(urteil.erfuellt)
        self.assertNotEqual(urteil.stand, "offen")
        self.assertEqual(urteil.erfuellungsgrad.si, 0.0)
        fall = next(f for f in befund(p).ergebnisse
                    if f.regel == "Lichter Abstand" and f.lage == 2)
        self.assertIn("kein Platz", fall.begruendung)
        self.assertIn("−6 mm", fall.begruendung)

    def test_buegelgehalt(self):
        """⌀8@300 in beiden Richtungen: 0.056 % < 0.100 %; ⌀12@300 gibt 0.126 %."""
        g = grade(buegel(platte(), 8, 300))
        self.assertAlmostEqual(g["Bügelgehalt"], 0.5585, places=4)
        g = grade(buegel(platte(), 12, 300))
        self.assertAlmostEqual(g["Bügelgehalt"], 1.2566, places=4)
        self.assertNotIn("Bügelgehalt", grade(platte()))

    def test_buegelzahl_in_y_gilt_ueber_b(self):
        """4 Bügel in y auf b = 1000 mm: wie s_y = 250 mm."""
        g = grade(buegel(platte(), 8, 300, n_y=4))
        a_8 = math.pi / 4 * 8 ** 2
        self.assertAlmostEqual(g["Bügelgehalt"], a_8 / (300 * 250) / 0.001, places=4)

    def test_dicke_staebe_und_schwache_querbewehrung_grau(self):
        """
        ⌀34 unten: nur ausnahmsweise. Quer ⌀10@150 = 524 mm²/m gegen
        ⌀34@150 = 6053 mm²/m: 8.6 % < 20 %. Beides ein Hinweis, kein Urteil.
        """
        b = befund(platte(x=(34, 12), y=(10, 10)))
        self.assertTrue(all(f.erfuellt for f in b.ergebnisse))
        self.assertEqual(b.hinweise, [
            "2. Lage Grundbewehrung ⌀34: dicker als 30 mm – die Norm sieht das nur "
            "ausnahmsweise vor (SIA 262:2025, 5.2.1).",
            "Unten: Querbewehrung y 8.6 % der Hauptbewehrung x – die Norm sieht "
            "mindestens 20 % vor (SIA 262:2025, 5.5.3.2).",
        ])

    def test_knapp_unter_20_prozent_heisst_nicht_20(self):
        """⌀20 + ⌀18 @100 gegen ⌀12@100: 19.89 %, abgerundet 19.8 % -- nicht «20 %»."""
        hinweise = befund(platte(x=(20, 12), x_zulage=(18, 0), teilung=100)).hinweise
        self.assertEqual(len(hinweise), 1)
        self.assertIn("19.8 %", hinweise[0])

    def test_ohne_querbewehrung_und_ueber_40_mm(self):
        b = befund(platte(x=(42, 12), y=(0, 0)))
        self.assertIn("so dicke Stäbe sieht die Norm nicht vor", b.hinweise[0])
        self.assertTrue(b.hinweise[1].startswith("Unten: keine Querbewehrung y"))
        self.assertTrue(b.hinweise[2].startswith("Oben: keine Querbewehrung y"))

    def test_ausgeschaltet_still(self):
        """Aus: gerechnet wird weiter, gemeldet nur unter den stillen Mängeln."""
        _, loesung = rechnen(platte(h=200, teilung=250, y=(10, 10), konstruktion=False))
        self.assertFalse(any(u.name.startswith(THEMA) for u in loesung.gefuehrte_urteile))
        self.assertIn(THEMA + "Teilung 2. Lage", [u.name for u in loesung.stille_maengel])

    def test_herleitung(self):
        _, loesung = rechnen(platte(h=200, teilung=250, y=(10, 10)))
        titel = {getattr(b, "titel", "") for b in loesung.protokoll.alle_bloecke()}
        for t in ("Grösste Teilung der Hauptbewehrung", "Lichter Abstand – 2. Lage",
                  "Kleinster lichter Abstand – 2. Lage"):
            self.assertIn(t, titel)

    def test_das_beispiel_haelt_die_regeln_ein(self):
        b = befund(Projekt.beispiel())
        self.assertTrue(all(f.erfuellt for f in b.ergebnisse))
        self.assertEqual(b.hinweise, [])


class TestZeichendaten(unittest.TestCase):
    """Was die Platte bei ihrer Bewehrung sagt: rot, was fällt, grau, was ein Hinweis ist."""

    def meldungen(self, p: Projekt):
        aufbau, loesung = rechnen(p)
        return zeichendaten(aufbau, loesung)["q1"]["meldungen"]

    def test_rot_und_grau(self):
        m = self.meldungen(platte(h=200, x=(34, 12), y=(10, 10), teilung=250))
        self.assertEqual([x["fehler"] for x in m], [True, True, False, False])
        self.assertTrue(m[0]["text"].startswith("2. Lage: Stäbe 250 mm auseinander"))

    def test_ohne_mangel_nichts(self):
        self.assertEqual(self.meldungen(platte()), [])

    def test_ausgeschaltet_nichts(self):
        self.assertEqual(self.meldungen(platte(h=200, teilung=250, konstruktion=False)), [])


class TestSuche(unittest.TestCase):
    def test_keine_teilung_ueber_s_max(self):
        """h = 200 mm: 250 mm versucht sie nicht und sagt warum; 150 mm geht."""
        e = suche.suche(platte(M=20.0, h=200), "q1", teilungen=[150, 250])
        self.assertTrue(e.gefunden)
        self.assertEqual(e.beste.teilung, 150)
        zu_weit = next(l for l in e.loesungen if l.teilung == 250)
        self.assertFalse(zu_weit.gefunden)
        self.assertEqual(zu_weit.begruendung, "über s_max = 240 mm (SIA 262:2025, 5.5.3.1).")

    def test_nur_zu_weite_teilungen(self):
        e = suche.suche(platte(M=20.0, h=200), "q1", teilungen=[250])
        self.assertFalse(e.gefunden)
        self.assertEqual(e.begruendung, "Mit keiner Teilung gehen alle eingeschalteten "
                                        "Nachweise auf – s = 250 mm: über s_max = 240 mm "
                                        "(SIA 262:2025, 5.5.3.1).")
        # Ausgeschaltet gilt die Regel auch für die Suche nicht.
        e = suche.suche(platte(M=20.0, h=200, konstruktion=False), "q1", teilungen=[250])
        self.assertTrue(e.gefunden)

    def test_lichter_abstand_haelt_die_suche_auf(self):
        """
        s = 45 mm, D_max = 32 mm: ⌀12 lässt 33 mm frei, ⌀14 nur 31 mm. Für
        M = 300 kNm reicht ⌀12 nicht -- die Suche sagt, dass der lichte
        Abstand sie aufhält, nicht dass mehr Stahl nicht hilft.
        """
        e = suche.suche(platte(M=300.0), "q1", teilungen=[45],
                        modus=suche.Suchmodus.GRUND_MIT)
        self.assertFalse(e.gefunden)
        self.assertIn("Lichter Abstand bei dickeren Stäben zu klein (SIA 262:2025, 5.2.3.2)",
                      e.begruendung)
        self.assertNotIn("Mehr Stahl hilft nicht", e.begruendung)
        e = suche.suche(platte(M=300.0), "q1", teilungen=[40],
                        modus=suche.Suchmodus.GRUND_MIT)
        self.assertIn("Schon mit Mindestdurchmesser bleibt zwischen den Stäben zu wenig "
                      "lichter Abstand", e.begruendung)

    def test_zu_eng(self):
        """⌀18@50 lässt 32 mm frei, ⌀20@50 nur 30 mm; die y-Lagen zählen nicht."""
        p = platte(x=(18, 18), y=(26, 26), teilung=50)
        regeln = Regeln.der_platte(p.querschnitt("q1"))
        self.assertFalse(regeln.zu_eng(p.querschnitt("q1")))
        p = platte(x=(20, 18), teilung=50)
        self.assertTrue(regeln.zu_eng(p.querschnitt("q1")))
        self.assertIsNone(Regeln.der_platte(platte(konstruktion=False).querschnitt("q1")))

    def test_das_ergebnis_haelt_die_regeln_ein(self):
        p = platte(M=40.0, h=200)
        e = suche.suche(p, "q1", modus=suche.Suchmodus.GRUND_MIT)
        self.assertTrue(e.gefunden, e.begruendung)
        suche.uebernehmen(p, "q1", e.beste)
        self.assertTrue(all(f.erfuellt for f in befund(p).ergebnisse))

    def test_duktilitaet_bleibt_von_einer_y_lage_unberuehrt(self):
        """
        Eine y-Lage des Benutzers, die zu eng liegt, fällt die Regel -- die
        Suche sagt trotzdem nur, was die Duktilität sagt.
        """
        p = platte(M=40.0, duktilitaet=True, automatik_y_wie_x=False)
        for lage in p.querschnitt("q1").lagen[0], p.querschnitt("q1").lagen[3]:
            lage.grund.abstand = 40
        self.assertFalse(all(f.erfuellt for f in befund(p).ergebnisse))
        e = suche.suche(p, "q1", modus=suche.Suchmodus.GRUND_MIT)
        self.assertTrue(e.gefunden, e.begruendung)
        self.assertEqual(e.duktilitaet, "Duktilität erfüllt.")
        self.assertTrue(e.duktilitaet_erfuellt)


class TestBuegelsuche(unittest.TestCase):
    """
    h = 400 mm, ⌀16@150, D_max = 16 mm, M = 180 kNm, V = 195 kN: ohne Bügel
    184 kN, mit ⌀10@300 204 kN -- aber nur 0.087 % Bügel.
    """

    @staticmethod
    def projekt(**felder) -> Projekt:
        return platte(M=180.0, V=195.0, h=400, x=(16, 16), d_max=16, **felder)

    def test_kein_buegel_unter_dem_kleinsten_gehalt(self):
        b = buegel_suchen(self.projekt(), "q1", teilungen=[300], durchmesser=[8, 10, 12])
        self.assertTrue(b.gefunden)
        self.assertEqual((b.durchmesser, b.teilung), (12, 300))
        # Ohne die Regel genügten ⌀10.
        b = buegel_suchen(self.projekt(konstruktion=False), "q1",
                          teilungen=[300], durchmesser=[8, 10, 12])
        self.assertEqual((b.durchmesser, b.teilung), (10, 300))

    def test_sagt_welche_sie_ausliess(self):
        b = buegel_suchen(self.projekt(), "q1", teilungen=[300], durchmesser=[8, 10])
        self.assertFalse(b.gefunden)
        self.assertIn("Unter ρ_w,min = 0.100 % (SIA 262:2025, 5.5.3.4; 5.5.2.2, Gl. (116)) "
                      "und darum nicht versucht: ⌀8@300, ⌀10@300.", b.begruendung)


if __name__ == "__main__":
    unittest.main()
