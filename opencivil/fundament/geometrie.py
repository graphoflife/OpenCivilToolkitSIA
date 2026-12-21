"""
opencivil/fundament/geometrie.py -- die Form eines Fundaments: Volumen, Höhe, Querschnitte.

VERANTWORTUNG:
Was die Rechnung von der Form weiss, aus den Abmessungen allein: das
Volumen des Betons und der Auflast, die Höhe über jedem Punkt der Sohle,
der Querschnitt an einem Schnitt als Breite über der Höhe
(:class:`Querschnittsform`) und die mittlere Höhe längs eines Schnitts, mit
der die Querkraft rechnet. Keine Last und keine Norm.

DIE FORMEN (:class:`Form`):
Die Sohle ist ein Rechteck B_x × B_y um die Stützenachse, beim Streifen die
Breite B um die Wandachse, je Meter Länge. Die Höhe h misst von der Sohle
bis zur Oberkante an der Stütze.

- Quader: senkrechte Seiten, oben eben.
- Trog: oben eben, die Seiten geneigt und oben breiter -- unten die Sohle,
  oben je Seite um u = h/tan α mehr. Der Überstand liegt auf der geneigten
  Wand der Baugrube; gepresst wird nur die Sohle.
- Anzug: die Oberseite fällt von der Stütze gegen den Rand auf die
  Randhöhe h_R, um die Stütze liegt ein ebener Absatz a_A. Beim
  Einzelfundament ein Walmdach: an jedem Punkt gilt die steilere Richtung,
  h(x, y) = h − (h − h_R) · max(t_x; t_y), mit t von 0 am Absatz bis 1 am
  Rand.
- Vertiefung einer Bodenplatte der Dicke h_P: oben bündig mit der Platte,
  unten die Sohle; die Seiten senkrecht oder geneigt, an der Unterkante der
  Platte je Seite um u = (h − h_P)/tan α breiter. Beim Einzelfundament
  liegt die Platte ringsum, beim Streifen auf einer oder beiden Seiten; eine
  Seite ohne Platte ist senkrecht. Zur Vertiefung zählt, was über ihrem
  Umriss an der Unterkante der Platte liegt, die Platte darüber
  eingeschlossen.

DER ANSCHNITT:
Der Schnitt der Biegung liegt am Rand der Stütze, c/2 von der Achse. Eine
runde Stütze zählt als das Quadrat gleicher Fläche, mit der Seite
√π/2 · D (nach Vorgabe, nicht nachgeschlagen).

KOORDINATEN UND EINHEITEN:
x und y in der Sohle von der Stützen- oder Wandachse, z von der Sohle nach
oben; alles in m. Der Streifen hat kein y: seine Breite in y ist 1 m, und
alles gilt je Meter.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Tuple

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.querschnitt.platte import Richtung

#: Wie genau der Spannungsblock gesucht wird, bezogen auf die Höhe des Querschnitts.
GENAU = 1e-12

#: Senkrecht: eine Neigung der Seiten von 90°.
SENKRECHT = math.pi / 2.0


class Form(Wahl):
    """Die Form des Fundaments -- siehe Dateikopf."""

    QUADER = "quader", T("Quader"), T("Freistehend, mit senkrechten Seiten")
    TROG = "trog", T("Trog"), T("Freistehend, die Seiten geneigt, oben breiter als die Sohle")
    ANZUG = "anzug", T("Anzug"), T("Freistehend, die Oberseite fällt gegen den Rand")
    VERTIEFUNG = ("vertiefung", T("Vertiefung der Bodenplatte"),
                  T("In einer Bodenplatte, oben bündig mit ihr"))


class Seiten(Wahl):
    """Die Seiten einer Vertiefung."""

    SENKRECHT = "senkrecht", T("senkrecht")
    GENEIGT = "geneigt", T("geneigt")


class Stuetzenform(Wahl):
    """Der Querschnitt der Stütze."""

    RECHTECK = "rechteck", T("rechteckig")
    RUND = "rund", T("rund")


class Plattenseiten(Wahl):
    """Wo die Bodenplatte an einem Streifen liegt."""

    BEIDE = "beide", T("auf beiden Seiten"), ""
    EINE = ("eine", T("auf einer Seite"),
            T("Die Platte liegt auf der Seite +x, die Seite −x ist frei "
              "und senkrecht."))


def quer(r: Richtung) -> Richtung:
    """Die andere Richtung."""
    return Richtung.Y if r is Richtung.X else Richtung.X


def statische_hoehe(h: float, c: float, durchmesser: float, davor: float = 0.0) -> float:
    """
    Von der gedrückten Seite bis zur Mitte eines Stabs: ``h − c − davor − Ø/2``
    -- ``davor`` der Durchmesser der Lage, die näher am Rand liegt.
    """
    return h - c - davor - durchmesser / 2.0


@dataclass(frozen=True)
class Querschnittsform:
    """
    Ein Querschnitt als Breite über der Höhe: Paare ``(z, b)`` von unten nach
    oben, dazwischen linear -- ein Rechteck, ein Trapez, ein Walmdach im
    Schnitt. Was er hat (Fläche, Schwerpunkt, Trägheitsmoment) und wie tief
    ein Spannungsblock gegebener Fläche von oben oder von unten reicht.
    """

    punkte: Tuple[Tuple[float, float], ...]

    @property
    def hoehe(self) -> float:
        return self.punkte[-1][0]

    @property
    def breite_unten(self) -> float:
        return self.punkte[0][1]

    @property
    def breite_oben(self) -> float:
        return self.punkte[-1][1]

    @property
    def rechteck(self) -> Optional[float]:
        """Die Breite, wo sie über die ganze Höhe gleich ist -- sonst ``None``."""
        b = self.punkte[0][1]
        return b if all(abs(q[1] - b) <= 1e-12 * max(1.0, b) for q in self.punkte) else None

    def breite(self, z: float) -> float:
        """Die Breite auf der Höhe ``z``, linear zwischen den Punkten."""
        p = self.punkte
        if z <= p[0][0]:
            return p[0][1]
        for (z0, b0), (z1, b1) in zip(p, p[1:]):
            if z <= z1 and z1 > z0:
                return b0 + (b1 - b0) * (z - z0) / (z1 - z0)
        return p[-1][1]

    def integral(self, potenz: int, unten: float = 0.0, oben: Optional[float] = None) -> float:
        """
        ``∫ z^potenz · b(z) dz`` von ``unten`` bis ``oben`` -- je Stück nach
        Simpson, das bei linearer Breite bis ``potenz = 2`` genau ist.
        """
        oben = self.hoehe if oben is None else oben
        summe = 0.0
        for (z0, _), (z1, _) in zip(self.punkte, self.punkte[1:]):
            a, b = max(z0, unten), min(z1, oben)
            if b <= a:
                continue
            m = 0.5 * (a + b)
            summe += (b - a) / 6.0 * (a ** potenz * self.breite(a) + 4.0 * m ** potenz
                                      * self.breite(m) + b ** potenz * self.breite(b))
        return summe

    @property
    def flaeche(self) -> float:
        return self.integral(0)

    @property
    def schwerpunkt(self) -> float:
        """Die Höhe des Schwerpunkts über der Unterkante."""
        return self.integral(1) / self.flaeche

    @property
    def traegheit(self) -> float:
        """Das Trägheitsmoment um die waagrechte Achse durch den Schwerpunkt."""
        z_s = self.schwerpunkt
        return self.integral(2) - self.flaeche * z_s * z_s

    def block(self, flaeche: float, *, von_oben: bool) -> Optional[Tuple[float, float]]:
        """
        Der Spannungsblock der Fläche ``flaeche``, von oben oder von unten:
        seine Tiefe ``a`` und wie tief sein Schwerpunkt vom gedrückten Rand
        liegt -- ``None``, wo der ganze Querschnitt dafür nicht reicht.
        """
        H = self.hoehe
        if flaeche <= 0.0:
            return 0.0, 0.0
        if flaeche > self.flaeche * (1.0 + 1e-12):
            return None
        b = self.rechteck
        if b is not None:
            # Im Rechteck genau: so rechnet auch die Formel, die es zeigt.
            return flaeche / b, flaeche / b / 2.0

        def gedrueckt(a: float) -> float:
            return (self.integral(0, H - a, H) if von_oben else self.integral(0, 0.0, a))

        lo, hi = 0.0, H
        while hi - lo > GENAU * H:
            mitte = 0.5 * (lo + hi)
            if gedrueckt(mitte) < flaeche:
                lo = mitte
            else:
                hi = mitte
        a = 0.5 * (lo + hi)
        if von_oben:
            tiefe = H - self.integral(1, H - a, H) / gedrueckt(a)
        else:
            tiefe = self.integral(1, 0.0, a) / gedrueckt(a)
        return a, tiefe


@dataclass(frozen=True)
class Geometrie:
    """
    Die Form eines Fundaments in Zahlen, in m und rad -- siehe Dateikopf.
    ``c_x``, ``c_y`` sind die Stütze, rund ihr Durchmesser; beim Streifen ist
    ``c_x`` die Dicke der Wand, ``B_y`` und ``c_y`` sind 1 m. ``platte_minus``
    und ``platte_plus`` sagen beim Streifen in einer Bodenplatte, auf welcher
    Seite in x die Platte liegt; beim Einzelfundament liegt sie ringsum.
    """

    form: Form
    B_x: float
    B_y: float
    h: float
    c_x: float
    c_y: float
    rund: bool = False
    streifen: bool = False
    h_R: float = 0.0
    a_A: float = 0.0
    alpha: float = SENKRECHT
    h_P: float = 0.0
    platte_minus: bool = True
    platte_plus: bool = True

    # -- Grundrisse -------------------------------------------------------

    @property
    def A(self) -> float:
        """Die Fläche der Sohle -- beim Streifen je Meter."""
        return self.B_x * self.B_y

    def B(self, r: Richtung) -> float:
        return self.B_x if r is Richtung.X else self.B_y

    def c(self, r: Richtung) -> float:
        return self.c_x if r is Richtung.X else self.c_y

    @property
    def A_stuetze(self) -> float:
        """Der Querschnitt der Stütze -- beim Streifen die Wand je Meter."""
        if self.rund:
            return math.pi * self.c_x ** 2 / 4.0
        return self.c_x * self.c_y

    def anschnitt(self, r: Richtung) -> float:
        """
        Wie weit der Schnitt der Biegung von der Achse liegt: am Rand der
        Stütze, bei einer runden am Rand des flächengleichen Quadrats.
        """
        if self.rund:
            return self.c(r) * math.sqrt(math.pi) / 4.0
        return self.c(r) / 2.0

    def ausladung(self, r: Richtung) -> float:
        """Vom Anschnitt bis zum Rand der Sohle."""
        return self.B(r) / 2.0 - self.anschnitt(r)

    @property
    def geneigt(self) -> bool:
        """Ob Trog oder Vertiefung geneigte Seiten haben."""
        return self.form in (Form.TROG, Form.VERTIEFUNG) and self.alpha < SENKRECHT - 1e-12

    @property
    def hoehe_der_neigung(self) -> float:
        """Wie hoch die geneigte Seite reicht: am Trog h, an der Vertiefung h − h_P."""
        if self.form is Form.TROG:
            return self.h
        if self.form is Form.VERTIEFUNG:
            return self.h - self.h_P
        return 0.0

    @property
    def u(self) -> float:
        """Was eine geneigte Seite oben mehr ausgreift als die Sohle -- senkrecht null."""
        if not self.geneigt:
            return 0.0
        return self.hoehe_der_neigung / math.tan(self.alpha)

    @property
    def seiten_mit_platte(self) -> int:
        """Beim Streifen in einer Bodenplatte: auf wie vielen Seiten die Platte liegt."""
        if self.form is not Form.VERTIEFUNG:
            return 0
        if not self.streifen:
            return 2
        return int(self.platte_minus) + int(self.platte_plus)

    def breite_oben(self, r: Richtung) -> float:
        """
        Wie breit das Fundament oben ist, in Richtung ``r``: am Trog um 2·u
        breiter als die Sohle, an der Vertiefung um u je Seite mit Platte;
        der Streifen hat quer 1 m.
        """
        if self.streifen and r is Richtung.Y:
            return 1.0
        if self.form is Form.TROG:
            return self.B(r) + 2.0 * self.u
        if self.form is Form.VERTIEFUNG:
            seiten = self.seiten_mit_platte if self.streifen else 2
            return self.B(r) + seiten * self.u
        return self.B(r)

    @property
    def A_oben(self) -> float:
        """Die Fläche oben -- beim Streifen je Meter."""
        return self.breite_oben(Richtung.X) * self.breite_oben(Richtung.Y)

    # -- Die Höhe über der Sohle -----------------------------------------

    def _absatz(self, r: Richtung) -> float:
        """Am Anzug: wie weit die ebene Oberseite von der Achse reicht."""
        return self.c(r) / 2.0 + self.a_A

    def neigung_t(self, r: Richtung, s: float) -> float:
        """Am Anzug: t im Abstand ``s`` von der Achse, 0 am Absatz, 1 am Rand."""
        p = self._absatz(r)
        L = self.B(r) / 2.0 - p
        if L <= 0.0:
            return 0.0
        return min(1.0, max(0.0, (abs(s) - p) / L))

    def hoehe(self, x: float, y: float = 0.0) -> float:
        """Die Höhe des Betons über dem Punkt (x, y) der Sohle."""
        if self.form is not Form.ANZUG:
            return self.h
        t = self.neigung_t(Richtung.X, x)
        if not self.streifen:
            t = max(t, self.neigung_t(Richtung.Y, y))
        return self.h - (self.h - self.h_R) * t

    def hoehe_im_schnitt(self, r: Richtung, s: float) -> float:
        """Die grösste Höhe auf dem Schnitt quer zu ``r`` im Abstand ``s``."""
        return self.hoehe(s, 0.0) if r is Richtung.X else self.hoehe(0.0, s)

    def mittlere_hoehe(self, r: Richtung, s: float) -> float:
        """
        Die Höhe auf dem Schnitt quer zu ``r`` im Abstand ``s``, gemittelt
        über die Breite der Sohle -- am Walmdach kleiner als die grösste.
        """
        if self.form is not Form.ANZUG or self.streifen:
            return self.hoehe_im_schnitt(r, s)
        t = self.neigung_t(r, s)
        q = quer(r)
        p = self._absatz(q)
        b = self.B(q)
        L = b / 2.0 - p
        if L <= 0.0:
            return self.h - (self.h - self.h_R) * t
        # ∫ max(t; t_q) über die Breite: 2·(p·t + L·(1 + t²)/2).
        integral = 2.0 * (p * t + L * (1.0 + t * t) / 2.0)
        return self.h - (self.h - self.h_R) * integral / b

    # -- Volumen ------------------------------------------------------------

    def _anzug_integral(self) -> float:
        """∫ max(t_x; t_y) dA über die Sohle -- beim Streifen ∫ t_x dx je Meter."""
        p_x = self._absatz(Richtung.X)
        L_x = max(0.0, self.B_x / 2.0 - p_x)
        if self.streifen:
            return L_x
        p_y = self._absatz(Richtung.Y)
        L_y = max(0.0, self.B_y / 2.0 - p_y)
        return 4.0 * (p_x * L_y / 2.0 + p_y * L_x / 2.0 + 2.0 / 3.0 * L_x * L_y)

    def _stumpf(self, hoehe: float) -> float:
        """Der Stumpf von der Sohle bis ``hoehe``, oben um u je geneigte Seite breiter."""
        if self.streifen:
            seiten = 2 if self.form is Form.TROG else self.seiten_mit_platte
            return hoehe * (self.B_x + seiten * self.u / 2.0)
        u = self.u
        unten = self.B_x * self.B_y
        mitte = (self.B_x + u) * (self.B_y + u)
        oben = (self.B_x + 2.0 * u) * (self.B_y + 2.0 * u)
        return hoehe / 6.0 * (unten + 4.0 * mitte + oben)

    @property
    def volumen(self) -> float:
        """Das Volumen des Betons -- beim Streifen je Meter."""
        if self.form is Form.QUADER:
            return self.A * self.h
        if self.form is Form.TROG:
            return self._stumpf(self.h)
        if self.form is Form.ANZUG:
            return self.A * self.h - (self.h - self.h_R) * self._anzug_integral()
        return self._stumpf(self.h - self.h_P) + self.A_oben * self.h_P

    @property
    def auflast_im_schnitt(self) -> List[Tuple[float, float]]:
        """
        Wo im Schnitt durch die Achse in x Boden über dem Fundament liegt, je
        von bis in x: neben der Stütze bis zum Rand oben. In einer Bodenplatte
        liegt er nur ausserhalb der Aussenwand -- am Streifen mit der Platte
        auf einer Seite auf der anderen, von der Wand bis zum Rand, sonst
        nirgends (Benutzer, 2026-12-21).
        """
        wand = min(self.c_x, self.B_x) / 2.0
        if self.form is not Form.VERTIEFUNG:
            rand = self.breite_oben(Richtung.X) / 2.0
            return [(-rand, -wand), (wand, rand)]
        frei = -self._einseitig
        if frei == 0:
            return []
        return [(wand, self.B_x / 2.0)] if frei > 0 else [(-self.B_x / 2.0, -wand)]

    def auflastvolumen(self, h_A: float) -> float:
        """
        Die Auflast über dem Fundament bis ``h_A`` über seiner Oberkante an der
        Stütze, ohne die Stütze -- am Anzug dazu, was über der fallenden
        Oberseite bis zu ihrer Höhe an der Stütze liegt. In einer Bodenplatte
        nur, wo :attr:`auflast_im_schnitt` sie hat: dort trägt sie nur der
        Streifen, je Meter.
        """
        if self.form is Form.VERTIEFUNG:
            return h_A * sum(bis - von for von, bis in self.auflast_im_schnitt)
        V = h_A * max(0.0, self.A_oben - self.A_stuetze)
        if self.form is Form.ANZUG:
            V += (self.h - self.h_R) * self._anzug_integral()
        return V

    @property
    def _einseitig(self) -> int:
        """Beim Streifen mit Platte auf einer Seite: +1 oder −1, die Seite der Platte -- sonst 0."""
        if not (self.streifen and self.form is Form.VERTIEFUNG and self.seiten_mit_platte == 1):
            return 0
        return 1 if self.platte_plus else -1

    @property
    def volumen_moment_x(self) -> float:
        """
        ∫x dV des Betons: null, wo das Fundament symmetrisch ist. Beim Streifen
        mit Platte auf einer Seite liegt jenseits von B/2 der Keil der
        geneigten Seite und die Platte darüber.
        """
        seite = self._einseitig
        if seite == 0 or self.u == 0.0:
            return 0.0
        rand, u, unten = self.B_x / 2.0, self.u, self.h - self.h_P
        return seite * (unten * u / 2.0 * (rand + u / 3.0) + u * self.h_P * (rand + u / 2.0))

    def auflast_moment_x(self, h_A: float) -> float:
        """
        ∫x dV der Auflast bis ``h_A`` -- wie :attr:`volumen_moment_x` nur
        einseitig nicht null: dort liegt sie auf der Seite ohne Platte
        (:attr:`auflast_im_schnitt`).
        """
        if self._einseitig == 0:
            return 0.0
        return h_A * sum(bis ** 2 - von ** 2 for von, bis in self.auflast_im_schnitt) / 2.0

    # -- Querschnitte -------------------------------------------------------

    def querschnitt(self, r: Richtung, s: float) -> Querschnittsform:
        """
        Der Querschnitt quer zu ``r`` im Abstand ``s`` von der Achse, über die
        ganze Breite des Fundaments -- beim Streifen 1 m.
        """
        h_s = self.hoehe_im_schnitt(r, s)
        if self.streifen:
            return Querschnittsform(((0.0, 1.0), (h_s, 1.0)))
        q = quer(r)
        b = self.B(q)
        if self.form is Form.TROG:
            return _ohne_doppelte(((0.0, b), (self.h, b + 2.0 * self.u)))
        if self.form is Form.VERTIEFUNG:
            unten = self.h - self.h_P
            return _ohne_doppelte(((0.0, b), (unten, b + 2.0 * self.u), (self.h, b + 2.0 * self.u)))
        if self.form is Form.ANZUG and h_s - self.h_R > 1e-12:
            t = self.neigung_t(r, s)
            p = self._absatz(q)
            L = max(0.0, b / 2.0 - p)
            return _ohne_doppelte(((0.0, b), (self.h_R, b), (h_s, 2.0 * (p + t * L))))
        return Querschnittsform(((0.0, b), (h_s, b)))


def _ohne_doppelte(punkte: Tuple[Tuple[float, float], ...]) -> Querschnittsform:
    """Die Punkte ohne Stücke der Höhe null -- eine senkrechte Seite gibt kein Trapez."""
    ergebnis = [punkte[0]]
    for z, b in punkte[1:]:
        if z - ergebnis[-1][0] > 1e-12:
            ergebnis.append((z, b))
        else:
            ergebnis[-1] = (ergebnis[-1][0], b)
    if len(ergebnis) == 1:
        ergebnis.append(ergebnis[0])
    return Querschnittsform(tuple(ergebnis))


def pruefen(g: Geometrie) -> List[str]:
    """
    Was an der Form nicht stimmt, je ein Satz -- leer, wo sie sich rechnen
    lässt. Die Felder weisen das meiste schon ab; hier steht es, damit der
    Kern nie mit einer unmöglichen Form rechnet.
    """
    fehler: List[str] = []
    if min(g.B_x, g.B_y, g.h) <= 0.0:
        return [T("Die Sohle und die Höhe des Fundaments müssen grösser als null sein.")]
    if min(g.c_x, g.c_y) <= 0.0:
        fehler.append(T("Die Stütze oder Wand muss grösser als null sein."))
    elif g.c_x >= g.B_x or (not g.streifen and g.c_y >= g.B_y):
        fehler.append(T("Die Stütze oder Wand ist so breit wie die Sohle oder breiter."))
    if g.form is Form.ANZUG:
        if not 0.0 < g.h_R <= g.h:
            fehler.append(T("Die Höhe am Rand muss grösser als null sein und höchstens so gross "
                            "wie die Höhe an der Stütze."))
        if g.a_A < 0.0 or any(g.c(r) / 2.0 + g.a_A >= g.B(r) / 2.0
                              for r in ((Richtung.X,) if g.streifen else tuple(Richtung))):
            fehler.append(T("Der Absatz um die Stütze reicht bis an den Rand der Sohle."))
    if g.form in (Form.TROG, Form.VERTIEFUNG) and not 0.0 < g.alpha <= SENKRECHT + 1e-12:
        fehler.append(T("Die Neigung der Seiten muss grösser als 0° sein und höchstens 90°."))
    if g.form is Form.VERTIEFUNG and not 0.0 < g.h_P < g.h:
        fehler.append(T("Die Bodenplatte muss dünner sein als das Fundament."))
    return fehler
