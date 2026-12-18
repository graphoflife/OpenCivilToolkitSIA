"""
Der Satz, der deutsch ist und weiss, wie er in eine andere Sprache kommt
(:mod:`opencivil.core.sprache`, Schritt 6 des Plans vom 2026-12-04).

Zuerst das Versprechen an den Kern: ein :class:`T` ist der deutsche Satz,
Zeichen für Zeichen wie aus dem f-String, den er ersetzt -- als Text, als
Schlüssel, in ``json``, kopiert und gespeichert. Dann, was erst am Ausgang
geschieht: die Vorlage in der Sprache, die Werte übersetzt, die Einzahl nach
der Regel der Sprache, und die Prüfsprache, die zeigt, was durch eine Vorlage
ging.
"""

import contextlib
import copy
import json
import pickle
import unittest
from types import SimpleNamespace
from unittest import mock

from opencivil import fassung
from opencivil.core import sprache
from opencivil.core.sprache import (
    FERTIG, PRUEFSPRACHE, SPRACHEN, Gemischt, T, auf, aufgezaehlt, beschriftung, eingesetzt, maengel,
    meldung_von, ohne_punkt, satzanfang, verbunden)
from opencivil.core.sprache import en, fr, it


@contextlib.contextmanager
def uebersetzt(modul, saetze: dict):
    """Für einen Test: ``saetze`` dazu in der Tafel von ``modul``."""
    with mock.patch.dict(modul.SAETZE, saetze):
        sprache.text._saetze.cache_clear()
        try:
            yield
        finally:
            sprache.text._saetze.cache_clear()


class TestWieDerFString(unittest.TestCase):
    """Auf Deutsch gibt die Vorlage genau, was der f-String gab."""

    def test_gleich(self):
        d, n, name = 1.005, 3, "Decke"
        platte = SimpleNamespace(name="P1", h=[240, 260])
        faelle = [
            (T("{d:.2f} m", d=d), f"{d:.2f} m"),
            (T("{d} und {d:g}", d=d), f"{d} und {d:g}"),
            (T("{n:>4}|{n:<4}|{n:^5}|{n:03d}", n=n), f"{n:>4}|{n:<4}|{n:^5}|{n:03d}"),
            (T("Platte {name!r}", name=name), f"Platte {name!r}"),
            (T("{p.name}: h = {p.h[1]} mm", p=platte), f"{platte.name}: h = {platte.h[1]} mm"),
            (T("{d:{breite}.{stellen}f}", d=d, breite=8, stellen=3), f"{d:{8}.{3}f}"),
            (T(r"\text{{erfüllt}} {{{name}}}", name=name), rf"\text{{erfüllt}} {{{name}}}"),
            (T("{d:+.1e}, {n:,}", d=-d, n=12345), f"{-d:+.1e}, {12345:,}"),
            (T("{n:|^7}", n=n), f"{n:|^7}"),
            (T("ohne Wert"), "ohne Wert"),
        ]
        for satz, fstring in faelle:
            with self.subTest(fstring):
                self.assertEqual(str(satz), fstring)
                self.assertIs(type(str(satz)), str)

    def test_ein_satz_im_satz(self):
        innen = T("die Platte {name}", name="P1")
        aussen = T("{innen} ist zu dünn ({innen!r}).", innen=innen)
        self.assertEqual(aussen, "die Platte P1 ist zu dünn ('die Platte P1').")

    def test_einzahl_und_mehrzahl(self):
        for n, erwartet in ((0, "0 Lagen"), (1, "1 Lage"), (2, "2 Lagen"), (1.5, "1.5 Lagen")):
            with self.subTest(n=n):
                self.assertEqual(T("{n} {n:Lage|Lagen}", n=n), erwartet)

    def test_bricht_ab_wo_der_satz_entsteht(self):
        with self.assertRaises(KeyError):
            T("{fehlt} m", da=1)
        for ohne_namen in ("{} m", "{0} m", "{0.name}"):
            with self.subTest(ohne_namen), self.assertRaises(ValueError):
                T(ohne_namen, name="P1")
        with self.assertRaises(ValueError):
            T("{n:Lage|Lagen|Lagen}", n=2)
        with self.assertRaises(TypeError):
            T("{n:Lage|Lagen}", n="zwei")
        with self.assertRaises(ValueError):
            T("{d:.2q}", d=1.0)


