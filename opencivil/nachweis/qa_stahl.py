"""
opencivil/nachweis/qa_stahl.py -- die Lastfaelle eines Stahlquerschnitts nach SIA 263:2013.

VERANTWORTUNG:
Zwei Nachweise je Lastfall, mit ihrer Herleitung -- gerechnet wird in
:mod:`opencivil.stahlbau.widerstand`:

* **Biegung und Normalkraft** (:class:`StahlBiegungQA`): die Klasse im
  Lastfall, dann plastisch in den Klassen 1 und 2, nach (54) in Klasse 3 und
  am wirksamen Querschnitt nach (60) in Klasse 4 -- mit dem, was eine grosse
  Querkraft den Blechen nimmt.
* **Querkraft** (:class:`StahlQuerkraftQA`): je Richtung ``V_Ed ≤ V_Rd``, in
  einem Querschnitt aus Rundrohren die Resultierende. ``V_Rd`` lesen beide
  aus den Kennzahlen (:mod:`opencivil.nachweis.qa_stahl_kennzahlen`).

Was in der Herleitung steht, ist im plastischen Fall die **Probe**, wie beim
Stahlbeton (:mod:`opencivil.nachweis.schiefe_biegung`): die Nulllinie, die
Kraft jedes Teils mit ihrem Angriffspunkt und die Summen ``N``, ``M_y`` und
``M_z`` -- sie gehen von Hand. In den Klassen 3 und 4 die lineare
Gleichung mit ihren Zahlen.

WAS FEHLT -- GRAU:
* Torsion: SIA 263 regelt in 5.1 bis 5.3 keinen Torsionswiderstand des
  Querschnitts. Ein ``T_Ed`` steht in der Einwirkung, nachgewiesen wird es
  nicht (nach Vorgabe, nicht nachgeschlagen).
* Querkraft ohne Profil: frei gezeichnete Flaechen tragen keine.
* Ein Rundrohr der Klasse 4: SIA 263 nennt dafuer keine mitwirkende Breite.
* Knicken und Kippen gehoeren dem Stab.

VORZEICHEN:
N > 0 Zug; M_y > 0 zieht unten, M_z > 0 links -- um den Schwerpunkt der
Analyse.
"""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import CM3, MIO_MM4, Groesse, fest
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, satzanfang, verbunden
from opencivil.core.wert import Wert
from opencivil.nachweis.lastfallnachweis import (
    Lastfallnachweis, ansatz_erfuellungsgrad, einwirkungstabelle, nur_normalkraft,
    richtungswiderstand,
)
from opencivil.nachweis.qa_stahl_kennzahlen import KennzahlenStahlQA
from opencivil.nachweis.qa_stahl_werte import (
    ELASTISCH, ROHR_KLASSE_4, WIDERSTANDSMOMENT, Stahlwerte, breiten, klassen, querschnittsklasse,
    stoffbezuege,
)
from opencivil.querschnitt.analyse import Lastfall, Querschnittsanalyse
from opencivil.querschnitt.biegung import Biegung
from opencivil.querschnitt.plastisch import Block, Linie, Plastisch
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.stahlbau import schub
from opencivil.stahlbau import widerstand as wd
from opencivil.stahlbau.querschnitt import Stahlquerschnitt

#: Warum es mit diesem N keinen plastischen Zustand gibt.
JENSEITS = (T("Die Normalkraft liegt jenseits dessen, was der Querschnitt ganz gezogen oder ganz "
              "gedrückt aufnimmt – es gibt keinen Zustand mit diesem N."))

#: Warum Torsion nicht nachgewiesen wird -- siehe Dateikopf.
OHNE_TORSION = (T("Torsion weist das Werkzeug beim Stahlquerschnitt nicht nach: SIA 263 nennt in "
                  "5.1 bis 5.3 keinen Torsionswiderstand des Querschnitts (nach Vorgabe, nicht "
                  "nachgeschlagen)."))

#: Warum ohne Profil keine Querkraft getragen wird.
OHNE_PROFIL = T("Querkraft tragen nur Profile – der Querschnitt hat keines.")

