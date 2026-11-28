"""
opencivil/boeschung/pruefen.py -- was einer Böschung fehlt oder an ihrer Zeichnung nicht stimmt.

VERANTWORTUNG:
Die Meldungen der Zeichnung, in dieser Folge:

- noch keine Schicht: grau;
- eine Linie, aus der sich nichts lesen lässt -- mit nur einem Punkt,
  senkrecht, zurück laufend: rot;
- eine Linie, die nicht über die ganze Breite des Schnitts reicht: rot. Die
  Breite geben die Schichten zusammen, von der Linie, die am weitesten
  links beginnt, bis zu der, die am weitesten rechts endet; auch der
  Grundwasserspiegel muss sie ganz überspannen;
- mehr als ein Grundwasserspiegel: rot;
- ein Boden ohne Festigkeit -- drainiert ohne Reibung und ohne Kohäsion,
  undrainiert ohne Scherfestigkeit: rot.

Was nur fehlt, steht grau und hält die Rechnung an; was falsch ist, rot
(Benutzer, 2026-11-19). Ein Verweis ins Leere -- ein Knoten, den es nicht
gibt -- meldet schon der Aufbau (:mod:`opencivil.projekt.aufbau.boeschung`).
Die Zeichnung prüft :func:`zeichnung_pruefen`, den Boden :func:`boden_pruefen`:
ein Boden ohne Festigkeit hält die Rechnung an, die Flächen der Schichten
zeigt das Bild trotzdem.
"""

from __future__ import annotations

from typing import List, Optional, Tuple

from opencivil.boeschung.modell import TOLERANZ, Boeschung, Linie, Schicht
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.stabwerk.system import Meldung

#: Was der Zeichnung fehlt, solange sie keine Schicht hat.
KEINE_SCHICHT = ("Noch keine Schicht – ihre Oberkante mit dem Werkzeug «Schicht» zeichnen, "
                 "von einem Rand des Schnitts zum anderen.")


def zeichnung_pruefen(b: Boeschung) -> List[Meldung]:
    """Was an den Linien nicht stimmt oder fehlt, siehe Dateikopf -- leer, wenn sie taugen."""
    if not b.schichten:
        return [Meldung(KEINE_SCHICHT, fehler=False, unfertig=True)]
    linien = [(f"Die Schicht {s.name}", s.linie) for s in b.schichten]
    linien += [(f"Der Grundwasserspiegel {w.name}", w) for w in b.grundwasser]
    meldungen = [m for wer, linie in linien if (m := _linie(wer, linie)) is not None]
    if not meldungen:
        meldungen += _breite(b, linien)
    meldungen += [Meldung(f"Ein Grundwasserspiegel genügt: {w.name} ist einer zu viel.", (w.name,))
                  for w in b.grundwasser[1:]]
    return meldungen


def boden_pruefen(b: Boeschung) -> List[Meldung]:
    """Jede Schicht, deren Boden nichts trägt."""
    return [m for s in b.schichten if (m := _festigkeit(s)) is not None]


def _linie(wer: str, linie: Linie) -> Optional[Meldung]:
    """Eine Linie, aus der sich keine Höhe lesen lässt -- None, wenn sie taugt."""
    if len(linie.punkte) < 2:
        return Meldung(f"{wer} hat nur einen Punkt – eine Linie braucht zwei.", (linie.name,))
    if linie.x1 - linie.x0 < TOLERANZ:
        return Meldung(f"{wer} steht senkrecht – die Linie muss von einem Rand des Schnitts zum "
                       f"anderen gehen.", (linie.name,))
    zurueck = linie.ruecklauf()
    if zurueck is not None:
        return Meldung(f"{wer} läuft bei x = {zurueck[0]:.2f} m zurück – senkrecht springen darf "
                       f"die Linie, zurück laufen nicht: einen Überhang rechnet das Werkzeug "
                       f"nicht.", (linie.name,))
    return None


def _breite(b: Boeschung, linien: List[Tuple[str, Linie]]) -> List[Meldung]:
    """Jede Linie, die nicht über die ganze Breite des Schnitts reicht."""
    x0, x1 = b.breite
    meldungen = []
    for wer, linie in linien:
        links, rechts = linie.x0 > x0 + TOLERANZ, linie.x1 < x1 - TOLERANZ
        if links and rechts:
            wo = f"die Linie reicht nur von x = {linie.x0:.2f} bis {linie.x1:.2f} m"
        elif links:
            wo = f"die Linie beginnt erst bei x = {linie.x0:.2f} m"
        elif rechts:
            wo = f"die Linie endet schon bei x = {linie.x1:.2f} m"
        else:
            continue
        meldungen.append(Meldung(f"{wer} reicht nicht über die ganze Breite des Schnitts, von "
                                 f"x = {x0:.2f} bis {x1:.2f} m: {wo}.", (linie.name,)))
    return meldungen


def _festigkeit(s: Schicht) -> Optional[Meldung]:
    """Ein Boden, der nichts trägt -- None, wenn er Festigkeit hat."""
    b = s.boden
    if b.verhalten is Verhalten.DRAINIERT and b.phi_k <= 0.0 and b.c_k <= 0.0:
        return Meldung(f"Die Schicht {s.name} hat weder Reibung noch Kohäsion – drainiert braucht "
                       f"sie φ'_k oder c'_k über null.", (s.name,))
    if b.verhalten is Verhalten.UNDRAINIERT and b.s_u <= 0.0:
        return Meldung(f"Die Schicht {s.name} hat keine Scherfestigkeit – undrainiert braucht sie "
                       f"s_u,k über null.", (s.name,))
    return None
