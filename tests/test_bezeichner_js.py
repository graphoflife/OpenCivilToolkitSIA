"""
Jeder Name in den Modulen der Seite -- ``web/js`` und, was ``index.html``
selbst enthält -- ist bekannt: eingeführt (``import``), im Modul angelegt --
als ``function``, ``class``, ``const``, ``let``, ``var``, Parameter,
ausgepackt oder in ``catch`` -- oder einer, den der Browser selbst kennt
(:data:`GLOBAL`). Jeder eingeführte Name wird benutzt, und das Modul, aus
dem er kommt, exportiert ihn.

Am 2026-12-21 rief ``grundbruch.js`` ``wahlSchalter`` auf, ohne es aus
``bausteine.js`` einzuführen: die App Grundbruch zeichnete nicht mehr, ein
``ReferenceError`` beim Öffnen, und alle Tests waren grün. ``node --check``
prüft nur die Syntax, nicht, ob ein Name bekannt ist; gefunden hat es erst
die Prüfung im Browser. Aus dem falschen Modul eingeführt, etwa aus
``dom.js``, hielte derselbe Name sogar die ganze Seite an: das Laden
scheitert, bevor eine Zeile läuft.

Gelesen wird ohne fremdes Paket, mit einem kleinen Leser: er zerlegt ein
Modul in Wörter und folgt den Bereichen, in denen ein Name gilt -- Modul,
Funktion, Block. Ein Name gilt im ganzen Bereich, auch vor der Zeile, die
ihn anlegt: eine Funktion darf eine Konstante nennen, die weiter unten
steht. Was der Leser nicht versteht, meldet er mit der Zeile, statt zu
raten.
"""

from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path
from typing import Dict, FrozenSet, List, NamedTuple, Optional, Set, Tuple

WURZEL = Path(__file__).resolve().parents[1]
JS = WURZEL / "web" / "js"
SEITE = WURZEL / "web" / "index.html"

#: Was jede Umgebung von JavaScript kennt.
SPRACHE = frozenset("""
    globalThis undefined NaN Infinity isFinite isNaN parseFloat parseInt
    encodeURI encodeURIComponent decodeURI decodeURIComponent
    Array ArrayBuffer BigInt Boolean DataView Date Error EvalError Float32Array Float64Array
    Function Int8Array Int16Array Int32Array Intl JSON Map Math Number Object Promise Proxy
    RangeError ReferenceError Reflect RegExp Set String Symbol SyntaxError TypeError
    Uint8Array Uint8ClampedArray Uint16Array Uint32Array URIError WeakMap WeakRef WeakSet
""".split())

#: Was der Browser dazu kennt, im Fenster und im Faden (``kern_arbeiter.js``) --
#: nur, was die Seite braucht. Viele Namen gehören auch dem Fenster, «name»,
#: «status», «open», «top»: ein vergessener gleichnamiger fiele sonst nicht
#: auf. Braucht die Seite einen neuen, kommt er hierher.
BROWSER = frozenset("""
    window self document location history navigator console performance localStorage caches
    addEventListener fetch setTimeout clearTimeout setInterval requestAnimationFrame
    structuredClone getComputedStyle
    AbortController Blob Event HTMLInputElement MutationObserver Node ResizeObserver Response TextEncoder
    URL URLSearchParams Worker
""".split())

GLOBAL = SPRACHE | BROWSER

#: Wörter, die nie ein Name sind.
RESERVIERT = frozenset("""
    await break case catch class const continue debugger default delete do else enum export
    extends false finally for function if import in instanceof let new null return static
    super switch this throw true try typeof var void while with yield
""".split())

#: Was davon für sich ein Wert ist -- «import» in «import(…)» und «import.meta».
WERTE = frozenset({"this", "super", "null", "true", "false", "import"})

#: Was vor einem Wert stehen kann.
VORZEICHEN = frozenset({"!", "~", "+", "-", "++", "--", "...",
                        "typeof", "void", "delete", "await", "new", "yield"})

#: Was zwischen zwei Werten steht.
ZWISCHEN = frozenset("""
    = += -= *= /= %= **= <<= >>= >>>= &= |= ^= &&= ||= ??=
    == === != !== < > <= >= + - * / % ** << >> >>> & | ^ && || ??
""".split())

#: Was vor dem Namen einer Methode steht, «static async *m() {}».
VORSAETZE = frozenset({"static", "async", "get", "set"})


class Wort(NamedTuple):
    """Ein Wort des Quelltexts."""

    #: name, privat («#x»), zahl, text, muster (/…/), backtick (ein Stück
    #: bis «`» oder «${»), zeichen oder ende.
    art: str
    text: str
    zeile: int
    #: Ob davor eine Zeile endet: dort darf das Semikolon fehlen.
    neu: bool


class Unverstanden(Exception):
    """Was der Leser nicht versteht: der Quelltext stimmt nicht, oder dem Leser fehlt eine Regel."""

    def __init__(self, wort: Wort, erwartet: str) -> None:
        gelesen = wort.text[:40] if wort.text else "das Ende"
        super().__init__(f"Zeile {wort.zeile}: {erwartet} erwartet, nicht «{gelesen}»")


# Das Zerlegen in Wörter.

