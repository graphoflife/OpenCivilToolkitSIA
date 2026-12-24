---
erzeugt: 8d9d0b24041a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/druck.py
> was Verbindungen teilen, in denen Holz auf Holz drückt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/druck.py)

## VERANTWORTUNG

Eine Stütze auf einer Schwelle ([[opencivil.verbindungen.arten.schwelle|.schwelle]]) und ein Träger auf seinem
Auflager ([[opencivil.verbindungen.arten.holzauflager|.holzauflager]]) übertragen eine Kraft über eine Fuge, ohne
Stifte. Hier steht, wie der Querdruck gerechnet wird, was der Nachweis davon
bekommt ([[opencivil.verbindungen.arten.druck#Druckform|Druckform]]) und wie das Bauteil es füllt
([[opencivil.verbindungen.arten.druck#Druckverbindung|Druckverbindung]]).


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

### Druckform

```python
@dataclass(frozen=True)
class Druckform
```

Was die Formen gemeinsam haben: wie gerechnet wird.

- `anhang_c: bool`
- `groesser: bool`
- `ABHEBEN = ''` – Was gilt, wenn die Kraft abhebt, ein Satz.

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

#### Druckform.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Druckform.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Kein Abstand hat hier einen kleinsten Wert, ohne den es nicht geht.

#### Druckform.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Druckform.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

### Druckverbindung

```python
class Druckverbindung(Verbindung)
```

Holz auf Holz, ohne Stifte – `stoffe` je Rolle: `holz` und `holz_2`.

- `WAHLEN = ('verfahren', 'eindrueckung')`
- `STOSSARTIG = True`
- `verfahren: Verfahren`
- `eindrueckung: Eindrueckung`
- `feuchteklasse: Feuchteklasse`

#### Druckverbindung.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### Druckverbindung.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu die Festigkeit quer zur Faser: nur hier zählt sie.

#### Druckverbindung.kraft

```python
def kraft(self, k: Verbindungskombination) -> float
```

Was eine Kombination auf die Fuge drückt, N – negativ, wo sie abhebt.

#### Druckverbindung.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Druckverbindung.hinweise

```python
def hinweise(self, f: Druckform, e: Eingaben) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein.

#### Druckverbindung.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Druckverbindung.lage_schreiben

```python
def lage_schreiben(self, f: Any, p: Protokoll) -> None
```

Was worauf liegt.


## Konstanten

- `TOLERANZ = 1e-09` – Unter diesem Abstand gelten zwei Masse als gleich, m.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.druckstoss]]
- [[opencivil.verbindungen.mittel.kerbe]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.schwelle]]
