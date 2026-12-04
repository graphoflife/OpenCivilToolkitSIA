"""
Das Programm als Zip (werkzeug/paket.py): was hineinkommt und was nicht,
dass es Byte für Byte gleich herauskommt, und dass es ausgepackt startet --
Oberfläche und MCP, aus dem ausgepackten Ordner.
"""

import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from tests.skripte import skript

paket = skript("paket")


class TestInhalt(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dateien = paket.dateien()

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
            for name in paket.INHALT:
                pfad = wurzel / name / "neu.txt" if (paket.WURZEL / name).is_dir() else wurzel / name
                pfad.parent.mkdir(parents=True, exist_ok=True)
                pfad.write_text("x", encoding="utf-8")
            (wurzel / ".gitignore").write_text("*.log\n", encoding="utf-8")
            (wurzel / "web" / "server.log").write_text("x", encoding="utf-8")
            subprocess.run(["git", "init", "--quiet", str(wurzel)], check=True)
            gefunden = paket.dateien(wurzel)
        self.assertIn("web/neu.txt", gefunden)
        self.assertNotIn("web/server.log", gefunden)

    def test_ein_fehlender_teil_bricht_ab(self):
        with tempfile.TemporaryDirectory() as leer, self.assertRaisesRegex(paket.PaketFehler,
                                                                            "«opencivil» fehlt"):
            paket.dateien(Path(leer))


class TestZip(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls._ordner = tempfile.TemporaryDirectory()
        cls.ordner = Path(cls._ordner.name)
        cls.zip = paket.packen(cls.ordner / "eins")

    @classmethod
    def tearDownClass(cls):
        cls._ordner.cleanup()

    def test_byte_fuer_byte_gleich(self):
        """Wer es aus derselben Marke neu baut, bekommt dieselbe Prüfsumme."""
        zweites = paket.packen(self.ordner / "zwei")
        self.assertEqual(zweites.read_bytes(), self.zip.read_bytes())

    def test_alles_in_einem_ordner(self):
        with zipfile.ZipFile(self.zip) as archiv:
            namen = archiv.namelist()
            self.assertEqual(namen, sorted(namen))
            self.assertEqual(namen, [f"{paket.OBEN}/{d}" for d in paket.dateien()])
            self.assertEqual({i.date_time for i in archiv.infolist()}, {paket.ZEIT})

    def test_die_pruefsumme_steht_daneben(self):
        summen = (self.zip.parent / paket.SUMMEN).read_text(encoding="utf-8")
        self.assertEqual(summen, f"{paket.pruefsumme(self.zip)}  {paket.ZIP}\n")

    def test_ausgepackt_startet_es(self):
        """Die Oberfläche geht auf, hat jede Datei zum Starten und rechnet das Beispiel; MCP meldet sich."""
        geprueft = paket.pruefen(self.zip)
        self.assertEqual(len(geprueft), 3, geprueft)
        self.assertIn("Die Oberfläche startet", geprueft[1])
        self.assertIn("Dateien zum Starten", geprueft[1])
        self.assertIn("Der Zugang für MCP meldet sich", geprueft[2])

    def test_eine_falsche_pruefsumme_faellt_auf(self):
        (self.ordner / "drei").mkdir()
        anderes = Path(shutil.copy(self.zip, self.ordner / "drei"))
        (anderes.parent / paket.SUMMEN).write_text(f"{'0' * 64}  {paket.ZIP}\n", encoding="utf-8")
        with self.assertRaisesRegex(paket.PaketFehler, "nennt nicht die Prüfsumme"):
            paket.pruefen(anderes)

    def test_eine_fehlende_datei_der_seite_faellt_auf(self):
        """Fehlt, was die Seite zum Starten lädt, startet sie zwar -- die Prüfung nennt die Datei."""
        alle = paket.dateien()
        ohne = [d for d in alle if d != "web/vendor/pyodide/pyodide.mjs"]
        with mock.patch.object(paket, "dateien", lambda wurzel=paket.WURZEL: ohne):
            luecke = paket.packen(self.ordner / "vier")
        with self.assertRaisesRegex(paket.PaketFehler, r"web/vendor/pyodide/pyodide\.mjs: HTTP Error 404"):
            paket.pruefen(luecke)


if __name__ == "__main__":
    unittest.main()
