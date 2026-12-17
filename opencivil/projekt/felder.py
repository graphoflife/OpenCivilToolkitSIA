"""
opencivil/projekt/felder.py -- was an einem Feld einer Beschreibung steht.

VERANTWORTUNG:
Was ein Feld annehmen darf, steht an ihm selbst:

* sein Typ -- Text, Zahl, ganze Zahl, Schalter, Liste, Zuordnung, Eintrag,
  oder eine Wahl (:class:`~opencivil.core.wahl.Wahl`), deren Mitglieder es
  annimmt;
* eine Teilmenge davon (:func:`einer_von`) -- die Werte, die es gibt;
* bei der Kennung eines Materials die Arten, die es nehmen darf
  (:func:`~opencivil.projekt.materialfelder.materialfeld`) -- geprueft erst
  beim Aufbau, denn welches Material welche Art hat, weiss nur das Projekt;
* ein Text ohne Vorgabe ist Pflicht und darf nicht leer sein -- ausser einem
  Namen: ohne ihn haelt erst das Rechnen sein Bauteil an
  (:func:`~opencivil.projekt.lesen.inhalt_pruefen`);
* ein Bereich (:func:`bereich`) -- wo seine Zahl liegen muss;
* eine genaue Zahl als Text (:func:`bruchfeld`) -- «1/3», «0.25», wo es
  geht «∞»; der Kern liest sie ohne Rundung
  (:func:`~opencivil.algebra.text.bruch`).

Hier stehen die Merkmale und wie man sie liest: Typen, Wahlen, Bereiche und
Vorgaben, je Klasse einmal gesucht (:func:`feld_von`). Was der Leser daraus
macht, steht in :mod:`~opencivil.projekt.lesen`, was Masken und Zugang
erfahren, in :mod:`~opencivil.projekt.feldkatalog`. Bis 2026-12-11 stand
alles in :mod:`~opencivil.projekt.lesen`, und ein Feld wurde an vier
Stellen der Reihe nach unter allen gesucht.

WAHLEN SIND MITGLIEDER:
Ein Wahlfeld haelt das Mitglied seiner Wahl, nicht den Text: aus «hoch» in
der Datei wird ``Rissanforderung.HOCH``, und wer im Code einen Text
zuweist, bekommt ebenso das Mitglied (:func:`wahl_aus_text`, aufgerufen von
``Beschreibung.__setattr__``). Geschrieben wird der Text -- ``json.dumps``
schreibt eine Wahl als ihren Wert, die Dateien bleiben Zeichen fuer Zeichen
gleich. Bis 2026-10-17 hielten die Felder Text, und rund dreissig Stellen
machten daraus wieder das Mitglied. Dasselbe gilt fuer jeden Wert einer
Zuordnung von Wahlen, etwa den Wertesatz je Material (:func:`je_material`).
"""

from __future__ import annotations

import dataclasses
import enum
import functools
import typing
from typing import Any, Callable, Dict, Iterable, Optional, Tuple

from opencivil.core.bereich import Bereich
from opencivil.core.einheiten import EINHEITSLOS, Einheit, Groesse


@functools.lru_cache(maxsize=None)
def _felder(cls: type) -> Dict[str, dataclasses.Field]:
    """Die Felder einer Datenklasse nach Namen -- je Klasse einmal."""
    return {f.name: f for f in dataclasses.fields(cls)}


def feld_von(cls: type, name: str) -> dataclasses.Field:
    """Das Feld ``name`` einer Datenklasse."""
    return _felder(cls)[name]


def einer_von(moeglich: Iterable[Any], vorgabe: Any = dataclasses.MISSING) -> Any:
    """Ein Feld, das nur einen dieser Werte annimmt -- die Pruefung kennt sie von hier."""
    return dataclasses.field(default=vorgabe, metadata={"wahl": tuple(moeglich)})


def teil(fabrik: Callable[[], Any], *, heisst: str) -> Any:
    """
    Ein Feld, das einen ganzen Eintrag haelt -- die Grundbewehrung einer Lage,
    die Rechenwahl der Tragsicherheit --, mit dem Wort, unter dem es in
    Meldungen steht: wie die Maske es nennt, «Lage 2, Grund», nicht wie die
    Datei, «Lage 2, grund» (Benutzer, 2026-11-21). Ein Element einer Liste
    nennt seine Klasse (``IM_ORT``, :func:`~opencivil.projekt.meldung._ort`).
    """
    return dataclasses.field(default_factory=fabrik, metadata={"heisst": heisst})


def im_ort(f: dataclasses.Field) -> str:
    """Wie das Feld ``f`` als Teil eines Orts heisst -- sein Wort (:func:`teil`), sonst sein Name."""
    return f.metadata.get("heisst", f.name)


