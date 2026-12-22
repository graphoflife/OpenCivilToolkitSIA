"""
opencivil/web/katalogdaten.py -- was fest steht, fuer die Masken der Oberflaeche.

VERANTWORTUNG:
Der Katalog (:func:`katalog`): Normsorten und Materialarten; je Klasse von
Eintraegen ihre Feldangaben, ihre Vorlage und ihre Vorgaben; je Schalter
seine Stellungen (:func:`~opencivil.core.wahl.stellungen`); und was eine
App sonst braucht, um ihre Maske zu bauen -- das sagt jede App selbst, mit
der Funktion ``katalog`` neben ihren Daten (``pfahldaten``, ``qakatalog`` …).
Er haengt an keinem Projekt: die Oberflaeche holt ihn einmal.

Wichtig: hier wird nichts gerechnet und nichts formatiert, was der Rechenkern
nicht schon bestimmt hat. Bis 2026-12-11 stand der Katalog mit den Daten
einer Loesung (:mod:`opencivil.web.loesungsdaten`) in ``web/api.py``.
"""

from __future__ import annotations

from typing import Any, Dict, List

from opencivil.bewehrungssuche import DURCHMESSER, Suchmodus
from opencivil.core.nachweis import Stand
from opencivil.core.sprache import T, normstelle
from opencivil.core.wahl import stellungen
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.material.arten import MATERIALARTEN
from opencivil.material.beton import BETONSORTEN
from opencivil.material.betonstahl import STAHLSORTEN
from opencivil.material.spannstahl import Erzeugnis
from opencivil.nachweis.biegung_normalkraft import Erfuellungsart
from opencivil.nachweis.knicken import HILFE as KNICKHILFE, KRIECHEN
from opencivil.nachweis.rechenwahl import RECHENARTEN
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.spannungsbegrenzung import HILFE as STAHLSPANNUNGSHILFE
from opencivil.projekt.balkensystem import BalkensystemEintrag
from opencivil.projekt.balkensystem3d import Balkensystem3dEintrag
from opencivil.projekt.faelle import MitFaellen
from opencivil.projekt.felder import wahl_von
from opencivil.projekt.feldkatalog import eintragsklassen, feldangaben
from opencivil.projekt.projekt import Projekt
from opencivil.querschnitt.gesetzwahl import Holzrechnung, Werkstoffsatz
from opencivil.querschnitt.platte import BREITE_Y_MM
from opencivil.querschnitt.zugseite import UM_Y
from opencivil.spannungsanalyse import Analyseart
from opencivil.stabwerk.rechnung import Balkensystem, Balkensystem3d
from opencivil.stahlprofile import lage as profillage
from opencivil.stahlprofile.tabelle import PROFILREIHEN
from opencivil.web import (
    analytischdaten, balkendaten, boeschungsdaten, deckendaten, diagrammdaten, durchstanzdaten,
    erdbebendaten, erddruckdaten, fachwerkdaten, falldaten, fundamentdaten, grundbruchdaten,
    mauerwerkdaten, pfahldaten, qakatalog, schneewinddaten, setzungsdaten, stuetzmauerdaten,
    systemkatalog, verbindungsdaten,
)


def _satztitel() -> Dict[str, str]:
    """
    Je Art mit Wertesatz der Titel seines Schalters, mit den Zeichen ihrer
    Festigkeit: «Bemessungswert f_cd oder charakteristischer f_ck». Holz und
    Fluessigkeit stehen nicht da -- sie haben keinen Satz
    (:attr:`~opencivil.material.arten.Materialart.mit_satz`), und so haben
    sie keinen Schalter. Bis 2026-11-26 standen zwei Titel in der
    Oberflaeche, und jeder Stahl hiess «f_yd oder f_yk», auch der Baustahl
    und der Spannstahl.
    """
    titel = {}
    for name, art in MATERIALARTEN.items():
        if not art.mit_satz:
            continue
        zeichen = {v.kurzname: v.symbol.replace("{", "").replace("}", "") for v in art.vorlagen}
        d, k = (zeichen[satz.festigkeit(art.art)] for satz in Werkstoffsatz)
        titel[name] = T("Bemessungswert {d} oder charakteristischer {k}", d=d, k=k)
    return titel


def _vorlage(cls: type, sprache: str) -> Dict[str, Any]:
    """
    Wie ein frischer Eintrag dieser Klasse aussieht (:meth:`Beschreibung.frisch`)
    -- ohne Kennung, Namen und Materialien: die setzt die Oberflaeche.
    """
    return cls.frisch((), sprache).als_dict()


