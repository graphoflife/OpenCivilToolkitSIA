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
from typing import TYPE_CHECKING, Optional

from opencivil.bericht.formelsammlung import anfuegen as formelsammlung_anfuegen
from opencivil.bericht.formelsammlung import formelsammlung
from opencivil.bericht.zusammenfassung import Zusammenfassung, zusammenfassen
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, TabellenBlock
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert

#: Der Kopftitel eines Berichts, der keinen bekommt.
BERECHNUNG = T("Berechnung")

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau


def bericht(
    loesung: Loesung,
    *,
    titel: str = BERECHNUNG,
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
    p.text(T("{n} {n:Berechnung|Berechnungen} ausgeführt, {m} {m:Wert|Werte} bestimmt.",
             n=len(loesung.reihenfolge), m=len(loesung.werte)))
    if not loesung.protokoll.ist_leer:
        _abschnitt(p, T("Herleitung"))
        vorn = [s.id for s in aufbau.geordnete_baustoffe()] if aufbau is not None else []
        p.anfuegen(*loesung.protokoll.nach_abschnitten(vorn))
    # Nur, was dieser Lauf rechnet: die ganze Formelsammlung steht in der
    # Oberflaeche, hier die Formeln und Erklaerungen zu diesem Bericht.
    themen = formelsammlung(loesung.protokoll)
    if themen:
        _abschnitt(p, T("Verwendete Formeln"))
        formelsammlung_anfuegen(p, themen)
    _nachweise(p, zusammenfassen(aufbau, loesung))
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
    vorkommt. Der Namensraum nimmt den deutschen Titel (``lower`` gibt ihn
    als gewöhnlichen Text): er ist in jeder Sprache derselbe.
    """
    p.titel(titel, ebene=1, raum=f"bericht.{titel.lower()}")


def _nachweise(p: Protokoll, zusammenfassung: Zusammenfassung) -> None:
    """
    Je Bauteil seine Karten, wie auf dem Bildschirm
    (:func:`~opencivil.bericht.zusammenfassung.karten`): ihre Gleichungen und
    Tabellen mit ihrem eigenen Titel, darunter ihre Saetze. Einer steht nicht
    auf dem Bildschirm: dort ist ein nicht erfuellter Nachweis rot hinterlegt
    und traegt seine Begruendung im Tooltip -- auf Papier gibt es beides
    nicht (:attr:`~opencivil.bericht.zusammenfassung.Satzart.VERFEHLT`).
    Sagt keine Karte mehr, als dass es keinen Nachweis gibt, und faellt beim
    Aufbau nichts auf, gibt es den Abschnitt nicht.
    """
    if all(k.leer for b in zusammenfassung.bauteile for k in b.karten) \
            and not zusammenfassung.warnungen:
        return

    _abschnitt(p, T("Nachweise"))
    for bauteil in zusammenfassung.bauteile:
        if bauteil.name:
            p.titel(bauteil.name)
        for karte in bauteil.karten:
            p.anfuegen(*karte.bloecke, *(s.block() for s in karte.saetze))

    if zusammenfassung.gefuehrt:
        p.text(zusammenfassung.satz)
    for warnung in zusammenfassung.warnungen:
        p.warnung(warnung)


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
    _abschnitt(p, T("Werte"))
    p.anfuegen(TabellenBlock(
        kopf=[T("Bezeichnung"), T("Symbol"), T("Wert"), T("Einheit"), T("Herkunft")],
        zeilen=zeilen,
        ausrichtung="Llrll",
    ))


def _luecken(p: Protokoll, loesung: Loesung) -> None:
    if loesung.vollstaendig:
        return
    _abschnitt(p, T("Fehlende Eingaben"))

    if loesung.fehlende:
        p.text(T("Damit weitergerechnet werden kann, werden gebraucht:"))
        for fehlend in loesung.fehlende:
            wo = fehlend.id
            if fehlend.definition is not None:
                e = fehlend.definition.einheit
                if e.name not in ("", "-"):
                    wo = f"{fehlend.id} [{e.beschriftung}]"
            satz = verbunden((wo, fehlend.beschreibung), ": ")
            if fehlend.pfad:
                # Der Pfad sind Kennungen, keine Sätze.
                satz = T("{satz} – benötigt für {pfad}", satz=satz, pfad=" → ".join(fehlend.pfad))
            p.text(satz)

    nicht_erreicht = [z for z in loesung.nicht_berechenbar
                      if z not in loesung.werte]
    if nicht_erreicht:
        p.text(T("Nicht berechenbare Ziele:"))
        for ziel in nicht_erreicht:
            varianten = loesung.nicht_berechenbar[ziel].verworfene_varianten
            p.text(verbunden([ziel, *(T("Variante «{bid}»: {grund}", bid=bid, grund=grund)
                                      for bid, grund in varianten)], " – "))
