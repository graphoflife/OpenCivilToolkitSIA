---
erzeugt: e81df5538ea1
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.2.4, (57)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.2.4, (57)

*In der Herleitung: «Beiwert der Ausmitte»*

$$
k_e = \frac{1}{1 + \frac{e_u}{b}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $e_u$ | – | m | [[Ausmitte der Stützenlast]] |
| $b$ | – | m | [[Durchmesser des flächengleichen Kreises]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
k_e = \frac{1}{1 + \frac{e_u}{b}} = \frac{1}{1 + \frac{0.525\,\mathrm{m}}{1.016\,\mathrm{m}}} = 0.659
$$

## Gebraucht von

- [[Durchstanzwiderstand]]
- [[Durchstanzwiderstand der Platte]]

## Im Code

- [[opencivil.fundament.durchstanzen#_k_e_schreiben|_k_e_schreiben]]

## Themen

- [[Durchstanzen]]
- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Überträgt die Stütze ein Moment, verteilt sich die Querkraft nicht
gleichmässig über den Nachweisschnitt: eine Seite wird stärker beansprucht und
versagt zuerst. Statt mit dieser ungleichen Verteilung rechnet man mit
gleichmässiger Beanspruchung auf einem kürzeren Umfang, $k_e \cdot u$
(SIA 262:2025, 4.3.6.2.4, (57)). Wie viel wegfällt, sagt das Verhältnis der
[[Ausmitte der Stützenlast]] $e_u$ zum
[[Durchmesser des flächengleichen Kreises]] $b$: im Beispiel
$1/(1 + 0.525/1.016) = 0.659$, ein Drittel des Umfangs fällt weg.

Ohne Moment ist $k_e = 1$. Am Fundament rechnet das Werkzeug $k_e$ stets aus
der Ausmitte, nicht mit einem Näherungswert; je grösser der Schnitt, desto
weniger schadet dieselbe Ausmitte.
