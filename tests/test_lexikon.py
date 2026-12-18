"""
Das Lexikon (:mod:`opencivil.core.sprache.lexikon`) und die Artikel je
Sprache (:mod:`opencivil.core.sprache.formen`).

Zuerst, was auf Deutsch bleiben muss: die Materialarten heissen, wie sie bis
2026-12-12 hiessen, als sie ihr Geschlecht noch selbst trugen. Dann die
Regeln der Artikel, mit erfundenen Wörtern, wo ein Fall sonst fehlte, und
wie ein Begriff in einen Satz kommt: eingesetzt als Wert, oder in der
Übersetzung in eckigen Klammern.
"""

import contextlib
import copy
import pickle
import unittest
from typing import Dict
from unittest import mock

from opencivil.core.sprache import SPRACHEN, Begriff, Begriffe, T, en, fr, it, maengel
from opencivil.core.sprache.formen import FORMEN, GESCHLECHTER, Wort, zerlegt
from opencivil.core.sprache.lexikon import aufgeloest, woerter
from opencivil.core.sprache.text import _saetze, ist_formatangabe, sprachmodul
from opencivil.material.arten import MATERIALARTEN, keines
from tests.test_sprache import uebersetzt


@contextlib.contextmanager
def erfunden(**je_sprache: Dict[str, Wort]):
    """
    Für einen Test: Wörter dazu im Lexikon, je Sprache. Die geladenen
    Übersetzungen gelten nur mit den Wörtern, mit denen sie luden: sie laden
    davor und danach neu.
    """
    with contextlib.ExitStack() as stapel:
        stapel.callback(_saetze.cache_clear)
        for sprache, dazu in je_sprache.items():
            stapel.enter_context(mock.patch.dict(sprachmodul(sprache).WOERTER, dazu))
        _saetze.cache_clear()
        yield


def formen(liste: tuple, form: str, sprache: str) -> tuple:
    """Jedes Wort der Liste in der Form ``form``, mit seinem Artikel."""
    return tuple("".join(zerlegt(wort, form, sprache)) for wort in liste)


class TestMaterialartenWieBisher(unittest.TestCase):
    """Die Wörter der Materialarten, Zeichen für Zeichen wie vor dem Lexikon."""

    BISHER = {
        "beton": ("Beton", "Neuer Beton", "Eigener Beton", "einen Beton", "keinen Beton",
                  "kein Beton"),
        "betonstahl": ("Betonstahl", "Neuer Betonstahl", "Eigener Betonstahl",
                       "einen Betonstahl", "keinen Betonstahl", "kein Betonstahl"),
        "baustahl": ("Baustahl", "Neuer Baustahl", "Eigener Baustahl", "einen Baustahl",
                     "keinen Baustahl", "kein Baustahl"),
        "spannstahl": ("Spannstahl", "Neuer Spannstahl", "Eigener Spannstahl",
                       "einen Spannstahl", "keinen Spannstahl", "kein Spannstahl"),
        "holz": ("Holz", "Neues Holz", "Eigenes Holz", "ein Holz", "kein Holz", "kein Holz"),
        "profilblech": ("Profilblechstahl", "Neuer Profilblechstahl", "Eigener Profilblechstahl",
                        "einen Profilblechstahl", "keinen Profilblechstahl",
                        "kein Profilblechstahl"),
        "fluessigkeit": ("Flüssigkeit", "Neue Flüssigkeit", "Eigene Flüssigkeit",
                         "eine Flüssigkeit", "keine Flüssigkeit", "keine Flüssigkeit"),
        "mauerwerk": ("Mauerwerk", "Neues Mauerwerk", "Eigenes Mauerwerk", "ein Mauerwerk",
                      "kein Mauerwerk", "kein Mauerwerk"),
        "boden": ("Boden", "Neuer Boden", "Eigener Boden", "einen Boden", "keinen Boden",
                  "kein Boden"),
    }

    def test_jede_art(self):
        self.assertEqual(set(self.BISHER), set(MATERIALARTEN))
        for name, erwartet in self.BISHER.items():
            art = MATERIALARTEN[name]
            with self.subTest(name):
                self.assertEqual((art.titel, art.neu, art.eigen, art.einen, art.keinen, art.kein),
                                 erwartet)

    def test_keines(self):
        self.assertEqual(keines(["beton", "betonstahl", "holz"]),
                         "kein Beton, Betonstahl oder Holz")
        self.assertEqual(keines(["beton", "fluessigkeit"]), "kein Beton oder keine Flüssigkeit")
        self.assertEqual(keines(["fluessigkeit"]), "keine Flüssigkeit")
        self.assertEqual(keines(["holz", "mauerwerk"]), "kein Holz oder Mauerwerk")