_LEER = re.compile(r"(?:\s|//[^\n]*|/\*[\s\S]*?\*/)*")
_NAME = re.compile(r"[\w$]+")
_ZAHL = re.compile(r"(?:0[xXbBoO][\da-fA-F_]+|(?:\d[\d_]*\.?[\d_]*|\.\d[\d_]*)(?:[eE][+-]?\d[\d_]*)?)n?")
_TEXT = re.compile(r"'(?:[^'\\\n]|\\[\s\S])*'|\"(?:[^\"\\\n]|\\[\s\S])*\"")
#: Der Rest eines Stücks in Backticks, bis «`» oder «${».
_BACKTICK = re.compile(r"(?:[^`\\$]|\\[\s\S]|\$(?!\{))*(?:`|\$\{)")
_MUSTER = re.compile(r"/(?:[^/\\\[\n]|\\.|\[(?:[^\]\\\n]|\\.)*\])+/[a-z]*")
_ZEICHEN = re.compile(r">>>=|\.\.\.|===|!==|\*\*=|<<=|>>=|>>>|&&=|\|\|=|\?\?=|=>|==|!=|<=|>="
                      r"|&&|\|\||\?\?|\?\.(?!\d)|\+\+|--|\*\*|[-+*/%&|^]=|<<|>>"
                      r"|[-{}()\[\];,<>+*/%&|^!~?:=.@]")

#: Wonach ein Wort einen Wert erwartet: ein «/» danach beginnt ein Muster, statt zu teilen.
_VOR_WERT = frozenset({"return", "typeof", "instanceof", "in", "of", "new", "delete", "void",
                       "throw", "case", "do", "else", "yield", "await", "extends"})

_GEGENUEBER = {")": "(", "]": "[", "}": "{"}


def _muster_erlaubt(vorher: Optional[Wort]) -> bool:
    """Ob ein «/» nach ``vorher`` einen regulären Ausdruck beginnt statt zu teilen."""
    if vorher is None:
        return True
    if vorher.art == "zeichen":
        return vorher.text not in _GEGENUEBER
    if vorher.art == "name":
        return vorher.text in _VOR_WERT
    return vorher.art == "backtick" and vorher.text.endswith("${")


def zerlegen(quelltext: str) -> Tuple[List[Wort], Dict[int, int]]:
    """Die Wörter des Quelltexts, zuletzt «ende», und je öffnende Klammer die Stelle der schliessenden."""
    woerter: List[Wort] = []
    paare: Dict[int, int] = {}
    offen: List[int] = []           # die offenen Klammern, auch «${» in Backticks
    i, zeile = 0, 1
    while True:
        leer = _LEER.match(quelltext, i)
        neu = "\n" in leer.group()
        zeile += leer.group().count("\n")
        i = leer.end()
        if i == len(quelltext):
            woerter.append(Wort("ende", "", zeile, True))
            break
        z = quelltext[i]
        vorher = woerter[-1] if woerter else None
        treffer, art = None, "zeichen"
        if z == "`" or (z == "}" and offen and woerter[offen[-1]].art == "backtick"):
            treffer, art = _BACKTICK.match(quelltext, i + 1), "backtick"
        elif z.isalpha() or z in "_$":
            treffer, art = _NAME.match(quelltext, i), "name"
        elif z.isdigit() or (z == "." and quelltext[i + 1:i + 2].isdigit()):
            treffer, art = _ZAHL.match(quelltext, i), "zahl"
        elif z in "'\"":
            treffer, art = _TEXT.match(quelltext, i), "text"
        elif z == "#":
            treffer, art = _NAME.match(quelltext, i + 1), "privat"
        elif z == "/" and _muster_erlaubt(vorher):
            treffer, art = _MUSTER.match(quelltext, i), "muster"
        if treffer is None:
            treffer, art = _ZEICHEN.match(quelltext, i), "zeichen"
        if treffer is None:
            raise Unverstanden(Wort("zeichen", z, zeile, neu), "ein Wort")
        wort = Wort(art, quelltext[i:treffer.end()], zeile, neu)
        if art == "backtick" and z == "}":
            paare[offen.pop()] = len(woerter)
        elif art == "zeichen" and wort.text in _GEGENUEBER:
            if not offen or woerter[offen[-1]].text[-1] != _GEGENUEBER[wort.text]:
                raise Unverstanden(wort, "eine andere Klammer")
            paare[offen.pop()] = len(woerter)
        if wort.text in ("(", "[", "{") and art == "zeichen" or art == "backtick" and wort.text.endswith("${"):
            offen.append(len(woerter))
        woerter.append(wort)
        zeile += wort.text.count("\n")
        i = treffer.end()
    if offen:
        raise Unverstanden(woerter[offen[-1]], "eine schliessende Klammer")
    return woerter, paare


# Das Lesen.

class Bereich:
    """Wo ein Name gilt: das Modul, eine Funktion oder ein Block."""

    __slots__ = ("aussen", "funktion", "namen")

    def __init__(self, aussen: Optional[Bereich], funktion: bool = False) -> None:
        self.aussen = aussen
        #: Ob ``var`` hier anlegt: im Modul und in einer Funktion, nicht im Block.
        self.funktion = funktion
        self.namen: Set[str] = set()


