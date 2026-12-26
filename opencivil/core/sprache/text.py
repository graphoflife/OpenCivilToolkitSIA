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
Zwischenspeicher kennt eine Sprache. Die Werte liest der Satz, wo er
entsteht, wie der f-String: ``{p.name}`` bleibt der Name von damals, in
jeder Sprache, auch wenn die Platte später anders heisst.

Was einen Satz zu gewöhnlichem Text macht, verliert die Vorlage: f-String,
``+``, ``join``, ``.lower()``. Das ist Absicht. Der Rückfall ist der deutsche
Satz, nie ein Fehler, und die Prüfsprache (:data:`PRUEFSPRACHE`) findet ihn.
Ein Schlüssel wie ``f"bericht.{titel.lower()}"`` bleibt so von selbst
deutsch.

SÄTZE:
Was am Ausgang übersetzt wird, ist ein :class:`Satz`: ein ``T``, eine
Aufzählung (:func:`aufgezaehlt`), Teile mit einem Trenner dazwischen
(:func:`verbunden`), ein Satz mit grossem Anfang (:func:`satzanfang`) oder
ohne Punkt am Ende (:func:`ohne_punkt`), ein Begriff aus dem Lexikon. Eine
Vorlage hat nur ``T``. Wer Sätze zu einem verbindet, nimmt eines davon --
``join``, ``+`` und ein f-String gäben deutschen Text. Stehen unter den
Werten eines Satzes Teile, die kein Text sind -- Formeln in einer Zeile --,
zerlegt :class:`Gemischt` ihn erst am Ausgang, an den Stellen der Sprache.

VORLAGE:
Wie ``str.format``, nur mit Namen. Hinter dem Doppelpunkt gilt, was ein
f-String kennt (``{d:.2f}``, ``{n:>3}``, :func:`ist_formatangabe`), dazu
``{n:Lage|Lagen}``: die Einzahl oder die Mehrzahl, nach der Regel der
Sprache (:data:`EINZAHL`) -- Französisch nimmt auch für 0 die Einzahl. Eine
Vorlage, die nicht aufgeht, bricht schon ab, wo der Satz entsteht, nicht
erst am Ausgang.

ÜBERSETZUNG:
Je Sprache ein Paket neben diesem (``en/``, ``fr/``, ``it/``), darin
``SAETZE`` (:mod:`opencivil.core.sprache.teile`): zur deutschen Vorlage die
übersetzte, mit denselben Platzhaltern und ihren Fachbegriffen aus dem
Lexikon (:mod:`opencivil.core.sprache.lexikon`).
Geladen wird es erst, wenn ein Satz in diese Sprache soll. Fehlt eine
Vorlage, kommt der Satz deutsch an, seine Werte übersetzt. Was zur Sprache
der Vorlage gehört, bleibt dann deutsch: die Einzahl nach deutscher Regel,
ein Begriff in einer deutschen Form («einen Beton»).

ZUSAMMENHANG:
Ein Wort, das an zwei Stellen Verschiedenes heisst -- «Feld» einer Maske,
«Feld» eines Balkens --, bekommt an einer davon einen Zusammenhang:
``T("Feld", zusammenhang="maske")``, in der Seite ``t('Feld', {},
'maske')``. Auf Deutsch ist es derselbe Satz; übersetzt steht er unter dem
Schlüssel «Feld|maske» (:func:`schluessel`), und ohne Übersetzung dort
gilt die von «Feld». Ein Zusammenhang ist ein Name aus Kleinbuchstaben.

