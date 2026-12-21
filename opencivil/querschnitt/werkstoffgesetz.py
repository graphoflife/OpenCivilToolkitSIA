"""
opencivil/querschnitt/werkstoffgesetz.py -- Spannungs-Dehnungs-Beziehungen.

VERANTWORTUNG:
Jedes Werkstoffgesetz ist ein Objekt, das rechnet und sich selbst als Formel
schreibt -- dieselben Werte, dieselben Aeste. Beton: die
Parabel-Rechteck-Beziehung (SIA 262:2025, 4.2.1.5 mit Figur 12, 4.2.1.6,
:class:`Betongesetz`), der Spannungsblock 0.85·x (4.2.1.5,
:class:`Spannungsblock`) und ungerissen linear (:class:`BetonUngerissen`,
4.1.4.1.4). Bis 2026-11-25 gab es dazu den Beton linear ohne Zug, fuer die
gestrichene Rechenart «elastisch» (:mod:`opencivil.querschnitt.gesetzwahl`).
Betonstahl: bilinear, auf Zug und Druck getrennt begrenzt
(:class:`Stahlgesetz`, 4.2.2.2 mit Figur 16), oder nur auf Zug. Baustahl:
elastisch -- ideal plastisch, in Zug und Druck gleich
(:class:`Baustahlgesetz`, SIA 263:2013), mit einer Grenzdehnung nach Vorgabe.
Spannstahl: elastisch -- ideal plastisch, nur auf Zug
(:class:`Spannstahlgesetz`, 4.2.3.3 mit Figur 17). Holz: linear bis zum
Bruch (:class:`Holzgesetz`, SIA 265:2012, 3.1.2.1), oder auf Druck
elastisch-plastisch (:class:`HolzPlastisch`, 3.1.2.2).

Bis 2026-10-16 rechneten Funktionen im Loeser, und gedruckt wurden Klassen
mit Platzhaltern oder Formeln von Hand. Jenseits von eps_c2d und beim
gedrueckten Stahl stand in der Herleitung etwas anderes, als gerechnet wurde.

IN DIE HERLEITUNG:
Jedes Gesetz schreibt sich selbst (:meth:`Gesetz.protokoll`): als Formel mit
den Zeichen der Werte, mit denen es rechnet, unter dem Namen seiner Seite im
Notizbuch, und danach diese Werte. Die Werte bringt, wer schreibt -- je
Rolle (:data:`Werte`), denn wie ein Kennwert im Rechenwerk heisst, weiss die
Platte anders als der gezeichnete Querschnitt. Bis 2026-10-17 schrieben fuenf
Stellen die Gesetze an, jede mit eigener Weiche nach Art des Gesetzes.

JENSEITS DER GRENZDEHNUNG:
Null: eine Faser jenseits ihrer Bruchstauchung oder Bruchdehnung traegt
nicht, und eine Suche bleibt im gueltigen Bereich. Auf der Grenze selbst
gilt das Gesetz -- auch um eine Rundung darueber (:data:`RUNDUNG`): wer den
Rand abfaehrt, die genaue Resistenzlinie, legt eine Lage genau auf ``eps_ud``,
und die darf nicht an der letzten Stelle auf null kippen. Bis 2026-10-16
hielt der Loeser die Grenze hart und die Linie gar nicht -- zwei Gesetze fuer
eines.

VORZEICHEN (im ganzen Querschnittsmodul gleich):
    Dehnung   eps > 0  =  Zug
    Spannung  sig > 0  =  Zug

SCHNELL:
Die Gesetze laufen in der Faserintegration hunderttausendfach. Jedes baut
darum einmal seine Funktion (``funktion``) mit blanken SI-Zahlen; die Fasern
rufen sie unmittelbar, ohne den Umweg ueber ``__call__``
(:mod:`opencivil.querschnitt.fasern`). Wer ``funktion`` aendert, misst: ein
``max()`` statt eines Vergleichs kostete 28 ms je Platte.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable, ClassVar, Mapping, Optional, Tuple

from opencivil.core.latex import als_text, angabe, formeltext
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert

Funktion = Callable[[float], float]

#: Womit ein Gesetz sich anschreibt: je Rolle der Wert, mit seinem Zeichen.
#: Beim Beton die Festigkeit des Wertesatzes ``f_c`` (``f_cd`` oder ``f_ck``),
#: der Modul ``E_c``, an dem ein Gesetz haengt -- der wirksame, wo Kriechen
#: zaehlt --, und die Dehnungen ``eps_c1d`` und ``eps_c2d``; beim Stahl die
#: Plateaus ``f_s`` und ``f_s_druck``, ``E_s`` und ``eps_ud``.
Werte = Mapping[str, Wert]

#: Um so viel darf eine Dehnung ueber ihrer Grenze liegen und gilt noch als auf
#: ihr: eine Rundung. Ein Milliardstel Promille -- weit unter allem, was eine
#: Eingabe oder eine Suche unterscheidet, weit ueber der letzten Stelle.
RUNDUNG = 1e-12


#: Kleiner rechnet die Parabel ``k_sigma`` nicht. Darunter haette ihr Nenner
#: ``1 + (k_sigma - 2)·eta`` im ansteigenden Ast eine Nullstelle, bei
#: ``eta = 1/(2 - k_sigma)`` -- die Spannung spraenge dort ins Unendliche und
#: wechselte das Vorzeichen. So weit kommt es mit dem kriechweichen Modul:
#: ``E_cm/(1 + phi)`` mit charakteristischen Werten und ``phi = 2`` gibt
#: ``k_sigma = 0.93``. Mit 1 ist der Beton bis ``f_c`` bei ``eps_c1d`` linear.
#: Nach Vorgabe: SIA 262:2025, 4.2.1.6 kennt keine Untergrenze. Mit den
#: Werten der Norm braucht es auch keine -- ``E_cd/(400·f_cd)`` liegt fuer
#: C12/15 bis C50/60 zwischen 2.6 und 8.5; unter 1 kommt erst der
#: kriechweiche Modul mit ``f_ck``.
K_SIGMA_MIN = 1.0

#: Dieselbe Regel als Formel, fuer die Herleitung -- mit ``@E_c`` und ``@f_c``.
K_SIGMA_LATEX = r"\max\left(1;\ \frac{@E_c}{400 \cdot @f_c}\right)"

#: Ihre Seite im Notizbuch -- eine fuer jede Herleitung, die sie anschreibt,
#: mit welchem Modul auch immer.
K_SIGMA_SEITE = T("Beiwert der Parabel")


def k_sigma(E_c: float, f_c: float) -> float:
    """Der Beiwert der Parabel zum Modul ``E_c``: ``E_c/(400·f_c)``, nie unter 1."""
    return max(K_SIGMA_MIN, E_c / (400.0 * f_c)) if f_c > 0 else K_SIGMA_MIN


def anteil_punkt_c(eps_c1d: float, eps_c2d: float) -> float:
    """
    Wo der Punkt C liegt, als Anteil der Hoehe ab dem gedrueckten Rand:
    ``1 - eps_c1d/eps_c2d``. Ist der ganze Querschnitt gedrueckt, laufen die
    Ebenen des Bruchs durch ihn, mit der Stauchung ``-eps_c1d`` -- der reine
    Druck endet darum bei ``-eps_c1d``, nicht bei ``-eps_c2d``. Bis
    2026-10-16 stand die Formel dreimal da: im Faecher der Platte, in ihren
    Grenzen und in der Interaktion des gezeichneten Querschnitts.
    """
    return 1.0 - eps_c1d / eps_c2d


#: Die Seite im Notizbuch fuer den Stahl der Handrechnung, der nur Zug traegt.
STAHL_NUR_ZUG = T("Betonstahl nur auf Zug")

#: Die Wörter in den Fällen der Gesetze, in jeder Sprache (:func:`als_text`).
_BRUCHSTAUCHUNG = als_text(T("jenseits der Bruchstauchung"))
_BRUCHDEHNUNG = als_text(T("jenseits der Bruchdehnung"))
_GEBROCHEN = als_text(T("sonst (gebrochen)"))

#: Was jenseits der Bruchstauchung gilt -- als Fall in der Formel der Parabel.
_JENSEITS_BETON = formeltext((r" 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (",
                              _BRUCHSTAUCHUNG, r") \\[1ex]"))


def _gebaut(gesetz, funktion: Funktion) -> None:
    """Legt die Funktion an ein eingefrorenes Gesetz -- einmal, beim Bauen."""
    object.__setattr__(gesetz, "funktion", funktion)


@dataclass(frozen=True)
class Gesetz:
    """
    Was jedes Werkstoffgesetz ist: es rechnet -- ``funktion``, einmal gebaut,
    mit blanken SI-Zahlen --, es heisst wie seine Seite im Notizbuch
    (:attr:`NAME`), und es schreibt sich selbst in eine Herleitung
    (:meth:`protokoll`). ``mittel`` hat nur ein Gesetz, das springt
    (:meth:`Spannungsblock.mittel`).
    """

    #: Die Seite im Notizbuch -- gleich, wer das Gesetz unter welchem Titel
    #: aufschreibt.
    NAME: ClassVar[str] = ""

    #: Wie ein Titel das Gesetz nennt: «Beton, Parabel-Rechteck».
    WORT: ClassVar[str] = ""

    #: Die Normstelle, wo es eine hat.
    REFERENZ: ClassVar[str] = ""

    #: Die Rollen seiner Werte (:data:`Werte`), in der Folge der Angabe.
    ROLLEN: ClassVar[Tuple[str, ...]] = ()

    #: Was die Zeile mit den Werten heisst.
    WERTTITEL: ClassVar[str] = T("Werte des Betons")

    mittel: ClassVar[Optional[Callable[[float, float], float]]] = None

    #: Ob es nur Druck traegt: gedehnt ist seine Spannung null. Die Summe ueber
    #: die Fasern (:meth:`~opencivil.querschnitt.fasern.Faserquerschnitt.kraefte`)
    #: fragt es dann fuer die gezogenen gar nicht erst.
    NUR_DRUCK: ClassVar[bool] = False

    funktion: Funktion = field(init=False, repr=False, compare=False)

    @property
    def fliessbereich(self) -> Optional[Tuple[float, float]]:
        """
        Zwischen welchen Dehnungen das Gesetz elastisch bleibt -- jenseits
        fliesst es: beim Stahl ``±f/E``, beim Holz, das auf Druck plastisch
        rechnet, ``-f_c/E`` bis ohne Grenze. ``None`` bei einem Gesetz, das
        nicht fliesst: der Beton ist von Anfang an nichtlinear, das lineare
        Holz bricht. Danach fragt der Fliessbeginn einer Linie an den Flaechen
        eines Querschnitts (:attr:`~opencivil.querschnitt.interaktion.Richtung.fliessgrenzen`).
        """
        return None

    def spannung(self, eps: float) -> float:
        """Spannung in N/m^2 zur Dehnung ``eps``. Zug positiv."""
        return self.funktion(eps)

    __call__ = spannung

    def formel(self, werte: Werte) -> str:
        """Das Gesetz als Formel, mit den Zeichen von ``werte``."""
        raise NotImplementedError

    def protokoll(self, p: Protokoll, werte: Werte, *, titel: str, basis: str = "") -> None:
        """
        Das Gesetz in die Herleitung, so wie gerechnet wird: die Formel mit den
        Zeichen von ``werte`` und danach diese Werte. ``basis`` ordnet die
        Zwischenwerte zu, wo ein Gesetz welche hat.
        """
        p.ansatz(self.formel(werte), titel=verbunden((titel, self.WORT), ": "), referenz=self.REFERENZ,
                 name=self.NAME)
        p.gleichung(r" \quad ".join(angabe(werte[r]) for r in self.ROLLEN),
                    titel=verbunden((titel, self.WERTTITEL), ": "))


@dataclass(frozen=True)
class Betongesetz(Gesetz):
    """
    Parabel-Rechteck-Beziehung nach SIA 262:2025, 4.2.1.5 (Figur 12) und
    4.2.1.6, Gl. (27). Die Norm schreibt ``zeta`` fuer ``eta``.

    Mit ``eta = |eps| / eps_c1d`` gilt fuer den Druckbereich::

                  k_sigma * eta - eta^2
        sig = f_cd -----------------------      für 0 <= |eps| <= eps_c1d
                  1 + (k_sigma - 2) * eta

        sig = f_cd                              für eps_c1d < |eps| <= eps_c2d

    Jenseits von ``eps_c2d`` null -- siehe Dateikopf.
    """

    NAME = T("Parabel-Rechteck-Beziehung des Betons")
    WORT = T("Beton, Parabel-Rechteck")
    REFERENZ = "SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27)"
    ROLLEN = ("f_c", "eps_c1d", "eps_c2d")
    NUR_DRUCK = True

    f_cd: float
    """Festigkeit in N/m^2 (positiver Betrag) -- je nach Werkstoffsatz
    ``f_cd`` oder ``f_ck``."""

    eps_c1d: float
    """Dehnung am Ende des ansteigenden Astes (positiver Betrag)."""

    eps_c2d: float
    """Bruchdehnung (positiver Betrag)."""

    k_sigma: float
    """Gerechnet wird mit mindestens :data:`K_SIGMA_MIN` -- siehe dort."""

    @classmethod
    def mit_modul(cls, *, f_c: float, E_c: float, eps_c1d: float,
                  eps_c2d: float) -> "Betongesetz":
        """Das Gesetz zum Modul ``E_c`` -- ``k_sigma`` aus :func:`k_sigma`, die eine Stelle."""
        return cls(f_cd=f_c, eps_c1d=eps_c1d, eps_c2d=eps_c2d, k_sigma=k_sigma(E_c, f_c))

    def __post_init__(self) -> None:
        f, e1, grenze = self.f_cd, self.eps_c1d, -(self.eps_c2d + RUNDUNG)
        k = max(K_SIGMA_MIN, self.k_sigma)

        def sigma(eps: float) -> float:
            if eps >= 0.0:
                return 0.0
            if eps < grenze:
                return 0.0
            if eps <= -e1:
                return -f
            eta = -eps / e1
            return -f * (k * eta - eta * eta) / (1.0 + eta * (k - 2.0))
        _gebaut(self, sigma)

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_c"].symbol)

    def protokoll(self, p: Protokoll, werte: Werte, *, titel: str, basis: str = "") -> None:
        """Vorab der Beiwert der Parabel, aus dem Modul ``E_c`` der Werte."""
        p.formel(Zwischenwerte(basis).zahl("k_sigma", r"k_{\sigma}", self.k_sigma, stellen=2),
                 K_SIGMA_LATEX, {"E_c": werte["E_c"], "f_c": werte["f_c"]},
                 titel=T("{titel}: Beiwert der Parabel", titel=titel), name=K_SIGMA_SEITE,
                 referenz="SIA 262:2025, 4.2.1.6, (27); Untergrenze 1 nach Vorgabe")
        super().protokoll(p, werte, titel=titel, basis=basis)

    def latex(self, f: str = "f_{cd}") -> str:
        """Als Formel -- ``f`` ist das Zeichen der Festigkeit, ``f_{ck}`` bei charakteristischen Werten."""
        return formeltext((
            r"\sigma_c(\varepsilon_c) = \begin{cases}"
            rf" -{f} \cdot \dfrac{{k_\sigma\,\eta - \eta^2}}{{1 + (k_\sigma - 2)\,\eta}}"
            r" & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ "
            r"\eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex]"
            rf" -{f} & \varepsilon_{{c1d}} < |\varepsilon_c| \le \varepsilon_{{c2d}} \\[1ex]",
            _JENSEITS_BETON,
            r" 0 & \varepsilon_c > 0 \quad (", als_text(T("Zug, gerissen")), r")"
            r" \end{cases}"))


#: Anteil der Druckzonenhoehe, ueber den der Spannungsblock wirkt. Steht hier
#: und nirgends sonst: die Handrechnung der Platte, ihr Duktilitaetsnachweis,
#: das Diagramm der Werkstoffgesetze und der gezeichnete Querschnitt meinen
#: alle denselben Block.
BLOCKANTEIL = 0.85


@dataclass(frozen=True)
class Spannungsblock(Gesetz):
    """
    Der vereinfachte, rechteckige Spannungsverlauf des Betons.

    Unterhalb von ``(1 - 0.85) * eps_c2d`` keine Spannung, darueber
    durchgehend ``f_cd``. Liegt der gedrueckte Rand bei ``eps_c2d`` -- im
    Bruchzustand --, ist das genau der Block der Hoehe ``0.85 x``, mit dem die
    Handrechnung rechnet. Als Gesetz gilt er auch dort, wo der Rand nicht bei
    ``eps_c2d`` liegt; so setzt ihn die Interaktionslinie des gezeichneten
    Querschnitts ein.

    Der Block steht in SIA 262:2025, 4.2.1.5 mit Figur 12: ein Rechteck der
    Hoehe 0.85·x mit der Spannung f_cd. Die Schwelle ``(1 - 0.85)·eps_c2d``
    bildet ihn nach, wo der Rand ``eps_c2d`` erreicht; dass sie auch bei
    kleinerer Randstauchung gilt (Rand bei 2 ‰: Block 0.74·x), ist eine
    Vorgabe -- die Norm regelt diesen Fall nicht.
    """

    NAME = T("Spannungsblock des Betons")
    WORT = T("Beton, Spannungsblock {BLOCKANTEIL}·x", BLOCKANTEIL=BLOCKANTEIL)
    REFERENZ = "SIA 262:2025, 4.2.1.5, Figur 12"
    ROLLEN = ("f_c", "eps_c2d")
    NUR_DRUCK = True

    f_cd: float
    """Festigkeit des Blocks in N/m^2 (positiver Betrag) -- je nach
    Werkstoffsatz ``f_cd`` oder ``f_ck``."""

    eps_c2d: float
    """Bruchdehnung (positiver Betrag)."""

    def __post_init__(self) -> None:
        f, knick, grenze = self.f_cd, -self.eps_knick, -(self.eps_c2d + RUNDUNG)

        def sigma(eps: float) -> float:
            if eps > knick or eps < grenze:
                return 0.0  # Zug, zu wenig Stauchung fuer den Block, oder zerdrueckt
            return -f
        _gebaut(self, sigma)

    @property
    def eps_knick(self) -> float:
        """Ab dieser Stauchung (Betrag) setzt der Block ein."""
        return (1.0 - BLOCKANTEIL) * self.eps_c2d

    def mittel(self, eps_a: float, eps_b: float) -> float:
        """
        Die mittlere Spannung, wenn die Dehnung linear von ``eps_a`` nach
        ``eps_b`` laeuft -- genau: ``f_cd`` mal der Anteil, der im Block liegt,
        zwischen dem Knick und ``-eps_c2d``.

        Der Block springt. In der Mitte einer Faser gelesen, springt darum auch
        N, sobald eine Faser den Knick ueberschreitet -- am Kastentraeger um
        gut 20 kN --, und keine Ebene trifft N_Ed genau. Ueber die Faser
        gemittelt, waechst N stetig.
        """
        unten, oben = (eps_a, eps_b) if eps_a <= eps_b else (eps_b, eps_a)
        knick = -self.eps_knick
        if oben == unten:
            return self.funktion(unten)
        if oben <= knick and unten >= -(self.eps_c2d + RUNDUNG):
            return -self.f_cd
        von, bis = max(unten, -self.eps_c2d), min(oben, knick)
        if bis <= von:
            return 0.0
        return -self.f_cd * (bis - von) / (oben - unten)

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_c"].symbol)

    def latex(self, f: str = "f_{cd}") -> str:
        """Als Formel -- ``f`` ist das Zeichen der Festigkeit, ``f_{ck}`` bei charakteristischen Werten."""
        return formeltext((
            r"\sigma_c(\varepsilon_c) = \begin{cases}"
            r" 0 & \varepsilon_c > -(1 - " + f"{BLOCKANTEIL}" + r") \cdot \varepsilon_{c2d} \\[1ex]"
            rf" -{f} & -\varepsilon_{{c2d}} \le \varepsilon_c \le -(1 - "
            + f"{BLOCKANTEIL}" + r") \cdot \varepsilon_{c2d}"
            + r" \\[1ex] 0 & \varepsilon_c < -\varepsilon_{c2d} \quad (",
            _BRUCHSTAUCHUNG, r")"
            r" \end{cases}"))


@dataclass(frozen=True)
class Stahlgesetz(Gesetz):
    """
    Bilineare Beziehung nach SIA 262:2025, 4.2.2.2 (Figur 16), ohne
    Verfestigung, wie 4.2.2.5 es zulaesst.

    Zug und Druck werden getrennt begrenzt. Die Norm setzt beide gleich
    (4.2.2.2); ein eigener Stahl darf auf Druck eine andere Fliessgrenze
    haben. Den Stahl, der gedrueckt nichts traegt, rechnet :class:`StahlNurZug`.
    """

    NAME = T("Bilineare Beziehung des Betonstahls")
    WORT = T("Stahl, bilinear")
    REFERENZ = "SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5"
    ROLLEN = ("f_s", "f_s_druck", "E_s", "eps_ud")
    WERTTITEL = T("Werte des Stahls")

    E_s: float
    """Elastizitaetsmodul in N/m^2."""

    f_yd: float
    """Fliessgrenze auf Zug in N/m^2 -- je nach Werkstoffsatz ``f_yd`` oder ``f_yk``."""

    f_yd_druck: float
    """Fliessgrenze auf Druck in N/m^2 (positiver Betrag)."""

    eps_ud: float
    """Grenzdehnung (positiver Betrag)."""

    def __post_init__(self) -> None:
        _gebaut(self, _stahlfunktion(self.E_s, self.f_yd, self.f_yd_druck, self.eps_ud))

    @property
    def eps_yd(self) -> float:
        return self.f_yd / self.E_s

    @property
    def fliessbereich(self) -> Tuple[float, float]:
        """Elastisch bis zu den Plateaus, auf Zug und auf Druck."""
        return -self.f_yd_druck / self.E_s, self.eps_yd

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_s"].symbol, werte["f_s_druck"].symbol)

    def latex(self, zug: str = "f_{yd}", druck: str = "f_{yd}^{-}") -> str:
        """Als Formel -- ``zug`` und ``druck`` sind die Zeichen der Plateaus."""
        return formeltext((
            r"\sigma_s(\varepsilon_s) = \begin{cases}"
            rf" \min(E_s\,\varepsilon_s;\ {zug}) & 0 \le \varepsilon_s \le \varepsilon_{{ud}} \\[1ex]"
            rf" \max(E_s\,\varepsilon_s;\ -{druck}) & -\varepsilon_{{ud}} \le \varepsilon_s < 0"
            r" \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (", _BRUCHDEHNUNG, r")"
            r" \end{cases}"))


@dataclass(frozen=True)
class StahlNurZug(Stahlgesetz):
    """
    Der Stahl der Handrechnung: gedrueckt traegt er nichts -- so laesst sie
    die Druckbewehrung weg. Er hat seine eigene Seite, keine Normstelle und
    kein Plateau auf Druck. Bis 2026-11-10 war er ein Schalter ``nur_zug``
    am :class:`Stahlgesetz`, nach dem sechs Stellen fragten.
    """

    NAME = STAHL_NUR_ZUG
    WORT = T("Stahl, nur auf Zug")
    REFERENZ = ""
    ROLLEN = ("f_s", "E_s", "eps_ud")

    @classmethod
    def aus(cls, stahl: Stahlgesetz) -> "StahlNurZug":
        """Derselbe Stahl, nur auf Zug."""
        return cls(E_s=stahl.E_s, f_yd=stahl.f_yd, f_yd_druck=stahl.f_yd_druck,
                   eps_ud=stahl.eps_ud)

    def __post_init__(self) -> None:
        E_s, f, grenze = self.E_s, self.f_yd, self.eps_ud + RUNDUNG

        def sigma_zug(eps: float) -> float:
            if eps <= 0.0 or eps > grenze:
                return 0.0
            return min(eps * E_s, f)
        _gebaut(self, sigma_zug)

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_s"].symbol)

    def latex(self, zug: str = "f_{yd}", druck: str = "") -> str:
        """Als Formel -- ``zug`` ist das Zeichen des Plateaus; ein Druckplateau gibt es nicht."""
        return formeltext((
            r"\sigma_s(\varepsilon_s) = \begin{cases}"
            rf" \min(E_s\,\varepsilon_s;\ {zug}) & 0 < \varepsilon_s \le \varepsilon_{{ud}} \\[1ex]"
            r" 0 & \varepsilon_s \le 0 \quad (", als_text(T("gedrückt: weggelassen")), r")"
            r" \\[1ex] 0 & \varepsilon_s > \varepsilon_{ud} \quad (", _BRUCHDEHNUNG, r")"
            r" \end{cases}"))


@dataclass(frozen=True)
class Baustahlgesetz(Stahlgesetz):
    """
    Baustahl, elastisch -- ideal plastisch und in Zug und Druck gleich: mit
    ``E_a`` bis zur Streckgrenze, dann waagrecht bis zur Grenzdehnung. SIA
    263:2013 nennt die Kennwerte (3.2.2.1, Tabelle 1) und den Bemessungswert
    (4.1.1), keine Linie; die Grenzdehnung ist nach Vorgabe, nicht
    nachgeschlagen (:data:`~opencivil.material.baustahl.DUKTILITAET`).
    """

    NAME = T("Elastisch-plastische Beziehung des Baustahls")
    WORT = T("Baustahl, elastisch-plastisch")
    REFERENZ = "SIA 263:2013, 3.2.2.1; 4.1.1 – die Grenzdehnung nach Vorgabe"
    ROLLEN = ("f_s", "E_s", "eps_ud")

    @classmethod
    def gleich(cls, E_a: float, f_yd: float, eps_ud: float) -> "Baustahlgesetz":
        """In Zug und Druck dieselbe Streckgrenze ``f_yd`` (in N/m^2)."""
        return cls(E_s=E_a, f_yd=f_yd, f_yd_druck=f_yd, eps_ud=eps_ud)

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_s"].symbol)

    def latex(self, zug: str = "f_{yd}", druck: str = "") -> str:
        """Als Formel -- ``zug`` ist das Zeichen der Streckgrenze, auf Druck dieselbe."""
        return formeltext((
            r"\sigma_a(\varepsilon_a) = \begin{cases}"
            rf" \operatorname{{sgn}}(\varepsilon_a) \cdot \min(E_a\,|\varepsilon_a|;\ {zug})"
            r" & |\varepsilon_a| \le \varepsilon_{ud} \\[1ex]"
            r" 0 & |\varepsilon_a| > \varepsilon_{ud} \quad (",
            als_text(T("jenseits der Grenzdehnung")), r")"
            r" \end{cases}"))


class Profilblechgesetz(Baustahlgesetz):
    """
    Profilblechstahl nach SIA 264:2014 wie der Baustahl: elastisch -- ideal
    plastisch, in Zug und Druck gleich, mit ``f_ypd = f_yp/γ_ap`` (4.1.3,
    (1)). Die Grenzdehnung ist nach Vorgabe, nicht nachgeschlagen
    (:mod:`opencivil.material.profilblech`).
    """

    NAME = T("Elastisch-plastische Beziehung des Profilblechstahls")
    WORT = T("Profilblechstahl, elastisch-plastisch")
    REFERENZ = "SIA 264:2014, 3.1.1; 4.1.3 – die Grenzdehnung nach Vorgabe"


@dataclass(frozen=True)
class Spannstahlgesetz(Gesetz):
    """
    Spannstahl nach SIA 262:2025, Figur 17: mit ``E_p`` bis zur Fliessgrenze,
    dann waagrecht bis ``eps_ud`` -- ohne die Verfestigung, die 4.2.3.6
    zuliesse, ideal plastisch wie 4.2.3.5. Die Figur zeigt nur den Zug
    (4.2.3.3); gedrueckt traegt der Spannstahl hier nichts -- nach Vorgabe,
    nicht nachgeschlagen. Ein vorgespanntes Glied kommt dort nie hin: seine
    Vordehnung ist groesser als jede Stauchung des Betons.

    ``E_p`` ist der Modul des Erzeugnisses: 200 GPa fuer Draehte und Staebe,
    195 GPa fuer Litzen (3.3.2.4).
    """

    NAME = T("Bilineare Beziehung des Spannstahls")
    WORT = T("Spannstahl, bilinear")
    REFERENZ = "SIA 262:2025, 4.2.3.3, Figur 17; 4.2.3.5"
    ROLLEN = ("f_p", "E_p", "eps_ud")
    WERTTITEL = T("Werte des Spannstahls")

    E_p: float
    """Elastizitaetsmodul in N/m^2."""

    f_pd: float
    """Fliessgrenze in N/m^2 -- je nach Werkstoffsatz ``f_pd`` oder ``f_p0.1k``."""

    eps_ud: float
    """Bruchdehnung, positiv."""

    def __post_init__(self) -> None:
        E_p, f, grenze = self.E_p, self.f_pd, self.eps_ud + RUNDUNG

        def sigma_zug(eps: float) -> float:
            if eps <= 0.0 or eps > grenze:
                return 0.0
            return min(eps * E_p, f)
        _gebaut(self, sigma_zug)

    @property
    def eps_pd(self) -> float:
        """Wo das Fliessen beginnt."""
        return self.f_pd / self.E_p

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_p"].symbol)

    def latex(self, zug: str = "f_{pd}") -> str:
        """Als Formel -- ``zug`` ist das Zeichen der Fliessgrenze."""
        return formeltext((
            r"\sigma_p(\varepsilon_p) = \begin{cases}"
            rf" \min(E_p\,\varepsilon_p;\ {zug}) & 0 < \varepsilon_p \le \varepsilon_{{ud}} \\[1ex]"
            r" 0 & \varepsilon_p \le 0 \quad (", als_text(T("gedrückt: trägt nicht")), r")"
            r" \\[1ex] 0 & \varepsilon_p > \varepsilon_{ud} \quad (", _BRUCHDEHNUNG, r")"
            r" \end{cases}"))


@dataclass(frozen=True)
class Holzgesetz(Gesetz):
    """
    Holz nach SIA 265:2012, 3.1.2.1: linear bis zum Bruch -- auf Zug bis
    ``f_t``, auf Druck bis ``f_c``, beides in Faserrichtung; jenseits traegt
    es nichts mehr. Die Werte sind Bemessungswerte der Tabellen 6 und 7.
    """

    NAME = T("Lineare Beziehung des Holzes")
    WORT = T("Holz, linear")
    REFERENZ = "SIA 265:2012, 3.1.2.1"
    ROLLEN = ("f_t", "f_c", "E")
    WERTTITEL = T("Werte des Holzes")

    E: float
    """Elastizitaetsmodul in Faserrichtung, in N/m^2."""

    f_t: float
    """Zugfestigkeit in Faserrichtung, in N/m^2, positiv."""

    f_c: float
    """Druckfestigkeit in Faserrichtung, in N/m^2, positiv."""

    def __post_init__(self) -> None:
        E = self.E
        zug, druck = self.eps_t + RUNDUNG, -(self.eps_c + RUNDUNG)

        def sigma(eps: float) -> float:
            if eps > zug or eps < druck:
                return 0.0
            return E * eps
        _gebaut(self, sigma)

    @property
    def eps_t(self) -> float:
        """Wo es auf Zug bricht."""
        return self.f_t / self.E

    @property
    def eps_c(self) -> float:
        """Wo es auf Druck die Festigkeit erreicht, positiv."""
        return self.f_c / self.E

    @property
    def grenzstauchung(self) -> float:
        """Bis wohin es auf Druck traegt, positiv: linear bis zur Festigkeit, ``eps_c``."""
        return self.eps_c

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_t"].symbol, werte["f_c"].symbol, werte["E"].symbol)

    def latex(self, f_t: str = "f_{t,0,d}", f_c: str = "f_{c,0,d}", E: str = "E_{0,mean}") -> str:
        """Als Formel, mit den Zeichen der Festigkeiten und des Moduls."""
        return formeltext((
            r"\sigma(\varepsilon) = \begin{cases}"
            rf" {E}\,\varepsilon & -\frac{{{f_c}}}{{{E}}} \le \varepsilon \le \frac{{{f_t}}}{{{E}}}"
            r" \\[1ex] 0 & ", _GEBROCHEN, r" \end{cases}"))


@dataclass(frozen=True)
class HolzPlastisch(Holzgesetz):
    """
    Holz, auf Druck elastisch-plastisch (SIA 265:2012, 3.1.2.2): bei ``f_c``
    waagrecht weiter bis ``eps_cu``; auf Zug linear bis zum Bruch wie
    :class:`Holzgesetz`. Die Grenzstauchung ist nach Vorgabe, nicht
    nachgeschlagen (:data:`~opencivil.material.holz.STAUCHBARKEIT`).
    """

    NAME = T("Elastisch-plastische Beziehung des Holzes")
    WORT = T("Holz, auf Druck elastisch-plastisch")
    REFERENZ = "SIA 265:2012, 3.1.2.2 – die Grenzstauchung nach Vorgabe"
    ROLLEN = ("f_t", "f_c", "E", "eps_cu")

    eps_cu: float
    """Grenzstauchung, positiv."""

    @property
    def grenzstauchung(self) -> float:
        """Bis wohin es auf Druck traegt: bis zur Grenzstauchung ``eps_cu``."""
        return self.eps_cu

    @property
    def fliessbereich(self) -> Tuple[float, float]:
        """Elastisch bis zur Festigkeit auf Druck; auf Zug bricht es, ohne zu fliessen."""
        return -self.eps_c, math.inf

    def __post_init__(self) -> None:
        E, f_c = self.E, self.f_c
        zug, fliessen = self.eps_t + RUNDUNG, -self.eps_c
        grenze = -(self.eps_cu + RUNDUNG)

        def sigma(eps: float) -> float:
            if eps > zug or eps < grenze:
                return 0.0
            if eps < fliessen:
                return -f_c
            return E * eps
        _gebaut(self, sigma)

    def formel(self, werte: Werte) -> str:
        return self.latex(werte["f_t"].symbol, werte["f_c"].symbol, werte["E"].symbol,
                          werte["eps_cu"].symbol)

    def latex(self, f_t: str = "f_{t,0,d}", f_c: str = "f_{c,0,d}", E: str = "E_{0,mean}",
              eps_cu: str = r"\varepsilon_{cu}") -> str:
        """Als Formel -- wie :meth:`Holzgesetz.latex`, mit der Grenzstauchung."""
        return formeltext((
            r"\sigma(\varepsilon) = \begin{cases}"
            rf" \max({E}\,\varepsilon;\ -{f_c}) & -{eps_cu} \le \varepsilon \le \frac{{{f_t}}}{{{E}}}"
            r" \\[1ex] 0 & ", _GEBROCHEN, r" \end{cases}"))


def _stahlfunktion(E_s: float, f: float, f_druck: float, eps_ud: float) -> Funktion:
    """
    Die Funktion des Stahls, je Fall eine eigene: in der Schleife entscheidet
    sie nichts, was schon beim Bauen feststeht. Sind beide Plateaus gleich --
    bei den Normsorten --, rechnet sie mit dem Betrag.
    """
    grenze = eps_ud + RUNDUNG
    if f_druck == f:
        def sigma(eps: float) -> float:
            if abs(eps) > grenze:
                return 0.0
            return math.copysign(min(abs(eps) * E_s, f), eps)
        return sigma

    def sigma_getrennt(eps: float) -> float:
        if abs(eps) > grenze:
            return 0.0
        if eps >= 0.0:
            return min(eps * E_s, f)
        return -min(-eps * E_s, f_druck)
    return sigma_getrennt


@dataclass(frozen=True)
class BetonUngerissen(Gesetz):
    """
    Beton linear in beiden Richtungen -- der ungerissene Vergleichszustand.

    Ohne Abminderung im Zug und ohne Abbruch bei ``f_ct``. Das ist Absicht:
    gebraucht wird die *Steifigkeit* des ungerissenen Querschnitts, und wo er
    reisst, sagt das Rissmoment -- oberhalb davon gilt die Linie gerissen,
    dieser Zustand steht dort nur noch zum Vergleich. Ein Gesetz, das bei
    ``f_ct`` abfiele, waere ausserdem nicht mehr monoton, und die Bisektion
    des Loesers braucht Monotonie.
    """

    NAME = T("Beton ungerissen, in Druck und Zug")
    WORT = T("Beton, linear in Druck und Zug")
    REFERENZ = "SIA 262:2025, 4.1.4.1.4"
    ROLLEN = ("E_c",)

    E_c: float

    def __post_init__(self) -> None:
        E_c = self.E_c

        def sigma(eps: float) -> float:
            return E_c * eps
        _gebaut(self, sigma)

    def formel(self, werte: Werte) -> str:
        return self.latex(E=werte["E_c"].symbol)

    def latex(self, E: str = "E_{c,eff}") -> str:
        """Als Formel -- ``E`` ist der Modul."""
        return rf"\sigma_c = {E} \cdot \varepsilon_c"


@dataclass(frozen=True)
class Dehnungsebene:
    """
    Eine ebene Dehnungsverteilung ueber die Querschnittshoehe.

    Die Bernoulli-Hypothese steckt genau hier: die Dehnung ist linear ueber z.
    ``z`` wird von der Oberkante nach unten gemessen.
    """

    eps_oben: float
    """Dehnung an der Oberkante (z = 0)."""

    eps_unten: float
    """Dehnung an der Unterkante (z = h)."""

    h: float
    """Querschnittshoehe in m."""

    @classmethod
    def durch_zwei_punkte(
        cls, eps_a: float, z_a: float, eps_b: float, z_b: float, h: float
    ) -> "Dehnungsebene":
        """Legt die Ebene durch zwei Dehnungspunkte -- so wird der Fächer aufgebaut."""
        if z_a == z_b:
            raise ValueError("Zwei Punkte auf gleicher Höhe legen keine Ebene fest.")
        steigung = (eps_b - eps_a) / (z_b - z_a)
        return cls(
            eps_oben=eps_a + steigung * (0.0 - z_a),
            eps_unten=eps_a + steigung * (h - z_a),
            h=h,
        )

    def bei(self, z: float) -> float:
        """Dehnung auf der Hoehe ``z`` (von Oberkante nach unten)."""
        return self.eps_oben + (self.eps_unten - self.eps_oben) * (z / self.h)

    @property
    def kruemmung(self) -> float:
        """Kruemmung in 1/m."""
        return (self.eps_unten - self.eps_oben) / self.h

    @property
    def nulllinie(self) -> float:
        """
        Lage der Nulllinie in m von der Oberkante.

        Bei reiner Zug- oder Druckbeanspruchung gibt es keine -- dann ist das
        Ergebnis unendlich, was die Auswertung sauber ueberspringt.
        """
        if self.eps_unten == self.eps_oben:
            return float("inf")
        return -self.eps_oben * self.h / (self.eps_unten - self.eps_oben)
