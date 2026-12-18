---
erzeugt: 1a4114b13a30
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Lichter Abstand der Stäbe»*

$$
c_s = s_x - \varnothing_x
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $s_x$ | Teilung der Bewehrung unten in x | mm | Vorgabe |
| $\varnothing_x$ | Durchmesser der Bewehrung unten in x | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
c_s = s_x - \varnothing_x = 150\,\mathrm{mm} - 16\,\mathrm{mm} = 134\,\mathrm{mm}
$$

## Gebraucht von

- [[Rechnerische Überdeckung für die Verankerung]]

## Im Code

- [[opencivil.fundament.konstruktiv#Verankerung.ein_teil|Verankerung.ein_teil]]

## Themen

- [[Verankerung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen zwei Stäben einer Lage bleibt der lichte Abstand frei: die Teilung
weniger ein Durchmesser, im Beispiel $150 - 16 = 134$ mm. Für die Verankerung
zählt er, weil ein Stab seine Kraft über Verbund an den Beton ringsum abgibt;
liegen die Stäbe eng, spaltet der Beton zwischen ihnen leichter. Die Hälfte
des lichten Abstands geht darum neben den Überdeckungen in die
[[Rechnerische Überdeckung für die Verankerung|rechnerische Überdeckung]]
$c_d$ ein (SIA 262:2025, 5.2.5.3).

Gemeint ist der Abstand zwischen den Stäben, nicht die Überdeckung am Rand vor
den Stabenden. Im Beispiel ist seine Hälfte, 67 mm, nicht massgebend: die
Überdeckungen von 50 mm sind kleiner.
