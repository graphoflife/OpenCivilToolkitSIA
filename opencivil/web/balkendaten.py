"""
opencivil/web/balkendaten.py -- was die Oberflaeche von einem Balkensystem zeigt.

VERANTWORTUNG:
Aus dem Befund eines gerechneten Systems, eben oder im Raum
(:class:`~opencivil.stabwerk.rechnung.Systembefund`), die Daten fuer die
Oberflaeche, in den Einheiten der Anzeige -- kN, kNm, mm, mrad, Stellen in m:

* mit jeder Rechnung eine knappe Uebersicht (:func:`uebersicht`): die
  Meldungen mit den Elementen, die sie betreffen, die Knoten ohne
  Drehsteifigkeit, und je Fall die Extremwerte je Stab, die Grenzwerte
  ueber alle (:func:`~opencivil.stabwerk.verlauf.grenzwerte`) und die
  Lagerkraefte;
* auf Anfrage die Verlaeufe eines Falls fuer die Bilder (:func:`verlauf`):
  je Stab seine Lage und Proben der Schnittgroessen und der Verschiebung,
  je Knoten seine Verschiebung und Drehung -- oder dass seine Drehung nicht
  bestimmbar ist --, und die groesste Verschiebung;
* ebenso die Umhuellende mehrerer Kombinationen (:func:`umhuellung`): je
  Stab die kleinste und die groesste Linie, je Wert mit der Kombination, aus
  der er kommt (:mod:`~opencivil.stabwerk.umhuellende`);
* je Querschnitt sein Umriss fuer das Bildchen in seiner Zeile
  (:func:`umrisse`);
* je Linie ihre Achsen, eben und im Raum (:func:`stabachsen`), fuer die
  gestrichelte Faser, die Zugseite und die Lasten in den Richtungen des
  Stabs -- die Oberflaeche legt sie nicht selbst.

EBEN UND IM RAUM IN EINER FORM:
Was sich unterscheidet -- die Achsen, die Groessen, die Lagerkraefte --,
steht je einmal in einer :class:`Darstellung` (:data:`EBEN`, :data:`RAUM`);
welche gilt, sagt die Art der Rechnung. Eine Lage oder Verschiebung ist eine
Liste mit einer Zahl je Achse des Systems -- ``[x, z]`` in der Ebene,
``[x, y, z]`` im Raum --, die Drehung eines Knotens eine Liste mit einer Zahl
je Drehachse. Ein Stab hat seine Achsen im System: ``x`` laengs, ``z`` zur
gestrichelten Faser, im Raum dazu ``y`` (:mod:`opencivil.stabwerk.raumstab`) --
dorthin traegt ein Bild einen positiven Wert auf. In der Ebene steht ``y``
jedes Stabs senkrecht auf ihr, wie ``y`` des Systems: ein Stab zeigt dort
die Achsen, die heissen wie die des Systems.

Die Verlaeufe sind gross; mit jeder Rechnung mitgeliefert, machten sie jede
Eingabe langsamer, auch wenn niemand die Bilder ansieht -- dasselbe wie bei
den Diagrammen der Querschnittsanalyse. Gerechnet wird hier nichts, nur
umgerechnet und in Listen gelegt.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.einheiten import KN, KNM, KN_PRO_M, MM, MRAD
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.stabwerk import art, umhuellende
from opencivil.stabwerk.rechnung import Stabwerksrechnung, Systembefund
from opencivil.stabwerk.system import SUMMEN, UNBESTIMMT, Fall
from opencivil.stabwerk.felder import Feldwert, feldwerte
from opencivil.stabwerk.raum import TOLERANZ, Vektor
from opencivil.stabwerk.umhuellende import Huellextrem, Huellwert, Umfang
from opencivil.stabwerk.verlauf import Grenzwert, grenzwerte, massgebender
from opencivil.web.anzeige import Anzeigegroesse, groessen_als_dict, zahl

#: Wie viele Stuecke ein Stab im Bild mindestens hat -- dazu jede Grenze und jeder Extremwert.
PROBEN_JE_STAB = 24


@dataclass(frozen=True)
class Darstellung:
    """Was eben und im Raum verschieden ist -- die Form der Daten bleibt dieselbe."""

    achsen: Tuple[str, ...]
    """Die Achsen des Systems, in der Folge der Koordinaten."""

    drehachsen: Tuple[Optional[str], ...]
    """
    Um welche Achse sich ein Knoten dreht, in der Folge des Rechenkerns --
    in der Ebene um keine, die einen Namen hat: die Drehung liegt in ihr.
    """

    groessen: Dict[str, Anzeigegroesse]
    """
    Was die Proben eines Stabs je Stelle tragen, ausser ``x`` und der
    Verschiebung -- und wovon die Uebersicht je Stab und Fall den kleinsten
    und den groessten Wert hat.
    """

    schnittgroessen: Tuple[str, ...]
    """Welche der ``groessen`` Schnittgroessen sind -- die Zusammenfassung zeigt sie."""

    durchbiegungen: Tuple[Tuple[str, str], ...]
    """Die Durchbiegungen, je mit der Achse des Stabs, in die sie positiv zeigt."""

    felder: Mapping[str, str] = field(default_factory=dict)
    """
    Je Groesse ihr Feld im Verlauf, wo es anders heisst
    (:attr:`~opencivil.stabwerk.art.Art.felder`).
    """

    def feld(self, groesse: str) -> str:
        return self.felder.get(groesse, groesse)

    def lage(self, v: Any) -> Dict[str, Any]:
        """Anfang und Achsen eines Stabs im System, aus seinem Verlauf -- in den Achsen der Darstellung."""
        return {"anfang": [v.anfang["xyz".index(a)] for a in self.achsen],
                "achsen": self.stabachsen(v.achsen)}

    def stabachsen(self, achsen: Tuple[Vektor, Vektor, Vektor]) -> Dict[str, List[float]]:
        """
        Die Achsen ``(x, y, z)`` eines Stabs im System, die die Darstellung
        zeigt, in ihren Koordinaten -- in der Ebene x und z (siehe Dateikopf).
        """
        i = ["xyz".index(a) for a in self.achsen]
        return {a: [achsen["xyz".index(a)][k] for k in i] for a in self.achsen}

    @property
    def drehungen(self) -> Tuple[str, ...]:
        """Wie die Drehungen eines Knotens heissen: ``φ``, im Raum ``φ_x``, ``φ_y``, ``φ_z``."""
        return tuple("φ" if a is None else f"φ_{a}" for a in self.drehachsen)

    def _lagerwerte(self):
        """
        Je Wert einer Lagerkraft, in der Folge des Rechenkerns, seine
        Groesse, seine Achse und ob er ein Moment ist: erst je Achse eine
        Kraft, dann je Drehachse ein Moment.
        """
        for a in self.achsen:
            yield Anzeigegroesse(f"R_{a}", KN), a, False
        for a in self.drehachsen:
            yield Anzeigegroesse("M" if a is None else f"M_{a}", KNM), a, True

    @property
    def lagerkraefte(self) -> Tuple[Anzeigegroesse, ...]:
        """Die Werte einer Lagerkraft, in der Folge des Rechenkerns."""
        return tuple(g for g, _, _ in self._lagerwerte())

    def als_dict(self) -> Dict[str, Any]:
        """Fuer den Katalog: Namen, Zeichen, Einheiten und Stellen."""
        return {"achsen": list(self.achsen),
                "groessen": groessen_als_dict(self.groessen),
                "schnittgroessen": list(self.schnittgroessen),
                "durchbiegungen": [{"feld": feld, "achse": achse}
                                   for feld, achse in self.durchbiegungen],
                "drehungen": list(self.drehungen),
                # Je Wert dazu, wohin er im Bild zeigt: eine Kraft entlang
                # ihrer Achse, ein Moment um seine -- in der Ebene ohne.
                "lagerkraefte": [{**g.als_dict(), "achse": achse, "moment": moment}
                                 for g, achse, moment in self._lagerwerte()]}


#: Das 2D-Balkensystem.
EBEN = Darstellung(
    achsen=("x", "z"),
    drehachsen=(None,),
    groessen={"N": Anzeigegroesse("N", KN), "V": Anzeigegroesse("V", KN),
              "M": Anzeigegroesse("M", KNM), "w": Anzeigegroesse("w", MM, stellen=2),
              "phi": Anzeigegroesse("φ", MRAD, r"\varphi", 2)},
    schnittgroessen=art.EBENE.schnittgroessen,
    durchbiegungen=(("w", "z"),),
    felder=art.EBENE.felder,
)

#: Das 3D-Balkensystem.
RAUM = Darstellung(
    achsen=("x", "y", "z"),
    drehachsen=("x", "y", "z"),
    groessen={**{g: Anzeigegroesse(g, KN) for g in ("N", "V_y", "V_z")},
              **{g: Anzeigegroesse(g, KNM) for g in ("T", "M_y", "M_z")},
              **{g: Anzeigegroesse(g, MM, stellen=2) for g in ("f_y", "f_z")}},
    schnittgroessen=art.RAUM.schnittgroessen,
    durchbiegungen=(("f_y", "y"), ("f_z", "z")),
)

#: Welche Darstellung zu welcher Art der Rechnung gehoert.
_DARSTELLUNGEN = {art.EBENE: EBEN, art.RAUM: RAUM}


def _darstellung(befund: Systembefund) -> Darstellung:
    return _DARSTELLUNGEN[befund.ergebnis.art]


def uebersicht(befund: Optional[Systembefund]) -> Dict[str, Any]:
    """
    Was die Oberflaeche nach jeder Rechnung von einem System weiss -- ohne
    die Verlaeufe. Ohne Befund lief es nicht, etwa weil ein Baustoff fehlt.
    """
    if befund is None:
        return {"gerechnet": False}
    e = befund.ergebnis
    d = _darstellung(befund)
    # Eine Kombination, die sich selbst bildete, steht nicht fuer sich da --
    # es sind schnell vierzig --, sondern in der Umhuellenden ihrer Art. Ihr
    # eigenes Bild bringt seine Werte mit (:func:`verlauf`).
    gebildet = {k.name for k in befund.gerechnet.kombinationen if k.gebildet}
    return {
        "gerechnet": True,
        "gueltig": e.gueltig,
        "meldungen": [m.als_dict() for m in e.meldungen],
        "unbestimmt": e.unbestimmt(),
        "unbestimmt_text": UNBESTIMMT,
        "summen_text": SUMMEN,
        "beweglich": list(e.beweglich),
        "unbekannte": len(e.unbekannte),
        "faelle": [_fall(befund, d, f) for f in e.faelle if f.name not in gebildet],
        "huellen": _huellen(befund, d) if e.faelle else [],
        # Das Eigengewicht je Stab in kN/m -- das Zeichenfenster zeigt es im
        # Lastfall, der es bekommt; gewaehlt und geloescht wird es nicht.
        "eigengewicht": {stab: zahl(g, KN_PRO_M) for stab, g in befund.eigengewicht.items()},
    }


def _fall(befund: Systembefund, d: Darstellung, fall: Fall) -> Dict[str, Any]:
    """
    Je Stab und Groesse der kleinste, der groesste und der massgebende Wert
    als ``[x, Wert]``, je Groesse dieselben ueber alle Staebe mit dem Stab --
    und die Lagerkraefte.
    """
    verlaeufe = befund.verlaeufe(fall.name)
    staebe: Dict[str, Dict[str, Any]] = {name: {} for name in verlaeufe}
    felder = _durchbiegungsfelder(d)
    grenzen = {}
    for groesse, anzeige in d.groessen.items():
        extreme = befund.extreme(fall.name, d.feld(groesse))
        for name, e in extreme.items():
            staebe[name][groesse] = {wo: [x, anzeige.zahl(w)] for wo, (x, w) in (
                ("kleinst", e.kleinst), ("groesst", e.groesst), ("massgebend", e.massgebend))}
        g = grenzwerte(extreme)
        grenzen[groesse] = {wo: _grenzwert(w, anzeige) for wo, w in (
            ("kleinst", g.kleinst), ("groesst", g.groesst), ("massgebend", g.massgebend))}
    return {
        "name": fall.name,
        "kombination": fall.kombination,
        "staebe": staebe,
        "grenzen": grenzen,
        # Je Feld die groesste Durchbiegung mit L/w, wie in der Herleitung.
        "felder": [_feld(f, felder) for f in feldwerte(verlaeufe, list(felder))],
        # Dieselben Zeilen wie in der Herleitung -- mit den Summen von
        # Linienlager und Bettung, sonst gingen die Kraefte nicht auf.
        "lagerkraefte": [
            {"wo": k.wo, "knoten": k.knoten, "summe": k.summe,
             **{g.zeichen: g.zahl(w) for g, w in zip(d.lagerkraefte, k.werte)}}
            for k in befund.lagerkraefte(fall)],
    }


def _durchbiegungsfelder(d: Darstellung) -> Dict[str, str]:
    """Je Durchbiegung im Verlauf, wie die Darstellung sie nennt."""
    return {d.feld(g): g for g, _ in d.durchbiegungen}


def _feld(f: Feldwert, groessen: Mapping[str, str]) -> Dict[str, Any]:
    return {"feld": f.feld.name, "kragarm": f.feld.kragarm, "L": f.feld.laenge or None,
            "groesse": groessen[f.groesse], "stab": f.stab, "x": f.x,
            "wert": zahl(f.wert, MM), "verhaeltnis": f.verhaeltnis}


def _grenzwert(w: Grenzwert, anzeige: Anzeigegroesse) -> Dict[str, Any]:
    return {"stab": w.stab, "x": w.x, "wert": anzeige.zahl(w.wert)}


# ===========================================================================
# Die Umhuellende
# ===========================================================================


def _huellen(befund: Systembefund, d: Darstellung) -> List[Dict[str, Any]]:
    """
    Je Grenzzustand mit mehr als einer Kombination -- oder mit einer, die
    sich selbst bildete, denn die steht sonst nirgends --, was
    :func:`_fall` von einem Fall zeigt. Je Feld die strengste Durchbiegung
    nur im Gebrauch.
    """
    felder = _durchbiegungsfelder(d)
    kombinationen = befund.gerechnet.kombinationen
    gebildet = {k.name for k in kombinationen if k.gebildet}
    heraus = []
    for zustand, umfang in umhuellende.JE_ART.items():
        faelle = umhuellende.kombinationen_im(umfang, kombinationen)
        if len(faelle) < 2 and not gebildet.intersection(faelle):
            continue
        grenzen = {}
        for groesse, anzeige in d.groessen.items():
            je_stab = umhuellende.extremwerte_je_stab(befund, faelle, d.feld(groesse))
            grenzen[groesse] = _huellgrenzen(umhuellende.grenzen(je_stab), anzeige)
        heraus.append({
            "umfang": umfang.value, "name": umfang.beschriftung, "anzahl": len(faelle), "grenzen": grenzen,
            "felder": [] if zustand is Grenzzustand.TRAGSICHERHEIT else [
                {**_feld(f, felder), "fall": fall}
                for f, fall in umhuellende.strengste_felder(befund, faelle, list(felder))],
            "lagerkraefte": _huelllager(befund, d, faelle)})
    return heraus


def _huellgrenzen(e: Huellextrem, anzeige: Anzeigegroesse) -> Dict[str, Dict[str, Any]]:
    massgebend, _ = massgebender([(e.kleinst, e.kleinst.wert), (e.groesst, e.groesst.wert)])
    return {wo: {"stab": w.stab, "x": w.x, "wert": anzeige.zahl(w.wert), "fall": w.fall}
            for wo, w in (("kleinst", e.kleinst), ("groesst", e.groesst), ("massgebend", massgebend))}


def _huelllager(befund: Systembefund, d: Darstellung, faelle: Sequence[str]) -> List[Dict[str, Any]]:
    """Je Lager der kleinste, der groesste und der massgebende Wert jeder Lagerkraft, je ``[Wert, Fall]``."""
    heraus = []
    for h in umhuellende.lager(befund, faelle):
        massgebend = [massgebender([(f, w) for w, f in paar])[::-1] for paar in zip(h.kleinst, h.groesst)]
        heraus.append({"wo": h.lager.wo, "knoten": h.lager.knoten, "summe": h.lager.summe, **{
            wo: {g.zeichen: [g.zahl(w), fall] for g, (w, fall) in zip(d.lagerkraefte, werte)}
            for wo, werte in (("kleinst", h.kleinst), ("groesst", h.groesst), ("massgebend", massgebend))}})
    return heraus


def umhuellung(befund: Systembefund, umfang: Umfang, groessen: Sequence[str],
               auswahl: Sequence[str]) -> Dict[str, Any]:
    """
    Das Bild einer Umhuellenden: je Stab und Groesse der Darstellung die
    beiden Linien, je Stelle ``[x, kleinst, Nr., groesst, Nr.]`` -- die Nr.
    in ``faelle``, den Namen ihrer Kombinationen --, die Extremwerte je Stab
    und ueber alle, und die Lagerkraefte. ``auswahl``: die Namen der
    Kombinationen bei der eigenen Wahl. Ohne eine Kombination leer.
    """
    d = _darstellung(befund)
    faelle = umhuellende.kombinationen_im(umfang, befund.gerechnet.kombinationen, auswahl)
    kopf = {"umfang": umfang.value, "name": umfang.beschriftung, "faelle": faelle}
    if not faelle:
        return {**kopf, "staebe": {}, "knoten": {}, "grenzen": {}, "lagerkraefte": []}
    nr = {fall: i for i, fall in enumerate(faelle)}
    staebe = {stab: {"L": v.L, **d.lage(v), "linien": {}} for stab, v in befund.verlaeufe(faelle[0]).items()}
    grenzen = {}
    for groesse in groessen:
        anzeige, feld = d.groessen[groesse], d.feld(groesse)

        def spitze(w: Huellwert) -> List[Any]:
            return [w.x, anzeige.zahl(w.wert), nr[w.fall]]

        je_stab = umhuellende.extremwerte_je_stab(befund, faelle, feld)
        for stab, stellen in umhuellende.linien(befund, faelle, feld, PROBEN_JE_STAB).items():
            staebe[stab]["linien"][groesse] = {
                "stellen": [[s.x, anzeige.zahl(s.kleinst[0]), nr[s.kleinst[1]],
                             anzeige.zahl(s.groesst[0]), nr[s.groesst[1]]] for s in stellen],
                "kleinst": spitze(je_stab[stab].kleinst), "groesst": spitze(je_stab[stab].groesst)}
        grenzen[groesse] = _huellgrenzen(umhuellende.grenzen(je_stab), anzeige)
    return {**kopf, "staebe": staebe, "grenzen": grenzen, "lagerkraefte": _huelllager(befund, d, faelle),
            "summen_text": SUMMEN,
            "knoten": {o.knoten: {"lage": [getattr(o, achse) for achse in d.achsen]}
                       for o in befund.ergebnis.orte.values() if o.knoten}}


# ===========================================================================
# Ein Fall
# ===========================================================================


def verlauf(befund: Systembefund, name: str) -> Dict[str, Any]:
    """
    Die Bilder eines Falls: je Stab die Proben, je Knoten Verschiebung und
    Drehung, und die groesste Verschiebung in mm -- genau, nicht aus den
    Proben (:meth:`~opencivil.stabwerk.verlauf.Stabverlauf.groesste_verschiebung`).
    """
    d = _darstellung(befund)
    fall = befund.ergebnis.fall(name)
    verlaeufe = befund.verlaeufe(name)
    staebe = {}
    for stab, v in verlaeufe.items():
        staebe[stab] = {
            "L": v.L, **d.lage(v),
            "proben": [{"x": w["x"], **{g: a.zahl(w[d.feld(g)]) for g, a in d.groessen.items()},
                        "u": [zahl(w[f"u{achse}"], MM) for achse in d.achsen]}
                       for w in v.proben(PROBEN_JE_STAB)],
        }
    unbestimmt = set(befund.ergebnis.unbestimmt())
    n = len(d.achsen)
    knoten = {}
    for ort in befund.ergebnis.orte.values():
        if not ort.knoten:
            continue
        werte = fall.verschiebungen[ort.name]
        offen = ort.knoten in unbestimmt
        knoten[ort.knoten] = {"lage": [getattr(ort, achse) for achse in d.achsen],
                              "u": [zahl(u, MM) for u in werte[:n]],
                              "phi": None if offen else [zahl(p, MRAD) for p in werte[n:]],
                              "unbestimmt": offen}
    groesste = max(v.groesste_verschiebung()[1] for v in verlaeufe.values())
    return {"fall": name, "kombination": fall.kombination, "staebe": staebe,
            "knoten": knoten, "groesste_verschiebung": zahl(groesste, MM),
            # Was die Uebersicht je Fall hat -- die einer gebildeten Kombination nicht.
            "werte": _fall(befund, d, fall),
            "unbestimmt_text": UNBESTIMMT}


def faelle(befund: Optional[Systembefund]) -> List[str]:
    """Die Namen der gerechneten Faelle, Lastfaelle zuerst."""
    return [f.name for f in befund.ergebnis.faelle] if befund is not None else []


def groessen(befund: Systembefund) -> List[str]:
    """Wovon es Verlaeufe gibt -- wie die Darstellung sie nennt."""
    return list(_darstellung(befund).groessen)


def umrisse(system: Stabwerksrechnung) -> Dict[str, List[List[List[float]]]]:
    """
    Je Querschnitt eines Systems sein Umriss in mm, fuer das Bildchen in
    seiner Zeile (Benutzer, 2026-10-24) -- ihn kennt jeder Querschnitt selbst
    (:meth:`~opencivil.stabwerk.stabquerschnitt.Stabquerschnitt.umriss`).
    Ein Querschnitt, der nicht geht, hat keinen.
    """
    return {q.kennung: [[[round(y, 1), round(z, 1)] for y, z in p]
                        for p in ([] if q.fehler else q.umriss())]
            for q in system.querschnitte}


def biegeachsen(eintrag: Any) -> Dict[str, str]:
    """
    Je Querschnitt eines Systems, dessen Profil sich um eine gewaehlte Achse
    biegt, diese Achse: «y» oder «z»
    (:attr:`~opencivil.projekt.staebe.StabquerschnittBasis.biegeachse`). Nur
    dort zeigt die Oberflaeche den Schalter dafuer und die Achse in seiner
    Zeile -- beim Rundrohr aendert die Wahl nichts (Benutzer, 2026-11-27),
    und im Raum biegt sich jedes Profil um beide.
    """
    return {q.kennung: achse.value for q in eintrag.querschnitte
            if (achse := q.biegeachse) is not None}


def stabachsen(rechnung: Stabwerksrechnung) -> Dict[str, Dict[str, List[float]]]:
    """
    Je Linie eines Systems ihre Achsen, wie der Rechenkern sie legt
    (:attr:`~opencivil.stabwerk.art.Art.achsen`) -- auch ohne Rechnung, auch
    fuer eine Linie ohne Stab, in den Koordinaten der Zeichnung
    (:meth:`Darstellung.stabachsen`). Eine Linie ohne Laenge hat keine.
    """
    systemart = rechnung.ART
    d = _DARSTELLUNGEN[systemart]
    system = systemart.im_raum(rechnung.system)
    knoten = {k.name: k for k in system.knoten}
    heraus = {}
    for s in system.staebe:
        a, b = knoten.get(s.a), knoten.get(s.b)
        if a is None or b is None or math.dist((a.x, a.y, a.z), (b.x, b.y, b.z)) <= TOLERANZ:
            continue
        heraus[s.name] = d.stabachsen(systemart.achsen(a, b, s.drehung)[1])
    return heraus
