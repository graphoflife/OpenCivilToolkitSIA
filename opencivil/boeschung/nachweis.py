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
ohne Faktor wie die Raumlast nach Tabelle 1, die Lasten darauf -- die
ständigen 1.0-fach, die veränderlichen γ_Q-fach oder, wo es ungünstiger
ist, gar nicht (:mod:`~opencivil.boeschung.rechner`) --, im Erdbeben die
Ersatzkraft je Lamelle (:mod:`~opencivil.boeschung.erdbeben`) und das Wasser
an seinen Enden: beim Kreis die Scherkräfte längs der Gleitfläche, aus den
Momenten um seinen Mittelpunkt, beim Polygon nach Janbu die waagrechten
Kräfte. ΔR_d ist, was Wände und Anker halten (:mod:`~opencivil.boeschung.halt`).
R_d ist die Summe der Widerstände der Lamellen mit den Bemessungswerten der
Festigkeit, geteilt durch γ_R (5.3.5.1, Gl. (11)) -- bei Bishop und Janbu
mit dem F, bei dem der Körper im Gleichgewicht ist. So ist R_d / (E_d −
ΔR_d) = F(X_d) / γ_R: der Faktor, durch den sich die Bemessungswerte der
Festigkeit noch teilen liessen, über γ_R.

DIE UNENDLICH LANGE BÖSCHUNG:
Ihr einziger Fall ist der Hang (:mod:`~opencivil.boeschung.unendlich`):
seine Lamelle je Lastfall als Tabelle, E_d = T, R_d = R / γ_R, ΔR_d = 0.

EINHEITEN:
Kräfte in kN je m Böschung, Orte in m, Drücke in kPa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING, List, Optional, Sequence, Tuple, Union

from opencivil.boeschung import unendlich
from opencivil.boeschung.halt import (
    ETA, GAMMA_M, OHNE_BODEN, REFERENZ_ANKER, REFERENZ_DUEBEL, REFERENZ_ERDWIDERSTAND,
    REFERENZ_VERANKERUNG, Ankerhalt, Haltekraft, Wandhalt,
)
from opencivil.boeschung.erdbeben import REFERENZ_GL_23
from opencivil.boeschung.herleitung import ort, punkte
from opencivil.boeschung.lamellen import Gleitflaeche, Gleitkoerper, Wasserdruck
from opencivil.boeschung.modell import Gleitkreis
from opencivil.boeschung.polygonsuche import ECKEN
from opencivil.boeschung.suche import FEIN, beschreibung, gruende
from opencivil.boeschung.unendlich import Hangbefund, Hangergebnis
from opencivil.boeschung.verfahren import (
    REFERENZ_GL_19, TEILER_MIN, Lamellenverfahren, Sicherheit, begrenzte, erdbebenkraefte, ohne_reibung,
    ziehende,
)
from opencivil.boeschung.werk import Polygonsuchergebnis, Suchergebnis, am_rand, angehalten, schnittrand
from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN_PRO_M, Groesse, fest
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Fallbefund, Teilnachweis, Vergleich, fallgrad,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, aufgezaehlt, verbunden
from opencivil.core.wert import kennung_aus

if TYPE_CHECKING:
    from opencivil.boeschung.rechner import Rechner
    from opencivil.boeschung.werk import Boeschungsbefund, Boeschungsobjekt, Fall, Gleitergebnis

#: Wie die Suche weitergeht, in eigenen Worten -- nach Vorgabe, nicht nachgeschlagen.
SUCHE = (T("Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Kreise, deren "
           "ungünstigster immer wieder durch einen besseren ersetzt wird, bis sie weniger als "
           "{fein:.0f} mm auseinander liegen; danach noch einmal vom besten aus, halb so weit – "
           "nach Vorgabe, nicht nachgeschlagen. So ändern sich Mittelpunkt und Radius gemeinsam.",
           fein=FEIN * 1000.0))

#: Wie die Polygonsuche weitergeht -- ebenso.
POLYGONSUCHE = (T("Die Suche verschob dann mit einem Simplex wie beim Kreis beide Enden längs des"
                  " Geländes und die Punkte dazwischen lotrecht, solange der Zug nach unten "
                  "gewölbt blieb – nach Vorgabe, nicht nachgeschlagen."))

#: Wo die Formeln der Verfahren stehen.
KAP_FELLENIUS = "Buch, Kap. 9.1.3"
KAP_BISHOP = "Buch, Kap. 9.1.5"
KAP_JANBU = "Buch, Kap. 9.1.6"

#: Wie sich ein Gleitkörper bewegt und wann er hält -- ein Text für jede Böschung, ob mit
#: Kreisen, Polygonen oder beiden: so steht er unter den verwendeten Formeln nur einmal.
ERKLAERUNG = (
    T("Ein Gleitkörper auf einem Kreis dreht sich um dessen Mittelpunkt; einer auf einem "
      "Polygonzug gleitet, ohne zu drehen, und nach Janbu zählen dort die waagrechten Kräfte. "
      "Jeder hält, solange die Kräfte, die ihn treiben, nicht grösser sind als der "
      "Scherwiderstand längs der Gleitfläche. F sagt, durch wie viel sich die Festigkeit noch "
      "teilen liesse, bis er rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d /"
      " γ_R, der Erfüllungsgrad also F / γ_R."))

