"""
opencivil/stuetzmauer/kraefte.py -- was auf eine Stützmauer wirkt und was davon an der Sohle ankommt.

VERANTWORTUNG:
Aus der Mauer (:class:`Mauer`) ihre Einwirkungen, charakteristisch
(:class:`Einwirkung`): die Gewichte der Körper, die Auflast auf der
Fussplatte, die Lasten am Kopf, der Erddruck, das Wasser hinten, vorn und
unter der Sohle, dazu nach Wahl der Erdwiderstand vor dem Fuss. Je Sohlfall
(:class:`Sohlfall`) ihre Beiwerte und die Summe an der Sohle
(:class:`Sohle`): N, T und das Moment um ihre Mitte. :func:`rechne` gibt
den :class:`Befund`; die Herleitung schreibt :mod:`.herleitung`.

DER ERDDRUCK (nach Vorgabe, dem Benutzer am 2026-12-22 vorgeschlagen):
Bei der Schwergewichtsmauer wirkt er auf ihre Rückseite, geneigt, wo sie es
ist, mit der Reibung einer rauen Wand wie in der App «Erddruck». Bei der
Winkelstützmauer wirkt er auf eine gedachte lotrechte Ebene am hinteren Ende der Fussplatte,
von der Sohle bis zum Gelände darüber, parallel zum Gelände; der Boden
zwischen Wand und Ebene zählt als Gewicht. Das Buch (Kap. 9.3.17) nimmt eine
schräge Ersatzwand unter ϑ' vom Ende der Fussplatte: reicht sie bis ins
Gelände, gibt sie dieselben Kräfte -- ein Test wacht darüber --; trifft sie
vorher die Wand, liegt die lotrechte Ebene auf der sicheren Seite. Mit ihr
geht die Rechnung auch durch mehrere Schichten und unter Wasser.

Zwei Arten des Erddrucks: eine für die Standsicherheit, eine für den Beton
und den Gebrauch, wo die Norm in der Regel mindestens den erhöhten verlangt
(SIA 267:2013, 12.4.3.2). Mit ihm rechnen :mod:`.schnitte` Wand und
Fussplatte und :mod:`.fugen` die Schwergewichtsmauer, je mit den Fällen
:func:`betonfaelle`.

DIE SOHLFÄLLE UND IHRE BEIWERTE (SIA 260:2013, Tabelle 1; SIA 267:2013, 12.5.2.4):
- Tragsicherheit, Typ 2, für Grundbruch und Gleiten: das Gewicht einmal
  ungünstig mit γ_G,sup und der veränderlichen Auflast auf der Fussplatte,
  einmal günstig mit γ_G,inf = 1.0 und ohne sie.
- Kippen, Typ 1: das Gewicht günstig mit 0.90.
- Gebrauch: alles einfach, die veränderlichen Lasten mal ψ, einmal für den
  Kern und einmal für die Setzung.
Bei Kippen und Kern zählt von den veränderlichen lotrechten Lasten nur, was
die Ausmitte vergrössert -- jede für sich, probiert wird jede Auswahl: die
Auflast hinter der Wand zieht die Resultierende meist zur Mitte, eine Last
am Kopf manchmal nach vorn. Bei der Setzung zählen alle.
Der Erddruck trägt in jedem Fall der Tragsicherheit γ_G,Q, mit allen
Komponenten (SIA 267:2013, 5.4.1.2), auch in dem aus der veränderlichen
Auflast. Die ständige Kraft und das ständige Moment am Kopf wirken
ungünstig und tragen γ_G,sup, auch beim Kippen.

DAS WASSER:
Hinten und vorn drückt es waagrecht, beidseits mit demselben Lastbeiwert
(SIA 267:2013, 12.5.2.1, Gl. (80), (81)). Unter der Sohle hebt es, zwischen
beiden Spiegeln geradlinig verteilt (nach Vorgabe, nicht nachgeschlagen).
Trägt der Boden unter der Sohle undrainiert, zählen für Grundbruch und
Gleiten totale Spannungen: dann hebt es dort nicht.

DER ERDWIDERSTAND:
Nach Wahl, vor dem Fuss bis zur Sohle, an einer glatten Wand, durch γ_M
geteilt und nur im Gleiten und im Grundbruch: er mindert T, höchstens bis
null -- er stützt, er schiebt nicht. Das Gelände
vorn liegt dafür um Δa tiefer, 10 % der Höhe der Mauer, höchstens 0.50 m
(SIA 267:2013, 12.4.2.1). Sein Moment zählt nicht, das ist die sichere
Seite.

VORZEICHEN:
N drückt nach unten, H schiebt nach vorn -- in der Herleitung T. M dreht um die Mitte der Sohle,
positiv, wo es die Pressung an der Vorderkante hebt.

EINHEITEN:
m, kN/m³, kN/m², kN/m, kNm/m, Winkel in Grad -- blanke Zahlen, wie beim
Erddruck (:mod:`opencivil.erddruck.wand`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from itertools import combinations
from typing import TYPE_CHECKING, Dict, Iterator, List, Optional, Sequence, Tuple

from opencivil.core.einheiten import groesstes
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl
from opencivil.erddruck import wand as erddruck
from opencivil.erddruck.wand import (
    GAMMA_ERDDRUCK, GAMMA_W, GAMMA_WASSER, MU, Erddruckart, Schicht, Wandreibung,
)
from opencivil.fundament.pressung import Pressung, sohlpressung
from opencivil.geotechnik import erddruck as regeln
from opencivil.stabwerk.system import Meldung
from opencivil.stuetzmauer import geometrie
from opencivil.stuetzmauer.geometrie import TOLERANZ, Form, Koerper, Winkelform

if TYPE_CHECKING:
    from opencivil.stuetzmauer.fugen import Fuge
    from opencivil.stuetzmauer.schnitte import Betonbefund


class Sohlfall(Wahl):
    """Mit welchen Beiwerten die Einwirkungen an der Sohle stehen -- siehe Dateikopf."""

    SUP = "sup", T("Gewicht ungünstig, γ_G,sup")
    INF = "inf", T("Gewicht günstig, γ_G,inf")
    KIPPEN = "kippen", T("Kippen, Typ 1")
    KERN = "kern", T("Gebrauch, für den Kern")
    SETZUNG = "setzung", T("Gebrauch, für die Setzung")

    @property
    def gebrauch(self) -> bool:
        return self in (Sohlfall.KERN, Sohlfall.SETZUNG)


#: Die Sohlfälle, die Grundbruch und Gleiten rechnen: massgebend ist der ungünstigere.
TRAGSICHERHEIT = (Sohlfall.SUP, Sohlfall.INF)

#: Die Sohlfälle, in denen eine veränderliche lotrechte Last nur zählt, wo sie die Ausmitte vergrössert.
NUR_WO_ES_SCHADET = (Sohlfall.KIPPEN, Sohlfall.KERN)


class Mauerdruck(Wahl):
    """Welcher Erddruck auf die Mauer wirkt -- die Arten des Erddrucks ohne den Erdwiderstand."""

    AKTIV = Erddruckart.AKTIV.value, Erddruckart.AKTIV.beschriftung, Erddruckart.AKTIV.erklaerung
    ERHOEHT = (Erddruckart.ERHOEHT.value, Erddruckart.ERHOEHT.beschriftung,
               Erddruckart.ERHOEHT.erklaerung)
    RUHE = Erddruckart.RUHE.value, Erddruckart.RUHE.beschriftung, Erddruckart.RUHE.erklaerung

    @property
    def art(self) -> Erddruckart:
        return Erddruckart(self.value)


@dataclass(frozen=True)
class Beiwerte:
    """Die Lastbeiwerte -- siehe Dateikopf."""

    gamma_G_sup: float = 1.35
    gamma_G_inf: float = 1.0
    gamma_G_kipp: float = 0.9
    gamma_Q: float = 1.5
    gamma_GQ: float = GAMMA_ERDDRUCK
    gamma_W: float = GAMMA_WASSER
    gamma_W_inf: float = 0.9
    gamma_W_kipp: float = 1.05
    gamma_M: float = regeln.GAMMA_M
    psi: float = 1.0


@dataclass(frozen=True)
class Kopflast:
    """Was an der Oberkante der Mauer wirkt, je Meter: N nach unten, H und M nach vorn."""

    N_G: float = 0.0
    H_G: float = 0.0
    M_G: float = 0.0
    N_Q: float = 0.0
    H_Q: float = 0.0
    M_Q: float = 0.0


@dataclass(frozen=True)
class Wasserstand:
    """Die Spiegel hinten und vorn, in m unter dem Gelände dort: hinten ab der Oberkante der Mauer."""

    t_w: float
    t_1: float
    gamma_w: float = GAMMA_W


@dataclass(frozen=True)
class Mauer:
    """Eine Stützmauer mit ihrem Boden, wie sie gerechnet wird."""

    form: Form
    t: float
    """Die Tiefe der Sohle unter dem Gelände vorn."""

    schichten: Tuple[Schicht, ...]
    """Von der Oberkante der Mauer nach unten, mindestens bis zur Sohle."""

    gamma_beton: float
    beta: float = 0.0
    q_G: float = 0.0
    q_Q: float = 0.0
    kopf: Kopflast = Kopflast()
    wasser: Optional[Wasserstand] = None
    druck: Mauerdruck = Mauerdruck.AKTIV
    """Der Erddruck der Standsicherheit."""

    druck_gebrauch: Mauerdruck = Mauerdruck.ERHOEHT
    """Der Erddruck für den Beton und den Gebrauch."""

    mu: float = MU
    erdwiderstand: bool = False
    sohle_undrainiert: bool = False
    """Ob der Boden unter der Sohle undrainiert trägt: dann zählen dort totale Spannungen."""

    beiwerte: Beiwerte = Beiwerte()

    @property
    def ueber_kopf(self) -> float:
        """Wie hoch das Gelände am Ende der Fussplatte über der Oberkante der Mauer liegt."""
        return self.form.l_H * math.tan(math.radians(self.beta))

    @property
    def spiegel_vorn(self) -> float:
        """Der Spiegel vorn ab der Oberkante der Mauer -- unendlich tief ohne Grundwasser."""
        return self.form.H - self.t + self.wasser.t_1 if self.wasser is not None else math.inf

    @property
    def spiegel_hinten(self) -> float:
        return self.wasser.t_w if self.wasser is not None else math.inf


# ===========================================================================
# Der Erddruck
# ===========================================================================


def ausschnitt(schichten: Sequence[Schicht], oben: float, unten: float) -> Tuple[Schicht, ...]:
    """Die Schichten zwischen zwei Tiefen ab der Oberkante der Mauer, auf ihr Stück gekürzt."""
    heraus, z = [], 0.0
    for s in schichten:
        a, b = max(z, oben), min(z + s.dicke, unten)
        z += s.dicke
        if b - a > TOLERANZ:
            heraus.append(replace(s, dicke=b - a))
    return tuple(heraus)


def druckwand(m: Mauer, druck: Mauerdruck) -> erddruck.Wand:
    """
    Worauf der Erddruck wirkt, von der Sohle bis zum Gelände: die Rückseite
    einer Schwergewichtsmauer, bei der Winkelstützmauer die gedachte Ebene am
    Ende der Fussplatte. Die oberste Schicht reicht dort um
    :attr:`Mauer.ueber_kopf` höher.
    """
    return _wand(m, druck, m.form.H, m.ueber_kopf, alpha=m.form.alpha,
                 im_boden=isinstance(m.form, Winkelform))


def rueckseite(m: Mauer) -> erddruck.Wand:
    """
    Die Rückseite der Wand einer Winkelstützmauer, von der Oberkante der Mauer
    bis zur Fussplatte, mit dem Erddruck für den Beton: dort beginnt das Gelände.
    """
    return _wand(m, m.druck_gebrauch, m.form.h_W, 0.0, alpha=0.0, im_boden=True)


def _wand(m: Mauer, druck: Mauerdruck, tiefe: float, dazu: float, *, alpha: float,
          im_boden: bool) -> erddruck.Wand:
    """Eine Wand des Erddrucks, von ``dazu`` über der Oberkante der Mauer bis in ``tiefe``."""
    schichten = ausschnitt(m.schichten, 0.0, tiefe)
    if schichten:
        schichten = (replace(schichten[0], dicke=schichten[0].dicke + dazu), *schichten[1:])
    b, w = m.beiwerte, m.wasser
    return erddruck.Wand(
        hoehe=tiefe + dazu, schichten=schichten, art=druck.art, alpha=alpha, beta=m.beta,
        im_boden=im_boden, mu=m.mu, q_staendig=m.q_G, q_veraenderlich=m.q_Q,
        grundwasser=None if w is None else w.t_w + dazu,
        gamma_w=GAMMA_W if w is None else w.gamma_w,
        gamma_erddruck=b.gamma_GQ, gamma_wasser=b.gamma_W)


def zuschlag(H: float) -> float:
    """Δa: um so viel tiefer liegt das Gelände vorn für den Erdwiderstand (SIA 267:2013, 12.4.2.1)."""
    return min(0.1 * H, 0.5)


def vor_dem_fuss(m: Mauer) -> Optional[erddruck.Wand]:
    """
    Der Boden vor dem Fuss als Wand des Erdwiderstands -- ``None``, wo er
    nicht zählt oder Δa ihn ganz wegnimmt.
    """
    da = zuschlag(m.form.H)
    if not m.erdwiderstand or m.t - da <= TOLERANZ:
        return None
    schichten = ausschnitt(m.schichten, m.form.H - m.t + da, m.form.H)
    w = m.wasser
    return erddruck.Wand(
        hoehe=m.t - da, schichten=schichten, art=Erddruckart.PASSIV,
        wandreibung=Wandreibung.GLATT, grundwasser=None if w is None else max(0.0, w.t_1 - da),
        gamma_w=GAMMA_W if w is None else w.gamma_w, gamma_m=m.beiwerte.gamma_M)


# ===========================================================================
# Die Einwirkungen
# ===========================================================================


class Gruppe(Wahl):
    """Was denselben Lastbeiwert trägt."""

    GEWICHT = "gewicht", T("Ständig, lotrecht")
    AUFLAST = "auflast", T("Veränderlich, lotrecht")
    KOPF_G = "kopf_g", T("Ständig am Kopf")
    KOPF_Q = "kopf_q", T("Veränderlich am Kopf")
    ERDDRUCK = "erddruck", T("Erddruck")
    ERDDRUCK_Q = "erddruck_q", T("Erddruck aus veränderlicher Auflast")
    WASSER = "wasser", T("Wasserdruck")
    AUFTRIEB = "auftrieb", T("Auftrieb")
    WIDERSTAND = "widerstand", T("Erdwiderstand")


@dataclass(frozen=True)
class Einwirkung:
    """Eine Einwirkung an der Sohle, charakteristisch -- Vorzeichen siehe Dateikopf."""

    gruppe: Gruppe
    name: str
    N: float = 0.0
    H: float = 0.0
    M: float = 0.0


@dataclass(frozen=True)
class Sohle:
    """Was ein Sohlfall an der Sohle gibt, je Meter."""

    fall: Sohlfall
    posten: Tuple[Tuple[Einwirkung, float], ...]
    """Je Einwirkung ihr Beiwert -- null, wo sie in diesem Fall nicht zählt."""

    N: float
    H: float
    M: float
    pressung: Optional[Pressung]
    """Die Pressung, eben, wo nötig mit klaffender Fuge -- ``None`` ohne Gleichgewicht."""

    @property
    def e(self) -> Optional[float]:
        """Die Ausmitte nach vorn, in m -- ``None`` ohne Druck."""
        return self.M / self.N if self.N > 0.0 else None


@dataclass
class Befund:
    """Was die Rechnung fand -- ohne Sohle, wo eine Meldung sie anhält."""

    mauer: Mauer
    meldungen: List[Meldung] = field(default_factory=list)
    """Was falsch ist, was fehlt und was zu bedenken ist -- jeder Satz einmal."""

    koerper: List[Koerper] = field(default_factory=list)
    einwirkungen_gebrauch: List[Einwirkung] = field(default_factory=list)
    """Was an der Sohle wirkt, mit dem Erddruck für den Beton und den Gebrauch."""

    erddruck: Optional[erddruck.Befund] = None
    erddruck_gebrauch: Optional[erddruck.Befund] = None
    widerstand: Optional[erddruck.Befund] = None
    sohlen: Dict[Sohlfall, Sohle] = field(default_factory=dict)
    K: Optional[float] = None
    """Die relative Steifigkeit der Fussplatte gegenüber dem Boden (Kap. 11.3)."""

    beton: Optional["Betonbefund"] = None
    """Was in Wand und Fussplatte einer Winkelstützmauer wirkt und widersteht (:mod:`.schnitte`)."""

    fugen: List["Fuge"] = field(default_factory=list)
    """Die Fugen, in denen eine Schwergewichtsmauer geschnitten ist (:mod:`.fugen`)."""

    @property
    def bereit(self) -> bool:
        return bool(self.sohlen)


def koerper(m: Mauer) -> List[Koerper]:
    """Was auf die Sohle drückt: der Beton und der Boden hinter und vor der Wand."""
    return [*m.form.beton(m.gamma_beton),
            *geometrie.boden_hinten(m.form, m.schichten, m.beta, m.spiegel_hinten),
            *geometrie.boden_vorn(m.form, m.schichten, m.t, m.spiegel_vorn)]


def einwirkungen(m: Mauer, b: Befund, druck: erddruck.Befund) -> List[Einwirkung]:
    """Alles, was auf die Mauer wirkt, charakteristisch, mit dem Erddruck ``druck``."""
    form, mitte = m.form, m.form.B / 2.0

    def lotrecht(gruppe: Gruppe, name: str, N: float, x: float) -> Einwirkung:
        return Einwirkung(gruppe, name, N=N, M=N * (mitte - x))

    alle = [lotrecht(Gruppe.GEWICHT, k.name, k.G, k.x) for k in b.koerper]
    x_H = form.x_R + form.l_H / 2.0
    alle += [lotrecht(Gruppe.GEWICHT, T("Ständige Auflast auf der Fussplatte"),
                      m.q_G * form.l_H, x_H),
             lotrecht(Gruppe.AUFLAST, T("Veränderliche Auflast auf der Fussplatte"),
                      m.q_Q * form.l_H, x_H),
             lotrecht(Gruppe.GEWICHT, T("Ständige Normalkraft am Kopf"), m.kopf.N_G,
                      form.x_kopf),
             lotrecht(Gruppe.AUFLAST, T("Veränderliche Normalkraft am Kopf"), m.kopf.N_Q,
                      form.x_kopf),
             Einwirkung(Gruppe.KOPF_G, T("Ständige Kraft und Moment am Kopf"), H=m.kopf.H_G,
                        M=m.kopf.H_G * form.H + m.kopf.M_G),
             Einwirkung(Gruppe.KOPF_Q, T("Veränderliche Kraft und Moment am Kopf"), H=m.kopf.H_Q,
                        M=m.kopf.H_Q * form.H + m.kopf.M_Q)]
    k = druck.charakteristisch
    fuss = druck.wand.hoehe
    for gruppe, name, r in ((Gruppe.ERDDRUCK, T("Erddruck aus Boden und ständiger Auflast"),
                             k.boden),
                            (Gruppe.ERDDRUCK_Q, T("Erddruck aus veränderlicher Auflast"),
                             k.auflast),
                            (Gruppe.WASSER, T("Wasserdruck hinten"), k.wasser)):
        hebel = fuss - r.z_h if r.z_h is not None else 0.0
        x = form.druckflaeche(r.z_v - m.ueber_kopf) if r.z_v is not None else mitte
        alle.append(Einwirkung(gruppe, name, N=r.v, H=r.h, M=r.h * hebel + r.v * (mitte - x)))
    if m.wasser is not None:
        alle += _wasser_vorn_und_unten(m)
    if b.widerstand is not None:
        alle.append(Einwirkung(Gruppe.WIDERSTAND, T("Erdwiderstand vor dem Fuss, R_d"),
                               H=-b.widerstand.bemessung.boden.h))
    return [e for e in alle if (e.N, e.H, e.M) != (0.0, 0.0, 0.0)]


def _wasser_vorn_und_unten(m: Mauer) -> List[Einwirkung]:
    """Der Wasserdruck vorn, und der Auftrieb zwischen beiden Spiegeln geradlinig."""
    gamma_w, B = m.wasser.gamma_w, m.form.B
    h_v = max(0.0, m.t - m.wasser.t_1)
    h_h = max(0.0, m.form.H - m.wasser.t_w)
    W = 0.5 * gamma_w * h_v ** 2
    U = 0.5 * gamma_w * (h_v + h_h) * B
    x_U = B * (h_v + 2.0 * h_h) / (3.0 * (h_v + h_h)) if h_v + h_h > 0.0 else 0.0
    return [Einwirkung(Gruppe.WASSER, T("Wasserdruck vorn"), H=-W, M=-W * h_v / 3.0),
            Einwirkung(Gruppe.AUFTRIEB, T("Auftrieb unter der Sohle"), N=-U,
                       M=-U * (B / 2.0 - x_U))]


def beiwert(m: Mauer, fall: Sohlfall, gruppe: Gruppe) -> float:
    """Der Beiwert einer Gruppe im Sohlfall -- null, wo sie nicht zählt. Siehe Dateikopf."""
    b, G, F = m.beiwerte, Gruppe, Sohlfall
    if fall.gebrauch:
        return {G.AUFLAST: b.psi, G.KOPF_Q: b.psi, G.ERDDRUCK_Q: b.psi,
                G.WIDERSTAND: 0.0}.get(gruppe, 1.0)
    kippen = fall is F.KIPPEN
    if gruppe is G.AUFTRIEB:
        if kippen:
            return b.gamma_W_kipp
        if m.sohle_undrainiert:
            return 0.0
        return b.gamma_W_inf if fall is F.SUP else b.gamma_W
    return {
        G.GEWICHT: {F.SUP: b.gamma_G_sup, F.INF: b.gamma_G_inf, F.KIPPEN: b.gamma_G_kipp}[fall],
        G.AUFLAST: 0.0 if fall is F.INF else b.gamma_Q,
        G.KOPF_G: b.gamma_G_sup, G.KOPF_Q: b.gamma_Q,
        G.ERDDRUCK: b.gamma_GQ, G.ERDDRUCK_Q: b.gamma_GQ,
        G.WASSER: b.gamma_W_kipp if kippen else b.gamma_W,
        G.WIDERSTAND: 0.0 if kippen else 1.0,
    }[gruppe]


#: Einwirkungen, je mit ihrem Beiwert.
Posten = Sequence[Tuple[Einwirkung, float]]


def auswahlen(posten: Posten) -> Iterator[Tuple[int, ...]]:
    """Jede Auswahl der veränderlichen lotrechten Lasten, die leere zuerst."""
    stellen = [i for i, (e, gamma) in enumerate(posten)
               if e.gruppe is Gruppe.AUFLAST and gamma > 0.0]
    for n in range(len(stellen) + 1):
        yield from combinations(stellen, n)


def nur(posten: Posten, auswahl: Tuple[int, ...]) -> List[Tuple[Einwirkung, float]]:
    """Die Posten, von den veränderlichen lotrechten Lasten nur die der Auswahl."""
    return [(e, gamma if e.gruppe is not Gruppe.AUFLAST or i in auswahl else 0.0)
            for i, (e, gamma) in enumerate(posten)]


def _summe(was: str, posten: Posten) -> float:
    return sum(gamma * getattr(e, was) for e, gamma in posten)


def sohle(m: Mauer, fall: Sohlfall, alle: Sequence[Einwirkung]) -> Sohle:
    """Die Summe eines Sohlfalls an der Sohle, mit ihrer Pressung -- siehe Dateikopf."""
    posten = [(e, beiwert(m, fall, e.gruppe)) for e in alle]
    if fall in NUR_WO_ES_SCHADET:
        def ausmitte(auswahl: Tuple[int, ...]) -> float:
            mit = nur(posten, auswahl)
            N = _summe("N", mit)
            return abs(_summe("M", mit)) / N if N > 0.0 else math.inf

        posten = nur(posten, groesstes(auswahlen(posten), ausmitte))
    schub = _summe("H", [(e, gamma) for e, gamma in posten if e.gruppe is not Gruppe.WIDERSTAND])
    posten = [(e, gamma * min(1.0, max(0.0, schub) / -e.H) if e.gruppe is Gruppe.WIDERSTAND
               else gamma) for e, gamma in posten]
    return summe_an_der_sohle(m, fall, posten)


def summe_an_der_sohle(m: Mauer, fall: Sohlfall, posten: Posten) -> Sohle:
    """N, H und M der Posten mit ihren Beiwerten, und die Pressung daraus."""
    N, H, M = (_summe(was, posten) for was in ("N", "H", "M"))
    return Sohle(fall, tuple(posten), N, H, M,
                 sohlpressung(1e3 * N, 1e3 * M, 0.0, m.form.B, 1.0))


# ===========================================================================
# Die Fälle im Beton
# ===========================================================================


@dataclass(frozen=True)
class Betonfall:
    """Mit welchen Beiwerten der Beton gerechnet wird, und die Summe an der Sohle oder in der Fuge."""

    sohle: Sohle
    dazu: Tuple[str, ...]
    """Welche veränderlichen lotrechten Lasten zählen."""

    @property
    def name(self) -> str:
        fall = self.sohle.fall.beschriftung
        if not self.dazu:
            return T("{fall}, ohne veränderliche lotrechte Last", fall=fall)
        return T("{fall}, mit: {lasten}", fall=fall, lasten=verbunden(self.dazu, ", "))

    def gamma(self, gruppe: Gruppe, name: str = "") -> float:
        """Der Beiwert einer Gruppe -- bei den veränderlichen lotrechten Lasten der Last ``name``."""
        for e, gamma in self.sohle.posten:
            if e.gruppe is gruppe and (not name or e.name == name):
                return gamma
        return 0.0


def betonfaelle(m: Mauer, einwirkungen: Sequence[Einwirkung]) -> Tuple[Betonfall, ...]:
    """
    Das Gewicht ungünstig und günstig, je mit jeder Auswahl der
    veränderlichen lotrechten Lasten. Der Erdwiderstand zählt in keinem.
    """
    alle = [e for e in einwirkungen if e.gruppe is not Gruppe.WIDERSTAND]
    faelle: List[Betonfall] = []
    for fall in TRAGSICHERHEIT:
        posten = [(e, m.beiwerte.gamma_Q if e.gruppe is Gruppe.AUFLAST
                   else beiwert(m, fall, e.gruppe)) for e in alle]
        faelle += [Betonfall(summe_an_der_sohle(m, fall, nur(posten, auswahl)),
                             tuple(alle[i].name for i in auswahl))
                   for auswahl in auswahlen(posten)]
    return tuple(faelle)


# ===========================================================================
# Die Rechnung
# ===========================================================================


def pruefen(m: Mauer) -> List[Meldung]:
    """Was an der Mauer nicht stimmt oder fehlt, bevor ihr Erddruck gerechnet wird."""
    meldungen = [Meldung(satz) for satz in geometrie.pruefen(m.form, m.t)]
    fehlt = geometrie.ohne_boden([s.dicke for s in m.schichten], m.form.H)
    if fehlt is not None:
        meldungen.append(Meldung(T("{satz}.", satz=fehlt), fehler=False, unfertig=True))
    w = m.wasser
    if w is not None and m.form.H - w.t_w < m.t - w.t_1 - TOLERANZ:
        meldungen.append(Meldung(T("Das Grundwasser steht vorn höher als hinten: der Wasserdruck "
                                   "vorn stützt die Mauer."), fehler=False))
    return meldungen


def rechne(m: Mauer, falsch: Sequence[str] = ()) -> Befund:
    """
    Die Mauer gerechnet -- siehe Dateikopf. Was sie anhält, steht im Befund,
    auch was sonst ``falsch`` ist, etwa an ihrer Bewehrung.
    """
    b = Befund(m, meldungen=[*pruefen(m), *map(Meldung, falsch)])
    if any(meldung.haelt_an for meldung in b.meldungen):
        return b
    b.erddruck = erddruck.rechne(druckwand(m, m.druck))
    b.erddruck_gebrauch = (b.erddruck if m.druck_gebrauch is m.druck
                           else erddruck.rechne(druckwand(m, m.druck_gebrauch)))
    vorn = vor_dem_fuss(m)
    b.widerstand = None if vorn is None else erddruck.rechne(vorn)
    for druck in (b.erddruck, b.erddruck_gebrauch, b.widerstand):
        for meldung in druck.meldungen if druck is not None else ():
            if meldung not in b.meldungen:
                b.meldungen.append(meldung)
    if any(meldung.haelt_an for meldung in b.meldungen):
        return b
    b.koerper = koerper(m)
    stand = einwirkungen(m, b, b.erddruck)
    b.einwirkungen_gebrauch = einwirkungen(m, b, b.erddruck_gebrauch)
    b.sohlen = {fall: sohle(m, fall, b.einwirkungen_gebrauch if fall.gebrauch else stand)
                for fall in Sohlfall}
    return b
