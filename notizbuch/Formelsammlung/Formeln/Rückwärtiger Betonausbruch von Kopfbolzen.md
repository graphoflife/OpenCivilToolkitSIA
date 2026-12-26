---
erzeugt: b748d80338e6
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.2.4, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.2.4, aus zweiter Hand

*In der Herleitung: «Bis die Bolzen den Beton nach hinten ausbrechen»*

$$
V_{Rd,cp} = \frac{k_8}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_8$ | – | – | Zwischenwert |
| $\gamma_c$ | Teilsicherheitsbeiwert für Beton | – | Vorgabe |
| $N^{0}_{Rk,c}$ | – | kN | [[Betonausbruch eines Kopfbolzens]] |
| $A_{c,N}$ | – | mm² | [[Fläche der Kegel mehrerer Kopfbolzen]] |
| $A^{0}_{c,N}$ | – | mm² | [[Fläche des Kegels eines Kopfbolzens]] |
| $\psi_s$ | – | – | [[Beiwert ψ_s des Betonausbruchs]] |
| $\psi_{re}$ | – | – | [[Beiwert ψ_re des Betonausbruchs]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  V_{Rd,cp} &= \frac{k_8}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re} \\
  &= \frac{2}{1.5} \cdot 80.8\,\mathrm{kN} \cdot \frac{313200\,\mathrm{mm}^{2}}{176400\,\mathrm{mm}^{2}} \cdot 1 \cdot 1 \\
  &= 191.2\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.mittel.kopfbolzen#kegel_schreiben|kegel_schreiben]]

## Themen

- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Kurze, steife Bolzen drehen sich unter einer Querkraft und hebeln hinter sich
einen Kegel aus dem Beton. Er ist derselbe wie unter Zug, für alle Bolzen
zusammen; ab 60 mm Tiefe braucht es dafür die doppelte Kraft.
