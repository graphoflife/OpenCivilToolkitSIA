"""
opencivil/geotechnik/erddruck.py -- die Regeln des Erddrucks auf eine Wand.

VERANTWORTUNG:
Die Beiwerte des Erddrucks und ihre Grenzen, für jede App dieselben: der
aktive Erddruck und der Erdwiderstand nach Coulomb mit ebener Gleitfläche,
für eine geneigte Wand, geneigtes Gelände und Wandreibung (Kap. 9.3.13,
:func:`aktiv`, :func:`passiv`); ihre Komponenten (:class:`Beiwert`); der
Ruhedruckbeiwert, auch für geneigtes Gelände (SIA 261:2020, Gl. (5),
:func:`ruhe`); die Wandreibungswinkel, wo die Wand rau ist (SIA 267:2013,
Gl. (74) bis (76)); das Glied der Kohäsion (SIA 261:2020, Gl. (3), (6));
die Neigung der ebenen Gleitfläche, wo der Keil den grössten aktiven oder
den kleinsten passiven Erddruck gibt (Kap. 14.5, :func:`gleitwinkel`); und
zum Vergleich der Erdwiderstand nach Caquot-Kérisel mit gekrümmter
Gleitfläche aus Tabelle 10.6 (:func:`caquot_kerisel`). Rankine ist der
Sonderfall α = β = δ = 0.

Pfahl und Böschung rechnen ihren Erddruck noch selbst, nach Rankine
(:mod:`opencivil.pfahl.erdwiderstand`); sie stellen später hierher um.

VORZEICHEN (Kap. 9.3.13, Bild 9.3.12 und 9.3.13):
α ist die Neigung der Wand gegen die Lotrechte, positiv, wo ihr Kopf über
den Boden hängt; β die Neigung des Geländes, positiv, wo es von der Wand
weg steigt; δ der Winkel zwischen dem Erddruck und der Normalen der Wand,
positiv, wo der Boden an der Wand absinkt -- beim aktiven Erddruck --,
negativ, wo er aufsteigt -- beim passiven. ϑ ist die Neigung der
Gleitfläche gegen die Waagrechte.

EIN BEIWERT:
K gilt je Einheit der lotrechten Höhe: E = ½ · γ · H² · K, e = γ · z · K.
Der Erddruck wirkt unter δ zur Normalen der Wand, also unter δ − α zur
Waagrechten: K_h = K · cos(δ − α), K_v = K · sin(δ − α), K_v positiv, wo
der Boden die Wand nach unten zieht.

UNDRAINIERT:
Ohne Reibung, φ = 0, mit c = s_u und totalen Spannungen (Kap. 9.3.6). Die
Formeln nach Coulomb geben dann K_h = 1 und K_v = −tan α; das Gelände geht
nicht mehr ein, darum gelten sie nur bei waagrechtem Gelände.

QUELLE:
Lang, H.-J., Huder, J., Amann, P., Puzrin, A. M.: Bodenmechanik und
Grundbau. 8. Aufl., Springer, Berlin 2007 -- «Kap.» meint dieses Buch.
Dazu SIA 261:2020, 4.3, und SIA 267:2013, 12.4.

EINHEITEN:
Winkel in rad, ausser in Tabelle 10.6 (Grad, wie das Buch); Spannungen in
kN/m², Raumlasten in kN/m³, Längen in m -- blanke Zahlen.
"""

from __future__ import annotations

import math
from bisect import bisect_right
from dataclasses import dataclass
from typing import Callable, Optional, Tuple

from opencivil.core.sprache import T, normstelle

