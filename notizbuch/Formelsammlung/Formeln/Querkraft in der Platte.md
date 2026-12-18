---
erzeugt: c57e5b0a02db
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querkraft am Schnitt»*

$$
V_{Ed} = q \cdot l_V
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $q$ | – | kN/m² | [[Pressung über die Einzugsbreite]] |
| $l_V$ | – | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Ed} = q \cdot l_V = 40\,\mathrm{kN}/\mathrm{m}^{2} \cdot 3.804\,\mathrm{m} = 152.1\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.fundament.querkraft#QuerkraftPlatte.ein_teil|QuerkraftPlatte.ein_teil]]

## Themen

- [[Querkraft der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegt ein Streifenfundament als Vertiefung in einer Bodenplatte, prüft das
Werkzeug die Platte daneben auf Querkraft, sinngemäss wie den Schnitt beim
[[Durchstanzen der Bodenplatte]]: $0.5 \cdot d_v$ innerhalb der
einspringenden Ecke, mit der Last der Wand gleichmässig über die
Einzugsbreite $b_E$ verteilt ([[Pressung über die Einzugsbreite]]). Diese
Übertragung auf den Streifen ist nach Vorgabe, nicht nachgeschlagen.

Durch den Schnitt geht die Pressung auf der Länge $l_V$ jenseits von ihm,
je Meter Wand. Liegt die Platte auf beiden Seiten, reicht $l_V$ bis
$b_E/2$ von der Achse; liegt sie nur auf einer Seite, beginnt die
Einzugsbreite am freien Rand des Fundaments. Im Beispiel, einer Aussenwand
mit der Platte innen: $40\,\mathrm{kN/m^2} \cdot 3.804\,\mathrm{m} = 152.1$ kN/m.
Endet die Einzugsbreite vor dem Schnitt, geht keine Querkraft durch die
Platte.
