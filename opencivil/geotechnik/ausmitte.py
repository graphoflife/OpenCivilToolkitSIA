"""
opencivil/geotechnik/ausmitte.py -- die Ausmitte der Last an der Sohle: Kippen, Kern, wirksame Fläche.

VERANTWORTUNG:
Die drei Regeln, die SIA 267:2013 an die Ausmitte ``e = M/N`` der Last an
der Sohle eines Flachfundaments knüpft, je an einer Stelle, und die
Ausmitte selbst (:func:`ausmitte_schreiben`). Das Fundament aus Stahlbeton
(:mod:`opencivil.fundament`) prüft mit ihnen, der Grundbruch
(:mod:`opencivil.geotechnik.grundbruch`, :mod:`opencivil.geotechnik.kippen`)
seit 2026-12-18 ebenso.

- **Kippen** (8.5.3.6, (38), (39)): als Grenzzustand Typ 1 höchstens die
  Grenzausmitte e_gr, die doppelte Kernweite -- die Fuge klafft dann
  höchstens bis zur Achse des Fundaments. Beim Rechteck
  ``(e_x/B_x)² + (e_y/B_y)² ≤ 1/9``, beim Streifen ``|e| ≤ B/3``.
- **Kern** (8.5.4.7): im Gebrauch liegt die Resultierende höchstens auf
  der einfachen Kernweite, die Fuge klafft nicht. Die Norm nennt keine
  Formel. Aus der Trapezformel des Buchs (Lang, Huder, Amann, Puzrin,
  Kap. 11.4) folgt für das Rechteck die Raute
  ``|e_x|/B_x + |e_y|/B_y ≤ 1/6``: so bleibt die kleinste Eckpressung
  positiv. Beim Streifen ``|e| ≤ B/6``.
- **Wirksame Fläche** (Figur 4): je Richtung ``B' = B − 2·|e|``, die
  Fläche ``A' = B'_x · B'_y``, auf der die Last mittig steht.

Je Regel die Zahl und die Herleitung dazu. Ein Streifen ist ein Rechteck
ohne zweite Richtung: ohne ``B_y`` und ``e_y``. Eine Grenze der Ausmitte
zeigt die Herleitung in der Einheit der Ausmitte, die wirksame Breite in mm,
wo der Aufrufer keine andere nennt -- der Grundbruch rechnet in m.

Das Kippen ist ein Grenzzustand Typ 1: die Kombination, mit der es geprüft
wird, gehört nach Typ 1 gebildet (:data:`REFERENZ_TYP_1`) -- das sagt die
Herleitung dessen, der prüft.

DER GRAD:
Wie weit die Ausmitte in ihrer Richtung noch wachsen dürfte. Am Streifen
``e_gr/|e|``; am Rechteck die bezogene Ausmitte gegen ihre Grenze --
``1/3`` beim Kippen: (39) ist eine Ellipse, und die Wurzel ihrer linken
Seite wächst mit der Ausmitte linear.

EINHEITEN:
SI-Basis: m.
"""

from __future__ import annotations

import math
from typing import Optional, Tuple

from opencivil.core.einheiten import EINHEITSLOS, MM, Einheit, Groesse
from opencivil.core.einheiten import M as M_EINHEIT
from opencivil.core.nachweis import Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert

#: Der Kern: die Resultierende liegt innerhalb, solange ``|e_x|/B_x + |e_y|/B_y`` höchstens
#: so viel ist -- beim Streifen ``|e|/B`` (Kap. 11.4 des Buchs).
KERN = 1.0 / 6.0

#: Die Grenze des Kippens, bezogen: die doppelte Kernweite (SIA 267:2013, 8.5.3.6, (38)).
KIPPGRENZE = 2.0 * KERN

REFERENZ_KIPPEN = "SIA 267:2013, 8.5.3.6, (38)"
REFERENZ_KIPPEN_RECHTECK = "SIA 267:2013, 8.5.3.6, (39)"
REFERENZ_KERN = "SIA 267:2013, 8.5.4.7"
REFERENZ_KERNFORM = "Kap. 11.4"
REFERENZ_WIRKSAM = "SIA 267:2013, Figur 4"

#: Wo die Beiwerte des Typs 1 stehen, nach denen die Kombination des Kippens gebildet ist.
REFERENZ_TYP_1 = "SIA 260:2013, Tabelle 1"


