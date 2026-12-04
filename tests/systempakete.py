"""
Was jedes ganze Paket prüft (werkzeug/systempaket.py), gleich für jedes
System. Je System eine Testdatei, damit sie gleichzeitig laufen
(tests/alle.py): test_paket_linux, test_paket_windows, test_paket_mac und
test_paket_mac_intel. Sie holen dieses Modul, nicht seine Klasse: stünde
:class:`PaketTest` selbst in einer Testdatei, liefe er dort ohne System.

Ein Paket braucht das Python im Vorrat (werkzeug/laufzeit.py); fehlt es,
laufen seine Tests nicht -- kein Test lädt etwas. Der Ablauf «Freigabe»
holt auf jedem Rechner von GitHub das Python seines Systems. Gestartet
wird ein Paket nur auf seinem System (systempaket.hier()); auf einem
anderen sagt die Prüfung, dass es dort nicht startet.
"""

import json
import stat
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path, PurePosixPath
from typing import Dict, List, Tuple

from opencivil import fassung
from opencivil.programm import paketordner
from tests.skripte import skript

paket = skript("paket")
inhalt = paket.paketinhalt
systempaket = paket.systempaket
probe = paket.paketprobe
laufzeit = inhalt.laufzeit

OBEN = paketordner.OBEN

#: Ein Eintrag, wie ein Test ihn liest: Rechte, Inhalt und, bei einer Verknüpfung, wohin sie zeigt.
Gelesen = Tuple[int, bytes, str]


def namen(pfad: Path) -> List[str]:
    """Die Namen im Archiv, wie sie dastehen, mit den Ordnern eines Tar."""
    if pfad.name.endswith(".zip"):
        with zipfile.ZipFile(pfad) as archiv:
            return archiv.namelist()
    with tarfile.open(pfad) as archiv:
        return archiv.getnames()


def lesen(pfad: Path) -> Dict[str, Gelesen]:
    """Jede Datei und Verknüpfung im Paket, mit vollem Namen -- ein Zip wie ein Tar."""
    if pfad.name.endswith(".zip"):
        with zipfile.ZipFile(pfad) as archiv:
            gelesen = {}
            for info in archiv.infolist():
                daten, modus = archiv.read(info), info.external_attr >> 16
                gelesen[info.filename] = (stat.S_IMODE(modus), daten,
                                          daten.decode("utf-8") if stat.S_ISLNK(modus) else "")
            return gelesen
    with tarfile.open(pfad) as archiv:
        return {e.name: (e.mode, archiv.extractfile(e).read() if e.isfile() else b"", e.linkname)
                for e in archiv.getmembers() if not e.isdir()}


