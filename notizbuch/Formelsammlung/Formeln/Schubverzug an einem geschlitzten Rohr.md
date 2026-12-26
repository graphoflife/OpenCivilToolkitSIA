---
erzeugt: 5a9aa8b38879
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Schubverzug: welcher Teil des Rohrs am Ende des Schlitzes trägt»*

$$
U = 1 - \frac{x_S}{l_S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $x_S$ | – | mm | [[Schwerpunkt eines halben Rechteckrohrs]], [[Schwerpunkt eines halben Rundrohrs]] |
| $l_S$ | Länge jeder der vier Nähte am Rohr | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
U = 1 - \frac{x_S}{l_S} = 1 - \frac{37.5\,\mathrm{mm}}{160\,\mathrm{mm}} = 0.766
$$

## Gebraucht von

- [[Zug im geschlitzten Rohr]]

## Im Code

- [[opencivil.verbindungen.nachweise_rohr#RohrAmSchlitz._schubverzug|RohrAmSchlitz._schubverzug]]

## Themen

- [[Rohr am Schlitz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Nur die Wände am Blech geben ihre Kraft direkt an die Nähte ab. Die Wände weiter
weg müssen sie erst dorthin leiten, und das braucht Länge. Je länger die Naht im
Verhältnis zu $x_S$, desto näher kommt $U$ an 1.
