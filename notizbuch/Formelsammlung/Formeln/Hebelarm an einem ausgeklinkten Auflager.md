---
erzeugt: ef781e388d0a
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung»*

$$
a = a_c + e_h + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_c$ | Abstand des Lagers von der Ausklinkung | mm | Vorgabe |
| $e_h$ | – | mm | Zwischenwert |
| $h$ | Höhe der Nase | mm | Vorgabe |
| $d$ | – | mm | Zwischenwert |
| $H_{Ed}$ | – | kN | Zwischenwert |
| $F_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  a &= a_c + e_h + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 100\,\mathrm{mm} + 115\,\mathrm{mm} + \left(350\,\mathrm{mm} - 308\,\mathrm{mm}\right) \cdot \frac{40\,\mathrm{kN}}{200\,\mathrm{kN}} \\
  &= 223.4\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Höhe des Druckknotens eines Stabwerks]]
- [[Winkel der Strebe eines Stabwerks]]
- [[Zug im Zugband eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#gleichgewicht_schreiben|gleichgewicht_schreiben]]

## Themen

- [[Schräge Strebe]]
- [[Zugband]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Weg der Auflagerkraft bis zur Mitte der Bügel, an denen die Strebe oben
endet: vom Lager bis zur Ausklinkung und weiter bis zur Mitte der Aufhängung.
Die waagrechte Kraft H greift unten am Lager an, das Zugband liegt etwas höher;
ihr kleines Moment H · (h − d) wirkt, als stünde das Lager um H/F · (h − d)
weiter vorn.
