"""
opencivil/projekt/frueher.py -- der Uebergang 0 → 1: Dateien von vor dem 2026-12-04.

VERANTWORTUNG:
Bis 2026-12-04 trug eine Projektdatei keine Datenfassung, und alte
Speicherstaende mussten nicht weiter gehen (Benutzer, 2026-10-11). Wo sich
eine alte Angabe ohne Rueckfrage in die neue Form bringen liess und dasselbe
rechnete, las das Projekt sie trotzdem. Das ist seither der Uebergang
0 → 1 (:func:`bis_datenfassung_1`, :mod:`~opencivil.projekt.datenfassung`):
ein einzelnes Projekt, wie bis 2026-11-20 gespeichert, wird eine Mappe mit
ihm, und jedes Projekt kommt durch die Umbauten unten. Vor dem strengen
Lesen nehmen sie heraus, was alt ist; danach setzen sie es in der neuen Form
ein -- mit denselben Methoden, mit denen man ein Projekt in Python baut, und
mit einem Satz je Umbau, was er angepasst hat.

Damit liest der Uebergang mit dem Code von heute: er darf nur der letzte
sein (:attr:`~opencivil.projekt.datenfassung.Uebergang.mit_heutigem_code`).

DAS WASSER (2026-11-27):
Bis dahin hatten Grundbruch und Pfahl je eine Zahl ``gamma_w``, die Raumlast
des Grundwassers, mit 10 kN/m³ als Vorgabe. Seither waehlen sie eine
Fluessigkeit aus den Materialien (``wasser``, :mod:`opencivil.material.fluessigkeit`).

DIE SPANNUNGEN DER SPANNGLIEDER (2026-11-27):
Bis dahin hatte ein Spannglied die Spannungen ``sigma_p0`` und
``sigma_pinf`` in N/mm², leer die Vorgabe. Seither die Faktoren
``anteil_p0`` und ``anteil_pinf`` (:mod:`opencivil.projekt.spannglieder`).
Eine leere Spannung wird die Vorgabe ihres Faktors, eine Zahl der Faktor,
der sie ergibt -- mit f_pk des Spannstahls, wie die Datei ihn nennt
(:func:`spannungen_als_faktoren`). So rechnet das Glied wie zuvor, auch wo
der Faktor dann 0.7258… heisst.

DER UMRECHNUNGSFAKTOR EINES PFAHLS (2026-11-27):
Bis dahin war η_a eines Pfahls immer eine Zahl von Hand, Vorgabe 0.7.
Seither waehlt ein Schalter (``umrechnung``), ob η_a der Grenzwert der
Grundlage ist oder von Hand kommt; neu angelegt aus der Grundlage. Ein Pfahl
ohne den Schalter behaelt seine Zahl von Hand, wo sie vom Grenzwert
abweicht, sonst nimmt er den Grenzwert -- so rechnet er wie zuvor
(:func:`umrechnung_setzen`).

DIE WAENDE EINES GEBAEUDES (2026-11-27):
Bis dahin trug ein Gebaeude im Erdbeben Waende (``waende``): je eine
Querschnittsanalyse, ``n`` gleiche in der Lage 0 oder 90 Grad, mit ihrem
η_EI, ueber die ganze Hoehe; die Grundschwingzeit aus den Waenden hiess
``waende``. Seither nimmt jedes Geschoss einen Kern -- eine Analyse mit
allen Waenden, wie sie im Grundriss liegen -- und sein η_EI; die
Grundschwingzeit heisst ``kern`` (:mod:`opencivil.projekt.erdbeben`). Die
Waende werden ein Kern (:func:`kern_einsetzen`): eine neue Analyse, darin
jede Wand ``n`` mal, die in 90 Grad gedreht, nebeneinander und 1 m
auseinander. So bleiben sie getrennte Teile, jeder zaehlt um seinen eigenen
Schwerpunkt wie zuvor jede Wand, und das Gebaeude rechnet wie zuvor -- nur
zaehlt eine Analyse aus getrennten Polygonen nun auch je Teil, wie in jedem
Kern. Jedes Geschoss nimmt ihn mit dem η_EI der Waende. Waende ohne Analyse
fallen weg: sie trugen nichts bei. Verschiedene η_EI, eine Analyse, die es
nicht gibt, oder eine Wand, die sich nicht lesen laesst, gehen nicht ohne
Rueckfrage in einen Kern: die Datei meldet sich dann beim Lesen.

DIE TRAEGER EINER DECKE (2026-11-27):
Bis dahin hiessen sie Unterzuege: die Liste ``unterzuege``, die Kennungen
``U1``, ``U2`` … Seither heissen sie ``traeger`` und ``T1``, ``T2`` …, denn
ein Traeger kann auch ein Ueberzug sein (:mod:`opencivil.projekt.decke`).
Jede Decke bekommt die neuen Namen, auch ein Bild, das in einem Traeger
schneidet, und die Zaehlung ihrer Kennungen: ein geloeschter ``U5`` heisst
danach ``T5`` und kommt so wenig wieder wie zuvor
(:func:`traeger_umbenennen`). Eine Kennung, die es in der Decke schon gibt,
nimmt keiner: der Traeger behaelt dann seine alte.

DIE RICHTUNGEN EINER DECKENPLATTE (2026-11-26):
Bis dahin trug jede Platte einer Decke in ``richtung_1`` und ``richtung_2``,
mit 0° und 90° als Vorgabe. Seither waehlt ein Schalter
(``richtungen_von_hand``), ob sie die Richtungen selbst entlang ihrer
Raender legt -- neu angelegt so (:mod:`opencivil.decke.richtungen`) -- oder
ob sie von Hand kommen. Eine Platte ohne den Schalter legt sie mit 0° und
90°, der Vorgabe von damals, nun selbst; andere Winkel behaelt sie von Hand
(:func:`richtungen_setzen`). Bis 2026-12-10 setzte den Schalter still der
Leser, bei jedem Lesen (``DeckenplatteEintrag.ergaenzt``).
"""

