"""
opencivil/nachweis/verankerung.py -- die Verankerungslänge eines Betonstahls (SIA 262:2025, 5.2.5).

VERANTWORTUNG:
Wie lang ein Stab sein muss, damit er seine Kraft an den Beton abgibt:
die rechnerische Überdeckung c_d (5.2.5.3, (105)), die Verankerungslänge
der Näherungsstufe 2 (5.2.5.6, (108)) -- die Richtwerte der Tabelle 19 sind
in der Fassung 2025 gestrichen -- und die Minderung um 15·Ø mit Endhaken
oder unter Querdruck (5.2.5.8), nie unter 10·Ø. Dazu die Wahl, wie ein
Stab endet (:class:`Endausbildung`).

Was ein Stab an Länge hat, sagt der Nachweis, der ihn verankert; hier
steht nur, was er braucht.

EINHEITEN:
SI-Basis: m, Pa. Gleichung (108) ist empirisch: Ø und c_d gehen in mm
ein, σ_sd und f_ck in N/mm².
"""

from __future__ import annotations

from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert

REFERENZ_C_D = "SIA 262:2025, 5.2.5.3, (105)"
REFERENZ = "SIA 262:2025, 5.2.5.6, (108)"
REFERENZ_HAKEN = "SIA 262:2025, 5.2.5.8"

#: Die Spannung, auf die sich (108) bezieht, in Pa.
BEZUG_SPANNUNG = 435e6

#: So viele Durchmesser braucht ein Stab mindestens (108; 5.2.5.8).
MINDESTENS = 10.0

#: Um so viele Durchmesser darf die Länge mit Endhaken oder unter Querdruck kürzer sein (5.2.5.8).
HAKEN = 15.0

#: c_d ist höchstens so viele Durchmesser (105).
DECKEL = 3.75

#: k_cp bei guten Verbundbedingungen (5.2.5.6): Stäbe nahe der unteren Begrenzung (5.2.5.3).
K_CP_GUT = 1.0


class Endausbildung(Wahl):
    """Wie die Stäbe am Rand enden."""

    GERADE = "gerade"
    HAKEN = "haken"
    AUFGEBOGEN = "aufgebogen"

    @property
    def beschriftung(self) -> str:
        return beschriftung({Endausbildung.GERADE: T("gerade"),
                             Endausbildung.HAKEN: T("mit Endhaken"),
                             Endausbildung.AUFGEBOGEN: T("aufgebogen")}[self])

    @property
    def erklaerung(self) -> str:
        return {Endausbildung.GERADE: T("Der Stab endet gerade: er braucht die ganze "
                                        "Verankerungslänge."),
                Endausbildung.HAKEN: T("Ein Endhaken von mindestens 135° mit einem Schenkel von "
                                       "5·Ø, mindestens 50 mm: die Verankerungslänge darf um 15·Ø "
                                       "kürzer sein."),
                Endausbildung.AUFGEBOGEN: T("Der Stab ist am Rand nach oben gebogen: der "
                                            "lotrechte Schenkel zählt zur Länge.")}[self]


def rechnerische_ueberdeckung(*, c_s: float, c_x: float, c_y: float, durchmesser: float) -> float:
    """``c_d = min(0.5·c_s; c_x; c_y; 3.75·Ø)`` (105) -- c_s der lichte Abstand der Stäbe."""
    return min(0.5 * c_s, c_x, c_y, DECKEL * durchmesser)


def verankerungslaenge(*, durchmesser: float, sigma_sd: float, f_ck: float, c_d: float,
                       k_cp: float = K_CP_GUT) -> float:
    """
    ``l_bd`` nach (108), mindestens 10·Ø -- in m. ``sigma_sd`` und ``f_ck``
    in Pa, ``durchmesser`` und ``c_d`` in m; die Gleichung rechnet in mm und
    N/mm².
    """
    phi = durchmesser * 1e3
    laenge = (50.0 * k_cp * phi * (sigma_sd / BEZUG_SPANNUNG) ** 1.5 * (25e6 / f_ck) ** 0.5
              * (phi / 20.0) ** (1.0 / 3.0) * (1.5 * phi / (c_d * 1e3)) ** 0.5)
    return max(laenge, MINDESTENS * phi) / 1e3


def gemindert(l_bd: float, durchmesser: float) -> float:
    """Mit Endhaken oder unter Querdruck: ``max(l_bd − 15·Ø; 10·Ø)`` (5.2.5.8)."""
    return max(l_bd - HAKEN * durchmesser, MINDESTENS * durchmesser)


def schreiben(p: Protokoll, w: Zwischenwerte, *, durchmesser: Wert, sigma_sd: Wert, f_ck: Wert,
              c_s: Wert, c_x: Wert, c_y: Wert, haken: bool,
              k_cp: float = K_CP_GUT) -> Wert:
    """
    c_d (105), l_bd (108) und mit ``haken`` die Minderung (5.2.5.8), je mit
    ihrer Zeile. Zurück kommt die nötige Länge.
    """
    phi = durchmesser.groesse.si
    c_d = w.laenge("c_d", "c_d", rechnerische_ueberdeckung(
        c_s=c_s.groesse.si, c_x=c_x.groesse.si, c_y=c_y.groesse.si, durchmesser=phi), stellen=1)
    p.formel(c_d, r"\min\left[0.5 \cdot @c_s;\ @c_x;\ @c_y;\ 3.75 \cdot @phi\right]",
             {"c_s": c_s, "c_x": c_x, "c_y": c_y, "phi": durchmesser},
             titel=T("Rechnerische Überdeckung"), referenz=REFERENZ_C_D,
             name="Rechnerische Überdeckung für die Verankerung")
    l_bd = w.laenge("l_bd", "l_{bd}", verankerungslaenge(
        durchmesser=phi, sigma_sd=sigma_sd.groesse.si, f_ck=f_ck.groesse.si,
        c_d=c_d.groesse.si, k_cp=k_cp), stellen=0)
    p.formel(l_bd, rf"\max\left[50 \cdot {k_cp:.1f} \cdot @phi \cdot "
             r"\left(\frac{@sigma_sd}{435}\right)^{3/2} \cdot \left(\frac{25}{@f_ck}\right)^{1/2}"
             r" \cdot \left(\frac{@phi}{20}\right)^{1/3} \cdot "
             r"\left(\frac{1.5 \cdot @phi}{@c_d}\right)^{1/2};\ 10 \cdot @phi\right]",
             {"phi": durchmesser, "sigma_sd": sigma_sd, "f_ck": f_ck, "c_d": c_d},
             empirisch={"phi": MM, "sigma_sd": N_PRO_MM2, "f_ck": N_PRO_MM2, "c_d": MM},
             titel=T("Verankerungslänge eines geraden Stabs"), referenz=REFERENZ,
             name="Verankerungslänge nach Näherungsstufe 2")
    if not haken:
        return l_bd
    kurz = w.laenge("l_bd_haken", r"l_{bd,red}", gemindert(l_bd.groesse.si, phi), stellen=0)
    p.formel(kurz, r"\max\left[@l_bd - 15 \cdot @phi;\ 10 \cdot @phi\right]",
             {"l_bd": l_bd, "phi": durchmesser},
             titel=T("Mit Endhaken: um 15·Ø kürzer, mindestens 10·Ø"), referenz=REFERENZ_HAKEN,
             name="Verankerungslänge mit Endhaken")
    return kurz

