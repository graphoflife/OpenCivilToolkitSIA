"""
opencivil/einwirkungen/kombinationen.py -- Lastkombinationen, die sich aus den Einwirkungen selbst bilden.

VERANTWORTUNG:
Aus den Lastfällen eines Bauteils, von denen jeder sagt, welche Einwirkung er
ist (:class:`Einwirkungsfall`), alle Kombinationen nach SIA 260:2013: die der
Tragsicherheit (4.4.3.4, Gl. (16)) und die des Gebrauchs, selten, häufig und
quasi-ständig (4.4.4.4, Gl. (20) bis (22)) -- :func:`bilden`.

WAS ZUSAMMEN WIRKT:
Die ständigen Lasten immer, alle mit 1.35 oder alle mit 0.80 (Tabelle 1,
Fussnote 1). Von den veränderlichen jede Zusammenstellung, auch keine: eine,
die entlastet, fällt so weg. Darin führt jede einmal mit γ_Q, die übrigen
begleiten sie mit ψ_0 -- ohne γ_Q dazu. Lastfälle derselben Einwirkung führen
oder begleiten gemeinsam (:attr:`Einwirkungsfall.gruppe`): Nutzlasten
derselben Kategorie wirken in jeder Auswahl, also auch feldweise; von Schnee,
Wind und Temperatur wirkt immer nur ein Lastfall (Benutzer, 2026-12-22).

NICHT DABEI:
Kippen und Abheben (Typ 1), Baugrund (Typ 3), Erdbeben, Anprall, Brand und
Verkehrslasten. Erd- und Wasserdruck gehen über eigene Beiwerte; günstig
zählen sie dann null statt 0.70 oder 0.90 und liegen auf der sicheren Seite.
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass
from typing import Any, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, normstelle, verbunden
from opencivil.core.wahl import Wahl
from opencivil.einwirkungen import schnee, wind

SIA_TRAGSICHERHEIT = "SIA 260:2013, 4.4.3.4, Gl. (16)"
SIA_GAMMA = "SIA 260:2013, Tabelle 1"
SIA_PSI = "SIA 260:2013, Tabelle 2"

#: Die Lastbeiwerte des Typs 2: ständig ungünstig und günstig, veränderlich.
GAMMA_G_SUP, GAMMA_G_INF, GAMMA_Q = 1.35, 0.80, 1.50

#: So viele Kombinationen bilden sich höchstens. Darüber sagt es eine
#: Meldung, und es bildet sich keine -- nie fällt eine still weg.
HOECHSTENS = 1000


class Einwirkung(Wahl):
    """Was ein Lastfall ist -- danach richten sich seine Beiwerte."""

    OFFEN = "offen", T("noch offen"), T("Noch nicht gewählt")
    STAENDIG = ("staendig", T("ständig"),
                T("Eigengewicht und Auflast: wirken immer, mit 1.35 oder, wo sie entlasten, mit 0.80"))
    NUTZLAST = ("nutzlast", T("Nutzlast"),
                T("Personen, Möbel, Lager, Fahrzeuge – die ψ kommen aus der Kategorie"))
    SCHNEE = "schnee", T("Schnee"), T("Die ψ hängen von der Höhe über Meer ab")
    WIND = "wind", T("Wind"), T("Von mehreren Lastfällen Wind wirkt immer nur einer")
    TEMPERATUR = ("temperatur", T("Temperatur"),
                  T("Von mehreren Lastfällen Temperatur wirkt immer nur einer"))
    EIGEN = ("eigen", T("eigene Beiwerte"),
             T("Eine veränderliche Last mit γ und ψ von Hand, etwa Erd- oder Wasserdruck"))


#: Die ψ der Temperatur, wie die des Winds (SIA 260:2013, Tabelle 2).
PSI_TEMPERATUR = (0.6, 0.5, 0.0)


class Grenzzustand(Wahl):
    """Wofür eine Kombination gilt."""

    TRAGSICHERHEIT = ("tragsicherheit", T("Tragsicherheit"),
                      T("Grenzzustand der Tragsicherheit (GZT): mit Lastbeiwerten"))
    SELTEN = ("selten", T("selten"),
              T("Gebrauch (GZG), seltene Lastfälle: wo ein Schaden bleibt"))
    HAEUFIG = ("haeufig", T("häufig"),
               T("Gebrauch (GZG), häufige Lastfälle: wo es im Betrieb stört"))
    QUASISTAENDIG = ("quasi_staendig", T("quasi-ständig"),
                     T("Gebrauch (GZG), quasi-ständige Lastfälle: was lange wirkt, etwa für Risse und "
                       "Kriechen"))

    @property
    def referenz(self) -> str:
        return _REFERENZEN[self]

    @property
    def titel(self) -> str:
        """Für sich allein, über einer Liste: «Gebrauch, selten»."""
        return (self.beschriftung if self is Grenzzustand.TRAGSICHERHEIT
                else T("Gebrauch, {art}", art=self.beschriftung))


_REFERENZEN = {
    Grenzzustand.TRAGSICHERHEIT: SIA_TRAGSICHERHEIT,
    Grenzzustand.SELTEN: "SIA 260:2013, 4.4.4.4, Gl. (20)",
    Grenzzustand.HAEUFIG: "SIA 260:2013, 4.4.4.4, Gl. (21)",
    Grenzzustand.QUASISTAENDIG: "SIA 260:2013, 4.4.4.4, Gl. (22)"}


@dataclass(frozen=True)
class Einwirkungsfall:
    """Ein Lastfall mit seiner Einwirkung und deren Beiwerten."""

    kennung: str
    name: str
    einwirkung: Einwirkung
    psi: Tuple[float, float, float] = (1.0, 1.0, 1.0)
    """ψ_0, ψ_1 und ψ_2 -- bei einem ständigen ohne Bedeutung."""

    gamma: float = GAMMA_Q
    """γ_Q, wenn er führt."""

    gruppe: str = ""
    """Welche Lastfälle eine Einwirkung sind: die mit derselben Gruppe."""

    herkunft: str = ""
    """Woher die ψ sind: «Wohnen», «h₀ = 600 m aus «Halle»»."""

    gebaeude: str = ""
    """Beim Schnee das Gebäude, das die Höhe gibt -- leer, wo sie von Hand ist."""

    @property
    def staendig(self) -> bool:
        return self.einwirkung is Einwirkung.STAENDIG


@dataclass(frozen=True)
class Kombination:
    """Eine gebildete Kombination."""

    kennung: str
    """
    Aus dem Grenzzustand und den Kennungen ihrer Lastfälle, die führenden
    voran: ein Diagramm findet sie wieder, solange es diese gibt.
    """

    name: str
    art: Grenzzustand
    faktoren: Dict[str, float]
    """Je Lastfall (Kennung) sein Beiwert; einer mit null fehlt."""


#: Eine Einwirkung und welche ihrer Lastfälle wirken.
_Wirkend = Tuple[Einwirkungsfall, ...]


def _gruppen(faelle: Sequence[Einwirkungsfall]) -> List[List[Einwirkungsfall]]:
    """Die veränderlichen Lastfälle, je Einwirkung beisammen."""
    gruppen: Dict[str, List[Einwirkungsfall]] = {}
    for f in faelle:
        if not f.staendig:
            gruppen.setdefault(f.gruppe or f.kennung, []).append(f)
    return list(gruppen.values())


def _auswahlen(faelle: Sequence[Einwirkungsfall]) -> List[Tuple[_Wirkend, ...]]:
    """Je veränderliche Einwirkung, was von ihr wirken kann -- nichts zuerst."""
    heraus = []
    for mitglieder in _gruppen(faelle):
        gemeinsam = mitglieder[0].einwirkung is Einwirkung.NUTZLAST
        heraus.append(((), *(m for n in range(1, (len(mitglieder) if gemeinsam else 1) + 1)
                             for m in itertools.combinations(mitglieder, n))))
    return heraus


def anzahl(faelle: Sequence[Einwirkungsfall],
           arten: Iterable[Grenzzustand] = tuple(Grenzzustand)) -> int:
    """
    Wie viele Kombinationen sich höchstens bilden, ohne sie zu bilden: bei
    vielen Lastfällen wären es zu viele, um sie nur zu zählen.
    """
    je = [2 ** len(m) - 1 if m[0].einwirkung is Einwirkung.NUTZLAST else len(m)
          for m in _gruppen(faelle)]
    zusammen = math.prod(1 + n for n in je)
    # Je Zusammenstellung so viele, wie darin führen können; ohne veränderliche eine.
    fuehrend = 1 + sum(n * zusammen // (1 + n) for n in je)
    return sum({Grenzzustand.TRAGSICHERHEIT: 2 * fuehrend, Grenzzustand.QUASISTAENDIG: zusammen}
               .get(art, fuehrend) for art in arten)


def _faktoren(art: Grenzzustand, gamma_g: float, staendige: Iterable[Einwirkungsfall],
              fuehrend: _Wirkend, begleitend: Iterable[Einwirkungsfall]) -> Dict[str, float]:
    """Die Beiwerte einer Kombination -- die eine Stelle, an der die Gleichungen (16) und (20) bis (22) stehen."""
    if art is Grenzzustand.TRAGSICHERHEIT:
        vorn, hinten = (lambda f: f.gamma), (lambda f: f.psi[0])
    elif art is Grenzzustand.SELTEN:
        vorn, hinten = (lambda f: 1.0), (lambda f: f.psi[0])
    elif art is Grenzzustand.HAEUFIG:
        vorn, hinten = (lambda f: f.psi[1]), (lambda f: f.psi[2])
    else:
        vorn = hinten = lambda f: f.psi[2]
    alle = {**{f.kennung: gamma_g for f in staendige}, **{f.kennung: vorn(f) for f in fuehrend},
            **{f.kennung: hinten(f) for f in begleitend}}
    return {kennung: wert for kennung, wert in alle.items() if wert != 0.0}


def _namen(art: Grenzzustand, gamma_g: float, wirkend: str) -> str:
    if art is Grenzzustand.TRAGSICHERHEIT:
        return (T("GZT günstig: {wirkend}", wirkend=wirkend) if gamma_g == GAMMA_G_INF
                else T("GZT: {wirkend}", wirkend=wirkend))
    if art is Grenzzustand.SELTEN:
        return T("GZG selten: {wirkend}", wirkend=wirkend)
    if art is Grenzzustand.HAEUFIG:
        return T("GZG häufig: {wirkend}", wirkend=wirkend)
    return T("GZG quasi-ständig: {wirkend}", wirkend=wirkend)


def kennung(art: Grenzzustand, gamma_g: float, fuehrend: Iterable[Any], begleitend: Iterable[Any]) -> str:
    """Die Kennung einer gebildeten Kombination (:attr:`Kombination.kennung`)."""
    return ":".join((art.value, f"{gamma_g:g}", "+".join(f.kennung for f in fuehrend),
                     "+".join(f.kennung for f in begleitend)))


def bilden(faelle: Sequence[Einwirkungsfall],
           arten: Sequence[Grenzzustand] = tuple(Grenzzustand)) -> List[Kombination]:
    """
    Alle Kombinationen der ``arten``, in ihrer Folge -- je zuerst die mit den
    wenigsten veränderlichen Lasten, in der Folge der Lastfälle. Zwei mit denselben Beiwerten gibt es in
    einer Art nur einmal, und eine ohne jede Last nie.
    """
    staendige = [f for f in faelle if f.staendig]
    zusammen = sorted(itertools.product(*_auswahlen(faelle)),
                      key=lambda z: (sum(len(m) > 0 for m in z), [not m for m in z]))
    heraus: List[Kombination] = []
    for art in arten:
        gesehen = set()
        for gamma_g in ((GAMMA_G_SUP, GAMMA_G_INF) if art is Grenzzustand.TRAGSICHERHEIT else (1.0,)):
            for wirkend in zusammen:
                for fuehrend, begleitend in _fuehrend(wirkend, art):
                    faktoren = _faktoren(art, gamma_g, staendige, fuehrend, begleitend)
                    schluessel = tuple(sorted(faktoren.items()))
                    if not faktoren or schluessel in gesehen:
                        continue
                    gesehen.add(schluessel)
                    lasten = [*fuehrend, *begleitend]
                    teile = verbunden([f.name for f in lasten], " + ") if lasten else T("nur ständige Lasten")
                    heraus.append(Kombination(kennung(art, gamma_g, fuehrend, begleitend),
                                              _namen(art, gamma_g, teile), art, faktoren))
    return heraus


def _fuehrend(wirkend: Tuple[_Wirkend, ...], art: Grenzzustand,
              ) -> Iterator[Tuple[_Wirkend, _Wirkend]]:
    """Je Einwirkung, die führen kann, ihre Lastfälle und die begleitenden -- quasi-ständig führt keine."""
    da = [m for m in wirkend if m]
    if not da or art is Grenzzustand.QUASISTAENDIG:
        yield (), tuple(f for m in da for f in m)
        return
    for i, m in enumerate(da):
        yield m, tuple(f for j, n in enumerate(da) if j != i for f in n)


@dataclass(frozen=True)
class Gebildet:
    """Was sich aus den Lastfällen eines Bauteils bildete -- für Bild und Herleitung."""

    faelle: Tuple[Einwirkungsfall, ...] = ()
    kombinationen: Tuple[Kombination, ...] = ()
    grund: str = ""
    """Warum sich keine bilden -- leer, wo nichts fehlt."""


#: Je Grenzzustand seine Gleichung in Zeichen.
_GLEICHUNGEN = {
    Grenzzustand.TRAGSICHERHEIT: (
        r"E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}"),
    Grenzzustand.SELTEN: r"E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}",
    Grenzzustand.HAEUFIG: r"E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}",
    Grenzzustand.QUASISTAENDIG: r"E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}",
}


def schreiben(p: Protokoll, gebildet: Optional[Gebildet]) -> None:
    """Wie sich die Kombinationen bildeten: die Regel, je Lastfall seine Beiwerte, dann jede Kombination."""
    if gebildet is None or not gebildet.kombinationen:
        return
    p.titel(T("Kombinationen aus den Einwirkungen"), ebene=3)
    p.text(T("Die ständigen Lasten wirken alle mit {sup:g} oder alle mit {inf:g} ({gamma}). Von den "
             "veränderlichen führt je eine, die übrigen begleiten sie mit ψ₀; eine, die entlastet, "
             "fällt weg. Im Namen steht die führende zuerst. Von Schnee, Wind und Temperatur wirkt "
             "immer nur ein Lastfall.",
             sup=GAMMA_G_SUP, inf=GAMMA_G_INF, gamma=normstelle(SIA_GAMMA)))
    arten = list(dict.fromkeys(k.art for k in gebildet.kombinationen))
    for art in arten:
        p.gleichung(_GLEICHUNGEN[art], titel=art.titel, referenz=art.referenz)

    def zahlen(f: Einwirkungsfall) -> List[Mathe | str]:
        if f.staendig:
            return [Mathe(rf"{GAMMA_G_SUP:.2f}\ /\ {GAMMA_G_INF:.2f}"), "–", "–", "–"]
        return [Mathe(fest(f.gamma, 2)), *(Mathe(fest(psi, 2)) for psi in f.psi)]

    p.tabelle([T("Lastfall"), T("Einwirkung"), Mathe(r"\gamma"), Mathe(r"\psi_0"), Mathe(r"\psi_1"),
               Mathe(r"\psi_2")],
              [[f.name, verbunden([f.einwirkung.beschriftung, *([f.herkunft] if f.herkunft else [])], ", "),
                *zahlen(f)] for f in gebildet.faelle],
              titel=T("Beiwerte je Lastfall ({stelle})", stelle=normstelle(SIA_PSI)))
    for art in arten:
        p.tabelle([T("Kombination"), *(f.name for f in gebildet.faelle)],
                  [[k.name, *(Mathe(fest(k.faktoren[f.kennung], 2)) if f.kennung in k.faktoren else "–"
                              for f in gebildet.faelle)]
                   for k in gebildet.kombinationen if k.art is art],
                  titel=T("Kombinationen: {art}", art=art.titel))


def psi_schnee(h_0: float) -> Tuple[float, float, float]:
    """Die ψ des Schnees auf der Bezugshöhe ``h_0`` in m -- unter 60 m null."""
    return tuple(schnee.psi(h_0))


PSI_WIND: Tuple[float, float, float] = tuple(wind.PSI)
