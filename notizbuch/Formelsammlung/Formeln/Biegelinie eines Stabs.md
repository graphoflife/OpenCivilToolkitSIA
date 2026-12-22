---
erzeugt: f3225493ffa9
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Biegelinie und Längsverschiebung»*

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

## Im Code

- [[opencivil.stabwerk.art#Ansatz.schreiben|Ansatz.schreiben]]

## Themen

- [[Steifigkeitsmethode]]
- [[Balkensystem analytisch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Krümmung ist das Moment durch die [[Biegesteifigkeit]], die Dehnung die
Normalkraft durch die [[Dehnsteifigkeit]]. Integriert vom Anfang des Stabs
aus, mit dessen Verschiebung und Drehung aus der Lösung, ergibt sich die
Biegelinie; am Ende trifft sie die Verschiebung des Endes.

Die Durchbiegung $w$ zählt gegenüber den Auflagern, beim Kragarm über die
doppelte Länge; so misst die Norm, die Herleitung nennt die Stelle. Stäbe,
die in einer Flucht stossen, gelten dafür als ein Balken: ein Knoten im Feld
ändert nichts. Hängt an einem Knoten noch ein anderer Stab, sieht man nicht,
ob er trägt oder getragen wird. Dann gilt das Feld mit dem kleineren $L/w$.

Die Richtwerte der SIA 260:2013, Anhang A, Tabelle 3 gelten je nach Lastfall
und mit den Langzeitwirkungen. $w$ ist ein Kurzzeitwert, mit dem
eingesetzten E und dem ungerissenen Querschnitt. Beim Beton ist das die
untere Grenze: Risse und Kriechen machen den Balken weicher.
