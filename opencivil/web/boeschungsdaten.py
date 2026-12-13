"""
opencivil/web/boeschungsdaten.py -- was die Oberflaeche von einer Boeschung zeichnet.

VERANTWORTUNG:
Aus dem Befund einer Boeschung die Daten ihrer Zeichnung (:func:`uebersicht`):
ihre Meldungen, ob sie rechnet, die Flaechen ihrer Schichten -- wie weit
eine Schicht hinunter reicht, weiss der Kern
(:meth:`~opencivil.boeschung.modell.Boeschung.flaechen`); die Seite fuellt
sie nur -- und je Gleitkreis und Gleitpolygon sein Gleitkoerper als
Linienzug mit den Grenzen seiner Lamellen, F und sein Urteil, wie der
Gelaendebruch es faellt, als Satz (:func:`_urteil`); je
Suchraster das kleinste F jedes Mittelpunkts, die Isolinien dazu, der Kreis,
den die Suche fand, und das Gleitpolygon seiner Polygonsuche; je
ausgeschlossener Kreis der Umriss seines Gleitkoerpers; je Last das Gelaende
unter ihr -- sie liegt auf ihm, wo immer ihre Enden gezeichnet sind. Als
unendlich lange Boeschung statt all dessen nur, wie sicher ihr Hang ist
(:func:`_hang`). Dazu der Teil des Katalogs, den nur die Boeschung braucht
(:func:`katalog`). Die Linien, Mittelpunkte, Waende und Anker zeichnet die
Oberflaeche nach dem Projekt, die Skizze des Hangs nach seinen Feldern.

EINHEITEN:
In m, wie im Zeichenfenster.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Mapping, Optional, Sequence, Union

from opencivil.boeschung.erdbeben import Erdbeben, Verhaltensbeiwert
from opencivil.boeschung.halt import Haltekraft
from opencivil.boeschung.isolinien import isolinien, stufen
from opencivil.boeschung.lamellen import Gleitkoerper
from opencivil.boeschung.modell import (
    WANDWERTE, WERTE, Boeschung, Boeschungsart, Gleitkreis, Last, Lastart, Wandwiderstand,
)
from opencivil.boeschung.suche import beschreibung
from opencivil.boeschung.unendlich import Hangbefund, Hangwasser
from opencivil.boeschung.verfahren import KREISVERFAHREN
from opencivil.boeschung.werk import Boeschungsbefund, Gleitergebnis, Suchergebnis
from opencivil.core.einheiten import knapp
from opencivil.core.nachweis import NachweisUrteil
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import stellungen
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Aufbau
from opencivil.projekt.boeschung import TEILE

#: Wie weit das Bild die unterste Schicht unter den tiefsten Punkt der Zeichnung
#: füllt: ein Viertel ihrer Höhe, mindestens 2 m -- nur fürs Auge.
UNTEN_ANTEIL = 0.25
UNTEN_MINDESTENS = 2.0

#: Aus wie vielen Strecken das Bild einen Bogen zeichnet.
BOGENSTUECKE = 48

#: Bis wohin die Farben der Raster reichen: zum Doppelten des kleinsten F -- nur fürs Auge.
SKALA = 2.0


def zeichnung(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Was die Zeichnung einer Böschung unter ihre Linien legt -- auch wenn sie
    nicht rechnet --, mit den Urteilen ihres Geländebruchs.
    """
    urteile = {u.fall: u for u in aufbau.urteile_von(kennung, loesung.urteile)}
    return uebersicht(loesung.befunde.get(aufbau.boeschungen[kennung].rechnung.id), urteile)


#: Was die Zeichnung einer Böschung bekommt, solange es nichts Gezeichnetes zu füllen gibt.
LEER: Dict[str, Any] = {"unten": None, "flaechen": [], "koerper": [], "raster": [], "skala": None,
                        "ausgeschlossen": [], "lasten": [], "hang": None}


