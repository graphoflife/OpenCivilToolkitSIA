"""
opencivil/verbindungen/arten/fahnenblech.py -- ein Träger an einem Fahnenblech.

VERANTWORTUNG:
Ein Blech, stehend an eine Stütze oder einen Hauptträger geschweisst; der
Steg des Trägers ist daran geschraubt, einschnittig. Der Anschluss trägt
Querkraft und eine Normalkraft, kein Moment.

DAS GELENK (Benutzer, 2026-12-22):
Die Norm verlangt, den Abstand z zwischen Naht und Schrauben zu erfassen
(SIA 263:2013, 6.6.3.1), sagt aber nicht, wo das Gelenk liegt. An der Naht:
die Schrauben tragen V · z. In den Schrauben: Blech und Naht tragen es.
«Beides» rechnet je mit dem ungünstigen Fall und ist die Vorgabe.

DIE FORM:
x ab der Fläche, an der das Blech angeschweisst ist, zum Träger hin; z ab der
Achse des Trägers nach oben. In x folgen der Spalt g, der Abstand e_T zur
ersten Lochreihe, p_2 zur zweiten und e_2 bis zum Ende des Blechs.

DER RISS IM STEG DES TRÄGERS:
Hat der Träger seine Flansche, reisst der Steg unter V nicht nach unten aus.
Der Block geht von der untersten Schraube bis zum oberen Flansch oder, ist
der Träger ausgeklinkt, bis zu dieser Kante (:mod:`.traegerende`; SIA
263:2013, Figuren 29 und 30).

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM, N_PRO_MM2
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import hilfe, nachweise as pruefungen
from opencivil.verbindungen.arten import fahnenblech_bild, traegerende
from opencivil.verbindungen.arten.traegerende import TOLERANZ, Ausklinkung, Traegerende
from opencivil.verbindungen.bausteine import (
    Bausteine, Blechschnitt, Lochblech, Nahtpaar, Schraubengruppe, Steg, Wirkung, am_gelenk,
    risse_am_ende,
)
from opencivil.verbindungen.bauteil import (
    Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination,
)
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.mittel.schraube import (
    TABELLE_17, Festigkeitsklasse, Scherfuge, Schraube, Schraubengroesse, beta_lang,
    lochleibung,
)
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss
from opencivil.verbindungen.zeichnung import Sicht

REFERENZ_HEBEL = "SIA 263:2013, 6.6.3.1"



# ===========================================================================
# Die Wahlen
# ===========================================================================


class Anschluss(Wahl):
    """Woran das Fahnenblech geschweisst ist."""

    STUETZENFLANSCH = ("stuetzenflansch", beschriftung(T("Flansch der Stütze")),
                       T("Das Blech steht auf dem Flansch, in der Ebene des Stegs"))
    STUETZENSTEG = ("stuetzensteg", beschriftung(T("Steg der Stütze")),
                    T("Das Blech steht auf dem Steg, zwischen den Flanschen der Stütze"))
    TRAEGERSTEG = ("traegersteg", beschriftung(T("Steg eines Hauptträgers")),
                   T("Das Blech steht auf dem Steg, zwischen den Flanschen des Hauptträgers"))

    @property
    def am_steg(self) -> bool:
        return self is not Anschluss.STUETZENFLANSCH


class Gelenk(Wahl):
    """Wo das Gelenk liegt -- siehe Dateikopf."""

    BEIDES = ("beides", beschriftung(T("Beides")),
              T("Schrauben und Naht je mit ihrem ungünstigen Moment, auf der sicheren Seite"))
    NAHT = ("naht", beschriftung(T("An der Naht")),
            T("Die Schrauben tragen V · z, die Naht nur V"))
    SCHRAUBEN = ("schrauben", beschriftung(T("In den Schrauben")),
                 T("Blech und Naht tragen V · z, die Schrauben nur V"))


class Blechlage(Wahl):
    """Wie hoch das Blech am Träger sitzt."""

    MITTE = ("mitte", beschriftung(T("In der Mitte")), T("Auf halber Höhe des Trägers"))
    EIGENE = ("eigene", beschriftung(T("Eigene Lage")),
              T("Mit dem Abstand von der Oberkante des Trägers"))


class Abstandswahl(Wahl):
    """Woher die Abstände der Schrauben kommen."""

    REGEL = ("regel", beschriftung(T("Regelabstände")),
             T("Nach Tabelle 17 der SIA 263, zu jedem Rand das grössere e_1"))
    EIGENE = ("eigene", beschriftung(T("Eigene Abstände")),
              T("Frei, ab den Mindestabständen der Tabelle 17"))


class Spalten(Wahl):
    """Wie viele Schrauben nebeneinander stehen."""

    EINE = ("eine", "1", T("Eine Lochreihe: das Übliche, der Träger kann sich gut verdrehen"))
    ZWEI = ("zwei", "2", T("Zwei Lochreihen nebeneinander: mehr Schrauben, aber steifer"))

    @property
    def anzahl(self) -> int:
        return 1 if self is Spalten.EINE else 2


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _reihen() -> List[Feld]:
    return [Feld("reihen", "n_1", EINHEITSLOS, T("Schrauben übereinander"), 0,
                 beschriftung=T("Schrauben übereinander"), schritt=1)]


def _abstaende(groesse: Schraubengroesse, abstaende: Abstandswahl, spalten: Spalten) -> List[Feld]:
    regel, fest = groesse.regel, abstaende is Abstandswahl.REGEL

    def feld(kurz: str, zeichen: str, zahl: float, beschreibung: str, kurz_gesagt: str) -> Feld:
        return Feld(kurz, zeichen, MM, beschreibung, 0, TABELLE_17, beschriftung=kurz_gesagt,
                    schritt=5, bis=zahl if fest else None, fest=fest)

    felder = [feld("p_1", "p_1", regel.p, T("Abstand der Schrauben übereinander"),
                   T("Übereinander"))]
    if spalten is Spalten.ZWEI:
        felder.append(feld("p_2", "p_2", regel.p, T("Abstand der Schrauben nebeneinander"),
                           T("Nebeneinander")))
    return [*felder,
            feld("e_1", "e_1", regel.e_1, T("Randabstand im Blech oben und unten"),
                 T("Rand oben, unten")),
            feld("e_2", "e_2", regel.e_1, T("Randabstand im Blech zu seinem Ende"),
                 T("Ende des Blechs")),
            feld("e_T", "e_T", regel.e_1, T("Randabstand im Steg zum Ende des Trägers"),
                 T("Ende des Trägers"))]


def _blech(lage: Blechlage) -> List[Feld]:
    felder = [
        Feld("t", "t", MM, T("Dicke des Fahnenblechs"), 0, beschriftung=T("Blechdicke"), schritt=1),
        Feld("g", "g", MM, T("Spalt zwischen dem Träger und dem tragenden Bauteil"), 0,
             beschriftung=T("Spalt", zusammenhang="fahnenblech"), schritt=5,
             hinweis=T("Lässt den Träger sich verdrehen und gleicht Toleranzen aus")),
        Feld("a", "a", MM, T("Dicke der Kehlnaht, auf jeder Seite des Blechs"), 0,
             beschriftung=T("Kehlnaht"), schritt=1,
             hinweis=T("Beidseits des Blechs, über seine ganze Höhe"))]
    if lage is Blechlage.EIGENE:
        felder.append(Feld("a_o", "a_o", MM, T("Von der Oberkante des Trägers zum Blech"), 0,
                           beschriftung=T("Ab Oberkante"), schritt=5))
    return [*felder,
            Feld("f_uE", "f_{uE}", N_PRO_MM2, T("Zugfestigkeit des Schweissguts"), 0,
                 "SIA 263:2013, 6.3.2.2", beschriftung=T("Schweissgut"), schritt=10,
                 hinweis=T("In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl"))]


#: Die Zahlen der Schrauben, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN_SCHRAUBEN = (
    Gruppe(T("Schraubenbild"), _reihen),
    Gruppe(T("Abstände der Schrauben"), _abstaende, nach=("groesse", "abstaende", "spalten")),
)

#: Die Zahlen des Blechs.
VORGABEN_BLECH = (Gruppe(T("Blech und Naht"), _blech, nach=("lage",)),)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """Die Masse des Anschlusses in m -- die Profile in mm, wie die Tabelle sie gibt."""

    anschluss: Anschluss
    ende: Traegerende
    tragend: Profil
    schraube: Schraube
    bild: Schraubenbild
    e_1: float
    e_2: float
    e_T: float
    t: float
    g: float
    a: float
    a_o: Optional[float]
    """Von der Oberkante des Trägers zum Blech -- ``None``: in der Mitte."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """
        Die Form aus den Wahlen (:attr:`Fahnenblech.WAHLEN`) und je Feld seiner Zahl in
        m, wie es gilt -- aus dem Rechenwerk oder dem Eintrag.
        """
        w = SimpleNamespace(**wahlen)
        return cls(
            anschluss=w.anschluss, ende=Traegerende.aus(w.traeger, w.ausklinkung, zahl),
            tragend=w.tragend,
            schraube=Schraube(w.groesse, w.klasse, w.fuge),
            bild=Schraubenbild(round(zahl("reihen")), w.spalten.anzahl, zahl("p_1"),
                               zahl("p_2") if w.spalten is Spalten.ZWEI else 0.0),
            **{k: zahl(k) for k in ("e_1", "e_2", "e_T", "t", "g", "a")},
            a_o=zahl("a_o") if w.lage is Blechlage.EIGENE else None)

    @property
    def traeger(self) -> Profil:
        return self.ende.profil

    @property
    def h(self) -> float:
        return self.ende.h

    @property
    def t_w(self) -> float:
        return self.ende.t_w

    @property
    def h_p(self) -> float:
        """Die Höhe des Blechs."""
        return self.bild.hoehe + 2.0 * self.e_1

    @property
    def b_p(self) -> float:
        """Wie weit das Blech vorsteht."""
        return self.g + self.e_T + self.bild.breite + self.e_2

    @property
    def z(self) -> float:
        """Der Hebelarm: von der Naht zum Schwerpunkt der Schrauben."""
        return self.g + self.e_T + self.bild.breite / 2.0

    @property
    def oben(self) -> float:
        """Von der Oberkante des Trägers zur Oberkante des Blechs."""
        return (self.h - self.h_p) / 2.0 if self.a_o is None else self.a_o

    @property
    def versatz(self) -> float:
        """Wie weit die Mitte des Blechs über der Achse des Trägers liegt."""
        return self.h / 2.0 - self.oben - self.h_p / 2.0

    @property
    def t_an(self) -> float:
        """Die Dicke, an die geschweisst wird: Flansch oder Steg des tragenden Bauteils."""
        return self.tragend.masse["t_w" if self.anschluss.am_steg else "t_f"] * 1e-3

    # -- Ob sie geht --------------------------------------------------------

    def zu_klein(self) -> Dict[str, float]:
        """Je Abstand unter seinem Mindestwert (Tabelle 17) diesen Mindestwert, m."""
        m = self.schraube.groesse.mindest
        grenzen = {"p_1": (self.bild.p_1, m.p), "e_1": (self.e_1, m.e_1), "e_2": (self.e_2, m.e_2),
                   "e_T": (self.e_T, m.e_2)}
        if self.bild.spalten > 1:
            grenzen["p_2"] = (self.bild.p_2, m.p)
        return {kurz: ab * 1e-3 for kurz, (ist, ab) in grenzen.items()
                if ist < ab * 1e-3 - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm = 1e3
        saetze = [T("Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm "
                    "({stelle}).", zeichen=kurz, groesse=self.schraube.groesse.value, ab=ab * mm,
                    stelle=normstelle(TABELLE_17)) for kurz, ab in self.zu_klein().items()]
        saetze += self.ende.pruefen(self.oben, self.h_p)
        if not self.anschluss.am_steg:
            return saetze
        m = {k: v * 1e-3 for k, v in self.tragend.masse.items()}
        frei = m["h"] - 2.0 * (m["t_f"] + m["r"])
        am_traeger = self.anschluss is Anschluss.TRAEGERSTEG
        if am_traeger and self.h_p > frei + TOLERANZ:
            saetze.append(T("Das Blech ist {h_p:.0f} mm hoch, der Steg des {profil} ist aber nur "
                            "über {platz:.0f} mm gerade.", h_p=self.h_p * mm,
                            profil=self.tragend.name, platz=frei * mm))
        return saetze + self.ende.am_steg(self.tragend, self.g, am_traeger, lambda platz, breit, vor: T(
            "Der {traeger} passt nicht zwischen die Flansche des {profil}: dort sind "
            "{platz:.0f} mm frei, er braucht {breit:.0f} mm. Ein Spalt g ab {vor:.0f} mm "
            "lässt ihn davor enden.", traeger=self.traeger.name, profil=self.tragend.name,
            platz=platz, breit=breit, vor=vor))

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        traegt = (T("Der Hauptträger selbst, auch seine Verdrehung durch den einseitigen "
                    "Anschluss.") if self.anschluss is Anschluss.TRAEGERSTEG
                  else T("Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse."))
        return (traegt, *self.ende.nicht_geprueft(),
                T("Der Versatz zwischen der Mitte des Stegs und der Mitte des Blechs."),
                T("Das Knicken des Blechs unter Druck."),
                T("Kippen des Trägers: das Blech hält ihn nur, wo es sitzt."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return fahnenblech_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return fahnenblech_bild.raum(self)

    # -- Für die Nachweise --------------------------------------------------

    def bausteine(self) -> Bausteine:
        b = self.bild
        fahne = Lochblech(T("Fahnenblech"), "p", "blech", self.t, self.e_2, self.e_1,
                          risse_am_ende(b, self.e_2, self.h_p, b.hoehe + self.e_1),
                          hoehe=self.h_p)
        return Bausteine(
            gruppen=(Schraubengruppe(self.schraube, b, (
                self.ende.steg(b, self.versatz, self.e_T), fahne)),),
            schnitte=(Blechschnitt("blech", self.t, self.h_p),),
            naht=Nahtpaar(self.a, self.h_p, ("blech", "tragend")),
            steg=(Steg("tragend", self.t_an, self.h_p)
                  if self.anschluss.am_steg else None),
            rest=self.ende.rest(self.g))

    def wirkung(self, k: Verbindungskombination, gelenk: Gelenk) -> Wirkung:
        """Was V und N in den Schrauben und an der Naht bewirken, je mit dem Moment des Gelenks."""
        V, N = k.V.si, k.N.si
        aussermittig = abs(N * self.versatz)
        M = abs(V) * self.z
        schrauben = Schnittkraefte(N, V, aussermittig + (0.0 if gelenk is Gelenk.SCHRAUBEN else M))
        naht = Schnittkraefte(N, V, aussermittig + (0.0 if gelenk is Gelenk.NAHT else M))
        return Wirkung((schrauben,), naht, am_gelenk(schrauben, naht))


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
    "schrauben": {
        "zeilen": [
            [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge; die Schrauben gehen "
                            "einschnittig durch Steg und Blech")],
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
            ["e_1, e_2", T("vom Rand des Blechs zur Schraube: oben und unten, und zu seinem "
                           "Ende")],
            ["e_T", T("vom Ende des Trägers zur ersten Schraube")],
            ["p_1, p_2", T("zwischen den Schrauben: übereinander und nebeneinander")],
        ],
    },
    "blech": {
        "zeilen": [
            [T("Höhe"), T("das Blech ist so hoch, wie die Schrauben mit ihren Randabständen es "
                          "brauchen")],
            [T("Gelenk"), T("V greift um den Hebelarm z neben der Naht an. Liegt das Gelenk an der "
                            "Naht, tragen die Schrauben das Moment, liegt es in den Schrauben, "
                            "tragen es Blech und Naht. «Beides» rechnet beide Fälle")],
            ["a", T("die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten des "
                    "Blechs")],
        ],
    },
    "ausklinkung": hilfe.AUSKLINKUNG,
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Ende des Trägers")],
            ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Normalkraft, Zug ist positiv. Unter Druck prüft die App das Knicken des "
                    "Blechs nicht und sagt es")],
        ],
    },
}


class Fahnenblech(Verbindung):
    """Ein Träger an einem Fahnenblech -- ``stoffe`` je Rolle: ``traeger``, ``blech``, ``tragend``."""

    WAS = T("Fahnenblech")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_BLECH, *traegerende.VORGABEN)
    FORM = Form
    AM_KNOTEN = True
    WAHLEN = ("anschluss", "traeger", "tragend", "groesse", "klasse", "fuge", "spalten",
              "abstaende", "lage", "ausklinkung")
    NACHWEISE = pruefungen.NACHWEISE
    MASSE = ("t", "a", "g", "e_T", "p_1", "e_1")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.naht.V),
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.naht.N),
        Kraftspalte(T("M in den Schrauben [kNm]"), lambda w: w.schrauben[0].M, 2),
        Kraftspalte(T("M an der Naht [kNm]"), lambda w: w.naht.M, 2),
    )

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    anschluss: Anschluss
    traeger: Profil
    tragend: Profil
    groesse: Schraubengroesse
    klasse: Festigkeitsklasse
    fuge: Scherfuge
    spalten: Spalten
    abstaende: Abstandswahl
    lage: Blechlage
    ausklinkung: Ausklinkung
    gelenk: Gelenk

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.biegt_den_steg = self.gelenk is Gelenk.SCHRAUBEN
        b.bausteine = b.form.bausteine()
        b.wirkungen = {k.kennung: b.form.wirkung(k, self.gelenk) for k in self.kombinationen}
        b.hinweise = hinweise(b.form, e)

    def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]:
        """V greift dort an, wo das Gelenk am weitesten weg liegen kann."""
        f: Form = b.form
        if self.anschluss is Anschluss.TRAEGERSTEG:
            return None
        mitte, halb = f.versatz, f.h_p / 2.0
        return Knotenanschluss(self.anschluss.am_steg, min(-f.h / 2.0, mitte - halb), max(f.h / 2.0, mitte + halb),
                               hebel=0.0 if self.gelenk is Gelenk.NAHT else f.z, blech=(mitte - halb, mitte + halb),
                               dicke=f.t)

    def nachweise(self) -> List[pruefungen.Verbindungsnachweis]:
        """Den Steg des tragenden Bauteils und den Rest des Trägers nur, wo es sie gibt."""
        weg = [k for k, da in ((pruefungen.Stegschub, self.anschluss.am_steg),
                               (pruefungen.Ausklinkung, self.ausklinkung.schneidet)) if not da]
        return [n for n in super().nachweise() if type(n) not in weg]

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Höhe, Hebelarm und wo das Gelenk liegt."""
        f: Form = b.form
        p.text(T("{traeger} an {tragend}, {anschluss}: ein Fahnenblech mit {n} "
                 "{n:Schraube|Schrauben} {schraube}, einschnittig.", traeger=f.traeger.name,
                 tragend=f.tragend.name, anschluss=f.anschluss.beschriftung, n=f.bild.anzahl,
                 schraube=f.schraube.name))
        h_p = w.laenge("h_p", "h_p", f.h_p, stellen=0)
        p.formel(h_p, r"\left(@n - 1\right) \cdot @p + 2 \cdot @e",
                 {"n": e["reihen"], "p": e["p_1"], "e": e["e_1"]}, titel=T("Höhe des Blechs"),
                 name="Höhe eines Fahnenblechs")
        z = w.laenge("z", "z", f.z, stellen=0)
        zwei = f.bild.spalten > 1
        p.formel(z, r"@g + @e + \frac{@p}{2}" if zwei else r"@g + @e",
                 {"g": e["g"], "e": e["e_T"], **({"p": e["p_2"]} if zwei else {})},
                 titel=T("Hebelarm von der Naht zu den Schrauben"), referenz=REFERENZ_HEBEL,
                 name="Hebelarm am Fahnenblech")
        p.annahme({
            Gelenk.BEIDES: T("Das Gelenk kann an der Naht oder in den Schrauben liegen: beide "
                             "tragen V · z, je für sich."),
            Gelenk.NAHT: T("Das Gelenk liegt an der Naht: die Schrauben tragen V · z."),
            Gelenk.SCHRAUBEN: T("Das Gelenk liegt in den Schrauben: Blech und Naht tragen V · z."),
        }[self.gelenk])
        f.ende.schreiben(p)
        if abs(f.versatz) > TOLERANZ:
            p.text(T("Das Blech sitzt {versatz:.0f} mm neben der Achse des Trägers: eine "
                     "Normalkraft bringt dazu das Moment N · {versatz:.0f} mm in Schrauben und "
                     "Naht.", versatz=abs(f.versatz) * 1e3))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        saetze = [T("Der Hebelarm von der Naht zu den Schrauben ist {z}.", z=zahlformel("z", b.form.z, MM, 0))]
        werte = am_meisten(self, b, lambda w: w.schrauben[0])
        if werte:
            saetze.append(T("Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den "
                            "Schrauben.", **werte))
        return saetze


