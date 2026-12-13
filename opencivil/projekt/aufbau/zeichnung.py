"""
opencivil/projekt/aufbau/zeichnung.py -- was die Zeichnungen in der Ebene gleich lesen.

VERANTWORTUNG:
Decke, Mauerwerk, Fachwerkmodell und Boeschung lesen ihre Zeichnung gleich
(:func:`verortet`): je Teil die Lagen der Knoten, auf die es zeigt, in der
Form seiner Art (``TEILE``, :class:`~opencivil.projekt.netz.Teilart`). Ein
Teil, das auf einen Knoten zeigt, den es nicht gibt, fehlt im Modell; zwei
Teile der Zeichnung mit derselben Kennung halten das Bauteil an, auch in
verschiedenen Listen. Beides sagt eine Meldung. Bis 2026-12-11 stand das in
jeder der vier Apps, die Meldung woertlich gleich, die Liste der
Mehrzahlwoerter je App von Hand.
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from opencivil.core.sprache import T
from opencivil.projekt.aufbau.faelle import doppelte_kennungen
from opencivil.projekt.netz import ZeichnungInDerEbene
from opencivil.stabwerk.system import Meldung

#: Ein Punkt der Zeichnung, ``(x, y)`` in m.
Punkt = Tuple[float, float]

#: Je Liste ihre Teile, jedes mit den Lagen seiner Knoten, der Reihe nach.
Verortet = Dict[str, List[Tuple[Any, Tuple[Punkt, ...]]]]


def verortet(eintrag: ZeichnungInDerEbene) -> Tuple[Verortet, List[Meldung]]:
    """
    Je gezeichnete Liste ihre Teile mit den Lagen ihrer Knoten -- ohne die,
    die auf einen Knoten zeigen, den es nicht gibt. Dazu die Meldungen:
    zuerst doppelte Kennungen, dann jeder Verweis ins Leere.
    """
    lagen = eintrag.lagen()
    listen = [(art.mehrzahl, getattr(eintrag, art.liste)) for art in eintrag.TEILE]
    meldungen = doppelte_kennungen((T("Knoten"), eintrag.knoten), *listen)
    teile: Verortet = {}
    for art in (a for a in eintrag.TEILE if a.form is not None):
        teile[art.liste] = []
        for teil in getattr(eintrag, art.liste):
            knoten = art.form.knoten(teil)
            fehlt = [k for k in knoten if k not in lagen]
            if fehlt:
                meldungen.append(Meldung(T("{kennung} zeigt auf {fehlt} – einen solchen Knoten "
                                           "gibt es nicht.", kennung=teil.kennung,
                                           fehlt=", ".join(fehlt)), (teil.kennung,)))
            else:
                teile[art.liste].append((teil, tuple(lagen[k] for k in knoten)))
    return teile, meldungen
