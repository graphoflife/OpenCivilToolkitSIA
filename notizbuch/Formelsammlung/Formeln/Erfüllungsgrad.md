---
erzeugt: 268d0103409f
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
\alpha_{eff,x} = \frac{M_{Rd}}{M_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Rd}$ | Biegewiderstand dort | kNm | [[Widerstand bei festgehaltenem N_Ed]], [[Widerstand in der Richtung der Einwirkung]], Zwischenwert, [[Plastischer Biegewiderstand mit β]] |
| $M_{Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\alpha_{eff,x,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{230.6\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.31 \quad \Rightarrow \quad \text{erfüllt}
$$

## Im Code

- [[opencivil.core.nachweis#Vergleich.zeile|Vergleich.zeile]]

## Themen

- [[Biegung und Normalkraft]]
- [[Verformung]]
- [[Konstruktive Regeln]]
- [[Schiefe Biegung]]
- [[Querkraft und Torsion]]
- [[Grundbruch]]
- [[Gleiten]]
- [[Setzung]]
- [[Äusserer Pfahlwiderstand]]
- [[Innerer Pfahlwiderstand]]
- [[Äusserer Pfahlwiderstand quer]]
- [[Innerer Pfahlwiderstand quer]]
- [[Erdbeben]]
- [[Querkraft]]
- [[Duktilität]]
- [[Zwängung auf Normalkraft]]
- [[Sprödes Versagen]]
- [[Sprödes Versagen unter Zug]]
- [[Zwängung auf Biegung]]
- [[Stahlspannung aus Rissbreite]]
- [[Stahlspannung gegen Fliessen]]
- [[Knicken]]
- [[Duktilität je Richtung]]
- [[Sprödes Versagen je Richtung]]
- [[Stahlquerschnitt]]
- [[Knicken und Kippen]]
- [[Holzquerschnitt]]
- [[Knicken und Kippen eines Holzstabs]]
- [[Verbundquerschnitt]]
- [[Verbundstütze]]
- [[Blechverbunddecke]]
- [[Durchstanzen]]
- [[Mauerwerk]]
- [[Kippen]]
- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Widerstand durch Einwirkung: 1 heisst gerade erfüllt, mehr heisst Reserve,
weniger nicht erfüllt. Beim M-N-Nachweis kommt es darauf an, in welcher
Richtung man misst:

- bei festgehaltener Normalkraft waagrecht bis zur Linie –
  $\alpha = M_{Rd}/M_{Ed}$;
- bei festgehaltenem Moment senkrecht – $\alpha = N_{Rd}/N_{Ed}$;
- als kürzester Abstand im normierten Diagramm (siehe
  [[Widerstand im normierten Diagramm]]).

«Automatisch» rechnet beide ersten Wege und nimmt den kleineren Grad. Wird
ein Fall vom Moment beherrscht, fällt der Grad bei festgehaltenem Moment
gross aus: dort ist in Richtung der Normalkraft viel Platz. Das ist kein
Fehler, sondern die Natur dieses Massstabs.
