---
erzeugt: b7f5e73fecae
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Schub je Bolzen, auf alle verteilt»*

$$
V_{Ed,1} = \frac{V_{Ed}}{2 \cdot n}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $n$ | Kopfbolzen nebeneinander, in jeder der zwei Reihen | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
V_{Ed,1} = \frac{V_{Ed}}{2 \cdot n} = \frac{80\,\mathrm{kN}}{2 \cdot 2} = 20\,\mathrm{kN}
$$

## Gebraucht von

- [[Zug und Schub im Schaft eines Kopfbolzens]]

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#schub_schreiben|schub_schreiben]]

## Themen

- [[Stahl der Kopfbolzen]]
- [[Beton auf Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Alle Bolzen sind an derselben steifen Platte und verschieben sich gleich viel,
also teilen sie sich die Querkraft gleichmässig.
