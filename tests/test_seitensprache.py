"""
Die Sätze der Seite in jeder Sprache (Schritt 6.6): ``t('…')`` in
``web/js/sprache.js`` setzt ein wie ``T`` im Kern, und die Brücke findet
jeden Satz, den die Seite so nennt (:mod:`opencivil.web.seitensprache`).
Dieselben Fälle laufen in Python und in node.
"""

import base64
import contextlib
import json
import unittest
from unittest import mock

from opencivil.core.sprache import SPRACHEN, T, sprachmodul, uebersetzungen
from opencivil.core.sprache.text import _saetze
from opencivil.web import bruecke, seitensprache
from tests.node import NODE, ausfuehren

#: Je Fall: der Satz und seine Werte -- nur, was die Seite einsetzt.
FAELLE = [
    ("Darstellung", {}),
    ("Projekt «{name}»", {"name": "Halle"}),
    ("{n} {n:Projekt|Projekte}", {"n": 0}),
    ("{n} {n:Projekt|Projekte}", {"n": 1}),
    ("{n} {n:Projekt|Projekte}", {"n": 2}),
    ("{n} {n:Projekt|Projekte} in «{größe}»", {"n": 1.5, "größe": "Länge"}),
    ("{n:|e} ohne Wort in der Einzahl", {"n": 3}),
    ("Nicht übersetzt: {n} {n:Lage|Lagen}", {"n": 0}),
]

#: Erfundene Übersetzungen der Fälle -- ausser dem letzten: er bleibt deutsch.
UEBERSETZT = {
    "en": {"Darstellung": "Appearance", "Projekt «{name}»": "Project “{name}”",
           "{n} {n:Projekt|Projekte}": "{n} {n:project|projects}",
           "{n} {n:Projekt|Projekte} in «{größe}»":
               "{n} {n:project|projects} in “{größe}”",
           "{n:|e} ohne Wort in der Einzahl": "{n:one|many} with a word"},
    "fr": {"Darstellung": "Affichage", "Projekt «{name}»": "Projet « {name} »",
           "{n} {n:Projekt|Projekte}": "{n} {n:projet|projets}",
           "{n} {n:Projekt|Projekte} in «{größe}»": "{n} {n:projet|projets} en « {größe} »",
           "{n:|e} ohne Wort in der Einzahl": "{n:un|plusieurs}"},
    "it": {"Darstellung": "Aspetto", "Projekt «{name}»": "Progetto «{name}»",
           "{n} {n:Projekt|Projekte}": "{n} {n:progetto|progetti}",
           "{n} {n:Projekt|Projekte} in «{größe}»":
               "{n} {n:progetto|progetti} in «{größe}»",
           "{n:|e} ohne Wort in der Einzahl": "{n:uno|molti}"},
}

#: In node: je Sprache jeden Fall mit ihrer Tafel einsetzen, dazu `t` selbst.
PROGRAMM = r"""
const s = await import('data:text/javascript;base64,%s');
let eingabe = '';
for await (const stueck of process.stdin) eingabe += stueck;
const { faelle, tafeln } = JSON.parse(eingabe);
const heraus = {};
for (const [sprache, tafel] of Object.entries(tafeln)) {
  heraus[sprache] = faelle.map(([satz, werte]) => s.einsetzen(satz, werte, tafel));
}
let fehlt = null;
try { s.t('{a} und {b}', { a: 1 }); } catch (fehler) { fehlt = fehler.message; }
process.stdout.write(JSON.stringify({
  heraus, sprache: s.SPRACHE, angeboten: s.angeboten(), sprachen: s.SPRACHEN,
  fertig: s.FERTIG, t: s.t('{n} {n:Lage|Lagen}', { n: 1 }), fehlt,
}));
"""


