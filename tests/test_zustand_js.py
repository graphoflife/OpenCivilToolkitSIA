"""
Der Zustand der Oberflaeche (``web/js/zustand.js``): ein Eintrag wird ueber
seine Kennung gefunden und geaendert, gleich in welcher Liste er steht -- und
gibt es ihn nicht mehr, geschieht nichts. Jede Aenderung zaehlt die Fassung
des Projekts, wer horcht, erfaehrt, ob alles, nur die Mitte oder das Projekt
neu ist, ein anderes Projekt leert, was sich die Ansichten merkten, und wer
zurueckkehrt, findet seine Auswahl wieder. Der Katalog nennt einen fehlenden
Schluessel mit seinem Pfad, was zu einer Sandbox gehoert, sagt ihre
Kennung, und ein neuer Eintrag und eine Kopie heissen wie im Kern. Eine
Antwort des Kerns gilt nur fuer den Stand, zu dem gefragt wurde. Was eine
Tat aendern wuerde, laesst sich vormerken, ohne dass sie es aendert.

Das Modul wird node als ``data:``-Adresse gegeben, wie in
``test_arten_js.py``. Ohne node wird uebersprungen.
"""

import base64
import json
import shutil
import subprocess
import unittest
from pathlib import Path

from opencivil.projekt.namen import naechster_name

WURZEL = Path(__file__).resolve().parents[1]
NODE = shutil.which("node")

PROGRAMM = r"""
const z = await import('data:text/javascript;base64,%s');
const abgelegt = [];
const gemeldet = [];
z.ablageEinrichten((p) => abgelegt.push(JSON.stringify(p)));
z.horchen((was) => gemeldet.push(was));
const probe = {
  name: 'Probe',
  materialien: [{ kennung: 'b1', name: 'C30/37' }],
  durchstanzstellen: [{ kennung: 'd1', V_d: 0 }],
};
z.projektSetzen(probe, { mappe: { projekte: [probe] } });
const gestartet = [JSON.parse(abgelegt[0]), [...gemeldet]];
abgelegt.length = 0;
gemeldet.length = 0;
const ergebnis = {
  gestartet,
  gefunden: [z.eintragVon('b1')?.name, z.eintragVon('d1')?.V_d, z.eintragVon('x9')],
};
z.eintragAendern('d1', (d) => { d.V_d = 500; });
ergebnis.geaendert = [z.zustand.projekt.durchstanzstellen[0].V_d, abgelegt.length, [...gemeldet]];
z.eintragAendern('x9', () => { throw new Error('nie gerufen'); });
ergebnis.ohne = [abgelegt.length, gemeldet.length];
z.aendern({ reiter: 'diagramm' });
z.mitteAendern({ fenster: 'f1' });
z.aendern();
ergebnis.wege = [gemeldet.slice(1), z.zustand.reiter, z.zustand.fenster, abgelegt.length];

const f0 = z.zustand.fassung;
z.eintragAendern('d1', (d) => { d.V_d = 600; });
z.ansichtVon('d1').gezeigt = 'LF1';
z.ansichtVon('b1').gezeigt = 'LF2';
z.ansichtVergessen('b1');
const vorNeuem = [z.zustand.fassung - f0, z.ansichtVon('d1').gezeigt ?? null,
                  z.ansichtVon('b1').gezeigt ?? null];
z.waehlen({ art: 'durchstanzen', kennung: 'd1' });
const neu = { name: 'Neu', materialien: [] };
z.mappeAendern((m) => m.projekte.push(neu), neu);
ergebnis.fassung = [...vorNeuem, z.zustand.fassung - f0, z.ansichtVon('d1').gezeigt ?? null,
                    z.zustand.projekt.name];
ergebnis.zurueck = [z.zustand.auswahl, JSON.parse(abgelegt.at(-1)).projekte.length];
z.projektSetzen(probe, { katalog: { a: { b: [1] } } });
ergebnis.zurueck.push(z.zustand.auswahl, z.zustand.app, z.zustand.projekt.name);

const meldung = (f) => { try { f(); return null; } catch (e) { return e.message; } };
ergebnis.katalog = [z.katalog('a', 'b'), meldung(() => z.katalog('a', 'c')),
                    meldung(() => z.katalog('x'))];

const spiel = { name: 'Spiel', materialien: [], sandboxen: { querschnitte: 'q2' } };
z.projektSetzen(spiel, { mappe: { projekte: [spiel] } });
ergebnis.sandbox = [z.istSandbox('q2'), z.istSandbox('q1'),
                    z.inSandbox('querschnitt.q2.nachweis.mn.x'),
                    z.inSandbox('querschnitt.q1.nachweis.mn.x'), z.inSandbox('beton.b1.f_ck')];

ergebnis.namen = NAMEN.map(([stamm, namen, zwischen]) => z.naechsterName(stamm, namen, zwischen));

// Gefragt zu einem Stand: geändert oder ein anderes Projekt, und die Antwort gilt nicht.
const frage = (p) => new Promise((fertig) => { setTimeout(() => fertig(p.name), 0); });
const sagt = (antwort) => antwort.then((x) => x, (e) => e.message);
const kern = [await sagt(z.kernAntwort(frage))];
let spaet = z.kernAntwort(frage);
z.projektAendern((p) => { p.materialien.push({ kennung: 'b2', name: 'C25/30' }); });
kern.push(await sagt(spaet));
spaet = z.kernAntwort(frage);
z.projektSetzen(probe);
kern.push(await sagt(spaet), z.VERALTET);
ergebnis.kern = kern;

// Vorgemerkt: was eine Tat ändern will, ohne dass sie es ändert.
const vorher = [JSON.stringify(z.zustand.projekt), abgelegt.length, z.zustand.fassung];
let nebenbei = 0;
const gewollt = z.vormerken(() => {
  nebenbei += 1;
  z.eintragAendern('d1', (d) => { d.V_d = 900; });
  z.eintragAendern('d1', (d) => { d.V_d += 1; });
  z.eintragAendern('x9', () => { throw new Error('nie gerufen'); });
});
const ganz = z.vormerken(() => z.projektAendern((p) => { p.name = 'Anders'; }));
const nichts = z.vormerken(() => { nebenbei += 1; });
const gleich = JSON.stringify(z.zustand.projekt) === vorher[0];
ergebnis.vorgemerkt = [gewollt, ganz, nichts, nebenbei, gleich,
  abgelegt.length - vorher[1], z.zustand.fassung - vorher[2]];
z.eintragAendern('d1', (d) => { d.V_d = 7; });
ergebnis.vorgemerkt.push(z.eintragVon('d1').V_d);

// Eine Tat des Kerns: das Projekt danach tritt an die Stelle des gezeigten.
const gezeigt = z.zustand.projekt;
const danach = {
  name: 'Danach', materialien: [{ kennung: 'b3', name: 'BE1' }], vergeben: { b: 3 },
};
const kernsagt = (p) => new Promise((fertig) => {
  setTimeout(() => fertig({ projekt: structuredClone(danach), kennung: 'b3', von: p.name }), 0);
});
const fassungVorTat = z.zustand.fassung;
const getan = await z.kernTat(kernsagt);
ergebnis.tat = [getan.kennung, getan.von, z.zustand.projekt === gezeigt,
  JSON.stringify(z.zustand.projekt) === JSON.stringify(danach), z.zustand.fassung - fassungVorTat];
const zuSpaet = z.kernTat(kernsagt);
z.eintragAendern('b3', (m) => { m.name = 'BE7'; });
ergebnis.tat.push(await sagt(zuSpaet), z.eintragVon('b3').name);
process.stdout.write(JSON.stringify(ergebnis));
"""

