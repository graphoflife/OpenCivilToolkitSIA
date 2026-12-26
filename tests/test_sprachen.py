"""
Die Übersetzungen und was noch deutsch ist (Schritt 6.7).

- Jede Übersetzung gehört zu einer Vorlage, die es gibt; ein ``T`` bekommt
  immer einen festen Text.
- Die Schrift jeder Sprache, nach der Tafel ``SCHRIFT`` in ``werkzeug/sprachquellen.py``.
- Ein Fachbegriff steht in einer Übersetzung über ``[Begriff:form]``, nie
  als Wort: sonst folgte er dem Lexikon nicht.
- Fertig (``FERTIG``) ist nur eine Sprache, die alles übersetzt hat.
- Die Sperrklinke: je Modul, wie viele deutsche Texte noch ausserhalb einer
  Vorlage stehen (``tests/sprachprobe.json``). Die Zahl darf nur sinken; ist
  sie gesunken, hält man das fest::

      python3 -m tests.test_sprachen --uebernehmen
"""

import ast
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from opencivil import fassung
from opencivil.core.sprache import FERTIG, SPRACHEN, sprachmodul
from tests.skripte import skript

WURZEL = Path(__file__).resolve().parents[1]
SPERRKLINKE = WURZEL / "tests" / "sprachprobe.json"
quellen = skript("sprachquellen")

SCHMAL = quellen.SCHMAL

#: Der Name eines Felds einer Vorlage, ohne Angabe.
_FELDNAMEN = re.compile(r"\{([^{}:!]+)[^{}]*\}")
schrift_falsch = quellen.schrift_falsch

#: «Was ist neu» bis zu dieser Fassung ist veröffentlicht, wie es ist; die
#: Schrift gilt ab der nächsten.
VEROEFFENTLICHT = "1.1.1"


class TestVorlagen(unittest.TestCase):

    def test_der_zusammenhang_gehoert_zum_schluessel(self):
        self.assertEqual(quellen._fest(ast.parse('T("Feld", zusammenhang="maske")').body[0].value),
                         "Feld|maske")
        self.assertIsNone(quellen._fest(ast.parse('T("Feld", zusammenhang=z)').body[0].value))

    def test_t_bekommt_einen_festen_text(self):
        """``T(f"…")`` oder ``T(name)`` setzte jedes Mal eine andere Vorlage -- keine übersetzte."""
        self.assertEqual(quellen.nicht_fest(), [])

    def test_keine_uebersetzung_ist_verwaist(self):
        for sprache in SPRACHEN:
            if sprache != "de":
                with self.subTest(sprache=sprache):
                    self.assertEqual(
                        quellen.verwaist(sprache), [],
                        "Ihr deutscher Satz hat sich geändert: "
                        "'python3 werkzeug/sprache_nachziehen.py' zieht sie nach.")

    def test_zu_pruefen_hat_eine_uebersetzung(self):
        for sprache in SPRACHEN:
            if sprache != "de":
                with self.subTest(sprache=sprache):
                    modul = sprachmodul(sprache)
                    self.assertLessEqual(set(modul.ZU_PRUEFEN), set(modul.SAETZE))

    def test_fertig_ist_nur_was_alles_uebersetzt_hat(self):
        for sprache in FERTIG:
            with self.subTest(sprache=sprache):
                self.assertEqual(quellen.bereit(sprache), [])

    def test_bereit_nennt_was_fehlt(self):
        with mock.patch.object(quellen, "fehlend", return_value=[]), \
                mock.patch.object(quellen, "maengel", return_value=[]):
            self.assertEqual(quellen.bereit("en"), [])
            with mock.patch.object(sprachmodul("en"), "ZU_PRUEFEN", frozenset({"und"})):
                self.assertEqual(quellen.bereit("en"), ["1 Übersetzungen noch zu prüfen"])
        with mock.patch.object(quellen, "fehlend", return_value=["Sprache"]):
            self.assertIn("1 Vorlagen ohne Übersetzung", quellen.bereit("en"))


class TestSchrift(unittest.TestCase):

    def test_die_pruefung_der_schrift(self):
        self.assertEqual(schrift_falsch(f"Affichage{SCHMAL}: «{SCHMAL}{{x}}{SCHMAL}»", "fr"), [])
        self.assertEqual(schrift_falsch("Affichage : l'été", "fr"),
                         ["«'»", "vor «:» kein schmales Leerzeichen"])
        self.assertEqual(schrift_falsch("“{name}” – fine, {d:.2f}", "en"), [])
        self.assertEqual(schrift_falsch("«{name}» -- don't", "en"), ["«--»", "««»", "«»»", "«'»"])
        self.assertEqual(schrift_falsch("Ore 10:30", "fr"), [])
        # Der Strich eines Formelzeichens ist kein Apostroph (2026-12-13).
        self.assertEqual(schrift_falsch("cohesion c'_k, φ'_k, otherwise γ' < 0", "en"), [])
        self.assertEqual(schrift_falsch("partial factor of c' and of φ'", "en"), [])
        self.assertEqual(schrift_falsch(r"Tête\ (x\,;\ y)", "fr"), [])
        self.assertEqual(schrift_falsch("the girders' ends", "en"), ["«'»"])

    def test_jede_uebersetzung(self):
        for sprache in SPRACHEN:
            if sprache == "de":
                continue
            for deutsch, vorlage in sprachmodul(sprache).SAETZE.items():
                with self.subTest(sprache=sprache, satz=deutsch[:50]):
                    self.assertEqual(schrift_falsch(vorlage, sprache), [])

    def test_jede_deutsche_vorlage(self):
        for vorlage in sorted(quellen.vorlagen()):
            with self.subTest(satz=vorlage[:50]):
                self.assertEqual(schrift_falsch(vorlage, "de"), [])

    def test_was_ist_neu_ab_der_naechsten_fassung(self):
        for datei in sorted((WURZEL / "fassungen").glob("*.md")):
            if fassung.zahlen(datei.stem) <= fassung.zahlen(VEROEFFENTLICHT):
                continue
            for sprache, saetze in fassung.neu_lesen(datei.read_text(encoding="utf-8")).items():
                for satz in saetze:
                    with self.subTest(datei=datei.name, sprache=sprache, satz=satz[:50]):
                        self.assertEqual(schrift_falsch(satz, sprache), [])