class Leser:
    """
    Liest ein Modul und sammelt, wo welcher Name genannt ist und in welchem
    Bereich. Der Leser rechnet nicht mit dem Vorrang der Operatoren: für
    die Namen zählt nur, was ein Wert ist und was nicht.
    """

    def __init__(self, quelltext: str) -> None:
        self.woerter, self.paare = zerlegen(quelltext)
        self.i = 0
        self.modul = Bereich(None, funktion=True)
        #: Je genannter Name sein Wort und der Bereich, in dem er steht.
        self.bezuege: List[Tuple[Wort, Bereich]] = []
        #: Je eingeführter Name sein Wort.
        self.eingefuehrt: Dict[str, Wort] = {}
        #: Was das Modul exportiert, «default» für ``export default``.
        self.exportiert: Set[str] = set()
        #: Je Name aus einem anderen Modul sein Wort, wie er dort heisst -- «*»
        #: für das ganze Modul -- und der Ort des Moduls, «./x.js».
        self.herkunft: List[Tuple[Wort, str, str]] = []
        #: Die Orte der Module, deren Exporte ``export * from …`` weitergibt.
        self.weiter: List[str] = []
        while self.sieh().art != "ende":
            self.anweisung(self.modul)

    # Wörter nehmen

    def sieh(self, weiter: int = 0) -> Wort:
        return self.woerter[min(self.i + weiter, len(self.woerter) - 1)]

    def ist(self, text: str, weiter: int = 0) -> bool:
        wort = self.sieh(weiter)
        return wort.text == text and wort.art in ("zeichen", "name")

    def nimm(self) -> Wort:
        wort = self.sieh()
        if wort.art == "ende":
            raise Unverstanden(wort, "mehr")
        self.i += 1
        return wort

    def erwarte(self, text: str) -> Wort:
        if not self.ist(text):
            raise Unverstanden(self.sieh(), f"«{text}»")
        return self.nimm()

    def semikolon(self) -> None:
        """Das Ende einer Anweisung: «;», sonst eine neue Zeile, «}» oder das Ende."""
        if self.ist(";"):
            self.nimm()
        elif not (self.sieh().neu or self.ist("}") or self.sieh().art == "ende"):
            raise Unverstanden(self.sieh(), "«;»")

    def bezug(self, wort: Wort, b: Bereich) -> None:
        """Ein Name, der etwas nennt, das es geben muss."""
        if wort.art != "name" or wort.text in RESERVIERT:
            raise Unverstanden(wort, "ein Name")
        self.bezuege.append((wort, b))

    def anlegen(self, wort: Wort, b: Bereich) -> None:
        if wort.art != "name" or wort.text in RESERVIERT:
            raise Unverstanden(wort, "ein Name")
        b.namen.add(wort.text)

    # Anweisungen

    def anweisung(self, b: Bereich) -> None:
        wort = self.sieh()
        k = wort.text if wort.art in ("name", "zeichen") else None
        if k == "{":
            self.nimm()
            self.block(Bereich(b))
        elif k == ";":
            self.nimm()
        elif wort.art == "name" and self.ist(":", 1) and k not in RESERVIERT:
            self.i += 2                                  # eine Marke, «aussen: for …»
            self.anweisung(b)
        elif k in ("const", "let", "var"):
            self.deklaration(b)
            self.semikolon()
        elif k == "function" or (k == "async" and self.ist("function", 1)):
            self.funktion(b, deklaration=True)
        elif k == "class":
            self.klasse(b, deklaration=True)
        elif k == "import" and not (self.ist("(", 1) or self.ist(".", 1)):
            self.einfuehrung()
        elif k == "export":
            self.ausfuhr(b)
        elif k in ("if", "while"):
            self.nimm()
            self.klammer(b)
            self.anweisung(b)
            if k == "if" and self.ist("else"):
                self.nimm()
                self.anweisung(b)
        elif k == "do":
            self.nimm()
            self.anweisung(b)
            self.erwarte("while")
            self.klammer(b)
            if self.ist(";"):
                self.nimm()
        elif k == "for":
            self.fuer(b)
        elif k in ("return", "throw"):
            self.nimm()
            if not (self.sieh().neu or self.ist(";") or self.ist("}")):
                self.ausdruck(b)
            self.semikolon()
        elif k in ("break", "continue"):
            self.nimm()
            if self.sieh().art == "name" and not self.sieh().neu:
                self.nimm()                              # die Marke
            self.semikolon()
        elif k == "try":
            self.versuch(b)
        elif k == "switch":
            self.weiche(b)
        elif k == "debugger":
            self.nimm()
            self.semikolon()
        else:
            self.ausdruck(b)
            self.semikolon()

    def block(self, b: Bereich) -> None:
        """Anweisungen bis «}» -- die öffnende «{» ist gelesen."""
        while not self.ist("}"):
            self.anweisung(b)
        self.nimm()

    def klammer(self, b: Bereich) -> None:
        self.erwarte("(")
        self.ausdruck(b)
        self.erwarte(")")

    def deklaration(self, b: Bereich) -> None:
        """«const», «let» oder «var», je mit Namen oder Muster und Wert."""
        ziel = b
        if self.nimm().text == "var":
            while not ziel.funktion:
                ziel = ziel.aussen
        while True:
            self.muster(b, ziel)
            if self.ist("="):
                self.nimm()
                self.ausdruck(b, komma=False)
            if not self.ist(","):
                return
            self.nimm()

    def fuer(self, b: Bereich) -> None:
        """«for (…;…;…)», «for (… of …)», «for (… in …)»: der Kopf ist ein eigener Bereich."""
        self.nimm()
        if self.ist("await"):
            self.nimm()
        self.erwarte("(")
        kopf = Bereich(b)
        if self.sieh().text in ("const", "let", "var") and self.sieh().art == "name":
            self.deklaration(kopf)
        elif not self.ist(";"):
            self.ausdruck(kopf, ohne_in=True)
        if self.ist("of") or self.ist("in"):
            self.nimm()
            self.ausdruck(kopf)
        else:
            self.erwarte(";")
            if not self.ist(";"):
                self.ausdruck(kopf)
            self.erwarte(";")
            if not self.ist(")"):
                self.ausdruck(kopf)
        self.erwarte(")")
        self.anweisung(kopf)

    def versuch(self, b: Bereich) -> None:
        """«try {…} catch (e) {…} finally {…}»: «e» gilt nur in seinem Block."""
        self.nimm()
        self.erwarte("{")
        self.block(Bereich(b))
        if self.ist("catch"):
            self.nimm()
            fang = Bereich(b)
            if self.ist("("):
                self.nimm()
                self.muster(fang, fang)
                self.erwarte(")")
            self.erwarte("{")
            self.block(fang)
        if self.ist("finally"):
            self.nimm()
            self.erwarte("{")
            self.block(Bereich(b))

    def weiche(self, b: Bereich) -> None:
        """«switch (…) { case …: … default: … }»: ein Bereich für alle Fälle."""
        self.nimm()
        self.klammer(b)
        self.erwarte("{")
        innen = Bereich(b)
        while not self.ist("}"):
            if self.ist("case"):
                self.nimm()
                self.ausdruck(innen)
                self.erwarte(":")
            elif self.ist("default"):
                self.nimm()
                self.erwarte(":")
            else:
                self.anweisung(innen)
        self.nimm()

    def ort(self) -> str:
        """Der Ort eines Moduls, «'./x.js'» -- ohne die Anführungszeichen."""
        wort = self.nimm()
        if wort.art != "text":
            raise Unverstanden(wort, "der Ort eines Moduls")
        return wort.text[1:-1]

    def auswahl(self) -> List[Tuple[Wort, Wort]]:
        """«{ a, b as c }» -- die öffnende «{» ist gelesen; je Name, wie er vor und nach «as» heisst."""
        namen = []
        while not self.ist("}"):
            vorne = hinten = self.nimm()
            if self.ist("as"):
                self.nimm()
                hinten = self.nimm()
            namen.append((vorne, hinten))
            if not self.ist(","):
                break
            self.nimm()
        self.erwarte("}")
        return namen

    def einfuehrung(self) -> None:
        """«import …»: die eingeführten Namen gelten im ganzen Modul."""
        self.nimm()
        if self.sieh().art == "text":                    # import './x.js';
            wort = self.sieh()
            self.herkunft.append((wort, "*", self.ort()))
            self.semikolon()
            return
        namen: List[Tuple[Wort, str]] = []               # je Name: wie er hier heisst, wie dort
        if self.sieh().art == "name":
            namen.append((self.nimm(), "default"))       # import a from …
            if self.ist(","):
                self.nimm()
        if self.ist("*"):
            self.nimm()
            self.erwarte("as")
            namen.append((self.nimm(), "*"))
        elif self.ist("{"):
            self.nimm()
            namen += [(hier, dort.text) for dort, hier in self.auswahl()]
        self.erwarte("from")
        quelle = self.ort()
        self.semikolon()
        for hier, dort in namen:
            self.anlegen(hier, self.modul)
            self.eingefuehrt[hier.text] = hier
            self.herkunft.append((hier, dort, quelle))

    def ausfuhr(self, b: Bereich) -> None:
        """
        «export …»: was das Modul exportiert. «export { a }» nennt «a»;
        «export { a } from …» und «export * from …» holen aus einem anderen Modul.
        """
        self.nimm()
        if self.ist("default"):
            self.nimm()
            self.exportiert.add("default")
            if self.ist("function") or (self.ist("async") and self.ist("function", 1)):
                self.funktion(b, deklaration=True)
            elif self.ist("class"):
                self.klasse(b, deklaration=True)
            else:
                self.ausdruck(b)
                self.semikolon()
            return
        if not (self.ist("*") or self.ist("{")):
            vorher = set(b.namen)
            self.anweisung(b)                            # export const …, export function …
            self.exportiert |= b.namen - vorher
            return
        anfang = self.nimm()
        if anfang.text == "{":
            namen = self.auswahl()
        elif self.ist("as"):                             # export * as m from …
            self.nimm()
            namen = [(anfang, self.nimm())]
        else:
            namen = []
        quelle = None
        if anfang.text == "*" or self.ist("from"):
            self.erwarte("from")
            quelle = self.ort()
        self.semikolon()
        if anfang.text == "*" and not namen:             # export * from …
            self.weiter.append(quelle)
            self.herkunft.append((anfang, "*", quelle))
        for dort, hier in namen:
            self.exportiert.add(hier.text)
            if quelle is None:
                self.bezug(dort, b)
            else:
                self.herkunft.append((dort, dort.text, quelle))

    # Funktionen und Klassen

    def funktion(self, b: Bereich, deklaration: bool) -> None:
        """«function», auch «async» und «function*»; ihr Name gilt aussen nur als Deklaration."""
        if self.ist("async"):
            self.nimm()
        self.erwarte("function")
        if self.ist("*"):
            self.nimm()
        name = self.nimm() if self.sieh().art == "name" else None
        if name and deklaration:
            self.anlegen(name, b)
        self.rumpf(b, name)

    def rumpf(self, b: Bereich, name: Optional[Wort] = None) -> None:
        """Parameter und Rumpf einer Funktion, in einem eigenen Bereich, mit ``arguments``."""
        innen = Bereich(b, funktion=True)
        innen.namen.add("arguments")
        if name:
            self.anlegen(name, innen)
        self.parameter(innen)
        self.erwarte("{")
        self.block(innen)

    def parameter(self, innen: Bereich) -> None:
        """«(a, b = 1, { c }, ...d)»: jeder gilt in ``innen``, auch für die Vorgaben dahinter."""
        self.erwarte("(")
        while not self.ist(")"):
            if self.ist("..."):
                self.nimm()
            self.muster(innen, innen)
            if self.ist("="):
                self.nimm()
                self.ausdruck(innen, komma=False)
            if not self.ist(","):
                break
            self.nimm()
        self.erwarte(")")

    def pfeil(self, b: Bereich) -> None:
        """«x => …», «(a, b) => …», auch «async»: ohne eigenes ``arguments``."""
        if self.ist("async") and not self.ist("=>", 1):
            self.nimm()
        innen = Bereich(b, funktion=True)
        if self.ist("("):
            self.parameter(innen)
        else:
            self.muster(innen, innen)
        self.erwarte("=>")
        if self.ist("{"):
            self.nimm()
            self.block(innen)
        else:
            self.ausdruck(innen, komma=False)

    def pfeil_folgt(self, weiter: int) -> bool:
        """Ob ab ``weiter`` die Parameter einer Pfeilfunktion stehen, «x =>» oder «(…) =>»."""
        if self.ist("(", weiter):
            return self.woerter[self.paare[self.i + weiter] + 1].text == "=>"
        return self.sieh(weiter).art == "name" and self.ist("=>", weiter + 1)

    def klasse(self, b: Bereich, deklaration: bool) -> None:
        """«class A extends B { … }»: Felder und Methoden sind keine Namen, nur was darin steht."""
        self.nimm()
        innen = Bereich(b)
        if self.sieh().art == "name" and not self.ist("extends"):
            name = self.nimm()
            self.anlegen(name, innen)
            if deklaration:
                self.anlegen(name, b)
        if self.ist("extends"):
            self.nimm()
            self.ausdruck(b, komma=False)
        self.erwarte("{")
        while not self.ist("}"):
            if self.ist(";"):
                self.nimm()
            elif self.ist("static") and self.ist("{", 1):
                self.i += 2
                self.block(Bereich(innen, funktion=True))
            else:
                self.vorsaetze()
                self.schluessel(innen)
                if self.ist("("):
                    self.rumpf(innen)
                else:
                    if self.ist("="):
                        self.nimm()
                        self.ausdruck(Bereich(innen, funktion=True), komma=False)
                    self.semikolon()
        self.nimm()

    def vorsaetze(self) -> None:
        """«static», «async», «get», «set» und «*» vor dem Namen einer Methode."""
        while self.ist("*") or (self.sieh().text in VORSAETZE and self.sieh().art == "name"
                                and self.schluessel_folgt(1)):
            self.nimm()

    def schluessel_folgt(self, weiter: int) -> bool:
        wort = self.sieh(weiter)
        return wort.art in ("name", "privat", "text", "zahl") or self.ist("[", weiter) or self.ist("*", weiter)

    def schluessel(self, b: Bereich) -> Wort:
        """Der Name einer Eigenschaft: kein Bezug, ausser was in «[…]» steht."""
        wort = self.nimm()
        if wort.text == "[" and wort.art == "zeichen":
            self.ausdruck(b)
            self.erwarte("]")
        elif wort.art not in ("name", "privat", "text", "zahl"):
            raise Unverstanden(wort, "der Name einer Eigenschaft")
        return wort

    # Muster: was ein Name, «{ a, b: c = 1 }» oder «[a, ...b]» anlegt

    def muster(self, b: Bereich, ziel: Bereich) -> None:
        """Legt die Namen des Musters in ``ziel`` an; was in den Vorgaben steht, gilt in ``b``."""
        wort = self.nimm()
        if wort.art == "name":
            self.anlegen(wort, ziel)
            return
        if wort.text not in ("[", "{") or wort.art != "zeichen":
            raise Unverstanden(wort, "ein Name oder ein Muster")
        zu = "]" if wort.text == "[" else "}"
        while not self.ist(zu):
            if self.ist(","):                            # eine Lücke, «[, b]»
                self.nimm()
                continue
            if self.ist("..."):
                self.nimm()
                self.muster(b, ziel)
            elif zu == "]":
                self.muster(b, ziel)
            else:
                name = self.schluessel(b)
                if self.ist(":"):
                    self.nimm()
                    self.muster(b, ziel)
                else:
                    self.anlegen(name, ziel)
            if self.ist("="):
                self.nimm()
                self.ausdruck(b, komma=False)
            if not self.ist(","):
                break
            self.nimm()
        self.erwarte(zu)

    # Ausdrücke

    def ausdruck(self, b: Bereich, komma: bool = True, ohne_in: bool = False) -> None:
        """
        Ein Ausdruck: abwechselnd ein Wert, vielleicht mit Vorzeichen, und
        was zwischen zwei Werten steht. Er endet vor dem ersten Wort, das ihn
        nicht fortsetzt -- vor «)», «]», «}», «;», «:», ohne ``komma`` vor «,»,
        ohne ``in`` vor «in» (im Kopf von ``for``) und vor einem neuen Wert:
        dort setzt JavaScript ein Semikolon.
        """
        while True:
            while self.sieh().text in VORZEICHEN and self.sieh().art in ("zeichen", "name") \
                    and not (self.ist("new") and self.ist(".", 1)):
                if self.nimm().text == "yield" and self.sieh().text in (")", "]", "}", ";", ","):
                    return
            self.wert(b)
            while True:
                wort = self.sieh()
                t = wort.text
                if wort.art == "zeichen":
                    if t in (".", "?."):
                        self.nimm()
                        if not (self.ist("(") or self.ist("[")):
                            name = self.nimm()
                            if name.art not in ("name", "privat"):
                                raise Unverstanden(name, "eine Eigenschaft")
                        continue
                    if t == "(":
                        self.nimm()
                        self.folge(b, ")")
                        continue
                    if t == "[":
                        self.nimm()
                        self.ausdruck(b)
                        self.erwarte("]")
                        continue
                    if t in ("++", "--") and not wort.neu:
                        self.nimm()
                        continue
                    if t == "?":
                        self.nimm()
                        self.ausdruck(b, komma=False)
                        self.erwarte(":")
                        break
                    if t in ZWISCHEN or (t == "," and komma):
                        self.nimm()
                        break
                elif wort.art == "backtick" and t.startswith("`"):
                    self.backticks(b)                    # tag`…`
                    continue
                elif wort.art == "name" and (t == "instanceof" or (t == "in" and not ohne_in)):
                    self.nimm()
                    break
                return

    def wert(self, b: Bereich) -> None:
        """Ein Wert: ein Name, eine Zahl, ein Text, eine Funktion, «(…)», «[…]», «{…}»."""
        wort = self.sieh()
        t = wort.text
        if wort.art == "name":
            if t == "function" or (t == "async" and self.ist("function", 1)):
                self.funktion(b, deklaration=False)
            elif t == "class":
                self.klasse(b, deklaration=False)
            elif self.ist("=>", 1) or (t == "async" and self.pfeil_folgt(1)):
                self.pfeil(b)
            elif t == "new":
                self.i += 3                              # new.target
            else:
                self.nimm()
                if t not in WERTE:
                    self.bezug(wort, b)
        elif wort.art == "zeichen" and t == "(":
            if self.pfeil_folgt(0):
                self.pfeil(b)
            else:
                self.nimm()
                self.ausdruck(b)
                self.erwarte(")")
        elif wort.art == "zeichen" and t == "[":
            self.nimm()
            self.folge(b, "]")
        elif wort.art == "zeichen" and t == "{":
            self.nimm()
            self.objekt(b)
        elif wort.art == "backtick" and t.startswith("`"):
            self.backticks(b)
        elif wort.art in ("zahl", "text", "muster", "privat"):
            self.nimm()
        else:
            raise Unverstanden(wort, "ein Wert")

    def folge(self, b: Bereich, zu: str) -> None:
        """Werte mit Kommas bis ``zu`` -- die öffnende Klammer ist gelesen; Lücken wie in «[a, , b]»."""
        while not self.ist(zu):
            if not self.ist(","):
                self.ausdruck(b, komma=False)
            if not self.ist(","):
                break
            self.nimm()
        self.erwarte(zu)

    def objekt(self, b: Bereich) -> None:
        """
        Ein Objekt -- die öffnende «{» ist gelesen. Ein Schlüssel ist kein
        Bezug, auch nicht als Methode, «{ m() {} }»; nur kurz, «{ a }», nennt
        er den Namen.
        """
        while not self.ist("}"):
            if self.ist("..."):
                self.nimm()
                self.ausdruck(b, komma=False)
            else:
                self.vorsaetze()
                name = self.schluessel(b)
                if self.ist(":"):
                    self.nimm()
                    self.ausdruck(b, komma=False)
                elif self.ist("("):
                    self.rumpf(b)
                else:
                    self.bezug(name, b)
                    if self.ist("="):                    # «({ a = 1 } = x)»
                        self.nimm()
                        self.ausdruck(b, komma=False)
            if not self.ist(","):
                break
            self.nimm()
        self.erwarte("}")

    def backticks(self, b: Bereich) -> None:
        """Ein Text in Backticks: Wörter darin sind Text, was in «${…}» steht, ist ein Ausdruck."""
        wort = self.nimm()
        while wort.text.endswith("${"):
            self.ausdruck(b)
            wort = self.nimm()
            if wort.art != "backtick":
                raise Unverstanden(wort, "«}»")


