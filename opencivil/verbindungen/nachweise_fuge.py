"""
opencivil/verbindungen/nachweise_fuge.py -- die Nachweise in einer Fuge zwischen zwei Betonen (SIA 262:2025).

VERANTWORTUNG:
Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
einer Fuge (:mod:`.fuge`):

- ob sie N und M trägt, mit den Abminderungen für Fugen (4.3.4.3.1);
- ob sie V trägt: Haftung und Reibung nach (54) und Tabelle 11;
- ob die Stäbe auf beiden Seiten lang genug sind, (108), 5.2.5.8 und 5.2.6.6.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Haftung zählt nur auf der gedrückten Breite. Was N und M von den Stäben
schon brauchen, drückt die Fuge nicht noch einmal zusammen. Mit einem Moment
gilt die obere Grenze von (54) auf der statischen Höhe statt auf der ganzen
Dicke. Verankert wird f_yd, nicht nur die Kraft, die wirkt: die Stäbe sollen
fliessen, bevor sie aus dem Beton reissen.

EINHEITEN:
SI-Basis, für den ganzen Streifen.
"""

from __future__ import annotations

from typing import List

from opencivil.core.berechnung import Eingaben
from opencivil.core.nachweis import UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, satzanfang
from opencivil.core.wert import Wert
from opencivil.nachweis import verankerung
from opencivil.stuetzmauer.fugen import K_C, REFERENZ_FUGE, SCHUBGRENZE
from opencivil.verbindungen.fuge import K_F, Fuge, Fugenwirkung, Stabende
from opencivil.verbindungen.mittel import anker
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, Ausnuetzung, Verbindungsnachweis, massgebend,
)

REFERENZ_BEIWERTE = "SIA 262:2025, 4.3.4.3.1"
REFERENZ_HAKEN = "SIA 262:2025, 5.2.5.8"

#: Um so viele Durchmesser ist ein Stab mit Endhaken kürzer, und wie lang er mindestens bleibt (5.2.5.8).
HAKEN, HAKEN_AB = 15.0, 10.0

#: Um so viel mehr hält ein Stoss, wo der Stahl fliessen könnte (SIA 262:2025, 5.2.6.6).
PLASTISCH = 1.2

#: Weiter reicht die gedrückte Zone nie, bezogen auf d_s: so ziehen die Stäbe, bis sie fliessen.
X_BIS = 0.5


def schwaecher(e: Eingaben, kurz: str) -> Wert:
    """Der kleinere der beiden Betone."""
    return min((e[f"{kurz}_beton"], e[f"{kurz}_beton_2"]), key=lambda wert: wert.groesse.si)


def festigkeiten_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, f: Fuge) -> List[Wert]:
    """Was Beton und Stahl in der Fuge höchstens bekommen -- der Stahl nur, wo es Stäbe gibt."""
    f_c = w.spannung("f_c", "f_{c,F}", f.f_c, stellen=2)
    p.formel(f_c, rf"{K_C} \cdot @f", {"f": schwaecher(e, "f_cd")},
             titel=T("Druckfestigkeit in der Fuge, mit dem schwächeren Beton"), referenz=REFERENZ_BEIWERTE,
             name="Druckfestigkeit in einer Fuge")
    if f.staebe is None:
        return [f_c]
    f_s = w.spannung("f_s", "f_{s,F}", f.f_s)
    p.formel(f_s, rf"{K_F} \cdot @f", {"f": e["f_yd_betonstahl"]},
             titel=T("Zugfestigkeit der Stäbe in der Fuge"), referenz=REFERENZ_BEIWERTE,
             name="Zugfestigkeit der Stäbe in einer Fuge")
    return [f_c, f_s]


def druck_schreiben(p: Protokoll, w: Zwischenwerte, wirkung: Fugenwirkung) -> Wert:
    P = w.kraft("P_Ed", "P_{Ed}", wirkung.P)
    p.formel(P, r"-@N", {"N": w.kraft("N_Ed", "N_{Ed}", wirkung.N)},
             titel=T("Druck in der Fuge, hier positiv"), name="Druck aus der Normalkraft")
    return P


