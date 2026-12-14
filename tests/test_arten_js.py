"""
Die Bauteilarten der Oberflaeche (``web/js/arten.js``) gegen den Steckbrief
des Kerns (``BAUTEILE``): Liste, Vorsilbe und Namensraum stehen an beiden
Stellen und muessen gleich sein.

Das Modul lädt node aus einer Kopie der Seite (:func:`tests.node.ausfuehren_in_seite`).
Ohne node wird uebersprungen.
"""

import unittest

from opencivil.projekt import BAUTEILE
from tests.node import NODE, ausfuehren_in_seite


PROGRAMM = r"""
const m = await import('./arten.js');
process.stdout.write(JSON.stringify(m.ARTEN));
"""


@unittest.skipUnless(NODE, "ohne node")
class TestArtenWieImKern(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.arten = ausfuehren_in_seite(PROGRAMM)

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
