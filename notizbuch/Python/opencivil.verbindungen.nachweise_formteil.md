---
erzeugt: 916e746fc48d
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_formteil.py
> die Nachweise an einem Formteil nach Datenblatt.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_formteil.py)

## VERANTWORTUNG

- was das Teil je Richtung trägt ([[opencivil.verbindungen.mittel.formteil|.mittel.formteil]]) – ohne Quelle oder
  ohne Widerstand für eine Richtung, die wirkt, bleibt es offen;
- der Druck zwischen den Hölzern, der nicht durch das Teil geht;
- der Querzug in beiden Hölzern: ihn deckt das Datenblatt nicht.


## EINHEITEN

SI-Basis.

## Inhalt

### Formteilnachweis

```python
class Formteilnachweis(Verbindungsnachweis)
```

Ein Nachweis an einem Formteil: er liest seine Kräfte und ob sie stossartig sind.

#### Formteilnachweis.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

#### Formteilnachweis.am_formteil

```python
def am_formteil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, f: Formteilanschluss, k: Formteilkraefte, stossartig: bool) -> Fallausgang
```

### Formteiltrag

```python
class Formteiltrag(Formteilnachweis)
```

Jede Kraft gegen den Widerstand ihrer Richtung, zwei zusammen linear.

- `THEMA = T('Formteil nach Datenblatt')`
- `ART = 'Rp'`
- `FELD = 'formteil'`

#### Formteiltrag.am_formteil

```python
def am_formteil(self, e, p, w, f, k, stossartig) -> Fallausgang
```

### Kontaktdruck

```python
class Kontaktdruck(Formteilnachweis)
```

Der Druck geht von Holz zu Holz, nicht durch das Teil.

- `THEMA = T('Druck zwischen den Hölzern')`
- `ART = 'Nc'`
- `FELD = 'fugendruck'`

#### Kontaktdruck.am_formteil

```python
def am_formteil(self, e, p, w, f, k, stossartig) -> Fallausgang
```

### Formteilquerzug

```python
class Formteilquerzug(Formteilnachweis)
```

Was die Nägel des Teils in jedem Holz quer zur Faser abreissen wollen.

- `THEMA = T('Querzug im Holz')`
- `ART = 'Ft90'`
- `FELD = 'querzug'`

#### Formteilquerzug.am_formteil

```python
def am_formteil(self, e, p, w, f, k, stossartig) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Formteiltrag, Kontaktdruck, Formteilquerzug)` – Die Nachweise, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.verbindungen.mittel.formteil]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.winkelverbinder]]

## Formeln aus diesem Modul

- [[Bemessungswert eines Widerstands aus dem Datenblatt]] · `Formteiltrag.am_formteil`
- [[Querkraft und Zug an einem Produkt]] · `Formteiltrag.am_formteil`
- [[Widerstand gleicher Formteile]] · `Formteiltrag.am_formteil`
