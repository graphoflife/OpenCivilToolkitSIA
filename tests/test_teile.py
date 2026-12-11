"""
Die Tafeln der Teile (``TEILE``, :class:`~opencivil.projekt.netz.Teilart`) der
Bauteile mit Zeichnung: jede Liste, die Teile mit Kennung haelt, steht darin
-- mit der Klasse, die die Liste haelt, mit Feldern fuer ihre Form und einer
eigenen Vorsilbe --, und die Seite liest sie ueber den Katalog. Bis
2026-12-11 stand das je App in bis zu sieben Listen; wer eine vergass, merkte
es meist nicht. Die Balkensysteme haben ihre Tafel seit demselben Tag; ihre
Vorsilben standen bis dahin in Kern und Seite je selbst. Dazu, dass die
Zeichnung ueberall gleich gelesen wird
(:func:`~opencivil.projekt.aufbau.zeichnung.verortet`).
"""

import dataclasses
import unittest

from opencivil.projekt import boeschung, decke, durchstanzen, fachwerkmodell, mauerwerk
from opencivil.projekt.balkensystem import BalkensystemEintrag
from opencivil.projekt.balkensystem3d import Balkensystem3dEintrag
from opencivil.projekt.aufbau.zeichnung import verortet
from opencivil.projekt.felder import art_von, typen_der_felder
from opencivil.projekt.feldkatalog import katalogname
from opencivil.web import katalogdaten

#: Je Bauteil seine Klasse, seine Tafel und wo die Seite sie liest.
TAFELN = (
    (decke.DeckeEintrag, decke.TEILE, ("decke",)),
    (mauerwerk.MauerwerkEintrag, mauerwerk.TEILE, ("mauerwerk",)),
    (fachwerkmodell.FachwerkmodellEintrag, fachwerkmodell.TEILE, ("fachwerkmodell",)),
    (boeschung.BoeschungEintrag, boeschung.TEILE, ("boeschung",)),
    (durchstanzen.DurchstanzEintrag, durchstanzen.TEILE, ("durchstanzen",)),
    (BalkensystemEintrag, BalkensystemEintrag.TEILE, ("balkensystem",)),
    (Balkensystem3dEintrag, Balkensystem3dEintrag.TEILE, ("balkensystem3d",)),
)

#: Listen mit Kennungen, die keine Teile der Zeichnung sind.
KEINE_TEILE = {"knoten", "lastfaelle", "kombinationen", "diagramme"}


class TestTafeln(unittest.TestCase):
    def test_jede_liste_steht_in_der_tafel(self):
        for cls, teile, _ in TAFELN:
            with self.subTest(cls.__name__):
                typen = typen_der_felder(cls)
                listen = {f.name: art_von(art_von(typen[f.name])[1])[1]
                          for f in dataclasses.fields(cls) if art_von(typen[f.name])[0] == "liste"}
                self.assertEqual({art.liste for art in teile}, set(listen) - KEINE_TEILE)
                for art in teile:
                    self.assertIs(listen[art.liste], art.klasse, art.liste)
                    namen = {f.name for f in dataclasses.fields(art.klasse)}
                    self.assertIn("kennung", namen, art.liste)
                    if art.form is not None:
                        self.assertLessEqual(set(art.form.felder), namen, art.liste)

    def test_vorsilben_verschieden(self):
        for cls, teile, _ in TAFELN:
            with self.subTest(cls.__name__):
                vorsilben = ["K", *(art.vorsilbe for art in teile)]
                self.assertEqual(len(set(vorsilben)), len(vorsilben))

    def test_die_seite_liest_sie_im_katalog(self):
        k = katalogdaten.katalog()
        for cls, teile, (app,) in TAFELN:
            with self.subTest(cls.__name__):
                self.assertEqual(k[app]["teile"], [art.als_dict() for art in teile])
                for art in teile:
                    self.assertIn(katalogname(art.klasse), k["vorlagen"])


class TestVerortet(unittest.TestCase):
    def test_lagen_und_verweise_ins_leere(self):
        f = fachwerkmodell.FachwerkmodellEintrag(kennung="f1", name="Scheibe")
        f.scheibe([(0, 0), (4, 0), (4, 2), (0, 2)])
        lager = f.lager_setzen((0, 0))
        last = f.last((4, 2), F_v=50.0)
        last.knoten = "K99"
        teile, meldungen = verortet(f)
        self.assertEqual([(a.kennung, orte) for a, orte in teile["lager"]],
                         [(lager.kennung, ((0.0, 0.0),))])
        self.assertEqual(teile["lasten"], [])
        self.assertEqual([(m.text, m.elemente) for m in meldungen],
                         [(f"{last.kennung} zeigt auf K99 – einen solchen Knoten gibt es nicht.",
                           (last.kennung,))])

    def test_doppelte_kennungen_je_liste(self):
        w = mauerwerk.MauerwerkEintrag.neu("w1", "Wand")
        w.wand([(0, 0), (5, 0), (5, 3), (0, 3)])
        g = w.lastfaelle[0]
        erste = w.punktlast(g, (1, 3), wert=10.0)
        zweite = w.punktlast(g, (2, 3), wert=10.0)
        zweite.kennung = erste.kennung
        _, meldungen = verortet(w)
        self.assertEqual([m.text for m in meldungen],
                         [f"Mehrere Punktlasten haben die Kennung «{erste.kennung}» – sie wären "
                          f"nicht zu unterscheiden. Gerechnet wird erst mit verschiedenen."])

    def test_doppelte_kennungen_ueber_die_listen(self):
        d = decke.DeckeEintrag.neu("e1", "Decke")
        d.platte([(0, 0), (6, 0), (6, 5), (0, 5)], beton="b1")
        g = d.lastfaelle[0]
        punkt = d.punktlast(g, (1, 1), wert=10.0)
        linie = d.linienlast(g, (0, 2), (6, 2), wert=5.0)
        linie.kennung = punkt.kennung
        _, meldungen = verortet(d)
        self.assertEqual([m.text for m in meldungen],
                         [f"Mehrere Teile (Punktlasten und Linienlasten) haben die Kennung "
                          f"«{punkt.kennung}» – sie wären nicht zu unterscheiden. Gerechnet wird "
                          f"erst mit verschiedenen."])

    def test_ein_teil_ohne_form_hat_keine_lagen(self):
        w = mauerwerk.MauerwerkEintrag.neu("w1", "Wand")
        w.querlast(w.lastfaelle[0], wert=1.0)
        teile, meldungen = verortet(w)
        self.assertNotIn("querlasten", teile)
        self.assertEqual(meldungen, [])


if __name__ == "__main__":
    unittest.main()
