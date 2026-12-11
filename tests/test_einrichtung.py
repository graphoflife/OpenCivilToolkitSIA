"""
Das Programm im Menü und in Claude Desktop (opencivil/programm/einrichtung.py
und menue.py), für Linux, Windows und macOS.

Geprüft wird nur in leeren Ordnern: nie im echten Menü, nie in den echten
Einstellungen von Claude. Das Paket liegt dafür an einem Ort mit allem, was
ein Pfad haben kann und eine Zeile im Menü zerbräche (:data:`SELTSAM`). Die
Verknüpfung im Startmenü von Windows schreibt hier ein Ersatz; die echte
prüfen die Rechner von GitHub.
"""

import json
import os
import plistlib
import re
import shlex
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from opencivil.programm import NAME, einstellungen, menue, system, windows
from opencivil.programm.einrichtung import (
    ZUGANG, Einrichtung, claude_code_zeile, claude_datei, zugang_fuer,
)
from opencivil.programm.menue import MENUEDATEI, LinuxMenue, MacMenue, WindowsMenue
from opencivil.programm.paketordner import (
    MCP_STARTER, PROGRAMM, PYTHON, PYTHON_OHNE_KONSOLE, START, STARTER, ZEICHEN,
)

WURZEL = Path(__file__).resolve().parents[1]


def tat(einrichtung, name, **rumpf):
    """
    Die Tat ``name`` über ihren Weg, wie die Seite sie tut
    (opencivil/programm/einstellungen.py).
    """
    wege = einstellungen.wege(Einrichtung, einrichtung)
    return wege[("POST", f"/programm/einrichtung/{name}")](rumpf)


def eintrag(stand, name):
    """Der Eintrag des Stands, den die Tat ``name`` umschaltet."""
    return next(e for e in stand["eintraege"] if e["tat"] == name)

#: Der Ort des Pakets: Leerzeichen, Anführungszeichen, «$», «`», «%» und ein
#: Rückstrich -- unter Windows, wo kein Name «"» oder «\» haben kann, dafür
#: «&», «^», «!», «%» und Klammern, die eine Zeile für cmd zerbrächen.
SELTSAM = ("Mein Werk & Co ^x! %USERPROFILE% (100%) ä" if os.name == "nt"
           else 'Mein "Werk" $HOME `x` 100% a\\b')


def wert_lesen(wert):
    """Ein Wert der Art «string» einer .desktop-Datei, wie ein Menü ihn liest."""
    escapes = {"s": " ", "n": "\n", "t": "\t", "r": "\r", "\\": "\\"}
    return re.sub(r"\\(.)", lambda t: escapes[t.group(1)], wert)


def argumente(befehl):
    """
    Die Argumente einer Zeile «Exec», wie die Spezifikation sie trennt: an
    Leerzeichen, ausser in Anführungszeichen; darin steht vor «"», «`», «$»
    und dem Rückstrich ein Rückstrich. (``shlex`` kennt «$» und «`» nicht.)
    """
    teile, teil, i = [], None, 0
    while i < len(befehl):
        if befehl[i] == '"':
            teil, i = teil or "", i + 1
            while befehl[i] != '"':
                if befehl[i] == "\\" and befehl[i + 1] in '"`$\\':
                    i += 1
                teil, i = teil + befehl[i], i + 1
        elif befehl[i] == " ":
            if teil is not None:
                teile.append(teil)
            teil = None
        else:
            teil = (teil or "") + befehl[i]
        i += 1
    return teile + ([teil] if teil is not None else [])


def zeile(text, schluessel):
    return re.search(rf"^{schluessel}=(.*)$", text, re.MULTILINE).group(1)


def paket_anlegen(ordner):
    """Ein Paket, wie werkzeug/paket.py es auspackt: start.py, die Starter und daneben eine Fassung des Programms."""
    (ordner / PROGRAMM / "1.0" / "opencivil").mkdir(parents=True)
    (ordner / START).write_text("", encoding="utf-8")
    for name in (STARTER, MCP_STARTER):
        (ordner / name).write_text("#!/bin/sh\n", encoding="utf-8")
        (ordner / name).chmod(0o755)
    return ordner


