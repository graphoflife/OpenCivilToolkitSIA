"""
opencivil/web/erdbebendaten.py -- was die Oberflaeche von einem Gebaeude im Erdbeben zeichnet.

VERANTWORTUNG:
Je Gebaeude die Zahlen der Ansicht, in den Einheiten der Anzeige -- m, kN,
kNm und t: Hoehe, Gewicht und Masse jedes Geschosses, auch solange es noch
nicht rechnet -- man sieht die Massen, sobald man Geschosse eingibt --, je
Richtung die Kraefte F_d,i, die Querkraft unter jedem Geschoss, Querkraft und
Moment ueber die Hoehe als Linienzug (:func:`_verlauf`) und was jeder
getrennte Teil des Kerns am Fuss traegt. Dazu je Geschoss, warum sein Kern
nicht rechnet, und je Kern, der rechnet, sein Umriss im Grundriss, in mm um
seinen Schwerpunkt, mit den Teilen; die Meldungen -- rot, was falsch ist,
grau, was fehlt oder hier nicht gerechnet wird -- und die Legenden unter den
Bildern (:mod:`opencivil.web.anzeige`). Namen, Hoehen und Kerne der
Geschosse liest die Oberflaeche aus dem Eintrag; was der Kern daraus macht,
kommt von hier.

Gerechnet wird hier nichts, was nicht der Kern schon weiss: Querkraefte und
Momente kommen aus :func:`opencivil.erdbeben.kragarm.querkraefte` und
:func:`~opencivil.erdbeben.kragarm.momente`, wie in der Tabelle der
Herleitung, ihre Linienzuege aus demselben Modul, der Grund eines Kerns aus
:func:`opencivil.projekt.aufbau.erdbeben.kerne`, wie beim Bauen, und sein
Umriss aus derselben Zeichnung wie das Bild seiner Analyse
(:func:`opencivil.web.diagrammdaten.zeichnung`). Das Gewicht eines
Geschosses kommt aus dem Befund, solange es keinen gibt aus derselben Regel
(:func:`opencivil.erdbeben.ersatzkraft.gewicht`); die Masse ist das Gewicht
durch g, wie beim Eigengewicht (:data:`~opencivil.material.basis.ERDBESCHLEUNIGUNG`).
"""

from __future__ import annotations

import itertools
from typing import Any, Dict, List, Optional, Sequence, Tuple

from opencivil.core import sprache
from opencivil.core.einheiten import EINHEITSLOS, KN, KNM, S, T
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import OHNE_EINWIRKUNG
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import satzanfang, verbunden
from opencivil.core.wahl import stellungen
from opencivil.erdbeben.ersatzkraft import (
    NICHT_GERECHNET, NICHT_ZULAESSIG, REGELMAESSIG, Erdbebenbefund, Richtungsbefund,
    Schwingzeit, gewicht,
)
from opencivil.erdbeben.kern import Kerndaten
from opencivil.erdbeben.kragarm import (
    Linienzug, momente, momentenlinie, querkraefte, querkraftlinie,
)
from opencivil.erdbeben.standort import Baugrundklasse, Bauwerksklasse, Erdbebenzone
from opencivil.material.basis import ERDBESCHLEUNIGUNG
from opencivil.projekt import Aufbau
from opencivil.projekt.aufbau.erdbeben import Kernbefund, kerne
from opencivil.projekt.aufbau.kern import Grund
from opencivil.projekt.felder import als_groesse
from opencivil.web.anzeige import Anzeigegroesse, masszahl, urteil, zahl, zahlformel, zeile
from opencivil.web.diagrammdaten import zeichnung

#: Was das Bild neben den Kernen je Richtung zeigt (:func:`_verlauf`), auf ganze kN und kNm.
QUERKRAFT = Anzeigegroesse("V", KN, stellen=0)
MOMENT = Anzeigegroesse("M", KNM, stellen=0)


