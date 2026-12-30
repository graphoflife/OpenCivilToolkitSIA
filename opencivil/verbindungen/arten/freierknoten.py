"""
opencivil/verbindungen/arten/freierknoten.py -- ein Stahlknoten, den man selbst zusammensetzt.

VERANTWORTUNG:
Stäbe und Bleche liegen, wo man sie hinlegt, und Nähte und Schrauben verbinden sie
(:mod:`opencivil.verbindungen.frei`). Ein Ende eines Teils ist gehalten, an den übrigen
wirken die Kräfte. Was dazwischen geschieht, folgt aus dem Gleichgewicht.

DIE KRÄFTE:
V, N und M einer Kombination wirken an einem gewählten Ende; an jedem Ende kommt dazu,
was dort sonst noch eingegeben ist. Sie gelten in den Achsen des Teils: N zieht positiv,
M_y zieht unten, und V drückt nach unten, am Anfang wie am Ende.

WANN SIE RECHNET:
Hängt ein Teil an nichts, fehlt noch eine Fuge. Hat die Kraft irgendwo zwei Wege,
rechnet der Rest weiter, und der Nachweis dort bleibt offen.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import KN, N_PRO_MM2, fest
from opencivil.core.latex import Mathe, als_text, formeltext, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, aufgezaehlt
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import nachweise_frei as pruefungen
from opencivil.verbindungen.arten import freierknoten_bild
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.frei import fugen as f_
from opencivil.verbindungen.frei.bausteine import Freibausteine
from opencivil.verbindungen.frei.fugen import Bohrung, Fuge, Fugenart, Naht, Schraubengruppe
from opencivil.verbindungen.frei.kraftweg import Netz, Schnitte, kraefte
from opencivil.verbindungen.frei.raum import Kraft
from opencivil.verbindungen.frei.teile import Kante, Schnittgroessen, Teil, Teilende
from opencivil.verbindungen.legende import massgebende
from opencivil.verbindungen.mittel import kehlnaht, schraube
from opencivil.verbindungen.mittel.schraube import Schraube
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

VORGABEN = (Gruppe(T("Schweissgut"), lambda: (
    Feld("f_uE", "f_{uE}", N_PRO_MM2, T("Zugfestigkeit des Schweissguts"), 0, "SIA 263:2013, 6.3.2.2",
         beschriftung=T("Schweissgut"), schritt=10,
         hinweis=T("In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl")),)),)


@dataclass(frozen=True)
class Fugenangabe:
    """Eine Fuge, wie sie eingegeben ist: welche zwei Teile, und womit."""

    paar: Tuple[int, int]
    art: Fugenart
    a: float = 0.0
    kanten: Tuple[Kante, ...] = ()
    schraube: Optional[Schraube] = None
    bohrung: Bohrung = Bohrung.QUER
    x: float = 0.0
    neben: float = 0.0
    reihen: int = 1
    spalten: int = 1
    p_1: float = 0.0
    p_2: float = 0.0

    def gebaut(self, teile: Sequence[Teil]) -> Any:
        """Die Fuge -- oder ein Satz, warum es sie so nicht gibt."""
        if self.art is Fugenart.NAHT:
            return f_.naht(teile, self.paar, self.kanten, self.a)
        assert self.schraube is not None
        return f_.schraubengruppe(teile, self.paar, self.schraube, self.bohrung, x=self.x, neben=self.neben,
                                  reihen=self.reihen, spalten=self.spalten, p_1=self.p_1, p_2=self.p_2)


@dataclass(frozen=True)
class Last:
    """Was an einem Ende eines Teils angreift."""

    teil: int
    ende: Teilende
    weg: float
    """So weit vor dem Ende, m, gelten sie: bis zum Gelenk eines Trägers etwa."""

    s: Schnittgroessen

    @classmethod
    def nach_unten(cls, teil: int, ende: Teilende, weg: float, s: Schnittgroessen) -> "Last":
        """``s`` mit Querkräften, die an beiden Enden gleich drücken: am Anfang kehrt sich die Schnittgrösse um."""
        r = 1.0 if ende is Teilende.ENDE else -1.0
        return cls(teil, ende, weg, s._replace(V_y=r * s.V_y, V_z=r * s.V_z))

    def x(self, l: float) -> float:
        """Wo das längs eines Teils der Länge ``l`` ist."""
        return self.weg if self.ende is Teilende.ANFANG else l - self.weg


@dataclass(frozen=True)
class Form:
    """Die Teile, was sie verbindet, und wo der Knoten gehalten ist."""

    teile: Tuple[Teil, ...]
    fugen: Tuple[Fuge, ...]
    gehalten: Optional[Tuple[int, Teilende]]
    meldungen: Tuple[str, ...] = ()
    """Warum es eine Fuge so nicht gibt."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        gebaut = [a.gebaut(wahlen["teile"]) for a in wahlen["fugen"]]
        return cls(tuple(wahlen["teile"]), tuple(x for x in gebaut if isinstance(x, (Naht, Schraubengruppe))),
                   wahlen["gehalten"], tuple(x for x in gebaut if isinstance(x, str)))

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        return [*self.meldungen, *(satz for f in self.fugen if isinstance(f, Schraubengruppe)
                                   for satz in f_.zu_nah(f, self.teile))]

    def fehlt(self) -> str:
        """Was noch fehlt, ein Satzteil -- leer, wo der Knoten zusammenhängt."""
        if not self.teile:
            return T("noch kein Teil")
        if self.gehalten is None:
            return T("noch nicht gewählt, welches Ende gehalten ist")
        lose = Netz(self.teile, self.fugen, self.gehalten).lose()
        if lose:
            return T("{namen} {n:hängt|hängen} noch nicht am gehaltenen Teil – eine Naht oder Schrauben dazwischen "
                     "setzen", namen=aufgezaehlt([T("«{name}»", name=self.teile[i].name) for i in lose]), n=len(lose))
        return ""

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (T("Ob sich Teile durchdringen, und ob man die Schrauben anziehen und die Nähte schweissen kann."),
                T("Das Knicken und Kippen der Stäbe: hier zählen nur ihre Querschnitte am Knoten."),
                T("Das Kippen hoher, schlanker Bleche unter Biegung."),
                T("Wie ungleich eine Kraft in einem Teil steht, das nur an seinen Rändern geschweisst ist."),
                T("Wie sehr sich der Knoten verformt und dreht."),
                T("Ermüdung, Erdbeben und Brand."))

    def netz(self) -> Tuple[Netz, Schnitte]:
        assert self.gehalten is not None
        netz = Netz(self.teile, self.fugen, self.gehalten)
        return netz, netz.schnitte()

    def zeichnung(self) -> List[Sicht]:
        return freierknoten_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return freierknoten_bild.raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "teile": {
        "zeilen": [
            [T("Teil", zusammenhang="knoten"),
             T("ein Stab oder ein Blech, gerade, mit einem Anfang und einem Ende. Ein Stab reicht nur "
               "so weit, wie er im Bild zu sehen sein soll")],
            [T("Lage"), T("wo die Mitte seines Querschnitts anfängt: x nach rechts, y vom Betrachter weg, z nach "
                          "oben")],
            [T("Richtung"), T("α ist die Steigung, φ die Drehung im Grundriss. Mit α = 90° steht eine Stütze, ihr "
                              "Steg in der Bildebene")],
            [T("Um die Achse"), T("ρ dreht den Querschnitt: ein Blech, das ungedreht steht, liegt mit "
                                "ρ = 90° flach")],
            [T("Berühren"), T("Teile, die verbunden sind, liegen aneinander. Ein Blech von 12 mm neben einem von "
                              "10 mm steht darum 11 mm daneben")],
        ],
    },
    "fugen": {
        "zeilen": [
            [T("Naht"), T("läuft an den gewählten Kanten des ersten Teils, beidseitig, und nur, wo dort das zweite "
                          "anliegt")],
            [T("Schrauben"), T("gehen durch beide Teile. Ihr Bild misst sich am ersten: x ab seinem Anfang, e "
                               "neben seiner Achse")],
            [T("Zwei Wege"), T("hängt ein Teil doppelt, sagt das Gleichgewicht allein nicht, wie viel wo "
                               "durchgeht. Diese Fugen bleiben offen")],
        ],
    },
    "enden": {
        "zeilen": [
            [T("Gehalten"), T("ein Ende, meist das untere der Stütze. Es nimmt alles auf, was an den anderen "
                              "wirkt")],
            [T("Kombinationen"), T("ihre V, N und M wirken am gewählten Ende")],
            [T("Gelenk"), T("wo ein Träger gelenkig sitzt, ist sein Moment null. Dort gelten V und N: der Abstand "
                            "vom Ende rückt sie bis zum Gelenk")],
            [T("Weitere Kräfte"), T("an den übrigen Enden, je zu einer Kombination")],
            [T("Vorzeichen"), T("in den Achsen des Teils: N zieht positiv, V_z drückt nach unten, M_y zieht "
                                "unten")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination, was am gewählten Ende wirkt, in den Achsen dieses Teils")],
            ["V", T("die Querkraft in der Höhe des Querschnitts, nach unten positiv")],
            ["N", T("Zug positiv")],
            ["M", T("mit Zug unten positiv")],
            [T("Gleichgewicht"), T("was in der Stütze weitergeht, etwa die Last von oben, gehört als weitere Kraft "
                                   "an ihr oberes Ende")],
        ],
    },
}


