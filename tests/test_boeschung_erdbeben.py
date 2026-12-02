"""
tests/test_boeschung_erdbeben.py -- rasche Absenkung und Erdbeben einer Böschung (Schritt 15f).

Gegen Handrechnungen: der Porenwasserdruck nach einer raschen Absenkung --
unter der Böschung vom Gelände an, unter der Krone vom Spiegel davor, vor
dem Fuss vom abgesenkten --, der Beiwert k_h nach SIA 267:2013, Gl. (23),
was die Ersatzkraft treibt -- nach Janbu Σ A, am Kreis Σ A · a_A / R --,
wie sie nach Fellenius die Normalkraft ändert, wo sie am Boden angreift
und die Lastfälle. Dazu die Meldungen der Zeichnung, die Herleitung und
die Beispiele des Prüfprojekts.
"""

import math
import unittest
from dataclasses import replace

from opencivil.bericht.markdown import als_markdown
from opencivil.boeschung import erdbeben
from opencivil.boeschung.erdbeben import Erdbebenwahl, Ersatzkraft, Verhaltensbeiwert
from opencivil.boeschung.lamellen import Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import (
    Boden, Boeschung, Gleitkreis, Last, Lastart, Linie, Schicht, Wand, Wandwiderstand,
)
from opencivil.boeschung.pruefen import zeichnung_pruefen
from opencivil.boeschung.rechner import Rechner
from opencivil.boeschung.verfahren import Lamellenverfahren, Teilfaktoren, erdbebenkraefte, sicherheit, treibend
from opencivil.erdbeben.ersatzkraft import Baugrundklasse, Bauwerksklasse, Erdbebenzone
from opencivil.projekt import Projekt
from opencivil.projekt.beispiele_boeschung import boeschungen
from opencivil.web import dienst
from opencivil.web.boeschungsdaten import katalog

FELLENIUS, JANBU = Lamellenverfahren.FELLENIUS, Lamellenverfahren.JANBU

#: Ein Ufer 1 : 3 in Sand, der See auf y = 7 m, rasch auf 1 m abgesenkt.
SAND = Boden(19.0, 20.0, phi_k=32.0, c_k=4.0)
GELAENDE = Linie("S1", ((-10, 8), (0, 8), (24, 0), (36, 0)))
SEE = Linie("W1", ((-10, 7), (36, 7)))
TIEF = Linie("AS1", ((-10, 1), (36, 1)))
UFER = Boeschung((Schicht(GELAENDE, SAND),), (SEE,), absenkung=(TIEF,))

#: Ein Hang 1 : 1.5, 10 m hoch, mit 10 kPa veränderlich auf der Krone und dem Grundwasser auf
#: y = 2 m: vor dem Fuss steht es über dem Gelände.
HANG = Boeschung((Schicht(Linie("S1", ((-15, 10), (0, 10), (15, 0), (30, 0))),
                          Boden(20.0, 21.0, phi_k=32.0, c_k=8.0)),),
                 (Linie("W1", ((-15, 2), (30, 2))),),
                 lasten=(Last("L1", -10.0, -2.0, 10.0, Lastart.VERAENDERLICH),))
KREIS = Gleitkreis("G1", (8, 18), 18.0)
POLYGON = Linie("P1", ((-6, 10), (-1, 3), (12, -0.5), (17, 0)))

#: Bemessung nach Tabelle 1 im Erdbeben: die veränderlichen Lasten ψ_2 = 0.6-fach, k_h = 0.1.
STATISCH = Teilfaktoren(1.2, 1.5, 1.5, 0.6)
BEBEN = replace(STATISCH, k_h=0.1)


def koerper(b, flaeche, gamma_w=10.0) -> Gleitkoerper:
    """Der Gleitkörper, den die Fläche schneidet."""
    k = gleitkoerper(b, flaeche, gamma_w)
    if not isinstance(k, Gleitkoerper):
        raise AssertionError(f"Die Fläche {flaeche} {k}.")
    return k


