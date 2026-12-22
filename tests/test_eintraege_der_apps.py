"""
Was «+», ⧉ und × in einer App tun, im Kern (opencivil/projekt/projekt.py):
ein neuer Eintrag heisst «Platte 1», eine Kopie «… (Kopie)», die Kopie der
Sandbox wie ein neuer, die eines Materials ist ein eigenes; gelöscht wird
weder die Sandbox noch, worauf ein Bauteil zeigt. Die Seite fragt den Kern
danach (``eintrag_anlegen`` und die anderen im Dienst); bis 2026-12-11 tat
sie dasselbe ein zweites Mal in JavaScript.
"""

import json
import re
import unittest

from opencivil.mcp.sitzung import Sitzung
from opencivil.projekt import Projekt, ProjektFehler
from opencivil.projekt.namen import kopie_name, naechster_name
from opencivil.projekt.projekt import APPLISTEN, SANDBOX
from opencivil.web import dienst, katalogdaten


def mit_sandboxen():
    projekt = Projekt.beispiel()
    projekt.sandboxen_anlegen()
    return projekt


class TestNamen(unittest.TestCase):

    def test_der_erste_freie(self):
        self.assertEqual(naechster_name("Platte", []), "Platte 1")
        self.assertEqual(naechster_name("Platte", ["Platte 1", "Platte 3"]), "Platte 2")

    def test_eine_kopie_und_noch_eine(self):
        self.assertEqual(kopie_name("Decke", ["Decke"]), "Decke (Kopie)")
        self.assertEqual(kopie_name("Decke", ["Decke", "Decke (Kopie)"]), "Decke (Kopie 2)")

    def test_jede_app_hat_einen_stamm(self):
        """Auch das Projekt: «+» der Projektreihe gibt «Projekt 2», nach dem Stamm im Katalog."""
        self.assertTrue(all(klasse.STAMM for klasse, _ in APPLISTEN.values()))
        self.assertEqual(APPLISTEN["querschnitte"][0].STAMM, "Platte")
        self.assertEqual(katalogdaten.katalog()["neues_projekt"]["stamm"], "Projekt")


class TestAnlegen(unittest.TestCase):

    def test_wie_plus_in_der_app(self):
        projekt = mit_sandboxen()
        vorher = len(projekt.querschnitte)
        neu = projekt.eintrag_anlegen("querschnitte")
        self.assertEqual((neu.name, neu.beton, neu.stahl), ("Platte 1", "b1", "s1"))
        self.assertIs(projekt.querschnitte[-1], neu)
        self.assertEqual(len(projekt.querschnitte), vorher + 1)
        self.assertEqual(projekt.eintrag_anlegen("querschnitte").name, "Platte 2")
        projekt.pruefen()

    def test_jede_kennung_ist_neu(self):
        """Auch nach einem Löschen: die gelöschte kommt nie wieder."""
        projekt = mit_sandboxen()
        erste = projekt.eintrag_anlegen("pfaehle").kennung
        projekt.eintrag_loeschen(erste)
        self.assertNotEqual(projekt.eintrag_anlegen("pfaehle").kennung, erste)

    def test_eine_liste_die_es_nicht_gibt(self):
        with self.assertRaisesRegex(ProjektFehler, "Eine App mit der Liste 'platten' gibt es "
                                                   "nicht. Möglich sind: querschnitte, "):
            Projekt.neu().eintrag_anlegen("platten")

    def test_ein_material_nach_seiner_art(self):
        projekt = Projekt.neu()
        self.assertEqual(projekt.material_anlegen("baustahl", "S355").name, "S355")
        eigen = projekt.material_anlegen("beton", "C30/37", eigen=True)
        self.assertEqual((eigen.name, eigen.sorte, eigen.eigenstaendig), ("BE1", "C30/37", True))
        # GL24h steht schon im neuen Projekt, als h1.
        self.assertEqual(projekt.material_anlegen("holz", "C24").kennung, "h2")
        with self.assertRaisesRegex(ProjektFehler, "Eine Materialart 'glas' gibt es nicht"):
            projekt.material_anlegen("glas", "Floatglas")


