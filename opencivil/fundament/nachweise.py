"""
opencivil/fundament/nachweise.py -- die Nachweise eines Fundaments aus Stahlbeton.

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Teil -- je Kombination,
je Richtung oder beides --, alle aus dem Befund der Prozedur
(:class:`~.bauteil.Fundamentbefund`). :func:`nachweise` gibt die, die für ein
Fundament gelten.

Am Baugrund (Ausmitte an der Sohle, :mod:`opencivil.geotechnik.ausmitte`):

- Kippen, je Kombination der Tragsicherheit, mit γ_G,inf nach Typ 1;
- Kern, je Kombination des Gebrauchs: die Fuge klafft nicht;
- Steifigkeit, je Richtung: nur ein steifes Fundament drückt eben.

Im Beton (SIA 262:2025), je Kombination der Tragsicherheit:

- Biegung je Richtung (:mod:`.schnitte`), dazu die obere Bewehrung, wo die
  Fuge klafft: sie trägt das Gewicht über dem abgehobenen Teil, mit
  γ_G,sup und gleichmässig verteilt (nach Vorgabe, nicht nachgeschlagen);
- Querkraft ohne Bügel je Richtung;
- Durchstanzen am Einzelfundament, ohne Durchstanzbewehrung, in einer
  Bodenplatte dazu der Schnitt in der Platte; am Streifen in einer
  Bodenplatte die Querkraft der Platte;
- örtliche Pressung unter der Stütze oder Wand.

Und je Richtung oder Lage, ohne Last: Druckzonenhöhe, sprödes Versagen,
Mindestbewehrung gegen Risse, Stababstand, Querbewehrung, Überdeckung und
Verankerung am Rand.

Die Nachweise stehen je Gebiet in :mod:`.baugrund`, :mod:`.biegung`,
:mod:`.querkraft`, :mod:`.durchstanzen` und :mod:`.konstruktiv`, was sie
teilen in :mod:`.gemeinsam`.

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

from typing import List, Sequence, Tuple

from opencivil.core.sprache import T
from opencivil.fundament.baugrund import Kern, Kippen, Steifigkeit
from opencivil.fundament.bauteil import Betonfundament, Kombinationsart
from opencivil.fundament.biegung import Biegung, Druckzonenhoehe, ObereBewehrung
from opencivil.fundament.durchstanzen import Durchstanzen, DurchstanzenPlatte
from opencivil.fundament.gemeinsam import (
    Fundamentnachweis, Teil, je_kombination, je_kombination_und_richtung, je_lage, je_richtung,
    richtungsname,
)
from opencivil.fundament.geometrie import Form
from opencivil.fundament.konstruktiv import (
    Mindestbewehrung, OertlichePressung, Querbewehrung, SproedesVersagen, Stababstand,
    Ueberdeckung, Verankerung,
)
from opencivil.fundament.querkraft import Querkraft, QuerkraftPlatte
from opencivil.querschnitt.platte import Richtung


#: Die Nachweise in der Folge ihrer Herleitung -- :func:`nachweise` gibt die,
#: die für ein Fundament gelten, in dieser Folge.
KLASSEN = (Kippen, Kern, Steifigkeit, Biegung, ObereBewehrung, Querkraft, Durchstanzen,
           DurchstanzenPlatte, QuerkraftPlatte, OertlichePressung, Druckzonenhoehe,
           SproedesVersagen, Mindestbewehrung, Stababstand, Querbewehrung, Ueberdeckung,
           Verankerung)


def klassen(streifen: bool) -> Tuple[type, ...]:
    """
    Die Nachweise, die ein Einzelfundament oder ein Streifen führen kann, in
    der Folge von :data:`KLASSEN`: das Durchstanzen nur das Einzelfundament,
    die Querkraft der Bodenplatte nur der Streifen -- :func:`nachweise` gibt
    nie einen anderen.
    """
    nur_das_andere = (Durchstanzen, DurchstanzenPlatte) if streifen else (QuerkraftPlatte,)
    return tuple(k for k in KLASSEN if k not in nur_das_andere)


def nachweise(f: Betonfundament) -> List[Fundamentnachweis]:
    """Die Nachweise eines Fundaments -- ohne die, für die es keinen Teil gibt."""
    ts = je_kombination(f, Kombinationsart.TRAGSICHERHEIT)
    gebrauch = je_kombination(f, Kombinationsart.GEBRAUCH)
    beide = je_kombination_und_richtung(f)
    richtungen = je_richtung(f)
    liste: List[Fundamentnachweis] = []

    def dazu(klasse, teile: Sequence[Teil]) -> None:
        if teile:
            liste.append(klasse(f, teile))

    dazu(Kippen, ts)
    dazu(Kern, gebrauch)
    dazu(Steifigkeit, richtungen)
    dazu(Biegung, beide)
    dazu(ObereBewehrung, beide)
    dazu(Querkraft, beide)
    if not f.streifen:
        dazu(Durchstanzen, ts)
    if f.form is Form.VERTIEFUNG:
        dazu(QuerkraftPlatte if f.streifen else DurchstanzenPlatte, ts)
    dazu(OertlichePressung, ts)
    dazu(Druckzonenhoehe, richtungen)
    dazu(SproedesVersagen, richtungen)
    dazu(Mindestbewehrung, je_lage(f))
    dazu(Stababstand, je_lage(f))
    dazu(Querbewehrung, [Teil(richtungsname(f, Richtung.Y), "y", richtung=Richtung.Y)]
         if f.streifen else richtungen)
    dazu(Ueberdeckung, [Teil(T("unten"), "unten")])
    dazu(Verankerung, richtungen)
    return liste
