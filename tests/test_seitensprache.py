"""
Die Sätze der Seite in jeder Sprache (Schritt 6.6): ``t('…')`` in
``web/js/sprache.js`` setzt ein wie ``T`` im Kern, und die Brücke findet
jeden Satz, den die Seite so nennt (:mod:`opencivil.web.seitensprache`).
Dieselben Fälle laufen in Python und in node.
"""

import base64
import contextlib
import json
import re
import unittest
from unittest import mock

from opencivil.core.sprache import FERTIG, SPRACHEN, T, aufgezaehlt, sprachmodul, uebersetzungen
from opencivil.core.sprache.text import _saetze, schluessel
from opencivil.web import bruecke, seitensprache
from tests.node import NODE, ausfuehren

#: Je Fall: der Satz, seine Werte und sein Zusammenhang -- nur, was die Seite einsetzt.
FAELLE = [
    ("Feld", {}, ""),
    ("Feld", {}, "maske"),
    ("Feld", {}, "knopf"),
    ("Darstellung", {}),
    ("Projekt «{name}»", {"name": "Halle"}),
    ("{n} {n:Projekt|Projekte}", {"n": 0}),
    ("{n} {n:Projekt|Projekte}", {"n": 1}),
    ("{n} {n:Projekt|Projekte}", {"n": 2}),
    ("{n} {n:Projekt|Projekte} in «{größe}»", {"n": 1.5, "größe": "Länge"}),
    ("{n:|e} ohne Wort in der Einzahl", {"n": 3}),
    ("Nicht übersetzt: {n} {n:Lage|Lagen}", {"n": 0}),
]
FAELLE = [(satz, werte, *zusammenhang) for satz, werte, *zusammenhang in FAELLE]
FAELLE = [fall if len(fall) == 3 else (*fall, "") for fall in FAELLE]

#: Erfundene Übersetzungen der Fälle -- ausser dem letzten: er bleibt deutsch.
UEBERSETZT = {
    "en": {"Feld": "Span", "Feld|maske": "Field", "Darstellung": "Appearance", "Projekt «{name}»": "Project “{name}”",
           "{n} {n:Projekt|Projekte}": "{n} {n:project|projects}",
           "{n} {n:Projekt|Projekte} in «{größe}»":
               "{n} {n:project|projects} in “{größe}”",
           "{n:|e} ohne Wort in der Einzahl": "{n:one|many} with a word"},
    "fr": {"Feld": "Travée", "Feld|maske": "Champ", "Darstellung": "Affichage", "Projekt «{name}»": "Projet « {name} »",
           "{n} {n:Projekt|Projekte}": "{n} {n:projet|projets}",
           "{n} {n:Projekt|Projekte} in «{größe}»": "{n} {n:projet|projets} en « {größe} »",
           "{n:|e} ohne Wort in der Einzahl": "{n:un|plusieurs}"},
    "it": {"Feld": "Campata", "Darstellung": "Aspetto", "Projekt «{name}»": "Progetto «{name}»",
           "{n} {n:Projekt|Projekte}": "{n} {n:progetto|progetti}",
           "{n} {n:Projekt|Projekte} in «{größe}»":
               "{n} {n:progetto|progetti} in «{größe}»",
           "{n:|e} ohne Wort in der Einzahl": "{n:uno|molti}"},
}

#: Aufzählungen, wie die Seite sie mit `aufzaehlen` schreibt -- gleich wie
#: `aufgezaehlt` im Kern.
AUFZAEHLUNGEN = [(["A"], "und"), (["A", "B"], "und"), (["A", "B", "C"], "und"),
                 (["A", "B", "C"], "oder")]

