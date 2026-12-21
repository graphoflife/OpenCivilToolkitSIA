"""
opencivil/web/zeichengeometrie.py -- die Zeichnung einer Querschnittsanalyse, wie der Kern sie sieht.

VERANTWORTUNG:
Was das Zeichenfenster einer Querschnittsanalyse vom Kern ueber ihre
Zeichnung erfaehrt (Anfrage ``geometrie``): jede Meldung am Element, das sie
betrifft, die Staebe einer Linie mit ihrer tatsaechlichen Teilung, die
Lage in der Ueberdeckung, der Schwerpunkt, die Zellen der Schubwaende, je
Spannglied seine Werte, je Stahlprofil sein Umriss, je
Blechverbunddecke ihr Beton und ihr Blech und je Schnitt, was er abtrennt.
Gerechnet wird nur Geometrie -- und die Spannkraft, aus derselben
Herleitung wie im Bericht.
Schnell genug fuer jede Aenderung.

Bis 2026-11-26 stand das in ``web/api.py``; mit den Spanngliedern
waere die Datei ueber tausend Zeilen gewachsen.

EINHEITEN:
Wie die Zeichnung: Lagen und Masse in mm, Flaechen in mm², Spannungen in
N/mm², die Vordehnung in Promille, Kraefte in kN.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Mapping, NamedTuple, Optional, Sequence, Tuple

from opencivil.core.protokoll import Abschnitt
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.sprache import T, verbunden
from opencivil.material.basis import Baustoff, Baustoffart
from opencivil.projekt.aufbau.kern import baustoff_im_werk, materialgrund
from opencivil.projekt.aufbau.querschnittsanalyse import ohne_analysen, ohne_nachweise
from opencivil.projekt.blechdecken import BlechdeckeEintrag
from opencivil.projekt.materialfelder import stoffe_des_felds
from opencivil.projekt.qa_elemente import SchubwandEintrag, StabEintrag, StablinieEintrag
from opencivil.projekt.spannglieder import SpanngliedEintrag
from opencivil.stahlprofile import lage as profillage
from opencivil.querschnitt.abtrennen import aus_schnitt
from opencivil.querschnitt.bauweise import BEWEHRT, OHNE_MATERIAL, Mischung, bauweise
from opencivil.querschnitt.profilblech import rippenskizze
from opencivil.querschnitt.geometrie import (
    Linienart, aequivalenter_durchmesser, buegelgehalt, flaeche, linie_in_ueberdeckung,
    linienflaeche, stab_in_ueberdeckung, tiefen, ueberdeckungspolygon,
)
from opencivil.querschnitt.spannglieder import (
    Spannglied, Spannglieder, aus_glied, geneigt, grenzen_verletzt, lotrecht, was_fehlt,
)
from opencivil.querschnitt.zeichnung import Zeichnung
from opencivil.stahlbau import stabilitaet


def geometrie(eintrag, projekt) -> dict:
    """
    Die Zeichnung einer Querschnittsanalyse, wie der Kern sie sieht -- in mm.

    Geprueft von :class:`~opencivil.querschnitt.zeichnung.Zeichnung`, denselben
    Pruefungen, die das Bauteil vor dem Rechnen macht; hier aber alle
    Meldungen auf einmal statt nur der ersten. Die Wahl der Materialien kommt
    dazu, nach derselben Regel wie beim Bauen (:func:`materialgrund`) -- das
    kann nur das Projekt wissen. Ebenso ein Verweis auf einen Knoten, den es
    nicht gibt, und ein Spannglied, dessen Durchmesser es in seiner Sorte
    nicht gibt. ``fehler`` sagt je Meldung, ob etwas nicht stimmt oder nur
    fehlt: ein geloeschter Stahl ist zu ersetzen, kein Widerspruch. Sind die
    Materialien zusammen keine Bauweise (:func:`bauweise`), sagt es eine
    Meldung ohne Element, grau.

    ``bauweise`` ist die Bauweise (:class:`~opencivil.querschnitt.bauweise.Bauweise`),
    leer ohne. ``ohne_nachweise`` ist der Satz, warum der Querschnitt keinen
    Nachweis hat: ohne Bauweise, ohne Material
    (:data:`~opencivil.querschnitt.bauweise.OHNE_MATERIAL`) oder aus einer
    Mischung, mit Bauweise aus mehreren Hoelzern (:func:`ohne_nachweise`) --
    leer, wo er Nachweise hat. ``ohne_analysen`` ist derselbe fuer die
    Spannung-Dehnung-Analysen: ohne Bauweise wie dort, mit ihr leer ausser
    im Verbund und in der Blechverbunddecke (:func:`ohne_analysen`). Danach
    zeigt die Analyse ihre Kacheln; ohne Bauweise keine, statt still die des
    Stahlbetons.
    ``knickkurven`` sagt je Achse die Knickspannungskurve, die Figur 7 dem
    einzigen Profil des Querschnitts zuweist, ``knickkurven_fehlen``, welche
    einem Stabilitaetsnachweis fehlt (:func:`_knickkurven`).
    ``laengsschub_fehlt`` sagt fuer die Kachel «Längsschub» einer
    Blechverbunddecke, was ihm noch fehlt, «m und k fehlen» -- leer, wo
    nichts fehlt oder keine Decke gezeichnet ist
    (:attr:`~opencivil.verbund.blechdecke.Laengsschub.fehlt_kurz`).

    ``gueltig`` heisst: die Zeichnung rechnet. Eine Spannung ueber der
    Grenze der Norm steht rot am Glied, haelt die Rechnung aber nicht an --
    gerechnet wird mit den Zahlen des Benutzers.

    Was der Kern je Element weiss, steht unter dem Namen seiner Liste in der
    Analyse -- ``flaechen``, ``stablinien``, ``schubwaende`` wie ``staebe``
    --, je mit ``kennung`` und ``element``, dem Namen im Bericht. Bis
    2026-12-11 hiessen drei davon anders, und die Seite zaehlte sie von Hand
    auf.
    """
    elemente = eintrag.elemente()
    flaechen = elemente.flaechen
    stoffe = _stoffe_geprueft(elemente, projekt)
    vorab = [{**m, "fehler": True} for m in elemente.fehler] + stoffe.meldungen
    # Ohne Bauweise -- ohne Material oder aus einer Mischung -- hat der
    # Querschnitt weder Nachweise noch Analysen, und die Seite sagt warum.
    # Bis 2026-12-10 zeigte sie dann still die des Stahlbetons.
    try:
        art = bauweise(stoffe.passend)
        ohne_bauweise = "" if art is not None else OHNE_MATERIAL
    except Mischung as mischung:
        art = None
        ohne_bauweise = str(mischung)
        vorab.append({"text": ohne_bauweise, "elemente": [], "fehler": False})
    glieder = _spannglieder(elemente.spannglieder, projekt)
    vorab.extend(glieder.fehlt)
    # Ohne Erzeugnis zeichnet sich ein Glied in seinem Nenndurchmesser.
    gross = {g["kennung"]: (glieder.gebaut[g["kennung"]].durchmesser
                            if g["kennung"] in glieder.gebaut else g["durchmesser"])
             for g in elemente.spannglieder}
    z = Zeichnung(
        polygone=[{**f, "traegt": not f["aussparung"], "beton": b}
                  for f, b in zip(flaechen, stoffe.beton)],
        staebe=elemente.staebe, linien=elemente.linien, waende=elemente.waende,
        spannglieder=[{**g, "durchmesser": gross[g["kennung"]]} for g in elemente.spannglieder])
    ueberdeckung = _Ueberdeckung([f["punkte"] for f in flaechen], stoffe.beton,
                                 [f["ueberdeckung"] for f in flaechen])
    tiefe = _tiefen(z.eltern, [f["kennung"] for f in flaechen])
    b = z.brutto
    schnitte, ohne_schnitt = _schnitte(elemente.schnitte, z)
    return {
        "gueltig": z.gueltig and not vorab,
        "meldungen": vorab + [{"text": m.text, "elemente": list(m.elemente),
                               "fehler": m.fehler} for m in z.meldungen] + glieder.grenzen
                     + ohne_schnitt,
        "flaechen": [
            {"element": f["name"], "kennung": f["kennung"], "tiefe": tiefe.get(f["kennung"], 0),
             "aussparung": not z.traegt[i],
             "ueberdeckung": ueberdeckung.polygon(i)}
            for i, f in enumerate(elemente.polygone)],
        "profile": [_profil(p, tiefe.get(p["kennung"], 0)) for p in elemente.profile],
        "blechdecken": [_blechdecke(d, tiefe.get(d["kennung"], 0)) for d in elemente.blechdecken],
        "brutto": None if b is None else {
            "A": b.A, "y_S": b.y_S, "z_S": b.z_S, "I_y": b.I_y, "I_z": b.I_z,
            "I_yz": b.I_yz},
        "staebe": [{"element": s["name"], "kennung": s["kennung"], "im_beton": gut,
                    "ueberdeckt": ueberdeckung.punkt(s["lage"], s["durchmesser"])}
                   for s, gut in zip(elemente.staebe, z.staebe)],
        "stablinien": [_stablinie(l, linie, ueberdeckung)
                       for l, linie in zip(elemente.linien, z.linien)],
        "schubwaende": [
            {"element": w["name"], "kennung": w["kennung"], "gut": gut,
             "laenge": math.dist(w["von"], w["bis"]),
             # In mm²/m, wie die Liste ihn zeigt.
             "a_sw_s": buegelgehalt(w["schnitte"], w["durchmesser"], w["teilung"]) * 1000.0}
            for w, gut in zip(elemente.waende, z.waende)],
        # Je Glied, wie gross es sich zeichnet -- ein Kreis mit seiner
        # Flaeche --, und was es traegt: ``werte`` fehlen, solange sein
        # Spannstahl oder sein Erzeugnis fehlt.
        "spannglieder": [
            {"element": g["name"], "kennung": g["kennung"], "im_beton": gut,
             "durchmesser": gross[g["kennung"]],
             "ueberdeckt": ueberdeckung.punkt(g["lage"], gross[g["kennung"]]),
             "werte": glieder.werte.get(g["kennung"])}
            for g, gut in zip(elemente.spannglieder, z.spannglieder)],
        "zellen": [{"punkte": [list(p) for p in ecken], "flaeche": flaeche}
                   for ecken, flaeche in z.zellen],
        "hilfslinien": [{"element": h["name"], "kennung": h["kennung"]}
                        for h in elemente.hilfslinien],
        "schnitte": schnitte,
        # Die Materialien, auf die die Zeichnung zeigt -- fuer die Werte je
        # Material jeder Rechenwahl der Analyse und eines Balkensystems, das
        # einen Querschnitt aus ihr nimmt. Bis 2026-10-18 zaehlte die
        # Oberflaeche sie ein zweites Mal.
        "materialien": eintrag.materialien(),
        "bauweise": art.value if art is not None else "",
        "ohne_nachweise": ohne_bauweise or _als_satz(ohne_nachweise(art, stoffe.passend)),
        "ohne_analysen": ohne_bauweise or ohne_analysen(art),
        **_knickkurven(eintrag, flaechen, b),
        "laengsschub_fehlt": eintrag.laengsschub.fehlt_kurz if elemente.blechdecken else "",
    }


class _Stoffe(NamedTuple):
    """Die Materialien einer Zeichnung, geprueft (:func:`_stoffe_geprueft`)."""

    meldungen: List[dict]
    passend: List[Tuple[str, str]]
    """Je Element, dessen Material passt, dessen Art und Name."""

    beton: List[bool]
    """Je Flaeche, ob Bewehrung in ihr liegen kann."""


def _stoffe_geprueft(elemente, projekt) -> _Stoffe:
    """
    Je Element, ob sein Material passt (:func:`materialgrund`), und je
    Flaeche, ob sie Beton ist: Bewehrung liegt nur im Beton -- nicht in Holz,
    nicht in Baustahl, nicht in einer Aussparung. Ein Material, das fehlt
    oder nicht passt, meldet sich selbst; bis es ersetzt ist, gilt seine
    Flaeche als Beton, wenn sie Beton sein darf -- sonst kaeme zu seiner
    Meldung eine an jedem Stab in ihr. Ein Profil ist nie Beton.
    """
    stoffe = {m.kennung: (m.art, m.anzeigename) for m in projekt.materialien}
    # Der Beton einer Blechverbunddecke ist eine Flaeche wie jede, ihr Blech
    # meldet sich unter seinem eigenen Namen: «Blechverbunddecke 1, Blech».
    verlangt = [(f, f["name"], f["material"], f["stoffe"])
                for f in elemente.flaechen if not f["aussparung"]]
    verlangt += [(d, d["namen"]["blech"], d["blech"], stoffe_des_felds(BlechdeckeEintrag, "blech"))
                 for d in elemente.blechdecken]
    for klasse, liste in ((StabEintrag, elemente.staebe), (StablinieEintrag, elemente.linien),
                          (SchubwandEintrag, elemente.waende),
                          (SpanngliedEintrag, elemente.spannglieder)):
        verlangt += [(e, e["name"], e["stahl"], stoffe_des_felds(klasse, "stahl")) for e in liste]

    meldungen: List[dict] = []
    passend: List[Tuple[str, str]] = []
    for e, name, kennung, arten in verlangt:
        gefunden = stoffe.get(kennung)
        grund = materialgrund(kennung, gefunden, arten)
        if grund:
            meldungen.append({"text": T("{wo}: {grund}.", wo=name, grund=grund.text),
                              "elemente": [e["kennung"]], "fehler": grund.falsch})
        else:
            passend.append(gefunden)

    def im_beton(f: Mapping) -> bool:
        if f["aussparung"] or BEWEHRT.value not in f["stoffe"]:
            return False
        return stoffe.get(f["material"], ("",))[0] not in set(f["stoffe"]) - {BEWEHRT.value}

    return _Stoffe(meldungen, passend, [im_beton(f) for f in elemente.flaechen])


class _Ueberdeckung(NamedTuple):
    """
    Die Ueberdeckung, eine Hilfe beim Zeichnen: je Polygon das gerueckte, je
    Stab, Stablinie und Spannglied, wo sie in ihr laegen -- fuer den Knopf
    «Überdeckung beachten». Ohne Ueberdeckung jeweils nichts. Fuer die
    Bewehrung ist jede Flaeche ohne Beton wie eine Aussparung: von ihrem Rand
    haelt sie Abstand, etwa im Verbund vom Stahlprofil.
    """

    punkte: List[Any]
    beton: List[bool]
    c: List[float]

    def polygon(self, i: int) -> Optional[List[list]]:
        if self.c[i] <= 0.0:
            return None
        return _als_liste(ueberdeckungspolygon(self.punkte[i], self.c[i], self.beton[i]))

    def punkt(self, lage: Sequence[float], durchmesser: float) -> Optional[list]:
        p = stab_in_ueberdeckung(lage, durchmesser / 2.0, *self)
        return None if p is None else list(p)

    def linie(self, l: Mapping) -> Optional[List[list]]:
        """Verschmiert mit der Flaeche von Hand: Staebe mit 150 mm Teilung;
        aus ⌀ und Teilung: dieser ⌀ (Benutzer, 2026-10-24)."""
        def radius(laenge: float) -> float:
            if l["art"] == Linienart.FLAECHE and l["verschmiert"] != "staebe":
                return aequivalenter_durchmesser(l["flaeche"], laenge) / 2.0
            return l["durchmesser"] / 2.0
        return _als_liste(linie_in_ueberdeckung(l["von"], l["bis"], radius, *self))


def _als_liste(punkte: Optional[Sequence[Sequence[float]]]) -> Optional[List[list]]:
    return None if punkte is None else [list(p) for p in punkte]


def _stablinie(l: Mapping, linie, ueberdeckung: _Ueberdeckung) -> dict:
    """Eine Stablinie mit ihren Staeben -- ohne sie, wo sie nicht aufgeht (``linie`` ist ``None``)."""
    kopf = {"element": l["name"], "kennung": l["kennung"]}
    if linie is None:
        return {**kopf, "punkte": [], "teilung": None, "felder": 0, "flaeche": 0.0,
                "je_meter": 0.0, "laenge": 0.0, "ueberdeckt": None}
    flaeche = linienflaeche(l, linie.laenge, len(linie.punkte))
    return {**kopf, "punkte": _als_liste(linie.punkte), "teilung": linie.teilung,
            "gewaehlt": l["teilung"] if l["art"] == "teilung" else None,
            "felder": linie.felder, "flaeche": flaeche,
            "je_meter": flaeche / linie.laenge * 1000.0, "laenge": linie.laenge,
            "ueberdeckt": ueberdeckung.linie(l)}


def _schnitte(schnitte: Sequence[Mapping],
              z: Zeichnung) -> Tuple[List[dict], List[dict]]:
    """
    Je Schnitt, was er abtrennt (:mod:`opencivil.querschnitt.abtrennen`): die
    Stuecke mit ihren Ecken, ``b_i`` und ``A′`` in mm und mm², dazu je Seite,
    wohin ihr Pfeil zeigt, in Worten fuer den Schalter -- und je Schnitt, der
    nichts abtrennt, seine Meldung, grau: er rechnet nicht, der Rest schon.
    Solange die Zeichnung nicht rechnet, sagt sie selbst warum, und kein
    Schnitt trennt etwas ab.
    """
    daten: List[dict] = []
    meldungen: List[dict] = []
    for s in schnitte:
        schnitt = aus_schnitt(s)
        a = (schnitt.abtrennen(z.punkte, z.traegt, z.eltern) if z.eltern is not None
             else None)
        if isinstance(a, str):
            meldungen.append({"text": schnitt.nichts_abgetrennt(a), "elemente": [s["kennung"]],
                              "fehler": False})
        getrennt = a is not None and not isinstance(a, str)
        daten.append({
            "element": s["name"], "kennung": s["kennung"],
            "pfeile": {"links": schnitt.pfeil(True), "rechts": schnitt.pfeil(False)},
            "stuecke": [[list(p) for p in st.punkte] for st in a.stuecke] if getrennt else [],
            "breite": a.breite if getrennt else 0.0,
            "flaeche": a.flaeche if getrennt else 0.0,
        })
    return daten, meldungen


def _knickkurven(eintrag, flaechen: Sequence[Mapping], brutto) -> Dict[str, Any]:
    """
    ``knickkurven``: je Achse die Knickspannungskurve des einzigen Profils,
    ``kurve`` und ``grund`` -- ``None``, wo der Querschnitt nicht aus einem
    einzigen Profil besteht (:func:`~opencivil.stahlbau.stabilitaet.einzelprofil`):
    dann waehlt der Benutzer sie. ``knickkurven_fehlen``: der Satz, welche
    Kurve den Faellen von Knicken und Kippen dann fehlt -- derselbe wie im
    Fall (:func:`~opencivil.stahlbau.stabilitaet.fehlende_kurven`), leer,
    wo keine fehlt.
    """
    if brutto is None:
        return {"knickkurven": None, "knickkurven_fehlen": ""}
    profil = stabilitaet.einzelprofil((f["kennung"], f["profil"]) for f in flaechen)
    I = {"y": brutto.I_y, "z": brutto.I_z}
    eigene = stabilitaet.kurven_des_profils(profil, I) if profil is not None else None
    kurven = stabilitaet.rechenkurven(eintrag.knickkurven, profil, I)
    return {
        "knickkurven": eigene and {a: {"kurve": k, "grund": grund}
                                   for a, (k, grund) in eigene.items()},
        "knickkurven_fehlen": stabilitaet.fehlende_kurven(kurven, eintrag.stabfaelle()),
    }


def _tiefen(eltern: Optional[Sequence[Optional[int]]], kennungen: Sequence[str]) -> Dict[str, int]:
    """
    Wie tief jedes Element verschachtelt ist, je Kennung -- 0 fuer eines, das
    in keinem liegt: so zeichnet das Fenster die aeusseren zuerst. Ein Profil
    zaehlt mit seinem Umriss, nicht mit seinem Loch. Ohne gueltige
    Verschachtelung alle 0.
    """
    je_polygon = tiefen(eltern) if eltern is not None else (0,) * len(kennungen)
    heraus: Dict[str, int] = {}
    for kennung, t in zip(kennungen, je_polygon):
        heraus[kennung] = min(t, heraus.get(kennung, t))
    return heraus


def _profil(p: Mapping, tiefe: int) -> dict:
    """
    Ein Stahlprofil, wie das Fenster es zeichnet: seine Umrisse und die Mitte,
    zu der sie gehoeren -- haengt sie an einem Knoten, der eben verschoben
    wird, schiebt das Fenster das Bild mit, bis die naechste Antwort da ist.
    Dazu, was es ist, seine Flaeche aus dem Umriss, die Masse von aussen und
    die Punkte zum Fangen; ob Drehen und Spiegeln es aendern, sagt, ob das
    Fenster die Schalter dafuer zeigt.
    """
    aussen, *loecher = p["umrisse"]
    ys, zs = [q[0] for q in aussen], [q[1] for q in aussen]
    return {
        "element": p["name"], "kennung": p["kennung"], "tiefe": tiefe,
        "lage": list(p["lage"]), "umriss": [[list(q) for q in teil] for teil in p["umrisse"]],
        "beschreibung": p["beschreibung"],
        "A": abs(flaeche(aussen)) - sum(abs(flaeche(l)) for l in loecher),
        "breite": max(ys) - min(ys), "hoehe": max(zs) - min(zs),
        "fang": [list(q) for q in profillage.fangpunkte(p["umrisse"])],
        "drehbar": profillage.drehbar(p["profil"]),
        "spiegelbar": profillage.spiegelbar(p["profil"]),
    }


def _blechdecke(d: Mapping, tiefe: int) -> dict:
    """
    Eine Blechverbunddecke, wie das Fenster sie zeichnet: der Umriss ihres
    Betons und die Linie ihres Blechs zur Ecke links unten, an der sie haengt
    -- wie beim Profil schiebt das Fenster beides mit dem Knoten mit, bis die
    naechste Antwort da ist. Gefangen wird an jeder Ecke des Betons. Dazu,
    was aus den Massen folgt, aus derselben Form wie in der Herleitung
    (:class:`~opencivil.querschnitt.profilblech.Blechform`): die Breite ``b``,
    die Dicke ``t`` des Blechs, sein Schwerpunkt ``e`` ueber der Unterkante,
    ``d_p``, ``b_0`` und die Flaeche ``A`` des Blechs ueber die ganze Breite.
    Und eine Rippe mit ihren Massen als Bild: es sagt im Fenster, was die
    Zeichen der Felder meinen (:func:`~opencivil.querschnitt.profilblech.rippenskizze`).
    """
    f = d["form"]
    beton = [list(p) for p in f.beton]
    return {
        "element": d["name"], "kennung": d["kennung"], "tiefe": tiefe, "lage": list(d["lage"]),
        "umriss": [beton], "blech": [list(p) for p in f.linie], "fang": beton,
        "hinterschnitten": f.hinterschnitten,
        "werte": {"b": f.breite, "t": f.t, "e": f.e, "d_p": f.d_p, "b_0": f.b_0, "A": f.flaeche},
        "rippe": rippenskizze(f).als_dict(),
    }


def _als_satz(teil: str) -> str:
    """Ein Satzteil als Satz: gross beginnend, mit Punkt -- leer bleibt leer."""
    return f"{teil[0].upper()}{teil[1:]}." if teil else ""


class _Glieder(NamedTuple):
    """Was die Zeichnung von ihren Spanngliedern weiss -- siehe :func:`_spannglieder`."""

    gebaut: Dict[str, Spannglied]
    werte: Dict[str, dict]
    fehlt: List[dict]
    """Grau: das Erzeugnis fehlt noch -- die Zeichnung rechnet nicht."""
    grenzen: List[dict]
    """Rot: eine Spannung jenseits der Grenze der Norm -- gerechnet wird trotzdem."""


def _spannglieder(roh: Sequence[Mapping], projekt) -> _Glieder:
    """
    Die Glieder, die rechnen, je Kennung -- und ihre Werte aus derselben
    Herleitung wie im Bericht (:class:`Spannglieder`), mit den Saetzen dazu,
    was an ihren Spannungen die Norm verletzt (:func:`grenzen_verletzt`).
    Dazu die Meldungen zu denen, deren Erzeugnis oder Art es in der Sorte
    nicht gibt: grau, wie beim Bauen (:func:`was_fehlt`). Ein falsches oder
    fehlendes Material meldet schon :func:`materialgrund`; ein Material, das
    selbst nicht rechnet, sagt es in seinem Fenster.
    """
    materialien = {m.kennung: m for m in projekt.materialien}
    werk = Rechenwerk()
    stoffe: Dict[str, Optional[Baustoff]] = {}
    glieder: Dict[str, Spannglied] = {}
    fehlt: List[dict] = []
    for g in roh:
        m = materialien.get(g["stahl"])
        if m is None or m.art != Baustoffart.SPANNSTAHL:
            continue
        if m.kennung not in stoffe:
            stoffe[m.kennung] = baustoff_im_werk(m, werk)
        stahl = stoffe[m.kennung]
        if stahl is None:
            continue
        mit_stahl = {**g, "stahl": stahl}
        grund = was_fehlt(mit_stahl)
        if grund:
            fehlt.append({"text": verbunden((g["name"], T("{satz}.", satz=grund)), ": "), "elemente": [g["kennung"]],
                          "fehler": False})
            continue
        glieder[g["kennung"]] = aus_glied(mit_stahl)
    if not glieder:
        return _Glieder(glieder, {}, fehlt, [])
    herleitung = Spannglieder(list(glieder.values()), basis="zeichnung",
                              abschnitt=Abschnitt("Zeichnung", "zeichnung"))
    werk.registriere(herleitung)
    loesung = werk.loese(herleitung.id)

    def zahl(g: Spannglied, kurz: str) -> float:
        d = herleitung.d[g.kennung][kurz]
        return loesung.groesse(d.id).in_einheit(d.einheit)

    def kennwert(g: Spannglied, kurz: str) -> float:
        return loesung.groesse(g.stahl.id_von(kurz)).in_einheit(g.stahl.definition(kurz).einheit)

    werte, grenzen = {}, []
    for kennung, g in glieder.items():
        je = {kurz: zahl(g, kurz) for kurz in ("A_p", "sigma_p0", "sigma_pinf", "eps_p", "P_inf")}
        grenzen += [{"text": verbunden((g.name, T("{satz}.", satz=satz)), ": "), "elemente": [kennung], "fehler": True}
                    for satz in grenzen_verletzt(je["sigma_p0"], je["sigma_pinf"],
                                                 kennwert(g, "f_pk"), kennwert(g, "f_p01k"))]
        werte[kennung] = {**je, "bezeichnung": g.bezeichnung}
        if geneigt(g):
            # Was es von einem gleich gerichteten V_z traegt (Gleichung (50)).
            werte[kennung]["V_p"] = lotrecht(je["P_inf"], g.neigung)
    return _Glieder(glieder, werte, fehlt, grenzen)
