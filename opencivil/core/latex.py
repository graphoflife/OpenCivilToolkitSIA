"""
opencivil/core/latex.py -- Bausteine fuer die LaTeX-Ausgabe von Berechnungen.

VERANTWORTUNG:
Nimmt einer Berechnung die *mechanische* Haelfte der LaTeX-Arbeit ab. Von Hand
geschrieben wird nur die **analytische** Form einer Formel; die Fassung "mit
Zahlen und Einheiten" wird daraus automatisch erzeugt, indem die Platzhalter
durch die tatsaechlichen Werte ersetzt werden.

Damit verschwindet die schlimmste Doppelspurigkeit des alten Codes, in dem
jede Formel zweimal getippt wurde -- einmal symbolisch, einmal numerisch --
und beide Fassungen unbemerkt auseinanderlaufen konnten.

PLATZHALTER:
In der Vorlage steht ``@name`` fuer eine Eingabe. Wo der Name an ein Zeichen
grenzt, das noch zum Namen gehoeren koennte, schreibt man ``@{name}``::

    r"\\frac{@eta_fc \\cdot @f_ck}{@gamma_c}"

    symbolisch -> \\frac{\\eta_{fc} \\cdot f_{ck}}{\\gamma_c}
    numerisch  -> \\frac{0.933 \\cdot 30\\,\\mathrm{N/mm^2}}{1.5}

EIGENSTAENDIG NUTZBAR::

    from opencivil.core.latex import Formelzeile
    zeile = Formelzeile.bauen(ergebnis, r"@a \\cdot @b", {"a": wert_a, "b": wert_b})
    print(zeile.einzeilig())
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Iterable, Mapping, Optional, Sequence, Tuple, Union

from opencivil.core.einheiten import EINHEITSLOS, Einheit
from opencivil.core.sprache.text import Satz, T, Uebersetzbar, auf
from opencivil.core.wert import Wert

#: ``@name`` oder ``@{name}`` -- auch der Formelbaum liest damit.
PLATZHALTER = re.compile(r"@\{([A-Za-z_][A-Za-z0-9_]*)\}|@([A-Za-z_][A-Za-z0-9_]*)")

_SONDERZEICHEN = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}",
    "{": r"\{",
    "}": r"\}",
}


class LatexFehler(Exception):
    """Fehler beim Aufbau einer LaTeX-Ausgabe."""


def text_latex(text: str) -> str:
    """
    Maskiert Sonderzeichen fuer den Fliesstext.

    Umlaute bleiben unangetastet -- die Praeambel des Berichts stellt UTF-8
    ein, damit 'Ueberdeckung' auch als 'Überdeckung' gesetzt werden kann.
    """
    return "".join(_SONDERZEICHEN.get(z, z) for z in text)


def als_text(text: str) -> str:
    """
    Verpackt Klartext fuer die Mathematikumgebung.

    **Immer hierdurch**, nie ``\\text{...}`` von Hand um eine Zeichenkette
    legen, die nicht buchstabiert im Quelltext steht. Namen kommen aus dem
    Projekt oder aus einer Berechnung und enthalten Zeichen wie ``_``, die auch
    im Textmodus Befehle sind: ``M_Rd(N=0)`` bringt KaTeX zum Abbruch, und
    dann steht im Bericht der rohe Quelltext statt der Beschriftung.

    Ein Satz (:class:`~opencivil.core.sprache.text.Satz`) bleibt einer
    (:class:`TextInFormel`): in jeder Sprache erst uebersetzt, dann
    maskiert. Bis 2026-12-17 wurde er hier gewoehnlicher, deutscher Text.
    Wo er in einer Formel steht, verbindet sie :func:`formeltext`.
    """
    if isinstance(text, Satz):
        return TextInFormel(text)
    return rf"\text{{{text_latex(text)}}}"


class TextInFormel(Satz):
    """``\\text{…}`` um einen Satz (:func:`als_text`), in jeder Sprache maskiert."""

    __slots__ = ("satz",)

    satz: Satz

    def __new__(cls, satz: Satz) -> "TextInFormel":
        neu = super().__new__(cls, rf"\text{{{text_latex(str.__str__(satz))}}}")
        neu.satz = satz
        return neu

    def _in(self, sprache: str) -> str:
        return rf"\text{{{text_latex(self.satz.auf(sprache))}}}"


class Formeltext(Satz):
    """
    Eine Formel aus Stuecken LaTeX, von denen manche Saetze sind
    (:func:`formeltext`): in jeder Sprache dieselben Stuecke, die Saetze
    uebersetzt. Der Rahmen ist keine Vorlage -- er hat keine Woerter.
    """

    __slots__ = ("teile", "trenner")

    teile: Tuple[str, ...]
    trenner: str

    def __new__(cls, teile: Sequence[str], trenner: str) -> "Formeltext":
        neu = super().__new__(cls, trenner.join(teile))
        neu.teile, neu.trenner = tuple(teile), trenner
        return neu

    def _in(self, sprache: str) -> str:
        return self.trenner.join(auf(teil, sprache) for teil in self.teile)


def formeltext(teile: Sequence[str], trenner: str = "") -> str:
    """
    ``trenner.join(teile)`` fuer LaTeX, das die Saetze darin behaelt -- etwa
    das Urteil hinter einem Nachweis, ``\\Rightarrow \\text{erfüllt}``. Ein
    f-String oder ``join`` gaebe gewoehnlichen, deutschen Text. Ohne Satz
    unter den Teilen gewoehnlicher Text.
    """
    teile = tuple(teile)
    if any(isinstance(teil, Satz) for teil in teile):
        return Formeltext(teile, trenner)
    return trenner.join(teile)


#: Ein Name im Index: ``\alpha_{eff,x,\text{Feld}}``, ``f_{cd,\text{C30/37}}``.
_NAME_IM_INDEX = re.compile(r",\\text\{[^{}]*\}")


def ohne_namen_im_index(symbol: str) -> str:
    """
    Das Symbol ohne Sorte und Fall im Index: ``f_{cd,\text{C30/37}}`` ->
    ``f_{cd}``. Das Gegenstueck zu :func:`opencivil.material.basis.mit_index`
    und zu den Fallnamen, die ein Nachweis an seine Symbole haengt.
    """
    return _NAME_IM_INDEX.sub("", symbol)


def platzhalter_namen(vorlage: str) -> list[str]:
    """Liefert alle in einer Vorlage vorkommenden Platzhalternamen."""
    namen: list[str] = []
    for geklammert, blank in PLATZHALTER.findall(vorlage):
        name = geklammert or blank
        if name not in namen:
            namen.append(name)
    return namen


#: Nach diesen Zeichen braucht eine negative Zahl eine Klammer: ``a - (-5)``,
#: ``a \\cdot (-5)`` -- und nach einer Winkelfunktion, ``\\sin(-5°)``. Am
#: Anfang eines Ausdrucks nicht: ``-300 - (-1484.6)``.
_RECHENZEICHEN = ("+", "-", r"\cdot", r"\times", "/", r"\sin", r"\cos", r"\tan", r"\cot")


def _ersetzen(vorlage: str, ersatz) -> str:
    """
    Ersetzt alle Platzhalter mittels ``(name, hoch, nach_rechenzeichen) -> str``.

    ``hoch`` sagt, ob hinter dem Platzhalter ein Exponent steht: ``@h^{2}``
    braucht mit Zahl und Einheit eine Klammer, ``(300 mm)^2`` und nicht
    ``300 mm^2``. ``nach_rechenzeichen``, ob davor ein Rechenzeichen steht --
    dann braucht eine negative Zahl eine. Ist ein Ersatz ein Satz -- ein
    Symbol mit einem Wort, ``\\text{OK innere untere Lage}`` --, bleibt die
    Formel einer (:func:`formeltext`).
    """
    teile, ende = [], 0
    for m in PLATZHALTER.finditer(vorlage):
        davor = vorlage[:m.start()].rstrip()
        teile += [vorlage[ende:m.start()],
                  ersatz(m.group(1) or m.group(2), vorlage.startswith("^", m.end()),
                         davor.endswith(_RECHENZEICHEN))]
        ende = m.end()
    teile.append(vorlage[ende:])
    return formeltext(teile)


def _pruefe_vollstaendig(vorlage: str, eingaben: Mapping[str, Wert], kontext: str) -> None:
    fehlend = [n for n in platzhalter_namen(vorlage) if n not in eingaben]
    if fehlend:
        raise LatexFehler(
            f"{kontext}: Die Vorlage verwendet Platzhalter {fehlend}, zu denen keine "
            f"Eingabe uebergeben wurde. Bekannt sind: {sorted(eingaben)}."
        )


def platzhalter_symbol(wert: Wert, hoch: bool) -> str:
    """
    Wie ein Platzhalter mit seinem Symbol dasteht; ``hoch``: vor einem
    Exponenten. Ein Symbol mit eigenem Hochindex vertraegt keinen zweiten.
    """
    symbol = wert.symbol
    return formeltext(("{", symbol, "}")) if hoch and "^" in symbol else symbol


def einsetzen_symbolisch(
    vorlage: str, eingaben: Mapping[str, Wert], kontext: str = "Formel"
) -> str:
    """Ersetzt die Platzhalter durch die Symbole der Eingaben."""
    _pruefe_vollstaendig(vorlage, eingaben, kontext)
    return _ersetzen(vorlage, lambda name, hoch, _: platzhalter_symbol(eingaben[name], hoch))


def _blank(wert: Wert, einheit: Einheit) -> str:
    """
    Die Zahl eines Werts in einer anderen Einheit, ohne diese dazuzuschreiben.

    Die Stellen wandern mit: 248.1 mm auf eine Stelle sind in Metern 0.2481,
    nicht 0.2 -- sonst ginge in der Herleitung Genauigkeit verloren, die die
    Rechnung hatte.
    """
    verschiebung = round(math.log10(wert.einheit.faktor / einheit.faktor))
    return wert.groesse.formatiert(max(0, wert.stellen - verschiebung), einheit)


def platzhalter_zahl(wert: Wert, empirisch: Optional[Einheit], hoch: bool,
                     nach_rechenzeichen: bool) -> str:
    """
    Wie ein Platzhalter mit seiner Zahl dasteht: samt Einheit, in einer
    empirischen Formel als blanke Zahl in der Einheit ``empirisch``.

    Eine negative Zahl wird hinter einem Rechenzeichen und vor einem
    Exponenten geklammert, damit nicht ``a \\cdot -5`` entsteht; am Anfang
    eines Ausdrucks waere die Klammer reine Unruhe. Vor einem Exponenten
    braucht auch eine Zahl mit Einheit eine: ``(300 mm)^2``, nicht ``300 mm^2``.
    """
    blank = empirisch is not None or wert.einheit is EINHEITSLOS
    text = _blank(wert, empirisch) if empirisch is not None else wert.zahl_latex()
    negativ = wert.groesse.si < 0
    if (negativ and (nach_rechenzeichen or hoch)) or (hoch and not blank):
        return f"\\left({text}\\right)"
    return text


def einsetzen_numerisch(
    vorlage: str, eingaben: Mapping[str, Wert], kontext: str = "Formel",
    *, empirisch: Optional[Mapping[str, Einheit]] = None,
) -> str:
    """
    Ersetzt die Platzhalter durch Zahlenwerte samt Einheit
    (:func:`platzhalter_zahl`).

    ``empirisch`` nennt die Eingaben einer dimensionell inhomogenen
    Normformel mit der Einheit, in der die Norm sie verlangt. Sie stehen als
    blanke Zahl in dieser Einheit da: ``\\sqrt{30}`` und nicht
    ``\\sqrt{30\\,\\mathrm{N}/\\mathrm{mm}^{2}}`` -- die Wurzel einer
    Spannung gibt es nicht, und so zu tun waere falsch.
    """
    _pruefe_vollstaendig(vorlage, eingaben, kontext)
    empirisch = empirisch or {}
    return _ersetzen(vorlage, lambda name, hoch, nach: platzhalter_zahl(
        eingaben[name], empirisch.get(name), hoch, nach))


def einheitenhinweis(paare: Iterable[Tuple[str, Einheit]]) -> str:
    """
    In welchen Einheiten die blanken Zahlen einer empirischen Formel stehen,
    je ``(Symbol, Einheit)``: ``\\quad \\left(d\\ \\text{in}\\ \\mathrm{mm}\\right)``
    -- am Ende ihrer Zeile, sonst liessen sie sich nicht lesen. Leer ohne.
    """
    teile = [formeltext((symbol, r"\ ", als_text(T("in", zusammenhang="einheit")), r"\ ",
                         einheit.latex))
             for symbol, einheit in paare if einheit is not EINHEITSLOS]
    if not teile:
        return ""
    return formeltext((r"\quad \left(", formeltext(teile, r",\ "), r"\right)"))


# ===========================================================================
# Sichtbare Breite
# ===========================================================================

#: Wie breit eine Formel gesetzt hoechstens sein darf, damit sie auf einer
#: Zeile steht -- in Zeichen, wie :func:`sichtbare_breite` sie zaehlt. Etwa
#: das, was auf einer A4-Seite und in der rechten Tafel noch Platz hat.
ZEILENBREITE = 60.0

#: Befehle ohne eigene Breite: Formatierung, oder ihr Argument steht fuer sie.
_OHNE_BREITE = {"left", "right", "mathrm", "text", "operatorname", "mathbf",
                "mathit", "displaystyle", "textstyle", "big", "Big", "bigl",
                "bigr", "Bigl", "Bigr", "limits", "nolimits"}
#: Operatoren, die mit ihren Buchstaben dastehen.
_WOERTER = {"min", "max", "sin", "cos", "tan", "cot", "log", "ln", "exp",
            "lim", "sup", "inf"}
#: Zwischenraeume, in Zeichen.
_RAEUME = {",": 0.2, ":": 0.25, ";": 0.3, "!": 0.0, " ": 0.3,
           "quad": 1.0, "qquad": 2.0}
#: Relationen und Pfeile stehen mit Luft auf beiden Seiten, Rechenzeichen
#: mit etwas weniger.
_RELATIONEN = {"le", "ge", "leq", "geq", "approx", "neq", "equiv",
               "Rightarrow", "Leftarrow", "rightarrow", "leftarrow", "to"}
_BINAER = {"cdot", "times", "pm", "mp"}
_BEFEHL = re.compile(r"\\([A-Za-z]+|.)")


def _gruppe(s: str, i: int) -> tuple[str, int]:
    """Das Argument ab ``i``: eine ``{...}``-Gruppe oder ein einzelnes Zeichen."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "\\":
        treffer = _BEFEHL.match(s, i)
        return treffer.group(0), treffer.end()
    if s[i] != "{":
        return s[i], i + 1
    tiefe = 0
    for j in range(i, len(s)):
        if s[j] == "{" and (j == 0 or s[j - 1] != "\\"):
            tiefe += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            tiefe -= 1
            if tiefe == 0:
                return s[i + 1:j], j + 1
    return s[i + 1:], len(s)