class Befund(NamedTuple):
    """Was in einem Modul nicht stimmt, je als «Zeile: Name»."""

    #: Benutzt, aber weder eingeführt noch angelegt noch dem Browser bekannt.
    unbekannt: List[str]
    #: Eingeführt, aber nirgends benutzt.
    ungenutzt: List[str]


def befund(leser: Leser) -> Befund:
    """Sucht jeden genannten Namen in den Bereichen, von innen nach aussen."""
    unbekannt, genutzt = [], set()
    for wort, bereich in leser.bezuege:
        while bereich is not None and wort.text not in bereich.namen:
            bereich = bereich.aussen
        if bereich is None and wort.text not in GLOBAL:
            unbekannt.append(f"{wort.zeile}: {wort.text}")
        elif bereich is leser.modul:
            genutzt.add(wort.text)
    ungenutzt = [f"{wort.zeile}: {name}" for name, wort in leser.eingefuehrt.items()
                 if name not in genutzt]
    return Befund(unbekannt, ungenutzt)


def exporte(module: Dict[Path, Leser]) -> Dict[Path, Set[str]]:
    """Je Modul, was es exportiert -- mit dem, was ``export * from …`` aus einem anderen weitergibt."""
    def von(ort: Path, unterwegs: FrozenSet[Path]) -> Set[str]:
        namen = set(module[ort].exportiert)
        for quelle in module[ort].weiter:
            ziel = (ort.parent / quelle).resolve()
            if ziel in module and ziel not in unterwegs:
                namen |= von(ziel, unterwegs | {ort}) - {"default"}
        return namen
    return {ort: von(ort, frozenset()) for ort in module}


