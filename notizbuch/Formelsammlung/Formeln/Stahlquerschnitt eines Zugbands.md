---
erzeugt: 1fca3cd81d59
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Querschnitt des Zugbands»*

$$
A_s = n \cdot \frac{\pi \cdot \left(\varnothing\right)^{2}}{4}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n$ | Stäbe des Zugbands | – | Vorgabe |
| $\varnothing$ | Durchmesser der Stäbe des Zugbands | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_s = n \cdot \frac{\pi \cdot \left(\varnothing\right)^{2}}{4} = 4 \cdot \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4} = 616\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Biegewiderstand der Querwand eines Köchers]]
- [[Druckzone der Querwand eines Köchers]]
- [[Zugwiderstand der senkrechten Stäbe eines Köchers]]
- [[Zugwiderstand eines Zugbands]]

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung|_StaebeUnten.flaeche_schreiben]]
- [[opencivil.verbindungen.nachweise_koecher#staebe_schreiben|staebe_schreiben]]
- [[opencivil.verbindungen.nachweise_stabwerk#Zugbandzug.im_stabwerk|Zugbandzug.im_stabwerk]]

## Themen

- [[Zugband]]
- [[Stäbe unten im Träger]]
- [[Verankerung der Stäbe unten]]
- [[Biegung der Querwand]]
- [[Senkrechte Stäbe des Köchers]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stäbe liegen oben in einer Lage. Eine liegende Schlaufe hat zwei Schenkel
und zählt als zwei Stäbe.
