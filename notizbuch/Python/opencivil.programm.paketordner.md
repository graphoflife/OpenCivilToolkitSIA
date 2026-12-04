---
erzeugt: 7853f29a0d12
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/paketordner.py
> wie das Paket des Programms aufgebaut ist.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/paketordner.py)

## VERANTWORTUNG

Der Ordner, den `werkzeug/paket.py` packt und ein Benutzer auspackt, von
hier aus gelesen:

```
OpenCivil/
  OpenCivil, opencivil-mcp   die Starter (:data:`STARTER`, :data:`MCP_STARTER`)
  start.py                   was sie aufrufen: waehlt die Fassung und startet sie
  OpenCivil.svg              das Zeichen im Menue (:data:`ZEICHEN`)
  paket.json                 was das Paket mitbringt (:data:`MITGEBRACHT`)
  python/                    das Python des Pakets
  pyodide/                   Pyodide, fuer die App «Python» im Browser
  programm/
    1.0/                     je Fassung das Programm: opencivil/, web/ ...
      fassung.json           was diese Fassung braucht (:data:`BRAUCHT`)
    1.2/                     ... eine geholte
    aktuell                  welche startet (:data:`AKTUELL`)
```

Python und Pyodide kommen nur mit dem ganzen Paket, ein Update bringt nur
eine Fassung des Programms (Benutzer, 2026-12-04: 5 statt 20 MB). Was eine
Fassung braucht, steht in ihrem `fassung.json`; was das Paket
mitbringt, in `paket.json` daneben – passt beides nicht, braucht es das
ganze Paket neu.


## WELCHE FASSUNG STARTET

die in `programm/aktuell`, sonst die neueste ([[opencivil.programm.paketordner#aktuelle|aktuelle]]). Das
entscheidet `start.py`, bevor es eine Fassung startet – es liegt
ausserhalb jeder Fassung und kommt nur mit dem ganzen Paket. Seine Regel
steht darum zweimal, dort und hier, und `tests/test_paketordner.py` haelt
beide gleich: was hier steht, muss jedes `start.py` verstehen, das schon
ausgepackt irgendwo liegt.


## WAS LAEUFT

`start.py` haelt, solange eine Fassung laeuft, eine geteilte Sperre auf
ihren Ordner. Wer eine Fassung loeschen will, fragt [[opencivil.programm.paketordner#in_gebrauch|in_gebrauch]]:
ein Prozess, der laeuft, laedt seine Module erst, wenn er sie braucht, und
faende sie sonst nicht mehr – Claude Desktop haelt den Zugang fuer MCP
tagelang offen.

## Inhalt

### ordnername

```python
def ordnername(nummer: Optional[str]) -> str
```

Der Ordner einer Fassung unter [[opencivil.programm.paketordner#Konstanten|PROGRAMM]]: ihre Nummer, ohne eine [[opencivil.programm.paketordner#Konstanten|OHNE_NUMMER]].

### paket

```python
def paket(code: Path=CODE) -> Optional[Path]
```

Der Ordner des Pakets, aus dem das Programm laeuft – `None` aus dem
Quellcode. Im Paket ist der Code eine Fassung unter [[opencivil.programm.paketordner#Konstanten|PROGRAMM]],
und neben diesem liegen die beiden Starter.

### fassungen

```python
def fassungen(paket: Path) -> List[str]
```

Die Fassungen, die im Paket liegen, von der aeltesten bis zur neuesten.

### aktuelle

```python
def aktuelle(paket: Path) -> Optional[str]
```

Die Fassung, die startet: die in [[opencivil.programm.paketordner#Konstanten|AKTUELL]], wenn es sie gibt,
sonst die neueste – `None`, wo keine liegt. Dieselbe Regel wie in
`start.py`.

### in_gebrauch

```python
def in_gebrauch(ordner: Path) -> bool
```

Ob ein Prozess die Fassung in `ordner` laufen laesst – er haelt dann
die geteilte Sperre, die `start.py` nimmt. Ein Ordner, den es nicht
gibt, ist es nicht.

### lesen

```python
def lesen(pfad: Path) -> Dict[str, Any]
```

[[opencivil.programm.paketordner#Konstanten|MITGEBRACHT]] oder [[opencivil.programm.paketordner#Konstanten|BRAUCHT]] – leer, wo die Datei fehlt oder nichts Lesbares enthaelt.

### _nummer

```python
def _nummer(name: str) -> Optional[tuple]
```

Die Zahlen einer Fassung, wenn `name` eine ist – sonst `None`.


## Konstanten

- `STARTER = 'OpenCivil'` – Die beiden Starter des Pakets, das Zeichen fuer das Menue und der Ordner der Fassungen.
- `MCP_STARTER = 'opencivil-mcp'`
- `ZEICHEN = 'OpenCivil.svg'`
- `PROGRAMM = 'programm'`
- `AKTUELL = 'aktuell'` – Die Datei unter [[opencivil.programm.paketordner#Konstanten|PROGRAMM]], die sagt, welche Fassung startet.
- `MITGEBRACHT = 'paket.json'` – Was das Paket mitbringt – `{"system", "python", "pyodide"}` –, und was eine Fassung braucht – `{"fassung", "datenfassung", "python", "pyodide"}`. `python` ist beim Paket die ganze Nummer, bei der Fassung die Hauptfassung, etwa «3.14»; `pyodide` die Marke des Ordners ([[opencivil.web.bruecke#fremdmarke|opencivil.web.bruecke.fremdmarke]]).
- `BRAUCHT = 'fassung.json'`
- `PYODIDE = 'pyodide'` – Wo Pyodide im Paket liegt, und unter welcher Adresse die Seite es sucht.
- `PYODIDE_ADRESSE = 'web/vendor/pyodide'`
- `CODE = Path(__file__).resolve().parents[2]` – Der Ordner mit `opencivil/` – im Repo das Repo, im Paket eine Fassung.
- `OHNE_NUMMER = '0.0'` – Wie eine Fassung heisst, die noch keine Nummer hat: ein Paket von vor der ersten Freigabe. Jede freigegebene ist neuer.

## Braucht

- [[opencivil.fassung]]

## Gebraucht von

- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.starter]]
