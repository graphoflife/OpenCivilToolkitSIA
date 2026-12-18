---
erzeugt: e6f444d8096f
art: modul
tags: [modul]
---
> [!abstract] opencivil/pfahl/boden.py
> der Baugrund um einen Pfahl.
> Paket [[opencivil.pfahl]] · [Quelltext](../../opencivil/pfahl/boden.py)

## VERANTWORTUNG

Die Schichten des Baugrunds, wie der Pfahl sie braucht ([[opencivil.pfahl.boden#Pfahlschicht|Pfahlschicht]]):
Dicke, Boden – ein Material des Projekts ([[opencivil.material.boden]]),
mit seinen Raumlasten über und unter dem Wasser, seiner Festigkeit und
seinem Steifemodul, auf dem der Pfahl gebettet ist –, das Verhalten –
drainiert mit φ'_k und c'_k, undrainiert mit s_u,k
([[opencivil.geotechnik.verhalten#Verhalten|Verhalten]], wie im Grundbruch) –
und woher die Mantelreibung kommt: gerechnet oder eingegeben ([[opencivil.pfahl.boden#Mantel|Mantel]]).
Die Spannungen im Boden und die Stücke des Mantels, über die die
Mantelreibung summiert wird, rechnet das Profil
([[opencivil.geotechnik.profil#Profil|Profil]]); bis 2026-12-18 stand es hier.


## EINHEITEN

Die Schichten als Grössen.

## Inhalt

### Mantel

```python
class Mantel(Wahl)
```

Woher die Mantelreibung einer Schicht kommt.

- `RECHNEN = 'rechnen'`
- `EINGEBEN = 'eingeben'`

#### Mantel.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Mantel.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Pfahlschicht

```python
@dataclass(frozen=True)
class Pfahlschicht
```

Eine Schicht des Baugrunds, vom Terrain an nach unten gezählt. Welche
Zahlen ihres Bodens und ihrer Mantelreibung gelten, hängt an Verhalten
und Mantel ([[opencivil.pfahl.pfahl#Konstanten|opencivil.pfahl.pfahl.JE_SCHICHT]],
[[opencivil.pfahl.pfahl#aus_dem_boden|opencivil.pfahl.pfahl.aus_dem_boden]]); die übrigen stehen da und
gehen nicht ein.

- `name: str`
- `d: Groesse` – Die Dicke der Schicht.
- `boden: Baustoff` – Der Boden, ein Material: seine Raumlasten, seine Festigkeit und sein Steifemodul – bis 2026-12-18 Zahlen der Schicht, mit einer Raumlast über und unter dem Wasser.
- `verhalten: Verhalten`
- `mantel: Mantel`
- `q_s: Groesse` – Die Mantelreibung, charakteristisch – eingegeben.
- `K: Groesse` – Der Erddruckbeiwert am Mantel – gerechnet, drainiert.
- `delta_faktor: Groesse` – Der Reibungswinkel zwischen Pfahl und Boden im Verhältnis zu φ'_k – gerechnet, drainiert.
- `alpha: Groesse` – Die Adhäsion im Verhältnis zu s_u,k – gerechnet, undrainiert.

#### Pfahlschicht.drainiert

```python
@property
def drainiert(self) -> bool
```


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.material.basis]]
- [[opencivil.pfahl.buch]]

## Gebraucht von

- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.web.katalogdaten]]
