"""
opencivil/fundament/konstruktiv.py -- örtliche Pressung, sprödes Versagen und Mindestbewehrung.

VERANTWORTUNG:
Die örtliche Pressung unter der Stütze oder Wand, je Kombination der
Tragsicherheit. Je Richtung oder Lage, ohne Last: sprödes Versagen und
Mindestbewehrung gegen Risse; was sie schreiben (:func:`rissmoment_schreiben`,
:func:`risskraft_schreiben`, :func:`gegen_risskraft`), nimmt auch die
Stützmauer. Was gewählt ist statt nachgewiesen -- Stabenden, Abstand der
Stäbe, Querbewehrung --, steht in :mod:`.ausbildung`, die Überdeckung ist eine
Eingabe.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

from typing import Any, Optional

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import M2, Groesse
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.fundament import schnitte
from opencivil.fundament.gemeinsam import (
    UEBERBEWEHRT, Fundamentnachweis, a_s_schreiben, bewehrung_je_meter, biegewiderstand_schreiben,
    d_schreiben, fall_des_teils, sohlbreite,
)
from opencivil.fundament.geometrie import Querschnittsform, quer
from opencivil.fundament.herleitung import kraft, meter, moment
from opencivil.nachweis import oertliche_pressung, rissgroessen
from opencivil.nachweis.mindestbewehrung import (
    protokoll_zulaessige_stahlspannung, zulaessige_stahlspannung,
)
from opencivil.nachweis.rissanforderung import Rissanforderung


REFERENZ_SPROEDE = "SIA 262:2025, 4.3.1.2"


class OertlichePressung(Fundamentnachweis):
    """
    Die Pressung unter der Stütze oder Wand (SIA 262:2025, 4.2.1.11, (32)):
    N/A_c0 ≤ k_c·f_cd, mit dem Fundament als Bauteil unter ihr. Die Momente
    der Stütze zählen nicht (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Örtliche Pressung")
    ART = "kc"
    FELD = "oertliche_pressung"

    def vorweg(self, e, p, b) -> Any:
        p.annahme(T("Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie "
                    "4.2.1.11 es verlangt."))
        return None

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        fall = fall_des_teils(b, teil)
        g = b.geometrie
        if g.streifen:
            fl = oertliche_pressung.streifen(c=g.c_x, B=g.B_x, h=g.h)
        elif g.rund:
            fl = oertliche_pressung.kreis(D=g.c_x, B_x=g.B_x, B_y=g.B_y, h=g.h)
        else:
            fl = oertliche_pressung.rechteck(c_x=g.c_x, c_y=g.c_y, B_x=g.B_x, B_y=g.B_y, h=g.h)
        streifen = g.streifen
        A_c0 = w.wert("A_c0", "A_{c0}", Groesse.aus_si(fl.A_c0, M2), 3)
        A_c1 = w.wert("A_c1", "A_{c1}", Groesse.aus_si(fl.A_c1, M2), 3)
        a_1 = meter(w, "a_1", "a_1", fl.a_1)
        seite = e["B_x"] if abs(fl.a - g.B_x) <= 1e-12 else e["B_y"]
        p.formel(a_1, r"\min\left[@B;\ @h\right]", {"B": seite, "h": e["h"]},
                 titel=T("Seite der Verteilfläche"), referenz=oertliche_pressung.REFERENZ_FIGUR,
                 name="Seite der Verteilfläche")
        p.wert(A_c0, titel=T("Belastete Fläche unter der Stütze"))
        p.wert(A_c1, titel=T("Verteilfläche, b_1 = b_0 + a_1 − a_0"),
               referenz=oertliche_pressung.REFERENZ_FIGUR)
        k_c = w.zahl("k_c", "k_c", fl.k_c, stellen=3)
        p.formel(k_c, r"\min\left[3.0;\ \max\left[1;\ \sqrt{\frac{@A_c1}{@A_c0}}\right]\right]",
                 {"A_c1": A_c1, "A_c0": A_c0}, titel=T("Beiwert der örtlichen Pressung"),
                 referenz=oertliche_pressung.REFERENZ, name="Beiwert der örtlichen Pressung")
        N = kraft(w, "N_d", "N_d", fall.N, streifen)
        sigma = w.spannung("sigma_c", r"\sigma_c", fall.N / fl.A_c0, stellen=1)
        p.formel(sigma, r"\frac{@N}{@A}", {"N": N, "A": A_c0}, titel=T("Pressung unter der Stütze"),
                 name="Pressung unter der Stütze")
        grenze = w.spannung("sigma_cRd", r"\sigma_{c,Rd}", fl.k_c * e.g("f_cd").si, stellen=1)
        p.formel(grenze, r"@k_c \cdot @f_cd", {"k_c": k_c, "f_cd": e["f_cd"]},
                 titel=T("Erhöhte Druckfestigkeit"), referenz=oertliche_pressung.REFERENZ,
                 name="Erhöhte Druckfestigkeit")
        if fall.N <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=(
                OHNE_EINWIRKUNG if fall.N == 0.0 else T("Die Stütze zieht: Unter ihr drückt nichts.")))
        v = Vergleich(sigma, grenze)
        v.bedingung(p, T("Pressung gegen erhöhte Druckfestigkeit"))
        return Fallausgang(ausgang=v, begruendung=T("Unter der Stütze oder Wand."))


