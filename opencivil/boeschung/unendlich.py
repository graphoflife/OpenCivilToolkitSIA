"""
opencivil/boeschung/unendlich.py -- die unendlich lange Böschung.

VERANTWORTUNG:
Ein Hang, der sich nach beiden Seiten ohne Ende gleich fortsetzt
(:class:`Hang`): um α geneigt, mit einer Gleitfläche parallel zum Gelände,
t lotrecht darunter, in einem Boden, ohne Wasser oder mit Wasser, das
parallel zum Hang strömt, sein Spiegel t_w lotrecht unter dem Gelände. Wie
sicher er ist (:func:`sicherheit`), in jedem Lastfall und mit
charakteristischen Werten (:func:`rechnen`), und was der Nachweis dazu
aufschreibt: was für ihn gilt (:func:`ansatz`) und seine Lamelle je
Lastfall (:func:`lamelle`, :func:`lastfalltabelle`). Was ihm fehlt, prüft
:func:`~opencivil.boeschung.pruefen.hang_pruefen`, seine Angaben schreibt
:mod:`~opencivil.boeschung.herleitung`, das Urteil spricht der Nachweis des
Geländebruchs (:mod:`~opencivil.boeschung.nachweis`) wie für einen
Gleitkörper der gezeichneten Böschung.

DIE RECHNUNG (Buch, Kap. 9.1.8 und 9.1.9):
Weil sich der Hang ohne Ende gleich fortsetzt, heben sich die Kräfte
zwischen den Lamellen auf: es genügt eine Lamelle, Δx = 1 m breit, und jedes
Verfahren gäbe dasselbe. Sie wiegt G = (z_1 · γ + z_2 · γ_g) · Δx, z_1 über
dem Grundwasserspiegel, z_2 darunter, zusammen t. Das Wasser strömt parallel
zum Hang und drückt auf ihre Sohle, Δl = Δx / cos α lang, mit
U = z_2 · γ_w · Δx · cos α. Längs der Gleitfläche treibt T = G · sin α, quer
drückt N = G · cos α − U, und sie hält R = c · Δl + N · tan φ: F = R / T.
Undrainiert gelten totale Spannungen: R = s_u · Δl, und das Wasser drückt
nicht. Die Festigkeit zählt wie in der gezeichneten Böschung
(:func:`~opencivil.boeschung.verfahren.festigkeit`).

IM ERDBEBEN:
Die Lamelle trägt dazu waagrecht A = k_h · G, hangabwärts
(:mod:`~opencivil.boeschung.erdbeben`): T = G · sin α + A · cos α und
N = G · cos α − A · sin α − U. So rechnet auch eine Lamelle nach Fellenius
(:mod:`~opencivil.boeschung.verfahren`); weil sich die Kräfte zwischen den
Lamellen aufheben, gilt es hier genau.

WO DIE FORMEL AN GRENZEN STÖSST -- nach Vorgabe, nicht nachgeschlagen:
Hebt das Erdbeben an einem steilen Hang die Lamelle stärker, als sie auf die
Gleitfläche drückt, zählt keine Reibung: N ist nie kleiner als null, wie in
der gezeichneten Böschung.

WAS ER NICHT HAT -- nach Vorgabe, nicht nachgeschlagen:
Lasten, Wände und Anker: eines davon an einer Stelle störte die Gleichheit,
auf der die Rechnung ruht -- wo es sie gibt, zeichnet man die Böschung.
Wasser strömt nur parallel zum Hang, wie im Buch; ein anderes Strömungsbild
rechnet die gezeichnete Böschung mit ihrem Grundwasserspiegel.

EINHEITEN:
α in Grad, Tiefen in m, Kräfte in kN je m Böschung auf Δx = 1 m, Drücke in kPa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Tuple

from opencivil.boeschung.erdbeben import REFERENZ_GL_23, WIDERSTAND, Ersatzkraft
from opencivil.boeschung.modell import Boden
from opencivil.boeschung.rechner import lastfaelle, lastfallname
from opencivil.boeschung.verfahren import Teilfaktoren, festigkeit
from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.stabwerk.system import Meldung

#: Wo die Rechnung steht: die unendlich lange Böschung, mit Kohäsion und undrainiert die allgemeine Gleitebene.
KAP_HANG = "Buch, Kap. 9.1.8"
KAP_HANG_ALLGEMEIN = "Buch, Kap. 9.1.8 und 9.1.9"

#: Wie breit die Lamelle ist, in m -- siehe Dateikopf.
DELTA_X = 1.0

#: Wie der Fall des Nachweises heisst: der Hang hat nur diesen einen.
NAME = T("Hang")

#: Worauf die Ersatzkraft im Hang wirkt -- statt der Annahme der gezeichneten Böschung.
ANNAHME_BEBEN = verbunden((
    T("Im Erdbeben trägt die Lamelle waagrecht die Ersatzkraft A = k_h · G_k, hangabwärts: ihr "
      "Boden, unter dem Grundwasser gesättigt."), WIDERSTAND), " ")

#: Was das Werkzeug annimmt, in eigenen Worten.
ANNAHME = (
    T("Eine unendlich lange Böschung: ein Hang, der sich nach beiden Seiten ohne Ende gleich "
      "fortsetzt, eben gerechnet je Meter quer zum Schnitt. Die Gleitfläche liegt parallel zum "
      "Gelände; Tiefen gelten lotrecht. Lasten, Wände und Anker hat er keine, Wasser strömt nur "
      "parallel zum Hang – nach Vorgabe, nicht nachgeschlagen: wo es anders ist, zeichnet man die"
      " Böschung."))

#: Wie sich der Hang bewegt und wann er hält, in eigenen Worten.
ERKLAERUNG = (
    T("Der Boden über der Gleitfläche gleitet parallel zum Hang. Weil sich dieser ohne Ende "
      "gleich fortsetzt, drücken die Nachbarn von beiden Seiten gleich auf jede Lamelle, und ihre"
      " Kräfte heben sich auf: eine Lamelle genügt, und jedes Verfahren gäbe dasselbe. Sie hält, "
      "solange ihr Scherwiderstand längs der Gleitfläche nicht kleiner ist als die Kraft, die sie"
      " hangabwärts treibt. F sagt, durch wie viel sich die Festigkeit noch teilen liesse, bis "
      "sie rutscht; mit den Bemessungswerten der Festigkeit ist R_d = F · E_d / γ_R, der "
      "Erfüllungsgrad also F / γ_R."))


class Hangwasser(Wahl):
    """Ob im Hang Wasser strömt -- und wenn, parallel zu ihm."""

    OHNE = "ohne"
    HANGPARALLEL = "hangparallel"

    @property
    def beschriftung(self) -> str:
        return {Hangwasser.OHNE: T("ohne", zusammenhang="wasser"),
                Hangwasser.HANGPARALLEL: T("hangparallel")}[self]

    @property
    def erklaerung(self) -> str:
        return {Hangwasser.OHNE: T("Der Hang ist trocken – oder das Wasser steht tiefer als die "
                                   "Gleitfläche"),
                Hangwasser.HANGPARALLEL: T("Das Wasser strömt parallel zum Hang, sein Spiegel t_w"
                                           " lotrecht unter dem Gelände")}[self]


@dataclass(frozen=True)
class Hang:
    """Eine unendlich lange Böschung -- siehe Dateikopf."""

    alpha: float
    """Wie steil Gelände und Gleitfläche sind, in Grad."""

    t: float
    """Wie tief die Gleitfläche lotrecht unter dem Gelände liegt, in m."""

    boden: Boden
    t_w: Optional[float] = None
    """Wie tief der Grundwasserspiegel lotrecht unter dem Gelände liegt, in m -- None ohne Wasser."""

    @property
    def z_2(self) -> float:
        """Wie weit die Lamelle unter den Grundwasserspiegel reicht, in m -- null ohne Wasser oder unter ihr."""
        return 0.0 if self.t_w is None else max(0.0, self.t - self.t_w)

    @property
    def z_1(self) -> float:
        """Wie weit sie darüber reicht, in m."""
        return self.t - self.z_2


@dataclass(frozen=True)
class Hangsicherheit:
    """Wie sicher der Hang in einem Lastfall ist -- die Kräfte an seiner Lamelle in kN/m, auf Δx = 1 m."""

    faktoren: Teilfaktoren
    """Womit gerechnet ist: die Festigkeit und, im Erdbeben, k_h."""

    G: float
    U: float
    """Was das Wasser auf die Sohle drückt -- undrainiert null: totale Spannungen."""

    A: float
    """Die Ersatzkraft des Erdbebens, waagrecht hangabwärts -- null ausser im Erdbeben."""

    T: float
    """Was die Lamelle längs der Gleitfläche treibt."""

    N: float
    """Wie stark sie wirksam auf die Gleitfläche drückt -- nie unter null."""

    c: float
    """Die Kohäsion an ihrer Sohle, in kPa -- undrainiert s_u."""

    tan_phi: float
    R: float
    """Was sie längs der Gleitfläche hält."""

    ohne_reibung: bool = False
    """Ob N rechnerisch unter null fiele: es zählt keine Reibung."""

    @property
    def F(self) -> float:
        """Durch wie viel sich die Festigkeit noch teilen liesse, bis der Hang rutscht."""
        return self.R / self.T


def sicherheit(h: Hang, f: Teilfaktoren, gamma_w: float) -> Hangsicherheit:
    """Wie sicher der Hang ``h`` im Lastfall ``f`` ist, mit dem Wasser ``gamma_w`` in kN/m³ -- siehe Dateikopf."""
    a = math.radians(h.alpha)
    G = (h.z_1 * h.boden.gamma + h.z_2 * h.boden.gamma_g) * DELTA_X
    U = h.z_2 * gamma_w * DELTA_X * math.cos(a) if h.boden.verhalten is Verhalten.DRAINIERT else 0.0
    A = f.k_h * G
    normal = G * math.cos(a) - A * math.sin(a) - U
    c, tan_phi = festigkeit(h.boden, f)
    return Hangsicherheit(f, G, U, A, T=G * math.sin(a) + A * math.cos(a), N=max(0.0, normal), c=c,
                          tan_phi=tan_phi, R=c * DELTA_X / math.cos(a) + max(0.0, normal) * tan_phi,
                          ohne_reibung=tan_phi > 0.0 and normal < 0.0)


@dataclass
class Hangergebnis:
    """Wie sicher der Hang ist: je Lastfall, im ungünstigsten und dort mit charakteristischen Werten."""

    hang: Hang
    lastfaelle: Tuple[Hangsicherheit, ...]
    """Mit den Bemessungswerten der Festigkeit, ohne und, wo verlangt, im Erdbeben."""

    bemessung: Hangsicherheit
    """Im ungünstigsten Lastfall: F(X_d)."""

    charakteristisch: Hangsicherheit
    """Im selben Lastfall mit den charakteristischen Werten -- zur Auskunft."""

    @property
    def name(self) -> str:
        return NAME

    @property
    def zaehlt(self) -> bool:
        """Ob er ein Urteil gibt -- immer: ein Hang hat stets eine Gleitfläche."""
        return True

    def lastfall(self, s: Hangsicherheit) -> str:
        """
        Der Lastfall von ``s`` in Worten -- leer, wo es nur einen gibt
        (:func:`~opencivil.boeschung.rechner.lastfallname`).
        """
        return lastfallname(s.faktoren, [g.faktoren for g in self.lastfaelle], False)


@dataclass
class Hangbefund:
    """
    Was die Rechnung der unendlich langen Böschung fand -- gelesen wie
    :class:`~opencivil.boeschung.werk.Boeschungsbefund` die der gezeichneten.
    """

    hang: Hang
    meldungen: List[Meldung]
    """Was am Hang falsch ist oder fehlt -- rot hält die Rechnung an, grau sagt nur etwas."""

    faktoren: Teilfaktoren
    """Die Partialfaktoren des Bodens, mit denen der Nachweis rechnet."""

    ersatzkraft: Optional[Ersatzkraft]
    """Die Ersatzkraft des Erdbebens -- None ohne Erdbeben."""

    gamma_R: float
    gamma_w: float
    """Die Raumlast des Wassers in kN/m³ -- null ohne Wasser."""

    ergebnis: Optional[Hangergebnis] = None
    """None, solange der Hang nicht rechnet."""

    @property
    def bereit(self) -> bool:
        """Ob der Hang rechnet: keine Meldung hält ihn auf."""
        return not any(m.haelt_an for m in self.meldungen)

    def fall(self, name: str) -> Hangergebnis:
        """Das Ergebnis des Falls ``name`` -- der Hang hat nur einen, :data:`NAME`."""
        if name != NAME or self.ergebnis is None:
            raise KeyError(name)
        return self.ergebnis


def rechnen(h: Hang, meldungen: List[Meldung], faktoren: Teilfaktoren, ersatzkraft: Optional[Ersatzkraft],
            gamma_R: float, gamma_w: float) -> Hangbefund:
    """
    Der Hang ``h`` mit seinen ``meldungen``, gerechnet in jedem Lastfall --
    ohne und, mit ``ersatzkraft``, im Erdbeben --, wo keine ihn aufhält.
    """
    befund = Hangbefund(h, meldungen, faktoren, ersatzkraft, gamma_R, gamma_w)
    if befund.bereit:
        faelle = tuple(sicherheit(h, f, gamma_w) for f in lastfaelle(faktoren, ersatzkraft, False))
        bemessung = min(faelle, key=lambda s: s.F)
        befund.ergebnis = Hangergebnis(h, faelle, bemessung,
                                       sicherheit(h, bemessung.faktoren.charakteristisch(), gamma_w))
    return befund


# ===========================================================================
# Was der Nachweis aufschreibt
# ===========================================================================


def ansatz(p: Protokoll, beben: bool) -> None:
    """Die Formeln des Hangs, einmal vor seinem Fall: die Lamelle und F -- ``beben``: mit Erdbeben."""
    p.ansatz(r"G = (z_1 \cdot \gamma + z_2 \cdot \gamma_g) \cdot \Delta x \qquad "
             r"U = z_2 \cdot \gamma_w \cdot \Delta x \cdot \cos\alpha \qquad "
             + (r"A = k_h \cdot G \qquad " if beben else "") + r"\Delta l = \frac{\Delta x}{\cos\alpha}",
             titel=T("Eine Lamelle der unendlich langen Böschung"),
             referenz=KAP_HANG + (f"; {REFERENZ_GL_23}" if beben else ""),
             name="Lamelle einer unendlich langen Böschung")
    quer, treibt = (r" - A \cdot \sin\alpha", r" + A \cdot \cos\alpha") if beben else ("", "")
    p.ansatz(rf"F = \frac{{c \cdot \Delta l + \left(G \cdot \cos\alpha{quer} - U\right) \cdot \tan\varphi}}"
             rf"{{G \cdot \sin\alpha{treibt}}}",
             titel=T("Sicherheit der unendlich langen Böschung"), referenz=KAP_HANG_ALLGEMEIN,
             name="Sicherheit einer unendlich langen Böschung")
    p.text(T("z_1 ist der Teil der Lamelle über dem Grundwasserspiegel, z_2 der darunter, "
             "zusammen die Tiefe t der Gleitfläche; ohne Wasser ist z_2 = 0. Das Wasser strömt "
             "parallel zum Hang und drückt mit U auf die Sohle. c und tan φ sind die "
             "Bemessungswerte des Bodens: drainiert c'_k / γ_c und tan φ'_k / γ_φ, undrainiert "
             "s_u,k / γ_cu und φ = 0, dort ohne U: totale Spannungen. Wände und Anker hat der "
             "Hang keine: ΔR_d = 0."))
    if beben:
        p.text(T("Im Erdbeben trägt die Lamelle waagrecht A, hangabwärts: ihr Gewicht mal k_h. "
                 "Längs der Gleitfläche treibt A mit A · cos α, quer mindert es den Druck auf sie"
                 " um A · sin α. Weil sich die Kräfte zwischen den Lamellen aufheben, gilt das "
                 "genau."))


def lamelle(h: Hang) -> str:
    """Die Lamelle in Worten: wie breit, wie lang ihre Sohle, wie weit über und unter dem Grundwasserspiegel."""
    dl = DELTA_X / math.cos(math.radians(h.alpha))
    if h.t_w is None:
        wasser = T("Ohne Wasser: z_1 = t = {t} m, z_2 = 0.", t=fest(h.t, 2))
    elif h.z_2 > 0.0:
        wasser = (T("Über dem Grundwasserspiegel z_1 = t_w = {z_1} m, darunter z_2 = t − "
                    "t_w = {z_2} m.", z_1=fest(h.z_1, 2), z_2=fest(h.z_2, 2)))
    else:
        wasser = T("Der Grundwasserspiegel liegt nicht über der Gleitfläche: z_1 = t = {t} m, "
                   "z_2 = 0.", t=fest(h.t, 2))
    return verbunden((T("Eine Lamelle, Δx = {dx} m breit, ihre Sohle Δl = Δx / cos α = {dl} m "
                        "lang.", dx=fest(DELTA_X, 2), dl=fest(dl, 3)), wasser), " ")


def lastfalltabelle(erg: Hangergebnis) -> tuple:
    """
    Kopf und Zeilen der Lamelle je Lastfall: was sie wiegt und trägt, was
    sie treibt und hält, F -- den Lastfall nur, wo es mehrere gibt, U nur
    mit Wasser über der Gleitfläche, A nur im Erdbeben.
    """
    faelle = erg.lastfaelle
    mehrere, mit_u = len(faelle) > 1, any(s.U > 0.0 for s in faelle)
    beben = any(s.faktoren.erdbeben for s in faelle)

    def kraft(zeichen: str) -> Mathe:
        return Mathe(rf"{zeichen}\ [\mathrm{{kN/m}}]")
    kopf: List[Zelle] = [
        *([T("Lastfall")] if mehrere else []), kraft("G"), *([kraft("U")] if mit_u else []),
        *([kraft("A")] if beben else []), kraft("T"), kraft("N"), Mathe(r"c\ [\mathrm{kPa}]"),
        Mathe(r"\tan\varphi"), kraft("R"), Mathe("F")]
    zeilen = [[*([erg.lastfall(s)] if mehrere else []), Mathe(fest(s.G, 1)),
               *([Mathe(fest(s.U, 1))] if mit_u else []), *([Mathe(fest(s.A, 1))] if beben else []),
               Mathe(fest(s.T, 1)), Mathe(fest(s.N, 1) + (r"^{*}" if s.ohne_reibung else "")),
               Mathe(fest(s.c, 1)), Mathe(fest(s.tan_phi, 3)), Mathe(fest(s.R, 1)), Mathe(fest(s.F, 2))]
              for s in faelle]
    return kopf, zeilen


#: Was gilt, wo die Lamelle rechnerisch nicht auf die Gleitfläche drückt -- nach Vorgabe, nicht nachgeschlagen.
OHNE_REIBUNG = (T("Das Erdbeben hebt die Lamelle stärker, als sie auf die Gleitfläche drückt: "
                  "dort zählt keine Reibung, N = 0 (mit * markiert) – nach Vorgabe, nicht "
                  "nachgeschlagen."))


def auskunft(erg: Hangergebnis) -> str:
    """Was F mit charakteristischen Werten ist, im selben Lastfall -- zur Auskunft."""
    F = fest(erg.charakteristisch.F, 2)
    if erg.bemessung.faktoren.erdbeben:
        return T("Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F} (im "
                 "Erdbeben).", F=F)
    return T("Zur Auskunft: mit charakteristischen Werten der Festigkeit F = {F}.", F=F)