# Normstellen, keine Sätze: auch eingesetzt in eine Vorlage kommen ihre
# Wörter («Kap.», «Gl.») in der Sprache der Seite.
KAP_COULOMB = normstelle("Kap. 9.3.13")
KAP_KOHAESION = normstelle("Kap. 9.3.5, 9.3.9")
KAP_UNDRAINIERT = normstelle("Kap. 9.3.6")
KAP_EBENE_GLEITFLAECHE = normstelle("Kap. 9.3.8, 10.3")
KAP_AUFLAST = normstelle("Kap. 9.3.10")
KAP_WANDREIBUNG = normstelle("Kap. 9.3.11")
KAP_SCHICHTEN = normstelle("Kap. 9.3.12, 9.3.16")
KAP_TABELLE = normstelle("Kap. 10.3, Tabelle 10.6")
KAP_GLEITKEIL = normstelle("Kap. 14.5")
SIA_CHARAKTERISTISCH = normstelle("SIA 261:2020, 4.3.2.1, Gl. (2)")
SIA_ZUGZONE = normstelle("SIA 261:2020, 4.3.2.2")
SIA_AKTIV = normstelle("SIA 261:2020, 4.3.2.3, Gl. (3), (4)")
SIA_RUHE = normstelle("SIA 261:2020, 4.3.2.4, Gl. (5)")
SIA_PASSIV = normstelle("SIA 261:2020, 4.3.2.5, Gl. (6), (7)")
SIA_WANDREIBUNG = normstelle("SIA 267:2013, 12.4.2.2, Gl. (74) bis (76)")
SIA_WIDERSTAND = normstelle("SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)")

#: Der kleinste Erddruck, wo die Kohäsion ihn rechnerisch unter null drückte,
#: in kN/m² (SIA 261:2020, 4.3.2.2).
MINDESTDRUCK = 5.0

#: Der Widerstandsbeiwert des Erdwiderstands, mit η = 1.0 (SIA 267:2013,
#: 5.3.5.6, Gl. (14); 5.3.5.7).
GAMMA_M = 1.4


# ===========================================================================
# Beiwerte
# ===========================================================================


@dataclass(frozen=True)
class Beiwert:
    """Ein Erddruckbeiwert mit seiner Richtung: K unter δ zur Normalen der Wand, die um α geneigt ist."""

    K: float
    delta: float
    """Der Wandreibungswinkel, in rad."""

    alpha: float
    """Die Neigung der Wand, in rad."""

    @property
    def h(self) -> float:
        """K_h = K · cos(δ − α): was waagrecht wirkt."""
        return self.K * math.cos(self.delta - self.alpha)

    @property
    def v(self) -> float:
        """K_v = K · sin(δ − α): was lotrecht wirkt, positiv nach unten an der Wand."""
        return self.K * math.sin(self.delta - self.alpha)

    @property
    def neigung(self) -> float:
        """tan(δ − α) = K_v / K_h: das Lotrechte je Waagrechtes, auch der Glieder ohne K."""
        return math.tan(self.delta - self.alpha)


def aktiv(phi: float, delta: float, alpha: float, beta: float) -> float:
    """K_a nach Coulomb (Kap. 9.3.13) -- erst :func:`grenze_aktiv` fragen."""
    wurzel = math.sqrt(math.sin(phi + delta) * math.sin(phi - beta)
                       / (math.cos(delta - alpha) * math.cos(alpha + beta)))
    return (math.cos(phi + alpha) ** 2
            / (math.cos(alpha) ** 2 * math.cos(delta - alpha) * (1.0 + wurzel) ** 2))


def passiv(phi: float, delta: float, alpha: float, beta: float) -> float:
    """K_p nach Coulomb (Kap. 9.3.13) -- erst :func:`grenze_passiv` fragen."""
    return (math.cos(phi - alpha) ** 2
            / (math.cos(alpha) ** 2 * math.cos(delta - alpha) * (1.0 - _wurzel_passiv(
                phi, delta, alpha, beta)) ** 2))


def _wurzel_passiv(phi: float, delta: float, alpha: float, beta: float) -> float:
    """Die Wurzel im Nenner von K_p; unter eins, wo es einen endlichen Erdwiderstand gibt."""
    return math.sqrt(math.sin(phi - delta) * math.sin(phi + beta)
                     / (math.cos(delta - alpha) * math.cos(alpha + beta)))


def ruhe(phi: float, beta: float) -> float:
    """K_0 für normal konsolidierten Boden unter Gelände der Neigung β (SIA 261:2020, Gl. (5))."""
    return (1.0 - math.sin(phi)) * (1.0 + math.sin(beta)) / math.cos(beta)


def delta_aktiv(phi: float) -> float:
    """Der Wandreibungswinkel des aktiven Erddrucks an einer rauen Wand: 2/3 · φ'_k (SIA 267:2013, Gl. (74))."""
    return 2.0 * phi / 3.0


