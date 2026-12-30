"""
opencivil/verbindungen/arten/stahlauflager.py -- ein Stahlträger liegt mit seinem Ende auf Beton.

VERANTWORTUNG:
Ein I-Profil auf einer Lagerplatte, sie auf einem Mörtelbett auf einer Wand,
einem Pfeiler oder einem Unterzug. Welche Fläche drückt, sagt
:mod:`opencivil.verbindungen.auflager`, was sie trägt,
:mod:`~opencivil.verbindungen.mittel.unterlage`, und was der Steg ohne Rippen
einleitet, :mod:`~opencivil.verbindungen.mittel.krafteinleitung`.

DIE KRÄFTE:
V ist die Auflagerkraft, nach unten positiv. N wirkt längs des Trägers.

AM RAND DES BETONS:
k_c gilt für ein Stück Beton, in dem die Platte in der Mitte liegt: längs des
Trägers zählt auf beiden Seiten nur so viel, wie auf der schmaleren da ist.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Der Reibbeiwert μ = 0.20, und dass sich die Kraft auf den vorderen zwei
Dritteln der Platte in den Flansch einleitet. Der Träger endet hier: sein
Flansch hat keine Längsspannung, β₄ = 1.

EINHEITEN:
SI-Basis; die Masse des Profils kommen in mm.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN, MM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.nachweis import oertliche_pressung
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen.arten import stahlauflager_bild
from opencivil.verbindungen.arten.druck import feld_mm
from opencivil.verbindungen.auflager import VORN, Auflager, Auflagerkraefte, mit_flansch
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.fuss import ueberstand
from opencivil.verbindungen.mittel import krafteinleitung, unterlage
from opencivil.verbindungen.mittel.unterlage import TOLERANZ
from opencivil.verbindungen.nachweise_auflager import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


def _platte() -> List[Feld]:
    return [feld_mm("l_p", "l_p", T("Länge der Lagerplatte, längs des Trägers"), T("Länge der Platte"), 10,
                    T("Längs des Trägers")),
            feld_mm("b_p", "b_p", T("Breite der Lagerplatte, quer zum Träger"), T("Breite der Platte"), 10,
                    T("Quer zum Träger")),
            Feld("t", "t", MM, T("Dicke der Lagerplatte", zusammenhang="stahl"), 0,
                 beschriftung=T("Dicke der Platte"), schritt=5,
                 hinweis=T("Je dicker, desto breiter drückt sie neben dem Steg")),
            feld_mm("ue", "ü", T("Wie weit der Träger hinter der Lagerplatte weitergeht"), T("Überstand"), 10,
                    T("Bis zum Ende des Trägers; 0, wo er mit der Platte aufhört"))]


def _beton() -> List[Feld]:
    return [*unterlage.moertelfelder(T("Höchstens 15 % der kleineren Seite der Platte")),
            feld_mm("a_R", "a_R", T("Abstand der Lagerplatte vom vorderen Rand des Betons"), T("Randabstand"), 10,
                    T("Vom vorderen Rand des Betons bis zur Platte")),
            feld_mm("d", "d", T("Tiefe des Betons, längs des Trägers"), T("Tiefe des Betons"), 10,
                    T("Längs des Trägers, etwa die Dicke der Wand")),
            feld_mm("B", "B", T("Breite des Betons, quer zum Träger"), T("Breite des Betons"), 50,
                    T("Quer zum Träger, die Platte in der Mitte")),
            feld_mm("H", "H", T("Höhe des Betons unter der Lagerplatte"), T("Höhe des Betons"), 50),
            Feld("mu", r"\mu", EINHEITSLOS, T("Reibbeiwert zwischen Lagerplatte und Mörtel"), 2, "nach Vorgabe",
                 beschriftung=T("Reibbeiwert"), schritt=0.05,
                 hinweis=T("Für Stahl auf Mörtel nennen SIA 262 und SIA 263 keinen Wert"))]


VORGABEN = (Gruppe(T("Lagerplatte", zusammenhang="stahl"), _platte), Gruppe(T("Mörtel und Beton"), _beton))


@dataclass(frozen=True)
class Form:
    """Die Masse in m -- das Profil in mm, wie die Tabelle es gibt."""

    traeger: Profil
    l_p: float
    b_p: float
    t: float
    ue: float
    t_m: float
    a_R: float
    """Vom vorderen Rand des Betons bis zur Lagerplatte."""

    d: float
    B: float
    H: float
    b_eff: Optional[float] = None
    """Wie breit die Platte drückt -- erst die Rechnung kennt es; dann zeigt es das Bild."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        return cls(SimpleNamespace(**wahlen).traeger,
                   **{k: zahl(k) for k in ("l_p", "b_p", "t", "ue", "t_m", "a_R", "d", "B", "H")})

    def mm(self, mass: str) -> float:
        """Ein Mass des Trägers in m."""
        return self.traeger.masse[mass] * 1e-3

    @property
    def l_eff(self) -> float:
        """Wie lang die Platte drückt, von vorn."""
        return VORN * self.l_p

    @property
    def dahinter(self) -> float:
        """Wie viel Träger hinter der Pressung noch kommt."""
        return self.l_p - self.l_eff + self.ue

    @property
    def d_c(self) -> float:
        """Die Tiefe des Betons, in dessen Mitte die Platte liegt."""
        return self.l_p + 2.0 * min(self.a_R, self.d - self.a_R - self.l_p)

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, saetze = 1e3, []
        if self.a_R + self.l_p > self.d + TOLERANZ:
            saetze.append(T("Die Lagerplatte steht hinten über den Beton vor: d muss mindestens {ab:.0f} mm sein.",
                            ab=(self.a_R + self.l_p) * mm))
        if self.b_p > self.B + TOLERANZ:
            saetze.append(T("Der Beton ist schmaler als die Lagerplatte: B muss mindestens {ab:.0f} mm sein.",
                            ab=self.b_p * mm))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Der Träger selbst: Biegung, Querkraft und Kippen. Am Auflager muss ihn etwas gegen "
                  "Verdrehen halten."),
                T("Wie der Träger an der Lagerplatte hält, etwa mit zwei Nähten. Auch eine Kraft längs muss "
                  "dort durch."),
                T("Der Beton selbst: die Last neben der Mitte der Wand, die Bewehrung gegen den Querzug und das "
                  "Abplatzen der Kante vor der Platte."),
                T("Eine Kraft quer zum Träger."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Grundriss."""
        return stahlauflager_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return stahlauflager_bild.raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "bauteile": {
        "zeilen": [
            [T("Träger"), T("ein I-Profil, ohne Rippen über dem Auflager")],
            [T("Steg"), T("er leitet die Auflagerkraft ein. Reicht er nicht, hilft eine längere Platte oder "
                          "ein Träger mit dickerem Steg")],
        ],
    },
    "platte": {
        "zeilen": [
            [T("Dicke"), T("neben dem Steg biegen sich Flansch und Platte weg: je dicker die Platte, desto "
                           "breiter drückt sie")],
            [T("Länge"), T("der Träger verdreht sich und drückt vorn mehr als hinten. Gerechnet ist mit den "
                           "vorderen zwei Dritteln")],
            [T("Überstand"), T("geht der Träger hinter der Platte weiter, trägt sein Steg mehr: am Ende weicht "
                               "er früher aus")],
        ],
    },
    "beton": {
        "zeilen": [
            [T("Mörtel"), T("er zählt mit 60 % seiner Festigkeit und ist oft schwächer als der "
                            "Beton darunter")],
            [T("Randabstand"), T("liegt die Platte nahe an der Kante, trägt der Beton unter ihr kaum mehr als "
                                 "f_cd, und die Kante kann abplatzen")],
            [T("Am Rand"), T("liegt die Platte quer zum Träger nicht in der Mitte, zählt für B der doppelte "
                             "Abstand von ihrer Achse zum näheren Rand")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Auflager")],
            ["V", T("die Auflagerkraft, nach unten positiv. Hebt der Träger ab, braucht es Anker im Beton")],
            ["N", T("die Kraft längs des Trägers. Sie hält nur die Reibung, mit der Auflagerkraft derselben "
                    "Kombination")],
        ],
    },
}


class Stahlauflager(Verbindung):
    """Ein Träger auf Beton -- ``stoffe`` je Rolle: ``traeger``, ``blech`` und ``beton``."""

    WAS = T("Träger auf Beton")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("traeger",)
    NACHWEISE = NACHWEISE
    MASSE = ("l_p", "b_p", "t", "t_m", "a_R", "mu")
    KRAEFTE = (
        Kraftspalte(Mathe(r"A_{Ed}\ [\mathrm{kN}]"), lambda w: w.A),
        Kraftspalte(Mathe(r"H_{Ed}\ [\mathrm{kN}]"), lambda w: w.H),
    )

    traeger: Profil

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu der Elastizitätsmodul des Trägers: sein Steg kann ausweichen."""
        return [*super().bezuege(), Eingabebezug("E_a_traeger", self.stoffe["traeger"].id_von("E_a"))]

    @staticmethod
    def pressung(f: Form) -> oertliche_pressung.Teilflaeche:
        return oertliche_pressung.rechteck(c_x=f.l_p, c_y=f.b_p, B_x=f.d_c, B_y=f.B, h=f.H)

    @staticmethod
    def _ueberstaende(f: Form, e: Eingaben, unten: float) -> Sequence[float]:
        """Wie weit neben dem Steg Flansch und Platte drücken, und neben dem Flansch die Platte allein."""
        f_P = e.g("f_yd_blech").si
        return mit_flansch(f.mm("t_f"), e.g("f_yd_traeger").si, f.t, f_P, unten), ueberstand(f.t, f_P, unten)

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        unten = unterlage.tragfaehig(e, self.pressung(f).k_c)
        c_w, c_p = self._ueberstaende(f, e, unten)
        t_w, t_f = f.mm("t_w"), f.mm("t_f")
        f = b.form = replace(f, b_eff=min(f.b_p, t_w + 2.0 * c_w, f.mm("b") + 2.0 * c_p))
        b.bausteine = Auflager(
            f.l_eff, f.b_eff, unten,
            krafteinleitung.breite(f.l_eff, t_f, f.dahinter) * t_w * e.g("f_yd_traeger").si,
            krafteinleitung.ausweichen(s_s=f.l_eff, t_w=t_w, t_f=t_f, h=f.mm("h"), b=f.mm("b"),
                                       f_y=e.g("f_y_traeger").si, E=e.g("E_a_traeger").si,
                                       gamma_M1=e.g("gamma_M1_traeger").si, eta=0.0,
                                       vom_ende=f.l_eff + f.ue))
        b.wirkungen = {k.kennung: Auflagerkraefte(k.V.si, abs(k.N.si)) for k in self.kombinationen}
        b.hinweise = unterlage.fugenhinweis(f.t_m, min(f.l_p, f.b_p))

    # -- Die Herleitung -----------------------------------------------------

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        a: Auflager = b.bausteine
        p.text(T("{traeger} auf einer Lagerplatte {l_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} mm Mörtel. "
                 "V ist die Auflagerkraft, nach unten positiv; N wirkt längs des Trägers.",
                 traeger=f.traeger.name, l_p=f.l_p * 1e3, b_p=f.b_p * 1e3, t=f.t * 1e3, t_m=f.t_m * 1e3))
        d_c = w.laenge("d_c", "d_c", f.d_c, stellen=0)
        p.formel(d_c, r"@l + 2 \cdot \min\left[@a;\ @d - @a - @l\right]",
                 {"l": e["l_p"], "a": e["a_R"], "d": e["d"]},
                 titel=T("Tiefe des Betons, in dessen Mitte die Platte liegt"), referenz="nach Vorgabe",
                 name="Tiefe des Betons um eine Lagerplatte")
        unterlage.tragfaehig_schreiben(
            p, w, e, a.f, self.pressung(f), f.d_c, T("Fläche der Lagerplatte"), laenge=d_c,
            querzug=T("Die Querzugkräfte unter der Lagerplatte nehmen Querdruck oder Bewehrung auf, wie "
                      "4.2.1.11 es verlangt."))
        self._flaeche_schreiben(f, a, e, p, w)
        self._steg_schreiben(f, a, e, p, w)

    def _flaeche_schreiben(self, f: Form, a: Auflager, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        unten = w.spannung("f_Rd", "f_{Rd}", a.f, stellen=2)
        zahlen = {"t": e["t"], "y": e["f_yd_blech"], "f": unten}
        c_w, c_p = (w.laenge(n, n, c) for n, c in zip(("c_w", "c_p"), self._ueberstaende(f, e, a.f)))
        p.formel(c_w, r"\sqrt{\frac{\left(@T\right)^{2} \cdot @Y + \left(@t\right)^{2} \cdot @y}{3 \cdot @f}}",
                 {**zahlen, "T": w.laenge("t_f", "t_f", f.mm("t_f")), "Y": e["f_yd_traeger"]},
                 titel=T("So weit neben dem Steg drücken Flansch und Platte zusammen, elastisch"),
                 referenz="nach Vorgabe", name="Wirksamer Überstand von Flansch und Lagerplatte")
        p.formel(c_p, r"@t \cdot \sqrt{\frac{@y}{3 \cdot @f}}", zahlen,
                 titel=T("So weit neben dem Flansch drückt die Platte allein, elastisch"),
                 referenz="nach Vorgabe", name="Wirksamer Überstand eines Blechs")
        p.formel(w.laenge("b_eff", "b_{eff}", a.b_eff),
                 r"\min\left[@p;\ @s + 2 \cdot @w;\ @b + 2 \cdot @c\right]",
                 {"p": e["b_p"], "s": w.laenge("t_w", "t_w", f.mm("t_w")), "w": c_w,
                  "b": w.laenge("b", "b", f.mm("b")), "c": c_p},
                 titel=T("Breite, auf der die Platte drückt"), referenz="nach Vorgabe",
                 name="Wirksame Breite einer Lagerplatte")
        p.formel(w.laenge("l_eff", "l_{eff}", a.l_eff), r"\frac{2}{3} \cdot @l", {"l": e["l_p"]},
                 titel=T("Länge, auf der sie drückt: der Träger verdreht sich und drückt vorn mehr"),
                 referenz="nach Vorgabe", name="Wirksame Länge einer Lagerplatte")

    @staticmethod
    def _steg_schreiben(f: Form, a: Auflager, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        l_eff = w.laenge("l_eff", "l_{eff}", a.l_eff)
        masse = {k: w.laenge(k, k, f.mm(k)) for k in ("t_w", "t_f", "h", "b")}
        b_w = w.laenge("b_w", "b_w", krafteinleitung.breite(a.l_eff, f.mm("t_f"), f.dahinter))
        p.formel(b_w, r"@s + 5 \cdot @t + \min\left[5 \cdot @t;\ @l - @s + @u\right]",
                 {"s": l_eff, "t": masse["t_f"], "l": e["l_p"], "u": e["ue"]},
                 titel=T("Breite, auf der der Steg mitträgt, bis zum Ende des Trägers"),
                 referenz=krafteinleitung.REFERENZ_BREITE, name="Mittragende Breite des Stegs an einem Auflager")
        p.formel(w.kraft("F_w", "F_{w,Rd}", a.F_w), r"@b \cdot @t \cdot @f",
                 {"b": b_w, "t": masse["t_w"], "f": e["f_yd_traeger"]}, titel=T("Der Steg, bis er fliesst"),
                 referenz=krafteinleitung.REFERENZ_FESTIGKEIT, name="Krafteinleitung ohne Rippen")
        krafteinleitung.ausweichen_schreiben(
            p, w, a.druck, F=w.kraft("F_D", "F_{D,Rd}", a.druck.F), ende=("k_E", "k_E"), s_s=l_eff,
            f_y=e["f_y_traeger"], E=e["E_a_traeger"], gamma_M1=e["gamma_M1_traeger"],
            titel=T("Der Steg, bis er ausweicht"),
            titel_ende=T("Am Ende des Trägers gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe"), **masse)
        p.annahme(T("Der Träger endet hier: sein Flansch hat über dem Auflager keine Längsspannung. Rippen hat "
                    "er keine."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        return [T("Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.",
                  N=zahlformel("R_{P,Rd}", b.bausteine.R_P, KN, 0),
                  F=zahlformel("F_{Rd}", b.bausteine.F_steg, KN, 0))]
