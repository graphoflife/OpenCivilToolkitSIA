"""
opencivil/verbindungen/nachweise_einleitung.py -- wie ein Anschluss die Stütze eines Knotens örtlich beansprucht.

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen (:mod:`.stuetzenknoten`):

- ein Blech am Flansch: der Steg gleich dahinter fliesst (SIA 263:2013, 4.6.2)
  oder weicht unter Druck aus (4.6.3);
- ein Blech am Steg: es biegt ihn zwischen den Flanschen;
- zwei Anschlüsse, die links und rechts auf denselben Steg drücken (4.6.3, (16)).

NACH VORGABE, NICHT NACHGESCHLAGEN:
Hinter dem Flansch verteilt sich das Moment eines Blechs elastisch, und sein
Schub zählt in der Vergleichsspannung (6) dazu. Gegen das Ausweichen steht der
grösste Druck, als wäre er auf der ganzen Länge so gross. Drücken die zwei Seiten
verschieden stark, zählt der gemeinsame Teil gegen (16) und der Rest gegen (15).

Am Steg gelten Fliesslinien um das Blech: ein Mechanismus nach der
Plastizitätstheorie, die Norm hat dafür keine Formel. Die Flansche halten den
Steg, aber sie spannen ihn nicht ein (auf der sicheren Seite). Eine
Längsspannung in der Stütze mindert sein Fliessmoment mit 1 − n².

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from itertools import combinations
from typing import Any, List, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import CM3, Groesse, glatt, groesstes
from opencivil.core.nachweis import Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.verbindungen.mittel import krafteinleitung
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Ausnuetzung, massgebend, vergleichsspannung
from opencivil.verbindungen.nachweise_stahlknoten import Stuetzennachweis
from opencivil.verbindungen.stuetzenknoten import (
    Blechkraft, Blechstelle, Druckstelle, Knotenbausteine, Knotenwirkung, Schnitt, Seite, Stegzug, stegzuege,
)


def _masse(w: Zwischenwerte, k: Knotenbausteine) -> Tuple[Wert, Wert, Wert, Wert]:
    """Höhe, Breite, Steg und Flansch der Stütze."""
    m = k.stuetze.profil.masse
    return (w.laenge("h_S", "h_{St}", m["h"] * 1e-3), w.laenge("b_S", "b_{St}", m["b"] * 1e-3),
            w.laenge("t_w", "t_w", m["t_w"] * 1e-3), w.laenge("t_f", "t_f", m["t_f"] * 1e-3))


def _laengs_schreiben(p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, schnitte: Tuple[Schnitt, ...], kurz: str,
                      e: Eingaben, seite: Any = None) -> Wert:
    """Die Längsspannung der Stütze neben einem Anschluss, als Teil von f_yd."""
    st = k.stuetze
    s = groesstes(schnitte, lambda s: st.laengs(s, seite))
    n = w.zahl(f"n_{kurz}", rf"\eta_{{x,{kurz}}}", st.laengs(s, seite))
    werte = {"N": w.kraft(f"N_{kurz}", "N_{Ed}", s.N if seite else abs(s.N)),
             "M": w.moment(f"M_{kurz}", "M_{Ed}", s.M if seite else abs(s.M)),
             "A": w.flaeche("A", "A", st.A), "W": w.wert("W_y", "W_{el,y}", Groesse.aus_si(st.W_y, CM3), 0),
             "f": e["f_yd_tragend"]}
    summe = r"\frac{@N}{@A} + \frac{@M}{@W}"
    if seite:
        summe = rf"-\frac{{@N}}{{@A}} {'-' if seite.richtung > 0 else '+'} \frac{{@M}}{{@W}}"
        p.formel(n, rf"\min\left[\max\left[\frac{{1}}{{@f}} \cdot \left({summe}\right);\ 0\right];\ 1\right]", werte,
                 titel=T("Druckspannung der Stütze in diesem Flansch, bezogen auf f_yd"),
                 name="Bezogene Druckspannung einer Stütze am Flansch")
    else:
        p.formel(n, rf"\min\left[\frac{{1}}{{@f}} \cdot \left({summe}\right);\ 1\right]", werte,
                 titel=T("Längsspannung der Stütze an dieser Stelle, bezogen auf f_yd"),
                 name="Bezogene Längsspannung einer Stütze")
    return n


class Einleitungsnachweis(Stuetzennachweis):
    """Was beide Arten gemeinsam haben: den Steg, bis er ausweicht."""

    @staticmethod
    def _ausweichen(e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, s_s: Wert, eta: Wert,
                    vom_ende: float, kurz: str) -> Tuple[Wert, krafteinleitung.Ausweichen, Any]:
        """(15) an einer Stelle -- mit ihren Beiwerten, für (16)."""
        h, b, t_w, t_f = _masse(w, k)
        zahlen = dict(t_w=t_w.groesse.si, t_f=t_f.groesse.si, h=h.groesse.si, f_y=e.g("f_y_tragend").si,
                      E=e.g("E_a_tragend").si, gamma_M1=e.g("gamma_M1_tragend").si)
        frei = krafteinleitung.ausweichen(s_s=s_s.groesse.si, b=b.groesse.si, eta=eta.groesse.si, vom_ende=vom_ende,
                                          **zahlen)
        F = w.kraft(f"F_E{kurz}", rf"F_{{E{kurz},Rd}}", frei.F)
        werte = krafteinleitung.ausweichen_schreiben(
            p, w, frei, F=F, ende=(f"k_E{kurz}", "k_E"), s_s=s_s, t_w=t_w, t_f=t_f, h=h, b=b, f_y=e["f_y_tragend"],
            E=e["E_a_tragend"], gamma_M1=e["gamma_M1_tragend"], eta=eta, kurz=kurz,
            titel=T("Der Steg der Stütze, bis er ausweicht"),
            titel_eta=T("Beiwert für die Druckspannung in der Stütze"),
            titel_ende=T("Am Ende der Stütze gilt ein Teil: halb am Rand, ganz ab ihrer halben Höhe"))
        return F, frei, (werte, zahlen)


class Blecheinleitung(Einleitungsnachweis):
    """Der Steg der Stütze gleich hinter einem Blech an ihrem Flansch."""

    THEMA = T("Steg hinter einem Blech")
    ART = "F"
    FELD = "blecheinleitung"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        orte = []
        for i, (stelle, kraft) in enumerate(zip(k.bleche, s.bleche), start=1):
            if stelle.seite.am_steg or not any(abs(x) > NICHTS for x in kraft):
                continue
            p.titel(stelle.name, ebene=4)
            orte.append(Ausnuetzung(T("{name}, Fliessen", name=stelle.name),
                                    self._fliessen(e, p, w, k, stelle, kraft, str(i))))
            if kraft.druck(stelle.b) > NICHTS:
                orte.append(Ausnuetzung(T("{name}, Ausweichen", name=stelle.name),
                                        self._druck(e, p, w, k, stelle, kraft, s, str(i))))
        return massgebend(orte) if orte else OHNE

    @staticmethod
    def _fliessen(e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, s: Blechstelle,
                  kraft: Blechkraft, i: str) -> Vergleich:
        t_w = _masse(w, k)[2]
        l = w.laenge(f"l_{i}", f"l_{i}", s.l)
        ueber = w.laenge(f"c_{i}", f"c_{i}", s.ueber)
        p.wert(ueber, titel=T("So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende der "
                              "Stütze und bis zur halben Lücke zum nächsten Anschluss"),
               referenz=krafteinleitung.REFERENZ_BREITE)
        b = w.laenge(f"b_{i}", f"b_{i}", s.b)
        p.formel(b, r"@l + 2 \cdot @c", {"l": l, "c": ueber}, titel=T("Länge, auf der der Steg trägt"),
                 referenz=krafteinleitung.REFERENZ_FESTIGKEIT, name="Länge des Stegs hinter einem Blech")
        H, V, M = (w.kraft(f"H_{i}", "H_{Ed}", abs(kraft.H)), w.kraft(f"V_{i}", "V_{Ed}", abs(kraft.V)),
                   w.moment(f"M_{i}", "M_{Ed}", abs(kraft.M)))
        sigma = w.spannung(f"sigma_{i}", r"\sigma", (abs(kraft.H) + 6.0 * abs(kraft.M) / s.b) / s.b / t_w.groesse.si,
                           stellen=1)
        p.formel(sigma, r"\frac{1}{@b \cdot @t} \cdot \left(@H + \frac{6 \cdot @M}{@b}\right)",
                 {"b": b, "t": t_w, "H": H, "M": M}, titel=T("Quer zum Flansch, am stärker belasteten Ende"),
                 referenz="nach Vorgabe", name="Spannung im Steg hinter einem Blech")
        tau = w.spannung(f"tau_{i}", r"\tau", abs(kraft.V) / s.b / t_w.groesse.si, stellen=1)
        p.formel(tau, r"\frac{@V}{@b \cdot @t}", {"V": V, "b": b, "t": t_w}, titel=T("Längs zum Flansch"),
                 referenz="nach Vorgabe", name="Schub im Steg hinter einem Blech")
        return vergleichsspannung(p, w, sigma, tau, e["f_yd_tragend"], i)

    def _druck(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, s: Blechstelle,
               kraft: Blechkraft, wirkung: Knotenwirkung, i: str) -> Vergleich:
        F = w.kraft(f"F_{i}", "F_{Ed}", kraft.druck(s.b))
        p.formel(F, r"\frac{6 \cdot @M}{@b} - @H",
                 {"M": w.moment(f"M_{i}", "M_{Ed}", abs(kraft.M)), "b": w.laenge(f"b_{i}", f"b_{i}", s.b),
                  "H": w.kraft(f"Hz_{i}", "H_{Ed}", kraft.H)},
                 titel=T("Der grösste Druck, als wäre er auf der ganzen Länge so gross; H zieht positiv"),
                 referenz="nach Vorgabe", name="Druck eines Blechs auf den Steg")
        eta = _laengs_schreiben(p, w, k, wirkung.neben(s.unten, s.oben), i, e, s.seite)
        R, _, _ = self._ausweichen(e, p, w, k, w.laenge(f"l_{i}", f"l_{i}", s.l), eta, s.vom_ende, i)
        v = Vergleich(F, R)
        v.bedingung(p, T("Druck gegen das Ausweichen des Stegs"))
        return v


class Stegbiegung(Stuetzennachweis):
    """Der Steg der Stütze, an dem ein Blech quer zieht oder drückt."""

    THEMA = T("Biegung des Stegs")
    ART = "m"
    FELD = "stegbiegung"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        am_steg = [(b, x) for b, x in zip(k.bleche, s.bleche) if b.seite.am_steg]
        zuege = stegzuege(am_steg, self._breite(k))
        orte = []
        for i, zug in enumerate(zuege, start=1):
            name = (zug.stellen[0].name if len(zug.stellen) == 1 else
                    T("{einer} und {anderer}", einer=zug.stellen[0].name, anderer=zug.stellen[-1].name))
            if len(zuege) > 1:
                p.titel(name, ebene=4)
            orte.append(Ausnuetzung(name, self._zug(e, p, w, k, zug, s, str(i))))
        return massgebend(orte) if orte else OHNE

    @staticmethod
    def _breite(k: Knotenbausteine) -> float:
        m = k.stuetze.profil.masse
        return (m["h"] - 2.0 * m["t_f"]) * 1e-3

    def _zug(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, zug: Stegzug,
             wirkung: Knotenwirkung, i: str) -> Vergleich:
        """Fliesslinien um das Blech -- siehe Dateikopf."""
        unten, oben = min(s.unten for s in zug.stellen), max(s.oben for s in zug.stellen)
        h, _, t_w, t_f = _masse(w, k)
        l = w.laenge(f"l_{i}", f"l_{i}", zug.l)
        teile, summe = {"l": l}, 0.0
        for j, (s, x) in enumerate(zip(zug.stellen, zug.kraefte), start=1):
            teile[f"H{j}"] = w.kraft(f"H_{i}{j}", f"H_{{{j},Ed}}", abs(x.H))
            teile[f"M{j}"] = w.moment(f"M_{i}{j}", f"M_{{{j},Ed}}", abs(x.M))
            summe += abs(x.H) + 6.0 * abs(x.M) / zug.l
        F = w.kraft(f"F_{i}", "F_{Ed}", summe)
        kraefte = " + ".join(f"@H{j}" for j in range(1, len(zug.stellen) + 1))
        momente = " + ".join(f"@M{j}" for j in range(1, len(zug.stellen) + 1))
        p.formel(F, rf"{kraefte} + \frac{{6 \cdot \left({momente}\right)}}{{@l}}", teile,
                 titel=T("Was quer am Steg zieht, das Moment als gleich grosse Kraft auf der ganzen Länge"),
                 referenz="nach Vorgabe", name="Zug eines Blechs am Steg")
        b_si, t_si = self._breite(k), min(s.t for s in zug.stellen)
        b = w.laenge(f"b_{i}", "b_1", b_si)
        p.formel(b, r"@h - 2 \cdot @t", {"h": h, "t": t_f}, titel=T("Der Steg zwischen den Flanschen"),
                 name="Breite des Stegs zwischen den Flanschen")
        a_si = (b_si - t_si) / 2.0
        a = w.laenge(f"a_{i}", "a_1", a_si)
        p.formel(a, r"\frac{@b - @t}{2}", {"b": b, "t": w.laenge(f"t_{i}", "t", t_si)},
                 titel=T("Vom Blech bis zum Flansch"), name="Abstand eines Blechs am Steg zum Flansch")
        n = _laengs_schreiben(p, w, k, wirkung.neben(unten, oben), i, e)
        m_si = t_w.groesse.si ** 2 * e.g("f_yd_tragend").si / 4.0 * (1.0 - n.groesse.si ** 2)
        m = w.kraft(f"m_{i}", r"m_{Rd}", m_si, stellen=2)
        p.formel(m, r"\frac{\left(@t\right)^{2} \cdot @f}{4} \cdot \left(1 - \left(@n\right)^{2}\right)",
                 {"t": t_w, "f": e["f_yd_tragend"], "n": n},
                 titel=T("Fliessmoment des Stegs je Länge, neben der Längsspannung"), referenz="nach Vorgabe",
                 name="Fliessmoment eines Stegs")
        weit = math.sqrt(b_si * a_si)
        enden = 1.0 if k.ende - oben < weit else 2.0
        n_E = w.zahl(f"n_E{i}", "n_E", enden, stellen=0)
        p.wert(n_E, titel=T("Enden des Blechs, hinter denen der Steg weitergeht, bis die Fliesslinien schliessen"))
        R = w.kraft(f"F_{i}_Rd", "F_{Rd}", 2.0 * m_si * (zug.l / a_si + 2.0 * enden * math.sqrt(b_si / a_si)))
        p.formel(R, r"2 \cdot @m \cdot \left(\frac{@l}{@a} + 2 \cdot @n \cdot \sqrt{\frac{@b}{@a}}\right)",
                 {"m": m, "l": l, "a": a, "n": n_E, "b": b},
                 titel=T("Fliesslinien um das Blech, an den Flanschen gelenkig"), referenz="nach Vorgabe",
                 name="Steg mit Fliesslinien um ein Blech")
        v = Vergleich(F, R)
        v.bedingung(p, T("Zug am Steg gegen seine Biegung"))
        return v


class Druckbeidseits(Einleitungsnachweis):
    """Links und rechts drückt etwas auf denselben Steg."""

    THEMA = T("Druck von beiden Seiten")
    ART = "2F"
    FELD = "druckbeidseits"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        t_f = k.stuetze.profil.masse["t_f"] * 1e-3
        paare = [(a, b) for a, b in combinations(s.druck, 2) if a.trifft(b, t_f)]
        orte = []
        for i, (a, b) in enumerate(paare, start=1):
            name = T("{einer} und {anderer}", einer=a.name, anderer=b.name)
            p.titel(T("{name}, z = {z:.0f} mm", name=name, z=(a.z + b.z) * 5e2), ebene=4)
            staerker, schwaecher = sorted((a, b), key=lambda d: -glatt(d.F))
            orte.append(Ausnuetzung(name, self._paar(e, p, w, k, staerker, schwaecher, s, str(i))))
        return massgebend(orte) if orte else OHNE

    def _paar(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, a: Druckstelle, b: Druckstelle,
              wirkung: Knotenwirkung, i: str) -> Vergleich:
        """``a`` drückt am stärksten."""
        s_s = w.laenge(f"s_{i}", "s_s", min(a.s, b.s))
        p.wert(s_s, titel=T("Die kürzere der beiden Längen, auf denen gedrückt wird"),
               referenz=krafteinleitung.REFERENZ_BEIWERTE)
        schnitte = wirkung.neben(min(a.z, b.z), max(a.z, b.z))
        seite: Seite = groesstes((a.seite, b.seite), lambda x: max(k.stuetze.laengs(s, x) for s in schnitte))
        eta = _laengs_schreiben(p, w, k, schnitte, i, e, seite)
        einzeln, frei, (werte, zahlen) = self._ausweichen(e, p, w, k, s_s, eta, k.ende - max(a.z, b.z), i)
        beide = w.kraft(f"F_B{i}", rf"F_{{B{i},Rd}}", krafteinleitung.beidseitig(frei, **zahlen))
        krafteinleitung.beidseitig_schreiben(p, werte, F=beide, h=_masse(w, k)[0],
                                             titel=T("Dasselbe, wenn von beiden Seiten gleich viel drückt"))
        F_1, F_2 = (w.kraft(f"F_{i}{j}", f"F_{{{j},Ed}}", d.F) for j, d in enumerate((a, b), start=1))
        eta_F = w.zahl(f"eta_F{i}", r"\eta", b.F / beide.groesse.si + (a.F - b.F) / einzeln.groesse.si)
        p.formel(eta_F, r"\frac{@b}{@B} + \frac{@a - @b}{@E}", {"a": F_1, "b": F_2, "B": beide, "E": einzeln},
                 titel=T("Der gemeinsame Teil drückt von beiden Seiten, der Rest von einer"),
                 referenz="nach Vorgabe", name="Ausnützung unter Druck von beiden Seiten")
        v = Vergleich(eta_F, w.zahl("eins", "1", 1.0, stellen=0))
        v.bedingung(p, T("Druck gegen das Ausweichen des Stegs"))
        return v


#: In der Folge ihrer Herleitung.
NACHWEISE: Tuple[Any, ...] = (Blecheinleitung, Stegbiegung, Druckbeidseits)
