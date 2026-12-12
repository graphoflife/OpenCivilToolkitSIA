"""
opencivil/core/sprache/lexikon.py -- die Fachbegriffe, damit jeder Satz
dasselbe Wort nimmt.

VERANTWORTUNG:
Ein Begriff heisst nach seiner deutschen Einzahl («Beton») und hat in jeder
Sprache sein Wort: Einzahl, Mehrzahl, Geschlecht, Quelle
(:class:`~opencivil.core.sprache.formen.Wort`, im Modul der Sprache unter
``WOERTER``). Ändert man es dort, folgen alle Sätze: wird «l’armature» zu
«le ferraillage», steht überall «du ferraillage» statt «de l’armature».

Zwei Wege führen einen Begriff in einen Satz:

- **In der Übersetzung** steht er in eckigen Klammern, mit seiner Form
  (:mod:`opencivil.core.sprache.formen`): «Il manque [Bewehrung:du].»
  Aufgelöst wird beim Laden der Sprache (:func:`aufgeloest`). Ohne
  Doppelpunkt bleibt eine eckige Klammer, was sie ist: «[kN]»,
  ``\\sqrt[3]{x}``.
- **Eingesetzt**, wo erst die Rechnung weiss, welcher Begriff es ist: als
  :class:`Begriff` unter den Werten eines Satzes. ``T("{art:einen}",
  art=Begriff("Beton"))`` gibt «einen Beton», mit der Übersetzung
  ``{art:un}`` «un béton». Hinter dem Doppelpunkt steht eine Form oder je
  Geschlecht ein Wort: ``{art:m=Neuer|f=Neue|n=Neues}``, mit ``m'`` vor
  einem Vokal (``{art:m=Nouveau|m'=Nouvel|f=Nouvelle}``). Mehrere Begriffe
  mit ihrem Artikel setzt :class:`Begriffe` ein: «kein Beton, Betonstahl oder
  Holz».

FEHLT ETWAS:
Fehlt einer Sprache das Wort, steht es deutsch da, ohne Artikel; eine Wahl
nach Geschlecht nimmt dann das männliche. Fehlt die Übersetzung des Satzes,
bleibt ein Begriff in einer deutschen Form deutsch wie der Satz um ihn:
«… einen Beton …». Einzahl und Mehrzahl ohne Artikel kennt jede Sprache --
sie kommen auch dann in der Sprache des Ausgangs.
"""

from __future__ import annotations

import re
from typing import Dict, Optional, Sequence, Tuple

from opencivil.core.sprache.formen import (
    FORMEN, GETEILTER_ARTIKEL, NEUTRALE_FORMEN, Wort, vokalisch, zerlegt)
from opencivil.core.sprache.text import (
    PRUEFSPRACHE, Satz, aufgezaehlt, ist_formatangabe, sprachmodul)


def woerter(sprache: str) -> Dict[str, Wort]:
    """Die Wörter einer Sprache, je Begriff."""
    return sprachmodul(sprache).WOERTER


def _wort(schluessel: str, sprache: str) -> Optional[Wort]:
    return woerter(sprache).get(schluessel)


class _Geformt(Satz):
    """
    Was eine Vorlage in eine Form setzt: ein Begriff oder mehrere. Als
    ``str`` deutsch, ohne Artikel.
    """

    __slots__ = ()

    def _in(self, sprache: str) -> str:
        return self.form("", sprache)

    def form(self, form: str, sprache: str) -> str:
        """
        In ``sprache`` und der Form ``form``: «einen Beton», «de l’armature».
        Gross geschrieben beginnt sie gross: ``Du`` -- «Du béton».
        """
        if sprache == PRUEFSPRACHE:
            return f"‹{self.form(form, 'de')}›"
        text = self._geformt(form, sprache)
        return text[:1].upper() + text[1:] if form[:1].isupper() else text

    def _geformt(self, form: str, sprache: str) -> str:
        raise NotImplementedError

    def gesetzt(self, umwandlung: Optional[str], angabe: str, sprache: str,
                grammatik: str) -> str:
        if umwandlung or ist_formatangabe(angabe):
            # Wie bei str.format: das Wort allein, umgewandelt oder eingepasst (``{art:<12}``).
            return super().gesetzt(umwandlung, angabe, sprache, grammatik)
        if grammatik != sprache and angabe.lower() not in NEUTRALE_FORMEN:
            sprache = grammatik
        return self.form(angabe, sprache)

    def __format__(self, angabe: str) -> str:
        """
        Im deutschen Satz, wie ``str.format`` ihn setzt: ``{art:einen}`` --
        «einen Beton»; eine Angabe, wie ``format`` sie kennt, gilt dem Wort
        allein (``{art:<12}``).
        """
        if ist_formatangabe(angabe):
            return format(str.__str__(self), angabe)
        return self.form(angabe, "de")