class TestWieEinStr(unittest.TestCase):
    """Im Kern ist ein Satz ein gewöhnlicher deutscher Text."""

    SATZ = T("Platte {name}: h = {h:.0f} mm", name="P1", h=240.0)

    def test_vergleich_schluessel_json(self):
        self.assertEqual(self.SATZ, "Platte P1: h = 240 mm")
        self.assertEqual({self.SATZ: 1}["Platte P1: h = 240 mm"], 1)
        self.assertEqual(json.dumps({"text": self.SATZ}, ensure_ascii=False),
                         '{"text": "Platte P1: h = 240 mm"}')
        self.assertEqual(repr(self.SATZ), repr("Platte P1: h = 240 mm"))

    def test_kopie_ist_er_selbst(self):
        self.assertIs(copy.copy(self.SATZ), self.SATZ)
        self.assertIs(copy.deepcopy({"s": self.SATZ})["s"], self.SATZ)

    def test_gespeichert_wird_das_deutsche(self):
        zurueck = pickle.loads(pickle.dumps(self.SATZ))
        self.assertEqual(zurueck, self.SATZ)
        self.assertIs(type(zurueck), str)

    def test_was_ihn_zu_text_macht_gibt_deutsch(self):
        for text in (f"{self.SATZ}", self.SATZ + ".", " ".join([self.SATZ]), self.SATZ.lower()):
            self.assertIs(type(text), str)
        self.assertEqual(f"bericht.{self.SATZ.lower()}", "bericht.platte p1: h = 240 mm")


class TestAmAusgang(unittest.TestCase):
    """Übersetzt wird am Ausgang: die Vorlage in der Sprache, die Werte mit."""

    def test_vorlage_und_werte(self):
        innen = T("die Platte {name}", name="P1")
        satz = T("{innen} ist zu dünn.", innen=innen)
        with uebersetzt(en, {"die Platte {name}": "the slab {name}",
                             "{innen} ist zu dünn.": "{innen} is too thin."}):
            self.assertEqual(satz.auf("en"), "the slab P1 is too thin.")
            self.assertIs(type(satz.auf("en")), str)
        self.assertEqual(satz.auf("de"), "die Platte P1 ist zu dünn.")
        self.assertIs(type(satz.auf("de")), str)

    def test_fehlt_die_vorlage_kommt_sie_deutsch(self):
        satz = T("{innen} ist zu dünn.", innen=T("die Platte {name}", name="P1"))
        with uebersetzt(en, {"die Platte {name}": "the slab {name}"}):
            self.assertEqual(satz.auf("en"), "the slab P1 ist zu dünn.")

    def test_ohne_uebersetzung_die_deutsche_einzahl(self):
        """Deutsche Wörter nach deutscher Regel, auch wo Französisch für 0 die Einzahl nähme."""
        self.assertEqual(T("{n} {n:Lage|Lagen}", n=0).auf("fr"), "0 Lagen")

    def test_einzahl_nach_der_sprache(self):
        with uebersetzt(fr, {"{n} {n:Lage|Lagen}": "{n} {n:nappe|nappes}"}), \
                uebersetzt(en, {"{n} {n:Lage|Lagen}": "{n} {n:layer|layers}"}):
            for n, de, englisch, franzoesisch in ((0, "0 Lagen", "0 layers", "0 nappe"),
                                                  (1, "1 Lage", "1 layer", "1 nappe"),
                                                  (1.5, "1.5 Lagen", "1.5 layers", "1.5 nappe"),
                                                  (2, "2 Lagen", "2 layers", "2 nappes")):
                satz = T("{n} {n:Lage|Lagen}", n=n)
                self.assertEqual((satz, satz.auf("en"), satz.auf("fr")),
                                 (de, englisch, franzoesisch))

    def test_daten(self):
        satz = T("die Platte {name}", name="P1")
        daten = {"titel": satz, "werte": (1, satz, [satz, "frei"]), "zahl": 2.5, satz: satz}
        with uebersetzt(it, {"die Platte {name}": "la piastra {name}"}):
            heraus = auf(daten, "it")
        self.assertEqual(heraus, {"titel": "la piastra P1", "zahl": 2.5,
                                  "werte": (1, "la piastra P1", ["la piastra P1", "frei"]),
                                  "die Platte P1": "la piastra P1"})
        schluessel = next(k for k in heraus if k == "die Platte P1")
        self.assertIs(type(schluessel), T, "ein Schlüssel bleibt, wie er ist")
        self.assertIs(daten["werte"][1], satz, "die Daten selbst ändern sich nicht")
        self.assertIs(auf(daten, "de"), daten)

    def test_ohne_satz_kommt_es_selbst(self):
        zahlen = {"x": [0.0, 0.5, 1.0], "name": "P1", "satz": T("und")}
        heraus = auf(zahlen, "it")
        self.assertEqual(heraus["satz"], "e")
        self.assertIs(heraus["x"], zahlen["x"], "eine lange Reihe wird nicht kopiert")
        self.assertIs(auf(zahlen["x"], "it"), zahlen["x"])


