"""
Die Ausgänge in der Sprache (Schritt 6.3): der Rechendienst, der Server, die
Konsole der App «Python», die Berichte, ``Ergebnis`` und der Zugang für
Claude. Übersetzt ist noch kaum etwas; die Prüfsprache «xx» setzt jeden Satz,
der durch eine Vorlage geht, in ‹…› -- so zeigt sie, dass die Sprache
ankommt. Das Deutsche ändert sich dabei um kein Byte.
"""

import asyncio
import dataclasses
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from opencivil.bericht import konsole
from opencivil.bericht.formelsammlung import formelname, in_sammlung
from opencivil.bericht.latex_dokument import BABEL, als_tex
from opencivil.bericht.markdown import als_markdown
from opencivil.core import sprache
from opencivil.core.einheiten import M
from opencivil.core.protokoll import HinweisArt, HinweisBlock, TabellenBlock, uebersetzt
from opencivil.core.sprache import SPRACHEN, T, auf, vorgabe, vorgabe_setzen
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.konsole import dienst as konsolendienst
from opencivil.mcp import server as mcp_server
from opencivil.programm import pfade
from opencivil.projekt import Projekt, beispielsammlung
from opencivil.web import dienst
from opencivil.web.loesungsdaten import TAFEL
from opencivil.web.anfrage import Anfrage, DienstFehler, Sprache


def rumpf(**zusatz):
    return json.dumps({"projekt": Projekt.beispiel().als_dict(), **zusatz})


class TestDeutschBleibt(unittest.TestCase):
    """Dieselbe Rechnung erst in der Prüfsprache, dann deutsch: das Deutsche ist gleich."""

    def test_byte_fuer_byte(self):
        for name, anfrage in (("rechnen", rumpf()), ("rechnen", rumpf(ziele=["beton.b1.f_cd"])),
                              ("bericht", rumpf()), ("katalog", "{}")):
            with self.subTest(name=name, anfrage=anfrage[-40:]):
                vorher = dienst.bearbeite_json(name, anfrage)
                dienst.bearbeite_json(name, anfrage, "xx")
                self.assertEqual(dienst.bearbeite_json(name, anfrage), vorher)

    def test_die_pruefsprache_kommt_an(self):
        """Was durch eine Vorlage geht, steht in ‹…› -- etwa die Art eines Hinweises."""
        daten = json.loads(dienst.bearbeite_json("rechnen", rumpf(), "xx"))["daten"]
        titel = {b["beschriftung"] for b in daten["protokoll"] if b["art"] == "hinweis"}
        self.assertLessEqual(titel, {"‹Hinweis›", "‹Warnung›", "‹Annahme›"})
        self.assertTrue(titel)
        bericht = json.loads(dienst.bearbeite_json("bericht", rumpf(), "xx"))["daten"]
        self.assertIn("**‹Hinweis›:**", bericht["markdown"])
        self.assertIn(r"\hinweis{‹Hinweis›}", bericht["tex"])


class TestKennungenBleiben(unittest.TestCase):
    """
    Worauf eine Antwort zeigt und wonach die Seite wählt, ist in jeder Sprache
    dasselbe (Schritt 6.4): Kennungen, Schlüssel, Namen der Formelseiten.
    """

    #: Die Felder einer Antwort, die etwas bezeichnen, statt es zu sagen.
    KENNUNGEN = ("id", "raum", "wert_id", "namensraum", "formelseite", "schluessel", "kennung",
                 "feld")

    def test_in_jeder_antwort(self):
        """Dieselbe Anfrage deutsch und in der Prüfsprache: jede Kennung gleich, jede da."""
        gesehen = set()

        def vergleichen(de, xx, pfad):
            if isinstance(de, dict):
                self.assertEqual(de.keys(), xx.keys(), pfad)
                for k in de:
                    if k in self.KENNUNGEN and isinstance(de[k], str):
                        self.assertEqual(xx[k], de[k], f"{pfad}.{k}")
                        gesehen.add(k)
                    vergleichen(de[k], xx[k], f"{pfad}.{k}")
            elif isinstance(de, list):
                self.assertEqual(len(de), len(xx), pfad)
                for i, (a, b) in enumerate(zip(de, xx)):
                    vergleichen(a, b, f"{pfad}[{i}]")

        for name, anfrage in (("rechnen", rumpf()), ("bericht", rumpf()), ("katalog", "{}"),
                              ("sandboxbeispiele", '{"liste": "querschnitte"}')):
            with self.subTest(name=name):
                vergleichen(*(json.loads(dienst.bearbeite_json(name, anfrage, s))["daten"]
                              for s in ("de", "xx")), name)
        self.assertEqual(gesehen, set(self.KENNUNGEN))

    def test_eine_gruppe_der_maske(self):
        """Ihr Titel ist ein Satz, ihr Schlüssel bleibt der deutsche Titel."""
        gruppe = Gruppe(T("Platte"), lambda: (Feld("h", "h", M, "Dicke"),))
        d = auf(gruppe.als_dict({}), "xx")
        self.assertEqual((d["schluessel"], d["titel"]), ("Platte", "‹Platte›"))
        self.assertIs(type(gruppe.als_dict({})["schluessel"]), str)

    def test_ein_beispiel_der_sandbox(self):
        """Angeboten mit übersetztem Titel, geladen nach dem deutschen."""
        erstes = beispielsammlung.SAMMLUNG["querschnitte"][0]
        als_satz = dataclasses.replace(erstes, titel=T(erstes.titel))
        with mock.patch.dict(beispielsammlung.SAMMLUNG, {"querschnitte": (als_satz,)}):
            angebot = auf(beispielsammlung.angebot("querschnitte"), "xx")[0]
            self.assertEqual((angebot["schluessel"], angebot["titel"]),
                             (erstes.titel, f"‹{erstes.titel}›"))
            projekt = Projekt.neu()
            projekt.sandboxen_anlegen()
            geladen = beispielsammlung.laden(projekt, "querschnitte", angebot["schluessel"])
        self.assertIn("querschnitte", geladen.sandboxen)


