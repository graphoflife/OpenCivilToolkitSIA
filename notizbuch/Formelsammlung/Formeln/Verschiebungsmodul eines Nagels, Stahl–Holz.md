---
erzeugt: 82060e06db89
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.4.2.1.5, Tabelle 25"
---
> [!info] Normstelle
> SIA 265:2012, 6.4.2.1.5, Tabelle 25

*In der Herleitung: «Verschiebungsmodul je Nagel und Fuge, längs der Faser»*

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} = 120 \cdot \left(4\right)^{1.7} = 1267\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Gebraucht von

- [[Verschiebungsmodul eines Anschlusses mit Stabdübeln]]

## Im Code

- [[opencivil.verbindungen.arten.genagelt#MitNaegeln.je_fuge_schreiben|MitNaegeln.je_fuge_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie viel Kraft ein Nagel je Millimeter Verschiebung aufnimmt, in einer Fuge. Wer
den Anschluss als Feder in ein Balkensystem gibt, zählt alle Nägel beider Seiten
zusammen.

Nägel haben wenig Spiel im Holz, im Loch des Blechs aber schon.
