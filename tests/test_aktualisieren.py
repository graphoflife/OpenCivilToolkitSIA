"""
Neue Fassungen von GitHub (opencivil/programm/freigaben.py und
aktualisieren.py) -- gegen ein GitHub, das der Test auf diesem Rechner
nachbaut: die Liste der Freigaben und ihre Dateien, je Adresse die Antwort,
die der Test will. Das Paket liegt in einem leeren Ordner, wie
tests/test_paketordner.py es anlegt; was das Programm sich merkt, auch.
"""

import hashlib
import io
import json
import os
import ssl
import stat
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from opencivil import fassung
from opencivil.programm import einstellungen, freigaben, pfade
from opencivil.programm.aktualisieren import (
    ZUSTAND, Aktualisierung, Gemerkt, Unpassend, unpassend,
)
from opencivil.programm.freigaben import Freigabe, FreigabeFehler, Quelle
from opencivil.programm.sperre import sperren
from opencivil.programm.paketordner import (
    AKTUELL, BRAUCHT, MITGEBRACHT, OBEN, PROGRAMM, SUMMEN, ZIP,
)
from tests.test_paketordner import PROBE, paket_anlegen, start_laden

#: Was jede Freigabe hier neu bringt, wie in fassungen/<Nummer>.md.
NEU = ("## Deutsch\n\n- Neu ist das.\n- Und das.\n\n## English\n\n- This is new.\n\n"
       "## Français\n\n- C’est nouveau.\n\n## Italiano\n\n- È nuovo.\n")

#: Dasselbe, gelesen: je Sprache ihre Sätze.
NEU_GELESEN = {"de": ("Neu ist das.", "Und das."), "en": ("This is new.",),
               "fr": ("C’est nouveau.",), "it": ("È nuovo.",)}

#: Der Text jeder Freigabe hier, wie auf GitHub: was neu ist, darunter, wie man
#: installiert (werkzeug/freigabe.py). Bis 2026-12-11 stand hier nur NEU, und
#: kein Test sah, dass das Programm den echten Text nicht las.
FREIGABETEXT = fassung.freigabetext(
    NEU, "- Installieren: das Paket laden und auspacken: <https://github.com/a/b/A.md>\n")

#: Was das Paket hier mitbringt, und was eine Fassung braucht, die passt.
MITGEBRACHT_HIER = {"system": "linux-x86_64", "python": "3.14.10", "pyodide": "abc"}


def braucht(nummer, **anders):
    return {"fassung": nummer, "datenfassung": 1, "python": "3.14", "pyodide": "abc", **anders}


def programm_zip(nummer, *, mehr=(), **anders):
    """Das Zip einer Fassung, wie werkzeug/paket.py es packt -- nur kleiner."""
    puffer = io.BytesIO()
    with zipfile.ZipFile(puffer, "w") as archiv:
        archiv.writestr(f"{OBEN}/opencivil/__init__.py", "")
        archiv.writestr(f"{OBEN}/probe.py", PROBE)
        archiv.writestr(f"{OBEN}/{BRAUCHT}", json.dumps(braucht(nummer, **anders)))
        for eintrag, inhalt in mehr:
            archiv.writestr(eintrag, inhalt)
    return puffer.getvalue()


def summen(**dateien):
    return "".join(f"{hashlib.sha256(inhalt).hexdigest()}  {name}\n"
                   for name, inhalt in dateien.items()).encode("utf-8")


