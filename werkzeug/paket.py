"""
werkzeug/paket.py -- das Programm als Zip und die Pakete je System, mit Prüfsummen.

    python3 werkzeug/paket.py                              # dist/OpenCivil-Programm.zip und dist/SHA256SUMS
    python3 werkzeug/paket.py --system windows-x86_64      # dazu das Paket für Windows
    python3 werkzeug/paket.py --alle                       # dazu die Pakete für alle Systeme
    python3 werkzeug/paket.py --ziel paket --system linux-x86_64 --pruefen

Die Befehlszeile. Was ins Programm kommt und wie ein Archiv geschrieben
wird, steht in :mod:`paketinhalt`; das ganze Paket je System, mit Python
und Startern, in :mod:`systempaket`; das Zeichen für das Menü in
:mod:`zeichen`. Das Python eines Pakets muss im Vorrat liegen
(:mod:`laufzeit`): geladen wird hier nichts.

PRÜFEN:
``--pruefen`` packt das Programm und jedes Paket in einem leeren Ordner
aus und startet es, wie ein Benutzer (:mod:`paketprobe`) -- ein Paket nur
auf seinem System. Für ein anderes bricht es ab, statt still nichts zu
prüfen: die Pakete für Windows und den Mac prüfen die Rechner von GitHub
(``.github/workflows/freigabe.yml``).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))
# Die anderen Werkzeuge, nach allem anderen: keines verdeckt so ein Modul.
sys.path.append(str(WURZEL / "werkzeug"))

import paketinhalt  # noqa: E402 -- erst nach dem Pfad
import paketprobe  # noqa: E402
import systempaket  # noqa: E402
from paketinhalt import PaketFehler  # noqa: E402


def main(argumente: Optional[List[str]] = None) -> int:
    leser = argparse.ArgumentParser(description="Das Programm als Zip und die Pakete je System, "
                                                "mit Prüfsummen.")
    leser.add_argument("--ziel", type=Path, default=WURZEL / "dist",
                       help="wohin Pakete und Prüfsummen kommen (Vorgabe: dist/)")
    leser.add_argument("--system", action="append", default=[], choices=sorted(systempaket.SYSTEME),
                       help="dazu das Paket für dieses System, mit Python und Startern; mehrmals möglich")
    leser.add_argument("--alle", action="store_true", help="dazu die Pakete für alle Systeme")
    leser.add_argument("--pruefen", action="store_true",
                       help="danach auspacken und starten – ein Paket nur auf seinem System")
    gelesen = leser.parse_args(argumente)
    arten = (list(systempaket.SYSTEME.values()) if gelesen.alle
             else [systempaket.SYSTEME[s] for s in dict.fromkeys(gelesen.system)])
    try:
        zip_pfad = paketinhalt.packen(gelesen.ziel)
        print(f"{zip_pfad}: {len(paketinhalt.programm())} Dateien, "
              f"{zip_pfad.stat().st_size / 1e6:.1f} MB, SHA-256 {paketinhalt.pruefsumme(zip_pfad)}")
        pakete = []
        for art in arten:
            pfad = systempaket.packen(art, gelesen.ziel)
            print(f"{pfad}: {art.titel}, {pfad.stat().st_size / 1e6:.1f} MB, "
                  f"SHA-256 {paketinhalt.pruefsumme(pfad)}")
            pakete.append(pfad)
        if gelesen.pruefen:
            for satz in paketprobe.pruefen_programm(zip_pfad):
                print(satz)
            for pfad in pakete:
                for satz in paketprobe.pruefen_paket(pfad):
                    print(satz)
    except PaketFehler as fehler:
        print(f"Paket: {fehler}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