class Verknuepfungen:
    """Ersatz für die Verknüpfungen von Windows: was geschrieben ist, je Datei."""

    def __init__(self):
        self.da = {}

    def schreiben(self, datei, ziel, argumente, ordner, zeichen, beschreibung):
        datei.parent.mkdir(parents=True, exist_ok=True)
        datei.write_bytes(b"lnk")
        self.da[datei] = (ziel, argumente, ordner, zeichen, beschreibung)

    def lesen(self, datei):
        return self.da[datei][:2] if datei.is_file() and datei in self.da else None


class EinrichtungTest(unittest.TestCase):
    """Ein Paket an einem seltsamen Ort, ein leeres Menü, Claude Desktop ohne Einstellungen."""

    def setUp(self):
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.paket = paket_anlegen(self.ordner / SELTSAM / "OpenCivil")
        self.claude = self.ordner / "config" / "Claude" / "claude_desktop_config.json"
        self.claude.parent.mkdir(parents=True)
        self.einrichtung = self.neu(self.paket)

    def neu(self, paket):
        return Einrichtung(paket, menue=LinuxMenue(self.ordner / "applications" / MENUEDATEI),
                           claude=self.claude,
                           einstellungen=self.ordner / "config" / "OpenCivil" / "einstellungen.json")

    def tun(self, name, status=200, **rumpf):
        antwort = tat(self.einrichtung, name, **rumpf)
        self.assertEqual(antwort.status, status, antwort.daten)
        return antwort.daten


class TestMenue(EinrichtungTest):

    def test_eintragen_und_austragen(self):
        datei = self.einrichtung.menue.datei
        self.assertEqual(eintrag(self.einrichtung.stand(), "ins_menue"),
                         {"tat": "ins_menue", "an": False, "geht": True, "falsch": False,
                          "satz": "Nicht im Menü der Programme.",
                          "titel": "Im Menü der Programme",
                          "wahl": "Das Programm im Menü der Programme eintragen"})
        daten = self.tun("ins_menue", an=True)
        self.assertEqual(daten["meldung"], f"Eingetragen in {datei}.")
        self.assertEqual(eintrag(daten, "ins_menue")["satz"],
                         f"«{NAME}» steht im Menü der Programme.")
        self.assertTrue(eintrag(daten, "ins_menue")["an"])
        self.assertTrue(datei.is_file())

        daten = self.tun("ins_menue", an=False)
        self.assertEqual(daten["meldung"], f"Ausgetragen: {datei} ist gelöscht.")
        self.assertFalse(eintrag(daten, "ins_menue")["an"])
        self.assertFalse(datei.exists())

    def test_der_eintrag_startet_das_paket_wie_es_liegt(self):
        """Wie ein Menü die Zeilen liest: erst die Escapes, dann «%%», dann die Anführungszeichen."""
        self.tun("ins_menue", an=True)
        text = self.einrichtung.menue.datei.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("[Desktop Entry]\nType=Application\n"))
        self.assertEqual(zeile(text, "Name"), NAME)
        befehl = wert_lesen(zeile(text, "Exec")).replace("%%", "%")
        self.assertEqual(argumente(befehl), [str(self.paket / STARTER), "--protokoll"])
        self.assertEqual(wert_lesen(zeile(text, "TryExec")), str(self.paket / STARTER))
        self.assertEqual(wert_lesen(zeile(text, "Icon")), str(self.paket / ZEICHEN["linux"]))

    def test_den_eintrag_eines_anderen_pakets_traegt_es_nicht_aus(self):
        anderes = paket_anlegen(self.ordner / "anderes" / "OpenCivil")
        tat(self.neu(anderes), "ins_menue", an=True)
        vorher = self.einrichtung.menue.datei.read_bytes()
        stand = eintrag(self.einrichtung.stand(), "ins_menue")
        self.assertFalse(stand["an"])
        self.assertEqual(stand["satz"], f"Im Menü der Programme steht das Programm aus {anderes}; «ja» "
                                        f"lässt den Eintrag hierher zeigen.")
        self.assertEqual(self.tun("ins_menue", an=False)["meldung"],
                         "Im Menü der Programme steht dieses Programm nicht – der Eintrag bleibt, "
                         "wie er ist.")
        self.assertEqual(self.einrichtung.menue.datei.read_bytes(), vorher)
        # «ja» lässt ihn hierher zeigen.
        self.assertTrue(eintrag(self.tun("ins_menue", an=True), "ins_menue")["an"])


