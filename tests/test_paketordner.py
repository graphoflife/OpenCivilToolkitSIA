"""
Der Aufbau des Pakets (opencivil/programm/paketordner.py) und start.py, das
die Fassung wählt, die startet (werkzeug/linux/start.py). start.py liegt
ausserhalb jeder Fassung und kommt nur mit dem ganzen Paket: seine Regel
steht darum zweimal, und hier wird geprüft, dass beide gleich wählen.
"""

import fcntl
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from opencivil.programm.paketordner import (
    AKTUELL, MCP_STARTER, PROGRAMM, STARTER, aktuelle, fassungen, paket, weglegen,
)

WURZEL = Path(__file__).resolve().parents[1]
START = WURZEL / "werkzeug" / "linux" / "start.py"

#: Ein Modul in jeder Fassung, das sagt, aus welcher es läuft -- und wartet, bis stdin zu ist.
PROBE = "import pathlib, sys\nprint(pathlib.Path(__file__).parent.name, flush=True)\nsys.stdin.read()\n"


def paket_anlegen(ordner, *fassungen_):
    """Ein ausgepacktes Paket mit den Startern, start.py und den Fassungen ``fassungen_``."""
    ordner.mkdir(parents=True)
    for name in (STARTER, MCP_STARTER):
        (ordner / name).write_text("#!/bin/sh\n", encoding="utf-8")
    shutil.copy(START, ordner / "start.py")
    for name in fassungen_:
        fassung_anlegen(ordner, name)
    return ordner


def fassung_anlegen(paket_, name):
    code = paket_ / PROGRAMM / name
    (code / "opencivil").mkdir(parents=True)
    (code / "probe.py").write_text(PROBE, encoding="utf-8")
    return code


def start_laden(paket_):
    """start.py des Pakets als Modul -- was unter ``__main__`` steht, läuft dabei nicht."""
    spec = importlib.util.spec_from_file_location(f"start_{id(paket_)}", paket_ / "start.py")
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


class TestPaket(unittest.TestCase):

    def setUp(self):
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def test_aus_dem_quellcode_kein_paket(self):
        self.assertIsNone(paket())
        self.assertIsNone(paket(WURZEL))

    def test_im_paket_ist_der_code_eine_fassung(self):
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.0")
        self.assertEqual(paket(ausgepackt / PROGRAMM / "1.0"), ausgepackt)
        # Wie vor dem 2026-12-04: der Code direkt unter programm/ -- das ist keines mehr.
        self.assertIsNone(paket(ausgepackt / PROGRAMM))
        self.assertIsNone(paket(ausgepackt / PROGRAMM / AKTUELL))
        # Ohne einen der Starter auch nicht.
        (ausgepackt / MCP_STARTER).unlink()
        self.assertIsNone(paket(ausgepackt / PROGRAMM / "1.0"))

    def test_die_fassungen_nach_ihren_zahlen(self):
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.10", "1.2", "0.0", "1.2.1")
        # Was keine Fassung ist oder ihr Programm nicht hat, zählt nicht.
        (ausgepackt / PROGRAMM / ".neu-1.11" / "opencivil").mkdir(parents=True)
        (ausgepackt / PROGRAMM / "1.11").mkdir()
        (ausgepackt / PROGRAMM / AKTUELL).write_text("1.2\n", encoding="utf-8")
        self.assertEqual(fassungen(ausgepackt), ["0.0", "1.2", "1.2.1", "1.10"])
        self.assertEqual(fassungen(self.ordner / "gibt es nicht"), [])


