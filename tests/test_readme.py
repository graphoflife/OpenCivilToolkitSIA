"""
tests/test_readme.py -- die Python-Beispiele des README laufen.

Der Abschnitt «In Python, ohne Oberfläche» zeigt, wie man ohne Oberfläche
rechnet. Bis 2026-12-03 brachen vier seiner neun Blöcke ab -- zwei Betone
ohne ``beton=``, die Rechenart von vor ihrer Wahl je Material, ``"M"``
statt ``"M_y"``, die Wände des alten Erdbebens --, und kein Test merkte es. Hier
laufen sie nacheinander, wie ein Leser sie abtippt, in einem leeren Ordner,
und das Projekt, das sie bauen, ist danach ganz: nichts daran ist unfertig.
"""

import contextlib
import io
import os
import re
import tempfile
import unittest
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent


def bloecke() -> list:
    """Die Python-Blöcke des Abschnitts, in ihrer Reihenfolge."""
    text = (WURZEL / "README.md").read_text(encoding="utf-8")
    anfang = text.index("## In Python, ohne Oberfläche")
    ende = text.index("\n## ", anfang + 1)
    return re.findall(r"```python\n(.*?)```", text[anfang:ende], re.S)


class TestReadme(unittest.TestCase):

    def test_die_beispiele_laufen(self):
        namen: dict = {}
        vorher = os.getcwd()
        with tempfile.TemporaryDirectory() as ordner:
            os.chdir(ordner)
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    for i, block in enumerate(bloecke(), 1):
                        exec(compile(block, f"README, Block {i}", "exec"), namen)
            finally:
                os.chdir(vorher)
        unfertige = namen["p"].aufbauen().unfertige
        self.assertEqual({k: u.grund for k, u in unfertige.items()}, {})


if __name__ == "__main__":
    unittest.main()
