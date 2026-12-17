---
erzeugt: 14985c8ee314
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Ohne Einheiten»*

$$
L = 1 \qquad EI = 1 \qquad \overline{EA} = \frac{EA\,L^{2}}{EI} \qquad \bar{k} = \frac{k\,L^{3}}{EI} \qquad \bar{k}_{\varphi} = \frac{k_{\varphi}\,L}{EI}
$$

## Im Code

- [[opencivil.analytisch.herleitung|_annahmen]]

## Themen

- [[Balkensystem analytisch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Gerechnet wird ohne Einheiten: die Länge $L$ und die Biegesteifigkeit $EI$
sind eins, und was dann noch offen ist, steht als Verhältnis da. Für die
Dehnsteifigkeit ist es $\overline{EA} = EA\,L^2/EI$, für eine Wegfeder
$\bar{k} = k\,L^3/EI$, für eine Drehfeder $\bar{k}_{\varphi} =
k_{\varphi}\,L/EI$ – jedes so gebaut, dass es keine Einheit hat. Ein
Ergebnis ist damit ein Bruch zweier Polynome in diesen Verhältnissen, mal
den Lasten $q$, $F$ und $M$.

Am Ende bekommt jedes Ergebnis seine Einheiten zurück: ein Moment aus $q$
hat $q\,L^2$, eine Verschiebung aus $q$ dazu $1/EI$, und jedes
Verhältnis wird wieder zu dem, was es meint. Aus $q/8$ wird so $qL^2/8$, aus
$5q/384$ die Durchbiegung $5qL^4/(384\,EI)$.

Ist ein Stab dehn- oder biegestarr ($\infty$), rechnet ein Verhältnis
$\Omega$ für ihn, und am Ende geht $\Omega \to \infty$. Das gibt die
richtige Aufteilung auch dort, wo starre Teile statisch unbestimmt
zusammenhängen, ohne eigene Zwangsbedingung. Unter «Vereinfachen» lassen
sich die Verhältnisse auf Zahlen festlegen, etwa $EA = 1000\,EI/L^2$: dann
bleibt nur eine Steifigkeit, und die Formeln werden kürzer.
