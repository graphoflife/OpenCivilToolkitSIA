"""
opencivil/boeschung/werk.py -- eine Böschung im Rechenwerk.

VERANTWORTUNG:
Was eine Böschung im Rechenwerk anmeldet: die Zahlen ihres Nachweises und,
mit Erdbeben, die des Erdbebens (:data:`VORGABEN`), mit Grundwasser die
Raumlast ihres Wassers, und eine Prozedur, die ihre Zeichnung prüft
(:mod:`~opencivil.boeschung.pruefen`), jeden Gleitkreis und jedes
Gleitpolygon von Hand in Lamellen schneidet
(:mod:`~opencivil.boeschung.lamellen`), seine Sicherheit rechnet, mit den
Lasten in jedem Lastfall, auch im Erdbeben, und dem, was Wände und Anker
halten (:mod:`~opencivil.boeschung.rechner`), in jedem Suchraster den
ungünstigsten Kreis sucht (:mod:`~opencivil.boeschung.suche`) und von ihm
aus ein ungünstigeres Gleitpolygon (:mod:`~opencivil.boeschung.polygonsuche`)
und die Herleitung der Böschung schreibt (:mod:`~opencivil.boeschung.herleitung`).
Den Nachweis je Kreis, Polygon und Raster führt :mod:`~opencivil.boeschung.nachweis`.

DIE UNENDLICH LANGE BÖSCHUNG:
Statt einer gezeichneten Böschung kann es ein Hang sein
(:class:`~opencivil.boeschung.unendlich.Hang`): dieselben Zahlen des
Nachweises, ohne γ_Q und ψ_2 -- er hat keine Lasten --, dasselbe Wasser und
Erdbeben, aber statt Kreisen und Polygonen eine Lamelle
(:mod:`~opencivil.boeschung.unendlich`), und sein Befund ist ein
:class:`~opencivil.boeschung.unendlich.Hangbefund`.

DAS ERGEBNIS:
kommt als Befund in die Lösung (:class:`Boeschungsbefund`); Zeichnung,
Zusammenfassung und Nachweis lesen es dort. Eine Böschung, der etwas fehlt,
ist ein Befund mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter. Ein Kreis oder Polygon, das keinen Gleitkörper schneidet,
ein Raster, in dem keiner zählt, und eine Last, eine Wand oder ein Anker,
aus denen sich nichts rechnen lässt, halten nur sich selbst auf: ihre
Meldungen stehen bei ihnen (:attr:`Boeschungsbefund.zu_teilen`).

DIE SUCHE:
Was sie findet, rechnet die Prozedur danach wie einen Kreis von Hand, mit
allen Lamellen und beiden Verfahren (:class:`Suchergebnis`); das
Gleitpolygon, das sie von dort aus findet, wie eines von Hand, nach Janbu
(:class:`Polygonsuchergebnis`). Ein ausgeschlossener Kreis wird nur
geschnitten: sein Gleitkörper begrenzt die Suche
(:attr:`Boeschungsbefund.ausgeschlossen`).

DAS ERDBEBEN:
Was gewählt ist -- Zone, Baugrund, Bauwerksklasse und q_a --, kommt mit der
Böschung; q_h und ψ_2 sind Zahlen des Nachweises. Daraus die Ersatzkraft
(:class:`~opencivil.boeschung.erdbeben.Ersatzkraft`), mit der der Rechner
die Lastfälle des Erdbebens rechnet, und ihre Herleitung.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Mapping, Optional, Sequence, Tuple, Union

from opencivil.boeschung import herleitung
from opencivil.boeschung.erdbeben import (
    VORGABEN as ERDBEBEN, Erdbeben, Erdbebenwahl, Ersatzkraft, hinweise as erdbeben_hinweise,
)
from opencivil.boeschung.halt import Haltekraft
from opencivil.boeschung.lamellen import Gleitflaeche, Gleitkoerper
from opencivil.boeschung.modell import Boeschung, Boeschungsart, Gleitkreis, Linie, Suchraster
from opencivil.boeschung.polygonsuche import Polygonsuche, polygon_suchen
from opencivil.boeschung.pruefen import (
    boden_pruefen, hang_pruefen, polygon_fehler, raster_fehler, teile_pruefen, wasser_pruefen,
    zeichnung_pruefen,
)
from opencivil.boeschung.rechner import Rechner
from opencivil.boeschung.suche import (
    Rasterergebnis, am_schnittrand, ausschliessend, gruende, raster_rechnen,
)
from opencivil.boeschung.unendlich import Hang, Hangergebnis, rechnen as hang_rechnen
from opencivil.boeschung.verfahren import (
    CHARAKTERISTISCH, VORGABEN as NACHWEIS, Lamellenverfahren, Sicherheit, Teilfaktoren,
)
from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben, Prozedur
from opencivil.core.einheiten import Groesse
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.sprache import T, aufgezaehlt, verbunden
from opencivil.core.wert import WertDef
from opencivil.geotechnik.wasser import raumlast
from opencivil.material.basis import Baustoff
from opencivil.stabwerk.system import Meldung

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = T("Böschung")

#: Die Zahlen einer Böschung, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung:
#: der Nachweis und, mit Erdbeben, das Erdbeben.
VORGABEN = NACHWEIS + ERDBEBEN


@dataclass(kw_only=True)
class Gleitergebnis:
    """
    Was eine Gleitfläche ergab: ihr Gleitkörper und wie sicher er ist --
    oder, warum sie keinen schneidet (:attr:`grund`).
    """

    koerper: Optional[Gleitkoerper] = None
    grund: str = ""
    """Warum sie keinen Gleitkörper schneidet, als Satzteil -- leer, wo sie einen hat."""

    bemessung: Optional[Sicherheit] = None
    """Nach dem Verfahren, mit den Bemessungswerten der Festigkeit, im ungünstigeren Lastfall: F(X_d)."""

    lastfaelle: Tuple[Sicherheit, ...] = ()
    """Ebenso je Lastfall: mit den veränderlichen Lasten -- und, wo es welche gibt, ohne sie."""

    halt: Tuple[Haltekraft, ...] = ()
    """Was jede Wand und jeder Anker ihm entgegenhält."""

    charakteristisch: Optional[Sicherheit] = None
    """Nach dem Verfahren, mit den charakteristischen Werten der Festigkeit und der Lasten -- zur Auskunft."""

    vergleich: Optional[Sicherheit] = None
    """
    Beim Kreis nach dem anderen Verfahren, mit den Bemessungswerten -- zum
    Vergleich; ein Polygon rechnet nur nach Janbu.
    """

    @property
    def flaeche(self) -> Gleitflaeche:
        """Die Gleitfläche: der Kreis oder der Polygonzug."""
        raise NotImplementedError

    @property
    def name(self) -> str:
        return self.flaeche.name

    @property
    def zaehlt(self) -> bool:
        """Ob sie einen Gleitkörper hat, der ein Urteil gibt."""
        return self.koerper is not None


@dataclass
class Kreisergebnis(Gleitergebnis):
    """Was ein Gleitkreis ergab -- nach dem gewählten Verfahren und zum Vergleich nach dem anderen."""

    kreis: Gleitkreis

    @property
    def flaeche(self) -> Gleitkreis:
        return self.kreis

    @property
    def wer(self) -> str:
        """Wie ein Satz über ihn beginnt: «Der Gleitkreis G1»."""
        return T("Der Gleitkreis {self.kreis.name}", self=self)


@dataclass
class Polygonergebnis(Gleitergebnis):
    """Was ein Gleitpolygon ergab -- nach Janbu."""

    polygon: Linie

    @property
    def flaeche(self) -> Linie:
        return self.polygon

    @property
    def wer(self) -> str:
        """Wie ein Satz über es beginnt: «Das Gleitpolygon P1»."""
        return T("Das Gleitpolygon {self.polygon.name}", self=self)


@dataclass
class Polygonsuchergebnis:
    """
    Was die Polygonsuche eines Suchrasters ergab: die Suche
    (:class:`~opencivil.boeschung.polygonsuche.Polygonsuche`) und das
    Gleitpolygon, das sie fand, gerechnet wie eines von Hand -- oder, warum
    keines zählt (:attr:`grund`).
    """

    raster: Suchraster
    suche: Optional[Polygonsuche] = None
    kreis: Optional[Kreisergebnis] = None
    """Der Kreis, den das Raster fand und von dem die Suche ausging."""

    polygon: Optional[Polygonergebnis] = None
    grund: str = ""
    """Warum keines zählt, als Satz -- leer, wo eines zählt."""

    @property
    def name(self) -> str:
        return self.raster.polygonfall

    @property
    def zaehlt(self) -> bool:
        """Ob die Suche ein Gleitpolygon fand, das ein Urteil gibt."""
        return self.polygon is not None and self.polygon.zaehlt


@dataclass
class Suchergebnis:
    """
    Was ein Suchraster ergab: die Suche (:class:`~opencivil.boeschung.suche.Rasterergebnis`)
    und der Kreis, den sie fand, gerechnet wie einer von Hand -- oder, warum
    keiner zählt (:attr:`grund`) --, dazu das Gleitpolygon, das sie von ihm
    aus fand.
    """

    suche: Rasterergebnis
    kreis: Optional[Kreisergebnis] = None
    grund: str = ""
    """Warum im Raster kein Kreis zählt, als Satz -- leer, wo einer zählt."""

    ausschluss: Optional[Gleitkreis] = None
    """Der Gleitkreis, der den gefundenen ausschlösse (:func:`~opencivil.boeschung.suche.ausschliessend`)."""

    schnittrand: bool = False
    """Ob der gefundene Gleitkörper bis an den Rand des Schnitts reicht."""

    polygon: Optional[Polygonsuchergebnis] = None
    """Was die Polygonsuche ergab -- None, wo das Raster keine verlangt."""

    @property
    def raster(self) -> Suchraster:
        return self.suche.raster

    @property
    def name(self) -> str:
        return self.raster.name

    @property
    def zaehlt(self) -> bool:
        """Ob die Suche einen Gleitkörper fand, der ein Urteil gibt."""
        return self.kreis is not None and self.kreis.zaehlt


#: Ein Fall des Nachweises: ein Gleitkreis oder Gleitpolygon von Hand, ein Suchraster, seine
#: Polygonsuche -- oder der Hang, die unendlich lange Böschung.
Fall = Union[Kreisergebnis, Polygonergebnis, Suchergebnis, Polygonsuchergebnis, Hangergebnis]


@dataclass
class Boeschungsbefund:
    """Was die Rechnung fand: die Böschung, ihre Meldungen, ihre Gleitkreise und Gleitpolygone."""

    boeschung: Boeschung
    meldungen: List[Meldung]
    """Was an der Zeichnung und am Boden falsch ist oder fehlt -- die der Beschreibung zuerst."""

    gezeichnet: bool = False
    """Ob sich ihre Linien lesen lassen: keine Meldung zur Zeichnung hält sie auf."""

    verfahren: Lamellenverfahren = Lamellenverfahren.BISHOP
    """Wie die Gleitkreise gerechnet werden -- die Gleitpolygone nach Janbu."""

    faktoren: Teilfaktoren = CHARAKTERISTISCH
    """Die Partialfaktoren des Bodens und γ_Q der veränderlichen Lasten, mit denen der Nachweis rechnet."""

    ersatzkraft: Optional[Ersatzkraft] = None
    """Die Ersatzkraft des Erdbebens -- None ohne Erdbeben."""

    gamma_R: float = 1.0
    gamma_w: float = 0.0
    """Die Raumlast des Wassers in kN/m³ -- null ohne Grundwasserspiegel."""

    kreise: List[Kreisergebnis] = field(default_factory=list)
    """Je Gleitkreis von Hand sein Ergebnis -- leer, solange die Böschung nicht rechnet."""

    polygone: List[Polygonergebnis] = field(default_factory=list)
    """Je Gleitpolygon von Hand sein Ergebnis -- ebenso."""

    raster: List[Suchergebnis] = field(default_factory=list)
    """Je Suchraster, was die Suche fand -- leer, solange die Böschung nicht rechnet."""

    ausgeschlossen: List[Kreisergebnis] = field(default_factory=list)
    """Je ausgeschlossener Kreis sein Gleitkörper, ohne Sicherheit."""

    zu_teilen: List[Meldung] = field(default_factory=list)
    """
    Je Last, Wand und Anker, aus denen sich nichts rechnen lässt, je Kreis
    oder Polygon, das keinen Gleitkörper schneidet, und je Raster, in dem
    keiner zählt, warum -- rot, aber nur an ihm; grau, wo der ungünstigste
    Kreis eines Rasters an dessen Rand liegt.
    """

    rechner: Optional[Rechner] = None
    """Womit jeder Gleitkörper gerechnet wird -- None, solange die Böschung nicht rechnet."""

    @property
    def bereit(self) -> bool:
        """Ob die Böschung rechnet: keine Meldung hält sie auf."""
        return not any(m.haelt_an for m in self.meldungen)

    def kreis(self, name: str) -> Kreisergebnis:
        """Das Ergebnis des Kreises ``name``."""
        return next(k for k in self.kreise if k.kreis.name == name)

    def fall(self, name: str) -> Fall:
        """Das Ergebnis des Kreises, Polygons oder Rasters ``name``, oder der Polygonsuche eines Rasters."""
        faelle: List[Fall] = [*self.kreise, *self.polygone, *self.raster]
        faelle += [r.polygon for r in self.raster if r.polygon is not None]
        return next(f for f in faelle if f.name == name)


class BoeschungsProzedur(Prozedur):
    """Die ganze Böschung, geprüft, gerechnet und aufgeschrieben."""

    def __init__(self, boeschung: "Boeschungsobjekt", **kwargs) -> None:
        super().__init__(**kwargs)
        self.boeschung = boeschung

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        return self.boeschung.rechnen_und_schreiben(e, p)


class Boeschungsobjekt(Rechenobjekt):
    """Eine Böschung, fertig für das Rechenwerk."""

    WAS = T("Böschung")

    def __init__(self, *, name: str, kennung: str, praefix: str, boeschung: Union[Boeschung, Hang],
                 verfahren: Lamellenverfahren, vorgaben: Mapping[str, Groesse],
                 wasser: Optional[Baustoff] = None, erdbebenwahl: Optional[Erdbebenwahl] = None,
                 meldungen: Sequence[Meldung] = ()) -> None:
        """
        ``boeschung`` die gezeichnete -- oder ein Hang, die unendlich lange;
        ``verfahren`` das der Gleitkreise; ``vorgaben`` je Feld der Vorgaben
        seine Zahl, wie sie eingegeben ist; ``wasser`` die Flüssigkeit des
        Grundwassers, nur mit Spiegel oder Hangwasser; ``erdbebenwahl``, was
        für das Erdbeben gewählt ist, nur mit Erdbeben; ``meldungen`` die der
        Beschreibung: ein Verweis ins Leere, eine doppelte Kennung.
        """
        self.name = name
        self.kennung = kennung
        self.id = praefix
        self.boeschung = boeschung
        self.art = Boeschungsart.UNENDLICH if isinstance(boeschung, Hang) else Boeschungsart.BELIEBIG
        """Wie sie beschrieben ist -- danach richten sich ihre :data:`VORGABEN`, wie nach dem Erdbeben."""
        self.verfahren = verfahren
        self.erdbebenwahl = erdbebenwahl
        self.erdbeben = Erdbeben.OHNE if erdbebenwahl is None else Erdbeben.MIT
        """Ob mit Erdbeben -- danach richten sich seine :data:`VORGABEN`."""
        self.wasser = wasser
        self.meldungen = list(meldungen)
        self.definitionen: Dict[str, WertDef] = {}
        self.berechnungen = []
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                d, vorgabe = f.vorgabe(self.id, self.abschnitt(), gruppe.titel, vorgaben[f.kurz])
                self.definitionen[f.kurz] = d
                self.berechnungen.append(vorgabe)
        if wasser is not None:
            d_w, gamma_w = raumlast(self.id, self.abschnitt(), wasser)
            self.definitionen["gamma_w"] = d_w
            self.berechnungen.append(gamma_w)
        self.rechnung = BoeschungsProzedur(
            self, id=f"{self.id}.rechnung", ausgaben=[],
            bezuege=[Eingabebezug(k, d.id) for k, d in self.definitionen.items()],
            titel=T("Böschung"), abschnitt=self.abschnitt())
        """Die Prozedur, die die Böschung rechnet -- ihr Befund: :class:`Boeschungsbefund`."""
        self.berechnungen.append(self.rechnung)

    @property
    def baustoffe(self) -> Sequence[Baustoff]:
        return (self.wasser,) if self.wasser is not None else ()

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("Böschung: {name}", name=self.name), self.id, thema=THEMA)

    def ziele(self) -> List[str]:
        """Was ein Lauf rechnen muss: die Böschung."""
        return [self.rechnung.id]

    def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        """
        Die Böschung geprüft und gerechnet, die Herleitung geschrieben -- die
        gezeichnete (:meth:`_gezeichnet`) oder der Hang, die unendlich lange.
        γ_Q und ψ_2 hat nur die gezeichnete: der Hang hat keine Lasten.
        """
        gamma_w = e.g("gamma_w").zahl if e.hat("gamma_w") else 0.0
        faktoren = Teilfaktoren(e.g("gamma_phi").zahl, e.g("gamma_c").zahl, e.g("gamma_cu").zahl,
                                e.g("gamma_Q").zahl if e.hat("gamma_Q") else 0.0)
        ersatzkraft = (Ersatzkraft(self.erdbebenwahl, e.g("q_h").zahl,
                                   e.g("psi_2").zahl if e.hat("psi_2") else 0.0)
                       if self.erdbebenwahl is not None else None)
        gamma_R = e.g("gamma_R").zahl
        if isinstance(self.boeschung, Hang):
            befund = hang_rechnen(self.boeschung, self.meldungen + hang_pruefen(self.boeschung, gamma_w),
                                  faktoren, ersatzkraft, gamma_R, gamma_w)
        else:
            befund = self._gezeichnet(faktoren, ersatzkraft, gamma_R, gamma_w)
        herleitung.schreiben(p, befund, self.id)
        return Ausfuehrung({}, befund=befund)

    def _gezeichnet(self, faktoren: Teilfaktoren, ersatzkraft: Optional[Ersatzkraft], gamma_R: float,
                    gamma_w: float) -> Boeschungsbefund:
        """
        Die gezeichnete Böschung geprüft, ihre Gleitkreise und Gleitpolygone
        gerechnet, ihre Suchraster abgesucht. Stimmt schon ihre Beschreibung
        nicht -- ein Verweis ins Leere, eine doppelte Kennung --, sagt sie nur
        das: eine halb gebaute Zeichnung zu prüfen, führte in die Irre, etwa
        mit «noch keine Schicht», wo eine gezeichnet ist.
        """
        # Eine Last, eine Wand, ein Anker, aus denen sich nichts rechnen lässt, fehlen der
        # Rechnung; ihre Meldungen stehen bei ihnen.
        b, an_teilen = teile_pruefen(self.boeschung)
        zeichnung = self.meldungen or zeichnung_pruefen(b)
        beben = erdbeben_hinweise(b) if ersatzkraft is not None else []
        befund = Boeschungsbefund(
            b, zeichnung + boden_pruefen(b) + wasser_pruefen(b, gamma_w) + beben,
            gezeichnet=not any(m.haelt_an for m in zeichnung), verfahren=self.verfahren,
            faktoren=faktoren, ersatzkraft=ersatzkraft, gamma_R=gamma_R, gamma_w=gamma_w,
            zu_teilen=an_teilen)
        if befund.bereit:
            befund.rechner = Rechner(b, gamma_w, befund.faktoren, ersatzkraft)
            befund.kreise = [self._kreis(befund, k) for k in b.gleitkreise]
            befund.polygone = [self._polygon(befund, z) for z in b.polygone]
            befund.ausgeschlossen = [self._schnitt(befund, k) for k in b.ausschluesse]
            aussen = [k.koerper for k in befund.ausgeschlossen if k.koerper is not None]
            befund.raster = [self._raster(befund, r, aussen) for r in b.raster]
            befund.zu_teilen += _an_flaechen(befund)
        return befund

    @staticmethod
    def _schnitt(befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis:
        """Ein Kreis, nur in Lamellen geschnitten -- ohne Sicherheit."""
        k = befund.rechner.koerper(kreis)
        return Kreisergebnis(kreis, grund=k) if isinstance(k, str) else Kreisergebnis(kreis, koerper=k)

    @classmethod
    def _kreis(cls, befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis:
        """Ein Gleitkreis, gerechnet -- siehe :class:`Kreisergebnis`."""
        erg = cls._schnitt(befund, kreis)
        if erg.koerper is not None:
            _rechnen(befund, erg, befund.verfahren)
            erg.vergleich = Rechner.anders(erg.koerper, erg.bemessung, befund.verfahren.anderes)
        return erg

    @staticmethod
    def _polygon(befund: Boeschungsbefund, zug: Linie) -> Polygonergebnis:
        """Ein Gleitpolygon, gerechnet nach Janbu -- siehe :class:`Polygonergebnis`."""
        k = polygon_fehler(zug) or befund.rechner.koerper(zug)
        if isinstance(k, str):
            return Polygonergebnis(zug, grund=k)
        erg = Polygonergebnis(zug, koerper=k)
        _rechnen(befund, erg, Lamellenverfahren.JANBU)
        return erg

    @classmethod
    def _raster(cls, befund: Boeschungsbefund, raster: Suchraster,
                aussen: Sequence[Gleitkoerper]) -> Suchergebnis:
        """
        Ein Suchraster: die Suche und der Kreis, den sie fand, ganz gerechnet
        -- ohne Suche, wo es kein Viereck ist --, dazu, wo verlangt, die
        Polygonsuche von ihm aus.
        """
        erg = cls._kreissuche(befund, raster, aussen)
        if raster.polygon:
            erg.polygon = cls._polygonsuche(befund, erg, aussen)
        return erg

    @classmethod
    def _kreissuche(cls, befund: Boeschungsbefund, raster: Suchraster,
                    aussen: Sequence[Gleitkoerper]) -> Suchergebnis:
        """Die Suche eines Rasters und der Kreis, den sie fand."""
        fehler = raster_fehler(raster)
        if fehler:
            return Suchergebnis(Rasterergebnis(raster, [], [], []), grund=fehler)
        suche = raster_rechnen(befund.rechner, raster, befund.verfahren, aussen)
        if suche.gefunden is None:
            return Suchergebnis(suche, grund=_ohne_kreis(suche))
        kreis = cls._kreis(befund, suche.gefunden)
        k = kreis.koerper
        return Suchergebnis(suche, kreis,
                            ausschluss=ausschliessend(befund.boeschung, k, befund.gamma_w) if k else None,
                            schnittrand=bool(k) and am_schnittrand(befund.boeschung, k))

    @classmethod
    def _polygonsuche(cls, befund: Boeschungsbefund, s: Suchergebnis,
                      aussen: Sequence[Gleitkoerper]) -> Polygonsuchergebnis:
        """Vom Kreis aus, den das Raster fand, das ungünstigste Gleitpolygon -- siehe :class:`Polygonsuchergebnis`."""
        raster = s.raster
        if not s.zaehlt:
            return Polygonsuchergebnis(raster, grund=T("Ohne Kreis aus dem Suchraster "
                                                       "{raster.name} sucht es kein Gleitpolygon.",
                                                       raster=raster))
        suche = polygon_suchen(befund.rechner, s.kreis.koerper, raster.polygonfall, raster.t_min,
                               aussen)
        if not suche.zaehlt:
            return Polygonsuchergebnis(raster, suche, s.kreis, grund=(
                T("Vom Kreis aus, den das Suchraster {raster.name} fand, fand die Suche kein "
                  "Gleitpolygon, das zählt.", raster=raster)))
        return Polygonsuchergebnis(raster, suche, s.kreis, cls._polygon(befund, suche.gefunden))


def _rechnen(befund: Boeschungsbefund, erg: Gleitergebnis, verfahren: Lamellenverfahren) -> None:
    """
    Wie sicher der Gleitkörper von ``erg`` ist: was Wände und Anker ihm
    entgegenhalten, je Lastfall, der ungünstigere und mit
    charakteristischen Werten.
    """
    k, r = erg.koerper, befund.rechner
    erg.halt = r.halt.kraefte(k)
    erg.lastfaelle = r.lastfaelle(k, verfahren, sum(h.delta_R for h in erg.halt))
    erg.bemessung = min(erg.lastfaelle, key=lambda s: s.F)
    erg.charakteristisch = Rechner.charakteristisch(k, erg.bemessung)


def _ohne_kreis(suche: Rasterergebnis) -> str:
    """Warum im Raster kein Kreis zählt, als Satz -- je Grund, wie viele."""
    return T("Im Suchraster {name} zählt keiner der {anzahl} Kreise: {gruende}.",
             name=suche.raster.name, anzahl=suche.anzahl, gruende=verbunden(gruende(suche), ", "))


def _an_flaechen(befund: Boeschungsbefund) -> List[Meldung]:
    """Die Meldungen an den Kreisen, Polygonen und Rastern -- siehe :attr:`Boeschungsbefund.zu_teilen`."""
    meldungen = [Meldung(T("{wer} {grund}.", wer=k.wer, grund=k.grund), (k.name,))
                 for k in [*befund.kreise, *befund.polygone] if k.grund]
    meldungen += [Meldung(T("Der ausgeschlossene Gleitkreis {k.kreis.name} {k.grund} – er "
                            "schliesst nichts aus.", k=k), (k.kreis.name,))
                  for k in befund.ausgeschlossen if k.grund]
    for r in befund.raster:
        if r.grund:
            meldungen.append(Meldung(r.grund, (r.raster.name,)))
            continue
        if r.suche.am_rand:
            meldungen.append(Meldung(am_rand(r.suche), (r.raster.name,), fehler=False))
        if r.suche.angehalten:
            meldungen.append(Meldung(angehalten(r.raster.name, r.suche.gerechnet, T("Kreisen")),
                                     (r.raster.name,), fehler=False))
        if r.schnittrand:
            meldungen.append(Meldung(schnittrand(r), (r.raster.name,), fehler=False))
        polygon = r.polygon.suche if r.polygon is not None else None
        if polygon is not None and polygon.angehalten:
            meldungen.append(Meldung(angehalten(r.raster.name, polygon.gerechnet,
                                                T("Polygonzügen")),
                                     (r.raster.name,), fehler=False))
        # Grau: der Kreis des Rasters urteilt trotzdem.
        if r.polygon is not None and r.polygon.grund:
            meldungen.append(Meldung(r.polygon.grund, (r.raster.name,), fehler=False))
    return meldungen


def angehalten(raster: str, n: int, was: str) -> str:
    """
    Der Hinweis, wo eine Suche des Rasters ``raster`` beim Höchstwert
    anhielt, nach ``n`` Gleitflächen -- ``was`` sagt welchen: «Kreisen»,
    «Polygonzügen». Der Höchstwert ist nach Vorgabe, nicht nachgeschlagen.
    """
    return (T("Die Suche des Suchrasters {raster} hielt nach {n} {was} an, beim Höchstwert, ehe "
              "der Simplex sich zusammenzog: ein etwas kleineres F ist möglich.",
              raster=raster, n=n, was=was))


def schnittrand(s: Suchergebnis) -> str:
    """Der Hinweis, wo der gefundene Gleitkörper eines Rasters bis an den Rand des Schnitts reicht."""
    return (T("Der Gleitkörper, den das Suchraster {s.raster.name} fand, reicht bis an den Rand "
              "des Schnitts: dahinter kann ein ungünstigerer liegen – die Schichten weiter "
              "zeichnen.", s=s))


def am_rand(suche: Rasterergebnis) -> str:
    """Der Hinweis, wo der ungünstigste Kreis eines Rasters an dessen Rand liegt."""
    return T("Im Suchraster {name} liegt der ungünstigste Kreis am Rand: {wo}. Ausserhalb kann "
             "ein ungünstigerer liegen – das Raster verschieben oder grösser wählen.",
             name=suche.raster.name, wo=aufgezaehlt(suche.am_rand))
