---
erzeugt: 5fa23b10b803
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.1.8"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.1.8

*In der Herleitung: «Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht»*

$$
A_{net} = b \cdot h
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | – | mm | Zwischenwert |
| $h$ | Höhe des Holzes | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_{net} = b \cdot h = 120\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 24000\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Biegewiderstand einer Lasche quer]]
- [[Normalkraftwiderstand eines Restquerschnitts aus Holz]]
- [[Schubwiderstand eines Restquerschnitts aus Holz]]

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._querschnitt|HolzImAnschluss._querschnitt]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein dünner Nagel, ohne Vorbohrung eingeschlagen, schiebt die Fasern zur Seite,
statt sie zu durchtrennen. Bis 5 mm Durchmesser darf man darum mit dem ganzen
Querschnitt rechnen. Vorgebohrt oder dicker fehlt das Loch.
