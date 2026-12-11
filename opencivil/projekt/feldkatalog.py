"""
opencivil/projekt/feldkatalog.py -- die Felder, wie Masken, Zugang und Datenfassung sie sehen.

VERANTWORTUNG:
Aus den Merkmalen der Felder (:mod:`~opencivil.projekt.felder`) die Angaben
nach aussen: je Feld Einheit, Grenzen und ihre Saetze fuer die Masken
(:func:`feldangaben`); was jedes Feld haelt, fuer wer ohne Maske schreibt
(:func:`feldtypen`); was in einer Datei stehen darf, Pfad fuer Pfad, fuer
die Datenfassungen (:func:`dateiform`); welche Klassen unter einer
vorkommen, unter ihrem Namen im Katalog (:func:`eintragsklassen`,
:func:`katalogname`). Bis 2026-12-11 stand das in
:mod:`~opencivil.projekt.lesen`, und Katalog und Leser aenderten sich in
derselben Datei.
"""

from __future__ import annotations

import dataclasses
from typing import Any, Dict

from opencivil.projekt.felder import art_von, bereiche_der_felder, ist_wahl, typen_der_felder


def feldangaben(cls: type) -> Dict[str, Dict[str, Any]]:
    """
    Was die Oberflaeche je Feld eines Eintrags vom Kern wissen muss, fuer den
    Katalog: die Einheit, in der eine Zahl gemeint ist, wo sie liegen muss
    (``ueber``, ``ab``, ``bis``, ``unter`` wie :class:`~opencivil.core.bereich.Bereich`) und ob sie
    ganz sein muss. Hat das Feld Grenzen, dazu, was es sagt, wenn eine Zahl
    sie verletzt (``heisst``, ``verlangt``: «Dicke h» «muss grösser als null
    sein») -- das Feld weist sie mit dem Satz ab, der sonst beim Rechnen
    kaeme. Was eine Wahl annehmen kann, steht nicht hier: das sagen die
    Wahllisten des Katalogs, mit Beschriftung.

    Begrenzt ein Feld ein anderes
    (:attr:`~opencivil.core.bereich.Bereich.bis_feld`), steht das an beiden,
    mit dem Namen des anderen Feldes und dem Satz, den das Feld sagt:
    ``bis_feld`` bei α_min, in ``ab_felder`` bei α_max -- mit ``faktor``, wo
    die Grenze ein Vielfaches des anderen ist
    (:attr:`~opencivil.core.bereich.Bereich.bis_faktor`, beim anderen Feld
    sein Kehrwert), mit ``offen``, wo sie ausgeschlossen ist
    (:attr:`~opencivil.core.bereich.Bereich.bis_offen`). Ein Feld kann
    mehrere begrenzen: der Rippenabstand beide Breiten der Rippe. Ebenso
    ``quer_zu`` an beiden Feldern, mit dem kleinsten Abstand als Linien in
    Grad (:attr:`~opencivil.core.bereich.Bereich.quer_zu`, ``mindestens``).
    Die Zahl des anderen Feldes kennt erst die Maske.

    Nimmt ein Feld ein Material
    (:func:`~opencivil.projekt.materialfelder.materialfeld`), steht dort,
    welche Arten: ``stoffe`` -- und wirkt es nur manchmal, wann: ``wirkt``.
    Hat es ein Zeichen fuer eine enge Maske
    (:func:`~opencivil.projekt.felder.bereich`), steht es dort mit seinem
    Namen: ``zeichen``, ``heisst``. Fragt es den Kern, bevor es eine Zahl
    nimmt, steht dort ``fragt``.

    Haelt ein Feld je Material eine Wahl
    (:func:`~opencivil.projekt.felder.je_material`), steht dort, was ein
    Material ohne eigene waehlt: ``vorgabe`` -- und ist die Wahl begrenzt,
    was sie annehmen kann, in ihrer Folge: ``wahl``. Danach stellt die Maske
    die Rechenart je Beton, mit ihren Stellungen.

    Steht es am Feld, steht es einmal. Bis 2026-10-18 standen die Einheiten
    des Grundbruchs dreimal da -- am Feld, beim Bauen und in grundbruch.js --,
    und wichen zwei davon ab, galt eine Zahl still um 10³ anders.
    """
    typen = typen_der_felder(cls)
    bereiche = bereiche_der_felder(cls)
    angaben: Dict[str, Dict[str, Any]] = {}
    for f in dataclasses.fields(cls):
        b = bereiche.get(f.name)
        angabe = b.angabe() if b is not None else {}
        art, innen = art_von(typen.get(f.name))
        if (innen if art == "optional" else typen.get(f.name)) is int:
            angabe["ganz"] = True
        if "stoffe" in f.metadata:
            angabe["stoffe"] = list(f.metadata["stoffe"])
            if f.metadata["wirkt"] is not None:
                angabe["wirkt"] = f.metadata["wirkt"].als_liste()
        if "zeichen" in f.metadata:
            angabe.update(zeichen=f.metadata["zeichen"], heisst=b.heisst)
        if f.metadata.get("fragt"):
            angabe["fragt"] = True
        if "je_material" in f.metadata:
            angabe["vorgabe"] = f.metadata["je_material"]
            if "wahl" in f.metadata:
                angabe["wahl"] = [m.value for m in f.metadata["wahl"]]
        if angabe:
            angaben[f.name] = angabe
    for name, b in bereiche.items():
        if b.bis_feld is not None:
            hier, dort = b.gegen(bereiche[b.bis_feld])
            oben = {"feld": b.bis_feld, "satz": hier}
            unten = {"feld": name, "satz": dort}
            if b.bis_faktor != 1.0:
                oben["faktor"], unten["faktor"] = b.bis_faktor, 1.0 / b.bis_faktor
            if b.bis_offen:
                oben["offen"] = unten["offen"] = True
            angaben.setdefault(name, {})["bis_feld"] = oben
            angaben.setdefault(b.bis_feld, {}).setdefault("ab_felder", []).append(unten)
        if b.quer_zu is not None:
            feld, mindestens = b.quer_zu
            hier, dort = b.quer(bereiche[feld])
            angaben.setdefault(name, {})["quer_zu"] = {"feld": feld, "mindestens": mindestens, "satz": hier}
            angaben.setdefault(feld, {})["quer_zu"] = {"feld": name, "mindestens": mindestens, "satz": dort}
    return angaben


