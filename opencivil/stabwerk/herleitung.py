"""
opencivil/stabwerk/herleitung.py -- wie ein Balkensystem seine Rechnung aufschreibt.

VERANTWORTUNG:
Die Herleitung der Steifigkeitsmethode, so dass man sie von Hand
nachrechnen kann: das System in Tabellen, die Ansaetze -- Steifigkeitsmatrix
eines Stabs, Drehung, Bettung, arbeitsgleiche Lasten, Gleichungssystem --,
die Matrizen mit Zahlen, solange sie klein genug sind, und je Lastfall und
Kombination die Verschiebungen der Knoten, die Kraefte an den Stabenden, die
Lagerkraefte, die Extremwerte und die Gleichgewichtsprobe. Davor je
Grenzzustand die Umhuellende (:mod:`~opencivil.stabwerk.umhuellende`); von
den Kombinationen, die sich selbst bildeten, stehen dann nur die
massgebenden ausgeschrieben da.

EBEN UND IM RAUM:
Eine Herleitung fuer beide. Sie liest das System, wie der Kern es rechnet:
im Raum (:attr:`~opencivil.stabwerk.art.Art.im_raum`). Wie seine Achsen und
Groessen heissen und was sie anders sagt, sagt die Art
(:mod:`~opencivil.stabwerk.art`); die Steifigkeiten mit Zeichen und
Einheit das System. Bis 2026-12-11 hatte das 3D-Balkensystem eine eigene
Herleitung neben dieser.

WIE VIEL MIT ZAHLEN:
Die Matrix jedes Stabs bis zu so vielen Teilstaeben, wie die Art sagt
(:attr:`~opencivil.stabwerk.art.Saetze.staebe_mit_matrix`), die
Gesamtmatrix bis :data:`UNBEKANNTE_MIT_MATRIX` Unbekannte. Darueber stuende
eine Wand aus Zahlen, die niemand nachrechnet; die Tabellen gibt es immer.

EINHEITEN:
Laengen in m, Verschiebungen in mm, Drehungen in mrad, Kraefte in kN,
Momente in kNm -- in den Matrizen kN und m. Die Schnittgroessen mit den
Vorzeichen der Baustatik (:mod:`~opencivil.stabwerk.verlauf`).
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Sequence, Set, Tuple

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, text_latex
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, verbunden
from opencivil.einwirkungen import kombinationen, lastwahl
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.stabwerk import stab as st, umhuellende
from opencivil.stabwerk.art import Art, Saetze, drehzeichen
from opencivil.stabwerk.matrix import dicht
from opencivil.stabwerk.modell import Halt
from opencivil.stabwerk.system import SUMMEN, UNBESTIMMT, Ergebnis, Fall
from opencivil.stabwerk.felder import Feldwert, feldwerte
from opencivil.stabwerk.modell import Lagerverschiebung, Stablast, System
from opencivil.stabwerk.raum import betrag, minus, punkt, skalar

if TYPE_CHECKING:
    from opencivil.stabwerk.rechnung import Stabwerksrechnung, Systembefund

#: Bis zu so vielen Unbekannten stehen Gesamtmatrix, Lastvektor und Loesung mit Zahlen da.
UNBEKANNTE_MIT_MATRIX = 12

#: Das Gleichungssystem in Zeichen.
GLEICHUNGSSYSTEM_LATEX = (
    r"\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot "
    r"\mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}"
)

#: Ein Lager, das sich verschiebt: fest gehalten geht seine Verschiebung
#: ueber die Steifigkeit der Staebe ein, an einer Feder mit ihrem Fusspunkt.
VORGEGEBEN_LATEX = (
    r"\mathbf{F} = \mathbf{F}_L - \mathbf{K}_{fs} \cdot \mathbf{u}_s"
    r" + \mathbf{k}_F \cdot \mathbf{u}_s \qquad \mathbf{d} = \mathbf{d}_x + \mathbf{d}_s"
)

#: Je Schnittgroesse im Raum ihre Einheit -- Kraefte in kN, Momente in kNm.
EINHEITEN = {"N": "kN", "V_y": "kN", "V_z": "kN", "T": "kNm", "M_y": "kNm", "M_z": "kNm"}

#: Die Spalte mit der Kombination, aus der ein Wert kommt.
_AUS = T("aus", zusammenhang="herkunft")


def schreiben(p: Protokoll, system: "Stabwerksrechnung", befund: "Systembefund") -> None:
    """Die ganze Herleitung eines gerechneten Systems."""
    art, e = system.ART, befund.ergebnis
    modell = art.im_raum(befund.gerechnet)
    p.annahme(art.saetze.annahme)
    p.annahme(art.saetze.durchbiegung)
    _staebe(p, art, system, modell)
    _lager(p, art, modell)
    lastwahl.schreiben(p, system.aus_schnee_wind)
    kombinationen.schreiben(p, system.gebildet)
    for m in e.meldungen:
        (p.warnung if m.fehler else p.hinweis)(m.text)
    if e.K is None:
        return
    _ansaetze(p, art, e, modell)
    unbekannte(p, e)
    _umhuellende(p, art, befund)
    stumm = _nicht_ausgeschrieben(p, art, befund)
    for fall in e.faelle:
        if fall.name not in stumm:
            _fall(p, art, befund, fall)


# ===========================================================================
# Die Umhuellende
# ===========================================================================


def _umhuellende(p: Protokoll, art: Art, befund: "Systembefund") -> None:
    """
    Je Grenzzustand mit mehr als einer Kombination: je Stab und Groesse der
    kleinste und der groesste Wert, und aus welcher. Im Gebrauch dazu je Feld
    die strengste Durchbiegung.
    """
    durchbiegungen = [art.feld(g) for g in art.durchbiegungen]
    for zustand, umfang in umhuellende.JE_ART.items():
        faelle = umhuellende.kombinationen_im(umfang, befund.gerechnet.kombinationen)
        if len(faelle) < 2:
            continue
        p.titel(umfang.beschriftung, ebene=3)
        p.text(T("Der kleinste und der grösste Wert aus {n} Kombinationen, je mit der, aus der er "
                 "kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.", n=len(faelle)))
        groessen = _groessen(art)
        if zustand is Grenzzustand.TRAGSICHERHEIT:
            groessen = groessen[:len(art.schnittgroessen)]
        je_groesse = [(zeichen, einheit, faktor, stellen,
                       umhuellende.extremwerte_je_stab(befund, faelle, feld))
                      for feld, zeichen, einheit, faktor, stellen in groessen]
        zeilen = []
        for stab in je_groesse[0][-1]:
            for zeichen, einheit, faktor, stellen, extreme in je_groesse:
                e = extreme[stab]
                zeilen.append([stab, Mathe(zeichen), *(
                    zelle for w in (e.kleinst, e.groesst) for zelle in (
                        _wert(w.wert * faktor, stellen, einheit), Mathe(fest(w.x, 2)), w.fall))])
        p.tabelle([T("Stab"), T("Grösse"), T("kleinst"), Mathe(r"x\ [\mathrm{m}]"), _AUS,
                   T("grösst"), Mathe(r"x\ [\mathrm{m}]"), _AUS], zeilen, titel=T("Extremwerte"))
        if zustand is not Grenzzustand.TRAGSICHERHEIT:
            _felder(p, art, umhuellende.strengste_felder(befund, faelle, durchbiegungen), mit_fall=True)
        lager = umhuellende.lager(befund, faelle)
        if lager:
            p.tabelle([T("Lager"), T("Grösse"), T("kleinst"), _AUS, T("grösst"), _AUS],
                      [[h.lager.wo, Mathe(g), *(zelle for w, fall in (h.kleinst[i], h.groesst[i])
                                                for zelle in (_wert(w / 1e3, 1, einheit), fall))]
                       for h in lager for i, (g, einheit) in enumerate(art.lagerkraefte)],
                      titel=T("Lagerkräfte, auf das Tragwerk"))


def _nicht_ausgeschrieben(p: Protokoll, art: Art, befund: "Systembefund") -> Set[str]:
    """
    Welche Kombinationen nur in den Tabellen stehen: die sich selbst
    bildeten und im ganzen System nichts bestimmen
    (:func:`~opencivil.stabwerk.umhuellende.massgebende`). Dreissig Mal alle
    Lager und Stabenden liest niemand.
    """
    kombinationen = befund.gerechnet.kombinationen
    bestimmt = umhuellende.massgebende(befund, kombinationen, [art.feld(g) for g in art.schnittgroessen],
                                       [art.feld(g) for g in art.durchbiegungen])
    stumm = {k.name for k in kombinationen if k.gebildet and k.name not in bestimmt}
    if stumm:
        p.text(T("Ausgeschrieben sind die Lastfälle, die Kombinationen von Hand und die, die im "
                 "ganzen System etwas bestimmen: den kleinsten oder den grössten Wert einer "
                 "Schnittgrösse oder die strengste Durchbiegung. {n} {n:weitere steht|weitere stehen} "
                 "nur in den Tabellen oben.", n=len(stumm)))
    return stumm


# ===========================================================================
# Das System
# ===========================================================================


def _staebe(p: Protokoll, art: Art, system: "Stabwerksrechnung", modell: System) -> None:
    knoten = {k.name: k for k in modell.knoten}
    name = {q.kennung: q.name for q in system.querschnitte}
    winkel, neigung = art.stabwinkel
    zeilen = []
    for stab in modell.staebe:
        a, b = knoten.get(stab.a), knoten.get(stab.b)
        if a is None or b is None:
            continue
        richtung = minus(punkt(b), punkt(a))
        paar = system.paare.get(stab.name)
        # Ohne Steifigkeit steht ein Stab da, dem ein E_eq fehlt: EA bleibt null.
        steif = paar is not None and stab.traegt and stab.EA > 0.0
        zeilen.append([
            stab.name, f"{stab.a} – {stab.b}", Mathe(fest(betrag(richtung), 3)),
            Mathe(fest(math.degrees(neigung(stab, richtung)), 1)),
            name[paar[0]] if paar is not None else (T("kein Stab") if not stab.traegt else "–"),
            *(Mathe(fest(getattr(stab, art.feld(s.kurzname)) / s.einheit.faktor, 0))
              if steif else "–" for s in system.STEIFIGKEITEN),
            gelenke_text(stab),
            linienlager_text(*((wort, getattr(stab, feld)) for wort, feld in art.linienlager)),
        ])
    if zeilen:
        p.tabelle([T("Stab"), T("Knoten"), Mathe(r"L\ [\mathrm{m}]"), Mathe(rf"{winkel}\ [°]"),
                   T("Querschnitt"),
                   *(Mathe(rf"{s.kurzname}\ [{s.einheit.latex}]") for s in system.STEIFIGKEITEN),
                   T("Gelenk"), T("Linienlager")], zeilen, titel=T("Stäbe"))


def halt_text(halt: Halt, einheit: str, faktor: float = 1e3, bettung: bool = False) -> str:
    """Wie ein Lager hält -- eine Feder heisst bei einem Linienlager «Bettung»."""
    if halt.fest:
        return T("fest")
    if halt.frei:
        return T("frei")
    if bettung:
        return T("Bettung {feder:g} {einheit}", feder=halt.feder / faktor, einheit=einheit)
    return T("Feder {halt_feder_faktor:g} {einheit}",
             halt_feder_faktor=halt.feder / faktor, einheit=einheit)


def gelenke_text(stab) -> str:
    """Wo ein Stab ein Gelenk hat."""
    if not stab.traegt:
        return "–"
    return {(True, True): T("beide"), (True, False): T("Anfang"),
            (False, True): T("Ende")}.get((stab.gelenk_a, stab.gelenk_b), "–")


def linienlager_text(*richtungen: Tuple[str, Halt]) -> str:
    """Wie ein Stab aufliegt, je Richtung -- ``("quer", halt), ("längs", halt)``."""
    teile = [verbunden((richtung, halt_text(halt, "kN/m²", bettung=True)), " ")
             for richtung, halt in richtungen if not halt.frei]
    return verbunden(teile, ", ") or "–"


def _lager(p: Protokoll, art: Art, modell: System) -> None:
    if not modell.lager:
        return
    n = len(art.verschiebungen)
    zeilen = []
    for l in modell.lager:
        halte = art.je_achse(l.verschiebungen, l.drehungen)
        zeilen.append([l.name, l.knoten, *(halt_text(h, "kN/m") for h in halte[:n]),
                       *(halt_text(h, "kNm/rad") for h in halte[n:])])
    p.tabelle([T("Lager"), T("Knoten"), *(Mathe(a) for a, _ in art.verschiebungen),
               *(Mathe(drehzeichen(a)) for a, _ in art.drehungen)], zeilen, titel=T("Lager"))


def _ansaetze(p: Protokoll, art: Art, e: Ergebnis, modell: System) -> None:
    s = art.saetze
    for ansatz in s.stab:
        ansatz.schreiben(p)
    if any(t.k_y or t.k_z or t.k_x for t in e.teilstaebe):
        p.ansatz(st.BETTUNG_LATEX, titel=s.bettung, name="Bettung eines Stabs")
    if any(isinstance(l, Stablast) for f in modell.lastfaelle for l in f.lasten):
        p.ansatz(st.LASTEN_LATEX, titel=s.lasten, name="Arbeitsgleiche Knotenkräfte")
    p.ansatz(GLEICHUNGSSYSTEM_LATEX, titel=T("Gesamtsteifigkeitsmatrix und Gleichungssystem"),
             name="Gleichungssystem der Steifigkeitsmethode")
    if any(isinstance(l, Lagerverschiebung) for f in modell.lastfaelle for l in f.lasten):
        vorgegeben_ansatz(p)
    gelenke_und_gestrichene(p, s, e)
    if len(e.teilstaebe) <= s.staebe_mit_matrix:
        for t in e.teilstaebe:
            p.gleichung(rf"\mathbf{{k}}_{{\text{{{text_latex(teilname(e, t))}}}}} = "
                        + matrix_latex(s.stabmatrix(t.k), 1e-3),
                        titel=T("Steifigkeitsmatrix {teilname_e_t}, L = {t.L:.3f} m (kN, m)",
                                teilname_e_t=teilname(e, t), t=t))
    for ansatz in s.verlauf:
        ansatz.schreiben(p)


def vorgegeben_ansatz(p: Protokoll) -> None:
    """Wie ein Lager, das sich verschiebt oder dreht, in die Rechnung eingeht."""
    p.ansatz(VORGEGEBEN_LATEX, titel=T("Lager, die sich verschieben oder drehen"),
             name="Vorgegebene Verschiebungen der Lager")
    p.text(T("Ein Lager, das sich verschiebt oder dreht, gibt diese Verschiebung u_s vor. "
             "Hält es fest, geht sie über die Steifigkeit der Stäbe als Last −K_fs · u_s "
             "ein, und die Enden der Stäbe verschieben sich um d_s mehr. An einer Feder "
             "verschiebt sich ihr Fusspunkt: sie zieht mit k_F · u_s."))


def gelenke_und_gestrichene(p: Protokoll, s: Saetze, e) -> None:
    """Was ein Gelenk bewirkt -- und welche Drehungen gestrichen sind, weil nichts sie haelt."""
    if any(t.gelenk_a or t.gelenk_b for t in e.teilstaebe):
        p.text(s.gelenk)
    unbestimmt = e.unbestimmt()
    if unbestimmt:
        p.hinweis(verbunden((verbunden((UNBESTIMMT, ", ".join(unbestimmt) + "."), ": "),
                             s.unbestimmt)))


def teilname(e: Ergebnis, teil) -> str:
    """Der Name eines Teilstabs: der seines Stabs -- mit Nummer, wenn dieser geteilt ist."""
    stuecke = sum(1 for t in e.teilstaebe if t.stab.name == teil.stab.name)
    return teil.stab.name if stuecke == 1 else f"{teil.stab.name}.{teil.nummer + 1}"


def unbekannte(p: Protokoll, e: Ergebnis) -> None:
    if unbekannte_nennen(p, e.unbekannte, UNBEKANNTE_MIT_MATRIX):
        p.gleichung(r"\mathbf{K} = " + matrix_latex(dicht(e.K), 1e-3),
                    titel=T("Gesamtsteifigkeitsmatrix (kN, m)"))


def unbekannte_nennen(p: Protokoll, namen: Sequence[str], mit_matrix: int) -> bool:
    """Die Unbekannten in Worten -- ob es hoechstens ``mit_matrix`` sind, die Matrix also dasteht."""
    n = len(namen)
    if not n:
        p.text(T("Keine Unbekannte – jeder Knoten ist ganz gehalten."))
        return False
    if n > mit_matrix:
        p.text(T("{n} Unbekannte.", n=n))
        return False
    p.text(T("{n} Unbekannte: {liste}.", n=n, liste=verbunden(
        [verbunden((f"{i + 1}.", u), " ") for i, u in enumerate(namen)], ", ")))
    return True


# ===========================================================================
# Je Fall
# ===========================================================================


def _fall(p: Protokoll, art: Art, befund: "Systembefund", fall: Fall) -> None:
    kopf_eines_falls(p, befund, fall)
    _verschiebungen(p, art, befund, fall)
    verlaeufe = befund.verlaeufe(fall.name)
    _stabenden(p, art, verlaeufe)
    _lagerkraefte(p, art, befund, fall)
    _extremwerte(p, art, verlaeufe)
    _gleichgewicht(p, art, fall)


def kopf_eines_falls(p: Protokoll, befund: "Systembefund", fall) -> None:
    """Titel, Beiwerte einer Kombination, Lastvektor und Loesung."""
    modell = befund.gerechnet
    p.titel(T("Kombination «{name}»", name=fall.name) if fall.kombination
            else T("Lastfall «{name}»", name=fall.name), ebene=3)
    if fall.kombination:
        k = next(k for k in modell.kombinationen if k.name == fall.name)
        p.text(" + ".join(f"{beiwert:g} · {lf}" for lf, beiwert in k.faktoren.items())
               or T("Keine Beiwerte – die Kombination ist leer."))
    if fall.vorgegeben:
        _vorgegeben(p, befund.ergebnis.art, fall)
    if 0 < len(befund.ergebnis.unbekannte) <= UNBEKANNTE_MIT_MATRIX:
        p.gleichung(r"\mathbf{F} = " + matrix_latex([[f] for f in fall.F], 1e-3)
                    + r" \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = "
                    + matrix_latex([[x] for x in fall.x], 1.0),
                    titel=T("Lastvektor (kN, kNm) und Lösung (m, rad)"))


def _vorgegeben(p: Protokoll, art: Art, fall: Fall) -> None:
    """Je Knoten, dessen Lager sich in diesem Fall bewegt, um wie viel -- in mm und mrad."""
    n = len(art.verschiebungen)
    zeilen = [[knoten, *(Mathe(fest(u * 1e3, 2)) for u in werte[:n]),
               *(Mathe(fest(phi * 1e3, 3)) for phi in werte[n:])]
              for knoten, werte in fall.vorgegeben.items()]
    p.tabelle([T("Knoten"), *(Mathe(rf"u_{{s,{a}}}\ [\mathrm{{mm}}]") for a, _ in art.verschiebungen),
               *(Mathe(rf"\varphi_{{s,{a}}}\ [\mathrm{{mrad}}]" if a else r"\varphi_s\ [\mathrm{mrad}]")
                 for a, _ in art.drehungen)],
              zeilen, titel=T("Vorgegebene Verschiebungen der Lager"))


def _verschiebungen(p: Protokoll, art: Art, befund: "Systembefund", fall: Fall) -> None:
    """
    Je Knoten seine Verschiebung und Drehung. Eine Drehung um eine Achse
    der Art, die eine gestrichene Achse beruehrt, ist nicht bestimmbar.
    """
    orte = befund.ergebnis.orte
    n = len(art.verschiebungen)
    zeilen = []
    for k in befund.gerechnet.knoten:
        ort = orte.get(k.name)
        if ort is None:
            continue
        werte = fall.verschiebungen[k.name]
        zeilen.append([k.name, *(Mathe(fest(u * 1e3, 2)) for u in werte[:n]),
                       *(T("nicht bestimmbar")
                         if any(abs(skalar(o, achse)) > 1e-9 for o in ort.offen)
                         else Mathe(fest(phi * 1e3, 3))
                         for (_, achse), phi in zip(art.drehungen, werte[n:]))])
    p.tabelle([T("Knoten"), *(Mathe(rf"u_{a}\ [\mathrm{{mm}}]") for a, _ in art.verschiebungen),
               *(Mathe(rf"{drehzeichen(a)}\ [\mathrm{{mrad}}]") for a, _ in art.drehungen)],
              zeilen, titel=T("Verschiebungen der Knoten"))


def _stabenden(p: Protokoll, art: Art, verlaeufe) -> None:
    """
    Die Schnittgroessen an beiden Enden jedes Stabs -- in der Ebene in einer
    Zeile, im Raum je Ende eine: sechs Groessen je Ende waeren zu breit.
    """
    groessen = [(g, art.feld(g), EINHEITEN[art.feld(g)]) for g in art.schnittgroessen]
    enden = {name: (v.bei(0.0), v.bei(v.L, links=True)) for name, v in verlaeufe.items()}
    if art.raeumlich:
        kopf = [T("Stab"), T("Ende"), *(Mathe(rf"{g}\ [\mathrm{{{e}}}]") for g, _, e in groessen)]
        zeilen = [[name, ende, *(Mathe(fest(werte[f] / 1e3, 1)) for _, f, _ in groessen)]
                  for name, (a, b) in enden.items() for ende, werte in (("a", a), ("b", b))]
    else:
        kopf = [T("Stab"), *(Mathe(rf"{g}_{{{ende}}}\ [\mathrm{{{e}}}]")
                          for ende in ("a", "b") for g, _, e in groessen)]
        zeilen = [[name, *(Mathe(fest(werte[f] / 1e3, 1)) for werte in (a, b)
                           for _, f, _ in groessen)]
                  for name, (a, b) in enden.items()]
    p.tabelle(kopf, zeilen, titel=T("Schnittgrössen an den Stabenden"))


def _lagerkraefte(p: Protokoll, art: Art, befund: "Systembefund", fall) -> None:
    kraefte = befund.lagerkraefte(fall)
    if not kraefte:
        return
    p.tabelle([T("Lager")] + [Mathe(rf"{g}\ [\mathrm{{{einheit}}}]")
                           for g, einheit in art.lagerkraefte],
              [[k.wo] + [Mathe(fest(w / 1e3, 1)) for w in k.werte] for k in kraefte],
              titel=T("Lagerkräfte, auf das Tragwerk"))
    if any(k.summe for k in kraefte):
        p.text(SUMMEN)


def _extremwerte(p: Protokoll, art: Art, verlaeufe) -> None:
    """
    Kleinster und groesster Wert je Stab und Groesse -- dazu je Feld die
    groesste Durchbiegung, wie der Bildschirm sie zeigt.
    """
    groessen = _groessen(art)
    extreme = {feld: {name: v.extrem(feld) for name, v in verlaeufe.items()}
               for feld, *_ in groessen}
    zeilen = []
    for name in verlaeufe:
        for feld, zeichen, einheit, faktor, stellen in groessen:
            (x0, klein), (x1, gross) = extreme[feld][name].kleinst, extreme[feld][name].groesst
            zeilen.append([name, Mathe(zeichen), _wert(klein * faktor, stellen, einheit), Mathe(fest(x0, 2)),
                           _wert(gross * faktor, stellen, einheit), Mathe(fest(x1, 2))])
    p.tabelle([T("Stab"), T("Grösse"), T("kleinst"), Mathe(r"x\ [\mathrm{m}]"), T("grösst"),
               Mathe(r"x\ [\mathrm{m}]")], zeilen, titel=T("Extremwerte"))
    _felder(p, art, [(f, "") for f in feldwerte(verlaeufe, [art.feld(g) for g in art.durchbiegungen])])


def _groessen(art: Art) -> List[Tuple[str, str, str, float, int]]:
    """
    Wovon die Herleitung Extremwerte nennt, je ihr Feld im Verlauf, Zeichen,
    Einheit, Faktor dazu und Stellen: die Schnittgroessen, dann die
    Durchbiegungen.
    """
    return [*((art.feld(g), g, EINHEITEN[art.feld(g)], 1e-3, 1) for g in art.schnittgroessen),
            *((art.feld(g), g, "mm", 1e3, 2) for g in art.durchbiegungen)]


def _wert(zahl: float, stellen: int, einheit: str) -> Mathe:
    return Mathe(f"{fest(zahl, stellen)}\\ \\mathrm{{{einheit}}}")


def _felder(p: Protokoll, art: Art, werte: Sequence[Tuple[Feldwert, str]], mit_fall: bool = False) -> None:
    """
    Je Feld seine groesste Durchbiegung mit L/w (:mod:`~opencivil.stabwerk.felder`),
    mit ``mit_fall`` dazu die Kombination, aus der sie kommt.
    """
    zeichen = {art.feld(g): g for g in art.durchbiegungen}
    if not werte:
        return
    f_ = art.durchbiegungen[0] if len(zeichen) == 1 else "f"
    kopf = ([T("Feld", zusammenhang="balken")] + ([T("Grösse")] if len(zeichen) > 1 else [])
            + [Mathe(r"L\ [\mathrm{m}]"), T("Stab"), Mathe(r"x\ [\mathrm{m}]"),
               Mathe(rf"{f_}\ [\mathrm{{mm}}]"), Mathe(rf"L/|{f_}|")] + ([_AUS] if mit_fall else []))
    zeilen = []
    for f, fall in werte:
        zeilen.append(
            [T("{feld} (Kragarm)", feld=f.feld.name) if f.feld.kragarm else f.feld.name]
            + ([Mathe(zeichen[f.groesse])] if len(zeichen) > 1 else [])
            + [Mathe(fest(f.feld.laenge, 2)) if f.feld.laenge else "–", f.stab,
               Mathe(fest(f.x, 2)), Mathe(fest(f.wert * 1e3, 2)),
               Mathe(fest(f.verhaeltnis, 0)) if f.verhaeltnis else "–"] + ([fall] if mit_fall else []))
    p.tabelle(kopf, zeilen, titel=T("Durchbiegung gegenüber den Auflagern"))


def _gleichgewicht(p: Protokoll, art: Art, fall) -> None:
    """Lasten und Lagerkraefte zusammen -- null bis auf Rundung."""
    lasten, rest = fall.lastsumme, fall.gleichgewicht
    zeilen = []
    for i, (summe, einheit) in enumerate(art.summen):
        zeilen.append([Mathe(summe), Mathe(fest(lasten[i] / 1e3, 3)),
                       Mathe(fest((rest[i] - lasten[i]) / 1e3, 3)),
                       Mathe(fest(rest[i] / 1e3, 3)), einheit])
    p.tabelle(["", T("Lasten"), T("Lager"), T("Summe"), ""], zeilen,
              titel=T("Gleichgewichtsprobe (Moment um den Ursprung)"))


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