def sichtbare_breite(latex: str) -> float:
    """
    Ungefaehr, wie breit eine Formel gesetzt wird -- in Zeichen.

    Gezaehlt wird, was man sieht: ein Bruch so breit wie sein breiterer Teil,
    Hoch- und Tiefgestelltes kleiner, ``\\alpha`` oder ``\\cdot`` als ein
    Zeichen, Formatierung (``\\left``, ``\\,``, ``\\mathrm``, die Klammern
    einer Gruppe) fast nichts. Eine Umgebung mit Zeilen ist so breit wie ihre
    breiteste Zeile.
    """
    breite = 0.0
    i = 0
    while i < len(latex):
        zeichen = latex[i]
        if zeichen == "\\":
            treffer = _BEFEHL.match(latex, i)
            name, i = treffer.group(1), treffer.end()
            if name in ("frac", "tfrac", "dfrac"):
                oben, i = _gruppe(latex, i)
                unten, i = _gruppe(latex, i)
                faktor = 0.8 if name == "tfrac" else 1.0
                breite += faktor * max(sichtbare_breite(oben), sichtbare_breite(unten)) + 0.4
            elif name == "sqrt":
                if i < len(latex) and latex[i] == "[":
                    i = latex.index("]", i) + 1
                inhalt, i = _gruppe(latex, i)
                breite += sichtbare_breite(inhalt) + 1.0
            elif name == "begin":
                umgebung, i = _gruppe(latex, i)
                if umgebung == "array":
                    _, i = _gruppe(latex, i)
                ende = latex.find(rf"\end{{{umgebung}}}", i)
                ende = len(latex) if ende < 0 else ende
                zeilen = latex[i:ende].split("\\\\")
                breite += max(sichtbare_breite(z) for z in zeilen)
                breite += 1.0 if umgebung == "cases" else 0.0
                i = ende + len(rf"\end{{{umgebung}}}")
            elif name in _OHNE_BREITE:
                pass
            elif name in _RAEUME:
                breite += _RAEUME[name]
            elif name in _WOERTER:
                breite += len(name)
            elif name in _RELATIONEN:
                breite += 2.0
            elif name in _BINAER:
                breite += 1.6
            else:
                breite += 1.0
        elif zeichen in "^_":
            inhalt, i = _gruppe(latex, i + 1)
            breite += 0.7 * sichtbare_breite(inhalt)
        else:
            i += 1
            if zeichen in "=<>":
                breite += 2.0
            elif zeichen in "+-":
                breite += 1.6
            elif zeichen not in "{} &":
                breite += 1.0
    return breite


