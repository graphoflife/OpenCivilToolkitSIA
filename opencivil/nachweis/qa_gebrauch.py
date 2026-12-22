"""
opencivil/nachweis/qa_gebrauch.py -- Gebrauchsnachweise des gezeichneten Querschnitts.

VERANTWORTUNG:
Was die Platte unter Gebrauchslast nachweist, am gezeichneten Querschnitt:

* die Stahlspannung -- unter quasi-staendiger Einwirkung aus der Rissbreite
  begrenzt, unter haeufiger gegen das Fliessen: derselbe Nachweis wie bei
  der Platte (:class:`~opencivil.nachweis.spannungsbegrenzung.Spannungsbegrenzung`),
  hier mit den Staeben als Stellen (:class:`AnalyseStellen`);
* die Zwaengung auf Normalkraft, am ganzen Querschnitt
  (:class:`ZwaengungNormalkraftQA`), und auf Biegung, je Richtung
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

    t        = min(b; h; t_w)             kleinste Abmessung des Betons, t_w die
                                          duennste Wand, wenn er Waende hat,
                                          wahlweise hoechstens 500 mm
    k_t      = 1 / (1 + 0.5 · t)
    N_Riss   = Σ A_c · k_t · f_ctm        je Beton
    N_s,adm  = Σ A_s,i · sigma_s,adm,i   >=  N_Riss

Bei der Platte nimmt jede Lage die Haelfte -- zusammen derselbe Gedanke. Die
Risskraft beider steht in :mod:`opencivil.nachweis.rissgroessen`, der Ablauf
am ganzen Querschnitt, den das sproede Versagen unter Zug teilt, in
:mod:`opencivil.nachweis.risskraftnachweis`.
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
kleinste Abmessung des Zuggurts, bei Rechtecken unter Biegung ``h/3``, bei
Stegen und Platten die duennste Wand (:mod:`opencivil.nachweis.rissgroessen`).

NACH VORGABE, IN SIA 262:2025 NICHT GEFUNDEN:
``t`` aus dem umschreibenden Rechteck bei vollen Formen, die kein Rechteck
sind, die Grenze je Stab und der fiktive Durchmesser. Siehe
``notizbuch/Notizen/TODO.md``.

EINHEITEN:
SI-Basis wie im ganzen Querschnittsmodul; die Zeichnung in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Dict, List, Optional, Sequence, Tuple, Type

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.nachweis import Fallausgang, Vergleich
from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, angabe, bedingung
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.suche import illinois
from opencivil.core.wert import Wert, kennung_aus
from opencivil.nachweis.gebrauchsebene import (
    Gebrauchsebene, gebrauchsebene, protokoll_ebene, verfahren_der_ebene,
)
from opencivil.nachweis.mindestbewehrung import REFERENZ_TABELLE, Biegezwang, Normalzwang
from opencivil.nachweis.querschnittsloeser import VERFEHLTE_EBENE
from opencivil.nachweis.rechenwahl import protokoll_gesetze_nach_wahl, protokoll_rechenwahl
from opencivil.nachweis.richtungsnachweise import Richtungsnachweis, grade_je_seite
from opencivil.querschnitt.gesetzwahl import Rechenwahl
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.rissgroessen import (
    bruttoquerschnitt, protokoll_rissmoment, protokoll_spannung_ungerissen, rissbezuege,
    rissmoment,
)
from opencivil.nachweis.risskraftnachweis import Risskraftnachweis
from opencivil.nachweis.schiefe_biegung import protokoll_dehnungsebene
from opencivil.nachweis.spannungsbegrenzung import VORGABE, Fallergebnis, Stahlspannungsort
from opencivil.nachweis.spannungsgrenzen import (
    Grenzen, Spannungsgrenze, Stahlzustand, Stelle,
)
from opencivil.nachweis.stabgrenzen import (
    GRENZE_JE_STAB, Stabangabe, grenzen_aus_rissbreite, protokoll_rissbreitengrenzen,
    stabangaben,
)
from opencivil.querschnitt.analyse import Lastfall, Querschnittsanalyse
from opencivil.querschnitt.interaktion import Querschnitt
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

    messung = (T("Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA "
                 "262:2025, 4.1.4.1.4), die Bewehrung wirkt auf Zug und auf Druck. Jeder gezogene"
                 " Stab hält gegen seine Grenze; massgebend ist der mit dem kleinsten "
                 "Erfüllungsgrad."))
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
        return T("Keine Dehnungsebene für N = {N:.1f} kN, {momente} → nicht aufnehmbar.",
                 N=fall.N / 1e3, momente=momente)

    def begruendung(self, zustand: _Analysezustand, erg: Fallergebnis) -> str:
        return T("{wo}: {grund}", wo=zustand.staebe[erg.stelle].element.name, grund=erg.satz)

    def dehnungsgrenze(self, basis: str, werte: Zwischenwerte, erg: Fallergebnis) -> Wert:
        return werte.dehnung("eps_s_adm", r"\varepsilon_{s,adm}", erg.eps_s_adm, T("Widerstand"))

    def protokoll_gesetze(self, p: Protokoll, e: Eingaben, zustand: _Analysezustand,
                          wahl: Rechenwahl, basis: str) -> None:
        protokoll_gesetze_nach_wahl(p, e, self.analyse, wahl, basis,
                                    titel=T("Werkstoffgesetze im Gebrauchszustand"))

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
        p.gleichung(r" \qquad ".join(teile), titel=T("Einwirkung"))

    def protokoll_ebene(self, p: Protokoll, werte: Zwischenwerte, zustand: _Analysezustand,
                        grenzen: Grenzen, erg: Fallergebnis) -> None:
        protokoll_ebene(p, werte, erg.ebene, self.analyse.biegung)
        if erg.eps_s <= 0.0:
            p.text(T("Kein Stab ist gezogen – es gibt keine Zugspannung zu begrenzen."))
            return
        _tabelle_gezogen(p, zustand.staebe, grenzen, erg.ebene)
        p.text(T("Massgebend: {zustand_staebe_erg_stelle}.",
                 zustand_staebe_erg_stelle=zustand.staebe[erg.stelle].ort))


#: Wo die Norm den Spannstahl in der Rissbreite mitzaehlen laesst: sein
#: Spannungszuwachs gegen die zulaessige Stahlspannung, seine Spannung
#: gegen f_pd.
REFERENZ_SPANNSTAHL = "SIA 262:2025, 4.4.2.3.10"


def _namen(analyse: Querschnittsanalyse) -> str:
    return verbunden([g.name for g in analyse.spannglieder], ", ")


def glieder_im_gleichgewicht(p: Protokoll, analyse: Querschnittsanalyse) -> None:
    """
    Was eine Stahlspannung ueber die Spannglieder sagt: sie tragen im
    Gleichgewicht mit, geprueft wird nur der Betonstahl -- grau, denn es
    fehlt etwas, nichts ist falsch.
    """
    if analyse.spannglieder:
        p.hinweis(T("{_namen_analyse}: im Gleichgewicht mit ihrer Kraft gerechnet. Wie weit ihre "
                    "Spannung dabei zunimmt, prüft das Werkzeug noch nicht – mitzählen darf der "
                    "Spannstahl, solange sein Zuwachs unter der zulässigen Stahlspannung und σ_p "
                    "unter f_pd bleibt ({REFERENZ_SPANNSTAHL}).",
                    _namen_analyse=_namen(analyse), REFERENZ_SPANNSTAHL=REFERENZ_SPANNSTAHL))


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
    p.tabelle(kopf=[T("Element"), Mathe(r"\varepsilon_s\ [‰]"),
                    Mathe(r"\sigma_s\ [\mathrm{N/mm^2}]"),
                    Mathe(r"\sigma_{s,adm}\ [\mathrm{N/mm^2}]")],
              zeilen=zeilen, titel=T("Gezogene Bewehrung, je Element der ungünstigste Stab"),
              ausrichtung="lrrr")


# ===========================================================================
# Zwaengung auf Normalkraft
# ===========================================================================


class ZwaengungNormalkraftQA(Normalzwang, Risskraftnachweis):
    """
    Der ganze Querschnitt reisst: seine Risskraft gegen alle Staebe zusammen,
    je Gruppe bis zu ihrer zulaessigen Spannung
    (:class:`~opencivil.nachweis.risskraftnachweis.Risskraftnachweis`).
    """

    AM_QUERSCHNITT = (T("Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe "
                        "teilen sich seine Risskraft, jeder bis zu seiner zulässigen Spannung."))
    SPANNGLIEDER = (T("hier nicht mitgezählt – N_Riss gilt ohne Vorspannung, N_s,adm nur mit dem "
                      "Betonstahl. Den Spannstahl mitzuzählen liesse {REFERENZ_SPANNSTAHL} zu; "
                      "das Werkzeug tut es noch nicht.", REFERENZ_SPANNSTAHL=REFERENZ_SPANNSTAHL))
    WIDERSTAND = ("N_s_adm", r"N_{s,adm}", "N_s,adm")
    TITEL_WIDERSTAND = T("Aufnehmbare Risskraft")
    REFERENZ_WIDERSTAND = REFERENZ_TABELLE

    def __init__(self, analyse: Querschnittsanalyse, *, anforderung: Rissanforderung,
                 begrenzt: bool) -> None:
        self.anforderung = anforderung
        super().__init__(analyse, "rissnormalkraft", begrenzt=begrenzt)

    def glieder(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte,
                staebe: Sequence[Stabangabe]) -> List[Tuple[Wert, Wert]]:
        """Je Gruppe von Staeben mit derselben Grenze ihre Flaeche und ``sigma_s,adm``."""
        a = self.analyse
        grenzen = grenzen_aus_rissbreite(a, e, staebe, self.anforderung)
        protokoll_rissbreitengrenzen(p, e, a, staebe, grenzen, self.anforderung, self.id)
        mehrere = len(grenzen.gruppen) > 1
        return [(werte.flaeche(f"A_s{nummer}" if mehrere else "A_s",
                               rf"A_{{s,{nummer}}}" if mehrere else "A_s",
                               sum(staebe[i].flaeche for i in gruppe.stellen)), gruppe.wert)
                for nummer, gruppe in enumerate(grenzen.gruppen, start=1)]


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
                                           T("Erfüllungsgrad {self.BENENNUNG}", self=self),
                                           self.REFERENZ,
                                           analyse)
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         bezuege=analyse.grundbezuege() + rissbezuege(analyse),
                         titel=verbunden((self.THEMA, analyse.name), " – "),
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
            M_s_adm = werte.moment("M_s_adm", r"M_{s,adm}", M_s_adm_si, T("Widerstand"))
            p.wert(M_s_adm, titel=T("Moment, bei dem der erste gezogene Stab σ_s,adm erreicht"))
            protokoll_ebene(p, werte, ebene, self.analyse.biegung)
            gruppe = grenzen.gruppe(stab)
            sigma_s = werte.spannung("sigma_s", r"\sigma_s", ebene.sigma_s[stab])
            p.gleichung(rf"{angabe(sigma_s)} = {angabe(gruppe.wert)}",
                        titel=T("An der Grenze: {staebe_stab_ort}",
                                staebe_stab_ort=staebe[stab].ort))
            v = Vergleich(M_Riss, M_s_adm)
            p.gleichung(bedingung(angabe(M_s_adm), r"\ge", angabe(M_Riss), v.erfuellt),
                        titel=self.THEMA)
            v.zeile(p, d_grad)
            return Fallausgang(ausgang=v, begruendung=T(
                "{name} erreicht σ_s,adm = {sigma:.0f} N/mm² bei M_s,adm = {M_s_adm:.1f} kNm "
                "{zeichen} M_Riss = {M_Riss:.1f} kNm.", name=staebe[stab].element.name,
                sigma=gruppe.sigma / 1e6, M_s_adm=M_s_adm_si / 1e3,
                zeichen="≥" if v.erfuellt else "<", M_Riss=riss.M_Riss / 1e3))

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
            T("Am gezeichneten Querschnitt je Richtung: dasselbe Rissmoment wie beim spröden "
              "Versagen, gehalten gegen das Moment, bei dem der erste gezogene Stab seine "
              "zulässige Spannung erreicht. Das Rissmoment gehört dem ungerissenen "
              "Bruttoquerschnitt, das Moment der Bewehrung dem gerissenen – präzise, ohne "
              "Normalkraft, mit der Kriechzahl dieses Nachweises; die gedrückte Bewehrung wirkt "
              "mit."))
        p.ansatz(r"\max_i \frac{\sigma_{s,i}(M_{s,adm})}{\sigma_{s,adm,i}} = 1\qquad "
                 r"M_{s,adm} \ge M_{Riss}",
                 titel=T("{self.THEMA}, je Stab", self=self), referenz=self.REFERENZ,
                 name="Moment der Bewehrung bei zulässiger Stahlspannung")
        protokoll_spannung_ungerissen(p, self.analyse.biegung)
        protokoll_rechenwahl(p, self.wahl, self.id, self.analyse.baustoffe)
        protokoll_gesetze_nach_wahl(p, e, self.analyse, self.wahl, self.id,
                          titel=T("Werkstoffgesetze im gerissenen Zustand"))
        p.erklaerung(GRENZE_JE_STAB)
        glieder_im_gleichgewicht(p, self.analyse)
