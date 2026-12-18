"""
opencivil/projekt/aufbau/boeschung.py -- eine Böschung wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.boeschung.BoeschungEintrag` die
Böschung des Modells (:func:`boeschung_von`) -- eine Last von x zu x,
links nach rechts, eine Wand vom oberen Knoten, ihrem Kopf, zum unteren --
oder, als unendlich lange Böschung, ihr Hang (:func:`hang_von`) -- je
Schicht und im Hang die Zahlen ihres Bodens, eines Materials
(:func:`boden_von`) --, das Bauteil im Rechenwerk, mit Erdbeben samt dem, was dafür gewählt ist, und
sein Nachweis des Geländebruchs, je Gleitkreis und Gleitpolygon von Hand,
je Suchraster und je Polygonsuche eines Rasters -- der Hang hat einen
einzigen Fall (:func:`bauen`).
Was ihrer Zeichnung fehlt -- ein Knoten, auf den eine Linie zeigt, eine
Kennung, die zwei Teile tragen --, steht in ihren Meldungen, und der Rest
des Projekts rechnet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Tuple, Union

from opencivil.boeschung import unendlich
from opencivil.boeschung.erdbeben import Erdbeben, Erdbebenwahl
from opencivil.boeschung.modell import (
    Anker, Boden, Boeschung, Boeschungsart, Gleitkreis, Last, Linie, Schicht, Suchraster, Wand,
)
from opencivil.boeschung.nachweis import Gelaendebruch
from opencivil.boeschung.unendlich import Hang, Hangwasser
from opencivil.boeschung.werk import VORGABEN, Boeschungsobjekt
from opencivil.core.einheiten import GRAD, KN_PRO_M3, KPA
from opencivil.core.sprache import T
from opencivil.projekt.boden import Bodenwahl
from opencivil.projekt.boeschung import BoeschungEintrag, HangEintrag
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.meldung import gebauter_ort, ort_unter, ort_von
from opencivil.stabwerk.system import Meldung

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, kennwert, material_von
from opencivil.projekt.aufbau.zeichnung import verortet

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Das Feld ihres Nachweises (:attr:`~opencivil.projekt.aufbau.Bauteilart.felder`).
FELDER = (Gelaendebruch.FELD,)

#: Warum die Böschung noch keinen Nachweis führt, solange weder Gleitfläche noch Suchraster gezeichnet ist.
OHNE_KREIS = ("noch kein Gleitkreis, kein Gleitpolygon und kein Suchraster – einen Kreis mit dem "
              "Werkzeug «Gleitkreis», ein Polygon mit «Gleitpolygon» oder ein Raster mit «Suchraster» "
              "zeichnen")

#: Ebenso, wenn jeder Gleitkreis ausschliesst.
NUR_AUSSCHLUESSE = ("jeder Gleitkreis schliesst aus, und es gibt weder Gleitpolygon noch Suchraster – "
                    "einen Kreis auf «nachweisen» stellen oder ein Raster mit «Suchraster» zeichnen")


#: Die Zahlen eines Bodens im Modell, je in ihrer Einheit -- siehe :class:`~opencivil.boeschung.modell.Boden`.
_EINHEITEN = (("gamma", KN_PRO_M3), ("gamma_g", KN_PRO_M3), ("phi_k", GRAD), ("c_k", KPA),
              ("s_u", KPA))


def boden_von(wahl: Bodenwahl, aufbau: Aufbau, wo: str) -> Boden:
    """
    Der Boden einer Schicht oder eines Hangs: die Zahlen des gewählten
    Materials, mit seinen Überschreibungen, und das Verhalten der Wahl. Fehlt
    der Boden oder ist das Material keiner, hält das die Böschung an, mit
    der Meldung am Ort ``wo``.
    """
    stoff = material_von(aufbau.baustoffe, wahl, "boden", wo, T("Boden"))
    return Boden(verhalten=wahl.verhalten, name=stoff.name,
                 **{k: kennwert(aufbau, stoff, k).in_einheit(e) for k, e in _EINHEITEN})


def hang_von(h: HangEintrag, aufbau: Aufbau, wo: str) -> Hang:
    """Der Hang der Beschreibung: sein Grundwasserspiegel nur mit hangparallelem Wasser."""
    return Hang(h.alpha, h.t, boden_von(h, aufbau, ort_unter(wo, T("Hang"))),
                h.t_w if h.grundwasser is Hangwasser.HANGPARALLEL else None)


def boeschung_von(eintrag: BoeschungEintrag, aufbau: Aufbau
                  ) -> Tuple[Boeschung, List[Meldung]]:
    """
    Die Böschung der Beschreibung: Orte in m, der Boden je Schicht. Eine
    Linie, ein Kreis oder ein Polygon, die auf einen Knoten zeigen, den es
    nicht gibt, fehlen in der Böschung; die Meldung sagt es.
    """
    teile, meldungen = verortet(eintrag)
    wo = ort_von(eintrag)

    def linien(liste: str) -> Tuple[Linie, ...]:
        return tuple(Linie(teil.kennung, orte) for teil, orte in teile[liste])

    schichten = tuple(Schicht(Linie(s.kennung, orte),
                              boden_von(s, aufbau, gebauter_ort(s, wo, "schichten", i)))
                      for i, (s, orte) in enumerate(teile["schichten"]))
    kreise = [(Gleitkreis(g.kennung, mitte, g.r), g.ausschliessen)
              for g, (mitte,) in teile["gleitkreise"]]
    raster = tuple(Suchraster(r.kennung, ecken, r.n_x, r.n_y, r.r_min, r.r_max, r.n_r, r.t_min,
                              r.suchen, r.polygon) for r, ecken in teile["raster"])
    lasten = tuple(Last(l.kennung, min(a[0], b[0]), max(a[0], b[0]), l.q, l.art)
                   for l, (a, b) in teile["lasten"])
    waende = tuple(Wand(w.kennung, *((a, b) if a[1] >= b[1] else (b, a)), widerstand=w.widerstand,
                        M_Rd=w.M_Rd, V_Rd=w.V_Rd, R_d=w.R_d) for w, (a, b) in teile["waende"])
    anker = tuple(Anker(z.kennung, a, b, z.P_0, z.gamma_A, z.R_k, z.gamma_M, z.abstand, z.l_v)
                  for z, (a, b) in teile["anker"])
    return Boeschung(schichten, linien("grundwasser"),
                     gleitkreise=tuple(k for k, aus in kreise if not aus),
                     raster=raster, ausschluesse=tuple(k for k, aus in kreise if aus),
                     polygone=linien("polygone"), lasten=lasten, waende=waende, anker=anker,
                     absenkung=linien("absenkung")), meldungen


def faelle_von(boeschung: Union[Boeschung, Hang]) -> List[str]:
    """
    Die Fälle des Geländebruchs: je Gleitkreis und Gleitpolygon von Hand, je
    Suchraster und gleich dahinter je seine Polygonsuche -- der Hang hat
    einen einzigen.
    """
    if isinstance(boeschung, Hang):
        return [unendlich.NAME]
    faelle = [k.name for k in boeschung.gleitkreise] + [z.name for z in boeschung.polygone]
    for r in boeschung.raster:
        faelle += [r.name, r.polygonfall] if r.polygon else [r.name]
    return faelle


def bauen(art: "Bauteilart", eintrag: BoeschungEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Eine Böschung, angemeldet im Rechenwerk, und ihr Geländebruch
    (:func:`faelle_von`) -- ohne einen Fall kein Nachweis, und die
    Zusammenfassung sagt es. Als unendlich lange Böschung rechnet ihr Hang,
    und was gezeichnet ist, wartet ungeprüft. Das Wasser nur, wo sie es
    braucht, was für das Erdbeben gewählt ist, nur mit Erdbeben.
    """
    wo = ort_von(eintrag)
    boeschung, meldungen = ((hang_von(eintrag.hang, aufbau, wo), [])
                            if eintrag.art is Boeschungsart.UNENDLICH
                            else boeschung_von(eintrag, aufbau))
    wasser = material_von(aufbau.baustoffe, eintrag, "wasser", wo, T("Wasser"))
    objekt = Boeschungsobjekt(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        boeschung=boeschung, verfahren=eintrag.verfahren,
        vorgaben={f.kurz: als_groesse(eintrag, f.kurz) for g in VORGABEN for f in g.fuer(eintrag)},
        wasser=wasser, meldungen=meldungen,
        erdbebenwahl=(Erdbebenwahl(eintrag.standort, eintrag.q_a)
                      if eintrag.erdbeben is Erdbeben.MIT else None))
    objekt.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, objekt, weitere_ziele=objekt.ziele())
    faelle = faelle_von(boeschung)
    if faelle:
        aufbau.eintragen(teil, Gelaendebruch.FELD, eintrag.kennung, Gelaendebruch(objekt, faelle))
    else:
        aufbau.ohne_nachweis(teil, wo, NUR_AUSSCHLUESSE if boeschung.ausschluesse else OHNE_KREIS)
    return teil
