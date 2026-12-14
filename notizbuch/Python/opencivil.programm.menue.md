---
erzeugt: 09426fbefad2
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/menue.py
> der Eintrag des Programms im Menue, je System.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/menue.py)

## VERANTWORTUNG

Wie das Programm dort steht, wo man Programme startet ([[opencivil.programm.menue#fuer|fuer]]):

- Linux: eine Datei nach der Desktop Entry Specification unter
  `$XDG_DATA_HOME/applications` ([[opencivil.programm.menue#LinuxMenue|LinuxMenue]]);
- Windows: eine Verknuepfung im Startmenue des Benutzers, auf das Python
  des Pakets ohne Konsole ([[opencivil.programm.menue#WindowsMenue|WindowsMenue]]);
- macOS: ein kleines Programm unter `~/Applications`, das Launchpad und
  Spotlight finden ([[opencivil.programm.menue#MacMenue|MacMenue]]).

Jede Art gehoert zu einem System ([[opencivil.programm.menue#Menue|Menue.system]]): sein Ordner fuer
das Menue, sein Python, sein Zeichen. Sie sagt, auf welches Paket ihr
Eintrag zeigt ([[opencivil.programm.menue#Menue.ziel|Menue.ziel]]), schreibt ihn fuer ein Paket
([[opencivil.programm.menue#Menue.schreiben|Menue.schreiben]]) und loescht ihn ([[opencivil.programm.menue#Menue.loeschen|Menue.loeschen]]). Was
eingerichtet ist, steht im Eintrag selbst – gemerkt wird nichts. Wann
eingetragen wird, entscheidet [[opencivil.programm.einrichtung|einrichtung]].


## AUS DEM MENUE

startet das Programm ohne Terminal; was es meldet, kommt darum in sein
Protokoll (`--protokoll`).

## Inhalt

### Menue

```python
class Menue
```

Der Eintrag in `datei`. [[opencivil.programm.menue#Menue|titel]] und [[opencivil.programm.menue#Menue|wo]] sagen es dem Benutzer.

- `system: System` – Fuer welches System die Art ist, und wie ihr Eintrag im Ordner heisst, in dem das Menue des Systems sucht ([[opencivil.programm.system#System.programme|System.programme]]).
- `dateiname: str`
- `titel = T('Im Menü der Programme')` – Wie der Schalter heisst, und wo der Eintrag steht, mitten im Satz.
- `wo = T('im Menü der Programme')`

#### Menue.ziel

```python
def ziel(self) -> Optional[Path]
```

Das Paket, auf das der Eintrag zeigt – `None`, wo keiner ist oder er nicht dorthin zeigt.

#### Menue.schreiben

```python
def schreiben(self, paket: Path) -> None
```

Schreibt den Eintrag fuer das Paket in `paket`; was nicht geht, sagt ein [[opencivil.projekt.datei#DateiFehler|DateiFehler]].

#### Menue.loeschen

```python
def loeschen(self) -> None
```

### fuer

```python
def fuer(welches: System) -> Menue
```

Der Eintrag fuer das System `welches`, an seinem Ort im Benutzerordner.

### paket_aus

```python
def paket_aus(pfad: Path, relativ: str) -> Optional[Path]
```

Das Paket, in dem `pfad` unter `relativ` liegt – etwa der Starter
`OpenCivil` –, `None`, wo `pfad` nicht absolut ist oder anders
heisst. Unter Windows zaehlt Gross und klein nicht, wie im System.

### verwaist

```python
def verwaist(paket: Path) -> bool
```

Ob es das Paket in `paket` dort nicht mehr gibt.

### LinuxMenue

```python
class LinuxMenue(Menue)
```

- `system = LINUX`
- `dateiname = MENUEDATEI`

#### LinuxMenue.ziel

```python
def ziel(self) -> Optional[Path]
```

#### LinuxMenue.schreiben

```python
def schreiben(self, paket: Path) -> None
```

### desktop

```python
def desktop(paket: Path) -> str
```

Der Eintrag im Menue fuer das Paket in `paket`, nach der Desktop Entry
Specification 1.5. Mit `TryExec` blendet das Menue ihn aus, sobald
der Starter nicht mehr dort liegt.

### _desktop_wert

```python
def _desktop_wert(text: str) -> str
```

Ein Wert der Art «string»: Rueckstrich, Zeilenwechsel und Tabulator mit Escape.

### _desktop_lesen

```python
def _desktop_lesen(wert: str) -> str
```

Ein Wert der Art «string», wie er war ([[opencivil.programm.menue#_desktop_wert|_desktop_wert]]).

### _desktop_befehl

```python
def _desktop_befehl(pfad: Path) -> str
```

Ein Programm fuer «Exec»: in Anfuehrungszeichen, darin «"», «`», «\$» und
der Rueckstrich mit einem Rueckstrich davor, darueber die Escapes von
[[opencivil.programm.menue#_desktop_wert|_desktop_wert]], und «%» doppelt. Ein Pfad mit Leerzeichen,
Anfuehrungszeichen oder Prozent startet so, wie er ist.

### WindowsMenue

```python
class WindowsMenue(Menue)
```

Die Verknuepfung startet das Python des Pakets ohne Konsole, wie die
Starter es tun ([[opencivil.programm.paketordner#aufruf|aufruf]]): ein
Starter `.cmd` oeffnete eine.

- `system = WINDOWS`
- `dateiname = f'{NAME}.lnk'`
- `titel = T('Im Startmenü')`
- `wo = T('im Startmenü')`

#### WindowsMenue.ziel

```python
def ziel(self) -> Optional[Path]
```

#### WindowsMenue.schreiben

```python
def schreiben(self, paket: Path) -> None
```

### MacMenue

```python
class MacMenue(Menue)
```

Ein Programm mit einem Skript statt einer Binaerdatei: es ruft den
Starter des Pakets. Es entsteht hier, auf dem Rechner, und traegt darum
keine Quarantaene – macOS startet es ohne Rueckfrage. Ohne Symbol im
Dock (`LSUIElement`): das Fenster ist das des Browsers.

- `system = MAC`
- `dateiname = f'{NAME}.app'`
- `titel = T('Im Ordner Programme')`
- `wo = T('im Ordner Programme')`

#### MacMenue.skript

```python
@property
def skript(self) -> Path
```

#### MacMenue.ziel

```python
def ziel(self) -> Optional[Path]
```

#### MacMenue.schreiben

```python
def schreiben(self, paket: Path) -> None
```

#### MacMenue.loeschen

```python
def loeschen(self) -> None
```

### _info

```python
def _info(zeichen: str) -> dict
```

Was macOS ueber das Programm wissen muss (Info.plist). Eine Fassung nennt
es nicht: der Eintrag startet das Paket, und das startet nach einem
Update eine neuere, ohne dass der Eintrag neu geschrieben wird – welche
laeuft, sagt die Seite unter «Über».


## Konstanten

- `KENNUNG = 'io.github.graphoflife.OpenCivilToolkitSIA'` – Die Datei des Eintrags unter Linux, unter `$XDG_DATA_HOME/applications`: mit der Adresse des Repos davor, wie die Desktop Entry Specification es empfiehlt – so heisst keine andere. Auf dem Mac heisst das Programm so.
- `MENUEDATEI = f'{KENNUNG}.desktop'`
- `GATTUNG = 'Tragwerksnachweise nach SIA'` – Was der Eintrag ueber das Programm sagt.
- `BESCHREIBUNG = 'Bemessung nach SIA 262 und SIA 267, jede Rechnung mit ihrer Herleitu…`
- `ARTEN = (LinuxMenue, WindowsMenue, MacMenue)` – Die Arten, je System eine.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.programm]]
- [[opencivil.programm.paketordner]]
- [[opencivil.programm.system]]
- [[opencivil.programm.windows]]
- [[opencivil.projekt.datei]]

## Gebraucht von

- [[opencivil.programm.einrichtung]]