def delta_ruhe(beta: float) -> float:
    """Der Wandreibungswinkel des Ruhedrucks an einer rauen Wand: β, parallel zum Gelände (Gl. (75))."""
    return beta


def delta_passiv(phi: float) -> float:
    """Der Wandreibungswinkel des Erdwiderstands an einer rauen Wand: −φ'_k / 2 (Gl. (76))."""
    return -phi / 2.0


def auflastfaktor(alpha: float, beta: float) -> float:
    """
    Wie viel eine Auflast q je waagrechte Fläche des Geländes mehr drückt als
    K · q: 1 / (1 − tan α · tan β). Im Keil nach Coulomb wächst ihr Anteil
    am Gewicht wie das Gewicht selbst mit der Breite d des Keils, also zählt
    sie bei demselben ϑ; aus dem Gleichgewicht folgt der Faktor. Für α = 0
    oder β = 0 ist er eins, wie in Kap. 9.3.10.
    """
    return 1.0 / (1.0 - math.tan(alpha) * math.tan(beta))


def kohaesionsglied(c: float, K_h: float) -> float:
    """2 · c · √K_h: was die Kohäsion vom aktiven Erddruck abzieht und dem passiven zufügt (SIA 261:2020, Gl. (3), (6))."""
    return 2.0 * c * math.sqrt(K_h)


# ===========================================================================
# Grenzen
# ===========================================================================


def _grad(winkel: float) -> float:
    return math.degrees(winkel)


def grenze_wand(alpha: float, beta: float) -> Optional[str]:
    """Ob Wand und Gelände einen Keil einschliessen, als Satz -- None, wenn ja."""
    if abs(alpha) >= math.pi / 2.0:
        return T("Eine Wand mit α = {alpha:.1f}° liegt flach – ihre Neigung gegen die Lotrechte "
                 "muss unter 90° bleiben.", alpha=_grad(alpha))
    if abs(alpha + beta) >= math.pi / 2.0:
        return T("Mit α = {alpha:.1f}° und β = {beta:.1f}° schliessen Wand und Gelände keinen "
                 "Keil ein – α + β muss zwischen −90° und 90° liegen.",
                 alpha=_grad(alpha), beta=_grad(beta))
    return None


def grenze_aktiv(phi: float, delta: float, alpha: float, beta: float) -> Optional[str]:
    """Warum es keinen aktiven Erddruck nach Coulomb gibt, als Satz -- None, wenn es ihn gibt."""
    if beta > phi + 1e-12:
        return T("Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der "
                 "aktive Erddruck nach Coulomb verlangt β ≤ φ'_k.", beta=_grad(beta), phi=_grad(phi))
    if math.cos(delta - alpha) <= 0.0:
        return T("Mit δ = {delta:.1f}° und α = {alpha:.1f}° wirkt der Erddruck nicht gegen die "
                 "Wand – |δ − α| muss unter 90° bleiben.", delta=_grad(delta), alpha=_grad(alpha))
    return grenze_wand(alpha, beta)


def grenze_passiv(phi: float, delta: float, alpha: float, beta: float) -> Optional[str]:
    """Warum es keinen Erdwiderstand nach Coulomb gibt, als Satz -- None, wenn es ihn gibt."""
    if abs(delta) > phi / 2.0 + 1e-12:
        return T("Der Wandreibungswinkel δ = {delta:.1f}° ist dem Betrag nach grösser als φ'_k / "
                 "2 = {halb:.1f}°: mit ebener Gleitfläche überschätzt Coulomb dann den "
                 "Erdwiderstand ({kap}).", delta=_grad(delta), halb=_grad(phi / 2.0),
                 kap=KAP_EBENE_GLEITFLAECHE)
    if beta < -phi - 1e-12:
        return T("Das Gelände fällt mit β = {beta:.1f}° steiler ab als φ'_k = {phi:.1f}°: der "
                 "Erdwiderstand nach Coulomb verlangt β ≥ −φ'_k.", beta=_grad(beta), phi=_grad(phi))
    falsch = grenze_wand(alpha, beta)
    if falsch is not None:
        return falsch
    if math.cos(delta - alpha) <= 0.0 or _wurzel_passiv(phi, delta, alpha, beta) >= 1.0 - 1e-9:
        return T("Mit φ'_k = {phi:.1f}°, δ = {delta:.1f}°, α = {alpha:.1f}° und β = {beta:.1f}° "
                 "gibt Coulomb keinen endlichen Erdwiderstand.", phi=_grad(phi),
                 delta=_grad(delta), alpha=_grad(alpha), beta=_grad(beta))
    return None