class TestClaude(EinrichtungTest):

    def schreiben(self, daten, rechte=0o600):
        self.claude.write_text(json.dumps(daten), encoding="utf-8")
        self.claude.chmod(rechte)
        return self.claude.read_bytes()

    def gelesen(self):
        return json.loads(self.claude.read_text(encoding="utf-8"))

    def sicherungen(self):
        return sorted(p.name for p in self.claude.parent.iterdir() if p != self.claude)

    def test_ohne_claude_desktop(self):
        self.claude.parent.rmdir()
        self.assertEqual(eintrag(self.einrichtung.stand(), "in_claude"),
                         {"tat": "in_claude", "an": False, "geht": False, "falsch": False,
                          "satz": "Claude Desktop ist auf diesem Rechner nicht eingerichtet.",
                          "titel": "Mit Claude Desktop",
                          "wahl": "Claude Desktop mit dem Programm rechnen lassen, über MCP"})
        daten = self.tun("in_claude", 409, an=True)
        self.assertEqual(daten["fehler"], "Claude Desktop ist auf diesem Rechner nicht eingerichtet.")
        self.assertFalse(self.claude.parent.exists())

    def test_in_neue_einstellungen(self):
        self.assertEqual(eintrag(self.einrichtung.stand(), "in_claude")["satz"],
                         "Claude Desktop kennt das Programm nicht.")
        daten = self.tun("in_claude", an=True)
        self.assertEqual(daten["meldung"],
                         "Eingetragen. Claude Desktop ganz beenden und neu starten, damit es gilt.")
        self.assertTrue(eintrag(daten, "in_claude")["an"])
        self.assertEqual(self.gelesen(),
                         {"mcpServers": {ZUGANG: {"command": str(self.paket / MCP_STARTER)}}})
        self.assertEqual(self.sicherungen(), [])

    def test_alles_andere_bleibt_und_die_alte_datei_daneben(self):
        andere = {"globalShortcut": "Ctrl+Space",
                  "mcpServers": {"dateien": {"command": "npx", "args": ["-y", "server"],
                                             "env": {"SCHLUESSEL": "geheim"}}}}
        vorher = self.schreiben(andere)
        daten = self.tun("in_claude", an=True)
        self.assertEqual(daten["meldung"],
                         "Eingetragen. Die Einstellungen von vorher liegen in «claude_desktop_config "
                         "(vor OpenCivil).json». Claude Desktop ganz beenden und neu starten, damit "
                         "es gilt.")
        erwartet = {**andere, "mcpServers": {**andere["mcpServers"],
                                             ZUGANG: {"command": str(self.paket / MCP_STARTER)}}}
        self.assertEqual(self.gelesen(), erwartet)
        self.assertEqual(list(self.gelesen()), ["globalShortcut", "mcpServers"])
        sicherung = self.claude.with_name("claude_desktop_config (vor OpenCivil).json")
        self.assertEqual(sicherung.read_bytes(), vorher)
        # Was nur der Besitzer lesen durfte -- hier ein Schlüssel --, bleibt so.
        # (Windows kennt diese Rechte nicht.)
        for datei in (self.claude, sicherung) if os.name != "nt" else ():
            self.assertEqual(stat.S_IMODE(datei.stat().st_mode), 0o600)

        # Austragen nimmt nur den eigenen Zugang; die Sicherung davor kommt daneben.
        daten = self.tun("in_claude", an=False)
        self.assertTrue(daten["meldung"].startswith("Ausgetragen. Die Einstellungen von vorher "
                                                    "liegen in «claude_desktop_config (vor "
                                                    "OpenCivil) 2.json»."))
        self.assertEqual(self.gelesen(), andere)
        # Hin und her: gleiche Sicherungen kommen nicht doppelt.
        self.tun("in_claude", an=True)
        self.tun("in_claude", an=False)
        anzahl = len(self.sicherungen())
        self.tun("in_claude", an=True)
        self.tun("in_claude", an=False)
        self.assertEqual(len(self.sicherungen()), anzahl)

    def test_einen_fremden_zugang_traegt_es_nicht_aus(self):
        """Etwa der aus dem Repo, mit python3 -m opencivil.mcp."""
        fremd = {"mcpServers": {ZUGANG: {"command": "python3", "args": ["-m", "opencivil.mcp"]}}}
        vorher = self.schreiben(fremd)
        stand = eintrag(self.einrichtung.stand(), "in_claude")
        self.assertFalse(stand["an"])
        self.assertEqual(stand["satz"], f"In Claude Desktop heisst schon ein Zugang «{ZUGANG}»: "
                                        f"python3 -m opencivil.mcp. «ja» lässt ihn hierher zeigen.")
        self.assertEqual(self.tun("in_claude", an=False)["meldung"],
                         "Claude Desktop kennt dieses Programm nicht – die Einstellungen bleiben, "
                         "wie sie sind.")
        self.assertEqual(self.claude.read_bytes(), vorher)
        self.assertEqual(self.sicherungen(), [])

    def test_was_es_nicht_lesen_kann_aendert_es_nicht(self):
        for inhalt in ("{nicht fertig", "[]", '{"mcpServers": []}', "\udcff"):
            with self.subTest(inhalt=inhalt):
                self.claude.write_bytes(inhalt.encode("utf-8", "surrogateescape"))
                vorher = self.claude.read_bytes()
                stand = eintrag(self.einrichtung.stand(), "in_claude")
                satz = (f"In {self.claude} steht nicht, was Claude Desktop dort erwartet – das "
                        f"Programm ändert die Datei nicht.")
                self.assertEqual({k: stand[k] for k in ("an", "geht", "falsch", "satz")},
                                 {"an": False, "geht": False, "falsch": True, "satz": satz})
                self.assertEqual(self.tun("in_claude", 409, an=True)["fehler"], satz)
                self.assertEqual(self.claude.read_bytes(), vorher)
                self.assertEqual(self.sicherungen(), [])


