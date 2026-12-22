"""
Nur neu rechnen, was sich geändert hat.

Die eine Zusage des Zwischenspeichers ist nicht „schneller", sondern
**gleich**: die Antwort mit Speicher muss Zeichen für Zeichen dieselbe sein
wie die ohne. Alles andere wäre ein Werkzeug, das je nach Vorgeschichte
verschiedene Zahlen zeigt -- und das ist schlimmer als ein langsames.

Darum prüft der Kern dieser Datei eine Folge von Änderungen: jede einmal mit
warmem Speicher, einmal aus dem Kalten, und die beiden Antworten gegeneinander.
"""

import copy
import dataclasses
import json
import unittest
from unittest import mock

from opencivil.core.rechenwerk import Loesung
from opencivil.projekt import KnickEintrag, Projekt, QuerschnittEintrag
from opencivil.projekt.beispiele import pruefprojekt
from opencivil.spannungsanalyse.analysen import LIEST_NICHT
from opencivil.web import dienst, speicher
from tests.test_decke_projekt import bilder, mit_lasten, zeichnung


def projekt_mit_zwei_platten() -> dict:
    """
    Zwei Platten, die sich unterscheiden -- sonst merkt man nichts --, und
    die uebrigen Bauteile des Beispiels, jedes mit eigenem Platz im Speicher
    (:func:`bauteile`). Der Rahmen nimmt den Querschnitt des Unterzugs.

    Ohne Knickfall: seine Grenzkraft kostet je kalten Lauf zwei Sekunden, und
    fast jeder Test hier rechnet kalt. Die Änderung, die ihn braucht, legt ihn
    selbst an.
    """
    p = Projekt.beispiel()
    zweite = copy.deepcopy(p.querschnitte[0])
    zweite.kennung, zweite.name = "q2", "Platte 2"
    zweite.rissanforderung = "hoch"
    zweite.zwaengung = True
    p.querschnitte.append(zweite)
    for k in p.querschnitte[0].kombinationen:
        k.V_Ed = 80.0
    p.querschnitte[0].querkraftbewehrung.durchmesser = 10
    return p.als_dict()


def _anders(wert):
    """Irgendein anderer Wert derselben Art -- egal welcher, Hauptsache neu."""
    if isinstance(wert, bool):
        return not wert
    if isinstance(wert, (int, float)):
        return wert + 1
    if isinstance(wert, str):
        return wert + "!"
    if isinstance(wert, list):
        return wert[1:] if wert else [1]
    return None if wert is not None else 1


def bauteile(beschreibung: dict) -> int:
    """
    Wie viele Bauteile die Beschreibung hat -- jedes hat seinen Platz im
    Speicher. Gezaehlt, nicht festgeschrieben: wer das Beispiel um eine App
    erweitert, muss hier nichts nachziehen. Auch der Grundbruch und die
    Setzung, die eine Stützmauer bindet, haben ihren.
    """
    return len(Projekt.aus_dict(beschreibung).aufbauen().bauteile())


def rechnen(beschreibung: dict, *, frisch: bool):
    if frisch:
        speicher.LOESUNGEN.leeren()
        speicher.ANALYSEN.leeren()
        speicher.BEFUNDE.leeren()
    return dienst.bearbeite("rechnen", {"projekt": copy.deepcopy(beschreibung)})


def projekt_mit_analysen() -> dict:
    """
    Dazu Analysen: an der ersten Platte ein Bild aus N und M und eine
    Momenten-Krümmungs-Linie, am Unterzug ein Bild. Die zweite Platte und
    das Fundament haben keine -- an ihnen sieht man, was nicht neu rechnen soll.
    """
    p = Projekt.aus_dict(projekt_mit_zwei_platten())
    p.querschnitte[0].spannungsfall("Bild", art="schnittgroessen", N_Ed=-200.0, M_Ed=60.0)
    p.querschnitte[0].spannungsfall("Linie", art="moment_kruemmung")
    p.querschnittsanalysen[0].spannungsfall("Bild", art="schnittgroessen", M_Ed=100.0)
    return p.als_dict()


def analysen_zaehlen(beschreibung: dict, aendern) -> tuple:
    """Warm gerechnet, geändert, nochmals: wie viele Analysen aus dem Speicher kamen, wie viele neu."""
    rechnen(beschreibung, frisch=True)
    speicher.ANALYSEN.treffer = speicher.ANALYSEN.fehlgriffe = 0
    aendern(beschreibung)
    antwort = rechnen(beschreibung, frisch=False)
    assert antwort.status == 200, antwort.daten
    return speicher.ANALYSEN.treffer, speicher.ANALYSEN.fehlgriffe


