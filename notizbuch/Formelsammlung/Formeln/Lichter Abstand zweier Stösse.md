---
erzeugt: c9acf4046a6e
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.2.6.4, Figur 39"
---
> [!info] Normstelle
> SIA 262:2025, 5.2.6.4, Figur 39

*In der Herleitung: «Lichter Abstand der Stösse, beide Stäbe gleich dick»*

$$
c_s = p_A - 2 \cdot \varnothing_A
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $p_A$ | Abstand der Anker untereinander, längs des Flanschs | mm | Vorgabe |
| $\varnothing_A$ | Durchmesser des gerippten Stabs | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
c_s = p_A - 2 \cdot \varnothing_A = 150\,\mathrm{mm} - 2 \cdot 20\,\mathrm{mm} = 110\,\mathrm{mm}
$$

## Gebraucht von

- [[Rechnerische Überdeckung für die Verankerung]]

## Im Code

- [[opencivil.verbindungen.mittel.anker#lichter_abstand_schreiben|lichter_abstand_schreiben]]

## Themen

- [[Anker auf Zug]]
- [[Länge der Stäbe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben jedem Anker liegt ein Stab des Fundaments, gleich dick angenommen. Vom
Abstand der Anker gehen darum zwei Durchmesser ab. Je enger die Stösse, desto
weniger Beton hält jeden davon.
