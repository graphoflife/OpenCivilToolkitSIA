"""
Die unendlich lange Böschung, Schritt 15g: ihre Lamelle gegen die Formeln
des Buchs (Kap. 9.1.8 und 9.1.9) -- trocken, mit Wasser bis zur
Oberfläche, mit Kohäsion, undrainiert, im Erdbeben --, was am Hang fehlt
oder nicht stimmt, ihr Eintrag im Projekt, ihre Herleitung und was die
Oberfläche von ihr bekommt.
"""

import math
import unittest

from opencivil.bericht.markdown import als_markdown
from opencivil.boeschung.modell import Boden, Boeschungsart
from opencivil.boeschung.pruefen import hang_pruefen
from opencivil.boeschung.unendlich import Hang, Hangwasser, rechnen, sicherheit
from opencivil.boeschung.verfahren import Teilfaktoren
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Projekt
from opencivil.projekt.beispiele_boeschung import boeschungen
from opencivil.projekt.materialfelder import wirkt
from opencivil.projekt.meldung import ProjektFehler
from opencivil.web import dienst
from opencivil.web.boeschungsdaten import LEER, katalog
from tests.boeden import boeschungsschicht, unendlich_lang

#: Mit charakteristischen Werten der Festigkeit, ohne Erdbeben.
CHARAKTERISTISCH = Teilfaktoren()

#: Die Partialfaktoren nach SIA 267:2013, Tabelle 1.
BEMESSUNG = Teilfaktoren(1.2, 1.5, 1.5, 0.0)

SAND = Boden(20.0, 21.0, phi_k=30.0)


def grad(winkel):
    return math.radians(winkel)


def uebersicht(p, b):
    """Was die Anfrage `zeichnung` der Oberfläche zu einer Böschung gibt."""
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": b.kennung})["zeichnung"]


def hang(p, b):
    """Was der Hang ``b`` ergab: F je Lastfall, im ungünstigsten mit Bemessungswerten."""
    a = p.aufbauen()
    loesung = a.werk.loese(*a.materialziele(), *a.ziele_von(b.kennung))
    return loesung.befunde[a.boeschungen[b.kennung].rechnung.id].ergebnis


