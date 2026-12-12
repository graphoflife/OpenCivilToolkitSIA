"""
Die Fassung (opencivil/fassung.py): eine Nummer an einer Stelle, und was jede
Fassung neu bringt (fassungen/). Dazu, wie beides auf die Seite kommt
(opencivil/web/bruecke.py), was eine Freigabe prüft (werkzeug/freigabe.py),
und der Ablauf auf GitHub (.github/workflows/): nur bei einer Marke und ohne
fremde Bausteine.
"""

import io
import re
import tempfile
import unittest
from contextlib import contextmanager, redirect_stderr
from pathlib import Path
from unittest import mock

from opencivil import fassung
from opencivil.projekt.datenfassung import DATENFASSUNG
from opencivil.mcp import server
from opencivil.programm import paketordner
from opencivil.web import bruecke
from tests.skripte import skript

WURZEL = Path(__file__).resolve().parents[1]
ABLAEUFE = WURZEL / ".github" / "workflows"
freigabe = skript("freigabe")

#: Was eine Fassung neu bringt, in der Form, die neu_lesen verlangt.
BEISPIEL = """\
## Deutsch

- Die Seite sagt, welche Fassung sie ist.
- Ein "Zeichen" mehr.

## English

- The page says which version it is.

## Français

- La page indique sa version.

## Italiano

- La pagina indica la sua versione.
"""


@contextmanager
def freigegeben(nummer, text=BEISPIEL):
    """Als wäre ``nummer`` freigegeben und ``text`` ihre Datei -- ohne Datei mit ``text=None``."""
    with tempfile.TemporaryDirectory() as ordner:
        ordner = Path(ordner) / "fassungen"
        ordner.mkdir()
        if text is not None:
            (ordner / f"{nummer}.md").write_text(text, encoding="utf-8")
        with mock.patch.object(fassung, "FASSUNG", nummer), \
                mock.patch.object(fassung, "ORDNER", ordner):
            yield


class TestNummer(unittest.TestCase):

    def test_die_nummer_ist_eine_fassung(self):
        fassung.zahlen(fassung.FASSUNG)

    def test_marke_und_fassung_gehen_ineinander_ueber(self):
        for nummer, marke in (("1.0", "v1.0.0"), ("1.1", "v1.1.0"), ("1.0.1", "v1.0.1"),
                              ("2.10", "v2.10.0"), ("0.9", "v0.9.0")):
            with self.subTest(nummer=nummer):
                self.assertEqual(fassung.marke(nummer), marke)
                self.assertEqual(fassung.aus_marke(marke), nummer)

    def test_die_zahlen_ordnen_die_fassungen(self):
        reihe = ["0.9", "1.0", "1.0.1", "1.1", "1.10", "2.0"]
        self.assertEqual(sorted(reihe, key=fassung.zahlen), reihe)
        self.assertEqual(fassung.zahlen("1.0.1"), (1, 0, 1))

    def test_was_keine_nummer_ist(self):
        """«1.0.0» heisst «1.0»: jede Fassung hat genau einen Namen."""
        for falsch in ("1", "1.0.0", "01.1", "1.01", "v1.1", "1.1.0.1", "1.1-probe", ""):
            with self.subTest(falsch=falsch), self.assertRaisesRegex(ValueError, "keine Nummer"):
                fassung.zahlen(falsch)
        for falsch in ("1.1.0", "v1.1", "v1.1.0.0", "v01.1.0", "v1.1.0-probe", "V1.1.0", "probe-1"):
            with self.subTest(falsch=falsch), self.assertRaisesRegex(ValueError, "keine Marke"):
                fassung.aus_marke(falsch)


