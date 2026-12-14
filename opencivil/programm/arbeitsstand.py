"""
opencivil/programm/arbeitsstand.py -- der Arbeitsstand auf der Platte.

VERANTWORTUNG:
Im Programm liegt die Mappe, an der man arbeitet, nicht im Browser, sondern
als Datei: ``Arbeitsstand.json`` im Ordner «OpenCivil» unter den Dokumenten
(:func:`opencivil.programm.pfade.dokumente`). So geht sie nicht verloren,
wenn jemand die Daten des Browsers loescht, und Claude oeffnet dieselbe
Datei: eine gewoehnliche Projektdatei, wie «Speichern» sie schreibt.

Die Seite legt sie nach jeder Aenderung hier ab (``web/js/ablage.js``), wie
sonst im Browser, und liest sie beim Start. Geprueft wird beim Oeffnen, im
Kern (``mappe_oeffnen``), nicht beim Ablegen -- auch das wie im Browser.

REIHENFOLGE:
Jede Ablage nennt ihre Seite und eine Nummer, die mit jeder Ablage dieser
Seite steigt. Kommt eine aeltere nach einer neueren an -- zwei Anfragen
koennen sich ueberholen --, gilt sie nicht: kein Stand ueberschreibt einen
spaeteren derselben Seite. Auch Loeschen («Alles zuruecksetzen») ist eine
Ablage, eine ohne Mappe.

SICHERUNG:
Was nicht in der Datenfassung von heute dasteht, bleibt daneben, bevor die
Seite den Arbeitsstand ueberschreibt: eine Datei einer aelteren
Datenfassung, die eine aeltere Fassung des Programms noch oeffnet, eine
einer neueren -- etwa nach dem Wechsel zurueck auf eine fruehere Fassung --
und eine, die sich nicht lesen laesst
(:func:`opencivil.projekt.datei.sichern` mit ``alles``). Abgewiesen wird
nichts: sonst kaeme keine Aenderung mehr auf die Platte, ohne dass es
jemand merkte. Was die Seite nicht oeffnen konnte, sagt sie selbst und
bewahrt es auf (``web/js/ablage.js``).
"""

from __future__ import annotations

import threading
from pathlib import Path
from typing import Any, Dict

from opencivil.core.sprache import T, meldung_von
from opencivil.programm.anwesenheit import seite_von
from opencivil.projekt.datei import DateiFehler, als_text, schreiben, sichern
from opencivil.web.dienst import Antwort
from opencivil.web.umschlag import fehlerdaten

#: Wie die Datei heisst.
DATEINAME = "Arbeitsstand.json"


class Arbeitsstand:
    """Die Datei des Arbeitsstands, und welche Nummer jede Seite zuletzt abgelegt hat."""

    def __init__(self, pfad: Path) -> None:
        self.pfad = pfad
        self._nummern: Dict[str, int] = {}
        self._schloss = threading.Lock()

    def lesen(self, _rumpf: Any = None) -> Antwort:
        """Der Arbeitsstand, wie er dasteht -- ``roh`` ist ``None``, wo es noch keinen gibt."""
        try:
            # Was kein UTF-8 ist, ist auch keine Projektdatei: das sagt dann der Kern.
            roh = self.pfad.read_bytes().decode("utf-8", errors="replace")
        except FileNotFoundError:
            roh = None
        except OSError as fehler:
            return Antwort(fehlerdaten(T("{pfad} lässt sich nicht lesen: {grund}.",
                                         pfad=self.pfad, grund=fehler.strerror)),
                           500)
        return Antwort({"roh": roh})

    def ablegen(self, rumpf: Any) -> Antwort:
        """
        Legt ``{"mappe": …, "seite": …, "nummer": …}`` ab, ohne ``mappe`` wird
        geloescht -- ausser eine spaetere Ablage derselben Seite ist schon da.
        """
        seite = seite_von(rumpf)
        mappe = rumpf.get("mappe", False) if seite else False
        nummer = rumpf.get("nummer") if seite else None
        if not (mappe is None or isinstance(mappe, dict)) or type(nummer) is not int:
            return Antwort(fehlerdaten("Abgelegt wird {mappe, seite, nummer}: mappe ein Objekt "
                                       "oder null, seite ein Text, nummer eine ganze Zahl."), 400)
        with self._schloss:
            if nummer <= self._nummern.get(seite, -1):
                return Antwort({"abgelegt": False})
            try:
                if mappe is None:
                    self.pfad.unlink(missing_ok=True)
                else:
                    sichern(self.pfad, alles=True)
                    schreiben(self.pfad, als_text(mappe))
            except DateiFehler as fehler:
                return Antwort(fehlerdaten(meldung_von(fehler)), 409)
            except OSError as fehler:
                return Antwort(fehlerdaten(T("{pfad} lässt sich nicht löschen: {grund}.",
                                             pfad=self.pfad, grund=fehler.strerror)), 409)
            self._nummern[seite] = nummer
        return Antwort({"abgelegt": True})

