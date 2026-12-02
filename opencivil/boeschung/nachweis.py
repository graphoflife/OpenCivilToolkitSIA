"""
opencivil/boeschung/nachweis.py -- der Nachweis des Geländebruchs, je Gleitkreis, Gleitpolygon und Suchraster.

VERANTWORTUNG:
Je Gleitkreis und Gleitpolygon von Hand, je Suchraster und je seine
Polygonsuche der Nachweis im Grenzzustand Typ 3 nach SIA 267:2013, 5.2.1
und 5.4.4.1, Gl. (19) (:class:`Gelaendebruch`). Er liest den Befund der
Böschung (:class:`~opencivil.boeschung.werk.Boeschungsbefund`) und schreibt
je Gleitkörper seine Lamellen als Tabelle, wie F gefunden ist, und das
Urteil -- beim Raster zuerst, was es rechnete und wie die Suche den Kreis
fand, bei seiner Polygonsuche, von wo sie ausging. In der Zusammenfassung
steht der ungünstigste Fall; einer ohne Gleitkörper urteilt nicht -- seine
Meldung steht an ihm --, ausser keiner urteilt.

E_d UND R_d:
E_d ist die Summe der Kräfte, die den Gleitkörper treiben: sein Gewicht,
ohne Faktor wie die Raumlast nach Tabelle 1, und das Wasser an seinen
Enden -- beim Kreis die Scherkräfte längs der Gleitfläche, aus den Momenten
um seinen Mittelpunkt, beim Polygon nach Janbu die waagrechten Kräfte. R_d
ist die Summe der Widerstände der Lamellen mit den Bemessungswerten der
Festigkeit, geteilt durch γ_R (5.3.5.1, Gl. (11)) -- bei Bishop und Janbu
mit dem F, bei dem der Körper im Gleichgewicht ist. So ist R_d / E_d =
F(X_d) / γ_R: der Faktor, durch den sich die Bemessungswerte der Festigkeit
noch teilen liessen, über γ_R. ΔR_d, was Wand und Anker tragen, gibt es
noch nicht.

EINHEITEN:
Kräfte in kN je m Böschung, Orte in m, Drücke in kPa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING, Dict, List, Optional, Sequence

from opencivil.boeschung.herleitung import ort, punkte
from opencivil.boeschung.lamellen import Gleitflaeche, Gleitkoerper, Wasserdruck
from opencivil.boeschung.modell import Gleitkreis
from opencivil.boeschung.polygonsuche import ECKEN
from opencivil.boeschung.suche import FEIN, beschreibung, gruende
from opencivil.boeschung.verfahren import (
    REFERENZ_GL_19, TEILER_MIN, Lamellenverfahren, Sicherheit, begrenzte, ohne_reibung, ziehende,
)
from opencivil.boeschung.werk import Polygonsuchergebnis, Suchergebnis, am_rand, schnittrand
from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN_PRO_M, Groesse
from opencivil.core.latex import Mathe, Zelle, als_text, fest
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Fallbefund, Teilnachweis, Vergleich, grad_def,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.wert import WertDef, kennung_aus

if TYPE_CHECKING:
    from opencivil.boeschung.werk import Boeschungsbefund, Boeschungsobjekt, Fall, Gleitergebnis

#: Wie die Suche weitergeht, in eigenen Worten -- nach Vorgabe, nicht nachgeschlagen.
SUCHE = (f"Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Kreise, deren "
         f"ungünstigster immer wieder durch einen besseren ersetzt wird, bis sie weniger als "
         f"{FEIN * 1e3:.0f} mm auseinander liegen; danach noch einmal vom besten aus, halb so "
         f"weit – nach Vorgabe, nicht nachgeschlagen. So ändern sich Mittelpunkt und Radius "
         f"gemeinsam.")

#: Wie die Polygonsuche weitergeht -- ebenso.
POLYGONSUCHE = ("Die Suche verschob dann mit einem Simplex wie beim Kreis beide Enden längs des "
                "Geländes und die Punkte dazwischen lotrecht, solange der Zug nach unten gewölbt "
                "blieb – nach Vorgabe, nicht nachgeschlagen.")

#: Wo die Formeln der Verfahren stehen.
KAP_FELLENIUS = "Buch, Kap. 9.1.3"
KAP_BISHOP = "Buch, Kap. 9.1.5"
KAP_JANBU = "Buch, Kap. 9.1.6"

#: Wie sich ein Gleitkörper bewegt und wann er hält -- ein Text für jede Böschung, ob mit
#: Kreisen, Polygonen oder beiden: so steht er unter den verwendeten Formeln nur einmal.
ERKLAERUNG = (
    "Ein Gleitkörper auf einem Kreis dreht sich um dessen Mittelpunkt; einer auf einem "
    "Polygonzug gleitet, ohne zu drehen, und nach Janbu zählen dort die waagrechten Kräfte. "
    "Jeder hält, solange die Kräfte, die ihn treiben, nicht grösser sind als der Scherwiderstand "
    "längs der Gleitfläche. F sagt, durch wie viel sich die Festigkeit noch teilen liesse, bis "
    "er rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d / γ_R, der "
    "Erfüllungsgrad also F / γ_R.")

#: Was das Werkzeug an Janbu weglässt -- nach Vorgabe, nicht nachgeschlagen.
OHNE_F0 = ("Den Korrekturfaktor f_0 nach Bild 9.1.16 des Buchs, der abschätzt, was das "
           "vereinfachte Verfahren an Kräften zwischen den Lamellen weglässt, setzt das Werkzeug "
           "nicht ein – nach Vorgabe, nicht nachgeschlagen: er hebt F um einige Prozent, ohne ihn "
           "liegt F auf der sicheren Seite.")


@dataclass(kw_only=True)
class Gleitausgang(Fallausgang):
    """Wie ein Fall des Geländebruchs ausging -- und welcher."""

    fall: str


class Gelaendebruch(Teilnachweis):
    """Siehe Dateikopf."""

    LANGNAME = "Geländebruch"
    ART = "GB"
    FELD = "gelaendebruch"
    TEILE_EINER_FRAGE = True

    def __init__(self, objekt: "Boeschungsobjekt", faelle: Sequence[str]) -> None:
        """``faelle``: die Namen der Gleitkreise und Gleitpolygone von Hand, der Suchraster und ihrer Polygonsuchen."""
        if not faelle:
            raise ValueError("Der Geländebruch braucht mindestens einen Gleitkreis, ein Gleitpolygon "
                             "oder ein Raster.")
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
                                lambda n: Gleitausgang(fall=n, begruendung=grund),
                                befund=Fallbefund())
        self.ansatz(p, befund)
        # Ein Fall ohne Gleitkörper urteilt nicht -- ausser keiner urteilt:
        # dann sagt die Zusammenfassung, warum.
        alle = not any(befund.fall(n).zaehlt for n in self.faelle)

        def ein_fall(name: str) -> Optional[Gleitausgang]:
            fall = befund.fall(name)
            erg = self.fall(p, befund, fall)
            return erg if alle or fall.zaehlt else None

        return self.je_teil(p, self.faelle, ein_fall, befund=Fallbefund())

    def ansatz(self, p: Protokoll, befund: "Boeschungsbefund") -> None:
        """Was für jeden Gleitkörper gilt, einmal vor ihnen -- für Kreise und Polygone, wo es sie gibt."""
        b = befund.boeschung
        p.erklaerung(ERKLAERUNG)
        p.ansatz(r"E_d \le R_d + \Delta R_d", titel="Bemessungskriterium des Grenzzustands Typ 3",
                 referenz=REFERENZ_GL_19, name="Geländebruch, Grenzzustand Typ 3")
        if b.mit_kreisen:
            _kreisansatz(p, befund.verfahren)
        if b.mit_polygonen:
            p.ansatz(r"E = \sum (G + V) \cdot \tan\alpha + \sum H",
                     titel="Was den Gleitkörper waagrecht treibt, nach Janbu", referenz=KAP_JANBU,
                     name="Treibende Kräfte eines Gleitpolygons")
            p.ansatz(r"F = \frac{1}{E} \sum \frac{c \cdot \Delta x + (G + V - u \cdot \Delta x) "
                     r"\cdot \tan\varphi}{n_{\alpha}} \qquad n_{\alpha} = \cos^2\alpha \cdot "
                     r"\left(1 + \frac{\tan\varphi \cdot \tan\alpha}{F}\right)",
                     titel="Vereinfachtes Verfahren nach Janbu", referenz=KAP_JANBU,
                     name="Sicherheit eines Gleitpolygons nach Janbu")
            p.text(OHNE_F0)
        p.text("c und tan φ sind die Bemessungswerte der Schicht an der Sohle der Lamelle: "
               "drainiert c'_k / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, "
               "dort ohne Porenwasserdruck. Ohne Wand und Anker ist ΔR_d = 0.")

    def fall(self, p: Protokoll, befund: "Boeschungsbefund", fall: "Fall") -> Gleitausgang:
        """Ein Fall unter seinem Namen aufgeschrieben: ein Raster, seine Polygonsuche oder ein Gleitkörper von Hand."""
        p.titel(f"{self.LANGNAME} – {fall.name}", ebene=3)
        if isinstance(fall, Suchergebnis):
            return self.raster(p, befund, fall)
        if isinstance(fall, Polygonsuchergebnis):
            return self.polygonsuche(p, befund, fall)
        return self._gleitkoerper(p, befund, fall)

    def raster(self, p: Protokoll, befund: "Boeschungsbefund", s: Suchergebnis) -> Gleitausgang:
        """
        Ein Suchraster: was es rechnete, sein ungünstigster Kreis, wie die
        Suche weiterging -- dann der Kreis, den sie fand, wie einer von Hand.
        """
        name, suche = s.name, s.suche
        if not suche.mittelpunkte:
            p.hinweis(s.grund)
            return Gleitausgang(fall=name, begruendung=s.grund)
        nicht = gruende(suche)
        p.text(f"Suchraster {name}: {beschreibung(s.raster)}. Es zählen {suche.zaehlen}"
               + (f"; {', '.join(nicht)}." if nicht else "."))
        if s.grund:
            p.hinweis(s.grund)
            return Gleitausgang(fall=name, begruendung=s.grund)
        (xm, ym), r = suche.bester.mitte, suche.bester.r
        p.text(f"Im Raster am ungünstigsten: Mittelpunkt bei x = {ort(xm)} m, y = {ort(ym)} m, "
               f"Radius R = {r:.2f} m, F = {_f(suche.F_raster)}.")
        if suche.am_rand:
            p.hinweis(am_rand(suche))
        if suche.gerechnet:
            p.text(f"{SUCHE} Sie rechnete {suche.gerechnet} Kreise und fand F = {_f(suche.F)}.")
        elif not s.raster.suchen:
            p.text("Ohne Suche: es gilt der ungünstigste Kreis des Rasters.")
        if s.schnittrand:
            p.hinweis(schnittrand(s))
        return self._gleitkoerper(p, befund, s.kreis)

    def polygonsuche(self, p: Protokoll, befund: "Boeschungsbefund",
                     s: Polygonsuchergebnis) -> Gleitausgang:
        """
        Die Polygonsuche eines Rasters: von welchem Kreis sie ausging und wie
        sie weiterging -- dann das Gleitpolygon, das sie fand, wie eines von Hand.
        """
        suche, kreis = s.suche, s.kreis
        if suche is None:
            p.hinweis(s.grund)
            return Gleitausgang(fall=s.name, begruendung=s.grund)
        v = kreis.bemessung
        start = (f"nach Janbu F = {_f(suche.F_start)}" if suche.F_start is not None
                 else f"er zählt nicht, {suche.grund_start}")
        p.text(f"Vom Kreis aus, den das Suchraster {s.raster.name} fand – nach "
               f"{v.verfahren.beschriftung} F = {_f(v.F)} –, beginnt ein Polygonzug durch seine "
               f"Enden im Gelände und {ECKEN} Punkte auf seinem Bogen, gleich weit auseinander: "
               f"{start}.")
        p.text(f"{POLYGONSUCHE} Sie rechnete {suche.gerechnet} Polygonzüge und fand "
               f"F = {_f(suche.F)}.")
        if suche.angehalten:
            p.hinweis("Dort hielt sie an, beim Höchstwert, ehe der Simplex sich zusammenzog: ein "
                      "etwas kleineres F ist möglich – nach Vorgabe, nicht nachgeschlagen.")
        if s.grund:
            p.hinweis(s.grund)
            return Gleitausgang(fall=s.name, begruendung=s.grund)
        return self._gleitkoerper(p, befund, s.polygon)

    def _gleitkoerper(self, p: Protokoll, befund: "Boeschungsbefund",
                      k: "Gleitergebnis") -> Gleitausgang:
        """Ein Gleitkreis oder Gleitpolygon gerechnet und aufgeschrieben: wo es liegt, Lamellen, Urteil."""
        name = k.name
        p.text(_lage(k.flaeche))
        if k.koerper is None:
            grund = f"{k.wer} {k.grund}."
            p.hinweis(grund)
            return Gleitausgang(fall=name, begruendung=grund)
        koerper, s = k.koerper, k.bemessung
        wohin = "links" if koerper.richtung < 0 else "rechts"
        p.text(f"Der Gleitkörper reicht von x = {ort(koerper.ein[0])} bis {ort(koerper.aus[0])} m "
               f"und rutscht nach {wohin}; {len(koerper.lamellen)} Lamellen.")
        for w in koerper.wasserdruecke:
            p.text(_wasser(koerper, w))
        kopf, zeilen = lamellentabelle(koerper, s)
        p.tabelle(kopf, zeilen, titel=f"Lamellen von {name}, {s.verfahren.beschriftung}")
        _grenzen(p, s)
        if not s.treibt:
            p.text(OHNE_EINWIRKUNG)
            return Gleitausgang(fall=name, ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        zw = Zwischenwerte(f"{self.id}.{kennung_aus(name)}")
        E = zw.wert("E_d", "E_d", Groesse(s.E, KN_PRO_M), 1, "Treibende Kräfte")
        R = zw.wert("R", r"\sum R_i", Groesse(s.R, KN_PRO_M), 1, "Scherwiderstand der Lamellen")
        g_R = zw.wert("gamma_R", r"\gamma_R", Groesse(befund.gamma_R, EINHEITSLOS), 2,
                      "Widerstandsbeiwert")
        R_d = zw.wert("R_d", "R_d", Groesse(s.R / befund.gamma_R, KN_PRO_M), 1,
                      "Scherwiderstand, Bemessungswert")
        p.wert(E, titel=_treibend(koerper))
        p.formel(R_d, r"\frac{@R}{@gamma_R}", {"R": R, "gamma_R": g_R},
                 titel="Scherwiderstand längs der Gleitfläche, Summe der Spalte R_i durch γ_R",
                 referenz="SIA 267:2013, 5.3.5.1, Gl. (11)",
                 name="Scherwiderstand längs der Gleitfläche")
        v = Vergleich(E, R_d)
        v.bedingung(p, "Einwirkung gegen Widerstand")
        v.zeile(p, self.d_ausnutzung[name])
        p.text(_auskunft(k))
        return Gleitausgang(fall=name, ausgang=v, begruendung=(
            f"R_d = {R_d.formatiert()} kN/m {'≥' if v.erfuellt else '<'} E_d = "
            f"{E.formatiert()} kN/m, {s.verfahren.beschriftung} mit F = {s.F:.2f}."))


def _kreisansatz(p: Protokoll, verfahren: Lamellenverfahren) -> None:
    """Die Formeln der Gleitkreise: was treibt und das gewählte Verfahren."""
    p.ansatz(r"E = \sum (G + V) \cdot \sin\alpha + \sum H \cdot \frac{a}{R}",
             titel="Was den Gleitkörper längs der Gleitfläche treibt",
             referenz=KAP_FELLENIUS, name="Treibende Kräfte eines Gleitkreises")
    if verfahren is Lamellenverfahren.BISHOP:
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


def _lage(f: Gleitflaeche) -> str:
    """Wo die Gleitfläche liegt: Mittelpunkt und Radius des Kreises, die Punkte des Polygonzugs."""
    if isinstance(f, Gleitkreis):
        (xm, ym), r = f.mitte, f.r
        return f"Mittelpunkt bei x = {ort(xm)} m, y = {ort(ym)} m, Radius R = {r:.2f} m."
    return f"Der Polygonzug geht durch {punkte(f.punkte)}, x und y in m."


def _wasser(k: Gleitkoerper, w: Wasserdruck) -> str:
    """Was das Wasser an einem Ende des Gleitkörpers tut -- beim Kreis mit seinem Hebelarm."""
    ende, (_, y) = ("linken", k.ein) if w.nach > 0 else ("rechten", k.aus)
    if w.a is not None:
        wie = f"Hebelarm um den Mittelpunkt a = {ort(w.a)} m"
    else:
        wie = f"{'in' if w.nach * k.richtung > 0 else 'gegen'} die Richtung der Bewegung"
    # Es greift auf einem Drittel seiner Höhe an.
    return (f"Am {ende} Ende steht Wasser {'in einem Riss' if w.im_riss else 'über dem Gelände'}, "
            f"{ort(3.0 * (w.y - y))} m hoch über der Gleitfläche, und drückt waagrecht mit "
            f"H = {w.H:.1f} kN/m, angreifend auf y = {ort(w.y)} m, {wie}.")


def _treibend(k: Gleitkoerper) -> str:
    """Woher die treibenden Kräfte kommen: aus welcher Spalte der Tabelle, und das Wasser."""
    if k.kreis:
        return ("Treibende Scherkräfte, Summe der Spalte (G + V) · sin α"
                + (", dazu H · a / R des Wassers an den Enden" if k.wasserdruecke else ""))
    return ("Treibende Kräfte, waagrecht, Summe der Spalte (G + V) · tan α"
            + (", dazu H des Wassers an den Enden, gegen die Bewegung negativ"
               if k.wasserdruecke else ""))


def lamellentabelle(k: Gleitkoerper, s: Sicherheit) -> tuple:
    """
    Kopf und Zeilen der Lamellen: wo, wie breit und geneigt, was sie wiegen
    und tragen, die Festigkeit an ihrer Sohle -- V und u nur, wo es sie gibt,
    m_α nur bei Bishop, n_α nur bei Janbu. Die letzte Zeile summiert.
    """
    mit_v = any(l.V > 0.0 for l in k.lamellen)
    mit_u = any(l.u > 0.0 for l in k.lamellen)
    janbu = s.verfahren is Lamellenverfahren.JANBU
    teiler = {Lamellenverfahren.BISHOP: r"m_{\alpha}", Lamellenverfahren.JANBU: r"n_{\alpha}"}
    teiler = teiler.get(s.verfahren)
    winkel, trieb = (math.tan, r"\tan\alpha") if janbu else (math.sin, r"\sin\alpha")
    kopf: List[Zelle] = [
        "Nr.", Mathe(r"x\ [\mathrm{m}]"), Mathe(r"\Delta x\ [\mathrm{m}]"),
        Mathe(r"\alpha\ [^\circ]"), Mathe(r"h\ [\mathrm{m}]"), Mathe(r"G\ [\mathrm{kN/m}]"),
        *([Mathe(r"V\ [\mathrm{kN/m}]")] if mit_v else []),
        *([Mathe(r"u\ [\mathrm{kPa}]")] if mit_u else []),
        "Schicht", Mathe(r"c\ [\mathrm{kPa}]"), Mathe(r"\tan\varphi"),
        *([Mathe(teiler)] if teiler else []),
        Mathe(rf"(G + V) \cdot {trieb}\ [\mathrm{{kN/m}}]"), Mathe(r"R_i\ [\mathrm{kN/m}]")]
    zeilen = []
    for i, (l, a) in enumerate(zip(k.lamellen, s.anteile), 1):
        zeilen.append([
            str(i), Mathe(fest(l.x, 2)), Mathe(fest(l.b, 2)),
            Mathe(fest(math.degrees(l.alpha), 1)), Mathe(fest(l.h, 2)), Mathe(fest(l.G, 1)),
            *([Mathe(fest(l.V, 1))] if mit_v else []),
            *([Mathe(fest(l.u, 1))] if mit_u else []),
            l.schicht.name, Mathe(fest(a.c, 1)), Mathe(fest(a.tan_phi, 3)),
            *([Mathe(fest(a.teiler, 3) + ("^{*}" if a.begrenzt else ""))] if teiler else []),
            Mathe(fest((l.G + l.V) * winkel(l.alpha), 1)),
            Mathe(fest(a.R, 1) + (r"^{\dagger}" if a.zieht else ""))])
    leer = len(kopf) - 3
    treibend = sum((l.G + l.V) * winkel(l.alpha) for l in k.lamellen)
    zeilen.append([Mathe(r"\sum"), *([""] * leer), Mathe(fest(treibend, 1)), Mathe(fest(s.R, 1))])
    return kopf, zeilen


def _grenzen(p: Protokoll, s: Sicherheit) -> None:
    """Was an den Grenzen der Formeln geschah -- und wie Bishop und Janbu ihr F fanden."""
    janbu = s.verfahren is Lamellenverfahren.JANBU
    if s.verfahren is not Lamellenverfahren.FELLENIUS and s.treibt:
        folge = ", ".join(f"{F:.4f}" for F in s.schritte[1:])
        beginn = (f"Janbu beginnt mit n_α = 1, F = {s.schritte[0]:.4f}," if janbu
                  else f"Bishop beginnt mit F = {s.schritte[0]:.4f} nach Fellenius")
        p.text(f"{beginn} und setzt ein, bis sich F um weniger als 0.0001 ändert: {folge}.")
        if not s.gefunden:
            p.warnung(f"{s.verfahren.beschriftung} hat nach 100 Schritten kein festes F gefunden – "
                      f"die letzte Zahl gilt.")
    gehoben = begrenzte(s)
    if gehoben:
        zeichen = "n_α" if janbu else "m_α"
        p.hinweis(f"In {_lamellen(gehoben)} fiele {zeichen} unter {TEILER_MIN:.1f}: die Gleitfläche "
                  f"steigt dort steil an, und die Lamelle trüge rechnerisch zu viel. Dort zählt "
                  f"{zeichen} = {TEILER_MIN:.1f} (mit * markiert) – nach Vorgabe, nicht "
                  f"nachgeschlagen, auf der sicheren Seite.")
    zug = ziehende(s)
    if zug:
        p.hinweis(f"In {_lamellen(zug)} fällt die Gleitfläche so steil ab, dass n_α unter "
                  f"{TEILER_MIN:.1f} fiele, und die Lamelle zöge rechnerisch an der Gleitfläche. Zug "
                  f"hält der Boden nicht: dort zählt nur, was ihr Gewicht an der Gleitfläche hält, "
                  f"R_i = F · (G + V) / (sin α · cos α) (mit † markiert) – nach Vorgabe, nicht "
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


def _auskunft(k: "Gleitergebnis") -> str:
    """Was F mit charakteristischen Werten ist und, beim Kreis, nach dem anderen Verfahren -- zur Auskunft."""
    s, c, v = k.bemessung, k.charakteristisch, k.vergleich
    anderes = (f"; mit Bemessungswerten nach {v.verfahren.beschriftung} F = {_f(v.F)}"
               if v is not None else "")
    return (f"Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {_f(c.F)} "
            f"({s.verfahren.beschriftung}){anderes}.")


def _f(F: float) -> str:
    return "∞" if math.isinf(F) else f"{F:.2f}"
