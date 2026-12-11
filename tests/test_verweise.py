"""
Wer worauf zeigt: die Materialien und Querschnitte, die ein Bauteil braucht.

Die Oberfläche fragt den Kern, bevor sie ein Material oder Bauteil löscht
(Dienst ``verweise``). Bis 2026-10-17 hielt sie eine eigene Liste, die den
Bügelstahl nicht kannte -- er liess sich löschen, und der nächste Lauf
scheiterte am Verweis ins Leere.
"""

import unittest

from opencivil.projekt import Projekt
from opencivil.projekt.meldung import ProjektFehler
from opencivil.web import dienst


class TestVerweise(unittest.TestCase):

    def test_der_stahl_der_platte_zaehlt(self):
        """Er gilt für Lagen und Bügel (Benutzer, 2026-10-24)."""
        p = Projekt.beispiel()
        zweiter = p.eigener_stahl()
        p.querschnitte[0].stahl = zweiter.kennung
        self.assertEqual([e.kennung for e in p.verweise(zweiter.kennung)], ["q1"])

    def test_ein_system_zeigt_auf_seine_querschnitte(self):
        p = Projekt.beispiel()
        self.assertEqual([e.kennung for e in p.verweise("a1")],
                         [s.kennung for s in p.balkensysteme])

    def test_was_niemand_braucht(self):
        p = Projekt.beispiel()
        self.assertEqual(p.verweise(p.eigener_beton().kennung), [])
        self.assertEqual(p.verweise("gibtesnicht"), [])

    def test_ueber_den_dienst(self):
        p = Projekt.beispiel()
        antwort = dienst.bearbeite("verweise", {"projekt": p.als_dict(), "kennung": "s1"})
        self.assertEqual(antwort.status, 200)
        self.assertIn({"kennung": "q1", "name": p.querschnitte[0].name},
                      antwort.daten["verweise"])
        ohne = dienst.bearbeite("verweise", {"projekt": p.als_dict()})
        self.assertEqual(ohne.status, 400)


class TestWasserDerBoeschung(unittest.TestCase):
    """
    Eine Böschung braucht ihr Wasser nur, wo es wirkt. Bis 2026-12-03 meldete
    sie es nie: das Wasser liess sich löschen, während Böschungen mit
    Grundwasserspiegel darauf zeigten, und ihre nächste Rechnung zeigte ins
    Leere.
    """

    def test_nur_mit_grundwasser(self):
        """Gezeichnet mit Grundwasserspiegel, unendlich lang mit hangparallelem Wasser."""
        p = Projekt(name="Probe")
        wasser = p.fluessigkeit().kennung
        b = p.boeschung("Hang")
        b.schicht([(0, 0), (10, 0)])
        self.assertEqual(b.wasser, wasser)
        self.assertEqual(b.materialien(), [])
        b.grundwasserspiegel([(0, -1), (10, -1)])
        self.assertEqual(b.materialien(), [wasser])
        b.unendlich_lang()
        self.assertEqual(b.materialien(), [])
        b.unendlich_lang(grundwasser="hangparallel")
        self.assertEqual(b.materialien(), [wasser])

    def test_das_wasser_bleibt(self):
        """Die Böschung mit Grundwasser hält es fest, die trockene nicht -- auch über den Dienst."""
        p = Projekt(name="Probe")
        wasser = p.fluessigkeit().kennung
        p.boeschung("Trocken").schicht([(0, 0), (10, 0)])
        nass = p.boeschung("Nass")
        nass.schicht([(0, 0), (10, 0)])
        nass.grundwasserspiegel([(0, -1), (10, -1)])
        self.assertEqual(p.verweise(wasser), [nass])
        antwort = dienst.bearbeite("verweise", {"projekt": p.als_dict(), "kennung": wasser})
        self.assertEqual(antwort.daten["verweise"], [{"kennung": nass.kennung, "name": "Nass"}])
        with self.assertRaises(ProjektFehler) as fehler:
            p.eintrag_loeschen(wasser)
        self.assertEqual(str(fehler.exception),
                         "Material 'Wasser': bleibt, solange noch darauf zeigt: Böschung 'Nass'.")


if __name__ == "__main__":
    unittest.main()
