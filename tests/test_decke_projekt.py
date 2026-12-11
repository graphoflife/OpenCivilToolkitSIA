"""
Die Beschreibung einer Decke: lesen, ablegen, zeichnen ohne Oberfläche,
ihre Lasten, Lastfälle und Kombinationen -- und was die Oberfläche beim
Zeichnen vom Kern bekommt, auch die Bilder eines Falls.
"""

import copy
import math
import unittest

from opencivil.decke import geometrie as geo
from opencivil.decke.feld import BILDGROESSEN
from opencivil.decke.modell import Flaechenlast, Linienlast, Punktlast
from opencivil.projekt import BalkensystemEintrag, DeckeEintrag, Projekt, ProjektFehler, beispiele
from opencivil.projekt.aufbau.decke import modell_von
from opencivil.web import dienst
from tests.frueher import alt_oeffnen
from tests.unfertig import meldung


def zwei_felder() -> Projekt:
    """
    Zwei Platten verschiedener Dicke, die sich eine Kante teilen, ringsum auf
    Wänden; ein Träger über die gemeinsame Kante, eine Stütze im zweiten
    Feld und eine Zone im ersten.
    """
    p = Projekt(name="Decke")
    beton = p.beton("C30/37")
    d = p.decke("Zwei Felder")
    d.platte([(0, 0), (4, 0), (4, 3), (0, 3)], beton=beton, h=200)
    d.platte([(4, 0), (8, 0), (8, 3), (4, 3)], beton=beton, h=250)
    for a, b in [((0, 0), (8, 0)), ((8, 0), (8, 3)), ((8, 3), (0, 3)), ((0, 3), (0, 0))]:
        d.lager(a, b)
    d.traeger_legen((4, 0), (4, 3), breite=0.5)
    d.stuetze((6, 1.5))
    d.zone([(0, 0), (1, 0), (1, 3), (0, 3)], anteil=30.0)
    return p


def mit_lasten() -> Projekt:
    """
    Die zwei Felder mit den Fällen einer frischen Decke und je einer Last
    jeder Art: Auflast auf der ganzen ersten Platte und eine Wand darauf,
    Nutzlast gezeichnet im zweiten Feld und an einem Punkt im ersten.
    """
    p = zwei_felder()
    d = p.decken[0]
    d.standardfaelle()
    _, auflast, nutzlast = d.lastfaelle
    d.plattenlast(auflast, "P1", 1.5)
    d.linienlast(auflast, (1, 1), (3, 1), wert=8.0)
    d.flaechenlast(nutzlast, [(5, 0.5), (7, 0.5), (7, 2.5), (5, 2.5)], wert=3.0)
    d.punktlast(nutzlast, (2, 2), wert=20.0, l_x=0.5)
    return p


def zeichnung(p: Projekt, kennung: str = "e1"):
    return dienst.bearbeite("zeichnung", {"projekt": p.als_dict(), "kennung": kennung})


def bilder(p: Projekt, fall: str = "", kennung: str = "e1"):
    return dienst.bearbeite("zeichnung", {"projekt": p.als_dict(), "kennung": kennung, "fall": fall})


