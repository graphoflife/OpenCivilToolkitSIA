"""
Die Böschung, Schritt 15a: ihr Schnitt aus Schichten und Grundwasserspiegel,
wie weit eine Schicht reicht, was der Zeichnung fehlt oder an ihr nicht
stimmt, der Baukasten -- und was die Oberfläche beim Zeichnen davon
bekommt, samt der Herleitung. Die Gleitkreise prüft tests/test_gleitkreis.py.
"""

import unittest

from opencivil.bericht.markdown import als_markdown
from opencivil.boeschung.modell import Boden, Boeschung, Linie, Schicht
from opencivil.boeschung.pruefen import KEINE_SCHICHT, boden_pruefen, zeichnung_pruefen
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Projekt
from opencivil.projekt.beispiele_boeschung import boeschungen
from opencivil.projekt.meldung import ProjektFehler
from opencivil.web import dienst
from tests.boeden import boeschungsschicht

SAND = Boden(19.0, 20.0, phi_k=32.0, c_k=5.0)
TON = Boden(19.0, 19.5, Verhalten.UNDRAINIERT, s_u=40.0)

#: Der Hang des Beispiels: oben eben auf 10 m, 1 : 2 hinunter auf 5 m, darunter ab 4 m der Ton.
HANG = Boeschung((Schicht(Linie("S1", ((0, 10), (10, 10), (20, 5), (30, 5))), SAND),
                  Schicht(Linie("S2", ((0, 4), (30, 2))), TON)))


def flaeche(ecken):
    """Wie gross ein Vieleck ist, in m² -- nach der Formel von Gauss."""
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ecken, ecken[1:] + ecken[:1]))) / 2


def meldungen(*schichten, grundwasser=()):
    """Je Meldung der Zeichnung ihr Text, ihre Teile und ob sie rot ist."""
    b = Boeschung(tuple(Schicht(Linie(n, p), SAND) for n, p in schichten),
                  tuple(Linie(n, p) for n, p in grundwasser))
    return [(m.text, m.elemente, m.fehler) for m in zeichnung_pruefen(b)]


def zeichnung(p, b):
    """Was die Anfrage `zeichnung` der Oberfläche zu einer Böschung gibt."""
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": b.kennung})["zeichnung"]


class TestLinie(unittest.TestCase):
    """Eine Linie des Schnitts: ihre Höhe an jeder Stelle, auch an einem Sprung."""

    STUFE = Linie("S1", ((0, 0), (10, 0), (10, 5), (20, 5)))

    def test_zwischen_den_punkten_gerade(self):
        self.assertEqual(self.STUFE.hoehe(5), 0.0)
        self.assertEqual(self.STUFE.hoehe(15), 5.0)
        self.assertAlmostEqual(Linie("S1", ((0, 10), (20, 5))).hoehe(8), 8.0)

    def test_am_sprung_links_und_rechts(self):
        self.assertEqual(self.STUFE.hoehe(10), 0.0)
        self.assertEqual(self.STUFE.hoehe(10, rechts=True), 5.0)

    def test_neben_der_linie_keine_hoehe(self):
        self.assertIsNone(self.STUFE.hoehe(-0.5))
        self.assertIsNone(self.STUFE.hoehe(20.5))

    def test_von_rechts_gezeichnet_dieselbe_linie(self):
        r = Linie("S1", ((20, 5), (10, 5), (10, 0), (0, 0)))
        self.assertEqual(r.geordnet, self.STUFE.geordnet)
        self.assertEqual((r.hoehe(10), r.hoehe(10, rechts=True)), (0.0, 5.0))

    def test_wo_sie_zuruecklaeuft(self):
        self.assertIsNone(self.STUFE.ruecklauf())
        self.assertEqual(Linie("S1", ((0, 0), (10, 0), (8, 5), (20, 5))).ruecklauf(), (10, 0))