Eine Übersetzung, die nicht zu ihrer Vorlage passt -- andere Platzhalter,
eine Form, die ihre Sprache nicht kennt, eine offene Klammer --, lädt
nicht, und ihr Satz kommt wie ohne sie; was nicht passt, nennt
:func:`maengel`, ein Test wacht darüber. Geht eine Übersetzung erst mit den
Werten eines Satzes nicht auf, etwa ``{h:d}`` mit einer Kommazahl, kommt er
ebenso. Eine Übersetzung kostet so nie eine Antwort.
"""

from __future__ import annotations

import enum
import importlib
import numbers
import re
import string
from functools import lru_cache
from types import ModuleType
from typing import Any, Callable, Dict, FrozenSet, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.einheiten import fest
from opencivil.core.sprache.formen import FORMEN, GESCHLECHTER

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


class _Gelesen(string.Formatter):
    """Setzt eine Angabe mit Feldern darin (``{d:.{stellen}f}``) aus den gelesenen Werten."""

    def get_field(self, field_name: str, args: Sequence[Any],
                  kwargs: Mapping[str, Any]) -> Tuple[Any, str]:
        return kwargs[field_name], field_name


_GELESEN = _Gelesen()

#: Was hinter dem Doppelpunkt eines f-Strings stehen kann, jedes Stück nach
#: Wahl: die Ausrichtung mit ihrem Füllzeichen, das Vorzeichen, z, #, 0, die
#: Breite, ihre Gruppierung, die Stellen mit ihrer und die Art.
_FORMATANGABE = re.compile(
    r"(?:.?[<>=^])?[-+ ]?z?#?0?\d*[_,]?(?:\.\d+[_,]?)?[bcdeEfFgGnosxX%]?", re.DOTALL)


#: Eine feste Stellenzahl, ``.2f``: sie rundet wie jede Zahl, die dasteht (:func:`fest`).
_STELLEN = re.compile(r"\.(\d+)f")


def ist_formatangabe(angabe: str) -> bool:
    """
    Ob ``angabe`` hinter dem Doppelpunkt eine ist, wie ``format`` sie kennt:
    ``.2f``, ``>8``, auch ``|^10`` mit «|» als Füllzeichen. Was keine ist,
    sagt die Mehrzahl (``Lage|Lagen``), eine Form eines Begriffs (``einen``)
    oder eine Wahl nach seinem Geschlecht (``m=Neuer|f=Neue``).
    """
    return _FORMATANGABE.fullmatch(angabe) is not None


#: Ein Stück einer Vorlage: der Text davor, das Feld, seine Umwandlung
#: (``!r``) und seine Angabe (``.2f``); im letzten Stück kein Feld.
Stueck = Tuple[str, Optional[str], Optional[str], str]

# Jede Vorlage ist ein fester Text im Code oder in einer Übersetzung: es gibt
# so viele, wie dort stehen, rund 5000 je Sprache.
_GEMERKT = 1 << 15


@lru_cache(maxsize=_GEMERKT)
def _zerlegt(vorlage: str) -> Tuple[Stueck, ...]:
    """Die Stücke einer Vorlage, einmal je Vorlage."""
    return tuple((text, feld, umwandlung, angabe or "")
                 for text, feld, angabe, umwandlung in _FORMATIERER.parse(vorlage))


#: Der Name, mit dem ein Feld beginnt: ``p`` in ``{p.name}``, ``h`` in ``{h[1]}``.
_NAME = re.compile(r"[^.\[]*")


@lru_cache(maxsize=_GEMERKT)
def _felder(vorlage: str) -> Tuple[str, ...]:
    """
    Die Felder einer Vorlage, je einmal -- auch die in einer Angabe
    (``{d:.{stellen}f}``). Ein Feld ohne Namen (``{}``, ``{0}``) bricht ab:
    ein Satz bekommt seine Werte beim Namen.
    """
    felder: Dict[str, None] = {}
    for _, feld, _, angabe in _zerlegt(vorlage):
        if feld is None:
            continue
        if not _NAME.match(feld).group().isidentifier():
            raise ValueError(f"Ein Satz nennt jedes Feld beim Namen, nicht «{{{feld}}}».")
        felder[feld] = None
        felder.update(dict.fromkeys(_felder(angabe) if "{" in angabe else ()))
    return tuple(felder)


@lru_cache(maxsize=_GEMERKT)
def _schlicht(vorlage: str) -> bool:
    """
    Ob ``str.format_map`` die Vorlage allein setzt: jedes Feld ein Name, jede
    Angabe ohne «|», ohne Feld darin und ohne feste Stellen
    (:data:`_STELLEN`).
    """
    return all(feld is None or (feld.isidentifier() and "|" not in angabe and "{" not in angabe
                                and not _STELLEN.fullmatch(angabe))
               for _, feld, _, angabe in _zerlegt(vorlage))


def _gelesen(vorlage: str, werte: Mapping[str, Any]) -> Dict[str, Any]:
    """Je Feld der Vorlage sein Wert, gelesen wie ein f-String ihn liest: ``p.name``, ``h[1]``."""
    return {feld: werte[feld] if feld.isidentifier() else _FORMATIERER.get_field(feld, (), werte)[0]
            for feld in _felder(vorlage)}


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


# ===========================================================================
# Die Übersetzungen einer Sprache
# ===========================================================================


def _angabe_falsch(angabe: str, sprache: str) -> str:
    """
    Was an der Angabe ``angabe`` einer Übersetzung in ``sprache`` nicht
    stimmt -- leer, wenn ``format`` sie kennt, sie die Mehrzahl ist, eine
    Form der Sprache oder eine Wahl nach ihren Geschlechtern.
    """
    if "{" in angabe or ist_formatangabe(angabe) or angabe.lower() in FORMEN[sprache]:
        return ""
    if "=" in angabe:
        geschlechter = GESCHLECHTER[sprache] - {""}
        genannt = {teil.split("=", 1)[0] for teil in angabe.split("|")}
        moeglich = geschlechter | {f"{g}'" for g in geschlechter}
        if all("=" in teil for teil in angabe.split("|")) and geschlechter <= genannt <= moeglich:
            return ""
        return (f"die Wahl «{angabe}» nennt nicht je eines der Geschlechter "
                f"{', '.join(sorted(geschlechter)) or '(keine)'}")
    if "|" in angabe:
        return "" if angabe.count("|") == 1 else f"«{angabe}»: Einzahl|Mehrzahl, mit einem «|»"
    return f"die Angabe «{angabe}» kennt die Sprache nicht"


def _geprueft(deutsch: str, vorlage: str, sprache: str) -> Tuple[str, str]:
    """
    Die Übersetzung ``vorlage`` der deutschen Vorlage ``deutsch``, ihre
    Begriffe aufgelöst -- und was an ihr nicht stimmt, leer, wenn sie
    passt: dieselben Felder wie die deutsche, jede Angabe eine ihrer Sprache.
    """
    # Erst hier: das Lexikon baut auf diesem Modul.
    from opencivil.core.sprache.lexikon import aufgeloest
    try:
        uebersetzt = aufgeloest(vorlage, sprache)
        felder, deutsche = set(_felder(uebersetzt)), set(_felder(deutsch))
    except ValueError as fehler:
        return "", str(fehler)
    if felder != deutsche:
        return "", f"die Felder {sorted(felder)} statt {sorted(deutsche)}"
    for _, feld, umwandlung, angabe in _zerlegt(uebersetzt):
        if feld is not None and umwandlung and not ist_formatangabe(angabe):
            return "", f"nach «!{umwandlung}» gilt nur, was format kennt, nicht «{angabe}»"
        falsch = "" if feld is None else _angabe_falsch(angabe, sprache)
        if falsch:
            return "", falsch
    return uebersetzt, ""


@lru_cache(maxsize=None)
def _saetze(sprache: str) -> Dict[str, str]:
    """
    Die übersetzten Vorlagen einer Sprache, ihre Begriffe aufgelöst -- einmal
    je Sprache. Was nicht passt (:func:`maengel`), fehlt hier: sein Satz
    kommt wie ohne Übersetzung.
    """
    geprueft = ((deutsch, _geprueft(deutsch, vorlage, sprache))
                for deutsch, vorlage in sprachmodul(sprache).SAETZE.items())
    return {deutsch: vorlage for deutsch, (vorlage, falsch) in geprueft if not falsch}


def uebersetzungen(sprache: str) -> Mapping[str, str]:
    """
    Je deutsche Vorlage ihre Übersetzung in ``sprache``, die die Prüfung
    besteht -- für die Tafeln der Seite (:mod:`opencivil.web.seitensprache`).
    Deutsch hat keine: es ist die Vorlage.
    """
    return {} if sprache == "de" else _saetze(sprache)


def maengel(sprache: str) -> List[str]:
    """Was an den Übersetzungen einer Sprache nicht passt, je ein Satz."""
    return [f"«{deutsch}» ({sprache}): {falsch}"
            for deutsch, vorlage in sprachmodul(sprache).SAETZE.items()
            for _, falsch in [_geprueft(deutsch, vorlage, sprache)] if falsch]


#: Was im Schlüssel einer Übersetzung die Vorlage von ihrem Zusammenhang trennt.
ZUSAMMENHANG = "|"

_ZUSAMMENHANG_NAME = re.compile(r"[a-z_]+")


def schluessel(vorlage: str, zusammenhang: str = "") -> str:
    """
    Unter welchem Schlüssel die Übersetzung von ``vorlage`` in ihrem
    Zusammenhang steht: «Feld|maske», ohne einen die Vorlage selbst.
    """
    if not zusammenhang:
        return vorlage
    if not _ZUSAMMENHANG_NAME.fullmatch(zusammenhang):
        # Nicht «{zusammenhang}» im Satz: so heisst das Wort von T selbst.
        raise ValueError(T("Ein Zusammenhang ist ein Name aus Kleinbuchstaben, nicht «{name}».",
                           name=zusammenhang))
    return f"{vorlage}{ZUSAMMENHANG}{zusammenhang}"


def _vorlage_in(vorlage: str, sprache: str, zusammenhang: str = "") -> Tuple[str, str]:
    """
    Die Vorlage in ``sprache`` und die Sprache, in der sie steht: ihre
    Übersetzung in ihrem Zusammenhang, sonst ihre gewöhnliche, sonst die
    deutsche Vorlage. Die Prüfsprache steht für sich.
    """
    if sprache in ("de", PRUEFSPRACHE):
        return vorlage, sprache
    saetze = _saetze(sprache)
    uebersetzt = saetze.get(schluessel(vorlage, zusammenhang))
    if uebersetzt is None:
        uebersetzt = saetze.get(vorlage)
    return (vorlage, "de") if uebersetzt is None else (uebersetzt, sprache)


# ===========================================================================
# Setzen
# ===========================================================================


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
    if isinstance(wert, Satz):
        return wert.gesetzt(umwandlung, angabe, sprache, grammatik)
    if "|" in angabe and not ist_formatangabe(angabe):
        return _zahlform(wert, angabe, sprache, grammatik)
    gewaehlt = _wahlwort(wert)
    if umwandlung:
        wert = _FORMATIERER.convert_field(wert, umwandlung)
    stellen = _STELLEN.fullmatch(angabe) if isinstance(wert, float) else None
    text = fest(wert, int(stellen[1])) if stellen else format(wert, angabe)
    # In der Prüfsprache sichtbar, was eine Wahl als Wort einsetzt: «unten»
    # aus einer Zugseite bliebe in jeder Sprache deutsch (bis 2026-12-17 in
    # «traction unten»). Die Sprachprobe zählt es als deutsch.
    return f"⸢{text}⸣" if gewaehlt and sprache == PRUEFSPRACHE else text


def _wahlwort(wert: Any) -> bool:
    """Ob ``wert`` die Stellung einer Wahl ist, deren Wert ein Wort ist (kein Kürzel wie GZT)."""
    return (isinstance(wert, enum.Enum) and isinstance(wert.value, str)
            and bool(re.search(r"[^\W\d_]{3}", wert.value)) and not wert.value.isupper())


def _setzen(vorlage: str, werte: Mapping[str, Any], sprache: str, grammatik: str) -> str:
    """
    Die Vorlage mit den Werten ihrer Felder (:func:`_gelesen`), in
    ``sprache``. ``grammatik`` ist die Sprache, in der die Vorlage steht
    (:func:`_vorlage_in`): nach ihr richten sich die Einzahl und die Formen
    eines Begriffs.
    """
    if sprache == "de" and _schlicht(vorlage):
        return vorlage.format_map(werte)
    pruefen = sprache == PRUEFSPRACHE
    teile: List[str] = []
    for text, feld, umwandlung, angabe in _zerlegt(vorlage):
        if text:
            teile.append(f"‹{text}›" if pruefen else text)
        if feld is not None:
            if "{" in angabe:
                angabe = _GELESEN.vformat(angabe, (), werte)
            wert = werte[feld]
            teile.append(_im_satz(wert, _feld(wert, umwandlung, angabe, sprache, grammatik),
                                  "".join(teile), sprache))
    return "".join(teile)


# ===========================================================================
# Sätze
# ===========================================================================


class Satz(str):
    """
    Was am Ausgang übersetzt wird (:func:`auf`): als ``str`` deutsch, in jeder
    anderen Sprache, was :meth:`auf` sagt. Er ändert sich nie; eine Kopie ist
    er selbst, gespeichert wird er als deutscher Text.
    """

    __slots__ = ()

    def auf(self, sprache: str) -> str:
        """Der Satz in ``sprache``, als gewöhnlicher Text -- auf Deutsch er selbst."""
        return str.__str__(self) if sprache == "de" else self._in(sprache)

    def _in(self, sprache: str) -> str:
        raise NotImplementedError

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

    def __copy__(self) -> "Satz":
        return self

    def __deepcopy__(self, gesehen: Dict[int, Any]) -> "Satz":
        return self

    def __reduce__(self) -> Tuple[Any, ...]:
        """Gespeichert wird der deutsche Satz, als gewöhnlicher Text."""
        return (str, (str.__str__(self),))


class T(Satz):
    """
    Ein Satz aus einer Vorlage: als ``str`` deutsch, dazu die Vorlage, ihr
    Zusammenhang (siehe Dateikopf) und je Feld sein Wert, gelesen, wo der
    Satz entsteht.
    """

    __slots__ = ("vorlage", "werte", "zusammenhang")

    vorlage: str
    werte: Dict[str, Any]
    zusammenhang: str

    def __new__(cls, vorlage: str, /, *, zusammenhang: str = "", **werte: Any) -> "T":
        schluessel(vorlage, zusammenhang)
        gelesen = _gelesen(vorlage, werte)
        satz = super().__new__(cls, _setzen(vorlage, gelesen, "de", "de"))
        satz.vorlage = vorlage
        satz.werte = gelesen
        satz.zusammenhang = zusammenhang
        return satz

    def _in(self, sprache: str) -> str:
        vorlage, grammatik = _vorlage_in(self.vorlage, sprache, self.zusammenhang)
        if grammatik not in ("de", PRUEFSPRACHE):
            try:
                return _setzen(vorlage, self.werte, sprache, grammatik)
            except (TypeError, ValueError):
                # Geht die Übersetzung mit diesen Werten nicht auf: wie ohne sie, siehe Dateikopf.
                vorlage, grammatik = self.vorlage, "de"
        return _setzen(vorlage, self.werte, sprache, grammatik)


class Aufzaehlung(Satz):
    """«A, B und C» (:func:`aufgezaehlt`): die Teile und das Wort dazwischen, je übersetzt."""

    __slots__ = ("teile", "wort")

    teile: Tuple[str, ...]
    wort: Satz

    def __new__(cls, teile: Sequence[str], wort: Satz) -> "Aufzaehlung":
        satz = super().__new__(cls, _aufzaehlen(teile, wort))
        satz.teile = tuple(teile)
        satz.wort = wort
        return satz

    def _in(self, sprache: str) -> str:
        wort = self.wort.auf(sprache)
        teile: List[str] = []
        for i, teil in enumerate(self.teile):
            text = teil.auf(sprache) if isinstance(teil, Satz) else teil
            # Nach dem ersten steht jeder Teil mitten im Satz: «A, b und c».
            teile.append(_im_satz(teil, text, "…" if i else "", sprache))
        return _aufzaehlen(teile, wort)


class Satzanfang(Satz):
    """Ein Satz mit grossem Anfang (:func:`satzanfang`), in jeder Sprache."""

    __slots__ = ("satz",)

    satz: Satz

    def __new__(cls, satz: Satz) -> "Satzanfang":
        neu = super().__new__(cls, _gross(str.__str__(satz)))
        neu.satz = satz
        return neu

    def _in(self, sprache: str) -> str:
        return _gross(self.satz.auf(sprache), sprache)


class Beschriftung(Satz):
    """
    Ein Satz, der für sich mit grossem Anfang steht, eingesetzt aber mitten in
    einem anderen (:func:`beschriftung`).
    """

    __slots__ = ("satz",)

    satz: Satz

    def __new__(cls, satz: Satz) -> "Beschriftung":
        neu = super().__new__(cls, str.__str__(satz))
        neu.satz = satz
        return neu

    def _in(self, sprache: str) -> str:
        return self.satz.auf(sprache)


def _im_satz(wert: Any, text: str, davor: str, sprache: str) -> str:
    """
    ``text``, der übersetzte ``wert``, mit kleinem Anfang, wo er eine
    :class:`Beschriftung` ist und nicht am Anfang eines Satzes steht – ausser
    auf Deutsch und in der Prüfsprache.
    """
    if not _beginnt_mit_beschriftung(wert) or sprache in ("de", PRUEFSPRACHE):
        return text
    davor = davor.rstrip()
    return text if not davor or davor[-1] in ".!?\n" else _klein(text)


def _beginnt_mit_beschriftung(wert: Any) -> bool:
    """Ob ``wert`` eine :class:`Beschriftung` ist oder eine Aufzählung, die mit einer beginnt."""
    if isinstance(wert, Aufzaehlung):
        return bool(wert.teile) and _beginnt_mit_beschriftung(wert.teile[0])
    return isinstance(wert, Beschriftung)


class Verbunden(Satz):
    """
    Teile mit einem Trenner dazwischen, der in jeder Sprache derselbe ist
    (:func:`verbunden`): die Teile je übersetzt.
    """

    __slots__ = ("teile", "trenner")

    teile: Tuple[str, ...]
    trenner: str

    def __new__(cls, teile: Sequence[str], trenner: str) -> "Verbunden":
        satz = super().__new__(cls, trenner.join(teile))
        satz.teile = tuple(teile)
        satz.trenner = trenner
        return satz

    def _in(self, sprache: str) -> str:
        teile: List[str] = []
        for teil in self.teile:
            text = teil.auf(sprache) if isinstance(teil, Satz) else teil
            davor = self.trenner.join(teile) + (self.trenner if teile else "")
            teile.append(_im_satz(teil, text, davor, sprache))
        return self.trenner.join(teile)


#: Was zwischen Teilen in jeder Sprache gleich steht.
TRENNER = frozenset({" ", ", ", "\n", "\n\n", " – ", " · ", " + "})

#: Was nicht in jeder Sprache gleich steht -- im Französischen mit Leerzeichen
#: davor --, als Vorlage für zwei Teile.
_TRENNVORLAGEN = {"; ": lambda a, b: T("{a}; {b}", a=a, b=b),
             ": ": lambda a, b: T("{a}: {b}", a=a, b=b)}


def verbunden(teile: Sequence[str], trenner: str = " ") -> str:
    """
    ``trenner.join(teile)``, das seine Teile behält: ein Satz, wo einer der
    Teile einer ist, sonst gewöhnlicher Text. ``trenner`` ist einer, der in
    jeder Sprache gleich ist (:data:`TRENNER`), oder «; » und «: » -- sie
    gehen über eine Vorlage, Teil um Teil.
    """
    teile = tuple(teile)
    if trenner in _TRENNVORLAGEN:
        if not teile:
            return ""
        satz = teile[0]
        for teil in teile[1:]:
            satz = _TRENNVORLAGEN[trenner](satz, teil)
        return satz
    if trenner not in TRENNER:
        raise ValueError(T("«{trenner}» steht nicht in jeder Sprache gleich – dafür eine "
                           "Vorlage.", trenner=trenner))
    if any(isinstance(teil, Satz) for teil in teile):
        return Verbunden(teile, trenner)
    return trenner.join(teile)


class OhnePunkt(Satz):
    """Ein Satz ohne Punkt am Ende (:func:`ohne_punkt`), in jeder Sprache."""

    __slots__ = ("satz",)

    satz: Satz

    def __new__(cls, satz: Satz) -> "OhnePunkt":
        neu = super().__new__(cls, str.__str__(satz).removesuffix("."))
        neu.satz = satz
        return neu

    def _in(self, sprache: str) -> str:
        text = self.satz.auf(sprache)
        # In der Prüfsprache steht der Punkt in der Marke: «‹zu dünn.›».
        return text[:-2] + "›" if text.endswith(".›") else text.removesuffix(".")


class Eingesetzt(Satz):
    """
    Ein Satz, in dem ein Zeichen durch einen anderen Satz ersetzt ist
    (:func:`eingesetzt`) -- «#» durch «Schicht 2» --, in jeder Sprache.
    """

    __slots__ = ("satz", "zeichen", "einsatz")

    satz: str
    zeichen: str
    einsatz: str

    def __new__(cls, satz: str, zeichen: str, einsatz: str) -> "Eingesetzt":
        neu = super().__new__(cls, str.__str__(satz).replace(zeichen, str.__str__(einsatz)))
        neu.satz, neu.zeichen, neu.einsatz = satz, zeichen, einsatz
        return neu

    def _in(self, sprache: str) -> str:
        return auf(self.satz, sprache).replace(self.zeichen, auf(self.einsatz, sprache))


def eingesetzt(text: str, zeichen: str, einsatz: str) -> str:
    """
    ``text.replace(zeichen, einsatz)``, das einen Satz bleibt, wo ``text``
    oder ``einsatz`` einer ist -- ``str.replace`` gäbe gewöhnlichen,
    deutschen Text zurück. Ohne ``zeichen`` im Text: ``text`` selbst.
    """
    if zeichen not in text:
        return text
    if isinstance(text, Satz) or isinstance(einsatz, Satz):
        return Eingesetzt(text, zeichen, einsatz)
    return text.replace(zeichen, einsatz)


def ohne_punkt(text: str) -> str:
    """Der Satz ohne Punkt am Ende -- ein Satz (:class:`Satz`) in jeder Sprache."""
    return OhnePunkt(text) if isinstance(text, Satz) else text.removesuffix(".")


#: Wo in einem gemischten Satz (:class:`Gemischt`) ein Teil steht: Zeichen
#: aus dem privaten Bereich, die in keinem Text und keiner Übersetzung stehen.
_MARKE = re.compile("\ue000(\\d+)\ue001")


class Gemischt(list):
    """
    Ein Satz, unter dessen Werten Teile stehen, die kein Text sind -- die
    Formeln einer Zeile unter einem Bild: «Nachweisschnitt im Abstand {a}.»
    mit ``a`` einer Formel. Als Liste die Stücke des deutschen Satzes, Text
    und Teile der Reihe nach, je durch ``als``; am Ausgang (:func:`auf`)
    dieselbe Liste in der Sprache, die Teile dort, wo ihre Übersetzung sie
    hat. So bleibt die Zeile ein Satz mit einer Vorlage, statt in Stücke zu
    zerfallen, deren jedes für sich übersetzt würde.
    """

    __slots__ = ("satz", "teile", "als")

    satz: T
    teile: List[Any]
    als: Callable[[Any], Any]

    def __init__(self, satz: T, ist_teil: Callable[[Any], bool],
                 als: Callable[[Any], Any]) -> None:
        self.teile = []
        werte = dict(satz.werte)
        for feld, wert in satz.werte.items():
            if ist_teil(wert):
                werte[feld] = f"\ue000{len(self.teile)}\ue001"
                self.teile.append(wert)
        # Derselbe Satz, an den Stellen der Teile ihre Marken.
        self.satz = str.__new__(T, _setzen(satz.vorlage, werte, "de", "de"))
        self.satz.vorlage, self.satz.werte = satz.vorlage, werte
        self.satz.zusammenhang = satz.zusammenhang
        self.als = als
        super().__init__(self._stuecke(str.__str__(self.satz)))

    def _stuecke(self, text: str) -> List[Any]:
        return [self.als(self.teile[int(stueck)]) if i % 2 else self.als(stueck)
                for i, stueck in enumerate(_MARKE.split(text)) if i % 2 or stueck]

    def auf(self, sprache: str) -> List[Any]:
        """Die Stücke in ``sprache`` -- auf Deutsch die Liste selbst."""
        return self if sprache == "de" else self._stuecke(self.satz.auf(sprache))


#: Die Wörter zwischen den letzten zwei Teilen einer Aufzählung.
_WOERTER = {"und": T("und"), "oder": T("oder")}


def _aufzaehlen(teile: Sequence[str], wort: str) -> str:
    return f" {wort} ".join(filter(None, (", ".join(teile[:-1]), teile[-1])))


def aufgezaehlt(teile: Sequence[str], wort: str = "und") -> Satz:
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
    Ein Satz (:class:`Satz`) bekommt den grossen Anfang in jeder Sprache.
    """
    return Satzanfang(text) if isinstance(text, Satz) else _gross(text)


