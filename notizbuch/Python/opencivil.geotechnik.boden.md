---
erzeugt: 22330bda81c1
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/boden.py
> die Zahlen eines Bodens in der Rechnung eines Bauteils.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/boden.py)

## VERANTWORTUNG

Grundbruch, Setzung und Pfahl rechnen mit den Zahlen ihres Bodens, eines
Materials des Projekts ([[opencivil.material.boden]]). Ein
[[opencivil.geotechnik.boden#Bodenwert|Bodenwert]] setzt eine Zahl des Bauteils gleich einem Kennwert des
Bodens, als eigene Zeile der Herleitung, deren Titel den Boden nennt – wie
die Raumlast des Grundwassers ([[opencivil.geotechnik.wasser]]). Wer
einen Kennwert des Bodens ueberschreibt, rechnet so auch hier mit seiner
Zahl.

Die Zahl heisst im Bauteil wie bis 2026-12-18 ihr Feld – `phi_k`,
`M_E_2` –, mit demselben Zeichen und derselben Beschreibung
([[opencivil.core.vorgaben#Feld|Feld]]): die Rechnung dahinter liest sie
wie vorher, nur kommt sie nicht mehr aus dem Eintrag.

Was eine Schicht, die traegt, aus ihrem Boden liest, steht hier einmal: die
Raumlasten ([[opencivil.geotechnik.boden#Konstanten|RAUMLASTEN]]) und je Verhalten die Festigkeit
([[opencivil.geotechnik.boden#festigkeit|festigkeit]]) – fuer den Pfahl und den Erddruck. Bis 2026-12-18
stand es beim Pfahl.

## Inhalt

### festigkeit

```python
def festigkeit(verhalten: Verhalten) -> Tuple[Feld, ...]
```

Womit der Boden einer Schicht mit diesem Verhalten traegt: drainiert
φ'_k und c'_k, undrainiert s_u,k ([[opencivil.geotechnik.verhalten#Verhalten.festigkeiten|Verhalten.festigkeiten]]).

### Bodenwert

```python
class Bodenwert(Berechnung)
```

Die Zahl `feld` des Bauteils mit dem Namensraum `praefix`: der
Kennwert `kennwert` des Bodens `boden` – im Kasten `kasten` der
Herleitung, wie zuvor die Vorgabe des Felds. Ohne `kennwert` der
gleichnamige.

#### Bodenwert.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Mapping[str, Groesse]
```


## Konstanten

- `RAUMLASTEN = (Feld('gamma', '\\gamma', KN_PRO_M3, T('Raumlast der # über dem Grund…` – Die Raumlasten des Bodens einer Schicht: über dem Grundwasser feucht, darunter gesättigt.
- `FESTIGKEIT = {'phi_k': Feld('phi_k', "\\varphi'_k", GRAD, T('Reibungswinkel der #,…` – Je Kennwert der Festigkeit seine Zahl in der Schicht; welche gelten, sagt das Verhalten.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.material.basis]]

## Gebraucht von

- [[opencivil.erddruck.werk]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.stuetzmauer.bauteil]]
