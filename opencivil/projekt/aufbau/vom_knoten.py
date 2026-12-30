"""
opencivil/projekt/aufbau/vom_knoten.py -- die Kombinationen eines Stützenfusses aus dem Stahlknoten über ihm.

VERANTWORTUNG:
Sitzen gleich über der Fussplatte Streben oder Träger, fasst ein Stahlknoten sie
zusammen (:mod:`.stahlknoten`): was unter seinem untersten Anschluss in der Stütze
bleibt, geht in den Fuss. Hier wird je Kombination des Knotens eine des Fusses
daraus (:func:`vom_knoten`), neben denen von Hand. Der Knoten ist schon gebaut:
der Eintrag des Fusses zeigt auf ihn (:meth:`~opencivil.projekt.artteil.Artteil.bezuege`).

DER WEG NACH UNTEN:
Zwischen dem untersten Anschluss und der Platte wirkt nichts: N und V bleiben, das
Moment ändert sich mit V mal der Höhe. Gerechnet wird an der Unterkante der Platte,
dort gelten die Kräfte eines Fusses (:mod:`opencivil.verbindungen.arten.stuetzenfuss`).

WAS ER NICHT TRÄGT:
Bleibt etwas, das der Fuss nicht aufnimmt -- ein Moment am gelenkigen, eine
Querkraft quer zu seiner Richtung --, rechnet er nicht, rot, mit der Grösse, wie bei
einem Stabende (:mod:`.von_stabenden`).
"""

from __future__ import annotations

from typing import Any, List, Optional

from opencivil.core.einheiten import fest, groesstes
from opencivil.core.nachweis import Sammlung
from opencivil.core.sprache import T
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.verbindungen.arten import ARTEN, Verbindungsart
from opencivil.verbindungen.fusskraefte import Fusskraefteherleitung, am_fuss

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil
from opencivil.projekt.aufbau.systemkombinationen import benannt
from opencivil.projekt.aufbau.von_stabenden import EINHEIT, VonStabenden, querkraft_der


class VomKnoten(VonStabenden):
    """Was ein Fuss aus dem Stahlknoten ``system`` nahm -- oder warum nichts."""

    quelle = "vom_knoten"

    def sammlung(self) -> Sammlung:
        return Sammlung(frozenset(name for name, _ in self.kraefte), lambda n: T(
            "Massgebend von {n} Kombinationen aus dem Stahlknoten: gerechnet sind alle, hergeleitet ist nur "
            "diese.", n=n))

    def herleitung(self, id: str, **angaben: Any) -> Fusskraefteherleitung:
        return Fusskraefteherleitung(id, system=self.system, kraefte=self.kraefte, nimmt=self.nimmt,
                                     hinweise=self.hinweise, **angaben)


def vom_knoten(eintrag: VerbindungEintrag, aufbau: Aufbau, wo: str) -> Optional[VomKnoten]:
    """Was der Fuss ``eintrag`` aus seinem Stahlknoten nimmt -- ``None`` ohne Knoten."""
    wahl = eintrag.artteil.vom_knoten
    if wahl is None or not wahl.knoten:
        return None
    if eintrag.von_stabenden.system:
        raise ProjektFehler(T("die Kräfte kommen aus dem Stahlknoten und aus dem Balkensystem – eines davon "
                              "abwählen, sonst zählen sie doppelt"), wo=wo, falsch=True)
    nimmt, teil = ARTEN[eintrag.art].NIMMT, aufbau.teile.get(wahl.knoten)
    if teil is None:
        unfertig = aufbau.unfertige.get(wahl.knoten)
        if unfertig is None:
            return _ohne(VomKnoten("", nimmt),
                         T("Den gewählten Stahlknoten gibt es nicht mehr – einen anderen wählen."))
        return _ohne(VomKnoten(unfertig.name, nimmt), _rechnet_nicht(unfertig.name))
    von = VomKnoten(teil.name, nimmt)
    if not isinstance(teil.eintrag, VerbindungEintrag) or teil.eintrag.art is not Verbindungsart.STAHLKNOTEN:
        raise ProjektFehler(T("«{name}» ist kein Stahlknoten", name=teil.name), wo=wo, falsch=True)
    _dieselbe_stuetze(eintrag, teil, wo)
    if not teil.objekt.kombinationen:
        return _ohne(von, _rechnet_nicht(teil.name))
    befund = aufbau.befund_im_aufbau(teil)
    z = wahl.z * 1e-3
    _darunter(befund.form, z + eintrag.artteil.t * 1e-3, eintrag.artteil.t, wo)
    kraefte = [am_fuss(k.name, befund.wirkungen[k.kennung], z, querkraft_der(eintrag))
               for k in teil.objekt.kombinationen]
    _alles_getragen(kraefte, nimmt, wo)
    von.kraefte = benannt(kraefte, [k.name for k in eintrag.kombinationen])
    return von


