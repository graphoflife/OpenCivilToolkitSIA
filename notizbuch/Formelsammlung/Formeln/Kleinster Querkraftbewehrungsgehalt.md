---
erzeugt: 286e64bd8117
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.3.4; 5.5.2.2, Gl. (116)"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.3.4; 5.5.2.2, Gl. (116)

$$
\rho_{w,min} = 0.001 \cdot \sqrt{\frac{f_{ck}}{30\ \mathrm{N}/\mathrm{mm}^{2}}} \cdot \frac{500\ \mathrm{N}/\mathrm{mm}^{2}}{f_{yk}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{ck}$ | Charakteristische Zylinderdruckfestigkeit | N/mm² | Vorgabe |
| $f_{yk}$ | Charakteristische Fliessgrenze | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \rho_{w,min} &= 0.001 \cdot \sqrt{\frac{f_{ck}}{30\ \mathrm{N}/\mathrm{mm}^{2}}} \cdot \frac{500\ \mathrm{N}/\mathrm{mm}^{2}}{f_{yk}} \\
  &= 0.001 \cdot \sqrt{\frac{30\,\mathrm{N}/\mathrm{mm}^{2}}{30\ \mathrm{N}/\mathrm{mm}^{2}}} \cdot \frac{500\ \mathrm{N}/\mathrm{mm}^{2}}{500\,\mathrm{N}/\mathrm{mm}^{2}} \\
  &= 0.1\,\% \quad \le \quad \rho_w = 0.126\,\%
\end{aligned}
$$

## Im Code

- [[opencivil.nachweis.konstruktive_regeln#KonstruktiveRegeln._buegelgehalt|KonstruktiveRegeln._buegelgehalt]]

## Themen

- [[Konstruktive Regeln]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine zu schwache Querkraftbewehrung reisst beim ersten Schubriss: der Beton
gibt seine Kraft an Bügel ab, die sie nicht halten können, und das
Versagen kommt ohne Vorwarnung. Gl. (116) der SIA 262, 5.5.2.2, setzt
darum einen kleinsten Gehalt: 0.1 % bei $f_{ck} = 30$ N/mm² und
$f_{yk} = 500$ N/mm². Er wächst mit $\sqrt{f_{ck}}$, wie die
Schubspannung $\tau_{cd}$ des Betons, und sinkt mit festerem Stahl. Für
Platten mit Querkraftbewehrung gilt er nach 5.5.3.4 ebenso.

Die Bügelsuche versucht keinen Bügel unter diesem Gehalt. Findet sie
darum keinen, nennt sie die Bügel, die sie ausgelassen hat.
