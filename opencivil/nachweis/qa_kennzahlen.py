"""
opencivil/nachweis/qa_kennzahlen.py -- was ein gezeichneter Querschnitt aufnimmt, ohne Einwirkung.

VERANTWORTUNG:
Die Kennzahlen des gezeichneten Querschnitts, wie die der Platte
(:mod:`opencivil.nachweis.kennzahlen`) -- gerechnet immer, ob es Lastfaelle
gibt oder nicht (Benutzer, 2026-10-23):

* das Bewehrungsmass: die Laengsbewehrung je Kubikmeter Beton, wie bei der
  Platte ohne Buegel;
* je Zugseite der Momentenwiderstand bei ``N = 0`` -- unten, oben, links,
  rechts, einachsig nur unten und oben;
* der Zug- und der Druckwiderstand bei gleichmaessiger Dehnung: dieselben
  Grenzen, gegen die der M-N-Nachweis reine Normalkraft haelt;
* je Zugseite mit Bewehrung die bezogene Druckzonenhoehe ``x/d`` bei
  ``N = 0``;
* mit Schubwaenden der Widerstand gegen ``V_z``, ``V_y`` und ``T`` je
  allein: so weit laesst sich die Last steigern, bis die erste Wand ihren
  Widerstand erreicht. Was die Waende nicht tragen koennen, steht nicht da.

WAS DIE PLATTE HAT UND DIESER NICHT:
Die Hoehe der Distanzhalter und die Vergroesserungsfaktoren gehoeren den
Lagen der Platte und ihrem Verformungsnachweis; ein gezeichneter
Querschnitt hat weder Lagen noch einen Verformungsnachweis. Einen
Querkraftwiderstand ohne Buegel rechnet die Platte je Meter; hier traegt
Querkraft nur, was als Schubwand gezeichnet ist.

NICHTS ZWEIMAL:
Gerechnet wird mit der Rechenart der Tragsicherheit und immer mit
Bemessungswerten, wie die Kennzahlen der Platte (bis 2026-12-22 mit den
Werten der Tragsicherheit), am selben
Bruchzustand wie Duktilitaet und sproedes Versagen
(:meth:`~opencivil.querschnitt.biegung.Biegung.bei_reiner_biegung`); x und d
misst :meth:`~opencivil.querschnitt.interaktion.Querschnitt.druckzone`, die
Grenzen der Normalkraft
:meth:`~opencivil.querschnitt.interaktion.Querschnitt.normalkraft_grenzen`.
Die Schubwaende verteilen und widerstehen wie im Nachweis
(:mod:`opencivil.querschnitt.schubwaende`); die Verteilung ist linear in
der Last, darum genuegt je Richtung eine Einheitslast.
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence

from opencivil.core.berechnung import Eingabebezug, Eingaben, Kennzahlprozedur
from opencivil.core.einheiten import EINHEITSLOS, KG_PRO_M3, KN, KNM, Groesse, fest
from opencivil.core.latex import Mathe, als_text, formeltext
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.material.betonstahl import STAHLDICHTE
from opencivil.querschnitt import schubwaende as sw
from opencivil.querschnitt.analyse import Querschnittsanalyse
from opencivil.querschnitt.biegung import Biegung
from opencivil.querschnitt.fachwerk import Buegelpunkt
from opencivil.querschnitt.zugseite import Zugseite

#: Woher die Widerstaende stammen -- ihre Erklaerung unter dem Querschnitt.
BRUCH = T("N_Ed = 0, Dehnungsfächer mit der Rechenart der Tragsicherheit und mit "
          "Bemessungswerten")

#: Die Lasten, gegen die die Schubwaende einzeln widerstehen: Kurzname,
#: Komponente der Verteilung, Zeichen, Einheit, Beschriftung.
SCHUB = (
    ("V_z_Rd", "V_z", "V_{z,Rd}", KN, T("Querkraftwiderstand in z"), sw.REFERENZ_WAND),
    ("V_y_Rd", "V_y", "V_{y,Rd}", KN, T("Querkraftwiderstand in y"), sw.REFERENZ_WAND),
    ("T_Rd", "T", "T_{Rd}", KNM, T("Torsionswiderstand"), sw.REFERENZ_TORSION),
)


def _getragen(analyse: Querschnittsanalyse) -> List[str]:
    """
    Welche Lasten die Schubwaende tragen koennen -- das haengt allein an ihrer
    Lage, nicht an den Festigkeiten: V_y bei lauter senkrechten Waenden
    nicht, Torsion nicht ohne Zelle und ohne drei Waende, die sich nicht in
    einem Punkt treffen. Einachsig zaehlt V_y nicht.
    """
    if not analyse.waende:
        return []
    waende = analyse.schubwaende(f_yd=lambda _: 0.0, f_cd=lambda _: 0.0, k_c=0.0)
    modell = sw.zellen(waende)
    bezug = (analyse.brutto.y_S * 1e-3, analyse.brutto.z_S * 1e-3)
    getragen = []
    for _, last, *_ in SCHUB:
        einheit = _einheit(last, analyse.biegung)
        if not any(einheit.values()):
            continue
        try:
            sw.verteilen(modell, **einheit, bezug=bezug)
        except sw.WandFehler:
            continue
        getragen.append(last)
    return getragen


def _einheit(last: str, biegung: Biegung) -> Dict[str, float]:
    """
    Eine Einheitslast in dieser Richtung -- 1 N oder 1 Nm, die anderen null;
    so, wie sie wirkt: einachsig ist ``V_y`` null.
    """
    einheit = {k: (1.0 if k == last else 0.0) for k in ("V_y", "V_z", "T")}
    return {**einheit, "V_y": biegung.querkraft_y(einheit["V_y"])}


class KennzahlenQA(Kennzahlprozedur):
    """Die Kennzahlen eines gezeichneten Querschnitts -- siehe Dateikopf."""

    THEMA = T("Kennzahlen")

    def __init__(self, analyse: Querschnittsanalyse) -> None:
        self.analyse = analyse
        basis = f"{analyse.id}.kennzahlen"
        dazu = self.anlegen(basis)
        dazu("bewehrungsmass", r"\mu_s", KG_PRO_M3, T("Bewehrungsmass je Kubikmeter Beton"),
             T("Bewehrungsmass"),
             T("Stahldichte {STAHLDICHTE:g} kg/m³ – Längsbewehrung, ohne Bügel",
               STAHLDICHTE=STAHLDICHTE), stellen=0)
        for seite in analyse.zugseiten:
            dazu(f"M_Rd_{seite.value}",
                 rf"M_{{{seite.achse},Rd}}^{{{seite.zeichen}}}(N_{{Ed}} = 0)", KNM,
                 T("Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}", seite=seite),
                 verbunden((T("Momentenwiderstand"), seite.beschriftung), ", "), BRUCH)
        gleichmaessig = T("gleichmässige Dehnung, mit Bemessungswerten")
        dazu("N_Rd_zug", r"N_{Rd}^{+}", KN, T("Zugwiderstand bei gleichmässiger Dehnung"),
             T("Zugwiderstand"), gleichmaessig)
        dazu("N_Rd_druck", r"N_{Rd}^{-}", KN, T("Druckwiderstand bei gleichmässiger Dehnung"),
             T("Druckwiderstand"), gleichmaessig)
        # Ein x/d nur, wo auf der gezogenen Seite Bewehrung liegt: ohne sie
        # gibt es kein d.
        self.bewehrt = [s for s in analyse.zugseiten if self._bewehrt(s)]
        for seite in self.bewehrt:
            dazu(f"x_d_{seite.value}",
                 rf"\left(x/d\right)_{{{seite.achse}}}^{{{seite.zeichen}}}", EINHEITSLOS,
                 T("Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}", seite=seite),
                 T("Bezogene Druckzonenhöhe, {seite.beschriftung}", seite=seite),
                 T("N_Ed = 0 – wie im Nachweis der Duktilität"), stellen=3)
        self.getragen = _getragen(analyse)
        for kurz, last, symbol, einheit, beschriftung, referenz in SCHUB:
            if last in self.getragen:
                dazu(kurz, symbol, einheit, T("{beschriftung} der Schubwände, allein",
                                              beschriftung=beschriftung),
                     beschriftung,
                     T("Schubwände bei der günstigsten Neigung, allein und mit N_Ed = 0 – bis die"
                       " erste Wand ihren Widerstand erreicht"), referenz=referenz)

        bezuege = (list(analyse.grundbezuege()) + analyse.schubbezuege()
                   + [Eingabebezug(k, analyse.id_von(k)) for k in ("A", "A_s")])
        super().__init__(basis, bezuege=bezuege, titel=T("Kennzahlen – {analyse.name}",
                                                         analyse=analyse),
                         abschnitt=analyse.abschnitt)

    def _bewehrt(self, seite: Zugseite) -> bool:
        """
        Ob auf der gezogenen Seite des Schwerpunkts Bewehrung liegt -- an der
        Zeichnung entschieden, damit feststeht, welche Kennzahlen es gibt. Eine
        verschmierte Linie zaehlt mit ihren Enden, ein Spannglied wie ein Stab.
        """
        b = self.analyse.brutto
        n = (math.cos(seite.psi), math.sin(seite.psi))
        punkte = [p for g in (*self.analyse.bewehrungselemente, *self.analyse.spannglieder)
                  for p in (g.punkte or (g.von, g.bis))]
        return any((p[0] - b.y_S) * n[0] + (p[1] - b.z_S) * n[1] > 0.0 for p in punkte)

    # -- Rechnen ------------------------------------------------------------

    def rechne(self, e: Eingaben, p: Protokoll) -> Dict[str, Groesse]:
        p.titel(T("Kennzahlen"))
        p.erklaerung(
            T("Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, "
              "die Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe "
              "und, mit Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. "
              "Gerechnet wird mit der Rechenart der Tragsicherheit und mit Bemessungswerten."))
        werte = Zwischenwerte(self.id)
        ergebnis: Dict[str, Groesse] = {}
        self._bewehrungsmass(e, p, ergebnis)
        q, _ = self.analyse.interaktion(e, self.analyse.wahl.mit_bemessungswerten)
        self._biegung(p, werte, ergebnis, q)
        if self.getragen:
            self._schub(e, p, ergebnis)
        return ergebnis

    def _bewehrungsmass(self, e: Eingaben, p: Protokoll, ergebnis: Dict[str, Groesse]) -> None:
        # Stahlvolumen je Betonvolumen: A_s * L * rho / (A * L) -- die Laenge
        # kuerzt sich heraus.
        mass = e.g("A_s").si * STAHLDICHTE / e.g("A").si
        p.formel(self._belegen(ergebnis, "bewehrungsmass", mass),
                 rf"\frac{{@A_s \cdot {STAHLDICHTE:g}\,\mathrm{{kg}}/\mathrm{{m}}^{{3}}}}{{@A}}",
                 {"A_s": e["A_s"], "A": e["A"]},
                 titel=T("Bewehrungsmass je Kubikmeter Beton, ohne Bügel"),
                 name="Bewehrungsmass des gezeichneten Querschnitts")

    def _biegung(self, p: Protokoll, werte: Zwischenwerte, ergebnis: Dict[str, Groesse],
                 q) -> None:
        p.titel(T("Biegung und Normalkraft"), ebene=3)
        for seite in self.analyse.zugseiten:
            punkt = self.analyse.biegung.bei_reiner_biegung(q, seite)
            betrag = 0.0 if punkt is None else self.analyse.biegung.betrag(punkt.M_y, punkt.M_z)
            p.wert(self._belegen(ergebnis, f"M_Rd_{seite.value}",
                                 seite.vorzeichen * betrag),
                   titel=T("Momentenwiderstand bei N_Ed = 0, {seite.beschriftung}", seite=seite))
            if seite not in self.bewehrt:
                continue
            x, d = (0.0, 0.0) if punkt is None else q.druckzone(punkt)
            if d <= 0.0:
                # Nur, wenn die Nulllinie im Bruch anders liegt als am
                # Schwerpunkt gedacht: dann zieht kein Stab.
                p.text(T("{seite.beschriftung}: kein gezogener Stab → x/d null.", seite=seite))
                self._belegen(ergebnis, f"x_d_{seite.value}", 0.0)
                continue
            p.formel(self._belegen(ergebnis, f"x_d_{seite.value}", x / d), r"\frac{@x}{@d}",
                     {"x": werte.laenge(f"x_{seite.value}", "x", x),
                      "d": werte.laenge(f"d_{seite.value}", "d", d)},
                     titel=T("Bezogene Druckzonenhöhe bei N_Ed = 0, {seite.beschriftung}",
                             seite=seite),
                     name="Bezogene Druckzonenhöhe")

        zug, druck = q.normalkraft_grenzen()
        p.wert(self._belegen(ergebnis, "N_Rd_zug", zug),
               titel=T("Reiner Zug, gleichmässig gedehnt"))
        p.wert(self._belegen(ergebnis, "N_Rd_druck", druck),
               titel=T("Reiner Druck, gleichmässig gedehnt"))

    def _schub(self, e: Eingaben, p: Protokoll, ergebnis: Dict[str, Groesse]) -> None:
        p.titel(T("Querkraft und Torsion der Schubwände"), ebene=3)
        p.erklaerung(
            T("Jede Last allein, ohne Normalkraft, auf die Schubwände verteilt wie im Nachweis. "
              "Die Verteilung ist linear: eine Wand mit dem Widerstand V_Rd, auf die je "
              "Einheitslast die Kraft V₁ fällt, trägt V_Rd/V₁. Massgebend ist die Wand, die "
              "zuerst ihren Widerstand erreicht."))
        modell = sw.zellen(self.analyse.schubwaende_mit(e))
        bezug = (e.g("y_S").si, e.g("z_S").si)
        alpha_min, alpha_max = self.analyse.neigungsgrenzen(e)
        widerstaende = [sw.widerstand(w, alpha_min=alpha_min, alpha_max=alpha_max,
                                      zugkraft=False) for w in modell.waende]
        for kurz, last, symbol, einheit, beschriftung, _ in SCHUB:
            if last not in self.getragen:
                continue
            v = sw.verteilen(modell, **_einheit(last, self.analyse.biegung), bezug=bezug)
            self._eine_last(p, ergebnis, kurz, symbol, einheit, beschriftung,
                            modell, v, widerstaende)

    def _eine_last(self, p: Protokoll, ergebnis: Dict[str, Groesse], kurz: str, symbol: str,
                   einheit, beschriftung: str, modell: sw.Zellenmodell, v: sw.Verteilung,
                   widerstaende: Sequence[Buegelpunkt]) -> None:
        # Gezeigt je Einheit der Anzeige: V₁ in kN je kN (je kNm).
        anzeige = einheit.faktor
        waende = modell.waende
        kraefte = sw.wandkraefte(modell, v)
        traegt = [r.V_Rd / kraft if kraft > 0.0 else math.inf
                  for r, kraft in zip(widerstaende, kraefte)]
        zeilen = [[w.name, Mathe(fest(kraft * anzeige / 1e3, 3)), Mathe(f"{r.alpha}"),
                   Mathe(fest(r.V_Rd / 1e3, 1)),
                   Mathe("\\infty" if math.isinf(t) else fest(t / anzeige, 1))]
                  for w, r, kraft, t in zip(waende, widerstaende, kraefte, traegt)]
        p.tabelle(
            kopf=[T("Wand"), Mathe(formeltext((r"V_1\ [\mathrm{kN}\ ", als_text(T("je")),
                                     rf"\ {einheit.latex}]"))),
                  Mathe(r"\alpha\ [{}^{\circ}]"), Mathe(r"V_{Rd}\ [\mathrm{kN}]"),
                  Mathe(rf"V_{{Rd}}/V_1\ [{einheit.latex}]")],
            zeilen=zeilen, ausrichtung="lrrrr", titel=T("{beschriftung}: je Wand",
                                                        beschriftung=beschriftung))
        k = sw.schwaechste(traegt)
        p.wert(self._belegen(ergebnis, kurz, traegt[k]),
               titel=T("{beschriftung}, allein – massgebend {wand}", beschriftung=beschriftung,
                       wand=waende[k].name))