class TestLamelle(unittest.TestCase):
    """Eine Lamelle genügt: F gegen die geschlossenen Formeln des Buchs."""

    def test_trocken_wie_im_buch(self):
        """F = tan φ / tan α: bei α = 20° und φ = 30° 1.59."""
        s = sicherheit(Hang(20.0, 3.0, SAND), CHARAKTERISTISCH, 10.0)
        self.assertAlmostEqual(s.F, math.tan(grad(30)) / math.tan(grad(20)))
        self.assertAlmostEqual(s.F, 1.586, delta=0.001)
        self.assertEqual((s.U, s.A), (0.0, 0.0))
        self.assertAlmostEqual(s.G, 3.0 * 20.0)

    def test_wasser_bis_zur_oberflaeche_wie_im_buch(self):
        """F = γ' / γ_g · tan φ / tan α: mit γ_g = 21 kN/m³ 0.83."""
        s = sicherheit(Hang(20.0, 3.0, Boden(21.0, 21.0, phi_k=30.0), t_w=0.0), CHARAKTERISTISCH, 10.0)
        self.assertAlmostEqual(s.F, 11.0 / 21.0 * math.tan(grad(30)) / math.tan(grad(20)))
        self.assertAlmostEqual(s.F, 0.831, delta=0.001)
        self.assertAlmostEqual(s.U, 3.0 * 10.0 * math.cos(grad(20)))

    def test_kohaesion(self):
        """F = tan φ / tan α + c / (γ · t · sin α · cos α), Kap. 9.1.9 auf die Lamelle."""
        b = Boden(19.0, 20.0, phi_k=28.0, c_k=6.0)
        s = sicherheit(Hang(25.0, 2.0, b), CHARAKTERISTISCH, 10.0)
        a = grad(25)
        self.assertAlmostEqual(s.F, math.tan(grad(28)) / math.tan(a) + 6.0 / (19.0 * 2.0 * math.sin(a) * math.cos(a)))

    def test_undrainiert_ohne_wasserdruck(self):
        """R = s_u · Δl, totale Spannungen: das Wasser drückt nicht, es wiegt nur."""
        b = Boden(19.0, 19.5, Verhalten.UNDRAINIERT, s_u=30.0)
        s = sicherheit(Hang(20.0, 3.0, b, t_w=1.0), CHARAKTERISTISCH, 10.0)
        G = 1.0 * 19.0 + 2.0 * 19.5
        self.assertEqual(s.U, 0.0)
        self.assertAlmostEqual(s.G, G)
        self.assertAlmostEqual(s.F, 30.0 / (G * math.sin(grad(20)) * math.cos(grad(20))))

    def test_bemessungswerte(self):
        """tan φ'_k / γ_φ: F(X_d) ist F(X_k) / 1.2, ohne Kohäsion."""
        h = Hang(20.0, 3.0, SAND)
        self.assertAlmostEqual(sicherheit(h, BEMESSUNG, 10.0).F, sicherheit(h, CHARAKTERISTISCH, 10.0).F / 1.2)

    def test_spiegel_unter_der_gleitflaeche_zaehlt_nicht(self):
        h, trocken = Hang(20.0, 3.0, SAND, t_w=4.0), Hang(20.0, 3.0, SAND)
        self.assertEqual((h.z_1, h.z_2), (3.0, 0.0))
        self.assertAlmostEqual(sicherheit(h, CHARAKTERISTISCH, 10.0).F, sicherheit(trocken, CHARAKTERISTISCH, 10.0).F)

    def test_im_erdbeben(self):
        """T = G sin α + A cos α, N = G cos α − A sin α − U, A = k_h · G -- von Hand."""
        b = Boden(20.0, 21.0, phi_k=32.0, c_k=5.0)
        h = Hang(18.0, 2.5, b, t_w=1.5)
        f = Teilfaktoren(1.2, 1.5, 1.5, 0.0, k_h=0.077)
        s = sicherheit(h, f, 10.0)
        a = grad(18)
        G = 1.5 * 20.0 + 1.0 * 21.0
        A, U = 0.077 * G, 1.0 * 10.0 * math.cos(a)
        T, N = G * math.sin(a) + A * math.cos(a), G * math.cos(a) - A * math.sin(a) - U
        R = 5.0 / 1.5 / math.cos(a) + N * math.tan(grad(32)) / 1.2
        self.assertAlmostEqual(s.A, A)
        self.assertAlmostEqual(s.T, T)
        self.assertAlmostEqual(s.N, N)
        self.assertAlmostEqual(s.F, R / T)

    def test_ohne_druck_keine_reibung(self):
        """Hebt das Erdbeben die Lamelle stärker, als sie drückt, ist N null und zählt nur die Kohäsion."""
        b = Boden(20.0, 21.0, phi_k=30.0, c_k=10.0)
        s = sicherheit(Hang(70.0, 1.0, b), Teilfaktoren(k_h=3.0), 10.0)
        self.assertEqual(s.N, 0.0)
        self.assertTrue(s.ohne_reibung)
        self.assertAlmostEqual(s.R, 10.0 / math.cos(grad(70)))


class TestPruefen(unittest.TestCase):
    """Was am Hang fehlt oder falsch ist -- grau, was nur etwas sagt."""

    def test_spiegel_tiefer_als_die_gleitflaeche_grau(self):
        [m] = hang_pruefen(Hang(20.0, 3.0, SAND, t_w=3.0), 10.0)
        self.assertFalse(m.fehler or m.unfertig)
        self.assertEqual(m.text, "Der Grundwasserspiegel liegt mit t_w = 3.00 m nicht über der Gleitfläche in "
                                 "t = 3.00 m: das Wasser zählt nicht, der Hang rechnet wie trocken.")

    def test_ohne_festigkeit_rot(self):
        [m] = hang_pruefen(Hang(20.0, 3.0, Boden(20.0, 21.0, name="Sand")), 10.0)
        self.assertTrue(m.fehler)
        self.assertEqual(m.text, "Der Hang trägt nichts – der Boden «Sand» hat weder "
                                 "Reibungswinkel φ'_k noch Kohäsion c'_k.")
        befund = rechnen(Hang(20.0, 3.0, Boden(20.0, 21.0)), [m], BEMESSUNG, None, 1.0, 10.0)
        self.assertFalse(befund.bereit)
        self.assertIsNone(befund.ergebnis)

    def test_trocken_ohne_meldung(self):
        self.assertEqual(hang_pruefen(Hang(20.0, 3.0, SAND), 0.0), [])


