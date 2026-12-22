---
erzeugt: 0572e8383664
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/fundament.py
> ein Einzel- oder Streifenfundament wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/fundament.py)

## VERANTWORTUNG

Aus einem Fundament der App ([[opencivil.projekt.fundament]]) das
Fundament des Kerns ([[opencivil.fundament]]) mit seinen Nachweisen
([[opencivil.projekt.aufbau.fundament#bauen|bauen]]) – und die Eintraege, die es bindet: einen Grundbruch und je
Kombination des Gebrauchs eine Setzung, gebaut mit dem Code ihrer Apps
([[opencivil.projekt.aufbau.fundament#_gebundene_bauen|_gebundene_bauen]]). Sie stehen in der Herleitung gleich hinter dem
Fundament, in den Apps Grundbruch und Setzung gesperrt, und die Tabelle des
Fundaments zeigt ihre Nachweise mit, je mit dem Auge zu ihrer Herleitung.


## DER BAUGRUND

Die Schichten liegen vom Terrain an untereinander ([[opencivil.projekt.aufbau.bindung#Baugrund|Baugrund]]). Der
Boden der Schicht unter der Sohle traegt: sein M_E gilt fuer die
Steifigkeit, mit ihm rechnet der Grundbruch. Die Setzung nimmt die
Schichten ab der Sohle. Was die Sohle vor dem Aushub trug, sigma'_v in der
Tiefe t, belastet den Boden wieder (q_W); was die Pressung darueber
hinaus bringt, zum ersten Mal (q_E). Das Grundwasser steht dabei am
hoechsten moeglichen Spiegel t_1: das gibt die kleinere Spannung vor dem
Aushub und so die groessere Setzung.


## DIE KRAEFTE AN DER SOHLE

Je Kombination der Tragsicherheit zwei Kombinationen des Grundbruchs: das
Gewicht G von Fundament und Auflast einmal mit gamma_G,sup, einmal mit
gamma_G,inf (SIA 267:2013, 8.5.2.4) – massgebend ist die unguenstigere,
und nur sie zeigt die Zusammenfassung (`frage` der Kombination).
N_Ed = N + gamma_G · G, das Moment mit V · h, T_Ed aus V; am Rechteck b die
kuerzere Seite. Gerechnet sind sie im Kern ([[opencivil.fundament.bauteil#Sohlkraefte|Sohlkraefte]]).


## DAS KIPPEN

Prueft das Fundament selbst, nach Typ 1 mit gamma_G,inf,1
([[opencivil.fundament.baugrund#Kippen|Kippen]]). Der gebundene Grundbruch
rechnet mit den Kombinationen des Typs 2, mit mehr Normalkraft: sein
Kippen laege auf der unsicheren Seite. Er fuehrt es darum nicht; seine
Tabelle zeigt das des Fundaments, und seine Herleitung sagt, warum
([[opencivil.projekt.aufbau.bindung#Bindung|Bindung]]).

## Inhalt

### felder

```python
def felder(name: str, streifen: bool) -> Tuple[str, ...]
```

Die Felder ihrer Nachweise, in der Folge der Herleitung
([[opencivil.projekt.aufbau#Bauteilart|felder]]): je Nachweis des
Kerns, den diese Form fuehren kann, sein Feld hinter dem Namen der Art –
«einzelfundament_kippen»: jedes Feld gehoert nur einer Art.

### baugrund_lesen

```python
def baugrund_lesen(eintrag: Fundamenteintrag, aufbau: Aufbau, wo: str) -> Baugrund
```

Die Schichten und das Grundwasser des Fundaments: je Schicht ihr Boden,
das Wasser eine Fluessigkeit. Fehlt eine Schicht oder reichen sie nicht
unter die Sohle, gibt es nichts zu rechnen – grau: es fehlt nur etwas.

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: Fundamenteintrag, aufbau: Aufbau) -> Bauteil
```

Das Fundament des Kerns und seine Nachweise, dahinter die Eintraege, die
es bindet. Der Baugrund (M_E) kommt aus dem Boden unter der Sohle
([[opencivil.projekt.aufbau.bindung#Baugrund|Baugrund]]). Geht die Form nicht auf – eine Stuetze breiter als
die Sohle –, ist das falsch, rot, mit den Saetzen des Kerns.

Das Bauteil steht schon vor seinen gebundenen Eintraegen in den Teilen
des Aufbaus: so folgen sie ihm in Herleitung und Bericht. Danach wirft
hier nichts mehr; was an einem gebundenen Eintrag scheitert, haelt nur
ihn an.

### _gebundene_bauen

```python
def _gebundene_bauen(art: 'Bauteilart', eintrag: Fundamenteintrag, teil: Bauteil, befund: Fundamentbefund, grund: Baugrund, aufbau: Aufbau) -> None
```

Der Grundbruch und je eingeschaltete Kombination des Gebrauchs ihre
Setzung, je unter der Kennung, die das Fundament vergeben hat – gebaut
wie in ihren Apps, angemeldet unter [[opencivil.projekt.aufbau.kern#Aufbau|Aufbau.gebunden]]. Ihre
Nachweise zeigt die Tabelle des Fundaments mit. Wem noch eine Kennung
fehlt, der bekommt sie mit der naechsten Tat am Projekt
([[opencivil.projekt.projekt#Projekt.gebundene_vergeben|gebundene_vergeben]]); bis dahin
gibt es ihn nicht.

### _sohle

```python
def _sohle(eintrag: Fundamenteintrag, befund: Fundamentbefund) -> Tuple[float, float, bool]
```

b und L in m – b die kuerzere Seite – und ob b in x liegt; am Streifen L = b.

### _grundbruchname

```python
def _grundbruchname(fall: str, faktor: Lastfaktor) -> str
```

Wie eine Kombination des gebundenen Grundbruchs heisst: «LK 1 – ungünstig, γ_G,sup».

### _grundbruch

```python
def _grundbruch(eintrag: Fundamenteintrag, befund: Fundamentbefund, grund: Baugrund) -> GrundbruchEintrag
```

Der Grundbruch, wie das Fundament ihn bindet: sein Boden der unter der
Sohle, das Gelaende eben, und je Kombination der Tragsicherheit zwei,
mit gamma_G,sup und gamma_G,inf – siehe Dateikopf. Die Zahlen in kN und
kNm, am Streifen je Meter.

### _grundbruch_bauen

```python
def _grundbruch_bauen(art: 'Bauteilart', gb: GrundbruchEintrag, eintrag: Fundamenteintrag, befund: Fundamentbefund, grund: Baugrund, kippen: Sequence, aufbau: Aufbau) -> Bauteil
```

Der gebundene Grundbruch ([[opencivil.projekt.aufbau.bindung#grundbruch_bauen|grundbruch_bauen]]): die zwei
Kombinationen einer des Fundaments beantworten eine Frage.

### _pressungen

```python
def _pressungen(befund: Fundamentbefund, kombination: str, grund: Baugrund) -> Tuple[float, float, float]
```

Die mittlere Pressung der Kombination im Gebrauch und ihre Teile q_W und q_E, in N/m².

### _setzung

```python
def _setzung(eintrag: Fundamenteintrag, kombination, befund: Fundamentbefund, grund: Baugrund, steif: Steifigkeit) -> SetzungEintrag
```

Die Setzung einer Kombination des Gebrauchs, wie das Fundament sie bindet – siehe Dateikopf.

### _setzung_bauen

```python
def _setzung_bauen(art: 'Bauteilart', s: SetzungEintrag, eintrag: Fundamenteintrag, kombination, befund: Fundamentbefund, grund: Baugrund, aufbau: Aufbau) -> Bauteil
```

Wie in der App Setzung, davor die Herkunft ([[opencivil.projekt.aufbau.bindung#Bindung|Bindung]]).


## Konstanten

- `_GEWICHTE = (Lastfaktor.SUP, Lastfaktor.INF)` – Mit welchen Beiwerten das Gewicht im Grundbruch steht – je Kombination der Tragsicherheit beide.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.nachweise]]
- [[opencivil.geotechnik.fundamentform]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.bindung]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.setzung]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
- [[opencivil.web.fundamentdaten]]
