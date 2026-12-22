---
erzeugt: b554203e31d4
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Dicke der Wand am Schnitt»*

$$
h_s = d_u - \left(d_u - d_o\right) \cdot \frac{s}{H - h_F}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d_u$ | Dicke der Wand unten, an der Fussplatte | m | Vorgabe |
| $d_o$ | Dicke der Wand oben | m | Vorgabe |
| $s$ | – | m | Zwischenwert |
| $H$ | Höhe der Mauer von der Sohle bis zur Oberkante | m | Vorgabe |
| $h_F$ | Dicke der Fussplatte | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
h_s = d_u - \left(d_u - d_o\right) \cdot \frac{s}{H - h_F} = 0.5\,\mathrm{m} - \left(0.5\,\mathrm{m} - 0.3\,\mathrm{m}\right) \cdot \frac{0\,\mathrm{m}}{5\,\mathrm{m} - 0.6\,\mathrm{m}} = 0.5\,\mathrm{m}
$$

## Gebraucht von

- [[Statische Höhe]]

## Im Code

- [[opencivil.stuetzmauer.beton#hoehe_schreiben|hoehe_schreiben]]

## Themen

- [[Biegung]]
- [[Querkraft]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ist die Wand oben dünner als am Fuss, nimmt ihre Dicke geradlinig ab. Im
Abstand $s$ vom Anschnitt fehlt darum der Anteil $s/(H - h_F)$ des
Unterschieds. Mit $d_u$ = 0.5 m, $d_o$ = 0.3 m und einer 4.4 m hohen Wand
bleiben auf halber Höhe 0.4 m. Das Moment nimmt nach oben viel schneller ab
als die Dicke; darum entscheidet meist trotzdem der Fuss.
