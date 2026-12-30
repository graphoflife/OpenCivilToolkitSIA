"""
opencivil/fundament/biegung.py -- die Biegung eines Fundaments aus Stahlbeton.

VERANTWORTUNG:
Je Kombination der Tragsicherheit und je Richtung die Biegung
(:mod:`.schnitte`), dazu die obere Bewehrung, wo die Fuge klafft: sie trägt
das Gewicht über dem abgehobenen Teil, mit γ_G,sup und gleichmässig
verteilt (nach Vorgabe, nicht nachgeschlagen). Je Richtung, ohne Last, die
Druckzonenhöhe.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

from typing import Optional

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import M2, Groesse, groesstes, kleinstes
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, OHNE_EINWIRKUNG, UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.fundament import schnitte
from opencivil.fundament.bauteil import Lastfaktor
from opencivil.fundament.gemeinsam import (
    REFERENZ_BIEGUNG, STUETZE_ZIEHT, UEBERBEWEHRT, Fundamentnachweis, a_s_schreiben,
    bewehrung_je_meter, biegewiderstand_schreiben, d_schreiben, fall_des_teils, hoehe_schreiben,
    ohne_druck, sohlbreite, stelle_schreiben,
)
from opencivil.fundament.geometrie import quer
from opencivil.fundament.herleitung import pressung
from opencivil.nachweis import duktilitaet
from opencivil.nachweis.groessen import kraft, meter, moment


class Biegung(Fundamentnachweis):
    """
    Biegung am Anschnitt je Richtung, beim Anzug dazu auf der Schräge
    (:func:`.schnitte.biegung`): das Moment der Pressung jenseits des
    Schnitts gegen den Biegewiderstand der unteren Bewehrung.
    """

    THEMA = T("Biegung")
    ART = "M"
    FELD = "biegung"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        fall = fall_des_teils(b, teil)
        ohne = ohne_druck(fall)
        if ohne is not None:
            return ohne
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        stellen = schnitte.biegung(g, fall.beton, r, a_s=bew.a_s(r),
                                   d_von_h=lambda h_s: bew.d(r, h_s),
                                   f_yd=e.g("f_yd").si, f_cd=e.g("f_cd").si)
        stelle = kleinstes(stellen, lambda s: s.grad)
        if len(stellen) > 2:
            p.text(T("Geschnitten am Anschnitt und an {n} {n:Stelle|Stellen} auf der Schräge, je "
                     "auf beiden Seiten; hier die massgebende.", n=len(stellen) // 2 - 1))
        stelle_schreiben(p, w, r, stelle.s, stelle.seite, stelle.anschnitt)
        M_Ed = moment(w, "M_Ed", "M_{Ed}", stelle.M, g.streifen)
        p.wert(M_Ed, titel=T("Moment aus der Pressung jenseits des Schnitts"))
        if stelle.M <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        h = hoehe_schreiben(p, w, e, stelle.h_s)
        d = d_schreiben(p, w, e, b, r, h)
        M_Rd = biegewiderstand_schreiben(p, w, e, stelle.form, stelle.widerstand,
                                          a_s_schreiben(p, w, e, r), d, sohlbreite(e, b, r))
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_Ed, M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand"))
        return Fallausgang(ausgang=v, begruendung=(T("Am Anschnitt.") if stelle.anschnitt else
                                                   T("Auf der Schräge des Anzugs.")))


def druckzone_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, x_si: float,
                        d: Wert) -> Fallausgang:
    """Die Druckzonenhöhe ``x_si`` am Anschnitt gegen ihre Grenze (SIA 262:2025, 4.1.4.2.5)."""
    x = w.laenge("x", "x", x_si)
    p.wert(x, titel=T("Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung"),
           referenz=REFERENZ_BIEGUNG)
    verhaeltnis = w.zahl("x_d", r"\left(x/d\right)", x_si / d.groesse.si, stellen=3)
    p.formel(verhaeltnis, r"\frac{@x}{@d}", {"x": x, "d": d},
             titel=T("Bezogene Druckzonenhöhe"), name="Bezogene Druckzonenhöhe")
    grenze = w.zahl("x_d_grenze", r"\left(x/d\right)_{max}",
                    duktilitaet.grenze(duktilitaet.BEIWERT, e.g("f_yd").si), stellen=3)
    duktilitaet.protokoll_grenze(p, w, grenze, beiwert=duktilitaet.BEIWERT, f_yd=e["f_yd"])
    v = Vergleich(verhaeltnis, grenze)
    v.bedingung(p, T("Druckzonenhöhe gegen ihre Grenze"))
    return Fallausgang(ausgang=v, begruendung=T("Am Anschnitt."))


class Druckzonenhoehe(Fundamentnachweis):
    """Die Druckzonenhöhe am Anschnitt je Richtung: x/d ≤ 0.35·435/f_yd (SIA 262:2025, 4.1.4.2.5)."""

    THEMA = T("Druckzonenhöhe")
    ART = "x/d"
    FELD = "druckzone"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        hindernis = duktilitaet.hindernis([self.bauteil.stahl], e.g("f_ck").si)
        if hindernis:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=hindernis)
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        d_si = bew.d(r, g.h)
        wid = schnitte.biegewiderstand(g.querschnitt(r, g.anschnitt(r)), bew.a_s(r) * g.B(quer(r)),
                                       e.g("f_yd").si, e.g("f_cd").si, d_si)
        d = d_schreiben(p, w, e, b, r, e["h"])
        if wid is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        return druckzone_schreiben(p, w, e, wid.x, d)


class ObereBewehrung(Fundamentnachweis):
    """
    Wo die Fuge klafft, hängt das Gewicht über dem abgehobenen Teil am
    Fundament: die obere Bewehrung trägt es als Kragarm vom Anschnitt, mit
    γ_G,sup, gleichmässig über die Sohle verteilt (nach Vorgabe, nicht
    nachgeschlagen). Die Fuge zählt mit dem Gewicht unter γ_G,inf, wo sie
    am weitesten klafft. Ohne obere Bewehrung ist der Nachweis nicht
    erfüllt. Klafft sie nicht jenseits des Anschnitts, stellt sich die
    Frage nicht: keine Zeile in der Zusammenfassung (Benutzer, 2026-12-21).
    """

    THEMA = T("Obere Bewehrung")
    LANGNAME = T("Biegung oben")
    ART = "Mo"
    FELD = "oben"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Optional[Fallausgang]:
        g, bew, r = b.geometrie, b.bewehrung, teil.richtung
        fall = fall_des_teils(b, teil)
        if fall.N < 0.0:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=STUETZE_ZIEHT)
        druck = fall.pressungen[Lastfaktor.INF]
        if druck is None and fall.sohle[Lastfaktor.INF].N <= 0.0:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Mit dem Gewicht unter γ_G,inf drückt das Fundament nicht auf den Boden: Es hebt "
                "ab."))
        if druck is None:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Mit dem Gewicht unter γ_G,inf liegt die Resultierende nicht innerhalb der Sohle: "
                "Wie weit die Fuge klafft, lässt sich so nicht bestimmen."))
        if not druck.klafft:
            p.text(T("Die Fuge klafft nicht: Oben zieht nichts."))
            return None
        flaeche = schnitte.abgehoben(druck)
        s = g.anschnitt(r)
        seite, A, M_A = groesstes(((seite, *schnitte.jenseits_flaeche(flaeche, r, s, seite))
                                   for seite in (1, -1)), lambda t: t[2])
        if A <= 0.0:
            p.text(T("Die Fuge klafft nur innerhalb des Anschnitts: Oben zieht nichts."))
            return None
        streifen = g.streifen
        stelle_schreiben(p, w, r, s, seite, True)
        A_ab = w.wert("A_ab", "A_{ab}", Groesse.aus_si(A, M2), 3)
        p.wert(A_ab, titel=T("Abgehobene Fläche jenseits des Anschnitts, mit dem Gewicht unter "
                             "γ_G,inf"))
        g_m = pressung(w, "g_m", "g_m", b.G / g.A)
        G = kraft(w, "G", "G", b.G, streifen)
        p.formel(g_m, r"\frac{@G}{@A}" if not streifen else r"\frac{@G}{@B}",
                 {"G": G, "A": w.wert("A", "A", Groesse.aus_si(g.A, M2), 2)} if not streifen else
                 {"G": G, "B": e["B_x"]},
                 titel=T("Gewicht von Fundament und Auflast, gleichmässig über die Sohle"),
                 name="Gewicht je Fläche")
        hebel = meter(w, "a_ab", "a_{ab}", M_A / A)
        p.wert(hebel, titel=T("Abstand ihres Schwerpunkts vom Anschnitt"))
        gamma = e["gamma_G_sup"]
        M_Ed = moment(w, "M_Ed", "M_{Ed}", gamma.groesse.si * b.G / g.A * M_A, streifen)
        p.formel(M_Ed, r"@gamma \cdot @g_m \cdot @A \cdot @a", {"gamma": gamma, "g_m": g_m,
                                                               "A": A_ab, "a": hebel},
                 titel=T("Moment oben am Anschnitt"), name="Moment oben am Anschnitt")
        if not bew.oben:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Die Fuge klafft: Über dem abgehobenen Teil hängt das Gewicht am Fundament, und "
                "ohne obere Bewehrung trägt es nichts."))
        d_si = bew.d_oben(g.hoehe_im_schnitt(r, s))
        form = g.querschnitt(r, s)
        wid = schnitte.biegewiderstand(form, bew.a_s_oben * g.B(quer(r)), e.g("f_yd").si,
                                       e.g("f_cd").si, d_si, von_oben=False)
        d = w.laenge("d_o", "d_o", d_si, stellen=0)
        p.formel(d, r"@h - @c_o - @phi_o", {"h": e["h"], "c_o": e["c_o"], "phi_o": e["phi_o"]},
                 titel=T("Statische Höhe oben, bis zur Mitte beider Lagen"),
                 name="Statische Höhe oben")
        a_s = bewehrung_je_meter(p, w, e, "phi_o", "s_o", "a_so", "a_{s,o}")
        M_Rd = biegewiderstand_schreiben(p, w, e, form, wid, a_s, d, sohlbreite(e, b, r),
                                         oben=True)
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_Ed, M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand oben"))
        return Fallausgang(ausgang=v, begruendung=T("Am Anschnitt, wo die Fuge klafft."))
