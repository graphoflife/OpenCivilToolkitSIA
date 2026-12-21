"""
opencivil/web/loesungsdaten.py -- eine Loesung als JSON, fuer die Oberflaeche.

VERANTWORTUNG:
Bildet :class:`Loesung`, Protokoll, Zusammenfassung und Zuordnung auf
schlichte JSON-Strukturen ab. Zusammen mit :mod:`opencivil.web.diagrammdaten`,
das die Punktfolgen der Diagramme liefert, ist das die einzige Stelle, die
beide Welten kennt.

Wichtig: hier wird nichts gerechnet und nichts formatiert, was der Rechenkern
nicht schon bestimmt hat. Die Oberflaeche bekommt fertige LaTeX-Zeichenketten
und fertig formatierte Zahlen -- sie soll die Darstellung nicht ein zweites Mal
erfinden, sonst laufen Bericht und Bildschirm auseinander. Bis 2026-12-11
stand das mit dem Katalog (:mod:`opencivil.web.katalogdaten`) in ``web/api.py``.
"""

from __future__ import annotations

import math
from typing import Any, Callable, Dict, List, Optional, Sequence

from opencivil.bericht.formelsammlung import formelname, in_sammlung
from opencivil.bericht.markdown import block_markdown
from opencivil.bericht.projektstand import projektstand
from opencivil.bericht.zusammenfassung import Karte, zusammenfassen
from opencivil.core.einheiten import MM
from opencivil.core.kurzform import kurzform
from opencivil.core.protokoll import (
    GleichungBlock, HinweisBlock, Protokoll, TabellenBlock, Tafel, TextBlock,
    TitelBlock, darstellen, gesetzt,
)
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.projekt import BAUTEILE, Aufbau
from opencivil.web import diagrammdaten, werkstoffkurven
from opencivil.web.anzeige import zelle_dict
from opencivil.web.zeichendaten import zeichendaten

# ===========================================================================
# Werte und Protokoll
# ===========================================================================


def wert_dict(wert: Wert) -> dict:
    return {
        "id": wert.id,
        "kurzname": wert.definition.kurzname,
        "symbol": wert.symbol,
        "wert": wert.formatiert(),
        "zahl": wert.groesse.in_einheit(wert.einheit),
        # Rohzahl und Stellenzahl getrennt, damit eine Tabellenspalte feste
        # Nachkommastellen setzen kann. 'wert' streicht nachlaufende Nullen --
        # im Fliesstext richtig, in einer Zahlenkolonne nicht: dort stuende
        # sonst 205 neben 224.5.
        "stellen": wert.definition.stellen,
        "einheit": wert.einheit.beschriftung if wert.einheit.name not in ("", "-") else "",
        "einheit_latex": wert.einheit.latex or "",
        "beschreibung": wert.beschreibung,
        "referenz": wert.referenz,
        "quelle": wert.quelle.value,
        "quelle_text": wert.quelle.beschriftung,
        "herkunft": wert.herkunft or "",
        "latex": wert.zahl_latex(),
    }


def _titel_dict(block: TitelBlock) -> dict:
    return {"art": "titel", "text": block.text, "ebene": block.ebene,
            "raum": block.raum}


def _text_dict(block: TextBlock) -> dict:
    return {"art": "text", "text": block.text}


def _gleichung_dict(block: GleichungBlock) -> dict:
    eintrag = {
        "art": "gleichung",
        "latex": block.latex,
        # Fuer die Kopierknoepfe: der Block, wie er im Markdown-Bericht steht.
        "markdown": block_markdown(block),
        "titel": block.titel,
        "referenz": block.referenz,
        "wert_id": block.wert_id,
        "gruppe": block.gruppe,
    }
    # Die Seite der Formel im Notizbuch -- der Link «Formel» an der Gleichung.
    # Ihr Name kommt aus dem deutschen Block: das Notizbuch ist deutsch.
    if in_sammlung(block.deutsch):
        eintrag["formelseite"] = formelname(block.deutsch)
    return eintrag


def _tabelle_dict(block: TabellenBlock) -> dict:
    return {
        "art": "tabelle",
        "titel": block.titel,
        "kopf": [zelle_dict(z) for z in block.kopf],
        "zeilen": [[zelle_dict(z) for z in zeile] for zeile in block.zeilen],
        "ausrichtung": block.ausrichtung,
        "latex": block.als_latex(),
        "markdown": block_markdown(block),
    }


def _hinweis_dict(block: HinweisBlock) -> dict:
    return {
        "art": "hinweis",
        "text": block.text,
        "hinweisart": block.art.value,
        "beschriftung": block.beschriftung,
    }


