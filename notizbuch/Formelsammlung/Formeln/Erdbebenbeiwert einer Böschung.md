---
erzeugt: afddceaf3352
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2"
---
> [!info] Normstelle
> SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2

*In der Herleitung: «Beiwert der waagrechten Ersatzkraft A = k\_h · G\_k»*

$$
k_h = \frac{\gamma_f \cdot a_{gd} \cdot S}{g \cdot q_a \cdot q_h}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_f$ | Bedeutungsbeiwert | – | Zwischenwert |
| $a_{gd}$ | Bemessungswert der Bodenbeschleunigung | m/s² | Zwischenwert |
| $S$ | Bodenparameter | – | Zwischenwert |
| $g$ | Erdbeschleunigung | m/s² | Zwischenwert |
| $q_a$ | Verhaltensbeiwert | – | Zwischenwert |
| $q_h$ | Beiwert für die Ausdehnung des Bruchkörpers | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
k_h = \frac{\gamma_f \cdot a_{gd} \cdot S}{g \cdot q_a \cdot q_h} = \frac{1.2 \cdot 1\,\mathrm{m}/\mathrm{s}^{2} \cdot 1.45}{10\,\mathrm{m}/\mathrm{s}^{2} \cdot 1.5 \cdot 1.5} = 0.077
$$

## Im Code

- [[opencivil.boeschung.erdbeben#schreiben|schreiben]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Erdbeben schwingt der Boden mit; wie stark das einen Gleitkörper
schiebt, fasst SIA 267:2013 in einer waagrechten Ersatzkraft zusammen,
einem Bruchteil $k_h$ seines Gewichts $G_k$ (7.5.2.1, Gl. (23)). Die
Bodenbeschleunigung $a_{gd}$ der Zone, der Bodenparameter $S$ des Baugrunds
und der Bedeutungsbeiwert $\gamma_f$ der Bauwerksklasse kommen aus
SIA 261:2020, wie beim Ersatzkraftverfahren eines Gebäudes.

Zwei Beiwerte teilen die Kraft (7.5.2.2). $q_a$ hängt davon ab, wie weit
sich Böschung oder Wand verschieben dürfen: wer etwas Bewegung zulässt,
rechnet mit weniger Kraft (Tabelle 2). $q_h$ hängt von der Grösse des
Bruchkörpers ab: in einem grossen schwingt nicht alles zugleich in dieselbe
Richtung (Tabelle 3).

Die lotrechte Komponente, die Hälfte der waagrechten (Gl. (24)), ändert die
Stabilität meist wenig; das Werkzeug lässt sie weg, wie es 7.5.2.1 in der
Regel erlaubt.

Beispiel: Zone Z2 mit $a_{gd} = 1.0$ m/s², Baugrund C mit $S = 1.45$,
Bauwerksklasse II mit $\gamma_f = 1.2$ und $q_a = q_h = 1.5$ geben
$k_h = 1.2 \cdot 1.0 \cdot 1.45 / (10 \cdot 1.5 \cdot 1.5) = 0.077$: jede
Lamelle trägt waagrecht 7.7 % ihres Gewichts
([[Ersatzkraft einer Lamelle im Erdbeben]]).
