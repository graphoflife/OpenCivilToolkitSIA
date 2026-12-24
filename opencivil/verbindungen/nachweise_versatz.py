"""
opencivil/verbindungen/nachweise_versatz.py -- die Nachweise eines Versatzes (SIA 265:2012, 6.9.2).

VERANTWORTUNG:
Zwei Fragen, je mit einem Erfüllungsgrad je Kombination, aus der Geometrie von
:mod:`.mittel.versatz`:

- ob das Holz den Druck trägt, an der Stirn des Einschnitts (115) und unter der
  ganzen Strebe (116);
- ob der Gurt hält: sein Vorholz auf Abscheren (114) und sein Rest neben dem
  Einschnitt auf den Zug, den die Strebe in ihn bringt.

Die Norm gibt Mindestmasse an; hier stehen dieselben Gleichungen nach der Kraft
aufgelöst.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import Dict, List, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import CM3, GRAD, Groesse
from opencivil.core.nachweis import Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.holzbau import gleichungen as gl
from opencivil.material.holz import Holzart
from opencivil.nachweis.qa_holz_werte import beiwert
from opencivil.verbindungen.mittel import versatz as regeln
from opencivil.verbindungen.mittel.versatz import Versatz
from opencivil.verbindungen.nachweise import Ausnuetzung, massgebend, summe
from opencivil.verbindungen.nachweise_druck import Druckstossnachweis
from opencivil.verbindungen.nachweise_holz import FLANKE, REFERENZ_NETTO


class Versatzdruck(Druckstossnachweis):
    """Der Druck der Strebe gegen das, was die Hölzer unter ihrem Winkel zur Faser tragen."""

    THEMA = T("Druck am Versatz")
    ART = "Fca"
    FELD = "versatzdruck"

    def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang:
        v: Versatz = stoss
        kraft = w.kraft("F_Ed", "F_{Ed}", F)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        b = w.laenge("b_K", "b_K", v.b, stellen=0)
        t = self._tiefe(e, p, w, v)
        alpha = w.wert("alpha", r"\alpha", Groesse.aus_si(v.alpha, GRAD))
        p.formel(alpha, r"\frac{@b}{2}" if v.t_2 is None else r"\frac{3}{4} \cdot @b",
                 {"b": e["beta"]}, titel=T("Winkel zwischen der Kraft und der Faser an der Stirn"),
                 referenz=regeln.REFERENZ_EINSCHNITT, name=(
                     "Winkel an der Stirn eines einfachen Versatzes" if v.t_2 is None else
                     "Winkel an der Stirn eines doppelten Versatzes"))
        orte: List[Ausnuetzung] = []
        stirn = {"holz_2": T("die Stirn des Einschnitts, im Gurt")}
        if self.bauteil.stoffe["holz"] is not self.bauteil.stoffe["holz_2"]:
            stirn["holz"] = T("die Stirn des Einschnitts, in der Strebe")
        for rolle, ort in stirn.items():
            je = Zwischenwerte(f"{w.basis}.{rolle}")
            f = self._schief(e, p, je, rolle, alpha)
            R = je.kraft("R_S", "R_{S,d}", eta.groesse.si * f.groesse.si * v.b * v.t
                         / math.cos(v.beta))
            p.formel(R, r"\frac{@e \cdot @f \cdot @b \cdot @t}{\cos @w}",
                     {"e": eta, "f": f, "b": b, "t": t, "w": e["beta"]},
                     titel=T("Was die Stirn des Einschnitts trägt"),
                     referenz=regeln.REFERENZ_EINSCHNITT, name="Widerstand der Stirn eines Versatzes")
            orte.append(Ausnuetzung(ort, Vergleich(kraft, R)))
        je = Zwischenwerte(f"{w.basis}.strebe")
        f = self._schief(e, p, je, "holz_2", e["beta"])
        R = je.kraft("R_beta", r"R_{\beta,d}", eta.groesse.si * f.groesse.si * v.b * v.d)
        p.formel(R, r"@e \cdot @f \cdot @b \cdot @d", {"e": eta, "f": f, "b": b, "d": e["d"]},
                 titel=T("Was der Gurt unter der ganzen Strebe trägt"),
                 referenz=regeln.REFERENZ_STREBE, name="Widerstand unter der Strebe eines Versatzes")
        orte.append(Ausnuetzung(T("der Gurt unter der Strebe"), Vergleich(kraft, R)))
        return massgebend(orte)

    @staticmethod
    def _tiefe(e: Eingaben, p: Protokoll, w: Zwischenwerte, v: Versatz) -> Wert:
        if v.t_2 is None:
            return e["t_v"]
        t = w.laenge("t", "t", v.t, stellen=0)
        p.formel(t, "@a + @b", {"a": e["t_1"], "b": e["t_2"]}, titel=T("Beide Einschnitte zusammen"),
                 referenz=regeln.REFERENZ_TIEFE, name="Tiefe eines doppelten Versatzes")
        return t

    @staticmethod
    def _schief(e: Eingaben, p: Protokoll, w: Zwischenwerte, rolle: str, winkel: Wert) -> Wert:
        f_0, f_90 = e[f"f_c_0_d_{rolle}"], e[f"f_c_90_d_{rolle}"]
        f = w.spannung("f_c_a", r"f_{c,\alpha,d}",
                       regeln.schief(f_0.groesse.si, f_90.groesse.si, winkel.groesse.si), stellen=2)
        p.formel(f, rf"\frac{{{regeln.LAENGS} \cdot @a \cdot @b}}{{{regeln.LAENGS} \cdot @a \cdot "
                    r"\sin^{2} @w + @b \cdot \cos^{2} @w}", {"a": f_0, "b": f_90, "w": winkel},
                 titel=T("Druckfestigkeit schräg zur Faser, Holz auf Holz"),
                 referenz=regeln.REFERENZ_SCHIEF, name="Druckfestigkeit eines schiefen Stosses aus Holz")
        return f


class Versatzgurt(Druckstossnachweis):
    """Der Gurt am Einschnitt: sein Vorholz und sein Restquerschnitt."""

    THEMA = T("Gurt am Versatz")
    ART = "Fva"
    FELD = "versatzgurt"

    def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang:
        v: Versatz = stoss
        kraft = w.kraft("F_Ed", "F_{Ed}", F)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        return massgebend([
            Ausnuetzung(T("das Vorholz, auf Abscheren"), Vergleich(kraft, self._vorholz(e, p, w, v, eta))),
            Ausnuetzung(T("der Rest des Gurts am Einschnitt"), self._rest(e, p, w, v, kraft, eta))])

    def _vorholz(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, v: Versatz, eta: Wert) -> Wert:
        a = w.laenge("a", "a", v.a, stellen=0)
        werte: Dict[str, Wert] = {"v": e["a_v"], "b": e["beta"]}
        if v.t_2 is None:
            p.formel(a, r"@v + @t \cdot \tan \frac{@b}{2}", {**werte, "t": e["t_v"]},
                     titel=T("Länge, auf der das Vorholz abschert"),
                     name="Scherlänge vor einem einfachen Versatz")
        else:
            p.formel(a, r"@v + \frac{@d}{2 \cdot \sin @b} + @t \cdot \tan @b",
                     {**werte, "d": e["d"], "t": e["t_2"]},
                     titel=T("Länge, auf der das Vorholz abschert"),
                     name="Scherlänge vor einem doppelten Versatz")
        k = FLANKE[self.sorte("holz_2").art is Holzart.BRETTSCHICHTHOLZ]
        f = e["f_v_d_holz_2"]
        R = w.kraft("R_a", "R_{a,d}", eta.groesse.si * k * f.groesse.si * v.b * v.a / math.cos(v.beta))
        p.formel(R, rf"\frac{{@e \cdot {k} \cdot @f \cdot @k \cdot @a}}{{\cos @b}}",
                 {"e": eta, "f": f, "k": w.laenge("b_K", "b_K", v.b, stellen=0), "a": a, "b": e["beta"]},
                 titel=T("Kraft in der Strebe, bei der das Vorholz abschert"),
                 referenz=regeln.REFERENZ_VORHOLZ, name="Widerstand des Vorholzes eines Versatzes")
        return R

    @staticmethod
    def _rest(e: Eingaben, p: Protokoll, w: Zwischenwerte, v: Versatz, kraft: Wert,
              eta: Wert) -> Vergleich:
        """Der Zug im Gurt greift in seiner Achse an, der Rest liegt tiefer: das biegt ihn."""
        b, tiefe = e["b_2"], e["t_v" if v.t_2 is None else "t_2"]
        N = w.kraft("N_x", "N_{x,Ed}", kraft.groesse.si * math.cos(v.beta))
        p.formel(N, r"@F \cdot \cos @b", {"F": kraft, "b": e["beta"]},
                 titel=T("Zug, den die Strebe in den Gurt bringt"), name="Zug im Gurt eines Versatzes")
        h = w.laenge("h_net", "h_{net}", v.h_net, stellen=0)
        p.formel(h, "@h - @t", {"h": e["h"], "t": tiefe}, titel=T("Höhe, die unter dem Einschnitt bleibt"),
                 referenz=REFERENZ_NETTO, name="Resthöhe unter einem Versatz")
        M = w.moment("M_x", "M_{x,Ed}", N.groesse.si * v.tiefst / 2.0, stellen=2)
        p.formel(M, r"@N \cdot \frac{@t}{2}", {"N": N, "t": tiefe},
                 titel=T("Moment, weil der Zug in der Achse des ganzen Gurts angreift"),
                 name="Moment im Rest eines Gurts")
        f_t, f_m, b_si = e["f_t_0_d_holz_2"], e["f_m_d_holz_2"], b.groesse.si
        N_Rd = w.kraft("N_Rd", "N_{Rd}", eta.groesse.si * f_t.groesse.si * b_si * v.h_net)
        p.formel(N_Rd, r"@e \cdot @f \cdot @b \cdot @h", {"e": eta, "f": f_t, "b": b, "h": h},
                 titel=T("Zugwiderstand des Restquerschnitts"), referenz=gl.REFERENZEN["(21)"],
                 name="Zugwiderstand im Rest eines Gurts")
        W = w.wert("W_net", "W_{net}", Groesse.aus_si(b_si * v.h_net ** 2 / 6.0, CM3), 1)
        p.formel(W, r"\frac{@b \cdot \left(@h\right)^{2}}{6}", {"b": b, "h": h},
                 titel=T("Widerstandsmoment des Restquerschnitts"), name="Widerstandsmoment im Rest eines Gurts")
        M_Rd = w.moment("M_Rd", "M_{Rd}", eta.groesse.si * f_m.groesse.si * W.groesse.si, stellen=2)
        p.formel(M_Rd, r"@e \cdot @f \cdot @W", {"e": eta, "f": f_m, "W": W},
                 titel=T("Biegewiderstand des Restquerschnitts"), referenz=gl.REFERENZEN["(21)"],
                 name="Biegewiderstand eines Restquerschnitts aus Holz")
        paare: List[Tuple[Wert, Wert]] = [(N, N_Rd), (M, M_Rd)]
        beide = summe(p, w, "net", paare)
        return beide if beide is not None else Vergleich(N, N_Rd)


#: Alle Nachweise eines Versatzes, in der Folge ihrer Herleitung.
NACHWEISE = (Versatzdruck, Versatzgurt)
