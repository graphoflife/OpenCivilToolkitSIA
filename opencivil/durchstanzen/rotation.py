"""
opencivil/durchstanzen/rotation.py -- die Plattenrotation an der Stütze, SIA 262:2025, 4.3.6.4.

VERANTWORTUNG:
ψ je Richtung und die massgebende (4.3.6.4.1), mit allem, was dazu gehört
-- r_s, die Breite der Stützstreifen und die Momente in ihnen, m_sd und
m_Rd --, je mit seiner Herleitung. Nachweis und Kennzahl
(:class:`~opencivil.durchstanzen.nachweis.Stuetzenrechnung`) rechnen sie bei
der Stützenkraft, die sie gerade prüfen. Bis 2026-12-11 stand das mitten in
der Stützenrechnung.

DIE PLATTENROTATION (4.3.6.4.2):
In Näherungsstufe 1 ist ``m_sd/m_Rd = 1``; in Stufe 2 kommen die Momente im
Stützstreifen aus den Gleichungen (62) bis (65), in Stufe 3 gibt sie der
Benutzer an, und in (60) steht 1.2 statt 1.5 als erster Faktor; an Rand- und
Eckstützen gilt dann r_s ≥ 2/3 · b_sr (4.3.6.4.8). ``r_s = 0.22 · l`` in den
Stufen 1 und 2 (4.3.6.4.4). Massgebend ist die grössere Rotation der beiden
Richtungen. Für Wandende und Wandecke nennt 4.3.6.4.7 keine Momente; dort
rechnet Stufe 2 wie Stufe 1, und die Herleitung sagt es.

DIE BREITE DER STÜTZSTREIFEN (4.3.6.4.6, Figur 25):
``b_s = 1.5 · √(r_sx · r_sy) ≤ l_min``. Ein Streifen senkrecht zum Rand einer
Randstütze und die Randstreifen einer Eckstütze sind auf ``b_sr`` begrenzt:
die Breite, die zwei Linien unter 45° von den inneren Ecken der Stütze am
Plattenrand einschliessen, ``b_sr = b_x + 2 · (b_y + a_y)`` für den Streifen
in y, entsprechend in x. An der Randstütze ist der Streifen
``min[b_s; b_sr]`` breit. An der Eckstütze schneidet ihn quer der zweite
Rand ab: die halbe Breite ``min[b_s; b_sr]/2`` innen, zum zweiten Rand hin
nur bis zu ihm, ``b_x/2 + a_x`` für den Streifen in y, höchstens ebenso viel.
Bis 2026-11-14 lag er an der Ecke symmetrisch um die Achse, bis zu 50 %
breiter, als Figur 25 ihn zeigt.

DIE KRAFT IN m_sd (Benutzer, 2026-11-26):
Die Gleichungen (62) bis (65) rechnen mit der ganzen Auflagerkraft ``V_d``,
ohne die Last innerhalb des Nachweisschnitts abzuziehen. Die Norm sagt nicht
ausdruecklich, welches V_d dort gilt; der Abzug nach 4.3.6.2.6 ist erlaubt,
nicht verlangt. Das Skript «Stahlbeton II, 7.4 Platten» (Kaufmann, FS 2026,
Folie 28) verknuepft m_sd mit der Stuetzenreaktion: die Momente im
Stuetzstreifen entstehen aus der ganzen Stuetzenkraft. Das liegt auf der
sicheren Seite. Den Abzug behaelt die Querkraft im Nachweis, in (66) und
(67) und am aeusseren Schnitt. Bis 2026-11-25 kam m_sd aus V_d,red -- bei
einer Bodenplatte mit 150 kN/m² Bodenpressung bis 7 % zu viel Widerstand,
bei einer Decke unter 1 %.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING, Dict, List, Optional, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KNM_PRO_M, MM2_PRO_M, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.durchstanzen import stufen
from opencivil.durchstanzen.flaeche import Mass, Randbreite
from opencivil.durchstanzen.stelle import Durchstanzstelle, Naeherungsstufe, wirksame_stufe
from opencivil.querschnitt.platte import Richtung
from opencivil.querschnitt.werkstoffgesetz import BLOCKANTEIL

if TYPE_CHECKING:
    from opencivil.durchstanzen.nachweis import Stuetzenschnitt

#: ``r_s = R_S · l`` in den Näherungsstufen 1 und 2 (SIA 262:2025, 4.3.6.4.4).
R_S = 0.22


@dataclass(frozen=True)
class Rotation:
    """Die Plattenrotation in einer Richtung: r_s, m_sd/m_Rd und ψ."""

    richtung: Richtung
    r_s: float
    m_sd: Optional[float]
    m_Rd: Optional[float]
    psi: float


def plattenrotation(stelle: Durchstanzstelle, e: Eingaben, p: Protokoll, w: Zwischenwerte,
                    g: Stuetzenschnitt, V_d: Wert) -> Tuple[Tuple[Rotation, ...], Wert]:
    """
    ψ je Richtung und die massgebende, die grössere (4.3.6.4.1) -- bei der
    Stützenkraft ``V_d``, mit ``d`` und den Lagen, die ``g`` für ψ nennt
    (:attr:`~.nachweis.Stuetzenschnitt.rotation`).
    """
    s = stelle
    (d, hoehen), e_u, masse = g.rotation, g.e_u, g.masse
    p.titel(T("Plattenrotation"), ebene=3)
    if g.hoehe is not None:
        stufen.rotation_schreiben(p, g.hoehe)
    stufe = wirksame_stufe(s.flaeche, s.stufe)
    if stufe is not s.stufe:
        p.hinweis(T("Für {s.flaeche.lage.mehrzahl} nennt 4.3.6.4.7 keine Momente im "
                    "Stützstreifen: gerechnet wie in {stufe.beschriftung}, mit m_sd/m_Rd = 1.",
                    s=s, stufe=stufe))
    p.erklaerung(verbunden((
        stufe.beschriftung,
        {Naeherungsstufe.EINS: T("für regelmässig gestützte Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2 "
                                   "ohne grosse Umlagerung: m_sd/m_Rd = 1."),
           Naeherungsstufe.ZWEI: T("die mittleren Momente im Stützstreifen nach den Gleichungen "
                                   "(62) bis (65)."),
           Naeherungsstufe.DREI: T("r_s und die mittleren Momente im Stützstreifen aus einer "
                                   "Berechnung nach der Elastizitätstheorie; in (60) steht 1.2 "
                                   "statt 1.5 als erster Faktor.")}[stufe]), ": "))
    f_yd, E_s = e[s.stahl.eingabename("f_yd")], e[s.stahl.eingabename("E_s")]
    r_s: Dict[Richtung, Wert] = {}
    for r in (Richtung.X, Richtung.Y):
        k = r.value
        if stufe is Naeherungsstufe.DREI:
            rand = s.flaeche.randbreite(r, masse)
            r_s[r] = e[f"r_s{k}"] if rand is None else _r_s_am_rand(e, p, w, r, rand)
        else:
            r_s[r] = w.laenge(f"r_s{k}", f"r_{{s{k}}}", R_S * e.g(f"l_{k}").si, stellen=0)
            p.formel(r_s[r], rf"{R_S} \cdot @l", {"l": e[f"l_{k}"]},
                     titel=T("Abstand zum Momentennullpunkt in {k}", k=k),
                     referenz="SIA 262:2025, 4.3.6.4.4", name="Abstand zum Momentennullpunkt")
    m_sd: Dict[Richtung, Optional[Wert]] = {Richtung.X: None, Richtung.Y: None}
    m_Rd: Dict[Richtung, Optional[Wert]] = {Richtung.X: None, Richtung.Y: None}
    if stufe is not Naeherungsstufe.EINS:
        for r in (Richtung.X, Richtung.Y):
            m_Rd[r] = _m_Rd(s, e, p, w, r, hoehen[r])
        if stufe is Naeherungsstufe.ZWEI:
            m_sd = _m_sd(s, e, p, w, r_s, e_u, masse, V_d)
        else:
            m_sd = {Richtung.X: e["m_sdx"], Richtung.Y: e["m_sdy"]}
    faktor = stufe.faktor
    rotationen: List[Rotation] = []
    psis: Dict[Richtung, Wert] = {}
    for r in (Richtung.X, Richtung.Y):
        k = r.value
        eingaben = {"r_s": r_s[r], "d": d, "f_yd": f_yd, "E_s": E_s}
        if m_sd[r] is None:
            verhaeltnis = 1.0
            vorlage = rf"{faktor} \cdot \frac{{@r_s}}{{@d}} \cdot \frac{{@f_yd}}{{@E_s}}"
        else:
            verhaeltnis = max(0.0, m_sd[r].groesse.si) / m_Rd[r].groesse.si
            vorlage = (rf"{faktor} \cdot \frac{{@r_s}}{{@d}} \cdot \frac{{@f_yd}}{{@E_s}} "
                       r"\cdot \left(\frac{@m_sd}{@m_Rd}\right)^{3/2}")
            eingaben.update({"m_sd": m_sd[r], "m_Rd": m_Rd[r]})
        psi_si = (faktor * r_s[r].groesse.si / d.groesse.si * f_yd.groesse.si / E_s.groesse.si
                  * verhaeltnis ** 1.5)
        psis[r] = w.zahl(f"psi_{k}", rf"\psi_{k}", psi_si, stellen=4)
        p.formel(psis[r], vorlage, eingaben, titel=T("Plattenrotation in {k}", k=k),
                 referenz="SIA 262:2025, 4.3.6.4.1, (60)", name="Plattenrotation")
        if m_sd[r] is not None and verhaeltnis > 1.0:
            p.hinweis(T("m_sd > m_Rd in {k}: die Biegebewehrung im Stützstreifen genügt nicht – "
                        "der Biegenachweis gehört dazu.", k=k))
        rotationen.append(Rotation(r, r_s[r].groesse.si,
                                   None if m_sd[r] is None else m_sd[r].groesse.si,
                                   None if m_Rd[r] is None else m_Rd[r].groesse.si, psi_si))
    psi = w.zahl("psi", r"\psi", max(x.groesse.si for x in psis.values()), stellen=4)
    p.formel(psi, r"\max\left[@psi_x;\ @psi_y\right]",
             {"psi_x": psis[Richtung.X], "psi_y": psis[Richtung.Y]},
             titel=T("Massgebende Plattenrotation: die grössere"),
             referenz="SIA 262:2025, 4.3.6.4.1")
    return tuple(rotationen), psi


def _m_Rd(s: Durchstanzstelle, e: Eingaben, p: Protokoll, w: Zwischenwerte, r: Richtung,
          d_r: Wert) -> Wert:
    """
    Der Biegewiderstand je Meter im Stützstreifen, aus dem
    Kräftegleichgewicht (Spannungsblock).
    """
    k = r.value
    phi, teilung = e.g(f"phi_{k}").si, e.g(f"s_{k}").si
    a_s_si = math.pi * phi ** 2 / 4.0 / teilung
    a_s = w.wert(f"a_s{k}", f"a_{{s,{k}}}", Groesse.aus_si(a_s_si, MM2_PRO_M), 0,
                 T("Bewehrung in {k} je Meter", k=k))
    p.formel(a_s, rf"\frac{{\pi \cdot @phi^{{2}}}}{{4 \cdot @s}}",
             {"phi": e[f"phi_{k}"], "s": e[f"s_{k}"]}, titel=T("Bewehrung in {k} je Meter", k=k),
             name="Biegebewehrung im Stützstreifen je Meter")
    f_yd, f_cd = e[s.stahl.eingabename("f_yd")], e[s.beton.eingabename("f_cd")]
    x_si = a_s_si * f_yd.groesse.si / (BLOCKANTEIL * f_cd.groesse.si)
    x = w.laenge(f"x_{k}", f"x_{k}", x_si)
    p.formel(x, rf"\frac{{@a_s \cdot @f_yd}}{{{BLOCKANTEIL} \cdot @f_cd}}",
             {"a_s": a_s, "f_yd": f_yd, "f_cd": f_cd},
             titel=T("Druckzonenhöhe in {k}, je Meter", k=k),
             referenz="SIA 262:2025, 4.2.1.5, Figur 12",
             name="Druckzonenhöhe im Stützstreifen")
    m_si = a_s_si * f_yd.groesse.si * (d_r.groesse.si - BLOCKANTEIL * x_si / 2.0)
    if m_si <= 0.0:
        raise ValueError(T("Die Biegebewehrung in {k} ist zu stark für diese Platte: Die Druckzone "
                           "wäre x = {x} mm hoch bei d = {d} mm, und es bliebe kein "
                           "Biegewiderstand. Die Platte dicker machen oder weniger Bewehrung "
                           "wählen.", k=k, x=x.formatiert(), d=d_r.formatiert()))
    m = w.wert(f"m_Rd{k}", f"m_{{Rd,{k}}}", Groesse.aus_si(m_si, KNM_PRO_M), 1)
    p.formel(m, rf"@a_s \cdot @f_yd \cdot \left(@d - \frac{{{BLOCKANTEIL} \cdot @x}}{{2}}\right)",
             {"a_s": a_s, "f_yd": f_yd, "d": d_r, "x": x},
             titel=T("Biegewiderstand im Stützstreifen in {k}", k=k),
             referenz="SIA 262:2025, 4.3.6.4.5; 4.2.1.5, Figur 12",
             name="Biegewiderstand im Stützstreifen")
    return m


def _m_sd(s: Durchstanzstelle, e: Eingaben, p: Protokoll, w: Zwischenwerte,
          r_s: Dict[Richtung, Wert], e_u: Tuple[float, float], masse: Dict[str, float],
          V_d: Wert) -> Dict[Richtung, Optional[Wert]]:
    """
    Die mittleren Momente im Stützstreifen in Näherungsstufe 2 (4.3.6.4.7),
    aus der ganzen Auflagerkraft ``V_d`` -- siehe Dateikopf.
    """
    l_min = min(e.g("l_x").si, e.g("l_y").si)
    frei = 1.5 * math.sqrt(r_s[Richtung.X].groesse.si * r_s[Richtung.Y].groesse.si)
    b_s = w.laenge("b_s", "b_s", min(frei, l_min), T("Breite des Stützstreifens"), stellen=0)
    p.formel(b_s, r"\min\left[1.5 \cdot \sqrt{@r_sx \cdot @r_sy};\ @l_min\right]",
             {"r_sx": r_s[Richtung.X], "r_sy": r_s[Richtung.Y],
              "l_min": w.laenge("l_min", "l_{min}", l_min, T("Die kleinere Spannweite"),
                                stellen=0)},
             titel=T("Breite des Stützstreifens"), referenz="SIA 262:2025, 4.3.6.4.6, (61)")
    if l_min < frei:
        p.text(T("l_min ist hier die kleinere der beiden eingegebenen Spannweiten, je die "
                 "grössere der angrenzenden. Ist ein angrenzendes Feld kürzer, gilt seine "
                 "Spannweite, und b_s wird kleiner (4.3.6.4.6)."))
    if e.g("q_d").si > 0.0:
        p.erklaerung(T("m_sd kommt aus der ganzen Auflagerkraft V_d: Die Momente im Stützstreifen"
                       " entstehen aus der ganzen Stützenkraft, wie im Modell des Skripts "
                       "«Stahlbeton II, 7.4 Platten» (Folie 28). Die Last innerhalb des "
                       "Nachweisschnitts zieht nur die Querkraft im Nachweis ab (4.3.6.2.6)."))
    V = V_d.groesse.si
    ergebnis: Dict[Richtung, Optional[Wert]] = {}
    for r, e_i in ((Richtung.X, e_u[0]), (Richtung.Y, e_u[1])):
        k = r.value
        e_w = w.laenge(f"e_u{k}", f"e_{{u,{k}}}", abs(e_i), stellen=0)
        g = s.flaeche.momentengleichung(r, masse)
        rand = s.flaeche.randbreite(r, masse)
        breite = b_s if rand is None else _breite_am_rand(p, w, r, b_s, rand)
        m_si = max(V * (1.0 / 8.0 + abs(e_i) / (g.teiler * breite.groesse.si)), g.mindest * V)
        m = w.wert(f"m_sd{k}", f"m_{{sd,{k}}}", Groesse.aus_si(m_si, KNM_PRO_M), 1)
        nenner = r"2 \cdot @b" if g.teiler == 2.0 else "@b"
        vorlage = rf"@V_d \cdot \left(\frac{{1}}{{8}} + \frac{{@e}}{{{nenner}}}\right)"
        if g.mindest:
            vorlage = rf"\max\left[{vorlage};\ {g.mindest:g} \cdot @V_d\right]"
        p.formel(m, vorlage, {"V_d": V_d, "e": e_w, "b": breite},
                 titel=T("Mittleres Moment im Stützstreifen in {k}", k=k),
                 referenz=f"SIA 262:2025, 4.3.6.4.7, {g.nummer}",
                 name="Mittleres Moment im Stützstreifen")
        ergebnis[r] = m
    return ergebnis


def _mass(w: Zwischenwerte, mass: Mass) -> Wert:
    was = (T("Abstand der Stütze vom Plattenrand") if mass.name.startswith("a_")
           else T("Abmessung der Stütze"))
    return w.laenge(mass.name, mass.zeichen, mass.wert, was, stellen=0)


def _b_sr(p: Protokoll, w: Zwischenwerte, r: Richtung, rand: Randbreite) -> Wert:
    """b_sr des Streifens in ``r``: zwischen den Linien unter 45° (Figur 25) -- siehe Kopf."""
    quer, laengs, a = rand.quer, rand.laengs, rand.abstand
    b_sr = w.laenge(f"b_sr{r.value}", f"b_{{sr,{r.value}}}",
                    quer.wert + 2.0 * (laengs.wert + a.wert),
                    T("Grenze der Breite des Stützstreifens am Plattenrand"), stellen=0)
    p.formel(b_sr, r"@quer + 2 \cdot \left(@laengs + @a\right)",
             {"quer": _mass(w, quer), "laengs": _mass(w, laengs),
              "a": _mass(w, a)},
             titel=T("Grenze der Breite des Stützstreifens in {r.value} am Plattenrand: zwischen "
                     "den Linien unter 45° von den inneren Ecken der Stütze", r=r),
             referenz="SIA 262:2025, 4.3.6.4.6, Figur 25",
             name="Breite des Stützstreifens am Plattenrand")
    return b_sr


def _breite_am_rand(p: Protokoll, w: Zwischenwerte, r: Richtung, b_s: Wert,
                    rand: Randbreite) -> Wert:
    """
    Die Breite eines Streifens, den der Plattenrand begrenzt: höchstens
    b_sr, an der Ecke vom zweiten Rand abgeschnitten -- siehe Dateikopf.
    """
    k = r.value
    b_sr = _b_sr(p, w, r, rand)
    halb = min(b_s.groesse.si, b_sr.groesse.si) / 2.0
    if rand.zweiter is None:
        breite = w.laenge(f"b_s{k}", f"b_{{s,{k}}}", 2.0 * halb,
                          T("Breite des Stützstreifens in {k}", k=k), stellen=0)
        p.formel(breite, r"\min\left[@b_s;\ @b_sr\right]", {"b_s": b_s, "b_sr": b_sr},
                 titel=T("Breite des Stützstreifens in {k}, senkrecht zum Rand", k=k),
                 referenz="SIA 262:2025, 4.3.6.4.6, Figur 25",
                 name="Breite des Stützstreifens senkrecht zum Rand")
        return breite
    quer, zweiter = rand.quer, rand.zweiter
    breite = w.laenge(f"b_s{k}", f"b_{{s,{k}}}",
                      halb + min(halb, quer.wert / 2.0 + zweiter.wert),
                      T("Breite des Stützstreifens in {k}", k=k), stellen=0)
    haelfte = r"\frac{\min\left[@b_s;\ @b_sr\right]}{2}"
    p.formel(breite, rf"{haelfte} + \min\left[{haelfte};\ \frac{{@quer}}{{2}} + @a\right]",
             {"b_s": b_s, "b_sr": b_sr, "quer": _mass(w, quer),
              "a": _mass(w, zweiter)},
             titel=T("Breite des Randstreifens in {k}: innen die halbe, aussen bis zum zweiten "
                     "Plattenrand", k=k),
             referenz="SIA 262:2025, 4.3.6.4.6, Figur 25",
             name="Breite des Randstreifens an der Eckstütze")
    return breite


def _r_s_am_rand(e: Eingaben, p: Protokoll, w: Zwischenwerte, r: Richtung,
                 rand: Randbreite) -> Wert:
    """In Stufe 3 an Rand- und Eckstützen: r_s mindestens 2/3 · b_sr (4.3.6.4.8)."""
    k = r.value
    eingabe = e[f"r_s{k}"]
    b_sr = _b_sr(p, w, r, rand)
    r_s = w.laenge(f"r_s{k}", f"r_{{s{k}}}",
                   max(eingabe.groesse.si, 2.0 / 3.0 * b_sr.groesse.si),
                   T("Abstand zum Momentennullpunkt in {k}", k=k), stellen=0)
    p.formel(r_s, r"\max\left[@r_s;\ \frac{2}{3} \cdot @b_sr\right]",
             {"r_s": eingabe, "b_sr": b_sr},
             titel=T("Abstand zum Momentennullpunkt in {k}: am Plattenrand mindestens 2/3 · b_sr",
                     k=k), referenz="SIA 262:2025, 4.3.6.4.8",
             name="Abstand zum Momentennullpunkt am Plattenrand")
    return r_s