#: Je ein Stamm, die Namen, die es schon gibt, und was zwischen Stamm und
#: Nummer steht -- ein eigenes Material heisst ohne: BE2.
NAMEN = [["Platte", [], " "], ["Platte", ["Platte 1", "Platte 3"], " "],
         ["Tragsicherheit", ["Tragsicherheit 2", "Tragsicherheit"], " "],
         ["BE", ["BE1", "C30/37", "BE3"], ""]]


@unittest.skipUnless(NODE, "ohne node")
class TestEintraegeUeberIhreKennung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        modul = base64.b64encode((WURZEL / "web" / "js" / "zustand.js").read_bytes()).decode()
        programm = f"const NAMEN = {json.dumps(NAMEN)};\n" + PROGRAMM % modul
        lauf = subprocess.run([NODE, "--input-type=module", "-e", programm],
                              capture_output=True, text=True, timeout=60)
        if lauf.returncode:
            raise AssertionError(lauf.stderr)
        cls.ergebnis = json.loads(lauf.stdout)

    def test_der_start_legt_die_mappe_ab(self):
        """Das gezeigte Projekt gehoert zur Mappe; abgelegt wird sie, nicht das Projekt."""
        mappe, gemeldet = self.ergebnis["gestartet"]
        self.assertEqual([p["name"] for p in mappe["projekte"]], ["Probe"])
        self.assertEqual(gemeldet, ["neu"])

    def test_gefunden_in_jeder_liste(self):
        self.assertEqual(self.ergebnis["gefunden"], ["C30/37", 0, None])

    def test_geaendert_abgelegt_und_gemeldet(self):
        self.assertEqual(self.ergebnis["geaendert"], [500, 1, ["projekt"]])

    def test_drei_wege(self):
        """
        Alles neu, nur die Mitte neu -- beides ohne Ablegen und Rechnen --
        und das Projekt geaendert (oben). Bis 2026-11-20 gab jeder Aufruf
        einen freien «Anlass» mit, und drei davon wirkten.
        """
        self.assertEqual(self.ergebnis["wege"], [["alles", "mitte", "alles"], "diagramm", "f1", 1])

    def test_ohne_eintrag_geschieht_nichts(self):
        """Weder abgelegt noch gerechnet -- etwa ein verzögertes Speichern nach dem Löschen."""
        self.assertEqual(self.ergebnis["ohne"], [1, 1])

    def test_fassung_und_ansichten(self):
        """
        Eine Änderung zählt die Fassung um eins; vergessen ist vergessen; ein
        anderes Projekt zählt weiter und leert jede Ansicht.
        """
        self.assertEqual(self.ergebnis["fassung"], [1, "LF1", None, 2, None, "Neu"])

    def test_zurueck_steht_die_auswahl_wieder(self):
        """Das neue Projekt beginnt ohne Auswahl; wer zurückkehrt, findet die seine."""
        auswahl = {"art": "durchstanzen", "kennung": "d1"}
        self.assertEqual(self.ergebnis["zurueck"], [None, 2, auswahl, "durchstanzen", "Probe"])

    def test_katalog_nennt_den_fehlenden_pfad(self):
        self.assertEqual(self.ergebnis["katalog"], [[1], "Im Katalog fehlt a.c.",
                                                    "Im Katalog fehlt x."])

    def test_was_zur_sandbox_gehoert(self):
        """Ihre Kennung und was im Rechenwerk unter ihr steht -- nicht der Beton, den sie nimmt."""
        self.assertEqual(self.ergebnis["sandbox"], [True, False, True, False, False])

    def test_eine_spaete_antwort_des_kerns_gilt_nicht(self):
        """
        Nach einer Änderung oder in einem anderen Projekt wirft sie, statt
        dort zu landen (2026-12-10). Bis dahin schrieb die Bewehrungssuche
        nach einem Wechsel ins andere Projekt.
        """
        gilt, geaendert, gewechselt, veraltet = self.ergebnis["kern"]
        self.assertEqual(gilt, "Spiel")
        self.assertEqual([geaendert, gewechselt], [veraltet, veraltet])
        self.assertIn("inzwischen geändert", veraltet)

    def test_eine_tat_des_kerns(self):
        """
        Das Projekt, das der Kern zurückgibt, tritt an die Stelle des
        gezeigten -- dasselbe Objekt, in der Mappe, mit neuem Inhalt, in einer
        Änderung. Kommt die Antwort, nachdem sich etwas geändert hat, gilt sie
        nicht, und es bleibt, wie es ist.
        """
        kennung, von, dasselbe, inhalt, schritte, spaet, name = self.ergebnis["tat"]
        self.assertEqual((kennung, von, dasselbe, inhalt, schritte),
                         ("b3", "Probe", True, True, 1))
        self.assertIn("inzwischen geändert", spaet)
        self.assertEqual(name, "BE7")

    def test_vorgemerkt_aendert_nichts(self):
        """
        Je Eintrag die Liste, wie er ist und wie er würde -- zwei Änderungen
        desselben in einer; einer, den es nicht gibt, fällt weg. Eine Änderung
        am ganzen Projekt zählt, ohne Eintrag; eine Tat, die nichts am Projekt
        ändert, ergibt nichts -- getan hat sie, was sie sonst tut. Danach
        ändert sich wieder alles sofort (2026-12-11, für die Felder, die den
        Kern fragen).
        """
        gewollt, ganz, nichts, nebenbei, gleich, abgelegt, fassung, danach = \
            self.ergebnis["vorgemerkt"]
        self.assertEqual(gewollt, [{"liste": "durchstanzstellen",
                                    "alt": {"kennung": "d1", "V_d": 600},
                                    "neu": {"kennung": "d1", "V_d": 901}}])
        self.assertEqual((ganz, nichts, nebenbei), ([], None, 2))
        self.assertEqual((gleich, abgelegt, fassung), (True, 0, 0))
        self.assertEqual(danach, 7)

    def test_namen_wie_im_kern(self):
        """
        Eine neue Zeile, ein neues Projekt und ein eigenes Material heissen in
        der Seite wie im Kern.
        """
        self.assertEqual(self.ergebnis["namen"],
                         [naechster_name(*zeile) for zeile in NAMEN])
        self.assertEqual(self.ergebnis["namen"][-1], "BE2")


if __name__ == "__main__":
    unittest.main()
