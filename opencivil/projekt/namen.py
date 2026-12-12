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

Ein Name, den das Werkzeug vergibt, steht in der Sprache dessen, der anlegt
(Schritt 6.5): ein Stamm ist ein Satz (:class:`~opencivil.core.sprache.T`),
und hier wird er zu Text in dieser Sprache -- «Dalle 1» statt «Platte 1».
Gespeichert wird gewoehnlicher Text: was einmal so heisst, bleibt so, auch
wenn die Sprache wechselt, wie ein Name, den der Benutzer schrieb. Gezaehlt
wird darum in der Sprache, in der benannt wird.
"""

from __future__ import annotations

from typing import Iterable

from opencivil.core.sprache import T, auf


def naechster_name(stamm: str, namen: Iterable[str], *, zwischen: str = " ",
                   sprache: str = "de") -> str:
    """
    «Platte 1», «Platte 2» … -- der erste, den es unter ``namen`` noch nicht
    gibt, mit dem Stamm in ``sprache``. Ein eigenes Material heisst ohne
    ``zwischen``: BE1, S2 -- sein Kuerzel ist kein Satz und bleibt.
    """
    stamm = str.__str__(auf(stamm, sprache))
    vergeben = set(namen)
    i = 1
    while f"{stamm}{zwischen}{i}" in vergeben:
        i += 1
    return f"{stamm}{zwischen}{i}"


def erster_name(stamm: str, sprache: str = "de") -> str:
    """Der erste Name einer Reihe, «Schicht 1» -- wo es noch keinen gibt, im frischen Pfahl."""
    return naechster_name(stamm, (), sprache=sprache)


def kopie_name(name: str, namen: Iterable[str], sprache: str = "de") -> str:
    """
    Der Name einer Kopie: «Decke über EG (Kopie)», dann «… (Kopie 2)» -- der
    erste, den es unter ``namen`` noch nicht gibt, in ``sprache``.
    """
    vergeben = set(namen)
    kandidat, i = T("{name} (Kopie)", name=name).auf(sprache), 2
    while kandidat in vergeben:
        kandidat, i = T("{name} (Kopie {i})", name=name, i=i).auf(sprache), i + 1
    return kandidat
