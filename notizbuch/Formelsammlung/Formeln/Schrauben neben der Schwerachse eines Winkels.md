---
erzeugt: 4ba165636100
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Abstand der Schrauben von der Schwerachse»*

$$
e_r = \left|w - e_s\right|
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $w$ | Vom Rücken des Winkels zu den Schrauben | mm | Vorgabe |
| $e_s$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_r = \left|w - e_s\right| = \left|45\,\mathrm{mm} - 22.6\,\mathrm{mm}\right| = 22.4\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.knotenblech#Knotenblech.form_schreiben|Knotenblech.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Schwerpunkt eines Winkels liegt nahe am Rücken, die Schrauben sitzen weiter
aussen, weil der Schlüssel neben der Ausrundung Platz braucht. Zieht die Kraft
auf der Schwerachse, bekommen die Schrauben dazu das Moment $N \cdot e_r$: sie
drücken dann auch quer zum Stab.