def als_text(antwort) -> str:
    return json.dumps(antwort.daten, sort_keys=True, default=str)


def boden(d: dict, eintrag: dict) -> dict:
    """Der Boden, den ``eintrag`` wählt -- seit 2026-12-18 stehen seine Zahlen dort."""
    return next(m for m in d["materialien"] if m["kennung"] == eintrag["boden"])


#: Änderungen, die je eine andere Ecke der Beschreibung anfassen.
AENDERUNGEN = [
    ("gar nichts", lambda d: None),
    ("Dicke der 1. Platte", lambda d: d["querschnitte"][0].__setitem__("h", 320)),
    ("Moment der 2. Platte",
     lambda d: d["querschnitte"][1]["kombinationen"][0].__setitem__("M_Ed", 140)),
    ("Betonsorte", lambda d: (d["materialien"][0].__setitem__("sorte", "C25/30"),
                              d["materialien"][0].__setitem__("name", "C25/30"))),
    ("Durchmesser einer Lage",
     lambda d: d["querschnitte"][0]["lagen"][0]["grund"].__setitem__("durchmesser", 20)),
    ("ein Nachweisschalter",
     lambda d: d["querschnitte"][1].__setitem__("duktilitaet", True)),
    ("ein Knickfall kommt dazu",
     lambda d: d["querschnitte"][1]["knickfaelle"].append(dataclasses.asdict(
         KnickEintrag("Stütze", N_Ed=-900.0, M_Ed_1=25.0, laenge=4.0, knicklaenge=4.0)))),
    ("Normalkraft des Knickfalls",
     lambda d: d["querschnitte"][1]["knickfaelle"][0].__setitem__("N_Ed", -1400.0)),
    ("Moment des Unterzugs",
     lambda d: d["querschnittsanalysen"][0]["lastfaelle"][0].__setitem__("M_y_Ed", 120.0)),
    ("ein Stab im Unterzug", lambda d: (
        d["querschnittsanalysen"][0]["knoten"].append({"kennung": "K99", "y": 150.0, "z": 300.0}),
        d["querschnittsanalysen"][0]["staebe"].append(
            {"kennung": "S99", "knoten": "K99", "durchmesser": 16.0, "stahl": "s1"}))),
    ("eine Last des Rahmens",
     lambda d: d["balkensysteme"][0]["linien"][1]["lasten"][0].__setitem__("wert_a", 30.0)),
    ("der Reibungswinkel des Bodens unter dem Fundament",
     lambda d: boden(d, d["grundbrueche"][0])["abweichungen"].__setitem__("phi_k", 28.0)),
    ("der Boden einer Schicht unter der Setzung",
     lambda d: boden(d, d["setzungen"][0]["schichten"][1])["abweichungen"].__setitem__("M_E", 12.0)),
    ("eine Schicht des Pfahls",
     lambda d: d["pfaehle"][0]["schichten"][1].__setitem__("K", 0.5)),
    ("eine gelöschte Platte", lambda d: d["querschnitte"].pop()),
]


class TestDasselbeErgebnis(unittest.TestCase):
    def test_jede_aenderung_liefert_mit_und_ohne_speicher_dasselbe(self):
        beschreibung = projekt_mit_zwei_platten()
        speicher.LOESUNGEN.leeren()
        for name, aendern in AENDERUNGEN:
            aendern(beschreibung)
            mit = rechnen(beschreibung, frisch=False)
            ohne = rechnen(beschreibung, frisch=True)
            with self.subTest(aenderung=name):
                self.assertEqual(mit.status, 200)
                self.assertEqual(als_text(mit), als_text(ohne))
            # Warm für die nächste Runde -- geprüft wird ja der warme Fall.
            # Der Textvergleich umfasst das ganze Protokoll samt Reihenfolge
            # der Blöcke: daran hängt der Bericht.
            rechnen(beschreibung, frisch=False)


