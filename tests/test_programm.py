"""
Das Programm auf dem eigenen Rechner (opencivil/programm): es läuft einmal je
Benutzer, öffnet sein Fenster und endet, wenn keines mehr offen ist.

Geprüft wird in leeren Ordnern – für den Zustand, die Einstellungen und den
Arbeitsstand –, nie in den echten, und ohne ein Fenster zu öffnen: wo das
Programm eines öffnete, fängt der Test den Aufruf ab.
"""

import json
import os
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

from opencivil.mcp import server as mcp_server
from opencivil.programm import fenster, pfade, starter, system, windows
from opencivil.programm.anwesenheit import Anwesenheit
from opencivil.programm.arbeitsstand import Arbeitsstand
from opencivil.programm.aktualisieren import Aktualisierung
from opencivil.programm.einrichtung import Einrichtung
from opencivil.programm.menue import MENUEDATEI, LinuxMenue
from opencivil.projekt.datei import als_text
from opencivil.projekt.datenfassung import DATENFASSUNG

WURZEL = Path(__file__).resolve().parents[1]

#: Ohne Proxy, wie das Programm selbst fragt.
DIREKT = urllib.request.build_opener(urllib.request.ProxyHandler({}))

#: So lange darf ein Start höchstens brauchen: auf einem langsamen Rechner
#: von GitHub, der neben anderen Tests alle Dateien erst übersetzt, über 30 s.
START_S = 120

#: Wie das System das Programm beenden lässt, etwa beim Abmelden: mit SIGTERM,
#: unter Windows mit Strg+Pause an seine eigene Prozessgruppe.
BEENDEN = getattr(signal, "CTRL_BREAK_EVENT", signal.SIGTERM)
GRUPPE = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {}


def als(welches):
    """Solange gilt das System ``welches`` -- seine Regeln gelten auf jedem Rechner, der prüft."""
    return mock.patch.object(system, "welches", return_value=welches)


def fragen(adresse, rumpf=None, herkunft=None):
    """Status und Antwort einer Anfrage -- mit ``rumpf`` als POST."""
    kopf = {"Origin": herkunft} if herkunft else {}
    daten = None if rumpf is None else json.dumps(rumpf).encode("utf-8")
    try:
        with DIREKT.open(urllib.request.Request(adresse, data=daten, headers=kopf), timeout=5) as a:
            return a.status, json.load(a)
    except urllib.error.HTTPError as fehler:
        return fehler.code, json.load(fehler)


class TestAnwesenheit(unittest.TestCase):
    """Die drei Fristen, mit einer Uhr, die der Test stellt."""

    def setUp(self):
        self.jetzt = 0.0
        self.anwesenheit = Anwesenheit(warten=60, nachlauf=10, stille=300, uhr=lambda: self.jetzt)

    def warten(self, sekunden):
        self.jetzt += sekunden
        return self.anwesenheit.verlassen()

    def test_wartet_auf_die_erste_seite(self):
        self.assertFalse(self.warten(59))
        self.assertTrue(self.warten(1))

    def test_eine_offene_seite_haelt_es(self):
        self.anwesenheit.hier("a")
        for _ in range(5):
            self.assertFalse(self.warten(299))
            self.anwesenheit.hier("a")

    def test_nach_der_letzten_seite_ein_nachlauf(self):
        self.anwesenheit.hier("a")
        self.anwesenheit.hier("b")
        self.anwesenheit.weg("a")
        self.assertFalse(self.warten(100))
        self.anwesenheit.weg("b")
        self.assertFalse(self.warten(9))
        self.assertTrue(self.warten(1))

    def test_ist_die_seite_da_ist_das_warten_um(self):
        """Wer gleich nach dem Start schliesst, wartet nur den Nachlauf -- nicht, bis die Frist um ist."""
        self.anwesenheit.hier("a")
        self.anwesenheit.weg("a")
        self.assertFalse(self.warten(9))
        self.assertTrue(self.warten(1))

    def test_neu_laden(self):
        """Die Seite geht und kommt gleich wieder -- als eine neue."""
        self.anwesenheit.hier("alt")
        self.anwesenheit.weg("alt")
        self.assertFalse(self.warten(2))
        self.anwesenheit.hier("neu")
        self.assertFalse(self.warten(200))

    def test_eine_stumme_seite_gilt_als_zu(self):
        self.anwesenheit.hier("a")
        self.assertFalse(self.warten(299))
        self.assertTrue(self.warten(1))

    def test_ein_neues_fenster_wird_erwartet(self):
        self.assertFalse(self.warten(50))
        self.assertTrue(self.anwesenheit.erwarten())
        self.assertFalse(self.warten(59))
        self.assertTrue(self.warten(1))

    def test_ein_anderes_programm_loest_es_ab(self):
        """Ohne offene Seite tritt es ab, auch in einer Frist; mit einer bleibt es."""
        self.anwesenheit.hier("a")
        self.assertFalse(self.anwesenheit.abtreten())
        self.assertTrue(self.anwesenheit.hier("a"))
        self.anwesenheit.weg("a")
        self.assertTrue(self.anwesenheit.abtreten())
        self.assertTrue(self.anwesenheit.verlassen())
        self.assertFalse(self.anwesenheit.hier("b"))

    def test_zu_ist_zu(self):
        self.assertTrue(self.warten(60))
        self.assertFalse(self.anwesenheit.erwarten())
        self.assertFalse(self.anwesenheit.hier("spaet"))
        self.assertTrue(self.warten(0))


