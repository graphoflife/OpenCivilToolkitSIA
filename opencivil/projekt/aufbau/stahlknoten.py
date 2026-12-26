"""
opencivil/projekt/aufbau/stahlknoten.py -- die Verbindungen an einem Stahlknoten, schon gebaut.

VERANTWORTUNG:
Ein Knoten (:class:`~opencivil.projekt.verbindung_stahl.StahlknotenEintrag`)
zeigt auf Verbindungen des Projekts. Sie sind gebaut, wenn er an die Reihe kommt
(:func:`~opencivil.projekt.aufbau.aufbauen`); hier wird aus jeder ein
:class:`~opencivil.verbindungen.arten.stahlknoten.Glied` mit ihren Kräften
(:func:`knotenteile`).

WELCHE KOMBINATIONEN ZUSAMMENGEHÖREN:
Die mit demselben Namen. Kommt eine aus einem Balkensystem, zählt der Name, den
sie dort hat: «GZT 3, L2 am Anfang» und «GZT 3, L5 am Ende» sind beide «GZT 3».
Sitzt eine Verbindung an mehreren Stabenden, ist nicht zu sagen, welches am Knoten
liegt: das bleibt offen, mit seinem Grund.

WAS FEHLT UND WAS FALSCH IST:
Fehlt eine Verbindung oder in ihr eine Kombination, zeigt der Knoten, was er
kennt, und weist nichts nach. Passt eine nicht an diese Stütze -- ein anderes
Profil, ein anderer Stahl, ein Hauptträger --, ist es rot.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any, Dict, List, NamedTuple, Optional, Sequence, Tuple

from opencivil.core.einheiten import KN, KNM, Groesse
from opencivil.core.nachweis import Sammlung
from opencivil.core.sprache import T, aufgezaehlt
from opencivil.core.wert import kennung_aus
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.projekt.verbindung_stahl import KnotenplatzEintrag
from opencivil.verbindungen.arten.rahmenknoten import Stuetzenende
from opencivil.verbindungen.arten.stahlknoten import Glied
from opencivil.verbindungen.bauteil import Verbindungsbefund, Verbindungskombination
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil
from opencivil.projekt.aufbau.von_stabenden import VonStabenden, sammlung_aus

#: Eine Kombination und die Kennung, unter der sie sich mit denen der Anschlüsse trifft.
Paar = Tuple[str, Verbindungskombination]


class Knotenteile(NamedTuple):
    """Was ein Knoten von seinen Verbindungen nimmt."""

    glieder: Tuple[Glied, ...]
    kombinationen: Sequence[Verbindungskombination] = ()
    hinweise: Sequence[str] = ()
    sammlung: Optional[Sammlung] = None
    offen: str = ""
    """Was noch fehlt, ein Satzteil -- dann ist ``kombinationen`` leer."""


class _Platz(NamedTuple):
    """Eine gebaute Verbindung und wo sie am Knoten sitzt."""

    eintrag: KnotenplatzEintrag
    name: str
    form: Any
    anschluss: Knotenanschluss
    kraefte: Dict[str, List[Verbindungskombination]]
    """Je Kennung ihre Kombinationen -- mehrere, wo sie an mehreren Stabenden sitzt."""

    aus_system: frozenset
    """Welche dieser Kennungen aus einem Balkensystem kommen."""

    def glied(self, paare: Sequence[Paar] = ()) -> Glied:
        return Glied(self.name, self.eintrag.seite, self.eintrag.z * 1e-3, self.anschluss, self.form,
                     {k.kennung: (x.V.si, x.N.si, x.M.si) for schluessel, k in paare
                      for x in self.kraefte[schluessel][:1]})


def knotenteile(eintrag: VerbindungEintrag, aufbau: Aufbau, von: Optional[VonStabenden],
                wo: str) -> Knotenteile:
    """Die Glieder des Knotens ``eintrag`` und seine Kombinationen -- siehe Dateikopf."""
    s, plaetze = eintrag.stahlknoten, []
    offen = "" if s.anschluesse else T("noch kein Anschluss")
    for i, p in enumerate(s.anschluesse, 1):
        teil = aufbau.teile.get(p.verbindung)
        if teil is not None:
            plaetze.append(_platz(eintrag, aufbau, p, teil, wo))
        elif not offen:
            offen = _fehlt(aufbau, p.verbindung, i)
    if s.stuetzenende is Stuetzenende.ENDET:
        _nichts_darueber(eintrag, wo)
        paare = list({k: (k, Verbindungskombination(faelle[0].name, *(Groesse(0.0, e) for e in (KN, KN, KNM))))
                      for p in plaetze for k, faelle in p.kraefte.items()}.values())
    else:
        im_system = {name: k.kombination for name, k in von.kraefte} if von else {}
        paare = [(kennung_aus(im_system.get(k.name, k.name)), k.fuer_den_kern())
                 for k in eintrag.kombinationen if k.aktiv]
    unklar = (_unklar(p, schluessel, k.name) for schluessel, k in paare for p in plaetze)
    offen = offen or next(filter(None, unklar), "")
    if offen:
        return Knotenteile(tuple(p.glied() for p in plaetze), offen=offen)
    aus_system = frozenset(k.name for schluessel, k in paare if any(schluessel in p.aus_system for p in plaetze))
    return Knotenteile(tuple(p.glied(paare) for p in plaetze), [k for _, k in paare],
                       _uebrige(plaetze, {schluessel for schluessel, _ in paare}) if paare else (),
                       sammlung_aus(aus_system) if len(aus_system) > 1 else None)


def _platz(eintrag: VerbindungEintrag, aufbau: Aufbau, p: KnotenplatzEintrag, teil: Bauteil, wo: str) -> _Platz:
    """Eine Verbindung an ihrem Platz -- rot, wo sie nicht an diese Stütze passt."""
    befund: Verbindungsbefund = aufbau.befund_im_aufbau(teil)
    anschluss = teil.objekt.am_knoten(befund) if isinstance(teil.eintrag, VerbindungEintrag) else None
    if anschluss is None:
        raise ProjektFehler(T("«{name}» sitzt an keiner Stütze aus Stahl – an einen Knoten geht ein Fahnenblech, eine "
                              "kurze Stirnplatte, ein Winkelanschluss, ein Stab oder Rohr an Knotenblech oder ein "
                              "Rahmenknoten",
                              name=teil.name), wo=wo, falsch=True)
    if "tragend" in teil.objekt.WAHLEN and teil.eintrag.tragend != eintrag.tragend:
        raise ProjektFehler(T("«{name}» rechnet mit einer Stütze {dort}, der Knoten mit einer {hier} – dieselbe wählen",
                              name=teil.name, dort=teil.eintrag.tragend, hier=eintrag.tragend), wo=wo, falsch=True)
    if teil.eintrag.stahl_tragend != eintrag.stahl_tragend:
        raise ProjektFehler(T("«{name}» rechnet mit einem anderen Stahl der Stütze als der Knoten – denselben wählen",
                              name=teil.name), wo=wo, falsch=True)
    mehrmals = sum(x.verbindung == p.verbindung for x in eintrag.stahlknoten.anschluesse) > 1
    name = T("{name} ({seite})", name=teil.name, seite=p.seite.beschriftung) if mehrmals else teil.name
    im_system = {n: k.kombination for n, k in teil.aus_system.kraefte} if teil.aus_system else {}
    kraefte: Dict[str, List[Verbindungskombination]] = {}
    for k in teil.objekt.kombinationen:
        kraefte.setdefault(kennung_aus(im_system.get(k.name, k.name)), []).append(
            replace(k, name=im_system.get(k.name, k.name)))
    return _Platz(p, name, befund.form, anschluss, kraefte, frozenset(map(kennung_aus, im_system.values())))


def _fehlt(aufbau: Aufbau, kennung: str, nummer: int) -> str:
    """Warum ein Anschluss des Knotens noch keine gebaute Verbindung hat."""
    unfertig = aufbau.unfertige.get(kennung)
    if unfertig is not None:
        return T("die Verbindung «{name}» rechnet nicht – warum, steht bei ihr", name=unfertig.name)
    if kennung:
        return T("die Verbindung von Anschluss {n} fehlt – eine andere wählen", n=nummer)
    return T("bei Anschluss {n} ist noch keine Verbindung gewählt", n=nummer)


def _nichts_darueber(eintrag: VerbindungEintrag, wo: str) -> None:
    """Rot, wo die Stütze endet und doch etwas von oben kommt: weggelassen fiele es still weg."""
    k = next((k for k in eintrag.kombinationen if k.aktiv and (k.V or k.N or k.M)), None)
    if k is not None:
        raise ProjektFehler(T("die Stütze endet am Knoten, über ihm wirkt nichts – die Kombination «{name}» "
                              "ausschalten oder entfernen: gerechnet werden die der Anschlüsse", name=k.name),
                            wo=wo, falsch=True)


def _unklar(p: _Platz, schluessel: str, name: str) -> str:
    """Warum ein Anschluss zu einer Kombination des Knotens keine Kräfte nennt -- leer, wo er es tut."""
    faelle = p.kraefte.get(schluessel, ())
    if not faelle:
        return T("die Verbindung «{name}» hat keine Kombination «{kombination}» – am Knoten wirken alle mit demselben "
                 "Namen zusammen", name=p.name, kombination=name)
    if len(faelle) > 1:
        return T("die Verbindung «{name}» nimmt «{kombination}» von mehreren Stabenden – für den Knoten braucht sie "
                 "genau eines", name=p.name, kombination=name)
    return ""


def _uebrige(plaetze: Sequence[_Platz], gerechnet: set) -> List[str]:
    """Je Anschluss ein Satz, der Kombinationen hat, die der Knoten nicht kennt."""
    heraus = []
    for p in plaetze:
        namen = [faelle[0].name for k, faelle in p.kraefte.items() if k not in gerechnet]
        if namen:
            heraus.append(T("«{name}» hat noch {n} {n:Kombination|Kombinationen}, die der Knoten nicht rechnet: "
                            "{namen}.", name=p.name, n=len(namen), namen=aufgezaehlt(namen[:3])))
    return heraus
