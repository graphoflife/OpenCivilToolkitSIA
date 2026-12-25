---
erzeugt: 45eab5d3f05a
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Schub im Schubfeld, ohne die Querkraft der Stütze»*

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $z$ | – | mm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 207.4\,\mathrm{kN}
$$

## Gebraucht von

- [[Schub in einem Stegblech]]

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#schub_schreiben|schub_schreiben]]

## Themen

- [[Schubfeld in der Stütze]]
- [[Naht der Stegbleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen den Flanschen des Trägers muss die Stütze das ganze Kräftepaar als
Querkraft weitergeben. Bei einem Moment von 55 kNm und 29 cm Hebelarm sind das
190 kN, viel mehr als die Querkraft in der Stütze daneben. Diese wirkt meist
entgegen; abgezogen ist sie nicht.
