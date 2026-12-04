---
erzeugt: 3f6c8eb4a710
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
  start.py                   was die Starter aufrufen (:data:`START`): waehlt die Fassung
  OpenCivil, opencivil-mcp   die Starter unter Linux und macOS (:data:`STARTER`, :data:`MCP_STARTER`)
  OpenCivil.command          ... auf dem Mac der fuer den Doppelklick im Finder
  OpenCivil.cmd, opencivil-mcp.cmd   ... unter Windows
  OpenCivil.svg              das Zeichen im Menue -- .ico unter Windows, .icns auf dem Mac (:data:`ZEICHEN`)
  paket.json                 was das Paket mitbringt (:data:`MITGEBRACHT`)
  python/                    das Python des Pakets (:data:`PYTHON`)
  pyodide/                   Pyodide, fuer die App «Python» im Browser
  programm/
    1.0/                     je Fassung das Programm: opencivil/, web/ ...
      fassung.json           was diese Fassung braucht (:data:`BRAUCHT`)
    1.2/                     ... eine geholte
    aktuell                  welche startet (:data:`AKTUELL`)
    .sperre-1.2              wer sie laufen laesst, sperrt das (:func:`sperrdatei`)
```

Python und Pyodide kommen nur mit dem ganzen Paket, ein Update bringt nur
eine Fassung des Programms (Benutzer, 2026-12-04): knapp 7 statt 20 MB. Was
eine Fassung braucht, steht in ihrem `fassung.json`; was das Paket
mitbringt, in `paket.json` daneben – passt beides nicht, braucht es das
ganze Paket neu. Das Programm ist auf jedem System dasselbe.


## WELCHE FASSUNG STARTET

die in `programm/aktuell`, sonst die neueste ([[opencivil.programm.paketordner#aktuelle|aktuelle]]). Das
entscheidet `start.py`, bevor es eine Fassung startet – es liegt
ausserhalb jeder Fassung und kommt nur mit dem ganzen Paket. Seine Regel
steht darum zweimal, dort und hier, und `tests/test_paketordner.py` haelt
beide gleich: was hier steht, muss jedes `start.py` verstehen, das schon
ausgepackt irgendwo liegt.


## WAS LAEUFT

`start.py` haelt, solange eine Fassung laeuft, eine geteilte Sperre auf
ihre Sperrdatei ([[opencivil.programm.paketordner#sperrdatei|sperrdatei]]; wie unter Windows, sagt
[[opencivil.programm.sperre|sperre]]). Geloescht wird eine Fassung nur mit
[[opencivil.programm.paketordner#weglegen|weglegen]], und nur, wenn niemand sie haelt: ein Prozess, der laeuft,
laedt seine Module erst, wenn er sie braucht, und faende sie sonst nicht
mehr – Claude Desktop haelt den Zugang fuer MCP tagelang offen. Die
Sperrdatei liegt neben der Fassung und nicht in ihr: unter Windows liesse
sich ein Ordner nicht umbenennen, in dem eine Datei offen ist.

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
und neben diesem liegt [[opencivil.programm.paketordner#Konstanten|START]].

### aufruf

```python
def aufruf(paket: PurePath, modul: str, python: str) -> List[str]
```

Wie die Starter `modul` aus dem Paket in `paket` starten: mit dem
Python unter `python` ([[opencivil.programm.paketordner#Konstanten|PYTHON]], [[opencivil.programm.paketordner#Konstanten|PYTHON_OHNE_KONSOLE]]),
abgeschirmt, und [[opencivil.programm.paketordner#Konstanten|START]]. Unter Windows startet so das Menue das
Programm und Claude den Zugang fuer MCP.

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

### sperrdatei

```python
def sperrdatei(ordner: Path) -> Path
```

Die Datei, die `start.py` gesperrt haelt, solange die Fassung in `ordner` laeuft.

### weglegen

```python
def weglegen(ordner: Path) -> bool
```

Loescht die Fassung in `ordner` – nur, wenn kein Prozess sie laufen
laesst, also niemand die geteilte Sperre von `start.py` haelt. Unter
der eigenen bekommt sie zuerst einen Namen, der keine Fassung ist: ein
`start.py`, das eben nach ihr greift, findet sie danach nicht mehr
und waehlt neu. Gibt zurueck, ob sie weg ist.

### umbenennen

```python
def umbenennen(alt: Path, neu: Path) -> None
```

Benennt `alt` in `neu` um. Unter Windows haelt ein Virenscanner
eine Datei, die eben erst entstanden ist, oft noch einen Augenblick
offen, und solange geht es nicht: dort versucht es es
[[opencivil.programm.paketordner#Konstanten|UMBENENNEN_S]] lang.

### _nummer

```python
def _nummer(name: str) -> Optional[tuple]
```

Die Zahlen einer Fassung, wenn `name` eine ist – sonst `None`.


## Konstanten

- `ZIP = 'OpenCivil-Programm.zip'` – Was eine Freigabe zum Holen hat: das Programm als Zip – das Update – und die Pruefsummen daneben. Im Zip wie im Paket liegt alles in [[opencivil.programm.paketordner#Konstanten|OBEN]].
- `SUMMEN = 'SHA256SUMS'`
- `OBEN = 'OpenCivil'`
- `START = 'start.py'` – Was jedes Paket hat und die Starter aufrufen; daran erkennt das Programm sein Paket.
- `STARTER = 'OpenCivil'` – Die Starter unter Linux und macOS: das Programm und der Zugang fuer MCP. Unter Windows startet das Programm aus dem Menue und fuer Claude sein Python selbst ([[opencivil.programm.paketordner#aufruf|aufruf]]); die Starter dort sind fuer den Doppelklick.
- `MCP_STARTER = 'opencivil-mcp'`
- `ZEICHEN = {system.LINUX: 'OpenCivil.svg', system.WINDOWS: 'OpenCivil.ico', syst…` – Je System das Zeichen fuer das Menue, in dem Format, das das Menue liest.
- `PYTHON = {system.LINUX: 'python/bin/python3', system.WINDOWS: 'python/python.e…` – Je System, wo im Paket das Python liegt – unter Windows dazu das ohne Konsole.
- `PYTHON_OHNE_KONSOLE = 'python/pythonw.exe'`
- `PROGRAMM = 'programm'` – Der Ordner der Fassungen.
- `AKTUELL = 'aktuell'` – Die Datei unter [[opencivil.programm.paketordner#Konstanten|PROGRAMM]], die sagt, welche Fassung startet.
- `MITGEBRACHT = 'paket.json'` – Was das Paket mitbringt – `{"system", "python", "pyodide"}` –, und was eine Fassung braucht – `{"fassung", "datenfassung", "python", "pyodide"}`. `python` ist beim Paket die ganze Nummer, bei der Fassung die Hauptfassung, etwa «3.14»; `pyodide` die Marke des Ordners ([[opencivil.web.bruecke#fremdmarke|opencivil.web.bruecke.fremdmarke]]).
- `BRAUCHT = 'fassung.json'`
- `PYODIDE = 'pyodide'` – Wo Pyodide im Paket liegt, und unter welcher Adresse die Seite es sucht.
- `PYODIDE_ADRESSE = 'web/vendor/pyodide'`
- `CODE = Path(__file__).resolve().parents[2]` – Der Ordner mit `opencivil/` – im Repo das Repo, im Paket eine Fassung.
- `OHNE_NUMMER = '0.0'` – Wie eine Fassung heisst, die noch keine Nummer hat: ein Paket von vor der ersten Freigabe. Jede freigegebene ist neuer.
- `UMBENENNEN_S = 10.0` – So lange versucht es unter Windows, einen Ordner umzubenennen, den ein Virenscanner eben liest, in Sekunden.

## Braucht

- [[opencivil.fassung]]
- [[opencivil.programm.sperre]]
- [[opencivil.programm.system]]

## Gebraucht von

- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.freigaben]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.starter]]
