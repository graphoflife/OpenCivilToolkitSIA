---
erzeugt: 9ea0ea557197
art: formel
tags: [formel]
normstelle: "Kap. 9.3.13"
---
> [!info] Normstelle
> Kap. 9.3.13

*In der Herleitung: «Waagrecht und lotrecht»*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

## Im Code

- [[opencivil.erddruck.herleitung#_beiwerte|_beiwerte]]

## Themen

- [[Erddruck]]
- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Erddruck steht nicht normal auf der Wand, sondern um $\delta$ gegen
ihre Normale geneigt, und die Wand selbst um $\alpha$ gegen die
Lotrechte. Gegen die Waagrechte wirkt er darum unter $\delta - \alpha$,
und $K$ teilt sich in einen waagrechten und einen lotrechten Teil
(Kap. 9.3.13). $K_v$ ist positiv, wo der Boden an der Wand absinkt und
sie nach unten zieht – so beim aktiven Erddruck an einer rauen Wand –,
negativ beim Erdwiderstand, wo er an ihr aufsteigt.

Mit $\varphi'_k = 30^\circ$ an einer rauen, lotrechten Wand ist
$\delta = 20^\circ$ und $K_a = 0.297$: davon drückt $K_{ah} = 0.279$
gegen die Wand, und $K_{av} = 0.102$ zieht sie nach unten. Undrainiert,
ohne Reibung, geben die Formeln nach Coulomb $K_h = 1$ und
$K_v = -\tan\alpha$ (Kap. 9.3.6); das Gelände geht dann nicht ein, und
die Schicht rechnet nur unter waagrechtem Gelände.
