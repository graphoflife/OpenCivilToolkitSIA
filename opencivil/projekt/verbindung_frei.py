"""
opencivil/projekt/verbindung_frei.py -- ein selbst zusammengesetzter Stahlknoten, wie die Oberfläche ihn beschreibt.

VERANTWORTUNG:
Die Teile, die Fugen zwischen ihnen und die Kräfte an ihren Enden, je als speicherbare
Datenklasse, und was daraus der Kern bekommt
(:mod:`opencivil.verbindungen.arten.freierknoten`).

WER AUF WEN ZEIGT:
Fugen, Kräfte und das gehaltene Ende nennen ein Teil mit seiner Kennung, eine Kraft ihre
Kombination mit deren Namen. Ist das Teil gelöscht oder noch keines gewählt, steht es grau
da (:meth:`FreierKnotenEintrag.fehlt`): der Rest wird gezeichnet, gerechnet wird erst, wenn
nichts mehr fehlt.

DIE KRÄFTE:
V, N und M einer Kombination wirken am Ende :attr:`~FreierKnotenEintrag.last`; so gehen
auch die aus einem Balkensystem. Was sonst noch wirkt, an anderen Enden oder in den
übrigen Richtungen, steht unter ``kraefte``. V drückt nach unten, an welchem Ende auch immer.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, Dict, Iterator, List, Optional, Tuple

from opencivil.core.einheiten import GRAD, KN, KNM, MM, N_PRO_MM2
from opencivil.core.sprache import T, ohne_punkt
from opencivil.core.wert import kennung_aus
from opencivil.projekt.artteil import Artteil
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich, teil as teil_
from opencivil.projekt.meldung import ProjektFehler
from opencivil.stahlprofile.formen import I_PROFIL, Bauart
from opencivil.stahlprofile.tabelle import profil
from opencivil.verbindungen.arten import freierknoten as am_knoten
from opencivil.verbindungen.frei.fugen import Bohrung, Fugenart
from opencivil.verbindungen.frei.raum import Achsen
from opencivil.verbindungen.frei.teile import Kante, Schnittgroessen, Teil, Teilart, Teilende
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraube, Schraubengroesse

if TYPE_CHECKING:
    from opencivil.projekt.verbindung import VerbindungEintrag


@dataclass
class FreiesTeilEintrag(Beschreibung):
    """Ein Stab oder ein Blech an seinem Platz im Raum."""

    IM_ORT = T("Teil", zusammenhang="knoten")

    kennung: str = ""
    name: str = ""
    art: Teilart = Teilart.STAB
    profil: str = "HEA 200"
    """Nur bei einem Stab gebraucht, wie Breite und Dicke nur bei einem Blech."""

    b: float = bereich(200.0, heisst=T("Breite b"), einheit=MM, ueber=0.0)
    t: float = bereich(12.0, heisst=T("Dicke t"), einheit=MM, ueber=0.0, bis=100.0)
    l: float = bereich(500.0, heisst=T("Länge l"), einheit=MM, ueber=0.0)
    x: float = bereich(0.0, heisst=T("Lage x"), einheit=MM)
    """Der Anfang seiner Achse: x nach rechts, y vom Betrachter weg, z nach oben."""

    y: float = bereich(0.0, heisst=T("Lage y"), einheit=MM)
    z: float = bereich(0.0, heisst=T("Lage z"), einheit=MM)
    neigung: float = bereich(0.0, heisst=T("Neigung"), einheit=GRAD, ab=-180.0, bis=180.0)
    drehung: float = bereich(0.0, heisst=T("Drehung im Grundriss"), einheit=GRAD, ab=-180.0, bis=180.0)
    rolle: float = bereich(0.0, heisst=T("Drehung um die eigene Achse"), einheit=GRAD, ab=-180.0, bis=180.0)

    def fuer_den_kern(self, nummer: int) -> Teil:
        ist_blech = self.art is Teilart.BLECH
        return Teil(self.kennung, self.name or T("Teil {n}", n=nummer),
                    Achsen.aus((self.si("x"), self.si("y"), self.si("z")), self.neigung, self.drehung, self.rolle),
                    self.si("l"), None if ist_blech else profil(self.profil),
                    self.si("b") if ist_blech else 0.0, self.si("t") if ist_blech else 0.0)


@dataclass
class TeilendeEintrag(Beschreibung):
    """Ein Ende eines Teils."""

    teil: str = ""
    """Seine Kennung; leer: noch keines."""

    ende: Teilende = Teilende.ANFANG


@dataclass
class LastendeEintrag(TeilendeEintrag):
    """Ein Ende, an dem etwas wirkt."""

    ende: Teilende = Teilende.ENDE
    weg: float = bereich(0.0, heisst=T("Abstand vom Ende"), einheit=MM, ab=0.0)
    """So weit vor dem Ende gelten die Kräfte: bis zum Gelenk eines Trägers etwa."""


@dataclass
class FreieFugeEintrag(Beschreibung):
    """Nähte oder Schrauben zwischen zwei Teilen."""

    IM_ORT = T("Fuge")

    art: Fugenart = Fugenart.NAHT
    teil: str = ""
    """Das Teil, an dessen Kanten geschweisst wird oder in dessen Mass die Schrauben sitzen."""

    an: str = ""
    """Das Teil, an dem es hängt."""

    anfang: bool = True
    ende: bool = False
    oben: bool = False
    """Nur an einem Blech, wie ``unten``."""

    unten: bool = False
    a: float = bereich(5.0, heisst=T("Kehlnaht a"), einheit=MM, ueber=0.0)
    groesse: Schraubengroesse = Schraubengroesse.M20
    klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8
    fuge: Scherfuge = Scherfuge.GEWINDE
    bohrung: Bohrung = Bohrung.QUER
    x: float = bereich(100.0, heisst=T("Abstand x"), einheit=MM)
    """Vom Anfang des ersten Teils bis zur Mitte des Schraubenbilds, längs."""

    neben: float = bereich(0.0, heisst=T("Neben der Achse"), einheit=MM)
    reihen: int = bereich(2, heisst=T("Schrauben hintereinander"), ab=1, bis=20)
    spalten: int = bereich(1, heisst=T("Schrauben nebeneinander"), ab=1, bis=10)
    p_1: float = bereich(60.0, heisst=T("Abstand p_1"), einheit=MM, ueber=0.0)
    p_2: float = bereich(60.0, heisst=T("Abstand p_2"), einheit=MM, ueber=0.0)

    def kanten(self) -> Tuple[Kante, ...]:
        return tuple(k for k in Kante if getattr(self, k.value))

    def fuer_den_kern(self, paar: Tuple[int, int]) -> am_knoten.Fugenangabe:
        if self.art is Fugenart.NAHT:
            return am_knoten.Fugenangabe(paar, self.art, a=self.si("a"), kanten=self.kanten())
        return am_knoten.Fugenangabe(
            paar, self.art, schraube=Schraube(self.groesse, self.klasse, self.fuge), bohrung=self.bohrung,
            x=self.si("x"), neben=self.si("neben"), reihen=self.reihen, spalten=self.spalten, p_1=self.si("p_1"),
            p_2=self.si("p_2"))


@dataclass
class EndkraftEintrag(LastendeEintrag):
    """Was in einer Kombination an einem Ende sonst noch wirkt, in den Achsen des Teils."""

    IM_ORT = T("Kraft")

    kombination: str = ""
    """Ihr Name."""

    N: float = bereich(0.0, heisst=T("Normalkraft N"), einheit=KN)
    """Zug ist positiv."""

    V_z: float = bereich(0.0, heisst=T("Querkraft V_z"), einheit=KN)
    """In der Höhe des Querschnitts, nach unten positiv -- wie V an jedem der beiden Enden."""

    M_y: float = bereich(0.0, heisst=T("Moment M_y"), einheit=KNM)
    """Mit Zug unten positiv."""

    V_y: float = bereich(0.0, heisst=T("Querkraft V_y"), einheit=KN)
    M_z: float = bereich(0.0, heisst=T("Moment M_z"), einheit=KNM)
    M_x: float = bereich(0.0, heisst=T("Torsion M_x"), einheit=KNM)


@dataclass
class FreierKnotenEintrag(Artteil):
    """Die Teile, ihre Fugen und die Kräfte -- siehe Dateikopf."""

    VORGABEN = am_knoten.VORGABEN

    f_uE: float = bereich(510.0, heisst=T("Schweissgut f_uE"), einheit=N_PRO_MM2, ueber=0.0)
    teile: List[FreiesTeilEintrag] = field(default_factory=list)
    fugen: List[FreieFugeEintrag] = field(default_factory=list)
    gehalten: TeilendeEintrag = teil_(TeilendeEintrag, heisst=T("Gehalten"))
    last: LastendeEintrag = teil_(LastendeEintrag, heisst=T("Kräfte der Kombinationen"))
    kraefte: List[EndkraftEintrag] = field(default_factory=list)

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        return (self,)

    # -- Fuer den Kern --------------------------------------------------------

    @property
    def _stellen(self) -> Dict[str, int]:
        return {x.kennung: i for i, x in enumerate(self.teile)}

    def _ende(self, e: TeilendeEintrag) -> Optional[Tuple[int, Teilende]]:
        i = self._stellen.get(e.teil)
        return None if i is None else (i, e.ende)

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Mit Profilen, die es gibt (:meth:`regeln_der_art`) -- was auf kein Teil zeigt, fehlt noch."""
        wo = self._stellen
        last = self._ende(self.last)
        lasten: Dict[str, List[am_knoten.Last]] = {}
        for x in self.kraefte:
            if x.teil in wo:
                lasten.setdefault(kennung_aus(x.kombination), []).append(am_knoten.Last.nach_unten(
                    wo[x.teil], x.ende, x.si("weg"),
                    Schnittgroessen(*(x.si(z) for z in ("N", "V_y", "V_z", "M_x", "M_y", "M_z")))))
        return {"teile": tuple(x.fuer_den_kern(i) for i, x in enumerate(self.teile, 1)),
                "fugen": tuple(x.fuer_den_kern((wo[x.teil], wo[x.an])) for x in self.fugen
                               if x.teil in wo and x.an in wo),
                "gehalten": self._ende(self.gehalten), "last": None if last is None else (*last, self.last.si("weg")),
                "lasten": lasten}

    def fehlt(self, eintrag: "VerbindungEintrag") -> str:
        """Was noch auf kein Teil oder keine Kombination zeigt, ein Satzteil -- sonst leer."""
        wo = self._stellen
        if not wo:
            return T("noch kein Teil")
        for i, x in enumerate(self.fugen, 1):
            if x.teil not in wo or x.an not in wo:
                return T("bei Fuge {n} ist noch nicht gewählt, welche zwei Teile sie verbindet", n=i)
        aktive = [k for k in eintrag.kombinationen if k.aktiv]
        if self.last.teil not in wo and any(k.V or k.N or k.M for k in aktive):
            return T("noch nicht gewählt, an welchem Ende V, N und M der Kombinationen wirken")
        namen = {kennung_aus(k.name) for k in eintrag.kombinationen}
        for i, x in enumerate(self.kraefte, 1):
            if x.teil not in wo:
                return T("bei Kraft {n} ist noch nicht gewählt, an welchem Teil sie wirkt", n=i)
            if kennung_aus(x.kombination) not in namen:
                return T("bei Kraft {n} ist noch keine Kombination gewählt, die es gibt", n=i)
        return ""

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        kennungen = [x.kennung for x in self.teile]
        if len(set(kennungen)) < len(kennungen):
            yield ProjektFehler(T("zwei Teile haben dieselbe Kennung"), wo=wo, falsch=True)
        for x in self.teile:
            if x.art is Teilart.STAB:
                yield from nur_gerade_waende(x.profil, wo)
        for i, f in enumerate(self.fugen, 1):
            if f.teil and f.teil == f.an:
                yield ProjektFehler(T("Fuge {n} verbindet ein Teil mit sich selbst", n=i), wo=wo, falsch=True)
        for x in (self.last, *self.kraefte):
            i = self._stellen.get(x.teil)
            if i is not None and x.weg > self.teile[i].l:
                yield ProjektFehler(T("die Kraft an «{teil}» gilt {weg:.0f} mm vor seinem Ende, und es ist nur {l:.0f} "
                                      "mm lang", teil=self.teile[i].name, weg=x.weg, l=self.teile[i].l),
                                    wo=wo, falsch=True)
        halt = self._ende(self.gehalten)
        if halt is not None and any(self._ende(x) == halt for x in (self.last, *self.kraefte)):
            yield ProjektFehler(T("am gehaltenen Ende wirkt eine Kraft – sie ginge nirgends durch den Knoten"), wo=wo,
                                falsch=True)


