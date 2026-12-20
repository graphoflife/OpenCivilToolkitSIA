"""
opencivil/projekt/netz.py -- Knoten mit Kennungen, und wie neue dazukommen.

VERANTWORTUNG:
Eine Zeichnung aus Knoten und Elementen, die auf sie verweisen, braucht zwei
Regeln. Jede steht hier einmal:

1. **Eine Kennung kommt nie wieder** (Benutzer, 2026-11-19). Wer Kennungen
   vergibt -- das Projekt, ein Bauteil --, merkt sich je Vorsilbe die
   hoechste je vergebene Nummer (``vergeben``); die neue liegt darueber. Nach
   K1, K2, K7 kommt K8, nicht K3 -- und nach dem Loeschen von K8 kommt K9,
   nicht wieder K8. Bis 2026-11-19 zaehlte nur, was noch da war. Eine
   Meldung, eine Auswahl oder eine Diagrammzeile, die auf ein geloeschtes
   Element zeigt, zeigt dann ins Leere -- und nicht auf ein anderes, das
   zufaellig dieselbe Kennung erbte. Wer Kennungen selbst schreibt, statt
   sie vergeben zu lassen -- der MCP-Zugang --, haelt sich an dieselbe
   Regel (:func:`von_hand`).
2. **Gleiche Koordinaten sind ein Knoten.** Wer einen Punkt anlegt, der genau
   auf einem bestehenden Knoten liegt, bekommt diesen. So haengen Elemente,
   die sich in einem Punkt treffen, am selben Knoten und bewegen sich
   gemeinsam.

Dazu, wie ein Teil auf Knoten zeigt (:class:`Form`), und die Tafel der
Teile eines Bauteils mit Zeichnung (:class:`Teilart`, ``TEILE``): ihre
Listen, Vorsilben und Namen, fuer Kern und Zeichenfenster einmal.

Genau gleich, nicht beinahe: was zusammengehoert, faengt das Zeichenfenster
beim Zeichnen. Eine Toleranz hier wuerde zwei Punkte, die jemand absichtlich
einen Hundertstelmillimeter auseinander gesetzt hat, stillschweigend vereinen.

Allgemein gehalten: der Baukasten kennt weder Beton noch Querschnitt, nur
Knoten mit Kennung und Koordinaten -- zwei in der Ebene, drei im Raum. Das Zeichenfenster im Browser folgt
denselben Regeln (``web/js/cad_modell.js``), damit es nichts anlegt, was der
Kern anders saehe; der Kern haengt von ihm nicht ab.
"""

from __future__ import annotations

import dataclasses
import re
from dataclasses import dataclass
from typing import (Any, Callable, Dict, Iterable, Iterator, List, Mapping, Optional, Sequence,
                    Tuple, Union)

from opencivil.core.sprache import T
from opencivil.projekt.feldkatalog import katalogname
from opencivil.projekt.lesen import lesen
from opencivil.projekt.meldung import ProjektFehler, gemeldet, ort_von

#: Ein Ort beim Zeichnen ohne Oberflaeche: die Kennung eines Knotens oder
#: seine Koordinaten, in den Achsen und der Einheit des Bauteils -- ``(x, y)``
#: in m in der Decke, ``(y, z)`` in mm im Querschnitt.
Ort = Union[str, Sequence[float]]

#: Wie eine Kennung gebaut ist, die :func:`neue_kennung` vergibt: Vorsilbe und Nummer, ``LF3``.
_GEBAUT = re.compile(r"(\D+)(\d+)")


def nummer(kennung: str, vorsilbe: str) -> Optional[int]:
    """Die Zahl hinter der Vorsilbe -- ``None``, wenn die Kennung anders gebaut ist."""
    rest = kennung[len(vorsilbe):]
    return int(rest) if kennung.startswith(vorsilbe) and rest.isdigit() else None


def neue_kennung(besitzer: Any, vorsilbe: str, vorhandene: Iterable[str]) -> str:
    """
    Eine neue Kennung mit dieser Vorsilbe -- ueber jeder, die ``besitzer`` je
    vergeben hat, und ueber jeder der ``vorhandene``n: eine Datei, die noch
    keine Zaehlung kennt, hat nur sie. Der Besitzer merkt sich die neue.
    """
    n = max([besitzer.vergeben.get(vorsilbe, 0),
             *(nummer(k, vorsilbe) or 0 for k in vorhandene)]) + 1
    besitzer.vergeben[vorsilbe] = n
    return f"{vorsilbe}{n}"


