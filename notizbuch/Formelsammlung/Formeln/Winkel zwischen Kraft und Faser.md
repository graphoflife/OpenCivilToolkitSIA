---
erzeugt: 04809e2ad764
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Winkel der Kraft zur Faser»*

$$
\alpha = \arctan\frac{F_{z,Ed}}{F_{x,Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{z,Ed}$ | – | kN | [[Schraubenkraft, elastisch verteilt]] |
| $F_{x,Ed}$ | – | kN | [[Schraubenkraft, elastisch verteilt]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\alpha = \arctan\frac{F_{z,Ed}}{F_{x,Ed}} = \arctan\frac{3\,\mathrm{kN}}{7.6\,\mathrm{kN}} = 21.6{}^{\circ}
$$

## Gebraucht von

- [[Beiwert mehrerer Stabdübel hintereinander]]
- [[Widerstand eines Nagels schräg zur Faser]]

## Im Code

- [[opencivil.verbindungen.nachweise_holz#Stabduebeltrag._winkel|Stabduebeltrag._winkel]]

## Themen

- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]
- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Aus $N$ und dem Moment kommt der Anteil längs der Faser, aus $V$ und dem Moment
der quer dazu. Jeder Stabdübel hat darum seinen eigenen Winkel und seinen
eigenen Widerstand.