class TestNachziehen(EinrichtungTest):
    """Das Paket ist umgezogen: seine Einträge zeigen ins Leere."""

    def setUp(self):
        super().setUp()
        self.alt = paket_anlegen(self.ordner / "Downloads" / "OpenCivil")
        alte = self.neu(self.alt)
        tat(alte, "ins_menue", an=True)
        tat(alte, "in_claude", an=True)
        # Was der Benutzer selbst dazugeschrieben hat.
        daten = json.loads(self.claude.read_text(encoding="utf-8"))
        daten["mcpServers"][ZUGANG]["env"] = {"OPENCIVIL": "ja"}
        self.claude.write_text(json.dumps(daten), encoding="utf-8")

    def umziehen(self):
        for name in (START, STARTER, MCP_STARTER):
            (self.alt / name).unlink()

    def test_was_ins_leere_zeigt_zeigt_hierher(self):
        self.umziehen()
        saetze = self.einrichtung.nachziehen()
        self.assertEqual(saetze, [
            f"Der Eintrag im Menü der Programme zeigt jetzt hierher; das Programm lag vorher in "
            f"{self.alt}.",
            f"Der Zugang für Claude Desktop zeigt jetzt hierher; das Programm lag vorher in "
            f"{self.alt}. Claude Desktop ganz beenden und neu starten, damit es gilt.",
        ])
        stand = self.einrichtung.stand()
        self.assertTrue(eintrag(stand, "ins_menue")["an"])
        self.assertTrue(eintrag(stand, "in_claude")["an"])
        self.assertEqual(stand["nachgezogen"], saetze)
        self.assertEqual(json.loads(self.claude.read_text(encoding="utf-8"))["mcpServers"][ZUGANG],
                         {"command": str(self.paket / MCP_STARTER), "env": {"OPENCIVIL": "ja"}})
        # Hat die Seite es gezeigt, sagt sie es nicht wieder.
        self.assertEqual(self.tun("gezeigt", gezeigt=True)["nachgezogen"], [])

    def test_ein_paket_das_noch_daliegt_behaelt_seine(self):
        datei = self.einrichtung.menue.datei
        menue_, claude = datei.read_bytes(), self.claude.read_bytes()
        self.assertEqual(self.einrichtung.nachziehen(), [])
        self.assertEqual((datei.read_bytes(), self.claude.read_bytes()), (menue_, claude))

    def test_was_nicht_von_einem_paket_ist_bleibt(self):
        self.umziehen()
        self.claude.write_text(json.dumps({"mcpServers": {ZUGANG: {"command": "/weg/python3"}}}),
                               encoding="utf-8")
        claude = self.claude.read_bytes()
        self.assertEqual(len(self.einrichtung.nachziehen()), 1)     # nur das Menü
        self.assertEqual(self.claude.read_bytes(), claude)