def ansicht(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Was die Ansicht eines Gebaeudes braucht. Ohne Nachweis -- es fehlt ein
    Geschoss oder ein Kern -- nur, was fehlt, und die Kerne, die rechnen.
    """
    teil = aufbau.teile[kennung]
    eintrag = teil.eintrag
    befunde = kerne(eintrag, aufbau)
    # Mit der Analyse, zu der der Grund gehoert: nach einer anderen Wahl gilt er nicht mehr.
    # Als ganzer Satz -- die Seite setzt ihn nicht zusammen.
    je_geschoss = [{"analyse": s.kern, "satz": sprache.T("{grund}.", grund=satzanfang(b.text)),
                    "fehler": b.falsch}
                   if isinstance(b, Grund) else None
                   for s, b in zip(eintrag.geschosse, befunde)]
    grundrisse = {b.kennung: _grundriss(b, aufbau.querschnittsanalysen[b.kennung])
                  for b in befunde if isinstance(b, Kerndaten)}
    namen = [s.name for s in eintrag.geschosse]
    nachweis = aufbau.feld("erdbeben").get(kennung)
    befund: Optional[Erdbebenbefund] = (
        loesung.befunde.get(nachweis.id) if nachweis is not None else None)
    if befund is None:
        fehlt = _kernmeldungen(namen, befunde) or (
            # sprache.T: T allein ist hier die Tonne.
            [{"text": sprache.T("{grund} → kein Nachweis.", grund=satzanfang(teil.ohne_nachweis)),
              "fehler": False}] if teil.ohne_nachweis else [])
        g = [{f: als_groesse(s, f).si for f in ("h", "G_k", "Q_k", "psi_2")}
             for s in eintrag.geschosse]
        return {"kerne": je_geschoss, "grundrisse": grundrisse,
                "geschosse": _geschosse(list(itertools.accumulate(s["h"] for s in g)),
                                        [gewicht(s["G_k"], s["Q_k"], s["psi_2"]) for s in g]),
                "richtungen": [], "zulaessig": None, "meldungen": fehlt, "legende": [],
                "verlaufslegende": []}
    meldungen: List[dict] = []
    if befund.ohne_einwirkung:
        meldungen.append({"text": OHNE_EINWIRKUNG, "fehler": False})
    if not befund.zulaessig:
        satz = sprache.T("{urteil}: {gruende}.", urteil=NICHT_ZULAESSIG,
                         gruende=verbunden(befund.gruende, "; "))
        meldungen.append({"text": satzanfang(satz), "fehler": True})
    meldungen += [{"text": h, "fehler": False} for h in befund.hinweise]
    meldungen.append({"text": NICHT_GERECHNET, "fehler": False})
    return {
        "kerne": je_geschoss,
        "grundrisse": grundrisse,
        "geschosse": _geschosse(befund.z, befund.W),
        "richtungen": [_richtung(b, befund.z) for b in befund.richtungen],
        "zulaessig": befund.zulaessig,
        "meldungen": meldungen,
        "legende": [z for b in befund.richtungen for z in _legende(b, nachweis, loesung)],
        "verlaufslegende": _verlaufslegende(namen, befunde, befund),
    }


def _geschosse(z: Sequence[float], W: Sequence[float]) -> List[dict]:
    """Je Geschoss, von unten, die Hoehe seiner Decke in m, sein Gewicht in kN, seine Masse in t."""
    return [{"z": zi, "W": zahl(Wi, KN), "m": zahl(Wi / ERDBESCHLEUNIGUNG.si, T)}
            for zi, Wi in zip(z, W)]


def _kernmeldungen(namen: Sequence[str], befunde: Sequence[Kernbefund]) -> List[dict]:
    """Je Grund, warum ein Kern nicht rechnet, ein Satz -- mit allen Geschossen, die er trifft."""
    fehlt: Dict[Tuple[str, bool], List[str]] = {}
    for name, b in zip(namen, befunde):
        if isinstance(b, Grund):
            fehlt.setdefault((b.text, b.falsch), []).append(name)
    return [{"text": sprache.T("{geschosse}: {grund}.", geschosse=_namen(geschosse), grund=text),
             "fehler": falsch}
            for (text, falsch), geschosse in fehlt.items()]


def _namen(namen: Sequence[str]) -> str:
    """Namen in Anführungszeichen, mit Komma: «EG», «1. OG»."""
    return verbunden([sprache.T("«{name}»", name=name) for name in namen], ", ")


def _grundriss(kern: Kerndaten, analyse: Any) -> Dict[str, Any]:
    """
    Ein Kern im Grundriss, in mm: die Flaechen seiner Analyse um deren
    Schwerpunkt, wie gezeichnet -- y der Analyse nach rechts, in x des
    Gebaeudes, z nach oben. Wo er aus getrennten Teilen besteht, je Teil
    seine Nummer und sein Schwerpunkt.
    """
    schnitt = zeichnung(analyse)
    y_S, z_S = schnitt["schwerpunkt"]
    return {"name": kern.analyse,
            "polygone": [{**p, "punkte": [[y - y_S, z - z_S] for y, z in p["punkte"]]}
                         for p in schnitt["polygone"]],
            "teile": [{"nummer": t.nummer, "mitte": [t.werte.y_S - y_S, t.werte.z_S - z_S]}
                      for t in kern.teile] if len(kern.teile) > 1 else []}


def _verlaufslegende(namen: Sequence[str], befunde: Sequence[Kernbefund],
                     befund: Erdbebenbefund) -> List[list]:
    """Was das Bild der Kerne, Querkraefte und Momente zeigt -- die Kerne mit ihren Geschossen."""
    je_kern: Dict[str, List[str]] = {}
    for name, b in zip(namen, befunde):
        if isinstance(b, Kerndaten):
            je_kern.setdefault(b.analyse, []).append(name)
    zeilen = []
    if len(je_kern) == 1:
        zeilen.append(zeile(sprache.T(
            "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
            "rechts und y nach oben: «{kern}» in jedem. Am Fuss die Nummern seiner getrennten "
            "Teile, wo er aus mehreren besteht.", kern=next(iter(je_kern)))))
    elif je_kern:
        wo = verbunden([sprache.T("«{kern}» in {geschosse}", kern=kern,
                                  geschosse=_namen(geschosse))
                        for kern, geschosse in je_kern.items()], ", ")
        zeilen.append(zeile(sprache.T(
            "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
            "rechts und y nach oben: {wo}. Am Fuss die Nummern seiner getrennten Teile, wo er aus "
            "mehreren besteht.", wo=wo)))
    if befund.richtungen:
        zeilen.append(zeile(sprache.T(
            "Daneben je Richtung die Querkraft V und das Moment M des Kerns, unter jedem "
            "Geschoss; der Kragarm ist unten eingespannt. Angeschrieben ist der Wert am Fuss, M "
            "am Fuss ist {M_0}.", M_0=Mathe("M_0"))))
    return zeilen


def _richtung(b: Richtungsbefund, z: Sequence[float]) -> Dict[str, Any]:
    """
    Eine Richtung in den Einheiten der Anzeige: Kraefte und Querkraefte von
    unten, die Verlaeufe, die Teile am Fuss. ``z`` sind die Hoehen der Decken, m.
    """
    return {
        "richtung": b.richtung,
        "kraefte": [zahl(F, KN) for F in b.kraefte],
        "querkraefte": [zahl(V, KN) for V in querkraefte(b.kraefte)],
        "verlaeufe": [
            _verlauf("V", QUERKRAFT, querkraftlinie(b.kraefte, z), querkraefte(b.kraefte)),
            _verlauf("M", MOMENT, momentenlinie(b.kraefte, z), momente(b.kraefte, z)),
        ],
        "F_d": zahl(b.F_d, KN), "M_0": zahl(b.M_0, KNM),
        "teile": [{"nummer": a.nummer, "anteil": a.anteil, "V": zahl(a.V, KN),
                   "M": zahl(a.M, KNM)} for a in b.teile],
    }


def _verlauf(feld: str, g: Anzeigegroesse, linie: Linienzug,
             je_geschoss: Sequence[float]) -> Dict[str, Any]:
    """
    Eine Groesse ueber die Hoehe: ihr Linienzug, die Hoehen in m, und ihr
    Wert unter jedem Geschoss -- angeschrieben, wo Platz ist.
    """
    hoehen, werte = linie
    return {"feld": feld, **g.als_dict(), "z": list(hoehen), "werte": [g.zahl(w) for w in werte],
            "je_geschoss": [g.zahl(w) for w in je_geschoss]}


def _legende(b: Richtungsbefund, nachweis, loesung: Loesung) -> List[list]:
    """Je Richtung: T_1 gegen 4 T_C mit dem Urteil (39), dann F_d und M_0 -- mit q und mit q = 1."""
    r = b.richtung
    gefunden = next(u for u in loesung.urteile if u.ziel == nachweis.d_grad[r].id)
    vergleich, wort, grad = urteil(
        rf"T_{{1,{r}}} = {masszahl(b.T1, S, 3)}", r"\le",
        rf"T_{{1,max}} = 4 \cdot T_C = {masszahl(gefunden.widerstand.groesse.si, S, 2)}",
        gefunden.erfuellt, gefunden.gradtext(latex=True))
    return [
        zeile(sprache.T("Richtung {r}: {vergleich}{urteil}{grad} (39).", r=r, vergleich=vergleich,
                        urteil=wort, grad=grad)),
        zeile(sprache.T("{S_d}, {F_d}, {M_0} – mit q = 1.0 für Abheben und Kippen (16.5.1.9): "
                        "{F_d_1}, {M_0_1}.",
                        S_d=zahlformel(f"S_{{d,{r}}}", b.S_d, EINHEITSLOS, 3),
                        F_d=zahlformel(f"F_{{d,{r}}}", b.F_d, KN, 0),
                        M_0=zahlformel(f"M_{{0,{r}}}", b.M_0, KNM, 0),
                        F_d_1=zahlformel("F_d", b.F_d_1, KN, 0),
                        M_0_1=zahlformel("M_0", b.M_0_1, KNM, 0))),
    ]


def katalog() -> Dict[str, Any]:
    """
    Die Wahlen eines Gebaeudes im Erdbeben -- je ein Schalter, das Wort auf
    dem Knopf, darueber, was es heisst und gibt --, dazu je Regelmaessigkeit
    ihre Kriterien in eigenen Worten.
    """
    return {
        "zonen": stellungen(Erdbebenzone),
        "baugrund": stellungen(Baugrundklasse),
        "bauwerksklassen": stellungen(
            Bauwerksklasse,
            titel=lambda b: sprache.T("{erklaerung} – γ_f = {gamma_f:.1f}",
                                      erklaerung=b.erklaerung, gamma_f=b.gamma_f)),
        "schwingzeiten": stellungen(Schwingzeit),
        "regelmaessigkeit": [r.als_dict() for r in REGELMAESSIG],
    }