class TestBeschreibung(unittest.TestCase):
    def test_hin_und_zurueck(self):
        p = zwei_felder()
        self.assertEqual(Projekt.aus_dict(p.als_dict()), p)

    def test_knoten_werden_geteilt(self):
        """Die gemeinsame Kante ist ein Paar Knoten; der Träger läuft auf ihr."""
        d = zwei_felder().decken[0]
        p1, p2 = d.platten
        self.assertEqual((p1.knoten[1], p1.knoten[2]), (p2.knoten[0], p2.knoten[3]))
        self.assertEqual((d.traeger[0].von, d.traeger[0].bis), (p1.knoten[1], p1.knoten[2]))
        # Sechs Ecken der Platten, der Ort der Stütze und zwei Ecken der Zone.
        self.assertEqual(len(d.knoten), 9)

    def test_kennungen_und_suche(self):
        p = zwei_felder()
        d = p.decken[0]
        self.assertEqual(d.kennung, "e1")
        self.assertIs(p.bauteil("e1"), d)
        self.assertEqual([[t.kennung for t in getattr(d, liste)]
                          for liste in ("platten", "linienlager", "stuetzen", "traeger", "zonen")],
                         [["P1", "P2"], ["L1", "L2", "L3", "L4"], ["S1"], ["T1"], ["Z1"]])
        self.assertEqual(d.materialien(), ["b1"])

    def test_eine_datei_mit_unterzuegen(self):
        """
        Bis 2026-11-27 hiessen die Träger Unterzüge: ``unterzuege`` und
        ``U1`` werden ``traeger`` und ``T1`` -- auch im Bild, das in ihm
        schneidet, und in der Zählung: auf einen gelöschten U3 folgt T4.
        """
        p = zwei_felder()
        d = p.decken[0]
        d.diagramm(d.standardfaelle(), "M", d.traeger[0])
        roh = p.als_dict()
        alt = roh["decken"][0]
        alt["unterzuege"] = alt.pop("traeger")
        alt["unterzuege"][0]["kennung"] = "U1"
        alt["diagramme"][-1]["schnitt"] = "U1"
        alt["vergeben"]["U"] = 3
        del alt["vergeben"]["T"]
        gelesen, saetze = alt_oeffnen(roh)
        self.assertEqual(Projekt.aus_dict(gelesen.als_dict()), gelesen)
        self.assertEqual(saetze, ["Projekt 'Decke', Decke 'Zwei Felder': die Unterzüge heissen jetzt "
                                  "Träger – U1 wird T1."])
        neu = gelesen.decken[0]
        self.assertEqual([t.kennung for t in neu.traeger], ["T1"])
        self.assertEqual(neu.diagramme[-1].schnitt, "T1")
        self.assertNotIn("U", neu.vergeben)
        self.assertEqual(neu.traeger_legen((0, 1), (4, 1)).kennung, "T4")

    def test_eine_kennung_die_es_schon_gibt_nimmt_kein_traeger(self):
        """Heisst schon etwas der Decke T1, behält der Unterzug U1 seine Kennung."""
        roh = zwei_felder().als_dict()
        alt = roh["decken"][0]
        alt["unterzuege"] = alt.pop("traeger")
        alt["unterzuege"][0]["kennung"] = "U1"
        alt["zonen"][0]["kennung"] = "T1"
        gelesen, saetze = alt_oeffnen(roh)
        neu = gelesen.decken[0]
        self.assertEqual(([t.kennung for t in neu.traeger], [z.kennung for z in neu.zonen]), (["U1"], ["T1"]))
        self.assertEqual(saetze, ["Projekt 'Decke', Decke 'Zwei Felder': die Unterzüge heissen jetzt "
                                  "Träger."])

    def test_neu_hat_die_lastfaelle_eines_frischen_balkensystems_ohne_gzg(self):
        """
        Die Streifenmethode gilt für die Tragsicherheit: eine neue Decke bekommt
        nur deren Kombinationen, GZT und «GZT günstig» -- die ständigen Lasten
        mit 0.80, ohne Nutzlast.
        """
        d = DeckeEintrag.neu("e1", "Decke")
        self.assertEqual((d.knoten, d.platten, d.linienlager, d.stuetzen, d.traeger, d.zonen),
                         ([], [], [], [], [], []))
        self.assertEqual((d.streifenbreite, d.aufteilung.value), (0.25, "automatisch"))
        self.assertEqual([(lf.kennung, lf.name, lf.eigengewicht) for lf in d.lastfaelle],
                         [("LF1", "Eigengewicht", True), ("LF2", "Auflast", False), ("LF3", "Nutzlast", False)])
        self.assertEqual({k.name: k.faktoren for k in d.kombinationen},
                         {"GZT": {"LF1": 1.35, "LF2": 1.35, "LF3": 1.5},
                          "GZT günstig": {"LF1": 0.8, "LF2": 0.8}})
        b = BalkensystemEintrag.neu("r1", "System")
        self.assertEqual((b.lastfaelle, b.kombinationen[0]), (d.lastfaelle, d.kombinationen[0]))
        self.assertEqual([k.name for k in b.kombinationen], ["GZT", "GZT günstig", "GZG"])
        gzt = next(k.kennung for k in d.kombinationen if k.name == "GZT")
        self.assertEqual([(z.fall, z.groesse) for z in d.diagramme],
                         [(gzt, "m_x"), (gzt, "m_y"), (gzt, "v_0"), (gzt, "lager")])

    def test_ein_anteil_ueber_hundert_haelt_die_decke_an(self):
        """
        Die Grenzen eines Felds prüft das Rechnen, nicht schon das Zeichnen --
        und es hält nur diese Decke an.
        """
        p = zwei_felder()
        p.decken[0].zone([(0, 0), (1, 0), (1, 1)], anteil=120.0)
        self.assertIn("Z2: Anteil in Richtung 1 muss mindestens null und höchstens 100 % "
                      "sein, angegeben ist 120 %", meldung(p))