class TestWerteVonDamals(unittest.TestCase):
    """Der Satz liest seine Werte, wo er entsteht -- wie der f-String."""

    def test_spaeter_geaendert(self):
        platte = SimpleNamespace(name="P1", h=[240, 260])
        satz = T("die Platte {p.name}, h = {p.h[1]} mm", p=platte)
        platte.name, platte.h = "P2", [300, 320]
        with uebersetzt(it, {"die Platte {p.name}, h = {p.h[1]} mm":
                             "la piastra {p.name}, h = {p.h[1]} mm"}):
            self.assertEqual(satz.auf("it"), "la piastra P1, h = 260 mm")
        self.assertEqual(satz.werte, {"p.name": "P1", "p.h[1]": 260},
                         "nur die Werte bleiben, nicht die Platte")


class TestFalscheUebersetzung(unittest.TestCase):
    """Was nicht zu seiner Vorlage passt, kostet nie eine Antwort."""

    FALSCH = {
        "die Platte {name}": "la piastra {nome}",
        "{n} {n:Lage|Lagen}": "{n} {n:strato|strati|strati}",
        "{art:einen} fehlt": "manca {art:einen}",
        "{art:m=Neuer|f=Neue|n=Neues}": "{art:m=Nuovo}",
        "offen {name}": "aperto {name",
        "{x!r}": "{x!r:strato|strati}",
        "Es fehlt Beton.": "Manca [Calcestruzzo:del].",
    }

    def test_laedt_nicht(self):
        with uebersetzt(it, self.FALSCH):
            meldungen = maengel("it")
            self.assertEqual(len(meldungen), len(self.FALSCH), meldungen)
            self.assertIn("«die Platte {name}» (it): die Felder ['nome'] statt ['name']",
                          meldungen)
            self.assertFalse(set(self.FALSCH) & set(sprache.text._saetze("it")))
            self.assertEqual(T("die Platte {name}", name="P1").auf("it"), "die Platte P1")
            self.assertEqual(T("{n} {n:Lage|Lagen}", n=2).auf("it"), "2 Lagen")

    def test_geht_mit_den_werten_nicht_auf(self):
        with uebersetzt(en, {"{h:.0f} mm": "{h:d} millimetres"}):
            self.assertEqual(maengel("en"), [])
            self.assertEqual(T("{h:.0f} mm", h=240).auf("en"), "240 millimetres")
            self.assertEqual(T("{h:.0f} mm", h=240.0).auf("en"), "240 mm")

    def test_unbekannte_sprache(self):
        satz = T("die Platte {name}", name="P1")
        for falsch in ("es", "text", "DE", ""):
            with self.subTest(falsch), self.assertRaises(ValueError):
                satz.auf(falsch)


class TestPruefsprache(unittest.TestCase):
    """In der Prüfsprache steht jedes Stück einer Vorlage in ‹…›, sonst nichts."""

    def test_stuecke(self):
        satz = T("{innen} hat {n} {n:Lage|Lagen}.", innen=T("Platte {name}", name="P1"), n=2)
        self.assertEqual(satz.auf(PRUEFSPRACHE), "‹Platte ›P1‹ hat ›2‹ ›‹Lagen›‹.›")

    def test_was_durch_keine_vorlage_ging_bleibt_ohne(self):
        satz = T("{grund}", grund=f"die Platte {'P1'} ist zu dünn")
        self.assertEqual(satz.auf(PRUEFSPRACHE), "die Platte P1 ist zu dünn")

    def test_das_wort_einer_wahl_ist_markiert(self):
        """«unten» aus einer Zugseite bliebe in jeder Sprache deutsch: die Probe soll es sehen."""
        from opencivil.querschnitt.zugseite import Zugseite
        satz = T("Bewehrungsgehalt {seite}", seite=Zugseite.UNTEN)
        self.assertEqual(satz, "Bewehrungsgehalt unten")
        self.assertEqual(satz.auf(PRUEFSPRACHE), "‹Bewehrungsgehalt ›⸢unten⸣")
        self.assertEqual(T("{s}", s=Zugseite.UNTEN.beschriftung).auf(PRUEFSPRACHE), "‹Zug unten›")