class TestFenster(unittest.TestCase):

    def test_chromium_bekommt_ein_eigenes_fenster(self):
        da = {"chromium": "/usr/bin/chromium", "brave": "/snap/bin/brave"}
        with als(system.LINUX):
            self.assertEqual(fenster.befehl("http://127.0.0.1:8262/web/", da.get),
                             ["/usr/bin/chromium", "--app=http://127.0.0.1:8262/web/"])

    def test_unter_windows_edge_wo_kein_chrome_ist(self):
        edge = str(Path("C:/Programme (x86)") / "Microsoft" / "Edge" / "Application" / "msedge.exe")
        with als(system.WINDOWS), \
                mock.patch.dict(os.environ, {"ProgramFiles(x86)": "C:/Programme (x86)"}):
            self.assertEqual(fenster.befehl("http://127.0.0.1:8262/web/", {edge: edge}.get),
                             [edge, "--app=http://127.0.0.1:8262/web/"])

    def test_auf_dem_mac_ueber_open(self):
        chrome = "/Applications/Google Chrome.app"
        with als(system.MAC):
            self.assertEqual(fenster.befehl("http://127.0.0.1:8262/web/", {chrome: chrome}.get),
                             ["open", "-n", "-a", chrome, "--args",
                              "--app=http://127.0.0.1:8262/web/"])
            self.assertIsNone(fenster.befehl("http://127.0.0.1:8262/web/", {}.get))

    def test_sonst_der_standardbrowser(self):
        self.assertIsNone(fenster.befehl("http://127.0.0.1:8262/web/", {}.get))
        with mock.patch.object(fenster, "befehl", return_value=None), \
                mock.patch("webbrowser.open") as standard:
            fenster.oeffnen("http://127.0.0.1:8262/web/")
        standard.assert_called_once_with("http://127.0.0.1:8262/web/")


