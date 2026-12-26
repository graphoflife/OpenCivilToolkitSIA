"""
opencivil/verbindungen/nachweise_rohr.py -- was ein geschlitztes Rohr an seinem Blech trägt.

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus dem
Baustein :class:`~opencivil.verbindungen.rohrschlitz.Rohrschlitz`:

- die vier Nähte längs, gleichmässig belastet (SIA 263:2013, 6.3.2);
- das Rohr: voll, neben den Nähten auf Schub (5.1.4.1) und am Ende des Schlitzes
  ohne ihn (5.1.2.1), mit dem Schubverzug (:mod:`.rohrschlitz`);
- das Blech: der Block zwischen den Nähten, der ausreisst (6.2.4).

NACH VORGABE, NICHT NACHGESCHLAGEN:
Unter Druck reisst nichts: am Ende des Schlitzes gilt dann die Streckgrenze auf
der Fläche ohne ihn, ohne Schubverzug. Der Block im Blech ist gerechnet wie an
Schrauben, mit den Nähten als Scherlinien; Löcher hat er keine.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import N_PRO_MM, Groesse
from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, REFERENZ_BLOCK, REFERENZ_FLIESSEN, REFERENZ_NETTOZUG, REFERENZ_SCHUB, Ausnuetzung,
    Verbindungsnachweis, massgebend, wirkt,
)
from opencivil.verbindungen.rohrschlitz import VOLL_AB, Rohrschlitz


class Rohrnaht(Verbindungsnachweis):
    """Die vier Kehlnähte zwischen Rohr und Blech."""

    THEMA = T("Nähte am Rohr")
    ART = "FwR"
    FELD = "rohrnaht"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        s, rohr = wirkung.schrauben[0], b.bausteine.rohr
        if not wirkt(s):
            return OHNE
        zu_weich = kehlnaht.zu_weich(e, ("stab", "blech"))
        if zu_weich:
            return zu_weich
        F = w.wert("F_Ed", "F_{Ed}", Groesse.aus_si(abs(s.N) / (4.0 * rohr.l), N_PRO_MM), 0)
        p.formel(F, r"\frac{@N}{4 \cdot @l}", {"N": w.kraft("N_Ed", "N_{Ed}", abs(s.N)), "l": e["l_S"]},
                 titel=T("Je Naht, auf ihrer ganzen Länge gleich"), referenz="SIA 263:2013, 6.3.2.1",
                 name="Vier Nähte längs unter N, je Länge")
        R = kehlnaht.widerstand_schreiben(p, w, a=e["a_R"], f_uE=e["f_uE"],
                                          f_y=kehlnaht.schwaechster(e, ("stab", "blech")),
                                          gamma_M2=e["gamma_M2_stab"])
        v = Vergleich(F, R)
        v.bedingung(p, T("Kraft je Länge gegen Widerstand der Naht"))
        return Fallausgang(ausgang=v, begruendung=T("In allen vier Nähten gleich."))


class RohrAmSchlitz(Verbindungsnachweis):
    """Das Rohr selbst: voll, neben den Nähten und am Ende des Schlitzes."""

    THEMA = T("Rohr am Schlitz")
    ART = "NR"
    FELD = "rohr"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        s, rohr = wirkung.schrauben[0], b.bausteine.rohr
        if not wirkt(s):
            return OHNE
        N = w.kraft("N_Ed", "N_{Ed}", abs(s.N))
        t = w.laenge("t_R", "t_R", rohr.t_R, stellen=1)
        orte = [Ausnuetzung(T("das volle Rohr"), Vergleich(N, self._voll(e, p, w, rohr))),
                Ausnuetzung(T("die Wand des Rohrs neben den Nähten"),
                            Vergleich(N, self._neben_den_naehten(e, p, w, rohr, t)))]
        A = w.flaeche("A_net", "A_{net}", rohr.A_net)
        p.formel(A, r"@A - 2 \cdot @s \cdot @t", {"A": w.flaeche("A_R", "A_R", rohr.A), "s": e["s_R"], "t": t},
                 titel=T("Fläche des Rohrs ohne die beiden Schlitze"), name="Fläche eines geschlitzten Rohrs")
        ort = T("am Ende des Schlitzes")
        if s.N < 0.0:
            R = w.kraft("N_Rd_net", "N_{Rd,net}", rohr.A_net * e["f_y_stab"].groesse.si / e["gamma_M1_stab"].groesse.si)
            p.formel(R, r"\frac{@A \cdot @f}{@g}", {"A": A, "f": e["f_y_stab"], "g": e["gamma_M1_stab"]},
                     titel=T("Druck am Ende des Schlitzes"), referenz=REFERENZ_FLIESSEN,
                     name="Druck im geschlitzten Rohr")
        elif rohr.U is None:
            ausgang = massgebend(orte)
            return ausgang if not ausgang.ausgang.erfuellt else Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Nähte sind kürzer, als das Rohr in der Ebene des Blechs breit ist, {ab:.0f} mm: für das Ende des "
                "Schlitzes gibt es dann keinen Beiwert. Längere Nähte helfen.", ab=rohr.H * 1e3))
        else:
            U = self._schubverzug(e, p, w, rohr)
            R = w.kraft("N_Rd_net", "N_{Rd,net}", 0.9 * e["f_u_stab"].groesse.si * U.groesse.si * rohr.A_net
                        / e["gamma_M2_stab"].groesse.si)
            p.formel(R, r"\frac{0.9 \cdot @f \cdot @U \cdot @A}{@g}",
                     {"f": e["f_u_stab"], "U": U, "A": A, "g": e["gamma_M2_stab"]},
                     titel=T("Zug am Ende des Schlitzes"), referenz=REFERENZ_NETTOZUG, name="Zug im geschlitzten Rohr")
        orte.append(Ausnuetzung(ort, Vergleich(N, R)))
        return massgebend(orte)

    @staticmethod
    def _voll(e: Eingaben, p: Protokoll, w: Zwischenwerte, rohr: Rohrschlitz) -> Wert:
        A, f, g = w.flaeche("A_R", "A_R", rohr.A), e["f_y_stab"], e["gamma_M1_stab"]
        R = w.kraft("N_Rd_pl", "N_{Rd,pl}", rohr.A * f.groesse.si / g.groesse.si)
        p.formel(R, r"\frac{@A \cdot @f}{@g}", {"A": A, "f": f, "g": g}, titel=T("Das volle Rohr fliesst"),
                 referenz=REFERENZ_FLIESSEN, name="Zug im vollen Querschnitt")
        return R

    @staticmethod
    def _neben_den_naehten(e: Eingaben, p: Protokoll, w: Zwischenwerte, rohr: Rohrschlitz, t: Wert) -> Wert:
        tau, g = e["tau_y_stab"], e["gamma_M1_stab"]
        R = w.kraft("V_Rd_R", "V_{Rd,R}", 4.0 * rohr.l * rohr.t_R * tau.groesse.si / g.groesse.si)
        p.formel(R, r"4 \cdot @l \cdot @t \cdot \frac{@f}{@g}", {"l": e["l_S"], "t": t, "f": tau, "g": g},
                 titel=T("Schub in der Wand des Rohrs neben den vier Nähten"), referenz=REFERENZ_SCHUB,
                 name="Schub in der Rohrwand neben den Nähten")
        return R

    @staticmethod
    def _schubverzug(e: Eingaben, p: Protokoll, w: Zwischenwerte, rohr: Rohrschlitz) -> Wert:
        """Der Beiwert U -- siehe :mod:`.rohrschlitz`."""
        U = w.zahl("U", "U", rohr.U)
        if rohr.voll:
            p.wert(U, titel=T("Schubverzug: ab {ab:.0f} mm Naht trägt ein Rundrohr am Schlitz voll",
                              ab=VOLL_AB * rohr.H * 1e3))
            return U
        H, x = w.laenge("H", "H", rohr.H), w.laenge("x_S", "x_S", rohr.x)
        titel = T("Von der Mitte des Blechs zum Schwerpunkt des halben Rohrs")
        if rohr.rund:
            p.formel(x, r"\frac{@D}{\pi}", {"D": H}, titel=titel, name="Schwerpunkt eines halben Rundrohrs")
        else:
            p.formel(x, r"\frac{\left(@B\right)^{2} + 2 \cdot @B \cdot @H}{4 \cdot \left(@B + @H\right)}",
                     {"B": w.laenge("B", "B", rohr.B), "H": H}, titel=titel,
                     name="Schwerpunkt eines halben Rechteckrohrs")
        p.formel(U, r"1 - \frac{@x}{@l}", {"x": x, "l": e["l_S"]},
                 titel=T("Schubverzug: welcher Teil des Rohrs am Ende des Schlitzes trägt"), referenz="nach Vorgabe",
                 name="Schubverzug an einem geschlitzten Rohr")
        return U


class Blechblock(Verbindungsnachweis):
    """Der Block des Blechs zwischen den Nähten, der unter Zug ausreisst."""

    THEMA = T("Block im Knotenblech")
    ART = "bl"
    FELD = "blechblock"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        s, rohr = wirkung.schrauben[0], b.bausteine.rohr
        if not wirkt(s):
            return OHNE
        if s.N < NICHTS:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Unter Druck reisst nichts aus."))
        f_u, f_y, g = e["f_u_blech"], e["f_y_blech"], e["gamma_M2_blech"]
        R = w.kraft("R_Rd_b", "R_{Rd,b}", rohr.t * (0.9 * f_u.groesse.si * rohr.H + f_y.groesse.si / math.sqrt(3.0)
                                                    * 2.0 * rohr.l) / g.groesse.si)
        p.formel(R, r"\frac{@t \cdot \left(0.9 \cdot @fu \cdot @H + \frac{@fy}{\sqrt{3}} \cdot 2 \cdot @l\right)}{@g}",
                 {"t": e["t"], "fu": f_u, "H": w.laenge("H", "H", rohr.H), "fy": f_y, "l": e["l_S"], "g": g},
                 titel=T("Zug quer zwischen den Nähten, Schub längs neben ihnen"), referenz=REFERENZ_BLOCK,
                 name="Ausreissen des Blechs zwischen zwei Nähten")
        v = Vergleich(w.kraft("N_Ed", "N_{Ed}", s.N), R)
        v.bedingung(p, T("Zug gegen Widerstand des Blocks"))
        return Fallausgang(ausgang=v, begruendung=T("Der Block zwischen den Nähten."))


#: In der Folge der Herleitung.
NACHWEISE = (Rohrnaht, RohrAmSchlitz, Blechblock)
