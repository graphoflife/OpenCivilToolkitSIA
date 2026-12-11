---
erzeugt: 9cdf8b5d009f
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.5.4, (69)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.5.4, (69)

$$
\sigma_{sd} = \min\left[\frac{E_{s} \cdot \psi}{6} \cdot \left(1 + \frac{f_{ctm}}{f_{yd}} \cdot \frac{d}{\varnothing_{sw}}\right);\ f_{yd}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $E_{s}$ | Elastizitätsmodul des Betonstahls | N/mm² | Vorgabe |
| $\psi$ | – | – | [[Massgebende Plattenrotation – die grössere]] |
| $f_{ctm}$ | Mittelwert der Zugfestigkeit | N/mm² | Vorgabe |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |
| $d$ | – | mm | [[Mittlere statische Höhe der beiden Lagen der Zugbewehrung]] |
| $\varnothing_{sw}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[\frac{E_{s,\text{sw}} \cdot \psi}{6} \cdot \left(1 + \frac{f_{ctm}}{f_{yd,\text{sw}}} \cdot \frac{d}{\varnothing_{sw}}\right);\ f_{yd,\text{sw}}\right] \\
  &= \min\left[\frac{200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 0.0198}{6} \cdot \left(1 + \frac{2.9\,\mathrm{N}/\mathrm{mm}^{2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{229\,\mathrm{mm}}{10\,\mathrm{mm}}\right);\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 435\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Beitrag der Durchstanzbewehrung]]

## Im Code

- [[opencivil.durchstanzen.mit_bewehrung#_bewehrung_schreiben|_bewehrung_schreiben]]

## Themen

- [[Durchstanzen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Durchstanzbewehrung wird erst gedehnt, wenn sich der kritische Schubriss
öffnet. Wie weit, hängt an der Rotation der Platte ([[Plattenrotation]]):
die Spannung wächst mit $\psi$ und mit der Verbundwirkung, ausgedrückt durch
$f_{ctm}$ und das Verhältnis von statischer Höhe und Ankerdurchmesser. Mehr als
$f_{yd}$ kann sie nicht werden (4.3.6.5.4, Gleichung (69)).

$f_{yd}$ und $E_s$ sind die des Stahls der Anker, B500B, nicht die der
Biegebewehrung (4.3.6.5.4). Bis 2026-11-14 rechneten die Anker mit dem Stahl
der Platte – mit B700B um 40 % zu günstig.