class TestPfade(unittest.TestCase):

    def test_die_dokumente_nach_user_dirs(self):
        """Unter Linux: wo xdg-user-dirs die Dokumente hinlegt."""
        with tempfile.TemporaryDirectory() as ordner:
            einstellungen = Path(ordner)
            umgebung = {"XDG_CONFIG_HOME": str(einstellungen)}
            with als(system.LINUX), mock.patch.dict(os.environ, umgebung):
                self.assertEqual(pfade.dokumente(), Path.home() / "Documents/OpenCivil")
                # Absolut auf jedem System, das prüft -- unter Windows mit Laufwerk.
                anderswo = Path("/daten/Schriften").resolve()
                for zeile, ordner_der_dokumente in (
                        ('XDG_DOCUMENTS_DIR="$HOME/Dokumente"', Path.home() / "Dokumente"),
                        (f'XDG_DOCUMENTS_DIR="{anderswo}"', anderswo),
                        # Abgeschaltet: kein eigener Ordner, kein neuer «Documents».
                        ('XDG_DOCUMENTS_DIR="$HOME"', Path.home())):
                    with self.subTest(zeile=zeile):
                        (einstellungen / "user-dirs.dirs").write_text(
                            f'# von xdg-user-dirs-update\nXDG_DESKTOP_DIR="$HOME/Schreibtisch"\n'
                            f'{zeile}\n', encoding="utf-8")
                        self.assertEqual(pfade.dokumente(), ordner_der_dokumente / "OpenCivil")

    def test_xdg(self):
        """Unter Linux nach der Spezifikation von XDG."""
        absolut = str(Path("/zustand").resolve())
        with als(system.LINUX):
            with mock.patch.dict(os.environ, {"XDG_STATE_HOME": absolut}):
                self.assertEqual(pfade.zustand(), Path(absolut) / "OpenCivil")
            # Ein relativer Pfad zählt nicht, wie die Spezifikation es will.
            for wert in ("", "relativ"):
                with self.subTest(wert=wert), mock.patch.dict(os.environ, {"XDG_STATE_HOME": wert}):
                    self.assertEqual(pfade.zustand(), Path.home() / ".local/state/OpenCivil")

    def test_windows_und_mac(self):
        heim = Path("/heim").resolve()
        umgebung = {"APPDATA": str(heim / "Roaming"), "LOCALAPPDATA": str(heim / "Local")}
        with mock.patch.object(Path, "home", return_value=heim), \
                mock.patch.dict(os.environ, umgebung):
            with als(system.WINDOWS), \
                    mock.patch.object(windows, "dokumente", return_value=heim / "OneDrive" / "Dok"):
                self.assertEqual((pfade.zustand(), pfade.einstellungen(), pfade.dokumente()),
                                 (heim / "Local" / "OpenCivil", heim / "Roaming" / "OpenCivil",
                                  heim / "OneDrive" / "Dok" / "OpenCivil"))
            with als(system.MAC):
                mac = heim / "Library" / "Application Support" / "OpenCivil"
                self.assertEqual((pfade.zustand(), pfade.einstellungen(), pfade.dokumente()),
                                 (mac, mac, heim / "Documents" / "OpenCivil"))


class TestSperre(unittest.TestCase):

    def test_nur_einer_haelt_sie(self):
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "neu" / starter.SPERRE
            erste = starter.sperren(pfad)
            self.assertIsNotNone(erste)
            self.assertIsNone(starter.sperren(pfad))
            erste.freigeben()
            with starter.sperren(pfad) as zweite:
                self.assertIsNotNone(zweite)
            # Und wieder frei -- freigegeben, sonst bliebe die Datei offen, und
            # Windows löschte den Ordner nicht.
            with starter.sperren(pfad) as dritte:
                self.assertIsNotNone(dritte)