class NachgebautesGithub:
    """
    Ein GitHub auf diesem Rechner: je Pfad eine Antwort ``(Status, Kopf,
    Rumpf)``; was es nicht kennt, ist 404. Es zaehlt jede Anfrage, mit ihrem
    Kopf.
    """

    def __init__(self):
        self.antworten = {"/liste": (200, {}, b"[]")}
        self.anfragen = []
        self.liste = []
        github = self

        class Antworten(BaseHTTPRequestHandler):
            def do_GET(self):
                github.anfragen.append((self.path, dict(self.headers)))
                status, kopf, rumpf = github.antworten.get(self.path, (404, {}, b"{}"))
                self.send_response(status)
                for name, wert in {"Content-Length": str(len(rumpf)), **kopf}.items():
                    self.send_header(name, wert)
                self.end_headers()
                self.wfile.write(rumpf)

            def log_message(self, *_):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Antworten)
        # Kurz getaktet: ``shutdown`` wartet auf den nächsten Takt.
        threading.Thread(target=self.server.serve_forever, args=(0.02,), daemon=True).start()
        self.basis = f"http://127.0.0.1:{self.server.server_address[1]}"
        self.quelle = Quelle(liste=f"{self.basis}/liste", dateien=f"{self.basis}/dateien")

    def schliessen(self):
        self.server.shutdown()
        self.server.server_close()

    def freigabe(self, nummer, zip_inhalt=None, *, summen_inhalt=None, text=FREIGABETEXT,
                 **eintrag):
        """Eine Freigabe in die Liste, mit ihrem Zip und den Prüfsummen."""
        marke = fassung.marke(nummer)
        zip_inhalt = programm_zip(nummer) if zip_inhalt is None else zip_inhalt
        self.antworten[f"/dateien/{marke}/{ZIP}"] = (200, {}, zip_inhalt)
        self.antworten[f"/dateien/{marke}/{SUMMEN}"] = (
            200, {}, summen(**{ZIP: zip_inhalt}) if summen_inhalt is None else summen_inhalt)
        self.liste.insert(0, {"tag_name": marke, "draft": False, "prerelease": False,
                              "body": text, "assets": [{"name": ZIP}, {"name": SUMMEN}],
                              **eintrag})
        self.antworten["/liste"] = (200, {}, json.dumps(self.liste).encode("utf-8"))

    def gefragt(self, pfad):
        return sum(1 for p, _ in self.anfragen if p == pfad)


class GithubTest(unittest.TestCase):

    def setUp(self):
        self.github = NachgebautesGithub()
        self.addCleanup(self.github.schliessen)


# ===========================================================================
# Was GitHub sagt
# ===========================================================================