def von_hand(alt: Any, neu: Any, wo: str) -> None:
    """
    Regel 1 fuer ein Bauteil, das jemand als Ganzes selbst schreibt, mit den
    Kennungen seiner Elemente -- ueber den MCP-Zugang (:mod:`opencivil.mcp`):
    jede Kennung in ``neu``, die ``alt`` nicht hat, liegt ueber jeder Nummer,
    die ``alt`` je vergeben hat. Sonst traefe ein Diagramm, das noch auf
    einen geloeschten Lastfall zeigt, einen neuen. ``neu`` merkt sich danach
    je Vorsilbe die hoechste Nummer. Eine Kennung anderer Form als ``LF3``
    vergibt :func:`neue_kennung` nie; sie zaehlt hier nicht.
    """
    alte = set(_kennungen(alt))
    hoechste = _hoechste(alt.vergeben, alte)
    for kennung in _kennungen(neu):
        gebaut = _GEBAUT.fullmatch(kennung)
        if kennung in alte or gebaut is None:
            continue
        vorsilbe, n = gebaut[1], int(gebaut[2])
        if n <= hoechste.get(vorsilbe, 0):
            raise ProjektFehler(T("die Kennung '{kennung}' gab es hier schon – eine Kennung "
                                  "kommt nie wieder. Frei ist '{frei}'.", kennung=kennung,
                                  frei=f"{vorsilbe}{hoechste[vorsilbe] + 1}"), wo=wo)
    for vorsilbe, n in neu.vergeben.items():
        hoechste[vorsilbe] = max(n, hoechste.get(vorsilbe, 0))
    neu.vergeben = _hoechste(hoechste, _kennungen(neu))


def _hoechste(vergeben: Mapping[str, int], kennungen: Iterable[str]) -> Dict[str, int]:
    """``vergeben``, hochgezaehlt auf die Nummer jeder dieser Kennungen, wo sie darueber liegt."""
    hoechste = dict(vergeben)
    for kennung in kennungen:
        gebaut = _GEBAUT.fullmatch(kennung)
        if gebaut is not None:
            hoechste[gebaut[1]] = max(int(gebaut[2]), hoechste.get(gebaut[1], 0))
    return hoechste


def _kennungen(eintrag: Any) -> Iterator[str]:
    """Die Kennungen der Elemente unter ``eintrag``, auch tiefer -- nicht seine eigene."""
    for f in dataclasses.fields(eintrag):
        yield from _darin(getattr(eintrag, f.name))


def _darin(wert: Any) -> Iterator[str]:
    if dataclasses.is_dataclass(wert):
        if isinstance(getattr(wert, "kennung", None), str):
            yield wert.kennung
        yield from _kennungen(wert)
    elif isinstance(wert, (list, tuple, dict)):
        for teil in wert.values() if isinstance(wert, dict) else wert:
            yield from _darin(teil)


