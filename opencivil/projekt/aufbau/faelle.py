"""
opencivil/projekt/aufbau/faelle.py -- was Balkensystem, Decke und Wand an Faellen gleich pruefen und bilden.

VERANTWORTUNG:
Die Regeln der Lastfaelle und Kombinationen eines Bauteils, an einer
Stelle: verschiedene Namen, hoechstens ein Lastfall mit dem Eigengewicht,
je Teil eine Kennung, eine Last ohne Lastfall bleibt weg, und die Beiwerte
einer Kombination nach den Namen ihrer Lastfaelle. Was nicht stimmt, steht
in den Meldungen des Bauteils -- ein Fehler haelt das Bauteil auf, der Rest
des Projekts rechnet weiter (bis 2026-10-15 hielten gleiche Fallnamen das
ganze Projekt auf).

Hier bilden sich auch die automatischen Kombinationen
(:func:`faelle_von`): nach den Kombinationen von Hand, die zuerst stehen.
Wo sie sich nicht bilden koennen, sagt es ein Hinweis, und die von Hand
rechnen weiter.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.sprache import T, aufgezaehlt
from opencivil.einwirkungen.kombinationen import (
    HOECHSTENS, Einwirkung, Gebildet, anzahl, bilden,
)
from opencivil.einwirkungen.lastwahl import Lastquelle
from opencivil.projekt.einwirkungen import MitEinwirkungen
from opencivil.projekt.faelle import LastfallEintrag, LastkombinationEintrag
from opencivil.stabwerk.system import Meldung


def doppelte_kennungen(*listen: Tuple[str, Sequence[Any]]) -> List[Meldung]:
    """
    Je Kennung, die mehrere Teile tragen, ein Fehler: an ihr haengen Lasten
    und Verweise. Bis 2026-10-16 fiel eine Last bei zwei gleichen
    Lastfall-Kennungen still in beide.

    Die Listen ``(was, teile)`` eines Bauteils teilen sich ihre Kennungen --
    das Zeichenfenster waehlt und markiert nach der Kennung allein --, darum
    zaehlt auch eine Kennung in zwei Listen: «Mehrere Teile (Punktlasten und
    Linienlasten)». Bis 2026-12-11 je Liste, in Decke und Wand dazu die
    Lasten zusammen. Die Folge: nach der Liste, in der eine Kennung zuerst
    steht, darin nach der Kennung.
    """
    wo: Dict[str, List[int]] = {}
    for i, (_, teile) in enumerate(listen):
        for teil in teile:
            wo.setdefault(teil.kennung, []).append(i)
    heraus = []
    for kennung, stellen in sorted(wo.items(), key=lambda paar: (paar[1][0], paar[0])):
        if len(stellen) < 2:
            continue
        *vorne, letzte = [listen[i][0] for i in dict.fromkeys(stellen)]
        wer = f"Teile ({', '.join(vorne)} und {letzte})" if vorne else letzte
        heraus.append(Meldung(T("Mehrere {wer} haben die Kennung «{kennung}» – sie wären nicht zu"
                                " unterscheiden. Gerechnet wird erst mit verschiedenen.",
                                wer=wer, kennung=kennung),
                              (kennung,)))
    return heraus


def faelle_pruefen(lastfaelle: Sequence[LastfallEintrag],
                   kombinationen: Sequence[LastkombinationEintrag]) -> List[Meldung]:
    """
    Die Faelle werden an ihrem Namen erkannt, zwei gleiche waeren nicht zu
    unterscheiden -- auch nicht ein Lastfall und eine Kombination. Das
    Eigengewicht gehoert in einen Lastfall, nicht in zwei. Und je Fall eine
    Kennung (:func:`doppelte_kennungen`) -- ein Diagramm nennt seinen Fall
    nach ihr, ob Lastfall oder Kombination; bis 2026-12-11 prueften das
    Balkensystem, Decke und Wand je selbst.
    """
    heraus = doppelte_kennungen((T("Lastfälle"), lastfaelle), (T("Kombinationen"), kombinationen))
    namen_lf = [lf.name for lf in lastfaelle]
    namen_k = [k.name for k in kombinationen]
    for was, namen in ((T("Lastfälle"), namen_lf), (T("Kombinationen"), namen_k)):
        for name in sorted({n for n in namen if namen.count(n) > 1}):
            heraus.append(Meldung(T("Mehrere {was} heissen «{name}» – sie wären nicht zu "
                                    "unterscheiden. Gerechnet wird erst mit verschiedenen Namen.",
                                    was=was, name=name)))
    for name in sorted(set(namen_lf) & set(namen_k)):
        heraus.append(Meldung(T("«{name}» heisst ein Lastfall und eine Kombination – die beiden "
                                "wären nicht zu unterscheiden. Gerechnet wird erst mit "
                                "verschiedenen Namen.", name=name)))
    eigen = [lf for lf in lastfaelle if lf.eigengewicht]
    if len(eigen) > 1:
        heraus.append(Meldung(T("Das Eigengewicht bekommen {faelle} – es gehört in einen "
                                "Lastfall.", faelle=", ".join(f"«{lf.name}»" for lf in eigen)),
                              tuple(lf.kennung for lf in eigen)))
    return heraus


def ohne_lastfall(kennung: str) -> Meldung:
    """Der Hinweis zu einer Last, deren Lastfall es nicht gibt: sie bleibt weg, der Rest rechnet."""
    return Meldung(T("{kennung}: die Last gehört zu keinem Lastfall – sie wird nicht gerechnet.",
                     kennung=kennung),
                   (kennung,), fehler=False)


def beiwerte(kombinationen: Sequence[LastkombinationEintrag], lastfaelle: Sequence[LastfallEintrag]
             ) -> Tuple[List[Tuple[str, Dict[str, float]]], List[Meldung]]:
    """
    Je Kombination ihr Name und ihre Beiwerte nach dem Namen des Lastfalls.
    Ein Beiwert fuer einen Lastfall, den es nicht gibt, zaehlt nicht; ein
    Hinweis sagt es.
    """
    name_von = {lf.kennung: lf.name for lf in lastfaelle}
    heraus: List[Tuple[str, Dict[str, float]]] = []
    meldungen: List[Meldung] = []
    for k in kombinationen:
        if any(lf not in name_von for lf in k.faktoren):
            # Ohne die Kennung: der Lastfall hat keinen Namen mehr, und eine
            # Kennung sieht der Benutzer nirgends (Benutzer, 2026-11-19).
            meldungen.append(Meldung(T("Kombination «{k.name}»: ein Beiwert gehört zu einem "
                                       "Lastfall, den es nicht gibt – er zählt nicht.", k=k),
                                     fehler=False))
        heraus.append((k.name, {name_von[lf]: beiwert for lf, beiwert in k.faktoren.items()
                                if lf in name_von}))
    return heraus, meldungen


@dataclass(frozen=True)
class Faelle:
    """Die Kombinationen eines Bauteils, wie es damit rechnet."""

    kombinationen: List[LastkombinationEintrag]
    """Die von Hand, dann die gebildeten -- diese als Eintraege, die nirgends gespeichert sind."""

    faktoren: List[Tuple[str, Dict[str, float]]]
    """Dieselben: je ihr Name und ihre Beiwerte nach dem Namen des Lastfalls."""

    meldungen: List[Meldung]
    gebildet: Optional[Gebildet] = None
    """Was sich bildete -- ``None``, wo alle von Hand sind."""


def faelle_von(eintrag: MitEinwirkungen, gebaeude: Mapping[str, Any]) -> Faelle:
    """
    Die Faelle eines Bauteils, geprueft, und seine Kombinationen. Auf
    welcher Hoehe der Schnee liegt, sagen die Gebaeude der App «Schnee und
    Wind», ``gebaeude`` nach ihrer Kennung.
    """
    kombinationen = list(eintrag.kombinationen)
    meldungen = faelle_pruefen(eintrag.lastfaelle, kombinationen)
    gebildet = None
    # Mit zwei gleichen Namen hiessen auch die gebildeten gleich: zuerst das.
    if eintrag.automatisch and not meldungen:
        gebildet = _gebildet(eintrag, gebaeude)
        kombinationen += [eintrag.KOMBINATION(kennung=k.kennung, name=k.name, faktoren=k.faktoren,
                                              art=eintrag.AUTOMATISCH[k.art])
                          for k in gebildet.kombinationen]
        meldungen = faelle_pruefen(eintrag.lastfaelle, kombinationen)
        if gebildet.grund:
            meldungen.append(Meldung(gebildet.grund, fehler=False))
        meldungen += _am_falschen_ort(eintrag)
    faktoren, hinweise = beiwerte(kombinationen, eintrag.lastfaelle)
    return Faelle(kombinationen, faktoren, meldungen + hinweise, gebildet)


def _gebildet(eintrag: MitEinwirkungen, gebaeude: Mapping[str, Any]) -> Gebildet:
    """
    Die Kombinationen aus den Einwirkungen -- oder warum es keine gibt: eine
    Last in einem Lastfall, der noch nicht sagt, was er ist, fehlte sonst in
    allen. Ein leerer solcher Lastfall fehlt niemandem.
    """
    lasten = eintrag.alle_lasten()
    belegt = {last.lastfall for last in lasten}
    offen = [lf for lf in eintrag.lastfaelle if lf.wirkt is Einwirkung.OFFEN and lf.kennung in belegt]
    faelle = tuple(eintrag.einwirkungsfaelle(_hoehen(eintrag, lasten, gebaeude)))
    if offen:
        return Gebildet(faelle, grund=T(
            "Automatische Kombinationen: {n:Beim Lastfall|Bei den Lastfällen} {namen} noch wählen, "
            "welche Einwirkung es ist – bis dahin bilden sich keine.", n=len(offen),
            namen=aufgezaehlt([T("«{name}»", name=lf.name) for lf in offen])))
    n = anzahl(faelle, eintrag.AUTOMATISCH)
    if n > HOECHSTENS:
        return Gebildet(faelle, grund=T(
            "Automatische Kombinationen: Aus diesen Lastfällen gäbe es bis zu {n}, mehr als {max} "
            "bildet das Werkzeug nicht. Lastfälle zusammenlegen oder die Kombinationen von Hand "
            "anlegen.", n=n, max=HOECHSTENS))
    return Gebildet(faelle, tuple(bilden(faelle, tuple(eintrag.AUTOMATISCH))))


def _hoehen(eintrag: MitEinwirkungen, lasten: Sequence[Any], gebaeude: Mapping[str, Any]
            ) -> Dict[str, Tuple[str, float]]:
    """
    Je Lastfall, in dem Schnee aus Gebaeuden liegt, der Name und die
    Bezugshoehe des hoechstgelegenen: je hoeher, desto groesser sind die ψ.
    """
    heraus: Dict[str, Tuple[str, float]] = {}
    for last in lasten:
        aus = getattr(last, "aus", None)
        if aus is None or not last.aus_schnee_wind or aus.quelle is not Lastquelle.SCHNEE:
            continue
        haus = gebaeude.get(aus.gebaeude)
        if haus is None:
            continue
        h_0 = haus.schnee.ort.h_0
        if h_0 > heraus.get(last.lastfall, ("", 0.0))[1]:
            heraus[last.lastfall] = (haus.name, h_0)
    return heraus


#: Welche Einwirkung ein Lastfall ist, dessen Last von dort kommt.
_EINWIRKUNG_DER_QUELLE = {Lastquelle.SCHNEE: Einwirkung.SCHNEE, Lastquelle.WIND: Einwirkung.WIND,
                          Lastquelle.NUTZLAST: Einwirkung.NUTZLAST}


def _am_falschen_ort(eintrag: MitEinwirkungen) -> List[Meldung]:
    """
    Ein Hinweis zu jeder Last, deren Quelle nicht zu ihrem Lastfall passt:
    Schnee in einem Lastfall Wind zaehlte mit dessen ψ, die Nutzlast eines
    Ladens in einem der Kategorie Wohnen mit zu kleinen.
    """
    faelle = {lf.kennung: lf for lf in eintrag.lastfaelle}
    heraus = []
    for last in eintrag.alle_lasten():
        lf = faelle.get(last.lastfall)
        if lf is None or lf.wirkt is Einwirkung.OFFEN or not getattr(last, "aus_schnee_wind", False):
            continue
        quelle = last.aus.quelle
        if _EINWIRKUNG_DER_QUELLE[quelle] is not lf.wirkt:
            heraus.append(_passt_nicht(last, lf, quelle.beschriftung, lf.wirkt.beschriftung))
        elif quelle is Lastquelle.NUTZLAST and last.aus.nutzung.kategorie is not lf.kategorie:
            heraus.append(_passt_nicht(last, lf, last.aus.nutzung.kategorie.erklaerung,
                                       lf.kategorie.erklaerung))
    return heraus


def _passt_nicht(last: Any, lf: Any, ist: str, soll: str) -> Meldung:
    kennung = getattr(last, "kennung", "")
    return Meldung(T("Im Lastfall «{name}» ({soll}) liegt eine Last aus einer anderen Einwirkung "
                     "({ist}). Sie zählt mit den Beiwerten des Lastfalls.", name=lf.name, soll=soll,
                     ist=ist), (kennung,) if kennung else (), fehler=False)