def grenze_ruhe(phi: float, beta: float) -> Optional[str]:
    """Warum der Ruhedruckbeiwert nicht gilt, als Satz -- None, wenn er gilt (SIA 261:2020, 4.3.2.4)."""
    if beta > phi + 1e-12:
        return T("Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k = {phi:.1f}°: der "
                 "Ruhedruckbeiwert gilt nur für β ≤ φ'_k ({stelle}).", beta=_grad(beta),
                 phi=_grad(phi), stelle=SIA_RUHE)
    return None


# ===========================================================================
# Die Gleitfläche
# ===========================================================================


def keilkraft(phi: float, delta: float, alpha: float, beta: float, theta: float, *,
              aktiv: bool, gamma: float = 1.0, c: float = 0.0, hoehe: float = 1.0) -> float:
    """
    Der Erddruck, den ein Keil mit ebener Gleitfläche unter ϑ gibt (Kap.
    14.5), ohne Auflast. Der Fuss der Wand liegt im Ursprung, ihr Kopf um
    H · tan α zum Boden hin; die Gleitfläche schneidet das Gelände um d
    hinter dem Kopf::

        d = H · (1 − tan ϑ · tan α) / (tan ϑ − tan β)
        G = ½ · γ · H · d · (1 − tan α · tan β)
        l = (H · tan α + d) / cos ϑ
        E_a = (G · sin(ϑ − φ) − c · l · cos φ) / cos(ϑ − φ − δ + α)
        E_p = (G · sin(ϑ + φ) + c · l · cos φ) / cos(ϑ + φ − δ + α)

    Im Buch steht im Nenner von l cos α statt cos ϑ, ein Druckfehler: für
    α = β = 0 gäbe es H / tan ϑ, die Gleitfläche ist aber H / sin ϑ lang.
    """
    ta, tb, tt = math.tan(alpha), math.tan(beta), math.tan(theta)
    d = hoehe * (1.0 - tt * ta) / (tt - tb)
    gewicht = 0.5 * gamma * hoehe * d * (1.0 - ta * tb)
    laenge = (hoehe * ta + d) / math.cos(theta)
    if aktiv:
        return ((gewicht * math.sin(theta - phi) - c * laenge * math.cos(phi))
                / math.cos(theta - phi - delta + alpha))
    return ((gewicht * math.sin(theta + phi) + c * laenge * math.cos(phi))
            / math.cos(theta + phi - delta + alpha))


#: Wie dicht die Suche nach ϑ zuerst abtastet, bevor sie im besten Abschnitt
#: mit dem goldenen Schnitt nachsetzt.
_STUETZSTELLEN = 720
_GOLDEN = (math.sqrt(5.0) - 1.0) / 2.0


def gleitwinkel(phi: float, delta: float, alpha: float, beta: float, *,
                aktiv: bool) -> Optional[float]:
    """
    Die Neigung ϑ der ebenen Gleitfläche in rad: wo der Keil den grössten
    aktiven oder den kleinsten passiven Erddruck gibt (Kap. 14.5). Ohne
    Kohäsion -- derselbe Keil, aus dem :func:`aktiv` und :func:`passiv`
    kommen; ϑ hängt dann weder von γ noch von H ab. Ohne Reibung (φ = 0,
    undrainiert) treibt der Keil nur über seine Kohäsion: dann zählt sie.
    None, wo das Extremum am Rand läge -- der Keil hätte keine Ecke.
    """
    if phi > 0.0:
        gamma, c = 1.0, 0.0
    else:
        gamma, c = 0.0, 1.0
    hoch = math.pi / 2.0 - max(alpha, 0.0)
    if aktiv:
        tief = max(phi, beta)
    else:
        tief = beta
        hoch = min(hoch, math.pi / 2.0 - phi + delta - alpha)
    rand = 1e-7 * (hoch - tief)
    tief, hoch = tief + rand, hoch - rand
    if hoch <= tief:
        return None
    vorzeichen = -1.0 if aktiv else 1.0

    def wert(theta: float) -> float:
        return vorzeichen * keilkraft(phi, delta, alpha, beta, theta, aktiv=aktiv,
                                      gamma=gamma, c=c)

    return _kleinstes(wert, tief, hoch)


