"""
opencivil/verbindungen/nachweise.py -- die Nachweise einer Verbindung im Stahlbau (SIA 263:2013).

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen (:mod:`.bausteine`) und dem, was in ihnen wirkt:

- Abscheren der Schrauben, (73) bis (75);
- Lochleibung in den Blechen, (76);
- Riss durch die Löcher: der Nettoquerschnitt, (39) und (82), und der Block,
  der ausreisst, (83);
- das volle Blech unter N, V und M: die Vergleichsspannung, (6);
- die Kehlnaht, (87) und (88);
- der Steg, an den das Blech geschweisst ist, auf Schub;
- was von einem ausgeklinkten Träger übrig ist, unter N, V und M.

Mehrere Bleche und Risse sind eine Frage: es zählt, was am meisten
ausgenützt ist, und nur das steht im Urteil.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Lochleibung unter schräger Kraft quadratisch, V und N an einem Riss linear
zusammengezählt, das Moment in der Lochreihe elastisch mit dem Wert von
(39), und die Schubspannung im vollen Blech gleichmässig verteilt, zusammen
mit der grössten Normalspannung. Alles auf der sicheren Seite ausser der
gleichmässigen Schubspannung: elastisch ist sie in der Mitte das 1.5-fache,
dort aber ohne Biegespannung.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
import re
from typing import Any, Iterator, List, NamedTuple, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import CM3, CM4, N_PRO_MM, Groesse, kleinstes
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Vergleich,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, satzanfang
from opencivil.core.wert import Wert
from opencivil.nachweis.bauteilnachweis import Bauteilnachweis
from opencivil.verbindungen.bausteine import (
    Blechschnitt, Lochblech, Riss, Schraubengruppe, Wirkung,
)
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild, Schraubenkraft
from opencivil.verbindungen.mittel import kehlnaht, schraube
from opencivil.verbindungen.mittel.schraube import Schraube

REFERENZ_GLEICHGEWICHT = "SIA 263:2013, 6.6.3.1"
REFERENZ_FLIESSEN = "SIA 263:2013, 5.1.2.1, (38)"
REFERENZ_NETTOZUG = "SIA 263:2013, 5.1.2.1, (39)"
REFERENZ_NETTOSCHUB = "SIA 263:2013, 6.2.4.3, (82)"
REFERENZ_BLOCK = "SIA 263:2013, 6.2.4.3, (83)"
REFERENZ_VERGLEICH = "SIA 263:2013, 4.3.5.4, (6)"
REFERENZ_SCHUB = "SIA 263:2013, 5.1.4.1"

#: Unter dieser Kraft oder diesem Moment wirkt nichts, N und Nm.
NICHTS = 1e-6

#: Darunter steht eine Kraft je Verbindungsmittel oder ein Moment mit einer Stelle mehr da, N und Nm.
KLEINE_KRAFT, KLEINES_MOMENT = 3e3, 1e3


def kraftstellen(si: float) -> int:
    """
    Wie viele Stellen eine Kraft je Verbindungsmittel in kN braucht: ein Nagel
    trägt 0.75 kN, und mit 0.8 ginge die nächste Formel nicht mehr auf.
    """
    return 2 if NICHTS < abs(si) < KLEINE_KRAFT else 1


def momentstellen(si: float) -> int:
    """Dasselbe für ein Moment in kNm."""
    return 3 if NICHTS < abs(si) < KLEINES_MOMENT else 2


class Ausnuetzung(NamedTuple):
    """Ein Ort und was dort gegeneinander steht."""

    ort: str
    vergleich: Vergleich


def massgebend(orte: Sequence[Ausnuetzung], allein: str = "") -> Fallausgang:
    """
    Der Ort mit dem kleinsten Erfüllungsgrad, bei gleichem der erste --
    ``allein`` sagt, wo, wenn es nur einen gibt.
    """
    ort = kleinstes(orte, lambda o: o.vergleich.grad)
    return Fallausgang(ausgang=ort.vergleich, begruendung=(
        T("Massgebend: {ort}.", ort=ort.ort) if ort.ort else allein))


def summe(p: Protokoll, w: Zwischenwerte, name: str,
          paare: Sequence[Tuple[Wert, Wert]]) -> Optional[Vergleich]:
    """
    Einwirkungen gegen ihre Widerstände: eine allein steht direkt dagegen,
    mehrere zählen linear zusammen und stehen gegen eins. ``None``: keine.
    """
    wirksam = [(e, r) for e, r in paare if abs(e.groesse.si) > NICHTS]
    if len(wirksam) < 2:
        return Vergleich(*wirksam[0]) if wirksam else None
    eta = w.zahl(f"eta_{name}", rf"\eta_{{{name}}}",
                 sum(e.groesse.si / r.groesse.si for e, r in wirksam))
    vorlage = " + ".join(rf"\frac{{@E{i}}}{{@R{i}}}" for i in range(len(wirksam)))
    p.formel(eta, vorlage, {f"{z}{i}": wert for i, paar in enumerate(wirksam)
                            for z, wert in zip("ER", paar)},
             titel=(T("Beide zusammen, linear") if len(wirksam) == 2
                    else T("Alle zusammen, linear")), name="Ausnützung, linear zusammengezählt")
    return Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))


class Verbindungsnachweis(Bauteilnachweis):
    """Ein Nachweis einer Verbindung: ``bauteil`` stellt die Bausteine, je Kombination ein Grad."""

    UNBEREIT = T("Die Masse passen nicht zusammen.")

    def vorweg(self, e: Eingaben, p: Protokoll, b: Any) -> None:
        if b.je_blech < 1.0:
            p.text(T("Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt "
                     "{anteil:.0f} % der ganzen.", anteil=100.0 * b.je_blech))

    def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any,
                 vorweg: Any) -> Fallausgang:
        return self.fall(e, p, w, b, b.wirkungen[teil.kennung])

    def fall(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any,
             wirkung: Wirkung) -> Fallausgang:
        raise NotImplementedError


OHNE = Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)


def wirkt(s: Schnittkraefte) -> bool:
    return any(abs(x) > NICHTS for x in s)


def belastet(p: Protokoll, b: Any, wirkung: Wirkung) -> Iterator[Tuple[Schraubengruppe, Schnittkraefte]]:
    """Je Schraubengruppe, in der etwas wirkt, sie und ihre Kräfte, unter ihrer Überschrift."""
    for gruppe, s in zip(b.bausteine.gruppen, wirkung.schrauben):
        if wirkt(s):
            if gruppe.ort:
                p.titel(satzanfang(gruppe.ort), ebene=4)
            yield gruppe, s


class Abscheren(Verbindungsnachweis):
    """Die am stärksten belastete Schraube auf Abscheren."""

    THEMA = T("Abscheren der Schrauben")
    ART = "Fv"
    FELD = "abscheren"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        orte = [Ausnuetzung(gruppe.ort, self._gruppe(e, p, w, gruppe, s))
                for gruppe, s in belastet(p, b, wirkung)]
        return massgebend(orte, T("In der am stärksten belasteten Schraube.")) if orte else OHNE

    @staticmethod
    def _gruppe(e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe,
                s: Schnittkraefte) -> Vergleich:
        """Die am stärksten belastete Schraube einer Gruppe."""
        F_x, F_z = schraubenkraft_schreiben(p, w, gruppe.bild, s, quer=gruppe.quer)
        F = w.kraft("F_v_Ed", "F_{v,Ed}", math.hypot(F_x.groesse.si, F_z.groesse.si))
        p.formel(F, r"\sqrt{\left(@x\right)^{2} + \left(@z\right)^{2}}", {"x": F_x, "z": F_z},
                 titel=T("Kraft der am stärksten belasteten Schraube"),
                 name="Kraft einer Schraube")
        if gruppe.fugen > 1:
            F = _geteilt(p, w, F, gruppe.fugen, r"F_{v,Ed,1}", T("Kraft je Scherfuge"))
        F_Rd = schraube.abscheren_schreiben(p, w, gruppe.schraube, e["gamma_M2_blech"],
                                            max(gruppe.bild.hoehe, gruppe.bild.breite))
        v = Vergleich(F, F_Rd)
        v.bedingung(p, T("Schraubenkraft gegen Scherwiderstand"))
        return v


def _geteilt(p: Protokoll, w: Zwischenwerte, F: Wert, m: int, symbol: str, titel: str) -> Wert:
    """Ein ``m``-tel einer Kraft: in jeder von ``m`` Scherfugen oder jedem von ``m`` gleichen Blechen."""
    je = w.kraft(f"{F.definition.id.rsplit('.', 1)[-1]}_je", symbol, F.groesse.si / m)
    p.formel(je, r"\frac{@F}{@m}", {"F": F, "m": w.zahl("m", "m", m, stellen=0)}, titel=titel,
             name="Kraft, auf mehrere gleiche Teile verteilt")
    return je


def _je_blech(p: Protokoll, w: Zwischenwerte, F: Wert, blech: Lochblech) -> Wert:
    """Was ein Blech von der Kraft ``F`` bekommt, wo mehrere gleiche liegen."""
    if blech.anzahl == 1 or F.groesse.si <= NICHTS:
        return F
    # Von N und V heissen die Teile F_N und F_V: es ist immer dieselbe Formel.
    symbol = re.sub(r"^([NV])_\{", r"F_{\1,", F.definition.symbol).replace("Ed", f"Ed,{blech.index}")
    return _geteilt(p, w, F, blech.anzahl, symbol,
                    blech.teil or T("{blech}: Kraft in einem von {anzahl}", blech=blech.name,
                                    anzahl=blech.anzahl))


def schraubenkraft_schreiben(p: Protokoll, w: Zwischenwerte, bild: Schraubenbild,
                             s: Schnittkraefte, k: Optional[Schraubenkraft] = None,
                             referenz: str = REFERENZ_GLEICHGEWICHT,
                             quer: bool = False) -> Tuple[Wert, Wert]:
    """
    Die Anteile längs N und längs V in der Schraube ``k``, ohne Angabe in der
    am stärksten belasteten, als Beträge. ``quer``: siehe
    :attr:`~opencivil.verbindungen.bausteine.Schraubengruppe.quer`.
    """
    k = k or bild.groesste(s)
    I = bild.I_p
    n = w.zahl("n", "n", bild.anzahl, stellen=0)
    N = w.kraft("N_Ed", "N_{Ed}", abs(s.N))
    V = w.kraft("V_Ed", "V_{Ed}", abs(s.V))
    M = w.moment("M_Ed", "M_{Ed}", abs(s.M), stellen=momentstellen(s.M))
    I_p = w.flaeche("I_p", r"\Sigma r^{2}", I)
    heraus = []
    for achse, kraft, arm, titel, wert in (
            ("x", N, abs(k.z), T("Waagrechter Anteil, aus M") if quer else
             T("Anteil längs des Stabs, aus N und M"), k.F_x),
            ("z", V, abs(k.x), T("Lotrechter Anteil, aus V und M") if quer else
             T("Anteil quer zum Stab, aus V und M"), k.F_z)):
        F = w.kraft(f"F_{achse}", f"F_{{{achse},Ed}}", abs(wert), stellen=kraftstellen(wert))
        r = w.laenge(f"r_{achse}", "r_z" if achse == "x" else "r_x", arm)
        # In einer anderen Schraube als der am stärksten belasteten kann M entlasten.
        aus_M = M.groesse.si * arm / I if M.groesse.si > NICHTS else 0.0
        entlastet = abs(wert) < kraft.groesse.si / bild.anzahl + aus_M - 1.0
        verteilt = "Schraubenkraft, elastisch verteilt"
        if bild.anzahl == 1:  # Allein nimmt eine Schraube kein Moment auf: Σr² ist null.
            p.formel(F, r"\frac{@K}{@n}", {"K": kraft, "n": n}, titel=titel, referenz=referenz,
                     name=verteilt)
        else:
            vorlage, name = ((r"\left|\frac{@K}{@n} - \frac{@M \cdot @r}{@I}\right|",
                              "Schraubenkraft, wo das Moment entlastet") if entlastet else
                             (r"\frac{@K}{@n} + \frac{@M \cdot @r}{@I}", verteilt))
            p.formel(F, vorlage, {"K": kraft, "n": n, "M": M, "r": r, "I": I_p}, titel=titel,
                     referenz=referenz, name=name)
        heraus.append(F)
    return heraus[0], heraus[1]


class Lochleibung(Verbindungsnachweis):
    """Der Druck der Schrauben auf die Lochwand, je Blech."""

    THEMA = T("Lochleibung")
    ART = "Fb"
    FELD = "lochleibung"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        orte = [ort for gruppe, s in belastet(p, b, wirkung)
                for ort in self._gruppe(e, p, w, gruppe, s)]
        return massgebend(orte) if orte else OHNE

    def _gruppe(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe,
                s: Schnittkraefte) -> List[Ausnuetzung]:
        """Je Blech einer Gruppe seine Lochwand."""
        bild, quer_zum_stab = gruppe.bild, gruppe.quer
        F_x, F_z = schraubenkraft_schreiben(p, w, bild, s, quer=quer_zum_stab)
        quer = bild.p_2 if bild.spalten > 1 else None
        laengs = bild.p_1 if bild.reihen > 1 else None
        orte = []
        for blech in gruppe.bleche:
            i = blech.index
            t = w.laenge(f"t_{i}", f"t_{i}", blech.t)
            gemeinsam = dict(s=gruppe.schraube, t=t, f_u=e[f"f_u_{blech.stahl}"],
                             gamma_M2=e[f"gamma_M2_{blech.stahl}"])
            R_x = schraube.lochleibung_schreiben(
                p, w, index=f"{i},x", e=blech.rand_x, abstand=quer, **gemeinsam,
                titel=(
                    T("{blech}: Lochleibung waagrecht", blech=blech.name) if quer_zum_stab else
                    T("{blech}: Lochleibung längs des Stabs", blech=blech.name)))
            R_z = schraube.lochleibung_schreiben(
                p, w, index=f"{i},z", e=blech.rand_z, abstand=laengs, **gemeinsam,
                titel=(
                    T("{blech}: Lochleibung lotrecht", blech=blech.name) if quer_zum_stab else
                    T("{blech}: Lochleibung quer zum Stab", blech=blech.name)))
            orte.append(Ausnuetzung(blech.name, self._schraeg(
                p, w, i, blech, _je_blech(p, w, F_x, blech), R_x, _je_blech(p, w, F_z, blech),
                R_z)))
        return orte

    @staticmethod
    def _schraeg(p: Protokoll, w: Zwischenwerte, i: str, blech: Lochblech, F_x: Wert, R_x: Wert,
                 F_z: Wert, R_z: Wert) -> Vergleich:
        if F_x.groesse.si <= NICHTS:
            return Vergleich(F_z, R_z)
        if F_z.groesse.si <= NICHTS:
            return Vergleich(F_x, R_x)
        eta = w.zahl(f"eta_{i}", rf"\eta_{i}", math.hypot(F_x.groesse.si / R_x.groesse.si,
                                                         F_z.groesse.si / R_z.groesse.si))
        p.formel(eta, r"\sqrt{\left(\frac{@Fx}{@Rx}\right)^{2} + \left(\frac{@Fz}{@Rz}\right)^{2}}",
                 {"Fx": F_x, "Rx": R_x, "Fz": F_z, "Rz": R_z},
                 titel=T("{blech}: beide Richtungen zusammen", blech=blech.name),
                 name="Lochleibung unter schräger Kraft")
        return Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))


class Lochriss(Verbindungsnachweis):
    """Das Blech reisst durch die Löcher: der Nettoquerschnitt oder ein Block."""

    THEMA = T("Riss durch die Löcher")
    ART = "net"
    FELD = "lochriss"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        orte = [ort for gruppe, s in belastet(p, b, wirkung)
                for ort in self._gruppe(e, p, w, gruppe, s)]
        return massgebend(orte) if orte else OHNE

    def _gruppe(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe,
                s: Schnittkraefte) -> List[Ausnuetzung]:
        """Je Blech einer Gruppe, wie es an ihren Löchern reisst."""
        V = w.kraft("V_Ed", "V_{Ed}", abs(s.V))
        N = w.kraft("N_Ed", "N_{Ed}", max(s.N, 0.0))
        orte: List[Ausnuetzung] = []
        for blech in gruppe.bleche:
            if not blech.risse:
                continue
            v = summe(p, w, f"{blech.index},net", [
                (_je_blech(p, w, E, blech), self._schwaechster(e, p, w, gruppe.schraube, blech, quer))
                for E, quer in ((V, True), (N, False)) if E.groesse.si > NICHTS])
            if v is not None:
                orte.append(Ausnuetzung(blech.name, v))
            if blech.hoehe is not None:
                orte += self._lochreihe(e, p, w, gruppe, blech, N, s)
        return orte

    def _schwaechster(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraube,
                      blech: Lochblech, quer: bool) -> Wert:
        """Der kleinste Widerstand der Risse in einer Richtung."""
        return kleinstes((self.riss(e, p, w, s, blech, r) for r in blech.risse if r.quer is quer),
                         lambda r: r.groesse.si)

    @staticmethod
    def riss(e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraube, blech: Lochblech,
              r: Riss) -> Wert:
        """Der Widerstand entlang eines Risses, mit seinen Flächen."""
        i = f"{blech.index},{r.kurz}"
        d_0 = w.laenge("d_0", "d_0", s.d_0, stellen=0)
        t = w.laenge(f"t_{blech.index}", f"t_{blech.index}", blech.t)
        f_u, f_y = e[f"f_u_{blech.stahl}"], e[f"f_y_{blech.stahl}"]
        g = e[f"gamma_M2_{blech.stahl}"]
        titel = T("{blech}: {riss}", blech=blech.name, riss=r.titel)
        if r.voll is not None:
            A, g_1 = w.flaeche(f"A_{i}", rf"A_{{{blech.index}}}", r.voll), e[f"gamma_M1_{blech.stahl}"]
            R = w.kraft(f"R_{i}", rf"N_{{Rd,{i}}}", r.voll * f_y.groesse.si / g_1.groesse.si)
            p.formel(R, r"\frac{@A \cdot @f}{@g}", {"A": A, "f": f_y, "g": g_1}, titel=titel,
                     referenz=REFERENZ_FLIESSEN, name="Zug im vollen Querschnitt")
            return R

        def netto(linie: Any, name: str) -> Wert:
            l = w.laenge(f"l_{name}_{i}", rf"l_{{{name},{i}}}", linie.laenge)
            n = w.zahl(f"n_{name}_{i}", rf"n_{{{name},{i}}}", linie.loecher, stellen=1)
            A = w.flaeche(f"A_{name}_{i}", rf"A_{{{name},{i}}}", linie.netto(d_0.groesse.si)
                          * blech.t)
            p.formel(A, r"\left(@l - @n \cdot @d\right) \cdot @t",
                     {"l": l, "n": n, "d": d_0, "t": t}, titel=titel,
                     name="Nettofläche einer Risslinie")
            return A

        if r.zug is None:
            A = netto(r.schub, "v")
            R = w.kraft(f"R_{i}", rf"V_{{Rd,{i}}}", 0.9 * f_u.groesse.si * A.groesse.si
                        / (math.sqrt(3.0) * g.groesse.si))
            p.formel(R, r"\frac{0.9 \cdot @f \cdot @A}{\sqrt{3} \cdot @g}",
                     {"f": f_u, "A": A, "g": g}, titel=titel, referenz=REFERENZ_NETTOSCHUB,
                     name="Schub im Nettoquerschnitt")
            return R
        A_t = netto(r.zug, "t")
        if r.schub is None:
            R = w.kraft(f"R_{i}", rf"N_{{Rd,{i}}}",
                        0.9 * f_u.groesse.si * A_t.groesse.si / g.groesse.si)
            p.formel(R, r"\frac{0.9 \cdot @f \cdot @A}{@g}", {"f": f_u, "A": A_t, "g": g},
                     titel=titel, referenz=REFERENZ_NETTOZUG, name="Zug im Nettoquerschnitt")
            return R
        if r.schub.loecher:
            A_v = netto(r.schub, "v")
        else:
            l_v = w.laenge(f"l_v_{i}", rf"l_{{v,{i}}}", r.schub.laenge)
            A_v = w.flaeche(f"A_v_{i}", rf"A_{{v,{i}}}", r.schub.laenge * blech.t)
            p.formel(A_v, r"@l \cdot @t", {"l": l_v, "t": t},
                     titel=T("{blech}: Scherfläche, ohne Abzug der Löcher", blech=blech.name),
                     name="Bruttofläche einer Scherlinie")
        R = w.kraft(f"R_{i}", rf"R_{{Rd,{i}}}",
                    (0.9 * f_u.groesse.si * A_t.groesse.si
                     + f_y.groesse.si / math.sqrt(3.0) * A_v.groesse.si) / g.groesse.si)
        p.formel(R, r"\frac{0.9 \cdot @fu \cdot @At + \frac{@fy}{\sqrt{3}} \cdot @Av}{@g}",
                 {"fu": f_u, "At": A_t, "fy": f_y, "Av": A_v, "g": g}, titel=titel,
                 referenz=REFERENZ_BLOCK, name="Ausreissen eines Blocks")
        return R

    @staticmethod
    def _lochreihe(e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe,
                   blech: Lochblech, N: Wert, s: Schnittkraefte) -> List[Ausnuetzung]:
        """
        Zug und das Moment der Schrauben in der äussersten Lochreihe, elastisch
        im Nettoquerschnitt -- von mehreren gleichen Blechen in allen zusammen.
        """
        bild, d_0 = gruppe.bild, gruppe.schraube.d_0
        z_i = blech.lochhoehen(bild, d_0)
        t = blech.anzahl * blech.t
        I = t * (blech.hoehe ** 3 / 12.0 - sum(d_0 ** 3 / 12.0 + d_0 * z * z for z in z_i))
        A = t * (blech.hoehe - len(z_i) * d_0)
        f_u, g = e[f"f_u_{blech.stahl}"], e[f"gamma_M2_{blech.stahl}"]
        M = w.moment("M_Ed", "M_{Ed}", abs(s.M), stellen=momentstellen(s.M))
        paare = []
        titel = T("{blech}: Zug in der Lochreihe", blech=blech.name)
        if N.groesse.si > NICHTS:
            A_net = w.flaeche("A_net", "A_{net}", A)
            p.wert(A_net, titel=(
                T("{blech}: Fläche ohne die Löcher", blech=blech.name) if blech.anzahl == 1 else
                T("{blech}: Fläche ohne die Löcher, alle {n} zusammen", blech=blech.name,
                  n=blech.anzahl)))
            N_Rd = w.kraft("N_Rd_net", "N_{Rd,net}", 0.9 * f_u.groesse.si * A / g.groesse.si)
            p.formel(N_Rd, r"\frac{0.9 \cdot @f \cdot @A}{@g}", {"f": f_u, "A": A_net, "g": g},
                     titel=titel, referenz=REFERENZ_NETTOZUG, name="Zug im Nettoquerschnitt")
            paare.append((N, N_Rd))
        if M.groesse.si > NICHTS:
            W = w.wert("W_net", "W_{net}", Groesse.aus_si(I / (blech.hoehe / 2.0), CM3), 1)
            p.wert(W, titel=(
                T("{blech}: Widerstandsmoment ohne die Löcher", blech=blech.name)
                if blech.anzahl == 1 else
                T("{blech}: Widerstandsmoment ohne die Löcher, alle {n} zusammen", blech=blech.name,
                  n=blech.anzahl)))
            M_Rd = w.moment("M_Rd_net", "M_{Rd,net}",
                            0.9 * f_u.groesse.si * W.groesse.si / g.groesse.si, stellen=2)
            p.formel(M_Rd, r"\frac{0.9 \cdot @f \cdot @W}{@g}", {"f": f_u, "W": W, "g": g},
                     titel=T("{blech}: Biegung in der Lochreihe", blech=blech.name),
                     referenz="nach Vorgabe", name="Biegung im Nettoquerschnitt")
            paare.append((M, M_Rd))
        v = summe(p, w, f"{blech.index},M", paare)
        ort = T("{blech}, in der Lochreihe", blech=blech.name)
        return [] if v is None else [Ausnuetzung(ort, v)]


def vergleichsspannung(p: Protokoll, w: Zwischenwerte, sigma: Wert, tau: Wert,
                       f_yd: Wert, kurz: str = "") -> Vergleich:
    """Normal- und Schubspannung zusammen, gegen die Streckgrenze -- ``kurz`` hält mehrere Stellen auseinander."""
    sigma_v = w.spannung(f"sigma_v{kurz}", r"\sigma_{v,Ed}",
                         math.sqrt(sigma.groesse.si ** 2 + 3.0 * tau.groesse.si ** 2), stellen=1)
    p.formel(sigma_v, r"\sqrt{\left(@s\right)^{2} + 3 \cdot \left(@t\right)^{2}}",
             {"s": sigma, "t": tau}, titel=T("Vergleichsspannung"),
             referenz=REFERENZ_VERGLEICH, name="Vergleichsspannung im Blech")
    v = Vergleich(sigma_v, f_yd)
    v.bedingung(p, T("Vergleichsspannung gegen Streckgrenze"))
    return v


class Blechspannung(Verbindungsnachweis):
    """Das volle Blech unter N, V und M: die Vergleichsspannung."""

    THEMA = T("Spannung im Blech")
    ART = "sig"
    FELD = "blech"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        paare = [(schnitt, s) for schnitt, s in zip(b.bausteine.schnitte, wirkung.schnitte)
                 if wirkt(s)]
        if not paare:
            return OHNE
        orte = []
        for schnitt, s in paare:
            if schnitt.ort:
                p.titel(satzanfang(schnitt.ort), ebene=4)
            orte.append(Ausnuetzung(schnitt.ort, self._schnitt(e, p, w, schnitt, s)))
        ausgang = massgebend(orte, T("Im Blech, mit allen seinen Löchern.")
                             if any(schnitt.loecher for schnitt, _ in paare)
                             else T("Im vollen Querschnitt des Blechs."))
        if ausgang.ausgang.erfuellt and any(
                schnitt.knickt and s.N < -NICHTS for schnitt, s in paare):
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Unter Druck kann das Blech ausknicken – das ist hier nicht geprüft."))
        return ausgang

    @staticmethod
    def _schnitt(e: Eingaben, p: Protokoll, w: Zwischenwerte, schnitt: Blechschnitt,
                 s: Schnittkraefte) -> Vergleich:
        """Die Vergleichsspannung in einem Schnitt."""
        t = w.laenge("t", "t", schnitt.t)
        if schnitt.loecher:
            d_0, raster = schnitt.loecher
            t_ef = w.laenge("t_ef", "t_{ef}", schnitt.t * (1.0 - d_0 / raster), stellen=2)
            p.formel(t_ef, r"@t \cdot \left(1 - \frac{@d}{@a}\right)",
                     {"t": t, "d": w.laenge("d_0", "d_0", d_0), "a": w.laenge("a_L", "a_L", raster)},
                     titel=T("Ein Lochblech trägt nur zwischen den Löchern"), referenz="nach Vorgabe",
                     name="Wirksame Dicke eines Lochblechs")
            t = t_ef
        A_si, W_si = t.groesse.si * schnitt.hoehe, t.groesse.si * schnitt.hoehe ** 2 / 6.0
        h = w.laenge(schnitt.zeichen, schnitt.zeichen, schnitt.hoehe, stellen=0)
        N, V = w.kraft("N_Ed", "N_{Ed}", abs(s.N)), w.kraft("V_Ed", "V_{Ed}", abs(s.V))
        M = w.moment("M_Ed", "M_{Ed}", abs(s.M), stellen=momentstellen(s.M))
        sigma = w.spannung("sigma", r"\sigma_{Ed}", abs(s.N) / A_si + abs(s.M) / W_si, stellen=1)
        p.formel(sigma, r"\frac{@N}{@t \cdot @h} + \frac{6 \cdot @M}{@t \cdot \left(@h\right)^{2}}",
                 {"N": N, "M": M, "t": t, "h": h}, titel=T("Grösste Normalspannung im Blech"),
                 name="Normalspannung im Rechteck")
        tau = w.spannung("tau", r"\tau_{Ed}", abs(s.V) / A_si, stellen=1)
        p.formel(tau, r"\frac{@V}{@t \cdot @h}", {"V": V, "t": t, "h": h},
                 titel=T("Schubspannung im Blech, gleichmässig verteilt"),
                 name="Schubspannung im Rechteck")
        return vergleichsspannung(p, w, sigma, tau, e[f"f_yd_{schnitt.stahl}"])


class Kehlnaht(Verbindungsnachweis):
    """Zwei Kehlnähte unter N, V und M: die Kraft je Länge am äussersten Punkt."""

    THEMA = T("Kehlnaht")
    ART = "Fw"
    FELD = "kehlnaht"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        s = wirkung.naht
        if not wirkt(s):
            return OHNE
        naht = b.bausteine.naht
        if naht.laenge < kehlnaht.LAENGE_AB:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Eine Naht unter {ab:.0f} mm Länge zählt nicht ({stelle}).",
                ab=kehlnaht.LAENGE_AB * 1e3, stelle=normstelle(kehlnaht.REFERENZ_LAENGE)))
        zu_weich = kehlnaht.zu_weich(e, naht.staehle)
        if zu_weich:
            return zu_weich

        def je_laenge(name: str, symbol: str, si: float) -> Wert:
            return w.wert(name, symbol, Groesse.aus_si(si, N_PRO_MM), 0)

        l = w.laenge("l_w", "l_w", naht.laenge, stellen=0)
        N, V = w.kraft("N_Ed", "N_{Ed}", abs(s.N)), w.kraft("V_Ed", "V_{Ed}", abs(s.V))
        M = w.moment("M_Ed", "M_{Ed}", abs(s.M), stellen=momentstellen(s.M))
        q_x = je_laenge("q_x", "q_{x,Ed}", abs(s.N) / (2.0 * naht.laenge)
                        + 3.0 * abs(s.M) / naht.laenge ** 2)
        p.formel(q_x, r"\frac{@N}{2 \cdot @l} + \frac{6 \cdot @M}{2 \cdot \left(@l\right)^{2}}",
                 {"N": N, "M": M, "l": l},
                 titel=T("Je Naht am äussersten Punkt, aus N und M"),
                 name="Naht unter N und M, je Länge")
        q_z = je_laenge("q_z", "q_{z,Ed}", abs(s.V) / (2.0 * naht.laenge))
        p.formel(q_z, r"\frac{@V}{2 \cdot @l}", {"V": V, "l": l}, titel=T("Je Naht aus V"),
                 name="Naht unter V, je Länge")
        F = je_laenge("F_Ed", "F_{Ed}", math.hypot(q_x.groesse.si, q_z.groesse.si))
        p.formel(F, r"\sqrt{\left(@x\right)^{2} + \left(@z\right)^{2}}", {"x": q_x, "z": q_z},
                 titel=T("Resultierende je Länge"), referenz="SIA 263:2013, 6.3.2.1",
                 name="Resultierende in einer Kehlnaht")
        R = kehlnaht.widerstand_schreiben(p, w, a=e["a"], f_uE=e["f_uE"],
                                          f_y=kehlnaht.schwaechster(e, naht.staehle),
                                          gamma_M2=e[f"gamma_M2_{naht.staehle[0]}"])
        v = Vergleich(F, R)
        v.bedingung(p, T("Kraft je Länge gegen Widerstand der Naht"))
        return Fallausgang(ausgang=v, begruendung=T("Am äussersten Punkt der Naht."))


class Stegschub(Verbindungsnachweis):
    """
    Der Steg, auf den das Blech geschweisst ist: V fliesst beidseits des
    Blechs in ihn. Zug oder ein Moment biegen ihn quer zu seiner Ebene; dafür
    gibt die SIA 263 keine Formel.
    """

    THEMA = T("Steg am Blech")
    ART = "Vw"
    FELD = "steg"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        s, steg = wirkung.naht, b.bausteine.steg
        if not wirkt(s):
            return OHNE
        tau_y, g = e[f"tau_y_{steg.stahl}"], e[f"gamma_M1_{steg.stahl}"]
        h = w.laenge("h_p", "h_p", steg.hoehe, stellen=0)
        t = w.laenge("t_s", "t_s", steg.t)
        V = w.kraft("V_Ed", "V_{Ed}", abs(s.V))
        V_Rd = w.kraft("V_Rd", "V_{Rd}", 2.0 * steg.hoehe * steg.t * tau_y.groesse.si
                       / g.groesse.si)
        p.formel(V_Rd, r"2 \cdot @h \cdot @t \cdot \frac{@f}{@g}",
                 {"h": h, "t": t, "f": tau_y, "g": g},
                 titel=T("Schub im Steg beidseits des Blechs"), referenz=REFERENZ_SCHUB,
                 name="Schub im Steg am Blech")
        v = Vergleich(V, V_Rd)
        v.bedingung(p, T("Querkraft gegen Schubwiderstand"))
        if v.erfuellt and (abs(s.N) > NICHTS or b.biegt_den_steg):
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Zug, Druck oder ein Moment an der Naht biegen den Steg quer – dafür gibt die "
                "SIA 263 keine Formel, und das ist hier nicht geprüft."))
        return Fallausgang(ausgang=v, begruendung=T("Im Steg beidseits des Blechs."))


class Ausklinkung(Verbindungsnachweis):
    """
    Der Rest eines ausgeklinkten Trägers am Ende der Ausklinkung: V mit dem
    Moment aus dem Weg dorthin, N mit dem aus dem Versatz seines Schwerpunkts.
    Elastisch, die grösste Normalspannung mit der mittleren Schubspannung im
    Steg -- das eine am Rand, das andere in der Mitte: auf der sicheren Seite.
    """

    THEMA = T("Träger an der Ausklinkung")
    ART = "A"
    FELD = "ausklinkung"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        s, r = wirkung.naht, b.bausteine.rest
        if not wirkt(s):
            return OHNE
        f_yd = e[f"f_yd_{r.stahl}"]
        t, h = w.laenge("t_w", "t_w", r.t_w), w.laenge("h_w", "h_w", r.h_w)
        p.wert(h, titel=T("Höhe des Stegs, der übrig ist"))
        A_si = r.t_w * r.h_w + r.b * r.t_f
        z_si = (r.t_w * r.h_w ** 2 / 2.0 + r.b * r.t_f * (r.h_w + r.t_f / 2.0)) / A_si
        I_si = (r.t_w * r.h_w ** 3 / 12.0 + r.t_w * r.h_w * (z_si - r.h_w / 2.0) ** 2
                + r.b * r.t_f ** 3 / 12.0 + r.b * r.t_f * (r.h_w + r.t_f / 2.0 - z_si) ** 2)
        A = w.flaeche("A_A", "A_A", A_si)
        z_s = w.laenge("z_s", "z_s", z_si)
        W = w.wert("W_A", "W_A", Groesse.aus_si(I_si / z_si, CM3), 1)
        if r.b:
            b_f, t_f = w.laenge("b_f", "b", r.b), w.laenge("t_f", "t_f", r.t_f)
            p.formel(A, r"@t \cdot @h + @b \cdot @f", {"t": t, "h": h, "b": b_f, "f": t_f},
                     titel=T("Fläche von Steg und Flansch"), name="Fläche an der Ausklinkung")
            p.formel(z_s, r"\frac{@t \cdot \left(@h\right)^{2} / 2 + @b \cdot @f \cdot "
                          r"\left(@h + @f / 2\right)}{@A}",
                     {"t": t, "h": h, "b": b_f, "f": t_f, "A": A},
                     titel=T("Schwerpunkt, ab der Kante der Ausklinkung"),
                     name="Schwerpunkt an der Ausklinkung")
            I = w.wert("I_A", "I_A", Groesse.aus_si(I_si, CM4), 0)
            p.formel(I, r"\frac{@t \cdot \left(@h\right)^{3} + @b \cdot \left(@f\right)^{3}}{12} + "
                        r"@t \cdot @h \cdot \left(@z - \frac{@h}{2}\right)^{2} + @b \cdot @f \cdot "
                        r"\left(@h + \frac{@f}{2} - @z\right)^{2}",
                     {"t": t, "h": h, "b": b_f, "f": t_f, "z": z_s}, titel=T("Trägheitsmoment"),
                     name="Trägheitsmoment an der Ausklinkung")
            p.formel(W, r"\frac{@I}{@z}", {"I": I, "z": z_s},
                     titel=T("Widerstandsmoment an der Kante der Ausklinkung"),
                     name="Widerstandsmoment an der Ausklinkung")
        else:
            p.formel(A, r"@t \cdot @h", {"t": t, "h": h}, titel=T("Fläche des Stegs"),
                     name="Fläche eines Stegs")
            p.formel(W, r"\frac{@t \cdot \left(@h\right)^{2}}{6}", {"t": t, "h": h},
                     titel=T("Widerstandsmoment des Stegs"), name="Widerstandsmoment eines Stegs")
        N, V = w.kraft("N_Ed", "N_{Ed}", abs(s.N)), w.kraft("V_Ed", "V_{Ed}", abs(s.V))
        M_si, glieder, werte = 0.0, [], {}
        if abs(s.V) > NICHTS:
            l = w.laenge("l_M", "l_M", r.hebel, stellen=0)
            p.wert(l, titel=T("Von der Auflagerkraft bis ans Ende der Ausklinkung"))
            M_si += abs(s.V) * r.hebel
            glieder.append(r"@V \cdot @l")
            werte.update(V=V, l=l)
        if abs(s.N) > NICHTS:
            versatz = abs(r.oben - z_si)
            a = w.laenge("e_s", "e_s", versatz)
            p.wert(a, titel=T("Vom Schwerpunkt des Rests zur Achse des Trägers"))
            M_si += abs(s.N) * versatz
            glieder.append(r"@N \cdot @a")
            werte.update(N=N, a=a)
        M = w.moment("M_Ed", "M_{Ed}", M_si, stellen=momentstellen(M_si))
        p.formel(M, " + ".join(glieder), werte, titel=T("Moment am Ende der Ausklinkung"),
                 name="Moment an der Ausklinkung")
        sigma = w.spannung("sigma", r"\sigma_{Ed}", abs(s.N) / A_si + M_si * z_si / I_si, stellen=1)
        p.formel(sigma, r"\frac{@N}{@A} + \frac{@M}{@W}", {"N": N, "A": A, "M": M, "W": W},
                 titel=T("Grösste Normalspannung an der Kante der Ausklinkung"),
                 name="Normalspannung an der Ausklinkung")
        tau = w.spannung("tau", r"\tau_{Ed}", abs(s.V) / (r.t_w * r.h_w), stellen=1)
        p.formel(tau, r"\frac{@V}{@t \cdot @h}", {"V": V, "t": t, "h": h},
                 titel=T("Schubspannung im Steg, gleichmässig verteilt"),
                 name="Schubspannung im Rechteck")
        return Fallausgang(ausgang=vergleichsspannung(p, w, sigma, tau, f_yd),
                           begruendung=T("Am Ende der Ausklinkung."))


class Stirnkraft(Verbindungsnachweis):
    """
    Eine Normalkraft quer zu einer Stirnplatte oder zu den Schenkeln von
    Winkeln am tragenden Bauteil. Zug biegt sie, und die Schrauben bekommen
    Hebelkräfte dazu; an einem Steg biegt auch Druck ihn
    quer. Beides verlangt die SIA 263 zu erfassen, gibt aber keine Formel.
    Druck auf den Flansch einer Stütze geht durch Kontakt in deren Steg.
    """

    THEMA = T("Normalkraft am tragenden Bauteil")
    ART = "Ft"
    FELD = "stirnkraft"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        N = wirkung.naht.N
        if N > NICHTS:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Zug biegt, was ans tragende Bauteil geschraubt ist, und zieht an den Schrauben, "
                "mit Hebelkräften dazu – dafür gibt die SIA 263 keine Formel, und das ist hier "
                "nicht geprüft."))
        if N < -NICHTS and b.form.anschluss.am_steg:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Druck biegt den Steg des tragenden Bauteils quer – dafür gibt die SIA 263 keine "
                "Formel, und das ist hier nicht geprüft."))
        return OHNE


#: Die Nachweise eines Fahnenblechs, in der Folge ihrer Herleitung.
NACHWEISE = (Abscheren, Lochleibung, Lochriss, Blechspannung, Kehlnaht, Stegschub, Ausklinkung)
