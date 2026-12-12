"""
werkzeug/sprachprobe.py -- was am Ausgang noch deutsch ist.

Die Sperrklinke (``werkzeug/sprachquellen.py``) liest den Code; diese Probe
fragt das Werkzeug selbst, in der Prüfsprache «xx»: jeder Satz, der durch
eine Vorlage geht, steht dort in ‹…›. Was ausserhalb steht und deutsch ist,
käme in jeder Sprache deutsch an. Gefragt werden:

- der Rechendienst: der Katalog, das Startbeispiel, Rechnung und Bericht des
  Startbeispiels und des Projekts mit jedem Nachweis;
- die Werkzeuge für Claude über dem Startbeispiel: die Projekte, die Arten,
  die Einträge, die Felder jeder Art und die Rechnung.

Dazu, in Englisch, Französisch und Italienisch, die **Rückfälle**: eine
Übersetzung, die mit den Werten eines Satzes nicht aufgeht, fällt still auf
das Deutsche zurück (``T._in``) -- die Probe findet jede.
``python3 werkzeug/sprachprobe.py`` zeigt je Anfrage die Zahl, mit
``--zeigen`` die Zeilen selbst.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sprachquellen  # noqa: E402 -- setzt auch den Pfad zum Repo

from opencivil.core.sprache import PRUEFSPRACHE, SPRACHEN  # noqa: E402
from opencivil.core.sprache import text as _text  # noqa: E402
from opencivil.core.sprache.text import Satz  # noqa: E402

#: Was in der Prüfsprache übersetzt ist: ‹…›, ein eingesetzter Wert steht
#: dazwischen in ›…‹ und bleibt.
_MARKIERT = re.compile(r"‹[^‹›]*›")

#: Eine Normstelle bleibt in jeder Sprache, wie sie ist.
_NORMSTELLE = re.compile(r"^SIA \d")

#: Die Sprachen, in denen die Probe Rückfälle sucht.
UEBERSETZT = tuple(s for s in SPRACHEN if s != "de")


def deutsch_in(daten: Any) -> List[str]:
    """
    Die deutschen Zeilen in einer Antwort, ausserhalb von ‹…› -- über jeden
    Text darin, nie über die Schlüssel.
    """
    if isinstance(daten, dict):
        return [z for wert in daten.values() for z in deutsch_in(wert)]
    if isinstance(daten, (list, tuple)):
        return [z for wert in daten for z in deutsch_in(wert)]
    if isinstance(daten, str):
        rest = _MARKIERT.sub("", daten)
        return [z.strip() for z in rest.splitlines()
                if sprachquellen.deutsch(z) and not _NORMSTELLE.match(z.strip())]
    return []


def nicht_schlicht(daten: Any, wo: str = "") -> List[str]:
    """
    Wo in ``daten`` ein Satz steht (:class:`T` und seine Verwandten) statt
    gewöhnlichem Text. Was gespeichert wird, ist gewöhnlicher Text: eine
    Vorlage darin wechselte mit der Sprache. Die Stellung eines Schalters
    (``Wahl``) ist ein fester Schlüssel und darf.
    """
    if isinstance(daten, dict):
        return [o for k, w in daten.items() for o in nicht_schlicht(w, f"{wo}.{k}")]
    if isinstance(daten, (list, tuple)):
        return [o for i, w in enumerate(daten) for o in nicht_schlicht(w, f"{wo}[{i}]")]
    return [wo] if isinstance(daten, Satz) else []


def angelegt(sprache: str) -> Any:
    """
    Ein neues Projekt in ``sprache``, darin in jeder App ein Eintrag
    angelegt und einer kopiert -- als das, was gespeichert würde.
    """
    from opencivil.projekt import Projekt
    from opencivil.projekt.projekt import APPLISTEN
    projekt = Projekt.neu(sprache=sprache)
    for liste in sorted(APPLISTEN):
        eintrag = projekt.eintrag_anlegen(liste, sprache)
        projekt.eintrag_kopieren(eintrag.kennung, sprache)
    return projekt.als_dict()


# ===========================================================================
# Die Anfragen
# ===========================================================================

#: Eine Anfrage: ihr Name und ihr Aufruf in einer Sprache.
Anfrage = Tuple[str, Callable[[str], Any]]


def _dienst(name: str, rumpf: str) -> Callable[[str], Any]:
    from opencivil.web import dienst
    return lambda sprache: json.loads(dienst.bearbeite_json(name, rumpf, sprache))


def _claude() -> Iterator[Anfrage]:
    """Die Werkzeuge für Claude über dem Startbeispiel -- je Sprache ein eigener Zugang."""
    from opencivil.mcp import server
    from opencivil.projekt import Mappe, Projekt
    from opencivil.projekt.feldkatalog import eintragsklassen

    zugaenge: Dict[str, server.Server] = {}

    def aufruf(name: str, **argumente: Any) -> Callable[[str], Any]:
        def rufen(sprache: str) -> Any:
            if sprache not in zugaenge:
                zugaenge[sprache] = server.Server(sprache=lambda: sprache)
                zugaenge[sprache].sitzung.mappe = Mappe([Projekt.beispiel()])
            antwort = zugaenge[sprache].antwort({
                "jsonrpc": "2.0", "id": 1, "method": "tools/call",
                "params": {"name": name, "arguments": argumente}})
            return antwort["result"]["content"][0]["text"]
        return rufen

    for name in ("projekte", "arten", "eintraege", "rechnen"):
        yield f"claude {name}", aufruf(name)
    for art in sorted(eintragsklassen(Projekt)):
        yield f"claude felder {art}", aufruf("felder", art=art)


def anfragen() -> Iterator[Anfrage]:
    """Jede Anfrage der Probe, mit ihrem Aufruf je Sprache."""
    from opencivil.projekt import Projekt

    yield "katalog", _dienst("katalog", "{}")
    yield "beispiel", _dienst("beispiel", "{}")
    for name, projekt in (("startbeispiel", Projekt.beispiel()),
                          ("jeder nachweis", Projekt.jeder_nachweis())):
        rumpf = json.dumps({"projekt": projekt.als_dict()})
        yield f"rechnen {name}", _dienst("rechnen", rumpf)
        yield f"bericht {name}", _dienst("bericht", rumpf)
    yield from _claude()


#: Was nur in der Prüfsprache läuft: der Bericht mit jedem Nachweis braucht
#: je Sprache 18 s. Die Rechnung kommt in der nächsten Sprache aus dem
#: Zwischenspeicher -- darum fragt die Probe je Anfrage alle Sprachen
#: nacheinander, nicht je Sprache alle Anfragen: ein anderes Projekt
#: dazwischen räumte ihn.
NUR_GEPRUEFT = frozenset({"bericht jeder nachweis"})


@contextmanager
def rueckfaelle_gezaehlt() -> Iterator[List[Tuple[str, str]]]:
    """Solange offen, je Rückfall auf das Deutsche die Sprache und die übersetzte Vorlage."""
    gefunden: List[Tuple[str, str]] = []
    setzen = _text._setzen

    def gezaehlt(vorlage: str, werte: Any, sprache: str, grammatik: str) -> str:
        try:
            return setzen(vorlage, werte, sprache, grammatik)
        except (TypeError, ValueError):
            gefunden.append((sprache, vorlage))
            raise

    _text._setzen = gezaehlt
    try:
        yield gefunden
    finally:
        _text._setzen = setzen


@dataclass
class Probe:
    """Was die Probe fand."""

    deutsch: Dict[str, List[str]]
    """Je Anfrage die deutschen Zeilen in «xx», ausserhalb von ‹…›."""

    rueckfaelle: List[Tuple[str, str]]
    """Je Rückfall auf das Deutsche die Sprache und die übersetzte Vorlage, einmal."""

    def zahlen(self) -> Dict[str, int]:
        return {name: len(zeilen) for name, zeilen in self.deutsch.items()}


def probe() -> Probe:
    """Fragt jede Anfrage in der Prüfsprache und, wo es sich lohnt, in jeder Übersetzung."""
    deutsch = {}
    with rueckfaelle_gezaehlt() as gefunden:
        for name, rufen in anfragen():
            deutsch[name] = deutsch_in(rufen(PRUEFSPRACHE))
            if name not in NUR_GEPRUEFT:
                for sprache in UEBERSETZT:
                    rufen(sprache)
    return Probe(deutsch, sorted(set(gefunden)))


def main(argumente: Optional[List[str]] = None) -> int:
    teile = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    teile.add_argument("--zeigen", action="store_true", help="die deutschen Zeilen selbst")
    a = teile.parse_args(argumente)
    gefunden = probe()
    for name, zeilen in gefunden.deutsch.items():
        print(f"{len(zeilen):6d}  {name}")
        if a.zeigen:
            for zeile in zeilen:
                print(f"        {zeile[:110]}")
    print(f"{sum(gefunden.zahlen().values()):6d}  zusammen")
    for sprache, vorlage in gefunden.rueckfaelle:
        print(f"Rückfall in {sprache}: {vorlage}")
    return 1 if gefunden.rueckfaelle else 0


if __name__ == "__main__":
    sys.exit(main())
