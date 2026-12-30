"""
opencivil/verbindungen/arten/knotenblech.py -- ein Stab an einem Knotenblech.

VERANTWORTUNG:
Ein Stab eines Verbands oder Fachwerks -- ein Winkel, zwei Winkel oder
Flachstähle beidseits des Blechs --, mit einer Reihe Schrauben an einem
Blech, das an einen Gurt oder eine Stütze geschweisst ist. Der Anschluss
trägt eine Normalkraft, keine Querkraft und kein Moment.

DIE FORM:
Die Achsen und das Blech beschreibt :mod:`.blechform`. Der Rücken des Winkels
liegt unten. In x folgen der Abstand g bis zum Ende des Stabs, e_1 zur ersten
Schraube, p_1 von Schraube zu Schraube und e_K bis zum Ende des Blechs.

WO DIE KRAFT LIEGT (nach Vorgabe, nicht nachgeschlagen):
Die Schrauben eines Winkels sitzen neben seiner Schwerachse. Liegt die
Systemlinie auf der Schwerachse, tragen die Schrauben dazu das Moment N · e;
das ist die Vorgabe, auf der sicheren Seite. Liegt sie auf den Schrauben,
tragen sie nur N, und der Stab trägt N · e als Biegung -- die gehört zu
seinem eigenen Nachweis (SIA 263:2013, 5.4.1.2).

DAS KNOTENBLECH:
Die Kraft breitet sich ab der vordersten Schraube aus (:mod:`.blechform`). An der
hintersten trägt der Streifen, der so entsteht.

EINHEITEN:
SI-Basis; die Masse der Winkel kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.winkel import Winkelprofil
from opencivil.verbindungen import hilfe, nachweise as pruefungen
from opencivil.verbindungen.arten import knotenblech_bild
from opencivil.verbindungen.arten.blechform import AUSBREITUNG, Blechform, blechfelder
from opencivil.verbindungen.arten.fahnenblech import TOLERANZ, Abstandswahl
from opencivil.verbindungen.bausteine import (
    Bausteine, Blechschnitt, Knickstreifen, Linie, Lochblech, Riss, Schraubengruppe, Wirkung,
)
from opencivil.verbindungen.bauteil import (
    Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination,
)
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.mittel.schraube import (
    TABELLE_17, Festigkeitsklasse, Scherfuge, Schraube, Schraubengroesse, klemmhinweis,
)
from opencivil.verbindungen.nachweise_knotenblech import Blechknicken
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss
from opencivil.verbindungen.zeichnung import Punkt, Sicht


# ===========================================================================
# Die Wahlen
# ===========================================================================


class Stabform(Wahl):
    """Was angeschlossen wird."""

    WINKEL = ("winkel", beschriftung(T("Winkel", zusammenhang="stahlprofil")),
              T("Ein Schenkel liegt am Knotenblech"))
    FLACHSTAHL = ("flachstahl", beschriftung(T("Flachstahl")),
                  T("Nur für Zug: unter Druck knickt er früh"))


class Stabzahl(Wahl):
    """Wie viele gleiche Profile der Stab hat."""

    EINER = ("einer", "1", T("Auf einer Seite des Blechs: jede Schraube schert einmal ab"))
    ZWEI = ("zwei", "2", T("Beidseits des Blechs: jede Schraube schert zweimal ab"))

    @property
    def anzahl(self) -> int:
        return 1 if self is Stabzahl.EINER else 2


class Schenkelwahl(Wahl):
    """Welcher Schenkel eines ungleichschenkligen Winkels am Blech liegt."""

    LANG = ("lang", beschriftung(T("Der längere")), T("Der längere Schenkel liegt am Blech"))
    KURZ = ("kurz", beschriftung(T("Der kürzere")), T("Der kürzere Schenkel liegt am Blech"))


class Systemlinie(Wahl):
    """Worauf die Kraft des Stabs liegt -- siehe Dateikopf."""

    SCHWERACHSE = ("schwerachse", beschriftung(T("Auf der Schwerachse")),
                   T("Die Schrauben tragen dazu das Moment aus ihrem Abstand zur Schwerachse, auf "
                     "der sicheren Seite"))
    SCHRAUBEN = ("schrauben", beschriftung(T("Auf den Schrauben")),
                 T("Die Schrauben tragen nur N; das Moment trägt der Stab, in seinem eigenen "
                   "Nachweis"))


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _stab(form: Stabform) -> List[Feld]:
    if form is Stabform.WINKEL:
        return [Feld("w", "w", MM, T("Vom Rücken des Winkels zu den Schrauben"), 0,
                     beschriftung=T("Wurzelmass"), schritt=5,
                     hinweis=T("Neben der Ausrundung muss der Schlüssel Platz haben"))]
    return [Feld("b_s", "b_s", MM, T("Breite des Flachstahls"), 0, beschriftung=T("Breite"),
                 schritt=10, hinweis=T("Die Schrauben sitzen in der Mitte")),
            Feld("t_s", "t_s", MM, T("Dicke des Flachstahls"), 0, beschriftung=T("Dicke"),
                 schritt=1)]


def _anzahl() -> List[Feld]:
    return [Feld("anzahl", "n", EINHEITSLOS, T("Schrauben hintereinander"), 0,
                 beschriftung=T("Schrauben hintereinander"), schritt=1)]


def _abstaende(groesse: Schraubengroesse, abstaende: Abstandswahl) -> List[Feld]:
    regel, fest = groesse.regel, abstaende is Abstandswahl.REGEL

    def feld(kurz: str, zeichen: str, zahl: float, beschreibung: str, kurz_gesagt: str) -> Feld:
        return Feld(kurz, zeichen, MM, beschreibung, 0, TABELLE_17, beschriftung=kurz_gesagt,
                    schritt=5, bis=zahl if fest else None, fest=fest)

    return [feld("p_1", "p_1", regel.p, T("Abstand der Schrauben längs des Stabs"),
                 T("Hintereinander")),
            feld("e_1", "e_1", regel.e_1, T("Randabstand zum Ende des Stabs"),
                 T("Ende des Stabs")),
            feld("e_K", "e_K", regel.e_1, T("Randabstand im Blech zu seinem Ende"),
                 T("Ende des Blechs"))]


#: Die Zahlen der Schrauben.
VORGABEN_SCHRAUBEN = (
    Gruppe(T("Schraubenreihe"), _anzahl),
    Gruppe(T("Abstände der Schrauben"), _abstaende, nach=("groesse", "abstaende")),
)

#: Die Zahlen des Stabs und des Blechs.
VORGABEN_BLECH = (Gruppe(T("Stab"), _stab, nach=("stabform",)),
                  Gruppe(T("Knotenblech und Naht"), blechfelder))


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form(Blechform):
    """Die Masse des Anschlusses in m -- siehe Dateikopf."""

    winkel: Optional[Winkelprofil]
    """``None``: ein Flachstahl."""

    lang: bool
    stabzahl: int
    auf_schwerachse: bool
    schraube: Schraube
    anzahl: int
    p_1: float
    e_1: float
    e_K: float
    b_s: float
    """Die Breite, mit der ein Stab am Blech liegt."""

    t_s: float
    w: float
    t: float
    b_K: float
    alpha: float
    g: float
    l_K: float
    e_N: float
    a: float

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Knotenblech.WAHLEN`) und je Feld seiner Zahl in SI."""
        wahl = SimpleNamespace(**wahlen)
        lang = wahl.schenkel is Schenkelwahl.LANG
        if wahl.stabform is Stabform.WINKEL:
            b_s = (wahl.winkel.h if lang else wahl.winkel.b) * 1e-3
            stab = {"winkel": wahl.winkel, "b_s": b_s, "t_s": wahl.winkel.t * 1e-3, "w": zahl("w")}
        else:
            b_s = zahl("b_s")
            stab = {"winkel": None, "b_s": b_s, "t_s": zahl("t_s"), "w": b_s / 2.0}
        return cls(lang=lang, stabzahl=wahl.stabzahl.anzahl,
                   auf_schwerachse=wahl.linie is Systemlinie.SCHWERACHSE,
                   schraube=Schraube(wahl.groesse, wahl.klasse, wahl.fuge),
                   anzahl=round(zahl("anzahl")), **stab,
                   **{k: zahl(k) for k in ("p_1", "e_1", "e_K", "t", "b_K", "alpha", "g", "l_K",
                                           "e_N", "a")})

    @property
    def name_des_stabs(self) -> str:
        """«2 L 80 x 80 x 8», «FL 80 x 10»."""
        name = self.winkel.name if self.winkel else f"FL {self.b_s * 1e3:g} x {self.t_s * 1e3:g}"
        return name if self.stabzahl == 1 else f"{self.stabzahl} {name}"

    @property
    def bild(self) -> Schraubenbild:
        return Schraubenbild(1, self.anzahl, 0.0, self.p_1)

    @property
    def A(self) -> float:
        """Die Fläche eines der Stäbe."""
        return self.winkel.A * 1e-6 if self.winkel else self.b_s * self.t_s

    @property
    def e_s(self) -> float:
        """Vom Rücken zum Schwerpunkt des Stabs."""
        return self.winkel.schwerpunkt(self.lang) * 1e-3 if self.winkel else self.b_s / 2.0

    @property
    def z_r(self) -> float:
        """Wie weit die Schrauben über der Systemlinie liegen."""
        return self.w - self.e_s if self.auf_schwerachse else 0.0

    @property
    def stab_z(self) -> Tuple[float, float]:
        """Der Rücken und der andere Rand des Stabs."""
        return self.z_r - self.w, self.z_r - self.w + self.b_s

    @property
    def schrauben_x(self) -> List[float]:
        return [self.g + self.e_1 + i * self.p_1 for i in range(self.anzahl)]

    @property
    def ende(self) -> float:
        """Wo das Blech endet."""
        return self.schrauben_x[-1] + self.e_K

    @property
    def mitte(self) -> float:
        return self.z_r

    @property
    def rand_K(self) -> float:
        """Der kleinste Abstand einer Schraube von einem Längsrand des Blechs."""
        unten_naht, unten, oben, oben_naht = self.umriss
        return min(_abstand((x, self.z_r), kante) for x in self.schrauben_x
                   for kante in ((unten_naht, unten), (oben_naht, oben)))

    @property
    def b_eff(self) -> float:
        """Wie breit der Streifen an der hintersten Schraube ist -- siehe Dateikopf."""
        return 2.0 * min(self.bild.breite * math.tan(AUSBREITUNG), *self.raender(self.schrauben_x[0]))

    # -- Ob sie geht --------------------------------------------------------

    def zu_klein(self) -> Dict[str, float]:
        """Je Abstand unter seinem Mindestwert (Tabelle 17) diesen Mindestwert, m."""
        m = self.schraube.groesse.mindest
        grenzen = {"p_1": (self.p_1, m.p), "e_1": (self.e_1, m.e_1), "e_K": (self.e_K, m.e_1),
                   "e_2": (min(self.w, self.b_s - self.w), m.e_2)}
        return {kurz: ab * 1e-3 for kurz, (ist, ab) in grenzen.items()
                if ist < ab * 1e-3 - TOLERANZ}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm = 1e3
        saetze = [T("Der Abstand {zeichen} ist für {groesse} zu klein: mindestens {ab:.0f} mm "
                    "({stelle}).", zeichen=kurz, groesse=self.schraube.groesse.value, ab=ab * mm,
                    stelle=normstelle(TABELLE_17)) for kurz, ab in self.zu_klein().items()]
        if self.winkel:
            ab = self.t_s + self.winkel.r_1 * 1e-3 + self.schraube.d_0 / 2.0
            if self.w < ab - TOLERANZ:
                saetze.append(T("Die Schrauben sitzen auf der Ausrundung des Winkels: das "
                                "Wurzelmass w muss mindestens {ab:.0f} mm sein.",
                                ab=math.ceil(ab * mm - 1e-6)))
        anstoss = max(z / math.tan(self.alpha) for z in self.stab_z)
        if self.g < anstoss - TOLERANZ:
            saetze.append(T("Der Stab stösst mit einer Ecke an die Naht: g muss mindestens "
                            "{ab:.0f} mm sein.", ab=math.ceil(anstoss * mm - 1e-6)))
        if not self.passt:
            saetze.append(T("Naht und Blech passen so nicht zusammen: das Blech muss neben dem Stab "
                            "von der Naht bis zu seinem Ende reichen."))
            return saetze
        rand = self.schraube.groesse.mindest.e_2 * 1e-3
        if self.rand_K < rand - TOLERANZ:
            saetze.append(T("Eine Schraube liegt nur {ist:.0f} mm vom Rand des Knotenblechs, "
                            "mindestens sind es {ab:.0f} mm ({stelle}). Ein breiteres Blech oder "
                            "eine längere Naht hilft.", ist=self.rand_K * mm, ab=rand * mm,
                            stelle=normstelle(TABELLE_17)))
        elif self.b_eff <= self.schraube.d_0 + TOLERANZ:
            saetze.append(T("Im Knotenblech bleibt neben der hintersten Schraube nichts, das "
                            "trägt: mehr Schrauben oder ein grösserer Abstand p_1 helfen."))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        biegung = (() if self.auf_schwerachse or self.winkel is None else
                   (T("Die Biegung des Stabs, weil seine Schrauben neben der Schwerachse "
                      "sitzen."),))
        return (T("Der Gurt oder die Stütze an der Naht."),
                T("Das Knicken des Stabs."), *biegung,
                *((T("Das Knicken des Blechs unter Druck."),) if self.stabzahl == 1 else ()),
                *((T("Ob neben der Ausrundung des Winkels Platz für den Schlüssel ist."),)
                  if self.winkel else ()),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return knotenblech_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return knotenblech_bild.raum(self)

    # -- Für die Nachweise --------------------------------------------------

    def bausteine(self) -> Bausteine:
        scherlinie = self.bild.breite + self.e_1
        name = (T("Winkel", zusammenhang="stahlprofil") if self.winkel else T("Flachstahl"))
        risse = [Riss("pl", T("der volle Querschnitt fliesst"), False, voll=self.A),
                 Riss("net", T("Riss durch die vorderste Schraube"), False,
                      zug=Linie(self.A / self.t_s, 1.0))]
        if self.winkel:
            risse.append(Riss("b", T("ein Block reisst aus dem Schenkel"), False,
                              zug=Linie(self.b_s - self.w, 0.5), schub=Linie(scherlinie, 0.0)))
        stab = Lochblech(name, "s", "stab", self.t_s, self.e_1, min(self.w, self.b_s - self.w),
                         tuple(risse), anzahl=self.stabzahl)
        blech = Lochblech(T("Knotenblech"), "p", "blech", self.t, self.e_K, self.rand_K, (
            Riss("net", T("Riss durch die hinterste Schraube"), False,
                 zug=Linie(self.b_eff, 1.0)),))
        return Bausteine(
            gruppen=(Schraubengruppe(self.schraube, self.bild, (stab, blech), fugen=self.stabzahl),),
            schnitte=(Blechschnitt("blech", self.t, self.b_eff,
                                   T("im Streifen hinter den Schrauben"), "b_{eff}", knickt=False),
                      Blechschnitt("blech", self.t, self.l_K, T("an der Naht"), "l_K", knickt=False)),
            naht=self.nahtpaar,
            knickstreifen=Knickstreifen(self.t, self.b_eff, self.schrauben_x[0], mittig=self.stabzahl == 2))

    def wirkung(self, k: Verbindungskombination) -> Wirkung:
        """Was N in den Schrauben, im Streifen und an der Naht bewirkt."""
        N, naht = k.N.si, self.in_der_naht(k.N.si)
        return Wirkung((Schnittkraefte(N, 0.0, N * self.z_r),), naht,
                       (Schnittkraefte(N, 0.0, 0.0), naht))


def _abstand(p: Punkt, kante: Tuple[Punkt, Punkt]) -> float:
    """Der Abstand eines Punkts von der Geraden durch eine Kante."""
    (x_0, z_0), (x_1, z_1) = kante
    laenge = math.hypot(x_1 - x_0, z_1 - z_0)
    return abs((x_1 - x_0) * (p[1] - z_0) - (z_1 - z_0) * (p[0] - x_0)) / laenge


# ===========================================================================
# Das Bauteil
# ===========================================================================


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "stab": {
        "zeilen": [
            [T("Zwei Stäbe"), T("beidseits des Blechs: die Schrauben scheren zweimal ab, und "
                                "nichts sitzt neben der Mitte des Blechs")],
            [T("Wurzelmass"), T("vom Rücken des Winkels zu den Schrauben; sie sitzen weit genug "
                                "neben der Ausrundung, dass der Schlüssel Platz hat")],
            [T("Systemlinie"), T("die Linie des Stabs im Fachwerk. Auf der Schwerachse bekommen "
                                 "die Schrauben ein Moment dazu, weil sie daneben sitzen: das "
                                 "ist die sichere Seite. Auf den Schrauben bekommt es der "
                                 "Stab")],
        ],
    },
    "schrauben": {
        "zeilen": [
            [T("Üblich"), T("M16 bis M24 in 8.8, das Gewinde in der Scherfuge, in einer Reihe "
                            "längs des Stabs")],
            [T("Hintereinander"), T("mindestens zwei, damit sich der Stab nicht dreht. Mehr "
                                    "Schrauben machen auch den Streifen breiter, der im Blech "
                                    "trägt")],
        ],
    },
    "abstaende": {
        "zeilen": [
            [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner als "
                                     "die Mindestabstände: ein zu kleiner steht im Bild rot")],
            ["p_1", T("von Schraube zu Schraube, längs des Stabs")],
            ["e_1", T("vom Ende des Stabs zur ersten Schraube")],
            ["e_K", T("von der letzten Schraube zum Ende des Blechs")],
        ],
    },
    "blech": hilfe.KNOTENBLECH,
    "kombinationen": hilfe.KNOTENBLECH_KRAFT,
}


