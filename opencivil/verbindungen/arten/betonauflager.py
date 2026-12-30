"""
opencivil/verbindungen/arten/betonauflager.py -- das ausgeklinkte Ende eines Trägers aus Beton.

VERANTWORTUNG:
Der Träger liegt nicht mit seiner ganzen Höhe auf, sondern mit einer Nase oben am
Ende. In ihr trägt eine schräge Strebe die Auflagerkraft nach oben, ein Zugband
unten in der Nase hält sie; gleich hinter der Ausklinkung hängen Bügel die Kraft
auf, und unten im Träger ziehen seine Stäbe. Gerechnet wird mit einem Stabwerk
(:class:`~opencivil.verbindungen.stabwerk.Ausklinkung`), die Nachweise stehen in
:mod:`~opencivil.verbindungen.nachweise_ausklinkung`.

DIE KRÄFTE:
V ist die Auflagerkraft, positiv, wenn der Träger aufliegt. N wirkt waagrecht am
Lager und zählt in beiden Richtungen als Zug an der Nase.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Das Stabwerk selbst, siehe dort. Schräge Stäbe in der Ecke der Ausklinkung zählen
nicht mit.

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
from opencivil.verbindungen.arten import betonauflager_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, feld_mm
from opencivil.verbindungen.arten.konsole import LICHT_AB, REFERENZ_ABSTAND
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.nachweise_ausklinkung import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stabwerk import K_QUER, K_SCHIEF, Aufhaengung, Ausklinkung, Zugband, gleichgewicht
from opencivil.verbindungen.zeichnung import Sicht


def _traeger() -> List[Feld]:
    return [feld_mm("h_T", "h_T", T("Höhe des Trägers hinter der Ausklinkung"), T("Höhe des Trägers"), 10),
            feld_mm("b", "b", T("Breite des Trägers und der Nase"), T("Breite"), 10),
            feld_mm("h", "h", T("Höhe der Nase"), T("Höhe der Nase"), 10, T("Was über der Ausklinkung bleibt")),
            feld_mm("l_K", "l_N", T("Länge der Nase"), T("Länge der Nase"), 10,
                    T("Von der Ausklinkung bis zum Ende des Trägers"))]


def _lager() -> List[Feld]:
    return [feld_mm("a_c", "a_c", T("Abstand des Lagers von der Ausklinkung"), T("Abstand des Lagers"), 10,
                    T("Von der Ausklinkung bis zur Mitte der Lagerplatte")),
            feld_mm("l_P", "l_P", T("Länge der Lagerplatte, längs des Trägers"), T("Länge der Platte"), 10,
                    T("Längs des Trägers")),
            feld_mm("b_P", "b_P", T("Breite der Lagerplatte, quer zum Träger"), T("Breite der Platte"), 10,
                    T("Quer zum Träger"))]


def _nase() -> List[Feld]:
    return [Feld("n", "n", EINHEITSLOS, T("Stäbe des Zugbands"), 0, beschriftung=T("Anzahl Stäbe"), schritt=1,
                 hinweis=T("In einer Lage; eine liegende Schlaufe zählt als zwei")),
            feld_mm("D", r"\varnothing", T("Durchmesser der Stäbe des Zugbands"), T("Durchmesser"), 2),
            feld_mm("c", "c", T("Überdeckung aller Stäbe"), T("Überdeckung"), 5,
                    T("Unten, zur Seite und an den Enden, auch bei den Stäben unten im Träger")),
            feld_mm("l_S", "l_S", T("Länge der Stäbe im Träger, ab der Ausklinkung"), T("Länge im Träger"), 10,
                    T("Ab der Ausklinkung, unter den Bügeln durch"))]


def _aufhaengung() -> List[Feld]:
    return [Feld("n_h", "n_h", EINHEITSLOS, T("Bügel der Aufhängung"), 0, beschriftung=T("Anzahl Bügel"), schritt=1,
                 hinweis=T("Jeder mit zwei Schenkeln, um die Stäbe oben und unten")),
            feld_mm("D_h", r"\varnothing_h", T("Durchmesser der Bügel"), T("Durchmesser"), 2),
            feld_mm("e_1", "e_1", T("Abstand des ersten Bügels von der Ausklinkung"), T("Erster Bügel"), 5,
                    T("Bis zu seiner Achse; so nahe wie möglich")),
            feld_mm("s_h", "s_h", T("Abstand der Bügel unter sich"), T("Abstand der Bügel"), 5, T("Achse zu Achse"))]


def _unten() -> List[Feld]:
    return [Feld("n_u", "n_u", EINHEITSLOS, T("Stäbe unten im Träger, bis zur Stirne"), 0,
                 beschriftung=T("Anzahl Stäbe"), schritt=1, hinweis=T("Nur die, welche bis zur Ausklinkung reichen")),
            feld_mm("D_u", r"\varnothing_u", T("Durchmesser der Stäbe unten im Träger"), T("Durchmesser"), 2)]


VORGABEN = (Gruppe(T("Träger und Nase"), _traeger), Gruppe(T("Lager und Lagerplatte"), _lager),
            Gruppe(T("Zugband der Nase"), _nase), Gruppe(T("Aufhängung"), _aufhaengung),
            Gruppe(T("Stäbe unten"), _unten))


@dataclass(frozen=True)
class Form:
    """Die Masse in m; ``h`` und ``l_K`` sind die der Nase, wie an einer Konsole."""

    h_T: float
    b: float
    h: float
    l_K: float
    a_c: float
    l_P: float
    b_P: float
    zugband: Zugband
    aufhaengung: Aufhaengung
    unten: Zugband

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        wahl, c = SimpleNamespace(**wahlen), zahl("c")
        return cls(**{k: zahl(k) for k in ("h_T", "b", "h", "l_K", "a_c", "l_P", "b_P")},
                   zugband=Zugband(round(zahl("n")), zahl("D"), c, zahl("l_S"), wahl.ende, Stabende.GERADE),
                   aufhaengung=Aufhaengung(round(zahl("n_h")), zahl("D_h"), zahl("e_1"), zahl("s_h")),
                   unten=Zugband(round(zahl("n_u")), zahl("D_u"), c, 0.0, wahl.ende_unten, wahl.ende_unten))

    @property
    def d(self) -> float:
        """Von der Achse des Zugbands bis zur Oberfläche."""
        return self.h - self.zugband.c - self.zugband.D / 2.0

    def stabwerk(self, f_cd: float) -> Ausklinkung:
        return Ausklinkung(self.b, self.h, self.d, self.a_c, self.l_P, self.b_P,
                           self.l_K - self.a_c + self.l_P / 2.0 - self.zugband.c, K_QUER * f_cd, K_SCHIEF * f_cd,
                           self.zugband, self.aufhaengung, self.unten)

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, saetze, band, buegel = 1e3, [], self.zugband, self.aufhaengung
        if self.h > self.h_T - TOLERANZ:
            saetze.append(T("Die Nase ist so hoch wie der Träger: h muss unter {bis:.0f} mm sein.", bis=self.h_T * mm))
        if self.a_c < self.l_P / 2.0 - TOLERANZ:
            saetze.append(T("Die Lagerplatte reicht in die Ausklinkung: a_c muss mindestens {ab:.0f} mm sein.",
                            ab=self.l_P / 2.0 * mm))
        if self.a_c + self.l_P / 2.0 > self.l_K + TOLERANZ:
            saetze.append(T("Die Lagerplatte steht über das Ende der Nase vor: l_N muss mindestens {ab:.0f} mm sein.",
                            ab=(self.a_c + self.l_P / 2.0) * mm))
        if self.b_P > self.b + TOLERANZ:
            saetze.append(T("Der Träger ist schmaler als die Lagerplatte: b muss mindestens {ab:.0f} mm sein.",
                            ab=self.b_P * mm))
        if self.d <= self.h / 2.0:
            saetze.append(T("Das Zugband liegt zu hoch: die Nase muss höher sein, oder die Überdeckung kleiner."))
        for staebe in (band, self.unten):
            if staebe.licht(self.b) <= TOLERANZ:
                saetze.append(T("{n} Stäbe ⌀{D:.0f} haben nebeneinander keinen Platz: b muss mehr als {ab:.0f} mm "
                                "sein.", n=staebe.n, D=staebe.D * mm,
                                ab=(2.0 * staebe.c + staebe.n * staebe.D) * mm))
        if buegel.erster < band.c + buegel.D / 2.0 - TOLERANZ:
            saetze.append(T("Der erste Bügel hat zu wenig Überdeckung: e_1 muss mindestens {ab:.0f} mm sein.",
                            ab=(band.c + buegel.D / 2.0) * mm))
        if buegel.s < buegel.D + TOLERANZ:
            saetze.append(T("Die Bügel haben hintereinander keinen Platz: s_h muss mehr als {ab:.0f} mm sein.",
                            ab=buegel.D * mm))
        if band.l_innen <= 2.0 * buegel.e_h + TOLERANZ:
            saetze.append(T("Das Zugband endet in der Aufhängung: l_S muss mehr als {ab:.0f} mm sein.",
                            ab=2.0 * buegel.e_h * mm))
        return saetze

    def hinweise(self) -> List[str]:
        return [T("{n} Stäbe ⌀{D:.0f} liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen mindestens "
                  "{ab:.0f} mm sein ({stelle}).", n=n, D=D * 1e3, ist=licht * 1e3, ab=max(LICHT_AB, D) * 1e3,
                  stelle=normstelle(REFERENZ_ABSTAND))
                for n, D, licht in ((self.zugband.n, self.zugband.D, self.zugband.licht(self.b)),
                                    (self.unten.n, self.unten.D, self.unten.licht(self.b)))
                if licht < max(LICHT_AB, D) - TOLERANZ]

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Der Träger hinter der Aufhängung: Biegung und Querkraft, und ob seine Bügel eine Strebe unter "
                  "45° erlauben."),
                T("Wie die Bügel oben und unten verankert sind: sie umfassen dort Stäbe."),
                T("Die liegenden Bügel in der Nase, welche die Strebe zusammenhalten: üblich ist zusammen mindestens "
                  "ein Viertel des Zugbands."),
                T("Die Rissbreite in der Ecke der Ausklinkung. Schräge Stäbe dort helfen, zählen hier aber nicht."),
                T("Das Abplatzen der Ecke hinter der Lagerplatte, das Lager selbst und eine Kraft quer zum Träger."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return betonauflager_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return betonauflager_bild.raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "traeger": {
        "zeilen": [
            [T("Nase"), T("was am Ende über der Ausklinkung vom Träger bleibt. Je höher sie ist, desto kleiner der "
                          "Zug in ihr")],
            [T("Länge"), T("hinter dem Lager müssen die Stäbe noch Platz haben, um ihre Kraft abzugeben")],
        ],
    },
    "lager": {
        "zeilen": [
            [T("Abstand"), T("so klein wie möglich: er dreht an der Nase. Verschiebt sich das Lager oder verdreht "
                             "sich der Träger, den grösseren Abstand eingeben")],
            [T("Lagerplatte"), T("wie lang und breit das Lager drückt, etwa ein Elastomer")],
        ],
    },
    "nase": {
        "zeilen": [
            [T("Stäbe"), T("unten in der Nase, in einer Lage. Eine liegende Schlaufe zählt als zwei Stäbe")],
            [T("Im Träger"), T("sie gehen gerade weiter und müssen hinter den Bügeln noch lang genug sein")],
            [T("Bügel"), T("in der Nase braucht es dazu liegende Bügel, zusammen etwa ein Viertel des Zugbands")],
        ],
    },
    "aufhaengung": {
        "zeilen": [
            [T("Wozu"), T("gleich hinter der Ausklinkung tragen sie die ganze Auflagerkraft vom unteren Rand des "
                          "Trägers nach oben")],
            [T("Lage"), T("dicht an der Ausklinkung und dicht beieinander: liegt ihre Mitte weiter hinten, wächst "
                          "der Zug in der Nase")],
            [T("Dazu"), T("die Bügel für die Querkraft des Trägers sind andere; sie beginnen dahinter")],
        ],
    },
    "unten": {
        "zeilen": [
            [T("Welche"), T("die Stäbe unten im Träger, die bis zur Ausklinkung reichen")],
            [T("Ende"), T("bis zur Stirne ist wenig Platz: meist brauchen sie Haken oder liegende Schlaufen")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Lager")],
            ["V", T("die Auflagerkraft, positiv, wenn der Träger aufliegt")],
            ["N", T("die Kraft waagrecht, aus Reibung am Lager, Temperatur und Schwinden. Wo man sie nicht kennt, "
                    "rechnet man oft mit einem Fünftel der Last")],
        ],
    },
}


class Betonauflager(Verbindung):
    """Ein ausgeklinktes Trägerende -- ``stoffe`` je Rolle: ``beton`` und ``betonstahl``."""

    WAS = T("Ausgeklinktes Auflager")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("ende", "ende_unten")
    NACHWEISE = NACHWEISE
    MASSE = ("h_T", "h", "b", "a_c", "n", "D", "n_h", "D_h")
    KRAEFTE = (
        Kraftspalte(Mathe(r"F_{Ed}\ [\mathrm{kN}]"), lambda w: w.F),
        Kraftspalte(Mathe(r"H_{Ed}\ [\mathrm{kN}]"), lambda w: w.H),
        Kraftspalte(Mathe(r"T_{Ed}\ [\mathrm{kN}]"), lambda w: w.T),
    )

    ende: Stabende
    ende_unten: Stabende

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        s = b.bausteine = f.stabwerk(e.g("f_cd_beton").si)
        b.wirkungen = {k.kennung: gleichgewicht(s, k.V.si, abs(k.N.si)) for k in self.kombinationen}
        b.hinweise = f.hinweise()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        p.text(T("Ein Träger von {h_T:.0f} mm Höhe liegt mit einer Nase auf, {h:.0f} mm hoch und {l:.0f} mm "
                 "lang. V ist die Auflagerkraft, positiv, wenn er aufliegt; N wirkt waagrecht am Lager.",
                 h_T=f.h_T * 1e3, h=f.h * 1e3, l=f.l_K * 1e3))
        p.formel(w.laenge("d", "d", f.d), r"@h - @c - \frac{@D}{2}", {"h": e["h"], "c": e["c"], "D": e["D"]},
                 titel=T("Höhe vom Zugband bis zur Oberfläche"), name="Statische Höhe einer Konsole")
        p.formel(w.laenge("e_h", "e_h", f.aufhaengung.e_h), r"@e + \frac{\left(@n - 1\right) \cdot @s}{2}",
                 {"e": e["e_1"], "n": e["n_h"], "s": e["s_h"]},
                 titel=T("Von der Ausklinkung bis zur Mitte der Aufhängung"), name="Mitte einer Aufhängung")
        p.annahme(T("Die Auflagerkraft geht in einer schrägen Strebe nach oben zur Aufhängung, unten in der Nase "
                    "hält sie das Zugband."))
        p.annahme(T("Die Bügel der Aufhängung tragen die ganze Auflagerkraft; hinter ihnen steht die Strebe im "
                    "Träger unter 45°."))
        p.annahme(T("N zählt in beiden Richtungen als Zug an der Nase."))
        p.annahme(T("Das Zugband hat mässigen Verbund, die Stäbe unten im Träger guten."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        s = b.bausteine
        return [T("In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese haben "
                  "zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet.",
                  A=zahlformel("A_{s,h}", s.aufhaengung.A_s, MM2, 0), B=zahlformel("A_s", s.zugband.A_s, MM2, 0))]