def bruchtiefe(latex: str) -> int:
    """
    Wie tief Brueche ineinander stehen: 0 ohne Bruch, 1 fuer ``\\frac{a}{b}``,
    2, wenn in Zaehler oder Nenner wieder einer steht -- der wird dort klein
    gesetzt.
    """
    tiefe = 0
    i = 0
    while i < len(latex):
        treffer = _BEFEHL.match(latex, i)
        if treffer is None:
            i += 1
            continue
        i = treffer.end()
        if treffer.group(1) in ("frac", "tfrac", "dfrac"):
            oben, i = _gruppe(latex, i)
            unten, i = _gruppe(latex, i)
            tiefe = max(tiefe, 1 + bruchtiefe(oben), 1 + bruchtiefe(unten))
    return tiefe


# ===========================================================================
# Formelzeile
# ===========================================================================


@dataclass(frozen=True)
class Formelzeile:
    """
    Die vier Bestandteile einer ausgeschriebenen Formel.

    Wird strukturiert gehalten statt als fertiger String, damit der Bericht
    selbst entscheiden kann, ob er ein- oder mehrzeilig setzt. Das alte
    Vorgehen -- den fertigen String an ``" = "`` wieder auseinanderzuschneiden --
    ging kaputt, sobald in einer Formel ein Gleichheitszeichen vorkam.
    """

    symbol: str
    """Linke Seite, z.B. ``f_{cd}``."""

    analytisch: Optional[str]
    """Von Hand geschriebene Formel mit Symbolen. None bei reinen Eingaben."""

    numerisch: Optional[str]
    """Dieselbe Formel mit eingesetzten Zahlen und Einheiten."""

    ergebnis: str
    """Resultat mit Einheit, z.B. ``18.7\\,\\mathrm{MPa}``."""

    nachsatz: str = ""
    """Was hinter dem Resultat steht: ein Vergleich mit Urteil, ein Hinweis."""

    vorlage: Optional[str] = None
    """Die Vorlage mit ``@name`` -- dieselbe Formel, gleich welche Zahlen."""

    einheiten: str = ""
    """Bei empirischen Formeln: in welchen Einheiten die Zahlen eingehen."""

    eingaben: Tuple[Tuple[str, Wert], ...] = field(
        default=(), compare=False, repr=False)
    """
    Was die Vorlage einsetzt, je ``(Platzhalter, Wert)`` -- nur ihre
    Platzhalter, nicht jede Eingabe der Berechnung. Fuer das Notizbuch: welche
    Groessen eine Formel braucht, und welche Formel sie liefert.
    """

    empirisch: Tuple[Tuple[str, Einheit], ...] = field(
        default=(), compare=False, repr=False)
    """
    Die Platzhalter einer empirischen Formel mit der Einheit, in der sie als
    blanke Zahl eingehen (:func:`einsetzen_numerisch`).
    """

    resultat: Optional[Wert] = field(default=None, compare=False, repr=False)
    """
    Der Wert, den die Zeile ausrechnet -- daran rechnet die Kurzform eines
    Nachweises ihre Formel nach (:mod:`opencivil.core.kurzform`). Fehlt nur
    einer Zeile, die nicht mit :meth:`bauen` entsteht.
    """

    @classmethod
    def bauen(
        cls,
        ergebnis: Wert,
        vorlage: Optional[str] = None,
        eingaben: Optional[Mapping[str, Wert]] = None,
        *,
        empirisch: Optional[Mapping[str, Einheit]] = None,
        nachsatz: str = "",
    ) -> "Formelzeile":
        """
        Baut die Zeile aus Resultat, analytischer Vorlage und Eingaben.

        Ohne Vorlage entsteht die schlichte Form ``symbol = wert`` -- passend
        fuer Eingaben und Vorgabewerte. Zu ``empirisch`` siehe
        :func:`einsetzen_numerisch`; welche Einheiten dort vorausgesetzt sind,
        steht am Ende der Zeile, sonst liessen sich die blanken Zahlen nicht
        lesen.
        """
        eingaben = eingaben or {}
        kontext = f"Wert '{ergebnis.id}'"
        if vorlage is None:
            return cls(
                symbol=ergebnis.symbol,
                analytisch=None,
                numerisch=None,
                ergebnis=ergebnis.zahl_latex(),
                nachsatz=nachsatz,
                resultat=ergebnis,
            )
        empirisch = {name: einheit for name, einheit in (empirisch or {}).items() if name in eingaben}
        hinweis = einheitenhinweis((eingaben[name].symbol, einheit) for name, einheit in empirisch.items())
        return cls(
            symbol=ergebnis.symbol,
            analytisch=einsetzen_symbolisch(vorlage, eingaben, kontext),
            numerisch=einsetzen_numerisch(vorlage, eingaben, kontext,
                                          empirisch=empirisch),
            ergebnis=ergebnis.zahl_latex(),
            nachsatz=nachsatz,
            vorlage=vorlage,
            einheiten=hinweis,
            eingaben=tuple((name, eingaben[name])
                           for name in platzhalter_namen(vorlage)),
            empirisch=tuple(empirisch.items()),
            resultat=ergebnis,
        )

    # -- Darstellung --------------------------------------------------------

    def _teile(self) -> list[str]:
        """Die darzustellenden Abschnitte, ohne sinnlose Wiederholungen."""
        teile = [self.symbol]
        for kandidat in (self.analytisch, self.numerisch):
            if kandidat is None:
                continue
            # Eine Fassung, die schon identisch dasteht, wird nicht wiederholt.
            if kandidat == teile[-1] or kandidat == self.ergebnis:
                continue
            teile.append(kandidat)
        teile.append(self.ergebnis)
        return teile

    def _schluss(self) -> str:
        """Was hinter dem Resultat steht: Nachsatz, dann der Einheitenhinweis."""
        return formeltext(tuple(filter(None, [self.nachsatz, self.einheiten])), " ")

    def einzeilig(self) -> str:
        """``f_{cd} = \\frac{...} = \\frac{...} = 18.7\\,\\mathrm{MPa}``"""
        return formeltext(tuple(filter(None, [formeltext(self._teile(), " = "), self._schluss()])),
                          " ")

    def mehrzeilig(self) -> str:
        """Dieselbe Zeile als ``aligned``-Umgebung, fuer lange Formeln."""
        teile = self._teile()
        if len(teile) <= 2:
            return self.einzeilig()
        zeilen = [formeltext((teile[0], teile[1]), " &= ")]
        zeilen.extend(formeltext(("&= ", t)) for t in teile[2:])
        if self._schluss():
            zeilen[-1] = formeltext((zeilen[-1], self._schluss()), " ")
        inhalt = formeltext(zeilen, " \\\\\n  ")
        return formeltext(("\\begin{aligned}\n  ", inhalt, "\n\\end{aligned}"))

    def darstellen(self) -> str:
        """
        Eine Zeile, solange sie gesetzt hineinpasst, sonst untereinander.

        Gemessen wird, was man sieht (:func:`sichtbare_breite`), nicht der
        Quelltext. Mit dessen Laenge standen kurze Formeln auf drei Zeilen,
        weil ``\\left``, ``\\,\\mathrm{mm}`` und die Klammern der Gruppen
        mitzaehlten.
        """
        einzeilig = self.einzeilig()
        if sichtbare_breite(einzeilig) <= ZEILENBREITE:
            return einzeilig
        return self.mehrzeilig()

    def __str__(self) -> str:
        return self.einzeilig()


