"""
opencivil/fundament/durchstanzen.py -- das Durchstanzen am Einzelfundament.

VERANTWORTUNG:
Je Kombination der Tragsicherheit, ohne Durchstanzbewehrung, mit dem
Rechenweg der App «Durchstanzen» (:mod:`opencivil.durchstanzen`); in einer
Bodenplatte dazu der Schnitt in der Platte.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, List, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import M2, MM, Groesse
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Vergleich,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.durchstanzen.nachweis import TOTALEINSTURZ, hinweis_verformungsvermoegen
from opencivil.durchstanzen.pruefung import beiwert_k_e, beiwert_k_r, kreisdurchmesser
from opencivil.durchstanzen.rotation import R_S
from opencivil.durchstanzen.schnitt import auswerten
from opencivil.durchstanzen.stelle import Naeherungsstufe
from opencivil.fundament import schnitte
from opencivil.fundament.bauteil import Fundamentbefund, Lastfall
from opencivil.fundament.gemeinsam import (
    REFERENZ_PLATTE, Fundamentnachweis, d_mittel_schreiben, d_platte_schreiben, fall_des_teils,
    ohne_druck, ohne_last,
)
from opencivil.fundament.geometrie import Form
from opencivil.fundament.herleitung import kraft, meter, pressung
from opencivil.nachweis.querkraft_ohne_buegel import beiwert_k_g, tau_cd_wert
from opencivil.querschnitt.platte import Richtung


REFERENZ_DURCHSTANZEN = "SIA 262:2025, 4.3.6.3.1, (58)"
REFERENZ_K_R = "SIA 262:2025, 4.3.6.3.1, (59)"
REFERENZ_PSI = "SIA 262:2025, 4.3.6.4.1, (60)"
REFERENZ_K_E = "SIA 262:2025, 4.3.6.2.4, (57)"
REFERENZ_ABZUG = "SIA 262:2025, 4.3.6.2.6"
REFERENZ_SCHNITT_D = "SIA 262:2025, 4.3.6.2.2"


@dataclass(frozen=True)
class Durchstanzpunkt:
    """Ein Schnitt um die Stütze, gerechnet: was wirkt und was widersteht."""

    schnitt: schnitte.Rundschnitt
    abzug: float
    V_red: float
    e_u: float
    b: float
    k_e: float
    k_r: float
    V_Rd: float

    @property
    def grad(self) -> float:
        return math.inf if self.V_red <= 0.0 else self.V_Rd / self.V_red


class Durchstanzen(Fundamentnachweis):
    """
    Durchstanzen der Stütze durch das Einzelfundament, ohne
    Durchstanzbewehrung (SIA 262:2025, 4.3.6): der geschlossene Schnitt
    d_v/2 um die Stütze, beim Anzug dazu Schnitte weiter aussen. Die Pressung
    innerhalb des Schnitts zählt ab (4.3.6.2.6); e_u aus den Momenten der
    Stütze (57). ψ nach (60) mit r_s von der Achse bis zum Rand je Richtung
    und m_sd/m_Rd = 1, wie in Stufe 1 (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Durchstanzen")
    ART = "DS"
    FELD = "durchstanzen"

    def vorweg(self, e, p, b) -> Any:
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = fall_des_teils(b, teil)
        ohne = ohne_druck(fall)
        if ohne is not None:
            return ohne
        psi, d_v = _psi_schreiben(p, w, e, b)
        punkte = self._punkte(e, b, fall, k_g.groesse.si, psi.groesse.si)
        punkt = min(punkte, key=lambda q: q.grad)
        if len(punkte) > 1:
            p.text(T("Geschnitten d_v/2 um die Stütze und an {n} {n:Stelle|Stellen} weiter aussen "
                     "auf der Schräge, je mit der kleinsten Höhe auf dem Schnitt; hier der "
                     "massgebende.",
                     n=len(punkte) - 1))
        return self._schreiben(p, w, e, b, fall, punkt, psi, k_g, d_v)

    def _punkte(self, e: Eingaben, b: Fundamentbefund, fall: Lastfall, k_g: float,
                psi: float) -> List[Durchstanzpunkt]:
        g, bew = b.geometrie, b.bewehrung
        tau_cd = e.g("tau_cd").si

        def d_v_bei(abstand: float) -> float:
            return bew.d_mittel(schnitte.kleinste_hoehe(g, abstand))

        erster = d_v_bei(0.0) / 2.0
        for _ in range(20):
            erster = d_v_bei(erster) / 2.0
        abstaende = (schnitte.abstaende_im_anzug(g, erster) if g.form is Form.ANZUG
                     else [erster])
        k = fall.kombination
        e_u = math.hypot(k.M_x.si, k.M_y.si) / fall.N if fall.N > 0.0 else 0.0
        punkte = []
        for abstand in abstaende:
            d_v = d_v_bei(abstand)
            if d_v <= 0.0:
                continue
            schnitt = schnitte.rundschnitt(g, abstand, d_v)
            abzug = fall.beton.ueber(schnitt.polygon)[0]
            b_kreis = kreisdurchmesser(schnitt.flaeche)
            k_e = beiwert_k_e(e_u, b_kreis)
            k_r = beiwert_k_r(psi, d_v, k_g)
            punkte.append(Durchstanzpunkt(schnitt, abzug, fall.N - abzug, e_u, b_kreis, k_e, k_r,
                                          k_r * tau_cd * d_v * k_e * schnitt.u))
        return punkte

    def _schreiben(self, p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund,
                   fall: Lastfall, q: Durchstanzpunkt, psi: Wert, k_g: Wert,
                   d_mittel: Wert) -> Fallausgang:
        k = fall.kombination
        abstand = meter(w, "a", "a", q.schnitt.abstand)
        p.wert(abstand, titel=T("Abstand des Schnitts vom Rand der Stütze"),
               referenz=REFERENZ_SCHNITT_D)
        if abs(q.schnitt.d_v - d_mittel.groesse.si) > 1e-12:
            d_v = w.laenge("d_v_a", "d_{v,a}", q.schnitt.d_v, stellen=0)
            p.wert(d_v, titel=T("Statische Höhe, die kleinste auf dem Schnitt"))
        else:
            d_v = d_mittel
        u = meter(w, "u", "u", q.schnitt.u)
        p.wert(u, titel=T("Umfang des Schnitts, so weit er in der Sohle liegt; an Seiten über "
                          "3·d_v zählen je 1.5·d_v von der Ecke"), referenz=REFERENZ_SCHNITT_D)
        A = w.wert("A_u", "A_u", Groesse.aus_si(q.schnitt.flaeche, M2), 3)
        p.wert(A, titel=T("Fläche innerhalb des Schnitts"))
        V_d = kraft(w, "V_d", "V_d", fall.N, False)
        p.wert(V_d, titel=T("Last der Stütze"))
        abzug = kraft(w, "V_p", r"\Delta V_d", q.abzug, False)
        p.wert(abzug, titel=T("Pressung innerhalb des Schnitts"), referenz=REFERENZ_ABZUG)
        V_red = kraft(w, "V_red", "V_{d,red}", q.V_red, False)
        p.formel(V_red, r"@V_d - @dV", {"V_d": V_d, "dV": abzug},
                 titel=T("Massgebende Querkraft"), referenz=REFERENZ_ABZUG,
                 name="Massgebende Querkraft beim Durchstanzen")
        if q.V_red <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        k_e = _k_e_schreiben(p, w, k, V_d, A, q)
        k_r = w.zahl("k_r", "k_r", q.k_r, stellen=3)
        p.formel(k_r, r"\min\left[2;\ \frac{1}{0.45 + 0.18 \cdot @psi \cdot @d \cdot @k_g}\right]",
                 {"psi": psi, "d": d_v, "k_g": k_g}, empirisch={"d": MM},
                 titel=T("Beiwert der Rotation"), referenz=REFERENZ_K_R, name="Beiwert k_r")
        V_Rd = kraft(w, "V_Rd", "V_{Rd,c}", q.V_Rd, False)
        p.formel(V_Rd, r"@k_r \cdot @tau_cd \cdot @d_v \cdot @k_e \cdot @u",
                 {"k_r": k_r, "tau_cd": tau_cd_wert(w, e), "d_v": d_v, "k_e": k_e, "u": u},
                 titel=T("Durchstanzwiderstand ohne Durchstanzbewehrung"),
                 referenz=REFERENZ_DURCHSTANZEN, name="Durchstanzwiderstand")
        v = Vergleich(V_red, V_Rd)
        v.bedingung(p, T("Querkraft gegen Durchstanzwiderstand"))
        if v.erfuellt:
            hinweis_verformungsvermoegen(p, psi)
            p.hinweis(TOTALEINSTURZ)
        return Fallausgang(ausgang=v, begruendung=(
            T("Ohne Durchstanzbewehrung.") if v.erfuellt else
            T("Ohne Durchstanzbewehrung nicht erfüllt: Es bräuchte eine Durchstanzbewehrung "
              "oder ein dickeres Fundament.")))


def _psi_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben,
                   b: Fundamentbefund) -> Tuple[Wert, Wert]:
    """
    ψ je Richtung nach (60), r_s bis zum Rand, m_sd/m_Rd = 1; die grössere
    gilt. Zurück kommen ψ und d_v an der Stütze.
    """
    g = b.geometrie
    d = d_mittel_schreiben(p, w, e, b)
    d_si = d.groesse.si
    faktor = Naeherungsstufe.EINS.faktor
    f_yd, E_s = e["f_yd"], e["E_s"]
    psis = []
    for r in (Richtung.X, Richtung.Y):
        k = r.value
        r_s = meter(w, f"r_s{k}", f"r_{{s{k}}}", g.B(r) / 2.0)
        p.formel(r_s, r"\frac{@B}{2}", {"B": e[f"B_{k}"]},
                 titel=T("Von der Achse bis zum Rand in {k}", k=k), name="Abstand bis zum Rand")
        psi = w.zahl(f"psi_{k}", rf"\psi_{k}", faktor * r_s.groesse.si / d_si * f_yd.groesse.si
                     / E_s.groesse.si, stellen=4)
        p.formel(psi, rf"{faktor} \cdot \frac{{@r_s}}{{@d}} \cdot \frac{{@f_yd}}{{@E_s}}",
                 {"r_s": r_s, "d": d, "f_yd": f_yd, "E_s": E_s},
                 titel=T("Rotation in {k}, mit m_sd/m_Rd = 1", k=k), referenz=REFERENZ_PSI,
                 name="Rotation des Fundaments")
        psis.append(psi)
    psi = w.zahl("psi", r"\psi", max(q.groesse.si for q in psis), stellen=4)
    p.formel(psi, r"\max\left[@psi_x;\ @psi_y\right]", {"psi_x": psis[0], "psi_y": psis[1]},
             titel=T("Massgebende Rotation: die grössere"), referenz="SIA 262:2025, 4.3.6.4.1",
             name="Massgebende Rotation")
    return psi, d


