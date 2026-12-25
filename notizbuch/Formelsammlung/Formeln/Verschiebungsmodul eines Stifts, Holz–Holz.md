---
erzeugt: e2b7c2ae1a2e
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.2.1.4, Tabelle 21"
---
> [!info] Normstelle
> SIA 265:2012, 6.2.1.4, Tabelle 21

*In der Herleitung: «Verschiebungsmodul je Stift und Fuge, längs der Faser»*

$$
K_{ser,1} = 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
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
  K_{ser,1} &= 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 3 \cdot \sqrt{380} \cdot \left(16\right)^{1.7} \\
  &= 6517\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

## Gebraucht von

- [[Verschiebungsmodul eines Anschlusses mit Stabdübeln]]
- [[Verschiebungsmodul eines Stifts schräg zur Faser]]

## Im Code

- [[opencivil.verbindungen.arten.holzende#Holzverbindung.je_fuge_schreiben|Holzverbindung.je_fuge_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Halb so viel wie mit einem Blech: an der Fuge geben zwei Hölzer nach statt eines.
