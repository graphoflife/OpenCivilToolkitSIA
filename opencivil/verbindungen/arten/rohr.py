"""
opencivil/verbindungen/arten/rohr.py -- ein geschlitztes Rohr an einem Knotenblech.

VERANTWORTUNG:
Eine Strebe aus einem Rechteck- oder Rundrohr, an ihrem Ende in der Mitte
geschlitzt, über ein Knotenblech geschoben und mit vier Kehlnähten längs daran
geschweisst. Der Anschluss trägt eine Normalkraft, keine Querkraft und kein Moment.

DIE FORM:
Die Achsen und das Blech beschreibt :mod:`.blechform`. Das Rohr beginnt im
Abstand g von der Naht; von dort an liegen die vier Nähte, l_S lang, bis zum Ende
des Blechs. Der Schlitz ist s_R breit; hinter dem Blech bleibt er ein Stück offen,
die Stirn des Blechs ist nicht angeschweisst.

DAS BLECH (nach Vorgabe, nicht nachgeschlagen):
Die Kraft geht am Ende des Blechs hinein und breitet sich bis zum Anfang des
Rohrs unter 30° aus (:mod:`.blechform`). Dort trägt der Streifen, der so entsteht.

EINHEITEN:
SI-Basis; die Masse der Rohre kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import MM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import hilfe, nachweise as pruefungen, nachweise_rohr as am_rohr
from opencivil.verbindungen.arten import rohr_bild
from opencivil.verbindungen.arten.blechform import AUSBREITUNG, Blechform, blechfelder
from opencivil.verbindungen.arten.fahnenblech import TOLERANZ
from opencivil.verbindungen.bausteine import Bausteine, Blechschnitt, Knickstreifen, Wirkung
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund, Verbindungskombination
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.nachweise_knotenblech import Blechknicken
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.rohrschlitz import Rohrschlitz
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss
from opencivil.verbindungen.zeichnung import Sicht

#: Wie weit das Blech neben Rohr und Naht mindestens vorsteht, m (nach Vorgabe, nicht nachgeschlagen).
VORSTAND = 0.005


class Rohrseite(Wahl):
    """Welche Seite eines Rechteckrohrs in der Ebene des Blechs liegt."""

    LANG = ("lang", beschriftung(T("Die längere", zusammenhang="seite")),
            T("Die längere Seite liegt in der Ebene des Blechs: die Nähte liegen weiter auseinander"))
    KURZ = ("kurz", beschriftung(T("Die kürzere", zusammenhang="seite")),
            T("Die kürzere Seite liegt in der Ebene des Blechs: das Rohr steht weiter vor"))


def _schlitz() -> List[Feld]:
    return [Feld("l_S", "l_S", MM, T("Länge jeder der vier Nähte am Rohr"), 0, beschriftung=T("Länge der Nähte"),
                 schritt=10, hinweis=T("Mindestens so lang, wie das Rohr in der Ebene des Blechs breit ist")),
            Feld("s_R", "s_R", MM, T("Breite des Schlitzes im Rohr"), 0, beschriftung=T("Schlitz"), schritt=1,
                 hinweis=T("Etwas mehr als die Dicke des Blechs")),
            Feld("a_R", "a_R", MM, T("Dicke der Kehlnähte am Rohr"), 0, beschriftung=T("Kehlnaht am Rohr"),
                 schritt=1)]


#: Die Zahlen des Anschlusses.
VORGABEN = (Gruppe(T("Schlitz und Nähte"), _schlitz), Gruppe(T("Knotenblech und Naht"), blechfelder))


@dataclass(frozen=True)
class Form(Blechform):
    """Die Masse des Anschlusses in m -- siehe Dateikopf."""

    rohr: Profil
    lang: bool
    l_S: float
    s_R: float
    a_R: float
    t: float
    b_K: float
    alpha: float
    g: float
    l_K: float
    e_N: float
    a: float

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Rohranschluss.WAHLEN`) und je Feld seiner Zahl in SI."""
        return cls(rohr=wahlen["rohr"], lang=wahlen["seite"] is Rohrseite.LANG,
                   **{k: zahl(k) for k in ("l_S", "s_R", "a_R", "t", "b_K", "alpha", "g", "l_K", "e_N", "a")})

    @property
    def rund(self) -> bool:
        return self.rohr.form.rund

    @property
    def H(self) -> float:
        """Die Breite des Rohrs in der Ebene des Blechs: so weit liegen die Nähte auseinander."""
        m = self.rohr.masse
        return (m["D"] if self.rund else (max if self.lang else min)(m["h"], m["b"])) * 1e-3

    @property
    def B(self) -> float:
        """Seine Breite quer dazu."""
        m = self.rohr.masse
        return (m["D"] if self.rund else (min if self.lang else max)(m["h"], m["b"])) * 1e-3

    @property
    def t_R(self) -> float:
        return self.rohr.masse["t"] * 1e-3

    @property
    def ende(self) -> float:
        return self.g + self.l_S

    @property
    def b_eff(self) -> float:
        """Wie breit der Streifen am Anfang des Rohrs ist -- siehe Dateikopf."""
        return 2.0 * min(self.H / 2.0 + self.l_S * math.tan(AUSBREITUNG), *self.raender(self.g))

    @property
    def schlitz(self) -> Rohrschlitz:
        return Rohrschlitz(self.rohr.form.vorlage.kennwerte(self.rohr.masse)["A"].si, self.H, self.B, self.t_R,
                           self.s_R, self.l_S, self.t, self.rund)

    # -- Ob sie geht --------------------------------------------------------

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, saetze = 1e3, []
        if self.s_R < self.t - TOLERANZ:
            saetze.append(T("Das Blech von {t:.0f} mm passt nicht in den Schlitz von {s:.0f} mm.", t=self.t * mm,
                            s=self.s_R * mm))
        if self.s_R > self.B / 2.0:
            saetze.append(T("Der Schlitz ist mehr als halb so breit wie das Rohr."))
        ab = self.H / 2.0 + self.a_R * math.sqrt(2.0) + VORSTAND
        g_ab = ab / math.tan(min(self.alpha, math.pi - self.alpha))
        if self.g < g_ab - TOLERANZ:
            saetze.append(T("Das Rohr kommt der Naht des Blechs zu nah: g muss mindestens {ab:.0f} mm sein.",
                            ab=math.ceil(g_ab * mm - 1e-6)))
            return saetze
        if not self.passt:
            saetze.append(T("Naht und Blech passen so nicht zusammen: das Blech muss neben dem Stab von der Naht bis "
                            "zu seinem Ende reichen."))
            return saetze
        ist = min(*self.raender(self.g), self.b_K / 2.0)
        if ist < ab - TOLERANZ:
            saetze.append(T("Das Blech steht neben dem Rohr zu wenig vor: von der Achse des Stabs zu seinem Rand sind "
                            "es {ist:.0f} mm, mit der Naht braucht es {ab:.0f} mm.", ist=ist * mm,
                            ab=math.ceil(ab * mm - 1e-6)))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        return (T("Der Gurt oder die Stütze an der Naht."),
                T("Das Knicken des Stabs."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return rohr_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return rohr_bild.raum(self)

    # -- Für die Nachweise --------------------------------------------------

    def bausteine(self) -> Bausteine:
        return Bausteine(gruppen=(), schnitte=(
            Blechschnitt("blech", self.t, self.b_eff, T("im Streifen am Anfang des Rohrs"), "b_{eff}", knickt=False),
            Blechschnitt("blech", self.t, self.l_K, T("an der Naht"), "l_K", knickt=False)),
            naht=self.nahtpaar, rohr=self.schlitz, knickstreifen=Knickstreifen(self.t, self.b_eff, self.g))

    def wirkung(self, k: Verbindungskombination) -> Wirkung:
        """Was N in den Nähten am Rohr, im Streifen und an der Naht am Gurt bewirkt."""
        am_ende, naht = Schnittkraefte(k.N.si, 0.0, 0.0), self.in_der_naht(k.N.si)
        return Wirkung((am_ende,), naht, (am_ende, naht))


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "rohr": {
        "zeilen": [
            [T("Reihe"), T("Rechteckrohre warm- oder kaltgefertigt, oder Rundrohre")],
            [T("Seite am Blech"), T("nur bei ungleichen Seiten: welche in der Ebene des Blechs liegt. So weit "
                                    "liegen die Nähte auseinander")],
        ],
    },
    "schlitz": {
        "zeilen": [
            ["l_S", T("so lang ist jede der vier Nähte. Kurze Nähte schwächen auch das Rohr: seine Wände neben dem "
                      "Blech müssen dann allein tragen")],
            ["s_R", T("der Schlitz, 1 bis 2 mm breiter als das Blech. Um ihn ist das Rohr am Ende der Nähte "
                      "schwächer")],
            ["a_R", T("die Nähte zwischen Rohr und Blech, zwei auf jeder Seite")],
        ],
    },
    "blech": hilfe.KNOTENBLECH,
    "kombinationen": hilfe.KNOTENBLECH_KRAFT,
}


class Rohranschluss(Verbindung):
    """Ein geschlitztes Rohr an einem Knotenblech -- ``stoffe`` je Rolle: ``stab``, ``blech``, ``tragend``."""

    WAS = T("Rohr an Knotenblech")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    AM_KNOTEN = True
    WAHLEN = ("rohr", "seite")
    NACHWEISE = (*am_rohr.NACHWEISE, pruefungen.Blechspannung, Blechknicken, pruefungen.Kehlnaht)
    MASSE = ("l_S", "a_R", "t", "a", "l_K", "alpha")
    KRAEFTE = (
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.schrauben[0].N),
        Kraftspalte(T("Quer zur Naht [kN]"), lambda w: w.naht.N),
        Kraftspalte(T("Längs der Naht [kN]"), lambda w: w.naht.V),
        Kraftspalte(T("M an der Naht [kNm]"), lambda w: w.naht.M, 2),
    )
    NIMMT = ("N",)

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    rohr: Profil
    seite: Rohrseite

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu der Elastizitätsmodul des Blechs, weil es knicken kann."""
        return [*super().bezuege(), Eingabebezug("E_a_blech", self.stoffe["blech"].id_von("E_a"))]

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        b.bausteine = f.bausteine()
        b.wirkungen = {k.kennung: f.wirkung(k) for k in self.kombinationen}
        b.hinweise = kehlnaht.hinweise(f.a, f.t, f.t) + [
            T("Am Rohr: {hinweis}", hinweis=satz) for satz in kehlnaht.hinweise(f.a_R, f.t_R, f.t)]

    def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]:
        return b.form.an_der_stuetze()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Das Rohr, wie breit das Blech trägt, und was an der Naht ankommt."""
        f: Form = b.form
        p.text(T("{rohr} mit einem Schlitz über einem Knotenblech von {t:.0f} mm, mit vier Kehlnähten von je "
                 "{l:.0f} mm.", rohr=f.rohr.name, t=f.t * 1e3, l=f.l_S * 1e3))
        p.formel(w.laenge("b_eff", "b_{eff}", f.b_eff),
                 r"2 \cdot \min\left(\frac{@H}{2} + @l \cdot \tan 30^{\circ};\ @c\right)",
                 {"H": w.laenge("H", "H", f.H), "l": e["l_S"], "c": w.laenge("c", "c", min(f.raender(f.g)))},
                 titel=T("Breite, die im Knotenblech am Anfang des Rohrs trägt"), referenz="nach Vorgabe",
                 name="Mittragende Breite eines Knotenblechs an einem Rohr")
        p.annahme(T("Im Knotenblech breitet sich die Kraft vom Ende des Blechs bis zum Anfang des Rohrs unter 30° aus, "
                    "höchstens bis zum näheren Rand; c ist der Abstand bis dorthin."))
        p.annahme(T("An der Naht teilt sich N nach dem Winkel α: N · sin α quer zu ihr, N · cos α längs. Liegt ihre "
                    "Mitte neben der Systemlinie, kommt das Moment N · sin α · e_N dazu."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        return [T("Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech auf der "
                  "Breite {b}.", b=zahlformel("b_{eff}", b.form.b_eff, MM, 0))]
