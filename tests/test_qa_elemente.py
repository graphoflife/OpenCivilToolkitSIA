"""
Die Tafel der Elemente (:mod:`opencivil.projekt.qa_elemente`, Umbau 3.15,
2026-12-11): jede Liste der Analyse, deren Teile auf Knoten verweisen, hat
ihre Zeile, und jedes Feld einer Beschreibung kommt im Element an -- auch
eines, das noch niemand kennt.
"""

import dataclasses
import typing
import unittest

from opencivil.projekt import qa_elemente
from opencivil.projekt.qa_elemente import ARTEN
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag

#: Die Felder, mit denen ein Teil auf Knoten verweist.
VERWEISE = {"knoten", "von", "bis"}


def _von_jeder_art() -> QuerschnittsanalyseEintrag:
    """Eine Analyse mit je einem Teil jeder Art, gezeichnet mit dem Baukasten."""
    a = QuerschnittsanalyseEintrag(kennung="a1", name="Alle Arten")
    a.polygon([[0, 0], [400, 0], [400, 300], [0, 300]], material="b1")
    a.polygon([[100, 100], [200, 100], [200, 200]])
    a.profil(600, 150, "IPE 300", stahl="st1")
    a.blechdecke(1000, 0, beton="b1", blech="pb1")
    a.stab(50, 50, durchmesser=20, stahl="s1")
    a.spannglied(200, 60, stahl="y1")
    a.stablinie([40, 250], [360, 250], durchmesser=12, stahl="s1")
    a.schubwand([30, 30], [30, 270], dicke=150, stahl="s1")
    a.hilfslinie([0, 300], [400, 300])
    a.schnitt([180, 150], [220, 150], seite="rechts")
    return a


class TestTafel(unittest.TestCase):

    def test_jede_gezeichnete_liste_hat_ihre_zeile(self):
        typen = typing.get_type_hints(QuerschnittsanalyseEintrag)
        gezeichnet = set()
        for feld in dataclasses.fields(QuerschnittsanalyseEintrag):
            if typing.get_origin(typen[feld.name]) is not list:
                continue
            (teil,) = typing.get_args(typen[feld.name])
            if dataclasses.is_dataclass(teil) and VERWEISE & {
                    f.name for f in dataclasses.fields(teil)}:
                gezeichnet.add(feld.name)
        self.assertEqual(gezeichnet, {art.liste for art in ARTEN})

    def test_jede_zeile_zielt_auf_eine_liste_der_elemente(self):
        listen = {f.name for f in dataclasses.fields(qa_elemente.Elemente)} - {"fehler"}
        self.assertEqual(listen, {art.ziel for art in ARTEN})

    def test_jedes_feld_kommt_an(self):
        a = _von_jeder_art()
        elemente = a.elemente()
        self.assertEqual(elemente.fehler, [])
        for art in ARTEN:
            teile, gezeichnet = getattr(a, art.liste), getattr(elemente, art.ziel)
            self.assertEqual(len(teile), len(gezeichnet), art.liste)
            self.assertTrue(teile, f"das Beispiel hat kein Teil der Art {art.liste}")
            for teil, element in zip(teile, gezeichnet):
                self.assertEqual(element["kennung"], teil.kennung)
                for feld in dataclasses.fields(teil):
                    if feld.name == "kennung" or feld.name in art.verweis.form.felder:
                        continue
                    with self.subTest(art=art.liste, feld=feld.name):
                        self.assertEqual(element[feld.name], getattr(teil, feld.name))

    def test_ein_neues_feld_kommt_ohne_zutun_an(self):
        @dataclasses.dataclass
        class MitFarbe(qa_elemente.StabEintrag):
            farbe: str = "rot"

        a = _von_jeder_art()
        alt = a.staebe[0]
        a.staebe[0] = MitFarbe(**{f.name: getattr(alt, f.name) for f in dataclasses.fields(alt)})
        self.assertEqual(a.elemente().staebe[0]["farbe"], "rot")

    def test_namen_je_art_ab_eins(self):
        elemente = _von_jeder_art().elemente()
        self.assertEqual([p["name"] for p in elemente.polygone], ["Polygon 1", "Aussparung 2"])
        self.assertEqual(elemente.blechdecken[0]["namen"],
                         {"beton": "Blechverbunddecke 1, Beton",
                          "blech": "Blechverbunddecke 1, Blech"})
        self.assertEqual(elemente.profile[0]["beschreibung"], "IPE 300")


if __name__ == "__main__":
    unittest.main()
