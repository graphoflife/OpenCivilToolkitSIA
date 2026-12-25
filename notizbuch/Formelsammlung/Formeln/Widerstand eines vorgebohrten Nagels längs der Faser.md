---
erzeugt: 659c8ce961ac
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.4.3.1.1, Tabelle 27"
---
> [!info] Normstelle
> SIA 265:2012, 6.4.3.1.1, Tabelle 27

*In der Herleitung: «Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech»*

$$
R_{0,d} = 8.4 \cdot \sqrt{\rho_{k}} \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_{k,\text{D30}}\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

*In der Herleitung: «Längs der Faser»*

$$
R_{0,d} = 5.4 \cdot \sqrt{\rho_{k}} \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_{k,\text{D30}}\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\rho_{k}$ | Rohdichte, 5%-Fraktil | kg/m³ | Vorgabe |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{0,d} &= 8.4 \cdot \sqrt{\rho_{k,\text{D30}}} \cdot \left(d\right)^{1.7} \\
  &= 8.4 \cdot \sqrt{530} \cdot \left(6\right)^{1.7} \\
  &= 4067\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_{k,\text{D30}}\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{0,d} &= 5.4 \cdot \sqrt{\rho_{k,\text{D30}}} \cdot \left(d\right)^{1.7} \\
  &= 5.4 \cdot \sqrt{530} \cdot \left(5.5\right)^{1.7} \\
  &= 2255\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_{k,\text{D30}}\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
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

Ist das Holz vorgebohrt, zählt seine Rohdichte: der Widerstand steigt mit
$\sqrt{\rho_k}$. Ein festes Blech und mehr Tiefe helfen wie ohne Vorbohrung.
