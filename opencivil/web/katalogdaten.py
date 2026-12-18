"""
opencivil/web/katalogdaten.py -- was fest steht, fuer die Masken der Oberflaeche.

VERANTWORTUNG:
Der Katalog (:func:`katalog`): Normsorten und Materialarten; je Klasse von
Eintraegen ihre Feldangaben, ihre Vorlage und ihre Vorgaben; je Schalter
seine Stellungen (:func:`~opencivil.core.wahl.stellungen`); und was eine
App sonst braucht, um ihre Maske zu bauen. Er haengt an keinem Projekt: die
Oberflaeche holt ihn einmal.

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
from opencivil.decke.modell import Aufteilung, Verfahren
from opencivil.decke.schnitt import BALKENGROESSEN
from opencivil.erdbeben import ersatzkraft
from opencivil.erdbeben.ersatzkraft import Schwingzeit
from opencivil.erdbeben.standort import Baugrundklasse, Bauwerksklasse, Erdbebenzone
from opencivil.erddruck.hilfe import HILFE as ERDDRUCKHILFE
from opencivil.erddruck.wand import Erddruckart, Wandreibung, Zugzone
from opencivil.erddruck.werk import Grundwasser
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.fundament.bauteil import Kombinationsart
from opencivil.fundament.geometrie import Form, Plattenseiten, Seiten
from opencivil.fundament.geometrie import Stuetzenform as FundamentStuetze
from opencivil.geotechnik.grundbruch import HINWEIS_ABSCHEREN
from opencivil.geotechnik.setzung import Steifigkeit
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.material.arten import MATERIALARTEN
from opencivil.material.beton import BETONSORTEN
from opencivil.material.betonstahl import STAHLSORTEN
from opencivil.material.holz import REFERENZ_ETA_T, STOSSARTIG, TABELLE_4, Feuchteklasse, eta_t
from opencivil.material.spannstahl import Erzeugnis, Erzeugnisart
from opencivil.nachweis.biegung_normalkraft import Erfuellungsart
from opencivil.nachweis.knicken import HILFE as KNICKHILFE, KRIECHEN
from opencivil.nachweis.qa_blechverbund import EINE_RICHTUNG
from opencivil.nachweis.rechenwahl import RECHENARTEN
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.ueberdeckung import Expositionsklasse, Untergrund
from opencivil.nachweis.verankerung import Endausbildung
from opencivil.nachweis.spannungsbegrenzung import HILFE as STAHLSPANNUNGSHILFE
from opencivil.pfahl.boden import Mantel
from opencivil.pfahl.hilfe import HILFE as PFAHLHILFE
from opencivil.pfahl.pfahl import (
    Abscheren, Grundlage, Kopf, Pfahlart, Spitze, Tragglied, Umrechnung,
)
from opencivil.projekt.aus_system import Stabwahl
from opencivil.projekt.balkensystem import BalkensystemEintrag
from opencivil.projekt.balkensystem3d import Balkensystem3dEintrag
from opencivil.projekt.decke import DIAGRAMMGROESSEN as DECKENGROESSEN
from opencivil.projekt.decke import TEILE as DECKENTEILE
from opencivil.projekt.faelle import MitFaellen
from opencivil.projekt.felder import wahl_von
from opencivil.projekt.grundbruch import einheiten_der_kombination
from opencivil.projekt.feldkatalog import eintragsklassen, feldangaben
from opencivil.projekt.projekt import Projekt
from opencivil.projekt.qa_elemente import SCHNITTE, VORSILBEN as QA_VORSILBEN
from opencivil.querschnitt import profilblech
from opencivil.querschnitt.bauweise import BEWEHRT
from opencivil.querschnitt.geometrie import VERSCHMIERT, Linienart
from opencivil.querschnitt.gesetzwahl import Holzrechnung, Werkstoffsatz
from opencivil.querschnitt.platte import BREITE_Y_MM, Richtung
from opencivil.querschnitt.spannglieder import (
    FAKTOREN, NEIGUNG_ERKLAERT, Flaechenangabe, Spannwirkung, Verbund,
)
from opencivil.querschnitt.vorlagen import BUEGEL, UEBERDECKUNG, VORLAGEN
from opencivil.querschnitt.zugseite import UM_Y, Zugseite
from opencivil.spannungsanalyse import Analyseart
from opencivil.stabwerk.rechnung import Balkensystem
from opencivil.stabwerk.rechnung import Balkensystem3d
from opencivil.stahlbau.stabilitaet import Knickkurve
from opencivil.stahlprofile import lage as profillage
from opencivil.stahlprofile.tabelle import PROFILREIHEN
from opencivil.verbund import blechdecke
from opencivil.verbund.duebel import Verduebelung
from opencivil.web import (
    analytischdaten, balkendaten, boeschungsdaten, deckendaten, diagrammdaten, durchstanzdaten,
    fachwerkdaten, mauerwerkdaten, systemkatalog,
)
from opencivil.web.anzeige import groessen_als_dict

#: Die Wertesaetze und Betongesetze mit Beschriftung -- dieselben in der
#: Querschnittsanalyse und in jeder Spannung-Dehnung-Analyse. ``kurz`` fuer
#: die Karte einer Analyse, in der die lange nicht Platz hat. Die Woerter
#: stehen beim Wertesatz selbst.
_WERKSTOFFSAETZE = stellungen(Werkstoffsatz, kurz=lambda s: s.kurz)
#: Wie die Angaben einer verschmierten Stablinie heissen: kurz im Schalter,
#: lang in seinem Titel -- je Angabe, die die Beschreibung kennt.
_VERSCHMIERUNGEN = {
    "flaeche": (T("Stahlfläche"), T("Die Stahlfläche der ganzen Linie, von Hand")),
    "staebe": (T("⌀ und Teilung"), T("Stäbe ⌀ im Abstand s über die Länge L, verschmiert: L/s · "
                                    "π⌀²/4")),
}
#: Wie die Ergebnisbilder einer Decke heissen: kurz im Schalter, lang ueber
#: dem Bild -- je Groesse, die die Beschreibung kennt. M und V sind die eines
#: ganzen Trägers.
_DECKENGROESSEN = {
    "m_x": ("m_x", T("Moment m_x")), "m_y": ("m_y", T("Moment m_y")),
    "m_xy": ("m_xy", T("Drillmoment m_xy")),
    "v_x": ("v_x", T("Querkraft v_x")), "v_y": ("v_y", T("Querkraft v_y")),
    "v_0": ("v_0", T("Hauptquerkraft v_0")), "w": ("w", T("Durchbiegung w")),
    "m_xu": ("m_xu", T("Erforderlicher Biegewiderstand m_xu, unten: m_x + |m_xy|")),
    "m_yu": ("m_yu", T("Erforderlicher Biegewiderstand m_yu, unten: m_y + |m_xy|")),
    "m_xu_oben": ("m′_xu", T("Erforderlicher Biegewiderstand m′_xu, oben: −m_x + |m_xy|")),
    "m_yu_oben": ("m′_yu", T("Erforderlicher Biegewiderstand m′_yu, oben: −m_y + |m_xy|")),
    "lager": (T("Lager"), T("Lagerkräfte")),
    "M": ("M", T("Moment M")), "V": ("V", T("Querkraft V")),
}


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
        # Ein neues Projekt der Mappe, wie «+» oben links es anlegt, und wie
        # es heisst, vor seiner Nummer: «Projekt 2» (:func:`_neues_projekt`).
        # Einen neuen Eintrag einer App legt seit 2026-12-11 der Kern selbst
        # an (``eintrag_anlegen`` im Dienst); bis dahin standen hier je Liste
        # seine Vorlage, sein Stamm und seine ersten Materialien.
        "neues_projekt": {"vorlage": _neues_projekt(sprache), "stamm": Projekt.STAMM},
        # Die Wahlen einer Durchstanzstelle -- je ein Schalter -- und welche
        # Felder der Nachweis mit jeder Stellung liest.
        "durchstanzen": durchstanzdaten.wahlen(),
        # Wie eine Decke die Last auf ihre zwei Richtungen aufteilt -- und
        # ihre Teile mit Vorsilbe, Namen und Form (``TEILE``).
        "decke": {
            "teile": [art.als_dict() for art in DECKENTEILE],
            "verfahren": stellungen(Verfahren, bild="verfahren"),
            "aufteilungen": stellungen(Aufteilung),
            # Was ein Ergebnisbild zeigt -- kurz im Schalter, lang ueber dem
            # Bild; ``traeger``, ob es das eines Trägers ist, ``verfahren``,
            # in welchen Verfahren es das gibt.
            "diagrammgroessen": [{"wert": wert, "beschriftung": _DECKENGROESSEN[wert][0],
                                  "titel": _DECKENGROESSEN[wert][1],
                                  "traeger": wert in BALKENGROESSEN,
                                  "verfahren": deckendaten.verfahren_von(wert)}
                                 for wert in DECKENGROESSEN],
        },
        # Was nur ein Fachwerkmodell braucht (:func:`fachwerkdaten.katalog`).
        "fachwerkmodell": fachwerkdaten.katalog(),
        # Was nur eine Wand aus Mauerwerk braucht (:func:`mauerwerkdaten.katalog`).
        "mauerwerk": mauerwerkdaten.katalog(),
        # Was nur eine Böschung braucht (:func:`boeschungsdaten.katalog`).
        "boeschung": boeschungsdaten.katalog(),
        # Wie ein Fundament der Setzung folgt -- und wo darum gerechnet wird --,
        # und ob es ein Rechteck ist oder ein Streifen.
        "setzung": {"steifigkeiten": stellungen(Steifigkeit, bild="setzung"),
                    "formen": stellungen(Fundamentform, bild="form")},
        # Ein Fundament im Grundbruch: Rechteck oder Streifen -- je Form die
        # Einheiten der Zahlen einer Kombination, am Streifen je Meter --, wie
        # der Boden drainiert bricht und was das Buch dazu rät, wo er
        # allgemein bricht.
        "grundbruch": {
            "formen": stellungen(Fundamentform, bild="form", einheiten=einheiten_der_kombination),
            "abscheren": stellungen((Abscheren.ALLGEMEIN, Abscheren.OERTLICH)),
            "hinweis_abscheren": HINWEIS_ABSCHEREN,
        },
        # Die Wahlen eines Einzel- oder Streifenfundaments -- je ein Schalter,
        # die Form und ihre Seiten mit Bild --, und wofuer eine Kombination gilt.
        "fundament": {
            "formen": stellungen(Form, bild="fundament"),
            "seiten": stellungen(Seiten, bild="fuseiten"),
            "plattenseiten": stellungen(Plattenseiten, bild="plattenseiten"),
            "stuetzenformen": stellungen(FundamentStuetze, bild="stuetzenform"),
            "richtungen": stellungen(Richtung),
            "untergruende": stellungen(Untergrund),
            "expositionsklassen": stellungen(Expositionsklasse),
            "endausbildungen": stellungen(Endausbildung, bild="endausbildung"),
            "kombinationsarten": stellungen(Kombinationsart),
        },
        # Die Wahlen einer Wand im Erddruck -- je ein Schalter, das Wort auf
        # dem Knopf, darüber, was es heisst --, die Art mit ihrem Bild: wie weit
        # die Wand nachgibt, und ob mit ihr eine Zugzone zählt, nur mit dem
        # aktiven Erddruck.
        "erddruck": {
            "arten": stellungen(Erddruckart, bild="erddruckart", zugzone=lambda a: a.mit_aktivem),
            "wandreibungen": stellungen(Wandreibung),
            "zugzonen": stellungen(Zugzone),
            "grundwasser": stellungen(Grundwasser),
            # Die Hilfe je Kapitel, mit den Zahlen, mit denen der Kern rechnet.
            "hilfe": ERDDRUCKHILFE,
        },
        # Wie ein Boden trägt -- der Schalter, den Pfahl, Grundbruch und Böschung
        # teilen -- und je Stellung die Felder, mit denen er so trägt.
        "verhalten": stellungen(Verhalten, werte=lambda w: list(w.festigkeiten)),
        # Die Wahlen eines Pfahls -- je ein Schalter, das Wort auf dem Knopf,
        # die Erklärung darüber --, bei der Grundlage dazu, ob R_a,k aus einem
        # Versuch kommt. Den Grenzwert von eta_a sagt sein Feld (``vorgaben``).
        "pfahl": {
            **{name: stellungen(wahl)
               for name, wahl in (("arten", Pfahlart), ("spitzen", Spitze),
                                  ("abscheren", Abscheren), ("mantel", Mantel),
                                  ("umrechnungen", Umrechnung))},
            "tragglieder": stellungen(Tragglied, bild="tragglied"),
            "koepfe": stellungen(Kopf, bild="kopf"),
            "grundlagen": stellungen(Grundlage, versuch=lambda g: g.aus_versuch),
            # Die Hilfe je Kapitel, mit den Zahlen, mit denen der Kern rechnet.
            "hilfe": PFAHLHILFE,
        },
        # Die Wahlen eines Gebaeudes im Erdbeben -- je ein Schalter, das Wort
        # auf dem Knopf, darueber, was es heisst und gibt --, dazu je
        # Regelmaessigkeit ihre Kriterien in eigenen Worten.
        "erdbeben": {
            "zonen": stellungen(Erdbebenzone),
            "baugrund": stellungen(Baugrundklasse),
            "bauwerksklassen": stellungen(
                Bauwerksklasse, titel=lambda b: T("{erklaerung} – γ_f = {gamma_f:.1f}",
                                                  erklaerung=b.erklaerung, gamma_f=b.gamma_f)),
            "schwingzeiten": stellungen(Schwingzeit),
            "regelmaessigkeit": [r.als_dict() for r in ersatzkraft.REGELMAESSIG],
        },
        # Die Wahlmoeglichkeiten der Querschnittsanalyse, mit Beschriftung.
        "querschnittsanalyse": {
            # Je Liste der Zeichnung, womit die Kennungen ihrer Elemente beginnen.
            "vorsilben": dict(QA_VORSILBEN),
            "linienarten": stellungen(Linienart, bild="linie"),
            # Wie die Flaeche einer verschmierten Linie angegeben ist.
            "verschmierungen": [{"wert": wert, "beschriftung": _VERSCHMIERUNGEN[wert][0],
                                 "titel": _VERSCHMIERUNGEN[wert][1]} for wert in VERSCHMIERT],
            "werkstoffsaetze": _WERKSTOFFSAETZE,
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
        },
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
            "werkstoffsaetze": _WERKSTOFFSAETZE,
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
