"""
opencivil/verbindungen/arten/konsole.py -- eine kurze Konsole aus Beton an einer Stütze.

VERANTWORTUNG:
Eine Last auf einer Lagerplatte, nahe an der Stütze: sie geht in einer schrägen
Strebe nach unten in die Stütze, und oben hält sie ein Zugband aus liegenden
Stäben. Gerechnet wird mit einem Stabwerk (:mod:`~opencivil.verbindungen.stabwerk`),
die Nachweise stehen in :mod:`~opencivil.verbindungen.nachweise_stabwerk`.

DIE KRÄFTE:
V ist die Last auf der Konsole, nach unten positiv. N wirkt an ihrer Oberfläche
waagrecht und zählt in beiden Richtungen als Zug von der Stütze weg.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Das Stabwerk selbst, siehe dort. Liegende Bügel halten die Strebe zusammen; ihre
Menge ist nicht geprüft.

EINHEITEN:
SI-Basis; die Vorgaben in mm.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM2
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen.arten import konsole_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, feld_mm
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.nachweise_stabwerk import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stabwerk import K_QUER, K_SCHIEF, Stabwerk, Zugband, gleichgewicht
from opencivil.verbindungen.zeichnung import Sicht

REFERENZ_ABSTAND = "SIA 262:2025, 5.2.3.2"

#: So viel lichten Abstand haben zwei Stäbe mindestens, auch wenn sie dünner sind (5.2.3.2).
LICHT_AB = 0.020


def _konsole() -> List[Feld]:
    return [feld_mm("l_K", "l_K", T("Wie weit die Konsole vor die Stütze steht"), T("Auskragung"), 10),
            feld_mm("h", "h", T("Höhe der Konsole an der Stütze"), T("Höhe an der Stütze"), 10),
            feld_mm("h_v", "h_v", T("Höhe der Konsole vorn"), T("Höhe vorn"), 10,
                    T("Gleich hoch wie an der Stütze, wo sie unten nicht abgeschrägt ist")),
            feld_mm("b", "b", T("Breite der Konsole"), T("Breite"), 10, T("Die Stütze ist mindestens so breit")),
            feld_mm("h_S", "h_S", T("Dicke der Stütze, in der Richtung der Konsole"), T("Dicke der Stütze"), 10,
                    T("In der Richtung der Konsole"))]


def _last() -> List[Feld]:
    return [feld_mm("a_c", "a_c", T("Abstand der Last von der Stütze"), T("Abstand der Last"), 10,
                    T("Von der Stütze bis zur Mitte der Lagerplatte")),
            feld_mm("l_P", "l_P", T("Länge der Lagerplatte, in der Richtung der Konsole"), T("Länge der Platte"), 10,
                    T("In der Richtung der Konsole")),
            feld_mm("b_P", "b_P", T("Breite der Lagerplatte, quer zur Konsole"), T("Breite der Platte"), 10,
                    T("Quer zur Konsole"))]


def _zugband() -> List[Feld]:
    return [Feld("n", "n", EINHEITSLOS, T("Stäbe des Zugbands"), 0, beschriftung=T("Anzahl Stäbe"), schritt=1,
                 hinweis=T("In einer Lage; eine liegende Schlaufe zählt als zwei")),
            feld_mm("D", r"\varnothing", T("Durchmesser der Stäbe des Zugbands"), T("Durchmesser"), 2),
            feld_mm("c", "c", T("Überdeckung des Zugbands, oben, zur Seite und vorn"), T("Überdeckung"), 5,
                    T("Bis zu diesen Stäben, nicht bis zu den Bügeln")),
            feld_mm("l_S", "l_S", T("Länge der Stäbe in der Stütze"), T("Länge in der Stütze"), 10,
                    T("Waagrecht ab der Konsole, ohne das abgebogene Stück"))]


VORGABEN = (Gruppe(T("Konsole"), _konsole), Gruppe(T("Last und Lagerplatte"), _last),
            Gruppe(T("Zugband"), _zugband))


@dataclass(frozen=True)
class Form:
    """Die Masse in m."""

    l_K: float
    h: float
    h_v: float
    b: float
    h_S: float
    a_c: float
    l_P: float
    b_P: float
    zugband: Zugband

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        ende = SimpleNamespace(**wahlen).ende
        return cls(**{k: zahl(k) for k in ("l_K", "h", "h_v", "b", "h_S", "a_c", "l_P", "b_P")},
                   zugband=Zugband(round(zahl("n")), zahl("D"), zahl("c"), zahl("l_S"), ende, ende))

    @property
    def d(self) -> float:
        """Von der Achse des Zugbands bis unten."""
        return self.h - self.zugband.c - self.zugband.D / 2.0

    @property
    def l_aussen(self) -> float:
        """Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe vorn."""
        return self.l_K - self.a_c + self.l_P / 2.0 - self.zugband.c

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, saetze, band = 1e3, [], self.zugband
        if self.h_v > self.h + TOLERANZ:
            saetze.append(T("Vorn ist die Konsole höher als an der Stütze: h_v darf höchstens {bis:.0f} mm sein.",
                            bis=self.h * mm))
        if self.a_c < self.l_P / 2.0 - TOLERANZ:
            saetze.append(T("Die Lagerplatte reicht in die Stütze: a_c muss mindestens {ab:.0f} mm sein.",
                            ab=self.l_P / 2.0 * mm))
        if self.a_c + self.l_P / 2.0 > self.l_K + TOLERANZ:
            saetze.append(T("Die Lagerplatte steht vorn über die Konsole vor: l_K muss mindestens {ab:.0f} mm sein.",
                            ab=(self.a_c + self.l_P / 2.0) * mm))
        if self.b_P > self.b + TOLERANZ:
            saetze.append(T("Die Konsole ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.",
                            ab=self.b_P * mm))
        if self.d <= self.h / 2.0:
            saetze.append(T("Das Zugband liegt zu tief: die Konsole muss höher sein, oder die Überdeckung kleiner."))
        if band.licht(self.b) <= TOLERANZ:
            saetze.append(T("Die Stäbe des Zugbands haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm "
                            "sein.", ab=(2.0 * band.c + band.n * band.D) * mm))
        if band.l_innen > self.h_S + TOLERANZ:
            saetze.append(T("Die Stäbe stehen hinten aus der Stütze: l_S darf höchstens {bis:.0f} mm sein.",
                            bis=self.h_S * mm))
        return saetze

    def hinweise(self) -> List[str]:
        saetze, band = [], self.zugband
        ab = max(LICHT_AB, band.D)
        if band.licht(self.b) < ab - TOLERANZ:
            saetze.append(T("Die Stäbe des Zugbands liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen "
                            "mindestens {ab:.0f} mm sein ({stelle}).", ist=band.licht(self.b) * 1e3, ab=ab * 1e3,
                            stelle=normstelle(REFERENZ_ABSTAND)))
        if self.h_v < self.h / 2.0 - TOLERANZ:
            saetze.append(T("Vorn ist die Konsole weniger als halb so hoch wie an der Stütze: die Strebe könnte unter "
                            "der Lagerplatte unten austreten."))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Die Stütze: ihr Moment aus der Last neben ihrer Achse, die Umlenkung des Zugbands in ihr und "
                  "ihre Bügel."),
                T("Die liegenden Bügel, welche die Strebe zusammenhalten: üblich ist zusammen mindestens ein Viertel "
                  "des Zugbands, über die Höhe unter ihm verteilt."),
                T("Das Abplatzen der Ecke vor der Lagerplatte, und wo die Stäbe abgebogen sind, der Beton in der "
                  "Biegung."),
                T("Die Rissbreite. Wie die Last auf die Lagerplatte kommt, und eine Kraft quer zur Konsole."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Grundriss."""
        return konsole_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return konsole_bild.raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "konsole": {
        "zeilen": [
            [T("Kurz"), T("eine Konsole ist kurz, wo die Last näher an der Stütze steht, als die Konsole hoch ist. "
                          "Sonst ist sie ein Kragarm")],
            [T("Höhe"), T("je höher, desto steiler die Strebe und desto kleiner der Zug oben")],
            [T("Vorn"), T("unten darf sie abgeschrägt sein; vorn bleibt sie mindestens halb so hoch")],
        ],
    },
    "last": {
        "zeilen": [
            [T("Abstand"), T("bis zur Mitte der Lagerplatte. Verdreht sich der Träger darauf, steht die Last "
                             "weiter vorn: dann den grösseren Abstand eingeben")],
            [T("Lagerplatte"), T("wie lang und breit das Lager drückt, etwa ein Elastomer")],
        ],
    },
    "zugband": {
        "zeilen": [
            [T("Stäbe"), T("oben in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe")],
            [T("Ende"), T("mit Haken sind sie auf beiden Seiten abgebogen. Eine liegende Schlaufe biegt auch ab "
                          "und zählt wie ein Haken")],
            [T("In der Stütze"), T("die Länge zählt ab der Konsole. Geht das Zugband auf der anderen Seite weiter, "
                                   "die ganze Dicke der Stütze eingeben")],
            [T("Bügel"), T("darunter braucht es liegende Bügel, zusammen etwa ein Viertel des Zugbands")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte auf der Lagerplatte")],
            ["V", T("die Last, nach unten positiv")],
            ["N", T("die Kraft waagrecht, aus Reibung am Lager, Temperatur und Schwinden. Wo man sie nicht kennt, "
                    "rechnet man oft mit einem Fünftel der Last")],
        ],
    },
}


