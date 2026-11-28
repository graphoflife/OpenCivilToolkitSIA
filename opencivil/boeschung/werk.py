"""
opencivil/boeschung/werk.py -- eine Böschung im Rechenwerk.

VERANTWORTUNG:
Was eine Böschung im Rechenwerk anmeldet: die Zahlen ihres Nachweises
(:data:`~opencivil.boeschung.verfahren.VORGABEN`), mit Grundwasser die
Raumlast ihres Wassers, und eine Prozedur, die ihre Zeichnung prüft
(:mod:`~opencivil.boeschung.pruefen`), jeden Gleitkreis von Hand in Lamellen
schneidet (:mod:`~opencivil.boeschung.lamellen`), seine Sicherheit rechnet
(:mod:`~opencivil.boeschung.verfahren`) und die Herleitung der Böschung
schreibt (:mod:`~opencivil.boeschung.herleitung`). Den Nachweis je Kreis
führt :mod:`~opencivil.boeschung.nachweis`.

DAS ERGEBNIS:
kommt als Befund in die Lösung (:class:`Boeschungsbefund`); Zeichnung,
Zusammenfassung und Nachweis lesen es dort. Eine Böschung, der etwas fehlt,
ist ein Befund mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter. Ein Kreis, der keinen Gleitkörper schneidet, hält nur sich
selbst auf: seine Meldung steht bei den Kreisen (:attr:`Boeschungsbefund.zu_kreisen`).

NOCH OHNE SUCHE:
Das Raster der Mittelpunkte, die Suche nach dem ungünstigsten Gleitkörper,
Polygone, Wand, Anker, rasche Absenkung und Erdbeben kommen in den nächsten
Schritten (Plan vom 2026-11-27, Schritt 15 c–g).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Mapping, Optional, Sequence

from opencivil.boeschung import herleitung
from opencivil.boeschung.lamellen import Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import Boeschung, Gleitkreis
from opencivil.boeschung.pruefen import boden_pruefen, wasser_pruefen, zeichnung_pruefen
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

    zu_kreisen: List[Meldung] = field(default_factory=list)
    """Je Kreis, der keinen Gleitkörper schneidet, warum -- rot, aber nur an ihm."""

    @property
    def bereit(self) -> bool:
        """Ob die Böschung rechnet: keine Meldung hält sie auf."""
        return not any(m.haelt_an for m in self.meldungen)

    def kreis(self, name: str) -> Kreisergebnis:
        """Das Ergebnis des Kreises ``name``."""
        return next(k for k in self.kreise if k.kreis.name == name)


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
            befund.zu_kreisen = [
                Meldung(f"Der Gleitkreis {k.kreis.name} {k.grund}.", (k.kreis.name,))
                for k in befund.kreise if k.grund]
        herleitung.schreiben(p, befund)
        return Ausfuehrung({}, befund=befund)

    @staticmethod
    def _kreis(befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis:
        """Ein Gleitkreis von Hand, gerechnet -- siehe :class:`Kreisergebnis`."""
        k = gleitkoerper(befund.boeschung, kreis, befund.gamma_w)
        if isinstance(k, str):
            return Kreisergebnis(kreis, grund=k)
        v = befund.verfahren
        return Kreisergebnis(kreis, k, bemessung=sicherheit(k, v, befund.faktoren),
                             vergleich=sicherheit(k, v.anderes, befund.faktoren),
                             charakteristisch=sicherheit(k, v, CHARAKTERISTISCH))
