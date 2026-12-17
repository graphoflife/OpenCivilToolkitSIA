"""
opencivil/projekt/staebe.py -- der Baukasten eines Stabwerks, eben und im Raum.

VERANTWORTUNG:
Was das 2D- und das 3D-Balkensystem gleich tun (:class:`MitStaeben`):
Knoten an gleichen Koordinaten zusammenfuehren; Linien, Lager, Materialien,
Querschnitte, Lasten und Diagramme ohne Oberflaeche anlegen; eine Linie
finden, messen, teilen und umkehren. Die Vorsilben und Namen der Teile
stehen in einer Tafel wie bei den Bauteilen in der Ebene (:func:`stabteile`).
Welche Klassen die Teile haben und wie die Achsen heissen, sagt die
Beschreibung, die ihn nimmt
(:class:`~opencivil.projekt.balkensystem.BalkensystemEintrag`,
:class:`~opencivil.projekt.balkensystem3d.Balkensystem3dEintrag`). Bis
2026-11-15 stand er im 2D-Balkensystem allein.

GEOMETRIE FUER SICH:
Das Balkensystem analytisch
(:class:`~opencivil.projekt.balkensystem_analytisch.BalkensystemAnalytischEintrag`)
hat weder Material noch Querschnitt. Es nimmt nur den Teil, der von Knoten,
Linien, Lagern und Lasten handelt (:class:`MitStabnetz`), und rechnet mit
genauen Bruechen statt mit Kommazahlen: wie eine gespeicherte Zahl zur
Zahl wird, mit der er rechnet, und zurueck, sagt jede Beschreibung selbst
(:meth:`MitStabnetz._zahl`, :meth:`MitStabnetz._gespeichert`).

TEILEN UND UMKEHREN:
Die Lasten gehen mit ihrer Linie. Beim Teilen liegt eine verteilte Last
danach auf beiden Haelften, mit dem Wert an der Schnittstelle; eine
Einzellast bleibt, wo sie steht. Beim Umkehren bleiben die Lasten, wo sie
wirken: ihre Stellen gespiegelt, Anfangs- und Endwert getauscht, und eine
Richtung, die an der Linie haengt, mit umgekehrtem Vorzeichen -- welche,
sagt die Beschreibung (:meth:`MitStaeben._kehrt_um`).

QUERSCHNITTE:
Ein Querschnitt der Staebe ist in beiden Systemen nach Vorlage, ein
Stahlprofil aus der Tabelle, mit Kennwerten von Hand oder aus einer Platte
oder Querschnittsanalyse des Projekts (:class:`StabquerschnittBasis`);
welche Kennwerte, sagt das System. Seit 2026-11-18 nimmt ihn auch das
3D-Balkensystem aus einer Platte oder Analyse (Benutzer: «genau gleich,
einfach einmal in 3D»).
"""

from __future__ import annotations

import copy
import math
from dataclasses import dataclass, field, replace
from typing import Any, ClassVar, Dict, Iterator, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.einheiten import KN, KNM
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl
from opencivil.nachweis.rechenwahl import FASERARTEN
from opencivil.projekt.eintraege import Beschreibung, JeMaterial
from opencivil.projekt.faelle import kennung_von
from opencivil.projekt.felder import bereich, einer_von, je_material, teil
from opencivil.projekt.meldung import ProjektFehler, element_ort, ort
from opencivil.querschnitt.gesetzwahl import Rechenart, Werkstoffsatz
from opencivil.projekt.netz import LINIE, PUNKT, Netz, Ort, Teilart, neue_kennung
from opencivil.stahlprofile import tabelle
from opencivil.stabwerk import querschnitte as qs
from opencivil.stabwerk.modell import Lastart
from opencivil.stabwerk.stabquerschnitt import Kennwert

#: Ein Punkt in m, mit so vielen Koordinaten, wie das System Achsen hat.
Punkt = Tuple[float, ...]


class Querschnittsart(Wahl):
    """
    Woher die Kennwerte eines Stabquerschnitts kommen. Aufgeloest wird die
    Art einmal, im Aufbau: je Art eine Klasse
    (:mod:`opencivil.stabwerk.stabquerschnitt`).
    """

    VORLAGE = "vorlage"
    PROFIL = "profil"
    KENNWERTE = "kennwerte"
    PLATTE = "platte"
    ANALYSE = "analyse"

    @property
    def beschriftung(self) -> str:
        return {
            Querschnittsart.VORLAGE: T("nach Vorlage"),
            Querschnittsart.PROFIL: T("ein Stahlprofil aus der Tabelle"),
            Querschnittsart.KENNWERTE: T("Kennwerte von Hand"),
            Querschnittsart.PLATTE: T("aus einer Platte"),
            Querschnittsart.ANALYSE: T("aus einer Querschnittsanalyse"),
        }[self]

    @property
    def kurz(self) -> str:
        """
        Fuer den Schalter und die Zeile des Querschnitts -- der lange Name
        steht im Titel des Schalters. «QS Analyse», nicht «Analyse»: im
        Balkensystem heisst auch die Statik-Analyse so (Benutzer, 2026-11-16).
        Ohne «Aus»: der Schalter steht unter «A und I aus» (Benutzer,
        2026-11-18).
        """
        return {
            Querschnittsart.VORLAGE: T("Vorlage"),
            Querschnittsart.PROFIL: T("Profil"),
            Querschnittsart.KENNWERTE: T("Kennwerte"),
            Querschnittsart.PLATTE: T("Platte"),
            Querschnittsart.ANALYSE: T("QS Analyse"),
        }[self]

    @property
    def quelle(self) -> Optional["Quelle"]:
        """
        Das Bauteil des Projekts, aus dem er seine Werte nimmt -- keines bei
        einer Form (:data:`QUELLEN`).
        """
        return QUELLEN.get(self)

    @property
    def aus_bauteil(self) -> bool:
        """
        Ob er ein Bauteil des Projekts nimmt, eine Platte oder eine
        Querschnittsanalyse. Nur dann bringt er ein Material mit, den Beton
        des Bauteils, und nur dann hat er ein E_eq -- eine
        Momenten-Kruemmungs-Linie mit ihrer Bewehrung, bei einer Platte immer
        in x-Richtung, Zug unten (Benutzer, 2026-10-24). Einer nach Vorlage,
        aus der Tabelle oder von Hand ist nur eine Form.
        """
        return self.quelle is not None


