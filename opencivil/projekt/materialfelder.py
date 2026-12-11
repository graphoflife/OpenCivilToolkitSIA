"""
opencivil/projekt/materialfelder.py -- die Felder, die auf ein Material des Projekts zeigen.

VERANTWORTUNG:
Ein Materialfeld (:func:`materialfeld`) sagt selbst, welche Arten von
Material es nimmt und wann sein Material in die Rechnung eingeht
(:class:`Wenn`). Alles andere folgt daraus, ohne dass es ein zweites Mal
dasteht:

* welche Materialien ein Bauteil vor dem Loeschen schuetzt -- nur, wo sie
  wirken (:func:`wirkende`; Benutzer, 2026-12-10). Dieselben prueft der
  Aufbau, bevor er rechnet;
* welches Material ein neuer Eintrag nimmt -- je Feld das erste seiner
  ersten Art (:func:`ersten_setzen`), und wo die Oberflaeche es setzt
  (:func:`erste_materialien`, im Katalog);
* was der Aufbau liest (:func:`~opencivil.projekt.aufbau.kern.material_von`)
  und was die Maske zeigt: die Arten (``stoffe``) und wann die Wahl dasteht
  (``wirkt``) kommen mit den Feldangaben
  (:func:`~opencivil.projekt.lesen.feldangaben`).

Bis 2026-12-11 trugen 12 von 20 Feldern ihre Arten. Die anderen standen in
elf Aufrufen im Aufbau, in sieben Tafeln ``ERSTE_MATERIALIEN``, in neun
eigenen ``materialien()`` und in den Masken -- und wann das Wasser einer
Boeschung wirkt, baute boeschung.js nach.

DURCH DEN EINTRAG:
Gesucht wird durch die Werte, wie sie dastehen: durch jeden Teil, jede Liste
und jede Zuordnung von Eintraegen (:func:`materialfelder`). Ein Feld in
einem Element einer Liste hat seinen Weg mit der Stelle,
``stabmaterialien/0/stoff``.
"""

from __future__ import annotations

import dataclasses
import enum
from dataclasses import dataclass
from typing import Any, Dict, Iterable, Iterator, List, Mapping, Optional, Tuple


@dataclass(frozen=True)
class Wenn:
    """
    Wann das Material eines Felds wirkt (:func:`materialfeld`): wenn einer der
    ``faelle`` ganz zutrifft. Ein Fall nennt je Feld des Eintrags die
    Stellungen, in denen es wirkt; ein Feld in einem Teil steht mit seinem Weg
    («hang/grundwasser»), eine Liste als ja, sobald sie Eintraege hat.

    Als Daten, nicht als Funktion: die Maske liest dieselbe Regel
    (:meth:`als_liste`) und zeigt die Wahl nur, wo das Material wirkt.
    """

    faelle: Tuple[Mapping[str, Tuple[Any, ...]], ...]

    def __call__(self, eintrag: Any) -> bool:
        return any(all(stellung(eintrag, weg) in werte for weg, werte in fall.items())
                   for fall in self.faelle)

    def als_liste(self) -> List[Dict[str, List[Any]]]:
        """Fuer die Maske: je Fall je Weg die Stellungen -- eine Wahl als ihr Wert."""
        return [{weg: [w.value if isinstance(w, enum.Enum) else w for w in werte]
                 for weg, werte in fall.items()} for fall in self.faelle]


def wenn(weg: str, *stellungen: Any) -> Wenn:
    """Das Material wirkt, wenn das Feld ``weg`` eine der ``stellungen`` hat."""
    return Wenn(({weg: stellungen},))


def stellung(eintrag: Any, weg: str) -> Any:
    """Der Wert auf dem Weg ``weg`` -- eine Liste als ja, sobald sie Eintraege hat."""
    wert = eintrag
    for schritt in weg.split("/"):
        wert = getattr(wert, schritt)
    return bool(wert) if isinstance(wert, list) else wert


def materialfeld(*arten: str, wirkt: Optional[Wenn] = None) -> Any:
    """
    Ein Feld mit der Kennung eines Materials des Projekts, leer, solange
    keines gewaehlt ist -- mit den Arten, die es nehmen darf, und wann sein
    Material wirkt: ohne ``wirkt`` immer. Ein neuer Eintrag nimmt das erste
    Material der ersten Art (:func:`ersten_setzen`). Seit 2026-11-26 nimmt
    eine Flaeche der Querschnittsanalyse Beton, Baustahl oder Holz; bis dahin
    stand «beton» an drei Stellen fest.
    """
    return dataclasses.field(default="", metadata={"stoffe": tuple(arten), "wirkt": wirkt})


