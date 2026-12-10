"""
Die Anfrage `zeichnung`: was ein Zeichenfenster nach jeder Änderung vom Kern
bekommt, für jede Art dieselbe -- die Zeichendaten seines Bauteils und, mit
einem Fall, die Bilder darin.

Bis 2026-12-10 hatte jedes Fenster seine eigene Anfrage, und nur Mauerwerk
und Böschung zeigten grau, was einem Bauteil fehlt. Decke, Fachwerkmodell
und Balkensystem antworteten mit einem Fehler, und er stand rot: «Die
Zeichnung ist nicht geprüft: …».
"""

import unittest

from opencivil.projekt import Projekt, beispiele
from opencivil.web import dienst


def zeichnung(rumpf, kennung, fall=""):
    return dienst.bearbeite("zeichnung", {**rumpf, "kennung": kennung, "fall": fall})


def meldungen(daten):
    """Was eine Zeichnung meldet -- ein Balkensystem in seiner Übersicht."""
    return (daten.get("uebersicht") or daten)["meldungen"]


class TestWasFehlt(unittest.TestCase):
    """
    Ein Bauteil, das nicht gebaut wird: seine Zeichnung kommt doch, leer, und
    sagt warum -- grau, was nur fehlt, rot, was falsch ist.
    """

    @classmethod
    def setUpClass(cls):
        p = beispiele.jeder_nachweis()
        # Kein Material rechnet mehr -- jedes Bauteil, das eines nimmt, wartet auf es.
        for m in p.materialien:
            m.abweichungen = {"gibt_es_nicht": 1.0}
        p.fachwerkmodelle[0].rasterweite = -1.0
        cls.projekt = p
        cls.rumpf = {"projekt": p.als_dict()}

    def test_grau_in_jedem_fenster(self):
        p = self.projekt
        for e in (p.balkensysteme[0], p.balkensysteme3d[0], p.decken[0], p.mauerwerke[0],
                  p.boeschungen[0]):
            with self.subTest(e.name):
                antwort = zeichnung(self.rumpf, e.kennung)
                self.assertEqual((antwort.status, antwort.daten["im_fall"]), (200, None))
                (m,) = meldungen(antwort.daten["zeichnung"])
                self.assertRegex(m["text"], r"^Das Material «.+» rechnet nicht – warum, steht bei ihm\.$")
                self.assertEqual((m["elemente"], m["fehler"], m["unfertig"]), ([], False, True))

    def test_rot_was_falsch_ist(self):
        antwort = zeichnung(self.rumpf, self.projekt.fachwerkmodelle[0].kennung)
        self.assertEqual(antwort.status, 200)
        zeichnung_ = antwort.daten["zeichnung"]
        self.assertEqual(meldungen(zeichnung_), [
            {"text": "Rasterweite muss grösser als null sein, angegeben ist -1 m.", "elemente": [],
             "fehler": True, "unfertig": False}])
        # Leer, wie ohne Befund: das Fenster zeichnet nichts vom letzten Mal.
        self.assertEqual((zeichnung_["bereit"], zeichnung_["fachwerk"], zeichnung_["zum_fachwerk"]),
                         (False, None, []))

    def test_bilder_eines_falls_erst_wenn_es_gebaut_ist(self):
        decke = self.projekt.decken[0]
        antwort = zeichnung(self.rumpf, decke.kennung, "GZT")
        self.assertEqual((antwort.status, antwort.daten["fehler"]),
                         (400, f"Decke '{decke.name}': das Material «C30/37» rechnet nicht – warum, "
                               f"steht bei ihm."))


class TestWieDieRechnung(unittest.TestCase):
    def test_der_umriss_eines_deckenstreifens(self):
        """
        Nach einer Rechnung kommt die Zeichnung aus ihrem Zwischenspeicher.
        Bis 2026-12-10 las der Streifen einer Platte dort Breite und Höhe
        aus der Lösung, die nur hatte, was das Balkensystem selbst rechnet:
        sein Umriss war leer.
        """
        p = Projekt.neu()
        decke = p.platte("Decke", h=250)
        s = p.balkensystem("Träger")
        streifen = s.querschnitt_aus("Deckenstreifen", "platte", decke)
        s.linie((0, 0), (5, 0), querschnitt=streifen, material=s.beton(p.materialien[0].kennung))
        s.lager_an((0, 0), "gelenkig")
        s.lager_an((5, 0), "verschieblich")
        rumpf = {"projekt": p.als_dict()}
        gerechnet = dienst.bearbeite("rechnen", dict(rumpf)).daten["zeichendaten"][s.kennung]
        rechteck = [[[0.0, 0.0], [1000.0, 0.0], [1000.0, 250.0], [0.0, 250.0]]]
        self.assertEqual(gerechnet["umrisse"], {streifen.kennung: rechteck})
        self.assertEqual(zeichnung(rumpf, s.kennung).daten["zeichnung"]["umrisse"],
                         {streifen.kennung: rechteck})


class TestFalscheAnfragen(unittest.TestCase):
    def test_eine_kennung_die_es_nicht_gibt(self):
        antwort = zeichnung({"projekt": Projekt(name="Leer").als_dict()}, "e9")
        self.assertEqual((antwort.status, antwort.daten["fehler"]),
                         (400, "Ein Bauteil 'e9' gibt es im Projekt nicht."))

    def test_bilder_je_fall_nur_wo_es_sie_gibt(self):
        """Ein Balkensystem und eine Decke haben sie; eine Wand nicht."""
        p = Projekt(name="Probe")
        p.mauerwerk("MK")
        w = p.wand("Wand")
        antwort = zeichnung({"projekt": p.als_dict()}, w.kennung, "G")
        self.assertEqual((antwort.status, antwort.daten["fehler"]),
                         (400, "«Wand» hat keine Bilder je Fall."))


if __name__ == "__main__":
    unittest.main()
