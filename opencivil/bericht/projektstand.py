"""
opencivil/bericht/projektstand.py -- wie es um jeden Eintrag und ums Projekt steht.

VERANTWORTUNG:
Eine Antwort je Eintrag -- erfuellt, nicht erfuellt, nicht gefuehrt, kein
Nachweis (:class:`~opencivil.core.nachweis.Stand`) -- mit ihrem Satz und dem
massgebenden Nachweis, und daraus eine fuers ganze Projekt. Die Seite zeigt sie
in der Kopfzeile, an jedem Eintrag links und in der Uebersicht, der Zugang fuer
Claude im Kopf seiner Antwort.

Bis 2026-12-21 zaehlte die Kopfzeile in JavaScript und der Zugang in Python,
jeder mit eigenen Worten und eigener Rangfolge; den Stand *je Eintrag* bildete
niemand. Oben stand «ein Nachweis nicht erfüllt», und welcher Eintrag es war,
fand nur, wer jeden oeffnete.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, List, NamedTuple, Optional, Tuple

from opencivil.core.nachweis import NachweisUrteil, Stand, massgebend, standsatz
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau, Projekt
    from opencivil.projekt.aufbau.kern import Bauteil


@dataclass(frozen=True)
class Eintragsstand:
    """Wie es um einen Eintrag steht."""

    kennung: str
    name: str
    app: str
    """Wie seine App ihn nennt: «Stahlbeton-Platte»."""

    urteile: Tuple[NachweisUrteil, ...] = ()
    """
    Seine gefuehrten Urteile, mit denen, die er mit zeigt: beim Fundament
    Grundbruch, Gleiten und Setzung seiner gebundenen Eintraege.
    """

    rechnet: bool = True

    grund: str = ""
    """Warum er nicht rechnet, oder warum er keinen Nachweis fuehrt -- leer, wo nichts fehlt."""

    falsch: bool = False
    """Rechnet er nicht: ob etwas zu aendern ist und nicht nur zu ergaenzen."""

    zaehlt: bool = True
    """
    Ob er in der Uebersicht und im Stand des Projekts steht: nicht die
    Sandboxen, wie im Bericht, und nicht, was ein Fundament bindet -- dessen
    Nachweise zaehlen dort mit.
    """

    @property
    def massgebend(self) -> Optional[NachweisUrteil]:
        return massgebend(self.urteile)

    @property
    def stand(self) -> Stand:
        """
        Der schwerste Stand seiner Nachweise. Rechnet er nicht, steht er wie
        ein Nachweis, der nicht aufgeht, wo etwas falsch ist, und wie einer,
        der sich nicht fuehren liess, wo nur etwas fehlt (Benutzer, 2026-12-03).
        """
        if not self.rechnet:
            return Stand.VERFEHLT if self.falsch else Stand.OFFEN
        return self.massgebend.stand if self.urteile else Stand.OHNE

    @property
    def satz(self) -> str:
        """«1 von 4 Nachweisen nicht erfüllt» oder «rechnet nicht»."""
        return standsatz(u.stand for u in self.urteile) if self.rechnet else T("rechnet nicht")


@dataclass(frozen=True)
class Projektstand:
    """Jeder Eintrag mit seinem Stand, in der Folge von Baum und Bericht, und das Ganze."""

    eintraege: Tuple[Eintragsstand, ...]

    fehlende: int = 0
    """Wie viele Werte dem Rechenwerk fehlen."""

    @property
    def gezaehlt(self) -> List[Eintragsstand]:
        return [e for e in self.eintraege if e.zaehlt]

    @property
    def stand(self) -> Stand:
        if self.fehlende:
            return Stand.VERFEHLT
        return min((e.stand for e in self.gezaehlt), key=lambda s: s.rang, default=Stand.OHNE)

    @property
    def satz(self) -> str:
        """«1 von 12 Nachweisen nicht erfüllt · 2 Einträge sind unvollständig»."""
        ruhend = [e.falsch for e in self.gezaehlt if not e.rechnet]
        falsch, offen = ruhend.count(True), ruhend.count(False)
        teile = [T("{n} {n:Eingabe fehlt|Eingaben fehlen}", n=self.fehlende) if self.fehlende
                 else standsatz(u.stand for e in self.gezaehlt for u in e.urteile)]
        if falsch:
            teile.append(T("{n} {n:Eintrag ist falsch|Einträge sind falsch}", n=falsch))
        if offen:
            teile.append(T("{n} {n:Eintrag ist unvollständig|Einträge sind unvollständig}",
                           n=offen))
        return verbunden(teile, " · ")


class _Halt(NamedTuple):
    """Warum eine Rechnung anhielt, wie :class:`~opencivil.projekt.aufbau.kern.Unfertiges`."""

    grund: str
    falsch: bool


def _angehalten(teil: "Bauteil", loesung: Loesung) -> Optional[_Halt]:
    """
    Die Meldung, die die Rechnung eines Tragwerks anhielt -- ein bewegliches
    System, ein Stab ohne Querschnitt --, die falsche vor der, der nur etwas
    fehlt. Bis 2026-12-21 stand ein solches System als «kein Nachweis» da.
    """
    rechnung = getattr(teil.objekt, "rechnung", None)
    befund = loesung.befunde.get(rechnung.id) if rechnung is not None else None
    halt = [m for m in getattr(befund, "meldungen", ()) if m.haelt_an]
    if not halt:
        return None
    erste = min(halt, key=lambda m: not m.fehler)
    return _Halt(erste.text, erste.fehler)


def projektstand(projekt: "Projekt", aufbau: "Aufbau", loesung: Loesung) -> Projektstand:
    """
    Der Stand jedes Bauteils von ``projekt``, hinter einem Fundament seine
    gebundenen Eintraege -- und der Materialien, die nicht rechnen: ein anderes
    hat keinen.
    """
    urteile = loesung.gefuehrte_urteile

    def einer(eintrag, besitzer=None) -> Eintragsstand:
        kennung = eintrag.kennung
        eigene = tuple(aufbau.urteile_von(kennung, urteile)) if kennung in aufbau.teile else ()
        unfertig = aufbau.unfertige.get(kennung) or (
            None if eigene else _angehalten(aufbau.bauteil(kennung), loesung))
        sandbox = projekt.ist_sandbox((besitzer or eintrag).kennung)
        return Eintragsstand(
            kennung=kennung,
            name=getattr(eintrag, "anzeigename", eintrag.name),
            app=eintrag.BEZEICHNUNG,
            urteile=eigene,
            rechnet=unfertig is None,
            grund=unfertig.grund if unfertig else aufbau.bauteil(kennung).ohne_nachweis,
            falsch=bool(unfertig and unfertig.falsch),
            # Rechnet ein gebundener nicht, fehlen seine Nachweise beim Fundament: dann er selbst.
            zaehlt=not sandbox and (besitzer is None or unfertig is not None),
        )

    eintraege = [einer(m) for m in projekt.materialien if m.kennung in aufbau.unfertige]
    for e in projekt.bauteile():
        eintraege.append(einer(e))
        eintraege += [einer(g.eintrag, e) for g in aufbau.gebunden.values() if g.besitzer is e]
    sandboxen = tuple(f"{t.raum}." for k, t in aufbau.teile.items() if projekt.ist_sandbox(k))
    offene = [f.id for f in loesung.fehlende] or list(loesung.nicht_berechenbar)
    return Projektstand(tuple(eintraege),
                        fehlende=sum(not ziel.startswith(sandboxen) for ziel in offene))
