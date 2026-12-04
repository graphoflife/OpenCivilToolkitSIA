Das Werkzeug gibt es auf drei Wegen:

- **Im Browser** rechnet es ohne Installation, auf jedem System.
- **Als Programm** läuft es auf dem eigenen Rechner in einem eigenen Fenster
  und rechnet auch für eine KI über MCP ([[KI-Agenten]]): für Linux, Windows
  und macOS.
- **Aus dem Quellcode** läuft es überall, wo Python 3.11 oder neuer ist.

Die Programme liegen auf der Seite der Freigaben, je Fassung mit dem, was sie
neu bringt: <https://github.com/graphoflife/OpenCivilToolkitSIA/releases>.
Steht dort noch keine Fassung, ist noch keine freigegeben – bis dahin geht es
im Browser oder aus dem Quellcode.

## Im Browser

Auf jedem System, ohne Installation:
<https://graphoflife.github.io/OpenCivilToolkitSIA/>. Der erste Aufruf lädt
einmal das Python, mit dem die Seite rechnet; danach liegt alles im Speicher
des Browsers, und die Seite geht auch ohne Netz auf.

Mit eigenem Fenster und im Menü der Programme: in Chrome oder Edge über das
Zeichen am rechten Ende der Adresszeile installieren, in Safari mit «Zum Dock
hinzufügen».

Der Arbeitsstand liegt dann im Speicher des Browsers: wer dessen Daten
löscht, löscht ihn mit. «Speichern» legt ihn als Datei ab. Für eine KI über
MCP braucht es das Programm oder den Quellcode.

<!-- Die Abschnitte «Linux», «Windows» und «macOS» sind zugleich das LIESMICH
ihres Pakets, je mit dem Abschnitt «Auf jedem System» dahinter
(werkzeug/liesmich.py). Darin darum nur, was als Text bleibt: Absätze,
Listen, Überschriften ###, Codeblöcke, **fett**, `Code` und <Adressen> –
ein Link ins Notizbuch hält den Bau des Pakets an. -->

## Linux

Das Programm für Linux auf Rechnern mit Intel- oder AMD-Prozessor (x86-64).
Es bringt mit, was es braucht, auch Python: installiert sein muss nichts,
und Administratorrechte braucht es keine.

### Herunterladen und auspacken

Von <https://github.com/graphoflife/OpenCivilToolkitSIA/releases>, bei der
neuesten Fassung, «OpenCivil-Linux.tar.gz» und «SHA256SUMS» in denselben
Ordner laden. Ob das Paket unversehrt angekommen ist, sagt dieser Befehl in
einem Terminal in diesem Ordner:

```bash
sha256sum -c SHA256SUMS --ignore-missing
```

«OpenCivil-Linux.tar.gz: OK» heisst, es stimmt. Dann auspacken – im
Dateimanager mit der rechten Maustaste und «Hier entpacken», oder:

```bash
tar -xzf OpenCivil-Linux.tar.gz
```

Es entsteht der Ordner «OpenCivil». Ihn dorthin legen, wo er bleiben soll,
etwa in den Benutzerordner.

### Starten

Im Ordner «OpenCivil» ein Terminal öffnen und `./OpenCivil` eingeben – oder
im Dateimanager mit der rechten Maustaste auf «OpenCivil» und «Als Programm
ausführen». Ein Doppelklick öffnet die Datei in vielen Dateimanagern nur als
Text.

Das Programm öffnet sich in einem eigenen Fenster, mit Chrome, Chromium, Edge
oder Brave, sonst im Standardbrowser. Ist das letzte Fenster zu, endet es
nach einigen Sekunden.

Beim ersten Start fragt es, ob es sich ins Menü der Programme eintragen und
mit Claude Desktop verbinden soll, und wie neue Fassungen kommen sollen.
Danach startet man es aus dem Menü. Ändern lässt sich alles in den
Einstellungen, beim Zahnrad oben rechts. Wird der Ordner verschoben, zieht
das Programm seine Einträge nach, sobald es einmal mit `./OpenCivil` aus dem
neuen Ort gestartet ist.

### Mit Claude