@dataclass(frozen=True)
class Quelle:
    """
    Das Bauteil des Projekts, aus dem ein Querschnitt seine Werte nimmt
    (:attr:`Querschnittsart.quelle`). Bis 2026-12-11 stand jede Angabe dazu
    in einer eigenen Tafel, und die Oberflaeche schrieb sie nach: fuenfmal
    «ist es eine Platte?», und was keine war, galt als Analyse.
    """

    feld: str
    """Das Feld des Querschnitts mit der Kennung des Bauteils: ``platte``."""

    art: str
    """Die Bauteilart, ihr Name im Aufbau (:attr:`~opencivil.projekt.aufbau.Bauteilart.name`)."""

    heisst: str
    """Wie eines in Meldungen heisst: «Platte»."""

    moment: str
    """Wie das Moment zieht, bei dem das E_eq des Querschnitts gilt (:class:`ModulEintrag`)."""


#: Je Art eines Querschnitts aus einem Bauteil, woraus sie ihre Werte nimmt.
QUELLEN: Dict[Querschnittsart, Quelle] = {
    Querschnittsart.PLATTE: Quelle("platte", "platte", T("Platte"),
                                   T("bei einer Platte in x-Richtung mit Zug unten, nicht "
                                     "negativ")),
    Querschnittsart.ANALYSE: Quelle("analyse", "querschnittsanalyse", T("Querschnittsanalyse"),
                                    T("positiv zieht es unten, an der gestrichelten Faser")),
}


#: Womit ein Stab rechnet, der das Material seines Querschnitts nimmt: E₀,
#: das E_cm des Betons, den der Querschnitt mitbringt, oder das E_eq der
#: Platte oder Querschnittsanalyse bei N und M (Benutzer, 2026-10-24).
#: Einen E-Modul von Hand hat ein Querschnitt nicht mehr -- den hat ein
#: eigenes Material.
E_MODULE = ("e0", "e_eq")

#: Das Material einer Linie, das ihr Querschnitt mitbringt: der Beton der
#: Platte oder der Querschnittsanalyse (Benutzer, 2026-10-23). Es kann keine
#: Kennung eines Materials sein -- die beginnen mit «M» und einer Zahl.
MATERIAL_DES_QUERSCHNITTS = "querschnitt"


@dataclass
class ModulEintrag(Beschreibung, JeMaterial):
    """
    Wie das E_eq eines Querschnitts aus einer Platte oder Querschnittsanalyse
    entsteht: bei ``N`` und ``M``, Zug positiv und ``M > 0`` mit Zug unten --
    auf der gestrichelten Faser des Stabs, im Raum an der Seite +z, wo M_y
    zieht; bei einer Platte immer in x-Richtung, und ``M`` zieht unten
    (Benutzer, 2026-10-24). Gerechnet wie eine Momenten-Kruemmungs-Linie
    ihrer Spannung-Dehnung-Analyse, mit Kriechzahl, Werten je Material und
    Rechenart je Beton wie dort (Benutzer, 2026-10-23, je Material
    2026-11-20, je Beton 2026-11-25).
    """

    N: float = bereich(0.0, heisst="N für E_eq", einheit=KN)
    M: float = bereich(0.0, heisst="M für E_eq", einheit=KNM)
    kriechzahl: float = bereich(0.0, heisst=T("Kriechzahl φ"), ab=0.0)
    werkstoffsaetze: Dict[str, Werkstoffsatz] = je_material(Werkstoffsatz.BEMESSUNG)
    rechenarten: Dict[str, Rechenart] = je_material(Rechenart.PARABEL, FASERARTEN)


