"""
opencivil/verbindungen/arten/vollgewinde.py -- ein Nebenträger, mit schrägen Schrauben am Hauptträger.

VERANTWORTUNG:
Die Masse der beiden Hölzer und der Vollgewindeschrauben, die schräg durch die
Fuge gehen, und was davon nicht zusammenpasst. Die Regeln der Schrauben stehen
in :mod:`..mittel.vollgewinde`.

DIE FUGE:
Der Nebenträger stösst mit seinem Hirnholz seitlich an den Hauptträger. Die
Schrauben liegen in Ebenen längs des Nebenträgers und gehen in halber Höhe
durch die Fuge: gekreuzt fällt und steigt je Paar eine, sonst fallen alle zum
Nebenträger hin und ziehen ihn hoch. Eine Reihe ist ein Paar oder eine
einzelne Schraube; mehrere stehen übereinander und nebeneinander.

EINHEITEN:
SI-Basis, Winkel in rad.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, GRAD, KN, MM, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.material.holz import Feuchteklasse
from opencivil.verbindungen.arten import gewinde_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, Wahlen, Zahl, feld_mm
from opencivil.verbindungen.arten.feuchte import ImHolz
from opencivil.verbindungen.arten.holzende import Verstaerkung
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungsbefund
from opencivil.verbindungen.mittel import vollgewinde as regeln
from opencivil.verbindungen.mittel.vollgewinde import (
    Eigenwiderstand, Gewinde, Gewindegroesse, Schraubenanschluss,
)
from opencivil.verbindungen.nachweise_vollgewinde import NACHWEISE, Fugendruck
from opencivil.verbindungen.zeichnung import Sicht


class Schraubenstellung(Wahl):
    """Wie die Schrauben zueinander stehen."""

    GEKREUZT = ("gekreuzt", beschriftung(T("Gekreuzt")),
                T("Je Paar eine Schraube auf Zug und eine auf Druck: trägt Querkraft in beide "
                  "Richtungen, dazu Zug und Druck"))
    ZUG = ("zug", beschriftung(T("Nur auf Zug")),
           T("Alle gleich gerichtet: sie ziehen den Nebenträger hoch und an den Hauptträger"))


class Schraubenprodukt(Wahl):
    """Woher kommt, was die Norm nicht sagt."""

    NORM = ("norm", beschriftung(T("Nur nach Norm")),
            T("Mindestabstände nach Tabelle 36; Zug und Knicken der Schraube bleiben offen"))
    DATENBLATT = ("datenblatt", beschriftung(T("Nach Datenblatt")),
                  T("Zug- und Knickwiderstand der Schraube und ihre Mindestabstände vom Hersteller"))


# ===========================================================================
# Die Zahlen
# ===========================================================================


def _nebentraeger(verstaerkung: Verstaerkung) -> List[Feld]:
    felder = [feld_mm("b", "b", T("Breite des Nebenträgers"), T("Breite")),
              feld_mm("h", "h", T("Höhe des Nebenträgers"), T("Höhe"))]
    if verstaerkung is Verstaerkung.EIGENE:
        felder.append(Feld("R_90", "R_{90,d}", KN,
                           T("Widerstand der Verstärkung gegen Querzug, als Bemessungswert"), 1,
                           beschriftung=T("Widerstand quer"), schritt=1))
    return felder


def _haupttraeger() -> List[Feld]:
    return [feld_mm("b_2", "b_2", T("Breite des Hauptträgers"), T("Breite")),
            feld_mm("h_2", "h_2", T("Höhe des Hauptträgers"), T("Höhe")),
            feld_mm("o", "o", T("Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers"),
                    T("Nebenträger tiefer um"), 10)]


def _schrauben(produkt: Schraubenprodukt) -> List[Feld]:
    felder = [Feld("alpha", r"\alpha", GRAD, T("Winkel zwischen Schraube und Achse des Nebenträgers"), 0,
                   beschriftung=T("Winkel"), schritt=5),
              feld_mm("l_1", "l_1", T("Gewinde im Nebenträger, längs der Schraube"),
                      T("Gewinde im Nebenträger"), 10),
              feld_mm("l_2", "l_2", T("Gewinde im Hauptträger, längs der Schraube"),
                      T("Gewinde im Hauptträger"), 10)]
    if produkt is Schraubenprodukt.DATENBLATT:
        felder += [Feld("R_t", "R_{t,d}", KN, T("Zugwiderstand einer Schraube, als Bemessungswert"), 1,
                        beschriftung=T("Zugwiderstand"), schritt=1),
                   Feld("R_k", "R_{k,d}", KN, T("Knickwiderstand einer Schraube im Holz, als Bemessungswert"),
                        1, beschriftung=T("Knickwiderstand"), schritt=1),
                   feld_mm("a_x", "a_{x,min}", T("Mindestabstand zweier Schrauben, die sich kreuzen"),
                           T("Kreuzende ab"), 1),
                   feld_mm("a_e", "a_{e,min}",
                           T("Mindestabstand vom Hirnholz zum Schwerpunkt des Gewindes"),
                           T("Hirnholz ab"), 5)]
    return felder


def _anordnung(stellung: Schraubenstellung) -> List[Feld]:
    gekreuzt = stellung is Schraubenstellung.GEKREUZT

    def zahl(kurz: str, zeichen: str, beschreibung: str) -> Feld:
        return Feld(kurz, zeichen, EINHEITSLOS, beschreibung, 0, beschriftung=beschreibung)

    felder = [zahl("spalten", "n_y", T("Paare nebeneinander") if gekreuzt else T("Schrauben nebeneinander", zusammenhang="holz")),
              feld_mm("a_y", "a_y", T("Abstand gleich gerichteter Schrauben nebeneinander"),
                      T("Nebeneinander"), 5)]
    if gekreuzt:
        felder.append(feld_mm("c", "c", T("Abstand der beiden Schrauben eines Paars, wo sie sich kreuzen"),
                              T("Im Paar"), 1))
    return [*felder,
            zahl("reihen", "n_z", T("Paare übereinander") if gekreuzt else T("Schrauben übereinander", zusammenhang="holz")),
            feld_mm("a_z", "a_z", T("Abstand der Reihen übereinander, in der Fuge gemessen"),
                    T("Übereinander"), 5)]


VORGABEN = (Gruppe(T("Nebenträger"), _nebentraeger, nach=("verstaerkung",)),
            Gruppe(T("Hauptträger"), _haupttraeger),
            Gruppe(T("Schräge Schrauben"), _schrauben, nach=("produkt",)),
            Gruppe(T("Anordnung"), _anordnung, nach=("stellung",)))


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """
    Die Masse in m. Die Mitte der Schrauben in der Fuge ist null: x in den
    Nebenträger hinein, z nach oben, y quer zu ihm.
    """

    groesse: Gewindegroesse
    gekreuzt: bool
    verstaerkt: bool
    nass: bool
    """Ob das Holz in der Feuchteklasse 3 liegt."""

    b: float
    h: float
    b_2: float
    h_2: float
    o: float
    alpha: float
    l_1: float
    l_2: float
    spalten: int
    a_y: float
    c: float
    """Null, wo sich keine kreuzen."""

    reihen: int
    a_z: float
    a_x: float
    """Der Mindestabstand zweier, die sich kreuzen."""

    a_e: float
    """Der Mindestabstand vom Hirnholz."""

    eigen: Optional[Eigenwiderstand]

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        w = SimpleNamespace(**wahlen)
        gekreuzt = w.stellung is Schraubenstellung.GEKREUZT
        eigen = w.produkt is Schraubenprodukt.DATENBLATT
        return cls(w.groesse, gekreuzt, w.verstaerkung is Verstaerkung.EIGENE,
                   w.feuchteklasse is Feuchteklasse.DREI,
                   **{k: zahl(k) for k in ("b", "h", "b_2", "h_2", "o", "alpha", "l_1", "l_2", "a_y", "a_z")},
                   spalten=round(zahl("spalten")), reihen=round(zahl("reihen")),
                   c=zahl("c") if gekreuzt else 0.0,
                   a_x=zahl("a_x") if eigen else w.groesse.abstand,
                   a_e=zahl("a_e") if eigen else w.groesse.ende,
                   eigen=Eigenwiderstand(zahl("R_t"), zahl("R_k"), w.datenblatt.strip()) if eigen else None)

    # -- Wo die Schrauben liegen --------------------------------------------

    @property
    def hoch(self) -> float:
        """Von der Mitte bis zur obersten Schraube in der Fuge."""
        return (self.reihen - 1) * self.a_z / 2.0

    @property
    def breit(self) -> float:
        """Zwischen den äussersten Schrauben, quer zum Nebenträger."""
        return (self.spalten - 1) * self.a_y + self.c

    def steigt(self, l: float) -> float:
        """Wie weit ein Stück der Schraube in der Höhe reicht."""
        return l * math.sin(self.alpha)

    def reicht(self, l: float) -> float:
        """Wie weit von der Fuge weg."""
        return l * math.cos(self.alpha)

    def raender(self, erstes: bool) -> Tuple[float, float]:
        """Von der Mitte der Schrauben zur Ober- und Unterkante des Nebenträgers oder des Hauptträgers."""
        oben = self.h / 2.0
        return (oben, oben) if erstes else (oben + self.o, self.h_2 - oben - self.o)

    def ausladung(self, erstes: bool, l: float) -> Tuple[float, float]:
        """
        Wie weit die Schrauben mit dem Stück ``l`` über und unter ihre Mitte
        reichen: gekreuzt nach beiden Seiten, sonst im Nebenträger nach unten
        und im Hauptträger nach oben.
        """
        weit = self.steigt(l)
        if self.gekreuzt:
            return self.hoch + weit, self.hoch + weit
        return (self.hoch - weit, self.hoch + weit) if erstes else (self.hoch + weit, self.hoch - weit)

    # -- Ob sie geht --------------------------------------------------------

    def zu_klein(self) -> Dict[str, float]:
        """Je Mass unter seinem Mindestwert diesen, m."""
        g, quer = self.groesse, math.cos(self.alpha)
        grenzen = {"l_1": (self.l_1, g.im_hirnholz_ab), "l_2": (self.l_2, g.gewinde_ab)}
        if self.gekreuzt:
            grenzen["c"] = (self.c, self.a_x)
        if self.spalten > 1:
            grenzen["a_y"] = (self.a_y, max(g.abstand, self.c + self.a_x if self.gekreuzt else 0.0))
        if self.reihen > 1:
            grenzen["a_z"] = (self.a_z, g.abstand / quer)
        return {k: ab for k, (ist, ab) in grenzen.items() if ist < ab - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, klein = 1e3, self.zu_klein()
        stelle = normstelle(regeln.REFERENZ_ABSTAENDE)
        saetze = []
        if self.nass:
            saetze.append(T("In der Feuchteklasse 3 sind Schrauben durch das Hirnholz nicht zulässig "
                            "({stelle}).", stelle=normstelle(regeln.REFERENZ_HIRNHOLZ)))
        if "l_1" in klein:
            saetze.append(T("Das Gewinde im Nebenträger ist zu kurz: durch das Hirnholz braucht es "
                            "mindestens {ab:.0f} mm ({stelle}).", ab=klein["l_1"] * mm,
                            stelle=normstelle(regeln.REFERENZ_HIRNHOLZ)))
        if "l_2" in klein:
            saetze.append(T("Das Gewinde im Hauptträger ist zu kurz: mindestens {ab:.0f} mm ({stelle}).",
                            ab=klein["l_2"] * mm, stelle=normstelle(regeln.REFERENZ_GEWINDE)))
        if "c" in klein:
            saetze.append(T("Die Schrauben eines Paars kreuzen sich zu nah: es braucht mindestens "
                            "{ab:.0f} mm von Achse zu Achse.", ab=klein["c"] * mm))
        if "a_y" in klein:
            saetze.append(T("Nebeneinander stehen die Schrauben zu eng: hier braucht es mindestens "
                            "{ab:.0f} mm.", ab=math.ceil(klein["a_y"] * mm - 1e-6)))
        if "a_z" in klein:
            saetze.append(T("Übereinander stehen die Schrauben zu eng: unter diesem Winkel braucht es "
                            "mindestens {ab:.0f} mm ({stelle}).",
                            ab=math.ceil(klein["a_z"] * mm - 1e-6), stelle=stelle))
        saetze += self._dicken(stelle)
        saetze += self._spitzen()
        return saetze or self._schwerpunkte(stelle)

    def _dicken(self, stelle: str) -> List[str]:
        """In Richtung der Schraube ist jedes Holz dick genug für die Tabelle 36."""
        ab = self.groesse.dicke
        saetze = []
        if self.h < ab - TOLERANZ:
            saetze.append(T("Der Nebenträger ist für diese Schrauben zu niedrig: mindestens {ab:.0f} mm "
                            "({stelle}).", ab=ab * 1e3, stelle=stelle))
        if self.b_2 < ab - TOLERANZ:
            saetze.append(T("Der Hauptträger ist für diese Schrauben zu schmal: mindestens {ab:.0f} mm "
                            "({stelle}).", ab=ab * 1e3, stelle=stelle))
        return saetze

    def _spitzen(self) -> List[str]:
        """Keine Schraube schaut aus dem Holz."""
        mm = 1e3
        saetze = []
        if any(weit > rand + TOLERANZ for weit, rand in zip(self.ausladung(True, self.l_1), self.raender(True))):
            saetze.append(T("Die Schrauben schauen aus dem Nebenträger: mit {l:.0f} mm Gewinde reichen sie "
                            "in der Höhe {ist:.0f} mm von seiner Mitte weg, Platz sind {bis:.0f} mm.",
                            l=self.l_1 * mm, ist=(self.hoch + self.steigt(self.l_1)) * mm,
                            bis=self.h / 2.0 * mm))
        (hinauf, hinunter), (oben, unten) = self.ausladung(False, self.l_2), self.raender(False)
        if hinauf > oben + TOLERANZ:
            saetze.append(T("Die Schrauben schauen oben aus dem Hauptträger: sie brauchen {ist:.0f} mm über "
                            "der Mitte des Nebenträgers, Platz sind {bis:.0f} mm.", ist=hinauf * mm, bis=oben * mm))
        hinunter = max(hinunter, self.hoch)
        if hinunter > unten + TOLERANZ:
            saetze.append(T("Die Schrauben schauen unten aus dem Hauptträger: sie brauchen {ist:.0f} mm unter "
                            "der Mitte des Nebenträgers, Platz sind {bis:.0f} mm.", ist=hinunter * mm,
                            bis=unten * mm))
        if self.reicht(self.l_2) > self.b_2 + TOLERANZ:
            saetze.append(T("Die Schrauben schauen hinten aus dem Hauptträger: sie reichen {ist:.0f} mm tief, "
                            "er ist {bis:.0f} mm breit.", ist=self.reicht(self.l_2) * mm, bis=self.b_2 * mm))
        return saetze

    def _schwerpunkte(self, stelle: str) -> List[str]:
        """Der Schwerpunkt jedes Gewindes ist weit genug vom Hirnholz und von jedem Rand."""
        mm, ab = 1e3, self.groesse.rand
        saetze = []
        ende = self.reicht(self.l_1) / 2.0
        if ende < self.a_e - TOLERANZ:
            saetze.append(T("Der Schwerpunkt des Gewindes liegt im Nebenträger nur {ist:.0f} mm hinter dem "
                            "Hirnholz, es braucht {ab:.0f} mm: längere Schrauben oder ein flacherer Winkel "
                            "helfen.", ist=ende * mm, ab=self.a_e * mm))
        seite = (self.b - self.breit) / 2.0
        if seite < ab - TOLERANZ:
            saetze.append(T("Die äussersten Schrauben sind zu nah am Rand des Nebenträgers: {ist:.0f} mm, es "
                            "braucht mindestens {ab:.0f} mm ({stelle}).", ist=seite * mm, ab=ab * mm, stelle=stelle))
        tief = self.reicht(self.l_2) / 2.0
        im_neben, im_haupt = self.schwerpunkte(True), (*self.schwerpunkte(False), tief, self.b_2 - tief)
        if min(im_neben) < ab - TOLERANZ:
            saetze.append(T("Im Nebenträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, "
                            "es braucht mindestens {ab:.0f} mm ({stelle}).", ist=min(im_neben) * mm, ab=ab * mm,
                            stelle=stelle))
        if min(im_haupt) < ab - TOLERANZ:
            saetze.append(T("Im Hauptträger liegt der Schwerpunkt eines Gewindes zu nah am Rand: {ist:.0f} mm, "
                            "es braucht mindestens {ab:.0f} mm ({stelle}).", ist=min(im_haupt) * mm, ab=ab * mm,
                            stelle=stelle))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Der Hauptträger auf Verdrehen: der Nebenträger hängt nur an einer Seite."),
                T("Die Hölzer neben dem Anschluss, auch die Querkraft im Nebenträger."),
                T("Wie weit der Hauptträger neben den Schrauben weitergeht: bis zu seinem Ende braucht es "
                  "zehn Durchmesser."),
                T("Ermüdung, Erdbeben und Brand."))

    # -- Für die Nachweise und das Bild -------------------------------------

    def schwerpunkte(self, erstes: bool) -> Tuple[float, float]:
        """Von der Ober- und der Unterkante eines Holzes zum nächsten Schwerpunkt eines Gewindes."""
        l = self.l_1 if erstes else self.l_2
        return tuple(rand - weit for rand, weit in  # type: ignore[return-value]
                     zip(self.raender(erstes), self.ausladung(erstes, l / 2.0)))

    def bausteine(self) -> Schraubenanschluss:
        oben, unten = self.raender(False)
        return Schraubenanschluss(
            self.groesse.d * 1e-3, self.alpha, self.spalten * self.reihen, self.gekreuzt,
            (Gewinde("holz", T("der Nebenträger"), "l_1", self.l_1, math.degrees(self.alpha), "h", self.h,
                     *self.schwerpunkte(True)),
             Gewinde("holz_2", T("der Hauptträger"), "l_2", self.l_2, 90.0, "h_2", self.h_2,
                     *self.schwerpunkte(False))),
            (self.b, 2.0 * min(self.h / 2.0, oben, max(unten, 0.0))), self.verstaerkt, self.eigen)

    def zeichnung(self) -> List[Sicht]:
        return gewinde_bild.bild(self)


# ===========================================================================
# Das Bauteil
# ===========================================================================


class Vollgewindeanschluss(ImHolz):
    """Ein Nebenträger (``holz``) an einem Hauptträger (``holz_2``)."""

    WAS = T("Vollgewindeschrauben")
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("groesse", "stellung", "produkt", "verstaerkung", "datenblatt", "feuchteklasse")
    NACHWEISE = NACHWEISE
    MASSE = ("b", "h", "b_2", "h_2", "alpha", "l_1", "l_2")
    KRAEFTE = (Kraftspalte(T("Zug je Schraube [kN]"), lambda w: w.zug, 2),
               Kraftspalte(T("Druck je Schraube [kN]"), lambda w: w.druck, 2))

    groesse: Gewindegroesse
    stellung: Schraubenstellung
    produkt: Schraubenprodukt
    verstaerkung: Verstaerkung
    datenblatt: str

    def beiwerte_anmelden(self) -> None:
        super().beiwerte_anmelden()
        feld = Feld("d", "d", MM, T("Nenndurchmesser der Schrauben"), 0)
        self.anmelden(feld.kurz, *feld.vorgabe(self.id, self.abschnitt, T("Beiwerte"),
                                               Groesse(self.groesse.d, feld.einheit)))

    def nachweise(self) -> list:
        """Den Druck in der Fuge nur, wo die Schrauben ihn brauchen."""
        gekreuzt = self.stellung is Schraubenstellung.GEKREUZT
        return [n for n in super().nachweise() if not (gekreuzt and isinstance(n, Fugendruck))]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.bausteine = b.form.bausteine()
        b.wirkungen = {k.kennung: b.bausteine.kraefte(k.V.si, k.N.si) for k in self.kombinationen}
        if b.form.verstaerkt and not self.datenblatt.strip():
            b.hinweise = [T("Zum Widerstand der Verstärkung fehlt noch, woher er kommt.")]

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        p.text(T("Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig an einem Hauptträger "
                 "{b_2:.0f} × {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge, in der Mitte der "
                 "Schrauben.", b=f.b * 1e3, h=f.h * 1e3, holz=self.stoffe["holz"].name, b_2=f.b_2 * 1e3,
                 h_2=f.h_2 * 1e3, holz_2=self.stoffe["holz_2"].name))
        n, l = b.bausteine.n, (f.l_1 + f.l_2) * 1e3
        p.text(T("{n} {n:Vollgewindeschraube|Vollgewindeschrauben} {d}, das Gewinde mindestens {l:.0f} mm "
                 "lang: {l_1:.0f} mm im Nebenträger und {l_2:.0f} mm im Hauptträger.", n=n,
                 d=f.groesse.beschriftung, l=l, l_1=f.l_1 * 1e3, l_2=f.l_2 * 1e3))
        if f.verstaerkt and self.datenblatt.strip():
            p.text(T("Verstärkung gegen Querzug nach: {quelle}.", quelle=self.datenblatt.strip()))
        p.annahme(T("Der Kern des Gewindes misst 0.6 bis 0.75 vom Nenndurchmesser: nur dafür gilt die "
                    "Ausziehfestigkeit der Norm."))
        p.annahme(T("Jede Schraube wirkt nur in ihrer Achse, und alle gleich gerichteten gleich stark. "
                    "Reibung in der Fuge zählt nicht mit."))
