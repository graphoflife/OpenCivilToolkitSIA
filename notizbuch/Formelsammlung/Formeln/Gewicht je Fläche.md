---
erzeugt: c021f9f471ca
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Gewicht von Fundament und Auflast, gleichmässig über die Sohle»*

$$
g_m = \frac{G}{A}
$$

*In der Herleitung: «Gewicht von Fundament und Auflast, gleichmässig über die Sohle»*

$$
g_m = \frac{G}{B}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $G$ | – | kN | Zwischenwert |
| $A$ | – | m² | Zwischenwert |
| $B$ | Breite der Sohle | m | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
g_m = \frac{G}{A} = \frac{152.5\,\mathrm{kN}}{5.72\,\mathrm{m}^{2}} = 26.7\,\mathrm{kN}/\mathrm{m}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
g_m = \frac{G}{B} = \frac{42\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} = 21\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Gebraucht von

- [[Moment oben am Anschnitt]]

## Im Code

- [[opencivil.fundament.biegung#ObereBewehrung.ein_teil|ObereBewehrung.ein_teil]]

## Themen

- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wo die Fuge klafft, drückt unter einem Teil der Sohle kein Boden mehr dagegen:
das Gewicht von Fundament und Auflast darüber hängt am Fundament und belastet
es von oben. Wie viel auf einen Quadratmeter fällt, nimmt das Werkzeug
gleichmässig an – das ganze [[Gewicht an der Sohle]] geteilt durch die
[[Fläche der Sohle]], nach Vorgabe, nicht nachgeschlagen. Im Beispiel
$152.5/5.72 = 26.7$ kN/m²; beim Streifen $G/B$, je Meter.

Wo Fundament oder Auflast ungleich hoch sind, etwa beim Anzug, glättet der
Mittelwert das. Mit $g_m$ rechnet das [[Moment oben am Anschnitt]].
