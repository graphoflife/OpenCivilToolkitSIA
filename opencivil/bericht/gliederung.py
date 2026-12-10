"""
opencivil/bericht/gliederung.py -- der ganze Bericht als Bloecke.

VERANTWORTUNG:
Legt fest, was im Bericht steht und in welcher Folge: die Herleitung, die
Formelsammlung, die Nachweise je Platte, die Werte und die fehlenden
Eingaben. Den Haftungsausschluss zeigt die Seite, nicht der Bericht
(Benutzer, 2026-12-03). Als :class:`Protokoll`, aus denselben Bloecken, aus denen schon die Herleitung
besteht. Konsole und LaTeX-Dokument setzen nur noch dieses eine Protokoll,
jede mit ihrer Tafel.

WARUM:
Vorher baute jede Darstellung ihre Abschnitte selbst, und sie liefen
auseinander: die Konsole listete die Werte nach Kennung, das Dokument nach
Bezeichnung; die Konsole stellte die Werte vor die Nachweise, das Dokument
dahinter; und beide fassten die Nachweise flach zusammen, ohne Platten und
mit anderen Spalten als der Bildschirm. Ein Bericht in einem weiteren Format
haette eine weitere Kopie gebraucht.

EIGENSTAENDIG NUTZBAR::

    from opencivil.bericht.gliederung import bericht
    from opencivil.bericht.konsole import protokoll_zeilen
    print("\\n".join(protokoll_zeilen(bericht(loesung, titel="Decke"))))
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Optional

from opencivil.bericht.formelsammlung import anfuegen as formelsammlung_anfuegen
from opencivil.bericht.formelsammlung import formelsammlung
from opencivil.bericht.zusammenfassung import (
    Zusammenfassung, angaben, hinweise, kennzahlen, kennzahlentabelle, nachweistabelle,
    produkte, schubfluss, stiller_hinweis, zusammenfassen,
)
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import Stand
from opencivil.core.protokoll import Block, HinweisArt, HinweisBlock, Protokoll, TabellenBlock
from opencivil.core.rechenwerk import Loesung
from opencivil.core.wert import Wert

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau


def bericht(
    loesung: Loesung,
    *,
    titel: str = "Berechnung",
    aufbau: Optional["Aufbau"] = None,
) -> Protokoll:
    """
    Der vollstaendige Bericht einer Loesung; ``titel`` wird sein Kopftitel.

    Mit ``aufbau`` stehen die Nachweise je Platte da, samt Angaben und
    Bewehrung -- wie auf dem Bildschirm --, und die Herleitung beginnt mit
    den Baustoffen, die sie braucht, vor dem ersten Bauteil (Benutzer,
    2026-12-03). Ohne (ein Rechenwerk, das keine Platten kennt) in einer
    Tabelle ohne Plattenueberschrift.
    """
    p = Protokoll(titel)
    p.text(f"{len(loesung.reihenfolge)} Berechnungen ausgeführt, "
           f"{len(loesung.werte)} Werte bestimmt.")
    if not loesung.protokoll.ist_leer:
        _abschnitt(p, "Herleitung")
        vorn = [s.id for s in aufbau.geordnete_baustoffe()] if aufbau is not None else []
        p.anfuegen(*loesung.protokoll.nach_abschnitten(vorn))
    # Nur, was dieser Lauf rechnet: die ganze Formelsammlung steht in der
    # Oberflaeche, hier die Formeln und Erklaerungen zu diesem Bericht.
    themen = formelsammlung(loesung.protokoll)
    if themen:
        _abschnitt(p, "Verwendete Formeln")
        formelsammlung_anfuegen(p, themen)
    _nachweise(p, zusammenfassen(aufbau, loesung), aufbau, loesung)
    _werte(p, loesung)
    _luecken(p, loesung)
    return p


def _abschnitt(p: Protokoll, titel: str) -> None:
    """
    Ein Abschnitt des Berichts, als oberste Ueberschrift.

    Mit eigenem Namensraum: jede Darstellung ordnet die Bloecke nach
    Abschnitten (:meth:`Protokoll.nach_abschnitten`), und ein Titel ohne
    Namensraum gehoerte zum letzten Bauteil der Herleitung -- die Werte
    stuenden dann mitten in dessen Abschnitt, sobald es darin zweimal
    vorkommt.
    """
    p.titel(titel, ebene=1, raum=f"bericht.{titel.lower()}")


def _nachweise(p: Protokoll, zusammenfassung: Zusammenfassung,
               aufbau: Optional["Aufbau"], loesung: Loesung) -> None:
    """
    Je Platte dasselbe wie auf dem Bildschirm: Angaben, Bewehrung,
    Nachweistabelle, darunter Hinweise und stille Maengel, zuletzt, was auch
    ohne Lastfall dasteht (:func:`_darunter`).

    Eines kommt dazu. Auf dem Bildschirm ist ein nicht erfuellter Nachweis
    rot hinterlegt und traegt seine Begruendung im Tooltip -- auf Papier
    gibt es beides nicht. Darum steht jeder unter der Tabelle mit seiner
    Begruendung, sofern ihn nicht schon ein gebuendelter Hinweis erklaert.
    """
    unten = {b.kennung: (_darunter(aufbau, b.kennung, loesung) if aufbau is not None
                         else []) for b in zusammenfassung.bauteile}
    if all(bauteil.leer for bauteil in zusammenfassung.bauteile) \
            and not zusammenfassung.warnungen and not any(unten.values()):
        return

    _abschnitt(p, "Nachweise")
    for bauteil in zusammenfassung.bauteile:
        if bauteil.name:
            p.titel(bauteil.name)
        if bauteil.leer:
            p.text("Kein Nachweis geführt.")
            p.anfuegen(*unten[bauteil.kennung])
            continue
        if aufbau is not None:
            p.anfuegen(*(b for b in angaben(aufbau, bauteil.kennung, loesung) if b is not None))
        if bauteil.zeilen:
            p.anfuegen(nachweistabelle(bauteil))
        for text in hinweise(bauteil):
            p.hinweis(text)
        for zeile in bauteil.zeilen:
            if zeile.urteil.stand is Stand.VERFEHLT and not zeile.urteil.hinweis:
                p.warnung(f"{zeile.bezeichnung}: nicht erfüllt. "
                          f"{zeile.urteil.begruendung}".rstrip())
        for zeile in bauteil.stille:
            p.hinweis(stiller_hinweis(zeile))
        p.anfuegen(*unten[bauteil.kennung])

    if zusammenfassung.gefuehrt:
        p.text(zusammenfassung.satz)
    for warnung in zusammenfassung.warnungen:
        p.warnung(warnung)


def _darunter(aufbau: "Aufbau", kennung: str, loesung: Loesung) -> List[Block]:
    """
    Was unter den Nachweisen eines Bauteils steht, auch ohne Lastfall: die
    Kennzahlen, der Schubfluss mit seinen Saetzen und die Produkte mit ihren
    -- als Warnung, was eine Regel des Herstellers verletzt.
    """
    bloecke: List[Block] = []
    zahlen = kennzahlen(aufbau, kennung, loesung)
    if zahlen:
        bloecke.append(kennzahlentabelle(zahlen))
    fluss, saetze = schubfluss(aufbau, kennung, loesung)
    stueckliste, meldungen = produkte(aufbau, kennung, loesung)
    bloecke += [fluss] if fluss is not None else []
    bloecke += [HinweisBlock(text=satz) for satz in saetze]
    bloecke += [stueckliste] if stueckliste is not None else []
    bloecke += [HinweisBlock(text=m.text, art=HinweisArt.WARNUNG if m.fehler else HinweisArt.INFO)
                for m in meldungen]
    return bloecke


def _ohne_aussage(wert: Wert) -> bool:
    """
    Ein unbeschraenkter Erfuellungsgrad: nichts wirkt ein, oder sein Fall kam
    in dieser Rechnung nicht vor -- eine Seite ohne Bewehrung, die
    Regelmaessigkeit eines regelmaessigen Gebaeudes. Was er sagt, steht bei
    den Nachweisen in Worten («Keine Einwirkung → kein Nachweis.»), oder er
    traegt gar kein Urteil (:meth:`~opencivil.core.nachweis.Nachweis.rechne`).
    In der Werteliste stuende nur «∞» -- bis 2026-11-21 etwa «Erfuellungsgrad
    Regelmaessigkeit ∞» beim regelmaessigen Gebaeude. Ebenso eine Zahl, die
    es nicht gibt (NaN): ein Schubfluss ohne Gleichgewichtslage -- warum,
    steht unter seiner Tabelle.
    """
    return ((wert.definition.erfuellungsgrad and math.isinf(wert.groesse.si))
            or math.isnan(wert.groesse.si))


def _werte(p: Protokoll, loesung: Loesung) -> None:
    zeilen = []
    for wert_id in sorted(loesung.werte):
        wert = loesung.werte[wert_id]
        if _ohne_aussage(wert):
            continue
        einheit = (wert.einheit.beschriftung
                   if wert.einheit.name not in ("", "-") else "")
        zeilen.append([wert.beschreibung or wert_id, Mathe(wert.symbol),
                       Mathe(wert.formatiert(latex=True)), einheit,
                       wert.quelle.beschriftung])
    if not zeilen:
        return
    _abschnitt(p, "Werte")
    p.anfuegen(TabellenBlock(
        kopf=["Bezeichnung", "Symbol", "Wert", "Einheit", "Herkunft"],
        zeilen=zeilen,
        ausrichtung="Llrll",
    ))


def _luecken(p: Protokoll, loesung: Loesung) -> None:
    if loesung.vollstaendig:
        return
    _abschnitt(p, "Fehlende Eingaben")

    if loesung.fehlende:
        p.text("Damit weitergerechnet werden kann, werden gebraucht:")
        for fehlend in loesung.fehlende:
            einheit = ""
            if fehlend.definition is not None:
                e = fehlend.definition.einheit
                einheit = f" [{e.beschriftung}]" if e.name not in ("", "-") else ""
            satz = f"{fehlend.id}{einheit}: {fehlend.beschreibung}"
            if fehlend.pfad:
                satz += f" – benötigt für {' → '.join(fehlend.pfad)}"
            p.text(satz)

    nicht_erreicht = [z for z in loesung.nicht_berechenbar
                      if z not in loesung.werte]
    if nicht_erreicht:
        p.text("Nicht berechenbare Ziele:")
        for ziel in nicht_erreicht:
            varianten = loesung.nicht_berechenbar[ziel].verworfene_varianten
            p.text(ziel + "".join(f" – Variante '{bid}': {grund}"
                                  for bid, grund in varianten))
