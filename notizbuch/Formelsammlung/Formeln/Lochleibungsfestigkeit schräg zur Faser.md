---
erzeugt: 42f71e590361
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.4.3, Tabelle 18"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.4.3, Tabelle 18

*In der Herleitung: «Schräg zur Faser, geradlinig dazwischen»*

$$
f_{h,2,\alpha,k} = f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{h,2,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |
| $f_{h,2,90,k}$ | – | N/mm² | [[Lochleibungsfestigkeit quer zur Faser]] |
| $\alpha_2$ | – | ° | [[Winkel zwischen Kraft und Faser im zweiten Holz]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{h,2,\alpha,k} &= f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}} \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} + \left(17.92\,\mathrm{N}/\mathrm{mm}^{2} - 27.42\,\mathrm{N}/\mathrm{mm}^{2}\right) \cdot \frac{90{}^{\circ}}{90^{\circ}} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Holzdicke, ab der ein Stabdübel sich biegt]]
- [[Seitenholz an Holz, ab dem der Stift sich biegt]]
- [[Zweites Holz an Holz, volle Dicke]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#_lochleibung_schreiben|_lochleibung_schreiben]]

## Themen

- [[Bolzen im Holz]]
- [[Stabdübel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zwischen längs und quer wird geradlinig nach dem Winkel übergeleitet. Der
äusserste Stabdübel eines Anschlusses mit Moment wird fast immer schräg
beansprucht.
