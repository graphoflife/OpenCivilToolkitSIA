"""
Das Programm als Zip (werkzeug/paket.py, werkzeug/paketinhalt.py): was
hineinkommt und was nicht, dass es Byte für Byte gleich herauskommt, und
dass es ausgepackt startet -- Oberfläche und MCP, aus dem ausgepackten
Ordner (werkzeug/paketprobe.py). Die ganzen Pakete je System prüfen
test_paket_linux, test_paket_windows, test_paket_mac und
test_paket_mac_intel (tests/systempakete.py).
"""

import contextlib
import dataclasses
import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from opencivil import fassung
from opencivil.programm import paketordner, system, windows
from tests.skripte import skript

paket = skript("paket")
inhalt = paket.paketinhalt
probe = paket.paketprobe


class TestInhalt(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dateien = inhalt.dateien()

    def test_was_ein_benutzer_braucht(self):
        """Dazu Pyodide und das Paket der Kernquellen: die App «Python» rechnet im Browser."""
        for datei in ("opencivil/__init__.py", "opencivil/web/server.py", "opencivil/mcp/__main__.py",
                      "web/index.html", "web/js/app.js", "web/vendor/katex/katex.min.js",
                      "web/vendor/pyodide/pyodide.mjs", "web/vendor/pyodide/pyodide.asm.wasm",
                      "web/kern/quellen.json", "notizbuch/Start.md", "index.html", "start_ui.py",
                      ".mcp.json", "LICENSE", "README.md"):
            with self.subTest(datei=datei):
                self.assertIn(datei, self.dateien)

    def test_was_nur_das_repo_braucht_bleibt_draussen(self):
        """Tests, Werkzeuge, die Einstellungen von Obsidian, was Python ablegt."""
        for datei in self.dateien:
            with self.subTest(datei=datei):
                self.assertFalse(datei.startswith(("tests/", "werkzeug/", ".github/", ".git/",
                                                   "notizbuch/.obsidian/")))
                self.assertNotIn("__pycache__", datei)

    def test_was_git_ausnimmt_bleibt_draussen(self):
        """Ein Protokoll, das daliegt, kommt nicht mit; eine neue Datei, noch ohne Commit, schon."""
        with tempfile.TemporaryDirectory() as ordner:
            wurzel = Path(ordner)
            for name in inhalt.INHALT:
                pfad = wurzel / name / "neu.txt" if (inhalt.WURZEL / name).is_dir() else wurzel / name
                pfad.parent.mkdir(parents=True, exist_ok=True)
                pfad.write_text("x", encoding="utf-8")
            (wurzel / ".gitignore").write_text("*.log\n", encoding="utf-8")
            (wurzel / "web" / "server.log").write_text("x", encoding="utf-8")
            subprocess.run(["git", "init", "--quiet", str(wurzel)], check=True)
            gefunden = inhalt.dateien(wurzel)
        self.assertIn("web/neu.txt", gefunden)
        self.assertNotIn("web/server.log", gefunden)

    def test_ein_fehlender_teil_bricht_ab(self):
        with tempfile.TemporaryDirectory() as leer, self.assertRaisesRegex(inhalt.PaketFehler,
                                                                            "«opencivil» fehlt"):
            inhalt.dateien(Path(leer))


class TestZip(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls._ordner = tempfile.TemporaryDirectory()
        cls.ordner = Path(cls._ordner.name)
        cls.zip = inhalt.packen(cls.ordner / "eins")

    @classmethod
    def tearDownClass(cls):
        cls._ordner.cleanup()

    def test_byte_fuer_byte_gleich(self):
        """Wer es aus derselben Marke neu baut, bekommt dieselbe Prüfsumme."""
        zweites = inhalt.packen(self.ordner / "zwei")
        self.assertEqual(zweites.read_bytes(), self.zip.read_bytes())

    def test_alles_in_einem_ordner(self):
        with zipfile.ZipFile(self.zip) as archiv:
            namen = archiv.namelist()
            self.assertEqual(namen, sorted(namen))
            self.assertEqual(namen, [f"{paketordner.OBEN}/{d}" for d in inhalt.programm()])
            self.assertEqual({i.date_time for i in archiv.infolist()}, {inhalt.ZEIT})

    def test_ohne_pyodide_mit_dem_was_die_fassung_braucht(self):
        """Pyodide kommt nur mit dem ganzen Paket: ein Update bringt das Programm allein."""
        with zipfile.ZipFile(self.zip) as archiv:
            namen = archiv.namelist()
            braucht = json.loads(archiv.read(f"{paketordner.OBEN}/{paketordner.BRAUCHT}"))
        self.assertEqual([n for n in namen if inhalt.PYODIDE in n], [])
        self.assertTrue(any(d.startswith(inhalt.PYODIDE) for d in inhalt.dateien()))
        self.assertEqual(braucht, inhalt.braucht())
        self.assertEqual(set(braucht), {"fassung", "datenfassung", "python", "pyodide"})
        self.assertEqual(braucht["fassung"], fassung.FASSUNG)
        # Pyodide allein hat gepackt gut 13 MB: die Grenze hält es draussen und lässt
        # dem Programm Raum. Am 2026-12-04 hatte das Zip 6.6 MB, am 2026-12-18 gut 10.
        self.assertLess(self.zip.stat().st_size, 15e6)

    def test_die_pruefsumme_steht_daneben(self):
        summen = (self.zip.parent / paketordner.SUMMEN).read_text(encoding="utf-8")
        self.assertEqual(summen, f"{inhalt.pruefsumme(self.zip)}  {paketordner.ZIP}\n")

    def test_ausgepackt_startet_es(self):
        """Die Oberfläche geht auf, hat jede Datei zum Starten und rechnet das Beispiel; MCP meldet sich."""
        geprueft = probe.pruefen_programm(self.zip)
        self.assertEqual(len(geprueft), 4, geprueft)
        self.assertIn("ohne Pyodide", geprueft[1])
        self.assertIn("Die Oberfläche startet", geprueft[2])
        self.assertIn("Dateien zum Starten", geprueft[2])
        self.assertIn("Der Zugang für MCP meldet sich", geprueft[3])

    def test_eine_falsche_pruefsumme_faellt_auf(self):
        (self.ordner / "drei").mkdir()
        anderes = Path(shutil.copy(self.zip, self.ordner / "drei"))
        (anderes.parent / paketordner.SUMMEN).write_text(f"{'0' * 64}  {paketordner.ZIP}\n",
                                                      encoding="utf-8")
        with self.assertRaisesRegex(inhalt.PaketFehler, "nennt nicht die Prüfsumme"):
            probe.pruefen_programm(anderes)

    def test_eine_fehlende_datei_der_seite_faellt_auf(self):
        """Fehlt, was die Seite zum Starten lädt, startet sie zwar -- die Prüfung nennt die Datei."""
        alle = inhalt.dateien()
        ohne = [d for d in alle if d != "web/vendor/katex/katex.min.js"]
        with mock.patch.object(inhalt, "dateien", lambda wurzel=inhalt.WURZEL: ohne):
            luecke = inhalt.packen(self.ordner / "vier")
        with self.assertRaisesRegex(inhalt.PaketFehler, r"web/vendor/katex/katex\.min\.js: HTTP Error 404"):
            probe.pruefen_programm(luecke)


class TestEinPython(unittest.TestCase):
    """Das Programm ist auf jedem System dasselbe: es braucht überall dasselbe Python, bis auf die letzte Zahl."""

    def test_ein_anderes_python_fuer_ein_system_bricht_ab(self):
        anders = dict(inhalt.laufzeit.LAUFZEITEN)
        schluessel = next(iter(anders))
        anders[schluessel] = dataclasses.replace(anders[schluessel], python="3.15.0")
        with mock.patch.object(inhalt.laufzeit, "LAUFZEITEN", anders), \
                self.assertRaisesRegex(inhalt.PaketFehler, "verschiedene Python mit: 3.14, 3.15"):
            inhalt.python_kurz()

    def test_heute_eines(self):
        self.assertEqual(inhalt.python_kurz(), inhalt.braucht()["python"])


class TestBenutzer(unittest.TestCase):
    """Die Probe startet das Paket in einem leeren Benutzerordner -- nichts landet im echten."""

    def test_jeder_ort_des_programms_liegt_darin(self):
        """Auch wo der Rechner jede Variable anderswohin zeigen lässt."""
        aussen = str(Path("/aussen").resolve())
        rechner = {variable: aussen for variable in (
            "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "XDG_CONFIG_HOME", "XDG_STATE_HOME",
            "XDG_DATA_HOME", "XDG_CACHE_HOME")}
        with tempfile.TemporaryDirectory() as ordner, mock.patch.dict(os.environ, rechner), \
                mock.patch.object(windows, "dokumente", return_value=None):
            heim = Path(ordner).resolve()
            for welches in (system.LINUX, system.WINDOWS, system.MAC):
                with self.subTest(system=welches.name), probe.Benutzer(heim, welches).gilt():
                    for ort in (welches.zustand.pfad(), welches.einstellungen.pfad(),
                                welches.programme(), welches.claude_datei(), welches.dokumente()):
                        self.assertTrue(ort.is_relative_to(heim), ort)


class TestBefehlszeile(unittest.TestCase):

    def test_das_programm_mit_pruefsumme(self):
        with tempfile.TemporaryDirectory() as ordner, contextlib.redirect_stdout(io.StringIO()) as aus:
            self.assertEqual(paket.main(["--ziel", ordner]), 0)
            self.assertEqual(sorted(p.name for p in Path(ordner).iterdir()),
                             sorted([paketordner.ZIP, paketordner.SUMMEN]))
        self.assertIn(f"{paketordner.ZIP}: ", aus.getvalue())

    def test_ein_fehler_ist_ein_satz_und_code_1(self):
        with tempfile.TemporaryDirectory() as ordner, \
                contextlib.redirect_stderr(io.StringIO()) as fehler, \
                mock.patch.object(inhalt, "dateien", side_effect=inhalt.PaketFehler("«web» fehlt.")):
            self.assertEqual(paket.main(["--ziel", ordner]), 1)
        self.assertEqual(fehler.getvalue(), "Paket: «web» fehlt.\n")


if __name__ == "__main__":
    unittest.main()