def beschriftung(text: str) -> str:
    """
    Ein Satz, der für sich steht und auch mitten in einem anderen: «Zug
    unten» als Titel, aber «Vergrösserungsfaktor, Zug unten». Auf Deutsch
    bleibt er, wie er ist – ein Nomen bleibt gross –, eingesetzt mitten in
    einen Satz beginnt er sonst klein: «Facteur d’amplification, traction en
    bas», nicht «…, Traction en bas» (:func:`_im_satz`). Ein Formelzeichen
    und eine Abkürzung (GZT, SIA) bleiben.
    """
    return Beschriftung(text) if isinstance(text, Satz) else text


def _klein(text: str) -> str:
    wort = text.split(maxsplit=1)[0].rstrip(",.;:") if text.strip() else ""
    if not wort or ist_zeichen(wort) or wort[1:2].isupper():
        return text
    return text[:1].lower() + text[1:]


def _gross(text: str, sprache: str = "de") -> str:
    wort = text.split(maxsplit=1)[0].rstrip(",.;:") if text.strip() else ""
    if ist_zeichen(wort) and wort not in _einbuchstabig(sprache):
        return text
    return text[:1].upper() + text[1:]


def _einbuchstabig(sprache: str) -> FrozenSet[str]:
    """
    Die Wörter aus einem Buchstaben, die keine Formelzeichen sind: «a», «à»,
    «è» (``EINBUCHSTABIG`` im Modul der Sprache).
    """
    return frozenset() if sprache == PRUEFSPRACHE else sprachmodul(sprache).EINBUCHSTABIG


