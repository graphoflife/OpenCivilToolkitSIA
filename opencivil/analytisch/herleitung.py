"""
opencivil/analytisch/herleitung.py -- wie das Balkensystem analytisch seine Rechnung aufschreibt.

VERANTWORTUNG:
Dieselbe Herleitung wie im Balkensystem (:mod:`opencivil.stabwerk.herleitung`),
nur in Formeln: die Annahmen und die Vereinfachung, das System in
Tabellen, die Ansaetze, die Steifigkeitsmatrix ohne Einheiten, solange sie
klein genug ist, und je Lastfall und Kombination die Verschiebungen der
Knoten, die Kraefte an den Stabenden, die Lagerkraefte, die Verlaeufe, die
Extremwerte und die Gleichgewichtsprobe -- diese genau null.

WAS VOM BALKENSYSTEM KOMMT:
Was dort steht und hier gilt, steht nur dort: die Saetze ueber Gelenke und
gestrichene Drehungen, die Regeln der Verlaeufe, das Gleichungssystem und
das Lager, das sich verschiebt (:data:`~opencivil.stabwerk.art.EBENE`,
:mod:`opencivil.stabwerk.herleitung`). Neu sind die Steifigkeitsmatrix und
die Lasten mit der Laenge ℓ eines Stabs -- hier ist L die Bezugslaenge.
"""

from __future__ import annotations

import math
from typing import Callable, Dict, List, Optional, Sequence

from opencivil.algebra import NULL
from opencivil.analytisch import darstellung as ds
from opencivil.analytisch.extremwerte import (
    EXTREM, GROESSEN, GROESST, KLEINST, UEBERALL, Extreme, Extremwert, extreme_des_falls,
)
from opencivil.analytisch.modell import (
    ZEICHEN_DER_LAST, Knotenlast, Lagerverschiebung, Stablast, System,
)
from opencivil.analytisch.rechnung import Ergebnis, Fall
from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, verbunden
from opencivil.stabwerk.art import EBENE
from opencivil.stabwerk.herleitung import (
    GLEICHUNGSSYSTEM_LATEX, gelenke_text, gelenke_und_gestrichene, unbekannte_nennen,
    vorgegeben_ansatz,
)
from opencivil.stabwerk.modell import Halt

__all__ = ["LAENGSTE_FORMEL", "UNBEKANNTE_MIT_MATRIX", "schreiben"]

#: Bis zu so vielen Unbekannten steht die Steifigkeitsmatrix da -- weniger als im
#: Balkensystem: in Zeichen ist jeder Eintrag breiter als eine Zahl.
UNBEKANNTE_MIT_MATRIX = 8

#: So viele Zeichen LaTeX darf eine Formel haben, die dasteht -- eine laengere
#: liest niemand, und die Seite setzte sie lange.
LAENGSTE_FORMEL = 2000

#: Die Steifigkeitsmatrix eines Stabs der Laenge ℓ; EI_i und EA_i sind seine Vielfachen von EI und EA.
STEIFIGKEIT_LATEX = (
    r"\mathbf{k} = \begin{bmatrix}"
    r" \frac{EA_i}{\ell} & 0 & 0 & -\frac{EA_i}{\ell} & 0 & 0 \\"
    r" 0 & \frac{12EI_i}{\ell^3} & \frac{6EI_i}{\ell^2} & 0 & -\frac{12EI_i}{\ell^3}"
    r" & \frac{6EI_i}{\ell^2} \\"
    r" 0 & \frac{6EI_i}{\ell^2} & \frac{4EI_i}{\ell} & 0 & -\frac{6EI_i}{\ell^2}"
    r" & \frac{2EI_i}{\ell} \\"
    r" -\frac{EA_i}{\ell} & 0 & 0 & \frac{EA_i}{\ell} & 0 & 0 \\"
    r" 0 & -\frac{12EI_i}{\ell^3} & -\frac{6EI_i}{\ell^2} & 0 & \frac{12EI_i}{\ell^3}"
    r" & -\frac{6EI_i}{\ell^2} \\"
    r" 0 & \frac{6EI_i}{\ell^2} & \frac{2EI_i}{\ell} & 0 & -\frac{6EI_i}{\ell^2}"
    r" & \frac{4EI_i}{\ell}"
    r" \end{bmatrix}"
)

