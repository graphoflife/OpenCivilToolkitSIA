"""
Der lokale Server (opencivil/web/server.py), wirklich gestartet: wer ihn
fragen darf, dass er ausweicht, wenn sein Port besetzt ist, und dass er
dabei nicht im DNS nachschlägt.

Andere Webseiten im selben Browser kommen nicht an ihn heran: eine Anfrage
unter fremdem Namen -- eine Seite, deren Name auf 127.0.0.1 zeigt -- weist
er ab, und ebenso einen POST, der von einer anderen Seite kommt.
"""

import http.client
import json
import socket
import threading
import unittest
from unittest import mock

from opencivil.core.sprache import T
from opencivil.web import dienst, server


class TestWerDarf(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.server = server.binden(0)
        cls.port = cls.server.server_address[1]
        cls.faden = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.faden.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def fragen(self, methode, pfad, kopf=None, rumpf=None):
        verbindung = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        try:
            daten = None if rumpf is None else json.dumps(rumpf).encode("utf-8")
            verbindung.request(methode, pfad, body=daten, headers=kopf or {})
            antwort = verbindung.getresponse()
            return antwort.status, antwort.read()
        finally:
            verbindung.close()

    def test_die_eigene_seite_darf(self):
        for host in (f"127.0.0.1:{self.port}", f"localhost:{self.port}", "localhost"):
            with self.subTest(host=host):
                status, _ = self.fragen("GET", "/web/", {"Host": host})
                self.assertEqual(status, 200)

    def test_ein_fremder_name_wird_abgewiesen(self):
        status, rumpf = self.fragen("GET", "/web/", {"Host": f"boese.example:{self.port}"})
        self.assertEqual(status, 403)
        self.assertIn("nicht unter «boese.example", json.loads(rumpf)["fehler"])

    def test_ein_post_einer_anderen_seite_wird_abgewiesen(self):
        kopf = {"Host": f"127.0.0.1:{self.port}", "Origin": "https://boese.example",
                "Content-Type": "text/plain"}
        status, rumpf = self.fragen("POST", "/api/katalog", kopf, {})
        self.assertEqual(status, 403)
        self.assertIn("einer anderen Seite (https://boese.example)", json.loads(rumpf)["fehler"])

    def test_nach_einem_nein_ist_die_verbindung_zu(self):
        """
        Der Rumpf eines abgewiesenen POST bleibt ungelesen. Die Verbindung geht
        zu -- sonst laese der Server ihn als nächste Anfrage, und wer die
        Verbindung als nächster benutzte, bekäme deren Antwort.
        """
        verbindung = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        try:
            verbindung.request("POST", "/programm/hier", body=b'{"seite": "a"}',
                               headers={"Host": f"127.0.0.1:{self.port}"})
            antwort = verbindung.getresponse()
            antwort.read()
            self.assertEqual((antwort.status, antwort.getheader("Connection")), (404, "close"))
            verbindung.request("POST", "/api/katalog", body=b"{}",
                               headers={"Host": f"127.0.0.1:{self.port}"})
            antwort = verbindung.getresponse()
            # Ganz lesen: wer mit Ungelesenem schliesst, setzt die Verbindung
            # zurueck, und der Server meldet es mit einem Traceback.
            antwort.read()
            self.assertEqual(antwort.status, 200)
        finally:
            verbindung.close()

    def test_ein_post_der_eigenen_seite_darf(self):
        for herkunft in (f"http://127.0.0.1:{self.port}", None):
            with self.subTest(herkunft=herkunft):
                kopf = {"Host": f"127.0.0.1:{self.port}", "Content-Type": "application/json"}
                if herkunft:
                    kopf["Origin"] = herkunft
                status, _ = self.fragen("POST", "/api/katalog", kopf, {})
                self.assertEqual(status, 200)

    def test_die_sprache_steht_in_der_adresse(self):
        kopf = {"Host": f"127.0.0.1:{self.port}", "Content-Type": "application/json"}
        status, rumpf = self.fragen("POST", "/api/katalog?sprache=xx", kopf, {})
        self.assertEqual(status, 200)
        self.assertIn("‹Beton›", rumpf.decode("utf-8"))
        status, rumpf = self.fragen("GET", "/api/katalog?sprache=tlh", kopf)
        self.assertEqual((status, json.loads(rumpf)["fehler"]),
                         (400, "Die Sprache «tlh» kennt das Werkzeug nicht."))
        status, rumpf = self.fragen("GET", "/api/katalog", kopf)
        self.assertNotIn("‹", rumpf.decode("utf-8"))

    def test_auch_ein_eigener_weg_antwortet_in_der_sprache(self):
        """Etwa was das Programm in seinen Einstellungen sagt (opencivil/programm/)."""
        kopf = {"Host": f"127.0.0.1:{self.port}"}
        weg = {("GET", "/probe"): lambda rumpf: dienst.Antwort({"satz": T("Eingerichtet.")})}
        with mock.patch.dict(self.server.wege, weg):
            for adresse, status, satz in (("/probe?sprache=xx", 200, "‹Eingerichtet.›"),
                                          ("/probe", 200, "Eingerichtet.")):
                with self.subTest(adresse=adresse):
                    antwort = self.fragen("GET", adresse, kopf)
                    self.assertEqual((antwort[0], json.loads(antwort[1])["satz"]), (status, satz))
            status, rumpf = self.fragen("GET", "/probe?sprache=tlh", kopf)
            self.assertEqual((status, json.loads(rumpf)["fehler"]),
                             (400, "Die Sprache «tlh» kennt das Werkzeug nicht."))

    def test_namen_mit_port_und_klammern(self):
        self.assertEqual(server._hostname("[::1]:8080"), "::1")
        self.assertEqual(server._hostname("[::1]"), "::1")
        self.assertEqual(server._hostname("LocalHost:8080"), "localhost")
        self.assertEqual(server.abgewiesen("0.0.0.0", "GET", {"Host": "rechner.lan:8080"}), "",
                         "Wer ausdrücklich ins Netz bindet, prüft keine Namen.")


class TestAusweichen(unittest.TestCase):

    def test_ist_der_port_besetzt_nimmt_er_den_naechsten(self):
        with socket.socket() as besetzt:
            besetzt.bind(("127.0.0.1", 0))
            besetzt.listen()
            port = besetzt.getsockname()[1]
            try:
                ausweich = server.binden(port, versuche=5)
            except SystemExit:
                self.skipTest("Auch die Ports danach sind besetzt.")
            try:
                self.assertNotEqual(ausweich.server_address[1], port)
                self.assertLess(ausweich.server_address[1], port + 5)
            finally:
                ausweich.server_close()

    def test_sind_alle_besetzt_sagt_er_welche(self):
        with socket.socket() as besetzt:
            besetzt.bind(("127.0.0.1", 0))
            besetzt.listen()
            port = besetzt.getsockname()[1]
            with self.assertRaisesRegex(SystemExit, f"Die Ports {port} bis {port} sind alle besetzt"):
                server.binden(port, versuche=1)

    def test_ohne_den_namen_des_rechners(self):
        """Den schlüge HTTPServer im DNS nach -- auf manchem Mac Sekunden lang."""
        with mock.patch.object(socket, "getfqdn", side_effect=AssertionError("im DNS gefragt")):
            gebunden = server.binden(0)
        gebunden.server_close()
        self.assertEqual((gebunden.server_name, gebunden.server_port), gebunden.server_address)


if __name__ == "__main__":
    unittest.main()