def lage_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, f: Fuge) -> Wert:
    """Die Stäbe einer Lage im Streifen."""
    A = w.flaeche("A_1", "A_{s,1}", f.A_1)
    p.formel(A, r"\frac{\pi \cdot @D^{2}}{4} \cdot \frac{@b}{@s}", {"D": e["D"], "b": e["b"], "s": e["s"]},
             titel=T("Stäbe einer Lage im Streifen"), name="Stahlquerschnitt einer Lage")
    return A


class Fugenmoment(Verbindungsnachweis):
    """N und M in der Fuge: Druck im Beton, Zug in den Stäben."""

    THEMA = T("Normalkraft und Moment in der Fuge")
    ART = "MN"
    FELD = "fugenmoment"

    def fall(self, e, p, w, b, wirkung: Fugenwirkung) -> Fallausgang:
        f: Fuge = b.bausteine
        if abs(wirkung.N) <= NICHTS and wirkung.M <= NICHTS:
            return OHNE
        if wirkung.P < -NICHTS and f.staebe is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Zug öffnet die Fuge: ohne Stäbe hält ihn nichts."))
        f_c, *stahl = festigkeiten_schreiben(p, w, e, f)
        if wirkung.P < -NICHTS and wirkung.M <= -wirkung.P * f.z_s + NICHTS:
            return self._zug(e, p, w, f, wirkung, *stahl)
        if wirkung.M <= NICHTS:
            return self._druck(e, p, w, f, wirkung, f_c)
        return self._moment(e, p, w, f, wirkung, f_c, *stahl)

    @staticmethod
    def _druck(e, p, w, f: Fuge, wirkung: Fugenwirkung, f_c: Wert) -> Fallausgang:
        N = w.kraft("N_Ed", "N_{Ed}", wirkung.P)
        N_Rd = w.kraft("N_Rd", "N_{Rd}", f.b * f.d * f.f_c)
        p.formel(N_Rd, r"@b \cdot @d \cdot @f", {"b": e["b"], "d": e["d"], "f": f_c},
                 titel=T("Was die Fuge auf Druck trägt"), referenz=REFERENZ_BEIWERTE,
                 name="Druckwiderstand einer Fuge")
        v = Vergleich(N, N_Rd)
        v.bedingung(p, T("Druck gegen Widerstand der Fuge"))
        return Fallausgang(ausgang=v, begruendung=T("Die ganze Fuge drückt."))

    @staticmethod
    def _zug(e, p, w, f: Fuge, wirkung: Fugenwirkung, f_s: Wert) -> Fallausgang:
        N = w.kraft("N_Ed", "N_{Ed}", wirkung.N)
        if f.z_s > 0.0:
            Z = w.kraft("Z_Ed", "Z_{Ed}", wirkung.N / 2.0 + wirkung.M / (2.0 * f.z_s))
            p.formel(Z, r"\frac{@N}{2} + \frac{@M}{2 \cdot @z}",
                     {"N": N, "M": w.moment("M_Ed", "M_{Ed}", wirkung.M), "z": w.laenge("z_s", "z_s", f.z_s)},
                     titel=T("Zug der stärker belasteten Lage: in der Fuge drückt nichts mehr"),
                     referenz="nach Vorgabe", name="Zug einer Lage in einer offenen Fuge")
        else:
            Z = N
        Z_Rd = w.kraft("Z_Rd", "Z_{Rd}", f.A_1 * f.f_s)
        p.formel(Z_Rd, r"@A \cdot @f", {"A": lage_schreiben(p, w, e, f), "f": f_s},
                 titel=T("Was eine Lage zieht"), name="Zugwiderstand einer Lage in einer Fuge")
        v = Vergleich(Z, Z_Rd)
        v.bedingung(p, T("Zug gegen Widerstand der Stäbe"))
        return Fallausgang(ausgang=v, begruendung=T("Die Fuge ist offen: Nur die Stäbe halten."))

    @staticmethod
    def _moment(e, p, w, f: Fuge, wirkung: Fugenwirkung, f_c: Wert, *stahl: Wert) -> Fallausgang:
        P = druck_schreiben(p, w, wirkung)
        Z_R = min(f.A_1 * f.f_s, max(0.0, X_BIS * f.d_s * f.b * f.f_c - wirkung.P))
        d_s, z_s = w.laenge("d_s", "d_s", f.d_s), w.laenge("z_s", "z_s", f.z_s)
        Z = w.kraft("Z_Rd", "Z_{Rd}", Z_R)
        if stahl:
            p.formel(Z, r"\min\left[@A \cdot @f;\ \max\left[0;\ 0.5 \cdot @d \cdot @b \cdot @c - @P\right]\right]",
                     {"A": lage_schreiben(p, w, e, f), "f": stahl[0], "d": d_s, "b": e["b"], "c": f_c, "P": P},
                     titel=T("Zug einer Lage: die gedrückte Zone reicht höchstens bis d_s/2"),
                     referenz="nach Vorgabe", name="Zug einer Lage neben der gedrückten Zone")
        C = Z_R + wirkung.P
        x = C / (f.b * f.f_c)
        if C <= NICHTS:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T("Der Zug ist grösser, als die Stäbe tragen."))
        if x >= f.d:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Schon der Druck allein ist zu gross für die Fuge."))
        tief = w.laenge("x_R", "x_R", x)
        p.formel(tief, r"\frac{@Z + @P}{@b \cdot @f}" if stahl else r"\frac{@P}{@b \cdot @f}",
                 {**({"Z": Z} if stahl else {}), "P": P, "b": e["b"], "f": f_c},
                 titel=T("Tiefe der gedrückten Zone, wenn alles ausgenützt ist"), referenz="nach Vorgabe",
                 name="Gedrückte Zone einer Fuge" if stahl else "Gedrückte Zone einer Fuge ohne Stäbe")
        M_Rd = w.moment("M_Rd", "M_{Rd}", C * (f.d - x) / 2.0 + Z_R * f.z_s)
        p.formel(M_Rd, (r"\left(@Z + @P\right) \cdot \frac{@d - @x}{2} + @Z \cdot @z" if stahl
                        else r"@P \cdot \frac{@d - @x}{2}"),
                 {**({"Z": Z, "z": z_s} if stahl else {}), "P": P, "d": e["d"], "x": tief},
                 titel=T("Moment, das die Fuge mit dieser Normalkraft trägt, um ihre Mitte"),
                 referenz="nach Vorgabe",
                 name="Biegewiderstand einer Fuge" if stahl else "Biegewiderstand einer Fuge ohne Stäbe")
        v = Vergleich(w.moment("M_Ed", "M_{Ed}", wirkung.M), M_Rd)
        v.bedingung(p, T("Moment gegen Widerstand der Fuge"))
        return Fallausgang(ausgang=v)


