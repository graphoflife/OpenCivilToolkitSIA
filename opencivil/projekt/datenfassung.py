"""
opencivil/projekt/datenfassung.py -- in welcher Form eine Datei gespeichert ist, und wie eine aeltere in die heutige kommt.

VERANTWORTUNG:
Eine gespeicherte Mappe traegt die Nummer ihrer Form, ihre Datenfassung:
``{"datenfassung": 1, "projekte": [...]}``. Aendert sich, wie gespeichert
wird -- ein Feld kommt dazu oder heisst anders, eine Zahl wird eine Wahl
--, steigt die Nummer, und ein Uebergang bringt eine Datei der vorigen Form
in die neue (:data:`UEBERGAENGE`). :func:`hochbringen` nimmt eine Datei so
Schritt fuer Schritt bis heute. Jeder Schritt sagt in Saetzen, was er
angepasst hat, und deutet keine Zahl um. Eine Datei aus einer neueren
Fassung des Werkzeugs geht nicht auf (:func:`datenfassung_von`).

Seit 2026-12-04: das Werkzeug ist kein Prototyp mehr, bei dem alte
Speicherstaende nicht weiter gehen muessen (Benutzer, 2026-12-04; die Regel
galt seit 2026-10-11). Was davor gespeichert ist, traegt keine Nummer --
Datenfassung 0 --, und seit der Datenfassung 2 geht es nicht mehr auf
(Benutzer, 2026-12-17; :func:`ohne_nummer`).

EINE NEUE FORM, SCHRITT FUER SCHRITT:
1. ``tests/test_datenfassungen.py`` vergleicht die Form von heute
   (:func:`~opencivil.projekt.feldkatalog.dateiform`) mit der eingefrorenen
   ihrer Datenfassung und haelt an, wo sie abweicht.
2. Noch mit dem Code von vorher: ``werkzeug/werteabdruck.py --schreiben``.
3. Ein Uebergang kommt ans Ende von :data:`UEBERGAENGE`; ihre Zahl ist die
   Nummer (:data:`DATENFASSUNG`). Er arbeitet auf der rohen Datei und nimmt
   nichts vom Modell von heute -- sonst schriebe er spaeter eine neuere
   Form unter seiner Nummer.
4. ``werkzeug/werteabdruck.py --vergleichen``: die Zahlen der Dateien im
   Archiv bleiben.
5. ``python3 -m tests.test_datenfassungen --uebernehmen`` friert die neue
   Form ein, legt die Beispiele in ihr ins Archiv und haelt fest, wie die
   alten Dateien des Archivs nun aufgehen.

Auch eine andere Bedeutung bei gleicher Form zaehlt, etwa eine Zahl in
einer anderen Einheit: die Form kennt nur die Einheit, die ein Feld nennt.

NUR DER LETZTE UEBERGANG DARF MIT DEM CODE VON HEUTE LESEN:
Ein Uebergang, der mit dem Modell von heute liest, schreibt, was es
schreibt: mit einer neueren Datenfassung deren Form unter seiner Nummer.
Ein Test haelt darum an, sobald einer so liest
(:attr:`Uebergang.mit_heutigem_code`) und nicht der letzte ist. So las bis
2026-12-17 der Uebergang 0 → 1, der Leser, wie er bis 2026-12-04 alte
Dateien oeffnete (``frueher.py``). Vor der Datenfassung 2 entschied der
Benutzer, dass Dateien ohne Nummer nicht mehr aufgehen, statt ihn fuer die
Form von damals neu zu schreiben (Benutzer, 2026-12-17).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Optional, Tuple

from opencivil.core.sprache import T, aufgezaehlt, meldung_von
from opencivil.projekt.meldung import ProjektFehler, benannter_ort
from opencivil.projekt.uebergang_boden import VERBLEIB as BODEN_VERBLEIB
from opencivil.projekt.uebergang_boden import boden_als_material

#: Wohin ein Wert geht: je ein Muster fuer seinen Pfad und was an dessen
#: Stelle tritt, ``None``, wo er nicht bleibt (:attr:`Uebergang.verbleib`).
Verbleib = Tuple[Tuple[str, Optional[str]], ...]


@dataclass(frozen=True)
class Uebergang:
    """Der Schritt von einer Datenfassung zur naechsten."""

    schritt: Callable[[Any], Tuple[Any, List[str]]]
    """
    Nimmt eine Datei der vorigen Datenfassung, roh, und gibt sie in der
    neuen Form zurueck, mit Saetzen fuer den Benutzer, was er angepasst hat.
    Die Nummer setzt :func:`hochbringen`.
    """

    verbleib: Verbleib = ()
    """
    Wohin ein Wert der alten Datei geht, wo nicht an dieselbe Stelle: je ein
    Muster fuer seinen Pfad (``projekte[0].querschnitte[1].h``) und was an
    dessen Stelle tritt -- ``None``, wo der Schritt ihn umrechnet oder
    weglaesst; seine Saetze sagen es dann. Darueber wacht
    ``tests/test_datenfassungen.py``: jeder andere Wert steht danach noch da,
    und eine Zaehlung der Kennungen (``vergeben``) steigt hoechstens -- eine
    Kennung wird nie wieder vergeben.
    """

    mit_heutigem_code: bool = False
    """Ob er mit dem Modell von heute liest -- dann darf er nur der letzte sein (Dateikopf)."""

    def wohin(self, pfad: str) -> Optional[str]:
        """Wo der Wert an ``pfad`` nach dem Schritt steht -- ``None``, wo er nicht bleibt."""
        for muster, ersatz in self.verbleib:
            if re.search(muster, pfad):
                if ersatz is None:
                    return None
                pfad = re.sub(muster, ersatz, pfad)
        return pfad


def ohne_nummer(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang 0 → 1: eine Datei ohne Datenfassung geht nicht auf, und
    die Meldung sagt, wie doch (Benutzer, 2026-12-17). Ohne Nummer ist sie
    vor dem 2026-12-04 gespeichert -- auch ein einzelnes Projekt, wie bis
    2026-11-20 -- oder keine Datei des Werkzeugs. Was kein JSON-Objekt ist,
    laesst er durch: das sagt dann das Lesen.
    """
    if isinstance(roh, Mapping):
        raise ProjektFehler(T("Diese Datei trägt keine Datenfassung: sie ist vor dem 4. Dezember "
                              "2026 gespeichert, vor Fassung 1.0 des Werkzeugs, oder stammt "
                              "nicht von ihm. So alte Dateien öffnet es nicht mehr. Fassung 1.2 "
                              "öffnet sie noch: dort öffnen und speichern, dann geht sie auch "
                              "hier auf."))
    return roh, []