class TestModell(unittest.TestCase):
    """Die Beschreibung in mm, Grad und % wird ein Modell in SI."""

    def test_einheiten(self):
        decke, meldungen = modell_von(zwei_felder().decken[0])
        self.assertEqual(meldungen, [])
        self.assertEqual([round(p.h, 9) for p in decke.platten], [0.2, 0.25])
        self.assertAlmostEqual(decke.platten[0].richtungen[1], math.pi / 2.0)
        self.assertAlmostEqual(decke.zonen[0].anteil, 0.3)
        self.assertEqual(decke.traeger[0].breite, 0.5)
        s = decke.stuetzen[0]
        self.assertEqual((round(s.bx, 9), s.lx, s.ly), (0.3, None, None))

    def test_ein_stuetzenbereich_von_hand(self):
        d = zwei_felder().decken[0]
        d.stuetzen[0].bereich_von_hand = True
        d.stuetzen[0].l_x, d.stuetzen[0].l_y = 1.2, 0.8
        s = modell_von(d)[0].stuetzen[0]
        self.assertEqual((s.lx, s.ly), (1.2, 0.8))

    def test_ein_fehlender_knoten_ist_eine_meldung(self):
        d = zwei_felder().decken[0]
        d.platten[1].knoten[0] = "K99"
        decke, meldungen = modell_von(d)
        self.assertEqual([p.name for p in decke.platten], ["P1"])
        self.assertEqual([m.elemente for m in meldungen], [("P2",)])


