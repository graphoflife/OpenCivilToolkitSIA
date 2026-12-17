"""
opencivil/boeschung/erdbeben.py -- eine Böschung im Erdbeben: die Ersatzkraft nach SIA 267.

VERANTWORTUNG:
Ob eine Böschung auch im Erdbeben nachgewiesen wird (:class:`Erdbeben`),
was man dafür wählt (:class:`Erdbebenwahl`): den Standort wie bei einem
Gebäude (:mod:`opencivil.erdbeben.standort`)
und den Verhaltensbeiwert q_a (:class:`Verhaltensbeiwert`); dazu die Zahlen
der Kachel «Erdbeben» (:data:`VORGABEN`), q_h und ψ_2. Daraus die
Ersatzkraft (:class:`Ersatzkraft`), ihr Beiwert k_h und seine Herleitung
(:func:`schreiben`), dazu, was das Werkzeug im Erdbeben nicht rechnet, als
Hinweis an der Wand (:func:`hinweise`). In welchem Lastfall sie zählt, sagt
:mod:`~opencivil.boeschung.rechner`; wie sie am Gleitkörper zählt,
:mod:`~opencivil.boeschung.verfahren`.

DIE ERSATZKRAFT:
A_h,d = γ_f · a_gd / (g · q_a · q_h) · S · G_k (SIA 267:2013, 7.5.2.1,
Gl. (23)), also k_h · G_k: waagrecht, in der Richtung, in die der
Gleitkörper rutscht. γ_f, a_gd und S nach SIA 261:2020 wie bei einem
Gebäude, q_a nach Tabelle 2, q_h nach Tabelle 3 (7.5.2.2), g = 10 m/s² wie
beim Eigengewicht. Den lotrechten Anteil, Gl. (24), darf man in
Stabilitätsberechnungen in der Regel weglassen (7.5.2.1); das Werkzeug
lässt ihn weg.

WORAUF SIE WIRKT -- nach Vorgabe, nicht nachgeschlagen:
G_k ist hier, was mit dem Gleitkörper schwingt: der Boden jeder Lamelle,
unter dem Grundwasser gesättigt -- sein Porenwasser schwingt mit, wie in
Böden mit k < 5·10⁻⁴ m/s (7.5.2.8) --, angreifend in seinem Schwerpunkt,
und die Lasten auf ihr, am Gelände: die ständigen ganz, die veränderlichen
ψ_2-fach wie in der Bemessungssituation Erdbeben (SIA 260:2013, 4.4.3.5,
Gl. (17); Anhang A, Tabelle 2). Das Wasser über dem Gelände schwingt nicht
mit; seinen dynamischen Druck rechnet das Werkzeug nicht.

DER WIDERSTAND:
Wie ohne Erdbeben nach 5.3.5 (7.5.3.1): dieselben Partialfaktoren nach
Tabelle 1, dasselbe γ_R. Den Erdwiderstand vor einer Wand rechnet das
Werkzeug wie ohne Erdbeben, obwohl das Erdbeben ihn mindert (7.5.3.4) --
nach Vorgabe, nicht nachgeschlagen. Für wassergesättigte feinkörnige Böden
verlangt 7.5.3.2 die undrainierte Scherfestigkeit; das wählt man an der
Schicht.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from opencivil.boeschung.modell import Boeschung, Boeschungsart, Wandwiderstand
from opencivil.core.einheiten import EINHEITSLOS, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.erdbeben.ersatzkraft import NACH_VORGABE
from opencivil.erdbeben.standort import Standort
from opencivil.material.basis import ERDBESCHLEUNIGUNG
from opencivil.stabwerk.system import Meldung

#: Die Ersatzkraft des Erdbebens aus dem Baugrund.
REFERENZ_GL_23 = "SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2"

#: Woher q_a und q_h kommen.
REFERENZ_Q_A = "SIA 267:2013, 7.5.2.2, Tabelle 2"
REFERENZ_Q_H = "SIA 267:2013, 7.5.2.2, Tabelle 3"

#: Wie die veränderlichen Lasten im Erdbeben zählen.
REFERENZ_PSI_2 = "SIA 260:2013, 4.4.3.5, Gl. (17); Anhang A, Tabelle 2"


class Erdbeben(Wahl):
    """Ob die Böschung auch im Erdbeben nachgewiesen wird."""

    OHNE = "ohne"
    MIT = "mit"

    @property
    def beschriftung(self) -> str:
        return {Erdbeben.OHNE: T("ohne"), Erdbeben.MIT: T("mit")}[self]

    @property
    def erklaerung(self) -> str:
        return {Erdbeben.OHNE: T("Nur das Gewicht, die Lasten und das Wasser"),
                Erdbeben.MIT: T("Dazu die Bemessungssituation Erdbeben: jede Lamelle trägt waagrecht "
                                "die Ersatzkraft nach SIA 267, Gl. (23), die veränderlichen Lasten "
                                "zählen ψ_2-fach – das kleinere F zählt")}[self]


class Verhaltensbeiwert(Wahl):
    """Der Verhaltensbeiwert q_a nach Tabelle 2: je nachdem, wie weit sich Böschung oder Wand verschieben dürfen."""

    Q_10 = "1.0"
    Q_15 = "1.5"
    Q_20 = "2.0"

    @property
    def q_a(self) -> float:
        return float(self.value)

    @property
    def beschriftung(self) -> str:
        return self.value

    @property
    def erklaerung(self) -> str:
        return {
            Verhaltensbeiwert.Q_10: T("Eine verankerte Wand, die sich weniger als 200 · a_gd/g · "
                                      "S mm verschieben darf, oder eine Wand, die auf Biegung "
                                      "trägt, abgestützt oder ein Widerlager ist"),
            Verhaltensbeiwert.Q_15: T("Eine Böschung oder freie Schwergewichtsmauer mit der "
                                      "kleineren Verschiebung der Tabelle 2, 200 · a_gd/g · S mm,"
                                      " oder eine verankerte Wand, die sich 200 bis 300 · a_gd/g "
                                      "· S mm verschieben darf"),
            Verhaltensbeiwert.Q_20: T("Eine Böschung oder freie Schwergewichtsmauer mit der "
                                      "grösseren Verschiebung der Tabelle 2, 300 · a_gd/g · S mm,"
                                      " oder eine verankerte Wand, die sich mindestens so weit "
                                      "verschieben darf"),
        }[self]


#: Was im Erdbeben für jede Böschung gilt, gezeichnet oder unendlich lang, in eigenen Worten.
WIDERSTAND = (
    T("Den lotrechten Anteil lässt das Werkzeug weg, wie es SIA 267:2013, 7.5.2.1 in der Regel "
      "erlaubt. Der Widerstand zählt wie ohne Erdbeben, mit denselben Partialfaktoren und "
      "demselben γ_R (7.5.3.1)."))

#: Worauf die Ersatzkraft in der gezeichneten Böschung wirkt und was im Erdbeben sonst gilt -- siehe Dateikopf.
ANNAHME = verbunden((
    T("Im Erdbeben trägt jede Lamelle waagrecht die Ersatzkraft A = k_h · G_k, in der Richtung, in "
      "die der Gleitkörper rutscht: ihr Boden, unter dem Grundwasser gesättigt, und die Lasten auf "
      "ihr, die veränderlichen ψ_2-fach; das Wasser über dem Gelände schwingt nicht mit (nach "
      "Vorgabe, nicht nachgeschlagen)."), WIDERSTAND), " ")


#: Die Zahlen des Erdbebens, in der Maske in der Kachel «Erdbeben» -- nur mit Erdbeben, ψ_2 nur in
#: der gezeichneten Böschung: die unendlich lange hat keine Lasten.
VORGABEN = (Gruppe(T("Erdbeben"), lambda erdbeben, art: (
    Feld("q_h", "q_h", EINHEITSLOS, T("Beiwert für die Ausdehnung des Bruchkörpers"), 1,
         REFERENZ_Q_H,
         beschriftung=T("Ausdehnung"), schritt=0.1,
         hinweis=T("in üblichen Gleitkreisberechnungen 1.5; 2.0 bis 2.5 für grosse Bruchkörper, "
                   "über 10 m mächtig oder über 30 m ausgedehnt; 1.0 für kleine wie ein "
                   "Erddruckkeil")),
    *((Feld("psi_2", r"\psi_2", EINHEITSLOS, T("Beiwert der veränderlichen Lasten, quasi-ständig"),
            1,
            REFERENZ_PSI_2, beschriftung=T("Veränderliche Lasten"), schritt=0.1,
            hinweis=T("so zählen die veränderlichen Lasten im Erdbeben: Fahrzeuge unter 3.5 t "
                      "0.6, von 3.5 bis 16 t 0.3; Lager 0.8; Wohnen und Büro 0.3")),
       ) if art is Boeschungsart.BELIEBIG else ()),
) if erdbeben is Erdbeben.MIT else (), nach=("erdbeben", "art")),)


@dataclass(frozen=True)
class Erdbebenwahl:
    """Was für das Erdbeben einer Böschung gewählt ist -- die Zahlen q_h und ψ_2 stehen in :data:`VORGABEN`."""

    standort: Standort
    q_a: Verhaltensbeiwert


@dataclass(frozen=True)
class Ersatzkraft:
    """Die Ersatzkraft des Erdbebens an einer Böschung: was gewählt ist, q_h und ψ_2 -- siehe Dateikopf."""

    wahl: Erdbebenwahl
    q_h: float
    psi_2: float
    """Womit die veränderlichen Lasten im Erdbeben zählen."""

    @property
    def k_h(self) -> float:
        """k_h = γ_f · a_gd · S / (g · q_a · q_h): A = k_h · G_k, Gl. (23)."""
        w = self.wahl
        return w.standort.beschleunigung / (ERDBESCHLEUNIGUNG.si * w.q_a.q_a * self.q_h)


def hinweise(b: Boeschung) -> List[Meldung]:
    """
    Was das Werkzeug im Erdbeben nicht rechnet, grau an der Wand: dass das
    Erdbeben den Erdwiderstand vor ihr mindert (7.5.3.4) -- nur, wo es
    ihren Widerstand rechnet.
    """
    return [Meldung(T("Im Erdbeben rechnet das Werkzeug den Erdwiderstand vor der Wand {w.name} "
                      "wie ohne, obwohl er dann kleiner ist (SIA 267:2013, 7.5.3.4). Wo das "
                      "zählt, ihren Widerstand von Hand eingeben.", w=w), (w.name,), fehler=False)
            for w in b.waende if w.widerstand is Wandwiderstand.GERECHNET]


def schreiben(p: Protokoll, zw: Zwischenwerte, e: Ersatzkraft, annahme: str) -> None:
    """
    Was im Erdbeben gilt -- ``annahme``, :data:`ANNAHME` oder die des
    Hangs --, woher k_h kommt: Standort, Bauwerk, q_a und q_h, dann
    Gl. (23) mit den Zahlen.
    """
    p.annahme(annahme)
    w = e.wahl
    werte = w.standort.schreiben(p, zw)
    werte["g"] = zw.wert("g", "g", ERDBESCHLEUNIGUNG, 0, T("Erdbeschleunigung"))
    p.wert(werte["g"], titel=T("Erdbeschleunigung, wie beim Eigengewicht"), referenz=NACH_VORGABE)
    werte["q_a"] = zw.wert("q_a", "q_a", Groesse(w.q_a.q_a, EINHEITSLOS), 1, T("Verhaltensbeiwert"))
    p.wert(werte["q_a"], titel=T("Verhaltensbeiwert, wie gewählt"), referenz=REFERENZ_Q_A)
    werte["q_h"] = zw.wert("q_h", "q_h", Groesse(e.q_h, EINHEITSLOS), 1,
                           T("Beiwert für die Ausdehnung des Bruchkörpers"))
    k_h = zw.wert("k_h", "k_h", Groesse(e.k_h, EINHEITSLOS), 3, T("Beiwert der Ersatzkraft des "
                                                                  "Erdbebens"))
    p.formel(k_h, r"\frac{@gamma_f \cdot @a_gd \cdot @S}{@g \cdot @q_a \cdot @q_h}", werte,
             titel=T("Beiwert der waagrechten Ersatzkraft A = k_h · G_k"), referenz=REFERENZ_GL_23,
             name="Erdbebenbeiwert einer Böschung")