from __future__ import annotations

import itertools
import re
from typing import AbstractSet, Any, Dict, List, Mapping, Optional, Tuple

from opencivil.core.sprache import T, aufgezaehlt
from opencivil.material.basis import ERDBESCHLEUNIGUNG, Baustoffart
from opencivil.material.fluessigkeit import ERSTE_FLUESSIGKEIT, FLUESSIGKEITSSORTEN
from opencivil.material.spannstahl import SPANNSTAHLSORTEN
from opencivil.pfahl.pfahl import Grundlage, Umrechnung
from opencivil.projekt.decke import DeckeEintrag, DeckenplatteEintrag
from opencivil.projekt.erdbeben import ErdbebenEintrag
from opencivil.projekt.meldung import (
    ProjektFehler, element_ort, im_projekt, ort, ort_von, projekt_ort,
)
from opencivil.projekt.pfahl import PfahlEintrag
from opencivil.projekt.projekt import Projekt
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.projekt.spannglieder import SpanngliedEintrag
from opencivil.querschnitt.spannglieder import ANTEIL_SPANNEN

#: Die Listen, deren Eintraege bis 2026-11-27 ein ``gamma_w`` hatten.
_MIT_WASSER = ("grundbrueche", "pfaehle")

#: Wo ein Eintrag mit einer alten Zahl stand: Liste, Stelle, Zahl in kN/m³.
Alt = Tuple[str, int, float]


def gamma_w_heraus(roh: Any) -> Tuple[Any, List[Alt]]:
    """
    ``roh`` ohne die Zahlen ``gamma_w``, dazu je Eintrag, der eine hatte, wo
    er steht und welche. Was keine Zahl ist, bleibt stehen und meldet sich
    beim Lesen.
    """
    alte: List[Alt] = []
    if not isinstance(roh, Mapping):
        return roh, alte
    neu: Dict[str, Any] = dict(roh)
    for liste in _MIT_WASSER:
        eintraege = roh.get(liste)
        if not isinstance(eintraege, list):
            continue
        neu[liste] = []
        for i, e in enumerate(eintraege):
            if _alt(e):
                alte.append((liste, i, float(e["gamma_w"])))
                e = {k: v for k, v in e.items() if k != "gamma_w"}
            neu[liste].append(e)
    return (neu if alte else roh), alte


