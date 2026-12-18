---
erzeugt: ac53a4255f9f
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
l_{b,vorh} = l_{g} + l_{s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{g}$ | – | mm | Zwischenwert |
| $l_{s}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
l_{b,vorh} = l_{g} + l_{s} = 0\,\mathrm{mm} + 510\,\mathrm{mm} = 510\,\mathrm{mm}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#Verankerung.ein_teil|Verankerung.ein_teil]]

## Themen

- [[Verankerung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was ein Stab am Rand zum Verankern hat. Gerade zählt die Länge vom
[[Beginn der Verankerung]] bis vor den Rand
([[Gerade Länge der Verankerung]]). Ist der Stab am Rand nach oben gebogen,
zählt der lotrechte Schenkel dazu: zwischen der unteren und der oberen
Überdeckung, an der Höhe des Rands. Ohne obere Bewehrung gilt oben
ebenfalls $c_u$.

Im Beispiel kragt das Fundament 1.1 m über die Stütze aus, $3 \cdot d_v$
sind aber 1.6 m: die Verankerung beginnt erst am Rand. Gerade bleibt
nichts, $l_g = 0$; der Schenkel gibt $600 - 50 - 40 = 510$ mm. Ein gerader
Stab oder ein Endhaken hätte hier keine Länge: es braucht aufgebogene
Stäbe.