class TestRichtungen(unittest.TestCase):
    """
    Je Platte ein Schalter: die zwei Richtungen wählt die Rechnung entlang
    der Ränder, oder der Benutzer gibt sie von Hand (Benutzer, 2026-11-25).
    """

    def test_eine_neue_platte_waehlt_selbst(self):
        d = zwei_felder().decken[0]
        self.assertEqual([p.richtungen_von_hand for p in d.platten], [False, False])
        decke, _ = modell_von(d)
        self.assertEqual([p.von_selbst for p in decke.platten], [True, True])

    def test_eine_datei_von_frueher(self):
        """
        0° und 90° waren bis 2026-11-26 nur die Vorgabe: eine solche Platte
        wählt nun selbst. Andere Winkel bleiben die des Benutzers, von Hand.
        Je Platte sagt es ein Satz; bis 2026-12-10 setzte den Schalter still
        der Leser, der heute nur liest, was dasteht.
        """
        roh = zwei_felder().als_dict()
        platten = roh["decken"][0]["platten"]
        for platte in platten:
            del platte["richtungen_von_hand"]
        platten[1].update(richtung_1=30.0, richtung_2=120.0)
        gelesen, saetze = alt_oeffnen(roh)
        d = gelesen.decken[0]
        self.assertEqual([p.richtungen_von_hand for p in d.platten], [False, True])
        self.assertEqual((d.platten[1].richtung_1, d.platten[1].richtung_2), (30.0, 120.0))
        self.assertEqual(saetze, [
            "Projekt 'Decke', Decke 'Zwei Felder', P1: statt 0° und 90°, der Vorgabe von damals, "
            "legt die Platte ihre Richtungen jetzt selbst entlang ihrer Ränder – der neue Schalter "
            "«Richtungen» steht auf «automatisch».",
            "Projekt 'Decke', Decke 'Zwei Felder', P2: Richtungen 30° und 120° – der neue Schalter "
            "«Richtungen» steht auf «von Hand».",
        ])
        streng = Projekt.aus_dict(roh).decken[0]
        self.assertEqual([p.richtungen_von_hand for p in streng.platten], [False, False])

    def test_wer_einen_winkel_angibt_meint_ihn(self):
        """
        Auch ohne Maske, etwa in einem Skript: wer eine Richtung angibt, meint
        sie -- auch 0° und 90°, mit denen eine Platte bis 2026-12-10 selbst wählte.
        """
        p = zwei_felder()
        d = p.decken[0]
        beton = d.platten[0].beton
        schief = d.platte([(0, 3), (4, 3), (2, 5)], beton=beton, richtung_1=30.0, richtung_2=120.0)
        gerade = d.platte([(4, 3), (8, 3), (6, 5)], beton=beton, richtung_1=0.0, richtung_2=90.0)
        ohne = d.platte([(8, 3), (12, 3), (10, 5)], beton=beton, h=250)
        self.assertEqual([e.richtungen_von_hand for e in (schief, gerade, ohne)], [True, True, False])

    def test_zwei_richtungen_zu_nahe(self):
        """
        Weniger als 5° auseinander -- auch über 180° hinweg -- weist schon das
        Feld ab, an beiden Feldern, mit dem Satz des Kerns; vor dem Rechnen
        hält es die Decke an, mit denselben Worten. Bis 2026-11-26 hielt erst
        die Rechnung an.
        """
        satz = "Richtung 2 muss um mindestens 5° von Richtung 1 abweichen – 0° und 180° sind dieselbe Linie"
        p = zwei_felder()
        alt = p.decken[0].als_dict()
        for feld, zahl, zahlen in (("richtung_2", 178.0, "178° und 0°"),
                                   ("richtung_1", 88.0, "90° und 88°")):
            with self.subTest(feld=feld):
                neu = copy.deepcopy(alt)
                neu["platten"][0].update(richtungen_von_hand=True, richtung_1=0.0, richtung_2=90.0)
                neu["platten"][0][feld] = zahl
                antwort = dienst.bearbeite("eintrag_pruefen",
                                           {"liste": "decken", "alt": alt, "neu": neu})
                self.assertEqual(antwort.daten["grund"], f"P1: {satz}; angegeben sind {zahlen}")
        platte = p.decken[0].platten[0]
        platte.richtungen_von_hand, platte.richtung_1, platte.richtung_2 = True, 0.0, 178.0
        self.assertIn(f"{satz}; angegeben sind 178° und 0°.", meldung(p))
        platte.richtung_2 = 175.0
        self.assertEqual(p.aufbauen().unfertige, {})

    def test_die_zeichnung_nennt_die_richtungen_von_selbst(self):
        """Nur die der Platten, die selbst wählen -- in Grad, für das Fenster der Platte."""
        p = zwei_felder()
        platte = p.decken[0].platten[1]
        platte.richtungen_von_hand, platte.richtung_1, platte.richtung_2 = True, 30.0, 120.0
        self.assertEqual(zeichnung(p).daten["zeichnung"]["von_selbst"], {"P1": [0.0, 90.0]})


