"""
Das Programm als Zip und das Paket für Linux (werkzeug/paket.py): was
hineinkommt und was nicht, dass es Byte für Byte gleich herauskommt, und
dass es ausgepackt startet -- Oberfläche und MCP, aus dem ausgepackten
Ordner.

Das Paket für Linux braucht das Python im Vorrat (werkzeug/laufzeit.py);
fehlt es, laufen seine Tests nicht -- kein Test lädt etwas. Der Ablauf
«Freigabe» holt es vor den Tests.
"""

import json
import shutil
import subprocess
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from opencivil import fassung
from opencivil.programm import paketordner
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
            self.assertEqual(namen, [f"{paket.OBEN}/{d}" for d in paket.programm()])
            self.assertEqual({i.date_time for i in archiv.infolist()}, {paket.ZEIT})

    def test_ohne_pyodide_mit_dem_was_die_fassung_braucht(self):
        """Pyodide kommt nur mit dem ganzen Paket: ein Update bringt das Programm allein."""
        with zipfile.ZipFile(self.zip) as archiv:
            namen = archiv.namelist()
            braucht = json.loads(archiv.read(f"{paket.OBEN}/{paketordner.BRAUCHT}"))
        self.assertEqual([n for n in namen if paket.PYODIDE in n], [])
        self.assertTrue(any(d.startswith(paket.PYODIDE) for d in paket.dateien()))
        self.assertEqual(braucht, paket.braucht())
        self.assertEqual(set(braucht), {"fassung", "datenfassung", "python", "pyodide"})
        self.assertEqual(braucht["fassung"], paketordner.ordnername(fassung.FASSUNG))
        self.assertLess(self.zip.stat().st_size, 10e6)

    def test_die_pruefsumme_steht_daneben(self):
        summen = (self.zip.parent / paket.SUMMEN).read_text(encoding="utf-8")
        self.assertEqual(summen, f"{paket.pruefsumme(self.zip)}  {paket.ZIP}\n")

    def test_ausgepackt_startet_es(self):
        """Die Oberfläche geht auf, hat jede Datei zum Starten und rechnet das Beispiel; MCP meldet sich."""
        geprueft = paket.pruefen(self.zip)
        self.assertEqual(len(geprueft), 4, geprueft)
        self.assertIn("ohne Pyodide", geprueft[1])
        self.assertIn("Die Oberfläche startet", geprueft[2])
        self.assertIn("Dateien zum Starten", geprueft[2])
        self.assertIn("Der Zugang für MCP meldet sich", geprueft[3])

    def test_eine_falsche_pruefsumme_faellt_auf(self):
        (self.ordner / "drei").mkdir()
        anderes = Path(shutil.copy(self.zip, self.ordner / "drei"))
        (anderes.parent / paket.SUMMEN).write_text(f"{'0' * 64}  {paket.ZIP}\n", encoding="utf-8")
        with self.assertRaisesRegex(paket.PaketFehler, "nennt nicht die Prüfsumme"):
            paket.pruefen(anderes)

    def test_eine_fehlende_datei_der_seite_faellt_auf(self):
        """Fehlt, was die Seite zum Starten lädt, startet sie zwar -- die Prüfung nennt die Datei."""
        alle = paket.dateien()
        ohne = [d for d in alle if d != "web/vendor/katex/katex.min.js"]
        with mock.patch.object(paket, "dateien", lambda wurzel=paket.WURZEL: ohne):
            luecke = paket.packen(self.ordner / "vier")
        with self.assertRaisesRegex(paket.PaketFehler, r"web/vendor/katex/katex\.min\.js: HTTP Error 404"):
            paket.pruefen(luecke)



@unittest.skipIf(paket.laufzeit.archiv(paket.SYSTEM) is None,
                 "Das Python für das Paket liegt nicht im Vorrat: 'python3 werkzeug/laufzeit.py holen'.")
