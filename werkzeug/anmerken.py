"""
werkzeug/anmerken.py -- ein Befehl auf den Rechnern von GitHub, seine Fehler als Anmerkungen.

    python3 werkzeug/anmerken.py "Alle Tests" python3 -m tests.alle

Führt den Befehl aus und gibt weiter, was er schreibt, Zeile für Zeile.
Endet er nicht mit 0, schreibt es dazu, woran er scheiterte, als
Anmerkungen (``::error::``) und endet mit seinem Code. Die Seite eines
Laufs zeigt Anmerkungen jedem, sein Protokoll nur, wer angemeldet ist: so
liest man auch ohne Anmeldung, was fehlt (``.github/workflows/freigabe.yml``).

Eine Anmerkung ist bei unittest jeder Block «ERROR:» oder «FAIL:» mit
seinem Traceback, sonst das Ende der Ausgabe. Höchstens :data:`HOECHSTENS`
je Befehl -- mehr zeigt GitHub je Schritt nicht --, jede höchstens
:data:`ZEICHEN` Zeichen lang. Sind es mehr Fehler, nennt die letzte die
übrigen mit ihrer ersten Zeile: so weiss man nach einem Lauf, was alles
scheitert, auch ohne das Protokoll.

Kein fremdes Paket: ``subprocess`` und ``re`` aus der Standardbibliothek.
"""

from __future__ import annotations

import re
import subprocess
import sys
from typing import List, Optional

#: So viele Anmerkungen zeigt GitHub je Schritt und Art.
HOECHSTENS = 10

#: So lang wird eine Anmerkung höchstens: ihr Ende, mit dem Fehler.
ZEICHEN = 6000

#: Die Linie, mit der unittest jeden Fehler beginnt, und die vor seiner Zusammenfassung.
_BLOCK = re.compile(r"^={70}$", re.M)
_SCHLUSS = re.compile(r"^-{70}\nRan \d+", re.M)


def anmerkungen(ausgabe: str) -> List[str]:
    """Woran ein Befehl scheiterte, aus dem, was er schrieb: je Fehler von unittest ein Text, sonst das Ende."""
    bloecke = [_SCHLUSS.split(teil)[0].strip() for teil in _BLOCK.split(ausgabe)]
    fehler = [b for b in bloecke if b.startswith(("ERROR:", "FAIL:"))] or [ausgabe.strip()]
    gekuerzt = [f if len(f) <= ZEICHEN else "…" + f[-ZEICHEN:] for f in fehler[:HOECHSTENS]]
    if len(fehler) <= HOECHSTENS:
        return gekuerzt
    weitere = fehler[HOECHSTENS - 1:]
    liste = "\n".join([f"… und {len(weitere)} weitere Fehler:",
                       *(f.partition("\n")[0] for f in weitere)])
    return gekuerzt[:-1] + [liste if len(liste) <= ZEICHEN else liste[:ZEICHEN] + "…"]


def zeile(titel: str, text: str) -> str:
    """Eine Anmerkung, wie GitHub sie liest: ``%``, Zeilenenden und im Titel ``:`` und ``,`` umschrieben."""
    def kodiert(wert: str) -> str:
        return wert.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return f"::error title={kodiert(titel).replace(':', '%3A').replace(',', '%2C')}::{kodiert(text)}"


def main(argumente: Optional[List[str]] = None) -> int:
    argumente = sys.argv[1:] if argumente is None else argumente
    if len(argumente) < 2:
        print("Aufruf: anmerken.py TITEL BEFEHL …", file=sys.stderr)
        return 2
    titel, befehl = argumente[0], argumente[1:]
    try:
        lauf = subprocess.Popen(befehl, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    except OSError as fehler:
        print(zeile(titel, f"«{befehl[0]}» startet nicht: {fehler}"), flush=True)
        return 127
    geschrieben = []
    with lauf:
        for roh in lauf.stdout:
            sys.stdout.buffer.write(roh)
            sys.stdout.flush()
            geschrieben.append(roh)
        code = lauf.wait()
    if code != 0:
        for text in anmerkungen(b"".join(geschrieben).decode("utf-8", "replace").replace("\r\n", "\n")):
            print(zeile(titel, text), flush=True)
    return code


if __name__ == "__main__":
    sys.exit(main())