def wasser_einsetzen(projekt: Projekt, alte: List[Alt]) -> List[str]:
    """
    Je Zahl eine Fluessigkeit, die so viel wiegt: zu 10 kN/m³, der Vorgabe
    von damals, das Wasser -- das des Projekts, wenn es schon eines hat --,
    zu einer anderen eine eigene Fluessigkeit mit der Dichte dazu. Jeder
    Eintrag nimmt die seine; so rechnet die Datei wie zuvor. Je Eintrag ein
    Satz, welche.
    """
    wasser = FLUESSIGKEITSSORTEN[ERSTE_FLUESSIGKEIT].rho_fl
    je_zahl: Dict[float, Tuple[str, str]] = {}
    saetze = []
    for liste, i, zahl in alte:
        if zahl not in je_zahl:
            dichte = round(zahl * 1000.0 / ERDBESCHLEUNIGUNG.si, 6)
            if dichte == wasser:
                da = next((m for m in projekt.materialien
                           if m.art is Baustoffart.FLUESSIGKEIT and m.ist_normsorte
                           and m.sorte == ERSTE_FLUESSIGKEIT), None)
                da = da or projekt.fluessigkeit(ERSTE_FLUESSIGKEIT)
                welches = f"«{da.anzeigename}» gewählt"
            else:
                da = projekt.eigene_fluessigkeit(ERSTE_FLUESSIGKEIT)
                da.abweichungen["rho_fl"] = dichte
                welches = f"«{da.anzeigename}» gewählt, eine eigene Flüssigkeit mit {dichte:g} kg/m³"
            je_zahl[zahl] = da.kennung, welches
        eintrag = getattr(projekt, liste)[i]
        eintrag.wasser, welches = je_zahl[zahl]
        saetze.append(f"{ort_von(eintrag)}: statt γ_w = {zahl:g} kN/m³ ist jetzt das Material "
                      f"{welches}.")
    return saetze


def _alt(eintrag: Any) -> bool:
    """Ob ein Eintrag noch eine Zahl ``gamma_w`` hat und keine Fluessigkeit."""
    if not isinstance(eintrag, Mapping) or "wasser" in eintrag:
        return False
    return _zahl(eintrag.get("gamma_w"))


def _zahl(wert: Any) -> bool:
    return isinstance(wert, (int, float)) and not isinstance(wert, bool)


#: η_a eines Pfahls ohne Zahl in der Datei, bis 2026-11-27.
_ETA_A_BIS_DAHIN = 0.7


def umrechnung_setzen(roh: Any) -> Tuple[Any, List[str]]:
    """
    ``roh`` mit dem Schalter η_a an jedem Pfahl, der keinen hat -- siehe
    Dateikopf --, und je Pfahl ein Satz, wie er steht.
    """
    if not isinstance(roh, Mapping) or not isinstance(roh.get("pfaehle"), list):
        return roh, []
    pfaehle, saetze = [], []
    for pfahl in roh["pfaehle"]:
        neu = _umrechnung(pfahl)
        if neu is not pfahl:
            saetze.append(f"{ort(PfahlEintrag, pfahl)}: η_a = {neu['eta_a']:g} – der neue "
                          f"Schalter für η_a steht auf «{Umrechnung(neu['umrechnung']).beschriftung}».")
        pfaehle.append(neu)
    return {**roh, "pfaehle": pfaehle}, saetze


def _umrechnung(pfahl: Any) -> Any:
    """
    Ein Pfahl mit dem Schalter -- ``pfahl`` selbst, wo er ihn schon hat oder
    die Grundlage keine ist: das meldet dann das Lesen.
    """
    if not isinstance(pfahl, Mapping) or "umrechnung" in pfahl:
        return pfahl
    try:
        grenze = Grundlage(pfahl.get("grundlage", Grundlage.BERECHNUNG.value)).eta_grenze
    except ValueError:
        return pfahl
    eta = pfahl.get("eta_a", _ETA_A_BIS_DAHIN)
    if not _zahl(eta):
        return pfahl
    wahl = Umrechnung.GRUNDLAGE if eta == grenze else Umrechnung.HAND
    return {**pfahl, "umrechnung": wahl.value, "eta_a": eta}


#: Was ein Spannglied bis 2026-11-27 statt seiner Faktoren hatte.
_SPANNUNGEN = ("sigma_p0", "sigma_pinf")


