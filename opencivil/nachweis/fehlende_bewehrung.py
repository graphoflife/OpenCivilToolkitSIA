"""
opencivil/nachweis/fehlende_bewehrung.py -- Nachweise, die mangels Bewehrung entfallen.

VERANTWORTUNG:
Sagt, dass in dieser Tragrichtung nichts zu rechnen ist -- und sagt es
sichtbar. Gerechnet wird hier nichts.

WARUM ES DEN BAUSTEIN GIBT:
Liegt in einer Richtung keine Bewehrung, laesst sich weder die Resistenzlinie
der Handrechnung aufstellen noch eine statische Hoehe bestimmen. Frueher entfiel
der Nachweis darum stillschweigend: wer eine Einwirkung in y-Richtung angegeben
hatte, fand sie in der Zusammenfassung nirgends wieder. Ein leerer Platz liest
sich aber wie *geprueft und in Ordnung*.

Ohne Stahl ist der Momentenwiderstand der Handrechnung **null** -- nicht etwa
das, was der Beton allein noch aufnaehme. Der Erfuellungsgrad ist damit
ebenfalls null und der Nachweis nicht erfuellt. Genau das steht jetzt da.

NICHT ZU VERWECHSELN MIT:
Der Fall, dass nur *eine Seite* unbewehrt ist -- untere Lage vorhanden, obere
nicht --, wird von den Nachweisen selbst behandelt. Hier geht es um eine
Richtung, in der ueberhaupt kein Posten liegt.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Sequence

from opencivil.core.berechnung import Ausfuehrung, Eingaben
from opencivil.core.nachweis import KeinVergleich, Nachweis, NachweisUrteil, Stand, grad_def
from opencivil.core.einheiten import Einheit, Groesse
from opencivil.core.latex import als_text
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T
from opencivil.core.wert import WertDef
from opencivil.core.wert import kennung_aus
from opencivil.querschnitt.platte import Plattenquerschnitt, Richtung


@dataclass(frozen=True)
class Ausgefallen:
    """Ein einzelner Nachweis, der nicht gefuehrt werden kann."""

    art: str
    """Kurzzeichen der Nachweisart -- ``M-N`` oder ``V``."""

    langname: str
    """Die Nachweisart ausgeschrieben, mit Richtung."""

    fall: str
    """Name der Einwirkungskombination."""

    symbol: str
    """Symbol des Widerstands, z.B. ``M_{Rd,y}``."""

    einwirkung_symbol: str
    einwirkung: Groesse
    einheit: Einheit

    @property
    def kennung(self) -> str:
        return kennung_aus(f"{self.art}_{self.fall}")


class FehlendeBewehrung(Nachweis):
    """
    Die Nachweise einer unbewehrten Tragrichtung -- alle nicht erfuellt.

    Ein Baustein je Platte und Richtung, ein Urteil je ausgefallenem Nachweis.
    Er hat keine Eingaenge: es gibt nichts zu beschaffen, wenn nichts da ist.
    """

    def __init__(
        self,
        querschnitt: Plattenquerschnitt,
        richtung: Richtung,
        faelle: Sequence[Ausgefallen],
    ) -> None:
        if not faelle:
            raise ValueError(
                T("Ohne ausgefallene Nachweise gibt es nichts zu melden."))
        self.querschnitt = querschnitt
        self.richtung = richtung
        self.faelle = list(faelle)

        r = richtung.value
        basis = f"{querschnitt.id}.nachweis.fehlt.{r}"
        self.d_ausnutzung: Dict[str, WertDef] = {
            f.kennung: grad_def(
                f"{basis}.{f.kennung}.erfuellungsgrad",
                rf"\alpha_{{eff,{f.art},{r},{als_text(f.fall)}}}",
                (T("Erfüllungsgrad {f.art} {richtung.beschriftung} – {f.fall} (keine Bewehrung)",
                   f=f, richtung=richtung)),
            )
            for f in self.faelle
        }

        super().__init__(
            basis,
            ausgaben=list(self.d_ausnutzung.values()),
            bezuege=[],
            titel=T("Ohne Bewehrung {richtung.beschriftung} – {querschnitt.name}",
                    richtung=richtung, querschnitt=querschnitt),
            abschnitt=querschnitt.abschnitt,
        )

    @property
    def grund(self) -> str:
        return (T("Keine Bewehrung in {self.richtung.beschriftung} → Widerstand 0, nicht erfüllt.",
                  self=self))

    def pruefe(self, e: Eingaben, p: Protokoll):
        p.titel(T("Ohne Bewehrung – {self.richtung.beschriftung}", self=self))
        p.text(self.grund)

        urteile: List[NachweisUrteil] = []
        for fall in self.faelle:
            # Nicht fuehrbar, und doch mit Zahlen: die Einwirkung wurde ja
            # angegeben, und ohne sie bliebe unklar, wogegen der Widerstand
            # null nicht ausreicht. Auch eine Einwirkung von null geht nicht
            # auf -- es fehlt die Bewehrung, nicht die Last.
            ausgang = KeinVergleich(
                Stand.OFFEN,
                einwirkung=WertDef(
                    id=f"{self.id}.{fall.kennung}.Ed",
                    symbol=fall.einwirkung_symbol,
                    einheit=fall.einheit, beschreibung=T("Einwirkung"), stellen=1,
                ).belegen(fall.einwirkung),
                widerstand=WertDef(
                    id=f"{self.id}.{fall.kennung}.Rd",
                    symbol=fall.symbol,
                    einheit=fall.einheit, beschreibung=T("Widerstand"), stellen=1,
                ).belegen(Groesse(0.0, fall.einheit)))
            urteile.append(self.urteil(self.d_ausnutzung[fall.kennung], fall.fall, ausgang,
                                       self.grund, art=fall.art, langname=fall.langname))
        return Ausfuehrung({}, urteile)
