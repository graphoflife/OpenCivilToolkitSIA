---
erzeugt: 3a0465525a7d
art: modul
tags: [modul]
---
> [!abstract] opencivil/haftung.py
> wer das Werkzeug gemacht hat und was es nicht verspricht.
> Paket [[opencivil]] · [Quelltext](../../opencivil/haftung.py)

## VERANTWORTUNG

Der Haftungsausschluss steht hier und nur hier (Benutzer, 2026-11-27). Die
Brücke ([[opencivil.web.bruecke]]) schreibt ihn in `web/index.html`: in
den Ladeschirm Urheber, Adresse und den kurzen Satz, nach ihm den ganzen
Text mit seiner Fassung – für das Fenster beim ersten Öffnen und für
«Über» (`web/js/haftung.js`). So steht er da, bevor der Rechenkern
geladen ist. Der Bericht schliesst mit Urheber und kurzem Satz
([[opencivil.bericht.gliederung]]): er geht oft an Dritte.


## DIE FASSUNG

Eine Marke über alles, was hier steht ([[opencivil.haftung#fassung|fassung]]). Wer «Verstanden»
drückt, bestätigt diese Fassung; ändert sich ein Wort, fragt die Seite neu.


## WAS ER VERMAG

Kein Text schliesst jede Haftung aus: für Absicht und grobe Fahrlässigkeit
lässt sie sich nach Schweizer Recht nicht im Voraus wegbedingen (Art. 100
Abs. 1 OR); er deckt vor allem die leichte Fahrlässigkeit. Er wirkt am
besten, wenn man ihn vor dem Gebrauch sieht und bestätigt – darum das
Fenster beim ersten Öffnen. Rechtsberatung ist das nicht: ob eine
Fachperson des Rechts ihn ansieht, entscheidet der Benutzer.


## WAS MAN EINGIBT

Der letzte Absatz sagt, dass Eingaben den eigenen Rechner nicht verlassen.
Geprüft am 2026-12-02 (`web/js/api.js`): die Seite fragt einmal, ob unter
`api/katalog` ein Server antwortet, mit leerem Inhalt; antwortet keiner –
auf GitHub Pages nie –, rechnet Python im Browser. Projekte gehen nur an
einen Server, den man selbst mit `start_ui.py` gestartet hat. Ändert sich
das, muss der Absatz mit.

## Inhalt

### fassung

```python
def fassung() -> str
```

Die Marke des ganzen Textes: die ersten zwölf Zeichen von SHA-256 über alles, was hier steht.

### schlusssatz

```python
def schlusssatz() -> str
```

Was am Schluss des Berichts steht: womit und von wem gerechnet, dazu der kurze Satz.


## Konstanten

- `URHEBER = 'Stefan Beeler'` – Von wem das Werkzeug ist, und die Adresse dafür.
- `EMAIL = 'beelerst@pm.me'`
- `KURZ = 'Ein Prototyp ohne Gewähr: die Verantwortung für die Ergebnisse trägt…` – Der kurze Satz: im Ladeschirm und am Schluss des Berichts.
- `ABSAETZE = ('OpenCivilToolkitSIA ist ein unentgeltlicher Prototyp und noch in En…` – Der ganze Haftungsausschluss, Absatz um Absatz – in eigenen Worten, wie im Plan vom 2026-11-27.

## Gebraucht von

- [[opencivil.bericht.gliederung]]
- [[opencivil.web.bruecke]]
