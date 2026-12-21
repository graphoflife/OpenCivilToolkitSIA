"""
opencivil/web/qakatalog.py -- was die Masken der Querschnittsanalyse brauchen.

VERANTWORTUNG:
Der Teil des Katalogs (:mod:`opencivil.web.katalogdaten`), der nur die
Querschnittsanalyse angeht: die Stellungen ihrer Schalter und ihre Vorlagen.
Er haengt an keinem Projekt.
"""

from __future__ import annotations

from typing import Any, Dict

from opencivil.core.sprache import T, normstelle
from opencivil.core.wahl import stellungen
from opencivil.material.holz import REFERENZ_ETA_T, STOSSARTIG, TABELLE_4, Feuchteklasse, eta_t
from opencivil.material.spannstahl import Erzeugnisart
from opencivil.nachweis.qa_blechverbund import EINE_RICHTUNG
from opencivil.projekt.aus_system import Stabwahl
from opencivil.projekt.qa_elemente import SCHNITTE, VORSILBEN
from opencivil.querschnitt import profilblech
from opencivil.querschnitt.bauweise import BEWEHRT
from opencivil.querschnitt.geometrie import VERSCHMIERT, Linienart
from opencivil.querschnitt.gesetzwahl import Werkstoffsatz
from opencivil.querschnitt.spannglieder import (
    FAKTOREN, NEIGUNG_ERKLAERT, Flaechenangabe, Spannwirkung, Verbund,
)
from opencivil.querschnitt.vorlagen import BUEGEL, UEBERDECKUNG, VORLAGEN
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.stahlbau.stabilitaet import Knickkurve
from opencivil.stahlprofile import lage as profillage
from opencivil.verbund import blechdecke
from opencivil.verbund.duebel import Verduebelung
from opencivil.web import diagrammdaten
from opencivil.web.anzeige import groessen_als_dict

#: Die Wertesaetze und Betongesetze mit Beschriftung -- dieselben in der
#: Querschnittsanalyse und in jeder Spannung-Dehnung-Analyse. ``kurz`` fuer
#: die Karte einer Analyse, in der die lange nicht Platz hat. Die Woerter
#: stehen beim Wertesatz selbst.
WERKSTOFFSAETZE = stellungen(Werkstoffsatz, kurz=lambda s: s.kurz)
#: Wie die Angaben einer verschmierten Stablinie heissen: kurz im Schalter,
#: lang in seinem Titel -- je Angabe, die die Beschreibung kennt.
_VERSCHMIERUNGEN = {
    "flaeche": (T("Stahlfläche"), T("Die Stahlfläche der ganzen Linie, von Hand")),
    "staebe": (T("⌀ und Teilung"), T("Stäbe ⌀ im Abstand s über die Länge L, verschmiert: L/s · "
                                    "π⌀²/4")),
}


