---
erzeugt: 694a84811fcc
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, 6.4.2.1.1, Tabelle 22", "SIA 265:2012, 6.4.3.1.1, Tabelle 27"]
---
> [!info] Normstellen
> SIA 265:2012, 6.4.2.1.1, Tabelle 22 · SIA 265:2012, 6.4.3.1.1, Tabelle 27

*In der Herleitung: «Schräg zur Faser, geradlinig dazwischen»*

$$
R_{\alpha,d} = R_{0,d} + \left(R_{90,d} - R_{0,d}\right) \cdot \frac{\alpha}{90^{\circ}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $R_{0,d}$ | – | N | [[Widerstand eines Nagels längs der Faser]], [[Widerstand eines vorgebohrten Nagels längs der Faser]] |
| $R_{90,d}$ | – | N | [[Widerstand eines Nagels quer zur Faser]], [[Widerstand eines vorgebohrten Nagels quer zur Faser]] |
| $\alpha$ | – | ° | [[Winkel zwischen Kraft und Faser]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  R_{\alpha,d} &= R_{0,d} + \left(R_{90,d} - R_{0,d}\right) \cdot \frac{\alpha}{90^{\circ}} \\
  &= 1700\,\mathrm{N} + \left(1151\,\mathrm{N} - 1700\,\mathrm{N}\right) \cdot \frac{43.4{}^{\circ}}{90^{\circ}} \\
  &= 1435\,\mathrm{N}
\end{aligned}
$$

## Gebraucht von

- [[Widerstand zweier Nägel an einer Stelle]]

## Im Code

- [[opencivil.verbindungen.mittel.nagel#nageltrag_schreiben|nageltrag_schreiben]]

## Themen

- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen längs und quer geht es geradlinig mit dem Winkel $\alpha$ zwischen
Kraft und Faser. Bei Stabdübeln ist der Übergang dagegen gekrümmt.