def je_material(vorgabe: Any, moeglich: Optional[Iterable[Any]] = None) -> Any:
    """
    Ein Feld, das je Material eine Wahl haelt, unter der Kennung des
    Materials -- den Wertesatz etwa. Ein Material ohne eigene Wahl waehlt
    ``vorgabe`` (:func:`vorgabe_je_material`); ``moeglich`` begrenzt die Wahl
    wie bei :func:`einer_von`. Eine Zuordnung und keine Liste: zwei Wahlen
    fuer dasselbe Material kann es so nicht geben. Bis 2026-11-20 hielt die
    Querschnittsanalyse eine Liste und wies doppelte Eintraege eigens ab.
    """
    metadata: Dict[str, Any] = {"je_material": vorgabe}
    if moeglich is not None:
        metadata["wahl"] = tuple(moeglich)
    return dataclasses.field(default_factory=dict, metadata=metadata)


def vorgabe_je_material(cls: type, feld: str) -> Any:
    """Was ein Material im Feld ``feld`` (:func:`je_material`) waehlt, solange es keine eigene Wahl hat."""
    return feld_von(cls, feld).metadata["je_material"]


def bereich(vorgabe: Any = dataclasses.MISSING, *, heisst: str,
            einheit: Optional[Einheit] = None, ueber: Optional[float] = None,
            ab: Optional[float] = None, bis: Optional[float] = None,
            unter: Optional[float] = None, bis_feld: Optional[str] = None,
            unter_feld: Optional[str] = None, bis_faktor: float = 1.0,
            quer_zu: Optional[Tuple[str, float]] = None,
            fabrik: Optional[Callable[[], Any]] = None, zeichen: Optional[str] = None) -> Any:
    """
    Ein Feld, dessen Zahl in einem :class:`Bereich` liegen muss -- eine
    Kriechzahl ab null etwa. Bei einer Liste von Zahlen gilt er fuer jede,
    und leer ist sie nie (:func:`~opencivil.projekt.lesen.inhalt_pruefen`); ihre Vorgabe kommt dann
    aus ``fabrik``. ``bis_feld`` nennt ein Feld, dessen Zahl diese nicht
    uebersteigt, ``unter_feld`` eines, unter dessen Zahl sie bleibt
    (:attr:`Bereich.bis_offen`) -- wie ``bis`` und ``unter``. ``zeichen``
    steht in einer engen Maske statt des Namens, der dann ihr Titel ist:
    «h_p» statt «Höhe der Rippe h_p» (:func:`~opencivil.projekt.feldkatalog.feldangaben`).
    """
    metadata: Dict[str, Any] = {
        "bereich": Bereich(heisst, einheit, ueber=ueber, ab=ab, bis=bis, unter=unter,
                           bis_feld=bis_feld or unter_feld, bis_faktor=bis_faktor,
                           bis_offen=unter_feld is not None, quer_zu=quer_zu)}
    if zeichen is not None:
        metadata["zeichen"] = zeichen
    if fabrik is not None:
        return dataclasses.field(default_factory=fabrik, metadata=metadata)
    return dataclasses.field(default=vorgabe, metadata=metadata)


@dataclasses.dataclass(frozen=True)
class Bruchfeld:
    """
    Was an einem Feld fuer eine genaue Zahl steht (:func:`bruchfeld`): wie
    es heisst und wo seine Zahl liegen muss, als :class:`Bereich` ohne
    Einheit -- und ob es «∞» nimmt.
    """

    bereich: Bereich
    unendlich: bool = False

    @property
    def heisst(self) -> str:
        return self.bereich.heisst

    def angabe(self) -> Dict[str, Any]:
        """Fuer die Masken: ein Textfeld, das Brueche nimmt -- und, wo es geht, «∞»."""
        return {"bruch": True, "heisst": self.heisst,
                **({"unendlich": True} if self.unendlich else {})}


def bruchfeld(vorgabe: Optional[str], *, heisst: str, unendlich: bool = False,
              ueber: Optional[float] = None, ab: Optional[float] = None,
              bis: Optional[float] = None) -> Any:
    """
    Ein Feld fuer eine genaue Zahl, als Text gespeichert: «1/3» bleibt ein
    Drittel, in der Datei wie in der Rechnung (:mod:`opencivil.algebra.text`).
    ``unendlich``: es nimmt auch «∞». Die Grenzen wie bei :func:`bereich`;
    geprueft wird vor dem Rechnen
    (:func:`~opencivil.projekt.lesen.widersprueche`) -- und vom Feld, bevor
    es einen Text nimmt (``eintrag_pruefen`` im Dienst). Ein ``Optional``
    darf leer bleiben, ``None``.
    """
    return dataclasses.field(default=vorgabe, metadata={
        "bruch": Bruchfeld(Bereich(heisst, ueber=ueber, ab=ab, bis=bis), unendlich)})


