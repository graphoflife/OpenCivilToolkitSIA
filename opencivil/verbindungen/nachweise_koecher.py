"""
opencivil/verbindungen/nachweise_koecher.py -- die Nachweise eines Köchers (SIA 262:2025).

VERANTWORTUNG:
Je mit einem Erfüllungsgrad je Kombination, aus den Kräften in :mod:`.koecher`:

- ob die Stütze tief genug steckt;
- ob der Verguss den Druck unter ihrem Fuss und den oben an der Wand trägt;
- ob die liegenden Ringe die Kraft oben, und bei glatter Schalung die unten, halten;
- ob die Querwand, gegen die sie drückt, sich nicht durchbiegt;
- ob die Strebe in den zwei Längswänden trägt;
- ob die senkrechten Stäbe sie unten halten.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Kräfte und die Tiefe, siehe dort. Die Querwand ist ein Balken zwischen den
Längswänden; der Druck der Stütze breitet sich im Verguss unter 45° aus. Von den
Ringen zählt der Schenkel aussen, auf der Höhe t/3.

WAS OFFEN BLEIBT:
Eine Stütze, die nach oben zieht.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import Dict

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import GRAD, Groesse
from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.verbindungen.koecher import (
    AUSMITTEN, GLATT_TIEFER, HEBEL, TIEFE_AB, TIEFEN, Koecher, Koecherkraefte, ausmitte, tiefenbeiwert,
)
from opencivil.verbindungen.mittel.unterlage import REFERENZ_MOERTEL, moertel_schreiben
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Verbindungsnachweis
from opencivil.verbindungen.stabwerk import K_SCHIEF, REFERENZ_BETON


def kraft_oben_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Koecher, s: Koecherkraefte) -> Wert:
    """H_o, aus M und V."""
    H_o = w.kraft("H_o", "H_o", s.H_o)
    vorlage = (r"\frac{3}{2} \cdot \frac{@M}{@t} + \frac{5}{4} \cdot @V" if k.glatt else
               r"\frac{6}{5} \cdot \frac{@M}{@t} + \frac{6}{5} \cdot @V")
    p.formel(H_o, vorlage, {"M": w.moment("M_Ed", "M_{Ed}", s.M), "V": w.kraft("V_Ed", "V_{Ed}", s.V), "t": e["t"]},
             titel=T("So stark drückt die Stütze oben gegen den Köcher"), referenz="nach Vorgabe",
             name="Obere Kraft in einem Köcher")
    return H_o


def verguss_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Koecher) -> Wert:
    f = w.spannung("f_Rd", "f_{Rd}", k.f_m, stellen=2)
    p.formel(f, r"\min\left[@f;\ 0.6 \cdot @m\right]", {"f": e["f_cd_beton"], "m": moertel_schreiben(p, w, e)},
             titel=T("Was im Verguss drücken darf: der Beton des Köchers oder der Verguss"),
             referenz=REFERENZ_MOERTEL, name="Druckfestigkeit eines Vergusses")
    return f


def staebe_schreiben(p: Protokoll, w: Zwischenwerte, n: Wert, D: Wert, je: int, titel: str) -> Wert:
    """Der Querschnitt von ``n`` Stäben, oder Ringen zu je zwei Schenkeln."""
    A = w.flaeche("A_s", "A_s", je * n.groesse.si * Koecher.flaeche(D.groesse.si))
    p.formel(A, (r"2 \cdot " if je == 2 else "") + r"@n \cdot \frac{\pi \cdot \left(@D\right)^{2}}{4}",
             {"n": n, "D": D}, titel=titel,
             name="Stahlquerschnitt der Ringe eines Köchers" if je == 2 else "Stahlquerschnitt eines Zugbands")
    return A


class _ImKoecher(Verbindungsnachweis):
    """Ein Nachweis, der von der oberen Kraft lebt."""

    def fall(self, e, p, w, b, wirkung: Koecherkraefte) -> Fallausgang:
        if wirkung.H_o <= NICHTS:
            return OHNE
        return self.im_koecher(e, p, w, b.bausteine, wirkung)

    def im_koecher(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Koecher, s: Koecherkraefte) -> Fallausgang:
        raise NotImplementedError


class Einbindetiefe(Verbindungsnachweis):
    """Wie tief die Stütze steckt, gegen das, was sie braucht."""

    THEMA = T("Tiefe der Stütze im Köcher")
    ART = "t"
    FELD = "koechertiefe"

    def fall(self, e, p, w, b, wirkung: Koecherkraefte) -> Fallausgang:
        k: Koecher = b.bausteine
        if wirkung.H_o <= NICHTS and abs(wirkung.N) <= NICHTS:
            return OHNE
        (von, bis), (klein, gross) = AUSMITTEN, TIEFEN
        x, tief = ausmitte(k, wirkung), rf"{gross:g}"
        zahlen: Dict[str, Wert] = {"h": e["h"]}
        if x is None:
            p.text(T("Keine Normalkraft drückt die Stütze in den Köcher: es braucht die grösste Tiefe."))
        else:
            zahlen["x"] = w.zahl("e_h", r"\epsilon", x)
            p.formel(zahlen["x"], r"\frac{@M}{@N \cdot @h}" if wirkung.N > 0.0 and wirkung.M > 0.0 else "0",
                     {"M": w.moment("M_Ed", "M_{Ed}", wirkung.M), "N": w.kraft("N_Ed", "N_{Ed}", wirkung.N),
                      "h": e["h"]} if wirkung.N > 0.0 and wirkung.M > 0.0 else {},
                     titel=T("Ausmitte der Last, bezogen auf die Höhe der Stütze"), referenz="nach Vorgabe",
                     name="Bezogene Ausmitte einer Stütze im Köcher")
            tief = (rf"\min\left[\max\left[{klein:g};\ {klein:g} + {gross - klein:g} \cdot "
                    rf"\frac{{@x - {von:g}}}{{{bis:g} - {von:g}}}\right];\ {gross:g}\right]")
        beiwert = w.zahl("k_t", "k_t", tiefenbeiwert(k, x))
        p.formel(beiwert, (rf"{GLATT_TIEFER:g} \cdot " if k.glatt else "") + tief,
                 {"x": zahlen["x"]} if x is not None else {},
                 titel=(T("So vielmal die Höhe der Stütze, bei glatter Schalung 40 % mehr") if k.glatt else
                        T("So vielmal die Höhe der Stütze")), referenz="nach Vorgabe",
                 name="Beiwert der Tiefe einer Stütze im Köcher")
        noetig = w.laenge("t_min", "t_{min}", max(TIEFE_AB, beiwert.groesse.si * k.h), stellen=0)
        p.formel(noetig, r"\max\left[@k \cdot @h;\ 500\,\mathrm{mm}\right]", {"k": beiwert, "h": e["h"]},
                 titel=T("So tief soll sie mindestens stecken"), referenz="nach Vorgabe",
                 name="Mindesttiefe einer Stütze im Köcher")
        v = Vergleich(noetig, e["t"])
        v.bedingung(p, T("Nötige Tiefe gegen Tiefe des Köchers"))
        return Fallausgang(ausgang=v)


class Fussdruck(Verbindungsnachweis):
    """Die Normalkraft unter dem Fuss der Stütze."""

    THEMA = T("Druck unter dem Fuss der Stütze")
    ART = "Nk"
    FELD = "koecherfuss"

    def fall(self, e, p, w, b, wirkung: Koecherkraefte) -> Fallausgang:
        if wirkung.N < -NICHTS:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Stütze zieht nach oben: wie der Verguss sie hält, ist hier nicht geprüft."))
        if wirkung.N <= NICHTS:
            return OHNE
        k: Koecher = b.bausteine
        f = verguss_schreiben(p, w, e, k)
        R = w.kraft("N_Rd", "N_{Rd}", k.h * k.b * k.f_m)
        p.formel(R, r"@h \cdot @b \cdot @f", {"h": e["h"], "b": e["b"], "f": f},
                 titel=T("Was der Verguss unter der Stütze trägt"), referenz=REFERENZ_MOERTEL,
                 name="Druckwiderstand unter dem Fuss einer Stütze im Köcher")
        v = Vergleich(w.kraft("N_Ed", "N_{Ed}", wirkung.N), R)
        v.bedingung(p, T("Normalkraft gegen Widerstand"))
        return Fallausgang(ausgang=v)


class Wanddruck(_ImKoecher):
    """Der Druck der Stütze gegen den Verguss, oben am Köcher."""

    THEMA = T("Druck der Stütze gegen den Köcher")
    ART = "Ho"
    FELD = "koecherwand"

    def im_koecher(self, e, p, w, k, s) -> Fallausgang:
        H_o, f = kraft_oben_schreiben(p, w, e, k, s), verguss_schreiben(p, w, e, k)
        R = w.kraft("H_Rd", "H_{Rd}", k.b * k.h_o * k.f_m)
        p.formel(R, r"@b \cdot \frac{@t}{3} \cdot @f", {"b": e["b"], "t": e["t"], "f": f},
                 titel=T("Was der Verguss im oberen Drittel trägt"), referenz=REFERENZ_MOERTEL,
                 name="Druckwiderstand des Vergusses oben im Köcher")
        v = Vergleich(H_o, R)
        v.bedingung(p, T("Obere Kraft gegen Widerstand des Vergusses"))
        return Fallausgang(ausgang=v)


class _Ringe(_ImKoecher):
    """Liegende Ringe, jeder mit einem Schenkel in jeder Längswand."""

    def halten(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Koecher, H: Wert, n: str) -> Fallausgang:
        A = staebe_schreiben(p, w, e[n], e["D_r"], 2, T("Querschnitt der Ringe, je ein Schenkel in jeder Längswand"))
        f_yd = e["f_yd_betonstahl"]
        R = w.kraft("H_sRd", "H_{s,Rd}", A.groesse.si * f_yd.groesse.si)
        p.formel(R, r"@A \cdot @f", {"A": A, "f": f_yd}, titel=T("Was die Ringe halten"),
                 name="Zugwiderstand der Ringe eines Köchers")
        v = Vergleich(H, R)
        v.bedingung(p, T("Kraft gegen Widerstand der Ringe"))
        return Fallausgang(ausgang=v)


class RingeOben(_Ringe):
    """Die Ringe im oberen Drittel."""

    THEMA = T("Ringe oben im Köcher")
    ART = "Ro"
    FELD = "koecherringe"

    def im_koecher(self, e, p, w, k, s) -> Fallausgang:
        return self.halten(e, p, w, k, kraft_oben_schreiben(p, w, e, k, s), "n_o")


class RingeUnten(_Ringe):
    """Und die im unteren, wo die Schalung glatt ist."""

    THEMA = T("Ringe unten im Köcher")
    ART = "Ru"
    FELD = "koecherringe_unten"

    def im_koecher(self, e, p, w, k, s) -> Fallausgang:
        if not k.glatt:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
                "Bei rauer Schalung geht die untere Kraft in die Fundamentplatte: hier braucht es keine Ringe."))
        H_o = kraft_oben_schreiben(p, w, e, k, s)
        H_u = w.kraft("H_u", "H_u", s.H_u)
        p.formel(H_u, r"@H - @V", {"H": H_o, "V": w.kraft("V_Ed", "V_{Ed}", s.V)},
                 titel=T("So stark drückt die Stütze unten auf der anderen Seite"), referenz="nach Vorgabe",
                 name="Untere Kraft in einem Köcher")
        return self.halten(e, p, w, k, H_u, "n_u")


class Querwand(_ImKoecher):
    """Die Wand, gegen die die Stütze drückt, als Balken zwischen den Längswänden."""

    THEMA = T("Biegung der Querwand")
    ART = "Mw"
    FELD = "koecherquerwand"

    def im_koecher(self, e, p, w, k, s) -> Fallausgang:
        H_o = kraft_oben_schreiben(p, w, e, k, s)
        b_0 = w.laenge("b_0", "b_0", k.b_0, stellen=0)
        p.formel(b_0, r"@b + 2 \cdot \left(@m + @d\right)", {"b": e["b"], "m": e["t_m"], "d": e["d_w"]},
                 titel=T("Breite des Köchers quer zur Querkraft, aussen"), name="Äussere Breite eines Köchers")
        M = w.moment("M_wEd", "M_{w,Ed}", s.H_o * k.b_0 / 8.0)
        p.formel(M, r"\frac{@H \cdot @b}{8}", {"H": H_o, "b": b_0},
                 titel=T("Moment in der Mitte der Querwand; die Last verteilt sich auf die Breite des Lochs"),
                 referenz="nach Vorgabe", name="Moment in der Querwand eines Köchers")
        A = staebe_schreiben(p, w, e["n_o"], e["D_r"], 1, T("Querschnitt der Ringe aussen in der Querwand"))
        f_yd, f_cd = e["f_yd_betonstahl"], e["f_cd_beton"]
        d = w.laenge("d", "d", k.d_r)
        p.formel(d, r"@w - @c - \frac{@D}{2}", {"w": e["d_w"], "c": e["c"], "D": e["D_r"]},
                 titel=T("Von innen bis zu den Ringen"), name="Statische Höhe der Querwand eines Köchers")
        x = w.laenge("x", "x", A.groesse.si * f_yd.groesse.si / (k.h_o * f_cd.groesse.si))
        p.formel(x, r"\frac{@A \cdot @y}{\frac{@t}{3} \cdot @f}", {"A": A, "y": f_yd, "t": e["t"], "f": f_cd},
                 titel=T("Gedrückte Dicke der Querwand innen"), name="Druckzone der Querwand eines Köchers")
        if x.groesse.si >= k.d_r:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Die Querwand ist zu dünn für so viele Ringe: der Beton findet kein Gleichgewicht."))
        R = w.moment("M_wRd", "M_{w,Rd}", A.groesse.si * f_yd.groesse.si * (k.d_r - x.groesse.si / 2.0))
        p.formel(R, r"@A \cdot @y \cdot \left(@d - \frac{@x}{2}\right)", {"A": A, "y": f_yd, "d": d, "x": x},
                 titel=T("Was die Querwand hält"), name="Biegewiderstand der Querwand eines Köchers")
        v = Vergleich(M, R)
        v.bedingung(p, T("Moment gegen Widerstand der Querwand"))
        return Fallausgang(ausgang=v)


def neigung_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Koecher) -> Wert:
    """tan α der Strebe in den Längswänden."""
    a_0 = w.laenge("a_0", "a_0", k.a_0, stellen=0)
    p.formel(a_0, r"@h + 2 \cdot \left(@m + @d\right)", {"h": e["h"], "m": e["t_m"], "d": e["d_w"]},
             titel=T("Länge des Köchers in der Richtung der Querkraft, aussen"), name="Äussere Länge eines Köchers")
    tan = w.zahl("tan_a", r"\tan\alpha", k.tan_alpha)
    p.formel(tan, (r"\frac{\frac{2}{3} \cdot @t}" if k.glatt else r"\frac{\frac{5}{6} \cdot @t}")
             + rf"{{{HEBEL:g} \cdot @a - \frac{{@d}}{{2}}}}", {"t": e["t"], "a": a_0, "d": e["d_w"]},
             titel=T("So steil steht die Strebe in den Längswänden"), referenz="nach Vorgabe",
             name="Neigung der Strebe in einem Köcher")
    return tan


class Laengswand(_ImKoecher):
    """Die schräge Strebe in den zwei Längswänden."""

    THEMA = T("Strebe in den Längswänden")
    ART = "Dk"
    FELD = "koecherstrebe"

    def im_koecher(self, e, p, w, k, s) -> Fallausgang:
        H_o, tan = kraft_oben_schreiben(p, w, e, k, s), neigung_schreiben(p, w, e, k)
        winkel = math.atan(k.tan_alpha)
        alpha = w.wert("alpha", r"\alpha", Groesse(math.degrees(winkel), GRAD), 1)
        p.formel(alpha, r"\arctan\left[@t\right]", {"t": tan},
                 titel=T("Winkel der Strebe gegen die Waagrechte"), name="Winkel der Strebe in einem Köcher")
        D = w.kraft("D_Ed", "D_{Ed}", s.H_o / math.cos(winkel))
        p.formel(D, r"\frac{@H}{\cos @a}", {"H": H_o, "a": alpha}, titel=T("Druck in der Strebe"),
                 name="Druck in der Strebe eines Köchers")
        f_c = w.spannung("f_c", "f_{c,S}", k.f_c, stellen=2)
        p.formel(f_c, rf"{K_SCHIEF} \cdot @f", {"f": e["f_cd_beton"]},
                 titel=T("Festigkeit der Strebe: Bewehrung quert sie schief"), referenz=REFERENZ_BETON,
                 name="Druckfestigkeit einer Strebe")
        R = w.kraft("D_Rd", "D_{Rd}", 2.0 * k.d_w * k.h_o * math.cos(winkel) * k.f_c)
        p.formel(R, r"2 \cdot @d \cdot \frac{@t}{3} \cdot \cos @a \cdot @f",
                 {"d": e["d_w"], "t": e["t"], "a": alpha, "f": f_c},
                 titel=T("Was sie in beiden Wänden zusammen trägt"), referenz=REFERENZ_BETON,
                 name="Druckwiderstand der Strebe eines Köchers")
        v = Vergleich(D, R)
        v.bedingung(p, T("Druck gegen Widerstand der Strebe"))
        return Fallausgang(ausgang=v)


class Senkrecht(_ImKoecher):
    """Die senkrechten Stäbe auf der gezogenen Seite des Köchers."""

    THEMA = T("Senkrechte Stäbe des Köchers")
    ART = "Zv"
    FELD = "koecherstaebe"

    def im_koecher(self, e, p, w, k, s) -> Fallausgang:
        H_o, tan = kraft_oben_schreiben(p, w, e, k, s), neigung_schreiben(p, w, e, k)
        Z = w.kraft("Z_v", "Z_v", s.Z_v)
        p.formel(Z, r"@H \cdot @t", {"H": H_o, "t": tan}, titel=T("Zug in den senkrechten Stäben"),
                 referenz="nach Vorgabe", name="Senkrechter Zug in einem Köcher")
        A = staebe_schreiben(p, w, e["n_v"], e["D_v"], 1, T("Querschnitt der senkrechten Stäbe auf einer Seite"))
        f_yd = e["f_yd_betonstahl"]
        R = w.kraft("Z_Rd", "Z_{Rd}", A.groesse.si * f_yd.groesse.si)
        p.formel(R, r"@A \cdot @f", {"A": A, "f": f_yd}, titel=T("Was die Stäbe halten"),
                 name="Zugwiderstand der senkrechten Stäbe eines Köchers")
        v = Vergleich(Z, R)
        v.bedingung(p, T("Zug gegen Widerstand der Stäbe"))
        return Fallausgang(ausgang=v)


#: Seine Nachweise, in der Folge ihrer Herleitung.
NACHWEISE = (Einbindetiefe, Fussdruck, Wanddruck, RingeOben, RingeUnten, Querwand, Laengswand, Senkrecht)
