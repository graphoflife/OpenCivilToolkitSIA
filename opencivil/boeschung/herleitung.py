"""
opencivil/boeschung/herleitung.py -- wie eine Böschung ihre Rechnung aufschreibt.

VERANTWORTUNG:
Die Böschung in Zahlen: was das Werkzeug annimmt, ihre Schichten mit ihrem
Boden (:func:`schichttabelle`), ihr Grundwasser -- zuletzt die Meldungen:
rot, was falsch ist, sonst als Hinweis.

EINHEITEN:
Orte in m, Raumlasten in kN/m³, Kohäsion und Scherfestigkeit in kPa, der
Reibungswinkel in Grad -- wie in der Maske.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from opencivil.boeschung.modell import WERTE, Boeschung, Linie
from opencivil.core.latex import Mathe, Zelle, fest
from opencivil.core.protokoll import Protokoll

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
    for meldung in befund.meldungen:
        (p.warnung if meldung.fehler else p.hinweis)(meldung.text)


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
    tief, hoch = min(ys), max(ys)
    if hoch - tief < 0.005:
        return Mathe(fest(tief, 2))
    return Mathe(rf"{fest(tief, 2)} \ldots {fest(hoch, 2)}")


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