def uebersicht(befund: Union[Boeschungsbefund, Hangbefund, None],
               urteile: Mapping[str, NachweisUrteil]) -> Dict[str, Any]:
    """
    ``bereit``: ob die Böschung rechnet; ``meldungen`` je ``{text, elemente,
    fehler, unfertig}``, auch die der Kreise; ``flaechen`` je ``{schicht,
    ecken}`` mit den Ecken in m, gefüllt bis ``unten`` -- leer, solange sich
    die Linien nicht lesen lassen; ``koerper`` je Gleitkreis und
    Gleitpolygon mit Gleitkörper (:func:`_koerper`), ``raster`` je
    Suchraster (:func:`_raster`) und
    ``skala`` ``[von, bis]`` ihrer Farben, für alle dieselbe: vom kleinsten F
    bis zum :data:`SKALA`-fachen, höchstens zum grössten -- None ohne zwei
    verschiedene Werte; ``ausgeschlossen`` je ausgeschlossener Kreis mit
    Gleitkörper ``{name, umriss}``; ``hang`` nur als unendlich lange
    Böschung (:func:`_hang`), dann alles Gezeichnete leer. ``urteile`` sind
    die des Geländebruchs nach ihrem Fall. Ohne Befund ist alles leer.
    """
    if isinstance(befund, Hangbefund):
        return {**LEER, "bereit": befund.bereit, "meldungen": [m.als_dict() for m in befund.meldungen],
                "hang": _hang(befund, urteile)}
    if befund is None or not befund.gezeichnet:
        return {**LEER, "bereit": False, "meldungen": [m.als_dict() for m in befund.meldungen] if befund else []}
    unten = _unten(befund.boeschung)
    werte = [_endlich(s.suche.werte) for s in befund.raster]
    alle = [w for tafel in werte for reihe in tafel for w in reihe if w is not None]
    skala = [min(alle), min(max(alle), SKALA * min(alle))] if alle and max(alle) > min(alle) else None
    return {
        "bereit": befund.bereit,
        "meldungen": [m.als_dict() for m in befund.meldungen + befund.zu_teilen],
        "unten": unten,
        "flaechen": [{"schicht": f.schicht, "ecken": [list(p) for p in f.ecken]}
                     for f in befund.boeschung.flaechen(unten)],
        "koerper": [_koerper(befund, k, urteile[k.name]) for k in [*befund.kreise, *befund.polygone]
                    if k.koerper is not None],
        "raster": [_raster(befund, s, w, skala, urteile) for s, w in zip(befund.raster, werte)],
        "skala": skala,
        "ausgeschlossen": [{"name": k.name, "umriss": _umriss(befund.boeschung, k.koerper)}
                           for k in befund.ausgeschlossen if k.koerper is not None],
        "lasten": [_last(befund.boeschung, l) for l in befund.boeschung.lasten],
        "hang": None,
    }


def _hang(befund: Hangbefund, urteile: Mapping[str, NachweisUrteil]) -> Optional[Dict[str, Any]]:
    """
    Wie sicher der Hang ist -- None, solange er nicht rechnet: sein Urteil
    wie das eines Gleitkörpers (:func:`_urteil`), im Satz dazu F mit
    charakteristischen Werten im selben Lastfall. Etwas treibt ihn immer: er
    ist geneigt, und sein Boden wiegt.
    """
    erg = befund.ergebnis
    if erg is None:
        return None
    s = erg.bemessung
    urteil = _urteil(urteile[erg.name], s.F, erg.lastfall(s) if len(erg.lastfaelle) > 1 else None, ())
    return {**urteil, "text": verbunden([urteil["text"], T(
        "Mit charakteristischen Werten der Festigkeit F = {F}.",
        F=knapp(erg.charakteristisch.F, 2))])}


def _urteil(u: NachweisUrteil, F: float, lastfall: Optional[str],
            halt: Sequence[Haltekraft]) -> Dict[str, str]:
    """
    Wie der Geländebruch einen Gleitkörper oder den Hang beurteilt:
    ``zustand``, der Stand seines Urteils
    (:class:`~opencivil.core.nachweis.Stand`), für die Farbe, und ``text``
    als Satz -- F mit den Bemessungswerten der Festigkeit, Erfüllungsgrad
    und Urteil, welcher Lastfall zählt, wo es nicht der erste ist; ohne
    Grad der Hinweis des Urteils, warum --, dazu, wer ihn hält.

    Bis 2026-12-10 rechnete die Seite das Urteil selbst, aus F / γ_R: wo
    Wände und Anker allein hielten, stand im Bild «erfüllt», im Bericht
    «kein Nachweis».
    """
    saetze = []
    if u.stand.strich:
        saetze.append(u.hinweis)
    else:
        saetze.append(T("F = {F} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad "
                        "F / γ_R = {grad} – {urteil}.", F=knapp(F, 2), grad=u.gradtext(),
                        urteil=u.stand.wort))
        if lastfall:
            saetze.append(T("Es zählt der Lastfall {lastfall}.", lastfall=lastfall))
    if halt:
        saetze.append(T("Es halten {wer}.", wer=verbunden([
            T("{name} mit ΔR_d = {delta} kN/m", name=h.name,
              delta=knapp(h.delta_R, 1).replace('-', '−')) for h in halt], ", ")))
    return {"zustand": u.stand.value, "text": verbunden(saetze)}


