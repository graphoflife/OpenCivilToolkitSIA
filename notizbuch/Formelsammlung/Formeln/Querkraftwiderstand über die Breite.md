---
erzeugt: 00a0704dca7a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querkraftwiderstand über die ganze Breite»*

$$
V_{Rd} = v_{Rd} \cdot B_y
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $v_{Rd}$ | – | kN/m | [[Querkraftwiderstand je Meter Breite]] |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Rd} = v_{Rd} \cdot B_y = 407\,\mathrm{kN}/\mathrm{m} \cdot 2.2\,\mathrm{m} = 895.5\,\mathrm{kN}
$$

## Im Code

- [[opencivil.fundament.querkraft#Querkraft.ein_teil|Querkraft.ein_teil]]

## Themen

- [[Querkraft]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Widerstand ohne Querkraftbewehrung ist ein Wert je Meter, $v_{Rd}$
([[Querkraftwiderstand ohne Querkraftbewehrung]]). Im Schnitt des
Einzelfundaments wirkt aber die Querkraft der ganzen Breite: die Pressung
jenseits des Schnitts, über die volle Sohle quer zu ihm. Darum zählt auch
der Widerstand über die ganze Breite, bei einem Schnitt quer zu x über
$B_y$. Im Beispiel: $407\,\mathrm{kN/m} \cdot 2.2\,\mathrm{m} = 895.5$ kN.

Das setzt voraus, dass die Bewehrung über die ganze Sohle liegt und jeder
Meter gleich trägt – nach Vorgabe, nicht nachgeschlagen. Auch die Dehnung
in $v_{Rd}$ rechnet darum mit dem Moment je Meter, gemittelt über die
Breite; fällt beim Anzug die Oberseite auch quer zum Schnitt, zählt ein
gemitteltes $d_v$. Der Streifen braucht die Zeile nicht: er rechnet ohnehin
je Meter.
