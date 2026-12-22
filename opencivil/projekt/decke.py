"""
opencivil/projekt/decke.py -- eine Stahlbetondecke, wie die Oberflaeche sie beschreibt.

VERANTWORTUNG:
Der :class:`DeckeEintrag`: Platten, Linienlager, Stuetzen, Traeger -- ein
Unterzug oder ein Ueberzug -- und Zonen der Lastaufteilung, gezeichnet aus
Knoten im Grundriss -- als speicherbare Datenklasse wie das Balkensystem
(:mod:`opencivil.projekt.balkensystem`). Dazu der Baukasten, der ohne
Oberflaeche zeichnet. Gerechnet wird nach der Streifenmethode oder der FEM,
in :mod:`opencivil.decke`.

ALLES HAENGT AN KNOTEN:
Eine Platte und eine Zone sind Umrisse aus Knoten, ein Linienlager und ein
Traeger laufen von einem Knoten zum anderen, eine Stuetze steht an einem.
Wo zwei Platten oder eine Platte und eine Wand sich eine Ecke teilen,
teilen sie den Knoten -- wer ihn verschiebt, verschiebt sie beide, und es
entsteht keine Fuge, die niemand gezeichnet hat.

LASTEN:
Jede Last gehoert zu einem Lastfall (:mod:`opencivil.projekt.faelle`, wie
im Balkensystem). Eine Flaechenlast ist gezeichnet -- ein Umriss aus
Knoten -- oder liegt auf der ganzen Platte: dann steht sie an der Platte
(``lasten``) und geht mit ihr, wenn sie kopiert oder geloescht wird. Eine
Linienlast laeuft von Knoten zu Knoten, eine Punktlast steht an einem und
verteilt sich ueber ``l_x × l_y``. Nach unten positiv.

ERGEBNISBILDER:
Welche Bilder rechts stehen, sagt die Liste ``diagramme`` -- wie die
Statik-Analyse des Balkensystems je Zeile ein Fall und eine Groesse. Eine
frische Decke hat m_x, m_y, v_0 und die Lagerkraefte der GZT. Ein Bild
zeigt die ganze Platte oder einen Schnitt: eine Linie von Knoten zu
Knoten, laengs der die Groesse wie an einem Balken steht, mit den Lagern,
die sie kreuzt (Benutzer, 2026-11-16). Ein Schnitt geht in keine Rechnung
ein.

KOORDINATEN UND EINHEITEN:
x nach rechts, y nach oben, in m -- ebenso die Breite eines Traegers, der
Stuetzenbereich und die Streifenbreite. Die Dicke einer Platte und der
Querschnitt einer Stuetze in mm, Anteile in %, die Richtungen der Streifen
in Grad gegen x, im Gegenuhrzeigersinn. Lasten in kN/m², kN/m und kN.
Umgerechnet wird beim Bauen.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Sequence, Tuple

from opencivil.core.einheiten import GRAD, KN, KN_PRO_M, KN_PRO_M2, M, MM, PROZENT
from opencivil.core.sprache import T
from opencivil.decke.fem.rechnung import BILDGROESSEN
from opencivil.decke.geometrie import Punkt
from opencivil.decke.schnitt import BALKENGROESSEN
from opencivil.decke.modell import BANDBREITE, NETZWEITE, VERTEILBREITE, Aufteilung, Verfahren
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.projekt.aus_schnee_wind import AusSchneeWindEintrag, MitHerkunft, gebaeude_der
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung, angehaengt
from opencivil.projekt.einwirkungen import ArtkombinationEintrag, EinwirkungsfallEintrag, MitEinwirkungen
from opencivil.projekt.faelle import kennung_von
from opencivil.projekt.felder import bereich, einer_von, teil
from opencivil.projekt.lesen import lesen
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.materialfelder import materialfeld
from opencivil.projekt.netz import FLAECHE, LINIE, PUNKT, Ort, Teilart, ZeichnungInDerEbene

#: Was ein Ergebnisbild zeigt: eine Schnittkraft der Platte, in der FEM auch
#: die Durchbiegung, einen erforderlichen Biegewiderstand, die Lagerkraefte
#: -- oder Moment und Querkraft eines ganzen Trägers.
PLATTENGROESSEN = (*BILDGROESSEN, "lager")
DIAGRAMMGROESSEN = (*PLATTENGROESSEN, *BALKENGROESSEN)


@dataclass
class DeckenknotenEintrag(Beschreibung):
    """Ein Punkt des Grundrisses, in m."""

    kennung: str = ""
    x: float = bereich(0.0, heisst="x", einheit=M)
    y: float = bereich(0.0, heisst="y", einheit=M)


@dataclass
class PlattenlastEintrag(MitHerkunft, Beschreibung):
    """Eine Flaechenlast auf der ganzen Platte, an der sie steht, in einem Lastfall."""

    IM_ORT = T("Last")

    lastfall: str = ""
    wert: float = bereich(2.0, heisst="q", einheit=KN_PRO_M2)
    aus: AusSchneeWindEintrag = teil(AusSchneeWindEintrag, heisst=T("Schnee und Wind"))
    """Woher ``wert`` kommt -- nicht von Hand: dann zählt er hier nicht."""


@dataclass
class DeckenplatteEintrag(Beschreibung):
    """
    Eine Platte: ihr Umriss, ihre Dicke und ihr Beton -- E_cm und die Dichte
    des Stahlbetons von ihm, wie bei einem Stab des Balkensystems -- und die
    zwei Richtungen, in denen ihre Streifen tragen: von selbst entlang ihrer
    Ränder (:mod:`opencivil.decke.richtungen`) oder von Hand. Von Hand liegen
    sie mindestens 5° auseinander, sonst trügen sie kaum anders als eine --
    das weist schon das Feld ab.
    """

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)
    h: float = bereich(240.0, heisst=T("Dicke h"), einheit=MM, ueber=0.0)
    beton: str = materialfeld("beton")
    """Die Kennung des Betons im Projekt (``b1``)."""

    richtungen_von_hand: bool = False
    richtung_1: float = bereich(0.0, heisst=T("Richtung 1"), einheit=GRAD, ab=-180.0, bis=180.0)
    """Nur mit ``richtungen_von_hand``, wie ``richtung_2``."""

    richtung_2: float = bereich(90.0, heisst=T("Richtung 2"), einheit=GRAD, ab=-180.0, bis=180.0,
                                quer_zu=("richtung_1", 5.0))
    lasten: List[PlattenlastEintrag] = field(default_factory=list)


@dataclass
class LinienlagerEintrag(Beschreibung):
    """
    Ein Linienlager -- eine Wand, ein Rand auf einem Träger: vertikal
    gehalten oder nicht, eingespannt oder nicht. Eingespannt ohne vertikalen
    Halt hält es nur die Drehung, wie an einer Symmetrieachse.
    """

    kennung: str = ""
    von: str = ""
    bis: str = ""
    vertikal: bool = True
    eingespannt: bool = False


@dataclass
class StuetzeEintrag(Beschreibung):
    """
    Eine Stütze unter der Decke, ``b_x × b_y``. Die Streifen geben ihre
    Last über den Stützenbereich ``l_x × l_y`` ab (Folie 39) -- von Hand
    oder, ohne Angabe, so gross wie die Stütze oder der breiteste Träger
    über ihr (:func:`opencivil.decke.streifen.stuetzenbereich`).
    """

    kennung: str = ""
    knoten: str = ""
    b_x: float = bereich(300.0, heisst=T("Breite b_x"), einheit=MM, ueber=0.0)
    b_y: float = bereich(300.0, heisst=T("Breite b_y"), einheit=MM, ueber=0.0)
    bereich_von_hand: bool = False
    l_x: float = bereich(1.0, heisst=T("Stützenbereich l_x"), einheit=M, ueber=0.0)
    """Nur mit ``bereich_von_hand``."""

    l_y: float = bereich(1.0, heisst=T("Stützenbereich l_y"), einheit=M, ueber=0.0)


@dataclass
class TraegerEintrag(Beschreibung):
    """
    Ein Träger, ein Unterzug oder ein Überzug: in der Streifenmethode ein
    starker Streifen in der Platte (Folie 33), so breit wie ``breite``,
    liegend auf Linienlagern, Stützen und den Trägern höherer ``stufe``,
    die ihn kreuzen. In der FEM ein Balken in der Platte, der ``h_T`` über
    oder unter sie reicht -- null: er steckt in ihr. Sein Steg wiegt im
    Eigengewicht mit, in beiden Verfahren.
    """

    kennung: str = ""
    von: str = ""
    bis: str = ""
    breite: float = bereich(1.0, heisst=T("Breite b"), einheit=M, ueber=0.0)
    stufe: int = bereich(1, heisst=T("Stufe"), ab=1)
    h_T: float = bereich(0.0, heisst=T("Höhe h_T"), einheit=MM, ab=0.0)


@dataclass
class ZoneEintrag(Beschreibung):
    """
    Eine Zone der Lastaufteilung: in ihrem Umriss geht ``anteil`` der Last
    in die Richtung 1 der Platte, der Rest in die Richtung 2 -- statt der
    Aufteilung der Decke.
    """

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)
    anteil: float = bereich(50.0, heisst=T("Anteil in Richtung 1"), einheit=PROZENT, ab=0.0,
                            bis=100.0)


@dataclass
class FlaechenlastEintrag(MitHerkunft, Beschreibung):
    """Eine gleichmaessige Flaechenlast auf einem gezeichneten Umriss, in einem Lastfall."""

    kennung: str = ""
    lastfall: str = ""
    knoten: List[str] = field(default_factory=list)
    wert: float = bereich(2.0, heisst="q", einheit=KN_PRO_M2)
    aus: AusSchneeWindEintrag = teil(AusSchneeWindEintrag, heisst=T("Schnee und Wind"))
    """Wie bei der Last auf einer ganzen Platte."""


@dataclass
class LinienlastEintrag(Beschreibung):
    """Eine gleichmaessige Linienlast von Knoten zu Knoten, in einem Lastfall -- eine Wand darauf etwa."""

    kennung: str = ""
    lastfall: str = ""
    von: str = ""
    bis: str = ""
    wert: float = bereich(10.0, heisst="q", einheit=KN_PRO_M)


@dataclass
class PunktlastEintrag(Beschreibung):
    """
    Eine Einzellast an einem Knoten, in einem Lastfall. Die Streifen tragen
    sie gleichmaessig verteilt ueber ``l_x × l_y`` (nach Vorgabe; die Norm
    sagt nichts dazu, und SIA 261:2020, Tabelle 8 stellt die Last selbst auf
    50 × 50 mm); was das die Platte darueber hinaus kostet, sagt das
    Lastverteilelement.
    """

    kennung: str = ""
    lastfall: str = ""
    knoten: str = ""
    wert: float = bereich(50.0, heisst="Q", einheit=KN)
    l_x: float = bereich(VERTEILBREITE, heisst=T("Verteilbreite l_x"), einheit=M, ueber=0.0)
    l_y: float = bereich(VERTEILBREITE, heisst=T("Verteilbreite l_y"), einheit=M, ueber=0.0)


@dataclass
class DeckenschnittEintrag(Beschreibung):
    """
    Ein Schnitt von Knoten zu Knoten: längs ihm zeigt ein Ergebnisbild eine
    Schnittkraft wie an einem Balken, mit den Lagern, die er kreuzt
    (:mod:`opencivil.decke.schnitt`). Er geht in keine Rechnung ein.
    """

    kennung: str = ""
    von: str = ""
    bis: str = ""


#: Die Teile einer Decke (:class:`~opencivil.projekt.netz.Teilart`), in der
#: Folge, in der ein Klick trifft: Stütze und Punktlast vor allem -- sie
#: stehen auf dem Knoten, an dem sonst eine Platte gewählt würde --, ein
#: Schnitt vor allem, was er kreuzt, eine Last vor dem, worauf sie liegt, und
#: eine Zone vor ihrer Platte.
TEILE = (
    Teilart("stuetzen", StuetzeEintrag, "S", T("Stütze"), T("Stützen"), PUNKT),
    Teilart("punktlasten", PunktlastEintrag, "PL", T("Punktlast"), T("Punktlasten"), PUNKT),
    Teilart("schnitte", DeckenschnittEintrag, "SN", T("Schnitt"), T("Schnitte"), LINIE),
    Teilart("linienlasten", LinienlastEintrag, "LL", T("Linienlast"), T("Linienlasten"), LINIE),
    Teilart("linienlager", LinienlagerEintrag, "L", T("Linienlager"),
            T("Linienlager", zusammenhang="mehrzahl"), LINIE),
    Teilart("traeger", TraegerEintrag, "T", T("Träger"),
            T("Träger", zusammenhang="mehrzahl"), LINIE),
    Teilart("flaechenlasten", FlaechenlastEintrag, "FL", T("Flächenlast"), T("Flächenlasten"),
            FLAECHE),
    Teilart("zonen", ZoneEintrag, "Z", T("Zone"), T("Zonen"), FLAECHE),
    Teilart("platten", DeckenplatteEintrag, "P", T("Platte"), T("Platten"), FLAECHE),
)


@dataclass
class DeckendiagrammEintrag(Beschreibung):
    """
    Ein Ergebnisbild der Decke: ein Fall und was es von ihm zeigt -- über
    die ganze Platte, längs eines Schnitts oder in einem Träger, dort M
    und V über seine ganze Breite. Gerechnet wird damit nichts
    -- die Decke rechnet jeden Fall; die Liste sagt nur, welche Bilder
    rechts stehen.
    """

    IM_ORT = T("Diagramm")

    fall: str = ""
    """Die Kennung eines Lastfalls (``LF1``) oder einer Kombination (``LK1``)."""

    groesse: str = einer_von(DIAGRAMMGROESSEN, "m_x")
    schnitt: str = ""
    """
    Wo das Bild schneidet: die Kennung eines Schnitts (``SN1``) oder eines
    Trägers (``T1``) -- leer: die ganze Platte. Die Lagerkräfte zeigen
    immer die ganze; M und V gibt es nur in einem Träger, die Grössen der
    Platte nur ausserhalb. Der Name blieb, als der Träger dazukam: ein
    neuer machte heute gespeicherte Stände unlesbar.
    """


@dataclass
class DeckeEintrag(ZeichnungInDerEbene, MitEinwirkungen, BauteilEintrag):
    """
    Eine Decke aus Platten auf Linienlagern und Stützen, mit Trägern und
    Zonen, und ihren Lasten, Lastfällen und Kombinationen, gerechnet nach
    ihrem ``verfahren``: der Streifenmethode oder der FEM mit der
    ``netzweite``. Wie die Streifenmethode die Last aufteilt, gilt für die
    ganze Decke: automatisch nach Folie 31 oder ``anteil`` in die Richtung
    1 -- in einer Zone deren Anteil.

    Ohne Regeln, die das ganze Projekt aufhielten: was an einer Decke nicht
    stimmt, steht in ihren Meldungen, und die anderen Bauteile rechnen weiter.
    """

    BEZEICHNUNG = T("Decke")
    STAMM = T("Decke")
    KNOTEN = DeckenknotenEintrag
    TEILE = TEILE
    AUTOMATISCH = {Grenzzustand.TRAGSICHERHEIT: Grenzzustand.TRAGSICHERHEIT}
    LASTEN = ("platten.lasten", "flaechenlasten", "linienlasten", "punktlasten")

    kennung: str
    name: str
    knoten: List[DeckenknotenEintrag] = field(default_factory=list)
    platten: List[DeckenplatteEintrag] = field(default_factory=list)
    linienlager: List[LinienlagerEintrag] = field(default_factory=list)
    stuetzen: List[StuetzeEintrag] = field(default_factory=list)
    traeger: List[TraegerEintrag] = field(default_factory=list)
    zonen: List[ZoneEintrag] = field(default_factory=list)
    flaechenlasten: List[FlaechenlastEintrag] = field(default_factory=list)
    linienlasten: List[LinienlastEintrag] = field(default_factory=list)
    punktlasten: List[PunktlastEintrag] = field(default_factory=list)
    schnitte: List[DeckenschnittEintrag] = field(default_factory=list)
    lastfaelle: List[EinwirkungsfallEintrag] = field(default_factory=list)
    kombinationen: List[ArtkombinationEintrag] = field(default_factory=list)
    automatisch: bool = False
    """Ob sich dazu alle Kombinationen nach SIA 260 selbst bilden (:mod:`~opencivil.projekt.einwirkungen`)."""

    diagramme: List[DeckendiagrammEintrag] = field(default_factory=list)
    verfahren: Verfahren = Verfahren.STREIFEN
    netzweite: float = bereich(NETZWEITE, heisst=T("Netzweite"), einheit=M, ueber=0.0)
    """Nur in der FEM: so weit liegen die Knoten ihres Netzes höchstens auseinander."""

    streifenbreite: float = bereich(0.25, heisst=T("Streifenbreite"), einheit=M, ueber=0.0)
    aufteilung: Aufteilung = Aufteilung.AUTOMATISCH
    anteil: float = bereich(50.0, heisst=T("Anteil in Richtung 1"), einheit=PROZENT, ab=0.0,
                            bis=100.0)
    """Nur bei fester Aufteilung."""

    bandbreite: float = bereich(BANDBREITE, heisst=T("Breite der Bänder"), einheit=M, ueber=0.0)
    """Nur bei automatischer Aufteilung (:mod:`~opencivil.decke.baender`)."""

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    def bezuege(self) -> List[str]:
        """Die Gebäude der App «Schnee und Wind», aus denen eine Flächenlast kommt."""
        return gebaeude_der([*(q for p in self.platten for q in p.lasten), *self.flaechenlasten])

    def schnittlinien(self) -> List[Tuple[str, Punkt, Punkt]]:
        """Je Schnitt seine Kennung und seine Enden, in m -- einer, dem ein Knoten fehlt, nicht."""
        lagen = self.lagen()
        return [(s.kennung, lagen[s.von], lagen[s.bis]) for s in self.schnitte
                if s.von in lagen and s.bis in lagen]

    # -- Zeichnen ohne Oberflaeche --------------------------------------------

    def platte(self, ecken: Sequence[Ort], *, beton: Any, **felder: Any) -> DeckenplatteEintrag:
        """
        Eine Platte mit diesen Ecken und dem Beton ``beton`` (Eintrag oder
        Kennung). Wer eine Richtung angibt, meint sie: ohne
        ``richtungen_von_hand`` gilt sie dann von Hand, auch 0° oder 90°.
        """
        if {"richtung_1", "richtung_2"} & set(felder):
            felder.setdefault("richtungen_von_hand", True)
        beton = beton if isinstance(beton, str) else beton.kennung
        return self._zeichnen("platten", ecken, {"beton": beton, **felder})

    def lager(self, von: Ort, bis: Ort, **felder: Any) -> LinienlagerEintrag:
        """Ein Linienlager von ``von`` nach ``bis`` -- heisst so, weil die Liste ``linienlager`` heisst."""
        return self._zeichnen("linienlager", (von, bis), felder)

    def stuetze(self, ort: Ort, **felder: Any) -> StuetzeEintrag:
        return self._zeichnen("stuetzen", ort, felder)

    def traeger_legen(self, von: Ort, bis: Ort, **felder: Any) -> TraegerEintrag:
        """Ein Träger von ``von`` nach ``bis`` -- heisst nicht ``traeger``, weil die Liste so heisst."""
        return self._zeichnen("traeger", (von, bis), felder)

    def zone(self, ecken: Sequence[Ort], **felder: Any) -> ZoneEintrag:
        return self._zeichnen("zonen", ecken, felder)

    def flaechenlast(self, lastfall: Any, ecken: Sequence[Ort], **felder: Any) -> FlaechenlastEintrag:
        """Eine Flächenlast auf diesem Umriss im Lastfall ``lastfall`` (Eintrag oder Kennung)."""
        return self._zeichnen("flaechenlasten", ecken,
                              {"lastfall": kennung_von(lastfall), **felder})

    def linienlast(self, lastfall: Any, von: Ort, bis: Ort, **felder: Any) -> LinienlastEintrag:
        return self._zeichnen("linienlasten", (von, bis),
                              {"lastfall": kennung_von(lastfall), **felder})

    def punktlast(self, lastfall: Any, ort: Ort, **felder: Any) -> PunktlastEintrag:
        return self._zeichnen("punktlasten", ort, {"lastfall": kennung_von(lastfall), **felder})

    def schnitt(self, von: Ort, bis: Ort) -> DeckenschnittEintrag:
        """Ein Schnitt von ``von`` nach ``bis`` -- längs ihm zeigt ein Ergebnisbild eine Schnittkraft."""
        return self._zeichnen("schnitte", (von, bis), {})

    def plattenlast(self, lastfall: Any, platte: Any, wert: Any = None,
                    **felder: Any) -> PlattenlastEintrag:
        """
        Die Flächenlast auf der ganzen Platte ``platte`` (Eintrag oder
        Kennung) im Lastfall ``lastfall``, in kN/m² -- je Platte und Lastfall
        eine, wie in der Oberfläche: eine zweite ersetzt die erste. Statt
        ``wert`` mit ``aus`` eine aus der App «Schnee und Wind».
        """
        p = next((x for x in self.platten if x.kennung == kennung_von(platte)), None)
        if p is None:
            raise ProjektFehler(T("eine Platte '{platte}' gibt es nicht.",
                                  platte=kennung_von(platte)),
                                wo=T("Decke '{self.name}'", self=self))
        eintrag = lesen(PlattenlastEintrag, {"lastfall": kennung_von(lastfall),
                                             **({} if wert is None else {"wert": wert}), **felder},
                        f"Decke '{self.name}': Last auf {p.kennung}", PlattenlastEintrag())
        p.lasten = [q for q in p.lasten if q.lastfall != eintrag.lastfall] + [eintrag]
        return eintrag

    def diagramm(self, fall: Any, groesse: str = "m_x", schnitt: Any = "") -> DeckendiagrammEintrag:
        """
        Ein Ergebnisbild -- ``fall`` ein Lastfall oder eine Kombination,
        ``schnitt`` einer der Schnitte oder Träger (Eintrag oder
        Kennung), ohne ihn die ganze Platte.
        """
        return angehaengt(self.diagramme, lesen(DeckendiagrammEintrag, {
            "fall": kennung_von(fall), "groesse": groesse, "schnitt": kennung_von(schnitt)},
            f"Decke '{self.name}', diagramme", DeckendiagrammEintrag()))

    # -- Die frische Anlage -------------------------------------------------------

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *, sprache: str = "de") -> "DeckeEintrag":
        """
        Eine frische Decke, wie der Benutzer sie angelegt bekommt: ohne
        Platte, aber mit den Lastfällen eines frischen Balkensystems -- das
        Eigengewicht kommt von selbst --, und nur die Kombinationen der
        Tragsicherheit bilden sich, ohne GZG: die Streifenmethode gilt für
        die Tragsicherheit (Benutzer, 2026-11-14). Dazu die Bilder m_x, m_y,
        v_0 und die Lagerkräfte der Kombination mit der Nutzlast.
        """
        d = cls(kennung=kennung, name=name)
        gzt = d.automatische_faelle(sprache)[Grenzzustand.TRAGSICHERHEIT]
        for groesse in ("m_x", "m_y", "v_0", "lager"):
            d.diagramm(gzt, groesse)
        return d

