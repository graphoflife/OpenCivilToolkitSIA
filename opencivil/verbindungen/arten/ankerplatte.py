"""
opencivil/verbindungen/arten/ankerplatte.py -- ein Blech an einer Ankerplatte im Beton.

VERANTWORTUNG:
Eine Stahlplatte, bündig in eine Wand, eine Stütze oder eine Deckenstirn
einbetoniert und mit Kopfbolzen gehalten; daran ist ein stehendes Blech
geschweisst, an dem ein Träger oder eine Strebe hängt. Wie sich die Kräfte
verteilen, sagt :mod:`opencivil.verbindungen.ankerplatte`, was Bolzen und Beton
tragen, :mod:`~opencivil.verbindungen.mittel.kopfbolzen`.

DIE KRÄFTE:
V wirkt längs der Platte, nach unten positiv, im Abstand e vor ihr, etwa in den
Schrauben am Blech. N wirkt auf der Höhe ihrer Mitte, Zug positiv.

DIE KOPFBOLZEN:
Ihre Masse und Festigkeiten gibt man ein, wie sie im Datenblatt stehen; Vorgabe für
f_u und f_y sind die Mindestwerte aus SIA 263:2013, Tabelle 3. Der Schaft ist 16 bis
25 mm dick und mindestens viermal so lang: nur dafür nennt SIA 264 einen Widerstand.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Der Achsabstand der Bolzen ab 5 · d längs V und 4 · d quer dazu steht in SIA 264,
7.1.2; was sonst gilt, sagen die genannten Module.

EINHEITEN:
SI-Basis; die Vorgaben in mm.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Sequence

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM, N_PRO_MM2
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen.ankerplatte import Ankerplatte as Bauteile, gleichgewicht
from opencivil.verbindungen.arten import ankerplatte_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, feld_mm
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.bausteine import Blechschnitt, Nahtpaar
from opencivil.verbindungen.fuss import ueberstand
from opencivil.verbindungen.mittel.kopfbolzen import Betonrand, Betonzustand, Bolzen, Bolzenbild
from opencivil.verbindungen.nachweise_ankerplatte import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht
from opencivil.verbund.duebel import LAENGE_IN_D, REFERENZ_F_U, REFERENZ_LAENGE

REFERENZ_ABSTAND = "SIA 264:2014, 7.1.2"

#: Achsabstand der Bolzen längs V und quer dazu, in Durchmessern (7.1.2).
LAENGS, QUER = 5.0, 4.0


def _blech() -> List[Feld]:
    return [feld_mm("h_B", "h_B", T("Höhe des Blechs, längs der Platte"), T("Höhe des Blechs"), 10),
            feld_mm("t_B", "t_B", T("Dicke des Blechs"), T("Blechdicke"), 1),
            feld_mm("e", "e", T("Abstand der Querkraft von der Platte"), T("Abstand der Querkraft"), 5,
                    T("Bis dorthin, wo sie angreift, etwa bis zu den Schrauben")),
            feld_mm("a", "a", T("Dicke der Kehlnaht, auf jeder Seite des Blechs"), T("Kehlnaht"), 1,
                    T("Beidseits des Blechs, über seine ganze Höhe")),
            Feld("f_uE", "f_{uE}", N_PRO_MM2, T("Zugfestigkeit des Schweissguts"), 0, "SIA 263:2013, 6.3.2.2",
                 beschriftung=T("Schweissgut"), schritt=10,
                 hinweis=T("In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl"))]


def _platte() -> List[Feld]:
    return [feld_mm("h_P", "h_P", T("Höhe der Ankerplatte"), T("Höhe der Platte"), 10),
            feld_mm("b_P", "b_P", T("Breite der Ankerplatte"), T("Breite der Platte"), 10),
            feld_mm("t_P", "t_P", T("Dicke der Ankerplatte"), T("Dicke der Platte"), 5)]


def _bolzen() -> List[Feld]:
    return [Feld("n", "n", EINHEITSLOS, T("Kopfbolzen nebeneinander, in jeder der zwei Reihen"), 0,
                 beschriftung=T("Bolzen nebeneinander"), schritt=1, hinweis=T("Oben und unten je eine Reihe")),
            feld_mm("g", "g", T("Abstand der Bolzen nebeneinander"), T("Nebeneinander"), 10, T("Achse zu Achse")),
            feld_mm("p", "p", T("Abstand der zwei Reihen"), T("Übereinander"), 10, T("Achse zu Achse")),
            feld_mm("d_B", "d", T("Durchmesser des Schafts"), T("Schaft ⌀"), 3),
            feld_mm("h_D", "h", T("Länge der Bolzen mit Kopf, nach dem Schweissen"), T("Länge"), 25),
            feld_mm("d_K", "d_K", T("Durchmesser des Kopfs"), T("Kopf ⌀"), 1, T("Aus dem Datenblatt")),
            feld_mm("k_K", "k", T("Höhe des Kopfs"), T("Kopfhöhe"), 1, T("Aus dem Datenblatt")),
            Feld("f_uB", "f_{u,B}", N_PRO_MM2, T("Zugfestigkeit der Bolzen"), 0, REFERENZ_F_U,
                 beschriftung=T("Zugfestigkeit"), schritt=10, hinweis=T("Mindestens 450 N/mm² ist üblich")),
            Feld("f_yB", "f_{y,B}", N_PRO_MM2, T("Streckgrenze der Bolzen"), 0, REFERENZ_F_U,
                 beschriftung=T("Streckgrenze"), schritt=10, hinweis=T("Mindestens 350 N/mm² ist üblich"))]


def _beton() -> List[Feld]:
    return [feld_mm("c_o", "c_o", T("Von den oberen Bolzen zum oberen Rand des Betons"), T("Rand oben"), 50,
                    T("Von der Achse der Bolzen; wo es keinen gibt, eine grosse Zahl")),
            feld_mm("c_u", "c_u", T("Von den unteren Bolzen zum unteren Rand des Betons"), T("Rand unten"), 50,
                    T("Dorthin drückt eine Querkraft nach unten")),
            feld_mm("c_s", "c_s", T("Von den äussersten Bolzen zum seitlichen Rand des Betons"), T("Rand seitlich"),
                    50, T("Zum näheren Rand; die Rechnung nimmt ihn auf beiden Seiten an")),
            feld_mm("d_W", "d_W", T("Dicke des Betons hinter der Platte"), T("Dicke des Betons"), 10,
                    T("Etwa die Dicke der Wand"))]


VORGABEN = (Gruppe(T("Blech und Naht"), _blech), Gruppe(T("Ankerplatte"), _platte),
            Gruppe(T("Kopfbolzen"), _bolzen), Gruppe(T("Beton um die Platte"), _beton))


@dataclass(frozen=True)
class Form:
    """Die Masse in m."""

    h_B: float
    t_B: float
    e: float
    a: float
    h_P: float
    b_P: float
    t_P: float
    bolzen: Bolzenbild
    rand: Betonrand
    zustand: Betonzustand

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        bolzen = Bolzen(zahl("d_B"), zahl("h_D"), zahl("d_K"), zahl("k_K"), zahl("f_uB"), zahl("f_yB"))
        return cls(**{k: zahl(k) for k in ("h_B", "t_B", "e", "a", "h_P", "b_P", "t_P")},
                   bolzen=Bolzenbild(bolzen, round(zahl("n")), zahl("g"), zahl("p")),
                   rand=Betonrand(zahl("c_o"), zahl("c_u"), zahl("c_s"), zahl("d_W")),
                   zustand=SimpleNamespace(**wahlen).zustand)

    @property
    def seitlich(self) -> List[float]:
        """Wie weit die Bolzen einer Reihe neben der Mitte sitzen, von links nach rechts."""
        b = self.bolzen
        return [(i - (b.n - 1) / 2.0) * b.g for i in range(b.n)]

    @property
    def neben_dem_blech(self) -> List[float]:
        """Die Hebelarme der Bolzen auf einer Seite des Blechs, der kleinste zuerst."""
        return [y - self.t_B / 2.0 for y in self.seitlich if y > TOLERANZ]

    @property
    def b_t(self) -> float:
        """Unter 45° von den nächsten Bolzen zum Blech, höchstens bis zu seinem Ende."""
        m = self.neben_dem_blech[0]
        return min(m, self.bolzen.p / 2.0) + min(m, (self.h_B - self.bolzen.p) / 2.0)

    def bausteine(self, f_yd: float, f_cd: float) -> Bauteile:
        c = ueberstand(self.t_P, f_yd, f_cd)
        hebel = self.neben_dem_blech
        return Bauteile(
            gruppen=(), schnitte=(Blechschnitt("blech", self.t_B, self.h_B, zeichen="h_B"),),
            naht=Nahtpaar(self.a, self.h_B, ("blech",)), bolzen=self.bolzen, rand=self.rand, m=hebel[0],
            hebel=sum(hebel), b_t=self.b_t, c=c, b_c=min(self.b_P, self.t_B + 2.0 * c),
            r_c=min(self.h_P / 2.0, self.h_B / 2.0 + c), f_cd=f_cd)

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, saetze, b, s = 1e3, [], self.bolzen, self.bolzen.bolzen
        breite = (b.n - 1) * b.g + s.d
        if self.h_B > self.h_P + TOLERANZ:
            saetze.append(T("Das Blech ist höher als die Ankerplatte: h_P muss mindestens {ab:.0f} mm sein.",
                            ab=self.h_B * mm))
        if breite > self.b_P + TOLERANZ:
            saetze.append(T("Die Bolzen stehen seitlich über die Platte vor: b_P muss mindestens {ab:.0f} mm sein.",
                            ab=breite * mm))
        if b.p > self.h_B - TOLERANZ:
            saetze.append(T("Die Bolzen liegen neben dem Ende des Blechs, dort hält die Platte sie nicht: h_B muss "
                            "mehr als {ab:.0f} mm sein.", ab=b.p * mm))
        if self.neben_dem_blech[0] <= s.d / 2.0:
            saetze.append(T("Die Bolzen sitzen hinter dem Blech: g muss grösser sein."))
        if s.d_K <= s.d + TOLERANZ:
            saetze.append(T("Der Kopf ist nicht breiter als der Schaft: d_K muss mehr als {ab:.0f} mm sein.",
                            ab=s.d * mm))
        if min(b.g, b.p) < s.d_K + TOLERANZ:
            saetze.append(T("Die Köpfe stossen aneinander: g und p müssen mehr als {ab:.0f} mm sein.",
                            ab=s.d_K * mm))
        if s.h < LAENGE_IN_D * s.d - TOLERANZ:
            saetze.append(T("Die Bolzen sind zu kurz: h muss mindestens {ab:.0f} mm sein ({stelle}).",
                            ab=LAENGE_IN_D * s.d * mm, stelle=normstelle(REFERENZ_LAENGE)))
        if self.t_P + s.h > self.rand.dicke - TOLERANZ:
            saetze.append(T("Die Bolzen reichen durch den Beton: d_W muss mehr als {ab:.0f} mm sein.",
                            ab=(self.t_P + s.h) * mm))
        if s.f_y > s.f_u:
            saetze.append(T("Die Streckgrenze der Bolzen ist grösser als ihre Zugfestigkeit."))
        return saetze

    def hinweise(self) -> List[str]:
        b, d = self.bolzen, self.bolzen.bolzen.d
        return [T("Die Bolzen stehen dicht: {zeichen} soll mindestens {ab:.0f} mm sein ({stelle}).", zeichen=zeichen,
                  ab=ab * 1e3, stelle=normstelle(REFERENZ_ABSTAND))
                for zeichen, ist, ab in (("p", b.p, LAENGS * d), ("g", b.g, QUER * d)) if ist < ab - TOLERANZ]

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Der Anschluss am Blech selbst, etwa seine Schrauben: das sagt ein Fahnenblech."),
                T("Die Wand oder Stütze: wie sie V, N und das Moment weiterträgt, und ihre Bewehrung."),
                T("Das Spalten des Betons. Bügel dicht neben den Bolzen helfen gegen alles, was ausbricht; sie "
                  "zählen hier nicht."),
                T("Die Schweissung der Bolzen auf der Platte."),
                T("Eine Kraft quer zum Blech und ein Moment aus dem Träger."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Der Schnitt durch das Blech und die Ansicht von vorn."""
        return ankerplatte_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return ankerplatte_bild.raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "blech": {
        "zeilen": [
            [T("Blech"), T("steht senkrecht auf der Platte, in ihrer Mitte. Daran hängt der Träger, etwa mit "
                           "Schrauben: die prüft ein Fahnenblech")],
            [T("Abstand der Querkraft"), T("je weiter vor der Platte sie angreift, desto mehr ziehen die oberen "
                                           "Bolzen")],
        ],
    },
    "platte": {
        "zeilen": [
            [T("Dicke"), T("sie bringt den Zug der Bolzen zum Blech und drückt an dessen Ende auf den Beton: "
                           "beides will eine dicke Platte")],
            [T("Lage"), T("bündig mit der Oberfläche des Betons, einbetoniert")],
        ],
    },
    "bolzen": {
        "zeilen": [
            [T("Bolzen"), T("mit Kopf, auf die Rückseite geschweisst: zwei Reihen, in jeder gleich viele")],
            [T("Länge"), T("sie zählt am meisten: der Beton bricht als Kegel aus, und doppelt so tief trägt er "
                           "fast dreimal so viel")],
            [T("Kopf"), T("Durchmesser und Höhe aus dem Datenblatt")],
        ],
    },
    "beton": {
        "zeilen": [
            [T("Ränder"), T("nahe an einer Kante bricht der Beton viel früher aus. Weit weg heisst: über zehnmal "
                            "so weit, wie die Bolzen tief sind")],
            [T("Gerissen"), T("ein Riss durch die Bolzen nimmt dem Beton rund ein Drittel. Ungerissen gilt nur, wo "
                              "er immer gedrückt ist")],
            [T("Quelle"), T("für den Beton nennt keine Norm des SIA eine Formel. Gerechnet ist nach der "
                            "SN EN 1992-4, aus zweiter Hand")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Blech")],
            ["V", T("die Querkraft längs der Platte, nach unten positiv")],
            ["N", T("Zug von der Wand weg positiv, auf der Höhe der Mitte der Platte")],
        ],
    },
}