def _kleinstes(wert: Callable[[float], float], tief: float, hoch: float) -> Optional[float]:
    """Wo ``wert`` zwischen ``tief`` und ``hoch`` am kleinsten ist -- None am Rand."""
    schritt = (hoch - tief) / _STUETZSTELLEN
    stellen = [tief + i * schritt for i in range(_STUETZSTELLEN + 1)]
    werte = [wert(x) for x in stellen]
    i = min(range(len(werte)), key=werte.__getitem__)
    if i in (0, len(werte) - 1):
        return None
    a, b = stellen[i - 1], stellen[i + 1]
    x1, x2 = b - _GOLDEN * (b - a), a + _GOLDEN * (b - a)
    f1, f2 = wert(x1), wert(x2)
    while b - a > 1e-12:
        if f1 <= f2:
            b, x2, f2 = x2, x1, f1
            x1 = b - _GOLDEN * (b - a)
            f1 = wert(x1)
        else:
            a, x1, f1 = x1, x2, f2
            x2 = a + _GOLDEN * (b - a)
            f2 = wert(x2)
    return 0.5 * (a + b)


# ===========================================================================
# Tabelle 10.6: Caquot-Kérisel
# ===========================================================================

#: Tabelle 10.6 des Buches, für eine lotrechte Wand und waagrechtes Gelände:
#: φ' in Grad, je Zeile K_ph nach Caquot-Kérisel mit gekrümmter Gleitfläche
#: für δ = −1/2, −2/3 und −1 · φ'. Abgelesen; zwischen den Zeilen linear.
TABELLE_PHI: Tuple[float, ...] = (15.0, 17.5, 20.0, 22.5, 25.0, 27.5, 30.0, 32.5, 35.0, 37.5,
                                  40.0, 45.0)
TABELLE_ANTEILE: Tuple[float, ...] = (0.5, 2.0 / 3.0, 1.0)
TABELLE_CAQUOT_KERISEL: Tuple[Tuple[float, float, float], ...] = (
    (1.97, 2.06, 2.13),
    (2.24, 2.35, 2.46),
    (2.56, 2.71, 2.85),
    (2.89, 3.15, 3.34),
    (3.39, 3.69, 3.93),
    (3.95, 4.31, 4.68),
    (4.63, 5.18, 5.63),
    (5.49, 6.23, 6.86),
    (6.57, 7.68, 8.48),
    (7.96, 9.37, 10.7),
    (9.77, 11.8, 13.7),
    (15.5, 19.7, 24.2),
)


def caquot_kerisel(phi_grad: float, anteil: float) -> Optional[float]:
    """
    K_ph nach Caquot-Kérisel aus Tabelle 10.6, für δ = −anteil · φ' --
    None, wo die Tabelle nicht reicht: ausserhalb von φ' = 15° bis 45° oder
    für einen Anteil, den sie nicht hat.
    """
    spalte = next((j for j, a in enumerate(TABELLE_ANTEILE) if abs(a - anteil) < 1e-9), None)
    if spalte is None or not TABELLE_PHI[0] <= phi_grad <= TABELLE_PHI[-1]:
        return None
    i = min(bisect_right(TABELLE_PHI, phi_grad) - 1, len(TABELLE_PHI) - 2)
    unten, oben = TABELLE_CAQUOT_KERISEL[i][spalte], TABELLE_CAQUOT_KERISEL[i + 1][spalte]
    anteil_zeile = (phi_grad - TABELLE_PHI[i]) / (TABELLE_PHI[i + 1] - TABELLE_PHI[i])
    return unten + anteil_zeile * (oben - unten)
