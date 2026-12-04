"""
Das Programm im Menü und in Claude Desktop (opencivil/programm/einrichtung.py).

Geprüft wird nur in leeren Ordnern: nie im echten Menü, nie in den echten
Einstellungen von Claude. Das Paket liegt dafür an einem Ort mit allem, was
ein Pfad haben kann und eine Zeile im Menü zerbräche: Leerzeichen,
Anführungszeichen, «$», «`», «%» und ein Rückstrich.
"""

import json
import re
import stat
import tempfile
import unittest
from pathlib import Path

from opencivil.programm import NAME
from opencivil.programm.einrichtung import (
    MCP_STARTER, MENUEDATEI, PROGRAMM, STARTER, ZUGANG, Einrichtung, paket,
)

WURZEL = Path(__file__).resolve().parents[1]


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
    """Ein Paket, wie werkzeug/paket.py es auspackt: die Starter und daneben das Programm."""
    (ordner / PROGRAMM).mkdir(parents=True)
    for name in (STARTER, MCP_STARTER):
        (ordner / name).write_text("#!/bin/sh\n", encoding="utf-8")
        (ordner / name).chmod(0o755)
    return ordner


class TestPaket(unittest.TestCase):

    def test_aus_dem_quellcode_kein_paket(self):
        self.assertIsNone(paket())
        self.assertIsNone(paket(WURZEL))

    def test_im_paket(self):
        with tempfile.TemporaryDirectory() as ordner:
            ausgepackt = paket_anlegen(Path(ordner) / "OpenCivil")
            self.assertEqual(paket(ausgepackt / PROGRAMM), ausgepackt)
            # Ohne einen der Starter ist es keines.
            (ausgepackt / MCP_STARTER).unlink()
            self.assertIsNone(paket(ausgepackt / PROGRAMM))


class EinrichtungTest(unittest.TestCase):
    """Ein Paket an einem seltsamen Ort, ein leeres Menü, Claude Desktop ohne Einstellungen."""

    def setUp(self):
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.paket = paket_anlegen(self.ordner / 'Mein "Werk" $HOME `x` 100% a\\b' / "OpenCivil")
        self.claude = self.ordner / "config" / "Claude" / "claude_desktop_config.json"
        self.claude.parent.mkdir(parents=True)
        self.einrichtung = self.neu(self.paket)

    def neu(self, paket):
        return Einrichtung(paket, menue=self.ordner / "applications" / MENUEDATEI,
                           claude=self.claude,
                           einstellungen=self.ordner / "config" / "OpenCivil" / "einstellungen.json")

    def aendern(self, rumpf, status=200):
        antwort = self.einrichtung.aendern(rumpf)
        self.assertEqual(antwort.status, status, antwort.daten)
        return antwort.daten


