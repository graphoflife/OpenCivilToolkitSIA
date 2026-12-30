"""
opencivil/web/analytischdaten.py -- was die Oberflaeche von einem Balkensystem analytisch zeigt.

VERANTWORTUNG:
Aus dem Befund eines analytischen Systems
(:class:`~opencivil.analytisch.werk.AnalytischerBefund`) die Daten fuer die
Oberflaeche, in der Form des Balkensystems mit Zahlen
(:mod:`opencivil.web.balkendaten`), wo sie dieselbe sein kann:

* mit jeder Rechnung eine knappe Uebersicht (:func:`uebersicht`): die
  Meldungen, die Knoten ohne Drehsteifigkeit, womit gezeichnet wird, welche
  Verhaeltnisse «Vereinfachen» zeigt, und je Fall je Stab die Extremwerte --
  Formel und Stelle -- und die Lagerkraefte als Formeln;
* auf Anfrage die Bilder eines Falls (:func:`verlauf`): je Stab seine Lage,
  Proben fuer die Form, die Marken mit Formel und Stelle und je Stueck die
  Formeln fuer das Darueberfahren; je Knoten seine Verschiebung, je Lager
  seine Kraefte, und womit die Form des Falls gezeichnet ist;
* je Linie ihre Achsen und ihre Laenge (:func:`linien`), auch ohne Rechnung;
* der Katalog der Art (:func:`katalog`).

FORMEL UND FORM:
Was dasteht, ist eine Formel -- im Bild als Klartext, «qL²/8», in der
Zusammenfassung als LaTeX (:mod:`opencivil.analytisch.darstellung`). Die
Form eines Bildes braucht trotzdem Zahlen: gezeichnet wird mit L = 1,
EI = 1, q = 1 und den Verhaeltnissen unter «Vereinfachen»
(:func:`~opencivil.analytisch.rechnung.zahlwert`); wo sie offen sind, sagt
``form`` unter dem Bild, womit gezeichnet ist. Eine Stelle ist ein
Vielfaches von L ab dem Anfang des Stabs, «L/2». Gerechnet wird hier
nichts, was in eine Rechnung eingeht: die Zahlen dienen dem Auge.
"""

from __future__ import annotations

import math
from typing import Any, Dict, FrozenSet, List, Optional, Sequence, Tuple

from opencivil.algebra import Quotient, ZuFein, wurzel
from opencivil.algebra.text import Unlesbar, bruch
from opencivil.analytisch import darstellung as ds
from opencivil.analytisch.extremwerte import GROESSEN, UEBERALL, Extreme, Extremwert, Stelle
from opencivil.analytisch.modell import Lastbezug, Steifigkeitsbezug, Vereinfachung
from opencivil.analytisch.rechnung import Ergebnis, Fall, zahlwert
from opencivil.analytisch.verlauf import Intervall, faser
from opencivil.analytisch.werk import AnalytischerBefund
from opencivil.core.einheiten import groesstes
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import stellungen
from opencivil.projekt.balkensystem import Knotenlastart
from opencivil.projekt.balkensystem_analytisch import BalkensystemAnalytischEintrag, VORGABE_ZWANG
from opencivil.stabwerk.modell import Lastart
from opencivil.stabwerk.system import UNBESTIMMT
from opencivil.web.balkendaten import PROBEN_JE_STAB
from opencivil.web.systemkatalog import DIAGRAMME, Lastnamen, netzkatalog

#: So lang darf eine Formel im Bild sein -- laenger, und sie steht als «⋯»
#: da; ganz steht sie in der Herleitung.
LAENGSTE_FORMEL = 120

#: So lang in der Zusammenfassung, als LaTeX -- wie in der Herleitung.
LAENGSTE_LATEX = 2000

#: Je Groesse eines Verlaufs ihre Art: kraft, moment, verschiebung, verdrehung.
_ART = {feld: art for feld, art, _ in GROESSEN}

#: Je Groesse ihr Zeichen im Klartext, wie es vor einem Wert steht.
_ZEICHEN = {"N": "N", "V": "V", "M": "M", "ux": "u_x", "uz": "u_z", "phi": "φ"}

