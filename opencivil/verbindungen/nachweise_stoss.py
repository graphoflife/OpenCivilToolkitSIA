"""
opencivil/verbindungen/nachweise_stoss.py -- was ein Stoss mit Laschen neben Schrauben und Löchern braucht.

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen (:mod:`.stoss`):

- der gezogene Flansch am äussersten Loch, voll und ohne die Löcher (SIA
  263:2013, 5.1.2.1);
- die gedrückten Laschen zwischen den Schrauben beidseits der Fuge.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Eine Lasche knickt zwischen zwei Schraubenreihen wie ein Stab mit Gelenken an
beiden Enden, nach der Kurve c. Die Schrauben halten sie dort auch gegen
Verdrehen: das ist auf der sicheren Seite. Am Steg gilt die grösste
Druckspannung über die ganze Höhe.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.nachweis import UNBESCHRAENKT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, satzanfang
from opencivil.core.wert import Wert
from opencivil.stahlbau.stabilitaet import ALPHA_K, LAMBDA_0_KNICKEN, abminderung
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, REFERENZ_FLIESSEN, REFERENZ_NETTOZUG, Abscheren, Ausnuetzung, Blechspannung, Lochleibung,
    Lochriss, Verbindungsnachweis, massgebend,
)
from opencivil.verbindungen.stoss import QUER_ANTEIL, Druckblech, Stoss, Stosskraefte

REFERENZ_KONTAKT = "SIA 263:2013, 6.5.2.1"
REFERENZ_QUER = "SIA 263:2013, 6.5.2.2"


def flanschkraft_schreiben(p: Protokoll, w: Zwischenwerte, stoss: Stoss, M: Wert, N_si: float, *,
                           kurz: str, titel: str) -> Wert:
    """Die Kraft in einem Flansch aus ``M`` und ``N_si`` -- positiv, wo N sie vergrössert."""
    F = w.kraft(f"F_{kurz}", f"F_{{{kurz},Ed}}", max(0.0, stoss.im_flansch(N_si, M.groesse.si)))
    werte = {"M": M, "z": w.laenge("z", "z", stoss.z)}
    vorlage = r"\frac{@M}{@z}"
    if stoss.kappa_M:
        vorlage = r"\frac{\left(1 - @k\right) \cdot @M}{@z}"
        werte["k"] = w.zahl("kappa_M", r"\kappa_M", stoss.kappa_M)
    if abs(N_si) > NICHTS:
        vorlage += rf" {'+' if N_si > 0.0 else '-'} \frac{{\left(1 - @n\right) \cdot @N}}{{2}}"
        werte.update(n=w.zahl("kappa_N", r"\kappa_N", stoss.kappa_N), N=w.kraft("N_Ed", "N_{Ed}", abs(N_si)))
    p.formel(F, vorlage, werte, titel=titel, referenz="nach Vorgabe", name="Flanschkraft in einem Stoss")
    return F


class Flanschzug(Verbindungsnachweis):
    """Der gezogene Flansch am äussersten Loch: er trägt dort noch alles allein, mit den Löchern."""

    THEMA = T("Zug im Flansch am Stoss")
    ART = "Nf"
    FELD = "flanschzug"

    def fall(self, e, p, w, b, wirkung: Stosskraefte) -> Fallausgang:
        stoss: Stoss = b.bausteine
        f, s = stoss.flansch, wirkung
        if max(abs(s.N), abs(s.V), abs(s.M)) <= NICHTS:
            return OHNE
        if s.zug_aussen <= NICHTS and s.kontakt:
            return OHNE
        if s.zug_aussen <= NICHTS:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Beide Flansche sind gedrückt."))
        M = w.moment("M_a", "M_{a,Ed}", abs(s.M) + abs(s.V) * f.x_a)
        p.formel(M, r"@M + @V \cdot @x",
                 {"M": w.moment("M_Ed", "M_{Ed}", abs(s.M)), "V": w.kraft("V_Ed", "V_{Ed}", abs(s.V)),
                  "x": w.laenge("x_a", "x_a", f.x_a, stellen=0)},
                 titel=T("Moment am äussersten Loch, höchstens"), name="Moment am äussersten Loch eines Stosses")
        F = flanschkraft_schreiben(p, w, stoss, M, s.N, kurz="f", titel=T("Kraft im gezogenen Flansch"))
        f_y, f_u = e[f"f_y_{f.stahl}"], e[f"f_u_{f.stahl}"]
        g_1, g_2 = e[f"gamma_M1_{f.stahl}"], e[f"gamma_M2_{f.stahl}"]
        b_f, t_f = w.laenge("b", "b", f.b, stellen=0), w.laenge("t_f", "t_f", f.t)
        voll = w.kraft("N_f_Rd", "N_{f,Rd}", f.A * f_y.groesse.si / g_1.groesse.si)
        p.formel(voll, r"\frac{@b \cdot @t \cdot @f}{@g}", {"b": b_f, "t": t_f, "f": f_y, "g": g_1},
                 titel=T("Der volle Flansch fliesst"), referenz=REFERENZ_FLIESSEN, name="Zug in einem Flansch")
        A = w.flaeche("A_f_net", "A_{f,net}", f.A_net)
        p.formel(A, r"\left(@b - @n \cdot @d\right) \cdot @t",
                 {"b": b_f, "n": w.zahl("n_L", "n_L", f.loecher, stellen=0),
                  "d": w.laenge("d_0", "d_0", f.d_0, stellen=0), "t": t_f},
                 titel=T("Flansch ohne die Löcher"), name="Nettofläche eines Flanschs")
        netto = w.kraft("N_f_net_Rd", "N_{f,net,Rd}", 0.9 * f_u.groesse.si * f.A_net / g_2.groesse.si)
        p.formel(netto, r"\frac{0.9 \cdot @f \cdot @A}{@g}", {"f": f_u, "A": A, "g": g_2},
                 titel=T("Der Flansch reisst durch die Löcher"), referenz=REFERENZ_NETTOZUG,
                 name="Zug im Nettoquerschnitt")
        v = massgebend([Ausnuetzung(T("der volle Flansch fliesst"), Vergleich(F, voll)),
                        Ausnuetzung(T("der Flansch reisst durch die Löcher"), Vergleich(F, netto))])
        v.ausgang.bedingung(p, T("Kraft im Flansch gegen Widerstand"))
        return v


class Laschendruck(Verbindungsnachweis):
    """Die gedrückten Laschen: sie knicken zwischen den Schrauben beidseits der Fuge."""

    THEMA = T("Druck in den Laschen")
    ART = "NL"
    FELD = "laschendruck"

    def fall(self, e, p, w, b, wirkung: Stosskraefte) -> Fallausgang:
        orte = []
        for lasche in b.bausteine.laschen:
            kraft = self._am_steg if lasche.am_steg else self._am_flansch
            if self._gedrueckt(lasche, wirkung):
                p.titel(satzanfang(lasche.ort), ebene=4)
                orte.append(Ausnuetzung(lasche.ort, self._knicken(
                    e, p, w, lasche, kraft(p, w, b.bausteine, lasche, wirkung))))
        if orte:
            return massgebend(orte)
        if max(abs(wirkung.N), abs(wirkung.V), abs(wirkung.M)) <= NICHTS:
            return OHNE
        return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Keine Lasche ist gedrückt."))

    @staticmethod
    def _gedrueckt(l: Druckblech, s: Stosskraefte) -> bool:
        return s.mitte.N < -NICHTS or s.mitte.M > NICHTS if l.am_steg else s.druck > NICHTS

    @staticmethod
    def _masse(w: Zwischenwerte, l: Druckblech) -> Tuple[Wert, Wert]:
        return (w.laenge(f"t_{l.kurz}", f"t_{{{l.kurz}}}", l.t),
                w.laenge(f"b_{l.kurz}", f"{'h' if l.am_steg else 'b'}_{{{l.kurz}}}", l.b, stellen=0))

    def _am_flansch(self, p: Protokoll, w: Zwischenwerte, stoss: Stoss, l: Druckblech, s: Stosskraefte) -> Wert:
        """Die Druckspannung in einer Lasche am Flansch."""
        M = w.moment("M_Ed", "M_{Ed}", abs(s.M))
        F = flanschkraft_schreiben(p, w, stoss, M, -s.N, kurz="D", titel=T("Kraft im gedrückten Flansch"))
        t, b = self._masse(w, l)
        sigma = w.spannung(f"sigma_{l.kurz}", rf"\sigma_{{{l.kurz},Ed}}", s.druck / (l.n * l.t * l.b), stellen=1)
        p.formel(sigma, r"\frac{@F}{@n \cdot @t \cdot @b}" if l.n > 1 else r"\frac{@F}{@t \cdot @b}",
                 {"F": F, "t": t, "b": b, **({"n": w.zahl("n_S", "n_S", l.n, stellen=0)} if l.n > 1 else {})},
                 titel=(T("Druckspannung: aussen und innen je die halbe Kraft") if l.n > 1 else
                        T("Druckspannung in der Lasche")), name="Druckspannung in einer Lasche")
        return sigma

    def _am_steg(self, p: Protokoll, w: Zwischenwerte, stoss: Stoss, l: Druckblech, s: Stosskraefte) -> Wert:
        """Die grösste Druckspannung in den Laschen am Steg."""
        t, h = self._masse(w, l)
        N, M = max(-s.mitte.N, 0.0), s.mitte.M
        sigma = w.spannung(f"sigma_{l.kurz}", rf"\sigma_{{{l.kurz},Ed}}",
                           N / (l.n * l.t * l.b) + 6.0 * M / (l.n * l.t * l.b ** 2), stellen=1)
        p.formel(sigma, r"\frac{@N}{@n \cdot @t \cdot @h} + \frac{6 \cdot @M}{@n \cdot @t \cdot \left(@h\right)^{2}}",
                 {"N": w.kraft("N_w_Ed", "N_{w,Ed}", N), "M": w.moment("M_w_Ed", "M_{w,Ed}", M, stellen=2),
                  "n": w.zahl("n_S", "n_S", l.n, stellen=0), "t": t, "h": h},
                 titel=T("Grösste Druckspannung in den beiden Laschen"),
                 name="Druckspannung in den Laschen am Steg")
        return sigma

    def _knicken(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, l: Druckblech, sigma: Wert) -> Vergleich:
        """Die Spannung gegen die, bei der die Lasche zwischen den Schrauben knickt."""
        f_y, E, f_yd = e["f_y_blech"], e["E_a_blech"], e["f_yd_blech"]
        t, _ = self._masse(w, l)
        lam_si = l.L_K * math.sqrt(12.0) / (math.pi * l.t) * math.sqrt(f_y.groesse.si / E.groesse.si)
        lam = w.zahl(f"lam_{l.kurz}", rf"\bar\lambda_{{{l.kurz}}}", lam_si)
        p.formel(lam, r"\frac{\sqrt{12} \cdot @L}{\pi \cdot @t} \cdot \sqrt{\frac{@f}{@E}}",
                 {"L": w.laenge("L_K", "L_K", l.L_K, stellen=0), "t": t, "f": f_y, "E": E},
                 titel=T("Bezogene Schlankheit zwischen den Schrauben"), referenz="SIA 263:2013, 4.5.1.3, (7)",
                 name="Bezogene Schlankheit einer Lasche")
        chi = w.zahl(f"chi_{l.kurz}", rf"\chi_{{{l.kurz}}}",
                     abminderung(lam_si, ALPHA_K["c"], LAMBDA_0_KNICKEN)[1])
        p.wert(chi, titel=T("Abminderung nach der Knickspannungskurve c"),
               referenz="SIA 263:2013, 4.5.1.4, (8); Tabelle 8")
        sigma_Rd = w.spannung(f"sigma_{l.kurz}_Rd", rf"\sigma_{{{l.kurz},Rd}}", chi.groesse.si * f_yd.groesse.si,
                              stellen=1)
        p.formel(sigma_Rd, r"@x \cdot @f", {"x": chi, "f": f_yd}, titel=T("Druckspannung, bei der sie knickt"),
                 referenz="SIA 263:2013, 4.5.1.3, (7)", name="Knickspannung einer Lasche")
        v = Vergleich(sigma, sigma_Rd)
        v.bedingung(p, T("Druckspannung gegen Knickspannung"))
        return v


class Kontakt(Verbindungsnachweis):
    """Der Druck, der in der Fuge von Stück zu Stück geht, und was die Laschen dabei quer halten."""

    THEMA = T("Kontakt in der Fuge")
    ART = "NK"
    FELD = "kontakt"

    def fall(self, e, p, w, b, wirkung: Stosskraefte) -> Fallausgang:
        if not wirkung.kontakt:
            return OHNE
        stoss: Stoss = b.bausteine
        N, f_yd = w.kraft("N_Ed", "N_{Ed}", wirkung.kontakt), e[f"f_yd_{stoss.flansch.stahl}"]
        R = w.kraft("N_K_Rd", "N_{K,Rd}", stoss.A * f_yd.groesse.si)
        p.formel(R, r"@A \cdot @f", {"A": w.flaeche("A", "A", stoss.A), "f": f_yd},
                 titel=T("Die Stücke liegen mit dem ganzen Querschnitt auf"), referenz=REFERENZ_KONTAKT,
                 name="Kontakt in einem Stoss")
        Q = w.kraft("V_Q", "V_{Q}", QUER_ANTEIL * wirkung.kontakt)
        p.formel(Q, r"0.025 \cdot @N", {"N": N},
                 titel=T("So viel halten die Laschen quer mindestens, in jeder Richtung"), referenz=REFERENZ_QUER,
                 name="Querkraft eines Kontaktstosses")
        v = Vergleich(N, R)
        v.bedingung(p, T("Druck in der Fuge gegen Widerstand"))
        return Fallausgang(ausgang=v)


#: Nur hier.
EIGENE = (Flanschzug, Laschendruck, Kontakt)

#: Alle Nachweise eines Stosses ohne Kontakt, in der Folge ihrer Herleitung.
NACHWEISE = (Abscheren, Lochleibung, Lochriss, Blechspannung, Flanschzug, Laschendruck)
