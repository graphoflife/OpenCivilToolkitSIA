"""
opencivil/stabwerk/art.py -- eben oder im Raum: was die beiden Balkensysteme unterscheidet.

VERANTWORTUNG:
Der Rechenkern (:mod:`~opencivil.stabwerk.system`) rechnet jedes System im
Raum. Was ein ebenes von einem raeumlichen unterscheidet, steht hier, je
einmal in einer :class:`Art` (:data:`EBENE`, :data:`RAUM`) -- wie seine
Achsen und Groessen heissen und was seine Herleitung anders sagt
(:mod:`~opencivil.stabwerk.herleitung`, eine fuer beide). Wie aus einem
ebenen System eines im Raum wird, sagt die Ebene selbst
(:func:`~opencivil.stabwerk.eben.im_raum`). Bis 2026-12-11 standen die
Namen der Ebene in Verlauf und Herleitung, und das 3D-Balkensystem hatte
eine eigene Herleitung.

DIE EBENE:
Ein ebenes System liegt in der x-z-Ebene und bleibt darin. Ein Ort
verschiebt sich nur in x und z und dreht sich nur um ``-y``, im
Gegenuhrzeigersinn; ein Stab biegt sich nur in dieser Ebene und traegt
keine Torsion. Seine Achse y ist ``-y`` des Systems, z zeigt zur
gestrichelten Faser (:func:`~opencivil.stabwerk.raumstab.achsen_eben`):
``N``, ``V_z`` und ``M_y`` sind damit ``N``, ``V`` und ``M`` von Hand
(:attr:`Art.felder`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, Callable, Mapping, Sequence, Tuple, TypeVar

from opencivil.core.sprache import T
from opencivil.stabwerk import eben
from opencivil.stabwerk import raumstab as st3
from opencivil.stabwerk import stab as st
from opencivil.stabwerk.modell import Stab, System
from opencivil.stabwerk.raum import ACHSEN, Vektor, skalar
from opencivil.stabwerk.stabquerschnitt import KOPPLUNG
from opencivil.stabwerk.verlauf import SCHNITTGROESSEN

if TYPE_CHECKING:
    from opencivil.core.protokoll import Protokoll

#: Was der Kern je Ort oder Lager abgibt: Verschiebungen, dann Drehungen -- oder Kraefte, dann Momente.
Werte = Tuple[float, ...]

Achswert = TypeVar("Achswert")


@dataclass(frozen=True)
class Ansatz:
    """Eine Formel der Herleitung: Titel, Name im Verzeichnis -- und wo noetig ein Satz danach."""

    latex: str
    titel: str
    name: str
    satz: str = ""

    def schreiben(self, p: Protokoll) -> None:
        """
        Die Formel ins Protokoll, ihr Satz dahinter. Hier, nicht in der
        Herleitung: die Formelsammlung nennt als Ort, wer schreibt -- so
        zeigt sie auf dieses Modul, wo die Formeln der beiden Arten stehen.
        """
        p.ansatz(self.latex, titel=self.titel, name=self.name)
        if self.satz:
            p.text(self.satz)


@dataclass(frozen=True)
class Saetze:
    """Was die Herleitung (:mod:`~opencivil.stabwerk.herleitung`) je Art anders sagt."""

    annahme: str
    """Was Steifigkeit und Gleichgewicht annehmen."""

    durchbiegung: str
    """Was die Durchbiegung ist -- und was sie nicht ist."""

    stab: Tuple[Ansatz, ...]
    """Der Stab in seinen Achsen und seine Drehung in die des Systems."""

    bettung: str
    """Der Titel der Bettung."""

    lasten: str
    """Der Titel der arbeitsgleichen Knotenkraefte."""

    gelenk: str
    """Was ein Gelenk am Stabende loest."""

    unbestimmt: str
    """Warum eine Drehung gestrichen ist -- nach der Liste der Knoten."""

    staebe_mit_matrix: int
    """Bis zu so vielen Teilstaeben steht die Matrix jedes einzelnen mit Zahlen da."""

    stabmatrix: Callable[[Any], Any]
    """Die Matrix eines Teilstabs, wie sie dasteht -- aus der des Kerns, 12 × 12."""

    verlauf: Tuple[Ansatz, ...]
    """Schnittgroessen und Biegelinie laengs des Stabs."""


@dataclass(frozen=True)
class Art:
    """Was ein ebenes System von einem im Raum unterscheidet -- siehe Dateikopf."""

    verschiebungen: Tuple[Tuple[str, Vektor], ...]
    """
    Die Achsen des Systems, entlang derer sich ein Ort verschieben kann, mit
    Namen -- in der Folge der Ergebnisse.
    """

    drehungen: Tuple[Tuple[str, Vektor], ...]
    """Die Achsen, um die er sich drehen kann -- in der Ebene eine ohne Namen, ``-y``."""

    raeumlich: bool
    """
    Ob ein Stab sich auch in seiner x-y-Ebene biegt und Torsion traegt -- dann
    stehen in der Herleitung die beiden Enden eines Stabs je in einer Zeile.
    """

    steifigkeiten: Tuple[str, ...]
    """Die Steifigkeiten, die ein tragender Stab braucht -- Felder seines Modells."""

    ohne_steifigkeit: str
    """Was die Meldung sagt, wenn eine davon nicht groesser als null ist."""

    gelenk: str
    """Wie die Drehung eines Stabendes am Gelenk heisst -- mit ``{stab}``, ``{ende}`` und ``{achse}``."""

    achsen: Callable[[Any, Any, float], Tuple[float, Tuple[Vektor, Vektor, Vektor]]]
    """Laenge und Achsen eines Stabs von ``a`` nach ``b`` mit seinem Drehwinkel."""

    im_raum: Callable[[Any], System]
    """Ein System dieser Art als eines im Raum."""

    schnittgroessen: Tuple[str, ...]
    """Wie die Schnittgroessen eines Stabs heissen."""

    durchbiegungen: Tuple[str, ...]
    """Wie seine Durchbiegungen heissen."""

    stabwinkel: Tuple[str, Callable[[Stab, Vektor], float]]
    """
    Welcher Winkel eines Stabs in der Tabelle der Stäbe steht: sein Zeichen
    und wie er aus dem Stab und seiner Richtung folgt, in rad.
    """

    linienlager: Tuple[Tuple[str, str], ...]
    """Je Richtung eines Linienlagers ihr Wort und das Feld des Stabs."""

    saetze: Saetze
    """Was die Herleitung anders sagt."""

    felder: Mapping[str, str] = field(default_factory=dict, hash=False)
    """
    Je Zeichen sein Feld im Raum, wo es anders heisst -- im Verlauf eines
    Stabs (:mod:`~opencivil.stabwerk.verlauf`) und am Stab.
    """

    def feld(self, zeichen: str) -> str:
        """Das Feld im Raum, das so heisst."""
        return self.felder.get(zeichen, zeichen)

    def werte(self, kraft: Sequence[float], moment: Sequence[float]) -> Werte:
        """Eine Verschiebung und eine Drehung -- oder Kraft und Moment -- in den Achsen der Art."""
        return (tuple(skalar(kraft, a) for _, a in self.verschiebungen)
                + tuple(skalar(moment, a) for _, a in self.drehungen))

    def je_achse(self, verschiebungen: Sequence[Achswert],
                 drehungen: Sequence[Achswert]) -> Tuple[Achswert, ...]:
        """
        Was je Achse des Systems gilt -- etwa die Halte eines Lagers --, in
        den Achsen der Art.
        """
        return (tuple(verschiebungen[_index(a)] for _, a in self.verschiebungen)
                + tuple(drehungen[_index(a)] for _, a in self.drehungen))

    @property
    def lagerkraefte(self) -> Tuple[Tuple[str, str], ...]:
        """Die Werte einer Lagerkraft, in der Folge des Rechenkerns: Zeichen und Einheit."""
        return (tuple((f"R_{n}", "kN") for n, _ in self.verschiebungen)
                + tuple((f"M_{n}" if n else "M", "kNm") for n, _ in self.drehungen))

    @property
    def summen(self) -> Tuple[Tuple[str, str], ...]:
        """Die Summen der Gleichgewichtsprobe -- Momente um den Ursprung --, Zeichen und Einheit."""
        return (tuple((rf"\sum F_{n}", "kN") for n, _ in self.verschiebungen)
                + tuple((rf"\sum M_{n or '0'}", "kNm") for n, _ in self.drehungen))


def drehzeichen(achse: str) -> str:
    """Wie die Drehung um eine Achse der Art heisst: ``φ_x`` -- in der Ebene ``φ``."""
    return rf"\varphi_{achse}" if achse else r"\varphi"


def _index(achse: Vektor) -> int:
    """Die Achse des Systems, auf der eine Achse der Art liegt."""
    return next(i for i, a in enumerate(achse) if a)


#: Ein System im Raum.
RAUM = Art(
    verschiebungen=tuple(zip("xyz", ACHSEN)),
    drehungen=tuple(zip("xyz", ACHSEN)),
    raeumlich=True,
    steifigkeiten=("EA", "EI_y", "EI_z", "GI_T"),
    ohne_steifigkeit=T("Dehn-, Biege- und Torsionssteifigkeit müssen grösser als null sein."),
    gelenk="θ_{achse}({stab}, {ende})",
    achsen=st3.achsen,
    im_raum=lambda system: system,
    schnittgroessen=SCHNITTGROESSEN,
    durchbiegungen=("f_y", "f_z"),
    stabwinkel=(r"\beta", lambda stab, richtung: stab.drehung),
    linienlager=((T("quer y"), "quer_y"), (T("quer z"), "quer_z"), (T("längs"), "laengs")),
    saetze=Saetze(
        annahme=(
            T("Steifigkeit: E_cm und G_cm des Betons, E_a und G_a des Baustahls oder E und G "
              "eines eigenen Materials, am ungerissenen Querschnitt ohne Bewehrung und ohne "
              "Schubverformung. Bei einem Querschnitt aus einer Platte oder Querschnittsanalyse "
              "wahlweise sein E_eq bei N und M, eine Sekantensteifigkeit (SIA 262:2025, "
              "4.1.4.1.2): es gilt für EA, EI_y und EI_z, die Torsion behält G_cm. y und z gelten"
              " als Hauptachsen des Querschnitts; das Deviationsmoment einer Querschnittsanalyse "
              "bleibt aussen vor, ab {kopplung:.0f} % von min(I_y; I_z) mit einem Hinweis (beides"
              " nach Vorgabe, nicht nachgeschlagen). Die Torsion nach St. Venant, ohne "
              "Wölbkrafttorsion und ohne den Abstand von Schubmittelpunkt und Schwerpunkt (nach "
              "Vorgabe, nicht nachgeschlagen). Beim Beton ungerissen auch die Torsion: "
              "Abminderungen für Risse und Kriechen lässt die Norm zu, sie können aber günstig "
              "oder ungünstig wirken (SIA 262:2025, 4.1.4.1.3). Gleichgewicht am unverformten "
              "System (Theorie 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein "
              "bleiben (4.1.3.2.2); Kippen und Knicken sind nachzuweisen.", kopplung=100 * KOPPLUNG)),
        durchbiegung=(
            T("Die Durchbiegungen f_y und f_z zählen gegenüber den Auflagern, in y und z des "
              "Stabs (SIA 262:2025, 4.4.3.1.1), beim Kragarm über die doppelte Länge (SIA "
              "260:2013, 1.2.2). Knoten im Feld unterbrechen sie nicht. Hängt an einem Knoten "
              "noch ein anderer Stab, gilt das strengere: das Feld bis zu ihm oder das über ihn "
              "hinweg (nach Vorgabe, nicht nachgeschlagen). Sie gelten kurzzeitig, mit dem "
              "eingesetzten E und dem ungerissenen Querschnitt; Risse und Kriechen fehlen.")),
        stab=(
            Ansatz(st3.ZERLEGUNG_LATEX, T("Ein Stab im Raum: drei ebene Stäbe"),
                   "Zerlegung eines Stabs im Raum"),
            Ansatz(st.STEIFIGKEIT_LATEX, T("Steifigkeitsmatrix eines ebenen Stabs, in seinen "
                                           "Achsen"),
                   "Steifigkeitsmatrix eines Stabs"),
            Ansatz(st3.DREHUNG_LATEX, T("Von den Achsen des Systems in die des Stabs"),
                   "Achsen eines Stabs im Raum",
                   T("Der Drehwinkel β dreht y und z des Stabs im Rechtssinn um seine x-Achse. "
                     "Bei einem lotrechten Stab ist y vor der Drehung die Achse −Y des Systems.")),
        ),
        bettung=T("Bettung eines Stabs, je Ebene quer und längs"),
        lasten=T("Arbeitsgleiche Knotenkräfte der Lasten, je Ebene"),
        gelenk=(T("Ein Gelenk löst am Stabende alle drei Momente, wie ein Kugelgelenk (nach "
                  "Vorgabe, nicht nachgeschlagen): das Stabende bekommt eigene Drehungen als "
                  "Unbekannte. Mit Gelenken an beiden Enden trägt ein Stab keine Torsion.")),
        unbestimmt=(T("Um mindestens eine Achse hält dort nichts die Drehung; sie ist gestrichen "
                      "und null gesetzt.")),
        staebe_mit_matrix=2,
        stabmatrix=lambda k: k,
        verlauf=(
            Ansatz(r"\sigma = \frac{N}{A} + \frac{M_y \cdot z}{I_y} + \frac{M_z \cdot y}{I_z} "
                   r"\qquad V_z = \frac{\mathrm{d}M_y}{\mathrm{d}x} \qquad "
                   r"V_y = \frac{\mathrm{d}M_z}{\mathrm{d}x}",
                   T("Schnittgrössen in den Achsen des Stabs"),
                   "Schnittgrössen eines Stabs im Raum",
                   T("V_z = dM_y/dx und V_y = dM_z/dx gelten, wo kein verteiltes Moment liegt. "
                     "M_z zieht wie M_y an der Faser auf der positiven Seite seiner Achse (nach "
                     "Vorgabe, nicht nachgeschlagen).")),
            Ansatz(r"w'' = -\frac{M_y}{EI_y} \qquad v'' = -\frac{M_z}{EI_z} \qquad "
                   r"u' = \frac{N}{EA} \qquad \theta_x' = \frac{T}{GI_T}",
                   T("Biegelinien, Längsverschiebung und Verdrillung"),
                   "Biegelinie eines Stabs im Raum"),
        ),
    ),
)

#: Ein System in der x-z-Ebene -- Drehungen im Gegenuhrzeigersinn, um ``-y``.
EBENE = Art(
    verschiebungen=(("x", ACHSEN[0]), ("z", ACHSEN[2])),
    drehungen=(("", (0.0, -1.0, 0.0)),),
    raeumlich=False,
    steifigkeiten=("EA", "EI_y"),
    ohne_steifigkeit=T("Dehn- und Biegesteifigkeit müssen grösser als null sein."),
    gelenk="φ({stab}, {ende})",
    achsen=lambda a, b, drehung: st3.achsen_eben(a, b),
    im_raum=eben.im_raum,
    schnittgroessen=("N", "V", "M"),
    durchbiegungen=("w",),
    stabwinkel=(r"\alpha", lambda stab, richtung: math.atan2(richtung[2], richtung[0])),
    linienlager=((T("quer"), "quer_z"), (T("längs"), "laengs")),
    saetze=Saetze(
        annahme=(
            T("Steifigkeit: E_cm des Betons, E_a des Baustahls oder das E eines eigenen "
              "Materials; bei einem Querschnitt aus Platte oder Querschnittsanalyse wahlweise "
              "sein E_eq bei N und M, eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). "
              "Gerechnet am ungerissenen Querschnitt, wie die Norm es für die Analyse in der "
              "Regel vorsieht (4.1.4.1.3), aber ohne die Bewehrung und ohne Schubverformung. "
              "Gleichgewicht am unverformten System (Theorie 1. Ordnung): das gilt, solange die "
              "Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2). Schlanke Druckglieder sind nach "
              "4.3.7 nachzuweisen; eine Schiefstellung nach 4.1.3.2.3, (17) lässt sich als "
              "waagrechte Last ansetzen.")),
        durchbiegung=(
            T("Die Durchbiegung w zählt gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim "
              "Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten im Feld unterbrechen"
              " sie nicht. Hängt an einem Knoten noch ein anderer Stab, gilt das strengere: das "
              "Feld bis zu ihm oder das über ihn hinweg (nach Vorgabe, nicht nachgeschlagen). "
              "w gilt kurzzeitig, mit dem eingesetzten E und dem ungerissenen Querschnitt, beim "
              "Beton die untere Grenze (SIA 262:2025, 4.4.3.2.2); Risse und Kriechen fehlen.")),
        stab=(
            Ansatz(st.STEIFIGKEIT_LATEX, T("Steifigkeitsmatrix eines Stabs, in seinen Achsen"),
                   "Steifigkeitsmatrix eines Stabs"),
            Ansatz(st.DREHUNG_LATEX, T("Von den Achsen des Systems in die des Stabs"),
                   "Drehung in die Achsen des Stabs"),
        ),
        bettung=T("Bettung eines Stabs, quer und längs"),
        lasten=T("Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab"),
        gelenk=(T("Ein Gelenk gibt dem Stabende eine eigene Drehung als Unbekannte; der Knoten "
                  "dreht sich unabhängig davon.")),
        unbestimmt=(T("Alle Stäbe sind dort gelenkig angeschlossen; die Drehung ist gestrichen "
                      "und null gesetzt.")),
        staebe_mit_matrix=6,
        stabmatrix=lambda k: st3.eben_matrix(k, st3.EBENE_Z),
        verlauf=(
            Ansatz(r"N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad "
                   r"\frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad "
                   r"\frac{\mathrm{d}V}{\mathrm{d}x} = p_y "
                   r"\qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m",
                   T("Schnittgrössen aus den Kräften an den Stabenden"),
                   "Schnittgrössen längs eines Stabs"),
            Ansatz(r"v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}",
                   T("Biegelinie und Längsverschiebung"), "Biegelinie eines Stabs"),
        ),
    ),
    # In der Ebene heissen die Groessen eines Stabs wie von Hand: z liegt auf
    # der gestrichelten Faser, y steht senkrecht auf der Ebene.
    felder={"N": "N", "V": "V_z", "M": "M_y", "w": "f_z", "phi": "theta_y", "EI": "EI_y"},
)