def spiegel_danach(x: float) -> float:
    """Wo das Wasser im Boden des Ufers nach der Absenkung steht: min(7; max(1; Gelände))."""
    return min(7.0, max(1.0, UFER.gelaende(x)))


class TestAbsenkung(unittest.TestCase):
    """Nach der Absenkung gilt der Porenwasserdruck vom Gelände an, zwischen den Spiegeln."""

    def test_der_spiegel_folgt_dem_gelaende(self):
        """Unter der Krone vom alten Spiegel, unter der Böschung vom Gelände, vor dem Fuss vom neuen."""
        self.assertAlmostEqual(UFER.wasserspiegel(-5.0), 7.0)
        self.assertAlmostEqual(UFER.wasserspiegel(6.0), 6.0)
        self.assertAlmostEqual(UFER.wasserspiegel(30.0), 1.0)
        ohne = replace(UFER, absenkung=())
        self.assertAlmostEqual(ohne.wasserspiegel(6.0), 7.0)

    def test_porenwasserdruck_und_wasser_ueber_dem_gelaende(self):
        """u = γ_w · (y_w − y) unter der Gleitfläche; über dem Gelände steht nur noch Wasser bis 1 m."""
        k = koerper(UFER, Gleitkreis("G2", (20, 12), 12.5))
        for l in k.lamellen:
            self.assertAlmostEqual(l.u, 10.0 * max(0.0, spiegel_danach(l.x) - l.y), places=9)
            self.assertAlmostEqual(l.wasser, 10.0 * max(0.0, 1.0 - UFER.gelaende(l.x)) * l.b, places=9)
        self.assertGreater(k.lamellen[-1].wasser, 0.0)
        # Ein Punkt der Böschung bei x = 6 m, 4 m unter dem Gelände: 40 kPa statt 50 kPa vorher.
        self.assertAlmostEqual(10.0 * (spiegel_danach(6.0) - 2.0), 40.0)

    def test_ohne_grundwasser_grau(self):
        b = replace(UFER, grundwasser=())
        [m] = zeichnung_pruefen(b)
        self.assertFalse(m.fehler)
        self.assertTrue(m.unfertig)
        self.assertTrue(m.text.startswith("Die Absenkung AS1 braucht einen Grundwasserspiegel"))
        self.assertEqual(m.elemente, ("AS1",))

    def test_ueber_dem_grundwasser_rot(self):
        b = replace(UFER, absenkung=(Linie("AS1", ((-10, 7.5), (36, 1))),))
        [m] = zeichnung_pruefen(b)
        self.assertTrue(m.fehler)
        self.assertEqual(m.text, "Die Absenkung AS1 liegt bei x = −10.00 m über dem Grundwasserspiegel W1 – nach "
                                 "einer Absenkung steht das Wasser tiefer, nirgends höher.")

    def test_eine_genuegt(self):
        b = replace(UFER, absenkung=(TIEF, Linie("AS2", ((-10, 2), (36, 2)))))
        self.assertEqual([m.text for m in zeichnung_pruefen(b)], ["Eine Absenkung genügt: AS2 ist eine zu viel."])


