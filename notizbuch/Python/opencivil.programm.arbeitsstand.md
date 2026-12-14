---
erzeugt: b775591c6657
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/arbeitsstand.py
> der Arbeitsstand auf der Platte.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/arbeitsstand.py)

## VERANTWORTUNG

Im Programm liegt die Mappe, an der man arbeitet, nicht im Browser, sondern
als Datei: `Arbeitsstand.json` im Ordner «OpenCivil» unter den Dokumenten
([[opencivil.programm.pfade#dokumente|opencivil.programm.pfade.dokumente]]). So geht sie nicht verloren,
wenn jemand die Daten des Browsers loescht, und Claude oeffnet dieselbe
Datei: eine gewoehnliche Projektdatei, wie «Speichern» sie schreibt.

Die Seite legt sie nach jeder Aenderung hier ab (`web/js/ablage.js`), wie
sonst im Browser, und liest sie beim Start. Geprueft wird beim Oeffnen, im
Kern (`mappe_oeffnen`), nicht beim Ablegen – auch das wie im Browser.


## REIHENFOLGE

Jede Ablage nennt ihre Seite und eine Nummer, die mit jeder Ablage dieser
Seite steigt. Kommt eine aeltere nach einer neueren an – zwei Anfragen
koennen sich ueberholen –, gilt sie nicht: kein Stand ueberschreibt einen
spaeteren derselben Seite. Auch Loeschen («Alles zuruecksetzen») ist eine
Ablage, eine ohne Mappe.


## SICHERUNG

Was nicht in der Datenfassung von heute dasteht, bleibt daneben, bevor die
Seite den Arbeitsstand ueberschreibt: eine Datei einer aelteren
Datenfassung, die eine aeltere Fassung des Programms noch oeffnet, eine
einer neueren – etwa nach dem Wechsel zurueck auf eine fruehere Fassung –
und eine, die sich nicht lesen laesst
([[opencivil.projekt.datei#sichern|opencivil.projekt.datei.sichern]] mit `alles`). Abgewiesen wird
nichts: sonst kaeme keine Aenderung mehr auf die Platte, ohne dass es
jemand merkte. Was die Seite nicht oeffnen konnte, sagt sie selbst und
bewahrt es auf (`web/js/ablage.js`).

## Inhalt

### Arbeitsstand

```python
class Arbeitsstand
```

Die Datei des Arbeitsstands, und welche Nummer jede Seite zuletzt abgelegt hat.

#### Arbeitsstand.lesen

```python
def lesen(self, _rumpf: Any=None) -> Antwort
```

Der Arbeitsstand, wie er dasteht – `roh` ist `None`, wo es noch keinen gibt.

#### Arbeitsstand.ablegen

```python
def ablegen(self, rumpf: Any) -> Antwort
```

Legt `{"mappe": …, "seite": …, "nummer": …}` ab, ohne `mappe` wird
geloescht – ausser eine spaetere Ablage derselben Seite ist schon da.


## Konstanten

- `DATEINAME = 'Arbeitsstand.json'` – Wie die Datei heisst.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.programm.anwesenheit]]
- [[opencivil.projekt.datei]]
- [[opencivil.web.dienst]]
- [[opencivil.web.umschlag]]

## Gebraucht von

- [[opencivil.programm.starter]]
