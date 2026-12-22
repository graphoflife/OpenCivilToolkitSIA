---
erzeugt: d04761a8c0de
art: formel
tags: [formel]
normstelle: "SIA 260:2013, Tabelle 1"
---
> [!info] Normstelle
> SIA 260:2013, Tabelle 1

*In der Herleitung: «Wasserdruck waagrecht»*

$$
W_{h,d} = \gamma_W \cdot W_{h,k}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\gamma_W$ | – | – | Zwischenwert |
| $W_{h,k}$ | – | kN/m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
W_{h,d} = \gamma_W \cdot W_{h,k} = 1.2 \cdot 7.2\,\mathrm{kN}/\mathrm{m} = 8.6\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.erddruck.herleitung#_bemessung|_bemessung]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Wasser drückt für sich, normal zur Wand: waagrecht mit dem
Porenwasserdruck $u$, lotrecht mit $-u \cdot \tan\alpha$. Es trägt einen
eigenen Lastbeiwert, ungünstig im Grenzzustand Typ 2 $\gamma_W = 1.20$,
günstig 0.90 (SIA 260:2013, Tabelle 1). Steht der Spiegel 2 m über dem
Fuss, drückt es charakteristisch $\tfrac12 \cdot 10 \cdot 2^2 = 20$ kN/m,
bemessen 24 kN/m.

Steht Wasser auf beiden Seiten einer Wand, darf es dort denselben
Lastbeiwert tragen (SIA 267:2013, 12.5.2.1, Gl. (80), (81)) – darauf
weist die Herleitung beim Erdwiderstand hin. In einer undrainierten
Schicht drückt das Wasser nicht für sich; es steckt in der totalen
Spannung ([[Spannungen im Boden hinter der Wand]]).
