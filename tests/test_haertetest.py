"""
Extreme Eingaben: was herauskommt, ist eine Zahl oder ein Satz an seinem Ort,
nie ein Abbruch des ganzen Projekts.

Die Fälle sind die, an denen das Werkzeug am 2026-12-21 abbrach oder ohne
Ende rechnete, als jede Zahl des Prüfprojekts auf null, −1, ihr Zehnfaches,
ein Zehntel, eine Million und ein Millionstel gesetzt wurde.
"""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stderr
from unittest import mock

from opencivil.projekt import BAUTEILE
from opencivil.projekt.beispiele import pruefprojekt
from opencivil.web.dienst import bearbeite
from opencivil.web.fundamentdaten import HOECHSTENS_GEZEICHNET

#: Liste, Kennung, Weg zum Feld, Zahl.
FAELLE = (
    ("einzelfundamente", "i1", ("s_y",), 15.0),
    ("einzelfundamente", "i1", ("phi_x",), 1e6),
    ("einzelfundamente", "i1", ("c_u",), 0.0),
    ("einzelfundamente", "i1", ("h",), 0.06),
    ("einzelfundamente", "i2", ("B_x",), 1e6),
    ("einzelfundamente", "i2", ("h",), 1e6),
    ("einzelfundamente", "i3", ("c_u",), 1e6),
    ("streifenfundamente", "l1", ("c_R",), 0.0),
    ("streifenfundamente", "l3", ("s_x",), 12.5),
    ("streifenfundamente", "l3", ("schichten", 0, "d"), 1e6),
    ("streifenfundamente", "l1", ("gamma_phi",), 1e-6),
    ("durchstanzstellen", "d4", ("s_x",), 1e-6),
    ("durchstanzstellen", "d5", ("phi_x",), 140.0),
    ("durchstanzstellen", "d5", ("h",), 1e6),
    ("querschnittsanalysen", "a4", ("stabilitaetsfaelle", 0, "L_K_y"), 0.0),
    ("querschnittsanalysen", "a6", ("stablinien", 0, "teilung"), 1e-6),
    ("mauerwerke", "m4", ("knoten", 0, "x"), 1e6),
    ("pfaehle", "t4", ("t_red",), 1e-6),
    ("setzungen", "w2", ("dz",), 1e-6),
    ("decken", "e1", ("streifenbreite",), 1e-6),
    ("decken", "e2", ("platten", 0, "h"), 1e-6),
)

#: Woran man einen Fehler des Programms in einer Antwort erkennt.
PROGRAMMFEHLER = "ein Fehler des Programms"


def gesetzt(liste, kennung, weg, zahl):
    """Der Eintrag ``kennung`` des Prüfprojekts für sich, ein Feld auf ``zahl``."""
    projekt = pruefprojekt().nur(kennung).als_dict()
    ort = next(e for e in projekt[liste] if e["kennung"] == kennung)
    for stufe in weg[:-1]:
        ort = ort[stufe]
    assert weg[-1] in ort, f"{kennung}: ein Feld {weg[-1]} gibt es nicht."
    ort[weg[-1]] = zahl
    return projekt


class TestExtremeEingaben(unittest.TestCase):
    def test_jede_bekommt_einen_satz_oder_eine_zahl(self):
        for liste, kennung, weg, zahl in FAELLE:
            with self.subTest(eintrag=kennung, feld=weg, zahl=zahl):
                antwort = bearbeite("rechnen", {"projekt": gesetzt(liste, kennung, weg, zahl)})
                self.assertEqual(antwort.status, 200, antwort.daten.get("fehler"))
                for gruende in antwort.daten["unfertige"].values():
                    for unfertig in gruende.values():
                        self.assertNotIn(PROGRAMMFEHLER, unfertig["grund"])


    def test_das_bild_bleibt_klein(self):
        daten = bearbeite("rechnen", {"projekt": gesetzt("einzelfundamente", "i2", ("B_x",),
                                                         1e6)}).daten
        lagen = daten["zeichendaten"]["i2"]["bewehrung"]
        self.assertTrue(lagen)
        for lage in lagen:
            self.assertLessEqual(len(lage.get("punkte", [])), HOECHSTENS_GEZEICHNET)


class TestEinBauteilBrichtAb(unittest.TestCase):
    """Ein Fehler des Programms in einem Bauteil hält nur dieses an."""

    def setUp(self):
        projekt = pruefprojekt()
        self.kennungen = [projekt.setzungen[0].kennung, projekt.pfaehle[0].kennung]
        for art in BAUTEILE:
            setattr(projekt, art.liste, [e for e in getattr(projekt, art.liste)
                                         if e.kennung in self.kennungen])
        self.klein = projekt.als_dict()

    def gerechnet(self, name):
        """``rechnen`` oder ``bericht``, wenn der Einflussfaktor der Setzung abbricht."""
        with mock.patch("opencivil.geotechnik.setzung.einflussfaktor",
                        side_effect=TypeError("erfunden")), redirect_stderr(io.StringIO()) as spur:
            antwort = bearbeite(name, {"projekt": self.klein})
        self.assertEqual(antwort.status, 200, antwort.daten.get("fehler"))
        self.assertIn("erfunden", spur.getvalue(), "die Spur gehört in die Konsole")
        return antwort.daten

    def test_der_rest_rechnet_weiter(self):
        daten = self.gerechnet("rechnen")
        setzung, pfahl = self.kennungen
        grund = daten["unfertige"]["setzungen"][setzung]
        self.assertIn("TypeError: erfunden", grund["grund"])
        self.assertTrue(grund["falsch"])
        self.assertNotIn(pfahl, daten["unfertige"]["pfaehle"])
        self.assertTrue(any(k.startswith(f"pfahl.{pfahl}.") for k in daten["werte"]))

    def test_auch_der_bericht_kommt(self):
        self.assertIn(PROGRAMMFEHLER, self.gerechnet("bericht")["markdown"])


if __name__ == "__main__":
    unittest.main()