class TestKopieren(unittest.TestCase):

    def test_gleich_hinter_dem_original(self):
        projekt = mit_sandboxen()
        original = projekt.querschnitte[1]
        kopie = projekt.eintrag_kopieren(original.kennung)
        self.assertIs(projekt.querschnitte[2], kopie)
        self.assertEqual(kopie.name, f"{original.name} (Kopie)")
        self.assertEqual(kopie.h, original.h)
        self.assertNotEqual(kopie.kennung, original.kennung)
        self.assertEqual(projekt.eintrag_kopieren(original.kennung).name,
                         f"{original.name} (Kopie 2)")

    def test_die_kopie_der_sandbox_ist_ein_gewoehnlicher_eintrag(self):
        projekt = mit_sandboxen()
        kopie = projekt.eintrag_kopieren(projekt.sandboxen["querschnitte"])
        self.assertEqual(kopie.name, "Platte 1")
        self.assertFalse(projekt.ist_sandbox(kopie.kennung))

    def test_ein_material_wird_ein_eigenes(self):
        """Eine Normsorte gibt es nur einmal: die Kopie heisst BE1, mit der Sorte als Vorlage."""
        projekt = mit_sandboxen()
        kopie = projekt.eintrag_kopieren("b1")
        self.assertIs(projekt.materialien[1], kopie)
        self.assertEqual((kopie.kennung, kopie.name, kopie.sorte, kopie.eigenstaendig),
                         ("b2", "BE1", "C30/37", True))
        # Die Kopie eines eigenen nimmt seine Abweichungen mit und heisst wie das nächste.
        kopie.abweichungen["f_ck"] = 33.0
        zweite = projekt.eintrag_kopieren(kopie.kennung)
        self.assertEqual((zweite.name, zweite.abweichungen), ("BE2", {"f_ck": 33.0}))

    def test_eine_kennung_die_es_nicht_gibt(self):
        with self.assertRaisesRegex(ProjektFehler, "Einen Eintrag 'x9' gibt es im Projekt nicht."):
            mit_sandboxen().eintrag_kopieren("x9")


class TestLoeschen(unittest.TestCase):

    def test_ein_eintrag_geht(self):
        projekt = mit_sandboxen()
        kennung = projekt.querschnitte[1].kennung
        self.assertEqual(projekt.eintrag_loeschen(kennung).kennung, kennung)
        self.assertNotIn(kennung, [q.kennung for q in projekt.querschnitte])

    def test_nicht_die_sandbox(self):
        projekt = mit_sandboxen()
        with self.assertRaisesRegex(ProjektFehler, f"Platte '{SANDBOX}': die Sandbox lässt sich "
                                                   f"nicht löschen, nur zurücksetzen."):
            projekt.eintrag_loeschen(projekt.sandboxen["querschnitte"])

    def test_nicht_worauf_ein_bauteil_zeigt(self):
        """Die Meldung nennt, wer darauf zeigt -- mit Namen."""
        with self.assertRaisesRegex(ProjektFehler, r"Material 'C30/37': bleibt, solange noch "
                                                   r"darauf zeigt: Platte 'Decke über EG'"):
            mit_sandboxen().eintrag_loeschen("b1")

    def test_eine_kennung_die_es_nicht_gibt(self):
        with self.assertRaisesRegex(ProjektFehler, "Einen Eintrag 'x9' gibt es im Projekt nicht."):
            mit_sandboxen().eintrag_loeschen("x9")


