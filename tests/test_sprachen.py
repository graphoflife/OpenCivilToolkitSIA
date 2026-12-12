"""
Die Übersetzungen und was noch deutsch ist (Schritt 6.7).

- Jede Übersetzung gehört zu einer Vorlage, die es gibt; ein ``T`` bekommt
  immer einen festen Text.
- Die Schrift jeder Sprache, nach der Tafel :data:`SCHRIFT` unten.
- Ein Fachbegriff steht in einer Übersetzung über ``[Begriff:form]``, nie
  als Wort: sonst folgte er dem Lexikon nicht.
- Fertig (``FERTIG``) ist nur eine Sprache, die alles übersetzt hat.
- Die Sperrklinke: je Modul, wie viele deutsche Texte noch ausserhalb einer
  Vorlage stehen (``tests/sprachprobe.json``). Die Zahl darf nur sinken; ist
  sie gesunken, hält man das fest::

      python3 -m tests.test_sprachen --uebernehmen
"""

import json
import re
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

#: Das schmale feste Leerzeichen -- im Französischen vor «:», «;», «!», «?»
#: und innen an den Guillemets.
SCHMAL = " "

#: Die Schrift je Sprache: wie ein Zitat steht und was nie vorkommt. «--»
#: ist nirgends ein Gedankenstrich (Benutzer, 2026-11-19), der Apostroph ist
#: ’ (Plan vom 2026-12-12).
SCHRIFT = {
    "de": {"zitat": "«…»", "nie": ("--",)},
    "en": {"zitat": "“…”", "nie": ("--", "«", "»", '"', "'")},
    "fr": {"zitat": f"«{SCHMAL}…{SCHMAL}»", "nie": ("--", "“", "”", '"', "'")},
    "it": {"zitat": "«…»", "nie": ("--", "“", "”", '"', "'")},
}

#: «Was ist neu» bis zu dieser Fassung ist veröffentlicht, wie es ist; die
#: Schrift gilt ab der nächsten.
VEROEFFENTLICHT = "1.1.1"

#: Redewendungen, in denen ein Wort des Lexikons nicht der Begriff ist.
REDEWENDUNGEN = re.compile(r"\b(?:for example|par exemple|ad esempio|per esempio)\b", re.I)

#: Felder und Begriffe einer Vorlage -- sie sind keine Schrift.
_FELD = re.compile(r"\{[^{}]*\}|\[[^\[\]{}:]+:[^\[\]{}:]+\]")


def schrift_falsch(text: str, sprache: str) -> list:
    """Was an der Schrift von ``text`` in ``sprache`` nicht stimmt, je ein Satz."""
    text = _FELD.sub("", text)
    falsch = [f"«{zeichen}»" for zeichen in SCHRIFT[sprache]["nie"] if zeichen in text]
    if sprache == "fr":
        for i, zeichen in enumerate(text):
            if zeichen in ":;!?" and i and text[i - 1] != SCHMAL and not (
                    zeichen == ":" and text[i - 1:i].isdigit()):
                falsch.append(f"vor «{zeichen}» kein schmales Leerzeichen")
            if zeichen == "«" and text[i + 1:i + 2] != SCHMAL:
                falsch.append("nach «««» kein schmales Leerzeichen")
            if zeichen == "»" and text[i - 1:i] != SCHMAL:
                falsch.append("vor «»» kein schmales Leerzeichen")
    return falsch


class TestVorlagen(unittest.TestCase):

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
        self.assertIn("Vorlagen ohne Übersetzung", quellen.bereit("en")[0])


class TestSchrift(unittest.TestCase):

    def test_die_pruefung_der_schrift(self):
        self.assertEqual(schrift_falsch(f"Affichage{SCHMAL}: «{SCHMAL}{{x}}{SCHMAL}»", "fr"), [])
        self.assertEqual(schrift_falsch("Affichage : l'été", "fr"),
                         ["«'»", "vor «:» kein schmales Leerzeichen"])
        self.assertEqual(schrift_falsch("“{name}” – fine, {d:.2f}", "en"), [])
        self.assertEqual(schrift_falsch("«{name}» -- don't", "en"), ["«--»", "««»", "«»»", "«'»"])
        self.assertEqual(schrift_falsch("Ore 10:30", "fr"), [])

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
            modul = sprachmodul(sprache)
            woerter = {w for wort in modul.WOERTER.values() for w in (wort.einzahl, wort.mehrzahl)}
            for deutsch, vorlage in modul.SAETZE.items():
                text = REDEWENDUNGEN.sub("", _FELD.sub("", vorlage)).lower()
                for wort in woerter:
                    with self.subTest(sprache=sprache, satz=deutsch[:40], wort=wort):
                        self.assertNotRegex(text, rf"(?<![\w’']){re.escape(wort.lower())}(?!\w)")