class TestRechnen(unittest.TestCase):
    """Je Lastfall eine Lamelle; es zählt die ungünstigste, dort zur Auskunft mit charakteristischen Werten."""

    def test_ein_lastfall_ohne_erdbeben(self):
        erg = rechnen(Hang(20.0, 3.0, SAND), [], BEMESSUNG, None, 1.0, 10.0).ergebnis
        self.assertEqual(len(erg.lastfaelle), 1)
        self.assertEqual(erg.lastfall(erg.bemessung), "")
        self.assertAlmostEqual(erg.charakteristisch.F, erg.bemessung.F * 1.2)

    def test_der_fall_heisst_hang(self):
        befund = rechnen(Hang(20.0, 3.0, SAND), [], BEMESSUNG, None, 1.0, 10.0)
        self.assertIs(befund.fall("Hang"), befund.ergebnis)
        with self.assertRaises(KeyError):
            befund.fall("G1")


class TestProjekt(unittest.TestCase):
    """Der Eintrag: als Hang rechnet er ohne Zeichnung, und was gezeichnet ist, wartet."""

    def test_die_vorgaben(self):
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        self.assertIs(b.art, Boeschungsart.BELIEBIG)
        h = b.unendlich_lang()
        self.assertIs(b.art, Boeschungsart.UNENDLICH)
        # Der Boden kommt seit 2026-12-18 aus den Materialien; ohne einen fehlt er dem Hang.
        self.assertEqual((h.alpha, h.t, h.grundwasser, h.t_w, h.boden, h.verhalten),
                         (20.0, 3.0, Hangwasser.OHNE, 1.0, "", Verhalten.DRAINIERT))

    def test_wasser_nur_hangparallel(self):
        """Das Wasser wirkt gezeichnet mit einem Spiegel, unendlich lang nur hangparallel."""
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        self.assertFalse(wirkt(b, "wasser"))
        b.grundwasserspiegel([(0, 5), (10, 5)])
        self.assertTrue(wirkt(b, "wasser"))
        unendlich_lang(p, b)
        self.assertFalse(wirkt(b, "wasser"))
        unendlich_lang(p, b, grundwasser="hangparallel")
        self.assertTrue(wirkt(b, "wasser"))

    def test_feld_ausserhalb_seiner_grenzen(self):
        """Das Feld weist die Zahl schon ab, wie bei einer Schicht."""
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        unendlich_lang(p, b, alpha=90.0)
        a = p.aufbauen(schnell=True)
        with self.assertRaises(ProjektFehler) as fehler:
            a.ziele_von(b.kennung)
        self.assertIn("Neigung α muss grösser als null und kleiner als 90° sein", str(fehler.exception))

    def test_ohne_zeichnung_ein_nachweis(self):
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        unendlich_lang(p, b, alpha=20.0, t=3.0, phi_k=30.0)
        u = uebersicht(p, b)
        self.assertTrue(u["bereit"])
        self.assertAlmostEqual(hang(p, b).bemessung.F, math.tan(grad(30)) / 1.2 / math.tan(grad(20)))
        self.assertEqual({k: u[k] for k in LEER if k != "hang"}, {k: v for k, v in LEER.items() if k != "hang"})

    def test_die_zeichnung_wartet(self):
        """Zurück auf «beliebig» rechnet, was gezeichnet ist -- hier noch nichts."""
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, [(0, 10), (10, 10), (20, 5), (30, 5)], phi_k=32.0)
        unendlich_lang(p, b)
        self.assertEqual(len(b.schichten), 1)
        b.art = Boeschungsart.BELIEBIG
        u = uebersicht(p, b)
        self.assertIsNone(u["hang"])
        self.assertTrue(u["flaechen"])
        self.assertEqual({f["schicht"] for f in u["flaechen"]}, {"S1"})

    def test_ohne_wasser_kein_wasser_verlangt(self):
        """Ohne Flüssigkeit im Projekt rechnet ein trockener Hang; ein nasser sagt, was fehlt."""
        p = Projekt(name="Probe")
        b = p.boeschung("Hang")
        unendlich_lang(p, b)
        self.assertNotIn(b.kennung, p.aufbauen(schnell=True).unfertige)
        unendlich_lang(p, b, grundwasser="hangparallel")
        self.assertIn(b.kennung, p.aufbauen(schnell=True).unfertige)


