---
erzeugt: 870dc8783f16
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holz_beton.py
> was eine Holzstütze und eine Schwelle auf Beton teilen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holz_beton.py)

## VERANTWORTUNG

Beide stehen auf einem Mörtelbett und geben ihren Druck über Kontakt ab; gegen
Schieben und Abheben hält sie die Reibung oder ein Produkt
([[opencivil.verbindungen.holzfuss#Halt|Halt]]). Hier stehen die Vorgaben dazu
([[opencivil.verbindungen.arten.holz_beton#haltfelder|haltfelder]]) und der gemeinsame Teil der Rechnung
([[opencivil.verbindungen.arten.holz_beton#Holzfussverbindung|Holzfussverbindung]]).


## DIE KRÄFTE

N und V gelten in der Fuge über dem Mörtel, N in der Mitte der Fläche, die
drückt.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Der Reibbeiwert μ = 0.20.


## EINHEITEN

SI-Basis.

## Inhalt

### haltfelder

```python
def haltfelder(halt: Halt, V_R: str, Z_R: str) -> List[Feld]
```

Der Reibbeiwert, oder die Widerstände eines Produkts – `V_R` und `Z_R` sagen, wessen.

### Holzfussverbindung

```python
class Holzfussverbindung(Fugenverbindung)
```

Ein Holz auf Mörtel und Beton – `stoffe` je Rolle: `holz`, `beton` und, was die Art dazu nimmt.

- `NACHWEISE = nachweise_holzfuss.NACHWEISE`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: -w.P), Kraft…`
- `halt: Halt`
- `datenblatt: str`

#### Holzfussverbindung.fuss

```python
def fuss(self, f: Any, e: Eingaben) -> Holzfuss
```

Was der Fuss trägt.

#### Holzfussverbindung.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.holzfuss]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise_holzfuss]]

## Gebraucht von

- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.schwellebeton]]
