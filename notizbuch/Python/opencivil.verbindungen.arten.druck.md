---
erzeugt: 1282b4609f00
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/druck.py
> was Verbindungen teilen, in denen Holz auf Holz drückt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/druck.py)

## VERANTWORTUNG

Eine Stütze auf einer Schwelle ([[opencivil.verbindungen.arten.schwelle|.schwelle]]), ein Träger auf seinem
Auflager ([[opencivil.verbindungen.arten.holzauflager|.holzauflager]]), eine Strebe in ihrem Versatz ([[opencivil.verbindungen.arten.versatz|.versatz]])
und ein Holz auf Beton ([[opencivil.verbindungen.arten.holz_beton|.holz_beton]]) übertragen eine Kraft über eine Fuge,
ohne Stifte: [[opencivil.verbindungen.arten.druck#Fugenform|Fugenform]] und [[opencivil.verbindungen.arten.druck#Fugenverbindung|Fugenverbindung]]. Die ersten beiden
drücken quer zur Faser; wie das gerechnet wird, steht in [[opencivil.verbindungen.arten.druck#Druckform|Druckform]] und
[[opencivil.verbindungen.arten.druck#Druckverbindung|Druckverbindung]].


## DIE KONTAKTFLÄCHE

Nur wo beide Hölzer liegen, drückt es: quer zur Faser zählt die kleinere der
beiden Breiten.


## EINHEITEN

SI-Basis.

## Inhalt

### feld_mm

```python
def feld_mm(kurz: str, zeichen: str, beschreibung: str, beschriftung: str, schritt: float=20, hinweis: str='') -> Feld
```

Ein Mass in ganzen mm.

### Fugenform

```python
class Fugenform
```

Was die Formen aller gemeinsam haben.

- `ABHEBEN = ''` – Was gilt, wenn die Kraft abhebt, ein Satz.

#### Fugenform.bausteine

```python
def bausteine(self) -> Union[Druckstoss, Versatz]
```

#### Fugenform.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Fugenform.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Mass unter seinem kleinsten Wert diesen, m.

#### Fugenform.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Fugenform.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Fugenform.raumbild

```python
def raumbild(self) -> Raumbild
```

### Druckform

```python
@dataclass(frozen=True)
class Druckform(Fugenform)
```

Dazu, wie der Druck quer zur Faser gerechnet wird.

- `anhang_c: bool`
- `groesser: bool`

#### Druckform.gemeinsam

```python
@staticmethod
def gemeinsam(w: SimpleNamespace) -> Dict[str, Any]
```

#### Druckform.kerbe

```python
@property
def kerbe(self) -> Union[Kerbe, None]
```

#### Druckform.flaechen

```python
def flaechen(self) -> Tuple[Union[Druckflaeche, Stirnflaeche], ...]
```

Die Kontaktfläche, je Holz, wie es sie spürt.

#### Druckform.bausteine

```python
def bausteine(self) -> Druckstoss
```

### Fugenverbindung

```python
class Fugenverbindung(ImHolz)
```

Ein Holz, das drückt, ohne Stifte – `stoffe` je Rolle: `holz` und, was darunter liegt.

#### Fugenverbindung.kraft

```python
def kraft(self, k: Verbindungskombination) -> float
```

Was eine Kombination auf die Fuge drückt, N – negativ, wo sie abhebt.

#### Fugenverbindung.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Fugenverbindung.hinweise

```python
def hinweise(self, f: Any, e: Eingaben) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein.

#### Fugenverbindung.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Fugenverbindung.lage_schreiben

```python
def lage_schreiben(self, f: Any, p: Protokoll) -> None
```

Was worauf liegt.

### Druckverbindung

```python
class Druckverbindung(Fugenverbindung)
```

Zwei Hölzer, die quer zur Faser aufeinander drücken.

- `WAHLEN = ('verfahren', 'eindrueckung')`
- `verfahren: Verfahren`
- `eindrueckung: Eindrueckung`

#### Druckverbindung.hinweise

```python
def hinweise(self, f: Druckform, e: Eingaben) -> List[str]
```

#### Druckverbindung.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Druckverbindung.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `TOLERANZ = 1e-09` – Unter diesem Abstand gelten zwei Masse als gleich, m.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.arten.feuchte]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.druckstoss]]
- [[opencivil.verbindungen.mittel.kerbe]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.mittel.versatz]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.arten.holz_beton]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.nebentraeger]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
