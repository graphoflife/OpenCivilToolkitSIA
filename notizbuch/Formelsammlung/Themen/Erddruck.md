---
erzeugt: 8409ae7e2870
art: thema
tags: [thema]
---
> [!abstract] Erddruck
> 18 Formeln, in der Folge, in der gerechnet wird.

## Formeln

1. [[Raumlast des Grundwassers]]
2. [[Ruhedruckbeiwert]]
3. [[Erddruckbeiwert waagrecht und lotrecht]]
4. [[Spannungen im Boden hinter der Wand]]
5. [[Ruhedruck über die Tiefe]]
6. [[Resultierende des Erddrucks und ihr Angriffspunkt]]
7. [[Bemessungswert des Erddrucks]]
8. [[Bemessungswert des Grundwasserdrucks]]
9. [[Beiwert des Erdwiderstands nach Coulomb]]
10. [[Keil mit ebener Gleitfläche]]
11. [[Erdwiderstand des Keils]]
12. [[Erdwiderstand über die Tiefe]]
13. [[Bemessungswert des Erdwiderstands]]
14. [[Beiwert des aktiven Erddrucks nach Coulomb]]
15. [[Auflast am Keil nach Coulomb]]
16. [[Aktiver Erddruck des Keils]]
17. [[Aktiver Erddruck über die Tiefe]]
18. [[Erhöhter aktiver Erddruck über die Tiefe]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die App «Erddruck» rechnet, wie stark der Boden auf eine Wand drückt, im
Schnitt und je Meter Wand. Hinter der Wand liegen Schichten waagrecht
untereinander; das Gelände beginnt am Kopf der Wand und ist um $\beta$
geneigt, darauf liegen eine ständige und eine veränderliche Auflast, und
ein Grundwasserspiegel kann dazukommen. Welcher Druck gilt, hängt daran,
wie weit sich die Wand verschieben kann; für den Nachweis der
Tragsicherheit vereinfacht (SIA 261:2020, 4.3.1.4, Tabelle 1):

- frei: der aktive Erddruck, nach Coulomb mit ebener Gleitfläche
  ([[Beiwert des aktiven Erddrucks nach Coulomb]]);
- beschränkt: der erhöhte aktive Erddruck, zwischen aktivem Erddruck und
  Ruhedruck ([[Erhöhter aktiver Erddruck über die Tiefe]]);
- nicht oder kaum: der Ruhedruck ([[Ruhedruckbeiwert]]).

Für die Gebrauchstauglichkeit gilt je eine Stufe mehr, höchstens der
Ruhedruck. Schiebt die Wand gegen den Boden, rechnet die App den
Erdwiderstand ([[Beiwert des Erdwiderstands nach Coulomb]]).

Gerechnet wird in dieser Folge: je Schicht die Beiwerte
([[Erddruckbeiwert waagrecht und lotrecht]]) und die Neigung der
Gleitfläche ([[Keil mit ebener Gleitfläche]]); über die Tiefe die
Spannungen im Boden ([[Spannungen im Boden hinter der Wand]]) und der
Druck auf die Wand; daraus je Ursache – Boden mit ständiger Auflast,
veränderliche Auflast, Wasser – die Kräfte und ihre Angriffspunkte
([[Resultierende des Erddrucks und ihr Angriffspunkt]]); zuletzt die
Bemessungswerte. Alles rechnet mit den charakteristischen Werten des
Bodens. Erddruck und Wasserdruck werden als Einwirkung mit einem
Lastbeiwert bemessen ([[Bemessungswert des Erddrucks]],
[[Bemessungswert des Grundwasserdrucks]]), der Erdwiderstand als Widerstand
durch $\gamma_M$ geteilt ([[Bemessungswert des Erdwiderstands]]).

Die Wand führt keinen Nachweis: ihre Bemessungswerte stehen als
Kennzahlen unter ihr, als Einwirkung für den Nachweis der Wand selbst.
Nicht gerechnet werden der Verdichtungsdruck (SIA 261:2020, 4.3.1.6),
die Umlagerung des Erddrucks an einer gestützten Wand (SIA 261:2020,
4.3.3.1, Tabelle 2), der Lastbeiwert, der unter der Aushubkote wegfällt,
und die tiefere Sohle vor einer Wand, die am Erdwiderstand hängt; die
Herleitung sagt am Ende, was davon zu bedenken bleibt.
