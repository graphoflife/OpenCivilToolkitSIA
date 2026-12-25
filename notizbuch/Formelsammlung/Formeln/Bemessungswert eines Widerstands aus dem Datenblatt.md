---
erzeugt: 17183fd98faf
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 2.2.1, (1); Tabelle 1"
---
> [!info] Normstelle
> SIA 265:2012, 2.2.1, (1); Tabelle 1

*In der Herleitung: «Was der Schuh nach unten trägt»*

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $R_{ab,k}$ | Widerstand gegen eine Last nach unten | kN | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7} = \frac{1 \cdot 20\,\mathrm{kN}}{1.7} = 11.76\,\mathrm{kN}
$$

## Gebraucht von

- [[Widerstand gleicher Formteile]]

## Im Code

- [[opencivil.verbindungen.nachweise_formteil#Formteiltrag.am_formteil|Formteiltrag.am_formteil]]

## Themen

- [[Formteil nach Datenblatt]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Datenblatt nennt oft den kennzeichnenden Widerstand $R_k$: 95 % der Teile
tragen mehr, in trockenem Holz. Zum Bemessungswert wird er mit 1.7 für
Verbindungen im Holz. Für feuchtes Holz mindert ihn $\eta_w$, bei einer
stossartigen Einwirkung kommt $\eta_t = 1.4$ dazu.

Europäische Bewertungen rechnen mit $k_{mod}/\gamma_M$ statt mit $\eta_w/1.7$.
In der Schweiz gelten die Beiwerte der SIA 265. Steht im Datenblatt schon ein
$R_d$, bleibt er, wie er ist.