#: Der Name von (54) und (60) in der Formelsammlung: als Ansatz dieselbe Gleichung.
LINEAR = T("Lineares Zusammenwirken im Stahlquerschnitt")


def _bezuege(analyse: Querschnittsanalyse, stahl: Stahlquerschnitt,
             kennzahlen: KennzahlenStahlQA) -> List[Eingabebezug]:
    """Schwerpunkt, Kennwerte der Staehle und die Querkraftwiderstaende der Kennzahlen."""
    return ([Eingabebezug("y_S", analyse.id_von("y_S")), Eingabebezug("z_S", analyse.id_von("z_S"))]
            + stoffbezuege(stahl)
            + [Eingabebezug(f"V_{r}_Rd", kennzahlen.d[f"V_{r}_Rd"].id)
               for r in kennzahlen.richtungen])


def querkraefte(e: Eingaben, stahl: Stahlquerschnitt, kennzahlen: KennzahlenStahlQA,
                analyse: Querschnittsanalyse, fall: Lastfall) -> List[wd.Querkraft]:
    """
    Die Querkraefte des Lastfalls mit ihren Widerstaenden, in N -- wie sie
    zaehlen. ``kennzahlen`` traegt ``V_Rd`` je Richtung -- auch die des
    Verbunds (:mod:`opencivil.nachweis.qa_verbund_kennzahlen`).
    """
    V_Rd = {r: e.g(f"V_{r}_Rd").si for r in kennzahlen.richtungen}
    return wd.querkraefte(stahl, analyse.biegung.querkraft_y(fall.V_y), fall.V_z, V_Rd)


#: Die Groessen eines Lastfalls in seiner Einwirkung -- ``T_Ed`` nur, wo es wirkt.
LASTEN = ("N", "M_y", "M_z", "V_z", "V_y")


def einwirkung(p: Protokoll, analyse: Querschnittsanalyse, fall: Lastfall, *,
               torsion: str = OHNE_TORSION) -> None:
    """
    Die Einwirkung als Tabelle (:func:`einwirkungstabelle`); mit ``T_Ed``
    dazu der Satz ``torsion``, warum es nicht nachgewiesen wird.
    """
    einwirkungstabelle(p, analyse.biegung, fall, LASTEN + (("T",) if fall.T else ()))
    if fall.T:
        p.hinweis(torsion)


def biegung_belastet(biegung: Biegung, fall: Lastfall) -> bool:
    """Ob Normalkraft oder ein Moment wirkt, das zaehlt -- im Stahl wie im Verbund."""
    return fall.N != 0.0 or biegung.betrag(fall.M_y, fall.M_z) * 1e3 > wd.KEIN_MOMENT