def _feld(cls: type, feld: str) -> dataclasses.Field:
    return next(f for f in dataclasses.fields(cls) if f.name == feld)


def stoffe_des_felds(cls: type, feld: str) -> Tuple[str, ...]:
    """Die Arten von Material, die das Feld ``feld`` nimmt (:func:`materialfeld`)."""
    return _feld(cls, feld).metadata["stoffe"]


def wirkt(eintrag: Any, feld: str) -> bool:
    """Ob das Material im Feld ``feld`` des Eintrags wirkt (:class:`Wenn`)."""
    return _wirkt(_feld(type(eintrag), feld), eintrag)


def _wirkt(f: dataclasses.Field, traeger: Any) -> bool:
    bedingung = f.metadata["wirkt"]
    return bedingung is None or bedingung(traeger)


def materialfelder(eintrag: Any, weg: Tuple[str, ...] = ()
                   ) -> Iterator[Tuple[Tuple[str, ...], Any, dataclasses.Field]]:
    """
    Jedes Materialfeld unter ``eintrag``, in der Folge der Felder: sein Weg,
    der Eintrag, der es traegt, und das Feld -- siehe Dateikopf.
    """
    for f in dataclasses.fields(eintrag):
        wert, hier = getattr(eintrag, f.name), (*weg, f.name)
        if "stoffe" in f.metadata:
            yield hier, eintrag, f
        elif isinstance(wert, (list, dict)):
            for stelle, teil in (enumerate(wert) if isinstance(wert, list) else wert.items()):
                yield from _darin(teil, (*hier, str(stelle)))
        else:
            yield from _darin(wert, hier)


def _darin(wert: Any, weg: Tuple[str, ...]
           ) -> Iterator[Tuple[Tuple[str, ...], Any, dataclasses.Field]]:
    """Die Materialfelder in ``wert``, wenn es ein Eintrag ist -- sonst keine."""
    if dataclasses.is_dataclass(wert) and not isinstance(wert, type):
        yield from materialfelder(wert, weg)


def wirkende(eintrag: Any) -> List[str]:
    """
    Die Kennungen der Materialien, auf die ``eintrag`` zeigt, wo sie wirken --
    jede einmal, in der Folge ihrer Felder. Ein Verweis, der gerade nicht
    wirkt -- das Wasser eines undrainierten Bodens --, schuetzt sein Material
    nicht vor dem Loeschen (Benutzer, 2026-12-10).
    """
    gesehen: Dict[str, None] = {}
    for _, traeger, f in materialfelder(eintrag):
        kennung = getattr(traeger, f.name)
        if kennung and _wirkt(f, traeger):
            gesehen[kennung] = None
    return list(gesehen)


def erstes_material(materialien: Iterable[Any], art: str) -> str:
    """
    Die Kennung des ersten Materials der Art ``art`` unter ``materialien`` --
    leer ohne eines. Damit fuellt ein neuer Eintrag seine Materialfelder
    (:func:`ersten_setzen`).
    """
    return next((m.kennung for m in materialien if m.art == art), "")


def ersten_setzen(eintrag: Any, materialien: Iterable[Any]) -> None:
    """
    Setzt jedes leere Materialfeld unter ``eintrag`` auf das erste Material
    seiner ersten Art aus ``materialien`` -- auch wo es gerade nicht wirkt:
    wer den Pfahl zum Bohrpfahl macht, findet den Beton schon gewaehlt. Ein
    gewaehltes bleibt, wie der Beton einer Platte, die ein Skript mit
    ``beton=`` anlegt. Nur fuer einen neuen Eintrag: in einer gezeichneten
    Flaeche hiesse ein leeres Material eine Aussparung.
    """
    vorhanden = list(materialien)
    for _, traeger, f in materialfelder(eintrag):
        if not getattr(traeger, f.name):
            setattr(traeger, f.name, erstes_material(vorhanden, f.metadata["stoffe"][0]))


def erste_materialien(eintrag: Any) -> Dict[str, str]:
    """
    Fuer die Oberflaeche, die einen neuen Eintrag selbst anlegt: je
    Materialfeld eines frischen ``eintrag``, auf seinem Weg, die Art, deren
    erstes Material es nimmt -- wie :func:`ersten_setzen`.
    """
    return {"/".join(weg): f.metadata["stoffe"][0] for weg, _, f in materialfelder(eintrag)}
