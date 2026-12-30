"""
opencivil/projekt/aufbau/von_stabenden.py -- die Kombinationen einer Verbindung aus einem Balkensystem.

VERANTWORTUNG:
Was eine Verbindung von den Stabenden eines Balkensystems nimmt
(:class:`~opencivil.projekt.aus_system.VonStabendenEintrag`), wird hier zu
Kombinationen (:func:`von_stabenden`): je Kombination der Tragsicherheit die
Kräfte an jedem gewählten Ende (:mod:`opencivil.stabwerk.stabende`), neben
denen von Hand. Die Balkensysteme sind schon gebaut, wenn eine Verbindung an
die Reihe kommt (:data:`~opencivil.projekt.aufbau.BAUTEILE`).

WELCHE QUERKRAFT:
Eine Verbindung nimmt eine Querkraft: längs des Stegs oder, beim
Stützenfuss wählbar, längs der Flansche. Im Raum liegt der Steg eines Profils
in z, in der Ebene, wo es sich um seine starke Achse biegt. Ist es in der
Ebene kein Profil mit zwei verschiedenen Achsen, zählt seine einzige
Querkraft, wie auch immer die Verbindung steht.

WAS SIE NICHT TRÄGT:
Wirkt am Ende etwas, das die Verbindung nicht aufnimmt -- ein Moment an einem
Gelenk, eine Querkraft quer zum Steg, eine Torsion --, rechnet sie nicht,
rot, mit der Grösse und dem Ort. Weggelassen gäbe es ein Urteil, das nicht
stimmt (Plan vom 2026-12-22).
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Any, ClassVar, FrozenSet, List, Optional, Sequence, Tuple

from opencivil.core.einheiten import fest, groesstes
from opencivil.core.nachweis import Sammlung
from opencivil.core.sprache import T, verbunden
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.projekt.balkensystem import Profilachse
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.staebe import Querschnittsart
from opencivil.projekt.verbindung import VerbindungEintrag, VerbindungskombinationEintrag
from opencivil.stabwerk.stabende import (
    Endkraefte, Stabende, Stabendenherleitung, aeusserste, endkraefte,
)
from opencivil.verbindungen.arten import ARTEN

from opencivil.projekt.aufbau.kern import Aufbau
from opencivil.projekt.aufbau.systemkombinationen import (
    benannt, gewaehltes, kein_stab_mehr, kombinationen, ohne_tragsicherheit,
)


@dataclass
class VonStabenden:
    """Was eine Verbindung aus ihrem Balkensystem nahm -- oder warum nichts."""

    quelle: ClassVar[str] = "aus_system"
    """Unter welchem Namen die Seite es liest."""

    system: str
    """Sein Name; leer, wenn es das System nicht mehr gibt."""

    nimmt: Tuple[str, ...]
    """Ob die Verbindung ein Moment nimmt."""

    kraefte: List[Tuple[str, Endkraefte]] = field(default_factory=list)
    """Je Kombination und Ende die Kräfte, mit ihrem Namen -- eindeutig in der Verbindung."""

    ohne: str = ""
    """Warum keine Kombination kommt, ein Satz -- leer, wenn eine kommt."""

    hinweise: List[str] = field(default_factory=list)
    """Was dazu grau dasteht, je ein Satz: warum keine kommt, welcher Stab fehlt, ein anderes Profil."""

    def eingesetzt(self, eintrag: VerbindungEintrag) -> VerbindungEintrag:
        """Die Verbindung mit diesen Kombinationen neben ihren eigenen."""
        return replace(eintrag, kombinationen=[
            *eintrag.kombinationen,
            *(VerbindungskombinationEintrag(name=name, V=k.V / 1e3, N=k.N / 1e3,
                                            M=k.M / 1e3)
              for name, k in self.kraefte)])

    def sammlung(self) -> Sammlung:
        """Alle, die aus dem System kommen: jeder Nachweis zeigt nur die massgebende."""
        return sammlung_aus(frozenset(name for name, _ in self.kraefte))

    def aeusserste(self) -> List[Tuple[str, Endkraefte]]:
        return aeusserste(self.kraefte)

    def verborgen(self) -> frozenset:
        """Die Namen der Kombinationen, die keine der äussersten sind."""
        return frozenset(n for n, _ in self.kraefte) - {n for n, _ in self.aeusserste()}

    def herleitung(self, id: str, **angaben: Any) -> Stabendenherleitung:
        return Stabendenherleitung(id, system=self.system, kraefte=self.kraefte,
                                   nimmt=self.nimmt, hinweise=self.hinweise, **angaben)


def sammlung_aus(namen: FrozenSet[str]) -> Sammlung:
    """Die Kombinationen ``namen`` kommen aus einem Balkensystem: gezeigt wird die massgebende."""
    return Sammlung(namen, lambda n: T(
        "Massgebend von {n} Kombinationen aus dem Balkensystem: gerechnet sind alle, "
        "hergeleitet ist nur diese.", n=n))


def von_stabenden(eintrag: VerbindungEintrag, aufbau: Aufbau, wo: str) -> Optional[VonStabenden]:
    """Was die Verbindung ``eintrag`` aus ihrem Balkensystem nimmt -- ``None`` ohne System."""
    wahl = eintrag.von_stabenden
    if not wahl.system:
        return None
    system = gewaehltes(aufbau, wahl.system)
    von = VonStabenden(system.name, ARTEN[eintrag.art].NIMMT)
    if system.teil is None:
        return _ohne(von, system.ohne)
    querschnitte = {q.kennung: q for q in system.teil.eintrag.querschnitte}
    staebe = {l.kennung: querschnitte.get(l.querschnitt) for l in system.teil.eintrag.linien if l.stab}
    fehlen = [k for k in dict.fromkeys((*wahl.anfaenge, *wahl.enden)) if k not in staebe]
    if fehlen:
        von.hinweise.append(kein_stab_mehr(fehlen))
    enden = [Stabende(k, am_ende, _querkraft(eintrag, q)) for k, q in staebe.items()
             for am_ende, gewaehlt in ((False, wahl.anfaenge), (True, wahl.enden)) if k in gewaehlt]
    if not enden:
        return _ohne(von, T("Noch kein Stabende gewählt."))
    je_art, ohne = kombinationen(aufbau, system.teil)
    if not ohne and Grenzzustand.TRAGSICHERHEIT not in je_art:
        ohne = ohne_tragsicherheit(system.name)
    if ohne:
        return _ohne(von, ohne)
    kraefte = endkraefte(je_art[Grenzzustand.TRAGSICHERHEIT], enden)
    _alles_getragen(kraefte, von.nimmt, wo)
    von.kraefte = benannt(kraefte, [k.name for k in eintrag.kombinationen])
    von.hinweise += _andere_profile(eintrag, {e.stab: staebe[e.stab] for e in enden})
    return von


def _ohne(von: VonStabenden, grund: str) -> VonStabenden:
    von.ohne = grund
    von.hinweise.insert(0, grund)
    return von


def _querkraft(eintrag: VerbindungEintrag, querschnitt: Any) -> str:
    """Welche Querkraft eines Stabs mit diesem Querschnitt die Verbindung nimmt -- siehe Dateikopf."""
    if hasattr(querschnitt, "achse"):  # in der Ebene
        achse = querschnitt.biegeachse
        return "V_z" if achse is None or eintrag.artteil.laengs_des_stegs() is (achse is Profilachse.Y) else "V_y"
    return querkraft_der(eintrag)


def querkraft_der(eintrag: VerbindungEintrag) -> str:
    """Welche Querkraft die Verbindung nimmt, wo z in ihrem Steg liegt."""
    return "V_z" if eintrag.artteil.laengs_des_stegs() else "V_y"


#: Wie eine Schnittgrösse in der Meldung heisst: ihr Zeichen und ihre Einheit.
EINHEIT = {"V_y": "kN", "V_z": "kN", "T": "kNm", "M_y": "kNm", "M_z": "kNm"}


def _alles_getragen(kraefte: List[Endkraefte], nimmt: Sequence[str], wo: str) -> None:
    """Wirft rot, wo an einem Ende etwas wirkt, das die Verbindung nicht aufnimmt -- das Grösste."""
    uebrig = [(k, g) for k in kraefte for g in k.uebrig(nimmt)]
    if not uebrig:
        return
    k, groesse = groesstes(uebrig, lambda kg: abs(kg[0].werte[kg[1]]))
    raise ProjektFehler(
        T("in «{kombination}» wirkt {groesse} = {wert} {einheit} ({ende}) – diese Verbindung nimmt "
          "das nicht auf. Im Balkensystem dort ein Gelenk setzen oder eine andere Verbindung "
          "wählen", ende=k.ende.name, kombination=k.kombination, groesse=groesse,
          wert=fest(k.werte[groesse] / 1e3, 2), einheit=EINHEIT[groesse]), wo=wo, falsch=True)


def _andere_profile(eintrag: VerbindungEintrag, staebe: dict) -> List[str]:
    """Je Stab ein Satz, der im System ein anderes Stahlprofil hat als hier."""
    hier = eintrag.artteil.profil_des_stabs(eintrag)
    return [T("{stab} ist im Balkensystem ein {dort}, hier ist {hier} gewählt.", stab=stab,
              dort=q.profil, hier=hier)
            for stab, q in staebe.items()
            if hier and q.art is Querschnittsart.PROFIL and q.profil != hier]
