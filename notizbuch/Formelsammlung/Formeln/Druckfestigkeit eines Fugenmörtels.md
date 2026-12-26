---
erzeugt: 0d605237101a
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 2.4.2.3, (2)"
---
> [!info] Normstelle
> SIA 262:2025, 2.4.2.3, (2)

*In der Herleitung: «Druckfestigkeit des Mörtels, gerechnet wie Beton»*

$$
f_{cd,m} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{ck,m}$ | Druckfestigkeit des Mörtels, charakteristisch | N/mm² | Vorgabe |
| $\eta_t$ | Beiwert für die Dauer der Einwirkung | – | Vorgabe |
| $\gamma_c$ | Teilsicherheitsbeiwert für Beton | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Gebraucht von

- [[Druckfestigkeit eines Vergusses]]
- [[Druckfestigkeit unter einer Fussplatte]]
- [[Druckfestigkeit unter einer Schwelle]]
- [[Druckfestigkeit vor einer Knagge]]

## Im Code

- [[opencivil.verbindungen.mittel.unterlage#moertel_schreiben|moertel_schreiben]]

## Themen

- [[Verbindungen]]
- [[Druck unter dem Fuss der Stütze]]
- [[Druck der Stütze gegen den Köcher]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Mörtel wird gerechnet wie ein Beton seiner Festigkeit: über 40 N/mm² wird er
spröder, darum der Faktor mit der dritten Wurzel, siehe
[[Beiwert zur Berücksichtigung der Festigkeitsminderung]]. Unter der Platte
zählen davon 60 %, siehe [[Druckfestigkeit unter einer Fussplatte]].
