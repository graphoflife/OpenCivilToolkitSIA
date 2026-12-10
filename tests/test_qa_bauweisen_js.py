"""
Die Nachweise der Querschnittsanalyse je Bauweise (``NACHWEISE`` in
``web/js/querschnittsanalyse.js``) gegen die Bauweisen des Kerns
(:class:`~opencivil.querschnitt.bauweise.Bauweise`).

Bis 2026-12-10 kannte die Seite nur die Bauweisen, die nicht Stahlbeton
sind, und zeigte jeder anderen still die Kacheln des Stahlbetons -- auch
einer Mischung, die der Kern gar nicht rechnet. Heute wirft sie bei einer
Bauweise, die in ``NACHWEISE`` fehlt; damit das nicht erst im Fenster
auffaellt, liest dieser Test die Tafel aus dem Quelltext, wie
``test_katalog_js.py`` die Aufrufe.
"""

import re
import unittest
from pathlib import Path

from opencivil.projekt.stabilitaet import STABILE
from opencivil.querschnitt.bauweise import Bauweise

QUELLE = Path(__file__).resolve().parents[1] / "web" / "js" / "querschnittsanalyse.js"


def nachweise():
    """Je Bauweise der Tafel der Text ihrer Kacheln, wie er im Quelltext steht."""
    tafel = re.search(r"^const NACHWEISE = \{\n(.*?)^\};", QUELLE.read_text(encoding="utf-8"),
                      flags=re.S | re.M)
    if not tafel:
        raise AssertionError("In querschnittsanalyse.js fehlt die Tafel NACHWEISE.")
    return dict(re.findall(r"^\s+(\w+): \(\) => (\[.*?\]),?$", tafel.group(1), flags=re.M))


class TestNachweiseJeBauweise(unittest.TestCase):
    def test_jede_bauweise_des_kerns_und_keine_andere(self):
        self.assertEqual(sorted(nachweise()), sorted(b.value for b in Bauweise))

    def test_knicken_und_kippen_wo_der_kern_spalten_hat(self):
        """Die Spalten eines Stabilitaetsfalls gibt der Kern nur den Bauweisen in ``STABILE``."""
        mit = {name for name, kacheln in nachweise().items() if "STABILITAET" in kacheln}
        self.assertEqual(mit, {b.value for b in STABILE})


if __name__ == "__main__":
    unittest.main()