class TestOhneHerleitung(unittest.TestCase):
    """
    Zeichnung und Bilder einer Decke fragen nach einer Änderung nacheinander
    nach ihr, oft vor der Rechnung des ganzen Projekts: gerechnet wird sie
    dann einmal, ohne Herleitung.
    """

    def setUp(self):
        speicher.LOESUNGEN.leeren()
        speicher.OHNE_HERLEITUNG.leeren()

    def zaehler(self):
        return speicher.OHNE_HERLEITUNG.treffer, speicher.OHNE_HERLEITUNG.fehlgriffe

    def test_die_bilder_nehmen_die_rechnung_der_zeichnung(self):
        p = mit_lasten()
        zeichnung(p)
        warm = bilder(p, "GZT")
        self.assertEqual(self.zaehler(), (1, 1))
        speicher.OHNE_HERLEITUNG.leeren()
        self.assertEqual(als_text(warm), als_text(bilder(p, "GZT")))

    def test_nach_einer_aenderung_neu(self):
        p = mit_lasten()
        zeichnung(p)
        p.decken[0].platten[0].h = 220.0
        bilder(p, "GZT")
        self.assertEqual(self.zaehler(), (0, 2))

    def test_nicht_in_den_speicher_der_rechnung(self):
        """Die Rechnung braucht die Herleitung: sie rechnet selbst und legt sie ab."""
        p = mit_lasten()
        zeichnung(p)
        self.assertEqual(speicher.LOESUNGEN.belegt, 0)
        antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
        self.assertEqual(antwort.status, 200)
        self.assertGreater(speicher.LOESUNGEN.belegt, 0)


class TestWasUebernommenWird(unittest.TestCase):
    def test_eine_unveraenderte_platte_wird_uebernommen(self):
        beschreibung = projekt_mit_zwei_platten()
        rechnen(beschreibung, frisch=True)
        speicher.LOESUNGEN.treffer = 0
        rechnen(beschreibung, frisch=False)
        self.assertEqual(speicher.LOESUNGEN.treffer, bauteile(beschreibung))

    def test_die_geaenderte_platte_wird_neu_gerechnet(self):
        beschreibung = projekt_mit_zwei_platten()
        rechnen(beschreibung, frisch=True)
        speicher.LOESUNGEN.treffer = speicher.LOESUNGEN.fehlgriffe = 0
        beschreibung["querschnitte"][0]["h"] = 340
        rechnen(beschreibung, frisch=False)
        # Die anderen gelten noch.
        self.assertEqual(speicher.LOESUNGEN.treffer, bauteile(beschreibung) - 1)
        self.assertEqual(speicher.LOESUNGEN.fehlgriffe, 1)

    def test_die_geaenderte_analyse_wird_neu_gerechnet(self):
        beschreibung = projekt_mit_zwei_platten()
        rechnen(beschreibung, frisch=True)
        speicher.LOESUNGEN.treffer = speicher.LOESUNGEN.fehlgriffe = 0
        beschreibung["querschnittsanalysen"][0]["schubwaende"][0]["dicke"] = 120.0
        rechnen(beschreibung, frisch=False)
        # Die Analyse rechnet neu und der Rahmen, der ihren Querschnitt nimmt;
        # die anderen gelten noch.
        self.assertEqual(speicher.LOESUNGEN.fehlgriffe, 2)
        self.assertEqual(speicher.LOESUNGEN.treffer, bauteile(beschreibung) - 2)

    def test_ein_geaendertes_material_verwirft_alle_platten(self):
        """
        Grob mit Absicht: welche Lage welches Material benutzt, steht in
        derselben Beschreibung. Ein Vergleich, der das erst auflösen müsste,
        wäre die Stelle, an der man eines vergisst.
        """
        beschreibung = projekt_mit_zwei_platten()
        rechnen(beschreibung, frisch=True)
        speicher.LOESUNGEN.treffer = speicher.LOESUNGEN.fehlgriffe = 0
        beschreibung["materialien"][0]["sorte"] = "C25/30"
        beschreibung["materialien"][0]["name"] = "C25/30"
        rechnen(beschreibung, frisch=False)
        self.assertEqual(speicher.LOESUNGEN.treffer, 0)
        self.assertEqual(speicher.LOESUNGEN.fehlgriffe, bauteile(beschreibung))

    def test_mehr_bauteile_als_plaetze_werden_uebernommen(self):
        """
        Mehr Bauteile als Plaetze -- ein Speicher mit vier: die Rechnung
        stellt ihn auf das Projekt ein, und das zweite Mal kommen alle aus ihm.
        """
        beschreibung = projekt_mit_zwei_platten()
        alle = bauteile(beschreibung)
        self.assertGreater(alle, 4)
        with mock.patch.object(speicher, "LOESUNGEN", speicher.Ergebnisspeicher(plaetze=4)):
            rechnen(beschreibung, frisch=True)
            speicher.LOESUNGEN.treffer = speicher.LOESUNGEN.fehlgriffe = 0
            rechnen(beschreibung, frisch=False)
            self.assertEqual((speicher.LOESUNGEN.treffer, speicher.LOESUNGEN.fehlgriffe), (alle, 0))

    def test_eine_geloeschte_platte_raeumt_ihren_platz(self):
        beschreibung = projekt_mit_zwei_platten()
        rechnen(beschreibung, frisch=True)
        self.assertEqual(speicher.LOESUNGEN.belegt, bauteile(beschreibung))
        beschreibung["querschnitte"].pop()
        rechnen(beschreibung, frisch=False)
        self.assertEqual(speicher.LOESUNGEN.belegt, bauteile(beschreibung))

    def test_eine_rueckverfolgung_fuellt_den_speicher_nicht(self):
        """
        Ein Teillauf rechnet absichtlich nicht alles. Ihn als ganzes Ergebnis
        aufzubewahren wäre der Weg zu Zahlen, die niemand erklären kann.
        """
        beschreibung = projekt_mit_analysen()
        speicher.LOESUNGEN.leeren()
        speicher.ANALYSEN.leeren()
        antwort = dienst.bearbeite("rechnen", {
            "projekt": beschreibung, "ziele": ["querschnitt.q1.h"]})
        self.assertEqual(antwort.status, 200)
        self.assertEqual(speicher.LOESUNGEN.belegt, 0)
        self.assertEqual(speicher.ANALYSEN.belegt, 0)

    def test_eine_rueckverfolgung_rechnet_keine_bilder(self):
        """
        Das Auge zeigt die Herleitung, ihre Warnungen und die Kurzform. Bis
        2026-12-10 rechnete der Teillauf auch Bilder und Tabellen, mit den
        Werten, die er hatte -- einer Analyse fehlte dann angeblich die
        Bewehrung, weil ihr E_s fehlte.
        """
        antwort = dienst.bearbeite("rechnen", {
            "projekt": projekt_mit_analysen(), "ziele": ["querschnitt.q1.h"]})
        self.assertEqual(antwort.status, 200, antwort.daten)
        self.assertLessEqual({"protokoll", "warnungen", "kurzform", "fehlende"}, set(antwort.daten))
        self.assertFalse({"spannungsanalysen", "zeichendaten", "linien"} & set(antwort.daten))


