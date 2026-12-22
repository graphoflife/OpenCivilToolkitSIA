"""
opencivil/stuetzmauer/herleitung.py -- wie eine Stützmauer ihre Rechnung aufschreibt.

VERANTWORTUNG:
Die Herleitung zu :func:`~.kraefte.rechne`, in dieser Folge: was angenommen
ist, Form und Breite der Sohle; die Gewichte mit ihrer Lage; der Erddruck
auf die gedachte Ebene, für die Standsicherheit und für Beton und Gebrauch,
geschrieben von :mod:`opencivil.erddruck.herleitung`; das Wasser; je
Sohlfall, was mit welchem Beiwert an der Sohle wirkt, und die Pressung; was
in Wand und Fussplatte wirkt, bei der Schwergewichtsmauer in ihren Fugen --
die Schnitte schreiben die Nachweise (:mod:`.beton`, :mod:`.unbewehrt`) --;
zuletzt die Steifigkeit der Fussplatte und was die Rechnung nicht enthält.

EINHEITEN:
Der Befund in m und kN, die Werte der Herleitung in SI, je Meter Mauer.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Dict, List, Sequence, Tuple

from opencivil.core.einheiten import KN_PRO_M3, Groesse, fest
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.erddruck import herleitung as erddruckherleitung
from opencivil.fundament.herleitung import pressung_schreiben, steifigkeit_schreiben
from opencivil.fundament.pressung import REFERENZ_STEIFIGKEIT, STARR
from opencivil.nachweis.groessen import kraft, meter, moment
from opencivil.stuetzmauer.fugen import STELLEN
from opencivil.stuetzmauer.geometrie import Koerper, Winkelform
from opencivil.stuetzmauer.kraefte import (
    TRAGSICHERHEIT, Befund, Einwirkung, Mauerdruck, Sohle, Sohlfall, zuschlag,
)
from opencivil.stuetzmauer.schnitte import regeln

if TYPE_CHECKING:
    from opencivil.core.berechnung import Eingaben
    from opencivil.stuetzmauer.bauteil import Stuetzmauer

REFERENZ_ERHOEHT = "SIA 267:2013, 12.4.3.2, 12.4.3.3"
REFERENZ_ZUSCHLAG = "SIA 267:2013, 12.4.2.1"
REFERENZ_VERDICHTEN = "SIA 267:2013, 12.4.3.6"
REFERENZ_REIBUNG = "SIA 267:2013, 12.4.2.2"
REFERENZ_MASSIV = "SIA 262:2025, 5.5.1.1"
REFERENZ_DILATATION = "SIA 262:2025, 5.4.1"


def _zahl(wert: float, stellen: int = 1) -> Mathe:
    return Mathe(fest(wert, stellen))


# ===========================================================================
# Was die Nachweise mitlesen
# ===========================================================================


def breite_schreiben(p: Protokoll, w: Zwischenwerte, e: "Eingaben", b: Befund) -> Wert:
    """Die Breite der Sohle: ``l_V + d_u + l_H``, ohne Fussplatte ``a_V + d_o + a_H``."""
    B = meter(w, "B", "B", b.mauer.form.B, 2)
    if not isinstance(b.mauer.form, Winkelform):
        p.formel(B, r"@a_V + @d_o + @a_H", {n: e[n] for n in ("a_V", "d_o", "a_H")},
                 titel=T("Breite der Sohle"), name="Breite der Sohle einer Schwergewichtsmauer")
        return B
    p.formel(B, r"@l_V + @d_u + @l_H", {n: e[n] for n in ("l_V", "d_u", "l_H")},
             titel=T("Breite der Sohle"), name="Breite der Sohle einer Winkelstützmauer")
    return B


def summe_schreiben(p: Protokoll, w: Zwischenwerte, s: Sohle) -> Tuple[Wert, Wert]:
    """N, T und M eines Sohlfalls an der Sohle -- zurück kommen N und M."""
    p.text(T("An der Sohle, aus der Rechnung der Mauer – {fall}.", fall=s.fall.beschriftung))
    N = kraft(w, "N_S", "N_S", 1e3 * s.N, True)
    p.wert(N, titel=T("Normalkraft an der Sohle"))
    M = moment(w, "M_S", "M_S", 1e3 * s.M, True)
    p.wert(M, titel=T("Moment um die Mitte der Sohle, positiv nach vorn"))
    return N, M


# ===========================================================================
# Die Rechnung
# ===========================================================================


def schreiben(f: "Stuetzmauer", b: Befund, e: "Eingaben", p: Protokoll) -> None:
    """Die ganze Herleitung der Prozedur."""
    if p.still:
        return
    m = b.mauer
    w = Zwischenwerte(f.rechnung.id)
    if not b.bereit:
        for meldung in b.meldungen:
            (p.warnung if meldung.haelt_an else p.hinweis)(meldung.text)
        return
    p.titel(T("Form"), ebene=3)
    p.annahme(T("Die Mauer im Schnitt, je Meter Länge. x zählt ab der Vorderkante der Sohle nach "
                "hinten, die Tiefe ab der Oberkante der Mauer nach unten; die Schichten liegen "
                "waagrecht, vorn wie hinten."))
    B = breite_schreiben(p, w, e, b)
    _gewichte(p, w, e, b, B)
    _erddruck(f, p, b)
    if m.wasser is not None:
        p.titel(T("Wasser"), ebene=3)
        p.annahme(T("Hinten und vorn drückt das Wasser waagrecht, mit demselben Lastbeiwert "
                    "({stelle}). Unter der Sohle hebt es, zwischen beiden Spiegeln geradlinig "
                    "verteilt – nach Vorgabe, nicht nachgeschlagen.",
                    stelle=normstelle("SIA 267:2013, 12.5.2.1, (80), (81)")))
        if m.sohle_undrainiert:
            p.text(T("Der Boden unter der Sohle trägt undrainiert: Grundbruch und Gleiten rechnen "
                     "mit totalen Spannungen, und der Auftrieb zählt dort nicht."))
    else:
        p.annahme(T("Ohne Grundwasser: eine Drainage hält das Wasser hinter der Mauer unter der "
                    "Sohle. Der Grundbruch rechnet mit einem Spiegel auf ihrer Höhe."))
    _sohlen(f, p, b, B)
    if b.beton is not None:
        _beton(p, b)
        _steifigkeit(p, w, e, b, B)
    else:
        _fugen(p, b)
    p.titel(T("Nicht gerechnet"), ebene=3)
    for satz in hinweise(b):
        p.hinweis(satz)


def hinweise(b: Befund) -> List[str]:
    """Was zu bedenken bleibt: unter den Nachweisen und am Ende der Herleitung."""
    m = b.mauer
    saetze = [meldung.text for meldung in b.meldungen if not meldung.haelt_an]
    if m.druck_gebrauch is Mauerdruck.AKTIV:
        saetze.append(T("Beton und Gebrauch rechnen mit dem aktiven Erddruck; die Norm verlangt im "
                        "Gebrauch in der Regel mindestens den erhöhten ({stelle}).",
                        stelle=normstelle(REFERENZ_ERHOEHT)))
    if m.erdwiderstand:
        saetze.append(T("Der Erdwiderstand vor dem Fuss trägt nur, wenn dieser Boden immer liegen "
                        "bleibt und die Mauer sich etwas gegen ihn verschieben darf."))
        if b.widerstand is None:
            saetze.append(T("Der Erdwiderstand gibt nichts: das Gelände vorn liegt für ihn um "
                            "Δa = {da:.2f} m tiefer ({stelle}), und so tief reicht der Fuss "
                            "nicht.", da=zuschlag(m.form.H), stelle=normstelle(REFERENZ_ZUSCHLAG)))
    if b.K is not None and b.K < STARR:
        saetze.append(T("Die Fussplatte ist gegenüber dem Boden nicht starr, K < {grenze} "
                        "({stelle}): die Pressung ist nicht eben, und die Setzung rechnet "
                        "schlaff, unter der Mitte.", grenze=STARR,
                        stelle=normstelle(REFERENZ_STEIFIGKEIT)))
    if b.beton is not None:
        saetze += regeln(b.beton)
        saetze.append(T("Nicht gerechnet sind der Druck, den das Verdichten hinter der Wand gibt "
                        "({stelle}), und die Ecke: wie die Stäbe der Wand in der Fussplatte "
                        "verankert sind.", stelle=normstelle(REFERENZ_VERDICHTEN)))
    else:
        saetze.append(T("Ohne Bewehrung verteilt nichts die Risse aus Schwinden und Temperatur: "
                        "Dilatationsfugen quer zur Mauer helfen ({stelle}).",
                        stelle=normstelle(REFERENZ_DILATATION)))
        saetze.append(T("Nicht gerechnet ist der Druck, den das Verdichten hinter der Mauer gibt "
                        "({stelle}).", stelle=normstelle(REFERENZ_VERDICHTEN)))
    saetze.append(T("Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das "
                    "rechnet die App «Böschung»."))
    return saetze


# ===========================================================================
# Gewicht
# ===========================================================================


def _gewichte(p: Protokoll, w: Zwischenwerte, e: "Eingaben", b: Befund, B: Wert) -> None:
    """Der Beton als Formeln, dazu die Tabelle aller Körper mit ihrer Lage."""
    m = b.mauer
    p.titel(T("Gewichte"), ebene=3)
    gamma = w.wert("gamma_c", r"\gamma_c", Groesse.aus_si(1e3 * m.gamma_beton, KN_PRO_M3), 1)
    G = {k.kurz: k for k in b.koerper}
    if isinstance(m.form, Winkelform):
        _gewicht_winkel(p, w, e, gamma, G, B)
        p.text(T("Der Boden auf der Fussplatte zählt als Gewicht, über dem Grundwasser mit γ, "
                 "darunter mit γ_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit "
                 "G · (B/2 − x) um die Mitte der Sohle."))
    else:
        p.formel(gamma, r"@rho \cdot @g", {"rho": e["rho_c"], "g": e["g"]},
                 titel=T("Raumlast des unbewehrten Betons"),
                 name="Raumlast des unbewehrten Betons einer Stützmauer")
        p.formel(kraft(w, "G_M", "G_M", 1e3 * G["mauer"].G, True),
                 r"@gamma \cdot \frac{@d_o + @B}{2} \cdot @H",
                 {"gamma": gamma, "d_o": e["d_o"], "B": B, "H": e["H"]},
                 titel=T("Gewicht der Mauer"), name="Gewicht einer Schwergewichtsmauer")
        p.text(T("Der Boden auf einer geneigten Vorderseite zählt als Gewicht, über dem "
                 "Grundwasser mit γ, darunter mit γ_g. Ein Gewicht im Abstand x von der "
                 "Vorderkante dreht mit G · (B/2 − x) um die Mitte der Sohle."))
    p.tabelle([T("Körper"), Mathe("G"), Mathe(r"G\ [\mathrm{kN/m}]"), Mathe(r"x\ [\mathrm{m}]")],
              [[k.name, Mathe(k.zeichen), _zahl(k.G), _zahl(k.x, 3)] for k in b.koerper],
              titel=T("Gewichte und ihre Lage"))


def _gewicht_winkel(p: Protokoll, w: Zwischenwerte, e: "Eingaben", gamma: Wert,
                    G: Dict[str, Koerper], B: Wert) -> None:
    """Wand und Fussplatte aus Stahlbeton."""
    p.formel(gamma, r"@rho \cdot @g", {"rho": e["rho_sb"], "g": e["g"]},
             titel=T("Raumlast des Stahlbetons"), name="Raumlast des Stahlbetons einer Stützmauer")
    p.formel(kraft(w, "G_W", "G_W", 1e3 * G["wand"].G, True),
             r"@gamma \cdot \frac{@d_o + @d_u}{2} \cdot \left(@H - @h_F\right)",
             {"gamma": gamma, **{n: e[n] for n in ("d_o", "d_u", "H", "h_F")}},
             titel=T("Gewicht der Wand"), name="Gewicht der Wand einer Stützmauer")
    p.formel(kraft(w, "G_F", "G_F", 1e3 * G["platte"].G, True), r"@gamma \cdot @B \cdot @h_F",
             {"gamma": gamma, "B": B, "h_F": e["h_F"]},
             titel=T("Gewicht der Fussplatte"), name="Gewicht der Fussplatte einer Stützmauer")


# ===========================================================================
# Erddruck
# ===========================================================================


def _erddruck(f: "Stuetzmauer", p: Protokoll, b: Befund) -> None:
    """Der Erddruck auf die Mauer oder die gedachte Ebene, je Art, und der Erdwiderstand davor."""
    m = b.mauer
    gleich = b.erddruck_gebrauch is b.erddruck
    p.titel(T("Erddruck auf die Mauer") if gleich else T("Erddruck für die Standsicherheit"))
    if isinstance(m.form, Winkelform):
        p.annahme(T("Der Erddruck wirkt auf eine gedachte lotrechte Ebene am hinteren Ende der "
                    "Fussplatte, von der Sohle bis zum Gelände darüber, parallel zum Gelände; der "
                    "Boden davor zählt als Gewicht (nach Vorgabe, nicht nachgeschlagen). Das Buch "
                    "nimmt dafür eine schräge Ebene ({kap}): bei langer Fussplatte geben beide "
                    "dasselbe, bei kurzer liegt die lotrechte auf der sicheren Seite.",
                    kap=normstelle("Kap. 9.3.17")))
    else:
        p.annahme(T("Der Erddruck wirkt direkt auf die Rückseite der Mauer, geneigt, wo sie es "
                    "ist, mit der Reibung einer rauen Wand ({stelle}).",
                    stelle=normstelle(REFERENZ_REIBUNG)))
    # Was für alle ihre Erddrücke gilt, einmal -- dict statt set: es bleibt die Folge.
    waende = [d.wand for d in (b.erddruck, b.erddruck_gebrauch, b.widerstand) if d is not None]
    for satz in dict.fromkeys(satz for wand in waende
                              for satz in erddruckherleitung.annahmen(wand)):
        p.annahme(satz)
    erddruckherleitung.schreiben(p, b.erddruck, f"{f.rechnung.id}.erddruck", im_bauteil=True)
    if not gleich:
        p.titel(T("Erddruck für Beton und Gebrauch"))
        p.text(T("Im Gebrauch verschiebt sich die Mauer weniger, und hinter ihr wird verdichtet: "
                 "dort gilt in der Regel mindestens der erhöhte aktive Erddruck ({stelle}). Mit "
                 "ihm rechnet auch der Beton.", stelle=normstelle(REFERENZ_ERHOEHT)))
        erddruckherleitung.schreiben(p, b.erddruck_gebrauch,
                                     f"{f.rechnung.id}.erddruck_gebrauch", im_bauteil=True)
    if b.widerstand is not None:
        p.titel(T("Erdwiderstand vor dem Fuss"))
        p.text(T("Das Gelände vorn liegt dafür um Δa = {da:.2f} m tiefer, 10 % der Höhe der Mauer, "
                 "höchstens 0.50 m ({stelle}). Der Erdwiderstand zählt nur gegen das Gleiten und "
                 "im Grundbruch, an einer glatten Wand und ohne sein Moment: das ist die sichere "
                 "Seite.", da=zuschlag(m.form.H), stelle=normstelle(REFERENZ_ZUSCHLAG)))
        erddruckherleitung.schreiben(p, b.widerstand, f"{f.rechnung.id}.erdwiderstand",
                                     im_bauteil=True)


# ===========================================================================
# Die Sohle
# ===========================================================================

#: Was ein Sohlfall ist, je ein Satz.
_SOHLFALL = {
    Sohlfall.SUP: T("Für Grundbruch und Gleiten: das Gewicht ungünstig, mit den "
                    "veränderlichen lotrechten Lasten."),
    Sohlfall.INF: T("Für Grundbruch und Gleiten: das Gewicht günstig, ohne die "
                    "veränderlichen lotrechten Lasten."),
    Sohlfall.KIPPEN: T("Für das Kippen, Grenzzustand Typ 1: das Gewicht günstig; eine "
                       "veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert."),
    Sohlfall.KERN: T("Im Gebrauch, für den Kern: alles einfach, die veränderlichen Lasten mal ψ; "
                     "eine veränderliche lotrechte Last zählt nur, wo sie die Ausmitte "
                     "vergrössert."),
    Sohlfall.SETZUNG: T("Im Gebrauch, für die Setzung: alles einfach, die veränderlichen Lasten "
                        "mal ψ."),
}


def _sohlen(f: "Stuetzmauer", p: Protokoll, b: Befund, B: Wert) -> None:
    """Die Einwirkungen einmal je Erddruck, dann je Sohlfall Beiwerte, Summe und Pressung."""
    p.titel(T("Kräfte an der Sohle"))
    p.text(T("N drückt nach unten, T schiebt nach vorn, M dreht um die Mitte der Sohle und ist "
             "positiv, wo es die Pressung an der Vorderkante hebt. Alle Kräfte je Meter Mauer."))
    p.ansatz(r"N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad "
             r"M = \sum \gamma \cdot M_k", titel=T("Summe an der Sohle"),
             name="Kräfte an der Sohle einer Stützmauer")
    for fall, s in b.sohlen.items():
        w = Zwischenwerte(f"{f.rechnung.id}.{fall.value}")
        p.titel(fall.beschriftung, ebene=3)
        p.text(_SOHLFALL[fall])
        p.tabelle(*postentabelle(s), titel=T("Einwirkungen, charakteristisch, und ihre Beiwerte"))
        N = kraft(w, "N_S", "N_S", 1e3 * s.N, True)
        p.wert(N, titel=T("Normalkraft an der Sohle"))
        if fall in TRAGSICHERHEIT:
            p.wert(kraft(w, "T_S", "T_S", 1e3 * s.H, True), titel=T("Schub in der Sohle"))
        M = moment(w, "M_S", "M_S", 1e3 * s.M, True)
        p.wert(M, titel=T("Moment um die Mitte der Sohle, positiv nach vorn"))
        pressung_schreiben(p, w, s.pressung, N=N, M_x=M, M_y=None, B_x=B, B_y=None)


def postentabelle(s: Sohle) -> Tuple[List[Zelle], List[Sequence[Zelle]]]:
    """Je Einwirkung N, T und M, charakteristisch, und der Beiwert, mit dem sie zählt."""
    def zeile(e: Einwirkung, gamma: float) -> Sequence[Zelle]:
        return [e.name, _zahl(e.N), _zahl(e.H), _zahl(e.M), _zahl(gamma, 2)]

    kopf: List[Zelle] = [T("Einwirkung"), Mathe(r"N_k\ [\mathrm{kN/m}]"),
                         Mathe(r"T_k\ [\mathrm{kN/m}]"), Mathe(r"M_k\ [\mathrm{kNm/m}]"),
                         Mathe(r"\gamma")]
    return kopf, [zeile(e, gamma) for e, gamma in s.posten]


# ===========================================================================
# Wand und Fussplatte
# ===========================================================================


def _beton(p: Protokoll, b: Befund) -> None:
    """Was in Wand und Fussplatte wirkt; die Schnitte schreiben die Nachweise."""
    g = b.mauer.beiwerte
    p.titel(T("Kräfte in Wand und Fussplatte"))
    p.annahme(T("Die Wand kragt aus der Fussplatte aus. Auf ihre Rückseite wirkt der Erddruck für "
                "Beton und Gebrauch, von der Oberkante der Mauer an und parallel zum Gelände, dazu "
                "das Wasser hinten und was am Kopf wirkt. Boden und Wasser vor der Wand und ihre "
                "Normalkraft helfen und zählen nicht – nach Vorgabe, nicht nachgeschlagen."))
    p.annahme(T("Die Fussplatte kragt vor und hinter der Wand aus. Von oben drücken ihr Gewicht, "
                "der Boden, die Auflast und am hinteren Ende der Erddruck lotrecht, von unten die "
                "Pressung und der Auftrieb. Gerechnet wird mit γ_G,sup = {sup:.2f} und γ_G,inf = "
                "{inf:.2f}, je mit und ohne jede veränderliche lotrechte Last mit γ_Q = {Q:.2f}. "
                "Waagrechte Kräfte in der Platte zählen nicht – nach Vorgabe, nicht "
                "nachgeschlagen.", sup=g.gamma_G_sup, inf=g.gamma_G_inf, Q=g.gamma_Q))
    p.tabelle(*erddruckherleitung.verlaufstabelle(b.beton.wanddruck),
              titel=T("Erddruck auf die Rückseite der Wand, charakteristisch, z ab der Oberkante"))
    p.tabelle(*_plattenfaelle(b),
              titel=T("Die Fälle der Fussplatte: Kräfte an der Sohle und ihre Pressung"))


def _plattenfaelle(b: Befund) -> Tuple[List[Zelle], List[Sequence[Zelle]]]:
    """Je Fall der Fussplatte N und M an der Sohle und die Pressung vorn und hinten."""
    rand = b.mauer.form.B / 2.0

    def sigma(s: Sohle, x: float) -> Zelle:
        return "–" if s.pressung is None else _zahl(s.pressung.sigma(x, 0.0) / 1e3)

    kopf: List[Zelle] = [T("Fall"), Mathe(r"N\ [\mathrm{kN/m}]"), Mathe(r"M\ [\mathrm{kNm/m}]"),
                         Mathe(r"\sigma_{vorn}\ [\mathrm{kN/m^2}]"),
                         Mathe(r"\sigma_{hinten}\ [\mathrm{kN/m^2}]")]
    return kopf, [[f.name, _zahl(f.sohle.N), _zahl(f.sohle.M), sigma(f.sohle, rand),
                   sigma(f.sohle, -rand)] for f in b.beton.faelle]


def _fugen(p: Protokoll, b: Befund) -> None:
    """Was in den Fugen der Schwergewichtsmauer wirkt; die massgebende schreiben die Nachweise."""
    g = b.mauer.beiwerte
    p.titel(T("Kräfte in der Mauer"))
    p.annahme(T("Unbewehrter Beton passt für massive Teile, die vor allem Druck tragen, ohne "
                "wesentliches Erdbeben und ohne Zwang ({stelle}). Seine Zugfestigkeit zählt "
                "nicht.", stelle=normstelle(REFERENZ_MASSIV)))
    p.annahme(T("Geschnitten wird in {n} waagrechten Fugen gleichen Abstands. Über jeder wirkt, "
                "was an der Sohle auf die ganze Mauer wirkt, mit dem Erddruck für Beton und "
                "Gebrauch; auch in die Fuge drückt das Wasser. Gerechnet wird mit γ_G,sup = "
                "{sup:.2f} und γ_G,inf = {inf:.2f}, je mit und ohne die veränderliche Normalkraft "
                "am Kopf mit γ_Q = {Q:.2f} – nach Vorgabe, nicht nachgeschlagen.", n=STELLEN,
                sup=g.gamma_G_sup, inf=g.gamma_G_inf, Q=g.gamma_Q))
    zeilen: List[Sequence[Zelle]] = []
    for fuge in b.fugen:
        # Der Fall mit der grössten Ausmitte -- ohne Druck hat keine Fuge eine.
        fall = max((f.sohle for f in fuge.faelle),
                   key=lambda s: math.inf if s.e is None else abs(s.e))
        zeilen.append([_zahl(fuge.z, 2), _zahl(fuge.d, 2), _zahl(fall.N), _zahl(fall.H),
                       "–" if fall.e is None else _zahl(fall.e, 3),
                       "–" if fuge.kern.e is None else _zahl(fuge.kern.e, 3)])
    p.tabelle([Mathe(r"z\ [\mathrm{m}]"), Mathe(r"d\ [\mathrm{m}]"),
               Mathe(r"N_{Ed}\ [\mathrm{kN/m}]"), Mathe(r"V_{Ed}\ [\mathrm{kN/m}]"),
               Mathe(r"e_{Ed}\ [\mathrm{m}]"), Mathe(r"e_{ser}\ [\mathrm{m}]")], zeilen,
              titel=T("Die Fugen, z ab der Oberkante: Dicke, Kräfte im Fall mit der grössten "
                      "Ausmitte und die Ausmitte im Gebrauch"))


def _steifigkeit(p: Protokoll, w: Zwischenwerte, e: "Eingaben", b: Befund, B: Wert) -> None:
    """Die Fussplatte gegenüber dem Boden (Kap. 11.3): danach rechnet die Setzung."""
    p.titel(T("Steifigkeit gegenüber dem Boden"), ebene=3)
    steifigkeit_schreiben(p, w.zahl("K", "K", b.K, stellen=4), e, e["h_F"], B)
    if b.K >= STARR:
        p.text(T("Die Fussplatte ist starr, K ≥ {grenze} ({stelle}): sie drückt eben auf den "
                 "Boden.", grenze=STARR, stelle=normstelle(REFERENZ_STEIFIGKEIT)))