@contextlib.contextmanager
def uebersetzt():
    """Für einen Test: die erfundenen Übersetzungen, geladen davor und danach neu."""
    with contextlib.ExitStack() as stapel:
        stapel.callback(_saetze.cache_clear)
        for sprache, saetze in UEBERSETZT.items():
            stapel.enter_context(mock.patch.dict(sprachmodul(sprache).SAETZE, saetze))
        _saetze.cache_clear()
        yield


@unittest.skipUnless(NODE, "ohne node")
class TestWieImKern(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        modul = (bruecke.WURZEL / "web" / "js" / "sprache.js").read_bytes()
        with uebersetzt():
            cls.kern = {s: [T(satz, **werte).auf(s) for satz, werte in FAELLE]
                        for s in SPRACHEN}
            tafeln = {s: {"einzahl": sprachmodul(s).EINZAHL,
                          "saetze": {satz: uebersetzungen(s)[satz] for satz, _ in FAELLE
                                     if satz in uebersetzungen(s)}}
                      for s in SPRACHEN}
        cls.seite = ausfuehren(PROGRAMM % base64.b64encode(modul).decode(),
                               eingabe=json.dumps({"faelle": FAELLE, "tafeln": tafeln}))

    def test_jeder_fall_in_jeder_sprache(self):
        self.assertEqual(self.seite["heraus"], self.kern)

    def test_die_faelle_pruefen_etwas(self):
        """Französisch nimmt für 0 und 1.5 die Einzahl, sonst keine; ohne Übersetzung deutsch."""
        self.assertEqual(self.kern["fr"][2:6], ["0 projet", "1 projet", "2 projets",
                                                "1.5 projet en « Länge »"])
        self.assertEqual(self.kern["en"][2], "0 projects")
        self.assertEqual(self.kern["fr"][-1], "Nicht übersetzt: 0 Lagen")

    def test_in_node_deutsch(self):
        s = self.seite
        self.assertEqual((s["sprache"], s["angeboten"], s["fertig"], s["t"]),
                         ("de", ["de"], ["de"], "1 Lage"))
        self.assertEqual(s["sprachen"], SPRACHEN)
        self.assertIn("«b»", s["fehlt"])


class TestDieSaetzeDerSeite(unittest.TestCase):

    def test_feste_texte(self):
        text = ("t('Ein Satz'); x.t('kein'); set('auch nicht'); t(\"zwei\", {}); "
                "t('lang ' +\n    'und weiter', { n }); t(`Backtick`)")
        self.assertEqual(list(seitensprache.saetze_in(text)),
                         ["Ein Satz", "zwei", "lang und weiter", "Backtick"])
        self.assertEqual(list(seitensprache.saetze_in(r"t('läuft \'so\'')")),
                         ["läuft 'so'"])

    def test_kein_fester_text_bricht_ab(self):
        for text in ("t(satz)", "t(`mit ${wert}`)", "t('a' + b)", "t('a'.trim())"):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, r"^probe\.js:1: "):
                list(seitensprache.saetze_in(text, "probe.js"))

    def test_die_tafel_nimmt_nur_saetze_der_seite(self):
        with uebersetzt(), mock.patch.object(seitensprache, "saetze",
                                             return_value=["Darstellung", "Fehlt"]):
            self.assertEqual(seitensprache.tafel("fr"),
                             {"einzahl": "unter_zwei", "saetze": {"Darstellung": "Affichage"}})

    def test_die_tafeln_sind_auf_dem_stand(self):
        self.assertTrue(bruecke.sprachen_stimmen(),
                        "Die Tafeln unter web/sprachen/ oder die Sprachen in sprache.js passen "
                        "nicht zum Kern: 'python3 -m opencivil.web.bruecke' laufen lassen.")
        tafel = {p.relative_to(bruecke.WURZEL).as_posix() for p in bruecke.tafeldateien()}
        self.assertLessEqual({"web/sprachen/en.json", "web/sprachen/fr.json",
                              "web/sprachen/it.json", "web/js/sprache.js"}, tafel)


if __name__ == "__main__":
    unittest.main()
