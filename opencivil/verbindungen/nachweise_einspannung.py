"""
opencivil/verbindungen/nachweise_einspannung.py -- die Nachweise am eingespannten Fuss einer Stahlstütze.

VERANTWORTUNG:
Vier Fragen neben der Querkraft, die wie am gelenkigen Fuss in den Beton kommt
(:class:`~opencivil.verbindungen.nachweise_fuss.Fussschub`), je mit einem
Erfüllungsgrad je Kombination:

- ob der Streifen unter dem gedrückten Flansch trägt;
- ob die Anker auf der anderen Seite halten: ihr Gewinde und ihre Länge im
  Beton;
- ob die Fussplatte den Zug der Anker bis zum Flansch trägt;
- ob die Kehlnähte halten, (87) und (88).

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Verteilung auf Druck und Zug (:mod:`.einspannung`). Die Platte ist auf der
Zugseite ein Kragarm ab dem Flansch, plastisch gerechnet; der Zug breitet sich
von jedem Anker unter 45° aus, höchstens auf die Breite des Flanschs. So hält sie
die Anker allein, und ihr Rand stützt sich nicht ab: Hebelkräfte (SIA 263:2013,
6.2.2.4) braucht es dann keine. In der Naht verteilt sich N auf den ganzen
Umfang, M geht als Kräftepaar in die Nähte der Flansche, V in die des Stegs.
Anker tragen nie V.

WAS OFFEN BLEIBT:
Eine Ankerschraube mit Kopf: was sie aus dem Beton reisst, steht weder in
SIA 262 noch in SIA 263 (6.8.2.3 verweist auf SIA 179).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import List

from opencivil.core.berechnung import Eingaben
from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.verbindungen.einspannung import Einspannung, Einspannwirkung
from opencivil.verbindungen.mittel import anker
from opencivil.verbindungen.mittel.anker import Verankerung
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, Ausnuetzung, Verbindungsnachweis, massgebend,
)
from opencivil.verbindungen.nachweise_fuss import REFERENZ_ANKER, REFERENZ_BIEGUNG, Fussnaht, Fussschub


def _moment_schreiben(p: Protokoll, w: Zwischenwerte, wirkung: Einspannwirkung) -> Wert:
    """Das ganze Moment unter der Platte: mit einer Knagge kommt V · z dazu."""
    M = w.moment("M_Ed", "M_{Ed}", wirkung.M_Ed, stellen=2)
    if wirkung.M <= NICHTS:
        return M
    ganz = w.moment("M_ges", "M_{ges}", wirkung.M_ges, stellen=2)
    p.formel(ganz, r"@M + @K", {"M": M, "K": w.moment("M_K", "M_{K,Ed}", wirkung.M, stellen=2)},
             titel=T("Moment unter der Platte, mit dem der Knagge"), referenz="nach Vorgabe",
             name="Moment unter einer Fussplatte mit Knagge")
    return ganz


def zug_schreiben(p: Protokoll, w: Zwischenwerte, b: Einspannung, wirkung: Einspannwirkung) -> Wert:
    """Der Zug der stärker belasteten Ankerreihe."""
    M = _moment_schreiben(p, w, wirkung)
    N = w.kraft("N_Ed", "N_{Ed}", abs(wirkung.N))
    z_c, z_t = w.laenge("z_c", "z_c", b.z_c), w.laenge("z_t", "z_t", b.z_t)
    zug = w.kraft("T_Ed", "T_{Ed}", wirkung.T)
    werte = {"M": M, "N": N, "c": z_c, "t": z_t}
    if wirkung.C <= NICHTS:
        p.formel(zug, r"\frac{@N}{2} + \frac{@M}{2 \cdot @t}", {k: werte[k] for k in "NMt"},
                 titel=T("Zug einer Ankerreihe: die Stütze zieht, und unter ihr drückt nichts"),
                 referenz="nach Vorgabe", name="Zug der Anker, wenn die ganze Platte abhebt")
    elif wirkung.N > NICHTS:
        p.formel(zug, r"\frac{@M + @N \cdot @c}{@t + @c}", werte,
                 titel=T("Zug der Anker auf einer Seite, mit dem Zug der Stütze"),
                 referenz="nach Vorgabe", name="Zug der Anker unter Moment und Zug")
    else:
        p.formel(zug, r"\frac{@M - @N \cdot @c}{@t + @c}", werte,
                 titel=T("Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält"),
                 referenz="nach Vorgabe", name="Zug der Anker unter Moment und Druck")
    return zug


class Einspanndruck(Verbindungsnachweis):
    """Der Druck unter dem gedrückten Flansch gegen das, was sein Streifen trägt."""

    THEMA = T("Druck unter dem Flansch")
    ART = "C"
    FELD = "einspanndruck"

    def fall(self, e, p, w, b, wirkung: Einspannwirkung) -> Fallausgang:
        if wirkung.C <= NICHTS:
            return OHNE if wirkung.T <= NICHTS else Fallausgang(
                ausgang=UNBESCHRAENKT, begruendung=T("Die ganze Platte hebt ab: Unter ihr drückt nichts."))
        fuss: Einspannung = b.bausteine
        a = fuss.aufstand
        C = self._druck(p, w, fuss, wirkung)
        C_Rd = w.kraft("C_Rd", "C_{Rd}", fuss.C_Rd)
        p.formel(C_Rd, r"@b \cdot @d \cdot @f",
                 {"b": w.laenge("b_f", "b_f", a.b_f), "d": w.laenge("d_f", "d_f", a.d_f),
                  "f": w.spannung("f_Rd", "f_{Rd}", fuss.f, stellen=2)},
                 titel=T("Was der Streifen unter einem Flansch trägt"), referenz="nach Vorgabe",
                 name="Druckwiderstand unter einem Flansch")
        v = Vergleich(C, C_Rd)
        v.bedingung(p, T("Druck gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=(
            T("Beide Flansche drücken, der eine mehr.") if wirkung.T <= NICHTS
            else T("Ein Flansch drückt, auf der anderen Seite ziehen die Anker.")))

    @staticmethod
    def _druck(p: Protokoll, w: Zwischenwerte, fuss: Einspannung, wirkung: Einspannwirkung) -> Wert:
        C = w.kraft("C_Ed", "C_{Ed}", wirkung.C)
        N = w.kraft("N_Ed", "N_{Ed}", abs(wirkung.N))
        if wirkung.T <= NICHTS:
            p.formel(C, r"\frac{@N}{2} + \frac{@M}{2 \cdot @c}",
                     {"N": N, "M": _moment_schreiben(p, w, wirkung), "c": w.laenge("z_c", "z_c", fuss.z_c)},
                     titel=T("Druck unter dem stärker belasteten Flansch"), referenz="nach Vorgabe",
                     name="Druck unter einem Flansch, wenn beide drücken")
            return C
        zug = zug_schreiben(p, w, fuss, wirkung)
        p.formel(C, r"@T - @N" if wirkung.N > NICHTS else r"@T + @N", {"T": zug, "N": N},
                 titel=T("Druck unter dem Flansch, im Gleichgewicht mit den Ankern"),
                 referenz="nach Vorgabe",
                 name=("Druck unter einem Flansch neben Ankern und Zug" if wirkung.N > NICHTS
                       else "Druck unter einem Flansch neben Ankern"))
        return C


#: Der Satz, wo die Anker nichts zu halten haben.
KEIN_ZUG = Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
    "Beide Flansche drücken: Die Anker bekommen keinen Zug."))


def _ohne_zug(wirkung: Einspannwirkung) -> Fallausgang:
    return KEIN_ZUG if wirkung.C > NICHTS else OHNE


class Ankerzug(Verbindungsnachweis):
    """Der Zug je Anker gegen sein Gewinde und gegen das, was ihn im Beton hält."""

    THEMA = T("Anker auf Zug")
    ART = "T"
    FELD = "ankerzug"

    def fall(self, e, p, w, b, wirkung: Einspannwirkung) -> Fallausgang:
        if wirkung.T <= NICHTS:
            return _ohne_zug(wirkung)
        fuss: Einspannung = b.bausteine
        reihe = fuss.anker
        F = w.kraft("F_t_Ed", "F_{t,Ed}", fuss.je_anker(wirkung.T))
        p.formel(F, r"\frac{@T}{@n}", {"T": zug_schreiben(p, w, fuss, wirkung), "n": e["n_A"]},
                 titel=T("Zug je Anker"), name="Zug je Anker einer Reihe")
        if reihe.verankerung is Verankerung.PRODUKT:
            v = self._gegen(p, F, e["N_A"])
            return Fallausgang(ausgang=v, begruendung=T("Nach dem Datenblatt des Ankers."))
        gewinde = Ausnuetzung(T("Gewinde des Ankers"), self._gegen(
            p, F, anker.gewinde_schreiben(p, w, reihe, e)))
        if reihe.verankerung is Verankerung.STOSS:
            return massgebend([gewinde, self._stoss(e, p, w, fuss)])
        if gewinde.vergleich.grad < 1.0:
            return massgebend([gewinde])
        return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
            "Das Gewinde hält. Was eine Ankerschraube aus dem Beton reisst, sagen SIA 262 und "
            "SIA 263 nicht ({stelle}): das ist hier nicht geprüft.", stelle=normstelle(REFERENZ_ANKER)))

    @staticmethod
    def _gegen(p: Protokoll, F: Wert, R: Wert) -> Vergleich:
        v = Vergleich(F, R)
        v.bedingung(p, T("Zug gegen Widerstand"))
        return v

    @staticmethod
    def _stoss(e: Eingaben, p: Protokoll, w: Zwischenwerte, fuss: Einspannung) -> Ausnuetzung:
        noetig = anker.stoss_schreiben(p, w, fuss.anker, e, c_x=fuss.c_x, c_y=fuss.c_y)
        v = Vergleich(noetig, e["l_v"])
        v.bedingung(p, T("Nötige gegen vorhandene Länge im Beton"))
        return Ausnuetzung(T("Länge der Anker im Beton"), v)


class Plattenbiegung(Verbindungsnachweis):
    """Die Fussplatte als Kragarm zwischen Flansch und Ankern."""

    THEMA = T("Biegung der Fussplatte")
    ART = "Mp"
    FELD = "plattenbiegung"

    def fall(self, e, p, w, b, wirkung: Einspannwirkung) -> Fallausgang:
        if wirkung.T <= NICHTS:
            return _ohne_zug(wirkung)
        fuss: Einspannung = b.bausteine
        t, f_yd = e["t"], e["f_yd_blech"]
        M = w.moment("M_p", "M_{p,Ed}", wirkung.T * fuss.m, stellen=2)
        p.formel(M, r"@T \cdot @m", {"T": zug_schreiben(p, w, fuss, wirkung),
                                     "m": w.laenge("m", "m", fuss.m)},
                 titel=T("Moment in der Platte am Flansch"), referenz="nach Vorgabe",
                 name="Moment in einer Fussplatte am Flansch")
        M_Rd = w.moment("M_p_Rd", "M_{p,Rd}", fuss.b_t * t.groesse.si ** 2 / 4.0 * f_yd.groesse.si,
                        stellen=2)
        p.formel(M_Rd, r"\frac{@b \cdot @t^{2}}{4} \cdot @f",
                 {"b": w.laenge("b_t", "b_t", fuss.b_t), "t": t, "f": f_yd},
                 titel=T("Moment, das die Platte plastisch trägt"), referenz=REFERENZ_BIEGUNG,
                 name="Plastischer Biegewiderstand eines Blechs")
        v = Vergleich(M, M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand"))
        return Fallausgang(ausgang=v, begruendung=T("Am Flansch, auf der Seite der Anker."))


class Einspannnaht(Fussnaht):
    """Die Kehlnähte rings um die Stütze, mit dem Moment in den Flanschen, und um die Knagge."""

    def _stuetze(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, fuss: Einspannung,
                 wirkung: Einspannwirkung) -> List[Ausnuetzung]:
        naht = fuss.naht
        q_N = self._je_laenge(w, "q_N", "q_{N,Ed}", abs(wirkung.N) / naht.umfang)
        p.formel(q_N, r"\frac{@N}{@U}",
                 {"N": w.kraft("N_Ed", "N_{Ed}", abs(wirkung.N)),
                  "U": w.laenge("U_w", "U_w", naht.umfang, stellen=0)},
                 titel=T("Normalkraft je Länge, auf die Naht ringsum"), referenz="nach Vorgabe",
                 name="Normalkraft je Länge einer Naht ringsum")
        arm = naht.mm("h") - naht.mm("t_f")
        q_M = self._je_laenge(w, "q_M", "q_{M,Ed}", wirkung.M_Ed / (arm * naht.am_flansch))
        p.formel(q_M, r"\frac{@M}{\left(@h - @t\right) \cdot @l}",
                 {"M": w.moment("M_Ed", "M_{Ed}", wirkung.M_Ed, stellen=2),
                  "h": w.laenge("h", "h", naht.mm("h")), "t": w.laenge("t_f", "t_f", naht.mm("t_f")),
                  "l": w.laenge("l_fl", "l_f", naht.am_flansch, stellen=0)},
                 titel=T("Kraft je Länge an einem Flansch, aus dem Moment"),
                 referenz="nach Vorgabe", name="Moment in den Nähten der Flansche")
        am_flansch = self._je_laenge(w, "F_f", "F_{f,Ed}", q_N.groesse.si + q_M.groesse.si)
        p.formel(am_flansch, r"@N + @M", {"N": q_N, "M": q_M},
                 titel=T("Am stärker belasteten Flansch zusammen"), referenz="nach Vorgabe",
                 name="Kraft je Länge am Flansch einer eingespannten Stütze")
        q_V = self._je_laenge(w, "q_V", "q_{V,Ed}", wirkung.V / fuss.l_V)
        p.formel(q_V, r"\frac{@V}{@l}",
                 {"V": w.kraft("V_Ed", "V_{Ed}", wirkung.V), "l": w.laenge("l_V", "l_V", fuss.l_V, stellen=0)},
                 titel=T("Querkraft je Länge, auf die Nähte in ihrer Richtung"),
                 referenz="nach Vorgabe", name="Querkraft je Länge einer Naht")
        am_steg = self._je_laenge(w, "F_w_Ed", "F_{w,Ed}", math.hypot(q_N.groesse.si, q_V.groesse.si))
        p.formel(am_steg, r"\sqrt{\left(@x\right)^{2} + \left(@z\right)^{2}}", {"x": q_N, "z": q_V},
                 titel=T("Resultierende je Länge am Steg"), referenz="SIA 263:2013, 6.3.2.1",
                 name="Resultierende in einer Kehlnaht")
        return self._gegen(e, p, w, "stuetze", "a", ("stuetze", "blech"),
                           [(T("Naht am Flansch der Stütze"), am_flansch),
                            (T("Naht am Steg der Stütze"), am_steg)])


#: Alle Nachweise am eingespannten Fuss, in der Folge ihrer Herleitung.
NACHWEISE = (Einspanndruck, Ankerzug, Plattenbiegung, Fussschub, Einspannnaht)
