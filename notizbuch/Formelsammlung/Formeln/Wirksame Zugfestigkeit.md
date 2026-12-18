---
erzeugt: ad6b0fe54b37
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.4.1.3, (99)"
---
> [!info] Normstelle
> SIA 262:2025, 4.4.1.3, (99)

$$
f_{ct,eff} = k_t \cdot f_{ctm}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_t$ | – | – | [[Beiwert für die Dicke]] |
| $f_{ctm}$ | Mittelwert der Zugfestigkeit | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Risskraft]]
- [[Risskraft der gezogenen Querschnittshälfte]]
- [[Risskraft des ganzen Querschnitts]]
- [[Rissmoment]]
- [[Rissmoment bei der Normalkraft]]
- [[Rissmoment des ungerissenen Querschnitts]]
- [[Rissmoment des ungerissenen, vorgespannten Querschnitts]]
- [[Rissnormalkraft beim Moment]]

## Im Code

- [[opencivil.nachweis.rissgroessen#protokoll_zugfestigkeit|protokoll_zugfestigkeit]]

## Themen

- [[Zwängung auf Normalkraft]]
- [[Sprödes Versagen]]
- [[Sprödes Versagen unter Zug]]
- [[Zwängung auf Biegung]]
- [[Sprödes Versagen je Richtung]]
- [[Mindestbewehrung gegen Risse]]
- [[Spannung-Dehnung-Analyse]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Zugfestigkeit, mit der das Reissen gerechnet wird: der Mittelwert
$f_{ctm}$, gemindert mit dem [[Beiwert für die Dicke]]. Der Mittelwert und
nicht ein unterer Wert: gesucht ist die Kraft, die beim Reissen wirklich
frei wird, und eine zu kleine Annahme läge auf der unsicheren Seite.