class TestAnalysenAusDemSpeicher(unittest.TestCase):
    """
    Die Spannung-Dehnung-Analysen eines Bauteils gelten, solange sein Abdruck
    derselbe ist -- wie seine Nachweise. Bis 2026-10-18 rechnete jede Rechnung
    alle neu: am Prüfprojekt zwei Drittel jeder Rechnung, auch nach einer
    Änderung an einem Bauteil ohne Analyse.
    """

    #: Änderungen, nach denen warm und kalt dasselbe herauskommen muss.
    AENDERUNGEN = [
        ("gar nichts", lambda d: None),
        ("Dicke der Platte ohne Analyse", lambda d: d["querschnitte"][1].__setitem__("h", 330)),
        ("Dicke der Platte mit Analysen", lambda d: d["querschnitte"][0].__setitem__("h", 320)),
        ("Moment einer Analyse",
         lambda d: d["querschnitte"][0]["spannungsfaelle"][0].__setitem__("M_Ed", 75.0)),
        ("Betonsorte", lambda d: (d["materialien"][0].__setitem__("sorte", "C25/30"),
                                  d["materialien"][0].__setitem__("name", "C25/30"))),
        ("ein Stab im Unterzug", lambda d: (
            d["querschnittsanalysen"][0]["knoten"].append({"kennung": "K99", "y": 150.0, "z": 300.0}),
            d["querschnittsanalysen"][0]["staebe"].append(
                {"kennung": "S99", "knoten": "K99", "durchmesser": 16.0, "stahl": "s1"}))),
        ("die Analysen der Platte fallen weg",
         lambda d: d["querschnitte"][0].__setitem__("spannungsfaelle", [])),
    ]

    def test_jede_aenderung_liefert_mit_und_ohne_speicher_dasselbe(self):
        beschreibung = projekt_mit_analysen()
        rechnen(beschreibung, frisch=True)
        for name, aendern in self.AENDERUNGEN:
            aendern(beschreibung)
            mit = rechnen(beschreibung, frisch=False)
            ohne = rechnen(beschreibung, frisch=True)
            with self.subTest(aenderung=name):
                self.assertEqual(mit.status, 200)
                self.assertEqual(als_text(mit), als_text(ohne))
            rechnen(beschreibung, frisch=False)

    def test_unveraendert_kommen_alle_aus_dem_speicher(self):
        self.assertEqual(analysen_zaehlen(projekt_mit_analysen(), lambda d: None), (2, 0))

    def test_ein_bauteil_ohne_analyse_rechnet_keine_neu(self):
        def aendern(d):
            d["querschnitte"][1]["h"] = 330
            d["grundbrueche"][0]["q_Ed"] = 5.0
        self.assertEqual(analysen_zaehlen(projekt_mit_analysen(), aendern), (2, 0))

    def test_eine_geaenderte_analyse_rechnet_nur_ihr_bauteil_neu(self):
        def aendern(d):
            d["querschnitte"][0]["spannungsfaelle"][1]["N_Ed"] = -500.0
        self.assertEqual(analysen_zaehlen(projekt_mit_analysen(), aendern), (1, 1))

    def test_ein_lastfall_rechnet_keine_neu(self):
        def aendern(d):
            d["querschnitte"][0]["kombinationen"][0]["M_Ed"] = 55.0
            d["querschnittsanalysen"][0]["lastfaelle"][0]["M_y_Ed"] = 120.0
        self.assertEqual(analysen_zaehlen(projekt_mit_analysen(), aendern), (2, 0))

    def test_die_lastfaelle_liest_keine(self):
        """
        ``LIEST_NICHT`` stimmt: an jedem Bauteil des Prüfprojekts mit Analysen
        geben sie ohne seine Lastfälle dieselben Daten. Nur die Bilder, nicht
        die Linien: dasselbe Paar, und jede Linie kostet Sekunden.
        """
        geprueft = set()
        for voll, eintrag in ((p, e) for p in (
                                  pruefprojekt(), Projekt.aus_dict(projekt_mit_analysen()))
                              for e in p.querschnitte + p.querschnittsanalysen):
            eintrag.spannungsfaelle = [f for f in eintrag.spannungsfaelle if f.art.linie is None]
            felder = [f for f in LIEST_NICHT if getattr(eintrag, f, None)]
            if not eintrag.spannungsfaelle or not felder:
                continue
            mit = voll.nur(eintrag.kennung)
            ohne = copy.deepcopy(mit)
            kopie = next(e for e in ohne.bauteile() if e.kennung == eintrag.kennung)
            for feld in felder:
                setattr(kopie, feld, getattr(type(eintrag)("x", "leer"), feld))
            with self.subTest(bauteil=eintrag.name, felder=felder):
                a, b = (rechnen(p.als_dict(), frisch=True).daten["spannungsanalysen"]
                        for p in (mit, ohne))
                self.assertTrue(a)
                self.assertEqual(a, b)
            geprueft.update(felder)
        self.assertLessEqual({"lastfaelle", "kombinationen"}, geprueft)

    def test_ein_geaendertes_material_rechnet_alle_neu(self):
        def aendern(d):
            d["materialien"][0]["sorte"] = d["materialien"][0]["name"] = "C25/30"
        self.assertEqual(analysen_zaehlen(projekt_mit_analysen(), aendern), (0, 2))

    def test_ein_bauteil_ohne_analysen_raeumt_seinen_platz(self):
        beschreibung = projekt_mit_analysen()
        rechnen(beschreibung, frisch=True)
        self.assertEqual(speicher.ANALYSEN.belegt, 2)
        beschreibung["querschnitte"][0]["spannungsfaelle"] = []
        antwort = rechnen(beschreibung, frisch=False)
        self.assertEqual(speicher.ANALYSEN.belegt, 1)
        self.assertEqual(list(antwort.daten["spannungsanalysen"]), ["a1"])


