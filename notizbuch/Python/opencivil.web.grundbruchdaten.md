---
erzeugt: 160a67aa28cc
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/grundbruchdaten.py
> was die Oberflaeche von einem Grundbruch zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/grundbruchdaten.py)

## VERANTWORTUNG

Je Fundament die Zahlen der Situationszeichnung, in den Einheiten der
Anzeige – m, kN, am Streifen kN/m: wie tief und wie weit der Gleitkoerper
reicht, sein Umriss und je Kombination die Kraefte, die drei
Erfuellungsgrade und, steht sie ausmittig, wo die Last steht und auf welcher
wirksamen Breite (`ausmitte`). Dazu die Legende unter dem Bild
([[opencivil.web.anzeige]]): je Kombination ihre Zeile mit der Neigung
der Last, darunter das Grundwasser, wie die Rechnung es eingeordnet hat,
der Gleitkoerper und die Laenge – am Streifen, dass je Meter gerechnet
ist. Die Abmessungen selbst liest die Oberflaeche aus dem Eintrag; was der
Kern daraus macht, kommt von hier.

Gerechnet wird hier nichts, was nicht der Kern schon weiss: der Umriss kommt
aus [[opencivil.geotechnik.grundbruch#gleitkoerper|opencivil.geotechnik.grundbruch.gleitkoerper]], mit denselben
Werten b und phi wie die Formeln fuer L_Gl und H_Gl – beim oertlichen
Abscheren dem ganzen Reibungswinkel (`phi_gl` im Befund).

## Inhalt

### situation

```python
def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung eines Fundaments braucht. Ohne eingeschaltete
Kombination gibt es keinen Nachweis und keinen Befund – dann zeichnet
sie nur das Fundament, ohne Gleitkörper und ohne Kräfte.

### _ausmitte

```python
def _ausmitte(sohle: Optional[Sohle]) -> Optional[Dict[str, Any]]
```

Wo eine ausmittige Last steht, fuers Bild: `e_b` quer, in m, mit dem
Vorzeichen von M_b – positiv zur Seite, zu der T zeigt –, und was quer
wirkt, `breite` mit `zeichen`: b', oder L', wo die beiden getauscht
sind. Dazu die Zeile der Legende. Mittig `None`.

### _legende

```python
def _legende(fundament: Fundament, befund: Optional[grundbruch.Grundbruchbefund], *, gezeichnet: bool) -> List[list]
```

Die Zeilen unter dem Bild, die fuer jede Kombination gelten: das
Grundwasser, der Gleitkoerper – gezeichnet ist er ohne die Neigungen –
und die Laenge senkrecht zum Bild, am Streifen, dass er je Meter
gerechnet ist. Die Zeile der gezeigten Kombination steht bei ihr.

### katalog

```python
def katalog() -> Dict[str, Any]
```

Ein Fundament im Grundbruch: Rechteck oder Streifen – je Form die
Einheiten der Zahlen einer Kombination, am Streifen je Meter –, wie der
Boden drainiert bricht und was das Buch dazu rät, wo er allgemein
bricht.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.fundamentform]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