class TestSchichten(unittest.TestCase):
    """Jede Schicht reicht von ihrer Linie bis zur nächsten darunter, die unterste ohne Ende."""

    def test_breite_und_gelaende(self):
        self.assertEqual(HANG.breite, (0, 30))
        self.assertEqual(HANG.gelaende(15), 7.5)
        self.assertIsNone(Boeschung().breite)

    def test_die_schicht_an_einem_punkt(self):
        self.assertEqual(HANG.schicht_bei(15, 7).name, "S1")
        self.assertEqual(HANG.schicht_bei(15, 3).name, "S2")
        self.assertEqual(HANG.schicht_bei(15, -50).name, "S2")
        self.assertIsNone(HANG.schicht_bei(15, 8))

    def test_die_saeule_ueber_einem_punkt(self):
        self.assertEqual([(s.name, oben, bis) for s, oben, bis in HANG.saeule(15, 0)],
                         [("S1", 7.5, 3.0), ("S2", 3.0, 0)])
        self.assertEqual(HANG.saeule(15, 9), [])

    def test_die_flaechen_fuellen_den_schnitt(self):
        """Bis y = 0 hinab: 10 · 10 + 10 · 7.5 + 10 · 5 = 225 m², je Streifen und Schicht ein Viereck."""
        flaechen = HANG.flaechen(0)
        self.assertEqual(len(flaechen), 6)
        self.assertAlmostEqual(sum(flaeche(list(f.ecken)) for f in flaechen), 225.0)
        self.assertAlmostEqual(sum(flaeche(list(f.ecken)) for f in flaechen if f.schicht == "S2"),
                               90.0)

    def test_eine_kreuzende_linie_keilt_aus(self):
        """Rechts der Kreuzung bei x = 20 liegt S2 oben: dort reicht S1 nur noch unter S2."""
        b = Boeschung((Schicht(Linie("S1", ((0, 10), (30, 4))), SAND),
                       Schicht(Linie("S2", ((0, 6), (30, 6))), TON)))
        self.assertEqual([(f.schicht, f.ecken[0][0], f.ecken[1][0]) for f in b.flaechen(0)],
                         [("S1", 0, 20.0), ("S2", 0, 20.0), ("S2", 20.0, 30), ("S1", 20.0, 30)])
        self.assertEqual(b.schicht_bei(5, 7).name, "S1")
        self.assertEqual(b.schicht_bei(25, 5.5).name, "S2")


class TestPruefen(unittest.TestCase):
    """Was an den Linien fehlt, steht grau; was falsch ist, rot."""

    def test_ein_richtiger_hang_ohne_meldung(self):
        self.assertEqual(zeichnung_pruefen(HANG), [])
        self.assertEqual(boden_pruefen(HANG), [])

    def test_ohne_schicht_fehlt_sie_nur(self):
        [m] = zeichnung_pruefen(Boeschung())
        self.assertEqual((m.text, m.fehler, m.unfertig, m.haelt_an), (KEINE_SCHICHT, False, True, True))

    def test_eine_linie_mit_einem_punkt(self):
        self.assertEqual(meldungen(("S1", ((0, 0),))),
                         [("Die Schicht S1 hat nur einen Punkt – eine Linie braucht zwei.", ("S1",), True)])

    def test_eine_senkrechte_linie(self):
        self.assertEqual(meldungen(("S1", ((5, 0), (5, 10))))[0][0],
                         "Die Schicht S1 steht senkrecht – die Linie muss von einem Rand des Schnitts "
                         "zum anderen gehen.")

    def test_eine_linie_die_zuruecklaeuft(self):
        self.assertEqual(meldungen(("S1", ((0, 0), (10, 0), (8, 5), (20, 5))))[0][0],
                         "Die Schicht S1 läuft bei x = 10.00 m zurück – senkrecht springen darf die "
                         "Linie, zurück laufen nicht: einen Überhang rechnet das Werkzeug nicht.")

    def test_ein_senkrechter_sprung_ist_recht(self):
        self.assertEqual(meldungen(("S1", ((0, 0), (10, 0), (10, 5), (20, 5)))), [])

    def test_eine_linie_zu_kurz(self):
        """Die Breite geben die Schichten zusammen; der Grundwasserspiegel muss sie auch überspannen."""
        self.assertEqual([t for t, _, _ in meldungen(
            ("S1", ((0, 10), (30, 5))), ("S2", ((5, 4), (30, 2))), ("S3", ((0, 1), (25, 0))),
            grundwasser=(("W1", ((2, 6), (28, 5))),))], [
            "Die Schicht S2 reicht nicht über die ganze Breite des Schnitts, von x = 0.00 bis "
            "30.00 m: die Linie beginnt erst bei x = 5.00 m.",
            "Die Schicht S3 reicht nicht über die ganze Breite des Schnitts, von x = 0.00 bis "
            "30.00 m: die Linie endet schon bei x = 25.00 m.",
            "Der Grundwasserspiegel W1 reicht nicht über die ganze Breite des Schnitts, von "
            "x = 0.00 bis 30.00 m: die Linie reicht nur von x = 2.00 bis 28.00 m."])

    def test_ein_grundwasserspiegel_zu_viel(self):
        self.assertEqual(meldungen(("S1", ((0, 10), (30, 5))),
                                   grundwasser=(("W1", ((0, 6), (30, 5))), ("W2", ((0, 4), (30, 3))))),
                         [("Ein Grundwasserspiegel genügt: W2 ist einer zu viel.", ("W2",), True)])

    def test_ein_boden_ohne_festigkeit(self):
        b = Boeschung((Schicht(Linie("S1", ((0, 10), (30, 5))), Boden(19.0, 20.0, name="Sand")),
                       Schicht(Linie("S2", ((0, 4), (30, 2))),
                               Boden(19.0, 20.0, Verhalten.UNDRAINIERT, s_u=0.0, name="Ton"))))
        self.assertEqual([m.text for m in boden_pruefen(b)], [
            "Die Schicht S1 trägt nichts – der Boden «Sand» hat weder Reibungswinkel φ'_k noch "
            "Kohäsion c'_k.",
            "Die Schicht S2 trägt nichts – der Boden «Ton» hat keine undrainierte Scherfestigkeit "
            "s_u,k."])
        self.assertTrue(all(m.fehler for m in boden_pruefen(b)))


