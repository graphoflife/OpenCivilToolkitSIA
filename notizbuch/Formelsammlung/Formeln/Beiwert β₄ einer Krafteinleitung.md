---
erzeugt: f96f592be229
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.3.1

*In der Herleitung: «Beiwert für die Druckspannung in der Stütze»*

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_S$ | Längsdruckspannung in der Stütze am Knoten, bezogen auf f\_y/γ\_M1 | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right] = \min\left[1.5 - 1;\ 1\right] = 0.5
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

Steht der Flansch der Stütze schon unter Druck, bleibt dem Steg weniger Reserve.
Voll ausgenützt gilt der halbe Widerstand. Die App rechnet mit voll, solange
niemand η_S kleiner setzt: das liegt auf der sicheren Seite.