#: Wie ein Blatt in :func:`feldtypen` heisst, nach seinem Typ.
_BLAETTER = {bool: "ja/nein", int: "ganz", float: "zahl", str: "text"}


def feldtypen(cls: type) -> Dict[str, Dict[str, Any]]:
    """
    Was jedes Feld einer Klasse von Eintraegen haelt -- fuer wer ohne Maske
    schreibt, den MCP-Zugang (:mod:`opencivil.mcp`). ``art`` ist ``zahl``,
    ``ganz``, ``text``, ``ja/nein``, ``wahl`` (mit ``wahl``: was sie annehmen
    kann, :func:`~opencivil.projekt.felder.wahl_von`), ``eintrag`` (mit
    ``klasse``: ihr Name im Katalog, :func:`katalogname`), ``liste`` oder
    ``zuordnung`` (mit ``von``: was darin steht). ``leer``, wo statt eines
    Wertes auch keiner stehen darf;
    ``stoffe`` bei der Kennung eines Materials, welche Arten das Feld nimmt
    (:func:`~opencivil.projekt.materialfelder.materialfeld`). Einheit und
    Grenzen sagt :func:`feldangaben`.
    """
    typen = typen_der_felder(cls)
    return {f.name: _feldtyp(typen[f.name], f) for f in dataclasses.fields(cls)}


def _feldtyp(typ: Any, f: dataclasses.Field) -> Dict[str, Any]:
    art, innen = art_von(typ)
    if art == "optional":
        return {**_feldtyp(innen, f), "leer": True}
    if art in ("liste", "zuordnung"):
        return {"art": art, "von": _feldtyp(innen, f)}
    if art == "eintrag":
        return {"art": "eintrag", "klasse": katalogname(innen)}
    if ist_wahl(innen):
        return {"art": "wahl", "wahl": [m.value for m in f.metadata.get("wahl") or innen]}
    if "stoffe" in f.metadata:
        return {"art": "text", "stoffe": list(f.metadata["stoffe"])}
    return {"art": _BLAETTER.get(innen, "wert")}


#: Wie ein Pfad in :func:`dateiform` durch eine Liste und eine Zuordnung geht.
_WEG = {"optional": "", "liste": "[]", "zuordnung": "{}"}