class TestArbeitsstand(unittest.TestCase):
    """Der Arbeitsstand auf der Platte, ohne Server: was die Seite schickt, und was daraus wird."""

    MAPPE = {"datenfassung": DATENFASSUNG, "projekte": [{"name": "Halle"}]}

    def setUp(self):
        self._ordner = tempfile.TemporaryDirectory()
        self.pfad = Path(self._ordner.name) / "Dokumente" / "OpenCivil" / "Arbeitsstand.json"
        self.arbeitsstand = Arbeitsstand(self.pfad)

    def tearDown(self):
        self._ordner.cleanup()

    def ablegen(self, mappe, nummer, seite="a"):
        antwort = self.arbeitsstand.ablegen({"mappe": mappe, "seite": seite, "nummer": nummer})
        return antwort.status, antwort.daten

    def test_hin_und_zurueck(self):
        self.assertEqual(self.arbeitsstand.lesen().daten, {"roh": None})
        self.assertEqual(self.ablegen(self.MAPPE, 1), (200, {"abgelegt": True}))
        # Eine gewöhnliche Projektdatei, wie «Speichern» sie schreibt -- Byte
        # für Byte, auch unter Windows: dieselbe Datei auf jedem System.
        self.assertEqual(self.pfad.read_bytes(), als_text(self.MAPPE).encode("utf-8"))
        self.assertEqual(self.arbeitsstand.lesen().daten, {"roh": als_text(self.MAPPE)})

    def test_kein_stand_ueberschreibt_einen_spaeteren(self):
        spaeter = {**self.MAPPE, "projekte": [{"name": "Halle 2"}]}
        self.ablegen(spaeter, 2)
        self.assertEqual(self.ablegen(self.MAPPE, 1), (200, {"abgelegt": False}))
        self.assertEqual(self.pfad.read_text(encoding="utf-8"), als_text(spaeter))
        # Eine andere Seite zählt für sich.
        self.assertEqual(self.ablegen(self.MAPPE, 1, seite="b"), (200, {"abgelegt": True}))

    def test_loeschen(self):
        self.ablegen(self.MAPPE, 1)
        self.assertEqual(self.ablegen(None, 2), (200, {"abgelegt": True}))
        self.assertFalse(self.pfad.exists())
        # Was vor dem Löschen geschickt wurde und danach ankommt, bringt ihn nicht zurück.
        self.assertEqual(self.ablegen(self.MAPPE, 1), (200, {"abgelegt": False}))
        self.assertFalse(self.pfad.exists())

    def test_eine_aeltere_datenfassung_bleibt_als_sicherung(self):
        self.pfad.parent.mkdir(parents=True)
        alt = '{"projekte": [{"name": "Halle"}]}'
        self.pfad.write_text(alt, encoding="utf-8")
        self.ablegen(self.MAPPE, 1)
        sicherung = self.pfad.with_name("Arbeitsstand (Datenfassung 0).json")
        self.assertEqual(sicherung.read_text(encoding="utf-8"), alt)

    def test_was_diese_fassung_nicht_oeffnet_bleibt_daneben(self):
        """
        Eine neuere Datenfassung, etwa nach dem Wechsel zurück auf eine frühere
        Fassung, und was sich nicht lesen lässt: es bleibt daneben, und der
        Arbeitsstand nimmt weiter an, was die Seite ablegt.
        """
        neuer = json.dumps({"datenfassung": DATENFASSUNG + 1, "projekte": []})
        for nummer, (inhalt, sicherung) in enumerate((
                (neuer, f"Arbeitsstand (Datenfassung {DATENFASSUNG + 1}).json"),
                ("{nicht fertig", "Arbeitsstand (unlesbar).json"),
                ('{"datenfassung": "zwei"}', "Arbeitsstand (unlesbar) 2.json")), start=1):
            with self.subTest(sicherung=sicherung):
                self.pfad.parent.mkdir(parents=True, exist_ok=True)
                self.pfad.write_text(inhalt, encoding="utf-8")
                self.assertEqual(self.ablegen(self.MAPPE, nummer), (200, {"abgelegt": True}))
                self.assertEqual(self.pfad.with_name(sicherung).read_text(encoding="utf-8"),
                                 inhalt)
                self.assertEqual(self.pfad.read_text(encoding="utf-8"), als_text(self.MAPPE))

    def test_was_nicht_taugt(self):
        for rumpf in ({"seite": "a", "nummer": 1}, {"mappe": [], "seite": "a", "nummer": 1},
                      {"mappe": None, "seite": "a", "nummer": True},
                      {"mappe": None, "seite": "", "nummer": 1}, []):
            with self.subTest(rumpf=rumpf):
                self.assertEqual(self.arbeitsstand.ablegen(rumpf).status, 400)
        self.assertFalse(self.pfad.exists())