class TestBaukasten(unittest.TestCase):
    """Der Eintrag zeichnet ohne Oberfläche; Punkte, die aufeinander liegen, teilen einen Knoten."""

    def test_der_hang_des_beispiels(self):
        p = Projekt(name="Probe")
        p.fluessigkeit()
        boeschungen(p)
        b = p.boeschungen[0]
        self.assertEqual([x.name for x in p.boeschungen],
                         ["Hang", "Beispiel 17.12", "Baugrube", "Ufer", "Hang im Erdbeben", "Hang ohne Ende",
                          "Hang ohne Ende im Erdbeben"])
        self.assertEqual((b.kennung, b.name, b.wasser), ("n1", "Hang", p.materialien[0].kennung))
        self.assertEqual([s.knoten for s in b.schichten], [["K1", "K2", "K3", "K4"], ["K5", "K6"]])
        self.assertEqual([w.knoten for w in b.grundwasser], [["K7", "K8", "K3", "K4"]])
        self.assertEqual([(g.kennung, g.knoten, g.r) for g in b.gleitkreise], [("G1", "K9", 12.5)])
        self.assertEqual([(s.kennung, s.verhalten) for s in b.schichten],
                         [("S1", Verhalten.DRAINIERT), ("S2", Verhalten.UNDRAINIERT)])

    def test_die_vorgaben_einer_schicht(self):
        """Seine Zahlen stehen seit 2026-12-18 am Boden; ohne einen gezeichnet, fehlt er ihr."""
        p = Projekt(name="Probe")
        s = p.boeschung("Hang").schicht([(0, 0), (10, 0)])
        self.assertEqual((s.boden, s.verhalten), ("", Verhalten.DRAINIERT))

    def grund(self, **felder):
        """Warum die Böschung mit diesen Werten nicht rechnet -- das Feld weist sie schon ab."""
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, [(0, 0), (10, 0)], **felder)
        a = p.aufbauen(schnell=True)
        with self.assertRaises(ProjektFehler) as fehler:
            a.ziele_von(b.kennung)
        return str(fehler.exception)

    def test_ein_feld_ausserhalb_seiner_grenzen(self):
        """Was am Boden nicht stimmt, sagt er selbst; die Böschung zeigt auf ihn."""
        self.assertEqual(self.grund(phi_k=90.0), "Böschung 'Hang': das Material «BO1» rechnet "
                                                 "nicht – warum, steht bei ihm.")

    def test_feucht_schwerer_als_gesaettigt(self):
        self.assertEqual(self.grund(gamma=22.0, gamma_g=21.0),
                         "Böschung 'Hang': das Material «BO1» rechnet nicht – warum, steht bei ihm.")


