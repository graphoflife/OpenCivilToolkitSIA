"""
Die Anleitung «Installation» und das LIESMICH, das aus ihr entsteht
(werkzeug/liesmich.py): was die Anleitung zum Abschreiben zeigt, ist, was
das Programm tut, und der Abschnitt jedes Systems wird mit dem für alle
ohne Rest zu Text.
"""

import os
import unittest
from pathlib import Path, PurePosixPath, PureWindowsPath
from unittest import mock

from opencivil.programm import arbeitsstand, einrichtung, paketordner, pfade, starter, system
from tests.skripte import skript

paket = skript("paket")
systempaket = paket.systempaket
liesmich = systempaket.liesmich

HEIM = Path("/home/benutzer")

#: Wohin die Ordner von Windows im Test zeigen -- absolut auf jedem System,
#: das prüft, unter Windows mit Laufwerk; die Anleitung schreibt sie «%APPDATA%\…».
WINDOWS_ORDNER = {variable: str(Path(f"/{variable}").resolve())
                  for variable in ("APPDATA", "LOCALAPPDATA")}


def wie_geschrieben(pfad: Path) -> str:
    """Ein Ordner, wie die Anleitung ihn schreibt: «~/…», unter Windows «%APPDATA%\\…»."""
    for variable, ort in WINDOWS_ORDNER.items():
        if pfad.is_relative_to(ort):
            return "\\".join([f"%{variable}%", *pfad.relative_to(ort).parts])
    return f"~/{pfad.relative_to(HEIM).as_posix()}"