class TestBegriffe(unittest.TestCase):
    """Ein Fachbegriff in einer Übersetzung kommt aus dem Lexikon, über ``[Begriff:form]``."""

    def test_kein_begriff_als_wort(self):
        for sprache in SPRACHEN:
            if sprache == "de":
                continue
            for deutsch, vorlage in sprachmodul(sprache).SAETZE.items():
                with self.subTest(sprache=sprache, satz=deutsch[:40]):
                    self.assertEqual(quellen.begriffe_als_wort(vorlage, sprache), [])


def normstellen_im_code() -> list:
    """
    Jede Normstelle im Code, als (Datei:Zeile, Text): was an ``referenz=``
    steht oder einer Konstante ``…REFERENZ…``, ``…TABELLE…``, ``…KAP…``
    zugewiesen wird, dazu jeder Text, der mit «SIA 26x» oder «Kap.» beginnt.
    Aus einem f-String die festen Stücke.
    """
    anfang = re.compile(r"(SIA \d{3}[ :,]|Kap\. |Buch, |nach Vorgabe)")
    gefunden = []
    for datei in sorted((WURZEL / "opencivil").rglob("*.py")):
        if "sprache" in datei.parts:
            continue
        baum = ast.parse(datei.read_text(encoding="utf-8"))
        # Ein Docstring nennt die Stelle für den Leser des Codes, nicht am Ausgang.
        doku = {id(k.value) for k in ast.walk(baum) if isinstance(k, ast.Expr)}
        stellen = []
        for knoten in ast.walk(baum):
            if id(knoten) in doku:
                continue
            if isinstance(knoten, ast.keyword) and knoten.arg == "referenz":
                stellen.append(knoten.value)
            elif isinstance(knoten, ast.Assign) and any(
                    isinstance(z, ast.Name) and re.search(r"REFERENZ|TABELLE|KAP|ZIFFER", z.id)
                    for z in knoten.targets):
                stellen.append(knoten.value)
            elif (isinstance(knoten, ast.Constant) and isinstance(knoten.value, str)
                  and anfang.match(knoten.value) and len(knoten.value) < 120):
                stellen.append(knoten)
        for stelle in stellen:
            for teil in ast.walk(stelle):
                if isinstance(teil, ast.Constant) and isinstance(teil.value, str) and teil.value:
                    gefunden.append((f"{datei.relative_to(WURZEL)}:{teil.lineno}", teil.value))
    return gefunden


class TestNormstellen(unittest.TestCase):
    """
    Die Wörter einer Normstelle kommen aus dem Wortschatz der Normstellen
    (:mod:`opencivil.core.sprache.normstelle`), in jeder Sprache derselbe.
    """

    def test_jede_sprache_kennt_dieselben_woerter(self):
        deutsch = set(sprachmodul("en").NORMSTELLE)
        for sprache in SPRACHEN:
            if sprache != "de":
                with self.subTest(sprache=sprache):
                    self.assertEqual(set(sprachmodul(sprache).NORMSTELLE), deutsch)

    def test_jedes_wort_im_code_steht_im_wortschatz(self):
        from opencivil.core.sprache.normstelle import unbekannte_woerter
        deutsch = set(sprachmodul("en").NORMSTELLE)
        stellen = normstellen_im_code()
        self.assertGreater(len(stellen), 300)
        for wo, text in stellen:
            if re.match(r"(SIA \d{3}|SN EN |AISC |Kap\. |Buch, |nach Vorgabe)", text.strip(" ;,")):
                with self.subTest(wo=wo, text=text):
                    self.assertEqual(unbekannte_woerter(text, deutsch), [])

    def test_uebersetzt(self):
        from opencivil.core.sprache import auf, normstelle
        stelle = normstelle("SIA 262:2025, Anhang A, Tabelle 8; Buch, Kap. 9.1.8 und 9.1.9")
        self.assertEqual(str(stelle), "SIA 262:2025, Anhang A, Tabelle 8; Buch, Kap. 9.1.8 und 9.1.9")
        self.assertEqual(auf(stelle, "fr"),
                         "SIA 262:2025, annexe A, tableau 8; Livre, chap. 9.1.8 et 9.1.9")
        # Ein Wort im Wort bleibt: «Grund» ist nicht «und».
        self.assertEqual(auf(normstelle("SIA 267:2013, Grund"), "en"), "SIA 267:2013, Grund")
        self.assertEqual(normstelle(""), "")