class StahlBiegungQA(Lastfallnachweis):
    """Biegung und Normalkraft eines Stahlquerschnitts, je Lastfall -- siehe Dateikopf."""

    THEMA = T("Stahlquerschnitt")
    LANGNAME = T("Biegung und Normalkraft")
    ART = "M-N"
    KURZ = "stahl"

    def __init__(self, analyse: Querschnittsanalyse, lastfaelle: Sequence[Lastfall],
                 kennzahlen: KennzahlenStahlQA) -> None:
        self.kennzahlen = kennzahlen
        self.stahl = kennzahlen.stahl
        super().__init__(analyse, lastfaelle, bezuege=_bezuege(analyse, self.stahl, kennzahlen),
                         referenz="SIA 263:2013, 5.1–5.3", gradreferenz=wd.REFERENZ_PLASTISCH)

    def belastet(self, fall: Lastfall) -> bool:
        return biegung_belastet(self.analyse.biegung, fall)

    def einwirkung(self, p: Protokoll, fall: Lastfall) -> None:
        einwirkung(p, self.analyse, fall)

    # -- Pruefen ----------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        p.titel(self.langname)
        sw = Stahlwerte(self.stahl, e, self.analyse.wahl)
        bezug = bezug_von(e)
        faelle = {fall.name: self._rechnen(e, sw, bezug, fall)
                  for fall in self.faelle if self.belastet(fall)}
        self._ansatz(p, {x.klasse for x in faelle.values()
                         if not x.ohne_moment and not x.rohr_klasse_4})
        return self.je_fall(p, lambda fall, werte: self._ein_fall(
            p, werte, sw, bezug, fall, faelle[fall.name]))

    def _rechnen(self, e: Eingaben, sw: Stahlwerte, bezug: Tuple[float, float],
                 fall: Lastfall) -> wd.Fall:
        """Ein belasteter Lastfall am Querschnitt."""
        M_y, M_z = self.analyse.biegung.wirkt(fall.M_y, fall.M_z)
        kraefte = querkraefte(e, self.stahl, self.kennzahlen, self.analyse, fall)
        return wd.rechnen(self.stahl, sw.f, sw.eps, fall.N, M_y * 1e3, M_z * 1e3, kraefte,
                          bezug, self.analyse.biegung)

    def _ansatz(self, p: Protokoll, klassen_: set) -> None:
        p.erklaerung(
            T("Je Lastfall zuerst die Klasse: jedes Blech jedes Profils, plastisch an der "
              "Nulllinie, an der der Querschnitt bei N_Ed versagt, elastisch an den Spannungen, "
              "bei denen (54) gerade aufgeht. Dann der Widerstand nach der Klasse – plastisch, "
              "elastisch nach (54) oder am wirksamen Querschnitt nach (60). Die Normalkraft "
              "bleibt, das Moment wächst in seiner Richtung, bis der Widerstand erreicht ist."))
        p.annahme(T("Die Klasse je Lastfall aus diesen beiden Zuständen – nach Vorgabe, nicht "
                    "nachgeschlagen: die Norm sagt nicht, bei welcher Laststufe α und ψ gelten."))
        ansatz_erfuellungsgrad(p)
        linear = (r"\frac{|N_{Ed}|}{N_{Rd}} + \frac{|\lambda M_{y,Ed} + e_z N_{Ed}|}{M_{y,Rd}} + "
                  r"\frac{|\lambda M_{z,Ed} + e_y N_{Ed}|}{M_{z,Rd}} \le 1")
        if 3 in klassen_:
            p.ansatz(linear, titel=T("Klasse 3, (54): elastisch, bis die erste Faser fliesst – "
                                     "mit e, wo der Schwerpunkt neben dem Bezugspunkt liegt"),
                     referenz=wd.REFERENZ_54, name=LINEAR)
        if 4 in klassen_:
            p.ansatz(linear, titel=T("Klasse 4, (60) als Widerstände: am wirksamen Querschnitt, e"
                                     " vom Schwerpunkt seiner Fläche bei Druck"),
                     referenz=wd.REFERENZ_60, name=LINEAR)

    def _ein_fall(self, p: Protokoll, werte: Zwischenwerte, sw: Stahlwerte,
                  bezug: Tuple[float, float], fall: Lastfall, x: wd.Fall) -> Fallausgang:
        minderung(p, werte, x.querkraefte, x.abgemindert, self.stahl,
                  referenz=wd.REFERENZ_QUERKRAFT)
        _, wer = klassen(p, x.zustaende, x.freie, T("Bleche im Lastfall"))
        querschnittsklasse(p, werte.zahl("klasse", r"\mathrm{QK}", float(x.klasse), stellen=0),
                           wer)
        N_Ed = werte.kraft("N_Ed", "N_{Ed}", fall.N)

        if x.rohr_klasse_4:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=ROHR_KLASSE_4)
        if x.ohne_moment:
            return self._normalkraft(p, werte, sw, x, N_Ed)
        M_Ed = werte.moment("M_Ed", "M_{Ed}", x.moment / 1e3)
        if x.klasse <= 2:
            return self._plastisch(p, werte, sw, x, bezug, N_Ed, M_Ed)
        if x.klasse == 4:
            self._wirksam(p, werte, sw, x, bezug)
        return self._linear(p, werte, x, N_Ed, M_Ed)

    # -- Reine Normalkraft ---------------------------------------------------------------

    def _normalkraft(self, p: Protokoll, werte: Zwischenwerte, sw: Stahlwerte, x: wd.Fall,
                     N_Ed: Wert) -> Fallausgang:
        zug = x.N > 0.0
        if x.klasse == 4:
            breiten(p, x.wirksam.druck, T("Mitwirkende Breiten bei Druck"))
            N_Rd = werte.kraft("N_Rd", "N_{Rd}^{-}", -x.wirksam.widerstaende.N_druck)
            p.wert(N_Rd, titel=T("Druckwiderstand am wirksamen Querschnitt"),
                   referenz=wd.REFERENZ_55)
        else:
            w = x.elastisch
            N_Rd = werte.kraft("N_Rd", "N_{Rd}^{+}" if zug else "N_{Rd}^{-}",
                               w.N_zug if zug else -w.N_druck)
            p.wert(N_Rd, titel=(T("Zugwiderstand, {wie}", wie=self._wie(sw)) if zug
                               else T("Druckwiderstand, {wie}", wie=self._wie(sw))),
                   referenz="SIA 263:2013, 5.1.2.1, (38)")
        return Fallausgang(ausgang=Vergleich(N_Ed, N_Rd), begruendung=T("Reine Normalkraft."))

    @staticmethod
    def _wie(sw: Stahlwerte) -> str:
        return "Σ f_y A/γ_M1" if sw.mit_gamma else "Σ f_y A"

    # -- Plastisch -------------------------------------------------------------------------

    def _plastisch(self, p: Protokoll, werte: Zwischenwerte, sw: Stahlwerte, x: wd.Fall,
                   bezug: Tuple[float, float], N_Ed: Wert, M_Ed: Wert) -> Fallausgang:
        pl = x.plastisch
        if pl is None:
            p.text(JENSEITS)
            zug = x.N > 0.0
            N_Rd = werte.kraft("N_Rd", "N_{Rd}^{+}" if zug else "N_{Rd}^{-}",
                               x.elastisch.N_zug if zug else -x.elastisch.N_druck)
            return Fallausgang(ausgang=Vergleich(N_Ed, N_Rd),
                               begruendung=T("N_Ed jenseits der reinen Normalkraft."))
        p.erklaerung(
            T("Plastisch, Klasse 1 oder 2: jeder Teil ganz gezogen oder ganz gedrückt, getrennt "
              "an einer geraden Nulllinie – ein Spannungszustand im Gleichgewicht, der nirgends "
              "f_y überschreitet. Gesucht ist die Nulllinie mit N = N_Ed, deren Moment in die "
              "Richtung der Einwirkung zeigt; nachgewiesen wird ihre Probe."))
        M_Rd = probe(p, werte, x.abgemindert.stahl.starr(sw.f).bloecke(pl.linie),
                     [t.name for t in self.stahl.teile], bezug, self.analyse.biegung, pl,
                     titel=T("Kräfte im plastischen Zustand – je Teil und Zone, mit f_y je "
                             "Baustahl"), referenz=wd.REFERENZ_PLASTISCH)
        return Fallausgang(ausgang=Vergleich(M_Ed, M_Rd),
                           begruendung=T("Plastisch, Klasse {x.klasse}, bei N_Ed = {x_n:.1f} kN.",
                                         x=x, x_n=x.N / 1000.0))

    # -- (54) und (60) -----------------------------------------------------------------------

    def _wirksam(self, p: Protokoll, werte: Zwischenwerte, sw: Stahlwerte, x: wd.Fall,
                 bezug: Tuple[float, float]) -> None:
        """Der wirksame Querschnitt der Klasse 4: bei Druck und zu jeder Seite, die zaehlt."""
        w = x.wirksam
        p.erklaerung(
            T("Klasse 4: (60) am wirksamen Querschnitt – A_eff und die Verschiebung e_N seines "
              "Schwerpunkts bei reinem Druck, W_eff bei reiner Biegung zur Seite, die das Moment "
              "zieht. Bei Zug zählt der ganze Querschnitt."))
        if x.N < 0.0:
            if w.druck:
                breiten(p, w.druck, T("Mitwirkende Breiten bei Druck"))
            p.wert(werte.flaeche("A_eff", "A_{eff}", w.A_eff * 1e-6, T("Wirksame Fläche")),
                   titel=T("Wirksame Fläche bei Druck"), referenz=wd.REFERENZ_55)
            mitte = w.widerstaende.druck
            for achse, i in (("y", 0), ("z", 1)):
                e_N = mitte[i] - bezug[i]
                if abs(e_N) > 1e-6:
                    p.wert(werte.laenge(f"e_N{achse}", f"e_{{N,{achse}}}", e_N * 1e-3),
                           titel=T("Verschiebung des Schwerpunkts in {achse}", achse=achse))
        for seite in self._seiten(x):
            g = w.biegung[seite]
            if g.breiten:
                breiten(p, g.breiten, T("Mitwirkende Breiten bei Biegung, {seite.beschriftung}",
                                        seite=seite))
            kurz = seite.value
            I = werte.wert(f"I_eff_{kurz}", r"I_{eff}", Groesse.aus_si(g.I * 1e-12, MIO_MM4),
                           beschreibung=T("Wirksames Trägheitsmoment"))
            z = werte.laenge(f"z_{kurz}", "z", g.abstand * 1e-3, T("Weiteste Faser"))
            W = werte.wert(f"W_eff_{kurz}", r"W_{eff}", Groesse.aus_si(g.I / g.abstand * 1e-9, CM3),
                           beschreibung=T("Wirksames Widerstandsmoment"))
            p.formel(W, r"\frac{@I}{@z}", {"I": I, "z": z},
                     titel=T("Wirksames Widerstandsmoment, {seite.beschriftung}", seite=seite),
                     name=WIDERSTANDSMOMENT)
            vorlage, eingaben = sw.formel(g.gruppe, "@W")
            p.formel(werte.moment(f"M_eff_{kurz}", rf"M_{{{seite.achse},Rd}}^{{{seite.zeichen}}}",
                                  w.widerstaende.M[seite] / 1e3),
                     vorlage, {**eingaben, "W": W}, titel=T("Widerstand, {seite.beschriftung}", seite=seite),
                     referenz=wd.REFERENZ_60, name=ELASTISCH)

    def _seiten(self, x: wd.Fall) -> List[Zugseite]:
        """Die Seiten, die die Momente bei ``λ`` ziehen -- ihr ``W_eff`` zaehlt in (60)."""
        faktor = x.alpha if x.alpha is not None else 0.0
        seiten = []
        for g in x.glieder:
            if faktor * g.a + g.b == 0.0:
                continue
            plus = faktor * g.a + g.b > 0.0
            seiten.append({("y", True): Zugseite.UNTEN, ("y", False): Zugseite.OBEN,
                           ("z", True): Zugseite.LINKS, ("z", False): Zugseite.RECHTS}
                          [(g.achse, plus)])
        return seiten

    def _linear(self, p: Protokoll, werte: Zwischenwerte, x: wd.Fall, N_Ed: Wert,
                M_Ed: Wert) -> Fallausgang:
        """(54) in Klasse 3, (60) in Klasse 4 -- als Widerstaende geschrieben, mit ``λ``."""
        vier = x.klasse == 4
        w = x.wirksam.widerstaende if vier else x.elastisch
        referenz = wd.REFERENZ_60 if vier else wd.REFERENZ_54
        N_Rd = w.N_zug if x.N >= 0.0 else w.N_druck
        faktor = x.alpha if x.alpha is not None else 0.0
        teile = [rf"\frac{{{fest(abs(x.N) / 1e3, 1)}}}{{{fest(N_Rd / 1e3, 1)}}}"] if x.N else []
        teile += [t for t in (glied_text(g, faktor, x.alpha is not None) for g in x.glieder) if t]
        links = " + ".join(teile)
        if x.alpha is None:
            nur_normalkraft(p, links, 1.0 / x.alpha_N, referenz)
            R = werte.kraft("N_Rd_lin", r"N_{Ed}/(\ldots)", x.N * x.alpha_N)
            return Fallausgang(ausgang=Vergleich(N_Ed, R),
                               begruendung=T("Klasse {x.klasse}: schon N_Ed allein überschreitet "
                                             "{if_vier_else}.",
                                             x=x, if_vier_else='(60)' if vier else '(54)'))
        p.gleichung(rf"{links} = 1 \quad\Rightarrow\quad \lambda = {fest(faktor, 3)}",
                    titel=T("Wie weit das Moment wachsen darf"), referenz=referenz)
        M_Rd = richtungswiderstand(p, werte, M_Ed, faktor)
        return Fallausgang(ausgang=Vergleich(M_Ed, M_Rd),
                           begruendung=T("Klasse {x.klasse}, {if_vier_else}, bei N_Ed = {x_n:.1f}"
                                         " kN.",
                                         x=x, if_vier_else='(60)' if vier else '(54)', x_n=x.N /
                                         1000.0))