class TestMaterialartenUebersetzt(unittest.TestCase):
    """Dieselben Wörter in den anderen Sprachen, mit dem Geschlecht ihrer Sprache."""

    def setUp(self):
        self.beton, self.stahl, self.holz, self.mauerwerk = (
            MATERIALARTEN[a] for a in ("beton", "betonstahl", "holz", "mauerwerk"))

    def test_franzoesisch(self):
        self.assertEqual([a.neu.auf("fr") for a in (self.beton, self.stahl, self.mauerwerk)],
                         ["Nouveau béton", "Nouvel acier d’armature", "Nouvelle maçonnerie"])
        self.assertEqual(self.mauerwerk.eigen.auf("fr"), "Maçonnerie personnalisée")
        self.assertEqual([self.beton.einen.auf("fr"), self.mauerwerk.einen.auf("fr")],
                         ["un béton", "une maçonnerie"])
        self.assertEqual(self.mauerwerk.kein.auf("fr"), "aucune maçonnerie")
        self.assertEqual(self.stahl.titel.auf("fr"), "Acier d’armature")
        self.assertEqual(keines(["beton", "holz"]).auf("fr"), "aucun béton ou aucun bois")

    def test_italienisch(self):
        self.assertEqual([self.beton.neu.auf("it"), self.mauerwerk.neu.auf("it")],
                         ["Nuovo calcestruzzo", "Nuova muratura"])
        self.assertEqual([self.stahl.einen.auf("it"), self.mauerwerk.einen.auf("it")],
                         ["un acciaio d’armatura", "una muratura"])
        self.assertEqual(keines(["beton", "mauerwerk"]).auf("it"),
                         "nessun calcestruzzo o nessuna muratura")

    def test_englisch(self):
        self.assertEqual([self.beton.neu.auf("en"), self.holz.eigen.auf("en")],
                         ["New concrete", "Custom timber"])
        self.assertEqual([self.beton.einen.auf("en"), self.beton.keinen.auf("en")],
                         ["a concrete", "no concrete"])
        self.assertEqual(self.beton.titel.auf("en"), "Concrete")
        self.assertEqual(keines(["beton", "holz"]).auf("en"), "no concrete or timber")

    def test_pruefsprache(self):
        self.assertEqual(keines(["beton"]).auf("xx"), "‹kein Beton›")
        self.assertEqual(self.holz.neu.auf("xx"), "‹Neues›‹ ›‹Holz›")