#: Die Verschiebung eines Knotens: Zeichen und Art je Wert.
_KNOTENWERTE = (("u_x", "verschiebung"), ("u_z", "verschiebung"), ("φ", "verdrehung"))

#: Die Lagerkraefte eines Knotens: Zeichen, Art, Achse und ob ein Moment.
_LAGERKRAEFTE = (("R_x", "kraft", "x", False), ("R_z", "kraft", "z", False),
                 ("M", "moment", None, True))

#: Wie die Lasten heissen (:class:`~opencivil.web.systemkatalog.Lastnamen`):
#: das Zeichen, dessen Vielfaches sie sind -- eine Verschiebung eines Lagers
#: ein Vielfaches von L, eine Verdrehung in rad.
LASTNAMEN = Lastnamen(
    stablast={Lastart.LINIENLAST: "q", Lastart.EINZELLAST: "F", Lastart.MOMENT: "M"}.get,
    knotenlast={Knotenlastart.KRAFT: "F", Knotenlastart.MOMENT: "M",
                Knotenlastart.VERSCHIEBUNG: "L", Knotenlastart.VERDREHUNG: "rad"}.get,
    vorgabe=lambda a: VORGABE_ZWANG if a.zwang else None)

#: Die Diagramme -- wie im Balkensystem, dazu die Verschiebungen in x und
#: z, jede zu ihrer Seite des Stabs (:func:`_quer`).
_DIAGRAMME = {**DIAGRAMME,
              "ux": ("u_x", T("Verschiebung u_x"), "ux", "ux"),
              "uz": ("u_z", T("Verschiebung u_z"), "uz", "uz")}


def _kurz(text: str, laengste: int = LAENGSTE_FORMEL) -> str:
    return text if len(text) <= laengste else "⋯"


class _Schrift:
    """Die Formeln eines Systems: Klartext fuers Bild, LaTeX fuer die Zusammenfassung, Zahlen fuers Auge."""

    def __init__(self, v: Vereinfachung) -> None:
        self.v = v
        self.werte = {"L": 1.0, "EI": 1.0, "EA": float(v.ea), "k": float(v.k),
                      "k_φ": float(v.k_phi), "q": 1.0, "F": float(v.f), "M": float(v.m)}

    def text(self, wert: Quotient, art: str) -> str:
        return _kurz(ds.formel(wert, art, self.v, ds.KLARTEXT))

    def latex(self, wert: Quotient, art: str) -> str:
        return _kurz(ds.formel(wert, art, self.v), LAENGSTE_LATEX)

    def zahl(self, wert: Quotient, art: str) -> float:
        return zahlwert(wert, art, self.werte)

    def extremzahl(self, w: Extremwert, art: str) -> float:
        return self.zahl(w.wert, art) if w.genau else w.faktor * self.zahl(w.form, art)


# ===========================================================================
# Die Uebersicht
# ===========================================================================


def uebersicht(befund: Optional[AnalytischerBefund]) -> Dict[str, Any]:
    """
    Was die Oberflaeche nach jeder Rechnung von einem System weiss -- ohne
    die Bilder. Ohne Befund lief es nicht.
    """
    if befund is None:
        return {"gerechnet": False}
    e = befund.ergebnis
    schrift = _Schrift(befund.system.vereinfachung)
    return {
        "gerechnet": True,
        "gueltig": e.gueltig,
        "meldungen": [m.als_dict() for m in e.meldungen],
        "unbestimmt": e.unbestimmt(),
        "unbestimmt_text": UNBESTIMMT,
        "beweglich": list(e.beweglich),
        "unbekannte": len(e.unbekannte),
        "form": _form(befund, e.faelle) if e.gueltig else None,
        # Was «Vereinfachen» zeigt: die Verhaeltnisse, die vorkommen, und
        # die Gleichungen, mit denen gerechnet oder gezeichnet wird.
        "verhaeltnisse": ds.verhaeltnisse(befund.system),
        "gleichungen": ds.bezuege_im_system(befund.system, ds.KLARTEXT, fuer_die_zeichnung=True),
        "faelle": [_fall(befund, schrift, f.name) for f in e.faelle] if e.gueltig else [],
    }