class TestProgramm(unittest.TestCase):
    """Das Programm im selben Prozess, mit kurzen Fristen und ohne Fenster."""

    def setUp(self):
        self._ordner = tempfile.TemporaryDirectory()
        self.ordner = Path(self._ordner.name)
        anwesenheit = Anwesenheit(warten=0.5, nachlauf=0.3, stille=60)
        self.programm = starter.Programm(0, anwesenheit, dokumente=self.ordner / "Dokumente",
                                         einstellungsdatei=self.ordner / "einstellungen.json")
        self.arbeitsstand = self.programm.arbeitsstand
        self.adresse = self.programm.adresse
        self.enterContext(mock.patch.object(starter, "TAKT_S", 0.05))
        self.enterContext(mock.patch("builtins.print"))
        self.faden = threading.Thread(
            target=self.programm.betreiben, args=(self.ordner,), kwargs={"mit_fenster": False})
        self.faden.start()
        # Die Seite meldet sich, bevor das Programm vergeblich wartet.
        self.assertEqual(fragen(self.adresse + "programm/hier", {"seite": "a"})[0], 200)

    def tearDown(self):
        try:
            fragen(self.adresse + "programm/weg", {"seite": "a"})
        except OSError:
            pass        # schon zu
        self.faden.join(10)
        self._ordner.cleanup()

    def test_es_endet_mit_der_letzten_seite(self):
        hinweis = self.ordner / starter.ADRESSE
        self.assertEqual(json.loads(hinweis.read_text(encoding="utf-8"))["adresse"], self.adresse)
        self.assertEqual(fragen(self.adresse + "programm/"), (200, self.steckbrief()))
        self.assertEqual(fragen(self.adresse + "programm/weg", {"seite": "a"}), (200, {}))
        self.faden.join(5)
        self.assertFalse(self.faden.is_alive())
        self.assertFalse(hinweis.exists())

    def steckbrief(self):
        return {"programm": starter.NAME, "arbeitsstand": str(self.arbeitsstand.pfad)}

    def test_der_arbeitsstand_ueber_den_server(self):
        mappe = {"datenfassung": DATENFASSUNG, "projekte": []}
        self.assertEqual(fragen(self.adresse + "programm/arbeitsstand"), (200, {"roh": None}))
        self.assertEqual(fragen(self.adresse + "programm/arbeitsstand",
                                {"mappe": mappe, "seite": "a", "nummer": 1}),
                         (200, {"abgelegt": True}))
        self.assertEqual(fragen(self.adresse + "programm/arbeitsstand"),
                         (200, {"roh": als_text(mappe)}))

    def test_die_seite_waehlt_die_sprache_auch_fuer_claude(self):
        einstellungen = self.ordner / "einstellungen.json"
        einstellungen.write_text('{"anderes": 1}', encoding="utf-8")
        self.assertEqual(fragen(self.adresse + "programm/sprache", {"sprache": "fr"}),
                         (200, {"sprache": "fr"}))
        self.assertEqual(json.loads(einstellungen.read_text(encoding="utf-8")),
                         {"anderes": 1, "sprache": "fr"})
        with mock.patch.object(pfade, "einstellungen", return_value=self.ordner):
            self.assertEqual(mcp_server.eingestellte_sprache(), "fr")
        for rumpf in ({"sprache": "xx"}, {"sprache": "tlh"}, {}, []):
            with self.subTest(rumpf=rumpf):
                self.assertEqual(fragen(self.adresse + "programm/sprache", rumpf)[0], 400)
        self.assertEqual(json.loads(einstellungen.read_text(encoding="utf-8"))["sprache"], "fr")

    def test_aus_dem_quellcode_richtet_es_nichts_ein_und_holt_nichts(self):
        self.assertIsNone(self.programm.einrichtung)
        self.assertIsNone(self.programm.aktualisierung)
        for art, tat, rumpf in ((Einrichtung, "ins_menue", {"an": True}),
                                (Aktualisierung, "pruefen", {})):
            with self.subTest(art=art.WEG):
                self.assertEqual(fragen(self.adresse + f"programm/{art.WEG}"),
                                 (200, {"paket": None, "satz": art.OHNE_PAKET}))
                self.assertEqual(fragen(self.adresse + f"programm/{art.WEG}/{tat}", rumpf)[0], 404)

    def test_was_nicht_taugt(self):
        status, antwort = fragen(self.adresse + "programm/hier", {"seite": ""})
        self.assertEqual((status, antwort["fehler"]), (400, "Welche Seite? Im Rumpf fehlt «seite»."))
        # Eine andere Webseite kommt nicht heran.
        status, _ = fragen(self.adresse + "programm/fenster", {}, herkunft="http://boese.example")
        self.assertEqual(status, 403)

    def test_ein_neues_fenster(self):
        with mock.patch.object(fenster, "oeffnen") as oeffnen:
            self.assertEqual(fragen(self.adresse + "programm/fenster", {}),
                             (200, self.steckbrief()))
        oeffnen.assert_called_once_with(self.adresse + "web/")
        fragen(self.adresse + "programm/weg", {"seite": "a"})
        # Es wartet auf die Seite des neuen Fensters -- bis die Frist um ist.
        self.faden.join(0.3)
        self.assertTrue(self.faden.is_alive())
        self.faden.join(5)
        self.assertFalse(self.faden.is_alive())


    def test_ein_anderes_programm_klopft_an(self):
        """
        Eine neue Fassung startet: ist ein Fenster offen, bekommt sie eines
        von diesem Programm; sonst endet es, und sie übernimmt.
        """
        with mock.patch.object(fenster, "oeffnen") as oeffnen:
            self.assertEqual(fragen(self.adresse + "programm/fenster", {"code": "/anderswo"}),
                             (200, self.steckbrief()))
            oeffnen.assert_called_once_with(self.adresse + "web/")
            fragen(self.adresse + "programm/weg", {"seite": "a"})
            self.assertEqual(fragen(self.adresse + "programm/fenster", {"code": "/anderswo"})[0], 503)
        self.faden.join(5)
        self.assertFalse(self.faden.is_alive())