#: Je Blockart, wie die Oberflaeche sie bekommt -- jede als JSON-Objekt.
TAFEL: Tafel[dict] = {
    TitelBlock: _titel_dict,
    TextBlock: _text_dict,
    GleichungBlock: _gleichung_dict,
    TabellenBlock: _tabelle_dict,
    HinweisBlock: _hinweis_dict,
}


def protokoll_liste(protokoll: Protokoll, sprache: str = "de") -> List[dict]:
    """
    Die Herleitung, wie die Oberflaeche sie bekommt -- in ``sprache``, weil
    jeder Block auch als Markdown und LaTeX mitkommt, fuer die Kopierknoepfe:
    die sind gesetzt und lassen sich danach nicht mehr uebersetzen.
    """
    return darstellen(protokoll, TAFEL, sprache)


def kurzform_liste(protokoll: Protokoll, ziele: Sequence[str], sprache: str = "de") -> List[dict]:
    """
    Die Kurzform je Ziel (:func:`opencivil.core.kurzform.kurzform`) -- ihre
    Zeilen als Gleichungen, wie die Herleitung sie bekommt.
    """
    return [gesetzt(b, TAFEL, sprache) for ziel in ziele for b in kurzform(protokoll, ziel)]


# ===========================================================================
# Loesung
# ===========================================================================


def loesung_dict(loesung: Loesung, aufbau: Optional[Aufbau] = None, *,
                 spannungsanalysen: Optional[dict] = None, sprache: str = "de") -> dict:
    """
    Vollstaendige Abbildung eines Rechenlaufs. ``spannungsanalysen`` sind die
    Zeichendaten der Analysen, wo der Aufrufer sie schon hat -- aus dem
    Zwischenspeicher (:func:`opencivil.web.dienst.rechnen`); sonst werden sie
    hier gerechnet. In ``sprache`` gesetzt ist nur, was als Markdown oder
    LaTeX mitkommt (:func:`protokoll_liste`); jeden anderen Satz uebersetzt
    der Dienst am Ausgang. Der Zwischenspeicher kennt so keine Sprache.
    """
    ergebnis: Dict[str, Any] = {
        "werte": {wid: wert_dict(w) for wid, w in loesung.werte.items()},
        "protokoll": protokoll_liste(loesung.protokoll, sprache),
        "reihenfolge": list(loesung.reihenfolge),
        "vollstaendig": loesung.vollstaendig,
        "fehlende": [
            {
                "id": f.id,
                "beschreibung": f.beschreibung,
                "benoetigt_von": f.benoetigt_von,
                "pfad": list(f.pfad),
                "einheit": (
                    f.definition.einheit.beschriftung
                    if f.definition and f.definition.einheit.name not in ("", "-")
                    else ""
                ),
            }
            for f in loesung.fehlende
        ],
        "nicht_berechenbar": [
            {
                "ziel": s.ziel,
                "verworfene_varianten": [
                    {"berechnung": bid, "grund": grund}
                    for bid, grund in s.verworfene_varianten
                ],
            }
            for s in loesung.nicht_berechenbar.values()
        ],
        "urteile": [
            {
                "name": u.name,
                # Namensraum des Nachweises -- danach gruppiert die Oberflaeche
                # die Zusammenfassung nach Platten.
                "raum": u.raum,
                "art": u.art,
                "fall": u.fall,
                # Wie er ausging: verfehlt, offen, erfuellt oder ohne -- siehe Stand.
                "stand": u.stand.value,
                # Einzige Kennzahl: Widerstand/Einwirkung, ab 1 erfuellt.
                "erfuellungsgrad": u.gradtext(),
                "erfuellungsgrad_zahl": u.erfuellungsgrad.si,
                "begruendung": u.begruendung,
                "hinweis": u.hinweis,
                "einwirkung": wert_dict(u.einwirkung) if u.einwirkung else None,
                "widerstand": wert_dict(u.widerstand) if u.widerstand else None,
            }
            # Die gefuehrten: ein stiller Nachweis waere in keiner Tabelle zu
            # finden. Wo er hingehoert, steht er: unter der
            # Zusammenfassung seiner Platte, als Hinweis.
            for u in loesung.gefuehrte_urteile
        ],
        "alle_nachweise_erfuellt": loesung.alle_nachweise_erfuellt,
    }
    if aufbau is not None:
        ergebnis["linien"] = diagrammdaten.linien(aufbau, loesung)
        ergebnis["werkstoffgesetze"] = werkstoffkurven.werkstoffgesetze(aufbau, loesung)
        ergebnis["querkraftkurven"] = diagrammdaten.querkraftkurven(aufbau, loesung)
        ergebnis["neigungskurven"] = diagrammdaten.neigungskurven(aufbau, loesung)
        ergebnis["spannungsanalysen"] = (
            spannungsanalysen if spannungsanalysen is not None
            else diagrammdaten.spannungsanalysen(aufbau, loesung))
        ergebnis["zusammenfassungen"] = zusammenfassungen(loesung, aufbau, sprache)
        # Je Bauteil, was seine Bilder vom Kern brauchen -- nach seiner Art
        # (zeichendaten.py). Die Bilder in einem Fall holt eine eigene
        # Anfrage (dienst.zeichnung).
        ergebnis["zeichendaten"] = zeichendaten(aufbau, loesung)
        ergebnis["warnungen"] = warnungen(aufbau)
        ergebnis["zuordnung"] = zuordnung(aufbau)
        # Je Material und Bauteil, dem noch etwas fehlt, was -- unter seiner
        # Liste wie in der Zuordnung. Die Oberflaeche sagt es an seiner
        # Stelle, nicht nur in der Herleitung (Benutzer, 2026-11-19), rot,
        # wo es falsch ist.
        ergebnis["unfertige"] = {liste: {} for liste in ergebnis["zuordnung"]}
        for kennung, u in aufbau.unfertige.items():
            ergebnis["unfertige"][u.liste][kennung] = {"name": u.name, "grund": u.grund,
                                                       "falsch": u.falsch}
        ergebnis["gebunden"] = gebunden(aufbau)
    return ergebnis