class TestErdbeben(unittest.TestCase):
    """Die Ersatzkraft A = k_h · G_k, waagrecht, und was sie am Gleitkörper treibt."""

    def test_k_h_nach_gl_23(self):
        """Zone Z2, Baugrund C, BWK II, q_a = q_h = 1.5: k_h = 1.2 · 1.0 · 1.45 / (10 · 1.5 · 1.5)."""
        wahl = Erdbebenwahl(Erdbebenzone.Z2, Baugrundklasse.C, Bauwerksklasse.II, Verhaltensbeiwert.Q_15)
        self.assertAlmostEqual(Ersatzkraft(wahl, 1.5, 0.6).k_h, 1.2 * 1.0 * 1.45 / (10.0 * 1.5 * 1.5))
        self.assertAlmostEqual(Ersatzkraft(replace(wahl, q_a=Verhaltensbeiwert.Q_20), 1.0, 0.6).k_h,
                               1.2 * 1.0 * 1.45 / (10.0 * 2.0 * 1.0))

    def test_ohne_das_wasser_ueber_dem_gelaende(self):
        """A = k_h · (G + V − Wasser + ψ_2 · Q): das Wasser vor dem Fuss schwingt nicht mit."""
        k = koerper(HANG, POLYGON)
        nass = [l for l in k.lamellen if l.wasser > 0.0]
        self.assertTrue(nass)
        for l, (A, _) in zip(k.lamellen, erdbebenkraefte(k, BEBEN)):
            self.assertAlmostEqual(A, 0.1 * (l.G + l.V - l.wasser + 0.6 * l.Q), places=9)
        self.assertEqual(erdbebenkraefte(k, STATISCH), [(0.0, 0.0)] * len(k.lamellen))

    def test_janbu_treibt_summe_a(self):
        """Nach Janbu treibt A waagrecht: E wächst um Σ A."""
        k = koerper(HANG, POLYGON)
        summe = sum(0.1 * (l.G + l.V - l.wasser + 0.6 * l.Q) for l in k.lamellen)
        self.assertAlmostEqual(treibend(k, JANBU, BEBEN) - treibend(k, JANBU, STATISCH), summe, places=9)

    def test_kreis_treibt_mit_hebelarm(self):
        """
        Am Kreis treibt A mit ihrem Moment um den Mittelpunkt: k_h · G im
        Schwerpunkt des Bodens, die Lasten am Gelände -- Σ A · (y_M − y_A) / R.
        """
        k = koerper(HANG, KREIS)
        summe = sum(0.1 * l.G * (18.0 - (l.y + l.schwerpunkt * l.h))
                    + 0.1 * (l.V - l.wasser + 0.6 * l.Q) * (18.0 - (l.y + l.h)) for l in k.lamellen) / 18.0
        self.assertAlmostEqual(treibend(k, FELLENIUS, BEBEN) - treibend(k, FELLENIUS, STATISCH), summe, places=9)

    def test_der_schwerpunkt_des_bodens(self):
        """
        10 m Boden über der Sohle, die unteren 2 m gesättigt: 2 · 21 = 42 kN/m² im Mittel 1 m hoch,
        8 · 20 = 160 kN/m² im Mittel 6 m hoch -- der Schwerpunkt 1002 / 202 m über der Sohle.
        """
        b = Boeschung((Schicht(Linie("S1", ((-5, 10), (15, 10))), Boden(20.0, 21.0, phi_k=30.0)),),
                      (Linie("W1", ((-5, 2), (15, 2))),))
        k = koerper(b, Linie("P1", ((-1, 10), (0, 0), (10, 0), (11, 10))))
        mitte = k.lamelle_bei(5.0)
        self.assertAlmostEqual(mitte.h, 10.0)
        self.assertAlmostEqual(mitte.schwerpunkt, 1002.0 / 202.0 / 10.0, places=9)

    def test_fellenius_mindert_die_normalkraft(self):
        """R_i = c · Δl + ((G + V) · cos α − A · sin α − u · Δl) · tan φ, mit den Bemessungswerten."""
        k = koerper(HANG, KREIS)
        s = sicherheit(k, FELLENIUS, BEBEN)
        c, tan_phi = 8.0 / 1.5, math.tan(math.radians(32.0)) / 1.2
        for l, a in zip(k.lamellen, s.anteile):
            A = 0.1 * (l.G + l.V - l.wasser + 0.6 * l.Q)
            dl = l.b / math.cos(l.alpha)
            normal = (l.G + l.V + 0.6 * l.Q) * math.cos(l.alpha) - A * math.sin(l.alpha) - l.u * dl
            self.assertAlmostEqual(a.R, c * dl + max(0.0, normal) * tan_phi, places=9)

    def test_der_widerstand_bleibt_bei_bishop(self):
        """Bishop hält jede Lamelle lotrecht im Gleichgewicht: mit gleichem F derselbe Widerstand je Lamelle."""
        k = koerper(HANG, KREIS)
        ohne, mit = (sicherheit(k, Lamellenverfahren.BISHOP, f) for f in (STATISCH, BEBEN))
        self.assertLess(mit.F, ohne.F)
        self.assertAlmostEqual(mit.R, mit.F * mit.E, places=6)