def lager_die_sich_bewegen(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang 1 → 2 (2026-12-17): eine Last an einem Knoten eines
    Balkensystems kann auch ein Lager sein, das sich verschiebt oder dreht
    (:class:`~opencivil.projekt.balkensystem.Knotenlastart`). Was es gab,
    bleibt, wie es ist.
    """
    return roh, []


def balkensysteme_analytisch(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang 2 → 3 (2026-12-17): ein Projekt hat eine neue Liste, die
    Balkensysteme analytisch
    (:class:`~opencivil.projekt.balkensystem_analytisch.BalkensystemAnalytischEintrag`).
    Einer alten Datei fehlt sie, und sie ist dann leer; was es gab, bleibt,
    wie es ist.
    """
    return roh, []


def streifen_und_momente(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang 4 → 5 (2026-12-18): Grundbruch und Setzung kennen den
    Streifen (``form``), der Grundbruch das oertliche Abscheren
    (``abscheren``) und je Kombination die Momente ``M_b`` und ``M_L``, aus
    denen er b' und L' und das Kippen rechnet. Eine alte Datei bekommt, was
    rechnet wie bisher -- das Rechteck, das allgemeine Abscheren und Momente
    0 --, ausdruecklich, damit eine spaetere Vorgabe nichts daran aendert.
    Fuer alle Grundbrueche der Datei ein Satz: b und L gelten, wie sie
    dastehen, auch wo dort b' und L' von Hand stehen, wie es die Hilfe bis
    dahin riet.
    """
    if not isinstance(roh, Mapping):
        return roh, []
    namen: List[str] = []
    projekte = []
    for projekt in roh.get("projekte", []):
        if isinstance(projekt, Mapping):
            projekt = dict(projekt)
            if isinstance(projekt.get("grundbrueche"), list):
                projekt["grundbrueche"] = [_grundbruch_mit_momenten(e, namen)
                                           if isinstance(e, Mapping) else e
                                           for e in projekt["grundbrueche"]]
            if isinstance(projekt.get("setzungen"), list):
                projekt["setzungen"] = [{**e, "form": "rechteck"} if isinstance(e, Mapping) else e
                                        for e in projekt["setzungen"]]
        projekte.append(projekt)
    saetze = [T("{n:Grundbruch|Grundbrüche} {namen}: neu stehen je Kombination die Momente M_b "
                "und M_L, auf 0 – aus ihnen rechnet das Werkzeug b' und L' und das Kippen. b "
                "und L gelten, wie sie dastehen, auch wo dort von Hand b' und L' stehen.",
                n=len(namen), namen=aufgezaehlt(namen))] if namen else []
    return {**roh, "projekte": projekte}, saetze


def _grundbruch_mit_momenten(eintrag: Mapping[str, Any], namen: List[str]) -> Dict[str, Any]:
    """Ein Grundbruch als Rechteck, allgemein abgeschert, jede Kombination ohne Moment."""
    neu = {**eintrag, "form": "rechteck", "abscheren": "allgemein"}
    if isinstance(eintrag.get("kombinationen"), list):
        neu["kombinationen"] = [{**k, "M_b": 0.0, "M_L": 0.0} if isinstance(k, Mapping) else k
                                for k in eintrag["kombinationen"]]
    name = eintrag.get("name")
    kennung = eintrag.get("kennung")
    if isinstance(name, str) and name.strip():
        namen.append(T("«{name}»", name=name))
    elif isinstance(kennung, str) and kennung:
        namen.append(kennung)
    return neu


def erddruecke(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur App Erddruck (2026-12-18): ein Projekt hat eine neue
    Liste, die Waende mit ihrem Erddruck
    (:class:`~opencivil.projekt.erddruck.ErddruckEintrag`). Einer alten
    Datei fehlt sie, und sie ist dann leer; was es gab, bleibt, wie es ist.
    """
    return roh, []


def fundamente(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Fundamenten (2026-12-18): ein Projekt hat zwei neue
    Listen, die Einzel- und die Streifenfundamente
    (:mod:`opencivil.projekt.fundament`). Einer alten Datei fehlen sie, und
    sie sind dann leer; was es gab, bleibt, wie es ist. Die Eintraege, die
    ein Fundament bindet, stehen in keiner Datei: sie entstehen beim Rechnen.
    """
    return roh, []


#: Was ein Fundament seit dem 2026-12-21 nicht mehr speichert.
_FUNDAMENT_WEG = ("endausbildung", "untergrund", "expositionsklasse", "A_E", "b_E")

#: Die Woerter der Fundamente im Satz: «Einzelfundament 'F1'».
_FUNDAMENTE = {"einzelfundamente": T("Einzelfundament"),
               "streifenfundamente": T("Streifenfundament")}


def fundamente_gewaehlt(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang 7 → 8 (2026-12-21): am Fundament ist gewaehlt, was ein
    Nachweis war (Benutzer, 2026-12-21). Wie die Staebe enden, waehlt die
    Rechnung; Untergrund und Expositionsklasse fragten nach der Ueberdeckung,
    die nun eine Eingabe ist; durch die Bodenplatte geht die Pressung unter
    der Sohle statt der ueber eine Einzugsflaeche oder -breite. Diese
    Felder fallen weg. Dazu eine Bedeutung: in einer Bodenplatte liegt im
    Gebaeude kein Boden ueber dem Fundament -- am Streifen mit der Platte
    auf einer Seite zaehlt die Auflast nur noch ausserhalb der Wand, sonst
    nicht mehr. Je Gruppe ein Satz mit den Namen.
    """
    if not isinstance(roh, Mapping):
        return roh, []
    weg: List[str] = []
    platte: List[str] = []
    ohne_auflast: List[str] = []
    aussen: List[str] = []
    projekte = []
    for projekt in roh.get("projekte", []):
        if isinstance(projekt, Mapping):
            projekt = dict(projekt)
            for liste in _FUNDAMENTE:
                if isinstance(projekt.get(liste), list):
                    projekt[liste] = [_fundament_gewaehlt(liste, e, weg, platte, ohne_auflast, aussen)
                                      if isinstance(e, Mapping) else e
                                      for e in projekt[liste]]
        projekte.append(projekt)
    saetze = []
    if weg:
        saetze.append(T("{namen}: Wie die Stäbe am Rand enden, wählt jetzt die Rechnung, so dass "
                        "sie f_yd verankern. Untergrund und Expositionsklasse sind keine Wahl "
                        "mehr: Die Überdeckung bleibt, wie sie steht, und die Hilfe an ihrem Feld "
                        "sagt, welche die Norm verlangt.", namen=aufgezaehlt(weg)))
    if platte:
        saetze.append(T("{namen}: Durch den Schnitt der Bodenplatte geht jetzt, was die Pressung "
                        "unter der Sohle ausserhalb von ihm trägt; Einzugsfläche und Einzugsbreite "
                        "gibt es nicht mehr.", namen=aufgezaehlt(platte)))
    if ohne_auflast:
        saetze.append(T("{namen}: In der Bodenplatte liegt über dem Fundament kein Boden: Die "
                        "Auflast h_A zählt nicht mehr.", namen=aufgezaehlt(ohne_auflast)))
    if aussen:
        saetze.append(T("{namen}: Die Auflast h_A liegt jetzt nur ausserhalb der Aussenwand, auf "
                        "der Seite ohne Platte.", namen=aufgezaehlt(aussen)))
    return {**roh, "projekte": projekte}, saetze


def _fundament_gewaehlt(liste: str, eintrag: Mapping[str, Any], weg: List[str],
                        platte: List[str], ohne_auflast: List[str],
                        aussen: List[str]) -> Dict[str, Any]:
    """Ein Fundament der Liste ``liste`` ohne die Felder, die wegfallen -- und in welche Saetze es gehoert."""
    wo = benannter_ort(_FUNDAMENTE[liste], eintrag)
    if any(k in eintrag for k in _FUNDAMENT_WEG):
        weg.append(wo)
    if eintrag.get("form") == "vertiefung":
        platte.append(wo)
        h_A = eintrag.get("h_A", 0.0)
        if isinstance(h_A, (int, float)) and h_A > 0.0:
            einseitig = liste == "streifenfundamente" and eintrag.get("plattenseiten") == "eine"
            (aussen if einseitig else ohne_auflast).append(wo)
    return {k: v for k, v in eintrag.items() if k not in _FUNDAMENT_WEG}


#: Wohin die Felder gehen, die ein Fundament seit Datenfassung 8 nicht mehr hat: nirgends.
FUNDAMENT_VERBLEIB = (
    (r"\.(einzel|streifen)fundamente\[\d+\]\.(" + "|".join(_FUNDAMENT_WEG) + r")$", None),
)


def schnee_und_wind(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur App Schnee und Wind (2026-12-22): ein Projekt hat eine
    neue Liste, die Gebaeude mit ihren Lasten
    (:class:`~opencivil.projekt.schnee_wind.SchneeWindEintrag`). Einer alten
    Datei fehlt sie, und sie ist dann leer; was es gab, bleibt, wie es ist.
    """
    return roh, []


def gebaeude_im_wind(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Wind in der App Schnee und Wind (2026-12-22): ein
    Gebaeude hat neu eine Hoehe, einen Staudruck, ein Gelaende und die Wahl
    seiner Beiwerte. Eine alte Datei kennt seine Hoehe nicht -- darum bleibt
    dort der Wind weg, bis ihn jemand einschaltet, und der Schnee steht da
    wie vorher.
    """
    if not isinstance(roh, Mapping):
        return roh, []
    namen: List[str] = []
    projekte = []
    for projekt in roh.get("projekte", []):
        if isinstance(projekt, Mapping) and isinstance(projekt.get("schnee_wind"), list):
            namen += [benannter_ort(T("Schnee und Wind"), e) for e in projekt["schnee_wind"]
                      if isinstance(e, Mapping)]
            projekt = {**projekt, "schnee_wind": [
                {**e, "wind": "ohne"} if isinstance(e, Mapping) else e
                for e in projekt["schnee_wind"]]}
        projekte.append(projekt)
    if not namen:
        return {**roh, "projekte": projekte}, []
    return {**roh, "projekte": projekte}, [T(
        "{namen}: Die App rechnet jetzt auch die Windlast. Hier ist sie ausgeschaltet, denn die "
        "Höhe des Gebäudes stand nicht in der Datei.", namen=aufgezaehlt(namen))]


def lasten_mit_herkunft(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Lasten aus Schnee und Wind (2026-12-22): eine
    Linienlast eines Balkensystems und eine Flaechenlast einer Decke sagen
    neu, woher ihr Wert kommt. Einer alten fehlt das Feld, und ohne es gilt
    ihre Zahl, von Hand, wie vorher.
    """
    return roh, []


def stuetzmauern(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur App Stützmauer (2026-12-22): ein Projekt hat eine neue
    Liste, die Stützmauern mit ihrem Boden
    (:class:`~opencivil.projekt.stuetzmauer.StuetzmauerEintrag`). Einer alten
    Datei fehlt sie, und sie ist dann leer; was es gab, bleibt, wie es ist.
    """
    return roh, []


#: Womit eine Stuetzmauer von vor ihrer Bewehrung bewehrt ist: die Vorgaben vom 2026-12-22.
_BEWEHRUNG_DER_MAUER = {
    "c_W": 40.0, "c_o": 40.0, "c_u": 50.0, "phi_wh": 18.0, "s_wh": 150.0, "phi_wv": 14.0,
    "s_wv": 150.0, "phi_po": 18.0, "s_po": 150.0, "phi_pu": 14.0, "s_pu": 150.0, "phi_l": 14.0,
    "s_l": 150.0, "laengs": "innen", "rissanforderung": "normal", "D_max": 32.0}


def bewehrte_stuetzmauern(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur Bewehrung der Stuetzmauer (2026-12-22): eine Mauer hat
    neu einen Betonstahl, ihre Bewehrung und das Groesstkorn, und der Beton
    wird nachgewiesen. Einer alten fehlen sie: sie bekommt den ersten
    Betonstahl ihres Projekts und die Vorgaben, und ein Satz sagt es. Am Baugrund rechnet sie wie vorher.
    """
    if not isinstance(roh, Mapping):
        return roh, []
    namen: List[str] = []
    projekte = []
    for projekt in roh.get("projekte", []):
        if isinstance(projekt, Mapping) and isinstance(projekt.get("stuetzmauern"), list):
            namen += [benannter_ort(T("Stützmauer"), e) for e in projekt["stuetzmauern"]
                      if isinstance(e, Mapping)]
            stahl = next((m["kennung"] for m in projekt.get("materialien", [])
                          if m.get("art") == "betonstahl"), "")
            projekt = {**projekt, "stuetzmauern": [
                {**_BEWEHRUNG_DER_MAUER, "stahl": stahl, **e} if isinstance(e, Mapping) else e
                for e in projekt["stuetzmauern"]]}
        projekte.append(projekt)
    if not namen:
        return {**roh, "projekte": projekte}, []
    return {**roh, "projekte": projekte}, [T(
        "{namen}: Die App weist jetzt auch den Beton nach. Die Bewehrung stand nicht in der "
        "Datei; hier steht eine übliche, bitte anpassen.", namen=aufgezaehlt(namen))]


#: Was eine Mauer von vor der Schwergewichtsmauer bekommt: ihre Bauart und deren Vorgaben.
_BAUART_DER_MAUER = {"bauart": "winkel", "a_V": 1.8, "a_H": 0.6, "fuge": "glatt"}


def bauart_der_stuetzmauern(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur Schwergewichtsmauer (2026-12-22): eine Mauer hat neu
    eine Bauart, die Ausladungen der Schwergewichtsmauer und die Rauheit
    ihrer Fugen. Jede alte ist eine Winkelstuetzmauer und rechnet wie vorher;
    zu sagen gibt es nichts.
    """
    if not isinstance(roh, Mapping):
        return roh, []
    return {**roh, "projekte": [
        {**p, "stuetzmauern": [{**_BAUART_DER_MAUER, **e} if isinstance(e, Mapping) else e
                               for e in p["stuetzmauern"]]}
        if isinstance(p, Mapping) and isinstance(p.get("stuetzmauern"), list) else p
        for p in roh.get("projekte", [])]}, []


#: Je Liste eines Projekts, deren Kombinationen neu sagen, wofuer sie gelten, wie ein Eintrag heisst.
_MIT_ART = {"balkensysteme": T("Balkensystem"), "balkensysteme3d": T("3D-Balkensystem"),
            "decken": T("Decke")}


def art_der_kombinationen(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Kombinationen, die sich selbst bilden (2026-12-22):
    ein Lastfall sagt neu, welche Einwirkung er ist, und ein Bauteil, ob sich
    seine Kombinationen selbst bilden. Einer alten Datei fehlt beides: dort
    bleiben alle von Hand, und sie rechnet wie vorher. Eine Kombination eines
    Balkensystems oder einer Decke sagt neu, wofuer sie gilt; das folgt aus
    ihren Beiwerten -- hoechstens 1.0 und einer davon genau 1.0 heisst
    Gebrauch, seltene Lastfaelle --, und ein Satz sagt es. Hat ein Bauteil
    nur solche, bleiben sie Tragsicherheit: seine Lasten sind dann oft schon
    Bemessungswerte, und als Gebrauch fielen sie aus den Nachweisen der
    Querschnittsanalyse (:func:`stellen_nach_art`).
    """
    if not isinstance(roh, Mapping):
        return roh, []
    namen: List[str] = []

    def mit_art(k: Any) -> Any:
        werte = [w for w in k.get("faktoren", {}).values() if w] if isinstance(k, Mapping) else []
        return {**k, "art": "selten"} if werte and max(werte) == 1.0 and min(werte) > 0.0 else k

    def eintrag(e: Any, was: str) -> Any:
        if not isinstance(e, Mapping) or not isinstance(e.get("kombinationen"), list):
            return e
        neu = [mit_art(k) for k in e["kombinationen"]]
        if neu == e["kombinationen"] or all(k.get("art") == "selten" for k in neu
                                            if isinstance(k, Mapping)):
            return e
        namen.append(benannter_ort(was, e))
        return {**e, "kombinationen": neu}

    projekte = [{**p, **{liste: [eintrag(e, was) for e in p[liste]] for liste, was in _MIT_ART.items()
                         if isinstance(p.get(liste), list)}} if isinstance(p, Mapping) else p
                for p in roh.get("projekte", [])]
    if not namen:
        return {**roh, "projekte": projekte}, []
    return {**roh, "projekte": projekte}, [T(
        "{namen}: Eine Kombination sagt jetzt, wofür sie gilt. Die mit Beiwerten bis 1.0 stehen "
        "unter Gebrauch, selten, die übrigen unter Tragsicherheit. Die Beiwerte bleiben.",
        namen=aufgezaehlt(namen))]


def eigene_umhuellende(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Umhuellenden (2026-12-22): ein Diagramm eines
    Balkensystems nennt neu die Kombinationen einer Umhuellenden aus eigener
    Wahl. Einer alten Datei fehlt die Wahl, und keines ihrer Diagramme zeigt
    eine Umhuellende.
    """
    return roh, []


def stellen_nach_art(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Stellen je Art der Kombination (2026-12-22): eine
    Querschnittsanalyse nimmt aus ihrem Balkensystem als Lastfaelle nur noch
    die Kombinationen der Tragsicherheit; bis dahin war jede einer. An der
    Form aendert sich nichts. Ein Satz nennt die Analysen, deren System
    Kombinationen des Gebrauchs hat.
    """
    if not isinstance(roh, Mapping):
        return roh, []
    namen: List[str] = []
    for p in roh.get("projekte", []):
        if not isinstance(p, Mapping):
            continue
        mit_gebrauch = {
            s.get("kennung") for liste in ("balkensysteme", "balkensysteme3d")
            for s in p.get(liste) or [] if isinstance(s, Mapping)
            and (s.get("automatisch") or any(k.get("art", "tragsicherheit") != "tragsicherheit"
                                             for k in s.get("kombinationen") or []))}
        namen += [benannter_ort(T("Querschnittsanalyse"), a)
                  for a in p.get("querschnittsanalysen") or [] if isinstance(a, Mapping)
                  and (a.get("aus_system") or {}).get("system") in mit_gebrauch]
    if not namen:
        return roh, []
    return roh, [T(
        "{namen}: Aus dem Balkensystem kommen als Lastfälle nur noch die Kombinationen der "
        "Tragsicherheit. Häufige und quasi-ständige gehen in die Stahlspannungen, seltene in "
        "keinen Nachweis des Querschnitts. Bisher galt jede als Tragsicherheit.",
        namen=aufgezaehlt(namen))]


def verbindungen(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur App Verbindungen (2026-12-22): ein Projekt hat eine
    neue Liste (:class:`~opencivil.projekt.verbindung.VerbindungEintrag`).
    Einer alten Datei fehlt sie, und sie ist dann leer; was es gab, bleibt,
    wie es ist.
    """
    return roh, []


def verbindungen_nach_art(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Schlitzblech (2026-12-23): eine Verbindung hat eine
    zweite Art, mit ihrem Holz und einem eigenen Teil fuer ihre Masse, eine
    Kombination dazu ein Moment und ob sie stossartig ist. Einer alten Datei
    fehlen sie: ihre Verbindungen bleiben Fahnenbleche ohne Moment.
    """
    return roh, []


def verbindungen_auf_beton(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Stuetzenfuss (2026-12-23): eine Verbindung hat eine
    dritte Art, mit dem Stahl der Stuetze, dem Beton und einem eigenen Teil
    fuer ihre Masse. Einer alten Datei fehlen sie: ihre Verbindungen bleiben,
    was sie sind.
    """
    return roh, []


def verbindungen_vom_stabende(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Kraeften vom Stabende (2026-12-23): eine Verbindung
    kann Kombinationen aus einem Balkensystem nehmen. Einer alten Datei fehlt
    die Wahl: ihre Verbindungen haben kein System und rechnen wie bisher.
    """
    return roh, []


def staebe_an_knotenblechen(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Stab an einem Knotenblech (2026-12-23): eine Verbindung
    hat eine vierte Art, mit dem Stahl des Stabs und einem eigenen Teil fuer
    ihre Masse. Einer alten Datei fehlen sie: ihre Verbindungen bleiben, was
    sie sind.
    """
    return roh, []


def kurze_stirnplatten(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur kurzen Stirnplatte (2026-12-23): eine Verbindung hat
    eine fuenfte Art, mit einem eigenen Teil fuer ihre Masse. Einer alten Datei
    fehlt er: ihre Verbindungen bleiben, was sie sind.
    """
    return roh, []


def ausgeklinkte_traeger(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum ausgeklinkten Traeger (2026-12-23): Fahnenblech und
    Stirnplatte haben einen Teil fuer das Ende des Traegers. Einer alten
    Datei fehlt er: ihre Traeger sind nicht ausgeklinkt, wie bisher.
    """
    return roh, []


def winkelanschluesse(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Winkelanschluss (2026-12-23): eine Verbindung hat einen
    Teil fuer ihn mehr. Einer alten Datei fehlt er, und gebraucht wird er
    erst, wenn man diese Art waehlt.
    """
    return roh, []


def bleche_aussen(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Blechen aussen am Holz (2026-12-24): eine Verbindung
    hat einen Teil fuer sie mehr, der einer alten Datei fehlt wie dem
    Winkelanschluss der seine.
    """
    return roh, []


def laschenstoesse(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Laschenstoss (2026-12-24): eine Verbindung hat einen
    Teil fuer ihn und ein zweites Holz mehr. Einer alten Datei fehlen beide,
    und gebraucht werden sie erst, wenn man diese Art waehlt.
    """
    return roh, []


def gekreuzte_hoelzer(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den gekreuzten Hoelzern (2026-12-24): eine Verbindung hat
    einen Teil fuer sie mehr, der einer alten Datei fehlt.
    """
    return roh, []


def druckstoesse(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu Stuetze auf Schwelle und Traegerauflager (2026-12-24):
    eine Verbindung hat fuer beide einen Teil mehr. Einer alten Datei fehlen
    sie, und gebraucht werden sie erst, wenn man eine der Arten waehlt.
    """
    return roh, []


def versaetze(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Versatz (2026-12-24): eine Verbindung hat einen Teil fuer
    ihn mehr, der einer alten Datei fehlt.
    """
    return roh, []


def einspannung(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum eingespannten Stuetzenfuss (2026-12-24): eine Verbindung
    hat einen Teil fuer ihn mehr und den Betonstahl der Anker, die einer alten
    Datei fehlen.
    """
    return roh, []


def betonfugen(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu Betonierfuge und Bewehrungsanschluss (2026-12-25): eine
    Verbindung hat einen Teil fuer jede mehr und den Beton ueber der Fuge, die
    einer alten Datei fehlen.
    """
    return roh, []


def holz_auf_beton(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu Holzstuetze und Schwelle auf Beton (2026-12-25): eine
    Verbindung hat einen Teil fuer jede mehr, die einer alten Datei fehlen.
    """
    return roh, []


def rahmenknoten(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum geschweissten Rahmenknoten (2026-12-25): eine Verbindung
    hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def traegerstoss(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Traegerstoss mit Laschen (2026-12-25): eine Verbindung
    hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def stuetzenstoss(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Stuetzenstoss (2026-12-25): eine Verbindung hat einen Teil
    fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def vollgewindeschrauben(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den schraegen Vollgewindeschrauben (2026-12-25): eine
    Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def lochbleche(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den genagelten Lochblechen (2026-12-25): eine
    Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def genagelte_laschen(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den genagelten Laschen (2026-12-25): eine Verbindung hat
    einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def balkenschuhe(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Balkenschuhen (2026-12-25): eine Verbindung hat einen
    Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def winkelverbinder(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Winkelverbindern (2026-12-25): eine Verbindung hat
    einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def stahlauflager(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Traegern auf Beton (2026-12-25): eine Verbindung hat
    einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def konsole(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zu den Konsolen aus Beton (2026-12-25): eine Verbindung hat
    einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def betonauflager(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum ausgeklinkten Auflager aus Beton (2026-12-25): eine
    Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def ankerplatte(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zur Ankerplatte mit Kopfbolzen (2026-12-25): eine
    Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def koecher(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Koecher fuer eine vorgefertigte Stuetze (2026-12-25):
    eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def stahlknoten(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Stahlknoten, der mehrere Verbindungen zusammenfasst (2026-12-25):
    eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def rohranschluss(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum geschlitzten Rohr an einem Knotenblech (2026-12-25):
    eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


def fuss_unter_dem_knoten(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Stuetzenfuss, der seine Kraefte von einem Stahlknoten nimmt
    (2026-12-26): er hat einen Teil mehr, der einer alten Datei fehlt.
    """
    return roh, []


def freierknoten(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang zum Stahlknoten, den man selbst zusammensetzt (2026-12-26):
    eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.
    """
    return roh, []


#: Die Uebergaenge, der erste von Datenfassung 0 nach 1.
UEBERGAENGE: Tuple[Uebergang, ...] = (
    Uebergang(ohne_nummer),
    Uebergang(lager_die_sich_bewegen),
    Uebergang(balkensysteme_analytisch),
    Uebergang(boden_als_material, BODEN_VERBLEIB),
    Uebergang(streifen_und_momente),
    Uebergang(erddruecke),
    Uebergang(fundamente),
    Uebergang(fundamente_gewaehlt, FUNDAMENT_VERBLEIB),
    Uebergang(schnee_und_wind),
    Uebergang(gebaeude_im_wind),
    Uebergang(lasten_mit_herkunft),
    Uebergang(stuetzmauern),
    Uebergang(bewehrte_stuetzmauern),
    Uebergang(bauart_der_stuetzmauern),
    Uebergang(art_der_kombinationen),
    Uebergang(eigene_umhuellende),
    Uebergang(stellen_nach_art),
    Uebergang(verbindungen),
    Uebergang(verbindungen_nach_art),
    Uebergang(verbindungen_auf_beton),
    Uebergang(verbindungen_vom_stabende),
    Uebergang(staebe_an_knotenblechen),
    Uebergang(kurze_stirnplatten),
    Uebergang(ausgeklinkte_traeger),
    Uebergang(winkelanschluesse),
    Uebergang(bleche_aussen),
    Uebergang(laschenstoesse),
    Uebergang(gekreuzte_hoelzer),
    Uebergang(druckstoesse),
    Uebergang(versaetze),
    Uebergang(einspannung),
    Uebergang(betonfugen),
    Uebergang(holz_auf_beton),
    Uebergang(rahmenknoten),
    Uebergang(traegerstoss),
    Uebergang(stuetzenstoss),
    Uebergang(vollgewindeschrauben),
    Uebergang(lochbleche),
    Uebergang(genagelte_laschen),
    Uebergang(balkenschuhe),
    Uebergang(winkelverbinder),
    Uebergang(stahlauflager),
    Uebergang(konsole),
    Uebergang(betonauflager),
    Uebergang(ankerplatte),
    Uebergang(koecher),
    Uebergang(stahlknoten),
    Uebergang(rohranschluss),
    Uebergang(fuss_unter_dem_knoten),
    Uebergang(freierknoten),
)

#: Die Datenfassung von heute -- so viele Uebergaenge gibt es.
DATENFASSUNG = len(UEBERGAENGE)

#: Was ein Uebergang an einer Datei wirft, die so nie geschrieben wurde --
#: von Hand veraendert etwa, mit einer Liste, wo ein Text steht.
_UNERWARTET = (ArithmeticError, AttributeError, LookupError, TypeError, ValueError)


def angegebene_datenfassung(roh: Any) -> int:
    """
    Die Datenfassung, die eine Datei angibt, 0, wo keine dasteht -- auch eine
    neuere, als diese Fassung liest. Eine, die es nicht gibt, sagt ein
    :class:`ProjektFehler`.
    """
    if not isinstance(roh, Mapping) or "datenfassung" not in roh:
        return 0
    zahl = roh["datenfassung"]
    if not isinstance(zahl, int) or isinstance(zahl, bool) or zahl < 1:
        raise ProjektFehler(T("'datenfassung' ist eine ganze Zahl ab 1, nicht {zahl}.",
                              zahl=json.dumps(zahl, ensure_ascii=False)))
    return zahl


def datenfassung_von(roh: Any) -> int:
    """
    Die Datenfassung einer Datei, 0, wo keine dasteht. Eine aus einer
    neueren Fassung des Werkzeugs geht nicht auf: die Meldung sagt es.
    """
    zahl = angegebene_datenfassung(roh)
    if zahl > DATENFASSUNG:
        raise ProjektFehler(T("Diese Datei stammt aus einer neueren Fassung des Werkzeugs: sie "
                              "hat die Datenfassung {zahl}, diese Fassung liest bis "
                              "{DATENFASSUNG}. Bitte das Werkzeug aktualisieren.",
                              zahl=zahl, DATENFASSUNG=DATENFASSUNG))
    return zahl


def hochbringen(roh: Any) -> Tuple[Any, List[str]]:
    """
    ``roh`` in der Form von heute, dazu die Saetze der Uebergaenge, die es
    brauchte -- keine, wo die Datei schon so dasteht. Was keine Mappe ist,
    kommt, wie es ist: das sagt dann das Lesen. Scheitert ein Uebergang an
    einer Datei, die so nie geschrieben wurde, sagt es ein
    :class:`ProjektFehler` statt einer Ausnahme von Python.
    """
    angepasst: List[str] = []
    for nach in range(datenfassung_von(roh) + 1, DATENFASSUNG + 1):
        try:
            roh, saetze = UEBERGAENGE[nach - 1].schritt(roh)
        except _UNERWARTET as fehler:
            raise ProjektFehler(T("Die Datei lässt sich nicht in die Form von heute bringen: der "
                                  "Schritt von Datenfassung {von} zu {zu} scheitert an ihr "
                                  "({art}: {fehler}).", von=nach - 1, zu=nach,
                                  art=type(fehler).__name__,
                                  fehler=meldung_von(fehler))) from fehler
        if not isinstance(roh, Mapping):
            break
        roh = {**roh, "datenfassung": nach}
        angepasst += saetze
    return roh, angepasst