class TestDienst(unittest.TestCase):
    """
    Die Seite fragt: hinein das Projekt, hinaus das Projekt danach, ganz,
    und die Kennung, die danach gewählt ist. Was nicht geht, sagt der Kern.
    """

    def frage(self, name, projekt, **rumpf):
        return dienst.bearbeite(name, {"projekt": projekt.als_dict(), **rumpf})

    def danach(self, name, projekt, **rumpf):
        antwort = self.frage(name, projekt, **rumpf)
        self.assertEqual(antwort.status, 200, antwort.daten)
        return Projekt.aus_dict(antwort.daten["projekt"]), antwort.daten["kennung"]

    def test_plus_und_die_kennung_kommt_nicht_wieder(self):
        """Der Zähler der Kennungen geht mit dem Projekt hin und her."""
        projekt, erste = self.danach("eintrag_anlegen", mit_sandboxen(), liste="pfaehle")
        self.assertEqual(projekt.pfaehle[-1].kennung, erste)
        projekt, nichts = self.danach("eintrag_loeschen", projekt, kennung=erste)
        self.assertEqual((nichts, [p.kennung for p in projekt.pfaehle].count(erste)), ("", 0))
        _, zweite = self.danach("eintrag_anlegen", projekt, liste="pfaehle")
        self.assertNotEqual(zweite, erste)

    def test_plus_ohne_beton(self):
        """Legt an; was fehlt, sagt die Platte grau (Benutzer, 2026-12-10)."""
        projekt = Projekt.neu()
        projekt.materialien = [m for m in projekt.materialien if m.art != "beton"]
        projekt, kennung = self.danach("eintrag_anlegen", projekt, liste="querschnitte")
        self.assertEqual(projekt.querschnitte[-1].beton, "")
        unfertig = self.frage("rechnen", projekt).daten["unfertige"]["querschnitte"][kennung]
        self.assertEqual(unfertig, {"name": "Platte 1", "falsch": False,
                                    "grund": "Beton: noch kein Material gewählt"})

    def test_ein_material(self):
        projekt, kennung = self.danach("material_anlegen", mit_sandboxen(), art="beton",
                                       sorte="C25/30")
        self.assertEqual(projekt.materialien[-1].kennung, kennung)
        _, eigen = self.danach("material_anlegen", projekt, art="beton", sorte="C25/30",
                               eigen=True)
        self.assertNotEqual(eigen, kennung)
        doppelt = self.frage("material_anlegen", projekt, art="beton", sorte="C25/30")
        self.assertEqual((doppelt.status, doppelt.daten["fehler"][:28]),
                         (400, "'C25/30' steht schon im Proj"))

    def test_kopieren(self):
        projekt = mit_sandboxen()
        original = projekt.querschnitte[1]
        danach, kennung = self.danach("eintrag_kopieren", projekt, kennung=original.kennung)
        self.assertEqual((danach.querschnitte[2].kennung, danach.querschnitte[2].name),
                         (kennung, f"{original.name} (Kopie)"))

    def test_loeschen_was_gebraucht_wird(self):
        antwort = self.frage("eintrag_loeschen", mit_sandboxen(), kennung="b1")
        self.assertEqual(antwort.status, 400)
        self.assertTrue(antwort.daten["fehler"].startswith(
            "Material 'C30/37': bleibt, solange noch darauf zeigt: Platte 'Decke über EG'"))


