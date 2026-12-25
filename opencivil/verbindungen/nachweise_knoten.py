"""
opencivil/verbindungen/nachweise_knoten.py -- die Nachweise eines geschweissten Rahmenknotens (SIA 263:2013, 6.6).

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen (:mod:`.knoten`):

- das Moment gegen den Biegewiderstand, mit N (6.6.2);
- der Schub im Schubfeld der Stütze (6.6.3);
- die Nähte am Flansch und am Steg des Trägers, der Rippen und der Stegbleche.

NACH VORGABE, NICHT NACHGESCHLAGEN:
N geht je zur Hälfte durch die Flansche. Eine Rippe bekommt so viel von der
Kraft eines Flanschs, wie sie vom Widerstand stellt, und gibt alles an den
Steg weiter. Die Naht eines Stegblechs trägt seinen Schub auf jedem Rand.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import List, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import N_PRO_MM, Groesse
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.verbindungen.knoten import Knoten, Knotenkraefte
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, Ausnuetzung, Kehlnaht, Verbindungsnachweis, massgebend,
)

REFERENZ_BIEGUNG = "SIA 263:2013, 6.6.2.3"
REFERENZ_N = "SIA 263:2013, 6.6.2.5"
REFERENZ_SCHUBFELD = "SIA 263:2013, 6.6.3.3, (89)"


class Knotennachweis(Verbindungsnachweis):
    """Ein Nachweis am Knoten: er liest die Bausteine und was in ihnen wirkt."""

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        return self.am_knoten(e, p, w, b.bausteine, wirkung)

    def am_knoten(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knoten,
                  s: Knotenkraefte) -> Fallausgang:
        raise NotImplementedError


class Knotenmoment(Knotennachweis):
    """Das Moment gegen das, was Flansche und Steg zusammen übertragen."""

    THEMA = T("Biegung im Knoten")
    ART = "M"
    FELD = "knotenmoment"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        M, N = abs(s.M), abs(s.N)
        if M <= NICHTS and N <= NICHTS:
            return OHNE
        N_Ed = w.kraft("N_Ed", "N_{Ed}", N)
        if s.M_Rd <= 0.0 or M <= NICHTS:
            return self._nur_N(p, w, k, s, N_Ed)
        zug, druck = k.flansche(s.M)
        rest = []
        for name, zeichen, stelle, H_si, vorzeichen, titel in (
                ("Z", "Z", zug, zug.H(False), -1.0, T("Was der gezogene Flansch für das Moment behält")),
                ("D", "D", druck, druck.H(True), 1.0, T("Was der gedrückte Flansch für das Moment behält"))):
            index = f"{zeichen},{stelle.kurz}" if stelle.kurz else zeichen
            H = w.kraft(f"H_{name}", f"H_{{{index},Rd}}", H_si)
            if N > NICHTS:
                aus, H = H, w.kraft(f"H_{name}_M", f"H_{{{index},M}}", H_si + vorzeichen * s.N / 2.0)
                p.formel(H, rf"@H {'+' if vorzeichen * s.N > 0.0 else '-'} \frac{{@N}}{{2}}",
                         {"H": aus, "N": N_Ed}, titel=titel, referenz=REFERENZ_N,
                         name="Flanschkraft neben einer Normalkraft")
            rest.append(H)
        H_Rd = w.kraft("H_Rd", "H_{Rd}", min(h.groesse.si for h in rest))
        p.formel(H_Rd, r"\min\left[@Z;\ @D\right]", {"Z": rest[0], "D": rest[1]},
                 titel=T("Der schwächere der beiden Flansche"), name="Massgebende Flanschkraft")
        M_Rd = w.moment("M_Rd", "M_{Rd}", s.M_Rd)
        p.formel(M_Rd, r"@H \cdot @z + @W",
                 {"H": H_Rd, "z": w.laenge("z", "z", k.z), "W": w.moment("M_w", "M_{w,Rd}", k.M_w)},
                 titel=T("Biegewiderstand des Knotens"), referenz=REFERENZ_BIEGUNG,
                 name="Biegewiderstand eines Rahmenknotens")
        v = Vergleich(w.moment("M_Ed", "M_{Ed}", M), M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand"))
        return Fallausgang(ausgang=v, begruendung=(
            T("Massgebend ist der gezogene Flansch.") if rest[0].groesse.si < rest[1].groesse.si else
            T("Massgebend ist der gedrückte Flansch.") if rest[1].groesse.si < rest[0].groesse.si else
            T("Beide Flansche tragen gleich viel.")))

    @staticmethod
    def _nur_N(p: Protokoll, w: Zwischenwerte, k: Knoten, s: Knotenkraefte, N_Ed: Wert) -> Fallausgang:
        """N allein, oder N, das schon ohne Moment zu viel ist."""
        H = w.kraft("H_Ed", "H_{Ed}", abs(s.N) / 2.0)
        p.formel(H, r"\frac{@N}{2}", {"N": N_Ed}, titel=T("Die Hälfte der Normalkraft in jedem Flansch"),
                 referenz="nach Vorgabe", name="Normalkraft in einem Flansch")
        v = Vergleich(H, w.kraft("H_Rd", "H_{Rd}", k.ohne_moment(s.N)))
        v.bedingung(p, T("Kraft im Flansch gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=(
            T("Schon die Normalkraft allein ist zu viel.") if abs(s.M) > NICHTS else
            T("Unter der Normalkraft allein.")))


class Schubfeld(Knotennachweis):
    """Der Schub im Steg der Stütze zwischen den Flanschen des Trägers."""

    THEMA = T("Schubfeld in der Stütze")
    ART = "VKn"
    FELD = "schubfeld"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        if s.V_Kn <= NICHTS:
            return OHNE
        V, V_Rd = schub_schreiben(p, w, k, s)
        v = Vergleich(V, V_Rd)
        v.bedingung(p, T("Schub gegen Schubwiderstand"))
        return Fallausgang(ausgang=v)


def schub_schreiben(p: Protokoll, w: Zwischenwerte, k: Knoten, s: Knotenkraefte) -> Tuple[Wert, Wert]:
    """Was im Schubfeld wirkt und was es trägt."""
    V = w.kraft("V_Kn", "V_{Kn,Ed}", s.V_Kn)
    p.formel(V, r"\frac{@M}{@z} + \frac{@N}{2}",
             {"M": w.moment("M_Ed", "M_{Ed}", abs(s.M)), "z": w.laenge("z", "z", k.z),
              "N": w.kraft("N_Ed", "N_{Ed}", abs(s.N))},
             titel=T("Schub im Schubfeld, ohne die Querkraft der Stütze"), referenz="nach Vorgabe",
             name="Schub im Schubfeld eines Rahmenknotens")
    return V, w.kraft("V_Rd", "V_{Rd}", k.V_Rd)


def naht_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, *, F: Wert, laenge: Tuple[str, str, float],
                   n: int, a: str, staehle: Sequence[str], index: str, titel: str) -> Vergleich:
    """``n`` gleiche Nähte der ``laenge`` (Name, Zeichen, m) unter ``F``, je Länge gegen ihren Widerstand."""
    name, zeichen, l_si = laenge
    l = w.laenge(name, zeichen, l_si, stellen=0)
    q = w.wert(f"q_{index}", f"q_{{{index},Ed}}", Groesse.aus_si(F.groesse.si / (n * l_si), N_PRO_MM), 0)
    p.formel(q, r"\frac{@F}{@n \cdot @l}", {"F": F, "n": w.zahl(f"n_{index}", "n", n, stellen=0), "l": l},
             titel=titel, name="Kraft je Länge in gleichen Nähten")
    R = kehlnaht.widerstand_schreiben(p, w, a=e[a], f_uE=e["f_uE"], f_y=kehlnaht.schwaechster(e, staehle),
                                      gamma_M2=e[f"gamma_M2_{staehle[0]}"])
    return Vergleich(q, R)


def flanschkraft_schreiben(p: Protokoll, w: Zwischenwerte, k: Knoten, s: Knotenkraefte) -> Wert:
    """Die Kraft im stärker belasteten Flansch, nachdem der Steg seinen Teil vom Moment hat."""
    H = w.kraft("H_Ed", "H_{Ed}", s.H)
    p.formel(H, r"\frac{@M - @W}{@z} + \frac{@N}{2}",
             {"M": w.moment("M_Ed", "M_{Ed}", abs(s.M)), "W": w.moment("M_w_Ed", "M_{w,Ed}", s.M_w),
              "z": w.laenge("z", "z", k.z), "N": w.kraft("N_Ed", "N_{Ed}", abs(s.N))},
             titel=T("Kraft im stärker belasteten Flansch"), referenz=REFERENZ_N,
             name="Flanschkraft in einem Rahmenknoten")
    return H


class Flanschnaht(Knotennachweis):
    """Die Kehlnähte an den Flanschen des Trägers, auf der Breite, die mitträgt."""

    THEMA = T("Kehlnaht am Flansch")
    ART = "Ff"
    FELD = "flanschnaht"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        if s.H <= NICHTS:
            return OHNE
        zu_weich = kehlnaht.zu_weich(e, k.naht.staehle)
        if zu_weich:
            return zu_weich
        H = flanschkraft_schreiben(p, w, k, s)
        naht = k.flanschnaht
        l = w.laenge("l_f", "l_f", naht.laenge, stellen=0)
        p.formel(l, r"2 \cdot @b - @t - 2 \cdot @r",
                 {"b": w.laenge("b_f", "b_f", naht.b), "t": w.laenge("t_w", "t_w", naht.t_w),
                  "r": w.laenge("r", "r", naht.r, stellen=0)},
                 titel=T("Länge der beiden Nähte, aussen und innen am Flansch"),
                 referenz="SIA 263:2013, 6.3.4", name="Länge der Nähte an einem Flansch")
        v = naht_schreiben(p, w, e, F=H, laenge=("l_f", "l_f", l.groesse.si), n=1, a="a_f",
                           staehle=k.naht.staehle, index="f", titel=T("Kraft je Länge in den Nähten"))
        v.bedingung(p, T("Kraft je Länge gegen Widerstand der Naht"))
        return Fallausgang(ausgang=v)


class Stegnaht(Kehlnaht):
    """Die Kehlnähte am Steg des Trägers, unter V und seinem Teil vom Moment."""

    THEMA = T("Kehlnaht am Steg")
    FELD = "stegnaht"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        if wirkung.M_w > NICHTS:
            p.text(T("Die Naht trägt V und den Teil des Moments, der durch den Steg geht: "
                     "{M_w:.1f} kNm von {M:.1f} kNm.", M_w=wirkung.M_w / 1e3, M=abs(wirkung.M) / 1e3))
        return super().fall(e, p, w, b, wirkung)


class Rippennaht(Knotennachweis):
    """Die Nähte der Rippen: am Flansch der Stütze und an ihrem Steg."""

    THEMA = T("Nähte der Rippen")
    ART = "R"
    FELD = "rippe"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        if s.H <= NICHTS:
            return OHNE
        r, staehle = k.rippe, ("blech", "tragend")
        if min(r.l_f, r.l_w) < kehlnaht.LAENGE_AB:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Eine Naht unter {ab:.0f} mm Länge zählt nicht ({stelle}).",
                ab=kehlnaht.LAENGE_AB * 1e3, stelle=normstelle(kehlnaht.REFERENZ_LAENGE)))
        zu_weich = kehlnaht.zu_weich(e, staehle)
        if zu_weich:
            return zu_weich
        H = flanschkraft_schreiben(p, w, k, s)
        F = w.kraft("F_R", "F_{R,Ed}", s.H * r.anteil)
        p.formel(F, r"@k \cdot @H", {"k": w.zahl("k_R", "k_R", r.anteil, stellen=2), "H": H},
                 titel=T("Was die beiden Rippen davon nehmen"), referenz="nach Vorgabe",
                 name="Kraft in einem Rippenpaar")
        orte: List[Ausnuetzung] = []
        for name, zeichen, l, index, ort, titel in (
                ("l_Rf", "l_{R,f}", r.l_f, "R,f", T("am Flansch der Stütze"),
                 T("Am Flansch der Stütze, je Länge in vier Nähten")),
                ("l_Rw", "l_{R,w}", r.l_w, "R,w", T("am Steg der Stütze"),
                 T("Am Steg der Stütze, je Länge in vier Nähten"))):
            orte.append(Ausnuetzung(ort, naht_schreiben(
                p, w, e, F=F, laenge=(name, zeichen, l), n=4, a="a_R", staehle=staehle, index=index,
                titel=titel)))
        return massgebend(orte)


class Stegblechnaht(Knotennachweis):
    """Die Naht rings um ein Stegblech, unter dem Schub, den es übernimmt."""

    THEMA = T("Naht der Stegbleche")
    ART = "S"
    FELD = "stegblech"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        if s.V_Kn <= NICHTS:
            return OHNE
        staehle, bleche = ("blech", "tragend"), k.bleche
        zu_weich = kehlnaht.zu_weich(e, staehle)
        if zu_weich:
            return zu_weich
        V, V_Rd = schub_schreiben(p, w, k, s)
        F = w.kraft("V_S1", "V_{S,1}", s.V_Kn * bleche.V / k.V_Rd / bleche.n)
        p.formel(F, r"\frac{@V}{@R} \cdot \frac{@D}{@n}",
                 {"V": V, "R": V_Rd, "D": w.kraft("dV", r"\Delta V_{st,Rd}", bleche.V),
                  "n": w.zahl("n_S", "n_S", bleche.n, stellen=0)},
                 titel=T("Schub in einem Stegblech"), referenz="nach Vorgabe",
                 name="Schub in einem Stegblech")
        v = naht_schreiben(p, w, e, F=F, laenge=("b_S", "b_S", bleche.b), n=1, a="a_S", staehle=staehle,
                           index="S", titel=T("Kraft je Länge auf jedem Rand des Blechs"))
        v.bedingung(p, T("Kraft je Länge gegen Widerstand der Naht"))
        return Fallausgang(ausgang=v)


#: In der Folge ihrer Herleitung.
NACHWEISE = (Knotenmoment, Schubfeld, Flanschnaht, Stegnaht, Rippennaht, Stegblechnaht)
