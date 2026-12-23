---
erzeugt: 6f41f39b0d16
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Widerstandsmoment des Stegs»*

$$
W_A = \frac{t_w \cdot \left(h_w\right)^{2}}{6}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $h_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
W_A = \frac{t_w \cdot \left(h_w\right)^{2}}{6} = \frac{7.1\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}}{6} = 57.3\,\mathrm{cm}^{3}
$$

## Gebraucht von

- [[Normalspannung an der Ausklinkung]]

## Im Code

- [[opencivil.verbindungen.nachweise#Ausklinkung.fall|Ausklinkung.fall]]

## Themen

- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Für ein Rechteck. Ohne Flansche trägt der Steg das Moment allein, und seine
Höhe zählt im Quadrat: eine Ausklinkung, unten 40 mm tief, kostet einen IPE 300
mehr als die Hälfte von dem, was mit dem unteren Flansch noch trug.