def als_groesse(eintrag: Any, feld: str) -> Groesse:
    """
    Die Zahl eines Feldes als Groesse, in der Einheit seines Bereichs -- der,
    in der die Maske sie zeigt (:func:`~opencivil.projekt.feldkatalog.feldangaben`); ohne Einheit
    einheitslos. So steht die Einheit einer Eingabe nur an ihrem Feld.
    """
    f = feld_von(type(eintrag), feld)
    return Groesse(getattr(eintrag, feld), f.metadata["bereich"].einheit or EINHEITSLOS)


@functools.lru_cache(maxsize=None)
def bereiche_der_felder(cls: type) -> Dict[str, Bereich]:
    """Die Bereiche der Felder einer Klasse, nach Feldnamen -- je Klasse einmal."""
    return {f.name: f.metadata["bereich"] for f in dataclasses.fields(cls)
            if "bereich" in f.metadata}


#: Ein Feld ohne Vorgabe.
KEINE = object()


def vorgabe_von(f: dataclasses.Field) -> Any:
    """Die Vorgabe eines Feldes -- auch eine aus ``default_factory`` --, sonst :data:`KEINE`."""
    if f.default is not dataclasses.MISSING:
        return f.default
    if f.default_factory is not dataclasses.MISSING:
        return f.default_factory()
    return KEINE


# ===========================================================================
# Die Typen der Felder
# ===========================================================================


@functools.lru_cache(maxsize=None)
def typen_der_felder(cls: type) -> Dict[str, Any]:
    """Die Typen der Felder, aufgeloest -- je Klasse einmal."""
    return typing.get_type_hints(cls)


def ist_wahl(typ: Any) -> bool:
    return isinstance(typ, type) and issubclass(typ, enum.Enum)


@functools.lru_cache(maxsize=None)
def _wahlfelder(cls: type) -> Dict[str, type]:
    """Je Wahlfeld einer Datenklasse seine Wahl -- je Klasse einmal."""
    return {name: typ for name, typ in typen_der_felder(cls).items() if ist_wahl(typ)}


@functools.lru_cache(maxsize=None)
def _wahlzuordnungen(cls: type) -> Dict[str, type]:
    """Je Feld, das eine Zuordnung von Wahlen haelt (:func:`je_material`), die Wahl seiner Werte."""
    heraus = {}
    for name, typ in typen_der_felder(cls).items():
        art, innen = art_von(typ)
        if art == "zuordnung" and ist_wahl(innen):
            heraus[name] = innen
    return heraus


def wahl_von(cls: type, feld: str) -> tuple:
    """Was ein Wahlfeld annehmen kann -- seine Teilmenge, sonst jedes Mitglied seiner Wahl."""
    f = feld_von(cls, feld)
    return tuple(f.metadata.get("wahl") or _wahlfelder(cls)[feld])


def wahl_aus_text(cls: type, feld: str, wert: Any) -> Any:
    """
    Text in einem Wahlfeld wird sein Mitglied -- beim Lesen einer Datei und
    wo Python einen Text zuweist. Ein Text, den es nicht gibt, bleibt Text:
    die Pruefung meldet ihn dann mit seinem Ort (:func:`~opencivil.projekt.lesen.felder_pruefen`).
    """
    wahl = _wahlfelder(cls).get(feld)
    if wahl is not None:
        return _mitglied(wahl, wert)
    wahl = _wahlzuordnungen(cls).get(feld)
    if wahl is not None and isinstance(wert, dict):
        return {schluessel: _mitglied(wahl, w) for schluessel, w in wert.items()}
    return wert


def _mitglied(wahl: type, wert: Any) -> Any:
    """Ein Text als Mitglied der Wahl -- ein Text, den es nicht gibt, bleibt Text."""
    if not isinstance(wert, str) or isinstance(wert, wahl):
        return wert
    try:
        return wahl(wert)
    except ValueError:
        return wert


def art_von(typ: Any):
    """
    Was fuer ein Feld es ist: ``optional``, ``liste``, ``zuordnung``,
    ``eintrag`` -- mit dem Typ darin -- oder ein Blatt.
    """
    herkunft = typing.get_origin(typ)
    argumente = typing.get_args(typ)
    if herkunft is typing.Union:
        innen = [a for a in argumente if a is not type(None)]
        return "optional", innen[0]
    if herkunft is list:
        return "liste", argumente[0]
    if herkunft is dict:
        return "zuordnung", argumente[1]
    if dataclasses.is_dataclass(typ):
        return "eintrag", typ
    return "blatt", typ