def ist_zeichen(wort: str) -> bool:
    """
    Ob ``wort`` ein Formelzeichen ist, kein Wort: ein einzelner Buchstabe
    (h, b), eines mit Index (f_ck, α_min) oder eines mit einem griechischen
    Buchstaben (γ, Δt).
    """
    return len(wort) == 1 or "_" in wort or any("Ͱ" <= z <= "Ͽ" for z in wort)


# ===========================================================================
# Der Ausgang
# ===========================================================================

#: Was nie ein Satz ist und keinen enthält: am Ausgang geht es durch, wie es ist.
_SCHLICHT = frozenset({str, int, float, bool, type(None)})


class Uebersetzbar:
    """
    Ein Ding ausser einem Satz, das am Ausgang (:func:`auf`) in die Sprache
    kommt: etwa eine Zelle mit Mathematik, in der ein Wort steht
    (:class:`~opencivil.core.latex.Mathe`). :meth:`auf` gibt es in
    ``sprache`` zurück -- ein neues, oder sich selbst, wo nichts zu
    übersetzen ist.
    """

    __slots__ = ()

    def auf(self, sprache: str) -> Any:
        raise NotImplementedError


def auf(daten: Any, sprache: str) -> Any:
    """
    ``daten``, wie sie den Kern verlassen: jeder Satz (:class:`Satz`) darin
    als gewöhnlicher Text in ``sprache``. Die Schlüssel eines dict bleiben,
    wie sie sind -- sie sind Namen, keine Sätze. Eine Liste, ein Tupel, ein
    dict mit einem Satz darin kommt neu, von derselben Art (ein Tupel als
    gewöhnliches Tupel); eines ohne kommt selbst zurück, so auch eine lange
    Reihe von Zahlen. ``daten`` selbst ändert sich nie. Auf Deutsch kommt
    ``daten`` selbst zurück: dort ist jeder Satz schon, was er heisst.
    """
    return daten if sprache == "de" else _auf(daten, sprache)