class Fugenschub(Verbindungsnachweis):
    """V in der Fuge: Haftung, und Reibung unter dem, was sie zusammendrückt."""

    THEMA = T("Schub in der Fuge")
    ART = "V"
    FELD = "fugenschub"

    def fall(self, e, p, w, b, wirkung: Fugenwirkung) -> Fallausgang:
        f: Fuge = b.bausteine
        if wirkung.V <= NICHTS:
            return OHNE
        if wirkung.Z is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Die Fuge trägt schon Normalkraft und Moment nicht: für V bleibt nichts."))
        f_c, *stahl = festigkeiten_schreiben(p, w, e, f)
        F = self._druck(e, p, w, f, wirkung, f_c, *stahl)
        x = self._breite(p, w, e, f, wirkung)
        if F.groesse.si <= NICHTS and x.groesse.si <= 0.0:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Nichts drückt die Fuge zusammen: weder Haftung noch Reibung."))
        k_tau, k_sigma = f.flaeche.beiwerte
        k_ct, k_cs = w.zahl("k_ct", r"k_{c\tau}", k_tau), w.zahl("k_cs", r"k_{c\sigma}", k_sigma, stellen=1)
        p.wert(k_ct, titel=T("Beiwert der Haftung, Betonierfuge {flaeche}", flaeche=f.flaeche.beschriftung),
               referenz=REFERENZ_FUGE)
        p.wert(k_cs, titel=T("Beiwert der Reibung, Betonierfuge {flaeche}", flaeche=f.flaeche.beschriftung),
               referenz=REFERENZ_FUGE)
        tau_cd = schwaecher(e, "tau_cd")
        d_v = (w.laenge("d_v", "d_v", f.d) if wirkung.M <= NICHTS else w.laenge("d_v", "d_v", f.d_s))
        V_Rd = w.kraft("V_Rd", "V_{Rd}", min(
            k_tau * tau_cd.groesse.si * f.b * x.groesse.si + k_sigma * F.groesse.si,
            SCHUBGRENZE * f.f_c * f.b * d_v.groesse.si))
        p.formel(V_Rd, r"\min\left[@k_ct \cdot @tau \cdot @b \cdot @x + @k_cs \cdot @F;\ "
                       rf"{SCHUBGRENZE:.2f} \cdot @f \cdot @b \cdot @d\right]",
                 {"k_ct": k_ct, "tau": tau_cd, "b": e["b"], "x": x, "k_cs": k_cs, "F": F, "f": f_c, "d": d_v},
                 titel=T("Haftung und Reibung zusammen, höchstens was der Beton neben der Fuge trägt"),
                 referenz=REFERENZ_FUGE, name="Schubwiderstand einer Fuge mit Stäben")
        v = Vergleich(w.kraft("V_Ed", "V_{Ed}", wirkung.V), V_Rd)
        v.bedingung(p, T("Schub gegen Widerstand der Fuge"))
        return Fallausgang(ausgang=v)

    @staticmethod
    def _druck(e, p, w, f: Fuge, wirkung: Fugenwirkung, f_c: Wert, *stahl: Wert) -> Wert:
        """Was die Fuge zusammendrückt."""
        P = druck_schreiben(p, w, wirkung)
        if not stahl:
            return P
        A = lage_schreiben(p, w, e, f)
        if f.staebe.lagen > 1:
            A_1, A = A, w.flaeche("A_s", "A_s", f.A_s)
            p.formel(A, r"2 \cdot @A", {"A": A_1}, titel=T("Stäbe beider Lagen"), name="Stahlquerschnitt zweier Lagen")
        Z = w.kraft("Z_Ed", "Z_{Ed}", wirkung.Z)
        if wirkung.offen:
            p.wert(Z, titel=T("Was die Stäbe für den Zug schon brauchen"))
        elif wirkung.Z > NICHTS:
            p.formel(Z, r"@b \cdot @f \cdot \left[@d - \sqrt{@d^{2} - \frac{2 \cdot \left(@M + @P \cdot @z\right)}"
                        r"{@b \cdot @f}}\right] - @P",
                     {"b": e["b"], "f": f_c, "d": w.laenge("d_s", "d_s", f.d_s),
                      "M": w.moment("M_Ed", "M_{Ed}", wirkung.M), "P": P, "z": w.laenge("z_s", "z_s", f.z_s)},
                     titel=T("Was die Stäbe für Moment und Normalkraft schon brauchen"), referenz="nach Vorgabe",
                     name="Zug der Stäbe aus Moment und Normalkraft in einer Fuge")
        F = w.kraft("F_c", "F_c", max(wirkung.P, 0.0) + f.A_s * f.f_s - wirkung.Z)
        p.formel(F, r"\max\left[0;\ @P\right] + @A \cdot @f - @Z", {"P": P, "A": A, "f": stahl[0], "Z": Z},
                 titel=T("Was die Fuge zusammendrückt: der Druck, und was die Stäbe noch übrig haben"),
                 referenz=REFERENZ_FUGE, name="Druck in einer Fuge mit Stäben")
        return F

    @staticmethod
    def _breite(p, w, e, f: Fuge, wirkung: Fugenwirkung) -> Wert:
        """Wie breit die Fuge drückt."""
        x = w.laenge("x", "x", wirkung.x)
        if wirkung.offen:
            p.wert(x, titel=T("Der Zug öffnet die Fuge: keine Haftung"))
        elif wirkung.Z > NICHTS:
            p.formel(x, r"\frac{@Z + @P}{@b \cdot @f}",
                     {"Z": w.kraft("Z_Ed", "Z_{Ed}", wirkung.Z), "P": w.kraft("P_Ed", "P_{Ed}", wirkung.P),
                      "b": e["b"], "f": w.spannung("f_c", "f_{c,F}", f.f_c, stellen=2)},
                     titel=T("Gedrückte Breite: nur dort haftet die Fuge"), referenz="nach Vorgabe",
                     name="Gedrückte Zone einer Fuge")
        elif wirkung.M > NICHTS:
            p.formel(x, r"@d - \frac{2 \cdot @M}{@P}",
                     {"d": e["d"], "M": w.moment("M_Ed", "M_{Ed}", wirkung.M),
                      "P": w.kraft("P_Ed", "P_{Ed}", wirkung.P)},
                     titel=T("Gedrückte Breite: nur dort haftet die Fuge"), referenz="nach Vorgabe",
                     name="Gedrückte Breite einer Fuge unter Moment und Druck")
        else:
            p.wert(x, titel=T("Die Fuge haftet auf der ganzen Dicke"))
        return x