Der Zugang für MCP ist «opencivil-mcp» im Ordner «OpenCivil». In Claude
Desktop trägt ihn das Programm selbst ein, auf Wunsch: in die Einstellungen
von Claude, nur den eigenen Eintrag, die alte Datei daneben gesichert. Danach
Claude Desktop ganz beenden und neu starten.

Für Claude Code steht die Zeile in den Einstellungen des Programms, zum
Kopieren, mit dem Pfad des Ordners:

```bash
claude mcp add --scope user opencivil -- /Pfad/zu/OpenCivil/opencivil-mcp
```

### Entfernen

1. In den Einstellungen, beim Zahnrad oben rechts, «Im Menü der Programme»
   und «Mit Claude Desktop» auf «nein» stellen.
2. Das Programm schliessen und den Ordner «OpenCivil» löschen.

Die Arbeit in «Dokumente/OpenCivil» bleibt. Was das Programm sonst angelegt
hat, darf weg: `~/.config/OpenCivil` und `~/.local/state/OpenCivil`. Aus
Claude Code trägt `claude mcp remove opencivil` den Zugang aus.

## Windows

Das Programm für Windows 10 und 11 auf Rechnern mit Intel- oder
AMD-Prozessor (x64). Es bringt mit, was es braucht, auch Python: installiert
sein muss nichts, und Administratorrechte braucht es keine.

### Herunterladen und auspacken

Von <https://github.com/graphoflife/OpenCivilToolkitSIA/releases>, bei der
neuesten Fassung, «OpenCivil-Windows.zip» laden. Ob das Paket unversehrt
angekommen ist, sagt dieser Befehl in PowerShell, im Ordner der Datei:

```powershell
Get-FileHash OpenCivil-Windows.zip
```

Die Zahl unter «Hash» muss die sein, die in «SHA256SUMS» neben
«OpenCivil-Windows.zip» steht; gross oder klein geschrieben zählt nicht.
Dann mit der rechten Maustaste auf die Datei und «Alle extrahieren …». Im
ausgepackten Ordner liegt der Ordner «OpenCivil»: ihn dorthin legen, wo er
bleiben soll, etwa in den Benutzerordner.

### Starten

Im Ordner «OpenCivil» doppelt auf «OpenCivil.cmd» klicken. Beim ersten Mal
warnt Windows, denn das Programm ist nicht signiert:

- Heisst es «Der Computer wurde durch Windows geschützt», auf «Weitere
  Informationen» klicken, dann auf «Trotzdem ausführen».
- Fragt es «Möchten Sie diese Datei ausführen?», auf «Ausführen».

Danach fragt Windows nicht mehr: beim ersten Start nimmt das Programm seinem
Ordner die Markierung «aus dem Internet».

Ein Fenster der Konsole zeigt, was das Programm meldet; es bleibt offen,
solange das Programm läuft. Das Programm selbst öffnet sich in einem eigenen
Fenster, mit Chrome, Edge oder Brave – Edge bringt Windows mit. Ist das
letzte Fenster zu, endet es nach einigen Sekunden.

Beim ersten Start fragt es, ob es sich ins Startmenü eintragen und mit
Claude Desktop verbinden soll, und wie neue Fassungen kommen sollen. Danach
startet man es aus dem Startmenü, ohne Konsole. Ändern lässt sich alles in
den Einstellungen, beim Zahnrad oben rechts. Wird der Ordner verschoben,
zieht das Programm seine Einträge nach, sobald es einmal mit «OpenCivil.cmd»
aus dem neuen Ort gestartet ist.

### Mit Claude

In Claude Desktop trägt das Programm den Zugang für MCP selbst ein, auf
Wunsch: in die Einstellungen von Claude, nur den eigenen Eintrag, die alte
Datei daneben gesichert. Danach Claude Desktop ganz beenden – auch sein
Zeichen rechts in der Taskleiste – und neu starten.

Für Claude Code steht die Zeile in den Einstellungen des Programms, zum
Kopieren, mit dem Pfad des Ordners. Sie gehört in die Eingabeaufforderung
(cmd), nicht in PowerShell:

```bat
claude mcp add --scope user opencivil -- C:\Pfad\zu\OpenCivil\python\python.exe -I -X utf8 C:\Pfad\zu\OpenCivil\start.py opencivil.mcp
```

Andere Programme starten den Zugang mit «opencivil-mcp.cmd» im Ordner
«OpenCivil».

### Entfernen

1. In den Einstellungen, beim Zahnrad oben rechts, «Im Startmenü» und «Mit
   Claude Desktop» auf «nein» stellen.
2. Das Programm schliessen und den Ordner «OpenCivil» löschen.

Die Arbeit in «Dokumente\OpenCivil» bleibt. Was das Programm sonst angelegt
hat, darf weg: `%APPDATA%\OpenCivil` und `%LOCALAPPDATA%\OpenCivil`. Aus
Claude Code trägt `claude mcp remove opencivil` den Zugang aus.

## macOS

Das Programm für macOS 11 oder neuer, auf Macs mit Intel-Prozessor auch für
macOS 10.15: «OpenCivil-Mac.zip» für Macs mit Apple-Chip (M1 und neuer),
«OpenCivil-Mac-Intel.zip» für Macs mit Intel-Prozessor. Welcher Chip im Mac
steckt, sagt im Apple-Menü «Über diesen Mac». Das Programm bringt mit, was es
braucht, auch Python: installiert sein muss nichts, und Administratorrechte
braucht es keine.

### Herunterladen und auspacken

Von <https://github.com/graphoflife/OpenCivilToolkitSIA/releases>, bei der
neuesten Fassung, das Paket für den eigenen Mac laden. Ob es unversehrt
angekommen ist, sagt dieser Befehl im Terminal, im Ordner der Datei:

```bash
shasum -a 256 OpenCivil-Mac.zip
```

Die Zahl muss die sein, die in «SHA256SUMS» neben dem Paket steht; für Macs
mit Intel-Prozessor heisst es «OpenCivil-Mac-Intel.zip». Hat Safari das
Paket schon selbst ausgepackt, ist die Datei weg und lässt sich nicht mehr
prüfen. Sonst packt ein Doppelklick auf die Datei es aus. Es entsteht der
Ordner «OpenCivil»: ihn dorthin legen, wo er bleiben soll, etwa in den
Benutzerordner.

### Starten

Im Ordner «OpenCivil» doppelt auf «OpenCivil.command» klicken. Beim ersten
Mal hält macOS es an, denn das Programm ist nicht signiert: Apple könne
nicht überprüfen, ob es frei von Schadsoftware sei. Dann:

1. Auf «Fertig» klicken.
2. In den Systemeinstellungen «Datenschutz & Sicherheit» öffnen, ganz nach
   unten blättern und bei «OpenCivil.command» auf «Dennoch öffnen» klicken,
   mit dem Passwort oder Touch ID bestätigen.
3. Fragt macOS beim nächsten Doppelklick noch einmal, «Öffnen» wählen.

Auf macOS 14 und älter geht es kürzer: mit gedrückter ctrl-Taste auf
«OpenCivil.command» klicken, «Öffnen» wählen und noch einmal «Öffnen».

Ein Fenster des Terminals zeigt, was das Programm meldet; es bleibt offen,
solange das Programm läuft. Beim ersten Start nimmt das Programm seinem
Ordner die Quarantäne, mit der macOS alles Geladene markiert: danach fragt
macOS nicht mehr. Das Programm selbst öffnet sich in einem eigenen Fenster,
mit Chrome, Edge oder Brave, sonst im Standardbrowser. Ist das letzte
Fenster zu, endet es nach einigen Sekunden.

Beim ersten Start fragt es, ob es sich in den Ordner Programme eintragen und
mit Claude Desktop verbinden soll, und wie neue Fassungen kommen sollen.
Danach startet man es aus dem Launchpad oder mit Spotlight, ohne Terminal.
Ändern lässt sich alles in den Einstellungen, beim Zahnrad oben rechts. Wird
der Ordner verschoben, zieht das Programm seine Einträge nach, sobald es
einmal mit «OpenCivil.command» aus dem neuen Ort gestartet ist.

### Mit Claude

