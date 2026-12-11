---
erzeugt: 742e2d994a4c
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/klartext.py
> eine Formel als lesbarer Text, wo niemand Formeln setzt.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/klartext.py)

## VERANTWORTUNG

Die Konsole setzt keine Formeln. In ihrem Bericht steht darum der Quelltext,
mit Absicht: man soll ihn lesen, pruefen und weiterverwenden koennen
([[opencivil.bericht.konsole]]). Die Zusammenfassung aber liest man auf
einen Blick, auch in der App «Python» – dort hiesse ein Widerstand sonst
`M_{Rd,x} = 87.8\,\mathrm{kNm}`. [[opencivil.core.klartext#klartext|klartext]] schreibt ihn als
«M_Rd,x = 87.8 kNm».


## NUR WAS ES KENNT

Uebersetzt wird, was in den Tabellen und Angaben einer Zusammenfassung
vorkommt: Griechisch, Einheiten, Indizes, Abstaende, ein Bruch. Ein Befehl,
der hier nicht steht, laesst die ganze Formel, wie sie ist – halb
uebersetzt waere sie schlechter zu lesen als der Quelltext.

## Inhalt

### _Unbekannt

```python
class _Unbekannt(Exception)
```

Ein Befehl, den [[opencivil.core.klartext#klartext|klartext]] nicht kennt.

### klartext

```python
def klartext(latex: str) -> Optional[str]
```

Die Formel `latex` als lesbarer Text – `None`, wo sie einen Befehl
traegt, den es hier nicht gibt. Zeilen einer `aligned`-Umgebung bleiben
Zeilen; die Luft zwischen zwei Angaben (`\qquad`) wird drei
Leerzeichen, jeder andere Leerraum eines.

### _gruppe

```python
def _gruppe(s: str, i: int, ende: str) -> Tuple[str, int]
```

Text bis zum Ende der Gruppe – `}` oder das Ende der Formel – und wo es weitergeht.

### _argument

```python
def _argument(s: str, i: int) -> Tuple[str, int]
```

Das Argument hinter einem Befehl oder einem Index: eine Gruppe, ein Befehl, ein Zeichen.

### _befehl

```python
def _befehl(s: str, i: int) -> Tuple[str, int]
```

Ein Befehl ab `s[i]` (dem Rueckstrich) als Text, mit seinen Argumenten.

### _klammer

```python
def _klammer(text: str) -> str
```

Ein Teil eines Bruchs, in Klammern, wo er mehr ist als ein Zeichen mit Index.

### _hoch

```python
def _hoch(text: str) -> str
```

Ein Exponent: hochgestellt, wo es jedes Zeichen hochgestellt gibt, sonst mit `^`.


## Konstanten

- `_ZEICHEN = {**dict(zip('alpha beta gamma delta epsilon varepsilon zeta eta theta…` – Was ein Befehl als Text ist: Griechisch, Zeichen, Abstaende.
- `_LUFT = '\x00'` – Ein Abstand, der einer bleibt: die Luft zwischen zwei Angaben einer Zeile.
- `_ABSTAENDE = {'quad': _LUFT, 'qquad': _LUFT, ',': ' ', ';': ' ', ':': ' ', '!': ''…` – Was ein Abstand ist – jeder andere Leerraum wird ein Leerzeichen.
- `_TEXT = ('text', 'mathrm', 'textrm', 'operatorname', 'mathit', 'mathbf', 'mat…` – Befehle, deren Argument Text ist: `\mathrm{kNm}` ist «kNm».
- `_AKZENTE = {'ddot': '̈', 'bar': '̄', 'hat': '̂', 'tilde': '̃', 'dot': '̇', 'vec'…` – Akzente ueber einem Zeichen, als Unicode zum Anhaengen: `\ddot{u}` ist «ü».
- `_HOCH = dict(zip('0123456789+-=()n°', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ°'))` – Hochgestellt, wo es das Zeichen hochgestellt gibt.
- `_BEFEHL = re.compile('\\\\([A-Za-z]+)|\\\\(.)')`

## Gebraucht von

- [[opencivil.bericht.konsole]]
