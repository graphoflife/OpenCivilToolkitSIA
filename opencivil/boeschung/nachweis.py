"""
opencivil/boeschung/nachweis.py -- der Nachweis des Geländebruchs, je Gleitkreis und Suchraster.

VERANTWORTUNG:
Je Gleitkreis von Hand und je Suchraster der Nachweis im Grenzzustand Typ 3
nach SIA 267:2013, 5.2.1 und 5.4.4.1, Gl. (19) (:class:`Gelaendebruch`). Er
liest den Befund der Böschung (:class:`~opencivil.boeschung.werk.Boeschungsbefund`)
und schreibt je Kreis seine Lamellen als Tabelle, wie F gefunden ist, und
das Urteil -- beim Raster zuerst, was es rechnete und wie die Suche den
Kreis fand. In der Zusammenfassung steht der ungünstigste Fall; ein Kreis,
der keinen Gleitkörper schneidet, und ein Raster, in dem keiner zählt,
urteilen nicht -- ihre Meldung steht rot an ihnen --, ausser keiner urteilt.

E_d UND R_d:
E_d ist die Summe der Scherkräfte, die den Gleitkörper längs der
Gleitfläche treiben: sein Gewicht, ohne Faktor wie die Raumlast nach
Tabelle 1, und das Wasser an seinen Enden. R_d ist die Summe der
Scherwiderstände längs der Gleitfläche mit den Bemessungswerten der
Festigkeit, geteilt durch γ_R (5.3.5.1, Gl. (11)) -- bei Bishop mit dem F,
bei dem der Körper im Gleichgewicht ist. So ist R_d / E_d = F(X_d) / γ_R:
der Faktor, durch den sich die Bemessungswerte der Festigkeit noch teilen
liessen, über γ_R. ΔR_d, was Wand und Anker tragen, gibt es noch nicht.

EINHEITEN:
Kräfte in kN je m Böschung, Orte in m, Drücke in kPa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING, Dict, List, Optional, Sequence

from opencivil.boeschung.lamellen import Gleitkoerper
from opencivil.boeschung.suche import FEIN, beschreibung, gruende
from opencivil.boeschung.verfahren import (
    M_ALPHA_MIN, REFERENZ_GL_19, Kreisverfahren, Sicherheit, begrenzte, ohne_reibung,
)
from opencivil.boeschung.werk import Suchergebnis, am_rand, schnittrand
from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN_PRO_M, Groesse
from opencivil.core.latex import Mathe, Zelle, als_text, fest
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Fallbefund, Teilnachweis, Vergleich, grad_def,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.wert import WertDef, kennung_aus

if TYPE_CHECKING:
    from opencivil.boeschung.werk import Boeschungsbefund, Boeschungsobjekt, Kreisergebnis

#: Wie die Suche weitergeht, in eigenen Worten -- nach Vorgabe, nicht nachgeschlagen.
SUCHE = (f"Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Kreise, deren "
         f"ungünstigster immer wieder durch einen besseren ersetzt wird, bis sie weniger als "
         f"{FEIN * 1e3:.0f} mm auseinander liegen; danach noch einmal vom besten aus, halb so "
         f"weit – nach Vorgabe, nicht nachgeschlagen. So ändern sich Mittelpunkt und Radius "
         f"gemeinsam.")

#: Wo die Formeln der Verfahren stehen.
KAP_FELLENIUS = "Buch, Kap. 9.1.3"
KAP_BISHOP = "Buch, Kap. 9.1.5"


@dataclass(kw_only=True)
class Kreisausgang(Fallausgang):
    """Wie ein Gleitkreis ausging -- und welcher."""

    kreis: str


class Gelaendebruch(Teilnachweis):
    """Siehe Dateikopf."""

    LANGNAME = "Geländebruch"
    ART = "GB"
    FELD = "gelaendebruch"
    TEILE_EINER_FRAGE = True

    def __init__(self, objekt: "Boeschungsobjekt", faelle: Sequence[str]) -> None:
        """``faelle``: die Namen der Gleitkreise von Hand und der Suchraster."""
        if not faelle:
            raise ValueError("Der Geländebruch braucht mindestens einen Gleitkreis oder ein Raster.")
        self.objekt = objekt
        self.faelle = list(faelle)
        basis = f"{objekt.id}.nachweis.{self.FELD}"
        self.d_ausnutzung: Dict[str, WertDef] = {
            name: grad_def(f"{basis}.{kennung_aus(name)}.erfuellungsgrad",
                           rf"\alpha_{{eff,GB,{als_text(name)}}}",
                           f"Erfüllungsgrad Geländebruch – {name}", REFERENZ_GL_19)
            for name in self.faelle}
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         befunde=[Befundbezug("boeschung", objekt.rechnung.id)],
                         titel=f"{self.LANGNAME} – {objekt.name}", abschnitt=objekt.abschnitt())

    def teilname(self, teil: str) -> str:
        return teil

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        befund: Boeschungsbefund = e.befund("boeschung")
        p.titel(self.LANGNAME)
        if not befund.bereit:
            erste = next(m for m in befund.meldungen if m.haelt_an)
            grund = f"Die Böschung rechnet nicht: {erste.text}"
            p.hinweis(grund)
            return self.je_teil(p, self.faelle,
                                lambda n: Kreisausgang(kreis=n, begruendung=grund),
                                befund=Fallbefund())
        self.ansatz(p, befund)
        # Ein Kreis ohne Gleitkörper und ein Raster, in dem keiner zählt,
        # urteilen nicht -- ausser keiner urteilt: dann sagt die
        # Zusammenfassung, warum.
        alle = not any(befund.fall(n).zaehlt for n in self.faelle)

        def ein_fall(name: str) -> Optional[Kreisausgang]:
            fall = befund.fall(name)
            erg = (self.raster(p, befund, fall) if isinstance(fall, Suchergebnis)
                   else self.kreis(p, befund, fall))
            return erg if alle or fall.zaehlt else None

        return self.je_teil(p, self.faelle, ein_fall, befund=Fallbefund())

    def ansatz(self, p: Protokoll, befund: "Boeschungsbefund") -> None:
        """Was für jeden Kreis gilt, einmal vor ihnen."""
        p.erklaerung(
            "Der Gleitkörper dreht sich auf seinem Kreis um den Mittelpunkt. Er hält, solange "
            "die Scherkräfte, die ihn längs der Gleitfläche treiben, nicht grösser sind als der "
            "Scherwiderstand dort. F sagt, durch wie viel sich die Festigkeit noch teilen "
            "liesse, bis er rutscht; mit den Bemessungswerten der Festigkeit ist R_d = "
            "F · E_d / γ_R, der Erfüllungsgrad also F / γ_R.")
        p.ansatz(r"E_d \le R_d + \Delta R_d", titel="Bemessungskriterium des Grenzzustands Typ 3",
                 referenz=REFERENZ_GL_19, name="Geländebruch, Grenzzustand Typ 3")
        p.ansatz(r"E = \sum (G + V) \cdot \sin\alpha + \sum H \cdot \frac{a}{R}",
                 titel="Was den Gleitkörper längs der Gleitfläche treibt",
                 referenz=KAP_FELLENIUS, name="Treibende Kräfte eines Gleitkreises")
        if befund.verfahren is Kreisverfahren.BISHOP:
            p.ansatz(r"F = \frac{1}{E} \sum \frac{c \cdot \Delta x + (G + V - u \cdot \Delta x) "
                     r"\cdot \tan\varphi}{m_{\alpha}} \qquad m_{\alpha} = \cos\alpha \cdot "
                     r"\left(1 + \frac{\tan\varphi \cdot \tan\alpha}{F}\right)",
                     titel="Vereinfachtes Verfahren nach Bishop", referenz=KAP_BISHOP,
                     name="Sicherheit eines Gleitkreises nach Bishop")
        else:
            p.ansatz(r"F = \frac{1}{E} \sum \left[c \cdot \Delta l + \left((G + V) \cdot "
                     r"\cos\alpha - u \cdot \Delta l\right) \cdot \tan\varphi\right] \qquad "
                     r"\Delta l = \frac{\Delta x}{\cos\alpha}",
                     titel="Schwedische Methode nach Fellenius", referenz=KAP_FELLENIUS,
                     name="Sicherheit eines Gleitkreises nach Fellenius")
        p.text("c und tan φ sind die Bemessungswerte der Schicht an der Sohle der Lamelle: "
               "drainiert c'_k / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, "
               "dort ohne Porenwasserdruck. Ohne Wand und Anker ist ΔR_d = 0.")

    def kreis(self, p: Protokoll, befund: "Boeschungsbefund", k: "Kreisergebnis") -> Kreisausgang:
        """Ein Gleitkreis von Hand gerechnet und aufgeschrieben."""
        p.titel(f"{self.LANGNAME} – {k.kreis.name}", ebene=3)
        return self._gleitkreis(p, befund, k)

    def raster(self, p: Protokoll, befund: "Boeschungsbefund", s: Suchergebnis) -> Kreisausgang:
        """
        Ein Suchraster: was es rechnete, sein ungünstigster Kreis, wie die
        Suche weiterging -- dann der Kreis, den sie fand, wie einer von Hand.
        """
        name, suche = s.raster.name, s.suche
        p.titel(f"{self.LANGNAME} – {name}", ebene=3)
        if not suche.mittelpunkte:
            p.hinweis(s.grund)
            return Kreisausgang(kreis=name, begruendung=s.grund)
        nicht = gruende(suche)
        p.text(f"Suchraster {name}: {beschreibung(s.raster)}. Es zählen {suche.zaehlen}"
               + (f"; {', '.join(nicht)}." if nicht else "."))
        if s.grund:
            p.hinweis(s.grund)
            return Kreisausgang(kreis=name, begruendung=s.grund)
        (xm, ym), r = suche.bester.mitte, suche.bester.r
        p.text(f"Im Raster am ungünstigsten: Mittelpunkt bei x = {_m(xm)} m, y = {_m(ym)} m, "
               f"Radius R = {r:.2f} m, F = {_f(suche.F_raster)}.")
        if suche.am_rand:
            p.hinweis(am_rand(suche))
        if suche.gerechnet:
            p.text(f"{SUCHE} Sie rechnete {suche.gerechnet} Kreise und fand F = {_f(suche.F)}.")
        elif not s.raster.suchen:
            p.text("Ohne Suche: es gilt der ungünstigste Kreis des Rasters.")
        if s.schnittrand:
            p.hinweis(schnittrand(s))
        return self._gleitkreis(p, befund, s.kreis)

    def _gleitkreis(self, p: Protokoll, befund: "Boeschungsbefund",
                    k: "Kreisergebnis") -> Kreisausgang:
        """Ein Gleitkreis gerechnet und aufgeschrieben: Mittelpunkt, Lamellen, Urteil."""
        name = k.kreis.name
        (xm, ym), r = k.kreis.mitte, k.kreis.r
        p.text(f"Mittelpunkt bei x = {_m(xm)} m, y = {_m(ym)} m, Radius R = {r:.2f} m.")
        if k.koerper is None:
            grund = f"Der Gleitkreis {name} {k.grund}."
            p.hinweis(grund)
            return Kreisausgang(kreis=name, begruendung=grund)
        koerper, s = k.koerper, k.bemessung
        wohin = "links" if koerper.richtung < 0 else "rechts"
        p.text(f"Der Gleitkörper reicht von x = {_m(koerper.ein[0])} bis {_m(koerper.aus[0])} m "
               f"und rutscht nach {wohin}; {len(koerper.lamellen)} Lamellen.")
        for w in koerper.wasserdruecke:
            ende = "linken" if w.x == koerper.ein[0] else "rechten"
            p.text(f"Am {ende} Ende steht Wasser über dem Gelände und drückt waagrecht mit "
                   f"H = {w.H:.1f} kN/m, angreifend auf y = {_m(w.y)} m, Hebelarm um den "
                   f"Mittelpunkt a = {_m(w.a)} m.")
        kopf, zeilen = lamellentabelle(koerper, s)
        p.tabelle(kopf, zeilen, titel=f"Lamellen von {name}, {s.verfahren.beschriftung}")
        _grenzen(p, s)
        if not s.treibt:
            p.text(OHNE_EINWIRKUNG)
            return Kreisausgang(kreis=name, ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        zw = Zwischenwerte(f"{self.id}.{kennung_aus(name)}")
        E = zw.wert("E_d", "E_d", Groesse(s.E, KN_PRO_M), 1, "Treibende Scherkräfte")
        R = zw.wert("R", r"\sum R_i", Groesse(s.R, KN_PRO_M), 1, "Scherwiderstand der Lamellen")
        g_R = zw.wert("gamma_R", r"\gamma_R", Groesse(befund.gamma_R, EINHEITSLOS), 2,
                      "Widerstandsbeiwert")
        R_d = zw.wert("R_d", "R_d", Groesse(s.R / befund.gamma_R, KN_PRO_M), 1,
                      "Scherwiderstand, Bemessungswert")
        p.wert(E, titel="Treibende Scherkräfte, Summe der Spalte (G + V) · sin α"
                        + (", dazu H · a / R des Wassers an den Enden"
                           if koerper.wasserdruecke else ""))
        p.formel(R_d, r"\frac{@R}{@gamma_R}", {"R": R, "gamma_R": g_R},
                 titel="Scherwiderstand längs der Gleitfläche, Summe der Spalte R_i durch γ_R",
                 referenz="SIA 267:2013, 5.3.5.1, Gl. (11)", name="Scherwiderstand eines Gleitkreises")
        v = Vergleich(E, R_d)
        v.bedingung(p, "Einwirkung gegen Widerstand")
        v.zeile(p, self.d_ausnutzung[name])
        p.text(_auskunft(k))
        return Kreisausgang(kreis=name, ausgang=v, begruendung=(
            f"R_d = {R_d.formatiert()} kN/m {'≥' if v.erfuellt else '<'} E_d = "
            f"{E.formatiert()} kN/m, {s.verfahren.beschriftung} mit F = {s.F:.2f}."))


def lamellentabelle(k: Gleitkoerper, s: Sicherheit) -> tuple:
    """
    Kopf und Zeilen der Lamellen: wo, wie breit und geneigt, was sie wiegen
    und tragen, die Festigkeit an ihrer Sohle -- V und u nur, wo es sie gibt,
    m_α nur bei Bishop. Die letzte Zeile summiert.
    """
    mit_v = any(l.V > 0.0 for l in k.lamellen)
    mit_u = any(l.u > 0.0 for l in k.lamellen)
    bishop = s.verfahren is Kreisverfahren.BISHOP
    kopf: List[Zelle] = [
        "Nr.", Mathe(r"x\ [\mathrm{m}]"), Mathe(r"\Delta x\ [\mathrm{m}]"),
        Mathe(r"\alpha\ [^\circ]"), Mathe(r"h\ [\mathrm{m}]"), Mathe(r"G\ [\mathrm{kN/m}]"),
        *([Mathe(r"V\ [\mathrm{kN/m}]")] if mit_v else []),
        *([Mathe(r"u\ [\mathrm{kPa}]")] if mit_u else []),
        "Schicht", Mathe(r"c\ [\mathrm{kPa}]"), Mathe(r"\tan\varphi"),
        *([Mathe(r"m_{\alpha}")] if bishop else []),
        Mathe(r"(G + V) \cdot \sin\alpha\ [\mathrm{kN/m}]"), Mathe(r"R_i\ [\mathrm{kN/m}]")]
    zeilen = []
    for i, (l, a) in enumerate(zip(k.lamellen, s.anteile), 1):
        zeilen.append([
            str(i), Mathe(fest(l.x, 2)), Mathe(fest(l.b, 2)),
            Mathe(fest(math.degrees(l.alpha), 1)), Mathe(fest(l.h, 2)), Mathe(fest(l.G, 1)),
            *([Mathe(fest(l.V, 1))] if mit_v else []),
            *([Mathe(fest(l.u, 1))] if mit_u else []),
            l.schicht.name, Mathe(fest(a.c, 1)), Mathe(fest(a.tan_phi, 3)),
            *([Mathe(fest(a.m_alpha, 3) + ("^{*}" if a.begrenzt else ""))] if bishop else []),
            Mathe(fest((l.G + l.V) * math.sin(l.alpha), 1)), Mathe(fest(a.R, 1))])
    leer = len(kopf) - 3
    treibend = sum((l.G + l.V) * math.sin(l.alpha) for l in k.lamellen)
    zeilen.append([Mathe(r"\sum"), *([""] * leer), Mathe(fest(treibend, 1)), Mathe(fest(s.R, 1))])
    return kopf, zeilen


def _grenzen(p: Protokoll, s: Sicherheit) -> None:
    """Was an den Grenzen der Formeln geschah -- und wie Bishop sein F fand."""
    if s.verfahren is Kreisverfahren.BISHOP and s.treibt:
        folge = ", ".join(f"{F:.4f}" for F in s.schritte[1:])
        p.text(f"Bishop beginnt mit F = {s.schritte[0]:.4f} nach Fellenius und setzt ein, bis "
               f"sich F um weniger als 0.0001 ändert: {folge}.")
        if not s.gefunden:
            p.warnung("Bishop hat nach 100 Schritten kein festes F gefunden – die letzte Zahl "
                      "gilt.")
    gehoben = begrenzte(s)
    if gehoben:
        p.hinweis(f"In {_lamellen(gehoben)} fiele m_α unter {M_ALPHA_MIN:.1f}: die Gleitfläche "
                  f"steigt dort steil an, und die Lamelle trüge rechnerisch zu viel. Dort zählt "
                  f"m_α = {M_ALPHA_MIN:.1f} (mit * markiert) – nach Vorgabe, nicht "
                  f"nachgeschlagen, auf der sicheren Seite.")
    ohne = ohne_reibung(s)
    if ohne:
        p.hinweis(f"In {_lamellen(ohne)} drückt das Porenwasser stärker, als die Lamelle auf die "
                  f"Gleitfläche drückt: dort zählt keine Reibung.")


def _lamellen(nummern: List[int]) -> str:
    """«Lamelle 3» oder «den Lamellen 1, 2 und 7»."""
    if len(nummern) == 1:
        return f"Lamelle {nummern[0]}"
    return f"den Lamellen {', '.join(map(str, nummern[:-1]))} und {nummern[-1]}"


def _auskunft(k: "Kreisergebnis") -> str:
    """Was F mit charakteristischen Werten und nach dem anderen Verfahren ist -- zur Auskunft."""
    s, v, c = k.bemessung, k.vergleich, k.charakteristisch
    return (f"Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {_f(c.F)} "
            f"({s.verfahren.beschriftung}); mit Bemessungswerten nach "
            f"{v.verfahren.beschriftung} F = {_f(v.F)}.")


def _f(F: float) -> str:
    return "∞" if math.isinf(F) else f"{F:.2f}"


def _m(x: float) -> str:
    """Eine Koordinate in m im Text, mit echtem Minus: «x = −0.02»."""
    return fest(x, 2).replace("-", "−")
