"""
opencivil/verbindungen/arten/winkelanschluss.py -- der Winkelanschluss: ein Träger an ein oder zwei Winkeln.

VERANTWORTUNG:
Ein oder zwei Winkel, mit einem Schenkel an den Steg eines I-Trägers
geschraubt und mit dem anderen an den Flansch oder Steg einer Stütze oder an
den Steg eines Hauptträgers: ihre Vorgaben, ihre Form (:class:`Form`) und das
Bauteil im Rechenwerk (:class:`Winkelanschluss`). Geschweisst wird nichts.

DAS GELENK:
Der Träger kann sich verdrehen, weil sich die Schenkel am tragenden Bauteil
biegen: das Gelenk liegt an dessen Fläche. V wirkt also dort, im Rücken der
Winkel. Von dort sind es w_1 bis zu den Schrauben im Trägersteg: sie bekommen
V und das Moment V · w_1. Am tragenden Bauteil trägt jeder Winkel seinen Teil
von V, und seine Schrauben sitzen w_2 neben dem Rücken: sie bekommen dazu
V · w_2 in der Ebene des Schenkels. Ein einzelner Winkel trägt V aus der
Mitte des Trägerstegs, um dessen halbe Dicke weiter weg.

AUF DER SICHEREN SEITE:
Die Schrauben am tragenden Bauteil tragen dieses Moment allein. Zwei Winkel
stützen sich oben auch gegenseitig am Steg ab; das zählt nicht mit.

WAS N BEDEUTET:
N wirkt in der Achse des Trägers. Zug biegt die Schenkel am tragenden Bauteil
auf, und dafür gibt die SIA 263 keine Formel; Druck kann den Schenkel am Steg
ausknicken und an einem Steg auch diesen biegen. Beides steht da als «offen».

ANNAHMEN, NICHT NACHGESCHLAGEN:
Wo das Gelenk liegt, dass die Schrauben am tragenden Bauteil das Moment
allein tragen, und wie weit eine Mutter neben der Ausrundung sitzt.

EINHEITEN UND ACHSEN:
SI-Basis. x vom tragenden Bauteil in den Träger, 0 an dessen Fläche, dort wo
die Winkel anliegen; z nach oben, 0 auf der Achse des Trägers.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.tabelle import Profil
from opencivil.stahlprofile.winkel import Winkelprofil
from opencivil.verbindungen import hilfe, nachweise as pruefungen
from opencivil.verbindungen.arten import traegerende, winkelanschluss_bild
from opencivil.verbindungen.arten.auflage import HALBE_MUTTER, Auflage, gebraucht
from opencivil.verbindungen.arten.fahnenblech import Abstandswahl, Blechlage
from opencivil.verbindungen.arten.traegerende import TOLERANZ, Ausklinkung, Traegerende
from opencivil.verbindungen.bausteine import (
    Bausteine, Blechschnitt, Linie, Lochblech, Riss, Schraubengruppe, Wirkung, risse_am_ende,
)
from opencivil.verbindungen.bauteil import (
    Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination,
)
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel.schraube import (
    TABELLE_17, Festigkeitsklasse, Scherfuge, Schraube, Schraubengroesse, klemmhinweis,
)
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss, Lochreihe
from opencivil.verbindungen.zeichnung import Sicht


# ===========================================================================
# Die Wahlen
# ===========================================================================


class Winkelzahl(Wahl):
    """Wie viele Winkel den Träger halten."""

    EINER = ("einer", "1", T("Auf einer Seite des Stegs: jede Schraube im Steg schert einmal ab"))
    ZWEI = ("zwei", "2", T("Beidseits des Stegs: jede Schraube im Steg schert zweimal ab"))

    @property
    def anzahl(self) -> int:
        return 1 if self is Winkelzahl.EINER else 2


class Stegschenkel(Wahl):
    """Welcher Schenkel eines ungleichschenkligen Winkels am Träger liegt."""

    LANG = ("lang", beschriftung(T("Der längere")), T("Der längere Schenkel liegt am Trägersteg"))
    KURZ = ("kurz", beschriftung(T("Der kürzere")), T("Der kürzere Schenkel liegt am Trägersteg"))


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _reihen() -> List[Feld]:
    return [Feld("reihen", "n_1", EINHEITSLOS, T("Schrauben übereinander, in jedem Schenkel"), 0,
                 beschriftung=T("Schrauben übereinander"), schritt=1)]


def _abstaende(groesse: Schraubengroesse, abstaende: Abstandswahl) -> List[Feld]:
    regel, fest = groesse.regel, abstaende is Abstandswahl.REGEL

    def feld(kurz: str, zahl: float, beschreibung: str, kurz_gesagt: str) -> Feld:
        return Feld(kurz, kurz, MM, beschreibung, 0, TABELLE_17, beschriftung=kurz_gesagt,
                    schritt=5, bis=zahl if fest else None, fest=fest)

    return [feld("p_1", regel.p, T("Abstand der Schrauben übereinander"), T("Übereinander")),
            feld("e_1", regel.e_1, T("Randabstand im Winkel oben und unten"),
                 T("Rand oben, unten"))]


def _winkel(lage: Blechlage) -> List[Feld]:
    felder = [
        Feld("w_1", "w_1", MM, T("Vom Rücken des Winkels zu den Schrauben im Trägersteg"), 0,
             beschriftung=T("Am Trägersteg"), schritt=5,
             hinweis=T("Kürzer heisst weniger Moment in den Schrauben; neben der Ausrundung muss "
                       "die Mutter Platz haben")),
        Feld("w_2", "w_2", MM,
             T("Vom Rücken des Winkels zu den Schrauben am tragenden Bauteil"), 0,
             beschriftung=T("Am tragenden Bauteil"), schritt=5),
        Feld("g", "g", MM, T("Spalt zwischen dem Träger und dem tragenden Bauteil"), 0,
             beschriftung=T("Spalt", zusammenhang="fahnenblech"), schritt=1)]
    if lage is Blechlage.EIGENE:
        felder.append(Feld("a_o", "a_o", MM, T("Von der Oberkante des Trägers zum Winkel"), 0,
                           beschriftung=T("Ab Oberkante"), schritt=5))
    return felder


#: Die Zahlen der Schrauben, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN_SCHRAUBEN = (
    Gruppe(T("Schraubenreihe"), _reihen),
    Gruppe(T("Abstände der Schrauben"), _abstaende, nach=("groesse", "abstaende")),
)

#: Die Zahlen der Winkel.
VORGABEN_WINKEL = (Gruppe(T("Winkel", zusammenhang="stahlprofil"), _winkel, nach=("lage",)),)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """Die Masse des Anschlusses in m -- die Profile in mm, wie die Tabellen sie geben."""

    anschluss: Auflage
    ende: Traegerende
    tragend: Profil
    winkel: Winkelprofil
    lang: bool
    """Ob der längere Schenkel am Trägersteg liegt."""

    anzahl: int
    schraube: Schraube
    bild: Schraubenbild
    """Die Spalte in einem Schenkel, in beiden dieselbe."""

    e_1: float
    w_1: float
    w_2: float
    g: float
    a_o: Optional[float]
    """Von der Oberkante des Trägers zu den Winkeln -- ``None``: in der Mitte."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Winkelanschluss.WAHLEN`) und je Feld seiner Zahl in m."""
        w = SimpleNamespace(**wahlen)
        return cls(
            anschluss=w.anschluss, ende=Traegerende.aus(w.traeger, w.ausklinkung, zahl),
            tragend=w.tragend, winkel=w.winkel, lang=w.schenkel is Stegschenkel.LANG,
            anzahl=w.winkelzahl.anzahl, schraube=Schraube(w.groesse, w.klasse, w.fuge),
            bild=Schraubenbild(round(zahl("reihen")), 1, zahl("p_1"), 0.0),
            **{k: zahl(k) for k in ("e_1", "w_1", "w_2", "g")},
            a_o=zahl("a_o") if w.lage is Blechlage.EIGENE else None)

    @property
    def traeger(self) -> Profil:
        return self.ende.profil

    @property
    def t(self) -> float:
        return self.winkel.t * 1e-3

    @property
    def b_1(self) -> float:
        """Der Schenkel am Trägersteg."""
        return (self.winkel.h if self.lang else self.winkel.b) * 1e-3

    @property
    def b_2(self) -> float:
        """Der Schenkel am tragenden Bauteil."""
        return (self.winkel.b if self.lang else self.winkel.h) * 1e-3

    @property
    def h_W(self) -> float:
        """Wie lang ein Winkel ist, lotrecht."""
        return self.bild.hoehe + 2.0 * self.e_1

    @property
    def e_T(self) -> float:
        """Vom Ende des Trägers zu seinen Schrauben."""
        return self.w_1 - self.g

    @property
    def e_S(self) -> float:
        """Der Randabstand im Schenkel am Trägersteg."""
        return self.b_1 - self.w_1

    @property
    def e_A(self) -> float:
        """Der Randabstand im Schenkel am tragenden Bauteil."""
        return self.b_2 - self.w_2

    @property
    def w(self) -> float:
        """Von Spalte zu Spalte am tragenden Bauteil, über den Trägersteg."""
        return self.ende.t_w + 2.0 * self.w_2

    @property
    def z_2(self) -> float:
        """Der Hebelarm von V zu den Schrauben am tragenden Bauteil -- siehe Dateikopf."""
        return self.w_2 + (self.ende.t_w / 2.0 if self.anzahl == 1 else 0.0)

    @property
    def oben(self) -> float:
        """Von der Oberkante des Trägers zur Oberkante der Winkel."""
        return (self.ende.h - self.h_W) / 2.0 if self.a_o is None else self.a_o

    @property
    def versatz(self) -> float:
        """Wie weit die Mitte der Winkel über der Achse des Trägers liegt."""
        return self.ende.h / 2.0 - self.oben - self.h_W / 2.0

    # -- Ob sie geht --------------------------------------------------------

    def zu_klein(self) -> Dict[str, float]:
        """
        Je Abstand unter seinem kleinsten Wert diesen, m: die Randabstände der
        Tabelle 17, und w_1 und w_2, damit die Mutter neben der Ausrundung liegt.
        """
        m = {k: getattr(self.schraube.groesse.mindest, k) * 1e-3 for k in ("p", "e_1", "e_2")}
        mutter = HALBE_MUTTER * self.schraube.d
        rund = self.t + self.winkel.r_1 * 1e-3 + mutter
        am_tragenden = (self.anschluss.neben_dem_steg(self.tragend, self.schraube.d)
                        - self.ende.t_w / 2.0)
        grenzen = {"p_1": (self.bild.p_1, m["p"]), "e_1": (self.e_1, m["e_1"]),
                   "e_T": (self.e_T, m["e_2"]), "e_S": (self.e_S, m["e_2"]),
                   "e_A": (self.e_A, m["e_2"]), "w_1": (self.w_1, rund),
                   "w_2": (self.w_2, max(rund, am_tragenden))}
        return {kurz: ab for kurz, (ist, ab) in grenzen.items() if ist < ab - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm = 1e3
        saetze = [
            T("Die Muttern haben neben der Ausrundung keinen Platz: {zeichen} muss mindestens "
              "{ab:.0f} mm sein.", zeichen=kurz, ab=math.ceil(ab * mm - 1e-6))
            if kurz in ("w_1", "w_2") else
            T("Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm "
              "({stelle}).", zeichen=kurz, groesse=self.schraube.groesse.value, ab=ab * mm,
              stelle=normstelle(TABELLE_17)) for kurz, ab in self.zu_klein().items()]
        return saetze + self.ende.pruefen(self.oben, self.h_W) + self._am_tragenden()

    def _am_tragenden(self) -> List[str]:
        """Ob die Winkel und der Träger an ihrem Platz am tragenden Bauteil Raum haben."""
        if not self.anschluss.am_steg:
            return self.anschluss.rand(self.tragend, self.w, self.schraube)

        def kein_platz(platz: float, breit: float, _vor: float) -> str:
            return T("Der {traeger} passt mit seinen Winkeln nicht zwischen die Flansche des "
                     "{profil}: dort sind {platz:.0f} mm frei, er braucht {breit:.0f} mm.",
                     traeger=self.traeger.name, profil=self.tragend.name, platz=platz, breit=breit)

        m = {k: v * 1e-3 for k, v in self.tragend.masse.items()}
        frei = m["h"] - 2.0 * (m["t_f"] + m["r"])
        am_traeger = self.anschluss is Auflage.TRAEGERSTEG
        breit = self.h_W if am_traeger else self.ende.t_w + 2.0 * self.b_2
        if breit > frei + TOLERANZ:
            return [kein_platz(frei * 1e3, breit * 1e3, 0.0)]
        return self.ende.am_steg(self.tragend, self.g, am_traeger, kein_platz)

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        einseitig = [T("Das Verdrehen des Winkels, weil er nur auf einer Seite des Stegs "
                       "liegt.")] if self.anzahl == 1 else []
        return (*self.anschluss.nicht_geprueft(), *self.ende.nicht_geprueft(), *einseitig,
                T("Ob die Schrauben der beiden Schenkel und der Schlüssel aneinander "
                  "vorbeikommen."),
                T("Das Knicken der Schenkel unter Druck."),
                T("Kippen des Trägers: die Winkel halten ihn nur, wo sie sitzen."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return winkelanschluss_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return winkelanschluss_bild.raum(self)

    # -- Für die Nachweise --------------------------------------------------

    def bausteine(self) -> Bausteine:
        b, scherlinie = self.bild, self.bild.hoehe + self.e_1

        def schenkel(name: str, index: str, rand: float, anzahl: int) -> Lochblech:
            return Lochblech(name, index, "blech", self.t, rand, self.e_1,
                             risse_am_ende(b, rand, self.h_W, scherlinie), hoehe=self.h_W,
                             anzahl=anzahl)

        am_steg = schenkel(T("Winkel am Trägersteg"), "p", self.e_S, self.anzahl)
        am_tragenden = schenkel(T("Winkel am tragenden Bauteil"), "a", self.e_A, 1)
        # Der Steg trägt den Teil eines Winkels neben dessen Schrauben, über seine Länge.
        risse = (Riss("v", T("Schub durch die Lochreihe"), True,
                      schub=Linie(self.h_W, b.reihen)),) if self.anschluss.am_steg else ()
        auflage = Lochblech(self.anschluss.blech, "s", "tragend",
                            self.anschluss.dicke(self.tragend), None, None, risse)
        return Bausteine(
            gruppen=(
                Schraubengruppe(self.schraube, b,
                                (self.ende.steg(b, self.versatz, self.e_T), am_steg),
                                fugen=self.anzahl, ort=T("in den Schrauben am Trägersteg")),
                Schraubengruppe(self.schraube, b, (am_tragenden, auflage), quer=True,
                                ort=T("in den Schrauben eines Winkels am tragenden Bauteil"))),
            schnitte=(Blechschnitt("blech", self.t, self.h_W, T("im Schenkel am Trägersteg"), "h_W"),
                      Blechschnitt("blech", self.t, self.h_W,
                                   T("im Schenkel am tragenden Bauteil"), "h_W")),
            rest=self.ende.rest(self.g))

    def wirkung(self, k: Verbindungskombination) -> Wirkung:
        """V und N in den Schrauben am Steg, je Winkel V in denen am tragenden Bauteil."""
        V, N, m = k.V.si, k.N.si, self.anzahl
        am_steg = Schnittkraefte(N, V, abs(V) * self.w_1 + abs(N * self.versatz))
        am_tragenden = Schnittkraefte(0.0, V / m, abs(V) / m * self.z_2)
        return Wirkung((am_steg, am_tragenden), Schnittkraefte(N, V, 0.0),
                       (Schnittkraefte(*(x / m for x in am_steg)), am_tragenden))


# ===========================================================================
# Das Bauteil
# ===========================================================================


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "bauteile": {
        "zeilen": [
            [T("Träger"), T("was angeschlossen wird, ein I-Profil")],
            [T("Tragendes Bauteil"), T("die Stütze oder der Hauptträger, ein I-Profil mit eigenem "
                                       "Stahl")],
        ],
    },
    "winkel": {
        "zeilen": [
            [T("Zwei Winkel"), T("üblich: die Schrauben im Trägersteg scheren zweimal ab, und "
                                 "nichts zieht den Träger zur Seite")],
            ["w_1", T("von der Fläche des tragenden Bauteils zu den Schrauben im Trägersteg. V "
                      "mal w_1 ist ihr Moment")],
            ["w_2", T("vom Trägersteg zu den Schrauben am tragenden Bauteil, in jedem Winkel "
                      "gleich")],
            ["g", T("zwischen dem Ende des Trägers und dem tragenden Bauteil; er nimmt "
                    "Toleranzen auf und lässt den Träger sich verdrehen")],
        ],
    },
    "schrauben": {
        "zeilen": [
            [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in beiden "
                            "Schenkeln gleich viele")],
            [T("Gewinde"), T("die Schraube schert durch ihr Gewinde: der kleinere Querschnitt "
                             "zählt")],
            [T("Schaft"), T("die Fuge liegt im glatten Schaft; das muss auf der Baustelle "
                            "stimmen")],
        ],
    },
    "abstaende": {
        "zeilen": [
            [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner als "
                                     "die Mindestabstände: ein zu kleiner steht im Bild rot")],
            ["p_1", T("von Schraube zu Schraube, übereinander")],
            ["e_1", T("von der Schraube zum oberen und unteren Rand des Winkels")],
        ],
    },
    "ausklinkung": hilfe.AUSKLINKUNG,
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Ende des Trägers")],
            ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Normalkraft, Zug ist positiv. Zug biegt die Winkel auf, Druck kann sie "
                    "ausknicken; für beides gibt die Norm keine Formel, und der Nachweis bleibt "
                    "offen")],
        ],
    },
}