def minderung(p: Protokoll, werte: Zwischenwerte, kraefte: Sequence[wd.Querkraft],
              abgemindert: wd.Abgemindert, stahl: Stahlquerschnitt, *, referenz: str) -> None:
    """Was grosse Querkraft den Blechen nimmt, in denen sie steht -- im Stahl wie im Verbund."""
    for q in kraefte:
        if q.V_Ed == 0.0:
            continue
        kurz = "V" if q.resultierend else f"V_{q.richtung}"
        V_Ed = werte.kraft(f"{kurz}_Ed", q.symbol("Ed"), abs(q.V_Ed), T("Querkraft, Betrag"))
        V_Rd = werte.kraft(f"{kurz}_Rd", q.symbol("Rd"), q.V_Rd, T("Querkraftwiderstand"))
        if q.gewicht == 0.0:
            p.text(T("{querkraft}: {V_Ed} kN ≤ 0.5 · {V_Rd} kN – sie mindert nichts.",
                     querkraft=satzanfang(q.name), V_Ed=V_Ed.formatiert(),
                     V_Rd=V_Rd.formatiert()))
            continue
        p.formel(werte.zahl(f"rho_{kurz}", rf"\rho_{{{q.richtung}}}" if not q.resultierend
                            else r"\rho", q.gewicht),
                 r"\left(\frac{@V}{@R}\right)^2", {"V": V_Ed, "R": V_Rd},
                 titel=T("{querkraft} über der Hälfte von V_Rd: was die Bleche, in denen "
                         "sie steht, für Normalkraft und Biegung verlieren",
                         querkraft=satzanfang(q.name)),
                 referenz=referenz, name="Minderung durch grosse Querkraft")
    if abgemindert.weg:
        namen = sorted({verbunden((stahl.teile[i].flaeche.name, blech), ": ")
                        for i, blech in abgemindert.weg})
        p.text(T("Gemindert: {namen}. Ein Teil eines Blechs zählt mit 1 − ρ; in den Tabellen "
                 "steht, was die Querkraft nimmt, mit negativer Kraft.", namen=verbunden(namen, ", ")))
        p.annahme(T("Dieselbe Minderung für jedes Profil und jede Richtung, auch für die "
                    "Normalkraft, und in den Klassen 3 und 4 statt der Vergleichsspannung – nach "
                    "Vorgabe, nicht nachgeschlagen."))