class TestWasNeuIst(unittest.TestCase):

    def test_je_sprache_ihre_saetze(self):
        neu = fassung.neu_lesen(BEISPIEL)
        self.assertEqual(list(neu), list(fassung.SPRACHEN))
        self.assertEqual(neu["de"], ("Die Seite sagt, welche Fassung sie ist.", 'Ein "Zeichen" mehr.'))
        self.assertEqual(neu["it"], ("La pagina indica la sua versione.",))

    def test_aus_dem_text_der_freigabe(self):
        """
        Was über der Linie steht, auch mit Zeilenenden aus Windows, wie GitHub
        sie nach einer Änderung im Browser schreibt; ohne Linie der ganze Text.
        Darunter darf stehen, was «Was ist neu» nie dürfte.
        """
        darunter = "- Installieren: <https://github.com/a/b>\n"
        for text in (fassung.freigabetext(BEISPIEL, darunter),
                     fassung.freigabetext(BEISPIEL, darunter).replace("\n", "\r\n"),
                     BEISPIEL):
            with self.subTest(text=text[-40:]):
                self.assertEqual(fassung.neu_der_freigabe(text), fassung.neu_lesen(BEISPIEL))

    def test_was_nicht_aufgeht_sagt_wo(self):
        ohne_englisch = re.sub(r"## English\n\n- .*\n\n", "", BEISPIEL)
        faelle = {
            "fehlt": (ohne_englisch, "Zeile 6: erwartet ist «## English», da steht «## Français»."),
            "am Ende fehlt": (BEISPIEL.split("## Italiano")[0], "Der Abschnitt «## Italiano» fehlt."),
            "Reihenfolge": (BEISPIEL.replace("## Deutsch", "## English", 1),
                            "Zeile 1: erwartet ist «## Deutsch», da steht «## English»."),
            "leer": (BEISPIEL.replace("- The page says which version it is.\n", ""),
                     "Im Abschnitt «## English» steht kein Satz."),
            "zu früh": ("- früh\n" + BEISPIEL, "Zeile 1: ein Satz vor dem ersten Abschnitt «## Deutsch»."),
            "Umbruch": (BEISPIEL.replace("sagt, welche", "sagt,\n  welche"),
                        "Zeile 4: weder ein Abschnitt «## …» noch ein Satz «- …»"),
            "Titel": ("# Fassung 1.1\n\n" + BEISPIEL, "Zeile 1: weder ein Abschnitt"),
            "Strich": (BEISPIEL.replace("mehr.", "mehr -- viel mehr."),
                       "Zeile 4: «--» statt des Gedankenstrichs «–»."),
            "zu viel": (BEISPIEL + "\n## Rumantsch\n\n- Nov.\n",
                        "Zeile 18: nach «## Italiano» kommt kein Abschnitt mehr"),
            "Betonung": (BEISPIEL.replace("sie ist.", "*sie* ist."),
                         "Zeile 3: «*» zeigt GitHub anders als die Seite – hier steht reiner Text."),
            "HTML": (BEISPIEL.replace('"Zeichen"', "<b>Zeichen</b>"), "Zeile 4: «<» zeigt GitHub"),
            "Erwähnung": (BEISPIEL.replace("mehr.", "mehr, dank @jemand."), "Zeile 4: «@» zeigt GitHub"),
            "Unterstrich": (BEISPIEL.replace("mehr.", "_mehr_."), "Zeile 4: «_» zeigt GitHub"),
            "unsichtbar": (BEISPIEL.replace("welche", "wel\u2028che"),
                           "Zeile 3: ein unsichtbares Zeichen, U+2028."),
        }
        for fall, (text, meldung) in faelle.items():
            with self.subTest(fall=fall), self.assertRaises(ValueError) as fehler:
                fassung.neu_lesen(text)
            self.assertIn(meldung, str(fehler.exception), fall)

    def test_zeichen_der_technik_sind_reiner_text(self):
        """«_» innerhalb eines Formelzeichens, Einheiten, Vergleiche in Unicode: auf GitHub wie hier."""
        satz = "Statt γ_w = 10 kN/m³ ist «Wasser» gewählt; a_min ≤ 32 mm (+5 %), M_Rd/M_Ed – neu."
        neu = fassung.neu_lesen(BEISPIEL.replace("Die Seite sagt, welche Fassung sie ist.", satz))
        self.assertEqual(neu["de"][0], satz)

    def test_wie_ein_editor_speichert(self):
        """Ein BOM am Anfang und Zeilenenden von Windows: die Datei geht auf, das BOM fällt weg."""
        with freigegeben("1.1", text="\ufeff" + BEISPIEL.replace("\n", "\r\n")):
            self.assertEqual(fassung.neu("1.1"), fassung.neu_lesen(BEISPIEL))
            self.assertFalse(fassung.neu_text("1.1").startswith("\ufeff"))

    def test_jede_abgelegte_datei_geht_auf(self):
        """Was unter fassungen/ liegt, heisst wie eine Fassung und hat ihre Form."""
        for datei in sorted(fassung.ORDNER.iterdir()) if fassung.ORDNER.is_dir() else []:
            with self.subTest(datei=datei.name):
                self.assertEqual(datei.suffix, ".md")
                fassung.zahlen(datei.stem)
                fassung.neu(datei.stem)

    def test_die_freigegebene_fassung_sagt_was_sie_neu_bringt(self):
        self.assertTrue(fassung.neu(fassung.FASSUNG)["de"])

    def test_ohne_datei_sagt_es_welche(self):
        with freigegeben("1.1", text=None), self.assertRaisesRegex(
                ValueError, "Für die Fassung 1.1 fehlt, was sie neu bringt: fassungen/1.1.md."):
            fassung.neu("1.1")

    def test_eine_kaputte_datei_sagt_ihren_namen(self):
        with freigegeben("1.1", text="## Deutsch\n"), self.assertRaisesRegex(
                ValueError, "^fassungen/1.1.md: Im Abschnitt «## Deutsch» steht kein Satz."):
            fassung.neu("1.1")


