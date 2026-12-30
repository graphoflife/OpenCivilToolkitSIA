"""
opencivil/verbindungen/nachweise_frei.py -- die Nachweise eines freien Stahlknotens (SIA 263:2013).

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den Teilen und
Fugen (:mod:`.frei.bausteine`) und dem, was das Gleichgewicht in ihnen verlangt
(:mod:`.frei.kraftweg`):

- die Kehlnähte unter Kraft und Moment im Raum (6.3.2);
- die Schrauben auf Abscheren und Zug (Tabelle 16, (73) bis (78));
- die Lochleibung in beiden Wänden (76);
- was neben den Schrauben und Nähten ausreisst oder fliesst (6.2.4, 5.1.2);
- jeder Teil in jedem Schnitt, auch durch seine Löcher (4.3.5.4);
- gedrückte Bleche, bis sie knicken (4.5.1);
- die Wand, auf der ein Blech steht (4.6.2, 4.6.3).

Jeder sucht die Stelle, die am meisten ausgenützt ist, und schreibt nur ihre
Herleitung; die übrigen stehen in einer Tabelle.

WAS OFFEN BLEIBT:
Wo eine Kraft zwei Wege hat, wo Schrauben an einem Blech ziehen und es biegen, wo ein
Stab nur zum Teil anliegt, und wo eine Kraft quer auf eine Wand oder in einen Rand
trifft, für die es hier keine Formel gibt. Dann ist der Nachweis nicht erfüllt, sondern
offen, und sagt, warum.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Nähte und Schrauben teilen sich Kraft und Moment elastisch. Eine Kraft breitet sich in
einem Blech unter 30° aus. Die Längs- und die Schubspannung eines Schnitts zählen
zusammen, als träfen sich ihre grössten Werte an einem Punkt. Die Wand unter einem
Blech rechnet wie die Stütze eines Stahlknotens (:mod:`.nachweise_einleitung`); ein
Moment um die Kante des Blechs biegt dazu den Steg oder die Wand. Liegen zwei Bleche
flach aufeinander und zieht die Kraft, richten sie sich auf: das Moment aus ihrem
Versatz biegt sie dann nicht. Drückt sie, zählt es ganz, vergrössert wie in (51); ein
eigenes Moment zählt immer. Ein Blech knickt von der Stelle, die es hält, so weit der
Druck reicht, mit den gedrückten Blechen, die in seiner Ebene anschliessen.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import replace
from typing import Any, Callable, List, NamedTuple, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import CM3, N_PRO_MM, Groesse, fest, glatt, groesstes
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.stahlbau import klasse as querschnittsklasse
from opencivil.stahlbau.stabilitaet import REFERENZ_51
from opencivil.verbindungen.frei.bausteine import (
    GERADE, Abschnitt, Aufgesetzt, Freibausteine, Streifen, aufgesetzt, flach, streifen, stumpf,
)
from opencivil.verbindungen.frei.fugen import LUFT, Fuge, Naht, Schraubengruppe, bis_rand, normal
from opencivil.verbindungen.frei.kraftweg import Kraefte
from opencivil.verbindungen.frei.raum import GLEICH, Kraft, Vektor, betrag, kreuz, mal, minus, punkt
from opencivil.verbindungen.frei.teile import Loch, Querschnitt, Schnittgroessen, Teil, Wand
from opencivil.verbindungen.mittel import kehlnaht, krafteinleitung, schraube
from opencivil.verbindungen.mittel.blechknicken import knickspannung, knickspannung_schreiben
from opencivil.verbindungen.nachweise import (
    OHNE, REFERENZ_BLOCK, REFERENZ_FLIESSEN, REFERENZ_NETTOZUG, REFERENZ_SCHUB,
    Verbindungsnachweis, kraftstellen, vergleichsspannung,
)
from opencivil.verbindungen.nachweise_knotenblech import KNICKBEIWERT

#: Darunter wirkt nichts, N und Nm: so klein ist nur, was beim Rechnen übrig bleibt.
KLEIN = 1.0

#: Ist ein Blech breiter als dieser Teil der Wand, auf der es steht, tragen es ihre Ränder (nach Vorgabe).
FAST_SO_BREIT = 0.85


class Stelle(NamedTuple):
    """Ein Ort, wie sehr er ausgenützt ist, und wie er seine Herleitung schreibt."""

    name: str
    eta: float
    schreiben: Callable[[Protokoll, Zwischenwerte], Vergleich]


class Freinachweis(Verbindungsnachweis):
    """Ein Nachweis an einem freien Knoten: es zählt die Stelle, die am meisten ausgenützt ist."""

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        if not wirkung.wirkt:
            return OHNE
        stellen, offen = self.stellen(e, b.bausteine, wirkung)
        stellen = [s for s in stellen if s.eta > 1e-6]
        a = groesstes(stellen, lambda s: s.eta, default=None)
        if offen and (a is None or a.eta <= 1.0):
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=offen[0])
        if a is None:
            return OHNE
        if len(stellen) > 1:
            p.tabelle(kopf=[T("Ort"), Mathe(r"\eta")],
                      zeilen=[[s.name, Mathe(fest(s.eta, 2))] for s in sorted(stellen, key=lambda s: -glatt(s.eta))],
                      titel=T("Wie sehr jede Stelle ausgenützt ist"), ausrichtung="lr")
        p.titel(a.name, ebene=4)
        return Fallausgang(ausgang=a.schreiben(p, w), begruendung=T("Massgebend: {ort}.", ort=a.name))

    def stellen(self, e: Eingaben, k: Freibausteine, s: Kraefte) -> Tuple[List[Stelle], List[str]]:
        """Die Stellen dieser Kombination, und je ein Satz, was offen bleibt."""
        raise NotImplementedError


def _zwei_wege(name: str) -> str:
    return T("«{name}»: die Kraft hat hier zwei Wege. Wie sie sich teilt, sagt das Gleichgewicht allein nicht.",
             name=name)


def _fugen(k: Freibausteine, s: Kraefte, art: Any, offen: List[str]) -> List[Tuple[Any, str, Kraft]]:
    """Je Fuge einer Art, durch die etwas geht, sie, ihr Name und die Kraft -- was zwei Wege hat, ist offen."""
    heraus = []
    for f, kraft in zip(k.fugen, s.fugen):
        if isinstance(f, art):
            if kraft is None:
                offen.append(_zwei_wege(k.name(f)))
            elif betrag(kraft.F) > KLEIN or betrag(kraft.um(f.verteilung.mitte)) > KLEIN:
                heraus.append((f, k.name(f), kraft))
    return heraus


def _ohne_hebel(f: Schraubengruppe, name: str) -> str:
    """Warum diese Schrauben das Moment nicht tragen, das durch sie ginge."""
    if len(f.orte) == 1:
        return T("«{name}»: eine einzelne Schraube trägt kein Moment. Mindestens zwei setzen.", name=name)
    return T("«{name}»: die Schrauben stehen in einer einzigen Linie und tragen um sie kein Moment. Eine zweite Reihe "
             "setzen.", name=name)


def _verteilung_schreiben(p: Protokoll, f: Fuge, kraft: Kraft, M: Vektor) -> None:
    """Was in der Mitte einer Fuge wirkt, und wie es sich verteilt."""
    v = f.verteilung
    p.tabelle(kopf=[Mathe(rf"{z}\ [\mathrm{{{einheit}}}]") for z, einheit in (
        ("F_x", "kN"), ("F_y", "kN"), ("F_z", "kN"), ("M_x", "kNm"), ("M_y", "kNm"), ("M_z", "kNm"))],
              zeilen=[[*(Mathe(fest(x / 1e3, 1)) for x in kraft.F), *(Mathe(fest(x / 1e3, 2)) for x in M)]],
              titel=T("Was die Fuge überträgt, in ihrer Mitte x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
                      x=v.mitte[0] * 1e3, y=v.mitte[1] * 1e3, z=v.mitte[2] * 1e3), ausrichtung="r" * 6)
    if betrag(minus(M, kraft.um(v.mitte))) > KLEIN:
        p.text(T("Ohne das Moment aus dem Versatz der Bleche: sie werden gezogen und richten sich auf."))
    if v.punkte:
        p.ansatz(r"\vec{Q}_i = \frac{\vec{F}}{n} + \left(J^{-1} \cdot \vec{M}\right) \times \vec{r}_i \qquad "
                 r"J = \sum \left(r_i^{2} \cdot 1 - \vec{r}_i \, \vec{r}_i^{\,T}\right)",
                 titel=T("Je Schraube, elastisch: r ab der Mitte, alle Schrauben gleich steif"),
                 referenz="nach Vorgabe", name="Kraft im Raum auf Schrauben verteilt")
    else:
        p.ansatz(r"\vec{q} = \frac{\vec{F}}{\ell} + \left(J^{-1} \cdot \vec{M}\right) \times \vec{r} \qquad "
                 r"J = \int \left(r^{2} \cdot 1 - \vec{r} \, \vec{r}^{\,T}\right) ds",
                 titel=T("Je Länge, elastisch: r ab der Mitte, alle Nähte gleich steif"),
                 referenz="nach Vorgabe", name="Kraft im Raum auf Nähte verteilt")


class Freienaht(Freinachweis):
    """Die Kehlnähte, wo sie am stärksten beansprucht sind."""

    THEMA = T("Kehlnähte")
    ART = "w"
    FELD = "freienaht"

    def stellen(self, e, k, s):
        heraus, offen = [], []
        for f, name, kraft in _fugen(k, s, Naht, offen):
            staehle = [k.teile[i].stoff for i in f.teile]
            weich = kehlnaht.zu_weich(e, staehle)
            M = k.moment(f, kraft, s)
            verteilt = f.verteilung.anteile(kraft.F, M)
            if weich is not None:
                offen.append(weich.begruendung)
            elif verteilt is None:
                offen.append(T("«{name}»: die Naht liegt auf einer einzigen Linie und trägt um sie kein Moment. Eine "
                               "zweite Kante schweissen.", name=name))
            else:
                ort, q = groesstes(verteilt, lambda x: betrag(x[1]))
                f_y = kehlnaht.schwaechster(e, staehle)
                g = e.g(f"gamma_M2_{staehle[0]}").si
                R = min(kehlnaht.wurzel(f.a, e.g("f_uE").si, g), kehlnaht.schenkel(f.a, f_y.groesse.si, g))
                heraus.append(Stelle(name, betrag(q) / R, self._schreiben(e, f, kraft, M, ort, q, f_y, staehle[0])))
        return heraus, offen

    @staticmethod
    def _schreiben(e: Eingaben, f: Naht, kraft: Kraft, M: Vektor, ort: Vektor, q: Vektor, f_y: Wert, stahl: str):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            _verteilung_schreiben(p, f, kraft, M)
            l = w.laenge("l_w", r"\ell", f.verteilung.groesse)
            p.wert(l, titel=T("Länge aller Nähte dieser Fuge"))
            teile = {z: w.wert(f"q_{z}", f"q_{z}", Groesse.aus_si(x, N_PRO_MM), 1) for z, x in zip("xyz", q)}
            for x in teile.values():
                p.wert(x, titel=T("An der am stärksten beanspruchten Stelle: x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm",
                                  x=ort[0] * 1e3, y=ort[1] * 1e3, z=ort[2] * 1e3))
            q_Ed = w.wert("q_Ed", "q_{Ed}", Groesse.aus_si(betrag(q), N_PRO_MM), 1)
            p.formel(q_Ed, r"\sqrt{\left(@x\right)^{2} + \left(@y\right)^{2} + \left(@z\right)^{2}}", teile,
                     titel=T("Zusammen, unabhängig von der Richtung"), referenz=kehlnaht.REFERENZ_WURZEL,
                     name="Kraft einer Naht im Raum je Länge")
            v = Vergleich(q_Ed, kehlnaht.widerstand_schreiben(
                p, w, a=w.laenge("a", "a", f.a), f_uE=e["f_uE"], f_y=f_y, gamma_M2=e[f"gamma_M2_{stahl}"]))
            v.bedingung(p, T("Kraft gegen Widerstand der Naht"))
            return v

        return schreiben


class Freieschraube(Freinachweis):
    """Die am stärksten belastete Schraube auf Abscheren und Zug."""

    THEMA = T("Schrauben")
    ART = "Fvt"
    FELD = "freieschraube"

    def stellen(self, e, k, s):
        heraus, offen = [], []
        for f, name, kraft in _fugen(k, s, Schraubengruppe, offen):
            M = k.moment(f, kraft, s)
            verteilt = f.verteilung.anteile(kraft.F, M)
            if verteilt is None:
                offen.append(_ohne_hebel(f, name))
                continue
            zug = [max(0.0, punkt(q, f.achse)) for _, q in verteilt]
            if self._gezogen(f, kraft, k.eigenes(f, kraft, s)):
                offen.append(T("«{name}»: die Schrauben ziehen an den Blechen und biegen sie. Was die Bleche dabei "
                               "tragen und wie viel Kraft das den Schrauben zusätzlich bringt, ist nicht geprüft.",
                               name=name))
            gamma = e.g(f"gamma_M2_{k.teile[f.teile[0]].stoff}").si
            R_v, R_t = self._widerstaende(f, gamma)
            quer = [betrag(minus(q, mal(punkt(q, f.achse), f.achse))) for _, q in verteilt]
            i = groesstes(range(len(quer)), lambda i: math.hypot(quer[i] / R_v, zug[i] / R_t))
            heraus.append(Stelle(name, math.hypot(quer[i] / R_v, zug[i] / R_t),
                                 self._schreiben(e, f, kraft, M, verteilt[i], quer[i], zug[i],
                                                 k.teile[f.teile[0]].stoff)))
        return heraus, offen

    @staticmethod
    def _gezogen(f: Schraubengruppe, kraft: Kraft, M: Vektor) -> bool:
        """Ob etwas die Bleche auseinander zieht: ``M`` ist das Moment ohne das aus ihrem Versatz."""
        u = f.verteilung.achse
        # Um eine einzelne Reihe trägt keine Schraube etwas: das nehmen die Bleche (Freibausteine.moment).
        verteilt = f.verteilung.anteile(kraft.F, M if u is None else minus(M, mal(punkt(M, u), u)))
        return any(punkt(q, f.achse) > KLEIN for _, q in verteilt or ())

    @staticmethod
    def _laenge(f: Schraubengruppe) -> float:
        """Wie lang das Bild ist, für die Abminderung eines langen Anschlusses."""
        return max(betrag(minus(a, b)) for a in f.orte for b in f.orte)

    def _widerstaende(self, f: Schraubengruppe, gamma: float) -> Tuple[float, float]:
        x = f.schraube
        return (x.faktor * x.flaeche * x.klasse.f_ub * 1e6 / gamma * schraube.beta_lang(self._laenge(f), x.d),
                schraube.zug(x, gamma))

    def _schreiben(self, e: Eingaben, f: Schraubengruppe, kraft: Kraft, M: Vektor, stelle: Tuple[Vektor, Vektor],
                   quer: float, zug: float, stahl: str):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            _verteilung_schreiben(p, f, kraft, M)
            (x, y, z), gamma = stelle[0], e[f"gamma_M2_{stahl}"]
            F_v = w.kraft("F_v_Ed", "F_{v,Ed}", quer, stellen=2)
            p.wert(F_v, titel=T("Quer zur Achse der am stärksten belasteten Schraube: x = {x:.0f}, y = {y:.0f}, "
                                "z = {z:.0f} mm", x=x * 1e3, y=y * 1e3, z=z * 1e3))
            R_v = schraube.abscheren_schreiben(p, w, f.schraube, gamma, self._laenge(f))
            if zug <= KLEIN:
                v = Vergleich(F_v, R_v)
                v.bedingung(p, T("Abscheren gegen Scherwiderstand"))
                return v
            F_t = w.kraft("F_t_Ed", "F_{t,Ed}", zug, stellen=2)
            p.wert(F_t, titel=T("In ihrer Achse"))
            R_t = schraube.zug_schreiben(p, w, f.schraube, gamma)
            eta = w.zahl("eta", r"\eta", math.hypot(quer / R_v.groesse.si, zug / R_t.groesse.si))
            p.formel(eta, r"\sqrt{\left(\frac{@v}{@V}\right)^{2} + \left(\frac{@t}{@T}\right)^{2}}",
                     {"v": F_v, "V": R_v, "t": F_t, "T": R_t}, titel=T("Abscheren und Zug zusammen"),
                     referenz=schraube.REFERENZ_ZUG_UND_SCHUB, name="Abscheren und Zug einer Schraube")
            v = Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))
            v.bedingung(p, T("Abscheren und Zug zusammen"))
            return v

        return schreiben


class Freierlochrand(Freinachweis):
    """Lochleibung in beiden Wänden, je in den zwei Richtungen des Schraubenbilds."""

    THEMA = T("Lochleibung")
    ART = "Fb"
    FELD = "freierlochrand"

    def stellen(self, e, k, s):
        heraus: List[Stelle] = []
        offen: List[str] = []
        for f, name, kraft in _fugen(k, s, Schraubengruppe, offen):
            M = k.moment(f, kraft, s)
            verteilt = f.verteilung.anteile(kraft.F, M)
            if verteilt is None:
                offen.append(_ohne_hebel(f, name))
            for welches, i in enumerate(f.teile if verteilt else ()):
                teil, wand = k.teile[i], f.waende[welches]
                f_u, g = e.g(f"f_u_{teil.stoff}").si, e.g(f"gamma_M2_{teil.stoff}").si
                ort = T("{wo}: {grund}", wo=name, grund=teil.name)
                beste: Optional[Stelle] = None
                for o, q in verteilt:
                    # Die Schraube drückt das zweite Teil mit, das erste gegen die Kraft.
                    F = [punkt(q, r) * (1.0 if welches else -1.0) for r in f.raster]
                    rand = [bis_rand(teil, wand, o, mal(math.copysign(1.0, x), r)) for x, r in zip(F, f.raster)]
                    R = [schraube.lochleibung(e=rand[j], p=f.abstand(j), d=f.schraube.d, d_0=f.schraube.d_0, t=wand.t,
                                              f_u=f_u, gamma_M2=g) for j in (0, 1)]
                    eta = math.hypot(F[0] / R[0], F[1] / R[1])
                    if beste is None or eta > beste.eta:
                        beste = Stelle(ort, eta, self._schreiben(e, f, teil, wand, o, F, rand))
                heraus += [beste] if beste else []
        return heraus, offen

    @staticmethod
    def _schreiben(e: Eingaben, f: Schraubengruppe, teil: Teil, wand: Wand, o: Vektor, F: Sequence[float],
                   rand: Sequence[float]):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            t, paare = w.laenge("t", "t", wand.t), []
            richtungen = (T("In der Längsrichtung des Schraubenbilds"), T("Quer dazu"))
            for j, (x, titel) in enumerate(zip(F, richtungen)):
                if abs(x) > KLEIN:
                    F_j = w.kraft(f"F_{j + 1}", f"F_{{{j + 1},Ed}}", abs(x), stellen=2)
                    p.wert(F_j, titel=T("Was die Schraube bei x = {x:.0f}, y = {y:.0f}, z = {z:.0f} mm auf den Rand "
                                        "des Lochs drückt", x=o[0] * 1e3, y=o[1] * 1e3, z=o[2] * 1e3))
                    paare.append((F_j, schraube.lochleibung_schreiben(
                        p, w, index=str(j + 1), s=f.schraube, t=t, f_u=e[f"f_u_{teil.stoff}"],
                        gamma_M2=e[f"gamma_M2_{teil.stoff}"], e=rand[j], abstand=f.abstand(j), titel=titel)))
            if len(paare) == 1:
                v = Vergleich(*paare[0])
            else:
                eta = w.zahl("eta", r"\eta", math.hypot(*(a.groesse.si / b.groesse.si for a, b in paare)))
                p.formel(eta, r"\sqrt{\left(\frac{@a}{@A}\right)^{2} + \left(\frac{@b}{@B}\right)^{2}}",
                         dict(zip("aAbB", (x for paar in paare for x in paar))),
                         titel=T("Beide Richtungen zusammen, quadratisch"), referenz="nach Vorgabe",
                         name="Lochleibung in zwei Richtungen zusammen")
                v = Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))
            v.bedingung(p, T("Lochleibung gegen ihren Widerstand"))
            return v

        return schreiben


class _Riss(NamedTuple):
    """Eine Kraft in der Ebene einer Wand und der kleinere der zwei Widerstände: der Block, oder der Streifen."""

    F: float
    streifen: Streifen
    block: Optional[float]
    netto: Optional[float]
    """Der Streifen ohne seine Löcher, wo ihn etwas zieht."""

    voll: float
    daneben: Optional[float] = None
    """Reisst der Block bis zu einem Rand neben ihm und nicht auf beiden Seiten ab, wie weit der weg ist."""

    @property
    def R(self) -> float:
        return min(x for x in (self.block, self.netto, self.voll) if x is not None)


class Freierriss(Freinachweis):
    """Was neben den Schrauben ausreisst, und der Streifen, auf den sich die Kraft ausbreitet."""

    THEMA = T("Riss und Fliessen neben den Fugen")
    ART = "R"
    FELD = "freierriss"

    def stellen(self, e, k, s):
        heraus, offen = [], []
        for f, name, kraft in _fugen(k, s, (Schraubengruppe, Naht), offen):
            for welches, wand in flach(k.teile, f):
                teil = k.teile[f.teile[welches]]
                risse = []
                for j, r in enumerate(f.raster):
                    F = punkt(kraft.F, r) * (1.0 if welches else -1.0)
                    if abs(F) > KLEIN:
                        risse.append(self._riss(e, f, welches, teil, wand, abs(F), mal(math.copysign(1.0, F), r),
                                                f.raster[1 - j], kraft))
                if risse:
                    heraus.append(Stelle(T("{wo}: {grund}", wo=name, grund=teil.name),
                                         sum(r.F / r.R for r in risse), self._schreiben(e, f, teil, wand, risse)))
        return heraus, offen

    @staticmethod
    def _riss(e: Eingaben, f: Fuge, welches: int, teil: Teil, wand: Wand, F: float, r: Vektor, neben: Vektor,
              kraft: Kraft) -> _Riss:
        x = streifen(f, welches, teil, wand, r, neben)
        f_u, f_y, f_yd, g = (e.g(f"{z}_{teil.stoff}").si for z in ("f_u", "f_y", "f_yd", "gamma_M2"))
        if not isinstance(f, Schraubengruppe):
            return _Riss(F, x, None, None, x.b * wand.t * f_yd)
        d_0 = f.schraube.d_0
        zug = max(0.0, x.w - (x.n - 1) * d_0) * wand.t
        schub = f_y / math.sqrt(3.0) * (x.l + x.e) * wand.t
        block, daneben = (0.9 * f_u * zug + 2.0 * schub) / g, None
        weg = min(bis_rand(teil, wand, o, mal(v, neben)) for o in f.orte for v in (1.0, -1.0))
        einseitig = (0.9 * f_u * max(0.0, x.w + weg - (x.n - 0.5) * d_0) * wand.t + schub) / g
        if einseitig < block:
            block, daneben = einseitig, weg
        return _Riss(F, x, block, 0.9 * f_u * max(0.0, x.b - x.n * d_0) * wand.t / g, x.b * wand.t * f_yd, daneben)

    @staticmethod
    def _schreiben(e: Eingaben, f: Fuge, teil: Teil, wand: Wand, risse: Sequence[_Riss]):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            t, paare = w.laenge("t", "t", wand.t), []
            f_u, f_y, f_yd, g = (e[f"{z}_{teil.stoff}"] for z in ("f_u", "f_y", "f_yd", "gamma_M2"))
            for j, r in enumerate(risse, start=1):
                F, x = w.kraft(f"F_{j}", f"F_{{{j},Ed}}", r.F, stellen=kraftstellen(r.F)), r.streifen
                p.wert(F, titel=T("Was die Fuge in dieser Richtung auf die Wand gibt"))
                R = w.kraft(f"R_{j}", f"R_{{{j},Rd}}", r.R)
                breite, lang = w.laenge(f"w_{j}", f"w_{j}", x.w), w.laenge(f"l_{j}", rf"\ell_{j}", x.l)
                if r.block is not None and r.R == r.block:
                    d_0 = w.laenge("d_0", "d_0", f.schraube.d_0, stellen=0)
                    n = w.zahl(f"n_{j}", f"n_{j}", x.n, stellen=0)
                    werte = {"u": f_u, "w": breite, "n": n, "d": d_0, "t": t, "y": f_y, "l": lang,
                             "e": w.laenge(f"e_{j}", f"e_{j}", x.e), "g": g}
                    if r.daneben is None:
                        p.formel(R, r"\frac{0.9 \cdot @u \cdot \left(@w - \left(@n - 1\right) \cdot @d\right) \cdot @t"
                                    r" + \frac{@y}{\sqrt{3}} \cdot 2 \cdot \left(@l + @e\right) \cdot @t}{@g}", werte,
                                 titel=T("Der Block, der gegen den Rand hin ausreisst: gezogen zwischen den {n} "
                                         "{n:Schraube|Schrauben} einer Reihe, geschert auf beiden Seiten", n=x.n),
                                 referenz=REFERENZ_BLOCK, name="Ausreissen eines Blocks am freien Knoten")
                    else:
                        p.formel(R, r"\frac{0.9 \cdot @u \cdot \left(@w + @s - \left(@n - 0.5\right) \cdot @d\right) "
                                    r"\cdot @t + \frac{@y}{\sqrt{3}} \cdot \left(@l + @e\right) \cdot @t}{@g}",
                                 {**werte, "s": w.laenge(f"s_{j}", f"s_{j}", r.daneben)},
                                 titel=T("Der Block, der bis zum Rand neben den Schrauben abreisst und nur auf einer "
                                         "Seite geschert ist"), referenz=REFERENZ_BLOCK,
                                 name="Ausreissen eines Blocks bis zum Rand am freien Knoten")
                else:
                    b = w.laenge(f"b_{j}", f"b_{{eff,{j}}}", x.b)
                    p.wert(b, titel=T("Streifen um die Schrauben: neben den äussersten je 1.5 · d_0, höchstens bis zum "
                                   "Rand")
                           if x.kurz else
                           T("Streifen, auf den sich die Kraft unter 30° ausbreitet: {w:.0f} mm breit am Anfang, "
                             "über {l:.0f} mm, höchstens so breit wie die Wand", w=x.w * 1e3, l=x.l * 1e3),
                           referenz="nach Vorgabe")
                    if r.netto is not None and r.R == r.netto:
                        p.formel(R, r"\frac{0.9 \cdot @u \cdot \left(@b - @n \cdot @d\right) \cdot @t}{@g}",
                                 {"u": f_u, "b": b, "n": w.zahl(f"n_{j}", f"n_{j}", x.n, stellen=0),
                                  "d": w.laenge("d_0", "d_0", f.schraube.d_0, stellen=0), "t": t, "g": g},
                                 titel=T("Der Streifen ohne seine Löcher"), referenz=REFERENZ_NETTOZUG,
                                 name="Zug in einem Streifen mit Löchern")
                    else:
                        p.formel(R, r"@b \cdot @t \cdot @f", {"b": b, "t": t, "f": f_yd},
                                 titel=T("Der volle Streifen"), referenz=REFERENZ_FLIESSEN,
                                 name="Kraft in einem Streifen")
                paare.append((F, R))
            if len(paare) == 1:
                v = Vergleich(*paare[0])
            else:
                eta = w.zahl("eta", r"\eta", sum(a.groesse.si / b.groesse.si for a, b in paare))
                p.formel(eta, r"\frac{@a}{@A} + \frac{@b}{@B}", dict(zip("aAbB", (x for paar in paare for x in paar))),
                         titel=T("Beide zusammen, linear"), referenz="nach Vorgabe",
                         name="Riss in zwei Richtungen zusammen")
                v = Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))
            v.bedingung(p, T("Kraft gegen Widerstand der Wand"))
            return v

        return schreiben


class Freierteil(Freinachweis):
    """Jeder Teil in jedem Schnitt, elastisch -- durch die Löcher ohne sie."""

    THEMA = T("Schnitte der Teile")
    ART = "sig"
    FELD = "freierteil"

    def stellen(self, e, k, s):
        heraus, offen = [], []
        for f, kraft in zip(k.fugen, s.fugen):
            if isinstance(f, Naht) and kraft is not None and betrag(kraft.F) + betrag(kraft.M) > KLEIN:
                if not f.ganz and k.teile[f.teile[0]].profil is not None:
                    offen.append(T("«{teil}» liegt an «{an}» nur zum Teil an. Wie viel sein Querschnitt dort noch "
                                   "trägt, ist nicht geprüft.", teil=k.teile[f.teile[0]].name,
                                   an=k.teile[f.teile[1]].name))
                heraus += self._an_der_naht(e, k, f, kraft, k.moment(f, kraft, s))
        for a in k.abschnitte(s):
            teil, wirkt = a.gelesen, a.wirkt
            if wirkt is None:
                offen.append(_zwei_wege(teil.name))
                continue
            if all(abs(x) <= KLEIN for g in wirkt for x in g):
                continue
            f_yd, f_y = e.g(f"f_yd_{teil.stoff}").si, e.g(f"f_y_{teil.stoff}").si
            if teil.profil is not None:
                eps = querschnittsklasse.epsilon(f_y / 1e6)
                if any(teil.klasse(self.baustoff(teil), g, f_yd, eps) == 4 for g in wirkt):
                    offen.append(T("«{teil}» ist hier Klasse 4: sein Blech beult, bevor es fliesst. Das rechnet die "
                                   "App «Querschnittsanalyse», dieser Nachweis nicht.", teil=teil.name))
                    continue
            # Am Rand selbst zählt nur, was dort anliegt (_an_der_naht).
            for x, loecher in [*((x, []) for x in (a.von, a.bis) if not a.quer or GLEICH < x < teil.l - GLEICH),
                               *k.lochreihen(a).items()]:
                name = T("{teil}, {x:.0f} mm über dem unteren Rand", teil=teil.name, x=x * 1e3) if a.quer else (
                    T("{teil}, {x:.0f} mm vom Anfang", teil=teil.name, x=x * 1e3))
                heraus.append(self._stelle(e, teil, T("{ort}, ohne die Löcher", ort=name) if loecher else name,
                                           self._bei(a, x), loecher))
        return heraus, offen

    def _an_der_naht(self, e: Eingaben, k: Freibausteine, f: Naht, kraft: Kraft, M: Vektor) -> List[Stelle]:
        """Bleche an einer Naht längs einer ihrer Kanten, wo sie nicht mit ihrer ganzen Breite anliegen."""
        heraus: List[Stelle] = []
        s = f.anlagen[0].strecke
        kante = mal(1.0 / s.laenge, minus(s.bis, s.von))
        if flach(k.teile, f) or any(betrag(kreuz(kante, minus(x.strecke.bis, x.strecke.von))) > GLEICH
                                    for x in f.anlagen):
            return heraus
        l = min(x.strecke.laenge for x in f.anlagen)
        for welches, i in enumerate(f.teile):
            teil = k.teile[i]
            if teil.profil is not None or (welches and not stumpf(k.teile, f)):
                continue
            am_ende = abs(punkt(kante, teil.achsen.e[2])) > GERADE
            blech = teil if am_ende else teil.quer()
            if am_ende and l > teil.b - 3.0 * LUFT:
                continue  # Das ist sein Schnitt am Ende.
            (N, V_y, V_z), (M_x, M_y, M_z) = blech.achsen.zerlegt(kraft.F), blech.achsen.zerlegt(M)
            heraus.append(self._stelle(e, replace(blech, b=min(l, blech.b)),
                                       T("{teil}, so breit wie die Naht an «{an}»", teil=teil.name,
                                         an=k.teile[f.teile[1 - welches]].name),
                                       Schnittgroessen(N, V_y, V_z, M_x, M_y, M_z), ()))
        return heraus

    def baustoff(self, teil: Teil) -> Any:
        return self.bauteil.stoffe[teil.stoff]

    @staticmethod
    def _bei(a: Abschnitt, x: float) -> Schnittgroessen:
        """Zwischen den Enden eines Abschnitts ändern sich die Momente gerade."""
        weit = a.bis - a.von
        anteil = (x - a.von) / weit if weit > GLEICH else 0.0
        return Schnittgroessen(*(p + anteil * (q - p) for p, q in zip(*(a.wirkt or ()))))

    def _stelle(self, e: Eingaben, teil: Teil, name: str, g: Schnittgroessen, loecher: Sequence[Loch]) -> Stelle:
        f_y, tau_y, E = (e.g(f"{z}_{teil.stoff}").si for z in ("f_y", "tau_y", "E_a"))
        q = teil.querschnitt(self.baustoff(teil), f_y, tau_y, E, loecher)
        g = q.um_die_achse(g)
        sigma, tau = q.spannungen(g)
        f_yd, netto = e.g(f"f_yd_{teil.stoff}").si, 0.9 * e.g(f"f_u_{teil.stoff}").si / e.g(f"gamma_M2_{teil.stoff}").si
        grenze = min(f_yd, netto) if loecher else f_yd
        return Stelle(name, math.sqrt(sigma ** 2 + 3.0 * tau ** 2) / grenze,
                      self._schreiben(e, teil, g, q, sigma, tau, netto if grenze < f_yd else None))

    @staticmethod
    def _schreiben(e: Eingaben, teil: Teil, g: Schnittgroessen, q: Querschnitt, sigma: float, tau: float,
                   netto: Optional[float]):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            kraefte = {"N": w.kraft("N_Ed", "N_{Ed}", abs(g.N)), "V_y": w.kraft("V_y_Ed", "V_{y,Ed}", abs(g.V_y)),
                       "V_z": w.kraft("V_z_Ed", "V_{z,Ed}", abs(g.V_z)),
                       "M_x": w.moment("T_Ed", "T_{Ed}", abs(g.M_x), stellen=3),
                       "M_y": w.moment("M_y_Ed", "M_{y,Ed}", abs(g.M_y), stellen=3),
                       "M_z": w.moment("M_z_Ed", "M_{z,Ed}", abs(g.M_z), stellen=3)}
            titel = {"N": T("Normalkraft"), "V_y": T("Querkraft quer zum Steg oder Blech"),
                     "V_z": T("Querkraft längs des Stegs oder Blechs"), "M_x": T("Moment, das den Teil verdreht"),
                     "M_y": T("Moment, das den Steg oder das Blech in seiner Ebene biegt"),
                     "M_z": T("Moment, das ihn quer dazu biegt")}
            dagegen = {"N": T("Querschnittsfläche"), "V_y": T("Schubfläche quer zum Steg oder Blech"),
                       "V_z": T("Schubfläche des Stegs oder Blechs"),
                       "M_x": T("Widerstand gegen Verdrehen: Moment durch Schubspannung"),
                       "M_y": T("Elastisches Widerstandsmoment, in der Ebene des Stegs oder Blechs"),
                       "M_z": T("Elastisches Widerstandsmoment, quer dazu")}
            da = [z for z in kraefte if abs(getattr(g, z)) > KLEIN]
            rueckt = math.hypot(q.s_y, q.s_z)
            if rueckt > 1e-4:
                p.text(T("Die Löcher liegen neben der Mitte: die Schwerachse rückt um {x:.1f} mm, und die Momente "
                         "gelten um sie.", x=rueckt * 1e3))
            for z in da:
                p.wert(kraefte[z], titel=titel[z])
            weg = {"N": w.flaeche("A", "A", q.A), "V_y": w.flaeche("A_vy", "A_{v,y}", q.A_vy),
                   "V_z": w.flaeche("A_vz", "A_{v,z}", q.A_vz),
                   **{z: w.wert(name, symbol, Groesse.aus_si(x, CM3), 2) for z, name, symbol, x in (
                       ("M_x", "W_T", "W_T", q.W_T), ("M_y", "W_y", "W_{el,y}", q.W_y),
                       ("M_z", "W_z", "W_{el,z}", q.W_z))}}
            for z in da:
                p.wert(weg[z], titel=dagegen[z])
            laengs = [z for z in ("N", "M_y", "M_z") if z in da]
            s = w.spannung("sigma", r"\sigma", sigma, stellen=1)
            p.formel(s, " + ".join(rf"\frac{{@{a}}}{{@{b}}}" for a, b in (_buchstaben(z) for z in laengs)) or "0",
                     _werte(laengs, kraefte, weg), titel=T("Längsspannung, alles zusammen"),
                     name="Längsspannung eines Teils am freien Knoten")
            schub = [z for z in ("V_y", "V_z") if z in da]
            wurzel = " + ".join(rf"\left(\frac{{@{a}}}{{@{b}}}\right)^{{2}}" for a, b in map(_buchstaben, schub))
            glieder = ([rf"\sqrt{{{wurzel}}}"] if schub else []) + (
                [r"\frac{@d}{@D}"] if "M_x" in da else [])
            t = w.spannung("tau", r"\tau", tau, stellen=1)
            p.formel(t, " + ".join(glieder) or "0", _werte([*schub, *(["M_x"] if "M_x" in da else [])], kraefte, weg),
                     titel=T("Schubspannung, alles zusammen"), name="Schubspannung eines Teils am freien Knoten")
            grenze = e[f"f_yd_{teil.stoff}"]
            if netto is not None:
                grenze = w.spannung("f_net", r"f_{net}", netto, stellen=1)
                p.formel(grenze, r"\frac{0.9 \cdot @f}{@g}",
                         {"f": e[f"f_u_{teil.stoff}"], "g": e[f"gamma_M2_{teil.stoff}"]},
                         titel=T("Am Loch gilt der kleinere Wert"), referenz=REFERENZ_NETTOZUG,
                         name="Spannung im Nettoquerschnitt")
            return vergleichsspannung(p, w, s, t, grenze)

        return schreiben


def _buchstaben(z: str) -> Tuple[str, str]:
    """Unter welchen Namen eine Schnittgrösse und ihr Querschnittswert in einer Formel stehen."""
    return {"N": ("n", "N"), "M_y": ("y", "Y"), "M_z": ("z", "Z"), "V_y": ("a", "A"), "V_z": ("b", "B"),
            "M_x": ("d", "D")}[z]


def _werte(namen: Sequence[str], kraefte: Any, weg: Any) -> Any:
    return {k: x for z in namen for k, x in zip(_buchstaben(z), (kraefte[z], weg[z]))}


class Freiesknicken(Freinachweis):
    """Jedes gedrückte Stück eines Blechs, und der Streifen, auf den sich ein Druck ausbreitet."""

    THEMA = T("Knicken der Bleche")
    ART = "Kn"
    FELD = "freiesknicken"

    def stellen(self, e, k, s):
        heraus: List[Stelle] = []
        offen: List[str] = []
        abschnitte = k.abschnitte(s)
        for i, teil in enumerate(k.teile):
            if teil.profil is not None:
                continue
            if any(a.teil == i and a.wirkt is None for a in abschnitte):
                offen.append(_zwei_wege(teil.name))
                continue
            dazu = k.kette(i, abschnitte, s)
            for aussen, weit in k.gedrueckt(i, abschnitte):
                hinten, blech = aussen.von >= aussen.halt - GLEICH, aussen.gelesen
                seite = [a for a in abschnitte if a.teil == i and a.quer is aussen.quer
                         and ((a.von >= a.halt - GLEICH) if hinten else (a.bis <= a.halt + GLEICH))]
                wirkt = [g for a in seite for g in a.wirkt or ()]
                A, W = blech.b * blech.t, blech.t * blech.b ** 2 / 6.0
                g = groesstes(wirkt, lambda g: abs(g.M_y) / W - g.N / A)
                M_z = max(abs(g.M_z) for g in wirkt)
                von, bis = sorted((aussen.halt, aussen.halt + (weit if hinten else -weit)))
                name = T("{teil}, zwischen {von:.0f} und {bis:.0f} mm über dem unteren Rand", teil=teil.name,
                         von=von * 1e3, bis=bis * 1e3) if aussen.quer else (
                    T("{teil}, zwischen {von:.0f} und {bis:.0f} mm", teil=teil.name, von=von * 1e3, bis=bis * 1e3))
                sigma = abs(g.M_y) / W - g.N / A
                heraus.append(self._stelle(e, teil, name, sigma, weit + dazu, blech.b, M_z,
                                           self._voll(blech, g, sigma)))
                heraus += self._streifen(e, k, s, seite, 1.0 if hinten else -1.0, dazu, M_z)
        return heraus, offen

    @staticmethod
    def _voll(teil: Teil, g: Schnittgroessen, sigma: float):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Wert:
            b, t = w.laenge("b", "b", teil.b), w.laenge("t", "t", teil.t)
            x = w.spannung("sigma_K", r"\sigma_{K,Ed}", sigma, stellen=1)
            p.formel(x, r"\frac{6 \cdot @M}{@t \cdot \left(@b\right)^{2}} - \frac{@N}{@b \cdot @t}",
                     {"M": w.moment("M_y_Ed", "M_{y,Ed}", abs(g.M_y), stellen=3), "N": w.kraft("N_Ed", "N_{Ed}", g.N),
                      "b": b, "t": t},
                     titel=T("Der grösste Druck an seinem Rand, als stünde das ganze Blech unter ihm"),
                     referenz="nach Vorgabe", name="Druckspannung in einem Blech am freien Knoten")
            return x

        return schreiben

    def _streifen(self, e: Eingaben, k: Freibausteine, s: Kraefte, seite: Sequence[Abschnitt], hinaus: float,
                  dazu: float, M_z: float) -> List[Stelle]:
        """
        Der Druck gleich neben einer Fuge, durch die er in das Blech kommt oder es verlässt: ``seite`` sind die
        Abschnitte auf einer Seite des Halts, ``hinaus`` sagt, in welcher Richtung ihrer Achse sie von ihm weg gehen.
        """
        heraus, blech, halt = [], seite[0].gelesen, seite[0].halt
        teil = k.teile[seite[0].teil]
        for f, kraft in zip(k.fugen, s.fugen):
            for welches, wand in flach(k.teile, f) if kraft is not None else ():
                if f.teile[welches] != seite[0].teil:
                    continue
                x_f = blech.achsen.lokal(f.verteilung.mitte)[0]
                am_halt = abs(x_f - halt) < GLEICH
                weit = max((x for _, x in k.gedrueckt(seite[0].teil, seite)), default=0.0) if am_halt else (
                    (x_f - halt) * hinaus)
                # Daneben, auf dem Weg zum Halt, muss es gedrückt sein -- vor dem Halt selbst der erste Abschnitt.
                nach_aussen = sorted(seite, key=lambda a: abs((a.von + a.bis) / 2.0 - halt))
                davor = nach_aussen[:1] if am_halt else [
                    a for a in nach_aussen if abs((a.von + a.bis) / 2.0 - halt) < abs(x_f - halt)][-1:]
                if weit <= GLEICH or not any(g.N < -KLEIN for a in davor for g in a.wirkt or ()):
                    continue
                for j, r in enumerate(f.raster):
                    F = punkt(kraft.F, r) * (1.0 if welches else -1.0)
                    if abs(F) <= KLEIN:
                        continue
                    richtung = mal(math.copysign(1.0, F), r)
                    neigung = punkt(richtung, blech.achsen.e[0]) * hinaus * (1.0 if am_halt else -1.0)
                    if neigung <= 0.1:
                        continue  # Sie zieht an diesem Stück, oder läuft quer dazu.
                    x = streifen(f, welches, teil, wand, mal(-1.0, richtung), f.raster[1 - j])
                    frei = weit / max(neigung, 0.5) + dazu
                    heraus.append(self._stelle(
                        e, teil, T("{fuge}: der Streifen in «{teil}»", fuge=k.name(f), teil=teil.name),
                        abs(F) / (x.b * wand.t), frei, x.b, M_z, self._im_streifen(abs(F), x, wand.t)))
        return heraus

    @staticmethod
    def _im_streifen(F: float, s: Streifen, t: float):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Wert:
            breite = w.laenge("b_eff", "b_{eff}", s.b)
            p.wert(breite, titel=T("Streifen um die Schrauben: neben den äussersten je 1.5 · d_0, höchstens bis zum "
                                   "Rand")
                   if s.kurz else T("Streifen, auf den sich die Kraft unter 30° ausbreitet"), referenz="nach Vorgabe")
            x = w.spannung("sigma_K", r"\sigma_{K,Ed}", F / (s.b * t), stellen=1)
            p.formel(x, r"\frac{@F}{@b \cdot @t}", {"F": w.kraft("F_Ed", "F_{Ed}", F), "b": breite,
                                                    "t": w.laenge("t", "t", t)},
                     titel=T("Druckspannung im Streifen"), name="Druckspannung im Streifen eines Blechs")
            return x

        return schreiben

    @staticmethod
    def _stelle(e: Eingaben, teil: Teil, name: str, sigma: float, frei: float, b: float, M_z: float,
                einwirkung: Callable[[Protokoll, Zwischenwerte], Wert]) -> Stelle:
        """``b`` ist die Breite, die knickt, ``M_z``, was sie quer biegt."""
        L_K = KNICKBEIWERT * frei
        f_y, E, f_yd = (e[f"{z}_{teil.stoff}"] for z in ("f_y", "E_a", "f_yd"))
        R = knickspannung(L_K=L_K, t=teil.t, f_y=f_y.groesse.si, E=E.groesse.si, f_yd=f_yd.groesse.si)
        cr = math.pi ** 2 * E.groesse.si * teil.t ** 2 / (12.0 * L_K ** 2)
        biegt = M_z > KLEIN and sigma < R
        W = b * teil.t ** 2 / 6.0
        eta = sigma / R + (M_z / (W * f_yd.groesse.si * (1.0 - sigma / cr)) if biegt else 0.0)

        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            x = einwirkung(p, w)
            l, L = w.laenge("l_frei", r"\ell_{frei}", frei), w.laenge("L_K", "L_K", L_K)
            p.wert(l, titel=T("Von der Stelle, die es hält, so weit der Druck reicht, mit den gedrückten Blechen, die "
                              "in seiner Ebene anschliessen"))
            p.formel(L, r"1.2 \cdot @l", {"l": l}, titel=T("Knicklänge: das eine Ende kann quer ausweichen"),
                     referenz="nach Vorgabe", name="Knicklänge eines Blechs am freien Knoten")
            t = w.laenge("t", "t", teil.t)
            v = Vergleich(x, knickspannung_schreiben(p, w, L_K=L, t=t, f_y=f_y, E=E, f_yd=f_yd, kurz="K"))
            if not biegt:
                v.bedingung(p, T("Druckspannung gegen Knickspannung"))
                return v
            s_cr = w.spannung("sigma_cr", r"\sigma_{cr}", cr, stellen=1)
            p.formel(s_cr, r"\frac{\pi^{2} \cdot @E \cdot \left(@t\right)^{2}}{12 \cdot \left(@L\right)^{2}}",
                     {"E": E, "t": t, "L": L}, titel=T("Kritische Spannung"), name="Kritische Spannung eines Blechs")
            s_b = w.spannung("sigma_z", r"\sigma_{z}", M_z / W, stellen=1)
            p.formel(s_b, r"\frac{6 \cdot @M}{@b \cdot \left(@t\right)^{2}}",
                     {"M": w.moment("M_z_Ed", "M_{z,Ed}", M_z, stellen=3), "b": w.laenge("b_K", "b_K", b), "t": t},
                     titel=T("Die Kraft greift neben der Ebene des Blechs an und biegt es quer"),
                     name="Biegespannung quer zu einem Blech")
            n = w.zahl("eta", r"\eta", eta)
            p.formel(n, r"\frac{@s}{@R} + \frac{1}{1 - \frac{@s}{@c}} \cdot \frac{@z}{@f}",
                     {"s": x, "R": v.widerstand, "c": s_cr, "z": s_b, "f": f_yd},
                     titel=T("Druck und Biegung zusammen, mit ω = 1"), referenz=REFERENZ_51,
                     name="Druck und Biegung quer in einem Blech")
            v = Vergleich(n, w.zahl("eins", "1", 1.0, stellen=0))
            v.bedingung(p, T("Druck und Biegung zusammen"))
            return v

        return Stelle(name, eta, schreiben)


class Freieeinleitung(Freinachweis):
    """Die Wand, auf der ein Blech mit seiner Kante steht: der Steg hinter dem Flansch, oder die Wand selbst."""

    THEMA = T("Wand hinter einem Blech")
    ART = "F"
    FELD = "freieeinleitung"

    def stellen(self, e, k, s):
        heraus, offen = [], []
        for f, name, kraft in _fugen(k, s, (Naht, Schraubengruppe), offen):
            teil, n = k.teile[f.teile[1]], normal(k.teile, f)
            if flach(k.teile, f):
                M = k.eigenes(f, kraft, s)
                if abs(punkt(kraft.F, n)) > KLEIN or betrag(minus(M, mal(punkt(M, n), n))) > KLEIN:
                    offen.append(self._offen(name, teil))
                continue
            a = aufgesetzt(k.teile, f)
            M = kraft.um(f.verteilung.mitte)
            N, V = punkt(kraft.F, n), betrag(minus(kraft.F, mal(punkt(kraft.F, n), n)))
            if a is None:
                x = f.anlagen[0]
                if x.seite == x.wand.quer:
                    if abs(N) > KLEIN or betrag(M) > KLEIN:
                        offen.append(self._offen(name, teil))
                elif not stumpf(k.teile, f) and (abs(N) > KLEIN or betrag(M) > KLEIN or abs(
                        punkt(kraft.F, teil.achsen.e[x.wand.quer])) > KLEIN):
                    offen.append(T("«{name}»: eine Kraft geht in den Rand von «{teil}». Wie sie sich von dort "
                                   "verteilt, ist nicht geprüft.", name=name, teil=teil.name))
                continue
            M_l, M_s = abs(punkt(M, kreuz(n, a.s))), abs(punkt(k.moment(f, kraft, s), a.s))
            g = _Druck(N, V, M_l, M_s)
            if teil.offen and not a.wand.steg and a.laengs and abs(a.neben) <= teil.mass("t_w") / 2.0:
                heraus += self._am_flansch(e, k, s, f, name, teil, a, g)
            elif teil.profil is not None and a.laengs and (a.wand.steg or not teil.offen):
                if a.t > FAST_SO_BREIT * a.wand.breite and (abs(N) > KLEIN or M_l > KLEIN or M_s > KLEIN):
                    offen.append(T("«{name}»: das Blech ist fast so breit wie die Wand, auf der es steht. Was dann "
                                   "ihre Ränder tragen, ist nicht geprüft.", name=name))
                    continue
                heraus += self._an_der_wand(e, k, s, f, name, teil, a, g)
            elif abs(N) > KLEIN or M_l > KLEIN or M_s > KLEIN:
                if teil.profil is None and not a.laengs and a.l >= 0.9 * teil.b:
                    continue  # Quer über das ganze Blech: seine Schnitte tragen es als Balken.
                offen.append(self._offen(name, teil))
        return heraus, offen

    @staticmethod
    def _offen(name: str, teil: Teil) -> str:
        return T("«{name}»: eine Kraft trifft quer auf «{teil}». Wie sie sich dort örtlich verteilt, ist nicht "
                 "geprüft.", name=name, teil=teil.name)

    @staticmethod
    def _laengsspannung(e: Eingaben, k: Freibausteine, s: Kraefte, i: int, x: float, stoff: Any) -> float:
        """Die Längsspannung des Teils neben der Stelle ``x``, als Teil von f_yd -- eins, wo sie nicht bekannt ist."""
        teil = k.teile[i]
        f_y, tau_y, E, f_yd = (e.g(f"{z}_{teil.stoff}").si for z in ("f_y", "tau_y", "E_a", "f_yd"))
        q, groesste = teil.querschnitt(stoff, f_y, tau_y, E), 0.0
        for stueck, wirkt in zip(k.netz.stuecke, s.stuecke):
            if stueck.teil == i and stueck.von - GLEICH <= x <= stueck.bis + GLEICH:
                if wirkt is None:
                    return 1.0
                g = wirkt[0] if abs(stueck.von - x) < abs(stueck.bis - x) else wirkt[1]
                groesste = max(groesste, q.spannungen(g._replace(V_y=0.0, V_z=0.0, M_x=0.0))[0])
        return min(1.0, groesste / f_yd)

    def _am_flansch(self, e: Eingaben, k: Freibausteine, s: Kraefte, f: Naht, name: str, teil: Teil, a: Aufgesetzt,
                    g: "_Druck") -> List[Stelle]:
        """Das Blech steht über dem Steg eines I-Profils: (14), und unter Druck (15)."""
        t_w, t_f, f_yd = teil.mass("t_w"), teil.mass("t_f"), e.g(f"f_yd_{teil.stoff}").si
        ueber = [min(5.0 * t_f, max(0.0, x - a.l / 2.0)) for x in (a.x, teil.l - a.x)]
        b = a.l + sum(ueber)
        sigma = (abs(g.N) + 6.0 * g.M_l / b) / b / t_w + 4.0 * g.M_s / b / t_w ** 2
        tau = g.V / b / t_w
        heraus = [Stelle(T("{name}, Fliessen des Stegs", name=name), math.sqrt(sigma ** 2 + 3.0 * tau ** 2) / f_yd,
                         self._fliessen(e, teil, a, g, ueber, b, sigma, tau))]
        druck = 6.0 * g.M_l / b - g.N
        if druck > KLEIN:
            eta = self._laengsspannung(e, k, s, f.teile[1], a.x, self.bauteil.stoffe[teil.stoff])
            frei = krafteinleitung.ausweichen(
                s_s=a.l, t_w=t_w, t_f=t_f, h=teil.mass("h"), b=teil.mass("b"), f_y=e.g(f"f_y_{teil.stoff}").si,
                E=e.g(f"E_a_{teil.stoff}").si, gamma_M1=e.g(f"gamma_M1_{teil.stoff}").si, eta=eta,
                vom_ende=min(a.x, teil.l - a.x))
            heraus.append(Stelle(T("{name}, Ausweichen des Stegs", name=name), druck / frei.F,
                                 self._ausweichen(e, teil, a, g, b, druck, eta, frei)))
        return heraus

    @staticmethod
    def _fliessen(e: Eingaben, teil: Teil, a: Aufgesetzt, g: "_Druck", ueber: Sequence[float], b_si: float,
                  sigma: float, tau: float):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            t_w = w.laenge("t_w", "t_w", teil.mass("t_w"))
            c = [w.laenge(f"c_{i}", f"c_{i}", x) for i, x in enumerate(ueber, start=1)]
            for x in c:
                p.wert(x, titel=T("So weit trägt der Steg über das Blech hinaus mit: 5 · t_f, höchstens bis zum Ende "
                                  "des Stabs"), referenz=krafteinleitung.REFERENZ_BREITE)
            b = w.laenge("b_w", "b_w", b_si)
            p.formel(b, "@l + @c + @d", {"l": w.laenge("l", r"\ell", a.l), "c": c[0], "d": c[1]},
                     titel=T("Länge, auf der der Steg trägt"), referenz=krafteinleitung.REFERENZ_FESTIGKEIT,
                     name="Länge des Stegs hinter einem Blech am freien Knoten")
            x = w.spannung("sigma", r"\sigma", sigma, stellen=1)
            p.formel(x, r"\frac{1}{@b \cdot @t} \cdot \left(@N + \frac{6 \cdot @M}{@b}\right) + "
                        r"\frac{4 \cdot @S}{@b \cdot \left(@t\right)^{2}}", {"b": b, "t": t_w, **g.schreiben(p, w)},
                     titel=T("Quer zum Flansch, am stärker belasteten Ende; ein Moment um die Kante biegt den Steg "
                             "plastisch"), referenz="nach Vorgabe", name="Spannung im Steg hinter einem Blech, im Raum")
            y = w.spannung("tau", r"\tau", tau, stellen=1)
            p.formel(y, r"\frac{@V}{@b \cdot @t}", {"V": g.quer(p, w), "b": b, "t": t_w},
                     titel=T("Längs zum Flansch"), referenz="nach Vorgabe",
                     name="Schub im Steg hinter einem Blech am freien Knoten")
            return vergleichsspannung(p, w, x, y, e[f"f_yd_{teil.stoff}"])

        return schreiben

    @staticmethod
    def _ausweichen(e: Eingaben, teil: Teil, a: Aufgesetzt, g: "_Druck", b_si: float, druck: float, eta_si: float,
                    frei: krafteinleitung.Ausweichen):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            t_w, t_f, h, b = (w.laenge(z, z, teil.mass(z)) for z in ("t_w", "t_f", "h", "b"))
            kraefte = g.schreiben(p, w)
            F = w.kraft("F_Ed", "F_{Ed}", druck)
            p.formel(F, r"\frac{6 \cdot @M}{@b} - @N", {"M": kraefte["M"], "b": w.laenge("b_w", "b_w", b_si),
                                                       "N": w.kraft("N_zug", "N_{Ed}", g.N)},
                     titel=T("Der grösste Druck, als wäre er auf der ganzen Länge so gross"), referenz="nach Vorgabe",
                     name="Druck eines Blechs auf den Steg am freien Knoten")
            eta = w.zahl("eta_x", r"\eta_x", eta_si)
            p.wert(eta, titel=T("Längsspannung des Stabs an dieser Stelle, bezogen auf f_yd"))
            R = w.kraft("F_E", "F_{E,Rd}", frei.F)
            krafteinleitung.ausweichen_schreiben(
                p, w, frei, F=R, ende=("k_E", "k_E"), s_s=w.laenge("s_s", "s_s", a.l), t_w=t_w, t_f=t_f, h=h, b=b,
                f_y=e[f"f_y_{teil.stoff}"], E=e[f"E_a_{teil.stoff}"], gamma_M1=e[f"gamma_M1_{teil.stoff}"], eta=eta,
                titel=T("Der Steg, bis er ausweicht"),
                titel_eta=T("Beiwert für die Längsspannung im Stab"),
                titel_ende=T("Am Ende des Stabs gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe"))
            v = Vergleich(F, R)
            v.bedingung(p, T("Druck gegen das Ausweichen des Stegs"))
            return v

        return schreiben

    def _an_der_wand(self, e: Eingaben, k: Freibausteine, s: Kraefte, f: Naht, name: str, teil: Teil, a: Aufgesetzt,
                     g: "_Druck") -> List[Stelle]:
        """Das Blech steht auf einem Steg oder auf der Wand eines Rohrs: Fliesslinien und Schub."""
        t, tau_y = a.wand.t, e.g(f"tau_y_{teil.stoff}").si / e.g(f"gamma_M1_{teil.stoff}").si
        heraus = [Stelle(T("{name}, Schub neben der Naht", name=name), g.V / (2.0 * a.l * t * tau_y),
                         self._schub(e, teil, a, g, tau_y))]
        breite = a.wand.breite if a.wand.steg else a.wand.breite - 2.0 * t
        F = abs(g.N) + 6.0 * g.M_l / a.l + 2.0 * g.M_s / breite
        if F > KLEIN:
            n = self._laengsspannung(e, k, s, f.teile[1], a.x, self.bauteil.stoffe[teil.stoff])
            m = t ** 2 * e.g(f"f_yd_{teil.stoff}").si / 4.0 * (1.0 - n * n)
            weg = (breite - a.t) / 2.0
            enden = sum(x - a.l / 2.0 >= math.sqrt(breite * weg) for x in (a.x, teil.l - a.x))
            R = 2.0 * m * (a.l / weg + 2.0 * enden * math.sqrt(breite / weg))
            heraus.append(Stelle(T("{name}, Biegung der Wand", name=name), F / R if R > 0.0 else math.inf,
                                 self._biegung(e, teil, a, g, breite, weg, n, m, enden, F, R)))
        return heraus

    @staticmethod
    def _schub(e: Eingaben, teil: Teil, a: Aufgesetzt, g: "_Druck", tau_y: float):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            R = w.kraft("V_Rd", "V_{Rd}", 2.0 * a.l * a.wand.t * tau_y)
            V = g.quer(p, w)
            p.formel(R, r"2 \cdot @l \cdot @t \cdot \frac{@f}{@g}",
                     {"l": w.laenge("l", r"\ell", a.l), "t": w.laenge("t", "t", a.wand.t),
                      "f": e[f"tau_y_{teil.stoff}"], "g": e[f"gamma_M1_{teil.stoff}"]},
                     titel=T("Schub in der Wand auf beiden Seiten der Naht"), referenz=REFERENZ_SCHUB,
                     name="Schub in einer Wand neben einer Naht")
            v = Vergleich(V, R)
            v.bedingung(p, T("Schub gegen Schubwiderstand"))
            return v

        return schreiben

    @staticmethod
    def _biegung(e: Eingaben, teil: Teil, a: Aufgesetzt, g: "_Druck", breite: float, weg: float, n_si: float,
                 m_si: float, enden: int, F_si: float, R_si: float):
        def schreiben(p: Protokoll, w: Zwischenwerte) -> Vergleich:
            l, t = w.laenge("l", r"\ell", a.l), w.laenge("t", "t", a.wand.t)
            b, c = w.laenge("b_1", "b_1", breite), w.laenge("a_1", "a_1", weg)
            p.wert(b, titel=T("So breit ist die Wand zwischen dem, was sie hält"))
            p.formel(c, r"\frac{@b - @t}{2}", {"b": b, "t": w.laenge("t_B", "t_B", a.t)},
                     titel=T("Vom Blech bis dorthin, als stünde es in der Mitte"),
                     name="Abstand eines Blechs zum Halt einer Wand")
            F = w.kraft("F_Ed", "F_{Ed}", F_si)
            p.formel(F, r"@N + \frac{6 \cdot @M}{@l} + \frac{2 \cdot @S}{@b}", {**g.schreiben(p, w), "l": l, "b": b},
                     titel=T("Was quer an der Wand zieht oder drückt, die Momente als gleich grosse Kräfte"),
                     referenz="nach Vorgabe", name="Kraft eines Blechs quer auf eine Wand")
            n = w.zahl("eta_x", r"\eta_x", n_si)
            p.wert(n, titel=T("Längsspannung des Stabs an dieser Stelle, bezogen auf f_yd"))
            m = w.kraft("m_Rd", "m_{Rd}", m_si, stellen=2)
            p.formel(m, r"\frac{\left(@t\right)^{2} \cdot @f}{4} \cdot \left(1 - \left(@n\right)^{2}\right)",
                     {"t": t, "f": e[f"f_yd_{teil.stoff}"], "n": n},
                     titel=T("Fliessmoment der Wand je Länge, neben der Längsspannung"), referenz="nach Vorgabe",
                     name="Fliessmoment einer Wand")
            z = w.zahl("n_E", "n_E", float(enden), stellen=0)
            p.wert(z, titel=T("Enden des Blechs, hinter denen die Wand weitergeht, bis die Fliesslinien schliessen"))
            R = w.kraft("F_Rd", "F_{Rd}", R_si)
            p.formel(R, r"2 \cdot @m \cdot \left(\frac{@l}{@a} + 2 \cdot @n \cdot \sqrt{\frac{@b}{@a}}\right)",
                     {"m": m, "l": l, "a": c, "n": z, "b": b},
                     titel=T("Fliesslinien um das Blech, an den Rändern der Wand gelenkig"), referenz="nach Vorgabe",
                     name="Wand mit Fliesslinien um ein Blech")
            v = Vergleich(F, R)
            v.bedingung(p, T("Kraft quer zur Wand gegen ihre Biegung"))
            return v

        return schreiben


class _Druck(NamedTuple):
    """Was ein Blech auf die Wand gibt, auf der es steht."""

    N: float
    """Quer zur Wand, weg von ihr positiv."""

    V: float
    M_l: float
    """Das Moment, das am einen Ende der Kante zieht und am andern drückt."""

    M_s: float
    """Das Moment um die Kante."""

    def schreiben(self, p: Protokoll, w: Zwischenwerte) -> dict:
        werte = {"N": w.kraft("N_Ed", "N_{Ed}", abs(self.N)),
                 "M": w.moment("M_l", r"M_{\ell,Ed}", self.M_l, stellen=3),
                 "S": w.moment("M_s", "M_{s,Ed}", self.M_s, stellen=3)}
        for wert, titel in zip(werte.values(), (
                T("Quer zur Wand"), T("Moment, das am einen Ende des Blechs zieht und am andern drückt"),
                T("Moment um die Kante des Blechs, ohne das aus dem Versatz gezogener Bleche"))):
            p.wert(wert, titel=titel)
        return werte

    def quer(self, p: Protokoll, w: Zwischenwerte) -> Wert:
        V = w.kraft("V_Ed", "V_{Ed}", self.V)
        p.wert(V, titel=T("In der Ebene der Wand"))
        return V


#: In der Folge ihrer Herleitung.
NACHWEISE: Tuple[Any, ...] = (Freienaht, Freieschraube, Freierlochrand, Freierriss, Freierteil, Freiesknicken,
                              Freieeinleitung)
