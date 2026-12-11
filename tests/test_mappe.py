"""
Mehrere Projekte in einer Datei -- die Mappe.

Gerechnet wird je Projekt; die Mappe prüft, was zwischen ihnen gilt, und
öffnet eine Datei mit einem einzelnen Projekt, wie sie bis 2026-11-20
geschrieben wurde, als Mappe mit diesem einen.
"""

import copy
import json
import tempfile
import unittest
from pathlib import Path

from opencivil.material.arten import MATERIALARTEN
from opencivil.projekt import Mappe, Projekt, ProjektFehler
from opencivil.projekt.datenfassung import DATENFASSUNG
from opencivil.web import dienst, katalogdaten


def zwei() -> dict:
    """Das Beispiel und ein neues Projekt «Halle»."""
    return Mappe([Projekt.beispiel(), Projekt.neu("Halle")]).als_dict()


class TestLesen(unittest.TestCase):
    def test_hin_und_zurueck(self):
        roh = zwei()
        self.assertEqual(Mappe.aus_dict(roh).als_dict(), roh)

    def test_ein_einzelnes_projekt_ist_eine_mappe_mit_ihm(self):
        """So stehen die Dateien bis 2026-11-20 da -- ohne Datenfassung, wie alle bis 2026-12-04."""
        alt = Projekt.beispiel().als_dict()
        mappe, angepasst = Mappe.oeffnen(alt)
        self.assertEqual(mappe.als_dict(), {"datenfassung": DATENFASSUNG, "projekte": [alt]})
        self.assertEqual(angepasst, [])

    def test_jedes_projekt_heisst_anders(self):
        roh = zwei()
        roh["projekte"][1]["name"] = roh["projekte"][0]["name"]
        with self.assertRaisesRegex(ProjektFehler, "Das 1. und das 2. Projekt heissen beide"):
            Mappe.aus_dict(roh)

    def test_ohne_namen_geht_es_nicht(self):
        """Am Namen wählt man ein Projekt -- ohne ihn stünde ein leerer Knopf da."""
        roh = zwei()
        roh["projekte"][1]["name"] = " "
        with self.assertRaisesRegex(ProjektFehler, "^Projekt 2: ein Projekt braucht einen Namen"):
            Mappe.aus_dict(roh)

    def test_mindestens_ein_projekt(self):
        with self.assertRaisesRegex(ProjektFehler, "kein Projekt"):
            Mappe.aus_dict({"datenfassung": DATENFASSUNG, "projekte": []})

    def test_ein_fehler_nennt_sein_projekt(self):
        """In jedem Projekt steht vielleicht eine Platte «Decke» -- welche ist gemeint?"""
        roh = zwei()
        platte = copy.deepcopy(roh["projekte"][0]["querschnitte"][0])
        platte["hh"] = 300
        roh["projekte"][1]["querschnitte"] = [platte]
        with self.assertRaisesRegex(
                ProjektFehler, r"^Projekt 'Halle', Platte 'Decke über EG': ein Feld 'hh'"):
            Mappe.aus_dict(roh)
        roh["projekte"][1].update(querschnitte=[], fremd=1)
        with self.assertRaisesRegex(ProjektFehler, r"^Projekt 'Halle': ein Feld 'fremd'"):
            Mappe.aus_dict(roh)

    def test_neben_den_projekten_steht_nichts(self):
        roh = {**zwei(), "auswahl": 1}
        with self.assertRaisesRegex(ProjektFehler, "'auswahl'"):
            Mappe.aus_dict(roh)
        with self.assertRaisesRegex(ProjektFehler, "Liste"):
            Mappe.aus_dict({"datenfassung": DATENFASSUNG, "projekte": {"name": "Halle"}})

    def test_pruefen_wie_beim_lesen(self):
        """Was in Python gebaut ist, geht durch dieselbe Prüfung."""
        mappe = Mappe([Projekt.beispiel(), Projekt.beispiel()])
        with self.assertRaisesRegex(ProjektFehler, "heissen beide"):
            mappe.pruefen()
        mappe.projekte[1].materialien[0].kennung = mappe.projekte[1].materialien[1].kennung
        with self.assertRaisesRegex(ProjektFehler, r"^Projekt 'OCT Projekt': .*dieselbe Kennung"):
            mappe.pruefen()