class TestLeser(unittest.TestCase):
    """Was die Sperrklinke zählt, und was nicht."""

    def test_deutsch(self):
        for text, ist in (("Keine Einwirkung → kein Nachweis.", True), ("über alles", True),
                          ("ist-an knopf", False), ("f_cd = 16.7", False), ("Beton", True),
                          ("häufig", True), ("mitte", False), ("Python", False), ("C30/37", False),
                          ("SIA 262, 4.3.6", False), ("Kap. 9.2.8", False),
                          ("ü = 150 mm ≥ ü_min", False), ("ü", False), ("Δü = 5", False),
                          ("Bügel ü", True), ("für x", True)):
            with self.subTest(text=text):
                self.assertEqual(quellen.deutsch(text), ist)

    def test_python(self):
        code = ('"""Modul mit Doku."""\n'
                'def f(x):\n'
                '    """Eine Funktion."""\n'
                '    a = T("Die Platte {x}", x=x)\n'
                '    b = f"Die Wand {x} ist {x:.2f} mm dick"\n'
                '    c = Regel(referenz="SIA 262 Ziffer Vier", quelle="SIA 262:2025, Tabelle 8")\n'
                '    d = {"Beton": x["Wasser"], "titel": "Bewehrung"}\n'
                '    e: "Platte" = x == "Lager"\n'
                '    return "Noch ein Satz"\n'
                '__all__ = ["Platte"]\n')
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "probe.py"
            pfad.write_text(code, encoding="utf-8")
            with mock.patch.object(quellen, "WURZEL", Path(ordner)):
                self.assertEqual(quellen.ausserhalb_in(pfad),
                                 [(5, "Die Wand  ist  mm dick"), (6, "SIA 262 Ziffer Vier"),
                                  (7, "Bewehrung"), (9, "Noch ein Satz")])

    def test_javascript(self):
        code = ("import { el } from './dom.js';\n"
                "// Ein Kommentar mit Wörtern\n"
                "/* Noch einer, Über alles */\n"
                "const a = t('Die Seite ' + 'hell', { n });\n"
                "const r = /['\"]/g; const b = x / 2;\n"
                "const c = `Die Fassung ${t('Neu in {n}', { n: `X ${y}` })} läuft`;\n"
                "const d = 'Was nicht übersetzt ist';\n"
                "const e = 'ist-an knopf';\n"
                "if (x === 'Mitte') throw new Error('Der Kern fehlt');\n"
                "console.warn('Langsamer Start'); performance.mark('Erste Rechnung');\n"
                "const f = { 'Beton': 1, art: x ? 'Lager' : 'Knoten',\n"
                "  [k]: 'Que\\u00ADrschnitt' };\n")
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "probe.js"
            pfad.write_text(code, encoding="utf-8")
            with mock.patch.object(quellen, "WURZEL", Path(ordner)):
                self.assertEqual(quellen.ausserhalb_in(pfad),
                                 [(6, " läuft"), (6, "Die Fassung "),
                                  (7, "Was nicht übersetzt ist"), (11, "Knoten"),
                                  (11, "Lager"), (12, "Que\u00adrschnitt")])

    def test_html(self):
        code = ('<html><head><title>OpenCivil</title><style>.Platte{}</style></head><body>\n'
                '<button title="Alles rechnen" aria-label="Rechnen">Rechnen</button>\n'
                '<template id="haftung"><p>Ein Prototyp ohne Gewähr</p></template>\n'
                '<script>const Lager = 1;</script><p>Fertig geladen</p></body></html>\n')
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "index.html"
            pfad.write_text(code, encoding="utf-8")
            with mock.patch.object(quellen, "WURZEL", Path(ordner)):
                self.assertEqual(quellen.ausserhalb_in(pfad),
                                 [(2, "Alles rechnen"), (2, "Rechnen"), (2, "Rechnen"),
                                  (4, "Fertig geladen")])