def fehlt_dort(leser: Leser, ort: Path, exportiert: Dict[Path, Set[str]]) -> List[str]:
    """
    Was das Modul an ``ort`` aus einem anderen holt, das es dort nicht gibt:
    «Zeile: Name aus ./x.js» -- oder «Zeile: ./x.js fehlt», wenn es das
    Modul nicht gibt. ``exportiert`` kommt aus :func:`exporte`.
    """
    fehlt = []
    for wort, name, quelle in leser.herkunft:
        ziel = (ort.parent / quelle).resolve()
        if not ziel.is_file():
            fehlt.append(f"{wort.zeile}: {quelle} fehlt")
        elif name != "*" and ziel in exportiert and name not in exportiert[ziel]:
            fehlt.append(f"{wort.zeile}: {name} aus {quelle}")
    return fehlt


def module_der_seite() -> List[Tuple[str, Path, str]]:
    """
    Je Modul der Seite der Name der Datei, ihr Ort und der Quelltext: die
    Dateien in ``web/js`` und, was ``index.html`` selbst als ``<script
    type="module">`` enthält -- mit so vielen Zeilen davor, dass die Zeilen
    stimmen.
    """
    module = [(pfad.name, pfad.resolve(), pfad.read_text(encoding="utf-8"))
              for pfad in sorted(JS.glob("*.js"))]
    html = SEITE.read_text(encoding="utf-8")
    for treffer in re.finditer(r'<script type="module"[^>]*>(.*?)</script>', html, re.S):
        davor = "\n" * html.count("\n", 0, treffer.start(1))
        module.append((SEITE.name, SEITE.resolve(), davor + treffer.group(1)))
    return module


