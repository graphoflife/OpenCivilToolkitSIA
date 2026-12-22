---
erzeugt: 2e671b6a2eb7
art: thema
tags: [thema]
---
> [!abstract] Schnee und Wind
> 14 Formeln, in der Folge, in der gerechnet wird.

## Formeln

1. [[Bezugshöhe der Schneelast]]
2. [[Schneelast auf dem Gelände]]
3. [[Dachformbeiwert nach der Neigung]]
4. [[Schneelast auf dem Dach]]
5. [[Reduktionsbeiwerte des Schnees]]
6. [[Profilbeiwert des Winds]]
7. [[Staudruck des Winds]]
8. [[Winddruck auf eine Fläche]]
9. [[Windkraft auf das Gebäude]]
10. [[Dachformbeiwert grosser flacher Dächer]]
11. [[Länge des Dreiecks am Höhensprung]]
12. [[Schneelast am Höhensprung]]
13. [[Schneehöhe auf dem Dach]]
14. [[Schneeüberhang am Dachrand]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die App «Schnee und Wind» rechnet die Lasten, die ein Gebäude von aussen
bekommt: den Schnee nach SIA 261:2020, Kapitel 5, und den Wind nach
Kapitel 6 mit dem Anhang C. Sie führt keinen Nachweis: heraus kommen charakteristische
Lasten für ein Tragwerk.

Der Schnee, in dieser Folge:

- aus der Meereshöhe und dem Zuschlag der Karte die Bezugshöhe
  ([[Bezugshöhe der Schneelast]]), daraus die Last auf waagrechtem Gelände
  ([[Schneelast auf dem Gelände]]);
- je Dachseite der Beiwert ihrer Neigung
  ([[Dachformbeiwert nach der Neigung]]) oder eines grossen Dachs
  ([[Dachformbeiwert grosser flacher Dächer]]) und die Last
  ([[Schneelast auf dem Dach]]), beim Satteldach dazu die beiden Bilder, in
  denen der Wind eine Seite halb freigeblasen hat;
- neben einem höheren Bau das Dreieck an seiner Wand
  ([[Schneelast am Höhensprung]]);
- über 800 m der Überhang am Dachrand ([[Schneeüberhang am Dachrand]]);
- die Beiwerte für die Kombinationen ([[Reduktionsbeiwerte des Schnees]]).

Über 2000 m gelten die Bestimmungen der Norm nicht (5.1.4); die App rechnet
dort nicht und sagt es. Nicht gerechnet sind aneinandergereihte Satteldächer
und Tonnendächer (Figur 3).

Der Wind:

- aus der Höhe und der Umgebung der Beiwert des Profils
  ([[Profilbeiwert des Winds]]), mit dem Wert der Karte der Staudruck am
  höchsten Punkt ([[Staudruck des Winds]]);
- je Windrichtung Druck und Sog auf jede Wand und Dachfläche, aussen und
  innen ([[Winddruck auf eine Fläche]]);
- die Kräfte auf das ganze Gebäude, quer, längs und lotrecht
  ([[Windkraft auf das Gebäude]]).

Die Beiwerte des Anhangs C gelten für elf Gebäudeformen (Tabellen 31 bis
41). Die App nimmt die, der das Gebäude am nächsten kommt, und zeigt beide
Verhältnisse. Zwischen den Formen rechnet sie nicht um.

Eine Linienlast im Balkensystem und eine Flächenlast in der Decke können
diese Werte direkt nehmen. Am Stab wird aus der Flächenlast mit der
Einflussbreite eine Linienlast: 1.26 kN/m² mal 5 m gibt 6.3 kN/m. Schnee
wirkt lotrecht je Meter Grundriss, Wind quer zum Stab, Druck positiv.