class TestFormen(unittest.TestCase):
    """Der Artikel nach Geschlecht und Anlaut, je Sprache."""

    def test_deutsch(self):
        drei = (Wort("Beton", "Betone", "m"), Wort("Flüssigkeit", "Flüssigkeiten", "f"),
                Wort("Holz", "Hölzer", "n"))
        erwartet = {
            "der": ("der Beton", "die Flüssigkeit", "das Holz"),
            "den": ("den Beton", "die Flüssigkeit", "das Holz"),
            "dem": ("dem Beton", "der Flüssigkeit", "dem Holz"),
            "ein": ("ein Beton", "eine Flüssigkeit", "ein Holz"),
            "einen": ("einen Beton", "eine Flüssigkeit", "ein Holz"),
            "einem": ("einem Beton", "einer Flüssigkeit", "einem Holz"),
            "kein": ("kein Beton", "keine Flüssigkeit", "kein Holz"),
            "keinen": ("keinen Beton", "keine Flüssigkeit", "kein Holz"),
            "keinem": ("keinem Beton", "keiner Flüssigkeit", "keinem Holz"),
            "sg": ("Beton", "Flüssigkeit", "Holz"),
            "pl": ("Betone", "Flüssigkeiten", "Hölzer"),
        }
        self.assertEqual(set(erwartet), FORMEN["de"] - {""})
        for form, gesetzt in erwartet.items():
            self.assertEqual(formen(drei, form, "de"), gesetzt, form)

    def test_franzoesisch(self):
        vier = (Wort("béton", "bétons", "m"), Wort("dalle", "dalles", "f"),
                Wort("acier", "aciers", "m"), Wort("armature", "armatures", "f"))
        erwartet = {
            "le": ("le béton", "la dalle", "l’acier", "l’armature"),
            "les": ("les bétons", "les dalles", "les aciers", "les armatures"),
            "un": ("un béton", "une dalle", "un acier", "une armature"),
            "du": ("du béton", "de la dalle", "de l’acier", "de l’armature"),
            "des": ("des bétons", "des dalles", "des aciers", "des armatures"),
            "au": ("au béton", "à la dalle", "à l’acier", "à l’armature"),
            "aux": ("aux bétons", "aux dalles", "aux aciers", "aux armatures"),
            "de": ("de béton", "de dalle", "d’acier", "d’armature"),
            "aucun": ("aucun béton", "aucune dalle", "aucun acier", "aucune armature"),
            "sg": ("béton", "dalle", "acier", "armature"),
            "pl": ("bétons", "dalles", "aciers", "armatures"),
        }
        self.assertEqual(set(erwartet), FORMEN["fr"] - {""})
        for form, gesetzt in erwartet.items():
            self.assertEqual(formen(vier, form, "fr"), gesetzt, form)

    def test_franzoesisch_h(self):
        """Das h ist stumm, ausser wo das Wort es anders sagt: h aspiré."""
        stumm = Wort("humidité", "humidités", "f")
        gehaucht = Wort("hauteur", "hauteurs", "f", anlaut="konsonant")
        self.assertEqual(formen((stumm, gehaucht), "le", "fr"), ("l’humidité", "la hauteur"))
        self.assertEqual(formen((stumm, gehaucht), "du", "fr"),
                         ("de l’humidité", "de la hauteur"))

    def test_italienisch(self):
        fuenf = (Wort("calcestruzzo", "calcestruzzi", "m"), Wort("sforzo", "sforzi", "m"),
                 Wort("acciaio", "acciai", "m"), Wort("soletta", "solette", "f"),
                 Wort("armatura", "armature", "f"))
        erwartet = {
            "il": ("il calcestruzzo", "lo sforzo", "l’acciaio", "la soletta", "l’armatura"),
            "i": ("i calcestruzzi", "gli sforzi", "gli acciai", "le solette", "le armature"),
            "del": ("del calcestruzzo", "dello sforzo", "dell’acciaio", "della soletta",
                    "dell’armatura"),
            "dei": ("dei calcestruzzi", "degli sforzi", "degli acciai", "delle solette",
                    "delle armature"),
            "al": ("al calcestruzzo", "allo sforzo", "all’acciaio", "alla soletta",
                   "all’armatura"),
            "ai": ("ai calcestruzzi", "agli sforzi", "agli acciai", "alle solette",
                   "alle armature"),
            "dal": ("dal calcestruzzo", "dallo sforzo", "dall’acciaio", "dalla soletta",
                    "dall’armatura"),
            "dai": ("dai calcestruzzi", "dagli sforzi", "dagli acciai", "dalle solette",
                    "dalle armature"),
            "nel": ("nel calcestruzzo", "nello sforzo", "nell’acciaio", "nella soletta",
                    "nell’armatura"),
            "nei": ("nei calcestruzzi", "negli sforzi", "negli acciai", "nelle solette",
                    "nelle armature"),
            "sul": ("sul calcestruzzo", "sullo sforzo", "sull’acciaio", "sulla soletta",
                    "sull’armatura"),
            "sui": ("sui calcestruzzi", "sugli sforzi", "sugli acciai", "sulle solette",
                    "sulle armature"),
            "un": ("un calcestruzzo", "uno sforzo", "un acciaio", "una soletta", "un’armatura"),
            "nessun": ("nessun calcestruzzo", "nessuno sforzo", "nessun acciaio",
                       "nessuna soletta", "nessun’armatura"),
            "sg": ("calcestruzzo", "sforzo", "acciaio", "soletta", "armatura"),
            "pl": ("calcestruzzi", "sforzi", "acciai", "solette", "armature"),
        }
        self.assertEqual(set(erwartet), FORMEN["it"] - {""})
        for form, gesetzt in erwartet.items():
            self.assertEqual(formen(fuenf, form, "it"), gesetzt, form)

    def test_italienisch_lo(self):
        """«lo» vor s mit Konsonant, z, x, y, gn, ps, pn; «iato» sagt es selbst."""
        for einzahl in ("sbalzo", "scarico", "zoccolo", "xilofono", "yogurt", "gnomone",
                        "psicrometro", "pneumatico"):
            self.assertEqual(formen((Wort(einzahl, einzahl, "m"),), "il", "it"), (f"lo {einzahl}",))
        self.assertEqual(formen((Wort("solaio", "solai", "m"),), "il", "it"), ("il solaio",))
        iato = (Wort("iato", "iati", "m", anlaut="lo"),)
        self.assertEqual([formen(iato, form, "it")[0] for form in ("il", "i", "del", "un")],
                         ["lo iato", "gli iati", "dello iato", "uno iato"])

    def test_englisch(self):
        vier = (Wort("slab", "slabs", ""), Wort("anchor", "anchors", ""),
                Wort("hour", "hours", "", anlaut="vokal"),
                Wort("unit", "units", "", anlaut="konsonant"))
        self.assertEqual(formen(vier, "a", "en"), ("a slab", "an anchor", "an hour", "a unit"))
        self.assertEqual(FORMEN["en"], {"", "sg", "pl", "a"})

    def test_was_es_nicht_gibt(self):
        with self.assertRaisesRegex(ValueError, "«du» gibt es in der Sprache «de» nicht"):
            zerlegt(Wort("Beton", "Betone", "m"), "du", "de")
        with self.assertRaisesRegex(ValueError, "den Anlaut «stumm» gibt es nicht"):
            Wort("hauteur", "hauteurs", "f", anlaut="stumm")


