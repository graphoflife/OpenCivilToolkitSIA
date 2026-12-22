---
erzeugt: d0a981d0842d
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Ausmitte in der Fuge»*

$$
e = \frac{M_{Ed}}{N_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm/m | Zwischenwert |
| $N_{Ed}$ | – | kN/m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#_ausmitte_schreiben|_ausmitte_schreiben]]

## Themen

- [[Exzentrischer Druck in der Mauer]]
- [[Klaffende Fuge in der Mauer]]
- [[Abscheren in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Teil der Mauer über einer Fuge steht auf ihr wie die ganze Mauer auf dem
Boden. Sein Gewicht, der Erddruck auf seine Rückseite und die Last am Kopf
geben $N$ und $M$ um die Mitte der Fuge; $e = M/N$ sagt, wie weit die
Resultierende daneben steht, positiv nach vorn. Drückt nichts, gibt es keine
Ausmitte: die Mauer höbe dort ab, und der Nachweis ist nicht erfüllt.
