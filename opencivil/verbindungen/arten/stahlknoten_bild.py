"""
opencivil/verbindungen/arten/stahlknoten_bild.py -- Ansichten eines Knotens mit mehreren Anschlüssen.

VERANTWORTUNG:
Die Bilder der Anschlüsse eines :class:`~opencivil.verbindungen.arten.stahlknoten.Form`
an ihren Platz gerückt, an eine einzige Stütze: die Ansicht auf ihren Steg, mit
denen links und rechts, und die auf ihren Flansch, mit denen vorn und hinten.
Gerechnet wird hier nichts.

ACHSEN:
x nach rechts, y vom Betrachter der ersten Ansicht weg, z nach oben; null in der
Achse der Stütze. In der zweiten Ansicht schaut man von rechts: vorn liegt links.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Callable, Dict, List, Sequence, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.arten.fahnenblech_bild import UEBERSTAND
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stuetzenknoten import Seite
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.stahlknoten import Form, Glied

#: Wie weit eine Stütze, die am Knoten endet, über den obersten Anschluss reicht, nur fürs Bild, mm.
UEBER_DEM_ENDE = 20.0


def _hoehen(f: "Form") -> Tuple[float, float]:
    """Von wo bis wo das Bild die Stütze zeigt, mm."""
    if not f.glieder:
        return -200.0, 200.0
    return (min(g.unten for g in f.glieder) * 1e3 - UEBERSTAND,
            max(g.oben for g in f.glieder) * 1e3 + (UEBER_DEM_ENDE if f.endet else UEBERSTAND))


def _am_platz(f: "Form", g: "Glied") -> Callable[[Sequence[float]], Punkt]:
    """Ein Punkt der Ansicht des Anschlusses: von der Achse der Stütze weg und lotrecht."""
    weg, hoch = g.anschluss.richtung
    r, flaeche, z = g.seite.richtung, f.flaeche(g.seite) * 1e3, g.z * 1e3
    return lambda p: (r * (flaeche + weg * p[0] - hoch * p[1]), z + hoch * p[0] + weg * p[1])


def bild(f: "Form") -> List[Sicht]:
    """Nur die Ansichten, in denen etwas an der Stütze hängt -- ohne Anschluss die erste."""
    vorn = [g for g in f.glieder if g.seite.am_steg]
    seitlich = [g for g in f.glieder if not g.seite.am_steg]
    return [*([_ansicht(f, seitlich, False)] if seitlich or not vorn else []),
            *([_ansicht(f, vorn, True)] if vorn else [])]


def _ansicht(f: "Form", glieder: Sequence["Glied"], auf_flansch: bool) -> Sicht:
    s, m = Sicht(T("Ansicht auf den Flansch der Stütze") if auf_flansch else T("Ansicht auf den Steg der Stütze")), \
        f.stuetze.masse
    unten, oben = _hoehen(f)
    halb = m["b" if auf_flansch else "h"] / 2.0
    s.rechteck(Rolle.TRAGEND, (-halb, halb), (unten, oben))
    innen = m["t_w"] / 2.0 if auf_flansch else halb - m["t_f"]
    for x in (-innen, innen):
        s.linie(Rolle.VERDECKT if auf_flansch else Rolle.KANTE, (x, unten), (x, oben))
    s.vom_tragenden = len(s.teile)
    for i, g in enumerate(glieder):
        ort = _am_platz(f, g)
        eigene = g.form.zeichnung()[0]
        s.teile += [_verschoben(t, ort) for t in eigene.teile[eigene.vom_tragenden:]]
        if g.z:
            s.masse.append(Mass(f"z_{{{f.glieder.index(g) + 1}}}", 0.0, g.z * 1e3, True, i))
    return s


def _verschoben(teil: Dict[str, Any], ort: Callable[[Sequence[float]], Punkt]) -> Dict[str, Any]:
    return {**teil, **{k: [list(ort(p)) for p in teil[k]] for k in ("flaeche", "linie") if k in teil},
            **({"kreis": list(ort(teil["kreis"]))} if "kreis" in teil else {})}


def raum(f: "Form") -> Raumbild:
    """Eine Stütze, und daran die Körper jedes Anschlusses ohne die seine."""
    r = Raumbild()
    r.hoch(Rolle.TRAGEND, umriss(f.stuetze.name, 0.0, 0.0, 90), _hoehen(f))
    for g in f.glieder:
        platz = _am_platz(f, g)

        def ort(p: Sequence[float], g: "Glied" = g, platz: Callable[[Sequence[float]], Punkt] = platz) -> List[float]:
            s, z = platz((p[0], p[2]))
            if not g.seite.am_steg:
                return [s, p[1], z]
            return [p[1] if g.seite is Seite.VORN else -p[1], s, z]

        null = ort((0.0, 0.0, 0.0))
        for k in g.form.raumbild().koerper:
            if k["rolle"] == Rolle.TRAGEND.value:
                continue
            neu = dict(k)
            if "grund" in k:
                neu["grund"] = [ort(p) for p in k["grund"]]
                neu["weg"] = [a - b for a, b in zip(ort(k["weg"]), null)]
            else:
                neu["von"], neu["bis"] = ort(k["von"]), ort(k["bis"])
            r.koerper.append(neu)
    return r
