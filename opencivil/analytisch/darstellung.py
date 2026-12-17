"""
opencivil/analytisch/darstellung.py -- die Ergebnisse als Formeln: LaTeX und Klartext.

VERANTWORTUNG:
Die Rechnung (:mod:`~opencivil.analytisch.rechnung`) kennt keine
Einheiten: L = 1 und EI = 1, und was allgemein bleibt, steht in den
Verhaeltnissen α, κ und κ_φ. Hier bekommt ein Ergebnis seine Einheiten
zurueck und wird geschrieben -- in LaTeX fuer Herleitung und Bericht, als
Klartext fuer die Zeichnung: ``qL²/8``, ``5qL⁴/(384EI)``,
``FkL³/(kL³ + 3EI)``.

ZURUECK MIT EINHEITEN:
Ein Glied des Zaehlers mit dem Zeichen q, F oder M -- oder keinem, dann
ist es Zwang -- steht fuer die Einheit des Zeichens mal der Einheit der
Art (:data:`~opencivil.analytisch.rechnung.EINHEIT_DER_ZEICHEN`,
:data:`~opencivil.analytisch.rechnung.EINHEIT_DER_ART`). Die
Verhaeltnisse werden, was sie sind: α^a·κ^b·κ_φ^c ist
EA^a·k^b·k_φ^c·L^(2a+3b+c) durch EI^(a+b+c). Zaehler und Nenner sind
danach Summen von Gliedern in q, F, M, EA, k, k_φ, EI und L, auch mit
negativen Exponenten. Mit «alles in EA» ist EI = EA·L²/a, a das
Verhaeltnis der Vereinfachung.

GEKUERZT GESCHRIEBEN:
Was alle Glieder des Zaehlers gemeinsam haben -- Potenzen und eine Zahl
--, steht vor dem Bruch, ebenso beim Nenner; was bleibt, steht in
Klammern. Ist der Nenner eine Zahl, steht jedes Zeichen fuer sich:
``qL²/8 + FL/4`` statt ``L(qL + 2F)/8``.

OHNE EINHEITEN GESCHRIEBEN:
Was so bleibt, wie es gerechnet wird -- die Steifigkeitsmatrix der
Herleitung --, steht in den Verhaeltnissen. Geschrieben heissen sie
EA̅ = EA·L²/EI, k̄ = k·L³/EI und k̄_φ = k_φ·L/EI: α ist in der Herleitung
der Winkel eines Stabs.

EIN VERLAUF:
ist ein Polynom in x, ab dem Anfang des Stabs
(:mod:`~opencivil.analytisch.verlauf`). Ohne Einheiten zaehlt x in L:
das Glied ``c·x^j`` ist mit Einheiten ``c·x^j/L^j`` mal der Einheit der
Art.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from typing import AbstractSet, Any, Callable, List, Mapping, Optional, Sequence, Tuple

from opencivil.algebra import Koeffizient, Polynom, Quotient, Zahl, geteilt, vorzeichen
from opencivil.analytisch.extremwerte import Extremwert, Stelle
from opencivil.analytisch.modell import (
    ZEICHEN_DER_LAST, Halt, Knotenlast, Stablast, Steifigkeitsbezug, System, Vereinfachung,
)
from opencivil.analytisch.rechnung import (
    ALPHA, EINHEIT_DER_ART, EINHEIT_DER_ZEICHEN, KAPPA, KAPPA_PHI, OMEGA, ZEICHEN, ZWANG, anteil,
)
from opencivil.analytisch.verlauf import GenauesPolynom

__all__ = ["FAKTOREN", "KLARTEXT", "LATEX", "Schrift", "bezuege", "formel", "laenge", "polynom",
           "verlauf", "vielfaches", "zahl"]

#: Die Faktoren eines Glieds, in der Folge, in der sie dastehen.
FAKTOREN = ("q", "F", "M", "EA", "k", "k_φ", "EI", "L", "x")
_STELLE = {f: i for i, f in enumerate(FAKTOREN)}
_L, _EI, _EA, _X = _STELLE["L"], _STELLE["EI"], _STELLE["EA"], _STELLE["x"]

#: Je Verhaeltnis, wofuer es steht: der Faktor und die Potenz von L -- durch EI.
_VERHAELTNISSE = {ALPHA: ("EA", 2), KAPPA: ("k", 3), KAPPA_PHI: ("k_φ", 1)}

Potenzen = Tuple[int, ...]
"""Je Faktor in :data:`FAKTOREN` sein Exponent."""


# ===========================================================================
# Wie geschrieben wird
# ===========================================================================


@dataclass(frozen=True)
class Schrift:
    """Wie Zahlen, Faktoren, Brueche und Klammern aussehen: LaTeX oder Klartext."""

    namen: Mapping[str, str]
    potenz: Callable[[str, int], str]
    wurzel: Callable[[int], str]
    bruch: Callable[[str, str], str]
    abstand: str
    """Zwischen zwei Faktoren, wo einer mehr als ein Buchstabe ist: EA L², q EA."""

    ungefaehr: Callable[[str, str], str]
    """Eine genaeherte Zahl mal einer Formel: ``≈ 0.06415·qL²``."""

    in_einer_zeile: bool
    """Ob ein Bruch in einer Zeile steht, ``a/b``: dann braucht ein Zaehler, der
    eine Summe ist, Klammern, und ein Nenner aus mehr als einem Teil auch."""

    def klammer(self, text: str) -> str:
        return f"({text})"


_HOCH = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


LATEX = Schrift(
    namen={"q": "q", "F": "F", "M": "M", "EA": "EA", "k": "k", "k_φ": r"k_{\varphi}",
           "EI": "EI", "L": "L", "x": "x",
           ALPHA: r"\overline{EA}", KAPPA: r"\bar{k}", KAPPA_PHI: r"\bar{k}_{\varphi}",
           OMEGA: r"\Omega"},
    potenz=lambda name, e: name if e == 1 else f"{name}^{{{e}}}",
    wurzel=lambda m: rf"\sqrt{{{m}}}",
    bruch=lambda oben, unten: rf"\frac{{{oben}}}{{{unten}}}",
    abstand=r"\,",
    ungefaehr=lambda zahl, formel: rf"\approx {zahl}\,\cdot\,{formel}",
    in_einer_zeile=False,
)

KLARTEXT = Schrift(
    namen={"q": "q", "F": "F", "M": "M", "EA": "EA", "k": "k", "k_φ": "k_φ",
           "EI": "EI", "L": "L", "x": "x", ALPHA: "E\u0305A\u0305", KAPPA: "k\u0304",
           KAPPA_PHI: "k\u0304_φ", OMEGA: "Ω"},
    potenz=lambda name, e: name if e == 1 else name + str(e).translate(_HOCH),
    wurzel=lambda m: f"√{m}",
    bruch=lambda oben, unten: f"{oben}/{unten}",
    abstand="·",
    ungefaehr=lambda zahl, formel: f"≈ {zahl}·{formel}",
    in_einer_zeile=True,
)

#: Wie ein Teil eines Produkts neben dem naechsten steht: eine Zahl, ein
#: Buchstabe -- ``qL`` -- oder etwas Langes, neben dem ein Abstand steht:
#: ``EA·L``, ``q·EA``, ``√3·q``; nach einer Zahl nie: ``12EI``, ``3√2``.
ZAHL, KURZ, LANG = "zahl", "kurz", "lang"

#: Die Faktoren, die mehr als ein Zeichen sind.
_LANGE = ("EA", "EI", "k_φ", ALPHA, KAPPA_PHI)


def _teil(name: str, e: int, schrift: Schrift) -> Tuple[str, str]:
    """Ein Faktor mit seinem Exponenten, als Teil eines Produkts."""
    return schrift.potenz(schrift.namen.get(name, name), e), LANG if name in _LANGE else KURZ


# ===========================================================================
# Zahlen
# ===========================================================================


def zahl(c: Koeffizient, schrift: Schrift = LATEX) -> str:
    """Eine genaue Zahl für sich: ``1/3``, ``√2/2``, ``-3``."""
    if vorzeichen(c) < 0:
        return "-" + zahl(-c, schrift)
    oben, unten = _zahl_teile(c, schrift)
    return schrift.bruch(oben, str(unten)) if unten != 1 else oben


def _zahl_teile(c: Koeffizient, schrift: Schrift) -> Tuple[str, int]:
    """Zaehler als Text und Nenner einer Zahl ``c ≥ 0``: ``(√2, 2)`` fuer √2/2."""
    if isinstance(c, Zahl):
        return _wurzelsumme(c.teile, schrift), c.nenner
    c = Fraction(c)
    return str(c.numerator), c.denominator


def _wurzelsumme(teile: Sequence[Tuple[int, int]], schrift: Schrift) -> str:
    """``Σ n·√m`` mit ganzen ``n``: ``1 + 2√3``."""
    heraus = ""
    for m, n in teile:
        betrag = abs(n)
        text = str(betrag) if m == 1 else (schrift.wurzel(m) if betrag == 1
                                           else f"{betrag}{schrift.wurzel(m)}")
        if not heraus:
            heraus = ("-" if n < 0 else "") + text
        else:
            heraus += (" - " if n < 0 else " + ") + text
    return heraus


# ===========================================================================
# Glieder mit Einheiten
# ===========================================================================


@dataclass(frozen=True)
class _Glied:
    zahl: Koeffizient
    potenzen: Potenzen


def _mit_einheiten(wert: Quotient, art: str, potenz_x: int,
                   v: Vereinfachung) -> Tuple[List[_Glied], List[_Glied]]:
    """Zaehler und Nenner eines Ergebnisses als Glieder mit Einheiten (ZURUECK MIT EINHEITEN)."""
    p_L, p_EI = EINHEIT_DER_ART[art]
    zaehler = []
    for exponenten, c in wert.zaehler.glieder():
        potenzen, zeichen = _verhaeltnisse(exponenten)
        _, l, ei = EINHEIT_DER_ZEICHEN[zeichen]
        if zeichen != ZWANG:
            potenzen[_STELLE[zeichen]] += 1
        potenzen[_L] += l + p_L - potenz_x
        potenzen[_EI] += ei + p_EI
        potenzen[_X] += potenz_x
        zaehler.append(_Glied(c, tuple(potenzen)))
    nenner = []
    for exponenten, c in wert.nenner.glieder():
        potenzen, _ = _verhaeltnisse(exponenten)
        nenner.append(_Glied(c, tuple(potenzen)))
    if v.steifigkeit is Steifigkeitsbezug.EA:
        zaehler, nenner = _in_ea(zaehler, v.ea), _in_ea(nenner, v.ea)
    return zaehler, nenner


def _verhaeltnisse(exponenten: Mapping[str, int]) -> Tuple[List[int], str]:
    """Die Potenzen der Verhaeltnisse eines Glieds mit Einheiten -- und sein Zeichen."""
    potenzen = [0] * len(FAKTOREN)
    zeichen = ZWANG
    for name, e in exponenten.items():
        if name in _VERHAELTNISSE:
            faktor, l = _VERHAELTNISSE[name]
            potenzen[_STELLE[faktor]] += e
            potenzen[_L] += l * e
            potenzen[_EI] -= e
        elif name in ZEICHEN and e == 1:
            zeichen = name
        else:
            # Ω ist im Grenzwert weg, x steht nie in einem Bruch.
            raise ValueError(name)
    return potenzen, zeichen


def _in_ea(glieder: Sequence[_Glied], ea: Fraction) -> List[_Glied]:
    """EI = EA·L²/ea (IN DER BEZUGSSTEIFIGKEIT EA)."""
    heraus = []
    for g in glieder:
        e = g.potenzen[_EI]
        potenzen = list(g.potenzen)
        potenzen[_EI] = 0
        potenzen[_EA] += e
        potenzen[_L] += 2 * e
        heraus.append(_Glied(g.zahl * Fraction(ea) ** -e, tuple(potenzen)))
    return heraus


# ===========================================================================
# Ein Bruch
# ===========================================================================


@dataclass(frozen=True)
class _Bruch:
    """``± p/q · oben/unten · zaehler/nenner`` -- die beiden Summen ohne Gemeinsames."""

    negativ: bool
    zahl: Fraction
    oben: Potenzen
    unten: Potenzen
    zaehler: Tuple[_Glied, ...]
    nenner: Tuple[_Glied, ...]


def _bruch(zaehler: Sequence[_Glied], nenner: Sequence[_Glied]) -> _Bruch:
    """GEKUERZT GESCHRIEBEN."""
    pz, cz, rz = _herausheben(zaehler)
    pn, cn, rn = _herausheben(nenner)
    c = cz / cn
    differenz = [a - b for a, b in zip(pz, pn)]
    return _Bruch(negativ=c < 0, zahl=abs(c),
                  oben=tuple(max(d, 0) for d in differenz),
                  unten=tuple(max(-d, 0) for d in differenz),
                  zaehler=_ohne_eins(rz), nenner=_ohne_eins(rn))


def _herausheben(glieder: Sequence[_Glied]) -> Tuple[Potenzen, Fraction, List[_Glied]]:
    """Was alle Glieder gemeinsam haben -- die kleinsten Potenzen und eine Zahl -- und was bleibt."""
    gemeinsam = tuple(min(g.potenzen[i] for g in glieder) for i in range(len(FAKTOREN)))
    rest = sorted((_Glied(g.zahl, tuple(a - b for a, b in zip(g.potenzen, gemeinsam)))
                   for g in glieder), key=lambda g: tuple(-e for e in g.potenzen))
    inhalt = _inhalt([g.zahl for g in rest])
    return gemeinsam, inhalt, [_Glied(geteilt(g.zahl, inhalt), g.potenzen) for g in rest]


def _inhalt(zahlen: Sequence[Koeffizient]) -> Fraction:
    """
    Der groesste Bruch, der alle Zahlen ganz laesst -- mit dem Vorzeichen der
    ersten, so dass sie nach dem Teilen positiv ist.
    """
    oben: List[int] = []
    unten: List[int] = []
    for c in zahlen:
        if isinstance(c, Zahl):
            oben.extend(n for _, n in c.teile)
            unten.append(c.nenner)
        else:
            c = Fraction(c)
            oben.append(c.numerator)
            unten.append(c.denominator)
    g = Fraction(math.gcd(*oben), math.lcm(*unten))
    return -g if vorzeichen(zahlen[0]) < 0 else g


def _ohne_eins(glieder: Sequence[_Glied]) -> Tuple[_Glied, ...]:
    """Eine Summe, die bloss 1 ist, faellt weg."""
    if len(glieder) == 1 and glieder[0].zahl == 1 and not any(glieder[0].potenzen):
        return ()
    return tuple(glieder)


def _schreiben(b: _Bruch, schrift: Schrift) -> str:
    oben, teile_oben, summe_oben = _produkt(b.zahl.numerator, b.oben, b.zaehler, schrift)
    unten, teile_unten, summe_unten = _produkt(b.zahl.denominator, b.unten, b.nenner, schrift)
    text = oben or "1"
    if unten:
        if schrift.in_einer_zeile:
            if summe_oben and not teile_oben:
                text = schrift.klammer(text)
            if summe_unten or teile_unten > 1:
                unten = schrift.klammer(unten)
        text = schrift.bruch(text, unten)
    return ("-" if b.negativ else "") + text


def _produkt(zahl_: int, potenzen: Potenzen, summe: Sequence[_Glied],
             schrift: Schrift) -> Tuple[str, int, int]:
    """
    Zahl, Faktoren und eine Summe hintereinander -- leer, wo alles 1 ist.
    Dazu, wie viele Teile vor der Summe stehen und ob eine Summe folgt.
    """
    teile: List[Tuple[str, str]] = []
    if zahl_ != 1:
        teile.append((str(zahl_), ZAHL))
    if len(summe) == 1:
        # Ein einzelnes Glied ist kein Klammerausdruck, sondern Faktoren.
        g = summe[0]
        teile.extend(_glied_teile(g.zahl, g.potenzen, schrift))
        summe = ()
    teile.extend(_faktoren(potenzen, schrift))
    text = _verbinden(teile, schrift)
    if summe:
        klammer = _summe(summe, schrift)
        text = text + schrift.klammer(klammer) if text else klammer
    return text, len(teile), int(bool(summe))


def _glied_teile(c: Koeffizient, potenzen: Potenzen, schrift: Schrift) -> List[Tuple[str, str]]:
    """Die Teile eines Glieds ``c ≥ 0`` mit Faktoren: Zahl (ohne 1), Wurzel, Faktoren."""
    teile: List[Tuple[str, str]] = []
    if isinstance(c, Zahl):
        text = _wurzelsumme(c.teile, schrift)
        if len(c.teile) > 1:
            text = schrift.klammer(text)
        teile.append((text, LANG))
    elif c != 1 or not any(potenzen):
        teile.append((str(c), ZAHL))
    return teile + _faktoren(potenzen, schrift)


def _faktoren(potenzen: Potenzen, schrift: Schrift) -> List[Tuple[str, str]]:
    return [_teil(f, e, schrift) for f, e in zip(FAKTOREN, potenzen) if e > 0]


def _verbinden(teile: Sequence[Tuple[str, str]], schrift: Schrift) -> str:
    """
    Teile eines Produkts nebeneinander, je Teil seine Art
    (:data:`~opencivil.analytisch.darstellung.ZAHL`, ``KURZ``, ``LANG``).
    """
    text, davor = "", None
    for t, art in teile:
        if davor is not None and davor != ZAHL and LANG in (art, davor):
            text += schrift.abstand
        text += t
        davor = art
    return text


def _summe(glieder: Sequence[_Glied], schrift: Schrift) -> str:
    text = ""
    for g in glieder:
        negativ = vorzeichen(g.zahl) < 0
        teil = _verbinden(_glied_teile(-g.zahl if negativ else g.zahl, g.potenzen, schrift), schrift)
        if not text:
            text = ("-" if negativ else "") + teil
        else:
            text += (" - " if negativ else " + ") + teil
    return text


# ===========================================================================
# Ergebnisse
# ===========================================================================


def formel(wert: Quotient, art: str, v: Vereinfachung, schrift: Schrift = LATEX,
           potenz_x: int = 0) -> str:
    """
    Ein Ergebnis der Art ``art`` -- ``kraft``, ``moment``, ``verschiebung``
    oder ``verdrehung`` -- mit seinen Einheiten geschrieben, mal ``x^potenz_x``
    (EIN VERLAUF). Ist der Nenner eine Zahl, steht jedes Zeichen fuer sich.
    """
    if not wert:
        return "0"
    if wert.nenner.ist_konstant:
        teile = []
        for z in ZEICHEN:
            teil = anteil(wert, z) * _symbol(z)
            if teil:
                teile.append(_schreiben(_bruch(*_mit_einheiten(teil, art, potenz_x, v)), schrift))
        return _verketten(teile)
    return _schreiben(_bruch(*_mit_einheiten(wert, art, potenz_x, v)), schrift)


def _symbol(z: str) -> Polynom:
    return Polynom() + 1 if z == ZWANG else Polynom.variable(z)


def _verketten(teile: Sequence[str]) -> str:
    """Summanden mit ihren Vorzeichen: ``a - b + c``."""
    text = ""
    for t in teile:
        if not text:
            text = t
        elif t.startswith("-"):
            text += " - " + t[1:]
        else:
            text += " + " + t
    return text or "0"


def verlauf(p: GenauesPolynom, art: str, v: Vereinfachung, schrift: Schrift = LATEX) -> str:
    """Ein Verlauf in x, je Potenz ein Summand, die hoechste zuletzt: ``qLx/2 - qx²/2``."""
    return _verketten([formel(c, art, v, schrift, potenz_x=j) for j, c in enumerate(p.k) if c])


_EINS = _Glied(1, (0,) * len(FAKTOREN))


def vielfaches(c: Koeffizient, zeichen: str, schrift: Schrift = LATEX) -> str:
    """``c`` mal einem Faktor aus :data:`FAKTOREN`: ``2EI``, ``EA``, ``L/2``, ``√2·L`` -- ``0`` fuer null."""
    if not c:
        return "0"
    potenzen = tuple(int(f == zeichen) for f in FAKTOREN)
    return _schreiben(_bruch([_Glied(c, potenzen)], [_EINS]), schrift)


def laenge(x: Koeffizient, schrift: Schrift = LATEX) -> str:
    """Eine Laenge in Vielfachen von L: ``L/2``, ``√2·L``, ``0``."""
    return vielfaches(x, "L", schrift)


def kommazahl(x: float) -> str:
    """Vier gueltige Ziffern -- fuer eine Stelle oder einen Wert, der nur genaehert ist."""
    return f"{x:.4g}"


def extremwert(w: Extremwert, art: str, v: Vereinfachung, schrift: Schrift = LATEX) -> str:
    """Der Wert eines Extremwerts -- wo seine Stelle nur genaehert ist, ``≈ 0.06415·qL²``."""
    if w.genau:
        return formel(w.wert, art, v, schrift)
    return schrift.ungefaehr(kommazahl(w.faktor), formel(w.form, art, v, schrift))


def gleichung(zeichen: str, w: Extremwert, art: str, v: Vereinfachung, schrift: Schrift = LATEX) -> str:
    """Ein Extremwert mit seinem Zeichen: ``M = qL²/8`` -- genaehert ``M ≈ 0.06415·qL²``."""
    wert = extremwert(w, art, v, schrift)
    return f"{zeichen} = {wert}" if w.genau else f"{zeichen} {wert}"


def stelle(s: Stelle, schrift: Schrift = LATEX) -> str:
    """Wo ein Extremwert liegt, ab dem Anfang des Stabs: ``L/2``, ``L/√3`` -- genaehert ``≈ 0.4226·L``."""
    return laenge(s.x, schrift) if s.genau else schrift.ungefaehr(kommazahl(s.naeherung), "L")


def polynom(p: Polynom | Quotient, schrift: Schrift = LATEX) -> str:
    """
    Ein Ausdruck ohne Einheiten, so wie er gerechnet wird -- in α, κ, κ_φ
    und Ω: fuer die Steifigkeitsmatrix der Herleitung.
    """
    if isinstance(p, Quotient):
        oben, unten = polynom(p.zaehler, schrift), polynom(p.nenner, schrift)
        if unten == "1":
            return oben
        if schrift.in_einer_zeile:
            oben = schrift.klammer(oben) if len(p.zaehler.terme) > 1 else oben
            unten = schrift.klammer(unten) if _zusammengesetzt(p.nenner) else unten
        return schrift.bruch(oben, unten)
    if not p:
        return "0"
    namen = sorted({n for exponenten, _ in p.glieder() for n in exponenten})

    def schluessel(glied):
        exponenten, _ = glied
        return tuple(-exponenten.get(n, 0) for n in namen)

    text = ""
    for exponenten, c in sorted(p.glieder(), key=schluessel):
        negativ = vorzeichen(c) < 0
        betrag = -c if negativ else c
        faktoren = [_teil(n, e, schrift) for n, e in sorted(exponenten.items())]
        text_der_zahl = zahl(betrag, schrift)
        # Vor Faktoren braucht eine Summe von Wurzeln Klammern, in einer Zeile auch ein Bruch.
        mehrteilig = (isinstance(betrag, Zahl) and len(betrag.teile) > 1
                      or schrift.in_einer_zeile and "/" in text_der_zahl)
        teile = [] if betrag == 1 and faktoren else [
            (schrift.klammer(text_der_zahl) if mehrteilig and faktoren else text_der_zahl,
             LANG if isinstance(betrag, Zahl) or mehrteilig else ZAHL)]
        teil = _verbinden(teile + faktoren, schrift)
        if not text:
            text = ("-" if negativ else "") + teil
        else:
            text += (" - " if negativ else " + ") + teil
    return text


def _zusammengesetzt(p: Polynom) -> bool:
    """Ob ein Nenner in einer Zeile Klammern braucht: mehr als ein Glied, oder eines mit Zahl oder zwei Faktoren."""
    if len(p.terme) > 1:
        return True
    (exponenten, c), = p.glieder()
    return c != 1 and bool(exponenten) or len(exponenten) > 1


# ===========================================================================
# Die Vereinfachung
# ===========================================================================


def bezuege(v: Vereinfachung, schrift: Schrift = LATEX, *, steifigkeit: bool = True,
            federn: Tuple[bool, bool] = (True, True), lasten: Sequence[str] = ("q", "F", "M"),
            fuer_die_zeichnung: bool = False) -> List[str]:
    """
    Wie die Groessen zueinander stehen, als Gleichungen: ``EA = 1000·EI/L²``,
    ``F = qL``. Nur, was die Vereinfachung festlegt -- oder mit
    ``fuer_die_zeichnung`` alles, womit gezeichnet wird; die Lasten dann
    erst, wo mehr als ein Zeichen vorkommt (:func:`_lastbezug`).
    ``steifigkeit``, ``federn`` (Weg, Drehung) und ``lasten`` sagen, was im
    System vorkommt.
    """
    heraus = []
    if v.steifigkeit_fest or fuer_die_zeichnung:
        bezug = "EA" if v.steifigkeit is Steifigkeitsbezug.EA else "EI"
        relationen = [("EA", v.ea, {"EI": 1, "L": -2}, steifigkeit),
                      ("k", v.k, {"EI": 1, "L": -3}, federn[0]),
                      ("k_φ", v.k_phi, {"EI": 1, "L": -1}, federn[1])]
        for name, faktor, potenzen, kommt_vor in relationen:
            if not kommt_vor:
                continue
            if bezug == "EA":
                if name == "EA":
                    name, faktor, potenzen = "EI", 1 / Fraction(v.ea), {"EA": 1, "L": 2}
                else:
                    faktor = Fraction(faktor) / Fraction(v.ea)
                    potenzen = {"EA": 1, "L": potenzen["L"] + 2}
            heraus.append(_gleichung(name, faktor, potenzen, schrift))
    bezug = _lastbezug(v, lasten) if v.lasten_fest or fuer_die_zeichnung else None
    if bezug is not None:
        je = {"q": Fraction(1), "F": Fraction(v.f), "M": Fraction(v.m)}
        einheit = {"q": {"q": 1, "L": 1}, "F": {"F": 1}, "M": {"M": 1, "L": -1}}
        for name in ("q", "F", "M"):
            if name == bezug or name not in lasten:
                continue
            # name·Einheit(name) = je[name]/je[bezug] · bezug·Einheit(bezug)
            potenzen = dict(einheit[bezug])
            for f, e in einheit[name].items():
                if f != name:
                    potenzen[f] = potenzen.get(f, 0) - e
            heraus.append(_gleichung(name, je[name] / je[bezug], potenzen, schrift))
    return heraus


def _lastbezug(v: Vereinfachung, lasten: Sequence[str]) -> Optional[str]:
    """
    Worin die Lasten stehen: im gewaehlten Zeichen -- sonst, fuer die
    Zeichnung, im ersten von q, F und M, das vorkommt, und in keinem, wo nur
    eines vorkommt: eine Last allein zeichnet sich in jedem Massstab gleich,
    und ein Balken nur mit F zeichnet sich nicht «mit F = qL».
    """
    if v.lasten_fest:
        return v.lasten.value
    if len(lasten) < 2:
        return None
    return next(z for z in ("q", "F", "M") if z in lasten)


def bezuege_im_system(system: System, schrift: Schrift = LATEX, *,
                      fuer_die_zeichnung: bool = False,
                      veraenderliche: Optional[AbstractSet[str]] = None) -> List[str]:
    """
    :func:`bezuege` fuer ein System: mit den Federn und den Zeichen der
    Lasten, die darin vorkommen -- ein Lager, das sich bewegt, in keinem.
    Mit ``veraenderliche``, denen, die in Ergebnissen stehen, nur was darin
    vorkommt: ein Verhaeltnis der Steifigkeiten, das dort steht, eine Last,
    deren Zeichen dort steht -- im einfachen Balken etwa kein EA.
    """
    (weg, drehung), lasten = _im_system(system)
    steifigkeit = True
    if veraenderliche is not None:
        steifigkeit = ALPHA in veraenderliche
        weg, drehung = weg and KAPPA in veraenderliche, drehung and KAPPA_PHI in veraenderliche
        lasten = [z for z in lasten if z in veraenderliche]
    return bezuege(system.vereinfachung, schrift, steifigkeit=steifigkeit, federn=(weg, drehung),
                   lasten=lasten, fuer_die_zeichnung=fuer_die_zeichnung)


def verhaeltnisse(system: System) -> List[str]:
    """
    Welche Verhaeltnisse der Vereinfachung in den Formeln eines Systems
    vorkommen, nach ihrem Feld: ``ea`` immer, ``k`` und ``k_phi`` mit einer
    Feder in der Richtung, ``f`` und ``m``, wo eine Last in F oder M in
    einem anderen Zeichen steht oder eine andere in ihm (:func:`_lastbezug`)
    -- gleich, ob sie festliegen oder nur fuer die Zeichnung gelten (wie
    :func:`bezuege`).
    """
    (weg, drehung), lasten = _im_system(system)
    bezug = _lastbezug(system.vereinfachung, lasten)
    andere = [z for z in lasten if z != bezug]

    def kommt_vor(zeichen: str) -> bool:
        if bezug is None:
            return False
        return bool(andere) if zeichen == bezug else zeichen in lasten

    return ["ea", *(["k"] if weg else []), *(["k_phi"] if drehung else []),
            *(["f"] if kommt_vor("F") else []), *(["m"] if kommt_vor("M") else [])]


def _im_system(system: System) -> Tuple[Tuple[bool, bool], List[str]]:
    """Ob Federn fuer Weg und Drehung vorkommen -- und in welchen Zeichen die Lasten stehen."""
    federn = (any(_feder(h) for l in system.lager for h in (l.x, l.z)),
              any(_feder(l.phi) for l in system.lager))
    lasten = {z for f in system.lastfaelle for l in f.lasten for z in _zeichen_der_last(l)}
    return federn, sorted(lasten)


def _feder(halt: Halt) -> bool:
    return not halt.frei and not halt.fest


def _zeichen_der_last(last: Any) -> List[str]:
    """In welchen Zeichen eine Last steht -- eine Verschiebung in keinem."""
    if isinstance(last, Stablast):
        return [ZEICHEN_DER_LAST.get(last.art, "")]
    if isinstance(last, Knotenlast):
        return [z for z, w in (("F", last.Fx), ("F", last.Fz), ("M", last.M)) if w]
    return []


def _gleichung(name: str, faktor: Fraction, potenzen: Mapping[str, int], schrift: Schrift) -> str:
    glied = _Glied(Fraction(faktor), tuple(potenzen.get(f, 0) for f in FAKTOREN))
    b = _bruch([glied], [_EINS])
    return f"{schrift.namen[name]} = {_schreiben(b, schrift)}"
