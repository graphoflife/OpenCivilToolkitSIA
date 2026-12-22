---
erzeugt: 3dc209090033
art: thema
tags: [thema]
---
> [!abstract] Stützmauern
> 24 Formeln, in der Folge, in der gerechnet wird.

## Formeln

1. [[Breite der Sohle einer Winkelstützmauer]]
2. [[Raumlast des Stahlbetons einer Stützmauer]]
3. [[Gewicht der Wand einer Stützmauer]]
4. [[Gewicht der Fussplatte einer Stützmauer]]
5. [[Beiwert des aktiven Erddrucks nach Coulomb]]
6. [[Erddruckbeiwert waagrecht und lotrecht]]
7. [[Spannungen im Boden hinter der Wand]]
8. [[Aktiver Erddruck über die Tiefe]]
9. [[Resultierende des Erddrucks und ihr Angriffspunkt]]
10. [[Ruhedruckbeiwert]]
11. [[Ruhedruck über die Tiefe]]
12. [[Erhöhter aktiver Erddruck über die Tiefe]]
13. [[Kräfte an der Sohle einer Stützmauer]]
14. [[Grösste Pressung im Kern]]
15. [[Kleinste Pressung im Kern]]
16. [[Relative Steifigkeit]]
17. [[Breite der Sohle einer Schwergewichtsmauer]]
18. [[Raumlast des unbewehrten Betons einer Stützmauer]]
19. [[Gewicht einer Schwergewichtsmauer]]
20. [[Raumlast des Grundwassers]]
21. [[Beiwert des Erdwiderstands nach Coulomb]]
22. [[Erdwiderstand über die Tiefe]]
23. [[Bemessungswert des Erdwiderstands]]
24. [[Bemessungswert des Grundwasserdrucks]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Winkelstützmauer steht, weil der Boden auf ihrer Fussplatte sie
festhält. Gerechnet wird je Meter Mauer, in drei Schritten.

**Der Erddruck** wirkt auf eine gedachte lotrechte Ebene am hinteren Ende
der Fussplatte, von der Sohle bis zum Gelände darüber. Dort reibt Boden auf
Boden, der Druck geht parallel zum Gelände, $\delta = \beta$ (Kap. 9.3.17).
Er folgt denselben Regeln wie in der App [[Erddruck]]: aktiv für die
Standsicherheit, im Gebrauch in der Regel mindestens erhöht aktiv
([[Erhöhter aktiver Erddruck über die Tiefe]]). Das Buch nimmt statt der
lotrechten eine schräge Ebene; bei langer Fussplatte geben beide dasselbe,
bei kurzer liegt die lotrechte auf der sicheren Seite – nach Vorgabe, nicht
nachgeschlagen.

**Die Gewichte**, die vor der Ebene liegen, halten dagegen: die Wand
([[Gewicht der Wand einer Stützmauer]]), die Fussplatte
([[Gewicht der Fussplatte einer Stützmauer]]) und der Boden auf ihr. Dazu
kommen der Wasserdruck hinten und vorn, der Auftrieb unter der Sohle und was
am Kopf wirkt.

**An der Sohle** gibt das zusammen $N$, $T$ und $M$, je Fall mit seinen
Beiwerten ([[Kräfte an der Sohle einer Stützmauer]]). Damit prüft die Mauer
das [[Kippen]] und die [[Resultierende im Kern]]. Grundbruch, [[Gleiten]]
und [[Setzung]] rechnen in ihren eigenen Apps, an die Mauer gebunden. Ob der
ganze Hang mit der Mauer abrutscht, rechnet die App «Böschung».

**Eine Schwergewichtsmauer** hat keine Fussplatte: ihr eigenes Gewicht hält
sie ([[Gewicht einer Schwergewichtsmauer]]). Der Erddruck wirkt direkt auf
ihre Rückseite, mit der Reibung einer rauen Wand. An der Sohle rechnet sie
wie die Winkelstützmauer; statt einer Bewehrung prüft sie ihre Fugen:
[[Exzentrischer Druck in der Mauer]], [[Klaffende Fuge in der Mauer]] und
[[Abscheren in der Mauer]].
