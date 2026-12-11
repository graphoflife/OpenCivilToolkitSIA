"""
Was ein Feld hört, bevor es eine Zahl nimmt: die Anfrage ``eintrag_pruefen``
(Benutzer, 2026-12-03; seit 2026-12-11 für jedes Feld). Die Seite schickt den
Eintrag, wie er ist und wie er würde; der Kern sagt mit den Regeln, die auch
vor dem Rechnen gelten, was dann neu falsch wäre. Bis 2026-12-11 prüfte das
Zahlenfeld seine Grenzen selbst, auch gegen ein anderes Feld, mit einem Satz
aus dem Katalog; der Name eines Falls hatte eine eigene Anfrage.

Die Regeln selbst prüfen die Tests ihrer Apps -- hier, wie die Anfrage sie
fragt: was zählt, was nicht, und wie der Satz beginnt.
"""

import copy
import unittest

from opencivil.core.sprache import ist_zeichen, satzanfang
from opencivil.projekt import Projekt
from opencivil.web import dienst
from tests.traeger import traeger


def frage(liste: str, alt: dict, aendern) -> dict:
    """Die Antwort des Kerns, wenn ``aendern`` eine Kopie von ``alt`` so änderte."""
    neu = copy.deepcopy(alt)
    aendern(neu)
    return dienst.bearbeite("eintrag_pruefen", {"liste": liste, "alt": alt, "neu": neu})


def grund(liste: str, alt: dict, aendern) -> str:
    antwort = frage(liste, alt, aendern)
    assert antwort.status == 200, antwort.daten
    return antwort.daten["grund"]


class TestEintragPruefen(unittest.TestCase):

    def setUp(self):
        self.platte = Projekt.beispiel().querschnitte[0].als_dict()

    def test_eine_zahl_ausserhalb(self):
        self.assertEqual(grund("querschnitte", self.platte, lambda q: q.update(h=-5.0)),
                         "Dicke h muss grösser als null sein, angegeben ist -5 mm")

    def test_eine_zahl_die_geht(self):
        self.assertEqual(grund("querschnitte", self.platte, lambda q: q.update(h=320.0)), "")

    def test_eine_kommazahl_wo_eine_ganze_hingehoert(self):
        """Mit dem Namen des Feldes, nicht mit seiner Kennung (bis 2026-12-11 «'alpha_min'»)."""
        self.assertEqual(
            grund("querschnitte", self.platte,
                  lambda q: q["querkraftbewehrung"].update(alpha_min=37.5)),
            "Bügel: α_min muss eine ganze Zahl sein, angegeben ist 37.5°")

    def test_was_schon_falsch_war_haelt_nichts_auf(self):
        """
        Steht schon ein Widerspruch da, nimmt das Feld eine Zahl, die keinen
        neuen bringt -- sonst käme man nicht Schritt für Schritt aus ihm
        heraus. Bringt sie einen, sagt der Satz den neuen, nicht den alten.
        """
        falsch = copy.deepcopy(self.platte)
        falsch["querkraftbewehrung"].update(alpha_min=50, alpha_max=45)
        self.assertEqual(grund("querschnitte", falsch, lambda q: q.update(h=320.0)), "")
        self.assertEqual(grund("querschnitte", falsch,
                               lambda q: q["querkraftbewehrung"].update(alpha_min=60)), "")
        self.assertEqual(grund("querschnitte", falsch, lambda q: q.update(h=-5.0)),
                         "Dicke h muss grösser als null sein, angegeben ist -5 mm")

    def test_was_nur_fehlt_zaehlt_nicht(self):
        """
        Ein Querschnitt von Hand, dem ein Kennwert noch fehlt, rechnet nicht
        -- falsch ist er nicht: das Feld nimmt die Zahl, und er sagt grau, was
        fehlt. Eine Höhe von null dagegen ist falsch.
        """
        p = traeger()
        s = p.balkensysteme[0]
        s.querschnitt_mit_kennwerten("Halb", A=1000.0)
        alt = s.als_dict()
        self.assertEqual(grund("balkensysteme", alt, lambda b: b["querschnitte"][1]["kennwerte"]
                               .update(A=1200.0)), "")
        self.assertIn("Höhe h muss grösser als null sein, angegeben ist 0 mm",
                      grund("balkensysteme", alt, lambda b: b["querschnitte"][0]["masse"]
                            .update(h=0.0)))

    def test_ein_kennwert_eines_eigenen_materials(self):
        p = Projekt(name="P")
        alt = p.eigener_beton().als_dict()
        self.assertEqual(grund("materialien", alt, lambda m: m["abweichungen"].update(f_ck=-3.0)),
                         "Charakteristische Zylinderdruckfestigkeit muss grösser als null sein, "
                         "angegeben ist -3 N/mm²")
        self.assertEqual(
            grund("materialien", alt, lambda m: m["abweichungen"].update(f_ck=27.0)), "")

    def test_eine_normsorte_bleibt(self):
        alt = Projekt(name="P").beton().als_dict()
        self.assertEqual(grund("materialien", alt, lambda m: m["abweichungen"].update(f_ck=27.0)),
                         "Eine Normsorte darf keine abweichenden Kennwerte haben. "
                         "Bitte zuerst zu einem eigenen Material machen")

    def test_was_sich_nicht_lesen_laesst(self):
        """Der Satz des Lesers, wie beim Öffnen -- die Seite schickt das nie, eine Hand schon."""
        self.assertIn("'h' muss eine Zahl sein, nicht 'dick'",
                      grund("querschnitte", self.platte, lambda q: q.update(h="dick")))

    def test_eine_liste_die_es_nicht_gibt(self):
        for liste in ("platten", "name"):
            with self.subTest(liste=liste):
                antwort = frage(liste, self.platte, lambda q: None)
                self.assertEqual(antwort.status, 400)
                self.assertIn(f"Eine Liste von Einträgen «{liste}» hat ein Projekt nicht.",
                              antwort.daten["fehler"])


class TestSatzanfang(unittest.TestCase):
    """
    Ein Satz beginnt gross -- ausser mit einem Zeichen: aus «η_a» wurde
    sonst «Η_a», ein anderes Zeichen (2026-12-11).
    """

    def test_ein_wort(self):
        self.assertEqual(satzanfang("dicke h muss …"), "Dicke h muss …")
        self.assertEqual(satzanfang(""), "")

    def test_ein_zeichen(self):
        for text in ("η_a muss …", "α_min darf …", "h muss …", "f_ck, angegeben …"):
            with self.subTest(text=text):
                self.assertEqual(satzanfang(text), text)

    def test_was_ein_zeichen_ist(self):
        self.assertTrue(all(map(ist_zeichen, ("h", "h_p", "η", "γ_c"))))
        self.assertFalse(any(map(ist_zeichen, ("Dicke", "eine", ""))))


if __name__ == "__main__":
    unittest.main()
