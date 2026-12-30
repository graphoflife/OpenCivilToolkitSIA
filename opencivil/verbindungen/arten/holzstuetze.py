"""
opencivil/verbindungen/arten/holzstuetze.py -- eine Stütze aus Holz auf Beton.

VERANTWORTUNG:
Die Stirn der Stütze steht auf einer Stahlplatte, die Platte auf einem
Mörtelbett auf dem Beton. Die Platte verteilt den Druck neben die Stütze, so
weit sie elastisch bleibt (:func:`~opencivil.verbindungen.fuss.ueberstand`).
Was sie mit der Schwelle auf Beton teilt, steht in :mod:`.holz_beton`.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Dict, List, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KN, MM
from opencivil.core.latex import zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.nachweis import oertliche_pressung
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import holz_beton_bild
from opencivil.verbindungen.arten.druck import Fugenform, Wahlen, Zahl, feld_mm
from opencivil.verbindungen.arten.holz_beton import Holzfussverbindung, haltfelder
from opencivil.verbindungen.bauteil import Verbindungsbefund
from opencivil.verbindungen.fuss import ueberstand
from opencivil.verbindungen.holzfuss import Halt, Holzfuss
from opencivil.verbindungen.mittel import unterlage
from opencivil.verbindungen.mittel.unterlage import TOLERANZ
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


def _stuetze() -> List[Feld]:
    return [feld_mm("b", "b", T("Breite der Stütze"), T("Breite")),
            feld_mm("h", "h", T("Tiefe der Stütze"), T("Tiefe"))]


def _platte() -> List[Feld]:
    return [feld_mm("b_p", "b_p", T("Breite der Fussplatte, längs b"), T("Breite der Platte"), 10,
                    T("In der Richtung von b")),
            feld_mm("h_p", "h_p", T("Länge der Fussplatte, längs h"), T("Länge der Platte"), 10,
                    T("In der Richtung von h")),
            Feld("t", "t", MM, T("Dicke der Fussplatte", zusammenhang="stahl"), 0,
                 beschriftung=T("Dicke der Platte"), schritt=5,
                 hinweis=T("Je dicker, desto weiter drückt sie neben der Stütze"))]


def _beton() -> List[Feld]:
    return [*unterlage.moertelfelder(T("Höchstens 15 % der kleineren Seite der Platte")),
            feld_mm("B", "B", T("Breite des Betons unter der Stütze, längs b"), T("Breite des Betons"), 50,
                    T("In der Richtung von b, die Stütze in der Mitte")),
            feld_mm("L", "L", T("Länge des Betons unter der Stütze, längs h"), T("Länge des Betons"), 50,
                    T("In der Richtung von h, die Stütze in der Mitte")),
            feld_mm("H", "H", T("Höhe des Betons unter der Stütze"), T("Höhe des Betons"), 50)]


def _halt(halt: Halt) -> List[Feld]:
    return haltfelder(halt, T("Widerstand des Stützenschuhs gegen die Querkraft"),
                      T("Widerstand des Stützenschuhs gegen Zug"))


VORGABEN = (Gruppe(T("Stütze"), _stuetze), Gruppe(T("Fussplatte", zusammenhang="stahl"), _platte),
            Gruppe(T("Mörtel und Beton"), _beton),
            Gruppe(T("Querkraft und Abheben"), _halt, nach=("halt",)))


@dataclass(frozen=True)
class Form(Fugenform):
    """Die Masse in m, die Stütze in der Mitte von Platte und Beton."""

    b: float
    h: float
    b_p: float
    h_p: float
    t: float
    t_m: float
    B: float
    L: float
    H: float
    c: Optional[float] = None
    """Der wirksame Überstand der Platte -- erst die Rechnung kennt ihn; dann zeigt ihn das Bild."""

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        return cls(**{k: zahl(k) for k in ("b", "h", "b_p", "h_p", "t", "t_m", "B", "L", "H")})

    @property
    def fugenbreite(self) -> float:
        return min(self.b_p, self.h_p)

    @property
    def wirksam(self) -> tuple:
        """Wie breit und wie lang die Platte drückt."""
        return min(self.b + 2.0 * self.c, self.b_p), min(self.h + 2.0 * self.c, self.h_p)

    def zu_klein(self) -> Dict[str, float]:
        return {kurz: ab for kurz, ist, ab in (("b_p", self.b_p, self.b), ("h_p", self.h_p, self.h))
                if ist < ab - TOLERANZ}

    def pruefen(self) -> List[str]:
        saetze = [T("Die Stütze steht über die Fussplatte vor: {zeichen} muss mindestens {ab:.0f} mm sein.",
                    zeichen=kurz, ab=math.ceil(ab * 1e3 - 1e-6)) for kurz, ab in self.zu_klein().items()]
        for kurz, beton, platte in (("B", self.B, self.b_p), ("L", self.L, self.h_p)):
            if beton < platte - TOLERANZ:
                saetze.append(T("Der Beton ist schmaler als die Fussplatte: {zeichen} muss "
                                "mindestens {ab:.0f} mm sein.", zeichen=kurz, ab=platte * 1e3))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Die Stütze selbst, auch ihr Knicken."),
                T("Wie die Stütze am Stützenschuh hängt: das steckt im Widerstand aus dem Datenblatt. Ein "
                  "Blech im Holz mit Stabdübeln rechnet die Art «Schlitzblech»."),
                T("Ein Stützenschuh, der die Platte vom Beton abhebt: sein Rohr oder Stab unter Druck."),
                T("Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug "
                  "unter der Platte."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        return holz_beton_bild.stuetze(self)

    def raumbild(self) -> Raumbild:
        return holz_beton_bild.stuetze_im_raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "stuetze": {"zeilen": [hilfe.FEUCHTE_AM_FUSS]},
    "platte": {
        "zeilen": [
            [T("Wozu"), T("die Stirn des Holzes trägt mehr als der Mörtel: die Platte verteilt den Druck")],
            [T("Dicke"), T("je dicker, desto weiter drückt sie neben der Stütze. Eine dünne biegt sich, und "
                           "nur die Mitte trägt")],
        ],
    },
    "beton": hilfe.FUSS_BETON,
    "halt": {"zeilen": [*hilfe.HOLZFUSS_HALT,
                        [T("Zusammen"), T("Querkraft und Zug zählen am selben Produkt zusammen. Manches "
                                          "Datenblatt lässt mehr zu")]]},
    "kombinationen": hilfe.KOMBINATIONEN_AUF_BETON,
}


class Holzstuetze(Holzfussverbindung):
    """Eine Stütze (``holz``) auf einer Platte (``blech``) auf ``beton``."""

    WAS = T("Holzstütze auf Beton")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("halt",)
    MASSE = ("b", "h", "b_p", "h_p", "t", "t_m", "mu", "V_R", "Z_R")

    @staticmethod
    def pressung(f: Form) -> oertliche_pressung.Teilflaeche:
        return oertliche_pressung.rechteck(c_x=f.h_p, c_y=f.b_p, B_x=f.L, B_y=f.B, h=f.H)

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f = b.form
        b.form = replace(f, c=ueberstand(f.t, e.g("f_yd_blech").si,
                                         unterlage.tragfaehig(e, self.pressung(f).k_c)))
        super().fuellen(b, e)

    def fuss(self, f: Form, e: Eingaben) -> Holzfuss:
        breit, lang = f.wirksam
        produkt = self.halt is Halt.PRODUKT
        return Holzfuss(f.b * f.h, e.g("f_c_0_d_holz").si, True, breit * lang,
                        unterlage.tragfaehig(e, self.pressung(f).k_c), self.halt,
                        *((e.g("V_R").si, e.g("Z_R").si) if produkt else ()))

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        fuss: Holzfuss = b.bausteine
        p.text(T("Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Fussplatte {b_p:.0f} × {h_p:.0f} × "
                 "{t:.0f} mm, auf {t_m:.0f} mm Mörtel. N und V gelten an der Unterkante der Platte, N in "
                 "der Achse der Stütze.", b=f.b * 1e3, h=f.h * 1e3, holz=self.stoffe["holz"].name,
                 b_p=f.b_p * 1e3, h_p=f.h_p * 1e3, t=f.t * 1e3, t_m=f.t_m * 1e3))
        p.formel(w.flaeche("A_H", "A_H", fuss.A_H), r"@b \cdot @h", {"b": e["b"], "h": e["h"]},
                 titel=T("Stirn der Stütze"), name="Fläche einer Stirn")
        unterlage.tragfaehig_schreiben(p, w, e, fuss.f_B, self.pressung(f), f.L, T("Fläche der Fussplatte"))
        c = unterlage.ueberstand_schreiben(p, w, e, f.c, fuss.f_B,
                                           T("So weit neben der Stütze drückt die Platte, elastisch"))
        p.formel(w.flaeche("A_eff", "A_{eff}", fuss.A_B),
                 r"\min\left[@b + 2 \cdot @c;\ @p\right] \cdot \min\left[@h + 2 \cdot @c;\ @l\right]",
                 {"b": e["b"], "h": e["h"], "c": c, "p": e["b_p"], "l": e["h_p"]},
                 titel=T("Fläche, die unter der Platte drückt"), referenz="nach Vorgabe",
                 name="Wirksame Fläche unter einer Holzstütze")
        p.annahme(T("Die Stirn der Stütze ist eben gesägt und liegt ganz auf."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        saetze = [T("Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} "
                    "weit. Sie trägt {N}.", c=zahlformel("c", b.form.c, MM, 0),
                    N=zahlformel("R_{B,d}", b.bausteine.R_B, KN, 0))]
        if b.bausteine.halt is Halt.PRODUKT:
            saetze.append(T("Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt."))
        return saetze
