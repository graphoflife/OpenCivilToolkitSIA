"""
Die Anleitung «Installation» und das LIESMICH, das aus ihr entsteht
(werkzeug/liesmich.py): was die Anleitung zum Abschreiben zeigt, ist, was
das Programm tut, und ihr Abschnitt «Linux» wird ohne Rest zu Text.
"""

import os
import unittest
from pathlib import Path, PurePosixPath
from unittest import mock

from opencivil.programm import arbeitsstand, einrichtung, paketordner, pfade, starter, system
from tests.skripte import skript

liesmich = skript("liesmich")
paket = skript("paket")

HEIM = Path("/home/benutzer")


class TestAnleitung(unittest.TestCase):
    """Befehle, Pfade und Dateinamen der Anleitung kommen aus dem Code -- ändert er sie, fällt es hier auf."""

    @classmethod
    def setUpClass(cls):
        cls.anleitung = liesmich.lesen(paket.WURZEL)

    def test_die_zeile_fuer_claude_code_ist_die_des_programms(self):
        self.assertIn(einrichtung.claude_code_zeile(PurePosixPath(f"/Pfad/zu/{paket.OBEN}"),
                                                    system.LINUX), self.anleitung)

    def test_die_dateien_der_freigabe_heissen_wie_beim_packen(self):
        for name in (paket.LINUX, paket.SUMMEN, f"./{paketordner.STARTER}", paketordner.MCP_STARTER):
            with self.subTest(name=name):
                self.assertIn(name, self.anleitung)

    def test_die_ordner_des_programms_heissen_wie_im_code(self):
        """Ohne XDG-Variablen, wie auf einem gewöhnlichen Rechner -- als «~/…», wie die Anleitung schreibt."""
        with mock.patch.dict(os.environ, {"HOME": str(HEIM)}, clear=True):
            ordner = {
                "Einstellungen": pfade.einstellungen(),
                "Zustand": pfade.zustand(),
                "Protokoll": pfade.zustand() / starter.PROTOKOLL,
            }
        for was, pfad in ordner.items():
            with self.subTest(was=was):
                self.assertIn(f"~/{pfad.relative_to(HEIM)}", self.anleitung)
        for name in (f"{pfade.NAME}/{arbeitsstand.DATEINAME}", f"{pfade.NAME}/{starter.BERICHTE}"):
            with self.subTest(name=name):
                self.assertIn(name, self.anleitung)

    def test_der_abschnitt_linux_wird_text(self):
        text = liesmich.als_text(self.anleitung, "Linux", "Titel", "Schluss")
        self.assertTrue(text.startswith("Titel\n=====\n\n"))
        self.assertTrue(text.endswith("\n\n\nSchluss\n"))
        self.assertIn("\n\n\nStarten\n-------\n\n", text)
        self.assertIn("\n    sha256sum -c SHA256SUMS --ignore-missing\n", text)
        self.assertNotIn("## Windows", text)


class TestAlsText(unittest.TestCase):

    ANLEITUNG = "\n".join([
        "Vorweg, nicht im LIESMICH.",
        "",
        "## Linux",
        "",
        "Das **Programm** startet mit `./OpenCivil`, von",
        "<https://example.org/freigaben>.",
        "",
        "### Starten",
        "",
        "1. Erstens",
        "   und weiter.",
        "",
        "```bash",
        "echo eins",
        "",
        "echo zwei",
        "```",
        "",
        "## Windows",
        "",
        "Nicht mehr.",
        "",
    ])

    def test_text_ohne_auszeichnung(self):
        self.assertEqual(liesmich.als_text(self.ANLEITUNG, "Linux", "Für Linux", "Ende."), "\n".join([
            "Für Linux",
            "=========",
            "",
            "Das Programm startet mit «./OpenCivil», von",
            "https://example.org/freigaben.",
            "",
            "",
            "Starten",
            "-------",
            "",
            "1. Erstens",
            "   und weiter.",
            "",
            "    echo eins",
            "",
            "    echo zwei",
            "",
            "",
            "Ende.",
            "",
        ]))

    def test_ein_link_ins_notizbuch_haelt_an_und_nennt_die_zeile(self):
        for zeile in ("Mehr unter [[KI-Agenten]].", "Ein [Link](https://example.org).",
                      "Die Formel $a^2$.", "> [!info] Ein Kasten", "#### Zu tief",
                      "Halb `offen."):
            with self.subTest(zeile=zeile):
                anleitung = f"## Linux\n\nGut.\n{zeile}\n"
                with self.assertRaisesRegex(liesmich.LiesmichFehler, "Zeile 4"):
                    liesmich.als_text(anleitung, "Linux", "T", "S")

    def test_ohne_abschnitt_oder_mit_offenem_codeblock(self):
        with self.assertRaisesRegex(liesmich.LiesmichFehler, "keinen Abschnitt «## Linux»"):
            liesmich.als_text("## Windows\n\nText.\n", "Linux", "T", "S")
        with self.assertRaisesRegex(liesmich.LiesmichFehler, "Codeblock"):
            liesmich.als_text("## Linux\n\n```bash\necho\n", "Linux", "T", "S")

    def test_der_paketbau_nennt_den_fehler_als_seinen(self):
        with mock.patch.object(liesmich, "lesen", return_value="## Linux\n\n[[X]]\n"), \
                mock.patch.object(paket, "liesmich", liesmich):
            with self.assertRaisesRegex(paket.PaketFehler, "Installation.md, Zeile 3"):
                paket._liesmich(paket.WURZEL, "Linux", "3.14.0")


if __name__ == "__main__":
    unittest.main()