class TestLasten(unittest.TestCase):
    """Lasten je Lastfall, in kN/m², kN/m und kN -- im Modell in SI, nach Namen kombiniert."""

    def test_hin_und_zurueck(self):
        p = mit_lasten()
        self.assertEqual(Projekt.aus_dict(p.als_dict()), p)
        d = p.decken[0]
        self.assertEqual([[e.kennung for e in getattr(d, liste)]
                          for liste in ("flaechenlasten", "linienlasten", "punktlasten")],
                         [["FL1"], ["LL1"], ["PL1"]])

    def test_im_modell_in_si(self):
        decke, meldungen = modell_von(mit_lasten().decken[0])
        self.assertEqual(meldungen, [])
        je = {lf.name: (lf.eigengewicht, lf.lasten) for lf in decke.lastfaelle}
        self.assertEqual(je["Eigengewicht"], (True, []))
        self.assertEqual(je["Auflast"], (False, [Flaechenlast("P1", 1500.0, platte="P1"),
                                                 Linienlast("LL1", (1.0, 1.0), (3.0, 1.0), 8000.0)]))
        flaeche, punkt = je["Nutzlast"][1]
        self.assertEqual((flaeche.name, flaeche.wert, len(flaeche.ecken)), ("FL1", 3000.0, 4))
        self.assertEqual(punkt, Punktlast("PL1", (2.0, 2.0), 20000.0, 0.5, 1.0))
        self.assertEqual({k.name: k.faktoren for k in decke.kombinationen},
                         {"GZT": {"Eigengewicht": 1.35, "Auflast": 1.35, "Nutzlast": 1.5},
                          "GZT günstig": {"Eigengewicht": 0.8, "Auflast": 0.8}})

    def test_eine_plattenlast_je_lastfall(self):
        """Wie in der Oberfläche: eine zweite Last auf derselben Platte im selben Lastfall ersetzt die erste."""
        d = mit_lasten().decken[0]
        d.plattenlast("LF2", "P1", 2.5)
        d.plattenlast("LF3", "P1", 4.0)
        self.assertEqual([(q.lastfall, q.wert) for q in d.platten[0].lasten], [("LF2", 2.5), ("LF3", 4.0)])
        with self.assertRaisesRegex(ProjektFehler, "eine Platte 'P9' gibt es nicht"):
            d.plattenlast("LF2", "P9", 1.0)

    def test_eine_last_ohne_lastfall_ist_ein_hinweis(self):
        """Sie bleibt weg, wie im Balkensystem -- der Rest rechnet."""
        p = mit_lasten()
        d = p.decken[0]
        d.punktlast("LF9", (2, 2), wert=20.0)
        d.kombinationen[0].faktoren["LF9"] = 2.0
        decke, meldungen = modell_von(d)
        self.assertEqual([(m.text, m.fehler) for m in meldungen], [
            ("PL2: die Last gehört zu keinem Lastfall – sie wird nicht gerechnet.", False),
            ("Kombination «GZT»: ein Beiwert gehört zu einem Lastfall, den es nicht gibt – "
             "er zählt nicht.", False)])
        self.assertNotIn("PL2", [l.name for lf in decke.lastfaelle for l in lf.lasten])
        self.assertTrue(zeichnung(p).daten["zeichnung"]["gerechnet"])

    def test_gleiche_namen_halten_die_decke_auf(self):
        """Mit denselben Worten wie im Balkensystem -- die Regel steht an einer Stelle."""
        p = mit_lasten()
        p.decken[0].lastfaelle[2].name = "Auflast"
        b = p.balkensystem("Träger")
        b.standardfaelle()
        b.lastfaelle[2].name = "Auflast"
        antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
        self.assertEqual(antwort.status, 200)
        bilder = antwort.daten["zeichendaten"]
        satz = "Mehrere Lastfälle heissen «Auflast» – sie wären nicht zu unterscheiden. " \
               "Gerechnet wird erst mit verschiedenen Namen."
        for meldungen in (bilder["e1"]["meldungen"], bilder[b.kennung]["uebersicht"]["meldungen"]):
            self.assertIn(satz, [m["text"] for m in meldungen if m["fehler"]])
        self.assertFalse(bilder["e1"]["gerechnet"])

    def test_die_probe_je_fall(self):
        """Je Fall tragen die Lager die ganze Last; eine Kombination ist die Summe ihrer Fälle mal Beiwert."""
        faelle = {f["name"]: f for f in zeichnung(mit_lasten()).daten["zeichnung"]["faelle"]}
        self.assertEqual(list(faelle),
                         ["Eigengewicht", "Auflast", "Nutzlast", "GZT", "GZT günstig"])
        # 4 · 3 · 0.20 · 25 + 4 · 3 · 0.25 · 25 kN; 1.5 · 12 + 8 · 2; 3 · 4 + 20.
        for name, summe in (("Eigengewicht", 135.0), ("Auflast", 34.0), ("Nutzlast", 32.0)):
            self.assertAlmostEqual(faelle[name]["summe"], summe, places=6)
        self.assertAlmostEqual(faelle["GZT"]["summe"], 1.35 * 135.0 + 1.35 * 34.0 + 1.5 * 32.0, places=6)
        # Die günstige Kombination ohne Nutzlast.
        self.assertAlmostEqual(faelle["GZT günstig"]["summe"], 0.8 * (135.0 + 34.0), places=6)
        for f in faelle.values():
            self.assertAlmostEqual(f["lager"], f["summe"], places=6)
            self.assertEqual((f["daneben"], f["nicht_getragen"], f["meldungen"]), (0.0, 0.0, []))

    def test_daneben_meldet_der_fall(self):
        """Was neben den Platten liegt, trägt niemand -- ein Hinweis des Lastfalls und seiner Kombinationen."""
        p = mit_lasten()
        p.decken[0].flaechenlasten[0].knoten[1:3] = [p.decken[0].netz().an(9.0, 0.5),
                                                     p.decken[0].netz().an(9.0, 2.5)]
        faelle = {f["name"]: f for f in zeichnung(p).daten["zeichnung"]["faelle"]}
        # Von x = 8 bis 9 liegt sie neben den Platten: 3 kN/m² · 1 m · 2 m.
        self.assertAlmostEqual(faelle["Nutzlast"]["daneben"], 6.0, places=6)
        self.assertAlmostEqual(faelle["GZT"]["daneben"], 1.5 * 6.0, places=6)
        self.assertEqual([(m["text"], m["elemente"], m["fehler"]) for m in faelle["Nutzlast"]["meldungen"]],
                         [("Die Last «FL1» liegt zum Teil neben den Platten: 6 kN trägt niemand.", ["FL1"], False)])


