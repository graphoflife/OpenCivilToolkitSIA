"""
opencivil/material/basis.py -- Gemeinsames Geruest fuer Baustoffe.

VERANTWORTUNG:
Ein Baustoff ist im Rechenwerk kein Sonderfall, sondern nur ein Namensraum
voller Werte und Berechnungen. Diese Datei stellt das Geruest bereit, mit dem
jede Materialart ihre Werte deklariert: die Vorlagen ihrer Kennwerte, die
Zeilen ihrer Sortentabelle (:class:`Sorte`) und den einen Erzeuger
(:func:`erzeuge`), der aus beidem ein Material giesst.

WARUM VORLAGEN UND EXEMPLARE GETRENNT SIND:
Im alten Code war die Liste der Betonvariablen eine Liste veraenderlicher
Objekte auf Modulebene, die zugleich als Vorlage und als Rechenobjekt diente.
Zwei Betone im selben Projekt haetten sich gegenseitig ueberschrieben. Hier
sind Vorlagen unveraenderliche Beschreibungen; ``erzeuge()`` giesst daraus fuer
jedes Material ein eigenes Exemplar mit eigenem Namensraum.

ALLES IST UEBERSCHREIBBAR:
Jeder abgeleitete Kennwert ist eine gewoehnliche Berechnung. Wer ihn von Hand
setzen will, ruft ``werk.setze(...)`` -- die Berechnung wird dann uebersprungen,
und im Bericht steht der Wert als 'vom Benutzer überschrieben'.
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from dataclasses import dataclass, field, replace
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.bereich import Bereich
from opencivil.core.berechnung import Berechnung, Eingabebezug, Formel, FormelFunktion, Vorgabe
from opencivil.core.einheiten import EINHEITSLOS, M_PRO_S2, N_PRO_MM2, Einheit, Groesse
from opencivil.core.latex import text_latex
from opencivil.core.protokoll import Abschnitt
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Quelle, WertDef, kennung_aus


#: Symbol mit optionalem Index und optionalem Hochgestellten, z.B. ``f_{yk}^{-}``.
_SYMBOL = re.compile(r"^(?P<basis>.+?)(?:_\{(?P<tief_lang>[^{}]*)\}|_(?P<tief_kurz>[^{}_^]))?"
                     r"(?P<hoch>\^\{.*\}|\^.)?$")



def mit_index(symbol: str, index: str) -> str:
    """
    Haengt einen Materialindex an ein Symbol an.

    Sind mehrere Betone oder Staehle im Spiel, traegt sonst jeder dasselbe
    Symbol: im Bericht staenden dann mehrere gleich aussehende Gleichungen mit
    verschiedenen Zahlen. Mit Index wird daraus ``f_{yd,\\text{B500B}}``.

    Ein vorhandener Tiefindex wird erweitert, ein Hochgestelltes bleibt aussen::

        f_{yd}        -> f_{yd,\\text{B500B}}
        E_s           -> E_{s,\\text{B500B}}
        \\gamma_s      -> \\gamma_{s,\\text{B500B}}
        f_{yk}^{-}    -> f_{yk,\\text{B500B}}^{-}
    """
    if not index:
        return symbol
    zusatz = rf"\text{{{text_latex(index)}}}"

    treffer = _SYMBOL.match(symbol)
    if not treffer:
        return rf"{symbol}_{{{zusatz}}}"

    basis = treffer.group("basis")
    tief = treffer.group("tief_lang")
    if tief is None:
        tief = treffer.group("tief_kurz")
    hoch = treffer.group("hoch") or ""

    neuer_tief = f"{tief},{zusatz}" if tief else zusatz
    return f"{basis}_{{{neuer_tief}}}{hoch}"


class Baustoffart(Wahl):
    BETON = "beton", T("Beton")
    BETONSTAHL = "betonstahl", T("Betonstahl")
    BAUSTAHL = "baustahl", T("Baustahl")
    SPANNSTAHL = "spannstahl", T("Spannstahl")
    HOLZ = "holz", T("Holz")
    PROFILBLECH = "profilblech", T("Profilblechstahl")
    FLUESSIGKEIT = "fluessigkeit", T("Flüssigkeit")
    MAUERWERK = "mauerwerk", T("Mauerwerk")
    BODEN = "boden", T("Boden")


#: Die Erdbeschleunigung, die aus einer Dichte ein Gewicht macht -- 10 m/s²
#: nach Vorgabe des Benutzers (2026-10-23): so wiegt Stahlbeton 25 kN/m³ und
#: Wasser 10 kN/m³. Bis 2026-11-27 stand sie bei den Stabwerken; seither
#: braucht sie auch die Fluessigkeit (:mod:`opencivil.material.fluessigkeit`).
ERDBESCHLEUNIGUNG = Groesse(10.0, M_PRO_S2)


def erdbeschleunigung(praefix: str, abschnitt: Abschnitt) -> Tuple[WertDef, Vorgabe]:
    """
    g des Bauteils mit dem Namensraum ``praefix``, als Vorgabe für sein
    Eigengewicht. Bis 2026-12-20 schrieben das Decke, Mauerwerk, Fundament
    und Balkensystem je selbst.
    """
    d = WertDef(id=f"{praefix}.g", symbol="g", einheit=M_PRO_S2,
                beschreibung=T("Erdbeschleunigung"), stellen=0)
    return d, Vorgabe(
        id=d.id, ausgabe=d, groesse=ERDBESCHLEUNIGUNG, abschnitt=abschnitt,
        titel=T("Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)"))


# ===========================================================================
# Vorlagen
# ===========================================================================


@dataclass(frozen=True)
class KennwertVorlage:
    """
    Beschreibung eines Baustoffkennwerts -- unabhaengig vom konkreten Material.

    Ist ``funktion`` gesetzt, wird der Kennwert gerechnet; sonst ist er eine
    Eingabe, deren Zahlenwert aus der Sortenvorlage kommt.
    """

    kurzname: str
    symbol: str
    einheit: Einheit = EINHEITSLOS
    beschreibung: str = ""
    referenz: str = ""
    stellen: int = 2

    funktion: Optional[FormelFunktion] = None
    vorlage_latex: Optional[str] = None
    eingaben: Tuple[str, ...] = ()
    """Kurznamen der Kennwerte desselben Baustoffs, die eingehen."""

    festwert: Optional[Groesse] = None
    """Normvorgabe, die nicht aus der Sortentabelle kommt (z.B. gamma_c)."""

    begruendung: str = ""

    name: str = ""
    """
    Name der Formel im Notizbuch, wo die Beschreibung nicht taugt -- siehe
    ``GleichungBlock.name``.
    """

    ueber: Optional[float] = 0.0
    ab: Optional[float] = None
    unter: Optional[float] = None
    """
    Wo eine Zahl fuer ihn liegen muss (:attr:`bereich`): ohne Angabe ueber
    null. Ein Boden darf keine Kohaesion haben und keine undrainierte
    Scherfestigkeit, c'_k = 0 und s_u,k = 0; sein Reibungswinkel liegt
    unter 90° (:mod:`opencivil.material.boden`). Seit 2026-12-18; bis dahin
    galt fuer jeden Kennwert «ueber null».
    """

    bis_kennwert: Optional[str] = None
    """
    Ein Kennwert desselben Materials, den dieser nicht uebersteigen darf --
    die feuchte Raumlast eines Bodens nicht die gesaettigte. Die Regel steht
    einmal, beim kleineren, wie :attr:`~opencivil.core.bereich.Bereich.bis_feld`
    bei einem Feld; gefragt wird sie mit den Zahlen, die gelten
    (:meth:`~opencivil.projekt.eintraege.MaterialEintrag.regeln`).
    """

    heisst: str = ""
    """
    Wie er in einer Meldung heisst, wo die Beschreibung dafuer zu lang ist:
    «Raumlast γ» -- leer: die Beschreibung.
    """

    @property
    def ist_berechnet(self) -> bool:
        return self.funktion is not None

    @property
    def bereich(self) -> Bereich:
        """
        Wo eine Zahl fuer ihn liegen muss: ohne eigene Grenzen ueber null.
        Festigkeiten, Moduln, Dehnungen, Teilsicherheitsbeiwerte sind ihrer
        Natur nach positiv; eine Null oder ein negativer Wert liefert keine
        falsche Zahl, sondern gar keine -- gamma_c = 0 endete in einem
        ZeroDivisionError, ein negatives f_ck in einer komplexen Wurzel.
        Beides kam als Absturzmeldung beim Benutzer an.

        Gefragt vor dem Rechnen und am Feld
        (:meth:`~opencivil.projekt.eintraege.MaterialEintrag.regeln`); bis zu
        ihm gehen die Pfeile (``materialarten`` im Katalog). Bis 2026-12-11
        hiess er ``kennwertbereich`` und stand beim Bauen.
        """
        return Bereich(self.heisst or self.beschreibung or self.kurzname, self.einheit,
                       ueber=self.ueber, ab=self.ab, unter=self.unter,
                       bis_feld=self.bis_kennwert)

    @property
    def ist_festwert(self) -> bool:
        return self.festwert is not None and self.funktion is None

    def definition(self, praefix: str, symbol_index: str = "") -> WertDef:
        return WertDef(
            id=f"{praefix}.{self.kurzname}",
            symbol=mit_index(self.symbol, symbol_index),
            einheit=self.einheit,
            beschreibung=self.beschreibung,
            referenz=self.referenz,
            stellen=self.stellen,
        )


def tabellenwert(kurzname: str, symbol: str, beschreibung: str, referenz: str, stellen: int,
                 einheit: Einheit = N_PRO_MM2) -> KennwertVorlage:
    """
    Ein Kennwert, dessen Zahl die Sortentabelle gibt -- meist eine
    Festigkeit in N/mm². Bis 2026-12-11 schrieben Baustahl, Holz und
    Mauerwerk je einen eigenen Helfer dafuer.
    """
    return KennwertVorlage(kurzname=kurzname, symbol=symbol, einheit=einheit,
                           beschreibung=beschreibung, referenz=referenz, stellen=stellen)


# ===========================================================================
# Baustoff
# ===========================================================================


@dataclass
class Baustoff(Rechenobjekt):
    """
    Ein konkretes Material im Modell: eigener Namensraum, eigene Berechnungen.

    Beispiel::

        c30 = beton("C30/37")
        werk.registriere(*c30.berechnungen)
        werk.setze(c30.id_von("f_ck"), Groesse(32, MPA))   # abweichender Wert
        loesung = werk.loese(c30.id_von("f_cd"))
    """

    WAS = T("Baustoff")

    id: str
    """Namensraum, z.B. ``beton.C30_37``."""

    name: str
    """Anzeigename, z.B. ``C30/37``."""

    art: Baustoffart
    sorte: str = ""

    symbol_index: str = ""
    """
    Index, der an die Symbole dieses Baustoffs gehaengt wird -- leer, solange
    es nur einen seiner Art gibt.

    Steht hier, damit auch die Nachweise ihn erreichen. Sie bauen Symbole wie
    ``f_{cd}`` selbst, und ohne den Index waere bei zwei Betonen nicht zu
    sehen, welcher gemeint ist. Vergeben wird er beim Aufbau des Projekts, wo
    sich zaehlen laesst, wie viele Baustoffe einer Art vorkommen.
    """

    definitionen: Dict[str, WertDef] = field(default_factory=dict)
    berechnungen: List[Berechnung] = field(default_factory=list)

    def eingabename(self, kurzname: str) -> str:
        """
        Der Name, unter dem ein Nachweis einen Kennwert dieses Baustoffs
        liest, z.B. ``E_s__B500B`` -- mit der Kennung des Baustoffs, weil ein
        Nachweis die Kennwerte mehrerer Baustoffe nebeneinander lesen kann.
        """
        return f"{kurzname}__{kennung_aus(self.id)}"

    def bezug(self, kurzname: str) -> Eingabebezug:
        """Ein Kennwert als Eingabe eines Nachweises, unter :meth:`eingabename`."""
        return Eingabebezug(self.eingabename(kurzname), self.id_von(kurzname))

    def definition(self, kurzname: str) -> WertDef:
        return self.definitionen[self.kurzname_pruefen(kurzname)]

    def kurzname_pruefen(self, kurzname: str) -> str:
        if kurzname not in self.definitionen:
            raise KeyError(T("Baustoff '{name}' kennt keinen Kennwert '{kurzname}'.",
                             name=self.name, kurzname=kurzname))
        return kurzname

    @property
    def kennwerte(self) -> Tuple[str, ...]:
        return tuple(self.definitionen)

    def ins_rechenwerk(self, werk) -> "Baustoff":
        """
        Meldet Berechnungen und Sortenwerte beim Rechenwerk an.

        Die Sortenwerte werden als :class:`Vorgabe`-Berechnungen registriert und
        nicht als gesetzte Eingaben -- so bleiben sie normale Knoten im Graphen
        und der Benutzer kann sie mit ``werk.setze(...)`` ueberschreiben.

        Mehrfaches Anmelden ist ausdruecklich erlaubt und wirkungslos: derselbe
        Beton wird von jedem Querschnitt gebraucht, der ihn verwendet, und keiner
        von ihnen kann wissen, ob ein anderer ihn schon angemeldet hat.
        """
        if self.ist_angemeldet(werk):
            return self
        werk.definiere(*self.definitionen.values())
        werk.registriere(*self.berechnungen)
        return self

    def ist_angemeldet(self, werk) -> bool:
        """Prueft, ob dieser Baustoff im Rechenwerk schon bekannt ist."""
        return bool(self.berechnungen) and werk.kennt_berechnung(self.berechnungen[0].id)

    def __repr__(self) -> str:
        return f"Baustoff({self.name!r}, {len(self.berechnungen)} Berechnungen)"


# ===========================================================================
# Sorten
# ===========================================================================


class Sorte(ABC):
    """
    Eine Zeile einer Sortentabelle: welche Zahlen ein Material dieser Sorte
    bekommt (:meth:`werte`), und wo die Normstelle eines Kennwerts eine
    andere ist als in den Vorlagen seiner Art (:attr:`referenzen`) -- beim
    «Stahl II». Jede Art hat ihre Zeile; eine ohne Werte faellt schon beim
    Laden ihrer Tabelle auf.
    """

    referenzen: Tuple[Tuple[str, str], ...] = ()

    @abstractmethod
    def werte(self) -> Dict[str, Groesse]:
        """Je Kennwert der Tabelle seine Zahl, in der Einheit seiner Vorlage."""


def zum_anlegen(erste: str, sorten: Iterable[str]) -> Tuple[str, ...]:
    """
    Die Sorten in der Folge, in der das Fenster «Neues Material» sie anbietet:
    ``erste`` vorne, die anderen wie in ihrer Tabelle -- bei jeder Art ausser
    dem Beton (:func:`~opencivil.material.beton.betonsorten_zum_anlegen`).
    Bis 2026-12-11 schrieb jede Art das selbst.
    """
    return (erste, *(s for s in sorten if s != erste))


# ===========================================================================
# Erzeugung
# ===========================================================================


def erzeuge(art: Baustoffart, sorten: Mapping[str, Sorte], vorlagen: Sequence[KennwertVorlage],
            sorte: str, *, name: Optional[str] = None, praefix: Optional[str] = None,
            abweichungen: Optional[Mapping[str, Groesse]] = None,
            symbol_index: str = "") -> Baustoff:
    """
    Giesst aus den Vorlagen einer Art ein Material der ``sorte``, mit eigenem
    Namensraum -- die eine Stelle fuer jede Art; ihr Erzeuger
    (:func:`~opencivil.material.beton.beton` und die anderen) nennt nur
    Tabelle und Vorlagen. Die Zahlen gibt die Zeile der Tabelle
    (:meth:`Sorte.werte`), mit ihren eigenen Normstellen; ``abweichungen``
    gehen vor, etwa bei einem eigenen Material. ``name`` ist sonst die Sorte;
    ``praefix`` gibt einen eigenen Namensraum, wo es mehrere derselben Sorte
    gibt; ``symbol_index`` haengt an jedes Zeichen. Bis 2026-12-11 schrieb
    jede Art diesen Rahmen selbst.
    """
    if sorte not in sorten:
        raise ValueError(T("Unbekannte Sorte '{sorte}' für {art}. Verfügbar: {liste}.",
                           sorte=sorte, art=art.beschriftung, liste=verbunden(sorten, ", ")))
    zeile = sorten[sorte]
    eigene = dict(zeile.referenzen)
    vorlagen = tuple(replace(v, referenz=eigene[v.kurzname]) if v.kurzname in eigene else v
                     for v in vorlagen)
    werte = {**zeile.werte(), **(abweichungen or {})}
    name = name or sorte
    namensraum = praefix or f"{art.value}.{kennung_aus(sorte)}"
    definitionen = {v.kurzname: v.definition(namensraum, symbol_index) for v in vorlagen}
    berechnungen: List[Berechnung] = []
    abschnitt = Abschnitt(verbunden((art.beschriftung, name), ": "), namensraum,
                          thema=art.beschriftung)

    for vorlage in vorlagen:
        ausgabe = definitionen[vorlage.kurzname]
        bid = f"{namensraum}.{vorlage.kurzname}"

        if vorlage.ist_berechnet:
            fehlend = [e for e in vorlage.eingaben if e not in definitionen]
            if fehlend:
                raise ValueError(
                    T("Kennwert '{kurzname}' von '{name}' verweist auf unbekannte Kennwerte {fehlend}.",
                      kurzname=vorlage.kurzname, name=name, fehlend=fehlend)
                )
            berechnungen.append(
                Formel(
                    id=bid,
                    ausgabe=ausgabe,
                    eingaben={e: definitionen[e].id for e in vorlage.eingaben},
                    vorlage=vorlage.vorlage_latex,
                    funktion=vorlage.funktion,
                    begruendung=vorlage.begruendung,
                    abschnitt=abschnitt,
                    name=vorlage.name,
                )
            )
            continue

        # Ein ausdruecklich angegebener Wert schlaegt die Normvorgabe -- so
        # lassen sich auch Teilsicherheitsbeiwerte projektweise anpassen.
        groesse = werte.get(vorlage.kurzname, vorlage.festwert)
        if groesse is None:
            raise ValueError(
                T("Fuer '{name}' fehlt der Zahlenwert des Kennwerts '{kurzname}'.",
                  name=name, kurzname=vorlage.kurzname)
            )
        berechnungen.append(
            Vorgabe(
                id=bid,
                ausgabe=ausgabe,
                groesse=groesse,
                quelle=Quelle.VORGABE,
                begruendung=vorlage.begruendung,
                abschnitt=abschnitt,
            )
        )

    return Baustoff(
        id=namensraum,
        name=name,
        art=art,
        sorte=sorte,
        symbol_index=symbol_index,
        definitionen=definitionen,
        berechnungen=berechnungen,
    )
