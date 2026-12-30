"""
opencivil/stabwerk/umhuellende.py -- der kleinste und der grösste Wert über mehrere Kombinationen.

VERANTWORTUNG:
Welche Kombinationen eines Balkensystems eine Umhüllende zusammenfasst
(:class:`Umfang`, :func:`kombinationen_im`), und was sie davon zeigt, in SI:

* je Stab die kleinste und die grösste Linie einer Grösse, an jeder Stelle
  mit der Kombination, aus der der Wert kommt (:func:`linien`);
* je Stab und über alle ihre Extremwerte (:func:`extremwerte_je_stab`,
  :func:`grenzen`) -- genau, aus den Extremwerten jeder Kombination, nicht
  aus den Stellen der Linie;
* je Lagerkraft und je Feld den massgebenden Wert (:func:`lager`,
  :func:`strengste_felder`).

Gerechnet wird nichts neu: jede Kombination ist schon gelöst, ihre Verläufe
hält der Befund (:class:`~opencivil.stabwerk.rechnung.Systembefund`). Gibt es
denselben Wert mehrmals, gilt die erste Kombination in der Folge des
Systems, die von Hand zuerst (:func:`~opencivil.stabwerk.verlauf.vorderste_extreme`).

Was zusammen wirken muss, darf man ihr nicht entnehmen: M und N an derselben
Stelle können aus zwei Kombinationen kommen.
"""

from __future__ import annotations

import math
from bisect import bisect_right
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.einheiten import glatt
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.stabwerk.felder import Feldwert, feldwerte
from opencivil.stabwerk.stellen import NULL
from opencivil.stabwerk.verlauf import vorderste_extreme

if TYPE_CHECKING:
    from opencivil.stabwerk.modell import Kombination
    from opencivil.stabwerk.rechnung import Lagerkraft, Systembefund

GEBRAUCH = (Grenzzustand.SELTEN, Grenzzustand.HAEUFIG, Grenzzustand.QUASISTAENDIG)

#: Näher beisammen sind zwei Grenzen von Stücken dieselbe -- in m.
_DIESELBE = 1e-9


class Umfang(Wahl):
    """
    Welche Kombinationen eine Umhüllende zusammenfasst. Der Text steht als
    Fall in einem Diagramm, wo sonst die Kennung eines Lastfalls oder einer
    Kombination steht.
    """

    TRAGSICHERHEIT = ("umhuellende:tragsicherheit", T("Umhüllende GZT"),
                      T("Der grösste und der kleinste Wert aus allen Kombinationen der Tragsicherheit"))
    GEBRAUCH = ("umhuellende:gebrauch", T("Umhüllende GZG"),
                T("Der grösste und der kleinste Wert aus allen Kombinationen des Gebrauchs"))
    SELTEN = ("umhuellende:selten", T("Umhüllende GZG selten"),
              T("Der grösste und der kleinste Wert aus den seltenen Kombinationen"))
    HAEUFIG = ("umhuellende:haeufig", T("Umhüllende GZG häufig"),
               T("Der grösste und der kleinste Wert aus den häufigen Kombinationen"))
    QUASISTAENDIG = ("umhuellende:quasi_staendig", T("Umhüllende GZG quasi-ständig"),
                     T("Der grösste und der kleinste Wert aus den quasi-ständigen Kombinationen"))
    EIGEN = ("umhuellende:eigen", T("Umhüllende, eigene Wahl"),
             T("Der grösste und der kleinste Wert aus den Kombinationen, die angeklickt sind"))

    @property
    def arten(self) -> Tuple[Grenzzustand, ...]:
        """Wofür ihre Kombinationen gelten -- bei der eigenen Wahl keine: sie nennt sie selbst."""
        return _ARTEN[self]


_ARTEN: Dict[Umfang, Tuple[Grenzzustand, ...]] = {
    Umfang.TRAGSICHERHEIT: (Grenzzustand.TRAGSICHERHEIT,), Umfang.GEBRAUCH: GEBRAUCH,
    Umfang.SELTEN: (Grenzzustand.SELTEN,), Umfang.HAEUFIG: (Grenzzustand.HAEUFIG,),
    Umfang.QUASISTAENDIG: (Grenzzustand.QUASISTAENDIG,), Umfang.EIGEN: ()}

