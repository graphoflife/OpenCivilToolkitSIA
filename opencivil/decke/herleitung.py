"""
opencivil/decke/herleitung.py -- wie eine Decke ihre Rechnung aufschreibt.

VERANTWORTUNG:
Die Herleitung der Streifenmethode, so dass man sie von Hand nachvollziehen
kann: die Decke in Tabellen -- Platten, Linienlager, Stützen, Träger,
Lasten je Lastfall und die Kombinationen --, die Streifen je Richtung, in
welcher Reihenfolge die Durchlaufträger rechnen, wie die Last auf die Richtungen
geht, je Fall die Last und was die Lager davon tragen, und die Meldungen.
Dann die Ansätze -- trägt eine Platte schief zu x und y, mit einem Hinweis
zur Fliessbedingung -- und je Lastfall und Kombination: jeder Durchlaufträger mit Last,
Lagerkräften und Momenten, was jedes Lager trägt, die grössten
Schnittkräfte der Platte, die Biegewiderstände, die sie verlangt, und die
Lastverteilelemente.

DIESELBEN ZAHLEN WIE IM BILD:
Die grössten Schnittkräfte und Biegewiderstände kommen von den Proben des
Falls (:func:`~opencivil.decke.feld.proben`), wie in den Bildern.

GLEICHE DURCHLAUFTRÄGER IN EINER ZEILE:
Tragen nebeneinander liegende Durchlaufträger dasselbe -- im Kolloquium 4 achtzehn
Feldstreifen in x --, stehen sie in einer Zeile, «x1 … x18». Was sie
unterscheidet, ist nur ihr Ort quer; ``s`` misst längs.

EINHEITEN:
Längen in m, Dicken und Stützen in mm, Winkel in Grad gegen x, E in N/mm²,
Gewichte und Flächenlasten in kN/m², Linienlasten in kN/m, Kräfte in kN.
Die Durchlaufträger je Meter ihrer Breite: Lasten und Lagerkräfte in kN/m, Momente
in kNm/m, wie die Schnittkräfte der Platte.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Optional, Sequence, Tuple

from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, verbunden
from opencivil.decke import feld
from opencivil.decke import geometrie as geo
from opencivil.decke.aufteilung import GANZ_AB
from opencivil.decke.baender import art
from opencivil.decke.lasten import stege
from opencivil.decke.modell import Aufteilung, Decke, Flaechenlast, Last, Linienlast, Punktlast, Traeger
from opencivil.decke.rechnung import Ergebnis, Fallergebnis, spitzen
from opencivil.decke.streifen import Streifen, Durchlauftraeger, Zerlegung, richtungen_der_platte
from opencivil.einwirkungen import kombinationen, lastwahl
from opencivil.stabwerk.verlauf import extremwerte

if TYPE_CHECKING:
    from opencivil.decke.werk import Deckenbefund, Deckensystem

#: Was die Streifenmethode annimmt.
ANNAHME = T(
    "Streifenmethode (Stahlbeton II, 7.2 Platten, Folien 27 bis 39): jede Last geht in Streifen "
    "zweier Richtungen zu den Lagern; die Streifen selbst tragen ohne Drillmoment. Das ist eine "
    "Gleichgewichtslösung nach der statischen Methode und damit ein unterer Grenzwert der "
    "Traglast (SIA 262:2025, 4.1.4.2.2) – für die Tragsicherheit (4.1.4.2.1), und nur, wenn das "
    "Verformungsvermögen gesichert ist (4.1.4.2.4). Statisch unbestimmte Streifen sind elastisch "
    "gelöst, mit E_cm · h³/12 je Meter der ungerissenen Platte (4.1.4.1.3); ein Träger trägt "
    "als Flächenlager mit gleichmässiger Pressung über seine Breite (Folie 33).")

#: Die automatische Aufteilung in Worten -- die Regel steht in :mod:`~opencivil.decke.aufteilung`.
AUTOMATISCH = T(
    "Automatisch, nach Folie 31 verallgemeinert: je Zelle zweier Feldstreifen trägt die Richtung, "
    "die Lager hat; trägt keine, fällt die Last dort aus. Tragen beide, geht die Last zum nahen "
    "Rand, wenn sie näher als ein Viertel der kürzeren Spannweite an einem Lager liegt, nahe zweier "
    "Ränder je zur Hälfte. Sonst geht sie mehr in die kürzere Spannweite: bei gleichen je zur "
    "Hälfte, ab dem Verhältnis {ganz_ab} ganz, dazwischen geradlinig. Ein Kragarm zählt "
    "doppelt (nach Vorgabe; die Norm lässt jede Aufteilung zu, die im Gleichgewicht ist, "
    "SIA 262:2025, 4.1.4.2.2).", ganz_ab=fest(GANZ_AB, 1))

#: Wie eine Platte ihre Richtungen selbst wählt -- die Regel steht in :mod:`~opencivil.decke.richtungen`;
#: ein ganzer Satz je Zahl der Platten, die es tun.
def von_selbst(platten: Sequence[str]) -> str:
    namen = verbunden([T("«{name}»", name=name) for name in platten], ", ")
    if len(platten) == 1:
        return T(
            "Die Richtungen der Platte {platten} wählt die Rechnung selbst, entlang der Ränder: "
            "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, "
            "denn Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen "
            "dieselben Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm "
            "lässt jede Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2).",
            platten=namen)
    return T(
        "Die Richtungen der Platten {platten} wählt die Rechnung selbst, entlang der Ränder: "
        "Richtung 1 läuft parallel zu den meisten Metern Rand – ein Rand quer dazu zählt mit, "
        "denn Richtung 2 steht rechtwinklig darauf. Platten, die aneinanderstossen, bekommen "
        "dieselben Richtungen, damit die Streifen über die Fuge laufen (nach Vorgabe; die Norm "
        "lässt jede Aufteilung zu, die im Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2).",
        platten=namen)

#: Wo die Rechnung Bänder legt -- die Regel steht in :mod:`~opencivil.decke.baender`.
BAENDER = T(
    "Die Bänder legt die Rechnung selbst, weil sie automatisch aufteilt: durch jede Stütze in den "
    "Richtungen der Platte, von Lager zu Lager, und innen an jedem offenen Rand – einem freien "
    "Rand, einem Lochrand, einer Fuge zu einer Platte mit anderen Richtungen –, wo die Streifen "
    "quer dazu schon ein Lager haben. Jedes Band liegt auf mindestens zwei Lagern; ein Träger "
    "oder eine Wand längs ersetzt es. Ein Band liegt auf den Trägern, die es kreuzt, und ein "
    "Band am Rand auf einem über Stützen (nach Vorgabe; die Norm lässt jede Aufteilung zu, die im "
    "Gleichgewicht ist, SIA 262:2025, 4.1.4.2.2).")

#: Der Anteil in die kürzere Spannweite fern der Lager (:func:`~opencivil.decke.aufteilung.in_der_mitte`).
MITTE = (r"\alpha_{\mathrm{kurz}} = \min\left(1;\ \frac{1}{2} + \frac{1}{2} \cdot "
         r"\frac{l_{\mathrm{lang}} / l_{\mathrm{kurz}} - 1}{" + fest(GANZ_AB, 1) + r" - 1}\right)")


#: Vom Streifen zur Platte -- die Transformation der Folie 14, rückwärts gelesen (:mod:`~opencivil.decke.feld`).
STREIFEN_IN_XY = (
    r"\begin{aligned} & m = \frac{M}{b} \qquad m_x = m \cdot \cos^2\varphi \qquad "
    r"m_y = m \cdot \sin^2\varphi \qquad m_{xy} = m \cdot \sin\varphi \cdot \cos\varphi \\ "
    r"& v = \frac{V}{b} \qquad v_x = v \cdot \cos\varphi \qquad v_y = v \cdot \sin\varphi "
    r"\qquad v_0 = \sqrt{v_x^2 + v_y^2} \end{aligned}")

#: Ein Flächenlager drückt gleichmässig über seine Breite (Folie 33).
FLAECHENLAGER = r"p_{\mathrm{Lager}} = \frac{R}{l}"

#: Die linearisierte Fliessbedingung, ``k = k' = 1`` (:func:`~opencivil.decke.feld.widerstaende`).
FLIESSBEDINGUNG = (
    r"\begin{aligned} & m_{xu} \ge m_x + |m_{xy}| \qquad m_{yu} \ge m_y + |m_{xy}| \\ "
    r"& m'_{xu} \ge -m_x + |m_{xy}| \qquad m'_{yu} \ge -m_y + |m_{xy}| \end{aligned}")

#: Trägt eine Platte schief zu x und y -- nach den Platten, die es tun, je Zahl ein ganzer Satz.
def schief(platten: Sequence[str]) -> str:
    namen = verbunden([T("«{name}»", name=name) for name in platten], ", ")
    if len(platten) == 1:
        return T(
            "Die Platte {platten} trägt schief zu x und y: ihre Streifen geben Drillmomente m_xy, bei "
            "45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung gilt "
            "nur näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, "
            "4.3.2.6); wo die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das "
            "eigens in die Bemessung (4.3.2.5).", platten=namen)
    return T(
        "Die Platten {platten} tragen schief zu x und y: ihre Streifen geben Drillmomente m_xy, bei "
        "45° halb so gross wie das Moment des Streifens. Die linearisierte Fliessbedingung gilt nur "
        "näherungsweise und nur, solange die Drillmomente mässig bleiben (SIA 262:2025, 4.3.2.6); wo "
        "die Hauptmomente deutlich schräg zur Bewehrung in x und y stehen, gehört das eigens in die "
        "Bemessung (4.3.2.5).", platten=namen)

#: Was ein Lastverteilelement zusätzlich braucht (:class:`~opencivil.decke.feld.Lastverteilelement`).
LASTVERTEILELEMENT = (
    r"\begin{aligned} & m'_{xu} \ge \frac{Q}{8} \cdot \frac{l_x}{l_y} \qquad "
    r"m_{xu} \ge \left(\frac{1}{2\pi} - \frac{1}{8}\right) \cdot Q \cdot \frac{l_x}{l_y} \\ "
    r"& m'_{yu} \ge \frac{Q}{8} \cdot \frac{l_y}{l_x} \qquad "
    r"m_{yu} \ge \left(\frac{1}{2\pi} - \frac{1}{8}\right) \cdot Q \cdot \frac{l_y}{l_x} \end{aligned}")

#: Die Schnittkräfte der Platte im Bericht: je Grösse ihr Zeichen, ihre Einheit und ihr Faktor aus SI.
SCHNITTKRAEFTE = (("m_x", "m_x", "kNm/m", 1e-3), ("m_y", "m_y", "kNm/m", 1e-3),
                  ("m_xy", "m_{xy}", "kNm/m", 1e-3), ("v_x", "v_x", "kN/m", 1e-3),
                  ("v_y", "v_y", "kN/m", 1e-3), ("v_0", "v_0", "kN/m", 1e-3))

#: Wie die Kraft längs eines Linienlagers verteilt ist, in der Streifenmethode.
LAENGS = T("Längs eines Linienlagers gibt jeder Durchlaufträger seine Kraft gleichmässig über das "
           "Stück ab, über das er geht; wo zwei dasselbe Stück tragen, zählen beide.")

#: Was ein eingespanntes Linienlager im Bericht über sein Moment sagt -- in beiden Verfahren.
EINGESPANNT = T(
    "Ebenso m_max, das Moment, das ein eingespanntes Lager hält, mit dem Vorzeichen der Platte: "
    "negativ, wo es oben zieht. Liegt Platte zu beiden Seiten, hält es nur den Unterschied "
    "ihrer Momente; dann gilt das Vorzeichen der Seite, die stärker zieht.")

#: Die Biegewiderstände: Grösse aus :data:`~opencivil.decke.feld.WIDERSTANDSGROESSEN`, Zeichen, Bedeutung.
WIDERSTAENDE = (("m_xu", "m_{xu}", T("unten, in x")), ("m_yu", "m_{yu}", T("unten, in y")),
                ("m_xu_oben", "m'_{xu}", T("oben, in x")), ("m_yu_oben", "m'_{yu}", T("oben, in y")))

#: Ja und nein in den Tabellen.
JA = {True: T("ja"), False: T("nein")}


def schreiben(p: Protokoll, system: "Deckensystem", befund: "Deckenbefund") -> None:
    """Die ganze Herleitung einer Decke -- nichts davon geht in den Befund ein, also still gar keine."""
    if p.still:
        return
    p.annahme(ANNAHME)
    _platten(p, system, befund.gerechnet)
    linienlager(p, befund.gerechnet)
    _lager(p, befund.gerechnet, befund.ergebnis)
    lasten(p, befund.gerechnet)
    lastwahl.schreiben(p, system.aus_schnee_wind)
    kombinationen.schreiben(p, system.gebildet)
    for m in befund.meldungen:
        (p.warnung if m.fehler else p.hinweis)(m.text)
    e = befund.ergebnis
    if e is None or e.aufteilungen is None:
        return
    _streifen(p, e)
    _aufteilung(p, befund.gerechnet)
    faelle(p, e)
    if not e.faelle:
        return
    _ansaetze(p, e)
    zellen = feld.zellen_von(e)
    for f in e.faelle:
        _fall(p, e, f, zellen)


def als_ort(punkt: geo.Punkt) -> str:
    return f"({fest(punkt[0], 2)}, {fest(punkt[1], 2)})"


def _platten(p: Protokoll, system: "Deckensystem", decke: Decke) -> None:
    zeilen = []
    for platte in decke.platten:
        beton = system.betone.get(platte.name)
        r1, r2 = (math.degrees(w) for w in platte.richtungen)
        zeilen.append([
            platte.name, Mathe(fest(abs(geo.flaeche(list(platte.ecken))), 2)),
            Mathe(fest(platte.h * 1e3, 0)), beton.name if beton is not None else "–",
            Mathe(fest(platte.E / 1e6, 0)) if platte.E else "–",
            Mathe(fest(platte.wichte * platte.h / 1e3, 2)) if platte.wichte else "–",
            Mathe(f"{fest(r1, 1)},\\ {fest(r2, 1)}"),
        ])
    if zeilen:
        p.tabelle([T("Platte"), Mathe(r"A\ [\mathrm{m}^{2}]"), Mathe(r"h\ [\mathrm{mm}]"), T("Beton"),
                   Mathe(r"E_{cm}\ [\mathrm{N/mm}^{2}]"), Mathe(r"g_k\ [\mathrm{kN/m}^{2}]"),
                   Mathe(r"\varphi_1,\ \varphi_2\ [°]")], zeilen, titel=T("Platten"))
        p.text(T("Das Eigengewicht je m² ist ρ · g · h, mit der Dichte des Stahlbetons und "
                 "g = 10 m/s²."))
    selbst = [platte.name for platte in decke.platten if platte.von_selbst]
    if selbst:
        p.text(von_selbst(selbst))


def linienlager(p: Protokoll, decke: Decke) -> None:
    """Die Linienlager, wie sie gezeichnet sind -- in beiden Verfahren gleich."""
    if decke.linienlager:
        p.tabelle([T("Linienlager"), T("von"), T("bis"), Mathe(r"L\ [\mathrm{m}]"), T("vertikal"),
                   T("eingespannt")],
                  [[l.name, als_ort(l.a), als_ort(l.b), Mathe(fest(math.dist(l.a, l.b), 2)),
                    JA[l.vertikal], JA[l.eingespannt]] for l in decke.linienlager],
                  titel=T("Linienlager"))


def _lager(p: Protokoll, decke: Decke, e: Optional[Ergebnis]) -> None:
    """Stützen mit ihren Bereichen, Träger mit ihrer Stufe und die Bänder."""
    if decke.stuetzen:
        bereiche = e.zerlegung.stuetzenbereiche if e is not None and e.zerlegung else {}
        zeilen = []
        for s in decke.stuetzen:
            bereich = bereiche.get(s.name)
            if bereich:
                lx = geo.bereich(bereich, (1.0, 0.0))
                ly = geo.bereich(bereich, (0.0, 1.0))
                masse = f"{fest(lx[1] - lx[0], 2)} × {fest(ly[1] - ly[0], 2)}"
            else:
                masse = "–"
            zeilen.append([s.name, als_ort(s.ort), f"{fest(s.bx * 1e3, 0)} × {fest(s.by * 1e3, 0)}",
                           masse, T("von Hand") if s.lx is not None else T("von selbst")])
        p.tabelle([T("Stütze"), T("Ort"), Mathe(r"b_x \times b_y\ [\mathrm{mm}]"),
                   Mathe(r"l_x \times l_y\ [\mathrm{m}]"), T("Stützenbereich")], zeilen,
                  titel=T("Stützen"))
    eigene = [u for u in decke.traeger if not u.von_selbst]
    if eigene:
        p.tabelle([T("Träger"), T("von"), T("bis"), Mathe(r"b\ [\mathrm{m}]"), T("Stufe")],
                  [[u.name, als_ort(u.a), als_ort(u.b), Mathe(fest(u.breite, 2)), f"{u.stufe:g}"]
                   for u in eigene], titel=T("Träger"))
    baender = [u for u in decke.traeger if u.von_selbst]
    if baender:
        p.tabelle([T("Band"), T("von"), T("bis"), Mathe(r"b\ [\mathrm{m}]"), T("wo")],
                  [[u.name, als_ort(u.a), als_ort(u.b), Mathe(fest(u.breite, 2)), art(u)] for u in baender],
                  titel=T("Bänder, von der Rechnung gelegt"))
        p.text(BAENDER)


def lasten(p: Protokoll, decke: Decke) -> None:
    """
    Die Lasten je Lastfall, wie sie beschrieben sind, und die Beiwerte der
    Kombinationen -- im Eigengewicht auch die Stege der Träger mit Höhe.
    """
    zeilen = []
    for lf in decke.lastfaelle:
        if lf.eigengewicht:
            zeilen.append([lf.name, T("Eigengewicht"), T("jede Platte"), Mathe(r"\rho \cdot g \cdot h")])
            zeilen.extend([lf.name, *_last(steg)] for steg in stege(decke))
        zeilen.extend([lf.name, *_last(last)] for last in lf.lasten)
    if zeilen:
        p.tabelle([T("Lastfall"), T("Last"), T("wo"), T("Wert")], zeilen,
                  titel=T("Lasten, nach unten positiv"))
    leer = [T("«{name}»", name=lf.name) for lf in decke.lastfaelle if not (lf.lasten or lf.eigengewicht)]
    if leer:
        p.text(T("Ohne Last: {namen}.", namen=verbunden(leer, ", ")))
    for k in decke.kombinationen:
        summe = verbunden([T("{beiwert:g} · «{name}»", beiwert=beiwert, name=lf)
                           for lf, beiwert in k.faktoren.items()], " + ")
        p.text(T("Kombination «{name}»: {summe}", name=k.name, summe=summe) if k.faktoren
               else T("Kombination «{name}»: keine Beiwerte – sie ist leer.", name=k.name))


def _last(last: Last) -> list:
    """Name, Ort und Wert einer Last für die Tabelle."""
    if isinstance(last, Flaechenlast):
        wo = (T("die ganze Platte") if last.platte
              else f"A = {fest(abs(geo.flaeche(list(last.ecken))), 2)} m²")
        return [last.name, wo, Mathe(f"{fest(last.wert / 1e3, 2)}" + r"\ \mathrm{kN/m^{2}}")]
    if isinstance(last, Linienlast):
        return [last.name, f"{als_ort(last.a)} – {als_ort(last.b)}",
                Mathe(f"{fest(last.wert / 1e3, 2)}" + r"\ \mathrm{kN/m}")]
    return [last.name, T("{ort}, verteilt über {lx} × {ly} m", ort=als_ort(last.ort), lx=fest(last.lx, 2),
                         ly=fest(last.ly, 2)),
            Mathe(f"{fest(last.wert / 1e3, 1)}" + r"\ \mathrm{kN}")]


def _streifen(p: Protokoll, e: Ergebnis) -> None:
    z = e.zerlegung
    zeilen = []
    for r in z.richtungen:
        feld = z.feldstreifen(r)
        if not feld:
            continue
        breiten = [s.breite for s in feld]
        zeilen.append([r.name, Mathe(fest(math.degrees(r.winkel), 1)), str(len(feld)),
                       Mathe(f"{fest(min(breiten), 3)} \\ldots {fest(max(breiten), 3)}"),
                       f"{feld[0].name} … {feld[-1].name}"])
    p.tabelle([T("Richtung"), Mathe(r"\varphi\ [°]"), T("Feldstreifen"), Mathe(r"b\ [\mathrm{m}]"),
               T("Namen")], zeilen, titel=T("Streifen"))
    p.text(T("Je Richtung sind die Streifen höchstens {breite} m breit; geteilt wird an jeder Ecke "
             "einer Platte, jedem Rand eines Trägers und Stützenbereichs und jedem Ende eines "
             "Linienlagers.", breite=fest(e.decke.streifenbreite, 2)))
    if z.traeger:
        reihe = verbunden([T("{name} ({stufe})", name=u.name, stufe=_stufe(u.traeger))
                           for u in sorted(z.traeger, key=lambda s: s.stufe)], ", ")
        baender = any(u.traeger.von_selbst for u in z.traeger)
        traeger = any(not u.traeger.von_selbst for u in z.traeger)
        if baender and traeger:
            p.text(T("Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder "
                     "und die Träger, die tiefere Stufe zuerst: {reihe}. Was ein Durchlaufträger an "
                     "Lagerkraft abgibt, ist die Last dessen, auf dem er liegt.", reihe=reihe))
        elif baender:
            p.text(T("Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Bänder, "
                     "die tiefere Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft "
                     "abgibt, ist die Last dessen, auf dem er liegt.", reihe=reihe))
        else:
            p.text(T("Gerechnet wird von unten nach oben: zuerst die Feldstreifen, dann die Träger, "
                     "die tiefere Stufe zuerst: {reihe}. Was ein Durchlaufträger an Lagerkraft "
                     "abgibt, ist die Last dessen, auf dem er liegt.", reihe=reihe))


def _stufe(u: Traeger) -> str:
    """Die Stufe eines Trägers -- ein Band sagt stattdessen, wo es liegt."""
    return T("Band {art}", art=art(u)) if u.von_selbst else T("Stufe {stufe:g}", stufe=u.stufe)


def _aufteilung(p: Protokoll, decke: Decke) -> None:
    if decke.aufteilung is Aufteilung.FEST:
        p.text(T("Aufteilung fest: {eins} % der Last in Richtung 1, {zwei} % in Richtung 2.",
                 eins=fest(decke.anteil * 100.0, 0), zwei=fest((1.0 - decke.anteil) * 100.0, 0)))
    else:
        p.text(AUTOMATISCH)
        p.gleichung(MITTE, titel=T("Fern der Lager, in die kürzere Spannweite"))
    if decke.zonen:
        p.tabelle([T("Zone"), Mathe(r"A\ [\mathrm{m}^{2}]"), T("in Richtung 1"), T("in Richtung 2")],
                  [[zone.name, Mathe(fest(abs(geo.flaeche(list(zone.ecken))), 2)),
                    f"{fest(zone.anteil * 100.0, 0)} %", f"{fest((1.0 - zone.anteil) * 100.0, 0)} %"]
                   for zone in decke.zonen], titel=T("Zonen – sie gehen der Aufteilung vor"))
    richtungen = {richtungen_der_platte(pl)[0].name + " / " + richtungen_der_platte(pl)[1].name
                  for pl in decke.platten}
    if len(richtungen) > 1:
        p.text(T("Die Platten tragen in verschiedenen Richtungen: {richtungen}. Die Aufteilung gilt "
                 "je Platte in ihren zwei Richtungen.", richtungen="; ".join(sorted(richtungen))))


#: Was die Lager tragen, in der Streifenmethode.
GETRAGEN = T("Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf "
             "einem Streifen, der nicht trägt.")


def faelle(p: Protokoll, e, getragen: str = GETRAGEN) -> None:
    """
    Je Lastfall und Kombination die Last und was die Lager tragen -- die
    Probe --, und die Meldungen der Fälle. ``getragen`` sagt, was die Lager
    tragen: alles ausser dem, was neben den Platten liegt, und dem, was das
    Verfahren nicht trägt.
    """
    if not e.faelle:
        return
    p.tabelle([T("Fall"), Mathe(r"Q\ [\mathrm{kN}]"), Mathe(r"Q_{\mathrm{daneben}}\ [\mathrm{kN}]"),
               Mathe(r"Q_{\mathrm{nicht\ getragen}}\ [\mathrm{kN}]"), Mathe(r"\sum R\ [\mathrm{kN}]")],
              [[f.name, *(Mathe(fest(w / 1e3, 1)) for w in (f.summe, f.daneben, f.nicht_getragen, f.lagerkraft))]
               for f in e.faelle], titel=T("Last und Lagerkräfte je Fall"))
    p.text(getragen)
    for m in e.fallmeldungen():
        (p.warnung if m.fehler else p.hinweis)(m.text)


# ===========================================================================
# Ansätze und je Fall
# ===========================================================================


def _ansaetze(p: Protokoll, e: Ergebnis) -> None:
    """Wie aus den Durchlaufträgern die Platte wird -- je einmal, was die Decke braucht."""
    decke = e.decke
    p.ansatz(STREIFEN_IN_XY, titel=T("Vom Streifen zur Platte: je Meter, in den Achsen x und y"),
             referenz="Stahlbeton II, 7.2 Platten, Folie 14", name="Schnittkräfte eines Streifens in x und y")
    p.text(T("Ein Streifen der Breite b in der Richtung φ gegen x trägt mit M und V; je Meter sind "
             "das m und v. An einer Stelle zählen alle Streifen über ihr: je Richtung ein "
             "Feldstreifen und jeder Träger, in dessen Fläche sie liegt."))
    if decke.traeger or decke.stuetzen:
        p.ansatz(FLAECHENLAGER, titel=T("Ein Flächenlager drückt gleichmässig über seine Breite l"),
                 referenz="Stahlbeton II, 7.2 Platten, Folie 33", name="Pressung eines Flächenlagers")
        p.text(T("Ein Träger oder Stützenbereich trägt einen Streifen nicht in einem Punkt: seine "
                 "Lagerkraft R drückt gleichmässig über die Breite l, die beide teilen. Beim Träger "
                 "wird diese Pressung zu seiner Last."))
    p.ansatz(FLIESSBEDINGUNG, titel=T("Erforderliche Biegewiderstände, linearisierte Fliessbedingung"),
             referenz="SIA 262:2025, 4.3.2.6, (34)", name="Linearisierte Fliessbedingung")
    schraeg = [pl.name for pl in decke.platten if any(r.schief for r in richtungen_der_platte(pl))]
    if schraeg:
        p.hinweis(schief(schraeg))
    if decke.stuetzen or any(isinstance(l, Punktlast) for lf in decke.lastfaelle for l in lf.lasten):
        p.ansatz(LASTVERTEILELEMENT, titel=T("Was ein Lastverteilelement l_x × l_y zusätzlich braucht"),
                 referenz="Stahlbeton II, 7.2 Platten, Folie 38", name="Lastverteilelement")
        p.text(T("Über einer Stütze nehmen die Streifen die Stützenkraft Q als gleichmässige "
                 "Pressung im Stützenbereich ab; damit sie als Punkt hineinpasst, braucht der Bereich "
                 "die Widerstände oben. Unter einer Einzellast Q tauschen oben und unten."))


def _fall(p: Protokoll, e: Ergebnis, f: Fallergebnis, zellen: Sequence[Sequence[geo.Punkt]]) -> None:
    """
    Ein Lastfall oder eine Kombination: Durchlaufträger, Lager, Platte,
    Biegewiderstände, Lastverteilelemente.
    """
    kombination = any(k.name == f.name for k in e.decke.kombinationen)
    p.titel(T("Kombination «{name}»", name=f.name) if kombination
            else T("Lastfall «{name}»", name=f.name), ebene=3)
    if not f.durchlauftraeger:
        p.text(T("Nichts trägt in diesem Fall."))
        return
    _durchlauftraeger(p, e, f)
    lagerkraefte(p, e, f, LAENGS)
    proben = feld.proben(e, f, zellen)
    if proben:
        schnittkraefte(p, proben)
        widerstaende(p, proben)
    _lastverteilelemente(p, e, f)


def _durchlauftraeger(p: Protokoll, e: Ergebnis, f: Fallergebnis) -> None:
    """Jeder Durchlaufträger, je Meter seiner Breite -- gleiche Feldstreifen nebeneinander in einer Zeile."""
    zeilen: List[Tuple[List[str], Tuple[str, ...], Optional[Tuple[str, int]]]] = []
    for streifen, stueck, t in _reihe(e.zerlegung):
        r = f.durchlauftraeger.get(t.name)
        if r is None:
            # Ein Durchlaufträger ohne Last steht nicht da -- und trennt seine Nachbarn.
            if zeilen:
                zeilen[-1] = (*zeilen[-1][:2], None)
            continue
        b = streifen.breite
        m = extremwerte(r.stuecke, lambda t: t.M)
        (s_klein, m_klein), (s_gross, m_gross) = m.kleinst, m.groesst
        lager = " · ".join(f"{k.auflager.name} {fest(k.F / b / 1e3, 1)}" for k in r.lagerkraefte)
        werte = (fest(b, 3), fest(t.L, 2), fest(r.last / b / 1e3, 1), lager,
                 *_mit_stelle(m_klein / b, t.s0 + s_klein), *_mit_stelle(m_gross / b, t.s0 + s_gross))
        # Zusammen nur gleich gezählte Stücke von Feldstreifen derselben Richtung; ein Träger steht für sich.
        gruppe = (streifen.richtung.name, stueck) if streifen.stufe == 0 else None
        if zeilen and gruppe is not None and zeilen[-1][1:] == (werte, gruppe):
            zeilen[-1][0].append(t.name)
        else:
            zeilen.append(([t.name], werte, gruppe))
    p.tabelle([T("Durchlaufträger"), Mathe(r"b\ [\mathrm{m}]"), Mathe(r"L\ [\mathrm{m}]"),
               Mathe(r"Q/b\ [\mathrm{kN/m}]"), T("Lager [kN/m]"), Mathe(r"m_{\min}\ [\mathrm{kNm/m}]"),
               Mathe(r"s\ [\mathrm{m}]"), Mathe(r"m_{\max}\ [\mathrm{kNm/m}]"), Mathe(r"s\ [\mathrm{m}]")],
              [[namen[0] if len(namen) == 1 else f"{namen[0]} … {namen[-1]}", *map(zahl, werte[:3]),
                werte[3], *map(zahl, werte[4:])] for namen, werte, _ in zeilen],
              titel=T("Durchlaufträger, je Meter ihrer Breite"))
    p.text(T("Q ist die Last auf dem Durchlaufträger, mit dem, was tiefere Durchlaufträger in ihn "
             "geben. s misst längs der Richtung φ des Durchlaufträgers, s = x · cos φ + y · sin φ: in "
             "x ist s = x, in y ist s = y. Nebeneinander liegende Durchlaufträger, die dasselbe "
             "tragen, stehen in einer Zeile."))


def _reihe(z: Zerlegung) -> List[Tuple[Streifen, int, Durchlauftraeger]]:
    """
    Die Durchlaufträger in der Reihe der Zerlegung, je mit der Nummer ihres Stücks
    im Streifen -- nur je Richtung der Feldstreifen erst alle ersten Stücke,
    dann alle zweiten: so steht x1.2 neben x2.2 statt hinter x1.1.
    """
    reihe: List[Tuple[Streifen, int, Durchlauftraeger]] = []
    for r in z.richtungen:
        feldstreifen = z.feldstreifen(r)
        for stueck in range(max((len(s.durchlauftraeger) for s in feldstreifen), default=0)):
            reihe += [(s, stueck, s.durchlauftraeger[stueck]) for s in feldstreifen
                      if stueck < len(s.durchlauftraeger)]
    return reihe + [(u, stueck, t) for u in z.traeger for stueck, t in enumerate(u.durchlauftraeger)]


def _mit_stelle(m: float, s: float) -> Tuple[str, str]:
    """Ein Moment in kNm/m und wo es liegt -- ausser es steht als null da."""
    wert = fest(m / 1e3, 1)
    return wert, fest(s, 2) if wert != "0.0" else "–"


def zahl(text: str):
    """Eine Zahl als Formel, damit ihr Minus eines ist; der Strich bleibt Text."""
    return text if text == "–" else Mathe(text)


def lagerkraefte(p: Protokoll, e, f, wie: str) -> None:
    """
    Was jedes Lager trägt; längs eines Linienlagers die Spitze und,
    eingespannt, die des Moments -- ``wie`` sagt, wie die Kraft längs eines
    Linienlagers verteilt ist.
    """
    eingespannt = any(l.eingespannt for l in e.decke.linienlager)
    zeilen = []
    for s in e.decke.stuetzen:
        zeilen.append([verbunden((s.name, T("Stütze")), " · "), Mathe(fest(f.stuetzenkraft(s.name) / 1e3, 1)), "–"]
                      + (["–"] if eingespannt else []))
    for l in e.decke.linienlager:
        r_max, m_max = spitzen(f.lagerstufen(l))
        zeilen.append([verbunden((l.name, T("Linienlager")), " · "), Mathe(fest(f.wandkraft(l.name) / 1e3, 1)),
                       Mathe(fest(r_max / 1e3, 1))]
                      + ([Mathe(fest(m_max / 1e3, 1)) if l.eingespannt else "–"] if eingespannt else []))
    if not zeilen:
        return
    p.tabelle([T("Lager"), Mathe(r"F\ [\mathrm{kN}]"), Mathe(r"r_{\max}\ [\mathrm{kN/m}]")]
              + ([Mathe(r"m_{\max}\ [\mathrm{kNm/m}]")] if eingespannt else []),
              zeilen, titel=T("Lagerkräfte"))
    p.text(verbunden((wie, T("r_max ist der Wert mit dem grössten Betrag."),
                      *((EINGESPANNT,) if eingespannt else ())), " "))


def schnittkraefte(p: Protokoll, proben: Sequence[feld.Probe], groessen=SCHNITTKRAEFTE,
                   wo: str = T("Gesucht am Schwerpunkt jeder Zelle der Bilder und an den Stellen, an "
                               "denen ein Durchlaufträger springt oder Querkraft oder Last null "
                               "werden.")) -> None:
    """Die grössten und kleinsten Schnittkräfte der Platte, mit Ort -- ``wo`` sagt, wo gesucht ist."""
    zeilen = []
    for groesse, zeichen, einheit, faktor in groessen:
        (ort_klein, klein), (ort_gross, gross) = feld.extrem(proben, lambda k, g=groesse: k.groesse(g))
        zeilen.append([Mathe(zeichen), Mathe(f"{fest(klein * faktor, 1)}\\ \\mathrm{{{einheit}}}"),
                       ort_von(ort_klein, klein * faktor),
                       Mathe(f"{fest(gross * faktor, 1)}\\ \\mathrm{{{einheit}}}"),
                       ort_von(ort_gross, gross * faktor)])
    p.tabelle([T("Grösse"), T("kleinst"), T("Ort"), T("grösst"), T("Ort")], zeilen,
              titel=T("Schnittkräfte der Platte, je Meter"))
    p.text(verbunden((wo, T("Momente positiv mit Zug unten.")), " "))


def widerstaende(p: Protokoll, proben: Sequence[feld.Probe],
                 titel: str = T("Erforderliche Biegewiderstände, ohne Lastverteilelemente")) -> None:
    """Die grössten erforderlichen Biegewiderstände, mit Ort."""
    zeilen = []
    for groesse, zeichen, wo in WIDERSTAENDE:
        _, (stelle, wert) = feld.extrem(proben, lambda k, n=groesse: k.groesse(n))
        zeilen.append([Mathe(zeichen), wo, Mathe(fest(wert / 1e3, 1) + r"\ \mathrm{kNm/m}"),
                       ort_von(stelle, wert / 1e3)])
    p.tabelle([T("Widerstand"), T("Seite"), T("erforderlich"), T("Ort")], zeilen, titel=titel)


def ort_von(stelle: geo.Punkt, wert: float) -> str:
    """Wo ein Wert liegt, in der Einheit des Berichts -- ausser er steht als null da: das ist er an vielen Orten."""
    return als_ort(stelle) if fest(wert, 1) != "0.0" else "–"


def _lastverteilelemente(p: Protokoll, e: Ergebnis, f: Fallergebnis) -> None:
    """Je Stütze und Einzellast, was ihr Bereich zusätzlich braucht."""
    elemente = feld.lastverteilelemente(e, f)
    if not elemente:
        return
    zeilen = []
    for l in elemente:
        (oben_x, unten_x), (oben_y, unten_y) = l.zusatz()
        zeilen.append([verbunden((l.name, T("Stütze") if l.art == "stuetze" else T("Einzellast")), " · "),
                       Mathe(fest(l.Q / 1e3, 1)), Mathe(f"{fest(l.lx, 2)} \\times {fest(l.ly, 2)}"),
                       *(Mathe(fest(w / 1e3, 1)) for w in (-oben_x, unten_x, -oben_y, unten_y))])
    p.tabelle([T("Element"), Mathe(r"Q\ [\mathrm{kN}]"), Mathe(r"l_x \times l_y\ [\mathrm{m}]"),
               *(Mathe(f"{m}\\ [\\mathrm{{kNm/m}}]") for m in ("m'_{xu}", "m_{xu}", "m'_{yu}", "m_{yu}"))],
              zeilen, titel=T("Lastverteilelemente: was der Bereich zusätzlich braucht"))
