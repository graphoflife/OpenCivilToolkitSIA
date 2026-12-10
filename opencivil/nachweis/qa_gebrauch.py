"""
opencivil/nachweis/qa_gebrauch.py -- Gebrauchsnachweise des gezeichneten Querschnitts.

VERANTWORTUNG:
Was die Platte unter Gebrauchslast nachweist, am gezeichneten Querschnitt:

* die Stahlspannung -- unter quasi-staendiger Einwirkung aus der Rissbreite
  begrenzt, unter haeufiger gegen das Fliessen: derselbe Nachweis wie bei
  der Platte (:class:`~opencivil.nachweis.spannungsbegrenzung.Spannungsbegrenzung`),
  hier mit den Staeben als Stellen (:class:`AnalyseStellen`);
* die Zwaengung auf Normalkraft, am ganzen Querschnitt
  (:class:`RissnormalkraftQA`), und auf Biegung, je Richtung
  (:class:`ZwaengungBiegungQA`).

Die Grenzen sind die der Platte, aus denselben Funktionen
(:func:`~opencivil.nachweis.mindestbewehrung.zulaessige_stahlspannung`,
``f_yd - 80 N/mm²``), und die Woerter, unter denen die Stahlspannungen
erscheinen, aus denselben Grenzen (:mod:`~opencivil.nachweis.spannungsbegrenzung`).
Anders ist, woran sie gemessen werden.

JE STAB:
Die Platte haelt je Lage den dicksten Stab gegen die Rissbreite. Hier haelt
jeder gezogene Stab gegen seine eigene Grenze, und massgebend ist der
kleinste Erfuellungsgrad (Benutzer, 2026-10-15) -- wie ein Stab zu seiner
Grenze kommt, steht in :mod:`opencivil.nachweis.stabgrenzen`, wie die Ebene
unter Gebrauchslast gefunden wird, in :mod:`opencivil.nachweis.gebrauchsebene`.

ZWAENGUNG AUF NORMALKRAFT:
Es reisst der ganze Querschnitt, und die Bewehrung muss aufnehmen, was der
Beton dabei abgibt (Benutzer, 2026-10-15)::

    t        = min(b; h)                  kleinere Abmessung des Betons,
                                          wahlweise hoechstens 500 mm
    k_t      = 1 / (1 + 0.5 · t)
    N_Riss   = Σ A_c · k_t · f_ctm        je Beton
    N_s,adm  = Σ A_s,i · sigma_s,adm,i   >=  N_Riss

Bei der Platte nimmt jede Lage die Haelfte -- zusammen derselbe Gedanke.
Mit der Begrenzung fuer massige Bauteile zaehlt nur der Beton bis 250 mm vom
Rand, und ``t`` ist hoechstens 500 mm (SIA 262:2025, 4.4.2.3.7): unter
zentrischem Zug sind alle Raender gezogen (:mod:`opencivil.querschnitt.randzone`).
Bis 2026-11-14 begrenzte der Schalter nur ``t`` und liess die ganze Flaeche
stehen -- er verlangte damit mehr Bewehrung statt weniger.

ZWAENGUNG AUF BIEGUNG:
Je Richtung wie das sproede Versagen: dasselbe Rissmoment
(:func:`~opencivil.nachweis.rissgroessen.rissmoment`), gehalten gegen
das Moment, bei dem der erste gezogene Stab sein ``sigma_s,adm`` erreicht --
am gerissenen Querschnitt, praezise, ohne Normalkraft, mit eigenem φ
(Benutzer, 2026-10-15; bis 2026-11-25 elastisch). Die Platte rechnet dasselbe von Hand, mit dem
Hebelarm ``d - x/3`` und ohne die gedrueckte Bewehrung; hier wirkt sie mit.

DIE NORM:
Beide Zwaengungen begrenzen die Rissbreite beim Erreichen von ``f_ct,eff``
(SIA 262:2025, 4.4.2.3.4, Tabelle 17, Zeile 2); gerechnet wird gerissen,
ohne Zug im Beton (4.1.4.1.4), und praezise mit der Parabel -- bis
2026-11-25 linear, «elastisch». ``t`` ist nach 4.4.1.3 die
kleinste Abmessung des Zuggurts, bei Rechtecken unter Biegung ``h/3``.

NACH VORGABE, IN SIA 262:2025 NICHT GEFUNDEN:
``t`` aus dem umschreibenden Rechteck auch bei anderen Formen als dem
Rechteck, die Grenze je Stab und der fiktive Durchmesser. Siehe
``notizbuch/Notizen/TODO.md``.

EINHEITEN:
SI-Basis wie im ganzen Querschnittsmodul; die Zeichnung in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Dict, List, Optional, Sequence, Tuple, Type

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben
from opencivil.core.nachweis import NICHT_FUEHRBAR, Ausgang, Fallausgang, Vergleich, grad_def
from opencivil.core.einheiten import MM, Groesse, fest
from opencivil.core.latex import Mathe, angabe, bedingung, vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.suche import illinois
from opencivil.core.wert import Wert, kennung_aus
from opencivil.material.basis import Baustoff, mit_index
from opencivil.nachweis.gebrauchsebene import (
    Gebrauchsebene, gebrauchsebene, protokoll_ebene, verfahren_der_ebene,
)
from opencivil.nachweis.mindestbewehrung import (
    REFERENZ_DICKE, REFERENZ_RANDZONE, REFERENZ_RISSBREITE, REFERENZ_TABELLE, Biegezwang,
    Normalzwang,
)
from opencivil.nachweis.querschnittsloeser import VERFEHLTE_EBENE
from opencivil.nachweis.rechenwahl import protokoll_gesetze_nach_wahl, protokoll_rechenwahl
from opencivil.nachweis.richtungsnachweise import Richtungsnachweis, grade_je_seite
from opencivil.querschnitt.gesetzwahl import Rechenwahl
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.rissgroessen import (
    DICKENGRENZE, beiwert_dicke, bruttoquerschnitt, protokoll_rissmoment,
    protokoll_spannung_ungerissen, protokoll_zugfestigkeit, rissaktive_dicke, rissbezuege,
    rissmoment,
)
from opencivil.nachweis.schiefe_biegung import protokoll_dehnungsebene
from opencivil.nachweis.spannungsbegrenzung import VORGABE, Fallergebnis, Stahlspannungsort
from opencivil.nachweis.spannungsgrenzen import (
    Grenzen, Spannungsgrenze, Stahlzustand, Stelle,
)
from opencivil.nachweis.stabgrenzen import (
    GRENZE_JE_STAB, Stabangabe, grenzen_aus_rissbreite, protokoll_rissbreitengrenzen,
    stabangaben,
)
from opencivil.querschnitt import geometrie as geo
from opencivil.querschnitt.analyse import Lastfall, Querschnittsanalyse
from opencivil.querschnitt.interaktion import Querschnitt
from opencivil.querschnitt.randzone import flaechen_am_rand
from opencivil.querschnitt.zugseite import Zugseite

#: Wann das Moment der Zwaengung auf Biegung gefunden ist: wie nahe der
#: erste gezogene Stab seiner Grenze kommen muss, als Teil von ihr.
GRENZ_SCHRANKE = 1e-7


# ===========================================================================
# Stahlspannung
# ===========================================================================


@dataclass(frozen=True)
class _Analysezustand(Stahlzustand):
    """Dazu der Querschnitt nach der Wahl und je Stab seine Angaben."""

    querschnitt: Querschnitt
    staebe: Tuple[Stabangabe, ...]


class AnalyseStellen(Stahlspannungsort):
    """
    Der gezeichnete Querschnitt fuer die Stahlspannung
    (:class:`~opencivil.nachweis.spannungsbegrenzung.Spannungsbegrenzung`):
    Stellen sind seine Staebe, und jeder gezogene haelt gegen seine eigene
    Grenze (siehe Dateikopf). Die Ebene eines Lastfalls traegt N, M_y und M_z
    mit gedrehter Nulllinie (:func:`~opencivil.nachweis.gebrauchsebene.gebrauchsebene`);
    «einachsig» bleibt sie waagrecht.
    """

    messung = ("Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen "
               "Zug auf (SIA 262:2025, 4.1.4.1.4), die Bewehrung wirkt auf Zug und "
               "auf Druck. Jeder gezogene "
               "Stab hält gegen seine Grenze; massgebend ist der mit dem kleinsten "
               "Erfüllungsgrad.")
    regel_der_rissbreite = GRENZE_JE_STAB

    def __init__(self, analyse: Querschnittsanalyse) -> None:
        self.analyse = analyse
        self.name = analyse.name
        self.abschnitt = analyse.abschnitt
        self.baustoffe = tuple(analyse.baustoffe)

    def basis(self, grenze: Type[Spannungsgrenze]) -> str:
        return f"{self.analyse.id}.nachweis.{grenze.idteil}"

    def bezuege(self, wahl: Rechenwahl) -> List[Eingabebezug]:
        return self.analyse.grundbezuege()

    def zustand(self, e: Eingaben, wahl: Rechenwahl) -> _Analysezustand:
        a = self.analyse
        q, herkunft, _ = a.querschnitt(e.si_nach_id(), wahl)
        staebe = tuple(stabangaben(a, q, herkunft))
        stellen = []
        for s in staebe:
            E_s = a.kennwert(e, s.stahl, "E_s")
            stellen.append(Stelle(stahl=s.stahl, E_s=E_s,
                                  eps_y=abs(a.kennwert(e, s.stahl, wahl.satz(s.stahl).stahl)) / E_s))
        return _Analysezustand(
            stellen=tuple(stellen), staehle=tuple({s.stahl.id: s.stahl for s in staebe}.values()),
            querschnitt=q, staebe=staebe)

    def aus_rissbreite(self, zustand: _Analysezustand, e: Eingaben, p: Protokoll,
                       anforderung: Rissanforderung, basis: str) -> Grenzen:
        grenzen = grenzen_aus_rissbreite(self.analyse, e, zustand.staebe, anforderung)
        protokoll_rissbreitengrenzen(p, e, self.analyse, zustand.staebe, grenzen, anforderung,
                                     basis)
        return grenzen

    def ebene(self, zustand: _Analysezustand, fall: Lastfall) -> Gebrauchsebene:
        return gebrauchsebene(zustand.querschnitt, N=fall.N, M_y=fall.M_y, M_z=fall.M_z,
                              biegung=self.analyse.biegung)

    def keine_ebene(self, fall: Lastfall) -> str:
        momente = ", ".join(f"M_{a} = {m / 1e3:.1f} kNm"
                            for a, m in self.analyse.biegung.momente(fall.M_y, fall.M_z))
        return f"Keine Dehnungsebene für N = {fall.N / 1e3:.1f} kN, {momente} → nicht aufnehmbar."

    def begruendung(self, zustand: _Analysezustand, erg: Fallergebnis) -> str:
        return f"{zustand.staebe[erg.stelle].element.name}: {erg.satz}"

    def dehnungsgrenze(self, basis: str, werte: Zwischenwerte, erg: Fallergebnis) -> Wert:
        return werte.dehnung("eps_s_adm", r"\varepsilon_{s,adm}", erg.eps_s_adm, "Widerstand")

    def protokoll_gesetze(self, p: Protokoll, e: Eingaben, zustand: _Analysezustand,
                          wahl: Rechenwahl, basis: str) -> None:
        protokoll_gesetze_nach_wahl(p, e, self.analyse, wahl, basis,
                                    titel="Werkstoffgesetze im Gebrauchszustand")

    def protokoll_verfahren(self, p: Protokoll, zustand: _Analysezustand,
                            wahl: Rechenwahl) -> None:
        protokoll_dehnungsebene(p)
        p.erklaerung(verfahren_der_ebene(zustand.querschnitt, self.analyse.biegung))
        p.erklaerung(VERFEHLTE_EBENE)
        glieder_im_gleichgewicht(p, self.analyse)

    def protokoll_einwirkung(self, p: Protokoll, fall: Lastfall, index: str) -> None:
        teile = [rf"N_{{Ed,{index}}} = {fest(fall.N / 1e3, 1)}\ \mathrm{{kN}}"] + [
            rf"M_{{{a},Ed,{index}}} = {fest(m / 1e3, 1)}\ \mathrm{{kNm}}"
            for a, m in self.analyse.biegung.momente(fall.M_y, fall.M_z)]
        p.gleichung(r" \qquad ".join(teile), titel="Einwirkung")

    def protokoll_ebene(self, p: Protokoll, werte: Zwischenwerte, zustand: _Analysezustand,
                        grenzen: Grenzen, erg: Fallergebnis) -> None:
        protokoll_ebene(p, werte, erg.ebene, self.analyse.biegung)
        if erg.eps_s <= 0.0:
            p.text("Kein Stab ist gezogen – es gibt keine Zugspannung zu begrenzen.")
            return
        _tabelle_gezogen(p, zustand.staebe, grenzen, erg.ebene)
        p.text(f"Massgebend: {zustand.staebe[erg.stelle].ort}.")


#: Wo die Norm den Spannstahl in der Rissbreite mitzaehlen laesst: sein
#: Spannungszuwachs gegen die zulaessige Stahlspannung, seine Spannung
#: gegen f_pd.
REFERENZ_SPANNSTAHL = "SIA 262:2025, 4.4.2.3.10"


def _namen(analyse: Querschnittsanalyse) -> str:
    return ", ".join(g.name for g in analyse.spannglieder)


def glieder_im_gleichgewicht(p: Protokoll, analyse: Querschnittsanalyse) -> None:
    """
    Was eine Stahlspannung ueber die Spannglieder sagt: sie tragen im
    Gleichgewicht mit, geprueft wird nur der Betonstahl -- grau, denn es
    fehlt etwas, nichts ist falsch.
    """
    if analyse.spannglieder:
        p.hinweis(f"{_namen(analyse)}: im Gleichgewicht mit ihrer Kraft gerechnet. Wie weit "
                  f"ihre Spannung dabei zunimmt, prüft das Werkzeug noch nicht – mitzählen "
                  f"darf der Spannstahl, solange sein Zuwachs unter der zulässigen "
                  f"Stahlspannung und σ_p unter f_pd bleibt ({REFERENZ_SPANNSTAHL}).")


def _tabelle_gezogen(p: Protokoll, staebe: Sequence[Stabangabe], grenzen: Grenzen,
                     ebene: Gebrauchsebene) -> None:
    """
    Je Element mit gezogenen Staeben der unguenstigste: Dehnung, Spannung,
    Grenze -- bei einer verschmierten Linie das Stueck, das seiner Grenze
    am naechsten kommt.
    """
    je_element: Dict[str, int] = {}
    for i in grenzen.gezogen(ebene.eps_s):
        kennung = staebe[i].element.kennung
        bisher = je_element.get(kennung)
        if bisher is None or (ebene.sigma_s[i] / grenzen.sigma(i)
                              > ebene.sigma_s[bisher] / grenzen.sigma(bisher)):
            je_element[kennung] = i
    zeilen = [[staebe[i].element.name, Mathe(fest(ebene.eps_s[i] * 1e3, 3)),
               Mathe(fest(ebene.sigma_s[i] / 1e6, 0)),
               Mathe(fest(grenzen.sigma(i) / 1e6, 0))]
              for i in je_element.values()]
    p.tabelle(kopf=["Element", Mathe(r"\varepsilon_s\ [‰]"),
                    Mathe(r"\sigma_s\ [\mathrm{N/mm^2}]"),
                    Mathe(r"\sigma_{s,adm}\ [\mathrm{N/mm^2}]")],
              zeilen=zeilen, titel="Gezogene Bewehrung, je Element der ungünstigste Stab",
              ausrichtung="lrrr")


# ===========================================================================
# Zwaengung auf Normalkraft
# ===========================================================================


#: Was die Begrenzung fuer massige Bauteile aendert -- im Bericht.
RANDZONE = (
    "Massiges Bauteil: es wirkt nur der Beton bis 250 mm vom Rand mit, und "
    "k_t gilt für höchstens 500 mm (SIA 262:2025, 4.4.2.3.7). Unter "
    "zentrischem Zug sind alle Ränder gezogen, auch die einer Aussparung; wo "
    "zwei Betone aneinandergrenzen, ist kein Rand.")


def betonflaechen(analyse: Querschnittsanalyse,
                  randzone: Optional[float] = None) -> List[Tuple[Baustoff, float]]:
    """
    Die Flaeche jedes Betons, in m² -- ein Polygon zaehlt fuer seinen Beton
    und wird dem abgezogen, in dem es liegt, wie in der Interaktion. Mit
    ``randzone`` (in m) nur der Beton bis zu diesem Abstand vom Rand des
    Bauteils (:func:`~opencivil.querschnitt.randzone.flaechen_am_rand`).
    """
    flaechen: Dict[str, List] = {}
    if randzone is not None:
        am_rand = flaechen_am_rand([f.punkte for f in analyse.flaechen], analyse.eltern,
                                   [f.stoff is not None for f in analyse.flaechen],
                                   randzone * 1e3)
        for f, A in zip(analyse.flaechen, am_rand):
            if f.stoff is not None:
                flaechen.setdefault(f.stoff.id, [f.stoff, 0.0])[1] += A * 1e-6
        return [(stoff, A) for stoff, A in flaechen.values() if A > 0.0]
    for i, f in enumerate(analyse.flaechen):
        A = abs(geo.flaechenwerte(f.punkte).A) * 1e-6
        eltern = analyse.eltern[i]
        fremd = analyse.flaechen[eltern].stoff if eltern is not None else None
        for stoff, vorzeichen in ((f.stoff, 1.0), (fremd, -1.0)):
            if stoff is not None:
                flaechen.setdefault(stoff.id, [stoff, 0.0])[1] += vorzeichen * A
    return [(stoff, A) for stoff, A in flaechen.values() if A > 0.0]


#: Wie dick der gezeichnete Querschnitt unter Zug reisst -- im Bericht.
RISSAKTIVE_DICKE = (
    "Die rissaktive Dicke t ist die kleinere Abmessung des umschreibenden "
    "Rechtecks. Die Norm nimmt die kleinste Abmessung des gezogenen Teils: "
    "bei einem Rechteck dasselbe, bei anderen Formen ist es eine Annahme.")


def risskraft_des_querschnitts(p: Protokoll, e: Eingaben, werte: Zwischenwerte,
                               analyse: Querschnittsanalyse, *, begrenzt: bool,
                               referenz: str) -> Wert:
    """
    Rissaktive Dicke, wirksame Zugfestigkeit je Beton und die Risskraft des
    ganzen Querschnitts, hergeleitet -- fuer die Zwaengung auf Normalkraft und
    das sproede Versagen unter Zug
    (:class:`~opencivil.nachweis.sproedes_versagen_zug.SproedesVersagenZugQA`).
    ``begrenzt`` laesst bei massigen Bauteilen nur den Beton am Rand
    mitwirken; ``referenz`` steht an der Risskraft.
    """
    ecken = analyse.beton_ecken
    b = (max(pt[0] for pt, _ in ecken) - min(pt[0] for pt, _ in ecken)) * 1e-3
    h = (max(pt[1] for pt, _ in ecken) - min(pt[1] for pt, _ in ecken)) * 1e-3
    grenze = ""
    if begrenzt:
        grenze = Groesse.aus_si(DICKENGRENZE, MM).als_latex(0) + r";\ "
    t = werte.laenge("t", "t", rissaktive_dicke(h=h, b=b, zug=True, begrenzt=begrenzt))
    p.formel(t, rf"\min\left[{grenze}@b;\ @h\right]",
             {"b": werte.laenge("b", "b", b, "Ausdehnung des Betons in y"),
              "h": werte.laenge("h", "h", h, "Ausdehnung des Betons in z")},
             titel=("Rissaktive Dicke: die kleinere Abmessung, höchstens 500 mm"
                    if begrenzt else "Rissaktive Dicke: die kleinere Abmessung"),
             name="Rissaktive Dicke des gezeichneten Querschnitts",
             referenz=REFERENZ_RANDZONE if begrenzt else REFERENZ_DICKE)
    k_t = beiwert_dicke(t.groesse.si)
    flaechen = betonflaechen(analyse)
    am_rand = (betonflaechen(analyse, randzone=DICKENGRENZE / 2.0) if begrenzt else flaechen)
    # Erst ein Querschnitt, der irgendwo mehr als 250 mm vom Rand reicht, ist massig.
    massig = sum(A for _, A in am_rand) < sum(A for _, A in flaechen) * (1.0 - 1e-9)
    if massig:
        p.erklaerung(RANDZONE)
    glieder = []
    for stoff, A_c in am_rand if massig else flaechen:
        unter = Zwischenwerte(f"{werte.basis}.{kennung_aus(stoff.id)}")
        f_ctm = e[stoff.eingabename("f_ctm")]
        f_ct_eff = protokoll_zugfestigkeit(
            p, unter, k_t=k_t, f_ct_eff=k_t * abs(f_ctm.groesse.si), h=t, f_ctm=f_ctm,
            teiler=1, titel=f"Beiwert für die rissaktive Dicke, {stoff.name}")
        flaeche = (unter.flaeche("A_c_eff", mit_index("A_{c,eff}", stoff.symbol_index), A_c,
                                 f"Betonfläche bis 250 mm vom Rand, {stoff.name}")
                   if massig else
                   unter.flaeche("A_c", mit_index("A_c", stoff.symbol_index), A_c,
                                 f"Betonfläche {stoff.name}"))
        glieder.append((flaeche, f_ct_eff))
    N_Riss = werte.kraft("N_Riss", "N_{Riss}",
                         sum(A.groesse.si * f.groesse.si for A, f in glieder), "Einwirkung")
    p.formel(N_Riss, " + ".join(f"@A{i} \\cdot @f{i}" for i in range(len(glieder))),
             {**{f"A{i}": A for i, (A, _) in enumerate(glieder)},
              **{f"f{i}": f for i, (_, f) in enumerate(glieder)}},
             titel="Risskraft des ganzen Querschnitts",
             name="Risskraft des ganzen Querschnitts", referenz=referenz)
    return N_Riss


class RissnormalkraftQA(Normalzwang):
    """Der ganze Querschnitt reisst: seine Risskraft gegen alle Staebe zusammen."""

    def __init__(self, analyse: Querschnittsanalyse, *, anforderung: Rissanforderung,
                 begrenzt: bool) -> None:
        self.analyse = analyse
        self.anforderung = anforderung
        self.begrenzt = begrenzt
        basis = f"{analyse.id}.nachweis.rissnormalkraft"
        self.d_grad = grad_def(f"{basis}.erfuellungsgrad", rf"\alpha_{{eff,{self.KUERZEL}}}",
                               f"Erfüllungsgrad {self.BENENNUNG} – ganzer Querschnitt",
                               self.REFERENZ)
        super().__init__(basis, ausgaben=[self.d_grad], bezuege=analyse.grundbezuege(),
                         titel=f"{self.THEMA} – {analyse.name}",
                         referenz=self.REFERENZ, abschnitt=analyse.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll):
        a = self.analyse
        werte = Zwischenwerte(self.id)
        p.titel(self.THEMA)
        p.erklaerung(self.EINLEITUNG)
        p.erklaerung(
            "Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe teilen "
            "sich seine Risskraft, jeder bis zu seiner zulässigen Spannung. "
            + RISSAKTIVE_DICKE)
        if a.spannglieder:
            p.hinweis(f"{_namen(a)}: hier nicht mitgezählt – N_Riss gilt ohne Vorspannung, "
                      f"N_s,adm nur mit dem Betonstahl. Den Spannstahl mitzuzählen liesse "
                      f"{REFERENZ_SPANNSTAHL} zu; das Werkzeug tut es noch nicht.")
        N_Riss = risskraft_des_querschnitts(p, e, werte, a, begrenzt=self.begrenzt,
                                            referenz=REFERENZ_RISSBREITE)

        q, herkunft, _ = a.querschnitt(e.si_nach_id(), VORGABE)
        staebe = stabangaben(a, q, herkunft)
        if not staebe:
            p.text("Ohne Betonstahl → kein Nachweis.")
            return self._ergebnis(NICHT_FUEHRBAR, "Ohne Betonstahl → kein Nachweis.")
        grenzen = grenzen_aus_rissbreite(a, e, staebe, self.anforderung)
        protokoll_rissbreitengrenzen(p, e, a, staebe, grenzen, self.anforderung, self.id)
        mehrere = len(grenzen.gruppen) > 1
        glieder = []
        for nummer, gruppe in enumerate(grenzen.gruppen, start=1):
            A_s = werte.flaeche(f"A_s{nummer}" if mehrere else "A_s",
                                rf"A_{{s,{nummer}}}" if mehrere else "A_s",
                                sum(staebe[i].flaeche for i in gruppe.stellen))
            glieder.append((A_s, gruppe.wert))
        N_s_adm_si = sum(A.groesse.si * s.groesse.si for A, s in glieder)
        N_s_adm = werte.kraft("N_s_adm", r"N_{s,adm}", N_s_adm_si, "Widerstand")
        v = Vergleich(N_Riss, N_s_adm)
        p.formel(N_s_adm, " + ".join(f"@A{i} \\cdot @s{i}" for i in range(len(glieder))),
                 {**{f"A{i}": A for i, (A, _) in enumerate(glieder)},
                  **{f"s{i}": s for i, (_, s) in enumerate(glieder)}},
                 titel="Aufnehmbare Risskraft", name="Aufnehmbare Risskraft",
                 referenz=REFERENZ_TABELLE,
                 nachsatz=vergleich(r"\ge", angabe(N_Riss), v.erfuellt))
        v.zeile(p, self.d_grad)
        return self._ergebnis(
            v, f"N_s,adm = {N_s_adm_si / 1e3:.1f} kN {'≥' if v.erfuellt else '<'} "
               f"N_Riss = {N_Riss.groesse.si / 1e3:.1f} kN.")

    def _ergebnis(self, ausgang: Ausgang, begruendung: str) -> Ausfuehrung:
        return Ausfuehrung({}, [self.urteil(self.d_grad, "ganzer Querschnitt", ausgang,
                                            begruendung)])


# ===========================================================================
# Zwaengung auf Biegung
# ===========================================================================


class ZwaengungBiegungQA(Biegezwang, Richtungsnachweis):
    """
    Je Richtung das Rissmoment gegen das Moment, bei dem der erste gezogene
    Stab sein ``sigma_s,adm`` erreicht.
    """

    def __init__(self, analyse: Querschnittsanalyse, *, anforderung: Rissanforderung,
                 kriechzahl: float) -> None:
        self.analyse = analyse
        self.anforderung = anforderung
        self.wahl = replace(VORGABE, kriechzahl=kriechzahl)
        basis = f"{analyse.id}.nachweis.zwang_biegung"
        self.d_ausnutzung = grade_je_seite(basis, self.KUERZEL,
                                           f"Erfüllungsgrad {self.BENENNUNG}", self.REFERENZ,
                                           analyse)
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         bezuege=analyse.grundbezuege() + rissbezuege(analyse),
                         titel=f"{self.THEMA} – {analyse.name}",
                         referenz=self.REFERENZ, abschnitt=analyse.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll):
        a = self.analyse
        q, herkunft, _ = a.querschnitt(e.si_nach_id(), self.wahl)
        staebe = stabangaben(a, q, herkunft)
        self._protokoll_ansatz(p, e)
        grenzen = grenzen_aus_rissbreite(a, e, staebe, self.anforderung)
        protokoll_rissbreitengrenzen(p, e, a, staebe, grenzen, self.anforderung, self.id)
        protokoll_dehnungsebene(p)
        p.erklaerung(verfahren_der_ebene(q, self.analyse.biegung))

        brutto = bruttoquerschnitt(a, e.si_nach_id())

        def eine_seite(seite: Zugseite) -> Optional[Fallausgang]:
            name, (M_y, M_z) = seite.beschriftung, seite.moment
            d_grad = self.d_ausnutzung[name]
            werte = Zwischenwerte(f"{self.id}.{kennung_aus(name)}")
            riss = rissmoment(brutto, M_y, M_z)
            gefunden = self._an_der_grenze(q, staebe, grenzen, M_y, M_z, riss.M_Riss)
            if gefunden is None:
                return None
            M_s_adm_si, ebene, stab = gefunden
            M_Riss = protokoll_rissmoment(p, e, a, werte, brutto, riss, M_y, M_z,
                                          referenz=self.REFERENZ)
            M_s_adm = werte.moment("M_s_adm", r"M_{s,adm}", M_s_adm_si, "Widerstand")
            p.wert(M_s_adm, titel="Moment, bei dem der erste gezogene Stab σ_s,adm erreicht")
            protokoll_ebene(p, werte, ebene, self.analyse.biegung)
            gruppe = grenzen.gruppe(stab)
            sigma_s = werte.spannung("sigma_s", r"\sigma_s", ebene.sigma_s[stab])
            p.gleichung(rf"{angabe(sigma_s)} = {angabe(gruppe.wert)}",
                        titel=f"An der Grenze: {staebe[stab].ort}")
            v = Vergleich(M_Riss, M_s_adm)
            p.gleichung(bedingung(angabe(M_s_adm), r"\ge", angabe(M_Riss), v.erfuellt),
                        titel=self.THEMA)
            v.zeile(p, d_grad)
            return Fallausgang(ausgang=v, begruendung=(
                f"{staebe[stab].element.name} erreicht σ_s,adm = "
                f"{gruppe.sigma / 1e6:.0f} N/mm² bei M_s,adm = "
                f"{M_s_adm_si / 1e3:.1f} kNm {'≥' if v.erfuellt else '<'} "
                f"M_Riss = {riss.M_Riss / 1e3:.1f} kNm."))

        return self.je_seite(p, eine_seite)

    def _an_der_grenze(self, q: Querschnitt, staebe: Sequence[Stabangabe], grenzen: Grenzen,
                       M_y: float, M_z: float, M_start: float
                       ) -> Optional[Tuple[float, Gebrauchsebene, int]]:
        """
        Das Moment ohne Normalkraft, bei dem der erste gezogene Stab seine
        Grenze erreicht -- samt Ebene und Stab. ``None``, wo auf der gezogenen
        Seite des Schwerpunkts kein Stab liegt.

        Bleibt alles linear, ist es ein Dreisatz: die Spannungen wachsen mit
        dem Moment. Gerechnet wird darum bei ``M_start`` und beim
        gedreisatzten Moment; stimmt es dort nicht, weil der Beton ueber
        ``f_ck`` kommt, sucht Illinois weiter. Eine Ebene, die sich nicht
        findet, liegt jenseits der Grenze: der Stahl fliesst dort laengst.
        """
        neigung: List[Optional[float]] = [None]

        def auswertung(M: float):
            # Linear bleibt die Neigung beim Dreisatz dieselbe: von ihr aus.
            ebene = gebrauchsebene(q, N=0.0, M_y=M * M_y, M_z=M * M_z,
                                   biegung=self.analyse.biegung, start=neigung[0])
            if ebene.konvergiert:
                neigung[0] = ebene.psi
            if not ebene.konvergiert:
                return 1.0, (M, ebene, -1)
            anteile = [(ebene.sigma_s[i] / grenzen.sigma(i), i)
                       for i in grenzen.gezogen(ebene.eps_s)]
            anteil, i = max(anteile) if anteile else (0.0, -1)
            return anteil - 1.0, (M, ebene, i)

        M_a = M_start
        fa, gefunden = auswertung(M_a)
        for _ in range(60):
            if gefunden[1].konvergiert:
                break
            M_a /= 2.0
            fa, gefunden = auswertung(M_a)
        ebene = gefunden[1]
        if not ebene.konvergiert or gefunden[2] < 0:
            return None
        n = (math.cos(ebene.psi), math.sin(ebene.psi))
        sy, sz = q.bezug
        if not any(n[0] * (s.lage[0] - sy) + n[1] * (s.lage[1] - sz) > 0.0 for s in staebe):
            return None
        M_b = M_a / (fa + 1.0)
        fb, gefunden = auswertung(M_b)
        if abs(fb) <= GRENZ_SCHRANKE:
            return gefunden
        # Vom Dreisatz aus weiter, bis die Seite wechselt.
        for _ in range(60):
            if (fa > 0.0) != (fb > 0.0):
                break
            M_a, fa = M_b, fb
            M_b *= 2.0 if fb < 0.0 else 0.5
            fb, gefunden = auswertung(M_b)
        gefunden = illinois(auswertung, M_a, fa, M_b, fb, schranke_x=1e-9 * M_b,
                            schranke_f=GRENZ_SCHRANKE)
        return gefunden if gefunden is not None and gefunden[2] >= 0 else None

    def _protokoll_ansatz(self, p: Protokoll, e: Eingaben) -> None:
        p.titel(self.THEMA)
        p.erklaerung(self.EINLEITUNG)
        p.erklaerung(
            "Am gezeichneten Querschnitt je Richtung: dasselbe Rissmoment wie beim "
            "spröden Versagen, gehalten gegen das Moment, bei dem der erste gezogene "
            "Stab seine zulässige Spannung erreicht. Das Rissmoment gehört dem "
            "ungerissenen Bruttoquerschnitt, das Moment der Bewehrung dem gerissenen – "
            "präzise, ohne Normalkraft, mit der Kriechzahl dieses Nachweises; die "
            "gedrückte Bewehrung wirkt mit.")
        p.ansatz(r"\max_i \frac{\sigma_{s,i}(M_{s,adm})}{\sigma_{s,adm,i}} = 1"
                 r"\qquad M_{s,adm} \ge M_{Riss}",
                 titel=f"{self.THEMA}, je Stab", referenz=self.REFERENZ,
                 name="Moment der Bewehrung bei zulässiger Stahlspannung")
        protokoll_spannung_ungerissen(p, self.analyse.biegung)
        protokoll_rechenwahl(p, self.wahl, self.id, self.analyse.baustoffe)
        protokoll_gesetze_nach_wahl(p, e, self.analyse, self.wahl, self.id,
                          titel="Werkstoffgesetze im gerissenen Zustand")
        p.erklaerung(GRENZE_JE_STAB)
        glieder_im_gleichgewicht(p, self.analyse)