def bezogene_ausmitte(e_x: float, B_x: float, e_y: float = 0.0,
                      B_y: Optional[float] = None) -> float:
    """
    Die linke Seite von (39) unter der Wurzel gezogen,
    ``√((e_x/B_x)² + (e_y/B_y)²)`` -- ohne ``B_y`` ein Streifen,
    ``|e_x|/B_x``. Höchstens :data:`KIPPGRENZE`.
    """
    if B_y is None:
        return abs(e_x) / B_x
    return math.hypot(e_x / B_x, e_y / B_y)


def kernausmitte(e_x: float, B_x: float, e_y: float = 0.0, B_y: Optional[float] = None) -> float:
    """``|e_x|/B_x + |e_y|/B_y`` -- ohne ``B_y`` ein Streifen. Höchstens :data:`KERN`."""
    return abs(e_x) / B_x + (0.0 if B_y is None else abs(e_y) / B_y)


def wirksame_breite(B: float, e: float) -> float:
    """``B' = B − 2·|e|`` (Figur 4) -- null, wo die Resultierende ausserhalb liegt."""
    return max(0.0, B - 2.0 * abs(e))


def betrag_wert(w: Zwischenwerte, e: Wert, name: str) -> Wert:
    """``|e|`` als Wert, mit Betragsstrichen um das Zeichen."""
    return w.wert(name, rf"\left|{e.symbol}\right|", Groesse.aus_si(abs(e.groesse.si),
                                                                   e.groesse.anzeige),
                  e.stellen)


def _grenze(w: Zwischenwerte, name: str, symbol: str, si: float, e: Wert) -> Wert:
    """Die Grenze der Ausmitte ``e``, in derselben Einheit -- so liest man beide nebeneinander."""
    return w.wert(name, symbol, Groesse.aus_si(si, e.groesse.anzeige), e.stellen)


def ausmitte_schreiben(p: Protokoll, w: Zwischenwerte, *, M: Wert, N: Wert, name: str,
                       symbol: str) -> Wert:
    """
    Die Ausmitte ``e = M/N`` an der Sohle, in m, mit ihrer Zeile -- ``N``
    ist ein Druck, grösser als null (:func:`ausmitte`).
    """
    e = w.wert(name, symbol, Groesse.aus_si(M.groesse.si / N.groesse.si, M_EINHEIT), 3,
               T("Ausmitte der Last an der Sohle"))
    p.formel(e, r"\frac{@M}{@N}", {"M": M, "N": N}, titel=T("Ausmitte"),
             name="Ausmitte an der Sohle")
    return e


def kippen_schreiben(p: Protokoll, w: Zwischenwerte, *, e_x: Wert, B_x: Wert,
                     e_y: Optional[Wert] = None, B_y: Optional[Wert] = None) -> Vergleich:
    """
    Kippen (8.5.3.6): am Streifen ``|e| ≤ e_gr = B/3`` (38), am Rechteck die
    bezogene Ausmitte gegen 1/3 -- (39), gleichwertig. Zurück kommt der
    Vergleich; die Zeile des Grads schreibt, wer urteilt. e_gr steht in der
    Einheit der Ausmitte.
    """
    if B_y is None or e_y is None:
        betrag = betrag_wert(w, e_x, "e_betrag")
        e_gr = _grenze(w, "e_gr", "e_{gr}", KIPPGRENZE * B_x.groesse.si, e_x)
        p.formel(e_gr, r"\frac{@B}{3}", {"B": B_x},
                 titel=T("Grenzausmitte: die doppelte Kernweite"), referenz=REFERENZ_KIPPEN,
                 name="Grenzausmitte des Kippens am Streifen")
        vergleich = Vergleich(betrag, e_gr)
        vergleich.bedingung(p, T("Die Fuge klafft höchstens bis zur Achse"))
        return vergleich
    eta = w.zahl("eta_e", r"\eta_e", bezogene_ausmitte(e_x.groesse.si, B_x.groesse.si,
                                                       e_y.groesse.si, B_y.groesse.si),
                 stellen=3)
    p.formel(eta, r"\sqrt{\left(\frac{@e_x}{@B_x}\right)^{2} + \left(\frac{@e_y}{@B_y}\right)^{2}}",
             {"e_x": e_x, "B_x": B_x, "e_y": e_y, "B_y": B_y},
             titel=T("Bezogene Ausmitte"), referenz=REFERENZ_KIPPEN_RECHTECK,
             name="Bezogene Ausmitte am Rechteck")
    grenze = w.wert("eta_gr", r"\eta_{gr}", Groesse(KIPPGRENZE, EINHEITSLOS), 3)
    p.formel(grenze, r"\sqrt{\frac{1}{9}}", {}, titel=T("Grenze nach (39)"),
             referenz=REFERENZ_KIPPEN_RECHTECK)
    vergleich = Vergleich(eta, grenze)
    vergleich.bedingung(p, T("Die Fuge klafft höchstens bis zur Achse"))
    return vergleich


