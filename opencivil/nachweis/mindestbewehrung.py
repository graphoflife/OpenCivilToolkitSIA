"""
opencivil/nachweis/mindestbewehrung.py -- Mindestbewehrung gegen breite Risse bei Zwang.

VERANTWORTUNG:
Prueft, ob die Bewehrung uebernehmen kann, was der Beton beim Reissen abgibt --
ohne dabei ueber die zulaessige Stahlspannung zu kommen: die Begrenzung der
Rissbreiten unter aufgezwungenen oder behinderten Verformungen, beim
Erreichen von ``f_ct,eff`` (SIA 262:2025, 4.4.2.3.4, Tabelle 17, Zeile 2).

WARUM:
Eine aufgezwungene Verkuerzung oder Kruemmung zieht den Querschnitt, bis er
reisst, und der Beton gibt seine Zugkraft an die Bewehrung ab. Nimmt sie sie
nur mit hoher Spannung auf, werden die Risse breit. Das sproede Versagen ist
ein anderer Nachweis (:mod:`opencivil.nachweis.sproedes_versagen`,
4.3.1.2): dort steht der Widerstand gegen die Rissbeanspruchung.

RISSNORMALKRAFT (Normalkraft-Zwaengung)::

    h_eff    = min(500 mm; h)   falls begrenzt, sonst h
    k_t      = 1 / (1 + 0.5 * h_eff)          h_eff in Metern
    f_ct,eff = k_t * f_ctm
    N_Riss   = h_eff/2 * b * f_ct,eff
    N_s,adm  = A_s * sigma_s,adm  >=  N_Riss

``h_eff/2`` ist die gezogene Haelfte des Querschnitts, je Lage. ``k_t`` traegt
dem Rechnung, dass eine dicke Platte nicht ueber ihre ganze Hoehe gleichzeitig
reisst (4.4.1.3, (99), (100)). Bei massigen Bauteilen darf die Zugzone auf
250 mm je gezogenem Rand beschraenkt werden, unter zentrischem Zug also auf
500 mm; dieselbe Dicke gilt dann fuer ``k_t`` (4.4.2.3.7).

ZULAESSIGE STAHLSPANNUNG:
Bei *normaler* Anforderung gilt ``f_yk`` -- die Bewehrung darf bis an die
Fliessgrenze gehen. Bei *erhoehter* und *hoher* Anforderung begrenzt
zusaetzlich die nominelle Rissbreite, 0.5 und 0.2 mm (Tabelle 17)::

    sigma_s,adm = min( sqrt(9 * E_s * f_ctm * w_nom / durchmesser); f_yk )

``f_yk`` und nicht ``f_yd``: so steht es in Tabelle 17 und in (102).

EINHEITEN:
Alles in SI-Basis. Die Wurzelformel ist dimensionell stimmig -- ``E_s * f_ctm``
gibt Pa^2, ``w_nom/durchmesser`` ist dimensionslos, die Wurzel also Pa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional, Sequence

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.nachweis import Fallausgang, Nachweis, Vergleich
from opencivil.core.einheiten import MM, Groesse
from opencivil.core.latex import angabe, vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.wert import Wert
from opencivil.nachweis.lagennachweis import Lagennachweis
from opencivil.nachweis.rissgroessen import (
    DICKENGRENZE, Rissgroessen as Momentgroessen, beiwert_dicke,
    protokoll_rissmoment_rechteck, protokoll_zugfestigkeit, rissaktive_dicke,
    rissmoment_rechteck, rissmoment_wert,
)
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.zustand2 import gerissen, wertigkeit
from opencivil.querschnitt.gesetzwahl import REFERENZ_KRIECHEN
from opencivil.querschnitt.lagenaufbau import Postenbezug, lage_aus_posten, protokoll_lage
from opencivil.querschnitt.platte import Bewehrungslage, Richtung

#: Die Begrenzung der Rissbreite: bei Zwang beim Erreichen von f_ct,eff und
#: unter quasi-staendiger Last -- dieselbe Zeile der Tabelle.
REFERENZ_RISSBREITE = "SIA 262:2025, 4.4.2.3.4, Tabelle 17"

#: Die Grenzen der Tabelle: die zulaessige Stahlspannung bei normaler
#: Anforderung und die Bedingung sigma_s <= sigma_s,adm. Sonst gilt die
#: Wurzelformel mit w_nom nach der Tabelle.
REFERENZ_TABELLE = "SIA 262:2025, Tabelle 17"
REFERENZ_WURZELFORMEL = "SIA 262:2025, 4.4.2.3.4, (102); Tabelle 17"

#: Die rissaktive Dicke unter Zug, ohne und mit der Begrenzung massiger Bauteile.
REFERENZ_DICKE = "SIA 262:2025, 4.4.1.3"
REFERENZ_RANDZONE = "SIA 262:2025, 4.4.2.3.7"

@dataclass(frozen=True)
class Rissgroessen:
    """Was allein von der Platte abhaengt, nicht von der einzelnen Lage."""

    h_eff: float
    """Rissaktive Plattendicke in m."""

    k_t: float
    f_ct_eff: float
    N_Riss: float
    """Risskraft in N, bezogen auf die betrachtete Breite."""


def rissnormalkraft(*, h: float, b: float, f_ctm: float,
                    begrenzt: bool) -> Rissgroessen:
    """
    Die Kraft, die der Beton beim Reissen abgibt.

    Alles in SI-Basis; ``h`` und ``b`` in m, ``f_ctm`` in Pa, Rueckgabe in N.
    """
    h_eff = rissaktive_dicke(h=h, zug=True, begrenzt=begrenzt)
    k_t = beiwert_dicke(h_eff)
    f_ct_eff = k_t * f_ctm
    return Rissgroessen(h_eff=h_eff, k_t=k_t, f_ct_eff=f_ct_eff,
                        N_Riss=h_eff / 2.0 * b * f_ct_eff)


def protokoll_rissnormalkraft(p: Protokoll, e: Eingaben, werte: Zwischenwerte,
                              g: Rissgroessen, *, begrenzt: bool, referenz: str) -> Wert:
    """
    Rissaktive Dicke, wirksame Zugfestigkeit und die Risskraft der gezogenen
    Plattenhaelfte, hergeleitet -- fuer die Zwaengung auf Normalkraft und das
    sproede Versagen unter Zug
    (:class:`~opencivil.nachweis.sproedes_versagen_zug.SproedesVersagenZug`).
    ``referenz`` steht an der Risskraft: sie gehoert dem Nachweis, der sie
    braucht. Zurueck kommt ``N_Riss``, die Einwirkung beider.
    """
    h_eff = werte.laenge("h_eff", "h_{eff}", g.h_eff)
    if begrenzt:
        grenze = Groesse.aus_si(DICKENGRENZE, MM).als_latex(0)
        p.formel(h_eff, rf"\min\left[{grenze};\ @h\right]", {"h": e["h"]},
                 titel="Rissaktive Plattendicke", referenz=REFERENZ_RANDZONE)
    else:
        p.formel(h_eff, "@h", {"h": e["h"]}, titel="Rissaktive Plattendicke",
                 referenz=REFERENZ_DICKE)
    f_ct_eff = protokoll_zugfestigkeit(
        p, werte, k_t=g.k_t, f_ct_eff=g.f_ct_eff, h=h_eff, f_ctm=e["f_ctm"], teiler=1)
    N_Riss = werte.kraft("N_Riss", "N_{Riss}", g.N_Riss, "Einwirkung")
    p.formel(N_Riss, r"\frac{@h_eff}{2} \cdot @b \cdot @f_ct_eff",
             {"h_eff": h_eff, "b": e["b"], "f_ct_eff": f_ct_eff},
             titel="Risskraft der gezogenen Querschnittshälfte", referenz=referenz)
    return N_Riss


def zulaessige_stahlspannung(
    *, anforderung: Rissanforderung, f_yk: float, E_s: float, f_ctm: float,
    durchmesser: float,
) -> float:
    """
    Die Spannung, bis zu der die Bewehrung beansprucht werden darf.

    Bei normaler Anforderung ``f_yk``. Sonst zusaetzlich begrenzt durch die
    nominelle Rissbreite -- je duenner der Stab, desto mehr darf er tragen,
    weil sich der Riss auf mehr Staebe verteilt.

    Alles in SI-Basis. Ohne Bewehrung (``durchmesser = 0``) faellt die
    Begrenzung weg; die Flaeche ist dann ohnehin null und der Nachweis
    scheitert an ihr.
    """
    w_nom = anforderung.rissbreite
    if w_nom is None or durchmesser <= 0.0:
        return f_yk
    return min(math.sqrt(9.0 * E_s * f_ctm * w_nom / durchmesser), f_yk)


def protokoll_zulaessige_stahlspannung(
    p: Protokoll, sigma: Wert, *, anforderung: Rissanforderung, f_yk: Wert, E_s: Wert,
    f_ctm: Wert, durchmesser: Wert, basis: str,
) -> None:
    """
    Wie :func:`zulaessige_stahlspannung` zu ihrer Zahl kommt -- eine
    Herleitung fuer jeden Nachweis, der sie braucht.

    ``sigma`` ist das Resultat unter dem Symbol, unter dem es im Nachweis
    steht; ``durchmesser`` der Stab, der die Rissbreite bestimmt. Die Formel
    ist dimensionsrein -- (N/mm²)² unter der Wurzel -- und steht darum mit
    Einheiten da.
    """
    w_nom = anforderung.rissbreite
    if w_nom is None or durchmesser.groesse.si <= 0.0:
        p.formel(sigma, "@f_yk", {"f_yk": f_yk},
                 titel="Zulässige Stahlspannung (normale Anforderung)",
                 referenz=REFERENZ_TABELLE)
        return
    w = Zwischenwerte(basis).laenge("w_nom", "w_{nom}", w_nom)
    p.formel(
        sigma,
        r"\min\left[\sqrt{\frac{9 \cdot @E_s \cdot @f_ctm \cdot @w_nom}{@dm}};\ @f_yk\right]",
        {"E_s": E_s, "f_ctm": f_ctm, "w_nom": w, "dm": durchmesser, "f_yk": f_yk},
        titel=f"Zulässige Stahlspannung (Rissbreite w_nom = {w.formatiert()} mm)",
        referenz=REFERENZ_WURZELFORMEL)


def _protokoll_stahlspannung(
    p: Protokoll, e: Eingaben, werte: Zwischenwerte, erg, *,
    posten: Sequence[Postenbezug], anforderung: Rissanforderung,
) -> Wert:
    """
    ``sigma_s,adm`` einer Lage -- fuer beide Zwängungen dieselbe Herleitung.

    Liegen mehrere Posten in der Lage und begrenzt die Rissbreite, steht
    zuerst da, welcher Stab der dickste ist: er bestimmt die Rissbreite.
    Die Spannung gehoert der ganzen Lage und traegt deren Index, wie
    Widerstand und Erfuellungsgrad in der Tabelle.
    """
    lage = erg.lage.index
    staebe = [e[q.name("phi")] for q in posten]
    if len(staebe) == 1:
        durchmesser = staebe[0]
    else:
        durchmesser = werte.laenge("phi", rf"\varnothing_{{{lage}}}",
                                   erg.durchmesser, stellen=0)
        if anforderung.rissbreite is not None:
            glieder = r";\ ".join(f"@d{i}" for i in range(len(staebe)))
            p.formel(durchmesser, rf"\max\left[{glieder}\right]",
                     {f"d{i}": s for i, s in enumerate(staebe)},
                     titel="Dickster Stab der Lage")
    stahl = erg.lage.stahl
    sigma = werte.spannung("sigma_s_adm", rf"\sigma_{{s,adm,{lage}}}",
                           erg.sigma_s_adm)
    protokoll_zulaessige_stahlspannung(
        p, sigma, anforderung=anforderung, f_yk=e[stahl.eingabename("f_yk")],
        E_s=e[stahl.eingabename("E_s")], f_ctm=e["f_ctm"], durchmesser=durchmesser,
        basis=werte.basis)
    return sigma


@dataclass
class Lagenergebnis(Fallausgang):
    """Was der Nachweis fuer eine Lage gefunden hat: N_s,adm gegen N_Riss."""

    lage: Bewehrungslage
    a_s: float = 0.0
    durchmesser: float = 0.0
    """Der groesste Stabdurchmesser der Lage, in m -- er bestimmt die Rissbreite."""

    sigma_s_adm: float = 0.0
    N_s_adm: float = 0.0


class Normalzwang(Nachweis):
    """
    Was die Zwaengung auf Normalkraft an der Platte (:class:`Rissnormalkraft`)
    und am gezeichneten Querschnitt
    (:class:`~opencivil.nachweis.qa_gebrauch.RissnormalkraftQA`) teilt: Name,
    Thema, Kuerzel, Normstelle und den ersten Satz der Herleitung -- wie
    :class:`Biegezwang` bei der Biegung. Bis 2026-11-21 schrieb der
    gezeichnete Querschnitt sie ab.

    Gerechnet wird verschieden: die Platte je Lage mit der Risskraft der
    gezogenen Haelfte, der gezeichnete Querschnitt mit allen Staeben gegen
    die Risskraft des ganzen Betons.
    """

    THEMA = "Zwängung auf Normalkraft"
    LANGNAME = "Risse: Zwängung Normalkraft"
    REFERENZ = REFERENZ_RISSBREITE
    ART = "N_Riss"
    #: Im Zeichen des Erfuellungsgrads, und wie er heisst.
    KUERZEL = "NR"
    BENENNUNG = "Rissnormalkraft"

    #: Der erste Satz der Herleitung.
    EINLEITUNG = (
        "Eine aufgezwungene oder behinderte Verkürzung zieht den Querschnitt, bis "
        "er reisst. Die Kraft, die der Beton dabei abgibt, muss die Bewehrung "
        "übernehmen – ohne über die zulässige Stahlspannung zu kommen; so bleiben "
        "die Risse fein. Nicht zu verwechseln mit dem Nachweis gegen sprödes "
        "Versagen: dort steht der Widerstand gegen die Rissbeanspruchung."
    )


class Rissnormalkraft(Normalzwang, Lagennachweis):
    """
    Zwängung auf Normalkraft: die Rissbreite bei Zwang, beim Erreichen von
    ``f_ct,eff`` (:class:`~.lagennachweis.Lagennachweis`).

    Ein Urteil je Lage der Tragrichtung: die untere und die obere müssen beide
    die Risskraft aufnehmen können -- ein Zwang kennt keine Zugseite, er
    beansprucht den Querschnitt über die ganze Höhe. In der Zusammenfassung
    steht die ungünstigere der beiden; die Urteile sind als Teile derselben
    Frage gestempelt (siehe ``Nachweis.teilurteile``).
    """

    # Genau zwei Lagen je Richtung -- auch die leeren, denn gerade sie
    # fallen durch und sollen es sichtbar tun.
    NUR_MIT_STAHL = False

    def __init__(
        self,
        querschnitt,
        richtung: Richtung,
        *,
        anforderung: Rissanforderung,
        begrenzt: bool,
    ) -> None:
        self.anforderung = anforderung
        self.begrenzt = begrenzt
        super().__init__(
            querschnitt, [l for l in querschnitt.lagen if l.richtung is richtung],
            richtung=richtung,
            basis=f"{querschnitt.id}.nachweis.rissnormalkraft.{richtung.value}",
            titel=f"{self.THEMA} {richtung.beschriftung} – {querschnitt.name}",
            bezuege=[
                Eingabebezug("h", querschnitt.id_von("h")),
                Eingabebezug("b", querschnitt.id_breite(richtung)),
                Eingabebezug("f_ctm", querschnitt.beton.id_von("f_ctm")),
            ],
            posten=("a_s", "phi"), stahl=("f_yk", "E_s"))

    # -- Rechnen ------------------------------------------------------------

    def ansatz(self, e: Eingaben, p: Protokoll) -> Wert:
        """Die Risskraft der gezogenen Querschnittshälfte -- und ihre Herleitung."""
        groessen = rissnormalkraft(h=e.g("h").si, b=e.g("b").si, f_ctm=e.g("f_ctm").si,
                                   begrenzt=self.begrenzt)
        p.titel(f"{self.THEMA} – {self.richtung.beschriftung}")
        p.erklaerung(self.EINLEITUNG)
        return protokoll_rissnormalkraft(p, e, Zwischenwerte(self.id), groessen,
                                         begrenzt=self.begrenzt, referenz=REFERENZ_RISSBREITE)

    def eine_lage(self, e: Eingaben, lage: Bewehrungslage, N_Riss: Wert) -> Lagenergebnis:
        erg = Lagenergebnis(lage=lage)
        posten = self.posten_je_lage[lage.nummer]

        erg.a_s = sum(e.g(q.name("a_s")).si for q in posten)
        if erg.a_s <= 0.0:
            erg.begruendung = self.ohne_bewehrung(lage.nummer)
            return erg

        # Der dickste Stab bestimmt die Rissbreite: er verteilt den Riss auf
        # die wenigsten Stäbe und bekommt damit die grösste Spannung.
        erg.durchmesser = max(e.g(q.name("phi")).si for q in posten)
        E_s = e.g(lage.stahl.eingabename("E_s")).si
        erg.sigma_s_adm = zulaessige_stahlspannung(
            anforderung=self.anforderung,
            f_yk=e.g(lage.stahl.eingabename("f_yk")).si, E_s=E_s, f_ctm=e.g("f_ctm").si,
            durchmesser=erg.durchmesser)
        erg.N_s_adm = erg.a_s * erg.sigma_s_adm

        erg.ausgang = v = Vergleich(N_Riss, self._n_s_adm(erg))
        erg.begruendung = (
            f"N_s,adm = {erg.a_s * 1e6:.0f} mm² · {erg.sigma_s_adm / 1e6:.0f} N/mm² "
            f"= {erg.N_s_adm / 1e3:.1f} kN {'≥' if v.erfuellt else '<'} "
            f"N_Riss = {N_Riss.groesse.si / 1e3:.1f} kN.")
        return erg

    def _n_s_adm(self, erg: Lagenergebnis) -> Wert:
        """Was die Lage aufnimmt -- der Widerstand in Tabelle und Herleitung."""
        nummer, r = erg.lage.nummer, self.richtung.value
        return Zwischenwerte(f"{self.id}.lage{nummer}").kraft(
            "N_s_adm", rf"N_{{s,adm,{nummer},{r}}}", erg.N_s_adm, "Widerstand")

    # -- Mitschrift ---------------------------------------------------------

    def protokoll_lage(self, p: Protokoll, e: Eingaben, erg: Lagenergebnis,
                       N_Riss: Wert) -> None:
        nummer = erg.lage.nummer
        p.titel(f"{self.BENENNUNG} – {nummer}. Lage {self.richtung.value}", ebene=3)

        if not erg.machbar:
            p.text(erg.begruendung)
            return

        posten = self.posten_je_lage[nummer]
        werte = Zwischenwerte(f"{self.id}.lage{nummer}")
        a_s, _ = protokoll_lage(p, e, werte, posten, a_s=erg.a_s)
        sigma = _protokoll_stahlspannung(p, e, werte, erg, posten=posten,
                                         anforderung=self.anforderung)

        v = erg.ausgang
        p.formel(v.widerstand, r"@A_s \cdot @sigma", {"A_s": a_s, "sigma": sigma},
                 titel="Aufnehmbare Risskraft", referenz=REFERENZ_TABELLE,
                 nachsatz=vergleich(r"\ge", angabe(v.einwirkung), v.erfuellt))
        v.zeile(p, self.d_ausnutzung[nummer])



# ===========================================================================
# Rissmoment
# ===========================================================================


@dataclass
class Momentlagenergebnis(Fallausgang):
    """
    Was der Nachweis gegen das Rissmoment fuer eine Lage gefunden hat. Sein
    Ausgang: M_s,adm gegen M_Riss -- nicht fuehrbar ohne Bewehrung in der
    Lage.
    """

    lage: Bewehrungslage
    a_s: float = 0.0
    z_s: float = 0.0
    """Gemeinsamer Schwerpunkt der Lage ab Oberkante, in m."""

    d: float = 0.0
    """Statische Hoehe ab der gedrueckten Randfaser, in m."""

    durchmesser: float = 0.0
    sigma_s_adm: float = 0.0

    n: float = 0.0
    rho: float = 0.0
    """``n * A_s / b``, die Hilfsgroesse der Nulllinie, in m."""

    x: float = 0.0
    hebelarm: float = 0.0
    M_s_adm: float = 0.0


class Biegezwang(Nachweis):
    """
    Was die Zwaengung auf Biegung an der Platte (:class:`ZwaengungBiegung`)
    und am gezeichneten Querschnitt
    (:class:`~opencivil.nachweis.qa_gebrauch.ZwaengungBiegungQA`) teilt: Name,
    Thema, Kuerzel, Normstelle und den ersten Satz der Herleitung.

    Mehr teilen sie nicht. Die Platte rechnet je Lage von Hand, mit dem
    Hebelarm ``d - x/3``; der gezeichnete Querschnitt sucht je Zugseite das
    Moment, bei dem der erste gezogene Stab seine Grenze erreicht. Gleich ist
    nur der Vergleich ``M_s,adm >= M_Riss`` -- ein gemeinsamer Nachweis haette
    fast nur weitergereicht (Benutzer, 2026-10-17).
    """

    THEMA = "Zwängung auf Biegung"
    LANGNAME = "Risse: Zwängung Biegung"
    REFERENZ = REFERENZ_RISSBREITE
    ART = "ZB"
    #: Im Zeichen des Erfuellungsgrads, und wie er heisst.
    KUERZEL = "ZB"
    BENENNUNG = THEMA

    #: Der erste Satz der Herleitung.
    EINLEITUNG = (
        "Eine aufgezwungene Krümmung erzeugt beim Reissen ein Moment, das "
        "die Bewehrung übernehmen muss – ohne über die zulässige "
        "Stahlspannung zu kommen. Nicht zu verwechseln mit dem Nachweis "
        "gegen sprödes Versagen: dort steht der Biegewiderstand gegen das "
        "Rissmoment, hier die Stahlspannung gegen ihre Grenze."
    )


class ZwaengungBiegung(Biegezwang, Lagennachweis):
    """
    Zwängung auf Biegung, je gewählter Lage.

    Zwei Urteile: die untere Lage (positives Moment) und die obere (negatives).
    Beim Reissen gibt der Beton sein Moment ab; die Bewehrung muss es
    übernehmen können, ohne über ``sigma_s,adm`` zu kommen.

    Der aufnehmbare Moment wird am **gerissenen** Querschnitt bestimmt --
    unmittelbar nach dem Riss ist der Querschnitt genau dort, und die
    Spannungen sind Gebrauchsspannungen, also elastisch. Eine plastische
    Druckzone gibt es in diesem Augenblick nicht.
    """

    def __init__(
        self,
        querschnitt,
        richtung: Richtung,
        lagen: Sequence[int],
        *,
        anforderung: Rissanforderung,
        kriechzahl: float,
    ) -> None:
        self.anforderung = anforderung
        self.kriechzahl = kriechzahl
        super().__init__(
            querschnitt, self.lagen_waehlen(querschnitt, richtung, lagen), richtung=richtung,
            basis=f"{querschnitt.id}.nachweis.zwang_biegung.{richtung.value}",
            titel=f"{self.THEMA} {richtung.beschriftung} – {querschnitt.name}",
            bezuege=[
                Eingabebezug("h", querschnitt.id_von("h")),
                Eingabebezug("b", querschnitt.id_breite(richtung)),
                Eingabebezug("f_ctm", querschnitt.beton.id_von("f_ctm")),
                Eingabebezug("E_cm", querschnitt.beton.id_von("E_cm")),
            ],
            posten=("a_s", "z", "phi"), stahl=("f_yk", "E_s"))

    # -- Rechnen ------------------------------------------------------------

    def ansatz(self, e: Eingaben, p: Protokoll) -> Wert:
        """Das Rissmoment des Rechtecks -- und seine Herleitung."""
        groessen = rissmoment_rechteck(h=e.g("h").si, b=e.g("b").si, f_ctm=e.g("f_ctm").si)
        self._protokoll_ansatz(p, e, groessen)
        return rissmoment_wert(self.id, groessen)

    def eine_lage(self, e: Eingaben, lage: Bewehrungslage, ansatz: Wert) -> Momentlagenergebnis:
        M_Riss = ansatz
        erg = Momentlagenergebnis(lage=lage)
        posten = self.posten_je_lage[lage.nummer]
        erg.a_s, erg.z_s, erg.d = lage_aus_posten(e, posten)
        erg.durchmesser = max(e.g(q.name("phi")).si for q in posten)

        E_s = e.g(lage.stahl.eingabename("E_s")).si
        erg.sigma_s_adm = zulaessige_stahlspannung(
            anforderung=self.anforderung,
            f_yk=e.g(lage.stahl.eingabename("f_yk")).si, E_s=E_s, f_ctm=e.g("f_ctm").si,
            durchmesser=erg.durchmesser)

        erg.n = wertigkeit(E_s=E_s, E_cm=e.g("E_cm").si, phi=self.kriechzahl)
        riss = gerissen(n=erg.n, a_s=erg.a_s, b=e.g("b").si, d=erg.d)
        erg.rho = riss.rho
        erg.x = riss.x
        erg.hebelarm = riss.z
        erg.M_s_adm = erg.sigma_s_adm * erg.a_s * erg.hebelarm

        erg.ausgang = v = Vergleich(M_Riss, self._m_s_adm(erg))
        erg.begruendung = (
            f"Gerissen: x = {erg.x * 1e3:.1f} mm, z = {erg.hebelarm * 1e3:.1f} mm, "
            f"σ_s,adm = {erg.sigma_s_adm / 1e6:.0f} N/mm² → "
            f"M_s,adm = {erg.M_s_adm / 1e3:.1f} kNm {'≥' if v.erfuellt else '<'} "
            f"M_Riss = {M_Riss.groesse.si / 1e3:.1f} kNm.")
        return erg

    def _m_s_adm(self, erg: Momentlagenergebnis) -> Wert:
        """Was die Lage aufnimmt -- der Widerstand in Tabelle und Herleitung."""
        nummer, r = erg.lage.nummer, self.richtung.value
        return Zwischenwerte(f"{self.id}.lage{nummer}").moment(
            "M_s_adm", rf"M_{{s,adm,{nummer},{r}}}", erg.M_s_adm, "Widerstand")

    # -- Mitschrift ---------------------------------------------------------

    def _protokoll_ansatz(self, p: Protokoll, e: Eingaben,
                          groessen: Momentgroessen) -> None:
        p.titel(f"{self.THEMA} – {self.richtung.beschriftung}")
        p.erklaerung(self.EINLEITUNG)
        protokoll_rissmoment_rechteck(p, e, groessen, basis=self.id, referenz=self.REFERENZ)
        p.erklaerung(
            "Das Rissmoment gilt für den ungerissenen Bruttoquerschnitt – den "
            "Zustand vor dem Riss. Der Widerstand dagegen wird am gerissenen "
            "Querschnitt bestimmt, also für den Augenblick danach. Dass zwei "
            "verschiedene Querschnitte auftreten, ist genau die Frage: reicht "
            "die Bewehrung für das, was der Beton abgibt?"
        )
        E_s = _erster_E_s(e, self.lagen)
        if E_s is not None:
            werte = Zwischenwerte(self.id)
            n = wertigkeit(E_s=E_s.groesse.si, E_cm=e.g("E_cm").si, phi=self.kriechzahl)
            p.formel(werte.zahl("n", "n", n, stellen=2),
                     r"\frac{@E_s}{@E_cm} \cdot \left(1 + @phi\right)",
                     {"E_s": E_s, "E_cm": e["E_cm"],
                      "phi": werte.zahl("phi", r"\varphi", self.kriechzahl, stellen=2)},
                     titel="Wertigkeit im gerissenen Zustand", referenz=REFERENZ_KRIECHEN)
        p.erklaerung(
            "Das Kriechen weicht den Beton auf: E_c,eff = E_cm/(1+φ), und die "
            "Wertigkeit ist E_s/E_c,eff. Ein grösseres φ senkt damit den "
            "Hebelarm und liegt auf der sicheren Seite."
        )

    def protokoll_lage(self, p: Protokoll, e: Eingaben, erg: Momentlagenergebnis,
                       ansatz: Wert) -> None:
        nummer = erg.lage.nummer
        p.titel(f"{self.THEMA} – {nummer}. Lage {self.richtung.value}", ebene=3)

        posten = self.posten_je_lage[nummer]
        werte = Zwischenwerte(f"{self.id}.lage{nummer}")
        a_s, d = protokoll_lage(p, e, werte, posten, a_s=erg.a_s, z=erg.z_s, d=erg.d)
        sigma = _protokoll_stahlspannung(p, e, werte, erg, posten=posten,
                                         anforderung=self.anforderung)

        rho = werte.laenge("rho", r"\rho", erg.rho, stellen=2)
        p.formel(rho, r"\frac{@n \cdot @A_s}{@b}",
                 {"n": werte.zahl("n", "n", erg.n, stellen=2), "A_s": a_s, "b": e["b"]},
                 titel="Hilfsgrösse der Nulllinie")
        x = werte.laenge("x", "x", erg.x)
        p.formel(x, r"\sqrt{@rho^{2} + 2 \cdot @d \cdot @rho} - @rho",
                 {"rho": rho, "d": d}, titel="Nulllinie des gerissenen Querschnitts")
        hebelarm = werte.laenge("hebelarm", "z", erg.hebelarm)
        p.formel(hebelarm, r"@d - \frac{@x}{3}", {"d": d, "x": x},
                 titel="Innerer Hebelarm")
        p.erklaerung(
            "Die Betondruckspannung verläuft dreieckig – null in der Nulllinie, "
            "am grössten an der gedrückten Kante. Ihre Resultierende liegt "
            "deshalb bei x/3 von dieser Kante."
        )

        v = erg.ausgang
        p.formel(v.widerstand, r"@sigma \cdot @A_s \cdot @z",
                 {"sigma": sigma, "A_s": a_s, "z": hebelarm},
                 titel="Aufnehmbares Moment der Bewehrung", referenz=REFERENZ_TABELLE,
                 nachsatz=vergleich(r"\ge", angabe(v.einwirkung), v.erfuellt))
        v.zeile(p, self.d_ausnutzung[nummer])


def _erster_E_s(e: Eingaben, lagen: Sequence[Bewehrungslage]) -> Optional[Wert]:
    """
    Der Elastizitaetsmodul fuer die Wertigkeit im Ansatz.

    Im Ansatz steht n einmal; je Lage wird es mit dem Stahl dieser Lage
    gerechnet. Bei einer Platte mit zwei Sorten weichen die Zahlen dann ab --
    massgebend ist, was in der Lagenrechnung steht. ``None``, wenn keine der
    Lagen einen Stahl traegt.
    """
    for lage in lagen:
        if lage.stahl:
            return e[lage.stahl.eingabename("E_s")]
    return None