class TestLinux(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls._ordner = tempfile.TemporaryDirectory()
        cls.ordner = Path(cls._ordner.name)
        cls.tar = paket.packen_linux(cls.ordner / "eins")
        with tarfile.open(cls.tar) as archiv:
            cls.eintraege = {e.name: e for e in archiv.getmembers()}

    @classmethod
    def tearDownClass(cls):
        cls._ordner.cleanup()

    def test_byte_fuer_byte_gleich(self):
        zweites = paket.packen_linux(self.ordner / "zwei")
        self.assertEqual(zweites.read_bytes(), self.tar.read_bytes())

    def test_was_im_paket_liegt(self):
        oben = paket.OBEN
        namen = list(self.eintraege)
        self.assertEqual(namen, sorted(namen))
        self.assertTrue(all(n == oben or n.startswith(f"{oben}/") for n in namen))
        for starter in paket.STARTER:
            with self.subTest(starter=starter):
                self.assertEqual(self.eintraege[f"{oben}/{starter}"].mode, 0o755)
        self.assertTrue(self.eintraege[f"{oben}/python/bin/python3"].issym())
        fassung_im_paket = f"{oben}/{paketordner.PROGRAMM}/{paketordner.ordnername(fassung.FASSUNG)}/"
        programm = sorted(n[len(fassung_im_paket):] for n, e in self.eintraege.items()
                          if n.startswith(fassung_im_paket) and e.isfile())
        self.assertEqual(programm, list(paket.programm()))
        aktuell = f"{oben}/{paketordner.PROGRAMM}/{paketordner.AKTUELL}"
        self.assertEqual([n for n, e in self.eintraege.items() if e.isfile()
                          and n.startswith(f"{oben}/{paketordner.PROGRAMM}/")
                          and not n.startswith(fassung_im_paket)], [aktuell])
        with tarfile.open(self.tar) as archiv:
            self.assertEqual(archiv.extractfile(aktuell).read().decode("utf-8"),
                             f"{paketordner.ordnername(fassung.FASSUNG)}\n")
        pyodide = sorted(n[len(f"{oben}/{paketordner.PYODIDE}/"):] for n, e in self.eintraege.items()
                         if n.startswith(f"{oben}/{paketordner.PYODIDE}/") and e.isfile())
        self.assertEqual(pyodide, [d[len(paket.PYODIDE):] for d in paket.dateien()
                                   if d.startswith(paket.PYODIDE)])
        for datei in (paketordner.ZEICHEN["linux"], paketordner.MITGEBRACHT, "LIESMICH.txt",
                      "start.py"):
            with self.subTest(datei=datei):
                self.assertTrue(self.eintraege[f"{oben}/{datei}"].isfile())
        self.assertEqual({(e.mtime, e.uid, e.gid, e.uname, e.gname)
                          for e in self.eintraege.values()}, {(paket.TAR_ZEIT, 0, 0, "", "")})

    def test_vom_python_faellt_weg_was_das_programm_nie_braucht(self):
        python = [n[len(f"{paket.OBEN}/python/"):] for n in self.eintraege
                  if n.startswith(f"{paket.OBEN}/python/")]
        self.assertEqual([n for n in python if n.startswith(paket.WEG)], [])
        for bleibt in ("bin/python3", "lib/python3.14/json/__init__.py",
                       "lib/python3.14/lib-dynload/_dbm.cpython-314-x86_64-linux-gnu.so"):
            with self.subTest(bleibt=bleibt):
                self.assertIn(bleibt, python)

    def test_was_das_paket_mitbringt_passt_zu_dem_was_die_fassung_braucht(self):
        with tarfile.open(self.tar) as archiv:
            mitgebracht = json.loads(archiv.extractfile(
                f"{paket.OBEN}/{paketordner.MITGEBRACHT}").read())
        self.assertEqual(mitgebracht, paket.mitgebracht())
        braucht = paket.braucht()
        self.assertEqual(mitgebracht["pyodide"], braucht["pyodide"])
        self.assertTrue(mitgebracht["python"].startswith(braucht["python"] + "."))

    def test_das_programm_ist_im_zip_dasselbe(self):
        """Was ein Update bringt, ist Byte für Byte die Fassung im ganzen Paket."""
        zip_pfad = paket.packen(self.ordner / "fuenf")
        fassung_im_paket = f"{paket.OBEN}/{paketordner.PROGRAMM}/{paketordner.ordnername(fassung.FASSUNG)}/"
        with zipfile.ZipFile(zip_pfad) as archiv, tarfile.open(self.tar) as tar:
            for name in paket.programm():
                with self.subTest(name=name):
                    self.assertEqual(archiv.read(f"{paket.OBEN}/{name}"),
                                     tar.extractfile(fassung_im_paket + name).read())

    def test_liesmich_nennt_das_python(self):
        with tarfile.open(self.tar) as archiv:
            text = archiv.extractfile(f"{paket.OBEN}/LIESMICH.txt").read().decode("utf-8")
        self.assertIn(f"Python {paket.laufzeit.laufzeit(paket.SYSTEM).python}", text)
        self.assertNotIn("{python}", text)

    def test_ausgepackt_startet_es(self):
        """Das Python, das Programm ohne Fenster in einem leeren Benutzerordner, MCP."""
        geprueft = paket.pruefen_linux(self.tar)
        self.assertEqual(len(geprueft), 5, geprueft)
        self.assertIn("Das Python im Paket läuft", geprueft[1])
        self.assertIn("Das Programm startet", geprueft[2])
        self.assertIn("Arbeitsstand in die Dokumente", geprueft[3])
        self.assertIn("Der Zugang für MCP meldet sich", geprueft[4])

    def test_ohne_python_im_vorrat_sagt_es_wie_man_es_holt(self):
        with tempfile.TemporaryDirectory() as leer, \
                self.assertRaisesRegex(paket.PaketFehler, "laufzeit.py holen"):
            paket.packen_linux(Path(leer) / "ziel", vorrat=Path(leer))

    def test_beide_pruefsummen_stehen_daneben(self):
        ziel = self.ordner / "drei"
        zip_pfad = paket.packen(ziel)
        tar_pfad = paket.packen_linux(ziel)
        self.assertEqual((ziel / paket.SUMMEN).read_text(encoding="utf-8"),
                         f"{paket.pruefsumme(zip_pfad)}  {paket.ZIP}\n"
                         f"{paket.pruefsumme(tar_pfad)}  {paket.LINUX}\n")


if __name__ == "__main__":
    unittest.main()
