---
erzeugt: 8bd63d92bbb3
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Moment unter der Platte, mit dem der Knagge»*

$$
M_{ges} = M_{Ed} + M_{K,Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $M_{K,Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{ges} = M_{Ed} + M_{K,Ed} = 25\,\mathrm{kNm} + 2.8\,\mathrm{kNm} = 27.8\,\mathrm{kNm}
$$

## Gebraucht von

- [[Druck unter einem Flansch, wenn beide drücken]]
- [[Zug der Anker, wenn die ganze Platte abhebt]]

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#_moment_schreiben|_moment_schreiben]]

## Themen

- [[Druck unter dem Flansch]]
- [[Anker auf Zug]]
- [[Biegung der Fussplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Knagge gibt die Querkraft tiefer ab, als sie ankommt. Das Moment
$V \cdot z_K$ daraus zählt zum Moment der Stütze dazu, ohne auf das Vorzeichen zu
schauen: das liegt auf der sicheren Seite.
