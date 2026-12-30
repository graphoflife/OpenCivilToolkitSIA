"""
opencivil/verbindungen/nachweise_stahlknoten.py -- die Nachweise einer Stütze an einem Knoten (SIA 263:2013).

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen (:mod:`.stuetzenknoten`):

- die Stütze gleich über und unter jedem Anschluss unter N und M (5.1.6, 5.2.6);
- der Schub in ihrem Steg, auch in den Schubfeldern (5.1.4, 6.6.3);
- der Steg, wo von vorn und hinten etwas an ihm sitzt (6.2.4, 5.1.4).

N UND M:
In den Klassen 1 und 2 plastisch: biegt sich die Stütze nur um die starke Achse
und ist V klein, mit (45), sonst linear mit (44). In Klasse 3 linear mit den
elastischen Widerständen. Eine Querkraft über der Hälfte von V_Rd mindert das
Moment mit (43).

NACH VORGABE, NICHT NACHGESCHLAGEN:
In Klasse 3 mindert die Querkraft im selben Verhältnis wie plastisch. Um die
schwache Achse nimmt V_y den Flanschen den Anteil (V_y/V_y,Rd)². Zwei Kräfte am
selben Stück Steg zählen zusammen, auch wo sie verschieden gerichtet sind.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import Any, List, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import CM3, Groesse, fest, groesstes, kleinstes
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.nachweis.qa_stahl_werte import klassen, querschnittsklasse
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.mittel import schraube
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, REFERENZ_GLEICHGEWICHT, REFERENZ_SCHUB, Ausnuetzung, Lochriss, Verbindungsnachweis, massgebend,
)
from opencivil.verbindungen.nachweise_knoten import REFERENZ_SCHUBFELD
from opencivil.verbindungen.stuetzenknoten import (
    Ausgenuetzt, Knotenbausteine, Knotenwirkung, Schnitt, Stegpaar, Stuetze,
)

REFERENZ_NORMALKRAFT = "SIA 263:2013, 5.1.2.1, (38)"
REFERENZ_BIEGUNG = "SIA 263:2013, 5.1.3"
REFERENZ_ELASTISCH = "SIA 263:2013, 5.2.3, (52)"
REFERENZ_V_M = "SIA 263:2013, 5.1.5.2, (43)"
REFERENZ_N_M = "SIA 263:2013, 5.1.6.2, (45)"
REFERENZ_LINEAR = "SIA 263:2013, 5.1.6.1, (44)"
REFERENZ_LINEAR_ELASTISCH = "SIA 263:2013, 5.2.6, (54)"


def ort(s: Schnitt) -> str:
    """Wo ein Schnitt liegt, etwa «z = 145 mm, gleich darunter»."""
    z = s.z * 1e3
    if s.feld is not None:
        return T("z = {z:.0f} mm, im Schubfeld", z=z)
    return T("z = {z:.0f} mm, gleich darunter", z=z) if s.darunter else T("z = {z:.0f} mm, gleich darüber", z=z)


def verlauf_schreiben(p: Protokoll, wirkung: Knotenwirkung) -> None:
    """Was in der Stütze von oben nach unten wirkt."""
    quer = any(s.V_y or s.M_z for s in wirkung.schnitte)
    p.tabelle(kopf=[T("Anschluss"), Mathe(r"z\ [\mathrm{mm}]"), Mathe(r"H\ [\mathrm{kN}]"),
                    Mathe(r"F\ [\mathrm{kN}]"), Mathe(r"s \cdot F + C\ [\mathrm{kNm}]")],
              zeilen=[[T("{name}, am Steg", name=name) if a.quer else name, Mathe(fest(a.z * 1e3, 0)),
                       *(Mathe(fest(x / 1e3, 1)) for x in (a.H, a.F, a.s * a.F + a.C))]
                      for name, a in wirkung.angriffe],
              titel=T("Was die Anschlüsse in die Stütze bringen: H waagrecht, F lotrecht nach oben, dazu das Moment um "
                      "ihre Achse"), ausrichtung="lrrrr")
    p.ansatz(r"N_u = N_o + \sum F_i \qquad V_u = V_o + \sum H_i \qquad "
             r"M_u = M_o + \sum \left(s_i \cdot F_i + C_i\right) - V \cdot \Delta z",
             titel=T("Gleichgewicht von oben nach unten: F_i lotrecht nach oben, H_i waagrecht nach rechts, s_i ab "
                     "der Achse der Stütze"),
             referenz=REFERENZ_GLEICHGEWICHT, name="Gleichgewicht an einem Stahlknoten")
    kopf: List[Zelle] = [T("Ort"), Mathe(r"N\ [\mathrm{kN}]"), Mathe(r"V\ [\mathrm{kN}]"), Mathe(r"M\ [\mathrm{kNm}]")]
    if quer:
        kopf += [Mathe(r"V_y\ [\mathrm{kN}]"), Mathe(r"M_z\ [\mathrm{kNm}]")]
    zeilen = []
    for s in wirkung.schnitte:
        zahlen = [s.N, s.V, s.M, *((s.V_y, s.M_z) if quer else ())]
        zeilen.append([ort(s), *(Mathe(fest(x / 1e3, 1)) for x in zahlen)])
    p.tabelle(kopf=kopf, zeilen=zeilen, titel=T("Die Stütze von oben nach unten"),
              ausrichtung="l" + "r" * (len(kopf) - 1))


class Stuetzennachweis(Verbindungsnachweis):
    """Ein Nachweis an der Stütze eines Knotens."""

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        return self.am_knoten(e, p, w, b.bausteine, wirkung)

    def am_knoten(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine,
                  s: Knotenwirkung) -> Fallausgang:
        raise NotImplementedError


class Knotenstuetze(Stuetzennachweis):
    """Die Stütze gleich über und unter jedem Anschluss unter N und M."""

    THEMA = T("Stütze am Knoten")
    ART = "M-N"
    FELD = "knotenstuetze"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        if not any(abs(x) > NICHTS for c in s.ausserhalb for x in (c.N, c.M, c.M_z)):
            return OHNE
        verlauf_schreiben(p, s)
        stellen = [k.stuetze.ausgenuetzt(c) for c in s.ausserhalb]
        schlank = next((a for a in stellen if a.klasse == 4), None)
        a = schlank or groesstes(stellen, lambda a: a.eta)
        wo = ort(a.schnitt)
        p.text(T("Massgebend ist der Schnitt {ort}.", ort=wo))
        _, wer = klassen(p, a.fall.zustaende, a.fall.freie, T("Bleche der Stütze"))
        querschnittsklasse(p, w.zahl("klasse", r"\mathrm{QK}", float(a.klasse), stellen=0), wer)
        if schlank:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Stütze ist hier Klasse 4: ihr Blech beult, bevor es fliesst. Das rechnet die App "
                "«Querschnittsanalyse», dieser Nachweis nicht."))
        v = self._vergleich(p, w, e, k.stuetze, a)
        v.bedingung(p, T("Einwirkung gegen Widerstand der Stütze"))
        return Fallausgang(ausgang=v, begruendung=T("Massgebend: {ort}.", ort=wo))

    def _vergleich(self, p: Protokoll, w: Zwischenwerte, e: Eingaben, st: Stuetze, a: Ausgenuetzt) -> Vergleich:
        s, f, plastisch = a.schnitt, e["f_yd_tragend"], a.klasse <= 2
        N_Ed = w.kraft("N_Ed", "N_{Ed}", abs(s.N))
        N_Rd = w.kraft("N_Rd", "N_{Rd}", a.N_Rd)
        if abs(s.N) > NICHTS:
            p.formel(N_Rd, r"@A \cdot @f", {"A": w.flaeche("A", "A", st.A), "f": f}, titel=T("Normalkraftwiderstand"),
                     referenz=REFERENZ_NORMALKRAFT, name="Normalkraftwiderstand einer Stütze am Knoten")
        if abs(s.M) <= NICHTS and abs(s.M_z) <= NICHTS:
            return Vergleich(N_Ed, N_Rd)

        paare: List[Tuple[Wert, Wert]] = [(N_Ed, N_Rd)] if abs(s.N) > NICHTS else []
        for achse, M_si, M_Rd_si, M_V in (("y", s.M, a.M_Rd, a.M_V), ("z", s.M_z, a.M_z_Rd, a.M_z_V)):
            if abs(M_si) <= NICHTS:
                continue
            index = "pl" if plastisch else "el"
            W = w.wert(f"W_{achse}", f"W_{{{index},{achse}}}", Groesse.aus_si(M_Rd_si / f.groesse.si, CM3), 0)
            R = w.moment(f"M_{achse}_Rd", f"M_{{{achse},Rd}}", M_Rd_si)
            p.formel(R, r"@W \cdot @f", {"W": W, "f": f}, titel=(
                T("Biegewiderstand um die starke Achse") if achse == "y" else
                T("Biegewiderstand um die schwache Achse")),
                     referenz=REFERENZ_BIEGUNG if plastisch else REFERENZ_ELASTISCH,
                     name="Biegewiderstand einer Stütze am Knoten")
            if M_V < M_Rd_si:
                R = self._neben_querkraft(p, w, e, st, a, achse, R, M_V)
            paare.append((w.moment(f"M_{achse}_Ed", f"M_{{{achse},Ed}}", abs(M_si)), R))
        if a.M_N is not None:
            return self._mit_normalkraft(p, w, st, a, paare)
        if len(paare) == 1:
            return Vergleich(*paare[0])
        eta = w.zahl("eta", r"\eta", a.eta)
        p.formel(eta, " + ".join(rf"\frac{{@E{i}}}{{@R{i}}}" for i in range(len(paare))),
                 {f"{z}{i}": x for i, paar in enumerate(paare) for z, x in zip("ER", paar)},
                 titel=T("N und M zusammen, linear"),
                 referenz=REFERENZ_LINEAR if plastisch else REFERENZ_LINEAR_ELASTISCH,
                 name="Normalkraft und Biegung einer Stütze am Knoten, linear")
        return Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))

    @staticmethod
    def _neben_querkraft(p: Protokoll, w: Zwischenwerte, e: Eingaben, st: Stuetze, a: Ausgenuetzt, achse: str,
                         R: Wert, M_V: float) -> Wert:
        """Was eine grosse Querkraft vom Biegewiderstand lässt."""
        s = a.schnitt
        V, V_Rd, zeichen = (s.V, st.V_Rd, "V") if achse == "y" else (s.V_y, st.V_y_Rd, "V_y")
        klein = {"y": "V", "z": "V_y"}[achse]
        werte = {"V": w.kraft(f"{klein}_Ed", "V_{Ed}" if achse == "y" else "V_{y,Ed}", abs(V)),
                 "Q": w.kraft(f"{klein}_Rd", "V_{Rd}" if achse == "y" else "V_{y,Rd}", V_Rd)}
        neu = w.moment(f"M_{achse}_V", f"M_{{{achse},V,Rd}}", M_V)
        if achse == "z":
            p.formel(neu, r"@R \cdot \left(1 - \left(\frac{@V}{@Q}\right)^{2}\right)", {"R": R, **werte},
                     titel=T("Neben der Querkraft in den Flanschen"), referenz="nach Vorgabe",
                     name="Biegewiderstand um die schwache Achse neben einer Querkraft")
            return neu
        steg, flansche = (w.moment("M_steg", "M_{w}", st.M_steg()), w.moment("M_flansche", "M_{f}", st.M_flansche()))
        teil = {"f": flansche, "w": steg, **werte}
        if a.klasse <= 2:
            p.formel(neu, r"@f + @w \cdot \left(1 - \left(\frac{@V}{@Q}\right)^{2}\right)", teil,
                     titel=T("Neben der Querkraft: die Flansche ganz, der Steg nur zum Teil"), referenz=REFERENZ_V_M,
                     name="Biegewiderstand neben einer grossen Querkraft")
        else:
            p.formel(neu, r"@R \cdot \frac{@f + @w \cdot \left(1 - \left(\frac{@V}{@Q}\right)^{2}\right)}{@f + @w}",
                     {"R": R, **teil}, titel=T("Neben der Querkraft, im selben Verhältnis wie plastisch"),
                     referenz="nach Vorgabe", name="Elastischer Biegewiderstand neben einer grossen Querkraft")
        return neu

    @staticmethod
    def _mit_normalkraft(p: Protokoll, w: Zwischenwerte, st: Stuetze, a: Ausgenuetzt,
                         paare: Sequence[Tuple[Wert, Wert]]) -> Vergleich:
        """(45): was N vom Biegewiderstand um die starke Achse lässt."""
        M_Ed, M_Rd = paare[-1]
        if len(paare) == 1:
            return Vergleich(M_Ed, M_Rd)
        N_Ed, N_Rd = paare[0]
        if a.n >= 1.0:
            return Vergleich(N_Ed, N_Rd)
        n = w.zahl("n", "n", a.n)
        p.formel(n, r"\frac{@N}{@R}", {"N": N_Ed, "R": N_Rd}, titel=T("Ausnützung durch N allein"),
                 referenz=REFERENZ_N_M, name="Bezogene Normalkraft einer Stütze am Knoten")
        xi = w.zahl("xi", r"\xi", st.xi)
        p.formel(xi, r"\frac{1}{1 - 0.5 \cdot @a}", {"a": w.zahl("a", "a", st.a)},
                 titel=T("Beiwert aus a, dem Anteil des Stegs an der Fläche"), referenz=REFERENZ_N_M,
                 name="Beiwert für Biegung mit Normalkraft")
        M_N = w.moment("M_N_Rd", "M_{y,N,Rd}", a.M_N)
        p.formel(M_N, r"\min\left[@M \cdot @x \cdot \left(1 - @n\right);\ @M\right]", {"M": M_Rd, "x": xi, "n": n},
                 titel=T("Biegewiderstand neben N"), referenz=REFERENZ_N_M,
                 name="Biegewiderstand einer Stütze neben einer Normalkraft")
        return Vergleich(M_Ed, M_N)


class Stuetzenschub(Stuetzennachweis):
    """Der Schub in der Stütze, an jeder Höhe des Knotens."""

    THEMA = T("Schub in der Stütze")
    ART = "V"
    FELD = "stuetzenschub"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        st = k.stuetze
        laengs = groesstes(s.schnitte, lambda c: abs(c.V) / st.schub(c))
        quer = groesstes(s.schnitte, lambda c: abs(c.V_y))
        im_steg = abs(laengs.V) / st.schub(laengs) >= abs(quer.V_y) / st.V_y_Rd
        c = laengs if im_steg else quer
        if abs(c.V if im_steg else c.V_y) <= NICHTS:
            return OHNE
        verlauf_schreiben(p, s)
        p.text(T("Massgebend ist der Schnitt {ort}.", ort=ort(c)))
        if im_steg:
            V, R = w.kraft("V_Ed", "V_{Ed}", abs(c.V)), w.kraft("V_S", "V_{S,Rd}", st.V_Rd)
            if c.feld is not None and c.feld.V_bleche:
                steg, R = R, w.kraft("V_Rd", "V_{Rd}", st.schub(c))
                p.formel(R, r"@V + @D", {"V": steg, "D": w.kraft("dV", r"\Delta V_{st,Rd}", c.feld.V_bleche)},
                         titel=T("Der Steg mit den Stegblechen im Schubfeld"), referenz=REFERENZ_SCHUBFELD,
                         name="Schubfeld eines Knotens mit Stegblechen")
            else:
                p.wert(R, titel=T("Was der Steg der Stütze auf Schub trägt"), referenz=REFERENZ_SCHUB)
        else:
            V, R = w.kraft("V_y_Ed", "V_{y,Ed}", abs(c.V_y)), w.kraft("V_y_Rd", "V_{y,Rd}", st.V_y_Rd)
            p.wert(R, titel=T("Was die Flansche der Stütze auf Schub tragen"), referenz=REFERENZ_SCHUB)
        v = Vergleich(V, R)
        v.bedingung(p, T("Schub gegen Schubwiderstand"))
        return Fallausgang(ausgang=v, begruendung=T("Massgebend: {ort}.", ort=ort(c)))


class Stegbeidseits(Stuetzennachweis):
    """Der Steg, an dem vorn und hinten auf derselben Höhe etwas sitzt: er bekommt beides."""

    THEMA = T("Steg von beiden Seiten")
    ART = "2V"
    FELD = "stegbeidseits"

    def am_knoten(self, e, p, w, k, s) -> Fallausgang:
        orte = []
        for i, (paar, kraefte) in enumerate(zip(k.paare, s.paare), start=1):
            if all(any(abs(x) > NICHTS for x in c) for c in kraefte):
                name = T("{einer} und {anderer}", einer=paar.namen[0], anderer=paar.namen[1])
                if not (paar.schrauben or paar.hoehe):
                    return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                        "«{einer}» und «{anderer}» sitzen am selben Stück Steg, aber nicht mit denselben Schrauben. "
                        "Was der Steg dann von beiden Seiten trägt, ist nicht geprüft.", einer=paar.namen[0],
                        anderer=paar.namen[1]))
                schreiben = self._gelocht if paar.schrauben else self._geschweisst
                orte.append(Ausnuetzung(name, schreiben(e, p, w, paar, kraefte, name, i)))
        return massgebend(orte) if orte else OHNE

    @staticmethod
    def _gelocht(e: Eingaben, p: Protokoll, w: Zwischenwerte, paar: Stegpaar,
                 kraefte: Tuple[Schnittkraefte, Schnittkraefte], name: str, i: int) -> Vergleich:
        """Dieselben Schrauben drücken von beiden Seiten auf dieselbe Lochwand."""
        groesste = [r.bild.groesste(c) for r, c in zip(paar.schrauben, kraefte)]
        F = w.kraft(f"F_{i}", f"F_{{{i},Ed}}", sum(g.F for g in groesste), stellen=2)
        p.formel(F, r"@a + @b", {z: w.kraft(f"F_{i}{z}", f"F_{{{i},{z}}}", g.F, stellen=2)
                                 for z, g in zip("ab", groesste)},
                 titel=T("{name}: was eine Schraube von beiden Seiten auf den Steg drückt", name=name),
                 referenz="nach Vorgabe", name="Lochleibungskraft von beiden Seiten")
        r = paar.schrauben[0]
        R = schraube.lochleibung_schreiben(
            p, w, index=f"{i}", s=r.schraube, t=w.laenge("t_w", "t_w", paar.t), f_u=e["f_u_tragend"],
            gamma_M2=e["gamma_M2_tragend"], e=None, abstand=r.bild.p_1 if r.bild.reihen > 1 else None,
            titel=T("Lochleibung im Steg der Stütze"))
        druck = Vergleich(F, R)
        V = w.kraft(f"V_{i}", f"V_{{{i},Ed}}", sum(abs(c.V) for c in kraefte))
        p.formel(V, r"@a + @b", {z: w.kraft(f"V_{i}{z}", f"V_{{{i},{z}}}", abs(c.V)) for z, c in zip("ab", kraefte)},
                 titel=T("{name}: was der Steg von beiden Seiten bekommt", name=name), referenz="nach Vorgabe",
                 name="Querkraft im Steg von beiden Seiten")
        riss = Vergleich(V, kleinstes((Lochriss.riss(e, p, w, r.schraube, r.steg, x) for x in r.steg.risse if x.quer),
                                      lambda x: x.groesse.si))
        return kleinstes((druck, riss), lambda v: v.grad)

    @staticmethod
    def _geschweisst(e: Eingaben, p: Protokoll, w: Zwischenwerte, paar: Stegpaar,
                     kraefte: Tuple[Schnittkraefte, Schnittkraefte], name: str, i: int) -> Vergleich:
        """Zwei Bleche, das eine vorn, das andere hinten: der Steg daneben bekommt beide Querkräfte."""
        V = w.kraft(f"V_{i}", f"V_{{{i},Ed}}", sum(abs(c.V) for c in kraefte))
        p.formel(V, r"@a + @b", {z: w.kraft(f"V_{i}{z}", f"V_{{{i},{z}}}", abs(c.V)) for z, c in zip("ab", kraefte)},
                 titel=T("{name}: was der Steg von beiden Seiten bekommt", name=name), referenz="nach Vorgabe",
                 name="Querkraft im Steg von beiden Seiten")
        tau, g = e["tau_y_tragend"], e["gamma_M1_tragend"]
        R = w.kraft(f"V_{i}_Rd", f"V_{{{i},Rd}}", 2.0 * paar.hoehe * paar.t * tau.groesse.si / g.groesse.si)
        p.formel(R, r"2 \cdot @h \cdot @t \cdot \frac{@f}{@g}",
                 {"h": w.laenge(f"h_{i}", f"h_{{{i}}}", paar.hoehe, stellen=0), "t": w.laenge("t_w", "t_w", paar.t),
                  "f": tau, "g": g},
                 titel=T("Schub im Steg links und rechts neben dem kürzeren Blech"), referenz=REFERENZ_SCHUB,
                 name="Schub im Steg zwischen zwei Blechen")
        return Vergleich(V, R)


#: In der Folge ihrer Herleitung.
NACHWEISE: Tuple[Any, ...] = (Knotenstuetze, Stuetzenschub, Stegbeidseits)