def krafttabelle(p: Protokoll, werte: Zwischenwerte, bloecke: Sequence[Block],
                 namen: Sequence[str], linien: Sequence[Tuple[str, Linie]], *,
                 titel: str) -> None:
    """
    Die Nulllinie und je Teil und Zone die Kraft mit Angriffspunkt, dazu
    ihre Summe ``N`` -- der Anfang der Probe eines plastischen Zustands, im
    Stahl wie im Verbund. ``namen`` je Teil, auf den ein Block zeigt;
    ``linien`` je Nulllinie, wo sie liegt -- im Verbund mit
    Teilverduebelung zwei, mit derselben Zugrichtung.
    """
    n = linien[0][1].n
    richtung = (T("Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {winkel:.1f}° gegen die y-Achse",
                  n=n, winkel=math.degrees(math.atan2(n[1], n[0]))))
    if len(linien) == 1:
        p.text(T("Nulllinie: {richtung}; gezogen ist, wo n_y y + n_z z > {linien[0][1].v:.1f} mm.",
                 richtung=richtung, linien=linien))
    else:
        p.text(T("Nulllinien, beide mit {richtung}: {linien}.", richtung=richtung, linien=verbunden(
            [T("{wo} gezogen, wo n_y y + n_z z > {v:.1f} mm", wo=wo, v=l.v) for wo, l in linien],
            "; ")))
    p.tabelle(
        kopf=[T("Teil"), T("Zone"), Mathe(r"F\ [\mathrm{kN}]"), Mathe(r"y\ [\mathrm{mm}]"),
              Mathe(r"z\ [\mathrm{mm}]")],
        zeilen=[[verbunden((namen[b.teil], b.was), ", ") if b.was else namen[b.teil], b.zone,
                 Mathe(fest(b.F / 1e3, 1)), Mathe(fest(b.punkt[0], 1)),
                 Mathe(fest(b.punkt[1], 1))] for b in bloecke],
        titel=titel, ausrichtung="llrrr")
    p.formel(werte.kraft("N_int", "N_{Rd}", sum(b.F for b in bloecke)), r"\sum F_i", {},
             titel=T("Probe: Normalkraft"))


