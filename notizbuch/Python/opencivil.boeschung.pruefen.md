---
erzeugt: 6030a821b9a2
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/pruefen.py
> was einer Böschung fehlt oder an ihrer Zeichnung nicht stimmt.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/pruefen.py)

## VERANTWORTUNG

Die Meldungen der Zeichnung, in dieser Folge:

- noch keine Schicht: grau;
- eine Linie, aus der sich nichts lesen lässt – mit nur einem Punkt,
  senkrecht, zurück laufend: rot;
- eine Linie, die nicht über die ganze Breite des Schnitts reicht: rot. Die
  Breite geben die Schichten zusammen, von der Linie, die am weitesten
  links beginnt, bis zu der, die am weitesten rechts endet; auch der
  Grundwasserspiegel und die Absenkung müssen sie ganz überspannen;
- mehr als ein Grundwasserspiegel oder mehr als eine Absenkung: rot;
- eine Absenkung ohne Grundwasserspiegel: grau – es fehlt, wovon sie
  absinkt;
- eine Absenkung, die irgendwo über dem Grundwasserspiegel liegt: rot;
- ein Boden ohne Festigkeit – drainiert ohne Reibung und ohne Kohäsion,
  undrainiert ohne Scherfestigkeit: rot, mit dem Namen des Bodens, eines
  Materials – dort ändert man ihn, oder das Verhalten der Schicht;
- mit Grundwasserspiegel eine Schicht, die gesättigt nicht schwerer ist als
  das Wasser: rot – unter dem Spiegel trüge sie nichts;
