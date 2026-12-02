"""
opencivil/projekt/aufbau/boeschung.py -- eine Böschung wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.boeschung.BoeschungEintrag` die
Böschung des Modells (:func:`boeschung_von`), das Bauteil im Rechenwerk und
sein Nachweis des Geländebruchs, je Gleitkreis und Gleitpolygon von Hand,
je Suchraster und je Polygonsuche eines Rasters (:func:`bauen`).
Was ihrer Zeichnung fehlt -- ein Knoten, auf den eine Linie zeigt, eine
Kennung, die zwei Teile tragen --, steht in ihren Meldungen, und der Rest
des Projekts rechnet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional, Tuple

from opencivil.boeschung.modell import Boden, Boeschung, Gleitkreis, Linie, Schicht, Suchraster
from opencivil.boeschung.nachweis import Gelaendebruch
from opencivil.boeschung.verfahren import VORGABEN
from opencivil.boeschung.werk import Boeschungsobjekt
from opencivil.projekt.boeschung import BoeschungEintrag
from opencivil.projekt.lesen import als_groesse, ort_von
from opencivil.stabwerk.system import Meldung

from opencivil.projekt.aufbau.faelle import doppelte_kennungen
from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, material

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Warum die Böschung noch keinen Nachweis führt, solange weder Gleitfläche noch Suchraster gezeichnet ist.
OHNE_KREIS = ("noch kein Gleitkreis, kein Gleitpolygon und kein Suchraster – einen Kreis mit dem "
              "Werkzeug «Gleitkreis», ein Polygon mit «Gleitpolygon» oder ein Raster mit «Suchraster» "
              "zeichnen")

#: Ebenso, wenn jeder Gleitkreis ausschliesst.
NUR_AUSSCHLUESSE = ("jeder Gleitkreis schliesst aus, und es gibt weder Gleitpolygon noch Suchraster – "
                    "einen Kreis auf «nachweisen» stellen oder ein Raster mit «Suchraster» zeichnen")


def boeschung_von(eintrag: BoeschungEintrag) -> Tuple[Boeschung, List[Meldung]]:
    """
    Die Böschung der Beschreibung: Orte in m, der Boden je Schicht. Eine
    Linie, ein Kreis oder ein Polygon, die auf einen Knoten zeigen, den es
    nicht gibt, fehlen in der Böschung; die Meldung sagt es.
    """
    lagen = eintrag.lagen()
    meldungen: List[Meldung] = []
    for was, liste in (("Knoten", eintrag.knoten), ("Schichten", eintrag.schichten),
                       ("Grundwasserspiegel", eintrag.grundwasser),
                       ("Gleitkreise", eintrag.gleitkreise), ("Gleitpolygone", eintrag.polygone),
                       ("Suchraster", eintrag.raster)):
        meldungen.extend(doppelte_kennungen(was, liste))

    def fehlen(teil, knoten: List[str]) -> bool:
        fehlt = [k for k in knoten if k not in lagen]
        if fehlt:
            meldungen.append(Meldung(f"{teil.kennung} zeigt auf {', '.join(fehlt)} – einen solchen "
                                     f"Knoten gibt es nicht.", (teil.kennung,)))
        return bool(fehlt)

    def linie(teil) -> Optional[Linie]:
        if fehlen(teil, teil.knoten):
            return None
        return Linie(teil.kennung, tuple(lagen[k] for k in teil.knoten))

    schichten = tuple(
        Schicht(li, Boden(gamma=s.gamma, gamma_g=s.gamma_g, verhalten=s.verhalten, phi_k=s.phi_k,
                          c_k=s.c_k, s_u=s.s_u))
        for s in eintrag.schichten if (li := linie(s)) is not None)
    grundwasser = tuple(li for w in eintrag.grundwasser if (li := linie(w)) is not None)
    kreise = [(Gleitkreis(g.kennung, lagen[g.knoten], g.r), g.ausschliessen)
              for g in eintrag.gleitkreise if not fehlen(g, [g.knoten])]
    polygone = tuple(li for z in eintrag.polygone if (li := linie(z)) is not None)
    raster = tuple(Suchraster(r.kennung, tuple(lagen[k] for k in r.knoten), r.n_x, r.n_y,
                              r.r_min, r.r_max, r.n_r, r.t_min, r.suchen, r.polygon)
                   for r in eintrag.raster if not fehlen(r, r.knoten))
    return Boeschung(schichten, grundwasser, gleitkreise=tuple(k for k, aus in kreise if not aus),
                     raster=raster, ausschluesse=tuple(k for k, aus in kreise if aus),
                     polygone=polygone), meldungen


def bauen(art: "Bauteilart", eintrag: BoeschungEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Eine Böschung, angemeldet im Rechenwerk, und ihr Geländebruch je
    Gleitkreis und Gleitpolygon von Hand, je Suchraster und gleich dahinter
    je seine Polygonsuche -- ohne all das kein Nachweis, und die
    Zusammenfassung sagt es. Das Wasser nur mit Grundwasserspiegel.
    """
    boeschung, meldungen = boeschung_von(eintrag)
    wo = ort_von(eintrag)
    wasser = (material(aufbau.baustoffe, eintrag.wasser, "fluessigkeit", wo, "Wasser")
              if eintrag.grundwasser else None)
    objekt = Boeschungsobjekt(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        boeschung=boeschung, verfahren=eintrag.verfahren,
        vorgaben={f.kurz: als_groesse(eintrag, f.kurz) for g in VORGABEN for f in g.fuer(eintrag)},
        wasser=wasser, meldungen=meldungen)
    objekt.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, objekt, weitere_ziele=objekt.ziele())
    faelle = [k.name for k in boeschung.gleitkreise] + [z.name for z in boeschung.polygone]
    for r in boeschung.raster:
        faelle += [r.name, r.polygonfall] if r.polygon else [r.name]
    if faelle:
        aufbau.eintragen(teil, Gelaendebruch.FELD, eintrag.kennung, Gelaendebruch(objekt, faelle))
    else:
        aufbau.ohne_nachweis(teil, wo, NUR_AUSSCHLUESSE if boeschung.ausschluesse else OHNE_KREIS)
    return teil
