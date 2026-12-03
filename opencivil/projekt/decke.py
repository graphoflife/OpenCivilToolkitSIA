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
from typing import Any, List, Mapping, Optional, Sequence, Tuple, Union

from opencivil.core.einheiten import GRAD, KN, KN_PRO_M, KN_PRO_M2, M, MM, PROZENT
from opencivil.decke.fem.rechnung import BILDGROESSEN
from opencivil.decke.geometrie import Punkt
from opencivil.decke.schnitt import BALKENGROESSEN
from opencivil.decke.modell import BANDBREITE, NETZWEITE, VERTEILBREITE, Aufteilung, Verfahren
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung
from opencivil.projekt.faelle import LastfallEintrag, LastkombinationEintrag, MitFaellen, kennung_von
from opencivil.projekt.lesen import ProjektFehler, bereich, einer_von, lesen
from opencivil.projekt.netz import Netz, neue_kennung

#: Ein Ort im Baukasten: die Kennung eines Knotens oder ``(x, y)`` in m.
Ort = Union[str, Sequence[float]]

#: Was ein Ergebnisbild zeigt: eine Schnittkraft der Platte, in der FEM auch
#: die Durchbiegung, einen erforderlichen Biegewiderstand, die Lagerkraefte
#: -- oder Moment und Querkraft eines ganzen Trägers.
PLATTENGROESSEN = (*BILDGROESSEN, "lager")
DIAGRAMMGROESSEN = (*PLATTENGROESSEN, *BALKENGROESSEN)

#: Womit die Kennungen der Teile einer Decke beginnen.
VORSILBEN = {"platten": "P", "linienlager": "L", "stuetzen": "S", "traeger": "T",
             "zonen": "Z", "flaechenlasten": "FL", "linienlasten": "LL", "punktlasten": "PL",
             "schnitte": "SN"}


@dataclass
class DeckenknotenEintrag(Beschreibung):
    """Ein Punkt des Grundrisses, in m."""

    kennung: str = ""
    x: float = bereich(0.0, heisst="x", einheit=M)
    y: float = bereich(0.0, heisst="y", einheit=M)


@dataclass
class PlattenlastEintrag(Beschreibung):
    """Eine Flaechenlast auf der ganzen Platte, an der sie steht, in einem Lastfall."""

    IM_ORT = "Last"

    lastfall: str = ""
    wert: float = bereich(2.0, heisst="q", einheit=KN_PRO_M2)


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
    h: float = bereich(240.0, heisst="Dicke h", einheit=MM, ueber=0.0)
    beton: str = ""
    """Die Kennung des Betons im Projekt (``b1``)."""

    richtungen_von_hand: bool = False
    richtung_1: float = bereich(0.0, heisst="Richtung 1", einheit=GRAD, ab=-180.0, bis=180.0)
    """Nur mit ``richtungen_von_hand``, wie ``richtung_2``."""

    richtung_2: float = bereich(90.0, heisst="Richtung 2", einheit=GRAD, ab=-180.0, bis=180.0,
                                quer_zu=("richtung_1", 5.0))
    lasten: List[PlattenlastEintrag] = field(default_factory=list)

    @classmethod
    def ergaenzt(cls, roh: Mapping[str, Any], basis: Optional[DeckenplatteEintrag]) -> Mapping[str, Any]:
        """
        ``roh`` mit ``richtungen_von_hand``, wo es fehlt, aber ein Winkel
        dasteht -- in einer Datei von vor dem 2026-11-26 stehen beide: mit
        0° und 90°, der Vorgabe von damals, wählt die Platte ihre Richtungen
        nun selbst, mit anderen Winkeln bleiben es die des Benutzers. Ebenso,
        wer ohne Maske schreibt: wer einen anderen Winkel angibt, meint ihn.
        """
        if "richtungen_von_hand" in roh or not {"richtung_1", "richtung_2"} & set(roh):
            return roh
        vorbild = basis if basis is not None else cls()
        winkel = (roh.get("richtung_1", vorbild.richtung_1), roh.get("richtung_2", vorbild.richtung_2))
        return {**roh, "richtungen_von_hand": winkel != (0.0, 90.0)}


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
    b_x: float = bereich(300.0, heisst="Breite b_x", einheit=MM, ueber=0.0)
    b_y: float = bereich(300.0, heisst="Breite b_y", einheit=MM, ueber=0.0)
    bereich_von_hand: bool = False
    l_x: float = bereich(1.0, heisst="Stützenbereich l_x", einheit=M, ueber=0.0)
    """Nur mit ``bereich_von_hand``."""

    l_y: float = bereich(1.0, heisst="Stützenbereich l_y", einheit=M, ueber=0.0)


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
    breite: float = bereich(1.0, heisst="Breite b", einheit=M, ueber=0.0)
    stufe: int = bereich(1, heisst="Stufe", ab=1)
    h_T: float = bereich(0.0, heisst="Höhe h_T", einheit=MM, ab=0.0)