class TestNeuesProjekt(unittest.TestCase):
    def test_je_materialart_eine_sorte_ohne_bauteile(self):
        """
        So rechnet das erste Bauteil jeder App gleich -- seit 2026-11-27 mit
        jeder Materialart, auch dem Wasser, seit 2026-11-28 mit dem Mauerwerk;
        bis dahin nur C25/30 und B500B.
        """
        projekt = Projekt.neu("Halle")
        self.assertEqual([m.anzeigename for m in projekt.materialien],
                         ["C25/30", "B500B", "S235", "Y1860", "GL24h", "SE 350 G", "Wasser",
                          "MB"])
        self.assertEqual({m.art.value for m in projekt.materialien}, set(MATERIALARTEN))
        self.assertTrue(all(m.ist_normsorte for m in projekt.materialien))
        self.assertEqual(projekt.bauteile(), [])
        projekt.pruefen()

    def test_die_vorlage_der_oberflaeche(self):
        """«+» nimmt sie aus dem Katalog und setzt nur den Namen -- mit den Sandboxen."""
        projekt = Projekt.neu()
        projekt.sandboxen_anlegen()
        neu = katalogdaten.katalog()["neues_projekt"]
        self.assertEqual((neu["vorlage"], neu["stamm"]), (projekt.als_dict(), "Projekt"))


class TestProjektdatei(unittest.TestCase):
    """``Projekt.speichern`` und ``Projekt.laden``: eine Mappe mit einem Projekt."""

    def setUp(self):
        ordner = tempfile.TemporaryDirectory()
        self.addCleanup(ordner.cleanup)
        self.datei = Path(ordner.name) / "halle.json"

    def test_hin_und_zurueck(self):
        projekt = Projekt.beispiel()
        projekt.speichern(self.datei)
        self.assertEqual(json.loads(self.datei.read_text(encoding="utf-8"))["datenfassung"],
                         DATENFASSUNG)
        self.assertEqual(Projekt.laden(self.datei), projekt)

    def test_was_nicht_aufginge_wird_nicht_gespeichert(self):
        with self.assertRaisesRegex(ProjektFehler, "braucht einen Namen"):
            Projekt.neu(" ").speichern(self.datei)
        self.assertFalse(self.datei.exists())

    def test_eine_aeltere_sagt_was_angepasst_ist(self):
        """Ein Pfahl ohne den Schalter für η_a, wie vor dem 2026-11-27: eine Warnung sagt es."""
        alt = Projekt.neu("Halle")
        alt.pfahl("P", stahl="")
        roh = alt.als_dict()
        del roh["pfaehle"][0]["umrechnung"]
        self.datei.write_text(json.dumps(roh), encoding="utf-8")
        with self.assertWarnsRegex(UserWarning, "stammt aus einer älteren Fassung; beim Öffnen "
                                                "angepasst:\n- Projekt 'Halle', Pfahl 'P': η_a"):
            Projekt.laden(self.datei)


class TestDienst(unittest.TestCase):
    def test_gibt_die_mappe_aufgeraeumt_zurueck(self):
        antwort = dienst.bearbeite("mappe_oeffnen", {"mappe": Projekt.beispiel().als_dict()})
        self.assertEqual(antwort.status, 200)
        self.assertEqual([p["name"] for p in antwort.daten["mappe"]["projekte"]],
                         [Projekt.beispiel().name])

    def test_weist_fremde_dateien_ab(self):
        """Wie ein einzelnes Projekt: eine beliebige JSON-Datei ersetzt die Arbeit nicht durch nichts."""
        for fremd in ({}, {"foo": 1}, {"einkaufsliste": ["Brot"]}, [1, 2, 3], "text", None,
                      {"projekte": [{}]}):
            with self.subTest(fremd=fremd):
                self.assertEqual(dienst.bearbeite("mappe_oeffnen", {"mappe": fremd}).status, 400)


if __name__ == "__main__":
    unittest.main()