class TestZeichnung(unittest.TestCase):
    """Was die Oberfläche beim Zeichnen vom Kern bekommt -- mit dem Rechnen und allein."""

    def test_rechnen_zeichnet_die_decke(self):
        antwort = dienst.bearbeite("rechnen", {"projekt": zwei_felder().als_dict()})
        self.assertEqual(antwort.status, 200)
        bild = antwort.daten["zeichendaten"]["e1"]
        self.assertTrue(bild["gerechnet"])
        self.assertEqual([m for m in bild["meldungen"] if m["fehler"]], [])
        self.assertEqual([r["name"] for r in bild["richtungen"]], ["x", "y"])
        self.assertEqual([u["name"] for u in bild["traeger"]], ["T1"])
        self.assertEqual([b["name"] for b in bild["stuetzenbereiche"]], ["S1"])
        self.assertTrue(bild["anteile"] and all(0.0 <= a["anteil"] <= 100.0 for a in bild["anteile"]))
        self.assertEqual({g["richtung"] for g in bild["grenzen"]}, {1, 2})
        # Die eigene Anfrage des Zeichenfensters sagt dasselbe.
        self.assertEqual(zeichnung(zwei_felder()).daten["zeichnung"], bild)

    def test_ohne_platte_wird_nichts_gerechnet(self):
        """
        Eine frische Decke: es fehlt nur etwas -- ein Hinweis, kein Fehler
        (bis 2026-11-19 rot) --, und gerechnet wird nichts, auch mit Lastfällen.
        """
        p = Projekt(name="Leer")
        p.beton()
        p.decke("Leer").standardfaelle()
        antwort = zeichnung(p)
        self.assertEqual(antwort.status, 200)
        uebersicht = antwort.daten["zeichnung"]
        self.assertFalse(uebersicht["gerechnet"])
        self.assertEqual(uebersicht["meldungen"], [
            {"text": "Noch keine Platte – mit «Platte» zeichnen.", "elemente": [], "fehler": False,
             "unfertig": False}])

    def test_die_meldung_nennt_die_kennung_im_projekt(self):
        p = zwei_felder()
        p.decken[0].platte([(10, 0), (12, 0), (12, 2), (10, 2)], beton="b1", h=200)
        meldungen = zeichnung(p).daten["zeichnung"]["meldungen"]
        ohne = [m for m in meldungen if "trägt keine Richtung" in m["text"]]
        self.assertEqual([m["elemente"] for m in ohne], [["P3"]])

    def test_der_beton_einer_platte_steht_an_der_platte(self):
        """
        Bis 2026-11-19 hielt ein gelöschter Beton die ganze Decke an, ohne die
        Platte zu nennen, und das Zeichenfenster bekam nichts. Jetzt sagt es
        die Platte, nach derselben Regel wie bei jedem Bauteil: grau, wo nur
        etwas fehlt, rot für die falsche Art -- gerechnet wird in beiden
        Fällen nicht.
        """
        p = zwei_felder()
        stahl = p.stahl().kennung
        for wahl, grund, falsch in [("b9", "das gewählte Material gibt es nicht mehr – eines wählen", False),
                                    ("", "noch kein Material gewählt", False),
                                    (stahl, "«B500B» ist kein Beton", True)]:
            with self.subTest(wahl=wahl):
                p.decken[0].platten[1].beton = wahl
                antwort = zeichnung(p)
                self.assertEqual(antwort.status, 200)
                uebersicht = antwort.daten["zeichnung"]
                self.assertFalse(uebersicht["gerechnet"])
                self.assertEqual([(m["text"], m["elemente"], m["fehler"], m["unfertig"])
                                  for m in uebersicht["meldungen"]],
                                 [(f"Platte P2: Beton: {grund}.", ["P2"], falsch, not falsch)])


