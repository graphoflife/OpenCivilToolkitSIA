"""
opencivil/core/sprache/text.py -- ein Satz, der deutsch ist und weiss, wie
er in eine andere Sprache kommt.

VERANTWORTUNG:
:class:`T` ist ein ``str``. Sein Wert ist der deutsche Satz, Zeichen für
Zeichen wie aus einem f-String; dazu merkt er sich seine Vorlage und die
eingesetzten Werte::

    T("{name} ist {d:.0f} mm dick.", name=platte.name, d=h)

Übersetzt wird erst am Ausgang (:func:`auf`): an die Seite, in den Bericht,
an Claude. Bis dahin sieht jeder Vergleich, jeder Schlüssel und jedes
``json`` den deutschen Satz -- im Kern ändert sich nichts, und kein
Zwischenspeicher kennt eine Sprache.

Was einen Satz zu gewöhnlichem Text macht, verliert die Vorlage: f-String,
``+``, ``join``, ``.lower()``. Das ist Absicht. Der Rückfall ist der deutsche
Satz, nie ein Fehler, und die Prüfsprache (:data:`PRUEFSPRACHE`) findet ihn.
Ein Schlüssel wie ``f"bericht.{titel.lower()}"`` bleibt so von selbst
deutsch.

VORLAGE:
Wie ``str.format``, nur mit Namen. Hinter dem Doppelpunkt gilt, was ein
f-String kennt (``{d:.2f}``, ``{n:>3}``), dazu ``{n:Lage|Lagen}``: die
Einzahl oder die Mehrzahl, nach der Regel der Sprache (:data:`EINZAHL`) --
Französisch nimmt auch für 0 die Einzahl. Eine Vorlage, die nicht aufgeht,
bricht schon ab, wo der Satz entsteht, nicht erst am Ausgang.

ÜBERSETZUNG:
Je Sprache ein Modul neben diesem (``en.py``, ``fr.py``, ``it.py``), darin
``SAETZE``: zur deutschen Vorlage die übersetzte, mit denselben Platzhaltern
und ihren Fachbegriffen aus dem Lexikon (:mod:`opencivil.core.sprache.lexikon`).
Geladen wird es erst, wenn ein Satz in diese Sprache soll. Fehlt eine
Vorlage, kommt der Satz deutsch an, seine Werte übersetzt. Was zur Sprache
der Vorlage gehört, bleibt dann deutsch: die Einzahl nach deutscher Regel,
ein Begriff in einer deutschen Form («einen Beton»).
"""

from __future__ import annotations

import importlib
import numbers
import string
from functools import lru_cache
from types import ModuleType
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

#: Die Sprachen des Werkzeugs, je in ihren eigenen Worten -- so stehen sie am
#: Schalter und, in dieser Reihenfolge, als Abschnitte von «Was ist neu»
#: (:mod:`opencivil.fassung`).
SPRACHEN = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano"}

#: Die Sprache, in der jedes Stück einer Vorlage in ‹…› steht. Was dann
#: ausserhalb von ‹…› noch deutsch ist, ging durch keine Vorlage. Für die
#: Sprachprobe; die Seite bietet sie nicht an.
PRUEFSPRACHE = "xx"


def _nur_eins(n: float) -> bool:
    return abs(n) == 1


def _unter_zwei(n: float) -> bool:
    return abs(n) < 2


#: Wann ein Wort in der Einzahl steht, je Regel (``EINZAHL`` im Modul der
#: Sprache): «eins» nur bei 1 -- Deutsch, Englisch, Italienisch --,
#: «unter_zwei» auch bei 0 und 1.5 -- Französisch.
EINZAHL: Dict[str, Callable[[float], bool]] = {"eins": _nur_eins, "unter_zwei": _unter_zwei}

_FORMATIERER = string.Formatter()

#: Ein Stück einer Vorlage: der Text davor, das Feld, seine Umwandlung
#: (``!r``) und seine Angabe (``.2f``); im letzten Stück kein Feld.
Stueck = Tuple[str, Optional[str], Optional[str], str]


@lru_cache(maxsize=4096)
def _zerlegt(vorlage: str) -> Tuple[Stueck, ...]:
    """Die Stücke einer Vorlage, einmal je Vorlage -- sie ist ein fester Text im Code."""
    return tuple((text, feld, umwandlung, angabe or "")
                 for text, feld, angabe, umwandlung in _FORMATIERER.parse(vorlage))


@lru_cache(maxsize=4096)
def _schlicht(vorlage: str) -> bool:
    """Ob die Vorlage nur Angaben hat, die ``str.format`` selbst kennt."""
    return not any(feld is not None and "|" in angabe for _, feld, _, angabe in _zerlegt(vorlage))


@lru_cache(maxsize=None)
def sprachmodul(sprache: str) -> ModuleType:
    """Das Modul einer Sprache aus :data:`SPRACHEN`, erst geladen, wenn ein Satz in sie soll."""
    if sprache not in SPRACHEN:
        raise ValueError(f"Die Sprache «{sprache}» kennt das Werkzeug nicht.")
    return importlib.import_module(f"{__package__}.{sprache}")