def _last(b: Boeschung, l: Last) -> Dict[str, Any]:
    """
    Eine Last: ``name`` und ``linie``, das Gelände unter ihr von links nach
    rechts, in m, so weit der Schnitt reicht -- leer neben ihm.
    """
    x0, x1 = b.breite
    von, bis = max(l.x0, x0), min(l.x1, x1)
    if bis <= von:
        return {"name": l.name, "linie": []}
    oben = [[x, y] for x, y in b.gelaendelinie if von < x < bis]
    return {"name": l.name, "linie": [[von, b.gelaende(von, rechts=True)], *oben, [bis, b.gelaende(bis)]]}


def _koerper(befund: Boeschungsbefund, k: Gleitergebnis, u: NachweisUrteil) -> Dict[str, Any]:
    """
    Ein Gleitkreis oder Gleitpolygon mit Gleitkörper: ``name``; beim Kreis
    ``mitte`` und ``r`` in m, beim Polygon None; ``linie``, die Gleitfläche
    als Linienzug von ihrem linken Ende zum rechten, in m; ``lamellen``, die
    Grenzen zwischen ihnen je ``[x, y unten, y oben]``; ``halt`` je Wand und
    Anker, die ihn halten, ``{name, ort, delta_R}`` mit ``ort``, wo die
    Gleitfläche sie kreuzt, in m, und ΔR_d in kN/m; ``wert``, F neben
    seinem Namen -- «gehalten», wo Wände und Anker allein halten, «keine
    Einwirkung», wo nichts treibt --, und ``u``, sein Urteil
    (:func:`_urteil`), mit dem Lastfall, in dem er zählt, wo es nicht der
    erste ist, ohne Erdbeben und mit allen Lasten.
    """
    koerper, s, b, rechner = k.koerper, k.bemessung, befund.boeschung, befund.rechner
    grenzen: List[List[float]] = []
    for l in koerper.lamellen[1:]:
        x = l.x - l.b / 2.0
        grenzen.append([x, koerper.unten(x), b.gelaende(x)])
    kreis = k.flaeche if isinstance(k.flaeche, Gleitkreis) else None
    halt = [h for h in k.halt if not h.grund and h.kreuzung is not None]
    wert = (f"F = {knapp(s.F, 2)}" if not math.isinf(s.F)
            else T("gehalten") if s.gehalten else T("keine Einwirkung"))
    lastfall = rechner.lastfall(s.faktoren) if s.faktoren != rechner.faelle[0] else None
    return {"name": k.name, "mitte": list(kreis.mitte) if kreis else None,
            "r": kreis.r if kreis else None, "linie": _linie(koerper), "lamellen": grenzen,
            "halt": [{"name": h.name, "ort": list(h.kreuzung), "delta_R": h.delta_R} for h in halt],
            "wert": wert, **_urteil(u, s.F, lastfall, halt)}


def _linie(k: Gleitkoerper) -> List[List[float]]:
    """Die Gleitfläche als Linienzug, in m -- der Bogen eines Kreises aus :data:`BOGENSTUECKE` Stücken."""
    return [list(p) for p in k.linie(BOGENSTUECKE)]


def _umriss(b: Boeschung, k: Gleitkoerper) -> List[List[float]]:
    """
    Der Umriss eines Gleitkörpers: seine Gleitfläche, dann das Gelände
    zurück, in m -- mit seinen Enden im Gelände, auch über einem senkrechten
    Stück der Gleitfläche.
    """
    von, bis = k.ein[0], k.aus[0]
    oben = [[x, y] for x, y in b.gelaendelinie if von < x < bis]
    return _linie(k) + [[bis, b.gelaende(bis)], *oben[::-1], [von, b.gelaende(von, rechts=True)]]