#: Was das Werkzeug an Janbu weglässt -- nach Vorgabe, nicht nachgeschlagen.
OHNE_F0 = (T("Den Korrekturfaktor f_0 nach Bild 9.1.16 des Buchs, der abschätzt, was das "
             "vereinfachte Verfahren an Kräften zwischen den Lamellen weglässt, setzt das "
             "Werkzeug nicht ein – nach Vorgabe, nicht nachgeschlagen: er hebt F um einige "
             "Prozent, ohne ihn liegt F auf der sicheren Seite."))


@dataclass(kw_only=True)
class Gleitausgang(Fallausgang):
    """Wie ein Fall des Geländebruchs ausging -- und welcher."""

    fall: str


class Gelaendebruch(Teilnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Geländebruch")
    ART = "GB"
    FELD = "gelaendebruch"
    TEILE_EINER_FRAGE = True

    def __init__(self, objekt: "Boeschungsobjekt", faelle: Sequence[str]) -> None:
        """``faelle``: die Namen der Gleitkreise und Gleitpolygone von Hand, der Suchraster und ihrer Polygonsuchen."""
        if not faelle:
            raise ValueError(T("Der Geländebruch braucht mindestens einen Gleitkreis, ein "
                               "Gleitpolygon oder ein Raster."))
        self.objekt = objekt
        self.faelle = list(faelle)
        basis = f"{objekt.id}.nachweis.{self.FELD}"
        self.d_ausnutzung = {name: fallgrad(basis, kennung_aus(name), name, "eff,GB",
                                            T("Erfüllungsgrad Geländebruch"), REFERENZ_GL_19)
                             for name in self.faelle}
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         befunde=[Befundbezug("boeschung", objekt.rechnung.id)],
                         titel=verbunden((self.LANGNAME, objekt.name), " – "), abschnitt=objekt.abschnitt())

    def teilname(self, teil: str) -> str:
        return teil

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        befund: Union[Boeschungsbefund, Hangbefund] = e.befund("boeschung")
        p.titel(self.LANGNAME)
        if not befund.bereit:
            erste = next(m for m in befund.meldungen if m.haelt_an)
            grund = T("Die Böschung rechnet nicht: {erste.text}", erste=erste)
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

    def ansatz(self, p: Protokoll, befund: Union["Boeschungsbefund", Hangbefund]) -> None:
        """
        Was für jeden Gleitkörper gilt, einmal vor ihnen -- für Kreise und
        Polygone, wo es sie gibt, oder für den Hang.
        """
        hang, beben = isinstance(befund, Hangbefund), befund.ersatzkraft is not None
        p.erklaerung(unendlich.ERKLAERUNG if hang else ERKLAERUNG)
        p.ansatz(r"E_d \le R_d + \Delta R_d", titel=T("Bemessungskriterium des Grenzzustands Typ 3"),
                 referenz=REFERENZ_GL_19, name="Geländebruch, Grenzzustand Typ 3")
        if hang:
            unendlich.ansatz(p, beben)
        else:
            _schnittansatz(p, befund, beben)

    def fall(self, p: Protokoll, befund: Union["Boeschungsbefund", Hangbefund], fall: "Fall") -> Gleitausgang:
        """
        Ein Fall unter seinem Namen aufgeschrieben: ein Raster, seine
        Polygonsuche, ein Gleitkörper von Hand -- oder der Hang.
        """
        p.titel(verbunden((self.LANGNAME, fall.name), " – "), ebene=3)
        if isinstance(fall, Hangergebnis):
            return self.hang(p, befund, fall)
        if isinstance(fall, Suchergebnis):
            return self.raster(p, befund, fall)
        if isinstance(fall, Polygonsuchergebnis):
            return self.polygonsuche(p, befund, fall)
        return self._gleitkoerper(p, befund, fall)

    def hang(self, p: Protokoll, befund: Hangbefund, erg: Hangergebnis) -> Gleitausgang:
        """Die unendlich lange Böschung: ihre Lamelle je Lastfall, welcher zählt, und das Urteil."""
        s, mehrere = erg.bemessung, len(erg.lastfaelle) > 1
        p.text(unendlich.lamelle(erg.hang))
        kopf, zeilen = unendlich.lastfalltabelle(erg)
        p.tabelle(kopf, zeilen, titel=T("Lamelle je Lastfall") if mehrere else T("Lamelle"))
        if mehrere:
            p.text(T("Es zählt der ungünstigere, {lastfall}; für ihn gelten die Zahlen hier.",
                     lastfall=erg.lastfall(s)))
        if any(x.ohne_reibung for x in erg.lastfaelle):
            p.hinweis(unendlich.OHNE_REIBUNG)
        v, satz = self._urteil(p, erg.name, befund.gamma_R, s.T, s.R,
                               titel_E=T("Was die Lamelle längs der Gleitfläche treibt, T aus der"
                                         " Tabelle"),
                               titel_R=T("Scherwiderstand längs der Gleitfläche, R aus der "
                                         "Tabelle durch γ_R"),
                               R_als=("R", T("Scherwiderstand der Lamelle")))
        p.text(unendlich.auskunft(erg))
        return Gleitausgang(fall=erg.name, ausgang=v,
                            begruendung=T("{satz}, unendlich lange Böschung mit F = {s.F:.2f}.",
                                          satz=satz, s=s))

    def _urteil(self, p: Protokoll, name: str, gamma_R: float, E: float, R: float, *, titel_E: str,
                titel_R: str, R_als: Tuple[str, str] = (r"\sum R_i", T("Scherwiderstand der "
                                                                       "Lamellen")),
                halt: Optional[float] = None) -> Tuple[Vergleich, str]:
        """
        E_d gegen R_d = R / γ_R -- mit ``halt``, was Wände und Anker halten,
        wo es sie gibt: E_d − ΔR_d. Die Werte, das Kriterium und die Zeile
        des Erfüllungsgrads, dazu das Urteil als Satz: «R_d = 120.3 kN/m ≥
        E_d = 100.0 kN/m». ``titel_E`` und ``titel_R`` sagen, woher E und R
        kommen, ``R_als`` Zeichen und Wort von R.
        """
        zw = Zwischenwerte(f"{self.id}.{kennung_aus(name)}")
        E_d = zw.wert("E_d", "E_d", Groesse(E, KN_PRO_M), 1, T("Treibende Kräfte"))
        R_i = zw.wert("R", R_als[0], Groesse(R, KN_PRO_M), 1, R_als[1])
        g_R = zw.wert("gamma_R", r"\gamma_R", Groesse(gamma_R, EINHEITSLOS), 2, T("Widerstandsbei"
                                                                                  "wert"))
        R_d = zw.wert("R_d", "R_d", Groesse(R / gamma_R, KN_PRO_M), 1, T("Scherwiderstand, "
                                                                         "Bemessungswert"))
        p.wert(E_d, titel=titel_E)
        p.formel(R_d, r"\frac{@R}{@gamma_R}", {"R": R_i, "gamma_R": g_R}, titel=titel_R,
                 referenz="SIA 267:2013, 5.3.5.1, Gl. (11)", name="Scherwiderstand längs der Gleitfläche")
        einwirkung = E_d
        if halt is not None:
            dR = zw.wert("delta_R", r"\Delta R_d", Groesse(halt, KN_PRO_M), 1, T("Was Wände und "
                                                                                 "Anker halten"))
            p.wert(dR, titel=T("Was Wände und Anker halten, Summe ihrer ΔR_d"), referenz=REFERENZ_GL_19)
            einwirkung = zw.wert("E_netto", r"E_d - \Delta R_d", Groesse(E - halt, KN_PRO_M), 1,
                                 T("Treibende Kräfte, ohne was Wände und Anker halten"))
        v = Vergleich(einwirkung, R_d)
        v.bedingung(p, T("Einwirkung gegen Widerstand"))
        v.zeile(p, self.d_ausnutzung[name])
        wer = "E_d" if halt is None else "E_d − ΔR_d"
        return v, (f"R_d = {R_d.formatiert()} kN/m {'≥' if v.erfuellt else '<'} {wer} = "
                   f"{einwirkung.formatiert()} kN/m")

    def raster(self, p: Protokoll, befund: "Boeschungsbefund", s: Suchergebnis) -> Gleitausgang:
        """
        Ein Suchraster: was es rechnete, sein ungünstigster Kreis, wie die
        Suche weiterging -- dann der Kreis, den sie fand, wie einer von Hand.
        """
        name, suche = s.name, s.suche
        if not suche.mittelpunkte:
            p.warnung(s.grund)
            return Gleitausgang(fall=name, begruendung=s.grund)
        nicht = gruende(suche)
        werte = {"name": name, "raster": beschreibung(s.raster), "zaehlen": suche.zaehlen}
        p.text(T("Suchraster {name}: {raster}. Es zählen {zaehlen}; {nicht}.",
                 nicht=verbunden(nicht, ", "), **werte) if nicht else
               T("Suchraster {name}: {raster}. Es zählen {zaehlen}.", **werte))
        if s.grund:
            p.warnung(s.grund)
            return Gleitausgang(fall=name, begruendung=s.grund)
        (xm, ym), r = suche.bester.mitte, suche.bester.r
        p.text(T("Im Raster am ungünstigsten: Mittelpunkt bei x = {x} m, y = {y} m, "
                 "Radius R = {r:.2f} m, F = {F}.", x=ort(xm), y=ort(ym), r=r, F=_f(suche.F_raster)))
        if suche.am_rand:
            p.hinweis(am_rand(suche))
        if suche.gerechnet:
            p.text(verbunden((SUCHE, T("Sie rechnete {n} Kreise und fand F = {F}.",
                                       n=suche.gerechnet, F=_f(suche.F))), " "))
        if suche.angehalten:
            p.hinweis(angehalten(name, suche.gerechnet, T("Kreisen")))
        elif not s.raster.suchen:
            p.text(T("Ohne Suche: es gilt der ungünstigste Kreis des Rasters."))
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
        start = (T("nach Janbu F = {F}", F=_f(suche.F_start)) if suche.F_start is not None
                 else T("er zählt nicht, {suche.grund_start}", suche=suche))
        p.text(T("Vom Kreis aus, den das Suchraster {s.raster.name} fand – nach "
                 "{v.verfahren.beschriftung} F = {F} –, beginnt ein Polygonzug durch seine "
                 "Enden im Gelände und {ECKEN} Punkte auf seinem Bogen, gleich weit auseinander: "
                 "{start}.", s=s, v=v, F=_f(v.F), ECKEN=ECKEN, start=start))
        p.text(verbunden((POLYGONSUCHE, T("Sie rechnete {n} Polygonzüge und fand F = {F}.",
                                          n=suche.gerechnet, F=_f(suche.F))), " "))
        if suche.angehalten:
            p.hinweis(angehalten(s.raster.name, suche.gerechnet, T("Polygonzügen")))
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
            grund = T("{wer} {grund}.", wer=k.wer, grund=k.grund)
            p.warnung(grund)
            return Gleitausgang(fall=name, begruendung=grund)
        koerper, s = k.koerper, k.bemessung
        werte = dict(ein=ort(koerper.ein[0]), aus=ort(koerper.aus[0]), n=len(koerper.lamellen))
        p.text(T("Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach links; {n} "
                 "Lamellen.", **werte) if koerper.richtung < 0 else
               T("Der Gleitkörper reicht von x = {ein} bis {aus} m und rutscht nach rechts; {n} "
                 "Lamellen.", **werte))
        for w in koerper.wasserdruecke:
            p.text(_wasser(koerper, w))
        if len(k.lastfaelle) > 1:
            p.text(_lastfaelle(k, befund.rechner))
        kopf, zeilen = lamellentabelle(koerper, s)
        p.tabelle(kopf, zeilen, titel=T("Lamellen von {name}, {s.verfahren.beschriftung}",
                                        name=name, s=s))
        _grenzen(p, s)
        for h in k.halt:
            p.text(_haltetext(koerper, h))
        if not s.treibt:
            p.text(OHNE_EINWIRKUNG)
            return Gleitausgang(fall=name, ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        if s.gehalten:
            grund = (T("Wände und Anker halten allein, was den Gleitkörper treibt: ΔR_d = "
                       "{s.halt:.1f} kN/m ≥ E_d = {s.E:.1f} kN/m.", s=s))
            p.text(grund)
            return Gleitausgang(fall=name, ausgang=UNBESCHRAENKT, begruendung=grund)
        v, satz = self._urteil(p, name, befund.gamma_R, s.E, s.R,
                               titel_E=_treibend(koerper, s.faktoren.erdbeben),
                               titel_R=T("Scherwiderstand längs der Gleitfläche, Summe der Spalte"
                                         " R_i durch γ_R"),
                               halt=s.halt if k.halt else None)
        p.text(_auskunft(k, befund.boeschung.mit_veraenderlichen))
        return Gleitausgang(fall=name, ausgang=v,
                            begruendung=T("{satz}, {verfahren} mit F = {F:.2f}.", satz=satz,
                                          verfahren=s.verfahren.beschriftung, F=s.F))


def _schnittansatz(p: Protokoll, befund: "Boeschungsbefund", beben: bool) -> None:
    """
    Die Formeln der gezeichneten Böschung: ihrer Gleitkreise und
    Gleitpolygone, wo es sie gibt, der Lasten, des Erdbebens, der Wände und
    Anker -- ``beben``: mit Erdbeben.
    """
    b = befund.boeschung
    if b.mit_kreisen:
        _kreisansatz(p, befund.verfahren, beben)
    if b.mit_polygonen:
        p.ansatz(r"E = \sum (G + V) \cdot \tan\alpha" + (r" + \sum A" if beben else "") + r" + \sum H",
                 titel=T("Was den Gleitkörper waagrecht treibt, nach Janbu"), referenz=KAP_JANBU,
                 name="Treibende Kräfte eines Gleitpolygons")
        p.ansatz(r"F = \frac{1}{E - \Delta R_d} \sum \frac{c \cdot \Delta x + (G + V - u \cdot "
                 r"\Delta x) \cdot \tan\varphi}{n_{\alpha}} \qquad n_{\alpha} = \cos^2\alpha \cdot "
                 r"\left(1 + \frac{\tan\varphi \cdot \tan\alpha}{F}\right)",
                 titel=T("Vereinfachtes Verfahren nach Janbu"), referenz=KAP_JANBU,
                 name="Sicherheit eines Gleitpolygons nach Janbu")
        p.text(OHNE_F0)
    p.text(T("c und tan φ sind die Bemessungswerte der Schicht an der Sohle der Lamelle: "
             "drainiert c'_k / γ_c und tan φ'_k / γ_φ, undrainiert s_u,k / γ_cu und φ = 0, dort "
             "ohne Porenwasserdruck. Ohne Wand und Anker ist ΔR_d = 0."))
    if b.lasten:
        p.text(T("V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die "
                 "ständigen Lasten 1.0-fach und die veränderlichen γ_Q-fach, im Erdbeben "
                 "ψ_2-fach. Ist ein Gleitkörper ohne die veränderlichen ungünstiger, zählt dieser "
                 "Lastfall – alle zusammen oder keine, nach Vorgabe, nicht nachgeschlagen.")
               if beben else
               T("V ist alles, was auf einer Lamelle lastet: das Wasser über dem Gelände, die "
                 "ständigen Lasten 1.0-fach und die veränderlichen γ_Q-fach. Ist ein Gleitkörper "
                 "ohne die veränderlichen ungünstiger, zählt dieser Lastfall – alle zusammen oder "
                 "keine, nach Vorgabe, nicht nachgeschlagen."))
    if beben:
        _bebenansatz(p)
    _haltansatz(p, b.anker, b.waende)


def _kreisansatz(p: Protokoll, verfahren: Lamellenverfahren, beben: bool) -> None:
    """Die Formeln der Gleitkreise: was treibt und das gewählte Verfahren -- ``beben``: mit Erdbeben."""
    p.ansatz(r"E = \sum (G + V) \cdot \sin\alpha" + (r" + \sum A \cdot \frac{a_A}{R}" if beben else "")
             + r" + \sum H \cdot \frac{a}{R}",
             titel=T("Was den Gleitkörper längs der Gleitfläche treibt"),
             referenz=KAP_FELLENIUS, name="Treibende Kräfte eines Gleitkreises")
    if verfahren is Lamellenverfahren.BISHOP:
        p.ansatz(r"F = \frac{1}{E - \Delta R_d} \sum \frac{c \cdot \Delta x + (G + V - u \cdot "
                 r"\Delta x) \cdot \tan\varphi}{m_{\alpha}} \qquad m_{\alpha} = \cos\alpha \cdot "
                 r"\left(1 + \frac{\tan\varphi \cdot \tan\alpha}{F}\right)",
                 titel=T("Vereinfachtes Verfahren nach Bishop"), referenz=KAP_BISHOP,
                 name="Sicherheit eines Gleitkreises nach Bishop")
    else:
        quer = r" - A \cdot \sin\alpha" if beben else ""
        p.ansatz(r"F = \frac{1}{E - \Delta R_d} \sum \left[c \cdot \Delta l + \left((G + V) "
                 rf"\cdot \cos\alpha{quer} - u \cdot \Delta l\right) \cdot \tan\varphi\right] \qquad "
                 r"\Delta l = \frac{\Delta x}{\cos\alpha}",
                 titel=T("Schwedische Methode nach Fellenius"), referenz=KAP_FELLENIUS,
                 name="Sicherheit eines Gleitkreises nach Fellenius")


def _bebenansatz(p: Protokoll) -> None:
    """Wie das Erdbeben an einer Lamelle zählt -- einmal vor den Gleitkörpern."""
    p.ansatz(r"A = k_h \cdot G + k_h \cdot V_A", titel=T("Waagrechte Ersatzkraft einer Lamelle im"
                                                         " Erdbeben"),
             referenz=REFERENZ_GL_23, name="Ersatzkraft einer Lamelle im Erdbeben")
    p.text(T("Im Erdbeben rechnet jeder Gleitkörper zusätzlich so: jede Lamelle trägt waagrecht "
             "A, in der Richtung, in die er rutscht – k_h · G im Schwerpunkt ihres Bodens, k_h · "
             "V_A am Gelände, V_A die Lasten auf ihr ohne das Wasser über dem Gelände. Beim Kreis"
             " zählt ihr Moment um den Mittelpunkt, A · a_A / R. Bishop und Janbu halten jede "
             "Lamelle lotrecht im Gleichgewicht, dort treibt A nur; nach Fellenius zählt A auch "
             "quer zur Gleitfläche."))


def _haltansatz(p: Protokoll, anker: Sequence, waende: Sequence) -> None:
    """Wie Anker und Wände halten -- einmal vor den Gleitkörpern, wo es sie gibt."""
    if anker:
        p.ansatz(r"R_d = \gamma_A \cdot P_0 \le \frac{R_k}{\gamma_M}",
                 titel=T("Was ein Anker hält, wenn das Tragwerk versagt, ehe er ganz gedehnt ist"),
                 referenz=REFERENZ_ANKER, name="Tragwiderstand eines Ankers im Geländebruch")
        p.text(T("Je Meter Böschung zählt R_d / s, s der Abstand der Anker. Kreuzt die "
                 "Gleitfläche den Verankerungskörper, zählt die Kraft linear weniger, bis null an"
                 " seinem Ende ({REFERENZ_VERANKERUNG}). Ein Anker hält, was seine Kraft T am "
                 "Kopf vom Treiben abzieht: beim Kreis ihr Moment um den Mittelpunkt durch R, "
                 "nach Janbu ihre waagrechte Kraft und ihre lotrechte mal tan α. Die Reibung, die"
                 " sie quer zur Gleitfläche weckt, zählt nicht – nach Vorgabe, nicht "
                 "nachgeschlagen, auf der sicheren Seite.",
                 REFERENZ_VERANKERUNG=REFERENZ_VERANKERUNG))
    if waende:
        p.ansatz(r"p_d = \eta \cdot \frac{e_p - \max(0;\ e_a)}{\gamma_M}",
                 titel=T("Erdwiderstand vor einer Wand unter der Gleitfläche, je Meter"),
                 referenz=REFERENZ_ERDWIDERSTAND, name="Erdwiderstand vor einer Wand im Geländebruch")
        p.ansatz(r"\Delta R_d = \min(S_d;\ V_{Rd})",
                 titel=T("Was eine Wand hält: der kleinere Widerstand von Boden und Wand"),
                 referenz=REFERENZ_DUEBEL, name="Widerstand einer Wand im Geländebruch")
        p.text(T("Unter der Gleitfläche wirkt eine Wand wie ein Dübel, frei drehbar an ihr: S_d "
                 "ist ihr leichtester Bruch – sie dreht sich als Ganzes, knickt in einem Gelenk, "
                 "wo das Moment M_Rd erreicht, oder verschiebt sich. e_p und e_a nach Rankine, "
                 "ohne Wandreibung, mit γ_M = {GAMMA_M:.1f} und η = {ETA:.1f}, aus dem Boden auf "
                 "der Seite, auf die der Gleitkörper rutscht; die Tiefen zählen lotrecht ab dem "
                 "Gelände dort – nach Vorgabe, nicht nachgeschlagen. Mit langem Fuss und "
                 "gleichförmigem p_d ist S_d = √(2 · p_d · M_Rd), wie im Buch. Von Hand "
                 "eingegeben ist ΔR_d = R_d.", GAMMA_M=GAMMA_M, ETA=ETA))


def _haltetext(k: Gleitkoerper, h: Haltekraft) -> str:
    """Was eine Wand oder ein Anker dem Gleitkörper ``k`` entgegenhält, als Satz -- oder, warum nichts."""
    if isinstance(h, Ankerhalt):
        return _ankertext(k, h)
    return _wandtext(h)


def _ankertext(k: Gleitkoerper, h: Ankerhalt) -> str:
    """Was ein Anker hält: R_d, wo die Gleitfläche ihn kreuzt, welcher Teil zählt und ΔR_d."""
    a = h.anker
    if h.grund:
        return T("Der Anker {a.name} hält nichts: {h.grund}.", a=a, h=h)
    wo = (T("vor dem Verankerungskörper: es zählt die ganze Kraft") if h.anteil >= 1.0
          else T("im Verankerungskörper: es zählt der Anteil (L − c) / l_v = {h.anteil:.2f}", h=h))
    wie = T("ihr Moment um den Mittelpunkt durch R") if k.kreis else T("ihre Kraft waagrecht und "
                                                                    "lotrecht mal tan α")
    return (T("Der Anker {a.name}: R_d = min(γ_A · P_0; R_k / γ_M) = min({gamma_P:.1f}; "
              "{R_durch_gamma:.1f}) = {a.R_d:.1f} kN, je Meter R_d / s = {a.je_meter:.1f} kN/m."
              " Die Gleitfläche kreuzt ihn c = {h.c:.2f} m hinter dem Kopf, {wo}, T = {h.T:.1f} "
              "kN/m. Er hält ΔR_d = {delta_R} kN/m, {wie}.",
              a=a, gamma_P=a.gamma_A * a.P_0, R_durch_gamma=a.R_k / a.gamma_M, h=h, wo=wo,
              delta_R=_kn(h.delta_R), wie=wie))


def _wandtext(h: Wandhalt) -> str:
    """Was eine Wand hält: wo die Gleitfläche sie kreuzt, wie sie als Dübel bricht und ΔR_d."""
    w = h.wand
    if h.grund:
        return T("Die Wand {w.name} hält nichts: {h.grund}.", w=w, h=h)
    x, y = h.kreuzung
    kreuzt = (T("Die Wand {w.name}: die Gleitfläche kreuzt sie bei ({ort_x}; {ort_y}), "
                "{h.einbindung:.2f} m über ihrem Fuss", w=w, ort_x=ort(x), ort_y=ort(y), h=h))
    d = h.duebel
    if d is None:
        return T("{kreuzt}. Ihr Widerstand ist von Hand eingegeben: ΔR_d = R_d = {w.R_d:.1f} "
                 "kN/m.", kreuzt=kreuzt, w=w)
    tief = (T("{d.tiefe:.2f} m unter dem Gelände vor ihr", d=d) if d.tiefe >= 0.0
            else T("{hoehe:.2f} m über dem Gelände vor ihr", hoehe=-d.tiefe))
    if not d.linien:
        return T("{kreuzt}, {tief}. Sie {OHNE_BODEN}: ΔR_d = 0.", kreuzt=kreuzt, tief=tief,
                 OHNE_BODEN=OHNE_BODEN)
    return (T("{kreuzt}, {tief}. Als Dübel bricht sie am leichtesten so: sie {d.art}, S_d = "
              "{d.bruch.H:.1f} kN/m. Mit V_Rd = {w.V_Rd:.1f} kN/m hält sie ΔR_d = min(S_d; V_Rd) "
              "= {h.delta_R:.1f} kN/m.", kreuzt=kreuzt, tief=tief, d=d, w=w, h=h))


#: Wie viele Lastfälle, als Wort.
ZAHLWORT = {2: T("Zwei"), 3: T("Drei"), 4: T("Vier")}


def _lastfaelle(k: "Gleitergebnis", rechner: "Rechner") -> str:
    """
    Wie sicher der Gleitkörper in jedem Lastfall ist -- ohne und im
    Erdbeben, je mit und ohne die veränderlichen Lasten, wo es sie gibt --
    und welcher zählt: «Vier Lastfälle – ohne Erdbeben, mit den
    veränderlichen Lasten γ_Q-fach: F = 1.51; …».
    """
    namen = [rechner.lastfall(s.faktoren) for s in k.lastfaelle]
    zaehlt = next(n for n, s in zip(namen, k.lastfaelle) if s is k.bemessung)
    liste = verbunden([verbunden((n, f"F = {_f(s.F)}"), ": ")
                       for n, s in zip(namen, k.lastfaelle)], "; ")
    welcher = T("ungünstigere") if len(namen) == 2 else T("ungünstigste")
    return (T("{zahlwort} Lastfälle – {liste}. Es zählt der {welcher}, {zaehlt}; für ihn gelten "
              "die Zahlen hier.",
              zahlwort=ZAHLWORT[len(namen)], liste=liste, welcher=welcher, zaehlt=zaehlt))



def _lage(f: Gleitflaeche) -> str:
    """Wo die Gleitfläche liegt: Mittelpunkt und Radius des Kreises, die Punkte des Polygonzugs."""
    if isinstance(f, Gleitkreis):
        (xm, ym), r = f.mitte, f.r
        return T("Mittelpunkt bei x = {x} m, y = {y} m, Radius R = {r:.2f} m.",
                 x=ort(xm), y=ort(ym), r=r)
    return T("Der Polygonzug geht durch {punkte}, x und y in m.", punkte=punkte(f.punkte))


def _wasser(k: Gleitkoerper, w: Wasserdruck) -> str:
    """Was das Wasser an einem Ende des Gleitkörpers tut -- beim Kreis mit seinem Hebelarm."""
    am_ende, (_, y) = (T("Am linken Ende"), k.ein) if w.nach > 0 else (T("Am rechten Ende"), k.aus)
    if k.kreis:
        wie = T("Hebelarm um den Mittelpunkt a = {a} m", a=ort(k.hebel(w.ort, w.kraft)))
    elif w.nach * k.richtung > 0:
        wie = T("in die Richtung der Bewegung")
    else:
        wie = T("gegen die Richtung der Bewegung")
    wo = T("in einem Riss") if w.im_riss else T("über dem Gelände")
    # Es greift auf einem Drittel seiner Höhe an.
    return T("{am_ende} steht Wasser {wo}, {hoehe} m hoch über der Gleitfläche, und drückt "
             "waagrecht mit H = {w.H:.1f} kN/m, angreifend auf y = {y} m, {wie}.",
             am_ende=am_ende, wo=wo, hoehe=ort(3.0 * (w.y - y)), w=w, y=ort(w.y), wie=wie)


def _treibend(k: Gleitkoerper, beben: bool) -> str:
    """Woher die treibenden Kräfte kommen: aus welchen Spalten der Tabelle, und das Wasser."""
    if k.kreis:
        titel = T("Treibende Scherkräfte, Summe der Spalte (G + V) · sin α")
        if beben:
            titel = T("{titel} und der Spalte A · a_A / R", titel=titel)
        if k.wasserdruecke:
            titel = T("{titel}, dazu H · a / R des Wassers an den Enden", titel=titel)
        return titel
    titel = T("Treibende Kräfte, waagrecht, Summe der Spalte (G + V) · tan α")
    if beben:
        titel = T("{titel} und der Spalte A", titel=titel)
    if k.wasserdruecke:
        titel = T("{titel}, dazu H des Wassers an den Enden, gegen die Bewegung negativ",
                  titel=titel)
    return titel


def lamellentabelle(k: Gleitkoerper, s: Sicherheit) -> tuple:
    """
    Kopf und Zeilen der Lamellen: wo, wie breit und geneigt, was sie wiegen
    und tragen, die Festigkeit an ihrer Sohle -- V und u nur, wo es sie gibt,
    V mit den veränderlichen Lasten im Lastfall von ``s``, m_α nur bei
    Bishop, n_α nur bei Janbu; im Erdbeben dazu die Ersatzkraft A und, beim
    Kreis, was sie treibt. Die letzte Zeile summiert.
    """
    V = [l.V + s.faktoren.gamma_Q * l.Q for l in k.lamellen]
    beben = erdbebenkraefte(k, s.faktoren) if s.faktoren.erdbeben else []
    # Im Erdbeben: A je Lamelle und, beim Kreis, was A treibt -- nach Janbu ist das A selbst.
    bebenkopf = ([Mathe(r"A\ [\mathrm{kN/m}]")]
                 + ([Mathe(r"A \cdot a_A / R\ [\mathrm{kN/m}]")] if k.kreis else [])) if beben else []

    def bebenzellen(a: float, t: float) -> List[Zelle]:
        return [Mathe(fest(a, 1))] + ([Mathe(fest(t, 1))] if k.kreis else [])
    mit_v = any(v > 0.0 for v in V)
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
        T("Schicht"), Mathe(r"c\ [\mathrm{kPa}]"), Mathe(r"\tan\varphi"),
        *([Mathe(teiler)] if teiler else []),
        Mathe(rf"(G + V) \cdot {trieb}\ [\mathrm{{kN/m}}]"), *bebenkopf, Mathe(r"R_i\ [\mathrm{kN/m}]")]
    zeilen = []
    for i, (l, v, a) in enumerate(zip(k.lamellen, V, s.anteile), 1):
        zeilen.append([
            str(i), Mathe(fest(l.x, 2)), Mathe(fest(l.b, 2)),
            Mathe(fest(math.degrees(l.alpha), 1)), Mathe(fest(l.h, 2)), Mathe(fest(l.G, 1)),
            *([Mathe(fest(v, 1))] if mit_v else []),
            *([Mathe(fest(l.u, 1))] if mit_u else []),
            l.schicht.name, Mathe(fest(a.c, 1)), Mathe(fest(a.tan_phi, 3)),
            *([Mathe(fest(a.teiler, 3) + ("^{*}" if a.begrenzt else ""))] if teiler else []),
            Mathe(fest((l.G + v) * winkel(l.alpha), 1)),
            *(bebenzellen(*beben[i - 1]) if beben else []),
            Mathe(fest(a.R, 1) + (r"^{\dagger}" if a.zieht else ""))])
    leer = len(kopf) - 3 - len(bebenkopf)
    treibend = sum((l.G + v) * winkel(l.alpha) for l, v in zip(k.lamellen, V))
    summen = bebenzellen(sum(a for a, _ in beben), sum(t for _, t in beben)) if beben else []
    zeilen.append([Mathe(r"\sum"), *([""] * leer), Mathe(fest(treibend, 1)), *summen, Mathe(fest(s.R, 1))])
    return kopf, zeilen


