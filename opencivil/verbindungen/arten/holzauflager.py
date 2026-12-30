"""
opencivil/verbindungen/arten/holzauflager.py -- ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze.

VERANTWORTUNG:
Der Träger drückt mit seiner Auflagerkraft auf die Unterlage, quer zu seiner
Faser. Ein Unterzug wird ebenso quer gedrückt, eine Stütze an ihrer Stirn. Am
Auflager darf der Träger ausgeklinkt sein, unten oder oben. Was das Auflager
mit der Schwelle teilt, steht in :mod:`.druck`.

DIE KRAFT:
V ist die ganze Kraft, die der Träger hier abgibt, nach unten positiv.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, List, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KN
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, beschriftung
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import druck_bild
from opencivil.verbindungen.arten.druck import (
    TOLERANZ, Druckform, Druckverbindung, Wahlen, Zahl, feld_mm,
)
from opencivil.verbindungen.arten.holzende import Verstaerkung
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungskombination
from opencivil.verbindungen.mittel.kerbe import Kerbe
from opencivil.verbindungen.mittel.querdruck import Druckflaeche, Stirnflaeche, Verfahren
from opencivil.verbindungen.nachweise import Verbindungsnachweis
from opencivil.verbindungen.nachweise_druck import NACHWEISE, Kerbschub
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


class Unterlage(Wahl):
    """Worauf der Träger liegt."""

    UNTERZUG = ("unterzug", beschriftung(T("Unterzug")),
                T("Ein Holz, das quer zum Träger durchläuft: auch es wird quer zur Faser gedrückt"))
    STUETZE = ("stuetze", beschriftung(T("Stütze")),
               T("Die Stirn einer Stütze aus Holz: sie wird längs der Faser gedrückt"))


class Kerblage(Wahl):
    """Ob und wo der Träger am Auflager ausgeklinkt ist."""

    KEINE = ("keine", beschriftung(T("Keine", zusammenhang="ausklinkung")),
             T("Der Träger liegt mit seiner ganzen Höhe auf"))
    UNTEN = ("unten", beschriftung(T("Unten")),
             T("Auf der Seite des Auflagers: an der Ecke reisst der Träger quer zur Faser auf"))
    OBEN = ("oben", beschriftung(T("Oben")),
            T("Auf der anderen Seite: das Auflager drückt die Ecke zusammen"))


def _traeger() -> List[Feld]:
    return [feld_mm("b", "b", T("Breite des Trägers"), T("Breite")),
            feld_mm("h", "h", T("Höhe des Trägers"), T("Höhe"))]


def _auflager(unterlage: Unterlage, verfahren: Verfahren) -> List[Feld]:
    felder = [feld_mm("l", "l", T("Auflagerlänge, längs des Trägers"), T("Auflagerlänge")),
              feld_mm("ue", "ü", T("Überstand des Trägers über das Auflager hinaus"), T("Überstand"),
                      hinweis=T("Vom Rand der Fläche bis zum Ende des Trägers"))]
    anhang = verfahren is Verfahren.ANHANG_C
    if anhang:
        felder.append(feld_mm("l_1", "l_1", T("Lichter Abstand zur nächsten Kontaktfläche am Träger"),
                              T("Bis zur nächsten Fläche"), 100))
    if unterlage is Unterlage.STUETZE:
        return [*felder, feld_mm("b_S", "b_S", T("Breite der Stütze, quer zum Träger"),
                                 T("Stütze quer zum Träger"))]
    felder += [feld_mm("b_2", "b_2", T("Breite des Unterzugs, längs des Trägers"),
                       T("Unterzug, Breite")),
               feld_mm("h_2", "h_2", T("Höhe des Unterzugs"), T("Unterzug, Höhe")),
               feld_mm("v_l", "v_l", T("Vorholz des Unterzugs auf der einen Seite des Trägers"),
                       T("Unterzug, Vorholz links")),
               feld_mm("v_r", "v_r", T("Vorholz des Unterzugs auf der anderen Seite des Trägers"),
                       T("Unterzug, Vorholz rechts"))]
    if anhang:
        felder.append(feld_mm("l_2", "l_2", T("Lichter Abstand zum nächsten Träger auf dem Unterzug"),
                              T("Bis zum nächsten Träger"), 100))
    return felder


def _kerbe(ausklinkung: Kerblage, verstaerkung: Verstaerkung) -> List[Feld]:
    if ausklinkung is Kerblage.KEINE:
        return []
    felder = [feld_mm("dh", r"\Delta h", T("Tiefe der Ausklinkung"), T("Tiefe"), 10),
              feld_mm("s", "s", T("Vom Rand des Auflagers bis zur Ecke der Ausklinkung"),
                      T("Auflager bis Ecke"), 5)]
    if ausklinkung is Kerblage.UNTEN and verstaerkung is Verstaerkung.EIGENE:
        felder.append(Feld("R_90", "R_{90,d}", KN,
                           T("Widerstand der Verstärkung gegen Querzug, als Bemessungswert"), 1,
                           beschriftung=T("Widerstand quer"), schritt=1))
    return felder


VORGABEN = (Gruppe(T("Träger"), _traeger),
            Gruppe(T("Auflager"), _auflager, nach=("unterlage", "verfahren")),
            Gruppe(T("Ausklinkung"), _kerbe, nach=("ausklinkung", "verstaerkung")))


@dataclass(frozen=True)
class Form(Druckform):
    """Die Masse in m, der Rand des Auflagers auf der Seite des Überstands bei null."""

    b: float
    h: float
    l: float
    ue: float
    l_1: float
    b_S: Optional[float]
    """Die Breite der Stütze -- ``None``: ein Unterzug."""

    b_2: float
    h_2: float
    v_l: float
    v_r: float
    l_2: float
    ausklinkung: Kerblage
    dh: float
    s: float
    verstaerkt: bool

    ABHEBEN = T("Diese Kraft hebt den Träger ab: das braucht eine Verankerung, und die ist hier nicht "
                "geprüft.")

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        w = SimpleNamespace(**wahlen)
        teile = cls.gemeinsam(w)
        stuetze, gekerbt = w.unterlage is Unterlage.STUETZE, w.ausklinkung is not Kerblage.KEINE

        def wo(gilt: bool, *felder: str) -> dict:
            return {k: zahl(k) if gilt else 0.0 for k in felder}

        return cls(**teile, **{k: zahl(k) for k in ("b", "h", "l", "ue")},
                   b_S=zahl("b_S") if stuetze else None, **wo(teile["anhang_c"], "l_1"),
                   **wo(not stuetze, "b_2", "h_2", "v_l", "v_r"),
                   **wo(not stuetze and teile["anhang_c"], "l_2"), **wo(gekerbt, "dh", "s"),
                   ausklinkung=w.ausklinkung,
                   verstaerkt=w.verstaerkung is Verstaerkung.EIGENE and w.ausklinkung is Kerblage.UNTEN)

    @property
    def b_K(self) -> float:
        """Die Breite des Trägers, auf der es drückt."""
        return self.b if self.b_S is None else min(self.b, self.b_S)

    @property
    def kerbe(self) -> Optional[Kerbe]:
        if self.ausklinkung is Kerblage.KEINE:
            return None
        return Kerbe("holz", self.b, self.h, self.dh, self.l / 2.0 + self.s,
                     self.ausklinkung is Kerblage.UNTEN, self.verstaerkt)

    def flaechen(self) -> tuple:
        traeger = Druckflaeche("holz", T("der Träger"), self.b_K, self.l, (self.ue,), self.l_1,
                               self.h - self.dh, auflager=True, traegerende=True)
        if self.b_S is not None:
            return traeger, Stirnflaeche("holz_2", T("die Stirn der Stütze"), self.b_K, self.l)
        # Im Unterzug liegt die Faser quer zum Träger: seine Breite ist dort die Länge.
        return traeger, Druckflaeche("holz_2", T("der Unterzug"), self.l, self.b,
                                     (self.v_l, self.v_r), self.l_2, self.h_2, auflager=True)

    def pruefen(self) -> List[str]:
        saetze = []
        if self.b_S is None and self.l > self.b_2 + TOLERANZ:
            saetze.append(T("Der Träger kann höchstens auf der ganzen Breite des Unterzugs aufliegen: "
                            "{ist:.0f} mm Auflagerlänge auf {bis:.0f} mm.", ist=self.l * 1e3,
                            bis=self.b_2 * 1e3))
        if self.dh >= self.h - TOLERANZ:
            saetze.append(T("Die Ausklinkung ist so tief wie der Träger hoch: es bleibt nichts übrig."))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Der Träger selbst, auch sein Kippen am Auflager."),
                *([T("Die Biegung im Rest des Trägers an der Ecke der Ausklinkung.")]
                  if self.kerbe else []),
                *([T("Wie die Verstärkung eingebaut ist: dicht an der Ecke und mindestens über 70 % "
                     "der Trägerhöhe.")] if self.verstaerkt else []),
                T("Was den Träger seitlich hält, und eine Kraft, die ihn abhebt."),
                T("Die Stütze selbst, auch ihr Knicken.") if self.b_S is not None else
                T("Der Unterzug selbst."), T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        return druck_bild.auflager(self)

    def raumbild(self) -> Raumbild:
        return druck_bild.auflager_im_raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "traeger": {
        "zeilen": [
            [T("Was"), T("der Träger, der hier endet oder durchläuft. Geprüft ist nur sein "
                         "Auflager, nicht seine Biegung im Feld")],
        ],
    },
    "auflager": {
        "zeilen": [
            [T("Unterlage"), T("einen Unterzug drückt der Träger quer zur Faser, eine Stütze an "
                               "ihrer Stirn")],
            [T("Überstand"), T("geht der Träger mindestens 100 mm über das Auflager hinaus, trägt "
                               "Vollholz mehr")],
            *hilfe.QUERDRUCK,
        ],
    },
    "ausklinkung": {
        "zeilen": [
            [T("Unten"), T("an der Ecke zieht die Auflagerkraft das Holz quer zur Faser auf. Schon "
                           "eine kleine Ausklinkung kostet darum viel")],
            [T("Oben"), T("hier drückt das Auflager die Ecke zusammen: es zählt nur, dass der "
                          "Träger weniger hoch ist")],
            [T("Verstärkung"), T("etwa Vollgewindeschrauben dicht an der Ecke, senkrecht zur "
                                 "Faser. Ihren Widerstand gibt der Hersteller an")],
            [T("Grenzen"), T("die Norm rechnet nur Ausklinkungen bis zur halben Höhe, mit der "
                             "Auflagerkraft höchstens 0.4 · h neben der Ecke")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination der Bemessungswert der ganzen Kraft, die der Träger hier "
                         "abgibt")],
            ["V", T("nach unten positiv. Eine, die den Träger abhebt, prüft die App nicht und sagt "
                    "es")],
        ],
    },
}


class Holzauflager(Druckverbindung):
    """Ein Träger (``holz``) auf einem Unterzug oder einer Stütze (``holz_2``)."""

    WAS = T("Trägerauflager")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = (*Druckverbindung.WAHLEN, "unterlage", "ausklinkung", "verstaerkung")
    NACHWEISE = NACHWEISE
    MASSE = ("b", "h", "l", "ue", "l_1", "b_S", "b_2", "h_2", "v_l", "v_r", "l_2", "dh", "s")
    KRAEFTE = (Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.F),)
    NIMMT = ("V",)

    unterlage: Unterlage
    ausklinkung: Kerblage
    verstaerkung: Verstaerkung
    datenblatt: str

    def kraft(self, k: Verbindungskombination) -> float:
        return k.V.si

    def nachweise(self) -> List[Verbindungsnachweis]:
        """Den an der Ausklinkung nur, wo es eine gibt."""
        return [n for n in super().nachweise()
                if self.ausklinkung is not Kerblage.KEINE or type(n) is not Kerbschub]

    def hinweise(self, f: Form, e: Eingaben) -> List[str]:
        saetze = super().hinweise(f, e)
        if f.verstaerkt and not self.datenblatt.strip():
            saetze.append(T("Zum Widerstand der Verstärkung fehlt noch, woher er kommt."))
        return saetze

    def lage_schreiben(self, f: Form, p: Protokoll) -> None:
        zahlen: Any = dict(b=f.b * 1e3, h=f.h * 1e3, holz=self.stoffe["holz"].name, l=f.l * 1e3,
                           holz_2=self.stoffe["holz_2"].name)
        if f.b_S is None:
            p.text(T("Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf einen Unterzug "
                     "{b_2:.0f} × {h_2:.0f} mm aus {holz_2}. V ist die ganze Kraft, die er hier "
                     "abgibt.", b_2=f.b_2 * 1e3, h_2=f.h_2 * 1e3, **zahlen))
        else:
            p.text(T("Träger {b:.0f} × {h:.0f} mm aus {holz}, {l:.0f} mm aufgelegt auf eine {b_S:.0f} mm "
                     "breite Stütze aus {holz_2}. V ist die ganze Kraft, die er hier abgibt.",
                     b_S=f.b_S * 1e3, **zahlen))
        if f.verstaerkt and self.datenblatt.strip():
            p.text(T("Verstärkung gegen Querzug nach: {quelle}.", quelle=self.datenblatt.strip()))
