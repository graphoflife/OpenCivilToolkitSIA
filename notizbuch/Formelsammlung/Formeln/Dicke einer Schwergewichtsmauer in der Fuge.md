---
erzeugt: dac9c662a513
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Dicke der Mauer in der Fuge»*

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d_o$ | Breite der Mauer oben | m | Vorgabe |
| $a_V$ | Ausladung der Vorderseite nach unten | m | Vorgabe |
| $a_H$ | Ausladung der Rückseite nach unten | m | Vorgabe |
| $z$ | – | m | Zwischenwert |
| $H$ | Höhe der Mauer von der Sohle bis zur Oberkante | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

## Gebraucht von

- [[Gedrückte Breite der Fuge]]
- [[Grenze der Ausmitte in der Fuge im Gebrauch]]
- [[Grösste Ausmitte in unbewehrtem Beton]]

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#_dicke_schreiben|_dicke_schreiben]]

## Themen

- [[Exzentrischer Druck in der Mauer]]
- [[Klaffende Fuge in der Mauer]]
- [[Abscheren in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Vorder- und Rückseite sind gerade. Darum nimmt die Dicke mit der Tiefe $z$
geradlinig zu, von $d_o$ oben bis zur Breite $B$ an der Sohle, $z = H$. Bei
0.5 m oben und 2.0 m unten sind es auf halber Höhe 1.25 m.
