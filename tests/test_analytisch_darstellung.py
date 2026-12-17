"""
Das Balkensystem analytisch, geschrieben: die Ergebnisse als Formeln
(:mod:`opencivil.analytisch.darstellung`), die Stellen der Extremwerte
(:mod:`opencivil.analytisch.extremwerte`) und die Herleitung
(:mod:`opencivil.analytisch.herleitung`). Ohne Einheiten steht q fuer
q·L: ein Moment ``q/8`` ist qL²/8.
"""

import unittest
from fractions import Fraction as F
from unittest import mock

from opencivil.algebra import Polynom, Quotient, wurzel
from opencivil.analytisch import darstellung as ds
from opencivil.analytisch import herleitung
from opencivil.analytisch.extremwerte import (
    EXTREM, GROESST, KLEINST, UEBERALL, Extreme, extreme, extreme_des_falls,
)
from opencivil.analytisch.modell import (
    Knotenlast, Lager, Lagerverschiebung, Lastart, Lastbezug, Lastrichtung, Stab, Stablast,
    Steifigkeitsbezug, Vereinfachung,
)
from opencivil.analytisch.rechnung import ALPHA, KAPPA, KAPPA_PHI, rechnen
from opencivil.analytisch.verlauf import GenauesPolynom, Intervall
from opencivil.core.protokoll import Protokoll
from opencivil.stabwerk.modell import feder
from tests.test_analytisch import balken, eingespannt, gelenkig, linienlast, rolle, system

ALLGEMEIN = Vereinfachung()
q, F_, M_ = (Polynom.variable(n) for n in ("q", "F", "M"))
alpha, kappa, kappa_phi = (Polynom.variable(n) for n in (ALPHA, KAPPA, KAPPA_PHI))
W2, W3 = wurzel(2), wurzel(3)


