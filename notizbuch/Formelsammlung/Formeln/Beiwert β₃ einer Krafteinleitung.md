---
erzeugt: 5f0f451fe804
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.3.1

*In der Herleitung: «Beiwert für die Länge, auf der die Kraft angreift»*

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{f,T}$ | – | mm | Zwischenwert |
| $h_{St}$ | – | mm | Zwischenwert |
| $t_{f,S}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right] = \min\left[1 + \frac{10.7\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}};\ 1.5\right] = 1.059
$$

## Gebraucht von

- [[Krafteinleitung am Ende eines Profils]]
- [[Krafteinleitung von beiden Seiten]]
- [[Krafteinleitung, bis der Steg ausweicht]]

## Im Code

- [[opencivil.verbindungen.mittel.krafteinleitung#ausweichen_schreiben|ausweichen_schreiben]]

## Themen

- [[Verbindungen]]
- [[Steg hinter einem Blech]]
- [[Druck von beiden Seiten]]
- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Greift die Kraft auf einer grösseren Länge an, verteilt sie sich im Steg besser.
Beim Rahmenknoten ist die Länge nur die Dicke des Trägerflanschs, der Beiwert
also fast eins.