def bezug_von(e: Eingaben) -> Tuple[float, float]:
    """Der Schwerpunkt der Analyse in mm -- der Bezugspunkt der Momente."""
    return e.g("y_S").si * 1e3, e.g("z_S").si * 1e3


def momentsummen(bloecke: Sequence[Block], bezug: Tuple[float, float]) -> Dict[str, float]:
    """Je Achse das Moment der Bloecke um ``bezug``, in Nm: ``M_y = -Σ F (z - z_S)``."""
    y_S, z_S = bezug
    return {"y": -sum(b.F * (b.punkt[1] - z_S) for b in bloecke) / 1e3,
            "z": -sum(b.F * (b.punkt[0] - y_S) for b in bloecke) / 1e3}


#: Wie die Probe das Moment um eine Achse schreibt.
MOMENT_UM = {"y": r"-\sum F_i \cdot (z_i - z_S)", "z": r"-\sum F_i \cdot (y_i - y_S)"}


def probe(p: Protokoll, werte: Zwischenwerte, bloecke: Sequence[Block], namen: Sequence[str],
          bezug: Tuple[float, float], biegung: Biegung, pl: Plastisch, *, titel: str,
          referenz: str, symbol: str = "M_{Rd}") -> Wert:
    """
    Die Probe eines plastischen Zustands -- im Stahl wie im Verbund: die
    Nulllinie, je Teil und Zone die Kraft mit Angriffspunkt, die Summen
    ``N``, ``M_y`` und ``M_z``. Zurueck kommt der Widerstand ``symbol`` in
    der Richtung der Einwirkung, einachsig ``M_y``.
    """
    krafttabelle(p, werte, bloecke, namen, pl.linien, titel=titel)
    summen = momentsummen(bloecke, bezug)
    momente = {}
    for achse, M in biegung.momente(summen["y"], summen["z"]):
        momente[achse] = werte.moment(f"M_{achse}_int", f"M_{{{achse},Rd}}", M)
        p.formel(momente[achse], MOMENT_UM[achse], {}, titel=T("Probe: Moment um {achse}",
                                                               achse=achse))
    M_Rd = werte.moment("M_Rd", symbol, biegung.betrag(pl.M_y, pl.M_z) / 1e3)
    if biegung.einachsig:
        if abs(pl.M_z) > 1e-3 * max(abs(pl.M_y), 1.0):
            p.text(T("Einachsig: nachgewiesen wird M_y. Das M_z = {pl_m_z:.1f} kNm, das der "
                     "unsymmetrische Querschnitt dabei weckt, wird übergangen.",
                     pl_m_z=pl.M_z / 1000000.0))
    else:
        p.formel(M_Rd, r"\sqrt{@My^{2} + @Mz^{2}}", {"My": momente["y"], "Mz": momente["z"]},
                 titel=T("Widerstand in der Richtung der Einwirkung"), referenz=referenz)
    return M_Rd


