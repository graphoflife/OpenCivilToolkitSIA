# Beispiel

873 calculs effectués, 1045 valeurs déterminées.

## Développement

### Béton : C30/37

**Valeur caractéristique de la résistance à la compression sur cylindre** *(SIA 262:2025, 3.1.2.2.1, tableau 3)*

$$
f_{ck} = 30\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Coefficient tenant compte de la réduction de la résistance** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right] = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{30\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] = 1
$$

**Coefficient pour la durée de l’action** *(SIA 262:2025, 4.2.1.3)*

$$
\eta_t = 1
$$

**Facteur partiel pour le béton** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_c = 1.5
$$

**Valeur de dimensionnement de la résistance à la compression du béton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c} = \frac{1 \cdot 1 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Déformation spécifique à la fin de la branche ascendante** *(SIA 262:2025, 4.2.1.4, tableau 8)*

$$
\varepsilon_{c1d} = 2\,\text{‰}
$$

**Déformation spécifique ultime du béton** *(SIA 262:2025, 4.2.1.4, tableau 8)*

$$
\varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Coefficient du module d’élasticité selon le granulat** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
k_E = 10000
$$

**Valeur moyenne de la résistance à la compression sur cylindre** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 30\,\mathrm{N}/\mathrm{mm}^{2} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 38\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur moyenne du module d’élasticité** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} = 10000 \cdot \sqrt[3]{38} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{cm}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valeur de dimensionnement de la contrainte limite de cisaillement** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} = \frac{0.3 \cdot \sqrt{30}}{1.5} = 1.1\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valeur moyenne de la résistance à la traction** *(SIA 262:2025, 3.1.2.2.4, tableau 3)*

$$
f_{ctm} = 2.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Facteur partiel pour le module d’élasticité, éléments comprimés avec effets du second ordre** *(SIA 262:2025, 4.2.1.17)*

$$
\gamma_{cE} = 1.2
$$

**Valeur de dimensionnement du module d’élasticité** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}} = \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{1.2} = 28016\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Masse volumique du béton armé**

$$
\rho_{sb} = 2500\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Masse volumique du béton, non armé**

$$
\rho_c = 2400\,\mathrm{kg}/\mathrm{m}^{3}
$$

### Acier d’armature : B500B

**Module d’élasticité de l’acier d’armature** *(SIA 262:2025, 3.2.2.4)*

$$
E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur caractéristique de la limite d’écoulement** *(SIA 262:2025, 3.2.2.2, tableau 5)*

$$
f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Facteur partiel pour l’acier d’armature** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_s = 1.15
$$

**Valeur de dimensionnement de la limite d’écoulement** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur caractéristique de la limite d’écoulement en compression** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
f_{yk}^{-} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur de dimensionnement de la limite d’écoulement en compression** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur de dimensionnement de la déformation spécifique sous charge maximale** *(SIA 262:2025, 4.2.2.1, tableau 9)*

$$
\varepsilon_{ud} = 4.5\,\%
$$

### Acier de construction : S355

**Module d’élasticité de l’acier de construction** *(SIA 263:2013, 3.2.2.1)*

$$
E_a = 210000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Masse volumique de l’acier de construction** *(SIA 263:2013, 3.2.2.1)*

$$
\rho_a = 7850\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Limite d’élasticité** *(SIA 263:2013, 3.2.2.3, tableau 1)*

$$
f_y = 355\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement à la limite d’élasticité** *(SIA 263:2013, 3.2.2.3, tableau 1)*

$$
\tau_y = 205\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Résistance à la traction** *(SIA 263:2013, 3.2.2.3, tableau 1)*

$$
f_u = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Coefficient de résistance pour les vérifications de résistance et de stabilité** *(SIA 263:2013, 4.1.3)*

$$
\gamma_{M1} = 1.05
$$

**Valeur de dimensionnement de la limite d’élasticité** *(SIA 263:2013, 4.1.1, (1); 4.1.3)*

$$
f_{yd} = \frac{f_y}{\gamma_{M1}} = \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Coefficient de résistance pour moyens d’assemblage et section nette** *(SIA 263:2013, 4.1.3)*

$$
\gamma_{M2} = 1.25
$$

### Bois : GL24h

**Masse volumique, fractile 5 %** *(SIA 265:2012, 3.3.2, tableau 6; 3.4.2.2, tableau 7)*

$$
\rho_k = 380\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Valeur de dimensionnement de la résistance à la traction parallèle au fil** *(SIA 265:2012, 3.3.2, tableau 6; 3.4.2.2, tableau 7)*

$$
f_{t,0,d} = 12\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur de dimensionnement de la résistance à la compression parallèle au fil** *(SIA 265:2012, 3.3.2, tableau 6; 3.4.2.2, tableau 7)*

$$
f_{c,0,d} = 14.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur de dimensionnement de la résistance à la flexion** *(SIA 265:2012, 3.3.2, tableau 6; 3.4.2.2, tableau 7)*

$$
f_{m,d} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur de dimensionnement de la résistance au cisaillement** *(SIA 265:2012, 3.3.2, tableau 6; 3.4.2.2, tableau 7)*

$$
f_{v,d} = 1.8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur de dimensionnement de la résistance à la compression perpendiculaire au fil** *(SIA 265:2012, 3.3.2, tableau 6; 3.4.2.2, tableau 7)*

$$
f_{c,90,d} = 1.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

### Liquide : Eau

**Masse volumique du liquide**

$$
\rho_{fl} = 1000\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Accélération de la pesanteur**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Charge volumique du liquide**

$$
\gamma_{fl} = \rho_{fl} \cdot g = 1000\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### Sol : Remblai

**Charge volumique au-dessus de l’eau souterraine, humide** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{\text{Auffüllung}} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique sous l’eau souterraine, saturée** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{g,\text{Auffüllung}} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Auffüllung}} = 30{}^{\circ}
$$

**Cohésion, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Auffüllung}} = 0\,\mathrm{kPa}
$$

**Module de rigidité, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Auffüllung}} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Sol : Gravier sableux

**Angle de frottement interne, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Kies, sandig}} = 32{}^{\circ}
$$

**Cohésion, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Kies, sandig}} = 0\,\mathrm{kPa}
$$

**Charge volumique au-dessus de l’eau souterraine, humide** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{\text{Kies, sandig}} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique sous l’eau souterraine, saturée** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{g,\text{Kies, sandig}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Module de compressibilité, premier chargement** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Module de compressibilité, rechargement** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Kies, sandig}} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Module de rigidité, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Sol : Limon argileux

**Module de compressibilité, premier chargement** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Silt, tonig}} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Module de compressibilité, rechargement** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Silt, tonig}} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Sol : Moraine

**Module de compressibilité, premier chargement** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Moräne}} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Module de compressibilité, rechargement** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Moräne}} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Charge volumique au-dessus de l’eau souterraine, humide** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{\text{Moräne}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique sous l’eau souterraine, saturée** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{g,\text{Moräne}} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Moräne}} = 36{}^{\circ}
$$

**Cohésion, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Moräne}} = 5\,\mathrm{kPa}
$$

**Module de rigidité, caractéristique** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Moräne}} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Analyse de la dalle : Decke über EG

**Épaisseur de la dalle**

$$
h = 300\,\mathrm{mm}
$$

**Largeur considérée (x)**

$$
b = 1000\,\mathrm{mm}
$$

**Largeur considérée (y)**

$$
b_y = 1000\,\mathrm{mm}
$$

**Enrobage inférieur** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, tableau 18)*

$$
c_{nom,u} = 35\,\mathrm{mm}
$$

**Enrobage supérieur** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, tableau 18)*

$$
c_{nom,o} = 35\,\mathrm{mm}
$$

**Section d’armature sur la largeur b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Quantité d’armature par mètre cube de béton**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h} = \frac{4712\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{1000\,\mathrm{mm} \cdot 300\,\mathrm{mm}} = 123\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Hauteur des distanceurs**

$$
\begin{aligned}
  h_{Dist} &= \text{Face supérieure de la nappe d’armature inférieure intérieure} - \text{Face inférieure de la nappe d’armature supérieure intérieure} \\
  &= 235\,\mathrm{mm} - 59\,\mathrm{mm} \\
  &= 176\,\mathrm{mm}
\end{aligned}
$$

**Distances au bord, profondeurs depuis la face supérieure et aires d’armature**

| Armature | Direction | Acier | $\varnothing\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ | Distance au bord [mm] | $z\ [\mathrm{mm}]$ | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| nappe 1 Armature de base | y | B500B | $12$ | $150$ | $41$ | $259$ | $754$ |
| nappe 2 Armature de base | x | B500B | $18$ | $150$ | $56$ | $244$ | $1696$ |
| nappe 2 Armature complémentaire | x | B500B | $12$ | $150$ | $59$ | $241$ | $754$ |
| nappe 3 Armature de base | x | B500B | $12$ | $150$ | $53$ | $53$ | $754$ |
| nappe 4 Armature de base | y | B500B | $12$ | $150$ | $41$ | $41$ | $754$ |

### Courbe d’interaction par calcul manuel – direction x

**Options de calcul**

$$
\text{Valeurs de dimensionnement}\ f_{cd},\ f_{yd} \qquad \text{Calcul manuel}
$$

**Centre de gravité de la nappe regroupée – nappe 2 Armature de base + nappe 2 Armature complémentaire**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Aire d’armature de la nappe regroupée**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Armature regroupée**

| Côté | $A_s\ [\mathrm{mm}^2]$ | $z\ [\mathrm{mm}]$ | $f_{yd}\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: |
| nappe 2 Armature de base + nappe 2 Armature complémentaire | $2450$ | $243.1$ | $435$ |
| nappe 3 Armature de base | $754$ | $53.0$ | $435$ |

#### Force de compression maximale

**Compression uniforme, sans armature** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd} = -1000\,\mathrm{mm} \cdot 300\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = -6000\,\mathrm{kN}
$$

**Moment associé**

$$
M_{Rd}(N_{Rd}^{-}) = 0\,\mathrm{kNm}
$$

#### Force de traction maximale

**Les deux nappes plastifient en traction** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\begin{aligned}
  N_{Rd}^{+} &= A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd} \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 1393.2\,\mathrm{kN}
\end{aligned}
$$

**Forces fois bras de levier autour de la mi-hauteur**

$$
\begin{aligned}
  M_{Rd}(N_{Rd}^{+}) &= A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(53\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) \\
  &= 67.4\,\mathrm{kNm}
\end{aligned}
$$

#### Moment positif (traction en bas)

**Hauteur statique de la nappe inférieure, depuis le bord supérieur comprimé**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Hauteur de la zone comprimée à partir de l’équilibre des forces** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 62.7\,\mathrm{mm}
$$

**Moment résistant en flexion pure**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{+} &= A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \frac{0.85 \cdot 62.7\,\mathrm{mm}}{2}\right) \\
  &= 230.6\,\mathrm{kNm}
\end{aligned}
$$

**Axe neutre à mi-hauteur**

$$
x^{+} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Déformation spécifique de l’armature tendue** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, tableau 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}} = \left(243.1\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.17\,\text{‰}
$$

**Contrainte dans l’acier, au plus la limite d’écoulement** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.17\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 434\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Équilibre des forces**

$$
\begin{aligned}
  N_{Rd}^{+} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -1485.6\,\mathrm{kN}
\end{aligned}
$$

**Équilibre des moments autour de la mi-hauteur**

$$
\begin{aligned}
  M_{Rd}^{+} &= \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right] \\
  &= \left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= 319\,\mathrm{kNm}
\end{aligned}
$$

#### Moment négatif (traction en haut)

**Hauteur statique de la nappe supérieure, depuis le bord inférieur comprimé**

$$
d_{3,x} = h - z_{3,x} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Hauteur de la zone comprimée à partir de l’équilibre des forces** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x^{-} = \frac{A_{s,3,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 19.3\,\mathrm{mm}
$$

**Moment résistant en flexion pure**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{-} &= -A_{s,3,x} \cdot f_{yd} \cdot \left(d_{3,x} - \frac{0.85 \cdot x^{-}}{2}\right) \\
  &= -754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \frac{0.85 \cdot 19.3\,\mathrm{mm}}{2}\right) \\
  &= -78.3\,\mathrm{kNm}
\end{aligned}
$$

**Axe neutre à mi-hauteur**

$$
x^{-} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Déformation spécifique de l’armature tendue** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, tableau 8)*

$$
\varepsilon_s^{-} = \left(d_{3,x} - x^{-}\right) \cdot \frac{\varepsilon_{c2d}}{x^{-}} = \left(247\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.26\,\text{‰}
$$

**Contrainte dans l’acier, au plus la limite d’écoulement** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{-};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.26\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 435\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Équilibre des forces**

$$
\begin{aligned}
  N_{Rd}^{-} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{-} + A_{s,3,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -2222.2\,\mathrm{kN}
\end{aligned}
$$

**Équilibre des moments autour de la mi-hauteur**

$$
\begin{aligned}
  M_{Rd}^{-} &= -\left[f_{cd} \cdot b \cdot 0.85 \cdot x^{-} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{-}}{2}\right) + A_{s,3,x} \cdot \sigma_{sd} \cdot \left(d_{3,x} - \tfrac{h}{2}\right)\right] \\
  &= -\left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= -251.7\,\mathrm{kNm}
\end{aligned}
$$

**Sommets de la courbe d’interaction selon le calcul manuel**

| Sommet | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{-}$ | $-6000.0$ | $0.0$ |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |
| $N_{Rd}^{+}$ | $1393.2$ | $67.4$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $0.0$ | $-78.3$ |
| $M_{Rd}(x=\tfrac{h}{2})^{-}$ | $-2222.2$ | $-251.7$ |

#### Vérification – Feld

**Action**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Résistance pour N\_Ed = 0.0 kN – un sommet s’y trouve exactement**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{eff,x,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{230.6\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.31 \quad \Rightarrow \quad \text{satisfait}
$$

#### Vérification – Feld mit Druck

**Action**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = -300\,\mathrm{kN}
$$

**Résistance à N\_Ed fixé = -300.0 kN**

$$
\begin{aligned}
  M_{Rd} &= M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right) \\
  &= 319\,\mathrm{kNm} + \frac{-300\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)}{0\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)} \cdot \left(230.6\,\mathrm{kNm} - 319\,\mathrm{kNm}\right) \\
  &= 248.5\,\mathrm{kNm}
\end{aligned}
$$

**Points d’interpolation**

| Point | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |

**Degré de conformité**

$$
\alpha_{eff,x,\text{Feld mit Druck}} = \frac{M_{Rd}}{M_{Ed}} = \frac{248.5\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.48 \quad \Rightarrow \quad \text{satisfait}
$$

#### Vérification – Stütze

**Action**

$$
M_{Ed} = -50\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Résistance pour N\_Ed = 0.0 kN – un sommet s’y trouve exactement**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{eff,x,\text{Stütze}} = \frac{M_{Rd}}{M_{Ed}} = \frac{-78.3\,\mathrm{kNm}}{-50\,\mathrm{kNm}} = 1.57 \quad \Rightarrow \quad \text{satisfait}
$$

### Facteur d’amplification de la flèche

**Facteur d’amplification, état fissuré – général** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Coefficient de fluage** *(SIA 262:2025, 3.1.2.6)*

$$
\varphi = 2
$$

**Facteur d’amplification, état non fissuré** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi = 1 + 2 = 3
$$

**Armature de la nappe**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Centre de gravité commun de la nappe**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Hauteur statique de la nappe inférieure, depuis le bord supérieur comprimé**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Taux d’armature en bas** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.01008
$$

**Hauteur statique de la nappe supérieure, depuis le bord inférieur comprimé**

$$
d_{3,x,g} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Taux d’armature en haut** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{o} = \frac{A_{s,3,x,g}}{b \cdot d_{3,x,g}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00305
$$

**Taux d’armature du côté opposé, traction en bas** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.0031
$$

**Facteur d’amplification, état fissuré, traction en bas** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II} &= \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.0031}{10 \cdot 0.01008^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{243.1\,\mathrm{mm}}\right)^{3} \\
  &= 4.18
\end{aligned}
$$

**Facteur d’amplification, traction en bas** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right) = \max\left(3;\ 4.18\right) = 4.18
$$

**Taux d’armature du côté opposé, traction en haut** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{o} = \frac{A_{s,2,x}}{b \cdot d_{3,x,g}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00992
$$

**Facteur d’amplification, état fissuré, traction en haut** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II}' &= \frac{1 - 20 \cdot \rho'_{o}}{10 \cdot \rho_{o}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{3,x,g}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.00992}{10 \cdot 0.00305^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{247\,\mathrm{mm}}\right)^{3} \\
  &= 7.86
\end{aligned}
$$

**Facteur d’amplification, traction en haut** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w' = \max\left(\omega_{I};\ \omega_{II}'\right) = \max\left(3;\ 7.86\right) = 7.86
$$

### Déformation

> **Hypothèse:** w est déterminé avec la rigidité E\_cm, donc avec γ\_cE = 1.0 (SIA 262:2025, 4.2.1.16). Valeur limite w\_max = L/350 selon SIA 260:2013, annexe A, tableau 3 : sous charge fréquente, pour l’aptitude fonctionnelle et le confort. Le tableau ne vise là qu’une partie de la flèche, ce qui s’ajoute après la mise en place ou ce que provoquent les charges variables ; on limite la totalité, fluage compris, ce qui est du côté de la sécurité. Le critère applicable est fixé par le projet (SIA 262:2025, 4.4.3.2.1).

#### Déformation – Feld

**Flèche effective, traction en bas** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w = 4.18 \cdot 3.5\,\mathrm{mm} = 14.6\,\mathrm{mm}
$$

**Valeur limite de la flèche** *(SIA 260:2013, annexe A, tableau 3)*

$$
w_{max} = \frac{L}{350} = \frac{6\,\mathrm{m}}{350} = 17.1\,\mathrm{mm}
$$

**Flèche comparée à la valeur limite**

$$
w_{eff} = 14.6\,\mathrm{mm} \quad \le \quad w_{max} = 17.1\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{eff,w,\text{Feld}} = \frac{w_{max}}{w_{eff}} = \frac{17.1\,\mathrm{mm}}{14.6\,\mathrm{mm}} = 1.17 \quad \Rightarrow \quad \text{satisfait}
$$

### Règles constructives

> **Hypothèse:** Armature de base et armature complémentaire alternent : chaque barre de la rangée la plus espacée se trouve au milieu entre deux barres de la rangée la plus serrée – par défaut, non vérifié dans la norme.

#### Espacement de l’armature principale

**Espacement maximal de l’armature principale** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right) = \min\left(1.2 \cdot 300\,\mathrm{mm};\ 300\ \mathrm{mm}\right) = 300\,\mathrm{mm}
$$

**Entraxe maximal – nappe 2**

$$
s_{2,x} = \frac{s_{2,x,g}}{2} = \frac{150\,\mathrm{mm}}{2} = 75\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{eff,KR,s,2} = \frac{s_{max}}{s_{2,x}} = \frac{300\,\mathrm{mm}}{75\,\mathrm{mm}} = 4.00 \quad \Rightarrow \quad \text{satisfait}
$$

**Espacement – nappe 3**

$$
s_{3,x,g} = 150\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{eff,KR,s,3} = \frac{s_{max}}{s_{3,x,g}} = \frac{300\,\mathrm{mm}}{150\,\mathrm{mm}} = 2.00 \quad \Rightarrow \quad \text{satisfait}
$$

#### Distance libre

**Distance libre – nappe 1**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Distance libre minimale – nappe 1** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,1,y} &= \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{1,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{eff,KR,a,1} = \frac{a_{1,y}}{a_{min,1,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{satisfait}
$$

**Distance libre – nappe 2**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2} = \frac{150\,\mathrm{mm}}{2} - \frac{18\,\mathrm{mm} + 12\,\mathrm{mm}}{2} = 60\,\mathrm{mm}
$$

**Distance libre minimale – nappe 2** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,2,x} &= \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 18\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{2,x} = 60\,\mathrm{mm}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{eff,KR,a,2} = \frac{a_{2,x}}{a_{min,2,x}} = \frac{60\,\mathrm{mm}}{32\,\mathrm{mm}} = 1.88 \quad \Rightarrow \quad \text{satisfait}
$$

**Distance libre – nappe 3**

$$
a_{3,x} = s_{3,x,g} - \varnothing_{3,x,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Distance libre minimale – nappe 3** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,3,x} &= \max\left(D_{max};\ \varnothing_{3,x,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{3,x} = 138\,\mathrm{mm}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{eff,KR,a,3} = \frac{a_{3,x}}{a_{min,3,x}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{satisfait}
$$

**Distance libre – nappe 4**

$$
a_{4,y} = s_{4,y,g} - \varnothing_{4,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Distance libre minimale – nappe 4** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,4,y} &= \max\left(D_{max};\ \varnothing_{4,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{4,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{eff,KR,a,4} = \frac{a_{4,y}}{a_{min,4,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Distance libre nappe 2 (le degré de conformité le plus faible).

### Indicateurs

Les sommets figurent plus haut, dans le calcul manuel de la courbe d’interaction avec les valeurs de dimensionnement.

#### Flexion et effort normal

**Moment résistant pour N\_Ed = 0, traction en bas**

$$
M_{Rd}^{+}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en bas**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}} = \frac{62.7\,\mathrm{mm}}{243.1\,\mathrm{mm}} = 0.258
$$

**Moment résistant pour N\_Ed = 0, traction en haut**

$$
M_{Rd}^{-}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en haut**

$$
\left(x/d\right)^{-} = \frac{x^{-}}{d_{3,x}} = \frac{19.3\,\mathrm{mm}}{247\,\mathrm{mm}} = 0.078
$$

**Résistance en traction pour M\_Ed = 0**

$$
\begin{aligned}
  N_{Rd}^{+}(M_{Ed} = 0) &= N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right) \\
  &= 1393.2\,\mathrm{kN} + \frac{0\,\mathrm{kNm} - 67.4\,\mathrm{kNm}}{-78.3\,\mathrm{kNm} - 67.4\,\mathrm{kNm}} \cdot \left(0\,\mathrm{kN} - 1393.2\,\mathrm{kN}\right) \\
  &= 748.8\,\mathrm{kN}
\end{aligned}
$$

**Points d’interpolation**

| Point | $M\ [\mathrm{kNm}]$ | $N\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{+}$ | $67.4$ | $1393.2$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $-78.3$ | $0.0$ |

**Résistance en compression pour M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-} = -6000\,\mathrm{kN}
$$

#### Résistance à l’effort tranchant sans étriers pour N\_Ed = 0

**Coefficient du granulat** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{en}\ \mathrm{mm},\ f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

**Centre de gravité de l’armature tendue, traction en bas**

$$
\begin{aligned}
  z_s^{+} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Hauteur statique de la nappe inférieure, depuis le bord supérieur comprimé**

$$
d^{+} = z_s^{+} = 243.1\,\mathrm{mm}
$$

**Hauteur efficace (insert non déterminant)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+} = 243.1\,\mathrm{mm}
$$

**Traction en bas, M\_Ed = 0 : ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} = 266.3\,\mathrm{kN}/\mathrm{m}
$$

**Traction en bas, M\_Ed = M\_Rd : déformation spécifique au début de l’écoulement** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Coefficient pour la résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 243.1 \cdot 1.2} = 0.612 \quad \left(d^{+}\ \text{en}\ \mathrm{mm}\right)
$$

**Traction en bas, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) &= k_d^{+} \cdot \tau_{cd} \cdot d_v^{+} \\
  &= 0.612 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Hauteur statique de la nappe supérieure, depuis le bord inférieur comprimé**

$$
d^{-} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Hauteur efficace (insert non déterminant)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{-} = d^{-} = 247\,\mathrm{mm}
$$

**Traction en haut, M\_Ed = 0 : ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{-}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{-} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} = 270.6\,\mathrm{kN}/\mathrm{m}
$$

**Traction en haut, M\_Ed = M\_Rd : déformation spécifique au début de l’écoulement** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{-} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Coefficient pour la résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{-} = \frac{1}{1 + \varepsilon_v^{-} \cdot d^{-} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 247 \cdot 1.2} = 0.6081 \quad \left(d^{-}\ \text{en}\ \mathrm{mm}\right)
$$

**Traction en haut, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-}) &= k_d^{-} \cdot \tau_{cd} \cdot d_v^{-} \\
  &= 0.6081 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} \\
  &= 164.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Résistance à l’effort tranchant sans étriers pour M\_Ed = 0, la plus faible des deux côtés** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
\begin{aligned}
  V_{Rd,max} &= \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right] \\
  &= \min\left[266.3\,\mathrm{kN}/\mathrm{m};\ 270.6\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 266.3\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Résistance à l’effort tranchant sans étriers pour M\_Ed = M\_Rd, la plus faible des deux côtés** *(SIA 262:2025, 4.3.3.2.1, (35), (36); 4.3.3.2.2, (38))*

$$
\begin{aligned}
  V_{Rd,min} &= \min\left[V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+});\ V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-})\right] \\
  &= \min\left[162.9\,\mathrm{kN}/\mathrm{m};\ 164.5\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

### Analyse de section : Unterzug

**Aire et centre de gravité d’un polygone (théorème de Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Moments d’inertie d’un polygone, relatifs au centre de gravité**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Polygones de la section**

| Polygone | Matériau | se trouve dans | Angles | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Polygone 1 | C30/37 | – | $4$ | $180000$ | $150.0$ | $300.0$ |

**Aire de la section brute**

$$
A = 180000\,\mathrm{mm}^{2}
$$

**Centre de gravité, y**

$$
y_S = 150\,\mathrm{mm}
$$

**Centre de gravité, z**

$$
z_S = 300\,\mathrm{mm}
$$

**Moment d’inertie autour de y**

$$
I_y = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Moment d’inertie autour de z**

$$
I_z = 1350\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Produit d’inertie**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Espacement d’une ligne de barres : intervalles égaux, arrondis à la longueur**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Armature**

| Élément | $\text{Position}\ [\mathrm{mm}]$ | Armature | Acier | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Ligne 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $4 \varnothing 20\ @\ 66.7$ | B500B | $1257$ |
| Ligne 2 | $(50;\ 550) \rightarrow (250;\ 550)$ | $2 \varnothing 12\ @\ 200.0$ | B500B | $226$ |

**Aire d’acier de l’armature**

$$
A_{s,tot} = 1483\,\mathrm{mm}^{2}
$$

**Aire des étriers par longueur de paroi de contreventement (n brins)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

**Parois de contreventement**

| Paroi | $\text{Axe}\ [\mathrm{mm}]$ | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | Étriers | $A_{sw}/s\ [\mathrm{mm}^2/\mathrm{m}]$ |
| :--- | :--- | ---: | ---: | :--- | ---: |
| Paroi 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Paroi 2 | $(250;\ 50) \rightarrow (250;\ 550)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Paroi 3 | $(250;\ 550) \rightarrow (50;\ 550)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Paroi 4 | $(50;\ 550) \rightarrow (50;\ 50)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |

### Endroits issus du système de poutres

Tiré du système de poutres « Rahmen » : les barres ayant cette analyse de section comme section, L2. Pour chaque combinaison, sur l’ensemble de ces barres, les endroits avec max M\_y, min M\_y, max M\_z, min M\_z, max N, min N, max \|V\_z\|, max \|V\_y\|, max \|T\| – ce qui est nul partout n’en donne aucun –, chacun avec les autres efforts intérieurs au même endroit. Chacun est un cas de charge. Là où quelque chose saute, son nom indique le côté – gauche vers le début de la barre, droite vers sa fin –, et si une grandeur y atteint sa valeur extrême des deux côtés, les deux comptent.

Sécurité structurale : leurs endroits entrent dans chaque vérification calculée par cas de charge.

Aptitude au service, quasi permanent : leurs endroits entrent dans la contrainte de l’acier issue de l’ouverture des fissures.

Les combinaisons sous « Aptitude au service, rare » n’entrent dans aucune vérification de cette analyse.

> **Hypothèse:** L’axe de la barre passe par le centre de gravité de la section, y\_S = 150 mm et z\_S = 300 mm : c’est là qu’agissent les efforts intérieurs du système, comme chaque cas de charge de l’analyse.

> **Hypothèse:** La section est regardée depuis le début de la barre, sa face inférieure sur la fibre en traits interrompus : N, V\_z, M\_y et T sont ceux du système, M\_z et V\_y ont le signe opposé (par défaut, non vérifié dans la norme).

**Les endroits déterminants – Sécurité structurale**

| Cas de charge | déterminant pour | $N\ [\mathrm{kN}]$ | $V_y\ [\mathrm{kN}]$ | $V_z\ [\mathrm{kN}]$ | $T\ [\mathrm{kNm}]$ | $M_y\ [\mathrm{kNm}]$ | $M_z\ [\mathrm{kNm}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT, L2 à x = 2.99 m | max M\_y | $0.00$ | $0.00$ | $0.00$ | $0.00$ | $150.11$ | $0.00$ |
| GZT, L2 à x = 6.00 m | max \|V\_z\| | $0.00$ | $0.00$ | $-99.65$ | $0.00$ | $0.00$ | $0.00$ |

**Les endroits déterminants – Aptitude au service, quasi permanent**

| Cas de charge | déterminant pour | $N\ [\mathrm{kN}]$ | $V_y\ [\mathrm{kN}]$ | $V_z\ [\mathrm{kN}]$ | $T\ [\mathrm{kNm}]$ | $M_y\ [\mathrm{kNm}]$ | $M_z\ [\mathrm{kNm}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Quasi permanent, L2 à x = 3.04 m | max M\_y | $0.00$ | $0.00$ | $0.00$ | $0.00$ | $107.03$ | $0.00$ |
| Quasi permanent, L2 à x = 0.00 m | min M\_y, max \|V\_z\| | $0.00$ | $0.00$ | $74.58$ | $0.00$ | $-6.48$ | $0.00$ |

**Effort tranchant via les ressorts des parois**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsion dans les cellules (Bredt, multicellulaire)** *(SIA 262:2025, 4.3.5.2, (55), figure 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Force d’une paroi : son flux de cisaillement sur sa longueur** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Résistance d’une paroi (treillis, sa longueur l comme bras de levier)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Champ de compression**

| Limite | Valeur |
| :--- | ---: |
| $\alpha_{min}$ | $30{}^{\circ}$ |
| $\alpha_{max}$ | $45{}^{\circ}$ |
| $k_c$ | $0.55$ |

**Parois de contreventement et leur rigidité**

| Paroi | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | $k = b_w l\ [\mathrm{mm}^2]$ | $A_{sw}/s\ [\mathrm{mm^2/m}]$ | Cellule |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Paroi 1 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Paroi 2 | $500$ | $100$ | $50000$ | $524$ | 1 |
| Paroi 3 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Paroi 4 | $500$ | $100$ | $50000$ | $524$ | 1 |

#### Feld

**Action**

| Action | Valeur |  |
| :--- | ---: | :--- |
| V\_y,Ed | $0.0$ | kN |
| V\_z,Ed | $150.0$ | kN |
| T\_Ed | $15.0$ | kNm |

**Décalage : moment des composantes de l’effort tranchant autour du centre de gravité**

$$
\Delta T = \sum_i V_i \cdot r_i = 0\,\mathrm{kNm}
$$

**Ce que reprennent les cellules**

$$
T_{Zellen} = T_{Ed} - \Delta T = 15\,\mathrm{kNm} - 0\,\mathrm{kNm} = 15\,\mathrm{kNm}
$$

**Flux de cisaillement de circulation des cellules (Bredt)**

| Cellule | $A_k\ [\mathrm{mm}^2]$ | $q_k\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: |
| Cellule 1 | $100000$ | $75.0$ |

**Pour chaque paroi : force du ressort, force totale, résistance**

| Paroi | $V_i\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd,s}\ [\mathrm{kN}]$ | $V_{Rd,c}\ [\mathrm{kN}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $\alpha_{eff}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Paroi 1 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Paroi 2 | $75.0$ | $112.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $1.75$ |
| Paroi 3 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Paroi 4 | $-75.0$ | $37.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $5.26$ |

Déterminant : Paroi 2.

**Degré de conformité**

$$
\alpha_{eff,V,\text{Feld}} = \frac{V_{Rd}}{V_{Ed}} = \frac{197.2\,\mathrm{kN}}{112.5\,\mathrm{kN}} = 1.75 \quad \Rightarrow \quad \text{satisfait}
$$

**Force de traction longitudinale due au champ de compression des parois, par paroi en son milieu**

| Force de traction longitudinale | Valeur |  |
| :--- | ---: | :--- |
| $\Delta N = \sum \vert q\vert \, l \cot\alpha$ | $311.8$ | kN |
| $\Delta M_y = -\sum \Delta N_i (z_i - z_S)$ | $0.0$ | kNm |
| $\Delta M_z = -\sum \Delta N_i (y_i - y_S)$ | $-13.0$ | kNm |

Pour chaque paroi, ΔN\_i = \|q\|·l·cot α, moitié dans chaque membrure (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4).

#### GZT, L2 à x = 6.00 m

**Action**

| Action | Valeur |  |
| :--- | ---: | :--- |
| V\_y,Ed | $0.0$ | kN |
| V\_z,Ed | $-99.6$ | kN |
| T\_Ed | $0.0$ | kNm |

**Décalage : moment des composantes de l’effort tranchant autour du centre de gravité**

$$
\Delta T = \sum_i V_i \cdot r_i = 0\,\mathrm{kNm}
$$

**Ce que reprennent les cellules**

$$
T_{Zellen} = T_{Ed} - \Delta T = 0\,\mathrm{kNm} - \left(0\,\mathrm{kNm}\right) = 0\,\mathrm{kNm}
$$

**Flux de cisaillement de circulation des cellules (Bredt)**

| Cellule | $A_k\ [\mathrm{mm}^2]$ | $q_k\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: |
| Cellule 1 | $100000$ | $0.0$ |

**Pour chaque paroi : force du ressort, force totale, résistance**

| Paroi | $V_i\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd,s}\ [\mathrm{kN}]$ | $V_{Rd,c}\ [\mathrm{kN}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $\alpha_{eff}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Paroi 1 | $0.0$ | $0.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $\infty$ |
| Paroi 2 | $-49.8$ | $49.8$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $3.96$ |
| Paroi 3 | $0.0$ | $0.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $\infty$ |
| Paroi 4 | $49.8$ | $49.8$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $3.96$ |

Déterminant : Paroi 2.

**Degré de conformité**

$$
\alpha_{eff,V,\text{GZT, L2 bei x = 6.00 m}} = \frac{V_{Rd}}{V_{Ed}} = \frac{197.2\,\mathrm{kN}}{49.8\,\mathrm{kN}} = 3.96 \quad \Rightarrow \quad \text{satisfait}
$$

**Force de traction longitudinale due au champ de compression des parois, par paroi en son milieu**

| Force de traction longitudinale | Valeur |  |
| :--- | ---: | :--- |
| $\Delta N = \sum \vert q\vert \, l \cot\alpha$ | $172.6$ | kN |
| $\Delta M_y = -\sum \Delta N_i (z_i - z_S)$ | $0.0$ | kNm |
| $\Delta M_z = -\sum \Delta N_i (y_i - y_S)$ | $0.0$ | kNm |

Pour chaque paroi, ΔN\_i = \|q\|·l·cot α, moitié dans chaque membrure (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4).

**Plan des déformations spécifiques et forces intérieures** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Degré de conformité à effort normal fixe et direction fixe**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : coefficient de la parabole** *(SIA 262:2025, 4.2.1.6, (27); borne inférieure 1 par défaut)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : Béton, parabole-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{au-delà de la déformation spécifique ultime en compression}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{traction, fissuré}) \end{cases}
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : Valeurs du béton**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Loi de comportement B500B, Valeurs de dimensionnement : Acier, bilinéaire** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{au-delà de l’allongement à la rupture}) \end{cases}
$$

**Loi de comportement B500B, Valeurs de dimensionnement : Valeurs de l’acier**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Effort normal pur**

| Limite | Valeur |
| :--- | ---: |
| traction pure, uniforme | $N_{Rd}^{+} = 644.7\,\mathrm{kN}$ |
| compression pure, uniforme | $N_{Rd}^{-} = -4163.5\,\mathrm{kN}$ |

#### Feld

**Action**

| Action | Valeur |  |
| :--- | ---: | :--- |
| N\_Ed | $0.0$ | kN |
| M\_y,Ed | $150.0$ | kNm |
| M\_z,Ed | $0.0$ | kNm |
| ΔN dû à l’effort tranchant et à la torsion | $311.8$ | kN |
| ΔM\_y | $0.0$ | kNm |
| ΔM\_z | $-13.0$ | kNm |
| N (vérifié) | $311.8$ | kN |
| M\_y (vérifié) | $150.0$ | kNm |
| M\_z (vérifié) | $-13.0$ | kNm |

État de rupture : direction de traction n = (0.282 ; -0.959), -73.6° à partir de l’axe y. L’axe neutre est perpendiculaire à la direction de traction, à 239.0 mm du côté comprimé du centre de gravité.

**Plan des déformations spécifiques**

| $\varepsilon_0\ [\text{‰}]$ | $\kappa\ [\mathrm{1/m}]$ |
| ---: | ---: |
| $9.183$ | $0.03841$ |

**Forces à l’état de rupture – béton comme résultante, armature par élément**

| Partie | $F\ [\mathrm{kN}]$ | $y\ [\mathrm{mm}]$ | $z\ [\mathrm{mm}]$ | $\varepsilon\ [\text{‰}]$ | $\sigma\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| C30/37 | $-235.3$ | $96.2$ | $571.6$ | – | – |
| Ligne 1 | $546.4$ | $150.0$ | $50.0$ | $17.31 \ldots 19.48$ | $435$ |
| Ligne 2 | $0.7$ | $7006.6$ | $550.0$ | $-1.12 \ldots 1.05$ | $-223 \ldots 211$ |

**Contrôle : effort normal**

$$
N_{Rd} = \sum F_i = 311.8\,\mathrm{kN}
$$

**Contrôle : moment autour de y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S) = 200.3\,\mathrm{kNm}
$$

**Contrôle : moment autour de z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S) = -17.3\,\mathrm{kNm}
$$

**Résistance dans la direction de l’action**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(200.3\,\mathrm{kNm}\right)^{2} + \left(-17.3\,\mathrm{kNm}\right)^{2}} = 201.1\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{eff,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{201.1\,\mathrm{kNm}}{150.6\,\mathrm{kNm}} = 1.34 \quad \Rightarrow \quad \text{satisfait}
$$

#### GZT, L2 à x = 2.99 m

Déterminant parmi 2 endroits du système de poutres : tous sont calculés, seul celui-ci est détaillé.

**Action**

| Action | Valeur |  |
| :--- | ---: | :--- |
| N\_Ed | $0.0$ | kN |
| M\_y,Ed | $150.1$ | kNm |
| M\_z,Ed | $0.0$ | kNm |
| ΔN dû à l’effort tranchant et à la torsion | $0.0$ | kN |
| ΔM\_y | $0.0$ | kNm |
| ΔM\_z | $0.0$ | kNm |
| N (vérifié) | $0.0$ | kN |
| M\_y (vérifié) | $150.1$ | kNm |
| M\_z (vérifié) | $0.0$ | kNm |

ΔN et ΔM sont calculés pour ce cas de charge sous « Effort tranchant et torsion » ; seul le déterminant y est détaillé.

État de rupture : direction de traction n = (0.000 ; -1.000), -90.0° à partir de l’axe y. L’axe neutre est perpendiculaire à la direction de traction, à 208.1 mm du côté comprimé du centre de gravité.

**Plan des déformations spécifiques**

| $\varepsilon_0\ [\text{‰}]$ | $\kappa\ [\mathrm{1/m}]$ |
| ---: | ---: |
| $7.929$ | $0.03810$ |

**Forces à l’état de rupture – béton comme résultante, armature par élément**

| Partie | $F\ [\mathrm{kN}]$ | $y\ [\mathrm{mm}]$ | $z\ [\mathrm{mm}]$ | $\varepsilon\ [\text{‰}]$ | $\sigma\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| C30/37 | $-478.7$ | $150.0$ | $559.4$ | – | – |
| Ligne 1 | $546.4$ | $150.0$ | $50.0$ | $17.45$ | $435$ |
| Ligne 2 | $-67.7$ | $150.0$ | $550.0$ | $-1.60$ | $-319$ |

**Contrôle : effort normal**

$$
N_{Rd} = \sum F_i = 0\,\mathrm{kN}
$$

**Contrôle : moment autour de y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S) = 277.7\,\mathrm{kNm}
$$

**Contrôle : moment autour de z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S) = 0\,\mathrm{kNm}
$$

**Résistance dans la direction de l’action**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(277.7\,\mathrm{kNm}\right)^{2} + \left(0\,\mathrm{kNm}\right)^{2}} = 277.7\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{eff,\text{GZT, L2 bei x = 2.99 m}} = \frac{M_{Rd}}{M_{Ed}} = \frac{277.7\,\mathrm{kNm}}{150.1\,\mathrm{kNm}} = 1.85 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans l’acier sous action quasi permanente

**Options de calcul**

$$
\varphi = 0 \qquad \text{caractéristique}\ f_{ck},\ f_{yk} \qquad \text{Précis, sans simplification}
$$

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Quelles valeurs sont adoptées

**Module d’élasticité effectif C30/37** *(SIA 262:2025, 3.1.2.6.1, (12))*

$$
E_{c,eff} = \frac{E_{cm}}{1 + \varphi} = \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{1 + 0} = 33620\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Lois de comportement à l’état de service, C30/37 : coefficient de la parabole** *(SIA 262:2025, 4.2.1.6, (27); borne inférieure 1 par défaut)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{c,eff}}{400 \cdot f_{ck}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 2.8
$$

**Lois de comportement à l’état de service, C30/37 : Béton, parabole-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{ck} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{ck} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{au-delà de la déformation spécifique ultime en compression}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{traction, fissuré}) \end{cases}
$$

**Lois de comportement à l’état de service, C30/37 : Valeurs du béton**

$$
f_{ck} = 30\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Lois de comportement à l’état de service, B500B : Acier, bilinéaire** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yk}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yk}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{au-delà de l’allongement à la rupture}) \end{cases}
$$

**Lois de comportement à l’état de service, B500B : Valeurs de l’acier**

$$
f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yk}^{-} = 500\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

#### Comment le plan des déformations spécifiques est trouvé

**Plan des déformations spécifiques et forces intérieures** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

#### Cas de charge quasi permanent – Quasi permanent, L2 à x = 3.04 m

Déterminant parmi 2 endroits du système de poutres : tous sont calculés, seul celui-ci est détaillé.

**Action**

$$
N_{Ed,\text{quasi-ständig}} = 0.0\ \mathrm{kN} \qquad M_{y,Ed,\text{quasi-ständig}} = 107.0\ \mathrm{kNm} \qquad M_{z,Ed,\text{quasi-ständig}} = 0.0\ \mathrm{kNm}
$$

**Plan des déformations spécifiques trouvé : direction de la traction, déformation spécifique au centre de gravité, courbure**

$$
\psi = -90.0^\circ \qquad \varepsilon_0 = 0.3375\,\text{‰} \qquad \kappa = 0.00203\,\mathrm{m}^{-1}
$$

**Contrôle : le plan produit l’action**

$$
N_{int} = 0\,\mathrm{kN} \;\checkmark \qquad M_{y,int} = 107\,\mathrm{kNm} \;\checkmark \qquad M_{z,int} = 0\,\mathrm{kNm} \;\checkmark
$$

**Armature tendue, par élément la barre la plus défavorable**

| Élément | $\varepsilon_s\ [‰]$ | $\sigma_s\ [\mathrm{N/mm^2}]$ | $\sigma_{s,adm}\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: |
| Ligne 1 | $0.845$ | $169$ | $500$ |

Déterminant : Ligne 1 (y = 50 mm, z = 50 mm).

**Plus grande contrainte de traction dans l’armature**

$$
\sigma_s = 169\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{s,adm} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\begin{aligned}
  \alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 3.04 m}} &= \frac{\sigma_{s,adm}}{\sigma_s} \\
  &= \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{169\,\mathrm{N}/\mathrm{mm}^{2}} \\
  &= 2.96 \quad \Rightarrow \quad \text{satisfait}
\end{aligned}
$$

### Indicateurs

**Quantité d’armature par mètre cube de béton, sans étriers**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{1483\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{180000\,\mathrm{mm}^{2}} = 65\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Flexion et effort normal

**Moment résistant pour N\_Ed = 0, traction en bas**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 277.7\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en bas**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{91.9\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.167
$$

**Moment résistant pour N\_Ed = 0, traction en haut**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -56.2\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en haut**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{43.6\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.079
$$

**Moment résistant pour N\_Ed = 0, traction à gauche**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 70.4\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à gauche**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Moment résistant pour N\_Ed = 0, traction à droite**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -70.4\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à droite**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Traction pure, déformation spécifique uniforme**

$$
N_{Rd}^{+} = 644.7\,\mathrm{kN}
$$

**Compression pure, déformation spécifique uniforme**

$$
N_{Rd}^{-} = -4163.5\,\mathrm{kN}
$$

#### Effort tranchant et torsion des parois de contreventement

**Résistance à l’effort tranchant en z : par paroi**

| Paroi | $V_1\ [\mathrm{kN}\ \text{par}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Paroi 1 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Paroi 2 | $0.500$ | $30$ | $197.2$ | $394.3$ |
| Paroi 3 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Paroi 4 | $0.500$ | $30$ | $197.2$ | $394.3$ |

**Résistance à l’effort tranchant en z, seul – déterminant Paroi 2** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{z,Rd} = 394.3\,\mathrm{kN}
$$

**Résistance à l’effort tranchant en y : par paroi**

| Paroi | $V_1\ [\mathrm{kN}\ \text{par}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Paroi 1 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Paroi 2 | $0.000$ | $30$ | $197.2$ | $\infty$ |
| Paroi 3 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Paroi 4 | $0.000$ | $30$ | $197.2$ | $\infty$ |

**Résistance à l’effort tranchant en y, seul – déterminant Paroi 1** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{y,Rd} = 157.7\,\mathrm{kN}
$$

**Résistance à la torsion : par paroi**

| Paroi | $V_1\ [\mathrm{kN}\ \text{par}\ \mathrm{kNm}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Paroi 1 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Paroi 2 | $2.500$ | $30$ | $197.2$ | $78.9$ |
| Paroi 3 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Paroi 4 | $2.500$ | $30$ | $197.2$ | $78.9$ |

**Résistance à la torsion, seul – déterminant Paroi 1** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5; 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
T_{Rd} = 78.9\,\mathrm{kNm}
$$

### Analyse de section : Kern aus vier Wänden

**Aire et centre de gravité d’un polygone (théorème de Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Moments d’inertie d’un polygone, relatifs au centre de gravité**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Polygones de la section**

| Polygone | Matériau | se trouve dans | Angles | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Polygone 1 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $125.0$ |
| Polygone 2 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $9875.0$ |
| Polygone 3 | C30/37 | – | $4$ | $1250000$ | $125.0$ | $5000.0$ |
| Polygone 4 | C30/37 | – | $4$ | $1250000$ | $11875.0$ | $5000.0$ |

**Aire de la section brute**

$$
A = 5000000\,\mathrm{mm}^{2}
$$

**Centre de gravité, y**

$$
y_S = 6000\,\mathrm{mm}
$$

**Centre de gravité, z**

$$
z_S = 5000\,\mathrm{mm}
$$

**Moment d’inertie autour de y**

$$
I_y = 64635416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Moment d’inertie autour de z**

$$
I_z = 91510416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Produit d’inertie**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Espacement d’une ligne de barres : intervalles égaux, arrondis à la longueur**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Armature**

| Élément | $\text{Position}\ [\mathrm{mm}]$ | Armature | Acier | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Ligne 1 | $(3550;\ 50) \rightarrow (8450;\ 50)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |
| Ligne 2 | $(3550;\ 200) \rightarrow (8450;\ 200)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |
| Ligne 3 | $(3550;\ 9800) \rightarrow (8450;\ 9800)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |
| Ligne 4 | $(3550;\ 9950) \rightarrow (8450;\ 9950)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |
| Ligne 5 | $(50;\ 2550) \rightarrow (50;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |
| Ligne 6 | $(200;\ 2550) \rightarrow (200;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |
| Ligne 7 | $(11800;\ 2550) \rightarrow (11800;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |
| Ligne 8 | $(11950;\ 2550) \rightarrow (11950;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{choisie } 150)$ | B500B | $3845$ |

**Aire d’acier de l’armature**

$$
A_{s,tot} = 30762\,\mathrm{mm}^{2}
$$

**Plan des déformations spécifiques et forces intérieures** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Degré de conformité à effort normal fixe et direction fixe**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : coefficient de la parabole** *(SIA 262:2025, 4.2.1.6, (27); borne inférieure 1 par défaut)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : Béton, parabole-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{au-delà de la déformation spécifique ultime en compression}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{traction, fissuré}) \end{cases}
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : Valeurs du béton**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Loi de comportement B500B, Valeurs de dimensionnement : Acier, bilinéaire** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{au-delà de l’allongement à la rupture}) \end{cases}
$$

**Loi de comportement B500B, Valeurs de dimensionnement : Valeurs de l’acier**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Effort normal pur**

| Limite | Valeur |
| :--- | ---: |
| traction pure, uniforme | $N_{Rd}^{+} = 13375.0\,\mathrm{kN}$ |
| compression pure, uniforme | $N_{Rd}^{-} = -111689.7\,\mathrm{kN}$ |

### Indicateurs

**Quantité d’armature par mètre cube de béton, sans étriers**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{30762\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{5000000\,\mathrm{mm}^{2}} = 48\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Flexion et effort normal

**Moment résistant pour N\_Ed = 0, traction en bas**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 65766.6\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en bas**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Moment résistant pour N\_Ed = 0, traction en haut**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -65766.6\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en haut**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Moment résistant pour N\_Ed = 0, traction à gauche**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 79089.7\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à gauche**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Moment résistant pour N\_Ed = 0, traction à droite**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -79089.7\,\mathrm{kNm}
$$

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à droite**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Traction pure, déformation spécifique uniforme**

$$
N_{Rd}^{+} = 13375\,\mathrm{kN}
$$

**Compression pure, déformation spécifique uniforme**

$$
N_{Rd}^{-} = -111689.7\,\mathrm{kN}
$$

### Neige et vent : Halle avec toiture à deux versants

**Altitude du site** *(SIA 261:2020, annexe D)*

$$
H_M = 600\,\mathrm{m}
$$

**Largeur du bâtiment le long du faîte**

$$
b = 30\,\mathrm{m}
$$

**Profondeur du bâtiment perpendiculairement au faîte**

$$
d = 15\,\mathrm{m}
$$

**Hauteur du bâtiment jusqu’au point le plus haut** *(SIA 261:2020, 6.2.2.3)*

$$
h = 10\,\mathrm{m}
$$

**Pente du côté gauche de la toiture** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\alpha_1 = 20{}^{\circ}
$$

**Pente du côté droit de la toiture** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\alpha_2 = 45{}^{\circ}
$$

**Coefficient thermique** *(SIA 261:2020, 5.2.5)*

$$
C_T = 1
$$

**Facteur dynamique** *(SIA 261:2020, 6.3.5)*

$$
c_d = 1
$$

#### Neige sur le terrain

> **Hypothèse:** La charge de neige agit verticalement et vaut par m² en plan, non par m² de surface de toiture (SIA 261:2020, 5.2.2, éq. (9)). Toutes les valeurs sont caractéristiques, sans facteur de charge.

> **Hypothèse:** Le supplément à l’altitude est lu sur la carte (SIA 261:2020, annexe D) ; l’outil ne la connaît pas et ne le contrôle pas.

**Altitude de référence** *(SIA 261:2020, annexe D)*

$$
h_0 = H_M + \Delta h_0 = 600\,\mathrm{m} + 0\,\mathrm{m} = 600\,\mathrm{m}
$$

**Charge de neige sur terrain horizontal** *(SIA 261:2020, 5.2.6, éq. (10))*

$$
\begin{aligned}
  s_k &= \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= \max\left\{\left[1 + \left(\frac{600}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= 1.58\,\mathrm{kN}/\mathrm{m}^{2} \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
\end{aligned}
$$

#### Neige sur la toiture

**Coefficient d’exposition, situation face au vent normale** *(SIA 261:2020, 5.2.4)*

$$
C_e = 1
$$

**Coefficient de forme de la toiture : Toiture, côté gauche** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\begin{aligned}
  \mu_{1,1} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 20}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \quad \left(\alpha_1\ \text{en}\ {}^{\circ}\right)
\end{aligned}
$$

**Charge de neige : Toiture, côté gauche** *(SIA 261:2020, 5.2.2, éq. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k = 0.8 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 1.26\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Coefficient de forme de la toiture : Toiture, côté droit** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\begin{aligned}
  \mu_{1,2} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_2}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 45}{30};\ 0\right);\ 1\right] \\
  &= 0.4 \quad \left(\alpha_2\ \text{en}\ {}^{\circ}\right)
\end{aligned}
$$

**Charge de neige : Toiture, côté droit** *(SIA 261:2020, 5.2.2, éq. (9))*

$$
q_{k,2} = \mu_{1,2} \cdot C_e \cdot C_T \cdot s_k = 0.4 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 0.63\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Schémas de charge, q en kN/m²**

| Schéma de charge | Toiture, côté gauche | Toiture, côté droit |
| ---: | ---: | ---: |
| 1, uniforme | $1.26$ | $0.63$ |
| 2, côté gauche balayé | $0.63$ | $0.63$ |
| 2, côté droit balayé | $1.26$ | $0.32$ |

#### Coefficients de réduction

**Coefficient de réduction, rare** *(SIA 260:2013, tableau 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) = \max\left(1 - \frac{60}{600};\ 0\right) = 0.9 \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
$$

**Coefficient de réduction, fréquent** *(SIA 260:2013, tableau 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) = \max\left(1 - \frac{250}{600};\ 0\right) = 0.58 \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
$$

**Coefficient de réduction, quasi permanent** *(SIA 260:2013, tableau 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) = \max\left(1 - \frac{1000}{600};\ 0\right) = 0 \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
$$

#### Non calculé

> **Remarque:** Ne sont pas compris les schémas de charge des toitures à deux versants juxtaposées et des toitures cintrées (SIA 261:2020, figure 3).

#### Pression dynamique

> **Hypothèse:** La valeur de référence de la pression dynamique est lue sur la carte (SIA 261:2020, annexe E) ; l’outil ne connaît pas la carte et ne contrôle pas la valeur.

> **Hypothèse:** La pression dynamique est calculée au point le plus haut du bâtiment et reste identique sur toute la hauteur (SIA 261:2020, 6.2.2.3). Toutes les valeurs sont caractéristiques, sans facteur de charge.

**Coefficient de profil de vitesse dans la catégorie de terrain III** *(SIA 261:2020, 6.2.1.2, éq. (12), tableau 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2 = 1.6 \cdot \left[\left(\frac{10\,\mathrm{m}}{450\,\mathrm{m}}\right)^{0.23} + 0.375\right]^2 = 1.003
$$

**Pression dynamique au point le plus haut** *(SIA 261:2020, 6.2.1.1, éq. (11))*

$$
q_p = c_h \cdot q_{p0} = 1.003 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Coefficients

Le bâtiment a h : b : d = 0.67 : 2.00 : 1. Les coefficients du tableau 36 pour h : b : d = 0.5 : 2 : 1, toiture à deux versants 30° sont valables (SIA 261:2020, annexe C) ; aucune interpolation n’est faite entre les tableaux.

Le vent de droite est l’image en miroir de celui de gauche.

**Coefficients de pression, pression positive, succion négative**

| Surface | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Paroi gauche | $0.60$ | $0.35$ | $0.30$ | $-0.20$ | $-0.35$ |
| Paroi droite | $-0.35$ | $-0.35$ | $-0.35$ | $-0.20$ | $0.60$ |
| Mur pignon arrière | $-0.30$ | $-0.20$ | $0.30$ | $0.65$ | $-0.30$ |
| Mur pignon avant | $-0.30$ | $-0.30$ | $-0.35$ | $-0.25$ | $-0.30$ |
| Toiture, gauche, arrière | $0.30$ | $0.30$ | $0.20\ /\ -0.20$ | $-0.45$ | $-0.55$ |
| Toiture, gauche, avant | $0.30$ | $0.20\ /\ -0.20$ | $-0.15$ | $-0.20$ | $-0.55$ |
| Toiture, droite, arrière | $-0.55$ | $-0.55$ | $-0.80$ | $-0.45$ | $0.30$ |
| Toiture, droite, avant | $-0.55$ | $-0.55$ | $-0.55$ | $-0.20$ | $0.30$ |
| Bande de toiture m | $-0.65$ | $-0.85$ | $-1.10$ | $-0.25$ | $-0.65$ |
| Bande de toiture n | $-0.55$ | $-0.60$ | $-0.95$ | $-1.20$ | $-0.55$ |
| Bande de paroi o | $-0.90$ | $-1.00$ | $-0.65$ | $-0.50$ | $-0.90$ |
| Intérieur, non étanche : partout pareil | $0.10\ /\ -0.10$ | $-0.15$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ |

#### Pression du vent sur les surfaces

**Par exemple : Paroi gauche, vent 0°, de gauche** *(SIA 261:2020, 6.2.2.1, éq. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p = 0.6 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.54\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression du vent à l’extérieur et à l’intérieur, en kN/m²**

| Surface | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Paroi gauche | $0.54$ | $0.32$ | $0.27$ | $-0.18$ | $-0.32$ |
| Paroi droite | $-0.32$ | $-0.32$ | $-0.32$ | $-0.18$ | $0.54$ |
| Mur pignon arrière | $-0.27$ | $-0.18$ | $0.27$ | $0.59$ | $-0.27$ |
| Mur pignon avant | $-0.27$ | $-0.27$ | $-0.32$ | $-0.23$ | $-0.27$ |
| Toiture, gauche, arrière | $0.27$ | $0.27$ | $0.18\ /\ -0.18$ | $-0.41$ | $-0.50$ |
| Toiture, gauche, avant | $0.27$ | $0.18\ /\ -0.18$ | $-0.14$ | $-0.18$ | $-0.50$ |
| Toiture, droite, arrière | $-0.50$ | $-0.50$ | $-0.72$ | $-0.41$ | $0.27$ |
| Toiture, droite, avant | $-0.50$ | $-0.50$ | $-0.50$ | $-0.18$ | $0.27$ |
| Bande de toiture m | $-0.59$ | $-0.77$ | $-0.99$ | $-0.23$ | $-0.59$ |
| Bande de toiture n | $-0.50$ | $-0.54$ | $-0.86$ | $-1.08$ | $-0.50$ |
| Bande de paroi o | $-0.81$ | $-0.90$ | $-0.59$ | $-0.45$ | $-0.81$ |
| Intérieur | $0.09\ /\ -0.09$ | $-0.14$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ |

**Extérieur moins intérieur, en kN/m² : ce que la surface supporte**

| Surface | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Paroi gauche | $0.63\ /\ 0.45$ | $0.45$ | $0.36\ /\ 0.18$ | $-0.09\ /\ -0.27$ | $-0.23\ /\ -0.41$ |
| Paroi droite | $-0.23\ /\ -0.41$ | $-0.18$ | $-0.23\ /\ -0.41$ | $-0.09\ /\ -0.27$ | $0.63\ /\ 0.45$ |
| Mur pignon arrière | $-0.18\ /\ -0.36$ | $-0.05$ | $0.36\ /\ 0.18$ | $0.68\ /\ 0.50$ | $-0.18\ /\ -0.36$ |
| Mur pignon avant | $-0.18\ /\ -0.36$ | $-0.14$ | $-0.23\ /\ -0.41$ | $-0.14\ /\ -0.32$ | $-0.18\ /\ -0.36$ |
| Toiture, gauche, arrière | $0.36\ /\ 0.18$ | $0.41$ | $0.27\ /\ -0.27$ | $-0.32\ /\ -0.50$ | $-0.41\ /\ -0.59$ |
| Toiture, gauche, avant | $0.36\ /\ 0.18$ | $0.32\ /\ -0.05$ | $-0.05\ /\ -0.23$ | $-0.09\ /\ -0.27$ | $-0.41\ /\ -0.59$ |
| Toiture, droite, arrière | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.63\ /\ -0.81$ | $-0.32\ /\ -0.50$ | $0.36\ /\ 0.18$ |
| Toiture, droite, avant | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.41\ /\ -0.59$ | $-0.09\ /\ -0.27$ | $0.36\ /\ 0.18$ |
| Bande de toiture m | $-0.50\ /\ -0.68$ | $-0.63$ | $-0.90\ /\ -1.08$ | $-0.14\ /\ -0.32$ | $-0.50\ /\ -0.68$ |
| Bande de toiture n | $-0.41\ /\ -0.59$ | $-0.41$ | $-0.77\ /\ -0.95$ | $-0.99\ /\ -1.17$ | $-0.41\ /\ -0.59$ |
| Bande de paroi o | $-0.72\ /\ -0.90$ | $-0.77$ | $-0.50\ /\ -0.68$ | $-0.36\ /\ -0.54$ | $-0.72\ /\ -0.90$ |

Sur les bandes m, n et o, la pression est localement plus élevée ; ces bandes ont une largeur de b/10 et d/10, et la figure du tableau 36 montre où elles se trouvent. Leurs forces ne s’ajoutent pas à celles des grandes surfaces. Pour les tuiles, les vitres et leurs fixations, le coefficient −2.0 est valable aux endroits défavorables (SIA 261:2020, annexe C, figure 22).

#### Forces du vent sur l’ensemble du bâtiment

Le long d’un axe, le facteur de réduction de la paroi frappée par le vent est valable, en oblique le plus défavorable des deux ; pour la force sur la toiture, il vaut 1.0. Il est lu sur le diagramme de la norme (SIA 261:2020, 6.3.3, figure 9).

**Force du vent perpendiculaire au faîte, vent 0°, de gauche** *(SIA 261:2020, 6.2.3.2, éq. (15))*

$$
\begin{aligned}
  Q_{k,1} &= c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1} \\
  &= 0.81 \cdot 1 \cdot 0.89 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 300\,\mathrm{m}^{2} \\
  &= 194.9\,\mathrm{kN}
\end{aligned}
$$

**Force du vent le long du faîte, vent 90°, de l’arrière** *(SIA 261:2020, 6.2.3.2, éq. (15))*

$$
\begin{aligned}
  Q_{k,2} &= c_{red,2} \cdot c_d \cdot c_{f2} \cdot q_p \cdot A_{ref,2} \\
  &= 0.86 \cdot 1 \cdot 0.9 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 120\,\mathrm{m}^{2} \\
  &= 83.7\,\mathrm{kN}
\end{aligned}
$$

**Force verticale du vent, vent 45°, en oblique de gauche** *(SIA 261:2020, 6.2.3.2, éq. (15))*

$$
\begin{aligned}
  Q_{k,3} &= c_{red,3} \cdot c_d \cdot c_{f3} \cdot q_p \cdot A_{ref,3} \\
  &= 1 \cdot 1 \cdot \left(-0.43\right) \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 450\,\mathrm{m}^{2} \\
  &= -174.6\,\mathrm{kN}
\end{aligned}
$$

**Forces en kN : transversale vers la droite, longitudinale vers l’avant, vers le bas**

| Vent | $c_{red}$ | $Q_{k,1}$ | $Q_{k,2}$ | $Q_{k,3}$ |
| ---: | ---: | ---: | ---: | ---: |
| 0°, de gauche | $0.81$ | $194.9$ | $0.0$ | $-52.8$ |
| 15°, en oblique de gauche | $0.86$ | $176.8$ | $9.3$ | $-101.5$ |
| 45°, en oblique de gauche | $0.86$ | $158.2$ | $60.5$ | $-174.6$ |
| 90°, de l’arrière | $0.86$ | $0.0$ | $83.7$ | $-134.0$ |
| 180°, de droite | $0.81$ | $-194.9$ | $0.0$ | $-52.8$ |

Elles agissent à au moins 5 % de la longueur du bâtiment à côté du centre et le font tourner sur lui-même (SIA 261:2020, 6.2.3.4).

#### Coefficients de réduction du vent

$$
\psi_0 = 0.6
$$

$$
\psi_1 = 0.5
$$

$$
\psi_2 = 0
$$

#### Non calculé

> **Remarque:** Ne sont pas compris les halles ouvertes, les auvents, les toitures en sheds et les tours, le frottement le long des grandes surfaces, les constructions voisines et un escarpement à côté du bâtiment.

### Système de poutres : Rahmen

**Aire de la section, « Stütze 300×300 » (Rectangle)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}} = 300\,\mathrm{mm} \cdot 300\,\mathrm{mm} = 90000\,\mathrm{mm}^{2}
$$

**Moment d’inertie autour de y, « Stütze 300×300 » (Rectangle)**

$$
I_{y,\text{Q1}} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12} = \frac{300\,\mathrm{mm} \cdot \left(300\,\mathrm{mm}\right)^{3}}{12} = 675\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Aire de la section, « Unterzug » (section brute de Analyse de section « Unterzug »)**

$$
A_{\text{Q2}} = 180000\,\mathrm{mm}^{2}
$$

**Moment d’inertie, « Unterzug » (section brute de Analyse de section « Unterzug »)**

$$
I_{\text{Q2}} = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Rigidité axiale, « Stütze 300×300 » en C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 90000\,\mathrm{mm}^{2} = 3026\,\mathrm{MN}
$$

**Rigidité à la flexion, « Stütze 300×300 » en C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y,\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 675\,\cdot 10^{6}\,\mathrm{mm}^{4} = 22693\,\mathrm{kNm}^{2}
$$

**Accélération de la pesanteur pour le poids propre (selon l’utilisateur)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Poids propre, « Stütze 300×300 » en C30/37**

$$
g_{k,\text{Q1}} = \rho_{sb} \cdot g \cdot A_{\text{Q1}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 90000\,\mathrm{mm}^{2} = 2.25\,\mathrm{kN}/\mathrm{m}
$$

**Rigidité axiale, « Unterzug » en C30/37**

$$
EA_{\text{Q2}} = E_{cm} \cdot A_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 180000\,\mathrm{mm}^{2} = 6052\,\mathrm{MN}
$$

**Rigidité à la flexion, « Unterzug » en C30/37**

$$
EI_{\text{Q2}} = E_{cm} \cdot I_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 5400\,\cdot 10^{6}\,\mathrm{mm}^{4} = 181547\,\mathrm{kNm}^{2}
$$

**Poids propre, « Unterzug » en C30/37**

$$
g_{k,\text{Q2}} = \rho_{sb} \cdot g \cdot A_{\text{Q2}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 180000\,\mathrm{mm}^{2} = 4.5\,\mathrm{kN}/\mathrm{m}
$$

> **Hypothèse:** Rigidité : E\_cm du béton, E\_a de l’acier de construction ou le E d’un matériau propre ; pour une section issue d’une dalle ou d’une analyse de section, au choix son E\_eq sous N et M, une rigidité sécante (SIA 262:2025, 4.1.4.1.2). Calculé sur la section non fissurée, comme la norme le prévoit en général pour l’analyse (4.1.4.1.3), mais sans l’armature et sans déformation de cisaillement. Équilibre sur le système non déformé (théorie du 1er ordre) : cela vaut tant que les effets du 2e ordre restent faibles (4.1.3.2.2). Les éléments comprimés élancés sont à vérifier selon 4.3.7 ; une inclinaison selon 4.1.3.2.3, (17) peut être introduite comme une charge horizontale.

> **Hypothèse:** La flèche w se mesure depuis les appuis (SIA 262:2025, 4.4.3.1.1), pour un porte-à-faux sur le double de la longueur (SIA 260:2013, 1.2.2). Les nœuds dans la travée ne l’interrompent pas. Si un autre barre est attaché à un nœud, la lecture la plus sévère vaut : la travée jusqu’à lui ou celle qui passe au-dessus de lui (par défaut, non vérifié dans la norme). w vaut à court terme, avec le E introduit et la section non fissurée, pour le béton la borne inférieure (SIA 262:2025, 4.4.3.2.2) ; les fissures et le fluage ne sont pas pris en compte.

**Barres**

| Barre | Nœuds | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Section | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Articulation | Appui linéaire |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $4.000$ | $90.0$ | Stütze 300×300 | $3026$ | $22693$ | – | – |
| L2 | K2 – K3 | $6.000$ | $0.0$ | Unterzug | $6052$ | $181547$ | – | – |
| L3 | K3 – K4 | $4.000$ | $-90.0$ | Stütze 300×300 | $3026$ | $22693$ | Début | – |

**Appui**

| Appui | Nœuds | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fixe | fixe | fixe |
| A2 | K4 | fixe | fixe | libre |

**Matrice de rigidité d’une barre, dans ses axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Des axes du système à ceux de la barre**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Forces nodales équivalentes en travail des charges sur une barre**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Matrice de rigidité globale et système d’équations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

Une articulation donne à l’extrémité de la barre sa propre rotation comme inconnue ; le nœud tourne indépendamment.

**Matrice de rigidité L1, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Matrice de rigidité L2, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 1.009 \cdot 10^{6} & 0 & 0 & -1.009 \cdot 10^{6} & 0 & 0 \\ 0 & 10086 & 30258 & 0 & -10086 & 30258 \\ 0 & 30258 & 121031 & 0 & -30258 & 60516 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.009 \cdot 10^{6} & 0 & 0 \\ 0 & -10086 & -30258 & 0 & 10086 & -30258 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 \end{bmatrix}
$$

**Matrice de rigidité L3, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Efforts intérieurs à partir des forces aux extrémités de la barre**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Déformée et déplacement longitudinal**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

8 inconnues : 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. φ(L3, Début), 8. φ(K4).

**Matrice de rigidité globale (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 1.013 \cdot 10^{6} & 0 & 8510 & -1.009 \cdot 10^{6} & 0 & 0 & 0 & 0 \\ 0 & 766530 & 30258 & 0 & -10086 & 30258 & 0 & 0 \\ 8510 & 30258 & 143724 & 0 & -30258 & 60516 & 0 & 0 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.013 \cdot 10^{6} & 0 & 0 & 8510 & 8510 \\ 0 & -10086 & -30258 & 0 & 766530 & -30258 & 0 & 0 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 & 0 & 0 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 22693 & 11347 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 11347 & 22693 \end{bmatrix}
$$

#### Cas de charge « Eigengewicht »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -18.00 \\ -13.50 \\ 0 \\ -18.00 \\ 13.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 4.198 \cdot 10^{-4} \\ -2.406 \cdot 10^{-5} \\ -2.099 \cdot 10^{-4} \\ 4.198 \cdot 10^{-4} \\ -2.353 \cdot 10^{-5} \\ 2.166 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.42$ | $-0.02$ | $-0.210$ |
| K3 | $0.42$ | $-0.02$ | $0.217$ |
| K4 | $0.00$ | $0.00$ | $-0.105$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-22.7$ | $0.0$ | $-1.2$ | $-13.7$ | $0.0$ | $-1.2$ |
| L2 | $0.0$ | $13.7$ | $-1.2$ | $0.0$ | $-13.3$ | $0.0$ |
| L3 | $-13.3$ | $0.0$ | $0.0$ | $-22.3$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $22.7$ | $1.2$ |
| A2 (K4) | $0.0$ | $22.3$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-22.7\ \mathrm{kN}$ | $0.00$ | $-13.7\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-1.2\ \mathrm{kNm}$ | $0.00$ | $-1.2\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.10\ \mathrm{mm}$ | $2.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-13.3\ \mathrm{kN}$ | $6.00$ | $13.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-1.2\ \mathrm{kNm}$ | $0.00$ | $19.7\ \mathrm{kNm}$ | $3.04$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.40\ \mathrm{mm}$ | $3.02$ |
| L3 | $N$ | $-22.3\ \mathrm{kN}$ | $4.00$ | $-13.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $0.40$ | $14869$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.10$ | $38117$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-45.000$ | $45.000$ | $0.000$ | kN |
| $\sum M_0$ | $-135.000$ | $135.000$ | $0.000$ | kNm |

#### Cas de charge « Auflast »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -60.00 \\ -60.00 \\ 0 \\ -60.00 \\ 60.00 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001866 \\ -8.048 \cdot 10^{-5} \\ -9.328 \cdot 10^{-4} \\ 0.001866 \\ -7.815 \cdot 10^{-5} \\ 9.627 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.87$ | $-0.08$ | $-0.933$ |
| K3 | $1.87$ | $-0.08$ | $0.963$ |
| K4 | $0.00$ | $0.00$ | $-0.466$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-60.9$ | $0.0$ | $-5.3$ | $-60.9$ | $0.0$ | $-5.3$ |
| L2 | $0.0$ | $60.9$ | $-5.3$ | $0.0$ | $-59.1$ | $0.0$ |
| L3 | $-59.1$ | $0.0$ | $0.0$ | $-59.1$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $60.9$ | $5.3$ |
| A2 (K4) | $0.0$ | $59.1$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-60.9\ \mathrm{kN}$ | $0.00$ | $-60.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-5.3\ \mathrm{kNm}$ | $0.00$ | $-5.3\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.47\ \mathrm{mm}$ | $2.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-59.1\ \mathrm{kN}$ | $6.00$ | $60.9\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-5.3\ \mathrm{kNm}$ | $0.00$ | $87.4\ \mathrm{kNm}$ | $3.04$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $1.79\ \mathrm{mm}$ | $3.02$ |
| L3 | $N$ | $-59.1\ \mathrm{kN}$ | $0.00$ | $-59.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $1.79$ | $3345$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.47$ | $8576$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-120.000$ | $120.000$ | $0.000$ | kN |
| $\sum M_0$ | $-360.000$ | $360.000$ | $0.000$ | kNm |

#### Cas de charge « Wind »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ 0 \\ 4.000 \\ 0 \\ 0 \\ 0 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001577 \\ 1.658 \cdot 10^{-6} \\ -8.347 \cdot 10^{-5} \\ 0.001577 \\ -1.658 \cdot 10^{-6} \\ 4.090 \cdot 10^{-5} \\ -3.943 \cdot 10^{-4} \\ -3.943 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.58$ | $0.00$ | $-0.083$ |
| K3 | $1.58$ | $0.00$ | $0.041$ |
| K4 | $0.00$ | $0.00$ | $-0.394$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $1.3$ | $12.0$ | $-16.5$ | $1.3$ | $0.0$ | $7.5$ |
| L2 | $0.0$ | $-1.3$ | $7.5$ | $0.0$ | $-1.3$ | $0.0$ |
| L3 | $-1.3$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $-1.3$ | $16.5$ |
| A2 (K4) | $0.0$ | $1.3$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $1.3\ \mathrm{kN}$ | $0.00$ | $1.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $4.00$ | $12.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-16.5\ \mathrm{kNm}$ | $0.00$ | $7.5\ \mathrm{kNm}$ | $4.00$ |
| L1 | $w$ | $-0.13\ \mathrm{mm}$ | $0.72$ | $0.15\ \mathrm{mm}$ | $3.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-1.3\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $6.00$ | $7.5\ \mathrm{kNm}$ | $0.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.10\ \mathrm{mm}$ | $2.54$ |
| L3 | $N$ | $-1.3\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $4.00$ | L1 | $3.00$ | $0.15$ | $26583$ |
| L2 | $6.00$ | L2 | $2.54$ | $0.10$ | $62669$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum M_0$ | $-24.000$ | $24.000$ | $0.000$ | kNm |

#### Combinaison « GZT »

1\.35 · Eigengewicht + 1.35 · Auflast + 1.5 · Wind

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 9.000 \\ -105.3 \\ -93.22 \\ 0 \\ -105.3 \\ 99.23 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.005451 \\ -1.386 \cdot 10^{-4} \\ -0.001668 \\ 0.005451 \\ -1.398 \cdot 10^{-4} \\ 0.001653 \\ -0.001363 \\ -0.001363 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $5.45$ | $-0.14$ | $-1.668$ |
| K3 | $5.45$ | $-0.14$ | $1.653$ |
| K4 | $0.00$ | $0.00$ | $-1.363$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-111.0$ | $18.0$ | $-33.5$ | $-98.8$ | $0.0$ | $2.5$ |
| L2 | $0.0$ | $98.8$ | $2.5$ | $0.0$ | $-99.6$ | $0.0$ |
| L3 | $-99.6$ | $0.0$ | $0.0$ | $-111.8$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-18.0$ | $111.0$ | $33.5$ |
| A2 (K4) | $0.0$ | $111.8$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-111.0\ \mathrm{kN}$ | $0.00$ | $-98.8\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $4.00$ | $18.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-33.5\ \mathrm{kNm}$ | $0.00$ | $2.5\ \mathrm{kNm}$ | $4.00$ |
| L1 | $w$ | $-0.79\ \mathrm{mm}$ | $1.37$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-99.6\ \mathrm{kN}$ | $6.00$ | $98.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $6.00$ | $150.1\ \mathrm{kNm}$ | $2.99$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $3.11\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-111.8\ \mathrm{kN}$ | $4.00$ | $-99.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $3.11$ | $1932$ |
| L1 | $4.00$ | L1 | $1.37$ | $-0.79$ | $5038$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $18.000$ | $-18.000$ | $0.000$ | kN |
| $\sum F_z$ | $-222.750$ | $222.750$ | $0.000$ | kN |
| $\sum M_0$ | $-704.250$ | $704.250$ | $0.000$ | kNm |

#### Combinaison « GZG »

1 · Eigengewicht + 1 · Auflast + 1 · Wind

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ -78.00 \\ -69.50 \\ 0 \\ -78.00 \\ 73.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.003862 \\ -1.029 \cdot 10^{-4} \\ -0.001226 \\ 0.003862 \\ -1.033 \cdot 10^{-4} \\ 0.001220 \\ -9.656 \cdot 10^{-4} \\ -9.656 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $3.86$ | $-0.10$ | $-1.226$ |
| K3 | $3.86$ | $-0.10$ | $1.220$ |
| K4 | $0.00$ | $0.00$ | $-0.966$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-82.3$ | $12.0$ | $-23.0$ | $-73.3$ | $0.0$ | $1.0$ |
| L2 | $0.0$ | $73.3$ | $1.0$ | $0.0$ | $-73.7$ | $0.0$ |
| L3 | $-73.7$ | $0.0$ | $0.0$ | $-82.7$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $82.3$ | $23.0$ |
| A2 (K4) | $0.0$ | $82.7$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-82.3\ \mathrm{kN}$ | $0.00$ | $-73.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $4.00$ | $12.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-23.0\ \mathrm{kNm}$ | $0.00$ | $1.0\ \mathrm{kNm}$ | $4.00$ |
| L1 | $w$ | $-0.58\ \mathrm{mm}$ | $1.42$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-73.7\ \mathrm{kN}$ | $6.00$ | $73.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $6.00$ | $110.8\ \mathrm{kNm}$ | $2.99$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.29\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-82.7\ \mathrm{kN}$ | $4.00$ | $-73.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $2.29$ | $2620$ |
| L1 | $4.00$ | L1 | $1.42$ | $-0.58$ | $6882$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $-165.000$ | $165.000$ | $0.000$ | kN |
| $\sum M_0$ | $-519.000$ | $519.000$ | $0.000$ | kNm |

#### Combinaison « Quasi permanent »

1 · Eigengewicht + 1 · Auflast

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -78.00 \\ -73.50 \\ 0 \\ -78.00 \\ 73.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.002285 \\ -1.045 \cdot 10^{-4} \\ -0.001143 \\ 0.002285 \\ -1.017 \cdot 10^{-4} \\ 0.001179 \\ -5.713 \cdot 10^{-4} \\ -5.713 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $2.29$ | $-0.10$ | $-1.143$ |
| K3 | $2.29$ | $-0.10$ | $1.179$ |
| K4 | $0.00$ | $0.00$ | $-0.571$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-83.6$ | $0.0$ | $-6.5$ | $-74.6$ | $0.0$ | $-6.5$ |
| L2 | $0.0$ | $74.6$ | $-6.5$ | $0.0$ | $-72.4$ | $0.0$ |
| L3 | $-72.4$ | $0.0$ | $0.0$ | $-81.4$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $83.6$ | $6.5$ |
| A2 (K4) | $0.0$ | $81.4$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-83.6\ \mathrm{kN}$ | $0.00$ | $-74.6\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-6.5\ \mathrm{kNm}$ | $0.00$ | $-6.5\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.57\ \mathrm{mm}$ | $2.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-72.4\ \mathrm{kN}$ | $6.00$ | $74.6\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-6.5\ \mathrm{kNm}$ | $0.00$ | $107.0\ \mathrm{kNm}$ | $3.04$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.20\ \mathrm{mm}$ | $3.02$ |
| L3 | $N$ | $-81.4\ \mathrm{kN}$ | $4.00$ | $-72.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $2.20$ | $2731$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.57$ | $7001$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-165.000$ | $165.000$ | $0.000$ | kN |
| $\sum M_0$ | $-495.000$ | $495.000$ | $0.000$ | kNm |

### Système de poutres : Cadre d’une halle

**Aire de la section, « HEA 300 » (HEA 300, autour de y, l’axe fort)**

$$
\begin{aligned}
  A &= 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2} \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 14\,\mathrm{mm} + \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right) \cdot 8.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \\
  &= 112.53\,\mathrm{cm}^{2}
\end{aligned}
$$

**Moment d’inertie autour de y, « HEA 300 » (HEA 300, autour de y, l’axe fort)**

$$
\begin{aligned}
  I_y &= \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right) \\
  &= \frac{8.5\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right)^{3}}{12} + \frac{300\,\mathrm{mm} \cdot \left(14\,\mathrm{mm}\right)^{3}}{6} + \frac{300\,\mathrm{mm} \cdot 14\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 14\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(27\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \cdot \left(\frac{290\,\mathrm{mm}}{2} - 14\,\mathrm{mm} - 0.2234 \cdot 27\,\mathrm{mm}\right)^{2}\right) \\
  &= 18263.48\,\mathrm{cm}^{4}
\end{aligned}
$$

**Rigidité axiale, « HEA 300 » en S355**

$$
EA = E_a \cdot A = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 2363\,\mathrm{MN}
$$

**Rigidité à la flexion, « HEA 300 » en S355**

$$
EI = E_a \cdot I_y = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 18263.48\,\mathrm{cm}^{4} = 38353\,\mathrm{kNm}^{2}
$$

**Accélération de la pesanteur pour le poids propre (selon l’utilisateur)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Poids propre, « HEA 300 » en S355**

$$
g_k = \rho_a \cdot g \cdot A = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 0.88\,\mathrm{kN}/\mathrm{m}
$$

> **Hypothèse:** Rigidité : E\_cm du béton, E\_a de l’acier de construction ou le E d’un matériau propre ; pour une section issue d’une dalle ou d’une analyse de section, au choix son E\_eq sous N et M, une rigidité sécante (SIA 262:2025, 4.1.4.1.2). Calculé sur la section non fissurée, comme la norme le prévoit en général pour l’analyse (4.1.4.1.3), mais sans l’armature et sans déformation de cisaillement. Équilibre sur le système non déformé (théorie du 1er ordre) : cela vaut tant que les effets du 2e ordre restent faibles (4.1.3.2.2). Les éléments comprimés élancés sont à vérifier selon 4.3.7 ; une inclinaison selon 4.1.3.2.3, (17) peut être introduite comme une charge horizontale.

> **Hypothèse:** La flèche w se mesure depuis les appuis (SIA 262:2025, 4.4.3.1.1), pour un porte-à-faux sur le double de la longueur (SIA 260:2013, 1.2.2). Les nœuds dans la travée ne l’interrompent pas. Si un autre barre est attaché à un nœud, la lecture la plus sévère vaut : la travée jusqu’à lui ou celle qui passe au-dessus de lui (par défaut, non vérifié dans la norme). w vaut à court terme, avec le E introduit et la section non fissurée, pour le béton la borne inférieure (SIA 262:2025, 4.4.3.2.2) ; les fissures et le fluage ne sont pas pris en compte.

**Barres**

| Barre | Nœuds | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Section | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Articulation | Appui linéaire |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $6.000$ | $90.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L2 | K2 – K3 | $11.705$ | $20.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L3 | K3 – K4 | $5.657$ | $-45.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L4 | K4 – K5 | $6.000$ | $-90.0$ | HEA 300 | $2363$ | $38353$ | – | – |

**Appui**

| Appui | Nœuds | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fixe | fixe | fixe |
| A2 | K5 | fixe | fixe | fixe |

La charge linéique est la charge surfacique multipliée par la largeur d’influence. La neige et la charge utile agissent verticalement par m en plan, le vent perpendiculairement à la barre : la pression est positive, la succion négative.

**Charges dues à la neige, au vent et à l’utilisation**

| Charge | Origine | Charge surfacique [kN/m²] | Largeur d’influence [m] | Charge linéique [kN/m] |
| ---: | ---: | ---: | ---: | ---: |
| P5 | Halle avec toiture à deux versants – Vent 0°, de gauche : Paroi gauche, pression maximale | $0.63$ | $5.00$ | $3.16$ |
| P1 | Halle avec toiture à deux versants – Neige, uniforme : Toiture, côté gauche | $1.26$ | $5.00$ | $6.30$ |
| P2 | Charge utile H : Toiture | $0.40$ | $5.00$ | $2.00$ |
| P6 | Halle avec toiture à deux versants – Vent 0°, de gauche : Toiture, gauche, avant, pression maximale | $0.36$ | $5.00$ | $1.80$ |
| P3 | Halle avec toiture à deux versants – Neige, uniforme : Toiture, côté droit | $0.63$ | $5.00$ | $3.15$ |
| P4 | Charge utile H : Toiture | $0.40$ | $5.00$ | $2.00$ |
| P7 | Halle avec toiture à deux versants – Vent 0°, de gauche : Toiture, droite, avant, pression maximale | $-0.41$ | $5.00$ | $-2.03$ |
| P8 | Halle avec toiture à deux versants – Vent 0°, de gauche : Paroi droite, pression maximale | $-0.23$ | $5.00$ | $-1.13$ |

Les charges utiles sont des valeurs caractéristiques selon SIA 261:2020, tableau 8.

#### Combinaisons à partir des actions

Les charges permanentes agissent toutes avec 1.35 ou toutes avec 0.8 (SIA 260:2013, tableau 1). Parmi les variables, une seule est prépondérante à la fois, les autres l’accompagnent avec ψ₀ ; celle qui soulage est omise. Dans le nom, la prépondérante vient en premier. Pour la neige, le vent et la température, un seul cas de charge agit à la fois.

**Sécurité structurale** *(SIA 260:2013, 4.4.3.4, éq. (16))*

$$
E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Aptitude au service, rare** *(SIA 260:2013, 4.4.4.4, éq. (20))*

$$
E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Aptitude au service, fréquent** *(SIA 260:2013, 4.4.4.4, éq. (21))*

$$
E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Aptitude au service, quasi permanent** *(SIA 260:2013, 4.4.4.4, éq. (22))*

$$
E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Facteurs par cas de charge (SIA 260:2013, tableau 2)**

| Cas de charge | Action | $\gamma$ | $\psi_0$ | $\psi_1$ | $\psi_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Poids propre | permanente | $1.35\ /\ 0.80$ | – | – | – |
| Neige | Neige, h₀ = 600 m de « Halle avec toiture à deux versants » | $1.50$ | $0.90$ | $0.58$ | $0.00$ |
| Vent | Vent | $1.50$ | $0.60$ | $0.50$ | $0.00$ |
| Charge utile | Charge utile, Toiture | $1.50$ | $0.00$ | $0.00$ | $0.00$ |

**Combinaisons : Sécurité structurale**

| Combinaison | Poids propre | Neige | Vent | Charge utile |
| ---: | ---: | ---: | ---: | ---: |
| ELU : charges permanentes seules | $1.35$ | – | – | – |
| ELU : Neige | $1.35$ | $1.50$ | – | – |
| ELU : Vent | $1.35$ | – | $1.50$ | – |
| ELU : Charge utile | $1.35$ | – | – | $1.50$ |
| ELU : Neige + Vent | $1.35$ | $1.50$ | $0.60$ | – |
| ELU : Vent + Neige | $1.35$ | $0.90$ | $1.50$ | – |
| ELU : Charge utile + Neige | $1.35$ | $0.90$ | – | $1.50$ |
| ELU : Charge utile + Vent | $1.35$ | – | $0.60$ | $1.50$ |
| ELU : Charge utile + Neige + Vent | $1.35$ | $0.90$ | $0.60$ | $1.50$ |
| ELU favorable : charges permanentes seules | $0.80$ | – | – | – |
| ELU favorable : Neige | $0.80$ | $1.50$ | – | – |
| ELU favorable : Vent | $0.80$ | – | $1.50$ | – |
| ELU favorable : Charge utile | $0.80$ | – | – | $1.50$ |
| ELU favorable : Neige + Vent | $0.80$ | $1.50$ | $0.60$ | – |
| ELU favorable : Vent + Neige | $0.80$ | $0.90$ | $1.50$ | – |
| ELU favorable : Charge utile + Neige | $0.80$ | $0.90$ | – | $1.50$ |
| ELU favorable : Charge utile + Vent | $0.80$ | – | $0.60$ | $1.50$ |
| ELU favorable : Charge utile + Neige + Vent | $0.80$ | $0.90$ | $0.60$ | $1.50$ |

**Combinaisons : Aptitude au service, rare**

| Combinaison | Poids propre | Neige | Vent | Charge utile |
| ---: | ---: | ---: | ---: | ---: |
| ELS rare : charges permanentes seules | $1.00$ | – | – | – |
| ELS rare : Neige | $1.00$ | $1.00$ | – | – |
| ELS rare : Vent | $1.00$ | – | $1.00$ | – |
| ELS rare : Charge utile | $1.00$ | – | – | $1.00$ |
| ELS rare : Neige + Vent | $1.00$ | $1.00$ | $0.60$ | – |
| ELS rare : Vent + Neige | $1.00$ | $0.90$ | $1.00$ | – |
| ELS rare : Charge utile + Neige | $1.00$ | $0.90$ | – | $1.00$ |
| ELS rare : Charge utile + Vent | $1.00$ | – | $0.60$ | $1.00$ |
| ELS rare : Charge utile + Neige + Vent | $1.00$ | $0.90$ | $0.60$ | $1.00$ |

**Combinaisons : Aptitude au service, fréquent**

| Combinaison | Poids propre | Neige | Vent | Charge utile |
| ---: | ---: | ---: | ---: | ---: |
| ELS fréquent : charges permanentes seules | $1.00$ | – | – | – |
| ELS fréquent : Neige | $1.00$ | $0.58$ | – | – |
| ELS fréquent : Vent | $1.00$ | – | $0.50$ | – |

**Combinaisons : Aptitude au service, quasi permanent**

| Combinaison | Poids propre | Neige | Vent | Charge utile |
| ---: | ---: | ---: | ---: | ---: |
| ELS quasi permanent : charges permanentes seules | $1.00$ | – | – | – |

**Matrice de rigidité d’une barre, dans ses axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Des axes du système à ceux de la barre**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Forces nodales équivalentes en travail des charges sur une barre**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Matrice de rigidité globale et système d’équations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Matrice de rigidité L1, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Matrice de rigidité L2, L = 11.705 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 201892 & 0 & 0 & -201892 & 0 & 0 \\ 0 & 287.0 & 1680 & 0 & -287.0 & 1680 \\ 0 & 1680 & 13107 & 0 & -1680 & 6553 \\ -201892 & 0 & 0 & 201892 & 0 & 0 \\ 0 & -287.0 & -1680 & 0 & 287.0 & -1680 \\ 0 & 1680 & 6553 & 0 & -1680 & 13107 \end{bmatrix}
$$

**Matrice de rigidité L3, L = 5.657 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 417738 & 0 & 0 & -417738 & 0 & 0 \\ 0 & 2542 & 7191 & 0 & -2542 & 7191 \\ 0 & 7191 & 27120 & 0 & -7191 & 13560 \\ -417738 & 0 & 0 & 417738 & 0 & 0 \\ 0 & -2542 & -7191 & 0 & 2542 & -7191 \\ 0 & 7191 & 13560 & 0 & -7191 & 27120 \end{bmatrix}
$$

**Matrice de rigidité L4, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L4}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Efforts intérieurs à partir des forces aux extrémités de la barre**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Déformée et déplacement longitudinal**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

9 inconnues : 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. u\_x(K4), 8. u\_z(K4), 9. φ(K4).

**Matrice de rigidité globale (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 180477 & 64749 & 5818 & -178347 & -64749 & -574.0 & 0 & 0 & 0 \\ 64749 & 417679 & 1579 & -64749 & -23832 & 1579 & 0 & 0 & 0 \\ 5818 & 1579 & 38676 & 574.0 & -1579 & 6553 & 0 & 0 & 0 \\ -178347 & -64749 & 574.0 & 388487 & -142849 & 5659 & -210140 & 207598 & 5085 \\ -64749 & -23832 & -1579 & -142849 & 233972 & 3506 & 207598 & -210140 & 5085 \\ -574.0 & 1579 & 6553 & 5659 & 3506 & 40227 & -5085 & -5085 & 13560 \\ 0 & 0 & 0 & -210140 & 207598 & -5085 & 212271 & -207598 & 1307 \\ 0 & 0 & 0 & 207598 & -210140 & -5085 & -207598 & 603987 & -5085 \\ 0 & 0 & 0 & 5085 & 5085 & 13560 & 1307 & -5085 & 52689 \end{bmatrix}
$$

#### Enveloppe ELU

La plus petite et la plus grande valeur parmi 18 combinaisons, chacune avec celle dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même temps.

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | de | plus grand | $x\ [\mathrm{m}]$ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-91.5\ \mathrm{kN}$ | $0.00$ | ELU : Neige + Vent | $-5.9\ \mathrm{kN}$ | $6.00$ | ELU favorable : charges permanentes seules |
| L1 | $V$ | $-32.7\ \mathrm{kN}$ | $0.00$ | ELU : Neige | $31.7\ \mathrm{kN}$ | $0.00$ | ELU favorable : Vent |
| L1 | $M$ | $-124.4\ \mathrm{kNm}$ | $6.00$ | ELU : Neige | $71.8\ \mathrm{kNm}$ | $0.00$ | ELU : Neige |
| L2 | $N$ | $-58.1\ \mathrm{kN}$ | $0.00$ | ELU : Neige | $0.2\ \mathrm{kN}$ | $11.70$ | ELU favorable : Vent |
| L2 | $V$ | $-54.6\ \mathrm{kN}$ | $11.70$ | ELU : Neige + Vent | $68.9\ \mathrm{kN}$ | $0.00$ | ELU : Neige + Vent |
| L2 | $M$ | $-124.4\ \mathrm{kNm}$ | $0.00$ | ELU : Neige | $107.2\ \mathrm{kNm}$ | $6.53$ | ELU : Neige + Vent |
| L3 | $N$ | $-74.8\ \mathrm{kN}$ | $5.66$ | ELU : Neige + Vent | $-3.6\ \mathrm{kN}$ | $0.00$ | ELU favorable : charges permanentes seules |
| L3 | $V$ | $-23.4\ \mathrm{kN}$ | $5.66$ | ELU : Charge utile + Neige | $4.5\ \mathrm{kN}$ | $5.66$ | ELU favorable : Vent |
| L3 | $M$ | $-108.9\ \mathrm{kNm}$ | $5.66$ | ELU : Neige + Vent | $-0.9\ \mathrm{kNm}$ | $0.35$ | ELU favorable : charges permanentes seules |
| L4 | $N$ | $-74.4\ \mathrm{kN}$ | $6.00$ | ELU : Charge utile + Neige + Vent | $-6.4\ \mathrm{kN}$ | $0.00$ | ELU favorable : charges permanentes seules |
| L4 | $V$ | $2.6\ \mathrm{kN}$ | $0.00$ | ELU favorable : charges permanentes seules | $48.7\ \mathrm{kN}$ | $6.00$ | ELU : Vent + Neige |
| L4 | $M$ | $-108.9\ \mathrm{kNm}$ | $0.00$ | ELU : Neige + Vent | $161.8\ \mathrm{kNm}$ | $6.00$ | ELU : Vent + Neige |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | Grandeur | minimum | de | plus grand | de |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-31.7\ \mathrm{kN}$ | ELU favorable : Vent | $32.7\ \mathrm{kN}$ | ELU : Neige |
| A1 (K1) | $R_z$ | $10.1\ \mathrm{kN}$ | ELU favorable : charges permanentes seules | $91.5\ \mathrm{kN}$ | ELU : Neige + Vent |
| A1 (K1) | $M$ | $-71.8\ \mathrm{kNm}$ | ELU : Neige | $98.1\ \mathrm{kNm}$ | ELU favorable : Vent |
| A2 (K5) | $R_x$ | $-48.7\ \mathrm{kN}$ | ELU : Vent + Neige | $-2.6\ \mathrm{kN}$ | ELU favorable : charges permanentes seules |
| A2 (K5) | $R_z$ | $10.6\ \mathrm{kN}$ | ELU favorable : charges permanentes seules | $74.4\ \mathrm{kN}$ | ELU : Charge utile + Neige + Vent |
| A2 (K5) | $M$ | $7.9\ \mathrm{kNm}$ | ELU favorable : charges permanentes seules | $161.8\ \mathrm{kNm}$ | ELU : Vent + Neige |

#### Enveloppe ELS rare

La plus petite et la plus grande valeur parmi 9 combinaisons, chacune avec celle dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même temps.

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | de | plus grand | $x\ [\mathrm{m}]$ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-74.3\ \mathrm{kN}$ | $0.00$ | ELS rare : Charge utile + Neige + Vent | $-7.3\ \mathrm{kN}$ | $6.00$ | ELS rare : charges permanentes seules |
| L1 | $V$ | $-26.9\ \mathrm{kN}$ | $0.00$ | ELS rare : Charge utile + Neige | $19.6\ \mathrm{kN}$ | $0.00$ | ELS rare : Vent |
| L1 | $M$ | $-101.3\ \mathrm{kNm}$ | $6.00$ | ELS rare : Charge utile + Neige | $59.8\ \mathrm{kNm}$ | $0.00$ | ELS rare : Charge utile + Neige |
| L1 | $w$ | $-4.00\ \mathrm{mm}$ | $3.32$ | ELS rare : Vent + Neige | $0.08\ \mathrm{mm}$ | $0.33$ | ELS rare : Charge utile + Neige |
| L2 | $N$ | $-47.4\ \mathrm{kN}$ | $0.00$ | ELS rare : Charge utile + Neige | $-0.8\ \mathrm{kN}$ | $11.70$ | ELS rare : Vent |
| L2 | $V$ | $-45.2\ \mathrm{kN}$ | $11.70$ | ELS rare : Charge utile + Neige + Vent | $56.5\ \mathrm{kN}$ | $0.00$ | ELS rare : Charge utile + Neige + Vent |
| L2 | $M$ | $-101.3\ \mathrm{kNm}$ | $0.00$ | ELS rare : Charge utile + Neige | $88.9\ \mathrm{kNm}$ | $6.50$ | ELS rare : Charge utile + Neige + Vent |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS rare : charges permanentes seules | $27.95\ \mathrm{mm}$ | $6.22$ | ELS rare : Charge utile + Neige + Vent |
| L3 | $N$ | $-64.2\ \mathrm{kN}$ | $5.66$ | ELS rare : Charge utile + Neige + Vent | $-4.4\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules |
| L3 | $V$ | $-19.4\ \mathrm{kN}$ | $5.66$ | ELS rare : Charge utile + Neige | $1.4\ \mathrm{kN}$ | $5.66$ | ELS rare : Vent |
| L3 | $M$ | $-92.9\ \mathrm{kNm}$ | $5.66$ | ELS rare : Charge utile + Neige + Vent | $-1.1\ \mathrm{kNm}$ | $0.35$ | ELS rare : charges permanentes seules |
| L3 | $w$ | $-6.13\ \mathrm{mm}$ | $3.03$ | ELS rare : Vent + Neige | $0.00\ \mathrm{mm}$ | $0.00$ | ELS rare : charges permanentes seules |
| L4 | $N$ | $-62.4\ \mathrm{kN}$ | $6.00$ | ELS rare : Charge utile + Neige + Vent | $-8.0\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules | $38.4\ \mathrm{kN}$ | $6.00$ | ELS rare : Vent + Neige |
| L4 | $M$ | $-92.9\ \mathrm{kNm}$ | $0.00$ | ELS rare : Charge utile + Neige + Vent | $126.7\ \mathrm{kNm}$ | $6.00$ | ELS rare : Vent + Neige |
| L4 | $w$ | $-0.98\ \mathrm{mm}$ | $1.15$ | ELS rare : Charge utile + Neige | $3.11\ \mathrm{mm}$ | $4.32$ | ELS rare : Vent + Neige |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.22$ | $27.95$ | $419$ | ELS rare : Charge utile + Neige + Vent |
| L3 | $5.66$ | L3 | $3.03$ | $-6.13$ | $923$ | ELS rare : Vent + Neige |
| L1 | $6.00$ | L1 | $3.32$ | $-4.00$ | $1499$ | ELS rare : Vent + Neige |
| L4 | $6.00$ | L4 | $4.32$ | $3.11$ | $1928$ | ELS rare : Vent + Neige |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | Grandeur | minimum | de | plus grand | de |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-19.6\ \mathrm{kN}$ | ELS rare : Vent | $26.9\ \mathrm{kN}$ | ELS rare : Charge utile + Neige |
| A1 (K1) | $R_z$ | $12.6\ \mathrm{kN}$ | ELS rare : charges permanentes seules | $74.3\ \mathrm{kN}$ | ELS rare : Charge utile + Neige + Vent |
| A1 (K1) | $M$ | $-59.8\ \mathrm{kNm}$ | ELS rare : Charge utile + Neige | $61.7\ \mathrm{kNm}$ | ELS rare : Vent |
| A2 (K5) | $R_x$ | $-38.4\ \mathrm{kN}$ | ELS rare : Vent + Neige | $-3.3\ \mathrm{kN}$ | ELS rare : charges permanentes seules |
| A2 (K5) | $R_z$ | $13.3\ \mathrm{kN}$ | ELS rare : charges permanentes seules | $62.4\ \mathrm{kN}$ | ELS rare : Charge utile + Neige + Vent |
| A2 (K5) | $M$ | $9.9\ \mathrm{kNm}$ | ELS rare : charges permanentes seules | $126.7\ \mathrm{kNm}$ | ELS rare : Vent + Neige |

#### Enveloppe ELS fréquente

La plus petite et la plus grande valeur parmi 3 combinaisons, chacune avec celle dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même temps.

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | de | plus grand | $x\ [\mathrm{m}]$ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-40.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Neige | $-7.3\ \mathrm{kN}$ | $6.00$ | ELS fréquent : charges permanentes seules |
| L1 | $V$ | $-14.3\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Neige | $8.1\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Vent |
| L1 | $M$ | $-54.0\ \mathrm{kNm}$ | $6.00$ | ELS fréquent : Neige | $31.7\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : Neige |
| L1 | $w$ | $-1.67\ \mathrm{mm}$ | $4.12$ | ELS fréquent : Neige | $0.04\ \mathrm{mm}$ | $0.32$ | ELS fréquent : Neige |
| L2 | $N$ | $-25.3\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Neige | $-1.4\ \mathrm{kN}$ | $11.70$ | ELS fréquent : Vent |
| L2 | $V$ | $-20.0\ \mathrm{kN}$ | $11.70$ | ELS fréquent : Neige | $27.7\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Neige |
| L2 | $M$ | $-54.0\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : Neige | $40.1\ \mathrm{kNm}$ | $6.79$ | ELS fréquent : Neige |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS fréquent : charges permanentes seules | $12.05\ \mathrm{mm}$ | $6.41$ | ELS fréquent : Neige |
| L3 | $N$ | $-30.2\ \mathrm{kN}$ | $5.66$ | ELS fréquent : Neige | $-4.4\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L3 | $V$ | $-10.0\ \mathrm{kN}$ | $5.66$ | ELS fréquent : Neige | $0.2\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L3 | $M$ | $-41.1\ \mathrm{kNm}$ | $5.66$ | ELS fréquent : Neige | $-1.1\ \mathrm{kNm}$ | $0.35$ | ELS fréquent : charges permanentes seules |
| L3 | $w$ | $-2.12\ \mathrm{mm}$ | $3.21$ | ELS fréquent : Neige | $0.00\ \mathrm{mm}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L4 | $N$ | $-33.8\ \mathrm{kN}$ | $6.00$ | ELS fréquent : Neige | $-8.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules | $14.3\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Neige |
| L4 | $M$ | $-41.1\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : Neige | $44.6\ \mathrm{kNm}$ | $6.00$ | ELS fréquent : Neige |
| L4 | $w$ | $-0.51\ \mathrm{mm}$ | $1.14$ | ELS fréquent : Neige | $1.15\ \mathrm{mm}$ | $4.20$ | ELS fréquent : Vent |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.41$ | $12.05$ | $972$ | ELS fréquent : Neige |
| L3 | $5.66$ | L3 | $3.21$ | $-2.12$ | $2670$ | ELS fréquent : Neige |
| L1 | $6.00$ | L1 | $4.12$ | $-1.67$ | $3598$ | ELS fréquent : Neige |
| L4 | $6.00$ | L4 | $4.20$ | $1.15$ | $5235$ | ELS fréquent : Vent |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | Grandeur | minimum | de | plus grand | de |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-8.1\ \mathrm{kN}$ | ELS fréquent : Vent | $14.3\ \mathrm{kN}$ | ELS fréquent : Neige |
| A1 (K1) | $R_z$ | $12.6\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules | $40.0\ \mathrm{kN}$ | ELS fréquent : Neige |
| A1 (K1) | $M$ | $-31.7\ \mathrm{kNm}$ | ELS fréquent : Neige | $26.9\ \mathrm{kNm}$ | ELS fréquent : Vent |
| A2 (K5) | $R_x$ | $-14.3\ \mathrm{kN}$ | ELS fréquent : Neige | $-3.3\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules |
| A2 (K5) | $R_z$ | $13.3\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules | $33.8\ \mathrm{kN}$ | ELS fréquent : Neige |
| A2 (K5) | $M$ | $9.9\ \mathrm{kNm}$ | ELS fréquent : charges permanentes seules | $44.6\ \mathrm{kNm}$ | ELS fréquent : Neige |

Sont détaillés les cas de charge, les combinaisons à la main et celles qui déterminent quelque chose dans tout le système : la plus petite ou la plus grande valeur d’effort intérieur ou la flèche la plus sévère. 24 autres ne figurent que dans les tableaux ci-dessus.

#### Cas de charge « Poids propre »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-12.6\ \mathrm{kN}$ | $0.00$ | $-7.3\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-3.3\ \mathrm{kN}$ | $0.00$ | $-3.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-11.9\ \mathrm{kNm}$ | $6.00$ | $7.9\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.33\ \mathrm{mm}$ | $4.22$ | $0.03\ \mathrm{mm}$ | $0.55$ |
| L2 | $N$ | $-5.6\ \mathrm{kN}$ | $0.00$ | $-2.1\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-3.9\ \mathrm{kN}$ | $11.70$ | $5.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-11.9\ \mathrm{kNm}$ | $0.00$ | $8.2\ \mathrm{kNm}$ | $6.96$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.41\ \mathrm{mm}$ | $6.52$ |
| L3 | $N$ | $-8.0\ \mathrm{kN}$ | $5.66$ | $-4.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-3.3\ \mathrm{kN}$ | $5.66$ | $0.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-9.9\ \mathrm{kNm}$ | $5.66$ | $-1.1\ \mathrm{kNm}$ | $0.35$ |
| L3 | $w$ | $-0.38\ \mathrm{mm}$ | $3.41$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-13.3\ \mathrm{kN}$ | $6.00$ | $-8.0\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | $3.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-9.9\ \mathrm{kNm}$ | $0.00$ | $9.9\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.15\ \mathrm{mm}$ | $1.27$ | $0.15\ \mathrm{mm}$ | $4.74$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

#### Cas de charge « Neige »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -34.66 \\ -63.55 \\ 0 \\ -40.96 \\ 59.34 \\ 0 \\ -6.302 \\ 4.201 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001470 \\ -1.189 \cdot 10^{-4} \\ -0.002455 \\ 0.001594 \\ -0.008863 \\ 0.003852 \\ 0.01025 \\ -8.911 \cdot 10^{-5} \\ -4.730 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.47$ | $-0.12$ | $-2.455$ |
| K3 | $1.59$ | $-8.86$ | $3.852$ |
| K4 | $10.25$ | $-0.09$ | $-0.473$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-46.8$ | $-18.8$ | $40.8$ | $-46.8$ | $-18.8$ | $-72.2$ |
| L2 | $-33.7$ | $37.6$ | $-72.2$ | $-10.0$ | $-27.6$ | $-13.6$ |
| L3 | $-29.2$ | $-2.6$ | $-13.6$ | $-38.1$ | $-11.5$ | $-53.5$ |
| L4 | $-35.1$ | $18.8$ | $-53.5$ | $-35.1$ | $18.8$ | $59.5$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $18.8$ | $46.8$ | $-40.8$ |
| A2 (K5) | $-18.8$ | $35.1$ | $59.5$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-46.8\ \mathrm{kN}$ | $0.00$ | $-46.8\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $-18.8\ \mathrm{kN}$ | $0.00$ | $-18.8\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-72.2\ \mathrm{kNm}$ | $6.00$ | $40.8\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-2.29\ \mathrm{mm}$ | $4.09$ | $0.03\ \mathrm{mm}$ | $0.24$ |
| L2 | $N$ | $-33.7\ \mathrm{kN}$ | $0.00$ | $-10.0\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-27.6\ \mathrm{kN}$ | $11.70$ | $37.6\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-72.2\ \mathrm{kNm}$ | $0.00$ | $54.7\ \mathrm{kNm}$ | $6.75$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $16.52\ \mathrm{mm}$ | $6.39$ |
| L3 | $N$ | $-38.1\ \mathrm{kN}$ | $5.66$ | $-29.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-11.5\ \mathrm{kN}$ | $5.66$ | $-2.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-53.5\ \mathrm{kNm}$ | $5.66$ | $-13.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-2.99\ \mathrm{mm}$ | $3.16$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-35.1\ \mathrm{kN}$ | $0.00$ | $-35.1\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $18.8\ \mathrm{kN}$ | $0.00$ | $18.8\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-53.5\ \mathrm{kNm}$ | $0.00$ | $59.5\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.63\ \mathrm{mm}$ | $1.10$ | $1.10\ \mathrm{mm}$ | $4.58$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.39$ | $16.52$ | $708$ |
| L3 | $5.66$ | L3 | $3.16$ | $-2.99$ | $1892$ |
| L1 | $6.00$ | L1 | $4.09$ | $-2.29$ | $2615$ |
| L4 | $6.00$ | L4 | $4.58$ | $1.10$ | $5469$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-81.927$ | $81.927$ | $0.000$ | kN |
| $\sum M_0$ | $-545.127$ | $545.127$ | $0.000$ | kNm |

#### Cas de charge « Vent »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 13.09 \\ -9.927 \\ -11.13 \\ 7.671 \\ -5.866 \\ 26.02 \\ 7.445 \\ 4.061 \\ -2.030 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.01565 \\ -1.783 \cdot 10^{-5} \\ -0.003122 \\ 0.01528 \\ 0.001027 \\ 0.001748 \\ 0.01420 \\ -1.196 \cdot 10^{-5} \\ -0.002415 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $15.65$ | $-0.02$ | $-3.122$ |
| K3 | $15.28$ | $1.03$ | $1.748$ |
| K4 | $14.20$ | $-0.01$ | $-2.415$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-7.0$ | $22.9$ | $-69.6$ | $-7.0$ | $3.9$ | $10.7$ |
| L2 | $1.3$ | $7.9$ | $10.7$ | $1.3$ | $-13.2$ | $-20.0$ |
| L3 | $-11.4$ | $-6.7$ | $-20.0$ | $-11.4$ | $4.8$ | $-25.6$ |
| L4 | $-4.7$ | $11.4$ | $-25.6$ | $-4.7$ | $18.2$ | $63.3$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-22.9$ | $7.0$ | $69.6$ |
| A2 (K5) | $-18.2$ | $4.7$ | $63.3$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-7.0\ \mathrm{kN}$ | $0.00$ | $-7.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $3.9\ \mathrm{kN}$ | $6.00$ | $22.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-69.6\ \mathrm{kNm}$ | $0.00$ | $10.7\ \mathrm{kNm}$ | $6.00$ |
| L1 | $w$ | $-2.33\ \mathrm{mm}$ | $2.08$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $1.3\ \mathrm{kN}$ | $0.00$ | $1.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-13.2\ \mathrm{kN}$ | $11.70$ | $7.9\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-20.0\ \mathrm{kNm}$ | $11.70$ | $28.2\ \mathrm{kNm}$ | $4.40$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $9.54\ \mathrm{mm}$ | $5.30$ |
| L3 | $N$ | $-11.4\ \mathrm{kN}$ | $0.00$ | $-11.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-6.7\ \mathrm{kN}$ | $0.00$ | $4.8\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-31.2\ \mathrm{kNm}$ | $3.32$ | $-20.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.09\ \mathrm{mm}$ | $2.87$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-4.7\ \mathrm{kN}$ | $0.00$ | $-4.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $11.4\ \mathrm{kN}$ | $0.00$ | $18.2\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-25.6\ \mathrm{kNm}$ | $0.00$ | $63.3\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.05\ \mathrm{mm}$ | $4.03$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.30$ | $9.54$ | $1227$ |
| L3 | $5.66$ | L3 | $2.87$ | $-3.09$ | $1833$ |
| L1 | $6.00$ | L1 | $2.08$ | $-2.33$ | $2575$ |
| L4 | $6.00$ | L4 | $4.03$ | $2.05$ | $2931$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $41.061$ | $-41.061$ | $0.000$ | kN |
| $\sum F_z$ | $-11.732$ | $11.732$ | $0.000$ | kN |
| $\sum M_0$ | $-203.500$ | $203.500$ | $0.000$ | kNm |

#### Cas de charge « Charge utile »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -11.00 \\ -20.17 \\ 0 \\ -15.00 \\ 17.50 \\ 0 \\ -4.000 \\ 2.667 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -9.512 \cdot 10^{-4} \\ -3.892 \cdot 10^{-5} \\ -7.167 \cdot 10^{-4} \\ 1.550 \cdot 10^{-4} \\ -0.003192 \\ 0.001223 \\ 0.003269 \\ -3.725 \cdot 10^{-5} \\ -5.583 \cdot 10^{-5} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.95$ | $-0.04$ | $-0.717$ |
| K3 | $0.15$ | $-3.19$ | $1.223$ |
| K4 | $3.27$ | $-0.04$ | $-0.056$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-15.3$ | $-6.6$ | $15.2$ | $-15.3$ | $-6.6$ | $-24.4$ |
| L2 | $-11.4$ | $12.1$ | $-24.4$ | $-3.9$ | $-8.5$ | $-3.2$ |
| L3 | $-9.4$ | $0.0$ | $-3.2$ | $-15.0$ | $-5.7$ | $-19.5$ |
| L4 | $-14.7$ | $6.6$ | $-19.5$ | $-14.7$ | $6.6$ | $20.2$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $6.6$ | $15.3$ | $-15.2$ |
| A2 (K5) | $-6.6$ | $14.7$ | $20.2$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-15.3\ \mathrm{kN}$ | $0.00$ | $-15.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $-6.6\ \mathrm{kN}$ | $0.00$ | $-6.6\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-24.4\ \mathrm{kNm}$ | $6.00$ | $15.2\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.71\ \mathrm{mm}$ | $4.17$ | $0.03\ \mathrm{mm}$ | $0.44$ |
| L2 | $N$ | $-11.4\ \mathrm{kN}$ | $0.00$ | $-3.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-8.5\ \mathrm{kN}$ | $11.70$ | $12.1\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-24.4\ \mathrm{kNm}$ | $0.00$ | $17.4\ \mathrm{kNm}$ | $6.88$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $5.17\ \mathrm{mm}$ | $6.46$ |
| L3 | $N$ | $-15.0\ \mathrm{kN}$ | $5.66$ | $-9.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-5.7\ \mathrm{kN}$ | $5.66$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-19.5\ \mathrm{kNm}$ | $5.66$ | $-3.2\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-0.86\ \mathrm{mm}$ | $3.30$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-14.7\ \mathrm{kN}$ | $0.00$ | $-14.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $6.6\ \mathrm{kN}$ | $0.00$ | $6.6\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-19.5\ \mathrm{kNm}$ | $0.00$ | $20.2\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.27\ \mathrm{mm}$ | $1.21$ | $0.33\ \mathrm{mm}$ | $4.68$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.46$ | $5.17$ | $2263$ |
| L3 | $5.66$ | L3 | $3.30$ | $-0.86$ | $6581$ |
| L1 | $6.00$ | L1 | $4.17$ | $-0.71$ | $8426$ |
| L4 | $6.00$ | L4 | $4.68$ | $0.33$ | $18363$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-30.000$ | $30.000$ | $0.000$ | kN |
| $\sum M_0$ | $-225.000$ | $225.000$ | $0.000$ | kNm |

#### Combinaison « ELU : Neige »

1\.35 · Eigengewicht + 1.5 · Schnee

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -62.55 \\ -108.1 \\ 0 \\ -71.80 \\ 99.56 \\ 0 \\ -16.40 \\ 8.551 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.003011 \\ -2.126 \cdot 10^{-4} \\ -0.004111 \\ 0.002343 \\ -0.01549 \\ 0.006554 \\ 0.01746 \\ -1.701 \cdot 10^{-4} \\ -7.056 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-3.01$ | $-0.21$ | $-4.111$ |
| K3 | $2.34$ | $-15.49$ | $6.554$ |
| K4 | $17.46$ | $-0.17$ | $-0.706$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-87.3$ | $-32.7$ | $71.8$ | $-80.2$ | $-32.7$ | $-124.4$ |
| L2 | $-58.1$ | $64.2$ | $-124.4$ | $-17.8$ | $-46.7$ | $-22.0$ |
| L3 | $-49.8$ | $-3.6$ | $-22.0$ | $-68.0$ | $-21.7$ | $-93.6$ |
| L4 | $-63.4$ | $32.7$ | $-93.6$ | $-70.6$ | $32.7$ | $102.6$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $32.7$ | $87.3$ | $-71.8$ |
| A2 (K5) | $-32.7$ | $70.6$ | $102.6$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-87.3\ \mathrm{kN}$ | $0.00$ | $-80.2\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-32.7\ \mathrm{kN}$ | $0.00$ | $-32.7\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-124.4\ \mathrm{kNm}$ | $6.00$ | $71.8\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.89\ \mathrm{mm}$ | $4.11$ | $0.07\ \mathrm{mm}$ | $0.29$ |
| L2 | $N$ | $-58.1\ \mathrm{kN}$ | $0.00$ | $-17.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-46.7\ \mathrm{kN}$ | $11.70$ | $64.2\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-124.4\ \mathrm{kNm}$ | $0.00$ | $93.0\ \mathrm{kNm}$ | $6.78$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $28.03\ \mathrm{mm}$ | $6.40$ |
| L3 | $N$ | $-68.0\ \mathrm{kN}$ | $5.66$ | $-49.8\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-21.7\ \mathrm{kN}$ | $5.66$ | $-3.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-93.6\ \mathrm{kNm}$ | $5.66$ | $-22.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-4.99\ \mathrm{mm}$ | $3.19$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-70.6\ \mathrm{kN}$ | $6.00$ | $-63.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $32.7\ \mathrm{kN}$ | $0.00$ | $32.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-93.6\ \mathrm{kNm}$ | $0.00$ | $102.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-1.14\ \mathrm{mm}$ | $1.12$ | $1.84\ \mathrm{mm}$ | $4.60$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.40$ | $28.03$ | $418$ |
| L3 | $5.66$ | L3 | $3.19$ | $-4.99$ | $1134$ |
| L1 | $6.00$ | L1 | $4.11$ | $-3.89$ | $1544$ |
| L4 | $6.00$ | L4 | $4.60$ | $1.84$ | $3256$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-157.904$ | $157.904$ | $0.000$ | kN |
| $\sum M_0$ | $-1089.481$ | $1089.481$ | $0.000$ | kNm |

#### Combinaison « ELU : Neige + Vent »

1\.35 · Eigengewicht + 1.5 · Schnee + 0.6 · Wind

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -68.50 \\ -114.8 \\ 4.602 \\ -75.32 \\ 115.2 \\ 4.467 \\ -13.97 \\ 7.332 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006379 \\ -2.233 \cdot 10^{-4} \\ -0.005985 \\ 0.01151 \\ -0.01487 \\ 0.007603 \\ 0.02598 \\ -1.773 \cdot 10^{-4} \\ -0.002155 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.38$ | $-0.22$ | $-5.985$ |
| K3 | $11.51$ | $-14.87$ | $7.603$ |
| K4 | $25.98$ | $-0.18$ | $-2.155$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-91.5$ | $-19.0$ | $30.0$ | $-84.4$ | $-30.3$ | $-117.9$ |
| L2 | $-57.4$ | $68.9$ | $-117.9$ | $-17.1$ | $-54.6$ | $-34.0$ |
| L3 | $-56.7$ | $-7.6$ | $-34.0$ | $-74.8$ | $-18.9$ | $-108.9$ |
| L4 | $-66.2$ | $39.6$ | $-108.9$ | $-73.4$ | $43.6$ | $140.6$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $19.0$ | $91.5$ | $-30.0$ |
| A2 (K5) | $-43.6$ | $73.4$ | $140.6$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-91.5\ \mathrm{kN}$ | $0.00$ | $-84.4\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-30.3\ \mathrm{kN}$ | $6.00$ | $-19.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-117.9\ \mathrm{kNm}$ | $6.00$ | $30.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-4.74\ \mathrm{mm}$ | $3.81$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-57.4\ \mathrm{kN}$ | $0.00$ | $-17.1\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-54.6\ \mathrm{kN}$ | $11.70$ | $68.9\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-117.9\ \mathrm{kNm}$ | $0.00$ | $107.2\ \mathrm{kNm}$ | $6.53$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $33.54\ \mathrm{mm}$ | $6.24$ |
| L3 | $N$ | $-74.8\ \mathrm{kN}$ | $5.66$ | $-56.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-18.9\ \mathrm{kN}$ | $5.66$ | $-7.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-108.9\ \mathrm{kNm}$ | $5.66$ | $-34.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-6.82\ \mathrm{mm}$ | $3.10$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-73.4\ \mathrm{kN}$ | $6.00$ | $-66.2\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $39.6\ \mathrm{kN}$ | $0.00$ | $43.6\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-108.9\ \mathrm{kNm}$ | $0.00$ | $140.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.93\ \mathrm{mm}$ | $0.92$ | $3.01\ \mathrm{mm}$ | $4.45$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.24$ | $33.54$ | $349$ |
| L3 | $5.66$ | L3 | $3.10$ | $-6.82$ | $829$ |
| L1 | $6.00$ | L1 | $3.81$ | $-4.74$ | $1265$ |
| L4 | $6.00$ | L4 | $4.45$ | $3.01$ | $1993$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-164.943$ | $164.943$ | $0.000$ | kN |
| $\sum M_0$ | $-1211.581$ | $1211.581$ | $0.000$ | kNm |

#### Combinaison « ELU : Vent + Neige »

1\.35 · Eigengewicht + 1.5 · Wind + 0.9 · Schnee

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -56.64 \\ -86.68 \\ 11.51 \\ -56.02 \\ 103.0 \\ 11.17 \\ -6.531 \\ 2.984 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02135 \\ -1.680 \cdot 10^{-4} \\ -0.007322 \\ 0.02430 \\ -0.008629 \\ 0.006866 \\ 0.03261 \\ -1.346 \cdot 10^{-4} \\ -0.004045 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $21.35$ | $-0.17$ | $-7.322$ |
| K3 | $24.30$ | $-8.63$ | $6.866$ |
| K4 | $32.61$ | $-0.13$ | $-4.045$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-69.8$ | $12.9$ | $-57.1$ | $-62.6$ | $-15.5$ | $-65.0$ |
| L2 | $-36.0$ | $53.5$ | $-65.0$ | $-9.9$ | $-49.9$ | $-43.8$ |
| L3 | $-49.4$ | $-12.1$ | $-43.8$ | $-62.2$ | $-7.7$ | $-99.9$ |
| L4 | $-49.4$ | $38.5$ | $-99.9$ | $-56.6$ | $48.7$ | $161.8$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.9$ | $69.8$ | $57.1$ |
| A2 (K5) | $-48.7$ | $56.6$ | $161.8$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-69.8\ \mathrm{kN}$ | $0.00$ | $-62.6\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-15.5\ \mathrm{kN}$ | $6.00$ | $12.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-65.0\ \mathrm{kNm}$ | $6.00$ | $-39.5\ \mathrm{kNm}$ | $2.72$ |
| L1 | $w$ | $-5.08\ \mathrm{mm}$ | $3.05$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-36.0\ \mathrm{kN}$ | $0.00$ | $-9.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-49.9\ \mathrm{kN}$ | $11.70$ | $53.5\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-65.0\ \mathrm{kNm}$ | $0.00$ | $97.1\ \mathrm{kNm}$ | $6.06$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $32.03\ \mathrm{mm}$ | $5.96$ |
| L3 | $N$ | $-62.2\ \mathrm{kN}$ | $5.66$ | $-49.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-12.1\ \mathrm{kN}$ | $0.00$ | $-7.7\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-99.9\ \mathrm{kNm}$ | $5.66$ | $-43.8\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-7.80\ \mathrm{mm}$ | $3.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-56.6\ \mathrm{kN}$ | $6.00$ | $-49.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $38.5\ \mathrm{kN}$ | $0.00$ | $48.7\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-99.9\ \mathrm{kNm}$ | $0.00$ | $161.8\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.40\ \mathrm{mm}$ | $0.60$ | $4.17\ \mathrm{mm}$ | $4.27$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.96$ | $32.03$ | $365$ |
| L3 | $5.66$ | L3 | $3.00$ | $-7.80$ | $725$ |
| L1 | $6.00$ | L1 | $3.05$ | $-5.08$ | $1182$ |
| L4 | $6.00$ | L4 | $4.27$ | $4.17$ | $1439$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-126.345$ | $126.345$ | $0.000$ | kN |
| $\sum M_0$ | $-1067.656$ | $1067.656$ | $0.000$ | kNm |

#### Combinaison « ELU favorable : Vent »

0\.8 · Eigengewicht + 1.5 · Wind

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -21.15 \\ -24.28 \\ 11.51 \\ -14.93 \\ 45.28 \\ 11.17 \\ 1.973 \\ -1.713 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02300 \\ -4.706 \cdot 10^{-5} \\ -0.004938 \\ 0.02289 \\ 2.413 \cdot 10^{-4} \\ 0.003083 \\ 0.02253 \\ -3.954 \cdot 10^{-5} \\ -0.003621 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $23.00$ | $-0.05$ | $-4.938$ |
| K3 | $22.89$ | $0.24$ | $3.083$ |
| K4 | $22.53$ | $-0.04$ | $-3.621$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-20.7$ | $31.7$ | $-98.1$ | $-16.4$ | $3.2$ | $6.5$ |
| L2 | $-2.6$ | $16.5$ | $6.5$ | $0.2$ | $-22.9$ | $-31.0$ |
| L3 | $-20.7$ | $-9.9$ | $-31.0$ | $-23.5$ | $4.5$ | $-46.4$ |
| L4 | $-13.5$ | $19.8$ | $-46.4$ | $-17.7$ | $29.9$ | $102.8$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-31.7$ | $20.7$ | $98.1$ |
| A2 (K5) | $-29.9$ | $17.7$ | $102.8$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-20.7\ \mathrm{kN}$ | $0.00$ | $-16.4\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $3.2\ \mathrm{kN}$ | $6.00$ | $31.7\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-98.1\ \mathrm{kNm}$ | $0.00$ | $6.5\ \mathrm{kNm}$ | $6.00$ |
| L1 | $w$ | $-3.59\ \mathrm{mm}$ | $2.18$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-2.6\ \mathrm{kN}$ | $0.00$ | $0.2\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-22.9\ \mathrm{kN}$ | $11.70$ | $16.5\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-31.0\ \mathrm{kNm}$ | $11.70$ | $47.0\ \mathrm{kNm}$ | $4.90$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $16.13\ \mathrm{mm}$ | $5.46$ |
| L3 | $N$ | $-23.5\ \mathrm{kN}$ | $5.66$ | $-20.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-9.9\ \mathrm{kN}$ | $0.00$ | $4.5\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-50.3\ \mathrm{kNm}$ | $3.90$ | $-31.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-4.92\ \mathrm{mm}$ | $2.90$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-17.7\ \mathrm{kN}$ | $6.00$ | $-13.5\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $19.8\ \mathrm{kN}$ | $0.00$ | $29.9\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-46.4\ \mathrm{kNm}$ | $0.00$ | $102.8\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.01\ \mathrm{mm}$ | $0.11$ | $3.16\ \mathrm{mm}$ | $4.08$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.46$ | $16.13$ | $726$ |
| L3 | $5.66$ | L3 | $2.90$ | $-4.92$ | $1150$ |
| L1 | $6.00$ | L1 | $2.18$ | $-3.59$ | $1673$ |
| L4 | $6.00$ | L4 | $4.08$ | $3.16$ | $1896$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-38.347$ | $38.347$ | $0.000$ | kN |
| $\sum M_0$ | $-466.312$ | $466.312$ | $0.000$ | kNm |

#### Combinaison « ELS rare : Charge utile + Neige + Vent »

1 · Eigengewicht + 1 · Nutzlast + 0.9 · Schnee + 0.6 · Wind

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -55.97 \\ -93.51 \\ 4.602 \\ -63.05 \\ 94.33 \\ 4.467 \\ -12.38 \\ 6.895 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006519 \\ -1.820 \cdot 10^{-4} \\ -0.005117 \\ 0.01072 \\ -0.01218 \\ 0.006314 \\ 0.02256 \\ -1.516 \cdot 10^{-4} \\ -0.001928 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.52$ | $-0.18$ | $-5.117$ |
| K3 | $10.72$ | $-12.18$ | $6.314$ |
| K4 | $22.56$ | $-0.15$ | $-1.928$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-74.3$ | $-13.1$ | $18.1$ | $-69.0$ | $-24.5$ | $-94.9$ |
| L2 | $-46.6$ | $56.5$ | $-94.9$ | $-14.3$ | $-45.2$ | $-28.6$ |
| L3 | $-47.0$ | $-6.2$ | $-28.6$ | $-64.2$ | $-16.5$ | $-92.9$ |
| L4 | $-57.1$ | $33.7$ | $-92.9$ | $-62.4$ | $37.8$ | $121.6$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $13.1$ | $74.3$ | $-18.1$ |
| A2 (K5) | $-37.8$ | $62.4$ | $121.6$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-74.3\ \mathrm{kN}$ | $0.00$ | $-69.0\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-24.5\ \mathrm{kN}$ | $6.00$ | $-13.1\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-94.9\ \mathrm{kNm}$ | $6.00$ | $18.1\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.97\ \mathrm{mm}$ | $3.76$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-46.6\ \mathrm{kN}$ | $0.00$ | $-14.3\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-45.2\ \mathrm{kN}$ | $11.70$ | $56.5\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-94.9\ \mathrm{kNm}$ | $0.00$ | $88.9\ \mathrm{kNm}$ | $6.50$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $27.95\ \mathrm{mm}$ | $6.22$ |
| L3 | $N$ | $-64.2\ \mathrm{kN}$ | $5.66$ | $-47.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-16.5\ \mathrm{kN}$ | $5.66$ | $-6.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-92.9\ \mathrm{kNm}$ | $5.66$ | $-28.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-5.76\ \mathrm{mm}$ | $3.10$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-62.4\ \mathrm{kN}$ | $6.00$ | $-57.1\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $33.7\ \mathrm{kN}$ | $0.00$ | $37.8\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-92.9\ \mathrm{kNm}$ | $0.00$ | $121.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.78\ \mathrm{mm}$ | $0.91$ | $2.63\ \mathrm{mm}$ | $4.44$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.22$ | $27.95$ | $419$ |
| L3 | $5.66$ | L3 | $3.10$ | $-5.76$ | $983$ |
| L1 | $6.00$ | L1 | $3.76$ | $-3.97$ | $1512$ |
| L4 | $6.00$ | L4 | $4.44$ | $2.63$ | $2284$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-136.709$ | $136.709$ | $0.000$ | kN |
| $\sum M_0$ | $-1039.041$ | $1039.041$ | $0.000$ | kNm |

#### Combinaison « ELS fréquent : Neige »

1 · Eigengewicht + 0.583333 · Schnee

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -28.04 \\ -46.55 \\ 0 \\ -31.56 \\ 42.43 \\ 0 \\ -8.825 \\ 4.116 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001455 \\ -9.475 \cdot 10^{-5} \\ -0.001750 \\ 8.943 \cdot 10^{-4} \\ -0.006795 \\ 0.002822 \\ 0.007522 \\ -7.899 \cdot 10^{-5} \\ -2.730 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.45$ | $-0.09$ | $-1.750$ |
| K3 | $0.89$ | $-6.79$ | $2.822$ |
| K4 | $7.52$ | $-0.08$ | $-0.273$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-40.0$ | $-14.3$ | $31.7$ | $-34.7$ | $-14.3$ | $-54.0$ |
| L2 | $-25.3$ | $27.7$ | $-54.0$ | $-7.9$ | $-20.0$ | $-9.1$ |
| L3 | $-21.5$ | $-1.3$ | $-9.1$ | $-30.2$ | $-10.0$ | $-41.1$ |
| L4 | $-28.5$ | $14.3$ | $-41.1$ | $-33.8$ | $14.3$ | $44.6$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $14.3$ | $40.0$ | $-31.7$ |
| A2 (K5) | $-14.3$ | $33.8$ | $44.6$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-40.0\ \mathrm{kN}$ | $0.00$ | $-34.7\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-14.3\ \mathrm{kN}$ | $0.00$ | $-14.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-54.0\ \mathrm{kNm}$ | $6.00$ | $31.7\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-1.67\ \mathrm{mm}$ | $4.12$ | $0.04\ \mathrm{mm}$ | $0.32$ |
| L2 | $N$ | $-25.3\ \mathrm{kN}$ | $0.00$ | $-7.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-20.0\ \mathrm{kN}$ | $11.70$ | $27.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-54.0\ \mathrm{kNm}$ | $0.00$ | $40.1\ \mathrm{kNm}$ | $6.79$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $12.05\ \mathrm{mm}$ | $6.41$ |
| L3 | $N$ | $-30.2\ \mathrm{kN}$ | $5.66$ | $-21.5\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-10.0\ \mathrm{kN}$ | $5.66$ | $-1.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-41.1\ \mathrm{kNm}$ | $5.66$ | $-9.1\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-2.12\ \mathrm{mm}$ | $3.21$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-33.8\ \mathrm{kN}$ | $6.00$ | $-28.5\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $14.3\ \mathrm{kN}$ | $0.00$ | $14.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-41.1\ \mathrm{kNm}$ | $0.00$ | $44.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.51\ \mathrm{mm}$ | $1.14$ | $0.79\ \mathrm{mm}$ | $4.61$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.41$ | $12.05$ | $972$ |
| L3 | $5.66$ | L3 | $3.21$ | $-2.12$ | $2670$ |
| L1 | $6.00$ | L1 | $4.12$ | $-1.67$ | $3598$ |
| L4 | $6.00$ | L4 | $4.61$ | $0.79$ | $7632$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-73.727$ | $73.727$ | $0.000$ | kN |
| $\sum M_0$ | $-519.317$ | $519.317$ | $0.000$ | kNm |

#### Combinaison « ELS quasi permanent : charges permanentes seules »

1 · Eigengewicht

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-12.6\ \mathrm{kN}$ | $0.00$ | $-7.3\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-3.3\ \mathrm{kN}$ | $0.00$ | $-3.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-11.9\ \mathrm{kNm}$ | $6.00$ | $7.9\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.33\ \mathrm{mm}$ | $4.22$ | $0.03\ \mathrm{mm}$ | $0.55$ |
| L2 | $N$ | $-5.6\ \mathrm{kN}$ | $0.00$ | $-2.1\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-3.9\ \mathrm{kN}$ | $11.70$ | $5.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-11.9\ \mathrm{kNm}$ | $0.00$ | $8.2\ \mathrm{kNm}$ | $6.96$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.41\ \mathrm{mm}$ | $6.52$ |
| L3 | $N$ | $-8.0\ \mathrm{kN}$ | $5.66$ | $-4.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-3.3\ \mathrm{kN}$ | $5.66$ | $0.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-9.9\ \mathrm{kNm}$ | $5.66$ | $-1.1\ \mathrm{kNm}$ | $0.35$ |
| L3 | $w$ | $-0.38\ \mathrm{mm}$ | $3.41$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-13.3\ \mathrm{kN}$ | $6.00$ | $-8.0\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | $3.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-9.9\ \mathrm{kNm}$ | $0.00$ | $9.9\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.15\ \mathrm{mm}$ | $1.27$ | $0.15\ \mathrm{mm}$ | $4.74$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

### Système de poutres : Cadre en acier

**Aire de la section, « HEA 200 » (HEA 200, autour de y, l’axe fort)**

$$
\begin{aligned}
  A_{\text{Q1}} &= 2 \cdot b_{\text{Q1}} \cdot t_{f,\text{Q1}} + \left(h_{\text{Q1}} - 2 \cdot t_{f,\text{Q1}}\right) \cdot t_{w,\text{Q1}} + 4 \cdot 0.2146 \cdot \left(r_{\text{Q1}}\right)^{2} \\
  &= 2 \cdot 200\,\mathrm{mm} \cdot 10\,\mathrm{mm} + \left(190\,\mathrm{mm} - 2 \cdot 10\,\mathrm{mm}\right) \cdot 6.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(18\,\mathrm{mm}\right)^{2} \\
  &= 53.83\,\mathrm{cm}^{2}
\end{aligned}
$$

**Moment d’inertie autour de y, « HEA 200 » (HEA 200, autour de y, l’axe fort)**

$$
\begin{aligned}
  I_{y,\text{Q1}} &= \frac{t_{w,\text{Q1}} \cdot \left(h_{\text{Q1}} - 2 \cdot t_{f,\text{Q1}}\right)^{3}}{12} + \frac{b_{\text{Q1}} \cdot \left(t_{f,\text{Q1}}\right)^{3}}{6} + \frac{b_{\text{Q1}} \cdot t_{f,\text{Q1}} \cdot \left(h_{\text{Q1}} - t_{f,\text{Q1}}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r_{\text{Q1}}\right)^{4} + 0.2146 \cdot \left(r_{\text{Q1}}\right)^{2} \cdot \left(\frac{h_{\text{Q1}}}{2} - t_{f,\text{Q1}} - 0.2234 \cdot r_{\text{Q1}}\right)^{2}\right) \\
  &= \frac{6.5\,\mathrm{mm} \cdot \left(190\,\mathrm{mm} - 2 \cdot 10\,\mathrm{mm}\right)^{3}}{12} + \frac{200\,\mathrm{mm} \cdot \left(10\,\mathrm{mm}\right)^{3}}{6} + \frac{200\,\mathrm{mm} \cdot 10\,\mathrm{mm} \cdot \left(190\,\mathrm{mm} - 10\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(18\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(18\,\mathrm{mm}\right)^{2} \cdot \left(\frac{190\,\mathrm{mm}}{2} - 10\,\mathrm{mm} - 0.2234 \cdot 18\,\mathrm{mm}\right)^{2}\right) \\
  &= 3692.15\,\mathrm{cm}^{4}
\end{aligned}
$$

**Aire de la section, « IPE 300 » (IPE 300, autour de y, l’axe fort)**

$$
\begin{aligned}
  A_{\text{Q2}} &= 2 \cdot b_{\text{Q2}} \cdot t_{f,\text{Q2}} + \left(h_{\text{Q2}} - 2 \cdot t_{f,\text{Q2}}\right) \cdot t_{w,\text{Q2}} + 4 \cdot 0.2146 \cdot \left(r_{\text{Q2}}\right)^{2} \\
  &= 2 \cdot 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} + \left(300\,\mathrm{mm} - 2 \cdot 10.7\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(15\,\mathrm{mm}\right)^{2} \\
  &= 53.81\,\mathrm{cm}^{2}
\end{aligned}
$$

**Moment d’inertie autour de y, « IPE 300 » (IPE 300, autour de y, l’axe fort)**

$$
\begin{aligned}
  I_{y,\text{Q2}} &= \frac{t_{w,\text{Q2}} \cdot \left(h_{\text{Q2}} - 2 \cdot t_{f,\text{Q2}}\right)^{3}}{12} + \frac{b_{\text{Q2}} \cdot \left(t_{f,\text{Q2}}\right)^{3}}{6} + \frac{b_{\text{Q2}} \cdot t_{f,\text{Q2}} \cdot \left(h_{\text{Q2}} - t_{f,\text{Q2}}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r_{\text{Q2}}\right)^{4} + 0.2146 \cdot \left(r_{\text{Q2}}\right)^{2} \cdot \left(\frac{h_{\text{Q2}}}{2} - t_{f,\text{Q2}} - 0.2234 \cdot r_{\text{Q2}}\right)^{2}\right) \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(300\,\mathrm{mm} - 2 \cdot 10.7\,\mathrm{mm}\right)^{3}}{12} + \frac{150\,\mathrm{mm} \cdot \left(10.7\,\mathrm{mm}\right)^{3}}{6} + \frac{150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(300\,\mathrm{mm} - 10.7\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(15\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(15\,\mathrm{mm}\right)^{2} \cdot \left(\frac{300\,\mathrm{mm}}{2} - 10.7\,\mathrm{mm} - 0.2234 \cdot 15\,\mathrm{mm}\right)^{2}\right) \\
  &= 8356.1\,\mathrm{cm}^{4}
\end{aligned}
$$

**Rigidité axiale, « HEA 200 » en S355**

$$
EA_{\text{Q1}} = E_a \cdot A_{\text{Q1}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 53.83\,\mathrm{cm}^{2} = 1130\,\mathrm{MN}
$$

**Rigidité à la flexion, « HEA 200 » en S355**

$$
EI_{\text{Q1}} = E_a \cdot I_{y,\text{Q1}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 3692.15\,\mathrm{cm}^{4} = 7754\,\mathrm{kNm}^{2}
$$

**Accélération de la pesanteur pour le poids propre (selon l’utilisateur)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Poids propre, « HEA 200 » en S355**

$$
g_{k,\text{Q1}} = \rho_a \cdot g \cdot A_{\text{Q1}} = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 53.83\,\mathrm{cm}^{2} = 0.42\,\mathrm{kN}/\mathrm{m}
$$

**Rigidité axiale, « IPE 300 » en S355**

$$
EA_{\text{Q2}} = E_a \cdot A_{\text{Q2}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 53.81\,\mathrm{cm}^{2} = 1130\,\mathrm{MN}
$$

**Rigidité à la flexion, « IPE 300 » en S355**

$$
EI_{\text{Q2}} = E_a \cdot I_{y,\text{Q2}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 8356.1\,\mathrm{cm}^{4} = 17548\,\mathrm{kNm}^{2}
$$

**Poids propre, « IPE 300 » en S355**

$$
g_{k,\text{Q2}} = \rho_a \cdot g \cdot A_{\text{Q2}} = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 53.81\,\mathrm{cm}^{2} = 0.42\,\mathrm{kN}/\mathrm{m}
$$

> **Hypothèse:** Rigidité : E\_cm du béton, E\_a de l’acier de construction ou le E d’un matériau propre ; pour une section issue d’une dalle ou d’une analyse de section, au choix son E\_eq sous N et M, une rigidité sécante (SIA 262:2025, 4.1.4.1.2). Calculé sur la section non fissurée, comme la norme le prévoit en général pour l’analyse (4.1.4.1.3), mais sans l’armature et sans déformation de cisaillement. Équilibre sur le système non déformé (théorie du 1er ordre) : cela vaut tant que les effets du 2e ordre restent faibles (4.1.3.2.2). Les éléments comprimés élancés sont à vérifier selon 4.3.7 ; une inclinaison selon 4.1.3.2.3, (17) peut être introduite comme une charge horizontale.

> **Hypothèse:** La flèche w se mesure depuis les appuis (SIA 262:2025, 4.4.3.1.1), pour un porte-à-faux sur le double de la longueur (SIA 260:2013, 1.2.2). Les nœuds dans la travée ne l’interrompent pas. Si un autre barre est attaché à un nœud, la lecture la plus sévère vaut : la travée jusqu’à lui ou celle qui passe au-dessus de lui (par défaut, non vérifié dans la norme). w vaut à court terme, avec le E introduit et la section non fissurée, pour le béton la borne inférieure (SIA 262:2025, 4.4.3.2.2) ; les fissures et le fluage ne sont pas pris en compte.

**Barres**

| Barre | Nœuds | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Section | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Articulation | Appui linéaire |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $4.000$ | $90.0$ | HEA 200 | $1130$ | $7754$ | – | – |
| L2 | K2 – K3 | $6.000$ | $0.0$ | IPE 300 | $1130$ | $17548$ | les deux | – |
| L3 | K4 – K3 | $4.000$ | $90.0$ | HEA 200 | $1130$ | $7754$ | – | – |

**Appui**

| Appui | Nœuds | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fixe | fixe | fixe |
| A2 | K4 | fixe | fixe | fixe |

#### Combinaisons à partir des actions

Les charges permanentes agissent toutes avec 1.35 ou toutes avec 0.8 (SIA 260:2013, tableau 1). Parmi les variables, une seule est prépondérante à la fois, les autres l’accompagnent avec ψ₀ ; celle qui soulage est omise. Dans le nom, la prépondérante vient en premier. Pour la neige, le vent et la température, un seul cas de charge agit à la fois.

**Sécurité structurale** *(SIA 260:2013, 4.4.3.4, éq. (16))*

$$
E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Aptitude au service, rare** *(SIA 260:2013, 4.4.4.4, éq. (20))*

$$
E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Aptitude au service, fréquent** *(SIA 260:2013, 4.4.4.4, éq. (21))*

$$
E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Aptitude au service, quasi permanent** *(SIA 260:2013, 4.4.4.4, éq. (22))*

$$
E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Facteurs par cas de charge (SIA 260:2013, tableau 2)**

| Cas de charge | Action | $\gamma$ | $\psi_0$ | $\psi_1$ | $\psi_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Poids propre | permanente | $1.35\ /\ 0.80$ | – | – | – |
| Surcharge | permanente | $1.35\ /\ 0.80$ | – | – | – |
| Charge utile | Charge utile, habitation | $1.50$ | $0.70$ | $0.50$ | $0.30$ |

**Combinaisons : Sécurité structurale**

| Combinaison | Poids propre | Surcharge | Charge utile |
| ---: | ---: | ---: | ---: |
| ELU : charges permanentes seules | $1.35$ | $1.35$ | – |
| ELU : Charge utile | $1.35$ | $1.35$ | $1.50$ |
| ELU favorable : charges permanentes seules | $0.80$ | $0.80$ | – |
| ELU favorable : Charge utile | $0.80$ | $0.80$ | $1.50$ |

**Combinaisons : Aptitude au service, rare**

| Combinaison | Poids propre | Surcharge | Charge utile |
| ---: | ---: | ---: | ---: |
| ELS rare : charges permanentes seules | $1.00$ | $1.00$ | – |
| ELS rare : Charge utile | $1.00$ | $1.00$ | $1.00$ |

**Combinaisons : Aptitude au service, fréquent**

| Combinaison | Poids propre | Surcharge | Charge utile |
| ---: | ---: | ---: | ---: |
| ELS fréquent : charges permanentes seules | $1.00$ | $1.00$ | – |
| ELS fréquent : Charge utile | $1.00$ | $1.00$ | $0.50$ |

**Combinaisons : Aptitude au service, quasi permanent**

| Combinaison | Poids propre | Surcharge | Charge utile |
| ---: | ---: | ---: | ---: |
| ELS quasi permanent : charges permanentes seules | $1.00$ | $1.00$ | – |
| ELS quasi permanent : Charge utile | $1.00$ | $1.00$ | $0.30$ |

**Matrice de rigidité d’une barre, dans ses axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Des axes du système à ceux de la barre**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Forces nodales équivalentes en travail des charges sur une barre**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Matrice de rigidité globale et système d’équations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

Une articulation donne à l’extrémité de la barre sa propre rotation comme inconnue ; le nœud tourne indépendamment.

**Matrice de rigidité L1, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 282614 & 0 & 0 & -282614 & 0 & 0 \\ 0 & 1454 & 2908 & 0 & -1454 & 2908 \\ 0 & 2908 & 7754 & 0 & -2908 & 3877 \\ -282614 & 0 & 0 & 282614 & 0 & 0 \\ 0 & -1454 & -2908 & 0 & 1454 & -2908 \\ 0 & 2908 & 3877 & 0 & -2908 & 7754 \end{bmatrix}
$$

**Matrice de rigidité L2, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 188342 & 0 & 0 & -188342 & 0 & 0 \\ 0 & 974.9 & 2925 & 0 & -974.9 & 2925 \\ 0 & 2925 & 11699 & 0 & -2925 & 5849 \\ -188342 & 0 & 0 & 188342 & 0 & 0 \\ 0 & -974.9 & -2925 & 0 & 974.9 & -2925 \\ 0 & 2925 & 5849 & 0 & -2925 & 11699 \end{bmatrix}
$$

**Matrice de rigidité L3, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 282614 & 0 & 0 & -282614 & 0 & 0 \\ 0 & 1454 & 2908 & 0 & -1454 & 2908 \\ 0 & 2908 & 7754 & 0 & -2908 & 3877 \\ -282614 & 0 & 0 & 282614 & 0 & 0 \\ 0 & -1454 & -2908 & 0 & 1454 & -2908 \\ 0 & 2908 & 3877 & 0 & -2908 & 7754 \end{bmatrix}
$$

**Efforts intérieurs à partir des forces aux extrémités de la barre**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Déformée et déplacement longitudinal**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

8 inconnues : 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. φ(L2, Début), 5. u\_x(K3), 6. u\_z(K3), 7. φ(K3), 8. φ(L2, Fin).

**Matrice de rigidité globale (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 189796 & 0 & 2908 & 0 & -188342 & 0 & 0 & 0 \\ 0 & 283589 & 0 & 2925 & 0 & -974.9 & 0 & 2925 \\ 2908 & 0 & 7754 & 0 & 0 & 0 & 0 & 0 \\ 0 & 2925 & 0 & 11699 & 0 & -2925 & 0 & 5849 \\ -188342 & 0 & 0 & 0 & 189796 & 0 & 2908 & 0 \\ 0 & -974.9 & 0 & -2925 & 0 & 283589 & 0 & -2925 \\ 0 & 0 & 0 & 0 & 2908 & 0 & 7754 & 0 \\ 0 & 2925 & 0 & 5849 & 0 & -2925 & 0 & 11699 \end{bmatrix}
$$

#### Enveloppe ELU

La plus petite et la plus grande valeur parmi 4 combinaisons, chacune avec celle dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même temps.

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | de | plus grand | $x\ [\mathrm{m}]$ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | ELU : Charge utile | $-20.2\ \mathrm{kN}$ | $4.00$ | ELU favorable : charges permanentes seules |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELU : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELU : charges permanentes seules |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELU : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELU : charges permanentes seules |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELU : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELU : charges permanentes seules |
| L2 | $V$ | $-88.1\ \mathrm{kN}$ | $6.00$ | ELU : Charge utile | $88.1\ \mathrm{kN}$ | $0.00$ | ELU : Charge utile |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELU : charges permanentes seules | $132.2\ \mathrm{kNm}$ | $3.00$ | ELU : Charge utile |
| L3 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | ELU : Charge utile | $-20.2\ \mathrm{kN}$ | $4.00$ | ELU favorable : charges permanentes seules |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELU : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELU : charges permanentes seules |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELU : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELU : charges permanentes seules |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | Grandeur | minimum | de | plus grand | de |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | ELU : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELU : charges permanentes seules |
| A1 (K1) | $R_z$ | $21.6\ \mathrm{kN}$ | ELU favorable : charges permanentes seules | $90.4\ \mathrm{kN}$ | ELU : Charge utile |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | ELU : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELU : charges permanentes seules |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | ELU : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELU : charges permanentes seules |
| A2 (K4) | $R_z$ | $21.6\ \mathrm{kN}$ | ELU favorable : charges permanentes seules | $90.4\ \mathrm{kN}$ | ELU : Charge utile |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | ELU : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELU : charges permanentes seules |

#### Enveloppe ELS rare

La plus petite et la plus grande valeur parmi 2 combinaisons, chacune avec celle dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même temps.

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | de | plus grand | $x\ [\mathrm{m}]$ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | ELS rare : Charge utile | $-25.3\ \mathrm{kN}$ | $4.00$ | ELS rare : charges permanentes seules |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS rare : charges permanentes seules |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS rare : charges permanentes seules | $0.00\ \mathrm{mm}$ | $0.00$ | ELS rare : charges permanentes seules |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules |
| L2 | $V$ | $-61.3\ \mathrm{kN}$ | $6.00$ | ELS rare : Charge utile | $61.3\ \mathrm{kN}$ | $0.00$ | ELS rare : Charge utile |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS rare : charges permanentes seules | $91.9\ \mathrm{kNm}$ | $3.00$ | ELS rare : Charge utile |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS rare : charges permanentes seules | $19.64\ \mathrm{mm}$ | $3.00$ | ELS rare : Charge utile |
| L3 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | ELS rare : Charge utile | $-25.3\ \mathrm{kN}$ | $4.00$ | ELS rare : charges permanentes seules |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS rare : charges permanentes seules |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS rare : charges permanentes seules |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS rare : charges permanentes seules | $0.00\ \mathrm{mm}$ | $0.00$ | ELS rare : charges permanentes seules |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $19.64$ | $306$ | ELS rare : Charge utile |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | Grandeur | minimum | de | plus grand | de |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELS rare : charges permanentes seules |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | ELS rare : charges permanentes seules | $63.0\ \mathrm{kN}$ | ELS rare : Charge utile |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELS rare : charges permanentes seules |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELS rare : charges permanentes seules |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | ELS rare : charges permanentes seules | $63.0\ \mathrm{kN}$ | ELS rare : Charge utile |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | ELS rare : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELS rare : charges permanentes seules |

#### Enveloppe ELS fréquente

La plus petite et la plus grande valeur parmi 2 combinaisons, chacune avec celle dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même temps.

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | de | plus grand | $x\ [\mathrm{m}]$ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Charge utile | $-25.3\ \mathrm{kN}$ | $4.00$ | ELS fréquent : charges permanentes seules |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS fréquent : charges permanentes seules | $0.00\ \mathrm{mm}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L2 | $V$ | $-43.3\ \mathrm{kN}$ | $6.00$ | ELS fréquent : Charge utile | $43.3\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Charge utile |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : charges permanentes seules | $64.9\ \mathrm{kNm}$ | $3.00$ | ELS fréquent : Charge utile |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS fréquent : charges permanentes seules | $13.87\ \mathrm{mm}$ | $3.00$ | ELS fréquent : Charge utile |
| L3 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : Charge utile | $-25.3\ \mathrm{kN}$ | $4.00$ | ELS fréquent : charges permanentes seules |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS fréquent : charges permanentes seules |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS fréquent : charges permanentes seules | $0.00\ \mathrm{mm}$ | $0.00$ | ELS fréquent : charges permanentes seules |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $13.87$ | $433$ | ELS fréquent : Charge utile |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | Grandeur | minimum | de | plus grand | de |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules | $45.0\ \mathrm{kN}$ | ELS fréquent : Charge utile |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELS fréquent : charges permanentes seules |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | ELS fréquent : charges permanentes seules | $45.0\ \mathrm{kN}$ | ELS fréquent : Charge utile |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | ELS fréquent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELS fréquent : charges permanentes seules |

#### Enveloppe ELS quasi permanente

La plus petite et la plus grande valeur parmi 2 combinaisons, chacune avec celle dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même temps.

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | de | plus grand | $x\ [\mathrm{m}]$ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : Charge utile | $-25.3\ \mathrm{kN}$ | $4.00$ | ELS quasi permanent : charges permanentes seules |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : charges permanentes seules |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $0.00\ \mathrm{mm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : charges permanentes seules |
| L2 | $V$ | $-36.1\ \mathrm{kN}$ | $6.00$ | ELS quasi permanent : Charge utile | $36.1\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : Charge utile |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $54.1\ \mathrm{kNm}$ | $3.00$ | ELS quasi permanent : Charge utile |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $11.56\ \mathrm{mm}$ | $3.00$ | ELS quasi permanent : Charge utile |
| L3 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : Charge utile | $-25.3\ \mathrm{kN}$ | $4.00$ | ELS quasi permanent : charges permanentes seules |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kN}$ | $0.00$ | ELS quasi permanent : charges permanentes seules |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules | $0.00\ \mathrm{mm}$ | $0.00$ | ELS quasi permanent : charges permanentes seules |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | de |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.56$ | $519$ | ELS quasi permanent : Charge utile |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | Grandeur | minimum | de | plus grand | de |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELS quasi permanent : charges permanentes seules |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | ELS quasi permanent : charges permanentes seules | $37.8\ \mathrm{kN}$ | ELS quasi permanent : Charge utile |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELS quasi permanent : charges permanentes seules |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kN}$ | ELS quasi permanent : charges permanentes seules |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | ELS quasi permanent : charges permanentes seules | $37.8\ \mathrm{kN}$ | ELS quasi permanent : Charge utile |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | ELS quasi permanent : charges permanentes seules | $0.0\ \mathrm{kNm}$ | ELS quasi permanent : charges permanentes seules |

Sont détaillés les cas de charge, les combinaisons à la main et celles qui déterminent quelque chose dans tout le système : la plus petite ou la plus grande valeur d’effort intérieur ou la flèche la plus sévère. 6 autres ne figurent que dans les tableaux ci-dessus.

#### Cas de charge « Poids propre »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -2.112 \\ 0 \\ -1.267 \\ 0 \\ -2.112 \\ 0 \\ 1.267 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -7.475 \cdot 10^{-6} \\ 0 \\ -2.167 \cdot 10^{-4} \\ 0 \\ -7.475 \cdot 10^{-6} \\ 0 \\ 2.167 \cdot 10^{-4} \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.01$ | $0.000$ |
| K3 | $0.00$ | $-0.01$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-3.0$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $1.3$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ |
| L3 | $-3.0$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $3.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $3.0$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-3.0\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-1.3\ \mathrm{kN}$ | $6.00$ | $1.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $1.9\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.41\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-3.0\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $0.41$ | $14770$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-5.915$ | $5.915$ | $0.000$ | kN |
| $\sum M_0$ | $-17.745$ | $17.745$ | $0.000$ | kNm |

#### Cas de charge « Surcharge »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -24.00 \\ 0 \\ -24.00 \\ 0 \\ -24.00 \\ 0 \\ 24.00 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -8.492 \cdot 10^{-5} \\ 0 \\ -0.004103 \\ 0 \\ -8.492 \cdot 10^{-5} \\ 0 \\ 0.004103 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.08$ | $0.000$ |
| K3 | $0.00$ | $-0.08$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ |
| L3 | $-24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $24.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $24.0$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-24.0\ \mathrm{kN}$ | $0.00$ | $-24.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-24.0\ \mathrm{kN}$ | $6.00$ | $24.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $36.0\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $7.69\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-24.0\ \mathrm{kN}$ | $0.00$ | $-24.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $7.69$ | $780$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-48.000$ | $48.000$ | $0.000$ | kN |
| $\sum M_0$ | $-144.000$ | $144.000$ | $0.000$ | kNm |

#### Cas de charge « Charge utile »

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -36.00 \\ 0 \\ -36.00 \\ 0 \\ -36.00 \\ 0 \\ 36.00 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.274 \cdot 10^{-4} \\ 0 \\ -0.006155 \\ 0 \\ -1.274 \cdot 10^{-4} \\ 0 \\ 0.006155 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.13$ | $0.000$ |
| K3 | $0.00$ | $-0.13$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ |
| L3 | $-36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $36.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $36.0$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-36.0\ \mathrm{kN}$ | $0.00$ | $-36.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-36.0\ \mathrm{kN}$ | $6.00$ | $36.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $54.0\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $11.54\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-36.0\ \mathrm{kN}$ | $0.00$ | $-36.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.54$ | $520$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-72.000$ | $72.000$ | $0.000$ | kN |
| $\sum M_0$ | $-216.000$ | $216.000$ | $0.000$ | kNm |

#### Combinaison « ELU : Charge utile »

1\.35 · Eigengewicht + 1.35 · Auflast + 1.5 · Nutzlast

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -89.25 \\ 0 \\ -88.11 \\ 0 \\ -89.25 \\ 0 \\ 88.11 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -3.158 \cdot 10^{-4} \\ 0 \\ -0.01506 \\ 0 \\ -3.158 \cdot 10^{-4} \\ 0 \\ 0.01506 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.32$ | $0.000$ |
| K3 | $0.00$ | $-0.32$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-90.4$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $88.1$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ |
| L3 | $-90.4$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $90.4$ | $0.0$ |
| A2 (K4) | $0.0$ | $90.4$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | $-88.1\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-88.1\ \mathrm{kN}$ | $6.00$ | $88.1\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $132.2\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $28.24\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | $-88.1\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $28.24$ | $212$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-180.785$ | $180.785$ | $0.000$ | kN |
| $\sum M_0$ | $-542.356$ | $542.356$ | $0.000$ | kNm |

#### Combinaison « ELS rare : Charge utile »

1 · Eigengewicht + 1 · Auflast + 1 · Nutzlast

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -62.11 \\ 0 \\ -61.27 \\ 0 \\ -62.11 \\ 0 \\ 61.27 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -2.198 \cdot 10^{-4} \\ 0 \\ -0.01047 \\ 0 \\ -2.198 \cdot 10^{-4} \\ 0 \\ 0.01047 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.22$ | $0.000$ |
| K3 | $0.00$ | $-0.22$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-63.0$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $61.3$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ |
| L3 | $-63.0$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $63.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $63.0$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | $-61.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-61.3\ \mathrm{kN}$ | $6.00$ | $61.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $91.9\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $19.64\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | $-61.3\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $19.64$ | $306$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-125.915$ | $125.915$ | $0.000$ | kN |
| $\sum M_0$ | $-377.745$ | $377.745$ | $0.000$ | kNm |

#### Combinaison « ELS fréquent : Charge utile »

1 · Eigengewicht + 1 · Auflast + 0.5 · Nutzlast

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -44.11 \\ 0 \\ -43.27 \\ 0 \\ -44.11 \\ 0 \\ 43.27 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.561 \cdot 10^{-4} \\ 0 \\ -0.007397 \\ 0 \\ -1.561 \cdot 10^{-4} \\ 0 \\ 0.007397 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.16$ | $0.000$ |
| K3 | $0.00$ | $-0.16$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-45.0$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $43.3$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ |
| L3 | $-45.0$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $45.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $45.0$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | $-43.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-43.3\ \mathrm{kN}$ | $6.00$ | $43.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $64.9\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $13.87\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | $-43.3\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $13.87$ | $433$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-89.915$ | $89.915$ | $0.000$ | kN |
| $\sum M_0$ | $-269.745$ | $269.745$ | $0.000$ | kNm |

#### Combinaison « ELS quasi permanent : Charge utile »

1 · Eigengewicht + 1 · Auflast + 0.3 · Nutzlast

**Vecteur des charges (kN, kNm) et solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -36.91 \\ 0 \\ -36.07 \\ 0 \\ -36.91 \\ 0 \\ 36.07 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.306 \cdot 10^{-4} \\ 0 \\ -0.006166 \\ 0 \\ -1.306 \cdot 10^{-4} \\ 0 \\ 0.006166 \end{bmatrix}
$$

**Déplacements des nœuds**

| Nœuds | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.13$ | $0.000$ |
| K3 | $0.00$ | $-0.13$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Efforts intérieurs aux extrémités des barres**

| Barre | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-37.8$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $36.1$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ |
| L3 | $-37.8$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ | $0.0$ |

**Réactions d’appui, agissant sur la structure porteuse**

| Appui | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $37.8$ | $0.0$ |
| A2 (K4) | $0.0$ | $37.8$ | $0.0$ |

**Valeurs extrêmes**

| Barre | Grandeur | minimum | $x\ [\mathrm{m}]$ | plus grand | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | $-36.1\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-36.1\ \mathrm{kN}$ | $6.00$ | $36.1\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $54.1\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $11.56\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | $-36.1\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Flèche depuis les appuis**

| Travée | $L\ [\mathrm{m}]$ | Barre | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.56$ | $519$ |

**Contrôle de l’équilibre (moment autour de l’origine)**

|  | Charges | Appui | Somme |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-75.515$ | $75.515$ | $0.000$ | kN |
| $\sum M_0$ | $-226.545$ | $226.545$ | $0.000$ | kNm |

### Plat d’attache : Poutre sur colonne

**Boulons superposés**

$$
n_1 = 3
$$

**Entraxe vertical des boulons** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance au bord dans la tôle, en haut et en bas** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Distance dans la tôle jusqu’à son extrémité** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Distance dans l’âme jusqu’à l’extrémité de la poutre** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_T = 40\,\mathrm{mm}
$$

**Épaisseur du plat d’attache**

$$
t = 10\,\mathrm{mm}
$$

**Jeu entre la poutre et l’élément de construction porteur**

$$
g = 10\,\mathrm{mm}
$$

**Épaisseur de la soudure d’angle, de chaque côté de la tôle**

$$
a = 7\,\mathrm{mm}
$$

**Résistance à la traction du métal d’apport** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

IPE 300 sur HEA 200, aile de la colonne : un plat d’attache avec 3 boulons M20 8.8, en simple cisaillement.

**Hauteur de la tôle**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Bras de levier entre la soudure et les boulons** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T = 10\,\mathrm{mm} + 40\,\mathrm{mm} = 50\,\mathrm{mm}
$$

> **Hypothèse:** L’articulation peut se trouver à la soudure ou dans les boulons : les deux reprennent V · z, chacun pour soi.

#### Non vérifié

La colonne elle-même, y compris son moment dû à l’assemblage à côté de son axe.

Le décalage entre le milieu de l’âme et le milieu de la tôle.

Le flambage de la tôle en compression.

Le déversement de la poutre : la tôle ne la tient que là où elle se trouve.

Fatigue, séisme et incendie.

### Cisaillement des boulons

#### Cisaillement des boulons – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 41.7\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{100\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 33.3\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(41.7\,\mathrm{kN}\right)^{2} + \left(33.3\,\mathrm{kN}\right)^{2}} = 53.4\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 53.4\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{53.4\,\mathrm{kN}} = 1.76 \quad \Rightarrow \quad \text{satisfait}
$$

### Pression latérale

#### Pression latérale – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 41.7\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{100\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 33.3\,\mathrm{kN}
$$

**Âme de la poutre : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : les deux directions ensemble**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{41.7\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{33.3\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.556
$$

**Plat d’attache : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : les deux directions ensemble**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{41.7\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{33.3\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.423
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.556} = 1.80 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

#### Rupture à travers les trous – GZT

**Âme de la poutre : Cisaillement à travers la file de trous**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Âme de la poutre : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Âme de la poutre : un bloc s’arrache, sous V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 206\,\mathrm{mm}^{2}
$$

**Âme de la poutre : aire de cisaillement, sans déduction des trous**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Âme de la poutre : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 206\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 307.6\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : Cisaillement à travers la file de trous**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Plat d’attache : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Plat d’attache : un bloc s’arrache, sous V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 290\,\mathrm{mm}^{2}
$$

**Plat d’attache : aire de cisaillement, sans déduction des trous**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Plat d’attache : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 290\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 368.8\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : module de résistance sans les trous**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Plat d’attache : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{284.1\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.84 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

#### Contrainte dans la tôle – GZT

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 75\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{100\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(75\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(50\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 114.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 114.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{114.6\,\mathrm{N}/\mathrm{mm}^{2}} = 2.95 \quad \Rightarrow \quad \text{satisfait}
$$

### Soudure d’angle

#### Soudure d’angle – GZT

**Par soudure au point extrême, due à N et M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Par soudure, due à V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{100\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 250\,\mathrm{N}/\mathrm{mm}
$$

**Résultante par longueur** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(375\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(250\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 451\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1714\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 2249\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{Ed} = 451\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1714\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1714\,\mathrm{N}/\mathrm{mm}}{451\,\mathrm{N}/\mathrm{mm}} = 3.80 \quad \Rightarrow \quad \text{satisfait}
$$

### Tôle insérée : Barre tendue sur une tôle insérée

**Rangées superposées**

$$
n_1 = 3
$$

**L’une derrière l’autre, parallèlement au fil**

$$
n_2 = 4
$$

**Résistance à la traction de la broche** *(SIA 265:2012, 6.1.4.4, (87))*

$$
f_{u,k} = 360\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Entraxe entre elles, parallèlement au fil** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_1 = 85\,\mathrm{mm}
$$

**Entraxe des rangées perpendiculairement au fil** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_2 = 50\,\mathrm{mm}
$$

**Des premières broches au bois de bout** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_3 = 85\,\mathrm{mm}
$$

**Largeur du bois**

$$
b = 160\,\mathrm{mm}
$$

**Hauteur du bois**

$$
h = 240\,\mathrm{mm}
$$

**De l’articulation au bois de bout**

$$
u = 20\,\mathrm{mm}
$$

**Épaisseur d’une tôle insérée**

$$
t = 8\,\mathrm{mm}
$$

**Largeur d’une fente**

$$
s = 10\,\mathrm{mm}
$$

**Distance dans la tôle jusqu’à son extrémité**

$$
e_x = 40\,\mathrm{mm}
$$

**Distance au bord dans la tôle, en haut et en bas**

$$
e_z = 40\,\mathrm{mm}
$$

**Diamètre des tiges**

$$
d = 12\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

#### Forme

GL24h, 160 × 240 mm : 1 tôle insérée avec 12 broches ⌀12.

**Épaisseur du bois latéral**

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m} = \frac{160\,\mathrm{mm} - 1 \cdot 10\,\mathrm{mm}}{2 \cdot 1} = 75\,\mathrm{mm}
$$

**Bras de levier entre l’articulation et les tiges** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 20\,\mathrm{mm} + 85\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 85\,\mathrm{mm}}{2} = 232.5\,\mathrm{mm}
$$

> **Hypothèse:** Les broches sont aussi longues que le bois est large, le bois est prépercé, et le trou dans la tôle est 1 mm plus grand que la broche (SIA 265:2012, 8.5.4).

**Module de déplacement par tige et par joint, parallèlement au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
\begin{aligned}
  K_{ser,1} &= 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 6 \cdot \sqrt{380} \cdot \left(12\right)^{1.7} \\
  &= 7992\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**De tout l’assemblage, avec l’humidité du bois – pour un ressort dans le système de poutres** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 12 \cdot 2 \cdot 7992\,\mathrm{N}/\mathrm{mm} = 191.8\,\mathrm{MN}/\mathrm{m}
$$

#### Non vérifié

Comment les tôles sont fixées de l’autre côté.

Le flambage des tôles en compression.

Le bois à côté de l’assemblage, y compris son flambage et son déversement.

Dans un treillis calculé avec des articulations, la réduction pour la flexion des barres (SIA 265:2012, 5.3.6.2.2).

Fatigue, séisme et incendie.

### Broches dans le bois

#### Broches dans le bois – GZT

**Part le long de la barre, due à N et M** *(par défaut)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{110\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 9.2\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(par défaut)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 127.5\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force de la tige la plus sollicitée**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(9.2\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 9.17\,\mathrm{kN}
$$

**Portance locale parallèlement au fil, prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 360 \cdot \left(12\right)^{2.6} \\
  &= 69071\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**À partir de cette épaisseur, le bois latéral porte pleinement** *(SIA 265:2012, tableau 42, (129))*

$$
\begin{aligned}
  t_{1,2} &= 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 2.52 \cdot \sqrt{\frac{360}{27.42}} \cdot \left(12\right)^{0.8} \\
  &= 66.7\,\mathrm{mm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Le bois latéral est assez épais** *(SIA 265:2012, tableau 42, (129))*

$$
k_{\beta,1} = 2
$$

**Deux plans de cisaillement** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1} = 2 \cdot 2 = 4
$$

**Plusieurs l’une derrière l’autre portent chacune moins** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{85\,\mathrm{mm}}{10 \cdot 12\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.799
\end{aligned}
$$

**Résistance d’une tige, tous les joints ensemble** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.799 \cdot 4 \cdot \sqrt{69071\,\mathrm{Nmm} \cdot 27.42\,\mathrm{N}/\mathrm{mm}^{2} \cdot 12\,\mathrm{mm}} \\
  &= 11.12\,\mathrm{kN}
\end{aligned}
$$

**Force contre résistance d’une tige**

$$
F_{Ed} = 9.17\,\mathrm{kN} \quad \le \quad R_d = 11.12\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{11.12\,\mathrm{kN}}{9.17\,\mathrm{kN}} = 1.21 \quad \Rightarrow \quad \text{satisfait}
$$

### Bois dans l’assemblage

#### Bois dans l’assemblage – GZT

**Section nette, sans fentes ni trous** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right) = 150\,\mathrm{mm} \cdot \left(240\,\mathrm{mm} - 3 \cdot 12\,\mathrm{mm}\right) = 30600\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 30600\,\mathrm{mm}^{2} = 367.2\,\mathrm{kN}
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot \left(3 - 1\right) \cdot \left(50\,\mathrm{mm} - 12\,\mathrm{mm}\right) \\
  &= 136.8\,\mathrm{kN}
\end{aligned}
$$

**Ou sur ses deux flancs en cisaillement, jusqu’au bois de bout** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot 340\,\mathrm{mm} \\
  &= 146.9\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{146.9\,\mathrm{kN}}{110\,\mathrm{kN}} = 1.34 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

Pas d’action → pas de vérification.

### Pression latérale

#### Pression latérale – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{110\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 9.2\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 127.5\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Tôle insérée : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 12\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 94\,\mathrm{kN}
$$

**Tôle insérée : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,p,z} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 12\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 94\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{94\,\mathrm{kN}}{9.2\,\mathrm{kN}} = 10.25 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

#### Rupture à travers les trous – GZT

**Tôle insérée : un bloc s’arrache, sous traction**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(100\,\mathrm{mm} - 2 \cdot 13\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 592\,\mathrm{mm}^{2}
$$

**Tôle insérée : aire de cisaillement, sans déduction des trous**

$$
A_{v,p,N} = l_{v,p,N} \cdot t_p = 590\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 4720\,\mathrm{mm}^{2}
$$

**Tôle insérée : un bloc s’arrache, sous traction** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 592\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4720\,\mathrm{mm}^{2}}{1.25} \\
  &= 991.3\,\mathrm{kN}
\end{aligned}
$$

**Tôle insérée : aire sans les trous**

$$
A_{net} = 1128\,\mathrm{mm}^{2}
$$

**Tôle insérée : traction dans la file de trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1128\,\mathrm{mm}^{2}}{1.25} = 414.2\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{414.2\,\mathrm{kN}}{110\,\mathrm{kN}} = 3.77 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

#### Contrainte dans la tôle – GZT

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{110\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 180\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{8\,\mathrm{mm} \cdot \left(180\,\mathrm{mm}\right)^{2}} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{0\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 180\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(76.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 76.4\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{76.4\,\mathrm{N}/\mathrm{mm}^{2}} = 4.43 \quad \Rightarrow \quad \text{satisfait}
$$

### Pied de colonne : Pied de colonne

**Longueur de la plaque d’assise, dans la direction de l’âme**

$$
h_p = 300\,\mathrm{mm}
$$

**Largeur de la plaque d’assise, dans la direction des ailes**

$$
b_p = 300\,\mathrm{mm}
$$

**Épaisseur de la plaque d’assise**

$$
t = 25\,\mathrm{mm}
$$

**Épaisseur de la soudure d’angle tout autour de la colonne**

$$
a = 6\,\mathrm{mm}
$$

**Résistance à la traction du métal d’apport** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Épaisseur du joint de mortier** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 30\,\mathrm{mm}
$$

**Résistance à la compression du mortier, caractéristique** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Longueur du béton sous la colonne, dans la direction de l’âme**

$$
L = 1200\,\mathrm{mm}
$$

**Largeur du béton sous la colonne, dans la direction des ailes**

$$
B = 1200\,\mathrm{mm}
$$

**Hauteur du béton sous la colonne**

$$
H = 500\,\mathrm{mm}
$$

**Coefficient de frottement entre la plaque d’assise et le mortier** *(par défaut)*

$$
\mu = 0.2
$$

#### Forme

HEB 200 sur une plaque d’assise de 300 × 300 × 25 mm, sur 30 mm de mortier. N et V s’appliquent à la face inférieure de la plaque d’assise.

**Côté de la surface de répartition** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[1200\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 0.5\,\mathrm{m}
$$

**Aire de la plaque d’assise**

$$
A_{c0} = 0.09\,\mathrm{m}^{2}
$$

**Surface de répartition, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.25\,\mathrm{m}^{2}
$$

**Coefficient de pression localisée** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.25\,\mathrm{m}^{2}}{0.09\,\mathrm{m}^{2}}}\right]\right] = 1.667
$$

> **Hypothèse:** Une compression transversale ou une armature reprend les efforts de traction transversaux sous la colonne, comme l’exige 4.2.1.11.

**Résistance à la compression du mortier, calculée comme pour le béton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Pression admise sous la plaque d’assise : béton ou mortier** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[1.667 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Jusqu’où la plaque d’assise appuie à côté de l’aile et de l’âme, élastiquement** *(par défaut)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 25\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 61.6\,\mathrm{mm}
$$

**Bande sous une aile, longueur** *(par défaut)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

**Bande sous une aile, profondeur** *(par défaut)*

$$
\begin{aligned}
  d_f &= t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 15\,\mathrm{mm} + \min\left[61.6\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] + \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 126.6\,\mathrm{mm}
\end{aligned}
$$

**Bande sous l’âme, largeur** *(par défaut)*

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 9\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 132.2\,\mathrm{mm}
$$

**Bande sous l’âme, longueur entre les bandes des ailes** *(par défaut)*

$$
\begin{aligned}
  l_s &= h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 46.8\,\mathrm{mm}
\end{aligned}
$$

**Aire efficace** *(par défaut)*

$$
\begin{aligned}
  A_{eff} &= 2 \cdot b_f \cdot d_f + b_s \cdot l_s \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 126.6\,\mathrm{mm} + 132.2\,\mathrm{mm} \cdot 46.8\,\mathrm{mm} \\
  &= 82144\,\mathrm{mm}^{2}
\end{aligned}
$$

**Soudure tout autour de la colonne**

$$
\begin{aligned}
  U_w &= 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r \\
  &= 4 \cdot 200\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} - 2 \cdot 9\,\mathrm{mm} - \left(8 - 2 \cdot \pi\right) \cdot 18\,\mathrm{mm} \\
  &= 1151\,\mathrm{mm}
\end{aligned}
$$

**Soudure dans la direction de V : des deux côtés de l’âme**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right) = 2 \cdot \left(200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot 18\,\mathrm{mm}\right) = 268\,\mathrm{mm}
$$

#### Non vérifié

Les tiges d’ancrage : elles tiennent le pied pendant le montage et ne comptent pas ici.

La colonne elle-même, y compris son flambage.

La fondation elle-même : flexion, poinçonnement et l’armature contre la traction transversale sous la plaque d’assise.

Fatigue, séisme et incendie.

### Compression sous la plaque d’assise

#### Compression sous la plaque d’assise – GZT

**Ce que porte l’aire efficace** *(par défaut)*

$$
N_{Rd} = A_{eff} \cdot f_{Rd} = 82144\,\mathrm{mm}^{2} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 1525.1\,\mathrm{kN}
$$

**Compression contre résistance**

$$
N_{Ed} = 1100\,\mathrm{kN} \quad \le \quad N_{Rd} = 1525.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{N,\text{GZT}} = \frac{N_{Rd}}{N_{Ed}} = \frac{1525.1\,\mathrm{kN}}{1100\,\mathrm{kN}} = 1.39 \quad \Rightarrow \quad \text{satisfait}
$$

### Effort tranchant au pied

#### Effort tranchant au pied – GZT

**Frottement sous la plaque d’assise, avec la compression de cette combinaison** *(par défaut)*

$$
V_{Rd} = \mu \cdot N_{Ed} = 0.2 \cdot 1100\,\mathrm{kN} = 220\,\mathrm{kN}
$$

**Effort tranchant contre frottement**

$$
V_{Ed} = 40\,\mathrm{kN} \quad \le \quad V_{Rd} = 220\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{220\,\mathrm{kN}}{40\,\mathrm{kN}} = 5.50 \quad \Rightarrow \quad \text{satisfait}
$$

### Soudures d’angle au pied

#### Soudures d’angle au pied – GZT

**Effort normal par longueur, sur la soudure tout autour** *(par défaut)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w} = \frac{1100\,\mathrm{kN}}{1151\,\mathrm{mm}} = 956\,\mathrm{N}/\mathrm{mm}
$$

**Effort tranchant par longueur, sur les soudures dans sa direction** *(par défaut)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V} = \frac{40\,\mathrm{kN}}{268\,\mathrm{mm}} = 149\,\mathrm{N}/\mathrm{mm}
$$

**Résultante par longueur** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{N,Ed}\right)^{2} + \left(q_{V,Ed}\right)^{2}} = \sqrt{\left(956\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(149\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 967\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{Ed} = 967\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{967\,\mathrm{N}/\mathrm{mm}} = 1.52 \quad \Rightarrow \quad \text{satisfait}
$$

### Plat d’attache : Poutre dans un cadre en acier

### Forces à l’extrémité de la barre

Depuis le système de poutres « Cadre en acier » : L2 au début et L2 à la fin. Pour chaque combinaison de la sécurité structurale, les efforts intérieurs juste à côté du nœud ; chacune est une combinaison de cet assemblage.

> **Hypothèse:** L’articulation de l’assemblage se trouve au nœud du système. Seules comptent les forces de cette barre : ce qui tire ou pousse encore au nœud, une charge, un appareil d’appui ou une autre barre, ne passe pas par cet assemblage.

> **Hypothèse:** V et M sont vus du nœud vers l’intérieur de la barre, le côté de la fibre en traitillé en bas : à la fin de la barre, V change de signe.

**Les forces extrêmes**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| ELU : Charge utile, L2 au début | $88.11$ | $0.00$ |

Ce sont les valeurs extrêmes. Toutes les 8 sont calculées.

**Boulons superposés**

$$
n_1 = 3
$$

**Entraxe vertical des boulons** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance au bord dans la tôle, en haut et en bas** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Distance dans la tôle jusqu’à son extrémité** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Distance dans l’âme jusqu’à l’extrémité de la poutre** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_T = 40\,\mathrm{mm}
$$

**Épaisseur du plat d’attache**

$$
t = 10\,\mathrm{mm}
$$

**Jeu entre la poutre et l’élément de construction porteur**

$$
g = 10\,\mathrm{mm}
$$

**Épaisseur de la soudure d’angle, de chaque côté de la tôle**

$$
a = 6\,\mathrm{mm}
$$

**Résistance à la traction du métal d’apport** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

IPE 300 sur HEA 200, aile de la colonne : un plat d’attache avec 3 boulons M20 8.8, en simple cisaillement.

**Hauteur de la tôle**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Bras de levier entre la soudure et les boulons** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T = 10\,\mathrm{mm} + 40\,\mathrm{mm} = 50\,\mathrm{mm}
$$

> **Hypothèse:** L’articulation peut se trouver à la soudure ou dans les boulons : les deux reprennent V · z, chacun pour soi.

#### Non vérifié

La colonne elle-même, y compris son moment dû à l’assemblage à côté de son axe.

Le décalage entre le milieu de l’âme et le milieu de la tôle.

Le flambage de la tôle en compression.

Le déversement de la poutre : la tôle ne la tient que là où elle se trouve.

Fatigue, séisme et incendie.

> **Remarque:** La soudure est plus faible que la tôle : ce n’est qu’à partir de a = 6.9 mm que la tôle plastifie avant elle. Si la poutre tourne fortement, la soudure se rompt en premier.

### Cisaillement des boulons

#### Cisaillement des boulons – ELU : Charge utile, L2 au début

Déterminante parmi 8 combinaisons issues du système de poutres : toutes sont calculées, seule celle-ci est détaillée.

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 36.7\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{88.1\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 29.4\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(36.7\,\mathrm{kN}\right)^{2} + \left(29.4\,\mathrm{kN}\right)^{2}} = 47\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 47\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{47\,\mathrm{kN}} = 2.00 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : ELU : Charge utile, L2 au début (le degré de conformité le plus faible).

### Pression latérale

#### Pression latérale – ELU : Charge utile, L2 au début

Déterminante parmi 8 combinaisons issues du système de poutres : toutes sont calculées, seule celle-ci est détaillée.

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 36.7\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{88.1\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 29.4\,\mathrm{kN}
$$

**Âme de la poutre : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : les deux directions ensemble**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{36.7\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{29.4\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.49
$$

**Plat d’attache : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : les deux directions ensemble**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{36.7\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{29.4\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.373
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{1}{\eta_w} = \frac{1}{0.49} = 2.04 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : ELU : Charge utile, L2 au début (le degré de conformité le plus faible).

### Rupture à travers les trous

#### Rupture à travers les trous – ELU : Charge utile, L2 au début

Déterminante parmi 8 combinaisons issues du système de poutres : toutes sont calculées, seule celle-ci est détaillée.

**Âme de la poutre : Cisaillement à travers la file de trous**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Âme de la poutre : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Âme de la poutre : un bloc s’arrache, sous V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 206\,\mathrm{mm}^{2}
$$

**Âme de la poutre : aire de cisaillement, sans déduction des trous**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Âme de la poutre : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 206\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 307.6\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : Cisaillement à travers la file de trous**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Plat d’attache : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Plat d’attache : un bloc s’arrache, sous V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 290\,\mathrm{mm}^{2}
$$

**Plat d’attache : aire de cisaillement, sans déduction des trous**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Plat d’attache : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 290\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 368.8\,\mathrm{kN}
\end{aligned}
$$

**Plat d’attache : module de résistance sans les trous**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Plat d’attache : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{284.1\,\mathrm{kN}}{88.1\,\mathrm{kN}} = 3.22 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : ELU : Charge utile, L2 au début (le degré de conformité le plus faible).

### Contrainte dans la tôle

#### Contrainte dans la tôle – ELU : Charge utile, L2 au début

Déterminante parmi 8 combinaisons issues du système de poutres : toutes sont calculées, seule celle-ci est détaillée.

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.41\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 66.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{88.1\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 44.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(66.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(44.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 100.9\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 100.9\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{100.9\,\mathrm{N}/\mathrm{mm}^{2}} = 3.35 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : ELU : Charge utile, L2 au début (le degré de conformité le plus faible).

### Soudure d’angle

#### Soudure d’angle – ELU : Charge utile, L2 au début

Déterminante parmi 8 combinaisons issues du système de poutres : toutes sont calculées, seule celle-ci est détaillée.

**Par soudure au point extrême, due à N et M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.41\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 330\,\mathrm{N}/\mathrm{mm}
$$

**Par soudure, due à V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{88.1\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 220\,\mathrm{N}/\mathrm{mm}
$$

**Résultante par longueur** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(330\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(220\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 397\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{Ed} = 397\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Fw,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{397\,\mathrm{N}/\mathrm{mm}} = 3.70 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : ELU : Charge utile, L2 au début (le degré de conformité le plus faible).

### Barre sur un gousset : Contreventement sur un gousset

**Boulons en file**

$$
n = 3
$$

**Entraxe des boulons le long de la barre** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance au bord, à l’extrémité de la barre** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Distance dans la tôle jusqu’à son extrémité** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_K = 40\,\mathrm{mm}
$$

**Du dos de la cornière aux boulons**

$$
w = 45\,\mathrm{mm}
$$

**Épaisseur du gousset**

$$
t = 10\,\mathrm{mm}
$$

**Largeur de la tôle à son extrémité, perpendiculairement à la barre**

$$
b_K = 120\,\mathrm{mm}
$$

**Inclinaison entre la barre et la soudure**

$$
\alpha = 45{}^{\circ}
$$

**De la soudure à l’extrémité de la barre, sur la ligne de système**

$$
g = 60\,\mathrm{mm}
$$

**Longueur de la soudure**

$$
l_K = 260\,\mathrm{mm}
$$

**De la ligne de système au milieu de la soudure, le long de la soudure**

$$
e_N = 0\,\mathrm{mm}
$$

**Épaisseur de la soudure d’angle, de chaque côté de la tôle**

$$
a = 4\,\mathrm{mm}
$$

**Résistance à la traction du métal d’apport** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

L 80 x 80 x 8 sur un gousset de 10 mm, avec 3 boulons M20 8.8 en file, en simple cisaillement.

**Du dos de la cornière à son axe de gravité**

$$
e_s = 22.6\,\mathrm{mm}
$$

**Distance des boulons à l’axe de gravité**

$$
e_r = \left|w - e_s\right| = \left|45\,\mathrm{mm} - 22.6\,\mathrm{mm}\right| = 22.4\,\mathrm{mm}
$$

**Largeur qui porte dans le gousset au droit du boulon le plus en arrière** *(par défaut)*

$$
\begin{aligned}
  b_{eff} &= 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right) \\
  &= 2 \cdot \min\left(\left(3 - 1\right) \cdot 60\,\mathrm{mm} \cdot \tan 30^{\circ};\ 69\,\mathrm{mm}\right) \\
  &= 138\,\mathrm{mm}
\end{aligned}
$$

> **Hypothèse:** La force de la barre passe par son axe de gravité. Les boulons sont à côté et portent en plus le moment N · e\_r.

> **Hypothèse:** Dans le gousset, la force se diffuse à 30° depuis le boulon le plus en avant, au plus jusqu’au bord le plus proche ; c est la distance jusque-là.

> **Hypothèse:** À la soudure, N se décompose selon l’angle α : N · sin α perpendiculairement, N · cos α le long. Si son milieu est à côté de la ligne de système, le moment N · sin α · e\_N s’y ajoute.

#### Non vérifié

La membrure ou la colonne à la soudure.

Le flambage de la barre.

Le flambage de la tôle en compression.

S’il y a de la place pour la clé à côté du congé de la cornière.

Fatigue, séisme et incendie.

### Cisaillement des boulons

#### Cisaillement des boulons – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{130\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 43.3\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 24.3\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(43.3\,\mathrm{kN}\right)^{2} + \left(24.3\,\mathrm{kN}\right)^{2}} = 49.7\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 49.7\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{49.7\,\mathrm{kN}} = 1.89 \quad \Rightarrow \quad \text{satisfait}
$$

### Pression latérale

#### Pression latérale – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{130\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 43.3\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 24.3\,\mathrm{kN}
$$

**Cornière : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,x} &= 0.85 \cdot \frac{e_{1,s,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Cornière : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{e_{1,s,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{35\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 88.3\,\mathrm{kN}
\end{aligned}
$$

**Cornière : les deux directions ensemble**

$$
\eta_s = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,s,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,s,z}}\right)^{2}} = \sqrt{\left(\frac{43.3\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{24.3\,\mathrm{kN}}{88.3\,\mathrm{kN}}\right)^{2}} = 0.51
$$

**Gousset : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Gousset : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,p,z} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Gousset : les deux directions ensemble**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{43.3\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{24.3\,\mathrm{kN}}{195.8\,\mathrm{kN}}\right)^{2}} = 0.365
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_s} = \frac{1}{0.51} = 1.96 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

#### Rupture à travers les trous – GZT

**Cornière : la section entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}} = \frac{1227\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 414.8\,\mathrm{kN}
$$

**Cornière : Rupture à travers le boulon le plus en avant**

$$
\begin{aligned}
  A_{t,s,net} &= \left(l_{t,s,net} - n_{t,s,net} \cdot d_0\right) \cdot t_s \\
  &= \left(153.3\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} \\
  &= 1051\,\mathrm{mm}^{2}
\end{aligned}
$$

**Cornière : Rupture à travers le boulon le plus en avant** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,s,net} = \frac{0.9 \cdot f_u \cdot A_{t,s,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1051\,\mathrm{mm}^{2}}{1.25} = 385.8\,\mathrm{kN}
$$

**Cornière : un bloc s’arrache du côté**

$$
A_{t,s,b} = \left(l_{t,s,b} - n_{t,s,b} \cdot d_0\right) \cdot t_s = \left(35\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 192\,\mathrm{mm}^{2}
$$

**Cornière : aire de cisaillement, sans déduction des trous**

$$
A_{v,s,b} = l_{v,s,b} \cdot t_s = 160\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1280\,\mathrm{mm}^{2}
$$

**Cornière : un bloc s’arrache du côté** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,s,b} &= \frac{0.9 \cdot f_u \cdot A_{t,s,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,s,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 192\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1280\,\mathrm{mm}^{2}}{1.25} \\
  &= 280.4\,\mathrm{kN}
\end{aligned}
$$

**Gousset : Rupture à travers le boulon le plus en arrière**

$$
\begin{aligned}
  A_{t,p,net} &= \left(l_{t,p,net} - n_{t,p,net} \cdot d_0\right) \cdot t_p \\
  &= \left(138\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} \\
  &= 1160\,\mathrm{mm}^{2}
\end{aligned}
$$

**Gousset : Rupture à travers le boulon le plus en arrière** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,p,net} = \frac{0.9 \cdot f_u \cdot A_{t,p,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1160\,\mathrm{mm}^{2}}{1.25} = 426.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{R_{Rd,s,b}}{N_{Ed}} = \frac{280.4\,\mathrm{kN}}{130\,\mathrm{kN}} = 2.16 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

#### Contrainte dans la tôle – GZT

##### Dans la bande derrière les boulons

**Contrainte normale maximale dans la tôle**

$$
\begin{aligned}
  \sigma_{Ed} &= \frac{N_{Ed}}{t \cdot b_{eff}} + \frac{6 \cdot M_{Ed}}{t \cdot \left(b_{eff}\right)^{2}} \\
  &= \frac{130\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 138\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(138\,\mathrm{mm}\right)^{2}} \\
  &= 94.2\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot b_{eff}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 138\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(94.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 94.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 94.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### À la soudure

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot l_K} + \frac{6 \cdot M_{Ed}}{t \cdot \left(l_K\right)^{2}} = \frac{91.9\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 260\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(260\,\mathrm{mm}\right)^{2}} = 35.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot l_K} = \frac{91.9\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 260\,\mathrm{mm}} = 35.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(35.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(35.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 70.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 70.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{94.2\,\mathrm{N}/\mathrm{mm}^{2}} = 3.59 \quad \Rightarrow \quad \text{satisfait}
$$

### Soudure d’angle

#### Soudure d’angle – GZT

**Par soudure au point extrême, due à N et M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{91.9\,\mathrm{kN}}{2 \cdot 260\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{2 \cdot \left(260\,\mathrm{mm}\right)^{2}} = 177\,\mathrm{N}/\mathrm{mm}
$$

**Par soudure, due à V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{91.9\,\mathrm{kN}}{2 \cdot 260\,\mathrm{mm}} = 177\,\mathrm{N}/\mathrm{mm}
$$

**Résultante par longueur** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(177\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(177\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 250\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{Ed} = 250\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{250\,\mathrm{N}/\mathrm{mm}} = 3.92 \quad \Rightarrow \quad \text{satisfait}
$$

### Courte platine d’about : Poutre avec platine d’about

**Boulons superposés, par côté de l’âme**

$$
n_1 = 3
$$

**Distance entre les deux files verticales, perpendiculairement à l’âme**

$$
w = 110\,\mathrm{mm}
$$

**Entraxe vertical des boulons** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance au bord dans la platine d’about, en haut et en bas** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Distance au bord dans la platine d’about, sur le côté** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Épaisseur de la platine d’about**

$$
t = 10\,\mathrm{mm}
$$

**Épaisseur de la soudure d’angle, de chaque côté de l’âme**

$$
a = 4\,\mathrm{mm}
$$

**Résistance à la traction du métal d’apport** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

IPE 300 sur HEA 200, aile de la colonne : une courte platine d’about avec 2 × 3 boulons M20 8.8, en simple cisaillement.

**Hauteur de la platine d’about**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Largeur de la plaque d’assise**

$$
b_p = w + 2 \cdot e_2 = 110\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 190\,\mathrm{mm}
$$

**De l’âme aux boulons d’un côté**

$$
b_a = \frac{w - t_w}{2} = \frac{110\,\mathrm{mm} - 7.1\,\mathrm{mm}}{2} = 51.5\,\mathrm{mm}
$$

> **Hypothèse:** La platine d’about n’est soudée qu’à l’âme et fléchit quand la poutre tourne : l’articulation se trouve à son endroit. V se répartit uniformément sur tous les boulons.

> **Hypothèse:** Chaque moitié de la platine d’about porte V/2 de l’âme à ses boulons, avec le moment V/2 · b\_a dans son plan.

#### Non vérifié

La colonne elle-même, y compris son moment dû à l’assemblage à côté de son axe.

Le déversement de la poutre : la platine d’about ne la tient que là où elle se trouve.

Fatigue, séisme et incendie.

> **Remarque:** La soudure est plus faible que l’âme : ce n’est qu’à partir de a = 4.9 mm que l’âme plastifie avant elle. Si la poutre tourne fortement, la soudure se rompt en premier.

### Cisaillement des boulons

#### Cisaillement des boulons – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{kN}\right)^{2} + \left(25\,\mathrm{kN}\right)^{2}} = 25\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 25\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{25\,\mathrm{kN}} = 3.76 \quad \Rightarrow \quad \text{satisfait}
$$

### Pression latérale

#### Pression latérale – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Platine d’about : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Platine d’about : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Aile de la colonne : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,s,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Aile de la colonne : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{p_{1,s,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 154.5\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,z}}{F_{z,Ed}} = \frac{126.1\,\mathrm{kN}}{25\,\mathrm{kN}} = 5.04 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

#### Rupture à travers les trous – GZT

**Platine d’about : Cisaillement à travers les deux files de trous**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(400\,\mathrm{mm} - 6 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 2680\,\mathrm{mm}^{2}
$$

**Platine d’about : Cisaillement à travers les deux files de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2680\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 568.2\,\mathrm{kN}
$$

**Platine d’about : un bloc s’arrache des deux côtés, sous V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(80\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 580\,\mathrm{mm}^{2}
$$

**Platine d’about : aire de cisaillement, sans déduction des trous**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 320\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 3200\,\mathrm{mm}^{2}
$$

**Platine d’about : un bloc s’arrache des deux côtés, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 580\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3200\,\mathrm{mm}^{2}}{1.25} \\
  &= 737.7\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{568.2\,\mathrm{kN}}{150\,\mathrm{kN}} = 3.79 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

#### Contrainte dans la tôle – GZT

##### Dans la platine d’about à côté de l’âme

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 3.86\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 57.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(57.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 87\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 87\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Dans l’âme de la poutre à côté de la soudure

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{7.1\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{7.1\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{150\,\mathrm{kN}}{7.1\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 105.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(105.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 183\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 183\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{183\,\mathrm{N}/\mathrm{mm}^{2}} = 1.85 \quad \Rightarrow \quad \text{satisfait}
$$

### Soudure d’angle

#### Soudure d’angle – GZT

**Par soudure au point extrême, due à N et M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 0\,\mathrm{N}/\mathrm{mm}
$$

**Par soudure, due à V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{150\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Résultante par longueur** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(375\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{Ed} = 375\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{375\,\mathrm{N}/\mathrm{mm}} = 2.61 \quad \Rightarrow \quad \text{satisfait}
$$

### Attache par cornières : Poutre sur deux cornières

**Boulons l’un au-dessus de l’autre, dans chaque côté**

$$
n_1 = 3
$$

**Entraxe vertical des boulons** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance au bord dans la cornière en haut et en bas** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Du dos de la cornière aux boulons dans l’âme de la poutre**

$$
w_1 = 55\,\mathrm{mm}
$$

**Du dos de la cornière aux boulons sur l’élément de construction porteur**

$$
w_2 = 55\,\mathrm{mm}
$$

**Jeu entre la poutre et l’élément de construction porteur**

$$
g = 10\,\mathrm{mm}
$$

#### Forme

IPE 300 sur HEA 200, aile de la colonne : deux cornières L 100 x 100 x 10, 3 boulons M20 8.8 par côté, en double cisaillement sur l’âme de la poutre.

**Longueur des cornières**

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Distance au bord dans l’âme de la poutre, jusqu’à son extrémité**

$$
e_T = w_1 - g = 55\,\mathrm{mm} - 10\,\mathrm{mm} = 45\,\mathrm{mm}
$$

**Distance au bord dans le côté sur l’âme de la poutre**

$$
e_S = b_1 - w_1 = 100\,\mathrm{mm} - 55\,\mathrm{mm} = 45\,\mathrm{mm}
$$

**Distance au bord dans le côté sur l’élément de construction porteur**

$$
e_A = b_2 - w_2 = 100\,\mathrm{mm} - 55\,\mathrm{mm} = 45\,\mathrm{mm}
$$

> **Hypothèse:** Les côtés sur l’élément de construction porteur se plient quand la poutre tourne : l’articulation se trouve à leur niveau. Les boulons sur l’âme de la poutre portent en plus le moment V · w\_1.

> **Hypothèse:** Chaque cornière porte V/2. Ses boulons sur l’élément de construction porteur reçoivent en plus le moment V/2 · w\_2 dans le plan du côté et le portent seuls.

#### Non vérifié

La colonne elle-même, y compris son moment dû à l’assemblage à côté de son axe.

Si les boulons des deux côtés et la clé passent sans se gêner.

Le flambage des côtés sous compression.

Déversement de la poutre : les cornières ne la tiennent que là où elles se trouvent.

Fatigue, séisme et incendie.

### Cisaillement des boulons

#### Cisaillement des boulons – GZT

##### Dans les boulons sur l’âme de la poutre

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 68.8\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 50\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(68.8\,\mathrm{kN}\right)^{2} + \left(50\,\mathrm{kN}\right)^{2}} = 85\,\mathrm{kN}
$$

**Force par plan de cisaillement**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{85\,\mathrm{kN}}{2} = 42.5\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed,1} = 42.5\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### Dans les boulons d’une cornière sur l’élément de construction porteur

**Part horizontale, due à M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 34.4\,\mathrm{kN}
$$

**Part verticale, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{75\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(34.4\,\mathrm{kN}\right)^{2} + \left(25\,\mathrm{kN}\right)^{2}} = 42.5\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 42.5\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed,1}} = \frac{94.1\,\mathrm{kN}}{42.5\,\mathrm{kN}} = 2.21 \quad \Rightarrow \quad \text{satisfait}
$$

### Pression latérale

#### Pression latérale – GZT

##### Dans les boulons sur l’âme de la poutre

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 68.8\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 50\,\mathrm{kN}
$$

**Âme de la poutre : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 100.7\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : les deux directions ensemble**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{68.8\,\mathrm{kN}}{100.7\,\mathrm{kN}}\right)^{2} + \left(\frac{50\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.821
$$

**Cornière sur l’âme de la poutre : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 141.9\,\mathrm{kN}
\end{aligned}
$$

**Cornière sur l’âme de la poutre : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Cornière sur l’âme de la poutre : force dans l’un des 2**

$$
F_{x,Ed,p} = \frac{F_{x,Ed}}{m} = \frac{68.8\,\mathrm{kN}}{2} = 34.4\,\mathrm{kN}
$$

**Cornière sur l’âme de la poutre : force dans l’un des 2**

$$
F_{z,Ed,p} = \frac{F_{z,Ed}}{m} = \frac{50\,\mathrm{kN}}{2} = 25\,\mathrm{kN}
$$

**Cornière sur l’âme de la poutre : les deux directions ensemble**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed,p}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed,p}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{141.9\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.313
$$

##### Dans les boulons d’une cornière sur l’élément de construction porteur

**Part horizontale, due à M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 34.4\,\mathrm{kN}
$$

**Part verticale, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{75\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Cornière sur l’élément de construction porteur : pression latérale horizontale** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,a,x} &= 0.85 \cdot \frac{e_{1,a,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_a \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 141.9\,\mathrm{kN}
\end{aligned}
$$

**Cornière sur l’élément de construction porteur : pression latérale verticale** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,a,z} &= 0.85 \cdot \frac{e_{1,a,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_a \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Cornière sur l’élément de construction porteur : les deux directions ensemble**

$$
\eta_a = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,a,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,a,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{141.9\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.313
$$

**Aile de la colonne : pression latérale horizontale** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,s,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Aile de la colonne : pression latérale verticale** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{p_{1,s,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 154.5\,\mathrm{kN}
\end{aligned}
$$

**Aile de la colonne : les deux directions ensemble**

$$
\eta_s = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,s,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,s,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{195.8\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{154.5\,\mathrm{kN}}\right)^{2}} = 0.239
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.821} = 1.22 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

#### Rupture à travers les trous – GZT

##### Dans les boulons sur l’âme de la poutre

**Âme de la poutre : Cisaillement à travers la file de trous**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Âme de la poutre : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Âme de la poutre : un bloc s’arrache, sous V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 241\,\mathrm{mm}^{2}
$$

**Âme de la poutre : aire de cisaillement, sans déduction des trous**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Âme de la poutre : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 320.7\,\mathrm{kN}
\end{aligned}
$$

**Cornière sur l’âme de la poutre : force dans l’un des 2**

$$
F_{V,Ed,p} = \frac{V_{Ed}}{m} = \frac{150\,\mathrm{kN}}{2} = 75\,\mathrm{kN}
$$

**Cornière sur l’âme de la poutre : Cisaillement à travers la file de trous**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Cornière sur l’âme de la poutre : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Cornière sur l’âme de la poutre : un bloc s’arrache, sous V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 340\,\mathrm{mm}^{2}
$$

**Cornière sur l’âme de la poutre : aire de cisaillement, sans déduction des trous**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Cornière sur l’âme de la poutre : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 340\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.2\,\mathrm{kN}
\end{aligned}
$$

**Cornière sur l’âme de la poutre : module de résistance sans les trous, les 2 ensemble**

$$
W_{net} = 101.1\,\mathrm{cm}^{3}
$$

**Cornière sur l’âme de la poutre : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 101.1\,\mathrm{cm}^{3}}{1.25} = 37.13\,\mathrm{kNm}
$$

##### Dans les boulons d’une cornière sur l’élément de construction porteur

**Cornière sur l’élément de construction porteur : Cisaillement à travers la file de trous**

$$
A_{v,a,v} = \left(l_{v,a,v} - n_{v,a,v} \cdot d_0\right) \cdot t_a = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Cornière sur l’élément de construction porteur : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,a,v} = \frac{0.9 \cdot f_u \cdot A_{v,a,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Cornière sur l’élément de construction porteur : un bloc s’arrache, sous V**

$$
A_{t,a,b} = \left(l_{t,a,b} - n_{t,a,b} \cdot d_0\right) \cdot t_a = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 340\,\mathrm{mm}^{2}
$$

**Cornière sur l’élément de construction porteur : aire de cisaillement, sans déduction des trous**

$$
A_{v,a,b} = l_{v,a,b} \cdot t_a = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Cornière sur l’élément de construction porteur : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,a,b} &= \frac{0.9 \cdot f_u \cdot A_{t,a,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,a,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 340\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.2\,\mathrm{kN}
\end{aligned}
$$

**Cornière sur l’élément de construction porteur : module de résistance sans les trous**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Cornière sur l’élément de construction porteur : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,w,v}}{V_{Ed}} = \frac{320\,\mathrm{kN}}{150\,\mathrm{kN}} = 2.13 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

#### Contrainte dans la tôle – GZT

##### Dans le côté sur l’âme de la poutre

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_W} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_W\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.12\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 61.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_W} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(61.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 89.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Dans le côté sur l’élément de construction porteur

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_W} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_W\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.12\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 61.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_W} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(61.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 89.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{89.7\,\mathrm{N}/\mathrm{mm}^{2}} = 3.77 \quad \Rightarrow \quad \text{satisfait}
$$

### Tôles extérieures : Barre tendue entre deux tôles

**Rangées superposées**

$$
n_1 = 2
$$

**L’une derrière l’autre, parallèlement au fil**

$$
n_2 = 3
$$

**Entraxe entre elles, parallèlement au fil** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_1 = 115\,\mathrm{mm}
$$

**Entraxe des rangées perpendiculairement au fil** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_2 = 65\,\mathrm{mm}
$$

**Des premières broches au bois de bout** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_3 = 115\,\mathrm{mm}
$$

**Largeur du bois**

$$
b = 120\,\mathrm{mm}
$$

**Hauteur du bois**

$$
h = 200\,\mathrm{mm}
$$

**De l’articulation au bois de bout**

$$
u = 20\,\mathrm{mm}
$$

**Épaisseur d’une tôle**

$$
t = 8\,\mathrm{mm}
$$

**Distance dans la tôle jusqu’à son extrémité**

$$
e_x = 40\,\mathrm{mm}
$$

**Distance au bord dans la tôle, en haut et en bas**

$$
e_z = 40\,\mathrm{mm}
$$

**Diamètre des tiges**

$$
d = 16\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

**Résistance à la traction des boulons** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

GL24h, 120 × 200 mm, entre deux tôles de 8 mm, avec 6 boulons M16 4.6.

Au déplacement s’ajoute le jeu initial, de la moitié à la totalité du jeu du trou (SIA 265:2012, 6.3.1.4).

**Bras de levier entre l’articulation et les tiges** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 20\,\mathrm{mm} + 115\,\mathrm{mm} + \frac{\left(3 - 1\right) \cdot 115\,\mathrm{mm}}{2} = 250\,\mathrm{mm}
$$

> **Hypothèse:** Le bois et les tôles sont percés ensemble, le trou est partout 1 mm plus grand que le boulon (SIA 265:2012, 6.3.1.1), et la tige lisse se trouve dans les plans de cisaillement.

**Module de déplacement par tige et par joint, parallèlement au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
\begin{aligned}
  K_{ser,1} &= 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 6 \cdot \sqrt{380} \cdot \left(16\right)^{1.7} \\
  &= 13033\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**De tout l’assemblage, avec l’humidité du bois – pour un ressort dans le système de poutres** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 6 \cdot 2 \cdot 13033\,\mathrm{N}/\mathrm{mm} = 156.4\,\mathrm{MN}/\mathrm{m}
$$

#### Non vérifié

Comment les tôles sont fixées de l’autre côté.

Le flambage des tôles en compression.

Le bois à côté de l’assemblage, y compris son flambage et son déversement.

Dans un treillis calculé avec des articulations, la réduction pour la flexion des barres (SIA 265:2012, 5.3.6.2.2).

Fatigue, séisme et incendie.

### Boulons dans le bois

#### Boulons dans le bois – GZT

**Part le long de la barre, due à N et M** *(par défaut)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{80\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 13.3\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(par défaut)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force de la tige la plus sollicitée**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(13.3\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 13.33\,\mathrm{kN}
$$

**Portance locale parallèlement au fil, prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(16\right)^{2.6} \\
  &= 162141\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**À partir de cette épaisseur, le bois porte pleinement** *(SIA 265:2012, tableau 42, (128))*

$$
\begin{aligned}
  t_{2,2} &= 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.78 \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 63.9\,\mathrm{mm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Valeur auxiliaire par plan de cisaillement** *(SIA 265:2012, tableau 42, (128))*

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = \sqrt{2} \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{63.9\,\mathrm{mm}}\right) = 1.414
$$

**Deux plans de cisaillement** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_\beta = 2 \cdot 1.414 = 2.828
$$

**Plusieurs l’une derrière l’autre portent chacune moins** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 3^{-0.1} \cdot \sqrt[4]{\frac{115\,\mathrm{mm}}{10 \cdot 16\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.825
\end{aligned}
$$

**Résistance d’une tige, tous les joints ensemble** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.825 \cdot 2.828 \cdot \sqrt{162141\,\mathrm{Nmm} \cdot 26.17\,\mathrm{N}/\mathrm{mm}^{2} \cdot 16\,\mathrm{mm}} \\
  &= 14.04\,\mathrm{kN}
\end{aligned}
$$

**Force contre résistance d’une tige**

$$
F_{Ed} = 13.33\,\mathrm{kN} \quad \le \quad R_d = 14.04\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{14.04\,\mathrm{kN}}{13.33\,\mathrm{kN}} = 1.05 \quad \Rightarrow \quad \text{satisfait}
$$

### Bois dans l’assemblage

#### Bois dans l’assemblage – GZT

**Section nette, sans les trous** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 120\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 19920\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19920\,\mathrm{mm}^{2} = 239\,\mathrm{kN}
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 69.1\,\mathrm{kN}
\end{aligned}
$$

**Ou sur ses deux flancs en cisaillement, jusqu’au bois de bout** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 119.2\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{119.2\,\mathrm{kN}}{80\,\mathrm{kN}} = 1.49 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

Pas d’action → pas de vérification.

### Pression latérale

Toutes les forces ici valent pour la tôle la plus sollicitée : elle reçoit 50 % du total.

#### Pression latérale – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{40\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 6.7\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Tôle : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{17\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 16\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 104.4\,\mathrm{kN}
\end{aligned}
$$

**Tôle : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{17\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 16\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 104.4\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{104.4\,\mathrm{kN}}{6.7\,\mathrm{kN}} = 15.67 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

Toutes les forces ici valent pour la tôle la plus sollicitée : elle reçoit 50 % du total.

#### Rupture à travers les trous – GZT

**Tôle : un bloc s’arrache, sous traction**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(65\,\mathrm{mm} - 1 \cdot 17\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 384\,\mathrm{mm}^{2}
$$

**Tôle : aire de cisaillement, sans déduction des trous**

$$
A_{v,p,N} = l_{v,p,N} \cdot t_p = 540\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 4320\,\mathrm{mm}^{2}
$$

**Tôle : un bloc s’arrache, sous traction** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 384\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4320\,\mathrm{mm}^{2}}{1.25} \\
  &= 849.3\,\mathrm{kN}
\end{aligned}
$$

**Tôle : aire sans les trous**

$$
A_{net} = 888\,\mathrm{mm}^{2}
$$

**Tôle : traction dans la file de trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 888\,\mathrm{mm}^{2}}{1.25} = 326.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{326.1\,\mathrm{kN}}{40\,\mathrm{kN}} = 8.15 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

Toutes les forces ici valent pour la tôle la plus sollicitée : elle reçoit 50 % du total.

#### Contrainte dans la tôle – GZT

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{40\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 145\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{8\,\mathrm{mm} \cdot \left(145\,\mathrm{mm}\right)^{2}} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{0\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 145\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(34.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 34.5\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{34.5\,\mathrm{N}/\mathrm{mm}^{2}} = 9.80 \quad \Rightarrow \quad \text{satisfait}
$$

### Aboutage à couvre-joints : Barre tendue avec couvre-joints

**Rangées superposées**

$$
n_1 = 2
$$

**L’une derrière l’autre, parallèlement au fil**

$$
n_2 = 3
$$

**Entraxe entre elles, parallèlement au fil** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_1 = 115\,\mathrm{mm}
$$

**Entraxe des rangées perpendiculairement au fil** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_2 = 65\,\mathrm{mm}
$$

**Des premières broches au bois de bout** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_3 = 115\,\mathrm{mm}
$$

**Largeur du bois**

$$
b = 120\,\mathrm{mm}
$$

**Hauteur du bois**

$$
h = 200\,\mathrm{mm}
$$

**Du milieu de l’aboutage au bois de bout**

$$
u = 0\,\mathrm{mm}
$$

**Épaisseur d’un couvre-joint**

$$
t_L = 80\,\mathrm{mm}
$$

**Diamètre des tiges**

$$
d = 16\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

**Résistance à la traction des boulons** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

GL24h, 120 × 200 mm, entre deux couvre-joints en GL24h de 80 mm, de chaque côté de l’aboutage avec 6 boulons M16 4.6.

Au déplacement s’ajoute le jeu initial, de la moitié à la totalité du jeu du trou (SIA 265:2012, 6.3.1.4).

**Bras de levier du milieu de l’aboutage aux boulons** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 0\,\mathrm{mm} + 115\,\mathrm{mm} + \frac{\left(3 - 1\right) \cdot 115\,\mathrm{mm}}{2} = 230\,\mathrm{mm}
$$

> **Hypothèse:** Barre et couvre-joints sont percés ensemble, 1 mm de plus que le boulon (SIA 265:2012, 6.3.1.1). La tige lisse se trouve aux interfaces, avec une rondelle sous la tête et sous l’écrou. Que les barres s’appuient l’une contre l’autre ne compte pas.

**Module de déplacement par tige et par joint, parallèlement au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
\begin{aligned}
  K_{ser,1} &= 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 3 \cdot \sqrt{380} \cdot \left(16\right)^{1.7} \\
  &= 6517\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**D’un côté, avec l’humidité du bois – l’aboutage entier est deux fois moins rigide** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 6 \cdot 2 \cdot 6517\,\mathrm{N}/\mathrm{mm} = 78.2\,\mathrm{MN}/\mathrm{m}
$$

#### Non vérifié

Le flambage des couvre-joints en compression.

Le bois à côté de l’assemblage, y compris son flambage et son déversement.

Dans un treillis calculé avec des articulations, la réduction pour la flexion des barres (SIA 265:2012, 5.3.6.2.2).

Fatigue, séisme et incendie.

### Boulons dans le bois

#### Boulons dans le bois – GZT

**Part le long de la barre, due à N et M** *(par défaut)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 10\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(par défaut)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force de la tige la plus sollicitée**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(10\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 10\,\mathrm{kN}
$$

Un couvre-joint

**Portance locale parallèlement au fil, prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,1,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

La barre

**Portance locale parallèlement au fil, prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,2,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(16\right)^{2.6} \\
  &= 162141\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Bois central sur bois latéral** *(SIA 265:2012, tableau 41, (120))*

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}} = \frac{26.17\,\mathrm{N}/\mathrm{mm}^{2}}{26.17\,\mathrm{N}/\mathrm{mm}^{2}} = 1
$$

**Valeur auxiliaire lorsque les deux bois sont assez épais** *(SIA 265:2012, tableau 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}} = \sqrt{\frac{4 \cdot 1}{1 + 1}} = 1.414
$$

**À partir de cette épaisseur, le bois latéral porte pleinement** *(SIA 265:2012, tableau 41, (120))*

$$
\begin{aligned}
  t_{1,2} &= 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\sqrt{\frac{1}{1 + 1}} + 1\right) \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 77.3\,\mathrm{mm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Le bois latéral est assez épais** *(SIA 265:2012, tableau 41, (120))*

$$
k_{\beta,1} = 1.414
$$

**À partir de cette épaisseur, le bois central porte pleinement** *(SIA 265:2012, tableau 41, (121))*

$$
\begin{aligned}
  t_{2,2} &= \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= \frac{2.52}{\sqrt{1 + 1}} \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 64\,\mathrm{mm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Valeur auxiliaire par joint au bois central** *(SIA 265:2012, tableau 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 1.414 \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{64\,\mathrm{mm}}\right) = 1.414
$$

**Deux plans de cisaillement, chacun avec la plus petite valeur auxiliaire** *(SIA 265:2012, annexe A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right) = 2 \cdot \min\left(1.414;\ 1.414\right) = 2.828
$$

**Plusieurs l’une derrière l’autre portent chacune moins** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 3^{-0.1} \cdot \sqrt[4]{\frac{115\,\mathrm{mm}}{10 \cdot 16\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.825
\end{aligned}
$$

**Résistance d’une tige, tous les joints ensemble** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,1,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.825 \cdot 2.828 \cdot \sqrt{162141\,\mathrm{Nmm} \cdot 26.17\,\mathrm{N}/\mathrm{mm}^{2} \cdot 16\,\mathrm{mm}} \\
  &= 14.04\,\mathrm{kN}
\end{aligned}
$$

**Force contre résistance d’une tige**

$$
F_{Ed} = 10\,\mathrm{kN} \quad \le \quad R_d = 14.04\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{14.04\,\mathrm{kN}}{10\,\mathrm{kN}} = 1.40 \quad \Rightarrow \quad \text{satisfait}
$$

### Bois dans l’assemblage

#### Bois dans l’assemblage – GZT

##### Un couvre-joint

**Section nette, sans les trous** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 80\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 13280\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 13280\,\mathrm{mm}^{2} = 159.4\,\mathrm{kN}
$$

**La force agit à l’interface : cela fléchit le bois latéralement** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 30\,\mathrm{kN} \cdot \frac{80\,\mathrm{mm}}{2} = 1.2\,\mathrm{kNm}
$$

**Résistance à la flexion latérale de la section nette** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{80\,\mathrm{mm} \cdot 13280\,\mathrm{mm}^{2}}{6} = 2.83\,\mathrm{kNm}
$$

**Les deux ensemble, linéairement**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{30\,\mathrm{kN}}{159.4\,\mathrm{kN}} + \frac{1.2\,\mathrm{kNm}}{2.83\,\mathrm{kNm}} = 0.612
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 46.1\,\mathrm{kN}
\end{aligned}
$$

**Ou sur ses deux flancs en cisaillement, jusqu’au bois de bout** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 79.5\,\mathrm{kN}
\end{aligned}
$$

##### La barre

**Section nette, sans les trous** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 120\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 19920\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19920\,\mathrm{mm}^{2} = 239\,\mathrm{kN}
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 69.1\,\mathrm{kN}
\end{aligned}
$$

**Ou sur ses deux flancs en cisaillement, jusqu’au bois de bout** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 119.2\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Hn,\text{GZT}} = \frac{1}{\eta_{net}} = \frac{1}{0.612} = 1.63 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

##### Un couvre-joint

##### La barre

Pas d’action → pas de vérification.

### Bois croisés : Moise sur la colonne

**Rangées superposées**

$$
n_1 = 2
$$

**L’une derrière l’autre, parallèlement au fil**

$$
n_2 = 2
$$

**Distance entre eux, le long du fil de la barre** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_1 = 85\,\mathrm{mm}
$$

**Distance entre les rangées, perpendiculairement au fil de la barre** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_2 = 85\,\mathrm{mm}
$$

**Des boulons extrêmes au bois de bout de la barre** *(SIA 265:2012, 6.2.1.2, tableau 20)*

$$
a_3 = 85\,\mathrm{mm}
$$

**Largeur du bois**

$$
b = 60\,\mathrm{mm}
$$

**Hauteur du bois**

$$
h = 200\,\mathrm{mm}
$$

**Largeur du second bois ; s’il y en a deux, celle d’un seul**

$$
b_2 = 120\,\mathrm{mm}
$$

**Hauteur du second bois, perpendiculairement à son fil**

$$
h_2 = 200\,\mathrm{mm}
$$

**Inclinaison entre la barre et le second bois**

$$
\gamma = 90{}^{\circ}
$$

**Diamètre des tiges**

$$
d = 12\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

**Résistance à la traction des boulons** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

Une moise de deux GL24h, 60 × 200 mm chacun, autour de GL24h, 120 × 200 mm, à 90°, avec 4 M12 4.6.

Au déplacement s’ajoute le jeu initial, de la moitié à la totalité du jeu du trou (SIA 265:2012, 6.3.1.4).

V, N et M valent là où les axes se croisent. Le centre des boulons s’y trouve : il n’y a pas de bras de levier.

> **Hypothèse:** Les bois sont percés ensemble, 1 mm de plus que le boulon (SIA 265:2012, 6.3.1.1). La tige lisse se trouve aux interfaces, avec une rondelle sous la tête et sous l’écrou. Le frottement entre les bois ne compte pas.

**Module de déplacement par tige et par joint, parallèlement au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
\begin{aligned}
  K_{ser,1} &= 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 3 \cdot \sqrt{380} \cdot \left(12\right)^{1.7} \\
  &= 3996\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Dans le second bois, la force est oblique ou perpendiculaire au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
\begin{aligned}
  K_{ser,1,\gamma} &= K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right) \\
  &= 3996\,\mathrm{N}/\mathrm{mm} \cdot \left(1 - 0.5 \cdot \frac{90{}^{\circ}}{90^{\circ}}\right) \\
  &= 1998\,\mathrm{N}/\mathrm{mm}
\end{aligned}
$$

**De tout le croisement le long de la barre, avec l’humidité du bois** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1,\gamma} = 1 \cdot 4 \cdot 2 \cdot 1998\,\mathrm{N}/\mathrm{mm} = 16\,\mathrm{MN}/\mathrm{m}
$$

#### Non vérifié

Le second bois sous ses propres forces, affaibli par les trous ; et qu’il se prolonge assez loin des deux côtés.

Le bois à côté de l’assemblage, y compris son flambage et son déversement.

Dans un treillis calculé avec des articulations, la réduction pour la flexion des barres (SIA 265:2012, 5.3.6.2.2).

Fatigue, séisme et incendie.

### Boulons dans le bois

#### Boulons dans le bois – GZT

**Part le long de la barre, due à N et M** *(par défaut)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{0\,\mathrm{kNm} \cdot 42.5\,\mathrm{mm}}{14450\,\mathrm{mm}^{2}} = 5\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(par défaut)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{0\,\mathrm{kNm} \cdot 42.5\,\mathrm{mm}}{14450\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force de la tige la plus sollicitée**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(5\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 5\,\mathrm{kN}
$$

**Direction de la force, tournée vers le haut à partir de la barre**

$$
\varphi = 0{}^{\circ}
$$

**Son inclinaison sur le fil du second bois**

$$
\begin{aligned}
  \alpha_2 &= \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right) \\
  &= \min\left(\left|90{}^{\circ} - 0{}^{\circ}\right|;\ 180^{\circ} - \left|90{}^{\circ} - 0{}^{\circ}\right|\right) \\
  &= 90{}^{\circ}
\end{aligned}
$$

Un bois de la barre

**Portance locale parallèlement au fil, prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,1,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

Le second bois

**Portance locale parallèlement au fil, prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,2,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Perpendiculairement au fil** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,2,90,k} &= \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \\
  &= \frac{27.42}{1.35 + 0.015 \cdot 12} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{h,2,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Obliquement au fil, linéaire entre les deux** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,2,\alpha,k} &= f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}} \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} + \left(17.92\,\mathrm{N}/\mathrm{mm}^{2} - 27.42\,\mathrm{N}/\mathrm{mm}^{2}\right) \cdot \frac{90{}^{\circ}}{90^{\circ}} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(12\right)^{2.6} \\
  &= 76745\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Bois central sur bois latéral** *(SIA 265:2012, tableau 41, (120))*

$$
\beta_f = \frac{f_{h,2,\alpha,k}}{f_{h,1,0,k}} = \frac{17.92\,\mathrm{N}/\mathrm{mm}^{2}}{27.42\,\mathrm{N}/\mathrm{mm}^{2}} = 0.654
$$

**Valeur auxiliaire lorsque les deux bois sont assez épais** *(SIA 265:2012, tableau 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}} = \sqrt{\frac{4 \cdot 0.654}{1 + 0.654}} = 1.257
$$

**À partir de cette épaisseur, le bois latéral porte pleinement** *(SIA 265:2012, tableau 41, (120))*

$$
\begin{aligned}
  t_{1,2} &= 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\sqrt{\frac{0.654}{1 + 0.654}} + 1\right) \cdot \sqrt{\frac{400}{27.42}} \cdot \left(12\right)^{0.8} \\
  &= 57.2\,\mathrm{mm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Le bois latéral est assez épais** *(SIA 265:2012, tableau 41, (120))*

$$
k_{\beta,1} = 1.257
$$

**À partir de cette épaisseur, le bois central porte pleinement** *(SIA 265:2012, tableau 41, (121))*

$$
\begin{aligned}
  t_{2,2} &= \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,\alpha,k}}} \cdot \left(d\right)^{0.8} \\
  &= \frac{2.52}{\sqrt{1 + 0.654}} \cdot \sqrt{\frac{400}{17.92}} \cdot \left(12\right)^{0.8} \\
  &= 67.6\,\mathrm{mm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,\alpha,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Valeur auxiliaire par joint au bois central** *(SIA 265:2012, tableau 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 1.257 \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{67.6\,\mathrm{mm}}\right) = 1.257
$$

**Deux plans de cisaillement, chacun avec la plus petite valeur auxiliaire** *(SIA 265:2012, annexe A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right) = 2 \cdot \min\left(1.257;\ 1.257\right) = 2.515
$$

**Plusieurs l’une derrière l’autre portent chacune moins** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha_1}{90^{\circ}} + \frac{\alpha_1}{90^{\circ}}\right) \\
  &= \min\left(1;\ 2^{-0.1} \cdot \sqrt[4]{\frac{85\,\mathrm{mm}}{10 \cdot 12\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.856
\end{aligned}
$$

**Résistance d’une tige, tous les joints ensemble** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,1,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.856 \cdot 2.515 \cdot \sqrt{76745\,\mathrm{Nmm} \cdot 27.42\,\mathrm{N}/\mathrm{mm}^{2} \cdot 12\,\mathrm{mm}} \\
  &= 7.9\,\mathrm{kN}
\end{aligned}
$$

**Force contre résistance d’une tige**

$$
F_{Ed} = 5\,\mathrm{kN} \quad \le \quad R_d = 7.9\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{7.9\,\mathrm{kN}}{5\,\mathrm{kN}} = 1.58 \quad \Rightarrow \quad \text{satisfait}
$$

### Bois dans l’assemblage

#### Bois dans l’assemblage – GZT

##### Un bois de la barre

**Section nette, sans les trous** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 60\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 13\,\mathrm{mm}\right) = 10440\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 10440\,\mathrm{mm}^{2} = 125.3\,\mathrm{kN}
$$

**La force agit à l’interface : cela fléchit le bois latéralement** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 10\,\mathrm{kN} \cdot \frac{60\,\mathrm{mm}}{2} = 0.3\,\mathrm{kNm}
$$

**Résistance à la flexion latérale de la section nette** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{60\,\mathrm{mm} \cdot 10440\,\mathrm{mm}^{2}}{6} = 1.67\,\mathrm{kNm}
$$

**Les deux ensemble, linéairement**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{10\,\mathrm{kN}}{125.3\,\mathrm{kN}} + \frac{0.3\,\mathrm{kNm}}{1.67\,\mathrm{kNm}} = 0.259
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 60\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(85\,\mathrm{mm} - 13\,\mathrm{mm}\right) \\
  &= 51.8\,\mathrm{kN}
\end{aligned}
$$

**Ou sur ses deux flancs en cisaillement, jusqu’au bois de bout** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 60\,\mathrm{mm} \cdot 170\,\mathrm{mm} \\
  &= 29.4\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Hn,\text{GZT}} = \frac{1}{\eta_{net}} = \frac{1}{0.259} = 3.85 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

##### Un bois de la barre

##### Le second bois

**Du bord sollicité jusqu’à l’élément de fixation le plus éloigné** *(SIA 265:2012, annexe D.2, (140))*

$$
a = 142\,\mathrm{mm}
$$

**Part de la hauteur**

$$
a/h = \frac{a}{h_2} = \frac{142\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.713
$$

> **Hypothèse:** À partir de a/h = 0.7, aucun renforcement contre la traction perpendiculaire au fil n’est nécessaire (selon indication, déduit de l’annexe D.2).

Pas d’action → pas de vérification.

### Colonne sur sablière basse : Colonne sur la sablière basse

**Largeur de la colonne, en travers de la sablière basse**

$$
b = 140\,\mathrm{mm}
$$

**Profondeur de la colonne, le long de la sablière basse**

$$
h = 140\,\mathrm{mm}
$$

**Largeur de la sablière basse**

$$
b_2 = 140\,\mathrm{mm}
$$

**Hauteur de la sablière basse**

$$
h_2 = 140\,\mathrm{mm}
$$

**Débord de la sablière basse à gauche de la colonne**

$$
v_l = 200\,\mathrm{mm}
$$

**Débord de la sablière basse à droite de la colonne**

$$
v_r = 200\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

#### Forme

Colonne 140 × 140 mm en GL24h sur une sablière basse 140 × 140 mm en GL24h. N agit dans l’axe de la colonne.

#### Non vérifié

La colonne elle-même, y compris son flambage.

Ce qui maintient la colonne latéralement, et une force qui la soulève.

Ce qui se trouve sous la sablière basse.

Fatigue, séisme et incendie.

### Compression entre les bois

#### Compression entre les bois – GZT

##### La sablière basse

**Résistance à la compression perpendiculairement au fil, avec un débord des deux côtés** *(SIA 265:2012, tableau 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que porte la surface de contact, comprimée perpendiculairement au fil** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Compression contre résistance**

$$
F_{Ed} = 40\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

##### Le bout de la colonne

**Ce que porte le bout, comprimé le long du fil** *(SIA 265:2012, 6.9.1.1)*

$$
\begin{aligned}
  R_{c,0,d} &= 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K \\
  &= 0.8 \cdot 1 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} \\
  &= 227.4\,\mathrm{kN}
\end{aligned}
$$

**Compression contre résistance**

$$
F_{Ed} = 40\,\mathrm{kN} \quad \le \quad R_{c,0,d} = 227.4\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fc90,\text{GZT}} = \frac{R_{c,90,d}}{F_{Ed}} = \frac{49\,\mathrm{kN}}{40\,\mathrm{kN}} = 1.23 \quad \Rightarrow \quad \text{satisfait}
$$

### Appui de la poutre : Poutre sur la poutre en retombée

**Largeur de la poutre**

$$
b = 140\,\mathrm{mm}
$$

**Hauteur de la poutre**

$$
h = 240\,\mathrm{mm}
$$

**Longueur de l’appui, le long de la poutre**

$$
l = 140\,\mathrm{mm}
$$

**Débord de la poutre au-delà de l’appui**

$$
ü = 0\,\mathrm{mm}
$$

**Largeur de la poutre en retombée, le long de la poutre**

$$
b_2 = 140\,\mathrm{mm}
$$

**Hauteur de la poutre en retombée**

$$
h_2 = 280\,\mathrm{mm}
$$

**Débord de la poutre en retombée d’un côté de la poutre**

$$
v_l = 400\,\mathrm{mm}
$$

**Débord de la poutre en retombée de l’autre côté de la poutre**

$$
v_r = 400\,\mathrm{mm}
$$

**Profondeur du grugeage**

$$
\Delta h = 40\,\mathrm{mm}
$$

**Du bord de l’appui jusqu’au coin du grugeage**

$$
s = 10\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

#### Forme

Poutre 140 × 240 mm en GL24h, posée sur 140 mm sur une poutre en retombée 140 × 280 mm en GL24h. V est toute la force qu’elle transmet ici.

#### Non vérifié

La poutre elle-même, y compris son basculement à l’appui.

La flexion dans le reste de la poutre au coin du grugeage.

Ce qui maintient la poutre latéralement, et une force qui la soulève.

La poutre en retombée elle-même.

Fatigue, séisme et incendie.

### Compression entre les bois

#### Compression entre les bois – GZT

##### La poutre

**Résistance à la compression perpendiculairement au fil, à l’extrémité de la poutre** *(SIA 265:2012, tableau 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que porte la surface de contact, comprimée perpendiculairement au fil** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Compression contre résistance**

$$
F_{Ed} = 20\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

##### La poutre en retombée

**Résistance à la compression perpendiculairement au fil, avec un débord des deux côtés** *(SIA 265:2012, tableau 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que porte la surface de contact, comprimée perpendiculairement au fil** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Compression contre résistance**

$$
F_{Ed} = 20\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fc90,\text{GZT}} = \frac{R_{c,90,d}}{F_{Ed}} = \frac{49\,\mathrm{kN}}{20\,\mathrm{kN}} = 2.45 \quad \Rightarrow \quad \text{satisfait}
$$

### Effort tranchant au grugeage

#### Effort tranchant au grugeage – GZT

**Hauteur qui reste sur l’appui**

$$
h_{ef} = h - \Delta h = 240\,\mathrm{mm} - 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**De la réaction d’appui jusqu’au coin du grugeage**

$$
c = \frac{l}{2} + s = \frac{140\,\mathrm{mm}}{2} + 10\,\mathrm{mm} = 80\,\mathrm{mm}
$$

**Constante de l’essence** *(SIA 265:2012, tableau 12)*

$$
\Delta h_0 = 45\,\mathrm{mm}
$$

**Réduction, car le coin fend le bois perpendiculairement au fil** *(SIA 265:2012, tableau 12, (58))*

$$
\begin{aligned}
  k_{red} &= \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right] \\
  &= \min\left[1;\ \frac{\sqrt{\frac{45\,\mathrm{mm}}{240\,\mathrm{mm}}}}{\sqrt{\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}} + 0.8 \cdot \frac{80\,\mathrm{mm}}{240\,\mathrm{mm}} \cdot \sqrt{\frac{240\,\mathrm{mm}}{200\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}}}\right] \\
  &= 0.77
\end{aligned}
$$

**Effort tranchant que porte le reste de la poutre** *(SIA 265:2012, 5.2.2.1, (57))*

$$
\begin{aligned}
  V_{Rd} &= \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5} \\
  &= \frac{1 \cdot 0.77 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 200\,\mathrm{mm}}{1.5} \\
  &= 25.9\,\mathrm{kN}
\end{aligned}
$$

**Effort tranchant contre résistance au cisaillement**

$$
V_{Ed} = 20\,\mathrm{kN} \quad \le \quad V_{Rd} = 25.9\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv90,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{25.9\,\mathrm{kN}}{20\,\mathrm{kN}} = 1.29 \quad \Rightarrow \quad \text{satisfait}
$$

### Embrèvement : Contrefiche en embrèvement

**Largeur de la contrefiche**

$$
b = 140\,\mathrm{mm}
$$

**Hauteur de la contrefiche, perpendiculairement à son axe**

$$
d = 160\,\mathrm{mm}
$$

**Inclinaison entre contrefiche et membrure**

$$
\beta = 45{}^{\circ}
$$

**Largeur de la membrure**

$$
b_2 = 140\,\mathrm{mm}
$$

**Hauteur de la membrure**

$$
h = 200\,\mathrm{mm}
$$

**Débord de la membrure, de son extrémité à l’entaille**

$$
a_v = 250\,\mathrm{mm}
$$

**Profondeur de l’entaille**

$$
t_v = 40\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

#### Forme

Contrefiche 140 × 160 mm en GL24h, à 45° sur une membrure 140 × 200 mm en GL24h. N est la force dans la contrefiche.

#### Non vérifié

La contrefiche elle-même, y compris son flambage.

La membrure à côté de l’entaille, et ce qui retient la force perpendiculaire à elle : son appui doit se trouver sous le point où les axes se croisent.

Ce qui tient la contrefiche latéralement et l’empêche de se soulever, par exemple un boulon.

Fatigue, séisme et incendie.

### Compression à l’embrèvement

#### Compression à l’embrèvement – GZT

**Inclinaison entre la force et le fil au bout** *(SIA 265:2012, 6.9.2.1, (115))*

$$
\alpha = \frac{\beta}{2} = \frac{45{}^{\circ}}{2} = 22.5{}^{\circ}
$$

**Résistance à la compression oblique au fil, bois sur bois** *(SIA 265:2012, 6.9.1.2, (113))*

$$
\begin{aligned}
  f_{c,\alpha,d} &= \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha} \\
  &= \frac{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2}}{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin^{2} 22.5{}^{\circ} + 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cos^{2} 22.5{}^{\circ}} \\
  &= 6.64\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Ce que porte le bout de l’entaille** *(SIA 265:2012, 6.9.2.1, (115))*

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta} = \frac{1 \cdot 6.64\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 40\,\mathrm{mm}}{\cos 45{}^{\circ}} = 52.6\,\mathrm{kN}
$$

**Résistance à la compression oblique au fil, bois sur bois** *(SIA 265:2012, 6.9.1.2, (113))*

$$
\begin{aligned}
  f_{c,\alpha,d} &= \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \beta + f_{c,90,d} \cdot \cos^{2} \beta} \\
  &= \frac{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2}}{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin^{2} 45{}^{\circ} + 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cos^{2} 45{}^{\circ}} \\
  &= 3.27\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Ce que porte la membrure sous toute la contrefiche** *(SIA 265:2012, 6.9.2.1, (116))*

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d = 1 \cdot 3.27\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 73.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fca,\text{GZT}} = \frac{R_{S,d}}{F_{Ed}} = \frac{52.6\,\mathrm{kN}}{45\,\mathrm{kN}} = 1.17 \quad \Rightarrow \quad \text{satisfait}
$$

### Membrure à l’embrèvement

#### Membrure à l’embrèvement – GZT

**Longueur sur laquelle le débord cède par cisaillement**

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2} = 250\,\mathrm{mm} + 40\,\mathrm{mm} \cdot \tan \frac{45{}^{\circ}}{2} = 267\,\mathrm{mm}
$$

**Force dans la contrefiche à laquelle le débord cède par cisaillement** *(SIA 265:2012, 6.9.2.1, (114))*

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta} = \frac{1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 267\,\mathrm{mm}}{\cos 45{}^{\circ}} = 76\,\mathrm{kN}
$$

**Traction que la contrefiche introduit dans la membrure**

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta = 45\,\mathrm{kN} \cdot \cos 45{}^{\circ} = 31.8\,\mathrm{kN}
$$

**Hauteur qui reste sous l’entaille** *(SIA 265:2012, 6.1.1.8)*

$$
h_{net} = h - t_v = 200\,\mathrm{mm} - 40\,\mathrm{mm} = 160\,\mathrm{mm}
$$

**Moment, car la traction agit dans l’axe de la membrure entière**

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2} = 31.8\,\mathrm{kN} \cdot \frac{40\,\mathrm{mm}}{2} = 0.64\,\mathrm{kNm}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 268.8\,\mathrm{kN}
$$

**Module de résistance de la section restante**

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6} = \frac{140\,\mathrm{mm} \cdot \left(160\,\mathrm{mm}\right)^{2}}{6} = 597.3\,\mathrm{cm}^{3}
$$

**Résistance à la flexion de la section nette** *(SIA 265:2012, 4.2.4.1, (21))*

$$
M_{Rd} = \eta_w \cdot f_{m,d} \cdot W_{net} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot 597.3\,\mathrm{cm}^{3} = 9.56\,\mathrm{kNm}
$$

**Les deux ensemble, linéairement**

$$
\eta_{net} = \frac{N_{x,Ed}}{N_{Rd}} + \frac{M_{x,Ed}}{M_{Rd}} = \frac{31.8\,\mathrm{kN}}{268.8\,\mathrm{kN}} + \frac{0.64\,\mathrm{kNm}}{9.56\,\mathrm{kNm}} = 0.185
$$

**Degré de conformité**

$$
\alpha_{Fva,\text{GZT}} = \frac{R_{a,d}}{F_{Ed}} = \frac{76\,\mathrm{kN}}{45\,\mathrm{kN}} = 1.69 \quad \Rightarrow \quad \text{satisfait}
$$

### Pied de colonne encastré : Colonne encastrée

**Longueur de la plaque d’assise, dans la direction de l’âme**

$$
h_p = 400\,\mathrm{mm}
$$

**Largeur de la plaque d’assise, dans la direction des ailes**

$$
b_p = 300\,\mathrm{mm}
$$

**Épaisseur de la plaque d’assise**

$$
t = 30\,\mathrm{mm}
$$

**Épaisseur de la soudure d’angle tout autour de la colonne**

$$
a = 6\,\mathrm{mm}
$$

**Résistance à la traction du métal d’apport** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Tiges d’ancrage par côté de la colonne**

$$
n_A = 2
$$

**Écartement des tiges d’ancrage entre elles, le long de l’aile** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_A = 150\,\mathrm{mm}
$$

**Distance des tiges d’ancrage au bord de la plaque d’assise, dans la direction de l’âme** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_A = 50\,\mathrm{mm}
$$

**Diamètre de la barre nervurée**

$$
\varnothing_A = 20\,\mathrm{mm}
$$

**Longueur des tiges d’ancrage dans le béton, droite** *(SIA 262:2025, 5.2.6.6)*

$$
l_v = 900\,\mathrm{mm}
$$

**Distance libre des tiges d’ancrage aux barres dans la fondation** *(SIA 262:2025, 5.2.6.3)*

$$
s_A = 0\,\mathrm{mm}
$$

**Épaisseur du joint de mortier** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 30\,\mathrm{mm}
$$

**Résistance à la compression du mortier, caractéristique** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Longueur du béton sous la colonne, dans la direction de l’âme**

$$
L = 1500\,\mathrm{mm}
$$

**Largeur du béton sous la colonne, dans la direction des ailes**

$$
B = 1500\,\mathrm{mm}
$$

**Hauteur du béton sous la colonne**

$$
H = 1000\,\mathrm{mm}
$$

**Coefficient de frottement entre la plaque d’assise et le mortier** *(par défaut)*

$$
\mu = 0.2
$$

#### Forme

HEB 200 sur une plaque d’assise de 400 × 300 × 30 mm, sur 30 mm de mortier, avec 2 tiges d’ancrage M20 de chaque côté. N, V et M s’appliquent à la face inférieure de la plaque d’assise, V le long de l’âme et M autour de l’axe fort.

**Côté de la surface de répartition** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[1500\,\mathrm{mm};\ 1000\,\mathrm{mm}\right] = 1\,\mathrm{m}
$$

**Aire de la plaque d’assise**

$$
A_{c0} = 0.12\,\mathrm{m}^{2}
$$

**Surface de répartition, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.9\,\mathrm{m}^{2}
$$

**Coefficient de pression localisée** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.9\,\mathrm{m}^{2}}{0.12\,\mathrm{m}^{2}}}\right]\right] = 2.739
$$

> **Hypothèse:** Une compression transversale ou une armature reprend les efforts de traction transversaux sous la colonne, comme l’exige 4.2.1.11.

**Résistance à la compression du mortier, calculée comme pour le béton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Pression admise sous la plaque d’assise : béton ou mortier** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[2.739 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Jusqu’où la plaque d’assise appuie à côté de l’aile et de l’âme, élastiquement** *(par défaut)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 30\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 73.9\,\mathrm{mm}
$$

**Bande sous une aile, longueur** *(par défaut)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot 73.9\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

**Bande sous une aile, profondeur** *(par défaut)*

$$
\begin{aligned}
  d_f &= t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 15\,\mathrm{mm} + \min\left[73.9\,\mathrm{mm};\ \frac{400\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] + \min\left[73.9\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 162.8\,\mathrm{mm}
\end{aligned}
$$

**De l’axe de la colonne au centre de la compression** *(par défaut)*

$$
\begin{aligned}
  z_c &= \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2} \\
  &= \frac{200\,\mathrm{mm}}{2} + \min\left[73.9\,\mathrm{mm};\ \frac{400\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] - \frac{162.8\,\mathrm{mm}}{2} \\
  &= 92.5\,\mathrm{mm}
\end{aligned}
$$

**De l’axe de la colonne aux tiges d’ancrage**

$$
z_t = \frac{h_p}{2} - e_A = \frac{400\,\mathrm{mm}}{2} - 50\,\mathrm{mm} = 150\,\mathrm{mm}
$$

> **Hypothèse:** N et M passent dans le béton sous forme de couple : compression sous une aile, traction dans les tiges d’ancrage de l’autre côté. Ce qui appuie sous l’âme ne compte pas.

**De l’aile aux tiges d’ancrage : jusque-là la plaque d’assise est en saillie**

$$
m = z_t - \frac{h}{2} = 150\,\mathrm{mm} - \frac{200\,\mathrm{mm}}{2} = 50\,\mathrm{mm}
$$

**Largeur de la plaque d’assise qui porte la traction jusqu’à l’aile : à 45° pour chaque tige d’ancrage** *(par défaut)*

$$
\begin{aligned}
  b_t &= \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right] \\
  &= \min\left[200\,\mathrm{mm};\ \left(2 - 1\right) \cdot \min\left[150\,\mathrm{mm};\ 20\,\mathrm{mm} + 2 \cdot 50\,\mathrm{mm}\right] + 2 \cdot \min\left[\frac{20\,\mathrm{mm}}{2} + 50\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - \left(2 - 1\right) \cdot 150\,\mathrm{mm}}{2}\right]\right] \\
  &= 200\,\mathrm{mm}
\end{aligned}
$$

> **Hypothèse:** La plaque d’assise tient les tiges d’ancrage à elle seule, en porte-à-faux depuis l’aile. Son bord n’a pas besoin de s’appuyer pour cela : donc pas d’effet de levier dans les tiges d’ancrage.

> **Hypothèse:** Les tiges d’ancrage sont des barres nervurées en B500B à filetage taillé. On ancre leur limite d’écoulement, pas seulement la traction qui agit : l’acier cède ainsi avant le béton (SIA 263:2013, 6.8.2.1).

**Soudure tout autour de la colonne**

$$
\begin{aligned}
  U_w &= 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r \\
  &= 4 \cdot 200\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} - 2 \cdot 9\,\mathrm{mm} - \left(8 - 2 \cdot \pi\right) \cdot 18\,\mathrm{mm} \\
  &= 1151\,\mathrm{mm}
\end{aligned}
$$

**Soudure dans la direction de V : des deux côtés de l’âme**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right) = 2 \cdot \left(200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot 18\,\mathrm{mm}\right) = 268\,\mathrm{mm}
$$

#### Non vérifié

Un moment autour de l’axe faible et un effort tranchant le long des ailes.

L’armature transversale au recouvrement des tiges d’ancrage (SIA 262:2025, 5.2.6.2), et comment la fondation transmet leur traction.

De combien le pied tourne : il n’est jamais tout à fait rigide.

La colonne elle-même, y compris son flambage.

La fondation elle-même : flexion, poinçonnement et l’armature contre la traction transversale sous la plaque d’assise.

Fatigue, séisme et incendie.

### Compression sous l’aile

#### Compression sous l’aile – GZT

**Traction des tiges d’ancrage d’un côté : ce que la compression de la colonne ne tient pas** *(par défaut)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Compression sous l’aile, en équilibre avec les tiges d’ancrage** *(par défaut)*

$$
C_{Ed} = T_{Ed} + N_{Ed} = 50.5\,\mathrm{kN} + 300\,\mathrm{kN} = 350.5\,\mathrm{kN}
$$

**Ce que porte la bande sous une aile** *(par défaut)*

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd} = 300\,\mathrm{mm} \cdot 162.8\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 906.9\,\mathrm{kN}
$$

**Compression contre résistance**

$$
C_{Ed} = 350.5\,\mathrm{kN} \quad \le \quad C_{Rd} = 906.9\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{C,\text{GZT}} = \frac{C_{Rd}}{C_{Ed}} = \frac{906.9\,\mathrm{kN}}{350.5\,\mathrm{kN}} = 2.59 \quad \Rightarrow \quad \text{satisfait}
$$

### Tiges d’ancrage en traction

#### Tiges d’ancrage en traction – GZT

**Traction des tiges d’ancrage d’un côté : ce que la compression de la colonne ne tient pas** *(par défaut)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Traction par tige d’ancrage**

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A} = \frac{50.5\,\mathrm{kN}}{2} = 25.3\,\mathrm{kN}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance à la traction de l’acier d’armature, au moins** *(SIA 262:2025, 3.2.2.3, tableau 5)*

$$
f_{ub} = 1.05 \cdot f_{yk} = 1.05 \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 525\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que porte le filetage d’une tige d’ancrage** *(SIA 263:2013, tableau 16, (77); 6.2.1.4; 6.2.2.7)*

$$
\begin{aligned}
  F_{t,Rd} &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} \\
  &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{525\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} \\
  &= 59\,\mathrm{kN}
\end{aligned}
$$

**Traction et résistance**

$$
F_{t,Ed} = 25.3\,\mathrm{kN} \quad \le \quad F_{t,Rd} = 59\,\mathrm{kN}
$$

**Distance libre entre les recouvrements, les deux barres de même diamètre** *(SIA 262:2025, 5.2.6.4, figure 39)*

$$
c_s = p_A - 2 \cdot \varnothing_A = 150\,\mathrm{mm} - 2 \cdot 20\,\mathrm{mm} = 110\,\mathrm{mm}
$$

**Enrobage de calcul** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right] \\
  &= \min\left[0.5 \cdot 110\,\mathrm{mm};\ 590\,\mathrm{mm};\ 665\,\mathrm{mm};\ 3.75 \cdot 20\,\mathrm{mm}\right] \\
  &= 55\,\mathrm{mm}
\end{aligned}
$$

**Longueur d’ancrage d’une barre droite** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 20 \cdot \left(\frac{435}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{20}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 20}{55}\right)^{1/2};\ 10 \cdot 20\right] \\
  &= 674\,\mathrm{mm} \quad \left(\varnothing_A\ \text{en}\ \mathrm{mm},\ f_{yd}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Longueur de recouvrement avec l’armature de la fondation** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right] = \max\left[1.2 \cdot 674\,\mathrm{mm};\ 15 \cdot 20\,\mathrm{mm}\right] = 808\,\mathrm{mm}
$$

**Longueur nécessaire et longueur disponible dans le béton**

$$
l_{sd} = 808\,\mathrm{mm} \quad \le \quad l_v = 900\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{T,\text{GZT}} = \frac{l_v}{l_{sd}} = \frac{900\,\mathrm{mm}}{808\,\mathrm{mm}} = 1.11 \quad \Rightarrow \quad \text{satisfait}
$$

### Flexion de la plaque d’assise

#### Flexion de la plaque d’assise – GZT

**Traction des tiges d’ancrage d’un côté : ce que la compression de la colonne ne tient pas** *(par défaut)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Moment dans la plaque d’assise à l’aile** *(par défaut)*

$$
M_{p,Ed} = T_{Ed} \cdot m = 50.5\,\mathrm{kN} \cdot 50\,\mathrm{mm} = 2.53\,\mathrm{kNm}
$$

**Moment que la plaque d’assise porte plastiquement** *(SIA 263:2013, 5.1.1.2; 5.1.3.1)*

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd} = \frac{200\,\mathrm{mm} \cdot \left(30\,\mathrm{mm}\right)^{2}}{4} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 15.21\,\mathrm{kNm}
$$

**Moment face à la résistance à la flexion**

$$
M_{p,Ed} = 2.53\,\mathrm{kNm} \quad \le \quad M_{p,Rd} = 15.21\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{Mp,\text{GZT}} = \frac{M_{p,Rd}}{M_{p,Ed}} = \frac{15.21\,\mathrm{kNm}}{2.53\,\mathrm{kNm}} = 6.02 \quad \Rightarrow \quad \text{satisfait}
$$

### Effort tranchant au pied

#### Effort tranchant au pied – GZT

**Frottement sous la plaque d’assise, avec la compression de cette combinaison** *(par défaut)*

$$
V_{Rd} = \mu \cdot N_{Ed} = 0.2 \cdot 300\,\mathrm{kN} = 60\,\mathrm{kN}
$$

**Effort tranchant contre frottement**

$$
V_{Ed} = 30\,\mathrm{kN} \quad \le \quad V_{Rd} = 60\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{60\,\mathrm{kN}}{30\,\mathrm{kN}} = 2.00 \quad \Rightarrow \quad \text{satisfait}
$$

### Soudures d’angle au pied

#### Soudures d’angle au pied – GZT

**Effort normal par longueur, sur la soudure tout autour** *(par défaut)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w} = \frac{300\,\mathrm{kN}}{1151\,\mathrm{mm}} = 261\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur sur une aile, due au moment** *(par défaut)*

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f} = \frac{40\,\mathrm{kNm}}{\left(200\,\mathrm{mm} - 15\,\mathrm{mm}\right) \cdot 355\,\mathrm{mm}} = 609\,\mathrm{N}/\mathrm{mm}
$$

**Ensemble à l’aile la plus chargée** *(par défaut)*

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed} = 261\,\mathrm{N}/\mathrm{mm} + 609\,\mathrm{N}/\mathrm{mm} = 870\,\mathrm{N}/\mathrm{mm}
$$

**Effort tranchant par longueur, sur les soudures dans sa direction** *(par défaut)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V} = \frac{30\,\mathrm{kN}}{268\,\mathrm{mm}} = 112\,\mathrm{N}/\mathrm{mm}
$$

**Résultante par longueur à l’âme** *(SIA 263:2013, 6.3.2.1)*

$$
F_{w,Ed} = \sqrt{\left(q_{N,Ed}\right)^{2} + \left(q_{V,Ed}\right)^{2}} = \sqrt{\left(261\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(112\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 284\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{f,Ed} = 870\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{w,Ed} = 284\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{f,Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{870\,\mathrm{N}/\mathrm{mm}} = 1.69 \quad \Rightarrow \quad \text{satisfait}
$$

### Liaison par armature en attente : Paroi sur fondation

**Largeur de la bande pour laquelle valent les forces**

$$
b = 1000\,\mathrm{mm}
$$

**Épaisseur du joint, dans la direction de V**

$$
d = 250\,\mathrm{mm}
$$

**Hauteur du béton sous le joint**

$$
H = 500\,\mathrm{mm}
$$

**Diamètre des barres à travers le joint**

$$
\varnothing = 12\,\mathrm{mm}
$$

**Distance entre les barres, de centre à centre**

$$
s = 150\,\mathrm{mm}
$$

**Enrobage latéral des barres**

$$
c = 35\,\mathrm{mm}
$$

**Longueur des barres sous le joint**

$$
l_u = 300\,\mathrm{mm}
$$

**Longueur des barres au-dessus du joint**

$$
l_o = 650\,\mathrm{mm}
$$

#### Forme

Béton C30/37 sur C30/37, joint épais de 250 mm. N, V et M valent pour une bande de 1000 mm, N au milieu de l’épaisseur.

> **Hypothèse:** La surface du béton plus ancien est lisse, de plus propre et humide (SIA 262:2025, 4.3.4.2).

> **Hypothèse:** Les barres sont perpendiculaires au joint et ont une bonne adhérence. On ancre leur limite d’écoulement, pas seulement la force qui agit.

> **Hypothèse:** L’armature au-dessus du joint a le même diamètre, la même répartition et touche les barres.

#### Non vérifié

L’armature transversale au recouvrement (SIA 262:2025, 5.2.6.2), et comment le béton du bas transmet la traction des barres.

Les éléments à côté du joint, y compris leur effort tranchant.

Retrait et température, l’ouverture des fissures et l’étanchéité du joint.

Fatigue, séisme et incendie.

### Effort normal et moment dans le joint

#### Effort normal et moment dans le joint – GZT

**Résistance à la compression dans le joint, avec le béton le plus faible** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd} = 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 10\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Résistance à la traction des barres dans le joint** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd} = 0.8 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 348\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compression dans le joint, ici positive**

$$
P_{Ed} = -N_{Ed} = -\left(-150\,\mathrm{kN}\right) = 150\,\mathrm{kN}
$$

**Barres d’une nappe dans la bande**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s} = \frac{\pi \cdot \left(12\,\mathrm{mm}\right)^{2}}{4} \cdot \frac{1000\,\mathrm{mm}}{150\,\mathrm{mm}} = 754\,\mathrm{mm}^{2}
$$

**Traction d’une nappe : la compression va au plus jusqu’à d\_s/2** *(par défaut)*

$$
\begin{aligned}
  Z_{Rd} &= \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right] \\
  &= \min\left[754\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2};\ \max\left[0;\ 0.5 \cdot 209\,\mathrm{mm} \cdot 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} - 150\,\mathrm{kN}\right]\right] \\
  &= 262.3\,\mathrm{kN}
\end{aligned}
$$

**Hauteur de la zone comprimée quand tout est pleinement utilisé** *(par défaut)*

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}} = \frac{262.3\,\mathrm{kN} + 150\,\mathrm{kN}}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}} = 41.2\,\mathrm{mm}
$$

**Moment que porte le joint avec cet effort normal, autour de son milieu** *(par défaut)*

$$
\begin{aligned}
  M_{Rd} &= \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s \\
  &= \left(262.3\,\mathrm{kN} + 150\,\mathrm{kN}\right) \cdot \frac{250\,\mathrm{mm} - 41.2\,\mathrm{mm}}{2} + 262.3\,\mathrm{kN} \cdot 84\,\mathrm{mm} \\
  &= 65.1\,\mathrm{kNm}
\end{aligned}
$$

**Moment contre résistance du joint**

$$
M_{Ed} = 35\,\mathrm{kNm} \quad \le \quad M_{Rd} = 65.1\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{MN,\text{GZT}} = \frac{M_{Rd}}{M_{Ed}} = \frac{65.1\,\mathrm{kNm}}{35\,\mathrm{kNm}} = 1.86 \quad \Rightarrow \quad \text{satisfait}
$$

### Cisaillement dans le joint

#### Cisaillement dans le joint – GZT

**Résistance à la compression dans le joint, avec le béton le plus faible** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd} = 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 10\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Résistance à la traction des barres dans le joint** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd} = 0.8 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 348\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compression dans le joint, ici positive**

$$
P_{Ed} = -N_{Ed} = -\left(-150\,\mathrm{kN}\right) = 150\,\mathrm{kN}
$$

**Barres d’une nappe dans la bande**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s} = \frac{\pi \cdot \left(12\,\mathrm{mm}\right)^{2}}{4} \cdot \frac{1000\,\mathrm{mm}}{150\,\mathrm{mm}} = 754\,\mathrm{mm}^{2}
$$

**Barres des deux nappes**

$$
A_s = 2 \cdot A_{s,1} = 2 \cdot 754\,\mathrm{mm}^{2} = 1508\,\mathrm{mm}^{2}
$$

**Ce que les barres doivent déjà à moment et effort normal** *(par défaut)*

$$
\begin{aligned}
  Z_{Ed} &= b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed} \\
  &= 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left[209\,\mathrm{mm} - \sqrt{\left(209\,\mathrm{mm}\right)^{2} - \frac{2 \cdot \left(35\,\mathrm{kNm} + 150\,\mathrm{kN} \cdot 84\,\mathrm{mm}\right)}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}}}\right] - 150\,\mathrm{kN} \\
  &= 91.7\,\mathrm{kN}
\end{aligned}
$$

**Ce qui serre le joint : la compression, et ce qu’il reste aux barres** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
\begin{aligned}
  F_c &= \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed} \\
  &= \max\left[0;\ 150\,\mathrm{kN}\right] + 1508\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2} - 91.7\,\mathrm{kN} \\
  &= 582.8\,\mathrm{kN}
\end{aligned}
$$

**Largeur comprimée : le joint n’adhère que là** *(par défaut)*

$$
x = \frac{Z_{Ed} + P_{Ed}}{b \cdot f_{c,F}} = \frac{91.7\,\mathrm{kN} + 150\,\mathrm{kN}}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}} = 24.2\,\mathrm{mm}
$$

**Coefficient d’adhérence, joint de bétonnage lisse** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
k_{c\tau} = 0.27
$$

**Coefficient de frottement, joint de bétonnage lisse** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
k_{c\sigma} = 0.6
$$

**Adhésion et frottement ensemble, au plus ce que porte le béton à côté du joint** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
\begin{aligned}
  V_{Rd} &= \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right] \\
  &= \min\left[0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 24.2\,\mathrm{mm} + 0.6 \cdot 582.8\,\mathrm{kN};\ 0.30 \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 209\,\mathrm{mm}\right] \\
  &= 356.8\,\mathrm{kN}
\end{aligned}
$$

**Cisaillement contre la résistance du joint**

$$
V_{Ed} = 60\,\mathrm{kN} \quad \le \quad V_{Rd} = 356.8\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{356.8\,\mathrm{kN}}{60\,\mathrm{kN}} = 5.95 \quad \Rightarrow \quad \text{satisfait}
$$

### Longueur des barres

#### Longueur des barres – GZT

##### Sous le joint

**Distance libre entre les barres**

$$
c_s = s - \varnothing = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Enrobage de calcul** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 138\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 12\,\mathrm{mm}\right] \\
  &= 35\,\mathrm{mm}
\end{aligned}
$$

**Longueur d’ancrage d’une barre droite** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 12 \cdot \left(\frac{435}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{12}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 12}{35}\right)^{1/2};\ 10 \cdot 12\right] \\
  &= 331\,\mathrm{mm} \quad \left(\varnothing\ \text{en}\ \mathrm{mm},\ f_{yd}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Avec un crochet au bout : 15 diamètres de moins** *(SIA 262:2025, 5.2.5.8)*

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right] \\
  &= \max\left[331\,\mathrm{mm} - 15 \cdot 12\,\mathrm{mm};\ 10 \cdot 12\,\mathrm{mm}\right] \\
  &= 151\,\mathrm{mm}
\end{aligned}
$$

**Longueur nécessaire contre longueur des barres**

$$
l_{b,h} = 151\,\mathrm{mm} \quad \le \quad l_u = 300\,\mathrm{mm}
$$

##### Au-dessus du joint

**L’acier pourrait plastifier ici : le recouvrement tient plus que sa limite d’écoulement** *(SIA 262:2025, 5.2.6.6)*

$$
\sigma_{sd} = 1.2 \cdot f_{yd} = 1.2 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 522\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Distance libre entre les recouvrements, les deux barres de même diamètre** *(SIA 262:2025, 5.2.6.4, figure 39)*

$$
c_s = s - 2 \cdot \varnothing = 150\,\mathrm{mm} - 2 \cdot 12\,\mathrm{mm} = 126\,\mathrm{mm}
$$

**Enrobage de calcul** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 126\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 12\,\mathrm{mm}\right] \\
  &= 35\,\mathrm{mm}
\end{aligned}
$$

**Longueur d’ancrage d’une barre droite** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 12 \cdot \left(\frac{522}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{12}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 12}{35}\right)^{1/2};\ 10 \cdot 12\right] \\
  &= 435\,\mathrm{mm} \quad \left(\varnothing\ \text{en}\ \mathrm{mm},\ \sigma_{sd}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Longueur de recouvrement avec l’armature au-dessus du joint** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing\right] = \max\left[1.2 \cdot 435\,\mathrm{mm};\ 15 \cdot 12\,\mathrm{mm}\right] = 522\,\mathrm{mm}
$$

**Longueur nécessaire contre longueur des barres**

$$
l_{sd} = 522\,\mathrm{mm} \quad \le \quad l_o = 650\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{l,\text{GZT}} = \frac{l_o}{l_{sd}} = \frac{650\,\mathrm{mm}}{522\,\mathrm{mm}} = 1.24 \quad \Rightarrow \quad \text{satisfait}
$$

### Colonne en bois sur béton : Colonne en bois sur béton

**Largeur de la colonne**

$$
b = 140\,\mathrm{mm}
$$

**Profondeur de la colonne**

$$
h = 140\,\mathrm{mm}
$$

**Largeur de la plaque d’assise, le long de b**

$$
b_p = 180\,\mathrm{mm}
$$

**Longueur de la plaque d’assise, le long de h**

$$
h_p = 180\,\mathrm{mm}
$$

**Épaisseur de la plaque d’assise**

$$
t = 15\,\mathrm{mm}
$$

**Épaisseur du joint de mortier** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 20\,\mathrm{mm}
$$

**Résistance à la compression du mortier, caractéristique** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Largeur du béton sous la colonne, le long de b**

$$
B = 500\,\mathrm{mm}
$$

**Longueur du béton sous la colonne, le long de h**

$$
L = 500\,\mathrm{mm}
$$

**Hauteur du béton sous la colonne**

$$
H = 500\,\mathrm{mm}
$$

**Résistance du pied de poteau contre l’effort tranchant** *(par défaut)*

$$
V_{R,d} = 12\,\mathrm{kN}
$$

**Résistance du pied de poteau à la traction** *(par défaut)*

$$
Z_{R,d} = 20\,\mathrm{kN}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 0.8
$$

#### Forme

Colonne 140 × 140 mm en GL24h sur une plaque d’assise 180 × 180 × 15 mm, sur 20 mm de mortier. N et V sont valables à la face inférieure de la plaque d’assise, N dans l’axe de la colonne.

**Bois de bout de la colonne**

$$
A_H = b \cdot h = 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 19600\,\mathrm{mm}^{2}
$$

**Côté de la surface de répartition** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[500\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 0.5\,\mathrm{m}
$$

**Aire de la plaque d’assise**

$$
A_{c0} = 0.032\,\mathrm{m}^{2}
$$

**Surface de répartition, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.25\,\mathrm{m}^{2}
$$

**Coefficient de pression localisée** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.25\,\mathrm{m}^{2}}{0.032\,\mathrm{m}^{2}}}\right]\right] = 2.778
$$

> **Hypothèse:** Une compression transversale ou une armature reprend les efforts de traction transversaux sous la colonne, comme l’exige 4.2.1.11.

**Résistance à la compression du mortier, calculée comme pour le béton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Pression admise sous la plaque d’assise : béton ou mortier** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[2.778 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Distance sur laquelle la plaque d’assise appuie à côté de la colonne, élastiquement** *(par défaut)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 15\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 37\,\mathrm{mm}
$$

**Surface qui appuie sous la plaque d’assise** *(par défaut)*

$$
\begin{aligned}
  A_{eff} &= \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right] \\
  &= \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \cdot \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \\
  &= 32400\,\mathrm{mm}^{2}
\end{aligned}
$$

> **Hypothèse:** Le bois de bout de la colonne est scié plan et repose entièrement.

#### Non vérifié

La colonne elle-même, y compris son flambage.

Comment la colonne est fixée au pied de poteau : cela est compris dans la résistance de la fiche technique. Le type «  Tôle insérée  » calcule une tôle dans le bois avec broches.

Un pied de poteau qui surélève la plaque d’assise au-dessus du béton : sa tige en compression.

La fondation elle-même : flexion, poinçonnement et l’armature contre la traction transversale sous la plaque d’assise.

Fatigue, séisme et incendie.

### Compression dans le bois

#### Compression dans le bois – GZT

**Ce que le bois de bout porte sur acier, comprimé le long du fil** *(SIA 265:2012, 6.9.1.3)*

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H = 0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19600\,\mathrm{mm}^{2} = 227.4\,\mathrm{kN}
$$

**Compression contre résistance**

$$
P_{Ed} = 120\,\mathrm{kN} \quad \le \quad R_{H,d} = 227.4\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fc,\text{GZT}} = \frac{R_{H,d}}{P_{Ed}} = \frac{227.4\,\mathrm{kN}}{120\,\mathrm{kN}} = 1.89 \quad \Rightarrow \quad \text{satisfait}
$$

#### Compression dans le bois – Soulèvement par le vent

Pas d’action → pas de vérification.

Déterminant : GZT (le degré de conformité le plus faible).

### Compression sur mortier et béton

#### Compression sur mortier et béton – GZT

**Ce que mortier et béton portent sous cette surface** *(par défaut)*

$$
R_{B,d} = f_{Rd} \cdot A_{eff} = 18.57\,\mathrm{N}/\mathrm{mm}^{2} \cdot 32400\,\mathrm{mm}^{2} = 601.5\,\mathrm{kN}
$$

**Compression contre résistance**

$$
P_{Ed} = 120\,\mathrm{kN} \quad \le \quad R_{B,d} = 601.5\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{N,\text{GZT}} = \frac{R_{B,d}}{P_{Ed}} = \frac{601.5\,\mathrm{kN}}{120\,\mathrm{kN}} = 5.01 \quad \Rightarrow \quad \text{satisfait}
$$

#### Compression sur mortier et béton – Soulèvement par le vent

Pas d’action → pas de vérification.

Déterminant : GZT (le degré de conformité le plus faible).

### Effort tranchant et soulèvement au bois

#### Effort tranchant et soulèvement au bois – GZT

**Effort tranchant face à la résistance**

$$
V_{Ed} = 5\,\mathrm{kN} \quad \le \quad V_{Rd} = 12\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{12\,\mathrm{kN}}{5\,\mathrm{kN}} = 2.40 \quad \Rightarrow \quad \text{satisfait}
$$

#### Effort tranchant et soulèvement au bois – Soulèvement par le vent

**Part de la résistance du produit que demandent ensemble l’effort tranchant et la traction** *(par défaut)*

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}} = \frac{6\,\mathrm{kN}}{12\,\mathrm{kN}} + \frac{8\,\mathrm{kN}}{20\,\mathrm{kN}} = 0.9
$$

**Effort tranchant et traction ensemble**

$$
n = 0.9 \quad \le \quad 1 = 1
$$

**Degré de conformité**

$$
\alpha_{V,\text{Wind hebt ab}} = \frac{1}{n} = \frac{1}{0.9} = 1.11 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Soulèvement par le vent (le degré de conformité le plus faible).

### Nœud de cadre : Poutre rigidement assemblée à la colonne

**Épaisseur des soudures d’angle sur les ailes de la poutre**

$$
a_f = 6\,\mathrm{mm}
$$

**Épaisseur des soudures d’angle sur l’âme de la poutre**

$$
a_w = 4\,\mathrm{mm}
$$

**Résistance à la traction du métal d’apport** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte longitudinale de compression dans la colonne au nœud, rapportée à f\_y/γ\_M1** *(SIA 263:2013, 4.6.3.1)*

$$
\eta_S = 1
$$

#### Forme

IPE 300, soudée rigidement à l’aile d’une colonne HEA 200. N, V et M valent à la face de la colonne.

**Entre les axes des ailes de la poutre**

$$
z = h_T - t_{f,T} = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

**Ce que l’âme de la poutre porte du moment** *(SIA 263:2013, 6.6.2.3)*

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd} = \frac{7.1\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2}}{6} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 33.5\,\mathrm{kNm}
$$

##### À chaque aile de la poutre

**Largeur sur laquelle l’âme de la colonne participe** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S} = 10.7\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm} = 110.7\,\mathrm{mm}
$$

**L’âme de la colonne, jusqu’à ce qu’elle plastifie** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd} = 110.7\,\mathrm{mm} \cdot 6.5\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 243.3\,\mathrm{kN}
$$

**Largeur sur laquelle l’aile de la poutre participe** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
\begin{aligned}
  b_{f} &= \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right] \\
  &= \min\left[6.5\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm};\ 150\,\mathrm{mm};\ 200\,\mathrm{mm}\right] \\
  &= 106.5\,\mathrm{mm}
\end{aligned}
$$

**L’aile de la poutre, jusqu’à ce qu’elle plastifie** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd} = 106.5\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 385.3\,\mathrm{kN}
$$

**Coefficient pour l’élancement de l’aile** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right] = \min\left[\sqrt[4]{\frac{200\,\mathrm{mm} / 2}{5 \cdot 10\,\mathrm{mm}}};\ 1.25\right] = 1.189
$$

**Coefficient pour l’élancement de l’âme** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right] = \max\left[\sqrt{\frac{60 \cdot 6.5\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}}};\ 1\right] = 1.472
$$

**Coefficient pour la longueur sur laquelle la force agit** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right] = \min\left[1 + \frac{10.7\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}};\ 1.5\right] = 1.059
$$

**Coefficient pour la contrainte de compression dans la colonne** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right] = \min\left[1.5 - 1;\ 1\right] = 0.5
$$

**L’âme de la colonne, jusqu’à ce qu’elle se dérobe** *(SIA 263:2013, 4.6.3.1, (15))*

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4 \\
  &= \frac{0.5 \cdot \left(6.5\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10\,\mathrm{mm}}{6.5\,\mathrm{mm}}} \cdot 1.189 \cdot 1.472 \cdot 1.059 \cdot 0.5 \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

**En traction, l’aile transmet** *(SIA 263:2013, 6.6.2.4)*

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN}\right] = 243.3\,\mathrm{kN}
$$

**En compression, l’aile transmet** *(SIA 263:2013, 6.6.2.4)*

$$
\begin{aligned}
  H_{D,Rd} &= \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right] \\
  &= \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

##### Panneau d’âme de la colonne

**Aire de cisaillement de la colonne** *(SIA 263:2013, 5.1.4.1, (41a))*

$$
A_v = 1808\,\mathrm{mm}^{2}
$$

**Ce que l’âme de la colonne porte dans le panneau d’âme** *(SIA 263:2013, 6.6.3.3, (89))*

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}} = \frac{205\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1808\,\mathrm{mm}^{2}}{1.05} = 353\,\mathrm{kN}
$$

> **Hypothèse:** Le moment passe par les ailes sous forme de couple, et l’âme y contribue élastiquement. La moitié d’un effort normal passe par chaque aile, l’effort tranchant par l’âme.

> **Hypothèse:** L’effort tranchant de la colonne soulage en général le panneau d’âme. Il n’est pas déduit ici.

#### Non vérifié

La poutre et la colonne elles-mêmes, y compris le moment que la colonne reçoit de la poutre.

Une seconde poutre de l’autre côté de la colonne : le panneau d’âme reçoit alors les deux moments, qui s’ajoutent ou se compensent selon leur sens.

Si les ailes de la poutre et de la colonne sont tenues latéralement.

De combien le nœud tourne : il n’est tout à fait rigide qu’avec des raidisseurs et un panneau d’âme fort.

Fatigue, séisme et incendie.

> **Remarque:** Le panneau d’âme et l’âme de la colonne sont tous deux sollicités à plus de la moitié. Leur influence mutuelle au même endroit n’est pas calculée : des raidisseurs ou une doublure d’âme donnent de la marge.

### Flexion dans le nœud

#### Flexion dans le nœud – GZT

**La plus faible des deux ailes**

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] = 199.8\,\mathrm{kN}
$$

**Résistance à la flexion du nœud** *(SIA 263:2013, 6.6.2.3)*

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd} = 199.8\,\mathrm{kN} \cdot 289.3\,\mathrm{mm} + 33.5\,\mathrm{kNm} = 91.3\,\mathrm{kNm}
$$

**Moment face à la résistance à la flexion**

$$
M_{Ed} = 60\,\mathrm{kNm} \quad \le \quad M_{Rd} = 91.3\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{M,\text{GZT}} = \frac{M_{Rd}}{M_{Ed}} = \frac{91.3\,\mathrm{kNm}}{60\,\mathrm{kNm}} = 1.52 \quad \Rightarrow \quad \text{satisfait}
$$

### Panneau d’âme de la colonne

#### Panneau d’âme de la colonne – GZT

**Cisaillement dans le panneau d’âme, sans l’effort tranchant de la colonne** *(par défaut)*

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 207.4\,\mathrm{kN}
$$

**Cisaillement contre résistance**

$$
V_{Kn,Ed} = 207.4\,\mathrm{kN} \quad \le \quad V_{Rd} = 353\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{VKn,\text{GZT}} = \frac{V_{Rd}}{V_{Kn,Ed}} = \frac{353\,\mathrm{kN}}{207.4\,\mathrm{kN}} = 1.70 \quad \Rightarrow \quad \text{satisfait}
$$

### Soudure d’angle sur l’aile

#### Soudure d’angle sur l’aile – GZT

**Force dans l’aile la plus sollicitée** *(SIA 263:2013, 6.6.2.5)*

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm} - 22\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 131.3\,\mathrm{kN}
$$

**Longueur des deux soudures, à l’extérieur et à l’intérieur de l’aile** *(SIA 263:2013, 6.3.4)*

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r = 2 \cdot 106.5\,\mathrm{mm} - 7.1\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} = 176\,\mathrm{mm}
$$

**Force par longueur dans les soudures**

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f} = \frac{131.3\,\mathrm{kN}}{1 \cdot 176\,\mathrm{mm}} = 747\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a_f \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a_f \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
q_{f,Ed} = 747\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Ff,\text{GZT}} = \frac{F_{w,Rd}}{q_{f,Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{747\,\mathrm{N}/\mathrm{mm}} = 1.97 \quad \Rightarrow \quad \text{satisfait}
$$

### Soudure d’angle sur l’âme

#### Soudure d’angle sur l’âme – GZT

La soudure porte V et la part du moment qui passe par l’âme : 22.0 kNm sur 60.0 kNm.

**Par soudure au point extrême, due à N et M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 279\,\mathrm{mm}} + \frac{6 \cdot 22.01\,\mathrm{kNm}}{2 \cdot \left(279\,\mathrm{mm}\right)^{2}} = 851\,\mathrm{N}/\mathrm{mm}
$$

**Par soudure, due à V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{80\,\mathrm{kN}}{2 \cdot 279\,\mathrm{mm}} = 144\,\mathrm{N}/\mathrm{mm}
$$

**Résultante par longueur** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(851\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(144\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 863\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a_w \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a_w \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Force par longueur contre résistance de la soudure**

$$
F_{Ed} = 863\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{863\,\mathrm{N}/\mathrm{mm}} = 1.14 \quad \Rightarrow \quad \text{satisfait}
$$

### Joint de poutre : Poutre assemblée bout à bout avec des couvre-joints

**Boulons en file sur l’aile, dans chacune des deux files d’un côté**

$$
n_f = 3
$$

**Boulons superposés sur l’âme**

$$
n_w = 3
$$

**Boulons en file sur l’âme, d’un côté du joint**

$$
m_w = 2
$$

**Distance entre les deux files sur l’aile, perpendiculairement à l’âme**

$$
w = 90\,\mathrm{mm}
$$

**Entraxe vertical des boulons sur l’âme**

$$
p_z = 70\,\mathrm{mm}
$$

**Entraxe des boulons en file, sur l’aile et sur l’âme** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance à l’extrémité des couvre-joints et du profilé, sur l’âme aussi en haut et en bas** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Intervalle entre les deux poutres**

$$
g = 10\,\mathrm{mm}
$$

**Épaisseur des couvre-joints extérieurs sur l’aile**

$$
t_L = 12\,\mathrm{mm}
$$

**Largeur des couvre-joints extérieurs sur l’aile**

$$
b_L = 150\,\mathrm{mm}
$$

**Épaisseur d’un couvre-joint sur l’âme**

$$
t_S = 8\,\mathrm{mm}
$$

#### Forme

IPE 300, assemblé bout à bout avec des couvre-joints sur les deux ailes et sur l’âme. Par côté du joint 6 boulons M20 8.8 sur chaque aile et 6 sur l’âme.

**Longueur des couvre-joints sur l’aile**

$$
\begin{aligned}
  L_f &= 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g \\
  &= 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} + 10\,\mathrm{mm} \\
  &= 410\,\mathrm{mm}
\end{aligned}
$$

**Longueur des couvre-joints sur l’âme**

$$
\begin{aligned}
  L_w &= 2 \cdot \left(m_w - 1\right) \cdot p_1 + 4 \cdot e_1 + g \\
  &= 2 \cdot \left(2 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} + 10\,\mathrm{mm} \\
  &= 290\,\mathrm{mm}
\end{aligned}
$$

**Hauteur des couvre-joints sur l’âme**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1 = \left(3 - 1\right) \cdot 70\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 220\,\mathrm{mm}
$$

**Entre les lignes médianes des ailes**

$$
z = h - t_f = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

**Part du moment qui passe par l’âme** *(par défaut)*

$$
\begin{aligned}
  \kappa_M &= \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2} \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12}{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12 + 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2} / 2} \\
  &= 0.16
\end{aligned}
$$

**Part de l’effort normal qui passe par l’âme** *(par défaut)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f} = \frac{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm}}{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm} + 2 \cdot 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm}} = 0.381
$$

**Du milieu du joint au centre de gravité des boulons sur l’âme**

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = \frac{10\,\mathrm{mm}}{2} + 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 75\,\mathrm{mm}
$$

> **Hypothèse:** Le moment et l’effort normal se répartissent entre les ailes et l’âme selon la rigidité, l’effort tranchant passe par l’âme.

> **Hypothèse:** Les boulons sur l’âme se trouvent à côté du milieu du joint : l’effort tranchant leur ajoute le moment V · e\_S.

> **Hypothèse:** La compression passe elle aussi entièrement par les couvre-joints : dans l’intervalle, les pièces ne se touchent pas.

#### Non vérifié

La poutre elle-même, y compris son déversement : le joint se place là où elle est tenue latéralement ou peu sollicitée.

Le jeu des trous : la poutre fait un léger pli au joint. Là où cela gêne, il faut des boulons précontraints, qui ne glissent pas.

La flexion perpendiculaire à l’âme et la torsion.

Fatigue, séisme et incendie.

### Cisaillement des boulons

#### Cisaillement des boulons – GZT

##### Sur l’aile tendue

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{203.2\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 45\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 33.9\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(33.9\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 33.9\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 33.9\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### Sur l’âme

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 70\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 44\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 28.8\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(44\,\mathrm{kN}\right)^{2} + \left(28.8\,\mathrm{kN}\right)^{2}} = 52.6\,\mathrm{kN}
$$

**Force par plan de cisaillement**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{52.6\,\mathrm{kN}}{2} = 26.3\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed,1} = 26.3\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{33.9\,\mathrm{kN}} = 2.78 \quad \Rightarrow \quad \text{satisfait}
$$

### Pression latérale

#### Pression latérale – GZT

##### Sur l’aile tendue

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{203.2\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 45\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 33.9\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Couvre-joint extérieur : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint extérieur : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{30\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Aile de la poutre : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \\
  &= 134.9\,\mathrm{kN}
\end{aligned}
$$

**Aile de la poutre : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{30\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \\
  &= 101.2\,\mathrm{kN}
\end{aligned}
$$

##### Sur l’âme

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 70\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 44\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 28.8\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{e_{1,S,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{44\,\mathrm{kN}}{2} = 22\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{28.8\,\mathrm{kN}}{2} = 14.4\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : les deux directions ensemble**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{22\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{14.4\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2}} = 0.261
$$

**Âme de la poutre : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{70\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 132.1\,\mathrm{kN}
\end{aligned}
$$

**Âme de la poutre : les deux directions ensemble**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{44\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{28.8\,\mathrm{kN}}{132.1\,\mathrm{kN}}\right)^{2}} = 0.537
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.537} = 1.86 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

#### Rupture à travers les trous – GZT

##### Sur l’aile tendue

**Couvre-joint extérieur : la section entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{1800\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 608.6\,\mathrm{kN}
$$

**Couvre-joint extérieur : Déchirure à travers les deux premiers boulons**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(150\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1272\,\mathrm{mm}^{2}
\end{aligned}
$$

**Couvre-joint extérieur : Déchirure à travers les deux premiers boulons** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1272\,\mathrm{mm}^{2}}{1.25} = 467.1\,\mathrm{kN}
$$

**Couvre-joint extérieur : les bandes à côté des boulons s’arrachent**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(60\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 456\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : aire de cisaillement, sans déduction des trous**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : les bandes à côté des boulons s’arrachent** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 456\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 797.1\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint extérieur : la partie entre les boulons s’arrache**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : aire de cisaillement, sans déduction des trous**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : la partie entre les boulons s’arrache** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Aile de la poutre : les bandes à côté des boulons s’arrachent**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(60\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10.7\,\mathrm{mm} = 407\,\mathrm{mm}^{2}
$$

**Aile de la poutre : aire de cisaillement, sans déduction des trous**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} = 3424\,\mathrm{mm}^{2}
$$

**Aile de la poutre : les bandes à côté des boulons s’arrachent** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 407\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3424\,\mathrm{mm}^{2}}{1.25} \\
  &= 710.7\,\mathrm{kN}
\end{aligned}
$$

##### Sur l’âme

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{60\,\mathrm{kN}}{2} = 30\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : Cisaillement à travers la file de trous**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(220\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 1232\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1232\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 261.2\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : aire de cisaillement, sans déduction des trous**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 180\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1440\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1440\,\mathrm{mm}^{2}}{1.25} \\
  &= 432.9\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : module de résistance sans les trous, les 2 ensemble**

$$
W_{net} = 97.3\,\mathrm{cm}^{3}
$$

**Couvre-joint sur l’âme : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 97.3\,\mathrm{cm}^{3}}{1.25} = 35.74\,\mathrm{kNm}
$$

**Âme de la poutre : Cisaillement à travers la file de trous**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Âme de la poutre : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{M_{Rd,net}}{M_{Ed}} = \frac{35.74\,\mathrm{kNm}}{15.7\,\mathrm{kNm}} = 2.28 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

#### Contrainte dans la tôle – GZT

##### Dans les deux couvre-joints sur l’âme

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{0\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 11.2\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} = 86.8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{60\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 220\,\mathrm{mm}} = 17\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(86.8\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(17\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 91.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 91.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{91.7\,\mathrm{N}/\mathrm{mm}^{2}} = 3.69 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction dans l’aile au joint

#### Traction dans l’aile au joint – GZT

**Moment au trou le plus éloigné, au plus**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 70\,\mathrm{kNm} + 60\,\mathrm{kN} \cdot 165\,\mathrm{mm} = 79.9\,\mathrm{kNm}
$$

**Force dans l’aile tendue** *(par défaut)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 79.9\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 232\,\mathrm{kN}
$$

**L’aile entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 542.6\,\mathrm{kN}
$$

**Aile sans les trous**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(150\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 10.7\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**L’aile se déchire à travers les trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{1.25} = 416.5\,\mathrm{kN}
$$

**Force dans l’aile contre résistance**

$$
F_{f,Ed} = 232\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 416.5\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Nf,\text{GZT}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{416.5\,\mathrm{kN}}{232\,\mathrm{kN}} = 1.80 \quad \Rightarrow \quad \text{satisfait}
$$

### Compression dans les couvre-joints

#### Compression dans les couvre-joints – GZT

##### Dans le couvre-joint extérieur

**Force dans l’aile comprimée** *(par défaut)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 70\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 203.2\,\mathrm{kN}
$$

**Contrainte de compression dans le couvre-joint**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{203.2\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 150\,\mathrm{mm}} = 112.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Élancement réduit entre les boulons** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.34
$$

**Réduction selon la courbe de flambage c** *(SIA 263:2013, 4.5.1.4, (8); tableau 8)*

$$
\chi_{L} = 0.929
$$

**Contrainte de compression à laquelle il flambe** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.929 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 314\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de compression contre contrainte de flambage**

$$
\sigma_{L,Ed} = 112.9\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 314\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Dans les couvre-joints sur l’âme

**Plus grande contrainte de compression dans les deux couvre-joints**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 11.2\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} \\
  &= 86.8\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Élancement réduit entre les boulons** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.51
$$

**Réduction selon la courbe de flambage c** *(SIA 263:2013, 4.5.1.4, (8); tableau 8)*

$$
\chi_{S} = 0.837
$$

**Contrainte de compression à laquelle il flambe** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.837 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 283.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de compression contre contrainte de flambage**

$$
\sigma_{S,Ed} = 86.8\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 283.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{NL,\text{GZT}} = \frac{\sigma_{L,Rd}}{\sigma_{L,Ed}} = \frac{314\,\mathrm{N}/\mathrm{mm}^{2}}{112.9\,\mathrm{N}/\mathrm{mm}^{2}} = 2.78 \quad \Rightarrow \quad \text{satisfait}
$$

### Joint de colonne : Colonne assemblée bout à bout par contact

**Boulons en file sur l’aile, dans chacune des deux files d’un côté**

$$
n_f = 3
$$

**Boulons superposés sur l’âme**

$$
n_w = 2
$$

**Boulons en file sur l’âme, d’un côté du joint**

$$
m_w = 2
$$

**Distance entre les deux files sur l’aile, perpendiculairement à l’âme**

$$
w = 110\,\mathrm{mm}
$$

**Entraxe vertical des boulons sur l’âme**

$$
p_z = 50\,\mathrm{mm}
$$

**Entraxe des boulons en file, sur l’aile et sur l’âme** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance à l’extrémité des couvre-joints et du profilé, sur l’âme aussi en haut et en bas** *(SIA 263:2013, 6.2.6.2, tableau 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Épaisseur des couvre-joints extérieurs sur l’aile**

$$
t_L = 12\,\mathrm{mm}
$$

**Largeur des couvre-joints extérieurs sur l’aile**

$$
b_L = 200\,\mathrm{mm}
$$

**Épaisseur d’un couvre-joint sur l’âme**

$$
t_S = 8\,\mathrm{mm}
$$

#### Forme

HEB 200, assemblé bout à bout avec des couvre-joints sur les deux ailes et sur l’âme. Par côté du joint 6 boulons M20 8.8 sur chaque aile et 4 sur l’âme.

**Longueur des couvre-joints sur l’aile**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 = 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} = 400\,\mathrm{mm}
$$

**Longueur des couvre-joints sur l’âme**

$$
L_w = 2 \cdot \left(m_w - 1\right) \cdot p_1 + 4 \cdot e_1 = 2 \cdot \left(2 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} = 280\,\mathrm{mm}
$$

**Hauteur des couvre-joints sur l’âme**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1 = \left(2 - 1\right) \cdot 50\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 130\,\mathrm{mm}
$$

**Entre les lignes médianes des ailes**

$$
z = h - t_f = 200\,\mathrm{mm} - 15\,\mathrm{mm} = 185\,\mathrm{mm}
$$

**Part du moment qui passe par l’âme** *(par défaut)*

$$
\begin{aligned}
  \kappa_M &= \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2} \\
  &= \frac{9\,\mathrm{mm} \cdot \left(170\,\mathrm{mm}\right)^{3} / 12}{9\,\mathrm{mm} \cdot \left(170\,\mathrm{mm}\right)^{3} / 12 + 200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot \left(185\,\mathrm{mm}\right)^{2} / 2} \\
  &= 0.067
\end{aligned}
$$

**Part de l’effort normal qui passe par l’âme** *(par défaut)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f} = \frac{9\,\mathrm{mm} \cdot 170\,\mathrm{mm}}{9\,\mathrm{mm} \cdot 170\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} \cdot 15\,\mathrm{mm}} = 0.203
$$

**Du milieu du joint au centre de gravité des boulons sur l’âme**

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 70\,\mathrm{mm}
$$

> **Hypothèse:** Le moment et l’effort normal se répartissent entre les ailes et l’âme selon la rigidité, l’effort tranchant passe par l’âme.

> **Hypothèse:** Les boulons sur l’âme se trouvent à côté du milieu du joint : l’effort tranchant leur ajoute le moment V · e\_S.

> **Hypothèse:** La compression passe par les faces en contact, d’une pièce à l’autre. Cela n’est permis que là où la colonne est tenue latéralement tout près du joint, et avec des extrémités planes.

> **Hypothèse:** Les couvre-joints portent tout le moment, comme s’il n’y avait pas de compression pour le soulager. Transversalement, ils tiennent dans chaque direction au moins 2.5 % de la compression.

#### Non vérifié

Si les extrémités sont assez planes et ne se déplacent pas au montage : cela relève des plans et du contrôle.

La colonne elle-même, y compris son flambage : M et N au joint sont les valeurs de l’analyse qui en tient compte, effets du 2e ordre compris.

Le jeu des trous : la colonne fait un léger pli au joint. Là où cela gêne, il faut des boulons précontraints, qui ne glissent pas.

La flexion perpendiculaire à l’âme et la torsion.

Fatigue, séisme et incendie.

### Cisaillement des boulons

#### Cisaillement des boulons – GZT

##### Sur l’aile tendue

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{126.1\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 22.7\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{10\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 3.5\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(22.7\,\mathrm{kN}\right)^{2} + \left(3.5\,\mathrm{kN}\right)^{2}} = 23\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 23\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### Sur l’âme

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.6\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 20.1\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(12.6\,\mathrm{kN}\right)^{2} + \left(20.1\,\mathrm{kN}\right)^{2}} = 23.7\,\mathrm{kN}
$$

**Force par plan de cisaillement**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{23.7\,\mathrm{kN}}{2} = 11.9\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed,1} = 11.9\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{23\,\mathrm{kN}} = 4.10 \quad \Rightarrow \quad \text{satisfait}
$$

#### Cisaillement des boulons – Soulèvement par le vent

##### Sur l’aile tendue

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{99.6\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 16.6\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(16.6\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 16.6\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed} = 16.6\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### Sur l’âme

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{12.2\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.9\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 16.8\,\mathrm{kN}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(12.9\,\mathrm{kN}\right)^{2} + \left(16.8\,\mathrm{kN}\right)^{2}} = 21.2\,\mathrm{kN}
$$

**Force par plan de cisaillement**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{21.2\,\mathrm{kN}}{2} = 10.6\,\mathrm{kN}
$$

**Résistance à la traction du boulon, classe de résistance 8.8** *(SIA 263:2013, 3.4.2, tableau 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Section résistante M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Force du boulon contre résistance au cisaillement**

$$
F_{v,Ed,1} = 10.6\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fv,\text{Wind hebt ab}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{16.6\,\mathrm{kN}} = 5.67 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : GZT (le degré de conformité le plus faible).

### Pression latérale

#### Pression latérale – GZT

##### Sur l’aile tendue

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{126.1\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 22.7\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{10\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 3.5\,\mathrm{kN}
$$

**Couvre-joint extérieur : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint extérieur : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 170.2\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint extérieur : les deux directions ensemble**

$$
\eta_L = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,L,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,L,z}}\right)^{2}} = \sqrt{\left(\frac{22.7\,\mathrm{kN}}{151.3\,\mathrm{kN}}\right)^{2} + \left(\frac{3.5\,\mathrm{kN}}{170.2\,\mathrm{kN}}\right)^{2}} = 0.151
$$

**Aile de la colonne : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 189.2\,\mathrm{kN}
\end{aligned}
$$

**Aile de la colonne : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 212.8\,\mathrm{kN}
\end{aligned}
$$

**Aile de la colonne : les deux directions ensemble**

$$
\eta_f = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,f,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,f,z}}\right)^{2}} = \sqrt{\left(\frac{22.7\,\mathrm{kN}}{189.2\,\mathrm{kN}}\right)^{2} + \left(\frac{3.5\,\mathrm{kN}}{212.8\,\mathrm{kN}}\right)^{2}} = 0.121
$$

##### Sur l’âme

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.6\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 20.1\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{p_{1,S,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 98.4\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{12.6\,\mathrm{kN}}{2} = 6.3\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{20.1\,\mathrm{kN}}{2} = 10.1\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : les deux directions ensemble**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{6.3\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{10.1\,\mathrm{kN}}{98.4\,\mathrm{kN}}\right)^{2}} = 0.12
$$

**Âme de la colonne : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Âme de la colonne : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 110.7\,\mathrm{kN}
\end{aligned}
$$

**Âme de la colonne : les deux directions ensemble**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{12.6\,\mathrm{kN}}{113.5\,\mathrm{kN}}\right)^{2} + \left(\frac{20.1\,\mathrm{kN}}{110.7\,\mathrm{kN}}\right)^{2}} = 0.213
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.213} = 4.69 \quad \Rightarrow \quad \text{satisfait}
$$

#### Pression latérale – Soulèvement par le vent

##### Sur l’aile tendue

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{99.6\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 16.6\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Couvre-joint extérieur : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint extérieur : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 170.2\,\mathrm{kN}
\end{aligned}
$$

**Aile de la colonne : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 189.2\,\mathrm{kN}
\end{aligned}
$$

**Aile de la colonne : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 212.8\,\mathrm{kN}
\end{aligned}
$$

##### Sur l’âme

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{12.2\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.9\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 16.8\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{p_{1,S,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 98.4\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{12.9\,\mathrm{kN}}{2} = 6.5\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{16.8\,\mathrm{kN}}{2} = 8.4\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : les deux directions ensemble**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{6.5\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{8.4\,\mathrm{kN}}{98.4\,\mathrm{kN}}\right)^{2}} = 0.107
$$

**Âme de la colonne : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Âme de la colonne : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 110.7\,\mathrm{kN}
\end{aligned}
$$

**Âme de la colonne : les deux directions ensemble**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{12.9\,\mathrm{kN}}{113.5\,\mathrm{kN}}\right)^{2} + \left(\frac{16.8\,\mathrm{kN}}{110.7\,\mathrm{kN}}\right)^{2}} = 0.19
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{Wind hebt ab}} = \frac{1}{\eta_w} = \frac{1}{0.19} = 5.27 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : GZT (le degré de conformité le plus faible).

### Rupture à travers les trous

#### Rupture à travers les trous – GZT

##### Sur l’aile tendue

**Couvre-joint extérieur : Cisaillement à travers la file de trous**

$$
A_{v,L,v} = \left(l_{v,L,v} - n_{v,L,v} \cdot d_0\right) \cdot t_L = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1872\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,L,v} = \frac{0.9 \cdot f_u \cdot A_{v,L,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 396.9\,\mathrm{kN}
$$

**Couvre-joint extérieur : la section entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{2400\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 811.4\,\mathrm{kN}
$$

**Couvre-joint extérieur : Déchirure à travers les deux premiers boulons**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1872\,\mathrm{mm}^{2}
\end{aligned}
$$

**Couvre-joint extérieur : Déchirure à travers les deux premiers boulons** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{1.25} = 687.4\,\mathrm{kN}
$$

**Couvre-joint extérieur : les bandes à côté des boulons s’arrachent**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : aire de cisaillement, sans déduction des trous**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : les bandes à côté des boulons s’arrachent** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint extérieur : la partie entre les boulons s’arrache**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(110\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1056\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : aire de cisaillement, sans déduction des trous**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : la partie entre les boulons s’arrache** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1056\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 1017.4\,\mathrm{kN}
\end{aligned}
$$

**Les deux ensemble, linéairement**

$$
\eta_{L,net} = \frac{V_{Ed}}{V_{Rd,L,v}} + \frac{N_{Ed}}{N_{Rd,L,net}} = \frac{10\,\mathrm{kN}}{396.9\,\mathrm{kN}} + \frac{126.1\,\mathrm{kN}}{687.4\,\mathrm{kN}} = 0.209
$$

**Aile de la colonne : Cisaillement à travers la file de trous**

$$
A_{v,f,v} = \left(l_{v,f,v} - n_{v,f,v} \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**Aile de la colonne : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,f,v} = \frac{0.9 \cdot f_u \cdot A_{v,f,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 496.1\,\mathrm{kN}
$$

**Aile de la colonne : les bandes à côté des boulons s’arrachent**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 1020\,\mathrm{mm}^{2}
$$

**Aile de la colonne : aire de cisaillement, sans déduction des trous**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 15\,\mathrm{mm} = 4800\,\mathrm{mm}^{2}
$$

**Aile de la colonne : les bandes à côté des boulons s’arrachent** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1020\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4800\,\mathrm{mm}^{2}}{1.25} \\
  &= 1161.6\,\mathrm{kN}
\end{aligned}
$$

**Les deux ensemble, linéairement**

$$
\eta_{f,net} = \frac{V_{Ed}}{V_{Rd,f,v}} + \frac{N_{Ed}}{R_{Rd,f,b}} = \frac{10\,\mathrm{kN}}{496.1\,\mathrm{kN}} + \frac{126.1\,\mathrm{kN}}{1161.6\,\mathrm{kN}} = 0.129
$$

##### Sur l’âme

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{20\,\mathrm{kN}}{2} = 10\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : Cisaillement à travers la file de trous**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(130\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 688\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 688\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 145.9\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : aire de cisaillement, sans déduction des trous**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 90\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 720\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 720\,\mathrm{mm}^{2}}{1.25} \\
  &= 314.9\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : module de résistance sans les trous, les 2 ensemble**

$$
W_{net} = 37.9\,\mathrm{cm}^{3}
$$

**Couvre-joint sur l’âme : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 37.9\,\mathrm{cm}^{3}}{1.25} = 13.9\,\mathrm{kNm}
$$

**Âme de la colonne : Cisaillement à travers la file de trous**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w = \left(170\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**Âme de la colonne : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 240.4\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{M_{Rd,net}}{M_{Ed}} = \frac{13.9\,\mathrm{kNm}}{3.07\,\mathrm{kNm}} = 4.52 \quad \Rightarrow \quad \text{satisfait}
$$

#### Rupture à travers les trous – Soulèvement par le vent

##### Sur l’aile tendue

**Couvre-joint extérieur : la section entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{2400\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 811.4\,\mathrm{kN}
$$

**Couvre-joint extérieur : Déchirure à travers les deux premiers boulons**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1872\,\mathrm{mm}^{2}
\end{aligned}
$$

**Couvre-joint extérieur : Déchirure à travers les deux premiers boulons** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{1.25} = 687.4\,\mathrm{kN}
$$

**Couvre-joint extérieur : les bandes à côté des boulons s’arrachent**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : aire de cisaillement, sans déduction des trous**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : les bandes à côté des boulons s’arrachent** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint extérieur : la partie entre les boulons s’arrache**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(110\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1056\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : aire de cisaillement, sans déduction des trous**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Couvre-joint extérieur : la partie entre les boulons s’arrache** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1056\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 1017.4\,\mathrm{kN}
\end{aligned}
$$

**Aile de la colonne : les bandes à côté des boulons s’arrachent**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 1020\,\mathrm{mm}^{2}
$$

**Aile de la colonne : aire de cisaillement, sans déduction des trous**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 15\,\mathrm{mm} = 4800\,\mathrm{mm}^{2}
$$

**Aile de la colonne : les bandes à côté des boulons s’arrachent** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1020\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4800\,\mathrm{mm}^{2}}{1.25} \\
  &= 1161.6\,\mathrm{kN}
\end{aligned}
$$

##### Sur l’âme

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{20\,\mathrm{kN}}{2} = 10\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : Cisaillement à travers la file de trous**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(130\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 688\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 688\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 145.9\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : aire de cisaillement, sans déduction des trous**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 90\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 720\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 720\,\mathrm{mm}^{2}}{1.25} \\
  &= 314.9\,\mathrm{kN}
\end{aligned}
$$

**Couvre-joint sur l’âme : force dans l’un des 2**

$$
F_{N,Ed,S} = \frac{N_{Ed}}{m} = \frac{12.2\,\mathrm{kN}}{2} = 6.1\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous traction**

$$
A_{t,S,N} = \left(l_{t,S,N} - n_{t,S,N} \cdot d_0\right) \cdot t_S = \left(50\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 224\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : aire de cisaillement, sans déduction des trous**

$$
A_{v,S,N} = l_{v,S,N} \cdot t_S = 200\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : un bloc s’arrache, sous traction** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,N} &= \frac{0.9 \cdot f_u \cdot A_{t,S,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 224\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 344.6\,\mathrm{kN}
\end{aligned}
$$

**Les deux ensemble, linéairement**

$$
\eta_{S,net} = \frac{F_{V,Ed,S}}{V_{Rd,S,v}} + \frac{F_{N,Ed,S}}{R_{Rd,S,N}} = \frac{10\,\mathrm{kN}}{145.9\,\mathrm{kN}} + \frac{6.1\,\mathrm{kN}}{344.6\,\mathrm{kN}} = 0.086
$$

**Couvre-joint sur l’âme : aire sans les trous, les 2 ensemble**

$$
A_{net} = 1376\,\mathrm{mm}^{2}
$$

**Couvre-joint sur l’âme : traction dans la file de trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1376\,\mathrm{mm}^{2}}{1.25} = 505.3\,\mathrm{kN}
$$

**Couvre-joint sur l’âme : module de résistance sans les trous, les 2 ensemble**

$$
W_{net} = 37.9\,\mathrm{cm}^{3}
$$

**Couvre-joint sur l’âme : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 37.9\,\mathrm{cm}^{3}}{1.25} = 13.9\,\mathrm{kNm}
$$

**Les deux ensemble, linéairement**

$$
\eta_{S,M} = \frac{N_{Ed}}{N_{Rd,net}} + \frac{M_{Ed}}{M_{Rd,net}} = \frac{12.2\,\mathrm{kN}}{505.3\,\mathrm{kN}} + \frac{2.4\,\mathrm{kNm}}{13.9\,\mathrm{kNm}} = 0.197
$$

**Âme de la colonne : Cisaillement à travers la file de trous**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w = \left(170\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**Âme de la colonne : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 240.4\,\mathrm{kN}
$$

**Âme de la colonne : un bloc s’arrache, sous traction**

$$
A_{t,w,N} = \left(l_{t,w,N} - n_{t,w,N} \cdot d_0\right) \cdot t_w = \left(50\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 252\,\mathrm{mm}^{2}
$$

**Âme de la colonne : aire de cisaillement, sans déduction des trous**

$$
A_{v,w,N} = l_{v,w,N} \cdot t_w = 200\,\mathrm{mm} \cdot 9\,\mathrm{mm} = 1800\,\mathrm{mm}^{2}
$$

**Âme de la colonne : un bloc s’arrache, sous traction** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,N} &= \frac{0.9 \cdot f_u \cdot A_{t,w,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 252\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1800\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.7\,\mathrm{kN}
\end{aligned}
$$

**Les deux ensemble, linéairement**

$$
\eta_{w,net} = \frac{V_{Ed}}{V_{Rd,w,v}} + \frac{N_{Ed}}{R_{Rd,w,N}} = \frac{20\,\mathrm{kN}}{240.4\,\mathrm{kN}} + \frac{12.2\,\mathrm{kN}}{387.7\,\mathrm{kN}} = 0.115
$$

**Degré de conformité**

$$
\alpha_{net,\text{Wind hebt ab}} = \frac{1}{\eta_{S,M}} = \frac{1}{0.197} = 5.07 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : GZT (le degré de conformité le plus faible).

### Contrainte dans la tôle

#### Contrainte dans la tôle – GZT

##### Dans les deux couvre-joints sur l’âme

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{0\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1.67\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} = 37.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{20\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} = 9.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(37.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(9.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 40.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 40.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Dans le couvre-joint extérieur

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot b_L} + \frac{6 \cdot M_{Ed}}{t \cdot \left(b_L\right)^{2}} = \frac{126.1\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{12\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot b_L} = \frac{10\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 4.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(52.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(4.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 53\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 53\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{53\,\mathrm{N}/\mathrm{mm}^{2}} = 6.38 \quad \Rightarrow \quad \text{satisfait}
$$

#### Contrainte dans la tôle – Soulèvement par le vent

##### Dans les deux couvre-joints sur l’âme

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{12.2\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} = 28.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{20\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} = 9.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(28.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(9.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 32.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 32.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{Wind hebt ab}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{32.7\,\mathrm{N}/\mathrm{mm}^{2}} = 10.34 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : GZT (le degré de conformité le plus faible).

### Traction dans l’aile au joint

#### Traction dans l’aile au joint – GZT

**Moment au trou le plus éloigné, au plus**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 25\,\mathrm{kNm} + 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} = 28.2\,\mathrm{kNm}
$$

**Force dans l’aile tendue** *(par défaut)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.067\right) \cdot 28.2\,\mathrm{kNm}}{185\,\mathrm{mm}} = 142.2\,\mathrm{kN}
$$

**L’aile entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 1014.3\,\mathrm{kN}
$$

**Aile sans les trous**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**L’aile se déchire à travers les trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{1.25} = 859.2\,\mathrm{kN}
$$

**Force dans l’aile contre résistance**

$$
F_{f,Ed} = 142.2\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 859.2\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Nf,\text{GZT}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{859.2\,\mathrm{kN}}{142.2\,\mathrm{kN}} = 6.04 \quad \Rightarrow \quad \text{satisfait}
$$

#### Traction dans l’aile au joint – Soulèvement par le vent

**Moment au trou le plus éloigné, au plus**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 15\,\mathrm{kNm} + 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} = 18.2\,\mathrm{kNm}
$$

**Force dans l’aile tendue** *(par défaut)*

$$
\begin{aligned}
  F_{f,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 18.2\,\mathrm{kNm}}{185\,\mathrm{mm}} + \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 115.7\,\mathrm{kN}
\end{aligned}
$$

**L’aile entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 1014.3\,\mathrm{kN}
$$

**Aile sans les trous**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**L’aile se déchire à travers les trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{1.25} = 859.2\,\mathrm{kN}
$$

**Force dans l’aile contre résistance**

$$
F_{f,Ed} = 115.7\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 859.2\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Nf,\text{Wind hebt ab}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{859.2\,\mathrm{kN}}{115.7\,\mathrm{kN}} = 7.43 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : GZT (le degré de conformité le plus faible).

### Compression dans les couvre-joints

#### Compression dans les couvre-joints – GZT

##### Dans le couvre-joint extérieur

**Force dans l’aile comprimée** *(par défaut)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} = \frac{\left(1 - 0.067\right) \cdot 25\,\mathrm{kNm}}{185\,\mathrm{mm}} = 126.1\,\mathrm{kN}
$$

**Contrainte de compression dans le couvre-joint**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{126.1\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Élancement réduit entre les boulons** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.302
$$

**Réduction selon la courbe de flambage c** *(SIA 263:2013, 4.5.1.4, (8); tableau 8)*

$$
\chi_{L} = 0.948
$$

**Contrainte de compression à laquelle il flambe** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.948 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de compression contre contrainte de flambage**

$$
\sigma_{L,Ed} = 52.5\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Dans les couvre-joints sur l’âme

**Plus grande contrainte de compression dans les deux couvre-joints**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1.67\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} \\
  &= 37.1\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Élancement réduit entre les boulons** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.453
$$

**Réduction selon la courbe de flambage c** *(SIA 263:2013, 4.5.1.4, (8); tableau 8)*

$$
\chi_{S} = 0.869
$$

**Contrainte de compression à laquelle il flambe** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.869 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de compression contre contrainte de flambage**

$$
\sigma_{S,Ed} = 37.1\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{NL,\text{GZT}} = \frac{\sigma_{L,Rd}}{\sigma_{L,Ed}} = \frac{320.5\,\mathrm{N}/\mathrm{mm}^{2}}{52.5\,\mathrm{N}/\mathrm{mm}^{2}} = 6.10 \quad \Rightarrow \quad \text{satisfait}
$$

#### Compression dans les couvre-joints – Soulèvement par le vent

##### Dans le couvre-joint extérieur

**Force dans l’aile comprimée** *(par défaut)*

$$
\begin{aligned}
  F_{D,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 15\,\mathrm{kNm}}{185\,\mathrm{mm}} - \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 51.7\,\mathrm{kN}
\end{aligned}
$$

**Contrainte de compression dans le couvre-joint**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{51.7\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 21.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Élancement réduit entre les boulons** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.302
$$

**Réduction selon la courbe de flambage c** *(SIA 263:2013, 4.5.1.4, (8); tableau 8)*

$$
\chi_{L} = 0.948
$$

**Contrainte de compression à laquelle il flambe** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.948 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de compression contre contrainte de flambage**

$$
\sigma_{L,Ed} = 21.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Dans les couvre-joints sur l’âme

**Plus grande contrainte de compression dans les deux couvre-joints**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} \\
  &= 22.3\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Élancement réduit entre les boulons** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.453
$$

**Réduction selon la courbe de flambage c** *(SIA 263:2013, 4.5.1.4, (8); tableau 8)*

$$
\chi_{S} = 0.869
$$

**Contrainte de compression à laquelle il flambe** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.869 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de compression contre contrainte de flambage**

$$
\sigma_{S,Ed} = 22.3\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{NL,\text{Wind hebt ab}} = \frac{\sigma_{S,Rd}}{\sigma_{S,Ed}} = \frac{293.7\,\mathrm{N}/\mathrm{mm}^{2}}{22.3\,\mathrm{N}/\mathrm{mm}^{2}} = 13.18 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : GZT (le degré de conformité le plus faible).

### Contact au joint

#### Contact au joint – GZT

**Les pièces sont en contact sur la section entière** *(SIA 263:2013, 6.5.2.1)*

$$
N_{K,Rd} = A \cdot f_{yd} = 7808\,\mathrm{mm}^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 2639.9\,\mathrm{kN}
$$

**Les couvre-joints tiennent au moins cela transversalement, dans chaque direction** *(SIA 263:2013, 6.5.2.2)*

$$
V_{Q} = 0.025 \cdot N_{Ed} = 0.025 \cdot 800\,\mathrm{kN} = 20\,\mathrm{kN}
$$

**Compression au contact contre résistance**

$$
N_{Ed} = 800\,\mathrm{kN} \quad \le \quad N_{K,Rd} = 2639.9\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{NK,\text{GZT}} = \frac{N_{K,Rd}}{N_{Ed}} = \frac{2639.9\,\mathrm{kN}}{800\,\mathrm{kN}} = 3.30 \quad \Rightarrow \quad \text{satisfait}
$$

#### Contact au joint – Soulèvement par le vent

Pas d’action → pas de vérification.

Déterminant : GZT (le degré de conformité le plus faible).

### Vis à filetage total : Poutre secondaire avec vis inclinées

**Largeur de la poutre secondaire**

$$
b = 140\,\mathrm{mm}
$$

**Hauteur de la poutre secondaire**

$$
h = 200\,\mathrm{mm}
$$

**Largeur de la poutre principale**

$$
b_2 = 140\,\mathrm{mm}
$$

**Hauteur de la poutre principale**

$$
h_2 = 240\,\mathrm{mm}
$$

**Du haut de la poutre principale au haut de la poutre secondaire**

$$
o = 0\,\mathrm{mm}
$$

**Inclinaison entre la vis et l’axe de la poutre secondaire**

$$
\alpha = 45{}^{\circ}
$$

**Filetage dans la poutre secondaire, le long de la vis**

$$
l_1 = 120\,\mathrm{mm}
$$

**Filetage dans la poutre principale, le long de la vis**

$$
l_2 = 120\,\mathrm{mm}
$$

**Résistance en traction d’une vis, en valeur de dimensionnement**

$$
R_{t,d} = 12\,\mathrm{kN}
$$

**Résistance au flambage d’une vis dans le bois, en valeur de dimensionnement**

$$
R_{k,d} = 7\,\mathrm{kN}
$$

**Distance minimale entre deux vis qui se croisent**

$$
a_{x,min} = 12\,\mathrm{mm}
$$

**Distance minimale du bois de bout au centre du filetage**

$$
a_{e,min} = 40\,\mathrm{mm}
$$

**Paires côte à côte**

$$
n_y = 2
$$

**Entraxe des vis de même direction, côte à côte**

$$
a_y = 56\,\mathrm{mm}
$$

**Distance entre les deux vis d’une paire, là où elles se croisent**

$$
c = 12\,\mathrm{mm}
$$

**Paires superposées**

$$
n_z = 1
$$

**Entraxe des rangées superposées, mesuré dans le joint**

$$
a_z = 70\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

**Diamètre nominal des vis**

$$
d = 8\,\mathrm{mm}
$$

#### Forme

Poutre secondaire 140 × 200 mm en GL24h, dont l’extrémité bute contre une poutre principale 140 × 240 mm en GL24h. V et N agissent dans le joint, au milieu des vis.

4 vis à filetage total ⌀8, filetage d’au moins 240 mm : 120 mm dans la poutre secondaire et 120 mm dans la poutre principale.

> **Hypothèse:** Le diamètre à fond de filet mesure 0.6 à 0.75 du diamètre nominal : la tenue à l’arrachement selon la norme ne vaut que dans ce cas.

> **Hypothèse:** Chaque vis n’agit que dans son axe, et toutes celles de même direction également. Le frottement dans le joint ne compte pas.

#### Non vérifié

La poutre principale en torsion : la poutre secondaire n’est fixée que d’un côté.

Les bois à côté de l’assemblage, y compris l’effort tranchant dans la poutre secondaire.

Jusqu’où la poutre principale continue à côté des vis : il faut dix diamètres jusqu’à son extrémité.

Fatigue, séisme et incendie.

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

##### La poutre secondaire

**Du bord sollicité jusqu’à l’élément de fixation le plus éloigné** *(SIA 265:2012, annexe D.2, (140))*

$$
a = 142\,\mathrm{mm}
$$

**Part de la hauteur**

$$
a/h = \frac{a}{h} = \frac{142\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.712
$$

> **Hypothèse:** À partir de a/h = 0.7, aucun renforcement contre la traction perpendiculaire au fil n’est nécessaire (selon indication, déduit de l’annexe D.2).

##### La poutre principale

**Du bord sollicité jusqu’à l’élément de fixation le plus éloigné** *(SIA 265:2012, annexe D.2, (140))*

$$
a = 182\,\mathrm{mm}
$$

**Part de la hauteur**

$$
a/h = \frac{a}{h_2} = \frac{182\,\mathrm{mm}}{240\,\mathrm{mm}} = 0.76
$$

> **Hypothèse:** À partir de a/h = 0.7, aucun renforcement contre la traction perpendiculaire au fil n’est nécessaire (selon indication, déduit de l’annexe D.2).

L’assemblage s’étend sur 71 % de la hauteur : dès 70 %, aucun renforcement n’est nécessaire.

### Filetage dans le bois

#### Filetage dans le bois – GZT

**Effort dans la vis la plus chargée**

$$
\begin{aligned}
  F_{ax,Ed} &= \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha} \\
  &= \frac{12\,\mathrm{kN}}{2 \cdot 2 \cdot \sin 45{}^{\circ}} + \frac{0\,\mathrm{kN}}{2 \cdot 2 \cdot \cos 45{}^{\circ}} \\
  &= 4.24\,\mathrm{kN}
\end{aligned}
$$

**Toutes les vis de l’assemblage** *(SIA 265:2012, 6.5.3.5, (103))*

$$
n_{tot} = 4
$$

##### La poutre secondaire

**Tenue à l’arrachement perpendiculairement au fil** *(SIA 265:2012, 6.5.3.7, (106))*

$$
\begin{aligned}
  f_{ax,k} &= 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \\
  &= 0.52 \cdot \left(8\right)^{-0.5} \cdot \left(120\right)^{-0.1} \cdot \left(380\right)^{0.8} \cdot \min\left(\frac{8}{8};\ 1\right) \\
  &= 13.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ l_1\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Inclinaison entre la vis et le fil** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\alpha_F = 45{}^{\circ}
$$

**Tenue au cisaillement le long du filetage, avec cette inclinaison** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\begin{aligned}
  f_{v,\alpha,d} &= \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)} \\
  &= \frac{0.62 \cdot 13.2\,\mathrm{N}/\mathrm{mm}^{2}}{\pi \cdot \left(\sin^{2} 45{}^{\circ} + 1.2 \cdot \cos^{2} 45{}^{\circ}\right)} \\
  &= 2.37\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Ce que tient le filetage d’une vis, à l’arrachement et à l’enfoncement** *(SIA 265:2012, 6.5.3.5, (103))*

$$
\begin{aligned}
  R_{ax,1,d} &= \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d} \\
  &= 1 \cdot \left(4\right)^{-0.1} \cdot \pi \cdot 8\,\mathrm{mm} \cdot 120\,\mathrm{mm} \cdot 2.37\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 6.21\,\mathrm{kN}
\end{aligned}
$$

**Effort contre résistance d’une vis**

$$
F_{ax,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{ax,1,d} = 6.21\,\mathrm{kN}
$$

##### La poutre principale

**Tenue à l’arrachement perpendiculairement au fil** *(SIA 265:2012, 6.5.3.7, (106))*

$$
\begin{aligned}
  f_{ax,k} &= 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_2\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \\
  &= 0.52 \cdot \left(8\right)^{-0.5} \cdot \left(120\right)^{-0.1} \cdot \left(380\right)^{0.8} \cdot \min\left(\frac{8}{8};\ 1\right) \\
  &= 13.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ l_2\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Inclinaison entre la vis et le fil** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\alpha_F = 90{}^{\circ}
$$

**Tenue au cisaillement le long du filetage, avec cette inclinaison** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\begin{aligned}
  f_{v,\alpha,d} &= \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)} \\
  &= \frac{0.62 \cdot 13.2\,\mathrm{N}/\mathrm{mm}^{2}}{\pi \cdot \left(\sin^{2} 90{}^{\circ} + 1.2 \cdot \cos^{2} 90{}^{\circ}\right)} \\
  &= 2.6\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Ce que tient le filetage d’une vis, à l’arrachement et à l’enfoncement** *(SIA 265:2012, 6.5.3.5, (103))*

$$
\begin{aligned}
  R_{ax,1,d} &= \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_2 \cdot f_{v,\alpha,d} \\
  &= 1 \cdot \left(4\right)^{-0.1} \cdot \pi \cdot 8\,\mathrm{mm} \cdot 120\,\mathrm{mm} \cdot 2.6\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 6.84\,\mathrm{kN}
\end{aligned}
$$

**Effort contre résistance d’une vis**

$$
F_{ax,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{ax,1,d} = 6.84\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Rax,\text{GZT}} = \frac{R_{ax,1,d}}{F_{ax,Ed}} = \frac{6.21\,\mathrm{kN}}{4.24\,\mathrm{kN}} = 1.46 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction et flambage des vis

#### Traction et flambage des vis – GZT

Résistances de la vis selon : angenommen, für das Beispiel.

**Plus grande traction dans une vis contre sa résistance en traction**

$$
F_{ax,t,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{t,d} = 12\,\mathrm{kN}
$$

**Plus grande compression dans une vis contre sa résistance au flambage**

$$
F_{ax,c,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{k,d} = 7\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Rt,\text{GZT}} = \frac{R_{k,d}}{F_{ax,c,Ed}} = \frac{7\,\mathrm{kN}}{4.24\,\mathrm{kN}} = 1.65 \quad \Rightarrow \quad \text{satisfait}
$$

### Tôles perforées : Barre tendue avec tôles perforées

**Longueur d’un clou**

$$
l = 50\,\mathrm{mm}
$$

**Rangées superposées**

$$
n_1 = 5
$$

**L’une derrière l’autre, parallèlement au fil**

$$
n_2 = 4
$$

**Entraxe entre elles, parallèlement au fil** *(SIA 265:2012, 6.4.2.1.3, tableau 24)*

$$
a_1 = 40\,\mathrm{mm}
$$

**Entraxe des rangées perpendiculairement au fil** *(SIA 265:2012, 6.4.2.1.3, tableau 24)*

$$
a_2 = 20\,\mathrm{mm}
$$

**Des premières broches au bois de bout** *(SIA 265:2012, 6.4.2.1.3, tableau 24)*

$$
a_3 = 60\,\mathrm{mm}
$$

**Largeur du bois**

$$
b = 120\,\mathrm{mm}
$$

**Hauteur du bois**

$$
h = 200\,\mathrm{mm}
$$

**De l’articulation au bois de bout**

$$
u = 5\,\mathrm{mm}
$$

**Épaisseur d’une tôle**

$$
t = 2\,\mathrm{mm}
$$

**Diamètre des trous dans la tôle**

$$
d_0 = 5\,\mathrm{mm}
$$

**Entraxe des trous dans la tôle, dans les deux directions**

$$
a_L = 20\,\mathrm{mm}
$$

**Distance dans la tôle jusqu’à son extrémité**

$$
e_x = 10\,\mathrm{mm}
$$

**Distance au bord dans la tôle, en haut et en bas**

$$
e_z = 10\,\mathrm{mm}
$$

**Diamètre des tiges**

$$
d = 4\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

**Résistance à la traction des clous, au moins** *(SIA 265:2012, 6.4.1.1)*

$$
f_{u,k} = 600\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

GL24h, 120 × 200 mm, entre deux tôles perforées de 2.0 mm, avec 20 clous annelés 4.0 × 50 de chaque côté.

**Bras de levier entre l’articulation et les tiges** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 5\,\mathrm{mm} + 60\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 40\,\mathrm{mm}}{2} = 125\,\mathrm{mm}
$$

> **Hypothèse:** Les clous sont enfoncés sans préperçage, perpendiculairement au fil. Ils ont une résistance à la traction d’au moins 600 N/mm² et des anneaux sur 8 diamètres (SIA 265:2012, 6.4.1.1).

**Module de déplacement par clou et par joint, parallèlement au fil** *(SIA 265:2012, 6.4.2.1.5, tableau 25)*

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} = 120 \cdot \left(4\right)^{1.7} = 1267\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**De tout l’assemblage, avec l’humidité du bois – pour un ressort dans le système de poutres** *(SIA 265:2012, 6.4.2.1.5, tableau 25)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 20 \cdot 2 \cdot 1267\,\mathrm{N}/\mathrm{mm} = 50.7\,\mathrm{MN}/\mathrm{m}
$$

#### Non vérifié

Comment les tôles sont fixées de l’autre côté.

Le flambage des tôles en compression.

Le bois à côté de l’assemblage, y compris son flambage et son déversement.

Dans un treillis calculé avec des articulations, la réduction pour la flexion des barres (SIA 265:2012, 5.3.6.2.2).

Fatigue, séisme et incendie.

### Clous dans le bois

#### Clous dans le bois – GZT

**Part le long de la barre, due à N et M** *(par défaut)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{30\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 40\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 1.5\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(par défaut)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force à l’endroit le plus sollicité, pour deux clous**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(1.5\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 1.5\,\mathrm{kN}
$$

**Profondeur d’un clou dans le bois**

$$
s = l - t = 50\,\mathrm{mm} - 2\,\mathrm{mm} = 48\,\mathrm{mm}
$$

**Parallèlement au fil : dès 12 diamètres de profondeur, avec une tôle épaisse** *(SIA 265:2012, 6.4.2.1.1, tableau 22)*

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} = 161 \cdot \left(4\right)^{1.7} = 1700\,\mathrm{N} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Plusieurs l’une derrière l’autre portent chacune moins** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{40\,\mathrm{mm}}{10 \cdot 4\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.871
\end{aligned}
$$

**Résistance d’un endroit : deux clous, un de chaque côté** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d} = 2 \cdot 1 \cdot 0.871 \cdot 1700\,\mathrm{N} = 2.96\,\mathrm{kN}
$$

**Force contre résistance d’un endroit**

$$
F_{Ed} = 1.5\,\mathrm{kN} \quad \le \quad R_d = 2.96\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{2.96\,\mathrm{kN}}{1.5\,\mathrm{kN}} = 1.97 \quad \Rightarrow \quad \text{satisfait}
$$

### Bois dans l’assemblage

#### Bois dans l’assemblage – GZT

**Section : les clous jusqu’à 5 mm sans préperçage ne l’affaiblissent pas** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 120\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 24000\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 24000\,\mathrm{mm}^{2} = 288\,\mathrm{kN}
$$

**Portance locale parallèlement au fil, non prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Profondeur du bloc qui s’arrache de chaque côté** *(par défaut)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 48\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Sa largeur, à côté des clous**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(5 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 64\,\mathrm{mm}
$$

**Les deux blocs tiennent à l’arrière en traction** *(par défaut)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 2 \cdot 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 64\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 16\,\mathrm{kN}
$$

**Sa longueur jusqu’au bois de bout, à côté des clous**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Ou en cisaillement, au fond et sur les deux flancs** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(64\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 40.5\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{40.5\,\mathrm{kN}}{30\,\mathrm{kN}} = 1.35 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

Pas d’action → pas de vérification.

### Pression latérale

Toutes les forces ici valent pour la tôle la plus sollicitée : elle reçoit 50 % du total.

#### Pression latérale – GZT

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{15\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 40\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0.75\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Tôle : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{10\,\mathrm{mm}}{5\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 4\,\mathrm{mm} \cdot 2\,\mathrm{mm} \\
  &= 5.5\,\mathrm{kN}
\end{aligned}
$$

**Tôle : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{10\,\mathrm{mm}}{5\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 4\,\mathrm{mm} \cdot 2\,\mathrm{mm} \\
  &= 5.5\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{5.5\,\mathrm{kN}}{0.75\,\mathrm{kN}} = 7.40 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture à travers les trous

Toutes les forces ici valent pour la tôle la plus sollicitée : elle reçoit 50 % du total.

#### Rupture à travers les trous – GZT

**Tôle : un bloc s’arrache, sous traction**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(80\,\mathrm{mm} - 4 \cdot 5\,\mathrm{mm}\right) \cdot 2\,\mathrm{mm} = 120\,\mathrm{mm}^{2}
$$

**Tôle : un bloc s’arrache, sous traction**

$$
A_{v,p,N} = \left(l_{v,p,N} - n_{v,p,N} \cdot d_0\right) \cdot t_p = \left(260\,\mathrm{mm} - 13 \cdot 5\,\mathrm{mm}\right) \cdot 2\,\mathrm{mm} = 390\,\mathrm{mm}^{2}
$$

**Tôle : un bloc s’arrache, sous traction** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 390\,\mathrm{mm}^{2}}{1.25} \\
  &= 108\,\mathrm{kN}
\end{aligned}
$$

**Tôle : aire sans les trous**

$$
A_{net} = 150\,\mathrm{mm}^{2}
$$

**Tôle : traction dans la file de trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm}^{2}}{1.25} = 55.1\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{55.1\,\mathrm{kN}}{15\,\mathrm{kN}} = 3.67 \quad \Rightarrow \quad \text{satisfait}
$$

### Contrainte dans la tôle

Toutes les forces ici valent pour la tôle la plus sollicitée : elle reçoit 50 % du total.

#### Contrainte dans la tôle – GZT

**Une tôle perforée ne porte qu’entre les trous** *(par défaut)*

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right) = 2\,\mathrm{mm} \cdot \left(1 - \frac{5\,\mathrm{mm}}{20\,\mathrm{mm}}\right) = 1.5\,\mathrm{mm}
$$

**Contrainte normale maximale dans la tôle**

$$
\begin{aligned}
  \sigma_{Ed} &= \frac{N_{Ed}}{t_{ef} \cdot h_p} + \frac{6 \cdot M_{Ed}}{t_{ef} \cdot \left(h_p\right)^{2}} \\
  &= \frac{15\,\mathrm{kN}}{1.5\,\mathrm{mm} \cdot 100\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{1.5\,\mathrm{mm} \cdot \left(100\,\mathrm{mm}\right)^{2}} \\
  &= 100\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t_{ef} \cdot h_p} = \frac{0\,\mathrm{kN}}{1.5\,\mathrm{mm} \cdot 100\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(100\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 100\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte de comparaison contre limite d’écoulement**

$$
\sigma_{v,Ed} = 100\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degré de conformité**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{N}/\mathrm{mm}^{2}} = 3.38 \quad \Rightarrow \quad \text{satisfait}
$$

### Couvre-joints cloués : Barre tendue avec couvre-joints cloués

**Longueur d’un clou**

$$
l = 100\,\mathrm{mm}
$$

**Rangées superposées**

$$
n_1 = 6
$$

**L’une derrière l’autre, parallèlement au fil**

$$
n_2 = 4
$$

**Entraxe entre elles, parallèlement au fil** *(SIA 265:2012, 6.4.2.1.3, tableau 24)*

$$
a_1 = 40\,\mathrm{mm}
$$

**Entraxe des rangées perpendiculairement au fil** *(SIA 265:2012, 6.4.2.1.3, tableau 24)*

$$
a_2 = 20\,\mathrm{mm}
$$

**Des premières broches au bois de bout** *(SIA 265:2012, 6.4.2.1.3, tableau 24)*

$$
a_3 = 60\,\mathrm{mm}
$$

**Largeur du bois**

$$
b = 100\,\mathrm{mm}
$$

**Hauteur du bois**

$$
h = 200\,\mathrm{mm}
$$

**Du milieu de l’aboutage au bois de bout**

$$
u = 0\,\mathrm{mm}
$$

**Épaisseur d’un couvre-joint**

$$
t_L = 40\,\mathrm{mm}
$$

**Diamètre des tiges**

$$
d = 4\,\mathrm{mm}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

**Résistance à la traction des clous, au moins** *(SIA 265:2012, 6.4.1.1)*

$$
f_{u,k} = 600\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Forme

GL24h, 100 × 200 mm, entre deux couvre-joints en GL24h de 40 mm. À travers chaque couvre-joint passent 24 clous lisses 4.0 × 100 de chaque côté de l’aboutage.

Au déplacement s’ajoute le jeu initial, environ 0.5 à 1 mm (SIA 265:2012, 6.4.2.1.4).

**Bras de levier du milieu de l’aboutage aux clous** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 0\,\mathrm{mm} + 60\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 40\,\mathrm{mm}}{2} = 120\,\mathrm{mm}
$$

> **Hypothèse:** Les clous sont enfoncés sans préperçage, perpendiculairement au fil, et ont une résistance à la traction d’au moins 600 N/mm² (SIA 265:2012, 6.4.1.1). Que les barres s’appuient l’une contre l’autre ne compte pas.

**Module de déplacement par clou et par joint, parallèlement au fil** *(SIA 265:2012, 6.4.2.1.5, tableau 25)*

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} = 60 \cdot \left(4\right)^{1.7} = 633\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**D’un côté, avec l’humidité du bois – l’aboutage entier est deux fois moins rigide** *(SIA 265:2012, 6.4.2.1.5, tableau 25)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 24 \cdot 2 \cdot 633\,\mathrm{N}/\mathrm{mm} = 30.4\,\mathrm{MN}/\mathrm{m}
$$

#### Non vérifié

Le flambage des couvre-joints en compression.

Le bois à côté de l’assemblage, y compris son flambage et son déversement.

Dans un treillis calculé avec des articulations, la réduction pour la flexion des barres (SIA 265:2012, 5.3.6.2.2).

Fatigue, séisme et incendie.

### Clous dans le bois

#### Clous dans le bois – GZT

**Part le long de la barre, due à N et M** *(par défaut)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{30\,\mathrm{kN}}{24} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{76000\,\mathrm{mm}^{2}} = 1.25\,\mathrm{kN}
$$

**Part perpendiculaire à la barre, due à V et M** *(par défaut)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{24} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{76000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force à l’endroit le plus sollicité, pour deux clous**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(1.25\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 1.25\,\mathrm{kN}
$$

**Profondeur d’un clou dans le bois**

$$
s = l - t_L = 100\,\mathrm{mm} - 40\,\mathrm{mm} = 60\,\mathrm{mm}
$$

**Identique, quel que soit l’angle avec le fil** *(SIA 265:2012, 6.4.2.1.1, tableau 22)*

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} = 92 \cdot \left(4\right)^{1.7} = 971\,\mathrm{N} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Plusieurs l’une derrière l’autre portent chacune moins** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{40\,\mathrm{mm}}{10 \cdot 4\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.871
\end{aligned}
$$

**Résistance d’un endroit : deux clous, un de chaque côté** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d} = 2 \cdot 1 \cdot 0.871 \cdot 971\,\mathrm{N} = 1.69\,\mathrm{kN}
$$

**Force contre résistance d’un endroit**

$$
F_{Ed} = 1.25\,\mathrm{kN} \quad \le \quad R_d = 1.69\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{1.69\,\mathrm{kN}}{1.25\,\mathrm{kN}} = 1.35 \quad \Rightarrow \quad \text{satisfait}
$$

### Bois dans l’assemblage

#### Bois dans l’assemblage – GZT

##### Un couvre-joint

**Section : les clous jusqu’à 5 mm sans préperçage ne l’affaiblissent pas** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 40\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 8000\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 8000\,\mathrm{mm}^{2} = 96\,\mathrm{kN}
$$

**La force agit à l’interface : cela fléchit le bois latéralement** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 15\,\mathrm{kN} \cdot \frac{40\,\mathrm{mm}}{2} = 0.3\,\mathrm{kNm}
$$

**Résistance à la flexion latérale de la section nette** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{40\,\mathrm{mm} \cdot 8000\,\mathrm{mm}^{2}}{6} = 0.85\,\mathrm{kNm}
$$

**Les deux ensemble, linéairement**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{15\,\mathrm{kN}}{96\,\mathrm{kN}} + \frac{0.3\,\mathrm{kNm}}{0.85\,\mathrm{kNm}} = 0.508
$$

**Portance locale parallèlement au fil, non prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Profondeur du bloc qui s’arrache** *(par défaut)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot t_L;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 40\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Sa largeur, à côté des clous**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(6 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 80\,\mathrm{mm}
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 10\,\mathrm{kN}
$$

**Sa longueur jusqu’au bois de bout, à côté des clous**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Ou en cisaillement, au fond et sur les deux flancs** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(80\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 24.1\,\mathrm{kN}
\end{aligned}
$$

##### La barre

**Section : les clous jusqu’à 5 mm sans préperçage ne l’affaiblissent pas** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 100\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 20000\,\mathrm{mm}^{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 20000\,\mathrm{mm}^{2} = 240\,\mathrm{kN}
$$

**Portance locale parallèlement au fil, non prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
\end{aligned}
$$

**Profondeur du bloc qui s’arrache de chaque côté** *(par défaut)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 60\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Sa largeur, à côté des clous**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(6 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 80\,\mathrm{mm}
$$

**Les deux blocs tiennent à l’arrière en traction** *(par défaut)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 2 \cdot 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 20\,\mathrm{kN}
$$

**Sa longueur jusqu’au bois de bout, à côté des clous**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Ou en cisaillement, au fond et sur les deux flancs** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(80\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 48.2\,\mathrm{kN}
\end{aligned}
$$

**Degré de conformité**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{24.1\,\mathrm{kN}}{15\,\mathrm{kN}} = 1.61 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

##### Un couvre-joint

##### La barre

Pas d’action → pas de vérification.

### Sabot de charpente : Poutre secondaire dans un sabot de charpente

**Largeur de la poutre secondaire**

$$
b = 100\,\mathrm{mm}
$$

**Hauteur de la poutre secondaire**

$$
h = 200\,\mathrm{mm}
$$

**Largeur de la poutre principale**

$$
b_2 = 140\,\mathrm{mm}
$$

**Hauteur de la poutre principale**

$$
h_2 = 240\,\mathrm{mm}
$$

**Du haut de la poutre principale au haut de la poutre secondaire**

$$
o = 0\,\mathrm{mm}
$$

**Hauteur du sabot de charpente, depuis le fond**

$$
h_S = 150\,\mathrm{mm}
$$

**Du bas de la poutre secondaire au clou le plus haut**

$$
z_o = 130\,\mathrm{mm}
$$

**Du bas de la poutre secondaire au clou le plus bas**

$$
z_u = 20\,\mathrm{mm}
$$

**Résistance à une charge vers le bas** *(par défaut)*

$$
R_{ab,k} = 20\,\mathrm{kN}
$$

**Résistance au soulèvement** *(par défaut)*

$$
R_{auf,k} = 0\,\mathrm{kN}
$$

**Résistance à la traction le long de la poutre secondaire** *(par défaut)*

$$
R_{N,k} = 0\,\mathrm{kN}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

#### Forme

Poutre secondaire 100 × 200 mm en GL24h, dont l’extrémité repose dans un sabot de charpente contre une poutre principale 140 × 240 mm en GL24h. V et N agissent dans le joint.

Le sabot a 150 mm de hauteur, ses clous se trouvent de 20 à 130 mm au-dessus du bas de la poutre secondaire.

> **Hypothèse:** Les indications du fournisseur du sabot font foi (SIA 265:2012, 8.6) : ses résistances comprennent la tôle, les clous et la pression sur le fond du sabot.

#### Non vérifié

Si les clous, les bois et la pose sont conformes à la fiche technique du sabot.

La poutre principale en torsion : la poutre secondaire n’est fixée que d’un côté.

Une force transversale à la poutre secondaire.

Les bois à côté de l’assemblage, y compris l’effort tranchant dans la poutre secondaire.

Fatigue, séisme et incendie.

### Ferrure selon fiche technique

#### Ferrure selon fiche technique – GZT

Résistances selon : angenommen, für das Beispiel.

**Ce que le sabot porte vers le bas** *(SIA 265:2012, 2.2.1, (1); tableau 1)*

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7} = \frac{1 \cdot 20\,\mathrm{kN}}{1.7} = 11.76\,\mathrm{kN}
$$

**Force contre résistance**

$$
V_{Ed} = 8\,\mathrm{kN} \quad \le \quad R_{ab,d} = 11.76\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Rp,\text{GZT}} = \frac{R_{ab,d}}{V_{Ed}} = \frac{11.76\,\mathrm{kN}}{8\,\mathrm{kN}} = 1.47 \quad \Rightarrow \quad \text{satisfait}
$$

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – GZT

##### La poutre principale

**Du bord sollicité jusqu’à l’élément de fixation le plus éloigné** *(SIA 265:2012, annexe D.2, (140))*

$$
a = 170\,\mathrm{mm}
$$

**Part de la hauteur**

$$
a/h = \frac{a}{h_2} = \frac{170\,\mathrm{mm}}{240\,\mathrm{mm}} = 0.708
$$

> **Hypothèse:** À partir de a/h = 0.7, aucun renforcement contre la traction perpendiculaire au fil n’est nécessaire (selon indication, déduit de l’annexe D.2).

L’assemblage s’étend sur 71 % de la hauteur : dès 70 %, aucun renforcement n’est nécessaire.

### Compression entre les bois

#### Compression entre les bois – GZT

Pas d’action → pas de vérification.

### Équerres : Poutre avec deux équerres

**Largeur du bois supérieur**

$$
b = 100\,\mathrm{mm}
$$

**Hauteur du bois supérieur**

$$
h = 200\,\mathrm{mm}
$$

**Résistance du renforcement contre la traction perpendiculaire au fil, en valeur de dimensionnement**

$$
R_{90,d} = 5\,\mathrm{kN}
$$

**Largeur du bois inférieur**

$$
b_2 = 140\,\mathrm{mm}
$$

**Hauteur du bois inférieur**

$$
h_2 = 200\,\mathrm{mm}
$$

**Du joint entre les bois au clou le plus haut**

$$
z_o = 80\,\mathrm{mm}
$$

**Profondeur à laquelle les clous pénètrent d’en haut dans le bois inférieur**

$$
z_u = 60\,\mathrm{mm}
$$

**Résistance d’une équerre au soulèvement** *(par défaut)*

$$
R_{auf,k} = 6\,\mathrm{kN}
$$

**Résistance d’une équerre le long du bois supérieur** *(par défaut)*

$$
R_{H,k} = 4\,\mathrm{kN}
$$

**Coefficient d’humidité du bois** *(SIA 265:2012, 3.2.1.3, tableau 4)*

$$
\eta_w = 1
$$

#### Forme

En haut 100 × 200 mm en GL24h, en travers de 140 × 200 mm en GL24h, tenu par 2 équerres. V et N agissent dans le joint.

> **Hypothèse:** Les indications du fournisseur de l’équerre font foi (SIA 265:2012, 8.6) : ses résistances comprennent la tôle et les clous. Lorsque le bois supérieur appuie vers le bas, cela passe de bois à bois.

#### Non vérifié

Si les clous, les bois et la pose sont conformes à la fiche technique de l’équerre.

Une force transversale au bois supérieur.

La traction perpendiculaire au fil dans le bois inférieur due à la force le long de l’autre.

Les bois à côté de l’assemblage.

Fatigue, séisme et incendie.

### Ferrure selon fiche technique

#### Ferrure selon fiche technique – Pleine charge

Pas d’action → pas de vérification.

#### Ferrure selon fiche technique – Soulèvement par le vent

Résistances selon : angenommen, für das Beispiel.

**Ce qu’une équerre retient contre le soulèvement** *(SIA 265:2012, 2.2.1, (1); tableau 1)*

$$
R_{auf,d} = \frac{\eta_w \cdot R_{auf,k}}{1.7} = \frac{1 \cdot 6\,\mathrm{kN}}{1.7} = 3.53\,\mathrm{kN}
$$

**Toutes les pièces ensemble** *(par défaut)*

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d} = 2 \cdot 3.53\,\mathrm{kN} = 7.06\,\mathrm{kN}
$$

**Ce qu’une équerre retient le long du bois supérieur** *(SIA 265:2012, 2.2.1, (1); tableau 1)*

$$
R_{H,d} = \frac{\eta_w \cdot R_{H,k}}{1.7} = \frac{1 \cdot 4\,\mathrm{kN}}{1.7} = 2.35\,\mathrm{kN}
$$

**Toutes les pièces ensemble** *(par défaut)*

$$
R_{H,d,ges} = 2 \cdot R_{H,d} = 2 \cdot 2.35\,\mathrm{kN} = 4.71\,\mathrm{kN}
$$

**Part de la résistance que les deux sens utilisent ensemble** *(par défaut)*

$$
n = \frac{V_{Ed}}{R_{auf,d,ges}} + \frac{N_{Ed}}{R_{H,d,ges}} = \frac{4\,\mathrm{kN}}{7.06\,\mathrm{kN}} + \frac{1\,\mathrm{kN}}{4.71\,\mathrm{kN}} = 0.78
$$

**Les deux sens ensemble**

$$
n = 0.78 \quad \le \quad 1 = 1
$$

**Degré de conformité**

$$
\alpha_{Rp,\text{Wind hebt ab}} = \frac{1}{n} = \frac{1}{0.78} = 1.28 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Soulèvement par le vent (le degré de conformité le plus faible).

### Traction perpendiculaire au fil dans le bois

#### Traction perpendiculaire au fil dans le bois – Pleine charge

Pas d’action → pas de vérification.

#### Traction perpendiculaire au fil dans le bois – Soulèvement par le vent

##### Le bois supérieur

**Du bord sollicité jusqu’à l’élément de fixation le plus éloigné** *(SIA 265:2012, annexe D.2, (140))*

$$
a = 80\,\mathrm{mm}
$$

**Part de la hauteur**

$$
a/h = \frac{a}{h} = \frac{80\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.4
$$

**Ce que l’assemblage introduit perpendiculairement au fil**

$$
F_{90,Ed} = 4\,\mathrm{kN}
$$

**Dont la part qui fend le bois** *(SIA 265:2012, annexe D.2, (140))*

$$
\begin{aligned}
  F_{t,90,Ed} &= \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed} \\
  &= \left(1 - 3 \cdot \left(0.4\right)^{2} + 2 \cdot \left(0.4\right)^{3}\right) \cdot 4\,\mathrm{kN} \\
  &= 2.59\,\mathrm{kN}
\end{aligned}
$$

**Traction perpendiculaire au fil contre le renforcement**

$$
F_{t,90,Ed} = 2.59\,\mathrm{kN} \quad \le \quad R_{90,d} = 5\,\mathrm{kN}
$$

##### Le bois inférieur

**Du bord sollicité jusqu’à l’élément de fixation le plus éloigné** *(SIA 265:2012, annexe D.2, (140))*

$$
a = 60\,\mathrm{mm}
$$

**Part de la hauteur**

$$
a/h = \frac{a}{h_2} = \frac{60\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.3
$$

**Ce que l’assemblage introduit perpendiculairement au fil**

$$
F_{90,Ed} = 4\,\mathrm{kN}
$$

**Dont la part qui fend le bois** *(SIA 265:2012, annexe D.2, (140))*

$$
\begin{aligned}
  F_{t,90,Ed} &= \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed} \\
  &= \left(1 - 3 \cdot \left(0.3\right)^{2} + 2 \cdot \left(0.3\right)^{3}\right) \cdot 4\,\mathrm{kN} \\
  &= 3.14\,\mathrm{kN}
\end{aligned}
$$

**Traction perpendiculaire au fil contre le renforcement**

$$
F_{t,90,Ed} = 3.14\,\mathrm{kN} \quad \le \quad R_{90,d} = 5\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Ft90,\text{Wind hebt ab}} = \frac{R_{90,d}}{F_{t,90,Ed}} = \frac{5\,\mathrm{kN}}{3.14\,\mathrm{kN}} = 1.59 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Soulèvement par le vent (le degré de conformité le plus faible).

### Compression entre les bois

#### Compression entre les bois – Pleine charge

**Ce qui presse les bois l’un contre l’autre**

$$
N_{K,Ed} = 12\,\mathrm{kN}
$$

**Ce que porte la surface de contact, comprimée perpendiculairement au fil** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot h_K = 1 \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot 100\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 26.6\,\mathrm{kN}
$$

**Compression contre résistance**

$$
N_{K,Ed} = 12\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 26.6\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Nc,\text{Volle Last}} = \frac{R_{c,90,d}}{N_{K,Ed}} = \frac{26.6\,\mathrm{kN}}{12\,\mathrm{kN}} = 2.22 \quad \Rightarrow \quad \text{satisfait}
$$

#### Compression entre les bois – Soulèvement par le vent

Pas d’action → pas de vérification.

Déterminant : Pleine charge (le degré de conformité le plus faible).

### Poutre sur béton : Poutre sur la paroi

**Longueur de la plaque d’appui, le long de la poutre**

$$
l_p = 150\,\mathrm{mm}
$$

**Largeur de la plaque d’appui, perpendiculairement à la poutre**

$$
b_p = 200\,\mathrm{mm}
$$

**Épaisseur de la plaque d’appui**

$$
t = 20\,\mathrm{mm}
$$

**De combien la poutre se prolonge derrière la plaque d’appui**

$$
ü = 0\,\mathrm{mm}
$$

**Épaisseur du joint de mortier** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 20\,\mathrm{mm}
$$

**Résistance à la compression du mortier, caractéristique** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Distance entre la plaque d’appui et le bord avant du béton**

$$
a_R = 40\,\mathrm{mm}
$$

**Profondeur du béton, le long de la poutre**

$$
d = 250\,\mathrm{mm}
$$

**Largeur du béton, perpendiculairement à la poutre**

$$
B = 1000\,\mathrm{mm}
$$

**Hauteur du béton sous la plaque d’appui**

$$
H = 1000\,\mathrm{mm}
$$

**Coefficient de frottement entre la plaque d’appui et le mortier** *(par défaut)*

$$
\mu = 0.2
$$

#### Forme

IPE 300 sur une plaque d’appui 150 × 200 × 20 mm, sur 20 mm de mortier. V est la réaction d’appui, positive vers le bas ; N agit le long de la poutre.

**Profondeur du béton au milieu duquel se trouve la plaque** *(par défaut)*

$$
\begin{aligned}
  d_c &= l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right] \\
  &= 150\,\mathrm{mm} + 2 \cdot \min\left[40\,\mathrm{mm};\ 250\,\mathrm{mm} - 40\,\mathrm{mm} - 150\,\mathrm{mm}\right] \\
  &= 230\,\mathrm{mm}
\end{aligned}
$$

**Côté de la surface de répartition** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[d_c;\ H\right] = \min\left[230\,\mathrm{mm};\ 1000\,\mathrm{mm}\right] = 0.23\,\mathrm{m}
$$

**Aire de la plaque d’appui**

$$
A_{c0} = 0.03\,\mathrm{m}^{2}
$$

**Surface de répartition, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.064\,\mathrm{m}^{2}
$$

**Coefficient de pression localisée** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.064\,\mathrm{m}^{2}}{0.03\,\mathrm{m}^{2}}}\right]\right] = 1.465
$$

> **Hypothèse:** Les forces de fendage sous la plaque d’appui sont reprises par une compression transversale ou par l’armature, comme l’exige 4.2.1.11.

**Résistance à la compression du mortier, calculée comme pour le béton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Pression admise sous la plaque d’assise : béton ou mortier** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[1.465 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Jusqu’ici à côté de l’âme, l’aile et la plaque appuient ensemble, élastiques** *(par défaut)*

$$
\begin{aligned}
  c_w &= \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}} \\
  &= \sqrt{\frac{\left(10.7\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} + \left(20\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 55.9\,\mathrm{mm}
\end{aligned}
$$

**Jusqu’ici à côté de l’aile, la plaque appuie seule, élastique** *(par défaut)*

$$
c_p = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 20\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 49.3\,\mathrm{mm}
$$

**Largeur sur laquelle la plaque appuie** *(par défaut)*

$$
\begin{aligned}
  b_{eff} &= \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right] \\
  &= \min\left[200\,\mathrm{mm};\ 7.1\,\mathrm{mm} + 2 \cdot 55.9\,\mathrm{mm};\ 150\,\mathrm{mm} + 2 \cdot 49.3\,\mathrm{mm}\right] \\
  &= 118.9\,\mathrm{mm}
\end{aligned}
$$

**Longueur sur laquelle elle appuie : la poutre tourne et appuie davantage à l’avant** *(par défaut)*

$$
l_{eff} = \frac{2}{3} \cdot l_p = \frac{2}{3} \cdot 150\,\mathrm{mm} = 100\,\mathrm{mm}
$$

**Largeur sur laquelle l’âme participe, jusqu’à l’extrémité de la poutre** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
\begin{aligned}
  b_w &= l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right] \\
  &= 100\,\mathrm{mm} + 5 \cdot 10.7\,\mathrm{mm} + \min\left[5 \cdot 10.7\,\mathrm{mm};\ 150\,\mathrm{mm} - 100\,\mathrm{mm} + 0\,\mathrm{mm}\right] \\
  &= 203.5\,\mathrm{mm}
\end{aligned}
$$

**L’âme, jusqu’à ce qu’elle se plastifie** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_w \cdot t_w \cdot f_{yd} = 203.5\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 488.5\,\mathrm{kN}
$$

**Coefficient pour l’élancement de l’aile** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b / 2}{5 \cdot t_f}};\ 1.25\right] = \min\left[\sqrt[4]{\frac{150\,\mathrm{mm} / 2}{5 \cdot 10.7\,\mathrm{mm}}};\ 1.25\right] = 1.088
$$

**Coefficient pour l’élancement de l’âme** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_w}{h - t_f}};\ 1\right] = \max\left[\sqrt{\frac{60 \cdot 7.1\,\mathrm{mm}}{300\,\mathrm{mm} - 10.7\,\mathrm{mm}}};\ 1\right] = 1.213
$$

**Coefficient pour la longueur sur laquelle la force agit** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{l_{eff}}{h - t_f};\ 1.5\right] = \min\left[1 + \frac{100\,\mathrm{mm}}{300\,\mathrm{mm} - 10.7\,\mathrm{mm}};\ 1.5\right] = 1.346
$$

**À l’extrémité de la poutre, une part vaut : la moitié au bord, tout à partir de la moitié de sa hauteur** *(SIA 263:2013, 4.6.3.2)*

$$
k_E = 0.833
$$

**L’âme, jusqu’à ce qu’elle se dérobe** *(SIA 263:2013, 4.6.3.1, (15))*

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot k_E \\
  &= \frac{0.5 \cdot \left(7.1\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10.7\,\mathrm{mm}}{7.1\,\mathrm{mm}}} \cdot 1.088 \cdot 1.213 \cdot 1.346 \cdot 0.833 \\
  &= 376.7\,\mathrm{kN}
\end{aligned}
$$

> **Hypothèse:** La poutre s’arrête ici : son aile n’a pas de contrainte longitudinale au-dessus de l’appui. Elle n’a pas de raidisseurs.

#### Non vérifié

La poutre elle-même : flexion, effort tranchant et déversement. À l’appui, quelque chose doit l’empêcher de se tordre.

Comment la poutre tient sur la plaque d’appui, par exemple avec deux soudures. Une force longitudinale doit aussi passer par là.

Le béton lui-même : la charge à côté du milieu de la paroi, l’armature contre le fendage et l’éclatement du bord devant la plaque.

Une force perpendiculaire à la poutre.

Fatigue, séisme et incendie.

### Pression sous la plaque d’appui

#### Pression sous la plaque d’appui – GZT

**Ce que porte l’aire qui appuie sous la plaque** *(par défaut)*

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd} = 100\,\mathrm{mm} \cdot 118.9\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 220.7\,\mathrm{kN}
$$

**Réaction d’appui contre résistance**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad R_{P,Rd} = 220.7\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{N,\text{GZT}} = \frac{R_{P,Rd}}{A_{Ed}} = \frac{220.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.21 \quad \Rightarrow \quad \text{satisfait}
$$

### Âme au-dessus de l’appui

#### Âme au-dessus de l’appui – GZT

**Jusqu’à ce que l’âme se plastifie**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad F_{w,Rd} = 488.5\,\mathrm{kN}
$$

**Jusqu’à ce que l’âme se dérobe**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad F_{D,Rd} = 376.7\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{Fcw,\text{GZT}} = \frac{F_{D,Rd}}{A_{Ed}} = \frac{376.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 3.77 \quad \Rightarrow \quad \text{satisfait}
$$

### Force le long de la poutre

#### Force le long de la poutre – GZT

**Frottement sous la plaque d’appui, avec la réaction d’appui de cette combinaison** *(par défaut)*

$$
H_{Rd} = \mu \cdot A_{Ed} = 0.2 \cdot 100\,\mathrm{kN} = 20\,\mathrm{kN}
$$

**Force longitudinale contre frottement**

$$
H_{Ed} = 5\,\mathrm{kN} \quad \le \quad H_{Rd} = 20\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{V,\text{GZT}} = \frac{H_{Rd}}{H_{Ed}} = \frac{20\,\mathrm{kN}}{5\,\mathrm{kN}} = 4.00 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture du sol de fondation : Fundament Stütze

**Angle de frottement interne, caractéristique, « Gravier sableux »**

$$
\varphi'_k = 32{}^{\circ}
$$

**Facteur partiel de l’angle de frottement interne** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angle de frottement interne, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

**Cohésion, caractéristique, « Gravier sableux »**

$$
c'_k = 0\,\mathrm{kPa}
$$

**Facteur partiel de la cohésion** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_c = 1.5
$$

**Cohésion, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{0\,\mathrm{kPa}}{1.5} = 0\,\mathrm{kPa}
$$

**Charge volumique du sol, sans facteur partiel, « Gravier sableux »** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique du sol sous l’eau souterraine, saturé, « Gravier sableux »** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_g = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de l’eau souterraine, « Eau »**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique du sol déjaugé**

$$
\gamma' = \gamma_g - \gamma_w = 22\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 12\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Surcharge permanente à côté de la fondation** *(chap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Largeur de la fondation**

$$
b = 2\,\mathrm{m}
$$

**Longueur de la fondation**

$$
L = 2.5\,\mathrm{m}
$$

**Profondeur du niveau de la nappe phréatique le plus haut sous le terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 5\,\mathrm{m}
$$

**Profondeur de la base de la fondation sous le terrain**

$$
t = 1.2\,\mathrm{m}
$$

**Inclinaison de la base de la fondation**

$$
\alpha = 0{}^{\circ}
$$

**Inclinaison du terrain**

$$
\beta = 0{}^{\circ}
$$

**Coefficient de résistance pour la rupture du sol de fondation et le glissement** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Rupture du sol de fondation

**Formule de capacité portante étendue** *(chap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

> **Remarque:** Cisaillement généralisé. Sous les semelles isolées et filantes, les dalles souples et les ouvrages sans rigidité suffisante, le livre conseille d’admettre un cisaillement local ou de calculer avec une largeur d’environ b/2 : le sol peut y rompre des deux côtés à la fois (chap. 9.2.7).

#### Facteurs de capacité portante

**Facteur de capacité portante de la surcharge latérale** *(chap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 27.51{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) = 13.95
$$

**Facteur de capacité portante de la cohésion** *(chap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{13.95 - 1}{\tan 27.51{}^{\circ}} = 24.86
$$

**Facteur de capacité portante du poids de la masse glissante** *(chap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(13.95 - 1\right) \cdot \tan 27.51{}^{\circ} = 12.14
$$

#### Masse glissante et eau souterraine

**Étendue de la masse glissante** *(chap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 27.51{}^{\circ}} \\
  &= 7.47\,\mathrm{m}
\end{aligned}
$$

**Profondeur de la masse glissante** *(chap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 27.51{}^{\circ}}{2 \cos\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \tan 27.51{}^{\circ}} \\
  &= 2.92\,\mathrm{m}
\end{aligned}
$$

> **Hypothèse:** Le sol est homogène jusqu’à H\_Gl sous la base de la fondation, comme le suppose le livre (chap. 9.2.10). En présence de couches, SIA 267:2013, 8.4.4.1, admet des valeurs moyennées avec prudence sur les couches que touche la rupture.

**Poids des terres sus-jacentes au niveau de la base de la fondation, eau souterraine plus profonde** *(chap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed} = 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.2\,\mathrm{m} + 0\,\mathrm{kPa} = 25.2\,\mathrm{kPa}
$$

**Distance de l’eau souterraine sous la base de la fondation** *(chap. 9.2.8)*

$$
T = t_1 - t = 5\,\mathrm{m} - 1.2\,\mathrm{m} = 3.8\,\mathrm{m}
$$

**Cas 3 : eau souterraine plus bas que la masse glissante**

$$
T = 3.8\,\mathrm{m} \quad \ge \quad H_{Gl} = 2.92\,\mathrm{m}
$$

**Charge volumique dans la masse glissante, au-dessus de l’eau** *(chap. 9.2.8)*

$$
\gamma_G = \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Forme, profondeur, terrain et base

**Facteur de forme de la cohésion** *(chap. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \frac{13.95}{24.86} = 1.45
$$

**Facteur de forme de la surcharge latérale** *(chap. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \tan 27.51{}^{\circ} = 1.42
$$

**Facteur de forme du poids de la masse glissante** *(chap. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L} = 1 - 0.4 \cdot \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} = 0.68
$$

**Mesure angulaire de la profondeur d’encastrement, en degrés** *(chap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1.2\,\mathrm{m}}{2\,\mathrm{m}} = 31{}^{\circ}
$$

**Facteur de profondeur de la cohésion** *(chap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 31 = 1.22 \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
$$

**Facteur de profondeur de la surcharge latérale** *(chap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 27.51{}^{\circ} \cdot \left(1 - \sin 27.51{}^{\circ}\right)^{2} \cdot 31 \\
  &= 1.16 \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
\end{aligned}
$$

**Facteur de profondeur du poids de la masse glissante** *(chap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Facteur d’inclinaison du terrain de la cohésion** *(chap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Facteur d’inclinaison du terrain de la surcharge et de la masse glissante** *(chap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Le même facteur s’applique au poids de la masse glissante : g\_γ = g\_q.

**Facteur d’inclinaison de la base de la cohésion** *(chap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Facteur d’inclinaison de la base de la surcharge latérale** *(chap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

**Facteur d’inclinaison de la base du poids de la masse glissante** *(chap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

> **Hypothèse:** b\_γ avec tan φ comme dans le tableau 9.2.18 – le texte du chapitre indique tan α ; le tableau et la formule de b\_q utilisent tan φ.

#### Rupture du sol de fondation – Tragsicherheit

**Inclinaison de la charge** *(chap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{150\,\mathrm{kN}}{1500\,\mathrm{kN}} = 5.7{}^{\circ}
$$

**Facteur d’inclinaison de charge de la surcharge latérale** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.77
\end{aligned}
$$

**Facteur d’inclinaison de charge de la cohésion** *(chap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.77 - \frac{1 - 0.77}{13.95 - 1} = 0.76
$$

**Facteur d’inclinaison de charge du poids de la masse glissante** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.7
\end{aligned}
$$

**Contrainte de rupture sur la base de la fondation** *(chap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 0\,\mathrm{kPa} \cdot 24.86 \cdot 1.45 \cdot 1.22 \cdot 0.76 \cdot 1 \cdot 1 + 25.2\,\mathrm{kPa} \cdot 13.95 \cdot 1.42 \cdot 1.16 \cdot 0.77 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2\,\mathrm{m} \cdot 12.14 \cdot 0.68 \cdot 1 \cdot 0.7 \cdot 1 \cdot 1 \\
  &= 568.8\,\mathrm{kPa}
\end{aligned}
$$

**Résistance à la rupture du sol de fondation** *(chap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R} = \frac{\max\left[0;\ 568.8\,\mathrm{kPa}\right] \cdot 2\,\mathrm{m} \cdot 2.5\,\mathrm{m}}{1.2} = 2369.8\,\mathrm{kN}
$$

**Action face à la résistance**

$$
N_{Ed} = 1500\,\mathrm{kN} \quad \le \quad N_{Rd} = 2369.8\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{eff,GB,\text{Tragsicherheit}} = \frac{N_{Rd}}{N_{Ed}} = \frac{2369.8\,\mathrm{kN}}{1500\,\mathrm{kN}} = 1.58 \quad \Rightarrow \quad \text{satisfait}
$$

**Frottement à la base rapporté à l’angle de frottement interne, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Glissement

**Frottement à la base, valeur caractéristique** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 32{}^{\circ};\ 35^\circ\right] = 32{}^{\circ}
$$

**Frottement à la base, valeur de dimensionnement** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

#### Glissement – Tragsicherheit

**Résistance au glissement** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{1500\,\mathrm{kN} \cdot \tan 27.51{}^{\circ}}{1.2} = 650.9\,\mathrm{kN}
$$

**Action face à la résistance**

$$
T_{Ed} = 150\,\mathrm{kN} \quad \le \quad T_{Rd} = 650.9\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{eff,GL,\text{Tragsicherheit}} = \frac{T_{Rd}}{T_{Ed}} = \frac{650.9\,\mathrm{kN}}{150\,\mathrm{kN}} = 4.34 \quad \Rightarrow \quad \text{satisfait}
$$

### Basculement de la fondation

> **Hypothèse:** La combinaison vaut à la fois pour la rupture du sol de fondation, le glissement et le basculement. Pour le basculement, elle doit être formée selon le type 1 (SIA 260:2013, tableau 1) : avec des valeurs selon le type 2, par exemple N avec 1.35·G, l’effort normal stabilisant serait trop grand.

#### Basculement – Tragsicherheit

Sans moment, la charge est centrée → pas de vérification.

### Tassement : Fundament Stütze

**Largeur de la fondation**

$$
B = 2\,\mathrm{m}
$$

**Longueur de la fondation**

$$
L = 2.5\,\mathrm{m}
$$

**Pression due au rechargement** *(chap. 8.5)*

$$
q_W = 24\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression due au premier chargement** *(chap. 8.5)*

$$
q_E = 196\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Tassement admissible, à fixer pour chaque ouvrage** *(SIA 267:2013, 8.5.4.1; chap. 8.12)*

$$
s_{zul} = 25\,\mathrm{mm}
$$

**Épaisseur maximale d’une sous-couche** *(chap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Épaisseur de Couche 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Valeur M\_E de Couche 1, premier chargement, « Gravier sableux »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valeur M\_E de Couche 1, rechargement, « Gravier sableux »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Épaisseur de Couche 2**

$$
d_{2} = 3\,\mathrm{m}
$$

**Valeur M\_E de Couche 2, premier chargement, « Limon argileux »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,2} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valeur M\_E de Couche 2, rechargement, « Limon argileux »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,2} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Épaisseur de Couche 3**

$$
d_{3} = 4\,\mathrm{m}
$$

**Valeur M\_E de Couche 3, premier chargement, « Moraine »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,3} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valeur M\_E de Couche 3, rechargement, « Moraine »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,3} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Tassement

**Tassement d’une sous-couche** *(chap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Facteur d’influence sous le point K

Fondation rigide : on calcule au point caractéristique K – là, la charge souple tasse autant que la fondation rigide tasse en moyenne.

**Distance du point K à l’angle, le long de L** *(chap. 8.10, figure 8.15)*

$$
x_K = 0.13 \cdot L = 0.13 \cdot 2.5\,\mathrm{m} = 0.33\,\mathrm{m}
$$

**Distance du point K à l’angle, le long de B** *(chap. 8.10, figure 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Facteur d’influence selon Boussinesq à la profondeur z : les quatre rectangles qui se rejoignent au point** *(chap. 3.7, figure 3.15; annexe, tableau A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

#### Sous-couches

Chaque couche en sous-couches d’égale épaisseur d’au plus Δz\_max = 0.5 m ; J aux limites supérieure et inférieure, moyenné (chap. 8.3, tableau 8.4). z à partir de la base de la fondation.

**Tassement par sous-couche**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $0.00$ | $0.50$ | $1.000$ | $0.654$ | $0.827$ | $0.06$ | $1.35$ |
| Gravier sableux | $0.50$ | $1.00$ | $0.654$ | $0.438$ | $0.546$ | $0.04$ | $0.89$ |
| Gravier sableux | $1.00$ | $1.50$ | $0.438$ | $0.332$ | $0.385$ | $0.03$ | $0.63$ |
| Gravier sableux | $1.50$ | $2.00$ | $0.332$ | $0.260$ | $0.296$ | $0.02$ | $0.48$ |
| Limon argileux | $2.00$ | $2.50$ | $0.260$ | $0.206$ | $0.233$ | $0.06$ | $1.52$ |
| Limon argileux | $2.50$ | $3.00$ | $0.206$ | $0.166$ | $0.186$ | $0.05$ | $1.22$ |
| Limon argileux | $3.00$ | $3.50$ | $0.166$ | $0.135$ | $0.150$ | $0.04$ | $0.98$ |
| Limon argileux | $3.50$ | $4.00$ | $0.135$ | $0.111$ | $0.123$ | $0.03$ | $0.80$ |
| Limon argileux | $4.00$ | $4.50$ | $0.111$ | $0.093$ | $0.102$ | $0.03$ | $0.67$ |
| Limon argileux | $4.50$ | $5.00$ | $0.093$ | $0.078$ | $0.085$ | $0.02$ | $0.56$ |
| Moraine | $5.00$ | $5.50$ | $0.078$ | $0.067$ | $0.072$ | $0.00$ | $0.07$ |
| Moraine | $5.50$ | $6.00$ | $0.067$ | $0.057$ | $0.062$ | $0.00$ | $0.06$ |
| Moraine | $6.00$ | $6.50$ | $0.057$ | $0.050$ | $0.054$ | $0.00$ | $0.05$ |
| Moraine | $6.50$ | $7.00$ | $0.050$ | $0.044$ | $0.047$ | $0.00$ | $0.05$ |
| Moraine | $7.00$ | $7.50$ | $0.044$ | $0.039$ | $0.041$ | $0.00$ | $0.04$ |
| Moraine | $7.50$ | $8.00$ | $0.039$ | $0.034$ | $0.036$ | $0.00$ | $0.04$ |
| Moraine | $8.00$ | $8.50$ | $0.034$ | $0.031$ | $0.032$ | $0.00$ | $0.03$ |
| Moraine | $8.50$ | $9.00$ | $0.031$ | $0.028$ | $0.029$ | $0.00$ | $0.03$ |

**Tassement par couche**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $0.00$ | $2.00$ | $180.0$ | $60.0$ | $0.14$ | $3.36$ | $3.49$ |
| Limon argileux | $2.00$ | $5.00$ | $45.0$ | $15.0$ | $0.23$ | $5.75$ | $5.98$ |
| Moraine | $5.00$ | $9.00$ | $250.0$ | $100.0$ | $0.02$ | $0.37$ | $0.38$ |

Au pied de la couche la plus basse, z = 9.00 m sous la base de la fondation, il parvient encore J = 0.028 de la pression ; en dessous, le terrain de fondation est considéré comme incompressible (chap. 8.4).

#### Tassement face au tassement admissible

**Tassement dû au rechargement** *(chap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.4\,\mathrm{mm}
$$

**Tassement dû au premier chargement** *(chap. 8.5)*

$$
s_E = \sum \Delta s_E = 9.5\,\mathrm{mm}
$$

**Tassement** *(chap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.4\,\mathrm{mm} + 9.5\,\mathrm{mm} = 9.9\,\mathrm{mm}
$$

**Tassement face au tassement admissible**

$$
s = 9.9\,\mathrm{mm} \quad \le \quad s_{zul} = 25\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{25\,\mathrm{mm}}{9.9\,\mathrm{mm}} = 2.54 \quad \Rightarrow \quad \text{satisfait}
$$

### Pieu : Pfahl Stütze

**Diamètre du pieu** *(SIA 267:2013, 9.5.2.4.7)*

$$
D = 900\,\mathrm{mm}
$$

**Longueur du pieu**

$$
L = 12\,\mathrm{m}
$$

**Profondeur de la tête du pieu sous le terrain**

$$
t_K = 1.5\,\mathrm{m}
$$

**Profondeur du niveau de la nappe phréatique le plus haut sous le terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_w = 3\,\mathrm{m}
$$

**Facteur de conversion de la résistance externe** *(SIA 267:2013, 9.5.2.2.5, (48))*

$$
\eta_a = 0.7
$$

**Épaisseur de Couche 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Charge volumique de Couche 1 au-dessus de l’eau souterraine, « Remblai »**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 1 sous l’eau souterraine, « Remblai »**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 1, caractéristique, « Remblai »**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Cohésion de Couche 1, caractéristique, « Remblai »**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Module de rigidité de Couche 1, caractéristique, « Remblai »**

$$
E_{s,k,1} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Frottement latéral dans Couche 1, caractéristique**

$$
q_{s,k,1} = 0\,\mathrm{kPa}
$$

**Épaisseur de Couche 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Charge volumique de Couche 2 au-dessus de l’eau souterraine, « Gravier sableux »**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 2 sous l’eau souterraine, « Gravier sableux »**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 2, caractéristique, « Gravier sableux »**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Cohésion de Couche 2, caractéristique, « Gravier sableux »**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Module de rigidité de Couche 2, caractéristique, « Gravier sableux »**

$$
E_{s,k,2} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Coefficient de pression des terres sur le fût dans Couche 2** *(chap. 12.5)*

$$
K_{2} = 0.44
$$

**Frottement pieu–sol dans Couche 2, comme part de φ'\_k** *(chap. 12.5)*

$$
k_{\delta,2} = 1
$$

**Épaisseur de Couche 3**

$$
d_{3} = 15\,\mathrm{m}
$$

**Charge volumique de Couche 3 au-dessus de l’eau souterraine, « Moraine »**

$$
\gamma_{3} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 3 sous l’eau souterraine, « Moraine »**

$$
\gamma_{g,3} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 3, caractéristique, « Moraine »**

$$
\varphi'_{k,3} = 36{}^{\circ}
$$

**Cohésion de Couche 3, caractéristique, « Moraine »**

$$
c'_{k,3} = 5\,\mathrm{kPa}
$$

**Module de rigidité de Couche 3, caractéristique, « Moraine »**

$$
E_{s,k,3} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Coefficient de pression des terres sur le fût dans Couche 3** *(chap. 12.5)*

$$
K_{3} = 0.41
$$

**Frottement pieu–sol dans Couche 3, comme part de φ'\_k** *(chap. 12.5)*

$$
k_{\delta,3} = 1
$$

**Charge volumique de l’eau souterraine, « Eau »**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### Résistance externe

#### Fût

**Périmètre du pieu**

$$
U = \pi \cdot D = \pi \cdot 900\,\mathrm{mm} = 2.827\,\mathrm{m}
$$

**Contrainte effective due au poids du sol au-dessus, par couche avec γ au-dessus de l’eau souterraine et avec γ\_g en dessous** *(chap. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Frottement latéral drainé, σ'\_v au milieu du tronçon** *(chap. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

Le fût s’étend de la tête à 1.50 m jusqu’au pied à 13.50 m sous le terrain ; un tronçon par couche, divisé au niveau de la nappe phréatique. Au-dessus de la tête, le sol n’agit que comme surcharge.

**Frottement latéral par tronçon**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $h\ [\mathrm{m}]$ | $\sigma'_v\ [\mathrm{kPa}]$ | $q_{s,k}\ [\mathrm{kPa}]$ | $h \cdot q_{s,k}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $0.50$ | – | $0.0$ | $0.0$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $1.00$ | $48.5$ | $13.3$ | $13.3$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $5.00$ | $89.0$ | $24.5$ | $122.3$ |
| 3: Moräne | $8.00$ | $13.50$ | $5.50$ | $154.8$ | $46.1$ | $253.5$ |

**Résistance du fût** *(chap. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k} = 2.827\,\mathrm{m} \cdot 389.2\,\mathrm{kN}/\mathrm{m} = 1100\,\mathrm{kN}
$$

#### Pied

**Aire du pied**

$$
A_b = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 0.636\,\mathrm{m}^{2}
$$

Le pied se trouve à 13.50 m sous le terrain dans la couche 3, Moraine ; elle s’étend encore 9.50 m plus bas.

> **Hypothèse:** La couche sous le pied est assez épaisse pour que le pied ne la poinçonne pas – la condition préalable de la résistance de pointe (chap. 12.5).

Cisaillement local : avant que le sol au pied ne rompe entièrement, le pieu devrait tasser fortement. C’est pourquoi seuls 2/3 de φ'\_k et c'\_k comptent (chap. 9.2.7, 12.5).

> **Hypothèse:** Le livre ne prévoit ensuite aucune sécurité supplémentaire sur la résistance de pointe ; ici, η\_a et γ\_M,a de la norme s’appliquent malgré tout. X est lu avec φ'\_k, et non avec 2/3 de celui-ci – les deux par défaut, non vérifiés dans la norme.

**Angle de frottement interne pour le cisaillement local** *(chap. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3} = \tfrac{2}{3} \cdot 36{}^{\circ} = 24{}^{\circ}
$$

**Cohésion pour le cisaillement local** *(chap. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3} = \tfrac{2}{3} \cdot 5\,\mathrm{kPa} = 3.3\,\mathrm{kPa}
$$

**Facteur de capacité portante de la surcharge latérale** *(chap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi^{*}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi^{*}}{2}\right) = e^{\pi \tan 24{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{24{}^{\circ}}{2}\right) = 9.6
$$

**Facteur de capacité portante de la cohésion** *(chap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi^{*}} = \frac{9.6 - 1}{\tan 24{}^{\circ}} = 19.32
$$

**Pénétration dans la couche au pied** *(chap. 12.4, figure 12.3)*

$$
h = z_F - z_{o,3} = 13.5\,\mathrm{m} - 8\,\mathrm{m} = 5.5\,\mathrm{m}
$$

**Facteur de forme et de profondeur, lu d’après φ'\_k et h/D** *(chap. 12.5, figure 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right) = X\left(36{}^{\circ}, \tfrac{5.5\,\mathrm{m}}{900\,\mathrm{mm}}\right) = 2.63
$$

**Contrainte effective au pied** *(chap. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u = 190.5\,\mathrm{kPa}
$$

**Résistance de pointe, drainée** *(chap. 12.5, figure 12.4)*

$$
\begin{aligned}
  q_{b,k} &= \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X \\
  &= \left(3.3\,\mathrm{kPa} \cdot 19.32 + 190.5\,\mathrm{kPa} \cdot 9.6\right) \cdot 2.63 \\
  &= 4979\,\mathrm{kPa}
\end{aligned}
$$

**Résistance au pied** *(chap. 12.5, figure 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k} = 0.636\,\mathrm{m}^{2} \cdot 4979\,\mathrm{kPa} = 3168\,\mathrm{kN}
$$

#### Résistance externe caractéristique

**Résistance externe en compression, caractéristique** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k} = 3168\,\mathrm{kN} + 1100\,\mathrm{kN} = 4268\,\mathrm{kN}
$$

**Résistance externe en traction, caractéristique : fût seulement** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k} = 1100\,\mathrm{kN}
$$

> **Hypothèse:** En traction, seul le fût porte, avec le frottement latéral même qu’en compression – par défaut, non vérifié dans la norme. Un pieu en traction doit reprendre la force de traction sur toute sa longueur (SIA 267:2013, 9.5.3.4.2).

#### Valeur de dimensionnement en compression

> **Hypothèse:** η\_a est la valeur limite pour « Calcul ». La valeur limite s’applique si R\_a,k est déterminée de façon très fiable ; sinon, η\_a est plus petit (SIA 267:2013, 9.5.2.2.6).

**Coefficient de résistance en compression** *(SIA 267:2013, 9.5.2.2.4, (43))*

$$
\gamma_{M,a} = 1.3
$$

**Résistance externe en compression, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 4268\,\mathrm{kN}}{1.3} = 2298\,\mathrm{kN}
$$

#### Valeur de dimensionnement en traction

**Coefficient de résistance en traction** *(SIA 267:2013, 9.5.2.2.4, (44))*

$$
\gamma_{M,a} = 1.6
$$

**Résistance externe en traction, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d,Z} = \frac{\eta_a \cdot R_{a,k,Z}}{\gamma_{M,a}} = \frac{0.7 \cdot 1100\,\mathrm{kN}}{1.6} = 481\,\mathrm{kN}
$$

#### Résistance externe – Tragsicherheit

**Action face à la résistance en compression**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{a,d} = 2298\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{eff,a,\text{Tragsicherheit}} = \frac{R_{a,d}}{N_{Ed}} = \frac{2298\,\mathrm{kN}}{2000\,\mathrm{kN}} = 1.15 \quad \Rightarrow \quad \text{satisfait}
$$

**Nombre de barres longitudinales**

$$
n = 12
$$

**Diamètre des barres longitudinales**

$$
\varnothing_l = 20\,\mathrm{mm}
$$

**Enrobage de la spirale**

$$
c = 75\,\mathrm{mm}
$$

**Diamètre de la spirale**

$$
\varnothing_w = 10\,\mathrm{mm}
$$

**Pas de la spirale** *(SIA 267:2013, 9.6.3.2.4)*

$$
s_w = 150\,\mathrm{mm}
$$

**Facteur de conversion de la résistance interne** *(SIA 267:2013, 9.5.2.4.4, (51); 9.5.2.4.9)*

$$
\eta_i = 0.8
$$

### Résistance interne

Il faut saisir la plus petite section le long du pieu (SIA 267:2013, 9.5.2.4.5).

#### Section

**Aire de la section du pieu** *(SIA 267:2013, 9.5.2.4.7)*

$$
A_c = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 636173\,\mathrm{mm}^{2}
$$

**Aire de l’armature longitudinale**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4} = 12 \cdot \frac{\pi \cdot \left(20\,\mathrm{mm}\right)^{2}}{4} = 3770\,\mathrm{mm}^{2}
$$

**Rayon du cercle sur lequel se trouvent les barres longitudinales**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2} = \frac{900\,\mathrm{mm}}{2} - 75\,\mathrm{mm} - 10\,\mathrm{mm} - \frac{20\,\mathrm{mm}}{2} = 355\,\mathrm{mm}
$$

Les 12 barres sont réparties uniformément sur ce cercle ; elles déplacent le béton dans lequel elles se trouvent.

**Loi de comportement C30/37, Valeurs de dimensionnement : coefficient de la parabole** *(SIA 262:2025, 4.2.1.6, (27); borne inférieure 1 par défaut)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : Béton, parabole-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{au-delà de la déformation spécifique ultime en compression}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{traction, fissuré}) \end{cases}
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : Valeurs du béton**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Loi de comportement B500B, Valeurs de dimensionnement : Acier, bilinéaire** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{au-delà de l’allongement à la rupture}) \end{cases}
$$

**Loi de comportement B500B, Valeurs de dimensionnement : Valeurs de l’acier**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

#### Résistance du matériau en compression

**Déformation spécifique à la rupture en compression, uniforme sur la section**

$$
\varepsilon = -2\,\text{‰}
$$

**Contrainte dans l’acier en compression, en valeur absolue**

$$
\sigma_s = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Contrainte dans le béton en compression, en valeur absolue**

$$
\sigma_c = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Résistance du matériau en compression : béton sans les barres, plus les barres** *(SIA 267:2013, 9.5.2.4.2)*

$$
\begin{aligned}
  R_{mat,d} &= \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s \\
  &= \left(636173\,\mathrm{mm}^{2} - 3770\,\mathrm{mm}^{2}\right) \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} + 3770\,\mathrm{mm}^{2} \cdot 400\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 14156\,\mathrm{kN}
\end{aligned}
$$

#### Résistance du matériau en traction

**Déformation spécifique à la rupture en traction, uniforme sur la section**

$$
\varepsilon = 45\,\text{‰}
$$

**Contrainte dans l’acier en traction, en valeur absolue**

$$
\sigma_s = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

En traction, le béton ne porte rien.

**Résistance du matériau en traction : acier seulement** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s = 3770\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 1639\,\mathrm{kN}
$$

#### Valeur de dimensionnement

**Résistance interne en compression, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d} = 0.8 \cdot 14156\,\mathrm{kN} = 11325\,\mathrm{kN}
$$

**Résistance interne en traction, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d,Z} = \eta_i \cdot R_{mat,d,Z} = 0.8 \cdot 1639\,\mathrm{kN} = 1311\,\mathrm{kN}
$$

> **Remarque:** Le flambage n’est pas vérifié. Un pieu élancé, pas ou peu tenu latéralement par le sol – dans un sol très mou, libre au-dessus du terrain –, peut flamber (SIA 267:2013, 9.5.1.1).

#### Résistance interne – Tragsicherheit

**Action face à la résistance en compression**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{i,d} = 11325\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{eff,i,\text{Tragsicherheit}} = \frac{R_{i,d}}{N_{Ed}} = \frac{11325\,\mathrm{kN}}{2000\,\mathrm{kN}} = 5.66 \quad \Rightarrow \quad \text{satisfait}
$$

**Facteur de conversion de la résistance externe transversale** *(SIA 267:2013, 9.5.2.3.2; 9.5.2.2.5, (48))*

$$
\eta_{a,tr} = 0.7
$$

**Profondeur sous le terrain jusqu’à laquelle l’appui élastique transversal croît depuis zéro** *(SIA 267:2013, 9.5.4.5)*

$$
t_{red} = 2\,\mathrm{m}
$$

### Rigidité

#### Section

> **Hypothèse:** Le béton non fissuré et sans l’armature, avec E\_cm – par défaut, non vérifié dans la norme. Fissuré, le pieu est plus souple : les déplacements augmentent, les moments diminuent un peu.

**Rigidité axiale du pieu**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 21388\,\mathrm{MN}
$$

**Rigidité à la flexion du pieu**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{4}}{64} = 1082.8\,\mathrm{MNm}^{2}
$$

#### Appui élastique

**Ressort sur le fût par mètre de pieu, pour les pieux forés** *(chap. 12.8, figure 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Appui élastique transversal, par mètre de pieu** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Appui élastique transversal réduit près du terrain, z depuis le terrain** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

> **Hypothèse:** La norme ne dit pas comment l’appui élastique diminue près du terrain ; ici, linéaire de zéro au terrain jusqu’à la pleine valeur en t\_red – par défaut, non vérifié dans la norme. À la surface, le sol ne retient pas le pieu (chap. 12.10, figure 12.14).

**Ressorts par couche, caractéristiques, sans réduction**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $E_{s,k}\ [\mathrm{MN/m^2}]$ | $k_l\ [\mathrm{MN/m^2}]$ | $k_s\ [\mathrm{MN/m^3}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $10$ | $0.0$ | $11.1$ |
| 2: Kies, sandig | $2.00$ | $8.00$ | $60$ | $71.3$ | $66.7$ |
| 3: Moräne | $8.00$ | $13.50$ | $120$ | $142.5$ | $133.3$ |

Couche 1 : le frottement latéral est saisi nul, le fût n’y porte pas – pas de ressort axial non plus. Cassan ne compte que la couche dans laquelle le pieu porte (chap. 12.8, figure 12.9).

**Ressort au pied, dans la couche 3 : A\_b · R / D avec R = 4.5 · E\_s,k** *(chap. 12.8, figure 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4} = \frac{\pi \cdot 900\,\mathrm{mm} \cdot 4.5 \cdot 120\,\mathrm{MN}/\mathrm{m}^{2}}{4} = 381.7\,\mathrm{MN}/\mathrm{m}
$$

Le pied ne fait que comprimer : en traction, il n’a pas de ressort.

#### Ressorts en tête

**Barre sur un appui élastique : axialement le tassement w, transversalement le déplacement y** *(chap. 12.8, figure 12.9; chap. 12.10, figure 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

Résolu par éléments finis : des nœuds à chaque limite de couche et à t\_red, équidistants entre eux, avec des fonctions de forme linéaires axialement et cubiques transversalement ; l’appui élastique réduit croît linéairement dans chaque élément. Avec le module de rigidité caractéristique (SIA 267:2013, 5.3.2.8), sous une charge d’essai de 1 MN en tête – le système est linéaire, toute charge donne le même ressort.

**Longueur des éléments, au plus**

$$
\Delta z = 0.1\,\mathrm{m}
$$

**Tassement de la tête sous 1 MN compression**

$$
w_0 = 0.913\,\mathrm{mm}
$$

**Ressort axial en compression** *(chap. 12.8, figure 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0} = \frac{1\,\mathrm{MN}}{0.913\,\mathrm{mm}} = 1095\,\mathrm{MN}/\mathrm{m}
$$

**Tassement de la tête sous 1 MN traction**

$$
w_{0,Z} = 1.069\,\mathrm{mm}
$$

**Ressort axial en traction** *(chap. 12.8, figure 12.9)*

$$
k_{v,Z} = \frac{1\,\mathrm{MN}}{w_{0,Z}} = \frac{1\,\mathrm{MN}}{1.069\,\mathrm{mm}} = 936\,\mathrm{MN}/\mathrm{m}
$$

**Déplacement de la tête libre de tourner sous H = 1 MN**

$$
y_0 = 15.092\,\mathrm{mm}
$$

**Ressort transversal, tête libre de tourner** *(chap. 12.10, figure 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0} = \frac{1\,\mathrm{MN}}{15.092\,\mathrm{mm}} = 66.26\,\mathrm{MN}/\mathrm{m}
$$

**Déplacement de la tête encastrée sous H = 1 MN**

$$
y_{0,E} = 6.67\,\mathrm{mm}
$$

**Moment en tête encastrée sous H = 1 MN**

$$
M_{0,E} = -1.663\,\mathrm{MNm}
$$

**Ressort transversal, tête encastrée** *(chap. 12.10, figure 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}} = \frac{1\,\mathrm{MN}}{6.67\,\mathrm{mm}} = 149.93\,\mathrm{MN}/\mathrm{m}
$$

**Couplage : le moment en tête encastrée par déplacement unitaire** *(chap. 12.10, figure 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}} = \frac{-1.663\,\mathrm{MNm}}{6.67\,\mathrm{mm}} = -249.35\,\mathrm{MN}
$$

**Ressort rotationnel, tête non déplacée : d’après k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h} = \frac{\left(-249.35\,\mathrm{MN}\right)^{2}}{149.93\,\mathrm{MN}/\mathrm{m} - 66.26\,\mathrm{MN}/\mathrm{m}} = 743.14\,\mathrm{MNm}/\mathrm{rad}
$$

K\_HH, K\_HM et K\_MM forment la matrice de rigidité de la tête : H = K\_HH · y + K\_HM · θ, M = K\_HM · y + K\_MM · θ. Le moment tourne dans le même sens que H lorsqu’il agit au-dessus de la tête ; K\_HM est donc négatif.

#### Déformations et efforts intérieurs par combinaison

**Module de rigidité pour la sécurité structurale : ici, une rigidité trop faible conduit à la rupture** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

> **Hypothèse:** γ\_E = 1.5 est la plus petite valeur admise par la norme ; elle exige de la fixer au cas par cas – par défaut, non vérifié dans la norme.

> **Hypothèse:** Axial et transversal séparés : l’effort normal n’amplifie pas la flexion. Si l’effet ne croît pas en proportion de la charge, par exemple par des effets du second ordre, la norme exige une étude spécifique (SIA 267:2013, 9.5.3.4.3) – ici par défaut, non vérifié dans la norme, sans elle.

**Axial : tassement de la tête et force au pied**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ | $w_0\ [\mathrm{mm}]$ | $N_b\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| Tragsicherheit | $2000$ | $2.46$ | $436$ |

**Transversal : en tête et les plus grandes valeurs sur la profondeur, z depuis le terrain**

| Combinaison | $H_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | $y_0\ [\mathrm{mm}]$ | $\theta_0\ [\mathrm{mrad}]$ | $M_{max}\ [\mathrm{kNm}]$ | $z\ [\mathrm{m}]$ | $\vert V\vert _{max}\ [\mathrm{kN}]$ | $\vert p\vert _{max}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tragsicherheit | $100.0$ | $0.0$ | $1.99$ | $0.60$ | $132.6$ | $4.10$ | $100.0$ | $75$ |

### Résistance externe transversale

#### Butée

**Pression des terres drainée, passive devant et active derrière : contraintes effectives, sans frottement sur le pieu** *(chap. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Butée par mètre de pieu : devant le pieu étroit, sur trois fois sa largeur** *(chap. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

> **Hypothèse:** À l’arrière, le sol pousse activement là où e\_a est positif, sinon un vide s’ouvre ; les deux pressions agissent sur 3 · D – par défaut, non vérifié dans la norme. Le livre indique cette largeur pour la pression passive devant une poutre étroite. Ainsi, en conditions non drainées, σ\_v s’annule entre l’avant et l’arrière, et p\_E,k ne croît pas sans limite avec la profondeur.

**Butée sur le pieu, caractéristique, z depuis le terrain – subdivisée aux couches, à l’eau et là où e\_a s’annule**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $p_{E,k,o}\ [\mathrm{kN/m}]$ | $p_{E,k,u}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $205$ | $274$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $302$ | $470$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $470$ | $947$ |
| 3: Moräne | $8.00$ | $13.50$ | $1221$ | $1914$ |

#### Ruptures

**Tête libre de tourner : tout le pieu tourné autour de s\_r, ou une articulation en s\_h ; s depuis la tête, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**Tout le pieu déplacé** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

Pour chaque mécanisme, la charge fournit le même travail que celui dissipé par le sol et les articulations. s\_r et s\_h se trouvent là où H devient minimal, recherchés sur des nœuds distants d’au plus 1 cm ; sous une articulation, le pieu reste immobile. La rupture la plus petite est R\_tr,k.

> **Hypothèse:** Les mécanismes, usuels pour les pieux courts et longs, sont choisis par défaut, non vérifiés dans la norme : la norme exige seulement de déterminer R\_tr,k à partir de la butée et de la résistance interne. La résistance à la flexion y compte comme valeur caractéristique, multipliée par η\_i.

> **Hypothèse:** γ\_M,a = 1.4 est, transversalement, en règle générale la plus petite valeur ; la norme demande de déterminer la valeur de dimensionnement au cas par cas. La réaction du sol est comparée à la butée avec les mêmes coefficients – les deux par défaut, non vérifiés dans la norme.

#### Résistance externe transversale – Tragsicherheit

**Résistance à la flexion du pieu à la rupture, avec f\_ck et f\_yk**

| Position | $N\ [\mathrm{kN}]$ | $\eta_i \cdot M_{R,k}(N / \eta_i)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| Tête | $2000$ | $1100.4$ |
| Pied | $436$ | $687.5$ |

**Résistance à la flexion à la rupture, la plus petite : entre les deux, elle n’est pas plus petite, la surface des résistances est convexe** *(SIA 267:2013, 9.4.4.2.2; 9.5.2.4.1, (50))*

$$
M_R = 687.5\,\mathrm{kNm}
$$

**Les ruptures à leur position la plus défavorable, s depuis la tête**

| Rupture | $s\ [\mathrm{m}]$ | $H\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| Rotation de tout le pieu | $9.42$ | $3638.0$ |
| Articulation dans le pieu | $1.82$ | $659.9$ |
| Déplacement de tout le pieu | – | $12669.0$ |

**La rupture la plus petite : Articulation dans le pieu** *(SIA 267:2013, 9.4.4.2.2)*

$$
R_{tr,k} = 659.9\,\mathrm{kN}
$$

**Résistance externe transversale, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.2.1, (42); 9.5.2.3.1, (49))*

$$
R_{tr,d} = \frac{\eta_{a,tr} \cdot R_{tr,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 659.9\,\mathrm{kN}}{1.4} = 330\,\mathrm{kN}
$$

**Effort tranchant face à la résistance transversale**

$$
H_{Ed} = 100\,\mathrm{kN} \quad \le \quad R_{tr,d} = 330\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{eff,tr,\text{Tragsicherheit}} = \frac{R_{tr,d}}{H_{Ed}} = \frac{330\,\mathrm{kN}}{100\,\mathrm{kN}} = 3.30 \quad \Rightarrow \quad \text{satisfait}
$$

**Profondeur sous le terrain où la réaction du sol s’approche le plus de la butée**

$$
z = 2\,\mathrm{m}
$$

**Butée à cet endroit, caractéristique** *(chap. 10.8)*

$$
p_{E,k} = 274\,\mathrm{kN}/\mathrm{m}
$$

**Butée à cet endroit, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 274\,\mathrm{kN}/\mathrm{m}}{1.4} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Réaction du sol à cet endroit, d’après les profils avec E\_s,d** *(SIA 267:2013, 9.5.4.5)*

$$
q_d = 68\,\mathrm{kN}/\mathrm{m}
$$

**Réaction du sol face à la butée**

$$
q_d = 68\,\mathrm{kN}/\mathrm{m} \quad \le \quad p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,E,\text{Tragsicherheit}} = \frac{p_{E,d}}{q_d} = \frac{137\,\mathrm{kN}/\mathrm{m}}{68\,\mathrm{kN}/\mathrm{m}} = 2.02 \quad \Rightarrow \quad \text{satisfait}
$$

### Résistance interne transversale

#### Résistance à l’effort tranchant

Le pieu reprend l’effort tranchant comme l’âme d’une poutre : des bielles de compression inclinées dans le béton, la spirale comme tirant, les barres longitudinales comme membrure.

**Rayon du cercle sur lequel se trouvent les barres longitudinales – d’après la résistance interne**

$$
r_s = 355\,\mathrm{mm}
$$

**Hauteur statique : jusqu’au centre de gravité des barres dans la moitié tendue** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi} = \frac{900\,\mathrm{mm}}{2} + \frac{2 \cdot 355\,\mathrm{mm}}{\pi} = 676\,\mathrm{mm}
$$

**Bras de levier des forces intérieures** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d = 0.9 \cdot 676\,\mathrm{mm} = 608.4\,\mathrm{mm}
$$

**Largeur de l’âme : la corde du cercle au niveau de la membrure comprimée, la plus petite entre les membrures**

$$
\begin{aligned}
  b_w &= 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}} \\
  &= 2 \cdot \sqrt{\left(\frac{900\,\mathrm{mm}}{2}\right)^{2} - \left(\frac{900\,\mathrm{mm}}{2} - 676\,\mathrm{mm} + 608.4\,\mathrm{mm}\right)^{2}} \\
  &= 474.4\,\mathrm{mm}
\end{aligned}
$$

**Section de la spirale : elle traverse la coupe deux fois**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4} = 2 \cdot \frac{\pi \cdot \left(10\,\mathrm{mm}\right)^{2}}{4} = 157\,\mathrm{mm}^{2}
$$

**Réduction de la résistance à la compression du béton dans les bielles de compression** *(SIA 262:2025, 4.2.1.7)*

$$
k_c = 0.55
$$

> **Hypothèse:** Par défaut, non vérifié dans la norme : la moitié de l’armature est tendue, les barres réparties uniformément sur le cercle ; b\_w est la corde à la hauteur de la membrure comprimée ; la spirale est faite de l’acier de l’armature longitudinale ; α\_min = 30° aussi en compression. L’effort tranchant compte à chaque profondeur, même là où SIA 262:2025, 4.3.3.4.1, permettrait près de la tête de prendre celui à la distance z · cot α.

**Inclinaison des bielles de compression : en degrés entiers entre 30° et 45°, celle qui donne la résistance la plus grande** *(SIA 262:2025, 4.3.3.3.2, (42); SIA 262:2025, 4.3.3.3.3)*

$$
\alpha = 30{}^{\circ}
$$

**Résistance de la spirale : 70 % des étriers verticaux** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
\begin{aligned}
  V_{Rd,s} &= 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha \\
  &= 0.7 \cdot \frac{157\,\mathrm{mm}^{2}}{150\,\mathrm{mm}} \cdot 608.4\,\mathrm{mm} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cot 30{}^{\circ} \\
  &= 335.9\,\mathrm{kN}
\end{aligned}
$$

**Résistance des bielles de compression** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
\begin{aligned}
  V_{Rd,c} &= b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha \\
  &= 474.4\,\mathrm{mm} \cdot 608.4\,\mathrm{mm} \cdot 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin 30{}^{\circ} \cdot \cos 30{}^{\circ} \\
  &= 1374.8\,\mathrm{kN}
\end{aligned}
$$

**Résistance à l’effort tranchant** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right] = 0.8 \cdot \min\left[335.9\,\mathrm{kN};\ 1374.8\,\mathrm{kN}\right] = 268.7\,\mathrm{kN}
$$

#### Résistance interne transversale – Tragsicherheit

**Résistance à la flexion aux points d’interpolation de l’effort normal, linéaire entre eux : elle est concave en N, la droite se trouve en dessous**

| $N_V\ [\mathrm{kN}]$ | $\eta_i \cdot M_{Rd}(N_V / \eta_i)\ [\mathrm{kNm}]$ |
| ---: | ---: |
| $436$ | $595.6$ |
| $670$ | $658.0$ |
| $903$ | $717.9$ |
| $1136$ | $775.3$ |
| $1370$ | $828.0$ |
| $1603$ | $876.9$ |
| $1836$ | $923.4$ |

**Profondeur sous le terrain où le moment s’approche le plus de la résistance à la flexion**

$$
z = 4.3\,\mathrm{m}
$$

**Effort normal à cet endroit, compression positive**

$$
N = 1747.1\,\mathrm{kN}
$$

**Effort tranchant à cet endroit, en valeur absolue**

$$
\left|V\right| = 4.6\,\mathrm{kN}
$$

**Force de traction longitudinale due à l’effort tranchant, pour moitié à chaque membrure : une traction dans l’axe** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha = 4.6\,\mathrm{kN} \cdot \cot 30{}^{\circ} = 8\,\mathrm{kN}
$$

**Effort normal avec lequel la section fléchit**

$$
N_V = N - F_{tVd} = 1747.1\,\mathrm{kN} - 8\,\mathrm{kN} = 1739.1\,\mathrm{kN}
$$

**Moment à cet endroit, en valeur absolue**

$$
\left|M\right| = 132.2\,\mathrm{kNm}
$$

**Résistance à la flexion à cet endroit, η\_i · M\_Rd(N\_V / η\_i), lue entre les points d’interpolation** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
M_{Rd} = 904\,\mathrm{kNm}
$$

**Moment face à la résistance à la flexion**

$$
\left|M\right| = 132.2\,\mathrm{kNm} \quad \le \quad M_{Rd} = 904\,\mathrm{kNm}
$$

**Degré de conformité**

$$
\alpha_{eff,M,\text{Tragsicherheit}} = \frac{M_{Rd}}{\left|M\right|} = \frac{904\,\mathrm{kNm}}{132.2\,\mathrm{kNm}} = 6.84 \quad \Rightarrow \quad \text{satisfait}
$$

**Profondeur sous le terrain où l’effort tranchant s’approche le plus de la résistance**

$$
z = 1.5\,\mathrm{m}
$$

**Effort tranchant à cet endroit, en valeur absolue**

$$
\left|V\right| = 100\,\mathrm{kN}
$$

**Effort tranchant face à la résistance à l’effort tranchant**

$$
\left|V\right| = 100\,\mathrm{kN} \quad \le \quad V_{Rd} = 268.7\,\mathrm{kN}
$$

**Degré de conformité**

$$
\alpha_{eff,V,\text{Tragsicherheit}} = \frac{V_{Rd}}{\left|V\right|} = \frac{268.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.69 \quad \Rightarrow \quad \text{satisfait}
$$

### Pression des terres : Paroi de cave

**Hauteur de la paroi**

$$
H = 3\,\mathrm{m}
$$

**Inclinaison de la paroi, comptée depuis la verticale** *(chap. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Inclinaison du terrain derrière la paroi** *(chap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Surcharge permanente sur le terrain** *(chap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Surcharge variable sur le terrain** *(chap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Profondeur du niveau de la nappe phréatique derrière la paroi**

$$
t_w = 1.8\,\mathrm{m}
$$

**Coefficient de charge de la pression des terres due au sol et à la surcharge** *(SIA 260:2013, tableau 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Coefficient de charge de la pression de l’eau** *(SIA 260:2013, tableau 1)*

$$
\gamma_W = 1.2
$$

**Épaisseur de Couche 1**

$$
d_{1} = 1\,\mathrm{m}
$$

**Charge volumique de Couche 1 au-dessus de l’eau souterraine, « Remblai »**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 1 sous l’eau souterraine, « Remblai »**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 1, caractéristique, « Remblai »**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Cohésion de Couche 1, caractéristique, « Remblai »**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Épaisseur de Couche 2**

$$
d_{2} = 2.5\,\mathrm{m}
$$

**Charge volumique de Couche 2 au-dessus de l’eau souterraine, « Gravier sableux »**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 2 sous l’eau souterraine, « Gravier sableux »**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 2, caractéristique, « Gravier sableux »**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Cohésion de Couche 2, caractéristique, « Gravier sableux »**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Charge volumique de l’eau souterraine, « Eau »**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Paroi et sol

> **Hypothèse:** La paroi en coupe, par mètre de longueur. La profondeur z se mesure verticalement vers le bas depuis la tête de la paroi ; les couches se superposent horizontalement depuis la tête, le terrain commence à la tête et est incliné de β. La surcharge est illimitée et uniforme sur le terrain, par mètre carré en vue en plan ; sous le niveau de la nappe phréatique, l’eau est hydrostatique.

> **Hypothèse:** α est positif là où la tête de la paroi surplombe le sol, β là où le terrain monte en s’éloignant de la paroi, δ là où le sol descend le long de la paroi (chap. 9.3.13, figure 9.3.12 et 9.3.13). e\_h pousse contre la paroi, e\_v est positif là où le sol entraîne la paroi vers le bas.

> **Hypothèse:** La pression des terres est une action du terrain de fondation : calculée avec les valeurs caractéristiques du sol (SIA 261:2020, 4.3.2.1, éq. (2)), dimensionnée avec le coefficient de charge de la SIA 260 (SIA 267:2013, 5.3.3.1). Les facteurs partiels γ\_φ et γ\_c (SIA 267:2013, tableau 1) n’interviennent donc pas.

**Paroi**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | $1.80$ | $10.0$ |

On calcule la pression des terres au repos. La paroi est rugueuse : δ = 2/3 · φ'\_k pour la pression des terres active, δ = β pour la pression des terres au repos, δ = −φ'\_k / 2 pour la butée (SIA 267:2013, 12.4.2.2, éq. (74) à (76)).

**Couches**

| Couche | Comportement | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Remblai | drainé | $0.00$ | $1.00$ | $19.0$ | $20.0$ | $30.0$ | $0.0$ | – |
| Gravier sableux | drainé | $1.00$ | $3.50$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |

#### Coefficients

**Coefficient de pression des terres au repos pour un sol normalement consolidé** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal et vertical** *(chap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Pression des terres au repos**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Remblai | $30.0$ | $0.0$ | $0.500$ | $0.500$ | $0.000$ |
| Gravier sableux | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |

#### Répartition sur la profondeur

**Contraintes dans le sol** *(chap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Pression des terres au repos** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

La pression des terres au repos se calcule sans cohésion.

La contribution de la surcharge variable est la pression des terres avec elle moins celle sans elle.

**Répartition, caractéristique**

| $z\ [\mathrm{m}]$ | Couche | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Remblai | $0.00$ | $0.00$ | $5.00$ | $0.00$ | $0.00$ |
| $1.00$ | Remblai | $19.00$ | $0.00$ | $14.50$ | $0.00$ | $0.00$ |
| $1.00$ | Gravier sableux | $19.00$ | $0.00$ | $13.63$ | $0.00$ | $0.00$ |
| $1.80$ | Gravier sableux | $35.80$ | $0.00$ | $21.53$ | $0.00$ | $0.00$ |
| $3.00$ | Gravier sableux | $62.20$ | $12.00$ | $28.30$ | $0.00$ | $12.00$ |

#### Résultantes

**Force et point d’application par mètre de paroi**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valeurs caractéristiques**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $39.3$ | $0.0$ | $1.96$ | – |
| Surcharge variable | $14.4$ | $0.0$ | $1.48$ | – |
| Eau | $7.2$ | $0.0$ | $2.60$ | – |
| Total | $60.9$ | $0.0$ | $1.92$ | – |

#### Valeurs de dimensionnement

> **Hypothèse:** Chaque force avec toutes ses composantes affectée du même coefficient (SIA 267:2013, 5.4.1.2).

**Pression des terres, horizontale** *(SIA 260:2013, tableau 1)*

$$
\begin{aligned}
  E_{h,d} &= \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k}) \\
  &= 1.35 \cdot (39.3\,\mathrm{kN}/\mathrm{m} + 14.4\,\mathrm{kN}/\mathrm{m}) \\
  &= 72.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Pression des terres, verticale** *(SIA 260:2013, tableau 1)*

$$
E_{v,d} = \gamma_{G,Q} \cdot (E_{v,G,k} + E_{v,Q,k}) = 1.35 \cdot (0\,\mathrm{kN}/\mathrm{m} + 0\,\mathrm{kN}/\mathrm{m}) = 0\,\mathrm{kN}/\mathrm{m}
$$

**Pression de l’eau, horizontale** *(SIA 260:2013, tableau 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k} = 1.2 \cdot 7.2\,\mathrm{kN}/\mathrm{m} = 8.6\,\mathrm{kN}/\mathrm{m}
$$

**Valeurs de dimensionnement**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $53.1$ | $0.0$ | $1.96$ | – |
| Surcharge variable | $19.4$ | $0.0$ | $1.48$ | – |
| Eau | $8.6$ | $0.0$ | $2.60$ | – |
| Total | $81.2$ | $0.0$ | $1.91$ | – |

#### Non calculé

> **Remarque:** Si l’on compacte derrière la paroi, la pression de compactage est aussi à prendre en compte ; en cas de fort compactage, elle peut dépasser la pression des terres au repos (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Remarque:** La répartition n’est pas redistribuée ; SIA 261:2020, 4.3.3.1, tableau 2 indique comment l’étayage de la paroi la redistribue.

> **Remarque:** Si la paroi est encastrée dans le sol en pied, le coefficient de charge ne s’applique qu’au-dessus du niveau de fouille ; en dessous, la pression des terres active compte sans coefficient (SIA 267:2013, 12.5.2.1, éq. (77), (78), figure 9).

### Pression des terres : Mur de soutènement

**Hauteur de la paroi**

$$
H = 1.5\,\mathrm{m}
$$

**Inclinaison de la paroi, comptée depuis la verticale** *(chap. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Inclinaison du terrain derrière la paroi** *(chap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Surcharge permanente sur le terrain** *(chap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Surcharge variable sur le terrain** *(chap. 9.3.10)*

$$
q_Q = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Coefficient de résistance de la butée** *(SIA 267:2013, 5.3.5.5 à 5.3.5.7, éq. (13), (14))*

$$
\gamma_M = 1.4
$$

**Épaisseur de Couche 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Charge volumique de Couche 1 au-dessus de l’eau souterraine, « Moraine »**

$$
\gamma_{1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 1 sous l’eau souterraine, « Moraine »**

$$
\gamma_{g,1} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 1, caractéristique, « Moraine »**

$$
\varphi'_{k,1} = 36{}^{\circ}
$$

**Cohésion de Couche 1, caractéristique, « Moraine »**

$$
c'_{k,1} = 5\,\mathrm{kPa}
$$

#### Paroi et sol

> **Hypothèse:** La paroi en coupe, par mètre de longueur. La profondeur z se mesure verticalement vers le bas depuis la tête de la paroi ; les couches se superposent horizontalement depuis la tête, le terrain commence à la tête et est incliné de β. La surcharge est illimitée et uniforme sur le terrain, par mètre carré en vue en plan ; sous le niveau de la nappe phréatique, l’eau est hydrostatique.

> **Hypothèse:** α est positif là où la tête de la paroi surplombe le sol, β là où le terrain monte en s’éloignant de la paroi, δ là où le sol descend le long de la paroi (chap. 9.3.13, figure 9.3.12 et 9.3.13). e\_h pousse contre la paroi, e\_v est positif là où le sol entraîne la paroi vers le bas.

> **Hypothèse:** La butée est une résistance du terrain de fondation : calculée avec les valeurs caractéristiques du sol (SIA 261:2020, 4.3.2.1, éq. (2)), dimensionnée avec γ\_M (SIA 267:2013, 5.3.5.5 à 5.3.5.7, éq. (13), (14)). Les facteurs partiels γ\_φ et γ\_c (SIA 267:2013, tableau 1) n’interviennent donc pas.

**Paroi**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $1.50$ | $0.0$ | $0.0$ | $0.0$ | $0.0$ | aucune eau souterraine | – |

On calcule la butée. La paroi est rugueuse : δ = 2/3 · φ'\_k pour la pression des terres active, δ = β pour la pression des terres au repos, δ = −φ'\_k / 2 pour la butée (SIA 267:2013, 12.4.2.2, éq. (74) à (76)).

**Couches**

| Couche | Comportement | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | drainé | $0.00$ | $2.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Butée selon Coulomb** *(chap. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Horizontal et vertical** *(chap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Butée**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $36.0$ | $-18.0$ | $8.022$ | $7.630$ | $-2.479$ |

**Comparaison avec une surface de glissement courbe**

| Couche | $\varphi\ [^\circ]$ | $K_{ph}$ | $K_{ph,CK}$ | $K_{ph} / K_{ph,CK} - 1\ [\%]$ |
| ---: | ---: | ---: | ---: | ---: |
| Moraine | $36.0$ | $7.63$ | $7.13$ | $7.1$ |

K\_ph,CK est la butée selon Caquot-Kérisel avec une surface de glissement courbe (chap. 10.3, tableau 10.6, lue, pour φ' de 15° à 45°). Avec une surface de glissement plane, Coulomb donne davantage ; jusqu’à \|δ\| ≤ φ'/2, l’écart reste faible, et Coulomb s’applique (chap. 9.3.8, 10.3).

#### Surface de glissement

**Coin avec une surface de glissement plane** *(chap. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Butée du coin** *(chap. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

> **Remarque:** Dans le livre, le dénominateur de l contient cos α au lieu de cos ϑ (chap. 14.5) – une coquille : pour α = β = 0, cela donnerait H / tan ϑ, alors que la surface de glissement mesure H / sin ϑ. Ici figure cos ϑ.

Pour chaque couche, l’inclinaison ϑ sous laquelle son coin sans cohésion donne la butée la plus petite – le même coin dont provient son K ; la cohésion compte ensuite séparément.

**Inclinaison de la surface de glissement**

| Couche | $\vartheta\ [^\circ]$ |
| ---: | ---: |
| Moraine | $16.75$ |

Angles du coin de glissement, x horizontalement depuis la tête de la paroi vers le sol, z vers le bas depuis la tête, en m : (0.00; 0.00), (0.00; 1.50) et (4.98; 0.00).

#### Répartition sur la profondeur

**Contraintes dans le sol** *(chap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Butée** *(SIA 261:2020, 4.3.2.5, éq. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Répartition, caractéristique**

| $z\ [\mathrm{m}]$ | Couche | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Moraine | $0.00$ | $0.00$ | $27.62$ | $-8.97$ | $0.00$ |
| $1.50$ | Moraine | $33.00$ | $0.00$ | $279.40$ | $-90.78$ | $0.00$ |

#### Résultantes

**Force et point d’application par mètre de paroi**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valeurs caractéristiques**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |
| Surcharge variable | $0.0$ | $0.0$ | – | – |
| Eau | $0.0$ | $0.0$ | – | – |
| Total | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |

#### Valeurs de dimensionnement

> **Hypothèse:** Chaque force avec toutes ses composantes affectée du même coefficient (SIA 267:2013, 5.4.1.2).

**Butée, horizontale** *(SIA 267:2013, 5.3.5.5 à 5.3.5.7, éq. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M} = \frac{230.3\,\mathrm{kN}/\mathrm{m}}{1.4} = 164.5\,\mathrm{kN}/\mathrm{m}
$$

**Butée, verticale** *(SIA 267:2013, 5.3.5.5 à 5.3.5.7, éq. (13), (14))*

$$
R_{v,d} = \frac{E_{pv,G,k}}{\gamma_M} = \frac{-74.8\,\mathrm{kN}/\mathrm{m}}{1.4} = -53.4\,\mathrm{kN}/\mathrm{m}
$$

La surcharge variable ne compte pas dans la butée : elle agit favorablement et n’est pas toujours présente – par défaut, non vérifié dans la norme.

**Valeurs de dimensionnement**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $164.5$ | $-53.4$ | $0.96$ | $0.96$ |
| Surcharge variable | ne compte pas | – | – | – |
| Eau | $0.0$ | $0.0$ | – | – |

#### Non calculé

> **Remarque:** Si l’on compacte derrière la paroi, la pression de compactage est aussi à prendre en compte ; en cas de fort compactage, elle peut dépasser la pression des terres au repos (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Remarque:** La répartition n’est pas redistribuée ; SIA 261:2020, 4.3.3.1, tableau 2 indique comment l’étayage de la paroi la redistribue.

> **Remarque:** La butée suppose un déplacement de la paroi vers le sol compatible avec la structure porteuse ; sinon, elle compte moins, ou le sol est calculé comme partie de la structure porteuse (SIA 261:2020, 4.3.1.5).

> **Remarque:** Avec δ \< 0, la butée pousse la paroi vers le haut : les forces verticales sur la paroi, son poids compris, doivent être dirigées vers le bas, sinon le frottement de paroi est surestimé (chap. 10.3; SIA 267:2013, 12.4.2.2).

> **Remarque:** Si la stabilité dépend de la butée, le fond de fouille devant la paroi se situe Δa plus bas : pour une paroi autoportante 10 % de sa hauteur, pour une paroi étayée 10 % de la hauteur entre l’étai le plus bas et le fond de fouille, au plus 0.50 m dans chaque cas (SIA 267:2013, 12.4.2.1).

### Mur de soutènement : Mur en L

**Hauteur du mur de la base de la fondation jusqu’en haut**

$$
H = 4\,\mathrm{m}
$$

**Épaisseur de la paroi en haut**

$$
d_o = 0.3\,\mathrm{m}
$$

**Épaisseur de la paroi en bas, à la semelle**

$$
d_u = 0.3\,\mathrm{m}
$$

**Épaisseur de la semelle**

$$
h_F = 0.4\,\mathrm{m}
$$

**Longueur de la semelle devant la paroi**

$$
l_V = 0.7\,\mathrm{m}
$$

**Longueur de la semelle derrière la paroi**

$$
l_H = 2.1\,\mathrm{m}
$$

**Inclinaison du terrain derrière le mur** *(chap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Surcharge permanente sur le terrain** *(chap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Surcharge variable sur le terrain** *(chap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Profondeur de la base de la fondation sous le terrain à l’avant**

$$
t = 1\,\mathrm{m}
$$

**Effort normal permanent en tête du mur**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Force horizontale permanente en tête du mur**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Moment permanent en tête du mur**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Effort normal variable en tête du mur**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Force horizontale variable en tête du mur**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Moment variable en tête du mur**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Part de la pression des terres au repos dans la pression des terres active majorée**

$$
\mu = 0.5
$$

**Enrobage de la paroi, à l’avant et à l’arrière**

$$
c_W = 40\,\mathrm{mm}
$$

**Enrobage de la semelle en haut**

$$
c_o = 40\,\mathrm{mm}
$$

**Enrobage de la semelle en bas**

$$
c_u = 50\,\mathrm{mm}
$$

**Diamètre de l’armature à l’arrière de la paroi**

$$
\varnothing_{W,h} = 18\,\mathrm{mm}
$$

**Espacement de l’armature à l’arrière de la paroi**

$$
s_{W,h} = 150\,\mathrm{mm}
$$

**Diamètre de l’armature à l’avant de la paroi**

$$
\varnothing_{W,v} = 14\,\mathrm{mm}
$$

**Espacement de l’armature à l’avant de la paroi**

$$
s_{W,v} = 150\,\mathrm{mm}
$$

**Diamètre de l’armature de la semelle en haut**

$$
\varnothing_{F,o} = 18\,\mathrm{mm}
$$

**Espacement de l’armature de la semelle en haut**

$$
s_{F,o} = 150\,\mathrm{mm}
$$

**Diamètre de l’armature de la semelle en bas**

$$
\varnothing_{F,u} = 14\,\mathrm{mm}
$$

**Espacement de l’armature de la semelle en bas**

$$
s_{F,u} = 150\,\mathrm{mm}
$$

**Diamètre des barres longitudinales**

$$
\varnothing_l = 14\,\mathrm{mm}
$$

**Espacement des barres longitudinales**

$$
s_l = 150\,\mathrm{mm}
$$

**Coefficient de charge du poids, défavorable** *(SIA 260:2013, tableau 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Coefficient de charge du poids, favorable, pour la rupture du sol de fondation et le glissement** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Coefficient de charge du poids, favorable, pour le basculement** *(SIA 260:2013, 4.4.3.2, tableau 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Coefficient de charge des charges variables autres que la pression des terres** *(SIA 260:2013, tableau 1)*

$$
\gamma_Q = 1.5
$$

**Coefficient de charge de la pression des terres due au sol et à la surcharge** *(SIA 260:2013, tableau 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Part des charges variables en service**

$$
\psi = 1
$$

**Diamètre maximal du granulat**

$$
D_{max} = 32\,\mathrm{mm}
$$

**Épaisseur de Couche 1**

$$
d_{1} = 3.4\,\mathrm{m}
$$

**Charge volumique de Couche 1 au-dessus de l’eau souterraine, « Gravier sableux »**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 1 sous l’eau souterraine, « Gravier sableux »**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 1, caractéristique, « Gravier sableux »**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Cohésion de Couche 1, caractéristique, « Gravier sableux »**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Épaisseur de Couche 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Charge volumique de Couche 2 au-dessus de l’eau souterraine, « Moraine »**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 2 sous l’eau souterraine, « Moraine »**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 2, caractéristique, « Moraine »**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Cohésion de Couche 2, caractéristique, « Moraine »**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Module de compressibilité du terrain de fondation, « Moraine »** *(chap. 11.3)*

$$
M_E = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Accélération de la pesanteur pour le poids propre (selon l’utilisateur)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Forme

> **Hypothèse:** Le mur en coupe, par mètre de longueur. x compte depuis l’arête avant de la base de la fondation vers l’arrière, la profondeur depuis le haut du mur vers le bas ; les couches sont horizontales, devant comme derrière.

**Largeur de la base de la fondation**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

#### Poids

**Poids par volume du béton armé**

$$
\gamma_c = \rho_{sb} \cdot g = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 25\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Poids de la paroi**

$$
\begin{aligned}
  G_W &= \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right) \\
  &= 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.3\,\mathrm{m} + 0.3\,\mathrm{m}}{2} \cdot \left(4\,\mathrm{m} - 0.4\,\mathrm{m}\right) \\
  &= 27\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Poids de la semelle**

$$
G_F = \gamma_c \cdot B \cdot h_F = 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot 3.1\,\mathrm{m} \cdot 0.4\,\mathrm{m} = 31\,\mathrm{kN}/\mathrm{m}
$$

Le sol sur la semelle compte comme poids, au-dessus de l’eau souterraine avec γ, au-dessous avec γ\_g. Un poids à la distance x de l’arête avant tourne avec G · (B/2 − x) autour du milieu de la base de la fondation.

**Les poids et leur position**

| Corps | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Paroi | $G_W$ | $27.0$ | $0.850$ |
| Semelle | $G_F$ | $31.0$ | $1.550$ |
| Sol sur la semelle derrière | $G_B$ | $159.2$ | $2.050$ |
| Sol sur la semelle devant | $G_V$ | $9.0$ | $0.350$ |

### Pression des terres pour la stabilité

> **Hypothèse:** La pression des terres agit sur un plan vertical fictif à l’extrémité arrière de la semelle, de la base de la fondation jusqu’au terrain au-dessus, parallèlement au terrain ; le sol devant ce plan compte comme poids (par défaut, non vérifié dans la norme). Le livre prend pour cela un plan incliné (chap. 9.3.17) : avec une semelle longue, les deux donnent la même chose ; avec une courte, le plan vertical est du côté de la sécurité.

> **Hypothèse:** La paroi en coupe, par mètre de longueur. La profondeur z se mesure verticalement vers le bas depuis la tête de la paroi ; les couches se superposent horizontalement depuis la tête, le terrain commence à la tête et est incliné de β. La surcharge est illimitée et uniforme sur le terrain, par mètre carré en vue en plan ; sous le niveau de la nappe phréatique, l’eau est hydrostatique.

> **Hypothèse:** α est positif là où la tête de la paroi surplombe le sol, β là où le terrain monte en s’éloignant de la paroi, δ là où le sol descend le long de la paroi (chap. 9.3.13, figure 9.3.12 et 9.3.13). e\_h pousse contre la paroi, e\_v est positif là où le sol entraîne la paroi vers le bas.

> **Hypothèse:** La pression des terres est une action du terrain de fondation : calculée avec les valeurs caractéristiques du sol (SIA 261:2020, 4.3.2.1, éq. (2)), dimensionnée avec le coefficient de charge de la SIA 260 (SIA 267:2013, 5.3.3.1). Les facteurs partiels γ\_φ et γ\_c (SIA 267:2013, tableau 1) n’interviennent donc pas.

#### Paroi et sol

**Paroi**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | aucune eau souterraine | – |

On calcule la pression des terres active. « La paroi » est un plan fictif dans le sol : sol y frotte contre sol, et la pression des terres agit parallèlement au terrain, δ = β (chap. 9.3.17).

**Couches**

| Couche | Comportement | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | drainé | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drainé | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Pression des terres active selon Coulomb** *(chap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Horizontal et vertical** *(chap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Pression des terres active**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Moraine | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

#### Répartition sur la profondeur

**Contraintes dans le sol** *(chap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Pression des terres active** *(SIA 261:2020, 4.3.2.3, éq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Là où la pression des terres active avec cohésion serait inférieure à 5 kN/m², 5 kN/m² s’applique (SIA 261:2020, 4.3.2.2). Jusqu’où est fixé par défaut, non vérifié dans la norme : jusqu’à ce que la valeur calculée atteigne 5 kN/m² – ainsi la répartition ne saute pas.

La contribution de la surcharge variable est la pression des terres avec elle moins celle sans elle ; là où elle déplace la zone de traction, elle peut être localement négative.

**Répartition, caractéristique**

| $z\ [\mathrm{m}]$ | Couche | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravier sableux | $0.00$ | $0.00$ | $3.07$ | $0.00$ | $0.00$ |
| $3.40$ | Gravier sableux | $71.40$ | $0.00$ | $25.01$ | $0.00$ | $0.00$ |
| $3.40$ | Moraine | $71.40$ | $0.00$ | $16.04$ | $0.00$ | $0.00$ |
| $4.00$ | Moraine | $84.60$ | $0.00$ | $19.46$ | $0.00$ | $0.00$ |

#### Résultantes

**Force et point d’application par mètre de paroi**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valeurs caractéristiques**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $46.4$ | $0.0$ | $2.55$ | – |
| Surcharge variable | $12.0$ | $0.0$ | $1.96$ | – |
| Eau | $0.0$ | $0.0$ | – | – |
| Total | $58.4$ | $0.0$ | $2.43$ | – |

### Pression des terres pour le béton et le service

En service, le mur se déplace moins, et on compacte derrière lui : en règle générale, au moins la pression des terres active majorée y est valable (SIA 267:2013, 12.4.3.2, 12.4.3.3). Le béton se calcule aussi avec elle.

#### Paroi et sol

**Paroi**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | aucune eau souterraine | – |

On calcule la pression des terres active majorée, avec μ = 0.5 entre la pression des terres active et la pression des terres au repos. « La paroi » est un plan fictif dans le sol : sol y frotte contre sol, et la pression des terres agit parallèlement au terrain, δ = β (chap. 9.3.17).

**Couches**

| Couche | Comportement | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | drainé | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drainé | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Pression des terres active selon Coulomb** *(chap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Coefficient de pression des terres au repos pour un sol normalement consolidé** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal et vertical** *(chap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Pression des terres active**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Moraine | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

**Pression des terres au repos**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |
| Moraine | $36.0$ | $0.0$ | $0.412$ | $0.412$ | $0.000$ |

#### Répartition sur la profondeur

**Contraintes dans le sol** *(chap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Pression des terres active** *(SIA 261:2020, 4.3.2.3, éq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Pression des terres au repos** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Active majorée, par composante** *(par défaut, non vérifié dans la norme)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Hypothèse:** La part μ est fixée par défaut, non vérifiée dans la norme ; par défaut, μ = 0.5, la moyenne de la pression des terres active et de la pression des terres au repos.

La pression des terres au repos se calcule sans cohésion.

Là où la pression des terres active avec cohésion serait inférieure à 5 kN/m², 5 kN/m² s’applique (SIA 261:2020, 4.3.2.2). Jusqu’où est fixé par défaut, non vérifié dans la norme : jusqu’à ce que la valeur calculée atteigne 5 kN/m² – ainsi la répartition ne saute pas.

La contribution de la surcharge variable est la pression des terres avec elle moins celle sans elle ; là où elle déplace la zone de traction, elle peut être localement négative.

**Répartition, caractéristique**

| $z\ [\mathrm{m}]$ | Couche | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravier sableux | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Gravier sableux | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Moraine | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $4.00$ | Moraine | $84.60$ | $0.00$ | $29.23$ | $0.00$ | $0.00$ |

#### Résultantes

**Force et point d’application par mètre de paroi**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valeurs caractéristiques**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $61.4$ | $0.0$ | $2.60$ | – |
| Surcharge variable | $15.2$ | $0.0$ | $1.96$ | – |
| Eau | $0.0$ | $0.0$ | – | – |
| Total | $76.6$ | $0.0$ | $2.47$ | – |

> **Hypothèse:** Sans eau souterraine : un drainage maintient l’eau derrière le mur sous la base de la fondation. La rupture du sol de fondation se calcule avec un niveau d’eau à sa hauteur.

### Forces à la base

N appuie vers le bas, T pousse vers l’avant, M tourne autour du milieu de la base de la fondation et est positif là où il augmente la pression à l’arête avant. Toutes les forces par mètre de mur.

**Somme à la base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Poids défavorable, γ\_G,sup

Pour la rupture du sol de fondation et le glissement : le poids défavorable, avec les charges verticales variables.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Paroi | $27.0$ | $0.0$ | $18.9$ | $1.35$ |
| Semelle | $31.0$ | $0.0$ | $0.0$ | $1.35$ |
| Sol sur la semelle derrière | $159.2$ | $0.0$ | $-79.6$ | $1.35$ |
| Sol sur la semelle devant | $9.0$ | $0.0$ | $10.8$ | $1.35$ |
| Surcharge variable sur la semelle | $21.0$ | $0.0$ | $-10.5$ | $1.50$ |
| Pression des terres due au sol et à la surcharge permanente | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Pression des terres due à la surcharge variable | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Effort normal à la base de la fondation**

$$
N_S = 336.8\,\mathrm{kN}/\mathrm{m}
$$

**Cisaillement à la base**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 134.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 83.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Poids favorable, γ\_G,inf

Pour la rupture du sol de fondation et le glissement : le poids favorable, sans les charges verticales variables.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Paroi | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Semelle | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Sol sur la semelle derrière | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Sol sur la semelle devant | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Surcharge variable sur la semelle | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Pression des terres due au sol et à la surcharge permanente | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Pression des terres due à la surcharge variable | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Effort normal à la base de la fondation**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Cisaillement à la base**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 119.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 26.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Basculement, type 1

Pour le basculement, état limite de type 1 : le poids favorable ; une charge verticale variable ne compte que là où elle augmente l’excentricité.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Paroi | $27.0$ | $0.0$ | $18.9$ | $0.90$ |
| Semelle | $31.0$ | $0.0$ | $0.0$ | $0.90$ |
| Sol sur la semelle derrière | $159.2$ | $0.0$ | $-79.6$ | $0.90$ |
| Sol sur la semelle devant | $9.0$ | $0.0$ | $10.8$ | $0.90$ |
| Surcharge variable sur la semelle | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Pression des terres due au sol et à la surcharge permanente | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Pression des terres due à la surcharge variable | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Effort normal à la base de la fondation**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 16.4\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, pour le noyau central

En service, pour le noyau central : tout avec un coefficient de 1, les charges variables multipliées par ψ ; une charge verticale variable ne compte que là où elle augmente l’excentricité.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Paroi | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Semelle | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Sol sur la semelle derrière | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Sol sur la semelle devant | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Surcharge variable sur la semelle | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Pression des terres due au sol et à la surcharge permanente | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Pression des terres due à la surcharge variable | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Effort normal à la base de la fondation**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 31.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, pour le tassement

En service, pour le tassement : tout avec un coefficient de 1, les charges variables multipliées par ψ.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Paroi | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Semelle | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Sol sur la semelle derrière | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Sol sur la semelle devant | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Surcharge variable sur la semelle | $21.0$ | $0.0$ | $-10.5$ | $1.00$ |
| Pression des terres due au sol et à la surcharge permanente | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Pression des terres due à la surcharge variable | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Effort normal à la base de la fondation**

$$
N_S = 247.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 56.5\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 115\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 44.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Forces dans la paroi et la semelle

> **Hypothèse:** La paroi s’élève librement depuis la semelle, où elle est encastrée. Sur sa face arrière agit la pression des terres pour le béton et le service, depuis le haut du mur et parallèlement au terrain, ainsi que l’eau à l’arrière et ce qui agit en tête. Le sol et l’eau devant la paroi et son effort normal aident et ne comptent pas – par défaut, non vérifié dans la norme.

> **Hypothèse:** La semelle dépasse librement devant et derrière la paroi. D’en haut agissent son poids, le sol, la surcharge et, à l’extrémité arrière, la part verticale de la pression des terres ; d’en bas, la pression et la sous-pression. On calcule avec γ\_G,sup = 1.35 et γ\_G,inf = 1.00, chaque fois avec et sans chaque charge verticale variable avec γ\_Q = 1.50. Les forces horizontales dans la semelle ne comptent pas – par défaut, non vérifié dans la norme.

**Pression des terres sur la face arrière de la paroi, caractéristique, z depuis le haut**

| $z\ [\mathrm{m}]$ | Couche | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravier sableux | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Gravier sableux | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Moraine | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $3.60$ | Moraine | $75.80$ | $0.00$ | $26.27$ | $0.00$ | $0.00$ |

**Les cas de la semelle : forces à la base et leur pression**

| Cas | $N\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Poids défavorable, γ\_G,sup, sans charge verticale variable | $305.3$ | $90.4$ | $154.9$ | $42.0$ |
| Poids défavorable, γ\_G,sup, avec : Surcharge variable sur la semelle | $336.8$ | $74.6$ | $155.2$ | $62.0$ |
| Poids favorable, γ\_G,inf, sans charge verticale variable | $226.1$ | $107.9$ | $140.3$ | $5.6$ |
| Poids favorable, γ\_G,inf, avec : Surcharge variable sur la semelle | $257.6$ | $92.1$ | $140.6$ | $25.6$ |

#### Rigidité vis-à-vis du sol

**Rigidité relative** *(chap. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3} = \frac{1}{12} \cdot \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{MN}/\mathrm{m}^{2}} \cdot \left(\frac{0.4\,\mathrm{m}}{3.1\,\mathrm{m}}\right)^{3} = 0.0602
$$

#### Non calculé

> **Remarque:** La semelle n’est pas rigide vis-à-vis du sol, K \< 0.1 (chap. 11.3) : la pression n’est pas linéaire, et le tassement se calcule comme souple, sous le milieu.

> **Remarque:** Ne sont pas calculés la pression due au compactage derrière la paroi (SIA 267:2013, 12.4.3.6), ni l’angle : comment les barres de la paroi sont ancrées dans la semelle.

> **Remarque:** Cette app ne contrôle pas si toute la pente glisse avec le mur : c’est l’app « Talus » qui le calcule.

### Basculement

À la base, d’après le calcul du mur – Basculement, type 1.

**Effort normal à la base de la fondation**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e = \frac{M_S}{N_S} = \frac{78.9\,\mathrm{kNm}/\mathrm{m}}{203.5\,\mathrm{kN}/\mathrm{m}} = 0.388\,\mathrm{m}
$$

**Largeur de la base de la fondation**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Excentricité limite : le double du rayon du noyau central** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{3.1\,\mathrm{m}}{3} = 1.033\,\mathrm{m}
$$

**Le joint de la base s’ouvre au plus jusqu’à l’axe**

$$
\left|e\right| = 0.388\,\mathrm{m} \quad \le \quad e_{gr} = 1.033\,\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{1.033\,\mathrm{m}}{0.388\,\mathrm{m}} = 2.66 \quad \Rightarrow \quad \text{satisfait}
$$

### Résultante dans le noyau central

À la base, d’après le calcul du mur – Service, pour le noyau central.

**Effort normal à la base de la fondation**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e = \frac{M_S}{N_S} = \frac{67\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.296\,\mathrm{m}
$$

**Largeur de la base de la fondation**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Rayon du noyau central** *(chap. 11.4)*

$$
e_K = \frac{B}{6} = \frac{3.1\,\mathrm{m}}{6} = 0.517\,\mathrm{m}
$$

**La résultante se trouve dans le noyau central**

$$
\left|e\right| = 0.296\,\mathrm{m} \quad \le \quad e_K = 0.517\,\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.517\,\mathrm{m}}{0.296\,\mathrm{m}} = 1.74 \quad \Rightarrow \quad \text{satisfait}
$$

### Flexion

#### Flexion – paroi

Vérifié au nu et en 8 endroits jusqu’à l’extrémité libre ; ici le déterminant.

**Coupe dans la paroi, au-dessus de la face supérieure de la semelle**

$$
s = 0\,\mathrm{m}
$$

**Ce qui agit au-delà de la coupe ; positif là où cela tend « face arrière de la paroi »**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Pression des terres due au sol et à la surcharge permanente | $51.6$ | $63.3$ | $1.35$ |
| Pression des terres due à la surcharge variable | $13.9$ | $25.2$ | $1.35$ |

**Moment à la coupe, avec les coefficients**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}
$$

**Hauteur statique**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Armature par mètre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Force de traction de l’armature plastifiée**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur du diagramme rectangulaire des contraintes, par mètre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Hauteur de la zone comprimée** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Bras de levier interne**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Résistance à la flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Moment face à la résistance à la flexion**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{M,\text{Wand}} = \frac{M_{Rd}}{M_{Ed}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{119.5\,\mathrm{kNm}/\mathrm{m}} = 1.44 \quad \Rightarrow \quad \text{satisfait}
$$

#### Flexion – semelle à l’avant

Vérifié au nu et en 8 endroits jusqu’à l’extrémité libre ; ici le déterminant.

Déterminant : Poids défavorable, γ\_G,sup, avec : Surcharge variable sur la semelle. La pression correspondante figure sous « Forces dans la paroi et la semelle ».

**Coupe dans la semelle, devant la face avant de la paroi**

$$
s = 0\,\mathrm{m}
$$

**Ce qui agit au-delà de la coupe ; positif là où cela tend « semelle en bas »**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Poids de la semelle | $-7.0$ | $-2.4$ | $1.35$ |
| Sol sur la semelle devant | $-9.0$ | $-3.1$ | $1.35$ |
| Pression sous la base de la fondation, avec les coefficients | $101.3$ | $36.3$ | $1.00$ |

**Moment à la coupe, avec les coefficients**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m}
$$

**Hauteur statique**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Armature par mètre**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Force de traction de l’armature plastifiée**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur du diagramme rectangulaire des contraintes, par mètre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Hauteur de la zone comprimée** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Bras de levier interne**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Résistance à la flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Moment face à la résistance à la flexion**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{M,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{Ed}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{28.8\,\mathrm{kNm}/\mathrm{m}} = 5.15 \quad \Rightarrow \quad \text{satisfait}
$$

#### Flexion – semelle à l’arrière

Vérifié au nu et en 8 endroits jusqu’à l’extrémité libre ; ici le déterminant.

Déterminant : Poids favorable, γ\_G,inf, sans charge verticale variable. La pression correspondante figure sous « Forces dans la paroi et la semelle ».

**Coupe dans la semelle, derrière la face arrière de la paroi**

$$
s = 0\,\mathrm{m}
$$

**Ce qui agit au-delà de la coupe ; positif là où cela tend « semelle en haut »**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Poids de la semelle | $21.0$ | $22.1$ | $1.00$ |
| Sol sur la semelle derrière | $159.2$ | $167.1$ | $1.00$ |
| Pression sous la base de la fondation, avec les coefficients | $-107.6$ | $-79.4$ | $1.00$ |

**Moment à la coupe, avec les coefficients**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m}
$$

**Hauteur statique**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Armature par mètre**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Force de traction de l’armature plastifiée**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur du diagramme rectangulaire des contraintes, par mètre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Hauteur de la zone comprimée** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Bras de levier interne**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Résistance à la flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Moment face à la résistance à la flexion**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{M,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{Ed}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{109.8\,\mathrm{kNm}/\mathrm{m}} = 2.23 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : paroi (le degré de conformité le plus faible).

### Effort tranchant

**Coefficient du granulat** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{en}\ \mathrm{mm},\ f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

#### Effort tranchant – paroi

Vérifié à d\_v/2 du nu et en 8 endroits plus à l’extérieur ; ici le déterminant.

**Coupe dans la paroi, au-dessus de la face supérieure de la semelle** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.126\,\mathrm{m}
$$

**Ce qui agit au-delà de la coupe ; positif là où cela tend « face arrière de la paroi »**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Pression des terres due au sol et à la surcharge permanente | $48.8$ | $57.0$ | $1.35$ |
| Pression des terres due à la surcharge variable | $13.5$ | $23.5$ | $1.35$ |

**Effort tranchant à la coupe, avec les coefficients**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur statique**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Moment dans la coupe**

$$
m_{Ed} = 108.7\,\mathrm{kNm}/\mathrm{m}
$$

**Résistance à la flexion dans la coupe, par mètre de largeur** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
m_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Déformation spécifique de l’armature** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{108.7\,\mathrm{kNm}/\mathrm{m}}{171.5\,\mathrm{kNm}/\mathrm{m}} = 1.38\,\text{‰}
$$

**Coefficient pour la résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 1.38\,\text{‰} \cdot 251 \cdot 1.2} = 0.7068 \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7068 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 251\,\mathrm{mm} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Effort tranchant face à la résistance**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{V,\text{Wand}} = \frac{v_{Rd}}{V_{Ed}} = \frac{194.3\,\mathrm{kN}/\mathrm{m}}{84.1\,\mathrm{kN}/\mathrm{m}} = 2.31 \quad \Rightarrow \quad \text{satisfait}
$$

#### Effort tranchant – semelle à l’avant

Vérifié à d\_v/2 du nu et en 8 endroits plus à l’extérieur ; ici le déterminant.

Déterminant : Poids défavorable, γ\_G,sup, avec : Surcharge variable sur la semelle. La pression correspondante figure sous « Forces dans la paroi et la semelle ».

**Coupe dans la semelle, devant la face avant de la paroi** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.172\,\mathrm{m}
$$

**Ce qui agit au-delà de la coupe ; positif là où cela tend « semelle en bas »**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Poids de la semelle | $-5.3$ | $-1.4$ | $1.35$ |
| Sol sur la semelle devant | $-6.8$ | $-1.8$ | $1.35$ |
| Pression sous la base de la fondation, avec les coefficients | $77.8$ | $20.9$ | $1.00$ |

**Effort tranchant à la coupe, avec les coefficients**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur statique**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Moment dans la coupe**

$$
m_{Ed} = 16.6\,\mathrm{kNm}/\mathrm{m}
$$

**Résistance à la flexion dans la coupe, par mètre de largeur** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
m_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Déformation spécifique de l’armature** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{16.6\,\mathrm{kNm}/\mathrm{m}}{148.1\,\mathrm{kNm}/\mathrm{m}} = 0.24\,\text{‰}
$$

**Coefficient pour la résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.24\,\text{‰} \cdot 343 \cdot 1.2} = 0.9086 \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.9086 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 343\,\mathrm{mm} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Effort tranchant face à la résistance**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{V,\text{Fussplatte vorn}} = \frac{v_{Rd}}{V_{Ed}} = \frac{341.4\,\mathrm{kN}/\mathrm{m}}{61.6\,\mathrm{kN}/\mathrm{m}} = 5.54 \quad \Rightarrow \quad \text{satisfait}
$$

#### Effort tranchant – semelle à l’arrière

> **Hypothèse:** La semelle à l’arrière est suspendue à la paroi au lieu de reposer sur elle : on la vérifie donc dès le nu et non seulement à d\_v/2 de celui-ci (par défaut, non vérifié dans la norme), et en 8 endroits plus à l’extérieur ; ici le déterminant.

Déterminant : Poids défavorable, γ\_G,sup, avec : Surcharge variable sur la semelle. La pression correspondante figure sous « Forces dans la paroi et la semelle ».

**Coupe dans la semelle, derrière la face arrière de la paroi** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0\,\mathrm{m}
$$

**Ce qui agit au-delà de la coupe ; positif là où cela tend « semelle en haut »**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Poids de la semelle | $21.0$ | $22.1$ | $1.35$ |
| Sol sur la semelle derrière | $159.2$ | $167.1$ | $1.35$ |
| Surcharge variable sur la semelle | $21.0$ | $22.1$ | $1.50$ |
| Pression sous la base de la fondation, avec les coefficients | $-196.6$ | $-183.2$ | $1.00$ |

**Effort tranchant à la coupe, avec les coefficients**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur statique**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Moment dans la coupe**

$$
m_{Ed} = 105.3\,\mathrm{kNm}/\mathrm{m}
$$

**Résistance à la flexion dans la coupe, par mètre de largeur** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
m_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Déformation spécifique de l’armature** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{105.3\,\mathrm{kNm}/\mathrm{m}}{245.3\,\mathrm{kNm}/\mathrm{m}} = 0.93\,\text{‰}
$$

**Coefficient pour la résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.93\,\text{‰} \cdot 351 \cdot 1.2} = 0.7179 \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7179 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 351\,\mathrm{mm} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Effort tranchant face à la résistance**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{V,\text{Fussplatte hinten}} = \frac{v_{Rd}}{V_{Ed}} = \frac{276\,\mathrm{kN}/\mathrm{m}}{78.2\,\mathrm{kN}/\mathrm{m}} = 3.53 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : paroi (le degré de conformité le plus faible).

### Hauteur de la zone comprimée

#### Hauteur de la zone comprimée – paroi

**Hauteur statique**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Hauteur de la zone comprimée au nu, d’après le diagramme rectangulaire des contraintes en flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Hauteur de la zone comprimée relative**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{251\,\mathrm{mm}} = 0.173
$$

**Limite de la hauteur de la zone comprimée relative** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Hauteur de la zone comprimée face à sa limite**

$$
\left(x/d\right) = 0.173 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Degré de conformité**

$$
\alpha_{x/d,\text{Wand}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.173} = 2.03 \quad \Rightarrow \quad \text{satisfait}
$$

#### Hauteur de la zone comprimée – semelle à l’avant

**Hauteur statique**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Hauteur de la zone comprimée au nu, d’après le diagramme rectangulaire des contraintes en flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = 26.2\,\mathrm{mm}
$$

**Hauteur de la zone comprimée relative**

$$
\left(x/d\right) = \frac{x}{d} = \frac{26.2\,\mathrm{mm}}{343\,\mathrm{mm}} = 0.077
$$

**Limite de la hauteur de la zone comprimée relative** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Hauteur de la zone comprimée face à sa limite**

$$
\left(x/d\right) = 0.077 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Degré de conformité**

$$
\alpha_{x/d,\text{Fussplatte vorn}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.077} = 4.58 \quad \Rightarrow \quad \text{satisfait}
$$

#### Hauteur de la zone comprimée – semelle à l’arrière

**Hauteur statique**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Hauteur de la zone comprimée au nu, d’après le diagramme rectangulaire des contraintes en flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Hauteur de la zone comprimée relative**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{351\,\mathrm{mm}} = 0.124
$$

**Limite de la hauteur de la zone comprimée relative** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Hauteur de la zone comprimée face à sa limite**

$$
\left(x/d\right) = 0.124 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Degré de conformité**

$$
\alpha_{x/d,\text{Fussplatte hinten}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.124} = 2.83 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : paroi (le degré de conformité le plus faible).

### Rupture fragile

#### Rupture fragile – paroi

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} = \frac{1}{1 + 0.5 \cdot 0.3/3} = 0.952 \quad \left(d_u\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.952 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.76\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Moment de fissuration, par mètre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6} = 2.76\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.3\,\mathrm{m}\right)^{2}}{6} = 41.4\,\mathrm{kNm}/\mathrm{m}
$$

**Hauteur statique**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Armature par mètre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Force de traction de l’armature plastifiée**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur du diagramme rectangulaire des contraintes, par mètre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Hauteur de la zone comprimée** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Bras de levier interne**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Résistance à la flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Résistance à la flexion au moins égale au moment de fissuration**

$$
M_{r} = 41.4\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{SV,\text{Wand}} = \frac{M_{Rd}}{M_{r}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{41.4\,\mathrm{kNm}/\mathrm{m}} = 4.14 \quad \Rightarrow \quad \text{satisfait}
$$

#### Rupture fragile – semelle à l’avant

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Moment de fissuration, par mètre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Hauteur statique**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Armature par mètre**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Force de traction de l’armature plastifiée**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur du diagramme rectangulaire des contraintes, par mètre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Hauteur de la zone comprimée** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Bras de levier interne**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Résistance à la flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Résistance à la flexion au moins égale au moment de fissuration**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{SV,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{r}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 2.04 \quad \Rightarrow \quad \text{satisfait}
$$

#### Rupture fragile – semelle à l’arrière

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Moment de fissuration, par mètre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Hauteur statique**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Armature par mètre**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Force de traction de l’armature plastifiée**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Hauteur du diagramme rectangulaire des contraintes, par mètre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Hauteur de la zone comprimée** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Bras de levier interne**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Résistance à la flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Résistance à la flexion au moins égale au moment de fissuration**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{SV,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{r}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 3.38 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : semelle à l’avant (le degré de conformité le plus faible).

### Armature minimale contre la fissuration

#### Armature minimale contre la fissuration – face arrière de la paroi

**Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Force de fissuration de la moitié tendue, par mètre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Armature par mètre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que l’armature reprend sous la contrainte admissible**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Armature face à la force de fissuration**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{MB,\text{Wand hinten}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 2.24 \quad \Rightarrow \quad \text{satisfait}
$$

#### Armature minimale contre la fissuration – face avant de la paroi

**Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Force de fissuration de la moitié tendue, par mètre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Armature par mètre**

$$
a_{s,W,v} = \frac{\pi \cdot \varnothing_{W,v}^{2}}{4 \cdot s_{W,v}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que l’armature reprend sous la contrainte admissible**

$$
n_s = a_{s,W,v} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armature face à la force de fissuration**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{MB,\text{Wand vorn}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{satisfait}
$$

#### Armature minimale contre la fissuration – semelle en haut

**Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Force de fissuration de la moitié tendue, par mètre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Armature par mètre**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que l’armature reprend sous la contrainte admissible**

$$
n_s = a_{s,F,o} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Armature face à la force de fissuration**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{MB,\text{Fussplatte oben}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.75 \quad \Rightarrow \quad \text{satisfait}
$$

#### Armature minimale contre la fissuration – semelle en bas

**Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Force de fissuration de la moitié tendue, par mètre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Armature par mètre**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que l’armature reprend sous la contrainte admissible**

$$
n_s = a_{s,F,u} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armature face à la force de fissuration**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{MB,\text{Fussplatte unten}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{satisfait}
$$

#### Armature minimale contre la fissuration – paroi, sens longitudinal

**Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Force de fissuration de la moitié tendue, par mètre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Armature par mètre**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que l’armature reprend sous la contrainte admissible**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armature face à la force de fissuration**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{MB,\text{Wand längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{satisfait}
$$

#### Armature minimale contre la fissuration – semelle, sens longitudinal

**Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Force de fissuration de la moitié tendue, par mètre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Armature par mètre**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ce que l’armature reprend sous la contrainte admissible**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armature face à la force de fissuration**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{MB,\text{Fussplatte längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : semelle en bas (le degré de conformité le plus faible).

### Rupture du sol de fondation : Mur en L

### Du mur de soutènement « Mur en L »

Cette entrée appartient au mur de soutènement « Mur en L » : chaque calcul la recrée à partir du mur, et on ne peut la modifier que là. Deux combinaisons du mur : son poids une fois avec γ\_G,sup = 1.35 et avec les charges verticales variables, une fois avec γ\_G,inf = 1.00 et sans elles (SIA 267:2013, 12.5.2.4, (82)) ; la plus défavorable est déterminante. La pression des terres porte γ\_G,Q dans les deux. La profondeur t compte depuis le terrain à l’avant. La grandeur des forces figure dans le développement du mur. Pour la surcharge latérale, la rupture du sol de fondation est calculée avec le sol sous la base de la fondation, « Moraine », même là où « Gravier sableux » se trouve au-dessus (par défaut, non vérifié dans la norme).

> **Remarque:** Le mur vérifie lui-même le basculement, selon le type 1 avec γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, tableau 1) ; le tableau le montre aussi.

**Angle de frottement interne, caractéristique, « Moraine »**

$$
\varphi'_k = 36{}^{\circ}
$$

**Facteur partiel de l’angle de frottement interne** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angle de frottement interne, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Cohésion, caractéristique, « Moraine »**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Facteur partiel de la cohésion** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_c = 1.5
$$

**Cohésion, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Charge volumique du sol, sans facteur partiel, « Moraine »** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique du sol sous l’eau souterraine, saturé, « Moraine »** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de l’eau souterraine, « Eau »**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique du sol déjaugé**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Surcharge permanente à côté de la fondation** *(chap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Largeur de la fondation**

$$
b = 3.1\,\mathrm{m}
$$

**Profondeur du niveau de la nappe phréatique le plus haut sous le terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Profondeur de la base de la fondation sous le terrain**

$$
t = 1\,\mathrm{m}
$$

**Inclinaison de la base de la fondation**

$$
\alpha = 0{}^{\circ}
$$

**Inclinaison du terrain**

$$
\beta = 0{}^{\circ}
$$

**Coefficient de résistance pour la rupture du sol de fondation et le glissement** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Rupture du sol de fondation

**Formule de capacité portante étendue** *(chap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Remarque:** Cisaillement généralisé. Sous les semelles isolées et filantes, les dalles souples et les ouvrages sans rigidité suffisante, le livre conseille d’admettre un cisaillement local ou de calculer avec une largeur d’environ b/2 : le sol peut y rompre des deux côtés à la fois (chap. 9.2.7).

> **Hypothèse:** Si la charge est excentrée, le b entier continue de valoir dans le facteur de profondeur et pour la masse glissante : le livre ne dit pas lequel. Avec b, le facteur de profondeur est plus petit et la masse glissante plus grande, de sorte que l’eau souterraine y pénètre plus tôt – les deux du côté de la sécurité (par défaut, non vérifié dans la norme).

#### Facteurs de capacité portante

**Facteur de capacité portante de la surcharge latérale** *(chap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Facteur de capacité portante de la cohésion** *(chap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Facteur de capacité portante du poids de la masse glissante** *(chap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Masse glissante et eau souterraine

**Étendue de la masse glissante** *(chap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 14.24\,\mathrm{m}
\end{aligned}
$$

**Profondeur de la masse glissante** *(chap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 5.12\,\mathrm{m}
\end{aligned}
$$

> **Hypothèse:** Le sol est homogène jusqu’à H\_Gl sous la base de la fondation, comme le suppose le livre (chap. 9.2.10). En présence de couches, SIA 267:2013, 8.4.4.1, admet des valeurs moyennées avec prudence sur les couches que touche la rupture.

**Poids des terres sus-jacentes au niveau de la base de la fondation, Cas 2 : eau souterraine au niveau de la base de la fondation** *(chap. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Charge volumique dans la masse glissante, sous l’eau** *(chap. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Forme, profondeur, terrain et base

Semelle filante : L tend vers l’infini et b/L vers zéro – les facteurs de forme valent 1.

**Facteur de forme de la cohésion** *(chap. 9.2.12, tableau 9.2.13)*

$$
s_c = 1
$$

**Facteur de forme de la surcharge latérale** *(chap. 9.2.12, tableau 9.2.13)*

$$
s_q = 1
$$

**Facteur de forme du poids de la masse glissante** *(chap. 9.2.12, tableau 9.2.13)*

$$
s_{\gamma} = 1
$$

**Mesure angulaire de la profondeur d’encastrement, en degrés** *(chap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{3.1\,\mathrm{m}} = 17.9{}^{\circ}
$$

**Facteur de profondeur de la cohésion** *(chap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 17.9 = 1.13 \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
$$

**Facteur de profondeur de la surcharge latérale** *(chap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 17.9 \\
  &= 1.09 \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
\end{aligned}
$$

**Facteur de profondeur du poids de la masse glissante** *(chap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Facteur d’inclinaison du terrain de la cohésion** *(chap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Facteur d’inclinaison du terrain de la surcharge et de la masse glissante** *(chap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Le même facteur s’applique au poids de la masse glissante : g\_γ = g\_q.

**Facteur d’inclinaison de la base de la cohésion** *(chap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Facteur d’inclinaison de la base de la surcharge latérale** *(chap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

**Facteur d’inclinaison de la base du poids de la masse glissante** *(chap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

> **Hypothèse:** b\_γ avec tan φ comme dans le tableau 9.2.18 – le texte du chapitre indique tan α ; le tableau et la formule de b\_q utilisent tan φ.

#### Rupture du sol de fondation – Poids défavorable, γ\_G,sup

La charge est excentrée : le calcul se fait sur la surface efficace sur laquelle elle est centrée (SIA 267:2013, figure 4; chap. 9.2.11).

**Moment autour de l’axe longitudinal ; il déplace la charge transversalement**

$$
M_b = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{40.7\,\mathrm{kNm}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 0.121\,\mathrm{m}
$$

**Largeur efficace** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.121\,\mathrm{m}\right| = 2.86\,\mathrm{m}
$$

**Inclinaison de la charge** *(chap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 13.2{}^{\circ}
$$

**Facteur d’inclinaison de charge de la surcharge latérale** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.55
\end{aligned}
$$

**Facteur d’inclinaison de charge de la cohésion** *(chap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.55 - \frac{1 - 0.55}{21.1 - 1} = 0.53
$$

**Facteur d’inclinaison de charge du poids de la masse glissante** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.43
\end{aligned}
$$

**Contrainte de rupture sur la base de la fondation** *(chap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.53 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.55 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.86\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.43 \cdot 1 \cdot 1 \\
  &= 518.9\,\mathrm{kPa}
\end{aligned}
$$

**Résistance à la rupture du sol de fondation** *(chap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 518.9\,\mathrm{kPa}\right] \cdot 2.86\,\mathrm{m}}{1.2} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
N_{Ed} = 336.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{1235.9\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 3.67 \quad \Rightarrow \quad \text{satisfait}
$$

#### Rupture du sol de fondation – Poids favorable, γ\_G,inf

La charge est excentrée : le calcul se fait sur la surface efficace sur laquelle elle est centrée (SIA 267:2013, figure 4; chap. 9.2.11).

**Moment autour de l’axe longitudinal ; il déplace la charge transversalement**

$$
M_b = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{73.9\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.327\,\mathrm{m}
$$

**Largeur efficace** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.327\,\mathrm{m}\right| = 2.45\,\mathrm{m}
$$

**Inclinaison de la charge** *(chap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 19.2{}^{\circ}
$$

**Facteur d’inclinaison de charge de la surcharge latérale** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.41
\end{aligned}
$$

**Facteur d’inclinaison de charge de la cohésion** *(chap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.41 - \frac{1 - 0.41}{21.1 - 1} = 0.38
$$

**Facteur d’inclinaison de charge du poids de la masse glissante** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.27
\end{aligned}
$$

**Contrainte de rupture sur la base de la fondation** *(chap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.38 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.41 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.45\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.27 \cdot 1 \cdot 1 \\
  &= 346.7\,\mathrm{kPa}
\end{aligned}
$$

**Résistance à la rupture du sol de fondation** *(chap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 346.7\,\mathrm{kPa}\right] \cdot 2.45\,\mathrm{m}}{1.2} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{706.6\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 3.12 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Poids favorable, γ\_G,inf (le degré de conformité le plus faible).

**Frottement à la base rapporté à l’angle de frottement interne, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Glissement

**Frottement à la base, valeur caractéristique** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Frottement à la base, valeur de dimensionnement** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

La cohésion ne compte pas dans le joint de la base : SIA 267:2013, 8.4.1.2, ne l’admet que là où il est certain qu’elle subsiste durablement.

#### Glissement – Poids défavorable, γ\_G,sup

**Résistance au glissement** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{336.8\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{163.8\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 2.08 \quad \Rightarrow \quad \text{satisfait}
$$

#### Glissement – Poids favorable, γ\_G,inf

**Résistance au glissement** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{226.1\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{110\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 1.39 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Poids favorable, γ\_G,inf (le degré de conformité le plus faible).

### Tassement : Mur en L

### Du mur de soutènement « Mur en L »

Cette entrée appartient au mur de soutènement « Mur en L » : chaque calcul la recrée à partir du mur, et on ne peut la modifier que là. Du mur en service : la pression moyenne dans la base de la fondation, σ = 79.7 kN/m². Jusqu’à la contrainte effective que le sol y portait avant l’excavation, comptée depuis le terrain à l’avant, σ'\_v = 21.6 kN/m², elle le comprime de nouveau, q\_W = 21.6 kN/m² ; le reste le comprime pour la première fois, q\_E = 58.1 kN/m². Le remblai appuie aussi sur le terrain de fondation ; l’app ne calcule pas son tassement.

> **Remarque:** La semelle n’est pas rigide, K \< 0.1 (Kap. 11.3) : le tassement se calcule comme souple, sous le milieu.

> **Hypothèse:** L’excentricité de la charge incline la fondation ; le tassement est calculé avec la pression moyenne (par défaut, non vérifié dans la norme).

**Largeur de la fondation**

$$
B = 3.1\,\mathrm{m}
$$

**Pression due au rechargement** *(chap. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression due au premier chargement** *(chap. 8.5)*

$$
q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Tassement admissible, à fixer pour chaque ouvrage** *(SIA 267:2013, 8.5.4.1; chap. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Épaisseur maximale d’une sous-couche** *(chap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Épaisseur de Couche 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**Valeur M\_E de Couche 1, premier chargement, « Moraine »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valeur M\_E de Couche 1, rechargement, « Moraine »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Tassement

**Tassement d’une sous-couche** *(chap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Facteur d’influence sous le centre

Semelle filante souple : calcul sous le centre, là où la cuvette de tassement est la plus profonde.

**Distance du centre au bord** *(chap. 8.10)*

$$
y_M = \frac{B}{2} = \frac{3.1\,\mathrm{m}}{2} = 1.55\,\mathrm{m}
$$

**Facteur d’influence de la semelle filante : la formule de l’angle lorsque la longueur a tend vers l’infini – de chaque côté du point deux rectangles, en long dans les deux directions** *(chap. 3.5; annexe, tableau A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Sous-couches

Chaque couche en sous-couches d’égale épaisseur d’au plus Δz\_max = 0.5 m ; J aux limites supérieure et inférieure, moyenné (chap. 8.3, tableau 8.4). z à partir de la base de la fondation.

**Tassement par sous-couche**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00$ | $0.49$ | $1.000$ | $0.988$ | $0.994$ | $0.04$ | $0.28$ |
| Moraine | $0.49$ | $0.98$ | $0.988$ | $0.928$ | $0.958$ | $0.04$ | $0.27$ |
| Moraine | $0.98$ | $1.47$ | $0.928$ | $0.834$ | $0.881$ | $0.04$ | $0.25$ |
| Moraine | $1.47$ | $1.96$ | $0.834$ | $0.735$ | $0.785$ | $0.03$ | $0.22$ |
| Moraine | $1.96$ | $2.45$ | $0.735$ | $0.646$ | $0.690$ | $0.03$ | $0.20$ |
| Moraine | $2.45$ | $2.95$ | $0.646$ | $0.571$ | $0.608$ | $0.03$ | $0.17$ |
| Moraine | $2.95$ | $3.44$ | $0.571$ | $0.508$ | $0.540$ | $0.02$ | $0.15$ |
| Moraine | $3.44$ | $3.93$ | $0.508$ | $0.457$ | $0.483$ | $0.02$ | $0.14$ |
| Moraine | $3.93$ | $4.42$ | $0.457$ | $0.414$ | $0.435$ | $0.02$ | $0.12$ |
| Moraine | $4.42$ | $4.91$ | $0.414$ | $0.377$ | $0.396$ | $0.02$ | $0.11$ |
| Moraine | $4.91$ | $5.40$ | $0.377$ | $0.347$ | $0.362$ | $0.02$ | $0.10$ |

**Tassement par couche**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.30$ | $2.03$ | $2.34$ |

Au pied de la couche la plus basse, z = 5.40 m sous la base de la fondation, il parvient encore J = 0.347 de la pression ; en dessous, le terrain de fondation est considéré comme incompressible (chap. 8.4).

#### Tassement face au tassement admissible

**Tassement dû au rechargement** *(chap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.3\,\mathrm{mm}
$$

**Tassement dû au premier chargement** *(chap. 8.5)*

$$
s_E = \sum \Delta s_E = 2\,\mathrm{mm}
$$

**Tassement** *(chap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.3\,\mathrm{mm} + 2\,\mathrm{mm} = 2.3\,\mathrm{mm}
$$

**Tassement face au tassement admissible**

$$
s = 2.3\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{2.3\,\mathrm{mm}} = 8.56 \quad \Rightarrow \quad \text{satisfait}
$$

### Mur de soutènement : Mur-poids

**Hauteur du mur de la base de la fondation jusqu’en haut**

$$
H = 3\,\mathrm{m}
$$

**Largeur du mur en haut**

$$
d_o = 0.5\,\mathrm{m}
$$

**Saillie de la face avant vers le bas**

$$
a_V = 1.1\,\mathrm{m}
$$

**Saillie de la face arrière vers le bas**

$$
a_H = 0.4\,\mathrm{m}
$$

**Inclinaison du terrain derrière le mur** *(chap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Surcharge permanente sur le terrain** *(chap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Surcharge variable sur le terrain** *(chap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Profondeur de la base de la fondation sous le terrain à l’avant**

$$
t = 1\,\mathrm{m}
$$

**Effort normal permanent en tête du mur**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Force horizontale permanente en tête du mur**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Moment permanent en tête du mur**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Effort normal variable en tête du mur**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Force horizontale variable en tête du mur**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Moment variable en tête du mur**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Part de la pression des terres au repos dans la pression des terres active majorée**

$$
\mu = 0.5
$$

**Coefficient de charge du poids, défavorable** *(SIA 260:2013, tableau 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Coefficient de charge du poids, favorable, pour la rupture du sol de fondation et le glissement** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Coefficient de charge du poids, favorable, pour le basculement** *(SIA 260:2013, 4.4.3.2, tableau 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Coefficient de charge des charges variables autres que la pression des terres** *(SIA 260:2013, tableau 1)*

$$
\gamma_Q = 1.5
$$

**Coefficient de charge de la pression des terres due au sol et à la surcharge** *(SIA 260:2013, tableau 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Part des charges variables en service**

$$
\psi = 1
$$

**Épaisseur de Couche 1**

$$
d_{1} = 2.4\,\mathrm{m}
$$

**Charge volumique de Couche 1 au-dessus de l’eau souterraine, « Gravier sableux »**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 1 sous l’eau souterraine, « Gravier sableux »**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 1, caractéristique, « Gravier sableux »**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Cohésion de Couche 1, caractéristique, « Gravier sableux »**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Épaisseur de Couche 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Charge volumique de Couche 2 au-dessus de l’eau souterraine, « Moraine »**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de Couche 2 sous l’eau souterraine, « Moraine »**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle de frottement interne de Couche 2, caractéristique, « Moraine »**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Cohésion de Couche 2, caractéristique, « Moraine »**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Accélération de la pesanteur pour le poids propre (selon l’utilisateur)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Forme

> **Hypothèse:** Le mur en coupe, par mètre de longueur. x compte depuis l’arête avant de la base de la fondation vers l’arrière, la profondeur depuis le haut du mur vers le bas ; les couches sont horizontales, devant comme derrière.

**Largeur de la base de la fondation**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

#### Poids

**Poids par volume du béton non armé**

$$
\gamma_c = \rho_c \cdot g = 2400\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 24\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Poids du mur**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H = 24\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.5\,\mathrm{m} + 2\,\mathrm{m}}{2} \cdot 3\,\mathrm{m} = 90\,\mathrm{kN}/\mathrm{m}
$$

Le sol sur une face avant inclinée compte comme poids, au-dessus de l’eau souterraine avec γ, au-dessous avec γ\_g. Un poids à la distance x de l’arête avant tourne avec G · (B/2 − x) autour du milieu de la base de la fondation.

**Les poids et leur position**

| Corps | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Mur | $G_M$ | $90.0$ | $1.140$ |
| Sol sur la face avant | $G_V$ | $3.9$ | $0.121$ |

### Pression des terres pour la stabilité

> **Hypothèse:** La pression des terres agit directement sur la face arrière du mur, inclinée là où la face l’est, avec le frottement d’un mur rugueux (SIA 267:2013, 12.4.2.2).

> **Hypothèse:** La paroi en coupe, par mètre de longueur. La profondeur z se mesure verticalement vers le bas depuis la tête de la paroi ; les couches se superposent horizontalement depuis la tête, le terrain commence à la tête et est incliné de β. La surcharge est illimitée et uniforme sur le terrain, par mètre carré en vue en plan ; sous le niveau de la nappe phréatique, l’eau est hydrostatique.

> **Hypothèse:** α est positif là où la tête de la paroi surplombe le sol, β là où le terrain monte en s’éloignant de la paroi, δ là où le sol descend le long de la paroi (chap. 9.3.13, figure 9.3.12 et 9.3.13). e\_h pousse contre la paroi, e\_v est positif là où le sol entraîne la paroi vers le bas.

> **Hypothèse:** La pression des terres est une action du terrain de fondation : calculée avec les valeurs caractéristiques du sol (SIA 261:2020, 4.3.2.1, éq. (2)), dimensionnée avec le coefficient de charge de la SIA 260 (SIA 267:2013, 5.3.3.1). Les facteurs partiels γ\_φ et γ\_c (SIA 267:2013, tableau 1) n’interviennent donc pas.

#### Paroi et sol

**Paroi**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | aucune eau souterraine | – |

On calcule la pression des terres active. La paroi est rugueuse : δ = 2/3 · φ'\_k pour la pression des terres active, δ = β pour la pression des terres au repos, δ = −φ'\_k / 2 pour la butée (SIA 267:2013, 12.4.2.2, éq. (74) à (76)).

**Couches**

| Couche | Comportement | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | drainé | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drainé | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Pression des terres active selon Coulomb** *(chap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Horizontal et vertical** *(chap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Pression des terres active**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Moraine | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

#### Répartition sur la profondeur

**Contraintes dans le sol** *(chap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Pression des terres active** *(SIA 261:2020, 4.3.2.3, éq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Là où la pression des terres active avec cohésion serait inférieure à 5 kN/m², 5 kN/m² s’applique (SIA 261:2020, 4.3.2.2). Jusqu’où est fixé par défaut, non vérifié dans la norme : jusqu’à ce que la valeur calculée atteigne 5 kN/m² – ainsi la répartition ne saute pas.

La contribution de la surcharge variable est la pression des terres avec elle moins celle sans elle ; là où elle déplace la zone de traction, elle peut être localement négative.

**Répartition, caractéristique**

| $z\ [\mathrm{m}]$ | Couche | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravier sableux | $0.00$ | $0.00$ | $2.92$ | $1.61$ | $0.00$ |
| $2.40$ | Gravier sableux | $50.40$ | $0.00$ | $17.64$ | $9.75$ | $0.00$ |
| $2.40$ | Moraine | $50.40$ | $0.00$ | $10.08$ | $6.20$ | $0.00$ |
| $3.00$ | Moraine | $63.60$ | $0.00$ | $13.37$ | $8.22$ | $0.00$ |

#### Résultantes

**Force et point d’application par mètre de paroi**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valeurs caractéristiques**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $23.2$ | $13.2$ | $1.87$ | $1.89$ |
| Surcharge variable | $8.5$ | $4.8$ | $1.46$ | $1.49$ |
| Eau | $0.0$ | $0.0$ | – | – |
| Total | $31.7$ | $18.0$ | $1.76$ | $1.78$ |

### Pression des terres pour le béton et le service

En service, le mur se déplace moins, et on compacte derrière lui : en règle générale, au moins la pression des terres active majorée y est valable (SIA 267:2013, 12.4.3.2, 12.4.3.3). Le béton se calcule aussi avec elle.

#### Paroi et sol

**Paroi**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | aucune eau souterraine | – |

On calcule la pression des terres active majorée, avec μ = 0.5 entre la pression des terres active et la pression des terres au repos. La paroi est rugueuse : δ = 2/3 · φ'\_k pour la pression des terres active, δ = β pour la pression des terres au repos, δ = −φ'\_k / 2 pour la butée (SIA 267:2013, 12.4.2.2, éq. (74) à (76)).

**Couches**

| Couche | Comportement | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | drainé | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drainé | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Pression des terres active selon Coulomb** *(chap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Coefficient de pression des terres au repos pour un sol normalement consolidé** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal et vertical** *(chap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Pression des terres active**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Moraine | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

**Pression des terres au repos**

| Couche | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $32.0$ | $0.0$ | $0.470$ | $0.466$ | $0.062$ |
| Moraine | $36.0$ | $0.0$ | $0.412$ | $0.409$ | $0.054$ |

#### Répartition sur la profondeur

**Contraintes dans le sol** *(chap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Pression des terres active** *(SIA 261:2020, 4.3.2.3, éq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Pression des terres au repos** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Active majorée, par composante** *(par défaut, non vérifié dans la norme)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Hypothèse:** La part μ est fixée par défaut, non vérifiée dans la norme ; par défaut, μ = 0.5, la moyenne de la pression des terres active et de la pression des terres au repos.

La pression des terres au repos se calcule sans cohésion.

Sur la paroi inclinée, K\_0 vaut comme sur une paroi verticale, à δ de la normale à la paroi – par défaut, non vérifié dans la norme.

Là où la pression des terres active avec cohésion serait inférieure à 5 kN/m², 5 kN/m² s’applique (SIA 261:2020, 4.3.2.2). Jusqu’où est fixé par défaut, non vérifié dans la norme : jusqu’à ce que la valeur calculée atteigne 5 kN/m² – ainsi la répartition ne saute pas.

La contribution de la surcharge variable est la pression des terres avec elle moins celle sans elle ; là où elle déplace la zone de traction, elle peut être localement négative.

**Répartition, caractéristique**

| $z\ [\mathrm{m}]$ | Couche | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravier sableux | $0.00$ | $0.00$ | $3.79$ | $1.12$ | $0.00$ |
| $2.40$ | Gravier sableux | $50.40$ | $0.00$ | $22.89$ | $6.75$ | $0.00$ |
| $2.40$ | Moraine | $50.40$ | $0.00$ | $17.38$ | $4.74$ | $0.00$ |
| $3.00$ | Moraine | $63.60$ | $0.00$ | $21.72$ | $6.12$ | $0.00$ |

#### Résultantes

**Force et point d’application par mètre de paroi**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valeurs caractéristiques**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Sol avec surcharge permanente | $32.7$ | $9.4$ | $1.93$ | $1.91$ |
| Surcharge variable | $11.1$ | $3.3$ | $1.47$ | $1.48$ |
| Eau | $0.0$ | $0.0$ | – | – |
| Total | $43.7$ | $12.7$ | $1.81$ | $1.80$ |

> **Hypothèse:** Sans eau souterraine : un drainage maintient l’eau derrière le mur sous la base de la fondation. La rupture du sol de fondation se calcule avec un niveau d’eau à sa hauteur.

### Forces à la base

N appuie vers le bas, T pousse vers l’avant, M tourne autour du milieu de la base de la fondation et est positif là où il augmente la pression à l’arête avant. Toutes les forces par mètre de mur.

**Somme à la base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Poids défavorable, γ\_G,sup

Pour la rupture du sol de fondation et le glissement : le poids défavorable, avec les charges verticales variables.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $1.35$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $1.35$ |
| Pression des terres due au sol et à la surcharge permanente | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Pression des terres due à la surcharge variable | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Effort normal à la base de la fondation**

$$
N_S = 151\,\mathrm{kN}/\mathrm{m}
$$

**Cisaillement à la base**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 106.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 44.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Poids favorable, γ\_G,inf

Pour la rupture du sol de fondation et le glissement : le poids favorable, sans les charges verticales variables.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Pression des terres due au sol et à la surcharge permanente | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Pression des terres due à la surcharge variable | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Effort normal à la base de la fondation**

$$
N_S = 118.2\,\mathrm{kN}/\mathrm{m}
$$

**Cisaillement à la base**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 94.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 23.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Basculement, type 1

Pour le basculement, état limite de type 1 : le poids favorable ; une charge verticale variable ne compte que là où elle augmente l’excentricité.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $0.90$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $0.90$ |
| Pression des terres due au sol et à la surcharge permanente | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Pression des terres due à la surcharge variable | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Effort normal à la base de la fondation**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 91.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 17.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, pour le noyau central

En service, pour le noyau central : tout avec un coefficient de 1, les charges variables multipliées par ψ ; une charge verticale variable ne compte que là où elle augmente l’excentricité.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Pression des terres due au sol et à la surcharge permanente | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Pression des terres due à la surcharge variable | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Effort normal à la base de la fondation**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, pour le tassement

En service, pour le tassement : tout avec un coefficient de 1, les charges variables multipliées par ψ.

**Actions, caractéristiques, et leurs coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Pression des terres due au sol et à la surcharge permanente | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Pression des terres due à la surcharge variable | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Effort normal à la base de la fondation**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Forces dans le mur

> **Hypothèse:** Le béton non armé convient à des éléments massifs surtout comprimés, sans séisme important et sans déformation imposée (SIA 262:2025, 5.5.1.1). La résistance à la traction n’est pas prise en compte.

> **Hypothèse:** Le mur est vérifié dans 10 joints horizontaux équidistants. Au-dessus de chacun agit ce qui agit à la base sur tout le mur, avec la pression des terres pour le béton et le service ; l’eau pousse aussi dans le joint. On calcule avec γ\_G,sup = 1.35 et γ\_G,inf = 1.00, chaque fois avec et sans l’effort normal variable en tête avec γ\_Q = 1.50 – selon consigne, non vérifié dans la source.

**Les joints, z depuis le haut : épaisseur, forces dans le cas de la plus grande excentricité et excentricité en service**

| $z\ [\mathrm{m}]$ | $d\ [\mathrm{m}]$ | $N_{Ed}\ [\mathrm{kN/m}]$ | $V_{Ed}\ [\mathrm{kN/m}]$ | $e_{Ed}\ [\mathrm{m}]$ | $e_{ser}\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $0.30$ | $0.65$ | $4.7$ | $2.0$ | $0.006$ | $0.000$ |
| $0.60$ | $0.80$ | $10.8$ | $5.0$ | $0.043$ | $0.026$ |
| $0.90$ | $0.95$ | $18.3$ | $9.0$ | $0.083$ | $0.053$ |
| $1.20$ | $1.10$ | $27.1$ | $13.9$ | $0.125$ | $0.082$ |
| $1.50$ | $1.25$ | $37.3$ | $19.8$ | $0.168$ | $0.112$ |
| $1.80$ | $1.40$ | $48.9$ | $26.6$ | $0.212$ | $0.143$ |
| $2.10$ | $1.55$ | $61.9$ | $34.4$ | $0.257$ | $0.176$ |
| $2.40$ | $1.70$ | $76.7$ | $43.2$ | $0.306$ | $0.213$ |
| $2.70$ | $1.85$ | $92.9$ | $50.7$ | $0.365$ | $0.258$ |
| $3.00$ | $2.00$ | $111.1$ | $59.1$ | $0.418$ | $0.300$ |

#### Non calculé

> **Remarque:** Sans armature, rien ne répartit les fissures dues au retrait et à la température : des joints de dilatation en travers du mur aident (SIA 262:2025, 5.4.1).

> **Remarque:** N’est pas calculée la pression due au compactage derrière le mur (SIA 267:2013, 12.4.3.6).

> **Remarque:** Cette app ne contrôle pas si toute la pente glisse avec le mur : c’est l’app « Talus » qui le calcule.

### Basculement

À la base, d’après le calcul du mur – Basculement, type 1.

**Effort normal à la base de la fondation**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e = \frac{M_S}{N_S} = \frac{24.6\,\mathrm{kNm}/\mathrm{m}}{108.8\,\mathrm{kN}/\mathrm{m}} = 0.226\,\mathrm{m}
$$

**Largeur de la base de la fondation**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Excentricité limite : le double du rayon du noyau central** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**Le joint de la base s’ouvre au plus jusqu’à l’axe**

$$
\left|e\right| = 0.226\,\mathrm{m} \quad \le \quad e_{gr} = 0.667\,\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.226\,\mathrm{m}} = 2.95 \quad \Rightarrow \quad \text{satisfait}
$$

### Résultante dans le noyau central

À la base, d’après le calcul du mur – Service, pour le noyau central.

**Effort normal à la base de la fondation**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu de la base de la fondation, positif vers l’avant**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e = \frac{M_S}{N_S} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

**Largeur de la base de la fondation**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Rayon du noyau central** *(chap. 11.4)*

$$
e_K = \frac{B}{6} = \frac{2\,\mathrm{m}}{6} = 0.333\,\mathrm{m}
$$

**La résultante se trouve dans le noyau central**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_K = 0.333\,\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.333\,\mathrm{m}}{0.3\,\mathrm{m}} = 1.11 \quad \Rightarrow \quad \text{satisfait}
$$

### Compression excentrée dans le mur

Vérifié dans 10 joints horizontaux équidistants, le plus bas à la base ; ici le déterminant.

Déterminant : Poids favorable, γ\_G,inf, sans charge verticale variable.

**Profondeur du joint sous le haut du mur**

$$
z = 3\,\mathrm{m}
$$

**Ce qui agit au-dessus du joint, caractéristique, et les coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Pression des terres due au sol et à la surcharge permanente | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Pression des terres due à la surcharge variable | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Épaisseur du mur au joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Effort normal dans le joint**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu du joint, positif vers l’avant**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité dans le joint**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Résistance à la compression du béton non armé** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

Le béton ne reprend pas de traction : la zone comprimée est centrée sur la résultante et mesure d − 2·\|e\| de large. Avec sa pleine résistance à la compression, on en tire la plus grande excentricité.

**Plus grande excentricité que le béton peut reprendre** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right) = \frac{2\,\mathrm{m}}{2} \cdot \left(1 - \frac{111.1\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 0.997\,\mathrm{m}
$$

**Excentricité au plus aussi grande que le béton peut la reprendre**

$$
\left|e\right| = 0.418\,\mathrm{m} \quad \le \quad e_{Rd} = 0.997\,\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,M-N} = \frac{e_{Rd}}{\left|e\right|} = \frac{0.997\,\mathrm{m}}{0.418\,\mathrm{m}} = 2.38 \quad \Rightarrow \quad \text{satisfait}
$$

### Joint ouvert dans le mur

Vérifié dans 10 joints horizontaux équidistants, le plus bas à la base ; ici le déterminant.

**Profondeur du joint sous le haut du mur**

$$
z = 3\,\mathrm{m}
$$

**Ce qui agit au-dessus du joint, caractéristique, et les coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Pression des terres due au sol et à la surcharge permanente | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Pression des terres due à la surcharge variable | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Épaisseur du mur au joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Effort normal dans le joint**

$$
N_{ser} = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu du joint, positif vers l’avant**

$$
M_{ser} = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité dans le joint**

$$
e = \frac{M_{ser}}{N_{ser}} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

> **Hypothèse:** En service, un joint dans le mur peut s’ouvrir au plus jusqu’au milieu – selon consigne, non vérifié dans la source : pour le béton non armé (SIA 262:2025, 5.5.1), aucune limite n’est donnée.

**Limite d’excentricité en service**

$$
e_{max} = \frac{d}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**Le joint s’ouvre au plus jusqu’au milieu**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_{max} = 0.667\,\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,KL} = \frac{e_{max}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.3\,\mathrm{m}} = 2.22 \quad \Rightarrow \quad \text{satisfait}
$$

### Cisaillement dans le mur

Vérifié dans 10 joints horizontaux équidistants, le plus bas à la base ; ici le déterminant.

Déterminant : Poids favorable, γ\_G,inf, sans charge verticale variable.

**Profondeur du joint sous le haut du mur**

$$
z = 3\,\mathrm{m}
$$

**Ce qui agit au-dessus du joint, caractéristique, et les coefficients**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mur | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Sol sur la face avant | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Pression des terres due au sol et à la surcharge permanente | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Pression des terres due à la surcharge variable | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Épaisseur du mur au joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Cisaillement dans le joint**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}
$$

**Effort normal dans le joint**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment autour du milieu du joint, positif vers l’avant**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité dans le joint**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Largeur comprimée du joint** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right| = 2\,\mathrm{m} - 2 \cdot 0.418\,\mathrm{m} = 1.164\,\mathrm{m}
$$

**Compression dans le joint, ici positive**

$$
\sigma_d = \frac{N_{Ed}}{d_c} = \frac{111.1\,\mathrm{kN}/\mathrm{m}}{1.164\,\mathrm{m}} = 0.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Coefficient d’adhérence, joint de bétonnage lisse** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
k_{c\tau} = 0.27
$$

**Coefficient de frottement, joint de bétonnage lisse** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
k_{c\sigma} = 0.6
$$

**Résistance au cisaillement du joint** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
\begin{aligned}
  \tau_{cd,red} &= \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right) \\
  &= \min\left(0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} + 0.6 \cdot 0.1\,\mathrm{N}/\mathrm{mm}^{2};\; 0.30 \cdot 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}\right) \\
  &= 0.35\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Résistance du joint au cisaillement**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c = 0.35\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.164\,\mathrm{m} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Cisaillement contre la résistance du joint**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,V} = \frac{V_{Rd}}{V_{Ed}} = \frac{410.8\,\mathrm{kN}/\mathrm{m}}{59.1\,\mathrm{kN}/\mathrm{m}} = 6.96 \quad \Rightarrow \quad \text{satisfait}
$$

### Rupture du sol de fondation : Mur-poids

### Du mur de soutènement « Mur-poids »

Cette entrée appartient au mur de soutènement « Mur-poids » : chaque calcul la recrée à partir du mur, et on ne peut la modifier que là. Deux combinaisons du mur : son poids une fois avec γ\_G,sup = 1.35 et avec les charges verticales variables, une fois avec γ\_G,inf = 1.00 et sans elles (SIA 267:2013, 12.5.2.4, (82)) ; la plus défavorable est déterminante. La pression des terres porte γ\_G,Q dans les deux. La profondeur t compte depuis le terrain à l’avant. La grandeur des forces figure dans le développement du mur. Pour la surcharge latérale, la rupture du sol de fondation est calculée avec le sol sous la base de la fondation, « Moraine », même là où « Gravier sableux » se trouve au-dessus (par défaut, non vérifié dans la norme).

> **Remarque:** Le mur vérifie lui-même le basculement, selon le type 1 avec γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, tableau 1) ; le tableau le montre aussi.

**Angle de frottement interne, caractéristique, « Moraine »**

$$
\varphi'_k = 36{}^{\circ}
$$

**Facteur partiel de l’angle de frottement interne** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angle de frottement interne, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Cohésion, caractéristique, « Moraine »**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Facteur partiel de la cohésion** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_c = 1.5
$$

**Cohésion, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Charge volumique du sol, sans facteur partiel, « Moraine »** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique du sol sous l’eau souterraine, saturé, « Moraine »** *(SIA 267:2013, 5.3.2.2, tableau 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique de l’eau souterraine, « Eau »**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Charge volumique du sol déjaugé**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Surcharge permanente à côté de la fondation** *(chap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Largeur de la fondation**

$$
b = 2\,\mathrm{m}
$$

**Profondeur du niveau de la nappe phréatique le plus haut sous le terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Profondeur de la base de la fondation sous le terrain**

$$
t = 1\,\mathrm{m}
$$

**Inclinaison de la base de la fondation**

$$
\alpha = 0{}^{\circ}
$$

**Inclinaison du terrain**

$$
\beta = 0{}^{\circ}
$$

**Coefficient de résistance pour la rupture du sol de fondation et le glissement** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Rupture du sol de fondation

**Formule de capacité portante étendue** *(chap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Remarque:** Cisaillement généralisé. Sous les semelles isolées et filantes, les dalles souples et les ouvrages sans rigidité suffisante, le livre conseille d’admettre un cisaillement local ou de calculer avec une largeur d’environ b/2 : le sol peut y rompre des deux côtés à la fois (chap. 9.2.7).

> **Hypothèse:** Si la charge est excentrée, le b entier continue de valoir dans le facteur de profondeur et pour la masse glissante : le livre ne dit pas lequel. Avec b, le facteur de profondeur est plus petit et la masse glissante plus grande, de sorte que l’eau souterraine y pénètre plus tôt – les deux du côté de la sécurité (par défaut, non vérifié dans la norme).

#### Facteurs de capacité portante

**Facteur de capacité portante de la surcharge latérale** *(chap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Facteur de capacité portante de la cohésion** *(chap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Facteur de capacité portante du poids de la masse glissante** *(chap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Masse glissante et eau souterraine

**Étendue de la masse glissante** *(chap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 9.19\,\mathrm{m}
\end{aligned}
$$

**Profondeur de la masse glissante** *(chap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 3.31\,\mathrm{m}
\end{aligned}
$$

> **Hypothèse:** Le sol est homogène jusqu’à H\_Gl sous la base de la fondation, comme le suppose le livre (chap. 9.2.10). En présence de couches, SIA 267:2013, 8.4.4.1, admet des valeurs moyennées avec prudence sur les couches que touche la rupture.

**Poids des terres sus-jacentes au niveau de la base de la fondation, Cas 2 : eau souterraine au niveau de la base de la fondation** *(chap. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Charge volumique dans la masse glissante, sous l’eau** *(chap. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Forme, profondeur, terrain et base

Semelle filante : L tend vers l’infini et b/L vers zéro – les facteurs de forme valent 1.

**Facteur de forme de la cohésion** *(chap. 9.2.12, tableau 9.2.13)*

$$
s_c = 1
$$

**Facteur de forme de la surcharge latérale** *(chap. 9.2.12, tableau 9.2.13)*

$$
s_q = 1
$$

**Facteur de forme du poids de la masse glissante** *(chap. 9.2.12, tableau 9.2.13)*

$$
s_{\gamma} = 1
$$

**Mesure angulaire de la profondeur d’encastrement, en degrés** *(chap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{2\,\mathrm{m}} = 26.6{}^{\circ}
$$

**Facteur de profondeur de la cohésion** *(chap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 26.6 = 1.19 \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
$$

**Facteur de profondeur de la surcharge latérale** *(chap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 26.6 \\
  &= 1.13 \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
\end{aligned}
$$

**Facteur de profondeur du poids de la masse glissante** *(chap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Facteur d’inclinaison du terrain de la cohésion** *(chap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Facteur d’inclinaison du terrain de la surcharge et de la masse glissante** *(chap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Le même facteur s’applique au poids de la masse glissante : g\_γ = g\_q.

**Facteur d’inclinaison de la base de la cohésion** *(chap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Facteur d’inclinaison de la base de la surcharge latérale** *(chap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

**Facteur d’inclinaison de la base du poids de la masse glissante** *(chap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

> **Hypothèse:** b\_γ avec tan φ comme dans le tableau 9.2.18 – le texte du chapitre indique tan α ; le tableau et la formule de b\_q utilisent tan φ.

#### Rupture du sol de fondation – Poids défavorable, γ\_G,sup

La charge est excentrée : le calcul se fait sur la surface efficace sur laquelle elle est centrée (SIA 267:2013, figure 4; chap. 9.2.11).

**Moment autour de l’axe longitudinal ; il déplace la charge transversalement**

$$
M_b = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{20.5\,\mathrm{kNm}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 0.135\,\mathrm{m}
$$

**Largeur efficace** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.135\,\mathrm{m}\right| = 1.73\,\mathrm{m}
$$

**Inclinaison de la charge** *(chap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 15.8{}^{\circ}
$$

**Facteur d’inclinaison de charge de la surcharge latérale** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.49
\end{aligned}
$$

**Facteur d’inclinaison de charge de la cohésion** *(chap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.49 - \frac{1 - 0.49}{21.1 - 1} = 0.46
$$

**Facteur d’inclinaison de charge du poids de la masse glissante** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.36
\end{aligned}
$$

**Contrainte de rupture sur la base de la fondation** *(chap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.46 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.49 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.73\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.36 \cdot 1 \cdot 1 \\
  &= 405.1\,\mathrm{kPa}
\end{aligned}
$$

**Résistance à la rupture du sol de fondation** *(chap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 405.1\,\mathrm{kPa}\right] \cdot 1.73\,\mathrm{m}}{1.2} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
N_{Ed} = 151\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{583.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 3.87 \quad \Rightarrow \quad \text{satisfait}
$$

#### Rupture du sol de fondation – Poids favorable, γ\_G,inf

La charge est excentrée : le calcul se fait sur la surface efficace sur laquelle elle est centrée (SIA 267:2013, figure 4; chap. 9.2.11).

**Moment autour de l’axe longitudinal ; il déplace la charge transversalement**

$$
M_b = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Excentricité**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{23.7\,\mathrm{kNm}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 0.2\,\mathrm{m}
$$

**Largeur efficace** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.2\,\mathrm{m}\right| = 1.6\,\mathrm{m}
$$

**Inclinaison de la charge** *(chap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 19.9{}^{\circ}
$$

**Facteur d’inclinaison de charge de la surcharge latérale** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.4
\end{aligned}
$$

**Facteur d’inclinaison de charge de la cohésion** *(chap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.4 - \frac{1 - 0.4}{21.1 - 1} = 0.37
$$

**Facteur d’inclinaison de charge du poids de la masse glissante** *(chap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.26
\end{aligned}
$$

**Contrainte de rupture sur la base de la fondation** *(chap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.37 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.4 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.6\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.26 \cdot 1 \cdot 1 \\
  &= 316\,\mathrm{kPa}
\end{aligned}
$$

**Résistance à la rupture du sol de fondation** *(chap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 316\,\mathrm{kPa}\right] \cdot 1.6\,\mathrm{m}}{1.2} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{421.2\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 3.56 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Poids favorable, γ\_G,inf (le degré de conformité le plus faible).

**Frottement à la base rapporté à l’angle de frottement interne, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Glissement

**Frottement à la base, valeur caractéristique** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Frottement à la base, valeur de dimensionnement** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

La cohésion ne compte pas dans le joint de la base : SIA 267:2013, 8.4.1.2, ne l’admet que là où il est certain qu’elle subsiste durablement.

#### Glissement – Poids défavorable, γ\_G,sup

**Résistance au glissement** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{151\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{73.4\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.72 \quad \Rightarrow \quad \text{satisfait}
$$

#### Glissement – Poids favorable, γ\_G,inf

**Résistance au glissement** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{118.2\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Action face à la résistance**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Degré de conformité**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{57.5\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.34 \quad \Rightarrow \quad \text{satisfait}
$$

Déterminant : Poids favorable, γ\_G,inf (le degré de conformité le plus faible).

### Tassement : Mur-poids

### Du mur de soutènement « Mur-poids »

Cette entrée appartient au mur de soutènement « Mur-poids » : chaque calcul la recrée à partir du mur, et on ne peut la modifier que là. Du mur en service : la pression moyenne dans la base de la fondation, σ = 53.3 kN/m². Jusqu’à la contrainte effective que le sol y portait avant l’excavation, comptée depuis le terrain à l’avant, σ'\_v = 21.6 kN/m², elle le comprime de nouveau, q\_W = 21.6 kN/m² ; le reste le comprime pour la première fois, q\_E = 31.7 kN/m². Le remblai appuie aussi sur le terrain de fondation ; l’app ne calcule pas son tassement.

> **Hypothèse:** L’excentricité de la charge incline la fondation ; le tassement est calculé avec la pression moyenne (par défaut, non vérifié dans la norme).

**Largeur de la fondation**

$$
B = 2\,\mathrm{m}
$$

**Pression due au rechargement** *(chap. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pression due au premier chargement** *(chap. 8.5)*

$$
q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Tassement admissible, à fixer pour chaque ouvrage** *(SIA 267:2013, 8.5.4.1; chap. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Épaisseur maximale d’une sous-couche** *(chap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Épaisseur de Couche 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**Valeur M\_E de Couche 1, premier chargement, « Moraine »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valeur M\_E de Couche 1, rechargement, « Moraine »** *(chap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Tassement

**Tassement d’une sous-couche** *(chap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Facteur d’influence sous le point K

Semelle filante rigide : calcul au point caractéristique K, à 0.13 B du bord, comme pour un rectangle dont la longueur tend vers l’infini.

**Distance du point K au bord** *(chap. 8.10, figure 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Facteur d’influence de la semelle filante : la formule de l’angle lorsque la longueur a tend vers l’infini – de chaque côté du point deux rectangles, en long dans les deux directions** *(chap. 3.5; annexe, tableau A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Sous-couches

Chaque couche en sous-couches d’égale épaisseur d’au plus Δz\_max = 0.5 m ; J aux limites supérieure et inférieure, moyenné (chap. 8.3, tableau 8.4). z à partir de la base de la fondation.

**Tassement par sous-couche**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00$ | $0.49$ | $1.000$ | $0.782$ | $0.891$ | $0.04$ | $0.14$ |
| Moraine | $0.49$ | $0.98$ | $0.782$ | $0.634$ | $0.708$ | $0.03$ | $0.11$ |
| Moraine | $0.98$ | $1.47$ | $0.634$ | $0.544$ | $0.589$ | $0.02$ | $0.09$ |
| Moraine | $1.47$ | $1.96$ | $0.544$ | $0.472$ | $0.508$ | $0.02$ | $0.08$ |
| Moraine | $1.96$ | $2.45$ | $0.472$ | $0.413$ | $0.443$ | $0.02$ | $0.07$ |
| Moraine | $2.45$ | $2.95$ | $0.413$ | $0.365$ | $0.389$ | $0.02$ | $0.06$ |
| Moraine | $2.95$ | $3.44$ | $0.365$ | $0.325$ | $0.345$ | $0.01$ | $0.05$ |
| Moraine | $3.44$ | $3.93$ | $0.325$ | $0.293$ | $0.309$ | $0.01$ | $0.05$ |
| Moraine | $3.93$ | $4.42$ | $0.293$ | $0.265$ | $0.279$ | $0.01$ | $0.04$ |
| Moraine | $4.42$ | $4.91$ | $0.265$ | $0.242$ | $0.254$ | $0.01$ | $0.04$ |
| Moraine | $4.91$ | $5.40$ | $0.242$ | $0.223$ | $0.233$ | $0.01$ | $0.04$ |

**Tassement par couche**

| Couche | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.21$ | $0.77$ | $0.98$ |

Au pied de la couche la plus basse, z = 5.40 m sous la base de la fondation, il parvient encore J = 0.223 de la pression ; en dessous, le terrain de fondation est considéré comme incompressible (chap. 8.4).

#### Tassement face au tassement admissible

**Tassement dû au rechargement** *(chap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.2\,\mathrm{mm}
$$

**Tassement dû au premier chargement** *(chap. 8.5)*

$$
s_E = \sum \Delta s_E = 0.8\,\mathrm{mm}
$$

**Tassement** *(chap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.2\,\mathrm{mm} + 0.8\,\mathrm{mm} = 1\,\mathrm{mm}
$$

**Tassement face au tassement admissible**

$$
s = 1\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Degré de conformité**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{1\,\mathrm{mm}} = 20.41 \quad \Rightarrow \quad \text{satisfait}
$$

### Séisme : Wohnhaus

**Coefficient de comportement en x** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_x = 1.5
$$

**Coefficient de comportement en y** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_y = 1.5
$$

**Hauteur de l’étage**

$$
h_{1} = 3\,\mathrm{m}
$$

**Charge permanente de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,1} = 2500\,\mathrm{kN}
$$

**Charge utile de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,1} = 800\,\mathrm{kN}
$$

**Coefficient de la charge utile, quasi permanent** *(SIA 260:2013, annexe A, tableau 2)*

$$
\psi_{2,1} = 0.3
$$

**Part de la rigidité à la flexion non fissurée** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,1} = 0.5
$$

**Hauteur de l’étage**

$$
h_{2} = 3\,\mathrm{m}
$$

**Charge permanente de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,2} = 2500\,\mathrm{kN}
$$

**Charge utile de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,2} = 800\,\mathrm{kN}
$$

**Coefficient de la charge utile, quasi permanent** *(SIA 260:2013, annexe A, tableau 2)*

$$
\psi_{2,2} = 0.3
$$

**Part de la rigidité à la flexion non fissurée** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,2} = 0.5
$$

**Hauteur de l’étage**

$$
h_{3} = 3\,\mathrm{m}
$$

**Charge permanente de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,3} = 2500\,\mathrm{kN}
$$

**Charge utile de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,3} = 800\,\mathrm{kN}
$$

**Coefficient de la charge utile, quasi permanent** *(SIA 260:2013, annexe A, tableau 2)*

$$
\psi_{2,3} = 0.3
$$

**Part de la rigidité à la flexion non fissurée** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,3} = 0.5
$$

**Hauteur de l’étage**

$$
h_{4} = 3\,\mathrm{m}
$$

**Charge permanente de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,4} = 2000\,\mathrm{kN}
$$

**Charge utile de l’étage** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,4} = 0\,\mathrm{kN}
$$

**Coefficient de la charge utile, quasi permanent** *(SIA 260:2013, annexe A, tableau 2)*

$$
\psi_{2,4} = 0.3
$$

**Part de la rigidité à la flexion non fissurée** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,4} = 0.5
$$

#### Noyau « Kern aus vier Wänden »

4 parties séparées – polygones sans arête commune : chacune compte autour de son propre centre de gravité.

**Moments d’inertie du noyau, par partie autour de son centre de gravité** *(par défaut, non vérifié dans la norme)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Parties du noyau – aire et centre de gravité dans le dessin, les moments d’inertie autour de leur propre centre de gravité**

| Partie | Polygones | $A\ [\mathrm{m}^2]$ | $y_S\ [\mathrm{m}]$ | $z_S\ [\mathrm{m}]$ | $I_y\ [\mathrm{m}^4]$ | $I_z\ [\mathrm{m}^4]$ | $I_{yz}\ [\mathrm{m}^4]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Polygone 1 | $1.250$ | $6.000$ | $0.125$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 2 | Polygone 2 | $1.250$ | $6.000$ | $9.875$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 3 | Polygone 3 | $1.250$ | $0.125$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |
| 4 | Polygone 4 | $1.250$ | $11.875$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |

**Moment d’inertie autour de y du noyau « Kern aus vier Wänden »**

$$
I_y = 5.2214\,\mathrm{m}^{4}
$$

**Moment d’inertie autour de z du noyau « Kern aus vier Wänden »**

$$
I_z = 5.2214\,\mathrm{m}^{4}
$$

**Produit d’inertie du noyau « Kern aus vier Wänden »**

$$
I_{yz} = 0\,\mathrm{m}^{4}
$$

### Méthode des forces de remplacement

#### Site et ouvrage

**Zone sismique Z1b** *(SIA 261:2020, 16.2.1.2)*

$$
a_{gd} = 0.8\,\mathrm{m}/\mathrm{s}^{2}
$$

**Classe de sol de fondation C** *(SIA 261:2020, 16.2.2, tableau 24)*

$$
S = 1.45
$$

**classe d’ouvrage I** *(SIA 261:2020, 16.3, tableau 25)*

$$
\gamma_f = 1
$$

**Classe de sol de fondation C** *(SIA 261:2020, 16.2.2, tableau 24)*

$$
T_B = 0.1\,\mathrm{s}
$$

**Classe de sol de fondation C** *(SIA 261:2020, 16.2.2, tableau 24)*

$$
T_C = 0.4\,\mathrm{s}
$$

**Classe de sol de fondation C** *(SIA 261:2020, 16.2.2, tableau 24)*

$$
T_D = 2\,\mathrm{s}
$$

**Accélération de la pesanteur, comme pour le poids propre** *(par défaut, non vérifié dans la norme)*

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Poids des étages

**Poids et hauteur d’un étage** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Étages, depuis le bas**

| Étage | $h\ [\mathrm{m}]$ | $z\ [\mathrm{m}]$ | $G_k\ [\mathrm{kN}]$ | $Q_k\ [\mathrm{kN}]$ | $\psi_2$ | $W\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $3.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 2: 1. OG | $3.00$ | $6.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 3: 2. OG | $3.00$ | $9.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 4: Dach | $3.00$ | $12.00$ | $2000$ | $0$ | $0.3$ | $2000$ |

**Poids du bâtiment** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i = 10220\,\mathrm{kN}
$$

> **Remarque:** Non calculés : la torsion (16.5.2.7), la composante verticale (16.5.4) et les éléments de construction secondaires (16.7).

#### Direction x

**Rigidité à la flexion du noyau dans un étage** *(SIA 261:2020, 16.5.5.2; par défaut, non vérifié dans la norme)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Rigidité à la flexion du noyau en x, depuis le bas – une force en x le fléchit autour de z, avec I\_z**

| Étage | Noyau | $I_z\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Déplacement de la toiture dû à un étage – selon le principe des travaux virtuels, M des poids, a d’une force unitaire à la toiture** *(SIA 261:2020, 16.5.2.3, (40); par défaut, non vérifié dans la norme)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Déplacement par étage en x, depuis le bas – u : au plancher en dessous, o : au sien**

| Étage | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Déplacement de la toiture, les poids agissant horizontalement en x sur le noyau** *(SIA 261:2020, 16.5.2.3, (40); par défaut, non vérifié dans la norme)*

$$
u_x = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Période fondamentale de vibration en x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_x\ \text{en}\ \mathrm{m}\right)
$$

**Spectre de dimensionnement à T₁ en x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Force de remplacement en x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Répartition sur les étages** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Forces par étage en x – V et M : effort tranchant et moment sous l’étage, au niveau du plancher en dessous**

| Étage | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Moment de renversement au pied en x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Par partie du noyau au pied en x – selon sa part de la rigidité à la flexion ; E\_cm et η\_EI sont les mêmes pour toutes (par défaut, non vérifié dans la norme)**

| Partie | $I_z\ [\mathrm{m}^4]$ | $I_z / \sum I_z$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 2 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 3 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 4 | $0.0065$ | $0.001$ | $2.5$ | $21$ |

##### Soulèvement et renversement en x, avec q = 1.0

**Spectre de dimensionnement à T₁ en x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Force de remplacement pour le soulèvement et le renversement** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,x}(q = 1) = S_{d,x}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Moment de renversement pour le soulèvement et le renversement** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,x}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### Direction y

**Rigidité à la flexion du noyau dans un étage** *(SIA 261:2020, 16.5.5.2; par défaut, non vérifié dans la norme)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Rigidité à la flexion du noyau en y, depuis le bas – une force en y le fléchit autour de y, avec I\_y**

| Étage | Noyau | $I_y\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Déplacement de la toiture dû à un étage – selon le principe des travaux virtuels, M des poids, a d’une force unitaire à la toiture** *(SIA 261:2020, 16.5.2.3, (40); par défaut, non vérifié dans la norme)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Déplacement par étage en y, depuis le bas – u : au plancher en dessous, o : au sien**

| Étage | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Déplacement de la toiture, les poids agissant horizontalement en y sur le noyau** *(SIA 261:2020, 16.5.2.3, (40); par défaut, non vérifié dans la norme)*

$$
u_y = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Période fondamentale de vibration en y** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,y} = 2 \cdot \sqrt{u_y} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_y\ \text{en}\ \mathrm{m}\right)
$$

**Spectre de dimensionnement à T₁ en y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_y} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Force de remplacement en y** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,y} = S_{d,y} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Répartition sur les étages** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Forces par étage en y – V et M : effort tranchant et moment sous l’étage, au niveau du plancher en dessous**

| Étage | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Moment de renversement au pied en y**

$$
M_{0,y} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Par partie du noyau au pied en y – selon sa part de la rigidité à la flexion ; E\_cm et η\_EI sont les mêmes pour toutes (par défaut, non vérifié dans la norme)**

| Partie | $I_y\ [\mathrm{m}^4]$ | $I_y / \sum I_y$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 2 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 3 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 4 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |

##### Soulèvement et renversement en y, avec q = 1.0

**Spectre de dimensionnement à T₁ en y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Force de remplacement pour le soulèvement et le renversement** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,y}(q = 1) = S_{d,y}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Moment de renversement pour le soulèvement et le renversement** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,y}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### La méthode s’applique-t-elle ?

**Limite de la période fondamentale de vibration** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C = 4 \cdot 0.4\,\mathrm{s} = 1.6\,\mathrm{s}
$$

**Période fondamentale de vibration en x**

$$
T_{1,x} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Degré de conformité**

$$
\alpha_{eff,x} = \frac{T_{1,max}}{T_{1,x}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{satisfait}
$$

**Période fondamentale de vibration en y**

$$
T_{1,y} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Degré de conformité**

$$
\alpha_{eff,y} = \frac{T_{1,max}}{T_{1,y}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{satisfait}
$$

Le plan et l’élévation sont réguliers, comme indiqué, et le poids n’augmente pas vers le haut (16.5.1.3, 16.5.1.4).

## Formules utilisées

### Section

**Section d’armature sur la largeur b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Quantité d’armature par mètre cube de béton**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h}
$$

**Hauteur des distanceurs**

$$
h_{Dist} = \text{Face supérieure de la nappe d’armature inférieure intérieure} - \text{Face inférieure de la nappe d’armature supérieure intérieure}
$$

### Béton

**Coefficient tenant compte de la réduction de la résistance** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right]
$$

**Valeur de dimensionnement de la résistance à la compression du béton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c}
$$

**Valeur moyenne de la résistance à la compression sur cylindre** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valeur moyenne du module d’élasticité** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} \quad \left(f_{cm}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valeur de dimensionnement de la contrainte limite de cisaillement** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} \quad \left(f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valeur de dimensionnement du module d’élasticité** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}}
$$

### Acier d’armature

**Valeur de dimensionnement de la limite d’écoulement** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s}
$$

**Valeur de dimensionnement de la limite d’écoulement en compression** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s}
$$

### Flexion et effort normal

Zone comprimée représentée par un diagramme rectangulaire des contraintes de hauteur 0.85·x avec f\_cd sur toute sa hauteur ; l’acier comprimé n’est pas pris en compte. L’armature est regroupée en une seule nappe par côté, et le moment se rapporte à la mi-hauteur de la section.

**Centre de gravité de la nappe regroupée – nappe 2 Armature de base + nappe 2 Armature complémentaire**

$$
z_{2,x} = \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}}
$$

**Aire d’armature de la nappe regroupée**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z}
$$

**Compression uniforme, sans armature** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd}
$$

**Les deux nappes plastifient en traction** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
N_{Rd}^{+} = A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd}
$$

**Forces fois bras de levier autour de la mi-hauteur**

$$
M_{Rd}(N_{Rd}^{+}) = A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right)
$$

**Hauteur statique de la nappe inférieure, depuis le bord supérieur comprimé**

$$
d_{2,x} = z_{2,x}
$$

**Hauteur de la zone comprimée à partir de l’équilibre des forces** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}}
$$

**Moment résistant en flexion pure**

$$
M_{Rd}(N_{Ed}=0)^{+} = A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right)
$$

**Axe neutre à mi-hauteur**

$$
x^{+} = \frac{h}{2}
$$

**Déformation spécifique de l’armature tendue** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, tableau 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}}
$$

**Contrainte dans l’acier, au plus la limite d’écoulement** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\sigma_{sd} = \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right]
$$

**Équilibre des forces**

$$
N_{Rd}^{+} = -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd}
$$

**Équilibre des moments autour de la mi-hauteur**

$$
M_{Rd}^{+} = \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right]
$$

**Hauteur statique de la nappe supérieure, depuis le bord inférieur comprimé**

$$
d_{3,x} = h - z_{3,x}
$$

**Résistance pour N\_Ed – un sommet s’y trouve exactement**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+}
$$

**Degré de conformité**

$$
\alpha_{eff,x} = \frac{M_{Rd}}{M_{Ed}}
$$

**Résistance à N\_Ed fixé**

$$
M_{Rd} = M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right)
$$

### Déformation

Une flèche déterminée avec la rigidité E\_cm vaut pour la dalle non fissurée. Celle qui est fissurée est plus souple, et sous une charge de longue durée le béton subit du fluage ; le facteur ω\_w estime de combien les deux augmentent la flèche. Il ne dépend que de la dalle et du côté tendu : ω\_w pour la traction en bas, ω\_w′ pour la traction en haut.

À l’état non fissuré, seul le fluage augmente la flèche : ω\_I = 1 + φ. Pour la dalle largement fissurée, ω\_II s’applique. L’étendue de la fissuration n’est pas connue exactement ; la flèche réelle se situe entre les deux, et l’on retient le plus grand facteur.

Calculé en x, pour chaque côté avec d’armature en x – une fois par dalle, pas par cas. ρ est le taux du côté tendu, ρ′ celui du côté opposé ; tous deux se rapportent à la hauteur statique d du côté tendu. L’armature en x d’un côté compte comme un tout, en son centre de gravité. Le coefficient de fluage est à choisir selon 3.1.2.6 ; la valeur par défaut est 2.

La flèche w est déterminée avec la rigidité E\_cm : élastiquement, sur la section non fissurée. Le facteur ω\_w du côté tendu y ajoute la fissuration et le fluage sous une charge de longue durée ; la vérification compare la flèche ainsi augmentée à L/350.

**Facteur d’amplification, état fissuré – général** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Facteur d’amplification, état non fissuré** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi
$$

**Taux d’armature en bas** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}}
$$

**Taux d’armature du côté opposé, traction en bas** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}}
$$

**Facteur d’amplification, état fissuré, traction en bas** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3}
$$

**Facteur d’amplification, traction en bas** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right)
$$

**Flèche effective, traction en bas** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w
$$

**Valeur limite de la flèche** *(SIA 260:2013, annexe A, tableau 3)*

$$
w_{max} = \frac{L}{350}
$$

### Règles constructives

L’armature de la dalle respecte trois règles de la norme, quelle que soit sa sollicitation : les barres de l’armature principale ne sont pas trop espacées, deux barres d’une même nappe ne sont pas trop proches, et là où il y a des étriers, ils ne sont pas trop peu nombreux. L’espacement s’applique dans la zone la plus sollicitée ; cette zone est la section de la dalle – là où ce n’est pas le cas, on désactive les règles.

**Espacement maximal de l’armature principale** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right)
$$

**Entraxe maximal – nappe 2**

$$
s_{2,x} = \frac{s_{2,x,g}}{2}
$$

**Distance libre – nappe 1**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g}
$$

**Distance libre minimale – nappe 1** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,1,y} = \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right)
$$

**Distance libre – nappe 2**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2}
$$

**Distance libre minimale – nappe 2** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,2,x} = \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right)
$$

### Indicateurs

Ce que la dalle reprend en x, sans référence à une action : les valeurs aux sommets du calcul manuel avec des valeurs de dimensionnement et la résistance à l’effort tranchant sans effort normal. Là où un côté est déterminant, la plus petite valeur des deux côtés s’applique.

Sans étriers, la résistance dépend du moment : elle est maximale pour M\_Ed = 0, où la déformation spécifique est nulle. Tant que l’armature reste élastique, elle est minimale pour M\_Ed = M\_Rd, où l’acier commence à s’écouler et la déformation spécifique atteint f\_yd/E\_s ; si l’armature peut se plastifier, 1.5·f\_yd/E\_s s’applique, et la résistance est plus faible. Pour chaque côté, c’est sa hauteur statique qui compte.

Ce que la section reprend, sans référence à un cas de charge : la quantité d’armature, les résistances pour N = 0 et sous un effort normal pur, la hauteur de la zone comprimée relative et, avec des parois de contreventement, la résistance à l’effort tranchant et à la torsion, chacun isolément. Calculé avec le mode de calcul de la sécurité structurale et avec les valeurs de dimensionnement.

Chaque charge seule, sans effort normal, répartie sur les parois de contreventement comme dans la vérification. La répartition est linéaire : une paroi de résistance V\_Rd, qui reçoit la force V₁ par charge unitaire, porte V\_Rd/V₁. Est déterminante la paroi qui atteint la première sa résistance.

**Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en bas**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}}
$$

**Résistance en traction pour M\_Ed = 0**

$$
N_{Rd}^{+}(M_{Ed} = 0) = N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right)
$$

**Résistance en compression pour M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-}
$$

**Coefficient du granulat** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
k_g = \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \quad \left(D_{max}\ \text{en}\ \mathrm{mm},\ f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Hauteur efficace (insert non déterminant)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+}
$$

**Traction en bas, M\_Ed = 0 : ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+}
$$

**Traction en bas, M\_Ed = M\_Rd : déformation spécifique au début de l’écoulement** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s}
$$

**Coefficient pour la résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} \quad \left(d^{+}\ \text{en}\ \mathrm{mm}\right)
$$

**Traction en bas, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) = k_d^{+} \cdot \tau_{cd} \cdot d_v^{+}
$$

**Résistance à l’effort tranchant sans étriers pour M\_Ed = 0, la plus faible des deux côtés** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd,max} = \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right]
$$

**Quantité d’armature par mètre cube de béton, sans étriers**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A}
$$

### Analyse de section

La section est dessinée : des polygones, chacun avec son matériau. Si un polygone se trouve entièrement dans un autre, il le remplace à cet endroit – un évidement retire l’aire. y pointe vers la droite, z vers le haut ; toutes les cotes en millimètres.

**Aire et centre de gravité d’un polygone (théorème de Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Moments d’inertie d’un polygone, relatifs au centre de gravité**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Espacement d’une ligne de barres : intervalles égaux, arrondis à la longueur**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Aire des étriers par longueur de paroi de contreventement (n brins)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

### Effort tranchant et torsion

Chaque paroi de contreventement porte une force le long de son axe ; sa longueur est le bras de levier du treillis. La répartition est élastique : la section se déplace, et chaque paroi résiste comme un ressort de rigidité b\_w·l. Le moment de ces parts de l’effort tranchant autour du centre de gravité est le décalage ΔT ; le reste de la torsion est repris par les cellules fermées sous forme de flux de cisaillement circulaire selon Bredt, pour plusieurs cellules avec la même torsion unitaire pour toutes. Sans cellule, la torsion est reprise par les mêmes ressorts avec une rotation. Les forces des parois donnent ainsi toujours V\_y, V\_z et, autour du centre de gravité, T. Une paroi dessinée est divisée là où une autre s’y termine ou la croise (Paroi 1.1, Paroi 1.2 …) : chacune porte ainsi partout le même flux et est vérifiée séparément, avec toute sa force, non par mètre – pour une cellule, la force due à l’effort tranchant et celle due à la torsion ensemble. Le résumé indique la paroi déterminante.

**Effort tranchant via les ressorts des parois**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsion dans les cellules (Bredt, multicellulaire)** *(SIA 262:2025, 4.3.5.2, (55), figure 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Force d’une paroi : son flux de cisaillement sur sa longueur** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Résistance d’une paroi (treillis, sa longueur l comme bras de levier)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Décalage : moment des composantes de l’effort tranchant autour du centre de gravité**

$$
\Delta T = \sum_i V_i \cdot r_i
$$

**Ce que reprennent les cellules**

$$
T_{Zellen} = T_{Ed} - \Delta T
$$

### Flexion déviée

La section reste plane (Bernoulli). La déformation spécifique ne dépend que de la distance v dans la direction de traction n, mesurée depuis le centre de gravité ; l’axe neutre est perpendiculaire à n et peut être incliné. Pour chaque plan des déformations spécifiques, N, M\_y et M\_z s’obtiennent par intégration sur l’aire – comme somme sur des bandes transversales à n, dont les limites tombent sur chaque angle du polygone, et barre par barre.

L’état de rupture : chaque plan des déformations spécifiques où un matériau atteint sa limite et aucun ne la dépasse. Le béton est raccourci en son point le plus comprimé jusqu’à -ε\_c2d, entièrement comprimé au point C jusqu’à -ε\_c1d ; l’armature jusqu’à ±ε\_ud. On cherche le plan avec N = N\_Ed dont le moment est dirigé dans la direction de l’action. Ce qui est vérifié n’est pas la recherche, mais son contrôle : les forces de chaque partie et leurs sommes.

**Plan des déformations spécifiques et forces intérieures** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Degré de conformité à effort normal fixe et direction fixe**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : coefficient de la parabole** *(SIA 262:2025, 4.2.1.6, (27); borne inférieure 1 par défaut)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right)
$$

**Loi de comportement C30/37, Valeurs de dimensionnement : Béton, parabole-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{au-delà de la déformation spécifique ultime en compression}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{traction, fissuré}) \end{cases}
$$

**Loi de comportement B500B, Valeurs de dimensionnement : Acier, bilinéaire** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{au-delà de l’allongement à la rupture}) \end{cases}
$$

**Contrôle : effort normal**

$$
N_{Rd} = \sum F_i
$$

**Contrôle : moment autour de y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S)
$$

**Contrôle : moment autour de z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S)
$$

**Résistance dans la direction de l’action**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}}
$$

### Contrainte dans l’acier selon l’ouverture des fissures

Sous action quasi permanente, la contrainte dans l’acier limite l’ouverture des fissures – la même limite que pour la déformation imposée, sauf qu’ici la contrainte provient des charges et non d’une déformation imposée. Le calcul porte sur la section fissurée : le béton ne reprend pas de traction (SIA 262:2025, 4.1.4.1.4), l’armature agit en traction et en compression. Chaque barre tendue est comparée à sa limite ; est déterminante celle qui a le degré de conformité le plus petit.

Trois choix se trouvent dans chaque nombre ci-dessous, et tous trois relèvent de l’interprétation de la norme, non du calcul. Premièrement le fluage : on applique le φ de ce chapitre. Un φ plus grand assouplit le béton, la zone comprimée s’agrandit, le bras de levier diminue et la contrainte de l’acier augmente donc ; avec φ = 0, les contraintes diminuent, et la vérification est plus facilement satisfaite. Avec le diagramme rectangulaire des contraintes, aucune loi ne dépend du module – φ n’y a pas d’effet.

Deuxièmement, les lois de comportement : elles s’appliquent sans facteurs partiels. L’acier est linéaire jusqu’à f\_yk puis s’écoule ; le béton porte au plus f\_ck. Pour l’aptitude au service, la norme exige des valeurs moyennes (SIA 262:2025, 4.4.1.2). Elle ne donne aucune valeur moyenne de la limite d’écoulement, d’où f\_yk. Pour le béton, ce serait f\_cm, qui est plus élevé : avec f\_ck, le béton atteint plus tôt sa limite, et la contrainte dans l’acier tend à être plus grande – c’est du côté de la sécurité. Si le palier de l’acier se situait à f\_yd, toute contrainte dans l’acier resterait en dessous, et une limite au-delà ne pourrait jamais être dépassée.

Troisièmement, la limite : la même que pour la déformation imposée, avec f\_yk et, pour des exigences accrues et élevées, limitée en plus par l’ouverture des fissures. Chaque barre tendue est comparée à sa propre limite, avec son diamètre et le f\_ctm du béton dans lequel elle se trouve ; est déterminante la barre qui a le degré de conformité le plus petit.

Lorsque l’armature se plastifie, sa contrainte reste sur le palier tandis que la déformation spécifique continue de croître. On compare alors la déformation spécifique : ε\_s face à ε\_s,adm = σ\_s,adm / E\_s. Tant que l’acier reste élastique, c’est exactement la comparaison des contraintes ; s’il se plastifie, la vérification n’est pas satisfaite, et d’autant plus nettement qu’il est allongé.

On cherche le plan qui reprend à la fois N, M\_y et M\_z. Pour une direction de traction n fixe, c’est la même tâche que pour la dalle : deux recherches imbriquées trouvent ε\_0 et κ pour lesquels N et le moment autour de l’axe neutre concordent, les deux avec la méthode Illinois, une sécante qui s’approche alternativement des deux côtés ; les deux partent du plan trouvé en dernier et encadrent l’endroit à partir de là par pas croissants. Il reste le moment le long de l’axe neutre ; la direction de traction est tournée jusqu’à ce qu’il concorde aussi – elle est perpendiculaire au moment si la section est symétrique, pas sinon. On vérifie le résultat : le contrôle que le plan produit l’action.

Si le plan trouvé ne produit pas l’action, il n’existe pas de plan pour elle, et la vérification le dit au lieu de cocher le contrôle. Cela arrive là où une loi de comportement présente un saut, comme le diagramme rectangulaire des contraintes : avec beaucoup de compression et peu de moment, le bloc se trouve toujours entièrement contre un bord et donne plus de moment qu’il n’en agit.

**Contrainte admissible dans l’acier (exigence normale)** *(SIA 262:2025, tableau 17)*

$$
\sigma_{s,adm} = f_{yk}
$$

**Module d’élasticité effectif C30/37** *(SIA 262:2025, 3.1.2.6.1, (12))*

$$
E_{c,eff} = \frac{E_{cm}}{1 + \varphi}
$$

**Lois de comportement à l’état de service, C30/37 : Béton, parabole-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{ck} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{ck} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{au-delà de la déformation spécifique ultime en compression}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{traction, fissuré}) \end{cases}
$$

**Lois de comportement à l’état de service, B500B : Acier, bilinéaire** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yk}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yk}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{au-delà de l’allongement à la rupture}) \end{cases}
$$

### Neige et vent

**Altitude de référence** *(SIA 261:2020, annexe D)*

$$
h_0 = H_M + \Delta h_0
$$

**Charge de neige sur terrain horizontal** *(SIA 261:2020, 5.2.6, éq. (10))*

$$
s_k = \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
$$

**Coefficient de forme de la toiture : Toiture, côté gauche** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\mu_{1,1} = 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \quad \left(\alpha_1\ \text{en}\ {}^{\circ}\right)
$$

**Charge de neige : Toiture, côté gauche** *(SIA 261:2020, 5.2.2, éq. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k
$$

**Coefficient de réduction, rare** *(SIA 260:2013, tableau 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
$$

**Coefficient de réduction, fréquent** *(SIA 260:2013, tableau 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
$$

**Coefficient de réduction, quasi permanent** *(SIA 260:2013, tableau 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) \quad \left(h_0\ \text{en}\ \mathrm{m}\right)
$$

**Coefficient de profil de vitesse dans la catégorie de terrain III** *(SIA 261:2020, 6.2.1.2, éq. (12), tableau 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2
$$

**Pression dynamique au point le plus haut** *(SIA 261:2020, 6.2.1.1, éq. (11))*

$$
q_p = c_h \cdot q_{p0}
$$

**Par exemple : Paroi gauche, vent 0°, de gauche** *(SIA 261:2020, 6.2.2.1, éq. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p
$$

**Force du vent perpendiculaire au faîte, vent 0°, de gauche** *(SIA 261:2020, 6.2.3.2, éq. (15))*

$$
Q_{k,1} = c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1}
$$

### Sections des barres

**Aire de la section, « Stütze 300×300 » (Rectangle)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}}
$$

**Moment d’inertie autour de y, « Stütze 300×300 » (Rectangle)**

$$
I_{y} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12}
$$

**Rigidité axiale, « Stütze 300×300 » en C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}}
$$

**Rigidité à la flexion, « Stütze 300×300 » en C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y}
$$

**Poids propre, « Stütze 300×300 » en C30/37**

$$
g_{k} = \rho_{sb} \cdot g \cdot A_{\text{Q1}}
$$

**Aire de la section, « HEA 300 » (HEA 300, autour de y, l’axe fort)**

$$
A = 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2}
$$

**Moment d’inertie autour de y, « HEA 300 » (HEA 300, autour de y, l’axe fort)**

$$
I_y = \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right)
$$

### Méthode des déplacements

**Matrice de rigidité d’une barre, dans ses axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Des axes du système à ceux de la barre**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Forces nodales équivalentes en travail des charges sur une barre**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Matrice de rigidité globale et système d’équations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Efforts intérieurs à partir des forces aux extrémités de la barre**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Déformée et déplacement longitudinal**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

### Acier de construction

**Valeur de dimensionnement de la limite d’élasticité** *(SIA 263:2013, 4.1.1, (1); 4.1.3)*

$$
f_{yd} = \frac{f_y}{\gamma_{M1}}
$$

### Assemblages

**Hauteur de la tôle**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

**Bras de levier entre la soudure et les boulons** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T
$$

**Épaisseur du bois latéral**

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m}
$$

**Bras de levier entre l’articulation et les tiges** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2}
$$

**Module de déplacement par tige et par joint, parallèlement au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser,1} = 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**De tout l’assemblage, avec l’humidité du bois – pour un ressort dans le système de poutres** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1}
$$

**Côté de la surface de répartition** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right]
$$

**Coefficient de pression localisée** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right]
$$

**Résistance à la compression du mortier, calculée comme pour le béton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd,m} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c}
$$

**Pression admise sous la plaque d’assise : béton ou mortier** *(SIA 262:2025, 4.3.4.3.2)*

$$
f_{Rd} = \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right]
$$

**Jusqu’où la plaque d’assise appuie à côté de l’aile et de l’âme, élastiquement** *(par défaut)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}}
$$

**Bande sous une aile, longueur** *(par défaut)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right]
$$

**Bande sous une aile, profondeur** *(par défaut)*

$$
d_f = t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right]
$$

**Bande sous l’âme, largeur** *(par défaut)*

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right]
$$

**Bande sous l’âme, longueur entre les bandes des ailes** *(par défaut)*

$$
l_s = h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right]
$$

**Aire efficace** *(par défaut)*

$$
A_{eff} = 2 \cdot b_f \cdot d_f + b_s \cdot l_s
$$

**Soudure tout autour de la colonne**

$$
U_w = 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r
$$

**Soudure dans la direction de V : des deux côtés de l’âme**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right)
$$

**Distance des boulons à l’axe de gravité**

$$
e_r = \left|w - e_s\right|
$$

**Largeur qui porte dans le gousset au droit du boulon le plus en arrière** *(par défaut)*

$$
b_{eff} = 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right)
$$

**Largeur de la plaque d’assise**

$$
b_p = w + 2 \cdot e_2
$$

**De l’âme aux boulons d’un côté**

$$
b_a = \frac{w - t_w}{2}
$$

**Longueur des cornières**

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

**Distance au bord dans l’âme de la poutre, jusqu’à son extrémité**

$$
e_T = w_1 - g
$$

**Distance au bord dans le côté sur l’âme de la poutre**

$$
e_S = b_1 - w_1
$$

**Module de déplacement par tige et par joint, parallèlement au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser,1} = 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**Dans le second bois, la force est oblique ou perpendiculaire au fil** *(SIA 265:2012, 6.2.1.4, tableau 21)*

$$
K_{ser,1,\gamma} = K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right)
$$

**De l’axe de la colonne au centre de la compression** *(par défaut)*

$$
z_c = \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2}
$$

**De l’axe de la colonne aux tiges d’ancrage**

$$
z_t = \frac{h_p}{2} - e_A
$$

**De l’aile aux tiges d’ancrage : jusque-là la plaque d’assise est en saillie**

$$
m = z_t - \frac{h}{2}
$$

**Largeur de la plaque d’assise qui porte la traction jusqu’à l’aile : à 45° pour chaque tige d’ancrage** *(par défaut)*

$$
b_t = \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right]
$$

**Bois de bout de la colonne**

$$
A_H = b \cdot h
$$

**Surface qui appuie sous la plaque d’assise** *(par défaut)*

$$
A_{eff} = \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right]
$$

**Entre les axes des ailes de la poutre**

$$
z = h_T - t_{f,T}
$$

**Ce que l’âme de la poutre porte du moment** *(SIA 263:2013, 6.6.2.3)*

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd}
$$

**Largeur sur laquelle l’âme de la colonne participe** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S}
$$

**L’âme de la colonne, jusqu’à ce qu’elle plastifie** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd}
$$

**Largeur sur laquelle l’aile de la poutre participe** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_{f} = \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right]
$$

**L’aile de la poutre, jusqu’à ce qu’elle plastifie** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd}
$$

**Coefficient pour l’élancement de l’aile** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right]
$$

**Coefficient pour l’élancement de l’âme** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right]
$$

**Coefficient pour la longueur sur laquelle la force agit** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right]
$$

**Coefficient pour la contrainte de compression dans la colonne** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right]
$$

**L’âme de la colonne, jusqu’à ce qu’elle se dérobe** *(SIA 263:2013, 4.6.3.1, (15))*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4
$$

**En traction, l’aile transmet** *(SIA 263:2013, 6.6.2.4)*

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right]
$$

**En compression, l’aile transmet** *(SIA 263:2013, 6.6.2.4)*

$$
H_{D,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right]
$$

**Ce que l’âme de la colonne porte dans le panneau d’âme** *(SIA 263:2013, 6.6.3.3, (89))*

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}}
$$

**Longueur des couvre-joints sur l’aile**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g
$$

**Hauteur des couvre-joints sur l’âme**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1
$$

**Entre les lignes médianes des ailes**

$$
z = h - t_f
$$

**Part du moment qui passe par l’âme** *(par défaut)*

$$
\kappa_M = \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2}
$$

**Part de l’effort normal qui passe par l’âme** *(par défaut)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f}
$$

**Du milieu du joint au centre de gravité des boulons sur l’âme**

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

**Longueur des couvre-joints sur l’aile**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1
$$

**Du milieu du joint au centre de gravité des boulons sur l’âme**

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

**Module de déplacement par clou et par joint, parallèlement au fil** *(SIA 265:2012, 6.4.2.1.5, tableau 25)*

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Module de déplacement par clou et par joint, parallèlement au fil** *(SIA 265:2012, 6.4.2.1.5, tableau 25)*

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Profondeur du béton au milieu duquel se trouve la plaque** *(par défaut)*

$$
d_c = l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right]
$$

**Jusqu’ici à côté de l’âme, l’aile et la plaque appuient ensemble, élastiques** *(par défaut)*

$$
c_w = \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}}
$$

**Largeur sur laquelle la plaque appuie** *(par défaut)*

$$
b_{eff} = \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right]
$$

**Longueur sur laquelle elle appuie : la poutre tourne et appuie davantage à l’avant** *(par défaut)*

$$
l_{eff} = \frac{2}{3} \cdot l_p
$$

**Largeur sur laquelle l’âme participe, jusqu’à l’extrémité de la poutre** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_w = l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right]
$$

**L’âme, jusqu’à ce qu’elle se dérobe** *(SIA 263:2013, 4.6.3.1, (15))*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot k_E
$$

### Cisaillement des boulons

**Part le long de la barre, due à N et M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}}
$$

**Force du boulon le plus sollicité**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}}
$$

**Résistance au cisaillement par boulon et par plan de cisaillement** *(SIA 263:2013, tableau 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

**Force par plan de cisaillement**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m}
$$

### Pression latérale

**Âme de la poutre : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,w,x} = 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

**Âme de la poutre : pression latérale perpendiculairement à la barre** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,w,z} = 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

**Âme de la poutre : les deux directions ensemble**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}}
$$

**Tôle insérée : pression latérale le long de la barre** *(SIA 263:2013, tableau 16, (76))*

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p
$$

### Rupture à travers les trous

**Âme de la poutre : Cisaillement à travers la file de trous**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w
$$

**Âme de la poutre : Cisaillement à travers la file de trous** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}}
$$

**Âme de la poutre : aire de cisaillement, sans déduction des trous**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w
$$

**Âme de la poutre : un bloc s’arrache, sous V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
R_{Rd,w,b} = \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}}
$$

**Plat d’attache : flexion dans la file de trous** *(par défaut)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}}
$$

**Tôle insérée : traction dans la file de trous** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}}
$$

**Cornière : la section entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}}
$$

### Contrainte dans la tôle

**Contrainte normale maximale dans la tôle**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}}
$$

**Contrainte de cisaillement dans la tôle, uniformément répartie**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p}
$$

**Contrainte de comparaison** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}}
$$

**Une tôle perforée ne porte qu’entre les trous** *(par défaut)*

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right)
$$

### Soudure d’angle

**Par soudure au point extrême, due à N et M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}}
$$

**Par soudure, due à V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w}
$$

**Résultante par longueur** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}}
$$

**Résistance de soudure d’angle par longueur, mesurée par la gorge** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}}
$$

**Résistance de soudure d’angle par longueur, mesurée le long du côté** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}}
$$

### Broches dans le bois

**Portance locale parallèlement au fil, prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
f_{h,0,k} = 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**Moment d’écoulement de la tige** *(SIA 265:2012, 6.1.4.4, (87))*

$$
M_{u,k} = 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**À partir de cette épaisseur, le bois latéral porte pleinement** *(SIA 265:2012, tableau 42, (129))*

$$
t_{1,2} = 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**Deux plans de cisaillement** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1}
$$

**Plusieurs l’une derrière l’autre portent chacune moins** *(SIA 265:2012, 6.1.4.2, (86))*

$$
k_{red} = \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right)
$$

**Résistance d’une tige, tous les joints ensemble** *(SIA 265:2012, 6.2.1.1, (88))*

$$
R_d = 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d}
$$

### Bois dans l’assemblage

**Section nette, sans fentes ni trous** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right)
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net}
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right)
$$

**Ou sur ses deux flancs en cisaillement, jusqu’au bois de bout** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l
$$

**La force agit à l’interface : cela fléchit le bois latéralement** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2}
$$

**Résistance à la flexion latérale de la section nette** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6}
$$

**Les deux ensemble, linéairement**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}}
$$

**Section : les clous jusqu’à 5 mm sans préperçage ne l’affaiblissent pas** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h
$$

**Portance locale parallèlement au fil, non prépercé** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
f_{h,k} = 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \quad \left(d\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**Profondeur du bloc qui s’arrache de chaque côté** *(par défaut)*

$$
t_{ef} = \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right)
$$

**Sa largeur, à côté des clous**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right)
$$

**Les deux blocs tiennent à l’arrière en traction** *(par défaut)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

**Sa longueur jusqu’au bois de bout, à côté des clous**

$$
l_n = a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d
$$

**Ou en cisaillement, au fond et sur les deux flancs** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

**Le bloc tient à l’arrière en traction, entre les rangées** *(par défaut)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

**Ou en cisaillement, au fond et sur les deux flancs** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

### Traction perpendiculaire au fil dans le bois

**Part de la hauteur**

$$
a/h = \frac{a}{h_2}
$$

**Dont la part qui fend le bois** *(SIA 265:2012, annexe D.2, (140))*

$$
F_{t,90,Ed} = \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed}
$$

### Compression sous la plaque d’assise

**Ce que porte l’aire efficace** *(par défaut)*

$$
N_{Rd} = A_{eff} \cdot f_{Rd}
$$

### Effort tranchant au pied

**Frottement sous la plaque d’assise, avec la compression de cette combinaison** *(par défaut)*

$$
V_{Rd} = \mu \cdot N_{Ed}
$$

### Soudures d’angle au pied

**Effort normal par longueur, sur la soudure tout autour** *(par défaut)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w}
$$

**Effort tranchant par longueur, sur les soudures dans sa direction** *(par défaut)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V}
$$

**Force par longueur sur une aile, due au moment** *(par défaut)*

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f}
$$

**Ensemble à l’aile la plus chargée** *(par défaut)*

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed}
$$

### Boulons dans le bois

**À partir de cette épaisseur, le bois porte pleinement** *(SIA 265:2012, tableau 42, (128))*

$$
t_{2,2} = 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**Valeur auxiliaire par plan de cisaillement** *(SIA 265:2012, tableau 42, (128))*

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

**Bois central sur bois latéral** *(SIA 265:2012, tableau 41, (120))*

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}}
$$

**Valeur auxiliaire lorsque les deux bois sont assez épais** *(SIA 265:2012, tableau 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}}
$$

**À partir de cette épaisseur, le bois latéral porte pleinement** *(SIA 265:2012, tableau 41, (120))*

$$
t_{1,2} = 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**À partir de cette épaisseur, le bois central porte pleinement** *(SIA 265:2012, tableau 41, (121))*

$$
t_{2,2} = \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**Valeur auxiliaire par joint au bois central** *(SIA 265:2012, tableau 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

**Deux plans de cisaillement, chacun avec la plus petite valeur auxiliaire** *(SIA 265:2012, annexe A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right)
$$

**Son inclinaison sur le fil du second bois**

$$
\alpha_2 = \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right)
$$

**Perpendiculairement au fil** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
f_{h,2,90,k} = \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \quad \left(f_{h,2,0,k}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{en}\ \mathrm{mm}\right)
$$

**Obliquement au fil, linéaire entre les deux** *(SIA 265:2012, 6.1.4.3, tableau 18)*

$$
f_{h,2,\alpha,k} = f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}}
$$

### Compression entre les bois

**Ce que porte la surface de contact, comprimée perpendiculairement au fil** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K
$$

**Ce que porte le bout, comprimé le long du fil** *(SIA 265:2012, 6.9.1.1)*

$$
R_{c,0,d} = 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K
$$

### Effort tranchant au grugeage

**Hauteur qui reste sur l’appui**

$$
h_{ef} = h - \Delta h
$$

**De la réaction d’appui jusqu’au coin du grugeage**

$$
c = \frac{l}{2} + s
$$

**Réduction, car le coin fend le bois perpendiculairement au fil** *(SIA 265:2012, tableau 12, (58))*

$$
k_{red} = \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right]
$$

**Effort tranchant que porte le reste de la poutre** *(SIA 265:2012, 5.2.2.1, (57))*

$$
V_{Rd} = \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5}
$$

### Compression à l’embrèvement

**Inclinaison entre la force et le fil au bout** *(SIA 265:2012, 6.9.2.1, (115))*

$$
\alpha = \frac{\beta}{2}
$$

**Résistance à la compression oblique au fil, bois sur bois** *(SIA 265:2012, 6.9.1.2, (113))*

$$
f_{c,\alpha,d} = \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha}
$$

**Ce que porte le bout de l’entaille** *(SIA 265:2012, 6.9.2.1, (115))*

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta}
$$

**Ce que porte la membrure sous toute la contrefiche** *(SIA 265:2012, 6.9.2.1, (116))*

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d
$$

### Membrure à l’embrèvement

**Longueur sur laquelle le débord cède par cisaillement**

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2}
$$

**Force dans la contrefiche à laquelle le débord cède par cisaillement** *(SIA 265:2012, 6.9.2.1, (114))*

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta}
$$

**Traction que la contrefiche introduit dans la membrure**

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta
$$

**Hauteur qui reste sous l’entaille** *(SIA 265:2012, 6.1.1.8)*

$$
h_{net} = h - t_v
$$

**Moment, car la traction agit dans l’axe de la membrure entière**

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2}
$$

**Résistance à la traction de la section nette** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net}
$$

**Module de résistance de la section restante**

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6}
$$

**Résistance à la flexion de la section nette** *(SIA 265:2012, 4.2.4.1, (21))*

$$
M_{Rd} = \eta_w \cdot f_{m,d} \cdot W_{net}
$$

### Compression sous l’aile

**Traction des tiges d’ancrage d’un côté : ce que la compression de la colonne ne tient pas** *(par défaut)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c}
$$

**Compression sous l’aile, en équilibre avec les tiges d’ancrage** *(par défaut)*

$$
C_{Ed} = T_{Ed} + N_{Ed}
$$

**Ce que porte la bande sous une aile** *(par défaut)*

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd}
$$

### Tiges d’ancrage en traction

**Traction par tige d’ancrage**

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A}
$$

**Résistance à la traction de l’acier d’armature, au moins** *(SIA 262:2025, 3.2.2.3, tableau 5)*

$$
f_{ub} = 1.05 \cdot f_{yk}
$$

**Ce que porte le filetage d’une tige d’ancrage** *(SIA 263:2013, tableau 16, (77); 6.2.1.4; 6.2.2.7)*

$$
F_{t,Rd} = 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

**Distance libre entre les recouvrements, les deux barres de même diamètre** *(SIA 262:2025, 5.2.6.4, figure 39)*

$$
c_s = p_A - 2 \cdot \varnothing_A
$$

**Enrobage de calcul** *(SIA 262:2025, 5.2.5.3, (105))*

$$
c_d = \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right]
$$

**Longueur d’ancrage d’une barre droite** *(SIA 262:2025, 5.2.5.6, (108))*

$$
l_{bd} = \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \quad \left(\varnothing_A\ \text{en}\ \mathrm{mm},\ f_{yd}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{en}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{en}\ \mathrm{mm}\right)
$$

**Longueur de recouvrement avec l’armature de la fondation** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right]
$$

### Flexion de la plaque d’assise

**Moment dans la plaque d’assise à l’aile** *(par défaut)*

$$
M_{p,Ed} = T_{Ed} \cdot m
$$

**Moment que la plaque d’assise porte plastiquement** *(SIA 263:2013, 5.1.1.2; 5.1.3.1)*

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd}
$$

### Effort normal et moment dans le joint

**Résistance à la compression dans le joint, avec le béton le plus faible** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd}
$$

**Résistance à la traction des barres dans le joint** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd}
$$

**Compression dans le joint, ici positive**

$$
P_{Ed} = -N_{Ed}
$$

**Barres d’une nappe dans la bande**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Traction d’une nappe : la compression va au plus jusqu’à d\_s/2** *(par défaut)*

$$
Z_{Rd} = \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right]
$$

**Hauteur de la zone comprimée quand tout est pleinement utilisé** *(par défaut)*

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}}
$$

**Moment que porte le joint avec cet effort normal, autour de son milieu** *(par défaut)*

$$
M_{Rd} = \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s
$$

### Cisaillement dans le joint

**Barres des deux nappes**

$$
A_s = 2 \cdot A_{s,1}
$$

**Ce que les barres doivent déjà à moment et effort normal** *(par défaut)*

$$
Z_{Ed} = b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed}
$$

**Ce qui serre le joint : la compression, et ce qu’il reste aux barres** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
F_c = \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed}
$$

**Adhésion et frottement ensemble, au plus ce que porte le béton à côté du joint** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
V_{Rd} = \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right]
$$

### Longueur des barres

**Distance libre entre les barres**

$$
c_s = s - \varnothing
$$

**Avec un crochet au bout : 15 diamètres de moins** *(SIA 262:2025, 5.2.5.8)*

$$
l_{b,h} = \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right]
$$

**L’acier pourrait plastifier ici : le recouvrement tient plus que sa limite d’écoulement** *(SIA 262:2025, 5.2.6.6)*

$$
\sigma_{sd} = 1.2 \cdot f_{yd}
$$

### Compression dans le bois

**Ce que le bois de bout porte sur acier, comprimé le long du fil** *(SIA 265:2012, 6.9.1.3)*

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H
$$

### Compression sur mortier et béton

**Ce que mortier et béton portent sous cette surface** *(par défaut)*

$$
R_{B,d} = f_{Rd} \cdot A_{eff}
$$

### Effort tranchant et soulèvement au bois

**Part de la résistance du produit que demandent ensemble l’effort tranchant et la traction** *(par défaut)*

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}}
$$

### Flexion dans le nœud

**La plus faible des deux ailes**

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right]
$$

**Résistance à la flexion du nœud** *(SIA 263:2013, 6.6.2.3)*

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd}
$$

### Panneau d’âme de la colonne

**Cisaillement dans le panneau d’âme, sans l’effort tranchant de la colonne** *(par défaut)*

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2}
$$

### Soudure d’angle sur l’aile

**Force dans l’aile la plus sollicitée** *(SIA 263:2013, 6.6.2.5)*

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2}
$$

**Longueur des deux soudures, à l’extérieur et à l’intérieur de l’aile** *(SIA 263:2013, 6.3.4)*

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r
$$

**Force par longueur dans les soudures**

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f}
$$

### Traction dans l’aile au joint

**Moment au trou le plus éloigné, au plus**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a
$$

**Force dans l’aile tendue** *(par défaut)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z}
$$

**L’aile entière plastifie** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}}
$$

**Aile sans les trous**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f
$$

**Force dans l’aile tendue** *(par défaut)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

### Compression dans les couvre-joints

**Contrainte de compression dans le couvre-joint**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}}
$$

**Élancement réduit entre les boulons** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}}
$$

**Contrainte de compression à laquelle il flambe** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd}
$$

**Plus grande contrainte de compression dans les deux couvre-joints**

$$
\sigma_{S,Ed} = \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}}
$$

**Force dans l’aile comprimée** *(par défaut)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

### Contact au joint

**Les pièces sont en contact sur la section entière** *(SIA 263:2013, 6.5.2.1)*

$$
N_{K,Rd} = A \cdot f_{yd}
$$

**Les couvre-joints tiennent au moins cela transversalement, dans chaque direction** *(SIA 263:2013, 6.5.2.2)*

$$
V_{Q} = 0.025 \cdot N_{Ed}
$$

### Filetage dans le bois

**Effort dans la vis la plus chargée**

$$
F_{ax,Ed} = \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha}
$$

**Tenue à l’arrachement perpendiculairement au fil** *(SIA 265:2012, 6.5.3.7, (106))*

$$
f_{ax,k} = 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \quad \left(d\ \text{en}\ \mathrm{mm},\ l_1\ \text{en}\ \mathrm{mm},\ \rho_k\ \text{en}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**Tenue au cisaillement le long du filetage, avec cette inclinaison** *(SIA 265:2012, 6.5.3.6, (104))*

$$
f_{v,\alpha,d} = \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)}
$$

**Ce que tient le filetage d’une vis, à l’arrachement et à l’enfoncement** *(SIA 265:2012, 6.5.3.5, (103))*

$$
R_{ax,1,d} = \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d}
$$

### Clous dans le bois

**Profondeur d’un clou dans le bois**

$$
s = l - t
$$

**Parallèlement au fil : dès 12 diamètres de profondeur, avec une tôle épaisse** *(SIA 265:2012, 6.4.2.1.1, tableau 22)*

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

**Résistance d’un endroit : deux clous, un de chaque côté** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d}
$$

**Identique, quel que soit l’angle avec le fil** *(SIA 265:2012, 6.4.2.1.1, tableau 22)*

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{en}\ \mathrm{mm}\right)
$$

### Ferrure selon fiche technique

**Ce que le sabot porte vers le bas** *(SIA 265:2012, 2.2.1, (1); tableau 1)*

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7}
$$

**Toutes les pièces ensemble** *(par défaut)*

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d}
$$

### Pression sous la plaque d’appui

**Ce que porte l’aire qui appuie sous la plaque** *(par défaut)*

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd}
$$

### Force le long de la poutre

**Frottement sous la plaque d’appui, avec la réaction d’appui de cette combinaison** *(par défaut)*

$$
H_{Rd} = \mu \cdot A_{Ed}
$$

### Fondation

**Angle de frottement interne, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right)
$$

**Cohésion, valeur de dimensionnement** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c}
$$

**Charge volumique de l’eau souterraine, « Eau »**

$$
\gamma_w = \gamma_{fl}
$$

**Charge volumique du sol déjaugé**

$$
\gamma' = \gamma_g - \gamma_w
$$

### Liquide

**Charge volumique du liquide**

$$
\gamma_{fl} = \rho_{fl} \cdot g
$$

### Rupture du sol de fondation

Lors de la rupture du sol de fondation, une masse glissante se forme sous la base de la fondation et repousse le sol latéralement et vers le haut. La formule de capacité portante étendue compose sa résistance de trois parties : la cohésion, la surcharge latérale à côté de la fondation et le poids de la masse glissante – chacune avec un facteur de capacité portante et les corrections de forme, de profondeur, d’inclinaison de charge, d’inclinaison du terrain et d’inclinaison de la base.

**Formule de capacité portante étendue** *(chap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

**Facteur de capacité portante de la surcharge latérale** *(chap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right)
$$

**Facteur de capacité portante de la cohésion** *(chap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}}
$$

**Facteur de capacité portante du poids de la masse glissante** *(chap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff}
$$

**Étendue de la masse glissante** *(chap. 9.2.10)*

$$
L_{Gl} = b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}}
$$

**Profondeur de la masse glissante** *(chap. 9.2.10)*

$$
H_{Gl} = b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}}
$$

**Poids des terres sus-jacentes au niveau de la base de la fondation, eau souterraine plus profonde** *(chap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed}
$$

**Distance de l’eau souterraine sous la base de la fondation** *(chap. 9.2.8)*

$$
T = t_1 - t
$$

**Charge volumique dans la masse glissante, au-dessus de l’eau** *(chap. 9.2.8)*

$$
\gamma_G = \gamma
$$

**Facteur de forme de la cohésion** *(chap. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c}
$$

**Facteur de forme de la surcharge latérale** *(chap. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff}
$$

**Facteur de forme du poids de la masse glissante** *(chap. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L}
$$

**Mesure angulaire de la profondeur d’encastrement, en degrés** *(chap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b}
$$

**Facteur de profondeur de la cohésion** *(chap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
$$

**Facteur de profondeur de la surcharge latérale** *(chap. 9.2.13)*

$$
d_q = 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \quad \left(\vartheta_t\ \text{en}\ {}^{\circ}\right)
$$

**Facteur d’inclinaison du terrain de la cohésion** *(chap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ}
$$

**Facteur d’inclinaison du terrain de la surcharge et de la masse glissante** *(chap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5}
$$

**Facteur d’inclinaison de la base de la cohésion** *(chap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ}
$$

**Facteur d’inclinaison de la base de la surcharge latérale** *(chap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

**Facteur d’inclinaison de la base du poids de la masse glissante** *(chap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{en}\ {}^{\circ}\right)
$$

**Inclinaison de la charge** *(chap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}}
$$

**Facteur d’inclinaison de charge de la surcharge latérale** *(chap. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Facteur d’inclinaison de charge de la cohésion** *(chap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1}
$$

**Facteur d’inclinaison de charge du poids de la masse glissante** *(chap. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Contrainte de rupture sur la base de la fondation** *(chap. 9.2.10)*

$$
\sigma_f = c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma}
$$

**Résistance à la rupture du sol de fondation** *(chap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R}
$$

**Formule de capacité portante étendue** *(chap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

**Poids des terres sus-jacentes au niveau de la base de la fondation, Cas 2 : eau souterraine au niveau de la base de la fondation** *(chap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed}
$$

**Charge volumique dans la masse glissante, sous l’eau** *(chap. 9.2.8)*

$$
\gamma_G = \gamma'
$$

**Largeur efficace** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right|
$$

**Facteur d’inclinaison de charge de la surcharge latérale** *(chap. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Facteur d’inclinaison de charge du poids de la masse glissante** *(chap. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Résistance à la rupture du sol de fondation** *(chap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R}
$$

### Glissement

Le joint de la base doit reprendre la force T sur la base de la fondation : en conditions drainées par frottement entre la fondation et le sol, en conditions non drainées par la résistance au cisaillement du sol. La butée devant la fondation n’est pas prise en compte.

**Frottement à la base, valeur caractéristique** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right]
$$

**Frottement à la base, valeur de dimensionnement** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right)
$$

**Résistance au glissement** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R}
$$

### Basculement

Le basculement est un état limite de type 1 : la charge doit agir si près du centre de la base de la fondation que le joint s’ouvre au plus jusqu’à l’axe de la fondation. Son excentricité est donc au plus l’excentricité limite, le double du rayon du noyau central.

**Excentricité**

$$
e = \frac{M_S}{N_S}
$$

**Excentricité limite : le double du rayon du noyau central** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3}
$$

### Tassement

Sous la charge, le squelette granulaire du sol se comprime. Pour chaque sous-couche comptent la contrainte supplémentaire qui parvient encore à sa profondeur depuis la pression sur la base de la fondation, et la valeur M\_E de sa couche : ce qui ne recharge le sol que jusqu’au niveau qu’il a déjà supporté, avec le module de rechargement M'\_E ; ce qui va au-delà, avec celui du premier chargement M\_E. Sous la couche la plus basse, le terrain de fondation est considéré comme incompressible.

**Tassement d’une sous-couche** *(chap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

**Distance du point K à l’angle, le long de L** *(chap. 8.10, figure 8.15)*

$$
x_K = 0.13 \cdot L
$$

**Distance du point K à l’angle, le long de B** *(chap. 8.10, figure 8.15)*

$$
y_K = 0.13 \cdot B
$$

**Facteur d’influence selon Boussinesq à la profondeur z : les quatre rectangles qui se rejoignent au point** *(chap. 3.7, figure 3.15; annexe, tableau A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

**Tassement dû au rechargement** *(chap. 8.5)*

$$
s_W = \sum \Delta s_W
$$

**Tassement dû au premier chargement** *(chap. 8.5)*

$$
s_E = \sum \Delta s_E
$$

**Tassement** *(chap. 8.2, 8.5)*

$$
s = s_W + s_E
$$

**Distance du centre au bord** *(chap. 8.10)*

$$
y_M = \frac{B}{2}
$$

**Facteur d’influence de la semelle filante : la formule de l’angle lorsque la longueur a tend vers l’infini – de chaque côté du point deux rectangles, en long dans les deux directions** *(chap. 3.5; annexe, tableau A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

### Résistance externe du pieu

Le pieu transmet sa charge au sol par le fût et le pied. Le long du fût, il frotte contre chaque couche qu’il traverse ; au pied, il appuie sur la couche dans laquelle il se trouve. La somme est la résistance externe caractéristique. En traction, seul le fût porte. La valeur de dimensionnement découle de deux facteurs de la norme : le facteur de conversion η\_a indique la fiabilité avec laquelle la résistance est déterminée – la plus faible pour un calcul, la plus grande pour un essai statique –, le coefficient de résistance γ\_M,a couvre la dispersion du sol et de l’exécution.

**Périmètre du pieu**

$$
U = \pi \cdot D
$$

**Contrainte effective due au poids du sol au-dessus, par couche avec γ au-dessus de l’eau souterraine et avec γ\_g en dessous** *(chap. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Frottement latéral drainé, σ'\_v au milieu du tronçon** *(chap. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

**Résistance du fût** *(chap. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k}
$$

**Aire du pied**

$$
A_b = \frac{\pi \cdot D^{2}}{4}
$$

**Angle de frottement interne pour le cisaillement local** *(chap. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3}
$$

**Cohésion pour le cisaillement local** *(chap. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3}
$$

**Pénétration dans la couche au pied** *(chap. 12.4, figure 12.3)*

$$
h = z_F - z_{o,3}
$$

**Facteur de forme et de profondeur, lu d’après φ'\_k et h/D** *(chap. 12.5, figure 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right)
$$

**Contrainte effective au pied** *(chap. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u
$$

**Résistance de pointe, drainée** *(chap. 12.5, figure 12.4)*

$$
q_{b,k} = \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X
$$

**Résistance au pied** *(chap. 12.5, figure 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k}
$$

**Résistance externe en compression, caractéristique** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k}
$$

**Résistance externe en traction, caractéristique : fût seulement** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k}
$$

**Résistance externe en compression, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}}
$$

### Résistance interne du pieu

Le pieu lui-même doit porter la force qu’il transmet au sol. Sa section la porte selon la SIA 262 : entièrement raccourcie ou entièrement allongée, chaque matériau avec sa loi et jusqu’à sa limite. Entièrement comprimé, le béton ne peut être raccourci que jusqu’à −ε\_c1d, et l’acier qu’il contient pas davantage. Le facteur de conversion η\_i couvre ce que la mise en place dans le sol peut infliger à la section sans que cela se voie : défauts dans le béton, armature déplacée.

**Aire de l’armature longitudinale**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4}
$$

**Rayon du cercle sur lequel se trouvent les barres longitudinales**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2}
$$

**Résistance du matériau en compression : béton sans les barres, plus les barres** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d} = \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s
$$

**Résistance du matériau en traction : acier seulement** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s
$$

**Résistance interne en compression, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d}
$$

### Rigidité du pieu

Le pieu se tient dans le sol comme une barre sur des ressorts. Axialement, il est retenu par le frottement sur le fût et la pression au pied ; transversalement, il presse contre le sol à côté de lui. La raideur des ressorts découle du module de rigidité des couches : au fût et au pied selon Cassan, transversalement selon la norme. Les ressorts en tête – de combien elle tasse, se déplace et tourne sous une charge – sont nécessaires à la modélisation de la structure porteuse au-dessus ; ils valent avec le module caractéristique. Pour les efforts intérieurs, la norme utilise un module plus petit : dans un sol plus mou, le pieu s’écarte davantage et fléchit plus.

**Rigidité axiale du pieu**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4}
$$

**Rigidité à la flexion du pieu**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64}
$$

**Ressort sur le fût par mètre de pieu, pour les pieux forés** *(chap. 12.8, figure 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Appui élastique transversal, par mètre de pieu** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Appui élastique transversal réduit près du terrain, z depuis le terrain** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

**Ressort au pied, dans la couche 3 : A\_b · R / D avec R E\_s,k** *(chap. 12.8, figure 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4}
$$

**Barre sur un appui élastique : axialement le tassement w, transversalement le déplacement y** *(chap. 12.8, figure 12.9; chap. 12.10, figure 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

**Ressort axial en compression** *(chap. 12.8, figure 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0}
$$

**Ressort transversal, tête libre de tourner** *(chap. 12.10, figure 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0}
$$

**Ressort transversal, tête encastrée** *(chap. 12.10, figure 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}}
$$

**Couplage : le moment en tête encastrée par déplacement unitaire** *(chap. 12.10, figure 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}}
$$

**Ressort rotationnel, tête non déplacée : d’après k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h}
$$

**Module de rigidité pour la sécurité structurale : ici, une rigidité trop faible conduit à la rupture** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

### Résistance externe transversale du pieu

Transversalement à l’axe, le pieu est retenu par le sol à côté de lui. Si le sol cède, tout le pieu tourne ou se déplace, ou il se plie en une articulation là où le moment atteint ce qu’il peut porter. L’effort tranchant pour lequel cela se produit en premier est la résistance transversale caractéristique ; la valeur de dimensionnement s’en déduit comme en direction axiale avec η\_a et γ\_M,a. De plus, le pieu ne doit nulle part presser le sol plus fort que celui-ci ne le supporte : la réaction du sol issue de la rigidité face à la butée, à chaque profondeur.

**Pression des terres drainée, passive devant et active derrière : contraintes effectives, sans frottement sur le pieu** *(chap. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Butée par mètre de pieu : devant le pieu étroit, sur trois fois sa largeur** *(chap. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

**Tête libre de tourner : tout le pieu tourné autour de s\_r, ou une articulation en s\_h ; s depuis la tête, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**Tout le pieu déplacé** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

**Butée à cet endroit, valeur de dimensionnement** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}}
$$

### Résistance interne transversale du pieu

Chargé transversalement, le pieu fléchit : à chaque profondeur agissent un moment et un effort tranchant, tels que la rigidité les a calculés. La section doit reprendre les deux – le moment avec l’effort normal à la même profondeur, l’effort tranchant dans le béton avec la spirale ou dans l’acier de l’élément porteur. η\_i réduit les deux résistances, comme dans le sens longitudinal.

**Hauteur statique : jusqu’au centre de gravité des barres dans la moitié tendue** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi}
$$

**Bras de levier des forces intérieures** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d
$$

**Largeur de l’âme : la corde du cercle au niveau de la membrure comprimée, la plus petite entre les membrures**

$$
b_w = 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}}
$$

**Section de la spirale : elle traverse la coupe deux fois**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4}
$$

**Résistance de la spirale : 70 % des étriers verticaux** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
V_{Rd,s} = 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha
$$

**Résistance des bielles de compression** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
V_{Rd,c} = b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha
$$

**Résistance à l’effort tranchant** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right]
$$

**Force de traction longitudinale due à l’effort tranchant, pour moitié à chaque membrure : une traction dans l’axe** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha
$$

**Effort normal avec lequel la section fléchit**

$$
N_V = N - F_{tVd}
$$

### Pression des terres

**Coefficient de pression des terres au repos pour un sol normalement consolidé** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal et vertical** *(chap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Contraintes dans le sol** *(chap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Pression des terres au repos** *(SIA 261:2020, 4.3.2.4, éq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Force et point d’application par mètre de paroi**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Pression des terres, horizontale** *(SIA 260:2013, tableau 1)*

$$
E_{h,d} = \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k})
$$

**Pression de l’eau, horizontale** *(SIA 260:2013, tableau 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k}
$$

**Butée selon Coulomb** *(chap. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Coin avec une surface de glissement plane** *(chap. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Butée du coin** *(chap. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

**Butée** *(SIA 261:2020, 4.3.2.5, éq. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Butée, horizontale** *(SIA 267:2013, 5.3.5.5 à 5.3.5.7, éq. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M}
$$

### Mur de soutènement

**Largeur de la base de la fondation**

$$
B = l_V + d_u + l_H
$$

**Poids par volume du béton armé**

$$
\gamma_c = \rho_{sb} \cdot g
$$

**Poids de la paroi**

$$
G_W = \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right)
$$

**Poids de la semelle**

$$
G_F = \gamma_c \cdot B \cdot h_F
$$

**Pression des terres active selon Coulomb** *(chap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Pression des terres active** *(SIA 261:2020, 4.3.2.3, éq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Active majorée, par composante** *(par défaut, non vérifié dans la norme)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

**Somme à la base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

**Pression maximale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Pression minimale** *(SIA 267:2013, 8.4.4.5; chap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Rigidité relative** *(chap. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3}
$$

**Largeur de la base de la fondation**

$$
B = a_V + d_o + a_H
$$

**Poids par volume du béton non armé**

$$
\gamma_c = \rho_c \cdot g
$$

**Poids du mur**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H
$$

### Résultante dans le noyau central

**Rayon du noyau central** *(chap. 11.4)*

$$
e_K = \frac{B}{6}
$$

### Flexion

**Hauteur statique**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2}
$$

**Armature par mètre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}}
$$

**Force de traction de l’armature plastifiée**

$$
F_s = a_{s,W,h} \cdot f_{yd}
$$

**Hauteur du diagramme rectangulaire des contraintes, par mètre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}}
$$

**Hauteur de la zone comprimée** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85}
$$

**Bras de levier interne**

$$
z = d - \frac{a}{2}
$$

**Résistance à la flexion** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z
$$

### Effort tranchant

**Déformation spécifique de l’armature** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}}
$$

**Résistance à l’effort tranchant** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d
$$

### Hauteur de la zone comprimée

**Limite de la hauteur de la zone comprimée relative** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}}
$$

### Rupture fragile

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} \quad \left(d_u\ \text{en}\ \mathrm{m}\right)
$$

**Résistance à la traction effective** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm}
$$

**Moment de fissuration, par mètre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6}
$$

### Armature minimale contre la fissuration

**Épaisseur active vis-à-vis de la fissuration, au plus 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right]
$$

**Coefficient pour l’épaisseur de la dalle** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} \quad \left(h_{eff}\ \text{en}\ \mathrm{m}\right)
$$

**Force de fissuration de la moitié tendue, par mètre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff}
$$

**Ce que l’armature reprend sous la contrainte admissible**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm}
$$

### Compression excentrée dans le mur

**Épaisseur du mur au joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H}
$$

**Excentricité dans le joint**

$$
e = \frac{M_{Ed}}{N_{Ed}}
$$

**Résistance à la compression du béton non armé** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd}
$$

**Plus grande excentricité que le béton peut reprendre** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right)
$$

### Joint ouvert dans le mur

**Limite d’excentricité en service**

$$
e_{max} = \frac{d}{3}
$$

### Cisaillement dans le mur

**Largeur comprimée du joint** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right|
$$

**Compression dans le joint, ici positive**

$$
\sigma_d = \frac{N_{Ed}}{d_c}
$$

**Résistance au cisaillement du joint** *(SIA 262:2025, 4.3.4.3.2, (54), tableau 11)*

$$
\tau_{cd,red} = \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right)
$$

**Résistance du joint au cisaillement**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c
$$

### Séisme

Des parties séparées du noyau ne sont reliées que par les planchers : chacune fléchit autour de son propre centre de gravité, et leurs moments d’inertie s’additionnent, sans terme de Steiner entre elles. À l’intérieur d’une partie, ce terme subsiste – ses parois sont liées rigidement et fléchissent ensemble.

Le séisme est remplacé par des forces horizontales : par direction principale, une force de remplacement tirée du spectre de dimensionnement à la période fondamentale de vibration, répartie sur les étages selon la hauteur et le poids. Le noyau les reprend comme un porte-à-faux, encastré au pied, dans chaque étage avec sa rigidité à la flexion ; au pied, des parties séparées selon leur part de celle-ci.

**Moments d’inertie du noyau, par partie autour de son centre de gravité** *(par défaut, non vérifié dans la norme)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Poids et hauteur d’un étage** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Poids du bâtiment** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i
$$

**Rigidité à la flexion du noyau dans un étage** *(SIA 261:2020, 16.5.5.2; par défaut, non vérifié dans la norme)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Déplacement de la toiture dû à un étage – selon le principe des travaux virtuels, M des poids, a d’une force unitaire à la toiture** *(SIA 261:2020, 16.5.2.3, (40); par défaut, non vérifié dans la norme)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Déplacement de la toiture, les poids agissant horizontalement en x sur le noyau** *(SIA 261:2020, 16.5.2.3, (40); par défaut, non vérifié dans la norme)*

$$
u_x = \sum_i \Delta u_i
$$

**Période fondamentale de vibration en x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} \quad \left(u_x\ \text{en}\ \mathrm{m}\right)
$$

**Spectre de dimensionnement à T₁ en x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x}
$$

**Force de remplacement en x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W
$$

**Répartition sur les étages** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Moment de renversement au pied en x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i
$$

**Limite de la période fondamentale de vibration** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C
$$

## Vérifications

### Decke über EG

**Données de la dalle**

$$
\text{Béton C30/37} \qquad \text{Acier d’armature B500B} \qquad h = 300\,\mathrm{mm} \qquad b_x = 1000\,\mathrm{mm}
$$

**Armature de haut en bas**

| Nappe d’armature | Direction | Armature | $A_s\ [\mathrm{mm}^2]$ | Hauteur depuis la face inférieure [mm] |
| :--- | :--- | :--- | ---: | ---: |
| Enrobage supérieur | – | $35\,\mathrm{mm}$ | – | – |
| Nappe 4 | y | $\varnothing 12@150$ | $754$ | $259$ |
| Nappe 3 | x | $\varnothing 12@150$ | $754$ | $247$ |
| Nappe 2 | x | $\varnothing 18@150 + \varnothing 12@150$ | $2450$ | $56 / 59$ |
| Nappe 1 | y | $\varnothing 12@150$ | $754$ | $41$ |
| Enrobage inférieur | – | $35\,\mathrm{mm}$ | – | – |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Flexion et effort normal | Feld | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = 230.6\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.31$ |
| Flexion et effort normal | Feld mit Druck | $M_{Rd,x}(N_{Ed} = -300\,\mathrm{kN}) = 248.5\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.48$ |
| Flexion et effort normal | Stütze | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = -78.3\,\mathrm{kNm}$ | $M_{Ed,x} = -50.0\,\mathrm{kNm}$ | $1.57$ |
| Déformation | Feld | $w_{max} = 17.1\,\mathrm{mm}$ | $w_{eff} = 14.6\,\mathrm{mm}$ | $1.17$ |
| Règles constructives | Distance libre nappe 2 | $a_{2,x} = 60.0\,\mathrm{mm}$ | $a_{min,2,x} = 32.0\,\mathrm{mm}$ | $1.88$ |

> **Remarque:** Fissures : déformation imposée, effort normal – Nappe 3 : non satisfaite (α\_eff = 0.996), désactivée. N\_s,adm = 754 mm² · 500 N/mm² = 377.0 kN \< N\_Riss = 378.3 kN.

> **Remarque:** Rupture fragile en traction – Nappe 3 : non satisfaite (α\_eff = 0.87), désactivée. N\_Rd = 754 mm² · 435 N/mm² = 327.8 kN \< N\_Riss = 378.3 kN.

**Indicateurs**

| Indicateur | Symbole | Valeur |
| :--- | :--- | ---: |
| Quantité d’armature | $\mu_s$ | $123\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Hauteur des distanceurs | $h_{Dist}$ | $176\,\mathrm{mm}$ |
| Facteur d’amplification, traction en bas | $\omega_w$ | $4.18$ |
| Facteur d’amplification, traction en haut | $\omega_w'$ | $7.86$ |
| Moment résistant, traction en bas | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6\,\mathrm{kNm}$ |
| Moment résistant, traction en haut | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3\,\mathrm{kNm}$ |
| Résistance en traction | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8\,\mathrm{kN}$ |
| Résistance en compression | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000\,\mathrm{kN}$ |
| Hauteur de la zone comprimée relative, traction en bas | $\left(x/d\right)^{+}$ | $0.258$ |
| Hauteur de la zone comprimée relative, traction en haut | $\left(x/d\right)^{-}$ | $0.078$ |
| Résistance à l’effort tranchant sans étriers, maximale | $V_{Rd,max}$ | $266.3\,\mathrm{kN}/\mathrm{m}$ |
| Résistance à l’effort tranchant sans étriers, minimale avec armature élastique | $V_{Rd,min}$ | $162.9\,\mathrm{kN}/\mathrm{m}$ |

### Unterzug

**Données de section**

$$
\text{C30/37} \qquad A = 180000\,\mathrm{mm}^2 \qquad y_S = 150.0\,\mathrm{mm} \qquad z_S = 300.0\,\mathrm{mm}
$$

**Armature et parois de contreventement**

| Élément | Armature | Acier |
| :--- | :--- | :--- |
| Ligne 1 | $4 \varnothing 20$ | B500B |
| Ligne 2 | $2 \varnothing 12$ | B500B |
| Paroi 1 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Paroi 2 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Paroi 3 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Paroi 4 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Effort tranchant et torsion | Feld | $V_{Rd} = 197.2\,\mathrm{kN}$ | $V_{Ed} = 112.5\,\mathrm{kN}$ | $1.75$ |
| Effort tranchant et torsion | GZT, L2 à x = 6.00 m | $V_{Rd} = 197.2\,\mathrm{kN}$ | $V_{Ed} = 49.8\,\mathrm{kN}$ | $3.96$ |
| Flexion et effort normal | Feld | $M_{Rd} = 201.1\,\mathrm{kNm}$ | $M_{Ed} = 150.6\,\mathrm{kNm}$ | $1.34$ |
| Flexion et effort normal | GZT, L2 à x = 2.99 m | $M_{Rd} = 277.7\,\mathrm{kNm}$ | $M_{Ed} = 150.1\,\mathrm{kNm}$ | $1.85$ |
| Fissures : cas de charge quasi permanents | Quasi permanent, L2 à x = 3.04 m | $\sigma_{s,adm} = 500\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_s = 169\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.96$ |

**Indicateurs**

| Indicateur | Symbole | Valeur |
| :--- | :--- | ---: |
| Quantité d’armature | $\mu_s$ | $65\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Moment résistant, traction en bas | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7\,\mathrm{kNm}$ |
| Moment résistant, traction en haut | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2\,\mathrm{kNm}$ |
| Moment résistant, traction à gauche | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4\,\mathrm{kNm}$ |
| Moment résistant, traction à droite | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4\,\mathrm{kNm}$ |
| Résistance en traction | $N_{Rd}^{+}$ | $644.7\,\mathrm{kN}$ |
| Résistance en compression | $N_{Rd}^{-}$ | $-4163.5\,\mathrm{kN}$ |
| Hauteur de la zone comprimée relative, traction en bas | $\left(x/d\right)_{y}^{+}$ | $0.167$ |
| Hauteur de la zone comprimée relative, traction en haut | $\left(x/d\right)_{y}^{-}$ | $0.079$ |
| Hauteur de la zone comprimée relative, traction à gauche | $\left(x/d\right)_{z}^{+}$ | $0.317$ |
| Hauteur de la zone comprimée relative, traction à droite | $\left(x/d\right)_{z}^{-}$ | $0.317$ |
| Résistance à l’effort tranchant en z | $V_{z,Rd}$ | $394.3\,\mathrm{kN}$ |
| Résistance à l’effort tranchant en y | $V_{y,Rd}$ | $157.7\,\mathrm{kN}$ |
| Résistance à la torsion | $T_{Rd}$ | $78.9\,\mathrm{kNm}$ |

### Kern aus vier Wänden

Aucune vérification effectuée.

**Indicateurs**

| Indicateur | Symbole | Valeur |
| :--- | :--- | ---: |
| Quantité d’armature | $\mu_s$ | $48\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Moment résistant, traction en bas | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6\,\mathrm{kNm}$ |
| Moment résistant, traction en haut | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6\,\mathrm{kNm}$ |
| Moment résistant, traction à gauche | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7\,\mathrm{kNm}$ |
| Moment résistant, traction à droite | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7\,\mathrm{kNm}$ |
| Résistance en traction | $N_{Rd}^{+}$ | $13375\,\mathrm{kN}$ |
| Résistance en compression | $N_{Rd}^{-}$ | $-111689.7\,\mathrm{kN}$ |
| Hauteur de la zone comprimée relative, traction en bas | $\left(x/d\right)_{y}^{+}$ | $0.023$ |
| Hauteur de la zone comprimée relative, traction en haut | $\left(x/d\right)_{y}^{-}$ | $0.023$ |
| Hauteur de la zone comprimée relative, traction à gauche | $\left(x/d\right)_{z}^{+}$ | $0.021$ |
| Hauteur de la zone comprimée relative, traction à droite | $\left(x/d\right)_{z}^{-}$ | $0.021$ |

### Halle avec toiture à deux versants

**Indicateurs**

| Indicateur | Symbole | Valeur |
| :--- | :--- | ---: |
| Charge de neige sur le terrain | $s_k$ | $1.58\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Neige : Toiture, côté gauche | $q_{k,1}$ | $1.26\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Neige : Toiture, côté droit | $q_{k,2}$ | $0.63\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Coefficient de réduction, rare | $\psi_0$ | $0.9$ |
| Coefficient de réduction, fréquent | $\psi_1$ | $0.58$ |
| Coefficient de réduction, quasi permanent | $\psi_2$ | $0$ |
| Pression dynamique du vent | $q_p$ | $0.9\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Vent, transversal | $Q_{k,1}$ | $194.9\,\mathrm{kN}$ |
| Vent, longitudinal | $Q_{k,2}$ | $83.7\,\mathrm{kN}$ |
| Vent, vertical | $Q_{k,3}$ | $-174.6\,\mathrm{kN}$ |

### Poutre sur colonne

**Données de l’assemblage**

$$
t = 10\,\mathrm{mm} \qquad a = 7\,\mathrm{mm} \qquad g = 10\,\mathrm{mm} \qquad e_T = 40\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les boulons [kNm] | M à la soudure [kNm] |
| :--- | ---: | ---: | ---: | ---: |
| GZT | $100.0$ | $0.0$ | $5.00$ | $5.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cisaillement des boulons | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 53.4\,\mathrm{kN}$ | $1.76$ |
| Pression latérale | GZT | $1 = 1$ | $\eta_w = 0.556$ | $1.80$ |
| Rupture à travers les trous | GZT | $V_{Rd,p,v} = 284.1\,\mathrm{kN}$ | $V_{Ed} = 100.0\,\mathrm{kN}$ | $2.84$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 114.6\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.95$ |
| Soudure d’angle | GZT | $F_{w,Rd} = 1714\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 451\,\mathrm{N}/\mathrm{mm}$ | $3.80$ |

### Barre tendue sur une tôle insérée

**Données de l’assemblage**

$$
b = 160\,\mathrm{mm} \qquad h = 240\,\mathrm{mm} \qquad n_1 = 3 \qquad n_2 = 4 \qquad a_1 = 85\,\mathrm{mm} \qquad a_2 = 50\,\mathrm{mm} \qquad a_3 = 85\,\mathrm{mm} \qquad t = 8\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les tiges [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $110.0$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Broches dans le bois | GZT | $R_d = 11.12\,\mathrm{kN}$ | $F_{Ed} = 9.17\,\mathrm{kN}$ | $1.21$ |
| Bois dans l’assemblage | GZT | $R_{v,d} = 146.9\,\mathrm{kN}$ | $N_{Ed} = 110.0\,\mathrm{kN}$ | $1.34$ |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |
| Pression latérale | GZT | $F_{b,Rd,p,x} = 94.0\,\mathrm{kN}$ | $F_{x,Ed} = 9.2\,\mathrm{kN}$ | $10.25$ |
| Rupture à travers les trous | GZT | $N_{Rd,net} = 414.2\,\mathrm{kN}$ | $N_{Ed} = 110.0\,\mathrm{kN}$ | $3.77$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}$ | $4.43$ |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : Pas d’action → pas de vérification.

### Pied de colonne

**Données de l’assemblage**

$$
h_p = 300\,\mathrm{mm} \qquad b_p = 300\,\mathrm{mm} \qquad t = 25\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad t_m = 30\,\mathrm{mm} \qquad \mu = 0.2
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | M dû à la bêche [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $-1100.0$ | $40.0$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression sous la plaque d’assise | GZT | $N_{Rd} = 1525.1\,\mathrm{kN}$ | $N_{Ed} = 1100.0\,\mathrm{kN}$ | $1.39$ |
| Effort tranchant au pied | GZT | $V_{Rd} = 220.0\,\mathrm{kN}$ | $V_{Ed} = 40.0\,\mathrm{kN}$ | $5.50$ |
| Soudures d’angle au pied | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 967\,\mathrm{N}/\mathrm{mm}$ | $1.52$ |

### Poutre dans un cadre en acier

**Données de l’assemblage**

$$
t = 10\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad g = 10\,\mathrm{mm} \qquad e_T = 40\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les boulons [kNm] | M à la soudure [kNm] |
| :--- | ---: | ---: | ---: | ---: |
| ELU : Charge utile, L2 au début | $88.1$ | $0.0$ | $4.41$ | $4.41$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cisaillement des boulons | ELU : Charge utile, L2 au début | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 47.0\,\mathrm{kN}$ | $2.00$ |
| Pression latérale | ELU : Charge utile, L2 au début | $1 = 1$ | $\eta_w = 0.490$ | $2.04$ |
| Rupture à travers les trous | ELU : Charge utile, L2 au début | $V_{Rd,p,v} = 284.1\,\mathrm{kN}$ | $V_{Ed} = 88.1\,\mathrm{kN}$ | $3.22$ |
| Contrainte dans la tôle | ELU : Charge utile, L2 au début | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 100.9\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.35$ |
| Soudure d’angle | ELU : Charge utile, L2 au début | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 397\,\mathrm{N}/\mathrm{mm}$ | $3.70$ |

> **Remarque:** La soudure est plus faible que la tôle : ce n’est qu’à partir de a = 6.9 mm que la tôle plastifie avant elle. Si la poutre tourne fortement, la soudure se rompt en premier.

### Contreventement sur un gousset

**Données de l’assemblage**

$$
n = 3 \qquad t = 10\,\mathrm{mm} \qquad a = 4\,\mathrm{mm} \qquad l_K = 260\,\mathrm{mm} \qquad \alpha = 45{}^{\circ} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ | M dans les boulons [kNm] | Perpendiculaire à la soudure [kN] | Le long de la soudure [kN] | M à la soudure [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $130.0$ | $2.92$ | $91.9$ | $91.9$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cisaillement des boulons | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 49.7\,\mathrm{kN}$ | $1.89$ |
| Pression latérale | GZT | $1 = 1$ | $\eta_s = 0.510$ | $1.96$ |
| Rupture à travers les trous | GZT | $R_{Rd,s,b} = 280.4\,\mathrm{kN}$ | $N_{Ed} = 130.0\,\mathrm{kN}$ | $2.16$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 94.2\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.59$ |
| Soudure d’angle | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 250\,\mathrm{N}/\mathrm{mm}$ | $3.92$ |

### Poutre avec platine d’about

**Données de l’assemblage**

$$
t = 10\,\mathrm{mm} \qquad a = 4\,\mathrm{mm} \qquad w = 110\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad e_2 = 40\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans la platine d’about [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $150.0$ | $0.0$ | $3.86$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cisaillement des boulons | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 25.0\,\mathrm{kN}$ | $3.76$ |
| Pression latérale | GZT | $F_{b,Rd,p,z} = 126.1\,\mathrm{kN}$ | $F_{z,Ed} = 25.0\,\mathrm{kN}$ | $5.04$ |
| Rupture à travers les trous | GZT | $V_{Rd,p,v} = 568.2\,\mathrm{kN}$ | $V_{Ed} = 150.0\,\mathrm{kN}$ | $3.79$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 183.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $1.85$ |
| Soudure d’angle | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 375\,\mathrm{N}/\mathrm{mm}$ | $2.61$ |

> **Remarque:** La soudure est plus faible que l’âme : ce n’est qu’à partir de a = 4.9 mm que l’âme plastifie avant elle. Si la poutre tourne fortement, la soudure se rompt en premier.

### Poutre sur deux cornières

**Données de l’assemblage**

$$
n_1 = 3 \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad w_1 = 55\,\mathrm{mm} \qquad w_2 = 55\,\mathrm{mm} \qquad g = 10\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les boulons sur l’âme de la poutre [kNm] | V par cornière [kN] | M dans ses boulons sur l’élément de construction porteur [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $150.0$ | $0.0$ | $8.25$ | $75.0$ | $4.12$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cisaillement des boulons | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed,1} = 42.5\,\mathrm{kN}$ | $2.21$ |
| Pression latérale | GZT | $1 = 1$ | $\eta_w = 0.821$ | $1.22$ |
| Rupture à travers les trous | GZT | $V_{Rd,w,v} = 320.0\,\mathrm{kN}$ | $V_{Ed} = 150.0\,\mathrm{kN}$ | $2.13$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.77$ |

### Barre tendue entre deux tôles

**Données de l’assemblage**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 3 \qquad a_1 = 115\,\mathrm{mm} \qquad a_2 = 65\,\mathrm{mm} \qquad a_3 = 115\,\mathrm{mm} \qquad t = 8\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les tiges [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $80.0$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Boulons dans le bois | GZT | $R_d = 14.04\,\mathrm{kN}$ | $F_{Ed} = 13.33\,\mathrm{kN}$ | $1.05$ |
| Bois dans l’assemblage | GZT | $R_{v,d} = 119.2\,\mathrm{kN}$ | $N_{Ed} = 80.0\,\mathrm{kN}$ | $1.49$ |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |
| Pression latérale | GZT | $F_{b,Rd,p,x} = 104.4\,\mathrm{kN}$ | $F_{x,Ed} = 6.7\,\mathrm{kN}$ | $15.67$ |
| Rupture à travers les trous | GZT | $N_{Rd,net} = 326.1\,\mathrm{kN}$ | $N_{Ed} = 40.0\,\mathrm{kN}$ | $8.15$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $9.80$ |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : Pas d’action → pas de vérification.

### Barre tendue avec couvre-joints

**Données de l’assemblage**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 3 \qquad a_1 = 115\,\mathrm{mm} \qquad a_2 = 65\,\mathrm{mm} \qquad a_3 = 115\,\mathrm{mm} \qquad t_L = 80\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les tiges [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $60.0$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Boulons dans le bois | GZT | $R_d = 14.04\,\mathrm{kN}$ | $F_{Ed} = 10.00\,\mathrm{kN}$ | $1.40$ |
| Bois dans l’assemblage | GZT | $1 = 1$ | $\eta_{net} = 0.612$ | $1.63$ |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : Pas d’action → pas de vérification.

### Moise sur la colonne

**Données de l’assemblage**

$$
b = 60\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 2 \qquad a_1 = 85\,\mathrm{mm} \qquad a_2 = 85\,\mathrm{mm} \qquad a_3 = 85\,\mathrm{mm} \qquad b_2 = 120\,\mathrm{mm} \qquad h_2 = 200\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les tiges [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $20.0$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Boulons dans le bois | GZT | $R_d = 7.90\,\mathrm{kN}$ | $F_{Ed} = 5.00\,\mathrm{kN}$ | $1.58$ |
| Bois dans l’assemblage | GZT | $1 = 1$ | $\eta_{net} = 0.259$ | $3.85$ |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : Pas d’action → pas de vérification.

### Colonne sur la sablière basse

**Données de l’assemblage**

$$
b = 140\,\mathrm{mm} \qquad h = 140\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 140\,\mathrm{mm} \qquad v_l = 200\,\mathrm{mm} \qquad v_r = 200\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $-40.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression entre les bois | GZT | $R_{c,90,d} = 49.0\,\mathrm{kN}$ | $F_{Ed} = 40.0\,\mathrm{kN}$ | $1.23$ |

### Poutre sur la poutre en retombée

**Données de l’assemblage**

$$
b = 140\,\mathrm{mm} \qquad h = 240\,\mathrm{mm} \qquad l = 140\,\mathrm{mm} \qquad ü = 0\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 280\,\mathrm{mm} \qquad v_l = 400\,\mathrm{mm} \qquad v_r = 400\,\mathrm{mm} \qquad \Delta h = 40\,\mathrm{mm} \qquad s = 10\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $20.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression entre les bois | GZT | $R_{c,90,d} = 49.0\,\mathrm{kN}$ | $F_{Ed} = 20.0\,\mathrm{kN}$ | $2.45$ |
| Effort tranchant au grugeage | GZT | $V_{Rd} = 25.9\,\mathrm{kN}$ | $V_{Ed} = 20.0\,\mathrm{kN}$ | $1.29$ |

### Contrefiche en embrèvement

**Données de l’assemblage**

$$
b = 140\,\mathrm{mm} \qquad d = 160\,\mathrm{mm} \qquad \beta = 45{}^{\circ} \qquad b_2 = 140\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad a_v = 250\,\mathrm{mm} \qquad t_v = 40\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $-45.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression à l’embrèvement | GZT | $R_{S,d} = 52.6\,\mathrm{kN}$ | $F_{Ed} = 45.0\,\mathrm{kN}$ | $1.17$ |
| Membrure à l’embrèvement | GZT | $R_{a,d} = 76.0\,\mathrm{kN}$ | $F_{Ed} = 45.0\,\mathrm{kN}$ | $1.69$ |

### Colonne encastrée

**Données de l’assemblage**

$$
h_p = 400\,\mathrm{mm} \qquad b_p = 300\,\mathrm{mm} \qquad t = 30\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad n_A = 2 \qquad e_A = 50\,\mathrm{mm} \qquad l_v = 900\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | M sous la plaque d’assise [kNm] | C à l’aile [kN] | T des tiges d’ancrage [kN] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $-300.0$ | $30.0$ | $40.00$ | $350.5$ | $50.5$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression sous l’aile | GZT | $C_{Rd} = 906.9\,\mathrm{kN}$ | $C_{Ed} = 350.5\,\mathrm{kN}$ | $2.59$ |
| Tiges d’ancrage en traction | GZT | $l_v = 900\,\mathrm{mm}$ | $l_{sd} = 808\,\mathrm{mm}$ | $1.11$ |
| Flexion de la plaque d’assise | GZT | $M_{p,Rd} = 15.21\,\mathrm{kNm}$ | $M_{p,Ed} = 2.53\,\mathrm{kNm}$ | $6.02$ |
| Effort tranchant au pied | GZT | $V_{Rd} = 60.0\,\mathrm{kN}$ | $V_{Ed} = 30.0\,\mathrm{kN}$ | $2.00$ |
| Soudures d’angle au pied | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{f,Ed} = 870\,\mathrm{N}/\mathrm{mm}$ | $1.69$ |

### Paroi sur fondation

**Données de l’assemblage**

$$
b = 1000\,\mathrm{mm} \qquad d = 250\,\mathrm{mm} \qquad H = 500\,\mathrm{mm} \qquad \varnothing = 12\,\mathrm{mm} \qquad s = 150\,\mathrm{mm} \qquad l_u = 300\,\mathrm{mm} \qquad l_o = 650\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: |
| GZT | $-150.0$ | $60.0$ | $35.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Effort normal et moment dans le joint | GZT | $M_{Rd} = 65.1\,\mathrm{kNm}$ | $M_{Ed} = 35.0\,\mathrm{kNm}$ | $1.86$ |
| Cisaillement dans le joint | GZT | $V_{Rd} = 356.8\,\mathrm{kN}$ | $V_{Ed} = 60.0\,\mathrm{kN}$ | $5.95$ |
| Longueur des barres | GZT | $l_o = 650\,\mathrm{mm}$ | $l_{sd} = 522\,\mathrm{mm}$ | $1.24$ |

### Colonne en bois sur béton

**Données de l’assemblage**

$$
b = 140\,\mathrm{mm} \qquad h = 140\,\mathrm{mm} \qquad b_p = 180\,\mathrm{mm} \qquad h_p = 180\,\mathrm{mm} \qquad t = 15\,\mathrm{mm} \qquad t_m = 20\,\mathrm{mm} \qquad V_{R,d} = 12\,\mathrm{kN} \qquad Z_{R,d} = 20\,\mathrm{kN}
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| GZT | $-120.0$ | $5.0$ |
| Soulèvement par le vent | $8.0$ | $6.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression dans le bois | GZT | $R_{H,d} = 227.4\,\mathrm{kN}$ | $P_{Ed} = 120.0\,\mathrm{kN}$ | $1.89$ |
| Compression sur mortier et béton | GZT | $R_{B,d} = 601.5\,\mathrm{kN}$ | $P_{Ed} = 120.0\,\mathrm{kN}$ | $5.01$ |
| Effort tranchant et soulèvement au bois | Soulèvement par le vent | $1 = 1$ | $n = 0.90$ | $1.11$ |

### Poutre rigidement assemblée à la colonne

**Données de l’assemblage**

$$
a_f = 6\,\mathrm{mm} \qquad a_w = 4\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | Force dans l’aile [kN] | Cisaillement dans le panneau d’âme [kN] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $80.0$ | $0.0$ | $-60.0$ | $131.3$ | $207.4$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Flexion dans le nœud | GZT | $M_{Rd} = 91.3\,\mathrm{kNm}$ | $M_{Ed} = 60.0\,\mathrm{kNm}$ | $1.52$ |
| Panneau d’âme de la colonne | GZT | $V_{Rd} = 353.0\,\mathrm{kN}$ | $V_{Kn,Ed} = 207.4\,\mathrm{kN}$ | $1.70$ |
| Soudure d’angle sur l’aile | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $q_{f,Ed} = 747\,\mathrm{N}/\mathrm{mm}$ | $1.97$ |
| Soudure d’angle sur l’âme | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 863\,\mathrm{N}/\mathrm{mm}$ | $1.14$ |

> **Remarque:** Le panneau d’âme et l’âme de la colonne sont tous deux sollicités à plus de la moitié. Leur influence mutuelle au même endroit n’est pas calculée : des raidisseurs ou une doublure d’âme donnent de la marge.

### Poutre assemblée bout à bout avec des couvre-joints

**Données de l’assemblage**

$$
t_L = 12\,\mathrm{mm} \qquad b_L = 150\,\mathrm{mm} \qquad t_S = 8\,\mathrm{mm} \qquad w = 90\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad p_z = 70\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad g = 10\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | Traction dans l’aile [kN] | Compression dans l’aile [kN] | M dans les boulons sur l’âme [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT | $60.0$ | $0.0$ | $70.0$ | $203.2$ | $203.2$ | $15.7$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cisaillement des boulons | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 33.9\,\mathrm{kN}$ | $2.78$ |
| Pression latérale | GZT | $1 = 1$ | $\eta_w = 0.537$ | $1.86$ |
| Rupture à travers les trous | GZT | $M_{Rd,net} = 35.74\,\mathrm{kNm}$ | $M_{Ed} = 15.70\,\mathrm{kNm}$ | $2.28$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 91.7\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.69$ |
| Traction dans l’aile au joint | GZT | $N_{f,net,Rd} = 416.5\,\mathrm{kN}$ | $F_{f,Ed} = 232.0\,\mathrm{kN}$ | $1.80$ |
| Compression dans les couvre-joints | GZT | $\sigma_{L,Rd} = 314.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{L,Ed} = 112.9\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.78$ |

### Colonne assemblée bout à bout par contact

**Données de l’assemblage**

$$
t_L = 12\,\mathrm{mm} \qquad b_L = 200\,\mathrm{mm} \qquad t_S = 8\,\mathrm{mm} \qquad w = 110\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad p_z = 50\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $N_{Ed}\ [\mathrm{kN}]$ | Compression par contact [kN] | V dans les couvre-joints [kN] | $M_{Ed}\ [\mathrm{kNm}]$ | Traction dans l’aile [kN] | Compression dans l’aile [kN] | M dans les boulons sur l’âme [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT | $-800.0$ | $800.0$ | $20.0$ | $25.0$ | $126.1$ | $126.1$ | $3.1$ |
| Soulèvement par le vent | $60.0$ | $0.0$ | $20.0$ | $15.0$ | $99.6$ | $51.7$ | $2.4$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cisaillement des boulons | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 23.0\,\mathrm{kN}$ | $4.10$ |
| Pression latérale | GZT | $1 = 1$ | $\eta_w = 0.213$ | $4.69$ |
| Rupture à travers les trous | GZT | $M_{Rd,net} = 13.90\,\mathrm{kNm}$ | $M_{Ed} = 3.07\,\mathrm{kNm}$ | $4.52$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 53.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $6.38$ |
| Traction dans l’aile au joint | GZT | $N_{f,net,Rd} = 859.2\,\mathrm{kN}$ | $F_{f,Ed} = 142.2\,\mathrm{kN}$ | $6.04$ |
| Compression dans les couvre-joints | GZT | $\sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{L,Ed} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $6.10$ |
| Contact au joint | GZT | $N_{K,Rd} = 2639.9\,\mathrm{kN}$ | $N_{Ed} = 800.0\,\mathrm{kN}$ | $3.30$ |

### Poutre secondaire avec vis inclinées

**Données de l’assemblage**

$$
b = 140\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 240\,\mathrm{mm} \qquad \alpha = 45{}^{\circ} \qquad l_1 = 120\,\mathrm{mm} \qquad l_2 = 120\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | Traction par vis [kN] | Compression par vis [kN] |
| :--- | ---: | ---: |
| GZT | $4.24$ | $4.24$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |
| Filetage dans le bois | GZT | $R_{ax,1,d} = 6.21\,\mathrm{kN}$ | $F_{ax,Ed} = 4.24\,\mathrm{kN}$ | $1.46$ |
| Traction et flambage des vis | GZT | $R_{k,d} = 7.0\,\mathrm{kN}$ | $F_{ax,c,Ed} = 4.24\,\mathrm{kN}$ | $1.65$ |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : L’assemblage s’étend sur 71 % de la hauteur : dès 70 %, aucun renforcement n’est nécessaire.

### Barre tendue avec tôles perforées

**Données de l’assemblage**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 5 \qquad n_2 = 4 \qquad a_1 = 40\,\mathrm{mm} \qquad a_2 = 20\,\mathrm{mm} \qquad a_3 = 60\,\mathrm{mm} \qquad t = 2\,\mathrm{mm} \qquad l = 50\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les tiges [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $30.0$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Clous dans le bois | GZT | $R_d = 2.96\,\mathrm{kN}$ | $F_{Ed} = 1.50\,\mathrm{kN}$ | $1.97$ |
| Bois dans l’assemblage | GZT | $R_{v,d} = 40.5\,\mathrm{kN}$ | $N_{Ed} = 30.0\,\mathrm{kN}$ | $1.35$ |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |
| Pression latérale | GZT | $F_{b,Rd,p,x} = 5.5\,\mathrm{kN}$ | $F_{x,Ed} = 0.75\,\mathrm{kN}$ | $7.40$ |
| Rupture à travers les trous | GZT | $N_{Rd,net} = 55.1\,\mathrm{kN}$ | $N_{Ed} = 15.0\,\mathrm{kN}$ | $3.67$ |
| Contrainte dans la tôle | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 100.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.38$ |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : Pas d’action → pas de vérification.

### Barre tendue avec couvre-joints cloués

**Données de l’assemblage**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 6 \qquad n_2 = 4 \qquad a_1 = 40\,\mathrm{mm} \qquad a_2 = 20\,\mathrm{mm} \qquad a_3 = 60\,\mathrm{mm} \qquad t_L = 40\,\mathrm{mm} \qquad l = 100\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M dans les tiges [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $30.0$ | $0.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Clous dans le bois | GZT | $R_d = 1.69\,\mathrm{kN}$ | $F_{Ed} = 1.25\,\mathrm{kN}$ | $1.35$ |
| Bois dans l’assemblage | GZT | $R_{v,d} = 24.1\,\mathrm{kN}$ | $N_{Ed} = 15.0\,\mathrm{kN}$ | $1.61$ |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : Pas d’action → pas de vérification.

### Poutre secondaire dans un sabot de charpente

**Données de l’assemblage**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 240\,\mathrm{mm} \qquad h_S = 150\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | Traction sur le sabot [kN] |
| :--- | ---: | ---: |
| GZT | $8.0$ | $0.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Ferrure selon fiche technique | GZT | $R_{ab,d} = 11.76\,\mathrm{kN}$ | $V_{Ed} = 8.0\,\mathrm{kN}$ | $1.47$ |
| Traction perpendiculaire au fil dans le bois | GZT | – | – | – |
| Compression entre les bois | GZT | – | – | – |

> **Remarque:** Traction perpendiculaire au fil dans le bois – GZT : L’assemblage s’étend sur 71 % de la hauteur : dès 70 %, aucun renforcement n’est nécessaire.

> **Remarque:** Compression entre les bois – GZT : Pas d’action → pas de vérification.

### Poutre avec deux équerres

**Données de l’assemblage**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 200\,\mathrm{mm} \qquad z_o = 80\,\mathrm{mm}
$$

**Ce qui agit où**

| Combinaison | $V_{Ed}\ [\mathrm{kN}]$ | En long sur les équerres [kN] |
| :--- | ---: | ---: |
| Pleine charge | $12.0$ | $0.0$ |
| Soulèvement par le vent | $-4.0$ | $1.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Ferrure selon fiche technique | Soulèvement par le vent | $1 = 1$ | $n = 0.78$ | $1.28$ |
| Traction perpendiculaire au fil dans le bois | Soulèvement par le vent | $R_{90,d} = 5.0\,\mathrm{kN}$ | $F_{t,90,Ed} = 3.14\,\mathrm{kN}$ | $1.59$ |
| Compression entre les bois | Pleine charge | $R_{c,90,d} = 26.6\,\mathrm{kN}$ | $N_{K,Ed} = 12.0\,\mathrm{kN}$ | $2.22$ |

### Poutre sur la paroi

**Données de l’assemblage**

$$
l_p = 150\,\mathrm{mm} \qquad b_p = 200\,\mathrm{mm} \qquad t = 20\,\mathrm{mm} \qquad t_m = 20\,\mathrm{mm} \qquad a_R = 40\,\mathrm{mm} \qquad \mu = 0.2
$$

**Ce qui agit où**

| Combinaison | $A_{Ed}\ [\mathrm{kN}]$ | $H_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| GZT | $100.0$ | $5.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Pression sous la plaque d’appui | GZT | $R_{P,Rd} = 220.7\,\mathrm{kN}$ | $A_{Ed} = 100.0\,\mathrm{kN}$ | $2.21$ |
| Âme au-dessus de l’appui | GZT | $F_{D,Rd} = 376.7\,\mathrm{kN}$ | $A_{Ed} = 100.0\,\mathrm{kN}$ | $3.77$ |
| Force le long de la poutre | GZT | $H_{Rd} = 20.0\,\mathrm{kN}$ | $H_{Ed} = 5.0\,\mathrm{kN}$ | $4.00$ |

### Fundament Stütze

**Données de la fondation**

$$
\begin{aligned} & \varphi_{eff} = 27.51{}^{\circ} \qquad c_{eff} = 0\,\mathrm{kPa} \qquad \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 12\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad t = 1.2\,\mathrm{m} \qquad t_1 = 5\,\mathrm{m} \end{aligned}
$$

**Facteurs de capacité portante**

| Cohésion |  | Surcharge latérale |  | Poids de la masse glissante |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $24.86$ | $N_{q}$ | $13.95$ | $N_{\gamma}$ | $12.14$ |
| $s_{c}$ | $1.45$ | $s_{q}$ | $1.42$ | $s_{\gamma}$ | $0.68$ |
| $d_{c}$ | $1.22$ | $d_{q}$ | $1.16$ | $d_{\gamma}$ | $1.00$ |
| $i_{c}$ | $0.76$ | $i_{q}$ | $0.77$ | $i_{\gamma}$ | $0.70$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Rupture du sol de fondation | Tragsicherheit | $N_{Rd} = 2369.8\,\mathrm{kN}$ | $N_{Ed} = 1500.0\,\mathrm{kN}$ | $1.58$ |
| Glissement | Tragsicherheit | $T_{Rd} = 650.9\,\mathrm{kN}$ | $T_{Ed} = 150.0\,\mathrm{kN}$ | $4.34$ |
| Basculement de la fondation | Tragsicherheit | – | – | – |

> **Remarque:** Basculement de la fondation – Tragsicherheit : Sans moment, la charge est centrée → pas de vérification.

### Fundament Stütze

**Données de la fondation**

$$
B = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad q_W = 24\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 196\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{rigide, point K}
$$

**Couches**

| Couche | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravier sableux | $0.00 – 2.00$ | $60.0$ | $180.0$ | $0.1$ | $3.4$ | $3.5$ |
| Limon argileux | $2.00 – 5.00$ | $15.0$ | $45.0$ | $0.2$ | $5.7$ | $6.0$ |
| Moraine | $5.00 – 9.00$ | $100.0$ | $250.0$ | $0.0$ | $0.4$ | $0.4$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Tassement | rigide, point K | $s_{zul} = 25.0\,\mathrm{mm}$ | $s = 9.9\,\mathrm{mm}$ | $2.54$ |

### Pfahl Stütze

**Données du pieu**

$$
\begin{aligned} & \text{Pieu foré} \qquad D = 900\,\mathrm{mm} \qquad L = 12\,\mathrm{m} \qquad t_K = 1.5\,\mathrm{m} \qquad t_w = 3\,\mathrm{m} \\ & n = 12 \qquad \varnothing_l = 20\,\mathrm{mm} \qquad c = 75\,\mathrm{mm} \qquad \varnothing_w = 10\,\mathrm{mm} \qquad s_w = 150\,\mathrm{mm} \qquad \eta_i = 0.8 \qquad \text{Calcul} \qquad \eta_a = 0.7 \end{aligned}
$$

**Résistances**

| Résistance |  | $\text{Compression}\ [\mathrm{kN}]$ | $\text{Traction}\ [\mathrm{kN}]$ |
| :--- | :--- | ---: | ---: |
| Fût | $R_{s,k}$ | $1100$ | $1100$ |
| Pied | $R_{b,k}$ | $3168$ | – |
| Externe, caractéristique | $R_{a,k}$ | $4268$ | $1100$ |
| Externe, valeur de dimensionnement | $R_{a,d}$ | $2298$ | $481$ |
| Section | $R_{mat,d}$ | $14156$ | $1639$ |
| Interne, valeur de dimensionnement | $R_{i,d}$ | $11325$ | $1311$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Résistance externe du pieu | Tragsicherheit | $R_{a,d} = 2298\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $1.15$ |
| Résistance interne du pieu | Tragsicherheit | $R_{i,d} = 11325\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $5.66$ |
| Résistance externe transversale du pieu | Tragsicherheit | $R_{tr,d} = 330.0\,\mathrm{kN}$ | $H_{Ed} = 100.0\,\mathrm{kN}$ | $3.30$ |
| Réaction du sol sur le pieu | Tragsicherheit | $p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}$ | $q_d = 68\,\mathrm{kN}/\mathrm{m}$ | $2.02$ |
| Flexion dans le pieu | Tragsicherheit | $M_{Rd} = 904.0\,\mathrm{kNm}$ | $\left\vert M\right\vert  = 132.2\,\mathrm{kNm}$ | $6.84$ |
| Effort tranchant dans le pieu | Tragsicherheit | $V_{Rd} = 268.7\,\mathrm{kN}$ | $\left\vert V\right\vert  = 100.0\,\mathrm{kN}$ | $2.69$ |

**Indicateurs**

| Indicateur | Symbole | Valeur |
| :--- | :--- | ---: |
| Ressort axial en compression | $k_v$ | $1095\,\mathrm{MN}/\mathrm{m}$ |
| Ressort axial en traction | $k_{v,Z}$ | $936\,\mathrm{MN}/\mathrm{m}$ |
| Ressort transversal, tête libre de tourner | $k_h$ | $66.26\,\mathrm{MN}/\mathrm{m}$ |
| Ressort transversal, tête encastrée | $K_{HH}$ | $149.93\,\mathrm{MN}/\mathrm{m}$ |
| Couplage en tête | $K_{HM}$ | $-249.35\,\mathrm{MN}$ |
| Ressort rotationnel, tête non déplacée | $K_{MM}$ | $743.14\,\mathrm{MNm}/\mathrm{rad}$ |

### Paroi de cave

**Indicateurs**

| Indicateur | Symbole | Valeur |
| :--- | :--- | ---: |
| Pression des terres, horizontale | $E_{h,d}$ | $72.5\,\mathrm{kN}/\mathrm{m}$ |
| Pression des terres, verticale | $E_{v,d}$ | $0\,\mathrm{kN}/\mathrm{m}$ |
| Pression de l’eau, horizontale | $W_{h,d}$ | $8.6\,\mathrm{kN}/\mathrm{m}$ |

### Mur de soutènement

**Indicateurs**

| Indicateur | Symbole | Valeur |
| :--- | :--- | ---: |
| Butée, horizontale | $R_{h,d}$ | $164.5\,\mathrm{kN}/\mathrm{m}$ |
| Butée, verticale | $R_{v,d}$ | $-53.4\,\mathrm{kN}/\mathrm{m}$ |

### Mur en L

**Données du mur de soutènement**

$$
H = 4\,\mathrm{m} \qquad l_V = 0.7\,\mathrm{m} \qquad d_u = 0.3\,\mathrm{m} \qquad l_H = 2.1\,\mathrm{m} \qquad h_F = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Forces et pression à la base de la fondation**

| Coefficients | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Poids défavorable, γ\_G,sup | $337$ | $79$ | $41$ | $0.12$ | $134$ | $83$ |
| Poids favorable, γ\_G,inf | $226$ | $79$ | $74$ | $0.33$ | $119$ | $27$ |
| Basculement, type 1 | $204$ | $79$ | $79$ | $0.39$ | $115$ | $16$ |
| Service, pour le noyau central | $226$ | $77$ | $67$ | $0.30$ | $115$ | $31$ |
| Service, pour le tassement | $247$ | $77$ | $56$ | $0.23$ | $115$ | $44$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Basculement du mur | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |
| Résultante dans le noyau central | – | $e_K = 0.517\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.296\,\mathrm{m}$ | $1.74$ |
| Flexion | Paroi | $M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}$ | $M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}$ | $1.44$ |
| Effort tranchant | Paroi | $v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}$ | $2.31$ |
| Hauteur de la zone comprimée | Paroi | $\left(x/d\right)_{max} = 0.350$ | $\left(x/d\right) = 0.173$ | $2.03$ |
| Rupture fragile | Semelle à l’avant | $M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}$ | $M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m}$ | $2.04$ |
| Armature minimale contre la fissuration | Semelle en bas | $n_s = 513.1\,\mathrm{kN}/\mathrm{m}$ | $n_r = 483.3\,\mathrm{kN}/\mathrm{m}$ | $1.06$ |
| Rupture du sol de fondation | Poids favorable, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Glissement | Poids favorable, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Tassement | souple, centre | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

> **Remarque:** La semelle n’est pas rigide vis-à-vis du sol, K \< 0.1 (chap. 11.3) : la pression n’est pas linéaire, et le tassement se calcule comme souple, sous le milieu.

> **Remarque:** Ne sont pas calculés la pression due au compactage derrière la paroi (SIA 267:2013, 12.4.3.6), ni l’angle : comment les barres de la paroi sont ancrées dans la semelle.

> **Remarque:** Cette app ne contrôle pas si toute la pente glisse avec le mur : c’est l’app « Talus » qui le calcule.

### Mur en L

**Données de la fondation**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 3.1\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Semelle filante, par mètre} \end{aligned}
$$

**Facteurs de capacité portante**

| Cohésion |  | Surcharge latérale |  | Poids de la masse glissante |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.13$ | $d_{q}$ | $1.09$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.53$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.55$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.43$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.38$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.41$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.27$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Rupture du sol de fondation | Poids favorable, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Glissement | Poids favorable, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Basculement du mur | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |

### Mur en L

**Données de la fondation**

$$
B = 3.1\,\mathrm{m} \qquad \text{Semelle filante} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{souple, centre}
$$

**Couches**

| Couche | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.3$ | $2.0$ | $2.3$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Tassement | souple, centre | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

### Mur-poids

**Données du mur de soutènement**

$$
H = 3\,\mathrm{m} \qquad d_o = 0.5\,\mathrm{m} \qquad a_V = 1.1\,\mathrm{m} \qquad a_H = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Forces et pression à la base de la fondation**

| Coefficients | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Poids défavorable, γ\_G,sup | $151$ | $43$ | $20$ | $0.14$ | $106$ | $45$ |
| Poids favorable, γ\_G,inf | $118$ | $43$ | $24$ | $0.20$ | $95$ | $24$ |
| Basculement, type 1 | $109$ | $43$ | $25$ | $0.23$ | $91$ | $18$ |
| Service, pour le noyau central | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |
| Service, pour le tassement | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Basculement du mur | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |
| Résultante dans le noyau central | – | $e_K = 0.333\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $1.11$ |
| Compression excentrée dans le mur | – | $e_{Rd} = 0.997\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.418\,\mathrm{m}$ | $2.38$ |
| Joint ouvert dans le mur | – | $e_{max} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $2.22$ |
| Cisaillement dans le mur | – | $V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}$ | $6.96$ |
| Rupture du sol de fondation | Poids favorable, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Glissement | Poids favorable, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Tassement | rigide, point K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

> **Remarque:** Sans armature, rien ne répartit les fissures dues au retrait et à la température : des joints de dilatation en travers du mur aident (SIA 262:2025, 5.4.1).

> **Remarque:** N’est pas calculée la pression due au compactage derrière le mur (SIA 267:2013, 12.4.3.6).

> **Remarque:** Cette app ne contrôle pas si toute la pente glisse avec le mur : c’est l’app « Talus » qui le calcule.

### Mur-poids

**Données de la fondation**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Semelle filante, par mètre} \end{aligned}
$$

**Facteurs de capacité portante**

| Cohésion |  | Surcharge latérale |  | Poids de la masse glissante |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.19$ | $d_{q}$ | $1.13$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.46$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.49$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.36$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.37$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.40$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.26$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Rupture du sol de fondation | Poids favorable, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Glissement | Poids favorable, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Basculement du mur | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |

### Mur-poids

**Données de la fondation**

$$
B = 2\,\mathrm{m} \qquad \text{Semelle filante} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{rigide, point K}
$$

**Couches**

| Couche | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.2$ | $0.8$ | $1.0$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Tassement | rigide, point K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

### Wohnhaus

**Données du bâtiment**

$$
\begin{aligned} & \text{Zone Z1b, classe de sol de fondation C, classe d’ouvrage I} \\ & a_{gd} = 0.8\ \mathrm{m/s^2} \qquad \gamma_f = 1.0 \qquad q_x = 1.5 \qquad q_y = 1.5 \end{aligned}
$$

**Forces de remplacement**

| Direction | $T_1\ [\mathrm{s}]$ | $S_d$ | $F_d\ [\mathrm{kN}]$ | $M_0\ [\mathrm{kNm}]$ | $F_d(q = 1)\ [\mathrm{kN}]$ | $M_0(q = 1)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| x | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |
| y | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |

| Vérification | Désignation | Résistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Méthode des forces de remplacement | Direction x | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,x} = 0.356\,\mathrm{s}$ | $4.50$ |
| Méthode des forces de remplacement | Direction y | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,y} = 0.356\,\mathrm{s}$ | $4.50$ |

Toutes les vérifications effectuées sont satisfaites.

## Valeurs

| Désignation | Symbole | Valeur | Unité | Origine |
| :--- | :--- | ---: | :--- | :--- |
| Aire de la section, Stütze 300×300 | $A_{\text{Q1}}$ | $90000$ | mm² | calculé |
| Moment d’inertie autour de y, Stütze 300×300 | $I_{y,\text{Q1}}$ | $675$ | ·10⁶ mm⁴ | calculé |
| Rigidité axiale, Stütze 300×300, C30/37 | $EA_{\text{Q1}}$ | $3026$ | MN | calculé |
| Rigidité à la flexion, Stütze 300×300, C30/37 | $EI_{\text{Q1}}$ | $22693$ | kNm² | calculé |
| Poids propre par mètre, Stütze 300×300, C30/37 | $g_{k,\text{Q1}}$ | $2.25$ | kN/m | calculé |
| Largeur, Stütze 300×300 | $b_{\text{Q1}}$ | $300$ | mm | Valeur par défaut |
| Hauteur, Stütze 300×300 | $h_{\text{Q1}}$ | $300$ | mm | Valeur par défaut |
| Aire de la section, Unterzug | $A_{\text{Q2}}$ | $180000$ | mm² | calculé |
| Moment d’inertie, Unterzug | $I_{\text{Q2}}$ | $5400$ | ·10⁶ mm⁴ | calculé |
| Rigidité axiale, Unterzug, C30/37 | $EA_{\text{Q2}}$ | $6052$ | MN | calculé |
| Rigidité à la flexion, Unterzug, C30/37 | $EI_{\text{Q2}}$ | $181547$ | kNm² | calculé |
| Poids propre par mètre, Unterzug, C30/37 | $g_{k,\text{Q2}}$ | $4.5$ | kN/m | calculé |
| Accélération de la pesanteur | $g$ | $10$ | m/s² | Valeur par défaut |
| Aire de la section, HEA 300 | $A$ | $112.53$ | cm² | calculé |
| Moment d’inertie autour de y, HEA 300 | $I_y$ | $18263.48$ | cm⁴ | calculé |
| Rigidité axiale, HEA 300, S355 | $EA$ | $2363$ | MN | calculé |
| Rigidité à la flexion, HEA 300, S355 | $EI$ | $38353$ | kNm² | calculé |
| Poids propre par mètre, HEA 300, S355 | $g_k$ | $0.88$ | kN/m | calculé |
| Largeur, HEA 300 | $b$ | $300$ | mm | Valeur par défaut |
| Hauteur, HEA 300 | $h$ | $290$ | mm | Valeur par défaut |
| Rayon de congé, HEA 300 | $r$ | $27$ | mm | Valeur par défaut |
| Épaisseur de l’aile, HEA 300 | $t_f$ | $14$ | mm | Valeur par défaut |
| Épaisseur de l’âme, HEA 300 | $t_w$ | $8.5$ | mm | Valeur par défaut |
| Accélération de la pesanteur | $g$ | $10$ | m/s² | Valeur par défaut |
| Aire de la section, HEA 200 | $A_{\text{Q1}}$ | $53.83$ | cm² | calculé |
| Moment d’inertie autour de y, HEA 200 | $I_{y,\text{Q1}}$ | $3692.15$ | cm⁴ | calculé |
| Rigidité axiale, HEA 200, S355 | $EA_{\text{Q1}}$ | $1130$ | MN | calculé |
| Rigidité à la flexion, HEA 200, S355 | $EI_{\text{Q1}}$ | $7754$ | kNm² | calculé |
| Poids propre par mètre, HEA 200, S355 | $g_{k,\text{Q1}}$ | $0.42$ | kN/m | calculé |
| Largeur, HEA 200 | $b_{\text{Q1}}$ | $200$ | mm | Valeur par défaut |
| Hauteur, HEA 200 | $h_{\text{Q1}}$ | $190$ | mm | Valeur par défaut |
| Rayon de congé, HEA 200 | $r_{\text{Q1}}$ | $18$ | mm | Valeur par défaut |
| Épaisseur de l’aile, HEA 200 | $t_{f,\text{Q1}}$ | $10$ | mm | Valeur par défaut |
| Épaisseur de l’âme, HEA 200 | $t_{w,\text{Q1}}$ | $6.5$ | mm | Valeur par défaut |
| Aire de la section, IPE 300 | $A_{\text{Q2}}$ | $53.81$ | cm² | calculé |
| Moment d’inertie autour de y, IPE 300 | $I_{y,\text{Q2}}$ | $8356.1$ | cm⁴ | calculé |
| Rigidité axiale, IPE 300, S355 | $EA_{\text{Q2}}$ | $1130$ | MN | calculé |
| Rigidité à la flexion, IPE 300, S355 | $EI_{\text{Q2}}$ | $17548$ | kNm² | calculé |
| Poids propre par mètre, IPE 300, S355 | $g_{k,\text{Q2}}$ | $0.42$ | kN/m | calculé |
| Largeur, IPE 300 | $b_{\text{Q2}}$ | $150$ | mm | Valeur par défaut |
| Hauteur, IPE 300 | $h_{\text{Q2}}$ | $300$ | mm | Valeur par défaut |
| Rayon de congé, IPE 300 | $r_{\text{Q2}}$ | $15$ | mm | Valeur par défaut |
| Épaisseur de l’aile, IPE 300 | $t_{f,\text{Q2}}$ | $10.7$ | mm | Valeur par défaut |
| Épaisseur de l’âme, IPE 300 | $t_{w,\text{Q2}}$ | $7.1$ | mm | Valeur par défaut |
| Accélération de la pesanteur | $g$ | $10$ | m/s² | Valeur par défaut |
| Module d’élasticité de l’acier de construction | $E_a$ | $210000$ | N/mm² | Valeur par défaut |
| Résistance à la traction | $f_u$ | $510$ | N/mm² | Valeur par défaut |
| Limite d’élasticité | $f_y$ | $355$ | N/mm² | Valeur par défaut |
| Valeur de dimensionnement de la limite d’élasticité | $f_{yd}$ | $338$ | N/mm² | calculé |
| Coefficient de résistance pour les vérifications de résistance et de stabilité | $\gamma_{M1}$ | $1.05$ |  | Valeur par défaut |
| Coefficient de résistance pour moyens d’assemblage et section nette | $\gamma_{M2}$ | $1.25$ |  | Valeur par défaut |
| Masse volumique de l’acier de construction | $\rho_a$ | $7850$ | kg/m³ | Valeur par défaut |
| Contrainte de cisaillement à la limite d’élasticité | $\tau_y$ | $205$ | N/mm² | Valeur par défaut |
| Valeur de dimensionnement du module d’élasticité | $E_{cd}$ | $28016$ | N/mm² | calculé |
| Valeur moyenne du module d’élasticité | $E_{cm}$ | $33620$ | N/mm² | calculé |
| Déformation spécifique à la fin de la branche ascendante | $\varepsilon_{c1d}$ | $2$ | ‰ | Valeur par défaut |
| Déformation spécifique ultime du béton | $\varepsilon_{c2d}$ | $3.5$ | ‰ | Valeur par défaut |
| Coefficient tenant compte de la réduction de la résistance | $\eta_{fc}$ | $1$ |  | calculé |
| Coefficient pour la durée de l’action | $\eta_t$ | $1$ |  | Valeur par défaut |
| Valeur de dimensionnement de la résistance à la compression du béton | $f_{cd}$ | $20$ | N/mm² | calculé |
| Valeur caractéristique de la résistance à la compression sur cylindre | $f_{ck}$ | $30$ | N/mm² | Valeur par défaut |
| Valeur moyenne de la résistance à la compression sur cylindre | $f_{cm}$ | $38$ | N/mm² | calculé |
| Valeur moyenne de la résistance à la traction | $f_{ctm}$ | $2.9$ | N/mm² | Valeur par défaut |
| Facteur partiel pour le béton | $\gamma_c$ | $1.5$ |  | Valeur par défaut |
| Facteur partiel pour le module d’élasticité, éléments comprimés avec effets du second ordre | $\gamma_{cE}$ | $1.2$ |  | Valeur par défaut |
| Coefficient du module d’élasticité selon le granulat | $k_E$ | $10000$ |  | Valeur par défaut |
| Masse volumique du béton, non armé | $\rho_c$ | $2400$ | kg/m³ | Valeur par défaut |
| Masse volumique du béton armé | $\rho_{sb}$ | $2500$ | kg/m³ | Valeur par défaut |
| Valeur de dimensionnement de la contrainte limite de cisaillement | $\tau_{cd}$ | $1.1$ | N/mm² | calculé |
| Module d’élasticité de l’acier d’armature | $E_s$ | $200000$ | N/mm² | Valeur par défaut |
| Valeur de dimensionnement de la déformation spécifique sous charge maximale | $\varepsilon_{ud}$ | $4.5$ | % | Valeur par défaut |
| Valeur de dimensionnement de la limite d’écoulement | $f_{yd}$ | $435$ | N/mm² | calculé |
| Valeur de dimensionnement de la limite d’écoulement en compression | $f_{yd}^{-}$ | $435$ | N/mm² | calculé |
| Valeur caractéristique de la limite d’écoulement | $f_{yk}$ | $500$ | N/mm² | Valeur par défaut |
| Valeur caractéristique de la limite d’écoulement en compression | $f_{yk}^{-}$ | $500$ | N/mm² | Valeur par défaut |
| Facteur partiel pour l’acier d’armature | $\gamma_s$ | $1.15$ |  | Valeur par défaut |
| Module de rigidité, caractéristique | $E_{s,k,\text{Auffüllung}}$ | $10$ | MN/m² | Valeur par défaut |
| Cohésion, caractéristique | $c'_{k,\text{Auffüllung}}$ | $0$ | kPa | Valeur par défaut |
| Charge volumique au-dessus de l’eau souterraine, humide | $\gamma_{\text{Auffüllung}}$ | $19$ | kN/m³ | Valeur par défaut |
| Charge volumique sous l’eau souterraine, saturée | $\gamma_{g,\text{Auffüllung}}$ | $20$ | kN/m³ | Valeur par défaut |
| Angle de frottement interne, caractéristique | $\varphi'_{k,\text{Auffüllung}}$ | $30$ | ° | Valeur par défaut |
| Module de rigidité, caractéristique | $E_{s,k,\text{Kies, sandig}}$ | $60$ | MN/m² | Valeur par défaut |
| Module de compressibilité, premier chargement | $M_{E,\text{Kies, sandig}}$ | $60$ | MN/m² | Valeur par défaut |
| Module de compressibilité, rechargement | $M'_{E,\text{Kies, sandig}}$ | $180$ | MN/m² | Valeur par défaut |
| Cohésion, caractéristique | $c'_{k,\text{Kies, sandig}}$ | $0$ | kPa | Valeur par défaut |
| Charge volumique au-dessus de l’eau souterraine, humide | $\gamma_{\text{Kies, sandig}}$ | $21$ | kN/m³ | Valeur par défaut |
| Charge volumique sous l’eau souterraine, saturée | $\gamma_{g,\text{Kies, sandig}}$ | $22$ | kN/m³ | Valeur par défaut |
| Angle de frottement interne, caractéristique | $\varphi'_{k,\text{Kies, sandig}}$ | $32$ | ° | Valeur par défaut |
| Module de compressibilité, premier chargement | $M_{E,\text{Silt, tonig}}$ | $15$ | MN/m² | Valeur par défaut |
| Module de compressibilité, rechargement | $M'_{E,\text{Silt, tonig}}$ | $45$ | MN/m² | Valeur par défaut |
| Module de rigidité, caractéristique | $E_{s,k,\text{Moräne}}$ | $120$ | MN/m² | Valeur par défaut |
| Module de compressibilité, premier chargement | $M_{E,\text{Moräne}}$ | $100$ | MN/m² | Valeur par défaut |
| Module de compressibilité, rechargement | $M'_{E,\text{Moräne}}$ | $250$ | MN/m² | Valeur par défaut |
| Cohésion, caractéristique | $c'_{k,\text{Moräne}}$ | $5$ | kPa | Valeur par défaut |
| Charge volumique au-dessus de l’eau souterraine, humide | $\gamma_{\text{Moräne}}$ | $22$ | kN/m³ | Valeur par défaut |
| Charge volumique sous l’eau souterraine, saturée | $\gamma_{g,\text{Moräne}}$ | $23$ | kN/m³ | Valeur par défaut |
| Angle de frottement interne, caractéristique | $\varphi'_{k,\text{Moräne}}$ | $36$ | ° | Valeur par défaut |
| Charge permanente de l’étage | $G_{k,1}$ | $2500$ | kN | Valeur par défaut |
| Charge permanente de l’étage | $G_{k,2}$ | $2500$ | kN | Valeur par défaut |
| Charge permanente de l’étage | $G_{k,3}$ | $2500$ | kN | Valeur par défaut |
| Charge permanente de l’étage | $G_{k,4}$ | $2000$ | kN | Valeur par défaut |
| Charge utile de l’étage | $Q_{k,1}$ | $800$ | kN | Valeur par défaut |
| Charge utile de l’étage | $Q_{k,2}$ | $800$ | kN | Valeur par défaut |
| Charge utile de l’étage | $Q_{k,3}$ | $800$ | kN | Valeur par défaut |
| Charge utile de l’étage | $Q_{k,4}$ | $0$ | kN | Valeur par défaut |
| Part de la rigidité à la flexion non fissurée | $\eta_{EI,1}$ | $0.5$ |  | Valeur par défaut |
| Part de la rigidité à la flexion non fissurée | $\eta_{EI,2}$ | $0.5$ |  | Valeur par défaut |
| Part de la rigidité à la flexion non fissurée | $\eta_{EI,3}$ | $0.5$ |  | Valeur par défaut |
| Part de la rigidité à la flexion non fissurée | $\eta_{EI,4}$ | $0.5$ |  | Valeur par défaut |
| Hauteur de l’étage | $h_{1}$ | $3$ | m | Valeur par défaut |
| Hauteur de l’étage | $h_{2}$ | $3$ | m | Valeur par défaut |
| Hauteur de l’étage | $h_{3}$ | $3$ | m | Valeur par défaut |
| Hauteur de l’étage | $h_{4}$ | $3$ | m | Valeur par défaut |
| Moment d’inertie autour de y du noyau « Kern aus vier Wänden » | $I_y$ | $5.2214$ | m⁴ | calculé |
| Moment d’inertie autour de y de la partie 1 du noyau « Kern aus vier Wänden » | $I_{y,1}$ | $0.0065$ | m⁴ | calculé |
| Moment d’inertie autour de y de la partie 2 du noyau « Kern aus vier Wänden » | $I_{y,2}$ | $0.0065$ | m⁴ | calculé |
| Moment d’inertie autour de y de la partie 3 du noyau « Kern aus vier Wänden » | $I_{y,3}$ | $2.6042$ | m⁴ | calculé |
| Moment d’inertie autour de y de la partie 4 du noyau « Kern aus vier Wänden » | $I_{y,4}$ | $2.6042$ | m⁴ | calculé |
| Produit d’inertie du noyau « Kern aus vier Wänden » | $I_{yz}$ | $0$ | m⁴ | calculé |
| Moment d’inertie autour de z du noyau « Kern aus vier Wänden » | $I_z$ | $5.2214$ | m⁴ | calculé |
| Moment d’inertie autour de z de la partie 1 du noyau « Kern aus vier Wänden » | $I_{z,1}$ | $2.6042$ | m⁴ | calculé |
| Moment d’inertie autour de z de la partie 2 du noyau « Kern aus vier Wänden » | $I_{z,2}$ | $2.6042$ | m⁴ | calculé |
| Moment d’inertie autour de z de la partie 3 du noyau « Kern aus vier Wänden » | $I_{z,3}$ | $0.0065$ | m⁴ | calculé |
| Moment d’inertie autour de z de la partie 4 du noyau « Kern aus vier Wänden » | $I_{z,4}$ | $0.0065$ | m⁴ | calculé |
| Degré de conformité de la méthode des forces de remplacement en x | $\alpha_{eff,x}$ | $4.50$ |  | calculé |
| Degré de conformité de la méthode des forces de remplacement en y | $\alpha_{eff,y}$ | $4.50$ |  | calculé |
| Coefficient de la charge utile, quasi permanent | $\psi_{2,1}$ | $0.3$ |  | Valeur par défaut |
| Coefficient de la charge utile, quasi permanent | $\psi_{2,2}$ | $0.3$ |  | Valeur par défaut |
| Coefficient de la charge utile, quasi permanent | $\psi_{2,3}$ | $0.3$ |  | Valeur par défaut |
| Coefficient de la charge utile, quasi permanent | $\psi_{2,4}$ | $0.3$ |  | Valeur par défaut |
| Coefficient de comportement en x | $q_x$ | $1.5$ |  | Valeur par défaut |
| Coefficient de comportement en y | $q_y$ | $1.5$ |  | Valeur par défaut |
| Hauteur de la paroi | $H$ | $3$ | m | Valeur par défaut |
| Inclinaison de la paroi, comptée depuis la verticale | $\alpha$ | $0$ | ° | Valeur par défaut |
| Inclinaison du terrain derrière la paroi | $\beta$ | $0$ | ° | Valeur par défaut |
| Cohésion de Couche 1, caractéristique | $c'_{k,1}$ | $0$ | kPa | calculé |
| Cohésion de Couche 2, caractéristique | $c'_{k,2}$ | $0$ | kPa | calculé |
| Épaisseur de Couche 1 | $d_{1}$ | $1$ | m | Valeur par défaut |
| Épaisseur de Couche 2 | $d_{2}$ | $2.5$ | m | Valeur par défaut |
| Pression des terres, horizontale, valeur de dimensionnement | $E_{h,d}$ | $72.5$ | kN/m | calculé |
| Pression des terres, verticale, valeur de dimensionnement | $E_{v,d}$ | $0$ | kN/m | calculé |
| Pression de l’eau, horizontale, valeur de dimensionnement | $W_{h,d}$ | $8.6$ | kN/m | calculé |
| Charge volumique de Couche 1 au-dessus de l’eau souterraine | $\gamma_{1}$ | $19$ | kN/m³ | calculé |
| Charge volumique de Couche 2 au-dessus de l’eau souterraine | $\gamma_{2}$ | $21$ | kN/m³ | calculé |
| Coefficient de charge de la pression des terres due au sol et à la surcharge | $\gamma_{G,Q}$ | $1.35$ |  | Valeur par défaut |
| Coefficient de charge de la pression de l’eau | $\gamma_W$ | $1.2$ |  | Valeur par défaut |
| Charge volumique de Couche 1 sous l’eau souterraine | $\gamma_{g,1}$ | $20$ | kN/m³ | calculé |
| Charge volumique de Couche 2 sous l’eau souterraine | $\gamma_{g,2}$ | $22$ | kN/m³ | calculé |
| Charge volumique de l’eau souterraine | $\gamma_w$ | $10$ | kN/m³ | calculé |
| Angle de frottement interne de Couche 1, caractéristique | $\varphi'_{k,1}$ | $30$ | ° | calculé |
| Angle de frottement interne de Couche 2, caractéristique | $\varphi'_{k,2}$ | $32$ | ° | calculé |
| Surcharge permanente sur le terrain | $q_G$ | $0$ | kN/m² | Valeur par défaut |
| Surcharge variable sur le terrain | $q_Q$ | $10$ | kN/m² | Valeur par défaut |
| Profondeur du niveau de la nappe phréatique derrière la paroi | $t_w$ | $1.8$ | m | Valeur par défaut |
| Hauteur de la paroi | $H$ | $1.5$ | m | Valeur par défaut |
| Inclinaison de la paroi, comptée depuis la verticale | $\alpha$ | $0$ | ° | Valeur par défaut |
| Inclinaison du terrain derrière la paroi | $\beta$ | $0$ | ° | Valeur par défaut |
| Cohésion de Couche 1, caractéristique | $c'_{k,1}$ | $5$ | kPa | calculé |
| Épaisseur de Couche 1 | $d_{1}$ | $2$ | m | Valeur par défaut |
| Butée, horizontale, valeur de dimensionnement | $R_{h,d}$ | $164.5$ | kN/m | calculé |
| Butée, verticale, valeur de dimensionnement | $R_{v,d}$ | $-53.4$ | kN/m | calculé |
| Charge volumique de Couche 1 au-dessus de l’eau souterraine | $\gamma_{1}$ | $22$ | kN/m³ | calculé |
| Coefficient de résistance de la butée | $\gamma_M$ | $1.4$ |  | Valeur par défaut |
| Charge volumique de Couche 1 sous l’eau souterraine | $\gamma_{g,1}$ | $23$ | kN/m³ | calculé |
| Angle de frottement interne de Couche 1, caractéristique | $\varphi'_{k,1}$ | $36$ | ° | calculé |
| Surcharge permanente sur le terrain | $q_G$ | $0$ | kN/m² | Valeur par défaut |
| Surcharge variable sur le terrain | $q_Q$ | $0$ | kN/m² | Valeur par défaut |
| Accélération de la pesanteur | $g$ | $10$ | m/s² | Valeur par défaut |
| Charge volumique du liquide | $\gamma_{fl}$ | $10$ | kN/m³ | calculé |
| Masse volumique du liquide | $\rho_{fl}$ | $1000$ | kg/m³ | Valeur par défaut |
| Longueur de la fondation | $L$ | $2.5$ | m | Valeur par défaut |
| Inclinaison de la base de la fondation | $\alpha$ | $0$ | ° | Valeur par défaut |
| Largeur de la fondation | $b$ | $2$ | m | Valeur par défaut |
| Inclinaison du terrain | $\beta$ | $0$ | ° | Valeur par défaut |
| Cohésion, valeur de dimensionnement | $c_{eff}$ | $0$ | kPa | calculé |
| Cohésion, caractéristique | $c'_k$ | $0$ | kPa | calculé |
| Frottement à la base rapporté à l’angle de frottement interne, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Valeur par défaut |
| Charge volumique du sol, sans facteur partiel | $\gamma$ | $21$ | kN/m³ | calculé |
| Coefficient de résistance pour la rupture du sol de fondation et le glissement | $\gamma_R$ | $1.2$ |  | Valeur par défaut |
| Charge volumique du sol déjaugé | $\gamma'$ | $12$ | kN/m³ | calculé |
| Facteur partiel de la cohésion | $\gamma_c$ | $1.5$ |  | Valeur par défaut |
| Charge volumique du sol sous l’eau souterraine, saturé | $\gamma_g$ | $22$ | kN/m³ | calculé |
| Facteur partiel de l’angle de frottement interne | $\gamma_{\varphi}$ | $1.2$ |  | Valeur par défaut |
| Charge volumique de l’eau souterraine | $\gamma_w$ | $10$ | kN/m³ | calculé |
| Degré de conformité Glissement – Tragsicherheit | $\alpha_{eff,GL,\text{Tragsicherheit}}$ | $4.34$ |  | calculé |
| Degré de conformité Rupture du sol de fondation – Tragsicherheit | $\alpha_{eff,GB,\text{Tragsicherheit}}$ | $1.58$ |  | calculé |
| Angle de frottement interne, valeur de dimensionnement | $\varphi_{eff}$ | $27.51$ | ° | calculé |
| Angle de frottement interne, caractéristique | $\varphi'_k$ | $32$ | ° | calculé |
| Surcharge permanente à côté de la fondation | $q_{Ed}$ | $0$ | kPa | Valeur par défaut |
| Profondeur de la base de la fondation sous le terrain | $t$ | $1.2$ | m | Valeur par défaut |
| Profondeur du niveau de la nappe phréatique le plus haut sous le terrain | $t_1$ | $5$ | m | Valeur par défaut |
| Inclinaison de la base de la fondation | $\alpha$ | $0$ | ° | Valeur par défaut |
| Largeur de la fondation | $b$ | $3.1$ | m | Valeur par défaut |
| Inclinaison du terrain | $\beta$ | $0$ | ° | Valeur par défaut |
| Cohésion, valeur de dimensionnement | $c_{eff}$ | $3.3$ | kPa | calculé |
| Cohésion, caractéristique | $c'_k$ | $5$ | kPa | calculé |
| Frottement à la base rapporté à l’angle de frottement interne, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Valeur par défaut |
| Charge volumique du sol, sans facteur partiel | $\gamma$ | $22$ | kN/m³ | calculé |
| Coefficient de résistance pour la rupture du sol de fondation et le glissement | $\gamma_R$ | $1.2$ |  | Valeur par défaut |
| Charge volumique du sol déjaugé | $\gamma'$ | $13$ | kN/m³ | calculé |
| Facteur partiel de la cohésion | $\gamma_c$ | $1.5$ |  | Valeur par défaut |
| Charge volumique du sol sous l’eau souterraine, saturé | $\gamma_g$ | $23$ | kN/m³ | calculé |
| Facteur partiel de l’angle de frottement interne | $\gamma_{\varphi}$ | $1.2$ |  | Valeur par défaut |
| Charge volumique de l’eau souterraine | $\gamma_w$ | $10$ | kN/m³ | calculé |
| Degré de conformité Glissement – Poids favorable, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.39$ |  | calculé |
| Degré de conformité Glissement – Poids défavorable, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $2.08$ |  | calculé |
| Degré de conformité Rupture du sol de fondation – Poids favorable, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.12$ |  | calculé |
| Degré de conformité Rupture du sol de fondation – Poids défavorable, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.67$ |  | calculé |
| Angle de frottement interne, valeur de dimensionnement | $\varphi_{eff}$ | $31.19$ | ° | calculé |
| Angle de frottement interne, caractéristique | $\varphi'_k$ | $36$ | ° | calculé |
| Surcharge permanente à côté de la fondation | $q_{Ed}$ | $0$ | kPa | Valeur par défaut |
| Profondeur de la base de la fondation sous le terrain | $t$ | $1$ | m | Valeur par défaut |
| Profondeur du niveau de la nappe phréatique le plus haut sous le terrain | $t_1$ | $1$ | m | Valeur par défaut |
| Inclinaison de la base de la fondation | $\alpha$ | $0$ | ° | Valeur par défaut |
| Largeur de la fondation | $b$ | $2$ | m | Valeur par défaut |
| Inclinaison du terrain | $\beta$ | $0$ | ° | Valeur par défaut |
| Cohésion, valeur de dimensionnement | $c_{eff}$ | $3.3$ | kPa | calculé |
| Cohésion, caractéristique | $c'_k$ | $5$ | kPa | calculé |
| Frottement à la base rapporté à l’angle de frottement interne, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Valeur par défaut |
| Charge volumique du sol, sans facteur partiel | $\gamma$ | $22$ | kN/m³ | calculé |
| Coefficient de résistance pour la rupture du sol de fondation et le glissement | $\gamma_R$ | $1.2$ |  | Valeur par défaut |
| Charge volumique du sol déjaugé | $\gamma'$ | $13$ | kN/m³ | calculé |
| Facteur partiel de la cohésion | $\gamma_c$ | $1.5$ |  | Valeur par défaut |
| Charge volumique du sol sous l’eau souterraine, saturé | $\gamma_g$ | $23$ | kN/m³ | calculé |
| Facteur partiel de l’angle de frottement interne | $\gamma_{\varphi}$ | $1.2$ |  | Valeur par défaut |
| Charge volumique de l’eau souterraine | $\gamma_w$ | $10$ | kN/m³ | calculé |
| Degré de conformité Glissement – Poids favorable, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.34$ |  | calculé |
| Degré de conformité Glissement – Poids défavorable, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $1.72$ |  | calculé |
| Degré de conformité Rupture du sol de fondation – Poids favorable, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.56$ |  | calculé |
| Degré de conformité Rupture du sol de fondation – Poids défavorable, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.87$ |  | calculé |
| Angle de frottement interne, valeur de dimensionnement | $\varphi_{eff}$ | $31.19$ | ° | calculé |
| Angle de frottement interne, caractéristique | $\varphi'_k$ | $36$ | ° | calculé |
| Surcharge permanente à côté de la fondation | $q_{Ed}$ | $0$ | kPa | Valeur par défaut |
| Profondeur de la base de la fondation sous le terrain | $t$ | $1$ | m | Valeur par défaut |
| Profondeur du niveau de la nappe phréatique le plus haut sous le terrain | $t_1$ | $1$ | m | Valeur par défaut |
| Valeur de dimensionnement de la résistance à la compression parallèle au fil | $f_{c,0,d}$ | $14.5$ | N/mm² | Valeur par défaut |
| Valeur de dimensionnement de la résistance à la compression perpendiculaire au fil | $f_{c,90,d}$ | $1.9$ | N/mm² | Valeur par défaut |
| Valeur de dimensionnement de la résistance à la flexion | $f_{m,d}$ | $16$ | N/mm² | Valeur par défaut |
| Valeur de dimensionnement de la résistance à la traction parallèle au fil | $f_{t,0,d}$ | $12$ | N/mm² | Valeur par défaut |
| Valeur de dimensionnement de la résistance au cisaillement | $f_{v,d}$ | $1.8$ | N/mm² | Valeur par défaut |
| Masse volumique, fractile 5 % | $\rho_k$ | $380$ | kg/m³ | Valeur par défaut |
| Diamètre du pieu | $D$ | $900$ | mm | Valeur par défaut |
| Module de rigidité de Couche 1, caractéristique | $E_{s,k,1}$ | $10$ | MN/m² | calculé |
| Module de rigidité de Couche 2, caractéristique | $E_{s,k,2}$ | $60$ | MN/m² | calculé |
| Module de rigidité de Couche 3, caractéristique | $E_{s,k,3}$ | $120$ | MN/m² | calculé |
| Coefficient de pression des terres sur le fût dans Couche 2 | $K_{2}$ | $0.44$ |  | Valeur par défaut |
| Coefficient de pression des terres sur le fût dans Couche 3 | $K_{3}$ | $0.41$ |  | Valeur par défaut |
| Longueur du pieu | $L$ | $12$ | m | Valeur par défaut |
| Enrobage de la spirale | $c$ | $75$ | mm | Valeur par défaut |
| Cohésion de Couche 1, caractéristique | $c'_{k,1}$ | $0$ | kPa | calculé |
| Cohésion de Couche 2, caractéristique | $c'_{k,2}$ | $0$ | kPa | calculé |
| Cohésion de Couche 3, caractéristique | $c'_{k,3}$ | $5$ | kPa | calculé |
| Épaisseur de Couche 1 | $d_{1}$ | $2$ | m | Valeur par défaut |
| Épaisseur de Couche 2 | $d_{2}$ | $6$ | m | Valeur par défaut |
| Épaisseur de Couche 3 | $d_{3}$ | $15$ | m | Valeur par défaut |
| Frottement pieu–sol dans Couche 2, comme part de φ'\_k | $k_{\delta,2}$ | $1$ |  | Valeur par défaut |
| Frottement pieu–sol dans Couche 3, comme part de φ'\_k | $k_{\delta,3}$ | $1$ |  | Valeur par défaut |
| Facteur de conversion de la résistance externe | $\eta_a$ | $0.7$ |  | Valeur par défaut |
| Facteur de conversion de la résistance interne | $\eta_i$ | $0.8$ |  | Valeur par défaut |
| Facteur de conversion de la résistance externe transversale | $\eta_{a,tr}$ | $0.7$ |  | Valeur par défaut |
| Charge volumique de Couche 1 au-dessus de l’eau souterraine | $\gamma_{1}$ | $19$ | kN/m³ | calculé |
| Charge volumique de Couche 2 au-dessus de l’eau souterraine | $\gamma_{2}$ | $21$ | kN/m³ | calculé |
| Charge volumique de Couche 3 au-dessus de l’eau souterraine | $\gamma_{3}$ | $22$ | kN/m³ | calculé |
| Charge volumique de Couche 1 sous l’eau souterraine | $\gamma_{g,1}$ | $20$ | kN/m³ | calculé |
| Charge volumique de Couche 2 sous l’eau souterraine | $\gamma_{g,2}$ | $22$ | kN/m³ | calculé |
| Charge volumique de Couche 3 sous l’eau souterraine | $\gamma_{g,3}$ | $23$ | kN/m³ | calculé |
| Charge volumique de l’eau souterraine | $\gamma_w$ | $10$ | kN/m³ | calculé |
| Nombre de barres longitudinales | $n$ | $12$ |  | Valeur par défaut |
| Degré de conformité résistance externe – Tragsicherheit | $\alpha_{eff,a,\text{Tragsicherheit}}$ | $1.15$ |  | calculé |
| Degré de conformité résistance interne – Tragsicherheit | $\alpha_{eff,i,\text{Tragsicherheit}}$ | $5.66$ |  | calculé |
| Degré de conformité, flexion dans le pieu – Tragsicherheit | $\alpha_{eff,M,\text{Tragsicherheit}}$ | $6.84$ |  | calculé |
| Degré de conformité, effort tranchant dans le pieu – Tragsicherheit | $\alpha_{eff,V,\text{Tragsicherheit}}$ | $2.69$ |  | calculé |
| Degré de conformité, réaction du sol – Tragsicherheit | $\alpha_{eff,E,\text{Tragsicherheit}}$ | $2.02$ |  | calculé |
| Degré de conformité, résistance externe transversale – Tragsicherheit | $\alpha_{eff,tr,\text{Tragsicherheit}}$ | $3.30$ |  | calculé |
| Angle de frottement interne de Couche 1, caractéristique | $\varphi'_{k,1}$ | $30$ | ° | calculé |
| Angle de frottement interne de Couche 2, caractéristique | $\varphi'_{k,2}$ | $32$ | ° | calculé |
| Angle de frottement interne de Couche 3, caractéristique | $\varphi'_{k,3}$ | $36$ | ° | calculé |
| Diamètre des barres longitudinales | $\varnothing_l$ | $20$ | mm | Valeur par défaut |
| Diamètre de la spirale | $\varnothing_w$ | $10$ | mm | Valeur par défaut |
| Frottement latéral dans Couche 1, caractéristique | $q_{s,k,1}$ | $0$ | kPa | Valeur par défaut |
| Pas de la spirale | $s_w$ | $150$ | mm | Valeur par défaut |
| Ressort transversal, tête encastrée | $K_{HH}$ | $149.93$ | MN/m | calculé |
| Couplage en tête | $K_{HM}$ | $-249.35$ | MN | calculé |
| Ressort rotationnel, tête non déplacée | $K_{MM}$ | $743.14$ | MNm/rad | calculé |
| Ressort transversal, tête libre de tourner | $k_h$ | $66.26$ | MN/m | calculé |
| Ressort axial en compression | $k_v$ | $1095$ | MN/m | calculé |
| Ressort axial en traction | $k_{v,Z}$ | $936$ | MN/m | calculé |
| Profondeur de la tête du pieu sous le terrain | $t_K$ | $1.5$ | m | Valeur par défaut |
| Profondeur sous le terrain jusqu’à laquelle l’appui élastique transversal croît depuis zéro | $t_{red}$ | $2$ | m | Valeur par défaut |
| Profondeur du niveau de la nappe phréatique le plus haut sous le terrain | $t_w$ | $3$ | m | Valeur par défaut |
| Diamètre maximal du granulat | $D_{max}$ | $32$ | mm | Valeur par défaut |
| Largeur considérée (x) | $b$ | $1000$ | mm | Valeur par défaut |
| Largeur considérée (y) | $b_y$ | $1000$ | mm | Valeur par défaut |
| Quantité d’armature par mètre cube de béton | $\mu_s$ | $123$ | kg/m³ | calculé |
| Enrobage supérieur | $c_{nom,o}$ | $35$ | mm | Valeur par défaut |
| Enrobage inférieur | $c_{nom,u}$ | $35$ | mm | Valeur par défaut |
| Hauteur des distanceurs (dessus de la nappe inférieure intérieure à dessous de la nappe supérieure intérieure) | $h_{Dist}$ | $176$ | mm | calculé |
| Plus grande dimension de l’élément incorporé (largeur ou hauteur) | $e_{Einlage}$ | $0$ | mm | Valeur par défaut |
| Épaisseur de la dalle | $h$ | $300$ | mm | Valeur par défaut |
| Moment résistant pour N\_Ed = 0, traction en haut | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3$ | kNm | calculé |
| Moment résistant pour N\_Ed = 0, traction en bas | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6$ | kNm | calculé |
| Résistance en compression pour M\_Ed = 0 | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000$ | kN | calculé |
| Résistance en traction pour M\_Ed = 0 | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8$ | kN | calculé |
| Résistance à l’effort tranchant sans étriers pour M\_Ed = 0 et N\_Ed = 0 | $V_{Rd,max}$ | $266.3$ | kN/m | calculé |
| Résistance à l’effort tranchant sans étriers pour M\_Ed = M\_Rd et N\_Ed = 0 | $V_{Rd,min}$ | $162.9$ | kN/m | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en haut | $\left(x/d\right)^{-}$ | $0.078$ |  | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en bas | $\left(x/d\right)^{+}$ | $0.258$ |  | calculé |
| Section d’armature nappe 1 Armature de base | $A_{s,1,y,g}$ | $754$ | mm² | calculé |
| Diamètre de barre nappe 1 Armature de base | $\varnothing_{1,y,g}$ | $12$ | mm | Valeur par défaut |
| Espacement nappe 1 Armature de base | $s_{1,y,g}$ | $150$ | mm | Valeur par défaut |
| Profondeur nappe 1 Armature de base depuis le dessus | $z_{1,y,g}$ | $259$ | mm | calculé |
| Section d’armature nappe 2 Armature de base | $A_{s,2,x,g}$ | $1696$ | mm² | calculé |
| Diamètre de barre nappe 2 Armature de base | $\varnothing_{2,x,g}$ | $18$ | mm | Valeur par défaut |
| Espacement nappe 2 Armature de base | $s_{2,x,g}$ | $150$ | mm | Valeur par défaut |
| Profondeur nappe 2 Armature de base depuis le dessus | $z_{2,x,g}$ | $244$ | mm | calculé |
| Section d’armature nappe 2 Armature complémentaire | $A_{s,2,x,z}$ | $754$ | mm² | calculé |
| Diamètre de barre nappe 2 Armature complémentaire | $\varnothing_{2,x,z}$ | $12$ | mm | Valeur par défaut |
| Espacement nappe 2 Armature complémentaire | $s_{2,x,z}$ | $150$ | mm | Valeur par défaut |
| Profondeur nappe 2 Armature complémentaire depuis le dessus | $z_{2,x,z}$ | $241$ | mm | calculé |
| Section d’armature nappe 3 Armature de base | $A_{s,3,x,g}$ | $754$ | mm² | calculé |
| Diamètre de barre nappe 3 Armature de base | $\varnothing_{3,x,g}$ | $12$ | mm | Valeur par défaut |
| Espacement nappe 3 Armature de base | $s_{3,x,g}$ | $150$ | mm | Valeur par défaut |
| Profondeur nappe 3 Armature de base depuis le dessus | $z_{3,x,g}$ | $53$ | mm | calculé |
| Section d’armature nappe 4 Armature de base | $A_{s,4,y,g}$ | $754$ | mm² | calculé |
| Diamètre de barre nappe 4 Armature de base | $\varnothing_{4,y,g}$ | $12$ | mm | Valeur par défaut |
| Espacement nappe 4 Armature de base | $s_{4,y,g}$ | $150$ | mm | Valeur par défaut |
| Profondeur nappe 4 Armature de base depuis le dessus | $z_{4,y,g}$ | $41$ | mm | calculé |
| Degré de conformité, Ductilité – nappe 2 | $\alpha_{eff,D,2}$ | $1.36$ |  | calculé |
| Hauteur de la zone comprimée relative – nappe 2 | $\left(x/d\right)_{2}$ | $0.258$ |  | calculé |
| Degré de conformité, Ductilité – nappe 3 | $\alpha_{eff,D,3}$ | $4.49$ |  | calculé |
| Hauteur de la zone comprimée relative – nappe 3 | $\left(x/d\right)_{3}$ | $0.078$ |  | calculé |
| Degré de conformité, distance libre – nappe 1 | $\alpha_{eff,KR,a,1}$ | $4.31$ |  | calculé |
| Degré de conformité, distance libre – nappe 2 | $\alpha_{eff,KR,a,2}$ | $1.88$ |  | calculé |
| Degré de conformité, distance libre – nappe 3 | $\alpha_{eff,KR,a,3}$ | $4.31$ |  | calculé |
| Degré de conformité, distance libre – nappe 4 | $\alpha_{eff,KR,a,4}$ | $4.31$ |  | calculé |
| Degré de conformité, espacement – nappe 2 | $\alpha_{eff,KR,s,2}$ | $4.00$ |  | calculé |
| Degré de conformité, espacement – nappe 3 | $\alpha_{eff,KR,s,3}$ | $2.00$ |  | calculé |
| Moment résistant pour N\_Ed (direction x) – Feld | $M_{Rd,x}(N_{Ed})_{\text{Feld}}$ | $230.6$ | kNm | calculé |
| Degré de conformité direction x – Feld | $\alpha_{eff,x,\text{Feld}}$ | $2.31$ |  | calculé |
| Moment résistant pour N\_Ed (direction x) – Feld mit Druck | $M_{Rd,x}(N_{Ed})_{\text{Feld mit Druck}}$ | $248.5$ | kNm | calculé |
| Degré de conformité direction x – Feld mit Druck | $\alpha_{eff,x,\text{Feld mit Druck}}$ | $2.48$ |  | calculé |
| Moment résistant pour N = 0, négatif (direction x) | $M_{Rd,x}(N=0)^{-}$ | $-78.3$ | kNm | calculé |
| Moment résistant pour N = 0, positif (direction x) | $M_{Rd,x}(N=0)^{+}$ | $230.6$ | kNm | calculé |
| Moment résistant positif maximal (direction x) | $M_{Rd,x}^{+}$ | $319$ | kNm | calculé |
| Moment résistant négatif maximal (direction x) | $M_{Rd,x}^{-}$ | $-251.7$ | kNm | calculé |
| Force de compression maximale pouvant être reprise (direction x) | $N_{Rd,x}^{-}$ | $-6000$ | kN | calculé |
| Force de traction maximale pouvant être reprise (direction x) | $N_{Rd,x}^{+}$ | $1393.2$ | kN | calculé |
| Moment résistant pour N\_Ed (direction x) – Stütze | $M_{Rd,x}(N_{Ed})_{\text{Stütze}}$ | $78.3$ | kNm | calculé |
| Degré de conformité direction x – Stütze | $\alpha_{eff,x,\text{Stütze}}$ | $1.57$ |  | calculé |
| Degré de conformité, Effort normal de fissuration – nappe 2 x | $\alpha_{eff,NR,2,x}$ | $3.24$ |  | calculé |
| Degré de conformité, Effort normal de fissuration – nappe 3 x | $\alpha_{eff,NR,3,x}$ | $0.996$ |  | calculé |
| Degré de conformité, Contrainte dans l’acier selon l’ouverture des fissures direction x – Feld (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld (60 \%)}}$ | $4.47$ |  | calculé |
| Degré de conformité, Contrainte dans l’acier selon l’ouverture des fissures direction x – Feld mit Druck (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld mit Druck (60 \%)}}$ | $6.74$ |  | calculé |
| Degré de conformité, Contrainte dans l’acier selon l’ouverture des fissures direction x – Stütze (60 %) | $\alpha_{eff,\sigma,w,x,\text{Stütze (60 \%)}}$ | $3.03$ |  | calculé |
| Degré de conformité, rupture fragile – nappe 2 x | $\alpha_{eff,SV,2,x}$ | $5.57$ |  | calculé |
| Degré de conformité, rupture fragile – nappe 3 x | $\alpha_{eff,SV,3,x}$ | $1.89$ |  | calculé |
| Degré de conformité, rupture fragile en traction – nappe 2 x | $\alpha_{eff,SZ,2,x}$ | $2.82$ |  | calculé |
| Degré de conformité, rupture fragile en traction – nappe 3 x | $\alpha_{eff,SZ,3,x}$ | $0.87$ |  | calculé |
| Degré de conformité, déformation – Feld | $\alpha_{eff,w,\text{Feld}}$ | $1.17$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – nappe 2 x | $\alpha_{eff,ZB,2,x}$ | $6.49$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – nappe 3 x | $\alpha_{eff,ZB,3,x}$ | $2.12$ |  | calculé |
| Facteur d’amplification de la flèche, traction en haut | $\omega_w'$ | $7.86$ |  | calculé |
| Facteur d’amplification de la flèche, traction en bas | $\omega_w$ | $4.18$ |  | calculé |
| Aire de la section brute | $A$ | $180000$ | mm² | calculé |
| Aire d’acier de l’armature | $A_{s,tot}$ | $1483$ | mm² | calculé |
| Moment d’inertie autour de y | $I_y$ | $5400$ | ·10⁶ mm⁴ | calculé |
| Produit d’inertie | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | calculé |
| Moment d’inertie autour de z | $I_z$ | $1350$ | ·10⁶ mm⁴ | calculé |
| Inclinaison maximale des bielles de compression | $\alpha_{max}$ | $45$ | ° | Valeur par défaut |
| Inclinaison minimale des bielles de compression | $\alpha_{min}$ | $30$ | ° | Valeur par défaut |
| Réduction de la résistance à la compression du béton dans les bielles de compression | $k_c$ | $0.55$ |  | Valeur par défaut |
| Moment résistant pour N\_Ed = 0, traction à gauche | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4$ | kNm | calculé |
| Moment résistant pour N\_Ed = 0, traction en haut | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2$ | kNm | calculé |
| Moment résistant pour N\_Ed = 0, traction à droite | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4$ | kNm | calculé |
| Moment résistant pour N\_Ed = 0, traction en bas | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7$ | kNm | calculé |
| Résistance en compression pour une déformation spécifique uniforme | $N_{Rd}^{-}$ | $-4163.5$ | kN | calculé |
| Résistance en traction pour une déformation spécifique uniforme | $N_{Rd}^{+}$ | $644.7$ | kN | calculé |
| Résistance à la torsion des parois de contreventement, seules | $T_{Rd}$ | $78.9$ | kNm | calculé |
| Résistance à l’effort tranchant en y des parois de contreventement, seules | $V_{y,Rd}$ | $157.7$ | kN | calculé |
| Résistance à l’effort tranchant en z des parois de contreventement, seules | $V_{z,Rd}$ | $394.3$ | kN | calculé |
| Quantité d’armature par mètre cube de béton | $\mu_s$ | $65$ | kg/m³ | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à gauche | $\left(x/d\right)_{z}^{+}$ | $0.317$ |  | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en haut | $\left(x/d\right)_{y}^{-}$ | $0.079$ |  | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à droite | $\left(x/d\right)_{z}^{-}$ | $0.317$ |  | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en bas | $\left(x/d\right)_{y}^{+}$ | $0.167$ |  | calculé |
| Degré de conformité, ductilité – traction à gauche | $\alpha_{eff,x/d,\text{Zug links}}$ | $1.10$ |  | calculé |
| Degré de conformité, ductilité – traction en haut | $\alpha_{eff,x/d,\text{Zug oben}}$ | $4.41$ |  | calculé |
| Degré de conformité, ductilité – traction à droite | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $1.10$ |  | calculé |
| Degré de conformité, ductilité – traction en bas | $\alpha_{eff,x/d,\text{Zug unten}}$ | $2.10$ |  | calculé |
| Degré de conformité, flexion et effort normal – Feld | $\alpha_{eff,\text{Feld}}$ | $1.34$ |  | calculé |
| Degré de conformité, flexion et effort normal – GZT, L2 à x = 2.99 m | $\alpha_{eff,\text{GZT, L2 bei x = 2.99 m}}$ | $1.85$ |  | calculé |
| Degré de conformité, flexion et effort normal – GZT, L2 à x = 6.00 m | $\alpha_{eff,\text{GZT, L2 bei x = 6.00 m}}$ | $3.74$ |  | calculé |
| Force de compression maximale pouvant être reprise | $N_{Rd}^{-}$ | $-4163.5$ | kN | calculé |
| Force de traction maximale pouvant être reprise | $N_{Rd}^{+}$ | $644.7$ | kN | calculé |
| Degré de conformité, Effort normal de fissuration – section entière | $\alpha_{eff,NR}$ | $1.63$ |  | calculé |
| Degré de conformité, Contrainte dans l’acier selon l’ouverture des fissures – Feld (60 %) | $\alpha_{eff,\sigma,w,\text{Feld (60 \%)}}$ | $3.52$ |  | calculé |
| Degré de conformité, Contrainte dans l’acier selon l’ouverture des fissures – Quasi permanent, L2 à x = 0.00 m | $\alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 0.00 m}}$ | $9.22$ |  | calculé |
| Degré de conformité, Contrainte dans l’acier selon l’ouverture des fissures – Quasi permanent, L2 à x = 3.04 m | $\alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 3.04 m}}$ | $2.96$ |  | calculé |
| Degré de conformité, rupture fragile – traction à gauche | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.83$ |  | calculé |
| Degré de conformité, rupture fragile – traction en haut | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.18$ |  | calculé |
| Degré de conformité, rupture fragile – traction à droite | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.83$ |  | calculé |
| Degré de conformité, rupture fragile – traction en bas | $\alpha_{eff,Riss,\text{Zug unten}}$ | $5.85$ |  | calculé |
| Degré de conformité, rupture fragile en traction – section entière | $\alpha_{eff,SZ}$ | $1.42$ |  | calculé |
| Moment de la force de traction longitudinale autour de y – Feld | $\Delta M_y$ | $0$ | kNm | calculé |
| Moment de la force de traction longitudinale autour de z – Feld | $\Delta M_z$ | $-13$ | kNm | calculé |
| Force de traction longitudinale due à l’effort tranchant et à la torsion – Feld | $\Delta N$ | $311.8$ | kN | calculé |
| Degré de conformité, effort tranchant et torsion – Feld | $\alpha_{eff,V,\text{Feld}}$ | $1.75$ |  | calculé |
| Moment de la force de traction longitudinale autour de y – GZT, L2 à x = 2.99 m | $\Delta M_y$ | $0$ | kNm | calculé |
| Moment de la force de traction longitudinale autour de z – GZT, L2 à x = 2.99 m | $\Delta M_z$ | $0$ | kNm | calculé |
| Force de traction longitudinale due à l’effort tranchant et à la torsion – GZT, L2 à x = 2.99 m | $\Delta N$ | $0$ | kN | calculé |
| Moment de la force de traction longitudinale autour de y – GZT, L2 à x = 6.00 m | $\Delta M_y$ | $0$ | kNm | calculé |
| Moment de la force de traction longitudinale autour de z – GZT, L2 à x = 6.00 m | $\Delta M_z$ | $0$ | kNm | calculé |
| Force de traction longitudinale due à l’effort tranchant et à la torsion – GZT, L2 à x = 6.00 m | $\Delta N$ | $172.6$ | kN | calculé |
| Degré de conformité, effort tranchant et torsion – GZT, L2 à x = 6.00 m | $\alpha_{eff,V,\text{GZT, L2 bei x = 6.00 m}}$ | $3.96$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction à gauche | $\alpha_{eff,ZB,\text{Zug links}}$ | $2.21$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction en haut | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.26$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction à droite | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $2.21$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction en bas | $\alpha_{eff,ZB,\text{Zug unten}}$ | $6.70$ |  | calculé |
| Centre de gravité, y | $y_S$ | $150$ | mm | calculé |
| Centre de gravité, z | $z_S$ | $300$ | mm | calculé |
| Aire de la section brute | $A$ | $5000000$ | mm² | calculé |
| Aire d’acier de l’armature | $A_{s,tot}$ | $30762$ | mm² | calculé |
| Moment d’inertie autour de y | $I_y$ | $64635416.7$ | ·10⁶ mm⁴ | calculé |
| Produit d’inertie | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | calculé |
| Moment d’inertie autour de z | $I_z$ | $91510416.7$ | ·10⁶ mm⁴ | calculé |
| Inclinaison maximale des bielles de compression | $\alpha_{max}$ | $45$ | ° | Valeur par défaut |
| Inclinaison minimale des bielles de compression | $\alpha_{min}$ | $30$ | ° | Valeur par défaut |
| Réduction de la résistance à la compression du béton dans les bielles de compression | $k_c$ | $0.55$ |  | Valeur par défaut |
| Moment résistant pour N\_Ed = 0, traction à gauche | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7$ | kNm | calculé |
| Moment résistant pour N\_Ed = 0, traction en haut | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6$ | kNm | calculé |
| Moment résistant pour N\_Ed = 0, traction à droite | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7$ | kNm | calculé |
| Moment résistant pour N\_Ed = 0, traction en bas | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6$ | kNm | calculé |
| Résistance en compression pour une déformation spécifique uniforme | $N_{Rd}^{-}$ | $-111689.7$ | kN | calculé |
| Résistance en traction pour une déformation spécifique uniforme | $N_{Rd}^{+}$ | $13375$ | kN | calculé |
| Quantité d’armature par mètre cube de béton | $\mu_s$ | $48$ | kg/m³ | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à gauche | $\left(x/d\right)_{z}^{+}$ | $0.021$ |  | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en haut | $\left(x/d\right)_{y}^{-}$ | $0.023$ |  | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction à droite | $\left(x/d\right)_{z}^{-}$ | $0.021$ |  | calculé |
| Hauteur de la zone comprimée relative pour N\_Ed = 0, traction en bas | $\left(x/d\right)_{y}^{+}$ | $0.023$ |  | calculé |
| Degré de conformité, ductilité – traction à gauche | $\alpha_{eff,x/d,\text{Zug links}}$ | $17.06$ |  | calculé |
| Degré de conformité, ductilité – traction en haut | $\alpha_{eff,x/d,\text{Zug oben}}$ | $15.32$ |  | calculé |
| Degré de conformité, ductilité – traction à droite | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $17.06$ |  | calculé |
| Degré de conformité, ductilité – traction en bas | $\alpha_{eff,x/d,\text{Zug unten}}$ | $15.32$ |  | calculé |
| Force de compression maximale pouvant être reprise | $N_{Rd}^{-}$ | $-111689.7$ | kN | calculé |
| Force de traction maximale pouvant être reprise | $N_{Rd}^{+}$ | $13375$ | kN | calculé |
| Degré de conformité, Effort normal de fissuration – section entière | $\alpha_{eff,NR}$ | $1.19$ |  | calculé |
| Degré de conformité, rupture fragile – traction à gauche | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.01$ |  | calculé |
| Degré de conformité, rupture fragile – traction en haut | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.97$ |  | calculé |
| Degré de conformité, rupture fragile – traction à droite | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.01$ |  | calculé |
| Degré de conformité, rupture fragile – traction en bas | $\alpha_{eff,Riss,\text{Zug unten}}$ | $1.97$ |  | calculé |
| Degré de conformité, rupture fragile en traction – section entière | $\alpha_{eff,SZ}$ | $1.04$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction à gauche | $\alpha_{eff,ZB,\text{Zug links}}$ | $1.72$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction en haut | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.70$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction à droite | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $1.72$ |  | calculé |
| Degré de conformité, Déformation imposée en flexion – traction en bas | $\alpha_{eff,ZB,\text{Zug unten}}$ | $1.70$ |  | calculé |
| Centre de gravité, y | $y_S$ | $6000$ | mm | calculé |
| Centre de gravité, z | $z_S$ | $5000$ | mm | calculé |
| Coefficient thermique | $C_T$ | $1$ |  | Valeur par défaut |
| Altitude du site | $H_M$ | $600$ | m | Valeur par défaut |
| Pente du côté gauche de la toiture | $\alpha_1$ | $20$ | ° | Valeur par défaut |
| Pente du côté droit de la toiture | $\alpha_2$ | $45$ | ° | Valeur par défaut |
| Largeur du bâtiment le long du faîte | $b$ | $30$ | m | Valeur par défaut |
| Facteur dynamique | $c_d$ | $1$ |  | Valeur par défaut |
| Profondeur du bâtiment perpendiculairement au faîte | $d$ | $15$ | m | Valeur par défaut |
| Hauteur du bâtiment jusqu’au point le plus haut | $h$ | $10$ | m | Valeur par défaut |
| Coefficient de réduction, rare | $\psi_0$ | $0.9$ |  | calculé |
| Coefficient de réduction, fréquent | $\psi_1$ | $0.58$ |  | calculé |
| Coefficient de réduction, quasi permanent | $\psi_2$ | $0$ |  | calculé |
| Charge de neige : Toiture, côté gauche | $q_{k,1}$ | $1.26$ | kN/m² | calculé |
| Charge de neige : Toiture, côté droit | $q_{k,2}$ | $0.63$ | kN/m² | calculé |
| Charge de neige sur terrain horizontal | $s_k$ | $1.58$ | kN/m² | calculé |
| Force du vent perpendiculaire au faîte | $Q_{k,1}$ | $194.9$ | kN | calculé |
| Force du vent le long du faîte | $Q_{k,2}$ | $83.7$ | kN | calculé |
| Force verticale du vent | $Q_{k,3}$ | $-174.6$ | kN | calculé |
| Pression dynamique au point le plus haut | $q_p$ | $0.9$ | kN/m² | calculé |
| Largeur de la fondation | $B$ | $2$ | m | Valeur par défaut |
| Longueur de la fondation | $L$ | $2.5$ | m | Valeur par défaut |
| Valeur M\_E de Couche 1, premier chargement | $M_{E,1}$ | $60$ | MN/m² | calculé |
| Valeur M\_E de Couche 2, premier chargement | $M_{E,2}$ | $15$ | MN/m² | calculé |
| Valeur M\_E de Couche 3, premier chargement | $M_{E,3}$ | $100$ | MN/m² | calculé |
| Valeur M\_E de Couche 1, rechargement | $M'_{E,1}$ | $180$ | MN/m² | calculé |
| Valeur M\_E de Couche 2, rechargement | $M'_{E,2}$ | $45$ | MN/m² | calculé |
| Valeur M\_E de Couche 3, rechargement | $M'_{E,3}$ | $250$ | MN/m² | calculé |
| Épaisseur de Couche 1 | $d_{1}$ | $2$ | m | Valeur par défaut |
| Épaisseur de Couche 2 | $d_{2}$ | $3$ | m | Valeur par défaut |
| Épaisseur de Couche 3 | $d_{3}$ | $4$ | m | Valeur par défaut |
| Épaisseur maximale d’une sous-couche | $\Delta z_{max}$ | $0.5$ | m | Valeur par défaut |
| Degré de conformité du tassement | $\alpha_{eff,s}$ | $2.54$ |  | calculé |
| Pression due au premier chargement | $q_E$ | $196$ | kN/m² | Valeur par défaut |
| Pression due au rechargement | $q_W$ | $24$ | kN/m² | Valeur par défaut |
| Tassement admissible, à fixer pour chaque ouvrage | $s_{zul}$ | $25$ | mm | Valeur par défaut |
| Largeur de la fondation | $B$ | $3.1$ | m | Valeur par défaut |
| Valeur M\_E de Couche 1, premier chargement | $M_{E,1}$ | $100$ | MN/m² | calculé |
| Valeur M\_E de Couche 1, rechargement | $M'_{E,1}$ | $250$ | MN/m² | calculé |
| Épaisseur de Couche 1 | $d_{1}$ | $5.4$ | m | Valeur par défaut |
| Épaisseur maximale d’une sous-couche | $\Delta z_{max}$ | $0.5$ | m | Valeur par défaut |
| Degré de conformité du tassement | $\alpha_{eff,s}$ | $8.56$ |  | calculé |
| Pression due au premier chargement | $q_E$ | $58.1$ | kN/m² | Valeur par défaut |
| Pression due au rechargement | $q_W$ | $21.6$ | kN/m² | Valeur par défaut |
| Tassement admissible, à fixer pour chaque ouvrage | $s_{zul}$ | $20$ | mm | Valeur par défaut |
| Largeur de la fondation | $B$ | $2$ | m | Valeur par défaut |
| Valeur M\_E de Couche 1, premier chargement | $M_{E,1}$ | $100$ | MN/m² | calculé |
| Valeur M\_E de Couche 1, rechargement | $M'_{E,1}$ | $250$ | MN/m² | calculé |
| Épaisseur de Couche 1 | $d_{1}$ | $5.4$ | m | Valeur par défaut |
| Épaisseur maximale d’une sous-couche | $\Delta z_{max}$ | $0.5$ | m | Valeur par défaut |
| Degré de conformité du tassement | $\alpha_{eff,s}$ | $20.41$ |  | calculé |
| Pression due au premier chargement | $q_E$ | $31.7$ | kN/m² | Valeur par défaut |
| Pression due au rechargement | $q_W$ | $21.6$ | kN/m² | Valeur par défaut |
| Tassement admissible, à fixer pour chaque ouvrage | $s_{zul}$ | $20$ | mm | Valeur par défaut |
| Diamètre maximal du granulat | $D_{max}$ | $32$ | mm | Valeur par défaut |
| Hauteur du mur de la base de la fondation jusqu’en haut | $H$ | $4$ | m | Valeur par défaut |
| Force horizontale permanente en tête du mur | $H_G$ | $0$ | kN/m | Valeur par défaut |
| Force horizontale variable en tête du mur | $H_Q$ | $0$ | kN/m | Valeur par défaut |
| Module de compressibilité du terrain de fondation | $M_E$ | $100$ | MN/m² | calculé |
| Moment permanent en tête du mur | $M_G$ | $0$ | kNm/m | Valeur par défaut |
| Moment variable en tête du mur | $M_Q$ | $0$ | kNm/m | Valeur par défaut |
| Effort normal permanent en tête du mur | $N_G$ | $0$ | kN/m | Valeur par défaut |
| Effort normal variable en tête du mur | $N_Q$ | $0$ | kN/m | Valeur par défaut |
| Inclinaison du terrain derrière le mur | $\beta$ | $0$ | ° | Valeur par défaut |
| Enrobage de la paroi, à l’avant et à l’arrière | $c_W$ | $40$ | mm | Valeur par défaut |
| Cohésion de Couche 1, caractéristique | $c'_{k,1}$ | $0$ | kPa | calculé |
| Cohésion de Couche 2, caractéristique | $c'_{k,2}$ | $5$ | kPa | calculé |
| Enrobage de la semelle en haut | $c_o$ | $40$ | mm | Valeur par défaut |
| Enrobage de la semelle en bas | $c_u$ | $50$ | mm | Valeur par défaut |
| Épaisseur de Couche 1 | $d_{1}$ | $3.4$ | m | Valeur par défaut |
| Épaisseur de Couche 2 | $d_{2}$ | $6$ | m | Valeur par défaut |
| Épaisseur de la paroi en haut | $d_o$ | $0.3$ | m | Valeur par défaut |
| Épaisseur de la paroi en bas, à la semelle | $d_u$ | $0.3$ | m | Valeur par défaut |
| Accélération de la pesanteur | $g$ | $10$ | m/s² | Valeur par défaut |
| Charge volumique de Couche 1 au-dessus de l’eau souterraine | $\gamma_{1}$ | $21$ | kN/m³ | calculé |
| Charge volumique de Couche 2 au-dessus de l’eau souterraine | $\gamma_{2}$ | $22$ | kN/m³ | calculé |
| Coefficient de charge de la pression des terres due au sol et à la surcharge | $\gamma_{G,Q}$ | $1.35$ |  | Valeur par défaut |
| Coefficient de charge du poids, favorable, pour la rupture du sol de fondation et le glissement | $\gamma_{G,inf}$ | $1$ |  | Valeur par défaut |
| Coefficient de charge du poids, favorable, pour le basculement | $\gamma_{G,inf,1}$ | $0.9$ |  | Valeur par défaut |
| Coefficient de charge du poids, défavorable | $\gamma_{G,sup}$ | $1.35$ |  | Valeur par défaut |
| Coefficient de charge des charges variables autres que la pression des terres | $\gamma_Q$ | $1.5$ |  | Valeur par défaut |
| Charge volumique de Couche 1 sous l’eau souterraine | $\gamma_{g,1}$ | $22$ | kN/m³ | calculé |
| Charge volumique de Couche 2 sous l’eau souterraine | $\gamma_{g,2}$ | $23$ | kN/m³ | calculé |
| Épaisseur de la semelle | $h_F$ | $0.4$ | m | Valeur par défaut |
| Longueur de la semelle derrière la paroi | $l_H$ | $2.1$ | m | Valeur par défaut |
| Longueur de la semelle devant la paroi | $l_V$ | $0.7$ | m | Valeur par défaut |
| Part de la pression des terres au repos dans la pression des terres active majorée | $\mu$ | $0.5$ |  | Valeur par défaut |
| Degré de conformité Flexion – semelle à l’arrière | $\alpha_{M,\text{Fussplatte hinten}}$ | $2.23$ |  | calculé |
| Degré de conformité Flexion – semelle à l’avant | $\alpha_{M,\text{Fussplatte vorn}}$ | $5.15$ |  | calculé |
| Degré de conformité Flexion – paroi | $\alpha_{M,\text{Wand}}$ | $1.44$ |  | calculé |
| Degré de conformité Hauteur de la zone comprimée – semelle à l’arrière | $\alpha_{x/d,\text{Fussplatte hinten}}$ | $2.83$ |  | calculé |
| Degré de conformité Hauteur de la zone comprimée – semelle à l’avant | $\alpha_{x/d,\text{Fussplatte vorn}}$ | $4.58$ |  | calculé |
| Degré de conformité Hauteur de la zone comprimée – paroi | $\alpha_{x/d,\text{Wand}}$ | $2.03$ |  | calculé |
| Degré de conformité Résultante dans le noyau central | $\alpha_{eff,KW}$ | $1.74$ |  | calculé |
| Degré de conformité Basculement | $\alpha_{eff,KF}$ | $2.66$ |  | calculé |
| Degré de conformité Armature minimale contre la fissuration – semelle, sens longitudinal | $\alpha_{MB,\text{Fussplatte längs}}$ | $1.06$ |  | calculé |
| Degré de conformité Armature minimale contre la fissuration – semelle en haut | $\alpha_{MB,\text{Fussplatte oben}}$ | $1.75$ |  | calculé |
| Degré de conformité Armature minimale contre la fissuration – semelle en bas | $\alpha_{MB,\text{Fussplatte unten}}$ | $1.06$ |  | calculé |
| Degré de conformité Armature minimale contre la fissuration – face arrière de la paroi | $\alpha_{MB,\text{Wand hinten}}$ | $2.24$ |  | calculé |
| Degré de conformité Armature minimale contre la fissuration – paroi, sens longitudinal | $\alpha_{MB,\text{Wand längs}}$ | $1.36$ |  | calculé |
| Degré de conformité Armature minimale contre la fissuration – face avant de la paroi | $\alpha_{MB,\text{Wand vorn}}$ | $1.36$ |  | calculé |
| Degré de conformité Effort tranchant – semelle à l’arrière | $\alpha_{V,\text{Fussplatte hinten}}$ | $3.53$ |  | calculé |
| Degré de conformité Effort tranchant – semelle à l’avant | $\alpha_{V,\text{Fussplatte vorn}}$ | $5.54$ |  | calculé |
| Degré de conformité Effort tranchant – paroi | $\alpha_{V,\text{Wand}}$ | $2.31$ |  | calculé |
| Degré de conformité Rupture fragile – semelle à l’arrière | $\alpha_{SV,\text{Fussplatte hinten}}$ | $3.38$ |  | calculé |
| Degré de conformité Rupture fragile – semelle à l’avant | $\alpha_{SV,\text{Fussplatte vorn}}$ | $2.04$ |  | calculé |
| Degré de conformité Rupture fragile – paroi | $\alpha_{SV,\text{Wand}}$ | $4.14$ |  | calculé |
| Angle de frottement interne de Couche 1, caractéristique | $\varphi'_{k,1}$ | $32$ | ° | calculé |
| Angle de frottement interne de Couche 2, caractéristique | $\varphi'_{k,2}$ | $36$ | ° | calculé |
| Diamètre des barres longitudinales | $\varnothing_l$ | $14$ | mm | Valeur par défaut |
| Diamètre de l’armature de la semelle en haut | $\varnothing_{F,o}$ | $18$ | mm | Valeur par défaut |
| Diamètre de l’armature de la semelle en bas | $\varnothing_{F,u}$ | $14$ | mm | Valeur par défaut |
| Diamètre de l’armature à l’arrière de la paroi | $\varnothing_{W,h}$ | $18$ | mm | Valeur par défaut |
| Diamètre de l’armature à l’avant de la paroi | $\varnothing_{W,v}$ | $14$ | mm | Valeur par défaut |
| Part des charges variables en service | $\psi$ | $1$ |  | Valeur par défaut |
| Surcharge permanente sur le terrain | $q_G$ | $0$ | kN/m² | Valeur par défaut |
| Surcharge variable sur le terrain | $q_Q$ | $10$ | kN/m² | Valeur par défaut |
| Espacement des barres longitudinales | $s_l$ | $150$ | mm | Valeur par défaut |
| Espacement de l’armature de la semelle en haut | $s_{F,o}$ | $150$ | mm | Valeur par défaut |
| Espacement de l’armature de la semelle en bas | $s_{F,u}$ | $150$ | mm | Valeur par défaut |
| Espacement de l’armature à l’arrière de la paroi | $s_{W,h}$ | $150$ | mm | Valeur par défaut |
| Espacement de l’armature à l’avant de la paroi | $s_{W,v}$ | $150$ | mm | Valeur par défaut |
| Profondeur de la base de la fondation sous le terrain à l’avant | $t$ | $1$ | m | Valeur par défaut |
| Hauteur du mur de la base de la fondation jusqu’en haut | $H$ | $3$ | m | Valeur par défaut |
| Force horizontale permanente en tête du mur | $H_G$ | $0$ | kN/m | Valeur par défaut |
| Force horizontale variable en tête du mur | $H_Q$ | $0$ | kN/m | Valeur par défaut |
| Moment permanent en tête du mur | $M_G$ | $0$ | kNm/m | Valeur par défaut |
| Moment variable en tête du mur | $M_Q$ | $0$ | kNm/m | Valeur par défaut |
| Effort normal permanent en tête du mur | $N_G$ | $0$ | kN/m | Valeur par défaut |
| Effort normal variable en tête du mur | $N_Q$ | $0$ | kN/m | Valeur par défaut |
| Saillie de la face arrière vers le bas | $a_H$ | $0.4$ | m | Valeur par défaut |
| Saillie de la face avant vers le bas | $a_V$ | $1.1$ | m | Valeur par défaut |
| Inclinaison du terrain derrière le mur | $\beta$ | $0$ | ° | Valeur par défaut |
| Cohésion de Couche 1, caractéristique | $c'_{k,1}$ | $0$ | kPa | calculé |
| Cohésion de Couche 2, caractéristique | $c'_{k,2}$ | $5$ | kPa | calculé |
| Épaisseur de Couche 1 | $d_{1}$ | $2.4$ | m | Valeur par défaut |
| Épaisseur de Couche 2 | $d_{2}$ | $6$ | m | Valeur par défaut |
| Largeur du mur en haut | $d_o$ | $0.5$ | m | Valeur par défaut |
| Accélération de la pesanteur | $g$ | $10$ | m/s² | Valeur par défaut |
| Charge volumique de Couche 1 au-dessus de l’eau souterraine | $\gamma_{1}$ | $21$ | kN/m³ | calculé |
| Charge volumique de Couche 2 au-dessus de l’eau souterraine | $\gamma_{2}$ | $22$ | kN/m³ | calculé |
| Coefficient de charge de la pression des terres due au sol et à la surcharge | $\gamma_{G,Q}$ | $1.35$ |  | Valeur par défaut |
| Coefficient de charge du poids, favorable, pour la rupture du sol de fondation et le glissement | $\gamma_{G,inf}$ | $1$ |  | Valeur par défaut |
| Coefficient de charge du poids, favorable, pour le basculement | $\gamma_{G,inf,1}$ | $0.9$ |  | Valeur par défaut |
| Coefficient de charge du poids, défavorable | $\gamma_{G,sup}$ | $1.35$ |  | Valeur par défaut |
| Coefficient de charge des charges variables autres que la pression des terres | $\gamma_Q$ | $1.5$ |  | Valeur par défaut |
| Charge volumique de Couche 1 sous l’eau souterraine | $\gamma_{g,1}$ | $22$ | kN/m³ | calculé |
| Charge volumique de Couche 2 sous l’eau souterraine | $\gamma_{g,2}$ | $23$ | kN/m³ | calculé |
| Part de la pression des terres au repos dans la pression des terres active majorée | $\mu$ | $0.5$ |  | Valeur par défaut |
| Degré de conformité Cisaillement dans le mur | $\alpha_{eff,V}$ | $6.96$ |  | calculé |
| Degré de conformité Compression excentrée dans le mur | $\alpha_{eff,M-N}$ | $2.38$ |  | calculé |
| Degré de conformité Résultante dans le noyau central | $\alpha_{eff,KW}$ | $1.11$ |  | calculé |
| Degré de conformité Basculement | $\alpha_{eff,KF}$ | $2.95$ |  | calculé |
| Degré de conformité Joint ouvert dans le mur | $\alpha_{eff,KL}$ | $2.22$ |  | calculé |
| Angle de frottement interne de Couche 1, caractéristique | $\varphi'_{k,1}$ | $32$ | ° | calculé |
| Angle de frottement interne de Couche 2, caractéristique | $\varphi'_{k,2}$ | $36$ | ° | calculé |
| Part des charges variables en service | $\psi$ | $1$ |  | Valeur par défaut |
| Surcharge permanente sur le terrain | $q_G$ | $0$ | kN/m² | Valeur par défaut |
| Surcharge variable sur le terrain | $q_Q$ | $10$ | kN/m² | Valeur par défaut |
| Profondeur de la base de la fondation sous le terrain à l’avant | $t$ | $1$ | m | Valeur par défaut |
| Épaisseur de la soudure d’angle, de chaque côté de la tôle | $a$ | $7$ | mm | Valeur par défaut |
| Distance au bord dans la tôle, en haut et en bas | $e_1$ | $40$ | mm | Valeur par défaut |
| Distance dans la tôle jusqu’à son extrémité | $e_2$ | $40$ | mm | Valeur par défaut |
| Distance dans l’âme jusqu’à l’extrémité de la poutre | $e_T$ | $40$ | mm | Valeur par défaut |
| Résistance à la traction du métal d’apport | $f_{uE}$ | $510$ | N/mm² | Valeur par défaut |
| Jeu entre la poutre et l’élément de construction porteur | $g$ | $10$ | mm | Valeur par défaut |
| Degré de conformité Cisaillement des boulons – GZT | $\alpha_{Fv,\text{GZT}}$ | $1.76$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $2.95$ |  | calculé |
| Degré de conformité Soudure d’angle – GZT | $\alpha_{Fw,\text{GZT}}$ | $3.80$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.80$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $2.84$ |  | calculé |
| Entraxe vertical des boulons | $p_1$ | $60$ | mm | Valeur par défaut |
| Boulons superposés | $n_1$ | $3$ |  | Valeur par défaut |
| Épaisseur du plat d’attache | $t$ | $10$ | mm | Valeur par défaut |
| Distance entre eux, le long du fil de la barre | $a_1$ | $85$ | mm | Valeur par défaut |
| Distance entre les rangées, perpendiculairement au fil de la barre | $a_2$ | $85$ | mm | Valeur par défaut |
| Des boulons extrêmes au bois de bout de la barre | $a_3$ | $85$ | mm | Valeur par défaut |
| Largeur du bois | $b$ | $60$ | mm | Valeur par défaut |
| Largeur du second bois ; s’il y en a deux, celle d’un seul | $b_2$ | $120$ | mm | Valeur par défaut |
| Diamètre des tiges | $d$ | $12$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Résistance à la traction des boulons | $f_{u,k}$ | $400$ | N/mm² | Valeur par défaut |
| Inclinaison entre la barre et le second bois | $\gamma$ | $90$ | ° | Valeur par défaut |
| Hauteur du bois | $h$ | $200$ | mm | Valeur par défaut |
| Hauteur du second bois, perpendiculairement à son fil | $h_2$ | $200$ | mm | Valeur par défaut |
| Degré de conformité Bois dans l’assemblage – GZT | $\alpha_{Hn,\text{GZT}}$ | $3.85$ |  | calculé |
| Degré de conformité Boulons dans le bois – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.58$ |  | calculé |
| Rangées superposées | $n_1$ | $2$ |  | Valeur par défaut |
| L’une derrière l’autre, parallèlement au fil | $n_2$ | $2$ |  | Valeur par défaut |
| Largeur de la colonne, en travers de la sablière basse | $b$ | $140$ | mm | Valeur par défaut |
| Largeur de la sablière basse | $b_2$ | $140$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Profondeur de la colonne, le long de la sablière basse | $h$ | $140$ | mm | Valeur par défaut |
| Hauteur de la sablière basse | $h_2$ | $140$ | mm | Valeur par défaut |
| Degré de conformité Compression entre les bois – GZT | $\alpha_{Fc90,\text{GZT}}$ | $1.23$ |  | calculé |
| Débord de la sablière basse à gauche de la colonne | $v_l$ | $200$ | mm | Valeur par défaut |
| Débord de la sablière basse à droite de la colonne | $v_r$ | $200$ | mm | Valeur par défaut |
| Largeur de la poutre | $b$ | $140$ | mm | Valeur par défaut |
| Largeur de la poutre en retombée, le long de la poutre | $b_2$ | $140$ | mm | Valeur par défaut |
| Profondeur du grugeage | $\Delta h$ | $40$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Hauteur de la poutre | $h$ | $240$ | mm | Valeur par défaut |
| Hauteur de la poutre en retombée | $h_2$ | $280$ | mm | Valeur par défaut |
| Longueur de l’appui, le long de la poutre | $l$ | $140$ | mm | Valeur par défaut |
| Degré de conformité Effort tranchant au grugeage – GZT | $\alpha_{Fv90,\text{GZT}}$ | $1.29$ |  | calculé |
| Degré de conformité Compression entre les bois – GZT | $\alpha_{Fc90,\text{GZT}}$ | $2.45$ |  | calculé |
| Du bord de l’appui jusqu’au coin du grugeage | $s$ | $10$ | mm | Valeur par défaut |
| Débord de la poutre au-delà de l’appui | $ü$ | $0$ | mm | Valeur par défaut |
| Débord de la poutre en retombée d’un côté de la poutre | $v_l$ | $400$ | mm | Valeur par défaut |
| Débord de la poutre en retombée de l’autre côté de la poutre | $v_r$ | $400$ | mm | Valeur par défaut |
| Débord de la membrure, de son extrémité à l’entaille | $a_v$ | $250$ | mm | Valeur par défaut |
| Largeur de la contrefiche | $b$ | $140$ | mm | Valeur par défaut |
| Largeur de la membrure | $b_2$ | $140$ | mm | Valeur par défaut |
| Inclinaison entre contrefiche et membrure | $\beta$ | $45$ | ° | Valeur par défaut |
| Hauteur de la contrefiche, perpendiculairement à son axe | $d$ | $160$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Hauteur de la membrure | $h$ | $200$ | mm | Valeur par défaut |
| Degré de conformité Compression à l’embrèvement – GZT | $\alpha_{Fca,\text{GZT}}$ | $1.17$ |  | calculé |
| Degré de conformité Membrure à l’embrèvement – GZT | $\alpha_{Fva,\text{GZT}}$ | $1.69$ |  | calculé |
| Profondeur de l’entaille | $t_v$ | $40$ | mm | Valeur par défaut |
| Largeur du béton sous la colonne, dans la direction des ailes | $B$ | $1500$ | mm | Valeur par défaut |
| Diamètre de la barre nervurée | $\varnothing_A$ | $20$ | mm | Valeur par défaut |
| Hauteur du béton sous la colonne | $H$ | $1000$ | mm | Valeur par défaut |
| Longueur du béton sous la colonne, dans la direction de l’âme | $L$ | $1500$ | mm | Valeur par défaut |
| Épaisseur de la soudure d’angle tout autour de la colonne | $a$ | $6$ | mm | Valeur par défaut |
| Largeur de la plaque d’assise, dans la direction des ailes | $b_p$ | $300$ | mm | Valeur par défaut |
| Distance des tiges d’ancrage au bord de la plaque d’assise, dans la direction de l’âme | $e_A$ | $50$ | mm | Valeur par défaut |
| Résistance à la compression du mortier, caractéristique | $f_{ck,m}$ | $50$ | N/mm² | Valeur par défaut |
| Résistance à la traction du métal d’apport | $f_{uE}$ | $510$ | N/mm² | Valeur par défaut |
| Longueur de la plaque d’assise, dans la direction de l’âme | $h_p$ | $400$ | mm | Valeur par défaut |
| Longueur des tiges d’ancrage dans le béton, droite | $l_v$ | $900$ | mm | Valeur par défaut |
| Coefficient de frottement entre la plaque d’assise et le mortier | $\mu$ | $0.2$ |  | Valeur par défaut |
| Tiges d’ancrage par côté de la colonne | $n_A$ | $2$ |  | Valeur par défaut |
| Degré de conformité Tiges d’ancrage en traction – GZT | $\alpha_{T,\text{GZT}}$ | $1.11$ |  | calculé |
| Degré de conformité Compression sous l’aile – GZT | $\alpha_{C,\text{GZT}}$ | $2.59$ |  | calculé |
| Degré de conformité Soudures d’angle au pied – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.69$ |  | calculé |
| Degré de conformité Effort tranchant au pied – GZT | $\alpha_{V,\text{GZT}}$ | $2.00$ |  | calculé |
| Degré de conformité Flexion de la plaque d’assise – GZT | $\alpha_{Mp,\text{GZT}}$ | $6.02$ |  | calculé |
| Écartement des tiges d’ancrage entre elles, le long de l’aile | $p_A$ | $150$ | mm | Valeur par défaut |
| Distance libre des tiges d’ancrage aux barres dans la fondation | $s_A$ | $0$ | mm | Valeur par défaut |
| Épaisseur de la plaque d’assise | $t$ | $30$ | mm | Valeur par défaut |
| Épaisseur du joint de mortier | $t_m$ | $30$ | mm | Valeur par défaut |
| Diamètre des barres à travers le joint | $\varnothing$ | $12$ | mm | Valeur par défaut |
| Hauteur du béton sous le joint | $H$ | $500$ | mm | Valeur par défaut |
| Largeur de la bande pour laquelle valent les forces | $b$ | $1000$ | mm | Valeur par défaut |
| Enrobage latéral des barres | $c$ | $35$ | mm | Valeur par défaut |
| Épaisseur du joint, dans la direction de V | $d$ | $250$ | mm | Valeur par défaut |
| Longueur des barres au-dessus du joint | $l_o$ | $650$ | mm | Valeur par défaut |
| Longueur des barres sous le joint | $l_u$ | $300$ | mm | Valeur par défaut |
| Degré de conformité Effort normal et moment dans le joint – GZT | $\alpha_{MN,\text{GZT}}$ | $1.86$ |  | calculé |
| Degré de conformité Cisaillement dans le joint – GZT | $\alpha_{V,\text{GZT}}$ | $5.95$ |  | calculé |
| Degré de conformité Longueur des barres – GZT | $\alpha_{l,\text{GZT}}$ | $1.24$ |  | calculé |
| Distance entre les barres, de centre à centre | $s$ | $150$ | mm | Valeur par défaut |
| Largeur du béton sous la colonne, le long de b | $B$ | $500$ | mm | Valeur par défaut |
| Hauteur du béton sous la colonne | $H$ | $500$ | mm | Valeur par défaut |
| Longueur du béton sous la colonne, le long de h | $L$ | $500$ | mm | Valeur par défaut |
| Résistance du pied de poteau contre l’effort tranchant | $V_{R,d}$ | $12$ | kN | Valeur par défaut |
| Résistance du pied de poteau à la traction | $Z_{R,d}$ | $20$ | kN | Valeur par défaut |
| Largeur de la colonne | $b$ | $140$ | mm | Valeur par défaut |
| Largeur de la plaque d’assise, le long de b | $b_p$ | $180$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $0.8$ |  | Valeur par défaut |
| Résistance à la compression du mortier, caractéristique | $f_{ck,m}$ | $50$ | N/mm² | Valeur par défaut |
| Profondeur de la colonne | $h$ | $140$ | mm | Valeur par défaut |
| Longueur de la plaque d’assise, le long de h | $h_p$ | $180$ | mm | Valeur par défaut |
| Degré de conformité Compression sur mortier et béton – GZT | $\alpha_{N,\text{GZT}}$ | $5.01$ |  | calculé |
| Degré de conformité Compression dans le bois – GZT | $\alpha_{Fc,\text{GZT}}$ | $1.89$ |  | calculé |
| Degré de conformité Effort tranchant et soulèvement au bois – GZT | $\alpha_{V,\text{GZT}}$ | $2.40$ |  | calculé |
| Degré de conformité Effort tranchant et soulèvement au bois – Soulèvement par le vent | $\alpha_{V,\text{Wind hebt ab}}$ | $1.11$ |  | calculé |
| Épaisseur de la plaque d’assise | $t$ | $15$ | mm | Valeur par défaut |
| Épaisseur du joint de mortier | $t_m$ | $20$ | mm | Valeur par défaut |
| Épaisseur des soudures d’angle sur l’âme de la poutre | $a_w$ | $4$ | mm | Valeur par défaut |
| Épaisseur des soudures d’angle sur les ailes de la poutre | $a_f$ | $6$ | mm | Valeur par défaut |
| Contrainte longitudinale de compression dans la colonne au nœud, rapportée à f\_y/γ\_M1 | $\eta_S$ | $1$ |  | Valeur par défaut |
| Résistance à la traction du métal d’apport | $f_{uE}$ | $510$ | N/mm² | Valeur par défaut |
| Degré de conformité Soudure d’angle sur l’aile – GZT | $\alpha_{Ff,\text{GZT}}$ | $1.97$ |  | calculé |
| Degré de conformité Flexion dans le nœud – GZT | $\alpha_{M,\text{GZT}}$ | $1.52$ |  | calculé |
| Degré de conformité Panneau d’âme de la colonne – GZT | $\alpha_{VKn,\text{GZT}}$ | $1.70$ |  | calculé |
| Degré de conformité Soudure d’angle sur l’âme – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.14$ |  | calculé |
| Largeur des couvre-joints extérieurs sur l’aile | $b_L$ | $150$ | mm | Valeur par défaut |
| Distance à l’extrémité des couvre-joints et du profilé, sur l’âme aussi en haut et en bas | $e_1$ | $40$ | mm | Valeur par défaut |
| Intervalle entre les deux poutres | $g$ | $10$ | mm | Valeur par défaut |
| Boulons en file sur l’âme, d’un côté du joint | $m_w$ | $2$ |  | Valeur par défaut |
| Boulons en file sur l’aile, dans chacune des deux files d’un côté | $n_f$ | $3$ |  | Valeur par défaut |
| Boulons superposés sur l’âme | $n_w$ | $3$ |  | Valeur par défaut |
| Degré de conformité Cisaillement des boulons – GZT | $\alpha_{Fv,\text{GZT}}$ | $2.78$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $3.69$ |  | calculé |
| Degré de conformité Traction dans l’aile au joint – GZT | $\alpha_{Nf,\text{GZT}}$ | $1.80$ |  | calculé |
| Degré de conformité Compression dans les couvre-joints – GZT | $\alpha_{NL,\text{GZT}}$ | $2.78$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.86$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $2.28$ |  | calculé |
| Entraxe des boulons en file, sur l’aile et sur l’âme | $p_1$ | $60$ | mm | Valeur par défaut |
| Entraxe vertical des boulons sur l’âme | $p_z$ | $70$ | mm | Valeur par défaut |
| Épaisseur des couvre-joints extérieurs sur l’aile | $t_L$ | $12$ | mm | Valeur par défaut |
| Épaisseur d’un couvre-joint sur l’âme | $t_S$ | $8$ | mm | Valeur par défaut |
| Distance entre les deux files sur l’aile, perpendiculairement à l’âme | $w$ | $90$ | mm | Valeur par défaut |
| Largeur des couvre-joints extérieurs sur l’aile | $b_L$ | $200$ | mm | Valeur par défaut |
| Distance à l’extrémité des couvre-joints et du profilé, sur l’âme aussi en haut et en bas | $e_1$ | $40$ | mm | Valeur par défaut |
| Boulons en file sur l’âme, d’un côté du joint | $m_w$ | $2$ |  | Valeur par défaut |
| Boulons en file sur l’aile, dans chacune des deux files d’un côté | $n_f$ | $3$ |  | Valeur par défaut |
| Boulons superposés sur l’âme | $n_w$ | $2$ |  | Valeur par défaut |
| Degré de conformité Cisaillement des boulons – GZT | $\alpha_{Fv,\text{GZT}}$ | $4.10$ |  | calculé |
| Degré de conformité Cisaillement des boulons – Soulèvement par le vent | $\alpha_{Fv,\text{Wind hebt ab}}$ | $5.67$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $6.38$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – Soulèvement par le vent | $\alpha_{sig,\text{Wind hebt ab}}$ | $10.34$ |  | calculé |
| Degré de conformité Traction dans l’aile au joint – GZT | $\alpha_{Nf,\text{GZT}}$ | $6.04$ |  | calculé |
| Degré de conformité Traction dans l’aile au joint – Soulèvement par le vent | $\alpha_{Nf,\text{Wind hebt ab}}$ | $7.43$ |  | calculé |
| Degré de conformité Contact au joint – GZT | $\alpha_{NK,\text{GZT}}$ | $3.30$ |  | calculé |
| Degré de conformité Compression dans les couvre-joints – GZT | $\alpha_{NL,\text{GZT}}$ | $6.10$ |  | calculé |
| Degré de conformité Compression dans les couvre-joints – Soulèvement par le vent | $\alpha_{NL,\text{Wind hebt ab}}$ | $13.18$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $4.69$ |  | calculé |
| Degré de conformité Pression latérale – Soulèvement par le vent | $\alpha_{Fb,\text{Wind hebt ab}}$ | $5.27$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $4.52$ |  | calculé |
| Degré de conformité Rupture à travers les trous – Soulèvement par le vent | $\alpha_{net,\text{Wind hebt ab}}$ | $5.07$ |  | calculé |
| Entraxe des boulons en file, sur l’aile et sur l’âme | $p_1$ | $60$ | mm | Valeur par défaut |
| Entraxe vertical des boulons sur l’âme | $p_z$ | $50$ | mm | Valeur par défaut |
| Épaisseur des couvre-joints extérieurs sur l’aile | $t_L$ | $12$ | mm | Valeur par défaut |
| Épaisseur d’un couvre-joint sur l’âme | $t_S$ | $8$ | mm | Valeur par défaut |
| Distance entre les deux files sur l’aile, perpendiculairement à l’âme | $w$ | $110$ | mm | Valeur par défaut |
| Entraxe entre elles, parallèlement au fil | $a_1$ | $85$ | mm | Valeur par défaut |
| Entraxe des rangées perpendiculairement au fil | $a_2$ | $50$ | mm | Valeur par défaut |
| Des premières broches au bois de bout | $a_3$ | $85$ | mm | Valeur par défaut |
| Largeur du bois | $b$ | $160$ | mm | Valeur par défaut |
| Diamètre des tiges | $d$ | $12$ | mm | Valeur par défaut |
| Distance dans la tôle jusqu’à son extrémité | $e_x$ | $40$ | mm | Valeur par défaut |
| Distance au bord dans la tôle, en haut et en bas | $e_z$ | $40$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Résistance à la traction de la broche | $f_{u,k}$ | $360$ | N/mm² | Valeur par défaut |
| Hauteur du bois | $h$ | $240$ | mm | Valeur par défaut |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $4.43$ |  | calculé |
| Degré de conformité Bois dans l’assemblage – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.34$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $10.25$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $3.77$ |  | calculé |
| Degré de conformité Broches dans le bois – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.21$ |  | calculé |
| Rangées superposées | $n_1$ | $3$ |  | Valeur par défaut |
| Largeur d’une fente | $s$ | $10$ | mm | Valeur par défaut |
| L’une derrière l’autre, parallèlement au fil | $n_2$ | $4$ |  | Valeur par défaut |
| Épaisseur d’une tôle insérée | $t$ | $8$ | mm | Valeur par défaut |
| De l’articulation au bois de bout | $u$ | $20$ | mm | Valeur par défaut |
| Résistance au flambage d’une vis dans le bois, en valeur de dimensionnement | $R_{k,d}$ | $7$ | kN | Valeur par défaut |
| Résistance en traction d’une vis, en valeur de dimensionnement | $R_{t,d}$ | $12$ | kN | Valeur par défaut |
| Distance minimale du bois de bout au centre du filetage | $a_{e,min}$ | $40$ | mm | Valeur par défaut |
| Distance minimale entre deux vis qui se croisent | $a_{x,min}$ | $12$ | mm | Valeur par défaut |
| Entraxe des vis de même direction, côte à côte | $a_y$ | $56$ | mm | Valeur par défaut |
| Entraxe des rangées superposées, mesuré dans le joint | $a_z$ | $70$ | mm | Valeur par défaut |
| Inclinaison entre la vis et l’axe de la poutre secondaire | $\alpha$ | $45$ | ° | Valeur par défaut |
| Largeur de la poutre secondaire | $b$ | $140$ | mm | Valeur par défaut |
| Largeur de la poutre principale | $b_2$ | $140$ | mm | Valeur par défaut |
| Distance entre les deux vis d’une paire, là où elles se croisent | $c$ | $12$ | mm | Valeur par défaut |
| Diamètre nominal des vis | $d$ | $8$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Hauteur de la poutre secondaire | $h$ | $200$ | mm | Valeur par défaut |
| Hauteur de la poutre principale | $h_2$ | $240$ | mm | Valeur par défaut |
| Filetage dans la poutre secondaire, le long de la vis | $l_1$ | $120$ | mm | Valeur par défaut |
| Filetage dans la poutre principale, le long de la vis | $l_2$ | $120$ | mm | Valeur par défaut |
| Degré de conformité Filetage dans le bois – GZT | $\alpha_{Rax,\text{GZT}}$ | $1.46$ |  | calculé |
| Degré de conformité Traction et flambage des vis – GZT | $\alpha_{Rt,\text{GZT}}$ | $1.65$ |  | calculé |
| Du haut de la poutre principale au haut de la poutre secondaire | $o$ | $0$ | mm | Valeur par défaut |
| Paires superposées | $n_z$ | $1$ |  | Valeur par défaut |
| Paires côte à côte | $n_y$ | $2$ |  | Valeur par défaut |
| Entraxe entre elles, parallèlement au fil | $a_1$ | $40$ | mm | Valeur par défaut |
| Entraxe des rangées perpendiculairement au fil | $a_2$ | $20$ | mm | Valeur par défaut |
| Des premières broches au bois de bout | $a_3$ | $60$ | mm | Valeur par défaut |
| Largeur du bois | $b$ | $120$ | mm | Valeur par défaut |
| Diamètre des tiges | $d$ | $4$ | mm | Valeur par défaut |
| Diamètre des trous dans la tôle | $d_0$ | $5$ | mm | Valeur par défaut |
| Distance dans la tôle jusqu’à son extrémité | $e_x$ | $10$ | mm | Valeur par défaut |
| Distance au bord dans la tôle, en haut et en bas | $e_z$ | $10$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Résistance à la traction des clous, au moins | $f_{u,k}$ | $600$ | N/mm² | Valeur par défaut |
| Hauteur du bois | $h$ | $200$ | mm | Valeur par défaut |
| Longueur d’un clou | $l$ | $50$ | mm | Valeur par défaut |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $3.38$ |  | calculé |
| Degré de conformité Bois dans l’assemblage – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.35$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $7.40$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $3.67$ |  | calculé |
| Degré de conformité Clous dans le bois – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.97$ |  | calculé |
| Entraxe des trous dans la tôle, dans les deux directions | $a_L$ | $20$ | mm | Valeur par défaut |
| Rangées superposées | $n_1$ | $5$ |  | Valeur par défaut |
| L’une derrière l’autre, parallèlement au fil | $n_2$ | $4$ |  | Valeur par défaut |
| Épaisseur d’une tôle | $t$ | $2$ | mm | Valeur par défaut |
| De l’articulation au bois de bout | $u$ | $5$ | mm | Valeur par défaut |
| Entraxe entre elles, parallèlement au fil | $a_1$ | $40$ | mm | Valeur par défaut |
| Entraxe des rangées perpendiculairement au fil | $a_2$ | $20$ | mm | Valeur par défaut |
| Des premières broches au bois de bout | $a_3$ | $60$ | mm | Valeur par défaut |
| Largeur du bois | $b$ | $100$ | mm | Valeur par défaut |
| Diamètre des tiges | $d$ | $4$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Résistance à la traction des clous, au moins | $f_{u,k}$ | $600$ | N/mm² | Valeur par défaut |
| Hauteur du bois | $h$ | $200$ | mm | Valeur par défaut |
| Longueur d’un clou | $l$ | $100$ | mm | Valeur par défaut |
| Degré de conformité Bois dans l’assemblage – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.61$ |  | calculé |
| Degré de conformité Clous dans le bois – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.35$ |  | calculé |
| Rangées superposées | $n_1$ | $6$ |  | Valeur par défaut |
| L’une derrière l’autre, parallèlement au fil | $n_2$ | $4$ |  | Valeur par défaut |
| Épaisseur d’un couvre-joint | $t_L$ | $40$ | mm | Valeur par défaut |
| Du milieu de l’aboutage au bois de bout | $u$ | $0$ | mm | Valeur par défaut |
| Résistance à la traction le long de la poutre secondaire | $R_{N,k}$ | $0$ | kN | Valeur par défaut |
| Résistance à une charge vers le bas | $R_{ab,k}$ | $20$ | kN | Valeur par défaut |
| Résistance au soulèvement | $R_{auf,k}$ | $0$ | kN | Valeur par défaut |
| Largeur de la poutre secondaire | $b$ | $100$ | mm | Valeur par défaut |
| Largeur de la poutre principale | $b_2$ | $140$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Hauteur de la poutre secondaire | $h$ | $200$ | mm | Valeur par défaut |
| Hauteur de la poutre principale | $h_2$ | $240$ | mm | Valeur par défaut |
| Hauteur du sabot de charpente, depuis le fond | $h_S$ | $150$ | mm | Valeur par défaut |
| Degré de conformité Ferrure selon fiche technique – GZT | $\alpha_{Rp,\text{GZT}}$ | $1.47$ |  | calculé |
| Du haut de la poutre principale au haut de la poutre secondaire | $o$ | $0$ | mm | Valeur par défaut |
| Du bas de la poutre secondaire au clou le plus haut | $z_o$ | $130$ | mm | Valeur par défaut |
| Du bas de la poutre secondaire au clou le plus bas | $z_u$ | $20$ | mm | Valeur par défaut |
| Résistance du renforcement contre la traction perpendiculaire au fil, en valeur de dimensionnement | $R_{90,d}$ | $5$ | kN | Valeur par défaut |
| Résistance d’une équerre le long du bois supérieur | $R_{H,k}$ | $4$ | kN | Valeur par défaut |
| Résistance d’une équerre au soulèvement | $R_{auf,k}$ | $6$ | kN | Valeur par défaut |
| Largeur du bois supérieur | $b$ | $100$ | mm | Valeur par défaut |
| Largeur du bois inférieur | $b_2$ | $140$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Hauteur du bois supérieur | $h$ | $200$ | mm | Valeur par défaut |
| Hauteur du bois inférieur | $h_2$ | $200$ | mm | Valeur par défaut |
| Degré de conformité Ferrure selon fiche technique – Soulèvement par le vent | $\alpha_{Rp,\text{Wind hebt ab}}$ | $1.28$ |  | calculé |
| Degré de conformité Compression entre les bois – Pleine charge | $\alpha_{Nc,\text{Volle Last}}$ | $2.22$ |  | calculé |
| Degré de conformité Traction perpendiculaire au fil dans le bois – Soulèvement par le vent | $\alpha_{Ft90,\text{Wind hebt ab}}$ | $1.59$ |  | calculé |
| Du joint entre les bois au clou le plus haut | $z_o$ | $80$ | mm | Valeur par défaut |
| Profondeur à laquelle les clous pénètrent d’en haut dans le bois inférieur | $z_u$ | $60$ | mm | Valeur par défaut |
| Largeur du béton, perpendiculairement à la poutre | $B$ | $1000$ | mm | Valeur par défaut |
| Hauteur du béton sous la plaque d’appui | $H$ | $1000$ | mm | Valeur par défaut |
| Distance entre la plaque d’appui et le bord avant du béton | $a_R$ | $40$ | mm | Valeur par défaut |
| Largeur de la plaque d’appui, perpendiculairement à la poutre | $b_p$ | $200$ | mm | Valeur par défaut |
| Profondeur du béton, le long de la poutre | $d$ | $250$ | mm | Valeur par défaut |
| Résistance à la compression du mortier, caractéristique | $f_{ck,m}$ | $50$ | N/mm² | Valeur par défaut |
| Longueur de la plaque d’appui, le long de la poutre | $l_p$ | $150$ | mm | Valeur par défaut |
| Coefficient de frottement entre la plaque d’appui et le mortier | $\mu$ | $0.2$ |  | Valeur par défaut |
| Degré de conformité Pression sous la plaque d’appui – GZT | $\alpha_{N,\text{GZT}}$ | $2.21$ |  | calculé |
| Degré de conformité Force le long de la poutre – GZT | $\alpha_{V,\text{GZT}}$ | $4.00$ |  | calculé |
| Degré de conformité Âme au-dessus de l’appui – GZT | $\alpha_{Fcw,\text{GZT}}$ | $3.77$ |  | calculé |
| Épaisseur de la plaque d’appui | $t$ | $20$ | mm | Valeur par défaut |
| Épaisseur du joint de mortier | $t_m$ | $20$ | mm | Valeur par défaut |
| De combien la poutre se prolonge derrière la plaque d’appui | $ü$ | $0$ | mm | Valeur par défaut |
| Largeur du béton sous la colonne, dans la direction des ailes | $B$ | $1200$ | mm | Valeur par défaut |
| Hauteur du béton sous la colonne | $H$ | $500$ | mm | Valeur par défaut |
| Longueur du béton sous la colonne, dans la direction de l’âme | $L$ | $1200$ | mm | Valeur par défaut |
| Épaisseur de la soudure d’angle tout autour de la colonne | $a$ | $6$ | mm | Valeur par défaut |
| Largeur de la plaque d’assise, dans la direction des ailes | $b_p$ | $300$ | mm | Valeur par défaut |
| Résistance à la compression du mortier, caractéristique | $f_{ck,m}$ | $50$ | N/mm² | Valeur par défaut |
| Résistance à la traction du métal d’apport | $f_{uE}$ | $510$ | N/mm² | Valeur par défaut |
| Longueur de la plaque d’assise, dans la direction de l’âme | $h_p$ | $300$ | mm | Valeur par défaut |
| Coefficient de frottement entre la plaque d’assise et le mortier | $\mu$ | $0.2$ |  | Valeur par défaut |
| Degré de conformité Compression sous la plaque d’assise – GZT | $\alpha_{N,\text{GZT}}$ | $1.39$ |  | calculé |
| Degré de conformité Soudures d’angle au pied – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.52$ |  | calculé |
| Degré de conformité Effort tranchant au pied – GZT | $\alpha_{V,\text{GZT}}$ | $5.50$ |  | calculé |
| Épaisseur de la plaque d’assise | $t$ | $25$ | mm | Valeur par défaut |
| Épaisseur du joint de mortier | $t_m$ | $30$ | mm | Valeur par défaut |
| Épaisseur de la soudure d’angle, de chaque côté de la tôle | $a$ | $6$ | mm | Valeur par défaut |
| Distance au bord dans la tôle, en haut et en bas | $e_1$ | $40$ | mm | Valeur par défaut |
| Distance dans la tôle jusqu’à son extrémité | $e_2$ | $40$ | mm | Valeur par défaut |
| Distance dans l’âme jusqu’à l’extrémité de la poutre | $e_T$ | $40$ | mm | Valeur par défaut |
| Résistance à la traction du métal d’apport | $f_{uE}$ | $510$ | N/mm² | Valeur par défaut |
| Jeu entre la poutre et l’élément de construction porteur | $g$ | $10$ | mm | Valeur par défaut |
| Degré de conformité Cisaillement des boulons – ELU : Charge utile, L2 au début | $\alpha_{Fv,\text{GZT: Nutzlast, L2 am Anfang}}$ | $2.00$ |  | calculé |
| Degré de conformité Cisaillement des boulons – ELU : Charge utile, L2 à la fin | $\alpha_{Fv,\text{GZT: Nutzlast, L2 am Ende}}$ | $2.00$ |  | calculé |
| Degré de conformité Cisaillement des boulons – ELU : charges permanentes seules, L2 au début | $\alpha_{Fv,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $5.17$ |  | calculé |
| Degré de conformité Cisaillement des boulons – ELU : charges permanentes seules, L2 à la fin | $\alpha_{Fv,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $5.17$ |  | calculé |
| Degré de conformité Cisaillement des boulons – ELU favorable : Charge utile, L2 au début | $\alpha_{Fv,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $2.38$ |  | calculé |
| Degré de conformité Cisaillement des boulons – ELU favorable : Charge utile, L2 à la fin | $\alpha_{Fv,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $2.38$ |  | calculé |
| Degré de conformité Cisaillement des boulons – ELU favorable : charges permanentes seules, L2 au début | $\alpha_{Fv,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $8.72$ |  | calculé |
| Degré de conformité Cisaillement des boulons – ELU favorable : charges permanentes seules, L2 à la fin | $\alpha_{Fv,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $8.72$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU : Charge utile, L2 au début | $\alpha_{sig,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.35$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU : Charge utile, L2 à la fin | $\alpha_{sig,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.35$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU : charges permanentes seules, L2 au début | $\alpha_{sig,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $8.65$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU : charges permanentes seules, L2 à la fin | $\alpha_{sig,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $8.65$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU favorable : Charge utile, L2 au début | $\alpha_{sig,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $3.98$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU favorable : Charge utile, L2 à la fin | $\alpha_{sig,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $3.98$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU favorable : charges permanentes seules, L2 au début | $\alpha_{sig,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $14.60$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – ELU favorable : charges permanentes seules, L2 à la fin | $\alpha_{sig,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $14.60$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU : Charge utile, L2 au début | $\alpha_{Fw,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.70$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU : Charge utile, L2 à la fin | $\alpha_{Fw,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.70$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU : charges permanentes seules, L2 au début | $\alpha_{Fw,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $9.55$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU : charges permanentes seules, L2 à la fin | $\alpha_{Fw,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $9.55$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU favorable : Charge utile, L2 au début | $\alpha_{Fw,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $4.39$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU favorable : Charge utile, L2 à la fin | $\alpha_{Fw,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $4.39$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU favorable : charges permanentes seules, L2 au début | $\alpha_{Fw,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $16.12$ |  | calculé |
| Degré de conformité Soudure d’angle – ELU favorable : charges permanentes seules, L2 à la fin | $\alpha_{Fw,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $16.12$ |  | calculé |
| Degré de conformité Pression latérale – ELU : Charge utile, L2 au début | $\alpha_{Fb,\text{GZT: Nutzlast, L2 am Anfang}}$ | $2.04$ |  | calculé |
| Degré de conformité Pression latérale – ELU : Charge utile, L2 à la fin | $\alpha_{Fb,\text{GZT: Nutzlast, L2 am Ende}}$ | $2.04$ |  | calculé |
| Degré de conformité Pression latérale – ELU : charges permanentes seules, L2 au début | $\alpha_{Fb,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $5.27$ |  | calculé |
| Degré de conformité Pression latérale – ELU : charges permanentes seules, L2 à la fin | $\alpha_{Fb,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $5.27$ |  | calculé |
| Degré de conformité Pression latérale – ELU favorable : Charge utile, L2 au début | $\alpha_{Fb,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $2.42$ |  | calculé |
| Degré de conformité Pression latérale – ELU favorable : Charge utile, L2 à la fin | $\alpha_{Fb,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $2.42$ |  | calculé |
| Degré de conformité Pression latérale – ELU favorable : charges permanentes seules, L2 au début | $\alpha_{Fb,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $8.90$ |  | calculé |
| Degré de conformité Pression latérale – ELU favorable : charges permanentes seules, L2 à la fin | $\alpha_{Fb,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $8.90$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU : Charge utile, L2 au début | $\alpha_{net,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.22$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU : Charge utile, L2 à la fin | $\alpha_{net,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.22$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU : charges permanentes seules, L2 au début | $\alpha_{net,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $8.33$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU : charges permanentes seules, L2 à la fin | $\alpha_{net,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $8.33$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU favorable : Charge utile, L2 au début | $\alpha_{net,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $3.83$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU favorable : Charge utile, L2 à la fin | $\alpha_{net,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $3.83$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU favorable : charges permanentes seules, L2 au début | $\alpha_{net,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $14.05$ |  | calculé |
| Degré de conformité Rupture à travers les trous – ELU favorable : charges permanentes seules, L2 à la fin | $\alpha_{net,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $14.05$ |  | calculé |
| Entraxe vertical des boulons | $p_1$ | $60$ | mm | Valeur par défaut |
| Boulons superposés | $n_1$ | $3$ |  | Valeur par défaut |
| Épaisseur du plat d’attache | $t$ | $10$ | mm | Valeur par défaut |
| Épaisseur de la soudure d’angle, de chaque côté de la tôle | $a$ | $4$ | mm | Valeur par défaut |
| Inclinaison entre la barre et la soudure | $\alpha$ | $45$ | ° | Valeur par défaut |
| Boulons en file | $n$ | $3$ |  | Valeur par défaut |
| Largeur de la tôle à son extrémité, perpendiculairement à la barre | $b_K$ | $120$ | mm | Valeur par défaut |
| Distance au bord, à l’extrémité de la barre | $e_1$ | $40$ | mm | Valeur par défaut |
| Distance dans la tôle jusqu’à son extrémité | $e_K$ | $40$ | mm | Valeur par défaut |
| De la ligne de système au milieu de la soudure, le long de la soudure | $e_N$ | $0$ | mm | Valeur par défaut |
| Résistance à la traction du métal d’apport | $f_{uE}$ | $510$ | N/mm² | Valeur par défaut |
| De la soudure à l’extrémité de la barre, sur la ligne de système | $g$ | $60$ | mm | Valeur par défaut |
| Longueur de la soudure | $l_K$ | $260$ | mm | Valeur par défaut |
| Degré de conformité Cisaillement des boulons – GZT | $\alpha_{Fv,\text{GZT}}$ | $1.89$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $3.59$ |  | calculé |
| Degré de conformité Soudure d’angle – GZT | $\alpha_{Fw,\text{GZT}}$ | $3.92$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.96$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $2.16$ |  | calculé |
| Entraxe des boulons le long de la barre | $p_1$ | $60$ | mm | Valeur par défaut |
| Épaisseur du gousset | $t$ | $10$ | mm | Valeur par défaut |
| Du dos de la cornière aux boulons | $w$ | $45$ | mm | Valeur par défaut |
| Épaisseur de la soudure d’angle, de chaque côté de l’âme | $a$ | $4$ | mm | Valeur par défaut |
| Distance au bord dans la platine d’about, en haut et en bas | $e_1$ | $40$ | mm | Valeur par défaut |
| Distance au bord dans la platine d’about, sur le côté | $e_2$ | $40$ | mm | Valeur par défaut |
| Résistance à la traction du métal d’apport | $f_{uE}$ | $510$ | N/mm² | Valeur par défaut |
| Degré de conformité Cisaillement des boulons – GZT | $\alpha_{Fv,\text{GZT}}$ | $3.76$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $1.85$ |  | calculé |
| Degré de conformité Soudure d’angle – GZT | $\alpha_{Fw,\text{GZT}}$ | $2.61$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $5.04$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $3.79$ |  | calculé |
| Entraxe vertical des boulons | $p_1$ | $60$ | mm | Valeur par défaut |
| Boulons superposés, par côté de l’âme | $n_1$ | $3$ |  | Valeur par défaut |
| Épaisseur de la platine d’about | $t$ | $10$ | mm | Valeur par défaut |
| Distance entre les deux files verticales, perpendiculairement à l’âme | $w$ | $110$ | mm | Valeur par défaut |
| Distance au bord dans la cornière en haut et en bas | $e_1$ | $40$ | mm | Valeur par défaut |
| Jeu entre la poutre et l’élément de construction porteur | $g$ | $10$ | mm | Valeur par défaut |
| Degré de conformité Cisaillement des boulons – GZT | $\alpha_{Fv,\text{GZT}}$ | $2.21$ |  | calculé |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $3.77$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.22$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $2.13$ |  | calculé |
| Entraxe vertical des boulons | $p_1$ | $60$ | mm | Valeur par défaut |
| Boulons l’un au-dessus de l’autre, dans chaque côté | $n_1$ | $3$ |  | Valeur par défaut |
| Du dos de la cornière aux boulons dans l’âme de la poutre | $w_1$ | $55$ | mm | Valeur par défaut |
| Du dos de la cornière aux boulons sur l’élément de construction porteur | $w_2$ | $55$ | mm | Valeur par défaut |
| Entraxe entre elles, parallèlement au fil | $a_1$ | $115$ | mm | Valeur par défaut |
| Entraxe des rangées perpendiculairement au fil | $a_2$ | $65$ | mm | Valeur par défaut |
| Des premières broches au bois de bout | $a_3$ | $115$ | mm | Valeur par défaut |
| Largeur du bois | $b$ | $120$ | mm | Valeur par défaut |
| Diamètre des tiges | $d$ | $16$ | mm | Valeur par défaut |
| Distance dans la tôle jusqu’à son extrémité | $e_x$ | $40$ | mm | Valeur par défaut |
| Distance au bord dans la tôle, en haut et en bas | $e_z$ | $40$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Résistance à la traction des boulons | $f_{u,k}$ | $400$ | N/mm² | Valeur par défaut |
| Hauteur du bois | $h$ | $200$ | mm | Valeur par défaut |
| Degré de conformité Contrainte dans la tôle – GZT | $\alpha_{sig,\text{GZT}}$ | $9.80$ |  | calculé |
| Degré de conformité Bois dans l’assemblage – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.49$ |  | calculé |
| Degré de conformité Pression latérale – GZT | $\alpha_{Fb,\text{GZT}}$ | $15.67$ |  | calculé |
| Degré de conformité Rupture à travers les trous – GZT | $\alpha_{net,\text{GZT}}$ | $8.15$ |  | calculé |
| Degré de conformité Boulons dans le bois – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.05$ |  | calculé |
| Rangées superposées | $n_1$ | $2$ |  | Valeur par défaut |
| L’une derrière l’autre, parallèlement au fil | $n_2$ | $3$ |  | Valeur par défaut |
| Épaisseur d’une tôle | $t$ | $8$ | mm | Valeur par défaut |
| De l’articulation au bois de bout | $u$ | $20$ | mm | Valeur par défaut |
| Entraxe entre elles, parallèlement au fil | $a_1$ | $115$ | mm | Valeur par défaut |
| Entraxe des rangées perpendiculairement au fil | $a_2$ | $65$ | mm | Valeur par défaut |
| Des premières broches au bois de bout | $a_3$ | $115$ | mm | Valeur par défaut |
| Largeur du bois | $b$ | $120$ | mm | Valeur par défaut |
| Diamètre des tiges | $d$ | $16$ | mm | Valeur par défaut |
| Coefficient d’humidité du bois | $\eta_w$ | $1$ |  | Valeur par défaut |
| Résistance à la traction des boulons | $f_{u,k}$ | $400$ | N/mm² | Valeur par défaut |
| Hauteur du bois | $h$ | $200$ | mm | Valeur par défaut |
| Degré de conformité Bois dans l’assemblage – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.63$ |  | calculé |
| Degré de conformité Boulons dans le bois – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.40$ |  | calculé |
| Rangées superposées | $n_1$ | $2$ |  | Valeur par défaut |
| L’une derrière l’autre, parallèlement au fil | $n_2$ | $3$ |  | Valeur par défaut |
| Épaisseur d’un couvre-joint | $t_L$ | $80$ | mm | Valeur par défaut |
| Du milieu de l’aboutage au bois de bout | $u$ | $0$ | mm | Valeur par défaut |
