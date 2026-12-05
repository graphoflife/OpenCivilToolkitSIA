---
erzeugt: 20ee13610cc3
art: modul
tags: [modul]
---
> [!abstract] opencivil/fassung.py
> welche Fassung des Werkzeugs das ist, und was jede neu bringt.
> Paket [[opencivil]] · [Quelltext](../../opencivil/fassung.py)

## VERANTWORTUNG

Die Nummer der Fassung steht hier und nur hier (Plan vom 2026-12-04,
Schritt 2): «1.0», «1.1», eine reine Korrektur «1.0.1». Sie nennt die
zuletzt freigegebene Fassung. Gesetzt wird sie im Commit einer Freigabe,
und bis zur nächsten bleibt sie stehen – was dazwischen auf `main`
dazukommt, ist noch keine Fassung. Vor der ersten Freigabe ist sie `None`.

Die Brücke ([[opencivil.web.bruecke]]) schreibt sie in `web/index.html`,
für «Über» und die Einstellungen; der MCP-Zugang nennt sie in
`initialize`. Die Datenfassung, die Form gespeicherter Dateien, ist eine
eigene Zahl ([[opencivil.projekt.datenfassung]]): sie steigt mit jeder
Änderung dieser Form, auch zwischen zwei Freigaben.


## DIE MARKE

Eine Freigabe trägt im Repo eine Marke mit drei Zahlen: die Fassung «1.1»
heisst `v1.1.0`, «1.0.1» heisst `v1.0.1` ([[opencivil.fassung#marke|marke]],
[[opencivil.fassung#aus_marke|aus_marke]]). Eine solche Marke löst auf GitHub den Ablauf
«Freigabe» aus (`.github/workflows/freigabe.yml`); er prüft, dass sie
zur Nummer hier passt. Wie man freigibt, steht im Notizbuch,
`Notizen/Arbeitsweise.md`, «Fassung freigeben».


## WAS NEU IST

Je Fassung eine Datei `fassungen/<Nummer>.md` ([[opencivil.fassung#Konstanten|ORDNER]]), in vier
Sprachen: auf GitHub steht sie wörtlich als Text der Freigabe, die Seite
zeigt den Abschnitt ihrer Sprache. Ihre Form ist darum streng
([[opencivil.fassung#neu_lesen|neu_lesen]]).

## Inhalt

### zahlen

```python
def zahlen(fassung: str) -> Tuple[int, int, int]
```

«1.1» -> (1, 1, 0), «1.0.1» -> (1, 0, 1): so lassen sich zwei Fassungen vergleichen.

### marke

```python
def marke(fassung: str) -> str
```

Die Marke einer Freigabe im Repo: «1.1» -> `v1.1.0`.

### aus_marke

```python
def aus_marke(name: str) -> str
```

Die Fassung zu einer Marke: `v1.1.0` -> «1.1», `v1.0.1` -> «1.0.1».

### neu_datei

```python
def neu_datei(fassung: str) -> Path
```

Die Datei, die sagt, was eine Fassung neu bringt.

### neu_lesen

```python
def neu_lesen(text: str) -> Dict[str, Tuple[str, ...]]
```

Was eine Fassung neu bringt, aus ihrer Datei: Sprache -> Sätze.

Je Sprache ein Abschnitt, «## Deutsch», «## English», «## Français»,
«## Italiano», in dieser Reihenfolge ([[opencivil.fassung#Konstanten|SPRACHEN]]); darin je Satz
eine Zeile «- …», mindestens eine. Ein Satz bleibt auf seiner Zeile:
GitHub machte aus einem Umbruch darin einen Umbruch im Text. Und er ist
reiner Text: was GitHub als Markdown deutet ([[opencivil.fassung#Konstanten|_MARKDOWN]]), stünde
dort anders als auf der Seite. Leere Zeilen zählen nicht. Alles andere
bricht ab, mit der Zeile, an der es liegt – was hier nicht aufgeht,
käme verstümmelt an.

### neu_text

```python
def neu_text(fassung: str) -> str
```

Die Datei aus [[opencivil.fassung#neu_datei|neu_datei]] als Text, so wie sie auf GitHub der Text
der Freigabe wird – geprüft mit [[opencivil.fassung#neu_lesen|neu_lesen]]. Ein BOM am Anfang,
das manche Editoren schreiben, fällt weg.

### neu

```python
def neu(fassung: str) -> Dict[str, Tuple[str, ...]]
```

Was die Fassung neu bringt, je Sprache – aus [[opencivil.fassung#neu_text|neu_text]].


## Konstanten

- `FASSUNG = '1.0'` – Die zuletzt freigegebene Fassung – `None` vor der ersten.
- `REPO = 'https://github.com/graphoflife/OpenCivilToolkitSIA'` – Wo das Werkzeug liegt, und seine Freigaben mit allem zum Herunterladen.
- `FREIGABEN = f'{REPO}/releases'`
- `ORDNER = Path(__file__).resolve().parents[1] / 'fassungen'` – Was jede Fassung neu bringt: `fassungen/1.1.md` und so fort.
- `SPRACHEN = {'de': 'Deutsch', 'en': 'English', 'fr': 'Français', 'it': 'Italiano'}` – Die Sprachen, je in ihren eigenen Worten, in der Reihenfolge der Abschnitte von «Was ist neu». Mit dem Gerüst der Sprachen (Plan vom 2026-12-04, Schritt 6) zieht die Liste dorthin.
- `_ZAHL = '(0|[1-9][0-9]*)'`
- `_NUMMER = re.compile(f'{_ZAHL}\\.{_ZAHL}(?:\\.([1-9][0-9]*))?')`
- `_MARKE = re.compile(f'v{_ZAHL}\\.{_ZAHL}\\.{_ZAHL}')`
- `_MARKDOWN = re.compile('[\\\\`*~\\[\\]<>@#$&]|(?<!\\w)_|_(?!\\w)')` – Was GitHub in einem Satz anders zeigt als die Seite: Markdown und HTML, Erwähnungen («@name»), Verweise («#12»), Formeln («\$»), Zeichen wie «&lt;» – und «_» am Rand eines Wortes, das betont. Innerhalb eines Zeichens wie «a_min» bleibt «_», wie es ist.
- `_UNSICHTBAR = ('Cc', 'Cf', 'Zl', 'Zp')` – Was man nicht sieht: Steuer- und Formatzeichen, Trenner von Zeilen und Absätzen.

## Gebraucht von

- [[opencivil.mcp.server]]
- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.freigaben]]
- [[opencivil.programm.paketordner]]
- [[opencivil.web.bruecke]]