class TestMenue(EinrichtungTest):

    def test_eintragen_und_austragen(self):
        self.assertEqual(self.einrichtung.stand()["menue"],
                         {"an": False, "geht": True, "falsch": False,
                          "satz": "Nicht im Menü der Programme."})
        daten = self.aendern({"menue": True})
        self.assertEqual(daten["meldung"], f"Eingetragen in {self.einrichtung.menue}.")
        self.assertEqual(daten["menue"]["satz"], f"«{NAME}» steht im Menü der Programme.")
        self.assertTrue(daten["menue"]["an"])
        self.assertTrue(self.einrichtung.menue.is_file())

        daten = self.aendern({"menue": False})
        self.assertEqual(daten["meldung"], f"Ausgetragen: {self.einrichtung.menue} ist gelöscht.")
        self.assertFalse(daten["menue"]["an"])
        self.assertFalse(self.einrichtung.menue.exists())

    def test_der_eintrag_startet_das_paket_wie_es_liegt(self):
        """Wie ein Menü die Zeilen liest: erst die Escapes, dann «%%», dann die Anführungszeichen."""
        self.aendern({"menue": True})
        text = self.einrichtung.menue.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("[Desktop Entry]\nType=Application\n"))
        self.assertEqual(zeile(text, "Name"), NAME)
        befehl = wert_lesen(zeile(text, "Exec")).replace("%%", "%")
        self.assertEqual(argumente(befehl), [str(self.paket / STARTER), "--protokoll"])
        self.assertEqual(wert_lesen(zeile(text, "TryExec")), str(self.paket / STARTER))
        self.assertEqual(wert_lesen(zeile(text, "Icon")),
                         str(self.paket / PROGRAMM / "web" / "favicon.svg"))
        self.assertTrue((WURZEL / "web" / "favicon.svg").is_file())

    def test_den_eintrag_eines_anderen_pakets_traegt_es_nicht_aus(self):
        anderes = paket_anlegen(self.ordner / "anderes" / "OpenCivil")
        self.neu(anderes).aendern({"menue": True})
        vorher = self.einrichtung.menue.read_bytes()
        stand = self.einrichtung.stand()["menue"]
        self.assertFalse(stand["an"])
        self.assertEqual(stand["satz"], f"Im Menü steht das Programm aus {anderes}; «ja» lässt den "
                                        f"Eintrag hierher zeigen.")
        self.assertEqual(self.aendern({"menue": False})["meldung"],
                         "Im Menü steht dieses Programm nicht – der Eintrag bleibt, wie er ist.")
        self.assertEqual(self.einrichtung.menue.read_bytes(), vorher)
        # «ja» lässt ihn hierher zeigen.
        self.assertTrue(self.aendern({"menue": True})["menue"]["an"])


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
        self.assertEqual(self.einrichtung.stand()["claude"],
                         {"an": False, "geht": False, "falsch": False,
                          "satz": "Claude Desktop ist auf diesem Rechner nicht eingerichtet."})
        daten = self.aendern({"claude": True}, 409)
        self.assertEqual(daten["fehler"], "Claude Desktop ist auf diesem Rechner nicht eingerichtet.")
        self.assertFalse(self.claude.parent.exists())

    def test_in_neue_einstellungen(self):
        self.assertEqual(self.einrichtung.stand()["claude"]["satz"],
                         "Claude Desktop kennt das Programm nicht.")
        daten = self.aendern({"claude": True})
        self.assertEqual(daten["meldung"],
                         "Eingetragen. Claude Desktop ganz beenden und neu starten, damit es gilt.")
        self.assertTrue(daten["claude"]["an"])
        self.assertEqual(self.gelesen(),
                         {"mcpServers": {ZUGANG: {"command": str(self.paket / MCP_STARTER)}}})
        self.assertEqual(self.sicherungen(), [])

    def test_alles_andere_bleibt_und_die_alte_datei_daneben(self):
        andere = {"globalShortcut": "Ctrl+Space",
                  "mcpServers": {"dateien": {"command": "npx", "args": ["-y", "server"],
                                             "env": {"SCHLUESSEL": "geheim"}}}}
        vorher = self.schreiben(andere)
        daten = self.aendern({"claude": True})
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
        for datei in (self.claude, sicherung):
            self.assertEqual(stat.S_IMODE(datei.stat().st_mode), 0o600)

        # Austragen nimmt nur den eigenen Zugang; die Sicherung davor kommt daneben.
        daten = self.aendern({"claude": False})
        self.assertTrue(daten["meldung"].startswith("Ausgetragen. Die Einstellungen von vorher "
                                                    "liegen in «claude_desktop_config (vor "
                                                    "OpenCivil) 2.json»."))
        self.assertEqual(self.gelesen(), andere)
        # Hin und her: gleiche Sicherungen kommen nicht doppelt.
        self.aendern({"claude": True})
        self.aendern({"claude": False})
        anzahl = len(self.sicherungen())
        self.aendern({"claude": True})
        self.aendern({"claude": False})
        self.assertEqual(len(self.sicherungen()), anzahl)

    def test_einen_fremden_zugang_traegt_es_nicht_aus(self):
        """Etwa der aus dem Repo, mit python3 -m opencivil.mcp."""
        fremd = {"mcpServers": {ZUGANG: {"command": "python3", "args": ["-m", "opencivil.mcp"]}}}
        vorher = self.schreiben(fremd)
        stand = self.einrichtung.stand()["claude"]
        self.assertFalse(stand["an"])
        self.assertEqual(stand["satz"], f"In Claude Desktop heisst schon ein Zugang «{ZUGANG}»: "
                                        f"python3 -m opencivil.mcp. «ja» lässt ihn hierher zeigen.")
        self.assertEqual(self.aendern({"claude": False})["meldung"],
                         "Claude Desktop kennt dieses Programm nicht – die Einstellungen bleiben, "
                         "wie sie sind.")
        self.assertEqual(self.claude.read_bytes(), vorher)
        self.assertEqual(self.sicherungen(), [])

    def test_was_es_nicht_lesen_kann_aendert_es_nicht(self):
        for inhalt in ("{nicht fertig", "[]", '{"mcpServers": []}', "\udcff"):
            with self.subTest(inhalt=inhalt):
                self.claude.write_bytes(inhalt.encode("utf-8", "surrogateescape"))
                vorher = self.claude.read_bytes()
                stand = self.einrichtung.stand()["claude"]
                satz = (f"In {self.claude} steht nicht, was Claude Desktop dort erwartet – das "
                        f"Programm ändert die Datei nicht.")
                self.assertEqual(stand, {"an": False, "geht": False, "falsch": True, "satz": satz})
                self.assertEqual(self.aendern({"claude": True}, 409)["fehler"], satz)
                self.assertEqual(self.claude.read_bytes(), vorher)
                self.assertEqual(self.sicherungen(), [])


