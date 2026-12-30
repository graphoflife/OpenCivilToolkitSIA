"""
opencivil/nachweis/biegung_normalkraft.py -- Nachweis für Biegung mit Normalkraft.

VERANTWORTUNG:
Prueft beliebig viele Schnittgroessenkombinationen gegen die M-N-Interaktion
eines Querschnitts.

ZWEI LINIEN, EINE DAVON MASSGEBEND:
Welche massgebend ist, waehlt das Kapitel (:class:`Rechenwahl`):

* **Handrechnung Block 0.85·x** -- das Polygon aus wenigen Eckpunkten in
  :mod:`opencivil.nachweis.handrechnung`. Seine Herleitung steht
  vollstaendig in der Mitschrift.
* **Block 0.85·x genau** oder **Parabel** -- der Rand des Dehnungsfaechers,
  mit der gedrueckten Bewehrung. Den Widerstand bei der Einwirkung sucht er
  genau; in die Mitschrift kommt die Probe dieses Bruchzustands, nicht die
  Suche.

Beide stehen hinter derselben Schnittstelle
(:mod:`opencivil.nachweis.resistenzlinie`). Die andere Linie steht zum
Vergleich im Diagramm: die Parabel neben der Handrechnung, sonst die
Handrechnung.

Mit charakteristischen Werten heissen die Widerstaende ``N_Rk`` und
``M_Rk``; die Kennungen der Werte bleiben dieselben.

VORZEICHEN:
    N > 0   Zug
    M > 0   Zug an der Unterseite (Feldmoment)
Bezugsachse fuer M ist die halbe Querschnittshoehe.

EINHEITEN:
N und M gelten fuer die betrachtete Breite ``b``. Mit ``b = 1 m`` sind es also
unmittelbar die Werte pro Laufmeter.

ERFUELLUNGSGRAD:
Ob ein Punkt drin liegt oder nicht, entscheidet die massgebende Linie
(:meth:`Widerstandslinie.innerhalb`). Nur *wie weit* er von ihr entfernt ist,
haengt vom gewaehlten Massstab ab -- siehe :class:`Erfuellungsart` und
:meth:`BiegungNormalkraft._auswerten`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingabebezug, Eingaben
from opencivil.core.nachweis import (
    OHNE_EINWIRKUNG, UNBESCHRAENKT, VERFEHLT, Fallausgang, Nachweis, NachweisUrteil, Vergleich,
    grade_je_fall,
)
from opencivil.core.einheiten import KN, KNM, Groesse, kleinstes
from opencivil.core.latex import als_text, angabe
from opencivil.core.protokoll import Protokoll, StillesProtokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert, WertDef
from opencivil.core.wert import kennung_aus
from opencivil.nachweis import linie as geo
from opencivil.nachweis.handrechnung import Eckpunkt, Handrechnung, seiten
from opencivil.querschnitt.gesetzwahl import Rechenart, Rechenarten, Rechenwahl
from opencivil.querschnitt.interaktion import STREIFEN
from opencivil.nachweis.querkraft_buegel import QuerkraftMitBuegeln
from opencivil.nachweis.rechenwahl import (
    RECHENARTEN, Betonkennwerte, betonbezuege, bezuege_vereinen, gesetze, lagenbezuege,
    protokoll_rechenwahl, stahllagen,
)
from opencivil.nachweis.resistenzlinie import (
    SCHRITTE, Ebenenlinie, Handlinie, Linienpunkt, Treffer, Widerstandslinie,
)
from opencivil.querschnitt.fachwerk import REFERENZ_LAENGSZUG
from opencivil.querschnitt.platte import Plattenquerschnitt, Richtung


class Erfuellungsart(Wahl):
    """Massstab, in dem der Abstand zur Resistenzlinie gemessen wird."""

    AUTOMATISCH = "automatisch", "automatisch"
    """Beide Wege werden gerechnet, massgebend ist der kleinere Erfuellungsgrad
    -- siehe :meth:`BiegungNormalkraft._auswerten`. Der Regelfall."""

    NORMALKRAFT_KONSTANT = "N_konstant", T("Normalkraft konstant")
    """Bei festgehaltener Normalkraft waagrecht bis zur Momentengrenze.
    Der Regelfall: die Normalkraft ist meist vorgegeben, aufnehmen muss der
    Querschnitt das Moment."""

    MOMENT_KONSTANT = "M_konstant", T("Moment konstant")
    """Bei festgehaltenem Moment senkrecht bis zur Normalkraftgrenze."""

    NAECHSTER_PUNKT = "naechster_Punkt", T("kürzester Abstand")
    """Kuerzester Weg zur Linie, gemessen im auf die Groesstwerte normierten
    Diagramm (sonst waere der Abstand von der Wahl der Einheiten abhaengig)."""


@dataclass(frozen=True)
class Schnittgroessen:
    """Eine zu prüfende Kombination aus Moment und Normalkraft."""

    name: str
    M_Ed: Groesse
    N_Ed: Groesse = field(default_factory=lambda: Groesse(0, KN))
    art: Erfuellungsart = Erfuellungsart.AUTOMATISCH
    laengszug: Groesse = field(default_factory=lambda: Groesse(0, KN))
    """Die Laengszugkraft der Buegel aus der Querkraft, ein Zug in der Achse (4.3.3.4.11)."""

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)

    @property
    def N(self) -> Groesse:
        """Die Normalkraft, mit der nachgewiesen wird: ``N_Ed`` samt :attr:`laengszug`."""
        return Groesse.aus_si(self.N_Ed.si + self.laengszug.si, KN)

    def index(self, achse: geo.Achse) -> str:
        """Der Index der Einwirkung: ``N_Ed,V`` samt Laengszugkraft, sonst ``N_Ed`` und ``M_Ed``."""
        return "Ed,V" if achse is geo.NORMALKRAFT and self.laengszug.si else "Ed"


@dataclass(frozen=True)
class Normierung:
    """
    Der kuerzeste Abstand im normierten Diagramm -- alles, was die Mitschrift
    davon braucht.

    Normiert wird auf die groesste Normalkraft und das groesste Moment der
    Linie; ohne das haenge der Abstand von der Wahl der Einheiten ab. Der
    Grad ist ``rand / laenge`` -- ein Verhaeltnis von Laengen im Diagramm,
    nicht von Momenten.
    """

    N_ref: float
    M_ref: float
    laenge: float
    """Die Einwirkung als Abstand vom Ursprung."""

    abstand: float
    """Kuerzester Abstand zur Resistenzlinie."""

    rand: float
    """``laenge + abstand`` innerhalb, ``laenge - abstand`` ausserhalb, nicht
    unter null -- der Widerstand im normierten Diagramm."""


@dataclass
class Auswertung(Fallausgang):
    """
    Ergebnis der Prüfung einer Kombination. Sein Ausgang: Einwirkung gegen
    Widerstand im gewaehlten Massstab -- nicht fuehrbar ohne Schnitt mit der
    Linie. Das Urteil sagt :attr:`innerhalb`.
    """

    schnittgroessen: Schnittgroessen
    innerhalb: bool
    """Ob die Einwirkung innerhalb der massgebenden Linie liegt -- das Urteil."""

    widerstand: Optional[Tuple[float, float]]
    """Der massgebende Punkt auf der Linie als (N, M) in N bzw. Nm."""

    achse: geo.Achse = geo.MOMENT
    """Auf welcher Achse verglichen wird. Haengt vom Massstab ab."""

    ed: float = 0.0
    """Einwirkung in der verglichenen Groesse, in SI (N bzw. Nm)."""

    rd: float = 0.0
    """Widerstand in derselben Groesse, in SI."""

    massstab: Erfuellungsart = Erfuellungsart.NORMALKRAFT_KONSTANT
    """Welcher Massstab tatsaechlich gegriffen hat."""

    treffer: Optional[Treffer] = None
    """Wo auf der Linie der Widerstand liegt -- zwischen welchen Stuetzpunkten,
    bei der Ebenenlinie auch auf welcher Ebene. Fuer die Mitschrift, damit
    dort nicht bloss das Ergebnis steht."""

    linie: Optional[Widerstandslinie] = None
    """Die Linie, die ihn geliefert hat -- sie schreibt, wie."""

    normierung: Optional[Normierung] = None
    """Nur beim kuerzesten Abstand: dort ist der Grad kein Verhaeltnis von
    Momenten, sondern von Laengen im normierten Diagramm."""


#: Welche Achse ein Massstab sucht. Die einzige Stelle, an der die beiden
#: Begriffe zusammenkommen -- Erfuellungsart ist fuer die Oberflaeche da,
#: Achse fuer die Geometrie.
ACHSE_ZU: Dict[Erfuellungsart, geo.Achse] = {
    Erfuellungsart.NORMALKRAFT_KONSTANT: geo.MOMENT,
    Erfuellungsart.MOMENT_KONSTANT: geo.NORMALKRAFT,
}
MASSSTAB: Dict[str, Erfuellungsart] = {
    a.name: m for m, a in ACHSE_ZU.items()
}


@dataclass
class MNBefund:
    """
    Was der M-N-Nachweis festhaelt: seine Linien und je Kombination die
    Auswertung. Steht nach dem Lauf in der Loesung
    (:meth:`~opencivil.core.rechenwerk.Loesung.befund`), nicht am Nachweis.
    """

    massgebend: Widerstandslinie
    """Die Linie der Wahl -- gegen sie faellt das Urteil."""

    vergleich: Optional[Widerstandslinie] = None
    """Die andere Linie, fuer das Diagramm -- ohne Mitschrift."""

    auswertungen: List[Auswertung] = field(default_factory=list)

    bei_normalkraft: Dict[str, Optional[Auswertung]] = field(default_factory=dict)
    """
    Je Kombination der Momentenwiderstand bei der wirkenden Normalkraft --
    samt der Interpolation, aus der er stammt.

    Der Querkraftnachweis rechnet mit genau dieser Groesse und soll sie
    herleiten, statt eine Zahl hinzuschreiben. Er holt sie ueber
    :meth:`widerstand_bei_n`.
    """

    @property
    def handlinie(self) -> List[Eckpunkt]:
        """Die Eckpunkte der Handrechnung, ob massgebend oder Vergleich -- sonst leer."""
        return next((l.punkte for l in (self.massgebend, self.vergleich)
                     if isinstance(l, Handlinie)), [])

    @property
    def linie(self) -> List[Linienpunkt]:
        """Die Punkte der Linie aus Dehnungsebenen, ob massgebend oder Vergleich."""
        return next((l.punkte for l in (self.massgebend, self.vergleich)
                     if isinstance(l, Ebenenlinie)), [])

    def moment_bei(self, N_Ed: float, positiv: bool) -> Optional[float]:
        """
        Der Momentenwiderstand bei dieser Normalkraft, auf der gewaehlten Seite.

        Fuer beliebige Normalkraefte, nicht nur die der Kombinationen: die
        Querkraftkurve laesst den Benutzer ein N_Ed einstellen und braucht dann
        den passenden Widerstand. Beide Seiten der Linie sind moeglich --
        positiv (Zug unten) und negativ (Zug oben).

        ``None``, wenn die Normalkraft ausserhalb der Resistenzlinie liegt.

        :param N_Ed: Normalkraft in N, Zug positiv.
        :return: Moment in Nm, Betrag der gewaehlten Seite.
        """
        return self.massgebend.moment_bei(N_Ed, positiv)

    def widerstand_bei_n(self, kombination: str) -> Optional[Auswertung]:
        """Der Momentenwiderstand bei der Normalkraft dieser Kombination."""
        return self.bei_normalkraft.get(kombination)


# ===========================================================================
# Nachweis
# ===========================================================================


class BiegungNormalkraft(Nachweis):
    """
    Nachweis der Biege- und Normalkrafttragfaehigkeit über die M-N-Interaktion.

    Erzeugt für jede Kombination einen Erfüllungsgrad und ein Urteil. Gemessen
    wird gegen die Linie der Wahl (:attr:`MNBefund.massgebend`); die andere
    (:attr:`MNBefund.vergleich`) steht im Diagramm daneben.
    """

    THEMA = T("Biegung und Normalkraft")
    ART = "M-N"
    KENNUNG = "mn"
    """Wie er in den Kennungen seiner Werte heisst."""

    def __init__(
        self,
        querschnitt: Plattenquerschnitt,
        kombinationen: Sequence[Schnittgroessen],
        richtung: Richtung = Richtung.X,
        *,
        wahl: Rechenwahl = Rechenwahl(),
        schritte: int = SCHRITTE,
        mit_vergleich: bool = True,
        laengszug: Optional[QuerkraftMitBuegeln] = None,
    ) -> None:
        # Ohne Kombinationen bleibt der Nachweis ohne Urteil -- die Eckwerte
        # der Resistenzlinie entstehen trotzdem. Sie sind eine Eigenschaft des
        # Querschnitts, keine der Einwirkung, und andere Nachweise brauchen
        # sie: der gegen sproedes Versagen haelt M_Rd(N=0) gegen das
        # Rissmoment, ganz ohne Schnittgroessen.
        self.posten = querschnitt.posten_in_richtung(richtung)
        if not self.posten:
            raise ValueError(
                T("Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine "
                  "Bewehrung, ein Nachweis ist dort nicht möglich.",
                  querschnitt=querschnitt, richtung=richtung)
            )
        if wahl.art not in RECHENARTEN:
            raise ValueError(T(
                "Eine Resistenzlinie gibt es mit {arten} – nicht mit «{art}».",
                arten=verbunden([a.beschriftung for a in RECHENARTEN], ", "),
                art=wahl.art.beschriftung))
        self.querschnitt = querschnitt
        self.richtung = richtung
        self.kombinationen = list(kombinationen)
        self.wahl = wahl
        self.schritte = schritte
        self.laengszug: Dict[str, WertDef] = laengszug.d_laengszug if laengszug else {}
        """Je Kombination mit Querkraft die Laengszugkraft ihrer Buegel -- leer ohne Buegel."""
        self.mit_vergleich = mit_vergleich
        """
        Ob die Vergleichslinie mitgerechnet wird.

        Neben der Handrechnung ist das die Parabel, und die kostet fast die
        ganze Rechenzeit dieses Nachweises -- 482 Dehnungsebenen mit je 200
        Betonfasern. Gebraucht wird sie allein im Diagramm. Die
        Bewehrungssuche rechnet je Lauf ein paar Dutzend Mal und sieht dabei
        kein Diagramm an; sie baut darum ueber ``aufbauen(schnell=True)`` ohne
        Vergleich -- dieselben Zahlen, ein Bruchteil der Zeit.
        """

        r = richtung.value
        idx = wahl.index
        basis = f"{querschnitt.id}.nachweis.{self.KENNUNG}.{r}"
        self.d_ausnutzung = self._grade(basis)
        # Momentenwiderstand bei der tatsaechlich wirkenden Normalkraft, je
        # Kombination. Der Querkraftnachweis braucht genau diesen Wert -- bei
        # Druck liegt er deutlich ueber dem bei N = 0.
        self.d_m_rd: Dict[str, WertDef] = {
            k.name: WertDef(
                id=f"{basis}.{k.kennung}.M_Rd_bei_N_Ed",
                symbol=rf"M_{{{idx},{r}}}(N_{{Ed}})_{{{als_text(k.name)}}}",
                einheit=KNM,
                beschreibung=(T("Momentenwiderstand bei N_Ed ({richtung.beschriftung}) – {k.name}",
                                richtung=richtung, k=k)),
                referenz="SIA 262:2025, 4.3.2.3",
                stellen=1,
            )
            for k in self.kombinationen
        }
        self.d_eckwerte = {
            "N_Rd_zug": WertDef(f"{basis}.N_Rd_zug", f"N_{{{idx},{r}}}^{{+}}", KN,
                                T("Grösste aufnehmbare Zugkraft ({richtung.beschriftung})",
                                  richtung=richtung),
                                stellen=1),
            "N_Rd_druck": WertDef(f"{basis}.N_Rd_druck", f"N_{{{idx},{r}}}^{{-}}", KN,
                                  T("Grösste aufnehmbare Druckkraft ({richtung.beschriftung})",
                                    richtung=richtung),
                                  stellen=1),
            "M_Rd_max": WertDef(f"{basis}.M_Rd_max", f"M_{{{idx},{r}}}^{{+}}", KNM,
                                T("Grösster positiver Momentenwiderstand "
                                  "({richtung.beschriftung})", richtung=richtung),
                                stellen=1),
            "M_Rd_min": WertDef(f"{basis}.M_Rd_min", f"M_{{{idx},{r}}}^{{-}}", KNM,
                                T("Grösster negativer Momentenwiderstand "
                                  "({richtung.beschriftung})", richtung=richtung),
                                stellen=1),
            # Wird vom Querkraftnachweis gebraucht -- darum eine eigene Ausgabe
            # und keine im Nachweis versteckte Zwischengrösse.
            "M_Rd_N0_pos": WertDef(f"{basis}.M_Rd_N0_pos", f"M_{{{idx},{r}}}(N=0)^{{+}}", KNM,
                                   T("Momentenwiderstand bei N = 0, positiv "
                                     "({richtung.beschriftung})", richtung=richtung),
                                   stellen=1),
            "M_Rd_N0_neg": WertDef(f"{basis}.M_Rd_N0_neg", f"M_{{{idx},{r}}}(N=0)^{{-}}", KNM,
                                   T("Momentenwiderstand bei N = 0, negativ "
                                     "({richtung.beschriftung})", richtung=richtung),
                                   stellen=1),
        }

        super().__init__(
            basis,
            ausgaben=(list(self.d_ausnutzung.values()) + list(self.d_eckwerte.values())
                      + list(self.d_m_rd.values())),
            bezuege=(linienbezuege(querschnitt, self.posten, richtung, wahl)
                     + [Eingabebezug(f"dN_{k.kennung}", self.laengszug[k.name].id)
                        for k in self.kombinationen if k.name in self.laengszug]),
            titel=T("M-N-Nachweis {richtung.beschriftung} – {querschnitt.name}",
                    richtung=richtung, querschnitt=querschnitt),
            referenz="SIA 262:2025, 4.3.2.3",
            # Siehe Querkraft: ohne Abschnitt landet der Nachweis unter der
            # Ueberschrift, die die Rechenreihenfolge zufaellig offen liess.
            abschnitt=querschnitt.abschnitt,
        )

    def _grade(self, basis: str) -> Dict[str, WertDef]:
        """Je Kombination ihr Erfuellungsgrad."""
        return grade_je_fall(
            basis, self.kombinationen, f"eff,{self.richtung.value}",
            T("Erfüllungsgrad {richtung.beschriftung}", richtung=self.richtung),
            "SIA 262:2025, 4.3.2.3")

    # -- Rechnen ------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        wahl = self.wahl
        befund = MNBefund(massgebend=self._linie(wahl, e, p))
        # Die andere Linie steht zum Vergleich im Diagramm, ohne Mitschrift:
        # neben der Handrechnung die Parabel, sonst die Handrechnung.
        if self.mit_vergleich:
            art = (Rechenart.PARABEL if wahl.art is Rechenart.HANDRECHNUNG
                   else Rechenart.HANDRECHNUNG)
            befund.vergleich = self._linie(
                Rechenwahl(kriechzahl=wahl.kriechzahl, saetze=wahl.saetze,
                           arten=Rechenarten.alle(art)),
                e, StillesProtokoll())

        linie = befund.massgebend
        eckwerte = linie.eckwerte()
        # Achtung: die Eckwerte liegen in SI-Basis vor (N bzw. Nm), darum
        # aus_si() -- Groesse(x, KN) wuerde x als Kilonewton lesen.
        ergebnis: Dict[str, Groesse] = {
            self.d_eckwerte[k].id: Groesse.aus_si(v, KN if k.startswith("N") else KNM)
            for k, v in eckwerte.items()
        }

        urteile: List[NachweisUrteil] = []
        for kombination in self.kombinationen:
            if kombination.name in self.laengszug:
                kombination = replace(kombination, laengszug=e.g(f"dN_{kombination.kennung}"))
            urteile += self._ein_fall(p, befund, kombination, eckwerte)
            # Unabhaengig vom gewaehlten Massstab: der Momentenwiderstand bei
            # dieser Normalkraft, denn der Querkraftnachweis rechnet damit.
            bei_n = self._messen(linie, kombination, geo.MOMENT, linie.innerhalb(
                kombination.N.si, kombination.M_Ed.si))
            befund.bei_normalkraft[kombination.name] = bei_n
            ergebnis[self.d_m_rd[kombination.name].id] = Groesse.aus_si(
                abs(bei_n.rd) if bei_n else 0.0, KNM)
        return Ausfuehrung(ergebnis, urteile, befund)

    def _ein_fall(self, p: Protokoll, befund: MNBefund, kombination: Schnittgroessen,
                  eckwerte: Mapping[str, float]) -> List[NachweisUrteil]:
        """Eine Kombination gegen die massgebende Linie: ausgewertet, hergeleitet, beurteilt."""
        auswertung = self._auswerten(befund.massgebend, kombination, eckwerte)
        befund.auswertungen.append(auswertung)
        self._protokoll_kombination(p, auswertung, eckwerte)
        return [self.urteil(self.d_ausnutzung[kombination.name], kombination.name,
                            auswertung.ausgang, auswertung.begruendung)]

    def _linie(self, wahl: Rechenwahl, e: Eingaben, p: Protokoll) -> Widerstandslinie:
        """Die Resistenzlinie einer Wahl -- und ihre Herleitung in ``p``."""
        return resistenzlinie(wahl, e, p, querschnitt=self.querschnitt, posten=self.posten,
                              richtung=self.richtung, basis=self.id,
                              schritte=self.schritte)

    def _verglichen(self, auswertung: Auswertung) -> Auswertung:
        """
        Die Auswertung samt ihrem Vergleich -- fuer Tabelle und Herleitung
        derselbe. Ob erfuellt, sagt die Linie (:attr:`Auswertung.innerhalb`).
        """
        auswertung.ausgang = Vergleich(self._als_wert(auswertung, "Ed"),
                                       self._als_wert(auswertung, "Rd"),
                                       entscheid=auswertung.innerhalb)
        return auswertung

    def _als_wert(self, auswertung: Auswertung, seite: str):
        """
        Verpackt Einwirkung bzw. Widerstand als darstellbaren Wert.

        Welche Groesse verglichen wird, haengt vom Massstab ab -- bei
        'Normalkraft konstant' das Moment, bei 'Moment konstant' die Normalkraft.
        Das Urteil traegt deshalb Symbol und Einheit selbst mit sich. Beim
        kuerzesten Abstand sind es Laengen im normierten Diagramm -- sonst
        stuenden zwei Momente da, deren Quotient nicht der Grad ist.

        Beide mit ihrem Vorzeichen, in Tabelle und Herleitung: es sagt die
        Seite, und ein eingegebenes M_Ed = -50 kNm steht nicht als 50 kNm da.
        Der Grad ist derselbe (:class:`Vergleich`). Bis 2026-10-25 stand in der
        Herleitung der Betrag.
        """
        if auswertung.normierung is not None:
            einwirkung, widerstand = self._normiert(auswertung)
            return einwirkung if seite == "Ed" else widerstand
        achse = auswertung.achse
        einheit = achse.einheit
        zahl = auswertung.ed if seite == "Ed" else auswertung.rd
        r = self.richtung.value

        # Der Widerstand gilt nur unter der festgehaltenen Gegengroesse -- das
        # gehoert ins Symbol, sonst liest sich M_Rd wie ein fester Kennwert.
        k = auswertung.schnittgroessen
        symbol = f"{achse.name}_{{{k.index(achse)},{r}}}"
        if seite == "Rd":
            ed = geo.Stelle(N=k.N.si, M=k.M_Ed.si)
            fest = Groesse.aus_si(achse.gegen.von(ed), achse.gegen.einheit)
            symbol = (rf"{achse.name}_{{{self.wahl.index},{r}}}"
                      rf"({achse.gegen.name}_{{{k.index(achse.gegen)}}} = {fest.als_latex(1)})")

        definition = WertDef(
            id=f"{self.id}.{k.kennung}.{achse.name}_{seite}",
            symbol=symbol,
            einheit=einheit,
            beschreibung=(T("Einwirkung") if seite == "Ed" else T("Widerstand")),
            stellen=1,
        )
        return definition.belegen(Groesse.aus_si(zahl, einheit))

    def _auswerten(
        self, linie: Widerstandslinie, kombination: Schnittgroessen,
        eckwerte: Mapping[str, float],
    ) -> Auswertung:
        """
        Bestimmt den Erfuellungsgrad einer Kombination.

        Gemessen wird gegen die massgebende Linie -- damit die Zahl im Urteil
        dieselbe ist, die in der Herleitung steht.

        Bei ``AUTOMATISCH`` werden **beide** Wege gerechnet -- der
        Momentenwiderstand bei festgehaltener Normalkraft und der
        Normalkraftwiderstand bei festgehaltenem Moment -- und der kleinere
        Erfuellungsgrad gilt. Vorher entschied eine Schwelle am Anteil der
        Grenznormalkraft, in welcher Richtung gemessen wird; das war eine
        Faustregel, die nahe den Spitzen der Linie den groesseren der beiden
        Werte stehen lassen konnte.

        Der Vergleich erscheint **nicht** in der Mitschrift. Er ist kein
        Rechenschritt, sondern die Festlegung, in welcher Richtung gemessen
        wird; was dann gerechnet wurde, steht vollstaendig da.
        """
        N_Ed, M_Ed = kombination.N.si, kombination.M_Ed.si
        innerhalb = linie.innerhalb(N_Ed, M_Ed)
        art = kombination.art
        # Ohne Einwirkung gibt es nichts nachzuweisen -- wie bei jedem
        # Nachweis der Satz statt «erfüllt, ∞» (bis 2026-12-11).
        if N_Ed == 0.0 and M_Ed == 0.0:
            return Auswertung(kombination, innerhalb, None, ausgang=UNBESCHRAENKT,
                              begruendung=OHNE_EINWIRKUNG, massstab=self._massstab(art))

        if art is Erfuellungsart.NAECHSTER_PUNKT:
            return self._naechster(linie, kombination, eckwerte, innerhalb)

        achsen = ((geo.MOMENT, geo.NORMALKRAFT) if art is Erfuellungsart.AUTOMATISCH
                  else (ACHSE_ZU[art],))
        gemessen = [self._messen(linie, kombination, achse, innerhalb) for achse in achsen]
        # Ausserhalb misst eine Richtung nichts, deren Widerstand der Einwirkung
        # entgegensteht -- Zug, wo die Linie bei diesem M_Ed nur Druck kennt:
        # bis 2026-12-22 stand dort «nicht erfüllt, ∞».
        gueltig = [g for g in gemessen
                   if g is not None and (innerhalb or math.isfinite(g.erfuellungsgrad))]
        if not gueltig:
            # Die Linie hat Zug und Druck, Moment nach beiden Seiten: wer sie
            # in keiner Richtung schneidet, liegt ausserhalb -- rot, nicht grau
            # «nicht geführt» (bis 2026-12-11), es fehlt ja nichts.
            return Auswertung(
                kombination, innerhalb, None, ausgang=VERFEHLT,
                begruendung=T("Kein Schnitt mit der Resistenzlinie → Einwirkung ausserhalb."),
                massstab=self._massstab(art))
        return kleinstes(gueltig, lambda g: g.erfuellungsgrad)

    @staticmethod
    def _massstab(art: Erfuellungsart) -> Erfuellungsart:
        """Der Massstab einer Auswertung ohne Messung: «automatisch» misst zuerst M."""
        return Erfuellungsart.NORMALKRAFT_KONSTANT if art is Erfuellungsart.AUTOMATISCH else art

    def _messen(
        self, linie: Widerstandslinie, kombination: Schnittgroessen, achse: geo.Achse,
        innerhalb: bool,
    ) -> Optional[Auswertung]:
        """
        Widerstand auf einer Achse, bei festgehaltener Gegenachse.

        Waagrecht und senkrecht sind derselbe Vorgang mit vertauschten Achsen --
        deshalb eine Methode. Die Einwirkung wird dafuer als Punkt derselben
        Ebene gelesen; damit fallen die Sonderfaelle weg.
        """
        ed = geo.Stelle(N=kombination.N.si, M=kombination.M_Ed.si)
        fest = achse.gegen.von(ed)
        gesucht = achse.von(ed)

        treffer = linie.kante(achse, fest, positiv=gesucht >= 0)
        if treffer is None:
            return None
        rd = treffer.wert

        return self._verglichen(Auswertung(
            kombination, innerhalb,
            widerstand=(ed.N, rd) if achse is geo.MOMENT else (rd, ed.M),
            begruendung=T("{rd_name}_{index} = {rd} bei {ed_name}_{ed_index} = {ed}.",
                          rd_name=achse.name, index=self.wahl.index, rd=_in(rd, achse),
                          ed_name=achse.gegen.name, ed_index=kombination.index(achse.gegen),
                          ed=_in(fest, achse.gegen)),
            achse=achse, ed=gesucht, rd=rd,
            massstab=MASSSTAB[achse.name],
            treffer=treffer, linie=linie))

    def _naechster(
        self, linie: Widerstandslinie, kombination: Schnittgroessen,
        eckwerte: Mapping[str, float], innerhalb: bool,
    ) -> Auswertung:
        """
        Kuerzester Abstand, im auf die Eckwerte normierten Diagramm -- zum
        Polygon der massgebenden Linie. Bei der Linie aus Dehnungsebenen ist
        das ihr gezeichneter Rand: der naechste Punkt ist eine Frage der
        Geometrie, nicht eines Bruchzustands.
        """
        N_Ed, M_Ed = kombination.N.si, kombination.M_Ed.si
        N_ref = max(abs(eckwerte["N_Rd_zug"]), abs(eckwerte["N_Rd_druck"])) or 1.0
        M_ref = max(abs(eckwerte["M_Rd_max"]), abs(eckwerte["M_Rd_min"])) or 1.0
        abstand, stelle = geo.naechster_punkt(
            N_Ed, M_Ed, linie.punkte, N_ref, M_ref)
        laenge = math.hypot(N_Ed / N_ref, M_Ed / M_ref)
        rand = max(laenge + abstand if innerhalb else laenge - abstand, 0.0)
        return self._verglichen(Auswertung(
            kombination, innerhalb, stelle,
            begruendung=(T("Kürzester Abstand (normiert) a = {abstand:.3f}; nächster Punkt N = "
                           "{_in_stelle_geo}, M = {_in_stelle_geo_moment}.",
                           abstand=abstand, _in_stelle_geo=_in(stelle[0], geo.NORMALKRAFT),
                           _in_stelle_geo_moment=_in(stelle[1],
                           geo.MOMENT))),
            achse=geo.MOMENT, ed=M_Ed, rd=stelle[1],
            massstab=Erfuellungsart.NAECHSTER_PUNKT,
            normierung=Normierung(N_ref, M_ref, laenge, abstand, rand)))

    # -- Mitschrift ---------------------------------------------------------


    def _normiert(self, auswertung: Auswertung) -> Tuple[Wert, Wert]:
        """Einwirkung und Widerstand im normierten Diagramm -- fuer Tabelle und Herleitung."""
        n, r = auswertung.normierung, self.richtung.value
        werte = Zwischenwerte(f"{self.id}.{auswertung.schnittgroessen.kennung}")
        # Mit gemischten Wertesaetzen hat R keinen Buchstaben am Index.
        index = ",".join(filter(None, (self.wahl.saetze.kuerzel, r)))
        return (werte.zahl("E_norm", rf"\bar{{E}}_{{d,{r}}}", n.laenge, T("Einwirkung")),
                werte.zahl("R_norm", rf"\bar{{R}}_{{{index}}}", n.rand, T("Widerstand")))

    def _protokoll_kombination(self, p: Protokoll, auswertung: Auswertung,
                               eckwerte: Mapping[str, float]) -> None:
        k = auswertung.schnittgroessen
        p.titel(T("Nachweis – {k.name}", k=k), ebene=3)
        p.gleichung(
            rf"M_{{Ed}} = {k.M_Ed.als_latex(1, KNM)} \qquad "
            rf"N_{{Ed}} = {k.N_Ed.als_latex(1, KN)}",
            titel=T("Einwirkung"),
        )
        basis = f"{self.id}.{k.kennung}"
        if k.laengszug.si:
            werte = Zwischenwerte(basis)
            p.formel(werte.kraft("N_Ed_V", "N_{Ed,V}", k.N.si,
                                 T("Normalkraft mit der Längszugkraft")),
                     r"@N + @dN", {"N": werte.kraft("N_Ed", "N_{Ed}", k.N_Ed.si),
                                   "dN": self.laengszug[k.name].belegen(k.laengszug)},
                     titel=T("Normalkraft mit der Längszugkraft aus der Querkraft"),
                     referenz=REFERENZ_LAENGSZUG,
                     name="Normalkraft mit der Längszugkraft der Bügel")
        if not auswertung.machbar:
            auswertung.schluss(p, self.d_ausnutzung[k.name])
            return
        v = auswertung.ausgang
        if auswertung.normierung is not None:
            self._protokoll_naechster(p, auswertung, eckwerte, basis)
        else:
            protokoll_widerstand(p, auswertung, basis=basis)
            # Kurz, ohne die Bedingung im Zeichen: sie steht in der Zeile darueber.
            werte, achse = Zwischenwerte(basis), auswertung.achse
            v = v.benannt(
                widerstand=werte.wert("Rd", f"{achse.name}_{{{self.wahl.index}}}",
                                      v.widerstand.groesse),
                einwirkung=werte.wert("Ed", f"{achse.name}_{{{k.index(achse)}}}",
                                      v.einwirkung.groesse))
        v.zeile(p, self.d_ausnutzung[k.name])

    def _protokoll_naechster(
        self, p: Protokoll, auswertung: Auswertung, eckwerte: Mapping[str, float],
        basis: str,
    ) -> None:
        """
        Der kuerzeste Abstand, Schritt fuer Schritt -- und daraus Einwirkung und
        Widerstand im normierten Diagramm, deren Quotient der Grad ist.
        """
        n, k = auswertung.normierung, auswertung.schnittgroessen
        werte = Zwischenwerte(basis)
        eck = {name: self.d_eckwerte[name].belegen(
                   Groesse.aus_si(eckwerte[name], KN if name.startswith("N") else KNM))
               for name in ("N_Rd_zug", "N_Rd_druck", "M_Rd_max", "M_Rd_min")}
        N_ref = werte.kraft("N_ref", "N_{ref}", n.N_ref)
        M_ref = werte.moment("M_ref", "M_{ref}", n.M_ref)
        p.formel(N_ref, r"\max\left(\left|@a\right|;\ \left|@b\right|\right)",
                 {"a": eck["N_Rd_zug"], "b": eck["N_Rd_druck"]},
                 titel=T("Bezugsgrösse der Normalkraft"))
        p.formel(M_ref, r"\max\left(\left|@a\right|;\ \left|@b\right|\right)",
                 {"a": eck["M_Rd_max"], "b": eck["M_Rd_min"]},
                 titel=T("Bezugsgrösse des Moments"))

        einwirkung, widerstand = auswertung.ausgang.einwirkung, auswertung.ausgang.widerstand
        index = k.index(geo.NORMALKRAFT)
        N_Ed = werte.kraft(f"N_{kennung_aus(index)}", f"N_{{{index}}}", k.N.si)
        M_Ed = werte.moment("M_Ed", "M_{Ed}", k.M_Ed.si)
        p.formel(einwirkung,
                 r"\sqrt{\left(\frac{@N_Ed}{@N_ref}\right)^{2} + "
                 r"\left(\frac{@M_Ed}{@M_ref}\right)^{2}}",
                 {"N_Ed": N_Ed, "M_Ed": M_Ed, "N_ref": N_ref, "M_ref": M_ref},
                 titel=T("Einwirkung im normierten Diagramm"))

        N_P = werte.kraft("N_P", "N_P", auswertung.widerstand[0])
        M_P = werte.moment("M_P", "M_P", auswertung.widerstand[1])
        p.gleichung(rf"{angabe(N_P)} \qquad {angabe(M_P)}",
                    titel=T("Nächster Punkt P der Resistenzlinie"))
        abstand = werte.zahl("a", "a", n.abstand)
        p.formel(abstand,
                 r"\sqrt{\left(\frac{@N_Ed - @N_P}{@N_ref}\right)^{2} + "
                 r"\left(\frac{@M_Ed - @M_P}{@M_ref}\right)^{2}}",
                 {"N_Ed": N_Ed, "M_Ed": M_Ed, "N_P": N_P, "M_P": M_P,
                  "N_ref": N_ref, "M_ref": M_ref},
                 titel=T("Kürzester Abstand zur Resistenzlinie"))
        # Innerhalb liegt der Rand um a weiter aussen, ausserhalb um a innen.
        vorlage = "@E + @a" if auswertung.innerhalb else r"\max\left(@E - @a;\ 0\right)"
        p.formel(widerstand, vorlage, {"E": einwirkung, "a": abstand},
                 titel=T("Widerstand im normierten Diagramm"))


class Bemessungslinie(BiegungNormalkraft):
    """
    Dieselbe Resistenzlinie mit Bemessungswerten, ohne Urteil: ihre Eckwerte
    und je Kombination ``M_Rd(N_Ed)`` -- fuer sproedes Versagen und Querkraft
    ohne Buegel. Beiden schreibt die Norm ``M_Rd`` vor (SIA 262:2025, 4.3.1.2;
    4.3.3.2.2, (39)), auch wenn Biegung und Normalkraft mit
    charakteristischen Werten rechnen (Benutzer, 2026-12-22); bis dahin lasen
    sie dort ``M_Rk``.
    """

    KENNUNG = "mn_bemessung"

    @classmethod
    def zu(cls, mn: BiegungNormalkraft) -> BiegungNormalkraft:
        """Der M-N-Nachweis selbst, wo er mit Bemessungswerten rechnet -- sonst seine Bemessungslinie."""
        wahl = mn.wahl.mit_bemessungswerten
        if mn.wahl.gleiche_linie(wahl):
            return mn
        return cls(mn.querschnitt, mn.kombinationen, mn.richtung, wahl=wahl,
                   schritte=mn.schritte, mit_vergleich=False)

    def __init__(self, querschnitt: Plattenquerschnitt, *args, **kwargs) -> None:
        super().__init__(querschnitt, *args, **kwargs)
        self.titel = T("Resistenzlinie mit Bemessungswerten {richtung.beschriftung} – "
                       "{querschnitt.name}", richtung=self.richtung, querschnitt=querschnitt)

    def _grade(self, basis: str) -> Dict[str, WertDef]:
        return {}

    def _ein_fall(self, p: Protokoll, befund: MNBefund, kombination: Schnittgroessen,
                  eckwerte: Mapping[str, float]) -> List[NachweisUrteil]:
        """Kein Urteil: die Linie liefert nur ihren Widerstand."""
        return []

    def _linie(self, wahl: Rechenwahl, e: Eingaben, p: Protokoll) -> Widerstandslinie:
        linie = resistenzlinie(wahl, e, p, querschnitt=self.querschnitt, posten=self.posten,
                               richtung=self.richtung, basis=self.id, schritte=self.schritte,
                               vorsatz=T("Bemessungswerte"),
                               wahltitel=T("Rechenwahl – Bemessungswerte"))
        p.hinweis(T("Biegung und Normalkraft rechnen nicht mit Bemessungswerten. Sprödes Versagen "
                    "und die Querkraft ohne Bügel brauchen aber M_Rd – es kommt aus dieser "
                    "Linie."))
        return linie


def linienbezuege(querschnitt: Plattenquerschnitt, posten, richtung: Richtung,
                  wahl: Rechenwahl) -> List[Eingabebezug]:
    """
    Was eine Resistenzlinie dieser Richtung braucht -- unter den Namen, die
    :func:`resistenzlinie` liest: die Festigkeiten der Wertesaetze, ``f_cd``
    oder ``f_ck`` des Betons, ``f_yd`` oder ``f_yk`` jedes Stahls, ``E_cm``
    fuer die Parabel, die Bewehrung dieser Richtung und je Stahlsorte ihre
    Kennwerte.
    """
    # Nur die Bewehrung dieser Richtung geht ein -- Querbewehrung traegt
    # nichts zum Momentenwiderstand um diese Achse bei.
    return [
        Eingabebezug("h", querschnitt.id_von("h")),
        Eingabebezug("b", querschnitt.id_breite(richtung)),
    ] + betonbezuege(wahl.satz(querschnitt.beton), querschnitt.beton) + lagenbezuege(posten, wahl)


def resistenzlinie(
    wahl: Rechenwahl, e: Eingaben, p: Protokoll, *, querschnitt: Plattenquerschnitt,
    posten, richtung: Richtung, basis: str,
    schritte: int = SCHRITTE, vorsatz: str = "", ebene: int = 2,
    wahltitel: str = T("Rechenwahl"),
) -> Widerstandslinie:
    """
    Die Resistenzlinie einer Wahl aus den Eingaben von :func:`linienbezuege`
    -- und ihre Herleitung in ``p``: unter ihrem Titel zuerst, womit sie
    rechnet, dann wie sie entsteht. Die Tragsicherheit baut so ihre Linie,
    das Knicken seine, wenn es anders waehlt.
    """
    hand = wahl.art is Rechenart.HANDRECHNUNG
    titel = verbunden((T("Resistenzlinie aus Handrechnung") if hand
                       else T("Resistenzlinie aus Dehnungsebenen"), richtung.beschriftung), " – ")
    p.titel(verbunden((vorsatz, titel), ": ") if vorsatz else titel, ebene=ebene)
    phi = protokoll_rechenwahl(p, wahl, basis, querschnitt.baustoffe, titel=wahltitel)
    beton_satz = wahl.satz(querschnitt.beton)
    h, b = e.g("h").si, e.g("b").si
    lagen = stahllagen(posten, wahl, e.si_nach_id())

    if hand:
        unten, oben = seiten(
            lagen, saetze={kennung_aus(s.id): wahl.satz(s) for s in querschnitt.staehle},
            stahl_index={kennung_aus(s.id): s.symbol_index for s in querschnitt.staehle})
        handrechnung = Handrechnung(
            h=h, b=b, f_cd=abs(e.g(beton_satz.beton).si), eps_c2d=abs(e.g("eps_c2d").si),
            unten=unten, oben=oben, basis=basis,
            beton_index=querschnitt.beton.symbol_index, beton_satz=beton_satz,
            index=wahl.index,
        )
        return Handlinie(wahl, handrechnung.rechnen(p))

    # Die genaue Linie mit so vielen Streifen wie der gezeichnete Querschnitt
    # im Bruchzustand, mehr als ein Loeser hat.
    g = gesetze(wahl, Betonkennwerte.aus_eingaben(e, wahl, querschnitt.beton))
    linie = Ebenenlinie(wahl, querschnitt=g.querschnitt(h=h, b=b, lagen=lagen, streifen=STREIFEN),
                        lagen=g.lagen(lagen), schritte=schritte)
    linie.protokoll_ansatz(p, e, beton=querschnitt.beton, posten=posten, phi=phi, basis=basis)
    return linie


@dataclass(frozen=True)
class Linienquelle:
    """
    Woher ein Kapitel neben der Tragsicherheit seine Resistenzlinie nimmt --
    das Knicken fuer seinen Widerstand, die Kennzahlen fuer ihre Eckwerte.
    Waehlt es wie die Tragsicherheit (:meth:`Rechenwahl.gleiche_linie`), ist
    es deren Linie, einmal gerechnet und einmal hergeleitet; sonst baut es
    seine eigene (:func:`resistenzlinie`). Eingaenge, Befund und Linie
    folgen derselben Entscheidung. Bis 2026-11-20 trafen beide Kapitel sie
    je selbst, an sechs Stellen.
    """

    wahl: Rechenwahl
    """Was das Kapitel waehlt."""
    mn: "BiegungNormalkraft"
    """Die Tragsicherheit derselben Richtung."""
    querschnitt: Plattenquerschnitt
    posten: Sequence
    richtung: Richtung

    @property
    def eigen(self) -> bool:
        """Ob das Kapitel seine eigene Linie baut."""
        return not self.wahl.gleiche_linie(self.mn.wahl)

    def bezuege(self, bezuege: List[Eingabebezug]) -> List[Eingabebezug]:
        """Die Eingaenge des Kapitels -- mit denen der eigenen Linie (:func:`linienbezuege`), wo es eine baut."""
        if not self.eigen:
            return bezuege
        return bezuege_vereinen(bezuege, linienbezuege(self.querschnitt, self.posten, self.richtung,
                                                       self.wahl))

    @property
    def befunde(self) -> List[Befundbezug]:
        """
        Ohne eigene Linie die der Tragsicherheit, als ihr Befund: so steht die
        Abhaengigkeit im Graphen, und kein Teillauf (das Auge) rechnet das
        Kapitel ohne Linie.
        """
        return [] if self.eigen else [Befundbezug("mn", self.mn.id)]

    def linie(self, e: Eingaben, p: Protokoll, *, basis: str, vorsatz: str, wahltitel: str,
              wenn_geteilt: Callable[[Protokoll], None],
              schritte: int = SCHRITTE) -> Widerstandslinie:
        """
        Die eigene Linie, hergeleitet eine Ebene unter dem Kapitel
        (:func:`resistenzlinie`) -- oder die der Tragsicherheit, und
        ``wenn_geteilt`` sagt es an derselben Stelle im Protokoll.
        """
        if not self.eigen:
            wenn_geteilt(p)
            return e.befund("mn").massgebend
        return resistenzlinie(self.wahl, e, p, querschnitt=self.querschnitt, posten=self.posten,
                              richtung=self.richtung, basis=basis, vorsatz=vorsatz, ebene=3,
                              wahltitel=wahltitel, schritte=schritte)


def protokoll_widerstand(
    p: Protokoll, auswertung: Auswertung, titel: str = "",
    *, basis: str,
) -> None:
    """
    Schreibt, wie der Widerstand auf der Linie gefunden wurde -- die Linie,
    die ihn geliefert hat, weiss wie: das Polygon zeigt seine Interpolation,
    die Linie aus Dehnungsebenen die Probe ihres Bruchzustands.

    Frei und nicht an :class:`BiegungNormalkraft` gebunden: der
    Querkraftnachweis rechnet mit dem Momentenwiderstand bei der wirkenden
    Normalkraft und muss dieselbe Herleitung zeigen. Zweimal geschrieben
    liefe sie frueher oder spaeter auseinander.
    """
    if auswertung.treffer is None or auswertung.linie is None:
        p.text(auswertung.begruendung)
        return
    k, lauf = auswertung.schnittgroessen, auswertung.achse.gegen
    auswertung.linie.protokoll_treffer(
        p, auswertung.treffer, achse=auswertung.achse,
        fest=lauf.von(geo.Stelle(N=k.N.si, M=k.M_Ed.si)), index=k.index(lauf),
        basis=basis, titel=titel)


def _in(si_wert: float, achse: geo.Achse) -> str:
    """Ein SI-Wert in der Einheit seiner Achse, mit Einheitenzeichen."""
    g = Groesse.aus_si(si_wert, achse.einheit)
    return f"{g.formatiert(1)} {achse.einheit.beschriftung}"

