---
erzeugt: 4b15a13ed70e
art: thema
tags: [thema]
---
> [!abstract] Durchstanzen
> 47 Formeln, in der Folge, in der gerechnet wird.

## Was die Rechnung dazu sagt

Innenstütze einer Decke. Die Querkraft fliesst im Bereich der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k\_r.

Die festen Werte für k\_e gelten nur für Flachdecken mit regelmässigem Stützenraster und ähnlich langen Feldern, deren Stützen biegesteif an die Platte anschliessen, aber keine Horizontalkräfte abtragen.

Näherungsstufe 2: die mittleren Momente im Stützstreifen nach den Gleichungen (62) bis (65).

m\_sd kommt aus der ganzen Auflagerkraft V\_d: Die Momente im Stützstreifen entstehen aus der ganzen Stützenkraft, wie im Modell des Skripts «Stahlbeton II, 7.4 Platten» (Folie 28). Die Last innerhalb des Nachweisschnitts zieht nur die Querkraft im Nachweis ab (4.3.6.2.6).

Vorgeschlagen wird ancoPLUS von AncoTech: 16 × ancoPLUS DX5-0215 – Anker ⌀10 aus B500B mit h\_A = 215 mm, vom Rand der gestützten Fläche 85 / 135 / 135 / 170 / 170 mm. Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum ersten Anker, bis zum dritten 0.60·d, danach 0.75·d (AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS, nach Vorgabe, nicht nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d\_v auseinander (5.5.3.9).

Die Anker sind aus B500B: in (67) und (69) gilt ihre Fliessgrenze, nicht die der Biegebewehrung (4.3.6.5.4).

Von einer langen Seite zählt der Nachweisschnitt nur 1.5·d\_v von jeder Ecke her (Figur 23a); ebenso zählen nur die Leisten, die ihn dort queren. Die übrigen stehen trotzdem, denn zwei Leisten stehen höchstens e\_max auseinander (5.5.3.9).

Angerechnet werden die Anker zwischen 0.35·d\_v und d\_v vom Rand der gestützten Fläche: 2 je Leiste.

Mehr als 2·k\_r und 3.5 in Gleichung (70) lässt 4.3.6.5.9 nur für Systeme zu, deren gleichwertige Sicherheit Versuche zeigen. Das Gutachten von ancoPLUS lässt für Innenstützen und Wandenden 3·k\_r zu, wenn die Köpfe auf der Druckseite höchstens d/10 tief liegen; bei d/6 gilt wieder 2·k\_r, dazwischen linear. Für Rand- und Eckstützen bleibt es bei 2·k\_r. Die Obergrenze bleibt 3.5.

Der äussere Schnitt läuft im Abstand 0.5·d\_v,out um die äussersten Anker.

Die Näherung für k\_e gilt für die gestützte Fläche, an jedem ihrer Schnitte (4.3.6.2.5).

Wie viel Querkraft der Schnitt um die Stütze ohne Durchstanzbewehrung trägt, gleich welche Einwirkung es gibt: dort, wo die Querkraft so gross ist wie der Widerstand, den sie selbst zulässt. Geht die Querkraft eines Nachweises nicht darüber, braucht er keine Durchstanzbewehrung.

Vorgeschlagen wird ancoPLUS von AncoTech: 20 × ancoPLUS DC9-0215 – Anker ⌀16 aus B500B mit h\_A = 215 mm, vom Rand der gestützten Fläche 85 / 135 / 135 / 170 / 170 / 170 / 170 / 170 / 170 mm. Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum ersten Anker, bis zum dritten 0.60·d, danach 0.75·d (AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS, nach Vorgabe, nicht nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d\_v auseinander (5.5.3.9).

Von einer Geraden zwischen zwei äussersten Ankern zählen höchstens 1.5·d\_v,out von jedem Ende (Figur 26).

Ein Stahlpilz vergrössert die gestützte Fläche. Gewählt ist der kleinste, der zwischen die Überdeckungen passt – unten 20 mm, oben 50 mm, die Vorgaben der Software von AncoTech – und mit dem die Platte ausserhalb hält: ZEUS Doppelkreuz 850 × 850 mm, h = 180 mm, g = 150 mm (AncoTech, Preisliste ZEUS 12.2018). Seine gestützte Fläche reicht bis an die Enden der Stege (4.3.6.6.2). Den Widerstand des Pilzes selbst (4.3.6.6.1) bestätigt der Hersteller.

Um den Pilz reicht der Beton allein nicht: dazu kommen Leisten, bündig an den Pilz, mit den Nachweisen der Durchstanzbewehrung (4.3.6.5.1).

Vorgeschlagen wird ancoPLUS von AncoTech um den Stahlpilz: 36 × ancoPLUS DX6-0215 – Anker ⌀10 aus B500B mit h\_A = 215 mm, vom Rand der gestützten Fläche 85 / 135 / 135 / 170 / 170 / 170 mm. Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum ersten Anker, bis zum dritten 0.60·d, danach 0.75·d (AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS, nach Vorgabe, nicht nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d\_v auseinander (5.5.3.9).

Angerechnet werden die Anker zwischen 0.35·d\_v und d\_v vom Rand der gestützten Fläche: 1 je Leiste.

Randstütze einer Decke. Die Querkraft fliesst im Bereich der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k\_r.

Der Schnitt endet am Plattenrand: so ist er kürzer als der geschlossene (Figur 22d). Was jenseits des Rands läge, zählt nicht.

e\_u ist der Abstand zwischen der Resultierenden der Auflagerkraft – in der Stützenachse, verschoben um die Exzentrizität e\_x, e\_y – und dem Schwerpunkt der zählenden Teile des Nachweisschnitts.

Vorgeschlagen wird ancoPLUS von AncoTech: 5 × ancoPLUS DX4-0235 – Anker ⌀10 aus B500B mit h\_A = 235 mm, vom Rand der gestützten Fläche 90 / 145 / 145 / 185 mm. Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum ersten Anker, bis zum dritten 0.60·d, danach 0.75·d (AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS, nach Vorgabe, nicht nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d\_v auseinander (5.5.3.9).

k\_e nach (57) gilt für jeden Schnitt mit seiner eigenen Fläche und dem Schwerpunkt seiner zählenden Teile (4.3.6.2.3, 4.3.6.2.4).

Eckstütze einer Decke. Die Querkraft fliesst im Bereich der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k\_r.

Näherungsstufe 3: r\_s und die mittleren Momente im Stützstreifen aus einer Berechnung nach der Elastizitätstheorie; in (60) steht 1.2 statt 1.5 als erster Faktor.

Innenstütze einer Bodenplatte. Die Querkraft fliesst im Bereich der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k\_r.

Hinter einer Aussparung, die näher als 5·d\_v am Schnitt liegt, zählt nicht, was zwischen den beiden Strahlen von der Stützenachse an ihr vorbei liegt.

Vorgeschlagen wird ancoPLUS von AncoTech: 9 × ancoPLUS DB2-0325 – Anker ⌀14 aus B500B mit h\_A = 325 mm, vom Rand der gestützten Fläche 125 / 200 mm. Die Abstände sind die der Typen «D» nach dem Gutachten des Herstellers: 0.375·d zum ersten Anker, bis zum dritten 0.60·d, danach 0.75·d (AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und Preisliste ancoPLUS, nach Vorgabe, nicht nachgeschlagen). Zwei Leisten stehen beim zweiten Anker höchstens 1.5·d\_v auseinander (5.5.3.9).

Keine Leiste läuft über den Plattenrand oder durch eine Aussparung, auch nicht zwischen zwei Ankern; zu beiden hält sie die Überdeckung c\_nom, sonst endet sie mit dem Anker davor. Im Schatten einer Aussparung zählt der Nachweisschnitt nicht (Figur 23d) – dort liegt auch keine Leiste: Bewehrung, die diesen Teil quert, trüge nichts zur gestützten Fläche.

Wandende einer Decke. Die Querkraft fliesst im Bereich der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k\_r.

Näherungsstufe 1: für regelmässig gestützte Flachdecken mit 0.5 ≤ l\_x/l\_y ≤ 2 ohne grosse Umlagerung: m\_sd/m\_Rd = 1.

Wandecke einer Decke. Die Querkraft fliesst im Bereich der gestützten Fläche auf einen Kegel zu; ohne Durchstanzbewehrung trägt ihn der Beton allein. Wie viel, hängt davon ab, wie stark sich die Platte über der Stütze verdreht: je grösser die Rotation ψ, desto breiter der kritische Schubriss und desto kleiner k\_r.

## Formeln

1. [[Statische Höhe der äusseren Lage]]
2. [[Statische Höhe der inneren Lage]]
3. [[Mittlere statische Höhe der beiden Lagen der Zugbewehrung]]
4. [[Wirksame Höhe ohne Abzug]]
5. [[Nachweisschnitt im Abstand d_v∕2]]
6. [[Nachweisschnitt ohne das, was nicht zählt]]
7. [[Wirksamer Umfang des Nachweisschnitts]]
8. [[Flächenlast innerhalb des Nachweisschnitts]]
9. [[Bemessungswert der Querkraft im Nachweisschnitt]]
10. [[Abstand zum Momentennullpunkt]]
11. [[Biegebewehrung im Stützstreifen je Meter]]
12. [[Druckzonenhöhe im Stützstreifen]]
13. [[Biegewiderstand im Stützstreifen]]
14. [[Breite des Stützstreifens]]
15. [[Mittleres Moment im Stützstreifen]]
16. [[Plattenrotation]]
17. [[Massgebende Plattenrotation – die grössere]]
18. [[Beiwert der Gesteinskörnung]]
19. [[Beiwert k_r]]
20. [[Durchstanzwiderstand ohne Durchstanzbewehrung]]
21. [[Erfüllungsgrad]]
22. [[Platz für die Durchstanzbewehrung]]
23. [[Spannung in der Durchstanzbewehrung]]
24. [[Anrechenbare Durchstanzbewehrung]]
25. [[Beitrag der Durchstanzbewehrung]]
26. [[Querkraft für die Durchstanzbewehrung]]
27. [[Halbe Querkraft für das Verformungsvermögen]]
28. [[Durchstanzbewehrung an der Fliessgrenze]]
29. [[Widerstand der ersten Betondruckdiagonale]]
30. [[Wirksame statische Höhe im äusseren Nachweisschnitt]]
31. [[Wirksame statische Höhe um den Stahlpilz]]
32. [[Durchmesser des flächengleichen Kreises]]
33. [[Beiwert der Momentenübertragung]]
34. [[Breite des Stützstreifens am Plattenrand]]
35. [[Breite des Stützstreifens senkrecht zum Rand]]
36. [[Breite des Randstreifens an der Eckstütze]]
37. [[Abstand zum Momentennullpunkt am Plattenrand]]
38. [[Nachweisschnitt um das Wandende – 1.5·d_v entlang der Wand]]
39. [[Nachweisschnitt um die Wandecke – je 1.5·d_v entlang der Wände]]
40. [[Mittlere statische Höhe]]
41. [[Abstand bis zum Rand]]
42. [[Rotation des Fundaments]]
43. [[Massgebende Rotation]]
44. [[Massgebende Querkraft beim Durchstanzen]]
45. [[Ausmitte der Stützenlast]]
46. [[Beiwert k_e]]
47. [[Durchstanzwiderstand]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Durchstanznachweis nach Abschnitt 4.3.6 der SIA 262:2025, für
Flachdecken und Bodenplatten. Die Querkraft fliesst auf die gestützte Fläche zu und ist an
ihrem Rand am grössten. Versagt die Platte dort, stanzt die Stütze einen
Kegel heraus.

Nachgewiesen wird im [[Nachweisschnitt im Abstand d_v∕2|Nachweisschnitt]] um die gestützte Fläche. Ohne
Durchstanzbewehrung ([[Durchstanzwiderstand ohne Durchstanzbewehrung]])
hängt der Widerstand an der Rotation der Platte über der Stütze
([[Plattenrotation]]): je stärker sie sich verdreht, desto breiter der
kritische Schubriss und desto kleiner [[Beiwert k_r|k_r]]. Die Flächenlast
innerhalb des Schnitts wird abgezogen; eine ungleich verteilte Querkraft
mindert den Umfang mit $k_e$.

Reicht der Beton allein nicht, schlägt das Werkzeug eine Durchstanzbewehrung
vor – ancoPLUS von AncoTech – und weist sie mit den drei Nachweisen von
4.3.6.5.1 nach, den ersten in zwei Teilen, also mit vier Urteilen: die
Bewehrung trägt, was der Beton nicht trägt
([[Querkraft für die Durchstanzbewehrung]]), und sie trägt fliessend
mindestens die halbe Querkraft
([[Durchstanzbewehrung an der Fliessgrenze]]); die erste Druckdiagonale an
der Stütze hält ([[Widerstand der ersten Betondruckdiagonale]]); und
ausserhalb der Bewehrung reicht wieder der Beton allein, im äusseren Schnitt
um die Anker ([[Durchstanzwiderstand ohne Durchstanzbewehrung]]).

Die Anker sind aus B500B und rechnen mit dessen Fliessgrenze, auch wenn die
Biegebewehrung ein anderer Stahl ist (4.3.6.5.4). Liegt ihre Verankerung auf
der Druckseite tiefer als $d_v/6$, tragen sie und die erste Druckdiagonale
30 % weniger (5.5.3.11). $k_e$ gilt je Schnitt: aus der Näherung derselbe
Wert, aus der Exzentrizität mit der Fläche und dem Schwerpunkt des äusseren
Schnitts ([[Beiwert der Momentenübertragung]]).

Bricht an einer Innenstütze die erste Druckdiagonale, wählt das Werkzeug den
kleinsten ZEUS-Stahlpilz, der in die Platte passt und mit dem die Platte
ausserhalb hält (4.3.6.6.2) – wo nötig mit Leisten um ihn. Um den Pilz
gelten dieselben Schritte wie um die Stütze
([[Nachweisschnitt ohne das, was nicht zählt]]). Den Widerstand des Pilzes
selbst bestätigt der Hersteller.