class TestGefragt(EinrichtungTest):

    def test_einmal(self):
        self.assertFalse(self.einrichtung.stand()["gefragt"])
        gemerkt = self.einrichtung.einstellungen
        gemerkt.parent.mkdir(parents=True)
        # Was dort sonst steht, bleibt -- etwa, wie Updates kommen sollen.
        gemerkt.write_text('{"updates": "melden"}', encoding="utf-8")
        self.assertTrue(self.tun("gezeigt", gezeigt=True)["gefragt"])
        self.assertEqual(json.loads(gemerkt.read_text(encoding="utf-8")),
                         {"updates": "melden", "gefragt": True})
        self.assertFalse(self.tun("gezeigt", gezeigt=False)["gefragt"])

    def test_was_nicht_taugt(self):
        """Der Rumpf passt zur Unterschrift der Tat, sonst 400 mit dem, was nicht passt."""
        for rumpf, satz in (({}, "Der Anfrage «ins_menue» fehlt «an»."),
                            ({"an": "ja"}, "muss «an» true oder false sein, nicht \"ja\"."),
                            ({"an": 1}, "muss «an» true oder false sein, nicht 1."),
                            ({"an": True, "auch": True}, "kennt «auch» nicht")):
            with self.subTest(rumpf=rumpf):
                self.assertIn(satz, self.tun("ins_menue", 400, **rumpf)["fehler"])
        wege = einstellungen.wege(Einrichtung, self.einrichtung)
        self.assertEqual(wege[("POST", "/programm/einrichtung/ins_menue")]([]).status, 400)
        self.assertNotIn(("POST", "/programm/einrichtung/menue"), wege)
        self.assertFalse(self.einrichtung.menue.datei.exists())

    def test_die_eintraege_in_der_reihenfolge_der_seite(self):
        """Welche Einträge es gibt und in welcher Folge, sagt der Kern -- je mit ihrer Tat."""
        self.assertEqual([e["tat"] for e in self.einrichtung.stand()["eintraege"]],
                         ["ins_menue", "in_claude"])


