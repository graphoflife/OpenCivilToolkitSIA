"""
werkzeug/freigabe.py -- was der Ablauf «Freigabe» auf GitHub prüft und schreibt.

    python3 werkzeug/freigabe.py pruefen v1.1.0    # passt alles zur Marke?
    python3 werkzeug/freigabe.py titel v1.1.0      # «OpenCivilToolkitSIA 1.1»
    python3 werkzeug/freigabe.py notizen v1.1.0    # der Text der Freigabe: was neu ist
    python3 werkzeug/freigabe.py summen paket      # SHA256SUMS, wenn jedes Paket da ist

Der Ablauf steht in ``.github/workflows/freigabe.yml``; wann und wie man
freigibt, im Notizbuch, ``Notizen/Arbeitsweise.md``, «Fassung freigeben».
Die Nummer und was jede Fassung neu bringt, liest :mod:`opencivil.fassung`.

DER TEXT DER FREIGABE:
Die Datei, die sagt, was die Fassung neu bringt, wörtlich; darunter je
Sprache, wie man installiert (:data:`INSTALLIEREN`) und, solange es gilt,
dass niemand die Pakete für Windows und den Mac von Hand ausprobiert hat
(:data:`NICHT_VON_HAND`).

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
# Die anderen Werkzeuge, nach allem anderen: keines verdeckt so ein Modul.
if str(WURZEL / "werkzeug") not in sys.path:
    sys.path.append(str(WURZEL / "werkzeug"))

from opencivil import fassung  # noqa: E402 -- erst nach dem Pfad
from opencivil.programm import paketordner  # noqa: E402

#: Womit eine Marke beginnt, die den Ablauf nur ausprobiert.
PROBE = "probe-"

#: Je Sprache, wie man installiert: unter dem, was neu ist, auf der Seite
#: der Freigabe -- dort liegen sechs Dateien, und das Programm als Zip ist
#: nur das Update. Die Anleitung gibt es auf Deutsch.
INSTALLIEREN = {
    "de": "Installieren: das Paket für das eigene System laden und auspacken, wie die "
          "Anleitung es zeigt: {anleitung} «OpenCivil-Programm.zip» holt das Programm "
          "später selbst, als Update.",
    "en": "To install, download and unpack the package for your system, as the guide (in "
          "German) shows: {anleitung} The program fetches “OpenCivil-Programm.zip” itself "
          "later, as an update.",
    "fr": "Pour installer, téléchargez et décompressez le paquet de votre système, comme le "
          "montre le guide (en allemand) : {anleitung} Le programme télécharge lui-même "
          "« OpenCivil-Programm.zip » plus tard, comme mise à jour.",
    "it": "Per installare, scaricate e decomprimete il pacchetto del vostro sistema, come "
          "mostra la guida (in tedesco): {anleitung} Il programma scarica da sé "
          "«OpenCivil-Programm.zip» più tardi, come aggiornamento.",
}

#: Je Sprache, solange niemand die Pakete für Windows und den Mac von Hand
#: ausprobiert hat: geprüft haben sie bis dahin nur die Rechner von GitHub
#: (Plan vom 2026-12-04, Schritt 5). Hat es jemand getan, fällt es weg.
NICHT_VON_HAND = {
    "de": "Windows und Mac: automatisch geprüft, noch nicht von Hand.",
    "en": "Windows and Mac: checked automatically, not yet by hand.",
    "fr": "Windows et Mac : vérifiés automatiquement, pas encore à la main.",
    "it": "Windows e Mac: verificati automaticamente, non ancora a mano.",
}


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
    """
    Der Text der Freigabe: die Datei, die sagt, was die Fassung neu bringt,
    wörtlich, darunter je Sprache, wie man installiert (Dateikopf).
    """
    import liesmich

    nummer = _fassung_der_marke(marke)
    try:
        text = fassung.neu_text(nummer)
    except ValueError as fehler:
        raise FreigabeFehler(str(fehler)) from None
    anleitung = f"<{fassung.REPO}/blob/{marke}/{liesmich.ANLEITUNG}>"
    return text.rstrip("\n") + "\n\n---\n\n" + "".join(
        f"- {INSTALLIEREN[sprache].format(anleitung=anleitung)} {NICHT_VON_HAND[sprache]}\n"
        for sprache in fassung.SPRACHEN)


def summen(ordner: Path) -> Path:
    """
    Schreibt :data:`~paketordner.SUMMEN` für die Freigabe in ``ordner`` und
    gibt die Datei zurück. Dort liegen genau das Programm und das Paket
    jedes Systems -- fehlt eines oder liegt eines zu viel, bricht es ab,
    statt eine halbe Freigabe zu veröffentlichen.
    """
    import paketinhalt
    import systempaket

    erwartet = {paketordner.ZIP, *(art.datei for art in systempaket.SYSTEME.values())}
    da = {p.name for p in ordner.iterdir() if p.is_file()} if ordner.is_dir() else set()
    if da != erwartet:
        teile = ([f"es fehlt {', '.join(sorted(erwartet - da))}"] if erwartet - da else []) \
            + ([f"zu viel ist {', '.join(sorted(da - erwartet))}"] if da - erwartet else [])
        raise FreigabeFehler(f"In {ordner} liegt nicht, was die Freigabe braucht: {'; '.join(teile)}.")
    return paketinhalt.summen(ordner)


def main(argumente: List[str] | None = None) -> int:
    leser = argparse.ArgumentParser(description="Prüft und schreibt, was eine Freigabe braucht.")
    befehle = leser.add_subparsers(dest="was", required=True)
    for was in ("pruefen", "titel", "notizen"):
        befehle.add_parser(was).add_argument("marke", help="etwa v1.1.0, zum Ausprobieren probe-…")
    befehle.add_parser("summen").add_argument("ordner", type=Path,
                                              help="wo das Programm und die Pakete liegen")
    gelesen = leser.parse_args(argumente)
    try:
        if gelesen.was == "pruefen":
            for satz in pruefen(gelesen.marke):
                print(satz)
        elif gelesen.was == "titel":
            print(titel(gelesen.marke))
        elif gelesen.was == "notizen":
            sys.stdout.write(notizen(gelesen.marke))
        else:
            print(summen(gelesen.ordner).read_text(encoding="utf-8"), end="")
    except FreigabeFehler as fehler:
        print(f"Freigabe: {fehler}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
