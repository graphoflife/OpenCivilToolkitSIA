"""
opencivil/verbindungen/frei/kraftweg.py -- welchen Weg die Kraft durch einen freien Knoten nimmt.

VERANTWORTUNG:
Der Knoten als Netz: jedes Teil ist an den Stellen, wo eine Fuge sitzt oder eine
Kraft angreift, in Stücke geteilt, und jede Fuge verbindet zwei Stellen. Ein Ende
eines Teils ist gehalten.

WANN DER WEG EINDEUTIG IST:
Schneidet man eine Fuge oder ein Stück durch und der Knoten zerfällt, muss durch den
Schnitt genau das, was auf der losen Seite angreift: das sagt das Gleichgewicht
allein. Hält er danach noch zusammen, gibt es einen zweiten Weg, und wie sich die
Kraft teilt, hängt von den Steifigkeiten ab. Dann ist hier ``None``, und der Nachweis
bleibt offen.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Eine Fuge greift an jedem ihrer Teile in einem Punkt an, in ihrer Mitte. Vor und
nach ihr rechnet das Teil mit der ganzen Kraft.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import Dict, List, NamedTuple, Optional, Sequence, Set, Tuple

from opencivil.verbindungen.frei.fugen import Fuge
from opencivil.verbindungen.frei.raum import GLEICH, Kraft, betrag
from opencivil.verbindungen.frei.teile import Schnittgroessen, Teil, Teilende

#: Eine Stelle: welches Teil und die wievielte an ihm.
Stelle = Tuple[int, int]


class Stueck(NamedTuple):
    """Ein Teil zwischen zwei Stellen, an denen etwas an ihm sitzt."""

    teil: int
    nummer: int
    von: float
    bis: float


class Netz:
    """Die Stellen eines Knotens und was sie verbindet."""

    def __init__(self, teile: Sequence[Teil], fugen: Sequence[Fuge], gehalten: Tuple[int, Teilende]) -> None:
        self.teile, self.fugen = teile, fugen
        self.stellen: List[List[float]] = []
        for i, t in enumerate(teile):
            alle = [0.0, t.l, *(self._x(f, w) for f in fugen for w in (0, 1) if f.teile[w] == i)]
            eigene: List[float] = []
            for x in sorted(alle):
                if not eigene or x - eigene[-1] > GLEICH:
                    eigene.append(x)
            self.stellen.append(eigene)
        self.gehalten = self.am_ende(*gehalten)
        self.stuecke = [Stueck(i, n, a, b) for i, x in enumerate(self.stellen)
                        for n, (a, b) in enumerate(zip(x, x[1:]))]

    def _x(self, f: Fuge, welches: int) -> float:
        """Wo eine Fuge längs eines ihrer Teile sitzt."""
        t = self.teile[f.teile[welches]]
        return min(max(t.achsen.lokal(f.verteilung.mitte)[0], 0.0), t.l)

    def an(self, f: Fuge, welches: int) -> Stelle:
        i, x = f.teile[welches], self._x(f, welches)
        return i, min(range(len(self.stellen[i])), key=lambda n: abs(self.stellen[i][n] - x))

    def am_ende(self, teil: int, ende: Teilende) -> Stelle:
        return teil, 0 if ende is Teilende.ANFANG else len(self.stellen[teil]) - 1

    def _kanten(self) -> List[Tuple[Stelle, Stelle]]:
        return [*((self.an(f, 0), self.an(f, 1)) for f in self.fugen),
                *(((s.teil, s.nummer), (s.teil, s.nummer + 1)) for s in self.stuecke)]

    def erreichbar(self, ohne: Optional[int] = None) -> Set[Stelle]:
        """Was mit dem gehaltenen Ende zusammenhängt -- ``ohne`` eine Fuge oder ein Stück, der Reihe nach gezählt."""
        nachbarn: Dict[Stelle, List[Stelle]] = {}
        for n, (a, b) in enumerate(self._kanten()):
            if n != ohne:
                nachbarn.setdefault(a, []).append(b)
                nachbarn.setdefault(b, []).append(a)
        gesehen, offen = {self.gehalten}, [self.gehalten]
        while offen:
            for s in nachbarn.get(offen.pop(), ()):
                if s not in gesehen:
                    gesehen.add(s)
                    offen.append(s)
        return gesehen

    def lose(self) -> List[int]:
        """Teile, die an nichts hängen, was gehalten ist."""
        da = self.erreichbar()
        return [i for i in range(len(self.teile)) if (i, 0) not in da]

    def schnitte(self) -> "Schnitte":
        """Je Fuge und je Stück, welche Stellen ein Schnitt dort löst -- ``None``, wo der Knoten zusammenhält."""
        heraus: List[Optional[Tuple[bool, Set[Stelle]]]] = []
        alle = self.erreichbar()
        for n, (a, b) in enumerate(self._kanten()):
            bleibt = self.erreichbar(ohne=n)
            heraus.append(None if a in bleibt and b in bleibt else (a not in bleibt, alle - bleibt))
        return Schnitte(tuple(heraus[:len(self.fugen)]), tuple(heraus[len(self.fugen):]))


class Schnitte(NamedTuple):
    """Je Fuge und je Stück: ob sein Anfang auf der losen Seite liegt, und was dort alles hängt."""

    fugen: Tuple[Optional[Tuple[bool, Set[Stelle]]], ...]
    stuecke: Tuple[Optional[Tuple[bool, Set[Stelle]]], ...]


class Kraefte(NamedTuple):
    """Was eine Kombination im Knoten bewirkt."""

    fugen: Tuple[Optional[Kraft], ...]
    """Je Fuge, was ihr erstes Teil am zweiten zieht -- ``None``, wo der Weg nicht eindeutig ist."""

    stuecke: Tuple[Optional[Tuple[Schnittgroessen, Schnittgroessen]], ...]
    """Je Stück eines Teils die Schnittgrössen an seinem Anfang und Ende."""

    halt: Kraft
    """Was das gehaltene Ende abgibt, das Moment um diesen Punkt."""

    wirkt: bool

    @property
    def groesste(self) -> float:
        """Die grösste Kraft, die durch eine Fuge geht."""
        return max((betrag(k.F) for k in self.fugen if k is not None), default=0.0)


def kraefte(netz: Netz, schnitte: Schnitte, lasten: Sequence[Tuple[Stelle, Kraft]]) -> Kraefte:
    """Das Gleichgewicht der losen Seite an jedem Schnitt."""
    def durch(s: Optional[Tuple[bool, Set[Stelle]]]) -> Optional[Kraft]:
        """Was die Seite des Anfangs an der anderen zieht."""
        if s is None:
            return None
        summe = Kraft()
        for stelle, k in lasten:
            if stelle in s[1]:
                summe = summe + k
        return summe if s[0] else -summe

    stuecke: List[Optional[Tuple[Schnittgroessen, Schnittgroessen]]] = []
    for stueck, s in zip(netz.stuecke, schnitte.stuecke):
        k, teil = durch(s), netz.teile[stueck.teil]
        # Eine Schnittgrösse ist, was das hintere Stück am vorderen zieht: das Gegenteil.
        stuecke.append(None if k is None else (teil.schnittgroessen(stueck.von, -k),
                                                teil.schnittgroessen(stueck.bis, -k)))
    summe = Kraft()
    for _, k in lasten:
        summe = summe + k
    teil, stelle = netz.gehalten
    punkt = netz.teile[teil].achsen.ort((netz.stellen[teil][stelle], 0.0, 0.0))
    wirkt = any(betrag(k.F) > GLEICH or betrag(k.M) > GLEICH for _, k in lasten)
    return Kraefte(tuple(map(durch, schnitte.fugen)), tuple(stuecke), Kraft(summe.F, summe.um(punkt)), wirkt)