class TestDienst(unittest.TestCase):

    def test_eine_unbekannte_sprache_ist_eine_falsche_anfrage(self):
        antwort = dienst.bearbeite("katalog", {}, "tlh")
        self.assertEqual(antwort.status, 400)
        self.assertEqual(antwort.daten["fehler"], "Die Sprache «tlh» kennt das Werkzeug nicht.")

    def test_die_sprache_steht_nie_im_rumpf(self):
        antwort = dienst.bearbeite("rechnen", json.loads(rumpf(sprache="fr")))
        self.assertEqual(antwort.status, 400)
        self.assertIn("kennt «sprache» nicht", antwort.daten["fehler"])

    def test_ein_fehler_kommt_in_der_sprache(self):
        def probe() -> dict:
            raise DienstFehler(409, T("und"), wer=T("oder"))

        with mock.patch.dict(dienst.ANFRAGEN, {"probe": Anfrage.aus(probe)}):
            antwort = dienst.bearbeite("probe", {}, "xx")
            self.assertEqual((antwort.status, antwort.daten["fehler"], antwort.daten["wer"]),
                             (409, "‹und›", "‹oder›"))
            self.assertEqual(dienst.bearbeite("probe", {}).daten["fehler"], "und")

    def test_eine_anfrage_bekommt_die_sprache_als_parameter(self):
        def probe(zahl: int = 0, sprache: Sprache = "de") -> dict:
            return {"zahl": zahl, "sprache": sprache}

        anfrage = Anfrage.aus(probe)
        self.assertEqual([f.name for f in anfrage.felder], ["zahl"])
        self.assertEqual(anfrage({"zahl": 2}, "fr"), {"zahl": 2, "sprache": "fr"})
        self.assertEqual(anfrage({}), {"zahl": 0, "sprache": "de"})
        with self.assertRaises(DienstFehler):
            anfrage({"sprache": "fr"})


class TestBloecke(unittest.TestCase):

    def test_ein_hinweis_traegt_seinen_titel(self):
        block = HinweisBlock(text=T("und"), art=HinweisArt.ANNAHME)
        self.assertEqual(block.beschriftung, "Annahme")
        self.assertIs(uebersetzt(block, "de"), block)
        self.assertEqual(uebersetzt(block, "xx"),
                         HinweisBlock(text="‹und›", art=HinweisArt.ANNAHME,
                                      beschriftung="‹Annahme›"))
        self.assertEqual(HinweisBlock("x", beschriftung="Eigen").beschriftung, "Eigen")

    def test_jedes_feld_wird_uebersetzt(self):
        block = TabellenBlock(kopf=[T("und"), "h"], zeilen=[[T("oder"), "1"]], titel=T("und"))
        self.assertEqual(uebersetzt(block, "xx"),
                         TabellenBlock(kopf=["‹und›", "h"], zeilen=[["‹oder›", "1"]],
                                       titel="‹und›"))


