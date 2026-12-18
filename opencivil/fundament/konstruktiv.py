"""
opencivil/fundament/konstruktiv.py -- örtliche Pressung und konstruktive Regeln.

VERANTWORTUNG:
Die örtliche Pressung unter der Stütze oder Wand, je Kombination der
Tragsicherheit. Je Richtung oder Lage, ohne Last: sprödes Versagen,
Mindestbewehrung gegen Risse, Stababstand, Querbewehrung, Überdeckung und
Verankerung am Rand.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

from typing import Any

from opencivil.core.einheiten import M2, MM2_PRO_M, Groesse
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich,
)
from opencivil.core.sprache import T
from opencivil.fundament import schnitte
from opencivil.fundament.gemeinsam import (
    UEBERBEWEHRT, Fundamentnachweis, a_s_schreiben, bewehrung_je_meter, biegewiderstand_schreiben,
    breite_schreiben, d_mittel_schreiben, d_schreiben, fall_des_teils,
)
from opencivil.fundament.geometrie import quer
from opencivil.fundament.herleitung import kraft, meter, moment, stuetze
from opencivil.nachweis import (
    konstruktive_regeln, oertliche_pressung, rissgroessen, ueberdeckung, verankerung,
)
from opencivil.nachweis.mindestbewehrung import (
    protokoll_zulaessige_stahlspannung, zulaessige_stahlspannung,
)
from opencivil.nachweis.verankerung import Endausbildung
from opencivil.querschnitt.platte import Richtung


REFERENZ_SPROEDE = "SIA 262:2025, 4.3.1.2"
REFERENZ_ANKER = "SIA 262:2025, 5.5.3.7"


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
        grenze = w.spannung("f_cd_kc", r"k_c \cdot f_{cd}", fl.k_c * e.g("f_cd").si, stellen=1)
        p.formel(grenze, r"@k_c \cdot @f_cd", {"k_c": k_c, "f_cd": e["f_cd"]},
                 titel=T("Erhöhte Druckfestigkeit"), referenz=oertliche_pressung.REFERENZ,
                 name="Erhöhte Druckfestigkeit")
        if fall.N <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=(
                OHNE_EINWIRKUNG if fall.N == 0.0 else T("Die Stütze zieht: Unter ihr drückt nichts.")))
        v = Vergleich(sigma, grenze)
        v.bedingung(p, T("Pressung gegen erhöhte Druckfestigkeit"))
        return Fallausgang(ausgang=v, begruendung=T("Unter der Stütze oder Wand."))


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
        s = g.anschnitt(r)
        form = g.querschnitt(r, s)
        breite = 1.0 if g.streifen else g.B(quer(r))
        wid = schnitte.biegewiderstand(form, bew.a_s(r) * breite, e.g("f_yd").si,
                                       e.g("f_cd").si, bew.d(r, g.h))
        k_t = rissgroessen.beiwert_dicke(rissgroessen.rissaktive_dicke(h=g.h, zug=False))
        f_ct = rissgroessen.protokoll_zugfestigkeit(
            p, w, k_t=k_t, f_ct_eff=k_t * e.g("f_ctm").si, h=e["h"], f_ctm=e["f_ctm"],
            teiler=rissgroessen.MOMENTENTEILER)
        streifen = g.streifen
        if form.rechteck is not None:
            M_r = moment(w, "M_Riss", "M_{r}", f_ct.groesse.si * form.rechteck * g.h ** 2 / 6.0,
                         streifen)
            if streifen:
                p.formel(M_r, r"@f_ct \cdot \frac{@h^{2}}{6}", {"f_ct": f_ct, "h": e["h"]},
                         titel=T("Rissmoment, je Meter"), referenz=REFERENZ_SPROEDE,
                         name="Rissmoment")
            else:
                p.formel(M_r, r"@f_ct \cdot \frac{@B \cdot @h^{2}}{6}",
                         {"f_ct": f_ct, "B": breite_schreiben(p, w, e, b, r), "h": e["h"]},
                         titel=T("Rissmoment"), referenz=REFERENZ_SPROEDE, name="Rissmoment")
        else:
            I = w.wert("I", "I", Groesse.aus_si(form.traegheit, M2 * M2), 5)
            z_u = meter(w, "z_u", "z_u", form.schwerpunkt)
            p.wert(I, titel=T("Trägheitsmoment des Querschnitts am Anschnitt"))
            p.wert(z_u, titel=T("Abstand des Schwerpunkts von der Unterkante"))
            M_r = moment(w, "M_Riss", "M_{r}", f_ct.groesse.si * form.traegheit / form.schwerpunkt,
                         streifen)
            p.formel(M_r, r"@f_ct \cdot \frac{@I}{@z_u}", {"f_ct": f_ct, "I": I, "z_u": z_u},
                     titel=T("Rissmoment"), referenz=REFERENZ_SPROEDE, name="Rissmoment")
        stelle = schnitte.Biegestelle(r, s, 1, True, 0.0, g.h, bew.d(r, g.h), form, breite, wid)
        d = d_schreiben(p, w, e, b, r, e["h"])
        M_Rd = biegewiderstand_schreiben(p, w, e, b, stelle, a_s_schreiben(p, w, e, r), d,
                                          breite_schreiben(p, w, e, b, r))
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
        g = b.geometrie
        h_eff = rissgroessen.rissaktive_dicke(h=g.h, zug=True, begrenzt=True)
        risskraft = rissgroessen.risskraft_platte(h=g.h, b=1.0, f_ctm=e.g("f_ctm").si,
                                                  begrenzt=True)
        h_w = meter(w, "h_eff", "h_{eff}", h_eff)
        p.formel(h_w, rf"\min\left[@h;\ {rissgroessen.DICKENGRENZE}\,\mathrm{{m}}\right]",
                 {"h": e["h"]}, titel=T("Rissaktive Dicke, höchstens 0.5 m"),
                 referenz=rissgroessen.REFERENZ_RANDZONE, name="Rissaktive Dicke")
        f_ct = rissgroessen.protokoll_zugfestigkeit(
            p, w, k_t=risskraft.k_t, f_ct_eff=risskraft.f_ct_eff, h=h_w, f_ctm=e["f_ctm"],
            teiler=1)
        N_r = kraft(w, "N_Riss", "n_r", risskraft.N_Riss, True)
        p.formel(N_r, r"\frac{@h}{2} \cdot @f_ct", {"h": h_w, "f_ct": f_ct},
                 titel=T("Risskraft der gezogenen Hälfte, je Meter"),
                 referenz=rissgroessen.REFERENZ_RANDZONE, name="Risskraft")
        if teil.oben:
            a_s = bewehrung_je_meter(p, w, e, "phi_o", "s_o", "a_so", "a_{s,o}")
            durchmesser = e["phi_o"]
        else:
            a_s = a_s_schreiben(p, w, e, teil.richtung)
            durchmesser = e[f"phi_{teil.richtung.value}"]
        anforderung = self.fundament.rissanforderung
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

    def vorweg(self, e, p, b) -> Any:
        if not self.fundament.oben:
            p.hinweis(T("Ohne obere Bewehrung bleibt die Oberseite unbewehrt: Risse dort begrenzt "
                        "nichts."))
        return None


class Stababstand(Fundamentnachweis):
    """Der Abstand der Stäbe je Lage: höchstens 1.2·h und 300 mm (SIA 262:2025, 5.5.3.1)."""

    THEMA = T("Stababstand")
    ART = "s"
    FELD = "stababstand"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        s = e["s_o"] if teil.oben else e[f"s_{teil.richtung.value}"]
        grenze = w.laenge("s_max", "s_{max}", konstruktive_regeln.groesste_teilung(e.g("h").si),
                          stellen=0)
        p.formel(grenze, rf"\min\left[{konstruktive_regeln.TEILUNG_IN_DICKEN} \cdot @h;\ "
                         r"300\,\mathrm{mm}\right]", {"h": e["h"]},
                 titel=T("Grösster Abstand der Stäbe"), referenz=konstruktive_regeln.REFERENZ_TEILUNG,
                 name="Grösster Stababstand")
        v = Vergleich(s, grenze)
        v.bedingung(p, T("Abstand der Stäbe"))
        return Fallausgang(ausgang=v, begruendung=T("Abstand der Stäbe."))


class Querbewehrung(Fundamentnachweis):
    """
    Die Bewehrung quer zur anderen mindestens 20 % von ihr (SIA 262:2025,
    5.5.3.2) -- beim Streifen die Längsbewehrung gegen die Querbewehrung.
    """

    THEMA = T("Querbewehrung")
    ART = "q"
    FELD = "querbewehrung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        r = teil.richtung
        a_s = a_s_schreiben(p, w, e, r)
        andere = a_s_schreiben(p, w, e, quer(r))
        mindestens = w.wert("a_s_min", "a_{s,min}", Groesse.aus_si(
            konstruktive_regeln.QUER_ANTEIL * andere.groesse.si, MM2_PRO_M), 0)
        p.formel(mindestens, rf"{konstruktive_regeln.QUER_ANTEIL} \cdot @a", {"a": andere},
                 titel=T("Mindestens ein Fünftel der Bewehrung quer dazu"),
                 referenz=konstruktive_regeln.REFERENZ_QUER, name="Mindestens quer")
        v = Vergleich(mindestens, a_s)
        v.bedingung(p, T("Bewehrung gegen ihr Minimum"))
        return Fallausgang(ausgang=v, begruendung=T("Verhältnis der beiden Lagen."))


class Ueberdeckung(Fundamentnachweis):
    """Die Überdeckung unten gegen den Boden (SIA 262:2025, 5.2.2.5; Tabelle 18)."""

    THEMA = T("Überdeckung")
    ART = "c"
    FELD = "ueberdeckung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        f = self.fundament
        mindestens = w.laenge("c_min", "c_{nom,min}", ueberdeckung.kleinste_ueberdeckung(
            f.untergrund, f.expositionsklasse), stellen=0)
        p.wert(mindestens, titel=T("Kleinste Überdeckung: {untergrund}",
                                   untergrund=f.untergrund.beschriftung),
               referenz=ueberdeckung.referenz(f.untergrund))
        v = Vergleich(mindestens, e["c_u"])
        v.bedingung(p, T("Überdeckung gegen ihr Minimum"))
        return Fallausgang(ausgang=v, begruendung=T("Unten, gegen den Boden."))


class Verankerung(Fundamentnachweis):
    """
    Die Verankerung der unteren Bewehrung am Rand je Richtung: sie beginnt
    2.5·d_v jenseits des Nachweisschnitts des Durchstanzens, 3·d_v vom Rand
    der Stütze (SIA 262:2025, 5.5.3.7; beim Streifen sinngemäss, 4.3.2.2),
    und reicht bis vor den Rand. Nötig ist l_bd nach (108) mit σ_sd = f_yd,
    mit Endhaken 15·Ø weniger (5.2.5.8); aufgebogen zählt der lotrechte
    Schenkel dazu. Den Querdruck der Pressung rechnet der Nachweis nicht an
    (nach Vorgabe, nicht nachgeschlagen).
    """

    THEMA = T("Verankerung")
    ART = "lb"
    FELD = "verankerung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        f = self.fundament
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        k = r.value
        d_v = d_schreiben(p, w, e, b, r, e["h"]) if g.streifen else d_mittel_schreiben(p, w, e, b)
        c = stuetze(e, r is Richtung.X)
        anfang_si = min(g.c(r) / 2.0 + 3.0 * d_v.groesse.si, g.B(r) / 2.0)
        anfang = meter(w, "x_A", "x_A", anfang_si)
        p.formel(anfang, r"\min\left[\frac{@c}{2} + 3 \cdot @d_v;\ \frac{@B}{2}\right]",
                 {"c": c, "d_v": d_v, "B": e[f"B_{k}"]},
                 titel=T("Beginn der Verankerung, von der Achse"), referenz=REFERENZ_ANKER,
                 name="Beginn der Verankerung")
        gerade_si = g.B(r) / 2.0 - bew.c_s - anfang_si
        if gerade_si > 0.0:
            gerade = w.laenge("l_g", "l_{g}", gerade_si, stellen=0)
            p.formel(gerade, r"\frac{@B}{2} - @c_s - @x_A",
                     {"B": e[f"B_{k}"], "c_s": e["c_s"], "x_A": anfang},
                     titel=T("Gerade Länge bis vor den Rand"), name="Gerade Länge der Verankerung")
        else:
            gerade_si = 0.0
            gerade = w.laenge("l_g", "l_{g}", gerade_si, stellen=0)
            p.wert(gerade, titel=T("Die Verankerung beginnt erst am Rand: Gerade bleibt keine "
                                   "Länge."))
        if f.endausbildung is Endausbildung.AUFGEBOGEN:
            h_rand = g.hoehe_im_schnitt(r, g.B(r) / 2.0)
            c_oben = bew.c_o if bew.oben else bew.c_u
            schenkel_si = max(0.0, h_rand - bew.c_u - c_oben)
            schenkel = w.laenge("l_s", "l_{s}", schenkel_si, stellen=0)
            p.wert(schenkel, titel=T("Lotrechter Schenkel am Rand, zwischen den Überdeckungen"))
            vorhanden = w.laenge("l_vorh", r"l_{b,vorh}", gerade_si + schenkel_si, stellen=0)
            p.formel(vorhanden, r"@l_g + @l_s", {"l_g": gerade, "l_s": schenkel},
                     titel=T("Vorhandene Länge"), name="Vorhandene Länge")
        else:
            vorhanden = gerade
        phi = e[f"phi_{k}"]
        c_s_licht = w.laenge("c_s_licht", "c_s", bew.s[r] - bew.phi[r], stellen=0)
        p.formel(c_s_licht, r"@s - @phi", {"s": e[f"s_{k}"], "phi": phi},
                 titel=T("Lichter Abstand der Stäbe"), name="Lichter Abstand")
        c_y = w.laenge("c_y", "c_y", bew.c_u + bew.davor(r), stellen=0)
        if bew.davor(r) > 0.0:
            p.formel(c_y, r"@c_u + @phi_u", {"c_u": e["c_u"], "phi_u": e[f"phi_{quer(r).value}"]},
                     titel=T("Überdeckung unter der Lage"), name="Überdeckung unter der Lage")
        else:
            c_y = e["c_u"]
        noetig = verankerung.schreiben(
            p, w, durchmesser=phi, sigma_sd=e["f_yd"], f_ck=e["f_ck"], c_s=c_s_licht,
            c_x=e["c_s"], c_y=c_y, haken=f.endausbildung is Endausbildung.HAKEN)
        v = Vergleich(noetig, vorhanden)
        v.bedingung(p, T("Vorhandene gegen nötige Verankerungslänge"))
        if vorhanden.groesse.si <= 0.0:
            return Fallausgang(ausgang=v, begruendung=T(
                "Die Verankerung beginnt erst am Rand: Dort braucht es aufgebogene Stäbe."))
        return Fallausgang(ausgang=v, begruendung=T("Am Rand, {wie}.",
                                                    wie=f.endausbildung.beschriftung))
