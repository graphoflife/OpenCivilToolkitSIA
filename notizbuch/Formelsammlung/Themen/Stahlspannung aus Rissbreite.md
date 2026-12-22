---
erzeugt: e9c59009ae12
art: thema
tags: [thema]
---
> [!abstract] Platte
> 14 Formeln, in der Folge, in der gerechnet wird.

## Was die Rechnung dazu sagt

Unter quasi-ständiger Einwirkung begrenzt die Stahlspannung die Rissbreite – dieselbe Grenze wie bei der Zwängung, nur dass die Spannung hier aus den Lasten kommt und nicht aus einer aufgezwungenen Verformung. Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, 4.1.4.1.4), die Bewehrung wirkt auf Zug und auf Druck. Jeder gezogene Stab hält gegen seine Grenze; massgebend ist der mit dem kleinsten Erfüllungsgrad.

Drei Festlegungen stecken in jeder Zahl unten, und alle drei sind Auslegung der Norm und nicht Rechnung. Erstens das Kriechen: angesetzt wird das φ dieses Kapitels. Ein grösseres φ weicht den Beton auf, die Druckzone wächst, der Hebelarm wird kleiner und die Stahlspannung damit grösser; mit φ = 0 gehen die Spannungen zurück, und der Nachweis geht leichter auf. Mit dem Spannungsblock hängt kein Gesetz am Modul – dort wirkt φ nicht.

Zweitens die Werkstoffgesetze: sie rechnen ohne Teilsicherheitsbeiwerte. Der Stahl ist linear bis f\_yk und fliesst dann, der Beton trägt höchstens f\_ck. Die Norm verlangt im Gebrauch Mittelwerte (SIA 262:2025, 4.4.1.2). Einen Mittelwert der Fliessgrenze nennt sie nicht, darum f\_yk. Beim Beton wäre es f\_cm, das höher liegt: mit f\_ck kommt der Beton früher an seine Grenze, und die Stahlspannung wird eher grösser – das liegt auf der sicheren Seite. Läge das Plateau des Stahls bei f\_yd, bliebe jede Stahlspannung darunter, und eine Grenze darüber könnte nie überschritten werden.

Drittens die Grenze: dieselbe wie bei der Zwängung, mit f\_yk und bei erhöhter und hoher Anforderung zusätzlich begrenzt durch die Rissbreite. Jeder gezogene Stab hält gegen seine eigene Grenze, mit seinem Durchmesser und dem f\_ctm des Betons, in dem er liegt; massgebend ist der Stab mit dem kleinsten Erfüllungsgrad.

Fliesst die Bewehrung, bleibt ihre Spannung am Plateau stehen, während die Dehnung weiterwächst. Verglichen wird dann die Dehnung: ε\_s gegen ε\_s,adm = σ\_s,adm / E\_s. Solange der Stahl elastisch bleibt, ist das genau der Spannungsvergleich; fliesst er, fällt der Nachweis durch, und zwar um so deutlicher, je weiter er gedehnt ist.

Gesucht wird die Ebene, die N, M\_y und M\_z zugleich trägt. Zu einer festen Zugrichtung n ist es dieselbe Aufgabe wie bei der Platte: zwei geschachtelte Suchen finden ε\_0 und κ, mit denen N und das Moment um die Nulllinie stimmen, beide mit dem Illinois-Verfahren, einer Sekante, die abwechselnd von beiden Seiten herankommt; beide beginnen bei der Ebene, die zuletzt gefunden wurde, und grenzen die Stelle von dort mit wachsenden Schritten ein. Übrig bleibt das Moment entlang der Nulllinie; die Zugrichtung wird gedreht, bis auch es stimmt – bei einem symmetrischen Querschnitt steht sie senkrecht zum Moment, bei einem unsymmetrischen nicht. Nachgewiesen wird das Ergebnis: die Probe, dass die Ebene die Einwirkung erzeugt.

Erzeugt die gefundene Ebene die Einwirkung nicht, gibt es zu ihr keine Ebene, und der Nachweis sagt das, statt die Probe abzuhaken. Das kommt vor, wo ein Gesetz springt wie der Spannungsblock: bei viel Druck und wenig Moment liegt der Block immer ganz an einem Rand und gibt mehr Moment, als einwirkt.

Unter quasi-ständiger Einwirkung begrenzt die Stahlspannung die Rissbreite – dieselbe Grenze wie bei der Zwängung, nur dass die Spannung hier aus den Lasten kommt und nicht aus einer aufgezwungenen Verformung. Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, 4.1.4.1.4). Die Bewehrung wirkt auf Zug und auf Druck – nur in der Handrechnung zählt die gedrückte nicht. Gemessen wird an der am stärksten gezogenen Lage.

Drittens die Grenze: dieselbe wie bei der Zwängung, mit f\_yk und bei erhöhter und hoher Anforderung zusätzlich begrenzt durch die Rissbreite. Massgebend ist der dickste Stab der Tragrichtung. Welche Lage die grösste Zugspannung trägt, wechselt mit dem Lastfall – bei einem Feldmoment die untere, bei einem Stützmoment die obere –, und der dickste Stab gibt die kleinste zulässige Spannung. Das liegt für beide auf der sicheren Seite.