def _grenzen(p: Protokoll, s: Sicherheit) -> None:
    """Was an den Grenzen der Formeln geschah -- und wie Bishop und Janbu ihr F fanden."""
    janbu = s.verfahren is Lamellenverfahren.JANBU
    # Ohne Schritte treibt nichts, oder Wände und Anker halten allein: gesucht wurde kein F.
    if s.verfahren is not Lamellenverfahren.FELLENIUS and s.schritte:
        folge = ", ".join(f"{F:.4f}" for F in s.schritte[1:])
        beginn = (T("Janbu beginnt mit n_α = 1, F = {s.schritte[0]:.4f},", s=s) if janbu
                  else T("Bishop beginnt mit F = {s.schritte[0]:.4f} nach Fellenius", s=s))
        p.text(T("{beginn} und setzt ein, bis sich F um weniger als 0.0001 ändert: {folge}.",
                 beginn=beginn, folge=folge))
        if not s.gefunden:
            p.warnung(T("{s.verfahren.beschriftung} hat nach 100 Schritten kein festes F gefunden"
                        " – die letzte Zahl gilt.", s=s))
    gehoben = begrenzte(s)
    if gehoben:
        zeichen = "n_α" if janbu else "m_α"
        p.hinweis(T("In {_lamellen_gehoben} fiele {zeichen} unter {TEILER_MIN:.1f}: die "
                    "Gleitfläche steigt dort steil an, und die Lamelle trüge rechnerisch zu viel."
                    " Dort zählt {zeichen} = {TEILER_MIN:.1f} (mit * markiert) – nach Vorgabe, "
                    "nicht nachgeschlagen, auf der sicheren Seite.",
                    _lamellen_gehoben=_lamellen(gehoben), zeichen=zeichen, TEILER_MIN=TEILER_MIN))
    zug = ziehende(s)
    if zug:
        p.hinweis(T("In {_lamellen_zug} fällt die Gleitfläche so steil ab, dass n_α unter "
                    "{TEILER_MIN:.1f} fiele, und die Lamelle zöge rechnerisch an der Gleitfläche."
                    " Zug hält der Boden nicht: dort zählt nur, was ihr Gewicht an der "
                    "Gleitfläche hält, R_i = F · (G + V) / (sin α · cos α) (mit † markiert) – "
                    "nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite.",
                    _lamellen_zug=_lamellen(zug), TEILER_MIN=TEILER_MIN))
    ohne = ohne_reibung(s)
    if ohne:
        p.hinweis(T("In {lamellen} drückt das Porenwasser stärker, als die Lamelle auf die "
                    "Gleitfläche drückt: dort zählt keine Reibung.", lamellen=_lamellen(ohne)))