#: Je Grenzzustand die Umhüllende seiner Kombinationen -- so stehen sie in Bericht und Zusammenfassung.
JE_ART = {arten[0]: umfang for umfang, arten in _ARTEN.items() if len(arten) == 1}


def kombinationen_im(umfang: Umfang, kombinationen: Sequence["Kombination"],
                     gewaehlt: Sequence[str] = ()) -> List[str]:
    """
    Die Namen der Kombinationen einer Umhüllenden, in der Folge des Systems
    -- bei der eigenen Wahl die Namen ``gewaehlt``, die es gibt.
    """
    if umfang is Umfang.EIGEN:
        return [k.name for k in kombinationen if k.name in gewaehlt]
    return [k.name for k in kombinationen if k.art in umfang.arten]


# ===========================================================================
# Je Stab
# ===========================================================================


@dataclass(frozen=True)
class Huellwert:
    """Ein Wert einer Umhüllenden: wo auf welchem Stab, wie gross, und aus welchem Fall."""

    stab: str
    x: float
    wert: float
    fall: str


@dataclass(frozen=True)
class Huellextrem:
    """Der kleinste und der grösste Wert einer Grösse."""

    kleinst: Huellwert
    groesst: Huellwert


@dataclass(frozen=True)
class Huellstelle:
    """Die beiden Linien an einer Stelle: ``(Wert, Fall)``."""

    x: float
    kleinst: Tuple[float, str]
    groesst: Tuple[float, str]


def extremwerte_je_stab(befund: "Systembefund", faelle: Sequence[str], groesse: str
                        ) -> Dict[str, Huellextrem]:
    """Je Stab der kleinste und der grösste Wert der Grösse über die Fälle."""
    je_stab: Dict[str, Tuple[List[Any], List[Any]]] = {}
    for fall in faelle:
        for stab, e in befund.extreme(fall, groesse).items():
            klein, gross = je_stab.setdefault(stab, ([], []))
            klein.append(((e.kleinst[0], fall), e.kleinst[1]))
            gross.append(((e.groesst[0], fall), e.groesst[1]))
    heraus = {}
    for stab, (klein, gross) in je_stab.items():
        ((x0, fall0), w0), _ = vorderste_extreme(klein)
        _, ((x1, fall1), w1) = vorderste_extreme(gross)
        heraus[stab] = Huellextrem(Huellwert(stab, x0, w0, fall0), Huellwert(stab, x1, w1, fall1))
    return heraus


def grenzen(je_stab: Mapping[str, Huellextrem]) -> Huellextrem:
    """Der kleinste und der grösste Wert über alle Stäbe -- bei gleichen der des ersten Stabs."""
    (klein, _), _ = vorderste_extreme([(e.kleinst, e.kleinst.wert) for e in je_stab.values()])
    _, (gross, _) = vorderste_extreme([(e.groesst, e.groesst.wert) for e in je_stab.values()])
    return Huellextrem(klein, gross)


def linien(befund: "Systembefund", faelle: Sequence[str], groesse: str, je_stab: int
           ) -> Dict[str, List[Huellstelle]]:
    """
    Je Stab die beiden Linien, zum Zeichnen: an beiden Seiten jeder Grenze,
    die ein Fall hat, dazwischen rund ``je_stab`` Stücke, und an den
    Extremwerten.
    """
    extreme = extremwerte_je_stab(befund, faelle, groesse)
    verlaeufe = {fall: befund.verlaeufe(fall) for fall in faelle}
    heraus = {}
    for stab, e in extreme.items():
        je_fall = [(fall, v[stab]) for fall, v in verlaeufe.items()]
        L = je_fall[0][1].L
        grenzen_ = _grenzen([i for _, v in je_fall for i in v.intervalle])
        anfaenge = [(fall, v, [i.x0 for i in v.intervalle]) for fall, v in je_fall]
        stellen = []
        for a, b in zip(grenzen_, grenzen_[1:]):
            mitte = (a + b) / 2
            polynome = [(fall, v.polynom(v.intervalle[max(bisect_right(x0, mitte) - 1, 0)], groesse))
                        for fall, v, x0 in anfaenge]
            n = max(1, math.ceil(je_stab * (b - a) / L))
            orte = {a + (b - a) * i / n for i in range(n + 1)}
            orte.update(w.x for w in (e.kleinst, e.groesst) if a < w.x < b)
            for x in sorted(orte):
                (f0, w0), (f1, w1) = vorderste_extreme([(fall, p(x)) for fall, p in polynome])
                stellen.append(Huellstelle(x, (w0, f0), (w1, f1)))
        heraus[stab] = stellen
    return heraus


