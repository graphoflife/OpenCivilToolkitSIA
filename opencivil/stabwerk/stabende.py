"""
opencivil/stabwerk/stabende.py -- die Kräfte an den Enden eines Stabs, für eine Verbindung.

VERANTWORTUNG:
Aus dem Befund eines ebenen oder räumlichen Balkensystems je Kombination die
Schnittgrössen an gewählten Stabenden (:func:`endkraefte`), so wie eine
Verbindung sie nimmt, die äussersten darunter (:func:`aeusserste`) und ihre
Herleitung (:class:`Stabendenherleitung`).

VORZEICHEN:
Eine Verbindung schaut vom Gelenk in ihr Bauteil hinein, und ihr Moment
wächst dorthin mit ``V`` (:mod:`opencivil.verbindungen`). Am Anfang des Stabs
ist das seine eigene Richtung, denn dort ist ``V = dM/dx``
(:mod:`~opencivil.stabwerk.verlauf`). Am Ende schaut sie ihm entgegen: beide
Querkräfte kehren sich um, ``N``, ``T`` und die Momente bleiben. So drückt
eine Last nach unten an beiden Enden eines Trägers mit positivem V auf.

WAS NULL IST:
Ein Gelenk gibt sein Moment nur bis auf die Rundung null. Was darunter liegt
(:data:`RAUSCHEN`), gilt als null -- sonst wiese eine Verbindung ohne Moment
eines von 1e-12 kNm ab. Aus demselben Grund ist jeder Wert auf
:data:`STELLEN` gerundet: zwei Enden, die gleich viel bekommen, haben dann
wirklich denselben Wert, und massgebend ist auf jedem Rechner dasselbe.

EINHEITEN:
SI-Basis: N, Nm, m.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Mapping, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingaben, Prozedur
from opencivil.core.einheiten import fest, groesstes
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, aufgezaehlt, verbunden
from opencivil.stabwerk.stellen import NULL
from opencivil.stabwerk.verlauf import SCHNITTGROESSEN, Stabverlauf

#: Was sich umkehrt, wenn man vom Ende her in den Stab schaut.
AM_ENDE_GEKEHRT = ("V_y", "V_z")

#: Je Querkraft das Moment, das mit ihr waechst.
MOMENT_ZU = {"V_z": "M_y", "V_y": "M_z"}

#: Bis zu welchem Teil der grössten Schnittgrösse des Stabs ein Wert am Ende Rundung ist.
RAUSCHEN = 1e-9

#: Auf so viele Stellen nach dem Komma von N und Nm ist ein Wert gerundet.
STELLEN = 3


@dataclass(frozen=True)
class Stabende:
    """Ein Ende eines Stabs: sein Anfang oder sein Ende."""

    stab: str
    am_ende: bool
    quer: str = "V_z"
    """Welche Querkraft des Stabs die Verbindung als ihr V nimmt: ``V_z`` oder ``V_y``."""

    @property
    def name(self) -> str:
        """Wie es in Meldungen und im Namen einer Kombination heisst: «L2 am Anfang»."""
        return (T("{stab} am Ende", stab=self.stab) if self.am_ende
                else T("{stab} am Anfang", stab=self.stab))


@dataclass(frozen=True)
class Endkraefte:
    """Was in einer Kombination an einem Stabende wirkt, vom Gelenk in den Stab geschaut."""

    kombination: str
    ende: Stabende
    werte: Dict[str, float]
    """Je Schnittgrösse (:data:`~opencivil.stabwerk.verlauf.SCHNITTGROESSEN`) ihr Wert in N oder Nm."""

    @property
    def name(self) -> str:
        """Wie sie als Kombination der Verbindung heisst: «GZT, L2 am Anfang»."""
        return verbunden((self.kombination, self.ende.name), ", ")

    @property
    def V(self) -> float:
        return self.werte[self.ende.quer]

    @property
    def N(self) -> float:
        return self.werte["N"]

    @property
    def M(self) -> float:
        return self.werte[MOMENT_ZU[self.ende.quer]]

    def uebrig(self, nimmt: Sequence[str]) -> List[str]:
        """Welche Schnittgrössen wirken, die eine Verbindung nicht nimmt -- ``nimmt`` aus V, N und M."""
        heisst = {"V": self.ende.quer, "N": "N", "M": MOMENT_ZU[self.ende.quer]}
        genommen = {heisst[z] for z in nimmt}
        return [g for g in SCHNITTGROESSEN if self.werte[g] and g not in genommen]


def endkraefte(kombinationen: Sequence[Tuple[str, Mapping[str, Stabverlauf]]],
               enden: Sequence[Stabende]) -> List[Endkraefte]:
    """
    Je Kombination -- ``(Name, je Stab sein Verlauf)`` -- die Kräfte an jedem
    der ``enden``. Ein Stab, den eine Kombination nicht kennt, zählt dort nicht.
    """
    return [Endkraefte(name, ende, _am(verlaeufe[ende.stab], ende.am_ende))
            for name, verlaeufe in kombinationen for ende in enden if ende.stab in verlaeufe]


def _am(verlauf: Stabverlauf, am_ende: bool) -> Dict[str, float]:
    """Die Schnittgrössen gleich neben dem Knoten, auf der Seite des Stabs."""
    roh = verlauf.bei(verlauf.L, links=True) if am_ende else verlauf.bei(0.0)
    groesste = max(abs(verlauf.extrem(g).massgebend[1]) for g in SCHNITTGROESSEN)
    null = NULL + RAUSCHEN * groesste
    werte = {g: 0.0 if abs(roh[g]) <= null else round(roh[g], STELLEN) for g in SCHNITTGROESSEN}
    return {g: -x if x and am_ende and g in AM_ENDE_GEKEHRT else x for g, x in werte.items()}


def aeusserste(kraefte: Sequence[Tuple[str, Endkraefte]]) -> List[Tuple[str, Endkraefte]]:
    """
    Von den Kräften, je mit ihrem Namen, die mit dem grössten und dem
    kleinsten N und den grössten Beträgen von V und M, in derselben Folge.
    Was überall null ist, zählt nicht; ist alles null, bleibt die erste. Bei
    gleichen Werten zählt die erste.
    """
    raenge = (lambda k: k.N, lambda k: -k.N, lambda k: abs(k.V), lambda k: abs(k.M))
    wahl = {groesstes(kraefte, lambda paar: rang(paar[1]))[0] for rang in raenge
            if any(rang(k) for _, k in kraefte)}
    return [(name, k) for name, k in kraefte if name in wahl] or list(kraefte[:1])


# ===========================================================================
# Die Herleitung
# ===========================================================================


class Stabendenherleitung(Prozedur):
    """
    Woher die Kombinationen einer Verbindung aus einem Balkensystem kommen:
    das System, die Stabenden, die Regel und die äussersten Werte. Sie rechnet
    nichts: die Kräfte stehen fest, bevor die Verbindung gebaut wird.
    """

    THEMA = T("Kräfte vom Stabende")

    def __init__(self, id: str, *, system: str, kraefte: Sequence[Tuple[str, Endkraefte]],
                 nimmt: Sequence[str], hinweise: Sequence[str], **angaben) -> None:
        """
        ``system`` sein Name, ``kraefte`` je mit ihrem Namen als Kombination;
        ``nimmt``: was die Verbindung von V, N und M nimmt. ``hinweise``, je ein
        Satz, warum keine kommt oder was fehlt.
        """
        super().__init__(id, ausgaben=[], bezuege=[], titel=self.THEMA, **angaben)
        self.system, self.kraefte = system, list(kraefte)
        self.nimmt, self.hinweise = tuple(nimmt), list(hinweise)

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        p.titel(self.THEMA)
        if not self.kraefte:
            p.text(verbunden([self.ohne_kombination(), *self.hinweise]))
            return Ausfuehrung({})
        self.woher(p)
        for satz in self.hinweise:
            p.hinweis(satz)
        self.annahmen(p)
        self._tabelle(p)
        return Ausfuehrung({})

    def ohne_kombination(self) -> str:
        """Der Satz, wenn nichts kommt."""
        return T("Aus dem Balkensystem kommt keine Kombination.")

    def woher(self, p: Protokoll) -> None:
        """Aus welchem System, und was daraus genommen ist."""
        p.text(T("Aus dem Balkensystem «{system}»: {enden}. Je Kombination der Tragsicherheit die "
                 "Schnittgrössen gleich neben dem Knoten; jede ist eine Kombination dieser "
                 "Verbindung.", system=self.system,
                 enden=aufgezaehlt(list(dict.fromkeys(k.ende.name for _, k in self.kraefte)))))

    def annahmen(self, p: Protokoll) -> None:
        """Was dabei gilt."""
        p.annahme(T("Das Gelenk der Verbindung liegt im Knoten des Systems. Es zählen nur die "
                    "Kräfte dieses Stabs: was sonst noch am Knoten zieht oder drückt, eine Last, "
                    "ein Lager oder ein anderer Stab, geht nicht durch diese Verbindung."))
        p.annahme(T("V und M sind vom Knoten in den Stab hinein geschaut, unten ist die Seite der "
                    "gestrichelten Faser: am Ende des Stabs kehrt sich V um."))

    def _tabelle(self, p: Protokoll) -> None:
        """Die äussersten -- und wie viele darüber hinaus gerechnet sind."""
        zeigen = aeusserste(self.kraefte)
        spalten = [(z, "kNm" if z == "M" else "kN") for z in self.nimmt]
        p.tabelle(kopf=[T("Kombination"), *(Mathe(rf"{z}_{{Ed}}\ [\mathrm{{{einheit}}}]")
                                            for z, einheit in spalten)],
                  zeilen=[[name, *(Mathe(fest(getattr(k, z) / 1e3, 2)) for z, _ in spalten)]
                          for name, k in zeigen],
                  titel=T("Die äussersten Kräfte"), ausrichtung="l" + "r" * len(spalten))
        if len(zeigen) < len(self.kraefte):
            p.text(T("Das sind die äussersten Werte. Gerechnet sind alle {n}.",
                     n=len(self.kraefte)))
