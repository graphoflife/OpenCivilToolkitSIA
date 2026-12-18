"""
opencivil/boeschung/herleitung.py -- wie eine Böschung ihre Rechnung aufschreibt.

VERANTWORTUNG:
Die Böschung in Zahlen: was das Werkzeug annimmt, ihre Schichten mit ihrem
Boden (:func:`schichttabelle`), ihr Grundwasser und seine rasche Absenkung,
ihre Gleitkreise und Gleitpolygone von Hand, die ausgeschlossenen Kreise,
die Suchraster, die Lasten, Wände und Anker -- als unendlich lange
Böschung ihr Hang mit seinem Boden (:func:`hangtabelle`) --, dann die
Meldungen: rot, was falsch ist, sonst als Hinweis. Was an einem Gleitkreis,
Gleitpolygon oder Raster nicht stimmt, steht erst bei seinem Nachweis, rot
wie hier, und nur dort -- bis 2026-12-03 stand es zweimal, hier rot und
dort grau. Zuletzt, mit Erdbeben, woher seine
Ersatzkraft kommt (:func:`~opencivil.boeschung.erdbeben.schreiben`). Dazu,
was im Bericht über ihrer Nachweistabelle steht (:func:`angaben`,
:func:`gleittabelle`). Die Lamellen je Gleitkörper und die Suchen je Raster
schreibt der Nachweis (:mod:`~opencivil.boeschung.nachweis`).

EINHEITEN:
Orte in m, Raumlasten in kN/m³, Kohäsion, Scherfestigkeit und Lasten in
kPa, der Reibungswinkel in Grad, Kräfte eines Ankers in kN, einer Wand in
kN/m -- wie in der Maske.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Optional, Tuple, Union

from opencivil.boeschung import erdbeben, unendlich
from opencivil.boeschung.modell import (
    WANDWERTE, WERTE, Boden, Boeschung, Gleitkreis, Linie, Suchraster, Wand,
)
from opencivil.boeschung.unendlich import Hang, Hangbefund
from opencivil.boeschung.verfahren import Lamellenverfahren
from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, Zelle, als_text, formeltext
from opencivil.core.protokoll import GleichungBlock, Protokoll, TabellenBlock, Zwischenwerte
from opencivil.core.sprache import T, aufgezaehlt, verbunden

if TYPE_CHECKING:
    from opencivil.boeschung.werk import Boeschungsbefund, Gleitergebnis

#: Ein Befund der Böschung: der gezeichneten oder der unendlich langen.
Befund = Union["Boeschungsbefund", Hangbefund]

#: Was das Werkzeug annimmt, in eigenen Worten.
ANNAHME = (
    T("Eine Böschung im Schnitt, eben gerechnet: je Meter quer zum Schnitt. Jede Schicht ist "
      "durch die Linie ihrer Oberkante gezeichnet und reicht bis zur nächsten Linie darunter, die"
      " unterste ohne Ende; die oberste Linie ist das Gelände."))

#: Die Spalten der Bodenwerte: Feld, Kopf der Tabelle, Stellen.
SPALTEN = (("gamma", r"\gamma\ [\mathrm{kN/m^3}]", 1),
           ("gamma_g", r"\gamma_g\ [\mathrm{kN/m^3}]", 1),
           ("phi_k", r"\varphi'_k\ [^\circ]", 1),
           ("c_k", r"c'_k\ [\mathrm{kPa}]", 1),
           ("s_u", r"s_{u,k}\ [\mathrm{kPa}]", 1))


def schreiben(p: Protokoll, befund: Befund, basis: str) -> None:
    """
    Die ganze Herleitung -- nichts davon geht in den Befund ein, also still
    gar keine. ``basis``: die Kennung der Böschung, unter der die
    Zwischenwerte des Erdbebens stehen.
    """
    if p.still:
        return
    if isinstance(befund, Hangbefund):
        p.annahme(unendlich.ANNAHME)
        kopf, zeilen = hangtabelle(befund.hang)
        p.tabelle(kopf, zeilen, titel=T("Hang"))
        meldungen, beben = befund.meldungen, unendlich.ANNAHME_BEBEN
    else:
        _schnitt(p, befund.boeschung)
        # Was einen Fall betrifft, steht bei seinem Nachweis, nicht schon hier.
        faelle = {k.name for k in [*befund.kreise, *befund.polygone]} | {r.raster.name for r in befund.raster}
        meldungen = befund.meldungen + [m for m in befund.zu_teilen
                                        if m.fehler and not faelle.intersection(m.elemente)]
        beben = erdbeben.ANNAHME
    for meldung in meldungen:
        (p.warnung if meldung.fehler else p.hinweis)(meldung.text)
    if befund.ersatzkraft is not None:
        p.titel(T("Erdbeben"), ebene=3)
        erdbeben.schreiben(p, Zwischenwerte(f"{basis}.erdbeben"), befund.ersatzkraft, beben)


def _schnitt(p: Protokoll, b: Boeschung) -> None:
    """Die gezeichnete Böschung: was angenommen ist, Schichten, Wasser, Gleitflächen, Raster, Lasten, Wände, Anker."""
    p.annahme(ANNAHME)
    if b.schichten:
        kopf, zeilen = schichttabelle(b)
        p.tabelle(kopf, zeilen, titel=T("Schichten"))
    p.text(_grundwasser(b))
    for kreise, titel in ((b.gleitkreise, T("Gleitkreise von Hand")),
                          (b.ausschluesse, T("Ausgeschlossene Gleitkreise"))):
        if kreise:
            p.tabelle([T("Gleitkreis"), Mathe(r"x_M\ [\mathrm{m}]"), Mathe(r"y_M\ [\mathrm{m}]"),
                       Mathe(r"R\ [\mathrm{m}]")],
                      [[k.name, Mathe(fest(k.mitte[0], 2)), Mathe(fest(k.mitte[1], 2)),
                        Mathe(fest(k.r, 2))] for k in kreise], titel=titel)
    if b.ausschluesse:
        p.text(T("Jeder Gleitkörper, der mit der Hälfte seiner Fläche oder mehr in dem eines "
                 "ausgeschlossenen Kreises liegt, fällt aus der Suche."))
    if b.polygone:
        p.tabelle([T("Gleitpolygon"), Mathe(r"(x;\ y)\ [\mathrm{m}]")],
                  [[z.name, punkte(z.punkte)] for z in b.polygone], titel=T("Gleitpolygone von "
                                                                            "Hand"))
    if b.raster:
        p.tabelle([T("Suchraster"), Mathe(r"x\ [\mathrm{m}]"), Mathe(r"y\ [\mathrm{m}]"),
                   Mathe(r"n_x \times n_y"), Mathe(r"r\ [\mathrm{m}]"), Mathe("n_r"),
                   Mathe(r"t_{min}\ [\mathrm{m}]"), T("Suche"), T("Polygon")],
                  [_rasterzeile(r) for r in b.raster], titel=T("Suchraster"))
    _teile(p, b)


def _teile(p: Protokoll, b: Boeschung) -> None:
    """Die Lasten, Wände und Anker als Tabellen -- je nur, wo es sie gibt."""
    if b.lasten:
        p.tabelle([T("Last"), Mathe(r"x\ [\mathrm{m}]"), Mathe(r"q\ [\mathrm{kPa}]"), T("Art")],
                  [[l.name, _von_bis(l.x0, l.x1), Mathe(fest(l.q, 1)), l.art.beschriftung]
                   for l in b.lasten], titel=T("Lasten auf dem Gelände"))
    if b.waende:
        p.tabelle([T("Wand"), Mathe(T(r"Kopf\ (x;\ y)\ [\mathrm{{m}}]")), Mathe(T(r"Fuss\ (x;\ y)\ "
                                                                          r"[\mathrm{{m}}]")),
                   T("Widerstand"), Mathe(r"M_{Rd}\ [\mathrm{kNm/m}]"),
                   Mathe(r"V_{Rd}\ [\mathrm{kN/m}]"),
                   Mathe(r"R_d\ [\mathrm{kN/m}]")],
                  [_wandzeile(w) for w in b.waende], titel=T("Wände"))
    if b.anker:
        p.tabelle([T("Anker"), Mathe(T(r"Kopf\ (x;\ y)\ [\mathrm{{m}}]")),
                   Mathe(T(r"Ende\ (x;\ y)\ "
                                                                           r"[\mathrm{{m}}]")),
                   Mathe(r"P_0\ [\mathrm{kN}]"), Mathe(r"\gamma_A"), Mathe(r"R_k\ [\mathrm{kN}]"),
                   Mathe(r"\gamma_M"), Mathe(r"s\ [\mathrm{m}]"), Mathe(r"l_v\ [\mathrm{m}]")],
                  [[a.name, punkte((a.kopf,)), punkte((a.ende,)), Mathe(fest(a.P_0, 1)),
                    Mathe(fest(a.gamma_A, 2)), Mathe(fest(a.R_k, 1)), Mathe(fest(a.gamma_M, 2)),
                    Mathe(fest(a.abstand, 2)), Mathe(fest(a.l_v, 2))] for a in b.anker],
                  titel=T("Anker"))


def _wandzeile(w: Wand) -> List[Zelle]:
    """Eine Wand in der Tabelle: wo sie steht, wie ihr Widerstand zählt -- «–», wo er einen Wert nicht liest."""
    liest = WANDWERTE[w.widerstand]
    return [w.name, punkte((w.kopf,)), punkte((w.fuss,)), w.widerstand.beschriftung,
            *(Mathe(fest(getattr(w, f), 1)) if f in liest else "–" for f in ("M_Rd", "V_Rd", "R_d"))]


def _rasterzeile(r: Suchraster) -> List[Zelle]:
    """Ein Suchraster in der Tabelle: wo es liegt, seine Mittelpunkte und Radien."""
    xs, ys = [x for x, _ in r.ecken] or [0.0], [y for _, y in r.ecken] or [0.0]
    return [r.name, _von_bis(min(xs), max(xs)), _von_bis(min(ys), max(ys)),
            Mathe(rf"{r.n_x} \times {r.n_y}"), _von_bis(r.r_min, r.r_max), Mathe(str(r.n_r)),
            Mathe(fest(r.t_min, 2)), T("ja") if r.suchen else T("nein"),
            T("ja") if r.polygon else T("nein")]


def punkte(punkte: tuple) -> str:
    """Die Punkte eines Polygonzugs: «(0.00; 4.00), (3.00; 1.20) und (9.00; 6.00)», in m -- «keine» ohne."""
    teile = [f"({ort(x)}; {ort(y)})" for x, y in punkte]
    if len(teile) < 2:
        return teile[0] if teile else T("keine")
    return aufgezaehlt(teile)


def ort(x: float) -> str:
    """Eine Koordinate in m im Text, mit echtem Minus: «−0.02»."""
    return fest(x, 2).replace("-", "−")


def _von_bis(von: float, bis: float) -> Zelle:
    """«0.00 … 10.00» -- eine Zahl, wo beide gleich sind."""
    if bis - von < 0.005:
        return Mathe(fest(von, 2))
    return Mathe(rf"{fest(von, 2)} \ldots {fest(bis, 2)}")


def schichttabelle(b: Boeschung) -> tuple:
    """
    Kopf und Zeilen der Schichten: je Schicht ihr Boden, ihr Verhalten, die
    Werte ihres Bodens -- «–», wo ihr Verhalten einen Wert nicht liest -- und
    wie hoch ihre Oberkante liegt.
    """
    kopf: List[Zelle] = [T("Schicht"), T("Boden"), T("Verhalten"),
                         *(Mathe(k) for _, k, _ in SPALTEN),
                         Mathe(r"y\ [\mathrm{m}]")]
    return kopf, [[s.name, *_bodenzellen(s.boden), _hoehen(s.linie)] for s in b.schichten]


def hangtabelle(h: Hang) -> tuple:
    """
    Kopf und Zeile des Hangs: seine Neigung, die Tiefe der Gleitfläche und
    des Grundwasserspiegels -- «–» ohne Wasser --, sein Boden, das Verhalten
    und die Werte seines Bodens wie bei einer Schicht.
    """
    kopf: List[Zelle] = [Mathe(r"\alpha\ [^\circ]"), Mathe(r"t\ [\mathrm{m}]"), Mathe(r"t_w\ [\mathrm{m}]"),
                         T("Boden"), T("Verhalten"), *(Mathe(k) for _, k, _ in SPALTEN)]
    return kopf, [[Mathe(fest(h.alpha, 1)), Mathe(fest(h.t, 2)),
                   Mathe(fest(h.t_w, 2)) if h.t_w is not None else "–", *_bodenzellen(h.boden)]]


def _bodenzellen(boden: Boden) -> List[Zelle]:
    """
    Der Name eines Bodens, sein Verhalten und seine Werte -- «–», wo sein
    Verhalten einen Wert nicht liest.
    """
    gilt = WERTE[boden.verhalten]
    return [boden.name, boden.verhalten.beschriftung,
            *(Mathe(fest(getattr(boden, feld), stellen)) if feld in gilt else "–"
              for feld, _, stellen in SPALTEN)]


def _hoehen(linie: Linie) -> Zelle:
    """Wie hoch eine Linie liegt: von ihrem tiefsten bis zu ihrem höchsten Punkt, in m."""
    if not linie.punkte:
        return "–"
    ys = [y for _, y in linie.punkte]
    return _von_bis(min(ys), max(ys))


#: Was nach einer raschen Absenkung im Boden gilt, in eigenen Worten -- nach Vorgabe, nicht nachgeschlagen.
ABSENKUNG = (
    T("Das freie Wasser sinkt bis dorthin, das Wasser im Boden folgt nicht so rasch. Der "
      "Porenwasserdruck gilt darum vom Gelände an, wo dieses zwischen den beiden Spiegeln liegt; "
      "tiefer vom abgesenkten Spiegel, höher vom Spiegel vor der Absenkung (nach Vorgabe, nicht "
      "nachgeschlagen). Gerechnet ist nur der Zustand nach der Absenkung."))


def _grundwasser(b: Boeschung) -> str:
    """Ob und wo das Grundwasser steht, als Satz -- mit der raschen Absenkung, wo sie gezeichnet ist."""
    if not b.grundwasser:
        return T("Ohne Grundwasser.")
    satz = T("Grundwasserspiegel {spiegel}.", spiegel=_spiegel(b.grundwasser[0]))
    if b.absenkung:
        return verbunden((satz, T("Rasch abgesenkt auf {spiegel}: {ABSENKUNG}",
                                  spiegel=_spiegel(b.absenkung[0]), ABSENKUNG=ABSENKUNG)), " ")
    return satz


def _spiegel(w: Linie) -> str:
    """Ein Spiegel mit Namen und Höhe: «GW1, auf y = 4.00 m»."""
    ys = [y for _, y in w.punkte]
    if not ys:
        return w.name
    wo = (T("auf y = {y} m", y=ort(min(ys))) if max(ys) - min(ys) < 0.005
          else T("zwischen y = {von} und {bis} m", von=ort(min(ys)), bis=ort(max(ys))))
    return verbunden((w.name, wo), ", ")


def angaben(befund: Befund) -> GleichungBlock:
    """
    Was im Bericht über der Tabelle steht: die Verfahren -- oder, dass es
    eine unendlich lange Böschung ist -- und die Faktoren des Nachweises,
    mit Erdbeben dazu k_h und, wo es veränderliche Lasten gibt, ψ_2.
    """
    f, e = befund.faktoren, befund.ersatzkraft
    if isinstance(befund, Hangbefund):
        verfahren, veraenderliche = T("unendlich lange Böschung"), False
    else:
        b = befund.boeschung
        kreise, janbu = befund.verfahren.beschriftung, Lamellenverfahren.JANBU.beschriftung
        verfahren = (T("Kreise nach {kreise}, Polygone nach {janbu}", kreise=kreise, janbu=janbu)
                     if b.mit_kreisen and b.mit_polygonen else janbu if b.mit_polygonen else kreise)
        veraenderliche = b.mit_veraenderlichen
    text = (T("{verfahren}, Festigkeit mit Bemessungswerten, auch im Erdbeben", verfahren=verfahren)
            if e else T("{verfahren}, Festigkeit mit Bemessungswerten", verfahren=verfahren))
    lasten = rf"\gamma_Q = {f.gamma_Q:.2f} \quad " if veraenderliche else ""
    beben = ""
    if e is not None:
        beben = rf" \quad k_h = {e.k_h:.3f}" + (rf" \quad \psi_2 = {e.psi_2:.2f}" if veraenderliche else "")
    return GleichungBlock(
        latex=formeltext((als_text(text),
                          rf" \qquad \gamma_{{\varphi}} = {f.gamma_phi:.2f} \quad "
                          rf"\gamma_c = {f.gamma_c:.2f} \quad \gamma_{{cu}} = {f.gamma_cu:.2f} \quad "
                          rf"{lasten}\gamma_R = {befund.gamma_R:.2f}{beben}")),
        titel=T("Angaben zur Böschung"))


def gleittabelle(befund: Befund) -> Optional[TabellenBlock]:
    """
    Je Gleitkreis und Gleitpolygon von Hand, je Kreis, den ein Suchraster
    fand, und je Gleitpolygon seiner Polygonsuche: wo der Kreis liegt, das
    Verfahren und F -- mit Bemessungswerten, beim Kreis auch nach dem
    anderen Verfahren, mit charakteristischen Werten zur Auskunft. «–», wo
    einer keinen Gleitkörper hat. Der Hang hat eine Zeile mit seiner
    Neigung und Tiefe. None, solange die Böschung nicht rechnet.
    """
    if isinstance(befund, Hangbefund):
        return _hangzeile(befund)
    faelle: List[Tuple[str, Optional["Gleitergebnis"]]] = [
        (k.name, k) for k in [*befund.kreise, *befund.polygone]]
    for r in befund.raster:
        faelle.append((verbunden((r.name, T("gesucht")), ", "), r.kreis))
        if r.polygon is not None:
            faelle.append((r.polygon.name, r.polygon.polygon))
    if not faelle:
        return None
    zeilen = [[name, *_kreisort(k), *_sicherheiten(k)] for name, k in faelle]
    return TabellenBlock(
        kopf=[T("Gleitfläche"), "x_M [m]", "y_M [m]", "R [m]", T("Verfahren"), "F_d",
              verbunden(("F_d", befund.verfahren.anderes.beschriftung), " "), "F_k"],
        zeilen=zeilen, titel=T("Gleitflächen"), ausrichtung="lrrrlrrr")


def _hangzeile(befund: Hangbefund) -> Optional[TabellenBlock]:
    """
    Der Hang in der Tabelle: Neigung, Tiefen, F mit Bemessungswerten und
    charakteristisch -- None, solange er nicht rechnet.
    """
    erg = befund.ergebnis
    if erg is None:
        return None
    h = erg.hang
    return TabellenBlock(
        kopf=[T("Gleitfläche"), "α [°]", "t [m]", "t_w [m]", "F_d", "F_k"],
        zeilen=[[erg.name, f"{h.alpha:.1f}", f"{h.t:.2f}", f"{h.t_w:.2f}" if h.t_w is not None else "–",
                 _f(erg.bemessung.F), _f(erg.charakteristisch.F)]],
        titel=T("Gleitfläche"), ausrichtung="lrrrrr")


def _kreisort(k: Optional["Gleitergebnis"]) -> List[str]:
    """Mittelpunkt und Radius eines Kreises -- «–» beim Polygon und wo nichts gefunden ist."""
    if k is None or not isinstance(k.flaeche, Gleitkreis):
        return ["–"] * 3
    (xm, ym), r = k.flaeche.mitte, k.flaeche.r
    return [f"{xm:.2f}", f"{ym:.2f}", f"{r:.2f}"]


def _sicherheiten(k: Optional["Gleitergebnis"]) -> List[str]:
    """Verfahren und die drei F eines Gleitkörpers -- «–», wo es sie nicht gibt."""
    if k is None or k.koerper is None:
        return ["–"] * 4
    v = k.vergleich
    return [k.bemessung.verfahren.beschriftung, _f(k.bemessung.F), _f(v.F) if v else "–",
            _f(k.charakteristisch.F)]


def _f(F: float) -> str:
    """F auf zwei Stellen -- ∞, wo nichts treibt."""
    return "∞" if math.isinf(F) else f"{F:.2f}"