def _form(befund: AnalytischerBefund, faelle: Sequence[Fall]) -> Optional[str]:
    """
    Womit die Bilder der Faelle ``faelle`` gezeichnet sind, wo die Formeln es
    offen lassen: «Form mit EA = 1000EI/L², F = qL» -- nur, was in ihren
    Ergebnissen vorkommt, und nichts, wo alles feststeht.
    """
    system = befund.system
    veraenderliche = frozenset().union(*(_veraenderliche(f) for f in faelle))
    fest = ds.bezuege_im_system(system, ds.KLARTEXT)
    offen = [g for g in ds.bezuege_im_system(system, ds.KLARTEXT, fuer_die_zeichnung=True,
                                             veraenderliche=veraenderliche)
             if g not in fest]
    return T("Form mit {bezuege}", bezuege=verbunden(offen, ", ")) if offen else None


def _veraenderliche(fall: Fall) -> FrozenSet[str]:
    """Welche Zeichen und Verhaeltnisse in den Ergebnissen eines Falls stehen -- Verlaeufe, Knoten, Lager."""
    werte = [w for je in (*fall.verschiebungen.values(), *fall.lagerkraefte.values())
             for w in je if w is not None]
    werte += [c for intervalle in fall.verlaeufe.values() for i in intervalle
              for feld, _, _ in GROESSEN for c in getattr(i, feld).k]
    return frozenset().union(*(w.variablen for w in werte))


def _fall(befund: AnalytischerBefund, schrift: _Schrift, name: str) -> Dict[str, Any]:
    """Je Stab und Groesse die Extremwerte als LaTeX, und die Lagerkraefte."""
    fall = befund.ergebnis.fall(name)
    return {
        "name": name,
        "kombination": fall.kombination,
        "staebe": {stab: {feld: _extreme(x, _ART[feld], schrift) for feld, x in je.items()}
                   for stab, je in befund.extreme(name).items()},
        "lagerkraefte": [{"knoten": knoten, **{zeichen: schrift.latex(w, art) for (zeichen, art, _, _), w
                                                in zip(_LAGERKRAEFTE, werte)}}
                         for knoten, werte in fall.lagerkraefte.items()],
    }


def _extreme(x: Extreme, art: str, schrift: _Schrift) -> Dict[str, Any]:
    """Die Extremwerte einer Groesse auf einem Stab -- oder dass sie null ist oder die Stelle offen."""
    if x.null:
        return {"null": True}
    if x.unklar:
        return {"unklar": True}
    return {"werte": [{"art": w.art, "heisst": w.heisst,
                       "wert": _kurz(ds.extremwert(w, art, schrift.v), LAENGSTE_LATEX),
                       "stellen": [ds.stelle(s) for s in w.stellen]}
                      for w in x.werte]}


def faelle(befund: Optional[AnalytischerBefund]) -> List[str]:
    """Die Namen der gerechneten Faelle, Lastfaelle zuerst -- keine, wenn das System nicht rechnet."""
    if befund is None or not befund.ergebnis.gueltig:
        return []
    return [f.name for f in befund.ergebnis.faelle]


# ===========================================================================
# Die Bilder eines Falls
# ===========================================================================


def verlauf(befund: AnalytischerBefund, name: str) -> Dict[str, Any]:
    """
    Die Bilder eines Falls: je Stab Lage, Proben, Marken und Formeln, je
    Knoten seine Verschiebung, je Lager seine Kraefte, und die groesste
    Verschiebung im Bild -- alles in Vielfachen von L, die Zahlen nur fuers
    Auge (FORMEL UND FORM).
    """
    e = befund.ergebnis
    schrift = _Schrift(befund.system.vereinfachung)
    fall = e.fall(name)
    extreme = befund.extreme(name)
    staebe = {stab: _stab(e, stab, intervalle, extreme[stab], schrift)
              for stab, intervalle in fall.verlaeufe.items()}
    groesste = max((math.hypot(*p["u"]) for s in staebe.values() for p in s["proben"]), default=0.0)
    return {"fall": name, "kombination": fall.kombination, "staebe": staebe,
            "knoten": _knoten(e, fall.verschiebungen, schrift),
            "lager": _lager(fall.lagerkraefte, schrift),
            "groesste_verschiebung": groesste, "unbestimmt_text": UNBESTIMMT,
            "form": _form(befund, [fall])}