def gueltig(sprache: str) -> str:
    """
    ``sprache``, wo das Werkzeug sie spricht -- eine der :data:`SPRACHEN`
    oder die Prüfsprache --, sonst ein ``ValueError``. Für jeden Ausgang, der
    die Sprache von aussen bekommt.
    """
    if sprache != PRUEFSPRACHE:
        sprachmodul(sprache)
    return sprache


@lru_cache(maxsize=None)
def _saetze(sprache: str) -> Dict[str, str]:
    """
    Die übersetzten Vorlagen einer Sprache, ihre Begriffe aufgelöst
    (:func:`~opencivil.core.sprache.lexikon.aufgeloest`) -- einmal je Sprache.
    """
    # Erst hier: das Lexikon baut auf T.
    from opencivil.core.sprache.lexikon import aufgeloest
    return {deutsch: aufgeloest(vorlage, sprache)
            for deutsch, vorlage in sprachmodul(sprache).SAETZE.items()}


def _vorlage_in(vorlage: str, sprache: str) -> Tuple[str, str]:
    """
    Die Vorlage in ``sprache`` und die Sprache, in der sie steht: ihre
    Übersetzung, sonst die deutsche Vorlage. Die Prüfsprache steht für sich.
    """
    if sprache in ("de", PRUEFSPRACHE):
        return vorlage, sprache
    uebersetzt = _saetze(sprache).get(vorlage)
    return (vorlage, "de") if uebersetzt is None else (uebersetzt, sprache)


def _einzahl(n: float, grammatik: str) -> bool:
    return EINZAHL["eins" if grammatik == PRUEFSPRACHE else sprachmodul(grammatik).EINZAHL](n)


def _zahlform(n: Any, angabe: str, sprache: str, grammatik: str) -> str:
    """``{n:Lage|Lagen}``: die Form, die ``n`` nach der Regel der Vorlage verlangt."""
    if isinstance(n, bool) or not isinstance(n, numbers.Real):
        raise TypeError(f"«{{…:{angabe}}}» braucht eine Zahl, nicht {n!r}.")
    formen = angabe.split("|")
    if len(formen) != 2:
        raise ValueError(f"«{{…:{angabe}}}»: Einzahl und Mehrzahl, getrennt von einem «|».")
    form = formen[0] if _einzahl(n, grammatik) else formen[1]
    return f"‹{form}›" if form and sprache == PRUEFSPRACHE else form


def _feld(wert: Any, umwandlung: Optional[str], angabe: str, sprache: str,
          grammatik: str) -> str:
    """Ein eingesetzter Wert, wie ihn ein f-String setzte -- übersetzt, wo er ein Satz ist."""
    if isinstance(wert, T):
        return wert.gesetzt(umwandlung, angabe, sprache, grammatik)
    if "|" in angabe:
        return _zahlform(wert, angabe, sprache, grammatik)
    if umwandlung:
        wert = _FORMATIERER.convert_field(wert, umwandlung)
    return format(wert, angabe)


def _setzen(vorlage: str, werte: Dict[str, Any], sprache: str, grammatik: str) -> str:
    """
    Die Vorlage mit ihren Werten, in ``sprache``. ``grammatik`` ist die
    Sprache, in der die Vorlage steht (:func:`_vorlage_in`): nach ihr richten
    sich die Einzahl und die Formen eines Begriffs.
    """
    if sprache == "de" and _schlicht(vorlage):
        return vorlage.format_map(werte)
    pruefen = sprache == PRUEFSPRACHE
    teile: List[str] = []
    for text, feld, umwandlung, angabe in _zerlegt(vorlage):
        if text:
            teile.append(f"‹{text}›" if pruefen else text)
        if feld is not None:
            wert = _FORMATIERER.get_field(feld, (), werte)[0]
            if "{" in angabe:
                angabe = _FORMATIERER.vformat(angabe, (), werte)
            teile.append(_feld(wert, umwandlung, angabe, sprache, grammatik))
    return "".join(teile)


class T(str):
    """
    Ein Satz: als ``str`` deutsch, dazu Vorlage und Werte für die anderen
    Sprachen (:meth:`auf`). Er ändert sich nie; eine Kopie ist er selbst.
    """

    __slots__ = ("vorlage", "werte")

    vorlage: str
    werte: Dict[str, Any]

    def __new__(cls, vorlage: str, /, **werte: Any) -> "T":
        satz = super().__new__(cls, _setzen(vorlage, werte, "de", "de"))
        satz.vorlage = vorlage
        satz.werte = werte
        return satz

    def auf(self, sprache: str) -> str:
        """Der Satz in ``sprache``, als gewöhnlicher Text."""
        if sprache == "de":
            return str.__str__(self)
        vorlage, grammatik = _vorlage_in(self.vorlage, sprache)
        return _setzen(vorlage, self.werte, sprache, grammatik)

    def gesetzt(self, umwandlung: Optional[str], angabe: str, sprache: str,
                grammatik: str) -> str:
        """
        Wie der Satz in einem anderen steht: ``{satz!r:>20}``, in ``sprache``.
        Was ``grammatik`` sagt, die Sprache des anderen, braucht nur ein
        Begriff (:class:`~opencivil.core.sprache.lexikon.Begriff`).
        """
        text: Any = self.auf(sprache)
        if umwandlung:
            text = _FORMATIERER.convert_field(text, umwandlung)
        return format(text, angabe)

    def __copy__(self) -> "T":
        return self

    def __deepcopy__(self, gesehen: Dict[int, Any]) -> "T":
        return self

    def __reduce__(self) -> Tuple[Any, ...]:
        """Gespeichert wird der deutsche Satz, als gewöhnlicher Text."""
        return (str, (str.__str__(self),))


