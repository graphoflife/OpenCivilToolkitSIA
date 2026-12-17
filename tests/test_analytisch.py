"""
Das Balkensystem analytisch (:mod:`opencivil.analytisch`), gerechnet: die
Faelle des Lehrbuchs als genaue Formeln, die Gegenprobe mit dem
Balkensystem mit Zahlen und die Meldungen. Ohne Einheiten steht q fuer
q·L, ein Moment ``q/8`` ist also qL²/8 (:mod:`opencivil.analytisch.rechnung`).
"""

import math
import unittest
from fractions import Fraction as F

from opencivil.algebra import Polynom, Quotient, wurzel
from opencivil.analytisch import modell as am
from opencivil.analytisch.modell import (
    Kombination, Knoten, Knotenlast, Lager, Lagerverschiebung, Lastart, Lastbezug, Lastfall,
    Lastrichtung, Stab, Stablast, Steifigkeitsbezug, System, Vereinfachung,
)
from opencivil.analytisch.rechnung import ALPHA, KAPPA, anteil, rechnen, zahlwert
from opencivil.analytisch.verlauf import GenauesPolynom, bei, knotenlasten
from opencivil.stabwerk import eben
from opencivil.stabwerk import stab as st
from opencivil.stabwerk import system as kern
from opencivil.stabwerk.art import EBENE
from opencivil.stabwerk.modell import FEST, FREI, Halt, feder
from opencivil.stabwerk.verlauf import verlaeufe

q, F_ = Polynom.variable("q"), Polynom.variable("F")
alpha, kappa = Polynom.variable(ALPHA), Polynom.variable(KAPPA)
W2, W3 = wurzel(2), wurzel(3)


def gelenkig(name, knoten):
    return Lager(name, knoten, x=FEST, z=FEST)


def rolle(name, knoten):
    return Lager(name, knoten, z=FEST)


def eingespannt(name, knoten):
    return Lager(name, knoten, x=FEST, z=FEST, phi=FEST)


def linienlast(stab_, a=1, b=None, **felder):
    return Stablast(stab_, Lastart.LINIENLAST, F(a), None if b is None else F(b), **felder)


def system(knoten, staebe, lager, *lasten, **mehr):
    return System(knoten=[Knoten(n, F(x), F(z)) for n, x, z in knoten], staebe=staebe,
                  lager=lager, lastfaelle=[Lastfall("LF1", list(lasten))], **mehr)


def balken(*lager, laenge=1):
    return [("A", 0, 0), ("B", laenge, 0)], [Stab("S1", "A", "B")], list(lager)


class Rechnung(unittest.TestCase):
    def gerechnet(self, s):
        e = rechnen(s)
        self.assertTrue(e.gueltig, [m.text for m in e.meldungen])
        for f in e.faelle:
            self.assertTrue(all(not w for w in f.gleichgewicht), f"Gleichgewicht in {f.name}")
        return e

    def M(self, e, stab_, x, fall="LF1", links=False):
        return bei(e.fall(fall).verlaeufe[stab_], x, links).M(x)


