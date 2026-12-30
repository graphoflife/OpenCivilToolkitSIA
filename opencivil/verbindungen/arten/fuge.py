"""
opencivil/verbindungen/arten/fuge.py -- was Verbindungen teilen, in denen Beton an Beton betoniert ist.

VERANTWORTUNG:
Eine Betonierfuge (:mod:`.betonierfuge`) und ein Bewehrungsanschluss
(:mod:`.bewehrungsanschluss`) sind dieselbe Fuge: ein Streifen der Breite b,
unten der ältere Beton, darauf der neuere, dazwischen eine mehr oder weniger
raue Fläche und Stäbe quer durch sie (:class:`Form`, :class:`Betonverbindung`).

DIE KRÄFTE:
Je Streifen b: N quer zur Fuge in der Mitte der Dicke, V in ihr, M um ihre
Mitte.

EINHEITEN:
SI-Basis; die Vorgaben in mm.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import MM2
from opencivil.core.latex import zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld
from opencivil.material.basis import Baustoffart
from opencivil.stuetzmauer.fugen import K_C, Fugenflaeche
from opencivil.verbindungen import nachweise_fuge
from opencivil.verbindungen.arten import fuge_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, feld_mm
from opencivil.verbindungen.bauteil import Verbindung, Verbindungsbefund
from opencivil.verbindungen.fuge import K_F, Fuge, Stabende, Stablage, Staebe, gleichgewicht
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

REFERENZ_FLAECHE = "SIA 262:2025, 4.3.4.2"
REFERENZ_QUER = "SIA 262:2025, 5.2.6.2"


def masse_der_fuge() -> List[Feld]:
    return [feld_mm("b", "b", T("Breite des Streifens, für den die Kräfte gelten"), T("Streifen"), 100,
                    T("1000 mm: dann sind N, V und M Werte je Meter")),
            feld_mm("d", "d", T("Dicke der Fuge, in der Richtung von V"), T("Dicke"), 10)]


def masse_der_staebe(lage: Stablage) -> List[Feld]:
    felder = [feld_mm("D", r"\varnothing", T("Durchmesser der Stäbe durch die Fuge"), T("Durchmesser"), 2),
              feld_mm("s", "s", T("Abstand der Stäbe von Achse zu Achse"), T("Teilung"), 25)]
    if lage is Stablage.BEIDSEITS:
        felder.append(feld_mm("c", "c", T("Überdeckung der Stäbe zur Seite"), T("Überdeckung"), 5))
    return [*felder,
            feld_mm("l_u", "l_u", T("Länge der Stäbe unter der Fuge"), T("Länge unten"), 50,
                    T("Senkrecht ab der Fuge, ohne das abgebogene Stück")),
            feld_mm("l_o", "l_o", T("Länge der Stäbe über der Fuge"), T("Länge oben"), 50)]


@dataclass(frozen=True)
class Form:
    """Die Masse in m, die Fuge bei null."""

    b: float
    d: float
    flaeche: Fugenflaeche
    staebe: Optional[Staebe]

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        w, d, staebe = SimpleNamespace(**wahlen), zahl("d"), None
        if w.bewehrt:
            D = zahl("D")
            staebe = Staebe(D, zahl("s"), w.lage,
                            zahl("c") if w.lage is Stablage.BEIDSEITS else (d - D) / 2.0,
                            zahl("l_u"), zahl("l_o"), w.ende)
        return cls(b=zahl("b"), d=d, flaeche=w.flaeche, staebe=staebe, **cls.eigene(w, zahl))

    @classmethod
    def eigene(cls, w: SimpleNamespace, zahl: Callable[[str], float]) -> Dict[str, Any]:
        """Was nur eine Art hat."""
        return {}

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        s, mm = self.staebe, 1e3
        if s is None:
            return []
        saetze = []
        platz = s.lagen * (s.c + s.D) if s.lagen > 1 else s.D
        if platz >= self.d - TOLERANZ:
            saetze.append(T("Die Stäbe haben in der Dicke keinen Platz: d muss mehr als {ab:.0f} mm sein.",
                            ab=platz * mm))
        if s.s <= self.teilung_ab(s) + TOLERANZ:
            saetze.append(T("Die Stäbe stehen zu dicht: s muss mehr als {ab:.0f} mm sein.",
                            ab=self.teilung_ab(s) * mm))
        return saetze

    def teilung_ab(self, s: Staebe) -> float:
        """Mehr als das braucht es von Achse zu Achse."""
        return s.D

    def nicht_geprueft(self) -> Sequence[str]:
        raise NotImplementedError

    def auch_nicht_geprueft(self) -> Sequence[str]:
        return (T("Die Bauteile neben der Fuge, auch ihre Querkraft."),
                T("Schwinden und Temperatur, die Rissbreite und ob die Fuge dicht ist."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        return fuge_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return fuge_bild.raum(self)


class Betonverbindung(Verbindung):
    """Beton auf Beton -- ``stoffe`` je Rolle: ``beton`` unten, ``beton_2`` oben, ``betonstahl`` für die Stäbe."""

    WAHLEN = ("flaeche", "bewehrt", "lage", "ende")
    NACHWEISE = nachweise_fuge.NACHWEISE

    flaeche: Fugenflaeche
    bewehrt: bool = True
    lage: Stablage
    ende: Stabende
    gestossen = False
    plastisch = False

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu die Schubfestigkeit des Betons: nur hier zählt sie."""
        return [*super().bezuege(), *(Eingabebezug(f"tau_cd_{rolle}", stoff.id_von("tau_cd"))
                                      for rolle, stoff in self.stoffe.items() if stoff.art is Baustoffart.BETON)]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        fuge = b.bausteine = Fuge(
            f.b, f.d, f.flaeche, K_C * nachweise_fuge.schwaecher(e, "f_cd").groesse.si, f.staebe,
            K_F * e.g("f_yd_betonstahl").si if f.staebe else 0.0, self.gestossen, self.plastisch)
        b.wirkungen = {k.kennung: gleichgewicht(fuge, k.N.si, abs(k.V.si), abs(k.M.si))
                       for k in self.kombinationen}

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        p.text(T("Beton {oben} auf {unten}, die Fuge {d:.0f} mm dick. N, V und M gelten für einen Streifen von "
                 "{b:.0f} mm, N in der Mitte der Dicke.", oben=self.stoffe["beton_2"].name,
                 unten=self.stoffe["beton"].name, d=f.d * 1e3, b=f.b * 1e3))
        p.annahme(T("Die Oberfläche des älteren Betons ist {flaeche}, dazu sauber und feucht ({stelle}).",
                    flaeche=f.flaeche.beschriftung, stelle=normstelle(REFERENZ_FLAECHE)))
        if f.staebe is not None:
            p.annahme(T("Die Stäbe stehen quer zur Fuge und haben guten Verbund. Verankert wird ihre "
                        "Fliessgrenze, nicht nur die Kraft, die wirkt."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        if b.bausteine.staebe is None:
            return [T("Durch die Fuge gehen keine Stäbe.")]
        return [T("Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.",
                  A=zahlformel("A_s", b.bausteine.A_s, MM2, 0))]
