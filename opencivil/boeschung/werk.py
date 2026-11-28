"""
opencivil/boeschung/werk.py -- eine Böschung im Rechenwerk.

VERANTWORTUNG:
Was eine Böschung im Rechenwerk anmeldet: die Zahlen ihres Nachweises
(:data:`~opencivil.boeschung.verfahren.VORGABEN`), mit Grundwasser die
Raumlast ihres Wassers, und eine Prozedur, die ihre Zeichnung prüft
(:mod:`~opencivil.boeschung.pruefen`), jeden Gleitkreis von Hand in Lamellen
schneidet (:mod:`~opencivil.boeschung.lamellen`), seine Sicherheit rechnet
(:mod:`~opencivil.boeschung.verfahren`), in jedem Suchraster den
ungünstigsten Kreis sucht (:mod:`~opencivil.boeschung.suche`) und die
Herleitung der Böschung schreibt (:mod:`~opencivil.boeschung.herleitung`).
Den Nachweis je Kreis und Raster führt :mod:`~opencivil.boeschung.nachweis`.

DAS ERGEBNIS:
kommt als Befund in die Lösung (:class:`Boeschungsbefund`); Zeichnung,
Zusammenfassung und Nachweis lesen es dort. Eine Böschung, der etwas fehlt,
ist ein Befund mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter. Ein Kreis, der keinen Gleitkörper schneidet, und ein
Raster, in dem keiner zählt, halten nur sich selbst auf: ihre Meldungen
stehen bei ihnen (:attr:`Boeschungsbefund.zu_kreisen`).

DIE SUCHE:
Was sie findet, rechnet die Prozedur danach wie einen Kreis von Hand, mit
allen Lamellen und beiden Verfahren (:class:`Suchergebnis`). Ein
ausgeschlossener Kreis wird nur geschnitten: sein Gleitkörper begrenzt die
Suche (:attr:`Boeschungsbefund.ausgeschlossen`).

NOCH OHNE:
Polygone, Wand, Anker, rasche Absenkung und Erdbeben kommen in den nächsten
Schritten (Plan vom 2026-11-27, Schritt 15 d–g).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Mapping, Optional, Sequence, Union

from opencivil.boeschung import herleitung
from opencivil.boeschung.lamellen import Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import Boeschung, Gleitkreis, Suchraster
from opencivil.boeschung.pruefen import (
    boden_pruefen, raster_fehler, wasser_pruefen, zeichnung_pruefen,
)
from opencivil.boeschung.suche import (
    Rasterergebnis, am_schnittrand, ausschliessend, gruende, raster_rechnen,
)
from opencivil.boeschung.verfahren import (
    CHARAKTERISTISCH, VORGABEN, Kreisverfahren, Sicherheit, Teilfaktoren, sicherheit,
)
from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben, Prozedur
from opencivil.core.einheiten import Groesse
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.wert import WertDef
from opencivil.geotechnik.wasser import raumlast
from opencivil.material.basis import Baustoff
from opencivil.stabwerk.system import Meldung

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = "Böschung"


@dataclass
class Kreisergebnis:
    """
    Was ein Gleitkreis ergab: sein Gleitkörper und wie sicher er ist -- oder,
    warum er keinen schneidet (:attr:`grund`).
    """

    kreis: Gleitkreis
    koerper: Optional[Gleitkoerper] = None
    grund: str = ""
    """Warum er keinen Gleitkörper schneidet, als Satzteil -- leer, wo er einen hat."""

    bemessung: Optional[Sicherheit] = None
    """Nach dem gewählten Verfahren, mit den Bemessungswerten der Festigkeit: F(X_d)."""

    vergleich: Optional[Sicherheit] = None
    """Nach dem anderen Verfahren, ebenso -- zum Vergleich."""

    charakteristisch: Optional[Sicherheit] = None
    """Nach dem gewählten Verfahren, mit den charakteristischen Werten -- zur Auskunft."""

    @property
    def zaehlt(self) -> bool:
        """Ob er einen Gleitkörper hat, der ein Urteil gibt."""
        return self.koerper is not None


@dataclass
class Suchergebnis:
    """
    Was ein Suchraster ergab: die Suche (:class:`~opencivil.boeschung.suche.Rasterergebnis`)
    und der Kreis, den sie fand, gerechnet wie einer von Hand -- oder, warum
    keiner zählt (:attr:`grund`).
    """

    suche: Rasterergebnis
    kreis: Optional[Kreisergebnis] = None
    grund: str = ""
    """Warum im Raster kein Kreis zählt, als Satz -- leer, wo einer zählt."""

    ausschluss: Optional[Gleitkreis] = None
    """Der Gleitkreis, der den gefundenen ausschlösse (:func:`~opencivil.boeschung.suche.ausschliessend`)."""

    schnittrand: bool = False
    """Ob der gefundene Gleitkörper bis an den Rand des Schnitts reicht."""

    @property
    def raster(self) -> Suchraster:
        return self.suche.raster

    @property
    def zaehlt(self) -> bool:
        """Ob die Suche einen Gleitkörper fand, der ein Urteil gibt."""
        return self.kreis is not None and self.kreis.zaehlt


#: Ein Fall des Nachweises: ein Gleitkreis von Hand oder ein Suchraster.
Fall = Union[Kreisergebnis, Suchergebnis]


@dataclass
class Boeschungsbefund:
    """Was die Rechnung fand: die Böschung, ihre Meldungen und ihre Gleitkreise."""

    boeschung: Boeschung
    meldungen: List[Meldung]
    """Was an der Zeichnung und am Boden falsch ist oder fehlt -- die der Beschreibung zuerst."""

    gezeichnet: bool = False
    """Ob sich ihre Linien lesen lassen: keine Meldung zur Zeichnung hält sie auf."""

    verfahren: Kreisverfahren = Kreisverfahren.BISHOP
    faktoren: Teilfaktoren = CHARAKTERISTISCH
    """Die Partialfaktoren des Bodens, mit denen der Nachweis rechnet."""

    gamma_R: float = 1.0
    gamma_w: float = 0.0
    """Die Raumlast des Wassers in kN/m³ -- null ohne Grundwasserspiegel."""

    kreise: List[Kreisergebnis] = field(default_factory=list)
    """Je Gleitkreis von Hand sein Ergebnis -- leer, solange die Böschung nicht rechnet."""

    raster: List[Suchergebnis] = field(default_factory=list)
    """Je Suchraster, was die Suche fand -- leer, solange die Böschung nicht rechnet."""

    ausgeschlossen: List[Kreisergebnis] = field(default_factory=list)
    """Je ausgeschlossener Kreis sein Gleitkörper, ohne Sicherheit."""

    zu_kreisen: List[Meldung] = field(default_factory=list)
    """
    Je Kreis, der keinen Gleitkörper schneidet, und je Raster, in dem keiner
    zählt, warum -- rot, aber nur an ihm; grau, wo der ungünstigste Kreis
    eines Rasters an dessen Rand liegt.
    """

    @property
    def bereit(self) -> bool:
        """Ob die Böschung rechnet: keine Meldung hält sie auf."""
        return not any(m.haelt_an for m in self.meldungen)

    def kreis(self, name: str) -> Kreisergebnis:
        """Das Ergebnis des Kreises ``name``."""
        return next(k for k in self.kreise if k.kreis.name == name)

    def fall(self, name: str) -> Fall:
        """Das Ergebnis des Kreises oder Rasters ``name``."""
        return next((r for r in self.raster if r.raster.name == name), None) or self.kreis(name)


class BoeschungsProzedur(Prozedur):
    """Die ganze Böschung, geprüft, gerechnet und aufgeschrieben."""

    def __init__(self, boeschung: "Boeschungsobjekt", **kwargs) -> None:
        super().__init__(**kwargs)
        self.boeschung = boeschung

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        return self.boeschung.rechnen_und_schreiben(e, p)


class Boeschungsobjekt(Rechenobjekt):
    """Eine Böschung, fertig für das Rechenwerk."""

    WAS = "Böschung"

    def __init__(self, *, name: str, kennung: str, praefix: str, boeschung: Boeschung,
                 verfahren: Kreisverfahren, vorgaben: Mapping[str, Groesse],
                 wasser: Optional[Baustoff] = None, meldungen: Sequence[Meldung] = ()) -> None:
        """
        ``vorgaben`` je Feld der Vorgaben seine Zahl, wie sie eingegeben ist;
        ``wasser`` die Flüssigkeit des Grundwassers, nur mit Spiegel;
        ``meldungen`` die der Beschreibung: ein Verweis ins Leere, eine
        doppelte Kennung.
        """
        self.name = name
        self.kennung = kennung
        self.id = praefix
        self.boeschung = boeschung
        self.verfahren = verfahren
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
            titel="Böschung", abschnitt=self.abschnitt())
        """Die Prozedur, die die Böschung rechnet -- ihr Befund: :class:`Boeschungsbefund`."""
        self.berechnungen.append(self.rechnung)

    @property
    def baustoffe(self) -> Sequence[Baustoff]:
        return (self.wasser,) if self.wasser is not None else ()

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(f"Böschung: {self.name}", self.id, thema=THEMA)

    def ziele(self) -> List[str]:
        """Was ein Lauf rechnen muss: die Böschung."""
        return [self.rechnung.id]

    def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        """
        Die Böschung geprüft, ihre Gleitkreise gerechnet, die Herleitung
        geschrieben. Stimmt schon ihre Beschreibung nicht -- ein Verweis ins
        Leere, eine doppelte Kennung --, sagt sie nur das: eine halb gebaute
        Zeichnung zu prüfen, führte in die Irre, etwa mit «noch keine
        Schicht», wo eine gezeichnet ist.
        """
        b = self.boeschung
        gamma_w = e.g("gamma_w").zahl if e.hat("gamma_w") else 0.0
        zeichnung = self.meldungen or zeichnung_pruefen(b)
        befund = Boeschungsbefund(
            b, zeichnung + boden_pruefen(b) + wasser_pruefen(b, gamma_w),
            gezeichnet=not any(m.haelt_an for m in zeichnung), verfahren=self.verfahren,
            faktoren=Teilfaktoren(e.g("gamma_phi").zahl, e.g("gamma_c").zahl,
                                  e.g("gamma_cu").zahl),
            gamma_R=e.g("gamma_R").zahl, gamma_w=gamma_w)
        if befund.bereit:
            befund.kreise = [self._kreis(befund, k) for k in b.gleitkreise]
            befund.ausgeschlossen = [self._schnitt(befund, k) for k in b.ausschluesse]
            aussen = [k.koerper for k in befund.ausgeschlossen if k.koerper is not None]
            befund.raster = [self._raster(befund, r, aussen) for r in b.raster]
            befund.zu_kreisen = _zu_kreisen(befund)
        herleitung.schreiben(p, befund)
        return Ausfuehrung({}, befund=befund)

    @staticmethod
    def _schnitt(befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis:
        """Ein Kreis, nur in Lamellen geschnitten -- ohne Sicherheit."""
        k = gleitkoerper(befund.boeschung, kreis, befund.gamma_w)
        return Kreisergebnis(kreis, grund=k) if isinstance(k, str) else Kreisergebnis(kreis, k)

    @classmethod
    def _kreis(cls, befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis:
        """Ein Gleitkreis, gerechnet -- siehe :class:`Kreisergebnis`."""
        erg = cls._schnitt(befund, kreis)
        k, v = erg.koerper, befund.verfahren
        if k is not None:
            erg.bemessung = sicherheit(k, v, befund.faktoren)
            erg.vergleich = sicherheit(k, v.anderes, befund.faktoren)
            erg.charakteristisch = sicherheit(k, v, CHARAKTERISTISCH)
        return erg

    @classmethod
    def _raster(cls, befund: Boeschungsbefund, raster: Suchraster,
                aussen: Sequence[Gleitkoerper]) -> Suchergebnis:
        """
        Ein Suchraster: die Suche und der Kreis, den sie fand, ganz gerechnet
        -- ohne Suche, wo es kein Viereck ist.
        """
        fehler = raster_fehler(raster)
        if fehler:
            return Suchergebnis(Rasterergebnis(raster, [], [], []), grund=fehler)
        suche = raster_rechnen(befund.boeschung, raster, befund.gamma_w, befund.verfahren,
                               befund.faktoren, aussen)
        if suche.gefunden is None:
            return Suchergebnis(suche, grund=_ohne_kreis(suche))
        kreis = cls._kreis(befund, suche.gefunden)
        k = kreis.koerper
        return Suchergebnis(suche, kreis,
                            ausschluss=ausschliessend(befund.boeschung, k, befund.gamma_w) if k else None,
                            schnittrand=bool(k) and am_schnittrand(befund.boeschung, k))


def _ohne_kreis(suche: Rasterergebnis) -> str:
    """Warum im Raster kein Kreis zählt, als Satz -- je Grund, wie viele."""
    return (f"Im Suchraster {suche.raster.name} zählt keiner der {suche.anzahl} Kreise: "
            f"{', '.join(gruende(suche))}.")


def _zu_kreisen(befund: Boeschungsbefund) -> List[Meldung]:
    """Die Meldungen an den Kreisen und Rastern -- siehe :attr:`Boeschungsbefund.zu_kreisen`."""
    meldungen = [Meldung(f"Der Gleitkreis {k.kreis.name} {k.grund}.", (k.kreis.name,))
                 for k in befund.kreise if k.grund]
    meldungen += [Meldung(f"Der ausgeschlossene Gleitkreis {k.kreis.name} {k.grund} – er schliesst "
                          f"nichts aus.", (k.kreis.name,))
                  for k in befund.ausgeschlossen if k.grund]
    for r in befund.raster:
        if r.grund:
            meldungen.append(Meldung(r.grund, (r.raster.name,)))
            continue
        if r.suche.am_rand:
            meldungen.append(Meldung(am_rand(r.suche), (r.raster.name,), fehler=False))
        if r.schnittrand:
            meldungen.append(Meldung(schnittrand(r), (r.raster.name,), fehler=False))
    return meldungen


def schnittrand(s: Suchergebnis) -> str:
    """Der Hinweis, wo der gefundene Gleitkörper eines Rasters bis an den Rand des Schnitts reicht."""
    return (f"Der Gleitkörper, den das Suchraster {s.raster.name} fand, reicht bis an den Rand des "
            f"Schnitts: dahinter kann ein ungünstigerer liegen – die Schichten weiter zeichnen.")


def am_rand(suche: Rasterergebnis) -> str:
    """Der Hinweis, wo der ungünstigste Kreis eines Rasters an dessen Rand liegt."""
    return (f"Im Suchraster {suche.raster.name} liegt der ungünstigste Kreis am Rand: "
            f"{' und '.join(suche.am_rand)}. Ausserhalb kann ein ungünstigerer liegen – das "
            f"Raster verschieben oder grösser wählen.")
