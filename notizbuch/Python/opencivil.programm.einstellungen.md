---
erzeugt: 4a5b14ba576b
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/einstellungen.py
> die Einstellungen des Programms: je Tat ein Weg.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/einstellungen.py)

## VERANTWORTUNG

Zwei Teile der Einstellungen haben einen Stand und Taten: was das Programm
im Menue und in Claude einrichtet
([[opencivil.programm.einrichtung#Einrichtung|Einrichtung]]) und wie es neue
Fassungen holt ([[opencivil.programm.aktualisieren#Aktualisierung|Aktualisierung]]).
Hier werden daraus die Wege des Servers ([[opencivil.programm.einstellungen#wege|wege]]): ``GET
/programm/\<teil>` gibt den Stand, `POST /programm/\<teil>/\<tat>`` tut.


## EINE TAT

Eine Tat ist eine Methode mit Unterschrift, wie eine Anfrage des
Rechendienstes ([[opencivil.web.anfrage#Anfrage|Anfrage]]): ihre Parameter
sind die Felder des Rumpfs – `holen` nimmt `{"nummer": "1.2"}`,
`ins_menue` `{"an": true}`, `pruefen` nichts. Zurueck gibt sie in
einem Satz, was geschehen ist, oder `None`. Jede antwortet gleich: mit
dem neuen Stand und dem Satz in `meldung`; passt der Rumpf nicht, mit 400
und dem, was fehlt; geht die Tat nicht, mit 409 und dem Grund.

Bis 2026-12-11 nahm jeder Teil ein Objekt mit einem einzigen Schluessel,
suchte die Tat darin selbst und zaehlte in seiner Meldung alle Taten auf;
Taten ohne Satz gaben einen leeren zurueck, nur damit es passte.

## Inhalt

### Teil

```python
class Teil(Protocol)
```

Ein Teil der Einstellungen.

- `WEG: str` – Wo die Seite ihn findet: `/programm/<WEG>`.
- `OHNE_PAKET: str` – Was `GET` sagt, wo das Programm aus dem Quellcode laeuft: dort gibt es den Teil nicht.
- `FEHLER: Tuple[Type[Exception], ...]` – Was eine Tat wirft, wenn sie nicht geht – ihr Satz geht mit 409 zur Seite.

#### Teil.stand

```python
def stand(self) -> Dict[str, Any]
```

Was die Seite zeigt, in Saetzen.

#### Teil.taten

```python
def taten(self) -> Tuple[Callable[..., Optional[str]], ...]
```

Was die Seite tun kann, je Tat eine Methode mit Unterschrift.

### wege

```python
def wege(art: Type[Teil], teil: Optional[Teil]) -> Dict[Tuple[str, str], Weg]
```

Die Wege eines Teils der Art `art`. Ohne Paket gibt es ihn nicht
(`teil` ist `None`): dann sagt `GET` nur `art.OHNE_PAKET`, und
es gibt nichts zu tun.

### _tun

```python
def _tun(teil: Teil, tat: Anfrage, rumpf: Any) -> Antwort
```

Tut `tat` mit den Feldern des Rumpfs und antwortet mit dem neuen Stand.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.web.anfrage]]
- [[opencivil.web.dienst]]
- [[opencivil.web.server]]
- [[opencivil.web.umschlag]]

## Gebraucht von

- [[opencivil.programm.starter]]
