---
erzeugt: eac944617e8b
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.4.2.1.5, Tabelle 25"
---
> [!info] Normstelle
> SIA 265:2012, 6.4.2.1.5, Tabelle 25

*In der Herleitung: «Verschiebungsmodul je Nagel und Fuge, längs der Faser»*

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} = 60 \cdot \left(4\right)^{1.7} = 633\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Gebraucht von

- [[Verschiebungsmodul eines Anschlusses mit Stabdübeln]]

## Im Code

- [[opencivil.verbindungen.arten.genagelt#MitNaegeln.je_fuge_schreiben|MitNaegeln.je_fuge_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie viel Kraft ein Nagel je Millimeter Verschiebung aufnimmt, in einer Fuge
zwischen zwei Hölzern. Die Formel kennt nur den Durchmesser: dickere Nägel sind
steifer.

Sie gibt halb so viel wie hinter einem Blech, weil sich der Nagel auf beiden
Seiten der Fuge ins Holz drückt.