def spannungen_als_faktoren(roh: Any) -> Tuple[Any, List[str]]:
    """
    ``roh`` mit Faktoren statt der Spannungen der Spannglieder -- siehe
    Dateikopf --, und je Glied mit einer Spannung als Zahl ein Satz, welcher
    Faktor sie ist. Was sich nicht umrechnen laesst, weil der Spannstahl
    fehlt oder eine Spannung keine Zahl ist, bleibt stehen und meldet sich
    beim Lesen.
    """
    if not isinstance(roh, Mapping) or not isinstance(roh.get("querschnittsanalysen"), list):
        return roh, []
    f_pk = _zugfestigkeiten(roh.get("materialien"))
    analysen, saetze = [], []
    for a in roh["querschnittsanalysen"]:
        glieder = a.get("spannglieder") if isinstance(a, Mapping) else None
        if isinstance(glieder, list):
            neue = [_faktoren(g, f_pk) for g in glieder]
            wo = ort(QuerschnittsanalyseEintrag, a)
            for i, (alt, neu) in enumerate(zip(glieder, neue)):
                satz = _faktorsatz(alt, neu)
                if satz:
                    saetze.append(f"{element_ort(alt, SpanngliedEintrag, wo, 'spannglieder', i)}: "
                                  f"{satz}")
            a = {**a, "spannglieder": neue}
        analysen.append(a)
    return {**roh, "querschnittsanalysen": analysen}, saetze


def _faktorsatz(alt: Any, neu: Any) -> str:
    """Was aus den Spannungen eines Glieds geworden ist -- leer, wo keine eine Zahl war."""
    if neu is alt:
        return ""
    teile = [f"statt {zeichen} = {alt[spannung]:g} N/mm² gilt jetzt {faktor} = {neu[anteil]:g}"
             for spannung, anteil, zeichen, faktor in _ZEICHEN if _zahl(alt.get(spannung))]
    return f"{' und '.join(teile)}." if teile else ""


#: Je Spannung von frueher ihr Faktor und wie beide in einem Satz heissen.
_ZEICHEN = (("sigma_p0", "anteil_p0", "σ_p0", "σ_p0/f_pk"),
            ("sigma_pinf", "anteil_pinf", "σ_p∞", "σ_p∞/σ_p0"))


def _zugfestigkeiten(materialien: Any) -> Dict[str, float]:
    """Je Spannstahl der Datei sein f_pk in N/mm²: ueberschrieben, abgewichen oder der Sorte."""
    heraus: Dict[str, float] = {}
    for m in materialien if isinstance(materialien, list) else []:
        if not isinstance(m, Mapping) or m.get("art") != Baustoffart.SPANNSTAHL.value:
            continue
        sorte = SPANNSTAHLSORTEN.get(m.get("sorte"))
        zahlen = [d.get("f_pk") for d in (m.get("ueberschreibungen"), m.get("abweichungen"))
                  if isinstance(d, Mapping)]
        zahlen += [sorte.f_pk] if sorte is not None else []
        gefunden = next((z for z in zahlen if _zahl(z)), None)
        if gefunden is not None:
            heraus[m.get("kennung")] = float(gefunden)
    return heraus


def _faktoren(glied: Any, f_pk: Mapping[str, float]) -> Any:
    """Ein Glied mit Faktoren statt Spannungen -- ``glied`` selbst, wo das nicht geht."""
    if not isinstance(glied, Mapping) or not any(k in glied for k in _SPANNUNGEN):
        return glied
    p0, pinf = glied.get("sigma_p0"), glied.get("sigma_pinf")
    zug = f_pk.get(glied.get("stahl"))
    if not all(s is None or _zahl(s) for s in (p0, pinf)) or (
            zug is None and (p0, pinf) != (None, None)):
        return glied
    neu = {k: v for k, v in glied.items() if k not in _SPANNUNGEN}
    if p0 is not None:
        neu["anteil_p0"] = p0 / zug
    if pinf is not None:
        neu["anteil_pinf"] = pinf / (ANTEIL_SPANNEN * zug if p0 is None else p0)
    return neu


#: Wie die Liste der Traeger einer Decke und die Vorsilbe ihrer Kennungen
#: bis 2026-11-27 hiessen -- und wie seither.
_UNTERZUEGE, _TRAEGER = ("unterzuege", "U"), ("traeger", "T")