class Aufzaehlung(T):
    """«A, B und C» (:func:`aufgezaehlt`): die Teile und das Wort dazwischen, je übersetzt."""

    __slots__ = ("teile", "wort")

    teile: Tuple[str, ...]
    wort: T

    def __new__(cls, teile: Sequence[str], wort: T) -> "Aufzaehlung":
        satz = str.__new__(cls, _aufzaehlen(teile, wort))
        satz.teile = tuple(teile)
        satz.wort = wort
        return satz

    def auf(self, sprache: str) -> str:
        if sprache == "de":
            return str.__str__(self)
        return _aufzaehlen([teil.auf(sprache) if isinstance(teil, T) else teil
                            for teil in self.teile], self.wort.auf(sprache))


class Satzanfang(T):
    """Ein Satz mit grossem Anfang (:func:`satzanfang`), in jeder Sprache."""

    __slots__ = ("satz",)

    satz: T

    def __new__(cls, satz: T) -> "Satzanfang":
        neu = str.__new__(cls, _gross(str.__str__(satz)))
        neu.satz = satz
        return neu

    def auf(self, sprache: str) -> str:
        if sprache == "de":
            return str.__str__(self)
        return _gross(self.satz.auf(sprache))


#: Die Wörter zwischen den letzten zwei Teilen einer Aufzählung.
_WOERTER = {"und": T("und"), "oder": T("oder")}


def _aufzaehlen(teile: Sequence[str], wort: str) -> str:
    return f" {wort} ".join(filter(None, (", ".join(teile[:-1]), teile[-1])))


def aufgezaehlt(teile: Sequence[str], wort: str = "und") -> T:
    """
    «A», «A und B», «A, B und C» -- mit ``wort`` «oder»: «A, B oder C». In
    jeder Sprache mit ihrem Wort; ein Teil, der ein Satz ist, übersetzt.
    """
    return Aufzaehlung(teile, _WOERTER[wort])


def satzanfang(text: str) -> str:
    """
    Der Satzteil mit grossem Anfang: «an der Stufe von …» -- «An der Stufe
    von …». Ein Formelzeichen am Anfang bleibt, wie es ist (:func:`ist_zeichen`):
    aus η_a würde sonst Η_a, aus h ein H -- ein anderes Zeichen. Bis
    2026-12-11 wurde jedes gross, und am Feld stand «Η_a = 0.8 liegt über 0.7».
    Ein Satz (:class:`T`) bekommt den grossen Anfang in jeder Sprache.
    """
    return Satzanfang(text) if isinstance(text, T) else _gross(text)


def _gross(text: str) -> str:
    if ist_zeichen(text.split(maxsplit=1)[0].rstrip(",.;:") if text.strip() else ""):
        return text
    return text[:1].upper() + text[1:]


def ist_zeichen(wort: str) -> bool:
    """
    Ob ``wort`` ein Formelzeichen ist, kein Wort: ein einzelner Buchstabe
    (h, b), eines mit Index (f_ck, α_min) oder eines mit einem griechischen
    Buchstaben (γ, Δt).
    """
    return len(wort) == 1 or "_" in wort or any("Ͱ" <= z <= "Ͽ" for z in wort)


def auf(daten: Any, sprache: str) -> Any:
    """
    ``daten``, wie sie den Kern verlassen: jeder Satz (:class:`T`) darin als
    gewöhnlicher Text in ``sprache``. Die Schlüssel eines dict bleiben, wie
    sie sind -- sie sind Namen, keine Sätze --, Tupel werden Listen, wie in
    ``json``; ``daten`` selbst ändert sich nicht. Auf Deutsch kommt ``daten``
    selbst zurück: dort ist jeder Satz schon, was er heisst.
    """
    return daten if sprache == "de" else _auf(daten, sprache)


def _auf(daten: Any, sprache: str) -> Any:
    if isinstance(daten, T):
        return daten.auf(sprache)
    if isinstance(daten, dict):
        return {schluessel: _auf(wert, sprache) for schluessel, wert in daten.items()}
    if isinstance(daten, (list, tuple)):
        return [_auf(wert, sprache) for wert in daten]
    return daten


def meldung_von(fehler: BaseException) -> str:
    """
    Was eine Ausnahme sagt: ihr Satz, wo er ein :class:`T` ist und ihr Text
    ganz -- so kommt er am Ausgang übersetzt an --, sonst ihr Text.
    """
    satz = fehler.args[0] if len(fehler.args) == 1 else None
    return satz if isinstance(satz, T) and satz == str(fehler) else str(fehler)