class TestAufzaehlung(unittest.TestCase):

    def test_deutsch_wie_bisher(self):
        self.assertEqual(aufgezaehlt(["A"]), "A")
        self.assertEqual(aufgezaehlt(["A", "B"]), "A und B")
        self.assertEqual(aufgezaehlt(["A", "B", "C"], "oder"), "A, B oder C")
        self.assertEqual(aufgezaehlt(["A", ""]), "A")

    def test_wort_und_teile_uebersetzt(self):
        teile = ["P1", T("die Wand {name}", name="W1"), "P2"]
        with uebersetzt(fr, {"die Wand {name}": "le mur {name}"}):
            self.assertEqual(aufgezaehlt(teile).auf("fr"), "P1, le mur W1 et P2")
            self.assertEqual(aufgezaehlt(teile, "oder").auf("fr"), "P1, le mur W1 ou P2")
        self.assertEqual(aufgezaehlt(["P1", "P2"]).auf("en"), "P1 and P2")
        self.assertEqual(aufgezaehlt(["P1", "P2"]).auf("it"), "P1 e P2")
        self.assertEqual(aufgezaehlt(["P1", "P2"]).auf(PRUEFSPRACHE), "P1 ‹und› P2")

    def test_nur_und_oder(self):
        with self.assertRaises(KeyError):
            aufgezaehlt(["A", "B"], "sowie")

    def test_eine_beschriftung_mitten_im_satz_klein(self):
        """Wie in einem verbundenen Satz: nach dem ersten Teil, und mitten im Satz auch der erste."""
        schicht = beschriftung(T("Schicht {nummer}", nummer=2))
        with uebersetzt(fr, {"Schicht {nummer}": "Couche {nummer}",
                             "Zu sehen: {was}.": "À voir\u202f: {was}."}):
            self.assertEqual(aufgezaehlt(["S1", schicht]).auf("fr"), "S1 et couche 2")
            self.assertEqual(aufgezaehlt([schicht, "S1"]).auf("fr"), "Couche 2 et S1")
            self.assertEqual(T("Zu sehen: {was}.", was=aufgezaehlt([schicht, "S1"])).auf("fr"),
                             "À voir\u202f: couche 2 et S1.")
        self.assertEqual(aufgezaehlt(["S1", schicht]), "S1 und Schicht 2")


class TestZusammenhang(unittest.TestCase):
    """Ein Wort, zwei Bedeutungen (Schritt 7.4): «Feld» der Maske, «Feld» eines Balkens."""

    def test_zwei_zusammenhaenge_zwei_uebersetzungen(self):
        maske, balken = T("Feld", zusammenhang="maske"), T("Feld")
        self.assertEqual((maske, balken), ("Feld", "Feld"))
        with uebersetzt(fr, {"Feld|maske": "Champ", "Feld": "Travée"}):
            self.assertEqual((maske.auf("fr"), balken.auf("fr")), ("Champ", "Travée"))
            self.assertEqual(T("Feld", zusammenhang="knopf").auf("fr"), "Travée")
        self.assertEqual(maske.auf("en"), "Feld")

    def test_ein_zusammenhang_ist_ein_name(self):
        for falsch in ("Maske", "die maske", "maske|x"):
            with self.subTest(falsch), self.assertRaises(ValueError):
                T("Feld", zusammenhang=falsch)


