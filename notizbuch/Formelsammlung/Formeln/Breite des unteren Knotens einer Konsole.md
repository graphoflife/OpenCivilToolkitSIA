---
erzeugt: db230594d2e0
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So breit drückt die Strebe unten in die Stütze»*

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{Ed}$ | – | kN | Zwischenwert |
| $b$ | Breite der Konsole | mm | Vorgabe |
| $f_{c,S}$ | – | N/mm² | [[Druckfestigkeit einer Strebe]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}} = \frac{250\,\mathrm{kN}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}} = 75.8\,\mathrm{mm}
$$

## Gebraucht von

- [[Hebelarm der Last auf einer Konsole]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#gleichgewicht_schreiben|gleichgewicht_schreiben]]

## Themen

- [[Schräge Strebe]]
- [[Zugband]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unten biegt die Strebe in die Stütze um: ihre senkrechte Kraft geht als Druck
nach unten weiter. Der Streifen a_1 ist so breit, dass der Beton über die Breite
b gerade seine Festigkeit erreicht. Seine Mitte liegt damit um a_1/2 innerhalb
des Anschnitts, und der Hebelarm der Last wächst um dieses Stück.
