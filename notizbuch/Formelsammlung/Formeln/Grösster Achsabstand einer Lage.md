---
erzeugt: be5a4acf1427
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Grösster Achsabstand – 2. Lage»*

$$
s_{2,x} = \frac{s_{2,x,g}}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $s_{2,x,g}$ | Teilung 2. Lage Grundbewehrung | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
s_{2,x} = \frac{s_{2,x,g}}{2} = \frac{150\,\mathrm{mm}}{2} = 75\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

## Im Code

- [[opencivil.nachweis.konstruktive_regeln#KonstruktiveRegeln._teilung|KonstruktiveRegeln._teilung]]

## Themen

- [[Konstruktive Regeln]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegen in einer Lage Grundbewehrung und Zulage, zählt für die Teilung der
grösste Abstand zweier benachbarter Stäbe. Das Werkzeug nimmt an, die
beiden Reihen lägen abwechselnd: jeder Stab der weiter geteilten mitten
zwischen zwei Stäben der enger geteilten – nach Vorgabe, nicht
nachgeschlagen.

Gleich geteilt halbiert die Zulage so den Abstand, $s/2$. Verschieden
geteilt, etwa $s_g = 150$ mm und $s_z = 300$ mm, bekommt nur jede zweite
Lücke einen Stab; der grösste Abstand bleibt die engere Teilung,
$\min(s_g;\ s_z)$. Er wird mit der
[[Grösste Teilung der Hauptbewehrung|grössten Teilung]] verglichen.
