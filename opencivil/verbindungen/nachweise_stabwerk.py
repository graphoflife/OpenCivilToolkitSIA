"""
opencivil/verbindungen/nachweise_stabwerk.py -- die Nachweise einer kurzen Konsole aus Beton (SIA 262:2025).

VERANTWORTUNG:
Vier Fragen, je mit einem Erfüllungsgrad je Kombination, aus dem Stabwerk
(:mod:`.stabwerk`):

- ob der Beton unter der Lagerplatte die Last trägt;
- ob die schräge Strebe sie weiterträgt, dort, wo sie am schmalsten ist: unter
  der Last. Am unteren Knoten ist sie so breit gewählt, dass sie gerade reicht;
- ob das Zugband sie oben hält;
- ob seine Stäbe auf beiden Seiten lang genug sind, (108) und 5.2.5.8.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Verankert wird die Kraft, die wirkt, ab dem inneren Rand der Lagerplatte und ab
dem Anschnitt. Die Stäbe liegen oben: mässiger Verbund.

WAS OFFEN BLEIBT:
Eine Last, die abhebt oder nur längs wirkt, und eine Strebe flacher als 45°.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import Dict

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import GRAD, Groesse
from opencivil.core.nachweis import NICHT_FUEHRBAR, VERFEHLT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, satzanfang
from opencivil.core.wert import Wert
from opencivil.nachweis import verankerung
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Ausnuetzung, Verbindungsnachweis, massgebend
from opencivil.verbindungen.stabwerk import (
    FLACH, K_QUER, K_SCHIEF, MINDESTENS, REFERENZ_BETON, Stabkraefte, Stabwerk, strebenbreite,
)


def gleichgewicht_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, s: Stabwerk,
                            k: Stabkraefte) -> Dict[str, Wert]:
    """Vom Knoten unten bis zum Hebelarm. Zurück kommen f_c, a und z, dazu F und H."""
    werte = {"F": w.kraft("F_Ed", "F_{Ed}", k.F), "H": w.kraft("H_Ed", "H_{Ed}", k.H),
             "f": w.spannung("f_c", "f_{c,S}", s.f_c, stellen=2)}
    F, H, f_c, d = werte["F"], werte["H"], werte["f"], w.laenge("d", "d", s.d)
    p.formel(f_c, rf"{K_SCHIEF} \cdot @f", {"f": e["f_cd_beton"]},
             titel=T("Festigkeit der Strebe: Bewehrung quert sie schief"), referenz=REFERENZ_BETON,
             name="Druckfestigkeit einer Strebe")
    a = werte["a"] = w.laenge("a", "a", k.a)
    teile = {"c": e["a_c"], "h": e["h"], "d": d, "H": H, "F": F}
    if s.e_h is None:
        a_1 = w.laenge("a_1", "a_1", k.a_1)
        p.formel(a_1, r"\frac{@F}{@b \cdot @f}", {"F": F, "b": e["b"], "f": f_c},
                 titel=T("So breit drückt die Strebe unten in die Stütze"), referenz="nach Vorgabe",
                 name="Breite des unteren Knotens einer Konsole")
        p.formel(a, r"@c + \frac{@k}{2} + \left(@h - @d\right) \cdot \frac{@H}{@F}", {**teile, "k": a_1},
                 titel=T("Hebelarm der Last bis zur Mitte dieses Drucks"), referenz="nach Vorgabe",
                 name="Hebelarm der Last auf einer Konsole")
    else:
        p.formel(a, r"@c + @e + \left(@h - @d\right) \cdot \frac{@H}{@F}",
                 {**teile, "e": w.laenge("e_h", "e_h", s.e_h)},
                 titel=T("Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung"), referenz="nach Vorgabe",
                 name="Hebelarm an einem ausgeklinkten Auflager")
    if k.y is None:
        return werte
    y = w.laenge("y", "y", k.y)
    p.formel(y, r"@d - \sqrt{\left(@d\right)^{2} - \frac{2 \cdot @F \cdot @a}{@b \cdot @f}}",
             {"d": d, "F": F, "a": a, "b": e["b"], "f": f_c},
             titel=T("So hoch drückt sie am anderen Ende waagrecht"), referenz="nach Vorgabe",
             name="Höhe des Druckknotens eines Stabwerks")
    z = werte["z"] = w.laenge("z", "z", k.z)
    p.formel(z, r"@d - \frac{@y}{2}", {"d": d, "y": y}, titel=T("Hebelarm der inneren Kräfte"),
             referenz="nach Vorgabe", name="Hebelarm der inneren Kräfte eines Stabwerks")
    return werte


class Lagerdruck(Verbindungsnachweis):
    """Die Last gegen das, was der Beton unter der Lagerplatte trägt."""

    THEMA = T("Druck an der Lagerplatte")
    ART = "N"
    FELD = "lagerdruck"

    def fall(self, e, p, w, b, wirkung: Stabkraefte) -> Fallausgang:
        if wirkung.F < -NICHTS:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Last hebt ab: das ist hier nicht geprüft."))
        if wirkung.F <= NICHTS:
            return OHNE if wirkung.H <= NICHTS else Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Eine Kraft längs ohne Last ist hier nicht geprüft."))
        s: Stabwerk = b.bausteine
        f = w.spannung("f_L", "f_{c,L}", s.f_quer, stellen=2)
        p.formel(f, rf"{K_QUER} \cdot @f", {"f": e["f_cd_beton"]},
                 titel=T("Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig"),
                 referenz=REFERENZ_BETON, name="Druckfestigkeit an der Lagerplatte eines Stabwerks")
        R = w.kraft("F_Rd", "F_{Rd}", s.l_P * s.b_P * s.f_quer)
        p.formel(R, r"@l \cdot @b \cdot @f", {"l": e["l_P"], "b": e["b_P"], "f": f},
                 titel=T("Was der Beton an der Lagerplatte trägt"),
                 name="Druckwiderstand an der Lagerplatte eines Stabwerks")
        v = Vergleich(w.kraft("F_Ed", "F_{Ed}", wirkung.F), R)
        v.bedingung(p, T("Last gegen Widerstand"))
        return Fallausgang(ausgang=v)


class _ImStabwerk(Verbindungsnachweis):
    """Ein Nachweis, der die Kräfte im Stabwerk braucht."""

    def fall(self, e, p, w, b, wirkung: Stabkraefte) -> Fallausgang:
        if wirkung.F <= NICHTS:
            return OHNE
        s: Stabwerk = b.bausteine
        werte = self.vorab(p, w, e, s, wirkung)
        if wirkung.y is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Zu niedrig oder zu schmal: die Strebe findet kein Gleichgewicht."))
        return self.im_stabwerk(e, p, w, s, wirkung, werte)

    def vorab(self, p: Protokoll, w: Zwischenwerte, e: Eingaben, s: Stabwerk, k: Stabkraefte) -> Dict[str, Wert]:
        return gleichgewicht_schreiben(p, w, e, s, k)

    def im_stabwerk(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Stabwerk, k: Stabkraefte,
                    werte: Dict[str, Wert]) -> Fallausgang:
        raise NotImplementedError


class Strebe(_ImStabwerk):
    """Der Druck in der Strebe gegen das, was sie unter der Last trägt."""

    THEMA = T("Schräge Strebe")
    ART = "D"
    FELD = "strebe"

    def im_stabwerk(self, e, p, w, s, k, werte) -> Fallausgang:
        theta = w.wert("theta", r"\theta", Groesse(math.degrees(math.atan(k.steigung)), GRAD), 1)
        p.formel(theta, r"\arctan\left[\frac{@z}{@a}\right]", {"z": werte["z"], "a": werte["a"]},
                 titel=T("Winkel der Strebe gegen die Waagrechte"), name="Winkel der Strebe eines Stabwerks")
        if k.steigung < FLACH:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Strebe liegt flacher als 45°: das ist ein Kragarm, mit Biegung und Querkraft zu rechnen."))
        D = w.kraft("D_Ed", "D_{Ed}", k.D)
        p.formel(D, r"\frac{@F}{\sin @t}", {"F": werte["F"], "t": theta}, titel=T("Druck in der Strebe"),
                 name="Druck in der Strebe eines Stabwerks")
        d = w.laenge("d", "d", s.d)
        breite = w.laenge("w_S", "w_S", strebenbreite(s, k))
        p.formel(breite, r"@l \cdot \sin @t + 2 \cdot \left(@h - @d\right) \cdot \cos @t",
                 {"l": e["l_P"], "t": theta, "h": e["h"], "d": d},
                 titel=T("Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens"),
                 referenz="nach Vorgabe", name="Dicke der Strebe an der Lagerplatte")
        b_S = w.laenge("b_S", "b_S", s.b_S)
        p.formel(b_S, r"\min\left[@b;\ @p + 2 \cdot \left(@h - @d\right)\right]",
                 {"b": e["b"], "p": e["b_P"], "h": e["h"], "d": d},
                 titel=T("Ihre Breite: im Knoten breitet sie sich 1 : 2 aus"), referenz="nach Vorgabe",
                 name="Breite der Strebe an der Lagerplatte")
        R = w.kraft("D_Rd", "D_{Rd}", breite.groesse.si * s.b_S * s.f_c)
        p.formel(R, r"@w \cdot @b \cdot @f", {"w": breite, "b": b_S, "f": werte["f"]},
                 titel=T("Was die Strebe trägt"), referenz=REFERENZ_BETON,
                 name="Druckwiderstand der Strebe eines Stabwerks")
        v = Vergleich(D, R)
        v.bedingung(p, T("Druck gegen Widerstand der Strebe"))
        return Fallausgang(ausgang=v)


class Zugbandzug(_ImStabwerk):
    """Der Zug oben gegen das, was die Stäbe halten."""

    THEMA = T("Zugband")
    ART = "T"
    FELD = "zugband"

    def im_stabwerk(self, e, p, w, s, k, werte) -> Fallausgang:
        T_Ed = w.kraft("T_Ed", "T_{Ed}", k.T)
        p.formel(T_Ed, rf"@F \cdot \max\left[\frac{{@a}}{{@z}};\ {MINDESTENS}\right] + @H",
                 {**{x: werte[x] for x in "FazH"}}, titel=T("Zug im Zugband, dazu die Kraft längs"),
                 referenz="nach Vorgabe", name="Zug im Zugband eines Stabwerks")
        A_s = w.flaeche("A_s", "A_s", s.zugband.A_s)
        p.formel(A_s, r"@n \cdot \frac{\pi \cdot \left(@D\right)^{2}}{4}", {"n": e["n"], "D": e["D"]},
                 titel=T("Querschnitt des Zugbands"), name="Stahlquerschnitt eines Zugbands")
        f_yd = e["f_yd_betonstahl"]
        R = w.kraft("T_Rd", "T_{Rd}", s.zugband.A_s * f_yd.groesse.si)
        p.formel(R, r"@A \cdot @f", {"A": A_s, "f": f_yd}, titel=T("Was die Stäbe halten"),
                 name="Zugwiderstand eines Zugbands")
        v = Vergleich(T_Ed, R)
        v.bedingung(p, T("Zug gegen Widerstand der Stäbe"))
        return Fallausgang(ausgang=v)


class Zugbandlaenge(_ImStabwerk):
    """Ob die Stäbe des Zugbands auf beiden Seiten lang genug sind."""

    THEMA = T("Verankerung des Zugbands")
    ART = "l"
    FELD = "zugbandlaenge"
    ORTE = (T("in der Konsole"), T("in der Stütze"))

    def innen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Stabwerk) -> Wert:
        """Wie lang die Stäbe im tragenden Bauteil sind."""
        return e["l_S"]

    def vorab(self, p, w, e, s, k) -> Dict[str, Wert]:
        """Die Kraft hat schon das Zugband hergeleitet."""
        return {}

    def im_stabwerk(self, e, p, w, s, k, werte) -> Fallausgang:
        band = s.zugband
        T_Ed, A_s = w.kraft("T_Ed", "T_{Ed}", k.T), w.flaeche("A_s", "A_s", band.A_s)
        p.wert(T_Ed, titel=T("Zug im Zugband, wie dort hergeleitet"))
        sigma = w.spannung("sigma_sd", r"\sigma_{sd}", k.T / band.A_s)
        p.formel(sigma, r"\frac{@T}{@A}", {"T": T_Ed, "A": A_s}, titel=T("Stahlspannung im Zugband"),
                 name="Stahlspannung in einem Zugband")
        c, D = e["c"], e["D"]
        c_s = w.laenge("c_s", "c_s", band.licht(s.b))
        p.formel(c_s, r"\frac{@b - 2 \cdot @c - @n \cdot @D}{@n - 1}", {"b": e["b"], "c": c, "n": e["n"], "D": D},
                 titel=T("Lichter Abstand der Stäbe"), name="Lichter Abstand der Stäbe eines Zugbands")
        gerade = verankerung.schreiben(p, w, durchmesser=D, sigma_sd=sigma, f_ck=e["f_ck_beton"], c_s=c_s,
                                       c_x=c, c_y=c, k_cp=verankerung.K_CP_MAESSIG)
        noetig = {Stabende.GERADE: gerade}
        if Stabende.HAKEN in (band.ende, band.ende_innen):
            noetig[Stabende.HAKEN] = verankerung.haken_schreiben(p, w, gerade, D)
        orte = []
        aussen = w.laenge("l_vorh", "l_{vorh}", s.l_aussen, stellen=0)
        for ort, ende in zip(self.ORTE, (band.ende, band.ende_innen)):
            p.titel(satzanfang(ort), ebene=4)
            if ort is self.ORTE[0]:
                laenge = aussen
                p.formel(aussen, r"@K - @a + \frac{@l}{2} - @c",
                         {"K": e["l_K"], "a": e["a_c"], "l": e["l_P"], "c": c},
                         titel=T("Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe"),
                         referenz="nach Vorgabe", name="Länge des Zugbands hinter der Lagerplatte")
            else:
                laenge = self.innen(e, p, w, s)
            v = Vergleich(noetig[ende], laenge)
            v.bedingung(p, T("Nötige Länge gegen Länge der Stäbe"))
            orte.append(Ausnuetzung(ort, v))
        return massgebend(orte)


#: Die Nachweise, in der Folge ihrer Herleitung.
NACHWEISE = (Lagerdruck, Strebe, Zugbandzug, Zugbandlaenge)