class TestEinrichtung(unittest.TestCase):
    """Aus einem Paket: die Einrichtung über den Server, und beim Start zieht es nach."""

    def test_ein_umgezogenes_paket(self):
        ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        for name in ("alt", "neu"):
            (ordner / name / "programm").mkdir(parents=True)
        einrichtung = Einrichtung(ordner / "neu", menue=LinuxMenue(ordner / "applications" / MENUEDATEI),
                                  claude=ordner / "Claude" / "claude_desktop_config.json",
                                  einstellungen=ordner / "OpenCivil" / "einstellungen.json")
        # Eingetragen hat es das Paket in «alt»; das liegt nicht mehr dort.
        Einrichtung(ordner / "alt", einrichtung.menue, einrichtung.claude,
                    einrichtung.einstellungen).ins_menue(True)
        programm = starter.Programm(0, Anwesenheit(warten=5, nachlauf=0.3, stille=60),
                                    dokumente=ordner / "Dokumente", einrichtung=einrichtung)
        satz = (f"Der Eintrag im Menü der Programme zeigt jetzt hierher; das Programm lag "
                f"vorher in {ordner / 'alt'}.")
        self.enterContext(mock.patch.object(starter, "TAKT_S", 0.05))
        gemeldet = self.enterContext(mock.patch("builtins.print"))
        faden = threading.Thread(target=programm.betreiben, args=(ordner,),
                                 kwargs={"mit_fenster": False})
        faden.start()
        # Eine Seite ist da, bis der Test sie gehen lässt: so endet das Programm
        # nicht zwischen zwei Fragen, auch auf einem langsamen Rechner.
        self.assertEqual(fragen(programm.adresse + "programm/hier", {"seite": "a"})[0], 200)
        try:
            status, stand = fragen(programm.adresse + "programm/einrichtung")
            self.assertEqual((status, stand["paket"], stand["nachgezogen"]),
                             (200, str(ordner / "neu"), [satz]))
            self.assertTrue(stand["eintraege"][0]["an"])
            status, stand = fragen(programm.adresse + "programm/einrichtung/ins_menue",
                                   {"an": False})
            self.assertEqual((status, stand["eintraege"][0]["tat"], stand["eintraege"][0]["an"]),
                             (200, "ins_menue", False))
            self.assertFalse(einrichtung.menue.datei.exists())
        finally:
            fragen(programm.adresse + "programm/weg", {"seite": "a"})
            faden.join(10)
        self.assertIn(mock.call(satz, flush=True), gemeldet.call_args_list)


class TestEndet(unittest.TestCase):

    def test_was_endet_nimmt_nichts_mehr_an(self):
        """Nach dem Ja von «verlassen» bekommt jede Seite und jedes Fenster ein Nein."""
        ordner = self.enterContext(tempfile.TemporaryDirectory())
        programm = starter.Programm(0, Anwesenheit(warten=0), dokumente=Path(ordner))
        self.addCleanup(programm.server.server_close)
        self.assertTrue(programm.anwesenheit.verlassen())
        with mock.patch.object(fenster, "oeffnen") as oeffnen:
            self.assertEqual(programm.neues_fenster().status, 503)
        oeffnen.assert_not_called()
        self.assertEqual(programm.hier({"seite": "a"}).status, 503)


