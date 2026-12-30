"""
opencivil/verbindungen/arten/nagelstoss.py -- zwei Hölzer, mit genagelten Laschen gestossen.

VERANTWORTUNG:
Derselbe Stoss wie in :mod:`.laschenstoss`, mit denselben Laschen und
Kräften, aber genagelt: von beiden Seiten je ein Nagel durch die Lasche in den
Stab. Was genagelte Verbindungen gemeinsam haben, steht in :mod:`.genagelt`.

WAS DICK GENUG IST:
Jedes Holz hat eine Mindestdicke, und eine Lasche trägt erst ab 9 Durchmessern
voll (SIA 265:2012, Tabellen 23 und 28).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Optional

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM
from opencivil.core.latex import zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.material.holz import Holzart
from opencivil.verbindungen import hilfe, nachweise_nagel as am_holz
from opencivil.verbindungen.arten import holz_bild, laschenstoss
from opencivil.verbindungen.arten.genagelt import GenagelteForm, MitNaegeln, nagelfelder
from opencivil.verbindungen.arten.holzende import TOLERANZ, Holzverbindung, regelfelder
from opencivil.verbindungen.bausteine import Bausteine
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel import nagel
from opencivil.verbindungen.mittel.nagel import Bohrung, Drahtgroesse, Nagel, Nagelart, Nagellaschen
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

#: Worauf die üblichen Abstände der Nägel untereinander aufgerundet sind, mm (nach Vorgabe).
STUFE = 5.0


class Nagelabstand(Wahl):
    """Woher die Abstände der Nägel kommen."""

    REGEL = ("regel", beschriftung(T("Regelabstände")), T("Die kleinsten der SIA 265, aufgerundet auf 5 mm"))
    EIGENE = ("eigene", beschriftung(T("Eigene Abstände")),
              T("Frei, ab den Mindestabständen der SIA 265"))


def _abstaende(groesse: Drahtgroesse, bohrung: Bohrung, abstaende: Nagelabstand) -> List[Feld]:
    return regelfelder(nagel.regelabstaende(groesse.d, bohrung, STUFE), abstaende is Nagelabstand.REGEL,
                       bohrung.abstandstabelle)


#: Die Zahlen der Nägel.
VORGABEN_NAEGEL = (
    Gruppe(T("Nägel"), nagelfelder),
    Gruppe(T("Abstände der Nägel"), _abstaende, nach=("groesse", "bohrung", "abstaende")),
)

#: Die Zahlen des Stabs und der Laschen.
VORGABEN_ANSCHLUSS = laschenstoss.VORGABEN_ANSCHLUSS


@dataclass(frozen=True)
class Form(GenagelteForm, laschenstoss.Form):
    """Die Masse einer Seite des Stosses in m."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Nagelstoss.WAHLEN`) und je Feld seiner Zahl in SI."""
        w = SimpleNamespace(**wahlen)
        return cls(stift=Nagel(w.groesse, zahl("l"), w.groesse.d * 1e-3, w.bohrung, w.nagelart),
                   lagen=Nagellaschen(zahl("t_L"), zahl("b")), **cls.gemeinsam(w, zahl), u=zahl("u"))

    @property
    def eindringung(self) -> Optional[float]:
        return self.stift.l - self.lagen.t_1

    @property
    def duennstes(self) -> float:
        return min(self.b, self.lagen.t_1)

    def pruefen(self) -> List[str]:
        ab = self.stift.bohrung.mindestdicke(self.stift.groesse.d)
        if self.lagen.t_1 * 1e3 < ab - TOLERANZ:
            return [T("Die Laschen sind zu dünn für diese Nägel: {ist:.0f} mm, es braucht mindestens "
                      "{ab:.0f} mm ({stelle}).", ist=self.lagen.t_1 * 1e3, ab=ab,
                      stelle=normstelle(self.stift.bohrung.dickentabelle)), *super().pruefen()]
        return super().pruefen()

    def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine:
        """Dieselben Hölzer: in jeder Lasche stecken die Nägel einer Seite, im Stab die beider."""
        b = super().bausteine(holzart)
        lasche, stab = b.stifte.hoelzer
        return replace(b, stifte=replace(b.stifte, hoelzer=(
            replace(lasche, eindringung=self.lagen.t_1, seiten=1),
            replace(stab, eindringung=self.eindringung))))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt der einen Seite."""
        return holz_bild.bild_laschen(self, tief=self.eindringung)

    def raumbild(self) -> Raumbild:
        return holz_bild.raum_laschen(self, tief=self.eindringung)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "holz": {
        "zeilen": [
            [T("Mitte des Stosses"), T("dort gelten V, N und M. Bis zu den Nägeln kommt das Moment "
                                       "V · z dazu. Gerechnet ist eine Seite, die andere ist "
                                       "gleich")],
            *hilfe.HOLZENDE["zeilen"][1:],
        ],
    },
    "laschen": {
        "zeilen": [
            [T("Was"), T("zwei gleiche Laschen aus Holz, so hoch wie der Stab, je eine auf jeder "
                         "Seite. Jede bekommt die Hälfte")],
            [T("Üblich"), T("mindestens 9 Nageldurchmesser dick, sonst tragen die Nägel weniger. "
                            "Unter Zug braucht es oft mehr: die Nägel ziehen an der Innenseite der "
                            "Lasche und biegen sie")],
        ],
    },
    "naegel": {
        "zeilen": [
            [T("Was"), T("auf jeder Seite gleich viele, an denselben Stellen. Reihen und Spalten "
                         "gelten je Lasche und je Seite des Stosses")],
            [T("Länge"), T("die Lasche und mindestens 9 Durchmesser im Stab. Zu lange kommen denen der "
                           "anderen Seite zu nahe")],
            [T("Schaft"), T("mit Rillen trägt ein Nagel ohne Vorbohrung längs der Faser etwas mehr, "
                            "vorgebohrt etwas weniger")],
            hilfe.VORGEBOHRT,
            [T("Hintereinander"), T("mehrere in einer Reihe tragen je weniger, darum hilft eine "
                                    "Reihe mehr als eine Spalte mehr")],
        ],
    },
    "abstaende": {
        "zeilen": [
            [T("Eigene Abstände"), T("dürfen kleiner sein als die üblichen, aber nicht kleiner "
                                     "als die Mindestabstände: ein zu kleiner steht im Bild "
                                     "rot")],
            ["a_1", T("längs der Faser, von Nagel zu Nagel")],
            ["a_2", T("quer zur Faser, von Reihe zu Reihe")],
            ["a_3", T("bis zum Hirnholz. Reissen die Blöcke mit den Nägeln aus, hilft hier am "
                      "meisten")],
            hilfe.STIFTABSTAENDE["zeilen"][-1],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
            ["V", T("die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht")],
            ["N", T("die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Nägel, "
                    "nicht von Stab zu Stab")],
            ["M", T("ein Moment, positiv mit Zug unten")],
            hilfe.KOMBINATIONEN_AM_HOLZ["zeilen"][-1],
        ],
    },
}


class Nagelstoss(MitNaegeln, Holzverbindung):
    """Ein Stab zwischen zwei genagelten Laschen -- ``stoffe`` wie beim Laschenstoss."""

    WAS = T("Genagelte Laschen")
    HILFE = HILFE
    WAHLEN = (*Holzverbindung.WAHLEN, "bohrung", "nagelart")
    VORGABEN = (*VORGABEN_NAEGEL, *VORGABEN_ANSCHLUSS)
    FORM = Form
    MASSE = (*Holzverbindung.MASSE, "t_L", "l")
    NACHWEISE = am_holz.NACHWEISE
    HEBELARM = T("Hebelarm von der Mitte des Stosses zu den Nägeln")
    STEIFIGKEIT = laschenstoss.Laschenstoss.STEIFIGKEIT
    STELLEN_D = 1

    nagelart: Nagelart

    def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        zahlen = dict(holz=self.stoffe["holz"].name, b=f.b * 1e3, h=f.h * 1e3,
                      lasche=self.stoffe["holz_2"].name, t=f.lagen.t_1 * 1e3, n=f.bild.anzahl,
                      nagel=f.stift.name)
        p.text(T("{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
                 "jede Lasche gehen auf jeder Seite des Stosses {n} glatte Nägel {nagel}.", **zahlen)
               if self.nagelart is Nagelart.GLATT else
               T("{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm. Durch "
                 "jede Lasche gehen auf jeder Seite des Stosses {n} Rillennägel {nagel}.", **zahlen))
        p.text(T("Zur Verschiebung kommt der Schlupf dazu, etwa 0.5 bis 1 mm ({stelle}).",
                 stelle=normstelle(nagel.REFERENZ_SCHLUPF)))

    def annahme(self) -> str:
        stelle = normstelle(nagel.REFERENZ_NAGEL)
        return (T("Stab und Laschen sind vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel "
                  "haben mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander "
                  "drücken, zählt nicht.", stelle=stelle) if self.bohrung.vorgebohrt else
                T("Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser, und haben "
                  "mindestens 600 N/mm² Zugfestigkeit ({stelle}). Dass die Stäbe aufeinander drücken, "
                  "zählt nicht.", stelle=stelle))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        f = b.form
        saetze = [T("Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den "
                    "Nägeln ist {z}. Ein Nagel steckt {s} tief im Stab.",
                    z=zahlformel("z", f.z, MM, f.z_stellen), s=zahlformel("s", f.eindringung, MM, 0))]
        werte = am_meisten(self, b, lambda w: w.holz)
        if werte:
            saetze.append(T("Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit "
                            "{M} in allen auf einer Seite.", **werte))
        return saetze
