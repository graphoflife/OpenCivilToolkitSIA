---
erzeugt: 0c9f02ffee60
art: thema
tags: [thema]
---
> [!abstract] Platte
> 10 Formeln, in der Folge, in der gerechnet wird.

## Was die Rechnung dazu sagt

Unter Zug reisst ein zu schwach bewehrter Querschnitt und versagt im selben Augenblick: die Kraft, die der Beton beim Reissen abgibt, kann die Bewehrung nicht übernehmen. Nachgewiesen wird darum, dass ihr Widerstand die Risskraft übertrifft – mit f\_yd, nicht mit der zulässigen Spannung der Zwängung. Die Begrenzung massiger Bauteile auf 500 mm gilt der Rissbreite (SIA 262:2025, 4.4.2.3.7), nicht dem Widerstand: hier reisst der ganze Querschnitt.

Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe zusammen tragen seine Risskraft, jeder bis zu seinem f\_yd. Die rissaktive Dicke t ist die kleinere Abmessung des umschreibenden Rechtecks. Die Norm nimmt die kleinste Abmessung des gezogenen Teils: bei einem Rechteck dasselbe, bei anderen Formen ist es eine Annahme.

## Formeln

1. [[Rissaktive Plattendicke]]
2. [[Beiwert für die Dicke]]
3. [[Wirksame Zugfestigkeit]]
4. [[Risskraft der gezogenen Querschnittshälfte]]
5. [[Bewehrung der Lage]]
6. [[Zugwiderstand der Lage]]
7. [[Erfüllungsgrad]]
8. [[Rissaktive Dicke des gezeichneten Querschnitts]]
9. [[Risskraft des ganzen Querschnitts]]
10. [[Zugwiderstand der Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein schwach bewehrter Zugstab trägt ungerissen mehr als gerissen. Bis zum
ersten Riss zieht der Beton mit; reisst er, muss die Bewehrung dessen Kraft
auf einmal übernehmen. Kann sie das nicht, fliesst sie in diesem einen Riss,
und weitere Risse, die warnen könnten, entstehen nicht mehr.

Darum muss der Widerstand die Rissbeanspruchung übertreffen (SIA 262,
4.3.1.2), mit der wirksamen Zugfestigkeit nach 4.4.1.3. Unter Biegung ist
das das Rissmoment, siehe [[Sprödes Versagen]]; unter Zug die Risskraft: an
der Platte je Lage die [[Risskraft der gezogenen Querschnittshälfte]], am
gezeichneten Querschnitt die [[Risskraft des ganzen Querschnitts]].

Die Risskraft ist dieselbe wie bei der [[Zwängung auf Normalkraft]], die
Bedingung eine andere: Dort hält die Bewehrung sie mit der zulässigen
Spannung, damit die Risse fein bleiben; hier mit ihrem Widerstand,
$A_s \cdot f_{yd}$. Bei normaler Anforderung ist die zulässige Spannung
$f_{yk}$, und der Zug verlangt 15 % mehr Bewehrung als die Zwängung. Die
Begrenzung massiger Bauteile auf eine Randzone (siehe
[[Rissaktive Plattendicke]]) gilt hier nicht: sie gehört zur Rissbreite.

Der Nachweis hat einen eigenen Schalter und ist nach Vorgabe aus
(Benutzer, 2026-12-03). Ausgeschaltet rechnet er still weiter; geht er nicht
auf, sagt es ein grauer Hinweis unter der Zusammenfassung.
