"""
«+» und × der Lastfälle und Kombinationen eines Bauteils -- Balkensystem,
Decke, Wand --, im Kern (opencivil/projekt/faelle.py) und über den Dienst,
wie die Seite sie anstösst (web/js/lastfaelle.js). Bis 2026-12-11 tat die
Seite das selbst, mit eigenen Namen, Kennungen und Regeln.
"""

import dataclasses
import unittest

from opencivil.projekt import Projekt, ProjektFehler
from opencivil.projekt.faelle import MitFaellen
from opencivil.projekt.feldkatalog import katalogname
from opencivil.projekt.meldung import ort_von
from opencivil.projekt.mauerwerk import Kombinationsart
from opencivil.projekt.projekt import APPLISTEN
from opencivil.web import dienst, katalogdaten


def mit_faellen(projekt):
    """Jedes Bauteil des Projekts mit Lastfällen und Kombinationen."""
    return [e for liste in APPLISTEN for e in getattr(projekt, liste) if isinstance(e, MitFaellen)]


def mit_feld_lastfall(teil):
    """
    Jeder Teil unter ``teil``, der ein Feld ``lastfall`` hat -- gleich in
    welcher Liste: unabhängig von ``alle_lasten`` gesucht.
    """
    for f in dataclasses.fields(teil):
        wert = getattr(teil, f.name)
        if f.name == "lastfall":
            yield teil
        darin = (wert if isinstance(wert, list)
                 else wert.values() if isinstance(wert, dict) else [wert])
        for x in darin:
            if dataclasses.is_dataclass(x) and not isinstance(x, type):
                yield from mit_feld_lastfall(x)


class TestAnlegen(unittest.TestCase):

    def test_ein_lastfall(self):
        system = Projekt.jeder_nachweis().balkensysteme[0]
        neu = system.lastfall_anlegen()
        self.assertEqual((neu.name, neu.eigengewicht), ("Lastfall 1", False))
        self.assertIs(system.lastfaelle[-1], neu)
        self.assertEqual(system.lastfall_anlegen().name, "Lastfall 2")

    def test_eine_kombination_mit_jedem_lastfall(self):
        system = Projekt.jeder_nachweis().balkensysteme[0]
        neu = system.kombination_anlegen()
        self.assertEqual(neu.name, "Kombination 1")
        self.assertEqual(neu.faktoren, {lf.kennung: 1.0 for lf in system.lastfaelle})

    def test_die_kombination_einer_wand_gilt_der_tragsicherheit(self):
        wand = Projekt.jeder_nachweis().mauerwerke[0]
        self.assertIs(wand.kombination_anlegen().art, Kombinationsart.TRAGSICHERHEIT)

    def test_eine_kennung_kommt_nie_wieder(self):
        decke = Projekt.jeder_nachweis().decken[0]
        erste = decke.lastfall_anlegen().kennung
        decke.fall_loeschen(erste)
        self.assertNotEqual(decke.lastfall_anlegen().kennung, erste)


