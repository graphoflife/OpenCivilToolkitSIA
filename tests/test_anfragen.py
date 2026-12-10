"""
Die Anfragen an den Rechendienst: was die Seite fragt, gibt es im Dienst, mit
den Feldern seiner Unterschrift -- und ein Rumpf, der nicht dazu passt, ist
eine falsche Anfrage.

Bis 2026-12-10 las jede Anfrage ihren Rumpf selbst: ohne «projekt» rechnete
der Dienst still ein leeres Projekt und antwortete mit 200, und die Liste der
Anfragen stand von Hand neben ihnen.
"""

import re
import unittest
from pathlib import Path

from opencivil.projekt import Projekt, beispiele
from opencivil.web import dienst

WURZEL = Path(__file__).resolve().parent.parent

#: Ein Aufruf in api.js: ``ruf('name', { feld, feld, ...auftrag })``.
RUF = re.compile(r"ruf\('(\w+)',\s*\{(.*?)\}\)", re.S)


def rufe_der_seite():
    """Je Aufruf in web/js/api.js: der Name, die Felder und ob weitere dazukommen (``...``)."""
    text = (WURZEL / "web" / "js" / "api.js").read_text(encoding="utf-8")
    for name, inhalt in RUF.findall(text):
        teile = [t.strip() for t in inhalt.split(",") if t.strip()]
        yield name, [t for t in teile if not t.startswith("...")], any(
            t.startswith("...") for t in teile)


def rufe_des_zugangs():
    """Die Anfragen, die der Zugang für Claude stellt (opencivil/mcp)."""
    return {name for datei in (WURZEL / "opencivil" / "mcp").glob("*.py")
            for name in re.findall(r'\bdienst\("(\w+)"', datei.read_text(encoding="utf-8"))}


class TestVertrag(unittest.TestCase):
    """Die Seite fragt nur, was der Dienst kennt, und mit den Feldern, die er nimmt."""

    def test_jede_anfrage_der_seite_gibt_es(self):
        for name, felder, offen in rufe_der_seite():
            with self.subTest(name):
                self.assertIn(name, dienst.ANFRAGEN)
                anfrage = dienst.ANFRAGEN[name]
                self.assertLessEqual(set(felder), {f.name for f in anfrage.felder})
                if not offen:
                    self.assertLessEqual({f.name for f in anfrage.felder if f.noetig}, set(felder))

    def test_jede_anfrage_stellt_jemand(self):
        gerufen = {name for name, _, _ in rufe_der_seite()} | rufe_des_zugangs()
        self.assertEqual(set(dienst.ANFRAGEN) - gerufen, set())
        self.assertIn("bericht", rufe_des_zugangs())


class TestRumpf(unittest.TestCase):
    """Was nicht zur Unterschrift passt, sagt der Dienst mit 400 -- und was nicht passt."""

    def fehler(self, name, rumpf):
        antwort = dienst.bearbeite(name, rumpf)
        self.assertEqual(antwort.status, 400)
        return antwort.daten["fehler"]

    def test_ohne_projekt(self):
        self.assertEqual(self.fehler("rechnen", {}), "Der Anfrage «rechnen» fehlt «projekt».")
        self.assertEqual(self.fehler("zeichnung", {"fall": "GZT"}),
                         "Der Anfrage «zeichnung» fehlen «projekt» und «kennung».")

    def test_ein_feld_das_sie_nicht_kennt(self):
        rumpf = {"projekt": Projekt.beispiel().als_dict(), "kennung": "q1", "fal": "GZT"}
        self.assertEqual(self.fehler("zeichnung", rumpf),
                         "Die Anfrage «zeichnung» kennt «fal» nicht – sie nimmt «projekt», "
                         "«kennung» und «fall».")
        self.assertEqual(self.fehler("katalog", {"sprache": "de"}),
                         "Die Anfrage «katalog» kennt «sprache» nicht – sie nimmt keine.")

    def test_die_falsche_art(self):
        """Eine Zahl als Text wird nicht still zur Zahl."""
        projekt = beispiele.jeder_nachweis()
        system = projekt.balkensysteme[0]
        rumpf = {"projekt": projekt.als_dict(), "kennung": system.kennung, "aktion": "teilen",
                 "linie": system.linien[0].kennung, "stelle": "1.5"}
        self.assertEqual(self.fehler("balkensystem_bearbeiten", rumpf),
                         "In der Anfrage «balkensystem_bearbeiten» muss «stelle» eine Zahl sein, "
                         "nicht \"1.5\".")
        self.assertEqual(self.fehler("rechnen", {"projekt": [1, 2]}),
                         "In der Anfrage «rechnen» muss «projekt» ein Projekt (ein Objekt) sein, "
                         "nicht [1, 2].")
        self.assertEqual(self.fehler("rechnen", {"projekt": {}, "ziele": ["a", 3]}),
                         "In der Anfrage «rechnen» muss «ziele» eine Liste, je Eintrag ein Text "
                         "sein, nicht [\"a\", 3].")

    def test_null_ist_nicht_gesandt(self):
        """JSON kennt kein «undefined»: ``null`` nimmt die Vorgabe, und wo keine ist, fehlt es."""
        leer = Projekt(name="Leer").als_dict()
        self.assertEqual(dienst.bearbeite("rechnen", {"projekt": leer, "ziele": None}).status, 200)
        self.assertEqual(self.fehler("rechnen", {"projekt": None}),
                         "Der Anfrage «rechnen» fehlt «projekt».")

    def test_unbekannte_ziele_auch_als_liste(self):
        """Daran erkennt die Seite einen geloeschten Fall: die Verfolgung endet still."""
        antwort = dienst.bearbeite("rechnen", {"projekt": Projekt.beispiel().als_dict(),
                                               "ziele": ["q1.weg", "q9.weg"]})
        self.assertEqual(antwort.status, 400)
        self.assertEqual(antwort.daten["fehler"], "Unbekannte Ziele: q1.weg, q9.weg")
        self.assertEqual(antwort.daten["unbekannt"], ["q1.weg", "q9.weg"])
        # Andere Fehler tragen nur Meldung und Spur.
        self.assertEqual(set(dienst.bearbeite("rechnen", {}).daten), {"fehler", "spur"})

    def test_aus_python_dasselbe(self):
        """Wer den Dienst in Python fragt, ruft die Anfrage mit einem Rumpf -- gelesen wie jeder."""
        with self.assertRaisesRegex(dienst.DienstFehler, "fehlt «projekt»"):
            dienst.rechnen({})


if __name__ == "__main__":
    unittest.main()
