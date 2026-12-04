"""
Das Python, das mit der App kommt (werkzeug/laufzeit.py): die erlaubte Datei
steht fest, geladen wird nur, was die Prüfsumme trifft, und ausgepackt wird
nur in den Zielordner. Kein Test lädt aus dem Netz: geladen wird von einer
Datei im Testordner, über eine Adresse «file://».
"""

import hashlib
import io
import re
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.skripte import skript

laufzeit = skript("laufzeit")


def archiv_mit(dateien):
    """Ein tar.gz mit ``dateien`` (Name -> Inhalt), als Bytes."""
    puffer = io.BytesIO()
    with tarfile.open(fileobj=puffer, mode="w:gz") as tar:
        for name, inhalt in dateien.items():
            info = tarfile.TarInfo(name)
            info.size = len(inhalt)
            info.mode = 0o755
            tar.addfile(info, io.BytesIO(inhalt))
    return puffer.getvalue()


class TestErlaubt(unittest.TestCase):

    def test_die_erlaubte_datei_steht_fest(self):
        """
        Adresse, Name und Prüfsumme passen zueinander; geladen wird nur bei
        Astral und, für Windows, bei python.org -- je System genau die Datei,
        die der Benutzer erlaubt hat.
        """
        quellen = {
            laufzeit.PBS: ("https://github.com/astral-sh/python-build-standalone/releases/download/",
                           "cpython-{}+"),
            laufzeit.PYTHON_ORG: ("https://www.python.org/ftp/python/", "python-{}-embed-"),
        }
        self.assertEqual(sorted(laufzeit.LAUFZEITEN),
                         ["linux-x86_64", "mac-arm64", "mac-x86_64", "windows-x86_64"])
        for system, eintrag in laufzeit.LAUFZEITEN.items():
            with self.subTest(system=system):
                adresse, name = quellen[eintrag.herkunft]
                self.assertRegex(eintrag.sha256, r"^[0-9a-f]{64}$")
                self.assertTrue(eintrag.adresse.startswith(adresse))
                self.assertTrue(eintrag.adresse.endswith(eintrag.datei.replace("+", "%2B")))
                self.assertIn(name.format(eintrag.python), eintrag.datei)
                self.assertRegex(eintrag.python, r"^3\.14\.\d+$")
        self.assertEqual(laufzeit.LAUFZEITEN["windows-x86_64"].herkunft, laufzeit.PYTHON_ORG)

    def test_ein_unbekanntes_system(self):
        with self.assertRaisesRegex(laufzeit.LaufzeitFehler, "Für «amiga» ist kein Python"):
            laufzeit.laufzeit("amiga")


class TestHolen(unittest.TestCase):

    def setUp(self):
        self._ordner = tempfile.TemporaryDirectory()
        self.ordner = Path(self._ordner.name)
        self.vorrat = self.ordner / "vorrat"
        self.inhalt = archiv_mit({"python/bin/python3": b"#!/bin/sh\n"})
        self.quelle = self.ordner / "quelle.tar.gz"
        self.quelle.write_bytes(self.inhalt)

    def tearDown(self):
        self._ordner.cleanup()

    def eintrag(self, sha256=None):
        return laufzeit.Laufzeit(python="3.14.0", datei="probe.tar.gz",
                                 adresse=self.quelle.as_uri(), groesse_mb=0.0,
                                 sha256=sha256 or hashlib.sha256(self.inhalt).hexdigest())

    def test_geladen_wird_einmal(self):
        with mock.patch.dict(laufzeit.LAUFZEITEN, {"probe": self.eintrag()}):
            self.assertIsNone(laufzeit.archiv("probe", self.vorrat))
            pfad = laufzeit.holen("probe", self.vorrat)
            self.assertEqual(pfad.read_bytes(), self.inhalt)
            self.quelle.unlink()
            self.assertEqual(laufzeit.holen("probe", self.vorrat), pfad)
        self.assertEqual(sorted(p.name for p in self.vorrat.iterdir()), ["probe.tar.gz"])

    def test_eine_falsche_pruefsumme_wird_nicht_benutzt(self):
        with mock.patch.dict(laufzeit.LAUFZEITEN, {"probe": self.eintrag("0" * 64)}), \
                self.assertRaisesRegex(laufzeit.LaufzeitFehler, "nicht benutzt"):
            laufzeit.holen("probe", self.vorrat)
        self.assertEqual(list(self.vorrat.iterdir()), [])

    def test_ein_veraendertes_archiv_im_vorrat_geht_weg(self):
        with mock.patch.dict(laufzeit.LAUFZEITEN, {"probe": self.eintrag()}):
            pfad = laufzeit.holen("probe", self.vorrat)
            pfad.write_bytes(b"anders")
            with self.assertRaisesRegex(laufzeit.LaufzeitFehler, "ist gelöscht"):
                laufzeit.archiv("probe", self.vorrat)
            self.assertFalse(pfad.exists())

    def test_was_sich_nicht_laden_laesst(self):
        with mock.patch.dict(laufzeit.LAUFZEITEN, {"probe": self.eintrag()}):
            self.quelle.unlink()
            with self.assertRaisesRegex(laufzeit.LaufzeitFehler, "liess sich nicht laden"):
                laufzeit.holen("probe", self.vorrat)
        self.assertEqual(list(self.vorrat.iterdir()), [])


class TestAuspacken(unittest.TestCase):

    def auspacken(self, dateien):
        with tempfile.TemporaryDirectory() as ordner:
            archiv = Path(ordner) / "a.tar.gz"
            archiv.write_bytes(archiv_mit(dateien))
            ziel = Path(ordner) / "ziel"
            python = laufzeit.auspacken(archiv, ziel)
            return python.relative_to(ziel).as_posix(), sorted(
                p.relative_to(ziel).as_posix() for p in ziel.rglob("*") if p.is_file())

    def test_python_kommt_in_seinen_ordner(self):
        ordner, dateien = self.auspacken({"python/bin/python3": b"x", "python/lib/a.py": b"y"})
        self.assertEqual(ordner, "python")
        self.assertEqual(dateien, ["python/bin/python3", "python/lib/a.py"])

    def test_nichts_ausserhalb_des_ziels(self):
        with self.assertRaisesRegex(laufzeit.LaufzeitFehler, "lässt sich nicht auspacken"):
            self.auspacken({"python/bin/python3": b"x", "../draussen": b"y"})

    def test_ohne_python_darin(self):
        with self.assertRaisesRegex(laufzeit.LaufzeitFehler, re.escape("kein python/bin/python3")):
            self.auspacken({"etwas/anderes": b"x"})


if __name__ == "__main__":
    unittest.main()
