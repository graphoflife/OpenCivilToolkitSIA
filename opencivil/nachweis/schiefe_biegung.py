"""
opencivil/nachweis/schiefe_biegung.py -- Biegung und Normalkraft am gezeichneten Querschnitt.

VERANTWORTUNG:
Prueft je Lastfall ``(N_Ed, M_y,Ed, M_z,Ed)`` gegen den Bruchzustand des
gezeichneten Querschnitts -- schief, oder auf Wunsch nur um y.

WOGEGEN NACHGEWIESEN WIRD:
Bei der Platte gegen eine Handrechnung, die sich mit wenigen Zeilen
nachvollziehen laesst. Fuer ein beliebiges Polygon gibt es keine solche:
nachgewiesen wird darum gegen den Dehnungsfaecher selbst
(:mod:`opencivil.querschnitt.interaktion`). Was in der Herleitung steht, ist
nicht die Suche, sondern ihre **Probe**: die gefundene Dehnungsebene, die
Kraefte jedes Teils mit ihrem Angriffspunkt, und die drei Summen ``N``,
``M_y`` und ``M_z``. Wer nachrechnen will, rechnet diese Summen -- das geht
von Hand. Dasselbe Vorgehen wie beim Loeser der Platte.

DER MASSSTAB:
Normalkraft fest, Richtung des Moments fest: ``α_eff = M_Rd / M_Ed`` in der
Richtung von ``(M_y,Ed, M_z,Ed)``. Ohne Moment ``N_Rd / N_Ed``.

LAENGSZUGKRAFT:
Ist sie zugeschaltet, kommt das, was das Druckfeld der Schubwaende in
Laengsrichtung braucht, zu N und den Momenten dazu -- siehe
:mod:`opencivil.querschnitt.schubwaende`. Die Werte liefert der Nachweis der
Schubwaende; dieser hier liest sie ueber das Rechenwerk.

VORZEICHEN:
N > 0 Zug; M_y > 0 zieht unten, M_z > 0 links.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, Fallausgang, Nachweis, NachweisUrteil, Vergleich, grade_je_fall,
)
from opencivil.core.einheiten import KN, Groesse, fest
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import WertDef
from opencivil.nachweis.lastfallnachweis import ansatz_erfuellungsgrad
from opencivil.querschnitt.analyse import Lastfall, Querschnittsanalyse
from opencivil.querschnitt.bewehrungselemente import Bewehrungselement
from opencivil.querschnitt.interaktion import Bruchpunkt, Kraftanteil, Querschnitt
from opencivil.querschnitt.spannglieder import DEHNUNG_AM_GLIED

#: Ab welchem Moment ein Lastfall als Biegung gilt, in Nm. Darunter ist es
#: reine Normalkraft -- eine Richtung des Moments gibt es dann nicht.
KEIN_MOMENT = 1e-6


@dataclass
class Fallergebnis(Fallausgang):
    """Was ein Lastfall ergab -- fuer die Diagramme nach dem Lauf."""

    fall: Lastfall
    N: float
    M_y: float
    M_z: float
    """Die Einwirkung, wie nachgewiesen -- mit Laengszugkraft, wo zugeschaltet."""

    punkt: Optional[Bruchpunkt]

    ohne_bruch: str = ""
    """
    Warum es keinen Bruchzustand gibt, wo es keinen gibt -- das Diagramm
    zeigt den Satz an seiner Stelle. Bis 2026-11-19 fehlte dort die Karte
    ohne ein Wort.
    """


#: Warum ein Lastfall keinen Bruchzustand hat -- dieselben Saetze in
#: Herleitung, Zusammenfassung und Diagramm; ohne Einwirkung der Satz aller
#: Nachweise (:data:`~opencivil.core.nachweis.OHNE_EINWIRKUNG`).
OHNE_MOMENT = (T("Ohne Moment gibt es keinen Bruchzustand im Schnitt: nachgewiesen wird die "
                 "Normalkraft gegen die gleichmässige Dehnung."))
JENSEITS = (T("Die Normalkraft liegt jenseits dessen, was der Querschnitt gleichmässig gedehnt "
              "aufnimmt – es gibt keinen Bruchzustand mit diesem N."))


@dataclass
class Bruchbefund:
    """
    Was der Nachweis im Lauf fand: den Querschnitt mit seinen
    Bruchzustaenden -- das Interaktionsdiagramm schneidet ihn -- und je
    Lastfall das Ergebnis.
    """

    querschnitt: Querschnitt
    ergebnisse: List[Fallergebnis] = field(default_factory=list)


def protokoll_dehnungsebene(p: Protokoll) -> None:
    """
    Die Ebene, schraeg, und was sie an Kraeften erzeugt -- fuer jeden
    Nachweis, der am gezeichneten Querschnitt eine Ebene sucht.
    """
    p.erklaerung(
        T("Der Querschnitt bleibt eben (Bernoulli). Die Dehnung hängt nur vom Abstand v in "
          "Zugrichtung n ab, gemessen ab dem Schwerpunkt; die Nulllinie steht senkrecht zu n und "
          "darf schräg liegen. Zu jeder Dehnungsebene ergeben sich N, M_y und M_z durch "
          "Integration über die Fläche – als Summe über Streifen quer zu n, deren Grenzen auf "
          "jede Polygonecke fallen, und Stab für Stab."))
    p.ansatz(
        r"\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad "
        r"v = n_y (y - y_S) + n_z (z - z_S) \qquad "
        r"N = \int_A \sigma\,\mathrm{d}A \qquad "
        r"M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad "
        r"M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A",
        titel=T("Dehnungsebene und innere Kräfte"), referenz="SIA 262:2025, 4.3.2.3")


class SchiefeBiegung(Nachweis):
    """Biegung und Normalkraft, je Lastfall gegen den Dehnungsfaecher."""

    #: In der Formelsammlung ein eigenes Thema: gerechnet wird anders als
    #: bei der Platte, gegen den Dehnungsfaecher statt gegen eine Handrechnung.
    #: In der Zusammenfassung heisst er wie dort.
    THEMA = T("Schiefe Biegung")
    LANGNAME = T("Biegung und Normalkraft")
    ART = "M-N"

    def __init__(self, analyse: Querschnittsanalyse, lastfaelle: Sequence[Lastfall],
                 *, laengszug=None) -> None:
        self.analyse = analyse
        self.lastfaelle = list(lastfaelle)
        self.laengszug = laengszug
        """Der Nachweis der Schubwaende, wenn die Laengszugkraft zaehlt."""

        basis = f"{analyse.id}.nachweis.mn"
        self.d_ausnutzung = grade_je_fall(basis, self.lastfaelle, "eff",
                                          T("Erfüllungsgrad Biegung und Normalkraft"),
                                          "SIA 262:2025, 4.3.2.3")
        self.d_eckwerte = {
            "N_Rd_zug": WertDef(f"{basis}.N_Rd_zug", "N_{Rd}^{+}", KN,
                                T("Grösste aufnehmbare Zugkraft"), stellen=1),
            "N_Rd_druck": WertDef(f"{basis}.N_Rd_druck", "N_{Rd}^{-}", KN,
                                  T("Grösste aufnehmbare Druckkraft"), stellen=1),
        }
        bezuege = list(analyse.grundbezuege())
        if laengszug is not None:
            for f in self.lastfaelle:
                for teil, d in laengszug.d_laengszug[f.name].items():
                    bezuege.append(Eingabebezug(f"d{teil}_{f.kennung}", d.id))
        super().__init__(
            basis,
            ausgaben=list(self.d_ausnutzung.values()) + list(self.d_eckwerte.values()),
            bezuege=bezuege,
            titel=T("Biegung und Normalkraft – {analyse.name}", analyse=analyse),
            referenz="SIA 262:2025, 4.3.2.3",
            abschnitt=analyse.abschnitt,
        )

    # -- Pruefen ----------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        q, herkunft = self.analyse.interaktion(e)
        befund = Bruchbefund(q)
        self._protokoll_ansatz(p, e, q)

        zug, druck = q.normalkraft_grenzen()
        werte = Zwischenwerte(self.id)
        p.tabelle(kopf=[T("Grenze"), T("Wert")], zeilen=[
            [T("reiner Zug, gleichmässig"), Mathe(f"N_{{Rd}}^{{+}} = {zug / 1e3:.1f}\\,\\mathrm{{kN}}")],
            [T("reiner Druck, gleichmässig"), Mathe(f"N_{{Rd}}^{{-}} = {druck / 1e3:.1f}\\,\\mathrm{{kN}}")],
        ], titel=T("Reine Normalkraft"), ausrichtung="lr")
        ergebnis = {
            self.d_eckwerte["N_Rd_zug"].id: Groesse.aus_si(zug, KN),
            self.d_eckwerte["N_Rd_druck"].id: Groesse.aus_si(druck, KN),
        }

        urteile: List[NachweisUrteil] = []
        for fall in self.lastfaelle:
            with p.fall(fall.name):
                urteil, erg = self._ein_fall(p, e, q, herkunft, fall, zug, druck)
            befund.ergebnisse.append(erg)
            if urteil is not None:
                urteile.append(urteil)
        return Ausfuehrung(ergebnis, urteile, befund)

    def _einwirkung(self, e: Eingaben, fall: Lastfall) -> Tuple[float, float, float]:
        """Die Einwirkung, wie nachgewiesen: mit der Laengszugkraft, wo sie zaehlt."""
        N, M_y, M_z = fall.N, fall.M_y, fall.M_z
        if self.laengszug is not None:
            N += e.g(f"dN_{fall.kennung}").si
            M_y += e.g(f"dM_y_{fall.kennung}").si
            M_z += e.g(f"dM_z_{fall.kennung}").si
        return (N, *self.analyse.biegung.wirkt(M_y, M_z))

    def _ein_fall(self, p: Protokoll, e: Eingaben, q: Querschnitt,
                  herkunft: Sequence[Bewehrungselement],
                  fall: Lastfall, zug: float, druck: float
                  ) -> Tuple[Optional[NachweisUrteil], Fallergebnis]:
        werte = Zwischenwerte(f"{self.id}.{fall.kennung}")
        d_grad = self.d_ausnutzung[fall.name]
        N, M_y, M_z = self._einwirkung(e, fall)
        p.titel(fall.name, ebene=3)
        self._protokoll_einwirkung(p, e, werte, fall, N, M_y, M_z)

        biegung = self.analyse.biegung
        moment = biegung.betrag(M_y, M_z)
        N_Ed = werte.kraft("N_Ed_wirk", "N_{Ed}", N)

        # -- Ohne Moment: reine Normalkraft ---------------------------------
        if moment <= KEIN_MOMENT:
            if N == 0.0:
                # In der Zusammenfassung mit dem Satz, wie beim Knicken ohne
                # Druck -- bis 2026-11-19 fehlte der Fall dort still.
                p.text(OHNE_EINWIRKUNG)
                return (self.urteil(d_grad, fall.name, UNBESCHRAENKT, OHNE_EINWIRKUNG),
                        Fallergebnis(fall, N, M_y, M_z, None, ausgang=UNBESCHRAENKT,
                                     ohne_bruch=OHNE_EINWIRKUNG))
            grenze = zug if N > 0 else druck
            v = Vergleich(N_Ed, werte.kraft("N_Rd", "N_{Rd}^{+}" if N > 0 else "N_{Rd}^{-}",
                                            grenze))
            v.zeile(p, d_grad)
            return (self.urteil(d_grad, fall.name, v,
                                T("Reine Normalkraft: gegen die gleichmässige Dehnung.")),
                    Fallergebnis(fall, N, M_y, M_z, None, ausgang=v, ohne_bruch=OHNE_MOMENT))

        M_Ed = werte.moment("M_Ed", "M_{Ed}", moment)

        # -- Jenseits der reinen Normalkraft: kein Bruchzustand -------------
        if N > zug or N < druck:
            grenze = zug if N > 0 else druck
            p.text(JENSEITS)
            v = Vergleich(N_Ed, werte.kraft("N_Rd", "N_{Rd}^{+}" if N > 0 else "N_{Rd}^{-}",
                                            grenze))
            v.zeile(p, d_grad)
            return (self.urteil(d_grad, fall.name, v,
                                T("N_Ed jenseits der reinen Normalkraft-Tragfähigkeit.")),
                    Fallergebnis(fall, N, M_y, M_z, None, ausgang=v, ohne_bruch=JENSEITS))

        # -- Der Bruchzustand -------------------------------------------------
        punkt = biegung.bruchpunkt(q, N, M_y, M_z)
        M_Rd_si = biegung.betrag(punkt.M_y, punkt.M_z)
        self._protokoll_bruchzustand(p, werte, q, punkt, herkunft)

        M_Rd = werte.moment("M_Rd", "M_{Rd}", M_Rd_si)
        if biegung.einachsig:
            # Nur sagen, was zutrifft: beim symmetrischen Querschnitt entsteht
            # gar kein M_z, das man uebergehen koennte.
            if abs(punkt.M_z) > 1e-3 * max(M_Rd_si, 1.0):
                p.text(T("Einachsig: nachgewiesen wird M_y. Das M_z = {punkt_m_z:.1f} kNm, das "
                         "der unsymmetrische Querschnitt dabei weckt, wird übergangen.",
                         punkt_m_z=punkt.M_z / 1000.0))
        else:
            p.formel(M_Rd, r"\sqrt{@My^{2} + @Mz^{2}}",
                     {"My": werte.moment("M_y_Rd", "M_{y,Rd}", punkt.M_y),
                      "Mz": werte.moment("M_z_Rd", "M_{z,Rd}", punkt.M_z)},
                     titel=T("Widerstand in der Richtung der Einwirkung"))
        v = Vergleich(M_Ed, M_Rd)
        v.zeile(p, d_grad)
        return (self.urteil(d_grad, fall.name, v,
                            T("Bei N_Ed = {n:.1f} kN, in der Richtung des Moments.", n=N / 1000.0)),
                Fallergebnis(fall, N, M_y, M_z, punkt, ausgang=v))

    # -- Mitschrift ----------------------------------------------------------------

    def _protokoll_ansatz(self, p: Protokoll, e: Eingaben, q: Querschnitt) -> None:
        protokoll_dehnungsebene(p)
        p.erklaerung(
            T("Der Bruchzustand: jede Dehnungsebene, bei der ein Werkstoff an seiner Grenze steht"
              " und keiner darüber. Der Beton wird an seinem gedrücktesten Punkt bis -ε_c2d "
              "gestaucht, ganz gedrückt am C-Punkt bis -ε_c1d; die Bewehrung bis ±ε_ud. Gesucht "
              "wird die Ebene mit N = N_Ed, deren Moment in die Richtung der Einwirkung zeigt. "
              "Nachgewiesen wird nicht die Suche, sondern ihre Probe: die Kräfte jedes Teils und "
              "ihre Summen."))
        ansatz_erfuellungsgrad(p)
        self.analyse.werkstoffe_protokollieren(p, e, self.id)

    def _protokoll_einwirkung(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte,
                              fall: Lastfall, N: float, M_y: float, M_z: float) -> None:
        # Je Moment, das zaehlt, eine Zeile -- einachsig nur M_y.
        momente = self.analyse.biegung.momente
        zeilen = [["N_Ed", Mathe(fest(fall.N / 1e3, 1)), "kN"]]
        zeilen += [[f"M_{a},Ed", Mathe(fest(m / 1e3, 1)), "kNm"]
                   for a, m in momente(fall.M_y, fall.M_z)]
        if self.laengszug is not None:
            dN = e.g(f"dN_{fall.kennung}").si
            dM = [e.g(f"dM_{a}_{fall.kennung}").si for a in ("y", "z")]
            zeilen.append([T("ΔN aus Querkraft und Torsion"), Mathe(fest(dN / 1e3, 1)), "kN"])
            zeilen += [[f"ΔM_{a}", Mathe(fest(m / 1e3, 1)), "kNm"] for a, m in momente(*dM)]
            zeilen.append([T("N (nachgewiesen)"), Mathe(fest(N / 1e3, 1)), "kN"])
            zeilen += [[T("M_{a} (nachgewiesen)", a=a), Mathe(fest(m / 1e3, 1)), "kNm"]
                       for a, m in momente(M_y, M_z)]
        p.tabelle(kopf=[T("Einwirkung"), T("Wert"), ""], zeilen=zeilen,
                  titel=T("Einwirkung"), ausrichtung="lrl")
        if self.laengszug is not None and self.sammlung is not None and fall.name in self.sammlung.namen:
            p.text(T("ΔN und ΔM rechnet «Querkraft und Torsion» für diesen Lastfall; hergeleitet "
                     "steht dort nur der massgebende."))

    def _protokoll_bruchzustand(self, p: Protokoll, werte: Zwischenwerte, q: Querschnitt,
                                punkt: Bruchpunkt, herkunft: Sequence[Bewehrungselement]) -> None:
        n = punkt.zugrichtung
        richtung = math.degrees(math.atan2(n[1], n[0]))
        if punkt.chi > 0.0:
            nulllinie = -punkt.eps_m / punkt.chi * 1e3
            lage = (T("Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der "
                      "Zugseite des Schwerpunkts.", abstand=abs(nulllinie)) if nulllinie > 0 else
                    T("Die Nulllinie steht senkrecht zur Zugrichtung, {abstand:.1f} mm auf der "
                      "Druckseite des Schwerpunkts.", abstand=abs(nulllinie)))
        else:
            lage = T("Die Dehnung ist gleichmässig – keine Nulllinie.")
        p.text(T("Bruchzustand: Zugrichtung n = ({n[0]:.3f}; {n[1]:.3f}), {richtung:.1f}° gegen "
                 "die y-Achse. {lage}", n=n, richtung=richtung, lage=lage))
        p.tabelle(kopf=[Mathe(r"\varepsilon_0\ [\text{‰}]"), Mathe(r"\kappa\ [\mathrm{1/m}]")],
                  zeilen=[[Mathe(fest(punkt.eps_m * 1e3, 3)), Mathe(fest(punkt.chi, 5))]],
                  titel=T("Dehnungsebene"), ausrichtung="rr")

        anteile = q.anteile(punkt)
        zeilen = []
        beton = [a for a in anteile[:len(anteile) - len(q.bewehrung)] if a.N != 0.0]
        for a in beton:
            zeilen.append([a.name, Mathe(fest(a.N / 1e3, 1)), Mathe(fest(a.y * 1e3, 1)),
                           Mathe(fest(a.z * 1e3, 1)), "–", "–"])
        staebe = anteile[len(anteile) - len(q.bewehrung):]
        gruppen: Dict[str, List[Kraftanteil]] = {}
        for gruppe, a in zip(herkunft, staebe):
            gruppen.setdefault(gruppe.name, []).append(a)
        for name, teile in gruppen.items():
            F = sum(a.N for a in teile)
            if F != 0.0:
                y = sum(a.N * a.y for a in teile) / F
                z = sum(a.N * a.z for a in teile) / F
            else:
                y = sum(a.y for a in teile) / len(teile)
                z = sum(a.z for a in teile) / len(teile)
            eps = [a.eps for a in teile]
            sig = [a.sigma for a in teile]
            spanne = lambda werte_, f: (f"{f(werte_[0])}" if len(werte_) == 1 or
                                        abs(max(werte_) - min(werte_)) < 1e-12
                                        else f"{f(min(werte_))} \\ldots {f(max(werte_))}")
            zeilen.append([name, Mathe(fest(F / 1e3, 1)), Mathe(fest(y * 1e3, 1)),
                           Mathe(fest(z * 1e3, 1)),
                           Mathe(spanne(eps, lambda x: fest(x * 1e3, 2))),
                           Mathe(spanne(sig, lambda x: fest(x / 1e6, 0)))])
        p.tabelle(
            kopf=[T("Teil"), Mathe(r"F\ [\mathrm{kN}]"), Mathe(r"y\ [\mathrm{mm}]"),
                  Mathe(r"z\ [\mathrm{mm}]"), Mathe(r"\varepsilon\ [\text{‰}]"),
                  Mathe(r"\sigma\ [\mathrm{N/mm^2}]")],
            zeilen=zeilen, ausrichtung="lrrrrr",
            titel=T("Kräfte im Bruchzustand – Beton als Resultierende, Bewehrung je Element"))
        if self.analyse.spannglieder:
            p.text(DEHNUNG_AM_GLIED)
        y_S, z_S = q.bezug
        p.formel(werte.kraft("N_int", "N_{Rd}", sum(a.N for a in anteile)), r"\sum F_i", {},
                 titel=T("Probe: Normalkraft"))
        # Je Moment, das zaehlt, seine Probe: um y mit den Abstaenden in z, um z mit denen in y.
        M_int = (sum(-a.N * (a.z - z_S) for a in anteile),
                 sum(-a.N * (a.y - y_S) for a in anteile))
        for achse, M in self.analyse.biegung.momente(*M_int):
            quer = "z" if achse == "y" else "y"
            p.formel(werte.moment(f"M_{achse}_int", f"M_{{{achse},Rd}}", M),
                     rf"-\sum F_i \cdot ({quer}_i - {quer}_S)", {},
                     titel=T("Probe: Moment um {achse}", achse=achse))
