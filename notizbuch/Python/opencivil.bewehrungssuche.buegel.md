---
erzeugt: 25656158d6d8
art: modul
tags: [modul]
---
> [!abstract] opencivil/bewehrungssuche/buegel.py
> die Querkraftbewehrung suchen.
> Paket [[opencivil.bewehrungssuche]] · [Quelltext](../../opencivil/bewehrungssuche/buegel.py)

## VERANTWORTUNG

Die duennsten Buegel, mit denen der Querkraftnachweis aufgeht – nach der
Laengsbewehrung, denn ohne statische Hoehe gibt es keinen
Querkraftwiderstand. Gelten an der Platte die konstruktiven Regeln, sind es
nie weniger als der kleinste Gehalt nach Gl. (116)
([[opencivil.nachweis.konstruktive_regeln#kleinster_buegelgehalt|kleinster_buegelgehalt]]).

Gemessen wird nur am Querkraftnachweis. Buegel ziehen auch an der
Laengsbewehrung ([[opencivil.nachweis.querkraft_buegel|querkraft_buegel]]), und reicht
die nicht mehr, hilft kein anderer Buegel, sondern mehr Laengsbewehrung: wer
beides sucht, sucht sie danach noch einmal, mit diesen Buegeln
(`bewehrung_suchen` in [[opencivil.web.dienst]]).

## Inhalt

### Buegelloesung

```python
@dataclass
class Buegelloesung
```

Was die Suche nach den Buegeln gefunden hat.

- `gefunden: bool = False`
- `durchmesser: float = 0.0`
- `teilung: float = 0.0` – Teilung in beiden Richtungen – ein Buegelraster ist quadratisch.
- `stahlvolumen: float = 0.0` – Buegelquerschnitt je Flaecheneinheit, in mm²/m² – das Mass, nach dem verglichen wird. Bei Buegeln zaehlt nicht die Flaeche je Streifen, sondern wie dicht sie stehen.
- `begruendung: str = ''`

### buegel_suchen

```python
def buegel_suchen(projekt, kennung: str, *, teilungen: Sequence[float]=TEILUNGEN, durchmesser: Sequence[float]=BUEGELDURCHMESSER) -> Buegelloesung
```

Die duennsten Buegel, mit denen der Querkraftnachweis aufgeht.

Gesucht wird ueber Durchmesser und Rasterweite; das Raster ist quadratisch
(`s_x = s_y`), weil eine Platte in beiden Richtungen gleich durchstanzt
wird. Verglichen wird ueber den Buegelquerschnitt je Flaecheneinheit –
ein dicker Stab weit auseinander kann weniger Stahl sein als ein duenner
eng, und teurer ist er trotzdem seltener.

Geht es ohne Buegel, kommt das heraus: Durchmesser null. Sonst versucht
sie keinen Buegel unter dem kleinsten Gehalt ([[opencivil.bewehrungssuche.buegel#_kleinster_gehalt|_kleinster_gehalt]])
und sagt, welche sie darum ausliess, wenn keiner aufgeht. Was an der
Platte nicht stimmen kann, meldet sich vorab ([[opencivil.bewehrungssuche.bewertung#vorab_pruefen|vorab_pruefen]]).

### _traegt

```python
def _traegt(arbeit) -> bool
```

Ob der Querkraftnachweis aufgeht – auch, wenn keine Kombination einen verlangt.

### _gehalt

```python
def _gehalt(durchmesser: float, teilung: float) -> float
```

Der Gehalt eines quadratischen Rasters ⌀ @ Teilung, beide in mm – wie der Nachweis.

### _kleinster_gehalt

```python
def _kleinster_gehalt(arbeit, kennung: str) -> Optional[float]
```

Der kleinste Buegelgehalt der Platte, Gl. (116), mit den Kennwerten, wie
das Projekt sie rechnet – `None`, wo ihr Beton oder Stahl nicht
rechnet: dann rechnet auch der Nachweis nicht, und die Suche scheitert
ohnehin an der Bewertung.

### buegel_uebernehmen

```python
def buegel_uebernehmen(projekt, kennung: str, loesung: Buegelloesung) -> None
```

Die gefundenen Buegel in die Platte schreiben.


## Braucht

- [[opencivil.bewehrungssuche.bewertung]]
- [[opencivil.bewehrungssuche.laengs]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.material.betonstahl]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.querschnitt.geometrie]]

## Gebraucht von

- [[opencivil.bewehrungssuche]]
