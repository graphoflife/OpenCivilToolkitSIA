"""
opencivil/core/sprache/formen.py -- wie ein Wort mit seinem Artikel heisst,
je Sprache.

VERANTWORTUNG:
«l’armature», «de l’armature», «du béton»; «lo sforzo», «dello sforzo»,
«dell’acciaio»; «an anchor»; «einen Beton», «eine Flüssigkeit». Feste Regeln,
kein Wörterbuch: welchen Artikel ein Wort nimmt, sagen sein Geschlecht und
sein Anlaut (:class:`Wort`). Die Wörter selbst stehen im Modul ihrer Sprache
(``WOERTER``), die Begriffe darüber im Lexikon
(:mod:`opencivil.core.sprache.lexikon`).

FORMEN:
Eine Form heisst nach ihrem Artikel vor einem männlichen Wort, und so steht
sie in einer Vorlage: ``{art:du}`` gibt «du béton» und «de la maçonnerie»,
``{art:des}`` «des bétons». Dazu in jeder Sprache ``sg`` und ``pl``: das
Wort allein, in der Einzahl oder der Mehrzahl (:data:`NEUTRALE_FORMEN`).
Welche Formen eine Sprache kennt, sagt :data:`FORMEN`. Das Deutsche hat
keinen Genitiv: «des Betons» braucht eine Endung, die kein Wort kennt.
Das Englische nur «a»: «the» und «no» ändern sich nie und stehen in der
Vorlage selbst.

ANLAUT:
Vor einem Vokal wird ein französischer Artikel verkürzt (l’, d’), ein
englischer heisst «an», ein italienischer l’. Ob ein Wort so anlautet, liest
:func:`vokalisch` aus der Schrift: auf Französisch und Italienisch zählt ein
h als stumm. Wo die Schrift täuscht, sagt es das Wort selbst
(:attr:`Wort.anlaut`): «hauteur» mit h aspiré, «unit» mit einem Konsonanten.
Auf Italienisch nimmt ein Wort auf s mit Konsonant, z, x, y, gn, ps oder pn
«lo» und «uno» (:func:`lo_anlaut`), ebenso «iato» -- dort von Hand.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, FrozenSet, Optional, Tuple

#: Die Geschlechter, die ein Wort je Sprache haben kann; englische Wörter
#: haben keines.
GESCHLECHTER: Dict[str, FrozenSet[str]] = {
    "de": frozenset("mfn"), "en": frozenset({""}), "fr": frozenset("mf"), "it": frozenset("mf")}

#: Wo ein Artikel, den alle Teile einer Aufzählung nehmen, nur einmal steht:
#: «kein Beton, Betonstahl oder Holz», «a slab or wall». Auf Französisch und
#: Italienisch steht er vor jedem: «aucun béton ou aucun bois».
GETEILTER_ARTIKEL = frozenset({"de", "en"})

_ANLAUTE = ("", "vokal", "konsonant", "lo")


@dataclass(frozen=True)
class Wort:
    """Ein Begriff in einer Sprache."""

    einzahl: str
    mehrzahl: str
    geschlecht: str
    """«m», «f» oder «n»; auf Englisch leer (:data:`GESCHLECHTER`)."""

    anlaut: str = ""
    """
    Leer, wo die Schrift den Anlaut sagt (:func:`vokalisch`); sonst «vokal»,
    «konsonant» oder auf Italienisch «lo» (:func:`lo_anlaut`).
    """

    quelle: str = ""
    """Woher das Wort stammt; leer, solange es nicht nachgeschlagen ist."""

    unsicher: str = ""
    """
    Warum das Wort nicht sicher ist, mit dem, was sonst in Frage kommt --
    leer, wo eine Quelle es nennt und keine andere widerspricht. Die Seite
    «Lexikon» im Notizbuch zeigt es.
    """

    def __post_init__(self) -> None:
        if self.anlaut not in _ANLAUTE:
            raise ValueError(f"«{self.einzahl}»: den Anlaut «{self.anlaut}» gibt es nicht.")


_VOKALE = frozenset("aeiouàâäáéèêëíìîïóòôöúùûüœæ")


def vokalisch(wort: Wort, sprache: str) -> bool:
    """
    Ob ``wort`` mit einem Vokal anlautet: nach seiner Angabe, sonst nach der
    Schrift -- ein h zählt auf Französisch und Italienisch als stumm, ein y
    auf Französisch als Vokal.
    """
    if wort.anlaut:
        return wort.anlaut == "vokal"
    erster = wort.einzahl[:1].lower()
    return (erster in _VOKALE or (erster == "h" and sprache in ("fr", "it"))
            or (erster == "y" and sprache == "fr"))


def lo_anlaut(wort: Wort) -> bool:
    """Ob ein italienisches Wort «lo» und «uno» nimmt: s mit Konsonant, z, x, y, gn, ps, pn."""
    if wort.anlaut:
        return wort.anlaut == "lo"
    anfang = wort.einzahl[:2].lower()
    return ((anfang[:1] == "s" and len(anfang) == 2 and anfang[1] not in _VOKALE)
            or anfang[:1] in ("z", "x", "y") or anfang in ("gn", "ps", "pn"))


#: Eine Form: aus dem Wort der Artikel davor, mit seinem Leerzeichen oder
#: Apostroph, und das Wort selbst.
Form = Callable[[Wort], Tuple[str, str]]


def _deutsch(maennlich: str, weiblich: str, saechlich: str) -> Form:
    def form(wort: Wort) -> Tuple[str, str]:
        artikel = {"m": maennlich, "f": weiblich, "n": saechlich}[wort.geschlecht]
        return f"{artikel} ", wort.einzahl
    return form


def _englisch_a(wort: Wort) -> Tuple[str, str]:
    return ("an " if vokalisch(wort, "en") else "a "), wort.einzahl


def _franzoesisch(maennlich: str, weiblich: str, vokal: Optional[str] = None,
                  mehrzahl: bool = False) -> Form:
    """Ein französischer Artikel; ``vokal`` vor einem Vokal, in beiden Geschlechtern."""
    def form(wort: Wort) -> Tuple[str, str]:
        if vokal is not None and vokalisch(wort, "fr"):
            artikel = vokal
        else:
            artikel = weiblich if wort.geschlecht == "f" else maennlich
        return artikel, wort.mehrzahl if mehrzahl else wort.einzahl
    return form


def _italienischer_artikel(wort: Wort, mehrzahl: bool) -> str:
    """Der bestimmte Artikel eines italienischen Worts: il, lo, l’, la, i, gli oder le."""
    if wort.geschlecht == "f":
        return "le" if mehrzahl else ("l’" if vokalisch(wort, "it") else "la")
    if mehrzahl:
        return "gli" if lo_anlaut(wort) or vokalisch(wort, "it") else "i"
    return "l’" if vokalisch(wort, "it") else ("lo" if lo_anlaut(wort) else "il")


#: Was vom bestimmten Artikel bleibt, wenn eine Präposition mit ihm
#: verschmilzt: de + il = del, de + lo = dello, de + l’ = dell’ und so fort.
_VERSCHMOLZEN = {"il": "l ", "lo": "llo ", "l’": "ll’", "la": "lla ", "i": "i ",
                 "gli": "gli ", "le": "lle "}


def _italienisch(vorsilbe: Optional[str], mehrzahl: bool) -> Form:
    """Ein italienischer bestimmter Artikel, allein oder mit einer Präposition: del, nello."""
    def form(wort: Wort) -> Tuple[str, str]:
        artikel = _italienischer_artikel(wort, mehrzahl)
        if vorsilbe is not None:
            vorne = vorsilbe + _VERSCHMOLZEN[artikel]
        else:
            vorne = artikel if artikel.endswith("’") else f"{artikel} "
        return vorne, wort.mehrzahl if mehrzahl else wort.einzahl
    return form


def _italienisch_unbestimmt(stamm: str) -> Form:
    """un, uno, una, un’ -- und so «nessun»: nessun, nessuno, nessuna, nessun’."""
    def form(wort: Wort) -> Tuple[str, str]:
        if wort.geschlecht == "f":
            artikel = f"{stamm}’" if vokalisch(wort, "it") else f"{stamm}a "
        else:
            artikel = f"{stamm}o " if lo_anlaut(wort) else f"{stamm} "
        return artikel, wort.einzahl
    return form


#: Die italienischen Präpositionen, die mit dem Artikel verschmelzen: die
#: Form in der Einzahl, in der Mehrzahl und was von der Präposition bleibt.
_PRAEPOSITIONEN = (("del", "dei", "de"), ("al", "ai", "a"), ("dal", "dai", "da"),
                   ("nel", "nei", "ne"), ("sul", "sui", "su"))

_REGELN: Dict[str, Dict[str, Form]] = {
    "de": {
        "der": _deutsch("der", "die", "das"),
        "den": _deutsch("den", "die", "das"),
        "dem": _deutsch("dem", "der", "dem"),
        "ein": _deutsch("ein", "eine", "ein"),
        "einen": _deutsch("einen", "eine", "ein"),
        "einem": _deutsch("einem", "einer", "einem"),
        "kein": _deutsch("kein", "keine", "kein"),
        "keinen": _deutsch("keinen", "keine", "kein"),
        "keinem": _deutsch("keinem", "keiner", "keinem"),
    },
    "en": {"a": _englisch_a},
    "fr": {
        "le": _franzoesisch("le ", "la ", "l’"),
        "les": _franzoesisch("les ", "les ", mehrzahl=True),
        "un": _franzoesisch("un ", "une "),
        "du": _franzoesisch("du ", "de la ", "de l’"),
        "des": _franzoesisch("des ", "des ", mehrzahl=True),
        "au": _franzoesisch("au ", "à la ", "à l’"),
        "aux": _franzoesisch("aux ", "aux ", mehrzahl=True),
        "de": _franzoesisch("de ", "de ", "d’"),
        "aucun": _franzoesisch("aucun ", "aucune "),
    },
    "it": {
        "il": _italienisch(None, False),
        "i": _italienisch(None, True),
        **{einzahl: _italienisch(vorsilbe, False) for einzahl, _, vorsilbe in _PRAEPOSITIONEN},
        **{mehrzahl: _italienisch(vorsilbe, True) for _, mehrzahl, vorsilbe in _PRAEPOSITIONEN},
        "un": _italienisch_unbestimmt("un"),
        "nessun": _italienisch_unbestimmt("nessun"),
    },
}

#: Die Formen, die jede Sprache kennt: das Wort allein, ohne Artikel.
NEUTRALE_FORMEN = frozenset({"", "sg", "pl"})

#: Die Formen jeder Sprache, klein geschrieben; gross geschrieben beginnen
#: sie gross.
FORMEN: Dict[str, FrozenSet[str]] = {
    sprache: frozenset(regeln) | NEUTRALE_FORMEN for sprache, regeln in _REGELN.items()}


def zerlegt(wort: Wort, form: str, sprache: str) -> Tuple[str, str]:
    """
    ``wort`` in der Form ``form`` (klein geschrieben): der Artikel davor,
    mit seinem Leerzeichen oder Apostroph, und das Wort -- («de l’»,
    «armature»).
    """
    if form in ("", "sg"):
        return "", wort.einzahl
    if form == "pl":
        return "", wort.mehrzahl
    regel = _REGELN[sprache].get(form)
    if regel is None:
        raise ValueError(f"Die Form «{form}» gibt es in der Sprache «{sprache}» nicht.")
    return regel(wort)