Der Zugang für MCP ist «opencivil-mcp» im Ordner «OpenCivil». In Claude
Desktop trägt ihn das Programm selbst ein, auf Wunsch: in die Einstellungen
von Claude, nur den eigenen Eintrag, die alte Datei daneben gesichert. Danach
Claude Desktop ganz beenden, mit cmd-Q, und neu starten.

Für Claude Code steht die Zeile in den Einstellungen des Programms, zum
Kopieren, mit dem Pfad des Ordners:

```bash
claude mcp add --scope user opencivil -- /Pfad/zu/OpenCivil/opencivil-mcp
```

### Entfernen

1. In den Einstellungen, beim Zahnrad oben rechts, «Im Ordner Programme» und
   «Mit Claude Desktop» auf «nein» stellen.
2. Das Programm schliessen und den Ordner «OpenCivil» löschen.

Die Arbeit in «Dokumente/OpenCivil» bleibt. Was das Programm sonst angelegt
hat, darf weg: `~/Library/Application Support/OpenCivil`. Aus Claude Code
trägt `claude mcp remove opencivil` den Zugang aus.

## Auf jedem System

### Neue Fassungen

Ob das Programm neue Fassungen von GitHub holt, steht in den Einstellungen
unter «Updates»: automatisch, nur melden oder aus – zu Beginn «nur melden».
Ausser bei «aus» fragt es beim Start, höchstens einmal am Tag; «Jetzt
prüfen» fragt sofort. An GitHub geht nur diese Frage, keine Projektdaten.
Eine neue Fassung läuft ab dem nächsten Start: alle Fenster des Programms
schliessen und es wieder öffnen. Die vorige bleibt bis zum nächsten Update,
und die Einstellungen wählen sie wieder.

Braucht eine Fassung ein neueres Python, sagt es das Programm: dann das
ganze Paket neu laden, das Programm und Claude Desktop schliessen, den
Ordner «OpenCivil» löschen und das neue Paket an dieselbe Stelle auspacken.
Die Arbeit liegt nicht darin, und die Einträge im Menü und in Claude zeigen
weiter auf das Programm.

### Wo die Arbeit liegt

Der Arbeitsstand liegt in «Dokumente/OpenCivil/Arbeitsstand.json», einer
gewöhnlichen Projektdatei; «Speichern» und «Öffnen» bleiben, wie sie sind.
Ein Bericht kommt nach «Dokumente/OpenCivil/Berichte» – als PDF, wenn auf dem
Rechner LaTeX ist (tectonic, latexmk oder pdflatex, etwa aus TeX Live oder
MiKTeX), sonst als `.tex`.

Aus dem Menü gestartet, schreibt das Programm, was es meldet, in eine Datei:
unter Linux `~/.local/state/OpenCivil/protokoll.txt`, unter Windows
`%LOCALAPPDATA%\OpenCivil\protokoll.txt`, auf dem Mac
`~/Library/Application Support/OpenCivil/protokoll.txt`. Startet es nicht,
steht dort, warum.

## Aus dem Quellcode

Auf jedem System mit Python 3.11 oder neuer, sonst braucht es nichts – kein
weiteres Paket. Der Quellcode ist der neueste Stand, auch was noch nicht
freigegeben ist. Unter Windows heisst der Befehl `python` statt `python3`,
hier und in allen folgenden Zeilen.

Zuerst Python prüfen, mit `python3 --version`. Dann den Code holen – mit Git,
oder auf GitHub über «Code» und «Download ZIP»:

```bash
git clone https://github.com/graphoflife/OpenCivilToolkitSIA.git
```

Im Ordner des Codes starten:

```bash
python3 start_ui.py
```

Die Seite öffnet sich im Browser, unter <http://127.0.0.1:8080>; `Ctrl+C` im
Terminal beendet sie. Es geht auch `python3 -m opencivil.programm`: wie das
Programm, mit eigenem Fenster und dem Arbeitsstand in den Dokumenten, aber
ohne Eintrag im Menü.

Claude Code findet das Werkzeug im Ordner des Codes von selbst; für Claude
Desktop und andere Programme: [[KI-Agenten]].
