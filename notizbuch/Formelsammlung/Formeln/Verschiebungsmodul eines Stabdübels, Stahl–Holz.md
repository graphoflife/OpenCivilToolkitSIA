---
erzeugt: 1c1a7f82ad86
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.2.1.4, Tabelle 21"
---
> [!info] Normstelle
> SIA 265:2012, 6.2.1.4, Tabelle 21

*In der Herleitung: «Verschiebungsmodul je Stift und Fuge, längs der Faser»*

$$
K_{ser,1} = 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\rho_k$ | Rohdichte, 5%-Fraktil | kg/m³ | Vorgabe |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  K_{ser,1} &= 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 6 \cdot \sqrt{380} \cdot \left(12\right)^{1.7} \\
  &= 7992\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Verschiebungsmodul eines Anschlusses mit Stabdübeln]]

## Im Code

- [[opencivil.verbindungen.arten.holzende#Holzverbindung.je_fuge_schreiben|Holzverbindung.je_fuge_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie viel Kraft es braucht, um eine Fuge um einen Millimeter zu verschieben.
Zwischen Stahl und Holz ist es doppelt so viel wie zwischen Holz und Holz, weil
sich nur eine Seite eindrückt. Die Zahl kommt in N/mm heraus, mit $d$ in mm und
$\rho_k$ in kg/m³.