@dataclass
class StabquerschnittBasis(Beschreibung):
    """
    Ein Querschnitt der Staebe: nach Vorlage mit Massen in mm (``masse``),
    ein Stahlprofil aus der Tabelle (``profil``), mit Kennwerten von Hand
    (``kennwerte``) oder aus einer Platte oder Querschnittsanalyse des
    Projekts (``platte``, ``analyse``). E und G kommen vom Material des
    Stabs; nimmt der das Material des Querschnitts, sagt ``e_modul``, welches E.

    Jede Art hat ihre eigenen Felder: wer umschaltet, setzt nur ``art``, und
    nach dem Zurueckschalten stehen die alten Zahlen wieder da (Benutzer,
    2026-11-19). Bis dahin teilten sich die Arten ``masse`` und ``bezug``,
    und die Oberflaeche raeumte beim Umschalten ab, was :meth:`fehler` sonst
    abwies -- dreimal nachgebessert.
    """

    IM_ORT = T("Querschnitt")

    KENNWERTE: ClassVar[Tuple[Kennwert, ...]]
    """Die Kennwerte von Hand, wie die Rechnung sie nimmt -- mit ihrer Grenze."""

    kennung: str = ""
    name: str = ""
    art: Querschnittsart = einer_von(tuple(Querschnittsart), Querschnittsart.VORLAGE)
    vorlage: str = einer_von((v.schluessel for v in qs.VORLAGEN), qs.RECHTECK.schluessel)
    masse: Dict[str, float] = field(default_factory=dict)
    """Die Masse der Vorlage in mm -- was fehlt, gilt mit ihrer Vorgabe."""

    kennwerte: Dict[str, float] = field(default_factory=dict)
    """``A`` in mm², Traegheitsmomente in 10⁶ mm⁴ -- welche, sagt :attr:`KENNWERTE`."""

    profil: str = "IPE 300"
    """
    Der Name des Stahlprofils (:mod:`opencivil.stahlprofile.tabelle`), aus
    Vollstahl mit seinen Massen: «FL 100 x 10». Kein Wahlfeld, damit die
    Meldung nicht alle Profile aufzaehlt: einen Namen, der nicht geht, meldet
    der Aufbau mit dem Grund, wie eine Platte, die es nicht gibt.
    """

    platte: str = ""
    """Die Kennung der Platte, aus der er kommt."""

    analyse: str = ""
    """Die Kennung der Querschnittsanalyse, aus der er kommt."""

    e_modul: str = einer_von(E_MODULE, "e0")
    """
    Welches E ein Stab hat, der das Material dieses Querschnitts nimmt:
    ``e0`` -- E_cm seines Betons -- oder ``e_eq``, wie ``eq`` sagt. Ein
    Material bringt nur einer aus einer Platte oder Analyse mit; bei einer
    Form wartet die Wahl, bis er zurueckschaltet.
    """

    eq: ModulEintrag = teil(ModulEintrag, heisst="E_eq")
    """Wie das E_eq entsteht -- es gilt nur bei ``e_modul = "e_eq"``."""

    @classmethod
    def neu(cls, *, sprache: str = "de") -> "StabquerschnittBasis":
        """
        Ein frischer Querschnitt, wie die Oberflaeche ihn anlegt: ein Rechteck
        mit seinen Vorgaben. Er benennt nichts, ``sprache`` gilt nicht.
        """
        return cls(masse=qs.RECHTECK.vorgaben())

    @property
    def bezug(self) -> str:
        """Die Kennung der Platte oder Analyse, aus der er kommt -- leer bei einer Form."""
        quelle = self.art.quelle
        return getattr(self, quelle.feld) if quelle else ""

    @property
    def biegeachse(self) -> Optional[Any]:
        """
        Um welche Achse sich ein Profil im ebenen Rahmen biegt, eine
        :class:`~opencivil.projekt.balkensystem.Profilachse` -- hier keine:
        im Raum biegt es sich um beide.
        """
        return None

    def stabvorlage(self) -> qs.Stabvorlage:
        return qs.vorlage(self.vorlage)

    def masse_mit_vorgaben(self) -> Dict[str, float]:
        """Die Masse der Vorlage -- was fehlt, mit ihrer Vorgabe."""
        return {**self.stabvorlage().vorgaben(), **self.masse}

    def fehler(self) -> Optional[str]:
        """
        Was an Massen, Kennwerten oder der Wahl nicht geht -- ``None``, wenn
        alles geht. Ohne gewaehlte Platte oder Analyse rechnet der Querschnitt
        nicht, das Projekt schon -- bis 2026-11-19 scheiterte daran das ganze
        Projekt, gleich nach dem Umschalten, und die Oberflaeche zeigte weiter
        die Werte der vorherigen Art.
        """
        if self.art.aus_bauteil and not self.bezug:
            return T("noch keine {self.art.quelle.heisst} gewählt.", self=self)
        return self._widerspruch({**{k.kurzname: 0.0 for k in self.KENNWERTE}, **self.kennwerte})

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Was an Massen oder Kennwerten falsch ist (:meth:`_widerspruch`) --
        vor dem Rechnen und am Feld, bevor es eine Zahl nimmt
        (``eintrag_pruefen`` im Dienst). Ein Kennwert, der noch fehlt, ist
        nicht falsch: er gilt als null, und der Querschnitt sagt es am Ort
        (:meth:`fehler`), waehrend das System ohne ihn rechnet. Bis
        2026-12-11 sah das erst das Bauen, und das Feld kannte die Grenzen
        aus einer eigenen Angabe.
        """
        if (grund := self._widerspruch(self.kennwerte)) is not None:
            yield ProjektFehler(grund, wo=wo, falsch=True)

    def _widerspruch(self, kennwerte: Mapping[str, float]) -> Optional[str]:
        """
        Was an Massen oder an ``kennwerte`` nicht geht -- ``None``, wenn
        alles geht. Ein Mass, das die Vorlage nicht kennt, ist ein
        Tippfehler: bis 2026-10-16 stand ``B=500`` still da, und gerechnet
        wurde mit b = 300.
        """
        if self.art is Querschnittsart.VORLAGE:
            vorlage = self.stabvorlage()
            fremd = [k for k in self.masse if k not in vorlage.vorgaben()]
            if fremd:
                return T("ein Mass «{mass}» gibt es bei «{vorlage}» nicht. Möglich sind: "
                         "{moeglich}.", mass=fremd[0], vorlage=vorlage.name,
                         moeglich=verbunden(list(vorlage.vorgaben()), ", "))
            return vorlage.pruefen(self.masse_mit_vorgaben())
        if self.art is Querschnittsart.KENNWERTE:
            namen = [k.kurzname for k in self.KENNWERTE]
            fremd = [k for k in kennwerte if k not in namen]
            if fremd:
                return T("einen Kennwert «{kennwert}» gibt es nicht. Möglich sind: {moeglich}.",
                         kennwert=fremd[0], moeglich=verbunden(namen, ", "))
            for k in self.KENNWERTE:
                if k.kurzname in kennwerte and (grund := k.bereich.grund(kennwerte[k.kurzname])):
                    return grund
        return None


def netzteile(linie: type, lager: type, knotenlast: type) -> Tuple[Teilart, ...]:
    """
    Die Teile eines gezeichneten Stabwerks mit Kennung (:attr:`MitStabnetz.TEILE`),
    aus den Klassen seiner Art -- eben, im Raum und analytisch mit denselben
    Vorsilben und Namen. Im Zeichenfenster sind es Linien, Lager und Lasten
    an Knoten; eine Last auf einer Linie zaehlt mit diesen und hat ihre
    Vorsilbe (:meth:`MitStabnetz.teile_der`). Bis 2026-12-11 schrieben Kern
    und Seite die Vorsilben je selbst, an 13 und an 9 Stellen.
    """
    return (
        Teilart("linien", linie, "L", T("Linie"), T("Linien"), LINIE),
        Teilart("lager", lager, "A", T("Lager"),
                T("Lager", zusammenhang="mehrzahl"), PUNKT),
        Teilart("knotenlasten", knotenlast, "P", T("Last"), T("Lasten"), PUNKT),
    )


def stabteile(linie: type, lager: type, knotenlast: type, material: type,
              querschnitt: type) -> Tuple[Teilart, ...]:
    """
    Die Teile eines Stabwerks mit Material und Querschnitt
    (:attr:`MitStaeben.TEILE`): die des gezeichneten Netzes
    (:func:`netzteile`), dazu Materialien und Querschnitte, die man nicht
    zeichnet.
    """
    return (
        *netzteile(linie, lager, knotenlast),
        Teilart("stabmaterialien", material, "M", T("Material"), T("Materialien"), None),
        Teilart("querschnitte", querschnitt, "Q", T("Querschnitt"), T("Querschnitte"), None),
    )


class MitStabnetz:
    """
    Der Baukasten eines gezeichneten Stabwerks ohne Material und
    Querschnitt -- fuer eine Beschreibung mit ``knoten``, ``linien``,
    ``lager``, ``knotenlasten`` und ``diagramme``. Die Klassen ihrer Teile,
    die Achsen und die Arten der Lager stehen in ihr als Klassenattribute;
    wie sie ihre Zahlen speichert, sagen :meth:`_zahl` und
    :meth:`_gespeichert` (siehe Dateikopf).
    """

    BEZEICHNUNG: str
    ACHSEN: Tuple[str, ...]
    """Wie die Koordinaten eines Knotens heissen -- ``("x", "z")`` in der Ebene."""

    LASTEN = ("linien.lasten", "knotenlasten")
    """Wo seine Lasten stehen (:attr:`~opencivil.projekt.faelle.MitFaellen.LASTEN`)."""

    LAGERFELDER: Tuple[str, ...]
    """
    Die Richtungen eines Lagers, in der Folge der Vorwahlen in
    :attr:`LAGERARTEN` -- Felder des Lagers wie des Lagers im Rechenkern.
    """

    LAGERARTEN: Mapping[str, Tuple[str, ...]]
    """Die Vorwahlen eines Lagers -- je Richtung frei oder fest."""

    LINIENLAGER: Tuple[str, ...]
    """Die Richtungen eines Linienlagers -- Felder der Linie wie des Stabs im Rechenkern."""

    NEUE_DIAGRAMME: Tuple[str, ...]
    """Was ein frisches System von der GZT zeigt -- dazu die Verschiebung der GZG."""

    LAUFRICHTUNGEN: Tuple[Tuple[float, ...], ...]
    """
    Wohin eine neue Linie laeuft, wie herum sie auch gezeichnet ist: in die
    erste dieser Richtungen, auf der sie nicht senkrecht steht. Keine: wie
    gezeichnet. Die Oberflaeche legt danach Anfang und Ende.
    """

    TEILE: Tuple[Teilart, ...]
    """Die Arten seiner Teile mit Kennung, gebaut aus den Klassen unten (:func:`stabteile`)."""

    KNOTEN: type
    LINIE: type
    LAGER: type
    STABLAST: type
    KNOTENLAST: type
    DIAGRAMM: type

    STELLE_GANZ: Any = 100.0
    """
    Wo eine Last am Ende ihrer Linie steht: bei 100 % -- im Balkensystem
    analytisch bei 1, die Stelle ist dort ein Anteil der Laenge.
    """

    name: str
    knoten: List[Any]
    linien: List[Any]
    lager: List[Any]
    knotenlasten: List[Any]
    diagramme: List[Any]

    # -- Zahlen ---------------------------------------------------------------

    def _zahl(self, wert: Any) -> Any:
        """
        Eine gespeicherte Zahl -- eine Koordinate, ein Lastwert, eine Stelle
        --, wie gerechnet wird: hier als Kommazahl.
        """
        return float(wert)

    def _gespeichert(self, zahl: Any) -> Any:
        """Eine gerechnete Zahl, wie sie gespeichert wird -- hier, wie sie ist."""
        return zahl

    def _mal(self, wert: Any, faktor: int) -> Any:
        """
        Eine gespeicherte Zahl mal 1 oder -1 -- mal 1 bleibt sie, wie sie
        dasteht: ein «0.25» wird nicht zu «1/4».
        """
        return wert if faktor == 1 else self._gespeichert(faktor * self._zahl(wert))

    # -- Zugriff -------------------------------------------------------------

    @property
    def wo(self) -> str:
        """Wie das System in einer Meldung heisst: «Balkensystem 'Rahmen'»."""
        return ort(type(self), {"name": self.name})

    def linie_von(self, kennung: str) -> Any:
        for l in self.linien:
            if l.kennung == kennung:
                return l
        raise ProjektFehler(T("eine Linie «{kennung}» gibt es nicht.", kennung=kennung), wo=self.wo)

    def enden(self, linie: Any) -> Tuple[Punkt, Punkt]:
        """Anfang und Ende einer Linie, in den Zahlen, mit denen gerechnet wird (:meth:`_zahl`)."""
        netz = self.netz()
        a, b = netz.lage(linie.von), netz.lage(linie.bis)
        if a is None or b is None:
            raise ProjektFehler(T("{linie.kennung} verweist auf einen Knoten, den es nicht gibt.",
                                  linie=linie), wo=self.wo)
        return a, b

    def laenge(self, linie: Any) -> float:
        return math.dist(*self.enden(linie))

    def anteil_auf(self, kennung: str, punkt: Sequence[Any]) -> Any:
        """
        Wo ein Punkt auf einer Linie liegt, als Anteil ihrer Laenge ab dem
        Anfang -- auf die Linie gelotet. Im Balkensystem analytisch genau:
        ein Bruch, auch auf einer schraegen Linie.
        """
        a, b = self.enden(self.linie_von(kennung))
        d = [pb - pa for pa, pb in zip(a, b)]
        n = sum(x * x for x in d)
        if not n:
            return 0 * n
        return sum((self._zahl(p) - pa) * x for p, pa, x in zip(punkt, a, d)) / n

    # -- Zeichnen ohne Oberflaeche --------------------------------------------

    def netz(self) -> Netz:
        return Netz(self, neu=self._neuer_knoten, achsen=self.ACHSEN, zahl=self._zahl)

    def _neuer_knoten(self, kennung: str, *lage: Any) -> Any:
        """Ein neuer Knoten an ``lage``, in den Zahlen, mit denen gerechnet wird."""
        return self.KNOTEN(kennung, *(self._gespeichert(c) for c in lage))

    def _knoten(self, netz: Netz, ort: Ort) -> str:
        return ort if isinstance(ort, str) else netz.an(*ort)

    def teilart(self, liste: str) -> Teilart:
        """Die Art der Teile der Liste ``liste``."""
        return next(art for art in self.TEILE if art.liste == liste)

    def teile_der(self, art: Teilart) -> List[Any]:
        """
        Die Teile einer Art -- bei den Lasten auch die auf den Linien: sie
        zaehlen mit denen an Knoten und tragen dieselbe Vorsilbe.
        """
        return self.alle_lasten() if art.liste == "knotenlasten" else getattr(self, art.liste)

    def _neue_kennung(self, liste: str) -> str:
        """Die Kennung eines neuen Teils der Liste ``liste`` -- eine Last: ``knotenlasten``."""
        art = self.teilart(liste)
        return neue_kennung(self, art.vorsilbe, (e.kennung for e in self.teile_der(art)))

    def _gelesen(self, cls: type, roh: Dict[str, Any], liste: str, neben: Sequence[Any]) -> Any:
        """
        Ein neues Element der Liste ``liste`` aus ``roh``, gelesen wie aus der
        Datei -- und gemeldet, wie die Datei es nennte: «L3», «Material
        'Beton'» (:func:`~opencivil.projekt.meldung.element_ort`). ``neben`` sind
        die Elemente, zu denen es kommt.
        """
        return cls.aus_dict(roh, element_ort(roh, cls, self.wo, liste, len(neben)))

    def linie(self, von: Ort, bis: Ort, **felder: Any) -> Any:
        """Eine Linie von ``von`` nach ``bis`` -- weitere Felder wie die Klasse der Linien."""
        netz = self.netz()
        eintrag = self._gelesen(self.LINIE, {
            "kennung": self._neue_kennung("linien"),
            "von": self._knoten(netz, von), "bis": self._knoten(netz, bis), **felder},
            "linien", self.linien)
        self.linien.append(eintrag)
        return eintrag

    def lager_an(self, ort: Ort, art: str = "gelenkig", **felder: Any) -> Any:
        """Ein Lager -- eine der :attr:`LAGERARTEN`, einzelne Felder darueber."""
        if art not in self.LAGERARTEN:
            raise ProjektFehler(T("Eine Lagerart «{art}» gibt es nicht. Möglich sind: {moeglich}.",
                                  art=art, moeglich=", ".join(self.LAGERARTEN)))
        eintrag = self._gelesen(self.LAGER, {
            "kennung": self._neue_kennung("lager"),
            "knoten": self._knoten(self.netz(), ort),
            **dict(zip(self.LAGERFELDER, self.LAGERARTEN[art])), **felder},
            "lager", self.lager)
        self.lager.append(eintrag)
        return eintrag

    def diagramm(self, fall: Any, groesse: str) -> Any:
        """Ein Diagramm der Statik-Analyse -- ``fall`` ein Lastfall oder eine Kombination."""
        eintrag = self._gelesen(self.DIAGRAMM, {"fall": kennung_von(fall), "groesse": groesse},
                                "diagramme", self.diagramme)
        self.diagramme.append(eintrag)
        return eintrag

    def stablast(self, lastfall: Any, linie: Any, art: Lastart = Lastart.LINIENLAST,
                 wert: Any = None, **felder: Any) -> Any:
        """
        Eine Last auf einer Linie -- ``wert`` ist ``wert_a``, ohne ihn die
        Vorgabe der Klasse; Felder wie die Klasse der Stablasten.
        """
        ziel = self.linie_von(kennung_von(linie))
        eintrag = self._gelesen(self.STABLAST, {
            "kennung": self._neue_kennung("knotenlasten"),
            "lastfall": kennung_von(lastfall), "art": art,
            **({} if wert is None else {"wert_a": wert}), **felder},
            "lasten", ziel.lasten)
        ziel.lasten.append(eintrag)
        return eintrag

    def knotenlast(self, lastfall: Any, ort: Ort, wert: Any = None, **felder: Any) -> Any:
        """
        Eine Last an einem Knoten -- eine Kraft oder, ``art="moment"``, ein
        Moment; ``art="verschiebung"`` oder ``"verdrehung"`` ein Lager, das
        sich bewegt. Ohne ``wert`` die Vorgabe der Klasse; Felder wie sie.
        """
        eintrag = self._gelesen(self.KNOTENLAST, {
            "kennung": self._neue_kennung("knotenlasten"),
            "knoten": self._knoten(self.netz(), ort), "lastfall": kennung_von(lastfall),
            **({} if wert is None else {"wert": wert}), **felder},
            "knotenlasten", self.knotenlasten)
        self.knotenlasten.append(eintrag)
        return eintrag

    # -- Teilen und Umkehren ----------------------------------------------------

    def teilen_bei(self, kennung: str, anteil: Any) -> Any:
        """
        Teilt eine Linie bei ``anteil`` ihrer Laenge ab dem Anfang (0.5: in
        der Mitte) -- siehe :meth:`_geteilt`. Gibt die neue zweite Haelfte
        zurueck.
        """
        linie = self.linie_von(kennung)
        a, b = self.enden(linie)
        if not 0 < anteil < 1:
            raise ProjektFehler(T("{linie.kennung} lässt sich nur zwischen Anfang und Ende "
                                  "teilen.", linie=linie), wo=self.wo)
        return self._geteilt(linie, anteil, tuple(pa + (pb - pa) * anteil
                                                  for pa, pb in zip(a, b)))

    def _geteilt(self, linie: Any, anteil: Any, schnitt: Sequence[Any]) -> Any:
        """
        Teilt ``linie`` bei ``anteil`` ihrer Laenge, am Punkt ``schnitt``: sie
        endet dort, und eine neue laeuft weiter zum alten Ende -- mit ihren
        Eigenschaften. Die Lasten gehen mit: eine verteilte liegt danach auf
        beiden Haelften, mit dem Wert an der Schnittstelle, die auf der
        zweiten mit einer eigenen Kennung; eine Einzellast bleibt dort, wo
        sie steht, ihre Stelle bezogen auf die neue Haelfte. Das Gelenk am
        Ende wandert mit ans neue Ende; an der Schnittstelle ist die Linie
        durchlaufend.
        """
        knoten = self._knoten(self.netz(), tuple(schnitt))
        zweite = copy.deepcopy(linie)
        zweite.kennung = self._neue_kennung("linien")
        zweite.von, zweite.gelenk_anfang = knoten, False
        linie.bis, linie.gelenk_ende = knoten, False
        ganz = self.STELLE_GANZ
        erste_lasten, zweite_lasten = [], []
        for last in linie.lasten:
            if not last.verteilt:
                stelle = self._zahl(last.stelle)
                if stelle <= ganz * anteil:
                    erste_lasten.append(replace(last, stelle=self._gespeichert(stelle / anteil)))
                else:
                    zweite_lasten.append(replace(last, stelle=self._gespeichert(
                        (stelle - ganz * anteil) / (1 - anteil))))
                continue
            mitte = None
            if last.wert_b is not None:
                wa = self._zahl(last.wert_a)
                mitte = self._gespeichert(wa + (self._zahl(last.wert_b) - wa) * anteil)
            neue = self._neue_kennung("knotenlasten")
            erste_lasten.append(replace(last, wert_b=mitte))
            zweite_lasten.append(replace(last, kennung=neue,
                                         wert_a=last.wert_a if mitte is None else mitte))
        linie.lasten, zweite.lasten = erste_lasten, zweite_lasten
        self.linien.insert(self.linien.index(linie) + 1, zweite)
        return zweite

    def umkehren(self, kennung: str) -> None:
        """
        Tauscht Anfang und Ende einer Linie, mit ihren Gelenken. Die Lasten
        bleiben, wo sie wirken: ihre Stellen gespiegelt, Anfangs- und Endwert
        getauscht, und mit umgekehrtem Vorzeichen, wo ihre Richtung an der
        Linie haengt (:meth:`_kehrt_um`).
        """
        linie = self.linie_von(kennung)
        linie.von, linie.bis = linie.bis, linie.von
        linie.gelenk_anfang, linie.gelenk_ende = linie.gelenk_ende, linie.gelenk_anfang
        neu = []
        for last in linie.lasten:
            vorzeichen = -1 if self._kehrt_um(last) else 1
            if not last.verteilt:
                neu.append(replace(
                    last, stelle=self._gespeichert(self.STELLE_GANZ - self._zahl(last.stelle)),
                    wert_a=self._mal(last.wert_a, vorzeichen)))
                continue
            wb = last.wert_a if last.wert_b is None else last.wert_b
            neu.append(replace(
                last, wert_a=self._mal(wb, vorzeichen),
                wert_b=None if last.wert_b is None else self._mal(last.wert_a, vorzeichen)))
        linie.lasten = neu

    def _kehrt_um(self, last: Any) -> bool:
        """Ob eine Last ihr Vorzeichen wechselt, wenn ihre Linie umgekehrt wird."""
        raise NotImplementedError


class MitStaeben(MitStabnetz):
    """
    Der Baukasten eines Stabwerks mit Material und Querschnitt -- fuer eine
    Beschreibung mit dazu ``stabmaterialien`` und ``querschnitte``: das 2D-
    und das 3D-Balkensystem.
    """

    MATERIAL: type
    QUERSCHNITT: type

    stabmaterialien: List[Any]
    querschnitte: List[Any]

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *, sprache: str = "de") -> Any:
        """
        Ein frisches System, wie der Benutzer es angelegt bekommt: ohne
        Knoten, Linie, Lager und Querschnitt (Benutzer, 2026-10-19), aber mit
        den Lastfaellen Eigengewicht -- es kommt von selbst --, Auflast und
        Nutzlast, die beiden ohne Last, und den Kombinationen GZT mit 1.35,
        1.35 und 1.5 und GZG mit je 1.0 (Benutzer, 2026-10-23), dazwischen
        «GZT günstig» mit 0.80 auf den staendigen Lasten (Benutzer,
        2026-11-27). Dazu die Diagramme :attr:`NEUE_DIAGRAMME` der GZT und die
        Verschiebung der GZG, und das Material M1, ein Beton -- der erste des
        Projekts, damit ein gezeichneter Stab gleich eines hat
        (:func:`~opencivil.projekt.materialfelder.ersten_setzen`).
        """
        s = cls(kennung=kennung, name=name)
        s.stabmaterialien.append(cls.MATERIAL(kennung=s._neue_kennung("stabmaterialien"),
                                              art="beton"))
        gzt = s.standardfaelle(sprache)
        gzg = s.gebrauchskombination(sprache)
        for groesse in cls.NEUE_DIAGRAMME:
            s.diagramm(gzt, groesse)
        s.diagramm(gzg, "verschiebung")
        return s

    def linie(self, von: Ort, bis: Ort, *, querschnitt: Any = None, material: Any = None,
              **felder: Any) -> Any:
        """
        Eine Linie von ``von`` nach ``bis`` -- ein Stab, sobald ``querschnitt``
        und ``material`` dastehen: ein Material des Systems (:meth:`beton`,
        :meth:`baustahl`, :meth:`eigenes_material`). Weitere Felder wie die
        Klasse der Linien.
        """
        return super().linie(von, bis, **felder, **{
            "querschnitt": kennung_von(querschnitt) if querschnitt is not None else "",
            "material": kennung_von(material) if material is not None else ""})

    def beton(self, beton: Any) -> Any:
        """
        Das Material des Systems aus einem Beton des Projekts (Eintrag oder
        Kennung) -- das schon da ist, sonst ein neues. Ein Beton, der noch
        keinen gewaehlt hat wie M1 eines frischen Systems (:meth:`neu`),
        bekommt diesen.
        """
        return self._aus_projekt("beton", beton)

    def baustahl(self, stahl: Any) -> Any:
        """Das Material des Systems aus einem Baustahl des Projekts -- siehe :meth:`beton`."""
        return self._aus_projekt("baustahl", stahl)

    def holz(self, holz: Any) -> Any:
        """Das Material des Systems aus einem Holz des Projekts -- siehe :meth:`beton`."""
        return self._aus_projekt("holz", holz)

    def _aus_projekt(self, art: str, stoff: Any) -> Any:
        kennung = kennung_von(stoff)
        passend = [m for m in self.stabmaterialien if m.art == art and m.stoff in (kennung, "")]
        if passend:
            # Das mit diesem Stoff zuerst, sonst eines, das noch keinen hat.
            gewaehlt = min(passend, key=lambda m: m.stoff != kennung)
            gewaehlt.stoff = kennung
            return gewaehlt
        eintrag = self.MATERIAL(kennung=self._neue_kennung("stabmaterialien"),
                                art=art, stoff=kennung)
        self.stabmaterialien.append(eintrag)
        return eintrag

    def eigenes_material(self, name: str, **werte: float) -> Any:
        """Ein eigenes Material des Systems -- E in N/mm², die Dichte in kg/m³, Felder wie seine Klasse."""
        eintrag = self._gelesen(self.MATERIAL, {
            "kennung": self._neue_kennung("stabmaterialien"), "art": "eigen",
            "name": name, **werte}, "stabmaterialien", self.stabmaterialien)
        self.stabmaterialien.append(eintrag)
        return eintrag

    def querschnitt(self, name: str, vorlage: str = qs.RECHTECK.schluessel,
                    **masse: float) -> Any:
        """Ein Querschnitt nach Vorlage -- Masse in mm, was fehlt nach ihrer Vorgabe."""
        try:
            qs.vorlage(vorlage)
        except KeyError as fehler:
            raise ProjektFehler(fehler.args[0]) from None
        eintrag = self.QUERSCHNITT(kennung=self._neue_kennung("querschnitte"),
                                   name=name, vorlage=vorlage, masse=dict(masse))
        self.querschnitte.append(eintrag)
        return eintrag

    def stahlprofil(self, name: str, profil: str, **felder: Any) -> Any:
        """Ein Stahlprofil aus der Tabelle, «HEB 300» -- Felder wie die Klasse der Querschnitte."""
        try:
            tabelle.profil(profil)
        except KeyError as fehler:
            raise ProjektFehler(fehler.args[0]) from None
        eintrag = self._gelesen(self.QUERSCHNITT, {
            "kennung": self._neue_kennung("querschnitte"), "name": name,
            "art": "profil", "profil": profil, **felder}, "querschnitte", self.querschnitte)
        self.querschnitte.append(eintrag)
        return eintrag

    def querschnitt_mit_kennwerten(self, name: str, **kennwerte: float) -> Any:
        """Ein Querschnitt mit Kennwerten von Hand -- A in mm², Traegheitsmomente in 10⁶ mm⁴."""
        eintrag = self.QUERSCHNITT(kennung=self._neue_kennung("querschnitte"),
                                   name=name, art="kennwerte", kennwerte=dict(kennwerte))
        self.querschnitte.append(eintrag)
        return eintrag

    def querschnitt_aus(self, name: str, art: str, bezug: Any, *,
                        E_eq: Optional[Mapping[str, Any]] = None) -> Any:
        """
        Ein Querschnitt aus einer Platte (``platte``) oder einer
        Querschnittsanalyse (``analyse``). Ein Stab «gemäss Querschnitt»
        rechnet mit ``E_eq`` -- Felder wie :class:`ModulEintrag`, etwa
        ``{"M": 80}`` -- mit ihrem aequivalenten E-Modul.
        """
        # Eine Wahl ist ihr Text: «platte» findet die Platte.
        quelle = QUELLEN.get(art)
        if quelle is None:
            erste, zweite = (a.value for a in QUELLEN)
            raise ProjektFehler(T("Ein Querschnitt kommt aus einer «{erste}» oder einer "
                                  "«{zweite}», nicht aus «{art}».", erste=erste, zweite=zweite,
                                  art=art))
        eintrag = self.QUERSCHNITT(kennung=self._neue_kennung("querschnitte"),
                                   name=name, art=art, **{quelle.feld: kennung_von(bezug)})
        if E_eq is not None:
            eintrag.e_modul = "e_eq"
            eintrag.eq = ModulEintrag.aus_dict(dict(E_eq), T("Querschnitt '{name}', E_eq",
                                                             name=name))
        self.querschnitte.append(eintrag)
        return eintrag

    def bezuege(self) -> List[str]:
        """Die Platten und Querschnittsanalysen, deren Querschnitt ein Stab nimmt."""
        return sorted({q.bezug for q in self.querschnitte if q.bezug})

    def teilen(self, kennung: str, stelle: float) -> Any:
        """
        Teilt eine Linie bei ``stelle`` m ab ihrem Anfang -- siehe
        :meth:`~MitStabnetz._geteilt`.
        """
        linie = self.linie_von(kennung)
        a, b = self.enden(linie)
        L = math.dist(a, b)
        if not 0.0 < stelle < L:
            raise ProjektFehler(f"{linie.kennung} ist {L:.3f} m lang – geteilt werden kann nur "
                                f"dazwischen, nicht bei {stelle:g} m.")
        return self._geteilt(linie, stelle / L, tuple(pa + (pb - pa) * stelle / L
                                                      for pa, pb in zip(a, b)))
