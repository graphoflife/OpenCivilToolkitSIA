"""
opencivil/fundament/querkraft.py -- die Querkraft ohne Bügel in einem Fundament.

VERANTWORTUNG:
Je Kombination der Tragsicherheit und je Richtung die Querkraft ab d_v/2
vom Anschnitt; am Streifen in einer Bodenplatte die Querkraft der Platte.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KNM_PRO_M, KN_PRO_M, Groesse
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.fundament import schnitte
from opencivil.fundament.gemeinsam import (
    REFERENZ_BIEGUNG, REFERENZ_PLATTE, Fundamentnachweis, breite_schreiben, d_platte_schreiben,
    d_schreiben, fall_des_teils, hoehe_schreiben, ohne_druck, ohne_last,
)
from opencivil.fundament.herleitung import kraft, meter, pressung
from opencivil.nachweis.querkraft_ohne_buegel import (
    PLASTISCH, REFERENZ_DEHNUNG, REFERENZ_PLASTISCH, beiwert_k_g, protokoll_ohne_buegel,
    tau_cd_wert,
)


REFERENZ_SCHNITT_V = "SIA 262:2025, 4.3.3.2.1"


class Querkraft(Fundamentnachweis):
    """
    Querkraft ohne Bügel je Richtung (SIA 262:2025, 4.3.3.2): der erste
    Schnitt d_v/2 vom Anschnitt, beim Anzug weitere bis zum Rand, je mit der
    Dehnung aus dem Moment am Schnitt (39).
    """

    THEMA = T("Querkraft")
    ART = "V"
    FELD = "querkraft"

    def vorweg(self, e, p, b) -> Wert:
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = fall_des_teils(b, teil)
        ohne = ohne_druck(fall)
        if ohne is not None:
            return ohne
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        stellen = schnitte.querkraft(g, fall.beton, r, a_s=bew.a_s(r),
                                     d_von_h=lambda h_s: bew.d(r, h_s), f_yd=e.g("f_yd").si,
                                     f_cd=e.g("f_cd").si, E_s=e.g("E_s").si,
                                     tau_cd=e.g("tau_cd").si, k_g=k_g.groesse.si)
        if not stellen:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
                "Der Schnitt d_v/2 vom Anschnitt liegt jenseits des Rands: keine Querkraft."))
        stelle = schnitte.massgebend(stellen)
        if len(stellen) > 2:
            p.text(T("Geschnitten d_v/2 vom Anschnitt und an {n} {n:Stelle|Stellen} weiter aussen "
                     "auf der Schräge, je auf beiden Seiten; hier die massgebende.",
                     n=len(stellen) // 2 - 1))
        streifen = g.streifen
        lage = meter(w, "s", "s", stelle.s)
        p.wert(lage, titel=(T("Schnitt d_v/2 vom Anschnitt, auf der Seite +{r}", r=r.value)
                            if stelle.seite > 0 else
                            T("Schnitt d_v/2 vom Anschnitt, auf der Seite −{r}", r=r.value)),
               referenz=REFERENZ_SCHNITT_V)
        V_Ed = kraft(w, "V_Ed", "V_{Ed}", stelle.V, streifen)
        p.wert(V_Ed, titel=T("Querkraft aus der Pressung jenseits des Schnitts"))
        if stelle.V <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        h = hoehe_schreiben(p, w, e, stelle.h_s)
        d = d_schreiben(p, w, e, b, r, h)
        if abs(stelle.d_v - stelle.d) > 1e-12:
            d_v = w.laenge("d_v", "d_v", stelle.d_v, stellen=0)
            p.wert(d_v, titel=T("Wirksame statische Höhe, über die Breite gemittelt: die "
                                "Oberseite fällt auch quer zum Schnitt"))
        else:
            d_v = d
        punkt = stelle.punkt
        if punkt.grund:
            p.hinweis(punkt.grund)
            return Fallausgang(ausgang=VERFEHLT, begruendung=punkt.grund)
        eps = self._dehnung(p, w, e, stelle, streifen)
        v_Rd = w.wert("v_Rd", "v_{Rd}", Groesse.aus_si(punkt.v_Rd, KN_PRO_M), 1)
        protokoll_ohne_buegel(p, w, v_Rd, k_d=punkt.k_d, eps_v=eps, d=d, d_v=d_v, k_g=k_g,
                              tau_cd=tau_cd_wert(w, e), je_meter=True)
        if streifen:
            V_Rd = v_Rd
        else:
            V_Rd = kraft(w, "V_Rd", "V_{Rd}", stelle.V_Rd, False)
            p.formel(V_Rd, r"@v_Rd \cdot @B", {"v_Rd": v_Rd, "B": breite_schreiben(p, w, e, b, r)},
                     titel=T("Querkraftwiderstand über die ganze Breite"),
                     name="Querkraftwiderstand über die Breite")
        v = Vergleich(V_Ed, V_Rd)
        v.bedingung(p, T("Querkraft gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=(T("d_v/2 vom Anschnitt.") if stelle.erster else
                                                   T("Auf der Schräge des Anzugs.")))

    @staticmethod
    def _dehnung(p: Protokoll, w: Zwischenwerte, e: Eingaben, stelle: schnitte.Querkraftstelle,
                 streifen: bool) -> Wert:
        """ε_v aus dem Moment am Schnitt (39), plastisch (41) -- mit den Momenten je Meter."""
        punkt = stelle.punkt
        eps = w.dehnung("eps_v", r"\varepsilon_v", punkt.eps_v)
        if punkt.plastisch:
            p.formel(eps, rf"{PLASTISCH} \cdot \frac{{@f_yd}}{{@E_s}}",
                     {"f_yd": e["f_yd"], "E_s": e["E_s"]},
                     titel=T("Dehnung der Bewehrung: das Moment übersteigt den Biegewiderstand"),
                     referenz=REFERENZ_PLASTISCH, name="Dehnung der Bewehrung, plastisch")
            return eps
        breite = stelle.breite
        m = w.wert("m_Ed", "m_{Ed}", Groesse.aus_si(stelle.M / breite, KNM_PRO_M), 1)
        m_Rd = w.wert("m_Rd", "m_{Rd}", Groesse.aus_si(stelle.m_Rd, KNM_PRO_M), 1)
        if streifen:
            p.wert(m, titel=T("Moment am Schnitt"))
        else:
            p.wert(m, titel=T("Moment am Schnitt, je Meter Breite"))
        p.wert(m_Rd, titel=T("Biegewiderstand am Schnitt, je Meter Breite"),
               referenz=REFERENZ_BIEGUNG)
        p.formel(eps, r"\frac{@f_yd}{@E_s} \cdot \frac{@m}{@m_Rd}",
                 {"f_yd": e["f_yd"], "E_s": e["E_s"], "m": m, "m_Rd": m_Rd},
                 titel=T("Dehnung der Bewehrung"), referenz=REFERENZ_DEHNUNG,
                 name="Dehnung der Bewehrung")
        return eps


class QuerkraftPlatte(Fundamentnachweis):
    """
    Am Streifen in einer Bodenplatte die Querkraft der Platte neben der
    Vertiefung, sinngemäss wie Figur 24c: der Schnitt 0.5·d_v innerhalb der
    einspringenden Ecke, die Last gleichmässig über die Einzugsbreite, ε_v
    nach Stufe 1 (38) (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Querkraft der Bodenplatte")
    ART = "VP"
    FELD = "querkraft_platte"

    def vorweg(self, e, p, b) -> Wert:
        return beiwert_k_g(p, self.id, e["D_max"], e["f_ck"])

    def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang:
        fall = fall_des_teils(b, teil)
        ohne = ohne_last(fall)
        if ohne is not None:
            return ohne
        g = b.geometrie
        d_P = d_platte_schreiben(p, w, e)
        b_E = e["b_E"]
        rand = g.B_x / 2.0
        x_V = schnitte.schnitt_der_platte_am_streifen(g, d_P.groesse.si)
        if g.seiten_mit_platte == 2:
            jenseits = b_E.groesse.si / 2.0 - x_V
        else:
            jenseits = -rand + b_E.groesse.si - x_V
        q = pressung(w, "q", "q", fall.N / b_E.groesse.si)
        N = kraft(w, "N_d", "N_d", fall.N, True)
        p.formel(q, r"\frac{@N}{@b_E}", {"N": N, "b_E": b_E},
                 titel=T("Pressung, gleichmässig über die Einzugsbreite"),
                 name="Pressung über die Einzugsbreite")
        lage = meter(w, "x_V", "x_V", x_V)
        p.wert(lage, titel=T("Schnitt in der Platte, 0.5·d_v vor der einspringenden Ecke, von "
                             "der Achse"), referenz=REFERENZ_PLATTE)
        if jenseits <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
                "Die Einzugsbreite endet vor dem Schnitt: Durch die Platte geht keine Querkraft."))
        laenge = meter(w, "l_V", "l_V", jenseits)
        p.wert(laenge, titel=T("Belastete Länge jenseits des Schnitts"))
        V_Ed = kraft(w, "V_Ed", "V_{Ed}", fall.N / b_E.groesse.si * jenseits, True)
        p.formel(V_Ed, r"@q \cdot @l", {"q": q, "l": laenge}, titel=T("Querkraft am Schnitt"),
                 name="Querkraft in der Platte")
        f_yd, E_s = e["f_yd"], e["E_s"]
        eps = w.dehnung("eps_v", r"\varepsilon_v", f_yd.groesse.si / E_s.groesse.si)
        p.formel(eps, r"\frac{@f_yd}{@E_s}", {"f_yd": f_yd, "E_s": E_s},
                 titel=T("Dehnung der Bewehrung, Näherungsstufe 1"),
                 referenz="SIA 262:2025, 4.3.3.2.2, (38)", name="Dehnung der Bewehrung")
        k_d = 1.0 / (1.0 + eps.groesse.si * d_P.groesse.si * 1e3 * k_g.groesse.si)
        v_Rd = w.wert("v_Rd", "v_{Rd}", Groesse.aus_si(k_d * e.g("tau_cd").si * d_P.groesse.si,
                                                       KN_PRO_M), 1)
        protokoll_ohne_buegel(p, w, v_Rd, k_d=k_d, eps_v=eps, d=d_P, d_v=d_P, k_g=k_g,
                              tau_cd=tau_cd_wert(w, e), je_meter=True)
        v = Vergleich(V_Ed, v_Rd)
        v.bedingung(p, T("Querkraft gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=T("Schnitt in der Bodenplatte."))
