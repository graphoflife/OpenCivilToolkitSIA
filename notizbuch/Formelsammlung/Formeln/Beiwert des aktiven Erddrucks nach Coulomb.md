---
erzeugt: 104fb8f153e3
art: formel
tags: [formel]
normstelle: "Kap. 9.3.13"
---
> [!info] Normstelle
> Kap. 9.3.13

*In der Herleitung: «Aktiver Erddruck nach Coulomb»*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

## Im Code

- [[opencivil.erddruck.herleitung#_beiwerte|_beiwerte]]

## Themen

- [[Stützmauer]]
- [[Erddruck]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Gibt die Wand dem Boden ein wenig nach, rutscht hinter ihr ein Keil ab,
und der Boden drückt nur noch mit dem aktiven Erddruck, dem kleinsten
Druck, den er im Bruch annimmt. Coulomb prüft Keile mit ebener
Gleitfläche unter jeder Neigung; die Wand muss den halten, der am
stärksten drückt ([[Aktiver Erddruck des Keils]]), und die Formel gibt
dessen Druck geschlossen an – für eine geneigte Wand ($\alpha$),
geneigtes Gelände ($\beta$) und Wandreibung ($\delta$) (Kap. 9.3.13).
$K_a$ gilt je Meter lotrechter Tiefe; wie er sich auf waagrecht und
lotrecht verteilt, sagt [[Erddruckbeiwert waagrecht und lotrecht]].

Ohne Neigungen und ohne Wandreibung bleibt Rankine,
$K_a = \tan^2(45^\circ - \varphi'/2)$: mit $\varphi' = 30^\circ$ ein
Drittel. An einer rauen Wand ist $\delta = 2/3 \cdot \varphi'_k$
(SIA 267:2013, Gl. (74)), hier also 20°, und $K_a$ sinkt auf 0.297.
Steigt das Gelände steiler an als $\varphi'_k$, wird der Ausdruck unter
der Wurzel negativ: dann gibt es keinen aktiven Erddruck nach Coulomb,
und die Wand sagt bei der Schicht, warum.
