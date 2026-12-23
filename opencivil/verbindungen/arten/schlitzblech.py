"""
opencivil/verbindungen/arten/schlitzblech.py -- ein Holz an Schlitzblechen mit Stabdübeln.

VERANTWORTUNG:
Das Ende eines Holzes mit einem bis vier Blechen in Schlitzen und
Stabdübeln, die durch alles gehen: die Form, ihre Vorgaben, und was die
Nachweise von ihr bekommen. Der Anschluss trägt N, V und ein Moment.

DIE KRÄFTE:
V, N und M gelten am Gelenk, dem Punkt auf der Achse des Holzes, an dem es
gerechnet ist -- im Abstand u vor dem Hirnholz. Bis zu den Stabdübeln wächst
das Moment um V · z; liegen sie neben der Achse, bringt auch N eines. So
verlangt es die Norm: äussere Ausmitten stecken nicht in ihren Werten
(SIA 265:2012, 6.1.1.10).

DIE FORM:
x ab dem Gelenk in das Holz hinein, z ab seiner Achse nach oben. In x folgen
u bis zum Hirnholz, a_3 bis zur ersten Spalte, a_1 je Spalte und e_x bis zum
Ende der Bleche. Die Schlitze gehen über die ganze Höhe.

DIE TEILUNG:
Zwei Seitenhölzer t_1 und zwischen den Blechen Mittelhölzer t_2. Als Regel
ist t_2 = 2 · t_1: so bekommt jedes Blech gleich viel Holz, und die Norm gibt
für beide Fugen eine Formel.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import (
    EINHEITSLOS, KG_PRO_M3, KN, MM, MN_PRO_M, N_PRO_MM, N_PRO_MM2, Groesse,
)
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.material.holz import HOLZSORTEN, TABELLE_4, Feuchteklasse, Holzart
from opencivil.verbindungen import nachweise as am_blech, nachweise_holz as am_holz
from opencivil.verbindungen.arten import schlitzblech_bild
from opencivil.verbindungen.bausteine import (
    Bausteine, Blechschnitt, Holzanschluss, Lochblech, Schraubengruppe, Wirkung, am_gelenk,
    risse_am_ende,
)
from opencivil.verbindungen.bauteil import (
    Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination,
)
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.mittel.stabduebel import (
    REFERENZ_FLIESSMOMENT, TABELLE_20, TABELLE_21, Holzlagen, Stabduebel, Stabduebelgroesse,
    blechanteil, verschiebungsmodul,
)
from opencivil.verbindungen.zeichnung import Sicht

REFERENZ_AUSMITTE = "SIA 265:2012, 6.1.1.10"
REFERENZ_LOCH = "SIA 265:2012, 8.5.4"
REFERENZ_FACHWERK = "SIA 265:2012, 5.3.6.2.2"

#: So viele Lochdurchmesser bis zum Rand des Blechs, mindestens (nach Vorgabe,
#: wie bei den Schrauben des Stahlbaus).
BLECHRAND = 1.4

#: Unter diesem Abstand gelten zwei Masse als gleich, m.
TOLERANZ = 1e-9


# ===========================================================================
# Die Wahlen
# ===========================================================================


class Blechzahl(Wahl):
    """Wie viele Bleche im Holz stecken."""

    EINS = ("1", "1", T("Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite"))
    ZWEI = ("2", "2", T("Zwei Bleche: vier Scherfugen je Stabdübel"))
    DREI = ("3", "3", T("Drei Bleche: sechs Scherfugen je Stabdübel"))
    VIER = ("4", "4", T("Vier Bleche: acht Scherfugen je Stabdübel"))

    @property
    def anzahl(self) -> int:
        return int(self.value)


class Teilung(Wahl):
    """Wo die Schlitze in der Breite liegen."""

    REGEL = ("regel", beschriftung(T("Gleichmässig")),
             T("Das Holz zwischen den Blechen ist doppelt so dick wie aussen"))
    EIGENE = ("eigene", beschriftung(T("Eigene Teilung")), T("Mit der Dicke t_1 des Seitenholzes"))


class Abstandswahl(Wahl):
    """Woher die Abstände der Stabdübel kommen."""

    REGEL = ("regel", beschriftung(T("Regelabstände")),
             T("Nach Tabelle 20 der SIA 265, quer zur Faser 4 statt 3 Durchmesser"))
    EIGENE = ("eigene", beschriftung(T("Eigene Abstände")),
              T("Frei, ab den Mindestabständen der Tabelle 20"))


class Duebellage(Wahl):
    """Wie hoch die Stabdübel im Holz sitzen."""

    MITTE = ("mitte", beschriftung(T("In der Mitte")), T("Auf halber Höhe des Holzes"))
    EIGENE = ("eigene", beschriftung(T("Eigene Lage")),
              T("Mit dem Abstand von der Oberkante des Holzes"))


class Verstaerkung(Wahl):
    """Was das Holz gegen Aufreissen quer zur Faser hält."""

    KEINE = ("keine", beschriftung(T("Keine")), T("Nur das Holz selbst"))
    EIGENE = ("eigene", beschriftung(T("Mit Verstärkung")),
              T("Etwa Vollgewindeschrauben quer zur Faser, mit ihrem Widerstand vom Hersteller"))


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _duebel() -> List[Feld]:
    def anzahl(kurz: str, zeichen: str, beschreibung: str) -> Feld:
        return Feld(kurz, zeichen, EINHEITSLOS, beschreibung, 0, beschriftung=beschreibung,
                    schritt=1)

    return [anzahl("reihen", "n_1", T("Reihen übereinander")),
            anzahl("spalten", "n_2", T("Hintereinander, längs der Faser")),
            Feld("f_uk", "f_{u,k}", N_PRO_MM2, T("Zugfestigkeit des Stabdübels"), 0,
                 REFERENZ_FLIESSMOMENT, beschriftung=T("Zugfestigkeit"), schritt=10,
                 hinweis=T("360 N/mm² für S235, 510 N/mm² für S355"))]


def _abstaende(groesse: Stabduebelgroesse, abstaende: Abstandswahl) -> List[Feld]:
    regel, fest = groesse.regel, abstaende is Abstandswahl.REGEL

    def feld(kurz: str, zahl: float, beschreibung: str, kurz_gesagt: str) -> Feld:
        return Feld(kurz, kurz, MM, beschreibung, 0, TABELLE_20, beschriftung=kurz_gesagt,
                    schritt=5, bis=zahl if fest else None, fest=fest)

    return [feld("a_1", regel.a_1, T("Abstand der Stabdübel längs der Faser"),
                 T("Längs der Faser")),
            feld("a_2", regel.a_2, T("Abstand der Reihen quer zur Faser"), T("Quer zur Faser")),
            feld("a_3", regel.a_3, T("Von der vordersten Spalte bis zum Hirnholz"),
                 T("Bis zum Hirnholz"))]


def _holz(lage: Duebellage, verstaerkung: Verstaerkung) -> List[Feld]:
    felder = [Feld("b", "b", MM, T("Breite des Holzes"), 0, beschriftung=T("Breite"), schritt=20),
              Feld("h", "h", MM, T("Höhe des Holzes"), 0, beschriftung=T("Höhe"), schritt=20),
              Feld("u", "u", MM, T("Vom Gelenk bis zum Hirnholz"), 0,
                   beschriftung=T("Gelenk bis Hirnholz"), schritt=5,
                   hinweis=T("Das Gelenk ist der Punkt, an dem V, N und M gelten"))]
    if lage is Duebellage.EIGENE:
        felder.append(Feld("a_o", "a_o", MM, T("Von der Oberkante des Holzes zur obersten Reihe"),
                           0, beschriftung=T("Ab Oberkante"), schritt=5))
    if verstaerkung is Verstaerkung.EIGENE:
        felder.append(Feld("R_90", "R_{90,d}", KN,
                           T("Widerstand der Verstärkung gegen Querzug, als Bemessungswert"), 1,
                           beschriftung=T("Widerstand quer"), schritt=1))
    return felder


def _bleche(bleche: Blechzahl, teilung: Teilung) -> List[Feld]:
    eigene = bleche is not Blechzahl.EINS and teilung is Teilung.EIGENE
    return [*([Feld("t_1", "t_1", MM, T("Dicke des Seitenholzes"), 0,
                    beschriftung=T("Seitenholz"), schritt=5)] if eigene else []),
            Feld("t", "t", MM, T("Dicke eines Schlitzblechs"), 0, beschriftung=T("Blechdicke"),
                 schritt=1),
            Feld("s", "s", MM, T("Breite eines Schlitzes"), 0, beschriftung=T("Schlitz"),
                 schritt=1, hinweis=T("Üblich 2 mm mehr als das Blech")),
            Feld("e_x", "e_x", MM, T("Randabstand im Blech zu seinem Ende"), 0,
                 beschriftung=T("Ende des Blechs"), schritt=5),
            Feld("e_z", "e_z", MM, T("Randabstand im Blech oben und unten"), 0,
                 beschriftung=T("Rand oben, unten"), schritt=5)]


#: Die Zahlen der Stabdübel, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN_STABDUEBEL = (
    Gruppe(T("Stabdübel"), _duebel),
    Gruppe(T("Abstände der Stabdübel"), _abstaende, nach=("groesse", "abstaende")),
)

#: Die Zahlen des Holzes und der Bleche.
VORGABEN_ANSCHLUSS = (
    Gruppe(T("Holz"), _holz, nach=("lage", "verstaerkung")),
    Gruppe(T("Schlitzbleche"), _bleche, nach=("bleche", "teilung")),
)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """Die Masse des Anschlusses in m."""

    stift: Stabduebel
    bild: Schraubenbild
    lagen: Holzlagen
    b: float
    h: float
    u: float
    a_3: float
    t: float
    s: float
    e_x: float
    e_z: float
    a_o: Optional[float]
    """Von der Oberkante des Holzes zur obersten Reihe -- ``None``: in der Mitte."""

    quer: bool
    """Ob eine Kombination die Ränder oben und unten beansprucht."""

    zug: bool
    """Ob eine das Hirnholz beansprucht."""

    verstaerkt: bool

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """
        Die Form aus den Wahlen (:attr:`Schlitzblech.WAHLEN`) und je Feld
        seiner Zahl in SI -- aus dem Rechenwerk oder dem Eintrag.
        """
        w = SimpleNamespace(**wahlen)
        m, holz = w.bleche.anzahl, zahl("b") - w.bleche.anzahl * zahl("s")
        t_1 = zahl("t_1") if m > 1 and w.teilung is Teilung.EIGENE else holz / (2.0 * m)
        return cls(
            stift=Stabduebel(w.groesse, zahl("f_uk")),
            bild=Schraubenbild(round(zahl("reihen")), round(zahl("spalten")), zahl("a_2"),
                               zahl("a_1")),
            lagen=Holzlagen(m, t_1, (holz - 2.0 * t_1) / (m - 1) if m > 1 else 0.0),
            **{k: zahl(k) for k in ("b", "h", "u", "a_3", "t", "s", "e_x", "e_z")},
            a_o=zahl("a_o") if w.lage is Duebellage.EIGENE else None,
            quer=w.quer, zug=w.zug, verstaerkt=w.verstaerkung is Verstaerkung.EIGENE)

    @property
    def z(self) -> float:
        """Der Hebelarm: vom Gelenk zum Schwerpunkt der Stabdübel."""
        return self.u + self.a_3 + self.bild.breite / 2.0

    @property
    def z_stellen(self) -> int:
        """Wie viele Stellen der Hebelarm in mm braucht: mit gerader Zahl Spalten oft einen halben."""
        return 0 if abs(self.z * 1e3 - round(self.z * 1e3)) < 0.05 else 1

    @property
    def versatz(self) -> float:
        """Wie weit die Mitte der Stabdübel über der Achse des Holzes liegt."""
        return 0.0 if self.a_o is None else self.h / 2.0 - self.a_o - self.bild.hoehe / 2.0

    @property
    def rand_oben(self) -> float:
        return self.h / 2.0 - self.versatz - self.bild.hoehe / 2.0

    @property
    def rand_unten(self) -> float:
        return self.h / 2.0 + self.versatz - self.bild.hoehe / 2.0

    @property
    def h_p(self) -> float:
        """Die Höhe der Bleche."""
        return self.bild.hoehe + 2.0 * self.e_z

    @property
    def blech_x(self) -> List[float]:
        """Die Mitte jedes Blechs in der Breite des Holzes, ab seiner Mitte."""
        erstes, schritt = self.lagen.t_1 + self.s / 2.0 - self.b / 2.0, self.lagen.t_2 + self.s
        return [erstes + i * schritt for i in range(self.lagen.bleche)]

    # -- Ob sie geht --------------------------------------------------------

    def zu_klein(self) -> Dict[str, float]:
        """
        Je Abstand unter seinem Mindestwert diesen Mindestwert, m. Ein Rand,
        den keine Kombination beansprucht, darf kleiner sein (Tabelle 20).
        """
        d, m = self.stift.groesse.d, self.stift.groesse.mindest
        rand = m.a_4 if self.quer else 3.0 * d
        am_blech_ab = BLECHRAND * self.stift.d_0 * 1e3
        grenzen = {"a_3": (self.a_3, m.a_3 if self.zug else 5.0 * d),
                   "a_o": (self.rand_oben, rand), "a_u": (self.rand_unten, rand),
                   "e_x": (self.e_x, am_blech_ab), "e_z": (self.e_z, am_blech_ab)}
        if self.bild.spalten > 1:
            grenzen["a_1"] = (self.bild.p_2, m.a_1)
        if self.bild.reihen > 1:
            grenzen["a_2"] = (self.bild.p_1, m.a_2)
        return {kurz: ab * 1e-3 for kurz, (ist, ab) in grenzen.items()
                if ist < ab * 1e-3 - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm = 1e3
        saetze = []
        for kurz, ab in self.zu_klein().items():
            if kurz in ("e_x", "e_z"):
                saetze.append(T("Der Abstand {zeichen} im Blech ist zu klein: mindestens {ab:.0f} "
                                "mm.", zeichen=kurz, ab=math.ceil(ab * mm - 1e-6)))
            elif kurz in ("a_o", "a_u"):
                ist = self.rand_oben if kurz == "a_o" else self.rand_unten
                vorlage = {"ist": ist * mm, "ab": ab * mm, "stelle": normstelle(TABELLE_20)}
                saetze.append(
                    T("Die oberste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht "
                      "mindestens {ab:.0f} mm ({stelle}).", **vorlage) if kurz == "a_o" else
                    T("Die unterste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht "
                      "mindestens {ab:.0f} mm ({stelle}).", **vorlage))
            else:
                saetze.append(T("Der Abstand {zeichen} ist für {groesse} zu klein: mindestens "
                                "{ab:.0f} mm ({stelle}).", zeichen=kurz, groesse=self.stift.name,
                                ab=ab * mm, stelle=normstelle(TABELLE_20)))
        if self.bild.anzahl < 2:
            saetze.append(T("Ein Stabdübel allein hält das Holz nicht gegen Verdrehen: es braucht "
                            "mindestens zwei."))
        if self.t > self.s + TOLERANZ:
            saetze.append(T("Das Blech von {t:.0f} mm passt nicht in den Schlitz von {s:.0f} mm.",
                            t=self.t * mm, s=self.s * mm))
        if self.lagen.t_1 <= TOLERANZ or (self.lagen.bleche > 1 and self.lagen.t_2 <= TOLERANZ):
            saetze.append(T("Neben den Schlitzen bleibt kein Holz: es ist {b:.0f} mm breit.",
                            b=self.b * mm))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (T("Wie die Bleche auf der anderen Seite befestigt sind."),
                T("Das Holz neben dem Anschluss, auch sein Knicken und Kippen."),
                T("Das Knicken der Bleche unter Druck."),
                T("In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die "
                  "Biegung der Stäbe ({stelle}).", stelle=normstelle(REFERENZ_FACHWERK)),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return schlitzblech_bild.bild(self)

    # -- Für die Nachweise --------------------------------------------------

    def bausteine(self, holzart: Holzart) -> Bausteine:
        blech = Lochblech(T("Schlitzblech"), "p", "blech", self.t, self.e_x, self.e_z,
                          risse_am_ende(self.bild, self.e_x, self.h_p, self.bild.hoehe + self.e_z),
                          hoehe=self.h_p)
        return Bausteine(
            gruppen=(Schraubengruppe(self.stift, self.bild, (blech,)),),
            schnitte=(Blechschnitt("blech", self.t, self.h_p),),
            holz=Holzanschluss(self.stift, self.bild, self.lagen, self.h, self.versatz, self.a_3,
                               laubholz=holzart is Holzart.LAUBHOLZ,
                               brettschicht=holzart is Holzart.BRETTSCHICHTHOLZ,
                               verstaerkt=self.verstaerkt))

    def kraefte(self, k: Verbindungskombination) -> Schnittkraefte:
        """V, N und M im Schwerpunkt aller Stabdübel."""
        V, N = k.V.si, k.N.si
        return Schnittkraefte(N, V, k.M.si + V * self.z + N * self.versatz)

    def wirkung(self, k: Verbindungskombination, je_blech: float) -> Wirkung:
        """
        Dasselbe, und was davon das Blech mit dem Anteil ``je_blech`` bekommt:
        in seinen Löchern und am Gelenk.
        """
        s = self.kraefte(k)
        schrauben, naht = (Schnittkraefte(*(je_blech * x for x in teil))
                           for teil in (s, s._replace(M=k.M.si + k.N.si * self.versatz)))
        return Wirkung((schrauben,), naht, am_gelenk(schrauben, naht), holz=s)


# ===========================================================================
# Das Bauteil
# ===========================================================================


class Schlitzblech(Verbindung):
    """Ein Holz an Schlitzblechen -- ``stoffe`` je Rolle: ``holz`` und ``blech``."""

    WAS = T("Schlitzblech")
    VORGABEN = (*VORGABEN_STABDUEBEL, *VORGABEN_ANSCHLUSS)
    FORM = Form
    WAHLEN = ("groesse", "abstaende", "bleche", "teilung", "lage", "verstaerkung", "quer", "zug")
    NACHWEISE = (*am_holz.NACHWEISE, am_blech.Lochleibung, am_blech.Lochriss,
                 am_blech.Blechspannung)
    MASSE = ("b", "h", "reihen", "spalten", "a_1", "a_2", "a_3", "t")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.holz.V),
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.holz.N),
        Kraftspalte(T("M in den Stabdübeln [kNm]"), lambda w: w.holz.M, 2),
    )
    NIMMT = ("V", "N", "M")

    # Die Wahlen, wie die Grundlage sie setzt.
    groesse: Stabduebelgroesse
    abstaende: Abstandswahl
    bleche: Blechzahl
    teilung: Teilung
    lage: Duebellage
    verstaerkung: Verstaerkung
    feuchteklasse: Feuchteklasse
    datenblatt: str
    quer: bool
    zug: bool

    def beiwerte_anmelden(self) -> None:
        for kurz, zeichen, einheit, beschreibung, stellen, zahl, stelle in (
                ("d", "d", MM, T("Durchmesser der Stabdübel"), 0, self.groesse.d, ""),
                ("eta_w", r"\eta_w", EINHEITSLOS, T("Beiwert der Holzfeuchte"), 2,
                 self.feuchteklasse.eta_w, TABELLE_4)):
            feld = Feld(kurz, zeichen, einheit, beschreibung, stellen, stelle)
            self.anmelden(kurz, *feld.vorgabe(self.id, self.abschnitt, T("Beiwerte und Durchmesser"),
                                              Groesse(zahl, einheit)))

    @property
    def holzart(self) -> Holzart:
        return HOLZSORTEN[self.stoffe["holz"].sorte].art

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        b.bausteine = f.bausteine(self.holzart)
        rho_k = e.g("rho_k_holz").si
        alle = [am_holz.stifttrag(b.bausteine.holz, rho_k, k)
                for kombination in self.kombinationen
                for k in f.bild.kraefte(f.kraefte(kombination)) if k.F > am_blech.NICHTS]
        b.je_blech = blechanteil(f.lagen, alle) if alle else 1.0 / f.lagen.bleche
        b.wirkungen = {k.kennung: f.wirkung(k, b.je_blech) for k in self.kombinationen}
        b.hinweise = self._hinweise(f)

    def _hinweise(self, f: Form) -> List[str]:
        """Was auffällt, ohne ein Nachweis zu sein."""
        saetze = []
        if min(f.rand_oben, f.rand_unten) < f.e_z - TOLERANZ:
            saetze.append(T("Das Blech ist höher als das Holz und steht daraus vor."))
        if f.verstaerkt and not self.datenblatt.strip():
            saetze.append(T("Zum Widerstand der Verstärkung fehlt noch, woher er kommt."))
        return saetze

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Die Holzdicken, der Hebelarm, wovon gerechnet wird -- und wie steif der Anschluss ist."""
        f: Form = b.form
        p.text(T("{holz}, {b:.0f} × {h:.0f} mm: {bleche} {bleche:Schlitzblech|Schlitzbleche} mit "
                 "{n} Stabdübeln {duebel}.", holz=self.stoffe["holz"].name, b=f.b * 1e3,
                 h=f.h * 1e3, bleche=f.lagen.bleche, n=f.bild.anzahl, duebel=f.stift.name))
        self._teilung_schreiben(f, e, p, w)
        z = w.laenge("z", "z", f.z, stellen=f.z_stellen)
        n_2 = e["spalten"]
        p.formel(z, r"@u + @a + \frac{\left(@n - 1\right) \cdot @b}{2}" if f.bild.spalten > 1
                 else r"@u + @a",
                 {"u": e["u"], "a": e["a_3"],
                  **({"n": n_2, "b": e["a_1"]} if f.bild.spalten > 1 else {})},
                 titel=T("Hebelarm vom Gelenk zu den Stabdübeln"), referenz=REFERENZ_AUSMITTE,
                 name="Hebelarm am Schlitzblech")
        if abs(f.versatz) > TOLERANZ:
            p.text(T("Die Stabdübel sitzen {versatz:.0f} mm neben der Achse des Holzes: eine "
                     "Normalkraft bringt dazu das Moment N · {versatz:.0f} mm.",
                     versatz=abs(f.versatz) * 1e3))
        p.annahme(T("Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, "
                    "und das Loch im Blech ist 1 mm grösser als der Stabdübel ({stelle}).",
                    stelle=normstelle(REFERENZ_LOCH)))
        if self.verstaerkung is Verstaerkung.EIGENE and self.datenblatt.strip():
            p.text(T("Verstärkung gegen Querzug nach: {quelle}.", quelle=self.datenblatt.strip()))
        self._steifigkeit_schreiben(f, e, p, w)

    @staticmethod
    def _teilung_schreiben(f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        t_1 = w.laenge("t_1", "t_1", f.lagen.t_1)
        m = w.zahl("m", "m", f.lagen.bleche, stellen=0)
        zahlen = {"b": e["b"], "m": m, "s": e["s"]}
        if "t_1" in e:
            t_1 = e["t_1"]
        else:
            p.formel(t_1, r"\frac{@b - @m \cdot @s}{2 \cdot @m}", zahlen,
                     titel=T("Dicke des Seitenholzes"), name="Seitenholz neben Schlitzblechen")
        if f.lagen.bleche > 1:
            p.formel(w.laenge("t_2", "t_2", f.lagen.t_2),
                     r"\frac{@b - @m \cdot @s - 2 \cdot @t}{@m - 1}", {**zahlen, "t": t_1},
                     titel=T("Dicke des Mittelholzes"), name="Mittelholz zwischen Schlitzblechen")

    def _steifigkeit_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        eta = self.feuchteklasse.eta_w_steif
        je = verschiebungsmodul(self.groesse.d, e.g("rho_k_holz").si)
        K_1 = w.wert("K_1", "K_{ser,1}", Groesse(je, N_PRO_MM), 0)
        p.formel(K_1, r"6 \cdot \sqrt{@r} \cdot \left(@d\right)^{1.7}",
                 {"r": e["rho_k_holz"], "d": e["d"]},
                 empirisch={"r": KG_PRO_M3, "d": MM},
                 titel=T("Verschiebungsmodul je Stabdübel und Fuge, längs der Faser"),
                 referenz=TABELLE_21, name="Verschiebungsmodul eines Stabdübels, Stahl–Holz")
        n, fugen = w.zahl("n", "n", f.bild.anzahl, stellen=0), w.zahl("p", "p", f.lagen.fugen,
                                                                      stellen=0)
        K = w.wert("K_ser", "K_{ser}", Groesse.aus_si(eta * f.bild.anzahl * f.lagen.fugen * je * 1e3,
                                                      MN_PRO_M), 1)
        p.formel(K, r"@e \cdot @n \cdot @p \cdot @K",
                 {"e": w.zahl("eta_K", r"\eta_{w}", eta, stellen=2), "n": n, "p": fugen, "K": K_1},
                 titel=T("Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im "
                         "Balkensystem"), referenz=TABELLE_21,
                 name="Verschiebungsmodul eines Anschlusses mit Stabdübeln")