def rissmoment_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, form: Querschnittsform,
                         h: Wert, breite: Optional[Wert]) -> Wert:
    """
    Das Rissmoment des Querschnitts ``form`` der Höhe ``h``, mit f_ct,eff nach
    (99), (100) und t = h/3 -- je Meter, wo ``breite`` fehlt.
    """
    streifen, h_si = breite is None, h.groesse.si
    k_t = rissgroessen.beiwert_dicke(rissgroessen.rissaktive_dicke(h=h_si, zug=False))
    f_ct = rissgroessen.protokoll_zugfestigkeit(
        p, w, k_t=k_t, f_ct_eff=k_t * e.g("f_ctm").si, h=h, f_ctm=e["f_ctm"],
        teiler=rissgroessen.MOMENTENTEILER)
    if form.rechteck is not None:
        M_r = moment(w, "M_Riss", "M_{r}", f_ct.groesse.si * form.rechteck * h_si ** 2 / 6.0,
                     streifen)
        if streifen:
            p.formel(M_r, r"@f_ct \cdot \frac{@h^{2}}{6}", {"f_ct": f_ct, "h": h},
                     titel=T("Rissmoment, je Meter"), referenz=REFERENZ_SPROEDE,
                     name="Rissmoment")
        else:
            p.formel(M_r, r"@f_ct \cdot \frac{@B \cdot @h^{2}}{6}",
                     {"f_ct": f_ct, "B": breite, "h": h},
                     titel=T("Rissmoment"), referenz=REFERENZ_SPROEDE, name="Rissmoment")
        return M_r
    I = w.wert("I", "I", Groesse.aus_si(form.traegheit, M2 * M2), 5)
    z_u = meter(w, "z_u", "z_u", form.schwerpunkt)
    p.wert(I, titel=T("Trägheitsmoment des Querschnitts am Anschnitt"))
    p.wert(z_u, titel=T("Abstand des Schwerpunkts von der Unterkante"))
    M_r = moment(w, "M_Riss", "M_{r}", f_ct.groesse.si * form.traegheit / form.schwerpunkt,
                 streifen)
    p.formel(M_r, r"@f_ct \cdot \frac{@I}{@z_u}", {"f_ct": f_ct, "I": I, "z_u": z_u},
             titel=T("Rissmoment"), referenz=REFERENZ_SPROEDE, name="Rissmoment")
    return M_r


def risskraft_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, h: Wert) -> Wert:
    """Die Kraft, die die gezogene Hälfte eines Bauteils der Dicke ``h`` beim Reissen abgibt, je Meter."""
    h_si = h.groesse.si
    h_eff = rissgroessen.rissaktive_dicke(h=h_si, zug=True, begrenzt=True)
    risskraft = rissgroessen.risskraft_platte(h=h_si, b=1.0, f_ctm=e.g("f_ctm").si, begrenzt=True)
    h_w = meter(w, "h_eff", "h_{eff}", h_eff)
    p.formel(h_w, rf"\min\left[@h;\ {rissgroessen.DICKENGRENZE}\,\mathrm{{m}}\right]",
             {"h": h}, titel=T("Rissaktive Dicke, höchstens 0.5 m"),
             referenz=rissgroessen.REFERENZ_RANDZONE, name="Rissaktive Dicke")
    f_ct = rissgroessen.protokoll_zugfestigkeit(
        p, w, k_t=risskraft.k_t, f_ct_eff=risskraft.f_ct_eff, h=h_w, f_ctm=e["f_ctm"], teiler=1)
    N_r = kraft(w, "N_Riss", "n_r", risskraft.N_Riss, True)
    p.formel(N_r, r"\frac{@h}{2} \cdot @f_ct", {"h": h_w, "f_ct": f_ct},
             titel=T("Risskraft der gezogenen Hälfte, je Meter"),
             referenz=rissgroessen.REFERENZ_RANDZONE, name="Risskraft")
    return N_r


