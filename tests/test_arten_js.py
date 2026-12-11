"""
Die Bauteilarten der Oberflaeche (``web/js/arten.js``) gegen den Steckbrief
des Kerns (``BAUTEILE``): Liste, Vorsilbe und Namensraum stehen an beiden
Stellen und muessen gleich sein.

Das Modul wird node als ``data:``-Adresse gegeben (:mod:`tests.node`).
Ohne node wird uebersprungen.
"""

import base64
import unittest
from pathlib import Path

from opencivil.projekt import BAUTEILE
from tests.node import NODE, ausfuehren

WURZEL = Path(__file__).resolve().parents[1]

PROGRAMM = r"""
const m = await import('data:text/javascript;base64,%s');
process.stdout.write(JSON.stringify(m.ARTEN));
"""


@unittest.skipUnless(NODE, "ohne node")
class TestArtenWieImKern(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        modul = base64.b64encode((WURZEL / "web" / "js" / "arten.js").read_bytes()).decode()
        cls.arten = ausfuehren(PROGRAMM % modul)

    def test_dieselben_arten_in_derselben_reihenfolge(self):
        self.assertEqual([a["liste"] for a in self.arten], [art.liste for art in BAUTEILE])

    def test_vorsilbe_namensraum_und_nachweise_wie_im_kern(self):
        for js, kern in zip(self.arten, BAUTEILE):
            with self.subTest(art=kern.name):
                self.assertEqual(js["vorsilbe"], kern.vorsilbe)
                # Die Auswahl nennt eine Bauteilart wie den Anfang ihres
                # Namensraums -- daran grenzt die rechte Tafel ein.
                self.assertEqual(js["art"], kern.raum)
                # Mit Nachweisen zeigt die Zusammenfassung ihre Tabelle, sonst
                # die Uebersicht der App.
                self.assertEqual(js["nachweise"], bool(kern.felder))


if __name__ == "__main__":
    unittest.main()