def traeger_umbenennen(roh: Any) -> Tuple[Any, List[str]]:
    """
    ``roh`` mit Traegern statt Unterzuegen in jeder Decke -- siehe
    Dateikopf --, und je Decke mit Unterzuegen ein Satz, wie sie nun heissen;
    eine ohne sagt nichts.
    """
    if not isinstance(roh, Mapping) or not isinstance(roh.get("decken"), list):
        return roh, []
    decken, saetze = [], []
    for decke in roh["decken"]:
        neu, namen = _traeger(decke)
        if neu is not decke and decke.get(_UNTERZUEGE[0]):
            umbenannt = [f"{a} wird {n}" for a, n in namen.items()]
            saetze.append(f"{ort(DeckeEintrag, decke)}: die Unterzüge heissen jetzt Träger"
                          + (f" – {aufgezaehlt(umbenannt)}." if umbenannt else "."))
        decken.append(neu)
    return {**roh, "decken": decken}, saetze


def _traeger(decke: Any) -> Tuple[Any, Dict[str, str]]:
    """
    Eine Decke mit ``traeger`` statt ``unterzuege``, dazu die neuen Namen
    der Kennungen -- ``decke`` selbst, wo sie keine solche Liste hat oder
    schon beide: das meldet dann das Lesen.
    """
    (alt, u), (neu, t) = _UNTERZUEGE, _TRAEGER
    if not isinstance(decke, Mapping) or not isinstance(decke.get(alt), list) or neu in decke:
        return decke, {}
    kennungen = {e.get("kennung") for liste in decke.values() if isinstance(liste, list)
                 for e in liste if isinstance(e, Mapping) and isinstance(e.get("kennung"), str)}
    alte = [e.get("kennung") for e in decke[alt] if isinstance(e, Mapping)]
    namen = {k: t + k[len(u):] for k in alte if isinstance(k, str) and re.fullmatch(rf"{u}\d+", k)
             and t + k[len(u):] not in kennungen}

    def umbenannt(e: Any, feld: str) -> Any:
        if isinstance(e, Mapping) and isinstance(e.get(feld), str) and e[feld] in namen:
            return {**e, feld: namen[e[feld]]}
        return e

    heraus = {k: v for k, v in decke.items() if k != alt}
    heraus[neu] = [umbenannt(e, "kennung") for e in decke[alt]]
    if isinstance(decke.get("diagramme"), list):
        heraus["diagramme"] = [umbenannt(d, "schnitt") for d in decke["diagramme"]]
    zaehlung = decke.get("vergeben")
    if isinstance(zaehlung, Mapping) and _zahl(zaehlung.get(u)):
        bisher = zaehlung[t] if _zahl(zaehlung.get(t)) else 0
        heraus["vergeben"] = {**{k: v for k, v in zaehlung.items() if k != u}, t: max(zaehlung[u], bisher)}
    return heraus, namen


#: Die Richtungen einer Deckenplatte ohne Angabe, bis 2026-11-26.
_RICHTUNGEN_BIS_DAHIN = (0.0, 90.0)


def richtungen_setzen(roh: Any) -> Tuple[Any, List[str]]:
    """
    ``roh`` mit dem Schalter der Richtungen an jeder Deckenplatte, die keinen
    hat -- siehe Dateikopf --, und je Platte ein Satz, wie er steht.
    """
    if not isinstance(roh, Mapping) or not isinstance(roh.get("decken"), list):
        return roh, []
    decken, saetze = [], []
    for decke in roh["decken"]:
        platten = decke.get("platten") if isinstance(decke, Mapping) else None
        if isinstance(platten, list):
            neue = [_richtungen(p) for p in platten]
            wo = ort(DeckeEintrag, decke)
            for i, (alt, neu) in enumerate(zip(platten, neue)):
                if neu is not alt:
                    saetze.append(f"{element_ort(alt, DeckenplatteEintrag, wo, 'platten', i)}: "
                                  f"{_richtungssatz(neu)}")
            decke = {**decke, "platten": neue}
        decken.append(decke)
    return {**roh, "decken": decken}, saetze


def _richtungen(platte: Any) -> Any:
    """
    Eine Platte mit dem Schalter -- ``platte`` selbst, wo sie ihn schon hat
    oder ein Winkel keine Zahl ist: das meldet dann das Lesen.
    """
    if not isinstance(platte, Mapping) or "richtungen_von_hand" in platte:
        return platte
    winkel = _winkel(platte)
    if not all(_zahl(w) for w in winkel):
        return platte
    return {**platte, "richtungen_von_hand": winkel != _RICHTUNGEN_BIS_DAHIN}