class Netz:
    """
    Die Knoten einer Zeichnung -- mit dem Zusammenfuehren gleicher Koordinaten.

    ``besitzer`` ist das Bauteil: neue Knoten werden an seine Liste
    ``knoten`` angehaengt, ihre Kennung zaehlt es (:func:`neue_kennung`).
    Jeder Knoten hat ``kennung`` und seine Koordinaten -- wie sie
    heissen, sagt ``achsen``: ``y`` und ``z`` im Querschnitt, ``x`` und ``z``
    im Balkensystem, ``x``, ``y`` und ``z`` im 3D-Balkensystem. ``neu`` baut
    einen aus Kennung und Lage -- so bleibt der Baukasten bei der Klasse, die
    die Beschreibung speichert, ohne sie zu kennen. ``zahl`` macht aus einer
    Koordinate, wie sie gespeichert ist, die Zahl, die verglichen wird: eine
    Kommazahl -- im Balkensystem analytisch einen Bruch aus «1/3», und
    «0.5» ist dort derselbe Ort wie «1/2».
    """

    def __init__(self, besitzer: Any, neu: Callable[..., Any], vorsilbe: str = "K",
                 achsen: Tuple[str, ...] = ("y", "z"),
                 zahl: Callable[[Any], Any] = float) -> None:
        self.besitzer = besitzer
        self.knoten: List[Any] = besitzer.knoten
        self.neu = neu
        self.vorsilbe = vorsilbe
        self.achsen = achsen
        self.zahl = zahl
        self._an: Dict[Tuple[Any, ...], str] = {}
        self._lage: Dict[str, Tuple[Any, ...]] = {}
        for k in self.knoten:
            self._merken(k)

    def _merken(self, k: Any) -> None:
        lage = tuple(self.zahl(getattr(k, achse)) for achse in self.achsen)
        self._an.setdefault(lage, k.kennung)
        self._lage[k.kennung] = lage

    def an(self, *koordinaten: Any) -> str:
        """Die Kennung des Knotens an diesen Koordinaten -- angelegt, wenn es dort noch keinen gibt."""
        lage = tuple(self.zahl(c) for c in koordinaten)
        if len(lage) != len(self.achsen):
            raise ValueError(f"Ein Knoten hat {len(self.achsen)} Koordinaten "
                             f"({', '.join(self.achsen)}), nicht {len(lage)}.")
        if lage not in self._an:
            k = self.neu(neue_kennung(self.besitzer, self.vorsilbe, self._lage), *lage)
            self.knoten.append(k)
            self._merken(k)
        return self._an[lage]

    def bei(self, ort: Ort) -> str:
        """Die Kennung an ``ort`` -- steht dort keine, ein Punkt: der Knoten dort (:meth:`an`)."""
        return ort if isinstance(ort, str) else self.an(*ort)

    def lage(self, kennung: str) -> Optional[Tuple[Any, ...]]:
        """Wo der Knoten liegt -- ``None``, wenn es ihn nicht gibt."""
        return self._lage.get(kennung)


# ===========================================================================
# Die Teile einer Zeichnung
# ===========================================================================


@dataclass(frozen=True)
class Form:
    """
    Wie ein Teil auf Knoten zeigt -- in jeder Zeichnung gleich, auch im
    Zeichenfenster (``web/js/cad_modell.js``, unter demselben ``wort``).
    """

    wort: str
    """Wie die Seite sie nennt: ``punkt``, ``linie``, ``zug`` oder ``flaeche``."""

    felder: Tuple[str, ...]
    """Die Felder, die auf Knoten zeigen."""

    knoten: Callable[[Any], Tuple[str, ...]]
    """Die Knoten eines Teils, der Reihe nach."""

    verweise: Callable[[Callable[[Ort], str], Any], Dict[str, Any]]
    """
    Die Felder eines neuen Teils, die auf Knoten zeigen, aus seinen Orten --
    einem bei einem Punkt, sonst der Reihe nach --, je Ort mit seinem Knoten.
    """


def _reihe(knoten: Callable[[Ort], str], orte: Sequence[Ort]) -> Dict[str, Any]:
    return {"knoten": [knoten(o) for o in orte]}


#: An einem Knoten -- eine Stütze, ein Lager, ein Gleitkreis um seinen Mittelpunkt.
PUNKT = Form("punkt", ("knoten",), lambda t: (t.knoten,),
             lambda knoten, ort: {"knoten": knoten(ort)})

#: Von einem Knoten zum anderen.
LINIE = Form("linie", ("von", "bis"), lambda t: (t.von, t.bis),
             lambda knoten, orte: {"von": knoten(orte[0]), "bis": knoten(orte[1])})

#: Ein offener Linienzug, Knoten um Knoten -- eine Schicht der Böschung.
ZUG = Form("zug", ("knoten",), lambda t: tuple(t.knoten), _reihe)

#: Ein Umriss aus Knoten -- eine Platte, eine Öffnung.
FLAECHE = Form("flaeche", ("knoten",), lambda t: tuple(t.knoten), _reihe)


