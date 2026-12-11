"""
Der Aufbau des Pakets (opencivil/programm/paketordner.py) und start.py, das
die Fassung wählt, die startet, und sie hält (werkzeug/starter/start.py).
start.py liegt ausserhalb jeder Fassung und kommt nur mit dem ganzen Paket:
seine Regeln stehen darum zweimal, und hier wird geprüft, dass beide gleich
wählen und dass weglegen achtet, was start.py hält -- auf jedem System, auf
dem die Tests laufen.
"""

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from opencivil.programm import system
from opencivil.programm.paketordner import (
    AKTUELL, MCP_STARTER, PROGRAMM, START, STARTER, aktuelle, aufruf, fassungen, paket,
    sperrdatei, weglegen,
)

WURZEL = Path(__file__).resolve().parents[1]
START_PY = WURZEL / "werkzeug" / "starter" / START

#: Ein Modul in jeder Fassung, das sagt, aus welcher es läuft -- und wartet, bis stdin zu ist.
PROBE = "import pathlib, sys\nprint(pathlib.Path(__file__).parent.name, flush=True)\nsys.stdin.read()\n"


def paket_anlegen(ordner, *fassungen_):
    """Ein ausgepacktes Paket mit den Startern, start.py und den Fassungen ``fassungen_``."""
    ordner.mkdir(parents=True)
    for name in (STARTER, MCP_STARTER):
        (ordner / name).write_text("#!/bin/sh\n", encoding="utf-8")
    shutil.copy(START_PY, ordner / START)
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
    spec = importlib.util.spec_from_file_location(f"start_{id(paket_)}", paket_ / START)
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
        # Ohne start.py auch nicht: das hat jedes Paket, auf jedem System.
        (ausgepackt / START).unlink()
        self.assertIsNone(paket(ausgepackt / PROGRAMM / "1.0"))

    def test_der_aufruf_der_starter(self):
        ausgepackt = Path("/opt/OpenCivil")
        self.assertEqual(aufruf(ausgepackt, "opencivil.mcp", "python/bin/python3"),
                         [str(ausgepackt / "python" / "bin" / "python3"), "-I", "-X", "utf8",
                          str(ausgepackt / START), "opencivil.mcp"])
        # Die Starter für Linux und macOS rufen dasselbe.
        for name, modul in ((STARTER, "opencivil.programm"), (MCP_STARTER, "opencivil.mcp")):
            with self.subTest(name=name):
                text = (START_PY.parent / name).read_text(encoding="utf-8")
                self.assertIn(f'exec "$hier/{system.LINUX.python}" -I -X utf8 "$hier/{START}" '
                              f'{modul} "$@"\n', text)
        # Die für Windows auch.
        for name, modul in (("OpenCivil.cmd", "opencivil.programm"),
                            ("opencivil-mcp.cmd", "opencivil.mcp")):
            with self.subTest(name=name):
                text = (START_PY.parent / name).read_text(encoding="utf-8")
                self.assertIn(f'"%~dp0{system.WINDOWS.python.replace("/", chr(92))}" -I -X utf8 '
                              f'"%~dp0{START}" {modul} %*\n', text)

    def test_die_fassungen_nach_ihren_zahlen(self):
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.10", "1.2", "0.0", "1.2.1")
        # Was keine Fassung ist oder ihr Programm nicht hat, zählt nicht.
        (ausgepackt / PROGRAMM / ".neu-1.11" / "opencivil").mkdir(parents=True)
        (ausgepackt / PROGRAMM / "1.11").mkdir()
        sperrdatei(ausgepackt / PROGRAMM / "1.2").touch()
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
        lauf = subprocess.Popen([sys.executable, "-I", str(ausgepackt / START), "probe"],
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

    def setUp(self):
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def test_frei_gesperrt_und_weg(self):
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.0")
        fassung = ausgepackt / PROGRAMM / "1.0"
        self.assertFalse(weglegen(ausgepackt / PROGRAMM / "2.0"))
        # Wie start.py sie hält, solange sie läuft -- hier im selben Prozess.
        sperre = start_laden(ausgepackt).halten("1.0")
        try:
            self.assertFalse(weglegen(fassung))
            self.assertTrue((fassung / "opencivil").is_dir())
        finally:
            os.close(sperre)
        # Was ein früherer Versuch liegen liess, stört nicht.
        (ausgepackt / PROGRAMM / ".weg-1.0" / "alt").mkdir(parents=True)
        self.assertTrue(weglegen(fassung))
        # Auch die Sperre ist weg.
        self.assertEqual(list((ausgepackt / PROGRAMM).iterdir()), [])

    def test_zwei_halten_sie(self):
        """Eine geteilte Sperre: zwei Prozesse lassen dieselbe Fassung laufen."""
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.0")
        start = start_laden(ausgepackt)
        erste, zweite = start.halten("1.0"), start.halten("1.0")
        os.close(erste)
        self.assertFalse(weglegen(ausgepackt / PROGRAMM / "1.0"))
        os.close(zweite)
        self.assertTrue(weglegen(ausgepackt / PROGRAMM / "1.0"))

    def test_start_py_greift_nicht_ins_leere(self):
        """Wer eine Fassung weglegt, sperrt sie vorher: start.py wählt danach neu."""
        ausgepackt = paket_anlegen(self.ordner / "OpenCivil", "1.0", "1.2")
        self.assertTrue(weglegen(ausgepackt / PROGRAMM / "1.2"))
        self.assertEqual(start_laden(ausgepackt).gewaehlt(), "1.0")


if __name__ == "__main__":
    unittest.main()