def kern_schreiben(p: Protokoll, w: Zwischenwerte, *, e_x: Wert, B_x: Wert,
                   e_y: Optional[Wert] = None, B_y: Optional[Wert] = None) -> Vergleich:
    """
    Der Kern (8.5.4.7): am Streifen ``|e| ≤ B/6``, am Rechteck
    ``|e_x|/B_x + |e_y|/B_y ≤ 1/6``. Zurück kommt der Vergleich.
    """
    if B_y is None or e_y is None:
        betrag = betrag_wert(w, e_x, "e_betrag")
        kern = _grenze(w, "e_K", "e_K", KERN * B_x.groesse.si, e_x)
        p.formel(kern, r"\frac{@B}{6}", {"B": B_x}, titel=T("Kernweite"),
                 referenz=REFERENZ_KERNFORM, name="Kernweite am Streifen")
        vergleich = Vergleich(betrag, kern)
        vergleich.bedingung(p, T("Die Resultierende liegt im Kern"))
        return vergleich
    eta = w.zahl("eta_K", r"\eta_K", kernausmitte(e_x.groesse.si, B_x.groesse.si,
                                                  e_y.groesse.si, B_y.groesse.si), stellen=3)
    p.formel(eta, r"\frac{\left|@e_x\right|}{@B_x} + \frac{\left|@e_y\right|}{@B_y}",
             {"e_x": e_x, "B_x": B_x, "e_y": e_y, "B_y": B_y},
             titel=T("Ausmitte, bezogen auf den Kern"), referenz=REFERENZ_KERNFORM,
             name="Ausmitte, bezogen auf den Kern des Rechtecks")
    grenze = w.wert("eta_K_gr", r"\eta_{K,gr}", Groesse(KERN, EINHEITSLOS), 3)
    p.formel(grenze, r"\frac{1}{6}", {}, titel=T("Rand des Kerns"), referenz=REFERENZ_KERNFORM)
    vergleich = Vergleich(eta, grenze)
    vergleich.bedingung(p, T("Die Resultierende liegt im Kern"))
    return vergleich


def wirksam_schreiben(p: Protokoll, w: Zwischenwerte, *, e: Wert, B: Wert, name: str,
                      symbol: str, einheit: Einheit = MM, stellen: int = 0,
                      laenge: bool = False) -> Wert:
    """
    Die wirksame Breite ``B' = B − 2·|e|`` einer Richtung (Figur 4), mit
    ihrer Zeile -- mit ``laenge`` die wirksame Länge: ihre Zeile heisst so,
    und in der Formelsammlung hat sie ihre eigene Seite, eine Seite rechnet
    ein Zeichen.
    """
    titel = T("Wirksame Länge") if laenge else T("Wirksame Breite")
    ergebnis = w.wert(name, symbol, Groesse.aus_si(wirksame_breite(B.groesse.si, e.groesse.si),
                                                   einheit), stellen, titel)
    p.formel(ergebnis, r"@B - 2 \cdot \left|@e\right|", {"B": B, "e": e},
             titel=titel, referenz=REFERENZ_WIRKSAM,
             name="Wirksame Länge der Sohle" if laenge else "Wirksame Breite der Sohle")
    return ergebnis


def ausmitte(N: float, M: float) -> Optional[float]:
    """``e = M/N`` in m -- ``None`` ohne Druck an der Sohle: dort gibt es keine Ausmitte."""
    return M / N if N > 0.0 else None


def ausmitten(N: float, M_x: float, M_y: float = 0.0) -> Optional[Tuple[float, float]]:
    """``(e_x, e_y)`` -- ``None`` ohne Druck an der Sohle."""
    return (M_x / N, M_y / N) if N > 0.0 else None