class TestTafelnBearbeiten(unittest.TestCase):

    TEIL = ('SAETZE = {\n'
            '    "und": "and",\n'
            '    "Die Platte ist zu dünn.":\n'
            '        "The slab is too thin.",\n'
            '}\n')

    def _tafel(self, ordner: str) -> Path:
        """Eine Tafel «en» mit einem Teil «projekt» in ``ordner``."""
        (Path(ordner) / "en" / "saetze").mkdir(parents=True)
        (Path(ordner) / "en" / "__init__.py").write_text("ZU_PRUEFEN = frozenset()\n",
                                                        encoding="utf-8")
        teil = Path(ordner) / "en" / "saetze" / "projekt.py"
        teil.write_text(self.TEIL, encoding="utf-8")
        return teil

    def test_nachziehen(self):
        with tempfile.TemporaryDirectory() as ordner:
            teil = self._tafel(ordner)
            with mock.patch.object(quellen, "TAFELN", Path(ordner)):
                quellen.schluessel_ersetzen("en", "Die Platte ist zu dünn.",
                                            "Die Platte ist dünner als erlaubt.")
                quellen.zu_pruefen_setzen("en", {"Die Platte ist dünner als erlaubt."})
                with self.assertRaises(LookupError):
                    quellen.schluessel_ersetzen("en", "fehlt", "x")
            text = teil.read_text(encoding="utf-8")
            paket = (Path(ordner) / "en" / "__init__.py").read_text(encoding="utf-8")
        self.assertIn('    "Die Platte ist dünner als erlaubt.":\n        "The slab is too thin.",',
                      text)
        self.assertIn('ZU_PRUEFEN = frozenset({\n    "Die Platte ist dünner als erlaubt.",\n})',
                      paket)

    def test_nur_ein_teil_ist_ohne_docstring(self):
        """
        Das Notizbuch zeigt kein Modul ohne Docstring: das sollen nur die Teile
        der Tafeln sein, die nichts erklären -- jedes andere Modul erklärt sich.
        """
        for pfad in sorted(quellen.KERN.rglob("*.py")):
            if "__pycache__" in pfad.parts:
                continue
            teil = pfad.parent.name == "saetze" and pfad.stem != "__init__" \
                and quellen.ist_tafel(pfad)
            with self.subTest(modul=quellen._relativ(pfad)):
                hat = ast.get_docstring(ast.parse(pfad.read_text(encoding="utf-8"))) is not None
                self.assertEqual(hat, not teil)

    def test_ein_satz_in_zwei_teilen(self):
        """Steht ein Satz in zwei Teilen, lädt die Sprache nicht: welcher gälte, wäre Zufall."""
        from opencivil.core.sprache.teile import saetze_aus
        with tempfile.TemporaryDirectory() as ordner, \
                mock.patch.object(sys, "path", [ordner, *sys.path]):
            saetze = Path(ordner) / "probesprache" / "saetze"
            saetze.mkdir(parents=True)
            for datei in (saetze.parent / "__init__.py", saetze / "__init__.py"):
                datei.write_text("", encoding="utf-8")
            (saetze / "a.py").write_text('SAETZE = {"und": "and"}\n', encoding="utf-8")
            self.assertEqual(saetze_aus("probesprache"), {"und": "and"})
            (saetze / "b.py").write_text('SAETZE = {"und": "and also"}\n', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "«und» steht in zwei Teilen, einer davon «b»"):
                saetze_aus("probesprache")
        for name in [n for n in sys.modules if n.startswith("probesprache")]:
            del sys.modules[name]

    def test_gebiet(self):
        """Ein Satz gehört in den Teil seines Pakets, einer der Seite in den seiner App."""
        self.assertEqual(quellen.gebiet(quellen.Ort("opencivil/projekt/aufbau/kern.py", 1)),
                         "projekt")
        self.assertEqual(quellen.gebiet(quellen.Ort("opencivil/haftung.py", 1)), "allgemein")
        self.assertEqual(quellen.gebiet(quellen.Ort("web/js/bs_texte.js", 1)), "seite_bs")
        self.assertEqual(quellen.gebiet(quellen.Ort("web/js/einstellungen.js", 1)),
                         "seite_einstellungen")

    def test_eintragen(self):
        """Ein neuer Satz kommt ans Ende seines Teils; einen Teil, den es nicht gibt, legt es an."""
        lang = "Die Platte ist viel dünner, als die Überdeckung und die Stäbe es verlangen."
        gebiete = {"Die Platte hat keine Lage.": "projekt", lang: "projekt",
                   "Neu in der Seite": "seite_bs"}
        with tempfile.TemporaryDirectory() as ordner:
            teil = self._tafel(ordner)
            with mock.patch.object(quellen, "TAFELN", Path(ordner)), \
                    mock.patch.object(quellen, "gebiet_von", gebiete.get):
                gezaehlt = quellen.eintragen("en", {
                    "Die Platte hat keine Lage.": "The slab has no layer.",
                    lang: "The slab is much thinner than the cover and the bars require it.",
                    "Neu in der Seite": "New in the page"})
                with self.assertRaises(LookupError):
                    quellen.eintragen("en", {"Kein Satz des Werkzeugs": "x"})
            text = teil.read_text(encoding="utf-8")
            neu = (Path(ordner) / "en" / "saetze" / "seite_bs.py").read_text(encoding="utf-8")
        self.assertEqual(gezaehlt, {"projekt": 2, "seite_bs": 1})
        self.assertTrue(text.endswith(
            '        "The slab is too thin.",\n'
            '    "Die Platte hat keine Lage.": "The slab has no layer.",\n'
            f'    "{lang}":\n'
            '        "The slab is much thinner than the cover and the bars require it.",\n'
            '}\n'))
        self.assertTrue(all(len(z) <= quellen.BREITE for z in text.splitlines()))
        self.assertNotIn('"""', neu)
        geladen: dict = {}
        exec(neu, geladen)  # noqa: S102 -- der eben geschriebene Teil
        self.assertEqual(geladen["SAETZE"], {"Neu in der Seite": "New in the page"})

    def test_ein_langer_satz_bricht_um(self):
        satz = "Ein sehr langer Satz, " * 8
        text = quellen.literal(satz, 4)
        self.assertTrue(text.startswith("(\n"))
        self.assertTrue(all(len(z) <= 100 for z in text.splitlines()))
        self.assertEqual(eval(text), satz)