class PaketTest(unittest.TestCase):
    """Die Tests eines Pakets; die Testdatei seines Systems setzt, was dort anders ist."""

    #: Das Paket, wie in ``systempaket.SYSTEME``.
    SYSTEM = ""
    #: Womit die Zeilen der Starter und des LIESMICH enden.
    ZEILENENDE = b"\n"
    #: Die Rechte dessen, was startet: der Starter und des Python. Unter
    #: Windows zählen sie nicht -- dort bleibt es bei 0644.
    RECHTE_START = 0o755
    #: Womit das Zeichen für das Menü beginnt: SVG, ICO oder ICNS.
    ZEICHEN = b""
    #: Was vom Python bleiben muss, vom Ordner ``python/`` aus.
    BLEIBT: Tuple[str, ...] = ()
    #: Die Verknüpfungen im Paket, vom Ordner :data:`OBEN` aus: ein Zip hat keine.
    VERKNUEPFT: Tuple[str, ...] = ()

    @classmethod
    def setUpClass(cls):
        cls.art = systempaket.SYSTEME[cls.SYSTEM]
        if laufzeit.archiv(cls.SYSTEM) is None:
            raise unittest.SkipTest(f"Das Python für {cls.art.titel} liegt nicht im Vorrat: "
                                    f"'python3 werkzeug/laufzeit.py holen --system {cls.SYSTEM}'.")
        cls._ordner = tempfile.TemporaryDirectory()
        cls.ordner = Path(cls._ordner.name)
        cls.paket = systempaket.packen(cls.art, cls.ordner / "eins")
        cls.eintraege = lesen(cls.paket)

    @classmethod
    def tearDownClass(cls):
        cls._ordner.cleanup()

    def assertZeilen(self, daten: bytes):
        if self.ZEILENENDE == b"\r\n":
            self.assertEqual(daten.count(b"\n"), daten.count(b"\r\n"))
        else:
            self.assertNotIn(b"\r", daten)

    def assertGleicheDateien(self, gefunden: Dict[str, bytes], erwartet: Dict[str, bytes]):
        """Wie ``assertEqual``, nur ohne die Inhalte auszuschreiben: Pyodide allein hat 21 MB."""
        self.assertEqual(sorted(gefunden), sorted(erwartet))
        self.assertEqual([n for n in erwartet if gefunden[n] != erwartet[n]], [])

    def unter(self, ordner: str) -> Dict[str, bytes]:
        """Die Dateien unter ``ordner`` im Paket, von dort aus, mit ihrem Inhalt."""
        vorne = f"{OBEN}/{ordner}/"
        return {n[len(vorne):]: e[1] for n, e in self.eintraege.items() if n.startswith(vorne)}

    def test_byte_fuer_byte_gleich_mit_den_pruefsummen_daneben(self):
        """Wer es aus derselben Marke neu baut, bekommt dieselbe Prüfsumme; sie steht neben der des Programms."""
        ziel = self.ordner / "zwei"
        zip_pfad = inhalt.packen(ziel)
        zweites = systempaket.packen(self.art, ziel)
        self.assertEqual(zweites.read_bytes(), self.paket.read_bytes())
        self.assertEqual((ziel / paketordner.SUMMEN).read_text(encoding="utf-8"), "".join(
            f"{inhalt.pruefsumme(p)}  {p.name}\n" for p in sorted((zip_pfad, zweites),
                                                                  key=lambda p: p.name)))

    def test_alles_in_einem_ordner(self):
        gelesen = namen(self.paket)
        self.assertEqual(gelesen, sorted(gelesen))
        self.assertEqual([n for n in gelesen if n != OBEN and not n.startswith(f"{OBEN}/")], [])

    def test_die_starter_und_was_sie_starten(self):
        for name in systempaket.starter(self.art.welches):
            with self.subTest(starter=name):
                rechte, daten, _ = self.eintraege[f"{OBEN}/{name}"]
                self.assertEqual(rechte, self.RECHTE_START)
                self.assertZeilen(daten)
        python = f"{OBEN}/{paketordner.PYTHON[self.art.welches]}"
        rechte, _, ziel = self.eintraege[python]
        if ziel:
            rechte = self.eintraege[str(PurePosixPath(python).parent / ziel)][0]
        self.assertEqual(rechte, self.RECHTE_START)
        self.assertEqual(sorted(n for n, e in self.eintraege.items() if e[2]),
                         [f"{OBEN}/{v}" for v in self.VERKNUEPFT])

    def test_die_fassung_ist_das_programm_im_zip(self):
        """Was ein Update bringt, ist Byte für Byte die Fassung im ganzen Paket; «aktuell» wählt sie."""
        nummer = paketordner.ordnername(fassung.FASSUNG)
        programm = self.unter(paketordner.PROGRAMM)
        self.assertEqual(programm.pop(paketordner.AKTUELL), f"{nummer}\n".encode())
        self.assertGleicheDateien(programm, {f"{nummer}/{n}": d for n, d in inhalt.programm().items()})

    def test_pyodide_liegt_neben_den_fassungen(self):
        self.assertGleicheDateien(self.unter(paketordner.PYODIDE), inhalt.pyodide())

    def test_was_das_paket_mitbringt_passt_zu_dem_was_die_fassung_braucht(self):
        mitgebracht = json.loads(self.eintraege[f"{OBEN}/{paketordner.MITGEBRACHT}"][1])
        self.assertEqual(mitgebracht, systempaket.mitgebracht(self.art))
        braucht = inhalt.braucht()
        self.assertEqual(mitgebracht["system"], self.SYSTEM)
        self.assertEqual(mitgebracht["pyodide"], braucht["pyodide"])
        self.assertTrue(mitgebracht["python"].startswith(braucht["python"] + "."))

    def test_zeichen_und_liesmich(self):
        """Das LIESMICH ist der Abschnitt des Systems in der Anleitung und nennt sein Python."""
        self.assertTrue(self.eintraege[f"{OBEN}/{paketordner.ZEICHEN[self.art.welches]}"][1]
                        .startswith(self.ZEICHEN))
        daten = self.eintraege[f"{OBEN}/LIESMICH.txt"][1]
        self.assertZeilen(daten)
        text = daten.decode("utf-8").replace("\r\n", "\n")
        self.assertTrue(text.startswith(f"{systempaket.NAME} für {self.art.titel}\n"), text[:80])
        self.assertIn(f"Python {self.art.laufzeit.python}", text)
        self.assertIn(systempaket.DOPPELKLICK[self.art.welches], text)

    def test_vom_python_bleibt_was_das_programm_braucht(self):
        python = self.unter("python")
        self.assertEqual(sorted(n for n in python if n.startswith(systempaket.WEG)), [])
        for bleibt in self.BLEIBT:
            with self.subTest(bleibt=bleibt):
                self.assertIn(bleibt, python)

    def test_ohne_python_im_vorrat_sagt_es_wie_man_es_holt(self):
        with tempfile.TemporaryDirectory() as leer, self.assertRaisesRegex(
                inhalt.PaketFehler, f"laufzeit.py holen --system {self.SYSTEM}"):
            systempaket.packen(self.art, Path(leer) / "ziel", vorrat=Path(leer))

    def test_ausgepackt_startet_es(self):
        """Das Python, der Doppelklick, der Eintrag im Menü und MCP, in einem leeren Benutzerordner."""
        if systempaket.hier() != self.art:
            self.skipTest(f"startet nur auf {self.art.titel}")
        geprueft = probe.pruefen_paket(self.paket)
        self.assertEqual(len(geprueft), 7, geprueft)
        self.assertIn("Das Python im Paket läuft", geprueft[1])
        self.assertIn(f"Das Programm startet mit {systempaket.DOPPELKLICK[self.art.welches]}",
                      geprueft[2])
        self.assertIn("Arbeitsstand in die Dokumente", geprueft[3])
        self.assertIn("Protokoll", geprueft[4])
        self.assertIn("Wie Claude Desktop ihn startet", geprueft[5])
        self.assertIn(systempaket.MCP[self.art.welches], geprueft[6])

    def test_auf_einem_anderen_system_startet_die_pruefung_nicht(self):
        """Statt still nichts zu prüfen, sagt sie, wo das Paket startet."""
        if systempaket.hier() == self.art:
            self.skipTest("hier ist sein System")
        with self.assertRaisesRegex(inhalt.PaketFehler, f"ist für {self.art.titel} und startet nur dort"):
            probe.pruefen_paket(self.paket)