class TestBegriff(unittest.TestCase):
    """Ein Begriff als Wert eines Satzes."""

    def test_deutsch_wie_ein_str(self):
        fluessigkeit = Begriff("Flüssigkeit")
        self.assertEqual((fluessigkeit, f"{fluessigkeit}", f"{fluessigkeit:einen}"),
                         ("Flüssigkeit", "Flüssigkeit", "eine Flüssigkeit"))
        self.assertIs(copy.deepcopy(fluessigkeit), fluessigkeit)
        self.assertIs(type(pickle.loads(pickle.dumps(fluessigkeit))), str)

    def test_unbekannt(self):
        with self.assertRaisesRegex(ValueError, "«Leichtbeton» gibt es im Lexikon nicht"):
            Begriff("Leichtbeton")

    def test_in_der_form_der_uebersetzung(self):
        satz = T("Wähle {art:einen}.", art=Begriff("Mauerwerk"))
        self.assertEqual(satz, "Wähle ein Mauerwerk.")
        with uebersetzt(fr, {"Wähle {art:einen}.": "Choisis {art:un}."}):
            self.assertEqual(satz.auf("fr"), "Choisis une maçonnerie.")

    def test_ohne_uebersetzung_bleibt_die_deutsche_form(self):
        """«einen» ist deutsch: es bleibt mit seinem Wort. «Sg» kennt jede Sprache."""
        self.assertEqual(T("Wähle {art:einen}.", art=Begriff("Beton")).auf("fr"),
                         "Wähle einen Beton.")
        self.assertEqual(T("{art:m=Neuer|f=Neue|n=Neues}", art=Begriff("Holz")).auf("fr"), "Neues")
        self.assertEqual(T("Stoff: {art:Sg}", art=Begriff("Betonstahl")).auf("fr"),
                         "Stoff: Acier d’armature")

    def test_fehlt_das_wort(self):
        """Deutsch und ohne Artikel; nach Geschlecht das männliche."""
        with erfunden(de={"Zwischenlage": Wort("Zwischenlage", "Zwischenlagen", "f")}):
            lage = Begriff("Zwischenlage")
            self.assertEqual(T("{art:einen}", art=lage).auf("fr"), "Zwischenlage")
            self.assertEqual(T("{art:m=Neuer|f=Neue|n=Neues} {art}", art=lage).auf("fr"),
                             "Nouveau Zwischenlage")
            self.assertEqual(T("{art:einen}", art=lage), "eine Zwischenlage")

    def test_umgewandelt_ist_er_text(self):
        satz = T("{art!r}", art=Begriff("Holz"))
        self.assertEqual((satz, satz.auf("fr")), ("'Holz'", "'bois'"))

    def test_eingepasst_ist_er_text(self):
        """Eine Angabe, wie ``format`` sie kennt, gilt dem Wort allein."""
        satz = T("{art:<8}|{art:|>7}", art=Begriff("Beton"))
        self.assertEqual((satz, f"{Begriff('Beton'):<8}"), ("Beton   |||Beton", "Beton   "))
        self.assertEqual(satz.auf("fr"), "béton   |||béton")

    def test_pruefsprache(self):
        self.assertEqual(T("Wähle {art:einen}.", art=Begriff("Beton")).auf("xx"),
                         "‹Wähle ›‹einen Beton›‹.›")


