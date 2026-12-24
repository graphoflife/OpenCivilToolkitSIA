---
erzeugt: d39b420d21a9
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 42, (130)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 42, (130)

*In der Herleitung: «Hilfswert je Fuge am Seitenholz»*

$$
k_{\beta,1} = 1.2 \cdot \frac{t_1}{t_{1,1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_1$ | – | mm | Zwischenwert |
| $t_{1,1}$ | – | mm | [[Holzdicke, ab der ein Stabdübel sich biegt]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
k_{\beta,1} = 1.2 \cdot \frac{t_1}{t_{1,1}} = 1.2 \cdot \frac{30\,\mathrm{mm}}{37.6\,\mathrm{mm}} = 0.959
$$

## Gebraucht von

- [[Hilfswerte aller Scherfugen, mehrere Bleche]]

## Im Code

- [[opencivil.verbindungen.mittel.stabduebel#Schlitztrag.hilfswerte_schreiben|Schlitztrag.hilfswerte_schreiben]]

## Themen

- [[Stabdübel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ist das Seitenholz so dünn, dass der Stabdübel gerade bleibt, bricht das Holz
auf seiner ganzen Dicke. Der Widerstand wächst mit der Dicke. Das ist ein
spröder Bruch: das Werkzeug sagt es als Hinweis.
