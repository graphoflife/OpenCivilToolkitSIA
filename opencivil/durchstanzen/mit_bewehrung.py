"""
opencivil/durchstanzen/mit_bewehrung.py -- der Nachweis mit Durchstanzbewehrung und Stahlpilz.

VERANTWORTUNG:
Was der Durchstanznachweis tut, wenn der Beton allein nicht reicht: die
kleinste Bewehrung des gewählten Systems suchen -- ancoPLUS, HALFEN HDB
oder Bügel (:mod:`.systeme`, :func:`.bewehrung.bemessen`) -- und mit ihr die drei
Nachweise nach SIA 262:2025, 4.3.6.5.1, schreiben -- den ersten geteilt in
den Beitrag der Bewehrung (66), (68), (69) und das Verformungsvermögen (67),
dazu die erste Betondruckdiagonale (70) und ausserhalb der Bewehrung
(4.3.6.5.10, Figur 26). Gerechnet wird jede Bedingung einmal, in
:mod:`.pruefung`; die Suche fragt die Prüfung, die Herleitung schreibt
dieselben Zahlen.

Die Elemente haben ihren eigenen Stahl, B500B (:attr:`.stelle.Durchstanzstelle.anker`):
in (67) und (69) gilt seine Fliessgrenze, nicht die der Biegebewehrung
(4.3.6.5.4). Liegt ihre Verankerung auf der Druckseite tiefer als d_v/6,
tragen (68) und (70) 30 % weniger (5.5.3.11). k_sys ist der Faktor des
Systems anstelle der 2 in (70) (:meth:`.systeme.System.k_sys`): bei ancoPLUS
aus dem Gutachten, wie 4.3.6.5.9 es zulässt, bei HDB und Bügeln die 2 selbst.

IM ÄUSSEREN SCHNITT:
d_v,out reicht von der Zugbewehrung bis zur Verankerung der Anker auf der
Druckseite: d − c_v (Figur 26). Läuft der Schnitt durch Plattenbereiche,
trägt jedes Stück mit k_r und d_v,out = d − c_v seiner Stelle, auch wo dort
keine Anker stehen (:func:`.pruefung.widerstand_der_stellen`); er liegt aber
0.5·d_v,out um die Anker, mit d_v,out, wo sie stehen, und so zählt auch die
Regel der Geraden (Figur 26) -- nach Vorgabe, nicht nachgeschlagen. k_e gilt
je Schnitt (4.3.6.5.10 verweist
auf 4.3.6.2.3): die Näherung der gestützten Fläche oder (57) mit der Fläche
und dem Schwerpunkt des äusseren Schnitts -- wie die Regel der Stelle es sagt
(:class:`.pruefung.KeRegel`). Bis 2026-11-14 galt aussen das
k_e von innen -- an Rand- und Eckstützen bis 20 % zu günstig. Abgezogen
wird die Flächenlast innerhalb des äusseren Schnitts (4.3.6.2.6).

DER STAHLPILZ (4.3.6.6):
Bricht an einer Innenstütze die erste Betondruckdiagonale, hilft mehr
Bewehrung nicht. Dann wird der kleinste ZEUS gewählt, der zwischen die
Überdeckungen passt und mit dem die Platte ausserhalb seiner Stege hält:
ohne Leisten, sonst mit Leisten um ihn -- dieselben Schritte wie an der
Stütze, mit dem Pilz als gestützter Fläche (4.3.6.6.2). Seine Fläche reicht
bis an die Enden der Stege; die wirksame Höhe reicht von der Zugbewehrung bis
zur Unterkante des Pilzes, d_v = d − 20 mm: 4.3.6.6.2 verweist für d_v auf
4.3.6.2, und Figur 21 misst d_v bis zur Höhe der gestützten Fläche; die 20 mm
sind eine Vorgabe des Herstellers. Den Widerstand des Pilzes selbst
(4.3.6.6.1) bestätigt der Hersteller.

MIT PLATTENBEREICHEN (:mod:`.bereiche`, :class:`Platz`):
Die Leisten an der Stütze sind so hoch, wie die Platte dort dick ist, und
bleiben c_nom vor jeder Stufe (:func:`.bewehrung.setzen`). ψ ist in (69)
dasselbe wie für V_Rd,c: die Drehung der Platte um die Stütze. Einen
Stahlpilz sucht das Werkzeug mit Bereichen nicht -- beides nach Vorgabe,
nicht nachgeschlagen. Dieselben Schritte gelten an der Stufe eines Bereichs
(:func:`am_ort`, :mod:`.stufenleisten`), mit eigenen Graden je Ort
(:attr:`Ort.ziele`).

EINHEITEN:
SI-Basis; Kräfte in N.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import TYPE_CHECKING, Callable, Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.ebene import konvexe_huelle
from opencivil.core.nachweis import NICHT_FUEHRBAR, NachweisUrteil, Vergleich
from opencivil.core.einheiten import MM2, N_PRO_MM2, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, aufgezaehlt, satzanfang, verbunden
from opencivil.core.wert import Wert, WertDef
from opencivil.durchstanzen import herleitung, produkte
from opencivil.durchstanzen.bereiche import Anteil, Dicken, Plattenbereich
from opencivil.durchstanzen.bewehrung import Vorschlag, bemessen
from opencivil.durchstanzen.herleitung import Index
from opencivil.durchstanzen.produkte import Stahlpilz
from opencivil.durchstanzen.systeme import System
from opencivil.durchstanzen.pruefung import (
    C_V_GRENZE, C_V_MINDERUNG, Leistenpruefung, Pilzbefund, Schnittpruefung, druckdiagonale,
    minderung, spannung, tabelle_21,
)
from opencivil.durchstanzen.schnitt import (
    ECKENBEREICH, Auswertung, Punkt, Schatten, Stueck, Stuetzenflaeche, kandidaten_stuetze,
    nachweisschnitt, schatten_am_schnitt,
)
from opencivil.durchstanzen.stufen import Bereichswerte

if TYPE_CHECKING:
    from opencivil.durchstanzen.nachweis import Durchstanzen

#: Die Fälle der vier Nachweise mit Durchstanzbewehrung (4.3.6.5.1), in der
#: Reihe von :attr:`Ort.ziele` -- an einem anderen Ort als der Stütze folgt ihm
#: sein :attr:`Ort.zusatz`.
FAELLE = (T("mit Durchstanzbewehrung"), T("Verformungsvermögen"), T("Betondruckdiagonale"),
          T("ausserhalb der Durchstanzbewehrung"))

#: Was die Herleitung zu ψ und d in (69) sagt, wo die Stütze in einem Bereich steht.
ZU_69_STUETZE = (T("In (69) gilt dasselbe ψ wie für V_Rd,c: ψ ist die Drehung der Platte um die "
                   "Stütze; d ist das an der Stütze – nach Vorgabe, nicht nachgeschlagen."))


@dataclass(frozen=True)
class Grundlage:
    """
    Was der Nachweis ohne Bewehrung schon gerechnet hat -- als Prüfung des
    Schnitts um die Stütze und als die Werte, mit denen seine Herleitung sie
    zeigt.
    """

    innen: Schnittpruefung
    d: Wert
    d_v: Wert
    k_e: Wert
    k_r: Wert
    k_g: Wert
    tau_cd: Wert
    u: Wert
    psi: Wert
    V_d: Wert
    """Die Querkraft im Schnitt um die Stütze, die Flächenlast darin abgezogen."""

    V_Rd_c: Wert
    masse: Dict[str, float]
    umriss: Tuple[Punkt, ...]


@dataclass(frozen=True)
class Platz:
    """
    Wo die Leisten liegen dürfen, wenn es Plattenbereiche gibt: ``h`` ist die
    Dicke, wo sie stehen, ``innerhalb`` der Bereich, in dem sie stehen, und
    ``hindernisse`` die übrigen -- von jeder Stufe bleiben sie c_nom weg.
    """

    h: Wert
    innerhalb: Tuple[Plattenbereich, ...] = ()
    hindernisse: Tuple[Plattenbereich, ...] = ()
    jenseits: Optional[Plattenbereich] = None
    """Was jenseits der Stufe von ``innerhalb`` liegt -- ``None``: die Platte. Fürs Bild."""

    dicken: Optional[Dicken] = None
    """Wo welche Dicke gilt: der äussere Schnitt zählt je Stelle mit ihrem d."""

    werte: Optional[Bereichswerte] = None
    """Wie die Herleitung die Bereiche zeigt -- mit ``dicken`` gesetzt, ohne Bereiche keine."""

    @property
    def mit_bereichen(self) -> bool:
        return bool(self.innerhalb or self.hindernisse)


@dataclass(frozen=True)
class Ort:
    """
    Wo die Leisten ansetzen: an der Stütze, um den Stahlpilz (4.3.6.6.2) oder
    an der Stufe eines Bereichs (:mod:`.stufenleisten`) -- die gestützte
    Fläche, der Schnitt um sie, die Grade ihrer Nachweise und die Werte, mit
    denen die Herleitung ihn zeigt.
    """

    zusatz: str
    """
    Was hinter dem Namen eines Urteils steht: leer an der Stütze, sonst
    «um den Stahlpilz» oder «an der Stufe von Bereich B1».
    """

    vorsilbe: str
    """Die Vorsilbe der Zwischenwerte, damit die Orte nebeneinander stehen können."""

    umriss: Tuple[Punkt, ...]
    r_zu: Callable[[float], Sequence[Stueck]]
    """Der geschlossene Schnitt im Abstand r um die gestützte Fläche."""

    pruefung: Schnittpruefung
    ausnahme: bool
    """Ob der Faktor des Gutachtens erhöht ist -- Innenstütze und Wandende."""

    schatten: Tuple[Schatten, ...]
    """Die Schatten der Aussparungen am Schnitt um diese Fläche: dort liegt keine Leiste."""

    ziele: Tuple[WertDef, ...]
    """Die Grade der vier Nachweise, in der Reihe von :data:`FAELLE`."""

    zu_69: str = ""
    """Was die Herleitung zu ψ und d in (69) sagt -- leer: nichts."""

    d_v: Optional[Wert] = None
    k_e: Optional[Wert] = None
    u: Optional[Wert] = None
    V_d: Optional[Wert] = None
    V_Rd_c: Optional[Wert] = None
    """Wie die Herleitung den Schnitt zeigt -- fehlt nur in der stummen Suche nach dem Pilz."""

    def fall(self, fall: str) -> str:
        """Der Name eines Falls hier: an der Stütze ``fall``, sonst «… um den Stahlpilz»."""
        return verbunden((fall, self.zusatz), " ") if self.zusatz else fall


@dataclass(frozen=True)
class _Werte:
    """
    Was jede Rechnung mit Bewehrung braucht, als Zahlen und als Werte der
    Herleitung. f_yd und E_s sind die des Stahls der Anker.
    """

    e: Eingaben
    g: Grundlage
    f_yd: Wert
    E_s: Wert
    f_ctm: Wert
    c_v: float
    h_A: Wert
    d_v_out: Wert
    platz: Platz

    def anteile(self, a: Auswertung) -> Tuple[Anteil, ...]:
        """
        Was vom äusseren Schnitt ``a`` je Stelle zählt, mit ihrem d -- ohne
        Plattenbereiche alles mit dem d des Orts.
        """
        if self.platz.dicken is None:
            return (Anteil(None, self.g.d.groesse.si, a.u),)
        return self.platz.dicken.anteile(a.je_stelle)


# ===========================================================================
# Der Nachweis
# ===========================================================================


def nachweisen(n: "Durchstanzen", e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Grundlage,
               platz: Optional[Platz] = None
               ) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung], Optional[Pilzbefund]]:
    """
    Die Durchstanzbewehrung an der Stütze suchen und mit ihr nachweisen --
    und wo die erste Druckdiagonale an einer Innenstütze bricht, einen
    Stahlpilz. Zurück kommen die Urteile, die Leisten und der Pilz, so weit es
    sie gibt. ``platz`` sagt, wo es Plattenbereiche gibt, wie dick die Platte
    an der Stütze ist und wo die Leisten liegen dürfen.
    """
    s, f = n.stelle, n.stelle.flaeche
    platz = platz or Platz(e["h"])
    p.titel(T("Durchstanzbewehrung"), ebene=3)
    werte = _werte(n, e, p, w, g, platz, "")
    stuetze = Ort("", "", g.umriss, lambda r: f.kandidaten(g.masse, r, g.d_v.groesse.si)[0].stuecke,
                  g.innen, f.k_sys_erhoeht,
                  tuple(schatten_am_schnitt(s.aussparungen, g.innen.auswertung.kandidat.stuecke,
                                            d_v=g.innen.d_v, achse=f.achse(g.masse))),
                  n.mit_graden, ZU_69_STUETZE if platz.innerhalb else "",
                  d_v=g.d_v, k_e=g.k_e, u=g.u, V_d=g.V_d, V_Rd_c=g.V_Rd_c)
    urteile, leisten = _am_ort(n, p, w, werte, stuetze)
    if leisten is not None and leisten.diagonale_haelt:
        return urteile, leisten, None
    if platz.mit_bereichen:
        p.hinweis(T("Mit Plattenbereichen sucht das Werkzeug noch keinen Stahlpilz. Eine grössere"
                    " Stütze, ein dickerer Bereich um sie oder ein besserer Beton."))
        return urteile, leisten, None
    if not f.stahlpilz:
        p.hinweis(T("Stahlpilze sind im Katalog nur für Innenstützen. Eine grössere Stütze, eine "
                    "dickere Platte oder ein besserer Beton."))
        return urteile, leisten, None
    gewaehlt = _pilz_suchen(n, werte)
    if gewaehlt is None:
        p.hinweis(T("Auch kein ZEUS-Stahlpilz reicht, der in diese Platte passt. Eine grössere "
                    "Stütze, eine dickere Platte oder ein besserer Beton."))
        return urteile, leisten, None
    return _mit_pilz(n, p, w, werte, *gewaehlt)


def am_ort(n: "Durchstanzen", e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Grundlage,
           platz: Platz, ort: Ort) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung]]:
    """
    Die Bewehrung an einem Ort ausser der Stütze -- der Stufe eines Bereichs
    (:mod:`.stufenleisten`) --, mit denselben Schritten wie an der Stütze,
    aber ohne Stahlpilz. ``g`` ist, was der Schnitt dort ohne Bewehrung
    gerechnet hat.
    """
    return _am_ort(n, p, w, _werte(n, e, p, w, g, platz, ort.vorsilbe), ort)


def _werte(n: "Durchstanzen", e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Grundlage,
           platz: Platz, k: str) -> _Werte:
    """
    Was jede Rechnung mit Bewehrung an einem Ort braucht (:class:`_Werte`),
    mit der Herleitung des Platzes für die Elemente -- ``k`` ist die Vorsilbe
    des Orts.
    """
    s = n.stelle
    system = s.system.regeln
    h, c, c_v = platz.h.groesse.si, e.g("c").si, e.g("c_v").si
    h_frei = w.laenge(f"{k}h_frei", r"h_{frei}", h - c - c_v)
    p.formel(h_frei, "@h - @c - @c_v", {"h": platz.h, "c": e["c"], "c_v": e["c_v"]},
             titel=T("Platz für die {system.ELEMENT} zwischen den Überdeckungen", system=system),
             name="Platz für die Durchstanzbewehrung")
    h_A = w.laenge(f"{k}h_A", "h_A", system.hoehe(h, c, c_v))
    p.wert(h_A, titel=system.hoehentext)
    return _Werte(e, g, e[s.anker.eingabename("f_yd")], e[s.anker.eingabename("E_s")],
                  e[s.beton.eingabename("f_ctm")], c_v, h_A,
                  w.laenge(f"{k}d_v_out", r"d_{v,out}", g.d.groesse.si - c_v), platz)


def _am_ort(n: "Durchstanzen", p: Protokoll, w: Zwischenwerte, werte: _Werte,
            ort: Ort) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung]]:
    """
    Die kleinste Bewehrung an ``ort`` mit ihren Nachweisen -- oder, wo keine
    passt, der Grund am Ort und die vier Urteile offen.
    """
    leisten = _suchen(n, werte, ort)
    if leisten is not None:
        return _leisten_schreiben(n, p, w, werte, ort, leisten), leisten
    hinweis, grund = _warum_keines(n, werte, ort)
    p.hinweis(hinweis)
    return [n.urteil(ziel, ort.fall(fall), NICHT_FUEHRBAR, grund)
            for ziel, fall in zip(ort.ziele, FAELLE)], None


def _warum_keines(n: "Durchstanzen", werte: _Werte, ort: Ort) -> Tuple[str, str]:
    """
    Warum keine Leiste gesetzt ist, als Hinweis und als Grund der Urteile:
    das System passt nicht in die Platte -- oder es fände Platz, liessen ihm
    die Stufen der Bereiche welchen. Das zweite prüft die Suche ohne die
    Bereiche; sie läuft nur hier, wo die erste nichts fand. Ausser an der
    Stütze nennt der Grund den Ort, denn ein Urteil steht auch allein.
    """
    platz, system = werte.platz, n.stelle.system.regeln
    if not platz.mit_bereichen or _suchen(n, replace(werte, platz=Platz(platz.h)), ort) is None:
        if not ort.zusatz:
            return system.warum_keines, system.KEINES
        return system.warum_keines, T("{wo}: {grund}", wo=satzanfang(ort.zusatz),
                                      grund=system.KEINES)
    if platz.innerhalb:
        grund = T("{bereich} ist zu klein für {leisten} {wo}", bereich=platz.innerhalb[0].titel,
                  leisten=system.LEISTEN, wo=ort.zusatz or T("an der Stütze"))
        stufe = T("seiner Stufe")
    else:
        grund = T("{wo} ist zu wenig Platz für {leisten}",
                  wo=satzanfang(ort.zusatz or T("neben der Stütze")), leisten=system.LEISTEN)
        stufe = T("den Stufen der Bereiche")
    return (T("{grund}: mit c_nom Abstand zu {stufe} behält keine {leiste} genug {element}.",
              grund=grund, stufe=stufe, leiste=system.LEISTE, element=system.ELEMENT),
            T("{grund}.", grund=grund))


def _verankerung_schreiben(p: Protokoll, c_v: float, d_v: float, eta: float,
                           system: System) -> str:
    """
    Ob die Elemente auf der Druckseite genügend verankert sind (5.5.3.11) --
    und was dann vor (68) und (70) steht: nichts, oder der Faktor 0.7.
    """
    grenze = f"d_v/6 = {C_V_GRENZE * d_v * 1e3:.0f} mm"
    if eta >= 1.0:
        p.text(T("c_v = {c_v:.0f} mm ≤ {grenze}: die {system.ELEMENT} sind auf der Druckseite "
                 "genügend verankert (SIA 262:2025, 5.5.3.11).",
                 c_v=c_v * 1000.0, grenze=grenze, system=system))
        return ""
    p.hinweis(T("c_v = {c_v:.0f} mm > {grenze}: die Verankerung der {system.ELEMENT} liegt auf "
                "der Druckseite zu tief, (68) und (70) tragen 30 % weniger (SIA 262:2025, "
                "5.5.3.11). Die {system.VERANKERUNG} höher setzen, wenn die Überdeckung es "
                "zulässt.", c_v=c_v * 1000.0, grenze=grenze, system=system))
    return rf"{C_V_MINDERUNG:g} \cdot "


def _tabelle_21_pruefen(p: Protokoll, d: float, vorschlag: Vorschlag) -> None:
    """
    Ein Hinweis, wo das Produkt Tabelle 21 überschreitet -- im Durchmesser
    oder im Abstand s_1 der Reihen (5.5.3.8, 5.5.3.12). Ob das Gutachten das
    nach 4.3.6.5.6 deckt, ist offen; die Prüfung hält es darum nicht fest.
    """
    grenzen = tabelle_21(d)
    if grenzen is None:
        return
    s_1 = max(vorschlag.abstaende[1:], default=0.0)
    zu_viel = []
    if vorschlag.typ.durchmesser > grenzen.durchmesser + 1e-9:
        zu_viel.append(T("⌀{phi:.0f} statt höchstens ⌀{grenze:.0f}",
                         phi=vorschlag.typ.durchmesser * 1e3, grenze=grenzen.durchmesser * 1e3))
    if s_1 > grenzen.s_1 + 1e-6:
        zu_viel.append(T("Reihen {s_1:.0f} mm statt höchstens {grenze:.0f} mm auseinander",
                         s_1=s_1 * 1000.0, grenze=grenzen.s_1 * 1000.0))
    if zu_viel:
        p.hinweis(T("Bei d = {d:.0f} mm lässt Tabelle 21 weniger zu, als das Produkt vorsieht: "
                    "{zu_viel} (SIA 262:2025, 5.5.3.8, 5.5.3.12). Ob das Gutachten des "
                    "Herstellers das deckt (4.3.6.5.6), ist zu prüfen.", d=d * 1e3,
                    zu_viel=aufgezaehlt(zu_viel)))


def _suchen(n: "Durchstanzen", werte: _Werte, ort: Ort) -> Optional[Leistenpruefung]:
    """Die kleinste Bewehrung des Systems für diesen Ort, mit ihrer Prüfung -- siehe :func:`.bewehrung.bemessen`."""
    s, g, e = n.stelle, werte.g, werte.e
    system = s.system.regeln
    k_sys = system.k_sys(werte.c_v, g.d.groesse.si, ort.ausnahme)
    eta = minderung(werte.c_v, ort.pruefung.d_v)

    def pruefen(vorschlag: Vorschlag) -> Leistenpruefung:
        aussen = Schnittpruefung(vorschlag.aussen, g.innen.regel, e.g("V_d").si, e.g("q_d").si,
                                 d_v=werte.d_v_out.groesse.si)
        return Leistenpruefung(
            vorschlag, ort.pruefung, aussen, werte.anteile(aussen.auswertung),
            k_r=g.k_r.groesse.si, psi=g.psi.groesse.si, k_g=g.k_g.groesse.si,
            tau_cd=g.tau_cd.groesse.si, c_v=werte.c_v,
            sigma_sd=spannung(werte.E_s.groesse.si, g.psi.groesse.si, werte.f_ctm.groesse.si,
                              werte.f_yd.groesse.si, g.d.groesse.si, vorschlag.typ.durchmesser),
            f_yd=werte.f_yd.groesse.si, k_sys=k_sys, eta=eta)

    return bemessen(
        system=system, d=g.d.groesse.si, d_v=ort.pruefung.d_v, d_v_out=werte.d_v_out.groesse.si,
        h_A=werte.h_A.groesse.si, r_2_zu=ort.r_zu, umriss=ort.umriss,
        innen=ort.pruefung.auswertung.kandidat.stuecke,
        raender=s.flaeche.raender(g.masse), aussparungen=s.aussparungen, schatten=ort.schatten,
        achse=s.flaeche.achse(g.masse),
        ueberdeckung=e.g("c").si, pruefen=pruefen,
        hindernisse=[b.ecken for b in werte.platz.hindernisse],
        innerhalb=[b.ecken for b in werte.platz.innerhalb],
        stelle=None if werte.platz.dicken is None else werte.platz.dicken.an)


#: Ein Nachweis mit Leisten: sein Vergleich und der Satz seines Urteils.
Teil = Tuple[Vergleich, str]


def _leisten_schreiben(n: "Durchstanzen", p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort,
                       pruefung: Leistenpruefung) -> List[NachweisUrteil]:
    """
    Die Nachweise mit diesen Leisten (4.3.6.5.1), wie die Prüfung sie
    gerechnet hat: je einer in den vier Teilen unten, in der Folge von
    :data:`FAELLE`. Jeder Teil schreibt seine Herleitung und gibt seinen
    Vergleich mit dem Satz seines Urteils zurück. Bis 2026-12-11 stand das
    in einer Funktion von 165 Zeilen.
    """
    _leisten_erklaeren(p, werte, ort, pruefung)
    gemindert = _verankerung_schreiben(p, werte.c_v, ort.pruefung.d_v, pruefung.eta,
                                       pruefung.vorschlag.system)
    ziel_mit, ziel_verformung, ziel_diagonale, ziel_aussen = ort.ziele
    mit, A_sw = _bewehrung_schreiben(p, w, werte, ort, pruefung, gemindert, ziel_mit)
    teile = (mit, _verformung_schreiben(p, w, werte, ort, pruefung, A_sw, ziel_verformung),
             _diagonale_schreiben(p, w, werte, ort, pruefung, gemindert, ziel_diagonale),
             _ausserhalb_schreiben(n, p, w, werte, ort, pruefung, ziel_aussen))
    return [n.urteil(ziel, ort.fall(fall), vergleich, satz)
            for ziel, fall, (vergleich, satz) in zip(ort.ziele, FAELLE, teile)]


def _leisten_erklaeren(p: Protokoll, werte: _Werte, ort: Ort, pruefung: Leistenpruefung) -> None:
    """Was vor den Nachweisen steht: die Regeln des Systems, wo Leisten enden, ob sie reichen."""
    vorschlag = pruefung.vorschlag
    system = vorschlag.system
    p.erklaerung(system.regeln(vorschlag, werte.h_A.formatiert(), ort.zusatz))
    _tabelle_21_pruefen(p, werte.g.d.groesse.si, vorschlag)
    if ort.schatten or len(vorschlag.gruppen) > 1 or werte.platz.mit_bereichen:
        enden = (T("Keine Leiste läuft über den Plattenrand oder durch eine Aussparung, auch nicht"
                   " zwischen zwei {system.ELEMENTEN}; zu beiden hält sie die Überdeckung c_nom, "
                   "sonst endet sie mit dem {system.ELEMENT} davor.", system=system)
                 if not werte.platz.mit_bereichen else
                 T("Keine Leiste läuft über den Plattenrand, durch eine Aussparung oder über die "
                   "Stufe eines Plattenbereichs, auch nicht zwischen zwei {system.ELEMENTEN}; zu "
                   "allen hält sie die Überdeckung c_nom, sonst endet sie mit dem {system.ELEMENT}"
                   " davor – an Stufen nach Vorgabe, nicht nachgeschlagen.", system=system))
        p.erklaerung(verbunden((
            enden, T("Im Schatten einer Aussparung zählt der Nachweisschnitt nicht (Figur 23d) – "
                     "dort liegt auch keine Leiste: Bewehrung, die diesen Teil quert, trüge nichts"
                     " zur gestützten Fläche.")), " "))
    if not pruefung.reicht:
        p.hinweis(system.KEINES_REICHT)


def _bewehrung_schreiben(p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort,
                         pruefung: Leistenpruefung, gemindert: str,
                         ziel: WertDef) -> Tuple[Teil, Wert]:
    """
    Die Querkraft für die Bewehrung gegen ihren Beitrag (66), (68), (69) --
    dazu die anrechenbare Bewehrung, mit der auch (67) rechnet.
    """
    g, k = werte.g, ort.vorsilbe
    vorschlag = pruefung.vorschlag
    system, typ = vorschlag.system, vorschlag.typ
    p.erklaerung(T("Die {system.ELEMENT} sind aus {system.STAHL}: in (67) und (69) gilt ihre "
                   "Fliessgrenze, nicht die der Biegebewehrung (4.3.6.5.4).", system=system))
    if ort.zu_69:
        p.erklaerung(ort.zu_69)
    phi = w.laenge(f"{k}phi_sw", r"\varnothing_{sw}", typ.durchmesser, stellen=0)
    sigma = w.wert(f"{k}sigma_sd", r"\sigma_{sd}", Groesse.aus_si(pruefung.sigma_sd, N_PRO_MM2), 0,
                   T("Spannung in der Durchstanzbewehrung"))
    p.formel(sigma, r"\min\left[\frac{@E_s \cdot @psi}{6} \cdot \left(1 + \frac{@f_ctm}{@f_yd} "
                    r"\cdot \frac{@d}{@phi}\right);\ @f_yd\right]",
             {"E_s": werte.E_s, "psi": g.psi, "f_ctm": werte.f_ctm, "f_yd": werte.f_yd, "d": g.d,
              "phi": phi},
             titel=T("Spannung in der Durchstanzbewehrung"), referenz="SIA 262:2025, 4.3.6.5.4, (69)",
             name="Spannung in der Durchstanzbewehrung")
    leisten = w.zahl(f"{k}n_L", "n_L", vorschlag.zaehlend, stellen=0)
    im_bereich = w.zahl(f"{k}n_A", "n_A", vorschlag.anrechenbar, stellen=0)
    p.erklaerung(T("Von einer langen Seite zählt der Nachweisschnitt nur 1.5·d_v von jeder Ecke "
                   "her (Figur 23a); ebenso zählen nur die {system.LEISTEN}, die ihn dort queren."
                   " Die übrigen stehen trotzdem, denn zwei {system.LEISTEN} stehen höchstens "
                   "e_max auseinander (5.5.3.9).", system=system))
    if vorschlag.zaehlend < len(vorschlag.leisten):
        p.text(T("Von den {anzahl} {system.LEISTEN} queren {vorschlag.zaehlend} "
                 "den Nachweisschnitt, wo er zählt: n_L = {vorschlag.zaehlend}.",
                 anzahl=len(vorschlag.leisten), system=system, vorschlag=vorschlag))
    p.erklaerung(T("Angerechnet werden die {system.ELEMENT} zwischen 0.35·d_v und d_v vom Rand "
                   "der gestützten Fläche: {vorschlag.anrechenbar} je Leiste.",
                   system=system, vorschlag=vorschlag))
    A_sw = w.wert(f"{k}A_sw", r"\sum A_{sw}", Groesse.aus_si(pruefung.A_sw, MM2), 0,
                  T("Anrechenbare Durchstanzbewehrung"))
    p.formel(A_sw, r"@n_L \cdot @n_A \cdot \frac{\pi \cdot @phi^{2}}{4}",
             {"n_L": leisten, "n_A": im_bereich, "phi": phi},
             titel=T("Anrechenbare Durchstanzbewehrung"), referenz="SIA 262:2025, 4.3.6.5.4",
             name="Anrechenbare Durchstanzbewehrung")
    V_Rd_s = w.kraft(f"{k}V_Rd_s", r"V_{Rd,s}", pruefung.V_Rd_s,
                     T("Beitrag der Durchstanzbewehrung"))
    p.formel(V_Rd_s, rf"{gemindert}@A_sw \cdot @k_e \cdot @sigma_sd",
             {"A_sw": A_sw, "k_e": ort.k_e, "sigma_sd": sigma},
             titel=(T("Beitrag der Durchstanzbewehrung, um 30 % gemindert") if gemindert else
                    T("Beitrag der Durchstanzbewehrung")),
             referenz="SIA 262:2025, 4.3.6.5.4, (68)" + (gemindert and "; 5.5.3.11"),
             name="Beitrag der Durchstanzbewehrung")
    V_d_s = w.kraft(f"{k}V_d_s", r"V_{d,s}", pruefung.V_d_s)
    p.formel(V_d_s, r"@V_d - @V_Rd_c", {"V_d": ort.V_d, "V_Rd_c": ort.V_Rd_c},
             titel=T("Querkraft für die Durchstanzbewehrung"), referenz="SIA 262:2025, 4.3.6.5.2, (66)",
             name="Querkraft für die Durchstanzbewehrung")
    v_s = Vergleich(V_d_s, V_Rd_s)
    v_s.bedingung(p, T("Querkraft für die Bewehrung gegen ihren Beitrag"))
    v_s.zeile(p, ziel)
    return (v_s, f"{vorschlag.name}: V_d,s = {V_d_s.formatiert()} kN "
                 f"{'≤' if v_s.erfuellt else '>'} V_Rd,s = {V_Rd_s.formatiert()} kN."), A_sw


def _verformung_schreiben(p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort,
                          pruefung: Leistenpruefung, A_sw: Wert, ziel: WertDef) -> Teil:
    """Das Verformungsvermögen (67): die halbe Querkraft gegen die fliessende Bewehrung."""
    k = ort.vorsilbe
    V_halb = w.kraft(f"{k}V_d_halb", r"V_d / 2", pruefung.V_halb)
    p.formel(V_halb, r"\frac{@V_d}{2}", {"V_d": ort.V_d}, titel=T("Die halbe Querkraft"),
             referenz="SIA 262:2025, 4.3.6.5.3, (67)", name="Halbe Querkraft für das Verformungsvermögen")
    V_Rd_v = w.kraft(f"{k}V_Rd_v", r"V_{Rd,v}", pruefung.V_Rd_v)
    p.formel(V_Rd_v, r"@A_sw \cdot @k_e \cdot @f_yd",
             {"A_sw": A_sw, "k_e": ort.k_e, "f_yd": werte.f_yd},
             titel=T("Durchstanzbewehrung an der Fliessgrenze"), referenz="SIA 262:2025, 4.3.6.5.3, (67)",
             name="Durchstanzbewehrung an der Fliessgrenze")
    v_v = Vergleich(V_halb, V_Rd_v)
    v_v.bedingung(p, T("Verformungsvermögen: die halbe Querkraft gegen die fliessende Bewehrung"))
    v_v.zeile(p, ziel)
    return v_v, (f"V_d/2 = {V_halb.formatiert()} kN {'≤' if v_v.erfuellt else '>'} "
                 f"ΣA_sw·k_e·f_yd = {V_Rd_v.formatiert()} kN.")


def _diagonale_schreiben(p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort,
                         pruefung: Leistenpruefung, gemindert: str, ziel: WertDef) -> Teil:
    """Die erste Betondruckdiagonale an der gestützten Fläche (70)."""
    g, k = werte.g, ort.vorsilbe
    system = pruefung.vorschlag.system
    d = g.d.groesse.si
    k_sys = w.zahl(f"{k}k_sys", r"k_{sys}", pruefung.k_sys, stellen=2)
    p.erklaerung(system.k_sys_text)
    p.wert(k_sys, titel=system.k_sys_titel(werte.c_v, d))
    V_Rd_max = w.kraft(f"{k}V_Rd_max", r"V_{Rd,max}", pruefung.V_Rd_max,
                       T("Widerstand der ersten Betondruckdiagonale"))
    p.formel(V_Rd_max, rf"{gemindert}\min\left[@k_sys \cdot @k_r;\ {produkte.GRENZE:g}\right] "
                       r"\cdot @tau_cd \cdot @d_v \cdot @u",
             {"k_sys": k_sys, "k_r": g.k_r, "tau_cd": g.tau_cd, "d_v": ort.d_v, "u": ort.u},
             titel=(T("Widerstand der ersten Betondruckdiagonale an der gestützten Fläche, um "
                      "30 % gemindert") if gemindert
                    else T("Widerstand der ersten Betondruckdiagonale an der gestützten Fläche")),
             referenz="SIA 262:2025, 4.3.6.5.8, (70)" + (gemindert and "; 5.5.3.11"),
             name="Widerstand der ersten Betondruckdiagonale")
    v_m = Vergleich(ort.V_d, V_Rd_max)
    v_m.bedingung(p, T("Querkraft gegen die erste Betondruckdiagonale"))
    v_m.zeile(p, ziel)
    if not v_m.erfuellt:
        p.hinweis(T("Die erste Betondruckdiagonale an der gestützten Fläche bricht vor der "
                    "Bewehrung: mehr Durchstanzbewehrung hilft nicht."))
    return v_m, (f"V_d = {ort.V_d.formatiert()} kN {'≤' if v_m.erfuellt else '>'} "
                 f"V_Rd,max = {V_Rd_max.formatiert()} kN.")


def _ausserhalb_schreiben(n: "Durchstanzen", p: Protokoll, w: Zwischenwerte, werte: _Werte,
                          ort: Ort, pruefung: Leistenpruefung, ziel: WertDef) -> Teil:
    """Der Schnitt ausserhalb der Bewehrung (4.3.6.5.10), um die äussersten Elemente."""
    e, g, k = werte.e, werte.g, ort.vorsilbe
    system = pruefung.vorschlag.system
    aussen = pruefung.aussen
    ix = Index("out", k)
    p.titel(ort.fall(T("Ausserhalb der Durchstanzbewehrung")), ebene=3)
    p.formel(werte.d_v_out, "@d - @c_v", {"d": g.d, "c_v": e["c_v"]},
             titel=T("Wirksame statische Höhe bis zur Verankerung der {system.ELEMENT}",
                     system=system),
             referenz="SIA 262:2025, 4.3.6.5.10, Figur 26",
             name="Wirksame statische Höhe im äusseren Nachweisschnitt")
    p.erklaerung(T("Der äussere Schnitt läuft im Abstand 0.5·d_v,out um die äussersten "
                   "{system.ELEMENT}.", system=system))
    u_0 = herleitung.rand(p, w, aussen.auswertung, ix=ix,
                          titel=T("Äusserer Nachweisschnitt, soweit er in der Platte liegt"),
                          referenz="SIA 262:2025, 4.3.6.5.10, Figur 26")
    u_red = herleitung.abzuege(
        p, w, aussen.auswertung, u_0, ix=ix,
        ecken_text=T("Von einer Geraden zwischen zwei äussersten {system.ELEMENTEN} zählen "
                     "höchstens 1.5·d_v,out von jedem Ende (Figur 26).", system=system),
        ecken_referenz="SIA 262:2025, 4.3.6.5.10, Figur 26")
    k_e = herleitung.k_e(p, w, aussen, ix=ix, an_der_stuetze=g.k_e)
    bereiche = werte.platz.werte
    je_stelle = bereiche is not None and any(abs(a.d - g.d.groesse.si) > 1e-9
                                             for a in pruefung.anteile)
    u = None if je_stelle else herleitung.wirksam(
        p, w, k_e, u_red, ix=ix, titel=T("Wirksamer Umfang des äusseren Nachweisschnitts"))
    V_d_out = herleitung.querkraft(
        p, w, e, aussen, ix=ix,
        titel_last=T("{n.stelle.plattenart.last} innerhalb des äusseren Schnitts", n=n),
        titel=T("Querkraft im äusseren Nachweisschnitt"))
    titel = T("Durchstanzwiderstand im äusseren Nachweisschnitt")
    if je_stelle:
        p.erklaerung(T("Der äussere Schnitt läuft durch Stellen verschiedener Dicke: jedes Stück "
                       "trägt mit k_r und d_v,out = d − c_v seiner Stelle, auch wo dort keine "
                       "{system.ELEMENT} stehen; k_e gilt für den ganzen Schnitt – nach Vorgabe, "
                       "nicht nachgeschlagen.", system=system))
        V_Rd_out = herleitung.stellen(
            p, w, e, pruefung.anteile, ix=ix, d=bereiche.d, h_B=bereiche.dicken, psi=g.psi,
            k_g=g.k_g, tau_cd=g.tau_cd, k_e=k_e, schnitt=T("äusseren Schnitt"), titel=titel,
            referenz="SIA 262:2025, 4.3.6.5.10", c_v=e["c_v"])
    else:
        V_Rd_out = herleitung.widerstand(
            p, w, aussen, ix=ix, k_r=g.k_r, tau_cd=g.tau_cd, d_v=werte.d_v_out, u=u, titel=titel,
            referenz="SIA 262:2025, 4.3.6.5.10, (58)")
    v_a = Vergleich(V_d_out, V_Rd_out)
    v_a.bedingung(p, T("Querkraft gegen den Widerstand ausserhalb der Bewehrung"))
    v_a.zeile(p, ziel)
    return v_a, (f"V_d,out = {V_d_out.formatiert()} kN {'≤' if v_a.erfuellt else '>'} "
                 f"V_Rd,c,out = {V_Rd_out.formatiert()} kN.")


# ===========================================================================
# Der Stahlpilz
# ===========================================================================


def _pilz_pruefen(n: "Durchstanzen", werte: _Werte, pilz: Stahlpilz) -> Pilzbefund:
    """Die gestützte Fläche des Pilzes und der Schnitt im Abstand d_v/2 um sie, geprüft ohne Leisten."""
    s, g, e = n.stelle, werte.g, werte.e
    umriss = tuple(konvexe_huelle(list(g.umriss) + list(pilz.armenden())))
    d_v = g.d.groesse.si - produkte.PILZ_UNTEN
    schnitt = nachweisschnitt(
        kandidaten_stuetze(Stuetzenflaeche(umriss), d_v / 2.0, ECKENBEREICH * d_v,
                           s.flaeche.raender(g.masse)),
        d_v=d_v, achse=s.flaeche.achse(g.masse), aussparungen=s.aussparungen)
    pruefung = Schnittpruefung(schnitt, g.innen.regel, e.g("V_d").si, e.g("q_d").si, d_v=d_v)
    return Pilzbefund(pilz, umriss, pruefung,
                      pruefung.V_Rd_c(g.k_r.groesse.si, g.tau_cd.groesse.si))


def _pilzort(n: "Durchstanzen", werte: _Werte, befund: Pilzbefund, d_v: Optional[Wert] = None,
             k_e: Optional[Wert] = None, u: Optional[Wert] = None, V_d: Optional[Wert] = None,
             V_Rd_c: Optional[Wert] = None) -> Ort:
    """Der Pilz als Ort der Leisten: seine Fläche, der Schnitt um ihn und dessen Schatten."""
    s = n.stelle
    huelle = befund.umriss
    return Ort(T("um den Stahlpilz"), "P_", huelle,
               lambda r: kandidaten_stuetze(Stuetzenflaeche(huelle), r, math.inf)[0].stuecke,
               befund.pruefung, True,
               tuple(schatten_am_schnitt(s.aussparungen, befund.pruefung.auswertung.kandidat.stuecke,
                                         d_v=befund.pruefung.d_v,
                                         achse=s.flaeche.achse(werte.g.masse))),
               n.mit_graden, d_v=d_v, k_e=k_e, u=u, V_d=V_d, V_Rd_c=V_Rd_c)


def _pilz_suchen(n: "Durchstanzen", werte: _Werte
                 ) -> Optional[Tuple[Pilzbefund, Optional[Leistenpruefung]]]:
    """
    Der kleinste ZEUS, der zwischen die Überdeckungen passt, über die Stütze
    hinausreicht und mit dem die Platte ausserhalb hält -- ohne Leisten oder
    mit Leisten um ihn, die alle Nachweise erfüllen.

    Ein Pilz, dessen Druckdiagonale nicht einmal mit dem ganzen Umfang um ihn
    hielte -- der Hülle samt dem Bogen d_v/2 rundum, ohne Abzüge, und mit dem
    grössten k_e der Regel, 1 nach (57) --, fällt weg, bevor sein Schnitt gerechnet wird: so
    bleibt die Suche schnell.
    """
    g, e = werte.g, werte.e
    k_e = g.innen.regel.hoechstens
    k_r, tau, d = g.k_r.groesse.si, g.tau_cd.groesse.si, g.d.groesse.si
    hoehe = e.g("h").si - produkte.PILZ_OBEN - produkte.PILZ_UNTEN
    weite = max(max(abs(x), abs(y)) for x, y in g.umriss)
    k_sys = n.stelle.system.regeln.k_sys(werte.c_v, d, True)
    d_v = d - produkte.PILZ_UNTEN
    for pilz in produkte.STAHLPILZE:
        if pilz.h > hoehe + 1e-9 or pilz.s / 2.0 < weite + produkte.PILZ_UEBERSTAND - 1e-9:
            continue
        huelle = konvexe_huelle(list(g.umriss) + list(pilz.armenden()))
        rand = sum(math.dist(huelle[i - 1], huelle[i]) for i in range(len(huelle)))
        flaeche = (abs(sum(huelle[i - 1][0] * huelle[i][1] - huelle[i][0] * huelle[i - 1][1]
                           for i in range(len(huelle)))) / 2.0
                   + rand * d_v / 2.0 + math.pi * d_v ** 2 / 4.0)
        if (druckdiagonale(k_sys, k_r, tau, d_v, k_e * (rand + math.pi * d_v))
                < e.g("V_d").si - e.g("q_d").si * flaeche):
            continue
        befund = _pilz_pruefen(n, werte, pilz)
        if befund.reicht:
            return befund, None
        if befund.pruefung.V_Rd_max(k_sys, k_r, tau) < befund.pruefung.V_d_red:
            continue
        leisten = _suchen(n, werte, _pilzort(n, werte, befund))
        if leisten is not None and leisten.reicht and leisten.diagonale_haelt:
            return befund, leisten
    return None


def _mit_pilz(n: "Durchstanzen", p: Protokoll, w: Zwischenwerte, werte: _Werte,
              befund: Pilzbefund, leisten: Optional[Leistenpruefung]
              ) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung], Pilzbefund]:
    """
    Die Herleitung mit dem gewählten Pilz: der Schnitt um ihn mit denselben
    Schritten wie um die Stütze, ohne Leisten oder mit Leisten um ihn.
    """
    e, g = werte.e, werte.g
    pilz = befund.pilz
    ix = Index("P")
    p.titel(T("Stahlpilz"), ebene=3)
    p.erklaerung(
        T("Ein Stahlpilz vergrössert die gestützte Fläche. Gewählt ist der kleinste, der zwischen"
          " die Überdeckungen passt – unten {unten:.0f} mm, oben "
          "{oben:.0f} mm, die Vorgaben der Software von AncoTech – und mit dem die "
          "Platte ausserhalb hält: {pilz.name} ({produkte.QUELLE_ZEUS}). Seine gestützte Fläche "
          "reicht bis an die Enden der Stege (4.3.6.6.2). Den Widerstand des Pilzes selbst "
          "(4.3.6.6.1) bestätigt der Hersteller.",
          unten=produkte.PILZ_UNTEN * 1000.0, oben=produkte.PILZ_OBEN * 1000.0, pilz=pilz,
          produkte=produkte))
    c_P = w.laenge("c_P", "c_P", produkte.PILZ_UNTEN, stellen=0)
    p.wert(c_P, titel=T("Beton unter dem Pilz"))
    d_v = w.laenge(ix.name("d_v"), r"d_{v,P}", befund.pruefung.d_v)
    p.formel(d_v, "@d - @c_P", {"d": g.d, "c_P": c_P},
             titel=T("Wirksame statische Höhe bis zur Unterkante des Pilzes"),
             referenz="SIA 262:2025, 4.3.6.6.2", name="Wirksame statische Höhe um den Stahlpilz")
    a = befund.pruefung.auswertung
    u_0 = herleitung.rand(p, w, a, ix=ix, titel=T("Schnitt um den Stahlpilz, soweit er in der "
                                                  "Platte liegt"),
                          referenz="SIA 262:2025, 4.3.6.6.2")
    u_red = herleitung.abzuege(
        p, w, a, u_0, ix=ix,
        ecken_text=T("Die Enden der Stege sind Ecken der gestützten Fläche: von einer Geraden "
                     "zwischen ihnen zählt nur, was höchstens 1.5·d_v von einem Ende entfernt "
                     "liegt."),
        ecken_referenz="SIA 262:2025, 4.3.6.2.3, Figur 23a")
    k_e = herleitung.k_e(p, w, befund.pruefung, ix=ix, an_der_stuetze=g.k_e)
    u = herleitung.wirksam(p, w, k_e, u_red, ix=ix,
                           titel=T("Wirksamer Umfang des Schnitts um den Stahlpilz"))
    V_d = herleitung.querkraft(
        p, w, e, befund.pruefung, ix=ix,
        titel_last=T("{n.stelle.plattenart.last} innerhalb des Schnitts um den Stahlpilz", n=n),
        titel=T("Querkraft im Schnitt um den Stahlpilz"))
    V_Rd_c = herleitung.widerstand(
        p, w, befund.pruefung, ix=ix, k_r=g.k_r, tau_cd=g.tau_cd, d_v=d_v, u=u,
        titel=T("Durchstanzwiderstand um den Stahlpilz, ohne Bewehrung"),
        referenz="SIA 262:2025, 4.3.6.6.2")
    v = Vergleich(V_d, V_Rd_c)
    v.bedingung(p, T("Querkraft gegen den Widerstand um den Stahlpilz"))
    if leisten is None:
        v.zeile(p, n.d_aussen)
        return [n.urteil(n.d_aussen, T("ausserhalb des Stahlpilzes"), v,
                         f"{pilz.name}: V_d,P = {V_d.formatiert()} kN ≤ "
                         f"V_Rd,c,P = {V_Rd_c.formatiert()} kN.")], None, befund
    p.erklaerung(T("Um den Pilz reicht der Beton allein nicht: dazu kommen "
                   "{n.stelle.system.regeln.LEISTEN}, bündig an den Pilz, mit den Nachweisen der "
                   "Durchstanzbewehrung (4.3.6.5.1).", n=n))
    ort = _pilzort(n, werte, befund, d_v, k_e, u, V_d, V_Rd_c)
    return _leisten_schreiben(n, p, w, werte, ort, leisten), leisten, befund