class TestBezeichner(unittest.TestCase):
    """Die Module der Seite, in ``web/js`` und in ``index.html``."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.module = []
        for name, ort, quelltext in module_der_seite():
            try:
                cls.module.append((name, ort, Leser(quelltext)))
            except Unverstanden as fehler:
                cls.module.append((name, ort, fehler))
        cls.exportiert = exporte({ort: leser for _, ort, leser in cls.module
                                  if ort.suffix == ".js" and isinstance(leser, Leser)})

    def test_jeder_name_ist_bekannt(self) -> None:
        self.assertGreater(len(self.module), 100)
        self.assertIn(SEITE.name, [name for name, _, _ in self.module])
        for name, _, leser in self.module:
            with self.subTest(datei=name):
                self.assertIsInstance(leser, Leser, leser)
                self.assertEqual(befund(leser).unbekannt, [], "benutzt, aber weder eingeführt noch angelegt"
                                 " -- ein Name des Browsers kommt in BROWSER")

    def test_jeder_eingefuehrte_name_wird_benutzt(self) -> None:
        for name, _, leser in self.module:
            with self.subTest(datei=name):
                self.assertIsInstance(leser, Leser, leser)
                self.assertEqual(befund(leser).ungenutzt, [], "eingeführt, aber nirgends benutzt")

    def test_jeder_eingefuehrte_name_ist_dort_exportiert(self) -> None:
        """
        Was ein Modul aus einem anderen holt, gibt es dort. Ein Name, den jenes
        nicht exportiert -- verschrieben oder aus dem falschen Modul geholt --,
        hielte die ganze Seite beim Laden an, bevor eine Zeile läuft.
        """
        for name, ort, leser in self.module:
            with self.subTest(datei=name):
                self.assertIsInstance(leser, Leser, leser)
                self.assertEqual(fehlt_dort(leser, ort, self.exportiert), [],
                                 "eingeführt aus einem Modul, das den Namen nicht exportiert")


class TestLeser(unittest.TestCase):
    """Der Leser an kleinen Stücken: was er meldet und was nicht."""

    @staticmethod
    def namen(gefunden: List[str]) -> List[str]:
        return [eintrag.split(": ")[1] for eintrag in gefunden]

    def test_der_fall_vom_21_dezember(self) -> None:
        """Ein Aufruf ohne Einführung, wie ``wahlSchalter`` in ``grundbruch.js``."""
        quelltext = ("import { feld } from './bausteine.js';\n"
                     "import { t } from './sprache.js';\n"
                     "\n"
                     "export function kapitel(g, aendern) {\n"
                     "  return [feld(t('Form'), wahlSchalter({\n"
                     "    werte: ['rechteck', 'streifen'], gewaehlt: g.form,\n"
                     "    setzen: (w) => aendern((x) => { x.form = w; }),\n"
                     "  }), '')];\n"
                     "}\n")
        self.assertEqual(befund(Leser(quelltext)), Befund(["5: wahlSchalter"], []))

    def test_meldet_was_fehlt(self) -> None:
        for quelltext, fehlt in (
                ("f(1);", ["f"]),
                ("x.y(z);", ["x", "z"]),
                ("x = 1;", ["x"]),
                ("const o = { a };", ["a"]),
                ("const o = { [k]: 1, w: v, ...rest };", ["k", "v", "rest"]),
                ("const s = `${a} und ${`${b}`}`;", ["a", "b"]),
                ("function f() { const x = 1; } x;", ["x"]),
                ("function f(p) {} p;", ["p"]),
                ("{ let y = 1; } y;", ["y"]),
                ("for (const k of l) {} k;", ["l", "k"]),
                ("try {} catch (e) {} e;", ["e"]),
                ("const f = ({ a = b }) => a;", ["b"]),
                ("class A { m() { return n; } }", ["n"]),
                ("const g = function h() {}; h();", ["h"]),
                ("export { fehlt };", ["fehlt"]),
        ):
            with self.subTest(quelltext=quelltext):
                self.assertEqual(self.namen(befund(Leser(quelltext)).unbekannt), fehlt)

    def test_meldet_nichts_falsches(self) -> None:
        for quelltext in (
                # Methoden in Objekten und Klassen, Eigenschaften nach dem Punkt
                "const o = { vollstaendig() { return 1; }, get x() { return 2; }, async laden() {} };",
                "class A extends Error { #p = 1; static s = 2; m() { return this.#p + A.s; } }",
                "const o = { a: 1, 'b': 2, default: 3, [Symbol.iterator]: 4 }; o.default; o?.x?.(1);",
                # Parameter mit Vorgaben, ausgepackt, Rest
                "function f({ pruefen = () => '' } = {}, [a, , b] = [], ...r) { return pruefen(a, b, r); }",
                "const g = async ({ a: { b } }) => b; const h = async x => x;",
                # Spread, Text in Backticks, Kommentare, Muster
                "const l = [...knoepfe()]; function knoepfe() { return []; }",
                "const s = `wahlSchalter(${1}) und ${'feld'}`;",
                "// wahlSchalter()\n/* feld(1) */ const a = 'feld(1)';",
                "const r = /wahlSchalter[/]/g; const q = 1 / 2 / 3;",
                # Was weiter unten angelegt ist, gilt schon oben; das Semikolon darf fehlen
                "function f() { return K }\nconst K = 1\nconst L = K",
                # catch, for, Marken, var im Block
                "try {} catch ({ message }) { message; }",
                "for (const [k, v] of Object.entries({})) { k + v; }",
                "aussen: for (let i = 0; i < 2; i++) { continue aussen; }",
                "function f() { { var c = 1; } return c; }",
                # der eigene Name innen, arguments, new.target, import.meta, der Browser
                "const g = function h() { return [h, arguments]; }; import.meta.url;",
                "function F() { return new.target; }",
                "function* zaehlen(n) { for (let i = 0; i < n; i++) yield i; yield; }",
                "document.body; window.x; console.log(Math.PI, undefined);",
                # was ein Modul ausführt
                "export { a } from './a.js'; export * from './b.js'; export * as m from './c.js';",
                "export { a as b }; const a = 1; export default function () { return a; }",
        ):
            with self.subTest(quelltext=quelltext):
                self.assertEqual(befund(Leser(quelltext)).unbekannt, [])

    def test_ungenutzt(self) -> None:
        for quelltext, ungenutzt in (
                ("import { a, b } from './a.js'; a();", ["1: b"]),
                ("import { a } from './a.js';\nfunction f(a) { return a; }", ["1: a"]),
                ("import { a } from './a.js'; // a()", ["1: a"]),
                ("import { a } from './a.js'; export { a };", []),
                ("import * as m from './m.js'; import d, { e as f } from './d.js'; m.x(d, f);", []),
        ):
            with self.subTest(quelltext=quelltext):
                self.assertEqual(befund(Leser(quelltext)).ungenutzt, ungenutzt)

    def test_woher_und_was_exportiert(self) -> None:
        leser = Leser("import { a, b as c } from './x.js';\nimport './y.js';\n"
                      "export const d = 1, { e } = {}; export function f() {} export class K {}\n"
                      "export { d as g }; export default c(a);\n"
                      "export { h as i } from './z.js'; export * from './w.js'; export * as m from './v.js';\n")
        self.assertEqual([(wort.zeile, name, quelle) for wort, name, quelle in leser.herkunft],
                         [(1, "a", "./x.js"), (1, "b", "./x.js"), (2, "*", "./y.js"),
                          (5, "h", "./z.js"), (5, "*", "./w.js"), (5, "*", "./v.js")])
        self.assertEqual(leser.exportiert, {"d", "e", "f", "K", "g", "default", "i", "m"})
        self.assertEqual(leser.weiter, ["./w.js"])

    def test_was_es_dort_nicht_gibt(self) -> None:
        """Ein Name, den das Modul nicht exportiert, und ein Modul, das es nicht gibt."""
        dateien = {
            "a.js": "export function f() {}\nexport default 1;\n",
            "b.js": "export * from './a.js';\nexport const g = 2;\n",
            "c.js": ("import { f, h } from './a.js';\n"
                     "import y, { f as f2, g } from './b.js';\n"  # «export *» gibt kein «default» weiter
                     "import { k } from './fehlt.js';\n"
                     "import x from './a.js';\n"
                     "f(h, y, f2, g, k, x);\n"),
        }
        with tempfile.TemporaryDirectory() as ordner:
            ort = Path(ordner).resolve()
            for name, quelltext in dateien.items():
                (ort / name).write_text(quelltext, encoding="utf-8")
            module = {ort / name: Leser(quelltext) for name, quelltext in dateien.items()}
            self.assertEqual(fehlt_dort(module[ort / "c.js"], ort / "c.js", exporte(module)),
                             ["1: h aus ./a.js", "2: default aus ./b.js", "3: ./fehlt.js fehlt"])

    def test_was_er_nicht_versteht_sagt_er_mit_der_zeile(self) -> None:
        for quelltext in ("const = 1;", "f(;", "a b", "const s = `${a`;", "f(]"):
            with self.subTest(quelltext=quelltext):
                with self.assertRaises(Unverstanden):
                    Leser(quelltext)
        with self.assertRaisesRegex(Unverstanden, "^Zeile 2: "):
            Leser("const a = 1;\nconst = 2;")


if __name__ == "__main__":
    unittest.main()