# ===========================================================================
# Weitere Bausteine
# ===========================================================================


def urteil(erfuellt: bool) -> str:
    """Das Urteil hinter einem Nachweis -- ein Wortlaut fuer alle, in jeder Sprache."""
    return als_text(T("erfüllt") if erfuellt else T("NICHT erfüllt"))


def angabe(wert: Wert) -> str:
    """``Symbol = Zahl Einheit`` -- ein Wert, wie er in einem Vergleich steht."""
    return formeltext((wert.symbol, wert.zahl_latex()), " = ")


#: Was statt des Sollzeichens dasteht, wenn der Vergleich nicht aufgeht.
_GEGENTEIL = {r"\le": ">", r"\ge": "<", "<": r"\ge", ">": r"\le"}


def vergleichszeichen(soll: str, erfuellt: bool) -> str:
    """Das Zeichen eines Vergleichs: ``soll``, wenn er aufgeht, sonst sein Gegenteil."""
    return soll if erfuellt else _GEGENTEIL[soll]


def folgerung(erfuellt: bool) -> str:
    """``⇒ erfüllt`` am Ende einer Zeile -- ein Wortlaut fuer alle."""
    return formeltext((r"\quad \Rightarrow \quad ", urteil(erfuellt)))


def vergleich(soll: str, rechts: str, erfuellt: bool) -> str:
    """
    Der Nachsatz einer Formel, deren Resultat gegen etwas gehalten wird::

        \\quad \\ge \\quad N_{Riss} = 378.3\\,\\mathrm{kN}

    ``soll`` ist das Zeichen, das gelten muss; geht der Vergleich nicht auf,
    steht sein Gegenteil da -- im Beispiel ``<``. Das Urteil steht nicht hier,
    sondern hinter dem Erfüllungsgrad (:meth:`.nachweis.Vergleich.zeile`).
    """
    return rf"\quad {vergleichszeichen(soll, erfuellt)} \quad {rechts}"


