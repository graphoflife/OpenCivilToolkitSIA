---
erzeugt: 014b8b26250c
art: modul
tags: [modul]
---
> [!abstract] opencivil/__init__.py
> Nachweise nach SIA 262, jede Zahl mit ihrer Herleitung.
> [Quelltext](../../opencivil/__init__.py)

Der Einstieg ohne Oberflaeche:

```python
from opencivil import Projekt

p = Projekt("Decke über EG")
p.beton("C30/37")
p.stahl("B500B")
q = p.platte("Decke", h=300, x=[18, 12], y=[12, 12])
q.einwirkung("Feld", M_Ed=100)
print(p.rechnen().zusammenfassung())
```

`Projekt` wird erst beim Zugriff geladen: wer nur `opencivil.core`
braucht, soll dafuer nicht alle Nachweise importieren.


## RECHENWEG

Ein [[opencivil.projekt.projekt#Projekt|Projekt]] ist eine Beschreibung – Baustoffe,
Platten, gezeichnete Querschnitte, Einwirkungen –, so wie die Oberflaeche
sie speichert. [[opencivil.projekt.projekt#Projekt.aufbauen|Projekt.aufbauen]] macht daraus einen
[[opencivil.projekt.aufbau.kern#Aufbau|Aufbau]]: ein
[[opencivil.core.rechenwerk#Rechenwerk|Rechenwerk]] voller Berechnungen, je
Kennwert, je Lage, je Nachweis eine.

Gefragt wird rueckwaerts: [[opencivil.core.rechenwerk#Rechenwerk.loese|Rechenwerk.loese]] verfolgt, was ein Ziel
braucht, und rechnet genau das. Jede Berechnung schreibt dabei ihre
Herleitung ins [[opencivil.core.protokoll#Protokoll|Protokoll]] – Formel,
Zahlen, Ergebnis. Heraus kommt eine
[[opencivil.core.rechenwerk#Loesung|Loesung]]: die Werte, die Urteile und das
Protokoll.

Daraus setzt [[opencivil.bericht]] den Bericht und [[opencivil.web]]
die Oberflaeche – ohne selbst zu rechnen. Daneben zeigt
[[opencivil.spannungsanalyse]], was ein Querschnitt tut, ohne ihn
nachzuweisen, und [[opencivil.bewehrungssuche]] sucht eine Bewehrung,
statt sie zu setzen. Das Notizbuch ([[opencivil.notizbuch]]) schreibt aus
alldem die Formelsammlung und diese Seiten.

## Module

- [[opencivil.algebra]] – genau rechnen, ohne Rundung und ohne fremde Pakete.
- [[opencivil.analytisch]] – das Balkensystem analytisch: Formeln statt Zahlen.
- [[opencivil.bericht]] – was aus einer Loesung zu lesen ist.
- [[opencivil.bewehrungssuche]] – die Bewehrung suchen statt sie zu setzen.
- [[opencivil.boeschung]] – die Stabilität einer Böschung, im Schnitt.
- [[opencivil.core]] – das Geruest, auf dem jede Rechnung steht.
- [[opencivil.decke]] – Stahlbetondecken nach der Streifenmethode.
- [[opencivil.durchstanzen]] – der Durchstanznachweis nach SIA 262:2025, 4.3.6.
- [[opencivil.einwirkungen]] – Lasten, die der Ort und die Form eines Gebäudes geben, nach SIA 261:2020.
- [[opencivil.erdbeben]] – Erdbeben nach SIA 261:2020, Kapitel 16.
- [[opencivil.erddruck]] – der Erddruck auf eine Wand, im Schnitt.
- [[opencivil.ergebnis]] – ein gerechnetes Projekt, wie man es ohne Oberflaeche braucht.
- [[opencivil.fachwerkmodell]] – Fachwerkmodelle einer Scheibe, eben.
- [[opencivil.fassung]] – welche Fassung des Werkzeugs das ist, und was jede neu bringt.
- [[opencivil.fundament]] – Einzel- und Streifenfundamente aus Stahlbeton.
- [[opencivil.geotechnik]] – Nachweise im Baugrund.
- [[opencivil.haftung]] – wer das Werkzeug gemacht hat und was es nicht verspricht.
- [[opencivil.holzbau]] – ein gezeichneter Querschnitt aus Holz nach SIA 265:2012.
- [[opencivil.konsole]] – Python im Browser, für die App «Python».
- [[opencivil.material]] – die Baustoffe: Beton, Betonstahl, Baustahl, Spannstahl, Holz,
- [[opencivil.mauerwerk]] – Wände aus unbewehrtem Mauerwerk nach SIA 266:2015.
- [[opencivil.mcp]] – das Werkzeug fuer eine KI, ueber das Model Context Protocol.
- [[opencivil.nachweis]] – die Nachweise der Platte und des gezeichneten Querschnitts.
- [[opencivil.notizbuch]] – das Notizbuch: Formelsammlung und Python-Doku als Markdown.
- [[opencivil.pfahl]] – ein Einzelpfahl nach SIA 267:2013, Kapitel 9.
- [[opencivil.programm]] – das Programm auf dem eigenen Rechner.
- [[opencivil.projekt]] – Serialisierbare Beschreibung eines ganzen Projekts.
- [[opencivil.querschnitt]] – die Querschnitte: die Platte und der gezeichnete.
- [[opencivil.spannungsanalyse]] – den Querschnitt ansehen, ohne ihn nachzuweisen.
- [[opencivil.stabwerk]] – Stabwerke nach der Steifigkeitsmethode, eben und im Raum.
- [[opencivil.stahlbau]] – Stahlquerschnitte nach SIA 263:2013.
- [[opencivil.stahlprofile]] – die Stahlprofile: ihre Formen, welche es gibt, wie eines im Querschnitt liegt.
- [[opencivil.stuetzmauer]] – eine Stützmauer im Schnitt, je Meter.
- [[opencivil.verbindungen]] – Verbindungen: wie Träger, Stützen und Bleche zusammenhängen.
- [[opencivil.verbund]] – Verbundbau nach SIA 264:2014.
- [[opencivil.web]] – die Oberflaeche, von der Seite des Rechenkerns.

## Braucht

- [[opencivil.projekt]]
