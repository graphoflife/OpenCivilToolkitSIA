"""
werkzeug/sprache_nachziehen.py -- ändert sich ein deutscher Satz, ziehen
seine Übersetzungen mit.

Eine Übersetzung hängt an ihrem deutschen Satz, Zeichen für Zeichen. Wird aus
«Die Platte ist zu dünn.» der Satz «Die Platte ist dünner als erlaubt.»,
fände sie ihn nicht mehr: sie wäre verwaist (ein Test meldet es), und der Satz
käme deutsch an. Dieses Werkzeug gibt ihr den neuen Satz und trägt ihn in
jeder Sprache unter ``ZU_PRUEFEN`` ein: die alte Übersetzung gilt weiter,
bis jemand sie gelesen hat; fertig ist eine Sprache erst ohne solche
(``werkzeug/sprachquellen.py``, ``bereit``)::

    python3 werkzeug/sprache_nachziehen.py                  # was verwaist ist, mit Vorschlag
    python3 werkzeug/sprache_nachziehen.py "alt" "neu"      # zieht alt nach neu
    python3 werkzeug/sprache_nachziehen.py --vorschlaege    # nimmt jeden Vorschlag

Ein Vorschlag ist der ähnlichste Satz, der in dieser Sprache noch keine
Übersetzung hat. Was danach nicht passt -- etwa ein Platzhalter, den der neue
Satz nicht mehr hat --, meldet das Werkzeug gleich; die Übersetzung lädt
dann nicht, bis sie angepasst ist.
"""

from __future__ import annotations

import argparse
import difflib
import sys
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sprachquellen  # noqa: E402 -- setzt auch den Pfad zum Repo

from opencivil.core.sprache import maengel, sprachmodul  # noqa: E402
from opencivil.core.sprache.teile import neu_laden  # noqa: E402
from opencivil.core.sprache.text import _saetze  # noqa: E402

#: Wie ähnlich ein Satz dem verwaisten sein muss, um vorgeschlagen zu werden.
AEHNLICH = 0.6

UEBERSETZT = sprachquellen.UEBERSETZT


def vorschlaege() -> Dict[str, Dict[str, Optional[str]]]:
    """Je Sprache je verwaiste Übersetzung der ähnlichste Satz ohne Übersetzung -- oder None."""
    vorlagen = sprachquellen.vorlagen()
    ergebnis = {}
    for sprache in UEBERSETZT:
        saetze = sprachmodul(sprache).SAETZE
        offen = sorted(v for v in vorlagen if v not in saetze)
        ergebnis[sprache] = {
            alt: next(iter(difflib.get_close_matches(alt, offen, n=1, cutoff=AEHNLICH)), None)
            for alt in sorted(s for s in saetze if s not in vorlagen)}
    return ergebnis


def nachziehen(alt: str, neu: str, sprachen=UEBERSETZT) -> List[str]:
    """
    Gibt den Übersetzungen von ``alt`` den Satz ``neu`` und trägt ihn unter
    ``ZU_PRUEFEN`` ein. Gibt zurück, was geschah, je Sprache ein Satz.

    Steht ``alt`` noch anderswo im Code, bekommt ``neu`` eine Kopie: sonst
    käme ``alt`` dort still deutsch an. Gehört ``neu`` in ein anderes Gebiet
    als ``alt`` (:func:`sprachquellen.gebiet`), zieht die Übersetzung in
    dessen Teil.
    """
    wo = sprachquellen.gebiet_von(neu)
    if wo is None:
        return [f"«{neu}» ist keine Vorlage des Werkzeugs – nichts gezogen."]
    bleibt = alt in sprachquellen.vorlagen()
    gemeldet = []
    for sprache in sprachen:
        modul = sprachmodul(sprache)
        if alt not in modul.SAETZE:
            gemeldet.append(f"{sprache}: «{alt}» hat keine Übersetzung.")
            continue
        if neu in modul.SAETZE:
            gemeldet.append(f"{sprache}: «{neu}» hat schon eine Übersetzung – nichts gezogen.")
            continue
        if bleibt:
            sprachquellen.eintragen(sprache, {neu: modul.SAETZE[alt]})
        elif sprachquellen.teil_mit(sprache, alt) == sprachquellen.teildatei(sprache, wo):
            sprachquellen.schluessel_ersetzen(sprache, alt, neu)
        else:
            sprachquellen.eintrag_entfernen(sprache, alt)
            sprachquellen.eintragen(sprache, {neu: modul.SAETZE[alt]})
        zu_pruefen = sprachquellen.zu_pruefen(sprache) - (set() if bleibt else {alt})
        sprachquellen.zu_pruefen_setzen(sprache, zu_pruefen | {neu})
        gemeldet.append(f"{sprache}: kopiert, «{alt}» steht noch im Code; zu prüfen."
                        if bleibt else f"{sprache}: gezogen, zu prüfen.")
    return gemeldet


def _neu_laden() -> None:
    """Lädt die Tafeln neu, damit die Prüfung sieht, was eben geschrieben wurde."""
    for sprache in UEBERSETZT:
        neu_laden(sprachmodul(sprache).__name__)
    _saetze.cache_clear()


def main(argumente: Optional[List[str]] = None) -> int:
    teile = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    teile.add_argument("alt", nargs="?", help="der deutsche Satz, wie er war")
    teile.add_argument("neu", nargs="?", help="der deutsche Satz, wie er jetzt ist")
    teile.add_argument("--vorschlaege", action="store_true", help="jeden Vorschlag nehmen")
    a = teile.parse_args(argumente)
    if a.alt is not None:
        if a.neu is None:
            teile.error("zum alten Satz gehört der neue")
        for satz in nachziehen(a.alt, a.neu):
            print(satz)
    else:
        gefunden = vorschlaege()
        for sprache, je in gefunden.items():
            for alt, neu in je.items():
                print(f"{sprache}: «{alt}»\n    → {f'«{neu}»' if neu else 'kein ähnlicher Satz'}")
                if a.vorschlaege and neu:
                    for satz in nachziehen(alt, neu, (sprache,)):
                        print(f"    {satz}")
        if not any(gefunden.values()):
            print("Keine Übersetzung ist verwaist.")
            return 0
    _neu_laden()
    falsch = [m for sprache in UEBERSETZT for m in maengel(sprache)]
    for meldung in falsch:
        print(f"Passt nicht: {meldung}")
    return 1 if falsch else 0


if __name__ == "__main__":
    sys.exit(main())