class TestFormel(unittest.TestCase):
    """Ein Ergebnis bekommt seine Einheiten zurueck, gekuerzt geschrieben."""

    def gleich(self, wert, art, latex, klartext, v=ALLGEMEIN):
        self.assertEqual(ds.formel(Quotient(wert) if not isinstance(wert, Quotient) else wert,
                                   art, v), latex)
        self.assertEqual(ds.formel(Quotient(wert) if not isinstance(wert, Quotient) else wert,
                                   art, v, ds.KLARTEXT), klartext)

    def test_lehrbuch(self):
        self.gleich(q / 8, "moment", r"\frac{qL^{2}}{8}", "qL²/8")
        self.gleich(-5 * q / 384, "verschiebung", r"-\frac{5qL^{4}}{384EI}", "-5qL⁴/(384EI)")
        self.gleich(-F_ / 3, "verschiebung", r"-\frac{FL^{3}}{3EI}", "-FL³/(3EI)")
        self.gleich(q * (W3 / 27), "moment", r"\frac{\sqrt{3}\,qL^{2}}{27}", "√3·qL²/27")

    def test_je_zeichen_fuer_sich(self):
        # Ein Nenner aus Zahlen: jedes Zeichen steht fuer sich, nicht L(qL + 2F)/8.
        self.gleich(q / 8 + F_ / 4, "moment", r"\frac{qL^{2}}{8} + \frac{FL}{4}", "qL²/8 + FL/4")

    def test_zwang(self):
        # Ein Lager, um 0.001·L verschoben, an einem beidseits eingespannten Stab.
        self.gleich(Quotient(F(-6, 1000)), "moment", r"-\frac{3EI}{500L}", "-3EI/(500L)")

    def test_verhaeltnisse(self):
        self.gleich(Quotient(F_ * kappa, kappa + 3), "kraft",
                    r"\frac{FkL^{3}}{kL^{3} + 3EI}", "FkL³/(kL³ + 3EI)")
        self.gleich(Quotient(q * (alpha + 12), 8 * (alpha + 3)), "moment",
                    r"\frac{qL^{2}(EA\,L^{2} + 12EI)}{8(EA\,L^{2} + 3EI)}",
                    "qL²(EA·L² + 12EI)/(8(EA·L² + 3EI))")
        self.gleich(Quotient(F_ * (1 + W2), alpha), "verschiebung",
                    r"\frac{(1 + \sqrt{2})\,FL}{EA}", "(1 + √2)·FL/EA")
        self.gleich(Quotient(M_ * kappa_phi, kappa_phi + 4), "moment",
                    r"\frac{M\,k_{\varphi}\,L}{k_{\varphi}\,L + 4EI}", "M·k_φ·L/(k_φ·L + 4EI)")

    def test_in_EA(self):
        # EI = EA·L²/1000: 5qL⁴/(384EI) = 625qL²/(48EA).
        in_ea = Vereinfachung(Steifigkeitsbezug.EA)
        self.gleich(-5 * q / 384, "verschiebung", r"-\frac{625qL^{2}}{48EA}", "-625qL²/(48EA)",
                    in_ea)
        self.gleich(Quotient(F(-6, 1000)), "moment", r"-\frac{3EA\,L}{500000}",
                    "-3EA·L/500000", in_ea)

    def test_verlauf(self):
        p = GenauesPolynom((0, Quotient(q / 2), Quotient(-q / 2)))
        self.assertEqual(ds.verlauf(p, "moment", ALLGEMEIN, ds.KLARTEXT), "qLx/2 - qx²/2")
        self.assertEqual(ds.verlauf(p, "moment", ALLGEMEIN),
                         r"\frac{qLx}{2} - \frac{qx^{2}}{2}")

    def test_ohne_einheiten(self):
        # Die Verhaeltnisse mit Strich: α heisst in der Herleitung der Winkel eines Stabs.
        p = 12 * alpha + 3 * kappa - W2 * alpha * kappa
        self.assertEqual(ds.polynom(p), r"-\sqrt{2}\,\overline{EA}\,\bar{k} + 12\overline{EA} + 3\bar{k}")
        self.assertEqual(ds.polynom(Quotient(alpha + 1, alpha * kappa + 2), ds.KLARTEXT),
                         "(E̅A̅ + 1)/(E̅A̅·k̄ + 2)")

    def test_vielfache(self):
        self.assertEqual([ds.vielfaches(c, z) for c, z in
                          ((F(2), "EI"), (F(1), "EA"), (F(-3, 4), "k"), (0, "EI"))],
                         ["2EI", "EA", r"-\frac{3k}{4}", "0"])
        self.assertEqual([ds.laenge(x, ds.KLARTEXT) for x in (F(5, 8), W3 / 3, F(1), 0, 2 * W2)],
                         ["5L/8", "√3·L/3", "L", "0", "2√2·L"])

    def test_bezuege(self):
        self.assertEqual(ds.bezuege(ALLGEMEIN), [])
        self.assertEqual(ds.bezuege(Vereinfachung(Steifigkeitsbezug.EI, Lastbezug.Q)),
                         [r"EA = \frac{1000EI}{L^{2}}", r"k = \frac{EI}{L^{3}}",
                          r"k_{\varphi} = \frac{EI}{L}", "F = qL", "M = qL^{2}"])
        # F = 2qL und M = qL²/2, in F: q = F/(2L) und M = FL/4.
        self.assertEqual(ds.bezuege(Vereinfachung(Steifigkeitsbezug.EA, Lastbezug.F, f=F(2),
                                                  m=F(1, 2)), ds.KLARTEXT),
                         ["EI = EA·L²/1000", "k = EA/(1000L)", "k_φ = EA·L/1000", "q = F/(2L)",
                          "M = FL/4"])
        # Nur, was vorkommt.
        self.assertEqual(ds.bezuege(Vereinfachung(Steifigkeitsbezug.EI, Lastbezug.Q), ds.KLARTEXT,
                                    federn=(False, False), lasten=("q",)),
                         ["EA = 1000EI/L²"])

    def test_bezuege_fuer_die_zeichnung(self):
        """
        Allgemein gilt fuer die Zeichnung eine Last erst, wo mehr als ein
        Zeichen vorkommt -- im ersten von q, F und M: «F = qL» neben q, aber
        «M = FL» ohne q und nichts, wo F allein steht.
        """
        def gezeichnet(*lasten):
            return ds.bezuege(ALLGEMEIN, ds.KLARTEXT, steifigkeit=False, federn=(False, False),
                              lasten=lasten, fuer_die_zeichnung=True)

        self.assertEqual(gezeichnet("F"), [])
        self.assertEqual(gezeichnet("F", "q"), ["F = qL"])
        self.assertEqual(gezeichnet("F", "M"), ["M = FL"])
        self.assertEqual(gezeichnet("F", "M", "q"), ["F = qL", "M = qL²"])


