"""
Der Boden an einer Stelle (Umbau 3.11, 2026-12-11): womit ein Boden trägt,
steht einmal -- die Felder in :class:`~opencivil.projekt.boden.Festigkeitswerte`,
welche je Verhalten gelten in :attr:`Verhalten.festigkeiten` und was ihm fehlt
in :func:`fehlende_festigkeit`. Pfahl, Grundbruch und Böschung lesen dort;
bis dahin stand es je App, mit drei Beschriftungen.
"""

import unittest
from types import SimpleNamespace

from opencivil.boeschung.modell import WERTE
from opencivil.geotechnik.fundament import VORGABEN as GRUNDBRUCH
from opencivil.geotechnik.verhalten import Verhalten, fehlende_festigkeit
from opencivil.pfahl.boden import Mantel, grenzen
from opencivil.pfahl.pfahl import JE_SCHICHT
from opencivil.projekt.boden import Festigkeitswerte
from opencivil.web.katalogdaten import katalog

#: Die Klassen von Einträgen mit einem Boden, unter ihrem Namen im Katalog.
MIT_BODEN = ("grundbruch", "pfahlschicht", "boeschungsschicht", "hang")


class Boden(Festigkeitswerte):
    """Ein Boden ohne App, für :func:`fehlende_festigkeit`."""


class TestFestigkeit(unittest.TestCase):

    def test_jede_app_beschriftet_den_boden_gleich(self):
        """Feld, Name, Zeichen und Grenzen kommen für alle aus einer Stelle."""
        felder = katalog()["felder"]
        for name in ("phi_k", "c_k", "s_u"):
            erstes = felder[MIT_BODEN[0]][name]
            for klasse in MIT_BODEN[1:]:
                with self.subTest(feld=name, klasse=klasse):
                    self.assertEqual(felder[klasse][name], erstes)
        self.assertEqual(felder["pfahlschicht"]["phi_k"]["heisst"], "Reibungswinkel φ'_k")
        self.assertEqual(felder["pfahlschicht"]["c_k"]["zeichen"], "c'_k")

    def test_welche_felder_gelten_sagt_das_verhalten(self):
        """Maske, Herleitung und Bild von Böschung, Grundbruch und Pfahl nehmen dieselben."""
        stellungen = {v["wert"]: v["werte"] for v in katalog()["verhalten"]}
        festigkeit = ("phi_k", "c_k", "s_u")
        for v in Verhalten:
            wahl = SimpleNamespace(verhalten=v, mantel=Mantel.RECHNEN)
            with self.subTest(verhalten=v.value):
                self.assertEqual(WERTE[v], ("gamma", "gamma_g", *v.festigkeiten))
                fundament = [f.kurz for g in GRUNDBRUCH for f in g.fuer(wahl)]
                self.assertEqual([k for k in fundament if k in festigkeit], list(v.festigkeiten))
                schicht = [f.kurz for g in JE_SCHICHT for f in g.fuer(wahl)]
                self.assertEqual([k for k in schicht if k in festigkeit], list(v.festigkeiten))
                self.assertEqual(stellungen[v.value], list(v.festigkeiten))

    def test_was_einem_boden_fehlt(self):
        """Drainiert ohne Reibung trägt nur eine Böschung, und nur mit Kohäsion."""
        nur_kohaesion = Boden(phi_k=0.0, c_k=5.0)
        self.assertIsNone(fehlende_festigkeit(nur_kohaesion, kohaesion_genuegt=True))
        self.assertEqual(fehlende_festigkeit(nur_kohaesion), "drainiert braucht φ'_k über null; "
                         "ohne Reibung undrainiert rechnen, mit s_u,k")
        self.assertEqual(fehlende_festigkeit(Boden(phi_k=0.0), kohaesion_genuegt=True),
                         "drainiert braucht φ'_k oder c'_k über null")
        undrainiert = Boden(verhalten=Verhalten.UNDRAINIERT, phi_k=0.0, s_u=0.0)
        for genuegt in (False, True):
            self.assertEqual(fehlende_festigkeit(undrainiert, kohaesion_genuegt=genuegt),
                             "undrainiert braucht s_u,k über null")
        self.assertIsNone(fehlende_festigkeit(Boden()))


class TestGrenzen(unittest.TestCase):

    def test_die_schichten_liegen_untereinander(self):
        self.assertEqual(grenzen([2.0, 3.5, 1.0]), [(0.0, 2.0), (2.0, 5.5), (5.5, 6.5)])
        self.assertEqual(grenzen([]), [])


if __name__ == "__main__":
    unittest.main()
