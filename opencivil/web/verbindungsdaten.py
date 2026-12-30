"""
opencivil/web/verbindungsdaten.py -- was die Oberfläche von einer Verbindung zeichnet.

VERANTWORTUNG:
Die Sichten ihres Bilds (:mod:`opencivil.verbindungen.zeichnung`), in mm, und
die Legende darunter. Rechnet sie nicht -- ein Abstand ist zu klein, ein Stahl
fehlt --, kommt das Bild aus den eingegebenen Zahlen (:func:`trotzdem`): so
sieht man, welcher Abstand es ist.

Gerechnet wird hier nichts, was nicht der Kern schon weiss.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.rechenwerk import Loesung
from opencivil.core.wahl import stellungen
from opencivil.projekt import Aufbau
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.projekt.verbindung_frei import startknoten
from opencivil.projekt.artteil import ROHRE
from opencivil.stahlprofile.formen import I_PROFIL, Bauart
from opencivil.stahlprofile.tabelle import PROFILREIHEN
from opencivil.stahlprofile.winkel import WINKEL
from opencivil.verbindungen.arten import (
    Paarung, Verbindungsart, gekreuzt, holzende, knotenblech, lochblech, nagelstoss, profilstoss, rahmenknoten, rohr,
    schlitzblech, stuetzenfuss, stuetzenstoss, vollgewinde, winkelanschluss,
)
from opencivil.verbindungen.arten.auflage import Auflage
from opencivil.verbindungen.arten.holzauflager import Kerblage, Unterlage
from opencivil.verbindungen.arten.fahnenblech import Abstandswahl, Anschluss, Blechlage, Gelenk, Spalten
from opencivil.verbindungen.arten.versatz import Versatzform
from opencivil.verbindungen.arten.winkelverbinder import Winkelzahl
from opencivil.verbindungen.arten.traegerende import Ausklinkung
from opencivil.verbindungen.bauteil import Verbindungsbefund
from opencivil.verbindungen.frei import fugen as freie_fugen
from opencivil.verbindungen.frei.teile import Kante, Teilart, Teilende
from opencivil.verbindungen.fuge import Fugenflaeche, Stabende, Stablage
from opencivil.verbindungen.holzfuss import Halt
from opencivil.verbindungen.koecher import Schalung
from opencivil.verbindungen.mittel.formteil import Datenblattwert
from opencivil.verbindungen.mittel.nagel import Bohrung, Drahtgroesse, Nagelart, Nagelgroesse
from opencivil.verbindungen.mittel.querdruck import Eindrueckung, Verfahren
from opencivil.verbindungen.mittel.anker import Verankerung
from opencivil.verbindungen.mittel.kopfbolzen import Betonzustand
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse
from opencivil.verbindungen.mittel.stabduebel import Bolzengroesse, Stabduebelgroesse
from opencivil.verbindungen.mittel.vollgewinde import Gewindegroesse
from opencivil.verbindungen.stuetzenknoten import Seite
from opencivil.web.anzeige import zeile


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Eine Verbindung, die nicht rechnet: nur die Meldungen, warum."""
    return {"sichten": [], "koerper": [], "legende": [], "nicht_geprueft": [], "meldungen": meldungen,
            "aus_system": None, "vom_knoten": None}


def trotzdem(eintrag: VerbindungEintrag, form: Any = None) -> Dict[str, Any]:
    """Das Bild dessen, was schon gebaut ist, sonst aus den eingegebenen Zahlen -- keines, wo ein Profil nicht geht."""
    return {} if any(eintrag.regeln("")) else _bild(form or eintrag.form())