def _grenzen(stuecke: Sequence[Any]) -> List[float]:
    """Alle Grenzen der Stücke, der Reihe nach, jede einmal."""
    heraus: List[float] = []
    for x in sorted({g for i in stuecke for g in (i.x0, i.x1)}):
        if not heraus or x - heraus[-1] > _DIESELBE:
            heraus.append(x)
    return heraus


# ===========================================================================
# Lager und Felder
# ===========================================================================


@dataclass(frozen=True)
class Huelllager:
    """Ein Lager über mehrere Fälle: je Wert seiner Lagerkraft ``(Wert, Fall)``, kleinst und grösst."""

    lager: "Lagerkraft"
    kleinst: Tuple[Tuple[float, str], ...]
    groesst: Tuple[Tuple[float, str], ...]


def lager(befund: "Systembefund", faelle: Sequence[str]) -> List[Huelllager]:
    """
    Je Zeile der Lagerkräfte (:meth:`~opencivil.stabwerk.rechnung.Systembefund.lagerkraefte`)
    ihre Extremwerte. Eine Zeile, die ein Fall nicht hat, zählt in ihm null:
    dort nimmt das Lager nichts auf.
    """
    je_fall = {fall: {k.wo: k for k in befund.lagerkraefte(befund.ergebnis.fall(fall))} for fall in faelle}
    zeilen: Dict[str, "Lagerkraft"] = {}
    for kraefte in je_fall.values():
        for wo, k in kraefte.items():
            zeilen.setdefault(wo, k)
    heraus = []
    for wo, muster in zeilen.items():
        paare = []
        for i in range(len(muster.werte)):
            paare.append(vorderste_extreme([
                (fall, kraefte[wo].werte[i] if wo in kraefte else 0.0)
                for fall, kraefte in je_fall.items()]))
        heraus.append(Huelllager(muster, tuple((w, f) for (f, w), _ in paare),
                                 tuple((w, f) for _, (f, w) in paare)))
    return heraus


def strengste_felder(befund: "Systembefund", faelle: Sequence[str], groessen: Sequence[str]
                     ) -> List[Tuple[Feldwert, str]]:
    """Je Feld und Durchbiegung der grösste Wert über die Fälle und sein Fall, das strengste L/w zuerst."""
    je_feld: Dict[Any, List[Tuple[Tuple[Feldwert, str], float]]] = {}
    for fall in faelle:
        for f in feldwerte(befund.verlaeufe(fall), groessen):
            je_feld.setdefault((f.groesse, f.feld), []).append(((f, fall), abs(f.wert)))
    werte = [vorderste_extreme(paare)[1][0] for paare in je_feld.values()]
    return sorted(werte, key=lambda w: glatt(w[0].verhaeltnis or math.inf, 6))


# ===========================================================================
# Was der Bericht ausschreibt
# ===========================================================================


def massgebende(befund: "Systembefund", kombinationen: Sequence["Kombination"],
                schnittgroessen: Sequence[str], durchbiegungen: Sequence[str]) -> List[str]:
    """
    Die Kombinationen, die im ganzen System etwas bestimmen, in seiner
    Folge: in der Tragsicherheit den kleinsten oder den grössten Wert einer
    Schnittgrösse, im Gebrauch je Art das strengste L/w.
    """
    gefunden = set()
    for art, umfang in JE_ART.items():
        faelle = kombinationen_im(umfang, kombinationen)
        if not faelle:
            continue
        if art is not Grenzzustand.TRAGSICHERHEIT:
            gefunden |= {fall for _, fall in strengste_felder(befund, faelle, durchbiegungen)[:1]}
            continue
        for groesse in schnittgroessen:
            g = grenzen(extremwerte_je_stab(befund, faelle, groesse))
            gefunden |= {w.fall for w in (g.kleinst, g.groesst) if abs(w.wert) > NULL}
    return [k.name for k in kombinationen if k.name in gefunden]