class TestPruefprojekt(unittest.TestCase):
    """Die beiden Hänge ohne Ende aus «Jeder Nachweis»."""

    @classmethod
    def setUpClass(cls):
        cls.p = Projekt(name="Probe")
        cls.p.fluessigkeit()
        boeschungen(cls.p)

    def eintrag(self, name):
        return next(b for b in self.p.boeschungen if b.name == name)

    def test_wie_im_buch(self):
        """Mit charakteristischen Werten 0.83, mit Bemessungswerten 0.69 -- nicht erfüllt."""
        b = self.eintrag("Hang ohne Ende")
        u = uebersicht(self.p, b)
        self.assertEqual(u["meldungen"], [])
        erg = hang(self.p, b)
        self.assertAlmostEqual(erg.charakteristisch.F, 0.831, delta=0.001)
        self.assertAlmostEqual(erg.bemessung.F, 0.692, delta=0.001)
        self.assertEqual((u["hang"]["zustand"], u["hang"]["text"]), (
            "verfehlt", "F = 0.69 mit den Bemessungswerten der Festigkeit, Erfüllungsgrad F / γ_R = 0.69 – "
                        "nicht erfüllt. Mit charakteristischen Werten der Festigkeit F = 0.83."))

    def test_im_erdbeben(self):
        b = self.eintrag("Hang ohne Ende im Erdbeben")
        self.assertAlmostEqual(hang(self.p, b).bemessung.F, 1.188, delta=0.001)
        self.assertIn("Es zählt der Lastfall im Erdbeben.", uebersicht(self.p, b)["hang"]["text"])

    def test_herleitung(self):
        a = self.p.aufbauen()
        md = {name: als_markdown(a.werk.loese(*a.materialziele(), *a.ziele_von(self.eintrag(name).kennung)),
                                 aufbau=a)
              for name in ("Hang ohne Ende", "Hang ohne Ende im Erdbeben")}
        buch = md["Hang ohne Ende"]
        self.assertIn("Zur Auskunft: mit charakteristischen Werten der Festigkeit F = 0.83.", buch)
        self.assertIn("Über dem Grundwasserspiegel z\\_1 = t\\_w = 0.00 m, darunter z\\_2 = t − t\\_w = 3.00 m.", buch)
        self.assertIn("| Hang | 20.0 | 3.00 | 0.00 | 0.69 | 0.83 |", buch)
        self.assertIn("unendlich lange Böschung, Festigkeit mit Bemessungswerten", buch)
        self.assertNotIn("Bishop", buch)
        beben = md["Hang ohne Ende im Erdbeben"]
        self.assertIn("Es zählt der ungünstigere, im Erdbeben; für ihn gelten die Zahlen hier.", beben)
        self.assertIn("Im Erdbeben trägt die Lamelle waagrecht die Ersatzkraft A = k\\_h · G\\_k, hangabwärts", beben)
        self.assertIn(r"A = k_h \cdot G", beben)
        self.assertNotIn(r"\psi_2", beben)


class TestKatalog(unittest.TestCase):

    def test_arten_und_wasser(self):
        k = katalog()
        self.assertEqual([s["wert"] for s in k["arten"]], ["beliebig", "unendlich"])
        self.assertEqual([s["wert"] for s in k["hangwasser"]], ["ohne", "hangparallel"])


if __name__ == "__main__":
    unittest.main()