class Knotenblech(Verbindung):
    """Ein Stab an einem Knotenblech -- ``stoffe`` je Rolle: ``stab``, ``blech``, ``tragend``."""

    WAS = T("Stab an Knotenblech")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_SCHRAUBEN, *VORGABEN_BLECH)
    FORM = Form
    AM_KNOTEN = True
    WAHLEN = ("stabform", "winkel", "schenkel", "stabzahl", "linie", "groesse", "klasse", "fuge",
              "abstaende")
    NACHWEISE = (pruefungen.Abscheren, pruefungen.Lochleibung, pruefungen.Lochriss,
                 pruefungen.Blechspannung, Blechknicken, pruefungen.Kehlnaht)
    MASSE = ("anzahl", "t", "a", "l_K", "alpha", "p_1", "e_1")
    KRAEFTE = (
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.schrauben[0].N),
        Kraftspalte(T("M in den Schrauben [kNm]"), lambda w: w.schrauben[0].M, 2),
        Kraftspalte(T("Quer zur Naht [kN]"), lambda w: w.naht.N),
        Kraftspalte(T("Längs der Naht [kN]"), lambda w: w.naht.V),
        Kraftspalte(T("M an der Naht [kNm]"), lambda w: w.naht.M, 2),
    )
    NIMMT = ("N",)

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    stabform: Stabform
    winkel: Optional[Winkelprofil]
    schenkel: Schenkelwahl
    stabzahl: Stabzahl
    linie: Systemlinie
    groesse: Schraubengroesse
    klasse: Festigkeitsklasse
    fuge: Scherfuge
    abstaende: Abstandswahl

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu der Elastizitätsmodul des Blechs, weil es knicken kann."""
        return [*super().bezuege(), Eingabebezug("E_a_blech", self.stoffe["blech"].id_von("E_a"))]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        b.bausteine = f.bausteine()
        b.wirkungen = {k.kennung: f.wirkung(k) for k in self.kombinationen}
        b.hinweise = kehlnaht.hinweise(f.a, f.t, f.t)
        b.hinweise += klemmhinweis(f.schraube, f.t + f.stabzahl * f.t_s)

    def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]:
        return b.form.an_der_stuetze()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        """Wo die Kraft liegt, wie breit das Blech trägt, und was an der Naht ankommt."""
        f: Form = b.form
        was = {"stab": f.name_des_stabs, "t": f.t * 1e3, "n": f.anzahl,
               "schraube": f.schraube.name}
        p.text(T("{stab} beidseits eines Knotenblechs von {t:.0f} mm, mit {n} Schrauben {schraube} "
                 "hintereinander, zweischnittig.", **was) if f.stabzahl == 2 else
               T("{stab} an einem Knotenblech von {t:.0f} mm, mit {n} Schrauben {schraube} "
                 "hintereinander, einschnittig.", **was))
        if f.winkel and f.auf_schwerachse:
            e_s = w.laenge("e_s", "e_s", f.e_s)
            p.wert(e_s, titel=T("Vom Rücken des Winkels zu seiner Schwerachse"))
            p.formel(w.laenge("e_r", "e_r", abs(f.z_r)), r"\left|@w - @e\right|",
                     {"w": e["w"], "e": e_s},
                     titel=T("Abstand der Schrauben von der Schwerachse"),
                     name="Schrauben neben der Schwerachse eines Winkels")
        p.formel(w.laenge("b_eff", "b_{eff}", f.b_eff),
                 r"2 \cdot \min\left(\left(@n - 1\right) \cdot @p \cdot \tan 30^{\circ};\ @c\right)",
                 {"n": e["anzahl"], "p": e["p_1"],
                  "c": w.laenge("c", "c", min(f.raender(f.schrauben_x[0])))},
                 titel=T("Breite, die im Knotenblech an der hintersten Schraube trägt"),
                 referenz="nach Vorgabe", name="Mittragende Breite eines Knotenblechs")
        if f.winkel:
            p.annahme({
                True: T("Die Kraft des Stabs liegt auf seiner Schwerachse. Die Schrauben sitzen "
                        "daneben und tragen dazu das Moment N · e_r."),
                False: T("Die Kraft des Stabs liegt auf den Schrauben. Das Moment aus ihrem Abstand "
                         "zur Schwerachse gehört in den Nachweis des Stabs."),
            }[f.auf_schwerachse])
        p.annahme(T("Im Knotenblech breitet sich die Kraft ab der vordersten Schraube unter 30° "
                    "aus, höchstens bis zum näheren Rand; c ist der Abstand bis dorthin."))
        p.annahme(T("An der Naht teilt sich N nach dem Winkel α: N · sin α quer zu ihr, N · cos α "
                    "längs. Liegt ihre Mitte neben der Systemlinie, kommt das Moment "
                    "N · sin α · e_N dazu."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        saetze = [T("Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube "
                    "trägt das Knotenblech auf der Breite {b}.", b=zahlformel("b_{eff}", b.form.b_eff, MM, 0))]
        werte = am_meisten(self, b, lambda w: w.schrauben[0])
        if werte:
            saetze.append(T("Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den "
                            "Schrauben.", **werte))
        return saetze