def bedingung(links: str, soll: str, rechts: str, erfuellt: bool) -> str:
    """
    Ein Vergleich mit sichtbarem Ergebnis, z.B. fuer Nachweise::

        M_{Ed} = 120\\,\\mathrm{kNm} \\quad \\le \\quad M_{Rd} = 145\\,\\mathrm{kNm}

    Das Urteil steht hinter dem Erfüllungsgrad, wie bei :func:`vergleich`.
    """
    return f"{links} {vergleich(soll, rechts, erfuellt)}"


@dataclass(frozen=True)
class Mathe(Uebersetzbar):
    """
    Eine Tabellenzelle, die Mathematik ist -- Symbol, Einheit, Formel.

    Nicht ``Formel``: so heisst schon die deklarative Berechnung in
    :mod:`opencivil.core.berechnung`, und die beiden sind verschiedene Dinge.

    Eine Zahl ist ebenfalls Mathe: ihr Minus ist ein Minuszeichen und kein
    Bindestrich, und sie steht in derselben Schrift wie in den Gleichungen.

    Jede andere Zelle ist Text: ein ``str``. Vorher war jede Zelle LaTeX,
    und reiner Text stand als ``\\text{...}`` darin. Die Konsole druckte das
    so ab, der Word-Knopf lieferte eine Formelmatrix statt einer Tabelle, und
    die Oberflaeche las den Text per regulaerem Ausdruck wieder heraus.
    Welche Art eine Zelle hat, weiss nur, wer sie schreibt -- also sagt sie
    es.

    Steht ein Wort darin, ist ``latex`` ein Satz (:func:`formeltext`), und
    die Zelle kommt am Ausgang uebersetzt an (:meth:`auf`).
    """

    latex: str

    def auf(self, sprache: str) -> "Mathe":
        """Die Zelle in ``sprache`` -- sie selbst, wo kein Satz darin steht."""
        return Mathe(self.latex.auf(sprache)) if isinstance(self.latex, Satz) else self