#: Die arbeitsgleichen Knotenkraefte, genau integriert.
LASTEN_LATEX = (
    r"f_i = \int_0^{\ell} N_i(x) \cdot p(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j"
    r" + \sum_j N_i'(a_j) \cdot M_j"
)

#: Ohne Einheiten: woraus die Verhaeltnisse werden.
VERHAELTNISSE_LATEX = (
    r"L = 1 \qquad EI = 1 \qquad \overline{EA} = \frac{EA\,L^{2}}{EI} \qquad"
    r" \bar{k} = \frac{k\,L^{3}}{EI} \qquad \bar{k}_{\varphi} = \frac{k_{\varphi}\,L}{EI}"
)

#: Je Groesse eines Verlaufs ihre Art und ihr Zeichen in einer Formel.
_ART = {feld: art for feld, art, _ in GROESSEN}
_ZEICHEN = {feld: zeichen for feld, _, zeichen in GROESSEN}


def schreiben(p: Protokoll, system: System, e: Ergebnis,
              extreme: Optional[Callable[[str], Dict[str, Dict[str, Extreme]]]] = None) -> None:
    """
    Die ganze Herleitung eines gerechneten Systems. ``extreme`` gibt je Fall,
    nach seinem Namen, die Extremwerte -- wer sie schon hat, rechnet sie
    nicht zweimal (:class:`~opencivil.analytisch.werk.AnalytischerBefund`).
    """
    if extreme is None:
        def extreme(name: str) -> Dict[str, Dict[str, Extreme]]:
            return extreme_des_falls(e.fall(name).verlaeufe)
    _annahmen(p, e)
    _vereinfachung(p, system)
    _knoten(p, system, e)
    _staebe(p, e)
    _lager(p, system)
    for m in e.meldungen:
        (p.warnung if m.fehler else p.hinweis)(m.text)
    if not e.gueltig or not e.faelle:
        return
    _ansaetze(p, system, e)
    _unbekannte(p, e)
    for fall in e.faelle:
        _Fall(p, system, fall, extreme(fall.name)).schreiben()


# ===========================================================================
# Annahmen und System
# ===========================================================================


def _annahmen(p: Protokoll, e: Ergebnis) -> None:
    p.annahme(T("Gleichgewicht am unverformten System (Theorie 1. Ordnung), ohne "
                "Schubverformung. Gerechnet wird genau, mit Brüchen und Wurzeln statt "
                "Kommazahlen."))
    p.annahme(T("Gerechnet wird ohne Einheiten, mit L = 1 und EI = 1. Allgemein bleiben "
                "nur Verhältnisse wie EA·L²/EI; danach bekommt jedes Ergebnis seine Einheiten "
                "zurück."))
    p.ansatz(VERHAELTNISSE_LATEX, titel=T("Ohne Einheiten"), name="Verhältnisse ohne Einheiten")
    if e.unendlich:
        # Nach Vorgabe, nicht nachgeschlagen: ein Ω fuer alle starren Staebe (TODO).
        p.annahme(T("Ein unendlich steifer Stab hat die Steifigkeit Ω, und jedes Ergebnis ist "
                    "der Grenzwert für Ω → ∞ – dasselbe Ω für jeden solchen Stab. Sind starre "
                    "Stäbe unter sich statisch unbestimmt, teilen sie die Kraft darum, als wären "
                    "sie gleich steif."))


def _vereinfachung(p: Protokoll, system: System) -> None:
    federn = (any(_feder(h) for l in system.lager for h in (l.x, l.z)),
              any(_feder(l.phi) for l in system.lager))
    lasten = {z for f in system.lastfaelle for l in f.lasten for z in _zeichen_der_last(l)}
    gleichungen = ds.bezuege(system.vereinfachung, federn=federn, lasten=sorted(lasten))
    if gleichungen:
        p.gleichung(r" \qquad ".join(gleichungen), titel=T("Vereinfacht"))


def _feder(halt: Halt) -> bool:
    return not halt.frei and not halt.fest


