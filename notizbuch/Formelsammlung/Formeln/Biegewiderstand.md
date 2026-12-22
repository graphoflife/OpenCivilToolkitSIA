---
erzeugt: 462cc0701a60
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.5, Figur 12"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.5, Figur 12

$$
M_{Rd} = F_s \cdot z
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_s$ | – | kN/m | [[Zugkraft der Bewehrung]] |
| $z$ | – | mm | [[Innerer Hebelarm]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

## Gebraucht von

- [[Erfüllungsgrad]]

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]

## Themen

- [[Biegung]]
- [[Sprödes Versagen]]
- [[Obere Bewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am Anschnitt bilden die untere Bewehrung und die Druckzone oben ein
Kräftepaar. Die fliessende Bewehrung zieht mit $F_s = A_s \cdot f_{yd}$; der
Beton hält oben mit derselben Kraft dagegen, im Spannungsblock mit $f_{cd}$
über die Tiefe $0.85 \cdot x$ (SIA 262:2025, 4.2.1.5, Figur 12). Ihr Abstand
ist der [[Innerer Hebelarm|innere Hebelarm]] $z$, und das Moment, das sie
zusammen halten, ist $M_{Rd} = F_s \cdot z$ – im Beispiel
$1282.1\,\mathrm{kN} \cdot 527.4\,\mathrm{mm} = 676.2\,\mathrm{kNm}$.

Gegen $M_{Rd}$ steht das Moment der Pressung jenseits des Schnitts
([[Biegung]]); beim [[Sprödes Versagen|spröden Versagen]] muss $M_{Rd}$
mindestens das Rissmoment sein. Kann der Beton die Zugkraft der Bewehrung
nicht aufnehmen, ist der Querschnitt überbewehrt: dann gibt es kein $M_{Rd}$,
und der Nachweis ist nicht erfüllt.
