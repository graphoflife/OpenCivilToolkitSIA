"""
opencivil/projekt/pfahl.py -- ein Einzelpfahl, wie die Oberflaeche ihn beschreibt.

VERANTWORTUNG:
Der :class:`PfahlEintrag`: Art und Masse des Pfahls, sein Querschnitt, die
Schichten des Baugrunds, das Grundwasser, worauf der äussere Widerstand
beruht, wie der Kopf gehalten ist, und die Kräfte am Kopf -- als
speicherbare Datenklasse. Gerechnet wird in :mod:`opencivil.pfahl`.

DIE VORGABEN:
Gesetzt, damit sich gleich etwas rechnen lässt, aus keiner Quelle: ein
Bohrpfahl mit D = 900 mm und L = 10 m, der Kopf 1 m unter Terrain, das
Grundwasser am Terrain, auf der sicheren Seite wie beim Grundbruch; zwölf
Stäbe ⌀ 20 mit einer Wendel ⌀ 10 und 75 mm Überdeckung, dem grössten Wert
von SIA 267:2013, 9.6.3.2.6. Eine Schicht, 20 m Kies mit φ'_k = 30° und
K = 0.5, etwa K_0 = 1 − sin φ'_k (Kap. 2.7), und δ = φ'_k, wie das Buch
für raue Pfähle sagt (Kap. 12.5); undrainiert α = 0.6, sein Wert für
Bohrpfähle in weichem Ton. η_a kommt aus der Grundlage, ihr Grenzwert,
von Hand mit 0.7, dem Grenzwert einer Berechnung; η_i = 0.8 ist der
Grenzwert ohne Prüfung der Integrität, quer zur Achse η_a,tr = 0.7: der
Querwiderstand wird immer gerechnet. Der Fuss trägt mit einem eingegebenen
Spitzendruck q_b,k = 2000 kPa (Benutzer, 2026-11-27; bis dahin gerechnet).
Der Mikropfahl hat ein Rohr 114.3 × 10 mm ohne Abrostung, bis jemand eine
angibt. Der Verformungsmodul E_s,k = 30 MN/m² ist der des Beispiels im Buch
zu Cassans Federn (Kap. 12.8); der Kopf dreht sich frei, und die Bettung
quer wächst bis 2 m unter Terrain von null an.

Die Namen der Schichten müssen nicht verschieden sein, wie bei der Setzung:
die Werte tragen die Nummer der Schicht.

Seit 2026-11-27 ist das Grundwasser ein Material, eine Flüssigkeit, wie beim
Grundbruch: statt γ_w = 10 kN/m³ wählt der Pfahl das Wasser des Projekts.
Ob jede Schicht schwerer ist als es, prüft der Aufbau
(:mod:`opencivil.projekt.aufbau.pfahl`) -- nur er kennt sein Gewicht.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Iterator, List

from opencivil.core.einheiten import KN, KN_PRO_M3, KNM, KPA, M, MM, MN_PRO_M2
from opencivil.core.sprache import T
from opencivil.geotechnik.verhalten import fehlende_festigkeit
from opencivil.pfahl.boden import Mantel
from opencivil.pfahl.pfahl import (
    ETA_I_HOECHSTENS, JE_SCHICHT, VORGABEN, Abscheren, Grundlage, Kopf, Pfahlart, Spitze,
    Tragglied, Umrechnung, quer_belastet,
)
from opencivil.projekt.boden import Festigkeitswerte
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.fallnamen import Fallnamen
from opencivil.projekt.felder import bereich
from opencivil.projekt.lesen import lesen
from opencivil.projekt.materialfelder import materialfeld, wenn
from opencivil.projekt.meldung import ProjektFehler, ort_unter
from opencivil.projekt.namen import erster_name


@dataclass
class PfahlschichtEintrag(Festigkeitswerte):
    """
    Eine Schicht des Baugrunds, vom Terrain an nach unten -- siehe
    :class:`~opencivil.pfahl.boden.Pfahlschicht`. Womit sie traegt, erbt sie
    von :class:`~opencivil.projekt.boden.Festigkeitswerte`, wie Grundbruch
    und Boeschung.
    """

    IM_ORT = T("Schicht")
    VORGABEN = JE_SCHICHT

    name: str
    d: float = bereich(20.0, heisst=T("Dicke d"), einheit=M, ueber=0.0)
    gamma: float = bereich(20.0, heisst=T("Raumlast γ"), einheit=KN_PRO_M3, ueber=0.0)
    mantel: Mantel = Mantel.RECHNEN
    q_s: float = bereich(50.0, heisst="q_s,k", einheit=KPA, ab=0.0)
    K: float = bereich(0.5, heisst="K", ab=0.0)
    delta_faktor: float = bereich(1.0, heisst="δ/φ'_k", ab=0.0, bis=1.0)
    """
    Höchstens eins: zwischen Pfahl und Boden reibt es nie stärker als im Boden
    -- nach Vorgabe, nicht nachgeschlagen.
    """

    alpha: float = bereich(0.6, heisst="α", ab=0.0, bis=1.0)
    """
    Höchstens eins: die Adhäsion erreicht höchstens die Scherfestigkeit -- nach
    Vorgabe, nicht nachgeschlagen.
    """

    E_s: float = bereich(30.0, heisst=T("Verformungsmodul E_s,k"), einheit=MN_PRO_M2, ueber=0.0)


@dataclass
class PfahlkombinationEintrag(Beschreibung):
    """
    Eine Einwirkung auf den Pfahlkopf: die Normalkraft in kN, Druck positiv,
    die Querkraft in kN und das Moment in kNm -- siehe
    :class:`~opencivil.pfahl.pfahl.Kombination`.
    """

    IM_ORT = T("Kombination")

    name: str
    N_Ed: float = bereich(1000.0, heisst="Normalkraft N_Ed, Druck positiv", einheit=KN)
    H_Ed: float = bereich(0.0, heisst="Querkraft H_Ed", einheit=KN)
    M_Ed: float = bereich(0.0, heisst="Moment M_Ed", einheit=KNM)
    aktiv: bool = True
    """Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen."""


@dataclass
class PfahlEintrag(BauteilEintrag):
    """Ein Einzelpfahl in seinem Baugrund, mit seinen Einwirkungen -- siehe Dateikopf."""

    BEZEICHNUNG = T("Pfahl")
    STAMM = T("Pfahl")
    VORGABEN = VORGABEN

    kennung: str
    name: str

    art: Pfahlart = Pfahlart.BOHRPFAHL
    beton: str = materialfeld("beton", wirkt=wenn("art", Pfahlart.BOHRPFAHL))
    """Kennung des Betons -- er wirkt nur beim Bohrpfahl."""

    stahl: str = materialfeld("betonstahl")
    """Kennung des Stahls: die Längsbewehrung des Bohrpfahls, das Tragglied des Mikropfahls."""

    D: float = bereich(900.0, heisst=T("Durchmesser D"), einheit=MM, ueber=0.0)
    L: float = bereich(10.0, heisst=T("Länge L"), einheit=M, ueber=0.0)
    t_K: float = bereich(1.0, heisst=T("Tiefe des Kopfs t_K"), einheit=M, ab=0.0)
    t_w: float = bereich(0.0, heisst=T("Tiefe des Grundwassers t_w"), einheit=M, ab=0.0)
    wasser: str = materialfeld("fluessigkeit")
    """Kennung des Grundwassers, einer Flüssigkeit -- bis 2026-11-27 die Zahl γ_w."""

    grundlage: Grundlage = Grundlage.BERECHNUNG
    umrechnung: Umrechnung = Umrechnung.GRUNDLAGE
    """Ob η_a der Grenzwert der Grundlage ist oder :attr:`eta_a` von Hand."""

    eta_a: float = bereich(0.7, heisst="η_a", ueber=0.0, bis=1.0)
    """
    Von Hand höchstens der Grenzwert der Grundlage -- das weist schon die
    Maske ab und prüft :meth:`regeln`. Aus der Grundlage zählt er nicht.
    """

    R_ak: float = bereich(1000.0, heisst=T("R_a,k auf Druck"), einheit=KN, ab=0.0)
    R_ak_zug: float = bereich(500.0, heisst=T("R_a,k auf Zug"), einheit=KN, ab=0.0)
    spitze: Spitze = Spitze.EINGEBEN
    abscheren: Abscheren = Abscheren.OERTLICH
    q_b: float = bereich(2000.0, heisst="q_b,k", einheit=KPA, ab=0.0)

    eta_i: float = bereich(0.8, heisst="η_i", ueber=0.0, bis=ETA_I_HOECHSTENS)
    n: int = bereich(12, heisst=T("Zahl der Stäbe n"), ab=1)
    phi_l: float = bereich(20.0, heisst=T("⌀ der Stäbe"), einheit=MM, ueber=0.0)
    c: float = bereich(75.0, heisst=T("Überdeckung c"), einheit=MM, ab=0.0)
    phi_w: float = bereich(10.0, heisst=T("⌀ der Wendel"), einheit=MM, ab=0.0)
    s_w: float = bereich(150.0, heisst=T("Ganghöhe der Wendel s_w"), einheit=MM, ueber=0.0)
    tragglied: Tragglied = Tragglied.ROHR
    d_a: float = bereich(114.3, heisst=T("Aussendurchmesser d_a"), einheit=MM, ueber=0.0)
    t_r: float = bereich(10.0, heisst=T("Wanddicke t"), einheit=MM, ueber=0.0)
    dt: float = bereich(0.0, heisst=T("Abrostung Δt"), einheit=MM, ab=0.0)

    kopf: Kopf = Kopf.FREI
    t_red: float = bereich(2.0, heisst=T("Tiefe der Abminderung t_red"), einheit=M, ab=0.0)
    eta_tr: float = bereich(0.7, heisst="η_a,tr", ueber=0.0, bis=1.0)
    """
    Höchstens der Grenzwert einer Berechnung: R_tr,k wird immer aus den
    Schichten gerechnet (SIA 267:2013, 9.5.2.3.2) -- das prüft :meth:`regeln`.
    """

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    schichten: List[PfahlschichtEintrag] = field(default_factory=list)
    """Vom Terrain an nach unten."""

    kombinationen: List[PfahlkombinationEintrag] = field(default_factory=list)

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *, sprache: str = "de") -> "PfahlEintrag":
        """Ein frischer Pfahl, wie die Oberflaeche ihn anlegt: mit einer Schicht und einer Kombination."""
        return cls(kennung=kennung, name=name,
                   schichten=[PfahlschichtEintrag(name=erster_name(T("Schicht"), sprache))],
                   kombinationen=[PfahlkombinationEintrag(
                       name=erster_name(T("Kombination"), sprache))])

    @property
    def schichten_tragen(self) -> bool:
        """
        Ob die Festigkeit der Schichten in eine Rechnung eingeht: ohne R_a,k
        aus einem Versuch immer, mit ihm nur, wenn eine Kombination den Pfahl
        quer belastet -- der Erdwiderstand quer kommt aus den Schichten.
        """
        return not self.grundlage.aus_versuch or any(
            quer_belastet(k.H_Ed, k.M_Ed, self.kopf) for k in self.kombinationen if k.aktiv)

    @property
    def bohrpfahl(self) -> bool:
        return self.art is Pfahlart.BOHRPFAHL

    def schicht(self, name: str, **felder: Any) -> PfahlschichtEintrag:
        """
        Eine Schicht unten anfügen -- Dicke in m, Raumlast in kN/m³, Winkel in
        Grad, Spannungen in kPa, den Verformungsmodul in MN/m²; ``verhalten``
        und ``mantel`` als Wort, wie in der Datei: ``verhalten="undrainiert"``.
        """
        eintrag = lesen(PfahlschichtEintrag, {"name": name, **felder}, T("Schicht '{name}'",
                                                                         name=name))
        self.schichten.append(eintrag)
        return eintrag

    def kombination(self, name: str, *, N_Ed: float, H_Ed: float = 0.0,
                    M_Ed: float = 0.0) -> PfahlkombinationEintrag:
        """Eine Kombination anfügen -- N_Ed und H_Ed in kN, Druck positiv, M_Ed in kNm."""
        eintrag = PfahlkombinationEintrag(name=name, N_Ed=N_Ed, H_Ed=H_Ed, M_Ed=M_Ed)
        self.kombinationen.append(eintrag)
        return eintrag

    @property
    def boden_unter_dem_fuss(self) -> bool:
        """Ob die Schichten tiefer reichen als der Fuss -- nur dann trägt ihn Boden."""
        return self.t_K + self.L < sum(s.d for s in self.schichten)

    def fallnamen(self) -> List[Fallnamen]:
        """Die Namen der Kombinationen muessen sich unterscheiden."""
        return [Fallnamen.aus("kombinationen", T("Kombination"), self.kombinationen)]

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Hält auf, was mehrere Felder zusammen unmöglich machen, bevor daraus
        ein Widerstand wird. Wie beim Grundbruch vor dem Rechnen und nicht
        beim Öffnen: eine Datei mit unmöglichen Zahlen soll sich öffnen und
        korrigieren lassen. Zuletzt, was an Boden noch fehlt
        (:meth:`_baugrund`). Jede dieser Meldungen hält nur den Pfahl auf,
        nicht das Projekt (:meth:`~opencivil.projekt.aufbau.kern.Aufbau.unfertig`).
        """
        if self.umrechnung is Umrechnung.HAND and self.eta_a > self.grundlage.eta_grenze:
            yield ProjektFehler(
                T("η_a = {self.eta_a:g} liegt über {self.grundlage.eta_grenze:g}, dem Grenzwert "
                  "für «{self.grundlage.beschriftung}» ({self.grundlage.referenz}).", self=self),
                wo=wo, falsch=True)
        berechnung = Grundlage.BERECHNUNG
        if self.eta_tr > berechnung.eta_grenze:
            yield ProjektFehler(
                T("η_a,tr = {self.eta_tr:g} liegt über {berechnung.eta_grenze:g}, dem Grenzwert "
                  "für einen gerechneten Widerstand ({berechnung.referenz}); quer wird er immer "
                  "gerechnet.", self=self, berechnung=berechnung), wo=wo, falsch=True)
        if self.schichten_tragen:
            yield from self._festigkeiten(wo)
        yield from self._bewehrung(wo) if self.bohrpfahl else self._tragglied(wo)
        yield from self._baugrund(wo)

    def _baugrund(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Was einem gerechneten R_a,k an Boden noch fehlt. Bis 2026-11-19 hielt
        es das ganze Projekt auf, bis 2026-11-20 fragte die Baufunktion
        eigens danach. Mit R_a,k aus einem Versuch fehlt nichts: dann braucht
        es die Schichten nur quer.
        """
        if self.grundlage.aus_versuch:
            return
        if not self.schichten:
            yield ProjektFehler(T("noch keine Schicht – eine anlegen oder R_a,k aus einem Versuch"
                                  " eingeben."), wo=wo)
        elif not self.boden_unter_dem_fuss:
            yield ProjektFehler(
                T("der Fuss liegt in {fuss:g} m, die Schichten reichen bis "
                  "{bis:g} m – unter dem Fuss fehlt noch Boden, der ihn trägt.",
                  fuss=self.t_K + self.L, bis=sum((s.d for s in
                  self.schichten))), wo=wo)

    def _festigkeiten(self, wo: str) -> Iterator[ProjektFehler]:
        """Was jede Schicht haben muss, damit ihr Widerstand eine Zahl wird."""
        for i, s in enumerate(self.schichten, start=1):
            if (satz := fehlende_festigkeit(s)) is not None:
                schicht = ort_unter(wo, T("Schicht {nummer}", nummer=i))
                yield ProjektFehler(T("{satz}.", satz=satz), wo=schicht, falsch=True)

    def _bewehrung(self, wo: str) -> Iterator[ProjektFehler]:
        """Die Längsstäbe müssen im Kreis Platz haben, ohne sich zu berühren."""
        r_s = self.D / 2.0 - self.c - self.phi_w - self.phi_l / 2.0
        if r_s <= 0.0:
            yield ProjektFehler(
                T("die Stäbe haben keinen Platz – D/2 = {radius:g} mm reicht nicht für "
                  "Überdeckung, Wendel und den halben Stab.", radius=self.D / 2.0), wo=wo,
                                falsch=True)
        elif self.n >= 2 and 2.0 * r_s * math.sin(math.pi / self.n) <= self.phi_l:
            yield ProjektFehler(
                T("{self.n} Stäbe ⌀ {self.phi_l:g} berühren sich auf dem Kreis mit r_s = {r_s:g} "
                  "mm.", self=self, r_s=r_s), wo=wo, falsch=True)

    def _tragglied(self, wo: str) -> Iterator[ProjektFehler]:
        """Das Tragglied muss nach der Abrostung noch Stahl haben und im Verpresskörper liegen."""
        if self.d_a >= self.D:
            yield ProjektFehler(
                T("das Tragglied, d_a = {self.d_a:g} mm, muss im Verpresskörper liegen, D = "
                  "{self.D:g} mm.", self=self), wo=wo, falsch=True)
        if self.tragglied is Tragglied.ROHR:
            if 2.0 * self.t_r >= self.d_a:
                yield ProjektFehler(T("die Wand t = {self.t_r:g} mm ist zu dick für ein Rohr mit "
                                      "d_a = {self.d_a:g} mm.", self=self), wo=wo, falsch=True)
            elif self.dt >= self.t_r:
                yield ProjektFehler(T("die Abrostung Δt = {self.dt:g} mm frisst die ganze Wand t "
                                      "= {self.t_r:g} mm.", self=self), wo=wo, falsch=True)
        elif 2.0 * self.dt >= self.d_a:
            yield ProjektFehler(T("die Abrostung Δt = {self.dt:g} mm frisst den ganzen Stab ⌀ "
                                  "{self.d_a:g} mm.", self=self), wo=wo, falsch=True)