class TestBegriffe(unittest.TestCase):
    """Mehrere Begriffe mit einem Artikel -- einer für alle, wo es geht."""

    def test_ohne_form(self):
        holz_und_beton = Begriffe([Begriff("Holz"), Begriff("Beton")])
        self.assertEqual((holz_und_beton, holz_und_beton.auf("it")),
                         ("Holz und Beton", "legno e calcestruzzo"))

    def test_ein_artikel_wo_jeder_ihn_nimmt(self):
        anker = {"de": {"Anker": Wort("Anker", "Anker", "m")},
                 "en": {"Anker": Wort("anchor", "anchors", "")}}
        with erfunden(**anker), uebersetzt(en, {"Wähle {arten:einen}.": "Choose {arten:a}."}):
            beton = Begriff("Beton")
            for andere, deutsch, englisch in (
                    (Begriff("Holz"), "Wähle einen Beton oder ein Holz.",
                     "Choose a concrete or timber."),
                    (Begriff("Anker"), "Wähle einen Beton oder Anker.",
                     "Choose a concrete or an anchor.")):
                satz = T("Wähle {arten:einen}.", arten=Begriffe([beton, andere], "oder"))
                self.assertEqual((satz, satz.auf("en")), (deutsch, englisch))


class TestAufgeloest(unittest.TestCase):
    """Ein Begriff in einer Übersetzung: ``[Begriff:Form]``."""

    def test_mit_seiner_form(self):
        self.assertEqual(
            aufgeloest("Il manque [Beton:du], [Mauerwerk:du] et [Betonstahl:du].", "fr"),
            "Il manque du béton, de la maçonnerie et de l’acier d’armature.")
        self.assertEqual(aufgeloest("[Betonstahl:Le] manque.", "fr"),
                         "L’acier d’armature manque.")
        self.assertEqual(aufgeloest("Manca [Mauerwerk:del] [Betonstahl:sg].", "it"),
                         "Manca della muratura acciaio d’armatura.")

    def test_der_rest_bleibt(self):
        vorlage = "{n} {n:nappe|nappes} [kN] \\sqrt[3]{{x}} {d:.2f} {art:un}"
        self.assertEqual(aufgeloest(vorlage, "fr"), vorlage)

    def test_was_nicht_aufgeht(self):
        with erfunden(de={"Zwischenlage": Wort("Zwischenlage", "Zwischenlagen", "f")}):
            for vorlage, meldung in (("[Leichtbeton:du]", "«Leichtbeton» gibt es im Lexikon nicht"),
                                     ("[Beton:einen]", "die Form «einen» gibt es in «fr» nicht"),
                                     ("[Zwischenlage:le]", "das Wort fehlt in «fr»")):
                with self.subTest(vorlage), self.assertRaisesRegex(ValueError, meldung):
                    aufgeloest(vorlage, "fr")

    def test_beim_laden_der_sprache(self):
        with uebersetzt(fr, {"Es fehlt Beton.": "Il manque [Beton:du]."}):
            self.assertEqual(T("Es fehlt Beton.").auf("fr"), "Il manque du béton.")