class TestSeite(unittest.TestCase):
    """Was die Brücke in web/index.html schreibt."""

    def test_die_seite_ist_auf_dem_stand_des_kerns(self):
        self.assertTrue(
            bruecke.fassung_stimmt(),
            "Die Fassung in web/index.html passt nicht mehr zu opencivil/fassung.py. "
            "Bitte 'python3 -m opencivil.web.bruecke' laufen lassen.")

    def test_nach_einer_freigabe(self):
        """Nummer, Datenfassung, Weg zu allen Freigaben und je Sprache, was neu ist."""
        with freigegeben("1.1"):
            block = bruecke.fassungsvorlage()
        self.assertIn(f'<template id="fassung" data-fassung="1.1" '
                      f'data-datenfassung="{DATENFASSUNG}">', block)
        self.assertIn(f'<a href="{fassung.FREIGABEN}" target="_blank" rel="noopener noreferrer">',
                      block)
        self.assertIn('<ul lang="de">\n    <li>Die Seite sagt, welche Fassung sie ist.</li>', block)
        self.assertIn("<li>Ein &quot;Zeichen&quot; mehr.</li>", block)
        self.assertIn('<ul lang="en">\n    <li>The page', block)
        self.assertEqual(block.count("<ul lang="), 4)

    def test_schreiben_laesst_den_rest_der_seite(self):
        kopf = f"<body>\n{bruecke.FASSUNG_ANFANG}\n"
        fuss = f"{bruecke.FASSUNG_ENDE}\n</body>\n"
        with tempfile.TemporaryDirectory() as ordner:
            seite = Path(ordner) / "index.html"
            seite.write_text(kopf + "alt\n" + fuss, encoding="utf-8")
            bruecke.fassung_schreiben(seite)
            self.assertEqual(seite.read_text(encoding="utf-8"),
                             kopf + bruecke.fassungsvorlage() + fuss)

    def test_die_vorlage_steht_ausserhalb_des_ladeschirms(self):
        """app.js nimmt den Ladeschirm weg; «Über» und die Einstellungen brauchen die Vorlage danach."""
        seite = bruecke.SEITE.read_text(encoding="utf-8")
        schirm = re.search(r'<div id="ladeschirm".*?\n</div>\n', seite, re.S)
        self.assertIsNotNone(schirm)
        self.assertNotIn('<template id="fassung"', schirm.group(0))
        self.assertEqual(seite.count('<template id="fassung"'), 1)

    def test_mcp_nennt_die_fassung(self):
        self.assertEqual(server.SERVER["version"], fassung.FASSUNG)