class TestWelcheStartet(unittest.TestCase):
    """aktuelle() und start.py wählen gleich -- und start.py startet, was es gewählt hat."""

    def setUp(self):
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def test_beide_waehlen_gleich(self):
        faelle = [
            (["1.0"], None, "1.0"),
            (["1.0", "1.2"], None, "1.2"),
            (["1.2", "1.10", "1.9"], None, "1.10"),
            (["1.0", "1.2"], "1.0\n", "1.0"),
            (["1.0", "1.2"], "  1.0  ", "1.0"),
            (["1.0", "1.2"], "1.5", "1.2"),
            (["1.0", "1.2"], "", "1.2"),
            (["0.0", "1.0"], None, "1.0"),
        ]
        for nummer, (namen, genannt, erwartet) in enumerate(faelle):
            with self.subTest(namen=namen, genannt=genannt):
                ausgepackt = paket_anlegen(self.ordner / str(nummer), *namen)
                if genannt is not None:
                    (ausgepackt / PROGRAMM / AKTUELL).write_text(genannt, encoding="utf-8")
                self.assertEqual(aktuelle(ausgepackt), erwartet)
                self.assertEqual(start_laden(ausgepackt).gewaehlt(), erwartet)

    def test_eine_halbe_fassung_startet_nicht(self):
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.0")
        (ausgepackt / PROGRAMM / "1.2").mkdir()
        (ausgepackt / PROGRAMM / AKTUELL).write_text("1.2", encoding="utf-8")
        self.assertEqual(aktuelle(ausgepackt), "1.0")
        self.assertEqual(start_laden(ausgepackt).gewaehlt(), "1.0")

    def test_ohne_fassung_sagt_es_das(self):
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil")
        self.assertIsNone(aktuelle(ausgepackt))
        with self.assertRaisesRegex(SystemExit, "keine Fassung"):
            start_laden(ausgepackt).gewaehlt()

    def test_start_laesst_die_fassung_laufen_und_haelt_sie(self):
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.0", "1.2")
        lauf = subprocess.Popen([sys.executable, "-I", str(ausgepackt / "start.py"), "probe"],
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        try:
            self.assertEqual(lauf.stdout.readline().strip(), "1.2")
            # Was läuft, lässt sich nicht weglegen; was nicht läuft, schon.
            self.assertFalse(weglegen(ausgepackt / PROGRAMM / "1.2"))
            self.assertTrue(weglegen(ausgepackt / PROGRAMM / "1.0"))
        finally:
            lauf.stdin.close()
            self.assertEqual(lauf.wait(timeout=30), 0)
            lauf.stdout.close()
        self.assertEqual(fassungen(ausgepackt), ["1.2"])
        self.assertTrue(weglegen(ausgepackt / PROGRAMM / "1.2"))
        self.assertEqual(sorted(p.name for p in (ausgepackt / PROGRAMM).iterdir()), [])


class TestWeglegen(unittest.TestCase):

    def test_frei_gesperrt_und_weg(self):
        with tempfile.TemporaryDirectory() as ordner:
            fassung = Path(ordner) / "1.0"
            self.assertFalse(weglegen(fassung))
            (fassung / "opencivil").mkdir(parents=True)
            sperre = os.open(fassung, os.O_RDONLY | os.O_DIRECTORY)
            try:
                fcntl.flock(sperre, fcntl.LOCK_SH)
                self.assertFalse(weglegen(fassung))
                self.assertTrue((fassung / "opencivil").is_dir())
            finally:
                os.close(sperre)
            # Was ein früherer Versuch liegen liess, stört nicht.
            (Path(ordner) / ".weg-1.0" / "alt").mkdir(parents=True)
            self.assertTrue(weglegen(fassung))
            self.assertEqual(list(Path(ordner).iterdir()), [])

    def test_start_py_greift_nicht_ins_leere(self):
        """Wer eine Fassung weglegt, sperrt sie vorher: start.py wählt danach neu."""
        with tempfile.TemporaryDirectory() as ordner:
            ausgepackt = paket_anlegen(Path(ordner) / "OpenCivil", "1.0", "1.2")
            self.assertTrue(weglegen(ausgepackt / PROGRAMM / "1.2"))
            self.assertEqual(start_laden(ausgepackt).gewaehlt(), "1.0")


if __name__ == "__main__":
    unittest.main()