def dateiform(cls: type, vor: str = "") -> Dict[str, Dict[str, Any]]:
    """
    Was in einer Datei unter einem Eintrag der Klasse ``cls`` stehen darf,
    Pfad fuer Pfad, vor jedem ``vor``: ``querschnitte[].h`` ist
    ``{"art": "zahl", "einheit": "mm"}``. Je Feld die Art wie bei
    :func:`feldtypen`, die Stellungen einer Wahl, die Einheit einer Zahl
    und, wo ein Feld je Material waehlt, was ein Material ohne eigene waehlt
    -- es steht nicht fuer jedes Material in der Datei. Nennt eine Klasse,
    was ihre Felder je Art annehmen (``wortschatz``, etwa
    :meth:`~opencivil.projekt.eintraege.MaterialEintrag.wortschatz`), steht
    es dort unter ``je_art``.

    Fuer die Datenfassungen (:mod:`~opencivil.projekt.datenfassung`): nicht
    dazu gehoeren Beschriftungen, Grenzen und die Vorgaben der Felder -- sie
    aendern nicht, was in einer Datei steht, die jedes Feld ausschreibt.
    """
    typen, bereiche = typen_der_felder(cls), bereiche_der_felder(cls)
    form: Dict[str, Dict[str, Any]] = {}
    for f in dataclasses.fields(cls):
        pfad = vor + f.name
        form[pfad] = angabe = _ohne_katalog(_feldtyp(typen[f.name], f))
        b = bereiche.get(f.name)
        if b is not None and b.einheit is not None and b.einheit.name not in ("", "-"):
            angabe["einheit"] = b.einheit.name
        if "je_material" in f.metadata:
            angabe["je_material"] = getattr(f.metadata["je_material"], "value",
                                            f.metadata["je_material"])
        art, innen = art_von(typen[f.name])
        while art in _WEG:
            pfad += _WEG[art]
            art, innen = art_von(innen)
        if art == "eintrag":
            form.update(dateiform(innen, pfad + "."))
    wortschatz = getattr(cls, "wortschatz", None)
    for feld, je_art in (wortschatz() if wortschatz else {}).items():
        form[vor + feld]["je_art"] = je_art
    return form


#: Was :func:`feldtypen` mehr sagt als :func:`dateiform`: wie eine Klasse im
#: Katalog heisst und welche Arten von Material ein Feld nimmt. Beides aendert
#: nicht, was in einer Datei steht.
_NUR_IM_KATALOG = ("klasse", "stoffe")


def _ohne_katalog(angabe: Dict[str, Any]) -> Dict[str, Any]:
    """Eine Angabe von ``_feldtyp`` ohne :data:`_NUR_IM_KATALOG`, auch in dem, was darin steht."""
    return {k: _ohne_katalog(v) if k == "von" else v
            for k, v in angabe.items() if k not in _NUR_IM_KATALOG}


def katalogname(cls: type) -> str:
    """
    Wie eine Klasse von Eintraegen im Katalog der Oberflaeche heisst: ohne
    «Eintrag», klein -- ``grundbruch``, ``raumlinie``. Unter diesem Namen
    stehen ihre Feldangaben und ihre Vorlage.
    """
    return cls.__name__.removesuffix("Eintrag").lower()


def eintragsklassen(cls: type) -> Dict[str, type]:
    """
    Jede Klasse von Eintraegen, die unter ``cls`` vorkommt, ``cls`` zuerst,
    unter ihrem Namen im Katalog (:func:`katalogname`): ``grundbruch``,
    ``schicht``, ``kombination`` -- so heissen dort ihre Feldangaben, ihre
    Vorlage und ihre Vorgaben. Gefunden auf dem Weg, auf dem
    :func:`~opencivil.projekt.lesen.lesen` eine Datei ablaeuft: durch
    Felder, Listen, Zuordnungen und Optionale. Bis 2026-12-11 gab es dazu in
    ``web/api.py`` ein ``klassen()``, das dieselbe Liste nach Namen ordnete.
    """
    gefunden: Dict[str, type] = {}

    def durch(k: type) -> None:
        name = katalogname(k)
        if gefunden.get(name) is k:
            return
        if name in gefunden:
            raise ValueError(f"Zwei Klassen von Eintraegen hiessen im Katalog «{name}».")
        gefunden[name] = k
        typen = typen_der_felder(k)
        for f in dataclasses.fields(k):
            art, innen = art_von(typen[f.name])
            while art in ("optional", "liste", "zuordnung"):
                art, innen = art_von(innen)
            if art == "eintrag":
                durch(innen)

    durch(cls)
    return gefunden