class TestBerichte(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.ergebnis = Projekt.beispiel().rechnen()

    def test_markdown_und_text(self):
        e = self.ergebnis
        for bericht in (als_markdown(e.loesung, aufbau=e.aufbau, sprache="xx"),
                        konsole.als_text(e.loesung, aufbau=e.aufbau, sprache="xx")):
            with self.subTest(bericht=bericht[:30]):
                self.assertIn("‹Hinweis›", bericht)

    def test_die_formelseite_bleibt_deutsch(self):
        """Ihr Name kommt aus dem deutschen Titel, in jeder Sprache: das Notizbuch ist deutsch."""
        block = next(b for b in self.ergebnis.loesung.protokoll.nach_abschnitten()
                     if in_sammlung(b) and not b.name and "{" not in b.titel)
        block = dataclasses.replace(block, titel=T(block.titel))
        uebersetzt_ = uebersetzt(block, "xx")
        self.assertIs(uebersetzt_.deutsch, block)
        self.assertIs(block.deutsch, block)
        seite = TAFEL[type(block)](uebersetzt_)
        self.assertEqual(seite["titel"], f"‹{block.titel}›")
        self.assertEqual(seite["formelseite"], formelname(block))

    def test_babel_je_sprache(self):
        e = self.ergebnis
        self.assertEqual(set(BABEL), set(SPRACHEN))
        for kuerzel in (*SPRACHEN, "xx"):
            with self.subTest(sprache=kuerzel):
                tex = als_tex(e.loesung, aufbau=e.aufbau, sprache=kuerzel)
                zeile = BABEL.get(kuerzel, BABEL["de"])
                self.assertIn(zeile, tex)
                self.assertEqual(tex.count("{babel}"), 1)
        self.assertIn(r"\usepackage[ngerman]{babel}", als_tex(e.loesung, aufbau=e.aufbau))
        self.assertIn(r"\frenchsetup{AutoSpacePunctuation=false}",
                      als_tex(e.loesung, aufbau=e.aufbau, sprache="fr"))

    def test_ergebnis_nimmt_die_sprache_oder_die_vorgabe(self):
        self.addCleanup(vorgabe_setzen, "de")
        self.assertNotIn("‹", self.ergebnis.bericht())
        self.assertIn("‹Hinweis›", self.ergebnis.bericht(sprache="xx"))
        vorgabe_setzen("xx")
        self.assertIn("‹Hinweis›", self.ergebnis.bericht())
        self.assertNotIn("‹", self.ergebnis.bericht(sprache="de"))
        with self.assertRaises(ValueError):
            self.ergebnis.markdown(sprache="tlh")


class TestKonsole(unittest.TestCase):

    def test_die_sprache_der_seite_wird_die_vorgabe(self):
        """Im Lauf der Anfrage, wo das Skript rechnet -- und nur dort."""
        gesehen = []
        self.enterContext(mock.patch.object(konsolendienst.SITZUNG, "zuruecksetzen",
                                            lambda: gesehen.append(vorgabe())))

        def zuruecksetzen(*sprache):
            gesehen.clear()
            roh = asyncio.run(konsolendienst.bearbeite_json("zuruecksetzen", "{}", *sprache))
            return json.loads(roh)["status"], gesehen[:]

        self.assertEqual(zuruecksetzen("xx"), (200, ["xx"]))
        self.assertEqual(zuruecksetzen("tlh"), (400, []))
        self.assertEqual(zuruecksetzen(), (200, ["de"]))
        self.assertEqual(vorgabe(), "de")

    def test_jeder_faden_seine_vorgabe(self):
        self.addCleanup(vorgabe_setzen, "de")
        vorgabe_setzen("xx")
        anderswo = []
        faden = threading.Thread(target=lambda: anderswo.append(vorgabe()))
        faden.start()
        faden.join()
        self.assertEqual((vorgabe(), anderswo), ("xx", ["de"]))


class TestClaude(unittest.TestCase):

    def werkzeug(self, server, name, **argumente):
        antwort = server.antwort({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                                  "params": {"name": name, "arguments": argumente}})
        return antwort["result"]["content"][0]["text"]

    def test_die_sitzung_spricht_die_eingestellte_sprache(self):
        gefragt = []
        server = mcp_server.Server(sprache=lambda: gefragt.append(1) or "xx")
        self.werkzeug(server, "datei_neu")
        bericht = self.werkzeug(server, "bericht")
        self.assertIn("‹OpenCivilToolkitSIA – Berechnung nach den Normen des SIA›", bericht)
        self.assertEqual((server.sitzung.sprache, len(gefragt)), ("xx", 2))

    def test_die_sprache_aus_den_einstellungen_des_programms(self):
        with tempfile.TemporaryDirectory() as ordner, \
                mock.patch.object(pfade, "einstellungen", return_value=Path(ordner)):
            datei = Path(ordner) / pfade.EINSTELLUNGEN
            self.assertEqual(mcp_server.eingestellte_sprache(), "de")
            for inhalt, erwartet in (({"sprache": "fr"}, "fr"), ({"sprache": "tlh"}, "de"),
                                     ({"sprache": ["fr"]}, "de"), ({"sprache": "xx"}, "de")):
                with self.subTest(inhalt=inhalt):
                    datei.write_text(json.dumps(inhalt), encoding="utf-8")
                    self.assertEqual(mcp_server.eingestellte_sprache(), erwartet)


class TestSprachen(unittest.TestCase):

    def test_gueltig(self):
        for kuerzel in (*sprache.SPRACHEN, sprache.PRUEFSPRACHE):
            self.assertEqual(sprache.gueltig(kuerzel), kuerzel)
        for falsch in ("tlh", "DE", "", "de-CH", "../de"):
            with self.subTest(falsch=falsch), self.assertRaises(ValueError):
                sprache.gueltig(falsch)


if __name__ == "__main__":
    unittest.main()