class TestAufbau(unittest.TestCase):
    """Was der Beschreibung fehlt, steht in den Meldungen der Böschung; der Rest des Projekts rechnet."""

    def befund(self, p, b):
        a = p.aufbauen(schnell=True)
        loesung = a.werk.loese(*a.materialziele(), *a.ziele_von(b.kennung))
        return loesung.befunde[a.boeschungen[b.kennung].rechnung.id]

    def test_ein_verweis_ins_leere(self):
        """Nur der Verweis, nicht auch «noch keine Schicht»: die Schicht ist ja gezeichnet."""
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, [(0, 0), (10, 0)])
        b.schichten[0].knoten.append("K9")
        bf = self.befund(p, b)
        self.assertEqual([(m.text, m.elemente) for m in bf.meldungen],
                         [("S1 zeigt auf K9 – einen solchen Knoten gibt es nicht.", ("S1",))])
        self.assertFalse(bf.gezeichnet)

    def test_eine_doppelte_kennung(self):
        p = Projekt(name="Probe")
        p.fluessigkeit()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, [(0, 0), (10, 0)])
        b.grundwasserspiegel([(0, -1), (10, -1)])
        b.grundwasserspiegel([(0, -2), (10, -2)])
        b.grundwasser[1].kennung = "W1"
        [m] = self.befund(p, b).meldungen
        self.assertTrue(m.text.startswith("Mehrere Grundwasserspiegel haben die Kennung «W1»"))

    def test_die_herleitung(self):
        p = Projekt(name="Probe")
        p.fluessigkeit()
        boeschungen(p)
        a = p.aufbauen()
        loesung = a.werk.loese(*a.materialziele(), *a.ziele_von("n1"))
        md = als_markdown(loesung, aufbau=a)
        self.assertIn("### Böschung: Hang", md)
        self.assertIn("| S2 | Ton | undrainiert | $19.0$ | $19.5$ | – | – | $40.0$ | "
                      "$2.00 \\ldots 4.00$ |", md)
        self.assertIn("Grundwasserspiegel W1, zwischen y = 5.00 und 6.00 m.", md)
        self.assertIn("| G1 | $16.00$ | $15.00$ | $12.50$ |", md)


class TestDieZeichnung(unittest.TestCase):
    """Die Anfrage `zeichnung` einer Böschung: was die Oberfläche unter die Linien legt."""

    def test_der_hang_des_beispiels(self):
        p = Projekt(name="Probe")
        p.fluessigkeit()
        boeschungen(p)
        u = zeichnung(p, p.boeschungen[0])
        self.assertTrue(u["bereit"])
        # Grau nur, dass der Körper, den das Suchraster fand, an den linken Rand des Schnitts reicht,
        # und dass seine Polygonsuche beim Höchstwert anhielt.
        self.assertEqual([(m["elemente"], m["fehler"], m["text"][:40]) for m in u["meldungen"]],
                         [(["R1"], False, "Der Gleitkörper, den das Suchraster R1 f"),
                          (["R1"], False, "Die Suche des Suchrasters R1 hielt nach ")])
        self.assertEqual([k["name"] for k in u["koerper"]], ["G1", "P1"])
        # Ein Viertel der Höhe von 2 bis 10 m, mindestens 2 m, unter den tiefsten Punkt.
        self.assertEqual(u["unten"], 0.0)
        self.assertEqual([f["schicht"] for f in u["flaechen"]], ["S1", "S2"] * 3)
        self.assertEqual(u["flaechen"][0]["ecken"], [[0, 10], [10, 10], [10, 3.3333333333333335], [0, 4]])

    def test_eine_falsche_zeichnung_ohne_flaechen(self):
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, [(0, 10), (30, 5)])
        boeschungsschicht(p, b, [(5, 4), (30, 2)])
        u = zeichnung(p, b)
        self.assertFalse(u["bereit"])
        self.assertEqual(u["flaechen"], [])
        self.assertEqual([(m["elemente"], m["fehler"]) for m in u["meldungen"]], [(["S2"], True)])

    def test_ein_boden_ohne_festigkeit_zeigt_die_flaechen(self):
        """Der Boden hält die Rechnung an, nicht das Bild."""
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, [(0, 10), (30, 5)], phi_k=0.0, c_k=0.0)
        u = zeichnung(p, b)
        self.assertFalse(u["bereit"])
        self.assertEqual(len(u["flaechen"]), 1)

    def test_ohne_schicht_fehlt_sie_nur(self):
        p = Projekt(name="Probe")
        u = zeichnung(p, p.boeschung("Hang"))
        self.assertEqual([(m["text"], m["fehler"], m["unfertig"]) for m in u["meldungen"]],
                         [(KEINE_SCHICHT, False, True)])

    def test_ohne_wasser_fehlt_es_nur(self):
        """
        Grau, und die Zeichnung kommt doch: bis 2026-12-03 wies der Dienst
        sie ab, sobald das Wasser fehlte. Ein Beton als Wasser ist falsch, rot.
        """
        p = Projekt.neu("Probe")
        boeschungen(p)
        b = next(b for b in p.boeschungen if b.grundwasser)
        for wasser, text, falsch in (("", "Wasser: noch kein Material gewählt.", False),
                                     ("b1", "Wasser: «C25/30» ist keine Flüssigkeit.", True)):
            b.wasser = wasser
            u = zeichnung(p, b)
            self.assertFalse(u["bereit"])
            self.assertEqual([(m["text"], m["fehler"], m["unfertig"]) for m in u["meldungen"]],
                             [(text, falsch, not falsch)])
            self.assertEqual((u["flaechen"], u["koerper"]), ([], []))


if __name__ == "__main__":
    unittest.main()