def _neues_projekt(sprache: str) -> Dict[str, Any]:
    """
    Ein neues Projekt der Mappe, wie «+» oben links es anlegt: mit dem ersten
    Beton und Stahl (:meth:`Projekt.neu`) und mit den Sandboxen.
    """
    projekt = Projekt.neu()
    projekt.sandboxen_anlegen(sprache=sprache)
    return projekt.als_dict()


def _vorgaben(cls: type) -> List[dict]:
    """
    Die Gruppen der Vorgaben einer Klasse von Eintraegen (``VORGABEN``) fuer
    den Katalog: je Stellung der Wahlen, nach denen sie sich richten, mit den
    Werten, die die Beschreibung fuer diese Wahlen kennt.
    """
    return [g.als_dict({n: wahl_von(cls, n) for n in g.aus_der_beschreibung}) for g in cls.VORGABEN]


def katalog(sprache: str = "de") -> dict:
    """
    Alles, was die Oberflaeche zum Aufbau ihrer Auswahlfelder braucht -- die
    Vorlagen frischer Eintraege mit den Namen, die das Werkzeug vergibt, in
    ``sprache``.
    """
    klassen = eintragsklassen(Projekt)
    return {
        "betonsorten": [
            {"sorte": sorte, "f_ck": s.f_ck, "f_ctm": s.f_ctm}
            for sorte, s in BETONSORTEN.items()
        ],
        "stahlsorten": [
            {
                "sorte": sorte,
                "f_yk": s.f_yk,
                "f_yk_druck": s.f_yk_druck,
                "eps_uk": s.eps_uk,
                "eps_ud": s.eps_ud,
            }
            for sorte, s in STAHLSORTEN.items()
        ],
        # Je Materialart, in ihrer Folge: wie sie heisst, in welcher
        # Reihenfolge das Fenster «Neues Material» die Sorten anbietet,
        # womit Kennungen und Namen eigener Materialien beginnen, worauf die
        # Kennwerte stehen -- die Kennwerte selbst und, wo es sie gibt, die
        # Erzeugnisse je Sorte. Dazu, wie ein Satz die Art nennt: «Neues Holz»,
        # «keine Flüssigkeit», ob ihre festen Sorten in einer Norm stehen, und
        # je Sorte, worauf ihre Kennwerte stehen -- beim Stahl II nicht auf
        # SIA 262:2025. Dazu je Sorte, deren Name ein Wort ist, wie sie heisst
        # (anzeigename in zustand.js).
        "materialarten": {
            name: {"titel": a.titel, "neu": a.neu, "eigen": a.eigen, "keinen": a.keinen,
                   "kein": a.kein, "aus_norm": a.aus_norm,
                   "kennung": a.kennung, "eigene": a.eigene,
                   "grundlage": a.grundlage, "anlegen": list(a.anlegen),
                   "grundlagen": {sorte: a.grundlage_von(sorte) for sorte in a.sorten},
                   "namen": dict(a.namen),
                   "kennwerte": [_vorlage_dict(v) for v in a.vorlagen],
                   "erzeugnisse": {sorte: [_erzeugnis_dict(e, sorte) for e in liste]
                                   for sorte, liste in a.erzeugnisse.items()},
                   "erzeugnisquelle": normstelle(a.erzeugnisquelle)}
            for name, a in MATERIALARTEN.items()
        },
        # Der graue Satz zum Kriechen im Fenster des Knickens, je nachdem, ob
        # φ über null ist -- derselbe Wortlaut wie in der Herleitung --, und
        # die Hilfe des Kapitels, mit den Vorgaben aus dem Kern.
        "knicken": {"kriechen": dict(KRIECHEN), "hilfe": KNICKHILFE},
        # Die Hilfe der beiden Kapitel der Stahlspannung, ebenso.
        "stahlspannung": {"hilfe": STAHLSPANNUNGSHILFE},
        "erfuellungsarten": stellungen(Erfuellungsart),
        # Die Stahlprofile, fuer Balkensystem und Querschnittsanalyse: je
        # Reihe ihre Namen in der Folge der Tabelle -- die Masse kennt nur
        # der Kern -- und die Skizze ihres mittleren Profils, das Bild im
        # Schalter der Reihe. Bis 2026-11-26 im Katalog der Balkensysteme.
        # Beim Vollstahl dazu die Masse, die man frei eingibt, je wie ein
        # Mass einer Vorlage: aus ihnen baut die Oberflaeche den Namen.
        "profilreihen": [{"kurz": r.kurz, "beschreibung": r.beschreibung,
                          "profile": [p.name for p in r.profile],
                          "frei": [m.als_dict() for m in r.frei],
                          "skizze": profillage.skizze(
                              r.profile[len(r.profile) // 2].name).als_dict()}
                         for r in PROFILREIHEN],
        # Je Klasse von Eintraegen, was der Kern ueber ihre Felder weiss --
        # Einheit, Grenzen, ob ganz -- und wie ein frischer Eintrag aussieht,
        # beides unter demselben Namen (:func:`eintragsklassen`). Die Oberflaeche
        # setzt an einer Vorlage nur Kennung, Name und Materialien. Bis
        # 2026-11-10 standen die Vorlagen von Hand da, unter eigenen Namen:
        # die Einwirkung einer Platte hiess dort «einwirkung», ihre Felder
        # «kombination».
        "felder": {name: feldangaben(cls) for name, cls in klassen.items()},
        "vorlagen": {name: _vorlage(cls, sprache) for name, cls in klassen.items()},
        # Was ein Nachweis aus seinem Eintrag liest, in den Gruppen seiner
        # Herleitung: die Karten seiner Maske, mit Zeichen, Beschriftung und
        # Hinweis (:func:`_vorgaben`). Bis 2026-11-20 schrieben die Masken
        # das ab.
        "vorgaben": {name: _vorgaben(cls) for name, cls in klassen.items() if cls.VORGABEN},
        # Wo die Lasten eines Bauteils mit Faellen stehen (``LASTEN``): danach
        # zaehlt die Seite je Lastfall seine Lasten. Bis 2026-12-11 zaehlte
        # jede App selbst.
        "lastorte": {name: list(cls.LASTEN) for name, cls in klassen.items()
                     if issubclass(cls, MitFaellen)},
        "faelle": falldaten.katalog(),
        # Ein neues Projekt der Mappe, wie «+» oben links es anlegt, und wie
        # es heisst, vor seiner Nummer: «Projekt 2» (:func:`_neues_projekt`).
        # Einen neuen Eintrag einer App legt seit 2026-12-11 der Kern selbst
        # an (``eintrag_anlegen`` im Dienst); bis dahin standen hier je Liste
        # seine Vorlage, sein Stamm und seine ersten Materialien.
        "neues_projekt": {"vorlage": _neues_projekt(sprache), "stamm": Projekt.STAMM},
        # Die Wahlen einer Durchstanzstelle -- je ein Schalter -- und welche
        # Felder der Nachweis mit jeder Stellung liest.
        "durchstanzen": durchstanzdaten.wahlen(),
        "decke": deckendaten.katalog(),
        # Was nur ein Fachwerkmodell braucht (:func:`fachwerkdaten.katalog`).
        "fachwerkmodell": fachwerkdaten.katalog(),
        # Was nur eine Wand aus Mauerwerk braucht (:func:`mauerwerkdaten.katalog`).
        "mauerwerk": mauerwerkdaten.katalog(),
        # Was nur eine Böschung braucht (:func:`boeschungsdaten.katalog`).
        "boeschung": boeschungsdaten.katalog(),
        "setzung": setzungsdaten.katalog(),
        "grundbruch": grundbruchdaten.katalog(),
        "fundament": fundamentdaten.katalog(),
        "erddruck": erddruckdaten.katalog(),
        "stuetzmauer": stuetzmauerdaten.katalog(),
        "verbindung": verbindungsdaten.katalog(),
        "schnee_wind": schneewinddaten.katalog(),
        # Wie ein Boden trägt -- der Schalter, den Pfahl, Grundbruch und Böschung
        # teilen -- und je Stellung die Felder, mit denen er so trägt.
        "verhalten": stellungen(Verhalten, werte=lambda w: list(w.festigkeiten)),
        "pfahl": pfahldaten.katalog(),
        "erdbeben": erdbebendaten.katalog(),
        "querschnittsanalyse": qakatalog.katalog(),
        # Die Wahlmoeglichkeiten der Balkensysteme, eben und im Raum -- mit
        # Beschriftung und Einheit, aus der Beschreibung, die mit ihnen rechnet.
        "balkensystem": systemkatalog.katalog(BalkensystemEintrag, Balkensystem, balkendaten.EBEN),
        "balkensystem3d": systemkatalog.katalog(Balkensystem3dEintrag, Balkensystem3d,
                                                balkendaten.RAUM),
        # Das Balkensystem analytisch: ohne Querschnitte und Materialien,
        # jede Zahl ein Bruch.
        "balkensystem_analytisch": analytischdaten.katalog(),
        # Die Fragen der Spannung-Dehnung-Analyse.
        "spannungsanalyse": {
            # Je Frage, welche Felder des Falls sie braucht und was ihre
            # Linie zeigt -- bis 2026-10-18 stand beides je Art in der
            # Oberflaeche (nachweise.js, spannungsbild.js).
            "arten": stellungen(Analyseart, beschriftung=lambda a: a.kurz,
                                titel=lambda a: a.beschriftung,
                                eingaben=lambda a: list(a.eingaben),
                                groessen=diagrammdaten.liniengroessen),
            # Worauf sich M und N einer Platte in y beziehen: stets auf den
            # Laufmeter, nicht auf b -- fuer den Kopf des Fensters.
            "breite_y": BREITE_Y_MM,
        },
        # Was ein Nachweis-Kapitel und eine Analyse waehlen: je Material den
        # Wertesatz, je Beton die Rechenart, in einer Analyse je Holz, wie es
        # rechnet. Welche Arten ein Kapitel anbietet, sagt sein Feld
        # (`felder`, `wahl`); hier stehen sie alle mit Namen und Bild.
        "rechenwahl": {
            "werkstoffsaetze": qakatalog.WERKSTOFFSAETZE,
            "satztitel": _satztitel(),
            # Je Rechenart, ob die Kriechzahl bei ihr wirkt.
            "rechenarten": stellungen(RECHENARTEN, bild="rechenart", kurz=lambda a: a.kurz,
                                      mit_kriechzahl=lambda a: a.mit_kriechzahl),
            "holzrechnungen": stellungen(Holzrechnung, kurz=lambda h: h.kurz),
        },
        # `fliessnachweis` sagt, ob diese Anforderung den Nachweis gegen
        # das Fliessen unter haeufiger Einwirkung ueberhaupt verlangt -- bei
        # normaler steht in Tabelle 17 ein Strich. Die Oberflaeche braucht
        # das, um die eingetragenen Lastfaelle nicht stillschweigend
        # wegzurechnen; die Regel selbst steht bei der Anforderung. Der
        # quasi-staendige Nachweis aus der Rissbreite laeuft immer.
        "rissanforderungen": stellungen(Rissanforderung,
                                        fliessnachweis=lambda a: a.gegen_fliessen),
        # Die lieferbaren Stabdurchmesser -- die Stufen der Durchmesserfelder
        # und die Liste, durch die die Suche geht. Eine Liste, nicht zwei.
        "durchmesser": list(DURCHMESSER),
        # Wie ein Urteil ausgehen kann, in der Folge seines Gewichts, je mit
        # seinem Wort: «nicht erfüllt», … -- für die Bilder und ihre Legenden.
        "staende": stellungen(Stand, beschriftung=lambda s: s.wort),
        "suchmodi": stellungen(Suchmodus),
        # Die Seiten, die ein Verformungsfall ziehen kann -- mit dem Pfeil, wie
        # die Zugseite der Querschnittsanalyse.
        "verformung": {"zugseiten": stellungen(UM_Y, beschriftung=lambda s: s.value,
                                               pfeil=lambda s: s.pfeil)},
    }


def _erzeugnis_dict(erzeugnis: Erzeugnis, sorte: str) -> dict:
    """Ein Erzeugnis einer Sorte: Art, ⌀ in mm, Fläche in mm², Bezeichnung und sein Modul."""
    return {"art": erzeugnis.art.value, "beschriftung": erzeugnis.art.beschriftung,
            "durchmesser": erzeugnis.durchmesser, "flaeche": erzeugnis.flaeche,
            "bezeichnung": erzeugnis.bezeichnung(sorte), "modul": erzeugnis.modul}


def _vorlage_dict(vorlage) -> dict:
    return {
        "kurzname": vorlage.kurzname,
        "symbol": vorlage.symbol,
        "einheit": vorlage.einheit.beschriftung,
        "einheit_latex": vorlage.einheit.latex or "",
        "beschreibung": vorlage.beschreibung,
        "referenz": normstelle(vorlage.referenz),
        "stellen": vorlage.stellen,
        "berechnet": vorlage.ist_berechnet,
        "aus_sorte": not vorlage.ist_berechnet and not vorlage.ist_festwert,
        # Die Grenze, wie die Felder eines Eintrags sie tragen (``felder``).
        "angabe": vorlage.bereich.angabe(),
    }
