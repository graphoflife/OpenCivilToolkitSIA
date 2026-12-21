---
erzeugt: f2a141c41686
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Statische Höhe der Bodenplatte, bis zur Mitte ihrer unteren Lagen»*

$$
d_P = h_P - c_u - \varnothing_P
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_P$ | Dicke der Bodenplatte | m | Vorgabe |
| $c_u$ | Überdeckung unten | mm | Vorgabe |
| $\varnothing_P$ | Durchmesser der Bewehrung unten in der Bodenplatte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
d_P = h_P - c_u - \varnothing_P = 0.3\,\mathrm{m} - 50\,\mathrm{mm} - 12\,\mathrm{mm} = 238\,\mathrm{mm}
$$

## Gebraucht von

- [[Durchstanzwiderstand der Platte]]

## Im Code

- [[opencivil.fundament.gemeinsam#d_platte_schreiben|d_platte_schreiben]]

## Themen

- [[Durchstanzen der Bodenplatte]]
- [[Querkraft der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Um die Stütze wird die Bodenplatte wie eine umgekehrte Flachdecke
beansprucht: der Boden drückt von unten, die Stütze hält von oben dagegen.
Um die Vertiefung zieht darum die Unterseite, und die untere Bewehrung der
Platte trägt. Die statische Höhe misst von der Oberseite bis zur Mitte der
beiden unteren Lagen; haben beide den Durchmesser $\varnothing_P$, liegt
diese Mitte $c_u + \varnothing_P$ über der Unterkante.

Im Beispiel: $300 - 50 - 12 = 238$ mm. Mit $d_P$ rechnen beim
[[Durchstanzen der Bodenplatte]] die [[Rotation des Fundaments|Rotation]] und
der [[Durchstanzwiderstand der Platte]], am Streifen die
[[Querkraft der Bodenplatte]], dort für $d$ wie für $d_v$.