class TestEintragen(unittest.TestCase):
    """Ein Stapel Übersetzungen kommt in die Tafeln -- nur, was die Prüfung besteht."""

    def test_pruefen(self):
        self.assertEqual(quellen.pruefen("fr", "Kein Satz des Werkzeugs", "x"),
                         ["keine Vorlage des Werkzeugs"])
        self.assertEqual(quellen.pruefen("fr", "Sprache", "Langue"), [])
        self.assertEqual(quellen.pruefen("fr", "Sprache", "Langue : {x}"),
                         ["die Felder ['x'] statt []", "vor «:» kein schmales Leerzeichen"])
        self.assertEqual(quellen.pruefen("en", "Sprache", "Concrete"),
                         ["«concrete» als Wort statt über das Lexikon"])

    def test_stapel(self):
        # Eine Vorlage, die es nur hier gibt: ob gerade eine offen ist, hängt
        # nicht am Test -- seit 2026-12-14 ist es oft keine.
        werkzeug = skript("sprache_eintragen")
        satz = "Eine Vorlage, die es nur in diesem Test gibt: {x}."
        orte = {**werkzeug.sprachquellen.orte(),
                satz: (werkzeug.sprachquellen.Ort("opencivil/fassung.py", 1),)}
        self.enterContext(mock.patch.object(werkzeug.sprachquellen, "orte", return_value=orte))
        gebiet = werkzeug.sprachquellen.gebiet_von(satz)
        self.assertIn(satz, werkzeug.offen()[gebiet])
        stapel = werkzeug.stapel(gebiet)
        self.assertEqual(set(stapel[satz]), {"wo", "zeile", "en", "fr", "it"})
        felder = "".join(f" {{{f}}}" for f in sorted(set(_FELDNAMEN.findall(satz))))
        with tempfile.TemporaryDirectory() as ordner, \
                mock.patch.object(werkzeug.sprachquellen, "TAFELN", Path(ordner)):
            for sprache in werkzeug.UEBERSETZT:
                shutil.copytree(quellen.TAFELN / sprache, Path(ordner) / sprache,
                                ignore=shutil.ignore_patterns("__pycache__"))
            with mock.patch("builtins.print"):
                weggelassen = werkzeug.eintragen({satz: {
                    "en": f"Probe{felder}", "fr": f"Probe :{felder}", "it": ""}})
            teil = Path(ordner) / "en" / "saetze" / f"{gebiet}.py"
            self.assertIn(json.dumps(satz, ensure_ascii=False), teil.read_text(encoding="utf-8"))
            frz = Path(ordner) / "fr" / "saetze" / f"{gebiet}.py"
            self.assertFalse(frz.exists() and json.dumps(satz, ensure_ascii=False)
                             in frz.read_text(encoding="utf-8"))
        self.assertEqual(len(weggelassen), 1)
        self.assertTrue(weggelassen[0].startswith("fr: "))


class TestEintragEntfernen(unittest.TestCase):

    TEIL = ('SAETZE = {\n'
            '    "und": "and",\n'
            '    (\n'
            '        "Ein langer Satz, "\n'
            '        "über zwei Zeilen."):\n'
            '        (\n'
            '            "A long sentence, "\n'
            '            "over two lines."),\n'
            '    "oder": "or",\n'
            '}\n')

    def test_auch_ueber_mehrere_zeilen(self):
        with tempfile.TemporaryDirectory() as ordner:
            (Path(ordner) / "en" / "saetze").mkdir(parents=True)
            teil = Path(ordner) / "en" / "saetze" / "projekt.py"
            teil.write_text(self.TEIL, encoding="utf-8")
            with mock.patch.object(quellen, "TAFELN", Path(ordner)):
                self.assertEqual(quellen.teil_mit("en", "oder"), teil)
                quellen.eintrag_entfernen("en", "Ein langer Satz, über zwei Zeilen.")
                quellen.eintrag_entfernen("en", "oder")
                with self.assertRaises(LookupError):
                    quellen.eintrag_entfernen("en", "oder")
            self.assertEqual(teil.read_text(encoding="utf-8"),
                             'SAETZE = {\n    "und": "and",\n}\n')


