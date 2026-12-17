---
erzeugt: 67aaf51edf76
art: thema
tags: [thema]
---
> [!abstract] Balkensysteme analytisch
> 8 Formeln, in der Folge, in der gerechnet wird.

## Formeln

1. [[Verhältnisse ohne Einheiten]]
2. [[Steifigkeitsmatrix eines Stabs der Länge ℓ]]
3. [[Drehung in die Achsen des Stabs]]
4. [[Arbeitsgleiche Knotenkräfte, genau]]
5. [[Gleichungssystem der Steifigkeitsmethode]]
6. [[Vorgegebene Verschiebungen der Lager]]
7. [[Schnittgrössen längs eines Stabs]]
8. [[Biegelinie eines Stabs]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Dasselbe ebene Stabwerk wie das [[Steifigkeitsmethode|Balkensystem]], nur
mit Zeichen statt Zahlen: Knoten auf Vielfachen von $L$, je Stab ein
Vielfaches von $EI$ und $EA$, Lasten als Vielfache von $q$, $F$ und $M$.
Gerechnet wird [[Verhältnisse ohne Einheiten|ohne Einheiten]] und genau –
mit Brüchen und Wurzeln statt Kommazahlen –, sodass am Ende Formeln stehen,
etwa $qL^2/8$ in der Mitte eines Balkens unter $q$.

Der Weg ist der der Steifigkeitsmethode: die
[[Steifigkeitsmatrix eines Stabs der Länge ℓ|Steifigkeitsmatrix]] je Stab,
[[Drehung in die Achsen des Stabs|gedreht]] und zusammengesetzt, die Lasten
als [[Arbeitsgleiche Knotenkräfte, genau|arbeitsgleiche Knotenkräfte]],
gelöst nach Gauss mit Brüchen von Polynomen. Danach je Stab die
[[Schnittgrössen längs eines Stabs|Schnittgrössen]] und die
[[Biegelinie eines Stabs|Biegelinie]], als Polynome in $x$.

Wo eine Grösse am grössten ist, steht nur, wo die Stelle nicht davon
abhängt, wie die Zeichen zueinander stehen. Unter $q$ und $F$ zugleich liegt
das grösste Moment je nach $F/(qL)$ anderswo – dann steht keine Stelle da,
bis «Vereinfachen» das Verhältnis festlegt.