def _lamellen(nummern: List[int]) -> str:
    """«Lamelle 3» oder «den Lamellen 1, 2 und 7»."""
    if len(nummern) == 1:
        return T("Lamelle {nummern[0]}", nummern=nummern)
    return T("den Lamellen {nummern}", nummern=aufgezaehlt([str(n) for n in nummern]))


def _auskunft(k: "Gleitergebnis", veraenderliche: bool) -> str:
    """
    Was F mit charakteristischen Werten ist und, beim Kreis, nach dem
    anderen Verfahren -- zur Auskunft. Im Erdbeben bleiben die Lasten, wie
    sie im Nachweis zählen.
    """
    s, c, v = k.bemessung, k.charakteristisch, k.vergleich
    anderes = (T("; mit Bemessungswerten nach {v.verfahren.beschriftung} F = {F}", v=v, F=_f(v.F))
               if v is not None else "")
    beben = s.faktoren.erdbeben
    wie = verbunden([s.verfahren.beschriftung,
                     *([T("im Erdbeben, die Lasten wie im Nachweis")] if beben else []),
                     *([T("Wände und Anker wie im Nachweis")] if k.halt else [])], ", ")
    werte = dict(F=_f(c.F), wie=wie, anderes=anderes)
    if veraenderliche and not beben:
        return T("Zur Auskunft: mit charakteristischen Werten der Festigkeit und der Lasten "
                 "F = {F} ({wie}){anderes}.", **werte)
    return T("Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} ({wie}){anderes}.",
             **werte)


def _f(F: float) -> str:
    return "∞" if math.isinf(F) else f"{F:.2f}"


def _kn(kraft: float) -> str:
    """Eine Kraft in kN/m auf eine Stelle, mit echtem Minus."""
    return f"{kraft:.1f}".replace("-", "−")