def _k_e_schreiben(p: Protokoll, w: Zwischenwerte, k, V_d: Wert, A: Wert,
                   q: Durchstanzpunkt) -> Wert:
    """k_e aus der Ausmitte der Stützenlast (57)."""
    if q.e_u == 0.0:
        k_e = w.zahl("k_e", "k_e", 1.0, stellen=3)
        p.wert(k_e, titel=T("Ohne Moment der Stütze keine Ausmitte"), referenz=REFERENZ_K_E)
        return k_e
    M_x = w.wert("M_x", "M_x", k.M_x, 1)
    M_y = w.wert("M_y", "M_y", k.M_y, 1)
    e_u = meter(w, "e_u", "e_u", q.e_u)
    p.formel(e_u, r"\frac{\sqrt{@M_x^{2} + @M_y^{2}}}{@V_d}", {"M_x": M_x, "M_y": M_y, "V_d": V_d},
             titel=T("Ausmitte der Stützenlast zum Schwerpunkt des Schnitts"),
             referenz=REFERENZ_K_E, name="Ausmitte der Stützenlast")
    b_kreis = meter(w, "b_u", "b", q.b)
    p.formel(b_kreis, r"\sqrt{\frac{4 \cdot @A}{\pi}}", {"A": A},
             titel=T("Durchmesser des Kreises gleicher Fläche"), referenz=REFERENZ_K_E,
             name="Durchmesser des flächengleichen Kreises")
    k_e = w.zahl("k_e", "k_e", q.k_e, stellen=3)
    p.formel(k_e, r"\frac{1}{1 + \frac{@e_u}{@b}}", {"e_u": e_u, "b": b_kreis},
             titel=T("Beiwert der Ausmitte"), referenz=REFERENZ_K_E, name="Beiwert k_e")
    return k_e


