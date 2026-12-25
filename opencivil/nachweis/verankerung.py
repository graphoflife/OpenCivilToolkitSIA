"""
opencivil/nachweis/verankerung.py -- die Verankerungslänge eines Betonstahls (SIA 262:2025, 5.2.5).

VERANTWORTUNG:
Wie lang ein Stab sein muss, damit er seine Kraft an den Beton abgibt:
die rechnerische Überdeckung c_d (5.2.5.3, (105)) und die
Verankerungslänge der Näherungsstufe 2 (5.2.5.6, (108)), mindestens 10·Ø
-- die Richtwerte der Tabelle 19 sind in der Fassung 2025 gestrichen. Mit einem
Endhaken ist sie 15·Ø kürzer (5.2.5.8).

Was ein Stab an Länge hat, sagt, wer ihn verankert -- am Fundament die
Stabenden, so lang, dass sie f_yd verankern
(:mod:`opencivil.fundament.ausbildung`); hier steht nur, was er braucht.

EINHEITEN:
SI-Basis: m, Pa. Gleichung (108) ist empirisch: Ø und c_d gehen in mm
ein, σ_sd und f_ck in N/mm².
"""

from __future__ import annotations

from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert

REFERENZ_C_D = "SIA 262:2025, 5.2.5.3, (105)"
REFERENZ = "SIA 262:2025, 5.2.5.6, (108)"
REFERENZ_HAKEN = "SIA 262:2025, 5.2.5.8"

#: Die Spannung, auf die sich (108) bezieht, in Pa.
BEZUG_SPANNUNG = 435e6

#: So viele Durchmesser braucht ein Stab mindestens (108).
MINDESTENS = 10.0

#: c_d ist höchstens so viele Durchmesser (105).
DECKEL = 3.75

#: k_cp bei guten Verbundbedingungen (5.2.5.6): Stäbe nahe der unteren Begrenzung (5.2.5.3).
K_CP_GUT = 1.0

#: Und bei mässigen: Stäbe nahe der oberen Begrenzung.
K_CP_MAESSIG = 1.2

#: Um so viele Durchmesser ist ein Stab mit Endhaken kürzer, und wie lang er mindestens bleibt (5.2.5.8).
HAKEN, HAKEN_AB = 15.0, 10.0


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


def schreiben(p: Protokoll, w: Zwischenwerte, *, durchmesser: Wert, sigma_sd: Wert, f_ck: Wert,
              c_s: Wert, c_x: Wert, c_y: Wert, k_cp: float = K_CP_GUT) -> Wert:
    """c_d (105) und l_bd (108), je mit ihrer Zeile. Zurück kommt l_bd."""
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
    return l_bd


def haken_schreiben(p: Protokoll, w: Zwischenwerte, l_bd: Wert, durchmesser: Wert) -> Wert:
    """Was von ``l_bd`` bleibt, wo der Stab am Ende abgebogen ist."""
    phi = durchmesser.groesse.si
    l_h = w.laenge("l_bh", "l_{b,h}", max(l_bd.groesse.si - HAKEN * phi, HAKEN_AB * phi), stellen=0)
    p.formel(l_h, r"\max\left[@l - 15 \cdot @D;\ 10 \cdot @D\right]", {"l": l_bd, "D": durchmesser},
             titel=T("Mit Haken am Ende: 15 Durchmesser kürzer"), referenz=REFERENZ_HAKEN,
             name="Verankerungslänge mit Endhaken")
    return l_h
