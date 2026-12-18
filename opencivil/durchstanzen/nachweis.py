"""
opencivil/durchstanzen/nachweis.py -- der Durchstanznachweis nach SIA 262:2025, 4.3.6.

VERANTWORTUNG:
Der Nachweis :class:`Durchstanzen` an einer Durchstanzstelle: der
Durchstanzwiderstand ohne Durchstanzbewehrung (4.3.6.3) gegen den
Bemessungswert der Querkraft, mit allem, was er braucht -- der statischen
Höhe (4.3.6.2.1), dem Nachweisschnitt (4.3.6.2.2 und 4.3.6.2.3,
:mod:`.schnitt`), k_e (4.3.6.2.4 und 4.3.6.2.5), den Lasten im Schnitt
(4.3.6.2.6) und der Plattenrotation (4.3.6.4).

DIE RECHNUNG::

    V_Rd,c = k_r · τ_cd · d_v · u                              (58)
    k_r    = 1 / (0.45 + 0.18 · ψ · d · k_g)  ≤ 2              (59), d in mm
    ψ      = 1.5 · r_s / d · f_yd / E_s · (m_sd / m_Rd)^(3/2)   (60)
    u      = k_e · u_red

``u_red`` ist der Nachweisschnitt ohne das, was nach Figur 23 nicht zählt;
``d`` die mittlere statische Höhe der beiden Lagen der Zugbewehrung und
``d_v`` die wirksame -- gleich ``d``, solange die gestützte Fläche nicht in die
Platte reicht (Figur 21). ψ rechnet :mod:`.rotation`, mit den Momenten im
Stützstreifen.

PLATTENBEREICHE (4.3.6.2.7):
Steht die Stütze in Bereichen mit eigener Dicke, gilt an ihr deren d, ψ
rechnet mit dem kleinsten d um sie, und an jeder Stufe, wo der Bereich
dicker ist als die Platte darum, liegt ein weiterer Schnitt mit eigenem
Urteil (:mod:`.stufen`). Liegt ein Bereich neben der Stütze, kommt der
schwächste Schnitt durch verschiedene Dicken dazu, auch mit eigenem Urteil
(:mod:`.weg`); weiter draussen geht ein Bereich nicht ein. Bereiche an
Wänden rechnet das Werkzeug noch nicht; die Herleitung sagt es. Leisten
schlägt es an der Stütze vor, im innersten Bereich um sie und ausserhalb der
übrigen (:class:`.mit_bewehrung.Platz`), und an jeder Stufe zur Stütze hin,
deren Schnitt ohne sie nicht hält (:mod:`.stufenleisten`). An den Stufen der
Gegenseite und am Schnitt durch verschiedene Dicken zählen die Leisten an
der Stütze nicht, und dort schlägt es keine eigenen vor.

EINHEITEN:
SI-Basis; wo die Norm in mm rechnet (59), sagt es die Herleitung.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Dict, List, Optional, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, Nachweis, NachweisUrteil, Vergleich, grad_def,
)
from opencivil.core.einheiten import EINHEITSLOS, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.wert import Wert, WertDef
from opencivil.core.sprache import T, aufgezaehlt, satzanfang
from opencivil.durchstanzen import herleitung, mit_bewehrung, stufen, stufenleisten, weg
from opencivil.durchstanzen.bereiche import Dicken, Plattenbereich
from opencivil.durchstanzen.herleitung import STUETZE
from opencivil.durchstanzen.flaeche import Masse
from opencivil.durchstanzen.mit_bewehrung import Grundlage
from opencivil.durchstanzen.rotation import Rotation, plattenrotation
from opencivil.durchstanzen.pruefung import (
    KeExzentrizitaet, Leistenpruefung, Pilzbefund, Schnittpruefung, exzentrizitaet,
)
from opencivil.durchstanzen.schnitt import (
    Auswertung, Punkt, nachweisschnitt, schatten_am_schnitt,
)
from opencivil.durchstanzen.stelle import Durchstanzstelle, KeArt, mittlere_hoehe, statische_hoehen
from opencivil.durchstanzen.stufen import Bereichswerte, Stufe, Stufenwerte, Stuetzenhoehe
from opencivil.nachweis.querkraft_ohne_buegel import beiwert_k_g
from opencivil.querschnitt.platte import Richtung

#: Unter dieser Plattenrotation fehlt Verformungsvermögen, wenn keine
#: Durchstanzbewehrung nach (67) liegt (SIA 262:2025, 4.3.6.1.2).
ROTATION_MINDEST = 0.020

#: Was es ohne Durchstanzbewehrung nach (67) braucht (SIA 262:2025, 4.3.6.1.3).
TOTALEINSTURZ = T("Ohne Durchstanzbewehrung, die Bedingung (67) erfüllt, braucht es eine "
                  "Sicherung gegen Totaleinsturz nach 4.3.6.7 (4.3.6.1.3).")


def hinweis_verformungsvermoegen(p: Protokoll, psi: Wert) -> None:
    """
    Wo ψ höchstens :data:`ROTATION_MINDEST` ist, sagt der Hinweis, dass das
    Verformungsvermögen ohne Durchstanzbewehrung nicht nachgewiesen ist
    (4.3.6.1.2) -- für die Platte und das Fundament derselbe.
    """
    if psi.groesse.si <= ROTATION_MINDEST:
        p.hinweis(
            T("ψ = {psi_formatiert} ≤ {ROTATION_MINDEST:.3f}: das Verformungsvermögen ist "
              "ohne Durchstanzbewehrung nach Gleichung (67) nicht nachgewiesen – sonst sind "
              "die aufgezwungenen Verformungen nach 4.1.2 zu berücksichtigen (4.3.6.1.2).",
              psi_formatiert=psi.formatiert(), ROTATION_MINDEST=ROTATION_MINDEST))

#: Was der Nachweis nicht prueft, weil er die Lasten um die Stuetze nicht
#: kennt (SIA 262:2025, 4.3.6.2.3, vierter Fall).
EINZELLASTEN = (T("Nicht geprüft: Einzellasten über 0.2·V_d, die näher als 3·d_v am "
                  "Nachweisschnitt angreifen, verteilen die Querkraft im Schnitt ungleichmässig; "
                  "das Werkzeug kennt solche Lasten nicht (4.3.6.2.3)."))


@dataclass(frozen=True)
class Biegelage:
    """Eine Lage der Zugbewehrung über der Stütze, wie gerechnet -- fürs Bild der Leiste."""

    richtung: Richtung
    tiefe: float
    """Wie weit ihre Mitte unter der Oberfläche der Zugseite liegt: h − d in ihrer Richtung."""

    durchmesser: float
    abstand: float


@dataclass(frozen=True)
class Stufenbefund:
    """
    Eine Stufe mit ihrem Schnitt und seinem Widerstand -- der fehlt ohne
    Einwirkung und wo die Stufe keinen eigenen Schnitt hat -- und die Leisten
    an ihr, wo der Schnitt ohne sie nicht hält (:mod:`.stufenleisten`).
    """

    stufe: Stufe
    V_Rd_c: Optional[float] = None
    leisten: Optional[Leistenpruefung] = None


@dataclass(frozen=True)
class Stufenurteile:
    """
    Was die Schnitte an den Stufen ergeben: die Urteile in der Reihe der
    Stufen, unter ihnen die der Schnitte ohne eigene Leisten, die Grade ohne
    Bewehrung, wo Leisten stehen, und die Befunde.
    """

    urteile: Tuple[NachweisUrteil, ...]
    ohne_eigene: Tuple[NachweisUrteil, ...]
    werte: Dict[str, Groesse]
    befunde: Tuple[Stufenbefund, ...]


@dataclass(frozen=True)
class Wegbefund:
    """Der Schnitt durch verschiedene Dicken und sein Widerstand (:mod:`.weg`)."""

    schnitt: weg.Wegschnitt
    V_Rd_c: float


@dataclass(frozen=True)
class Durchstanzbefund:
    """
    Was der Nachweis gefunden hat -- für die Zusammenfassung und das Bild.
    Längen in m, Kräfte in N. Leisten und Stahlpilz stehen nur da, wo es sie
    braucht; jedes mit seinen eigenen Zahlen.
    """

    d: float
    innen: Schnittpruefung
    """Der Schnitt um die gestützte Fläche."""

    rotationen: Tuple[Rotation, ...]
    psi: float
    k_r: float
    V_Rd_c: float
    umriss: Tuple[Punkt, ...]
    aussparungen: Tuple[Tuple[Punkt, ...], ...]
    raender: Tuple[Tuple[Punkt, float], ...]
    """Je Plattenrand ein Punkt auf ihm und die Richtung, in die die Platte liegt (rad)."""

    lagen: Tuple[Biegelage, ...] = ()
    """Die beiden Lagen der Zugbewehrung, die äussere zuerst."""

    leisten: Optional[Leistenpruefung] = None
    """Die vorgeschlagene Durchstanzbewehrung mit ihren Nachweisen (4.3.6.5.1)."""

    pilz: Optional[Pilzbefund] = None
    """Der gewählte Stahlpilz; mit ``leisten`` stehen die Leisten um ihn."""

    stufen: Tuple[Stufenbefund, ...] = ()
    """Die Schnitte an den Stufen der Bereiche um die Stütze (:mod:`.stufen`)."""

    weg: Optional[Wegbefund] = None
    """Der Schnitt durch verschiedene Dicken -- wo ein Bereich neben der Stütze liegt."""

    platz: Optional[mit_bewehrung.Platz] = None
    """Wo die Leisten an der Stütze liegen dürfen -- mit ``leisten`` gesetzt."""

    @property
    def ohne_einwirkung(self) -> bool:
        """
        Ob die Stütze nichts trägt -- dann ist nichts durchzustanzen. Die eine
        Stelle für Nachweis und Grundriss: dort stand bis 2026-11-27
        «V_d = 0 ≤ V_Rd,c – erfüllt, α = ∞».
        """
        return self.innen.V_d == 0.0


@dataclass(frozen=True)
class Stuetzenschnitt:
    """
    Der Schnitt um die gestützte Fläche mit allem, was nicht von der
    Stützenkraft abhängt -- für Nachweis und Kennzahl derselbe. Ohne
    Plattenbereiche sind ``d`` und ``d_platte`` derselbe Wert, und ψ rechnet
    mit ihm und ``hoehen``.
    """

    masse: Dict[str, float]
    d: Wert
    """Die statische Höhe an der Stütze -- k_r und d_v rechnen mit ihr."""

    d_v: Wert
    hoehen: Dict[Richtung, Wert]
    """Die statischen Höhen der beiden Lagen in der Platte."""

    innen: Schnittpruefung
    k_e: Wert
    u: Wert
    e_u: Tuple[float, float]
    """Die Exzentrizität der Resultierenden zum Schwerpunkt des Schnitts, je Richtung."""

    d_platte: Wert
    """d der Platte, ausserhalb aller Bereiche."""

    hoehe: Optional[Stuetzenhoehe] = None
    bereiche: Optional[Bereichswerte] = None
    stufen: Tuple[Stufe, ...] = ()
    """Die Stufen um die Stütze, je mit ihrem Schnitt -- ohne Plattenbereiche keine."""

    netz: Optional[weg.Netz] = None
    """Wo die Schnitte durch verschiedene Dicken gesucht werden -- nur mit Bereichen neben ihr."""

    dicken: Optional[Dicken] = None
    """Die Platte und ihre Bereiche -- ohne Bereiche, und an Wänden, keine."""

    @property
    def rotation(self) -> Tuple[Wert, Dict[Richtung, Wert]]:
        """d und die beiden Lagen, mit denen ψ rechnet: die kleinsten um die Stütze."""
        b = self.bereiche
        if b is None or b.d_psi is None:
            return self.d_platte, self.hoehen
        return b.d_psi, b.lagen_psi


@dataclass(frozen=True)
class Widerstand:
    """Was an der Stütze von der Stützenkraft abhängt: ψ, k_r und V_Rd,c."""

    rotationen: Tuple[Rotation, ...]
    psi: Wert
    k_g: Wert
    k_r: Wert
    tau_cd: Wert
    V_Rd_c: Wert


class Stuetzenrechnung:
    """
    Was der Nachweis (:class:`Durchstanzen`) und die Kennzahl
    (:class:`~opencivil.durchstanzen.kennzahl.Durchstanzkennzahl`) an der
    Stütze gleich rechnen, je mit seiner Herleitung: den Schnitt um sie
    (:meth:`_schnitt`) und ihren Widerstand ohne Durchstanzbewehrung bei einer
    Stützenkraft (:meth:`_widerstand`). Beide sind Berechnungen einer
    ``stelle``; die Kennzahl rechnet den Widerstand still bei vielen Kräften
    und schreibt nur den letzten.
    """

    stelle: Durchstanzstelle
    id: str

    def _schnitt(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, V_d: float) -> Stuetzenschnitt:
        """
        Statische Höhe, Nachweisschnitt, k_e und wirksamer Umfang -- und die
        Schnitte an den Stufen der Plattenbereiche. ``V_d`` in N.
        """
        s, f = self.stelle, self.stelle.flaeche
        masse = {k: e.g(k).si for k in f.masse}
        d, hoehen = self._statische_hoehe(e, p, w)
        dicken, hoehe, bereiche, nah = self._bereiche(e, p, w, masse, d, hoehen)
        d_S = d if bereiche is None else bereiche.d_S
        d_v = w.laenge("d_v", "d_v", d_S.groesse.si)
        p.formel(d_v, "@d", {"d": d_S},
                 titel=T("Wirksame statische Höhe: die gestützte Fläche reicht nicht in die Platte"),
                 referenz="SIA 262:2025, 4.3.6.2.1, Figur 21", name="Wirksame Höhe ohne Abzug")
        dv = d_v.groesse.si
        schnitt = nachweisschnitt(f.kandidaten(masse, dv / 2.0, dv), d_v=dv,
                                  achse=f.achse(masse), aussparungen=s.aussparungen)
        a = schnitt.massgebend
        u_red = self._nachweisschnitt(e, p, w, a, d_v)
        resultierende = self._resultierende(e, masse)
        regel = (f.k_e_naeherung(a) if s.ke is KeArt.NAEHERUNG
                 else KeExzentrizitaet(resultierende))
        innen = Schnittpruefung(schnitt, regel, V_d, e.g("q_d").si, d_v=dv)
        p.titel(T("Momentenübertragung"), ebene=3)
        k_e = herleitung.k_e(p, w, innen, ix=STUETZE)
        u = herleitung.wirksam(p, w, k_e, u_red, ix=STUETZE,
                               titel=T("Wirksamer Umfang des Nachweisschnitts"))
        um_stufen: Tuple[Stufe, ...] = ()
        netz: Optional[weg.Netz] = None
        if hoehe is not None:
            stuetze, achse, q_d = f.form.flaeche(masse), f.achse(masse), e.g("q_d").si
            um_stufen = stufen.stufen(dicken, hoehe, stuetze, raender=f.raender(masse),
                                      achse=achse, aussparungen=s.aussparungen, regel=regel,
                                      V_d=V_d, q_d=q_d)
            if nah:
                schatten = schatten_am_schnitt(s.aussparungen, a.kandidat.stuecke, d_v=dv,
                                               achse=achse)
                netz = weg.Netz(dicken, hoehe.um, stuetze, raender=f.raender(masse),
                                aussparungen=s.aussparungen, schatten=schatten, d_v=dv,
                                k_e=k_e.groesse.si, regel=regel, V_d=V_d, q_d=q_d)
        return Stuetzenschnitt(masse, d_S, d_v, hoehen, innen, k_e, u,
                               exzentrizitaet(resultierende, a), d, hoehe, bereiche, um_stufen,
                               netz, dicken if hoehe is not None else None)

    def _bereiche(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, masse: Masse, d: Wert,
                  hoehen: Dict[Richtung, Wert]
                  ) -> Tuple[Optional[Dicken], Optional[Stuetzenhoehe], Optional[Bereichswerte],
                             Tuple[Plattenbereich, ...]]:
        """
        Die Plattenbereiche um die Stütze und die neben ihr, durch die ein
        Schnitt laufen kann -- nichts ohne Bereiche und an Wänden (Dateikopf).
        """
        s, f = self.stelle, self.stelle.flaeche
        if not s.bereiche:
            return None, None, None, ()
        if not f.hat_form:
            p.titel(T("Plattenbereiche"), ebene=3)
            p.hinweis(T("An {f.lage.mehrzahl} rechnet das Werkzeug Plattenbereiche noch nicht: "
                        "{aufgezaehlt_b_titel_for_b} gehen nicht ein.",
                        f=f, aufgezaehlt_b_titel_for_b=aufgezaehlt([b.titel for b in s.bereiche])))
            return None, None, None, ()
        dicken = Dicken(e.g("h").si, d.groesse.si, tuple(s.bereiche))
        stuetze = f.form.flaeche(masse)
        hoehe = stufen.an_der_stuetze(dicken, stuetze)
        nah, fern = weg.neben(dicken, hoehe.um, stuetze)
        werte = stufen.bereiche_schreiben(p, w, e, dicken, hoehe, d, hoehen)
        if fern:
            angaben = {"bereiche": aufgezaehlt([b.titel for b in fern]), "n": len(fern),
                       "weite": weg.REICHWEITE}
            p.hinweis(T("{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze und "
                        "den Bereichen um sie: so weit draussen wird kein Schnitt ohne "
                        "Durchstanzbewehrung massgebend, in diese Schnitte {n:geht er|gehen sie} "
                        "nicht ein – nach Vorgabe, nicht nachgeschlagen.", **angaben)
                      if hoehe.um else
                      T("{bereiche} {n:liegt|liegen} mehr als {weite:g}·d neben der Stütze: so "
                        "weit draussen wird kein Schnitt ohne Durchstanzbewehrung massgebend, in "
                        "diese Schnitte {n:geht er|gehen sie} nicht ein – nach Vorgabe, nicht "
                        "nachgeschlagen.", **angaben))
        return dicken, hoehe, werte, nah

    def _widerstand(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt,
                    V_d: Wert, ergebnis: Optional[WertDef] = None) -> Widerstand:
        """
        ψ, k_r und V_Rd,c bei der Stützenkraft ``V_d``: in Näherungsstufe 2
        wachsen die Momente im Stützstreifen mit ihr. ``ergebnis`` ist die
        Definition, die V_Rd,c belegt -- sonst ein Zwischenwert.
        """
        rotationen, psi = plattenrotation(self.stelle, e, p, w, g, V_d)
        p.titel(T("Durchstanzwiderstand"), ebene=3)
        k_g = beiwert_k_g(p, self.id, e["D_max"], e[self.stelle.beton.eingabename("f_ck")])
        k_r = herleitung.k_r(p, w, psi, g.d, k_g, ix=STUETZE,
                             titel=T("Beiwert für Bauteilgrösse, Plattenrotation und Grösstkorn"))
        tau = e[self.stelle.beton.eingabename("tau_cd")]
        tau_cd = w.wert("tau_cd", tau.symbol, tau.groesse, 4)
        V_Rd_c = herleitung.widerstand(p, w, g.innen, ix=STUETZE, k_r=k_r, tau_cd=tau_cd,
                                       d_v=g.d_v, u=g.u,
                                       titel=T("Durchstanzwiderstand ohne Durchstanzbewehrung"),
                                       referenz="SIA 262:2025, 4.3.6.3.1", ergebnis=ergebnis)
        return Widerstand(rotationen, psi, k_g, k_r, tau_cd, V_Rd_c)

    def _stufe_schreiben(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt,
                         r: Widerstand, st: Stufe,
                         V_d: Optional[Wert] = None) -> Optional[Stufenwerte]:
        """Der Schnitt an einer Stufe (:func:`.stufen.stufe_schreiben`) mit ψ und k_g der Stütze."""
        return stufen.stufe_schreiben(p, w, e, st, d=g.d_platte, werte=g.bereiche, psi=r.psi,
                                      k_g=r.k_g, tau_cd=r.tau_cd, k_e_stuetze=g.k_e,
                                      last=self.stelle.plattenart.last, V_d=V_d)

    def _weg_schreiben(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt,
                       r: Widerstand, ws: weg.Wegschnitt,
                       V_d: Optional[Wert] = None) -> Tuple[Wert, Wert]:
        """Der Schnitt durch verschiedene Dicken (:func:`.weg.schreiben`), ψ und k_g der Stütze."""
        return weg.schreiben(p, w, e, ws, d=g.d_platte, h_B=g.bereiche.dicken, psi=r.psi,
                             k_g=r.k_g, tau_cd=r.tau_cd, k_e_stuetze=g.k_e,
                             last=self.stelle.plattenart.last, V_d=V_d)

    # -- Statische Höhe -----------------------------------------------------

    def _statische_hoehe(self, e: Eingaben, p: Protokoll,
                         w: Zwischenwerte) -> Tuple[Wert, Dict[Richtung, Wert]]:
        """Die statischen Höhen der beiden Lagen in der Platte und ihr Mittel d (4.3.6.2.1)."""
        aussen = self.stelle.aussen
        si = statische_hoehen(e.g("h").si, e.g("c").si,
                              {Richtung.X: e.g("phi_x").si, Richtung.Y: e.g("phi_y").si}, aussen)
        hoehen: Dict[Richtung, Wert] = {}
        for r in (Richtung.X, Richtung.Y):
            k = r.value
            if r is aussen:
                vorlage = rf"@h - @c - \frac{{@phi_{k}}}{{2}}"
            else:
                vorlage = rf"@h - @c - @phi_{aussen.value} - \frac{{@phi_{k}}}{{2}}"
            hoehen[r] = w.laenge(f"d_{k}", f"d_{k}", si[r])
            lage = T("äusseren") if r is aussen else "inneren"
            p.formel(hoehen[r], vorlage, {"h": e["h"], "c": e["c"], "phi_x": e["phi_x"],
                                          "phi_y": e["phi_y"]},
                     titel=(T("Statische Höhe der Lage in {k} (aussen)", k=k) if r is aussen
                            else T("Statische Höhe der Lage in {k} (innen)", k=k)),
                     name=f"Statische Höhe der {lage} Lage")
        d = w.laenge("d", "d", mittlere_hoehe({r: v.groesse.si for r, v in hoehen.items()}))
        p.formel(d, r"\frac{@d_x + @d_y}{2}", {"d_x": hoehen[Richtung.X], "d_y": hoehen[Richtung.Y]},
                 titel=T("Mittlere statische Höhe der beiden Lagen der Zugbewehrung"),
                 referenz="SIA 262:2025, 4.3.6.2.1")
        return d, hoehen

    # -- Nachweisschnitt ----------------------------------------------------

    def _nachweisschnitt(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, a: Auswertung,
                         d_v: Wert) -> Wert:
        """
        Der Nachweisschnitt und was von ihm nicht zählt: ``u_red``, noch ohne
        k_e. Wo die gestützte Fläche eine Formel für u_0 kennt, steht sie da,
        sonst die Länge in der Platte; die Abzüge schreibt :mod:`.herleitung`,
        wie an jedem Schnitt.
        """
        f = self.stelle.flaeche
        p.titel(T("Nachweisschnitt"), ebene=3)
        formel = f.umfang(e, d_v, a)
        if formel is not None:
            u_0 = w.laenge("u_0", "u_0", formel.wert, stellen=0)
            p.formel(u_0, formel.vorlage, formel.eingaben, titel=formel.titel,
                     referenz=formel.referenz, name=formel.name)
        else:
            if a.kandidat.raender:
                p.erklaerung(
                    T("Der Schnitt endet am Plattenrand: so ist er kürzer als der geschlossene "
                      "(Figur 22d). Was jenseits des Rands läge, zählt nicht."))
            u_0 = herleitung.rand(p, w, a, ix=STUETZE,
                                  titel=T("Nachweisschnitt im Abstand d_v/2, soweit er in der "
                                          "Platte liegt"),
                                  referenz="SIA 262:2025, 4.3.6.2.2, Figur 22")
        return herleitung.abzuege(
            p, w, a, u_0, ix=STUETZE, ecken=f.ecken_abziehen,
            ecken_text=T("An den Ecken grosser gestützter Flächen ballt sich die Querkraft: von "
                         "einer geraden Strecke des Schnitts zählt nur, was höchstens 1.5·d_v von"
                         " einer Ecke entfernt liegt."),
            ecken_referenz="SIA 262:2025, 4.3.6.2.3, Figur 23a")

    def _resultierende(self, e: Eingaben, masse: Masse) -> Punkt:
        """
        Wo die Auflagerkraft angreift: in der Stützenachse, verschoben um die
        Exzentrizität e_x, e_y, wo k_e nach (57) sie liest. Von hier misst e_u
        an jedem Schnitt -- um die Stütze, um die äussersten Anker und um den Pilz.
        """
        ax, ay = self.stelle.flaeche.achse(masse)
        return (ax + (e.g("e_x").si if e.hat("e_x") else 0.0),
                ay + (e.g("e_y").si if e.hat("e_y") else 0.0))


class Durchstanzen(Stuetzenrechnung, Nachweis):
    """Der Durchstanznachweis an einer Durchstanzstelle -- siehe Dateikopf."""

    THEMA = T("Durchstanzen")
    ART = "DS"
    LANGNAME = T("Durchstanzen")

    def __init__(self, stelle: Durchstanzstelle) -> None:
        self.stelle = stelle
        basis = f"{stelle.id}.nachweis.durchstanzen"
        self.d_ohne: WertDef = grad_def(
            f"{basis}.ohne.erfuellungsgrad", r"\alpha_{eff,DS}",
            T("Erfüllungsgrad Durchstanzen ohne Durchstanzbewehrung"), "SIA 262:2025, 4.3.6.3")
        # Die Grade mit Durchstanzbewehrung (4.3.6.5.1). Braucht es keine, oder
        # schlägt das Werkzeug keine vor, fällt kein Urteil, und der Kern setzt
        # sie unbeschränkt.
        self.d_mit: WertDef = grad_def(
            f"{basis}.mit.erfuellungsgrad", r"\alpha_{eff,DS,s}",
            T("Erfüllungsgrad der Durchstanzbewehrung"), "SIA 262:2025, 4.3.6.5.2")
        self.d_verformung: WertDef = grad_def(
            f"{basis}.verformung.erfuellungsgrad", r"\alpha_{eff,DS,v}",
            T("Erfüllungsgrad Verformungsvermögen"), "SIA 262:2025, 4.3.6.5.3")
        self.d_diagonale: WertDef = grad_def(
            f"{basis}.diagonale.erfuellungsgrad", r"\alpha_{eff,DS,max}",
            T("Erfüllungsgrad erste Betondruckdiagonale"), "SIA 262:2025, 4.3.6.5.8")
        self.d_aussen: WertDef = grad_def(
            f"{basis}.aussen.erfuellungsgrad", r"\alpha_{eff,DS,out}",
            T("Erfüllungsgrad ausserhalb der Durchstanzbewehrung oder des Stahlpilzes"),
            "SIA 262:2025, 4.3.6.5.10; 4.3.6.6.2")
        # Je Plattenbereich der Grad an seiner Stufe; wo sie keinen Schnitt
        # hat, fällt kein Urteil.
        self.d_stufen: Dict[str, WertDef] = {b.name: grad_def(
            f"{basis}.stufe.{b.name}.erfuellungsgrad", rf"\alpha_{{eff,DS,{b.name}}}",
            T("Erfüllungsgrad an der Stufe von {b.titel}", b=b), stufen.REFERENZ)
            for b in stelle.bereiche}
        # Je Bereich zur Stütze hin die vier Grade mit Leisten an seiner Stufe.
        self.d_stufenleisten: Dict[str, Tuple[WertDef, ...]] = {
            b.name: stufenleisten.grade(basis, b) for b in stelle.bereiche
            if stufenleisten.moeglich(b)}
        # Am Schnitt durch verschiedene Dicken; ohne Bereich neben der Stütze kein Urteil.
        self.d_weg: WertDef = grad_def(
            f"{basis}.weg.erfuellungsgrad", r"\alpha_{eff,DS,W}",
            T("Erfüllungsgrad am Schnitt {weg.NAME}", weg=weg), weg.REFERENZ)
        bezuege = [Eingabebezug(n, stelle.id_von(n)) for n in stelle.eingaben()]
        bezuege += [stelle.beton.bezug(k) for k in ("f_ck", "f_ctm", "f_cd", "tau_cd")]
        bezuege += [stelle.stahl.bezug(k) for k in ("f_yd", "E_s")]
        bezuege += [stelle.anker.bezug(k) for k in ("f_yd", "E_s")]
        super().__init__(basis, ausgaben=[self.d_ohne, *self.mit_graden, *self.d_stufen.values(),
                                          *(d for x in self.d_stufenleisten.values() for d in x),
                                          *([self.d_weg] if stelle.bereiche else [])],
                         bezuege=bezuege,
                         titel=T("Durchstanzen – {stelle.name}", stelle=stelle),
                         referenz="SIA 262:2025, 4.3.6",
                         abschnitt=stelle.abschnitt)

    @property
    def mit_graden(self) -> Tuple[WertDef, ...]:
        """
        Die vier Grade mit Durchstanzbewehrung: die drei Nachweise nach
        4.3.6.5.1, der erste geteilt in den Beitrag der Bewehrung (66), (68)
        und das Verformungsvermögen (67).
        """
        return (self.d_mit, self.d_verformung, self.d_diagonale, self.d_aussen)

    def _stufen_pruefen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt,
                        r: Widerstand) -> Stufenurteile:
        """
        Die Schnitte an den Stufen, je mit eigenem Urteil (4.3.6.2.7). Hält
        einer zur Stütze hin nicht, kommen Leisten an seine Stufe
        (:mod:`.stufenleisten`): dann urteilen ihre vier Nachweise, und sein
        Grad bleibt ein Wert der Herleitung -- wie an der Stütze.
        """
        urteile: List[NachweisUrteil] = []
        ohne_eigene: List[NachweisUrteil] = []
        werte: Dict[str, Groesse] = {}
        befunde: List[Stufenbefund] = []
        for st in g.stufen:
            sw = self._stufe_schreiben(e, p, w, g, r, st)
            if sw is None:
                befunde.append(Stufenbefund(st))
                continue
            v = stufen.vergleich_schreiben(p, st, sw.V, sw.V_Rd_c)
            ziel = self.d_stufen[st.bereich.name]
            v.zeile(p, ziel)
            leisten = None
            if v.erfuellt or not stufenleisten.moeglich(st.bereich):
                kraefte = {"V_d": sw.V.formatiert(), "V_Rd": sw.V_Rd_c.formatiert()}
                text = (T("V_d = {V_d} kN ≤ V_Rd,c = {V_Rd} kN an der Stufe.", **kraefte)
                        if v.erfuellt else
                        T("V_d = {V_d} kN > V_Rd,c = {V_Rd} kN an der Stufe.", **kraefte))
                urteil = self.urteil(ziel, st.wo, v, text)
                urteile.append(urteil)
                ohne_eigene.append(urteil)
            else:
                mit, leisten = stufenleisten.nachweisen(self, e, p, w, g, r, st, sw)
                urteile += mit
                werte[ziel.id] = Groesse(v.grad, EINHEITSLOS)
            befunde.append(Stufenbefund(st, sw.V_Rd_c.groesse.si, leisten))
        return Stufenurteile(tuple(urteile), tuple(ohne_eigene), werte, tuple(befunde))

    def _weg_pruefen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt,
                     r: Widerstand) -> Tuple[List[NachweisUrteil], Optional[Wegbefund]]:
        """Der Schnitt durch verschiedene Dicken, mit eigenem Urteil (:mod:`.weg`)."""
        if g.netz is None:
            return [], None
        ws = g.netz.schnitt(r.psi.groesse.si, r.k_g.groesse.si, r.tau_cd.groesse.si)
        if ws is None:
            p.titel(T("Schnitt {weg.NAME}", weg=weg), ebene=3)
            p.text(g.netz.warum_keiner)
            return [], None
        V, V_Rd_c = self._weg_schreiben(e, p, w, g, r, ws)
        v = Vergleich(V, V_Rd_c)
        v.bedingung(p, T("Querkraft gegen den Widerstand am Schnitt {weg.NAME}", weg=weg))
        v.zeile(p, self.d_weg)
        urteil = self.urteil(self.d_weg, T("am Schnitt {weg.NAME}", weg=weg), v,
                             T("V_d = {v_formatiert} kN {if_v_erfuellt_else} V_Rd,c = "
                               "{v_rd_c_formatiert} kN am Schnitt {weg.NAME}.",
                               v_formatiert=V.formatiert(), if_v_erfuellt_else='≤' if v.erfuellt
                               else '>',
                               v_rd_c_formatiert=V_Rd_c.formatiert(),
                               weg=weg))
        return [urteil], Wegbefund(ws, V_Rd_c.groesse.si)

    def _platz(self, e: Eingaben, g: Stuetzenschnitt) -> mit_bewehrung.Platz:
        """
        Wo die Leisten an der Stütze liegen dürfen: im innersten Bereich um sie,
        so hoch, wie er dick ist, und ausserhalb aller Bereiche, die sie nicht
        umschliessen. Ohne Bereiche, und an Wänden, in der ganzen Platte.
        """
        if g.hoehe is None or g.bereiche is None or g.dicken is None:
            return mit_bewehrung.Platz(e["h"])
        um = g.hoehe.um[:1]
        return mit_bewehrung.Platz(
            g.bereiche.dicken[um[0].name] if um else e["h"], um,
            tuple(b for b in self.stelle.bereiche if b not in g.hoehe.um),
            g.dicken.aussen(um[0]) if um else None, g.dicken, g.bereiche)

    def _ohne_eigene(self, p: Protokoll, weitere: List[NachweisUrteil], *,
                     an_der_stuetze: bool) -> None:
        """
        Ein Hinweis, wo ein Schnitt ohne eigene Leisten nicht hält -- an einer
        Stufe auf der Gegenseite oder durch verschiedene Dicken: dort schlägt
        das Werkzeug noch keine Bewehrung vor, und die Leisten an der Stütze,
        wo es welche gibt, zählen nicht.
        """
        offen = [u.fall for u in weitere if not u.erfuellt]
        if not offen:
            return
        wo = satzanfang(aufgezaehlt(offen))
        system = self.stelle.system.regeln
        p.hinweis(T("{wo} zählen die {system.LEISTEN} an der Stütze nicht, und eigene schlägt das"
                    " Werkzeug dort noch nicht vor.", wo=wo, system=system) if an_der_stuetze else
                  T("{wo} schlägt das Werkzeug noch keine Durchstanzbewehrung vor.", wo=wo))

    # -- Rechnen ------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        s, f = self.stelle, self.stelle.flaeche
        w = Zwischenwerte(self.id)
        p.titel(T("Durchstanzen"))
        p.erklaerung(
            T("{f.lage.beschriftung} einer {s.plattenart.beschriftung}. Die Querkraft fliesst im "
              "Bereich der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt "
              "ihn der Beton allein. Wie viel, hängt davon ab, wie stark sich die Platte über der"
              " Stütze verdreht: je grösser die Rotation ψ, desto breiter der kritische Schubriss"
              " und desto kleiner k_r.", f=f, s=s))
        g = self._schnitt(e, p, w, e.g("V_d").si)
        p.titel(T("Bemessungswert der Querkraft"), ebene=3)
        V_d = herleitung.querkraft(p, w, e, g.innen, ix=STUETZE,
                                   titel_last=T("{s.plattenart.last} innerhalb des "
                                                "Nachweisschnitts", s=s),
                                   titel=T("Bemessungswert der Querkraft im Nachweisschnitt"))
        r = self._widerstand(e, p, w, g, e["V_d"])
        psi, V_Rd_c = r.psi, r.V_Rd_c
        umriss = tuple(f.umriss(g.masse, g.d_v.groesse.si))
        befund = Durchstanzbefund(
            d=g.d.groesse.si, innen=g.innen, rotationen=r.rotationen, psi=psi.groesse.si,
            k_r=r.k_r.groesse.si, V_Rd_c=V_Rd_c.groesse.si, umriss=umriss,
            aussparungen=tuple(s.aussparungen),
            raender=tuple(((h.c * h.n[0], h.c * h.n[1]), math.atan2(-h.n[1], -h.n[0]))
                          for h in f.raender(g.masse)),
            lagen=tuple(Biegelage(lage, e.g("h").si - g.hoehen[lage].groesse.si,
                                  e.g(f"phi_{lage.value}").si, e.g(f"s_{lage.value}").si)
                        for lage in (s.aussen, s.aussen.gegenrichtung)),
            stufen=tuple(Stufenbefund(st) for st in g.stufen))
        if befund.ohne_einwirkung:
            # Ohne Stützenkraft ist nichts durchzustanzen -- bis 2026-11-19 stand
            # eine frische Stelle als «erfüllt, ∞» in der Zusammenfassung.
            p.text(OHNE_EINWIRKUNG)
            return Ausfuehrung({}, [self.urteil(self.d_ohne, T("ohne Durchstanzbewehrung"),
                                                UNBESCHRAENKT, OHNE_EINWIRKUNG)], befund)
        p.hinweis(EINZELLASTEN)
        v = Vergleich(V_d, V_Rd_c)
        v.bedingung(p, T("Querkraft gegen Durchstanzwiderstand"))
        v.zeile(p, self.d_ohne)
        an_stufen = self._stufen_pruefen(e, p, w, g, r)
        an_weg, wegbefund = self._weg_pruefen(e, p, w, g, r)
        weitere = [*an_stufen.urteile, *an_weg]
        ohne_eigene = [*an_stufen.ohne_eigene, *an_weg]
        befund = replace(befund, stufen=an_stufen.befunde, weg=wegbefund)
        if not v.erfuellt and f.vorschlag:
            platz = self._platz(e, g)
            urteile, leisten, pilz = mit_bewehrung.nachweisen(self, e, p, w, Grundlage(
                innen=g.innen, d=g.d, d_v=g.d_v, k_e=g.k_e, k_r=r.k_r, k_g=r.k_g,
                tau_cd=r.tau_cd, u=g.u,
                psi=psi, V_d=V_d, V_Rd_c=V_Rd_c, masse=g.masse, umriss=umriss), platz)
            self._ohne_eigene(p, ohne_eigene, an_der_stuetze=leisten is not None)
            # Der Grad ohne Bewehrung bleibt ein Wert der Herleitung, ohne Urteil.
            return Ausfuehrung({self.d_ohne.id: Groesse(v.grad, EINHEITSLOS), **an_stufen.werte},
                               [*urteile, *weitere],
                               replace(befund, leisten=leisten, pilz=pilz, platz=platz))
        alle = v.erfuellt and all(u.erfuellt for u in weitere)
        if not alle and not f.vorschlag:
            p.hinweis(T("Für {f.lage.mehrzahl} schlägt das Werkzeug noch keine "
                        "Durchstanzbewehrung vor.", f=f))
        elif not alle:
            self._ohne_eigene(p, ohne_eigene, an_der_stuetze=False)
        else:
            hinweis_verformungsvermoegen(p, psi)
        if alle:
            p.hinweis(TOTALEINSTURZ)
        urteil = self.urteil(
            self.d_ohne, T("ohne Durchstanzbewehrung"), v,
            f"V_d = {V_d.formatiert()} kN {'≤' if v.erfuellt else '>'} "
            f"V_Rd,c = {V_Rd_c.formatiert()} kN.")
        return Ausfuehrung(an_stufen.werte, [urteil, *weitere], befund)