class TestVerbunden(unittest.TestCase):
    """Sätze mit einem Trenner dazwischen -- seit 2026-12-12 statt ``join``."""

    def test_deutsch_wie_join(self):
        self.assertEqual(verbunden(["A", T("B")], ", "), "A, B")
        self.assertIs(type(verbunden(["A", "B"])), str)
        self.assertEqual(verbunden([T("A"), "B", "C"], "; "), "A; B; C")
        self.assertEqual(verbunden([], "; "), "")

    def test_je_teil_uebersetzt(self):
        teile = [T("die Wand {name}", name="W1"), "P2"]
        with uebersetzt(fr, {"die Wand {name}": "le mur {name}", "{a}; {b}": "{a}\u202f; {b}"}):
            self.assertEqual(verbunden(teile, " – ").auf("fr"), "le mur W1 – P2")
            self.assertEqual(verbunden(teile, "; ").auf("fr"), "le mur W1\u202f; P2")

    def test_ein_trenner_der_nicht_ueberall_gleich_ist(self):
        with self.assertRaises(ValueError):
            verbunden(["A", "B"], " und ")

    def test_ohne_punkt(self):
        satz = ohne_punkt(T("zu dünn {name}.", name="P1"))
        self.assertEqual(satz, "zu dünn P1")
        with uebersetzt(en, {"zu dünn {name}.": "too thin {name}."}):
            self.assertEqual(satz.auf("en"), "too thin P1")
        self.assertEqual(satz.auf(PRUEFSPRACHE), "‹zu dünn ›P1‹›")
        self.assertEqual(ohne_punkt("zu dünn."), "zu dünn")

    def test_eingesetzt(self):
        # ``str.replace`` gäbe gewöhnlichen, deutschen Text zurück: so
        # standen die Beschreibungen der Felder in jeder Sprache deutsch.
        saetze = {"Dicke der #": "thickness of #", "Schicht {nummer}": "layer {nummer}"}
        with uebersetzt(en, saetze):
            satz = eingesetzt(T("Dicke der #"), "#", T("Schicht {nummer}", nummer=2))
            self.assertEqual(satz, "Dicke der Schicht 2")
            self.assertEqual(satz.auf("en"), "thickness of layer 2")
            ohne = T("Höhe")
            self.assertIs(eingesetzt(ohne, "#", T("Schicht {nummer}", nummer=2)), ohne)
        self.assertEqual(eingesetzt("Dicke der #", "#", "Wand"), "Dicke der Wand")


class TestGemischt(unittest.TestCase):
    """Ein Satz mit Teilen, die kein Text sind -- seit 2026-12-13 für die Zeilen unter Bildern."""

    def setUp(self):
        self.satz = T("Schnitt im Abstand {a} um die Stütze, {n:Teil|Teile}.",
                      a=("formel", "d/2"), n=2)
        self.gemischt = Gemischt(self.satz, lambda w: isinstance(w, tuple), lambda s: s)

    def test_deutsch_in_stuecken(self):
        self.assertEqual(self.gemischt, ["Schnitt im Abstand ", ("formel", "d/2"),
                                         " um die Stütze, Teile."])
        self.assertIs(sprache.auf(self.gemischt, "de"), self.gemischt)

    def test_die_teile_wo_die_uebersetzung_sie_hat(self):
        with uebersetzt(fr, {"Schnitt im Abstand {a} um die Stütze, {n:Teil|Teile}.":
                             "Autour du poteau, à {a}, {n:part|parts}."}):
            self.assertEqual(sprache.auf({"z": [self.gemischt]}, "fr"),
                             {"z": [["Autour du poteau, à ", ("formel", "d/2"), ", parts."]]})

    def test_ein_teil_am_rand_gibt_kein_leeres_stueck(self):
        satz = T("{a} genügt.", a=("formel", "x"))
        self.assertEqual(Gemischt(satz, lambda w: isinstance(w, tuple), lambda s: s),
                         [("formel", "x"), " genügt."])

    def test_als_json(self):
        self.assertEqual(json.loads(json.dumps(self.gemischt)),
                         ["Schnitt im Abstand ", ["formel", "d/2"], " um die Stütze, Teile."])


