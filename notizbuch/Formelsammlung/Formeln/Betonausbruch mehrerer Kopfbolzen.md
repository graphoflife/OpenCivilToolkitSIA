---
erzeugt: 78da19921fdd
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.1.4, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.1.4, aus zweiter Hand

*In der Herleitung: «Bis der Beton mit den Bolzen ausbricht»*

$$
N_{Rd,c} = \frac{1}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re}
$$

*In der Herleitung: «Bis der Beton mit den Bolzen ausbricht»*

$$
N_{Rd,c} = \frac{1}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re} \cdot \psi_{ec}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_c$ | Teilsicherheitsbeiwert für Beton | – | Vorgabe |
| $N^{0}_{Rk,c}$ | – | kN | [[Betonausbruch eines Kopfbolzens]] |
| $A_{c,N}$ | – | mm² | [[Fläche der Kegel mehrerer Kopfbolzen]] |
| $A^{0}_{c,N}$ | – | mm² | [[Fläche des Kegels eines Kopfbolzens]] |
| $\psi_s$ | – | – | [[Beiwert ψ_s des Betonausbruchs]] |
| $\psi_{re}$ | – | – | [[Beiwert ψ_re des Betonausbruchs]] |
| $\psi_{ec}$ | – | – | [[Beiwert ψ_ec des Betonausbruchs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  N_{Rd,c} &= \frac{1}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re} \\
  &= \frac{1}{1.5} \cdot 80.8\,\mathrm{kN} \cdot \frac{226800\,\mathrm{mm}^{2}}{176400\,\mathrm{mm}^{2}} \cdot 1 \cdot 1 \\
  &= 69.2\,\mathrm{kN}
\end{aligned}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  N_{Rd,c} &= \frac{1}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re} \cdot \psi_{ec} \\
  &= \frac{1}{1.5} \cdot 182.2\,\mathrm{kN} \cdot \frac{687300\,\mathrm{mm}^{2}}{324900\,\mathrm{mm}^{2}} \cdot 1 \cdot 1 \cdot 0.97 \\
  &= 248.2\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kegel_schreiben|kegel_schreiben]]

## Themen

- [[Beton auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Stehen die Bolzen näher beieinander als 3 · h_ef, überschneiden sich ihre Kegel,
und nahe an einem Rand fehlt ein Stück. Der Widerstand eines einzelnen wird
darum im Verhältnis der Flächen umgerechnet, und Beiwerte berücksichtigen den
Rand, die Bewehrung und einen Zug neben der Mitte.
