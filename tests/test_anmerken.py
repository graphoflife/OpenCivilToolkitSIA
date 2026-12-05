"""
werkzeug/anmerken.py: ein Befehl auf den Rechnern von GitHub, seine Fehler
als Anmerkungen -- die liest jeder, das Protokoll nur, wer angemeldet ist.
"""

import subprocess
import sys
import unittest

from tests.skripte import WURZEL, skript

anmerken = skript("anmerken")
SKRIPT = str(WURZEL / "werkzeug" / "anmerken.py")

#: Was unittest bei zwei Fehlern schreibt.
UNITTEST = "\n".join([
    "...F.E",
    "=" * 70,
    "ERROR: test_a (tests.test_x.TestX.test_a)",
    "-" * 70,
    "Traceback (most recent call last):",
    '  File "x.py", line 1, in test_a',
    "ValueError: kaputt",
    "",
    "=" * 70,
    "FAIL: test_b (tests.test_x.TestX.test_b)",
    "-" * 70,
    "AssertionError: 1 != 2",
    "",
    "-" * 70,
    "Ran 6 tests in 0.1s",
    "",
    "FAILED (failures=1, errors=1)",
    "",
])


class TestAnmerkungen(unittest.TestCase):

    def test_je_fehler_von_unittest_eine(self):
        gefunden = anmerken.anmerkungen(UNITTEST)
        self.assertEqual(len(gefunden), 2)
        self.assertTrue(gefunden[0].startswith("ERROR: test_a (tests.test_x.TestX.test_a)\n"))
        self.assertTrue(gefunden[0].endswith("\nValueError: kaputt"))
        self.assertEqual(gefunden[1], f"FAIL: test_b (tests.test_x.TestX.test_b)\n{'-' * 70}\n"
                                      f"AssertionError: 1 != 2")

    def test_sonst_das_ende_der_ausgabe(self):
        gefunden = anmerken.anmerkungen("x" * anmerken.ZEICHEN + "\nPaket: kaputt.\n")
        self.assertEqual(len(gefunden), 1)
        self.assertTrue(gefunden[0].startswith("…x"))
        self.assertTrue(gefunden[0].endswith("\nPaket: kaputt."))
        self.assertEqual(len(gefunden[0]), anmerken.ZEICHEN + 1)

    def test_hoechstens_so_viele_wie_github_zeigt(self):
        gefunden = anmerken.anmerkungen("".join(f"{'=' * 70}\nFAIL: test_{i}\nAssertionError\n"
                                                for i in range(15)))
        self.assertEqual(len(gefunden), anmerken.HOECHSTENS)
        self.assertEqual(gefunden[-2], "FAIL: test_8\nAssertionError")
        # Die letzte nennt die übrigen, je mit ihrer ersten Zeile.
        self.assertEqual(gefunden[-1], "\n".join(["… und 6 weitere Fehler:",
                                                  *(f"FAIL: test_{i}" for i in range(9, 15))]))

    def test_auch_die_liste_der_uebrigen_hat_ihre_grenze(self):
        gefunden = anmerken.anmerkungen("".join(f"{'=' * 70}\nERROR: test_{i:04d} (tests.test_x)\n"
                                                for i in range(1000)))
        self.assertTrue(gefunden[-1].startswith("… und 991 weitere Fehler:\nERROR: test_0009 "))
        self.assertTrue(gefunden[-1].endswith("…"))
        self.assertEqual(len(gefunden[-1]), anmerken.ZEICHEN + 1)

    def test_die_zeile_fuer_github(self):
        self.assertEqual(anmerken.zeile("Alle: Tests, 100%", "a\nb 5%\r"),
                         "::error title=Alle%3A Tests%2C 100%25::a%0Ab 5%25%0D")


class TestBefehl(unittest.TestCase):

    def lauf(self, *befehl):
        lauf = subprocess.run([sys.executable, SKRIPT, "T", *befehl], capture_output=True)
        return lauf.returncode, lauf.stdout.decode("utf-8").replace("\r\n", "\n").splitlines()

    def test_was_gelingt_bleibt_wie_es_ist(self):
        self.assertEqual(self.lauf(sys.executable, "-c", "print('gut')"), (0, ["gut"]))

    def test_was_scheitert_endet_mit_seinem_code_und_einer_anmerkung(self):
        code, zeilen = self.lauf(sys.executable, "-c",
                                 "import sys; print('Paket: kaputt.', file=sys.stderr); sys.exit(3)")
        self.assertEqual((code, zeilen), (3, ["Paket: kaputt.", "::error title=T::Paket: kaputt."]))

    def test_ein_befehl_der_nicht_startet(self):
        code, zeilen = self.lauf("gibt-es-nicht-7f3a")
        self.assertEqual(code, 127)
        self.assertEqual(len(zeilen), 1)
        self.assertTrue(zeilen[0].startswith("::error title=T::«gibt-es-nicht-7f3a» startet nicht"))


if __name__ == "__main__":
    unittest.main()