class TestLehrbuch(Rechnung):
    """Die Faelle, die man von Hand kennt -- genau, nicht auf Stellen."""

    def test_einfacher_balken(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        e = self.gerechnet(system(knoten, staebe, lager, linienlast("S1")))
        f = e.fall("LF1")
        self.assertEqual(self.M(e, "S1", F(1, 2)), Quotient(q / 8))
        self.assertEqual(f.verlaeufe["S1"][0].w(F(1, 2)), Quotient(q * F(5, 384)))
        self.assertEqual(f.lagerkraefte["A"], (0, Quotient(q / 2), 0))
        self.assertEqual(f.verschiebungen["B"][2], Quotient(q / 24))

    def test_kragarm(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"))
        e = self.gerechnet(system(knoten, staebe, lager, Knotenlast("B", Fz=F(-1))))
        ux, uz, phi = e.fall("LF1").verschiebungen["B"]
        self.assertEqual((uz, phi), (Quotient(-F_ / 3), Quotient(-F_ / 2)))
        self.assertEqual(e.fall("LF1").lagerkraefte["A"], (0, Quotient(F_), Quotient(F_)))

    def test_beidseits_eingespannt(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"), eingespannt("LB", "B"))
        e = self.gerechnet(system(knoten, staebe, lager, linienlast("S1")))
        self.assertEqual(self.M(e, "S1", 0), Quotient(-q / 12))
        self.assertEqual(self.M(e, "S1", F(1, 2)), Quotient(q / 24))

    def test_einseitig_eingespannt(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"), rolle("LB", "B"))
        e = self.gerechnet(system(knoten, staebe, lager, linienlast("S1")))
        self.assertEqual(self.M(e, "S1", 0), Quotient(-q / 8))
        self.assertEqual(self.M(e, "S1", F(5, 8)), Quotient(q * F(9, 128)))

    def test_zweifeldtraeger_ueber_einen_stab(self):
        # Der Knoten B liegt auf dem Stab und teilt ihn.
        e = self.gerechnet(system([("A", 0, 0), ("B", 1, 0), ("C", 2, 0)], [Stab("S1", "A", "C")],
                                  [gelenkig("LA", "A"), rolle("LB", "B"), rolle("LC", "C")],
                                  linienlast("S1")))
        self.assertEqual(self.M(e, "S1", 1), Quotient(-q / 8))
        self.assertEqual(e.fall("LF1").lagerkraefte["B"][1], Quotient(q * F(5, 4)))
        self.assertEqual(len(e.teilstaebe), 2)

    def test_dreieckslast(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        e = self.gerechnet(system(knoten, staebe, lager, linienlast("S1", 0, 1)))
        stelle = 1 / W3
        self.assertEqual(self.M(e, "S1", stelle), Quotient(q * (W3 / 27)))
        self.assertEqual(bei(e.fall("LF1").verlaeufe["S1"], stelle).V(stelle), 0)

    def test_lagerverschiebung_beidseits_eingespannt(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"), eingespannt("LB", "B"))
        c = F(1, 1000)
        e = self.gerechnet(system(knoten, staebe, lager, Lagerverschiebung("B", uz=-c)))
        # M = 6·EI·Δ/L² mit Δ = c·L: ohne Einheiten 6c, in EI/L.
        self.assertEqual(self.M(e, "S1", 0), Quotient(-6 * c))
        self.assertEqual(e.fall("LF1").verschiebungen["B"][1], Quotient(-c))
        self.assertEqual(anteil(self.M(e, "S1", 0), ""), Quotient(-6 * c))

    def test_gerbertraeger(self):
        e = self.gerechnet(system(
            [("A", 0, 0), ("B", 1, 0), ("G", F(3, 2), 0), ("C", 2, 0)],
            [Stab("S1", "A", "G", gelenk_b=True), Stab("S2", "G", "C")],
            [gelenkig("LA", "A"), rolle("LB", "B"), rolle("LC", "C")],
            linienlast("S1"), linienlast("S2")))
        f = e.fall("LF1")
        self.assertEqual(self.M(e, "S1", F(3, 2)), 0)
        self.assertEqual(self.M(e, "S1", 1), Quotient(-q / 8 - q / 8))
        self.assertEqual([f.lagerkraefte[n][1] for n in ("A", "B", "C")],
                         [Quotient(q / 4), Quotient(q * F(3, 2)), Quotient(q / 4)])

    def test_strebe_unter_45_grad(self):
        e = self.gerechnet(system(
            [("A", 0, 0), ("B", 1, 0), ("C", 0, -1)],
            [Stab("S1", "A", "B", gelenk_a=True), Stab("S2", "C", "B", gelenk_a=True, gelenk_b=True)],
            [gelenkig("LA", "A"), gelenkig("LC", "C")], Knotenlast("B", Fz=F(-1))))
        f = e.fall("LF1")
        # Die Strebe drueckt mit √2·F, der Riegel zieht mit F.
        self.assertEqual(f.verlaeufe["S2"][0].N(0), Quotient(-W2 * F_))
        self.assertEqual(f.verlaeufe["S1"][0].N(0), Quotient(F_))
        self.assertEqual(f.verlaeufe["S2"][0].x1, W2)
        self.assertEqual(f.verschiebungen["B"][0], Quotient(F_, alpha))
        self.assertEqual(f.verschiebungen["B"][1], Quotient(-(1 + 2 * W2) * F_, alpha))
        self.assertEqual(f.verschiebungen["A"][2], None)

    def test_federlager(self):
        knoten, staebe, _ = balken()
        e = self.gerechnet(system(knoten, staebe, [eingespannt("LA", "A"), Lager("LB", "B", z=feder(F(1)))],
                                  Knotenlast("B", Fz=F(-1))))
        self.assertEqual(e.fall("LF1").verschiebungen["B"][1], Quotient(-F_, kappa + 3))

    def test_rahmen_mit_dehnstarren_staeben(self):
        # Fuss eingespannt, Stiel und Riegel gleich steif: Mo = 2FL/7, Mu = 3FL/14.
        e = self.gerechnet(system(
            [("A", 0, 0), ("B", 0, 1), ("C", 1, 1), ("D", 1, 0)],
            [Stab(n, a, b, EA=None) for n, a, b in (("S1", "A", "B"), ("S2", "B", "C"), ("S3", "C", "D"))],
            [eingespannt("LA", "A"), eingespannt("LD", "D")], Knotenlast("B", Fx=F(1))))
        f = e.fall("LF1")
        self.assertEqual(f.lagerkraefte["A"][2], Quotient(F_ * F(2, 7)))
        self.assertEqual(self.M(e, "S2", 0), Quotient(F_ * F(3, 14)))
        self.assertEqual(f.verschiebungen["B"][0], Quotient(F_ * F(5, 84)))
        self.assertEqual(f.verschiebungen["B"][0], f.verschiebungen["C"][0])
        self.assertTrue(e.unendlich)

    def test_biegestarrer_riegel(self):
        # Ein unendlich biegesteifer Riegel: die Stiele sind oben eingespannt, M = F·L/4 je Stiel.
        e = self.gerechnet(system(
            [("A", 0, 0), ("B", 0, 1), ("C", 1, 1), ("D", 1, 0)],
            [Stab("S1", "A", "B", EA=None), Stab("S2", "B", "C", EI=None, EA=None),
             Stab("S3", "C", "D", EA=None)],
            [eingespannt("LA", "A"), eingespannt("LD", "D")], Knotenlast("B", Fx=F(1))))
        f = e.fall("LF1")
        self.assertEqual(f.lagerkraefte["A"][2], Quotient(F_ / 4))
        self.assertEqual(f.verschiebungen["B"], (Quotient(F_ / 24), 0, 0))


class TestVereinfachen(Rechnung):
    """Vereinfacht ist dasselbe wie allgemein, die Verhaeltnisse eingesetzt."""

    def rahmen(self, vereinfachung):
        return system([("A", 0, 0), ("B", 0, 1), ("C", 1, 1), ("D", 1, 0)],
                      [Stab("S1", "A", "B"), Stab("S2", "B", "C", EI=F(2)), Stab("S3", "C", "D")],
                      [eingespannt("LA", "A"), Lager("LD", "D", x=FEST, z=FEST, phi=feder(F(3)))],
                      linienlast("S2"), Knotenlast("B", Fx=F(1)), Stablast("S2", Lastart.MOMENT, F(1), von=F(1, 3)),
                      vereinfachung=vereinfachung)

    def test_in_EI_und_q(self):
        allgemein = self.gerechnet(self.rahmen(Vereinfachung()))
        v = Vereinfachung(Steifigkeitsbezug.EI, Lastbezug.Q, ea=F(500), k_phi=F(7), f=F(2), m=F(1, 3))
        einfach = self.gerechnet(self.rahmen(v))
        werte = {ALPHA: F(500), "κ_φ": F(7), "F": 2 * q, "M": q / 3}
        for name in ("B", "C"):
            for a, b in zip(allgemein.fall("LF1").verschiebungen[name],
                            einfach.fall("LF1").verschiebungen[name]):
                self.assertEqual(a.einsetzen(werte), b)
        self.assertEqual(self.M(allgemein, "S2", F(1, 2)).einsetzen(werte),
                         self.M(einfach, "S2", F(1, 2)))

    def test_in_F(self):
        v = Vereinfachung(Steifigkeitsbezug.EA, Lastbezug.F, f=F(4))
        e = self.gerechnet(self.rahmen(v))
        self.assertEqual(self.M(e, "S2", F(1, 2)).variablen, {"F"})


class TestKombination(Rechnung):
    def test_beiwerte(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        s = system(knoten, staebe, lager, linienlast("S1"),
                   kombinationen=[Kombination("K", {"LF1": F(3, 2)})])
        e = self.gerechnet(s)
        self.assertEqual(self.M(e, "S1", F(1, 2), fall="K"), Quotient(q * F(3, 16)))
        self.assertTrue(e.fall("K").kombination)


class TestMeldungen(unittest.TestCase):
    def meldungen(self, s):
        e = rechnen(s)
        self.assertFalse(e.faelle)
        return [m.text for m in e.meldungen]

    def test_beweglich(self):
        knoten, staebe, lager = balken(rolle("LA", "A"), rolle("LB", "B"))
        e = rechnen(system(knoten, staebe, lager, linienlast("S1")))
        self.assertFalse(e.gueltig)
        self.assertEqual(e.beweglich, ["A", "B"])
        self.assertIn("beweglich", e.meldungen[0].text)

    def test_moment_an_gelenken(self):
        s = system([("A", 0, 0), ("B", 1, 0), ("C", 2, 0)],
                   [Stab("S1", "A", "B", gelenk_b=True), Stab("S2", "B", "C", gelenk_a=True)],
                   [eingespannt("LA", "A"), rolle("LB", "B"), eingespannt("LC", "C")],
                   Knotenlast("B", M=F(1)))
        self.assertIn("nichts nimmt es auf", self.meldungen(s)[0])

    def test_verschiebung_ohne_lager(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        s = system(knoten, staebe, lager, Lagerverschiebung("B", ux=F(1, 1000)))
        self.assertIn("hält kein Lager in dieser Richtung", self.meldungen(s)[0])

    def test_laenge_null_und_fehlender_knoten(self):
        s = system([("A", 0, 0), ("B", 0, 0)], [Stab("S1", "A", "B"), Stab("S2", "A", "X")], [])
        texte = self.meldungen(s)
        self.assertIn("die Länge null", texte[0])
        self.assertIn("«X» fehlt", texte[1])

    def test_last_ausserhalb(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        s = system(knoten, staebe, lager, linienlast("S1", von=F(1, 2), bis=F(3, 2)))
        self.assertIn("möglich ist 0 bis 1", self.meldungen(s)[0])

    def test_kreuzen_ist_ein_hinweis(self):
        e = rechnen(system([("A", 0, 0), ("B", 2, 2), ("C", 0, 2), ("D", 2, 0)],
                           [Stab("S1", "A", "B"), Stab("S2", "C", "D")],
                           [eingespannt("LA", "A"), eingespannt("LC", "C")], linienlast("S1")))
        self.assertTrue(e.gueltig)
        self.assertIn("kreuzen sich ohne Knoten", e.meldungen[0].text)


class TestGenau(unittest.TestCase):
    """Die genauen Bausteine gegen die mit Zahlen."""

    def test_knotenlasten_wie_nach_gauss(self):
        L = F(5, 2)
        genau = knotenlasten(L, [st.Strecke(F(1, 2), F(2), 3, -1, F(7, 3), 5, 2, -4),
                                 st.Punkt(F(3, 4), 2, -3, 5)])
        zahlen = st.knotenlasten(2.5, [st.Strecke(0.5, 2.0, 3.0, -1.0, 7 / 3, 5.0, 2.0, -4.0),
                                       st.Punkt(0.75, 2.0, -3.0, 5.0)])
        for a, b in zip(genau, zahlen):
            self.assertAlmostEqual(float(a.konstante()), b, places=12)

    def test_polynom(self):
        p = GenauesPolynom((1, F(1, 2), 3))
        self.assertEqual(p(F(2)), Quotient(14))
        self.assertEqual(p.verschoben(1)(F(3)), p(F(2)))
        self.assertEqual(p.stammfunktion(1)(1), 0)
        self.assertEqual(p.ableitung(), GenauesPolynom((F(1, 2), 6)))
        self.assertEqual((p * GenauesPolynom((0, q))).k[3], Quotient(3 * q))


# ===========================================================================
# Gegenprobe mit dem Balkensystem mit Zahlen
# ===========================================================================

#: Die Zeichen als Zahlen, in N und m -- erfunden.
ZAHLEN = {"L": 2.5, "EI": 3.2e7, "EA": 8.0e9, "k": 4.0e6, "k_φ": 9.0e6, "q": 7.0e3, "F": 1.1e4,
          "M": 1.3e4}

#: So steif ist ∞ in der Gegenprobe: tausendmal das Zeichen.
UNENDLICH = 1e6


def _halt(halt: Halt, k: float) -> Halt:
    return FEST if halt.fest else (feder(float(halt.feder) * k) if halt.feder else FREI)


def mit_zahlen(s: System) -> eben.System:
    """Dasselbe System im Balkensystem mit Zahlen."""
    z = ZAHLEN
    L = z["L"]
    knoten = {k.name: k for k in s.knoten}

    def laenge(stab_):
        a, b = knoten[stab_.a], knoten[stab_.b]
        return L * math.hypot(float(b.x - a.x), float(b.z - a.z))

    staebe = {t.name: t for t in s.staebe}

    def last(l):
        if isinstance(l, Knotenlast):
            return eben.Knotenlast(l.knoten, float(l.Fx) * z["F"], float(l.Fz) * z["F"],
                                   float(l.M) * z["M"])
        if isinstance(l, Lagerverschiebung):
            return eben.Lagerverschiebung(l.knoten, float(l.ux) * L, float(l.uz) * L, float(l.phi))
        zeichen = {Lastart.LINIENLAST: "q", Lastart.EINZELLAST: "F", Lastart.MOMENT: "M"}[l.art]
        ell = laenge(staebe[l.stab])
        return eben.Stablast(l.stab, l.art, float(l.wert_a) * z[zeichen],
                             None if l.wert_b is None else float(l.wert_b) * z[zeichen],
                             l.richtung, float(l.von) * ell,
                             None if l.bis is None else float(l.bis) * ell, l.projiziert)

    return eben.System(
        knoten=[eben.Knoten(k.name, float(k.x) * L, float(k.z) * L) for k in s.knoten],
        staebe=[eben.Stab(t.name, t.a, t.b,
                          EA=z["EA"] * (UNENDLICH if t.EA is None else float(t.EA)),
                          EI=z["EI"] * (UNENDLICH if t.EI is None else float(t.EI)),
                          gelenk_a=t.gelenk_a, gelenk_b=t.gelenk_b) for t in s.staebe],
        lager=[eben.Lager(l.name, l.knoten, _halt(l.x, z["k"]), _halt(l.z, z["k"]),
                          _halt(l.phi, z["k_φ"])) for l in s.lager],
        lastfaelle=[Lastfall(f.name, [last(l) for l in f.lasten]) for f in s.lastfaelle],
        kombinationen=list(s.kombinationen))


class TestGegenprobe(unittest.TestCase):
    """Die Formeln, Zahlen eingesetzt, sind die Ergebnisse des Balkensystems."""

    def vergleiche(self, s: System, toleranz: float = 1e-9) -> None:
        genau = rechnen(s)
        self.assertTrue(genau.gueltig, [m.text for m in genau.meldungen])
        zahlen = kern.rechnen(mit_zahlen(s), EBENE)
        self.assertTrue(zahlen.gueltig, [m.text for m in zahlen.meldungen])
        L = ZAHLEN["L"]
        for fall in genau.faelle:
            nf = zahlen.fall(fall.name)

            def gleich(a, b, gross):
                self.assertLess(abs(a - b), toleranz * max(gross, 1e-30), (fall.name, a, b))

            # Verglichen je Art am Groessten ihrer Art im Fall.
            u_gross = max(abs(v) for n in nf.verschiebungen.values() for v in n[:2])
            phi_gross = max(abs(n[2]) for n in nf.verschiebungen.values())
            for name, werte in fall.verschiebungen.items():
                n = nf.verschiebungen[name]
                for w, v, art, gross in zip(werte, n, ("verschiebung",) * 2 + ("verdrehung",),
                                            (u_gross, u_gross, phi_gross)):
                    if w is not None:
                        gleich(zahlwert(w, art, ZAHLEN), v, gross)
            R_gross = max(abs(v) for r in nf.lagerkraefte.values() for v in r[:2])
            for name, werte in fall.lagerkraefte.items():
                for w, v, art in zip(werte, nf.lagerkraefte[name], ("kraft", "kraft", "moment")):
                    gleich(zahlwert(w, art, ZAHLEN), v, R_gross * (L if art == "moment" else 1))
            for stab_, intervalle in fall.verlaeufe.items():
                verlauf = verlaeufe(nf)[stab_]
                proben = verlauf.proben()
                gross = {g: max(abs(w[g]) for w in proben) for g in ("N", "M_y")}
                gross["u"] = max(math.hypot(w["ux"], w["uz"]) for w in proben)
                for teil in range(9):
                    x = intervalle[-1].x1 * F(teil, 8)
                    i, werte = bei(intervalle, x), verlauf.bei(float(x) * L)
                    gleich(zahlwert(i.M(x), "moment", ZAHLEN), werte["M_y"], gross["M_y"])
                    gleich(zahlwert(i.N(x), "kraft", ZAHLEN), werte["N"], gross["N"])
                    gleich(zahlwert(i.ux(x), "verschiebung", ZAHLEN), werte["ux"], gross["u"])
                    gleich(zahlwert(i.uz(x), "verschiebung", ZAHLEN), werte["uz"], gross["u"])

    def test_rahmen_mit_allem(self):
        # Ein schraeger Stiel, eine Feder, eine Drehfeder, ein Gelenk, Lasten jeder Art.
        s = System(
            knoten=[Knoten(n, F(x), F(z)) for n, x, z in
                    (("A", 0, 0), ("B", F(1, 2), F(3, 2)), ("C", 2, F(3, 2)), ("D", 2, 0),
                     ("E", 3, F(3, 2)))],
            staebe=[Stab("S1", "A", "B"), Stab("S2", "B", "C", EI=F(3, 2), EA=F(2)),
                    Stab("S3", "C", "D", gelenk_b=True), Stab("S4", "C", "E", EI=F(1, 2))],
            lager=[eingespannt("A", "A"), Lager("D", "D", x=FEST, z=FEST, phi=feder(F(2))),
                   Lager("E", "E", z=feder(F(3)), phi=feder(F(1, 2)))],
            lastfaelle=[
                Lastfall("LF1", [linienlast("S2", 1, 3, von=F(1, 4), bis=F(3, 4)),
                                 linienlast("S1", 2, richtung=Lastrichtung.WAAGRECHT),
                                 linienlast("S1", 1, projiziert=True),
                                 linienlast("S4", -1, 2, richtung=Lastrichtung.QUER),
                                 linienlast("S3", 1, richtung=Lastrichtung.LAENGS)]),
                Lastfall("LF2", [Stablast("S2", Lastart.EINZELLAST, F(3), richtung=Lastrichtung.WAAGRECHT, von=F(1, 3)),
                                 Stablast("S1", Lastart.EINZELLAST, F(-2), von=F(2, 3)),
                                 Stablast("S4", Lastart.MOMENT, F(5), von=F(1, 2)),
                                 Knotenlast("C", Fx=F(1), Fz=F(-2), M=F(3))]),
                Lastfall("LF3", [Lagerverschiebung("A", uz=F(-1, 1000), phi=F(1, 500)),
                                 Lagerverschiebung("E", uz=F(-1, 200))]),
            ],
            kombinationen=[Kombination("K", {"LF1": F(3, 2), "LF2": F(1), "LF3": F(1, 2)})])
        self.vergleiche(s)

    def test_vereinfacht_wie_allgemein(self):
        s = System(
            knoten=[Knoten(n, F(x), F(z)) for n, x, z in (("A", 0, 0), ("B", 1, 1), ("C", 2, 1))],
            staebe=[Stab("S1", "A", "B", gelenk_a=True), Stab("S2", "B", "C")],
            lager=[gelenkig("A", "A"), eingespannt("C", "C")],
            lastfaelle=[Lastfall("LF1", [linienlast("S1"), linienlast("S2", 0, 2)])],
            vereinfachung=Vereinfachung(Steifigkeitsbezug.EI, ea=F(ZAHLEN["EA"] * ZAHLEN["L"] ** 2 / ZAHLEN["EI"])))
        self.vergleiche(s)

    def test_unendlich_steif(self):
        s = System(
            knoten=[Knoten(n, F(x), F(z)) for n, x, z in
                    (("A", 0, 0), ("B", 0, 1), ("C", 1, 1), ("D", 1, 0), ("E", 2, 1), ("G", 2, 0))],
            staebe=[Stab("S1", "A", "B", EA=None), Stab("S2", "B", "C", EI=None, EA=None),
                    Stab("S3", "C", "D", EA=None), Stab("S4", "C", "E", EA=None),
                    Stab("S5", "E", "G", gelenk_a=True, EA=None)],
            lager=[eingespannt("A", "A"), gelenkig("D", "D"), eingespannt("G", "G")],
            lastfaelle=[Lastfall("LF1", [Knotenlast("B", Fx=F(1)), linienlast("S4"),
                                         linienlast("S2", 1, 0)])])
        self.vergleiche(s, toleranz=1e-4)


if __name__ == "__main__":
    unittest.main()
