"""
opencivil/bewehrungssuche/bewertung.py -- wie weit eine Bewehrung vom Ziel ist.

VERANTWORTUNG:
Die Platte, gegen die gesucht wird (:func:`arbeitskopie`), die eine Zahl,
an der sich jede Suche ausrichtet (:class:`Bewertung`), und die
konstruktiven Regeln, die jede Suche einhaelt (:class:`Regeln`). Laengs- und
Buegelsuche stehen beide darauf.

WELCHE NACHWEISE ZAEHLEN:
Die, die gebaut werden -- und gebaut wird nur, was eingeschaltet ist. Die
Schalter der Oberflaeche steuern also unmittelbar die Suche, ohne dass hier
eine zweite Liste gepflegt werden muesste. Ohne Kraefte fallen zusaetzlich
die Einwirkungen weg (siehe :func:`arbeitskopie`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

from opencivil.core.einheiten import MM, Groesse
from opencivil.core.sprache import T, meldung_von, normstelle
from opencivil.nachweis.konstruktive_regeln import (
    REFERENZ_TEILUNG, Stabreihe, groesste_teilung, kleinster_lichter_abstand, lagenabstaende,
)
from opencivil.projekt.meldung import ProjektFehler
from opencivil.querschnitt.platte import Richtung


# ===========================================================================
# Bewerten
# ===========================================================================

@dataclass
class Bewertung:
    """Wie weit eine Bewehrung von der Erfuellung entfernt ist."""

    rueckstand: float
    """
    Summe der Fehlbetraege, ``sum(max(0, 1 - alpha))`` ueber alle Nachweise.

    **Nicht** der schlechteste Grad. Der war die erste Fassung, und er hat die
    Suche zum Stehen gebracht: halten zwei Nachweise gleichzeitig das Minimum
    -- etwa sproedes Versagen in der 1. und in der 4. Lage bei gleicher
    Bewehrung --, dann hebt kein einzelner Schritt es, weil der jeweils andere
    stehen bleibt. Die Suche sah eine Ebene und gab auf, obwohl der naechste
    Durchmesser offensichtlich geholfen haette.

    Die Summe der Fehlbetraege kennt diese Ebene nicht: sie faellt, sobald
    *irgendein* unerfuellter Nachweis besser wird. Null heisst genau, dass
    alle aufgehen.
    """

    grad: float
    """Der schlechteste Erfuellungsgrad -- nur zum Berichten."""

    nachweis: str
    anzahl: int
    """
    Wie viele *gefuehrte* Urteile gefaellt wurden.

    Ohne die stillen: gegen einen Nachweis, den niemand fuehrt, sucht die
    Suche nicht, also zaehlt sie ihn auch nicht mit -- sonst haette sie einen
    Rueckstand aufzuholen, den niemand verlangt hat.
    """

    fehler: str = ""

    def abstand(self, erwartet: int = 1) -> float:
        """
        Wie weit diese Bewehrung vom Ziel entfernt ist -- die eine Zahl, an
        der sich die Suche ausrichtet.

        Das ist der Rueckstand **plus ein voller Punkt fuer jeden Nachweis,
        den es gar nicht gibt**. ``erwartet`` ist die Zahl der Urteile, die
        die Platte voll bewehrt faellt; fehlt eines, ist die Lage, der es
        gilt, unbewehrt -- und ein Nachweis, der sich nicht einmal aufstellen
        laesst, ist so schlecht wie einer, der bei null steht.

        Ohne diesen Zuschlag hat die Suche eine Abkuerzung: nimm allen Stahl
        weg, dann gibt es keinen Nachweis mehr, und kein Nachweis heisst
        Rueckstand null. Sie hat sie gefunden, kaum dass leere Lagen suchbar
        waren -- und zwar nicht erst beim Annehmen des Ergebnisses, sondern
        schon bei der Wahl des naechsten Schritts.
        """
        if self.fehler:
            return math.inf
        return self.rueckstand + max(0, erwartet - self.anzahl)

    def erfuellt(self, erwartet: int = 1) -> bool:
        """Ob alle erwarteten Nachweise da sind und alle aufgehen."""
        return self.abstand(erwartet) <= 0.0


def bewerte(projekt, *, art: str = "") -> Bewertung:
    """
    Rechnen und sagen, wie weit es noch ist.

    Gezaehlt wird jedes Urteil, das nicht still ist -- still heisst
    ausgeschaltet, und gegen einen Nachweis zu suchen, den niemand fuehrt,
    hiesse dem Benutzer Bewehrung aufzudraengen, die er nicht verlangt hat.
    Der Duktilitaetsnachweis faellt so von selbst heraus:
    :func:`arbeitskopie` schaltet ihn ab. Mit ``art`` zaehlen nur die
    Urteile dieser Art, etwa der Querkraft.

    Eine Bewehrung, die das Projekt abweist, ist ein Nein mit seinem Grund,
    kein Absturz: eine Platte, die nicht gebaut wird -- etwa ganz ohne
    Stahl --, oder eine Beschreibung, die nicht stimmt. Gezaehlt haette sie
    sonst so viel wie eine, deren Nachweise alle bei null stehen. Jeder
    andere Fehler ist einer des Programms und kommt an, wie er ist; bis
    2026-12-10 wurde auch er ein Nein, und die Suche riet zu einer dickeren
    Platte.
    """
    try:
        aufbau = projekt.aufbauen(schnell=True)
    except ProjektFehler as fehler:
        return Bewertung(math.inf, 0.0, "", 0, meldung_von(fehler))
    for unfertig in aufbau.unfertige.values():
        return Bewertung(math.inf, 0.0, "", 0, unfertig.meldung)
    loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele(), ohne_herleitung=True)

    zaehlt = [u for u in loesung.urteile if not u.still and (not art or u.art == art)]
    rueckstand, schlechtester, name = 0.0, math.inf, ""
    for u in zaehlt:
        grad = u.erfuellungsgrad.si
        rueckstand += max(0.0, 1.0 - grad)
        if grad < schlechtester:
            schlechtester, name = grad, u.name
    return Bewertung(rueckstand, schlechtester, name, len(zaehlt))


def vorab_pruefen(projekt, kennung: str) -> None:
    """
    Was an der Platte nicht stimmen kann, meldet sich vor der Suche -- als
    Fehler und nicht als «nicht gefunden». In der Bewertung wird, was das
    Projekt abweist, ein Nein (:func:`bewerte`); eine Platte mit h = 0
    hiess dort, keine Bewehrung reiche. Geprueft wird, was die Suche rechnet: die Platte
    mit den Materialien (``Projekt.nur``), Form und Inhalt -- gebaut wird
    nicht, eine Platte ohne Bewehrung darf ihre Suche haben.
    """
    probe = projekt.nur(kennung)
    probe.pruefen()
    probe.inhalt_pruefen()


# ===========================================================================
# Die Platte der Suche
# ===========================================================================

def arbeitskopie(projekt, kennung: str, *, kraefte: bool, leeren: bool = True):
    """
    Die Platte, gegen die gesucht wird -- ohne das, was die Suche nicht fuehren
    kann.

    **Ohne Duktilitaet, immer.** Sie ist der einzige Nachweis, der durch mehr
    Bewehrung *schlechter* wird: er begrenzt die Druckzonenhoehe, und die
    waechst mit der Stahlflaeche. Eine Suche, die von unten aufsteigt, kann ihn
    darum nicht erfuellen, sondern nur verletzen -- sie haette gegen ihn kein
    Mittel ausser aufzugeben. Also bleibt er draussen, und das Ergebnis sagt
    hinterher, ob er mit der gefundenen Bewehrung noch aufgeht.

    **Ohne die konstruktiven Regeln, immer.** Die Suche haelt sie ein, statt
    gegen sie zu suchen (:class:`Regeln`).

    **Ohne Bewehrung, sofern ``leeren``.** Das Werkzeug *ermittelt* die
    Bewehrung; es legt nicht zu dem dazu, was zufaellig dasteht. Die
    Buegelsuche laeuft danach und braucht die gefundene Laengsbewehrung --
    sie setzt ``leeren=False``, denn ohne statische Hoehe gibt es keinen
    Querkraftwiderstand.

    Ohne ``kraefte`` fallen zusaetzlich alle Lastfaelle weg -- Kombinationen,
    Knickfaelle, haeufige und quasi-staendige. Uebrig bleiben die Nachweise, die eine Platte
    unabhaengig von der Belastung erfuellen muss.

    Abgeschaltet wird hier und nicht beim Bewerten: gebaut wird nur, was
    eingeschaltet ist, und gezaehlt wird, was gebaut wurde. An dieser einen
    Regel soll die Suche nichts vorbeischmuggeln.
    """
    # **Nur diese Platte** -- kein anderes Bauteil, gleich welcher Art. Die
    # anderen kann die Suche nicht beeinflussen; ihre Nachweise wuerden den
    # Rueckstand trotzdem mittragen, und ein Bauteil, das aus ganz eigenen
    # Gruenden nicht aufgeht, liesse jede Suche im Projekt scheitern. Genau
    # daran ist die erste Fassung gestorben: an einer frischen Platte, neben
    # der eine andere stand.
    kopie = projekt.nur(kennung)
    eintrag = kopie.querschnitt(kennung)
    eintrag.duktilitaet = False
    # Die konstruktiven Regeln haelt die Suche ein, statt gegen sie zu suchen
    # (:class:`Regeln`): mit mehr Stahl wird der lichte Abstand kleiner, wie
    # bei der Duktilitaet, und gegen eine y-Lage oder Buegel, die der Benutzer
    # gelegt hat, haette sie kein Mittel.
    eintrag.konstruktion = False
    if leeren:
        # Sonst kaeme bei einer Platte mit vorhandener Zulage eine
        # Grundbewehrung von null heraus -- richtig gerechnet und trotzdem
        # nicht die Antwort auf die gestellte Frage.
        #
        # Nur die x-Lagen: die y-Bewehrung sucht niemand, sie steht da, wo der
        # Benutzer sie hingelegt hat, und die Suche muss mit ihr rechnen --
        # sie kostet die x-Lagen ihre statische Hoehe.
        for nummer, lage in enumerate(eintrag.lagen, start=1):
            if eintrag.richtung_von(nummer) is not Richtung.X:
                continue
            lage.grund.durchmesser = 0
            lage.zulage.durchmesser = 0
    if not kraefte:
        eintrag.ohne_lastfaelle()
    return kopie


def geht_auf(projekt, kennung: str) -> bool:
    """Ob die Platte, wie sie jetzt bewehrt ist, alles erfuellt, wogegen gesucht wird."""
    return bewerte(arbeitskopie(projekt, kennung, kraefte=True, leeren=False)).erfuellt()


# ===========================================================================
# Die konstruktiven Regeln der Suche
# ===========================================================================

@dataclass(frozen=True)
class Regeln:
    """
    Die konstruktiven Regeln, wie die Suche sie einhaelt -- mit den Funktionen
    des Nachweises (:mod:`opencivil.nachweis.konstruktive_regeln`), damit
    nichts herauskommt, das er rot zeigt. Die Teilung (``s_max``) und das
    Groesstkorn (``d_max``) in m.

    Die Suche zaehlt den Nachweis nicht (:func:`arbeitskopie`), sie haelt die
    Regeln als Schranken: keine Teilung ueber ``s_max``
    (:meth:`teilung_zu_gross`), kein Schritt, nach dem zwei Staebe einer
    x-Lage zu nah beieinander liegen (:meth:`zu_eng`), und keine Buegel unter
    dem kleinsten Gehalt (:mod:`~opencivil.bewehrungssuche.buegel`). Die
    y-Lagen prueft sie nicht: was sie dort setzt, folgt der x-Lage oder ist
    der Mindestdurchmesser in der gesuchten Teilung, und was der Benutzer
    dort gelegt hat, koennte sie nicht aendern.
    """

    s_max: float
    d_max: float

    @classmethod
    def der_platte(cls, eintrag) -> Optional["Regeln"]:
        """Die Regeln einer Platte -- keine, wo sie ausgeschaltet sind."""
        if not eintrag.konstruktion:
            return None
        # Die Felder der Platte sind in mm, wie ueberall in der Suche.
        return cls(s_max=groesste_teilung(Groesse(eintrag.h, MM).si),
                   d_max=Groesse(eintrag.d_max, MM).si)

    def teilung_zu_gross(self, teilung: float) -> str:
        """Warum die Suche eine Teilung in mm nicht versucht -- leer, wenn sie darf."""
        if Groesse(teilung, MM).si <= self.s_max:
            return ""
        return (T("über s_max = {s_max} mm ({stelle}).",
                  s_max=Groesse.aus_si(self.s_max, MM).formatiert(1),
                  stelle=normstelle(REFERENZ_TEILUNG)))

    def zu_eng(self, eintrag) -> bool:
        """Ob in einer x-Lage zwei Staebe naeher liegen als der kleinste lichte Abstand."""
        for nummer, lage in enumerate(eintrag.lagen, start=1):
            if eintrag.richtung_von(nummer) is not Richtung.X:
                continue
            reihen = [Stabreihe(Groesse(p.durchmesser, MM).si,
                                Groesse(p.abstand if p.ueber_abstand
                                        else eintrag.b / p.anzahl, MM).si)
                      for p in (lage.grund, lage.zulage) if p.vorhanden]
            if not reihen:
                continue
            _, licht = lagenabstaende(reihen)
            if licht < kleinster_lichter_abstand(self.d_max, [r.durchmesser for r in reihen]):
                return True
        return False
