"""
opencivil/projekt/lesen.py -- was in einer Projektdatei stehen darf, und wie es gelesen wird.

VERANTWORTUNG:
Ein Leser fuer jeden Eintrag (:func:`lesen`) und eine Pruefung fuer jedes
Feld (:func:`felder_pruefen`, :func:`inhalt_pruefen`), beide aus den Feldern
der Datenklassen: was ein Feld annehmen darf, steht an ihm selbst
(:mod:`~opencivil.projekt.felder`). Was nicht stimmt, meldet ein
:class:`~opencivil.projekt.meldung.ProjektFehler` mit seinem Ort. Was Masken
und Zugang ueber die Felder erfahren, sagt
:mod:`~opencivil.projekt.feldkatalog`. Bis 2026-12-11 stand das alles hier.

STRENG:
Gelesen wird, was dasteht, und nichts sonst. Ein Feld, das es nicht gibt, ein
Text statt einer Zahl, eine Wahl, die es nicht gibt -- jedes meldet sich, mit
dem Ort in der Datei und dem Wert. Umgedeutet wird nichts: ein unbekanntes
Feld ist meist ein Tippfehler, und ein still uebergangener Tippfehler rechnet
mit der Vorgabe statt mit der Zahl des Benutzers. Eine Datei in einer
aelteren Form liest der Leser nicht selbst: in die heutige bringen sie die
Uebergaenge ihrer Datenfassung (:mod:`~opencivil.projekt.datenfassung`), mit
einem Satz je Anpassung.

Eine genaue Zahl steht danach gekuerzt da, «0.25» als «1/4»
(:func:`~opencivil.algebra.text.gekuerzt`): dieselbe Zahl, einmal
geschrieben. Was sich nicht lesen laesst, bleibt, wie es dasteht, und
meldet sich vor dem Rechnen.

Was fehlt, bekommt die Vorgabe: die des Feldes -- und bei einem Eintrag, der
in einem Eintrag steht, die eines frischen an dieser Stelle. Die Rechenwahl
des Knickens rechnet ohne Angabe praezise, nicht von Hand wie eine Rechenwahl
fuer sich.

EINE TUER:
Dieselbe Pruefung laeuft vor jedem Rechnen ueber das ganze Projekt
(:meth:`~opencivil.projekt.projekt.Projekt.pruefen`). Was in Python gebaut
wurde, ohne Datei, geht durch dieselbe Tuer wie eine Datei: ein «festt» im
Linienlager meldet sich hier und wird nicht still zur Feder.

FORM BEIM LESEN, INHALT VOR DEM RECHNEN:
Beim Lesen zaehlt die Form: Typ, Wahl, Pflicht. Was erst das Rechnen braucht
-- der Bereich eines Feldes, eine Dicke groesser als null, die Regeln ueber
mehrere Felder (``regeln``) --, prueft :func:`inhalt_pruefen` vor jedem
Rechnen; das Material, auf das eine Platte zeigt, der Aufbau. Eine abgelegte
Platte mit h = 0 soll sich oeffnen und korrigieren lassen. Bis 2026-10-17
hielt eine negative Kriechzahl schon das Oeffnen auf, eine negative
Ueberdeckung erst das Rechnen.
"""

from __future__ import annotations

import copy
import dataclasses
import math
from typing import Any, Dict, Iterable, Iterator, Mapping

from opencivil.algebra.text import Unlesbar, bruch, gekuerzt
from opencivil.core.sprache import T
from opencivil.projekt.felder import (
    KEINE, Bruchfeld, art_von, bereiche_der_felder, im_ort, ist_wahl, typen_der_felder,
    vorgabe_von,
)
from opencivil.projekt.meldung import (
    ProjektFehler, element_ort, falsch_wenn, gebauter_ort, gemeldet, ort_unter, unbekanntes_feld,
)


# ===========================================================================
# Lesen
# ===========================================================================