class TestBeschriftung(unittest.TestCase):
    """Eine Beschriftung steht für sich gross und beginnt mitten in einem Satz klein."""

    UEBERSETZT = {"Zug unten": "Traction en bas", "Vergrösserungsfaktor, {zug}":
                  "Facteur d’amplification, {zug}", "{zug}, M_Ed = 0": "{zug}, M_Ed = 0",
                  "SIA-Lage": "SIA-Lage"}

    def test_mitten_im_satz_klein(self):
        zug = beschriftung(T("Zug unten"))
        with uebersetzt(fr, self.UEBERSETZT):
            self.assertEqual(zug.auf("fr"), "Traction en bas")
            self.assertEqual(T("Vergrösserungsfaktor, {zug}", zug=zug).auf("fr"),
                             "Facteur d’amplification, traction en bas")
            self.assertEqual(verbunden((T("Vergrösserungsfaktor, {zug}", zug="x"), zug), " – ")
                             .auf("fr"), "Facteur d’amplification, x – traction en bas")
            self.assertEqual(T("{zug}, M_Ed = 0", zug=zug).auf("fr"), "Traction en bas, M_Ed = 0")

    def test_deutsch_bleibt(self):
        zug = beschriftung(T("Zug unten"))
        self.assertEqual(T("Vergrösserungsfaktor, {zug}", zug=zug), "Vergrösserungsfaktor, Zug unten")
        self.assertIs(type(beschriftung("Zug unten")), str)

    def test_abkuerzung_bleibt(self):
        with uebersetzt(fr, self.UEBERSETZT):
            self.assertEqual(T("Vergrösserungsfaktor, {zug}", zug=beschriftung(T("SIA-Lage")))
                             .auf("fr"), "Facteur d’amplification, SIA-Lage")


class TestSatzanfang(unittest.TestCase):

    def test_ein_satz_in_jeder_sprache(self):
        satz = satzanfang(T("an der Stufe {name}", name="S1"))
        self.assertEqual(satz, "An der Stufe S1")
        with uebersetzt(en, {"an der Stufe {name}": "at the step {name}"}):
            self.assertEqual(satz.auf("en"), "At the step S1")

    def test_text_bleibt_text(self):
        self.assertIs(type(satzanfang("dicke h")), str)
        self.assertEqual(satzanfang(T("η_a = {x}", x=0.8)), "η_a = 0.8")

    def test_ein_wort_aus_einem_buchstaben(self):
        for modul, uebersetzung, erwartet in ((en, "a step {name}", "A step S1"),
                                              (fr, "à l’étape {name}", "À l’étape S1"),
                                              (it, "è la fase {name}", "È la fase S1")):
            sprache_ = modul.__name__.rsplit(".", 1)[1]
            with self.subTest(sprache_), uebersetzt(modul, {"an der Stufe {name}": uebersetzung}):
                self.assertEqual(satzanfang(T("an der Stufe {name}", name="S1")).auf(sprache_),
                                 erwartet)
        self.assertEqual(satzanfang(T("h = {x} m", x=1)).auf("en"), "h = 1 m")


class TestMeldung(unittest.TestCase):

    def test_satz_einer_ausnahme(self):
        satz = T("die Platte {name} fehlt.", name="P1")
        self.assertIs(meldung_von(ValueError(satz)), satz)
        self.assertEqual(meldung_von(ValueError("nur Text")), "nur Text")
        self.assertEqual(meldung_von(KeyError("k")), "'k'")

    def test_nur_wenn_der_satz_die_ganze_meldung_ist(self):
        class EigeneMeldung(Exception):
            def __str__(self):
                return f"Ort: {self.args[0]}"

        self.assertEqual(meldung_von(EigeneMeldung(T("zu dünn."))), "Ort: zu dünn.")


class TestSprachen(unittest.TestCase):

    def test_vier_und_fertig(self):
        self.assertEqual(list(SPRACHEN), ["de", "en", "fr", "it"])
        self.assertIs(fassung.SPRACHEN, SPRACHEN)
        self.assertIn("de", FERTIG)
        self.assertLessEqual(set(FERTIG), set(SPRACHEN))
        self.assertNotIn(PRUEFSPRACHE, SPRACHEN)

    def test_jede_sprache_hat_ihr_modul(self):
        for kuerzel in SPRACHEN:
            with self.subTest(kuerzel):
                modul = getattr(__import__(f"opencivil.core.sprache.{kuerzel}").core.sprache,
                                kuerzel)
                self.assertIn(modul.EINZAHL, sprache.text.EINZAHL)
                self.assertIsInstance(modul.EINBUCHSTABIG, frozenset)
                self.assertTrue(all(len(wort) == 1 for wort in modul.EINBUCHSTABIG))
                if kuerzel != "de":
                    self.assertEqual(set(modul.SAETZE) >= {"und", "oder"}, True)


if __name__ == "__main__":
    unittest.main()
