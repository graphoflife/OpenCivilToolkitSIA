"""
opencivil/fundament/ausbildung.py -- was am Fundament gewählt ist, statt es nachzuweisen.

VERANTWORTUNG:
Nach den Kräften an der Sohle schreibt die Rechnung des Fundaments
(:meth:`~.bauteil.Betonfundament.rechnen_und_schreiben`) auf, was kein
Nachweis ist (Benutzer, 2026-12-21):

- die Steifigkeit gegenüber dem Boden, je Richtung K (Buch, Kap. 11.3).
  Unter 0.1 ist das Fundament nicht starr: die Pressung ist nicht eben, und
  die Setzung, die es bindet, rechnet schlaff -- ein Hinweis;
- die Stabenden der unteren Bewehrung, je Richtung (:class:`~.bauteil.Stabende`):
  so lang, dass jeder Stab f_yd verankert, auch wo er weniger trägt. Die
  Verankerung beginnt 3·d_v vom Rand der Stütze (SIA 262:2025, 5.5.3.7;
  beim Streifen sinngemäss) und braucht l_bd nach (108) mit σ_sd = f_yd.
  Fasst die gerade Länge bis vor den Rand sie nicht, ist der Stab dort
  aufgebogen, und reicht auch das nicht, oben weitergeführt; der Bogen
  zählt mit (nach Vorgabe, nicht nachgeschlagen);
- Hinweise, wo die Bewehrung eine Regel nicht einhält: der grösste Abstand
  der Stäbe (5.5.3.1) und die Bewehrung quer zur anderen (5.5.3.2).

Bis 2026-12-21 waren Steifigkeit, Verankerung, Stababstand und
Querbewehrung Nachweise. Die Hinweise sagt die Herleitung der Rechnung und
die Zusammenfassung unter den Nachweisen (:attr:`~.bauteil.Fundamentbefund.hinweise`);
die Stabenden zeichnet der Schnitt (:mod:`opencivil.web.fundamentdaten`).

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

from typing import Dict, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.fundament.bauteil import Betonfundament, Fundamentbefund, Stabende
from opencivil.fundament.gemeinsam import a_s_schreiben, d_mittel_schreiben, d_schreiben
from opencivil.fundament.geometrie import Form, quer
from opencivil.fundament.herleitung import meter, stuetze
from opencivil.fundament.pressung import REFERENZ_STEIFIGKEIT, STARR, steifigkeit
from opencivil.nachweis import konstruktive_regeln, verankerung
from opencivil.querschnitt.platte import Richtung

REFERENZ_ANKER = "SIA 262:2025, 5.5.3.7"


def schreiben(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll) -> None:
    """Steifigkeit, Stabenden und Regeln der Bewehrung -- in die Herleitung und in den Befund."""
    richtungen = (Richtung.X,) if b.geometrie.streifen else (Richtung.X, Richtung.Y)
    b.K = _steifigkeit(f, b, e, p, richtungen)
    p.titel(T("Stabenden"))
    p.text(T("Jeder Stab ist so lang, dass er f_yd verankert, auch wo er weniger trägt."))
    for r in richtungen:
        b.stabenden[r] = _stabende(f, b, e, p, r)
    _regeln(f, b, e, p)


def _hinweis(b: Fundamentbefund, p: Protokoll, satz: str) -> None:
    """Ein Hinweis: in der Herleitung und unter den Nachweisen."""
    p.hinweis(satz)
    b.hinweise.append(satz)


def _steifigkeit(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll,
                 richtungen: Sequence[Richtung]) -> Dict[Richtung, float]:
    """
    K je Richtung (Kap. 11.3), mit E des Betons und M_E des Bodens unter der
    Sohle; beim Anzug zählt die mittlere Dicke V_F/A (nach Vorgabe, nicht
    nachgeschlagen). Der Streifen nur quer: längs ist er endlos.
    """
    g = b.geometrie
    w = Zwischenwerte(f"{f.rechnung.id}.steifigkeit")
    p.titel(T("Steifigkeit gegenüber dem Boden"))
    if g.form is Form.ANZUG:
        dicke = meter(w, "d_m", "d_m", b.V_F / g.A)
        p.wert(dicke, titel=T("Mittlere Dicke, Volumen durch Fläche der Sohle"))
    else:
        dicke = e["h"]
    K: Dict[Richtung, float] = {}
    for r in richtungen:
        k = r.value
        laenge = e[f"B_{k}"]
        K[r] = steifigkeit(E=e.g("E_cm").si, M_E=e.g("M_E").si, d=dicke.groesse.si,
                           l=laenge.groesse.si)
        p.formel(w.zahl(f"K_{k}", "K" if g.streifen else f"K_{k}", K[r], stellen=4),
                 r"\frac{1}{12} \cdot \frac{@E}{@M_E} \cdot \left(\frac{@d}{@l}\right)^{3}",
                 {"E": e["E_cm"], "M_E": e["M_E"], "d": dicke, "l": laenge},
                 titel=T("Relative Steifigkeit"), referenz=REFERENZ_STEIFIGKEIT,
                 name="Relative Steifigkeit")
    werte = dict(grenze=STARR, stelle=normstelle(REFERENZ_STEIFIGKEIT))
    if min(K.values()) < STARR:
        _hinweis(b, p, T("Das Fundament ist gegenüber dem Boden nicht starr, K < {grenze} "
                         "({stelle}): Die Pressung ist nicht eben, und die Setzung rechnet "
                         "schlaff, unter der Mitte.", **werte))
    else:
        p.text(T("Das Fundament ist starr, K ≥ {grenze} ({stelle}): Es drückt eben auf den "
                 "Boden.", **werte))
    return K


def _stabende(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll,
              r: Richtung) -> Stabende:
    """Wie die unteren Stäbe in ``r`` am Rand enden -- siehe Dateikopf."""
    g, bew = b.geometrie, b.bewehrung
    k = r.value
    w = Zwischenwerte(f"{f.rechnung.id}.anker_{k}")
    if not g.streifen:
        p.titel(T("Stabenden in {r}", r=k), ebene=3)
    d_v = d_schreiben(p, w, e, b, r, e["h"]) if g.streifen else d_mittel_schreiben(p, w, e, b)
    anfang_si = min(g.c(r) / 2.0 + 3.0 * d_v.groesse.si, g.B(r) / 2.0)
    anfang = meter(w, "x_A", "x_A", anfang_si)
    p.formel(anfang, r"\min\left[\frac{@c}{2} + 3 \cdot @d_v;\ \frac{@B}{2}\right]",
             {"c": stuetze(e, r is Richtung.X), "d_v": d_v, "B": e[f"B_{k}"]},
             titel=T("Beginn der Verankerung, von der Achse"), referenz=REFERENZ_ANKER,
             name="Beginn der Verankerung")
    gerade_si = max(0.0, g.B(r) / 2.0 - bew.c_R - anfang_si)
    gerade = w.laenge("l_g", "l_g", gerade_si, stellen=0)
    p.formel(gerade, r"\max\left[\frac{@B}{2} - @c_R - @x_A;\ 0\right]",
             {"B": e[f"B_{k}"], "c_R": e["c_R"], "x_A": anfang},
             titel=T("Gerade Länge bis vor den Rand"), name="Gerade Länge der Verankerung")
    c_s = w.laenge("c_s", "c_s", bew.s[r] - bew.phi[r], stellen=0)
    p.formel(c_s, r"@s - @phi", {"s": e[f"s_{k}"], "phi": e[f"phi_{k}"]},
             titel=T("Lichter Abstand der Stäbe"), name="Lichter Abstand")
    c_y = e["c_u"]
    if bew.davor(r) > 0.0:
        c_y = w.laenge("c_y", "c_y", bew.c_u + bew.davor(r), stellen=0)
        p.formel(c_y, r"@c_u + @phi_u", {"c_u": e["c_u"], "phi_u": e[f"phi_{quer(r).value}"]},
                 titel=T("Überdeckung unter der Lage"), name="Überdeckung unter der Lage")
    l_bd = verankerung.schreiben(p, w, durchmesser=e[f"phi_{k}"], sigma_sd=e["f_yd"],
                                 f_ck=e["f_ck"], c_s=c_s, c_x=e["c_R"], c_y=c_y)
    noetig = l_bd.groesse.si
    if gerade_si >= noetig:
        p.text(T("Die Stäbe enden gerade: Die Länge bis vor den Rand fasst l_bd."))
        return Stabende(r, noetig, gerade_si)
    oben = bew.c_o if bew.oben else bew.c_u
    hoechstens = max(0.0, g.hoehe_im_schnitt(r, g.B(r) / 2.0) - bew.c_u - oben)
    if gerade_si + hoechstens >= noetig:
        schenkel = w.laenge("l_s", "l_s", noetig - gerade_si, stellen=0)
        p.formel(schenkel, r"@l_bd - @l_g", {"l_bd": l_bd, "l_g": gerade},
                 titel=T("Am Rand aufgebogen: Der lotrechte Schenkel bringt den Rest"),
                 name="Aufgebogener Schenkel")
        return Stabende(r, noetig, gerade_si, schenkel.groesse.si)
    schenkel = w.laenge("l_s", "l_s", hoechstens, stellen=0)
    h_rand = e["h_R"] if g.form is Form.ANZUG else e["h"]
    if bew.oben:
        p.formel(schenkel, r"@h - @c_u - @c_o", {"h": h_rand, "c_u": e["c_u"], "c_o": e["c_o"]},
                 titel=T("Am Rand aufgebogen, so hoch es geht"), name="Aufgebogener Schenkel")
    else:
        p.formel(schenkel, r"@h - 2 \cdot @c_u", {"h": h_rand, "c_u": e["c_u"]},
                 titel=T("Am Rand aufgebogen, so hoch es geht – oben mit der Überdeckung von "
                         "unten"), name="Aufgebogener Schenkel")
    rest = noetig - gerade_si - hoechstens
    weiter = w.laenge("l_o", "l_o", rest, stellen=0)
    p.formel(weiter, r"@l_bd - @l_g - @l_s", {"l_bd": l_bd, "l_g": gerade, "l_s": schenkel},
             titel=T("Oben weitergeführt: der Rest"), name="Oben weitergeführter Schenkel")
    breite = max(0.0, g.B(r) - 2.0 * bew.c_R)
    if rest > breite:
        werte = dict(fehlt=(rest - breite) * 1e3)
        _hinweis(b, p, T("Die Querbewehrung lässt sich im Fundament nicht ganz verankern: Auch "
                         "aufgebogen und oben über die ganze Breite fehlen {fehlt:.0f} mm.", **werte)
                 if g.streifen else
                 T("Die Stäbe in {r} lassen sich im Fundament nicht ganz verankern: Auch "
                   "aufgebogen und oben über die ganze Breite fehlen {fehlt:.0f} mm.", r=k,
                   **werte))
    return Stabende(r, noetig, gerade_si, hoechstens, min(rest, breite), rest <= breite)


def _regeln(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll) -> None:
    """Der grösste Abstand der Stäbe je Lage (5.5.3.1) und die Bewehrung quer zur anderen (5.5.3.2)."""
    g, bew = b.geometrie, b.bewehrung
    w = Zwischenwerte(f"{f.rechnung.id}.regeln")
    p.titel(T("Regeln der Bewehrung"))
    vorher = len(b.hinweise)
    s_max = w.laenge("s_max", "s_{max}", konstruktive_regeln.groesste_teilung(g.h), stellen=0)
    p.formel(s_max, rf"\min\left[{konstruktive_regeln.TEILUNG_IN_DICKEN} \cdot @h;\ "
                    r"300\,\mathrm{mm}\right]", {"h": e["h"]},
             titel=T("Grösster Abstand der Stäbe"), referenz=konstruktive_regeln.REFERENZ_TEILUNG,
             name="Grösster Stababstand")
    lagen = [("s_x", bew.s[Richtung.X]), ("s_y", bew.s[Richtung.Y])]
    if bew.oben:
        lagen.append(("s_o", bew.s_o))
    for zeichen, s in lagen:
        if s > s_max.groesse.si + 1e-9:
            _hinweis(b, p, T("Die Stäbe liegen weiter auseinander, als die Norm vorsieht: "
                             "{zeichen} = {s:.0f} mm, höchstens {s_max:.0f} mm ({stelle}).",
                             zeichen=zeichen, s=s * 1e3, s_max=s_max.groesse.si * 1e3,
                             stelle=normstelle(konstruktive_regeln.REFERENZ_TEILUNG)))
    a_s = {r: a_s_schreiben(p, w, e, r).groesse.si for r in (Richtung.X, Richtung.Y)}
    anteil = konstruktive_regeln.QUER_ANTEIL
    paare = ([(Richtung.Y, Richtung.X)] if g.streifen else
             [(Richtung.X, Richtung.Y), (Richtung.Y, Richtung.X)])
    for r, q in paare:
        if a_s[r] < anteil * a_s[q] - 1e-12:
            werte = dict(anteil=anteil * 100, a=a_s[r] * 1e6, b=a_s[q] * 1e6,
                         stelle=normstelle(konstruktive_regeln.REFERENZ_QUER))
            _hinweis(b, p, T("Die Längsbewehrung ist weniger als {anteil:.0f} % der "
                             "Querbewehrung: {a:.0f} gegen {b:.0f} mm²/m ({stelle}).", **werte)
                     if g.streifen else
                     T("Die Bewehrung in {r} ist weniger als {anteil:.0f} % derjenigen in {q}: "
                       "{a:.0f} gegen {b:.0f} mm²/m ({stelle}).", r=r.value, q=q.value, **werte))
    if len(b.hinweise) == vorher:
        p.text(T("Abstand der Stäbe und Bewehrung quer zur anderen halten die Regeln ein."))
