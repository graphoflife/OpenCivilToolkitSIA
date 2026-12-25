"""
opencivil/verbindungen/arten/holzende.py -- was das Ende eines Holzes mit Stiften gemeinsam hat.

VERANTWORTUNG:
Ein Holz, das an Stabdübeln oder Bolzen hängt: die Wahlen, die Zahlen seiner
Abstände und des Holzes, die Form (:class:`Holzende`) und das Bauteil im
Rechenwerk (:class:`Holzverbindung`). Womit es verbunden ist, sagen die Arten:
mit Blechen (:mod:`.holz_an_blech`) oder mit Laschen (:mod:`.laschenstoss`).

DIE KRÄFTE:
V, N und M gelten am Gelenk, dem Punkt auf der Achse des Holzes, an dem es
gerechnet ist -- im Abstand u vor dem Hirnholz. Bis zu den Stiften wächst
das Moment um V · z; liegen sie neben der Achse, bringt auch N eines. So
verlangt es die Norm: äussere Ausmitten stecken nicht in ihren Werten
(SIA 265:2012, 6.1.1.10).

DIE FORM:
x ab dem Gelenk in das Holz hinein, z ab seiner Achse nach oben. In x folgen
u bis zum Hirnholz, a_3 bis zur ersten Spalte und a_1 je Spalte.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import (
    EINHEITSLOS, KG_PRO_M3, KN, MM, MN_PRO_M, N_PRO_MM, Groesse,
)
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert
from opencivil.material.holz import HOLZSORTEN, TABELLE_4, Feuchteklasse, Holzart
from opencivil.verbindungen.bausteine import Bausteine, Holzanschluss, Wirkung
from opencivil.verbindungen.bauteil import (
    Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination,
)
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.mittel.stabduebel import (
    TABELLE_20, TABELLE_21, Holzabstaende, Stift, Stiftgroesse, verschiebungsmodul,
)

REFERENZ_AUSMITTE = "SIA 265:2012, 6.1.1.10"
REFERENZ_FACHWERK = "SIA 265:2012, 5.3.6.2.2"

#: Unter diesem Abstand gelten zwei Masse als gleich, m.
TOLERANZ = 1e-9


# ===========================================================================
# Die Wahlen und Zahlen
# ===========================================================================


class Abstandswahl(Wahl):
    """Woher die Abstände der Stifte kommen."""

    REGEL = ("regel", beschriftung(T("Regelabstände")),
             T("Nach Tabelle 20 der SIA 265, quer zur Faser 4 statt 3 Durchmesser"))
    EIGENE = ("eigene", beschriftung(T("Eigene Abstände")),
              T("Frei, ab den Mindestabständen der Tabelle 20"))


class Stiftlage(Wahl):
    """Wie hoch die Stifte im Holz sitzen."""

    MITTE = ("mitte", beschriftung(T("In der Mitte")), T("Auf halber Höhe des Holzes"))
    EIGENE = ("eigene", beschriftung(T("Eigene Lage")),
              T("Mit dem Abstand von der Oberkante des Holzes"))


class Verstaerkung(Wahl):
    """Was das Holz gegen Aufreissen quer zur Faser hält."""

    KEINE = ("keine", beschriftung(T("Keine")), T("Nur das Holz selbst"))
    EIGENE = ("eigene", beschriftung(T("Mit Verstärkung")),
              T("Etwa Vollgewindeschrauben quer zur Faser, mit ihrem Widerstand vom Hersteller"))


def anzahlfelder() -> List[Feld]:
    """Wie viele Stifte: Reihen und Spalten."""
    return [Feld(kurz, zeichen, EINHEITSLOS, beschreibung, 0, beschriftung=beschreibung, schritt=1)
            for kurz, zeichen, beschreibung in (
                ("reihen", "n_1", T("Reihen übereinander")),
                ("spalten", "n_2", T("Hintereinander, längs der Faser")))]


def abstandsfelder(groesse: Stiftgroesse, abstaende: Abstandswahl) -> List[Feld]:
    """Die Abstände der Stifte im Holz, nach der Regel fest."""
    return regelfelder(groesse.regel, abstaende is Abstandswahl.REGEL, TABELLE_20)


def regelfelder(regel: Holzabstaende, fest: bool, tabelle: str) -> List[Feld]:
    """Dasselbe mit den Abständen ``regel`` aus ``tabelle`` -- ``fest``: niemand gibt eigene ein."""
    def feld(kurz: str, zahl: float, beschreibung: str, kurz_gesagt: str) -> Feld:
        return Feld(kurz, kurz, MM, beschreibung, 0, tabelle, beschriftung=kurz_gesagt,
                    schritt=5, bis=zahl if fest else None, fest=fest)

    return [feld("a_1", regel.a_1, T("Abstand untereinander, längs der Faser"),
                 T("Längs der Faser")),
            feld("a_2", regel.a_2, T("Abstand der Reihen quer zur Faser"), T("Quer zur Faser")),
            feld("a_3", regel.a_3, T("Von der vordersten Spalte bis zum Hirnholz"),
                 T("Bis zum Hirnholz"))]


def holzfelder(lage: Stiftlage, verstaerkung: Verstaerkung) -> List[Feld]:
    """Das Holz, wo das Gelenk liegt, und was von den Wahlen dazukommt."""
    return querschnitt_und(
        Feld("u", "u", MM, T("Vom Gelenk bis zum Hirnholz"), 0,
             beschriftung=T("Gelenk bis Hirnholz"), schritt=5,
             hinweis=T("Das Gelenk ist der Punkt, an dem V, N und M gelten")), lage, verstaerkung)


def querschnitt_und(u: Optional[Feld], lage: Stiftlage, verstaerkung: Verstaerkung) -> List[Feld]:
    """Breite und Höhe, der Abstand ``u`` der Art, wo sie einen hat, und was von den Wahlen dazukommt."""
    felder = [Feld("b", "b", MM, T("Breite des Holzes"), 0, beschriftung=T("Breite"), schritt=20),
              Feld("h", "h", MM, T("Höhe des Holzes"), 0, beschriftung=T("Höhe"), schritt=20)]
    if u is not None:
        felder.append(u)
    if lage is Stiftlage.EIGENE:
        felder.append(Feld("a_o", "a_o", MM, T("Von der Oberkante des Holzes zur obersten Reihe"),
                           0, beschriftung=T("Ab Oberkante"), schritt=5))
    if verstaerkung is Verstaerkung.EIGENE:
        felder.append(Feld("R_90", "R_{90,d}", KN,
                           T("Widerstand der Verstärkung gegen Querzug, als Bemessungswert"), 1,
                           beschriftung=T("Widerstand quer"), schritt=1))
    return felder


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Holzende:
    """Die Masse des Anschlusses in m -- womit das Holz verbunden ist, sagt die Art."""

    stift: Stift
    bild: Schraubenbild
    lagen: Any
    b: float
    h: float
    u: float
    a_3: float
    a_o: Any
    """Von der Oberkante des Holzes zur obersten Reihe -- ``None``: in der Mitte."""

    quer: bool
    """Ob eine Kombination die Ränder oben und unten beansprucht."""

    zug: bool
    """Ob eine das Hirnholz beansprucht."""

    verstaerkt: bool

    @staticmethod
    def gemeinsam(w: SimpleNamespace, zahl: Any) -> Dict[str, Any]:
        """Was jede Art gleich liest: aus den Wahlen ``w`` und je Feld seiner Zahl in SI."""
        return dict(
            bild=Schraubenbild(round(zahl("reihen")), round(zahl("spalten")), zahl("a_2"),
                               zahl("a_1")),
            **{k: zahl(k) for k in ("b", "h", "a_3")},
            a_o=zahl("a_o") if w.lage is Stiftlage.EIGENE else None,
            quer=w.quer, zug=w.zug, verstaerkt=w.verstaerkung is Verstaerkung.EIGENE)

    @property
    def z(self) -> float:
        """Der Hebelarm: vom Gelenk zum Schwerpunkt der Stifte."""
        return self.u + self.a_3 + self.bild.breite / 2.0

    @property
    def z_stellen(self) -> int:
        """Wie viele Stellen der Hebelarm in mm braucht: mit gerader Zahl Spalten oft einen halben."""
        return 0 if abs(self.z * 1e3 - round(self.z * 1e3)) < 0.05 else 1

    @property
    def versatz(self) -> float:
        """Wie weit die Mitte der Stifte über der Achse des Holzes liegt."""
        return 0.0 if self.a_o is None else self.h / 2.0 - self.a_o - self.bild.hoehe / 2.0

    @property
    def rand_oben(self) -> float:
        return self.h / 2.0 - self.versatz - self.bild.hoehe / 2.0

    @property
    def rand_unten(self) -> float:
        return self.h / 2.0 + self.versatz - self.bild.hoehe / 2.0

    # -- Ob sie geht --------------------------------------------------------

    @property
    def mindest(self) -> Holzabstaende:
        """Die Mindestabstände in mm: ein Rand, den keine Kombination beansprucht, darf kleiner sein."""
        d, m = self.stift.groesse.d, self.stift.groesse.mindest
        return m._replace(a_3=m.a_3 if self.zug else 5.0 * d, a_4=m.a_4 if self.quer else 3.0 * d)

    @property
    def abstandstabelle(self) -> str:
        """Wo sie stehen."""
        return TABELLE_20

    def zu_klein(self) -> Dict[str, float]:
        """Je Abstand unter seinem Mindestwert diesen Mindestwert, m."""
        m = self.mindest
        grenzen = {"a_3": (self.a_3, m.a_3),
                   "a_o": (self.rand_oben, m.a_4), "a_u": (self.rand_unten, m.a_4)}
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
        for kurz, ab in Holzende.zu_klein(self).items():
            if kurz in ("a_o", "a_u"):
                ist = self.rand_oben if kurz == "a_o" else self.rand_unten
                vorlage = {"ist": ist * mm, "ab": ab * mm,
                           "stelle": normstelle(self.abstandstabelle)}
                saetze.append(
                    T("Die oberste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht "
                      "mindestens {ab:.0f} mm ({stelle}).", **vorlage) if kurz == "a_o" else
                    T("Die unterste Reihe ist zu nah am Rand des Holzes: {ist:.0f} mm, es braucht "
                      "mindestens {ab:.0f} mm ({stelle}).", **vorlage))
            else:
                saetze.append(T("Der Abstand {zeichen} ist für {groesse} zu klein: mindestens "
                                "{ab:.0f} mm ({stelle}).", zeichen=kurz, groesse=self.stift.name,
                                ab=ab * mm, stelle=normstelle(self.abstandstabelle)))
        if self.bild.anzahl < 2:
            saetze += self.nur_einer()
        return saetze

    def nur_einer(self) -> List[str]:
        """Was ein einzelner Stift nicht kann."""
        return [T("Ein einzelner Stift hält das Holz nicht gegen Verdrehen: es braucht "
                  "mindestens zwei.")]

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (T("Das Holz neben dem Anschluss, auch sein Knicken und Kippen."),
                T("In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die "
                  "Biegung der Stäbe ({stelle}).", stelle=normstelle(REFERENZ_FACHWERK)),
                T("Ermüdung, Erdbeben und Brand."))

    # -- Für die Nachweise --------------------------------------------------

    def holz(self, holzart: Holzart, **eigen: Any) -> Holzanschluss:
        """Der Baustein eines der Hölzer -- alle haben dieselben Stifte, und wo ``eigen`` keine nennt, dieselbe Höhe."""
        return Holzanschluss(self.stift, self.bild, **{"h": self.h, **eigen}, versatz=self.versatz, a_3=self.a_3,
                             laubholz=holzart is Holzart.LAUBHOLZ,
                             brettschicht=holzart is Holzart.BRETTSCHICHTHOLZ,
                             verstaerkt=self.verstaerkt)

    def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine:
        """Woraus sie besteht -- ``holzart`` je Rolle eines Holzes."""
        raise NotImplementedError

    def kraefte(self, k: Verbindungskombination) -> Schnittkraefte:
        """V, N und M im Schwerpunkt aller Stifte."""
        V, N = k.V.si, k.N.si
        return Schnittkraefte(N, V, k.M.si + V * self.z + N * self.versatz)


# ===========================================================================
# Das Bauteil
# ===========================================================================


class Holzverbindung(Verbindung):
    """Ein Holz an Stabdübeln oder Bolzen -- die Rolle seines Stoffs ist ``holz``."""

    WAHLEN = ("groesse", "abstaende", "lage", "verstaerkung", "quer", "zug")
    MASSE = ("b", "h", "reihen", "spalten", "a_1", "a_2", "a_3")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.holz.V),
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.holz.N),
        Kraftspalte(T("M in den Stiften [kNm]"), lambda w: w.holz.M, 2),
    )
    NIMMT = ("V", "N", "M")
    STOSSARTIG = True

    # Die Wahlen, wie die Grundlage sie setzt.
    groesse: Stiftgroesse
    abstaende: Abstandswahl
    lage: Stiftlage
    verstaerkung: Verstaerkung
    feuchteklasse: Feuchteklasse
    datenblatt: str
    quer: bool
    zug: bool

    def beiwerte_anmelden(self) -> None:
        for kurz, zeichen, einheit, beschreibung, stellen, zahl, stelle in (
                ("d", "d", MM, T("Durchmesser der Stifte"), self.STELLEN_D,
                 self.groesse.d, ""),
                ("eta_w", r"\eta_w", EINHEITSLOS, T("Beiwert der Holzfeuchte"), 2,
                 self.feuchteklasse.eta_w, TABELLE_4)):
            self.beiwert_anmelden(Feld(kurz, zeichen, einheit, beschreibung, stellen, stelle), zahl)

    def beiwert_anmelden(self, feld: Feld, zahl: float) -> None:
        self.anmelden(feld.kurz, *feld.vorgabe(self.id, self.abschnitt,
                                               T("Beiwerte und Durchmesser"),
                                               Groesse(zahl, feld.einheit)))

    #: Stellen des Durchmessers in mm.
    STELLEN_D = 0

    HEBELARM = T("Hebelarm vom Gelenk zu den Stiften")
    STEIFIGKEIT = T("Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im "
                    "Balkensystem")

    def holzart(self, rolle: str) -> Holzart:
        return HOLZSORTEN[self.stoffe[rolle].sorte].art

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Holzende = b.form
        b.bausteine = f.bausteine(self.holzart)
        b.wirkungen = {k.kennung: Wirkung((), Schnittkraefte(0.0, 0.0, 0.0), (),
                                          holz=f.kraefte(k)) for k in self.kombinationen}
        b.hinweise = self._hinweise(f)

    def _hinweise(self, f: Any) -> List[str]:
        """Was auffällt, ohne ein Nachweis zu sein."""
        saetze = []
        if f.verstaerkt and not self.datenblatt.strip():
            saetze.append(T("Zum Widerstand der Verstärkung fehlt noch, woher er kommt."))
        return saetze

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Die Holzdicken, der Hebelarm, wovon gerechnet wird -- und wie steif der Anschluss ist."""
        f: Holzende = b.form
        self.lagen_schreiben(f, e, p, w)
        self.hebelarm_schreiben(f, e, p, w)
        if abs(f.versatz) > TOLERANZ:
            p.text(T("Die Stifte sitzen {versatz:.0f} mm neben der Achse des Holzes: eine "
                     "Normalkraft bringt dazu das Moment N · {versatz:.0f} mm.",
                     versatz=abs(f.versatz) * 1e3))
        p.annahme(self.annahme())
        if self.verstaerkung is Verstaerkung.EIGENE and self.datenblatt.strip():
            p.text(T("Verstärkung gegen Querzug nach: {quelle}.", quelle=self.datenblatt.strip()))
        self._steifigkeit_schreiben(f, e, p, w)

    def hebelarm_schreiben(self, f: Any, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Wie weit die Stifte von dort weg sind, wo V, N und M gelten."""
        z = w.laenge("z", "z", f.z, stellen=f.z_stellen)
        n_2 = e["spalten"]
        p.formel(z, r"@u + @a + \frac{\left(@n - 1\right) \cdot @b}{2}" if f.bild.spalten > 1
                 else r"@u + @a",
                 {"u": e["u"], "a": e["a_3"],
                  **({"n": n_2, "b": e["a_1"]} if f.bild.spalten > 1 else {})},
                 titel=self.HEBELARM, referenz=REFERENZ_AUSMITTE,
                 name="Hebelarm am Schlitzblech")

    def schraeg_schreiben(self, K_1: Wert, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert:
        """Was vom Verschiebungsmodul bleibt, wo ein Holz schräg liegt: hier alles."""
        return K_1

    @property
    def steifigkeitstabelle(self) -> str:
        """Wo es steht."""
        return TABELLE_21

    def lagen_schreiben(self, f: Any, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Was verbunden ist, und die Dicken der Hölzer."""
        raise NotImplementedError

    def annahme(self) -> str:
        """Wovon die Rechnung bei Stift und Loch ausgeht."""
        raise NotImplementedError

    def _steifigkeit_schreiben(self, f: Holzende, e: Eingaben, p: Protokoll,
                               w: Zwischenwerte) -> None:
        eta = self.feuchteklasse.eta_w_steif
        K_1 = self.schraeg_schreiben(self.je_fuge_schreiben(f, e, p, w), e, p, w)
        n, fugen = w.zahl("n", "n", f.bild.anzahl, stellen=0), w.zahl("p", "p", f.lagen.fugen,
                                                                      stellen=0)
        K = w.wert("K_ser", "K_{ser}", Groesse.aus_si(
            eta * f.bild.anzahl * f.lagen.fugen * K_1.groesse.si, MN_PRO_M), 1)
        p.formel(K, r"@e \cdot @n \cdot @p \cdot @K",
                 {"e": w.zahl("eta_K", r"\eta_{w}", eta, stellen=2), "n": n, "p": fugen, "K": K_1},
                 titel=self.STEIFIGKEIT, referenz=self.steifigkeitstabelle,
                 name="Verschiebungsmodul eines Anschlusses mit Stabdübeln")

    def je_fuge_schreiben(self, f: Any, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert:
        """Das Verschiebungsmodul je Stift und Fuge, längs der Faser."""
        rolle = min((h.rolle for h in f.bausteine(self.holzart).stifte.hoelzer),
                    key=lambda r: e.g(f"rho_k_{r}").si)
        beiwert = 3 if f.lagen.bleche == 0 else 6
        je = verschiebungsmodul(self.groesse.d, e.g(f"rho_k_{rolle}").si, beiwert)
        K_1 = w.wert("K_1", "K_{ser,1}", Groesse(je, N_PRO_MM), 0)
        p.formel(K_1, rf"{beiwert} \cdot \sqrt{{@r}} \cdot \left(@d\right)^{{1.7}}",
                 {"r": e[f"rho_k_{rolle}"], "d": e["d"]},
                 empirisch={"r": KG_PRO_M3, "d": MM},
                 titel=T("Verschiebungsmodul je Stift und Fuge, längs der Faser"),
                 referenz=TABELLE_21,
                 name=("Verschiebungsmodul eines Stifts, Holz–Holz" if beiwert == 3
                       else "Verschiebungsmodul eines Stabdübels, Stahl–Holz"))
        return K_1