def _winkel(platte: Mapping[str, Any]) -> Tuple[Any, Any]:
    """Die Richtungen einer Platte von frueher, ohne Angabe die Vorgabe von damals."""
    erste, zweite = _RICHTUNGEN_BIS_DAHIN
    return platte.get("richtung_1", erste), platte.get("richtung_2", zweite)


def _richtungssatz(platte: Mapping[str, Any]) -> str:
    """Wie der Schalter einer Platte von frueher steht und was er heisst."""
    winkel = " und ".join(f"{w:g}°" for w in _winkel(platte))
    if platte["richtungen_von_hand"]:
        return T("Richtungen {winkel} – der neue Schalter «Richtungen» steht auf «von Hand».",
                 winkel=winkel)
    return (f"statt {winkel}, der Vorgabe von damals, legt die Platte ihre Richtungen jetzt "
            f"selbst entlang ihrer Ränder – der neue Schalter «Richtungen» steht auf «automatisch».")


#: So weit liegen die Waende von frueher im Kern auseinander, in mm: sie
#: beruehren sich nicht und bleiben getrennte Teile.
_ABSTAND = 1000.0

#: Je Wand von frueher mit Analyse: deren Kennung, ob sie um 90 Grad gedreht
#: lag, und wie oft sie zaehlte.
Wand = Tuple[str, bool, int]

#: Ein Gebaeude mit Waenden von frueher: seine Stelle in der Liste, seine
#: Waende mit Analyse und wie viele ohne wegfallen.
Waende = Tuple[int, List[Wand], int]


def waende_heraus(roh: Any) -> Tuple[Any, List[Waende]]:
    """
    ``roh`` ohne die Waende der Gebaeude, mit ``kern`` statt ``waende`` als
    Grundschwingzeit und dem η_EI der Waende in jedem Geschoss, dazu je
    Gebaeude mit Waenden, wo es steht, welche eine Analyse haben und wie
    viele keine -- siehe Dateikopf. Gehen die Waende eines Gebaeudes nicht
    ohne Rueckfrage in einen Kern, sagt ein Fehler, warum (:func:`_waende`).
    """
    if not isinstance(roh, Mapping) or not isinstance(roh.get("erdbeben"), list):
        return roh, []
    analysen = {a.get("kennung") for a in roh.get("querschnittsanalysen") or []
                if isinstance(a, Mapping)}
    alte: List[Waende] = []
    gebaeude = []
    for i, e in enumerate(roh["erdbeben"]):
        if isinstance(e, Mapping) and e.get("schwingzeit") == "waende":
            e = {**e, "schwingzeit": "kern"}
        gelesen = _waende(e, analysen)
        if gelesen is not None:
            eta, waende, ohne = gelesen
            e = {k: v for k, v in e.items() if k != "waende"}
            if waende and isinstance(e.get("geschosse"), list):
                e["geschosse"] = [{**g, "eta_EI": eta} if isinstance(g, Mapping) else g
                                  for g in e["geschosse"]]
            if waende or ohne:
                alte.append((i, waende, ohne))
        gebaeude.append(e)
    return {**roh, "erdbeben": gebaeude}, alte


def _waende(gebaeude: Any, analysen: AbstractSet[Any]) -> Optional[Tuple[Any, List[Wand], int]]:
    """
    Das gemeinsame η_EI der Waende eines Gebaeudes, je Wand mit Analyse,
    was der Kern von ihr braucht, und wie viele keine haben -- ``None``, wo
    es keine Waende hat. Gehen sie nicht ohne Rueckfrage in einen Kern --
    verschiedene η_EI, eine Analyse, die es nicht gibt --, sagt ein Fehler,
    warum: die Datei geht dann nicht auf.
    """
    if not isinstance(gebaeude, Mapping) or "waende" not in gebaeude:
        return None
    wo, waende = ort(ErdbebenEintrag, gebaeude), gebaeude["waende"]
    unlesbar = ProjektFehler(T("die Wände von früher lassen sich nicht lesen."), wo=wo, falsch=True)
    if not isinstance(waende, list) or not all(isinstance(w, Mapping) for w in waende):
        raise unlesbar
    mit = [w for w in waende if w.get("analyse")]
    for w in mit:
        if w["analyse"] not in analysen:
            raise ProjektFehler(T("die Wand '{wand}' nimmt eine Querschnittsanalyse, die es"
                                  " nicht gibt – aus ihr lässt sich kein Kern bauen.",
                                  wand=w.get('name', '?')), wo=wo)
    etas = [w.get("eta_EI", 0.5) for w in mit]
    anzahlen = [w.get("n", 1) for w in mit]
    if (not all(_zahl(eta) for eta in etas)
            or any(w.get("lage", "0") not in ("0", "90") for w in mit)
            or not all(_zahl(n) and n >= 1 and n == int(n) for n in anzahlen)):
        raise unlesbar
    if len(set(etas)) > 1:
        raise ProjektFehler(T("die Wände haben verschiedene η_EI ({werte}), ein"
                              " Kern hat eines je Geschoss – in der Datei allen Wänden dasselbe "
                              "geben.",
                              werte=aufgezaehlt([f'{eta:g}' for eta in
                              sorted(set(etas))])),
                            wo=wo, falsch=True)
    return (etas[0] if etas else None,
            [(w["analyse"], w.get("lage", "0") == "90", int(n)) for w, n in zip(mit, anzahlen)],
            len(waende) - len(mit))


