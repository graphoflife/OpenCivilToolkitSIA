"""
werkzeug/sprache_umschreiben.py -- ein deutscher Text im Code wird eine
Vorlage, die sich übersetzen lässt.

Aus ::

    raise ProjektFehler(f"Die Platte {p.name} ist {h:.0f} mm dick, "
                        f"{n} Lage{'' if n == 1 else 'n'}.")

wird -- wo die Stücke eines Textes schon ``ast`` zu einem macht ::

    raise ProjektFehler(T("Die Platte {p.name} ist {h:.0f} mm dick, {n} Lage{n:|n}.",
                          p=p, h=h, n=n))

Deutsch steht danach Zeichen für Zeichen dasselbe da (:class:`T`); die
Vorlage kann eine Übersetzung bekommen. Umgeschrieben wird an der genauen
Stelle, über ``ast``::

    python3 werkzeug/sprache_umschreiben.py opencivil/x.py:120          # die Texte dieser Zeile
    python3 werkzeug/sprache_umschreiben.py opencivil/x.py --alle       # jeder deutsche Text
    python3 werkzeug/sprache_umschreiben.py opencivil/x.py:120 --probe  # zeigt nur

WIE:
- Ein Feld, das ein Name ist oder an einem hängt (``p.name``, ``h[1]``),
  bleibt, wie es ist; sein Name kommt dazu (``p=p``). Jeder andere Ausdruck
  bekommt einen Namen aus seinem Text (``len(lagen)`` -- ``len_lagen``), und
  das Werkzeug sagt es: ein besserer Name ist oft schnell gefunden.
- ``'A' if n == 1 else 'B'`` wird ``{n:A|B}``, mit ``!=`` umgekehrt. Die
  Vorlage nimmt die Einzahl auch bei -1 und braucht eine Zahl.
- Die geschweiften Klammern des Textes werden verdoppelt; ``!r`` und
  ``:.2f`` bleiben.
- Fehlt ``T`` unter den Einfuhren, kommt es dazu.

WAS ES NUR MELDET:
Was ein Mensch ansehen muss, schreibt es nicht um: ein Text, den ``+``,
``%`` oder ``join`` mit anderem verbindet -- als Ganzes wäre er eine Vorlage,
in Stücken nicht --, ein Feld, das selbst Text zusammensetzt
(``{ort or 'an der Stütze'}``), eine Angabe mit einem Feld darin
(``{x:.{n}f}``) und ``{x=}``.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sprachquellen  # noqa: E402 -- setzt auch den Pfad zum Repo

from opencivil.core.sprache.text import _felder  # noqa: E402

BREITE = sprachquellen.BREITE

#: Die Umwandlung eines Feldes, wie ``ast`` sie zählt.
_UMWANDLUNG = {-1: "", 115: "!s", 114: "!r", 97: "!a"}


class NichtUmgeschrieben(Exception):
    """Ein Text, den ein Mensch ansehen muss -- mit dem Grund."""


@dataclass
class Umschrift:
    """Ein Text, umgeschrieben: die Vorlage, je Name sein Ausdruck, und was zu sagen ist."""

    vorlage: str
    werte: Dict[str, str] = field(default_factory=dict)
    hinweise: List[str] = field(default_factory=list)

    def name_fuer(self, ausdruck: ast.expr) -> str:
        """Der Name eines Feldes: der des Ausdrucks, an dem es hängt, oder einer aus seinem Text."""
        text = ast.unparse(ausdruck)
        for name, wert in self.werte.items():
            if wert == text:
                return name
        teile = [t for t in re.split(r"\W+", text.lower()) if t and not t[0].isdigit()]
        name = ""
        for teil in teile:
            if len(name) + len(teil) > 24:
                break
            name = f"{name}_{teil}" if name else teil
        name = name or "wert"
        basis, i = name, 2
        while name in self.werte:
            name, i = f"{basis}{i}", i + 1
        self.werte[name] = text
        self.hinweise.append(f"Feld «{name}» ist «{text}» – passt der Name?")
        return name


def _wurzel(ausdruck: ast.expr) -> Optional[ast.Name]:
    """
    Der Name, an dem ein Feld hängt, wo ``format`` es selbst liest: ``p``
    in ``p.name``, ``h`` in ``h[1]`` -- ``None`` für jeden anderen Ausdruck.
    """
    while True:
        if isinstance(ausdruck, ast.Name):
            return ausdruck
        if isinstance(ausdruck, ast.Attribute):
            ausdruck = ausdruck.value
        elif isinstance(ausdruck, ast.Subscript) and isinstance(ausdruck.slice, ast.Constant) \
                and isinstance(ausdruck.slice.value, int) and ausdruck.slice.value >= 0:
            ausdruck = ausdruck.value
        else:
            return None


def _feldname(ausdruck: ast.expr, umschrift: Umschrift) -> str:
    """Wie das Feld in der Vorlage heisst: ``p.name`` mit ``p=p``, sonst ein eigener Name."""
    wurzel = _wurzel(ausdruck)
    if wurzel is None:
        return umschrift.name_fuer(ausdruck)
    if umschrift.werte.setdefault(wurzel.id, wurzel.id) != wurzel.id:
        raise NichtUmgeschrieben(f"der Name «{wurzel.id}» steht schon für anderes")
    return ast.unparse(ausdruck)


def _klammern(text: str) -> str:
    return text.replace("{", "{{").replace("}", "}}")


def _einzahl_mehrzahl(wert: ast.expr) -> Optional[Tuple[ast.expr, str, str]]:
    """
    ``'A' if n == 1 else 'B'``: der Ausdruck der Zahl, die Einzahl und die
    Mehrzahl -- ``None`` für jedes andere Feld.
    """
    if not (isinstance(wert, ast.IfExp) and isinstance(wert.test, ast.Compare)
            and len(wert.test.ops) == 1):
        return None
    test = wert.test
    if not all(isinstance(z, ast.Constant) and isinstance(z.value, str)
               for z in (wert.body, wert.orelse)):
        return None
    links, rechts = test.left, test.comparators[0]
    if isinstance(links, ast.Constant) and links.value == 1:
        links, rechts = rechts, links
    if not (isinstance(rechts, ast.Constant) and rechts.value == 1
            and type(rechts.value) is int):
        return None
    if isinstance(test.ops[0], ast.Eq):
        eins, viele = wert.body.value, wert.orelse.value
    elif isinstance(test.ops[0], ast.NotEq):
        eins, viele = wert.orelse.value, wert.body.value
    else:
        return None
    if any(z in eins + viele for z in "{}|"):
        raise NichtUmgeschrieben("die Einzahl oder Mehrzahl enthält «{», «}» oder «|»")
    return links, eins, viele


def umschreiben(knoten: ast.expr, quelle: str) -> Umschrift:
    """Ein Text als Vorlage -- ``NichtUmgeschrieben``, wo ein Mensch ansehen muss."""
    if isinstance(knoten, ast.Constant):
        return Umschrift(_klammern(knoten.value))
    if re.search(r"\{[^{}]*?=\s*(?:![rsa])?\s*(?::[^{}]*)?\}", quelle):
        raise NichtUmgeschrieben("«{x=}» schreibt den Ausdruck selbst hin")
    umschrift = Umschrift("")
    teile = []
    for teil in knoten.values:
        if isinstance(teil, ast.Constant):
            teile.append(_klammern(teil.value))
            continue
        angabe = ""
        if teil.format_spec is not None:
            if not all(isinstance(s, ast.Constant) for s in teil.format_spec.values):
                raise NichtUmgeschrieben("eine Angabe mit einem Feld darin")
            angabe = "".join(s.value for s in teil.format_spec.values)
        zahl = _einzahl_mehrzahl(teil.value)
        if zahl is not None and not angabe and teil.conversion == -1:
            ausdruck, eins, viele = zahl
            teile.append(f"{{{_feldname(ausdruck, umschrift)}:{eins}|{viele}}}")
            continue
        if any(isinstance(k, ast.Constant) and isinstance(k.value, str) and (
                any(z.isspace() for z in k.value) or sprachquellen.deutsch(k.value))
               for k in ast.walk(teil.value)):
            raise NichtUmgeschrieben("ein Feld setzt selbst Text zusammen")
        name = _feldname(teil.value, umschrift)
        teile.append(f"{{{name}{_UMWANDLUNG[teil.conversion]}{':' + angabe if angabe else ''}}}")
    umschrift.vorlage = "".join(teile)
    felder = {re.match(r"[^.\[]*", f).group() for f in _felder(umschrift.vorlage)}
    if felder != set(umschrift.werte):
        raise NichtUmgeschrieben(f"die Felder {sorted(felder)} statt {sorted(umschrift.werte)}")
    return umschrift


# ===========================================================================
# Im Code
# ===========================================================================


def _eltern(baum: ast.AST) -> Dict[int, ast.AST]:
    return {id(kind): knoten for knoten in ast.walk(baum) for kind in ast.iter_child_nodes(knoten)}


def _verbunden(knoten: ast.expr, eltern: Dict[int, ast.AST]) -> Optional[str]:
    """Womit ein Text verbunden ist, das ihn als Ganzes zu Text macht -- ``None``, wo nichts."""
    oben = eltern.get(id(knoten))
    if isinstance(oben, ast.BinOp) and isinstance(oben.op, ast.Add):
        return "«+» verbindet ihn mit anderem"
    if isinstance(oben, ast.BinOp) and isinstance(oben.op, ast.Mod) and oben.left is knoten:
        return "«%» setzt Werte ein"
    if isinstance(oben, ast.Attribute) and oben.attr == "join":
        return "er verbindet mit «join»"
    while isinstance(oben, (ast.List, ast.Tuple, ast.GeneratorExp, ast.ListComp, ast.IfExp)):
        oben = eltern.get(id(oben))
    if isinstance(oben, ast.Call) and isinstance(oben.func, ast.Attribute) \
            and oben.func.attr == "join":
        return "«join» verbindet ihn mit anderem"
    return None


def kandidaten(baum: ast.Module) -> List[ast.expr]:
    """Die deutschen Texte eines Moduls ausserhalb einer Vorlage, wie die Sperrklinke sie zählt."""
    alle = list(ast.walk(baum))
    aus = sprachquellen._ausgenommen(alle)
    innen = {id(k) for j in alle if isinstance(j, ast.JoinedStr) for k in ast.walk(j)
             if k is not j}
    gefunden = []
    for k in alle:
        if id(k) in aus or id(k) in innen:
            continue
        if isinstance(k, ast.JoinedStr):
            text = "".join(v.value for v in k.values if isinstance(v, ast.Constant))
        elif isinstance(k, ast.Constant) and isinstance(k.value, str):
            text = k.value
        else:
            continue
        # Eine Normstelle übersetzt der Wortschatz (sprachquellen.ist_normstelle).
        if sprachquellen._zaehlt(text):
            gefunden.append(k)
    return sorted(gefunden, key=lambda k: (k.lineno, k.col_offset))


def _aufruf(umschrift: Umschrift, spalte: int, roh: bool) -> str:
    """``T("…", a=a)`` an der Spalte ``spalte``, umgebrochen, wo eine Zeile zu lang würde."""
    def literal(s: str) -> str:
        if roh and '"' not in s and not s.endswith("\\") and "\n" not in s:
            return f'r"{s}"'
        return json.dumps(s, ensure_ascii=False)

    werte = ", ".join(f"{name}={ausdruck}" for name, ausdruck in umschrift.werte.items())
    hinten = f", {werte})" if werte else ")"
    einzeilig = f"T({literal(umschrift.vorlage)}{hinten}"
    if spalte + len(einzeilig) <= BREITE:
        return einzeilig
    innen = " " * (spalte + 2)
    teile = textwrap.wrap(umschrift.vorlage, BREITE - spalte - 6, drop_whitespace=False,
                          break_on_hyphens=False, replace_whitespace=False)
    if "".join(teile) != umschrift.vorlage:
        teile = [umschrift.vorlage]
    zeilen = [literal(t) for t in teile]
    text = "T(" + f"\n{innen}".join(zeilen)
    letzte = len(innen) + len(zeilen[-1]) if len(zeilen) > 1 else spalte + len(text)
    if letzte + len(hinten) <= BREITE:
        return text + hinten
    return text + f",\n{innen}" + textwrap.fill(
        werte, BREITE - len(innen), subsequent_indent=innen, break_on_hyphens=False).lstrip() + ")"


def _einfuhr(text: str) -> str:
    """Der Text mit ``T`` unter den Einfuhren aus ``opencivil.core.sprache``."""
    baum = ast.parse(text)
    for knoten in baum.body:
        if isinstance(knoten, ast.ImportFrom) and knoten.module == "opencivil.core.sprache":
            namen = {a.name for a in knoten.names}
            if "T" in namen:
                return text
            if any(a.asname for a in knoten.names):
                break
            zeile = f"from opencivil.core.sprache import {', '.join(sorted(namen | {'T'}))}"
            if len(zeile) > BREITE:
                zeile = "from opencivil.core.sprache import (\n" + textwrap.fill(
                    ", ".join(sorted(namen | {"T"})), BREITE - 4, initial_indent="    ",
                    subsequent_indent="    ") + ")"
            return sprachquellen._ersetzen(text, knoten, zeile)
    einfuhren = [k for k in baum.body if isinstance(k, (ast.Import, ast.ImportFrom))]
    neu = "from opencivil.core.sprache import T"
    if not einfuhren:
        return neu + "\n\n" + text
    # Unter die Einfuhren aus opencivil, nach dem Namen eingereiht.
    eigene = [k for k in einfuhren if isinstance(k, ast.ImportFrom)
              and (k.module or "").startswith("opencivil")]
    davor = [k for k in eigene if (k.module or "") < "opencivil.core.sprache"]
    nach = davor[-1] if davor else (eigene[0] if eigene else einfuhren[-1])
    zeilen = text.splitlines(keepends=True)
    if eigene and not davor:
        zeilen.insert(nach.lineno - 1, neu + "\n")
    else:
        # Ohne Einfuhr aus opencivil eine eigene Gruppe, nach einer Leerzeile.
        zeilen.insert(nach.end_lineno, ("" if eigene else "\n") + neu + "\n")
    return "".join(zeilen)


def datei_umschreiben(pfad: Path, zeilen: Optional[List[int]], probe: bool = False) -> List[str]:
    """
    Schreibt in ``pfad`` die deutschen Texte der ``zeilen`` um -- ohne
    Zeilen jeden. Gibt zurück, was geschah, je Text ein Satz.
    """
    text = pfad.read_text(encoding="utf-8")
    baum = ast.parse(text)
    eltern = _eltern(baum)
    gemeldet, ersetzungen = [], []
    for knoten in kandidaten(baum):
        if zeilen is not None and not any(knoten.lineno <= z <= knoten.end_lineno for z in zeilen):
            continue
        quelle = ast.get_source_segment(text, knoten) or ""
        ort = f"{sprachquellen._relativ(pfad)}:{knoten.lineno}"
        verbunden = _verbunden(knoten, eltern)
        try:
            if verbunden:
                raise NichtUmgeschrieben(verbunden)
            umschrift = umschreiben(knoten, quelle)
        except NichtUmgeschrieben as grund:
            gemeldet.append(f"{ort}: nicht umgeschrieben, {grund}: {quelle[:60]}")
            continue
        roh = bool(re.match(r"[a-zA-Z]*[rR]", quelle))
        ersetzungen.append((knoten, _aufruf(umschrift, knoten.col_offset, roh)))
        gemeldet.append(f"{ort}: {umschrift.vorlage[:70]}")
        gemeldet += [f"{ort}:   {h}" for h in umschrift.hinweise]
    if ersetzungen and not probe:
        for knoten, neu in reversed(ersetzungen):
            text = sprachquellen._ersetzen(text, knoten, neu)
        text = _einfuhr(text)
        ast.parse(text)
        pfad.write_text(text, encoding="utf-8")
    return gemeldet


def main(argumente: Optional[List[str]] = None) -> int:
    teile = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    teile.add_argument("orte", nargs="+", help="datei.py:zeile oder, mit --alle, datei.py")
    teile.add_argument("--alle", action="store_true", help="jeden deutschen Text der Datei")
    teile.add_argument("--probe", action="store_true", help="nur zeigen, nichts ändern")
    a = teile.parse_args(argumente)
    je_datei: Dict[Path, Optional[List[int]]] = {}
    for ort in a.orte:
        name, _, zeile = ort.partition(":")
        pfad = Path(name).resolve()
        if a.alle:
            je_datei[pfad] = None
        elif not zeile.isdigit():
            teile.error(f"«{ort}»: die Zeile fehlt – oder --alle")
        elif je_datei.get(pfad, []) is not None:
            je_datei.setdefault(pfad, []).append(int(zeile))
    for pfad, zeilen in je_datei.items():
        for satz in datei_umschreiben(pfad, zeilen, a.probe):
            print(satz)
    return 0


if __name__ == "__main__":
    sys.exit(main())