@dataclass
class ZoneEintrag(Beschreibung):
    """
    Eine Zone der Lastaufteilung: in ihrem Umriss geht ``anteil`` der Last
    in die Richtung 1 der Platte, der Rest in die Richtung 2 -- statt der
    Aufteilung der Decke.
    """

    kennung: str = ""
    knoten: List[str] = field(default_factory=list)
    anteil: float = bereich(50.0, heisst="Anteil in Richtung 1", einheit=PROZENT, ab=0.0, bis=100.0)


@dataclass
class FlaechenlastEintrag(Beschreibung):
    """Eine gleichmaessige Flaechenlast auf einem gezeichneten Umriss, in einem Lastfall."""

    kennung: str = ""
    lastfall: str = ""
    knoten: List[str] = field(default_factory=list)
    wert: float = bereich(2.0, heisst="q", einheit=KN_PRO_M2)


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
    l_x: float = bereich(VERTEILBREITE, heisst="Verteilbreite l_x", einheit=M, ueber=0.0)
    l_y: float = bereich(VERTEILBREITE, heisst="Verteilbreite l_y", einheit=M, ueber=0.0)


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


@dataclass
class DeckendiagrammEintrag(Beschreibung):
    """
    Ein Ergebnisbild der Decke: ein Fall und was es von ihm zeigt -- über
    die ganze Platte, längs eines Schnitts oder in einem Träger, dort M
    und V über seine ganze Breite. Gerechnet wird damit nichts
    -- die Decke rechnet jeden Fall; die Liste sagt nur, welche Bilder
    rechts stehen.
    """

    IM_ORT = "Diagramm"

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
class DeckeEintrag(MitFaellen, BauteilEintrag):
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

    BEZEICHNUNG = "Decke"
    STAMM = "Decke"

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
    lastfaelle: List[LastfallEintrag] = field(default_factory=list)
    kombinationen: List[LastkombinationEintrag] = field(default_factory=list)
    diagramme: List[DeckendiagrammEintrag] = field(default_factory=list)
    verfahren: Verfahren = Verfahren.STREIFEN
    netzweite: float = bereich(NETZWEITE, heisst="Netzweite", einheit=M, ueber=0.0)
    """Nur in der FEM: so weit liegen die Knoten ihres Netzes höchstens auseinander."""

    streifenbreite: float = bereich(0.25, heisst="Streifenbreite", einheit=M, ueber=0.0)
    aufteilung: Aufteilung = Aufteilung.AUTOMATISCH
    anteil: float = bereich(50.0, heisst="Anteil in Richtung 1", einheit=PROZENT, ab=0.0, bis=100.0)
    """Nur bei fester Aufteilung."""

    bandbreite: float = bereich(BANDBREITE, heisst="Breite der Bänder", einheit=M, ueber=0.0)
    """Nur bei automatischer Aufteilung (:mod:`~opencivil.decke.baender`)."""

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    def materialien(self) -> List[str]:
        """Jeder Beton des Projekts, auf den eine Platte zeigt -- jeder einmal."""
        return list(dict.fromkeys(p.beton for p in self.platten if p.beton))

    def lagen(self) -> dict:
        """Kennung -> ``(x, y)`` jedes Knotens, in m."""
        return {k.kennung: (k.x, k.y) for k in self.knoten}

    def schnittlinien(self) -> List[Tuple[str, Punkt, Punkt]]:
        """Je Schnitt seine Kennung und seine Enden, in m -- einer, dem ein Knoten fehlt, nicht."""
        lagen = self.lagen()
        return [(s.kennung, lagen[s.von], lagen[s.bis]) for s in self.schnitte
                if s.von in lagen and s.bis in lagen]

    # -- Zeichnen ohne Oberflaeche --------------------------------------------

    def netz(self) -> Netz:
        return Netz(self, neu=lambda kennung, x, y: DeckenknotenEintrag(kennung, x, y),
                    achsen=("x", "y"))

    def _knoten(self, netz: Netz, ort: Ort) -> str:
        return ort if isinstance(ort, str) else netz.an(float(ort[0]), float(ort[1]))

    def _anlegen(self, liste: str, cls: type, felder: dict, wo: str) -> Any:
        eintrag = lesen(cls, felder, f"Decke '{self.name}': {wo}",
                        cls(kennung=neue_kennung(self, VORSILBEN[liste],
                                                 (e.kennung for e in getattr(self, liste)))))
        getattr(self, liste).append(eintrag)
        return eintrag

    def platte(self, ecken: Sequence[Ort], *, beton: Any, **felder: Any) -> DeckenplatteEintrag:
        """Eine Platte mit diesen Ecken und dem Beton ``beton`` (Eintrag oder Kennung)."""
        netz = self.netz()
        knoten = [self._knoten(netz, e) for e in ecken]
        beton = beton if isinstance(beton, str) else beton.kennung
        return self._anlegen("platten", DeckenplatteEintrag,
                             {"knoten": knoten, "beton": beton, **felder}, "Platte")

    def lager(self, von: Ort, bis: Ort, **felder: Any) -> LinienlagerEintrag:
        """Ein Linienlager von ``von`` nach ``bis`` -- heisst so, weil die Liste ``linienlager`` heisst."""
        netz = self.netz()
        return self._anlegen("linienlager", LinienlagerEintrag,
                             {"von": self._knoten(netz, von), "bis": self._knoten(netz, bis), **felder},
                             "Linienlager")

    def stuetze(self, ort: Ort, **felder: Any) -> StuetzeEintrag:
        return self._anlegen("stuetzen", StuetzeEintrag,
                             {"knoten": self._knoten(self.netz(), ort), **felder}, "Stütze")

    def traeger_legen(self, von: Ort, bis: Ort, **felder: Any) -> TraegerEintrag:
        """Ein Träger von ``von`` nach ``bis`` -- heisst nicht ``traeger``, weil die Liste so heisst."""
        netz = self.netz()
        return self._anlegen("traeger", TraegerEintrag,
                             {"von": self._knoten(netz, von), "bis": self._knoten(netz, bis), **felder},
                             "Träger")

    def zone(self, ecken: Sequence[Ort], **felder: Any) -> ZoneEintrag:
        netz = self.netz()
        return self._anlegen("zonen", ZoneEintrag,
                             {"knoten": [self._knoten(netz, e) for e in ecken], **felder}, "Zone")

    def flaechenlast(self, lastfall: Any, ecken: Sequence[Ort], **felder: Any) -> FlaechenlastEintrag:
        """Eine Flächenlast auf diesem Umriss im Lastfall ``lastfall`` (Eintrag oder Kennung)."""
        netz = self.netz()
        return self._anlegen("flaechenlasten", FlaechenlastEintrag,
                             {"lastfall": kennung_von(lastfall),
                              "knoten": [self._knoten(netz, e) for e in ecken], **felder}, "Flächenlast")

    def linienlast(self, lastfall: Any, von: Ort, bis: Ort, **felder: Any) -> LinienlastEintrag:
        netz = self.netz()
        return self._anlegen("linienlasten", LinienlastEintrag,
                             {"lastfall": kennung_von(lastfall), "von": self._knoten(netz, von),
                              "bis": self._knoten(netz, bis), **felder}, "Linienlast")

    def punktlast(self, lastfall: Any, ort: Ort, **felder: Any) -> PunktlastEintrag:
        return self._anlegen("punktlasten", PunktlastEintrag,
                             {"lastfall": kennung_von(lastfall), "knoten": self._knoten(self.netz(), ort),
                              **felder}, "Punktlast")

    def schnitt(self, von: Ort, bis: Ort) -> DeckenschnittEintrag:
        """Ein Schnitt von ``von`` nach ``bis`` -- längs ihm zeigt ein Ergebnisbild eine Schnittkraft."""
        netz = self.netz()
        return self._anlegen("schnitte", DeckenschnittEintrag,
                             {"von": self._knoten(netz, von), "bis": self._knoten(netz, bis)}, "Schnitt")

    def plattenlast(self, lastfall: Any, platte: Any, wert: float) -> PlattenlastEintrag:
        """
        Die Flächenlast auf der ganzen Platte ``platte`` (Eintrag oder
        Kennung) im Lastfall ``lastfall``, in kN/m² -- je Platte und Lastfall
        eine, wie in der Oberfläche: eine zweite ersetzt die erste.
        """
        p = next((x for x in self.platten if x.kennung == kennung_von(platte)), None)
        if p is None:
            raise ProjektFehler(f"eine Platte '{kennung_von(platte)}' gibt es nicht.",
                                wo=f"Decke '{self.name}'")
        eintrag = lesen(PlattenlastEintrag, {"lastfall": kennung_von(lastfall), "wert": wert},
                        f"Decke '{self.name}': Last auf {p.kennung}", PlattenlastEintrag())
        p.lasten = [q for q in p.lasten if q.lastfall != eintrag.lastfall] + [eintrag]
        return eintrag

    def diagramm(self, fall: Any, groesse: str = "m_x", schnitt: Any = "") -> DeckendiagrammEintrag:
        """
        Ein Ergebnisbild -- ``fall`` ein Lastfall oder eine Kombination,
        ``schnitt`` einer der Schnitte oder Träger (Eintrag oder
        Kennung), ohne ihn die ganze Platte.
        """
        eintrag = lesen(DeckendiagrammEintrag,
                        {"fall": kennung_von(fall), "groesse": groesse, "schnitt": kennung_von(schnitt)},
                        f"Decke '{self.name}', diagramme", DeckendiagrammEintrag())
        self.diagramme.append(eintrag)
        return eintrag

    # -- Die frische Anlage -------------------------------------------------------

    @classmethod
    def neu(cls, kennung: str, name: str) -> "DeckeEintrag":
        """
        Eine frische Decke, wie der Benutzer sie angelegt bekommt: ohne
        Platte, aber mit den Lastfällen eines frischen Balkensystems -- das
        Eigengewicht kommt von selbst -- und nur den Kombinationen der
        Tragsicherheit, GZT und «GZT günstig», ohne GZG: die Streifenmethode
        gilt für die Tragsicherheit (Benutzer, 2026-11-14). Dazu die Bilder
        m_x, m_y, v_0 und die Lagerkräfte der GZT.
        """
        d = cls(kennung=kennung, name=name)
        gzt = d.standardfaelle()
        for groesse in ("m_x", "m_y", "v_0", "lager"):
            d.diagramm(gzt, groesse)
        return d

