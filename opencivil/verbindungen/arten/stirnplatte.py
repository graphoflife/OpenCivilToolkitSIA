"""
opencivil/verbindungen/arten/stirnplatte.py -- ein Träger mit einer kurzen Stirnplatte.

VERANTWORTUNG:
Eine Platte, quer am Ende des Trägers nur an seinen Steg geschweisst und mit
zwei Spalten Schrauben an eine Stütze oder einen Hauptträger geschraubt. Der
Anschluss trägt Querkraft, kein Moment: die Platte lässt die Flansche frei.

WIE V HINÜBERGEHT:
Aus dem Steg über zwei Kehlnähte in die Platte, dort nach beiden Seiten zu
den Schrauben, und gleichmässig auf alle Schrauben, weil V in der Ebene der
Fuge liegt. Jede Hälfte der Platte trägt V/2 wie ein kurzer Kragarm vom Steg
bis zu ihrer Spalte.

NORMALKRAFT:
Druck geht durch Kontakt in das tragende Bauteil. Zug biegt die Platte, und
die Schrauben bekommen Hebelkräfte; an einem Steg biegt auch Druck ihn quer.
Das bleibt offen, weil die SIA 263 dafür keine Formel gibt.

DIE FORM:
x ab der Fläche des tragenden Bauteils zum Träger hin, z ab der Achse des
Trägers nach oben, y quer zum Steg.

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
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import hilfe, nachweise as pruefungen
from opencivil.verbindungen.arten import stirnplatte_bild, traegerende
from opencivil.verbindungen.arten.auflage import HALBE_MUTTER, Auflage, gebraucht
from opencivil.verbindungen.arten.fahnenblech import Abstandswahl, Blechlage
from opencivil.verbindungen.arten.traegerende import TOLERANZ, Ausklinkung, Traegerende
from opencivil.verbindungen.bausteine import (
    Bausteine, Blechschnitt, Linie, Lochblech, Nahtpaar, Riss, Schraubengruppe, Wirkung,
)
from opencivil.verbindungen.bauteil import (
    Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination,
)
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.mittel.schraube import (
    TABELLE_17, Festigkeitsklasse, Scherfuge, Schraube, Schraubengroesse,
)
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss, Lochreihe
from opencivil.verbindungen.zeichnung import Sicht

#: Das halbe Eckmass einer Mutter, als Teil des Schraubendurchmessers.
#: Bis zu welcher Dicke, bezogen auf den Schraubendurchmesser, sich die Platte gut verbiegt.
WEICH_BIS = 0.5


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _reihen() -> List[Feld]:
    return [Feld("reihen", "n_1", EINHEITSLOS, T("Schrauben übereinander, je Seite des Stegs"), 0,
                 beschriftung=T("Schrauben übereinander"), schritt=1)]


def _abstaende(groesse: Schraubengroesse, abstaende: Abstandswahl) -> List[Feld]:
    regel, fest = groesse.regel, abstaende is Abstandswahl.REGEL

    def feld(kurz: str, zahl: float, beschreibung: str, kurz_gesagt: str) -> Feld:
        return Feld(kurz, kurz, MM, beschreibung, 0, TABELLE_17, beschriftung=kurz_gesagt,
                    schritt=5, bis=zahl if fest else None, fest=fest)

    return [Feld("w", "w", MM, T("Abstand der beiden Spalten, quer zum Steg"), 0,
                 beschriftung=T("Über den Steg"), schritt=5,
                 hinweis=T("So weit, dass Schraube und Schlüssel neben Steg, Naht und Ausrundung "
                           "Platz haben")),
            feld("p_1", regel.p, T("Abstand der Schrauben übereinander"), T("Übereinander")),
            feld("e_1", regel.e_1, T("Randabstand in der Platte oben und unten"),
                 T("Rand oben, unten")),
            feld("e_2", regel.e_1, T("Randabstand in der Platte zur Seite"), T("Rand seitlich"))]


def _platte(lage: Blechlage) -> List[Feld]:
    felder = [
        Feld("t", "t", MM, T("Dicke der Stirnplatte"), 0, beschriftung=T("Dicke der Platte"),
             schritt=1, hinweis=T("Dünn genug, dass sie sich biegt und der Träger sich verdrehen "
                                  "kann: 8 bis 12 mm sind üblich")),
        Feld("a", "a", MM, T("Dicke der Kehlnaht, auf jeder Seite des Stegs"), 0,
             beschriftung=T("Kehlnaht"), schritt=1,
             hinweis=T("Beidseits des Stegs, über die ganze Höhe der Platte"))]
    if lage is Blechlage.EIGENE:
        felder.append(Feld("a_o", "a_o", MM, T("Von der Oberkante des Trägers zur Platte"), 0,
                           beschriftung=T("Ab Oberkante"), schritt=5))
    return [*felder,
            Feld("f_uE", "f_{uE}", N_PRO_MM2, T("Zugfestigkeit des Schweissguts"), 0,
                 "SIA 263:2013, 6.3.2.2", beschriftung=T("Schweissgut"), schritt=10,
                 hinweis=T("In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl"))]


#: Die Zahlen der Schrauben, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN_SCHRAUBEN = (
    Gruppe(T("Schraubenbild"), _reihen),
    Gruppe(T("Abstände der Schrauben"), _abstaende, nach=("groesse", "abstaende")),
)

#: Die Zahlen der Platte.
VORGABEN_PLATTE = (Gruppe(T("Platte und Naht"), _platte, nach=("lage",)),)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """Die Masse des Anschlusses in m -- die Profile in mm, wie die Tabelle sie gibt."""

    anschluss: Auflage
    ende: Traegerende
    tragend: Profil
    schraube: Schraube
    bild: Schraubenbild
    """Zwei Spalten, um ``w`` auseinander."""

    e_1: float
    e_2: float
    t: float
    a: float
    a_o: Optional[float]
    """Von der Oberkante des Trägers zur Platte -- ``None``: in der Mitte."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Stirnplatte.WAHLEN`) und je Feld seiner Zahl in m."""
        w = SimpleNamespace(**wahlen)
        return cls(
            anschluss=w.anschluss, ende=Traegerende.aus(w.traeger, w.ausklinkung, zahl),
            tragend=w.tragend,
            schraube=Schraube(w.groesse, w.klasse, w.fuge),
            bild=Schraubenbild(round(zahl("reihen")), 2, zahl("p_1"), zahl("w")),
            **{k: zahl(k) for k in ("e_1", "e_2", "t", "a")},
            a_o=zahl("a_o") if w.lage is Blechlage.EIGENE else None)

    @property
    def w(self) -> float:
        return self.bild.p_2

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
        """Die Höhe der Platte."""
        return self.bild.hoehe + 2.0 * self.e_1

    @property
    def b_p(self) -> float:
        """Die Breite der Platte."""
        return self.w + 2.0 * self.e_2

    @property
    def oben(self) -> float:
        """Von der Oberkante des Trägers zur Oberkante der Platte."""
        return (self.h - self.h_p) / 2.0 if self.a_o is None else self.a_o

    @property
    def versatz(self) -> float:
        """Wie weit die Mitte der Platte über der Achse des Trägers liegt."""
        return self.h / 2.0 - self.oben - self.h_p / 2.0

    @property
    def b_a(self) -> float:
        """Vom Steg zu einer Spalte: so weit kragt eine Hälfte der Platte aus."""
        return (self.w - self.t_w) / 2.0

    @property
    def t_an(self) -> float:
        """Die Dicke, an die geschraubt wird: Flansch oder Steg des tragenden Bauteils."""
        return self.anschluss.dicke(self.tragend)

    # -- Ob sie geht --------------------------------------------------------

    def w_mindestens(self) -> float:
        """
        Wie weit die Spalten auseinander stehen müssen, damit die Mutter
        neben Steg und Naht des Trägers liegt -- am Flansch einer Stütze auch
        neben deren Steg und Ausrundung.
        """
        am_traeger = self.t_w / 2.0 + self.a * 2.0 ** 0.5 + HALBE_MUTTER * self.schraube.d
        return 2.0 * max(am_traeger, self.anschluss.neben_dem_steg(self.tragend, self.schraube.d))

    def zu_klein(self) -> Dict[str, float]:
        """Je Abstand unter seinem Mindestwert (Tabelle 17) diesen Mindestwert, m."""
        m = self.schraube.groesse.mindest
        grenzen = {"p_1": (self.bild.p_1, m.p), "e_1": (self.e_1, m.e_1), "e_2": (self.e_2, m.e_2)}
        return {kurz: ab * 1e-3 for kurz, (ist, ab) in grenzen.items()
                if ist < ab * 1e-3 - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm = 1e3
        saetze = [T("Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm "
                    "({stelle}).", zeichen=kurz, groesse=self.schraube.groesse.value, ab=ab * mm,
                    stelle=normstelle(TABELLE_17)) for kurz, ab in self.zu_klein().items()]
        if self.w < self.w_mindestens() - TOLERANZ:
            saetze.append(T("Die Muttern haben neben dem Steg keinen Platz: w muss mindestens "
                            "{ab:.0f} mm sein.", ab=self.w_mindestens() * mm))
        saetze += self.ende.pruefen(self.oben, self.h_p)
        return saetze + self._am_tragenden()

    def _am_tragenden(self) -> List[str]:
        """Ob die Platte und der Träger an ihrem Platz am tragenden Bauteil Raum haben."""
        mm = 1e3
        m = {k: v * 1e-3 for k, v in self.tragend.masse.items()}
        if not self.anschluss.am_steg:
            return self.anschluss.rand(self.tragend, self.w, self.schraube)

        def kein_platz(platz: float, breit: float, _vor: float) -> str:
            return T("Der {traeger} passt mit seiner Platte nicht zwischen die Flansche des "
                     "{profil}: dort sind {platz:.0f} mm frei, er braucht {breit:.0f} mm.",
                     traeger=self.traeger.name, profil=self.tragend.name, platz=platz, breit=breit)

        am_traeger = self.anschluss is Auflage.TRAEGERSTEG
        frei = m["h"] - 2.0 * (m["t_f"] + m["r"])
        if not am_traeger and self.b_p > frei + TOLERANZ:
            return [kein_platz(frei * mm, self.b_p * mm, 0.0)]
        return self.ende.am_steg(self.tragend, self.t, am_traeger, kein_platz)

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (*self.anschluss.nicht_geprueft(), *self.ende.nicht_geprueft(),
                T("Kippen des Trägers: die Platte hält ihn nur, wo sie sitzt."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Blick auf die Platte."""
        return stirnplatte_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return stirnplatte_bild.raum(self)

    # -- Für die Nachweise --------------------------------------------------

    def bausteine(self) -> Bausteine:
        b = self.bild
        platte = Lochblech(
            T("Stirnplatte"), "p", "blech", self.t, self.e_2, self.e_1,
            (Riss("v", T("Schub durch beide Lochreihen"), True,
                  schub=Linie(2.0 * self.h_p, 2.0 * b.reihen)),
             Riss("b", T("beidseits reisst ein Block aus, unter V"), True,
                  zug=Linie(2.0 * self.e_2, 1.0), schub=Linie(2.0 * (b.hoehe + self.e_1), 0.0))))
        # Der Steg trägt V über die Höhe der Platte beidseits zu seinen Flanschen hin.
        risse = (Riss("v", T("Schub durch beide Lochreihen"), True,
                      schub=Linie(2.0 * self.h_p, 2.0 * b.reihen)),)
        auflage = Lochblech(self.anschluss.blech, "s", "tragend", self.t_an, None, None,
                            risse if self.anschluss.am_steg else ())
        return Bausteine(
            gruppen=(Schraubengruppe(self.schraube, b, (platte, auflage)),),
            schnitte=(Blechschnitt("blech", self.t, self.h_p, T("in der Platte neben dem Steg")),
                      Blechschnitt("traeger", self.t_w, self.h_p,
                                   T("im Steg des Trägers neben der Naht"), knickt=False)),
            naht=Nahtpaar(self.a, self.h_p, ("blech", "traeger")),
            rest=self.ende.rest(self.t))

    def wirkung(self, k: Verbindungskombination) -> Wirkung:
        """V in den Schrauben, an der Naht und in Platte und Steg, N nur im Steg und an der Naht."""
        V, N = k.V.si, k.N.si
        naht = Schnittkraefte(N, V, abs(N * self.versatz))
        halb = Schnittkraefte(0.0, V / 2.0, abs(V) / 2.0 * self.b_a)
        return Wirkung((Schnittkraefte(0.0, V, 0.0),), naht, (halb, naht))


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
            [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge, beidseits des "
                            "Stegs gleich viele")],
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
            ["w", T("von Spalte zu Spalte, über den Steg. Die Muttern brauchen Platz neben Steg "
                    "und Naht, am Flansch einer Stütze auch neben deren Ausrundung")],
            ["p_1", T("von Schraube zu Schraube, übereinander")],
            ["e_1, e_2", T("von der Schraube zum Rand der Platte: oben und unten, und zur "
                           "Seite")],
        ],
    },
    "blech": {
        "zeilen": [
            [T("Höhe"), T("die Platte ist so hoch, wie die Schrauben mit ihren Randabständen es "
                          "brauchen, und lässt die Flansche frei")],
            [T("Dicke"), T("dünn ist gut: die Platte biegt sich, und der Träger kann sich "
                           "verdrehen")],
            ["a", T("die Dicke der Naht, nicht ihre Schenkellänge; sie liegt auf beiden Seiten "
                    "des Stegs")],
        ],
    },
    "ausklinkung": hilfe.AUSKLINKUNG,
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Ende des Trägers")],
            ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Normalkraft, Zug ist positiv. Druck geht durch Kontakt; Zug biegt die "
                    "Platte, und dafür gibt die Norm keine Formel: der Nachweis bleibt offen")],
        ],
    },
}


class Stirnplatte(Verbindung):
    """Ein Träger mit kurzer Stirnplatte -- ``stoffe`` je Rolle: ``traeger``, ``blech``, ``tragend``."""

    WAS = T("Kurze Stirnplatte")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_PLATTE, *traegerende.VORGABEN)
    FORM = Form
    AM_KNOTEN = True
    WAHLEN = ("anschluss", "traeger", "tragend", "groesse", "klasse", "fuge", "abstaende", "lage",
              "ausklinkung")
    NACHWEISE = (pruefungen.Abscheren, pruefungen.Lochleibung, pruefungen.Lochriss,
                 pruefungen.Blechspannung, pruefungen.Kehlnaht, pruefungen.Stirnkraft,
                 pruefungen.Ausklinkung)
    MASSE = ("t", "a", "w", "p_1", "e_1", "e_2")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.naht.V),
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.naht.N),
        Kraftspalte(T("M in der Platte [kNm]"), lambda w: w.schnitte[0].M, 2),
    )

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    anschluss: Auflage
    traeger: Profil
    tragend: Profil
    groesse: Schraubengroesse
    klasse: Festigkeitsklasse
    fuge: Scherfuge
    abstaende: Abstandswahl
    lage: Blechlage
    ausklinkung: Ausklinkung

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.bausteine = b.form.bausteine()
        b.wirkungen = {k.kennung: b.form.wirkung(k) for k in self.kombinationen}
        b.hinweise = hinweise(b.form, e)

    def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]:
        """V greift an der Platte an, wo das Gelenk liegt."""
        f: Form = b.form
        if self.anschluss is Auflage.TRAEGERSTEG:
            return None
        mitte, halb = f.versatz, f.h_p / 2.0
        reihe = Lochreihe(f.schraube, f.bild, 1, f.w, mitte + f.bild.hoehe / 2.0, b.bausteine.gruppen[0].bleche[-1],
                          lambda V, N, M: Schnittkraefte(0.0, V, 0.0))
        return Knotenanschluss(self.anschluss.am_steg, min(-f.h / 2.0, mitte - halb), max(f.h / 2.0, mitte + halb),
                               hebel=f.t, schrauben=reihe if self.anschluss.am_steg else None)

    def nachweise(self) -> List[pruefungen.Verbindungsnachweis]:
        """
        Die Normalkraft nur, wo eine Kombination sie so hat, dass sie etwas
        biegt, den Rest des Trägers nur, wo er ausgeklinkt ist.
        """
        return gebraucht(super().nachweise(), self)

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Höhe und Breite der Platte und wie weit sie neben dem Steg auskragt."""
        f: Form = b.form
        p.text(T("{traeger} an {tragend}, {anschluss}: eine kurze Stirnplatte mit 2 × {n} Schrauben "
                 "{schraube}, einschnittig.", traeger=f.traeger.name, tragend=f.tragend.name,
                 anschluss=f.anschluss.beschriftung, n=f.bild.reihen, schraube=f.schraube.name))
        p.formel(w.laenge("h_p", "h_p", f.h_p, stellen=0),
                 r"\left(@n - 1\right) \cdot @p + 2 \cdot @e",
                 {"n": e["reihen"], "p": e["p_1"], "e": e["e_1"]}, titel=T("Höhe der Platte"),
                 name="Höhe einer Stirnplatte")
        p.formel(w.laenge("b_p", "b_p", f.b_p, stellen=0), r"@w + 2 \cdot @e",
                 {"w": e["w"], "e": e["e_2"]}, titel=T("Breite der Platte"),
                 name="Breite einer Stirnplatte")
        p.formel(w.laenge("b_a", "b_a", f.b_a), r"\frac{@w - @t}{2}",
                 {"w": e["w"], "t": w.laenge("t_w", "t_w", f.t_w)},
                 titel=T("Vom Steg zu den Schrauben einer Seite"),
                 name="Hebelarm in der Stirnplatte")
        p.annahme(T("Die Platte ist nur am Steg geschweisst und biegt sich, wenn sich der Träger "
                    "verdreht: das Gelenk liegt an ihr. V verteilt sich gleichmässig auf alle "
                    "Schrauben."))
        p.annahme(T("Jede Hälfte der Platte trägt V/2 vom Steg zu ihren Schrauben, mit dem Moment "
                    "V/2 · b_a in ihrer Ebene."))
        if any(k.N.si < -pruefungen.NICHTS for k in self.kombinationen):
            p.annahme(T("Druck geht durch Kontakt vom Steg über die Platte in das tragende "
                        "Bauteil."))
        f.ende.schreiben(p)
        if abs(f.versatz) > TOLERANZ:
            p.text(T("Die Platte sitzt {versatz:.0f} mm neben der Achse des Trägers: eine "
                     "Normalkraft bringt dazu das Moment N · {versatz:.0f} mm in Steg und Naht.",
                     versatz=abs(f.versatz) * 1e3))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        saetze = [T("Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.",
                    b=zahlformel("b_p", b.form.b_p, MM, 0), a=zahlformel("b_a", b.form.b_a, MM, 0))]
        werte = am_meisten(self, b, lambda w: w.schrauben[0])
        if werte:
            saetze.append(T("Am meisten bekommt eine Schraube in «{name}»: {F}.", **werte))
        return saetze


def hinweise(f: Form, e: Eingaben) -> List[str]:
    """Was auffällt, ohne ein Nachweis zu sein: ob der Anschluss weich ist, und die Naht."""
    saetze = []
    if f.t > WEICH_BIS * f.schraube.d + TOLERANZ:
        saetze.append(T("Die Platte ist dicker als der halbe Durchmesser der Schrauben: sie biegt "
                        "sich wenig, und der Anschluss spannt den Träger etwas ein. Bis {bis:.0f} mm "
                        "bleibt er weich.", bis=WEICH_BIS * f.schraube.d * 1e3))
    voll = kehlnaht.voll_ab(f.t_w, e.g("f_y_traeger").si, e.g("gamma_M1_traeger").si,
                            e.g("f_uE").si, e.g("gamma_M2_blech").si)
    if f.a < voll - 1e-6:
        saetze.append(T("Die Naht ist schwächer als der Steg: erst ab a = {voll:.1f} mm fliesst der "
                        "Steg vor ihr. Verdreht sich der Träger stark, reisst sie zuerst.",
                        voll=voll * 1e3))
    return saetze + kehlnaht.hinweise(f.a, f.t, f.t_w)
