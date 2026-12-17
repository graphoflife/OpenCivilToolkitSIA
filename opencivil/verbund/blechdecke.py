"""
opencivil/verbund/blechdecke.py -- Blechverbunddecken nach SIA 264:2014, 5.4.

VERANTWORTUNG:
Was eine Blechverbunddecke traegt, ohne Rechenwerk und ohne Herleitung, in N,
mm und N/mm² -- die Herleitung schreiben ihre Kennzahlen und Nachweise
(:mod:`opencivil.nachweis.qa_blechverbund`), die Form des Blechs kennt
:mod:`opencivil.querschnitt.profilblech`:

* die Biegung plastisch wie im Verbundtraeger (5.4.3.2; 5.1.2.1), unter
  negativem Moment ohne das Blech (:func:`plastisch`);
* die Querkraft (5.4.3.3, (26)): ``v_Rd = k_d·τ_cd·d_p·b_0/b_s`` je Breite,
  mit ``k_d = 0.8`` bis ``d_p = 150 mm`` (:func:`querkraft`). Darueber
  verweist die Norm auf SIA 262; das rechnet das Werkzeug fuer die Decke
  nicht, und die Zeile bleibt grau;
* der Laengsschub nach der m-k-Methode (5.4.3.5, (28)) mit seinen Angaben
  (:class:`Laengsschub`, :func:`laengsschub`): die Beiwerte ``m`` und ``k``
  aus Versuchen -- dem Datenblatt des Blechs --, die Spannweite ``L``, ob
  das Feld ein Einfeld, ein End- oder ein Innenfeld ist, und wie die Last
  steht;
* die Schlankheit ``L/d_p``: bis 26 muss die Durchbiegung nicht gerechnet
  werden (5.4.4.3).

DIE SCHUBLAENGE (5.4.3.5):
Bei gleichmaessiger Last ueber die ganze Spannweite ``L/4``; bei zwei
gleichen Einzellasten, symmetrisch im Feld, der Abstand ``a`` der Last vom
naechsten Auflager. In einer durchlaufenden Decke gilt fuer ``L`` die
Spannweite des gleichwertigen Einfelds: ``0.9 L`` im Endfeld, ``0.8 L`` im
Innenfeld. Der Abstand ``a`` bleibt, wie eingegeben (nach Vorgabe, nicht
nachgeschlagen: die Norm sagt nicht, ob er im Ersatzfeld kuerzer wird).
Andere Lasten verlangen Versuche oder Naeherungen; das Werkzeug kennt nur
die beiden.

γ_v BLEIBT:
Wie beim Kopfbolzenduebel rechnet (28) auch mit charakteristischen Werten
mit ``γ_v = 1.25`` (:data:`~opencivil.verbund.duebel.GAMMA_V`; nach
Vorgabe, nicht nachgeschlagen).

DIE BREITE:
Der Querschnitt ist so breit, wie die Decke gezeichnet ist: ``b = n·b_s``.
Die Schnittgroessen eines Lastfalls gelten fuer diese Breite, wie jede
Einwirkung der Querschnittsanalyse.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

from opencivil.core.sprache import T, aufgezaehlt
from opencivil.core.wahl import Wahl
from opencivil.material.basis import Baustoffart
from opencivil.querschnitt.biegung import EINACHSIG
from opencivil.querschnitt.geometrie import Punkt
from opencivil.querschnitt.plastisch import Starrplastisch, Zustand
from opencivil.verbund.duebel import GAMMA_V
from opencivil.verbund.querschnitt import Verbundquerschnitt

REFERENZ_FORM = "SIA 264:2014, Figur 18"
#: ``d_p`` reicht in Figur 9 von der Oberkante bis zur Achse des Blechs.
REFERENZ_STATISCHE_HOEHE = "SIA 264:2014, 5.4.3.3; Figur 9"
REFERENZ_BIEGUNG = "SIA 264:2014, 5.4.3.2; 5.1.2.1"
REFERENZ_QUERKRAFT = "SIA 264:2014, 5.4.3.3, (26); Figur 18"
REFERENZ_LAENGSSCHUB = "SIA 264:2014, 5.4.3.5, (28)"
REFERENZ_SCHUBLAENGE = "SIA 264:2014, 5.4.3.5"
REFERENZ_SCHLANKHEIT = "SIA 264:2014, 5.4.4.3"
REFERENZ_EINACHSIG = "SIA 264:2014, 5.4.1.1"

#: Der Beiwert von (26) -- und bis zu welcher statischen Hoehe in mm er gilt.
K_D = 0.8
D_P_BIS = 150.0

#: Bis zu welchem ``L/d_p`` die Durchbiegung nicht gerechnet werden muss (5.4.4.3).
SCHLANKHEIT = 26.0

#: Was (28) ausser dem Querschnitt braucht, je Zeichen in Worten -- fuer die
#: Saetze, die sagen, was davon fehlt (:attr:`Laengsschub.fehlt`).
ANGABEN = {"m": T("der Beiwert m"), "k": T("der Beiwert k"), "L": T("die Spannweite L"),
           "a": T("der Abstand a der Last vom Auflager")}


class Feld(Wahl):
    """Wo das Feld der Decke liegt -- danach die Spannweite fuer den Laengsschub."""

    EINFELD = "einfeld"
    ENDFELD = "endfeld"
    INNENFELD = "innenfeld"

    @property
    def faktor(self) -> float:
        """Die Spannweite des gleichwertigen Einfelds, als Teil von ``L`` (5.4.3.5)."""
        return {Feld.EINFELD: 1.0, Feld.ENDFELD: 0.9, Feld.INNENFELD: 0.8}[self]

    @property
    def beschriftung(self) -> str:
        return {Feld.EINFELD: T("Einfeld"), Feld.ENDFELD: T("Endfeld"),
                Feld.INNENFELD: T("Innenfeld")}[self]

    @property
    def erklaerung(self) -> str:
        return {
            Feld.EINFELD: T("Einfeld auf zwei Auflagern: gerechnet wird mit der Spannweite L."),
            Feld.ENDFELD: T("Endfeld einer durchlaufenden Decke: gerechnet wird mit 0.9 L."),
            Feld.INNENFELD: T("Innenfeld einer durchlaufenden Decke: gerechnet wird mit 0.8 L."),
        }[self]


class Belastung(Wahl):
    """Wie die Last auf dem Feld steht -- danach die Schublaenge ``L_s``."""

    GLEICHMAESSIG = "gleichmaessig"
    EINZELLASTEN = "einzellasten"

    @property
    def beschriftung(self) -> str:
        return {Belastung.GLEICHMAESSIG: T("gleichmässig"),
                Belastung.EINZELLASTEN: T("zwei Einzellasten")}[self]

    @property
    def mit_abstand(self) -> bool:
        """Ob die Schublaenge der Abstand ``a`` der Last ist -- sonst kommt sie aus ``L``."""
        return self is Belastung.EINZELLASTEN

    @property
    def erklaerung(self) -> str:
        return {
            Belastung.GLEICHMAESSIG:
                T("Gleichmässig über die ganze Spannweite verteilt: die Schublänge ist L/4."),
            Belastung.EINZELLASTEN:
                T("Zwei gleiche Einzellasten, symmetrisch im Feld: die Schublänge ist ihr Abstand"
                  " a vom nächsten Auflager."),
        }[self]


@dataclass(frozen=True)
class Laengsschub:
    """
    Was (28) ausser dem Querschnitt braucht -- siehe Dateikopf. ``m`` und
    ``k`` in N/mm², ``L`` und ``a`` in m, wie eingegeben; ``None``, solange
    eine Angabe fehlt.
    """

    m: Optional[float]
    k: Optional[float]
    L: Optional[float]
    feld: Feld = Feld.EINFELD
    last: Belastung = Belastung.GLEICHMAESSIG
    a: Optional[float] = None

    @property
    def L_ersatz(self) -> Optional[float]:
        """Die Spannweite des gleichwertigen Einfelds in m -- ``None`` ohne ``L``."""
        return None if self.L is None else self.feld.faktor * self.L

    @property
    def L_s(self) -> Optional[float]:
        """Die Schublaenge in mm -- ``None``, solange fehlt, woraus sie kommt."""
        if self.last.mit_abstand:
            return None if self.a is None else self.a * 1e3
        return None if self.L_ersatz is None else self.L_ersatz * 1e3 / 4.0

    @property
    def fehlt(self) -> List[str]:
        """Die Zeichen dessen, was (28) noch fehlt, «m», «L» -- leer, wenn er rechnen kann."""
        angaben = {"m": self.m, "k": self.k, **({"a": self.a} if self.last.mit_abstand
                                                 else {"L": self.L})}
        return [zeichen for zeichen, wert in angaben.items() if wert is None]

    @property
    def fehlt_in_worten(self) -> str:
        """Dasselbe im Satz: «der Beiwert m und die Spannweite L» -- leer, wenn nichts fehlt."""
        return aufgezaehlt([ANGABEN[z] for z in self.fehlt]) if self.fehlt else ""

    @property
    def fehlt_kurz(self) -> str:
        """Dasselbe fuer die Kachel: «m und k fehlen», «L fehlt» -- leer, wenn nichts fehlt."""
        fehlt = self.fehlt
        if not fehlt:
            return ""
        return T("{angaben} {n:fehlt|fehlen}", angaben=aufgezaehlt(fehlt), n=len(fehlt))


def plastisch(verbund: Verbundquerschnitt, zug: Sequence[float], druck: Sequence[float],
              N: float, M_y: float, bezug: Punkt) -> Tuple[Starrplastisch, Optional[Zustand]]:
    """
    Die Decke starr-plastisch bei ``N`` in N und ``M_y`` in N·mm, einachsig um
    y (5.4.1.1): je Gruppe mit ``zug`` und ``druck`` -- unter negativem
    Moment zaehlt das Blech auch gezogen nicht (5.4.3.2). Dazu der Zustand,
    dessen Moment die Seite von ``M_y`` zieht; ``None``, wo ``N`` jenseits
    dessen liegt, was die Decke ganz gezogen oder ganz gedrueckt traegt.
    """
    if M_y < 0.0:
        zug = [0.0 if verbund.art(g) is Baustoffart.PROFILBLECH else z for g, z in enumerate(zug)]
    starr = verbund.starr(zug, druck)
    return starr, starr.zustand(N, M_y, 0.0, bezug, EINACHSIG.neigung(M_y))


def querkraft(tau_cd: float, d_p: float, b_0: float, b_s: float) -> float:
    """(26): was die Decke je mm Breite an Querkraft traegt, in N/mm -- ``τ_cd`` in N/mm²."""
    return K_D * tau_cd * d_p * b_0 / b_s


def laengsschub(b: float, d_p: float, A_p: float, L_s: float, m: float, k: float) -> float:
    """(28): der Laengsschubwiderstand in N -- ``A_p`` die Flaeche des Blechs ueber ``b``."""
    return b * d_p * (m * A_p / (b * L_s) + k) / GAMMA_V