class Ankerplatte(Verbindung):
    """Eine Ankerplatte im Beton -- ``stoffe`` je Rolle: ``blech`` und ``beton``."""

    WAS = T("Ankerplatte")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("zustand",)
    NACHWEISE = NACHWEISE
    MASSE = ("h_P", "b_P", "t_P", "n", "d_B", "h_D", "e")
    KRAEFTE = (
        Kraftspalte(Mathe(r"M_{Ed}\ [\mathrm{kNm}]"), lambda w: w.M, 2),
        Kraftspalte(Mathe(r"T_{Ed}\ [\mathrm{kN}]"), lambda w: w.T),
        Kraftspalte(Mathe(r"C_{Ed}\ [\mathrm{kN}]"), lambda w: w.C),
    )

    zustand: Betonzustand

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu der Elastizitätsmodul des Betons: er geht in den Schub der Bolzen ein."""
        return [*super().bezuege(), Eingabebezug("E_cm_beton", self.stoffe["beton"].id_von("E_cm"))]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        teile = b.bausteine = f.bausteine(e.g("f_yd_blech").si, e.g("f_cd_beton").si)
        b.wirkungen = {k.kennung: gleichgewicht(teile, k.V.si, k.N.si, f.e) for k in self.kombinationen}
        b.hinweise = f.hinweise()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        teile: Bauteile = b.bausteine
        p.text(T("Eine Platte {h:.0f} × {b:.0f} × {t:.0f} mm mit zwei Reihen zu {n} Kopfbolzen ⌀{d:.0f}, daran ein "
                 "Blech von {h_B:.0f} × {t_B:.0f} mm. V wirkt {e:.0f} mm vor der Platte, nach unten positiv; N zieht "
                 "auf der Höhe ihrer Mitte.", h=f.h_P * 1e3, b=f.b_P * 1e3, t=f.t_P * 1e3, n=f.bolzen.n,
                 d=f.bolzen.bolzen.d * 1e3, h_B=f.h_B * 1e3, t_B=f.t_B * 1e3, e=f.e * 1e3))
        c = w.laenge("c", "c", teile.c)
        p.formel(c, r"@t \cdot \sqrt{\frac{@y}{3 \cdot @f}}",
                 {"t": e["t_P"], "y": e["f_yd_blech"], "f": e["f_cd_beton"]},
                 titel=T("So weit neben dem Blech drückt die Platte noch, elastisch"), referenz="nach Vorgabe",
                 name="Wirksamer Überstand eines Blechs")
        p.formel(w.laenge("b_c", "b_c", teile.b_c), r"\min\left[@b;\ @t + 2 \cdot @c\right]",
                 {"b": e["b_P"], "t": e["t_B"], "c": c}, titel=T("Breite des Streifens, der drückt"),
                 referenz="nach Vorgabe", name="Breite des gedrückten Streifens an einer Ankerplatte")
        p.formel(w.laenge("r_c", "r_c", teile.r_c), r"\min\left[\frac{@P}{2};\ \frac{@B}{2} + @c\right]",
                 {"P": e["h_P"], "B": e["h_B"], "c": c},
                 titel=T("Von der Mitte der Platte bis zum äusseren Ende des Drucks"), referenz="nach Vorgabe",
                 name="Ende des Drucks an einer Ankerplatte")
        p.formel(w.laenge("b_t", "b_t", teile.b_t),
                 r"\min\left[@m;\ \frac{@p}{2}\right] + \min\left[@m;\ \frac{@h - @p}{2}\right]",
                 {"m": w.laenge("m_1", "m_1", teile.m), "p": e["p"], "h": e["h_B"]},
                 titel=T("Breite, auf der die Platte den Zug der Bolzen zum Blech trägt"), referenz="nach Vorgabe",
                 name="Mittragende Breite einer Ankerplatte")
        p.annahme(T("Auf der einen Seite ziehen die Bolzen, auf der anderen drückt die Platte am Ende des Blechs mit "
                    "f_cd auf den Beton."))
        p.annahme(T("Alle Bolzen teilen sich die Querkraft gleich; Reibung zählt nicht."))
        p.annahme(T("Durch die Bolzen kann ein Riss im Beton gehen.") if f.zustand is Betonzustand.GERISSEN
                  else T("Der Beton um die Bolzen bleibt ungerissen."))
        p.annahme(T("Was der Beton auf Zug und an seinen Kanten hält, folgt der SN EN 1992-4 aus zweiter Hand: die "
                    "Norm selbst lag nicht vor."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        bolzen = b.bausteine.bolzen.bolzen
        return [T("Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und der "
                  "Beton bricht mit ihnen bis {c} daneben aus.", h=zahlformel("h_{ef}", bolzen.h_ef, MM, 0),
                  c=zahlformel(r"1.5 \cdot h_{ef}", bolzen.c_cr, MM, 0))]