class FreierKnoten(Verbindung):
    """Ein selbst zusammengesetzter Knoten -- ``stoffe``: ``stab`` und ``blech``."""

    WAS = T("Freier Knoten")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("teile", "fugen", "gehalten")
    NACHWEISE = pruefungen.NACHWEISE
    NIMMT = ("V", "N", "M")
    KRAEFTE = (
        Kraftspalte(Mathe(formeltext((als_text(T("Am Halt")), r"\ F_x\ [\mathrm{kN}]"))), lambda w: w.halt.F[0]),
        Kraftspalte(Mathe(r"F_y\ [\mathrm{kN}]"), lambda w: w.halt.F[1]),
        Kraftspalte(Mathe(r"F_z\ [\mathrm{kN}]"), lambda w: w.halt.F[2]),
        Kraftspalte(Mathe(r"M_x\ [\mathrm{kNm}]"), lambda w: w.halt.M[0]),
        Kraftspalte(Mathe(r"M_y\ [\mathrm{kNm}]"), lambda w: w.halt.M[1]),
        Kraftspalte(Mathe(r"M_z\ [\mathrm{kNm}]"), lambda w: w.halt.M[2]),
    )

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt, und die Kräfte je Kennung einer Kombination.
    teile: Sequence[Teil]
    fugen: Sequence[Fugenangabe]
    gehalten: Optional[Tuple[int, Teilende]]
    last: Optional[Tuple[int, Teilende, float]]
    lasten: Mapping[str, Sequence[Last]]

    def wirkende(self, k: Any) -> List[Last]:
        """Was in der Kombination ``k`` angreift."""
        eigene = [] if self.last is None or not (k.V.si or k.N.si or k.M.si) else [Last.nach_unten(
            *self.last, Schnittgroessen(k.N.si, 0.0, k.V.si, 0.0, k.M.si, 0.0))]
        return [*eigene, *self.lasten.get(k.kennung, ())]

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu die Elastizitätsmoduln: Bleche können knicken und Stege beulen."""
        return [*super().bezuege(), *(Eingabebezug(f"E_a_{rolle}", stoff.id_von("E_a"))
                                      for rolle, stoff in self.stoffe.items())]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        b.fehlt = f.fehlt()
        if b.fehlt:
            return
        netz, schnitte = f.netz()
        b.bausteine = Freibausteine(f.teile, f.fugen, netz, schnitte)
        for k in self.kombinationen:
            lasten = []
            for last in self.wirkende(k):
                teil = f.teile[last.teil]
                ort = teil.achsen.ort((last.x(teil.l), 0.0, 0.0))
                lasten.append((netz.am_ende(last.teil, last.ende), Kraft.am(ort, *teil.aeussere(last.ende, last.s))))
            b.wirkungen[k.kennung] = kraefte(netz, schnitte, lasten)
        b.hinweise = self._hinweise(b.bausteine)

    @staticmethod
    def _hinweise(k: Freibausteine) -> List[str]:
        heraus: List[str] = []
        for f in k.fugen:
            if isinstance(f, Naht):
                saetze = kehlnaht.hinweise(f.a, min(f.dicken), f.anlagen[0].wand.t)
            else:
                saetze = schraube.klemmhinweis(f.schraube, sum(w.t for w in f.waende))
            heraus += [T("{wo}: {grund}", wo=k.name(f), grund=s) for s in saetze]
        return heraus

    def nachweise(self) -> List[pruefungen.Verbindungsnachweis]:
        """Nur, was es hier gibt: ohne Schrauben etwa keine Lochleibung."""
        gebaut = [a.art for a in self.fugen]
        weg: List[type] = []
        if Fugenart.NAHT not in gebaut:
            weg.append(pruefungen.Freienaht)
        if Fugenart.SCHRAUBEN not in gebaut:
            weg += [pruefungen.Freieschraube, pruefungen.Freierlochrand]
        if all(t.profil is not None for t in self.teile):
            weg.append(pruefungen.Freiesknicken)
        return [n for n in super().nachweise() if type(n) not in weg]

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Was wo liegt, was es verbindet und welche Kräfte wirken."""
        f: Form = b.form
        p.tabelle(kopf=[T("Teil", zusammenhang="knoten"), T("Woraus"), Mathe(r"x, y, z\ [\mathrm{mm}]"),
                        Mathe(r"\ell\ [\mathrm{mm}]"),
                        T("Zeigt nach x, y, z")],
                  zeilen=[[t.name, t.profil.name if t.profil is not None else
                           T("Blech {b:.0f} × {t:.0f} mm", b=t.b * 1e3, t=t.t * 1e3),
                           Mathe(", ".join(fest(x * 1e3, 0) for x in t.achsen.ursprung)), Mathe(fest(t.l * 1e3, 0)),
                           Mathe(", ".join(fest(x, 2) for x in t.achsen.e[0]))] for t in f.teile],
                  titel=T("Die Teile: x nach rechts, y vom Betrachter weg, z nach oben"), ausrichtung="llrrr")
        if f.fehlt():
            return
        k: Freibausteine = b.bausteine
        p.tabelle(kopf=[T("Fuge"), T("Womit"), T("Eindeutig")],
                  zeilen=[[k.name(fuge), self._womit(fuge), T("nein") if s is None else T("ja")]
                          for fuge, s in zip(f.fugen, k.schnitte.fugen)],
                  titel=T("Was sie verbindet, und ob das Gleichgewicht allein die Kraft darin sagt"), ausrichtung="lll")
        zeilen = [[komb.name, f.teile[x.teil].name, Mathe(fest(x.x(f.teile[x.teil].l) * 1e3, 0)),
                   *(Mathe(fest(z / 1e3, 1)) for z in (x.s.N, x.s.V_y, x.s.V_z, x.s.M_x, x.s.M_y, x.s.M_z))]
                  for komb in self.kombinationen for x in self.wirkende(komb)]
        if zeilen:
            p.tabelle(kopf=[T("Kombination"), T("Teil", zusammenhang="knoten"), Mathe(r"x\ [\mathrm{mm}]"), *(
                Mathe(rf"{z}\ [\mathrm{{{einheit}}}]") for z, einheit in (
                    ("N", "kN"), ("V_y", "kN"), ("V_z", "kN"), ("M_x", "kNm"), ("M_y", "kNm"), ("M_z", "kNm")))],
                      zeilen=zeilen, titel=T("Was an den Enden wirkt, in den Achsen des Teils, x ab seinem Anfang"),
                      ausrichtung="ll" + "r" * 7)
        p.annahme(T("Was durch einen Schnitt geht, sagt das Gleichgewicht der losen Seite: jede Fuge greift an ihren "
                    "Teilen in einem Punkt an, in ihrer Mitte."))
        p.annahme(T("Zieht eine Kraft an zwei Blechen, die flach aufeinander liegen, richten sie sich auf: ihr Versatz "
                    "biegt sie dann nicht quer. Drückt sie, zählt er ganz. Ein eigenes Moment zählt immer."))

    @staticmethod
    def _womit(f: Fuge) -> str:
        if isinstance(f, Naht):
            return T("Kehlnaht {a:.0f} mm, zusammen {l:.0f} mm lang", a=f.a * 1e3, l=f.verteilung.groesse * 1e3)
        return T("{n} {n:Schraube|Schrauben} {name}", n=len(f.orte), name=f.schraube.name)

    def legende(self, b: Verbindungsbefund) -> List[str]:
        groesste = massgebende(self, b, lambda w: w.groesste)
        if groesste is None or not groesste[1].groesste:
            return []
        return [T("Am meisten geht in «{name}» durch eine Fuge: {F}.", name=groesste[0],
                  F=zahlformel("F_{Ed}", groesste[1].groesste, KN, 0))]