class TestTafeln(unittest.TestCase):
    """Was in den Modulen der Sprachen steht, passt zusammen."""

    def test_jede_sprache_hat_ihre_regeln(self):
        self.assertEqual(set(GESCHLECHTER), set(SPRACHEN))
        self.assertEqual(set(FORMEN), set(SPRACHEN))

    def test_keine_form_sieht_aus_wie_eine_angabe(self):
        """Sonst setzte ``{art:d}`` das Wort allein, wie ``format`` es täte."""
        for sprache, formen_ in FORMEN.items():
            for form in formen_ - {""}:
                for geschrieben in (form, form[:1].upper() + form[1:]):
                    with self.subTest(sprache=sprache, form=geschrieben):
                        self.assertFalse(ist_formatangabe(geschrieben))

    def test_jedes_wort_hat_seinen_begriff(self):
        deutsch = woerter("de")
        for schluessel, wort in deutsch.items():
            self.assertEqual(wort.einzahl, schluessel)
        for sprache in SPRACHEN:
            for schluessel, wort in woerter(sprache).items():
                with self.subTest(sprache=sprache, begriff=schluessel):
                    self.assertIn(schluessel, deutsch)
                    self.assertIn(wort.geschlecht, GESCHLECHTER[sprache])

    def test_jedes_wort_ist_nachgeschlagen(self):
        """Ein Wort einer Übersetzung nennt seine Quelle; der Apostroph ist ’."""
        for sprache in ("en", "fr", "it"):
            for schluessel, wort in woerter(sprache).items():
                with self.subTest(sprache=sprache, begriff=schluessel):
                    self.assertTrue(wort.quelle)
                    self.assertNotIn("'", wort.einzahl + wort.mehrzahl)

    def test_die_seite_im_notizbuch(self):
        """Die Seite «Lexikon» nennt jeden Begriff, ein «?» je unsicheres Wort."""
        from opencivil.notizbuch import lexikonseite
        text = lexikonseite.rumpf()
        tafel = [z for z in text.splitlines() if z.startswith("| ")][1:]
        self.assertEqual(len(tafel), len(woerter("de")))
        unsicher = sum(1 for s in SPRACHEN for w in woerter(s).values() if w.unsicher)
        self.assertEqual(sum(z.count(" ?") for z in tafel), unsicher)
        self.assertIn("| der Beton · die Betone | concrete · concretes | le béton · les bétons | "
                      "il calcestruzzo · i calcestruzzi |", text)

    def test_jede_uebersetzung_geht_auf(self):
        for modul in (en, fr, it):
            sprache = modul.__name__.rsplit(".", 1)[1]
            with self.subTest(sprache):
                self.assertEqual(maengel(sprache), [])
                self.assertEqual(set(_saetze(sprache)), set(modul.SAETZE))


if __name__ == "__main__":
    unittest.main()
