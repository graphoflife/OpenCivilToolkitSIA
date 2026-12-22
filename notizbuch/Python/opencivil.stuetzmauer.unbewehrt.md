---
erzeugt: b9f458ae6824
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/unbewehrt.py
> die Nachweise im Beton einer Schwergewichtsmauer.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/unbewehrt.py)

## VERANTWORTUNG

Mit den Fugen von [[opencivil.stuetzmauer.fugen|.fugen]], je Meter Mauer: der exzentrische Druck, das
Klaffen im Gebrauch und das Abscheren. Gerechnet ist jede Fuge in jedem
Fall, aufgeschrieben die massgebende.


## EINHEITEN

SI-Basis, je Meter Mauer.

## Inhalt

### Fugennachweis

```python
class Fugennachweis(Einzelnachweis)
```

Ein Nachweis in der massgebenden Fuge.

#### Fugennachweis.ergebnis

```python
def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund) -> Fallausgang
```

#### Fugennachweis.stelle

```python
def stelle(self, e: Eingaben, b: Befund) -> Stelle
```

#### Fugennachweis.in_der_fuge

```python
def in_der_fuge(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, stelle: Stelle) -> Fallausgang
```

### _dicke_schreiben

```python
def _dicke_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, stelle: Stelle) -> Wert
```

Wo die Fuge liegt, was über ihr wirkt und wie dick die Mauer dort ist.

### _ausmitte_schreiben

```python
def _ausmitte_schreiben(p: Protokoll, w: Zwischenwerte, stelle: Stelle, bemessen: bool) -> Tuple[Wert, Wert]
```

N und \|e\| in der Fuge – erst, wo sie gedrückt ist.

### Druck

```python
class Druck(Fugennachweis)
```

Exzentrischer Druck auf unbewehrten Beton: die Ausmitte, bei der der Block noch trägt.

- `THEMA = T('Exzentrischer Druck in der Mauer')`
- `ART = 'M-N'`
- `FELD = 'druck'`
- `REFERENZ = REFERENZ_GLEICHGEWICHT`

#### Druck.stelle

```python
def stelle(self, e, b) -> Stelle
```

#### Druck.in_der_fuge

```python
def in_der_fuge(self, e, p, w, stelle) -> Fallausgang
```

### Klaffen

```python
class Klaffen(Fugennachweis)
```

Im Gebrauch klafft die Fuge höchstens bis zur Mitte, \|e\| ≤ d/3 – nach Vorgabe.

- `THEMA = T('Klaffende Fuge in der Mauer')`
- `ART = 'KL'`
- `FELD = 'klaffen'`

#### Klaffen.stelle

```python
def stelle(self, e, b) -> Stelle
```

#### Klaffen.in_der_fuge

```python
def in_der_fuge(self, e, p, w, stelle) -> Fallausgang
```

### Abscheren

```python
class Abscheren(Fugennachweis)
```

Abscheren in einer Betonierfuge (SIA 262:2025, 4.3.4.3.2), auf ihrer gedrückten Breite.

- `THEMA = T('Abscheren in der Mauer')`
- `ART = 'V'`
- `FELD = 'abscheren'`
- `REFERENZ = REFERENZ_FUGE`

#### Abscheren.stelle

```python
def stelle(self, e, b) -> Stelle
```

#### Abscheren.in_der_fuge

```python
def in_der_fuge(self, e, p, w, stelle) -> Fallausgang
```

### nachweise

```python
def nachweise(mauer: Stuetzmauer) -> List[Fugennachweis]
```


## Konstanten

- `REFERENZ_UNBEWEHRT = 'SIA 262:2025, 5.5.1.2'`
- `REFERENZ_KAPITEL = 'SIA 262:2025, 5.5.1'`
- `REFERENZ_GLEICHGEWICHT = 'SIA 262:2025, 5.5.1.3'`
- `OHNE_DRUCK = T('Ohne Druck in der Fuge hebt die Mauer dort ab.')` – Wo nichts die Fuge zusammendrückt.
- `KLASSEN = (Druck, Klaffen, Abscheren)` – Die Nachweise in der Schwergewichtsmauer, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.nachweis.bauteilnachweis]]
- [[opencivil.nachweis.groessen]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]

## Formeln aus diesem Modul

- [[Ausmitte in der Fuge einer Schwergewichtsmauer]] · `_ausmitte_schreiben`
- [[Dicke einer Schwergewichtsmauer in der Fuge]] · `_dicke_schreiben`
- [[Druck in der Fuge]] · `Abscheren.in_der_fuge`
- [[Druckfestigkeit des unbewehrten Betons]] · `Druck.in_der_fuge`
- [[Gedrückte Breite der Fuge]] · `Abscheren.in_der_fuge`
- [[Grenze der Ausmitte in der Fuge im Gebrauch]] · `Klaffen.in_der_fuge`
- [[Grösste Ausmitte in unbewehrtem Beton]] · `Druck.in_der_fuge`
- [[Schubfestigkeit einer Betonierfuge]] · `Abscheren.in_der_fuge`
- [[Widerstand der Fuge gegen Abscheren]] · `Abscheren.in_der_fuge`