def glied_text(g: wd.Glied, faktor: float, mit_lambda: bool) -> str:
    """
    Ein Glied von (54) oder (60) -- und von (62) und (63) im Stab
    (:mod:`opencivil.nachweis.qa_stahl_stabilitaet`) -- als Bruch mit Zahlen:
    ohne den Anteil mit ``λ``, wo ``mit_lambda`` falsch ist; leer, wo nichts
    bleibt.
    """
    innen = rf"\lambda \cdot {fest(g.a / 1e6, 1)}" if mit_lambda and g.a != 0.0 else ""
    if abs(g.b) > 1e-6 * max(abs(g.a), 1.0):
        innen = (rf"{innen} {'+' if g.b >= 0.0 else '-'} {fest(abs(g.b) / 1e6, 1)}" if innen
                 else fest(g.b / 1e6, 1))
    return rf"\frac{{|{innen}|}}{{{fest(g.widerstand(faktor) / 1e6, 1)}}}" if innen else ""


class StahlQuerkraftQA(Lastfallnachweis):
    """Die Querkraft eines Stahlquerschnitts, je Lastfall -- siehe Dateikopf."""

    THEMA = T("Stahlquerschnitt")
    LANGNAME = T("Querkraft")
    ART = "V"
    KURZ = "stahl_v"
    ZEICHEN = "V"
    REFERENZ = schub.REFERENZ_SCHUB

    def __init__(self, analyse: Querschnittsanalyse, lastfaelle: Sequence[Lastfall],
                 kennzahlen: KennzahlenStahlQA) -> None:
        self.kennzahlen = kennzahlen
        self.stahl = kennzahlen.stahl
        super().__init__(analyse, lastfaelle, bezuege=_bezuege(analyse, self.stahl, kennzahlen),
                         referenz=self.REFERENZ)

    def belastet(self, fall: Lastfall) -> bool:
        return self.analyse.biegung.querkraft_y(fall.V_y) != 0.0 or fall.V_z != 0.0

    def pruefe(self, e: Eingaben, p: Protokoll):
        p.titel(self.langname)
        p.erklaerung(
            T("Je Richtung die Querkraft gegen den Widerstand der Profile aus den Kennzahlen. In "
              "einem Querschnitt aus Rundrohren zählt die Resultierende: ein Rundrohr trägt in "
              "jeder Richtung gleich."))
        return self.je_fall(p, lambda fall, werte: self._ein_fall(p, werte, e, fall))

    def _ein_fall(self, p: Protokoll, werte: Zwischenwerte, e: Eingaben,
                  fall: Lastfall) -> Fallausgang:
        kraefte = querkraefte(e, self.stahl, self.kennzahlen, self.analyse, fall)
        if not kraefte:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=OHNE_PROFIL)
        if kraefte[0].resultierend:
            p.formel(werte.kraft("V_Ed", "V_{Ed}", kraefte[0].V_Ed),
                     r"\sqrt{@Vy^{2} + @Vz^{2}}",
                     {"Vy": werte.kraft("V_y_Ed", "V_{y,Ed}",
                                        self.analyse.biegung.querkraft_y(fall.V_y)),
                      "Vz": werte.kraft("V_z_Ed", "V_{z,Ed}", fall.V_z)},
                     titel=T("Resultierende Querkraft im Rundrohr"))
        massgebend: Optional[Vergleich] = None
        for q in (q for q in kraefte if q.V_Ed != 0.0):
            kurz = "V" if q.resultierend else f"V_{q.richtung}"
            v = Vergleich(werte.kraft(f"{kurz}_Ed_betrag", q.symbol("Ed"), abs(q.V_Ed)),
                          werte.kraft(f"{kurz}_Rd", q.symbol("Rd"), q.V_Rd))
            v.bedingung(p, titel=satzanfang(q.name))
            if massgebend is None or v.grad < massgebend.grad:
                massgebend = v
        return Fallausgang(ausgang=massgebend, begruendung=T("Je Richtung gegen V_Rd der Profile."))