def _stab(e: Ergebnis, stab: str, intervalle: Sequence[Intervall], extreme: Dict[str, Extreme],
          schrift: _Schrift) -> Dict[str, Any]:
    teile = [t for t in e.teilstaebe if t.stab.name == stab]
    erstes = min(teile, key=lambda t: t.t0)
    c, s = float(erstes.c), float(erstes.s)
    laenge = intervalle[-1].x1
    stellen = sorted({st.naeherung for x in extreme.values() for w in x.werte for st in w.stellen})
    return {
        "L": float(laenge),
        "anfang": [float(erstes.a.x), float(erstes.a.z)],
        "achsen": {"x": [c, s], "z": list(faser(c, s)), "ux": list(_quer(c, s, 0)), "uz": list(_quer(c, s, 1))},
        "proben": _proben(intervalle, stellen, schrift),
        "marken": {feld: _marken(intervalle, x, feld, schrift) for feld, x in extreme.items()},
        # Wo die Stelle eines Extremwerts davon abhaengt, wie die Zeichen zueinander stehen.
        "unklar": [feld for feld, x in extreme.items() if x.unklar],
        "verschiebung": _verschiebungsmarke(extreme, schrift),
        "stuecke": [{"von": float(i.x0), "bis": float(i.x1),
                     "von_text": ds.laenge(i.x0, ds.KLARTEXT), "bis_text": ds.laenge(i.x1, ds.KLARTEXT),
                     "formeln": {feld: _kurz(ds.verlauf(getattr(i, feld), art, schrift.v, ds.KLARTEXT))
                                 for feld, art, _ in GROESSEN}}
                    for i in intervalle],
    }


def _quer(c: float, s: float, achse: int) -> Tuple[float, float]:
    """
    Wohin ein Verlauf von u_x (``achse`` 0) oder u_z (1) quer zum Stab
    positiv aufgetragen wird: zu der Seite, in die diese Achse des Systems
    zeigt -- eine Durchbiegung nach unten steht so auch unten. Liegt der
    Stab in der Achse, zur gestrichelten Faser wie jeder andere Verlauf.
    """
    n = faser(c, s)
    if abs(n[achse]) < 1e-9:
        return n
    return n if n[achse] > 0 else (-n[0], -n[1])


def _proben(intervalle: Sequence[Intervall], stellen: Sequence[float],
            schrift: _Schrift) -> List[Dict[str, Any]]:
    """
    Die Werte laengs des Stabs fuer die Form: je Stueck beide Enden -- an
    einem Sprung beide Seiten --, dazwischen gleichmaessig und an jedem
    Extremwert, damit die Kurve durch seinen Punkt geht.
    """
    laenge = float(intervalle[-1].x1)
    heraus = []
    for i in intervalle:
        x0, x1 = float(i.x0), float(i.x1)
        n = max(2, math.ceil(PROBEN_JE_STAB * (x1 - x0) / laenge))
        xs = sorted({x0 + (x1 - x0) * j / n for j in range(n + 1)}
                    | {x for x in stellen if x0 < x < x1})
        polynome = {feld: _als_zahlen(getattr(i, feld), art, schrift) for feld, art, _ in GROESSEN}
        for x in xs:
            werte = {feld: _horner(k, x) for feld, k in polynome.items()}
            heraus.append({"x": x, **werte, "u": [werte["ux"], werte["uz"]]})
    return heraus


def _als_zahlen(p: Any, art: str, schrift: _Schrift) -> List[float]:
    """Die Koeffizienten eines Verlaufs als Zahlen fuers Auge -- mit L = 1 gilt jede Potenz von x gleich."""
    return [schrift.zahl(c, art) for c in p.k]


def _horner(k: Sequence[float], x: float) -> float:
    summe = 0.0
    for c in reversed(k):
        summe = summe * x + c
    return summe