def kern_einsetzen(projekt: Projekt, alte: List[Waende]) -> List[str]:
    """
    Je Gebaeude mit Waenden von frueher ein Kern aus ihnen, den jedes
    Geschoss nimmt -- eine neue Analyse «Kern …» mit dem Namen des
    Gebaeudes, siehe Dateikopf --, und je Gebaeude die Saetze, was aus
    seinen Waenden geworden ist.
    """
    saetze = []
    for i, waende, ohne in alte:
        gebaeude = projekt.erdbeben[i]
        if ohne:
            saetze.append(f"{ort_von(gebaeude)}: "
                          + ("1 Wand ohne Querschnittsanalyse ist weggefallen – sie trug"
                             if ohne == 1 else
                             f"{ohne} Wände ohne Querschnittsanalyse sind weggefallen – sie trugen")
                          + " nichts bei.")
        if not waende:
            continue
        namen = {a.name for a in projekt.querschnittsanalysen}
        name = next(n for n in itertools.chain([f"Kern {gebaeude.name}"],
                                               (f"Kern {gebaeude.name} {k}"
                                                for k in itertools.count(2)))
                    if n not in namen)
        kern = QuerschnittsanalyseEintrag.neu(kennung=projekt.freie_kennung("a"), name=name)
        je_kennung = {a.kennung: a for a in projekt.querschnittsanalysen}
        links = 0.0
        for kennung, gedreht, n in waende:
            for _ in range(n):
                links = _kopieren(je_kennung[kennung], kern, gedreht, links) + _ABSTAND
        projekt.querschnittsanalysen.append(kern)
        for g in gebaeude.geschosse:
            g.kern = kern.kennung
        woraus = T("der Wand") if sum(n for _, _, n in waende) == 1 else T("den Wänden")
        saetze.append(f"{ort_von(gebaeude)}: aus {woraus} ist der Kern «{name}» geworden, eine "
                      f"neue Querschnittsanalyse; jedes Geschoss nimmt ihn.")
    return saetze


def _kopieren(wand: QuerschnittsanalyseEintrag, kern: QuerschnittsanalyseEintrag,
              gedreht: bool, links: float) -> float:
    """
    Polygone, Staebe und Stablinien einer Wand in den Kern -- um 90 Grad
    gedreht, wo sie so lag, rechts von ``links`` und unten auf z = 0. Gibt
    zurueck, wo sie rechts endet, in mm.
    """
    orte = {k.kennung: ((-k.z, k.y) if gedreht else (k.y, k.z)) for k in wand.knoten}

    def da(*knoten: Any) -> bool:
        """
        Ob es jeden Knoten gibt: ein Element mit einem, den es nicht gibt,
        rechnete schon in der Wand nicht mit -- die Analyse sagt es dort.
        """
        return all(isinstance(k, str) and k in orte for k in knoten)

    flaechen = [f for f in wand.flaechen if da(*f.knoten)]
    ecken = [orte[k] for f in flaechen for k in f.knoten]
    if not ecken:
        return links
    dy, dz = links - min(y for y, _ in ecken), -min(z for _, z in ecken)

    def hin(knoten: str) -> List[float]:
        y, z = orte[knoten]
        return [y + dy, z + dz]

    for f in flaechen:
        kern.polygon([hin(k) for k in f.knoten], material=f.material).ueberdeckung = f.ueberdeckung
    for s in wand.staebe:
        if da(s.knoten):
            kern.stab(*hin(s.knoten), **_ohne(s.als_dict(), "knoten"))
    for linie in wand.stablinien:
        if da(linie.von, linie.bis):
            kern.stablinie(hin(linie.von), hin(linie.bis), **_ohne(linie.als_dict(), "von", "bis"))
    return max(y for y, _ in ecken) + dy


