---
erzeugt: 8f9f57c5c941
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
eine Fassung des Programms (Benutzer, 2026-12-04): knapp 7 statt 20 MB. Was eine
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
ihren Ordner. Geloescht wird eine Fassung nur mit [[opencivil.programm.paketordner#weglegen|weglegen]], und nur,
wenn niemand sie haelt: ein Prozess, der laeuft, laedt seine Module erst,
wenn er sie braucht, und faende sie sonst nicht mehr – Claude Desktop haelt
den Zugang fuer MCP tagelang offen.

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

### weglegen

```python
def weglegen(ordner: Path) -> bool
```

Loescht die Fassung in `ordner` – nur, wenn kein Prozess sie laufen
laesst, also niemand die geteilte Sperre von `start.py` haelt. Unter
der eigenen, ausschliesslichen Sperre bekommt sie zuerst einen Namen,
der keine Fassung ist: ein `start.py`, das eben nach ihr greift, findet
sie danach nicht mehr und waehlt neu. Gibt zurueck, ob sie weg ist.

### _nummer

```python
def _nummer(name: str) -> Optional[tuple]
```

Die Zahlen einer Fassung, wenn `name` eine ist – sonst `None`.


## Konstanten

- `ZIP = 'OpenCivil-Programm.zip'` – Was eine Freigabe zum Holen hat: das Programm als Zip – das Update – und die Pruefsummen daneben. Im Zip wie im Paket liegt alles in [[opencivil.programm.paketordner#Konstanten|OBEN]].
- `SUMMEN = 'SHA256SUMS'`
- `OBEN = 'OpenCivil'`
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

- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.freigaben]]
- [[opencivil.programm.starter]]