def hinweise(f: Form, e: Eingaben) -> List[str]:
    """
    Was auffällt, ohne ein Nachweis zu sein: ob sich der Träger verdrehen
    kann, und ob die Naht zu den Blechen passt.
    """
    saetze = []
    s, g_M2 = f.schraube, e.g("gamma_M2_blech").si
    F_v = (s.faktor * s.flaeche * s.klasse.f_ub * 1e6 / g_M2
           * beta_lang(max(f.bild.hoehe, f.bild.breite), s.d))
    # Verdreht sich der Träger, drücken die Schrauben waagrecht auf die Lochwand.
    F_b = min(lochleibung(e=blech.rand_x, p=None, d=s.d, d_0=s.d_0, t=blech.t,
                          f_u=e.g(f"f_u_{blech.stahl}").si, gamma_M2=g_M2)
              for blech in f.bausteine().gruppen[0].bleche)
    if F_b > F_v:
        saetze.append(T("Die Schrauben scheren ab, bevor sich ein Loch weitet: der Anschluss "
                        "kann sich wenig verdrehen. Dünnere Bleche oder stärkere Schrauben "
                        "machen ihn weicher."))
    voll = kehlnaht.voll_ab(f.t, e.g("f_y_blech").si, e.g("gamma_M1_blech").si, e.g("f_uE").si,
                            g_M2)
    if f.a < voll - 1e-6:
        saetze.append(T("Die Naht ist schwächer als das Blech: erst ab a = {voll:.1f} mm fliesst "
                        "das Blech vor ihr. Verdreht sich der Träger stark, reisst sie zuerst.",
                        voll=voll * 1e3))
    return saetze + kehlnaht.hinweise(f.a, f.t, f.t_an)
