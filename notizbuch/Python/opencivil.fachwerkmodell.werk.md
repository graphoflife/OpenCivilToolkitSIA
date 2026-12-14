---
erzeugt: a4ec7a74a31c
art: modul
tags: [modul]
---
> [!abstract] opencivil/fachwerkmodell/werk.py
> das Fachwerkmodell im Rechenwerk.
> Paket [[opencivil.fachwerkmodell]] · [Quelltext](../../opencivil/fachwerkmodell/werk.py)

## VERANTWORTUNG

Was ein Fachwerkmodell im Rechenwerk anmeldet: die Zahlen seines
Verfahrens als Vorgaben ([[opencivil.fachwerkmodell.verfahren#Konstanten|VORGABEN]])
und eine Prozedur, die sein Modell prüft
([[opencivil.fachwerkmodell.pruefen|pruefen]]), das gefundene Fachwerk
nachrechnet ([[opencivil.fachwerkmodell.nachrechnung|nachrechnung]]) und die
Herleitung schreibt ([[opencivil.fachwerkmodell.herleitung|herleitung]]). Es liest
nichts von aussen – kein Material, keine Dicke (Plan vom 2026-11-27,
Entscheid 11).


## GESUCHT WIRD DANEBEN

Die Suche läuft nicht hier, sondern Runde um Runde auf Anfrage der Seite
([[opencivil.fachwerkmodell.suche#runde|runde]], im Verfahren SIMP Schritt
um Schritt, [[opencivil.fachwerkmodell.form#schritte|schritte]]); was sie
zuletzt fand, steht im Projekt. Hier zählt es nur, wenn sein Abdruck zu Modell und
Verfahren passt – sonst sagt eine Meldung, dass es zu einem früheren
Stand gehört, und es steht nirgends.


## DAS ERGEBNIS

kommt als Befund in die Lösung ([[opencivil.fachwerkmodell.werk#Fachwerkbefund|Fachwerkbefund]]); Zeichnung und
Zusammenfassung lesen es dort. Ein Modell, dem etwas fehlt, ist ein Befund
mit Meldung und keine Ausnahme: der Rest des Projekts rechnet weiter.

## Inhalt

### Fachwerkbefund

```python
@dataclass
class Fachwerkbefund
```

Was die Rechnung fand: das Modell, seine Meldungen und das Fachwerk, mit dem, was dazu zu sagen ist.

- `modell: Modell`
- `einstellung: Verfahrenseinstellung`
- `meldungen: List[Meldung]` – Was das Modell meldet – die Meldungen der Beschreibung zuerst.
- `bereit: bool` – Ob sich ein Fachwerk suchen lässt: keine Meldung des Modells hält es auf.
- `abdruck: str = ''` – Der Abdruck von Modell und Verfahren – leer, solange das Modell nicht bereit ist.
- `stand: str = ''` – Wie es um das Fachwerk steht: `keines`, `veraltet`, `unlesbar` oder `gefunden` – leer, solange das Modell nicht bereit ist.
- `zum_fachwerk: List[Meldung] = field(default_factory=list)` – Was zum Fachwerk zu sagen ist: dass noch keines gesucht ist oder es zu einem früheren Stand gehört, wo sein Gleichgewicht nicht aufgeht, dass die Suche angehalten wurde.
- `gefunden: Optional[Suchergebnis] = None` – Was die Suche fand – nur, wenn es zu Modell und Verfahren gehört.
- `nachrechnung: Optional[Nachrechnung] = None`

### offen_meldungen

```python
def offen_meldungen(n: Nachrechnung, einstellung: Verfahrenseinstellung) -> List[Meldung]
```

Wo das Gleichgewicht nicht aufgeht, rot: je Last, die es nicht ganz
trägt, eine Meldung – mit «Zug nur waagrecht und senkrecht» sagt sie
es, denn ohne geht es oft.

### FachwerkProzedur

```python
class FachwerkProzedur(Prozedur)
```

Das ganze Fachwerkmodell, geprüft, nachgerechnet und aufgeschrieben.

#### FachwerkProzedur.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Fachwerksystem

```python
class Fachwerksystem(Rechenobjekt)
```

Ein Fachwerkmodell, fertig für das Rechenwerk.

- `WAS = T('Fachwerkmodell')`

#### Fachwerksystem.abschnitt

```python
def abschnitt(self) -> Abschnitt
```

#### Fachwerksystem.ziele

```python
def ziele(self) -> List[str]
```

Was ein Lauf rechnen muss: das Modell.

#### Fachwerksystem.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, p: Protokoll) -> Ausfuehrung
```

Das Modell geprüft, das Fachwerk nachgerechnet, die Herleitung geschrieben.

#### Fachwerksystem._fachwerk

```python
def _fachwerk(self, befund: Fachwerkbefund) -> None
```

Was im Projekt steht, wenn es zu Modell und Verfahren gehört, nachgerechnet – sonst warum nicht.

#### Fachwerksystem._zum_fachwerk

```python
def _zum_fachwerk(self, gefunden: Suchergebnis) -> List[Meldung]
```

Was sonst am gefundenen Fachwerk zu sagen ist: rot ein geneigter Stab
auf Zug, wo nur waagrechte und senkrechte Zug tragen – die Suche gibt
keinen, nur eine Datei von Hand –, wo die Suche anhielt, was dünn blieb.


## Konstanten

- `Verfahrenseinstellung = Union[Einstellung, Formeinstellung]` – Die Zahlen eines der beiden Verfahren – Ground Structure oder SIMP.
- `THEMA = T('Fachwerkmodell')` – Unter welchem Thema seine Herleitung in der Formelsammlung steht.
- `IM_FENSTER = T('im Fenster «Verfahren» mit «Fachwerk suchen»')` – Wo die Suche beginnt – in den Meldungen genannt.
- `NOCH_KEINES = T('Noch kein Fachwerk gesucht – {IM_FENSTER}.', IM_FENSTER=IM_FENSTER)`
- `VERALTET = T('Das Fachwerk gehört zu einem früheren Stand: Scheibe, Lager, Laste…`
- `UNLESBAR = T('Das gespeicherte Fachwerk lässt sich nicht lesen – neu suchen {IM_…`
- `ANGEHALTEN = {Verfahren.GROUND_STRUCTURE: 'Die Suche wurde nach Runde {n} angehalt…` – Was ein angehaltenes Fachwerk ist, je Verfahren – `{n}` die letzte Runde oder der letzte Schritt.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.decke.herleitung]]
- [[opencivil.fachwerkmodell.form]]
- [[opencivil.fachwerkmodell.grundstruktur]]
- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.fachwerkmodell.modell]]
- [[opencivil.fachwerkmodell.nachrechnung]]
- [[opencivil.fachwerkmodell.pruefen]]
- [[opencivil.fachwerkmodell.suche]]
- [[opencivil.fachwerkmodell.verfahren]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.projekt.aufbau.fachwerkmodell]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.web.fachwerkdaten]]