#: In node: je Sprache jeden Fall mit ihrer Tafel einsetzen, dazu `t` selbst.
PROGRAMM = r"""
const s = await import('data:text/javascript;base64,%s');
let eingabe = '';
for await (const stueck of process.stdin) eingabe += stueck;
const { faelle, tafeln } = JSON.parse(eingabe);
const AUFZAEHLUNGEN = __AUFZAEHLUNGEN__;
const heraus = {};
for (const [sprache, tafel] of Object.entries(tafeln)) {
  heraus[sprache] = faelle.map(([satz, werte, zusammenhang]) =>
    s.einsetzen(satz, werte, tafel, zusammenhang));
}
let fehlt = null;
try { s.t('{a} und {b}', { a: 1 }); } catch (fehler) { fehlt = fehler.message; }
process.stdout.write(JSON.stringify({
  heraus, sprache: s.SPRACHE, angeboten: s.angeboten(), sprachen: s.SPRACHEN,
  fertig: s.FERTIG, t: s.t('{n} {n:Lage|Lagen}', { n: 1 }), fehlt,
  aufgezaehlt: AUFZAEHLUNGEN.map(([teile, wort]) => s.aufzaehlen(teile, wort)),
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
            cls.kern = {s: [T(satz, zusammenhang=z, **werte).auf(s) for satz, werte, z in FAELLE]
                        for s in SPRACHEN}
            schluessel_ = {schluessel(satz, z) for satz, _, z in FAELLE}
            tafeln = {s: {"einzahl": sprachmodul(s).EINZAHL,
                          "saetze": {k: uebersetzungen(s)[k] for k in schluessel_
                                     if k in uebersetzungen(s)}}
                      for s in SPRACHEN}
        programm = PROGRAMM.replace("__AUFZAEHLUNGEN__", json.dumps(AUFZAEHLUNGEN))
        cls.seite = ausfuehren(programm % base64.b64encode(modul).decode(),
                               eingabe=json.dumps({"faelle": FAELLE, "tafeln": tafeln}))

    def test_jeder_fall_in_jeder_sprache(self):
        self.assertEqual(self.seite["heraus"], self.kern)

    def test_die_faelle_pruefen_etwas(self):
        """Französisch nimmt für 0 und 1.5 die Einzahl, sonst keine; ohne Übersetzung deutsch."""
        # Ein Zusammenhang ohne eigene Übersetzung nimmt die gewöhnliche.
        self.assertEqual(self.kern["fr"][:3], ["Travée", "Champ", "Travée"])
        self.assertEqual(self.kern["it"][:3], ["Campata"] * 3)
        self.assertEqual(self.kern["de"][:3], ["Feld"] * 3)
        self.assertEqual(self.kern["fr"][5:9], ["0 projet", "1 projet", "2 projets",
                                                "1.5 projet en « Länge »"])
        self.assertEqual(self.kern["en"][5], "0 projects")
        self.assertEqual(self.kern["fr"][-1], "Nicht übersetzt: 0 Lagen")

    def test_aufzaehlen_wie_im_kern(self):
        self.assertEqual(self.seite["aufgezaehlt"],
                         [str(aufgezaehlt(teile, wort)) for teile, wort in AUFZAEHLUNGEN])

    def test_in_node_deutsch(self):
        s = self.seite
        self.assertEqual((s["sprache"], s["angeboten"], s["fertig"], s["t"]),
                         ("de", list(FERTIG), list(FERTIG), "1 Lage"))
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

    def test_der_zusammenhang(self):
        text = ("t('Feld', {}, 'maske'); t('{n} Stäbe', { n: f(a, b), s: `${g({ x: 1 })}` },\n"
                "  'balken'); t('Feld', { a: [1, 2] }); t('Feld', {},)")
        self.assertEqual(list(seitensprache.saetze_in(text)),
                         ["Feld|maske", "{n} Stäbe|balken", "Feld", "Feld"])
        with self.assertRaisesRegex(ValueError, "Kleinbuchstaben"):
            list(seitensprache.saetze_in("t('Feld', {}, 'Maske')"))

    def test_kein_fester_text_bricht_ab(self):
        for text in ("t(satz)", "t(`mit ${wert}`)", "t('a' + b)", "t('a'.trim())"):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, r"^probe\.js:1: "):
                list(seitensprache.saetze_in(text, "probe.js"))

    def test_was_index_html_markiert(self):
        html = ('<h2 data-t="text">Projekt</h2>\n'
                '<button data-t="title text" title="Rechnen – alle">\n  Rechnen\n</button>\n'
                '<input data-t="placeholder" placeholder="Name"><p>bleibt</p>')
        self.assertEqual(seitensprache.saetze_der_seite(html),
                         [(1, "Projekt"), (2, "Rechnen – alle"), (2, "Rechnen"), (5, "Name")])
        for falsch, grund in (('<p data-t="text">a <b>b</b></p>', "wird ganz ersetzt"),
                              ('<p data-t="title">a</p>', "hat es nicht"),
                              ('<p data-t="text"> </p>', "keinen")):
            with self.subTest(html=falsch), self.assertRaisesRegex(ValueError, grund):
                seitensprache.saetze_der_seite(falsch)

    def test_die_saetze_von_index_html_gehoeren_dazu(self):
        self.assertIn("Zusammenfassung", seitensprache.saetze())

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

    def test_nur_was_die_seite_einsetzen_kann(self):
        """
        Die Seite setzt nur ``{name}`` und ``{n:eins|viele}`` ein (``FELD`` in
        sprache.js). Eine Formatangabe wie ``{x:.2f}`` prüft der Kern nicht --
        er vergleicht nur die Namen --, und die Seite liesse sie als Text stehen.
        """
        feld = re.compile(r"\{[^\W\d]\w*(?::[^{}|]*\|[^{}|]*)?\}")
        falsch = [f"{s}: {satz!r}" for s in SPRACHEN if s != "de"
                  for deutsch, satz in seitensprache.tafel(s)["saetze"].items()
                  for text in (deutsch, satz)
                  for luecke in re.findall(r"\{[^{}]*\}", text) if not feld.fullmatch(luecke)]
        self.assertEqual(falsch, [])


if __name__ == "__main__":
    unittest.main()