class TestLeser(unittest.TestCase):
    """Was die Sperrklinke zählt, und was nicht."""

    def test_deutsch(self):
        for text, ist in (("Keine Einwirkung → kein Nachweis.", True), ("über alles", True),
                          ("ist-an knopf", False), ("f_cd = 16.7", False), ("Beton", False),
                          ("SIA 262, 4.3.6", False), ("Kap. 9.2.8", False)):
            with self.subTest(text=text):
                self.assertEqual(quellen.deutsch(text), ist)

    def test_python(self):
        code = ('"""Modul mit Doku."""\n'
                'def f(x):\n'
                '    """Eine Funktion."""\n'
                '    a = T("Die Platte {x}", x=x)\n'
                '    b = f"Die Wand {x} ist {x:.2f} mm dick"\n'
                '    c = Regel(referenz="SIA 262 Ziffer Vier")\n'
                '    return "Noch ein Satz"\n')
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "probe.py"
            pfad.write_text(code, encoding="utf-8")
            with mock.patch.object(quellen, "WURZEL", Path(ordner)):
                self.assertEqual(quellen.ausserhalb_in(pfad),
                                 [(5, "Die Wand  ist  mm dick"), (7, "Noch ein Satz")])

    def test_javascript(self):
        code = ("import { el } from './dom.js';\n"
                "// Ein Kommentar mit Wörtern\n"
                "/* Noch einer, Über alles */\n"
                "const a = t('Die Seite ' + 'hell', { n });\n"
                "const r = /['\"]/g; const b = x / 2;\n"
                "const c = `Die Fassung ${t('Neu in {n}', { n: `X ${y}` })} läuft`;\n"
                "const d = 'Was nicht übersetzt ist';\n"
                "const e = 'ist-an knopf';\n")
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "probe.js"
            pfad.write_text(code, encoding="utf-8")
            with mock.patch.object(quellen, "WURZEL", Path(ordner)):
                self.assertEqual(quellen.ausserhalb_in(pfad),
                                 [(6, "Die Fassung "), (7, "Was nicht übersetzt ist")])


class TestTafelnBearbeiten(unittest.TestCase):

    TAFEL = ('SAETZE = {\n'
             '    "und": "and",\n'
             '    "Die Platte ist zu dünn.":\n'
             '        "The slab is too thin.",\n'
             '}\n'
             '\n'
             'ZU_PRUEFEN = frozenset()\n')

    def test_nachziehen(self):
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "en.py"
            pfad.write_text(self.TAFEL, encoding="utf-8")
            with mock.patch.object(quellen, "TAFELN", Path(ordner)):
                quellen.schluessel_ersetzen("en", "Die Platte ist zu dünn.",
                                            "Die Platte ist dünner als erlaubt.")
                quellen.zu_pruefen_setzen("en", {"Die Platte ist dünner als erlaubt."})
                with self.assertRaises(LookupError):
                    quellen.schluessel_ersetzen("en", "fehlt", "x")
            text = pfad.read_text(encoding="utf-8")
        self.assertIn('    "Die Platte ist dünner als erlaubt.":\n        "The slab is too thin.",',
                      text)
        self.assertIn('ZU_PRUEFEN = frozenset({\n    "Die Platte ist dünner als erlaubt.",\n})',
                      text)

    def test_ein_langer_satz_bricht_um(self):
        satz = "Ein sehr langer Satz, " * 8
        text = quellen.literal(satz, 4)
        self.assertTrue(text.startswith("(\n"))
        self.assertTrue(all(len(z) <= 100 for z in text.splitlines()))
        self.assertEqual(eval(text), satz)


class TestNachziehen(unittest.TestCase):
    """Ändert sich ein deutscher Satz, schlägt das Werkzeug den neuen vor und zieht nach."""

    def test_vorschlag_und_nachziehen(self):
        werkzeug = skript("sprache_nachziehen")
        q = werkzeug.sprachquellen
        neu = frozenset(quellen.vorlagen() - {"Fassung {nummer}"} | {"Die Fassung {nummer}"})
        with tempfile.TemporaryDirectory() as ordner, \
                mock.patch.object(q, "vorlagen", return_value=neu), \
                mock.patch.object(q, "TAFELN", Path(ordner)):
            for sprache in werkzeug.UEBERSETZT:
                (Path(ordner) / f"{sprache}.py").write_bytes(
                    (quellen.TAFELN / f"{sprache}.py").read_bytes())
            self.assertEqual(werkzeug.vorschlaege(),
                             {s: {"Fassung {nummer}": "Die Fassung {nummer}"}
                              for s in werkzeug.UEBERSETZT})
            self.assertEqual(werkzeug.nachziehen("Fassung {nummer}", "Die Fassung {nummer}"),
                             ["en: gezogen, zu prüfen.", "fr: gezogen, zu prüfen.",
                              "it: gezogen, zu prüfen."])
            fr = (Path(ordner) / "fr.py").read_text(encoding="utf-8")
        self.assertIn('    "Die Fassung {nummer}":\n        "Version {nummer}",', fr)
        self.assertIn('ZU_PRUEFEN: FrozenSet[str] = frozenset({\n    "Die Fassung {nummer}",\n})',
                      fr)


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