class TestAnleitung(unittest.TestCase):
    """Befehle, Pfade und Dateinamen der Anleitung kommen aus dem Code -- ändert er sie, fällt es hier auf."""

    @classmethod
    def setUpClass(cls):
        cls.anleitung = liesmich.lesen(paket.WURZEL)

    def text(self, abschnitt: str) -> str:
        return "\n".join(zeile for _, zeile in liesmich.abschnitt(self.anleitung, abschnitt))

    def test_die_zeile_fuer_claude_code_ist_die_des_programms(self):
        for art in systempaket.SYSTEME.values():
            ordner = (PureWindowsPath(r"C:\Pfad\zu") if art.welches == system.WINDOWS
                      else PurePosixPath("/Pfad/zu")) / paketordner.OBEN
            with self.subTest(system=art.titel):
                self.assertIn(einrichtung.claude_code_zeile(ordner, art.welches),
                              self.text(art.abschnitt))

    def test_die_dateien_der_freigabe_heissen_wie_beim_packen(self):
        for art in systempaket.SYSTEME.values():
            for name in (art.datei, paketordner.SUMMEN, systempaket.DOPPELKLICK[art.welches],
                         systempaket.MCP[art.welches]):
                with self.subTest(system=art.titel, name=name):
                    self.assertIn(name, self.text(art.abschnitt))

    def test_die_ordner_des_programms_heissen_wie_im_code(self):
        """
        Je System, ohne XDG-Variablen, wie auf einem gewöhnlichen Rechner. Den
        Benutzerordner sagt der Test selbst: unter Windows fragte Python sonst
        USERPROFILE, nicht HOME.
        """
        gemeinsam = self.text(liesmich.GEMEINSAM)
        for art in systempaket.SYSTEME.values():
            with mock.patch.dict(os.environ, WINDOWS_ORDNER, clear=True), \
                    mock.patch.object(Path, "home", return_value=HEIM), \
                    mock.patch.object(system, "welches", return_value=art.welches):
                ordner = {pfade.einstellungen(), pfade.zustand()}
                protokoll = pfade.zustand() / starter.PROTOKOLL
            for pfad in ordner:
                with self.subTest(system=art.titel, ordner=pfad):
                    self.assertIn(wie_geschrieben(pfad), self.text(art.abschnitt))
            with self.subTest(system=art.titel, protokoll=protokoll):
                self.assertIn(wie_geschrieben(protokoll), gemeinsam)
        for name in (f"{pfade.NAME}/{arbeitsstand.DATEINAME}", f"{pfade.NAME}/{starter.BERICHTE}"):
            with self.subTest(name=name):
                self.assertIn(name, gemeinsam)

    def test_jedes_liesmich_wird_text(self):
        for art in systempaket.SYSTEME.values():
            with self.subTest(system=art.titel):
                text = liesmich.als_text(self.anleitung, (art.abschnitt, liesmich.GEMEINSAM),
                                         "Titel", "Schluss")
                self.assertTrue(text.startswith("Titel\n=====\n\n"))
                self.assertTrue(text.endswith("\n\n\nSchluss\n"))
                self.assertIn("\n\n\nStarten\n-------\n\n", text)
                self.assertIn("\n\n\nNeue Fassungen\n--------------\n\n", text)
                self.assertNotIn("\n## ", text)

    def test_der_abschnitt_linux_wird_text(self):
        text = liesmich.als_text(self.anleitung, ("Linux",), "Titel", "Schluss")
        self.assertIn("\n    sha256sum -c SHA256SUMS --ignore-missing\n", text)
        self.assertNotIn("Get-FileHash", text)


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
        "## Für alle",
        "",
        "### Danach",
        "",
        "Für jedes System.",
        "",
    ])

    def test_text_ohne_auszeichnung(self):
        self.assertEqual(liesmich.als_text(self.ANLEITUNG, ("Linux",), "Für Linux", "Ende."),
                         "\n".join([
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

    def test_ein_abschnitt_fuer_alle_kommt_dahinter(self):
        """Ohne seine Überschrift «##»: er beginnt mit «###», wie ein Teil des Abschnitts davor."""
        text = liesmich.als_text(self.ANLEITUNG, ("Linux", "Für alle"), "T", "S")
        self.assertIn("    echo zwei\n\n\nDanach\n------\n\nFür jedes System.\n\n\nS\n", text)
        self.assertNotIn("Nicht mehr.", text)

    def test_ein_abschnitt_dahinter_ohne_ueberschrift_haelt_an(self):
        """Sein erster Absatz stünde sonst unter der letzten Überschrift des Abschnitts davor."""
        with self.assertRaisesRegex(liesmich.LiesmichFehler,
                                    "Zeile 21: der Abschnitt «## Windows» beginnt nicht"):
            liesmich.als_text(self.ANLEITUNG, ("Linux", "Windows"), "T", "S")

    def test_ein_link_ins_notizbuch_haelt_an_und_nennt_die_zeile(self):
        for zeile in ("Mehr unter [[KI-Agenten]].", "Ein [Link](https://example.org).",
                      "Die Formel $a^2$.", "> [!info] Ein Kasten", "#### Zu tief",
                      "Halb `offen."):
            with self.subTest(zeile=zeile):
                anleitung = f"## Linux\n\nGut.\n{zeile}\n"
                with self.assertRaisesRegex(liesmich.LiesmichFehler, "Zeile 4"):
                    liesmich.als_text(anleitung, ("Linux",), "T", "S")

    def test_ohne_abschnitt_oder_mit_offenem_codeblock(self):
        with self.assertRaisesRegex(liesmich.LiesmichFehler, "keinen Abschnitt «## Linux»"):
            liesmich.als_text("## Windows\n\nText.\n", ("Linux",), "T", "S")
        with self.assertRaisesRegex(liesmich.LiesmichFehler, "Codeblock"):
            liesmich.als_text("## Linux\n\n```bash\necho\n", ("Linux",), "T", "S")

    def test_der_paketbau_nennt_den_fehler_als_seinen(self):
        art = systempaket.SYSTEME["linux-x86_64"]
        with mock.patch.object(liesmich, "lesen", return_value="## Linux\n\n[[X]]\n"), \
                self.assertRaisesRegex(paket.PaketFehler, "Installation.md, Zeile 3"):
            systempaket._liesmich(art, paket.WURZEL)


if __name__ == "__main__":
    unittest.main()
