"""
opencivil/projekt/aufbau/aus_system.py -- die Lastfaelle einer Querschnittsanalyse aus einem Balkensystem.

VERANTWORTUNG:
Was eine Analyse aus ihrem Balkensystem nimmt
(:class:`~opencivil.projekt.aus_system.AusSystemEintrag`), wird hier zu
Lastfaellen (:func:`aus_dem_system`): das System gerechnet, je Kombination
die massgebenden Stellen ihrer Staebe
(:func:`~opencivil.stabwerk.stellen.massgebende_stellen`), jede als
Lastfall der Analyse, dazu die Herleitung. Das geht erst, wenn alle
Balkensysteme gebaut sind -- darum baut die Analyse ihre Nachweise im
zweiten Gang des Aufbaus (:attr:`~opencivil.projekt.aufbau.Bauteilart.danach`).

JE ART DER KOMBINATION (Benutzer, 2026-12-22):
Die Stellen der Tragsicherheit sind Lastfaelle der Analyse, die haeufigen
und die quasi-staendigen eigene Faelle ihrer Stahlspannungen
(:meth:`AusDemSystem.eingesetzt`). Hat das System eine Art, schaetzt die
Analyse sie nicht mehr mit einem Anteil der Tragsicherheit: aus seinen
Stellen leitet sie dann nichts ab (:meth:`AusDemSystem.gibt`), aus ihren
eigenen Lastfaellen weiter. Bis dahin war jede Kombination ein Lastfall der
Tragsicherheit. Die seltenen gehen in keinen Nachweis eines Querschnitts.

KEIN KREIS:
Das System liest die Werte der Analyse -- Flaeche und Traegheitsmomente,
auch wenn seine Staebe genau diese Analyse als Querschnitt haben --, die
Nachweise der Analyse lesen die Stellen des Systems. Die Werte haengen an
der Zeichnung, nicht an den Lastfaellen: erst rechnet das System mit den
Werten, dann laufen die Nachweise.

OHNE STELLEN:
Gibt es das System nicht mehr, rechnet es nicht, hat es keine Kombination
oder keinen der Staebe, sagt es ein grauer Satz an der Analyse
(:attr:`AusDemSystem.ohne`) -- sie rechnet mit ihren eigenen Lastfaellen
weiter. Ein unfertiger Zustand ist kein Fehler (Benutzer, 2026-11-19).
Ebenso ein gewaehlter Stab, der im System keiner mehr ist
(:attr:`AusDemSystem.fehlen`): wer auf eine geloeschte Kennung zeigt, sagt
es am Ort (Benutzer, 2026-11-19).
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Any, Dict, List, Optional, Sequence, Tuple

from opencivil.core.sprache import T, aufgezaehlt, verbunden
from opencivil.core.nachweis import Sammlung
from opencivil.core.wert import kennung_aus
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.projekt.aus_system import Stabwahl
from opencivil.projekt.eintraege import abgeleiteter_fallname
from opencivil.projekt.qa_lastfaelle import QALastfallEintrag
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.projekt.staebe import Querschnittsart
from opencivil.stabwerk.stellen import Stelle, Stellenherleitung, massgebende_stellen

from opencivil.projekt.aufbau.kern import SPANNUNGEN, Aufbau


@dataclass
class AusDemSystem:
    """Was eine Analyse aus ihrem Balkensystem nahm -- oder warum nichts."""

    system: str
    """Sein Name -- wie ihn die Liste der Balkensysteme zeigt; leer, wenn es das System nicht mehr gibt."""

    wahl: Stabwahl
    staebe: List[str] = field(default_factory=list)
    """Die Kennungen der Linien, die zaehlen, in der Folge des Systems."""

    fehlen: List[str] = field(default_factory=list)
    """Gewaehlte Linien, die im System kein Stab mehr sind -- geloescht oder ohne Querschnitt."""

    kandidaten: List[Tuple[str, str]] = field(default_factory=list)
    """Was sich im System waehlen laesst: je Stab seine Kennung und der Name seines Querschnitts."""

    stellen: Dict[Grenzzustand, List[Tuple[str, Stelle]]] = field(default_factory=dict)
    """
    Je Art, die das System hat und die Analyse nachweist, ihre Stellen, jede
    mit ihrem Namen als Lastfall -- eindeutig in der Analyse. Leer unter
    einer Art, deren Kombinationen auf die Staebe nichts bringen.
    """

    ungenutzt: List[Grenzzustand] = field(default_factory=list)
    """Die Arten, die das System hat und die in keinen Nachweis der Analyse gehen."""

    ohne: str = ""
    """Warum es keine Stelle der Tragsicherheit gibt, ein Satz -- leer, wenn es welche gibt."""

    @property
    def hinweise(self) -> List[str]:
        """Was grau an der Analyse steht, je ein Satz: warum kein Lastfall kommt, was fehlt."""
        fehlen = (T("{staebe} {n:ist|sind} im System kein Stab mehr.",
                    staebe=aufgezaehlt(self.fehlen), n=len(self.fehlen)) if self.fehlen else "")
        return [s for s in (self.ohne, fehlen) if s]

    def gibt(self, art: Grenzzustand) -> bool:
        """Ob das System Kombinationen dieser Art hat -- dann schaetzt die Analyse sie nicht."""
        return art in self.stellen

    def eingesetzt(self, eintrag: QuerschnittsanalyseEintrag) -> QuerschnittsanalyseEintrag:
        """
        Die Analyse mit den Stellen neben ihren eigenen Faellen: die der
        Tragsicherheit als Lastfaelle, die des Gebrauchs in der Liste ihrer
        Stahlspannung.
        """
        listen = {s.liste: getattr(eintrag, s.liste) for s in SPANNUNGEN if self.gibt(s.art)}
        arten = {s.liste: s.art for s in SPANNUNGEN}
        return replace(
            eintrag,
            lastfaelle=[*eintrag.lastfaelle, *self.lastfaelle(Grenzzustand.TRAGSICHERHEIT)],
            **{name: replace(liste, faelle=[*liste.faelle, *self.lastfaelle(arten[name])])
               for name, liste in listen.items()})

    def sammlung(self, eintrag: QuerschnittsanalyseEintrag) -> Sammlung:
        """Alle Faelle, die aus dem System kommen, auch die geschaetzten: gezeigt wird der massgebende."""
        namen = {name for stellen in self.stellen.values() for name, _ in stellen}
        for name, _ in self.stellen.get(Grenzzustand.TRAGSICHERHEIT, []):
            namen |= {abgeleiteter_fallname(name, getattr(eintrag, s.liste).anteil)
                      for s in SPANNUNGEN}
        return Sammlung(frozenset(namen), lambda n: T(
            "Massgebend von {n} Stellen aus dem Balkensystem: gerechnet sind alle, hergeleitet "
            "ist nur diese.", n=n))

    def lastfaelle(self, art: Grenzzustand) -> List[QALastfallEintrag]:
        """Die Stellen einer Art als Lastfaelle der Analyse, in kN und kNm."""
        return [QALastfallEintrag(name=name, N_Ed=s.werte["N"] / 1e3,
                                  M_y_Ed=s.werte["M_y"] / 1e3, M_z_Ed=s.werte["M_z"] / 1e3,
                                  V_y_Ed=s.werte["V_y"] / 1e3, V_z_Ed=s.werte["V_z"] / 1e3,
                                  T_Ed=s.werte["T"] / 1e3)
                for name, s in self.stellen.get(art, [])]

    def herleitung(self, id: str, schwerpunkt: Tuple[str, str],
                   **angaben: Any) -> Stellenherleitung:
        """
        Ihre Herleitung, als Prozedur ohne Ausgabe
        (:class:`~opencivil.stabwerk.stellen.Stellenherleitung`) -- ``schwerpunkt``
        die Wert-IDs von ``y_S`` und ``z_S`` der Analyse.
        """
        titel = (T("Stellen aus dem Balkensystem «{system}»", system=self.system) if self.system
                 else T("Stellen aus dem Balkensystem"))
        return Stellenherleitung(id, system=self.system, staebe=self.staebe,
                                 wahl=_WAHL[self.wahl], stellen=self.stellen,
                                 ungenutzt=self.ungenutzt,
                                 hinweise=self.hinweise, schwerpunkt=schwerpunkt,
                                 titel=titel, **angaben)


#: Wie die Herleitung die Wahl der Staebe nennt.
_WAHL = {Stabwahl.MIT_QUERSCHNITT: T("die Stäbe mit dieser Querschnittsanalyse als Querschnitt"),
         Stabwahl.GEWAEHLT: T("die gewählten Stäbe")}


def _rechnet_nicht(name: str) -> str:
    """Der graue Satz, wenn das Balkensystem ``name`` nicht rechnet."""
    return T("Das Balkensystem «{name}» rechnet nicht – warum, steht bei ihm.", name=name)


def aus_dem_system(eintrag: QuerschnittsanalyseEintrag, aufbau: Aufbau,
                   arten: Sequence[Grenzzustand]) -> Optional[AusDemSystem]:
    """
    Was die Analyse ``eintrag`` aus ihrem Balkensystem nimmt -- ``None``
    ohne System. ``arten``: welche Kombinationen sie nachweist. Siehe
    Dateikopf.
    """
    wahl = eintrag.aus_system
    if not wahl.system:
        return None
    teil = aufbau.teile.get(wahl.system)
    if teil is None:
        unfertig = aufbau.unfertige.get(wahl.system)
        if unfertig is None:
            return AusDemSystem("", wahl.stabwahl, ohne=T("Das gewählte Balkensystem gibt es "
                                                          "nicht mehr – ein anderes wählen."))
        return AusDemSystem(unfertig.name, wahl.stabwahl, ohne=_rechnet_nicht(unfertig.name))
    staebe, fehlen = _staebe(eintrag, teil.eintrag)
    namen = {q.kennung: q.name for q in teil.eintrag.querschnitte}
    aus = AusDemSystem(teil.name, wahl.stabwahl, staebe=staebe, fehlen=fehlen,
                       kandidaten=[(l.kennung, namen.get(l.querschnitt, ""))
                                   for l in teil.eintrag.linien if l.stab])
    if not staebe:
        aus.ohne = (T("Im System hat noch kein Stab «{name}» als Querschnitt.", name=eintrag.name)
                    if wahl.stabwahl is Stabwahl.MIT_QUERSCHNITT else T("Noch kein Stab gewählt."))
        return aus
    befund = aufbau.befund_im_aufbau(teil)
    if befund is None or not befund.ergebnis.faelle:
        aus.ohne = _rechnet_nicht(teil.name)
        return aus
    kombinationen: Dict[Grenzzustand, List[Tuple[str, Any]]] = {}
    for k in befund.gerechnet.kombinationen:
        kombinationen.setdefault(k.art, []).append((k.name, befund.verlaeufe(k.name)))
    aus.ungenutzt = [art for art in Grenzzustand if art in kombinationen and art not in arten]
    if not kombinationen:
        aus.ohne = T("Das Balkensystem «{name}» hat noch keine Kombination.", name=teil.name)
        return aus
    vergeben = [f.name for liste in (eintrag.lastfaelle, *(getattr(eintrag, s.liste).faelle
                                                           for s in SPANNUNGEN)) for f in liste]
    aus.stellen = {art: _benannt(massgebende_stellen(kombinationen[art], staebe), vergeben)
                   for art in arten if art in kombinationen}
    if not aus.gibt(Grenzzustand.TRAGSICHERHEIT):
        aus.ohne = T("Das Balkensystem «{name}» hat noch keine Kombination der Tragsicherheit.",
                     name=teil.name)
    elif not aus.stellen[Grenzzustand.TRAGSICHERHEIT]:
        aus.ohne = T("In keiner Kombination der Tragsicherheit wirkt auf diese Stäbe eine "
                     "Schnittgrösse.")
    return aus


def _staebe(eintrag: QuerschnittsanalyseEintrag, system: Any) -> Tuple[List[str], List[str]]:
    """
    Die Staebe, die zaehlen, in der Folge des Systems -- und gewaehlte, die
    es dort nicht mehr gibt oder die keinen Querschnitt haben, in der Folge
    der Wahl.
    """
    wahl = eintrag.aus_system
    traegt = [l for l in system.linien if l.stab]
    if wahl.stabwahl is Stabwahl.GEWAEHLT:
        da = {l.kennung for l in traegt}
        return ([l.kennung for l in traegt if l.kennung in wahl.staebe],
                [k for k in wahl.staebe if k not in da])
    eigene = {q.kennung for q in system.querschnitte
              if q.art is Querschnittsart.ANALYSE and q.bezug == eintrag.kennung}
    return [l.kennung for l in traegt if l.querschnitt in eigene], []


def _benannt(stellen: List[Stelle], vergeben: List[str]) -> List[Tuple[str, Stelle]]:
    """
    Je Stelle ihr Name als Lastfall. Die Nachweise fuehren einen Lastfall
    unter der Kennung seines Namens (:func:`~opencivil.core.wert.kennung_aus`);
    gaebe es die schon, bekommt er eine Nummer dazu.
    """
    belegt = {kennung_aus(n) for n in vergeben}
    heraus = []
    for s in stellen:
        name, n = s.name, 1
        while kennung_aus(name) in belegt:
            n += 1
            name = verbunden((s.name, f"({n})"), " ")
        belegt.add(kennung_aus(name))
        heraus.append((name, s))
    return heraus