class TestLastfaelle(unittest.TestCase):
    """Ohne und im Erdbeben, je mit und ohne die veränderlichen Lasten -- das kleinste F zählt."""

    WAHL = Erdbebenwahl(Erdbebenzone.Z2, Baugrundklasse.C, Bauwerksklasse.II, Verhaltensbeiwert.Q_15)

    def faelle(self, b, psi_2=0.6):
        e = Ersatzkraft(self.WAHL, 1.5, psi_2)
        r = Rechner(b, 10.0, Teilfaktoren(1.2, 1.5, 1.5, 1.3), e)
        return r, e.k_h

    def test_vier_mit_veraenderlichen(self):
        r, k_h = self.faelle(HANG)
        self.assertEqual([(f.gamma_Q, f.k_h) for f in r.faelle], [(1.3, 0.0), (0.0, 0.0), (0.6, k_h), (0.0, k_h)])
        self.assertEqual([r.lastfall(f) for f in r.faelle], [
            "ohne Erdbeben, mit den veränderlichen Lasten γ_Q-fach",
            "ohne Erdbeben, ohne die veränderlichen Lasten",
            "im Erdbeben, mit den veränderlichen Lasten ψ_2-fach",
            "im Erdbeben, ohne die veränderlichen Lasten"])

    def test_zwei_ohne_veraenderliche(self):
        r, k_h = self.faelle(replace(HANG, lasten=()))
        self.assertEqual([f.k_h for f in r.faelle], [0.0, k_h])
        self.assertEqual([r.lastfall(f) for f in r.faelle], ["ohne Erdbeben", "im Erdbeben"])

    def test_drei_mit_psi_null(self):
        r, k_h = self.faelle(HANG, psi_2=0.0)
        self.assertEqual([(f.gamma_Q, f.k_h) for f in r.faelle], [(1.3, 0.0), (0.0, 0.0), (0.0, k_h)])

    def test_ohne_erdbeben_wie_bisher(self):
        r = Rechner(HANG, 10.0, Teilfaktoren(1.2, 1.5, 1.5, 1.3))
        self.assertEqual([r.lastfall(f) for f in r.faelle],
                         ["mit den veränderlichen Lasten γ_Q-fach", "ohne die veränderlichen Lasten"])
        self.assertEqual(Rechner(replace(HANG, lasten=()), 10.0, STATISCH).lastfall(STATISCH), "")

    def test_charakteristisch_im_selben_lastfall(self):
        """Im Erdbeben bleiben ψ_2 und k_h; ohne zählen die veränderlichen Lasten 1.0-fach."""
        self.assertEqual(Teilfaktoren(1.2, 1.5, 1.5, 0.6, k_h=0.07).charakteristisch(),
                         Teilfaktoren(1.0, 1.0, 1.0, 0.6, k_h=0.07))
        c = Teilfaktoren(1.2, 1.5, 1.5, 1.3).charakteristisch()
        self.assertEqual((c.gamma_phi, c.gamma_c, c.gamma_cu, c.gamma_Q, c.k_h), (1.0, 1.0, 1.0, 1.0, 0.0))


