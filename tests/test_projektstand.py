"""
tests/test_projektstand.py -- der Stand je Eintrag und des Projekts.

Bis 2026-12-21 zaehlten die Kopfzeile der Seite und der Zugang fuer Claude je
fuer sich; jetzt sagt es :mod:`opencivil.bericht.projektstand` einmal. Hier
steht, was gilt: die Rangfolge, was mitzaehlt und wie der Satz lautet.
"""

import unittest

from opencivil.bericht.projektstand import projektstand
from opencivil.core.nachweis import Stand, standsatz
from opencivil.projekt import beispiele
from opencivil.web import dienst


def _stand(projekt):
    aufbau = projekt.aufbauen()
    return projektstand(projekt, aufbau, aufbau.werk.loese(*aufbau.alle_ziele()))


class TestStandsatz(unittest.TestCase):
    """Der Satz zaehlt, was gefuehrt wurde -- «kein Nachweis» gehoert nicht dazu."""

    def test_je_fall_ein_satz(self):
        e, v, o, k = Stand.ERFUELLT, Stand.VERFEHLT, Stand.OFFEN, Stand.OHNE
        for staende, satz in [
            ([], "kein Nachweis"), ([k, k], "kein Nachweis"),
            ([e], "1 Nachweis, erfüllt"), ([v], "1 Nachweis, nicht erfüllt"),
            ([o, k], "1 Nachweis, nicht geführt"), ([e, e, k], "2 Nachweise, alle erfüllt"),
            ([e, v], "1 von 2 Nachweisen nicht erfüllt"),
            ([e, o], "1 von 2 Nachweisen nicht geführt"),
            ([v, o, e], "1 von 3 Nachweisen nicht erfüllt, 1 nicht geführt"),
        ]:
            with self.subTest(satz):
                self.assertEqual(str(standsatz(staende)), satz)


class TestProjektstand(unittest.TestCase):
    """Das Pruefprojekt hat von allem etwas: Rotes, Offenes, Gebundenes, Unfertiges."""

    @classmethod
    def setUpClass(cls):
        cls.projekt = beispiele.pruefprojekt()
        cls.ganz = _stand(cls.projekt)
        cls.je = {e.kennung: e for e in cls.ganz.eintraege}

    def test_jedes_bauteil_steht_da(self):
        for bauteil in self.projekt.bauteile():
            self.assertIn(bauteil.kennung, self.je)

    def test_der_schwerste_nachweis_gibt_den_stand(self):
        for e in self.ganz.eintraege:
            if not e.rechnet or not e.urteile:
                continue
            with self.subTest(e.name):
                self.assertEqual(e.stand, min((u.stand for u in e.urteile), key=lambda s: s.rang))

    def test_gebundenes_zaehlt_beim_fundament(self):
        """Grundbruch und Setzung stehen da, zaehlen aber nur einmal: bei ihrem Fundament."""
        fundament = self.projekt.einzelfundamente[0]
        gebunden = [e for e in self.ganz.eintraege if not e.zaehlt]
        self.assertTrue(gebunden)
        eigene = {id(u) for u in self.je[fundament.kennung].urteile}
        grundbruch = next(e for e in gebunden if e.name == fundament.name)
        self.assertTrue(grundbruch.urteile)
        self.assertTrue({id(u) for u in grundbruch.urteile} <= eigene)
        alle = [id(u) for e in self.ganz.gezaehlt for u in e.urteile]
        self.assertEqual(len(alle), len(set(alle)))

    def test_unfertiges_ist_grau_und_sagt_warum(self):
        wand = next(e for e in self.ganz.eintraege if e.name == "Wand ohne Schicht")
        self.assertEqual((wand.stand, str(wand.satz)), (Stand.OFFEN, "rechnet nicht"))
        self.assertIn("Schicht", wand.grund)
        self.assertIn("2 Einträge sind unvollständig", str(self.ganz.satz))

    def test_ein_bewegliches_system_ist_falsch(self):
        """Es rechnet nicht und fuehrt keinen Nachweis -- «kein Nachweis» allein verschwiege das."""
        system = next(e for e in self.ganz.eintraege if e.name == "Beweglich")
        self.assertEqual((system.stand, str(system.satz)), (Stand.VERFEHLT, "rechnet nicht"))
        self.assertIn("beweglich", system.grund)

    def test_ausserhalb_der_norm_ist_falsch(self):
        """Über 2000 m gelten die Schneelasten nicht: ändern müsste man die Höhe, nicht ergänzen."""
        huette = next(e for e in self.ganz.eintraege if e.name == "Hütte über 2000 m")
        self.assertEqual((huette.stand, str(huette.satz)), (Stand.VERFEHLT, "rechnet nicht"))
        self.assertIn("2000 m", huette.grund)
        self.assertIn("23 Einträge sind falsch", str(self.ganz.satz))

    def test_falsches_ist_rot(self):
        """Ein Stahl, wo ein Beton hingehoert: rot wie ein Nachweis, der nicht aufgeht."""
        projekt = beispiele.beispiel()
        platte = projekt.querschnitte[0]
        platte.beton = platte.stahl
        ganz = _stand(projekt)
        eine = next(e for e in ganz.eintraege if e.kennung == platte.kennung)
        self.assertEqual((eine.stand, ganz.stand), (Stand.VERFEHLT, Stand.VERFEHLT))
        self.assertIn("1 Eintrag ist falsch", str(ganz.satz))


class TestAntwort(unittest.TestCase):
    """Was die Seite bekommt: Satz und Stand fuers Projekt, und jeden Eintrag."""

    def test_die_sandbox_zaehlt_nicht(self):
        """Sie steht da, fuer ihren Punkt links, aber nicht im Stand des Projekts."""
        projekt = beispiele.beispiel()
        ohne = dienst.rechnen({"projekt": projekt.als_dict()})["stand"]
        projekt.sandboxen_anlegen()
        mit = dienst.rechnen({"projekt": projekt.als_dict()})["stand"]
        self.assertEqual(mit["satz"], ohne["satz"])
        for kennung in projekt.sandboxen.values():
            if kennung in mit["eintraege"]:
                self.assertFalse(mit["eintraege"][kennung]["zaehlt"])


if __name__ == "__main__":
    unittest.main()
