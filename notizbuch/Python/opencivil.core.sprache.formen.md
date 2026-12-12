---
erzeugt: 72583ac152b8
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/formen.py
> wie ein Wort mit seinem Artikel heisst,
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/formen.py)

je Sprache.


## VERANTWORTUNG

«l’armature», «de l’armature», «du béton»; «lo sforzo», «dello sforzo»,
«dell’acciaio»; «an anchor»; «einen Beton», «eine Flüssigkeit». Feste Regeln,
kein Wörterbuch: welchen Artikel ein Wort nimmt, sagen sein Geschlecht und
sein Anlaut ([[opencivil.core.sprache.formen#Wort|Wort]]). Die Wörter selbst stehen im Modul ihrer Sprache
(`WOERTER`), die Begriffe darüber im Lexikon
([[opencivil.core.sprache.lexikon]]).


## FORMEN

Eine Form heisst nach ihrem Artikel vor einem männlichen Wort, und so steht
sie in einer Vorlage: `{art:du}` gibt «du béton» und «de la maçonnerie»,
`{art:des}` «des bétons». Dazu in jeder Sprache `sg` und `pl`: das
Wort allein, in der Einzahl oder der Mehrzahl ([[opencivil.core.sprache.formen#Konstanten|NEUTRALE_FORMEN]]).
Welche Formen eine Sprache kennt, sagt [[opencivil.core.sprache.formen#Konstanten|FORMEN]]. Das Deutsche hat
keinen Genitiv: «des Betons» braucht eine Endung, die kein Wort kennt.
Das Englische nur «a»: «the» und «no» ändern sich nie und stehen in der
Vorlage selbst.


## ANLAUT

Vor einem Vokal wird ein französischer Artikel verkürzt (l’, d’), ein
englischer heisst «an», ein italienischer l’. Ob ein Wort so anlautet, liest
[[opencivil.core.sprache.formen#vokalisch|vokalisch]] aus der Schrift: auf Französisch und Italienisch zählt ein
h als stumm. Wo die Schrift täuscht, sagt es das Wort selbst
([[opencivil.core.sprache.formen#Wort|Wort.anlaut]]): «hauteur» mit h aspiré, «unit» mit einem Konsonanten.
Auf Italienisch nimmt ein Wort auf s mit Konsonant, z, x, y, gn, ps oder pn
«lo» und «uno» ([[opencivil.core.sprache.formen#lo_anlaut|lo_anlaut]]), ebenso «iato» – dort von Hand.

## Inhalt

### Wort

```python
@dataclass(frozen=True)
class Wort
```

Ein Begriff in einer Sprache.

- `einzahl: str`
- `mehrzahl: str`
- `geschlecht: str` – «m», «f» oder «n»; auf Englisch leer ([[opencivil.core.sprache.formen#Konstanten|GESCHLECHTER]]).
- `anlaut: str = ''` – Leer, wo die Schrift den Anlaut sagt ([[opencivil.core.sprache.formen#vokalisch|vokalisch]]); sonst «vokal», «konsonant» oder auf Italienisch «lo» ([[opencivil.core.sprache.formen#lo_anlaut|lo_anlaut]]).
- `quelle: str = ''` – Woher das Wort stammt; leer, solange es nicht nachgeschlagen ist.
- `unsicher: str = ''` – Warum das Wort nicht sicher ist, mit dem, was sonst in Frage kommt – leer, wo eine Quelle es nennt und keine andere widerspricht. Die Seite «Lexikon» im Notizbuch zeigt es.

### vokalisch

```python
def vokalisch(wort: Wort, sprache: str) -> bool
```

Ob `wort` mit einem Vokal anlautet: nach seiner Angabe, sonst nach der
Schrift – ein h zählt auf Französisch und Italienisch als stumm, ein y
auf Französisch als Vokal.

### lo_anlaut

```python
def lo_anlaut(wort: Wort) -> bool
```

Ob ein italienisches Wort «lo» und «uno» nimmt: s mit Konsonant, z, x, y, gn, ps, pn.

### _franzoesisch

```python
def _franzoesisch(maennlich: str, weiblich: str, vokal: Optional[str]=None, mehrzahl: bool=False) -> Form
```

Ein französischer Artikel; `vokal` vor einem Vokal, in beiden Geschlechtern.

### _italienischer_artikel

```python
def _italienischer_artikel(wort: Wort, mehrzahl: bool) -> str
```

Der bestimmte Artikel eines italienischen Worts: il, lo, l’, la, i, gli oder le.

### _italienisch

```python
def _italienisch(vorsilbe: Optional[str], mehrzahl: bool) -> Form
```

Ein italienischer bestimmter Artikel, allein oder mit einer Präposition: del, nello.

### _italienisch_unbestimmt

```python
def _italienisch_unbestimmt(stamm: str) -> Form
```

un, uno, una, un’ – und so «nessun»: nessun, nessuno, nessuna, nessun’.

### zerlegt

```python
def zerlegt(wort: Wort, form: str, sprache: str) -> Tuple[str, str]
```

`wort` in der Form `form` (klein geschrieben): der Artikel davor,
mit seinem Leerzeichen oder Apostroph, und das Wort – («de l’»,
«armature»).


## Konstanten

- `GESCHLECHTER = {'de': frozenset('mfn'), 'en': frozenset({''}), 'fr': frozenset('mf')…` – Die Geschlechter, die ein Wort je Sprache haben kann; englische Wörter haben keines.
- `GETEILTER_ARTIKEL = frozenset({'de', 'en'})` – Wo ein Artikel, den alle Teile einer Aufzählung nehmen, nur einmal steht: «kein Beton, Betonstahl oder Holz», «a slab or wall». Auf Französisch und Italienisch steht er vor jedem: «aucun béton ou aucun bois».
- `_ANLAUTE = ('', 'vokal', 'konsonant', 'lo')`
- `_VOKALE = frozenset('aeiouàâäáéèêëíìîïóòôöúùûüœæ')`
- `Form = Callable[[Wort], Tuple[str, str]]` – Eine Form: aus dem Wort der Artikel davor, mit seinem Leerzeichen oder Apostroph, und das Wort selbst.
- `_VERSCHMOLZEN = {'il': 'l ', 'lo': 'llo ', 'l’': 'll’', 'la': 'lla ', 'i': 'i ', 'gli…` – Was vom bestimmten Artikel bleibt, wenn eine Präposition mit ihm verschmilzt: de + il = del, de + lo = dello, de + l’ = dell’ und so fort.
- `_PRAEPOSITIONEN = (('del', 'dei', 'de'), ('al', 'ai', 'a'), ('dal', 'dai', 'da'), ('nel…` – Die italienischen Präpositionen, die mit dem Artikel verschmelzen: die Form in der Einzahl, in der Mehrzahl und was von der Präposition bleibt.
- `_REGELN = {'de': {'der': _deutsch('der', 'die', 'das'), 'den': _deutsch('den', …`
- `NEUTRALE_FORMEN = frozenset({'', 'sg', 'pl'})` – Die Formen, die jede Sprache kennt: das Wort allein, ohne Artikel.
- `FORMEN = {sprache: frozenset(regeln) | NEUTRALE_FORMEN for sprache, regeln in …` – Die Formen jeder Sprache, klein geschrieben; gross geschrieben beginnen sie gross.

## Gebraucht von

- [[opencivil.core.sprache.de]]
- [[opencivil.core.sprache.en.woerter]]
- [[opencivil.core.sprache.fr.woerter]]
- [[opencivil.core.sprache.it.woerter]]
- [[opencivil.core.sprache.lexikon]]
- [[opencivil.core.sprache.text]]