def lesen(cls: type, roh: Any, wo: str, basis: Any = None) -> Any:
    """
    Ein Eintrag der Klasse ``cls`` aus ``roh``, einem Woerterbuch aus der Datei.

    ``wo`` nennt den Ort in Meldungen. ``basis`` ist der Eintrag, dessen Werte
    fuer fehlende Felder gelten -- ohne sie die Vorgaben der Klasse. Jeder
    gelesene Eintrag ist danach geprueft (:func:`felder_pruefen`).

    Aus Python darf ``roh`` auch schon ein Eintrag der Klasse sein, etwa ein
    Stichwort der Fassade: er bleibt, wie er ist, und wird ganz geprueft.
    """
    if isinstance(roh, cls):
        felder_pruefen(roh, wo)
        return roh
    if not isinstance(roh, Mapping):
        raise ProjektFehler(T("hier gehört ein Eintrag mit Feldern hin, nicht {gelesen}.",
                              gelesen=_zeigen(roh)), wo=wo)
    felder = {f.name: f for f in dataclasses.fields(cls) if f.init}
    for schluessel in roh:
        if schluessel not in felder:
            raise unbekanntes_feld(wo, schluessel, felder)
    typen = typen_der_felder(cls)
    werte: Dict[str, Any] = {}
    for name, f in felder.items():
        vorbild = getattr(basis, name) if basis is not None else vorgabe_von(f)
        if name in roh:
            werte[name] = _wert_lesen(roh[name], typen[name], wo, f, vorbild)
        elif vorbild is KEINE:
            raise ProjektFehler(T("das Feld '{name}' fehlt.", name=name), wo=wo)
        elif basis is not None:
            werte[name] = copy.deepcopy(vorbild)
    eintrag = cls(**werte)
    felder_pruefen(eintrag, wo, tief=False)
    return eintrag


def _wert_lesen(roh: Any, typ: Any, wo: str, f: dataclasses.Field, vorbild: Any) -> Any:
    """
    Ein Feld aus der Datei. Eintraege und Listen von Eintraegen werden
    gelesen; Zahlen bleiben, was sie sind -- nur eine ganze Zahl aus JSON wird
    dort, wo eine Zahl hingehoert, zur Gleitkommazahl, und eine ganze
    Gleitkommazahl dort, wo eine ganze Zahl hingehoert, zur ganzen. Ob der
    Wert passt, sagt danach :func:`felder_pruefen`.
    """
    art, innen = art_von(typ)
    if art == "optional":
        return None if roh is None else _wert_lesen(roh, innen, wo, f, vorbild)
    if art == "eintrag":
        basis = vorbild if isinstance(vorbild, innen) else None
        return lesen(innen, roh, ort_unter(wo, im_ort(f)), basis)
    if art == "liste":
        if not isinstance(roh, list):
            raise ProjektFehler(T("'{f.name}' muss eine Liste sein, nicht {gelesen}.",
                                  f=f, gelesen=_zeigen(roh)),
                                wo=wo)
        innere, _ = art_von(innen)
        if innere == "eintrag":
            return [lesen(innen, element, element_ort(element, innen, wo, f.name, i))
                    for i, element in enumerate(roh)]
        return [_zahl_lesen(element, innen) for element in roh]
    if art == "zuordnung":
        if not isinstance(roh, Mapping):
            raise ProjektFehler(T("'{f.name}' muss eine Zuordnung sein, nicht {gelesen}.",
                                  f=f, gelesen=_zeigen(roh)), wo=wo)
        return {schluessel: _zahl_lesen(wert, innen) for schluessel, wert in roh.items()}
    genau = f.metadata.get("bruch")
    if genau is not None and isinstance(roh, str):
        return _gekuerzt(roh, genau)
    return _zahl_lesen(roh, typ)


def _gekuerzt(text: str, feld: Bruchfeld) -> str:
    """
    Eine genaue Zahl gekuerzt (:func:`~opencivil.algebra.text.gekuerzt`) --
    was sich nicht lesen laesst, wie es dasteht: das meldet vor dem Rechnen
    :func:`_bruch_widersprueche`.
    """
    try:
        return gekuerzt(text, unendlich=feld.unendlich)
    except Unlesbar:
        return text


def _zahl_lesen(roh: Any, typ: Any) -> Any:
    """Eine Zahl, wie JSON sie bringt, in der Art des Feldes -- alles andere unveraendert."""
    if typ is float and type(roh) is int:
        return float(roh)
    if typ is int and type(roh) is float and roh.is_integer():
        return int(roh)
    return roh


# ===========================================================================
# Pruefen
# ===========================================================================


def felder_pruefen(eintrag: Any, wo: str, *, tief: bool = True) -> None:
    """
    Prueft die Form jedes Feldes eines Eintrags gegen das, was an ihm steht:
    Typ, Wahl, Pflicht. ``tief``: auch jeden Eintrag darin.
    """
    typen = typen_der_felder(type(eintrag))
    for f in dataclasses.fields(eintrag):
        _wert_pruefen(getattr(eintrag, f.name), typen[f.name], f, wo, tief)


