"""
opencivil/verbindungen/arten/traegerende.py -- das Ende eines Trägers, voll oder ausgeklinkt.

VERANTWORTUNG:
Wo am Ende eines I-Trägers sein Steg frei ist, wie hoch er dort noch ist und
ob er am tragenden Bauteil Platz hat. Ein Nebenträger, dessen Oberkante auf
der des Hauptträgers liegt, stösst mit seinem Flansch an dessen Flansch: man
klinkt ihn aus, oben oder oben und unten. Fahnenblech, Stirnplatte und
Winkelanschluss teilen sich, was hier steht.

WAS DIE AUSKLINKUNG ÄNDERT:
Der Block, der aus dem Steg reisst, hat nicht mehr den Flansch als Rand,
sondern die Kante der Ausklinkung (SIA 263:2013, 6.2.4.3). Und an ihrem Ende
trägt nur, was übrig ist -- der Steg mit einem Flansch oder der Steg allein --
die Querkraft und ihr Moment (:class:`~opencivil.verbindungen.bausteine.Restquerschnitt`).

EINHEITEN:
SI-Basis, Höhen ab der Achse des Trägers; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, List, Optional

from opencivil.core.einheiten import MM
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen.bausteine import Lochblech, Restquerschnitt, risse_am_ende
from opencivil.verbindungen.gruppe import Schraubenbild

REFERENZ_RADIUS = "SIA 263/1:2013, 5.5"

#: So viel darf ein Mass daneben liegen, bevor es nicht mehr passt, m.
TOLERANZ = 1e-9


class Ausklinkung(Wahl):
    """Was am Ende des Trägers wegfällt."""

    KEINE = ("keine", beschriftung(T("Nicht ausgeklinkt")),
             T("Der Träger behält beide Flansche bis zu seinem Ende"))
    OBEN = ("oben", beschriftung(T("Oben ausgeklinkt")),
            T("Der obere Flansch fällt weg, damit beide Träger oben bündig sind"))
    BEIDSEITS = ("beidseits", beschriftung(T("Oben und unten ausgeklinkt")),
                 T("Beide Flansche fallen weg: am Ende bleibt nur der Steg"))

    @property
    def schneidet(self) -> bool:
        return self is not Ausklinkung.KEINE


def _felder(ausklinkung: Ausklinkung) -> List[Feld]:
    if ausklinkung is Ausklinkung.KEINE:
        return []
    felder = [
        Feld("l_A", "l_A", MM, T("Länge der Ausklinkung, ab dem Ende des Trägers"), 0,
             beschriftung=T("Länge"), schritt=5,
             hinweis=T("So lang, dass der Träger vor dem Flansch des Hauptträgers bleibt; je "
                       "kürzer, desto kleiner das Moment an ihrem Ende")),
        Feld("h_o", "h_o", MM, T("Tiefe der Ausklinkung oben, ab der Oberkante des Trägers"), 0,
             beschriftung=T("Tiefe oben"), schritt=5,
             hinweis=T("Mindestens Flansch und Ausrundung des Trägers"))]
    if ausklinkung is Ausklinkung.BEIDSEITS:
        felder.append(Feld("h_u", "h_u", MM,
                           T("Tiefe der Ausklinkung unten, ab der Unterkante des Trägers"), 0,
                           beschriftung=T("Tiefe unten"), schritt=5))
    return felder


#: Die Zahlen der Ausklinkung -- ohne sie keine.
VORGABEN = (Gruppe(T("Ausklinkung"), _felder, nach=("ausklinkung",)),)


@dataclass(frozen=True)
class Traegerende:
    """Ein I-Profil und was an seinem Ende wegfällt, m -- ``None``: dort bleibt der Flansch."""

    profil: Profil
    laenge: float = 0.0
    oben: Optional[float] = None
    unten: Optional[float] = None

    @classmethod
    def aus(cls, profil: Profil, ausklinkung: Ausklinkung,
            zahl: Callable[[str], float]) -> "Traegerende":
        if ausklinkung is Ausklinkung.KEINE:
            return cls(profil)
        return cls(profil, zahl("l_A"), zahl("h_o"),
                   zahl("h_u") if ausklinkung is Ausklinkung.BEIDSEITS else None)

    def _m(self, zeichen: str) -> float:
        return self.profil.masse[zeichen] * 1e-3

    @property
    def h(self) -> float:
        return self._m("h")

    @property
    def t_w(self) -> float:
        return self._m("t_w")

    @property
    def ausgeklinkt(self) -> bool:
        return self.oben is not None

    @property
    def flansch(self) -> float:
        """Von der Kante des Trägers bis dahin, wo sein Steg gerade ist."""
        return self._m("t_f") + self._m("r")

    @property
    def hoehe(self) -> float:
        """Wie hoch der Träger an seinem Ende noch ist."""
        return self.h - (self.oben or 0.0) - (self.unten or 0.0)

    def _kante(self, tiefe: Optional[float]) -> float:
        """Von der Achse bis zum Rand des Stegs: zur Ausklinkung oder innen an den Flansch."""
        return self.h / 2.0 - (self._m("t_f") if tiefe is None else tiefe)

    # -- Ob es geht ---------------------------------------------------------

    def pruefen(self, oben: float, h_p: float) -> List[str]:
        """
        Ob die Ausklinkung Flansch und Ausrundung wegnimmt, und ob ein Blech der
        Höhe ``h_p``, ``oben`` unter der Oberkante, auf den geraden Steg passt.
        """
        mm, name = 1e3, self.profil.name
        if any(t is not None and t < self.flansch - TOLERANZ for t in (self.oben, self.unten)):
            return [T("Die Ausklinkung muss mindestens {ab:.0f} mm tief sein: so weit reichen "
                      "Flansch und Ausrundung des {profil}.",
                      ab=math.ceil(self.flansch * mm - 1e-6), profil=name)]
        ab, bis = (self.flansch if t is None else t for t in (self.oben, self.unten))
        platz = self.h - ab - bis
        if oben >= ab - TOLERANZ and oben + h_p <= self.h - bis + TOLERANZ:
            return []
        if self.ausgeklinkt:
            return [T("Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht auf den ausgeklinkten Steg "
                      "des {profil}: gerade ist er über {platz:.0f} mm, ab {ab:.0f} mm unter der "
                      "Oberkante.", h_p=h_p * mm, profil=name, platz=platz * mm, ab=ab * mm)]
        return [T("Der Anschluss ist {h_p:.0f} mm hoch und passt so nicht zwischen die Flansche des "
                  "{profil}: gerade ist der Steg über {platz:.0f} mm, ab {ab:.0f} mm unter der "
                  "Oberkante.", h_p=h_p * mm, profil=name, platz=platz * mm, ab=ab * mm)]

    def am_steg(self, tragend: Profil, spalt: float, laengs: bool,
                kein_platz: Callable[[float, float, float], str]) -> List[str]:
        """
        Ob der Träger, ``spalt`` vor dem Steg des ``tragend``-en Profils, neben
        dessen Flanschen Platz hat: ``laengs`` mit seiner Höhe -- an einem
        Hauptträger --, sonst mit seiner Breite, an einer Stütze. Ausgeklinkt
        zählt, was übrig ist, soweit die Ausklinkung über die Flansche
        hinausreicht. ``kein_platz`` macht den Satz aus dem Platz, was er
        braucht und wie weit die Flansche vorstehen, je in mm.
        """
        mm = 1e3
        m = {k: v * 1e-3 for k, v in tragend.masse.items()}
        frei, vor = m["h"] - 2.0 * (m["t_f"] + m["r"]), (m["b"] - m["t_w"]) / 2.0
        ganz = self.h if laengs else self._m("b")
        vorn = self.hoehe if laengs else self.t_w if self.unten is not None else ganz
        if ganz <= frei + TOLERANZ or spalt >= vor - TOLERANZ:
            return []
        if vorn > frei + TOLERANZ:
            return [kein_platz(frei * mm, vorn * mm, math.ceil(vor * mm - 1e-6))]
        if spalt + self.laenge >= vor - TOLERANZ:
            return []
        if self.ausgeklinkt:
            return [T("Die Ausklinkung muss mindestens {ab:.0f} mm lang sein, damit der {traeger} vor "
                      "den Flanschen des {profil} bleibt.", ab=math.ceil((vor - spalt) * mm - 1e-6),
                      traeger=self.profil.name, profil=tragend.name)]
        return [kein_platz(frei * mm, vorn * mm, math.ceil(vor * mm - 1e-6))]

    def rand(self, bild: Schraubenbild, versatz: float) -> Optional[float]:
        """
        Von der äussersten Schraube zur näheren Kante einer Ausklinkung, längs
        des Stegs. Sein Mindestwert ist eingehalten, sobald das Blech mit
        seinem Randabstand auf den Steg passt (:meth:`pruefen`).
        """
        halb = bild.hoehe / 2.0
        raender = [self._kante(t) - seite * versatz - halb
                   for t, seite in ((self.oben, 1.0), (self.unten, -1.0)) if t is not None]
        return min(raender, default=None)

    def nicht_geprueft(self) -> List[str]:
        return [T("Das Beulen des Stegs neben der Ausklinkung, und dass der Träger dort leichter "
                  "kippt.")] if self.ausgeklinkt else []

    def schreiben(self, p: Protokoll) -> None:
        """Wovon die Nachweise an einer Ausklinkung ausgehen."""
        if self.ausgeklinkt:
            p.annahme(T("Die Ecke der Ausklinkung ist ausgerundet, mit einem Radius von mindestens "
                        "5 mm ({stelle}).", stelle=normstelle(REFERENZ_RADIUS)))
            p.annahme(T("Am Ende der Ausklinkung trägt nur, was vom Träger übrig ist, ohne seine "
                        "Ausrundungen."))

    # -- Für die Nachweise --------------------------------------------------

    def steg(self, bild: Schraubenbild, versatz: float, e_T: float) -> Lochblech:
        """
        Der Steg mit den Schrauben ``bild``, deren Mitte um ``versatz`` über der
        Achse liegt, ``e_T`` vor seinem Ende. Der Block geht von der untersten
        Schraube nach oben; ist auch unten ausgeklinkt, zählt der kürzere Weg.
        """
        halb = bild.hoehe / 2.0
        scherlinie = self._kante(self.oben) - versatz + halb
        if self.unten is not None:
            scherlinie = min(scherlinie, self._kante(self.unten) + versatz + halb)
        return Lochblech(T("Steg des Trägers"), "w", "traeger", self.t_w, e_T,
                         self.rand(bild, versatz),
                         risse_am_ende(bild, e_T, self._kante(self.oben) + self._kante(self.unten),
                                       scherlinie))

    def rest(self, spalt: float) -> Optional[Restquerschnitt]:
        """Was am Ende der Ausklinkung trägt, ``spalt`` neben der Auflagerkraft -- sonst nichts."""
        if self.oben is None:
            return None
        flansch = self.unten is None
        t_f = self._m("t_f") if flansch else 0.0
        return Restquerschnitt("traeger", self.t_w, self.hoehe - t_f, self._m("b") if flansch else 0.0,
                               t_f, spalt + self.laenge, self.h / 2.0 - self.oben)