def _zeichen_der_last(last) -> List[str]:
    """In welchen Zeichen eine Last steht -- eine Verschiebung in keinem."""
    if isinstance(last, Stablast):
        return [ZEICHEN_DER_LAST.get(last.art, "")]
    if isinstance(last, Knotenlast):
        return [z for z, w in (("F", last.Fx), ("F", last.Fz), ("M", last.M)) if w]
    return []


def _knoten(p: Protokoll, system: System, e: Ergebnis) -> None:
    zeilen = [[k.name, Mathe(ds.laenge(k.x)), Mathe(ds.laenge(k.z))]
              for k in system.knoten if k.name in e.orte]
    if zeilen:
        p.tabelle([T("Knoten"), Mathe("x"), Mathe("z")], zeilen, titel=T("Knoten"))


def _staebe(p: Protokoll, e: Ergebnis) -> None:
    zeilen = []
    gesehen = set()
    for t in e.teilstaebe:
        stab = t.stab
        if stab.name in gesehen:
            continue
        gesehen.add(stab.name)
        laenge = sum((u.L for u in e.teilstaebe if u.stab.name == stab.name), 0)
        winkel = math.degrees(math.atan2(float(t.s), float(t.c)))
        zeilen.append([stab.name, verbunden((stab.a, stab.b), " – "), Mathe(ds.laenge(laenge)),
                       Mathe(fest(winkel, 1)), Mathe(_steifigkeit(stab.EI, "EI")),
                       Mathe(_steifigkeit(stab.EA, "EA")), gelenke_text(stab)])
    if zeilen:
        p.tabelle([T("Stab"), T("Knoten"), Mathe(r"\ell"), Mathe(r"\alpha\ [°]"), Mathe("EI"),
                   Mathe("EA"), T("Gelenk")], zeilen, titel=T("Stäbe"))


def _steifigkeit(faktor, zeichen: str) -> str:
    """``2EI``, ``EA`` -- ``∞``, wo der Faktor None ist."""
    return r"\infty" if faktor is None else ds.vielfaches(faktor, zeichen)


def _lager(p: Protokoll, system: System) -> None:
    if not system.lager:
        return
    zeilen = [[l.name, l.knoten, _halt(l.x, "k"), _halt(l.z, "k"), _halt(l.phi, "k_φ")]
              for l in system.lager]
    p.tabelle([T("Lager"), T("Knoten"), Mathe("x"), Mathe("z"), Mathe(r"\varphi")], zeilen,
              titel=T("Lager"))


def _halt(halt: Halt, feder: str):
    """Wie ein Lager haelt: fest, frei, oder eine Feder als Vielfaches von k oder k_φ."""
    if halt.fest:
        return T("fest")
    if halt.frei:
        return T("frei")
    return Mathe(ds.vielfaches(halt.feder, feder))


# ===========================================================================
# Ansaetze und Unbekannte
# ===========================================================================


def _ansaetze(p: Protokoll, system: System, e: Ergebnis) -> None:
    lasten = [l for f in system.lastfaelle for l in f.lasten]
    p.ansatz(STEIFIGKEIT_LATEX,
             titel=T("Steifigkeitsmatrix eines Stabs der Länge ℓ, in seinen Achsen"),
             name="Steifigkeitsmatrix eines Stabs der Länge ℓ")
    # Die Drehung in die Achsen des Stabs steht im Balkensystem.
    for ansatz in EBENE.saetze.stab[1:]:
        ansatz.schreiben(p)
    if any(isinstance(l, Stablast) for l in lasten):
        p.ansatz(LASTEN_LATEX, titel=EBENE.saetze.lasten, name="Arbeitsgleiche Knotenkräfte, genau")
    p.ansatz(GLEICHUNGSSYSTEM_LATEX, titel=T("Gesamtsteifigkeitsmatrix und Gleichungssystem"),
             name="Gleichungssystem der Steifigkeitsmethode")
    if any(isinstance(l, Lagerverschiebung) for l in lasten):
        vorgegeben_ansatz(p)
    gelenke_und_gestrichene(p, EBENE.saetze, e)
    for ansatz in EBENE.saetze.verlauf:
        ansatz.schreiben(p)