def projekt_mit_system() -> dict:
    """
    Der Einfeldträger der Stellen (:func:`tests.test_aus_system.mit_system`):
    die Analyse «Träger» ist Querschnitt seines Stabs und nimmt zugleich
    dessen Stellen. Dazu eine Platte, die das System nicht liest.
    """
    from tests.test_aus_system import mit_system

    p, _, _ = mit_system()
    p.platte("Decke", h=200, x=[10, 10])
    return p.als_dict()


def _hoeherer_traeger(d: dict) -> None:
    """Die obere Kante der Analyse von 600 auf 650 mm: andere Querschnittswerte für das System."""
    for knoten in d["querschnittsanalysen"][0]["knoten"][2:4]:
        knoten["z"] = 650.0


def _mehr_last(d: dict) -> None:
    d["balkensysteme"][0]["linien"][0]["lasten"][0]["wert_a"] = 20.0


class TestBefundeAusDemSpeicher(unittest.TestCase):
    """
    Eine Analyse, die ihre Lastfälle aus einem Balkensystem nimmt, liest
    dessen Befund schon beim Bauen. Bis 2026-12-03 rechnete ihn jede Anfrage
    vor; jetzt kommt er aus dem Speicher, solange das System und was es
    liest dasselbe ist (Benutzer: «Ergebnis merken»).
    """

    #: Je Änderung, ob der Befund danach aus dem Speicher kommt.
    AENDERUNGEN = [
        ("gar nichts", lambda d: None, True),
        ("die Dicke der Platte", lambda d: d["querschnitte"][0].__setitem__("h", 240), True),
        ("eine Last des Systems", _mehr_last, False),
        ("die Zeichnung der Analyse", _hoeherer_traeger, False),
        ("die Betonsorte", lambda d: (d["materialien"][0].__setitem__("sorte", "C25/30"),
                                      d["materialien"][0].__setitem__("name", "C25/30")), False),
    ]

    def test_mit_und_ohne_speicher_dasselbe(self):
        beschreibung = projekt_mit_system()
        rechnen(beschreibung, frisch=True)
        for name, aendern, aus_dem_speicher in self.AENDERUNGEN:
            speicher.BEFUNDE.treffer = speicher.BEFUNDE.fehlgriffe = 0
            aendern(beschreibung)
            mit = rechnen(beschreibung, frisch=False)
            gezaehlt = (speicher.BEFUNDE.treffer, speicher.BEFUNDE.fehlgriffe)
            ohne = rechnen(beschreibung, frisch=True)
            with self.subTest(aenderung=name):
                self.assertEqual(mit.status, 200, mit.daten)
                self.assertEqual(gezaehlt, (1, 0) if aus_dem_speicher else (0, 1))
                self.assertEqual(als_text(mit), als_text(ohne))
            rechnen(beschreibung, frisch=False)

    def test_die_analyse_nimmt_wirklich_stellen(self):
        """Sonst prüfte der Vergleich oben nichts: ohne Stellen fragt niemand nach dem Befund."""
        antwort = rechnen(projekt_mit_system(), frisch=True)
        self.assertTrue(any("GZT, L1 bei x = 3.00 m" in str(u.get("fall")) for u in antwort.daten["urteile"]))