def katalog() -> Dict[str, Any]:
    """Die Wahlmoeglichkeiten der Querschnittsanalyse, mit Beschriftung."""
    return {
        # Je Liste der Zeichnung, womit die Kennungen ihrer Elemente beginnen.
        "vorsilben": dict(VORSILBEN),
        "linienarten": stellungen(Linienart, bild="linie"),
        # Wie die Flaeche einer verschmierten Linie angegeben ist.
        "verschmierungen": [{"wert": wert, "beschriftung": _VERSCHMIERUNGEN[wert][0],
                             "titel": _VERSCHMIERUNGEN[wert][1]} for wert in VERSCHMIERT],
        "werkstoffsaetze": WERKSTOFFSAETZE,
        "schnitte": list(SCHNITTE),
        # Die Groessen, bei denen das Interaktionsdiagramm schneidet --
        # Achsentitel, Einheit und Schritt des festen Werts.
        "interaktion": groessen_als_dict(diagrammdaten.INTERAKTION),
        # Welche Staebe eines Balkensystems ihre Stellen geben: alle mit
        # dieser Analyse als Querschnitt, oder gewaehlte.
        "stabwahlen": stellungen(Stabwahl),
        # Die Seiten, die ein positives Moment einer Analyse zieht -- und
        # wie dann ihre Raender heissen: der gedrueckte, der gezogene.
        "zugseiten": stellungen(Zugseite, pfeil=lambda z: z.pfeil,
                                raender=lambda z: list(z.raender)),
        # Die Stellungen der Knickspannungskurve je Achse eines
        # Stahlquerschnitts: die des Profils oder eine gewaehlte.
        "knickkurven": stellungen(Knickkurve, bild="knickkurve"),
        # Beim Verbund: Stahl und Beton voll verduebelt angenommen, oder
        # mit Kopfbolzenduebeln gerechnet.
        "verduebelungen": stellungen(Verduebelung, bild="verduebelung"),
        # Bei der Blechverbunddecke: wo ihr Feld liegt und wie die Last
        # steht -- danach die Schublaenge in (28); ``mit_abstand``, ob sie
        # dann der Abstand a ist. Dazu der Schluessel, unter dem die
        # Anfrage ``vorlage`` eine Decke skizziert, und was die Decke
        # nachweist.
        "blechfelder": stellungen(blechdecke.Feld, bild="blechfeld"),
        "blechlasten": stellungen(blechdecke.Belastung, bild="blechlast",
                                  mit_abstand=lambda b: b.mit_abstand),
        "blechdecke": {"schluessel": profilblech.VORLAGE, "richtung": EINE_RICHTUNG},
        # Beim Holz: die Feuchteklassen, je wo das Holz so feucht ist und
        # ihr η_w, und je Fall die Dauer der Einwirkung, mit ihrem η_t.
        "feuchteklassen": stellungen(
            Feuchteklasse, bild="feuchteklasse",
            titel=lambda k: T("{erklaerung} η_w = {eta_w:g} ({tabelle}).",
                              erklaerung=k.erklaerung, eta_w=k.eta_w,
                              tabelle=normstelle(TABELLE_4)),
            stand=lambda k: T("{stellung}, η_w = {eta_w:g}", stellung=k.beschriftung,
                              eta_w=k.eta_w)),
        "einwirkungsdauern": [
            {"wert": False, "beschriftung": T("normal"),
             "titel": T("η_t = {eta:g}: eine Einwirkung, die nicht stossartig ist",
                        eta=eta_t(False))},
            {"wert": True, "beschriftung": T("stossartig"),
             "titel": T("η_t = {eta:g}: stossartig, {beispiele} ({referenz})", eta=eta_t(True),
                        beispiele=STOSSARTIG, referenz=normstelle(REFERENZ_ETA_T))},
        ],
        # Das Stahlprofil: der Schluessel, unter dem die Anfrage
        # ``vorlage`` es skizziert, und die Stellungen der Drehung.
        "profil": {
            "schluessel": profillage.VORLAGE,
            "drehungen": [{"wert": d, "beschriftung": f"{d}°",
                           "titel": T("Um {d}° gegen den Uhrzeigersinn gedreht", d=d)}
                          for d in profillage.DREHUNGEN],
        },
        # Die Vorlagen aus Flaechen mit ihren Massen, ihren Lagen und
        # einem zweiten Material, wo sie eines zur Wahl stellen -- und je
        # eine Skizze nach Vorgabe fuer das Bildchen auf ihrem Knopf.
        # Ueberdeckung und Buegel sind Masse aller Vorlagen.
        "vorlagen": [
            {"schluessel": v.schluessel, "name": v.name, "hat_waende": v.hat_waende,
             "masse": [m.als_dict() for m in v.masse],
             "lagen": [l.als_dict() for l in v.lagen],
             "stoffe": [s.als_dict() for s in v.stoffe],
             "skizze": v.bauen().als_dict()}
            for v in VORLAGEN
        ],
        "ueberdeckung": UEBERDECKUNG.als_dict(),
        "buegel": BUEGEL.als_dict(),
        # Worin Bewehrung liegt: eine Vorlage aus anderem kommt ohne.
        "bewehrt": BEWEHRT.value,
        # Die Schalter eines Spannglieds, wie seine Faktoren stehen und
        # was seine Neigung heisst -- die Regeln stehen in
        # opencivil.querschnitt.spannglieder. Je Wirkung, ob die Neigung
        # zaehlt: sonst steht an ihrem Feld, warum nicht. Die Arten fuer
        # die eingegebene Flaeche: welche eine Sorte hat, sagen ihre
        # Erzeugnisse (materialarten).
        "spannglied": {
            "angaben": stellungen(Flaechenangabe),
            "arten": stellungen(Erzeugnisart, mehrzahl=lambda a: a.mehrzahl),
            "wirkungen": stellungen(Spannwirkung, bild="wirkung", kurz=lambda w: w.kurz,
                                    neigung=lambda w: w.mit_neigung),
            "verbunde": stellungen(Verbund, kurz=lambda v: v.kurz),
            "faktoren": [dict(f) for f in FAKTOREN],
            "neigung": dict(NEIGUNG_ERKLAERT),
        },
    }
