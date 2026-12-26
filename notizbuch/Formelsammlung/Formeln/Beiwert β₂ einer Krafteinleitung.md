---
erzeugt: 5698df4c9ce5
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.6.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 4.6.3.1

*In der Herleitung: «Beiwert für die Schlankheit des Stegs»*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_{w,S}$ | – | mm | Zwischenwert |
| $h_{St}$ | – | mm | Zwischenwert |
| $t_{f,S}$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right] = \max\left[\sqrt{\frac{60 \cdot 6.5\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}}};\ 1\right] = 1.472
$$

## Gebraucht von

- [[Krafteinleitung am Ende eines Profils]]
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

Je gedrungener der Steg, desto weniger weicht er aus. Ab einer Höhe von 60-mal
der Dicke bleibt der Beiwert bei eins.