- ein Suchraster, das kein Viereck ist – mit mehr oder weniger als vier
  Ecken, mit einer einspringenden Ecke oder ohne Fläche: rot, aber nur an
  ihm; der Rest rechnet ([[opencivil.boeschung.pruefen#raster_fehler|raster_fehler]]);
- ein Gleitpolygon mit nur einem Punkt oder eines, das zurück läuft: rot,
  ebenso nur an ihm ([[opencivil.boeschung.pruefen#polygon_fehler|polygon_fehler]]);
- eine Last ohne Breite, eine Wand ohne Länge oder waagrecht, ein Anker
  ohne Länge oder mit einem Verankerungskörper, länger als er: rot, nur an
  ihnen – sie fehlen der Rechnung, der Rest rechnet ([[opencivil.boeschung.pruefen#teile_pruefen|teile_pruefen]]);
- eine Last, die über den Schnitt hinaus reicht: rot, nur an ihr – sie
  zählt, so weit dort Gelände ist;
- ein Anker, der stärker festgesetzt ist, als er trägt, gegen Gl. (60) von
  SIA 267:2013: rot, nur an ihm – er zählt mit R_k / γ_M.

Die unendlich lange Böschung hat keine Zeichnung: an ihr prüft
[[opencivil.boeschung.pruefen#hang_pruefen|hang_pruefen]] den Boden wie den einer Schicht und, grau, ob ihr
Grundwasserspiegel über der Gleitfläche liegt.

Was nur fehlt, steht grau und hält die Rechnung an; was falsch ist, rot
(Benutzer, 2026-11-19). Ein Verweis ins Leere – ein Knoten, den es nicht
gibt – meldet schon der Aufbau ([[opencivil.projekt.aufbau.boeschung]]).
Die Zeichnung prüft [[opencivil.boeschung.pruefen#zeichnung_pruefen|zeichnung_pruefen]], den Boden [[opencivil.boeschung.pruefen#boden_pruefen|boden_pruefen]]:
ein Boden ohne Festigkeit hält die Rechnung an, die Flächen der Schichten
zeigt das Bild trotzdem.

## Inhalt

### zeichnung_pruefen

```python
def zeichnung_pruefen(b: Boeschung) -> List[Meldung]
```

Was an den Linien nicht stimmt oder fehlt, siehe Dateikopf – leer, wenn sie taugen.

### _absenkung

```python
def _absenkung(vorher: Linie, nachher: Linie) -> List[Meldung]
```

Wo die Absenkung über dem Grundwasserspiegel liegt – die erste Stelle:
dazwischen sind beide gerade, also genügen ihre Punkte und Kreuzungen.

### raster_fehler

```python
def raster_fehler(r: Suchraster) -> Optional[str]
```

Was am Viereck eines Suchrasters nicht stimmt, als Satz – None, wenn es taugt.

### polygon_fehler

```python
def polygon_fehler(zug: Linie) -> Optional[str]
```

Was an einem Gleitpolygon nicht stimmt, als Satzteil hinter seinem Namen – None, wenn es taugt.

### teile_pruefen

```python
def teile_pruefen(b: Boeschung) -> Tuple[Boeschung, List[Meldung]]
```

Die Böschung ohne die Lasten, Wände und Anker, aus denen sich nichts
rechnen lässt, und die Meldungen an ihnen – dazu an jeder Last über den
Schnitt hinaus und an jedem Anker, der Gl. (60) nicht erfüllt. Siehe
Dateikopf.

### _last

```python
def _last(l: Last) -> Optional[str]
```

Was an einer Last nicht stimmt – None, wenn sie taugt.

### _wand

```python
def _wand(w: Wand) -> Optional[str]
```

Was an einer Wand nicht stimmt – None, wenn sie taugt.

### _anker

```python
def _anker(a: Anker) -> Optional[str]
```

Was an einem Anker nicht stimmt – None, wenn er taugt.

### _konvex

```python
def _konvex(ecken) -> bool
```

Ob die Ecken der Reihe nach ein Viereck mit Fläche umschliessen, alle nach einer Seite drehend.

### boden_pruefen

```python
def boden_pruefen(b: Boeschung) -> List[Meldung]
```

Jede Schicht, deren Boden nichts trägt.

### wasser_pruefen

```python
def wasser_pruefen(b: Boeschung, gamma_w: float) -> List[Meldung]
```

Mit Grundwasserspiegel jede Schicht, die gesättigt nicht schwerer ist als das Wasser.

### hang_pruefen

```python
def hang_pruefen(h: Hang, gamma_w: float) -> List[Meldung]
```

Was der unendlich langen Böschung fehlt oder an ihr nicht stimmt: ihr
Boden wie der einer Schicht – ohne Festigkeit, mit Wasser gesättigt
nicht schwerer als dieses: rot –; grau, wo der Grundwasserspiegel nicht
über der Gleitfläche liegt: das Wasser zählt dann nicht, und sie rechnet
wie trocken.

### festigkeit_pruefen

```python
def festigkeit_pruefen(boden: Boden, wer: str, elemente: Tuple[str, ...]) -> Optional[Meldung]
```

Ein Boden, der nichts trägt – None, wenn er Festigkeit hat. `wer`
beginnt den Satz, «Die Schicht S1». Anders als Grundbruch und Pfahl
hält eine Böschung auch mit Kohäsion allein.

### schwer_pruefen

```python
def schwer_pruefen(boden: Boden, gamma_w: float, schicht: Optional[str], elemente: Tuple[str, ...]) -> Optional[Meldung]
```

Ein Boden, der gesättigt nicht schwerer ist als das Wasser – None, wenn
er es ist; sonst wie oben. `schicht` ist der Name der Schicht, None
der Boden des Halbraums.

### _linie

```python
def _linie(wer: str, linie: Linie) -> Optional[Meldung]
```

Eine Linie, aus der sich keine Höhe lesen lässt – None, wenn sie taugt.

### _breite

```python
def _breite(b: Boeschung, linien: List[Tuple[str, Linie]]) -> List[Meldung]
```

Jede Linie, die nicht über die ganze Breite des Schnitts reicht.


## Konstanten

- `KEINE_SCHICHT = T('Noch keine Schicht – ihre Oberkante mit dem Werkzeug «Schicht» zei…` – Was der Zeichnung fehlt, solange sie keine Schicht hat.

## Braucht

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.boeschung.werk]]
