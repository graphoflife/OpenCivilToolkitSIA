"""
opencivil/core/klartext.py -- eine Formel als lesbarer Text, wo niemand Formeln setzt.

VERANTWORTUNG:
Die Konsole setzt keine Formeln. In ihrem Bericht steht darum der Quelltext,
mit Absicht: man soll ihn lesen, pruefen und weiterverwenden koennen
(:mod:`opencivil.bericht.konsole`). Die Zusammenfassung aber liest man auf
einen Blick, auch in der App «Python» -- dort hiesse ein Widerstand sonst
``M_{Rd,x} = 87.8\\,\\mathrm{kNm}``. :func:`klartext` schreibt ihn als
«M_Rd,x = 87.8 kNm».

NUR WAS ES KENNT:
Uebersetzt wird, was in den Tabellen und Angaben einer Zusammenfassung
vorkommt: Griechisch, Einheiten, Indizes, Abstaende, ein Bruch. Ein Befehl,
der hier nicht steht, laesst die ganze Formel, wie sie ist -- halb
uebersetzt waere sie schlechter zu lesen als der Quelltext.
"""

from __future__ import annotations

import re
import unicodedata
from typing import List, Optional, Tuple

#: Was ein Befehl als Text ist: Griechisch, Zeichen, Abstaende.
_ZEICHEN = {
    **dict(zip(
        ("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta kappa lambda mu "
         "nu xi pi rho sigma tau phi varphi chi psi omega Gamma Delta Theta Lambda Sigma Phi "
         "Psi Omega").split(),
        "α β γ δ ε ε ζ η θ ϑ κ λ μ ν ξ π ρ σ τ ϕ φ χ ψ ω Γ Δ Θ Λ Σ Φ Ψ Ω".split())),
    "infty": "∞", "times": "×", "cdot": "·", "varnothing": "⌀", "circ": "°", "sum": "∑",
    "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "approx": "≈", "pm": "±", "to": "→",
    "min": "min", "max": "max", "tan": "tan", "sin": "sin", "cos": "cos", "ln": "ln",
    "prime": "′", "left": "", "right": "", "textasciicircum": "^", "textasciitilde": "~",
}

#: Ein Abstand, der einer bleibt: die Luft zwischen zwei Angaben einer Zeile.
_LUFT = "\x00"

#: Was ein Abstand ist -- jeder andere Leerraum wird ein Leerzeichen.
_ABSTAENDE = {"quad": _LUFT, "qquad": _LUFT, ",": " ", ";": " ", ":": " ", "!": "", " ": " "}

#: Befehle, deren Argument Text ist: ``\mathrm{kNm}`` ist «kNm».
_TEXT = ("text", "mathrm", "textrm", "operatorname", "mathit", "mathbf", "mathsf")

#: Akzente ueber einem Zeichen, als Unicode zum Anhaengen: ``\ddot{u}`` ist «ü».
_AKZENTE = {"ddot": "̈", "bar": "̄", "hat": "̂", "tilde": "̃",
            "dot": "̇", "vec": "⃗"}

#: Hochgestellt, wo es das Zeichen hochgestellt gibt.
_HOCH = dict(zip("0123456789+-=()n°", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ°"))

_BEFEHL = re.compile(r"\\([A-Za-z]+)|\\(.)")


class _Unbekannt(Exception):
    """Ein Befehl, den :func:`klartext` nicht kennt."""


def klartext(latex: str) -> Optional[str]:
    """
    Die Formel ``latex`` als lesbarer Text -- ``None``, wo sie einen Befehl
    traegt, den es hier nicht gibt. Zeilen einer ``aligned``-Umgebung bleiben
    Zeilen; die Luft zwischen zwei Angaben (``\\qquad``) wird drei
    Leerzeichen, jeder andere Leerraum eines.
    """
    try:
        text, _ = _gruppe(latex, 0, ende="")
    except _Unbekannt:
        return None
    zeilen = [re.sub(r" ?\x00[ \x00]*", "   ", re.sub(r" {2,}", " ", z)).strip()
              for z in text.split("\n")]
    # Ein Akzent als eigenes Zeichen: «ü» wird ein Zeichen, wo es eines gibt.
    return unicodedata.normalize("NFC", "\n".join(z for z in zeilen if z))


def _gruppe(s: str, i: int, ende: str) -> Tuple[str, int]:
    """Text bis zum Ende der Gruppe -- ``}`` oder das Ende der Formel -- und wo es weitergeht."""
    aus: List[str] = []
    while i < len(s):
        z = s[i]
        if z == ende:
            return "".join(aus), i + 1
        if z == "{":
            teil, i = _gruppe(s, i + 1, ende="}")
            aus.append(teil)
        elif z in "_^":
            teil, i = _argument(s, i + 1)
            aus.append(_hoch(teil) if z == "^" else f"_{teil}")
        elif z == "&":  # eine Spalte in aligned: die Zeilen stehen ohnehin untereinander
            i += 1
        elif z == "~":  # ein fester Abstand
            aus.append(" ")
            i += 1
        elif z == "\\":
            teil, i = _befehl(s, i)
            aus.append(teil)
        else:
            aus.append(z)
            i += 1
    if ende:
        raise _Unbekannt("eine Klammer bleibt offen")
    return "".join(aus), i


def _argument(s: str, i: int) -> Tuple[str, int]:
    """Das Argument hinter einem Befehl oder einem Index: eine Gruppe, ein Befehl, ein Zeichen."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        raise _Unbekannt("ein Argument fehlt")
    if s[i] == "{":
        return _gruppe(s, i + 1, ende="}")
    if s[i] == "\\":
        return _befehl(s, i)
    return s[i], i + 1


def _befehl(s: str, i: int) -> Tuple[str, int]:
    """Ein Befehl ab ``s[i]`` (dem Rueckstrich) als Text, mit seinen Argumenten."""
    treffer = _BEFEHL.match(s, i)
    if treffer is None:
        raise _Unbekannt("ein Rueckstrich am Ende")
    name = treffer.group(1) or treffer.group(2)
    i = treffer.end()
    if name in ("left", "right") and s[i:i + 1] == ".":
        return "", i + 1  # eine Klammer, die man nicht sieht
    if name == "\\":
        return "\n", i
    if name in _ABSTAENDE:
        return _ABSTAENDE[name], i
    if name in _ZEICHEN:
        return _ZEICHEN[name], i
    if not name.isalpha():
        return name, i  # \% \_ \& \# \{ \}
    if name in _TEXT:
        return _argument(s, i)
    if name in _AKZENTE:
        teil, i = _argument(s, i)
        return teil + _AKZENTE[name], i
    if name in ("begin", "end"):
        _, i = _argument(s, i)
        return "", i
    if name == "frac":
        oben, i = _argument(s, i)
        unten, i = _argument(s, i)
        return f"{_klammer(oben)}/{_klammer(unten)}", i
    if name == "sqrt":
        teil, i = _argument(s, i)
        return f"√{_klammer(teil)}", i
    raise _Unbekannt(name)


def _klammer(text: str) -> str:
    """Ein Teil eines Bruchs, in Klammern, wo er mehr ist als ein Zeichen mit Index."""
    text = text.strip()
    return text if re.fullmatch(r"[\w,.′'°]+", text) else f"({text})"


def _hoch(text: str) -> str:
    """Ein Exponent: hochgestellt, wo es jedes Zeichen hochgestellt gibt, sonst mit ``^``."""
    if text and all(z in _HOCH for z in text):
        return "".join(_HOCH[z] for z in text)
    return f"^{text}" if len(text) == 1 else f"^({text})"
