---
erzeugt: e40759ffda65
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Fliesslinien um das Blech, an den Rändern der Wand gelenkig»*

$$
F_{Rd} = 2 \cdot m_{Rd} \cdot \left(\frac{\ell}{a_1} + 2 \cdot n_E \cdot \sqrt{\frac{b_1}{a_1}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $m_{Rd}$ | – | kN | [[Fliessmoment einer Wand]] |
| $\ell$ | – | mm | Zwischenwert |
| $a_1$ | – | mm | [[Abstand eines Blechs zum Halt einer Wand]] |
| $n_E$ | – | – | Zwischenwert |
| $b_1$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  F_{Rd} &= 2 \cdot m_{Rd} \cdot \left(\frac{\ell}{a_1} + 2 \cdot n_E \cdot \sqrt{\frac{b_1}{a_1}}\right) \\
  &= 2 \cdot 8.45\,\mathrm{kN} \cdot \left(\frac{200\,\mathrm{mm}}{85\,\mathrm{mm}} + 2 \cdot 2 \cdot \sqrt{\frac{180\,\mathrm{mm}}{85\,\mathrm{mm}}}\right) \\
  &= 138.1\,\mathrm{kN}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieeinleitung|Freieeinleitung._biegung]]

## Themen

- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zieht ein Blech an einer dünnen Wand, bildet sich darum ein Dach aus
Knicklinien. Entlang dieser Linien fliesst der Stahl, und die Arbeit der Kraft
ist gleich der Arbeit in den Linien. Die Form mit der kleinsten Kraft gibt die
Formel: ein Anteil längs des Blechs und je Ende einer, wo die Wand weitergeht.
An ihren Rändern gilt die Wand als gelenkig, das liegt auf der sicheren Seite.
