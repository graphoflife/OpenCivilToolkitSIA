---
erzeugt: f41f61628ef9
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.4.2.1.1, Tabelle 22"
---
> [!info] Normstelle
> SIA 265:2012, 6.4.2.1.1, Tabelle 22

*In der Herleitung: «Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech»*

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

*In der Herleitung: «In jeder Richtung zur Faser gleich»*

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

*In der Herleitung: «Längs der Faser»*

$$
R_{0,d} = 132 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} = 161 \cdot \left(4\right)^{1.7} = 1700\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} = 92 \cdot \left(4\right)^{1.7} = 971\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
R_{0,d} = 132 \cdot \left(d\right)^{1.7} = 132 \cdot \left(4\right)^{1.7} = 1393\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

## Gebraucht von

- [[Widerstand eines Nagels schräg zur Faser]]
- [[Widerstand zweier Nägel an einer Stelle]]

## Im Code

- [[opencivil.verbindungen.mittel.nagel#nageltrag_schreiben|nageltrag_schreiben]]

## Themen

- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Rillennägel in einem Lochblech tragen nach Tabelle; den Aufbau aus Lochleibung
und Fliessmoment sieht man ihr nicht mehr an. Der Widerstand wächst mit
$d^{1.7}$: ein Nagel von 6 mm trägt fast doppelt so viel wie einer von 4 mm.

Ein Blech ab 2 mm und ab $0.5\,d$ hält den Kopf fest. Dann bringt mehr Tiefe
mehr: von $9\,d$ bis $12\,d$ steigt der Beiwert geradlinig von 132 auf 161.