class Konsole(Verbindung):
    """Eine Konsole an einer Stütze -- ``stoffe`` je Rolle: ``beton`` und ``betonstahl``."""

    WAS = T("Konsole")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("ende",)
    NACHWEISE = NACHWEISE
    MASSE = ("l_K", "h", "b", "a_c", "n", "D")
    KRAEFTE = (
        Kraftspalte(Mathe(r"F_{Ed}\ [\mathrm{kN}]"), lambda w: w.F),
        Kraftspalte(Mathe(r"H_{Ed}\ [\mathrm{kN}]"), lambda w: w.H),
        Kraftspalte(Mathe(r"T_{Ed}\ [\mathrm{kN}]"), lambda w: w.T),
    )

    ende: Stabende

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        f_cd = e.g("f_cd_beton").si
        s = b.bausteine = Stabwerk(f.b, f.h, f.d, f.a_c, f.l_P, f.b_P, f.l_aussen, K_QUER * f_cd, K_SCHIEF * f_cd,
                                   f.zugband)
        b.wirkungen = {k.kennung: gleichgewicht(s, k.V.si, abs(k.N.si)) for k in self.kombinationen}
        b.hinweise = f.hinweise()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        p.text(T("Eine Konsole {l_K:.0f} mm vor der Stütze, {h:.0f} mm hoch und {b:.0f} mm breit. V ist die Last auf "
                 "der Lagerplatte, nach unten positiv; N wirkt waagrecht an der Oberfläche der Konsole.",
                 l_K=f.l_K * 1e3, h=f.h * 1e3, b=f.b * 1e3))
        p.formel(w.laenge("d", "d", f.d), r"@h - @c - \frac{@D}{2}", {"h": e["h"], "c": e["c"], "D": e["D"]},
                 titel=T("Höhe vom Zugband bis unten"), name="Statische Höhe einer Konsole")
        p.annahme(T("Die Last geht in einer schrägen Strebe nach unten in die Stütze, oben hält sie das Zugband."))
        p.annahme(T("N zählt in beiden Richtungen als Zug von der Stütze weg."))
        p.annahme(T("Das Zugband liegt oben und hat mässigen Verbund."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        return [T("In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das Zugband mit "
                  "{A}. Die Bügel sind nicht gezeichnet.", A=zahlformel("A_s", b.bausteine.zugband.A_s, MM2, 0))]