class TestHinweise(unittest.TestCase):
    """Den Erdwiderstand vor einer Wand mindert das Werkzeug im Erdbeben nicht -- grau an ihr."""

    def test_nur_wo_er_gerechnet_wird(self):
        gerechnet = Wand("WA1", (0, 10), (0, 0))
        von_hand = Wand("WA2", (5, 10), (5, 0), widerstand=Wandwiderstand.VON_HAND, R_d=50.0)
        [m] = erdbeben.hinweise(replace(HANG, waende=(gerechnet, von_hand)))
        self.assertFalse(m.fehler or m.unfertig)
        self.assertEqual(m.elemente, ("WA1",))
        self.assertIn("vor der Wand WA1", m.text)
        self.assertIn("SIA 267:2013, 7.5.3.4", m.text)


class TestPruefprojekt(unittest.TestCase):
    """Das Ufer nach der Absenkung und der Hang im Erdbeben aus «Jeder Nachweis»."""

    @classmethod
    def setUpClass(cls):
        cls.p = Projekt(name="Probe")
        cls.p.fluessigkeit()
        boeschungen(cls.p)

    def uebersicht(self, name):
        b = next(b for b in self.p.boeschungen if b.name == name)
        return b, dienst.ANFRAGEN["boeschung_zeichnung"]({"projekt": self.p.als_dict(),
                                                          "kennung": b.kennung})["uebersicht"]

    def test_das_ufer(self):
        """Nach der Absenkung F = 1.22 -- ohne sie wären es 2.18."""
        _, u = self.uebersicht("Ufer")
        self.assertEqual(u["meldungen"], [])
        [g1] = u["koerper"]
        self.assertAlmostEqual(g1["F"], 1.216, delta=0.001)
        self.assertIsNone(g1["massgebend"])

    def test_der_hang_im_erdbeben(self):
        """Der Kreis 1.30 und das Polygon 1.20, beide im Erdbeben mit den veränderlichen Lasten."""
        _, u = self.uebersicht("Hang im Erdbeben")
        g1, p1 = u["koerper"]
        self.assertAlmostEqual(g1["F"], 1.296, delta=0.001)
        self.assertAlmostEqual(p1["F"], 1.199, delta=0.001)
        self.assertEqual(g1["massgebend"], "im Erdbeben, mit den veränderlichen Lasten ψ_2-fach")

    def test_herleitung(self):
        a = self.p.aufbauen()
        md = {b.name: als_markdown(a.werk.loese(*a.materialziele(), *a.ziele_von(b.kennung)), aufbau=a)
              for b in self.p.boeschungen[3:5]}
        self.assertIn("Grundwasserspiegel W1, auf y = 7.00 m. Rasch abgesenkt auf AS1, auf y = 1.00 m: Das freie "
                      "Wasser sinkt bis dorthin", md["Ufer"])
        hang = md["Hang im Erdbeben"]
        self.assertIn("Vier Lastfälle – ohne Erdbeben, mit den veränderlichen Lasten γ\\_Q-fach: F = 1.51; "
                      "ohne Erdbeben, ohne die veränderlichen Lasten: F = 1.59; im Erdbeben, mit den "
                      "veränderlichen Lasten ψ\\_2-fach: F = 1.30; im Erdbeben, ohne die veränderlichen "
                      "Lasten: F = 1.32. Es zählt der ungünstigste, im Erdbeben, mit den veränderlichen Lasten "
                      "ψ\\_2-fach; für ihn gelten die Zahlen hier.", hang)
        self.assertIn(r"\cdot 1.5 \cdot 1.5} = 0.077", hang)
        self.assertIn("Treibende Scherkräfte, Summe der Spalte (G + V) · sin α und der Spalte A · a\\_A / R", hang)
        self.assertIn("k_h = 0.077 \\quad \\psi_2 = 0.60", hang)

    def test_katalog(self):
        k = katalog()
        self.assertEqual([s["wert"] for s in k["erdbeben"]], ["ohne", "mit"])
        self.assertEqual([s["wert"] for s in k["verhaltensbeiwerte"]], ["1.0", "1.5", "2.0"])


if __name__ == "__main__":
    unittest.main()
