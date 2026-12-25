---
erzeugt: 5e7b8904f9bb
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält»*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $z_c$ | – | mm | Zwischenwert |
| $z_t$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

## Gebraucht von

- [[Druck unter einem Flansch neben Ankern]]
- [[Moment in einer Fussplatte am Flansch]]
- [[Zug je Anker einer Reihe]]

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#zug_schreiben|zug_schreiben]]

## Themen

- [[Druck unter dem Flansch]]
- [[Anker auf Zug]]
- [[Biegung der Fussplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Gleichgewicht der Momente um die Mitte des Drucks: das Moment hebt die Platte
an, der Druck der Stütze hält sie mit dem Hebelarm $z_c$ unten. Was übrig bleibt,
ziehen die Anker mit dem Hebelarm $z_t + z_c$.
