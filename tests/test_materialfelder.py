"""
Die Felder, die auf ein Material des Projekts zeigen.

Jedes sagt an sich selbst, welche Arten es nimmt und wann sein Material
wirkt (``materialfeld`` in opencivil/projekt/materialfelder.py). Bis
2026-12-11 hielt jede Klasse dafür eigene Listen und eine eigene Methode
``materialien``; die Seite entschied an vier Stellen selbst, wann sie die
Wahl eines Materials zeigt. Geprüft wird hier, dass der Weg durch einen
Eintrag jedes Feld findet, dass nur ein wirkendes Material vor dem Löschen
schützt und dass die Seite dieselbe Regel liest wie der Kern.
"""

import json
import unittest

from opencivil.erddruck.werk import Grundwasser
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.pfahl.pfahl import Pfahlart
from opencivil.projekt import Projekt
from opencivil.projekt.beispielsammlung import SAMMLUNG
from opencivil.projekt.feldkatalog import eintragsklassen, katalogname
from opencivil.projekt.materialfelder import (
    erstes_material, ersten_setzen, materialfelder, wirkt,
)
from opencivil.projekt.projekt import APPLISTEN
from opencivil.web import katalogdaten


def beispielprojekte():
    """Das neue Projekt und jedes Projekt der Beispielsammlung, je einmal."""
    projekte = {}
    for beispiele in SAMMLUNG.values():
        for b in beispiele:
            p = b.quelle()
            projekte.setdefault(id(p), p)
    return [Projekt.neu(), *projekte.values()]


def seite_wirkt(angabe, eintrag):
    """
    Wie ``materialwahl`` in web/js/bausteine.js es liest: ein Fall, dessen
    Wege alle eine seiner Stellungen haben -- eine Liste zählt als ja, sobald
    sie Einträge hat.
    """
    def stellung(weg):
        wert = eintrag
        for schritt in weg.split("/"):
            wert = wert.get(schritt) if isinstance(wert, dict) else None
        return len(wert) > 0 if isinstance(wert, list) else wert
    return "wirkt" not in angabe or any(
        all(stellung(weg) in werte for weg, werte in fall.items()) for fall in angabe["wirkt"])


class TestMaterialfelder(unittest.TestCase):

    def test_der_weg_findet_jedes_feld(self):
        """Ein Feld, das der Weg nicht fände, schützte sein Material nie vor dem Löschen."""
        definiert = {(cls, f.name) for klasse, _ in APPLISTEN.values()
                     for cls in eintragsklassen(klasse).values()
                     for f in getattr(cls, "__dataclass_fields__", {}).values()
                     if "stoffe" in f.metadata}
        gefunden = {(type(traeger), f.name) for p in beispielprojekte() for e in p.bauteile()
                    for _, traeger, f in materialfelder(e)}
        self.assertTrue(definiert)
        self.assertEqual(definiert - gefunden, set())

    def test_der_beton_wirkt_nur_am_bohrpfahl(self):
        p = Projekt.neu()
        beton = erstes_material(p.materialien, "beton")
        pf = p.pfahl("Pfahl", stahl=erstes_material(p.materialien, "betonstahl"), beton=beton)
        self.assertIn(pf, p.verweise(beton))
        pf.art = Pfahlart.MIKROPFAHL
        self.assertFalse(wirkt(pf, "beton"))
        self.assertNotIn(pf, p.verweise(beton))

    def test_undrainiert_wirkt_kein_wasser(self):
        p = Projekt.neu()
        g = p.grundbruch("Fundament")
        wasser = g.wasser
        self.assertTrue(wasser)
        g.verhalten = Verhalten.UNDRAINIERT
        self.assertNotIn(g, p.verweise(wasser))
        g.verhalten = Verhalten.DRAINIERT
        self.assertIn(g, p.verweise(wasser))

    def test_ohne_grundwasser_wirkt_kein_wasser(self):
        """Eine Wand ohne Grundwasser schützt das Wasser nicht vor dem Löschen."""
        p = Projekt.neu()
        k = p.erddruck("Wand")
        wasser = k.wasser
        self.assertTrue(wasser)
        self.assertNotIn(k, p.verweise(wasser))
        k.grundwasser = Grundwasser.MIT
        self.assertIn(k, p.verweise(wasser))

    def test_ein_eigenes_material_braucht_keinen_stoff(self):
        """Wird aus dem Beton des Systems ein eigenes Material, schützt es den Beton nicht mehr."""
        p = Projekt.neu()
        beton = erstes_material(p.materialien, "beton")
        s = p.balkensystem("Rahmen")
        m = s.beton(beton)
        self.assertEqual(s.materialien(), [beton])
        m.art = "eigen"
        self.assertEqual(s.materialien(), [])

    def test_ein_neuer_eintrag_nimmt_das_erste_seiner_art(self):
        """Auch wo es nicht wirkt: wer den Pfahl zum Bohrpfahl macht, findet den Beton gewählt."""
        p = Projekt.neu()
        klasse = APPLISTEN["pfaehle"][0]
        pf = klasse.frisch()
        pf.art = Pfahlart.MIKROPFAHL
        ersten_setzen(pf, p.materialien)
        self.assertEqual(pf.beton, erstes_material(p.materialien, "beton"))

    def test_die_seite_liest_dieselbe_regel(self):
        """Der Katalog trägt die Regel als Daten; gelesen wie auf der Seite, sagt sie dasselbe."""
        felder = json.loads(json.dumps(katalogdaten.katalog()["felder"]))
        p = Projekt.neu()
        mikropfahl = p.pfahl("Mikropfahl", stahl=erstes_material(p.materialien, "betonstahl"))
        mikropfahl.art = Pfahlart.MIKROPFAHL
        p.grundbruch("Undrainiert").verhalten = Verhalten.UNDRAINIERT
        p.boeschung("Ohne Wasser")
        p.boeschung("Mit Spiegel").grundwasserspiegel([(0, 5), (10, 5)])
        p.boeschung("Hang").unendlich_lang()
        p.boeschung("Hang mit Wasser").unendlich_lang(grundwasser="hangparallel")
        stellungen = set()
        for projekt in [p, *beispielprojekte()]:
            for e in projekt.bauteile():
                angaben = felder[katalogname(type(e))]
                for weg, _, f in materialfelder(e):
                    if len(weg) > 1 or "wirkt" not in angaben[f.name]:
                        continue
                    kern = wirkt(e, f.name)
                    self.assertEqual(seite_wirkt(angaben[f.name], e.als_dict()), kern,
                                     f"{e.name}, {f.name}")
                    stellungen.add((katalogname(type(e)), kern))
        self.assertEqual(stellungen, {(k, j) for k in ("pfahl", "grundbruch", "boeschung", "erddruck",
                                                           "verbindung")
                                      for j in (True, False)})


if __name__ == "__main__":
    unittest.main()
