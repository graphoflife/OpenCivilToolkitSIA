"""
opencivil/boeschung/verfahren.py -- wie sicher ein Gleitkörper ist: nach Fellenius, Bishop oder Janbu.

VERANTWORTUNG:
Der Faktor F, durch den sich die Festigkeit des Bodens noch teilen liesse,
bis der Gleitkörper rutscht (:func:`sicherheit`) -- für einen Gleitkreis
nach der schwedischen Methode von Fellenius (Kap. 9.1.3 des Buches) oder
nach dem vereinfachten Verfahren von Bishop (Kap. 9.1.5), für ein
Gleitpolygon nach dem vereinfachten Verfahren von Janbu (Kap. 9.1.6); dazu
die Festigkeit, mit der sie rechnen (:func:`festigkeit`), die Lasten auf
den Lamellen im Lastfall (:func:`lasten`) und die Zahlen des Nachweises
(:data:`VORGABEN`), in der Maske die Kachel «Nachweis».

DIE LASTEN UND WAS WÄNDE UND ANKER HALTEN:
V steht in allen Formeln für alles, was auf einer Lamelle lastet: das
Wasser über dem Gelände, die ständigen Lasten und die veränderlichen
γ_Q-fach -- γ_Q = 0 im Lastfall ohne sie (:class:`Teilfaktoren`). Was
Wände und Anker halten, ΔR_d (:mod:`~opencivil.boeschung.halt`), zieht sich
von E ab: F = Σ R_i / (E − ΔR_d). Halten sie allein, was den Körper
treibt, ist F unbeschränkt.

FELLENIUS:
F = Σ [c · Δl + ((G + V) · cos α − u · Δl) · tan φ] / E mit Δl = Δx / cos α:
die Kräfte zwischen den Lamellen zählen nicht.

BISHOP:
F = Σ Z / m_α / E mit Z = c · Δx + (G + V − u · Δx) · tan φ und
m_α = cos α · (1 + tan φ · tan α / F): die lotrechten Kräfte zwischen den
Lamellen heben sich auf. F steht auf beiden Seiten; die Rechnung beginnt
mit dem F nach Fellenius und setzt das neue ein, bis es sich um weniger als
0.0001 ändert (nach Vorgabe, nicht nachgeschlagen).

In beiden ist E = Σ (G + V) · sin α + Σ H · a / R die Summe der Kräfte, die
den Körper längs der Gleitfläche treiben, mit dem Wasser, das an seinen
Enden drückt (:class:`~opencivil.boeschung.lamellen.Wasserdruck`), a sein
Hebelarm um den Mittelpunkt: das Gleichgewicht der Momente um ihn -- im
Erdbeben dazu Σ A · a / R, siehe unten.

JANBU:
F = Σ Z / n_α / E mit n_α = cos² α · (1 + tan φ · tan α / F) = cos α · m_α
und E = Σ (G + V) · tan α + Σ H: das Gleichgewicht der waagrechten Kräfte,
ohne Drehung -- für Gleitflächen, die kein Kreis sind. Die Rechnung beginnt
mit n_α = 1 und setzt ein wie bei Bishop; so rechnet auch das Beispiel des
Buchs in Tabelle 14.24. Den Korrekturfaktor f_0 nach Bild 9.1.16, mit dem
das Buch abschätzt, was das Verfahren vernachlässigt, setzt das Werkzeug
nicht ein -- nach Vorgabe, nicht nachgeschlagen: er hebt F um einige
Prozent, ohne ihn liegt F auf der sicheren Seite.

WO DIE FORMELN AN GRENZEN STOSSEN -- nach Vorgabe, nicht nachgeschlagen:

- Drückt das Porenwasser stärker, als die Lamelle auf die Gleitfläche
  drückt, zählt dort keine Reibung: die wirksame Normalkraft ist nie
  kleiner als null.
- Wo die Gleitfläche am Fuss ansteigt, kann m_α gegen null gehen, und eine
  einzelne Lamelle trüge rechnerisch beliebig viel -- das Buch warnt davor
  (Kap. 9.1.7). Dort zählt m_α mindestens 0.2 (:data:`TEILER_MIN`), auf der
  sicheren Seite; nach Janbu ebenso n_α, das dort mit cos α noch schneller
  fällt.
- Wo die Gleitfläche oben steil abfällt, geht nach Janbu n_α ebenso gegen
  null, und in einem Boden mit Kohäsion trüge eine leichte Lamelle
  rechnerisch beliebig viel: ihre Normalkraft N = (G + V − T · sin α) / cos α
  wäre ein Zug. Den hält der Boden nicht. Fällt n_α dort unter 0.2, hält die
  Lamelle darum höchstens, was ihr Gewicht an der Gleitfläche trägt,
  T = (G + V) / sin α mit N = 0: R_i ist höchstens F · (G + V) /
  (sin α · cos α). Wo n_α grösser bleibt, rechnet Janbu wie im Buch -- ein
  Keil auf einer Ebene bleibt so genau im Gleichgewicht. Bishop braucht die
  Grenze nicht: sein m_α bleibt oben grösser als cos α, R_i also beschränkt.

IM ERDBEBEN:
Jede Lamelle trägt waagrecht die Ersatzkraft A, in der Richtung, in die der
Körper rutscht: k_h mal ihr Boden, ihre ständigen Lasten und die
veränderlichen ψ_2-fach, ohne das Wasser über dem Gelände
(:mod:`~opencivil.boeschung.erdbeben`). Was A treibt, zählt wie jede Kraft
am Gleitkörper (:meth:`~opencivil.boeschung.lamellen.Gleitkoerper.treibt`):
beim Kreis ihr Moment um den Mittelpunkt durch R -- der Boden greift in
seinem Schwerpunkt an, die Lasten am Gelände --, nach Janbu A selbst. Nach
Fellenius mindert A die Normalkraft um A · sin α; Bishop und Janbu rechnen
die Normalkraft aus dem lotrechten Gleichgewicht der Lamelle, in dem A nicht
vorkommt.

DIE FESTIGKEIT:
Drainiert c = c'_k / γ_c und tan φ = tan φ'_k / γ_φ, undrainiert c = s_u,k / γ_cu
und φ = 0 -- mit den Partialfaktoren der Tabelle 1 (SIA 267:2013, 5.3.2.2)
die Bemessungswerte, mit 1.0 die charakteristischen (:data:`CHARAKTERISTISCH`).
Undrainiert gelten totale Spannungen: das Porenwasser wirkt dort nicht.

EINHEITEN:
Kräfte in kN je m Böschung, Drücke in kPa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import List, Optional, Tuple

from opencivil.boeschung.lamellen import Gleitkoerper, Lamelle
from opencivil.boeschung.modell import Boden, Boeschungsart
from opencivil.core.einheiten import EINHEITSLOS
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.geotechnik.verhalten import Verhalten

#: Wo die Partialfaktoren des Bodens stehen.
TABELLE_1 = "SIA 267:2013, 5.3.2.2, Tabelle 1"

#: Der Nachweis des Geländebruchs, im Grenzzustand Typ 3.
REFERENZ_GL_19 = "SIA 267:2013, 5.2.1, 5.4.4.1, Gl. (19)"

#: Der Widerstandsbeiwert des Geländebruchs, und wie man ihn wählt.
REFERENZ_GAMMA_R = "SIA 267:2013, 5.4.4.2, Gl. (20); 5.3.5.4"

#: Der Lastbeiwert der veränderlichen Lasten im Grenzzustand Typ 3.
REFERENZ_GAMMA_Q = "SIA 260:2013, 4.4.3.4, Tabelle 1"

#: Wo der Teiler darunter fiele, stösst die Formel an ihre Grenze: m_α nach Bishop, n_α nach Janbu -- siehe Dateikopf.
TEILER_MIN = 0.2

#: Wie genau Bishop und Janbu F suchen, und wie oft sie höchstens neu einsetzen.
GENAUIGKEIT = 1e-4
HOECHSTENS = 100

#: Unter diesem Betrag in kN/m treibt nichts.
NULL = 1e-9


class Lamellenverfahren(Wahl):
    """Wie die Sicherheit eines Gleitkörpers gerechnet wird -- siehe Dateikopf."""

    BISHOP = "bishop"
    FELLENIUS = "fellenius"
    JANBU = "janbu"

    @property
    def beschriftung(self) -> str:
        return {Lamellenverfahren.BISHOP: T("Bishop"), Lamellenverfahren.FELLENIUS: T("Fellenius"),
                Lamellenverfahren.JANBU: T("Janbu")}[self]

    @property
    def erklaerung(self) -> str:
        return {
            Lamellenverfahren.BISHOP: T("Vereinfacht nach Bishop: die Lamellen stützen einander "
                                        "waagrecht – meist genauer, F etwas grösser"),
            Lamellenverfahren.FELLENIUS: T("Schwedische Methode: jede Lamelle für sich, ohne "
                                           "Kräfte zwischen ihnen – einfacher, F meist etwas "
                                           "kleiner"),
            Lamellenverfahren.JANBU: T("Vereinfacht nach Janbu: der Körper gleitet, ohne zu "
                                       "drehen, die Lamellen stützen einander waagrecht – für "
                                       "Gleitpolygone"),
        }[self]

    @property
    def anderes(self) -> "Lamellenverfahren":
        """Das andere Verfahren für einen Gleitkreis -- zum Vergleich; nur Bishop und Fellenius haben eines."""
        return {Lamellenverfahren.BISHOP: Lamellenverfahren.FELLENIUS,
                Lamellenverfahren.FELLENIUS: Lamellenverfahren.BISHOP}[self]


#: Wie ein Gleitkreis gerechnet wird -- die Wahl der Kachel «Nachweis». Ein Gleitpolygon rechnet nach Janbu.
KREISVERFAHREN = (Lamellenverfahren.BISHOP, Lamellenverfahren.FELLENIUS)


#: Die Zahlen des Nachweises, in der Maske die Kachel «Nachweis», in der Herleitung ein Kasten --
#: γ_Q nur in der gezeichneten Böschung: die unendlich lange hat keine Lasten.
VORGABEN = (Gruppe(T("Nachweis"), lambda art: (
    Feld("gamma_phi", r"\gamma_{\varphi}", EINHEITSLOS, T("Partialfaktor des Reibungswinkels"), 2,
         TABELLE_1, beschriftung=T("Partialfaktor tan φ'"), schritt=0.05,
         hinweis=T("teilt tan φ'_k der drainierten Schichten")),
    Feld("gamma_c", r"\gamma_c", EINHEITSLOS, T("Partialfaktor der Kohäsion"), 2, TABELLE_1,
         beschriftung=T("Partialfaktor c'"), schritt=0.05,
         hinweis=T("teilt c'_k der drainierten Schichten")),
    Feld("gamma_cu", r"\gamma_{cu}", EINHEITSLOS, T("Partialfaktor der undrainierten "
                                                    "Scherfestigkeit"),
         2, TABELLE_1, beschriftung=T("Partialfaktor s_u"), schritt=0.05,
         hinweis=T("teilt s_u,k der undrainierten Schichten")),
    *((Feld("gamma_Q", r"\gamma_Q", EINHEITSLOS, T("Lastbeiwert der veränderlichen Lasten"), 2,
            REFERENZ_GAMMA_Q, beschriftung=T("Lastbeiwert veränderlich"), schritt=0.05,
            hinweis=T("vervielfacht die veränderlichen Lasten; jeder Gleitkörper rechnet auch "
                      "ohne sie, und das kleinere F zählt")),
       ) if art is Boeschungsart.BELIEBIG else ()),
    Feld("gamma_R", r"\gamma_R", EINHEITSLOS, T("Widerstandsbeiwert des Geländebruchs"), 2,
         REFERENZ_GAMMA_R, beschriftung=T("Widerstandsbeiwert"), schritt=0.05,
         hinweis=T("in der Regel 1.0 bis 1.2 – gegen 1.2, wo das Modell den Bruch nur grob trifft"
                   " oder auf die Festigkeit empfindlich reagiert")),
), nach=("art",)),)


@dataclass(frozen=True)
class Teilfaktoren:
    """
    Womit ein Lastfall rechnet: womit die Festigkeit des Bodens geteilt und
    die veränderlichen Lasten vervielfacht werden -- 1.0: charakteristisch
    --, und im Erdbeben k_h.
    """

    gamma_phi: float = 1.0
    gamma_c: float = 1.0
    gamma_cu: float = 1.0
    gamma_Q: float = 1.0
    """Womit die veränderlichen Lasten zählen: γ_Q, im Erdbeben ψ_2 -- 0 im Lastfall ohne sie."""

    k_h: float = 0.0
    """Der Beiwert der Ersatzkraft des Erdbebens, waagrecht -- 0 ausser im Erdbeben."""

    @property
    def erdbeben(self) -> bool:
        """Ob es ein Lastfall des Erdbebens ist."""
        return self.k_h > 0.0

    def charakteristisch(self) -> "Teilfaktoren":
        """
        Derselbe Lastfall mit der charakteristischen Festigkeit -- die
        veränderlichen Lasten 1.0-fach, wo sie γ_Q-fach zählen; im Erdbeben
        bleiben ψ_2 und k_h, wie sie sind.
        """
        if self.erdbeben:
            return replace(self, gamma_phi=1.0, gamma_c=1.0, gamma_cu=1.0)
        return replace(CHARAKTERISTISCH, gamma_Q=1.0 if self.gamma_Q > 0.0 else 0.0)


#: Die charakteristische Festigkeit, mit den veränderlichen Lasten 1.0-fach.
CHARAKTERISTISCH = Teilfaktoren()


def festigkeit(boden: Boden, f: Teilfaktoren) -> Tuple[float, float]:
    """c in kPa und tan φ, mit denen eine Lamelle trägt -- siehe Dateikopf."""
    if boden.verhalten is Verhalten.UNDRAINIERT:
        return boden.s_u / f.gamma_cu, 0.0
    return boden.c_k / f.gamma_c, math.tan(math.radians(boden.phi_k)) / f.gamma_phi


@dataclass(frozen=True)
class Anteil:
    """Was eine Lamelle zum Widerstand beiträgt."""

    c: float
    """Die Kohäsion an ihrer Sohle, in kPa -- undrainiert s_u."""

    tan_phi: float
    teiler: Optional[float]
    """Durch was ihr Z geteilt ist: bei Bishop m_α, bei Janbu n_α, wie es zählt -- bei Fellenius None."""

    R: float
    """Ihr Widerstand längs der Gleitfläche, in kN/m -- nach Janbu waagrecht."""

    begrenzt: bool = False
    """Ob der Teiler auf :data:`TEILER_MIN` gehoben ist."""

    ohne_reibung: bool = False
    """Ob das Porenwasser die Normalkraft aufhebt: es zählt keine Reibung."""

    zieht: bool = False
    """Ob sie rechnerisch an der Gleitfläche zöge: R ist auf das gesenkt, was ihr Gewicht hält."""


@dataclass(frozen=True)
class Sicherheit:
    """Wie sicher ein Gleitkörper ist, nach einem Verfahren und mit einer Festigkeit."""

    verfahren: Lamellenverfahren
    F: float
    """Durch wie viel sich die Festigkeit noch teilen liesse -- ∞, wo nichts treibt."""

    E: float
    """
    Was den Körper treibt, in kN/m: Σ (G + V) · sin α + Σ H · a / R, nach
    Janbu Σ (G + V) · tan α + Σ H, im Erdbeben dazu, was A treibt -- ohne
    was Wände und Anker halten.
    """

    R: float
    """
    Was ihn hält, Σ der Widerstände der Lamellen, in kN/m -- bei Bishop und
    Janbu mit dem gefundenen F: F · (E − ΔR_d).
    """

    anteile: Tuple[Anteil, ...]
    schritte: Tuple[float, ...] = ()
    """
    Bei Bishop und Janbu F nach jedem Einsetzen, mit dem F zuerst, mit dem
    sie beginnen: nach Fellenius, mit n_α = 1.
    """

    gefunden: bool = True
    """Ob Bishop oder Janbu sein F gefunden hat, ehe :data:`HOECHSTENS` erreicht war."""

    faktoren: Teilfaktoren = CHARAKTERISTISCH
    """Womit gerechnet ist: die Festigkeit und der Lastfall -- γ_Q = 0 ohne die veränderlichen Lasten."""

    halt: float = 0.0
    """Was Wände und Anker halten, ΔR_d, in kN/m."""

    @property
    def treibt(self) -> bool:
        return self.E > NULL

    @property
    def gehalten(self) -> bool:
        """Ob Wände und Anker allein halten, was ihn treibt -- F ist dann unbeschränkt."""
        return self.treibt and self.E - self.halt <= NULL


def lasten(k: Gleitkoerper, f: Teilfaktoren) -> List[float]:
    """Was auf jeder Lamelle lotrecht lastet, in kN/m: G + V + γ_Q · Q."""
    return [l.G + l.V + f.gamma_Q * l.Q for l in k.lamellen]


def erdbebenkraefte(k: Gleitkoerper, f: Teilfaktoren) -> List[Tuple[float, float]]:
    """
    Je Lamelle die Ersatzkraft des Erdbebens A und was sie den Körper
    treibt, beides in kN/m -- siehe Dateikopf; ohne Erdbeben je null.
    """
    if not f.erdbeben:
        return [(0.0, 0.0)] * len(k.lamellen)
    kraefte = []
    for l in k.lamellen:
        boden, lasten = f.k_h * l.G, f.k_h * (l.V - l.wasser + f.gamma_Q * l.Q)
        treibt = (k.treibt((l.x, l.y + l.schwerpunkt * l.h), (k.richtung * boden, 0.0))
                  + k.treibt((l.x, l.y + l.h), (k.richtung * lasten, 0.0)))
        kraefte.append((boden + lasten, treibt))
    return kraefte


def treibend(k: Gleitkoerper, verfahren: Lamellenverfahren,
             f: Teilfaktoren = CHARAKTERISTISCH) -> float:
    """
    Was den Körper treibt, in kN/m, im Lastfall ``f`` -- siehe Dateikopf:
    nach Janbu waagrecht, sonst um den Mittelpunkt seines Kreises.
    """
    return _treibend(k, lasten(k, f), erdbebenkraefte(k, f), verfahren)


def _treibend(k: Gleitkoerper, W: List[float], beben: List[Tuple[float, float]],
              verfahren: Lamellenverfahren) -> float:
    """
    Wie :func:`treibend`, mit den Lasten ``W`` und den Kräften des Erdbebens
    ``beben`` je Lamelle; das Wasser an den Enden, wie der Körper es sieht.
    """
    winkel = math.tan if verfahren is Lamellenverfahren.JANBU else math.sin
    return (sum(w * winkel(l.alpha) for w, l in zip(W, k.lamellen))
            + sum(k.treibt(d.ort, d.kraft) for d in k.wasserdruecke)
            + sum(t for _, t in beben))


def sicherheit(k: Gleitkoerper, verfahren: Lamellenverfahren, f: Teilfaktoren,
               halt: float = 0.0) -> Sicherheit:
    """
    Wie sicher der Gleitkörper ``k`` ist, nach ``verfahren`` im Lastfall
    ``f`` -- mit ``halt``, was Wände und Anker halten, ΔR_d in kN/m.
    """
    W, beben = lasten(k, f), erdbebenkraefte(k, f)
    A = [a for a, _ in beben]
    E = _treibend(k, W, beben, verfahren)
    werte = [festigkeit(l.schicht.boden, f) for l in k.lamellen]
    if E - halt <= NULL:
        # Nichts treibt, oder Wände und Anker halten allein: F ist unbeschränkt -- bei
        # Bishop gilt sein Grenzwert m_α = cos α, bei Janbu n_α = cos² α.
        anteile = _anteile(k, werte, W, A, verfahren, math.inf)
        return Sicherheit(verfahren, math.inf, E, sum(a.R for a in anteile), anteile,
                          faktoren=f, halt=halt)
    F, benutzt, schritte, gefunden = _gesucht(k, werte, W, A, verfahren, E - halt)
    # Die Anteile mit dem F, aus dem zuletzt eingesetzt wurde: ihre Summe ist F · (E − ΔR_d).
    anteile = _anteile(k, werte, W, A, verfahren, benutzt)
    return Sicherheit(verfahren, F, E, sum(a.R for a in anteile), anteile, schritte, gefunden,
                      faktoren=f, halt=halt)


def zahl(k: Gleitkoerper, verfahren: Lamellenverfahren, f: Teilfaktoren, halt: float = 0.0) -> float:
    """
    Nur F des Gleitkörpers ``k``, wie :func:`sicherheit` es findet -- ohne
    die Anteile der Lamellen: so rechnet die Suche Tausende von Kreisen.
    """
    W, beben = lasten(k, f), erdbebenkraefte(k, f)
    netto = _treibend(k, W, beben, verfahren) - halt
    if netto <= NULL:
        return math.inf
    werte = [festigkeit(l.schicht.boden, f) for l in k.lamellen]
    return _gesucht(k, werte, W, [a for a, _ in beben], verfahren, netto)[0]


def _gesucht(k: Gleitkoerper, werte: List[Tuple[float, float]], W: List[float], A: List[float],
             verfahren: Lamellenverfahren, E: float) -> Tuple[float, float, Tuple[float, ...], bool]:
    """
    F, wie das Verfahren es findet: nach Fellenius auf einmal, nach Bishop
    ab dem F nach Fellenius Schritt um Schritt, nach Janbu ab n_α = 1 --
    dazu das F, mit dem zuletzt eingesetzt wurde, die Folge der Schritte und
    ob das Verfahren fertig wurde. ``E`` ist, was treibt, ohne was Wände und
    Anker halten: E − ΔR_d; ``A`` je Lamelle die Kraft des Erdbebens.
    """
    paare = list(zip(k.lamellen, W, werte))
    if verfahren is Lamellenverfahren.JANBU:
        F = sum(_zaehler(l, w, c, tan_phi)[0] for l, w, (c, tan_phi) in paare) / E
    else:
        F = sum(_fellenius(l, w, a, c, tan_phi)[0] for (l, w, (c, tan_phi)), a in zip(paare, A)) / E
        if verfahren is Lamellenverfahren.FELLENIUS:
            return F, F, (), True
    lamelle = _janbu if verfahren is Lamellenverfahren.JANBU else _bishop
    schritte, gefunden, benutzt = [F], False, F
    for _ in range(HOECHSTENS):
        benutzt = max(F, 1e-3)
        neu = sum(lamelle(l, w, c, tan_phi, benutzt)[0] for l, w, (c, tan_phi) in paare) / E
        schritte.append(neu)
        gefunden = abs(neu - F) < GENAUIGKEIT
        F = neu
        if gefunden:
            break
    return F, benutzt, tuple(schritte), gefunden


def _anteile(k: Gleitkoerper, werte: List[Tuple[float, float]], W: List[float], A: List[float],
             verfahren: Lamellenverfahren, F: float) -> Tuple[Anteil, ...]:
    """
    Was jede Lamelle beiträgt, mit den Lasten ``W`` und, nach Fellenius, der
    Kraft des Erdbebens ``A`` -- nach Bishop und Janbu mit ``F`` in m_α und n_α.
    """
    if verfahren is Lamellenverfahren.FELLENIUS:
        return tuple(Anteil(c, tan_phi, None, R, ohne_reibung=ohne)
                     for l, w, a, (c, tan_phi) in zip(k.lamellen, W, A, werte)
                     for R, ohne in (_fellenius(l, w, a, c, tan_phi),))
    lamelle = _janbu if verfahren is Lamellenverfahren.JANBU else _bishop
    return tuple(Anteil(c, tan_phi, teiler, R, begrenzt, ohne, zieht)
                 for l, w, (c, tan_phi) in zip(k.lamellen, W, werte)
                 for R, teiler, begrenzt, ohne, zieht in (lamelle(l, w, c, tan_phi, F),))


def _fellenius(l: Lamelle, W: float, A: float, c: float, tan_phi: float) -> Tuple[float, bool]:
    """
    Der Widerstand einer Lamelle nach Fellenius, mit ``W`` = G + V auf ihr
    und der Kraft des Erdbebens ``A``, und ob das Porenwasser die Reibung
    aufhebt.
    """
    dl = l.b / math.cos(l.alpha)
    normal = W * math.cos(l.alpha) - A * math.sin(l.alpha) - l.u * dl
    return c * dl + max(0.0, normal) * tan_phi, tan_phi > 0.0 and normal < 0.0


def _zaehler(l: Lamelle, W: float, c: float, tan_phi: float) -> Tuple[float, bool]:
    """
    Z = c · Δx + (G + V − u · Δx) · tan φ einer Lamelle, mit ``W`` = G + V,
    wie Bishop und Janbu es teilen, und ob das Porenwasser die Reibung aufhebt.
    """
    normal = W - l.u * l.b
    return c * l.b + max(0.0, normal) * tan_phi, tan_phi > 0.0 and normal < 0.0


#: Was eine Lamelle beiträgt: R, ihr Teiler, wie er zählt, ob er gehoben ist, ob die Reibung fehlt, ob sie zöge.
Beitrag = Tuple[float, float, bool, bool, bool]


def _bishop(l: Lamelle, W: float, c: float, tan_phi: float, F: float) -> Beitrag:
    """Was eine Lamelle nach Bishop beiträgt, mit ``W`` = G + V auf ihr und m_α als Teiler -- siehe Dateikopf."""
    Z, ohne = _zaehler(l, W, c, tan_phi)
    m, begrenzt = _gehoben(l, math.cos(l.alpha) + math.sin(l.alpha) * tan_phi / F)
    return Z / m, m, begrenzt, ohne, False


def _janbu(l: Lamelle, W: float, c: float, tan_phi: float, F: float) -> Beitrag:
    """
    Was eine Lamelle nach Janbu beiträgt, mit ``W`` = G + V auf ihr und
    n_α = cos α · m_α als Teiler -- ohne Zug, siehe Dateikopf.
    """
    Z, ohne = _zaehler(l, W, c, tan_phi)
    cos = math.cos(l.alpha)
    roh = cos * (cos + math.sin(l.alpha) * tan_phi / F)
    n, begrenzt = _gehoben(l, roh)
    zieht = (l.alpha > 0.0 and roh < TEILER_MIN and math.isfinite(F)
             and Z / n * math.sin(l.alpha) * cos > F * W)
    return (F * W / (math.sin(l.alpha) * cos) if zieht else Z / n), n, begrenzt, ohne, zieht


def _gehoben(l: Lamelle, teiler: float) -> Tuple[float, bool]:
    """Der Teiler einer Lamelle, wie er zählt -- am Fuss mindestens :data:`TEILER_MIN` -- und ob er gehoben ist."""
    begrenzt = l.alpha < 0.0 and teiler < TEILER_MIN
    return (TEILER_MIN if begrenzt else teiler), begrenzt


def begrenzte(s: Sicherheit) -> List[int]:
    """Die Nummern der Lamellen, ab 1, deren Teiler auf :data:`TEILER_MIN` gehoben ist: m_α, nach Janbu n_α."""
    return [i for i, a in enumerate(s.anteile, 1) if a.begrenzt]


def ziehende(s: Sicherheit) -> List[int]:
    """Die Nummern der Lamellen, ab 1, die nach Janbu an der Gleitfläche zögen: ihr R hält nur ihr Gewicht."""
    return [i for i, a in enumerate(s.anteile, 1) if a.zieht]


def ohne_reibung(s: Sicherheit) -> List[int]:
    """Die Nummern der Lamellen, ab 1, an denen das Porenwasser die Reibung aufhebt."""
    return [i for i, a in enumerate(s.anteile, 1) if a.ohne_reibung]
