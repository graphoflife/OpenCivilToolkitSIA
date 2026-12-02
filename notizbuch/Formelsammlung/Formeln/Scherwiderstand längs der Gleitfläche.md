---
erzeugt: bab54e6406b6
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 5.3.5.1, Gl. (11)"
---
> [!info] Normstelle
> SIA 267:2013, 5.3.5.1, Gl. (11)

*In der Herleitung: «Scherwiderstand längs der Gleitfläche, Summe der Spalte R\_i durch γ\_R»*

$$
R_d = \frac{\sum R_i}{\gamma_R}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\sum R_i$ | Scherwiderstand der Lamellen | kN/m | Zwischenwert |
| $\gamma_R$ | Widerstandsbeiwert | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
R_d = \frac{\sum R_i}{\gamma_R} = \frac{570.1\,\mathrm{kN}/\mathrm{m}}{1} = 570.1\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.boeschung.nachweis#Gelaendebruch._urteil|Gelaendebruch._urteil]]

## Themen

- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Widerstand ist die Summe der Scherkräfte, die die Lamellen an ihrer
Sohle tragen, mit den Bemessungswerten der Festigkeit, geteilt durch den
Widerstandsbeiwert (SIA 267, 5.3.5.1, Gl. (11)). Bei Bishop gelten die
$m_{\alpha}$ des $F$, bei dem der Körper im Gleichgewicht ist, bei Janbu
ebenso die $n_{\alpha}$ ([[Sicherheit eines Gleitpolygons nach Janbu]]).
So ist $R_d / E_d = F(X_d) / \gamma_R$: der [[Erfüllungsgrad]] sagt, durch
wie viel sich die schon abgeminderte Festigkeit noch teilen liesse, bis der
Körper rutscht.

Beim unendlich langen Hang ist es der Scherwiderstand $R$ seiner einen
Lamelle ([[Sicherheit einer unendlich langen Böschung]]).