class TestFreigaben(GithubTest):

    def test_nur_was_zaehlt_die_neueste_zuerst(self):
        self.github.freigabe("1.1", text="kein Abschnitt")
        self.github.freigabe("1.2")
        self.github.freigabe("1.3", draft=True)
        self.github.freigabe("1.4", prerelease=True)
        self.github.freigabe("1.5", assets=[{"name": ZIP}])
        self.github.liste += [{"tag_name": "probe-2026-12-04", "draft": False, "prerelease": False,
                               "assets": [{"name": ZIP}, {"name": SUMMEN}]},
                              "kein Eintrag", {"tag_name": "v1.0"}]
        self.github.antworten["/liste"] = (200, {}, json.dumps(self.github.liste).encode())
        self.assertEqual(freigaben.freigaben(self.github.quelle), [
            Freigabe("1.2", "v1.2.0", NEU_GELESEN),
            Freigabe("1.1", "v1.1.0", {}),
        ])

    def test_der_absender_nennt_nur_das_programm(self):
        freigaben.freigaben(self.github.quelle)
        (_, kopf), = self.github.anfragen
        self.assertEqual(kopf["User-Agent"], freigaben.ABSENDER)
        self.assertRegex(freigaben.ABSENDER, r"^OpenCivilToolkitSIA/\d+\.\d+(\.\d+)?$")
        self.assertEqual(set(kopf) - {"User-Agent", "Accept", "Accept-Encoding", "Host",
                                      "Connection"}, set())

    def test_eine_umleitung_wird_gefolgt(self):
        """GitHub leitet jede Datei an einen anderen Server weiter."""
        self.github.antworten[f"/dateien/v1.0.0/{ZIP}"] = (302, {"Location": "/ziel"}, b"")
        self.github.antworten["/ziel"] = (200, {}, b"Inhalt")
        senke = io.BytesIO()
        summe = freigaben.laden(self.github.quelle, "v1.0.0", ZIP, senke, 100)
        self.assertEqual((senke.getvalue(), summe), (b"Inhalt", hashlib.sha256(b"Inhalt").hexdigest()))

    def test_nie_weg_von_https(self):
        weiter = freigaben._Umleitung()
        anfrage = urllib.request.Request("https://github.com/x")
        antwort = mock.Mock()
        with self.assertRaisesRegex(urllib.error.URLError, "weg von https"):
            weiter.redirect_request(anfrage, antwort, 302, "Found", {}, "http://example.org/x")
        antwort.close.assert_called_once()
        self.assertIsNotNone(weiter.redirect_request(anfrage, mock.Mock(), 302, "Found", {},
                                                     "https://objects.example.org/x"))

    def test_was_nicht_kommt_wie_es_soll(self):
        github = self.github
        github.antworten[f"/dateien/gross/{ZIP}"] = (200, {}, b"x" * 101)
        github.antworten["/halb"] = (200, {"Content-Length": "1000"}, b"nur ein Teil")
        github.antworten[f"/dateien/v1.0.0/{ZIP}"] = github.antworten["/halb"]
        github.antworten[f"/dateien/viele/{SUMMEN}"] = (403, {}, b"{}")
        quelle = github.quelle
        faelle = [
            (lambda: freigaben.laden(quelle, "gross", ZIP, io.BytesIO(), 100),
             "^«OpenCivil-Programm.zip» ist grösser als erwartet"),
            (lambda: freigaben.laden(quelle, "v1.0.0", ZIP, io.BytesIO(), 10_000),
             "^«OpenCivil-Programm.zip» kam nicht ganz an – die Verbindung brach ab.$"),
            (lambda: freigaben.text(quelle, "v1.0.0", SUMMEN, 100),
             f"^Bei GitHub fehlt «{SUMMEN}».$"),
            (lambda: freigaben.text(quelle, "viele", SUMMEN, 100), "höchstens 60 je Stunde"),
            (lambda: freigaben.freigaben(Quelle(f"{github.basis}/halb", "")),
             "^Die Liste der Freigaben kam nicht ganz an – die Verbindung brach ab.$"),
        ]
        for nummer, (tun, satz) in enumerate(faelle):
            with self.subTest(fall=nummer), self.assertRaisesRegex(FreigabeFehler, satz):
                tun()
        github.antworten["/liste"] = (200, {}, b'{"message": "kaputt"}')
        with self.assertRaisesRegex(FreigabeFehler, "nicht mit der Liste der Freigaben"):
            freigaben.freigaben(github.quelle)

    def test_ohne_netz(self):
        basis = self.github.basis
        self.github.schliessen()
        with self.assertRaisesRegex(FreigabeFehler, "^GitHub ist nicht erreichbar: die "
                                                    "Verbindung wurde abgewiesen.$"):
            freigaben.freigaben(Quelle(f"{basis}/liste", ""))

    def test_jede_verbindung_prueft_ihr_gegenueber(self):
        kontext = freigaben._tls()
        self.assertEqual(kontext.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(kontext.check_hostname)

    def test_github_ist_die_quelle(self):
        self.assertEqual(freigaben.GITHUB.liste, "https://api.github.com/repos/graphoflife/"
                                                 "OpenCivilToolkitSIA/releases?per_page=30")
        self.assertEqual(freigaben.GITHUB.datei("v1.1.0", ZIP),
                         "https://github.com/graphoflife/OpenCivilToolkitSIA/releases/download/"
                         f"v1.1.0/{ZIP}")


# ===========================================================================
# Holen, waehlen, aufraeumen
# ===========================================================================


class AktualisierungTest(GithubTest):
    """Ein Paket mit Fassung 1.0, die laeuft; GitHub nachgebaut; die Uhr stellt der Test."""

    FASSUNGEN = ("1.0",)

    def setUp(self):
        super().setUp()
        self.ordner = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.paket = paket_anlegen(self.ordner / "OpenCivil", *self.FASSUNGEN)
        (self.paket / MITGEBRACHT).write_text(json.dumps(MITGEBRACHT_HIER), encoding="utf-8")
        for nummer in self.FASSUNGEN:
            (self.paket / PROGRAMM / nummer / BRAUCHT).write_text(json.dumps(braucht(nummer)),
                                                                  encoding="utf-8")
        self.jetzt = datetime(2026, 12, 4, 9, 30, tzinfo=timezone.utc)
        self.einstellungen = self.ordner / "config" / pfade.EINSTELLUNGEN
        self.aktualisierung = Aktualisierung(
            self.paket, self.einstellungen, self.ordner / "state" / ZUSTAND,
            quelle=self.github.quelle, laeuft=self.FASSUNGEN[-1], uhr=lambda: self.jetzt)
        self.enterContext(mock.patch("builtins.print"))

    def tun(self, tat, rumpf=None, status=200):
        """
        Die Tat ``tat`` über ihren Weg, wie die Seite sie tut
        (opencivil/programm/einstellungen.py).
        """
        weg = einstellungen.wege(Aktualisierung, self.aktualisierung)
        antwort = weg[("POST", f"/programm/aktualisierung/{tat}")]({} if rumpf is None else rumpf)
        self.assertEqual(antwort.status, status, antwort.daten)
        return antwort.daten

    def fehler(self, tat, rumpf, status=409):
        """Was die Tat sagt, wenn sie nicht geht."""
        return self.tun(tat, rumpf, status)["fehler"]

    def programm(self):
        """Was unter programm/ liegt, ohne die Sperre des Holens."""
        return sorted(p.name for p in (self.paket / PROGRAMM).iterdir() if p.name != ".holt")

    def aktuell(self):
        pfad = self.paket / PROGRAMM / AKTUELL
        return pfad.read_text(encoding="utf-8").strip() if pfad.exists() else None


class TestHolen(AktualisierungTest):

    def test_pruefen_und_holen(self):
        self.github.freigabe("1.1")
        stand = self.tun("pruefen")
        self.assertEqual((stand["holen"], stand["laedt"], stand["paket_neu"]), ("1.1", None, False))
        self.assertEqual(stand["neu"], [{"fassung": "1.1", "saetze": {
            s: list(saetze) for s, saetze in NEU_GELESEN.items()}}])
        self.assertEqual(stand["saetze"][0], "Es läuft Fassung 1.0.")
        self.assertRegex(stand["saetze"][1], r"^Gefragt heute um \d\d:\d\d: Fassung 1\.1 ist da\.$")

        stand = self.tun("holen", {"nummer": "1.1"})
        self.assertEqual(stand["meldung"], "Fassung 1.1 ist geholt. Sie läuft, sobald das Programm "
                                           "neu startet: alle seine Fenster schliessen und es "
                                           "wieder öffnen.")
        self.assertEqual(self.programm(), ["1.0", "1.1", AKTUELL])
        self.assertEqual(self.aktuell(), "1.1")
        self.assertEqual(start_laden(self.paket).gewaehlt(), "1.1")
        self.assertEqual((self.paket / PROGRAMM / "1.1" / "probe.py").read_text(encoding="utf-8"),
                         PROBE)
        self.assertEqual((stand["startet"], stand["holen"], stand["neu"]), ("1.1", None, []))
        self.assertEqual(stand["saetze"][0], "Es läuft Fassung 1.0; beim nächsten Start Fassung 1.1.")
        self.assertRegex(stand["saetze"][1], r"Fassung 1\.1 ist die neueste\.$")
        self.assertEqual([f["fassung"] for f in stand["fassungen"]], ["1.0", "1.1"])

    def test_nichts_aendert_sich_wo_etwas_nicht_stimmt(self):
        verknuepft = zipfile.ZipInfo(f"{OBEN}/verknuepft")
        verknuepft.create_system = 3
        verknuepft.external_attr = (stat.S_IFLNK | 0o777) << 16
        hinaus = zipfile.ZipInfo(f"{OBEN}/../hinaus.py")
        faelle = {
            "1.1": (dict(summen_inhalt=summen(**{ZIP: b"anders"})), "anders an, als seine Prüfsumme"),
            "1.2": (dict(summen_inhalt=b"keine Summe\n"), f"In «{SUMMEN}» fehlt die Prüfsumme"),
            "1.3": (dict(zip_inhalt=programm_zip("1.3", mehr=[(hinaus, "x")])),
                    "nicht ins Programm gehört: «OpenCivil/../hinaus.py»"),
            "1.4": (dict(zip_inhalt=programm_zip("1.4", mehr=[(verknuepft, "/etc/passwd")])),
                    "nicht ins Programm gehört: «OpenCivil/verknuepft»"),
            "1.5": (dict(zip_inhalt=programm_zip("1.5", mehr=[("anderswo/x.py", "x")])),
                    "nicht ins Programm gehört: «anderswo/x.py»"),
            "1.6": (dict(zip_inhalt=programm_zip("1.7")), "liegt nicht Fassung 1.6"),
            "1.8": (dict(zip_inhalt=b"PK kein Zip"), "Zip des Programms ist beschädigt"),
        }
        for nummer, (eintrag, satz) in faelle.items():
            self.github.freigabe(nummer, **eintrag)
        self.tun("pruefen")
        for nummer, (_, satz) in faelle.items():
            with self.subTest(nummer=nummer):
                self.assertIn(satz, self.fehler("holen", {"nummer": nummer}))
                self.assertEqual(self.programm(), ["1.0"])
                self.assertFalse((self.paket / PROGRAMM / "hinaus.py").exists())

    def test_was_nicht_zum_paket_passt(self):
        """Ein anderes Python: es braucht das ganze Paket neu -- und lädt es nicht jeden Tag."""
        self.github.freigabe("1.1", programm_zip("1.1", python="3.15"))
        self.tun("modus", {"modus": "automatisch"})
        self.tun("pruefen")
        fehler = self.fehler("holen", {"nummer": "1.1"})
        self.assertEqual(fehler, "Fassung 1.1 braucht ein neues Paket: sie rechnet mit Python "
                                 "3.15, im Paket ist Python 3.14.")
        stand = self.tun("beim_start")
        self.assertEqual((stand["holen"], stand["paket_neu"], stand["ansagen"]), (None, True, "1.1"))
        self.assertIn("braucht aber ein neues Paket", stand["saetze"][1])
        self.assertEqual(self.github.gefragt(f"/dateien/v1.1.0/{ZIP}"), 1)
        self.assertEqual(self.programm(), ["1.0"])
        # Mit einem neuen Paket gilt es nicht mehr.
        (self.paket / MITGEBRACHT).write_text(json.dumps({**MITGEBRACHT_HIER, "python": "3.15.0"}),
                                              encoding="utf-8")
        self.assertEqual(self.aktualisierung.stand()["holen"], "1.1")

    def test_was_ein_abbruch_liegen_liess_geht_weg(self):
        for halb in (".neu-1.1", ".weg-0.9"):
            (self.paket / PROGRAMM / halb / "opencivil").mkdir(parents=True)
        (self.paket / PROGRAMM / ".laden-1.1.zip").write_bytes(b"halb")
        (self.paket / PROGRAMM / "1.1").mkdir()      # ohne opencivil/: keine Fassung
        self.github.freigabe("1.1")
        self.tun("pruefen")
        self.tun("holen", {"nummer": "1.1"})
        self.assertEqual(self.programm(), ["1.0", "1.1", AKTUELL])

    def test_halb_geladen_aendert_nichts(self):
        self.github.freigabe("1.1")
        self.github.antworten[f"/dateien/v1.1.0/{ZIP}"] = (200, {"Content-Length": "100000"}, b"PK")
        self.tun("pruefen")
        self.assertIn("die Verbindung brach ab", self.fehler("holen", {"nummer": "1.1"}))
        self.assertEqual(self.programm(), ["1.0"])

    def test_was_nicht_taugt(self):
        """Der Rumpf jeder Tat passt zu ihrer Unterschrift, sonst 400 mit dem, was nicht passt."""
        for tat, rumpf, satz in (
                ("holen", {}, "Der Anfrage «holen» fehlt «nummer»."),
                ("holen", {"nummer": 5}, "muss «nummer» ein Text sein, nicht 5."),
                ("modus", {"modus": "immer"},
                 "muss «modus» «automatisch», «melden» oder «aus» sein, nicht \"immer\"."),
                ("pruefen", {"jetzt": True}, "Die Anfrage «pruefen» kennt «jetzt» nicht"),
                ("waehlen", ["1.0"], "Die Anfrage «waehlen» nimmt ein Objekt.")):
            with self.subTest(tat=tat, rumpf=rumpf):
                self.assertIn(satz, self.fehler(tat, rumpf, 400))
        # Eine Nummer, die keine ist, kennt das Programm nicht.
        self.assertIn("Von einer Fassung neu weiss", self.fehler("holen", {"nummer": "neu"}))
        # Eine Tat, die es nicht gibt, hat keinen Weg: der Server sagt 404.
        self.assertNotIn(("POST", "/programm/aktualisierung/zaubern"),
                         einstellungen.wege(Aktualisierung, self.aktualisierung))
        self.assertIn("zuerst «Jetzt prüfen»", self.fehler("holen", {"nummer": "1.1"}))
        self.assertIn("liegt nicht im Paket", self.fehler("waehlen", {"nummer": "1.1"}))

    def test_ein_zweites_holen_wartet_nicht(self):
        self.github.freigabe("1.1")
        self.tun("pruefen")
        with sperren(self.paket / PROGRAMM / ".holt"):
            self.assertIn("Eben holt schon jemand", self.fehler("holen", {"nummer": "1.1"}))


class TestAufraeumen(AktualisierungTest):
    """Es bleiben die geholte und die vorige -- und was noch läuft."""

    FASSUNGEN = ("0.0", "0.9", "1.0")

    def test_die_vorige_bleibt_aeltere_gehen(self):
        self.github.freigabe("1.1")
        self.tun("pruefen")
        self.tun("holen", {"nummer": "1.1"})
        self.assertEqual(self.programm(), ["1.0", "1.1", AKTUELL])

    def test_was_laeuft_bleibt(self):
        laeuft = start_laden(self.paket).halten("0.0")
        self.addCleanup(os.close, laeuft)
        self.github.freigabe("1.1")
        self.tun("pruefen")
        self.tun("holen", {"nummer": "1.1"})
        # Neben der Fassung, die läuft, ihre Sperre; die von 0.9 ist mit ihr gegangen.
        self.assertEqual(self.programm(), [".sperre-0.0", "0.0", "1.0", "1.1", AKTUELL])


class TestZurueck(AktualisierungTest):

    def setUp(self):
        super().setUp()
        self.github.freigabe("1.1", programm_zip("1.1", datenfassung=2))
        self.tun("pruefen")
        self.tun("holen", {"nummer": "1.1"})

    def test_zurueck_und_wieder_vor(self):
        stand = self.tun("waehlen", {"nummer": "1.0"})
        self.assertEqual(stand["meldung"],
                         "Beim nächsten Start läuft Fassung 1.0. Sie kennt Datenfassung 1: was "
                         "eine neuere Fassung schon in Datenfassung 2 gespeichert hat, öffnet sie "
                         "nicht. Eine Datei, die beim Umschreiben daneben gesichert wurde, schon.")
        self.assertEqual((self.aktuell(), stand["startet"]), ("1.0", "1.0"))
        self.assertEqual(start_laden(self.paket).gewaehlt(), "1.0")
        # Von selbst kommt 1.1 nicht wieder: sie liegt ja im Paket.
        self.tun("modus", {"modus": "automatisch"})
        self.assertEqual((self.tun("beim_start")["holen"], self.aktuell()), (None, "1.0"))
        # «Holen» einer Fassung, die schon daliegt, wählt sie nur.
        stand = self.tun("holen", {"nummer": "1.1"})
        self.assertEqual((stand["meldung"], self.aktuell()),
                         ("Beim nächsten Start läuft Fassung 1.1.", "1.1"))
        self.assertEqual(self.github.gefragt(f"/dateien/v1.1.0/{ZIP}"), 1)


class TestBeimStart(AktualisierungTest):

    def test_hoechstens_einmal_am_tag(self):
        self.github.freigabe("1.1")
        self.assertEqual(self.tun("beim_start")["ansagen"], "1.1")
        self.tun("beim_start")
        self.assertEqual(self.github.gefragt("/liste"), 1)
        self.jetzt += timedelta(days=1)
        self.tun("beim_start")
        self.assertEqual(self.github.gefragt("/liste"), 2)
        # Angesagt ist angesagt.
        self.assertIsNone(self.tun("angesagt", {"nummer": "1.1"})["ansagen"])
        # «Jetzt prüfen» fragt immer.
        self.tun("pruefen")
        self.assertEqual(self.github.gefragt("/liste"), 3)

    def test_aus_fragt_nie(self):
        self.github.freigabe("1.1")
        stand = self.tun("modus", {"modus": "aus"})
        self.assertEqual(stand["saetze"][1], "Noch nicht nach neuen Fassungen gefragt.")
        stand = self.tun("beim_start")
        self.assertEqual((self.github.gefragt("/liste"), stand["ansagen"]), (0, None))

    def test_der_schalter_kommt_mit_seinen_stellungen(self):
        """Was jede Stellung heisst und bewirkt, und was an GitHub geht, sagt der Kern."""
        stand = self.aktualisierung.stand()
        self.assertEqual([(m["wert"], m["beschriftung"]) for m in stand["modi"]],
                         [("automatisch", "automatisch"), ("melden", "nur melden"),
                          ("aus", "aus")])
        self.assertIn("nur mit «Jetzt prüfen»", stand["modi"][2]["titel"])
        self.assertIn("keine Projektdaten", stand["datenschutz"])

    def test_der_schalter_laesst_den_rest_stehen(self):
        self.einstellungen.parent.mkdir(parents=True)
        self.einstellungen.write_text('{"gefragt": true}', encoding="utf-8")
        self.assertEqual(self.aktualisierung.stellung(), "melden")
        self.assertEqual(self.tun("modus", {"modus": "aus"})["modus"], "aus")
        self.assertEqual(json.loads(self.einstellungen.read_text(encoding="utf-8")),
                         {"gefragt": True, "updates": "aus"})

    def test_automatisch_im_hintergrund(self):
        self.github.freigabe("1.1")
        self.tun("modus", {"modus": "automatisch"})
        stand = self.tun("beim_start")
        self.assertIsNone(stand["ansagen"])
        frist = time.monotonic() + 20
        while self.aktualisierung.stand()["laedt"] or self.aktuell() != "1.1":
            self.assertLess(time.monotonic(), frist, "Fassung 1.1 kommt nicht.")
            time.sleep(0.05)
        self.assertEqual(self.programm(), ["1.0", "1.1", AKTUELL])

    def test_ohne_netz_sagt_es_das(self):
        self.github.schliessen()
        stand = self.tun("beim_start")
        self.assertRegex(stand["saetze"][1], r"^Gefragt heute um \d\d:\d\d – GitHub ist nicht "
                                             r"erreichbar: die Verbindung wurde abgewiesen\.$")
        self.assertIsNone(stand["holen"])

    def test_was_sich_das_programm_merkt_darf_kaputt_sein(self):
        zustand = self.ordner / "state" / ZUSTAND
        zustand.parent.mkdir(parents=True)
        for kaputt in ("kein json", "[]", '{"freigaben": "x", "geprueft": 5}',
                       '{"freigaben": [{"fassung": "1.1", "marke": "v1.2.0", "neu": []},'
                       ' {"fassung": "1.1", "marke": "v1.1.0", "neu": "Text"}]}'):
            with self.subTest(kaputt=kaputt):
                zustand.write_text(kaputt, encoding="utf-8")
                stand = self.aktualisierung.stand()
                self.assertEqual((stand["holen"], stand["neu"]), (None, []))
                self.assertEqual(stand["saetze"][1], "Noch nicht nach neuen Fassungen gefragt.")

    def test_was_es_sich_merkt_liest_es_einmal_geprueft(self):
        """Was taugt, kommt geprüft an, was nicht taugt, fehlt -- Feld für Feld."""
        zustand = self.ordner / "state" / ZUSTAND
        zustand.parent.mkdir(parents=True)
        zustand.write_text(json.dumps({
            "geprueft": "2026-12-04T09:30:00+00:00", "fehler": 5, "angesagt": "1.1",
            "freigaben": [{"fassung": "1.1", "marke": "v1.1.0", "neu": ["Neu"]},
                          {"fassung": "1.2", "marke": "v1.2.0", "neu": []},
                          {"fassung": "1.3", "marke": "v1.3.0", "neu": {"de": ["N"], "en": ["n"]}},
                          {"fassung": "1.4", "marke": "v1.4.0", "neu": {"de": "N"}}, "x"],
            "unpassend": {"fassung": "1.2", "paket": {"python": "3.14.0"}, "grund": "Python"},
        }), encoding="utf-8")
        gemerkt = Gemerkt.lesen(zustand)
        self.assertEqual((gemerkt.geprueft, gemerkt.fehler, gemerkt.angesagt),
                         (self.jetzt, None, "1.1"))
        # Bis 2026-12-12 standen nur die deutschen Sätze da, als Liste.
        self.assertEqual(gemerkt.freigaben, (
            Freigabe("1.3", "v1.3.0", {"de": ("N",), "en": ("n",)}),
            Freigabe("1.2", "v1.2.0", {}),
            Freigabe("1.1", "v1.1.0", {"de": ("Neu",)})))
        self.assertEqual(gemerkt.unpassend, Unpassend("1.2", {"python": "3.14.0"}, "Python"))
        self.assertEqual(Gemerkt.lesen(self.ordner / "fehlt.json"), Gemerkt())


class TestUnpassend(unittest.TestCase):

    def test_python_bis_auf_die_letzte_zahl_und_pyodide(self):
        self.assertIsNone(unpassend(braucht("1.1"), MITGEBRACHT_HIER))
        self.assertIn("Python 3.15", unpassend(braucht("1.1", python="3.15"), MITGEBRACHT_HIER))
        self.assertIn("anderes Pyodide", unpassend(braucht("1.1", pyodide="neu"), MITGEBRACHT_HIER))
        self.assertIn("keines genannt", unpassend(braucht("1.1"), {}))


if __name__ == "__main__":
    unittest.main()