class Stabverankerung(Verbindungsnachweis):
    """Ob die Stäbe unter und über der Fuge lang genug sind."""

    THEMA = T("Länge der Stäbe")
    ART = "l"
    FELD = "fugenstaebe"

    def fall(self, e, p, w, b, wirkung: Fugenwirkung) -> Fallausgang:
        f: Fuge = b.bausteine
        if f.staebe is None:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Durch die Fuge gehen keine Stäbe."))
        if max(abs(wirkung.N), wirkung.V, wirkung.M) <= NICHTS:
            return OHNE
        orte = []
        for rolle, laenge, ort, laenge_schreiben in (
                ("beton", "l_u", T("unter der Fuge"), self._unten),
                ("beton_2", "l_o", T("über der Fuge"), self._oben)):
            p.titel(satzanfang(ort), ebene=4)
            v = Vergleich(laenge_schreiben(e, p, Zwischenwerte(f"{w.basis}.{rolle}"), f, e[f"f_ck_{rolle}"]),
                          e[laenge])
            v.bedingung(p, T("Nötige Länge gegen Länge der Stäbe"))
            orte.append(Ausnuetzung(ort, v))
        return massgebend(orte)

    @staticmethod
    def _gerade(e: Eingaben, p: Protokoll, w: Zwischenwerte, f: Fuge, f_ck: Wert, sigma: Wert,
                c_s: Wert) -> Wert:
        c = e["c"] if "c" in e else w.laenge("c", "c", f.staebe.c)
        return verankerung.schreiben(p, w, durchmesser=e["D"], sigma_sd=sigma, f_ck=f_ck, c_s=c_s, c_x=c, c_y=c)

    def _unten(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, f: Fuge, f_ck: Wert) -> Wert:
        l_bd = self._fuer_sich(e, p, w, f, f_ck)
        if f.staebe.ende is Stabende.GERADE:
            return l_bd
        D = e["D"]
        l_h = w.laenge("l_bh", "l_{b,h}", max(l_bd.groesse.si - HAKEN * D.groesse.si, HAKEN_AB * D.groesse.si),
                       stellen=0)
        p.formel(l_h, r"\max\left[@l - 15 \cdot @D;\ 10 \cdot @D\right]", {"l": l_bd, "D": D},
                 titel=T("Mit Haken am Ende: 15 Durchmesser kürzer"), referenz=REFERENZ_HAKEN,
                 name="Verankerungslänge mit Endhaken")
        return l_h

    def _fuer_sich(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, f: Fuge, f_ck: Wert) -> Wert:
        c_s = w.laenge("c_s", "c_s", f.staebe.s - f.staebe.D)
        p.formel(c_s, r"@s - @D", {"s": e["s"], "D": e["D"]}, titel=T("Lichter Abstand der Stäbe"),
                 name="Lichter Abstand der Stäbe einer Lage")
        return self._gerade(e, p, w, f, f_ck, e["f_yd_betonstahl"], c_s)

    def _oben(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, f: Fuge, f_ck: Wert) -> Wert:
        if not f.gestossen:
            return self._fuer_sich(e, p, w, f, f_ck)
        D, sigma = e["D"], e["f_yd_betonstahl"]
        if f.plastisch:
            f_yd, sigma = sigma, w.spannung("sigma_sd", r"\sigma_{sd}", PLASTISCH * sigma.groesse.si)
            p.formel(sigma, r"1.2 \cdot @f", {"f": f_yd},
                     titel=T("Der Stahl könnte hier fliessen: der Stoss hält mehr als seine Fliessgrenze"),
                     referenz=anker.REFERENZ_STOSS, name="Stahlspannung am Stoss, wo der Stahl fliessen kann")
        l_bd = self._gerade(e, p, w, f, f_ck, sigma, anker.lichter_abstand_schreiben(p, w, e["s"], D))
        return anker.stosslaenge_schreiben(p, w, l_bd, D, T("Stosslänge mit der Bewehrung über der Fuge"))


#: Die Nachweise in einer Fuge, in der Folge ihrer Herleitung.
NACHWEISE = (Fugenmoment, Fugenschub, Stabverankerung)