def _ohne(von: VomKnoten, grund: str) -> VomKnoten:
    von.ohne = grund
    von.hinweise.insert(0, grund)
    return von


def _rechnet_nicht(name: str) -> str:
    """Der graue Satz, wenn der Stahlknoten ``name`` noch keine Kombination rechnet."""
    return T("Der Stahlknoten «{name}» rechnet noch nicht – warum, steht bei ihm.", name=name)


def _dieselbe_stuetze(eintrag: VerbindungEintrag, teil: Bauteil, wo: str) -> None:
    """Rot, wo der Knoten mit einer anderen Stütze rechnet als der Fuss."""
    hier, dort = eintrag.artteil.stuetze, teil.eintrag.tragend
    if hier != dort:
        raise ProjektFehler(T("der Stahlknoten «{name}» rechnet mit einer Stütze {dort}, der Fuss mit einer {hier} – "
                              "dieselbe wählen", name=teil.name, dort=dort, hier=hier), wo=wo, falsch=True)
    if teil.eintrag.stahl_tragend != eintrag.stahl_stuetze:
        raise ProjektFehler(T("der Stahlknoten «{name}» rechnet mit einem anderen Stahl der Stütze als der Fuss – "
                              "denselben wählen", name=teil.name), wo=wo, falsch=True)


def _darunter(form: Any, oberkante: float, dicke: float, wo: str) -> None:
    """Rot, wo ein Anschluss des Knotens unter die Oberkante der Fussplatte reicht."""
    tiefster = min(form.glieder, key=lambda g: g.unten)
    if tiefster.unten < oberkante - 1e-6:
        raise ProjektFehler(T("«{name}» reicht in die Fussplatte: ihre Unterkante muss bei z = {ab:.0f} mm oder "
                              "tiefer liegen", name=tiefster.name, ab=tiefster.unten * 1e3 - dicke - 0.499),
                            wo=wo, falsch=True)


def _alles_getragen(kraefte: List[Any], nimmt: tuple, wo: str) -> None:
    """Wirft rot, wo am Fuss etwas bleibt, das er nicht aufnimmt -- das Grösste."""
    uebrig = [(k, g) for k in kraefte for g in k.uebrig(nimmt)]
    if not uebrig:
        return
    k, groesse = groesstes(uebrig, lambda kg: abs(kg[0].werte[kg[1]]))
    if groesse == "M_y":
        raise ProjektFehler(T("in «{kombination}» bleibt am Fuss ein Moment von {wert} kNm – das nimmt nur der "
                              "eingespannte Stützenfuss auf", kombination=k.kombination,
                              wert=fest(k.werte[groesse] / 1e3, 2)), wo=wo, falsch=True)
    raise ProjektFehler(T("in «{kombination}» bleibt am Fuss {groesse} = {wert} {einheit} – dieser Fuss nimmt das "
                          "nicht auf", kombination=k.kombination, groesse=groesse, wert=fest(k.werte[groesse] / 1e3, 2),
                          einheit=EINHEIT[groesse]), wo=wo, falsch=True)