class Winkelanschluss(Verbindung):
    """Ein Träger an Winkeln -- ``stoffe`` je Rolle: ``traeger``, ``blech`` (die Winkel), ``tragend``."""

    WAS = T("Winkelanschluss")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_WINKEL, *traegerende.VORGABEN)
    FORM = Form
    AM_KNOTEN = True
    WAHLEN = ("anschluss", "traeger", "tragend", "winkel", "schenkel", "winkelzahl", "groesse",
              "klasse", "fuge", "abstaende", "lage", "ausklinkung")
    NACHWEISE = (pruefungen.Abscheren, pruefungen.Lochleibung, pruefungen.Lochriss,
                 pruefungen.Blechspannung, pruefungen.Stirnkraft, pruefungen.Ausklinkung)
    MASSE = ("reihen", "p_1", "e_1", "w_1", "w_2", "g")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.naht.V),
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.naht.N),
        Kraftspalte(T("M in den Schrauben am Trägersteg [kNm]"), lambda w: w.schrauben[0].M, 2),
        Kraftspalte(T("V je Winkel [kN]"), lambda w: w.schrauben[1].V),
        Kraftspalte(T("M in dessen Schrauben am tragenden Bauteil [kNm]"),
                    lambda w: w.schrauben[1].M, 2),
    )

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    anschluss: Auflage
    traeger: Profil
    tragend: Profil
    winkel: Winkelprofil
    schenkel: Stegschenkel
    winkelzahl: Winkelzahl
    groesse: Schraubengroesse
    klasse: Festigkeitsklasse
    fuge: Scherfuge
    abstaende: Abstandswahl
    lage: Blechlage
    ausklinkung: Ausklinkung

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        b.bausteine = f.bausteine()
        b.wirkungen = {k.kennung: f.wirkung(k) for k in self.kombinationen}
        dicke = max(f.ende.t_w + f.anzahl * f.t, f.t + f.anschluss.dicke(f.tragend))
        b.hinweise = klemmhinweis(f.schraube, dicke)

    def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]:
        """V greift an der Fläche der Stütze an: die Schrauben am Trägersteg tragen das Moment bis dorthin."""
        f: Form = b.form
        if self.anschluss is Auflage.TRAEGERSTEG:
            return None
        mitte, halb, h = f.versatz, f.h_W / 2.0, f.ende.h / 2.0
        reihe = Lochreihe(f.schraube, f.bild, f.anzahl, f.w, mitte + f.bild.hoehe / 2.0,
                          b.bausteine.gruppen[1].bleche[-1],
                          lambda V, N, M: Schnittkraefte(0.0, V / f.anzahl, abs(V) / f.anzahl * f.z_2))
        return Knotenanschluss(self.anschluss.am_steg, min(-h, mitte - halb), max(h, mitte + halb),
                               schrauben=reihe if self.anschluss.am_steg else None)

    def nachweise(self) -> List[pruefungen.Verbindungsnachweis]:
        """Die Normalkraft nur, wo eine Kombination eine hat, den Rest des Trägers nur ausgeklinkt."""
        return gebraucht(super().nachweise(), self)

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Wie lang die Winkel sind, ihre Randabstände und die Hebelarme der Schrauben."""
        f: Form = b.form
        was = {"winkel": f.winkel.name, "traeger": f.traeger.name, "tragend": f.tragend.name,
               "anschluss": f.anschluss.beschriftung, "n": f.bild.reihen, "schraube": f.schraube.name}
        p.text(T("{traeger} an {tragend}, {anschluss}: zwei Winkel {winkel}, je Schenkel {n} "
                 "Schrauben {schraube}, am Trägersteg zweischnittig.", **was) if f.anzahl == 2 else
               T("{traeger} an {tragend}, {anschluss}: ein Winkel {winkel}, je Schenkel {n} "
                 "Schrauben {schraube}, einschnittig.", **was))
        p.formel(w.laenge("h_W", "h_W", f.h_W, stellen=0),
                 r"\left(@n - 1\right) \cdot @p + 2 \cdot @e",
                 {"n": e["reihen"], "p": e["p_1"], "e": e["e_1"]}, titel=T("Länge der Winkel"),
                 name="Länge eines Anschlusswinkels")
        p.formel(w.laenge("e_T", "e_T", f.e_T, stellen=0), r"@w - @g",
                 {"w": e["w_1"], "g": e["g"]},
                 titel=T("Randabstand im Trägersteg, bis zu seinem Ende"),
                 name="Randabstand im Steg vor einem Winkel")
        for kurz, zeichen, breite, abstand, rand, titel in (
                ("e_S", "b_1", f.b_1, "w_1", f.e_S, T("Randabstand im Schenkel am Trägersteg")),
                ("e_A", "b_2", f.b_2, "w_2", f.e_A,
                 T("Randabstand im Schenkel am tragenden Bauteil"))):
            p.formel(w.laenge(kurz, kurz, rand, stellen=0), r"@b - @w",
                     {"b": w.laenge(zeichen, zeichen, breite, stellen=0), "w": e[abstand]},
                     titel=titel, name="Randabstand im Schenkel eines Winkels")
        if f.anzahl == 1:
            p.formel(w.laenge("z_2", "z_2", f.z_2), r"@w + \frac{@t}{2}",
                     {"w": e["w_2"], "t": w.laenge("t_w", "t_w", f.ende.t_w)},
                     titel=T("Von der Mitte des Trägerstegs zu den Schrauben am tragenden Bauteil"),
                     name="Hebelarm an einem einzelnen Winkel")
        p.annahme(T("Die Schenkel am tragenden Bauteil biegen sich, wenn sich der Träger verdreht: "
                    "das Gelenk liegt an ihnen. Die Schrauben am Trägersteg tragen dazu das Moment "
                    "V · w_1."))
        p.annahme({
            1: T("Der Winkel trägt V aus der Mitte des Trägerstegs. Seine Schrauben am tragenden "
                 "Bauteil bekommen dazu das Moment V · z_2 in der Ebene des Schenkels."),
            2: T("Jeder Winkel trägt V/2. Seine Schrauben am tragenden Bauteil bekommen dazu das "
                 "Moment V/2 · w_2 in der Ebene des Schenkels und tragen es allein."),
        }[f.anzahl])
        f.ende.schreiben(p)
        if abs(f.versatz) > TOLERANZ:
            p.text(T("Die Winkel sitzen {versatz:.0f} mm neben der Achse des Trägers: eine "
                     "Normalkraft bringt dazu das Moment N · {versatz:.0f} mm in die Schrauben am "
                     "Trägersteg.", versatz=abs(f.versatz) * 1e3))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        werte = am_meisten(self, b, lambda w: w.schrauben[0])
        am_tragenden = am_meisten(self, b, lambda w: w.schrauben[1])
        if not werte:
            return []
        return [T("Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in "
                  "allen zusammen.", **werte),
                T("Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in "
                  "den Schrauben eines Winkels.", **am_tragenden)]
