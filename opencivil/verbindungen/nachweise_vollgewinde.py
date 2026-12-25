"""
opencivil/verbindungen/nachweise_vollgewinde.py -- die Nachweise an schrägen Vollgewindeschrauben.

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination:

- das Gewinde im Holz: Ausziehen und Eindrücken, je Holz, (103) bis (106);
- die Schraube selbst: Reissen und Knicken. Dafür nennt die SIA 265 keinen
  Widerstand -- er kommt aus dem Datenblatt, oder der Nachweis bleibt offen;
- der Druck in der Fuge, wo alle Schrauben nur ziehen;
- der Querzug in beiden Hölzern, (140).

NACH VORGABE, NICHT NACHGESCHLAGEN:
In der Fuge drückt die ganze Höhe um die Mitte der Schrauben, quer zur Faser
des Hauptträgers und ohne erhöhten Wert für das Holz daneben. Reibung zählt
nicht mit. Beim Querzug liegt die Kraft einer Schraube im Schwerpunkt ihres
Gewindes.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import List

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import GRAD, KG_PRO_M3, MM, Groesse
from opencivil.core.nachweis import NICHT_FUEHRBAR, VERFEHLT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, satzanfang
from opencivil.core.wert import Wert
from opencivil.nachweis.qa_holz_werte import beiwert
from opencivil.verbindungen.mittel import querdruck, vollgewinde as regeln
from opencivil.verbindungen.mittel.vollgewinde import Gewinde, Schraegkraefte, Schraubenanschluss
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, Ausnuetzung, Verbindungsnachweis, massgebend,
)
from opencivil.verbindungen.nachweise_holz import queranschluss, schlechtester


class Schraubennachweis(Verbindungsnachweis):
    """Ein Nachweis an schrägen Schrauben: er liest ihre Kräfte und ob sie stossartig sind."""

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        k = b.wirkungen[teil.kennung]
        if max(abs(k.V), abs(k.N)) <= NICHTS:
            return OHNE
        return self.an_schrauben(e, p, w, b.bausteine, k, teil.stossartig)

    def an_schrauben(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraubenanschluss,
                     k: Schraegkraefte, stossartig: bool) -> Fallausgang:
        raise NotImplementedError


class Gewindetrag(Schraubennachweis):
    """Die grösste Kraft in einer Schraube gegen das, was ihr Gewinde in jedem Holz hält."""

    THEMA = T("Gewinde im Holz")
    ART = "Rax"
    FELD = "gewinde"

    def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang:
        if max(k.zug, k.druck) <= NICHTS:
            return OHNE
        F = _schraubenkraft(e, p, w, s, k)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        n = w.zahl("n_tot", r"n_{tot}", s.n, stellen=0)
        p.wert(n, titel=T("Alle Schrauben der Verbindung"), referenz=regeln.REFERENZ_GRUPPE)
        orte: List[Ausnuetzung] = []
        for g in s.gewinde:
            p.titel(satzanfang(g.ort), ebene=4)
            v = Vergleich(F, self._widerstand(e, p, Zwischenwerte(f"{w.basis}.{g.rolle}"), s, g, eta, n))
            v.bedingung(p, T("Kraft gegen Widerstand einer Schraube"))
            orte.append(Ausnuetzung(g.ort, v))
        return massgebend(orte)

    @staticmethod
    def _widerstand(e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraubenanschluss, g: Gewinde,
                    eta: Wert, n: Wert) -> Wert:
        d, l, rho = e["d"], e[g.laenge], e[f"rho_k_{g.rolle}"]
        d_mm, l_mm = s.d * 1e3, g.l * 1e3
        f_ax = regeln.f_ax_k(d_mm, l_mm, rho.groesse.si)
        f = w.spannung("f_ax", "f_{ax,k}", f_ax * 1e6, stellen=1)
        p.formel(f, r"0.52 \cdot \left(@d\right)^{-0.5} \cdot \left(@l\right)^{-0.1} \cdot "
                    r"\left(@r\right)^{0.8} \cdot \min\left(\frac{@d}{8};\ 1\right)",
                 {"d": d, "l": l, "r": rho}, empirisch={"d": MM, "l": MM, "r": KG_PRO_M3},
                 titel=T("Ausziehfestigkeit rechtwinklig zur Faser"), referenz=regeln.REFERENZ_AUSZIEHEN,
                 name="Ausziehfestigkeit einer Holzschraube")
        winkel = w.wert("alpha_F", r"\alpha_F", Groesse(g.zur_faser, GRAD), 0)
        p.wert(winkel, titel=T("Winkel zwischen Schraube und Faser"), referenz=regeln.REFERENZ_FESTIGKEIT)
        f_v = w.spannung("f_v", r"f_{v,\alpha,d}", regeln.f_v_alpha(f_ax, g.zur_faser) * 1e6, stellen=2)
        p.formel(f_v, rf"\frac{{{regeln.K_ALPHA} \cdot @f}}{{\pi \cdot \left(\sin^{{2}} @a + 1.2 "
                      r"\cdot \cos^{2} @a\right)}", {"f": f, "a": winkel},
                 titel=T("Scherfestigkeit am Gewinde, unter diesem Winkel"),
                 referenz=regeln.REFERENZ_FESTIGKEIT, name="Scherfestigkeit am Gewinde einer Holzschraube")
        R = w.kraft("R_ax", "R_{ax,1,d}", eta.groesse.si * s.n ** regeln.GRUPPE * math.pi * s.d * g.l
                    * f_v.groesse.si, stellen=2)
        p.formel(R, r"@e \cdot \left(@n\right)^{-0.1} \cdot \pi \cdot @d \cdot @l \cdot @f",
                 {"e": eta, "n": n, "d": d, "l": l, "f": f_v},
                 titel=T("Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken"),
                 referenz=regeln.REFERENZ_GRUPPE, name="Ausziehwiderstand einer Schraube in der Gruppe")
        return R


def _schraubenkraft(e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraubenanschluss,
                    k: Schraegkraefte) -> Wert:
    """Die grösste Kraft in einer Schraube, Zug oder Druck, aus V und N."""
    V, N = w.kraft("V_Ed", "V_{Ed}", abs(k.V)), w.kraft("N_Ed", "N_{Ed}", abs(k.N))
    m = w.zahl("n_1", "n_1", s.je_richtung, stellen=0)
    werte = {"V": V, "n": m, "a": e["alpha"]}
    F = w.kraft("F_ax", "F_{ax,Ed}", max(k.zug, k.druck), stellen=2)
    if not s.gekreuzt:
        p.formel(F, r"\frac{@V}{@n \cdot \sin @a}", werte,
                 titel=T("Zug in einer Schraube: alle zusammen heben V"),
                 name="Kraft in einer schrägen Schraube auf Zug")
    else:
        p.formel(F, r"\frac{@V}{2 \cdot @n \cdot \sin @a} + \frac{@N}{2 \cdot @n \cdot \cos @a}",
                 {**werte, "N": N}, titel=T("Kraft in der am stärksten belasteten Schraube"),
                 name="Kraft in gekreuzten Schrauben")
    return F


class Schraubenstahl(Schraubennachweis):
    """Reissen und Knicken der Schraube: die Norm verlangt es, ein Widerstand steht im Datenblatt."""

    THEMA = T("Zug und Knicken der Schrauben")
    ART = "Rt"
    FELD = "schraubenstahl"

    def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang:
        if s.eigen is None:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Norm verlangt den Nachweis ({stelle}), nennt aber keinen Widerstand: mit «Nach "
                "Datenblatt» lassen sich Zug und Knicken der gewählten Schraube eingeben.",
                stelle=normstelle(regeln.REFERENZ_VERSAGEN)))
        if not s.eigen.quelle:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Zu den Widerständen der Schraube fehlt noch, woher sie kommen: Produkt und "
                "Datenblatt."))
        p.text(T("Widerstände der Schraube nach: {quelle}.", quelle=s.eigen.quelle))
        orte: List[Ausnuetzung] = []
        if k.zug > NICHTS:
            v = Vergleich(w.kraft("F_t", "F_{ax,t,Ed}", k.zug, stellen=2), e["R_t"])
            v.bedingung(p, T("Grösster Zug in einer Schraube gegen ihren Zugwiderstand"))
            orte.append(Ausnuetzung(T("der Zug in der Schraube"), v))
        if k.druck > NICHTS:
            v = Vergleich(w.kraft("F_c", "F_{ax,c,Ed}", k.druck, stellen=2), e["R_k"])
            v.bedingung(p, T("Grösster Druck in einer Schraube gegen ihren Knickwiderstand"))
            orte.append(Ausnuetzung(T("das Knicken der Schraube"), v))
        return massgebend(orte) if orte else OHNE


class Fugendruck(Schraubennachweis):
    """Wo alle Schrauben nur ziehen: der Druck, der die Hölzer aneinander hält."""

    THEMA = T("Druck zwischen den Hölzern")
    ART = "Nc"
    FELD = "fugendruck"

    def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang:
        if k.V < -NICHTS:
            return Fallausgang(ausgang=VERFEHLT, begruendung=regeln.HEBT_AB)
        if k.kontakt < -NICHTS:
            return Fallausgang(ausgang=VERFEHLT, begruendung=regeln.KLAFFT)
        if k.kontakt <= NICHTS:
            return OHNE
        V, N = w.kraft("V_Ed", "V_{Ed}", k.V), w.kraft("N_Ed", "N_{Ed}", k.N)
        N_K = w.kraft("N_K", "N_{K,Ed}", k.kontakt)
        p.formel(N_K, r"\frac{@V}{\tan @a} - @N", {"V": V, "a": e["alpha"], "N": N},
                 titel=T("Was die schrägen Schrauben in die Fuge drücken"),
                 name="Druck in der Fuge unter schrägen Schrauben")
        eta = beiwert(p, w, e["eta_w"], stossartig)
        b, h = s.kontakt
        haupt = s.gewinde[1].rolle
        R = w.kraft("R_90", "R_{c,90,d}", eta.groesse.si * e.g(f"f_c_90_d_{haupt}").si * b * h)
        p.formel(R, r"@e \cdot @f \cdot @b \cdot @l",
                 {"e": eta, "f": e[f"f_c_90_d_{haupt}"], "b": w.laenge("b_K", "b_K", b, stellen=0),
                  "l": w.laenge("h_K", "h_K", h, stellen=0)},
                 titel=T("Was die Kontaktfläche trägt, quer zur Faser gedrückt"),
                 referenz=querdruck.REFERENZ_QUER, name="Querdruckwiderstand einer Kontaktfläche")
        v = Vergleich(N_K, R)
        v.bedingung(p, T("Druck gegen Widerstand"))
        return Fallausgang(ausgang=v)


class SchraegQuerzug(Schraubennachweis):
    """Was die Schrauben in jedem Holz quer zur Faser abreissen wollen."""

    THEMA = T("Querzug im Holz")
    ART = "Ft90"
    FELD = "querzug"

    def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang:
        heraus = []
        for g, hebt in zip(s.gewinde, (k.V, -k.V)):
            p.titel(satzanfang(g.ort), ebene=4)
            # Hebt der Anschluss das Holz, ist sein oberer Rand beansprucht, und a reicht von
            # ihm bis zum untersten Gewinde.
            heraus.append((satzanfang(g.ort), queranschluss(
                p, Zwischenwerte(f"{w.basis}.{g.rolle}"), e[g.hoehe],
                [(hebt, g.h - g.unten), (-hebt, g.h - g.oben)],
                e["R_90"] if s.verstaerkt else None)))
        return schlechtester(heraus)


#: Die Nachweise, in der Folge ihrer Herleitung.
NACHWEISE = (Gewindetrag, Schraubenstahl, Fugendruck, SchraegQuerzug)