def _wert_pruefen(wert: Any, typ: Any, f: dataclasses.Field, wo: str, tief: bool) -> None:
    art, innen = art_von(typ)
    if art == "optional":
        if wert is not None:
            _wert_pruefen(wert, innen, f, wo, tief)
        return
    if art == "eintrag":
        if not isinstance(wert, innen):
            raise ProjektFehler(f"'{f.name}' muss ein {innen.__name__} sein, "
                                f"nicht {_zeigen(wert)}.", wo=wo)
        if tief:
            felder_pruefen(wert, ort_unter(wo, im_ort(f)))
        return
    if art == "liste":
        if not isinstance(wert, list):
            raise ProjektFehler(T("'{f.name}' muss eine Liste sein, nicht {gelesen}.",
                                  f=f, gelesen=_zeigen(wert)),
                                wo=wo)
        innere, _ = art_von(innen)
        for i, element in enumerate(wert):
            if innere != "eintrag":
                _blatt_pruefen(element, innen, f, wo)
            elif not isinstance(element, innen):
                raise ProjektFehler(T("in '{f.name}' gehört ein {innen.__name__} hin, nicht "
                                      "{gelesen}.",
                                      f=f, innen=innen, gelesen=_zeigen(element)), wo=wo)
            elif tief:
                felder_pruefen(element, gebauter_ort(element, wo, f.name, i))
        return
    if art == "zuordnung":
        if not isinstance(wert, dict) or not all(isinstance(k, str) for k in wert):
            raise ProjektFehler(T("'{f.name}' muss eine Zuordnung sein, nicht {gelesen}.",
                                  f=f, gelesen=_zeigen(wert)), wo=wo)
        for schluessel, element in wert.items():
            _blatt_pruefen(element, innen, f, ort_unter(wo, f"{f.name} '{schluessel}'"))
        return
    _blatt_pruefen(wert, typ, f, wo)


def _nicht_moeglich(wert: Any, f: dataclasses.Field, moeglich: Any) -> str:
    """«'x' gibt es als 'art' nicht. Möglich sind: …» -- für eine Wahl."""
    return T("{wert} gibt es als '{f.name}' nicht. Möglich sind: {moeglich}.", wert=_zeigen(wert),
             f=f, moeglich=", ".join(str(m) for m in moeglich))


def _blatt_pruefen(wert: Any, typ: Any, f: dataclasses.Field, wo: str) -> None:
    """Ein Text, eine Zahl, ein Schalter, eine Wahl -- und was an seinem Feld steht."""
    if ist_wahl(typ):
        moeglich = f.metadata.get("wahl") or tuple(typ)
        if not isinstance(wert, typ) or wert not in moeglich:
            raise ProjektFehler(_nicht_moeglich(wert, f, moeglich), wo=wo)
        return
    if typ is str:
        if not isinstance(wert, str):
            raise ProjektFehler(T("'{f.name}' muss ein Text sein, nicht {gelesen}.",
                                  f=f, gelesen=_zeigen(wert)),
                                wo=wo)
        if not wert and vorgabe_von(f) is KEINE and not _ist_name(f):
            raise ProjektFehler(f"'{f.name}' darf nicht leer sein.", wo=wo)
    elif typ is bool:
        if not isinstance(wert, bool):
            raise ProjektFehler(T("'{f.name}' ist ein Schalter, true oder false – nicht "
                                  "{gelesen}.", f=f, gelesen=_zeigen(wert)), wo=wo)
    elif typ is int:
        if isinstance(wert, float) and math.isfinite(wert) and "bereich" in f.metadata:
            raise ProjektFehler(f.metadata["bereich"].grund_ganz(wert), wo=wo)
        if isinstance(wert, bool) or not isinstance(wert, int):
            raise ProjektFehler(T("'{f.name}' muss eine ganze Zahl sein, nicht {gelesen}.",
                                  f=f, gelesen=_zeigen(wert)), wo=wo)
    elif typ is float:
        if isinstance(wert, bool) or not isinstance(wert, (int, float)) \
                or not math.isfinite(wert):
            raise ProjektFehler(T("'{f.name}' muss eine Zahl sein, nicht {gelesen}.",
                                  f=f, gelesen=_zeigen(wert)),
                                wo=wo)
    moeglich = f.metadata.get("wahl")
    if moeglich is not None and wert not in moeglich:
        raise ProjektFehler(_nicht_moeglich(wert, f, moeglich), wo=wo)


def inhalt_pruefen(eintrag: Any, wo: str, ohne: Iterable[str] = ()) -> None:
    """
    Haelt beim ersten der :func:`widersprueche` an -- die anderen rechnet es
    gar nicht erst.
    """
    for fehler in widersprueche(eintrag, wo, ohne):
        raise fehler