class Begriff(_Geformt):
    """
    Ein Begriff aus dem Lexikon, eingesetzt in einen Satz: als ``str`` seine
    deutsche Einzahl, am Ausgang sein Wort in der Sprache, in der Form, die
    die Vorlage verlangt.
    """

    __slots__ = ("schluessel",)

    schluessel: str

    def __new__(cls, schluessel: str) -> "Begriff":
        deutsch = _wort(schluessel, "de")
        if deutsch is None:
            raise ValueError(f"Den Begriff «{schluessel}» gibt es im Lexikon nicht.")
        begriff = str.__new__(cls, deutsch.einzahl)
        begriff.schluessel = schluessel
        return begriff

    def zerlegt(self, form: str, sprache: str) -> Tuple[str, str]:
        """
        Artikel und Wort in ``sprache`` und der Form ``form``; fehlt der
        Sprache das Wort, das deutsche ohne Artikel.
        """
        wort = _wort(self.schluessel, sprache)
        if wort is None:
            return zerlegt(_wort(self.schluessel, "de"), "pl" if form.lower() == "pl" else "", "de")
        return zerlegt(wort, form.lower(), sprache)

    def _geformt(self, form: str, sprache: str) -> str:
        if "=" in form:
            return self._nach_geschlecht(form, sprache)
        return "".join(self.zerlegt(form, sprache))

    def _nach_geschlecht(self, angabe: str, sprache: str) -> str:
        """``m=Neuer|f=Neue|n=Neues``: das Wort für das Geschlecht des Begriffs."""
        wahl = dict(teil.split("=", 1) for teil in angabe.split("|"))
        wort = _wort(self.schluessel, sprache)
        geschlecht = "m" if wort is None else wort.geschlecht
        if wort is not None and f"{geschlecht}'" in wahl and vokalisch(wort, sprache):
            return wahl[f"{geschlecht}'"]
        if geschlecht not in wahl:
            raise ValueError(f"«{angabe}» nennt kein Wort für «{self}» ({sprache}).")
        return wahl[geschlecht]


class Begriffe(_Geformt):
    """
    Begriffe einer Aufzählung, mit ihrem Artikel: ``{arten:kein}`` gibt «kein
    Beton, Betonstahl oder Holz» -- einen für alle, wo jeder denselben nimmt
    und die Sprache ihn teilt
    (:data:`~opencivil.core.sprache.formen.GETEILTER_ARTIKEL`), sonst je
    seinen: «kein Beton oder keine Flüssigkeit», «aucun béton ou aucun bois».
    """

    __slots__ = ("begriffe", "wort")

    begriffe: Tuple[Begriff, ...]
    wort: str

    def __new__(cls, begriffe: Sequence[Begriff], wort: str = "und") -> "Begriffe":
        liste = str.__new__(cls, aufgezaehlt(begriffe, wort))
        liste.begriffe = tuple(begriffe)
        liste.wort = wort
        return liste

    def _geformt(self, form: str, sprache: str) -> str:
        teile = [begriff.zerlegt(form, sprache) for begriff in self.begriffe]
        artikel = {vorne for vorne, _ in teile}
        if len(artikel) == 1 and sprache in GETEILTER_ARTIKEL:
            nomen = [nomen for _, nomen in teile]
            return artikel.pop() + aufgezaehlt(nomen, self.wort).auf(sprache)
        return aufgezaehlt(["".join(teil) for teil in teile], self.wort).auf(sprache)


#: Ein Begriff in einer Übersetzung: ``[Bewehrung:du]``.
_VERWEIS = re.compile(r"\[([^\[\]{}:]+):([^\[\]{}:]+)\]")


def aufgeloest(vorlage: str, sprache: str) -> str:
    """
    Die Vorlage einer Übersetzung mit ihren Begriffen: «Il manque
    [Bewehrung:du].» -- «Il manque de l’armature.» Ein Begriff, den es nicht
    gibt, eine Form, die die Sprache nicht kennt, und ein Wort, das ihr
    fehlt, brechen ab: die Übersetzung nennt den Begriff selbst, sein Wort
    gehört in ihre Sprache.
    """
    def ersetzt(treffer: "re.Match[str]") -> str:
        schluessel, form = treffer.groups()
        begriff = Begriff(schluessel)
        if form.lower() not in FORMEN[sprache]:
            raise ValueError(f"«{treffer[0]}»: die Form «{form}» gibt es in «{sprache}» nicht.")
        if _wort(schluessel, sprache) is None:
            raise ValueError(f"«{treffer[0]}»: das Wort fehlt in «{sprache}».")
        return begriff.form(form, sprache)
    return _VERWEIS.sub(ersetzt, vorlage)
