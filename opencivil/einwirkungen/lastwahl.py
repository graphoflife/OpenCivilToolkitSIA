"""
opencivil/einwirkungen/lastwahl.py -- eine Last aus Schnee, Wind oder Nutzung, wie ein Bauteil sie wählt.

VERANTWORTUNG:
Welche Last eines Gebäudes ein Stab oder eine Platte nimmt: beim Schnee das
Lastbild und die Dachseite, beim Wind die Richtung, die Fläche und ob den
grössten oder den kleinsten Druck. :func:`schneelast` und :func:`windlast`
geben dazu die Flächenlast in kN/m² -- charakteristisch, wie die App sie
zeigt -- oder einen Satz, warum es sie nicht gibt. Bei einer Nutzlast ist es
die Nutzung der Fläche (:func:`nutzlast`,
:mod:`opencivil.einwirkungen.nutzlast`); ein Gebäude braucht sie nicht.

VORZEICHEN:
Schnee und Nutzlast wirken nach unten, je m² Grundriss. Wind ist aussen weniger innen,
positiv gegen die Fläche; wohin das am Bauteil zeigt, sagt
:func:`gegen_die_flaeche`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Mapping, Optional, Sequence, Tuple, Union

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, aufgezaehlt, normstelle
from opencivil.core.wahl import Wahl
from opencivil.einwirkungen.nutzlast import SIA_WERTE, Nutzung
from opencivil.einwirkungen.schnee import Schneebefund
from opencivil.einwirkungen.wind import Windbefund
from opencivil.einwirkungen.windherleitung import FLAECHEN, richtung
from opencivil.stabwerk.raum import Vektor


class Lastquelle(Wahl):
    """Woher der Wert einer Last kommt."""

    HAND = "hand", T("von Hand"), T("Den Wert selbst eingeben")
    SCHNEE = ("schnee", T("Schnee"),
              T("Die Schneelast eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, "
                "ändert sich die Last mit"))
    WIND = ("wind", T("Wind"),
            T("Der Winddruck eines Gebäudes aus der App «Schnee und Wind»; ändert es sich, "
              "ändert sich die Last mit"))
    NUTZLAST = ("nutzlast", T("Nutzlast"),
                T("Die Nutzlast der Norm für die Nutzung der Fläche, etwa 2 kN/m² in Wohnräumen"))

    @property
    def aus_gebaeude(self) -> bool:
        """Ob der Wert von einem Gebäude der App «Schnee und Wind» kommt."""
        return self in (Lastquelle.SCHNEE, Lastquelle.WIND)


class Lastbild(Wahl):
    """Das Lastbild des Schnees (SIA 261:2020, 5.3.1)."""

    GLEICH = "gleich", T("gleichmässig"), T("Lastmodell 1: Der Schnee liegt überall")
    LINKS = "links", T("links verweht"), T("Lastmodell 2: links liegt nur die Hälfte")
    RECHTS = "rechts", T("rechts verweht"), T("Lastmodell 2: rechts liegt nur die Hälfte")


class Seite(Wahl):
    """Die Dachseite, vom Bild der App «Schnee und Wind» her gesehen."""

    LINKS = "links", T("Dach links")
    RECHTS = "rechts", T("Dach rechts")


class Windrichtung(Wahl):
    """Woher der Wind kommt; eine Tabelle des Anhangs C hat nicht jede."""

    W0 = "0", "0°", richtung(0.0)
    W15 = "15", "15°", richtung(15.0)
    W45 = "45", "45°", richtung(45.0)
    W90 = "90", "90°", richtung(90.0)
    W135 = "135", "135°", richtung(135.0)
    W165 = "165", "165°", richtung(165.0)
    W180 = "180", "180°", richtung(180.0)


class Windflaeche(Wahl):
    """Die grossen Flächen eines Gebäudes, wie der Anhang C sie nennt."""

    A = "A", FLAECHEN["A"]
    B = "B", FLAECHEN["B"]
    C = "C", FLAECHEN["C"]
    D = "D", FLAECHEN["D"]
    E = "E", FLAECHEN["E"]
    F = "F", FLAECHEN["F"]
    G = "G", FLAECHEN["G"]
    H = "H", FLAECHEN["H"]


class Querachse(Wahl):
    """In welcher Achse eines Stabs im Raum der Wind wirkt."""

    SELBST = "selbst", T("von selbst"), T("Die Achse des Stabs, die am ehesten in Richtung des Winddrucks zeigt")
    Y = "y", T("in y des Stabs")
    Z = "z", T("in z des Stabs")


class Druckwahl(Wahl):
    """Welcher Druck zählt, wo es zwei gibt -- innen kann der Wind drücken oder ziehen."""

    GROESST = "groesst", T("grösster Druck"), T("Aussen weniger innen: der grössere der beiden Werte")
    KLEINST = ("kleinst", T("grösster Sog"),
               T("Aussen weniger innen: der kleinere der beiden Werte, meist negativ"))


#: Die Flächen des Dachs: nur auf ihnen liegt eine Decke.
DACHFLAECHEN = (Windflaeche.E, Windflaeche.F, Windflaeche.G, Windflaeche.H)


@dataclass(frozen=True)
class Flaechenlast:
    """Eine Last aus Schnee, Wind oder Nutzung."""

    q: float
    """In kN/m²."""

    name: str
    """Welche sie ist: «Schnee, links verweht: Dach links»."""


def schneelast(gebaeude: str, befund: Schneebefund, bild: Lastbild, seite: Seite,
               ) -> Union[Flaechenlast, str]:
    """Die Schneelast einer Dachseite -- oder ein Satz, warum es sie nicht gibt."""
    if len(befund.seiten) == 1:
        # Ein Flach- oder Pultdach hat eine Seite, und auf ihr weht der Wind nichts weg.
        if bild is not Lastbild.GLEICH:
            return T("Auf dem Dach von «{gebaeude}» liegt der Schnee nur gleichmässig – dieses "
                     "Lastbild wählen.", gebaeude=gebaeude)
        return Flaechenlast(befund.seiten[0].q, T("Schnee auf dem Dach"))
    dachseite = befund.seiten[0 if seite is Seite.LINKS else 1]
    return Flaechenlast(dachseite.q_halb if bild.value == seite.value else dachseite.q,
                        T("Schnee, {bild}: {seite}", seite=seite.beschriftung,
                          bild=bild.beschriftung))


def windlast(gebaeude: str, befund: Optional[Windbefund], phi: Windrichtung,
             flaeche: Windflaeche, druck: Druckwahl) -> Union[Flaechenlast, str]:
    """Der Winddruck auf eine Fläche, aussen weniger innen -- oder ein Satz, warum es ihn nicht gibt."""
    if befund is None:
        return T("Bei «{gebaeude}» ist die Windlast ausgeschaltet – dort in der Kachel «Wind» "
                 "einschalten.", gebaeude=gebaeude)
    bild = next((b for b in befund.bilder if b.phi == float(phi.value)), None)
    if bild is None:
        return T("Für «{gebaeude}» gilt Tabelle {nummer}, und sie hat keinen Wind unter {phi} – "
                 "eine andere Richtung wählen: {richtungen}.", gebaeude=gebaeude,
                 nummer=befund.tabelle.nummer, phi=phi.beschriftung,
                 richtungen=aufgezaehlt([f"{b.phi:g}°" for b in befund.bilder]))
    return Flaechenlast(bild.netto(flaeche.value)[0 if druck is Druckwahl.GROESST else 1],
                        T("Wind {richtung}: {flaeche}, {druck}", richtung=phi.erklaerung,
                          flaeche=flaeche.beschriftung, druck=druck.beschriftung))


def nutzlast(nutzung: Nutzung) -> Flaechenlast:
    """Die Nutzlast einer Fläche, die so genutzt wird."""
    return Flaechenlast(nutzung.q, T("Nutzlast {nutzung}: {was}", nutzung=nutzung.value,
                                     was=nutzung.beschriftung))


#: Wohin ein Druck gegen eine Wand zeigt, wenn das Tragwerk steht wie das
#: Bild der App: x nach rechts, im Raum y nach hinten. In der Ebene steht
#: der Giebel hinten links und der vorn rechts, wie im Längsschnitt.
_IN_DER_EBENE = {Windflaeche.A: (1.0, 0.0, 0.0), Windflaeche.B: (-1.0, 0.0, 0.0),
                 Windflaeche.C: (1.0, 0.0, 0.0), Windflaeche.D: (-1.0, 0.0, 0.0)}
_IM_RAUM = {**_IN_DER_EBENE, Windflaeche.C: (0.0, -1.0, 0.0), Windflaeche.D: (0.0, 1.0, 0.0)}


#: Ab welchem Anteil eine Achse in eine Richtung zeigt -- darunter steht sie quer dazu.
_SCHIEF = 1e-9


def gegen_die_flaeche(flaeche: Windflaeche, quer: Mapping[str, Vektor], im_raum: bool,
                      ) -> Tuple[str, float]:
    """
    In welcher der Achsen ``quer`` eines Stabs -- je Name ihr Vektor im
    System -- ein Druck gegen ``flaeche`` wirkt und mit welchem Vorzeichen:
    +1, wo sie ins Gebäude zeigt, sonst −1. Auf das Dach drückt er nach unten.

    Steht der Stab so, dass keine Achse ins Gebäude zeigt -- ein Riegel mit
    dem Druck auf eine Wand, ein Gebäude, das im System anders steht als im
    Bild --, zeigt er nach unten, sonst nach rechts, sonst nach hinten: so
    hängt nichts davon ab, wie herum der Stab gezeichnet ist.
    """
    hinein = (_IM_RAUM if im_raum else _IN_DER_EBENE).get(flaeche, (0.0, 0.0, -1.0))

    def anteil(achse: str) -> float:
        return sum(a * b for a, b in zip(hinein, quer[achse]))

    achse = max(quer, key=lambda a: round(abs(anteil(a)), 9))
    x, y, z = quer[achse]
    zeigt = next((wert for wert in (anteil(achse), -z, x, y) if abs(wert) > _SCHIEF), 1.0)
    return achse, math.copysign(1.0, zeigt)


@dataclass(frozen=True)
class GenommeneLast:
    """Eine Last eines Bauteils, die aus Schnee, Wind oder Nutzung kommt -- für Bild und Herleitung."""

    kennung: str
    """Die Last oder, wo sie auf einer ganzen Platte liegt, die Platte."""

    lastfall: str
    """Die Kennung ihres Lastfalls: auf einer Platte liegt je Lastfall eine."""

    gebaeude: str
    """Wie das Gebäude heisst -- leer bei einer Nutzlast."""

    flaechenlast: Flaechenlast
    breite: Optional[float] = None
    """Die Einflussbreite in m -- nur an einem Stab."""

    vorzeichen: float = 1.0
    richtung: Optional[Wahl] = None
    """Wohin sie am Stab zeigt, wenn ihr Wert positiv ist -- in der Ebene oder im Raum."""

    projiziert: bool = False
    """Je m Grundriss statt je m Stab: Schnee und Nutzlast."""

    @property
    def last(self) -> float:
        """In kN/m² -- an einem Stab in kN/m: Druck ist positiv, wie herum er auch läuft."""
        q = self.flaechenlast.q
        return q if self.breite is None else q * self.breite

    @property
    def wert(self) -> float:
        """Dasselbe, positiv in ihrer :attr:`richtung`: so rechnet das Bauteil damit."""
        return self.vorzeichen * self.last

    @property
    def name(self) -> str:
        if not self.gebaeude:
            return self.flaechenlast.name
        return T("{gebaeude} – {last}", gebaeude=self.gebaeude, last=self.flaechenlast.name)


def schreiben(p: Protokoll, lasten: Sequence[GenommeneLast]) -> None:
    """Die Lasten aus Schnee, Wind und Nutzung: woher sie kommen und wie viel davon ankommt."""
    if not lasten:
        return
    am_stab = lasten[0].breite is not None
    kopf = [T("Last"), T("Woher"), T("Flächenlast [kN/m²]")]
    if am_stab:
        kopf += [T("Einflussbreite [m]"), T("Linienlast [kN/m]")]
        p.text(T("Linienlast ist Flächenlast mal Einflussbreite. Schnee und Nutzlast wirken "
                 "lotrecht je m Grundriss, Wind quer zum Stab: Druck ist positiv, Sog negativ."))
    p.tabelle(kopf, [[g.kennung, g.name, Mathe(fest(g.flaechenlast.q, 2)),
                      *([Mathe(fest(g.breite, 2)), Mathe(fest(g.last, 2))] if am_stab else [])]
                     for g in lasten], titel=T("Lasten aus Schnee, Wind und Nutzung"))
    if any(not g.gebaeude for g in lasten):
        p.text(T("Die Nutzlasten sind charakteristische Werte nach {stelle}.", stelle=normstelle(SIA_WERTE)))