def _unbekannte(p: Protokoll, e: Ergebnis) -> None:
    if unbekannte_nennen(p, e.unbekannte, UNBEKANNTE_MIT_MATRIX):
        n = len(e.unbekannte)
        zeilen = [[ds.polynom(z.get(j, NULL)) for j in range(n)] for z in e.K]
        p.gleichung(r"\mathbf{K} = " + _matrix(zeilen),
                    titel=T("Gesamtsteifigkeitsmatrix ohne Einheiten"))


def _matrix(zeilen: Sequence[Sequence[str]]) -> str:
    inhalt = r" \\ ".join(" & ".join(zeile) for zeile in zeilen)
    return rf"\begin{{bmatrix}} {inhalt} \end{{bmatrix}}"


# ===========================================================================
# Je Fall
# ===========================================================================


class _Fall:
    """Was ein Fall aufschreibt -- und ob eine Formel zu lang war, um dazustehen."""

    def __init__(self, p: Protokoll, system: System, fall: Fall,
                 extreme: Dict[str, Dict[str, Extreme]]) -> None:
        self.p, self.system, self.fall, self.v = p, system, fall, system.vereinfachung
        self.extreme = extreme
        self.zu_lang = False

    def kurz(self, latex: str) -> str:
        """Die Formel -- oder ⋯, wo sie laenger ist als :data:`LAENGSTE_FORMEL`."""
        if len(latex) <= LAENGSTE_FORMEL:
            return latex
        self.zu_lang = True
        return r"\cdots"

    def formel(self, wert, art: str) -> Mathe:
        return Mathe(self.kurz(ds.formel(wert, art, self.v)))

    def schreiben(self) -> None:
        p, fall = self.p, self.fall
        p.titel(T("Kombination «{name}»", name=fall.name) if fall.kombination
                else T("Lastfall «{name}»", name=fall.name), ebene=3)
        if fall.kombination:
            k = next(k for k in self.system.kombinationen if k.name == fall.name)
            p.text(verbunden([verbunden((ds.zahl(beiwert, ds.KLARTEXT), lf), " · ")
                              for lf, beiwert in k.faktoren.items()], " + ")
                   or T("Keine Beiwerte – die Kombination ist leer."))
        if fall.vorgegeben:
            self.vorgegeben()
        self.verschiebungen()
        self.stabenden()
        self.lagerkraefte()
        self.verlaeufe()
        self.extremwerte()
        self.gleichgewicht()
        if self.zu_lang:
            p.text(T("Wo «⋯» steht, ist die Formel zu lang, um sie zu lesen. Unter "
                     "«Vereinfachen» eine Bezugsgrösse wählen."))

    def vorgegeben(self) -> None:
        zeilen = [[knoten, Mathe(ds.laenge(u)), Mathe(ds.laenge(w)), Mathe(ds.zahl(phi))]
                  for knoten, (u, w, phi) in self.fall.vorgegeben.items()]
        self.p.tabelle([T("Knoten"), Mathe("u_{s,x}"), Mathe("u_{s,z}"), Mathe(r"\varphi_s")],
                       zeilen, titel=T("Vorgegebene Verschiebungen der Lager"))

    def verschiebungen(self) -> None:
        zeilen = []
        for k in self.system.knoten:
            werte = self.fall.verschiebungen.get(k.name)
            if werte is None:
                continue
            ux, uz, phi = werte
            zeilen.append([k.name, self.formel(ux, "verschiebung"), self.formel(uz, "verschiebung"),
                           T("nicht bestimmbar") if phi is None else self.formel(phi, "verdrehung")])
        self.p.tabelle([T("Knoten"), Mathe("u_x"), Mathe("u_z"), Mathe(r"\varphi")], zeilen,
                       titel=T("Verschiebungen der Knoten"))

    def stabenden(self) -> None:
        zeilen = []
        for stab, intervalle in self.fall.verlaeufe.items():
            erstes, letztes = intervalle[0], intervalle[-1]
            for ende, i, x in (("a", erstes, erstes.x0), ("b", letztes, letztes.x1)):
                zeilen.append([stab, ende, *(self.formel(getattr(i, g)(x), _ART[g])
                                             for g in ("N", "V", "M"))])
        self.p.tabelle([T("Stab"), T("Ende"), Mathe("N"), Mathe("V"), Mathe("M")], zeilen,
                       titel=T("Schnittgrössen an den Stabenden"))

    def lagerkraefte(self) -> None:
        if not self.fall.lagerkraefte:
            return
        zeilen = [[knoten, self.formel(rx, "kraft"), self.formel(rz, "kraft"),
                   self.formel(m, "moment")]
                  for knoten, (rx, rz, m) in self.fall.lagerkraefte.items()]
        self.p.tabelle([T("Knoten"), Mathe("R_x"), Mathe("R_z"), Mathe("M")], zeilen,
                       titel=T("Lagerkräfte, auf das Tragwerk"))

    def verlaeufe(self) -> None:
        for stab, intervalle in self.fall.verlaeufe.items():
            for i in intervalle:
                zeilen = [rf"{_ZEICHEN[g]}(x) &= {self.kurz(ds.verlauf(getattr(i, g), _ART[g], self.v))}"
                          for g, _, _ in GROESSEN]
                self.p.gleichung(
                    r"\begin{aligned} " + r" \\ ".join(zeilen) + r" \end{aligned}",
                    titel=T("{stab}: {von} ≤ x ≤ {bis}", stab=stab, von=ds.laenge(i.x0, ds.KLARTEXT),
                            bis=ds.laenge(i.x1, ds.KLARTEXT)))

    def extremwerte(self) -> None:
        zeilen = []
        unklar = False
        for stab, je in self.extreme.items():
            for feld, art, zeichen in GROESSEN:
                x = je[feld]
                if x.null:
                    continue
                if x.unklar:
                    unklar = True
                    zeilen.append([stab, Mathe(zeichen), "–", "–", "–"])
                    continue
                for w in x.werte:
                    zeilen.append([stab, Mathe(zeichen), _art_text(w), self.wert(w, art),
                                   Mathe(_stellen_latex(w))])
        if zeilen:
            self.p.tabelle([T("Stab"), T("Grösse"), "", T("Wert"), Mathe("x")], zeilen,
                           titel=T("Extremwerte"))
        if unklar:
            self.p.text(T("Wo «–» steht, hängt die Stelle davon ab, wie die Zeichen zueinander "
                          "stehen, etwa F zu qL oder EA zu EI. Unter «Vereinfachen» lassen sie "
                          "sich festlegen."))

    def wert(self, w: Extremwert, art: str) -> Mathe:
        if w.genau:
            return self.formel(w.wert, art)
        return Mathe(self.kurz(rf"\approx {_kommazahl(w.faktor)}\,\cdot\,"
                               + ds.formel(w.form, art, self.v)))

    def gleichgewicht(self) -> None:
        namen = (r"\sum F_x", r"\sum F_z", r"\sum M")
        arten = ("kraft", "kraft", "moment")
        zeilen = [[Mathe(name), self.formel(last, art), self.formel(rest - last, art),
                   self.formel(rest, art)]
                  for name, art, last, rest in zip(namen, arten, self.fall.lastsumme,
                                                   self.fall.gleichgewicht)]
        self.p.tabelle(["", T("Lasten"), T("Lager"), T("Summe")], zeilen,
                       titel=T("Gleichgewichtsprobe (Moment um den Ursprung)"))


def _art_text(w: Extremwert) -> str:
    return {GROESST: T("grösst"), KLEINST: T("kleinst"), EXTREM: T("Extremwert"),
            UEBERALL: T("überall")}[w.art]


def _stellen_latex(w: Extremwert) -> str:
    if not w.stellen:
        return "–"
    return r",\ ".join(ds.laenge(s.x) if s.genau else rf"\approx {_kommazahl(s.naeherung)}\,L"
                       for s in w.stellen)


def _kommazahl(x: float) -> str:
    """Vier gueltige Ziffern -- fuer eine Stelle oder einen Wert, der nur genaehert ist."""
    return f"{x:.4g}"
