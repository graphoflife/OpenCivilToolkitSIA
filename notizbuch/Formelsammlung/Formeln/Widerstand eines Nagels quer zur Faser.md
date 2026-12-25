---
erzeugt: 404340931359
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.4.2.1.1, Tabelle 22"
---
> [!info] Normstelle
> SIA 265:2012, 6.4.2.1.1, Tabelle 22

*In der Herleitung: «Quer zur Faser»*

$$
R_{90,d} = 109 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
R_{90,d} = 109 \cdot \left(d\right)^{1.7} = 109 \cdot \left(4\right)^{1.7} = 1151\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Gebraucht von

- [[Widerstand eines Nagels schräg zur Faser]]

## Im Code

- [[opencivil.verbindungen.mittel.nagel#nageltrag_schreiben|nageltrag_schreiben]]

## Themen

- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer zur Faser gibt das Holz unter dem Nagel eher nach, darum ist der Beiwert
kleiner als längs. Mehr Tiefe als $9\,d$ bringt hier nichts.