class TestBilderAusDemSpeicher(unittest.TestCase):
    """
    Die Bilder lesen die Befunde der Lösung, nicht die Rechenobjekte. Aus dem
    Speicher müssen sie dieselben sein wie frisch gerechnet -- obwohl jede
    Anfrage den Aufbau neu baut und keines seiner Objekte je gerechnet hat.
    """

    ANFRAGEN = [
        ("analysediagramme", {"kennung": "a1"}),
        ("zeichnung", {"kennung": "r1", "fall": "GZT"}),
    ]

    def test_warm_wie_kalt(self):
        beschreibung = projekt_mit_zwei_platten()
        for art, rumpf in self.ANFRAGEN:
            rumpf = {"projekt": beschreibung, **rumpf}
            speicher.LOESUNGEN.leeren()
            speicher.DIAGRAMME.leeren()
            kalt = dienst.bearbeite(art, copy.deepcopy(rumpf))
            rechnen(beschreibung, frisch=True)
            speicher.DIAGRAMME.leeren()
            speicher.LOESUNGEN.treffer = 0
            warm = dienst.bearbeite(art, copy.deepcopy(rumpf))
            with self.subTest(anfrage=art):
                self.assertEqual(speicher.LOESUNGEN.treffer, 1)    # wirklich aus dem Speicher
                self.assertEqual(kalt.status, 200)
                self.assertEqual(als_text(warm), als_text(kalt))