Die Dehnungsebene wird gesucht, nicht hergeleitet. Eine ebene Dehnungsverteilung hat zwei Unbekannte – die Dehnung in der Mittelebene ε\_m und die Krümmung χ – und ihnen stehen zwei Gleichgewichtsbedingungen gegenüber: N und M. Geschlossen auflösen lässt sich das nicht, weil die Werkstoffgesetze nichtlinear sind.

Das Integral über den Beton wird als Summe über 60 Fasern gleicher Dicke gebildet, jede mit der Spannung in ihrer Mitte; der Stahl kommt Lage für Lage dazu, und die von ihm verdrängte Betonfläche wird abgezogen, damit dieselbe Fläche nicht zweimal zählt.

Gesucht wird in zwei geschachtelten Suchen, beide durch Halbieren. Innen: zu einer festgehaltenen Krümmung χ wird ε\_m gesucht, bis N\_int die verlangte Normalkraft trifft – das geht sicher, weil mehr Dehnung immer mehr Zug bedeutet. Aussen: mit diesem ε\_m bleibt ein Moment übrig, und χ wird gesucht, bis auch M\_int stimmt – hier trägt die Monotonie, dass mehr Krümmung mehr Moment heisst.

Das Suchfenster bleibt dabei innerhalb der Grenzdehnungen der Gesetze: der Beton an den Rändern bis -3.5 ‰ und, ist der ganze Querschnitt gedrückt, im Punkt C bis ε\_c1d; jeder Stahl an seiner Lage bis zu seiner Bruchdehnung ε\_ud. Jenseits davon geben die Werkstoffgesetze null zurück, die Kraft wäre nicht mehr monoton, und die Suche liefe auf eine beliebige Stelle zu. Passt zu einer Krümmung kein Fenster mehr, gibt es keine Gleichgewichtslage – dann sagt der Nachweis das und rät nicht.

Nachgewiesen wird deshalb nicht der Weg, sondern das Ergebnis: dass die gefundene Ebene genau die angegebenen Schnittgrössen erzeugt. Diese Probe steht bei jedem Fall.

Mit dem Spannungsblock trägt der Beton unter (1 − 0.85)·ε\_c2d nichts. Unter Gebrauchslast liegt die Druckresultierende damit am Rand, und der Hebelarm wird beinahe d – die Stahlspannung kleiner, als der Querschnitt sie hat. Der Block ist ein Modell für den Bruch.

Mit der Handrechnung rechnet der Querschnitt wie die Resistenzlinie aus Handrechnung: der Beton als Spannungsblock, die gedrückte Bewehrung weggelassen, die Bewehrung jeder Seite zu einer Lage in ihrem Schwerpunkt zusammengefasst, und der Beton auch dort gezählt, wo der Stahl liegt.

Das Integral über den Beton wird als Summe über 60 Fasern gleicher Dicke gebildet; der Stahl kommt Lage für Lage dazu. Wie in der Handrechnung zählt der Beton auch dort, wo der Stahl liegt.

Zweitens die Werkstoffgesetze: jeder Baustoff rechnet mit seinen Werten, wie oben gewählt – charakteristisch ohne Teilsicherheitsbeiwerte, mit Bemessungswerten mit ihnen. Ein Stahl mit f\_yd hat sein Plateau dort: eine Stahlspannung darüber gibt es bei ihm nicht, und eine Grenze darüber kann nicht überschritten werden.

Einachsig bleibt die Nulllinie waagrecht, und M\_z zählt nicht – wie in der Tragsicherheit.

## Formeln

1. [[Zulässige Stahlspannung (normale Anforderung)]]
2. [[Wirksamer Elastizitätsmodul]]
3. [[Beiwert der Parabel]]
4. [[Parabel-Rechteck-Beziehung des Betons]]
5. [[Bilineare Beziehung des Betonstahls]]
6. [[Dehnungsebene und innere Kräfte]]
7. [[Erfüllungsgrad]]
8. [[Zulässige Stahlspannung (Rissbreite w_nom)]]
9. [[Fliessdehnung]]
10. [[Zulässige Dehnung]]
11. [[Spannungsblock des Betons]]
12. [[Betonstahl nur auf Zug]]
13. [[Fiktiver Durchmesser einer verschmierten Linie]]
14. [[Spannglied im Querschnitt]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie breit ein Riss wird, hängt an der Spannung des Stahls, der ihn
überbrückt: je höher sie ist, desto mehr dehnt er sich zwischen den
Rissen, und desto weiter öffnet sich der Riss. Die Rissbreite lässt sich
darum über eine Grenze der Stahlspannung begrenzen – unter
quasi-ständiger Einwirkung, der Last, die dauernd wirkt.

Die Spannung kommt aus einer Gebrauchsrechnung am gerissenen Querschnitt:
gesucht wird die Dehnungsebene, die die Einwirkung im Gleichgewicht hält
(siehe [[Dehnungsebene und innere Kräfte]]). Womit gerechnet wird – elastisch
mit dem [[Wirksamer Elastizitätsmodul|kriechweichen Modul]], mit der Parabel
oder dem Block, mit welchen Werten –, wählt das Kapitel. Gemessen wird an
der am stärksten gezogenen Lage; fliesst sie, vergleicht der Nachweis
Dehnungen statt Spannungen (siehe [[Zulässige Dehnung]]).