class TestFreigabe(unittest.TestCase):
    """werkzeug/freigabe.py: was der Ablauf auf GitHub vor einer Freigabe prüft."""

    def setUp(self):
        stimmt = mock.patch.object(bruecke, "fassung_stimmt", return_value=True)
        stimmt.start()
        self.addCleanup(stimmt.stop)

    def test_die_marke_muss_zur_fassung_passen(self):
        with freigegeben("1.1"):
            geprueft = freigabe.pruefen("v1.1.0")
            self.assertEqual(geprueft[0], "Die Marke v1.1.0 passt zur Fassung 1.1.")
            with self.assertRaisesRegex(freigabe.FreigabeFehler,
                                        "Die Marke v1.2.0 gibt die Fassung 1.2 frei, "
                                        "opencivil/fassung.py nennt aber 1.1."):
                freigabe.pruefen("v1.2.0")
            with self.assertRaisesRegex(freigabe.FreigabeFehler, "keine Marke einer Freigabe"):
                freigabe.pruefen("v1.1")

    def test_ohne_was_neu_ist_keine_freigabe(self):
        with freigegeben("1.1", text=None), self.assertRaisesRegex(
                freigabe.FreigabeFehler, "fehlt, was sie neu bringt"):
            freigabe.pruefen("v1.1.0")

    def test_eine_seite_ohne_bruecke_haelt_an(self):
        with mock.patch.object(bruecke, "fassung_stimmt", return_value=False), \
                self.assertRaisesRegex(freigabe.FreigabeFehler, "bruecke' laufen lassen"):
            freigabe.pruefen("probe-1")

    def test_eine_probe_gibt_nichts_frei(self):
        """Sie prüft, was nicht an der Nummer hängt -- auch nach einer Freigabe."""
        self.assertEqual(freigabe.pruefen("probe-2026-12-04")[0],
                         "probe-2026-12-04 ist eine Probe: freigegeben wird nichts.")
        with freigegeben("1.1", text=None), self.assertRaises(freigabe.FreigabeFehler):
            freigabe.pruefen("probe-2026-12-04")

    def test_titel_und_notizen(self):
        """Der Titel in keiner Sprache; der Text ist die Datei, wörtlich, darunter je Sprache, wie man installiert."""
        with freigegeben("1.1"):
            self.assertEqual(freigabe.titel("v1.1.0"), "OpenCivilToolkitSIA 1.1")
            text = freigabe.notizen("v1.1.0")
            with self.assertRaises(freigabe.FreigabeFehler):
                freigabe.notizen("v1.0.0")
        datei, schluss = text.split(f"\n\n{fassung.TRENNER}\n\n")
        self.assertEqual(datei, BEISPIEL.rstrip("\n"))
        # Das Programm liest daraus, was neu ist -- ohne die Anleitung.
        self.assertEqual(fassung.neu_der_freigabe(text), fassung.neu_lesen(BEISPIEL))
        zeilen = schluss.splitlines()
        self.assertEqual(len(zeilen), len(fassung.SPRACHEN))
        for zeile, sprache in zip(zeilen, fassung.SPRACHEN):
            with self.subTest(sprache=sprache):
                self.assertIn(f"<{fassung.REPO}/blob/v1.1.0/notizbuch/Anleitungen/Installation.md>",
                              zeile)
                self.assertTrue(zeile.endswith(freigabe.NICHT_VON_HAND[sprache]))
        self.assertEqual(set(freigabe.INSTALLIEREN), set(fassung.SPRACHEN))
        self.assertEqual(set(freigabe.NICHT_VON_HAND), set(fassung.SPRACHEN))

    def test_die_pruefsummen_nur_fuer_eine_ganze_freigabe(self):
        """Genau das Programm und das Paket jedes Systems -- sonst keine Prüfsummen und keine Freigabe."""
        dateien = [paketordner.ZIP, *(art.datei for art in freigabe_systeme())]
        with tempfile.TemporaryDirectory() as ordner:
            ordner = Path(ordner)
            for nummer, name in enumerate(dateien):
                (ordner / name).write_bytes(bytes([nummer]))
            summen = freigabe.summen(ordner).read_text(encoding="utf-8").splitlines()
            self.assertEqual([z.split("  ")[1] for z in summen], sorted(dateien))
            (ordner / paketordner.SUMMEN).unlink()
            (ordner / dateien[1]).unlink()
            (ordner / "OpenCivil-Alt.zip").write_bytes(b"")
            with self.assertRaisesRegex(freigabe.FreigabeFehler, f"es fehlt {dateien[1]}; "
                                                                 f"zu viel ist OpenCivil-Alt.zip"):
                freigabe.summen(ordner)

    def test_die_befehlszeile_sagt_was_fehlt(self):
        fehler = io.StringIO()
        with freigegeben("1.1"), redirect_stderr(fehler):
            self.assertEqual(freigabe.main(["pruefen", "v9.9.0"]), 1)
        self.assertIn("Freigabe: Die Marke v9.9.0 gibt die Fassung 9.9 frei", fehler.getvalue())