def _endlich(werte: List[List[Optional[float]]]) -> List[List[Optional[float]]]:
    """Die Werte eines Rasters, None auch, wo nichts treibt."""
    return [[w if w is not None and math.isfinite(w) else None for w in reihe] for reihe in werte]


def _raster(befund: Boeschungsbefund, s: Suchergebnis, werte: List[List[Optional[float]]],
            skala: Optional[List[float]], urteile: Mapping[str, NachweisUrteil]) -> Dict[str, Any]:
    """
    Ein Suchraster: ``name``; ``text``, was es rechnet und wie viele Kreise
    zählen; ``punkte`` die Mittelpunkte ``[j][i]`` in m und ``werte`` je
    das kleinste F seiner Radien -- None, wo keiner zählt oder nichts
    treibt; ``isolinien`` je Stufe der ``skala`` ``{F, linien}``;
    ``kreis``, den die Suche fand, wie bei :func:`_koerper`, mit dem Urteil
    des Rasters -- None, wo keiner zählt --, ebenso ``polygon``, das
    Gleitpolygon seiner Polygonsuche; ``ausschluss`` ``{mitte, r}``,
    der Gleitkreis, der ihn ausschliesst
    (:func:`~opencivil.boeschung.suche.ausschliessend`) -- None, wo keiner taugt;
    ``rand``: ob der ungünstigste Kreis des Rasters an dessen Rand liegt.
    """
    suche = s.suche
    linien = []
    for stufe in stufen(*skala) if skala else []:
        zuege = isolinien(suche.mittelpunkte, werte, stufe)
        if zuege:
            linien.append({"F": stufe, "linien": [[list(p) for p in zug] for zug in zuege]})
    text = (T("{raster}; es zählen {zaehlen}.", raster=beschreibung(s.raster),
              zaehlen=suche.zaehlen) if suche.mittelpunkte else "")
    aus = s.ausschluss
    return {"name": s.raster.name, "text": text,
            "punkte": [[list(p) for p in reihe] for reihe in suche.mittelpunkte], "werte": werte,
            "isolinien": linien,
            "kreis": _koerper(befund, s.kreis, urteile[s.name]) if s.zaehlt else None,
            "polygon": (_koerper(befund, s.polygon.polygon, urteile[s.polygon.name])
                        if s.polygon and s.polygon.zaehlt else None),
            "ausschluss": {"mitte": list(aus.mitte), "r": aus.r} if aus else None,
            "rand": bool(suche.am_rand)}


def _unten(b: Boeschung) -> float:
    """Bis wohin das Bild die unterste Schicht füllt, in m -- siehe :data:`UNTEN_ANTEIL`."""
    ys = [y for s in b.schichten for _, y in s.linie.punkte]
    ys += [y for w in (*b.grundwasser, *b.absenkung) for _, y in w.punkte]
    return min(ys) - max(UNTEN_MINDESTENS, UNTEN_ANTEIL * (max(ys) - min(ys)))


def katalog() -> Dict[str, Any]:
    """
    Die Teile mit Vorsilbe, Namen und Form (``TEILE``), welche Werte ein Boden
    je Verhalten liest -- die Felder einer Schicht in der Seitenleiste --,
    welche Verfahren es für einen Kreis gibt -- ein Polygon rechnet nach
    Janbu --, die Stellungen der Schalter einer Last und einer Wand,
    welche Werte eine Wand je Widerstand liest, die Stellungen der
    Schalter des Erdbebens: ob mit Erdbeben, und q_a -- Zone, Baugrund und
    Bauwerksklasse wählt man wie im Erdbeben eines Gebäudes --, die Arten
    einer Böschung und ob Wasser im Hang strömt.
    """
    return {"teile": [art.als_dict() for art in TEILE],
            "boden": {v.value: list(WERTE[v]) for v in Verhalten},
            "verfahren": stellungen(KREISVERFAHREN, bild="bo-verfahren"),
            "lastarten": stellungen(Lastart),
            "wandwiderstaende": stellungen(Wandwiderstand),
            "wand": {w.value: list(WANDWERTE[w]) for w in Wandwiderstand},
            "erdbeben": stellungen(Erdbeben), "verhaltensbeiwerte": stellungen(Verhaltensbeiwert),
            "arten": stellungen(Boeschungsart, bild="bo-art"),
            "hangwasser": stellungen(Hangwasser, bild="bo-hangwasser")}