class TestStarter(unittest.TestCase):
    """``python3 -m opencivil.programm``, wie aus dem Menü -- nur ohne Fenster."""

    def setUp(self):
        self._ordner = tempfile.TemporaryDirectory()
        heim = Path(self._ordner.name)
        self.umgebung = {**os.environ, "HOME": str(heim), "USERPROFILE": str(heim),
                         "XDG_STATE_HOME": str(heim / "zustand"), "LOCALAPPDATA": str(heim / "zustand"),
                         "XDG_CONFIG_HOME": str(heim / "einstellungen"),
                         "APPDATA": str(heim / "einstellungen"),
                         "XDG_DATA_HOME": str(heim / "daten")}
        # Wo es auf diesem System seinen Zustand hat -- auf dem Mac unter ~/Library.
        with mock.patch.dict(os.environ, self.umgebung):
            self.hinweis = pfade.zustand() / starter.ADRESSE
        self.assertTrue(self.hinweis.is_relative_to(heim))
        self.laufende = []

    def tearDown(self):
        for prozess in self.laufende:
            if prozess.poll() is None:
                prozess.kill()
            prozess.wait(10)
            prozess.stdout.close()
        self._ordner.cleanup()

    def starten(self, *mehr):
        prozess = subprocess.Popen(
            [sys.executable, "-m", "opencivil.programm", "--kein-fenster", "--port", "0", *mehr],
            cwd=WURZEL, env=self.umgebung, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding="utf-8", **GRUPPE)
        self.laufende.append(prozess)
        return prozess

    def test_einmal_je_benutzer(self):
        erster = self.starten()
        zeile = erster.stdout.readline()
        self.assertIn("Oberfläche läuft auf http://127.0.0.1:", zeile)
        adresse = zeile.split()[-1]

        zweiter = self.starten()
        ausgabe, _ = zweiter.communicate(timeout=30)
        self.assertEqual((zweiter.returncode, ausgabe),
                         (0, f"{starter.NAME} läuft schon auf {adresse}\n"))

        # Wie beim Abmelden vom Rechner: es räumt auf.
        erster.send_signal(BEENDEN)
        self.assertEqual(erster.wait(10), 0)
        self.assertFalse(self.hinweis.exists())

        # Danach ist der nächste wieder der erste.
        dritter = self.starten()
        self.assertIn("Oberfläche läuft auf", dritter.stdout.readline())
        dritter.send_signal(BEENDEN)
        self.assertEqual(dritter.wait(10), 0)

    def test_eine_neue_fassung_loest_es_ab(self):
        """Klopft ein Programm aus einem anderen Ordner an, endet das laufende ohne Fenster."""
        erster = self.starten()
        self.assertIn("Oberfläche läuft auf", erster.stdout.readline())
        with mock.patch.object(starter, "CODE", Path("/anderswo")):
            self.assertIsNone(starter.anklopfen(self.hinweis.parent))
        self.assertEqual(erster.wait(10), 0)
        # Daneben steht die Anfrage, die es abwies -- davor oder danach: der
        # Server schreibt sie in einem eigenen Faden.
        self.assertIn("Kein Fenster mehr offen – beendet.\n", erster.stdout.read())

    def test_mit_protokoll(self):
        """
        Wie aus dem Menü: was es meldet, kommt in die Datei, nicht ins
        Terminal. Ist sie zu gross geworden, beginnt sie leer.
        """
        protokoll = self.hinweis.with_name(starter.PROTOKOLL)
        protokoll.parent.mkdir(parents=True)
        protokoll.write_bytes(b"x" * (starter.PROTOKOLL_BYTES + 1))
        prozess = self.starten("--protokoll")
        frist = time.monotonic() + START_S
        while "Oberfläche läuft auf" not in (geschrieben := (protokoll.read_text(encoding="utf-8")
                                                             if protokoll.exists() else "")):
            self.assertLess(time.monotonic(), frist,
                            f"Das Programm meldet sich nicht. Im Protokoll steht:\n{geschrieben[-2000:]}")
            self.assertIsNone(prozess.poll())
            time.sleep(0.1)
        prozess.send_signal(BEENDEN)
        self.assertEqual(prozess.wait(10), 0)
        self.assertEqual(prozess.stdout.read(), "")
        # Je Zeile ein Zeilenende -- unter Windows \r\n, nie \r\r\n.
        self.assertNotIn(b"\r\r", protokoll.read_bytes())
        zeilen = protokoll.read_text(encoding="utf-8").splitlines()
        self.assertRegex(zeilen[0], rf"^\d{{4}}-\d\d-\d\d \d\d:\d\d:\d\d – {starter.NAME} "
                                    rf"startet, Prozess {prozess.pid}$")
        self.assertEqual(zeilen[-1], "Beendet.")


if __name__ == "__main__":
    unittest.main()
