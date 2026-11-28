"""
opencivil/boeschung/herleitung.py -- wie eine Böschung ihre Rechnung aufschreibt.

VERANTWORTUNG:
Die Böschung in Zahlen: was das Werkzeug annimmt, ihre Schichten mit ihrem
Boden (:func:`schichttabelle`), ihr Grundwasser, ihre Gleitkreise von Hand,
die ausgeschlossenen und die Suchraster -- zuletzt die Meldungen: rot, was
falsch ist, sonst als Hinweis; die Hinweise an einem Raster erst bei seinem
Nachweis. Dazu, was im Bericht über ihrer
Nachweistabelle steht (:func:`angaben`, :func:`kreistabelle`). Die Lamellen
je Kreis und die Suche je Raster schreibt der Nachweis
(:mod:`~opencivil.boeschung.nachweis`).

EINHEITEN:
Orte in m, Raumlasten in kN/m³, Kohäsion und Scherfestigkeit in kPa, der
Reibungswinkel in Grad -- wie in der Maske.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Optional

from opencivil.boeschung.modell import WERTE, Boeschung, Linie, Suchraster
from opencivil.core.latex import Mathe, Zelle, als_text, fest
from opencivil.core.protokoll import GleichungBlock, Protokoll, TabellenBlock

if TYPE_CHECKING:
    from opencivil.boeschung.werk import Boeschungsbefund

#: Was das Werkzeug annimmt, in eigenen Worten.
ANNAHME = (
    "Eine Böschung im Schnitt, eben gerechnet: je Meter quer zum Schnitt. Jede Schicht ist "
    "durch die Linie ihrer Oberkante gezeichnet und reicht bis zur nächsten Linie darunter, "
    "die unterste ohne Ende; die oberste Linie ist das Gelände.")

#: Die Spalten der Bodenwerte: Feld, Kopf der Tabelle, Stellen.
SPALTEN = (("gamma", r"\gamma\ [\mathrm{kN/m^3}]", 1),
           ("gamma_g", r"\gamma_g\ [\mathrm{kN/m^3}]", 1),
           ("phi_k", r"\varphi'_k\ [^\circ]", 1),
           ("c_k", r"c'_k\ [\mathrm{kPa}]", 1),
           ("s_u", r"s_{u,k}\ [\mathrm{kPa}]", 1))


def schreiben(p: Protokoll, befund: "Boeschungsbefund") -> None:
    """Die ganze Herleitung -- nichts davon geht in den Befund ein, also still gar keine."""
    if p.still:
        return
    p.annahme(ANNAHME)
    b = befund.boeschung
    if b.schichten:
        kopf, zeilen = schichttabelle(b)
        p.tabelle(kopf, zeilen, titel="Schichten")
    p.text(_grundwasser(b.grundwasser))
    for kreise, titel in ((b.gleitkreise, "Gleitkreise von Hand"),
                          (b.ausschluesse, "Ausgeschlossene Gleitkreise")):
        if kreise:
            p.tabelle(["Gleitkreis", Mathe(r"x_M\ [\mathrm{m}]"), Mathe(r"y_M\ [\mathrm{m}]"),
                       Mathe(r"R\ [\mathrm{m}]")],
                      [[k.name, Mathe(fest(k.mitte[0], 2)), Mathe(fest(k.mitte[1], 2)),
                        Mathe(fest(k.r, 2))] for k in kreise], titel=titel)
    if b.ausschluesse:
        p.text("Jeder Gleitkörper, der mit der Hälfte seiner Fläche oder mehr in dem eines "
               "ausgeschlossenen Kreises liegt, fällt aus der Suche.")
    if b.raster:
        p.tabelle(["Suchraster", Mathe(r"x\ [\mathrm{m}]"), Mathe(r"y\ [\mathrm{m}]"),
                   Mathe(r"n_x \times n_y"), Mathe(r"r\ [\mathrm{m}]"), Mathe("n_r"),
                   Mathe(r"t_{min}\ [\mathrm{m}]"), "Suche"],
                  [_rasterzeile(r) for r in b.raster], titel="Suchraster")
    # Die grauen Hinweise an einem Raster stehen bei seinem Nachweis, nicht schon hier.
    for meldung in befund.meldungen + [m for m in befund.zu_kreisen if m.fehler]:
        (p.warnung if meldung.fehler else p.hinweis)(meldung.text)


def _rasterzeile(r: Suchraster) -> List[Zelle]:
    """Ein Suchraster in der Tabelle: wo es liegt, seine Mittelpunkte und Radien."""
    xs, ys = [x for x, _ in r.ecken] or [0.0], [y for _, y in r.ecken] or [0.0]
    return [r.name, _von_bis(min(xs), max(xs)), _von_bis(min(ys), max(ys)),
            Mathe(rf"{r.n_x} \times {r.n_y}"), _von_bis(r.r_min, r.r_max), Mathe(str(r.n_r)),
            Mathe(fest(r.t_min, 2)), "ja" if r.suchen else "nein"]


def _von_bis(von: float, bis: float) -> Zelle:
    """«0.00 … 10.00» -- eine Zahl, wo beide gleich sind."""
    if bis - von < 0.005:
        return Mathe(fest(von, 2))
    return Mathe(rf"{fest(von, 2)} \ldots {fest(bis, 2)}")


def schichttabelle(b: Boeschung) -> tuple:
    """
    Kopf und Zeilen der Schichten: je Schicht ihr Verhalten, die Werte ihres
    Bodens -- «–», wo ihr Verhalten einen Wert nicht liest -- und wie hoch
    ihre Oberkante liegt.
    """
    kopf: List[Zelle] = ["Schicht", "Verhalten", *(Mathe(k) for _, k, _ in SPALTEN),
                         Mathe(r"y\ [\mathrm{m}]")]
    zeilen = []
    for s in b.schichten:
        gilt = WERTE[s.boden.verhalten]
        zeilen.append([s.name, s.boden.verhalten.beschriftung,
                       *(Mathe(fest(getattr(s.boden, feld), stellen)) if feld in gilt else "–"
                         for feld, _, stellen in SPALTEN),
                       _hoehen(s.linie)])
    return kopf, zeilen


def _hoehen(linie: Linie) -> Zelle:
    """Wie hoch eine Linie liegt: von ihrem tiefsten bis zu ihrem höchsten Punkt, in m."""
    if not linie.punkte:
        return "–"
    ys = [y for _, y in linie.punkte]
    return _von_bis(min(ys), max(ys))


def _grundwasser(spiegel: tuple) -> str:
    """Ob und wo das Grundwasser steht, als Satz."""
    if not spiegel:
        return "Ohne Grundwasser."
    w = spiegel[0]
    ys = [y for _, y in w.punkte]
    if not ys:
        return f"Grundwasserspiegel {w.name}."
    wo = (f"auf y = {min(ys):.2f} m" if max(ys) - min(ys) < 0.005
          else f"zwischen y = {min(ys):.2f} und {max(ys):.2f} m")
    return f"Grundwasserspiegel {w.name}, {wo}."


def angaben(befund: "Boeschungsbefund") -> GleichungBlock:
    """Was im Bericht über der Tabelle steht: das Verfahren und die Faktoren des Nachweises."""
    f = befund.faktoren
    text = f"{befund.verfahren.beschriftung}, Festigkeit mit Bemessungswerten"
    return GleichungBlock(
        latex=(rf"{als_text(text)} \qquad \gamma_{{\varphi}} = {f.gamma_phi:.2f} \quad "
               rf"\gamma_c = {f.gamma_c:.2f} \quad \gamma_{{cu}} = {f.gamma_cu:.2f} \quad "
               rf"\gamma_R = {befund.gamma_R:.2f}"),
        titel="Angaben zur Böschung")


def kreistabelle(befund: "Boeschungsbefund") -> Optional[TabellenBlock]:
    """
    Je Gleitkreis von Hand und je Kreis, den ein Suchraster fand, sein
    Mittelpunkt, sein Radius und F: nach dem gewählten Verfahren und dem
    anderen mit Bemessungswerten, mit charakteristischen Werten zur Auskunft
    -- «–», wo er keinen Gleitkörper schneidet oder im Raster keiner zählt.
    None, solange die Böschung nicht rechnet.
    """
    faelle = [(k.kreis.name, k) for k in befund.kreise]
    faelle += [(f"{r.raster.name}, gesucht", r.kreis) for r in befund.raster]
    if not faelle:
        return None
    v = befund.verfahren
    zeilen = []
    for name, k in faelle:
        if k is None or k.koerper is None:
            zeilen.append([name, *(["–"] * 6 if k is None else [
                f"{k.kreis.mitte[0]:.2f}", f"{k.kreis.mitte[1]:.2f}", f"{k.kreis.r:.2f}",
                "–", "–", "–"])])
            continue
        zeilen.append([name, f"{k.kreis.mitte[0]:.2f}", f"{k.kreis.mitte[1]:.2f}",
                       f"{k.kreis.r:.2f}", _f(k.bemessung.F), _f(k.vergleich.F),
                       _f(k.charakteristisch.F)])
    return TabellenBlock(
        kopf=["Gleitkreis", "x_M [m]", "y_M [m]", "R [m]", f"F_d {v.beschriftung}",
              f"F_d {v.anderes.beschriftung}", f"F_k {v.beschriftung}"],
        zeilen=zeilen, titel="Gleitkreise", ausrichtung="lrrrrrr")


def _f(F: float) -> str:
    """F auf zwei Stellen -- ∞, wo nichts treibt."""
    return "∞" if math.isinf(F) else f"{F:.2f}"