class TestNachziehen(EinrichtungTest):
    """Das Paket ist umgezogen: seine Einträge zeigen ins Leere."""

    def setUp(self):
        super().setUp()
        self.alt = paket_anlegen(self.ordner / "Downloads" / "OpenCivil")
        alte = self.neu(self.alt)
        alte.aendern({"menue": True})
        alte.aendern({"claude": True})
        # Was der Benutzer selbst dazugeschrieben hat.
        daten = json.loads(self.claude.read_text(encoding="utf-8"))
        daten["mcpServers"][ZUGANG]["env"] = {"OPENCIVIL": "ja"}
        self.claude.write_text(json.dumps(daten), encoding="utf-8")

    def umziehen(self):
        (self.alt / STARTER).rename(self.alt / "weg")
        (self.alt / MCP_STARTER).unlink()

    def test_was_ins_leere_zeigt_zeigt_hierher(self):
        self.umziehen()
        saetze = self.einrichtung.nachziehen()
        self.assertEqual(saetze, [
            f"Der Eintrag im Menü zeigt jetzt hierher; das Programm lag vorher in {self.alt}.",
            f"Der Zugang für Claude Desktop zeigt jetzt hierher; das Programm lag vorher in "
            f"{self.alt}. Claude Desktop ganz beenden und neu starten, damit es gilt.",
        ])
        stand = self.einrichtung.stand()
        self.assertTrue(stand["menue"]["an"])
        self.assertTrue(stand["claude"]["an"])
        self.assertEqual(stand["nachgezogen"], saetze)
        self.assertEqual(json.loads(self.claude.read_text(encoding="utf-8"))["mcpServers"][ZUGANG],
                         {"command": str(self.paket / MCP_STARTER), "env": {"OPENCIVIL": "ja"}})
        # Hat die Seite es gezeigt, sagt sie es nicht wieder.
        self.assertEqual(self.aendern({"gezeigt": True})["nachgezogen"], [])

    def test_ein_paket_das_noch_daliegt_behaelt_seine(self):
        menue, claude = self.einrichtung.menue.read_bytes(), self.claude.read_bytes()
        self.assertEqual(self.einrichtung.nachziehen(), [])
        self.assertEqual((self.einrichtung.menue.read_bytes(), self.claude.read_bytes()),
                         (menue, claude))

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
        self.assertTrue(self.aendern({"gezeigt": True})["gefragt"])
        self.assertEqual(json.loads(gemerkt.read_text(encoding="utf-8")),
                         {"updates": "melden", "gefragt": True})
        self.assertFalse(self.aendern({"gezeigt": False})["gefragt"])

    def test_was_nicht_taugt(self):
        for rumpf in ([], {}, {"menue": "ja"}, {"menue": 1}, {"anderes": True},
                      {"menue": True, "claude": True}):
            with self.subTest(rumpf=rumpf):
                self.assertEqual(self.aendern(rumpf, 400)["fehler"],
                                 "Erwartet ist eines von «menue», «claude» und «gezeigt», mit true "
                                 "oder false.")
        self.assertFalse(self.einrichtung.menue.exists())


if __name__ == "__main__":
    unittest.main()