def _marken(intervalle: Sequence[Intervall], x: Extreme, feld: str,
            schrift: _Schrift) -> List[Dict[str, Any]]:
    """
    Was an einem Verlauf angeschrieben ist: die Werte an den Enden, wo sie
    nicht null sind, und die Extremwerte dazwischen mit ihrer Stelle -- an
    einer Stelle, die nur genaehert ist, mit «≈». Wo die Stelle offen ist
    (``unklar``), nur die Enden.
    """
    if x.null:
        return []
    art = _ART[feld]
    laenge = intervalle[-1].x1
    spitzen: List[Tuple[Stelle, Extremwert]] = [
        (st, w) for w in x.werte if w.art != UEBERALL for st in w.stellen]

    def am_ende(st: Stelle, ende: Any) -> bool:
        return st.x == ende if st.genau else abs(st.naeherung - float(ende)) <= 1e-9

    marken = []
    for ende, i in ((0, intervalle[0]), (laenge, intervalle[-1])):
        wert = getattr(i, feld)(ende)
        if wert:
            marken.append({"x": float(ende), "v": schrift.zahl(wert, art), "text": schrift.text(wert, art),
                           "punkt": any(am_ende(st, ende) for st, _ in spitzen)})
    gezeigt: List[float] = []
    for st, w in spitzen:
        if any(am_ende(st, ende) for ende in (0, laenge)):
            continue
        if any(abs(st.naeherung - g) <= 1e-9 for g in gezeigt):
            continue
        gezeigt.append(st.naeherung)
        marken.append({"x": st.naeherung, "v": schrift.extremzahl(w, art),
                       "text": _kurz(ds.extremwert(w, art, schrift.v, ds.KLARTEXT)),
                       "stelle": ds.stelle(st, ds.KLARTEXT), "punkt": True})
    return marken


def _verschiebungsmarke(extreme: Dict[str, Extreme], schrift: _Schrift) -> Optional[Dict[str, Any]]:
    """
    Was am verschobenen Stab steht: von den Extremwerten von u_x und u_z der,
    der im Bild am weitesten ausschlaegt, mit Zeichen und Stelle -- keiner,
    wo beide Stellen offen sind.
    """
    kandidaten = [(feld, st, w) for feld in ("ux", "uz") for w in extreme[feld].werte
                  if w.art != UEBERALL for st in w.stellen]
    if not kandidaten:
        return None
    feld, st, w = groesstes(kandidaten, lambda k: abs(schrift.extremzahl(k[2], _ART[k[0]])))
    return {"x": st.naeherung, "v": schrift.extremzahl(w, _ART[feld]),
            "text": _kurz(ds.gleichung(_ZEICHEN[feld], w, _ART[feld], schrift.v, ds.KLARTEXT)),
            "stelle": ds.stelle(st, ds.KLARTEXT)}


def _knoten(e: Ergebnis, verschiebungen: Dict[str, Tuple[Quotient, Quotient, Optional[Quotient]]],
            schrift: _Schrift) -> Dict[str, Dict[str, Any]]:
    """Je Knoten seine Lage, seine Verschiebung fuers Auge und als Formeln -- und ob seine Drehung offen ist."""
    heraus = {}
    for name, ort in e.orte.items():
        werte = verschiebungen[name]
        heraus[name] = {
            "lage": [float(ort.x), float(ort.z)],
            "u": [schrift.zahl(w, art) for w, (_, art) in zip(werte[:2], _KNOTENWERTE)],
            "texte": [f"{zeichen} = {schrift.text(w, art)}"
                      for w, (zeichen, art) in zip(werte, _KNOTENWERTE) if w is not None],
            "unbestimmt": werte[2] is None,
        }
    return heraus