def _auf(daten: Any, sprache: str) -> Any:
    if type(daten) in _SCHLICHT:
        return daten
    if isinstance(daten, (Satz, Gemischt, Uebersetzbar)):
        return daten.auf(sprache)
    if isinstance(daten, dict):
        werte = _neu(daten.values(), sprache)
        return daten if werte is None else dict(zip(daten, werte))
    if isinstance(daten, (list, tuple)):
        werte = _neu(daten, sprache)
        return daten if werte is None else (werte if isinstance(daten, list) else tuple(werte))
    return daten


def _neu(werte: Any, sprache: str) -> Optional[List[Any]]:
    """Die Werte, übersetzt -- ``None``, wo keiner sich ändert."""
    neu = [wert if type(wert) in _SCHLICHT else _auf(wert, sprache) for wert in werte]
    return None if all(a is b for a, b in zip(neu, werte)) else neu


def meldung_von(fehler: BaseException) -> str:
    """
    Was eine Ausnahme sagt: ihr Satz, wo er ein :class:`Satz` ist und ihr
    Text ganz -- so kommt er am Ausgang übersetzt an --, sonst ihr Text.
    """
    satz = fehler.args[0] if len(fehler.args) == 1 else None
    return satz if isinstance(satz, Satz) and satz == str(fehler) else str(fehler)
