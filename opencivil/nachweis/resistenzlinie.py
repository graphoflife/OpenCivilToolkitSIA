"""
opencivil/nachweis/resistenzlinie.py -- die Linie, gegen die der M-N-Nachweis haelt.

VERANTWORTUNG:
Eine Schnittstelle fuer beide Arten Resistenzlinie, damit der Nachweis und
alles, was an ihm mitliest -- Querkraft, sproedes Versagen, Knicken --, nicht
fragen muss, welche er vor sich hat:

* :class:`Handlinie` -- das Polygon der Handrechnung
  (:mod:`opencivil.nachweis.handrechnung`): wenige Eckpunkte, dazwischen
  geradlinig interpoliert. Jede Zahl laesst sich von Hand nachrechnen.
* :class:`Ebenenlinie` -- der Rand des Dehnungsfaechers, mit dem
  Spannungsblock oder der Parabel, die gedrueckte Bewehrung eingeschlossen:
  der Faecher der Interaktion
  (:meth:`~opencivil.querschnitt.interaktion.Querschnitt.faecherebenen`),
  fuer Zug unten und Zug oben, an der Platte als Rechteck mit Staeben
  (:meth:`~opencivil.nachweis.rechenwahl.Gesetze.querschnitt`). Ihr Polygon
  dient zum Zeichnen und zum Eingrenzen. Den Widerstand bei einer
  Normalkraft (oder einem Moment) sucht sie auf dem Faecher selbst, zwischen
  den beiden Ebenen, die ihn einschliessen -- nicht auf der Sehne
  dazwischen. So haengt keine Zahl im Bericht an der Schrittweite der
  Zeichnung. Bis 2026-11-20 fuhr sie einen eigenen Faecher ab, mit eigenen
  Grenzen und Fasern.

DIE SCHNITTSTELLE:
    innerhalb(N, M)              ob ein Punkt drin liegt
    kante(achse, fest, positiv)  der aeusserste Schnitt, mit Stuetzpunkten
    moment_bei(N, positiv)       der Momentenwiderstand bei einer Normalkraft
    eckwerte()                   N und M an den Spitzen, M bei N = 0
    protokoll_treffer(...)       wie ein Widerstand gefunden wurde

WIE EIN WIDERSTAND DER EBENENLINIE IN DIE HERLEITUNG KOMMT:
Nicht die Suche, sondern ihre Probe -- wie bei der Querschnittsanalyse: die
gefundene Ebene, die Kraft jedes Teils und die Summen. Das laesst sich mit
dem Taschenrechner nachpruefen, die Suche nicht.

VORZEICHEN:
    N > 0   Zug
    M > 0   Zug an der Unterseite
Bezugsachse fuer M ist die halbe Querschnittshoehe.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import Groesse
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, aufgezaehlt
from opencivil.core.suche import illinois
from opencivil.core.wert import Wert
from opencivil.nachweis import linie as geo
from opencivil.nachweis.querschnittsloeser import Stahllage, protokoll_wirksamer_modul
from opencivil.nachweis.rechenwahl import protokoll_gesetze, staehle
from opencivil.querschnitt.gesetzwahl import Rechenart, Rechenwahl
from opencivil.querschnitt.interaktion import Querschnitt
from opencivil.querschnitt.zugseite import Zugseite

#: Schritte je Abschnitt des Faechers der :class:`Ebenenlinie`. Die Linie nahe
#: dem reinen Druck laeuft schnell und waere mit weniger sichtbar eckig. Die
#: Zahlen im Bericht haengen nicht daran: die Linie sucht jeden Widerstand
#: zwischen zwei Schritten genau.
SCHRITTE = 80

#: Schritte fuer die Bewehrungssuche, die kein Diagramm zeichnet. Ihre Zahlen
#: sind dieselben (auf 1e-9): die Linie sucht jeden Widerstand und jede Spitze
#: zwischen zwei Schritten genau, der Faecher grenzt nur ein. Ein Viertel der
#: Ebenen, ein Viertel der Zeit.
SCHRITTE_SUCHE = 20

#: Ab welchem Abstand eine Dehnung nicht mehr auf ihrer Grenze liegt. Die
#: gefundene Ebene haelt ihren Drehpunkt bis auf Rundung (1e-18); was naeher
#: als dies an einer Grenze liegt, liegt auf ihr.
AUF_DER_GRENZE = 1e-12

#: Schritte des Goldenen Schnitts, der eine Spitze der Linie zwischen zwei
#: Ebenen sucht: das Fenster schrumpft auf 1e-6 einer Schrittweite. An der
#: Spitze ist die Linie flach -- der Fehler im Wert ist das Quadrat davon.
GOLDSCHRITTE = 30


@dataclass(frozen=True)
class Linienpunkt:
    """Ein Punkt der :class:`Ebenenlinie` samt der Dehnungsebene, die ihn erzeugt."""

    N: float
    """Normalkraft in N (Zug positiv)."""

    M: float
    """Moment in Nm (Zug unten positiv)."""

    eps_oben: float
    eps_unten: float


@dataclass(frozen=True)
class Treffer:
    """Wo eine Gerade ``achse.gegen = fest`` die Linie aeusserst trifft."""

    wert: float
    """Der Wert auf der gesuchten Achse, in SI."""

    a: Any
    b: Any
    """Die Stuetzpunkte des Polygons, zwischen denen er liegt."""

    eps_oben: Optional[float] = None
    eps_unten: Optional[float] = None
    """Die Dehnungsebene dort -- nur bei der Ebenenlinie, die ihn genau sucht."""


class Widerstandslinie:
    """Was der M-N-Nachweis von einer Resistenzlinie braucht -- siehe Dateikopf."""

    wahl: Rechenwahl
    punkte: List[Any]

    @property
    def beschriftung(self) -> str:
        return self.wahl.beschriftung()

    def innerhalb(self, N: float, M: float) -> bool:
        raise NotImplementedError

    def kante(self, achse: geo.Achse, fest: float, positiv: bool) -> Optional[Treffer]:
        raise NotImplementedError

    def moment_bei(self, N: float, positiv: bool) -> Optional[float]:
        """
        Der Momentenwiderstand bei dieser Normalkraft, als Betrag -- ``None``,
        wenn sie ausserhalb der Linie liegt.
        """
        treffer = self.kante(geo.MOMENT, N, positiv=positiv)
        return None if treffer is None else abs(treffer.wert)

    def eckwerte(self) -> Dict[str, float]:
        raise NotImplementedError

    def protokoll_treffer(self, p: Protokoll, treffer: Treffer, *, achse: geo.Achse,
                          fest: float, basis: str, titel: str = "", index: str = "Ed",
                          ergebnis: Optional[Wert] = None) -> None:
        """
        Wie der Widerstand gefunden wurde. ``ergebnis`` ist der Wert, unter dem
        er weitergeht -- etwa eine Kennzahl der Platte; ohne ihn heisst er
        schlicht ``N_Rd`` oder ``M_Rd``. ``index`` steht an der festgehaltenen
        Groesse: ``Ed``, mit der Laengszugkraft der Buegel ``Ed,V``.
        """
        raise NotImplementedError


def _eckwerte(extrem: Callable[[geo.Achse, bool], float],
              bei_null: Sequence[float]) -> Dict[str, float]:
    """
    Die Eckwerte, in SI -- bei beiden Linien in derselben Gestalt.
    ``extrem(achse, positiv)`` ist der groesste (oder kleinste) Wert der
    Linie auf einer Achse.
    """
    return {
        "N_Rd_zug": extrem(geo.NORMALKRAFT, True),
        "N_Rd_druck": extrem(geo.NORMALKRAFT, False),
        "M_Rd_max": extrem(geo.MOMENT, True),
        "M_Rd_min": extrem(geo.MOMENT, False),
        "M_Rd_N0_pos": max([m for m in bei_null if m >= 0] or [0.0]),
        "M_Rd_N0_neg": min([m for m in bei_null if m <= 0] or [0.0]),
    }


# ===========================================================================
# Handrechnung
# ===========================================================================


class Handlinie(Widerstandslinie):
    """Das Polygon der Handrechnung -- geradlinig zwischen den Eckpunkten."""

    def __init__(self, wahl: Rechenwahl, punkte: Sequence[Any]) -> None:
        self.wahl = wahl
        self.punkte = list(punkte)

    def innerhalb(self, N: float, M: float) -> bool:
        return geo.innerhalb(N, M, self.punkte)

    def kante(self, achse: geo.Achse, fest: float, positiv: bool) -> Optional[Treffer]:
        grob = geo.kante(self.punkte, achse, fest, positiv=positiv)
        return None if grob is None else Treffer(*grob)

    def eckwerte(self) -> Dict[str, float]:
        def extrem(achse: geo.Achse, positiv: bool) -> float:
            werte = [achse.von(pt) for pt in self.punkte]
            return max(werte) if positiv else min(werte)
        return _eckwerte(extrem, geo.schnitte(self.punkte, geo.MOMENT, 0.0))

    def protokoll_treffer(self, p: Protokoll, treffer: Treffer, *, achse: geo.Achse,
                          fest: float, basis: str, titel: str = "", index: str = "Ed",
                          ergebnis: Optional[Wert] = None) -> None:
        """
        Zwischen welchen beiden Eckpunkten geradlinig interpoliert wurde, und
        mit welchem Anteil.

        Ohne diesen Schritt stuende in der Mitschrift eine Zahl, die zwar aus
        nachvollziehbaren Eckpunkten stammt, aber selbst vom Himmel faellt.

        Faellt die festgehaltene Groesse genau auf einen Eckpunkt -- der haeufige
        Fall ``N_Ed = 0``, und ebenso ``M_Ed = 0`` bei reiner Normalkraft --, wird
        nicht interpoliert. Dort stuende sonst ein Bruch mit null im Zaehler, der
        nichts erklaert und nur so aussieht, als waere etwas gerechnet worden.
        """
        a, b = treffer.a, treffer.b
        ziel = achse                     # was gesucht wird
        lauf = ziel.gegen                # was dabei festgehalten bleibt
        e_lauf = lauf.einheit.latex
        e_ziel = ziel.einheit.latex

        # Der Eckpunkt selbst, falls die Einwirkung genau auf ihm liegt. Geprueft
        # wird auch der Zielwert: bei einer Kante laengs der festgehaltenen Achse
        # traefen beide Stuetzpunkte zu, und nur einer davon ist der Widerstand.
        genau = next(
            (q for q in (a, b)
             if _trifft(lauf.von(q), fest) and _trifft(ziel.von(q), treffer.wert)),
            None)

        werte = Zwischenwerte(basis)

        def wert(name: str, symbol: str, si: float, achse: geo.Achse):
            return werte.wert(name, symbol, Groesse.aus_si(si, achse.einheit))

        rd = (ergebnis if ergebnis is not None
              else wert("Rd", f"{ziel.name}_{{{self.wahl.index}}}", treffer.wert, ziel))
        # Eine Seite im Notizbuch, gleich welcher Titel und welcher Fall.
        name = T("Widerstand bei festgehaltenem {lauf.name}_Ed", lauf=lauf)
        if genau is not None:
            # Der Wert, wie die Handrechnung ihn rechnet -- so fuehrt die Zeile
            # zu seiner Formel. N = 0 bei reiner Biegung rechnet keine Zeile.
            punkt = genau.werte.get(ziel.name)
            if punkt is None:
                punkt = wert("P", genau.symbol, ziel.von(genau), ziel)
            p.formel(rd, "@P", {"P": punkt},
                     titel=titel or (T("Widerstand bei {lauf.name}_{index} = {_k_fest} "
                                       "{lauf.einheit.beschriftung} – ein Eckpunkt liegt genau "
                                       "dort", lauf=lauf, index=index, _k_fest=_k(fest))), name=name)
            return

        p.formel(
            rd, r"@x_1 + \frac{@y_Ed - @y_1}{@y_2 - @y_1} \cdot \left(@x_2 - @x_1\right)",
            {"x_1": wert("x_1", f"{ziel.name}_1", ziel.von(a), ziel),
             "x_2": wert("x_2", f"{ziel.name}_2", ziel.von(b), ziel),
             "y_1": wert("y_1", f"{lauf.name}_1", lauf.von(a), lauf),
             "y_2": wert("y_2", f"{lauf.name}_2", lauf.von(b), lauf),
             "y_Ed": wert("y_Ed", f"{lauf.name}_{{{index}}}", fest, lauf)},
            titel=titel or (T("Widerstand bei festgehaltenem {lauf.name}_{index} = {_k_fest} "
                              "{lauf.einheit.beschriftung}", lauf=lauf, index=index,
                              _k_fest=_k(fest))),
            name=name,
        )
        p.tabelle(
            kopf=[T("Punkt"), Mathe(rf"{lauf.name}\ [{e_lauf}]"),
                  Mathe(rf"{ziel.name}\ [{e_ziel}]")],
            zeilen=[
                [Mathe(q.symbol), Mathe(_k(lauf.von(q))), Mathe(_k(ziel.von(q)))]
                for q in (a, b)
            ],
            titel=T("Stützpunkte der Interpolation"),
            ausrichtung="lrr",
        )


# ===========================================================================
# Dehnungsebenen
# ===========================================================================


class Ebenenlinie(Widerstandslinie):
    """
    Der Rand des Dehnungsfaechers -- genau nachgeschaerft, siehe Dateikopf.

    ``querschnitt`` ist die Platte als Querschnitt der Interaktion
    (:meth:`~opencivil.nachweis.rechenwahl.Gesetze.querschnitt`), ``lagen``
    ihre Lagen in der Reihenfolge ihrer Staebe. Gerechnet wird in der
    Zugrichtung nach unten: die Ebenen mit Zug oben sind dort die mit
    negativer Kruemmung. Der Stahl faellt jenseits von ``eps_ud`` erst nach
    einer Rundung auf null
    (:data:`~opencivil.querschnitt.werkstoffgesetz.RUNDUNG`): die unterste
    Lage liegt im Faecher genau auf dieser Grenze.
    """

    def __init__(self, wahl: Rechenwahl, *, querschnitt: Querschnitt,
                 lagen: Sequence[Stahllage], schritte: int = SCHRITTE) -> None:
        if wahl.art not in (Rechenart.BLOCK, Rechenart.PARABEL):
            raise ValueError(T("Eine Linie aus Dehnungsebenen gibt es mit Block oder Parabel, "
                               "nicht mit «{wahl.art.beschriftung}».", wahl=wahl))
        self.wahl = wahl
        self.lagen = list(lagen)
        self.schritte = schritte
        self.streifen = querschnitt.streifen
        r = querschnitt.richtung(Zugseite.UNTEN.psi)
        self.querschnitt = r.fasern
        self.grenzen = r.grenzen.grenzen
        self.oben, unten = r.beton
        self.h = unten - self.oben
        self.staehle = [s.gesetz for s in r.fasern.staebe]
        ebenen = (querschnitt.faecherebenen(Zugseite.UNTEN.psi, schritte)
                  + [(eps_m, -chi) for eps_m, chi
                     in reversed(querschnitt.faecherebenen(Zugseite.OBEN.psi, schritte))])
        self.punkte: List[Linienpunkt] = geo.ohne_wiederholungen([
            Linienpunkt(*self.kraefte(eps_oben, eps_unten), eps_oben=eps_oben,
                        eps_unten=eps_unten)
            for eps_oben, eps_unten in ((eps_m + chi * self.oben, eps_m + chi * unten)
                                        for eps_m, chi in ebenen)])
        #: Je Achse die groesste Zahl darauf -- der Massstab, an dem die Suche
        #: «genau genug» misst.
        self._massstab = {achse.name: max(abs(achse.von(q)) for q in self.punkte) or 1.0
                          for achse in (geo.MOMENT, geo.NORMALKRAFT)}
        self._kanten: Dict[Tuple[str, float, bool], Optional[Treffer]] = {}

    def kraefte(self, eps_oben: float, eps_unten: float) -> Tuple[float, float]:
        """N und M der Ebene durch ``eps_oben`` und ``eps_unten`` -- um die halbe Hoehe."""
        chi = (eps_unten - eps_oben) / self.h
        k = self.querschnitt.kraefte(eps_oben - chi * self.oben, chi)
        return k.N, k.M

    def kante(self, achse: geo.Achse, fest: float, positiv: bool) -> Optional[Treffer]:
        """
        Der aeusserste Schnitt, auf dem Faecher gesucht: zwischen den beiden
        Ebenen, deren Punkte ihn einschliessen. Zwei benachbarte Punkte liegen
        im selben Abschnitt des Faechers, und dort ist jede Ebene dazwischen
        selbst eine des Faechers -- die Suche bleibt auf dem Rand.

        Einmal je Frage gerechnet: das Urteil, der Grad und der Widerstand
        bei N_Ed fragen dieselbe Kante.
        """
        schluessel = (achse.name, fest, positiv)
        if schluessel not in self._kanten:
            self._kanten[schluessel] = self._kante(achse, fest, positiv)
        return self._kanten[schluessel]

    def _kante(self, achse: geo.Achse, fest: float, positiv: bool) -> Optional[Treffer]:
        grob = geo.kante(self.punkte, achse, fest, positiv=positiv)
        if grob is None:
            return None
        _, a, b = grob
        if a is b:
            # Ein Eckpunkt liegt genau auf der Geraden: dort ist nichts zu suchen.
            return Treffer(wert=achse.von(a), a=a, b=b,
                           eps_oben=a.eps_oben, eps_unten=a.eps_unten)
        lauf = achse.gegen

        def abweichung(anteil: float):
            eps_oben = a.eps_oben + (b.eps_oben - a.eps_oben) * anteil
            eps_unten = a.eps_unten + (b.eps_unten - a.eps_unten) * anteil
            N, M = self.kraefte(eps_oben, eps_unten)
            stelle = geo.Stelle(N=N, M=M)
            return lauf.von(stelle) - fest, (stelle, eps_oben, eps_unten)

        stelle, eps_oben, eps_unten = illinois(
            abweichung, 0.0, lauf.von(a) - fest, 1.0, lauf.von(b) - fest,
            schranke_x=1e-14, schranke_f=1e-11 * self._massstab[lauf.name])
        return Treffer(wert=achse.von(stelle), a=a, b=b,
                       eps_oben=eps_oben, eps_unten=eps_unten)

    def innerhalb(self, N: float, M: float) -> bool:
        """
        Genau statt am Polygon: bei dieser Normalkraft zwischen dem linken und
        dem rechten Rand. So kann das Urteil nie dem Erfuellungsgrad
        widersprechen, der an denselben Raendern gemessen wird.
        """
        rechts = self.kante(geo.MOMENT, N, positiv=True)
        links = self.kante(geo.MOMENT, N, positiv=False)
        if rechts is None or links is None:
            return False
        return links.wert <= M <= rechts.wert

    def eckwerte(self) -> Dict[str, float]:
        """
        Auch die Spitzen liegen meist zwischen zwei Ebenen -- das groesste
        Moment, und ebenso die groesste Druckkraft: kippt die Ebene ein wenig
        um den Punkt C, fliesst die gedrueckte Bewehrung und traegt mehr als
        beim gleichmaessigen -eps_c1d. Sie werden dort gesucht, wie der
        Widerstand bei N = 0.
        """
        bei_null = [t.wert for t in (self.kante(geo.MOMENT, 0.0, True),
                                     self.kante(geo.MOMENT, 0.0, False)) if t is not None]
        return _eckwerte(self._extrem, bei_null)

    def _extrem(self, achse: geo.Achse, positiv: bool) -> float:
        """
        Der groesste (oder kleinste) Wert auf einer Achse: um den Punkt der
        Linie, der ihn traegt, ueber die Ebenen bis zu seinen beiden
        Nachbarn -- mit dem Goldenen Schnitt.
        """
        vz = 1.0 if positiv else -1.0
        anzahl = len(self.punkte)
        i = max(range(anzahl), key=lambda k: vz * achse.von(self.punkte[k]))
        mitte = self.punkte[i]
        vor, nach = self.punkte[i - 1], self.punkte[(i + 1) % anzahl]
        stelle = 0 if achse is geo.NORMALKRAFT else 1

        def wert(t: float) -> float:
            ziel, s = (vor, -t) if t < 0.0 else (nach, t)
            return vz * self.kraefte(
                mitte.eps_oben + (ziel.eps_oben - mitte.eps_oben) * s,
                mitte.eps_unten + (ziel.eps_unten - mitte.eps_unten) * s)[stelle]

        teil = (math.sqrt(5.0) - 1.0) / 2.0
        unten, oben = -1.0, 1.0
        c, d = oben - teil * (oben - unten), unten + teil * (oben - unten)
        fc, fd = wert(c), wert(d)
        for _ in range(GOLDSCHRITTE):
            if fc > fd:
                oben, d, fd = d, c, fc
                c = oben - teil * (oben - unten)
                fc = wert(c)
            else:
                unten, c, fc = c, d, fd
                d = unten + teil * (oben - unten)
                fd = wert(d)
        return vz * max(fc, fd, vz * achse.von(mitte))

    # -- Herleitung -----------------------------------------------------------

    def erreicht(self, eps_oben: float, eps_unten: float) -> List[str]:
        """Welche Grenzen diese Ebene erreicht -- die, die ihren Bruchzustand bestimmen."""
        chi = (eps_unten - eps_oben) / self.h
        eps_m = eps_oben - chi * self.oben
        namen: List[str] = []
        for grenze in self.grenzen:
            eps = eps_m + chi * grenze.arm
            if ((abs(eps - grenze.eps_min) <= AUF_DER_GRENZE
                 or abs(eps - grenze.eps_max) <= AUF_DER_GRENZE) and grenze.name not in namen):
                namen.append(grenze.name)
        return namen

    def protokoll_ansatz(self, p: Protokoll, e: Eingaben, *, beton, posten, phi: Wert,
                         basis: str) -> None:
        """
        Wie die Linie entsteht -- einmal je Nachweis, vor den Kombinationen.
        Den Titel setzt der Nachweis; ``e`` und ``posten`` sind die der Linie
        (:func:`~opencivil.nachweis.biegung_normalkraft.linienbezuege`).
        """
        wahl = self.wahl
        p.erklaerung(
            T("Der Querschnitt bleibt eben (Bernoulli). Zu jeder Dehnungsebene ergeben sich "
              "Normalkraft und Moment aus den Spannungen über die Höhe; Zug ist positiv, das "
              "Moment bezieht sich auf die halbe Querschnittshöhe. Die Resistenzlinie ist der "
              "Rand aller zulässigen Ebenen: an ihm erreicht der Stahl ε_ud, der Beton am "
              "gedrückten Rand −ε_c2d oder, wenn der ganze Querschnitt gedrückt ist, im Punkt C "
              "−ε_c1d.")
        )
        if wahl.art is Rechenart.PARABEL:
            protokoll_wirksamer_modul(p, e["E_cm"], phi, basis,
                                      titel=T("Wirksamer Modul der Parabel"))
        protokoll_gesetze(p, wahl, e, basis, titel=T("Werkstoffgesetze"), beton=beton, posten=posten)
        p.ansatz(
            r"N = \int_A \sigma\,\mathrm{d}A \qquad "
            r"M = \int_A \sigma \cdot \left(z - \tfrac{h}{2}\right)\,\mathrm{d}A",
            titel=T("Schnittgrössen aus der Spannungsverteilung"), referenz="SIA 262:2025, 4.3.2.3",
        )
        mittel = T(", jede mit ihrer mittleren Spannung") if wahl.art.mit_block else ""
        p.erklaerung(
            T("Der Beton ist in {self.streifen} Fasern über die Höhe geteilt{mittel}, die "
              "Bewehrung zählt Lage für Lage, und an ihrer Stelle zählt der Stahl statt des "
              "Betons – auch die gedrückte Bewehrung wirkt mit. Den Widerstand bei einer "
              "Einwirkung sucht die Rechnung auf dem Rand selbst, zwischen zwei benachbarten "
              "Ebenen; was dort gilt, zeigt bei jeder Kombination die Probe.",
              self=self, mittel=mittel)
        )
        # Rechnen alle Staehle im selben Wertesatz, steht sein Zeichen im
        # Kopf -- sonst schlicht die Fliessgrenze, wie in der Handrechnung.
        zeichen = {wahl.satz(stahl).stahl_zeichen for stahl in staehle(posten)}
        f_y = zeichen.pop() if len(zeichen) == 1 else "f_y"
        p.tabelle(
            kopf=[T("Lage"), Mathe(r"a_s\ [\mathrm{mm}^2]"), Mathe(r"z\ [\mathrm{mm}]"),
                  Mathe(rf"{f_y}\ [\mathrm{{N/mm^2}}]")],
            zeilen=[[l.text, Mathe(f"{l.a_s * 1e6:.0f}"), Mathe(f"{l.z * 1e3:.1f}"),
                     Mathe(f"{l.stahl.f_yd / 1e6:.0f}")]
                    for l in self.lagen],
            titel=T("Berücksichtigte Bewehrungslagen"),
            ausrichtung="lrrr",
        )

    def protokoll_treffer(self, p: Protokoll, treffer: Treffer, *, achse: geo.Achse,
                          fest: float, basis: str, titel: str = "", index: str = "Ed",
                          ergebnis: Optional[Wert] = None) -> None:
        """
        Die Probe des Bruchzustands, an dem der Widerstand liegt: die Ebene,
        die Kraft jedes Teils, die Summen -- und welche Grenze ihn bestimmt.

        Der Stahl mit seiner vollen Spannung, ``F = sigma_s · A_s``; der Beton
        als Resultierende ohne die Flaeche, die der Stahl einnimmt. So ist
        jede Zeile fuer sich nachzurechnen, und die Summe ist die der Fasern.
        """
        lauf = achse.gegen
        werte = Zwischenwerte(basis)
        eps_oben = werte.dehnung("eps_oben", r"\varepsilon_{oben}", treffer.eps_oben, stellen=3)
        eps_unten = werte.dehnung("eps_unten", r"\varepsilon_{unten}", treffer.eps_unten,
                                  stellen=3)
        p.gleichung(rf"{eps_oben.symbol} = {eps_oben.zahl_latex()} \qquad "
                    rf"{eps_unten.symbol} = {eps_unten.zahl_latex()}",
                    titel=titel or (T("Bruchzustand bei {lauf.name}_{index} = {_k_fest} "
                                      "{lauf.einheit.beschriftung} – die Dehnungsebene",
                                      lauf=lauf, index=index, _k_fest=_k(fest))))

        chi = (treffer.eps_unten - treffer.eps_oben) / self.h
        N, M = self.kraefte(treffer.eps_oben, treffer.eps_unten)
        stahl = []
        for l, gesetz in zip(self.lagen, self.staehle):
            eps = treffer.eps_oben + chi * l.z
            sigma = gesetz.spannung(eps)
            stahl.append((l.text, eps, sigma, l.a_s, sigma * l.a_s, l.z))
        F_c = N - sum(s[4] for s in stahl)
        M_c = M - sum(s[4] * (s[5] - self.h / 2.0) for s in stahl)
        z_c = self.h / 2.0 + M_c / F_c if F_c else float("nan")
        p.tabelle(
            kopf=[T("Teil"), Mathe(r"\varepsilon\ [‰]"), Mathe(r"\sigma\ [\mathrm{N/mm^2}]"),
                  Mathe(r"A\ [\mathrm{mm}^2]"), Mathe(r"F\ [\mathrm{kN}]"),
                  Mathe(r"z\ [\mathrm{mm}]")],
            zeilen=[[T("Beton, Resultierende"), Mathe("–"), Mathe("–"), Mathe("–"),
                     Mathe(f"{F_c / 1e3:.1f}"),
                     Mathe("–" if z_c != z_c else f"{z_c * 1e3:.1f}")]]
            + [[text, Mathe(f"{eps * 1e3:.3f}"), Mathe(f"{sigma / 1e6:.1f}"),
                Mathe(f"{a_s * 1e6:.0f}"), Mathe(f"{F / 1e3:.1f}"), Mathe(f"{z * 1e3:.1f}")]
               for text, eps, sigma, a_s, F, z in stahl],
            titel=T("Kräfte in diesem Bruchzustand – Zug positiv, z ab Oberkante"),
            ausrichtung="lrrrrr",
        )

        summen = {
            geo.NORMALKRAFT: (r"\sum F_i", N),
            geo.MOMENT: (r"\sum F_i \cdot \left(z_i - \tfrac{h}{2}\right)", M),
        }
        probe = werte.wert("probe", f"{lauf.name}_{{{index}}}",
                           Groesse.aus_si(summen[lauf][1], lauf.einheit))
        p.gleichung(rf"{summen[lauf][0]} = {probe.zahl_latex()} = {probe.symbol}",
                    titel=T("Probe: die Ebene trägt genau die Einwirkung"))
        rd = ergebnis if ergebnis is not None else werte.wert(
            "Rd", f"{achse.name}_{{{self.wahl.index}}}",
            Groesse.aus_si(summen[achse][1], achse.einheit))
        p.gleichung(rf"{rd.symbol} = {summen[achse][0]} = {rd.zahl_latex()}",
                    titel=T("{achse.widerstand} aus den Teilkräften", achse=achse))
        erreicht = self.erreicht(treffer.eps_oben, treffer.eps_unten)
        if erreicht:
            p.text(T("Massgebend: {grenzen} auf der Grenzdehnung.",
                     grenzen=aufgezaehlt(erreicht)))


def _trifft(a: float, b: float) -> bool:
    """
    Ob zwei SI-Werte fuer die Mitschrift als derselbe gelten.

    Die Schranke haengt an der Groesse der Werte, nicht an einer festen Zahl:
    Momente liegen im Bereich 1e5 Nm, und dort ist ein absoluter Abstand von
    1e-9 unerreichbar streng.
    """
    return abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))


def _k(si_wert: float) -> str:
    """Ein SI-Wert in Kilo-Einheiten, eine Nachkommastelle."""
    return f"{si_wert / 1e3:.1f}"
