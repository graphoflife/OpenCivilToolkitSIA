---
erzeugt: 5e939056de19
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/freigaben.py
> welche Freigaben es auf GitHub gibt, und eine laden.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/freigaben.py)

## VERANTWORTUNG

Fragt GitHub nach den Freigaben des Werkzeugs ([[opencivil.programm.freigaben#freigaben|freigaben]]) und laedt
eine Datei daraus ([[opencivil.programm.freigaben#laden|laden]], [[opencivil.programm.freigaben#text|text]]). Mehr geht nicht an GitHub:
keine Projektdaten, kein Name – nur die Frage nach den Freigaben, mit einem
Absender, der das Programm und seine Fassung nennt ([[opencivil.programm.freigaben#Konstanten|ABSENDER]]).
GitHub sieht dabei die IP-Adresse des Rechners.


## WAS GITHUB SAGT, SIND DATEN

Eine Freigabe zaehlt nur mit einer Marke wie `v1.2.0`
([[opencivil.fassung#aus_marke|opencivil.fassung.aus_marke]]), nicht als Entwurf und nicht als
Vorabfassung, und nur, wenn sie das Zip und seine Pruefsummen hat. Was sie
neu bringt, gilt nur in der strengen Form von `fassungen/<Nummer>.md`,
über der Anleitung im Text der Freigabe
([[opencivil.fassung#neu_der_freigabe|opencivil.fassung.neu_der_freigabe]]). Woher eine Datei kommt, sagt nicht
die Antwort von GitHub, sondern die [[opencivil.programm.freigaben#Quelle|Quelle]]; eine Umleitung fuehrt
nie weg von https ([[opencivil.programm.freigaben#_Umleitung|_Umleitung]]), und was groesser ist als erwartet,
bricht ab.


## ZERTIFIKATE

Das Python des Pakets kommt aus python-build-standalone. Es sucht die
Zertifikate, denen es traut, wo sie nicht jedes Linux ablegt; darum nimmt es
das Buendel des Systems dazu, von einem der ueblichen Orte ([[opencivil.programm.freigaben#Konstanten|BUENDEL]]).

Kein fremdes Paket: `urllib`, `ssl`, `hashlib` und `json` aus der
Standardbibliothek.

## Inhalt

### FreigabeFehler

```python
class FreigabeFehler(Exception)
```

GitHub antwortet nicht, wie es soll – mit dem Satz, der sagt, was war.

### Freigabe

```python
@dataclass(frozen=True)
class Freigabe
```

Eine Freigabe: ihre Fassung, ihre Marke und was sie neu bringt, je
Sprache in Sätzen ([[opencivil.fassung#neu_lesen|opencivil.fassung.neu_lesen]]) – leer, wo ihr
Text es nicht sagt. Welche Sprache sie zeigt, wählt die Seite.

- `fassung: str`
- `marke: str`
- `neu: Dict[str, Tuple[str, ...]]`

### Quelle

```python
@dataclass(frozen=True)
class Quelle
```

Wo die Freigaben stehen: ihre Liste, und unter welcher Adresse die Dateien je Marke liegen.

- `liste: str`
- `dateien: str`

#### Quelle.datei

```python
def datei(self, marke: str, name: str) -> str
```

### freigaben

```python
def freigaben(quelle: Quelle=GITHUB) -> List[Freigabe]
```

Die Freigaben, die es gibt, von der neuesten bis zur aeltesten – je Fassung eine.

### _freigabe

```python
def _freigabe(eintrag: Any) -> Optional[Freigabe]
```

Ein Eintrag der Liste als [[opencivil.programm.freigaben#Freigabe|Freigabe]] – `None`, wo er keine ist, die zaehlt.

### laden

```python
def laden(quelle: Quelle, marke: str, name: str, senke: BinaryIO, hoechstens: int) -> str
```

Laedt die Datei `name` der Freigabe `marke` nach `senke` und gibt
ihre SHA-256 zurueck. Ist sie groesser als `hoechstens` Bytes, bricht
es ab.

### text

```python
def text(quelle: Quelle, marke: str, name: str, hoechstens: int) -> str
```

Eine kleine Datei der Freigabe `marke` als Text, etwa die Pruefsummen.

### _lesen

```python
def _lesen(adresse: str, hoechstens: int, art: str, was: str) -> bytes
```

Hoechstens `hoechstens` Bytes von `adresse`; `was` nennt sie in den Meldungen.

### _ganz

```python
def _ganz(antwort: http.client.HTTPResponse, was: str) -> None
```

Kam alles, was der Server angekuendigt hat? `read` sagt es nicht: bricht
die Verbindung ab, gibt es still weniger zurueck.

### _oeffner

```python
@functools.lru_cache(maxsize=None)
def _oeffner() -> urllib.request.OpenerDirector
```

Einmal je Prozess: das Buendel der Zertifikate zu lesen kostet Zeit.

### _tls

```python
def _tls() -> ssl.SSLContext
```

Wie jede Verbindung prueft, mit wem sie spricht – dazu das Buendel des Systems.

### _Umleitung

```python
class _Umleitung(urllib.request.HTTPRedirectHandler)
```

Folgt einer Umleitung – GitHub leitet jede Datei weiter –, aber nie weg von https.

#### _Umleitung.redirect_request

```python
def redirect_request(self, req, fp, code, msg, headers, newurl)
```

### _grund

```python
def _grund(fehler: BaseException) -> str
```

Was eine Verbindung abbrechen liess, kurz – was oft vorkommt, auf Deutsch.


## Konstanten

- `GITHUB = Quelle(liste=f'https://api.github.com/repos{urllib.parse.urlsplit(fas…` – Die Freigaben auf GitHub. Die Liste nennt die neuesten zuerst; dreissig reichen.
- `ABSENDER = f'{NAME}/{fassung.FASSUNG}'` – Wer fragt: das Programm und seine Fassung – GitHub will einen Absender.
- `DATENSCHUTZ = 'An GitHub geht nur die Frage nach den Fassungen, keine Projektdaten;…` – Was an GitHub geht, in einem Satz – die Seite sagt ihn beim Schalter «Updates».
- `WARTEN_S = 30.0` – So lange wartet das Programm auf jede Antwort, in Sekunden, und so gross darf die Liste sein.
- `LISTE_BYTES = 2000000`
- `BUENDEL = ('/etc/ssl/certs/ca-certificates.crt', '/etc/pki/tls/certs/ca-bundle.…` – Wo Linux das Buendel der Zertifikate ablegt: Debian und Ubuntu, Fedora und RHEL, openSUSE, Alpine.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.fassung]]
- [[opencivil.programm]]
- [[opencivil.programm.paketordner]]

## Gebraucht von

- [[opencivil.programm.aktualisieren]]
