---
erzeugt: 9558f3c1dbd7
art: thema
tags: [thema]
---
> [!abstract] Platte
> 30 Formeln, in der Folge, in der gerechnet wird.

## Was die Rechnung dazu sagt

Eine aufgezwungene Krümmung erzeugt beim Reissen ein Moment, das die Bewehrung übernehmen muss – ohne über die zulässige Stahlspannung zu kommen. Nicht zu verwechseln mit dem Nachweis gegen sprödes Versagen: dort steht der Biegewiderstand gegen das Rissmoment, hier die Stahlspannung gegen ihre Grenze.

Das Rissmoment gilt für den ungerissenen Bruttoquerschnitt – den Zustand vor dem Riss. Der Widerstand dagegen wird am gerissenen Querschnitt bestimmt, also für den Augenblick danach. Dass zwei verschiedene Querschnitte auftreten, ist genau die Frage: reicht die Bewehrung für das, was der Beton abgibt?

Das Kriechen weicht den Beton auf: E\_c,eff = E\_cm/(1+φ), und die Wertigkeit ist E\_s/E\_c,eff. Ein grösseres φ senkt damit den Hebelarm und liegt auf der sicheren Seite.

Die Betondruckspannung verläuft dreieckig – null in der Nulllinie, am grössten an der gedrückten Kante. Ihre Resultierende liegt deshalb bei x/3 von dieser Kante.

Am gezeichneten Querschnitt je Richtung: dasselbe Rissmoment wie beim spröden Versagen, gehalten gegen das Moment, bei dem der erste gezogene Stab seine zulässige Spannung erreicht. Das Rissmoment gehört dem ungerissenen Bruttoquerschnitt, das Moment der Bewehrung dem gerissenen – präzise, ohne Normalkraft, mit der Kriechzahl dieses Nachweises; die gedrückte Bewehrung wirkt mit.

Jeder gezogene Stab hält gegen seine eigene Grenze, mit seinem Durchmesser und dem f\_ctm des Betons, in dem er liegt; massgebend ist der Stab mit dem kleinsten Erfüllungsgrad.

Gesucht wird die Ebene, die N, M\_y und M\_z zugleich trägt. Zu einer festen Zugrichtung n ist es dieselbe Aufgabe wie bei der Platte: zwei geschachtelte Suchen finden ε\_0 und κ, mit denen N und das Moment um die Nulllinie stimmen, beide mit dem Illinois-Verfahren, einer Sekante, die abwechselnd von beiden Seiten herankommt; beide beginnen bei der Ebene, die zuletzt gefunden wurde, und grenzen die Stelle von dort mit wachsenden Schritten ein. Übrig bleibt das Moment entlang der Nulllinie; die Zugrichtung wird gedreht, bis auch es stimmt – bei einem symmetrischen Querschnitt steht sie senkrecht zum Moment, bei einem unsymmetrischen nicht. Nachgewiesen wird das Ergebnis: die Probe, dass die Ebene die Einwirkung erzeugt.

## Formeln

1. [[Beiwert für die Dicke]]
2. [[Wirksame Zugfestigkeit]]
3. [[Rissmoment des ungerissenen Querschnitts]]
4. [[Wertigkeit im gerissenen Zustand]]
5. [[Bewehrung der Lage]]
6. [[Schwerpunkt der zusammengefassten Lage]]
7. [[Statische Höhe]]
8. [[Dickster Stab der Lage]]
9. [[Zulässige Stahlspannung (Rissbreite w_nom)]]
10. [[Hilfsgrösse der Nulllinie]]
11. [[Nulllinie des gerissenen Querschnitts]]
12. [[Innerer Hebelarm]]
13. [[Aufnehmbares Moment der Bewehrung]]
14. [[Erfüllungsgrad]]
15. [[Moment der Bewehrung bei zulässiger Stahlspannung]]
16. [[Spannung im ungerissenen Querschnitt]]
17. [[Wirksamer Elastizitätsmodul]]
18. [[Beiwert der Parabel]]
19. [[Parabel-Rechteck-Beziehung des Betons]]
20. [[Bilineare Beziehung des Betonstahls]]
21. [[Fiktiver Durchmesser einer verschmierten Linie]]
22. [[Dehnungsebene und innere Kräfte]]
23. [[Rissaktive Dicke unter Biegung]]
24. [[Widerstandsmoment zum gezogensten Betonpunkt]]
25. [[Spannglied im Querschnitt]]
26. [[Zulässige Stahlspannung (normale Anforderung)]]
27. [[Normalkraft aus der Vorspannung]]
28. [[Moment aus der Vorspannung]]
29. [[Spannung aus der Vorspannung an der Ecke]]
30. [[Rissmoment des ungerissenen, vorgespannten Querschnitts]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine aufgezwungene Krümmung – etwa ein Temperaturunterschied zwischen Ober-
und Unterseite einer eingespannten Platte – erzeugt ein Moment, ohne dass
eine Last wirkt. Beim Riss geht es auf die Bewehrung über. Anders als beim
spröden Versagen steht hier nicht der Biegewiderstand gegen das Rissmoment,
sondern die Stahlspannung gegen ihre Grenze.

Gerechnet wird am gerissenen Querschnitt, elastisch: der Beton nur auf Druck,
linear, die Bewehrung mit der [[Wertigkeit im gerissenen Zustand]]. Daraus
folgen die [[Nulllinie des gerissenen Querschnitts]], der
[[Innerer Hebelarm|innere Hebelarm]] und das
[[Aufnehmbares Moment der Bewehrung|Moment, das die Bewehrung bei ihrer zulässigen Spannung aufnimmt]].
Es muss das Rissmoment des ungerissenen Querschnitts übertreffen – zwei
verschiedene Querschnitte, vor und nach dem Riss, und genau das ist die
Frage.
