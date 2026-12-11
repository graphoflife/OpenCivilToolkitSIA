---
erzeugt: 09a51610182d
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/materialfelder.py
> die Felder, die auf ein Material des Projekts zeigen.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/materialfelder.py)

## VERANTWORTUNG

Ein Materialfeld ([[opencivil.projekt.materialfelder#materialfeld|materialfeld]]) sagt selbst, welche Arten von
Material es nimmt und wann sein Material in die Rechnung eingeht
([[opencivil.projekt.materialfelder#Wenn|Wenn]]). Alles andere folgt daraus, ohne dass es ein zweites Mal
dasteht:

* welche Materialien ein Bauteil vor dem Loeschen schuetzt – nur, wo sie
  wirken ([[opencivil.projekt.materialfelder#wirkende|wirkende]]; Benutzer, 2026-12-10). Dieselben prueft der
  Aufbau, bevor er rechnet;
* welches Material ein neuer Eintrag nimmt – je Feld das erste seiner
  ersten Art ([[opencivil.projekt.materialfelder#ersten_setzen|ersten_setzen]]), und wo die Oberflaeche es setzt
  ([[opencivil.projekt.materialfelder#erste_materialien|erste_materialien]], im Katalog);
* was der Aufbau liest ([[opencivil.projekt.aufbau.kern#material_von|material_von]])
  und was die Maske zeigt: die Arten (`stoffe`) und wann die Wahl dasteht
  (`wirkt`) kommen mit den Feldangaben
  ([[opencivil.projekt.feldkatalog#feldangaben|feldangaben]]).

Bis 2026-12-11 trugen 12 von 20 Feldern ihre Arten. Die anderen standen in
elf Aufrufen im Aufbau, in sieben Tafeln `ERSTE_MATERIALIEN`, in neun
eigenen `materialien()` und in den Masken – und wann das Wasser einer
Boeschung wirkt, baute boeschung.js nach.


## DURCH DEN EINTRAG

Gesucht wird durch die Werte, wie sie dastehen: durch jeden Teil, jede Liste
und jede Zuordnung von Eintraegen ([[opencivil.projekt.materialfelder#materialfelder|materialfelder]]). Ein Feld in
einem Element einer Liste hat seinen Weg mit der Stelle,
`stabmaterialien/0/stoff`.

## Inhalt

### Wenn

```python
@dataclass(frozen=True)
class Wenn
```

Wann das Material eines Felds wirkt ([[opencivil.projekt.materialfelder#materialfeld|materialfeld]]): wenn einer der
`faelle` ganz zutrifft. Ein Fall nennt je Feld des Eintrags die
Stellungen, in denen es wirkt; ein Feld in einem Teil steht mit seinem Weg
(«hang/grundwasser»), eine Liste als ja, sobald sie Eintraege hat.

Als Daten, nicht als Funktion: die Maske liest dieselbe Regel
([[opencivil.projekt.materialfelder#Wenn.als_liste|als_liste]]) und zeigt die Wahl nur, wo das Material wirkt.

- `faelle: Tuple[Mapping[str, Tuple[Any, ...]], ...]`

#### Wenn.als_liste

```python
def als_liste(self) -> List[Dict[str, List[Any]]]
```

Fuer die Maske: je Fall je Weg die Stellungen – eine Wahl als ihr Wert.

### wenn

```python
def wenn(weg: str, *stellungen: Any) -> Wenn
```

Das Material wirkt, wenn das Feld `weg` eine der `stellungen` hat.

### stellung

```python
def stellung(eintrag: Any, weg: str) -> Any
```

Der Wert auf dem Weg `weg` – eine Liste als ja, sobald sie Eintraege hat.

### materialfeld

```python
def materialfeld(*arten: str, wirkt: Optional[Wenn]=None) -> Any
```

Ein Feld mit der Kennung eines Materials des Projekts, leer, solange
keines gewaehlt ist – mit den Arten, die es nehmen darf, und wann sein
Material wirkt: ohne `wirkt` immer. Ein neuer Eintrag nimmt das erste
Material der ersten Art ([[opencivil.projekt.materialfelder#ersten_setzen|ersten_setzen]]). Seit 2026-11-26 nimmt
eine Flaeche der Querschnittsanalyse Beton, Baustahl oder Holz; bis dahin
stand «beton» an drei Stellen fest.

### stoffe_des_felds

```python
def stoffe_des_felds(cls: type, feld: str) -> Tuple[str, ...]
```

Die Arten von Material, die das Feld `feld` nimmt ([[opencivil.projekt.materialfelder#materialfeld|materialfeld]]).

### wirkt

```python
def wirkt(eintrag: Any, feld: str) -> bool
```

Ob das Material im Feld `feld` des Eintrags wirkt ([[opencivil.projekt.materialfelder#Wenn|Wenn]]).

### materialfelder

```python
def materialfelder(eintrag: Any, weg: Tuple[str, ...]=()) -> Iterator[Tuple[Tuple[str, ...], Any, dataclasses.Field]]
```

Jedes Materialfeld unter `eintrag`, in der Folge der Felder: sein Weg,
der Eintrag, der es traegt, und das Feld – siehe Dateikopf.

### _darin

```python
def _darin(wert: Any, weg: Tuple[str, ...]) -> Iterator[Tuple[Tuple[str, ...], Any, dataclasses.Field]]
```

Die Materialfelder in `wert`, wenn es ein Eintrag ist – sonst keine.

### wirkende

```python
def wirkende(eintrag: Any) -> List[str]
```

Die Kennungen der Materialien, auf die `eintrag` zeigt, wo sie wirken –
jede einmal, in der Folge ihrer Felder. Ein Verweis, der gerade nicht
wirkt – das Wasser eines undrainierten Bodens –, schuetzt sein Material
nicht vor dem Loeschen (Benutzer, 2026-12-10).

### erstes_material

```python
def erstes_material(materialien: Iterable[Any], art: str) -> str
```

Die Kennung des ersten Materials der Art `art` unter `materialien` –
leer ohne eines. Damit fuellt ein neuer Eintrag seine Materialfelder
([[opencivil.projekt.materialfelder#ersten_setzen|ersten_setzen]]).

### ersten_setzen

```python
def ersten_setzen(eintrag: Any, materialien: Iterable[Any]) -> None
```

Setzt jedes leere Materialfeld unter `eintrag` auf das erste Material
seiner ersten Art aus `materialien` – auch wo es gerade nicht wirkt:
wer den Pfahl zum Bohrpfahl macht, findet den Beton schon gewaehlt. Ein
gewaehltes bleibt, wie der Beton einer Platte, die ein Skript mit
`beton=` anlegt. Nur fuer einen neuen Eintrag: in einer gezeichneten
Flaeche hiesse ein leeres Material eine Aussparung.

### erste_materialien

```python
def erste_materialien(eintrag: Any) -> Dict[str, str]
```

Fuer die Oberflaeche, die einen neuen Eintrag selbst anlegt: je
Materialfeld eines frischen `eintrag`, auf seinem Weg, die Art, deren
erstes Material es nimmt – wie [[opencivil.projekt.materialfelder#ersten_setzen|ersten_setzen]].


## Braucht

- [[opencivil.projekt.felder]]

## Gebraucht von

- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.beispiele_einfach]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.profile]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.spannglieder]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichengeometrie]]
