"""
werkzeug/freigabe.py -- was der Ablauf «Freigabe» auf GitHub prüft und schreibt.

    python3 werkzeug/freigabe.py pruefen v1.1.0    # passt alles zur Marke?
    python3 werkzeug/freigabe.py titel v1.1.0      # «OpenCivilToolkitSIA 1.1»
    python3 werkzeug/freigabe.py notizen v1.1.0    # der Text der Freigabe: was neu ist

Der Ablauf steht in ``.github/workflows/freigabe.yml``; wann und wie man
freigibt, im Notizbuch, ``Notizen/Arbeitsweise.md``, «Fassung freigeben».
Die Nummer und was jede Fassung neu bringt, liest :mod:`opencivil.fassung`.

EINE PROBE:
Eine Marke ``probe-…`` lässt den Ablauf alles tun ausser der Freigabe
selbst: so lässt er sich auf den Rechnern von GitHub ausprobieren, ohne
dass etwas veröffentlicht wird. ``pruefen`` prüft dann, was nicht an der
Nummer einer Marke hängt.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))

from opencivil import fassung  # noqa: E402 -- erst nach dem Pfad

#: Womit eine Marke beginnt, die den Ablauf nur ausprobiert.
PROBE = "probe-"


class FreigabeFehler(Exception):
    """Was einer Freigabe im Weg steht -- mit dem Satz, der es sagt."""


def ist_probe(marke: str) -> bool:
    return marke.startswith(PROBE)


def _fassung_der_marke(marke: str) -> str:
    """Die Fassung, die eine Marke freigibt -- sie muss die von opencivil/fassung.py sein."""
    try:
        nummer = fassung.aus_marke(marke)
    except ValueError as fehler:
        raise FreigabeFehler(str(fehler)) from None
    if nummer != fassung.FASSUNG:
        raise FreigabeFehler(
            f"Die Marke {marke} gibt die Fassung {nummer} frei, opencivil/fassung.py nennt aber "
            + (f"{fassung.FASSUNG}." if fassung.FASSUNG else "noch keine."))
    return nummer


def pruefen(marke: str) -> List[str]:
    """Was vor einer Freigabe stimmen muss, Satz für Satz -- was nicht stimmt, bricht ab."""
    from opencivil.web import bruecke

    if ist_probe(marke):
        geprueft = [f"{marke} ist eine Probe: freigegeben wird nichts."]
    else:
        geprueft = [f"Die Marke {marke} passt zur Fassung {_fassung_der_marke(marke)}."]
    if fassung.FASSUNG is not None:
        try:
            saetze = fassung.neu(fassung.FASSUNG)
        except ValueError as fehler:
            raise FreigabeFehler(str(fehler)) from None
        geprueft.append(f"Was Fassung {fassung.FASSUNG} neu bringt, steht in "
                        f"{len(saetze)} Sprachen da.")
    if not bruecke.fassung_stimmt():
        raise FreigabeFehler("Die Fassung in web/index.html passt nicht zu opencivil/fassung.py: "
                             "'python3 -m opencivil.web.bruecke' laufen lassen.")
    geprueft.append("Die Seite trägt dieselbe Fassung.")
    return geprueft


def titel(marke: str) -> str:
    """Der Titel der Freigabe auf GitHub -- in keiner Sprache: «OpenCivilToolkitSIA 1.1»."""
    return f"OpenCivilToolkitSIA {_fassung_der_marke(marke)}"


def notizen(marke: str) -> str:
    """Der Text der Freigabe: die Datei, die sagt, was die Fassung neu bringt, wörtlich."""
    nummer = _fassung_der_marke(marke)
    try:
        return fassung.neu_text(nummer)
    except ValueError as fehler:
        raise FreigabeFehler(str(fehler)) from None


def main(argumente: List[str] | None = None) -> int:
    leser = argparse.ArgumentParser(description="Prüft und schreibt, was eine Freigabe braucht.")
    leser.add_argument("was", choices=("pruefen", "titel", "notizen"))
    leser.add_argument("marke", help="etwa v1.1.0, zum Ausprobieren probe-…")
    gelesen = leser.parse_args(argumente)
    try:
        if gelesen.was == "pruefen":
            for satz in pruefen(gelesen.marke):
                print(satz)
        elif gelesen.was == "titel":
            print(titel(gelesen.marke))
        else:
            sys.stdout.write(notizen(gelesen.marke))
    except FreigabeFehler as fehler:
        print(f"Freigabe: {fehler}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