class TestInDerSprache(unittest.TestCase):
    """
    Was das Werkzeug benennt, heisst in der Sprache dessen, der anlegt
    (Schritt 6.5) -- hier die Prüfsprache, die es in ‹…› setzt. Gespeichert
    wird gewöhnlicher Text: was so heisst, bleibt so.
    """

    def danach(self, name, projekt, **rumpf):
        antwort = dienst.bearbeite(name, {"projekt": projekt.als_dict(), **rumpf}, "xx")
        self.assertEqual(antwort.status, 200, antwort.daten)
        return Projekt.aus_dict(antwort.daten["projekt"]), antwort.daten["kennung"]

    def test_plus_kopieren_und_die_faelle(self):
        projekt, kennung = self.danach("eintrag_anlegen", mit_sandboxen(), liste="querschnitte")
        platte = projekt.querschnitte[-1]
        self.assertEqual((platte.name, platte.kombinationen[0].name),
                         ("‹Platte› 1", "‹Einwirkung› 1"))
        projekt, _ = self.danach("eintrag_anlegen", projekt, liste="querschnitte")
        self.assertEqual(projekt.querschnitte[-1].name, "‹Platte› 2")
        projekt, _ = self.danach("eintrag_kopieren", projekt, kennung=kennung)
        self.assertEqual(projekt.querschnitte[-2].name, "‹Platte› 1‹ (Kopie)›")
        system = projekt.sandboxen["balkensysteme"]
        for _ in range(2):
            projekt, _ = self.danach("lastfall_anlegen", projekt, kennung=system)
        projekt, _ = self.danach("kombination_anlegen", projekt, kennung=system)
        faelle = projekt.bauteil(system)
        # Die Sandbox kam deutsch und bleibt es; nur das Neue heisst in der Prüfsprache.
        self.assertEqual([lf.name for lf in faelle.lastfaelle],
                         ["Eigengewicht", "Auflast", "Nutzlast", "‹Lastfall› 1",
                          "‹Lastfall› 2"])
        self.assertEqual([k.name for k in faelle.kombinationen],
                         ["‹Kombination› 1"])
        projekt, _ = self.danach("sandbox_zuruecksetzen", projekt, liste="balkensysteme")
        self.assertEqual([lf.name for lf in projekt.bauteil(system).lastfaelle],
                         ["‹Eigengewicht›", "‹Auflast›", "‹Nutzlast›"])
        self.assertEqual(projekt.bauteil(system).kombinationen, [])

    def test_die_vorlagen_im_katalog(self):
        """Dieselben Vorlagen wie deutsch, nur jeder vergebene Name markiert."""
        de, xx = (dienst.bearbeite("katalog", {}, s).daten for s in ("de", "xx"))
        markiert = []

        def vergleichen(a, b):
            if isinstance(a, dict):
                for k in a:
                    vergleichen(a[k], b[k])
            elif isinstance(a, list):
                for x, y in zip(a, b):
                    vergleichen(x, y)
            elif a != b:
                self.assertEqual(re.sub("[‹›]", "", b), a)
                markiert.append(b)

        vergleichen({k: de[k] for k in ("vorlagen", "neues_projekt")},
                    {k: xx[k] for k in ("vorlagen", "neues_projekt")})
        self.assertIn("‹Schicht› 1", markiert)
        self.assertIn("‹Projekt›", markiert)

    def test_gespeichert_wird_text(self):
        """Kein Satz im Projekt: die Datei hält, was dasteht, nicht die deutsche Vorlage."""
        projekt = Projekt.neu()
        projekt.sandboxen_anlegen(sprache="xx")
        projekt.eintrag_anlegen("pfaehle", "xx")
        namen = re.findall(r'"name": ("[^"]*")', json.dumps(projekt.als_dict(), ensure_ascii=False))
        self.assertIn('"‹Schicht› 1"', namen)
        for e in projekt.pfaehle:
            self.assertIs(type(e.schichten[0].name), str)
            self.assertIs(type(e.name), str)

    def test_claude_legt_in_seiner_sprache_an(self):
        sitzung = Sitzung(sprache="xx")
        sitzung.neu()
        self.assertEqual(sitzung.projekt.name, "‹Projekt› 1")
        self.assertEqual(sitzung.projekt.bauteil(sitzung.projekt.sandboxen["setzungen"])
                         .schichten[0].name, "‹Schicht› 1")


class TestNur(unittest.TestCase):
    """Ein Bauteil allein -- mit denen, deren Querschnitt es nimmt."""

    def test_ein_system_behaelt_die_analyse_seines_stabs(self):
        projekt = Projekt.beispiel()
        system = projekt.balkensysteme[0]
        self.assertTrue(system.bezuege())
        allein = projekt.nur(system.kennung)
        self.assertEqual({e.kennung for e in allein.bauteile()},
                         {system.kennung, *system.bezuege()})

    def test_die_herleitung_eines_eintrags(self):
        """Der Bericht mit ``nur``: dieses Bauteil, nicht die anderen."""
        projekt = Projekt.beispiel()
        rumpf = {"projekt": projekt.als_dict(), "nur": projekt.grundbrueche[0].kennung}
        text = dienst.bearbeite("bericht", rumpf).daten["markdown"]
        self.assertIn(projekt.grundbrueche[0].name, text)
        self.assertNotIn(projekt.querschnitte[0].name, text)


if __name__ == "__main__":
    unittest.main()