class TestDiagrammeAusDemSpeicher(unittest.TestCase):
    """
    Die Oberfläche fragt nach jeder Änderung am Projekt neu nach den
    Diagrammen einer Querschnittsanalyse, gleich wo sie war. Ob sich für die
    Analyse etwas geändert hat, sagt erst ihr Abdruck: eine andere Platte
    nicht, ihr Lastfall, der Schnitt und ein Material schon.
    """

    def fragen(self, beschreibung, schnitt=None):
        rumpf = {"projekt": copy.deepcopy(beschreibung), "kennung": "a1"}
        if schnitt:
            rumpf["schnitt"] = schnitt
        antwort = dienst.bearbeite("analysediagramme", rumpf)
        self.assertEqual(antwort.status, 200, antwort.daten)
        return antwort

    def zaehlen(self, aendern, schnitt=None):
        """Warm gefragt, geändert, nochmals: Treffer und Fehlgriffe des Speichers beim zweiten Mal."""
        beschreibung = projekt_mit_zwei_platten()
        speicher.DIAGRAMME.leeren()
        self.fragen(beschreibung)
        speicher.DIAGRAMME.treffer = speicher.DIAGRAMME.fehlgriffe = 0
        aendern(beschreibung)
        self.fragen(beschreibung, schnitt)
        return speicher.DIAGRAMME.treffer, speicher.DIAGRAMME.fehlgriffe

    def test_eine_andere_platte_aendert_nichts(self):
        self.assertEqual(self.zaehlen(lambda d: d["querschnitte"][1].__setitem__("h", 320)), (1, 0))

    def test_ein_lastfall_der_analyse_fragt_neu(self):
        def aendern(d):
            d["querschnittsanalysen"][0]["lastfaelle"][0]["N_Ed"] -= 10.0
        self.assertEqual(self.zaehlen(aendern), (0, 1))

    def test_ein_anderer_schnitt_fragt_neu(self):
        self.assertEqual(self.zaehlen(lambda d: None, {"fest": "M_z", "wert": 5.0}), (0, 1))

    def test_ein_material_fragt_neu(self):
        def aendern(d):
            d["materialien"][0].update(sorte="C25/30", name="C25/30")
        self.assertEqual(self.zaehlen(aendern), (0, 1))

    def test_aus_dem_speicher_wie_frisch(self):
        beschreibung = projekt_mit_zwei_platten()
        speicher.DIAGRAMME.leeren()
        kalt = self.fragen(beschreibung)
        warm = self.fragen(beschreibung)
        self.assertEqual(als_text(warm), als_text(kalt))


class TestAbdruck(unittest.TestCase):
    def test_gleiche_beschreibung_gleicher_abdruck(self):
        d = projekt_mit_zwei_platten()
        self.assertEqual(speicher.abdruck(d, "q1"),
                         speicher.abdruck(copy.deepcopy(d), "q1"))

    def test_jedes_feld_der_platte_faellt_auf(self):
        """
        Der Abdruck muss **jede** Änderung sehen. Eine, die er übersieht,
        lässt das Bauteil als unverändert gelten und liefert stillschweigend
        eine alte Zahl -- von allen Fehlern der schlimmste.

        Darum keine Auswahl von Proben, sondern alle Felder der Datenklasse.
        Ein neues Feld ist damit automatisch mitgeprüft; vergessen kann man es
        nicht mehr.
        """
        for feld in dataclasses.fields(QuerschnittEintrag):
            if feld.name == "kennung":
                continue                       # die ist der Schlüssel selbst
            eintrag = QuerschnittEintrag.aus_dict(
                projekt_mit_zwei_platten()["querschnitte"][0])
            vorher = speicher.abdruck({"querschnitte": [eintrag.als_dict()],
                                       "materialien": []}, "q1")
            setattr(eintrag, feld.name, _anders(getattr(eintrag, feld.name)))
            nachher = speicher.abdruck({"querschnitte": [eintrag.als_dict()],
                                        "materialien": []}, "q1")
            with self.subTest(feld=feld.name):
                self.assertNotEqual(nachher, vorher)

    def test_auch_das_material_faellt_auf(self):
        d = projekt_mit_zwei_platten()
        vorher = speicher.abdruck(d, "q1")
        d["materialien"][0]["ueberschreibungen"] = {"f_ck": 33.0}
        self.assertNotEqual(speicher.abdruck(d, "q1"), vorher)

    def test_eine_andere_platte_aendert_den_abdruck_nicht(self):
        """Genau das ist der Punkt der Übung."""
        d = projekt_mit_zwei_platten()
        vorher = speicher.abdruck(d, "q1")
        d["querschnitte"][1]["h"] = 400
        self.assertEqual(speicher.abdruck(d, "q1"), vorher)