def gebunden(aufbau: Aufbau) -> Dict[str, Any]:
    """
    Je Kennung eines Eintrags, den ein Fundament bindet: seine Liste, er
    selbst, wie das Fundament ihn heute bindet -- in der Form der Datei;
    die Seite zeigt ihn gesperrt --, und wer ihn bindet (``von``): Liste,
    Kennung und Name, dazu die Sätze, die die Seite an ihm zeigt: woher
    er kommt, kurz in der Liste («aus Einzelfundament «F1»») und ganz über
    seinen Eingaben, und wo er sich ändern lässt, wenn jemand es versucht.
    Gespeichert wird er nie (:attr:`~opencivil.projekt.aufbau.kern.Aufbau.gebunden`).
    """
    return {kennung: {"liste": g.liste, "eintrag": g.eintrag.als_dict(),
                      "von": {"liste": g.besitzerliste, "kennung": g.besitzer.kennung,
                              "name": g.besitzer.name, "marke": g.besitzer.marke(),
                              "herkunft": g.besitzer.herkunft(),
                              "gehoert": g.besitzer.gehoert()}}
            for kennung, g in aufbau.gebunden.items()}


def stand(projekt, aufbau: Aufbau, loesung: Loesung) -> dict:
    """
    Wie es um das Projekt und jeden Eintrag steht
    (:mod:`~opencivil.bericht.projektstand`): die Kopfzeile, der Punkt an
    jedem Eintrag links und die Uebersicht. ``nachweis`` und ``grad`` sind
    die des massgebenden Nachweises.
    """
    ganz = projektstand(projekt, aufbau, loesung)
    return {
        "stand": ganz.stand.value,
        "satz": ganz.satz,
        "eintraege": {
            e.kennung: {
                "name": e.name, "app": e.app, "stand": e.stand.value, "satz": e.satz,
                "grund": e.grund, "zaehlt": e.zaehlt,
                "nachweis": e.massgebend.name if e.urteile else "",
                "grad": e.massgebend.gradtext() if e.urteile else "–",
            } for e in ganz.eintraege},
    }


def obergrenzen(projekt) -> Dict[str, str]:
    """
    Je Platte die Obergrenze der automatischen Bewehrung, fertig als Text --
    «4712 mm²/m» oder «keine». Die Oberflaeche zeigt sie neben den Eingaben,
    ohne selbst zu rechnen.
    """
    def text(grenze: float) -> str:
        return f"{grenze:.0f} mm²/m" if math.isfinite(grenze) else T("keine")

    return {q.kennung: text(q.automatik_grenze.je_meter) for q in projekt.querschnitte}


def warnungen(aufbau: Aufbau) -> List[dict]:
    """
    Die Hinweise des Aufbaus, je mit dem Namensraum seines Eintrags: die
    Oberflaeche grenzt ihn ein wie alles andere (:class:`~opencivil.projekt.aufbau.kern.Warnung`).
    """
    return [w._asdict() for w in aufbau.warnungen]


def zusammenfassungen(loesung: Loesung, aufbau: Aufbau, sprache: str = "de") -> dict:
    """
    Je Bauteil seine Karten, dieselben wie im Bericht
    (:func:`~opencivil.bericht.zusammenfassung.karten`): Gleichungen und
    Tabellen wie in der Herleitung, mit LaTeX und Markdown fuer die
    Kopierknoepfe, je Tabellenzeile ihr Auge, darunter die Saetze. Die
    Oberflaeche faerbt eine Zeile nach dem Stand ihres Urteils und haengt
    die Erklaerung als Tooltip an. Bis 2026-12-11 kamen die Nachweise, die
    Kennzahlen, der Schubfluss, die Produkte und der Grund, warum es keinen
    Nachweis gibt, je fuer sich, und die Seite legte daraus ihre Karten.
    """
    return {b.kennung: [_karte_dict(k, sprache) for k in b.karten]
            for b in zusammenfassen(aufbau, loesung).bauteile}