def widersprueche(eintrag: Any, wo: str, ohne: Iterable[str] = ()) -> Iterator[ProjektFehler]:
    """
    Was erst das Rechnen braucht -- nach der Form, vor jedem Rechnen, je
    Grund ein Fehler:
    jede Zahl gegen ihren Bereich (:func:`~opencivil.projekt.felder.bereich`)
    -- eine Liste davon mit mindestens einer --, jeden Eintrag darin ebenso,
    jede gegen das Feld, das sie begrenzt
    (:attr:`~opencivil.core.bereich.Bereich.bis_feld`,
    :attr:`~opencivil.core.bereich.Bereich.quer_zu`), und danach die Namen
    seiner Faelle (``fallnamen()``) und die Regeln des Eintrags ueber mehrere
    Felder, ``regeln(wo)``. Die Form ist da schon geprueft: ein Eintrag
    steht, wo einer hingehoert, eine Zahl, wo eine Zahl hingehoert. Die
    Felder in ``ohne`` prueft, wer sie einzeln prueft -- der Aufbau jedes
    Material und jedes Bauteil fuer sich
    (:func:`~opencivil.projekt.aufbau.aufbauen`).

    Zuerst der Name, wo einer Pflicht ist (:func:`_ist_name`): leer oder nur
    Leerzeichen sagt «noch kein Name», wie das Namensfeld ihn abweist.

    Jeder Grund, nicht nur der erste: hinter einem Widerspruch, der schon
    dastand, saehe sonst keiner einen neuen (``eintrag_pruefen`` im Dienst).
    Bis 2026-12-11 hielt die Pruefung beim ersten an.
    """
    if any(_ist_name(f) for f in dataclasses.fields(eintrag)) and not eintrag.name.strip():
        yield ProjektFehler(T("noch kein Name."), wo=wo)
    bereiche = bereiche_der_felder(type(eintrag))
    for f in dataclasses.fields(eintrag):
        if f.name in ohne:
            continue
        wert = getattr(eintrag, f.name)
        bereich_ = f.metadata.get("bereich")
        teile = wert if isinstance(wert, list) else [wert]
        if bereich_ is not None and not teile:
            yield ProjektFehler(T("{bereich_.heisst}: noch keine Zahl – es braucht mindestens "
                                  "eine.", bereich_=bereich_), wo=wo)
        for i, teil in enumerate(teile):
            if dataclasses.is_dataclass(teil):
                yield from widersprueche(teil, gebauter_ort(teil, wo, f.name, i) if teile is wert
                                         else ort_unter(wo, im_ort(f)))
            elif bereich_ is not None and teil is not None:
                yield from falsch_wenn(bereich_.grund(teil), wo)
        if bereich_ is not None and bereich_.bis_feld is not None:
            yield from falsch_wenn(bereich_.grund_gegen(wert, bereiche[bereich_.bis_feld],
                                                        getattr(eintrag, bereich_.bis_feld)), wo)
        if bereich_ is not None and bereich_.quer_zu is not None:
            feld = bereich_.quer_zu[0]
            quer = bereich_.grund_quer(wert, bereiche[feld], getattr(eintrag, feld))
            yield from falsch_wenn(quer, wo)
        bruch_ = f.metadata.get("bruch")
        if bruch_ is not None and wert is not None:
            yield from _bruch_widersprueche(bruch_, wert, wo)
    for liste in eintrag.fallnamen():
        yield from liste.widersprueche(wo)
    yield from eintrag.regeln(wo)


def _bruch_widersprueche(feld: Bruchfeld, text: str, wo: str) -> Iterator[ProjektFehler]:
    """
    Was an einer genauen Zahl nicht geht (:func:`~opencivil.projekt.felder.bruchfeld`):
    leer fehlt sie nur -- grau --, was dasteht und sich nicht lesen laesst,
    ist falsch, ebenso eine Zahl ausserhalb ihres Bereichs. Die Meldung
    nennt sie, wie sie dasteht: «-1/3», nicht -0.333333.
    """
    try:
        wert = bruch(text, unendlich=feld.unendlich)
    except Unlesbar as fehler:
        yield ProjektFehler(gemeldet(feld.heisst, fehler.grund), wo=wo, falsch=bool(text.strip()))
        return
    if wert is not None:
        yield from falsch_wenn(feld.bereich.grund(wert, text.strip()), wo)


def _ist_name(f: dataclasses.Field) -> bool:
    """
    Ob ein Feld der Name seines Eintrags ist, ohne Vorgabe. Leer haelt er
    nicht schon das Lesen auf, sondern erst das Rechnen seines Bauteils
    (:func:`inhalt_pruefen`): bis 2026-11-19 liess ein leerer Fallname aus
    einer bearbeiteten Datei das ganze Projekt nicht mehr oeffnen (Benutzer:
    nur seine Platte oder Analyse rechnet nicht).
    """
    return f.name == "name" and vorgabe_von(f) is KEINE


def _zeigen(wert: Any) -> str:
    """Ein Wert, wie er in einer Meldung steht -- ein Text in Anfuehrungszeichen."""
    if isinstance(wert, str):
        return f"'{wert}'"
    if isinstance(wert, Mapping):
        return "ein Eintrag mit Feldern"
    if isinstance(wert, list):
        return "eine Liste"
    return repr(wert)
