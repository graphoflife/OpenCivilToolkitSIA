"""
opencivil/web/anzeige.py -- Zahlen und Zeilen, wie die Oberflaeche sie zeigt.

VERANTWORTUNG:
Was der Kern der Oberflaeche gibt, steht in den Einheiten der Anzeige --
kN, kNm, mm, N/mm², Promille. Umgerechnet wird hier, mit den Einheiten des
Kerns (:mod:`opencivil.core.einheiten`): :func:`zahl` von SI in eine
Einheit, :func:`si` zurueck fuer das, was die Oberflaeche schickt. Eine
Groesse einer Linie traegt dazu Zeichen und Stellen
(:class:`Anzeigegroesse`).

Dazu die Zellen einer Zeile -- Text oder Formel, wie in den Tabellen der
Herleitung (:func:`zelle_dict`). Aus ihnen bestehen die Legenden der
Situationsbilder (:func:`zeile`, :func:`zahlformel`): die Zahlen, ihr
Vergleich und das Urteil kommen aus dem Kern, die Oberflaeche setzt sie nur.
Ein Urteil fuer die Farbe eines Bilds gibt :func:`urteilsbild`.

BIS 2026-11-10 standen die Einheiten der Anzeige auf drei Wegen da: als
Groesse nur fuer die Linien der Diagramme, sonst als nackte Faktoren -- und
``kN = 1e-3`` in den Bildern hiess das Gegenteil von ``kN = 1e3`` beim
Bauen. Die Legenden baute das JS selbst, samt Urteil und Normstelle.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Mapping, Optional, Sequence

from opencivil.core.einheiten import Einheit, Groesse
from opencivil.core.latex import Mathe, Zelle, vergleichszeichen
from opencivil.core.nachweis import NachweisUrteil, Stand
from opencivil.core.sprache import Gemischt, T


def zahl(si_wert: Optional[float], einheit: Einheit) -> Optional[float]:
    """Ein Wert in SI, in der Einheit der Anzeige -- ``None`` bleibt ``None``."""
    return None if si_wert is None else si_wert / einheit.faktor


def si(angezeigt: float, einheit: Einheit) -> float:
    """Was die Oberflaeche in ``einheit`` schickt, in SI."""
    return angezeigt * einheit.faktor


def punkte(liste: Iterable[Sequence[float]], einheit: Einheit) -> List[List[float]]:
    """Punkte in SI als Listen ``[x, y]`` in der Einheit der Anzeige."""
    return [[zahl(p[0], einheit), zahl(p[1], einheit)] for p in liste]


@dataclass(frozen=True)
class Anzeigegroesse:
    """Eine Groesse einer Linie, wie sie in den Zeichendaten steht: Zeichen und Einheit."""

    zeichen: str
    einheit: Einheit
    latex: str = ""
    stellen: int = 1
    am_bezugsort: bool = False
    """Ob sie an einem Ort des Querschnitts gilt -- die Mitteldehnung, nicht die Kruemmung."""

    vorzeichen: str = ""
    """Was ein positiver Wert heisst, «Zug positiv» -- im Achsentitel nach der Einheit."""

    schritt: Optional[float] = None
    """Um wie viel ein Zahlfeld springt, das einen Wert von ihr nimmt -- ohne: wie jedes."""

    def zahl(self, si_wert: Optional[float]) -> Optional[float]:
        """Ein Wert in SI, in der Einheit dieser Groesse."""
        return zahl(si_wert, self.einheit)

    def als_dict(self) -> dict:
        """Was ein Bild von ihr braucht; ``klebt``: die Einheit ohne Abstand, «30°»."""
        return {"zeichen": self.zeichen, "latex": self.latex or self.zeichen,
                "einheit": self.einheit.beschriftung, "klebt": self.einheit.klebt,
                "stellen": self.stellen, "am_bezugsort": self.am_bezugsort,
                "vorzeichen": self.vorzeichen, "schritt": self.schritt}


def groessen_als_dict(groessen: Mapping[str, Anzeigegroesse]) -> Dict[str, dict]:
    """Je Feld seine Groesse, wie ein Bild sie braucht (:meth:`Anzeigegroesse.als_dict`)."""
    return {feld: g.als_dict() for feld, g in groessen.items()}


def zelle_dict(zelle: Zelle) -> dict:
    """
    Eine Zelle fuer die Oberflaeche: ``{"text": ...}`` oder ``{"mathe": ...}``.
    Die Oberflaeche setzt nur Formeln mit KaTeX -- Text aus LaTeX
    zurueckzulesen, wie sie es frueher musste, entfaellt.
    """
    if isinstance(zelle, Mathe):
        return {"mathe": zelle.latex}
    return {"text": zelle}


def zeile(*teile: Zelle) -> List[dict]:
    """
    Eine Zeile einer Legende aus Text und Formeln, der Reihe nach. Ein Satz
    mit Formeln unter seinen Werten, ``zeile(T("… im Abstand {a}.",
    a=Mathe(…)))``, bleibt eine Vorlage und zerfällt erst am Ausgang
    (:class:`~opencivil.core.sprache.Gemischt`): übersetzt steht jede Formel,
    wo die Übersetzung sie hat.
    """
    if len(teile) == 1 and isinstance(teile[0], T) \
            and any(isinstance(w, Mathe) for w in teile[0].werte.values()):
        return Gemischt(teile[0], lambda wert: isinstance(wert, Mathe), zelle_dict)
    return [zelle_dict(t) for t in teile]


def masszahl(si_wert: float, einheit: Einheit, stellen: int) -> str:
    """``Zahl Einheit`` in LaTeX, gerundet wie in der Herleitung."""
    return Groesse.aus_si(si_wert, einheit).als_latex(stellen)


def zahlformel(zeichen: str, si_wert: float, einheit: Einheit, stellen: int) -> Mathe:
    """``Zeichen = Zahl Einheit`` als Formel -- eine Zahl in einer Zeile."""
    return Mathe(f"{zeichen} = {masszahl(si_wert, einheit, stellen)}")


def urteil(links: str, soll: str, rechts: str, erfuellt: bool, grad: str) -> List[Zelle]:
    """
    Ein Vergleich mit seinem Urteil, als Teile einer Zeile:
    ``s = 12 mm ≤ s_zul = 25 mm – erfüllt, α = 2.08``. ``links`` und
    ``rechts`` in LaTeX, ``soll`` das Zeichen, das gelten muss -- geht er
    nicht auf, steht sein Gegenteil da; ``grad`` der Erfuellungsgrad in LaTeX.
    """
    return [Mathe(f"{links} {vergleichszeichen(soll, erfuellt)} {rechts}"),
            T(" – {urteil}, ", urteil=Stand.verglichen(erfuellt).wort), Mathe(rf"\alpha = {grad}")]


def urteilsbild(u: NachweisUrteil, wer: str) -> Dict[str, str]:
    """
    Ein Urteil, wie ein Bild es zeigt: ``zustand``, sein Stand
    (:class:`~opencivil.core.nachweis.Stand`), fuer die Farbe; ``grad`` als
    Text, ein Strich, wo keiner gilt; ``titel`` in Worten, wer wie ausging,
    «Druck – GZT 1: erfüllt, 1.85» -- ohne Nachweis sein Hinweis, etwa
    «Keine Einwirkung → kein Nachweis.».
    """
    titel = (u.hinweis if u.stand is Stand.OHNE
             else T("{wer}: {urteil}, {grad}", wer=wer, urteil=u.stand.wort, grad=u.gradtext()))
    return {"zustand": u.stand.value, "grad": u.gradtext(), "titel": titel}
