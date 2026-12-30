---
erzeugt: 481ef2e889c3
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/umhuellende.py
> der kleinste und der grösste Wert über mehrere Kombinationen.
> Paket [[opencivil.stabwerk]] · [Quelltext](../../opencivil/stabwerk/umhuellende.py)

## VERANTWORTUNG

Welche Kombinationen eines Balkensystems eine Umhüllende zusammenfasst
([[opencivil.stabwerk.umhuellende#Umfang|Umfang]], [[opencivil.stabwerk.umhuellende#kombinationen_im|kombinationen_im]]), und was sie davon zeigt, in SI:

* je Stab die kleinste und die grösste Linie einer Grösse, an jeder Stelle
  mit der Kombination, aus der der Wert kommt ([[opencivil.stabwerk.umhuellende#linien|linien]]);
* je Stab und über alle ihre Extremwerte ([[opencivil.stabwerk.umhuellende#extremwerte_je_stab|extremwerte_je_stab]],
  [[opencivil.stabwerk.umhuellende#grenzen|grenzen]]) – genau, aus den Extremwerten jeder Kombination, nicht
  aus den Stellen der Linie;
* je Lagerkraft und je Feld den massgebenden Wert ([[opencivil.stabwerk.umhuellende#lager|lager]],
  [[opencivil.stabwerk.umhuellende#strengste_felder|strengste_felder]]).

Gerechnet wird nichts neu: jede Kombination ist schon gelöst, ihre Verläufe
hält der Befund ([[opencivil.stabwerk.rechnung#Systembefund|Systembefund]]). Gibt es
denselben Wert mehrmals, gilt die erste Kombination in der Folge des
Systems, die von Hand zuerst ([[opencivil.stabwerk.verlauf#vorderste_extreme|vorderste_extreme]]).

Was zusammen wirken muss, darf man ihr nicht entnehmen: M und N an derselben
Stelle können aus zwei Kombinationen kommen.

## Inhalt

### Umfang

```python
class Umfang(Wahl)
```

Welche Kombinationen eine Umhüllende zusammenfasst. Der Text steht als
Fall in einem Diagramm, wo sonst die Kennung eines Lastfalls oder einer
Kombination steht.

- `TRAGSICHERHEIT = ('umhuellende:tragsicherheit', T('Umhüllende GZT'), T('Der grösste un…`
- `GEBRAUCH = ('umhuellende:gebrauch', T('Umhüllende GZG'), T('Der grösste und der …`
- `SELTEN = ('umhuellende:selten', T('Umhüllende GZG selten'), T('Der grösste und…`
- `HAEUFIG = ('umhuellende:haeufig', T('Umhüllende GZG häufig'), T('Der grösste un…`
- `QUASISTAENDIG = ('umhuellende:quasi_staendig', T('Umhüllende GZG quasi-ständig'), T('…`
- `EIGEN = ('umhuellende:eigen', T('Umhüllende, eigene Wahl'), T('Der grösste un…`

#### Umfang.arten

```python
@property
def arten(self) -> Tuple[Grenzzustand, ...]
```

Wofür ihre Kombinationen gelten – bei der eigenen Wahl keine: sie nennt sie selbst.

### kombinationen_im

```python
def kombinationen_im(umfang: Umfang, kombinationen: Sequence['Kombination'], gewaehlt: Sequence[str]=()) -> List[str]
```

Die Namen der Kombinationen einer Umhüllenden, in der Folge des Systems
– bei der eigenen Wahl die Namen `gewaehlt`, die es gibt.

### Huellwert

```python
@dataclass(frozen=True)
class Huellwert
```

Ein Wert einer Umhüllenden: wo auf welchem Stab, wie gross, und aus welchem Fall.

- `stab: str`
- `x: float`
- `wert: float`
- `fall: str`

### Huellextrem

```python
@dataclass(frozen=True)
class Huellextrem
```

Der kleinste und der grösste Wert einer Grösse.

- `kleinst: Huellwert`
- `groesst: Huellwert`

### Huellstelle

```python
@dataclass(frozen=True)
class Huellstelle
```

Die beiden Linien an einer Stelle: `(Wert, Fall)`.

- `x: float`
- `kleinst: Tuple[float, str]`
- `groesst: Tuple[float, str]`

### extremwerte_je_stab

```python
def extremwerte_je_stab(befund: 'Systembefund', faelle: Sequence[str], groesse: str) -> Dict[str, Huellextrem]
```

Je Stab der kleinste und der grösste Wert der Grösse über die Fälle.

### grenzen

```python
def grenzen(je_stab: Mapping[str, Huellextrem]) -> Huellextrem
```

Der kleinste und der grösste Wert über alle Stäbe – bei gleichen der des ersten Stabs.

### linien

```python
def linien(befund: 'Systembefund', faelle: Sequence[str], groesse: str, je_stab: int) -> Dict[str, List[Huellstelle]]
```

Je Stab die beiden Linien, zum Zeichnen: an beiden Seiten jeder Grenze,
die ein Fall hat, dazwischen rund `je_stab` Stücke, und an den
Extremwerten.

### _grenzen

```python
def _grenzen(stuecke: Sequence[Any]) -> List[float]
```

Alle Grenzen der Stücke, der Reihe nach, jede einmal.

### Huelllager

```python
@dataclass(frozen=True)
class Huelllager
```

Ein Lager über mehrere Fälle: je Wert seiner Lagerkraft `(Wert, Fall)`, kleinst und grösst.

- `lager: 'Lagerkraft'`
- `kleinst: Tuple[Tuple[float, str], ...]`
- `groesst: Tuple[Tuple[float, str], ...]`

### lager

```python
def lager(befund: 'Systembefund', faelle: Sequence[str]) -> List[Huelllager]
```

Je Zeile der Lagerkräfte ([[opencivil.stabwerk.rechnung#Systembefund.lagerkraefte|lagerkraefte]])
ihre Extremwerte. Eine Zeile, die ein Fall nicht hat, zählt in ihm null:
dort nimmt das Lager nichts auf.

### strengste_felder

```python
def strengste_felder(befund: 'Systembefund', faelle: Sequence[str], groessen: Sequence[str]) -> List[Tuple[Feldwert, str]]
```

Je Feld und Durchbiegung der grösste Wert über die Fälle und sein Fall, das strengste L/w zuerst.

### massgebende

```python
def massgebende(befund: 'Systembefund', kombinationen: Sequence['Kombination'], schnittgroessen: Sequence[str], durchbiegungen: Sequence[str]) -> List[str]
```

Die Kombinationen, die im ganzen System etwas bestimmen, in seiner
Folge: in der Tragsicherheit den kleinsten oder den grössten Wert einer
Schnittgrösse, im Gebrauch je Art das strengste L/w.


## Konstanten

- `GEBRAUCH = (Grenzzustand.SELTEN, Grenzzustand.HAEUFIG, Grenzzustand.QUASISTAENDI…`
- `_DIESELBE = 1e-09` – Näher beisammen sind zwei Grenzen von Stücken dieselbe – in m.
- `_ARTEN = {Umfang.TRAGSICHERHEIT: (Grenzzustand.TRAGSICHERHEIT,), Umfang.GEBRAU…`
- `JE_ART = {arten[0]: umfang for umfang, arten in _ARTEN.items() if len(arten) =…` – Je Grenzzustand die Umhüllende seiner Kombinationen – so stehen sie in Bericht und Zusammenfassung.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.stabwerk.felder]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.staebe]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.dienst]]
- [[opencivil.web.falldaten]]