def _gelesen(x: Extreme, art: str, v: Vereinfachung = ALLGEMEIN):
    """Die Extremwerte in Klartext: ``(Art, Wert, Stellen)``."""
    return [(w.art, ds.formel(w.wert, art, v, ds.KLARTEXT) if w.genau else round(w.faktor, 7),
             tuple(ds.laenge(s.x, ds.KLARTEXT) if s.genau else round(s.naeherung, 4)
                   for s in w.stellen))
            for w in x.werte]


class TestExtremwerte(unittest.TestCase):
    """Wo ein Verlauf am groessten und am kleinsten ist -- nur, wo das feststeht."""

    def extreme(self, s, stab="S1", fall="LF1"):
        e = rechnen(s)
        self.assertTrue(e.gueltig, [m.text for m in e.meldungen])
        return extreme_des_falls(e.fall(fall).verlaeufe)[stab]

    def test_einfacher_balken(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        x = self.extreme(system(knoten, staebe, lager, linienlast("S1")))
        self.assertTrue(x["N"].null)
        self.assertEqual(_gelesen(x["V"], "kraft"),
                         [(GROESST, "qL/2", ("0",)), (KLEINST, "-qL/2", ("L",))])
        self.assertEqual(_gelesen(x["M"], "moment"),
                         [(GROESST, "qL²/8", ("L/2",)), (KLEINST, "0", ("0", "L"))])
        self.assertEqual(_gelesen(x["uz"], "verschiebung"),
                         [(GROESST, "0", ("0", "L")), (KLEINST, "-5qL⁴/(384EI)", ("L/2",))])
        self.assertEqual(_gelesen(x["phi"], "verdrehung"),
                         [(GROESST, "qL³/(24EI)", ("L",)), (KLEINST, "-qL³/(24EI)", ("0",))])

    def test_dreieckslast(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        x = self.extreme(system(knoten, staebe, lager, linienlast("S1", 0, 1)))
        self.assertEqual(_gelesen(x["V"], "kraft"),
                         [(GROESST, "qL/6", ("0",)), (KLEINST, "-qL/3", ("L",))])
        self.assertEqual(_gelesen(x["M"], "moment")[0], (GROESST, "√3·qL²/27", ("√3·L/3",)))
        # Die Durchbiegung: P' hat Grad 4 ohne Wurzel in Bruechen -- nur genaehert.
        art, faktor, stellen = _gelesen(x["uz"], "verschiebung")[1]
        self.assertEqual((art, stellen), (KLEINST, (0.5193,)))
        self.assertAlmostEqual(faktor, -0.0065222, places=6)
        self.assertEqual(ds.formel(x["uz"].werte[1].form, "verschiebung", ALLGEMEIN, ds.KLARTEXT),
                         "qL⁴/EI")

    def test_eingespannt(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"), eingespannt("LB", "B"))
        x = self.extreme(system(knoten, staebe, lager, linienlast("S1")))
        self.assertEqual(_gelesen(x["M"], "moment"),
                         [(GROESST, "qL²/24", ("L/2",)), (KLEINST, "-qL²/12", ("0", "L"))])

    def test_einseitig_eingespannt(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"), rolle("LB", "B"))
        x = self.extreme(system(knoten, staebe, lager, linienlast("S1")))
        self.assertEqual(_gelesen(x["M"], "moment"),
                         [(GROESST, "9qL²/128", ("5L/8",)), (KLEINST, "-qL²/8", ("0",))])
        # Die groesste Durchbiegung genau, mit Wurzel: bei x = (15 − √33)·L/16.
        art, wert, stellen = _gelesen(x["uz"], "verschiebung")[1]
        self.assertEqual((art, wert), (KLEINST, "-(39 + 55√33)·qL⁴/(65536EI)"))
        self.assertEqual(stellen, ("(15 - √33)·L/16",))

    def test_kragarm(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"))
        x = self.extreme(system(knoten, staebe, lager, Knotenlast("B", Fz=F(-1))))
        self.assertEqual(_gelesen(x["V"], "kraft"), [(UEBERALL, "F", ())])
        self.assertEqual(_gelesen(x["M"], "moment"),
                         [(GROESST, "0", ("L",)), (KLEINST, "-FL", ("0",))])
        self.assertEqual(_gelesen(x["uz"], "verschiebung")[1], (KLEINST, "-FL³/(3EI)", ("L",)))

    def test_schraeg(self):
        # Ein Stab unter 45°, quer belastet: die Stelle zaehlt in L ab dem Anfang.
        s = system([("A", 0, 0), ("B", 1, 1)], [Stab("S1", "A", "B")],
                   [gelenkig("LA", "A"), gelenkig("LB", "B")],
                   linienlast("S1", richtung=Lastrichtung.QUER))
        x = self.extreme(s)
        self.assertEqual(_gelesen(x["M"], "moment")[0], (GROESST, "qL²/4", ("√2·L/2",)))

    def test_q_und_F_allgemein(self):
        # Die Stelle des groessten Moments haengt von F/(qL) ab: keine.
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        lasten = (linienlast("S1"), Stablast("S1", Lastart.EINZELLAST, F(1), von=F(1, 3)))
        x = self.extreme(system(knoten, staebe, lager, *lasten))
        self.assertTrue(x["M"].unklar)
        self.assertFalse(x["M"].werte)
        # Mit F = qL steht sie fest: bei L/3, M = qL²/9 + 2qL²/9 = qL²/3.
        v = Vereinfachung(lasten=Lastbezug.Q)
        x = self.extreme(system(knoten, staebe, lager, *lasten, vereinfachung=v))
        self.assertEqual(_gelesen(x["M"], "moment", v)[0], (GROESST, "qL²/3", ("L/3",)))

    def test_mit_feder(self):
        # S = F·EI/(kL³ + 3EI) hat ein sicheres Vorzeichen: grösst und kleinst.
        knoten, staebe, _ = balken()
        s = system(knoten, staebe, [eingespannt("LA", "A"), Lager("LB", "B", z=feder(F(1)))],
                   Knotenlast("B", Fz=F(-1)))
        self.assertEqual(_gelesen(self.extreme(s)["M"], "moment"),
                         [(GROESST, "0", ("L",)), (KLEINST, "-3F·EI·L/(kL³ + 3EI)", ("0",))])

    def test_vorzeichen_offen(self):
        # S = q(EA·L² − 3EI)/(EA·L² + EI) kann jedes Vorzeichen haben: welcher Wert der
        # groessere ist, steht nicht fest -- zwei Extremwerte.
        S = Quotient(q * (alpha - 3), alpha + 1)
        p = GenauesPolynom((0, S, -S))
        null = GenauesPolynom()
        x = extreme([Intervall(0, 1, null, null, p, null, null, null, null, null)], "M")
        self.assertEqual(_gelesen(x, "moment"),
                         [(EXTREM, "qL²(EA·L² - 3EI)/(4(EA·L² + EI))", ("L/2",)),
                          (EXTREM, "0", ("0", "L"))])


class TestHerleitung(unittest.TestCase):
    """Die Herleitung in Formeln: was dasteht und was gekuerzt wird."""

    def geschrieben(self, s):
        e = rechnen(s)
        p = Protokoll()
        herleitung.schreiben(p, s, e)
        return p.alle_bloecke()

    @staticmethod
    def tabelle(bloecke, titel):
        return next(b for b in bloecke if type(b).__name__ == "TabellenBlock" and b.titel == titel)

    @staticmethod
    def zellen(zeile):
        return [str(getattr(z, "latex", z)) for z in zeile]

    def test_einfacher_balken(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        bloecke = self.geschrieben(system(knoten, staebe, lager, linienlast("S1")))
        extreme = self.tabelle(bloecke, "Extremwerte")
        self.assertIn(["S1", "M", "grösst", r"\frac{qL^{2}}{8}", r"\frac{L}{2}"],
                      [self.zellen(z) for z in extreme.zeilen])
        probe = self.tabelle(bloecke, "Gleichgewichtsprobe (Moment um den Ursprung)")
        self.assertEqual([self.zellen(z)[3] for z in probe.zeilen], ["0", "0", "0"])
        K = next(b for b in bloecke if getattr(b, "titel", "") == "Gesamtsteifigkeitsmatrix ohne Einheiten")
        self.assertEqual(K.latex, r"\mathbf{K} = \begin{bmatrix} 4 & 0 & 2 \\ 0 & \overline{EA} & 0"
                                  r" \\ 2 & 0 & 4 \end{bmatrix}")
        texte = [getattr(b, "text", "") for b in bloecke]
        self.assertFalse(any("Ω" in t for t in texte))

    def test_lagerverschiebung(self):
        knoten, staebe, lager = balken(eingespannt("LA", "A"), eingespannt("LB", "B"))
        bloecke = self.geschrieben(system(knoten, staebe, lager,
                                          Lagerverschiebung("B", uz=F(-1, 1000))))
        vorgegeben = self.tabelle(bloecke, "Vorgegebene Verschiebungen der Lager")
        self.assertEqual([self.zellen(z) for z in vorgegeben.zeilen],
                         [["B", "0", r"-\frac{L}{1000}", "0"]])
        kraefte = self.tabelle(bloecke, "Lagerkräfte, auf das Tragwerk")
        self.assertEqual(self.zellen(kraefte.zeilen[0]),
                         ["A", "0", r"\frac{3EI}{250L^{2}}", r"\frac{3EI}{500L}"])

    def test_unendlich_steif(self):
        s = system([("A", 0, 0), ("B", 0, 1), ("C", 1, 1), ("D", 1, 0)],
                   [Stab("S1", "A", "B", EA=None), Stab("S2", "B", "C", EI=None, EA=None),
                    Stab("S3", "C", "D", EA=None)],
                   [eingespannt("LA", "A"), eingespannt("LD", "D")], Knotenlast("B", Fx=F(1)))
        bloecke = self.geschrieben(s)
        self.assertTrue(any("Ω → ∞" in getattr(b, "text", "") for b in bloecke))
        staebe = self.tabelle(bloecke, "Stäbe")
        self.assertEqual(self.zellen(staebe.zeilen[1])[4:6], [r"\infty", r"\infty"])

    def test_stelle_offen(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        bloecke = self.geschrieben(system(
            knoten, staebe, lager, linienlast("S1"),
            Stablast("S1", Lastart.EINZELLAST, F(1), von=F(1, 3))))
        extreme = self.tabelle(bloecke, "Extremwerte")
        self.assertIn(["S1", "M", "–", "–", "–"], [self.zellen(z) for z in extreme.zeilen])
        self.assertTrue(any("Vereinfachen" in getattr(b, "text", "") for b in bloecke))

    def test_zu_lang(self):
        # Was laenger ist als die Grenze, steht als ⋯ -- und ein Satz sagt, was zu tun ist.
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        with mock.patch.object(herleitung, "LAENGSTE_FORMEL", 20):
            bloecke = self.geschrieben(system(knoten, staebe, lager, linienlast("S1")))
        extreme = self.tabelle(bloecke, "Extremwerte")
        self.assertIn(r"\cdots", [self.zellen(z)[3] for z in extreme.zeilen])
        self.assertTrue(any("⋯" in getattr(b, "text", "") for b in bloecke))

    def test_vereinfacht(self):
        knoten, staebe, lager = balken(gelenkig("LA", "A"), rolle("LB", "B"))
        v = Vereinfachung(Steifigkeitsbezug.EI, Lastbezug.Q)
        bloecke = self.geschrieben(system(knoten, staebe, lager, linienlast("S1"),
                                          Knotenlast("B", M=F(1)), vereinfachung=v))
        gleichung = next(b for b in bloecke if getattr(b, "titel", "") == "Vereinfacht")
        # Keine Feder, keine Einzellast: nur EA und M.
        self.assertEqual(gleichung.latex, r"EA = \frac{1000EI}{L^{2}} \qquad M = qL^{2}")


if __name__ == "__main__":
    unittest.main()