class TestWindows(unittest.TestCase):
    """Das Startmenü und Claude unter Windows, mit einem Ersatz für die Verknüpfungen."""

    def setUp(self):
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.paket = paket_anlegen(self.ordner / "Mein Werk" / "OpenCivil")
        self.verknuepfungen = Verknuepfungen()
        self.enterContext(mock.patch.object(windows, "verknuepfung_schreiben",
                                            self.verknuepfungen.schreiben))
        self.enterContext(mock.patch.object(windows, "verknuepfung_lesen",
                                            self.verknuepfungen.lesen))
        self.claude = self.ordner / "Roaming" / "Claude" / "claude_desktop_config.json"
        self.claude.parent.mkdir(parents=True)
        self.menue = WindowsMenue(self.ordner / "Start Menu" / "Programs" / f"{NAME}.lnk")
        self.einrichtung = self.neu(self.paket)

    def neu(self, paket):
        return Einrichtung(paket, menue=self.menue, claude=self.claude,
                           einstellungen=self.ordner / "Roaming" / "OpenCivil" / "e.json",
                           welches=system.WINDOWS)

    def befehl(self, paket, python, modul):
        return [str(paket / python), "-I", "-X", "utf8", str(paket / START), modul]

    def test_im_startmenue(self):
        stand = eintrag(self.einrichtung.stand(), "ins_menue")
        self.assertEqual((stand["titel"], stand["satz"]), ("Im Startmenü", "Nicht im Startmenü."))
        daten = tat(self.einrichtung, "ins_menue", an=True).daten
        self.assertEqual(eintrag(daten, "ins_menue")["satz"], f"«{NAME}» steht im Startmenü.")
        # Das Python ohne Konsole, aufgerufen wie von den Startern.
        ziel, argumente, ordner, zeichen, _ = self.verknuepfungen.da[self.menue.datei]
        befehl = self.befehl(self.paket, PYTHON_OHNE_KONSOLE, "opencivil.programm")
        self.assertEqual(ziel, befehl[0])
        self.assertEqual(argumente, subprocess.list2cmdline([*befehl[1:], "--protokoll"]))
        self.assertEqual((ordner, zeichen), (str(self.paket), str(self.paket / ZEICHEN["windows"])))
        daten = tat(self.einrichtung, "ins_menue", an=False).daten
        self.assertEqual(daten["meldung"], f"Ausgetragen: {self.menue.datei} ist gelöscht.")
        self.assertFalse(self.menue.datei.exists())

    def test_claude_startet_das_python_des_pakets(self):
        daten = tat(self.einrichtung, "in_claude", an=True).daten
        self.assertTrue(eintrag(daten, "in_claude")["an"])
        befehl = self.befehl(self.paket, PYTHON["windows"], "opencivil.mcp")
        self.assertEqual(json.loads(self.claude.read_text(encoding="utf-8")),
                         {"mcpServers": {ZUGANG: {"command": befehl[0], "args": befehl[1:]}}})
        self.assertEqual(daten["claude_code"], f"claude mcp add --scope user {ZUGANG} -- "
                                               f"{subprocess.list2cmdline(befehl)}")
        self.assertIn('"', daten["claude_code"])         # «Mein Werk» hat ein Leerzeichen

    def test_umgezogen(self):
        tat(self.einrichtung, "ins_menue", an=True)
        tat(self.einrichtung, "in_claude", an=True)
        neues = paket_anlegen(self.ordner / "Programme" / "OpenCivil")
        (self.paket / START).unlink()
        saetze = self.neu(neues).nachziehen()
        self.assertEqual(len(saetze), 2, saetze)
        self.assertTrue(saetze[0].startswith("Der Eintrag im Startmenü zeigt jetzt hierher"))
        self.assertEqual(self.verknuepfungen.da[self.menue.datei][0],
                         str(neues / PYTHON_OHNE_KONSOLE))
        befehl = self.befehl(neues, PYTHON["windows"], "opencivil.mcp")
        self.assertEqual(json.loads(self.claude.read_text(encoding="utf-8"))["mcpServers"][ZUGANG],
                         {"command": befehl[0], "args": befehl[1:]})