def nur_gerade_waende(name: str, wo: str) -> Iterator[ProjektFehler]:
    """Das Profil gibt es, und es besteht aus ebenen Wänden: ein I-Profil oder ein Rechteckrohr."""
    try:
        form = profil(name).form
    except KeyError as grund:
        yield ProjektFehler(ohne_punkt(grund.args[0]), wo=wo, falsch=True)
        return
    if form is not I_PROFIL and form.bauart is not Bauart.KASTEN:
        yield ProjektFehler(T("{profil} geht an diesem Knoten nicht: es braucht ebene Wände, ein I-Profil oder ein "
                              "Rechteckrohr", profil=name), wo=wo, falsch=True)


def startknoten() -> FreierKnotenEintrag:
    """
    Zum Anfangen: ein Träger, der schräg an einer Stütze ankommt, mit drei Schrauben an ihrem Blech.
    V, N und M gelten bei den Schrauben, wie an einem Gelenk.
    """
    return FreierKnotenEintrag(
        teile=[FreiesTeilEintrag(kennung="T1", name=T("Stütze"), profil="HEB 200", l=1000.0, z=-500.0, neigung=90.0),
               FreiesTeilEintrag(kennung="T2", name=T("Blech"), art=Teilart.BLECH, b=220.0, t=15.0, l=150.0, x=100.0),
               FreiesTeilEintrag(kennung="T3", name=T("Träger"), profil="IPE 240", l=500.0, x=135.0, y=10.6,
                                 neigung=10.0)],
        fugen=[FreieFugeEintrag(teil="T2", an="T1"),
               FreieFugeEintrag(art=Fugenart.SCHRAUBEN, teil="T3", an="T2", x=60.0, reihen=1, spalten=3)],
        gehalten=TeilendeEintrag("T1"), last=LastendeEintrag("T3", weg=440.0))
