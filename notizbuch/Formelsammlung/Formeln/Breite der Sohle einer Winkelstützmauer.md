---
erzeugt: c156ef0c7a9e
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Breite der Sohle»*

$$
B = l_V + d_u + l_H
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_V$ | Länge der Fussplatte vor der Wand | m | Vorgabe |
| $d_u$ | Dicke der Wand unten, an der Fussplatte | m | Vorgabe |
| $l_H$ | Länge der Fussplatte hinter der Wand | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

## Gebraucht von

- [[Gewicht der Fussplatte einer Stützmauer]]
- [[Grenzausmitte des Kippens am Streifen]]
- [[Grösste Pressung im Kern]]
- [[Kernweite am Streifen]]
- [[Kleinste Pressung im Kern]]
- [[Relative Steifigkeit]]

## Im Code

- [[opencivil.stuetzmauer.herleitung#breite_schreiben|breite_schreiben]]

## Themen

- [[Stützmauer]]
- [[Kippen]]
- [[Resultierende im Kern]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Sohle reicht von der Vorderkante der Fussplatte bis zu ihrem hinteren
Ende: der Teil vor der Wand, die Wand selbst mit ihrer Dicke unten und der
Teil hinter ihr. Der hintere ist meist der längste: auf ihm liegt der Boden,
der die Mauer hält. Nach vorn verschiebt die Platte die Vorderkante von der
Resultierenden weg, das hilft gegen das [[Kippen]] und verteilt die
Pressung. Im Beispiel sind es 3.1 m, gut drei Viertel der Höhe von 4 m.
