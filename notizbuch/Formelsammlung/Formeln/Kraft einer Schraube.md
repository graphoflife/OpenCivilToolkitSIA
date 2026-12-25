---
erzeugt: f074d52afd55
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Kraft der am stärksten belasteten Schraube»*

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{x,Ed}$ | – | kN | [[Schraubenkraft, elastisch verteilt]] |
| $F_{z,Ed}$ | – | kN | [[Schraubenkraft, elastisch verteilt]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(41.7\,\mathrm{kN}\right)^{2} + \left(33.3\,\mathrm{kN}\right)^{2}} = 53.4\,\mathrm{kN}
$$

## Gebraucht von

- [[Kraft, auf mehrere gleiche Teile verteilt]]

## Im Code

- [[opencivil.verbindungen.nachweise#Abscheren._gruppe|Abscheren._gruppe]]
- [[opencivil.verbindungen.nachweise_holz#Stabduebeltrag.in_allen|Stabduebeltrag.in_allen]]

## Themen

- [[Abscheren der Schrauben]]
- [[Stabdübel im Holz]]
- [[Bolzen im Holz]]
- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die waagrechte und die lotrechte Kraft einer Schraube stehen senkrecht
aufeinander. Massgebend ist die Schraube mit der grössten Resultierenden, fast
immer eine an der Ecke des Bilds.