class TestLoeschen(unittest.TestCase):

    def test_mit_dem_lastfall_gehen_seine_beiwerte(self):
        system = Projekt.jeder_nachweis().balkensysteme[0]
        lastfall = system.lastfall_anlegen()
        kombination = system.kombination_anlegen()
        self.assertIs(system.fall_loeschen(lastfall.kennung), lastfall)
        self.assertNotIn(lastfall, system.lastfaelle)
        self.assertNotIn(lastfall.kennung, kombination.faktoren)

    def test_eine_kombination(self):
        system = Projekt.jeder_nachweis().balkensysteme[0]
        kombination = system.kombination_anlegen()
        self.assertIs(system.fall_loeschen(kombination.kennung), kombination)
        self.assertNotIn(kombination, system.kombinationen)

    def test_nicht_solange_eine_last_dazugehoert(self):
        wand = Projekt.jeder_nachweis().mauerwerke[0]
        i, auflast = next((i, lf) for i, lf in enumerate(wand.lastfaelle) if lf.name == "Auflast")
        with self.assertRaises(ProjektFehler) as fehler:
            wand.fall_loeschen(auflast.kennung)
        self.assertEqual(str(fehler.exception), f"{ort_von(wand)}, Lastfall 'Auflast': hat noch "
                                                f"2 Lasten – zuerst diese löschen.")
        self.assertIs(wand.lastfaelle[i], auflast)

    def test_nie_das_eigengewicht(self):
        decke = Projekt.neu().eintrag_anlegen("decken")
        eigengewicht = next(lf for lf in decke.lastfaelle if lf.eigengewicht)
        with self.assertRaisesRegex(ProjektFehler, "das Eigengewicht kommt von selbst und lässt "
                                                   "sich umbenennen, nicht löschen."):
            decke.fall_loeschen(eigengewicht.kennung)

    def test_einen_fall_den_es_nicht_gibt(self):
        with self.assertRaisesRegex(ProjektFehler, "einen Lastfall oder eine Kombination 'LF99' "
                                                   "gibt es nicht."):
            Projekt.jeder_nachweis().decken[0].fall_loeschen("LF99")

    def test_jede_last_zaehlt(self):
        """
        ``alle_lasten`` kennt jede Liste mit Lasten -- eine neue, die dort
        fehlte, liesse ihren Lastfall löschen, und die Last zeigte ins Leere.
        """
        for projekt in (Projekt.beispiel(), Projekt.jeder_nachweis()):
            for bauteil in mit_faellen(projekt):
                with self.subTest(bauteil=bauteil.name):
                    self.assertEqual(sorted(map(id, bauteil.alle_lasten())),
                                     sorted(map(id, mit_feld_lastfall(bauteil))))

    def test_die_seite_zaehlt_auf_denselben_pfaden(self):
        """Die Lasten je Lastfall zählt die Seite nach ``lastorte`` im Katalog: ``LASTEN``."""
        orte = katalogdaten.katalog()["lastorte"]
        bauteile = mit_faellen(Projekt.jeder_nachweis())
        self.assertEqual(set(orte), {katalogname(type(b)) for b in bauteile})
        for bauteil in bauteile:
            self.assertEqual(orte[katalogname(type(bauteil))], list(bauteil.LASTEN))


class TestDienst(unittest.TestCase):
    """Zurück das Projekt danach -- das Bauteil bleibt gewählt; was nicht geht, sagt der Kern."""

    def frage(self, name, projekt, **rumpf):
        return dienst.bearbeite(name, {"projekt": projekt.als_dict(), **rumpf})

    def test_plus(self):
        projekt = Projekt.jeder_nachweis()
        system = projekt.balkensysteme[0]
        for name, liste, neu in (("lastfall_anlegen", "lastfaelle", "Lastfall 1"),
                                 ("kombination_anlegen", "kombinationen", "Kombination 1")):
            with self.subTest(name=name):
                antwort = self.frage(name, projekt, kennung=system.kennung)
                self.assertEqual(antwort.status, 200, antwort.daten)
                danach = Projekt.aus_dict(antwort.daten["projekt"]).bauteil(system.kennung)
                self.assertEqual((antwort.daten["kennung"], getattr(danach, liste)[-1].name),
                                 (system.kennung, neu))

    def test_loeschen(self):
        projekt = Projekt.jeder_nachweis()
        system = projekt.balkensysteme[0]
        neu = system.lastfall_anlegen()
        antwort = self.frage("fall_loeschen", projekt, kennung=system.kennung, fall=neu.kennung)
        danach = Projekt.aus_dict(antwort.daten["projekt"]).bauteil(system.kennung)
        self.assertEqual([lf.kennung for lf in danach.lastfaelle],
                         [lf.kennung for lf in system.lastfaelle[:-1]])
        eigen = self.frage("fall_loeschen", projekt, kennung=system.kennung,
                           fall=system.lastfaelle[0].kennung)
        self.assertEqual(eigen.status, 400)
        self.assertIn("das Eigengewicht kommt von selbst", eigen.daten["fehler"])

    def test_nur_ein_bauteil_mit_faellen(self):
        projekt = Projekt.beispiel()
        platte = projekt.querschnitte[0]
        antwort = self.frage("lastfall_anlegen", projekt, kennung=platte.kennung)
        self.assertEqual((antwort.status, antwort.daten["fehler"]),
                         (400, f"{ort_von(platte)} hat keine Lastfälle."))


if __name__ == "__main__":
    unittest.main()
