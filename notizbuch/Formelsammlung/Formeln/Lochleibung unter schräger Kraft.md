---
erzeugt: 0c05f60c5236
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Steg des Trägers: beide Richtungen zusammen»*

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{x,Ed}$ | – | kN | [[Schraubenkraft, elastisch verteilt]] |
| $F_{b,Rd,w,x}$ | – | kN | [[Lochleibungswiderstand]] |
| $F_{z,Ed}$ | – | kN | [[Schraubenkraft, elastisch verteilt]] |
| $F_{b,Rd,w,z}$ | – | kN | [[Lochleibungswiderstand bei kleinem Lochabstand]], [[Lochleibungswiderstand, obere Grenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{41.7\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{33.3\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.556
$$

## Im Code

- [[opencivil.verbindungen.nachweise#Lochleibung|Lochleibung._schraeg]]

## Themen

- [[Lochleibung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der [[Lochleibungswiderstand]] hängt davon ab, wie weit der Rand in Richtung
der Kraft weg ist. Eine schräge Kraft wird darum zerlegt, jede Richtung bekommt
ihren eigenen Rand, und beide zusammen werden quadratisch verglichen, nach
Vorgabe ([[Annahmen]]).