class TestBilder(unittest.TestCase):
    """Die Bilder eines Falls: Schnittkräfte in Zellen, ihre grössten Werte und was die Lager tragen."""

    @classmethod
    def setUpClass(cls):
        cls.antwort = bilder(mit_lasten(), "GZT")
        cls.e = cls.antwort.daten["im_fall"]

    def test_die_zellen_decken_die_platten(self):
        self.assertEqual(self.antwort.status, 200)
        self.assertAlmostEqual(sum(geo.flaeche(z) for z in self.e["zellen"]), 8.0 * 3.0, places=3)
        self.assertEqual(set(self.e["werte"]), set(BILDGROESSEN))
        self.assertTrue(all(len(w) == len(self.e["zellen"]) for w in self.e["werte"].values()))
        self.assertEqual(self.e["einheiten"]["m_x"], "kNm/m")
        self.assertEqual(self.e["einheiten"]["v_0"], "kN/m")

    def test_die_biegewiderstaende(self):
        """
        Je Zelle nach der linearisierten Fliessbedingung (34): unten
        m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso -- mindestens null.
        """
        w = self.e["werte"]
        for i, (mx, my, mxy) in enumerate(zip(w["m_x"], w["m_y"], w["m_xy"])):
            for g, soll in (("m_xu", mx + abs(mxy)), ("m_yu", my + abs(mxy)),
                            ("m_xu_oben", -mx + abs(mxy)), ("m_yu_oben", -my + abs(mxy))):
                self.assertAlmostEqual(w[g][i], max(0.0, soll), delta=2e-3, msg=g)
        self.assertEqual(self.e["einheiten"]["m_yu_oben"], "kNm/m")
        self.assertGreater(self.e["extreme"]["m_xu_oben"]["groesst"]["wert"], 0.0)

    def test_die_extreme_fassen_jede_zelle(self):
        for g, extrem in self.e["extreme"].items():
            self.assertLessEqual(max(self.e["werte"][g]), extrem["groesst"]["wert"], g)
            self.assertGreaterEqual(min(self.e["werte"][g]), extrem["kleinst"]["wert"], g)
        # Ohne Einspannung kein negatives Moment ausser über Träger und Stütze.
        self.assertLess(self.e["extreme"]["m_x"]["kleinst"]["wert"], 0.0)

    def test_die_lager_tragen_die_last(self):
        faelle = {f["name"]: f for f in self.antwort.daten["zeichnung"]["faelle"]}
        stuetzen = sum(s["F"] for s in self.e["stuetzen"])
        waende = sum(l["F"] for l in self.e["linienlager"])
        self.assertAlmostEqual(stuetzen + waende, faelle["GZT"]["lager"], places=3)
        self.assertEqual([s["name"] for s in self.e["stuetzen"]], ["S1"])
        for l in self.e["linienlager"]:
            self.assertAlmostEqual(sum((ub - ua) * r for ua, ub, r, _ in l["stufen"]), l["F"], places=2)
            self.assertEqual(l["r_max"], max((s[2] for s in l["stufen"]), key=abs))
            self.assertEqual((l["eingespannt"], l["m_max"]), (False, 0.0))

    def test_das_gefaelle_folgt_dem_streifen(self):
        """
        Einfeldplatte 4 m in x auf zwei Wänden, fest ganz in x, q = 10 kN/m²:
        m_x = q·x·(4 − x)/2. In jeder Zelle ist das Gefälle der Farbe die
        Ableitung q·(2 − x) in ihrer Mitte -- die Sehne einer Parabel über ein
        Rechteck --, das von v_x der Betrag von q. Quer zum Streifen ändert
        sich nichts, und m_y bleibt ohne Gefälle.
        """
        p = Projekt(name="Einfeld")
        d = p.decke("Einfeld", aufteilung="fest", anteil=100.0)
        d.platte([(0, 0), (4, 0), (4, 1), (0, 1)], beton=p.beton("C30/37"), h=200)
        d.lager((0, 0), (0, 1))
        d.lager((4, 0), (4, 1))
        d.plattenlast(d.lastfall("q"), "P1", 10.0)
        e = bilder(p, "q").daten["im_fall"]
        self.assertEqual(len(e["mitten"]), len(e["zellen"]))
        g = e["gefaelle"]
        for (x, _), m_x, v_x, m_y in zip(e["mitten"], g["m_x"], g["v_x"], g["m_y"]):
            self.assertAlmostEqual(m_x[0], 10.0 * (2.0 - x), delta=2e-3)
            self.assertAlmostEqual(abs(v_x[0]), 10.0, delta=2e-3)
            self.assertEqual((m_x[1], v_x[1], m_y), (0, 0, [0, 0]))

    def test_eingespannt_das_moment_mit_dem_vorzeichen_der_platte(self):
        """
        Kragplatte 2 m, an der Wand eingespannt: −q·L²/2 = −20 kNm/m, ob die
        Wand auf- oder abwärts gezeichnet ist.
        """
        for a, b in (((0, 0), (0, 1)), ((0, 1), (0, 0))):
            p = Projekt(name="Krag")
            d = p.decke("Krag", streifenbreite=0.5)
            d.platte([(0, 0), (2, 0), (2, 1), (0, 1)], beton=p.beton("C30/37"), h=200)
            d.lager(a, b, eingespannt=True)
            fall = d.lastfall("q")
            d.plattenlast(fall, "P1", 10.0)
            (wand,) = bilder(p, "q").daten["im_fall"]["linienlager"]
            self.assertTrue(wand["eingespannt"])
            self.assertAlmostEqual(wand["F"], 20.0, places=6)
            self.assertAlmostEqual(wand["m_max"], -20.0, places=6)

    def test_kolloquium_4(self):
        """
        Die Beispieldecke: m_x bis −60.1 kNm/m im Träger über der mittleren
        Stütze, m_y bis 123.7 im mittleren Träger quer dazu; die Stützen
        tragen 115.0, 276.4 und 115.0 kN, die Wand den Rest der 920.7 kN.
        """
        p = beispiele.jeder_nachweis()
        k4 = next(d for d in p.decken if d.name == "Kolloquium 4")
        e = bilder(p, "q_d", k4.kennung).daten["im_fall"]
        self.assertEqual(e["extreme"]["m_x"]["kleinst"], {"wert": -60.121, "ort": [4.5, 5.0]})
        self.assertEqual(e["extreme"]["m_y"]["groesst"]["wert"], 123.728)
        self.assertEqual(e["extreme"]["m_y"]["groesst"]["ort"][0], 4.5)
        self.assertEqual([(s["name"], round(s["F"], 1)) for s in e["stuetzen"]],
                         [("S1", 115.0), ("S2", 276.4), ("S3", 115.0)])
        (wand,) = e["linienlager"]
        self.assertAlmostEqual(wand["F"] + sum(s["F"] for s in e["stuetzen"]), 18.6 * 9.0 * 5.5, places=6)

    def test_ohne_fall_nur_die_uebersicht(self):
        antwort = bilder(mit_lasten())
        self.assertEqual(antwort.status, 200)
        self.assertIsNone(antwort.daten["im_fall"])
        self.assertTrue(antwort.daten["zeichnung"]["gerechnet"])

    def test_ein_fall_den_es_nicht_gibt(self):
        antwort = bilder(mit_lasten(), "GZX")
        self.assertEqual((antwort.status, antwort.daten["fehler"]),
                         (400, "Einen Fall «GZX» gibt es in «Zwei Felder» nicht. "
                               "Gerechnet sind: Eigengewicht, Auflast, Nutzlast, GZT, "
                               "GZT günstig."))


if __name__ == "__main__":
    unittest.main()
