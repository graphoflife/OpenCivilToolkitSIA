---
erzeugt: 9bae3866d62d
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/aktualisieren.py
> neue Fassungen des Programms holen.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/aktualisieren.py)

## VERANTWORTUNG

Was die Einstellungen unter «Updates» zeigen und tun
(`web/js/aktualisierung.js`): fragen, ob es auf GitHub eine neuere
Fassung gibt ([[opencivil.programm.freigaben|freigaben]]), sie holen und ins
Paket legen ([[opencivil.programm.aktualisieren#Aktualisierung.holen|Aktualisierung.holen]]), und waehlen, welche Fassung
beim naechsten Start laeuft ([[opencivil.programm.aktualisieren#Aktualisierung.waehlen|Aktualisierung.waehlen]]). Nur aus dem
Paket ([[opencivil.programm.paketordner#paket|paket]]): aus dem Quellcode
kommt Neues mit «git pull».


## WIE OFT

Der Schalter «Updates» hat drei Stellungen ([[opencivil.programm.aktualisieren#Modus|Modus]]): «automatisch»
holt eine neue Fassung von selbst, «melden» sagt sie einmal an, «aus»
fragt GitHub nie. Gefragt wird, wenn die Seite startet, hoechstens einmal
am Tag – nicht beim allerersten Start, an dem sie erst fragt, wie es sein
soll –, und wann immer jemand «Jetzt pruefen» klickt.


## EINE FASSUNG HOLEN

Erst die Pruefsummen der Freigabe, dann ihr Zip, mit einer Obergrenze.
Stimmt seine Pruefsumme, kommt es in einen Ordner neben den Fassungen, der
keine ist (`.neu-1.2`): nur Dateien, nur unter «OpenCivil/», nichts
hinaus ([[opencivil.programm.aktualisieren#auspacken|auspacken]]). Nennt sein `fassung.json` die Fassung der
Marke und passt es zum Paket – dasselbe Python, dasselbe Pyodide
([[opencivil.programm.aktualisieren#unpassend|unpassend]]) –, bekommt der Ordner den Namen der Fassung, und
`programm/aktuell` nennt sie: sie gilt ab dem naechsten Start. Die vorige
bleibt bis zum naechsten Update; was aelter ist und nicht laeuft, geht weg
([[opencivil.programm.paketordner#weglegen|weglegen]]). Bricht etwas ab, laeuft
alles weiter wie zuvor; was halb daliegt, raeumt das naechste Holen weg.
Passt eine Fassung nicht zum Paket, merkt sich das Programm das: es laedt
sie nicht jeden Tag neu, und die Seite sagt, dass es das ganze Paket neu
braucht.


## ZURUECK

Jede Fassung, die im Paket liegt, laesst sich fuer den naechsten Start
waehlen. Von selbst holt das Programm danach nur, was neuer ist als die
neueste im Paket: wer zurueckgeht, bleibt dort, bis eine neuere kommt.


## WAS ES SICH MERKT

Die Stellung des Schalters steht in den Einstellungen des Programms
([[opencivil.programm.pfade#Konstanten|EINSTELLUNGEN]]), was GitHub zuletzt
gesagt hat, wann, und welche Fassung schon angesagt ist, im Zustand
([[opencivil.programm.aktualisieren#Konstanten|ZUSTAND]]). Ohne ihn fragte jeder Start von neuem. Gelesen wird er
einmal, geprueft, als [[opencivil.programm.aktualisieren#Gemerkt|Gemerkt]]; was daraus folgt – welche Fassungen
neuer sind, ob die neueste passt, welche sich holen laesst –, sagt die
[[opencivil.programm.aktualisieren#Lage|Lage]], fuer die Seite und fuer das Holen im Hintergrund.

## Inhalt

### Modus

```python
class Modus(Wahl)
```

Die Stellungen des Schalters «Updates» – mit dem, was jede bewirkt.

- `AUTOMATISCH = ('automatisch', T('automatisch'), T('Fragt GitHub beim Start, höchste…`
- `MELDEN = ('melden', T('nur melden'), T('Fragt GitHub beim Start, höchstens ein…`
- `AUS = ('aus', T('aus'), T('Fragt GitHub nie von selbst, nur mit «Jetzt prüf…`

### AktualisierungsFehler

```python
class AktualisierungsFehler(Exception)
```

Eine Fassung laesst sich nicht holen oder waehlen – mit dem Satz, der sagt, warum.

### Unpassend

```python
@dataclass(frozen=True)
class Unpassend
```

Dass das Holen Fassung `fassung` abwies, weil sie nicht zum Paket
passt, das `paket` mitbrachte – und warum.

- `fassung: str`
- `paket: Any`
- `grund: str`

### Gemerkt

```python
@dataclass(frozen=True)
class Gemerkt
```

Was sich das Programm ueber die Freigaben merkt ([[opencivil.programm.aktualisieren#Konstanten|ZUSTAND]]), einmal
gelesen und geprueft ([[opencivil.programm.aktualisieren#Gemerkt.lesen|lesen]]): wann es GitHub zuletzt gefragt hat
und was dabei schiefging, die Freigaben, die neueste zuerst, welche nicht
zum Paket passt, und welche Fassung die Seite schon angesagt hat. Bis
2026-12-11 pruefte jede von sechs Stellen das rohe Objekt fuer sich.

- `geprueft: Optional[datetime] = None`
- `fehler: Optional[str] = None`
- `freigaben: Tuple[Freigabe, ...] = ()`
- `unpassend: Optional[Unpassend] = None`
- `angesagt: Optional[str] = None`

#### Gemerkt.lesen

```python
@classmethod
def lesen(cls, pfad: Path) -> 'Gemerkt'
```

Was in `pfad` steht; was nicht taugt, fehlt – die Datei darf kaputt sein.

### Lage

```python
@dataclass(frozen=True)
class Lage
```

Was das Programm in einem Augenblick ueber neue Fassungen weiss
([[opencivil.programm.aktualisieren#Aktualisierung.lage|Aktualisierung.lage]]): was es sich gemerkt hat, welche Freigaben
neuer sind als die neueste Fassung im Paket, die neueste zuerst, warum die
neueste nicht zum Paket passt, und welche Fassung eben kommt.

- `gemerkt: Gemerkt`
- `neuere: Tuple[Freigabe, ...]`
- `grund: Optional[str]`
- `laedt: Optional[str]`

#### Lage.neueste

```python
@property
def neueste(self) -> Optional[str]
```

#### Lage.holbar

```python
@property
def holbar(self) -> Optional[str]
```

Die Fassung, die sich jetzt holen laesst: die neueste, wenn sie zum
Paket passt und nicht eben kommt – fuer den Knopf und fuer das Holen
im Hintergrund. Bis 2026-12-11 las der Hintergrund sie aus dem, was
die Seite bekommt.

### Aktualisierung

```python
class Aktualisierung
```

Die Updates des Pakets in `paket`: die Stellung des Schalters steht in
`einstellungen`, was GitHub gesagt hat, in `zustand`. Die Orte nach
XDG gibt [[opencivil.programm.aktualisieren#Aktualisierung.fuer|fuer]]; ein Test nimmt leere Ordner, eine nachgebaute
[[opencivil.programm.freigaben#Quelle|Quelle]] und eine Uhr, die er
stellt. `laeuft` ist die Fassung dieses Prozesses. Was die Seite tun
kann, nennt [[opencivil.programm.aktualisieren#Aktualisierung.taten|taten]], je Tat ein Weg
([[opencivil.programm.einstellungen|einstellungen]]).

- `WEG = 'aktualisierung'`
- `OHNE_PAKET = T('Das Programm läuft aus dem Quellcode und holt keine Fassungen: im …` – Was die Seite sieht, wo das Programm aus dem Quellcode laeuft.
- `FEHLER = (AktualisierungsFehler, DateiFehler, FreigabeFehler)` – Was eine Tat wirft, wenn sie nicht geht – ihr Satz geht zur Seite.

#### Aktualisierung.fuer

```python
@classmethod
def fuer(cls, paket: Path) -> 'Aktualisierung'
```

#### Aktualisierung.programm

```python
@property
def programm(self) -> Path
```

#### Aktualisierung.taten

```python
def taten(self) -> Tuple[Callable[..., Optional[str]], ...]
```

Den Schalter stellen, GitHub jetzt fragen oder beim Start, wenn es
faellig ist, eine Fassung holen oder fuer den naechsten Start waehlen,
und festhalten, dass die Seite eine angesagt hat.

#### Aktualisierung.stand

```python
def stand(self) -> Dict[str, Any]
```

Fuer die Seite: der Schalter (`modus`) mit seinen Stellungen
(`modi`) und was an GitHub geht (`datenschutz`), welche Fassung
laeuft und welche beim naechsten Start (`laeuft`, `startet`),
welche im Paket liegen, mit ihrem Namen (`fassungen`), was die
neueren bringen, von der neuesten an (`neu`), welche sich holen
laesst (`holen`) und
welche eben kommt (`laedt`), in Saetzen, wie es steht (`saetze`),
ob es das ganze Paket neu braucht (`paket_neu`) und welche Fassung
die Seite beim Start einmal ansagt (`ansagen`).

#### Aktualisierung.lage

```python
def lage(self) -> Lage
```

Was das Programm jetzt ueber neue Fassungen weiss ([[opencivil.programm.aktualisieren#Lage|Lage]]).

#### Aktualisierung.stellung

```python
def stellung(self) -> Modus
```

Die Stellung des Schalters «Updates» – was nicht taugt, gilt als [[opencivil.programm.aktualisieren#Konstanten|VORGABE]].

#### Aktualisierung.pruefen

```python
def pruefen(self) -> None
```

Fragt GitHub nach den Freigaben und merkt sich die Antwort – oder, dass keine kam.

#### Aktualisierung.beim_start

```python
def beim_start(self) -> None
```

Wenn die Seite startet: fragen, wenn es faellig ist, und bei «automatisch» holen.

#### Aktualisierung._faellig

```python
def _faellig(self) -> bool
```

Ob heute noch nicht gefragt ist – nach der Uhr dieses Rechners.

#### Aktualisierung.modus

```python
def modus(self, modus: Modus) -> None
```

Stellt den Schalter; bei «automatisch» holt es die neueste Fassung gleich.

#### Aktualisierung.angesagt

```python
def angesagt(self, nummer: str) -> None
```

Haelt fest, dass die Seite Fassung `nummer` angesagt hat: nur einmal je Fassung.

#### Aktualisierung.holen

```python
def holen(self, nummer: str) -> str
```

Holt die Fassung `nummer` ins Paket und waehlt sie fuer den
naechsten Start; liegt sie schon dort, waehlt es sie nur. Gibt in
einem Satz zurueck, was geschehen ist.

#### Aktualisierung._ins_paket

```python
def _ins_paket(self, freigabe: Freigabe) -> None
```

Laedt, prueft und packt die Fassung aus, gibt ihr den Namen und waehlt sie.

#### Aktualisierung._im_hintergrund

```python
def _im_hintergrund(self) -> None
```

Holt bei «automatisch» die neueste Fassung, die sich holen laesst, in einem eigenen Faden.

#### Aktualisierung._still_holen

```python
def _still_holen(self, nummer: str) -> None
```

Was dabei schiefgeht, steht im Protokoll; der naechste Start versucht es wieder.

#### Aktualisierung.waehlen

```python
def waehlen(self, nummer: str) -> str
```

Waehlt eine Fassung im Paket fuer den naechsten Start. Kennt sie eine
aeltere Datenfassung als eine andere im Paket, sagt der Satz, was das
fuer gespeicherte Dateien heisst.

#### Aktualisierung._github_satz

```python
def _github_satz(self, lage: Lage) -> str
```

Was GitHub zuletzt gesagt hat, in einem Satz. Wann es fragt, sagt die
Seite beim Schalter.

### auspacken

```python
def auspacken(zip_pfad: Path, ziel: Path) -> Dict[str, Any]
```

Packt das Programm im Zip nach `ziel` aus und gibt zurueck, was es
braucht (`fassung.json`). Nur gewoehnliche Dateien unter
[[opencivil.programm.paketordner#Konstanten|OBEN]] kommen heraus, keine
Verknuepfung, kein Pfad hinaus; was anderes darin liegt, bricht ab.

### _im_programm

```python
def _im_programm(eintrag: zipfile.ZipInfo) -> tuple
```

Wohin ein Eintrag des Zips gehoert, unter [[opencivil.programm.paketordner#Konstanten|OBEN]] – oder es bricht ab.

### unpassend

```python
def unpassend(braucht: Dict[str, Any], mitgebracht: Dict[str, Any]) -> Optional[str]
```

Warum eine Fassung, die `braucht`, nicht zum Paket passt, das
`mitgebracht` hat – `None`, wo sie passt: dasselbe Python bis auf
die letzte Zahl, dasselbe Pyodide.

### _summe

```python
def _summe(summen: str, name: str) -> str
```

Die Pruefsumme von `name` in einer Liste, wie `sha256sum` sie schreibt.

### _freigaben

```python
def _freigaben(liste: Any) -> Tuple[Freigabe, ...]
```

Die Freigaben, die sich das Programm gemerkt hat, die neueste zuerst –
was nicht taugt, nicht. Was eine neu bringt, steht je Sprache da; bis
2026-12-12 merkte es sich nur die deutschen Sätze, als Liste.

### _zeit

```python
def _zeit(wert: Any) -> Optional[datetime]
```

Eine Zeit, wie das Programm sie ablegt – `None`, wo keine taugt.

### _wann

```python
def _wann(zeit: datetime, jetzt: datetime) -> str
```

«heute um 10:05», sonst «am 4.12.2026 um 10:05» – in der Zeit dieses Rechners.


## Konstanten

- `VORGABE = Modus.MELDEN` – Welche Stellung gilt, bis jemand waehlt.
- `ZUSTAND = 'aktualisierung.json'` – Was sich das Programm ueber die Freigaben merkt, im Zustandsordner.
- `HOLT = '.holt'` – Wer gerade eine Fassung holt, haelt diese Datei unter `programm/` gesperrt.
- `ZIP_BYTES = 200000000` – So gross duerfen Zip und Pruefsummen hoechstens sein, so gross das Programm ausgepackt.
- `SUMMEN_BYTES = 100000`
- `AUSGEPACKT_BYTES = 1000000000`
- `GEMERKT = 10` – So viele Freigaben merkt sich das Programm, die neuesten.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.fassung]]
- [[opencivil.programm.freigaben]]
- [[opencivil.programm.merken]]
- [[opencivil.programm.paketordner]]
- [[opencivil.programm.pfade]]
- [[opencivil.programm.sperre]]
- [[opencivil.projekt.datei]]

## Gebraucht von

- [[opencivil.programm.starter]]
