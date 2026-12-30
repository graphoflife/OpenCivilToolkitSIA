"""
opencivil/verbindungen/arten/rahmenknoten.py -- ein Träger, biegesteif an den Flansch einer Stütze geschweisst.

VERANTWORTUNG:
Beide Flansche und der Steg des Trägers sind stumpf an den Flansch einer
Stütze geschweisst. Der Anschluss trägt Moment, Querkraft und Normalkraft.
Dazu, wo es sie braucht: Rippen in der Stütze auf der Höhe der Flansche, und
Bleche auf ihrem Steg. Wie sich die Kräfte verteilen, sagt
:mod:`opencivil.verbindungen.knoten`.

DIE KRÄFTE:
N, V und M gelten an der Fläche der Stütze, nicht in ihrer Achse.

DIE STÜTZE:
Sie läuft durch, oder sie endet über dem Träger (Rahmenecke): dort trägt ihr
Steg am oberen Flansch weniger.

DIE FORM:
x ab der Fläche der Stütze zum Träger hin, z ab der Achse des Trägers nach oben.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN, MM, N_PRO_MM2, kleinstes
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlbau import klasse, schub
from opencivil.stahlprofile.lage import Profillage
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import nachweise_knoten as pruefungen
from opencivil.verbindungen.arten import rahmenknoten_bild
from opencivil.verbindungen.arten.traegerende import TOLERANZ
from opencivil.verbindungen.bausteine import Nahtpaar
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.knoten import Flanschnaht, Knoten, Rippe, Stegbleche, Stelle
from opencivil.verbindungen.legende import massgebende
from opencivil.verbindungen.mittel import kehlnaht, krafteinleitung
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss
from opencivil.verbindungen.zeichnung import Sicht

#: Wie schlank ein Stegblech höchstens ist: so beult es unter Schub in keiner Sorte
#: (SIA 263:2013, 5.1.4.2, (42): √(4E/f_y) ist für S460 noch 42.7).
SCHLANK_BIS = 40.0

#: Ab welcher Ausnützung von Schubfeld und Steg zugleich ein Hinweis steht (nach Vorgabe).
BEIDES_AB = 0.5


class Stuetzenende(Wahl):
    """Ob die Stütze über dem Träger weitergeht."""

    DURCH = ("durch", beschriftung(T("Stütze läuft durch")),
             T("Die Stütze geht über und unter dem Träger weiter"))
    ENDET = ("endet", beschriftung(T("Stütze endet")),
             T("Eine Rahmenecke: die Stütze hört über dem Träger auf"))


class Nahtart(Wahl):
    """Wie die Flansche des Trägers angeschweisst sind."""

    KEHLNAHT = ("kehlnaht", beschriftung(T("Kehlnähte")),
                T("Aussen und innen am Flansch, je eine Kehlnaht"))
    VOLL = ("voll", beschriftung(T("Durchgeschweisst")),
            T("So stark wie der Flansch selbst: die Naht braucht keinen eigenen Nachweis"))


class Rippenwahl(Wahl):
    """Ob die Stütze auf der Höhe der Trägerflansche Rippen hat."""

    KEINE = ("keine", beschriftung(T("Ohne Rippen")),
             T("Der Steg der Stütze nimmt die Kräfte der Flansche allein"))
    BEIDE = ("beide", beschriftung(T("Mit Rippen")),
             T("Beidseits des Stegs, auf der Höhe beider Flansche des Trägers"))


class Verstaerkung(Wahl):
    """Womit das Schubfeld verstärkt ist."""

    KEINE = ("keine", beschriftung(T("Ohne Stegblech")),
             T("Der Steg der Stütze trägt den Schub allein"))
    EIN_BLECH = ("ein_blech", beschriftung(T("Ein Stegblech")),
                 T("Ein Blech auf einer Seite des Stegs"))
    ZWEI_BLECHE = ("zwei_bleche", beschriftung(T("Zwei Stegbleche")),
                   T("Je ein Blech auf beiden Seiten des Stegs"))

    @property
    def anzahl(self) -> int:
        return {Verstaerkung.KEINE: 0, Verstaerkung.EIN_BLECH: 1, Verstaerkung.ZWEI_BLECHE: 2}[self]


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _naehte(flanschnaht: Nahtart) -> List[Feld]:
    felder = [] if flanschnaht is Nahtart.VOLL else [
        Feld("a_f", "a_f", MM, T("Dicke der Kehlnähte an den Flanschen des Trägers"), 0,
             beschriftung=T("Kehlnaht am Flansch"), schritt=1, hinweis=T("Aussen und innen an jedem Flansch"))]
    return [*felder,
            Feld("a", "a_w", MM, T("Dicke der Kehlnähte am Steg des Trägers"), 0,
                 beschriftung=T("Kehlnaht am Steg"), schritt=1, hinweis=T("Auf beiden Seiten des Stegs")),
            Feld("f_uE", "f_{uE}", N_PRO_MM2, T("Zugfestigkeit des Schweissguts"), 0,
                 "SIA 263:2013, 6.3.2.2", beschriftung=T("Schweissgut"), schritt=10,
                 hinweis=T("In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl"))]


def _stuetze(stuetzenende: Stuetzenende) -> List[Feld]:
    felder = [] if stuetzenende is Stuetzenende.DURCH else [
        Feld("c_o", "c_o", MM, T("Von der Oberkante des Trägers zum Ende der Stütze"), 0,
             beschriftung=T("Überstand oben"), schritt=10)]
    return [*felder,
            Feld("eta_S", r"\eta_S", EINHEITSLOS,
                 T("Längsdruckspannung in der Stütze am Knoten, bezogen auf f_y/γ_M1"), 2,
                 krafteinleitung.REFERENZ_BEIWERTE, beschriftung=T("Druckspannung in der Stütze"), schritt=0.1,
                 hinweis=T("Am Flansch zum Träger hin, aus N und M der Stütze; 1 liegt immer auf der sicheren "
                           "Seite, unter 0.5 ändert sich nichts mehr"))]


def _rippen(rippen: Rippenwahl) -> List[Feld]:
    if rippen is Rippenwahl.KEINE:
        return []
    return [Feld("t_R", "t_R", MM, T("Dicke der Rippen"), 0, beschriftung=T("Dicke"), schritt=1,
                 hinweis=T("Üblich etwa so dick wie der Flansch des Trägers")),
            Feld("b_R", "b_R", MM, T("Breite einer Rippe, ab dem Steg der Stütze"), 0,
                 beschriftung=T("Breite"), schritt=5,
                 hinweis=T("Eine auf jeder Seite des Stegs; ihre Ecken sind bei der Ausrundung ausgespart")),
            Feld("a_R", "a_R", MM, T("Dicke der Kehlnähte an den Rippen"), 0, beschriftung=T("Kehlnaht"),
                 schritt=1, hinweis=T("Auf beiden Seiten jeder Rippe, an den Flanschen und am Steg"))]


def _bleche(verstaerkung: Verstaerkung) -> List[Feld]:
    if verstaerkung is Verstaerkung.KEINE:
        return []
    return [Feld("t_S", "t_S", MM, T("Dicke eines Stegblechs"), 0, beschriftung=T("Dicke"), schritt=1),
            Feld("b_S", "b_S", MM, T("Breite eines Stegblechs, quer zur Stütze"), 0,
                 "SIA 263:2013, 6.6.3.3, Figur 37", beschriftung=T("Breite"), schritt=5,
                 hinweis=T("Zwischen den Ausrundungen der Stütze; hoch geht es bis über beide Flansche des "
                           "Trägers")),
            Feld("a_S", "a_S", MM, T("Dicke der Kehlnaht um ein Stegblech"), 0, beschriftung=T("Kehlnaht"),
                 schritt=1, hinweis=T("Rings um das Blech"))]


#: Die Zahlen des Knotens, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN = (
    Gruppe(T("Nähte am Träger"), _naehte, nach=("flanschnaht",)),
    Gruppe(T("Stütze am Knoten"), _stuetze, nach=("stuetzenende",)),
    Gruppe(T("Rippen", zusammenhang="knoten"), _rippen, nach=("rippen",)),
    Gruppe(T("Stegbleche"), _bleche, nach=("verstaerkung",)),
)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """Die Masse des Knotens in m -- die Profile in mm, wie die Tabelle sie gibt."""

    traeger: Profil
    stuetze: Profil
    a: float
    a_f: Optional[float]
    """Ohne, wo die Flansche durchgeschweisst sind."""

    c_o: Optional[float]
    """Ohne, wo die Stütze durchläuft."""

    eta_S: float
    t_R: float = 0.0
    b_R: float = 0.0
    a_R: float = 0.0
    n_S: int = 0
    t_S: float = 0.0
    b_S: float = 0.0
    a_S: float = 0.0

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Rahmenknoten.WAHLEN`) und je Feld seiner Zahl in m."""
        w = SimpleNamespace(**wahlen)
        weitere = (*(("t_R", "b_R", "a_R") if w.rippen is Rippenwahl.BEIDE else ()),
                   *(("t_S", "b_S", "a_S") if w.verstaerkung.anzahl else ()))
        return cls(w.traeger, w.tragend, zahl("a"),
                   zahl("a_f") if w.flanschnaht is Nahtart.KEHLNAHT else None,
                   zahl("c_o") if w.stuetzenende is Stuetzenende.ENDET else None,
                   zahl("eta_S"), n_S=w.verstaerkung.anzahl, **{k: zahl(k) for k in weitere})

    def am_traeger(self, zeichen: str) -> float:
        """Ein Mass des Trägers, m."""
        return self.traeger.masse[zeichen] * 1e-3

    def an_stuetze(self, zeichen: str) -> float:
        """Eines der Stütze, m."""
        return self.stuetze.masse[zeichen] * 1e-3

    @property
    def z(self) -> float:
        """Zwischen den Achsen der Flansche des Trägers."""
        return self.am_traeger("h") - self.am_traeger("t_f")

    @property
    def mit_rippen(self) -> bool:
        return self.t_R > 0.0

    @property
    def platz_im_steg(self) -> float:
        """Zwischen den Ausrundungen der Stütze."""
        return self.an_stuetze("h") - 2.0 * (self.an_stuetze("t_f") + self.an_stuetze("r"))

    # -- Ob sie geht --------------------------------------------------------

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        saetze, mm, name = [], 1e3, self.stuetze.name
        schenkel = math.sqrt(2.0) * (self.a_f or 0.0)
        if self.c_o is not None and self.c_o < schenkel - TOLERANZ:
            saetze.append(T("Über dem Träger hat die äussere Naht keinen Platz: c_o muss mindestens {ab:.0f} mm "
                            "sein, oder die Flansche sind durchgeschweisst.", ab=math.ceil(schenkel * mm - 1e-6)))
        if self.mit_rippen:
            platz = (self.an_stuetze("b") - self.an_stuetze("t_w")) / 2.0
            if self.b_R > platz + TOLERANZ:
                saetze.append(T("Die Rippen stehen über den Flansch der {profil} hinaus: b_R darf höchstens "
                                "{bis:.0f} mm sein.", profil=name, bis=math.floor(platz * mm + 1e-6)))
            elif self.b_R <= self.an_stuetze("r") + TOLERANZ:
                saetze.append(T("Die Rippen sind schmaler als die Ausrundung der {profil}: b_R muss mehr als "
                                "{ab:.0f} mm sein.", profil=name, ab=self.an_stuetze("r") * mm))
        if self.n_S:
            if self.b_S > self.platz_im_steg + TOLERANZ:
                saetze.append(T("Das Stegblech passt nicht zwischen die Ausrundungen der {profil}: b_S darf "
                                "höchstens {bis:.0f} mm sein.", profil=name,
                                bis=math.floor(self.platz_im_steg * mm + 1e-6)))
            elif self.b_S / self.t_S > SCHLANK_BIS + TOLERANZ:
                saetze.append(T("Das Stegblech ist so dünn, dass es unter Schub beulen kann: t_S muss "
                                "mindestens {ab:.1f} mm sein.", ab=_aufgerundet(self.b_S / SCHLANK_BIS)))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (T("Träger und Stütze selbst, auch das Moment, das die Stütze aus dem Träger bekommt."),
                T("Ein zweiter Träger auf der anderen Seite der Stütze: das Schubfeld bekommt dann beide "
                  "Momente, je nach ihrer Richtung zusammen oder gegeneinander."),
                T("Ob die Flansche von Träger und Stütze seitlich gehalten sind."),
                T("Wie weit sich der Knoten verdreht: ganz starr ist er nur mit Rippen und starkem Schubfeld."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und waagrechter Schnitt."""
        return rahmenknoten_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return rahmenknoten_bild.raum(self)


# ===========================================================================
# Das Bauteil
# ===========================================================================


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "bauteile": {
        "zeilen": [
            [T("Träger"), T("was angeschlossen wird, ein I-Profil")],
            [T("Stütze"), T("ein I-Profil mit eigenem Stahl. Der Träger ist an ihren Flansch geschweisst, "
                            "nicht an ihren Steg")],
        ],
    },
    "naehte": {
        "zeilen": [
            [T("Am Flansch"), T("die Kraft geht nur auf der Breite durch, auf der die Stütze gegenhält: vor "
                                "ihrem Steg und vor den Rippen")],
            [T("Durchgeschweisst"), T("so stark wie der Flansch selbst, aber teurer. In S235 sind es auch zwei "
                                      "Kehlnähte ab etwa der halben Dicke des Flanschs, in festerem Stahl "
                                      "müssen sie dicker sein")],
            [T("Am Steg"), T("diese Naht trägt die Querkraft und den Teil des Moments, der durch den Steg "
                             "geht")],
        ],
    },
    "stuetze": {
        "zeilen": [
            [T("Stütze endet"), T("dort trägt ihr Steg am oberen Flansch weniger: ein Überstand hilft")],
            ["η_S", T("wie stark der Flansch der Stütze am Knoten gedrückt ist, von 0 bis 1. Viel Druck lässt "
                      "ihren Steg früher ausweichen. Mit Rippen spielt die Zahl keine Rolle")],
        ],
    },
    "rippen": {
        "zeilen": [
            [T("Wozu"), T("sie bringen die Kraft der Flansche in den Steg der Stütze. Ohne sie ist oft er "
                          "die Schwachstelle, vor allem bei einer HEA")],
            [T("Masse"), T("üblich etwa so breit wie der Träger und so dick wie sein Flansch")],
            [T("Was sie nicht tun"), T("das Schubfeld verstärken sie nicht")],
        ],
    },
    "schubfeld": {
        "zeilen": [
            [T("Was"), T("der Steg der Stütze zwischen den Flanschen des Trägers. Das ganze Moment geht dort "
                         "als Schub durch, auf nur einer Trägerhöhe")],
            [T("Stegblech"), T("auf den Steg geschweisst, etwas höher als der Träger. Es macht das Schubfeld "
                               "stärker; gegen das Ausweichen des Stegs zählt es hier nicht")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte an der Fläche der Stütze, nicht in ihrer "
                         "Achse")],
            ["V", T("die Querkraft; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Normalkraft im Träger, Zug ist positiv")],
            ["M", T("das Moment, positiv mit Zug unten. In einem Rahmen ist es unter Eigengewicht meist "
                    "negativ")],
        ],
    },
}


class Rahmenknoten(Verbindung):
    """Ein geschweisster Rahmenknoten -- ``stoffe``: ``traeger``, ``tragend`` und, für Rippen und Bleche, ``blech``."""

    WAS = T("Rahmenknoten")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    AM_KNOTEN = True
    WAHLEN = ("traeger", "tragend", "stuetzenende", "flanschnaht", "rippen", "verstaerkung")
    NACHWEISE = pruefungen.NACHWEISE
    MASSE = ("a_f", "a", "t_R", "b_R", "t_S", "b_S")
    NIMMT = ("V", "N", "M")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V),
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.N),
        Kraftspalte(Mathe(r"M_{Ed}\ [\mathrm{kNm}]"), lambda w: w.M),
        Kraftspalte(T("Kraft im Flansch [kN]"), lambda w: w.H),
        Kraftspalte(T("Schub im Schubfeld [kN]"), lambda w: w.V_Kn),
    )

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    traeger: Profil
    tragend: Profil
    stuetzenende: Stuetzenende
    flanschnaht: Nahtart
    rippen: Rippenwahl
    verstaerkung: Verstaerkung

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu der Elastizitätsmodul der Stütze: ihr Steg kann ausweichen."""
        return [*super().bezuege(), Eingabebezug("E_a_tragend", self.stoffe["tragend"].id_von("E_a"))]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        if f.mit_rippen:
            bis = 14.0 * klasse.epsilon(e.g("f_y_blech").si / 1e6)
            if f.b_R / f.t_R > bis + TOLERANZ:
                b.meldungen.append(T("Die Rippen sind so schlank, dass sie örtlich beulen: t_R muss mindestens "
                                     "{ab:.1f} mm sein.", ab=_aufgerundet(f.b_R / bis)))
                return
        k = b.bausteine = self.knoten(f, e)
        b.wirkungen = {c.kennung: k.wirkung(c.N.si, c.V.si, c.M.si) for c in self.kombinationen}
        b.hinweise = self._hinweise(f, k, list(b.wirkungen.values()))

    # -- Die Bausteine ------------------------------------------------------

    def stelle(self, f: Form, e: Eingaben, kurz: str, am_ende: bool, frei: float, vom_ende: float) -> Stelle:
        """
        Ein Flansch des Trägers an der Stütze, die ``frei`` neben ihm noch
        weitergeht und ``vom_ende`` ab seiner Achse aufhört.
        """
        t_A, t_w, t_f = f.am_traeger("t_f"), f.an_stuetze("t_w"), f.an_stuetze("t_f")
        f_S, f_T = e.g("f_yd_tragend").si, e.g("f_yd_traeger").si
        b_w = krafteinleitung.breite(t_A, t_f, frei)
        F_w = b_w * t_w * f_S
        halt = t_w + 2.0 * f.b_R
        b_f = min(krafteinleitung.breite(halt, t_f), f.am_traeger("b"), f.an_stuetze("b"))
        gemeinsam = dict(t_w=t_w, E=e.g("E_a_tragend").si, gamma_M1=e.g("gamma_M1_tragend").si)
        if f.mit_rippen:
            F_w += 2.0 * (f.b_R - f.an_stuetze("r")) * f.t_R * e.g("f_yd_blech").si
            streifen = (krafteinleitung.STREIFEN_AM_ENDE if am_ende else krafteinleitung.STREIFEN) * t_w
            druck = (None, krafteinleitung.rippenknicken(
                b_R=f.b_R, t_R=f.t_R, streifen=min(streifen, f.z), hoehe=f.an_stuetze("h") - t_f,
                f_y=min(e.g("f_y_tragend").si, e.g("f_y_blech").si), **gemeinsam))
        else:
            druck = (krafteinleitung.ausweichen(
                s_s=t_A, t_f=t_f, h=f.an_stuetze("h"), b=f.an_stuetze("b"), f_y=e.g("f_y_tragend").si, eta=f.eta_S,
                vom_ende=vom_ende, **gemeinsam), None)
        return Stelle(kurz, b_w, F_w, b_f, b_f * t_A * f_T, druck)

    def knoten(self, f: Form, e: Eingaben) -> Knoten:
        f_T, t_f = e.g("f_yd_traeger").si, f.am_traeger("t_f")
        endet = f.c_o is not None
        c_o = f.c_o if endet else math.inf
        unten = self.stelle(f, e, "u" if endet else "", False, math.inf, c_o + f.am_traeger("h") - t_f / 2.0)
        oben = self.stelle(f, e, "o", True, c_o, c_o + t_f / 2.0) if endet else unten
        widerstand = schub.widerstand(
            Profillage(f.stuetze.name), _flaeche(f.stuetze), "z", f_y=e.g("f_y_tragend").si / 1e6,
            tau_y=e.g("tau_y_tragend").si / 1e6, E=e.g("E_a_tragend").si / 1e6)
        rippe = bleche = None
        if f.mit_rippen:
            auf = f.b_R - f.an_stuetze("r")
            A = 2.0 * auf * f.t_R
            rippe = Rippe(A, A * e.g("f_yd_blech").si / min(s.F_w for s in (oben, unten)), auf,
                          f.an_stuetze("h") - 2.0 * (f.an_stuetze("t_f") + f.an_stuetze("r")))
        if f.n_S:
            bleche = Stegbleche(f.n_S, f.t_S, f.b_S, f.n_S * f.t_S * f.b_S * e.g("tau_y_blech").si
                                / e.g("gamma_M1_blech").si)
        return Knoten(
            z=f.z, M_w=f.am_traeger("t_w") * f.z ** 2 / 6.0 * f_T, oben=oben, unten=unten,
            schub=widerstand, V_S=widerstand.V_Rd(e.g("gamma_M1_tragend").si),
            naht=Nahtpaar(f.a, f.am_traeger("h") - 2.0 * t_f, ("traeger", "tragend")),
            flanschnaht=None if f.a_f is None else Flanschnaht(
                min(oben.b_f, unten.b_f), f.am_traeger("t_w"), f.am_traeger("r")),
            rippe=rippe, bleche=bleche)

    def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]:
        """Sein Moment geht als Kräftepaar durch die Flansche: dazwischen liegt das Schubfeld."""
        f, k = b.form, b.bausteine
        halb = f.am_traeger("h") / 2.0
        return Knotenanschluss(False, -halb, halb, z=k.z, V_bleche=k.bleche.V if k.bleche else 0.0,
                               dicke=0.0 if f.mit_rippen else f.am_traeger("t_f"), endet=f.c_o is not None)

    def nachweise(self) -> List[pruefungen.Verbindungsnachweis]:
        """Ohne die Nähte von Teilen, die es nicht gibt, und die, die keinen Nachweis brauchen."""
        weg = [n for n, da in ((pruefungen.Flanschnaht, self.flanschnaht is Nahtart.KEHLNAHT),
                               (pruefungen.Rippennaht, self.rippen is Rippenwahl.BEIDE),
                               (pruefungen.Stegblechnaht, self.verstaerkung.anzahl > 0)) if not da]
        return [n for n in super().nachweise() if type(n) not in weg]

    @staticmethod
    def _hinweise(f: Form, k: Knoten, kraefte: Sequence[Any]) -> List[str]:
        saetze = []
        if not f.mit_rippen and any(
                s.V_Kn > BEIDES_AB * k.V_Rd and s.H > BEIDES_AB * k.flansche(s.M)[1].F_w for s in kraefte):
            saetze.append(T("Schubfeld und Steg der Stütze sind zugleich über die Hälfte ausgenützt. Wie sich "
                            "beides am selben Ort beeinflusst, ist nicht gerechnet: Rippen oder ein Stegblech "
                            "schaffen Abstand."))
        if f.a_f is not None:
            saetze += kehlnaht.hinweise(f.a_f, f.am_traeger("t_f"), f.an_stuetze("t_f"))
        saetze += kehlnaht.hinweise(f.a, f.am_traeger("t_w"), f.an_stuetze("t_f"))
        return list(dict.fromkeys(saetze))

    # -- Die Herleitung -----------------------------------------------------

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Der Hebelarm, was jeder Flansch und der Steg übertragen, und das Schubfeld."""
        f, k = b.form, b.bausteine
        p.text(T("{traeger}, biegesteif an den Flansch einer Stütze {stuetze} geschweisst. N, V und M gelten "
                 "an der Fläche der Stütze.", traeger=f.traeger.name, stuetze=f.stuetze.name))
        z = w.laenge("z", "z", k.z)
        p.formel(z, r"@h - @t",
                 {"h": w.laenge("h_T", "h_T", f.am_traeger("h")),
                  "t": w.laenge("t_fT", "t_{f,T}", f.am_traeger("t_f"))},
                 titel=T("Zwischen den Achsen der Flansche des Trägers"), name="Hebelarm eines Rahmenknotens")
        p.formel(w.moment("M_w", "M_{w,Rd}", k.M_w), r"\frac{@t \cdot \left(@z\right)^{2}}{6} \cdot @f",
                 {"t": w.laenge("t_wT", "t_{w,T}", f.am_traeger("t_w")), "z": z, "f": e["f_yd_traeger"]},
                 titel=T("Was der Steg des Trägers vom Moment trägt"), referenz=pruefungen.REFERENZ_BIEGUNG,
                 name="Anteil des Stegs am Moment eines Rahmenknotens")
        for stelle in k.stellen:
            self._stelle_schreiben(f, stelle, e, p, w)
        self._schubfeld_schreiben(f, k, e, p, w)
        p.annahme(T("Das Moment geht als Kräftepaar durch die Flansche, dazu trägt der Steg elastisch mit. "
                    "Eine Normalkraft geht je zur Hälfte durch die Flansche, die Querkraft durch den Steg."))
        p.annahme(T("Die Querkraft der Stütze entlastet das Schubfeld in der Regel. Sie ist hier nicht "
                    "abgezogen."))
        if f.a_f is None:
            p.annahme(T("Die Flansche sind durchgeschweisst: die Naht trägt so viel wie der schwächere Teil "
                        "und braucht keinen eigenen Nachweis."))
        if f.mit_rippen:
            p.annahme(T("Die Rippen gehen von Flansch zu Flansch, und ihre Ecken sind bei der Ausrundung der "
                        "Stütze ausgespart."))

    def _stelle_schreiben(self, f: Form, s: Stelle, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Was ein Flansch des Trägers an der Stütze überträgt, auf Zug und auf Druck."""
        p.titel({"o": T("Am oberen Flansch des Trägers"), "u": T("Am unteren Flansch des Trägers"),
                 "": T("An jedem Flansch des Trägers")}[s.kurz], ebene=4)

        def mit(zeichen: str) -> str:
            return f"{zeichen},{s.kurz}" if s.kurz else zeichen

        t_A = w.laenge("t_fT", "t_{f,T}", f.am_traeger("t_f"))
        t_f, t_w = w.laenge("t_fS", "t_{f,S}", f.an_stuetze("t_f")), w.laenge("t_wS", "t_{w,S}", f.an_stuetze("t_w"))
        b_w = w.laenge(f"b_w{s.kurz}", f"b_{{{mit('w')}}}", s.b_w)
        if s.kurz == "o":
            p.formel(b_w, r"@A + 5 \cdot @t + \min\left[5 \cdot @t;\ @c\right]",
                     {"A": t_A, "t": t_f, "c": e["c_o"]},
                     titel=T("Breite, auf der der Steg der Stütze mitträgt, bis zu ihrem Ende"),
                     referenz=krafteinleitung.REFERENZ_BREITE, name="Mittragende Breite am Ende eines Stegs")
        else:
            p.formel(b_w, r"@A + 10 \cdot @t", {"A": t_A, "t": t_f},
                     titel=T("Breite, auf der der Steg der Stütze mitträgt"),
                     referenz=krafteinleitung.REFERENZ_BREITE, name="Mittragende Breite unter einem Flansch")
        F_w = w.kraft(f"F_w{s.kurz}", f"F_{{{mit('w')},Rd}}", s.F_w)
        werte = {"b": b_w, "t": t_w, "f": e["f_yd_tragend"]}
        if f.mit_rippen:
            p.formel(F_w, r"@b \cdot @t \cdot @f + 2 \cdot \left(@B - @r\right) \cdot @T \cdot @F",
                     {**werte, "B": e["b_R"], "r": w.laenge("r_S", "r_S", f.an_stuetze("r"), stellen=0), "T": e["t_R"],
                      "F": e["f_yd_blech"]},
                     titel=T("Der Steg der Stütze und die beiden Rippen, bis sie fliessen"),
                     referenz=krafteinleitung.REFERENZ_FESTIGKEIT, name="Krafteinleitung mit Rippen")
        else:
            p.formel(F_w, r"@b \cdot @t \cdot @f", werte, titel=T("Der Steg der Stütze, bis er fliesst"),
                     referenz=krafteinleitung.REFERENZ_FESTIGKEIT, name="Krafteinleitung ohne Rippen")
        b_f = w.laenge(f"b_f{s.kurz}", f"b_{{{mit('f')}}}", s.b_f)
        breiten = {"w": t_w, "t": t_f, "T": w.laenge("b_T", "b_T", f.am_traeger("b")),
                   "S": w.laenge("b_Sf", "b_{St}", f.an_stuetze("b"))}
        if f.mit_rippen:
            p.formel(b_f, r"\min\left[@w + 2 \cdot @R + 10 \cdot @t;\ @T;\ @S\right]", {**breiten, "R": e["b_R"]},
                     titel=T("Breite, auf der der Flansch des Trägers mitträgt, von den Rippen gehalten"),
                     referenz="nach Vorgabe", name="Mittragende Breite eines Flanschs an Rippen")
        else:
            p.formel(b_f, r"\min\left[@w + 10 \cdot @t;\ @T;\ @S\right]", breiten,
                     titel=T("Breite, auf der der Flansch des Trägers mitträgt"),
                     referenz=krafteinleitung.REFERENZ_BREITE, name="Mittragende Breite eines Flanschs")
        F_f = w.kraft(f"F_f{s.kurz}", f"F_{{{mit('f')},Rd}}", s.F_f)
        p.formel(F_f, r"@b \cdot @t \cdot @f", {"b": b_f, "t": t_A, "f": e["f_yd_traeger"]},
                 titel=T("Der Flansch des Trägers, bis er fliesst"), referenz=krafteinleitung.REFERENZ_FESTIGKEIT,
                 name="Krafteinleitung im Flansch eines Trägers")
        F_D = self._druck_schreiben(f, s, mit, e, p, w)
        p.formel(w.kraft(f"H_Z{s.kurz}", f"H_{{{mit('Z')},Rd}}", s.H(False)), r"\min\left[@w;\ @f\right]",
                 {"w": F_w, "f": F_f}, titel=T("Auf Zug überträgt der Flansch"), referenz="SIA 263:2013, 6.6.2.4",
                 name="Flanschkraft auf Zug")
        p.formel(w.kraft(f"H_D{s.kurz}", f"H_{{{mit('D')},Rd}}", s.H(True)), r"\min\left[@w;\ @f;\ @d\right]",
                 {"w": F_w, "f": F_f, "d": F_D}, titel=T("Auf Druck überträgt der Flansch"),
                 referenz="SIA 263:2013, 6.6.2.4", name="Flanschkraft auf Druck")

    def _druck_schreiben(self, f: Form, s: Stelle, mit: Callable[[str], str], e: Eingaben, p: Protokoll,
                         w: Zwischenwerte) -> Any:
        """Wann der Steg der Stütze unter Druck ausweicht, oder wann die Rippen knicken."""
        frei, rippe = s.druck
        t_w, t_f = w.laenge("t_wS", "t_{w,S}", f.an_stuetze("t_w")), w.laenge("t_fS", "t_{f,S}", f.an_stuetze("t_f"))
        h = w.laenge("h_S", "h_{St}", f.an_stuetze("h"), stellen=0)
        E_a, g = e["E_a_tragend"], e["gamma_M1_tragend"]
        if rippe is not None:
            streifen = w.laenge(f"s_R{s.kurz}", f"s_{{{mit('R')}}}", rippe.streifen)
            p.wert(streifen, titel=T("Streifen des Stegs, der mit den Rippen knickt"),
                   referenz=krafteinleitung.REFERENZ_RIPPE)
            A = w.flaeche(f"A_R{s.kurz}", f"A_{{{mit('R')}}}", rippe.A)
            p.formel(A, r"2 \cdot @b \cdot @t + @s \cdot @w",
                     {"b": e["b_R"], "t": e["t_R"], "s": streifen, "w": t_w},
                     titel=T("Fläche der Rippen mit diesem Streifen"), name="Fläche eines Rippenpaars mit Steg")
            i = w.laenge(f"i_R{s.kurz}", f"i_{{{mit('R')}}}", math.sqrt(rippe.I / rippe.A))
            p.formel(i, r"\sqrt{\frac{@t \cdot \left(2 \cdot @b + @w\right)^{3} + \left(@s - @t\right) \cdot "
                        r"\left(@w\right)^{3}}{12 \cdot @A}}",
                     {"t": e["t_R"], "b": e["b_R"], "w": t_w, "s": streifen, "A": A},
                     titel=T("Trägheitsradius quer zum Steg"), name="Trägheitsradius eines Rippenpaars mit Steg")
            L_K = w.laenge("L_K", "L_K", rippe.L_K)
            p.formel(L_K, r"0.75 \cdot \left(@h - @t\right)", {"h": h, "t": t_f}, titel=T("Knicklänge der Rippen"),
                     referenz=krafteinleitung.REFERENZ_RIPPE, name="Knicklänge einer Rippe")
            f_y = kleinstes((e["f_y_tragend"], e["f_y_blech"]), lambda x: x.groesse.si)
            lam = w.zahl(f"lam_R{s.kurz}", rf"\bar\lambda_{{{mit('K')}}}", rippe.lam)
            p.formel(lam, r"\frac{@L}{\pi \cdot @i} \cdot \sqrt{\frac{@f}{@E}}",
                     {"L": L_K, "i": i, "f": f_y, "E": E_a}, titel=T("Bezogene Schlankheit"),
                     referenz="SIA 263:2013, 4.5.1.3, (7)", name="Bezogene Schlankheit eines Rippenpaars")
            chi = w.zahl(f"chi_R{s.kurz}", rf"\chi_{{{mit('K')}}}", rippe.chi)
            p.wert(chi, titel=T("Abminderung nach der Knickspannungskurve c"),
                   referenz="SIA 263:2013, 4.5.1.4, (8); Tabelle 8")
            N = w.kraft(f"F_D{s.kurz}", f"F_{{{mit('D')},Rd}}", rippe.N)
            p.formel(N, r"\frac{@x \cdot @A \cdot @f}{@g}", {"x": chi, "A": A, "f": f_y, "g": g},
                     titel=T("Die Rippen mit dem Streifen, bis sie knicken"),
                     referenz="SIA 263:2013, 4.6.5.1; 4.5.1.3, (7)", name="Knicken eines Rippenpaars")
            return N
        s_s, b_S = w.laenge("t_fT", "t_{f,T}", f.am_traeger("t_f")), w.laenge("b_Sf", "b_{St}", f.an_stuetze("b"))
        F = w.kraft(f"F_D{s.kurz}", f"F_{{{mit('D')},Rd}}", frei.F)
        krafteinleitung.ausweichen_schreiben(
            p, w, frei, F=F, ende=(f"k_E{s.kurz}", f"k_{{{mit('E')}}}"), s_s=s_s, t_w=t_w, t_f=t_f, h=h, b=b_S,
            f_y=e["f_y_tragend"], E=E_a, gamma_M1=g, eta=e["eta_S"],
            titel=T("Der Steg der Stütze, bis er ausweicht"),
            titel_eta=T("Beiwert für die Druckspannung in der Stütze"),
            titel_ende=T("Am Ende der Stütze gilt ein Teil: halb am Rand, ganz ab ihrer halben Höhe"))
        return F

    @staticmethod
    def _schubfeld_schreiben(f: Form, k: Knoten, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        p.titel(T("Schubfeld in der Stütze"), ebene=4)
        A_v = w.flaeche("A_v", "A_v", k.schub.flaeche * 1e-6)
        p.wert(A_v, titel=T("Schubfläche der Stütze"), referenz=k.schub.herkunft)
        V_S = w.kraft("V_S", "V_{S,Rd}", k.V_S)
        p.formel(V_S, r"\frac{@t \cdot @A}{@g}",
                 {"t": w.spannung("tau_S", r"\tau_S", k.schub.tau * 1e6), "A": A_v, "g": e["gamma_M1_tragend"]},
                 titel=T("Was der Steg der Stütze im Schubfeld trägt"), referenz=pruefungen.REFERENZ_SCHUBFELD,
                 name="Schubwiderstand eines Schubfelds")
        if k.bleche is None:
            return
        dV = w.kraft("dV", r"\Delta V_{st,Rd}", k.bleche.V)
        p.formel(dV, r"@n \cdot @s \cdot @b \cdot \frac{@t}{@g}",
                 {"n": w.zahl("n_S", "n_S", k.bleche.n, stellen=0), "s": e["t_S"], "b": e["b_S"],
                  "t": e["tau_y_blech"], "g": e["gamma_M1_blech"]},
                 titel=T("Was die Stegbleche dazu tragen"), referenz=pruefungen.REFERENZ_SCHUBFELD,
                 name="Beitrag von Stegblechen zum Schubfeld")
        p.formel(w.kraft("V_Rd", "V_{Rd}", k.V_Rd), r"@V + @D", {"V": V_S, "D": dV},
                 titel=T("Schubfeld mit Verstärkung"), referenz=pruefungen.REFERENZ_SCHUBFELD,
                 name="Schubfeld mit Stegblechen")

    def legende(self, b: Verbindungsbefund) -> List[str]:
        groesste = massgebende(self, b, lambda w: w.H)
        if groesste is None:
            return []
        name, s = groesste
        return [T("Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
                  "wirkt dann {V}.", name=name, H=zahlformel("H_{Ed}", s.H, KN, 0),
                  V=zahlformel("V_{Kn,Ed}", s.V_Kn, KN, 0))]


def _aufgerundet(si: float) -> float:
    """Ein kleinstes Mass in mm, auf die Zehntel aufgerundet: das gezeigte genügt dann."""
    return math.ceil(si * 1e4 - 1e-6) / 10.0


def _flaeche(profil: Profil) -> float:
    """Die Fläche eines I-Profils mit seinen Ausrundungen, mm²."""
    h, b, t_w, t_f, r = (profil.masse[k] for k in ("h", "b", "t_w", "t_f", "r"))
    return 2.0 * b * t_f + (h - 2.0 * t_f) * t_w + (4.0 - math.pi) * r * r