def _schluessel_von_on(text):
    """Die Schlüssel unter «on:» eines Ablaufs, ohne Kommentare -- ein YAML-Leser fehlt der Standardbibliothek."""
    block = re.search(r"^on:\n((?:[ \t]+.*\n|\n)*)", text, re.M)
    return re.findall(r"^[ \t]*([\w-]+):", block.group(1) if block else "", re.M)


def freigabe_systeme():
    """Die Pakete je System, wie werkzeug/systempaket.py sie kennt."""
    return skript("paket").systempaket.SYSTEME.values()


def _teile(text):
    """Die Teile unter «jobs:» eines Ablaufs, nach Namen -- ohne YAML-Leser: die Einrückung sagt es."""
    teile = re.split(r"^  ([\w-]+):\n", text.split("\njobs:\n", 1)[1], flags=re.M)
    return dict(zip(teile[1::2], teile[2::2]))


def _schritte(teil):
    """Was vor den Schritten eines Teils steht, und je Schritt sein Text."""
    kopf, *schritte = re.split(r"^      - (?=name:)", teil, flags=re.M)
    return kopf, schritte


class TestAblauf(unittest.TestCase):
    """.github/workflows/: Actions nur für Freigaben (Benutzer, 2026-12-04), ohne fremde Bausteine."""

    @classmethod
    def setUpClass(cls):
        cls.ablaeufe = {p.name: p.read_text(encoding="utf-8") for p in sorted(ABLAEUFE.glob("*"))}
        cls.freigabe = cls.ablaeufe["freigabe.yml"]

    def test_nur_bei_einer_marke(self):
        """Kein Lauf bei einem gewöhnlichen Push, einem Pull Request, nach Zeitplan."""
        for name, text in self.ablaeufe.items():
            with self.subTest(ablauf=name):
                self.assertEqual(_schluessel_von_on(text), ["push", "tags"])

    def test_ohne_fremde_bausteine(self):
        for name, text in self.ablaeufe.items():
            with self.subTest(ablauf=name):
                self.assertEqual(re.findall(r"^\s*(?:-\s*)?uses\s*:.*$", text, re.M), [])

    def test_freigegeben_wird_nur_bei_einer_marke_v(self):
        """Eine Probe läuft durch bis vor die Freigabe -- jeder Befehl an die Freigabe nur bei «v…»."""
        self.assertIn(f'tags: ["v*", "{freigabe.PROBE}*"]', self.freigabe)
        nur_v = "if: startsWith(github.ref_name, 'v')"
        teile = _teile(self.freigabe)
        for name, teil in teile.items():
            kopf, schritte = _schritte(teil)
            for schritt in schritte:
                if "gh release" in schritt:
                    with self.subTest(teil=name, schritt=schritt.splitlines()[0]):
                        self.assertTrue(nur_v in kopf or nur_v in schritt)
        self.assertEqual(self.freigabe.count("gh release create"), 1)
        self.assertIn("--draft --verify-tag", self.freigabe)
        # Veröffentlicht wird erst, wenn jeder Rechner grün ist.
        self.assertEqual(self.freigabe.count("--draft=false"), 1)
        self.assertIn("--draft=false", teile["freigeben"])
        self.assertIn("needs: pruefen", teile["freigeben"])

    def test_der_schluessel_nur_wo_er_gebraucht_wird(self):
        """Kein Test und kein Paket sieht ihn: nur die Schritte, die mit der Freigabe sprechen."""
        self.assertNotIn("github.token", self.freigabe.split("\njobs:\n")[0])
        for name, teil in _teile(self.freigabe).items():
            kopf, schritte = _schritte(teil)
            self.assertNotIn("github.token", kopf)
            for schritt in schritte:
                if "github.token" in schritt:
                    with self.subTest(teil=name, schritt=schritt.splitlines()[0]):
                        self.assertIn("GH_TOKEN: ${{ github.token }}", schritt)
                        self.assertIn("gh release", schritt)
                        for befehl in ("tests.alle", "werkzeug/paket.py", "laufzeit.py"):
                            self.assertNotIn(befehl, schritt)

    def test_eine_probe_sagt_alles_auf_einmal(self):
        """
        Scheitert eine Prüfung, laufen die übrigen trotzdem; zum Entwurf kommt
        nur, was alle bestanden hat -- ohne Bedingung über den Stand gilt success().
        """
        weiter = "if: ${{ !cancelled() }}"
        geprueft = []
        for schritt in _schritte(_teile(self.freigabe)["pruefen"])[1]:
            with self.subTest(schritt=schritt.splitlines()[0]):
                if "gh release" in schritt:
                    self.assertNotRegex(schritt, r"always\(\)|failure\(\)|cancelled\(\)")
                elif "-m tests.alle" in schritt or "werkzeug/paket.py" in schritt:
                    self.assertIn(weiter, schritt)
                    geprueft.append(schritt)
        self.assertEqual(len(geprueft), 2)

    def test_je_system_ein_rechner(self):
        """Jedes Paket packt, prüft und lädt ein Rechner seines Systems; das Programm als Zip der für Linux."""
        matrix = {treffer.group(1): dict(re.findall(r"^ {12}([\w-]+): (.*)$", treffer.group(2), re.M))
                  for treffer in re.finditer(r"^ {10}- system: (\S+)\n((?: {12}[\w-]+: .*\n)+)",
                                             self.freigabe, re.M)}
        systeme = {art.schluessel: art for art in freigabe_systeme()}
        self.assertEqual(sorted(matrix), sorted(systeme))
        hochgeladen = []
        for schluessel, art in systeme.items():
            with self.subTest(system=schluessel):
                dateien = matrix[schluessel]["hochladen"].split()
                self.assertIn(art.datei, dateien)
                hochgeladen += dateien
        self.assertEqual(sorted(hochgeladen), sorted([paketordner.ZIP, *(a.datei for a in systeme.values())]))
        self.assertIn(paketordner.ZIP, matrix["linux-x86_64"]["hochladen"].split())
        self.assertEqual(self.freigabe.count("--system ${{ matrix.system }}"), 2)

    def test_die_befehle_gibt_es_und_melden_sich(self):
        """Was scheitern kann, meldet sich als Anmerkung (werkzeug/anmerken.py)."""
        for skriptdatei in set(re.findall(r"(werkzeug/\w+\.py)", self.freigabe)):
            with self.subTest(skript=skriptdatei):
                self.assertTrue((WURZEL / skriptdatei).is_file())
        for was in re.findall(r"werkzeug/freigabe\.py (\w+)", self.freigabe):
            with self.subTest(was=was):
                self.assertIn(was, ("pruefen", "titel", "notizen", "summen"))
        # Das Python des Pakets kommt vor den Tests: dann prüfen auch sie das Paket.
        self.assertLess(self.freigabe.index("werkzeug/laufzeit.py holen"),
                        self.freigabe.index("-m tests.alle"))
        for name, teil in _teile(self.freigabe).items():
            for schritt in _schritte(teil)[1]:
                for befehl in ("-m tests.alle", "werkzeug/paket.py", "laufzeit.py holen",
                               "freigabe.py pruefen", "freigabe.py summen"):
                    if befehl in schritt:
                        with self.subTest(teil=name, befehl=befehl):
                            self.assertIn("werkzeug/anmerken.py", schritt)


if __name__ == "__main__":
    unittest.main()