class DurchstanzenPlatte(Fundamentnachweis):
    """
    In einer Bodenplatte: der Schnitt in der Platte 0.5·d_v innerhalb der
    einspringenden Ecke (SIA 262:2025, Figur 24c). Die Last verteilt sich
    gleichmässig über die Einzugsfläche; durch den Schnitt geht, was
    ausserhalb liegt. ψ mit r_s = 0.22·√A_E und m_sd/m_Rd = 1 (nach Vorgabe,
    nicht nachgeschlagen).
    """

    THEMA = T("Durchstanzen der Bodenplatte")
    ART = "DSP"
    FELD = "durchstanzen_platte"

    def vorweg(self, e, p, b) -> Wert:
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = fall_des_teils(b, teil)
        ohne = ohne_last(fall)
        if ohne is not None:
            return ohne
        g = b.geometrie
        d_P = d_platte_schreiben(p, w, e)
        kandidat = schnitte.schnitt_in_der_platte(g, d_P.groesse.si)
        if kandidat is None:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Vertiefung ist so knapp um die Stütze, dass in der Platte kein Schnitt "
                "Platz hat."))
        auswertung = auswerten(kandidat, d_v=d_P.groesse.si, achse=(0.0, 0.0))
        A_E = e["A_E"]
        q = pressung(w, "q", "q", fall.N / A_E.groesse.si)
        V_d = kraft(w, "V_d", "V_d", fall.N, False)
        p.formel(q, r"\frac{@V_d}{@A_E}", {"V_d": V_d, "A_E": A_E},
                 titel=T("Pressung, gleichmässig über die Einzugsfläche"),
                 name="Pressung über die Einzugsfläche")
        A = w.wert("A_u", "A_u", Groesse.aus_si(auswertung.flaeche, M2), 3)
        p.wert(A, titel=T("Fläche innerhalb des Schnitts"), referenz=REFERENZ_PLATTE)
        aussen = max(0.0, A_E.groesse.si - auswertung.flaeche)
        V_red = kraft(w, "V_red", "V_{d,red}", fall.N / A_E.groesse.si * aussen, False)
        p.formel(V_red, r"@q \cdot \left(@A_E - @A\right)", {"q": q, "A_E": A_E, "A": A},
                 titel=T("Querkraft durch den Schnitt: die Pressung ausserhalb"),
                 name="Querkraft durch den Schnitt in der Platte")
        if aussen <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        u = meter(w, "u", "u", auswertung.u)
        p.wert(u, titel=T("Umfang des Schnitts; an Seiten über 3·d_v zählen je 1.5·d_v von der "
                          "Ecke"), referenz=REFERENZ_PLATTE)
        r_s = meter(w, "r_s", "r_s", R_S * math.sqrt(A_E.groesse.si))
        p.formel(r_s, rf"{R_S} \cdot \sqrt{{@A_E}}", {"A_E": A_E},
                 titel=T("Abstand zum Momentennullpunkt, aus der Einzugsfläche"),
                 referenz="SIA 262:2025, 4.3.6.4.4", name="Abstand zum Momentennullpunkt")
        faktor = Naeherungsstufe.EINS.faktor
        f_yd, E_s = e["f_yd"], e["E_s"]
        psi = w.zahl("psi", r"\psi", faktor * r_s.groesse.si / d_P.groesse.si * f_yd.groesse.si
                     / E_s.groesse.si, stellen=4)
        p.formel(psi, rf"{faktor} \cdot \frac{{@r_s}}{{@d}} \cdot \frac{{@f_yd}}{{@E_s}}",
                 {"r_s": r_s, "d": d_P, "f_yd": f_yd, "E_s": E_s},
                 titel=T("Rotation der Platte, mit m_sd/m_Rd = 1"), referenz=REFERENZ_PSI,
                 name="Rotation der Platte")
        k_r = w.zahl("k_r", "k_r", beiwert_k_r(psi.groesse.si, d_P.groesse.si, k_g.groesse.si),
                     stellen=3)
        p.formel(k_r, r"\min\left[2;\ \frac{1}{0.45 + 0.18 \cdot @psi \cdot @d \cdot @k_g}\right]",
                 {"psi": psi, "d": d_P, "k_g": k_g}, empirisch={"d": MM},
                 titel=T("Beiwert der Rotation"), referenz=REFERENZ_K_R, name="Beiwert k_r")
        k = fall.kombination
        e_u = math.hypot(k.M_x.si, k.M_y.si) / fall.N if fall.N > 0.0 else 0.0
        b_kreis = kreisdurchmesser(auswertung.flaeche)
        punkt = Durchstanzpunkt(schnitte.Rundschnitt(0.0, d_P.groesse.si, auswertung), 0.0,
                                V_red.groesse.si, e_u, b_kreis, beiwert_k_e(e_u, b_kreis),
                                k_r.groesse.si, 0.0)
        k_e = _k_e_schreiben(p, w, k, V_d, A, punkt)
        V_Rd = kraft(w, "V_Rd", "V_{Rd,c}", k_r.groesse.si * e.g("tau_cd").si * d_P.groesse.si
                     * k_e.groesse.si * auswertung.u, False)
        p.formel(V_Rd, r"@k_r \cdot @tau_cd \cdot @d_v \cdot @k_e \cdot @u",
                 {"k_r": k_r, "tau_cd": tau_cd_wert(w, e), "d_v": d_P, "k_e": k_e, "u": u},
                 titel=T("Durchstanzwiderstand der Platte"), referenz=REFERENZ_DURCHSTANZEN,
                 name="Durchstanzwiderstand der Platte")
        v = Vergleich(V_red, V_Rd)
        v.bedingung(p, T("Querkraft gegen Durchstanzwiderstand"))
        return Fallausgang(ausgang=v, begruendung=T("Schnitt in der Bodenplatte."))
