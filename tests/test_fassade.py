"""
Tests für das Rechnen ohne Oberfläche.

Die Fassade (``opencivil/projekt/baukasten.py``) legt dieselben Einträge an
wie die Maske, mit demselben ersten Material, und rechnet dieselben Ziele. Geprüft wird darum vor allem das: dass sie nichts anderes baut und
nichts anderes rechnet -- und dass ein Tippfehler auffällt, statt still ein
anderes Projekt zu ergeben.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from opencivil.querschnitt.gesetzwahl import Rechenart
from opencivil.projekt import (
    GebrauchsfallEintrag, KnickEintrag, KombinationEintrag, Projekt, ProjektFehler,
    RechenwahlEintrag,
)

from tests.karten import arten, saetze, zeilen

WURZEL = Path(__file__).resolve().parents[1]


def einfach() -> Projekt:
    projekt = Projekt("Probe")
    projekt.beton("C30/37")
    projekt.stahl("B500B")
    return projekt


class TestAnlegen(unittest.TestCase):
    def test_baustoffe_bekommen_kennungen(self):
        projekt = einfach()
        self.assertEqual([(m.kennung, m.art, m.sorte) for m in projekt.materialien],
                         [("b1", "beton", "C30/37"), ("s1", "betonstahl", "B500B")])

    def test_eine_unbekannte_sorte_faellt_sofort_auf(self):
        """An der Zeile, in der sie steht -- nicht erst beim Rechnen."""
        with self.assertRaises(ProjektFehler) as fehler:
            Projekt().beton("C31/37")
        self.assertIn("C31/37", str(fehler.exception))

    def test_dieselbe_normsorte_zweimal(self):
        projekt = einfach()
        with self.assertRaises(ProjektFehler):
            projekt.beton("C30/37")

    def test_x_innen_liegt_auf_der_zweiten_und_dritten_lage(self):
        q = einfach().platte("P", x=[18, 14], y=[10, 8])
        durchmesser = [(q.richtung_von(n).value, l.grund.durchmesser)
                       for n, l in enumerate(q.lagen, start=1)]
        self.assertEqual(durchmesser,
                         [("y", 10.0), ("x", 18.0), ("x", 14.0), ("y", 8.0)])

    def test_x_aussen(self):
        q = einfach().platte("P", x=[18, 14], y=[10, 8], x_innen=False)
        durchmesser = [(q.richtung_von(n).value, l.grund.durchmesser)
                       for n, l in enumerate(q.lagen, start=1)]
        self.assertEqual(durchmesser,
                         [("x", 18.0), ("y", 10.0), ("y", 8.0), ("x", 14.0)])

    def test_zulage_und_teilung(self):
        q = einfach().platte("P", x=[18, 12], x_zulage=[12, 0], teilung=200)
        zweite = q.lagen[1]
        self.assertEqual((zweite.grund.durchmesser, zweite.grund.abstand), (18.0, 200.0))
        self.assertEqual((zweite.zulage.durchmesser, zweite.zulage.abstand), (12.0, 200.0))
        self.assertEqual(q.stahl, "s1")                 # einer für alle Lagen

    def test_ohne_startlast(self):
        """Die Vorlage der Oberfläche bringt «Feld» mit -- die Fassade nicht."""
        self.assertEqual(einfach().platte("P").kombinationen, [])

    def test_weitere_felder_als_stichwort(self):
        q = einfach().platte("P", b=800, rissanforderung="hoch", duktilitaet=True)
        self.assertEqual((q.b, q.rissanforderung, q.duktilitaet), (800, "hoch", True))

    def test_ein_teil_als_seine_felder(self):
        """Wie in einer Datei: was fehlt, bleibt, wie es die Vorlage hat."""
        q = einfach().platte("P", tragsicherheit_wahl={"rechenarten": {"b1": "parabel"}})
        self.assertEqual(q.tragsicherheit_wahl.rechenarten, {"b1": Rechenart.PARABEL})
        self.assertEqual(q.tragsicherheit_wahl.werkstoffsaetze, {})

    def test_ein_teil_als_eintrag(self):
        wahl = RechenwahlEintrag(rechenarten={"b1": "parabel"})
        self.assertIs(einfach().platte("P", tragsicherheit_wahl=wahl).tragsicherheit_wahl, wahl)

    def test_ein_falscher_wert_in_einem_teil_an_der_zeile(self):
        """Als Eintrag ebenso wie als Felder -- nicht erst beim Rechnen."""
        for wahl in (RechenwahlEintrag(rechenarten={"b1": "blok"}),
                     {"rechenarten": {"b1": "blok"}}):
            with self.subTest(wahl=wahl), self.assertRaises(ProjektFehler) as fehler:
                einfach().platte("P", tragsicherheit_wahl=wahl)
            self.assertIn("Platte 'P', Tragsicherheit, Rechenwahl, rechenarten 'b1': 'blok' gibt es "
                          "als 'rechenarten' nicht", str(fehler.exception))

    def test_ein_vertipptes_feld_wird_gemeldet(self):
        with self.assertRaises(ProjektFehler) as fehler:
            einfach().platte("P", riss_anforderung="hoch")
        self.assertIn("rissanforderung", str(fehler.exception))

    def test_falsche_anzahl_durchmesser(self):
        with self.assertRaises(ProjektFehler) as fehler:
            einfach().platte("P", x=[18])
        self.assertIn("zwei Durchmesser", str(fehler.exception))

    def test_ein_vertipptes_feld_nennt_seinen_eintrag(self):
        """Auch ausserhalb der Platte: jedes Bauteil entsteht auf demselben Weg."""
        with self.assertRaises(ProjektFehler) as fehler:
            einfach().grundbruch("Fundament", breite=2.0)
        self.assertIn("Grundbruch 'Fundament'", str(fehler.exception))

    def test_ohne_angabe_das_erste_passende(self):
        """
        Wie in der Oberfläche (Benutzer, 2026-12-10); leer heisst ohne Angabe.
        Bis 2026-12-11 brach die Platte bei zwei Betonen ab, und Durchstanzen
        und Pfahl verlangten ihre Materialien.
        """
        projekt = einfach()
        projekt.beton("C25/30")
        self.assertEqual([projekt.platte("P").beton, projekt.platte("L", beton="").beton,
                          projekt.durchstanzen("S").beton, projekt.pfahl("Pf").stahl],
                         ["b1", "b1", "b1", "s1"])
        self.assertEqual(projekt.platte("Q", beton="b2").beton, "b2")
        self.assertEqual(projekt.durchstanzen("W", projekt.material("b2")).beton, "b2")

    def test_ohne_material_sagt_die_rechnung_was_fehlt(self):
        """Grau, wie in der Oberfläche: das Feld bleibt leer, der Rest rechnet."""
        projekt = Projekt("Probe")
        projekt.stahl()
        q = projekt.platte("P")
        self.assertEqual(q.beton, "")
        fehlt = projekt.aufbauen().unfertige[q.kennung]
        self.assertEqual((fehlt.grund, fehlt.falsch), ("Beton: noch kein Material gewählt", False))

    def test_das_rechteck_der_analyse_braucht_einen_beton(self):
        """Ohne Material wäre es still eine Aussparung; die Kennung bleibt frei."""
        projekt = Projekt("Probe")
        with self.assertRaises(ProjektFehler) as fehler:
            projekt.analyse("Unterzug")
        self.assertIn("projekt.beton(", str(fehler.exception))
        self.assertEqual(projekt.analyse("Leer", leer=True).kennung, "a1")

    def test_ein_unbekanntes_material_faellt_an_seiner_zeile_auf(self):
        projekt = einfach()
        with self.assertRaises(ProjektFehler) as fehler:
            projekt.durchstanzen("Stütze", beton="b9")
        self.assertIn("'b9' gibt es im Projekt nicht", str(fehler.exception))
        self.assertEqual(projekt.durchstanzstellen, [])

    def test_lastfaelle_landen_in_ihrer_liste(self):
        q = einfach().platte("P")
        self.assertIsInstance(q.einwirkung("Feld", M_Ed=10, V_Ed=5), KombinationEintrag)
        self.assertIsInstance(q.haeufig.lastfall("H", M_Ed=7), GebrauchsfallEintrag)
        q.quasistaendig.lastfall("Q", M_Ed=6)
        knick = q.knickfall("K", N_Ed=-500, laenge=4)
        self.assertEqual([k.name for k in q.kombinationen], ["Feld"])
        self.assertEqual(q.haeufig.faelle, [GebrauchsfallEintrag("H", M_Ed=7)])
        self.assertEqual(q.quasistaendig.faelle, [GebrauchsfallEintrag("Q", M_Ed=6)])
        self.assertIsInstance(knick, KnickEintrag)
        self.assertEqual(knick.knicklaenge, 4, "ohne Angabe gleich der Länge")

    def test_das_beispiel_ist_mit_der_fassade_gebaut(self):
        """
        Der Schnappschuss-Test rechnet das Beispiel -- damit prüft er die
        Fassade mit. Hier nur, dass es wirklich über sie entsteht.
        """
        q = Projekt.beispiel().querschnitte[0]
        self.assertEqual(q.stahl, "s1")
        self.assertEqual([k.name for k in q.kombinationen],
                         ["Feld", "Feld mit Druck", "Stütze"])


class TestRechnen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ergebnis = Projekt.beispiel().rechnen()

    def test_dasselbe_wie_die_oberflaeche(self):
        """Dieselben Urteile mit denselben Graden wie der Webdienst."""
        from opencivil.web import dienst, loesungsdaten

        web = dienst.rechnen({"projekt": Projekt.beispiel().als_dict()})
        self.assertEqual(
            [(u["name"], u["erfuellungsgrad"]) for u in web["urteile"]],
            [(u.name, u.gradtext()) for u in self.ergebnis.urteile])

    def test_urteile_je_platte(self):
        self.assertEqual(self.ergebnis.urteile_von("q1"),
                         self.ergebnis.urteile_von("Decke über EG"))
        with self.assertRaises(KeyError):
            self.ergebnis.urteile_von("Dach")

    def test_die_zusammenfassung(self):
        text = self.ergebnis.zusammenfassung()
        self.assertTrue(text.startswith("Decke über EG\n"))
        self.assertIn("Biegung und Normalkraft  Feld mit Druck", text)
        self.assertIn("Alle geführten Nachweise sind erfüllt.", text)
        # Der still verfehlte Nachweis steht darunter, knapp unter eins.
        self.assertIn("nicht erfüllt (α_eff = 0.996), ausgeschaltet.", text)
        self.assertEqual(str(self.ergebnis), text)

    def test_zwei_platten_zwei_tabellen(self):
        projekt = Projekt.beispiel()
        dach = projekt.platte("Dach", h=200, x=[10, 10])
        dach.einwirkung("Feld", M_Ed=300)
        ergebnis = projekt.rechnen()
        text = ergebnis.zusammenfassung()
        dachteil = text[text.index("Dach\n"):]
        # Was nicht aufgeht, steht unter der Tabelle, mit Begruendung, wie im Bericht.
        self.assertIn("[!] Warnung: Biegung und Normalkraft – Feld: nicht erfüllt. M_Rd = ", dachteil)
        self.assertNotIn("[!]", text[:text.index("Dach\n")])
        self.assertIn("Mindestens ein Nachweis ist nicht erfüllt.", text)
        self.assertFalse(ergebnis.erfuellt)

    def test_oberflaeche_und_konsole_setzen_dieselben_karten(self):
        """
        Beide setzen dieselben Karten, nur anders. Vorher baute jede ihre
        Zeilen selbst -- ein still verfehlter Nachweis hiess in der
        Oberflaeche anders als auf der Konsole, und bis 2026-12-11 zeigte die
        Konsole nur die Tabelle der Nachweise.
        """
        from opencivil.bericht import konsole
        from opencivil.bericht.zusammenfassung import zusammenfassen
        from opencivil.core.klartext import klartext
        from opencivil.web import loesungsdaten

        projekt = Projekt.beispiel()
        dach = projekt.platte("Dach", h=200, x=[10, 10])
        dach.einwirkung("Feld", M_Ed=300)
        aufbau = projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_ziele())
        web = loesungsdaten.zusammenfassungen(loesung, aufbau)
        text = konsole.zusammenfassung(zusammenfassen(aufbau, loesung))

        self.assertEqual(sorted(web),
                         ["a1", "a2", "g1", "g2", "g3", "h2", "j1", "j10", "j11", "j12", "j13", "j14", "j15",
                          "j16", "j17", "j18", "j19", "j2", "j20", "j21", "j22", "j23", "j24", "j25", "j26",
                          "j27", "j28", "j29", "j3", "j30", "j31", "j32", "j33", "j34", "j35", "j4",
                          "j5", "j6", "j7", "j8", "j9", "k1", "k2", "q1", "q2", "t1", "v1", "w1", "w2",
                          "w3", "z1", "z2"])
        namen = {b.kennung: b.name for b in aufbau.bauteile()}
        for kennung, karten in web.items():
            with self.subTest(bauteil=kennung):
                teil = text[text.index(f"{namen[kennung]}\n"):]
                for karte in karten:
                    self.assertIn(f"\n{karte['titel']}\n", teil)
                    # Der Anfang jedes Satzes -- die Konsole bricht ihn um.
                    for satz in karte["saetze"]:
                        self.assertIn(satz["text"][:40], teil)
                # Die Wände im Erddruck und die Halle unter Schnee führen keine
                # Nachweise: sie haben nur ihre Kennzahlen, deren Titel oben steht.
                for zeile in zeilen(karten) if "nachweise" in arten(karten) else ():
                    grad = zeile["zellen"][4]
                    self.assertIn(klartext(grad["mathe"]) if "mathe" in grad else grad["text"],
                                  teil)
        # Die Platten tragen je einen stillen, der nicht aufgeht; beim
        # Unterzug gehen auch die stillen auf.
        for kennung in ("q1", "q2"):
            self.assertTrue(saetze(web[kennung], "nachweise", "still"),
                            "die Probe braucht einen stillen")

    def test_eine_platte_ohne_einwirkung(self):
        projekt = einfach()
        projekt.platte("Leer")
        text = projekt.rechnen().zusammenfassung()
        # Die konstruktiven Regeln fragen nach keiner Einwirkung.
        self.assertIn("Konstruktive Regeln", text)
        self.assertIn("keine Schnittgrössen → kein Tragsicherheitsnachweis", text)
        projekt.querschnitt("q1").konstruktion = False
        self.assertIn("Kein Nachweis geführt.", projekt.rechnen().zusammenfassung())

    def test_bericht_und_latex(self):
        self.assertIn("Herleitung", self.ergebnis.bericht())
        with tempfile.TemporaryDirectory() as ordner:
            ausgabe = self.ergebnis.latex(Path(ordner) / "probe")
            tex = Path(ordner, "probe.tex").read_text(encoding="utf-8")
        self.assertEqual(ausgabe.tex_pfad.name, "probe.tex")
        # Die Nachweise je Platte, mit derselben Tabelle wie der Bildschirm.
        self.assertIn(r"\section{Nachweise}", tex)
        self.assertIn("Nachweis & Bezeichnung & Widerstand & Einwirkung", tex)

    def test_die_analysen_ohne_oberflaeche(self):
        """
        Die Spannung-Dehnung-Analyse war nur ueber die Schnittstelle zu
        haben. Jetzt liefert das Ergebnis sie selbst -- dieselben, die die
        Oberflaeche zeichnet.
        """
        from opencivil.projekt import SpannungsfallEintrag
        from opencivil.web import diagrammdaten, loesungsdaten

        projekt = Projekt.beispiel()
        # Ein Fall genügt: dass alle Arten durchkommen, prüft
        # test_spannungsanalyse -- hier geht es um den Weg ohne Oberfläche.
        projekt.querschnitte[0].spannungsfaelle = [SpannungsfallEintrag("Feld", M_Ed=80.0)]
        ergebnis = projekt.rechnen()
        feld, = ergebnis.analysen()["q1"]
        self.assertAlmostEqual(feld.bild.M / 1e3, 80.0, places=3)
        bilder = diagrammdaten.spannungsanalysen(ergebnis.aufbau, ergebnis.loesung)["q1"]
        self.assertAlmostEqual(bilder[0]["bild"]["M"], feld.bild.M / 1e3)

    def test_ein_wert_mit_herkunft(self):
        wert = self.ergebnis.wert("beton.b1.f_cd")
        self.assertEqual(wert.formatiert(), "20")


class TestEinstieg(unittest.TestCase):
    def test_from_opencivil_import_projekt(self):
        from opencivil import Projekt as P

        self.assertIs(P, Projekt)

    def test_der_kern_zieht_die_nachweise_nicht_nach(self):
        """``Projekt`` wird erst beim Zugriff geladen."""
        ausgabe = subprocess.run(
            [sys.executable, "-c",
             "import sys, opencivil.core.einheiten; "
             "print('opencivil.projekt' in sys.modules)"],
            cwd=WURZEL, capture_output=True, text=True, check=True)
        self.assertEqual(ausgabe.stdout.strip(), "False")

    def test_die_vorfuehrung_laeuft(self):
        import demo_nachweis

        with tempfile.TemporaryDirectory() as ordner:
            from contextlib import redirect_stdout
            from io import StringIO

            with redirect_stdout(StringIO()) as text:
                demo_nachweis.main(Path(ordner))
            self.assertTrue(Path(ordner, "decke_ueber_eg.tex").exists())
            gespeichert = Projekt.laden(Path(ordner, "decke_ueber_eg.json"))
        self.assertIn("Zusammenfassung", text.getvalue())
        self.assertEqual(gespeichert.querschnitte[0].rissanforderung, "erhoeht")


if __name__ == "__main__":
    unittest.main()
