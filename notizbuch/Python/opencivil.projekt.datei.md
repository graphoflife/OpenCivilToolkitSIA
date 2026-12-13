---
erzeugt: 5c6f71e22f87
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/datei.py
> eine Projektdatei auf der Platte.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/datei.py)

## VERANTWORTUNG

Wie eine Mappe in ihrer Datei steht ([[opencivil.projekt.datei#als_text|als_text]], so auch jedes andere
Objekt, das das Programm schreibt), wie sie geschrieben
wird, ohne dass ein Abbruch die alte zerstoert ([[opencivil.projekt.datei#schreiben|schreiben]]), und dass
eine Datei einer anderen Datenfassung vorher beiseitegelegt wird
([[opencivil.projekt.datei#sichern|sichern]], [[opencivil.projekt.datei#beiseitelegen|beiseitelegen]]). Fuer den Zugang ueber MCP
([[opencivil.mcp.sitzung]]) und das Programm: seinen Arbeitsstand
([[opencivil.programm.arbeitsstand]]) und was es in fremde Dateien
eintraegt ([[opencivil.programm.einrichtung]]).

Was nicht geht, sagt ein [[opencivil.projekt.datei#DateiFehler|DateiFehler]], in einem Satz fuer den
Benutzer.

## Inhalt

### DateiFehler

```python
class DateiFehler(Exception)
```

Eine Datei laesst sich nicht schreiben oder nicht sichern – ein Satz, der so zurueckgeht.

### als_text

```python
def als_text(daten: Mapping[str, Any]) -> str
```

Ein Objekt, wie es in seiner Datei steht – eine Mappe
(`Mappe.als_dict()`), was sich das Programm merkt
([[opencivil.programm.merken|merken]]), die Einstellungen von Claude:
eingerueckt, damit es sich lesen und in einer Versionsverwaltung
vergleichen laesst, Umlaute wie sie sind, am Schluss ein Zeilenende.

### sichern

```python
def sichern(ziel: Path, *, alles: bool=False) -> Optional[Path]
```

Legt eine Projektdatei einer aelteren Datenfassung beiseite, bevor sie
ueberschrieben wird: «Halle.json» bleibt als «Halle (Datenfassung 0).json»
– eine aeltere Fassung des Werkzeugs oeffnet sie noch. Steht dort schon
eine andere Sicherung, bleibt auch sie: die neue heisst dann «Halle
(Datenfassung 0) 2.json». `None`, wo nichts zu sichern ist – keine
Datei, kein JSON-Objekt, schon die Datenfassung von heute. Eine Datei
einer neueren Datenfassung – oder mit einer, die es nicht gibt –
ueberschreibt diese Fassung nicht, wie sie sie auch nicht oeffnet
([[opencivil.projekt.datenfassung#datenfassung_von|datenfassung_von]]).

Mit `alles` weist es nichts ab und laesst nichts weg: jede Datei, die
nicht in der Datenfassung von heute dasteht, bleibt daneben – auch eine
neuere, als «Halle (Datenfassung 2).json», und eine, die keine
Projektdatei ist, als «Halle (unlesbar).json». Fuer eine Datei, die
niemand ausdruecklich ueberschreibt: den Arbeitsstand des Programms.

### beiseitelegen

```python
def beiseitelegen(ziel: Path, inhalt: bytes, bezeichnung: str) -> Path
```

Legt `ziel` mit seinem `inhalt` daneben, als «Halle (bezeichnung).json»;
steht dort schon eine andere Kopie, als «Halle (bezeichnung) 2.json» und so
fort. Eine gleiche wird nicht verdoppelt: dann ist sie die Sicherung. Gibt
die Sicherung zurueck; laesst sie sich nicht anlegen, sagt es ein
[[opencivil.projekt.datei#DateiFehler|DateiFehler]] – dann darf auch nichts geschrieben werden.

### _bezeichnung

```python
def _bezeichnung(ziel: Path, inhalt: bytes, alles: bool) -> Optional[str]
```

Was in der Klammer der Sicherung von `inhalt` steht – `None`, wo keine noetig ist.

### schreiben

```python
def schreiben(ziel: Path, text: str) -> None
```

Schreibt `text` nach `ziel`, als UTF-8: erst ganz daneben, dann an
seinen Ort. Bricht etwas ab, bleibt die alte Datei heil. Die neue hat die
Rechte der alten, von Anfang an: was nur ihr Besitzer lesen durfte – in
den Einstellungen von Claude etwa ein Schluessel –, liest auch danach
kein anderer.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.datenfassung]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.mcp.sitzung]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.arbeitsstand]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.merken]]
- [[opencivil.projekt.projekt]]
