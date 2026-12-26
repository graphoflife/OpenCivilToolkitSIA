"""
opencivil/verbindungen/fusskraefte.py -- was von einem Stahlknoten in den Stützenfuss darunter geht.

VERANTWORTUNG:
Aus dem, was unter dem untersten Anschluss eines Knotens in der Stütze bleibt
(:class:`~opencivil.verbindungen.stuetzenknoten.Knotenwirkung`), die Kräfte an der
Unterkante der Fussplatte (:func:`am_fuss`) und ihre Herleitung
(:class:`Fusskraefteherleitung`). Sie haben dieselbe Form wie die eines Stabendes
(:mod:`opencivil.stabwerk.stabende`): die Stütze ist ein Stab, der am Fuss anfängt.

WAS NULL IST:
Wie am Stabende: was unter einem Milliardstel der grössten Schnittgrösse der Stütze
liegt, ist Rundung.

EINHEITEN:
SI-Basis: N, Nm, m.
"""

from __future__ import annotations

from dataclasses import dataclass

from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T
from opencivil.stabwerk.stabende import RAUSCHEN, STELLEN, Endkraefte, Stabende, Stabendenherleitung
from opencivil.stabwerk.stellen import NULL
from opencivil.verbindungen.stuetzenknoten import Knotenwirkung


@dataclass(frozen=True)
class Fusskraefte(Endkraefte):
    """Was in einer Kombination des Knotens am Fuss ankommt."""

    @property
    def name(self) -> str:
        """Wie die Kombination im Knoten heisst: einen anderen Ort gibt es nicht."""
        return self.kombination


def am_fuss(kombination: str, wirkung: Knotenwirkung, z: float, quer: str) -> Fusskraefte:
    """N, V und M beider Achsen auf der Höhe ``z``; ``quer``: welche Querkraft der Fuss als V nimmt."""
    s = wirkung.unten
    tiefer = s.z - z
    roh = {"N": s.N, "V_z": s.V, "V_y": s.V_y, "T": 0.0, "M_y": s.M - tiefer * s.V, "M_z": s.M_z - tiefer * s.V_y}
    null = NULL + RAUSCHEN * max(abs(x) for t in wirkung.schnitte for x in (t.N, t.V, t.V_y, t.M, t.M_z))
    return Fusskraefte(kombination, Stabende("", False, quer),
                       {g: 0.0 if abs(x) <= null else round(x, STELLEN) for g, x in roh.items()})


class Fusskraefteherleitung(Stabendenherleitung):
    """Woher die Kombinationen eines Fusses kommen: der Knoten, der Weg nach unten und die äussersten Werte."""

    THEMA = T("Kräfte aus dem Stahlknoten")

    def ohne_kombination(self) -> str:
        return T("Aus dem Stahlknoten kommt keine Kombination.")

    def woher(self, p: Protokoll) -> None:
        p.text(T("Aus dem Stahlknoten «{system}»: je Kombination, was unter seinem untersten Anschluss in der Stütze "
                 "bleibt, bis zur Unterkante der Fussplatte. Jede ist eine Kombination dieses Fusses.",
                 system=self.system))

    def annahmen(self, p: Protokoll) -> None:
        p.annahme(T("Zwischen dem untersten Anschluss und der Fussplatte wirkt nichts: N und V bleiben gleich, M "
                    "ändert sich um V mal die Höhe. Ob die Stütze dort dieses Moment trägt, prüft der Fuss nicht."))
        p.annahme(T("Alles geht durch die Stütze: ein Knotenblech, das auch an der Fussplatte angeschweisst ist, gibt "
                    "ihr hier nichts direkt ab."))
