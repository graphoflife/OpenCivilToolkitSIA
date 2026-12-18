"""
opencivil/material/arten.py -- die Materialarten des Projekts, je eine Zeile.

VERANTWORTUNG:
Was Projekt, Aufbau und Oberflaeche ueber eine Materialart wissen muessen:
ihre Sorten und Kennwerte, wie ein Material entsteht, womit seine Kennung
und der Name eines eigenen beginnen, worauf die Kennwerte stehen, welcher
Kennwert welche Rolle spielt (:class:`Rollen`) -- daraus, ob sie einen
Wertesatz hat -- und wie ein Satz sie nennt, mit ihrem Begriff aus dem
Lexikon (:attr:`Materialart.begriff`). Die Oberflaeche liest dasselbe aus
dem Katalog (``materialarten``).

Bis 2026-11-15 stand das an sieben Stellen je von Hand, als Zuordnung von
«beton» und «betonstahl» -- der Baustahl haette an jeder dazukommen muessen,
und eine vergessene fiele erst beim Anlegen auf.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Mapping, Sequence, Tuple

from opencivil.core.sprache import Begriff, Begriffe, T, satzanfang
from opencivil.material.basis import (
    Baustoff, Baustoffart, KennwertVorlage, Sorte, erzeuge, zum_anlegen,
)
from opencivil.material.baustahl import BAUSTAHL_VORLAGEN, BAUSTAHLSORTEN, ERSTER_BAUSTAHL
from opencivil.material.beton import BETON_VORLAGEN, BETONSORTEN, betonsorten_zum_anlegen
from opencivil.material.boden import BODEN_VORLAGEN, BODENSORTEN, ERSTER_BODEN
from opencivil.material.boden import SORTENNAMEN as BODENNAMEN
from opencivil.material.betonstahl import ERSTER_STAHL, STAHL_VORLAGEN, STAHLSORTEN
from opencivil.material.fluessigkeit import (
    ERSTE_FLUESSIGKEIT, FLUESSIGKEIT_VORLAGEN, FLUESSIGKEITSSORTEN, SORTENNAMEN,
)
from opencivil.material.holz import ERSTES_HOLZ, HOLZ_VORLAGEN, HOLZSORTEN
from opencivil.material.mauerwerk import ERSTES_MAUERWERK, MAUERWERK_VORLAGEN, MAUERWERKSSORTEN
from opencivil.material.profilblech import (
    ERSTES_PROFILBLECH, PROFILBLECH_VORLAGEN, PROFILBLECHSORTEN,
)
from opencivil.material.spannstahl import (
    ERSTER_SPANNSTAHL, SPANNSTAHL_VORLAGEN, SPANNSTAHLSORTEN, TABELLE_7, Erzeugnis,
)


@dataclass(frozen=True)
class Rollen:
    """
    Welcher Kennwert einer Materialart welche Rolle spielt -- die eine Stelle
    dafuer. Ein Stab nimmt daraus Modul, Schubmodul und Dichte
    (:mod:`opencivil.stabwerk.rechnung`), der Verbund Modul und Beiwert, das
    Gesetz des Querschnitts Modul und Festigkeit, diese im Wertesatz
    (:mod:`opencivil.querschnitt.werkstoffe`). Leer, wo keine Rechnung die
    Rolle fragt; einen Beiwert hat, wer eine Festigkeit hat. Bis 2026-12-11
    stand das je von Hand in sieben Tabellen: im Stabwerk, im Verbund, in der
    rissfreien Analyse, am Wertesatz, in der Rechenwahl und in den Linien der
    Seite.
    """

    modul: str = ""
    """
    Der Elastizitaetsmodul: ein Stab rechnet ungerissen, beim Beton also mit
    dem Mittelwert ``E_cm`` (SIA 262:2025, 4.1.4.1.3), beim Holz mit dem
    Mittelwert in Faserrichtung (SIA 265:2012, 2.1.5).
    """

    schubmodul: str = ""
    """Der Schubmodul -- fuer die Torsion eines Stabs im Raum."""

    dichte: str = ""
    """
    Woraus das Eigengewicht eines Stabs wird: beim Beton die Dichte des
    Stahlbetons (Benutzer, 2026-10-23), beim Holz die aus der mittleren
    Raumlast nach SIA 261.
    """

    festigkeit: Tuple[str, ...] = ()
    """
    Wo das Plateau des Gesetzes liegt: der Bemessungswert und der
    charakteristische -- zwischen beiden waehlt der Wertesatz
    (:class:`~opencivil.querschnitt.gesetzwahl.Werkstoffsatz`). Ohne hat die
    Art keinen Satz (:attr:`Materialart.mit_satz`).
    """

    druckfestigkeit: Tuple[str, ...] = ()
    """Dasselbe auf Druck, wo es eigens steht: beim Betonstahl."""

    beiwert: str = ""
    """Der Widerstandsbeiwert zwischen den beiden Werten der Festigkeit."""


@dataclass(frozen=True)
class Materialart:
    art: Baustoffart
    sorten: Mapping[str, Sorte]
    vorlagen: Tuple[KennwertVorlage, ...]
    anlegen: Tuple[str, ...]
    """Die Sorten in der Folge, in der das Fenster «Neues Material» sie anbietet."""

    kennung: str
    """Womit die Kennung beginnt: b1, s1, st1, sp1, h1, pb1, fl1, mw1, bo1."""

    eigene: str
    """
    Womit der Name eines eigenen Materials beginnt: BE1, S1, ST1 (Benutzer,
    2026-10-16), SP1 beim Spannstahl, H1 beim Holz, PB1 beim Profilblechstahl,
    FL1 bei einer Fluessigkeit, MW1 beim Mauerwerk, BO1 bei einem Boden.
    """

    grundlage: str
    """Worauf die Kennwerte einer Normsorte stehen -- so steht es in der Oberflaeche."""

    grundlagen: Mapping[str, str] = field(default_factory=dict)
    """
    Je Sorte, deren Kennwerte anderswo stehen, worauf -- beim Betonstahl der
    «Stahl II» aus SIA 269/2:2011 (:data:`~opencivil.material.betonstahl.STAHL_II`).
    """

    erzeugnisse: Mapping[str, Tuple[Erzeugnis, ...]] = field(default_factory=dict)
    """
    Je Sorte, in welchen Erzeugnissen es sie gibt -- beim Spannstahl Draehte,
    Litzen und Staebe nach Tabelle 7; die anderen Arten haben keine Liste.
    """

    erzeugnisquelle: str = ""
    """Wo die Erzeugnisse stehen."""

    namen: Mapping[str, str] = field(default_factory=dict)
    """
    Je Sorte, deren Name ein Wort ist, wie sie heisst -- als Satz, in jeder
    Sprache seiner (:meth:`sortenname`). Eine Sorte wie C30/37 heisst
    ueberall gleich und steht nicht hier.
    """

    rollen: Rollen = Rollen()
    """Welcher Kennwert welche Rolle spielt."""

    aus_norm: bool = True
    """
    Ob die festen Sorten dieser Art in einer Norm stehen: dann heissen sie in
    der Oberflaeche «Normsorte nach SIA», mit der Marke «SIA». Das Wasser
    steht in keiner (:mod:`opencivil.material.fluessigkeit`), das
    Lockergestein auch nicht (:mod:`opencivil.material.boden`) -- sie
    bleiben, wie sie sind, sind aber keine Normsorten.
    """

    def bauen(self, sorte: str, **angaben: Any) -> Baustoff:
        """
        Ein Material dieser Art aus ihrer Tabelle und ihren Vorlagen -- wie
        :func:`~opencivil.material.basis.erzeuge`. Bis 2026-12-11 stand hier
        je Art ihr eigener Erzeuger.
        """
        return erzeuge(self.art, self.sorten, self.vorlagen, sorte, **angaben)

    @property
    def begriff(self) -> Begriff:
        """
        Wie die Art heisst, aus dem Lexikon: in jeder Sprache mit ihrem
        Geschlecht, auf Deutsch «der Beton», «die Flüssigkeit», «das Holz».
        Bis 2026-11-26 stand «Neuer» und «einen» fest im Text, bis 2026-11-27
        kannte die Art nur maennlich und saechlich, bis 2026-12-12 trug sie
        ihr Geschlecht selbst.
        """
        return Begriff(self.art.beschriftung)

    @property
    def titel(self) -> str:
        """«Beton», in jeder Sprache mit grossem Anfang: «Béton»."""
        return satzanfang(self.begriff)

    @property
    def mit_satz(self) -> bool:
        """
        Ob ein Material dieser Art mit Bemessungswerten oder charakteristischen
        rechnen kann -- ob die Rechenwahl ihm einen Wertesatz gibt
        (:class:`~opencivil.querschnitt.gesetzwahl.Werkstoffsatz`): wenn seine
        Festigkeit beide hat (:attr:`Rollen.festigkeit`). Das Holz hat keinen
        Satz: SIA 265:2012 nennt nur Bemessungswerte. Eine Fluessigkeit traegt
        nichts. Bis 2026-11-27 nahmen zwei Stellen je von Hand das Holz aus,
        bis 2026-12-11 stand es als eigener Schalter neben den Rollen.
        """
        return bool(self.rollen.festigkeit)

    def zeichen(self, kurzname: str) -> str:
        """Das Formelzeichen eines Kennwerts, wie seine Vorlage es nennt: ``f_{yd}``."""
        return next(v.symbol for v in self.vorlagen if v.kurzname == kurzname)

    def sortenname(self, sorte: str) -> str:
        """Wie die Sorte ``sorte`` heisst: «Wasser», auf Französisch «Eau» -- sonst ihr Schluessel."""
        return self.namen.get(sorte, sorte)

    def grundlage_von(self, sorte: str) -> str:
        """Worauf die Kennwerte der Normsorte ``sorte`` stehen -- ihre eigene oder die der Art."""
        return self.grundlagen.get(sorte, self.grundlage)

    @property
    def neu(self) -> T:
        """«Neuer Beton», «Neue Flüssigkeit», «Neues Holz»."""
        return T("{art:m=Neuer|f=Neue|n=Neues} {art}", art=self.begriff)

    @property
    def eigen(self) -> T:
        """«Eigener Beton», «Eigene Flüssigkeit», «Eigenes Holz»."""
        return T("{art:m=Eigener|f=Eigene|n=Eigenes} {art}", art=self.begriff)

    @property
    def einen(self) -> T:
        """Im Akkusativ: «einen Beton», «eine Flüssigkeit», «ein Holz»."""
        return T("{art:einen}", art=self.begriff)

    @property
    def keinen(self) -> T:
        """Im Akkusativ: «keinen Beton», «keine Flüssigkeit», «kein Holz»."""
        return T("{art:keinen}", art=self.begriff)

    @property
    def kein(self) -> T:
        """Im Nominativ: «kein Beton», «keine Flüssigkeit», «kein Holz»."""
        return T("{art:kein}", art=self.begriff)


MATERIALARTEN: Dict[str, Materialart] = {a.art.value: a for a in (
    Materialart(Baustoffart.BETON, BETONSORTEN, BETON_VORLAGEN,
                betonsorten_zum_anlegen(), kennung="b", eigene="BE",
                grundlage=T("Kennwerte nach SIA 262:2025, die Dichten und k_E nach Vorgabe"),
                rollen=Rollen(modul="E_cm", schubmodul="G_cm", dichte="rho_sb",
                              festigkeit=("f_cd", "f_ck"), beiwert="gamma_c")),
    Materialart(Baustoffart.BETONSTAHL, STAHLSORTEN, STAHL_VORLAGEN,
                zum_anlegen(ERSTER_STAHL, STAHLSORTEN), kennung="s", eigene="S",
                grundlage=T("Kennwerte nach SIA 262:2025, die Dichte nach Vorgabe"),
                grundlagen={s: v.grundlage for s, v in STAHLSORTEN.items() if v.grundlage},
                rollen=Rollen(modul="E_s", festigkeit=("f_yd", "f_yk"),
                              druckfestigkeit=("f_yd_druck", "f_yk_druck"), beiwert="gamma_s")),
    Materialart(Baustoffart.BAUSTAHL, BAUSTAHLSORTEN, BAUSTAHL_VORLAGEN,
                zum_anlegen(ERSTER_BAUSTAHL, BAUSTAHLSORTEN), kennung="st", eigene="ST",
                grundlage=T("Kennwerte nach SIA 263:2013"),
                rollen=Rollen(modul="E_a", schubmodul="G_a", dichte="rho_a",
                              festigkeit=("f_yd", "f_y"), beiwert="gamma_M1")),
    Materialart(Baustoffart.SPANNSTAHL, SPANNSTAHLSORTEN, SPANNSTAHL_VORLAGEN,
                zum_anlegen(ERSTER_SPANNSTAHL, SPANNSTAHLSORTEN), kennung="sp", eigene="SP",
                grundlage=T("Kennwerte nach SIA 262:2025"),
                erzeugnisse={s: v.erzeugnisse for s, v in SPANNSTAHLSORTEN.items()},
                erzeugnisquelle=TABELLE_7,
                rollen=Rollen(modul="E_p", festigkeit=("f_pd", "f_p01k"), beiwert="gamma_s")),
    Materialart(Baustoffart.HOLZ, HOLZSORTEN, HOLZ_VORLAGEN,
                zum_anlegen(ERSTES_HOLZ, HOLZSORTEN), kennung="h", eigene="H",
                grundlage=(T("Bemessungswerte nach SIA 265:2012 für Feuchteklasse 1, die Dichte "
                             "nach SIA 261:2020")),
                rollen=Rollen(modul="E_0_mean", schubmodul="G_mean", dichte="rho_mean")),
    Materialart(Baustoffart.PROFILBLECH, PROFILBLECHSORTEN, PROFILBLECH_VORLAGEN,
                zum_anlegen(ERSTES_PROFILBLECH, PROFILBLECHSORTEN), kennung="pb", eigene="PB",
                grundlage=T("Kennwerte nach SIA 264:2014, E_a nach SIA 263:2013"),
                rollen=Rollen(modul="E_a", festigkeit=("f_ypd", "f_yp"), beiwert="gamma_ap")),
    Materialart(Baustoffart.FLUESSIGKEIT, FLUESSIGKEITSSORTEN, FLUESSIGKEIT_VORLAGEN,
                zum_anlegen(ERSTE_FLUESSIGKEIT, FLUESSIGKEITSSORTEN), kennung="fl",
                eigene="FL", grundlage=T("Dichte nach Vorgabe, die Raumlast mit g = 10 m/s²"),
                namen=SORTENNAMEN, aus_norm=False),
    Materialart(Baustoffart.MAUERWERK, MAUERWERKSSORTEN, MAUERWERK_VORLAGEN,
                zum_anlegen(ERSTES_MAUERWERK, MAUERWERKSSORTEN), kennung="mw", eigene="MW",
                grundlage=(T("Kennwerte des Standardmauerwerks nach SIA 266:2015, die Dichte nach"
                             " Vorgabe"))),
    Materialart(Baustoffart.BODEN, BODENSORTEN, BODEN_VORLAGEN,
                zum_anlegen(ERSTER_BODEN, BODENSORTEN), kennung="bo", eigene="BO",
                grundlage=T("Kennwerte nach Vorgabe, nicht nachgeschlagen"),
                namen=BODENNAMEN, aus_norm=False),
)}

#: Dieselben Zeilen nach ihrer Art -- fuer wen einen Baustoff hat statt des
#: Namens seiner Art.
JE_ART: Dict[Baustoffart, Materialart] = {a.art: a for a in MATERIALARTEN.values()}


def rollen(art: Baustoffart) -> Rollen:
    """Welcher Kennwert einer Art welche Rolle spielt (:class:`Rollen`)."""
    return JE_ART[art].rollen


def keines(arten: Sequence[str]) -> T:
    """
    Was fehlt oder nicht passt, im Nominativ: «keine Flüssigkeit», «kein Beton,
    Baustahl oder Holz». Haben die Arten verschiedene Geschlechter, steht vor
    jeder ihr eigenes Wort: «kein Beton oder keine Flüssigkeit»
    (:class:`~opencivil.core.sprache.lexikon.Begriffe`). Die Oberflaeche
    bekommt den Satz fertig, an jedem Feld, das ein Material nimmt
    (``keines`` in :func:`~opencivil.projekt.feldkatalog.feldangaben`); bis
    2026-12-11 setzte sie ihn nach derselben Regel selbst zusammen.
    """
    return T("{arten:kein}", arten=Begriffe([MATERIALARTEN[a].begriff for a in arten], "oder"))
