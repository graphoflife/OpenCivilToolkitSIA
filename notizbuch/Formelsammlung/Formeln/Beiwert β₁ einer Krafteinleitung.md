---
erzeugt: 7d02b8fc9915
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.3.1

*In der Herleitung: «Beiwert für die Schlankheit des Flanschs»*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{St}$ | – | mm | Zwischenwert |
| $t_{f,S}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right] = \min\left[\sqrt[4]{\frac{200\,\mathrm{mm} / 2}{5 \cdot 10\,\mathrm{mm}}};\ 1.25\right] = 1.189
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

Ein breiter, dünner Flansch biegt sich weg und lädt die Kraft enger in den Steg
ab; ein schmaler hält ihn fester. Der Beiwert misst das an der Schlankheit des
halben Flanschs. Er hilft höchstens um einen Viertel.
