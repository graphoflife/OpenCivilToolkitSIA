"""
werkzeug/liesmich.py -- das LIESMICH eines Pakets, aus der Anleitung im Notizbuch.

EINE STELLE:
Wie man das Programm holt, startet, einrichtet und wieder entfernt, steht
in der Anleitung «Installation» des Notizbuchs (:data:`ANLEITUNG`), je
System ein Abschnitt ``## Linux``, ``## Windows`` … Das LIESMICH im Paket
eines Systems ist sein Abschnitt, als gewöhnlicher Text
(:func:`als_text`): im Paket steht dasselbe wie in der Dokumentation der
Seite.

NUR, WAS TEXT BLEIBT:
Der Abschnitt darf darum nur, was sich ohne Verlust als Text schreiben
lässt: Absätze, Listen, Überschriften ``###``, Codeblöcke, ``**fett**``,
```Code``` und Adressen in ``<…>``. Ein Link ins Notizbuch, ein Bild, eine
Formel hat im Paket kein Ziel -- daran bricht der Bau ab und nennt die
Zeile, statt einen halben Satz ins Paket zu legen.

Kein fremdes Paket: ``re`` aus der Standardbibliothek.
"""

from __future__ import annotations

import re
from pathlib import Path, PurePosixPath
from typing import List, Tuple

#: Die Anleitung, vom Repo -- und vom Programm im Paket -- aus gesehen.
ANLEITUNG = PurePosixPath("notizbuch/Anleitungen/Installation.md")

#: Auszeichnung, die als Text keinen Sinn hat: steht sie nach dem
#: Umschreiben (:func:`_zeile`) noch da, bricht der Bau ab.
_FREMD = re.compile(r"^\s*[#>]|[\[\]`$<>|]|\*\*|==|~~|%%")


class LiesmichFehler(ValueError):
    """Der Abschnitt fehlt, oder er lässt sich nicht als Text schreiben."""


def lesen(wurzel: Path) -> str:
    """Die Anleitung unter ``wurzel``, dem Repo."""
    return (wurzel / ANLEITUNG).read_text(encoding="utf-8")


def abschnitt(anleitung: str, system: str) -> List[Tuple[int, str]]:
    """Die Zeilen des Abschnitts ``## system`` bis zum nächsten ``##``, je mit ihrer Nummer."""
    zeilen = anleitung.splitlines()
    try:
        anfang = zeilen.index(f"## {system}")
    except ValueError:
        raise LiesmichFehler(f"{ANLEITUNG.name} hat keinen Abschnitt «## {system}».") from None
    ende = next((i for i in range(anfang + 1, len(zeilen)) if zeilen[i].startswith("## ")),
                len(zeilen))
    return [(i + 1, zeilen[i]) for i in range(anfang + 1, ende)]


def als_text(anleitung: str, system: str, titel: str, schluss: str) -> str:
    """
    Der Abschnitt ``## system`` als Text: oben ``titel``, doppelt
    unterstrichen; jede Überschrift ``###`` einfach unterstrichen, mit zwei
    Leerzeilen davor; Codeblöcke um vier Zeichen eingerückt; am Ende
    ``schluss``.
    """
    zeilen = [titel, "=" * len(titel)]
    im_code = False
    for nummer, zeile in abschnitt(anleitung, system):
        if zeile.startswith("```"):
            im_code = not im_code
        elif im_code:
            zeilen.append(f"    {zeile}".rstrip())
        elif zeile.startswith("### "):
            while not zeilen[-1]:
                zeilen.pop()
            kopf = zeile[4:].strip()
            zeilen += ["", "", kopf, "-" * len(kopf)]
        elif not zeile.strip():
            if zeilen[-1]:
                zeilen.append("")
        else:
            text = _zeile(zeile.rstrip())
            if _FREMD.search(text):
                raise LiesmichFehler(f"{ANLEITUNG.name}, Zeile {nummer}: «{zeile.strip()}» lässt "
                                     f"sich im LIESMICH nicht als Text schreiben.")
            zeilen.append(text)
    if im_code:
        raise LiesmichFehler(f"{ANLEITUNG.name}: im Abschnitt «## {system}» endet ein Codeblock nicht.")
    while not zeilen[-1]:
        zeilen.pop()
    return "\n".join(zeilen) + "\n\n\n" + schluss.strip("\n") + "\n"


def _zeile(zeile: str) -> str:
    """Eine Zeile Fliesstext ohne Auszeichnung: Code in «», Adressen ohne <>, fett ohne **."""
    zeile = re.sub(r"<(https?://[^<>\s]+)>", r"\1", zeile)
    zeile = re.sub(r"`([^`]+)`", r"«\1»", zeile)
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", zeile)
