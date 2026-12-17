"""
opencivil/mauerwerk/modell.py -- eine Mauerwerkswand in der Ansicht, in SI.

VERANTWORTUNG:
Was eine Wand rechnet: ihr Umriss in der Ansicht, ihre Öffnungen mit
Stürzen, wie sie über die Dicke gemauert ist und ob die Stossfugen
vollfugig vermauert sind, und wie ihre Ränder gehalten sind. Dazu die eine
Regel, wo die Pfeiler stehen (:func:`pfeiler`). Ihre Dicke ist eine
Vorgabe der Rechnung (:data:`~opencivil.mauerwerk.werk.VORGABEN`).

KOORDINATEN UND EINHEITEN:
In der Ansicht x nach rechts, y nach oben, in m -- wie im Zeichenfenster.
Die Norm nennt die Richtungen anders (SIA 266:2015, Figur 1): ihr x steht
senkrecht zu den Lagerfugen, also lotrecht, ihr y längs der Wand, ihr z
quer zu ihr. Die Herleitung spricht mit den Zeichen der Norm: N_x, f_xd.

RECHTECKE:
Eine Wand und eine Öffnung sind Rechtecke mit waagrechten und senkrechten
Seiten (:func:`rechteck`) -- gezeichnet als Umriss aus vier Ecken, wie die
Werkzeuge «Wand» und «Öffnung» sie setzen. Eine schräge Wandkrone, etwa die eines
Giebels, rechnet das Werkzeug noch nicht.

DIE PFEILER:
Zwischen zwei Öffnungen und zwischen einer Öffnung und dem Ende der Wand
steht ein Pfeiler, so breit wie der Abstand (:func:`pfeiler`). Öffnungen,
die sich in der Breite überdecken -- ein Fenster über einer Türe --, bilden
zusammen eine Lücke. Wo keine Öffnung ist, ist die ganze Wand ein Pfeiler.

DIE LASTEN:
Je Lastfall (:class:`Lastfall`): waagrechte Linienlasten und Punktlasten in
der Ansicht, nach unten positiv, mit ihrer Ausmitte quer zur Wand --
positiv zur Seite, von der aus man die Ansicht sieht. Eine Punktlast kann
auch waagrecht in der Ebene der Wand schieben, nach rechts positiv. Dazu
Querlasten (:class:`Querlast`), gleichmässig über die ganze Wand: von Hand
oder aus dem Erdbeben. Jede Kombination hat ihre Art
(:class:`Kombinationsart`): die der Tragsicherheit gehen in Normalkraft,
Teilflächen, Schub, Querlast und Erdbeben, die des Gebrauchs, quasi-ständig,
in Rissbreite und Verformungen (:mod:`~opencivil.mauerwerk.gebrauch`). Wie
die lotrechten Lasten zu den Pfeilern kommen, sagt
:mod:`~opencivil.mauerwerk.lasten`, wie die waagrechten
:mod:`~opencivil.mauerwerk.scheibe`, was die Querlasten bewirken
:mod:`~opencivil.mauerwerk.querlast`.

KONSTRUKTION UND BRAND:
Wo die Wand steht und wie eine Decke auf ihr liegt (:class:`Deckenauflager`),
welchen Feuerwiderstand sie braucht, ob sie einen Raum abschliesst und ob sie
verputzt ist. Ob sie tragend ist und ob sie Schub trägt, wählt man nicht: es
folgt aus ihren Lasten (:attr:`Wand.tragend`, :attr:`Wand.schubwand`).
Geprüft wird in :mod:`~opencivil.mauerwerk.konstruktion` und
:mod:`~opencivil.mauerwerk.brand`.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.decke.geometrie import Punkt
from opencivil.erdbeben.standort import Standort

#: Unter dieser Länge in m sind zwei Koordinaten gleich.
TOLERANZ = 1e-6


class Mauerung(Wahl):
    """Wie die Wand über ihre Dicke gemauert ist -- die Begriffe nach SIA 266:2015, 1.1."""

    EINSTEIN = "einstein"
    VERBAND = "verband"

    @property
    def beschriftung(self) -> str:
        return {Mauerung.EINSTEIN: T("Einsteinmauerwerk"),
                Mauerung.VERBAND: T("Verbandmauerwerk")}[self]

    @property
    def erklaerung(self) -> str:
        return {Mauerung.EINSTEIN: T("Die Wand ist so dick, wie ein Stein breit oder lang ist."),
                Mauerung.VERBAND: T("Über die Dicke liegen mehrere Steine, die sich quer und "
                                    "längs überlappen – alle Bemessungswerte der Tabelle 7 mal "
                                    "0.85.")}[self]


class Stossfugen(Wahl):
    """Wie die Stossfugen vermauert sind -- die Begriffe nach SIA 266:2015, 1.1."""

    NICHT_VOLLFUGIG = "nicht_vollfugig"
    VOLLFUGIG = "vollfugig"

    @property
    def beschriftung(self) -> str:
        return {Stossfugen.NICHT_VOLLFUGIG: T("nicht vollfugig"),
                Stossfugen.VOLLFUGIG: T("vollfugig")}[self]

    @property
    def erklaerung(self) -> str:
        return {Stossfugen.NICHT_VOLLFUGIG: T("Die Stossfugen sind nicht ganz mit Mörtel gefüllt,"
                                              " etwa knirsch vermauert – f_yd der Tabelle 7."),
                Stossfugen.VOLLFUGIG: T("Lager- und Stossfugen sind ganz mit Mörtel gefüllt – das"
                                        " grössere f_yd der Tabelle 7.")}[self]


class Halterung(Wahl):
    """Wie Kopf oder Fuss der Wand gehalten sind."""

    GELENKIG = "gelenkig"
    EINGESPANNT = "eingespannt"

    @property
    def beschriftung(self) -> str:
        return {Halterung.GELENKIG: T("gelenkig"), Halterung.EINGESPANNT: T("eingespannt")}[self]

    @property
    def erklaerung(self) -> str:
        return {Halterung.GELENKIG: T("Die Wand kann sich hier drehen, etwa unter einer Decke, "
                                      "die nur aufliegt."),
                Halterung.EINGESPANNT: T("Die Wand kann sich hier nicht drehen.")}[self]


class Seitenrand(Wahl):
    """Wie ein senkrechter Rand der Wand gehalten ist -- links oder rechts."""

    FREI = "frei"
    GEHALTEN = "gehalten"

    @property
    def beschriftung(self) -> str:
        return {Seitenrand.FREI: T("frei"), Seitenrand.GEHALTEN: T("gehalten")}[self]

    @property
    def erklaerung(self) -> str:
        return {Seitenrand.FREI: T("Der Rand endet frei."),
                Seitenrand.GEHALTEN: T("Eine Querwand oder ein Pfeiler hält den Rand quer zur "
                                       "Wand: er trägt Querlast über ein waagrechtes Gewölbe "
                                       "ab.")}[self]


class Sturzart(Wahl):
    """Was über einer Öffnung trägt."""

    BETON = "beton"
    VORFABRIZIERT = "vorfabriziert"

    @property
    def beschriftung(self) -> str:
        return {Sturzart.BETON: T("Betonsturz"), Sturzart.VORFABRIZIERT: T("vorfabriziert")}[self]

    @property
    def erklaerung(self) -> str:
        return {Sturzart.BETON: T("Ein Sturz aus Stahlbeton, an Ort gegossen oder versetzt."),
                Sturzart.VORFABRIZIERT: T("Ein vorfabrizierter Sturz, etwa ein Sturzbrett mit "
                                          "Mauerwerk darüber.")}[self]


class Querlastart(Wahl):
    """Woher eine Querlast kommt."""

    VON_HAND = "von_hand"
    ERDBEBEN = "erdbeben"

    @property
    def beschriftung(self) -> str:
        return {Querlastart.VON_HAND: T("von Hand"), Querlastart.ERDBEBEN: T("Erdbeben")}[self]

    @property
    def erklaerung(self) -> str:
        return {Querlastart.VON_HAND: T("Eine Last quer zur Wand, je m² Ansicht, etwa Wind – "
                                        "positiv zur Seite, von der aus man die Ansicht sieht."),
                Querlastart.ERDBEBEN: T("Die Ersatzkraft des Erdbebens quer zur Wand aus ihrem "
                                        "Eigengewicht, nach SIA 261:2020, Gl. (49) – in beiden "
                                        "Richtungen.")}[self]


class Verhaltensbeiwert(Wahl):
    """Mit welchem Verhaltensbeiwert q das Gebäude im Erdbeben rechnet -- SIA 266:2015, 4.7.1.5."""

    Q_15 = "1.5"
    Q_20 = "2.0"
    Q_25 = "2.5"

    @property
    def beschriftung(self) -> str:
        return self.value

    @property
    def erklaerung(self) -> str:
        return {Verhaltensbeiwert.Q_15: T("Im Allgemeinen."),
                Verhaltensbeiwert.Q_20: T("Das Gebäude ist regelmässig nach SIA 261, und jede "
                                          "Wand erfüllt Gl. (27) – das Werkzeug prüft Gl. (27) an"
                                          " jedem Pfeiler."),
                Verhaltensbeiwert.Q_25: T("Mauerwerk mit erhöhtem Verformungsvermögen, durch "
                                          "Versuche nachgewiesen (4.7.2) – das prüft das Werkzeug"
                                          " nicht.")}[self]


class Kombinationsart(Wahl):
    """
    Wofür eine Kombination der Wand gilt: die Tragsicherheit, mit den
    Bemessungswerten, oder den Gebrauch, quasi-ständig (SIA 266:2015,
    4.4.1.1 und 4.4.2.1; SIA 260:2013, 4.4.4.4, Gl. (22)).
    """

    TRAGSICHERHEIT = "tragsicherheit"
    GEBRAUCH = "gebrauch"

    @property
    def beschriftung(self) -> str:
        return {Kombinationsart.TRAGSICHERHEIT: T("Tragsicherheit"),
                Kombinationsart.GEBRAUCH: T("Gebrauch")}[self]

    @property
    def erklaerung(self) -> str:
        return {Kombinationsart.TRAGSICHERHEIT: T("Mit den Bemessungswerten der Lasten, etwa 1.35"
                                                  " · g + 1.5 · q: Normalkraft, Teilflächen, "
                                                  "Schub, Querlast und Erdbeben."),
                Kombinationsart.GEBRAUCH: T("Quasi-ständig, etwa g + 0.3 · q: Rissbreite, "
                                            "Stockwerksverschiebung und Randdehnung nach Tabelle "
                                            "8, dazu die Lasten im Brand.")}[self]


class Anforderung(Wahl):
    """
    Wie streng der Gebrauch der Wand begrenzt ist -- die beiden Spalten der
    Tabelle 8 (SIA 266:2015, 4.2.2.2), mit ihren Richtwerten.
    """

    NORMAL = "normal"
    HOCH = "hoch"

    @property
    def r(self) -> float:
        """Die grösste rechnerische Rissbreite, in m."""
        return {Anforderung.NORMAL: 0.20e-3, Anforderung.HOCH: 0.05e-3}[self]

    @property
    def v(self) -> float:
        """Die grösste Stockwerksverschiebung, als Anteil der Höhe der Wand h_w."""
        return {Anforderung.NORMAL: 0.001, Anforderung.HOCH: 0.0003}[self]

    @property
    def epsilon(self) -> float:
        """Die grösste Randzugdehnung, ohne Einheit."""
        return {Anforderung.NORMAL: 1.0e-3, Anforderung.HOCH: 0.1e-3}[self]

    @property
    def beschriftung(self) -> str:
        return {Anforderung.NORMAL: T("normal"), Anforderung.HOCH: T("hoch")}[self]

    @property
    def erklaerung(self) -> str:
        wann = {Anforderung.NORMAL: T("Die Wand ist vor Regen und Frost weitgehend sicher, ein "
                                      "Riss schadet nichts und darf zu sehen sein"),
                Anforderung.HOCH: T("Die Wand steht in rauem Wetter, ein Riss zöge Schäden nach "
                                    "sich, oder er soll fürs Auge schmal bleiben")}[self]
        return T("{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.", wann=wann,
                 r=self.r * 1e3, v=self.v, epsilon=self.epsilon * 1e3)


class Deckenauflager(Wahl):
    """
    Wo die Wand steht und wie eine Decke auf ihr liegt -- geregelt nur für
    Aussenwände (SIA 266:2015, 5.1.3.4).
    """

    INNEN = "innen"
    GANZ = "ganz"
    TEILWEISE = "teilweise"

    @property
    def aussen(self) -> bool:
        return self is not Deckenauflager.INNEN

    @property
    def beschriftung(self) -> str:
        return {Deckenauflager.INNEN: T("Innenwand"), Deckenauflager.GANZ: T("aussen, ganz"),
                Deckenauflager.TEILWEISE: T("aussen, teilweise")}[self]

    @property
    def erklaerung(self) -> str:
        return {Deckenauflager.INNEN: T("Die Wand steht im Gebäude – wie weit eine Decke in sie "
                                        "einbindet, regelt die Norm nicht."),
                Deckenauflager.GANZ: T("Eine Aussenwand: eine Decke liegt über ihre ganze Dicke "
                                       "auf, oder es liegt keine auf ihr."),
                Deckenauflager.TEILWEISE: T("Eine Aussenwand: die Decke liegt nur auf einem Teil "
                                            "ihrer Dicke, etwa hinter einer Dämmung am Rand – wie"
                                            " tief, sagt die Einbindetiefe a_D (5.1.3.4).")}[self]


class Feuerwiderstand(Wahl):
    """Wie lange die Wand einem Brand widerstehen muss -- die Spalten der Tabelle 10."""

    KEINER = "keiner"
    MIN_30 = "30"
    MIN_60 = "60"
    MIN_90 = "90"
    MIN_120 = "120"
    MIN_180 = "180"
    MIN_240 = "240"

    @property
    def minuten(self) -> Optional[int]:
        """Die Dauer in Minuten -- ``None`` ohne Anforderung."""
        return None if self is Feuerwiderstand.KEINER else int(self.value)

    @property
    def beschriftung(self) -> str:
        return T("keiner") if self is Feuerwiderstand.KEINER else self.value

    @property
    def erklaerung(self) -> str:
        if self is Feuerwiderstand.KEINER:
            return T("Kein Feuerwiderstand gefordert – das Werkzeug prüft keinen.")
        return T("Die Wand widersteht einem Brand {self.value} Minuten lang.", self=self)


class Raumabschluss(Wahl):
    """Ob die Wand im Brand einen Raum abschliesst (SIA 266:2015, 4.6.1.3)."""

    NEIN = "nein"
    JA = "ja"

    @property
    def beschriftung(self) -> str:
        return {Raumabschluss.NEIN: T("nein"), Raumabschluss.JA: T("ja")}[self]

    @property
    def erklaerung(self) -> str:
        return {Raumabschluss.NEIN: T("Die Wand trennt keine Brandabschnitte: im Brand muss sie "
                                      "nur tragen – R."),
                Raumabschluss.JA: T("Die Wand trennt zwei Brandabschnitte: sie hält Flammen und "
                                    "Hitze zurück – EI, und trägt sie Lasten, REI.")}[self]


class Verputz(Wahl):
    """Ob die Wand verputzt ist -- für den Feuerwiderstand (SIA 266:2015, 4.6.2.4)."""

    OHNE = "ohne"
    BEIDSEITIG = "beidseitig"

    @property
    def beschriftung(self) -> str:
        return {Verputz.OHNE: T("ohne", zusammenhang="verputz"), Verputz.BEIDSEITIG: T("beidseitig")}[self]

    @property
    def erklaerung(self) -> str:
        return {Verputz.OHNE: T("Die Wand ist nicht verputzt, oder der Verputz zählt nicht."),
                Verputz.BEIDSEITIG: T("Auf beiden Seiten mindestens 10 mm mineralischer Verputz –"
                                      " er zählt im Brand nur, wo auch die Stossfugen vollfugig "
                                      "sind.")}[self]


@dataclass(frozen=True)
class Rechteck:
    """Ein Rechteck mit waagrechten und senkrechten Seiten, in m."""

    x0: float
    y0: float
    x1: float
    y1: float

    @property
    def breite(self) -> float:
        return self.x1 - self.x0

    @property
    def hoehe(self) -> float:
        return self.y1 - self.y0

    def enthaelt(self, r: "Rechteck") -> bool:
        """Ob ``r`` ganz darin liegt -- auf dem Rand zählt."""
        return (r.x0 >= self.x0 - TOLERANZ and r.x1 <= self.x1 + TOLERANZ
                and r.y0 >= self.y0 - TOLERANZ and r.y1 <= self.y1 + TOLERANZ)

    def ueberlappt(self, r: "Rechteck") -> bool:
        """Ob beide Fläche gemeinsam haben -- berühren sie sich nur am Rand, nicht."""
        return (min(self.x1, r.x1) - max(self.x0, r.x0) > TOLERANZ
                and min(self.y1, r.y1) - max(self.y0, r.y0) > TOLERANZ)


def rechteck(ecken: Sequence[Punkt]) -> Optional[Rechteck]:
    """
    Das Rechteck mit diesen vier Ecken, wenn sie eines mit waagrechten und
    senkrechten Seiten bilden -- sonst ``None``.
    """
    if len(ecken) != 4:
        return None
    for i, a in enumerate(ecken):
        b = ecken[(i + 1) % 4]
        if abs(a[0] - b[0]) > TOLERANZ and abs(a[1] - b[1]) > TOLERANZ:
            return None
    xs, ys = [p[0] for p in ecken], [p[1] for p in ecken]
    r = Rechteck(min(xs), min(ys), max(xs), max(ys))
    return r if r.breite > TOLERANZ and r.hoehe > TOLERANZ else None


@dataclass(frozen=True)
class Umriss:
    """Ein gezeichneter Umriss: sein Name und seine Ecken in m."""

    name: str
    ecken: Tuple[Punkt, ...]

    @property
    def rechteck(self) -> Optional[Rechteck]:
        return rechteck(self.ecken)


@dataclass(frozen=True)
class Oeffnung(Umriss):
    """Eine Türe oder ein Fenster, mit dem Sturz darüber -- ``h_St`` und ``a`` in m."""

    sturz: Sturzart = Sturzart.BETON
    h_St: float = 0.2
    """Wie hoch der Sturz ist."""

    a: float = 0.15
    """Wie weit er auf jeder Seite aufliegt."""

    def sturzflaeche(self) -> Optional[Rechteck]:
        """Der Sturz in der Ansicht -- ``None``, wenn die Öffnung kein Rechteck ist."""
        r = self.rechteck
        if r is None:
            return None
        return Rechteck(r.x0 - self.a, r.y1, r.x1 + self.a, r.y1 + self.h_St)


@dataclass(frozen=True)
class Pfeiler:
    """Ein Pfeiler zwischen Öffnungen oder am Ende der Wand, in m."""

    name: str
    x0: float
    x1: float
    y0: float
    y1: float
    links: Tuple[str, ...]
    """Die Öffnungen gleich links -- leer am linken Ende der Wand."""

    rechts: Tuple[str, ...]
    """Die Öffnungen gleich rechts -- leer am rechten Ende."""

    @property
    def b(self) -> float:
        """Die Pfeilerbreite."""
        return self.x1 - self.x0


@dataclass(frozen=True)
class Wandlast:
    """
    Eine lotrechte Last, nach unten positiv: ``Q`` in N, gleichmässig von
    ``x0`` bis ``x1`` in der Höhe ``y`` -- eine Punktlast mit ``x0 = x1``.
    ``e`` ist ihre Ausmitte in m (Dateikopf). ``name`` nennt sie in einer
    Meldung.
    """

    name: str
    x0: float
    x1: float
    y: float
    Q: float
    e: float = 0.0
    H: float = 0.0
    """Was eine Punktlast waagrecht in der Ebene der Wand schiebt, in N, nach rechts positiv."""


@dataclass(frozen=True)
class Erdbebenquer:
    """Was die Ersatzkraft des Erdbebens quer zur Wand braucht -- ``z_a`` und ``h`` in m."""

    standort: Standort
    q: Verhaltensbeiwert = Verhaltensbeiwert.Q_15
    """Mit welchem q das Gebäude rechnet -- nicht die Wand: sie rechnet mit q_a."""

    z_a: float = 1.5
    """Wie hoch die Wand über dem Fundament des Gebäudes steht, bis zu ihrer Mitte."""

    h: float = 3.0
    """Wie hoch das Gebäude über seinem Fundament ist."""


@dataclass(frozen=True)
class Querlast:
    """
    Eine Last quer zur Wand, gleichmässig über ihre ganze Ansicht: von Hand
    ``p`` in N/m², positiv zur Seite, von der aus man die Ansicht sieht --
    oder aus dem Erdbeben (``erdbeben``), in beiden Richtungen. ``name``
    nennt sie in einer Meldung.
    """

    name: str
    p: float = 0.0
    erdbeben: Optional[Erdbebenquer] = None

    @property
    def wirkt(self) -> bool:
        return self.erdbeben is not None or self.p != 0.0


@dataclass(frozen=True)
class Lastfall:
    """Ein Lastfall der Wand: seine Lasten und Querlasten, und ob er ihr Eigengewicht bekommt."""

    name: str
    lasten: Tuple[Wandlast, ...] = ()
    eigengewicht: bool = False
    querlasten: Tuple[Querlast, ...] = ()


@dataclass(frozen=True)
class Kombination:
    """Je Lastfall, nach seinem Namen, ein Beiwert. Was nicht dasteht, zählt null."""

    name: str
    faktoren: Mapping[str, float] = field(default_factory=dict)
    art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT


@dataclass(frozen=True)
class Wand:
    """Die ganze Wand -- jede Liste in der Folge der Beschreibung."""

    umrisse: Tuple[Umriss, ...] = ()
    oeffnungen: Tuple[Oeffnung, ...] = ()
    mauerung: Mauerung = Mauerung.EINSTEIN
    stossfugen: Stossfugen = Stossfugen.NICHT_VOLLFUGIG
    kopf: Halterung = Halterung.GELENKIG
    fuss: Halterung = Halterung.GELENKIG
    links: Seitenrand = Seitenrand.FREI
    rechts: Seitenrand = Seitenrand.FREI
    anforderung: Anforderung = Anforderung.NORMAL
    decke: Deckenauflager = Deckenauflager.INNEN
    feuerwiderstand: Feuerwiderstand = Feuerwiderstand.KEINER
    raumabschluss: Raumabschluss = Raumabschluss.NEIN
    verputz: Verputz = Verputz.OHNE
    lastfaelle: Tuple[Lastfall, ...] = ()
    kombinationen: Tuple[Kombination, ...] = ()

    @property
    def verband(self) -> bool:
        return self.mauerung is Mauerung.VERBAND

    @property
    def tragend(self) -> bool:
        """
        Ob die Wand ausser ihrem Eigengewicht Lasten trägt: eine lotrechte oder
        waagrechte Last in einem ihrer Lastfälle -- nach Vorgabe, nicht
        nachgeschlagen. Eine Querlast allein macht sie nicht tragend.
        """
        return any(last.Q or last.H for lf in self.lastfaelle for last in lf.lasten)

    @property
    def schubwand(self) -> bool:
        """Ob eine Last die Wand in einem ihrer Lastfälle in ihrer Ebene schiebt."""
        return any(last.H for lf in self.lastfaelle for last in lf.lasten)

    @property
    def vollfugig(self) -> bool:
        return self.stossfugen is Stossfugen.VOLLFUGIG

    @property
    def flaeche(self) -> Optional[Rechteck]:
        """Die Wand als Rechteck: ``None`` ohne genau einen rechteckigen Umriss."""
        return self.umrisse[0].rechteck if len(self.umrisse) == 1 else None

    def namen(self, art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT) -> List[str]:
        """Die Namen der Kombinationen dieser Art."""
        return [k.name for k in self.kombinationen if k.art is art]

    def mit(self, hat: Callable[[Lastfall], bool],
            art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT) -> List[str]:
        """
        Die Namen der Kombinationen der Art ``art``, in denen ein Lastfall
        zählt, für den ``hat`` gilt.
        """
        faelle = [lf.name for lf in self.lastfaelle if hat(lf)]
        return [k.name for k in self.kombinationen
                if k.art is art and any(k.faktoren.get(n) for n in faelle)]

    def schiebende(self, art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT) -> List[str]:
        """Die Namen der Kombinationen, in denen eine Last die Wand waagrecht schiebt, mit H."""
        return self.mit(lambda lf: any(last.H for last in lf.lasten), art)

    def quer_belastete(self) -> List[str]:
        """Die Namen der Kombinationen, in denen eine Querlast wirkt."""
        return self.mit(lambda lf: any(q.wirkt for q in lf.querlasten))

    def im_erdbeben(self, q: Verhaltensbeiwert) -> List[str]:
        """Die Namen der Kombinationen mit einem Erdbeben, in dem das Gebäude mit ``q`` rechnet."""
        return self.mit(lambda lf: any(e.erdbeben is not None and e.erdbeben.q is q
                                       for e in lf.querlasten))


def pfeiler(wand: Rechteck, oeffnungen: Sequence[Oeffnung]) -> List[Pfeiler]:
    """
    Die Pfeiler der Wand, von links nach rechts -- P1, P2 … (Dateikopf).
    Gezählt werden nur Öffnungen, die Rechtecke sind.
    """
    flaechen = {o.name: o.rechteck for o in oeffnungen if o.rechteck is not None}
    luecken: List[Tuple[float, float, List[str]]] = []
    for name, r in sorted(flaechen.items(), key=lambda e: e[1].x0):
        if luecken and r.x0 < luecken[-1][1] - TOLERANZ:
            x0, x1, namen = luecken[-1]
            luecken[-1] = (x0, max(x1, r.x1), namen + [name])
        else:
            luecken.append((r.x0, r.x1, [name]))

    def am_rand(namen: List[str], x: float, seite: str) -> Tuple[str, ...]:
        """Die Öffnungen der Lücke, deren Seite ``seite`` -- «x0» oder «x1» -- bei ``x`` liegt."""
        return tuple(n for n in namen if abs(getattr(flaechen[n], seite) - x) <= TOLERANZ)

    ergebnis: List[Pfeiler] = []
    x, links = wand.x0, []
    for x0, x1, namen in [*luecken, (wand.x1, wand.x1, [])]:
        if x0 - x > TOLERANZ:
            ergebnis.append(Pfeiler(f"P{len(ergebnis) + 1}", x, x0, wand.y0, wand.y1,
                                    am_rand(links, x, "x1"), am_rand(namen, x0, "x0")))
        x, links = max(x, x1), namen
    return ergebnis


def koepfe(flaeche: Rechteck, oeffnungen: Sequence[Oeffnung],
           alle: Sequence[Pfeiler]) -> Dict[str, float]:
    """
    Je Pfeiler die Höhe seines Kopfs, in m: der obere Rand der höchsten
    Öffnung neben ihm -- ohne eine die Krone der Wand. Darüber ist die Wand
    starr (:mod:`~opencivil.mauerwerk.scheibe`), und was darüber liegt, kommt
    am Kopf in den Pfeiler (:mod:`~opencivil.mauerwerk.lasten`).
    """
    oben = {o.name: o.rechteck.y1 for o in oeffnungen if o.rechteck is not None}
    return {p.name: max((oben[n] for n in (*p.links, *p.rechts) if n in oben),
                        default=flaeche.y1) for p in alle}