@dataclass(frozen=True)
class Teilart:
    """
    Eine Zeile der Tafel ``TEILE`` eines Bauteils mit Zeichnung: eine Liste
    seiner Teile. Daraus folgen ihre Kennungen, die Meldungen über doppelte
    Kennungen und Verweise ins Leere
    (:mod:`opencivil.projekt.aufbau.zeichnung`) und im Zeichenfenster Arten,
    Vorlagen, Anlegen und Titel, über den Katalog (``teile``). Bis
    2026-12-11 stand das je App in bis zu sieben Listen, in Python und
    JavaScript.
    """

    liste: str
    """Die Liste des Bauteils: ``platten``, ``gleitkreise``, …"""

    klasse: type
    """Die Klasse ihrer Teile -- unter deren Namen stehen im Katalog Vorlage und Felder."""

    vorsilbe: str
    """Womit ihre Kennungen beginnen: «P» -- P1, P2."""

    heisst: str
    """Wie eines heisst: «Platte P2»."""

    mehrzahl: str
    """Wie mehrere heissen: «3 Platten»."""

    form: Optional[Form]
    """Wie eines auf Knoten zeigt -- ``None``, wenn man es nicht zeichnet: die Querlast."""

    def als_dict(self) -> Dict[str, Any]:
        """Für die Seite: ``vorlage`` ist der Name der Klasse im Katalog, ``form`` ihr Wort."""
        return {"liste": self.liste, "vorsilbe": self.vorsilbe, "heisst": self.heisst,
                "mehrzahl": self.mehrzahl, "form": self.form.wort if self.form else None,
                "vorlage": katalogname(self.klasse)}


def teilart(teile: Sequence[Teilart], liste: str) -> Teilart:
    """Die Art der Teile der Liste ``liste`` -- aus der Tafel ``TEILE`` eines Bauteils."""
    return next(art for art in teile if art.liste == liste)


class ZeichnungInDerEbene:
    """
    Zeichnen ohne Oberflaeche fuer ein Bauteil, das in der Ebene ``x``, ``y``
    gezeichnet wird: Decke, Mauerwerk, Fachwerkmodell und Boeschung in m,
    Durchstanzen in mm. Bis 2026-12-03 stand das in jeder der vier Klassen
    woertlich gleich, beim Durchstanzen bis 2026-12-11.
    """

    KNOTEN: type
    """Die Klasse der Knoten -- gebaut aus Kennung, ``x`` und ``y``."""

    TEILE: Tuple[Teilart, ...]
    """
    Die Arten seiner Teile, in der Folge, in der ein Klick im Zeichenfenster
    trifft: ein Punkt vor einer Linie vor einer Fläche, und was auf anderem
    liegt -- eine Last, ein Loch -- vor diesem.
    """

    knoten: List[Any]

    def lagen(self) -> Dict[str, Tuple[float, float]]:
        """Kennung -> ``(x, y)`` jedes Knotens, in m."""
        return {k.kennung: (k.x, k.y) for k in self.knoten}

    def netz(self) -> Netz:
        """Die Knoten zum Weiterzeichnen: gleiche Koordinaten sind ein Knoten."""
        return Netz(self, neu=self.KNOTEN, achsen=("x", "y"))

    def _zeichnen(self, liste: str, orte: Any, felder: Mapping[str, Any]) -> Any:
        """
        Ein neues Teil der Liste ``liste`` an ``orte`` -- einem bei einem
        Punkt, sonst der Reihe nach --, wie :meth:`_anlegen`.
        """
        netz = self.netz()
        verweise = teilart(self.TEILE, liste).form.verweise(netz.bei, orte)
        return self._anlegen(liste, {**verweise, **felder})

    def _anlegen(self, liste: str, felder: Mapping[str, Any]) -> Any:
        """
        Ein neues Teil der Liste ``liste`` mit der naechsten Kennung, gelesen
        aus ``felder`` wie aus der Datei, und angehaengt. Eine Meldung nennt
        das Bauteil und die Art: «Decke 'EG': Platte».
        """
        art = teilart(self.TEILE, liste)
        teile = getattr(self, liste)
        eintrag = lesen(art.klasse, felder, gemeldet(ort_von(self), art.heisst), art.klasse(
            kennung=neue_kennung(self, art.vorsilbe, (e.kennung for e in teile))))
        teile.append(eintrag)
        return eintrag