class TestNachziehen(unittest.TestCase):
    """Ändert sich ein deutscher Satz, schlägt das Werkzeug den neuen vor und zieht nach."""

    ALT, NEU = "Fassung {nummer}", "Die Fassung {nummer}"

    def setUp(self):
        self.werkzeug = skript("sprache_nachziehen")
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        for sprache in self.werkzeug.UEBERSETZT:
            shutil.copytree(quellen.TAFELN / sprache, self.ordner / sprache,
                            ignore=shutil.ignore_patterns("__pycache__"))
        self.enterContext(mock.patch.object(self.werkzeug.sprachquellen, "TAFELN", self.ordner))

    def _orte(self, **dazu):
        """Die Orte des Werkzeugs ohne den alten Satz, dazu ``dazu`` (Satz: Datei)."""
        orte = {v: o for v, o in quellen.orte().items() if v != self.ALT}
        orte.update({v: (quellen.Ort(datei, 1),) for v, datei in dazu.items()})
        self.enterContext(mock.patch.object(self.werkzeug.sprachquellen, "orte",
                                            return_value=orte))

    def _lesen(self, *pfad):
        return self.ordner.joinpath(*pfad).read_text(encoding="utf-8")

    def test_vorschlag_und_nachziehen(self):
        self._orte(**{self.NEU: "web/js/fassung.js"})
        self.assertEqual(self.werkzeug.vorschlaege(),
                         {s: {self.ALT: self.NEU} for s in self.werkzeug.UEBERSETZT})
        self.assertEqual(self.werkzeug.nachziehen(self.ALT, self.NEU),
                         ["en: gezogen, zu prüfen.", "fr: gezogen, zu prüfen.",
                          "it: gezogen, zu prüfen."])
        self.assertIn('    "Die Fassung {nummer}": "Version {nummer}",',
                      self._lesen("fr", "saetze", "seite_fassung.py"))
        self.assertIn('ZU_PRUEFEN: FrozenSet[str] = frozenset({\n    "Die Fassung {nummer}",\n})',
                      self._lesen("fr", "__init__.py"))

    def test_nacheinander_bleiben_alle_zu_pruefen(self):
        """
        Wie mit ``--vorschlaege``: zwei Sätze nacheinander. Bis 2026-12-18
        las das Werkzeug ``ZU_PRUEFEN`` aus dem Modul, wie es beim Start war,
        und jeder Satz überschrieb den vorigen.
        """
        zweiter_alt, zweiter_neu = "alle Fassungen", "Alle Fassungen"
        self._orte(**{self.NEU: "web/js/fassung.js", zweiter_neu: "web/js/fassung.js"})
        self.werkzeug.nachziehen(self.ALT, self.NEU, ("fr",))
        self.werkzeug.nachziehen(zweiter_alt, zweiter_neu, ("fr",))
        self.assertEqual(self.werkzeug.sprachquellen.zu_pruefen("fr"), {self.NEU, zweiter_neu})

    def test_steht_der_alte_noch_im_code_bekommt_der_neue_eine_kopie(self):
        """Sonst käme der alte Satz dort, wo er noch steht, still deutsch an."""
        self._orte(**{self.ALT: "web/js/fassung.js", self.NEU: "web/js/fassung.js"})
        self.assertEqual(self.werkzeug.nachziehen(self.ALT, self.NEU, ("fr",)),
                         ["fr: kopiert, «Fassung {nummer}» steht noch im Code; zu prüfen."])
        teil = self._lesen("fr", "saetze", "seite_fassung.py")
        self.assertIn('    "Fassung {nummer}": "Version {nummer}",', teil)
        self.assertIn('    "Die Fassung {nummer}": "Version {nummer}",', teil)

    def test_in_ein_anderes_gebiet_zieht_der_satz_um(self):
        self._orte(**{self.NEU: "opencivil/fassung.py"})
        self.werkzeug.nachziehen(self.ALT, self.NEU, ("fr",))
        self.assertNotIn('"Fassung {nummer}":', self._lesen("fr", "saetze", "seite_fassung.py"))
        self.assertIn('    "Die Fassung {nummer}": "Version {nummer}",',
                      self._lesen("fr", "saetze", "allgemein.py"))

    def test_kein_neuer_satz_des_werkzeugs(self):
        self._orte()
        self.assertEqual(self.werkzeug.nachziehen(self.ALT, "Gibt es nicht"),
                         ["«Gibt es nicht» ist keine Vorlage des Werkzeugs – nichts gezogen."])


