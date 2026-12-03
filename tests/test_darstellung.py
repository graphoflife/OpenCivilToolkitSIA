"""
Die dunkle Darstellung (``web/js/darstellung.js``): jede Farbe aus ``:root``
in ``web/css/10-grundlage.css`` hat dort auch einen dunklen Wert. Fehlte er,
stünde die helle Farbe still auf dem dunklen Grund -- eine helle Fläche, auf
der die helle Schrift verschwindet.
"""

import re
import unittest
from pathlib import Path

GRUNDLAGE = Path(__file__).resolve().parents[1] / "web" / "css" / "10-grundlage.css"

#: Eine Farbe im Wert: #rgb bis #rrggbbaa oder rgb()/rgba().
FARBE = re.compile(r"#[0-9a-fA-F]{3,8}\b|rgba?\(")
NAME = re.compile(r"(--[\w-]+)\s*:\s*([^;]+);")


def block(text: str, kopf: str) -> str:
    """Der Inhalt der Regel, die mit ``kopf {`` beginnt -- ohne Kommentare."""
    anfang = text.index(kopf + " {") + len(kopf) + 2
    ende = text.index("}", anfang)
    return re.sub(r"/\*.*?\*/", "", text[anfang:ende], flags=re.S)


class TestDunkleDarstellung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        text = GRUNDLAGE.read_text(encoding="utf-8")
        cls.hell = dict(NAME.findall(block(text, ":root")))
        cls.dunkel = dict(NAME.findall(block(text, ':root[data-darstellung="dunkel"]')))

    def test_jede_farbe_hat_einen_dunklen_wert(self):
        """Was auf eine andere Farbe zeigt (``var(--blau)``), folgt ihr von selbst."""
        farben = {n for n, wert in self.hell.items() if FARBE.search(wert)}
        self.assertGreater(len(farben), 80)
        self.assertEqual(sorted(farben - set(self.dunkel)), [])

    def test_dunkel_nur_bekannte_namen(self):
        """Ein Tippfehler im dunklen Block gäbe eine Farbe, die niemand liest."""
        self.assertEqual(sorted(set(self.dunkel) - set(self.hell)), [])

    def test_dunkel_nur_farben(self):
        """Masse und Breiten sind in beiden Darstellungen dieselben."""
        self.assertEqual(sorted(n for n, wert in self.dunkel.items() if not FARBE.search(wert)), [])


if __name__ == "__main__":
    unittest.main()
