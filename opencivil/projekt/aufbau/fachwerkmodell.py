"""
opencivil/projekt/aufbau/fachwerkmodell.py -- ein Fachwerkmodell wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.fachwerkmodell.FachwerkmodellEintrag`
das Modell in SI (:func:`modell_von`), die Zahlen seines Verfahrens
(:func:`einstellung_von`) und das Bauteil im Rechenwerk (:func:`bauen`).
Hart scheitert nichts: was dem Modell fehlt -- ein Knoten, auf den etwas
zeigt --, steht in seinen Meldungen, und der Rest des Projekts rechnet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple

from opencivil.fachwerkmodell.form import Formeinstellung
from opencivil.fachwerkmodell.modell import Lager, Last, Modell, Umriss
from opencivil.fachwerkmodell.suche import Einstellung
from opencivil.fachwerkmodell.verfahren import VORGABEN, Verfahren
from opencivil.fachwerkmodell.werk import Fachwerksystem, Verfahrenseinstellung
from opencivil.projekt.fachwerkmodell import FachwerkmodellEintrag
from opencivil.projekt.felder import als_groesse
from opencivil.stabwerk.system import Meldung

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil
from opencivil.projekt.aufbau.zeichnung import verortet

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart


def modell_von(eintrag: FachwerkmodellEintrag) -> Tuple[Modell, List[Meldung]]:
    """
    Das Modell der Beschreibung in SI: Kräfte in N, die senkrechte nach
    oben positiv. Ein Teil, das auf einen Knoten zeigt, den es nicht gibt,
    fehlt im Modell; die Meldung sagt es.
    """
    teile, meldungen = verortet(eintrag)
    modell = Modell(
        scheiben=tuple(Umriss(s.kennung, ecken) for s, ecken in teile["scheiben"]),
        loecher=tuple(Umriss(l.kennung, ecken) for l, ecken in teile["loecher"]),
        lager=tuple(Lager(a.kennung, ort, a.halt) for a, (ort,) in teile["lager"]),
        lasten=tuple(Last(f.kennung, ort, f.si("F_h"), -f.si("F_v"))
                     for f, (ort,) in teile["lasten"]))
    return modell, meldungen


def einstellung_von(eintrag: FachwerkmodellEintrag) -> Verfahrenseinstellung:
    """
    Das Verfahren in SI: die Raster- oder Netzweite in m, Anteile als Teil
    des Ganzen -- N_min von der grössten Kraft, das Material von der Fläche.
    """
    if eintrag.verfahren is Verfahren.SIMP:
        return Formeinstellung(weite=eintrag.si("netzweite"), volumen=eintrag.si("volumen"),
                               w_Z=eintrag.w_Z, N_min=eintrag.si("N_min"))
    return Einstellung(weite=eintrag.si("rasterweite"), w_Z=eintrag.w_Z, N_min=eintrag.si("N_min"),
                       zug_achsparallel=eintrag.zug_achsparallel)


def bauen(art: "Bauteilart", eintrag: FachwerkmodellEintrag, aufbau: Aufbau) -> Bauteil:
    """Ein Fachwerkmodell: sein Modell und sein Verfahren, angemeldet im Rechenwerk."""
    modell, meldungen = modell_von(eintrag)
    gefunden = eintrag.fachwerk.ergebnis() if eintrag.fachwerk is not None else None
    system = Fachwerksystem(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        modell=modell, meldungen=meldungen, einstellung=einstellung_von(eintrag),
        vorgaben={f.kurz: als_groesse(eintrag, f.kurz) for g in VORGABEN for f in g.fuer(eintrag)},
        gefunden=gefunden, unlesbar=eintrag.fachwerk is not None and gefunden is None)
    system.ins_rechenwerk(aufbau.werk)
    return Bauteil(eintrag, art, system, weitere_ziele=system.ziele())
