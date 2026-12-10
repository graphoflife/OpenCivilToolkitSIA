"""
opencivil/nachweis/lastfallnachweis.py -- was die Nachweise je Fall der Querschnittsanalyse teilen.

VERANTWORTUNG:
Die Nachweise von Stahl, Holz und Verbund in der Querschnittsanalyse urteilen
je Lastfall oder je Stabfall. Was sie dabei gleich tun, steht hier einmal
(:class:`Lastfallnachweis`): je Fall ein Erfuellungsgrad, ein Titel, die
Einwirkung als Tabelle (:func:`einwirkungstabelle`), ohne Einwirkung der
Satz statt eines Vergleichs, und am Ende die Zeile des Ausgangs
(:func:`schluss`). Dazu, was mehrere von ihnen schreiben: der Ansatz des
Erfuellungsgrads bei fester Normalkraft (:func:`ansatz_erfuellungsgrad`), der
Widerstand in der Richtung der Einwirkung (:func:`richtungswiderstand`) und
die Gleichung, wenn schon die Normalkraft allein nicht traegt
(:func:`nur_normalkraft`).

Bis 2026-12-10 baute jeder dieser Nachweise das selbst, mit eigener Schleife,
eigener Tabelle und eigenem Ende je Fall; den Ansatz schrieben sechs, den
Widerstand in der Richtung der Einwirkung vier.
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Any, Callable, Dict, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug
from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Stand, Teilnachweis, grade_je_fall,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.wert import Wert, WertDef
from opencivil.querschnitt.analyse import Querschnittsanalyse
from opencivil.querschnitt.biegung import Biegung

#: Je Groesse eines Falls ihre Zeile in der Einwirkung: Name, Einheit, Stellen
#: und ihr Wert in dieser Einheit. Ein Lastfall hat N, M, V und T, ein
#: Stabfall dazu ψ, die Laengen und den staendigen Anteil.
ZEILEN: Dict[str, Tuple[str, str, int, Callable[[Any], float]]] = {
    "N": ("N_Ed", "kN", 1, lambda f: f.N / 1e3),
    "N_G": ("N_G,Ed/N_Ed", "%", 0, lambda f: 100.0 * f.staendig),
    "M_y": ("M_y,Ed", "kNm", 1, lambda f: f.M_y / 1e3),
    "psi_y": ("ψ_y", "", 2, lambda f: f.psi_y),
    "M_z": ("M_z,Ed", "kNm", 1, lambda f: f.M_z / 1e3),
    "psi_z": ("ψ_z", "", 2, lambda f: f.psi_z),
    "V_z": ("V_z,Ed", "kN", 1, lambda f: f.V_z / 1e3),
    "V_y": ("V_y,Ed", "kN", 1, lambda f: f.V_y / 1e3),
    "T": ("T_Ed", "kNm", 1, lambda f: f.T / 1e3),
    "L_K_y": ("L_K,y", "m", 2, lambda f: f.L_K_y),
    "L_K_z": ("L_K,z", "m", 2, lambda f: f.L_K_z),
    "L_D": ("L_D", "m", 2, lambda f: f.L_D),
    "L": ("L", "m", 2, lambda f: f.L),
}

#: Was einachsig nicht zaehlt: die Biegung um z, ihr ψ und die Querkraft, die zu ihr gehoert.
UM_Z = frozenset({"M_z", "psi_z", "V_y"})

#: ψ beschreibt den Verlauf eines Moments: es steht nur neben einem, das wirkt.
PSI = {"psi_y": "M_y", "psi_z": "M_z"}

#: Der Erfuellungsgrad, wo die Normalkraft bleibt und die Momente in ihrer Richtung wachsen.
ERFUELLUNGSGRAD = r"\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}"


def einwirkungstabelle(p: Protokoll, biegung: Biegung, fall: Any, groessen: Sequence[str], *,
                       kopf: str = "Einwirkung", titel: str = "Einwirkung") -> None:
    """
    Die Einwirkung eines Falls als Tabelle: je Groesse in ``groessen`` eine
    Zeile (:data:`ZEILEN`), in ihrer Folge -- einachsig ohne die Biegung um
    z (:data:`UM_Z`), ψ nur neben einem Moment, das wirkt (:data:`PSI`).
    """
    zeilen = []
    for g in groessen:
        if (biegung.einachsig and g in UM_Z) or (g in PSI and not getattr(fall, PSI[g])):
            continue
        name, einheit, stellen, wert = ZEILEN[g]
        zeilen.append([name, Mathe(fest(wert(fall), stellen)), einheit])
    p.tabelle(kopf=[kopf, "Wert", ""], zeilen=zeilen, titel=titel, ausrichtung="lrl")


def schluss(p: Protokoll, ziel: WertDef, erg: Fallausgang) -> None:
    """
    Die letzte Zeile eines Urteils in der Herleitung: wo verglichen ist, der
    Erfuellungsgrad ``ziel`` mit «⇒ erfüllt»; sonst der Grund -- als Satz,
    wo es nichts zu pruefen gibt, als Hinweis, wo etwas fehlt.
    """
    if erg.machbar:
        erg.ausgang.zeile(p, ziel)
    elif erg.ausgang.stand is Stand.OHNE:
        p.text(erg.begruendung)
    else:
        p.hinweis(erg.begruendung)


def ansatz_erfuellungsgrad(p: Protokoll) -> None:
    """Der Ansatz des Erfuellungsgrads: die Normalkraft bleibt, die Momente wachsen gerichtet."""
    p.ansatz(ERFUELLUNGSGRAD, titel="Erfüllungsgrad bei fester Normalkraft und fester Richtung")


def richtungswiderstand(p: Protokoll, werte: Zwischenwerte, M_Ed: Wert, faktor: float, *,
                        kurz: str = "M_Rd", symbol: str = "M_{Rd}") -> Wert:
    """
    Der Widerstand in der Richtung der Einwirkung, wo die Momente um ``λ``
    wachsen, bis die Gleichung aufgeht: ``λ · M_Ed``.
    """
    M_Rd = werte.moment(kurz, symbol, faktor * M_Ed.groesse.si)
    p.formel(M_Rd, r"@lam \cdot @M", {"lam": werte.zahl("lambda", r"\lambda", faktor),
                                      "M": M_Ed},
             titel="Widerstand in der Richtung der Einwirkung")
    return M_Rd


def nur_normalkraft(p: Protokoll, links: str, wert: float, referenz: str) -> None:
    """Wo schon die Normalkraft allein nicht traegt: die Gleichung bei ``λ = 0``, mit ihrem Wert."""
    p.gleichung(rf"\lambda = 0: \quad {links} = {fest(wert, 3)} > 1",
                titel="Schon die Normalkraft allein trägt nicht", referenz=referenz)


class Lastfallnachweis(Teilnachweis):
    """
    Ein Nachweis der Querschnittsanalyse mit einem Urteil je Fall -- siehe
    Dateikopf. Ein Erbe nennt das Ende seiner Kennung (:attr:`KURZ`), sagt,
    wann ein Fall belastet ist (:meth:`belastet`) und was seine Einwirkung
    zeigt (:meth:`einwirkung`). In :meth:`pruefe` rechnet er vorweg, was alle
    Faelle teilen, und gibt dann jeden an :meth:`je_fall`: der Fall rechnet,
    schreibt seine Herleitung und gibt seinen Ausgang zurueck -- dessen
    letzte Zeile schreibt :func:`schluss`.
    """

    KURZ: str
    """Wie die Kennung endet: ``<Analyse>.nachweis.<KURZ>``."""

    ZEICHEN = "eff"
    """Das Zeichen des Grads vor dem Namen des Falls: ``\\alpha_{eff,Feld}``."""

    def __init__(self, analyse: Querschnittsanalyse, faelle: Sequence[Any], *,
                 bezuege: Sequence[Eingabebezug], referenz: str, gradreferenz: str = "",
                 weitere: Sequence[WertDef] = ()) -> None:
        """
        ``gradreferenz`` steht am Grad, wo der eine engere Stelle der Norm hat
        als der ganze Nachweis; ``weitere`` sind die Grade weiterer Fragen je
        Fall (:attr:`~opencivil.core.nachweis.Fallausgang.weitere`).
        """
        self.analyse = analyse
        self.faelle = list(faelle)
        basis = self.kennung(analyse)
        self.d_ausnutzung = grade_je_fall(basis, self.faelle, self.ZEICHEN,
                                          f"Erfüllungsgrad {self.langname}",
                                          gradreferenz or referenz)
        super().__init__(basis, ausgaben=[*self.d_ausnutzung.values(), *weitere],
                         bezuege=bezuege, titel=f"{self.langname} – {analyse.name}",
                         referenz=referenz, abschnitt=analyse.abschnitt)

    @classmethod
    def kennung(cls, analyse: Querschnittsanalyse) -> str:
        """Die Kennung des Nachweises an ``analyse`` -- auch fuer die Grade weiterer Fragen."""
        return f"{analyse.id}.nachweis.{cls.KURZ}"

    @abstractmethod
    def belastet(self, fall: Any) -> bool:
        """Ob auf den Fall wirkt, was dieser Nachweis prueft -- sonst: kein Nachweis."""

    def einwirkung(self, p: Protokoll, fall: Any) -> None:
        """Die Einwirkung eines Falls, vor seinem Nachweis -- ohne eigene Angabe keine."""

    def je_fall(self, p: Protokoll,
                ein_fall: Callable[[Any, Zwischenwerte], Fallausgang]) -> Ausfuehrung:
        """
        Die Schleife ueber die Faelle (:meth:`je_teil`): je Fall sein Titel
        und seine Einwirkung, ohne Einwirkung der Satz dazu, sonst
        ``ein_fall`` mit den Zwischenwerten des Falls -- und am Ende die
        Zeile seines Ausgangs (:func:`schluss`).
        """
        def ein_teil(fall: Any) -> Fallausgang:
            p.titel(fall.name, ebene=3)
            self.einwirkung(p, fall)
            if self.belastet(fall):
                erg = ein_fall(fall, Zwischenwerte(f"{self.id}.{fall.kennung}"))
            else:
                erg = Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
            schluss(p, self.grad_des_teils(fall), erg)
            return erg

        return self.je_teil(p, self.faelle, ein_teil)
