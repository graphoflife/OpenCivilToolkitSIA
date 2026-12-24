---
erzeugt: c69ab66b2e5c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Moment, weil der Zug in der Achse des ganzen Gurts angreift»*

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{x,Ed}$ | – | kN | [[Zug im Gurt eines Versatzes]] |
| $t_v$ | Tiefe des Einschnitts | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2} = 31.8\,\mathrm{kN} \cdot \frac{40\,\mathrm{mm}}{2} = 0.64\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_versatz#Versatzgurt._rest|Versatzgurt._rest]]

## Themen

- [[Gurt am Versatz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Zug läuft in der Achse des ganzen Gurts, der Rest unter dem Einschnitt liegt
tiefer. Dieser Abstand, die halbe Tiefe des Einschnitts, biegt ihn.
