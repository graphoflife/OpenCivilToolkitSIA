---
erzeugt: b2c18c46d00d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was der Streifen unter einem Flansch trägt»*

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_f$ | – | mm | Zwischenwert |
| $d_f$ | – | mm | Zwischenwert |
| $f_{Rd}$ | – | N/mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd} = 300\,\mathrm{mm} \cdot 162.8\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 906.9\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Einspanndruck.fall|Einspanndruck.fall]]

## Themen

- [[Druck unter dem Flansch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Platte verteilt den Druck eines Flanschs auf einen Streifen, der ringsum $c$
breiter ist als er. Der Druck unter dem Steg zählt nicht: das liegt auf der
sicheren Seite.
