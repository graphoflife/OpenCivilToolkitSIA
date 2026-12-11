"""
opencivil/projekt/namen.py -- wie ein neuer Eintrag und eine Kopie heissen.

VERANTWORTUNG:
Der erste Name, den es noch nicht gibt: «Platte 1», «Lastfall 4»,
«Decke über EG (Kopie 2)». Nicht die Zahl der Eintraege plus eins: nach dem
Loeschen ergaebe das einen Namen, den es schon gibt, und gleiche Namen
weist der Kern ab. Es benennen damit «+» und ⧉ einer App
(:meth:`~opencivil.projekt.projekt.Projekt.eintrag_anlegen`), «+» der
Lastfaelle und Kombinationen eines Bauteils
(:class:`~opencivil.projekt.faelle.MitFaellen`) und ein neues Projekt der
Mappe, dazu ein eigenes Material (BE1, S2). Die Seite benennt eine neue
Zeile, ein neues Projekt und im Fenster «Neues Material» das eigene gleich
(``naechsterName`` in web/js/zustand.js); ein Test haelt beide gleich.

Bis 2026-12-11 in opencivil/projekt/projekt.py -- dort erreichten die Faelle
eines Bauteils sie nicht, ohne dass das Projekt sich selbst importierte.
"""

from __future__ import annotations

from typing import Iterable


def naechster_name(stamm: str, namen: Iterable[str], zwischen: str = " ") -> str:
    """
    «Platte 1», «Platte 2» … -- der erste, den es unter ``namen`` noch nicht
    gibt. Ein eigenes Material heisst ohne ``zwischen``: BE1, S2.
    """
    vergeben = set(namen)
    i = 1
    while f"{stamm}{zwischen}{i}" in vergeben:
        i += 1
    return f"{stamm}{zwischen}{i}"


def kopie_name(name: str, namen: Iterable[str]) -> str:
    """
    Der Name einer Kopie: «Decke über EG (Kopie)», dann «… (Kopie 2)» -- der
    erste, den es unter ``namen`` noch nicht gibt.
    """
    vergeben = set(namen)
    kandidat, i = f"{name} (Kopie)", 2
    while kandidat in vergeben:
        kandidat, i = f"{name} (Kopie {i})", i + 1
    return kandidat