def gegen_risskraft(p: Protokoll, w: Zwischenwerte, e: Eingaben, N_r: Wert, a_s: Wert,
                    durchmesser: Wert, anforderung: Rissanforderung) -> Fallausgang:
    """Die Risskraft gegen die Bewehrung ``a_s`` unter der zulässigen Spannung (Tabelle 17)."""
    sigma_si = zulaessige_stahlspannung(anforderung=anforderung, f_yk=e.g("f_yk").si,
                                        E_s=e.g("E_s").si, f_ctm=e.g("f_ctm").si,
                                        durchmesser=durchmesser.groesse.si)
    sigma = w.spannung("sigma_s_adm", r"\sigma_{s,adm}", sigma_si)
    protokoll_zulaessige_stahlspannung(p, sigma, anforderung=anforderung, f_yk=e["f_yk"],
                                       E_s=e["E_s"], f_ctm=e["f_ctm"],
                                       durchmesser=durchmesser, basis=w.basis)
    R = kraft(w, "N_s", "n_s", a_s.groesse.si * sigma_si, True)
    p.formel(R, r"@a_s \cdot @sigma", {"a_s": a_s, "sigma": sigma},
             titel=T("Was die Bewehrung unter der zulässigen Spannung trägt"),
             name="Kraft der Bewehrung")
    v = Vergleich(N_r, R)
    v.bedingung(p, T("Bewehrung gegen Risskraft"))
    return Fallausgang(ausgang=v, begruendung=T("Gegen Risse aus Zwang."))


class SproedesVersagen(Fundamentnachweis):
    """
    Sprödes Versagen (SIA 262:2025, 4.3.1.2) je Richtung: der Biegewiderstand
    am Anschnitt mindestens das Rissmoment des Querschnitts dort, mit
    f_ct,eff nach (99), (100) und t = h/3.
    """

    THEMA = T("Sprödes Versagen")
    ART = "SV"
    FELD = "sproede"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        form = g.querschnitt(r, g.anschnitt(r))
        wid = schnitte.biegewiderstand(form, bew.a_s(r) * g.B(quer(r)), e.g("f_yd").si,
                                       e.g("f_cd").si, bew.d(r, g.h))
        M_r = rissmoment_schreiben(p, w, e, form, e["h"], sohlbreite(e, b, r))
        d = d_schreiben(p, w, e, b, r, e["h"])
        M_Rd = biegewiderstand_schreiben(p, w, e, form, wid, a_s_schreiben(p, w, e, r), d,
                                         sohlbreite(e, b, r))
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_r, M_Rd)
        v.bedingung(p, T("Biegewiderstand mindestens das Rissmoment"))
        return Fallausgang(ausgang=v, begruendung=T("Am Anschnitt."))


class Mindestbewehrung(Fundamentnachweis):
    """
    Mindestbewehrung gegen Risse je Lage (SIA 262:2025, 4.4.2.3): die Kraft,
    die die gezogene Hälfte beim Reissen abgibt, mit der rissaktiven Dicke
    höchstens 0.5 m wie bei massigen Bauteilen (4.4.2.3.7), gegen die
    Bewehrung unter der zulässigen Spannung der Anforderung (Tabelle 17).
    """

    THEMA = T("Mindestbewehrung gegen Risse")
    ART = "MB"
    FELD = "mindestbewehrung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        N_r = risskraft_schreiben(p, w, e, e["h"])
        if teil.oben:
            a_s = bewehrung_je_meter(p, w, e, "phi_o", "s_o", "a_so", "a_{s,o}")
            durchmesser = e["phi_o"]
        else:
            a_s = a_s_schreiben(p, w, e, teil.richtung)
            durchmesser = e[f"phi_{teil.richtung.value}"]
        return gegen_risskraft(p, w, e, N_r, a_s, durchmesser, self.bauteil.rissanforderung)

    def vorweg(self, e, p, b) -> Any:
        if not self.bauteil.oben:
            p.hinweis(T("Ohne obere Bewehrung bleibt die Oberseite unbewehrt: Risse dort begrenzt "
                        "nichts."))
        return None