class TestPlaetze(unittest.TestCase):
    def test_der_speicher_waechst_nicht_ohne_ende(self):
        s = speicher.Ergebnisspeicher(plaetze=2)
        for i in range(5):
            s.merken("P", f"q{i}", "a", Loesung())
        self.assertEqual(s.belegt, 2)
        self.assertIsNone(s.hole("P", "q0", "a"))
        self.assertIsNotNone(s.hole("P", "q4", "a"))

    def test_ein_projekt_hat_platz_fuer_alle_seine_bauteile(self):
        """
        Mehr Bauteile als Plätze: bis 2026-12-03 verdrängte eines das
        andere, und eine Rechnung traf nie.
        """
        s = speicher.Ergebnisspeicher(plaetze=2)
        kennungen = [f"q{i}" for i in range(5)]
        s.aufraeumen("P", kennungen)
        for kennung in kennungen:
            s.merken("P", kennung, "a", Loesung())
        self.assertEqual(s.belegt, 5)
        self.assertTrue(all(s.hole("P", k, "a") is not None for k in kennungen))

    def test_nach_einem_grossen_projekt_wird_er_wieder_klein(self):
        """Ein kleines Projekt nimmt nur so viele Plätze, wie er bei der Geburt hatte."""
        s = speicher.Ergebnisspeicher(plaetze=2)
        gross = [f"q{i}" for i in range(5)]
        s.aufraeumen("Gross", gross)
        for kennung in gross:
            s.merken("Gross", kennung, "a", Loesung())
        s.aufraeumen("Klein", ["q1"])
        s.merken("Klein", "q1", "a", Loesung())
        self.assertEqual(s.belegt, 2)
        self.assertIsNotNone(s.hole("Klein", "q1", "a"))
        self.assertIsNotNone(s.hole("Gross", "q4", "a"))     # der jüngste bleibt

    def test_aufraeumen_laesst_die_anderen_projekte(self):
        """Eine gelöschte Platte im einen Projekt nimmt dem anderen seine nicht."""
        s = speicher.Ergebnisspeicher()
        for projekt in ("Wohnhaus", "Halle"):
            for kennung in ("q1", "q2"):
                s.merken(projekt, kennung, "a", Loesung())
        s.aufraeumen("Wohnhaus", ["q1"])
        self.assertIsNone(s.hole("Wohnhaus", "q2", "a"))
        self.assertIsNotNone(s.hole("Wohnhaus", "q1", "a"))
        self.assertIsNotNone(s.hole("Halle", "q2", "a"))


class TestZweiProjekte(unittest.TestCase):
    """
    Zwei Projekte mit denselben Kennungen -- jedes zählt von q1 an. Gerechnet
    wird abwechselnd, wie beim Wechsel in der Oberfläche: jedes behält seine
    Plätze, und keines bekommt die Zahlen des anderen.
    """

    def test_abwechselnd_gerechnet_aus_dem_speicher_und_richtig(self):
        wohnhaus = projekt_mit_zwei_platten()
        halle = copy.deepcopy(wohnhaus)
        halle["name"] = "Halle"
        halle["querschnitte"][0]["h"] = 340
        speicher.LOESUNGEN.leeren()
        for beschreibung in (wohnhaus, halle):
            rechnen(beschreibung, frisch=False)
        for beschreibung in (wohnhaus, halle):
            speicher.LOESUNGEN.treffer = speicher.LOESUNGEN.fehlgriffe = 0
            warm = rechnen(beschreibung, frisch=False)
            with self.subTest(projekt=beschreibung["name"]):
                self.assertEqual(speicher.LOESUNGEN.fehlgriffe, 0)
                self.assertGreater(speicher.LOESUNGEN.treffer, 0)
                self.assertEqual(als_text(warm), als_text(rechnen(beschreibung, frisch=True)))
                # Kalt gerechnet ist der Speicher leer: das andere wieder auffüllen.
                rechnen(halle if beschreibung is wohnhaus else wohnhaus, frisch=False)


class TestMitgebrachteWerte(unittest.TestCase):
    """Das Mittel, mit dem mehrere Läufe zu einer Herleitung werden."""

    def test_ein_mitgebrachter_wert_wird_nicht_erneut_hergeleitet(self):
        aufbau = Projekt.beispiel().aufbauen()
        ziel = aufbau.materialziele()[0]
        einmal = aufbau.werk.loese(ziel)
        self.assertTrue(einmal.protokoll.bloecke)

        nochmal = aufbau.werk.loese(ziel, bekannt=einmal.werte)
        self.assertEqual(nochmal.protokoll.bloecke, [])
        # Und er steht auch nicht in der Loesung: sie haelt fest, was dieser
        # Lauf gerechnet hat -- den mitgebrachten hat der Aufrufer schon.
        self.assertEqual(nochmal.werte, {})
        self.assertFalse(nochmal.nicht_berechenbar)


if __name__ == "__main__":
    unittest.main()