class TestMac(unittest.TestCase):
    """Auf dem Mac: ein kleines Programm unter ~/Applications, das den Starter ruft."""

    def setUp(self):
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.paket = paket_anlegen(self.ordner / SELTSAM / "OpenCivil")
        (self.paket / ZEICHEN["mac"]).write_bytes(b"icns")
        # Der Starter sagt, wie er gerufen wurde.
        (self.paket / STARTER).write_text('#!/bin/sh\nprintf "%s\\n" "$0" "$@"\n',
                                          encoding="utf-8")
        self.menue = MacMenue(self.ordner / "Applications" / f"{NAME}.app")
        self.einrichtung = Einrichtung(self.paket, menue=self.menue,
                                       claude=self.ordner / "Claude" / "claude_desktop_config.json",
                                       einstellungen=self.ordner / "e.json", welches=system.MAC)

    def test_ein_programm_im_ordner_programme(self):
        stand = eintrag(self.einrichtung.stand(), "ins_menue")
        self.assertEqual((stand["titel"], stand["satz"]),
                         ("Im Ordner Programme", "Nicht im Ordner Programme."))
        daten = tat(self.einrichtung, "ins_menue", an=True).daten
        self.assertTrue(eintrag(daten, "ins_menue")["an"])
        inhalt = self.menue.datei / "Contents"
        info = plistlib.loads((inhalt / "Info.plist").read_bytes())
        self.assertEqual((info["CFBundleExecutable"], info["CFBundleIconFile"], info["LSUIElement"]),
                         (NAME, ZEICHEN["mac"], True))
        self.assertEqual((inhalt / "Resources" / ZEICHEN["mac"]).read_bytes(), b"icns")
        # Ein zweites Mal ersetzt es, ohne Reste daneben.
        daten = tat(self.einrichtung, "ins_menue", an=True).daten
        self.assertTrue(eintrag(daten, "ins_menue")["an"])
        self.assertEqual(sorted(p.name for p in self.menue.datei.parent.iterdir()),
                         [f"{NAME}.app"])
        self.assertEqual(tat(self.einrichtung, "ins_menue", an=False).daten["meldung"],
                         f"Ausgetragen: {self.menue.datei} ist gelöscht.")
        self.assertFalse(self.menue.datei.exists())

    @unittest.skipIf(os.name == "nt", "ein Skript für sh")
    def test_das_skript_startet_den_starter_wie_er_liegt(self):
        tat(self.einrichtung, "ins_menue", an=True)
        skript = self.menue.datei / "Contents" / "MacOS" / NAME
        self.assertTrue(os.access(skript, os.X_OK))
        lauf = subprocess.run([str(skript)], capture_output=True, text=True, timeout=30)
        self.assertEqual(lauf.stdout.splitlines(), [str(self.paket / STARTER), "--protokoll"])

    def test_claude_startet_den_starter(self):
        self.assertEqual(zugang_fuer(self.paket, system.MAC),
                         {"command": str(self.paket / MCP_STARTER)})
        self.assertEqual(claude_code_zeile(self.paket, system.MAC),
                         f"claude mcp add --scope user {ZUGANG} -- "
                         f"{shlex.quote(str(self.paket / MCP_STARTER))}")


class TestOrte(unittest.TestCase):
    """Wo Menü und Claude je System liegen -- in leeren Ordnern."""

    def setUp(self):
        self.heim = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(mock.patch.object(Path, "home", return_value=self.heim))

    def test_je_system(self):
        umgebung = {"XDG_DATA_HOME": str(self.heim / "daten"), "XDG_CONFIG_HOME": str(self.heim / "k"),
                    "APPDATA": str(self.heim / "Roaming"), "LOCALAPPDATA": str(self.heim / "Local")}
        with mock.patch.dict(os.environ, umgebung):
            self.assertEqual(menue.fuer(system.LINUX).datei,
                             self.heim / "daten" / "applications" / MENUEDATEI)
            self.assertEqual(menue.fuer(system.WINDOWS).datei,
                             self.heim / "Roaming" / "Microsoft" / "Windows" / "Start Menu"
                             / "Programs" / f"{NAME}.lnk")
            self.assertEqual(menue.fuer(system.MAC).datei,
                             self.heim / "Applications" / f"{NAME}.app")
            self.assertEqual(claude_datei(system.LINUX),
                             self.heim / "k" / "Claude" / "claude_desktop_config.json")
            self.assertEqual(claude_datei(system.MAC),
                             self.heim / "Library" / "Application Support" / "Claude"
                             / "claude_desktop_config.json")
            self.assertEqual(claude_datei(system.WINDOWS),
                             self.heim / "Roaming" / "Claude" / "claude_desktop_config.json")
            # Claude aus dem Microsoft Store hat seinen eigenen Ordner.
            store = self.heim / "Local" / "Packages" / "Claude_abc" / "LocalCache" / "Roaming"
            (store / "Claude").mkdir(parents=True)
            self.assertEqual(claude_datei(system.WINDOWS),
                             store / "Claude" / "claude_desktop_config.json")


if __name__ == "__main__":
    unittest.main()