def _lager(lagerkraefte: Dict[str, Tuple[Quotient, Quotient, Quotient]],
           schrift: _Schrift) -> List[Dict[str, Any]]:
    """
    Je Lager seine Kraefte fuers Bild: ein Pfeil zeigt, wohin die Kraft im
    Bild wirkt -- daneben ihr Betrag als Formel, mit umgekehrtem Zeichen,
    wo der Pfeil umkehrt. Was genau null ist, fehlt.
    """
    heraus = []
    for knoten, werte in lagerkraefte.items():
        kraefte = []
        for (zeichen, art, achse, moment), w in zip(_LAGERKRAEFTE, werte):
            if not w:
                continue
            zahl = schrift.zahl(w, art)
            kraefte.append({"zeichen": zeichen, "achse": achse, "moment": moment,
                            "v": zahl, "text": schrift.text(-w if zahl < 0 and not moment else w, art)})
        heraus.append({"knoten": knoten, "kraefte": kraefte})
    return heraus


# ===========================================================================
# Ohne Rechnung: die Linien
# ===========================================================================


def linien(eintrag: BalkensystemAnalytischEintrag) -> Dict[str, Dict[str, Any]]:
    """
    Je Linie ihre Achsen -- x laengs, z zur gestrichelten Faser
    (:func:`~opencivil.analytisch.verlauf.faser`) -- und ihre Laenge als
    Vielfaches von L, «√2·L»: fuer die Faser, die Lasten quer und das
    Fenster der Linie, auch wenn das System nicht rechnet. Eine Linie, deren
    Knoten fehlen, nicht zu lesen sind oder zusammenfallen, hat keine.
    """
    lagen = {}
    for k in eintrag.knoten:
        try:
            lagen[k.kennung] = (bruch(k.x), bruch(k.z))
        except Unlesbar:
            continue
    heraus = {}
    for l in eintrag.linien:
        a, b = lagen.get(l.von), lagen.get(l.bis)
        if a is None or b is None or a == b:
            continue
        dx, dz = b[0] - a[0], b[1] - a[1]
        try:
            laenge = wurzel(dx * dx + dz * dz)
            text = ds.laenge(laenge, ds.KLARTEXT)
        except ZuFein:
            # Die Rechnung meldet es am Stab; gezeichnet wird er trotzdem.
            laenge = math.hypot(dx, dz)
            text = ds.KLARTEXT.ungefaehr(ds.kommazahl(laenge), "L")
        c, s = float(dx) / float(laenge), float(dz) / float(laenge)
        heraus[l.kennung] = {"achsen": {"x": [c, s], "z": list(faser(c, s))}, "laenge": text}
    return heraus


# ===========================================================================
# Der Katalog
# ===========================================================================


def katalog() -> Dict[str, Any]:
    """
    Der Katalog des Balkensystems analytisch -- dieselben Schluessel wie der
    eines Balkensystems mit Zahlen, wo es sie braucht (:func:`netzkatalog`):
    ohne Querschnitte und Materialien, die Lasten als Vielfache ihres
    Zeichens. ``genau`` sagt der Seite, dass jede Zahl ein Bruch ist
    (:func:`~opencivil.algebra.text.gekuerzt`); ``ergebnisse``, wie die
    Ergebnisse heissen und wohin eine Lagerkraft zeigt.
    """
    netz = netzkatalog(BalkensystemAnalytischEintrag, LASTNAMEN, False, _ergebnisse(), _DIAGRAMME)
    return {
        **netz,
        "genau": True,
        # Je Richtung eines Lagers das Zeichen ihrer Feder: k fuer x und z, k_φ fuer φ.
        "lagerfelder": [{**f, "feder": "k_φ" if f["feld"] == "phi" else "k"} for f in netz["lagerfelder"]],
        # Was «Vereinfachen» waehlen laesst: worin Steifigkeiten und Lasten stehen.
        "steifigkeit_in": stellungen(Steifigkeitsbezug),
        "lasten_in": stellungen(Lastbezug),
    }


def _ergebnisse() -> Dict[str, Any]:
    """Wie die Ergebnisse heissen -- ohne Einheiten: die stehen in den Formeln."""
    return {
        "achsen": ["x", "z"],
        "groessen": {feld: {"zeichen": _ZEICHEN[feld]} for feld, _, _ in GROESSEN},
        "drehungen": ["φ"],
        "lagerkraefte": [{"zeichen": zeichen, "achse": achse, "moment": moment}
                         for zeichen, _, achse, moment in _LAGERKRAEFTE],
    }
