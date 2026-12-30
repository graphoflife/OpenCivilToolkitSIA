"""
opencivil/verbindungen/arten/profilstoss.py -- ein I-Profil, mit geschraubten Laschen gestossen.

VERANTWORTUNG:
Zwei gleiche Stücke eines I-Profils stossen stumpf aneinander. Laschen an
beiden Flanschen und beidseits des Stegs gehen über die Fuge und sind auf
beiden Seiten gleich verschraubt. Der Stoss trägt Moment, Querkraft und
Normalkraft; wie sie sich verteilen, sagt :mod:`opencivil.verbindungen.stoss`.

DIE KRÄFTE:
N, V und M gelten in der Mitte des Stosses.

DIE FORM:
x ab der Mitte des Stosses, längs des Trägers, z ab seiner Achse nach oben. Gerechnet
wird eine Seite, die andere ist ihr Spiegelbild.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, ClassVar, Dict, List, Mapping, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN, KNM, MM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import hilfe, nachweise_stoss as pruefungen
from opencivil.verbindungen.arten import profilstoss_bild
from opencivil.verbindungen.arten.auflage import HALBE_MUTTER, Auflage
from opencivil.verbindungen.arten.fahnenblech import Abstandswahl
from opencivil.verbindungen.arten.traegerende import TOLERANZ
from opencivil.verbindungen.bausteine import (
    Blechschnitt, Linie, Lochblech, Riss, Schraubengruppe, risse_am_ende,
)
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.gruppe import Schraubenbild
from opencivil.verbindungen.legende import massgebende
from opencivil.verbindungen.mittel.schraube import (
    TABELLE_17, Festigkeitsklasse, Scherfuge, Schraube, Schraubengroesse, klemmhinweis,
)
from opencivil.verbindungen.stoss import Druckblech, Flansch, Stoss
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

#: Wie weit eine Mutter mit Scheibe und dem Ende der Schraube vorsteht, als Teil des Durchmessers.
MUTTERHOEHE = 1.1

#: So verschieden dürfen die Flächen der Laschen aussen und innen sein, bis ein Hinweis steht (nach Vorgabe).
UNGLEICH_AB = 1.25


class Flanschlaschen(Wahl):
    """Wo an einem Flansch Laschen liegen."""

    AUSSEN = ("aussen", beschriftung(T("Nur aussen")),
              T("Je Flansch eine Lasche auf seiner Aussenseite: die Schrauben scheren in einer Fuge ab"))
    BEIDSEITS = ("beidseits", beschriftung(T("Aussen und innen")),
                 T("Dazu innen zwei schmale, beidseits des Stegs: die Schrauben scheren in zwei Fugen ab"))


class Momentweg(Wahl):
    """Was das Moment über den Stoss trägt."""

    ALLE = ("alle", beschriftung(T("Flansche und Steg")),
            T("Jeder Teil nimmt so viel vom Moment, wie seiner Steifigkeit entspricht"))
    FLANSCHE = ("flansche", beschriftung(T("Nur die Flansche")),
                T("Die Laschen an den Flanschen tragen das ganze Moment, die am Steg nur die Querkraft"))


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _schrauben() -> List[Feld]:
    return [Feld("n_f", "n_f", EINHEITSLOS, T("Schrauben hintereinander am Flansch, in jeder der zwei Reihen "
                                              "einer Seite"), 0, beschriftung=T("Am Flansch hintereinander"), schritt=1,
                 hinweis=T("Auf jeder Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs")),
            Feld("n_w", "n_w", EINHEITSLOS, T("Schrauben übereinander am Steg"), 0,
                 beschriftung=T("Am Steg übereinander"), schritt=1),
            Feld("m_w", "m_w", EINHEITSLOS, T("Schrauben hintereinander am Steg, auf einer Seite des Stosses"), 0,
                 beschriftung=T("Am Steg hintereinander"), schritt=1)]


def abstandsfelder(groesse: Schraubengroesse, abstaende: Abstandswahl, fuge: str = "") -> List[Feld]:
    """Die Abstände, mit der Fuge, wo ``fuge`` sie beschreibt."""
    regel, fest = groesse.regel, abstaende is Abstandswahl.REGEL

    def feld(kurz: str, zahl: float, beschreibung: str, kurz_gesagt: str) -> Feld:
        return Feld(kurz, kurz, MM, beschreibung, 0, TABELLE_17, beschriftung=kurz_gesagt, schritt=5,
                    bis=zahl if fest else None, fest=fest)

    return [Feld("w", "w", MM, T("Abstand der beiden Reihen am Flansch, quer zum Steg"), 0,
                 beschriftung=T("Über den Steg"), schritt=5,
                 hinweis=T("So weit, dass Schraube und Schlüssel neben Steg, Naht und Ausrundung "
                           "Platz haben")),
            Feld("p_z", "p_z", MM, T("Abstand der Schrauben am Steg übereinander"), 0,
                 beschriftung=T("Am Steg übereinander"), schritt=5),
            feld("p_1", regel.p, T("Abstand der Schrauben hintereinander, am Flansch und am Steg"),
                 T("Hintereinander")),
            feld("e_1", regel.e_1, T("Randabstand am Ende der Laschen und des Profils, am Steg auch oben und "
                                     "unten"), T("Rand")),
            *([Feld("g", "g", MM, fuge, 0, beschriftung=T("Fuge"), schritt=5,
                    hinweis=T("5 bis 10 mm sind üblich, damit sich die Stücke einpassen lassen"))] if fuge else [])]


def _abstaende(groesse: Schraubengroesse, abstaende: Abstandswahl) -> List[Feld]:
    return abstandsfelder(groesse, abstaende, T("Fuge zwischen den beiden Trägern"))


def _am_flansch(laschen: Flanschlaschen) -> List[Feld]:
    felder = [Feld("t_L", "t_L", MM, T("Dicke der Laschen aussen am Flansch"), 0, beschriftung=T("Dicke aussen"),
                   schritt=1),
              Feld("b_L", "b_L", MM, T("Breite der Laschen aussen am Flansch"), 0, beschriftung=T("Breite aussen"),
                   schritt=5, hinweis=T("Höchstens so breit wie der Flansch"))]
    if laschen is Flanschlaschen.AUSSEN:
        return felder
    return [*felder,
            Feld("t_I", "t_I", MM, T("Dicke der Laschen innen am Flansch"), 0, beschriftung=T("Dicke innen"), schritt=1),
            Feld("b_I", "b_I", MM, T("Breite einer Lasche innen am Flansch, ab seinem Rand"), 0,
                 beschriftung=T("Breite innen"), schritt=5,
                 hinweis=T("Eine auf jeder Seite des Stegs, bis vor die Ausrundung"))]


def _am_steg() -> List[Feld]:
    return [Feld("t_S", "t_S", MM, T("Dicke einer Lasche am Steg"), 0, beschriftung=T("Dicke"), schritt=1,
                 hinweis=T("Eine auf jeder Seite des Stegs; ihre Höhe folgt aus den Schrauben"))]


#: Die Zahlen eines Stosses, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
SCHRAUBEN = Gruppe(T("Schrauben im Stoss"), _schrauben)
LASCHEN = (Gruppe(T("Laschen am Flansch"), _am_flansch, nach=("laschen",)), Gruppe(T("Laschen am Steg"), _am_steg))
VORGABEN = (SCHRAUBEN, Gruppe(T("Abstände der Schrauben"), _abstaende, nach=("groesse", "abstaende")), *LASCHEN)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """Die Masse einer Seite des Stosses in m -- das Profil in mm, wie die Tabelle es gibt."""

    profil: Profil
    schraube: Schraube
    am_flansch: Schraubenbild
    """Zwei Reihen, um ``w`` auseinander."""

    am_steg: Schraubenbild
    e_1: float
    g: float
    t_L: float
    b_L: float
    t_S: float
    t_I: float = 0.0
    """Ohne Laschen innen null."""

    b_I: float = 0.0
    nur_flansche: bool = False
    """Ob die Flansche das ganze Moment tragen."""

    kontakt: bool = False
    """Ob die Stücke aufeinander stehen und der Druck durch die Fuge geht."""

    ROLLE: ClassVar[str] = "traeger"
    """Unter welchem Namen sein Stahl steht."""

    FLANSCH: ClassVar[str] = T("Flansch des Trägers")
    STEG: ClassVar[str] = T("Steg des Trägers")

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Profilstoss.WAHLEN`) und je Feld seiner Zahl in m."""
        w = SimpleNamespace(**wahlen)
        innen = ("t_I", "b_I") if w.laschen is Flanschlaschen.BEIDSEITS else ()
        kontakt = cls._mit_kontakt(w)
        masse = {k: zahl(k) for k in ("e_1", "t_L", "b_L", "t_S", *innen)}
        return cls(wahlen[cls.ROLLE], Schraube(w.groesse, w.klasse, w.fuge),
                   Schraubenbild(2, round(zahl("n_f")), zahl("w"), zahl("p_1")),
                   Schraubenbild(round(zahl("n_w")), round(zahl("m_w")), zahl("p_z"), zahl("p_1")),
                   g=0.0 if kontakt else zahl("g"), kontakt=kontakt,
                   nur_flansche=w.momentweg is Momentweg.FLANSCHE, **masse)

    @classmethod
    def _mit_kontakt(cls, wahl: SimpleNamespace) -> bool:
        """Ein Träger ist kein Druckglied: seine Stücke berühren sich nicht."""
        return False

    def mass(self, zeichen: str) -> float:
        """Ein Mass des Profils, m."""
        return self.profil.masse[zeichen] * 1e-3

    @property
    def innen(self) -> bool:
        """Ob es auch innen am Flansch Laschen hat."""
        return self.t_I > 0.0

    @property
    def w(self) -> float:
        return self.am_flansch.p_1

    @property
    def z(self) -> float:
        """Zwischen den Achsen der Flansche."""
        return self.mass("h") - self.mass("t_f")

    @property
    def h_w(self) -> float:
        """Der Steg zwischen den Flanschen."""
        return self.mass("h") - 2.0 * self.mass("t_f")

    @property
    def A(self) -> float:
        """Die Fläche des Profils, mit den Ausrundungen."""
        return (2.0 * self.mass("b") * self.mass("t_f") + self.mass("t_w") * self.h_w
                + (4.0 - math.pi) * self.mass("r") ** 2)

    @property
    def h_S(self) -> float:
        """Die Höhe der Laschen am Steg."""
        return self.am_steg.hoehe + 2.0 * self.e_1

    @property
    def x_1(self) -> float:
        """Von der Mitte des Stosses zu den ersten Schrauben."""
        return self.g / 2.0 + self.e_1

    @property
    def L_K(self) -> float:
        """Die längste Strecke einer Lasche ohne Schrauben."""
        return max(2.0 * self.x_1, self.am_flansch.p_2)

    def laenge(self, bild: Schraubenbild) -> float:
        """Die Länge der Laschen mit den Schrauben ``bild`` auf jeder Seite."""
        return 2.0 * (self.x_1 + bild.breite + self.e_1)

    @property
    def rand_aussen(self) -> float:
        """Vom Loch zum seitlichen Rand der äusseren Lasche."""
        return (self.b_L - self.w) / 2.0

    @property
    def rand_flansch(self) -> float:
        """Vom Loch zum Rand des Flanschs -- und der Laschen innen, die dort bündig sind."""
        return (self.mass("b") - self.w) / 2.0

    # -- Ob sie geht --------------------------------------------------------

    def w_mindestens(self) -> float:
        """Wie weit die Reihen am Flansch auseinander stehen müssen, damit die Muttern neben dem Steg liegen."""
        neben_steg = Auflage.STUETZENFLANSCH.neben_dem_steg(self.profil, self.schraube.d)
        return 2.0 * max(neben_steg, self.mass("t_w") / 2.0 + self.t_S + HALBE_MUTTER * self.schraube.d)

    def zu_klein(self) -> Dict[str, float]:
        """Je Abstand unter seinem Mindestwert (Tabelle 17) diesen Mindestwert, m."""
        m = self.schraube.groesse.mindest
        grenzen = {"p_1": (self.am_flansch.p_2, m.p), "p_z": (self.am_steg.p_1, m.p), "e_1": (self.e_1, m.e_1),
                   "e_2": (self.rand_aussen, m.e_2)}
        return {kurz: ab * 1e-3 for kurz, (ist, ab) in grenzen.items() if ist < ab * 1e-3 - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, klein = 1e3, self.zu_klein()
        rand_ab = klein.pop("e_2", None)
        saetze = [T("Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm "
                    "({stelle}).", zeichen=kurz, groesse=self.schraube.groesse.value, ab=ab * mm,
                    stelle=normstelle(TABELLE_17)) for kurz, ab in klein.items()]
        if rand_ab is not None:
            saetze.append(T("Neben den Schrauben ist die Lasche am Flansch zu schmal: b_L muss mindestens "
                            "{ab:.0f} mm sein ({stelle}).", ab=(self.w + 2.0 * rand_ab) * mm,
                            stelle=normstelle(TABELLE_17)))
        if self.b_L > self.mass("b") + TOLERANZ:
            saetze.append(T("Die Lasche ist breiter als der Flansch: b_L darf höchstens {bis:.0f} mm sein.",
                            bis=self.mass("b") * mm))
        if self.w < self.w_mindestens() - TOLERANZ:
            saetze.append(T("Die Muttern haben neben dem Steg keinen Platz: w muss mindestens "
                            "{ab:.0f} mm sein.", ab=math.ceil(self.w_mindestens() * mm - 1e-6)))
        saetze += Auflage.STUETZENFLANSCH.rand(self.profil, self.w, self.schraube)
        return saetze + self._laschen_innen() + self._laschen_am_steg()

    def _laschen_innen(self) -> List[str]:
        """Ob die Laschen innen zwischen Ausrundung und Rand passen und um die Schrauben genug breit sind."""
        if not self.innen:
            return []
        mm = 1e3
        platz = (self.mass("b") - self.mass("t_w")) / 2.0 - self.mass("r")
        ab = self.rand_flansch + self.schraube.groesse.mindest.e_2 * 1e-3
        if self.b_I > platz + TOLERANZ:
            return [T("Die Laschen innen stossen an die Ausrundung: b_I darf höchstens {bis:.0f} mm sein.",
                      bis=math.floor(platz * mm + 1e-6))]
        if self.b_I < ab - TOLERANZ:
            return [T("Neben den Schrauben sind die Laschen innen zu schmal: b_I muss mindestens {ab:.0f} mm "
                      "sein ({stelle}).", ab=math.ceil(ab * mm - 1e-6), stelle=normstelle(TABELLE_17))]
        return []

    def _laschen_am_steg(self) -> List[str]:
        """Ob die Laschen am Steg und ihre Muttern zwischen den Flanschen Platz haben."""
        mm, d = 1e3, self.schraube.d
        platz = self.h_w - 2.0 * self.mass("r")
        if self.h_S > platz + TOLERANZ:
            return [T("Die Laschen am Steg passen nicht zwischen die Ausrundungen: sie sind {h:.0f} mm hoch, "
                      "Platz ist für {platz:.0f} mm.", h=self.h_S * mm, platz=math.floor(platz * mm + 1e-6))]
        # Beide Muttern im selben Raum: seitlich, was vom Steg vorsteht, und lotrecht, was vom Flansch hängt.
        seitlich = self.w / 2.0 - HALBE_MUTTER * d - (self.mass("t_w") / 2.0 + self.t_S + MUTTERHOEHE * d)
        lotrecht = (self.h_w / 2.0 - self.t_I - MUTTERHOEHE * d) - (self.am_steg.hoehe / 2.0 + HALBE_MUTTER * d)
        if max(seitlich, lotrecht) < -TOLERANZ:
            return [T("Die obersten und untersten Schrauben am Steg sind den Schrauben am Flansch im Weg: es "
                      "braucht am Steg weniger übereinander oder ein grösseres w.")]
        return []

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (T("Der Träger selbst, auch sein Kippen: der Stoss gehört dorthin, wo er seitlich gehalten oder "
                  "wenig beansprucht ist."),
                T("Das Rutschen im Spiel der Löcher: der Träger knickt am Stoss etwas ab. Wo das stört, "
                  "braucht es vorgespannte Schrauben, die nicht gleiten."),
                T("Biegung quer zum Steg und Torsion."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht, Blick von oben und Schnitt."""
        return profilstoss_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return profilstoss_bild.raum(self)

    # -- Für die Nachweise --------------------------------------------------

    def stoss(self) -> Stoss:
        """Seine Bausteine -- welcher Teil von M und N durch den Steg geht, ohne die Ausrundungen."""
        t_w, h_w, b, t_f = self.mass("t_w"), self.h_w, self.mass("b"), self.mass("t_f")
        I_w, I_f = t_w * h_w ** 3 / 12.0, b * t_f * self.z ** 2 / 2.0
        A_w, A_f = t_w * h_w, 2.0 * b * t_f
        flansche = tuple(Schraubengruppe(self.schraube, self.am_flansch, self._bleche_am_flansch(),
                                         fugen=2 if self.innen else 1, ort=ort)
                         for ort in (T("am gezogenen Flansch"), T("am gedrückten Flansch")))
        return Stoss(
            z=self.z, kappa_M=0.0 if self.nur_flansche else I_w / (I_w + I_f), kappa_N=A_w / (A_w + A_f),
            e_S=self.x_1 + self.am_steg.breite / 2.0,
            gruppen=(*flansche, self._gruppe_am_steg()),
            schnitte=(Blechschnitt("blech", 2.0 * self.t_S, self.h_S, T("in den beiden Laschen am Steg"), "h_S",
                                   knickt=False),
                      *((Blechschnitt("blech", self.t_L, self.b_L, T("in der Lasche aussen"), "b_L", knickt=False),)
                        if self.kontakt else ())),
            flansch=Flansch(self.ROLLE, b, t_f, 2, self.schraube.d_0, self.x_1 + self.am_flansch.breite),
            laschen=self._druckbleche(), kontakt=self.kontakt, A=self.A,
            e_f=self.x_1 + self.am_flansch.breite / 2.0)

    def _bleche_am_flansch(self) -> Tuple[Lochblech, ...]:
        """Die Laschen und der Flansch, durch die dieselben Schrauben gehen."""
        laenge = 2.0 * (self.am_flansch.breite + self.e_1)

        def risse(breite: float, zug: Linie, am_rand: str) -> Tuple[Riss, ...]:
            return (*self._quer(zug), Riss("pl", T("der volle Querschnitt fliesst"), False, voll=breite),
                    Riss("net", T("Riss durch die ersten beiden Schrauben"), False, zug=zug),
                    *((Riss("b", am_rand, False, zug=Linie(2.0 * self.rand_aussen, 1.0),
                            schub=Linie(laenge, 0.0)),) if am_rand else ()))

        aussen = Lochblech(
            T("Lasche aussen"), "L", "blech", self.t_L, self.e_1, self.rand_aussen,
            (*risse(self.b_L * self.t_L, Linie(self.b_L, 2.0), T("die Streifen neben den Schrauben reissen aus")),
             Riss("m", T("das Stück zwischen den Schrauben reisst aus"), False, zug=Linie(self.w, 1.0),
                  schub=Linie(laenge, 0.0))), anzahl=2 if self.innen else 1, teil=T("Lasche aussen: die halbe Kraft"))
        # Zwischen den Schrauben hält der Steg den Flansch: es reissen nur die Streifen am Rand aus.
        flansch = Lochblech(
            self.FLANSCH, "f", self.ROLLE, self.mass("t_f"), self.e_1, self.rand_flansch,
            (*self._quer(Linie(self.mass("b"), 2.0)), Riss("b", T("die Streifen neben den Schrauben reissen aus"), False,
                  zug=Linie(2.0 * self.rand_flansch, 1.0), schub=Linie(laenge, 0.0)),))
        if not self.innen:
            return aussen, flansch
        rand = min(self.rand_flansch, self.b_I - self.rand_flansch)
        innen = Lochblech(
            T("Laschen innen"), "I", "blech", self.t_I, self.e_1, rand,
            (*risse(2.0 * self.b_I * self.t_I, Linie(2.0 * self.b_I, 2.0), ""),
             Riss("b", T("die schmaleren Streifen neben den Schrauben reissen aus"), False,
                  zug=Linie(2.0 * rand, 1.0), schub=Linie(laenge, 0.0))),
            anzahl=2, teil=T("Laschen innen: zusammen die halbe Kraft"))
        return aussen, flansch, innen

    def _quer(self, linie: Linie) -> Tuple[Riss, ...]:
        """Der Riss durch beide Löcher unter der Kraft quer zum Steg, die nur ein Kontaktstoss bringt."""
        return (Riss("v", T("Schub durch die Lochreihe"), True, schub=linie),) if self.kontakt else ()

    def _gruppe_am_steg(self) -> Schraubengruppe:
        b, e = self.am_steg, self.e_1
        lasche = Lochblech(T("Lasche am Steg"), "S", "blech", self.t_S, e, e,
                           risse_am_ende(b, e, self.h_S, b.hoehe + e), hoehe=self.h_S, anzahl=2)
        steg = Lochblech(self.STEG, "w", self.ROLLE, self.mass("t_w"), e, None, (
            Riss("v", T("Schub durch die Lochreihe"), True, schub=Linie(self.h_w, b.reihen)),
            Riss("N", T("ein Block reisst aus, unter Zug"), False, zug=Linie(b.hoehe, b.reihen - 1.0),
                 schub=Linie(2.0 * (b.breite + e), 0.0))))
        return Schraubengruppe(self.schraube, b, (lasche, steg), fugen=2, ort=T("am Steg"))

    def _druckbleche(self) -> Tuple[Druckblech, ...]:
        n = 2 if self.innen else 1
        return (Druckblech("L", T("in der Lasche aussen"), self.t_L, self.b_L, self.L_K, n),
                *((Druckblech("I", T("in den Laschen innen"), self.t_I, 2.0 * self.b_I, self.L_K, n),)
                  if self.innen else ()),
                Druckblech("S", T("in den Laschen am Steg"), self.t_S, self.h_S, self.L_K, 2, am_steg=True))


# ===========================================================================
# Das Bauteil
# ===========================================================================


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "bauteile": {
        "zeilen": [
            [T("Träger"), T("ein I-Profil, auf beiden Seiten des Stosses dasselbe")],
            [T("Wo stossen"), T("am besten dort, wo das Moment klein ist: im Durchlaufträger etwa bei einem "
                                "Fünftel der Spannweite neben der Stütze")],
        ],
    },
    "schrauben": {
        "zeilen": [
            [T("Am Flansch"), T("je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Sie "
                                "übertragen die Zug- und die Druckkraft aus dem Moment")],
            [T("Am Steg"), T("sie scheren immer in zwei Fugen ab. Zwei hintereinander helfen gegen das Moment, "
                             "das die Querkraft neben der Mitte des Stosses macht")],
        ],
    },
    "abstaende": hilfe.STOSS_ABSTAENDE,
    "am_flansch": {
        "zeilen": [
            [T("Aussen und innen"), T("so scheren die Schrauben in zwei Fugen ab, und der Stoss wird kürzer. "
                                      "Aussen und innen soll etwa gleich viel Blech liegen")],
            [T("Dicke"), T("die Laschen zusammen etwa so stark wie der Flansch, in gleichem Stahl also etwas "
                           "mehr Fläche als er: die Löcher schwächen auch sie")],
        ],
    },
    "am_steg": hilfe.STOSS_AM_STEG,
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
            ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Normalkraft im Träger, Zug ist positiv")],
            ["M", T("das Moment; ob oben oder unten Zug ist, spielt keine Rolle")],
        ],
    },
}


class Traegerstoss(Verbindung):
    """Ein Träger, mit Laschen gestossen -- ``stoffe`` je Rolle: ``traeger`` und ``blech``."""

    WAS = T("Trägerstoss")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("traeger", "groesse", "klasse", "fuge", "abstaende", "laschen", "momentweg")
    NACHWEISE = pruefungen.NACHWEISE
    MASSE = ("t_L", "b_L", "t_I", "b_I", "t_S", "w", "p_1", "p_z", "e_1", "g")
    NIMMT = ("V", "N", "M")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V),
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.N),
        Kraftspalte(Mathe(r"M_{Ed}\ [\mathrm{kNm}]"), lambda w: w.M),
        Kraftspalte(T("Zug im Flansch [kN]"), lambda w: w.zug),
        Kraftspalte(T("Druck im Flansch [kN]"), lambda w: w.druck),
        Kraftspalte(T("M in den Schrauben am Steg [kNm]"), lambda w: w.steg.M),
    )

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    traeger: Profil
    groesse: Schraubengroesse
    klasse: Festigkeitsklasse
    fuge: Scherfuge
    abstaende: Abstandswahl
    laschen: Flanschlaschen
    momentweg: Momentweg

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu der Elastizitätsmodul der Laschen: unter Druck können sie knicken."""
        return [*super().bezuege(), Eingabebezug("E_a_blech", self.stoffe["blech"].id_von("E_a"))]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.bausteine = b.form.stoss()
        b.wirkungen = {k.kennung: b.bausteine.wirkung(k.N.si, k.V.si, k.M.si) for k in self.kombinationen}
        b.hinweise = hinweise(b.form, e)

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Die Laschen, und welcher Teil von M und N durch den Steg geht."""
        f: Form = b.form
        s: Stoss = b.bausteine
        fuge = {} if f.kontakt else {"g": e["g"]}
        p.text(T("{profil}, gestossen mit Laschen an beiden Flanschen und am Steg. Je Seite des Stosses {n} "
                 "Schrauben {schraube} an jedem Flansch und {m} am Steg.", profil=f.profil.name,
                 n=f.am_flansch.anzahl, m=f.am_steg.anzahl, schraube=f.schraube.name))
        for kurz, zeichen, bild, anzahl, titel in (
                ("L_f", "L_f", f.am_flansch, e["n_f"], T("Länge der Laschen am Flansch")),
                ("L_w", "L_w", f.am_steg, e["m_w"], T("Länge der Laschen am Steg"))):
            p.formel(w.laenge(kurz, zeichen, f.laenge(bild), stellen=0),
                     r"2 \cdot \left(@n - 1\right) \cdot @p + 4 \cdot @e" + ("" if f.kontakt else " + @g"),
                     {"n": anzahl, "p": e["p_1"], "e": e["e_1"], **fuge}, titel=titel,
                     name="Länge der Laschen eines Stosses")
        p.formel(w.laenge("h_S", "h_S", f.h_S, stellen=0), r"\left(@n - 1\right) \cdot @p + 2 \cdot @e",
                 {"n": e["n_w"], "p": e["p_z"], "e": e["e_1"]}, titel=T("Höhe der Laschen am Steg"),
                 name="Höhe der Laschen am Steg")
        t_w, h_w = w.laenge("t_w", "t_w", f.mass("t_w")), w.laenge("h_w", "h_w", f.h_w)
        b_f, t_f = w.laenge("b", "b", f.mass("b"), stellen=0), w.laenge("t_f", "t_f", f.mass("t_f"))
        z = w.laenge("z", "z", f.z)
        p.formel(z, r"@h - @t", {"h": w.laenge("h", "h", f.mass("h"), stellen=0), "t": t_f},
                 titel=T("Zwischen den Achsen der Flansche"), name="Hebelarm der Flansche")
        if s.kappa_M:
            p.formel(w.zahl("kappa_M", r"\kappa_M", s.kappa_M),
                     r"\frac{@w \cdot \left(@h\right)^{3} / 12}{@w \cdot \left(@h\right)^{3} / 12 + @b \cdot @f \cdot "
                     r"\left(@z\right)^{2} / 2}", {"w": t_w, "h": h_w, "b": b_f, "f": t_f, "z": z},
                     titel=T("Teil des Moments, der durch den Steg geht"), referenz="nach Vorgabe",
                     name="Anteil des Stegs am Moment")
        p.formel(w.zahl("kappa_N", r"\kappa_N", s.kappa_N),
                 r"\frac{@w \cdot @h}{@w \cdot @h + 2 \cdot @b \cdot @f}", {"w": t_w, "h": h_w, "b": b_f, "f": t_f},
                 titel=T("Teil der Normalkraft, der durch den Steg geht"), referenz="nach Vorgabe",
                 name="Anteil des Stegs an der Normalkraft")
        p.formel(w.laenge("e_S", "e_S", s.e_S),
                 ("" if f.kontakt else r"\frac{@g}{2} + ") + r"@e + \frac{\left(@n - 1\right) \cdot @p}{2}",
                 {**fuge, "e": e["e_1"], "n": e["m_w"], "p": e["p_1"]},
                 titel=T("Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg"),
                 name="Hebelarm der Schrauben am Steg eines Stosses")
        p.annahme(T("Die Flansche tragen das ganze Moment als Kräftepaar, der Steg die Querkraft.")
                  if f.nur_flansche else
                  T("Moment und Normalkraft verteilen sich nach der Steifigkeit auf Flansche und Steg, die "
                    "Querkraft geht durch den Steg."))
        p.annahme(T("Die Schrauben am Steg sitzen neben der Mitte des Stosses: die Querkraft bringt ihnen dazu das "
                    "Moment V · e_S."))
        if f.innen:
            p.annahme(T("Die Laschen aussen und die beiden innen bekommen je die halbe Kraft eines Flanschs."))
        for satz in self.zum_druck(f):
            p.annahme(satz)

    @staticmethod
    def zum_druck(f: Form) -> Sequence[str]:
        """Welchen Weg der Druck nimmt, je ein Satz."""
        return (T("Auch Druck geht ganz durch die Laschen: in der Fuge berühren sich die Stücke nicht."),)

    def legende(self, b: Verbindungsbefund) -> List[str]:
        groesste = massgebende(self, b, lambda w: max(w.zug, w.druck))
        if groesste is None:
            return []
        name, s = groesste
        return [T("Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
                  "bleiben {V} und {M}.", name=name, F=zahlformel("F_{Ed}", max(s.zug, s.druck), KN, 0),
                  V=zahlformel("V_{Ed}", abs(s.V), KN, 0), M=zahlformel("M_{Ed}", s.steg.M, KNM, 1))]


def hinweise(f: Form, e: Eingaben) -> List[str]:
    """Was auffällt, ohne ein Nachweis zu sein."""
    innen, aussen = 2.0 * f.b_I * f.t_I, f.b_L * f.t_L
    saetze = []
    laschen = (aussen + innen) * e.g("f_yd_blech").si
    flansch = f.mass("b") * f.mass("t_f") * e.g(f"f_yd_{f.ROLLE}").si
    if laschen < flansch * (1.0 - 1e-9) and not f.kontakt:
        saetze.append(T("Die Laschen an einem Flansch sind schwächer als er selbst: sie fliessen bei {laschen:.0f} "
                        "kN, er bei {flansch:.0f} kN.", laschen=laschen / 1e3, flansch=flansch / 1e3))
    if f.innen and max(innen, aussen) > UNGLEICH_AB * min(innen, aussen):
        saetze.append(T("Aussen liegen {aussen:.0f} mm² Blech, innen {innen:.0f} mm²: bei so verschiedenen "
                        "Flächen teilt sich die Kraft nicht mehr hälftig, wie hier gerechnet.",
                        aussen=aussen * 1e6, innen=innen * 1e6))
    return saetze + klemmhinweis(f.schraube, max(f.t_L + f.mass("t_f") + f.t_I, 2.0 * f.t_S + f.mass("t_w")))