def _bild(form: Any) -> Dict[str, Any]:
    return {"sichten": [s.als_dict() for s in form.zeichnung()], "koerper": form.raumbild().als_liste(),
            "nicht_geprueft": list(form.nicht_geprueft())}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Verbindung braucht."""
    teil = aufbau.bauteil(kennung)
    befund: Optional[Verbindungsbefund] = loesung.befunde.get(teil.objekt.rechnung.id)
    aus = {"aus_system": None, "vom_knoten": None, **_von_aussen(teil)}
    if befund is None:
        return {**leer([]), **trotzdem(teil.eintrag), **aus}
    return {**leer([]), **_bild(befund.form), "legende": _legende(teil.objekt, befund), **aus}


def _von_aussen(teil: Any) -> Dict[str, Any]:
    """
    Was die Kachel «Aus dem Balkensystem» oder «Aus dem Stahlknoten» zeigt -- leer ohne
    beides: zu welcher Wahl es gehört (nach einer anderen gilt es nicht mehr), die grauen
    Sätze, wie viele Kombinationen gerechnet sind, und die äussersten in kN und kNm.
    """
    von = teil.aus_system
    if von is None:
        return {}
    wahl = teil.eintrag.artteil.vom_knoten if von.quelle == "vom_knoten" else teil.eintrag.von_stabenden
    return {von.quelle: {"wahl": wahl.als_dict(), "hinweise": von.hinweise,
                         "anzahl": len(von.kraefte), "nimmt": list(von.nimmt),
                         "kraefte": [{"name": name, **{z: getattr(k, z) / 1e3 for z in ("V", "N", "M")}}
                                     for name, k in von.aeusserste()]}}


def _legende(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    """Was unter dem Bild steht, je Art -- ohne Rechnung nichts."""
    return [zeile(satz) for satz in verbindung.legende(befund)] if befund.bereit else []


def katalog() -> Dict[str, Any]:
    """
    Die Wahlen einer Verbindung -- je ein Schalter --, zuerst ihre Paarungen,
    je mit ihren Arten, dann je Art die eigenen; die Reihen mit I-Profilen und
    die Hilfe.
    """
    return {
        "paarungen": stellungen(Paarung, bild="vb-paarung",
                                arten=lambda p: stellungen(p.arten, bild="vb-art")),
        "anschluesse": stellungen(Anschluss, bild="vb-anschluss"),
        "auflagen": stellungen(Auflage, bild="vb-anschluss"),
        "ausklinkungen": stellungen(Ausklinkung, bild="vb-ende"),
        "gelenke": stellungen(Gelenk),
        "lagen": stellungen(Blechlage),
        "groessen": stellungen(Schraubengroesse),
        "klassen": stellungen(Festigkeitsklasse),
        "fugen": stellungen(Scherfuge),
        "spalten": stellungen(Spalten),
        "abstaende": stellungen(Abstandswahl),
        "reihen": [r.kurz for r in PROFILREIHEN if r.form is I_PROFIL],
        "stabformen": stellungen(knotenblech.Stabform),
        "stabzahlen": stellungen(knotenblech.Stabzahl),
        "schenkel": stellungen(knotenblech.Schenkelwahl),
        "systemlinien": stellungen(knotenblech.Systemlinie),
        "rohrreihen": [r.kurz for r in PROFILREIHEN if r.form.bauart in ROHRE],
        "rohrseiten": stellungen(rohr.Rohrseite),
        "flanschlaschen": stellungen(profilstoss.Flanschlaschen, bild="vb-flanschlaschen"),
        "momentwege": stellungen(profilstoss.Momentweg),
        "stossdruckwege": stellungen(stuetzenstoss.Druckweg, bild="vb-stossdruck"),
        "stuetzenenden": stellungen(rahmenknoten.Stuetzenende, bild="vb-stuetzenende"),
        "nahtarten": stellungen(rahmenknoten.Nahtart),
        "rippen": stellungen(rahmenknoten.Rippenwahl, bild="vb-rippen"),
        "schubfelder": stellungen(rahmenknoten.Verstaerkung, bild="vb-schubfeld"),
        "winkelzahlen": stellungen(winkelanschluss.Winkelzahl, bild="vb-winkelzahl"),
        "stegschenkel": stellungen(winkelanschluss.Stegschenkel),
        "winkel": [{"name": w.name, "ungleich": not w.gleichschenklig} for w in WINKEL.values()],
        "stabduebel": stellungen(Stabduebelgroesse),
        "bolzen": stellungen(Bolzengroesse),
        "holzabstaende": stellungen(holzende.Abstandswahl),
        "naegel": stellungen(Nagelgroesse),
        "bohrungen": stellungen(Bohrung),
        "nagelabstaende": stellungen(lochblech.Nagelabstand),
        "stossnaegel": stellungen(Drahtgroesse),
        "nagelarten": stellungen(Nagelart),
        "stossnagelabstaende": stellungen(nagelstoss.Nagelabstand),
        "kreuzabstaende": stellungen(gekreuzt.Kreuzabstand),
        "anordnungen": stellungen(gekreuzt.Anordnung, bild="vb-kreuz"),
        "blechzahlen": stellungen(schlitzblech.Blechzahl),
        "teilungen": stellungen(schlitzblech.Teilung),
        "stiftlagen": stellungen(holzende.Stiftlage),
        "verstaerkungen": stellungen(holzende.Verstaerkung),
        "querdruckverfahren": stellungen(Verfahren),
        "eindrueckungen": stellungen(Eindrueckung),
        "unterlagen": stellungen(Unterlage, bild="vb-unterlage"),
        "kerblagen": stellungen(Kerblage, bild="vb-kerbe"),
        "versatzformen": stellungen(Versatzform, bild="vb-versatz"),
        "gewindegroessen": stellungen(Gewindegroesse),
        "schraubenstellungen": stellungen(vollgewinde.Schraubenstellung, bild="vb-schraeg"),
        "schraubenprodukte": stellungen(vollgewinde.Schraubenprodukt),
        "datenblattwerte": stellungen(Datenblattwert),
        "verbinderzahlen": stellungen(Winkelzahl),
        "druckwege": stellungen(stuetzenfuss.Druckweg),
        "querrichtungen": stellungen(stuetzenfuss.Querrichtung, bild="vb-richtung"),
        "schubwege": stellungen(stuetzenfuss.Schubweg, bild="vb-schub"),
        "verankerungen": stellungen(Verankerung, bild="vb-anker"),
        "betonzustaende": stellungen(Betonzustand, bild="vb-zustand"),
        "schalungen": stellungen(Schalung, bild="vb-schalung"),
        "halte": stellungen(Halt, bild="vb-halt"),
        "fugenflaechen": stellungen(Fugenflaeche),
        "stablagen": stellungen(Stablage, bild="vb-lage"),
        "stabenden": stellungen(Stabende, bild="vb-stabende"),
        "seiten": stellungen(Seite, bild="vb-seite"),
        "teilarten": stellungen(Teilart),
        "teilenden": stellungen(Teilende),
        "teilkanten": stellungen(Kante),
        "fugenarten": stellungen(freie_fugen.Fugenart),
        "freie_bohrungen": stellungen(freie_fugen.Bohrung),
        "freie_reihen": [r.kurz for r in PROFILREIHEN if r.form is I_PROFIL or r.form.bauart is Bauart.KASTEN],
        "freier_anfang": startknoten().als_dict(),
        "am_knoten": [a.value for a in Verbindungsart if a.klasse.AM_KNOTEN],
        "nimmt": {a.value: list(a.klasse.NIMMT) for a in Verbindungsart},
        "stossartig": [a.value for a in Verbindungsart if a.klasse.STOSSARTIG],
        "hilfe": {a.value: a.klasse.HILFE for a in Verbindungsart},
    }