class TestKeinLokalesT(unittest.TestCase):
    """
    Wer ``T`` aus der Sprache einführt, nennt keine Variable so: ein Moment
    ``T`` in einer Funktion verdeckte die Vorlage, und jeder Satz darin
    scheiterte erst beim Rechnen (2026-12-13).
    """

    def test_keine_funktion_verdeckt_die_vorlage(self) -> None:
        for pfad in sorted((WURZEL / "opencivil").rglob("*.py")):
            baum = ast.parse(pfad.read_text(encoding="utf-8"))
            if not any(isinstance(k, ast.ImportFrom) and k.module == "opencivil.core.sprache"
                       and any(a.name == "T" and a.asname is None for a in k.names)
                       for k in baum.body):
                continue
            for funktion in ast.walk(baum):
                if not isinstance(funktion, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                argumente = funktion.args.args + funktion.args.kwonlyargs
                lokal = any(a.arg == "T" for a in argumente) or any(
                    isinstance(k, ast.Name) and k.id == "T" and isinstance(k.ctx, ast.Store)
                    for k in ast.walk(funktion))
                with self.subTest(datei=str(pfad.relative_to(WURZEL)), funktion=funktion.name):
                    self.assertFalse(lokal, "eine Variable T verdeckt die Vorlage")


class TestKeinSatzImFString(unittest.TestCase):
    """
    Ein Satz in einem f-String verliert seine Vorlage: ``f"{ort_von(e)}:
    {grund}"`` gibt gewöhnlichen Text, und am Ausgang bleibt er deutsch.
    Die Sperrklinke im Quelltext sieht es nicht, wo der f-String kein
    deutsches Wort hat -- die Durchsicht vom 2026-12-14 fand so gut dreissig
    Stellen. Was es noch gibt, steht in :data:`BLEIBT`: die Anleitung an
    Claude und der Fehler 500 des Dienstes, der schon übersetzt einsetzt.
    Die Zahl je Datei darf nur sinken.
    """

    #: Was einen Satz gibt -- ein Aufruf davon in einem f-String verliert ihn.
    SAETZE = {"T", "satzanfang", "ort_von", "ort_unter", "aufgezaehlt", "verbunden", "gemeldet",
              "eingesetzt", "meldung_von"}

    BLEIBT = {
        "opencivil/mcp/server.py": 1,
        "opencivil/web/dienst.py": 1,
    }

    def test_kein_satz_im_f_string(self) -> None:
        gefunden: dict = {}
        for pfad in sorted((WURZEL / "opencivil").rglob("*.py")):
            datei = pfad.relative_to(WURZEL).as_posix()
            if datei.startswith("opencivil/core/sprache/"):
                continue
            for knoten in ast.walk(ast.parse(pfad.read_text(encoding="utf-8"))):
                if not isinstance(knoten, ast.JoinedStr):
                    continue
                for teil in knoten.values:
                    if isinstance(teil, ast.FormattedValue):
                        gefunden[datei] = gefunden.get(datei, 0) + sum(
                            isinstance(k, ast.Call) and isinstance(k.func, ast.Name)
                            and k.func.id in self.SAETZE for k in ast.walk(teil.value))
        gefunden = {d: n for d, n in gefunden.items() if n}
        for datei, n in gefunden.items():
            with self.subTest(datei=datei):
                self.assertLessEqual(n, self.BLEIBT.get(datei, 0),
                                     "ein Satz in einem f-String – T(…), verbunden oder gemeldet")
        for datei, n in self.BLEIBT.items():
            with self.subTest(datei=datei):
                self.assertEqual(gefunden.get(datei, 0), n, "gesunken – BLEIBT nachführen")


class TestHtmlZaehlen(unittest.TestCase):
    """Was in index.html zählt: nicht, was data-t markiert, und nicht, was ein eigenes lang hält."""

    def test_markiert_und_eigene_sprache_zaehlen_nicht(self) -> None:
        leser = quellen._Html()
        leser.feed('<html lang="de"><h2 data-t="text">Projekt</h2>'
                   '<button data-t="title" title="Rechnen – alle">Speichern</button>'
                   '<input data-t="placeholder" placeholder="Name" title="Ein Titel">'
                   '<div lang="de"><p>Rechenkern wird gesucht</p></div><p>Danach</p></html>')
        self.assertEqual([t for _, t in leser.texte], ["Speichern", "Ein Titel", "Danach"])


class TestKeinLokalesTInDerSeite(unittest.TestCase):
    """
    Wer ``t`` aus ``sprache.js`` einführt, nennt keine Variable so: ein
    ``(t) => t.schichten`` verdeckte die Übersetzung, und jeder Satz darin
    scheiterte erst, wenn er gezeigt wird (2026-12-14).
    """

    #: Wo ``t`` gebunden wird: deklariert, als Parameter, ausgepackt.
    BINDUNG = re.compile(r"\b(?:const|let|var)\s+t\b|\bt\s*=>|[(,]\s*t\s*(?:[,)=]|$)"
                         r"|[{,]\s*t\s*[,}]", re.M)

    @staticmethod
    def ohne_texte(text: str) -> str:
        """Der Code ohne Kommentare, Texte und Zeilen ``import``: was bleibt, bindet Namen."""
        teile, stelle = [], 0
        for anfang, ende, _ in quellen._literale_js(text):
            teile += [text[stelle:anfang], "''" + "\n" * text.count("\n", anfang, ende)]
            stelle = ende
        code = "".join(teile) + text[stelle:]
        leer = lambda m: " " + "\n" * m.group().count("\n")  # noqa: E731 -- die Zeilen bleiben
        code = re.sub(r"//[^\n]*|/\*.*?\*/", leer, code, flags=re.S)
        return re.sub(r"^import \{[^}]*\} from [^;]*;", leer, code, flags=re.M | re.S)

    def test_kein_modul_verdeckt_die_uebersetzung(self) -> None:
        for pfad in sorted((WURZEL / "web" / "js").glob("*.js")):
            text = pfad.read_text(encoding="utf-8")
            if not re.search(r"^import \{[^}]*\bt\b[^}]*\} from './sprache.js';", text, re.M):
                continue
            code = self.ohne_texte(text)
            stellen = [code.count("\n", 0, m.start()) + 1 for m in self.BINDUNG.finditer(code)]
            with self.subTest(datei=pfad.name):
                self.assertEqual(stellen, [], "eine Variable t verdeckt die Übersetzung")

    def test_die_suche_findet_jede_bindung(self) -> None:
        for code in ("const t = 1;", "(t) => t.x", "t => 1", "function f(a, t) {}",
                     "const { a, t } = b;", "for (let t of x) {}", "f(a, t = 1)"):
            with self.subTest(code=code):
                self.assertTrue(self.BINDUNG.search(self.ohne_texte(code)))
        for code in ("t('Satz')", "x.t = 1", "import { el, t } from './sprache.js';",
                     "// (t) => t", "f('(t) =>')", "const tt = 1;", "a.t(1)"):
            with self.subTest(code=code):
                self.assertFalse(self.BINDUNG.search(self.ohne_texte(code)))


class TestUmschreiben(unittest.TestCase):
    """Ein deutscher Text wird eine Vorlage -- und gibt danach Zeichen für Zeichen dasselbe."""

    PROBE = (
        "import math\n"
        "\n"
        "\n"
        "def f(p, h, n, lagen):\n"
        "    a = f\"Die Platte {p.name} ist {h:.0f} mm dick, {n} Lage{'' if n == 1 else 'n'}.\"\n"
        "    b = f\"Es gibt {len(lagen)} Lagen {{x}} in {p.name!r}, \"\\\n"
        "        f\"{'keine' if 1 != n else 'eine'}.\"\n"
        "    c = \"Noch kein Querschnitt gewählt\"\n"
        "    d = \"Die Liste \" + c\n"
        "    e = \", \".join([f\"Die Lage {x}\" for x in lagen])\n"
        "    g = f\"Der Wert {h=}\"\n"
        "    k = f\"Die Lagen {' und '.join(lagen)} sind {h * 1000.0:.0f} mm dick\"\n"
        "    return a, b, c, d, e, g\n")

    def test_umschreiben(self):
        werkzeug = skript("sprache_umschreiben")

        class P:
            name = "Decke 1"

        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "probe.py"
            pfad.write_text(self.PROBE, encoding="utf-8")
            vorher = {}
            exec(self.PROBE, vorher)
            gemeldet = werkzeug.datei_umschreiben(pfad, None)
            text = pfad.read_text(encoding="utf-8")
        nachher = {}
        exec(text, nachher)
        for n in (0, 1, 2):
            with self.subTest(n=n):
                self.assertEqual(nachher["f"](P(), 250.4, n, ["L1", "L2"]),
                                 vorher["f"](P(), 250.4, n, ["L1", "L2"]))
        self.assertIn("import math\n\nfrom opencivil.core.sprache import T\n", text)
        self.assertIn('T("Die Platte {p.name} ist {h:.0f} mm dick, {n} Lage{n:|n}.", '
                      'p=p, h=h, n=n)', text)
        self.assertIn('T("Es gibt {len_lagen} Lagen {{x}} in {p.name!r}, {n:eine|keine}.",', text)
        self.assertIn('c = T("Noch kein Querschnitt gewählt")', text)
        gruende = [g.split(": ", 2)[1] for g in gemeldet if "nicht umgeschrieben" in g]
        self.assertEqual(gruende, ["nicht umgeschrieben, «+» verbindet ihn mit anderem",
                                   "nicht umgeschrieben, «join» verbindet ihn mit anderem",
                                   "nicht umgeschrieben, «{x=}» schreibt den Ausdruck selbst hin",
                                   "nicht umgeschrieben, ein Feld setzt selbst Text zusammen"])
        self.assertTrue(any("Feld «len_lagen» ist «len(lagen)»" in g for g in gemeldet))

    def test_nur_die_zeile(self):
        werkzeug = skript("sprache_umschreiben")
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "probe.py"
            pfad.write_text(self.PROBE, encoding="utf-8")
            self.assertEqual(werkzeug.datei_umschreiben(pfad, [5], probe=True)[0][-7:],
                             "{n:|n}.")
            self.assertEqual(pfad.read_text(encoding="utf-8"), self.PROBE)
            werkzeug.datei_umschreiben(pfad, [8])
            text = pfad.read_text(encoding="utf-8")
        self.assertIn('c = T("Noch kein Querschnitt gewählt")', text)
        self.assertIn("a = f\"Die Platte", text)


class TestSperrklinke(unittest.TestCase):
    """Deutsch ausserhalb einer Vorlage wird nur weniger."""

    @classmethod
    def setUpClass(cls):
        cls.jetzt = quellen.ausserhalb()
        cls.vorher = json.loads(SPERRKLINKE.read_text(encoding="utf-8"))["ausserhalb"]

    def test_nirgends_mehr(self):
        for modul, zahl in sorted(self.jetzt.items()):
            with self.subTest(modul=modul):
                self.assertLessEqual(
                    zahl, self.vorher.get(modul, 0),
                    "Mehr deutscher Text ausserhalb einer Vorlage als vorher: neue Sätze mit "
                    "T(\"…\") im Kern, t('…') in der Seite. "
                    "'python3 werkzeug/sprachquellen.py <datei>' zeigt sie.")

    def test_gesunken_ist_festgehalten(self):
        self.assertEqual(self.jetzt, self.vorher,
                         "Weniger als vorher – gut. Festhalten mit "
                         "'python3 -m tests.test_sprachen --uebernehmen'.")


def uebernehmen() -> None:
    """Hält fest, wie viel ausserhalb einer Vorlage steht; der Rest der Datei bleibt."""
    daten = json.loads(SPERRKLINKE.read_text(encoding="utf-8")) if SPERRKLINKE.exists() else {}
    daten["ausserhalb"] = quellen.ausserhalb()
    SPERRKLINKE.write_text(json.dumps(daten, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                           encoding="utf-8")
    print(f"geschrieben: {SPERRKLINKE} ({sum(daten['ausserhalb'].values())} Texte)")


if __name__ == "__main__":
    if "--uebernehmen" in sys.argv:
        uebernehmen()
    else:
        unittest.main()