#: Eine Tabellenzelle: Text oder :class:`Mathe`.
Zelle = Union[str, Mathe]


def zelle_latex(zelle: Zelle) -> str:
    """Eine Zelle fuer ein LaTeX-Dokument: Text maskiert, Formel in ``$...$``."""
    if isinstance(zelle, Mathe):
        return f"${zelle.latex}$"
    return text_latex(zelle)


#: Eine Spalte, die links steht und umbrechen darf -- ``L`` in der Ausrichtung.
UMBRUCHSPALTE = r">{\raggedright\arraybackslash}X"


def tabelle(
    kopf: Sequence[Zelle],
    zeilen: Iterable[Sequence[Zelle]],
    ausrichtung: Optional[str] = None,
    *,
    lang: bool = False,
) -> str:
    """
    Eine Tabelle fuer ein LaTeX-Dokument.

    ``ausrichtung`` je Spalte ``l``, ``c`` oder ``r`` wie in LaTeX, dazu
    ``L``: links, und die Spalte darf umbrechen. Das braucht eine Textspalte,
    die sonst die Tabelle ueber den Rand schoebe -- welche das ist, weiss nur,
    wer die Tabelle schreibt.

    Ohne ``lang`` ein ``tabular`` mit ``\\hline``, fuer die Kopierknoepfe:
    es laeuft in jedem Dokument, ohne dass dort erst ein Paket geladen werden
    muss, und ``L`` gilt darin als ``l``. Kein ``array`` mehr: das ist eine
    Formel und keine Tabelle, und Word und Markdown koennen damit nichts
    anfangen.

    Mit ``lang`` fuer den Bericht: die Tabelle darf ueber Seiten laufen und
    wiederholt dort ihren Kopf (``longtable``). Hat sie eine ``L``-Spalte,
    nimmt sie die Zeilenbreite ein, und nur diese Spalten brechen um
    (``xltabular``).
    """
    kopf = list(kopf)
    spalten = ausrichtung or ("r" * len(kopf))
    if len(spalten) != len(kopf) or set(spalten) - set("lcrL"):
        raise LatexFehler(
            f"Ausrichtung '{spalten}' passt nicht zu {len(kopf)} Spalten "
            f"(je Spalte l, c, r oder L)."
        )

    def zeile(zellen: Sequence[Zelle]) -> str:
        if len(zellen) != len(kopf):
            raise LatexFehler(
                f"Tabellenzeile hat {len(zellen)} Zellen, erwartet werden {len(kopf)}."
            )
        return " & ".join(zelle_latex(z) for z in zellen) + r" \\"

    koerper = [zeile(list(z)) for z in zeilen]
    if not lang:
        return "\n".join([
            rf"\begin{{tabular}}{{{spalten.replace('L', 'l')}}}", r"\hline",
            zeile(kopf), r"\hline", *koerper, r"\hline", r"\end{tabular}",
        ])
    if "L" in spalten:
        umgebung = "xltabular"
        anfang = (rf"\begin{{xltabular}}{{\linewidth}}"
                  rf"{{{spalten.replace('L', UMBRUCHSPALTE)}}}")
    else:
        umgebung = "longtable"
        anfang = rf"\begin{{longtable}}{{{spalten}}}"
    return "\n".join([
        anfang, r"\hline", zeile(kopf), r"\hline", r"\endhead",
        *koerper, r"\hline", rf"\end{{{umgebung}}}",
    ])


def fallunterscheidung(faelle: Sequence[tuple[str, str]], gewaehlt: int = -1) -> str:
    """
    Setzt eine ``cases``-Umgebung und hebt den zutreffenden Fall hervor.

    Genau dafuer gedacht, dass eine Formel je nach Eingaben anders lautet: der
    Leser sieht alle Zweige und erkennt, welcher gegriffen hat.

    :param faelle: Paare aus (Ausdruck, Bedingung).
    :param gewaehlt: Index des zutreffenden Falls, oder -1 fuer keine Hervorhebung.
    """
    zeilen = []
    for i, (ausdruck, bed) in enumerate(faelle):
        markierung = r"\quad \leftarrow" if i == gewaehlt else ""
        zeilen.append(rf"{ausdruck} & {bed}{markierung}")
    inhalt = " \\\\\n  ".join(zeilen)
    return f"\\begin{{cases}}\n  {inhalt}\n\\end{{cases}}"
