"""
opencivil/stabwerk/herleitung.py -- wie ein Balkensystem seine Rechnung aufschreibt.

VERANTWORTUNG:
Die Herleitung der Steifigkeitsmethode, so dass man sie von Hand
nachrechnen kann: das System in Tabellen, die Ansaetze -- Steifigkeitsmatrix
eines Stabs, Drehung, Bettung, arbeitsgleiche Lasten, Gleichungssystem --,
die Matrizen mit Zahlen, solange sie klein genug sind, und je Lastfall und
Kombination die Verschiebungen der Knoten, die Kraefte an den Stabenden, die
Lagerkraefte, die Extremwerte und die Gleichgewichtsprobe.

WIE VIEL MIT ZAHLEN:
Die Matrix jedes Stabs bis :data:`STAEBE_MIT_MATRIX` Teilstaebe, die
Gesamtmatrix bis :data:`UNBEKANNTE_MIT_MATRIX` Unbekannte. Darueber stuende
eine Wand aus Zahlen, die niemand nachrechnet; die Tabellen gibt es immer.

EINHEITEN:
Laengen in m, Verschiebungen in mm, Drehungen in mrad, Kraefte in kN,
Momente in kNm -- in den Matrizen kN und m. Die Schnittgroessen mit den
Vorzeichen der Baustatik (:mod:`~opencivil.stabwerk.verlauf`).
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Sequence, Tuple

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, text_latex
from opencivil.core.protokoll import Protokoll
from opencivil.stabwerk import stab as st
from opencivil.stabwerk.matrix import dicht
from opencivil.stabwerk.modell import Halt, Stablast, System
from opencivil.stabwerk.system import SUMMEN, UNBESTIMMT, Ergebnis, Fall
from opencivil.stabwerk.verlauf import IN_DER_EBENE, grenzwerte, massgebender
from opencivil.stabwerk3d import stab as st3

if TYPE_CHECKING:
    from opencivil.stabwerk.rechnung import Balkensystem, Systembefund

#: Bis zu so vielen Teilstaeben steht die Matrix jedes einzelnen mit Zahlen da.
STAEBE_MIT_MATRIX = 6

#: Bis zu so vielen Unbekannten stehen Gesamtmatrix, Lastvektor und Loesung mit Zahlen da.
UNBEKANNTE_MIT_MATRIX = 12

#: Was die Steifigkeit und das Gleichgewicht annehmen.
ANNAHME = ("Steifigkeit: E_cm des Betons, E_a des Baustahls oder das E eines eigenen "
           "Materials; bei einem "
           "Querschnitt aus Platte oder Querschnittsanalyse wahlweise sein E_eq bei N und M, "
           "eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). Gerechnet am ungerissenen "
           "Querschnitt, wie die Norm es für die Analyse in der Regel vorsieht (4.1.4.1.3), "
           "aber ohne die Bewehrung und ohne Schubverformung. Gleichgewicht am unverformten "
           "System (Theorie 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein "
           "bleiben (4.1.3.2.2). Schlanke Druckglieder sind nach 4.3.7 nachzuweisen; eine "
           "Schiefstellung nach 4.1.3.2.3, (17) lässt sich als waagrechte Last ansetzen.")

#: Was die Durchbiegung w ist -- und was sie nicht ist.
DURCHBIEGUNG = ("Die Durchbiegung w misst jeder Stab gegen die Gerade zwischen seinen Enden. "
                "Die Norm misst gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim "
                "Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2): dasselbe nur, wo ein "
                "Stab von Auflager zu Auflager reicht – ein Knoten im Feld oder ein Kragarm "
                "geben hier weniger. Und w gilt kurzzeitig am ungerissenen Querschnitt, die "
                "untere Grenze (SIA 262:2025, 4.4.3.2.2); Risse und Kriechen fehlen.")

#: Das Gleichungssystem in Zeichen.
GLEICHUNGSSYSTEM_LATEX = (
    r"\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot "
    r"\mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}"
)

#: Von den Kraeften an den Stabenden zu den Schnittgroessen laengs des Stabs.
SCHNITTGROESSEN_LATEX = (
    r"N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad "
    r"\frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y "
    r"\qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m"
)

#: Die Biegelinie aus Moment und Normalkraft.
BIEGELINIE_LATEX = r"v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}"


def schreiben(p: Protokoll, system: "Balkensystem", befund: "Systembefund") -> None:
    """Die ganze Herleitung eines gerechneten Systems."""
    e = befund.ergebnis
    p.annahme(ANNAHME)
    p.annahme(DURCHBIEGUNG)
    _staebe(p, system, befund.gerechnet)
    _lager(p, befund.gerechnet)
    for m in e.meldungen:
        (p.warnung if m.fehler else p.hinweis)(m.text)
    if e.K is None:
        return
    _ansaetze(p, befund)
    unbekannte(p, e)
    if not e.faelle:
        return
    for fall in e.faelle:
        _fall(p, befund, fall)


# ===========================================================================
# Das System
# ===========================================================================


def _staebe(p: Protokoll, system: "Balkensystem", modell: System) -> None:
    knoten = {k.name: k for k in modell.knoten}
    name = {q.kennung: q.name for q in system.querschnitte}
    zeilen = []
    for stab in modell.staebe:
        a, b = knoten.get(stab.a), knoten.get(stab.b)
        if a is None or b is None:
            continue
        L = math.hypot(b.x - a.x, b.z - a.z)
        alpha = math.degrees(math.atan2(b.z - a.z, b.x - a.x))
        paar = system.paare.get(stab.name)
        # Ohne Steifigkeit steht ein Stab da, dem ein E_eq fehlt: EA bleibt null.
        steif = paar is not None and stab.traegt and stab.EA > 0.0
        zeilen.append([
            stab.name, f"{stab.a} – {stab.b}", Mathe(fest(L, 3)), Mathe(fest(alpha, 1)),
            name[paar[0]] if paar is not None else ("kein Stab" if not stab.traegt else "–"),
            Mathe(fest(stab.EA / 1e6, 0)) if steif else "–",
            Mathe(fest(stab.EI / 1e3, 0)) if steif else "–",
            gelenke_text(stab),
            linienlager_text(("quer", stab.quer), ("längs", stab.laengs)),
        ])
    if zeilen:
        p.tabelle(["Stab", "Knoten", Mathe(r"L\ [\mathrm{m}]"), Mathe(r"\alpha\ [°]"),
                   "Querschnitt", Mathe(r"EA\ [\mathrm{MN}]"), Mathe(r"EI\ [\mathrm{kNm}^{2}]"),
                   "Gelenk", "Linienlager"], zeilen, titel="Stäbe")


def halt_text(halt: Halt, einheit: str, faktor: float = 1e3) -> str:
    if halt.fest:
        return "fest"
    if halt.frei:
        return "frei"
    return f"Feder {halt.feder / faktor:g} {einheit}"


def gelenke_text(stab) -> str:
    """Wo ein Stab ein Gelenk hat -- in der Ebene und im Raum."""
    if not stab.traegt:
        return "–"
    return {(True, True): "beide", (True, False): "Anfang",
            (False, True): "Ende"}.get((stab.gelenk_a, stab.gelenk_b), "–")


def linienlager_text(*richtungen: Tuple[str, Halt]) -> str:
    """Wie ein Stab aufliegt, je Richtung -- ``("quer", halt), ("längs", halt)``."""
    teile = [f"{richtung} {halt_text(halt, 'kN/m²').replace('Feder', 'Bettung')}"
             for richtung, halt in richtungen if not halt.frei]
    return ", ".join(teile) or "–"


def _lager(p: Protokoll, modell: System) -> None:
    lager = modell.lager
    if not lager:
        return
    p.tabelle(["Lager", "Knoten", Mathe("x"), Mathe("z"), Mathe(r"\varphi")],
              [[l.name, l.knoten, halt_text(l.x, "kN/m"), halt_text(l.z, "kN/m"),
                halt_text(l.phi, "kNm/rad")] for l in lager], titel="Lager")


def _ansaetze(p: Protokoll, befund: "Systembefund") -> None:
    e, modell = befund.ergebnis, befund.gerechnet
    p.ansatz(st.STEIFIGKEIT_LATEX, titel="Steifigkeitsmatrix eines Stabs, in seinen Achsen",
             name="Steifigkeitsmatrix eines Stabs")
    p.ansatz(st.DREHUNG_LATEX, titel="Von den Achsen des Systems in die des Stabs",
             name="Drehung in die Achsen des Stabs")
    if any(t.k_z or t.k_x for t in e.teilstaebe):
        p.ansatz(st.BETTUNG_LATEX, titel="Bettung eines Stabs, quer und längs",
                 name="Bettung eines Stabs")
    if any(isinstance(l, Stablast) for f in modell.lastfaelle for l in f.lasten):
        p.ansatz(st.LASTEN_LATEX, titel="Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab",
                 name="Arbeitsgleiche Knotenkräfte")
    p.ansatz(GLEICHUNGSSYSTEM_LATEX, titel="Gesamtsteifigkeitsmatrix und Gleichungssystem",
             name="Gleichungssystem der Steifigkeitsmethode")
    if any(t.gelenk_a or t.gelenk_b for t in e.teilstaebe):
        p.text("Ein Gelenk gibt dem Stabende eine eigene Drehung als Unbekannte; der Knoten "
               "dreht sich unabhängig davon.")
    unbestimmt = e.unbestimmt()
    if unbestimmt:
        p.hinweis(f"{UNBESTIMMT}: {', '.join(unbestimmt)}. Alle Stäbe sind dort gelenkig "
                  f"angeschlossen; die Drehung ist gestrichen und null gesetzt.")
    if len(e.teilstaebe) <= STAEBE_MIT_MATRIX:
        for t in e.teilstaebe:
            p.gleichung(rf"\mathbf{{k}}_{{\text{{{text_latex(teilname(e, t))}}}}} = "
                        + matrix_latex(st3.eben_matrix(t.k, st3.EBENE_Z), 1e-3),
                        titel=f"Steifigkeitsmatrix {teilname(e, t)}, L = {t.L:.3f} m "
                              f"(kN, m)")
    p.ansatz(SCHNITTGROESSEN_LATEX, titel="Schnittgrössen aus den Kräften an den Stabenden",
             name="Schnittgrössen längs eines Stabs")
    p.ansatz(BIEGELINIE_LATEX, titel="Biegelinie und Längsverschiebung",
             name="Biegelinie eines Stabs")


def teilname(e: Ergebnis, teil) -> str:
    """Der Name eines Teilstabs: der seines Stabs -- mit Nummer, wenn dieser geteilt ist."""
    stuecke = sum(1 for t in e.teilstaebe if t.stab.name == teil.stab.name)
    return teil.stab.name if stuecke == 1 else f"{teil.stab.name}.{teil.nummer + 1}"


def unbekannte(p: Protokoll, e: Ergebnis) -> None:
    n = len(e.unbekannte)
    if n > UNBEKANNTE_MIT_MATRIX:
        p.text(f"{n} Unbekannte.")
        return
    p.text(f"{n} Unbekannte: " + ", ".join(f"{i + 1}. {u}" for i, u in enumerate(e.unbekannte))
           + ".")
    p.gleichung(r"\mathbf{K} = " + matrix_latex(dicht(e.K), 1e-3),
                titel="Gesamtsteifigkeitsmatrix (kN, m)")


# ===========================================================================
# Je Fall
# ===========================================================================


def _fall(p: Protokoll, befund: "Systembefund", fall: Fall) -> None:
    kopf_eines_falls(p, befund, fall)
    _verschiebungen(p, befund, fall)
    verlaeufe = befund.verlaeufe(fall.name)
    _stabenden(p, verlaeufe)
    lagerkraefte(p, befund, fall)
    extremwerte(p, verlaeufe)
    gleichgewicht(p, fall)


def kopf_eines_falls(p: Protokoll, befund: "Systembefund", fall) -> None:
    """Titel, Beiwerte einer Kombination, Lastvektor und Loesung -- in der Ebene und im Raum."""
    modell = befund.gerechnet
    p.titel(f"{'Kombination' if fall.kombination else 'Lastfall'} «{fall.name}»", ebene=3)
    if fall.kombination:
        k = next(k for k in modell.kombinationen if k.name == fall.name)
        p.text(" + ".join(f"{beiwert:g} · {lf}" for lf, beiwert in k.faktoren.items())
               or "Keine Beiwerte – die Kombination ist leer.")
    if len(befund.ergebnis.unbekannte) <= UNBEKANNTE_MIT_MATRIX:
        p.gleichung(r"\mathbf{F} = " + matrix_latex([[f] for f in fall.F], 1e-3)
                    + r" \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = "
                    + matrix_latex([[x] for x in fall.x], 1.0),
                    titel="Lastvektor (kN, kNm) und Lösung (m, rad)")


def _verschiebungen(p: Protokoll, befund: "Systembefund", fall: Fall) -> None:
    orte = befund.ergebnis.orte
    zeilen = []
    for k in befund.gerechnet.knoten:
        ort = orte.get(k.name)
        if ort is None:
            continue
        ux, uz, phi = fall.verschiebungen[k.name]
        zeilen.append([k.name, Mathe(fest(ux * 1e3, 2)), Mathe(fest(uz * 1e3, 2)),
                       "nicht bestimmbar" if ort.offen
                       else Mathe(fest(phi * 1e3, 3))])
    p.tabelle(["Knoten", Mathe(r"u_x\ [\mathrm{mm}]"), Mathe(r"u_z\ [\mathrm{mm}]"),
               Mathe(r"\varphi\ [\mathrm{mrad}]")], zeilen, titel="Verschiebungen der Knoten")


def _stabenden(p: Protokoll, verlaeufe) -> None:
    groessen = (("N", "kN"), ("V", "kN"), ("M", "kNm"))
    zeilen = []
    for name, v in verlaeufe.items():
        a, b = v.bei(0.0), v.bei(v.L, links=True)
        zeilen.append([name] + [Mathe(fest(w[IN_DER_EBENE[g]] / 1e3, 1)) for w in (a, b)
                                for g, _ in groessen])
    kopf = ["Stab"] + [Mathe(rf"{g}_{{{ende}}}\ [\mathrm{{{einheit}}}]")
                       for ende in ("a", "b") for g, einheit in groessen]
    p.tabelle(kopf, zeilen, titel="Schnittgrössen an den Stabenden")


#: Eine Lagerkraft in der Ebene, in der Folge des Rechenkerns: Zeichen und Einheit.
LAGERKRAEFTE_DER_EBENE = (("R_x", "kN"), ("R_z", "kN"), ("M", "kNm"))


def lagerkraefte(p: Protokoll, befund: "Systembefund", fall,
                 groessen: Sequence[Tuple[str, str]] = LAGERKRAEFTE_DER_EBENE) -> None:
    kraefte = befund.lagerkraefte(fall)
    if not kraefte:
        return
    p.tabelle(["Lager"] + [Mathe(rf"{g}\ [\mathrm{{{einheit}}}]") for g, einheit in groessen],
              [[k.wo] + [Mathe(fest(w / 1e3, 1)) for w in k.werte] for k in kraefte],
              titel="Lagerkräfte, auf das Tragwerk")
    if any(k.summe for k in kraefte):
        p.text(SUMMEN)


#: Die Extremwerte in der Ebene: Feld im Verlauf, Zeichen, Einheit, Faktor von
#: SI und Nachkommastellen.
EXTREMWERTE_DER_EBENE = tuple((IN_DER_EBENE[g], g, *rest) for g, *rest in (
    ("N", "kN", 1e-3, 1), ("V", "kN", 1e-3, 1), ("M", "kNm", 1e-3, 1), ("w", "mm", 1e3, 2)))


def extremwerte(p: Protokoll, verlaeufe,
                groessen: Sequence[Tuple[str, str, str, float, int]] = EXTREMWERTE_DER_EBENE,
                durchbiegungen: Sequence[str] = (IN_DER_EBENE["w"],)) -> None:
    """
    Kleinster und groesster Wert je Stab -- dazu die massgebende der
    ``durchbiegungen`` (Felder) ueber alle Staebe, wie der Bildschirm sie
    zeigt (:func:`~opencivil.stabwerk.verlauf.grenzwerte`).
    """
    extreme = {feld: {name: v.extrem(feld) for name, v in verlaeufe.items()}
               for feld, *_ in groessen}
    zeilen = []
    for name in verlaeufe:
        for feld, zeichen, einheit, faktor, stellen in groessen:
            (x0, klein), (x1, gross) = extreme[feld][name].kleinst, extreme[feld][name].groesst
            zeilen.append([name, Mathe(zeichen),
                           Mathe(f"{fest(klein * faktor, stellen)}\\ \\mathrm{{{einheit}}}"),
                           Mathe(fest(x0, 2)),
                           Mathe(f"{fest(gross * faktor, stellen)}\\ \\mathrm{{{einheit}}}"),
                           Mathe(fest(x1, 2))])
    p.tabelle(["Stab", "Grösse", "kleinst", Mathe(r"x\ [\mathrm{m}]"), "grösst",
               Mathe(r"x\ [\mathrm{m}]")], zeilen, titel="Extremwerte")
    zeichen = {feld: z for feld, z, *_ in groessen}
    massgebend = {feld: grenzwerte(extreme[feld]).massgebend for feld in durchbiegungen}
    feld, _ = massgebender([(f, g.wert) for f, g in massgebend.items()])
    w = massgebend[feld]
    if abs(w.wert) > 0.0:
        p.text(f"Grösste Durchbiegung gegen die Sehne eines Stabs: {w.stab}, "
               f"{zeichen[feld]} = {w.wert * 1e3:.2f} mm bei x = {w.x:.2f} m.")


#: Die Summen der Gleichgewichtsprobe in der Ebene, in der Folge des Rechenkerns.
SUMMEN_DER_EBENE = ((r"\sum F_x", "kN"), (r"\sum F_z", "kN"), (r"\sum M_0", "kNm"))


def gleichgewicht(p: Protokoll, fall, summen=SUMMEN_DER_EBENE) -> None:
    """Lasten und Lagerkraefte zusammen -- null bis auf Rundung."""
    lasten, rest = fall.lastsumme, fall.gleichgewicht
    zeilen = []
    for i, (summe, einheit) in enumerate(summen):
        zeilen.append([Mathe(summe), Mathe(fest(lasten[i] / 1e3, 3)),
                       Mathe(fest((rest[i] - lasten[i]) / 1e3, 3)),
                       Mathe(fest(rest[i] / 1e3, 3)), einheit])
    p.tabelle(["", "Lasten", "Lager", "Summe", ""], zeilen,
              titel="Gleichgewichtsprobe (Moment um den Ursprung)")


# ===========================================================================
# Zahlen
# ===========================================================================


def _zahl(x: float) -> str:
    """Vier gueltige Ziffern -- ab einer Million und unter einem Tausendstel mit Zehnerpotenz."""
    if abs(x) < 1e-12:
        return "0"
    hoch = math.floor(math.log10(abs(x)))
    if -3 <= hoch < 6:
        return fest(x, max(0, 3 - hoch))
    mantisse = round(x / 10.0 ** hoch, 3)
    if abs(mantisse) >= 10.0:
        mantisse, hoch = mantisse / 10.0, hoch + 1
    return rf"{fest(mantisse, 3)} \cdot 10^{{{hoch}}}"


def matrix_latex(zeilen: Sequence[Sequence[float]], faktor: float) -> str:
    inhalt = r" \\ ".join(" & ".join(_zahl(w * faktor) for w in zeile) for zeile in zeilen)
    return rf"\begin{{bmatrix}} {inhalt} \end{{bmatrix}}"
