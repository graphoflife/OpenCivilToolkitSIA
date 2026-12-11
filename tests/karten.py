"""
Die Karten der Zusammenfassung, wie die Seite sie bekommt -- fuer Tests, die
eine Zeile, eine Tabelle oder einen Satz darin pruefen.

Seit 2026-12-11 liefert der Dienst je Bauteil die Liste seiner Karten
(:func:`opencivil.bericht.zusammenfassung.karten`). Vorher hiess es
``daten["zusammenfassungen"][k]["zeilen"]`` fuer die Nachweise, ``["angaben"]``
und ``["bewehrung"]`` fuer was darueber stand, ``["hinweise"]`` und
``["stille"]`` fuer was darunter, und ``daten["kennzahlen"][k]``,
``["schubfluesse"]``, ``["produkte"]`` und ``["ohne_nachweis"]`` daneben.
Jede Funktion hier nimmt die Liste eines Bauteils,
``daten["zusammenfassungen"][kennung]``.
"""

import re
from typing import List, Optional


def karte(karten: List[dict], art: str) -> dict:
    """Die Karte ``art`` -- ``angaben``, ``uebersicht``, ``nachweise`` … Fehlt sie, scheitert der Test."""
    (gefunden,) = [k for k in karten if k["art"] == art]
    return gefunden


def arten(karten: List[dict]) -> List[str]:
    """Welche Karten das Bauteil hat, in ihrer Folge."""
    return [k["art"] for k in karten]


def block(karten: List[dict], art: str) -> dict:
    """Die eine Gleichung oder Tabelle der Karte ``art``, wie die Herleitung sie bekommt."""
    (gefunden,) = karte(karten, art)["bloecke"]
    return gefunden


def zeilen(karten: List[dict], art: str = "nachweise") -> List[dict]:
    """
    Je Zeile der Tabelle ihre Zellen und ihr Auge, wie die Seite sie
    zusammensetzt: ``zellen``, ``ziel``, ``bezeichnung``, ``erklaerung`` und
    ``stand``. Ohne Tabelle keine Zeile.
    """
    k = karte(karten, art)
    if not k["bloecke"]:
        return []
    (tabelle,) = k["bloecke"]
    return [{"zellen": z, **auge} for z, auge in zip(tabelle["zeilen"], k["augen"])]


def saetze(karten: List[dict], art: str = "nachweise", satzart: Optional[str] = None) -> List[str]:
    """Die Saetze unter der Karte ``art`` -- mit ``satzart`` nur die dieser Art."""
    return [s["text"] for s in karte(karten, art)["saetze"] if satzart in (None, s["art"])]


def grad(satz: str) -> float:
    """Der Erfuellungsgrad in einem Satz ueber einen still verfehlten Nachweis."""
    return float(re.search(r"α_eff = ([\d.]+)", satz)[1])