def _ohne(felder: Mapping[str, Any], *weg: str) -> Dict[str, Any]:
    """Die Felder eines Elements ohne seine Kennung und ohne ``weg``."""
    return {k: v for k, v in felder.items() if k not in ("kennung", *weg)}


# ===========================================================================
# Der Uebergang
# ===========================================================================


def bis_datenfassung_1(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang 0 → 1 (:mod:`~opencivil.projekt.datenfassung`): eine Datei
    von vor dem 2026-12-04, wie sie bis dahin aufging. Ein einzelnes
    Projekt, wie bis 2026-11-20 gespeichert, wird eine Mappe mit ihm; jedes
    Projekt kommt durch die Umbauten oben. Je Umbau ein Satz, mit dem
    Projekt davor: «Projekt 'Halle', Grundbruch 'A': statt γ_w …».
    """
    if not isinstance(roh, Mapping):
        return roh, []
    if "projekte" not in roh:
        roh = {"projekte": [roh]}
    if not isinstance(roh["projekte"], list):
        return roh, []
    projekte, saetze = [], []
    for i, eintrag in enumerate(roh["projekte"]):
        with im_projekt(projekt_ort(eintrag, i)):
            neu, gesagt = _projekt(eintrag)
        projekte.append(neu)
        saetze += [f"{projekt_ort(eintrag, i)}, {satz}" for satz in gesagt]
    return {**roh, "projekte": projekte}, saetze


def _projekt(roh: Any) -> Tuple[Any, List[str]]:
    """
    Ein Projekt von vor dem 2026-12-04 in der Form der Datenfassung 1, mit
    den Saetzen seiner Umbauten -- ``roh`` selbst, wo es keinen braucht.
    Setzt einer etwas ins gelesene Projekt ein, wird es einmal gelesen und
    neu geschrieben. Laesst es sich nicht lesen, bleibt es, wie die Umbauten
    es lassen: das Lesen der Mappe meldet den Fehler dann mit seinem Ort.
    """
    saetze: List[str] = []
    for umbau in (umrechnung_setzen, traeger_umbenennen, spannungen_als_faktoren,
                  richtungen_setzen):
        roh, gesagt = umbau(roh)
        saetze += gesagt
    roh, alte = gamma_w_heraus(roh)
    roh, waende = waende_heraus(roh)
    if not (alte or waende):
        return roh, saetze
    try:
        projekt = Projekt.aus_dict(roh)
    except ProjektFehler:
        return roh, saetze
    saetze += wasser_einsetzen(projekt, alte) + kern_einsetzen(projekt, waende)
    return projekt.als_dict(), saetze


#: Wohin ein Wert einer Datei von vor dem 2026-12-04 geht, wo nicht an
#: dieselbe Stelle -- fuer :attr:`~opencivil.projekt.datenfassung.Uebergang.verbleib`.
#: Ein einzelnes Projekt wird das erste der Mappe; die Werte, die die
#: Umbauten oben umrechnen oder weglassen, bleiben nicht, und ihre Saetze
#: sagen es; die Unterzuege einer Decke heissen Traeger, ihre Zaehlung U
#: wird die der Traeger.
VERBLEIB: Tuple[Tuple[str, Optional[str]], ...] = (
    (r"^(?!projekte\[)", "projekte[0]."),
    (r"\.(grundbrueche|pfaehle)\[\d+\]\.gamma_w$", None),
    (r"\.spannglieder\[\d+\]\.sigma_p(0|inf)$", None),
    (r"\.decken\[\d+\]\.unterzuege\[\d+\]\.kennung$", None),
    (r"\.decken\[\d+\]\.diagramme\[\d+\]\.schnitt$", None),
    (r"(\.decken\[\d+\]\.vergeben)\.U$", r"\1.T"),
    (r"(\.decken\[\d+\])\.unterzuege\[", r"\1.traeger["),
    (r"\.erdbeben\[\d+\]\.(waende\[|schwingzeit$)", None),
)
