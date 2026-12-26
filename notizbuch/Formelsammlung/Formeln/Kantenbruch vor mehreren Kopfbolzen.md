---
erzeugt: 0d1dd032547d
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.2.5, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.2.5, aus zweiter Hand

*In der Herleitung: «Bis die Kante des Betons ausbricht»*

$$
V_{Rd,c} = \frac{V^{0}_{Rk,c}}{\gamma_c} \cdot \frac{A_{c,V}}{4.5 \cdot \left(c_1\right)^{2}} \cdot \psi_{s,V} \cdot \psi_{h,V} \cdot \psi_{\alpha,V}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V^{0}_{Rk,c}$ | – | kN | [[Kantenbruch vor einem Kopfbolzen]] |
| $\gamma_c$ | Teilsicherheitsbeiwert für Beton | – | Vorgabe |
| $A_{c,V}$ | – | mm² | [[Fläche des Kantenbruchs mehrerer Kopfbolzen]] |
| $c_1$ | – | mm | Zwischenwert |
| $\psi_{s,V}$ | – | – | [[Beiwert ψ_s des Kantenbruchs]] |
| $\psi_{h,V}$ | – | – | [[Beiwert ψ_h des Kantenbruchs]] |
| $\psi_{\alpha,V}$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  V_{Rd,c} &= \frac{V^{0}_{Rk,c}}{\gamma_c} \cdot \frac{A_{c,V}}{4.5 \cdot \left(c_1\right)^{2}} \cdot \psi_{s,V} \cdot \psi_{h,V} \cdot \psi_{\alpha,V} \\
  &= \frac{1068.1\,\mathrm{kN}}{1.5} \cdot \frac{966000\,\mathrm{mm}^{2}}{4.5 \cdot \left(1500\,\mathrm{mm}\right)^{2}} \cdot 0.9 \cdot 2.74 \cdot 1 \\
  &= 167.5\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kante_schreiben|kante_schreiben]]

## Themen

- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Ausbruch vor einem Bolzen, umgerechnet auf die Fläche vor allen Bolzen der
nächsten Reihe. Diese Reihe muss die ganze Querkraft halten: reisst sie, sind
die hinteren schon entlastet. Wirkt die Kraft längs der Kante statt zu ihr hin,
trägt sie das Doppelte.