def _karte_dict(karte: Karte, sprache: str) -> dict:
    return {
        "art": karte.art,
        "titel": karte.titel,
        "bloecke": [gesetzt(b, TAFEL, sprache) for b in karte.bloecke],
        "augen": [{"ziel": a.ziel, "bezeichnung": a.bezeichnung, "erklaerung": a.erklaerung,
                   "stand": a.stand.value if a.stand is not None else None}
                  for a in karte.augen],
        "saetze": [{"text": s.text, "art": s.art.value} for s in karte.saetze],
        "grad_spalte": karte.grad_spalte,
        "stapel_spalten": list(karte.stapel),
    }


def zuordnung(aufbau: Aufbau) -> dict:
    """
    Verbindet die Kennungen der Oberflaeche mit den Wert-IDs des Rechenwerks:
    die Materialien und je Bauteilart unter ihrer Liste die Bauteile -- je
    Namensraum, Name und was :data:`_ZUORDNUNG` fuer ihre Art sagt.
    """
    ergebnis: Dict[str, Any] = {
        "materialien": {
            kennung: {
                "namensraum": stoff.id,
                "name": stoff.name,
                "art": stoff.art.value,
                "kennwerte": {
                    kurzname: definition.id
                    for kurzname, definition in stoff.definitionen.items()
                },
            }
            for kennung, stoff in aufbau.baustoffe.items()
        },
        **{art.liste: {} for art in BAUTEILE},
    }
    for teil in aufbau.bauteile():
        ergebnis[teil.art.liste][teil.kennung] = {
            "namensraum": teil.objekt.id, "name": teil.objekt.name,
            **_ZUORDNUNG.get(teil.art.name, _werte)(teil)}
    return ergebnis


def _werte(teil) -> dict:
    """Wo die Werte eines Bauteils stehen, nach Kurzname."""
    return {"werte": {k: d.id for k, d in teil.objekt.definitionen.items()}}


def _plattenzuordnung(teil) -> dict:
    qs = teil.objekt
    return {
        # Der Beton gehoert zur Platte und steht darum bei ihren
        # Abmessungen, nicht nur in der Materialliste.
        "beton": qs.beton.name,
        **_werte(teil),
        "nachweise": {
            nw.richtung.value: {
                "ziele": {n: d.id for n, d in nw.d_ausnutzung.items()},
                "eckwerte": {n: d.id for n, d in nw.d_eckwerte.items()},
            }
            for nw in teil.im_feld("nachweise")
        },
        # Durchmesser, Teilung und Stabzahl als Zahlen, nicht nur als
        # Text: das Querschnittsbild soll die tatsaechliche Teilung
        # zeichnen und nicht eine erfundene Stabzahl.
        "bewehrung": [
            {
                "lage": q.lage.nummer,
                "art": q.art.value,
                "richtung": q.lage.richtung.value,
                "stahl": q.lage.stahl.name if q.lage.stahl else "",
                "menge": q.posten.menge_text(),
                "phi": q.posten.durchmesser.in_einheit(MM),
                "abstand": (q.posten.abstand.in_einheit(MM)
                            if q.posten.abstand is not None else None),
                # anzahl ist eine blanke Zahl, keine Groesse -- Staebe
                # haben keine Einheit.
                "anzahl": q.posten.anzahl,
                "a_s_id": q.as_def.id,
                "z_id": q.z_def.id,
            }
            for q in qs.posten
        ],
    }


def _systemzuordnung(teil) -> dict:
    """
    Je Querschnitt eines Systems, wo A und I stehen -- und je Paar aus
    Querschnitt und Material EA und EI.
    """
    system = teil.objekt
    return {
        "querschnitte": {q: dict(werte) for q, werte in system.flaechen.items()},
        "steifigkeiten": [{"querschnitt": s.querschnitt, "material": s.material, **s.werte}
                          for s in system.steifigkeiten],
        # Je Querschnitt mit E_eq, wo es steht.
        "module": dict(system.module),
    }


#: Was eine Bauteilart in der Zuordnung mehr hat als Namensraum und Name --
#: ohne Eintrag ihre Werte (:func:`_werte`). Bis 2026-10-25 stand die
#: Zuordnung je Art von Hand da, zwei Bloecke wortgleich.
_ZUORDNUNG: Dict[str, Callable[[Any], dict]] = {
    "platte": _plattenzuordnung,
    "balkensystem": _systemzuordnung,
    "balkensystem3d": _systemzuordnung,
}
