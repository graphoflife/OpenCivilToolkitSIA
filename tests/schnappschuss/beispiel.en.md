# Beispiel

890 calculations carried out, 1061 values determined.

## Derivation

### Concrete: C30/37

**Characteristic cylinder compressive strength** *(SIA 262:2025, 3.1.2.2.1, table 3)*

$$
f_{ck} = 30\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Coefficient accounting for the reduction in strength** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right] = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{30\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] = 1
$$

**Coefficient for the duration of the action** *(SIA 262:2025, 4.2.1.3)*

$$
\eta_t = 1
$$

**Partial factor for concrete** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_c = 1.5
$$

**Design value of the concrete compressive strength** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c} = \frac{1 \cdot 1 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Strain at the end of the ascending branch** *(SIA 262:2025, 4.2.1.4, table 8)*

$$
\varepsilon_{c1d} = 2\,\text{‰}
$$

**Ultimate strain of concrete** *(SIA 262:2025, 4.2.1.4, table 8)*

$$
\varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Coefficient for the modulus of elasticity depending on the aggregate** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
k_E = 10000
$$

**Mean value of the cylinder compressive strength** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 30\,\mathrm{N}/\mathrm{mm}^{2} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 38\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Mean value of the modulus of elasticity** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} = 10000 \cdot \sqrt[3]{38} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{cm}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Design value of the limiting shear stress** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} = \frac{0.3 \cdot \sqrt{30}}{1.5} = 1.1\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Mean value of the tensile strength** *(SIA 262:2025, 3.1.2.2.4, table 3)*

$$
f_{ctm} = 2.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Partial factor for the modulus of elasticity, compression members with second-order effects** *(SIA 262:2025, 4.2.1.17)*

$$
\gamma_{cE} = 1.2
$$

**Design value of the modulus of elasticity** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}} = \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{1.2} = 28016\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Density of reinforced concrete**

$$
\rho_{sb} = 2500\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Density of concrete, unreinforced**

$$
\rho_c = 2400\,\mathrm{kg}/\mathrm{m}^{3}
$$

### Reinforcing steel: B500B

**Modulus of elasticity of reinforcing steel** *(SIA 262:2025, 3.2.2.4)*

$$
E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Characteristic yield strength** *(SIA 262:2025, 3.2.2.2, table 5)*

$$
f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Partial factor for reinforcing steel** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_s = 1.15
$$

**Design value of the yield strength** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Characteristic yield strength in compression** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
f_{yk}^{-} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Design value of the yield strength in compression** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Design value of the strain at maximum load** *(SIA 262:2025, 4.2.2.1, table 9)*

$$
\varepsilon_{ud} = 4.5\,\%
$$

### Structural steel: S355

**Modulus of elasticity of structural steel** *(SIA 263:2013, 3.2.2.1)*

$$
E_a = 210000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Density of structural steel** *(SIA 263:2013, 3.2.2.1)*

$$
\rho_a = 7850\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Yield strength** *(SIA 263:2013, 3.2.2.3, table 1)*

$$
f_y = 355\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Yield shear stress** *(SIA 263:2013, 3.2.2.3, table 1)*

$$
\tau_y = 205\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Tensile strength** *(SIA 263:2013, 3.2.2.3, table 1)*

$$
f_u = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Resistance factor for strength and stability verifications** *(SIA 263:2013, 4.1.3)*

$$
\gamma_{M1} = 1.05
$$

**Design value of the yield strength** *(SIA 263:2013, 4.1.1, (1); 4.1.3)*

$$
f_{yd} = \frac{f_y}{\gamma_{M1}} = \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Resistance factor for fasteners and net cross-section** *(SIA 263:2013, 4.1.3)*

$$
\gamma_{M2} = 1.25
$$

### Timber: GL24h

**Density, 5% fractile** *(SIA 265:2012, 3.3.2, table 6; 3.4.2.2, table 7)*

$$
\rho_k = 380\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Design value of the tensile strength parallel to the grain** *(SIA 265:2012, 3.3.2, table 6; 3.4.2.2, table 7)*

$$
f_{t,0,d} = 12\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Design value of the compressive strength parallel to the grain** *(SIA 265:2012, 3.3.2, table 6; 3.4.2.2, table 7)*

$$
f_{c,0,d} = 14.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Design value of the bending strength** *(SIA 265:2012, 3.3.2, table 6; 3.4.2.2, table 7)*

$$
f_{m,d} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Design value of the shear strength** *(SIA 265:2012, 3.3.2, table 6; 3.4.2.2, table 7)*

$$
f_{v,d} = 1.8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Design value of the compressive strength perpendicular to the grain** *(SIA 265:2012, 3.3.2, table 6; 3.4.2.2, table 7)*

$$
f_{c,90,d} = 1.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

### Liquid: Water

**Density of the liquid**

$$
\rho_{fl} = 1000\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Acceleration due to gravity**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Volume load of the liquid**

$$
\gamma_{fl} = \rho_{fl} \cdot g = 1000\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### Soil: Fill

**Volume load above the groundwater, moist** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{\text{Auffüllung}} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load below the groundwater, saturated** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{g,\text{Auffüllung}} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction, characteristic** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Auffüllung}} = 30{}^{\circ}
$$

**Cohesion, characteristic** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Auffüllung}} = 0\,\mathrm{kPa}
$$

**Stiffness modulus, characteristic** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Auffüllung}} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Soil: Gravel, sandy

**Angle of internal friction, characteristic** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Kies, sandig}} = 32{}^{\circ}
$$

**Cohesion, characteristic** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Kies, sandig}} = 0\,\mathrm{kPa}
$$

**Volume load above the groundwater, moist** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{\text{Kies, sandig}} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load below the groundwater, saturated** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{g,\text{Kies, sandig}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Modulus of compressibility, first loading** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Modulus of compressibility, reloading** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Kies, sandig}} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Stiffness modulus, characteristic** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Soil: Silt, clayey

**Modulus of compressibility, first loading** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Silt, tonig}} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Modulus of compressibility, reloading** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Silt, tonig}} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Soil: Moraine

**Modulus of compressibility, first loading** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Moräne}} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Modulus of compressibility, reloading** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Moräne}} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Volume load above the groundwater, moist** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{\text{Moräne}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load below the groundwater, saturated** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{g,\text{Moräne}} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction, characteristic** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Moräne}} = 36{}^{\circ}
$$

**Cohesion, characteristic** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Moräne}} = 5\,\mathrm{kPa}
$$

**Stiffness modulus, characteristic** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Moräne}} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Analysis of slab: Decke über EG

**Slab thickness**

$$
h = 300\,\mathrm{mm}
$$

**Considered width (x)**

$$
b = 1000\,\mathrm{mm}
$$

**Considered width (y)**

$$
b_y = 1000\,\mathrm{mm}
$$

**Concrete cover at bottom** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, table 18)*

$$
c_{nom,u} = 35\,\mathrm{mm}
$$

**Concrete cover at top** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, table 18)*

$$
c_{nom,o} = 35\,\mathrm{mm}
$$

**Reinforcement area over the width b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Reinforcement quantity per cubic metre of concrete**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h} = \frac{4712\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{1000\,\mathrm{mm} \cdot 300\,\mathrm{mm}} = 123\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Height of the spacers**

$$
\begin{aligned}
  h_{Dist} &= \text{Top of inner bottom layer of reinforcement} - \text{Bottom of inner top layer of reinforcement} \\
  &= 235\,\mathrm{mm} - 59\,\mathrm{mm} \\
  &= 176\,\mathrm{mm}
\end{aligned}
$$

**Distances from edge, depths from the top face and areas of reinforcement**

| Reinforcement | Direction | Steel | $\varnothing\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ | Distance from edge [mm] | $z\ [\mathrm{mm}]$ | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| layer 1 Basic reinforcement | y | B500B | $12$ | $150$ | $41$ | $259$ | $754$ |
| layer 2 Basic reinforcement | x | B500B | $18$ | $150$ | $56$ | $244$ | $1696$ |
| layer 2 Additional reinforcement | x | B500B | $12$ | $150$ | $59$ | $241$ | $754$ |
| layer 3 Basic reinforcement | x | B500B | $12$ | $150$ | $53$ | $53$ | $754$ |
| layer 4 Basic reinforcement | y | B500B | $12$ | $150$ | $41$ | $41$ | $754$ |

### Interaction curve from hand calculation – x direction

**Calculation options**

$$
\text{Design values}\ f_{cd},\ f_{yd} \qquad \text{Hand calculation}
$$

**Centroid of the combined layer – layer 2 Basic reinforcement + layer 2 Additional reinforcement**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Reinforcement area of the combined layer**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Combined reinforcement**

| Side | $A_s\ [\mathrm{mm}^2]$ | $z\ [\mathrm{mm}]$ | $f_{yd}\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: |
| layer 2 Basic reinforcement + layer 2 Additional reinforcement | $2450$ | $243.1$ | $435$ |
| layer 3 Basic reinforcement | $754$ | $53.0$ | $435$ |

#### Maximum compressive force

**Uniform compression, without reinforcement** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd} = -1000\,\mathrm{mm} \cdot 300\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = -6000\,\mathrm{kN}
$$

**Associated moment**

$$
M_{Rd}(N_{Rd}^{-}) = 0\,\mathrm{kNm}
$$

#### Maximum tensile force

**Both layers yield in tension** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\begin{aligned}
  N_{Rd}^{+} &= A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd} \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 1393.2\,\mathrm{kN}
\end{aligned}
$$

**Forces times lever arm about mid-depth**

$$
\begin{aligned}
  M_{Rd}(N_{Rd}^{+}) &= A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(53\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) \\
  &= 67.4\,\mathrm{kNm}
\end{aligned}
$$

#### Positive moment (tension at bottom)

**Effective depth of the bottom layer, from the compressed top edge**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Depth of the compression zone from the equilibrium of forces** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 62.7\,\mathrm{mm}
$$

**Moment resistance under pure bending**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{+} &= A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \frac{0.85 \cdot 62.7\,\mathrm{mm}}{2}\right) \\
  &= 230.6\,\mathrm{kNm}
\end{aligned}
$$

**Neutral axis at mid-height**

$$
x^{+} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Strain of the tension reinforcement** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, table 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}} = \left(243.1\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.17\,\text{‰}
$$

**Steel stress, at most the yield strength** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.17\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 434\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equilibrium of forces**

$$
\begin{aligned}
  N_{Rd}^{+} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -1485.6\,\mathrm{kN}
\end{aligned}
$$

**Moment equilibrium about mid-height**

$$
\begin{aligned}
  M_{Rd}^{+} &= \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right] \\
  &= \left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= 319\,\mathrm{kNm}
\end{aligned}
$$

#### Negative moment (tension at top)

**Effective depth of the top layer, from the compressed bottom edge**

$$
d_{3,x} = h - z_{3,x} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Depth of the compression zone from the equilibrium of forces** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x^{-} = \frac{A_{s,3,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 19.3\,\mathrm{mm}
$$

**Moment resistance under pure bending**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{-} &= -A_{s,3,x} \cdot f_{yd} \cdot \left(d_{3,x} - \frac{0.85 \cdot x^{-}}{2}\right) \\
  &= -754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \frac{0.85 \cdot 19.3\,\mathrm{mm}}{2}\right) \\
  &= -78.3\,\mathrm{kNm}
\end{aligned}
$$

**Neutral axis at mid-height**

$$
x^{-} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Strain of the tension reinforcement** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, table 8)*

$$
\varepsilon_s^{-} = \left(d_{3,x} - x^{-}\right) \cdot \frac{\varepsilon_{c2d}}{x^{-}} = \left(247\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.26\,\text{‰}
$$

**Steel stress, at most the yield strength** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{-};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.26\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 435\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equilibrium of forces**

$$
\begin{aligned}
  N_{Rd}^{-} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{-} + A_{s,3,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -2222.2\,\mathrm{kN}
\end{aligned}
$$

**Moment equilibrium about mid-height**

$$
\begin{aligned}
  M_{Rd}^{-} &= -\left[f_{cd} \cdot b \cdot 0.85 \cdot x^{-} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{-}}{2}\right) + A_{s,3,x} \cdot \sigma_{sd} \cdot \left(d_{3,x} - \tfrac{h}{2}\right)\right] \\
  &= -\left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= -251.7\,\mathrm{kNm}
\end{aligned}
$$

**Vertices of the interaction curve from the hand calculation**

| Vertex | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{-}$ | $-6000.0$ | $0.0$ |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |
| $N_{Rd}^{+}$ | $1393.2$ | $67.4$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $0.0$ | $-78.3$ |
| $M_{Rd}(x=\tfrac{h}{2})^{-}$ | $-2222.2$ | $-251.7$ |

#### Verification – Feld

**Action**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Resistance at N\_Ed = 0.0 kN – a vertex lies exactly there**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{eff,x,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{230.6\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.31 \quad \Rightarrow \quad \text{satisfied}
$$

#### Verification – Feld mit Druck

**Action**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = -300\,\mathrm{kN}
$$

**Resistance at fixed N\_Ed = -300.0 kN**

$$
\begin{aligned}
  M_{Rd} &= M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right) \\
  &= 319\,\mathrm{kNm} + \frac{-300\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)}{0\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)} \cdot \left(230.6\,\mathrm{kNm} - 319\,\mathrm{kNm}\right) \\
  &= 248.5\,\mathrm{kNm}
\end{aligned}
$$

**Interpolation points**

| Point | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |

**Degree of compliance**

$$
\alpha_{eff,x,\text{Feld mit Druck}} = \frac{M_{Rd}}{M_{Ed}} = \frac{248.5\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.48 \quad \Rightarrow \quad \text{satisfied}
$$

#### Verification – Stütze

**Action**

$$
M_{Ed} = -50\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Resistance at N\_Ed = 0.0 kN – a vertex lies exactly there**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{eff,x,\text{Stütze}} = \frac{M_{Rd}}{M_{Ed}} = \frac{-78.3\,\mathrm{kNm}}{-50\,\mathrm{kNm}} = 1.57 \quad \Rightarrow \quad \text{satisfied}
$$

### Amplification factor of the deflection

**Amplification factor, cracked – general** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Creep coefficient** *(SIA 262:2025, 3.1.2.6)*

$$
\varphi = 2
$$

**Amplification factor, uncracked** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi = 1 + 2 = 3
$$

**Reinforcement of the layer**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Common centroid of the layer**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Effective depth of the bottom layer, from the compressed top edge**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Reinforcement ratio at bottom** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.01008
$$

**Effective depth of the top layer, from the compressed bottom edge**

$$
d_{3,x,g} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Reinforcement ratio at top** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{o} = \frac{A_{s,3,x,g}}{b \cdot d_{3,x,g}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00305
$$

**Reinforcement ratio of the opposite side, tension at bottom** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.0031
$$

**Amplification factor, cracked, tension at bottom** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II} &= \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.0031}{10 \cdot 0.01008^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{243.1\,\mathrm{mm}}\right)^{3} \\
  &= 4.18
\end{aligned}
$$

**Amplification factor, tension at bottom** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right) = \max\left(3;\ 4.18\right) = 4.18
$$

**Reinforcement ratio of the opposite side, tension at top** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{o} = \frac{A_{s,2,x}}{b \cdot d_{3,x,g}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00992
$$

**Amplification factor, cracked, tension at top** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II}' &= \frac{1 - 20 \cdot \rho'_{o}}{10 \cdot \rho_{o}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{3,x,g}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.00992}{10 \cdot 0.00305^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{247\,\mathrm{mm}}\right)^{3} \\
  &= 7.86
\end{aligned}
$$

**Amplification factor, tension at top** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w' = \max\left(\omega_{I};\ \omega_{II}'\right) = \max\left(3;\ 7.86\right) = 7.86
$$

### Deformation

> **Assumption:** w is determined with the stiffness E\_cm, i.e. with γ\_cE = 1.0 (SIA 262:2025, 4.2.1.16). Limit w\_max = L/350 to SIA 260:2013, Annex A, Table 3: under frequent load, for functionality and comfort. There the table refers to only part of the deflection, what is added after installation or what the variable loads cause; the whole deflection including creep is limited, which is on the safe side. Which criterion applies is set by the project (SIA 262:2025, 4.4.3.2.1).

#### Deformation – Feld

**Effective deflection, tension at bottom** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w = 4.18 \cdot 3.5\,\mathrm{mm} = 14.6\,\mathrm{mm}
$$

**Limit of the deflection** *(SIA 260:2013, Annex A, table 3)*

$$
w_{max} = \frac{L}{350} = \frac{6\,\mathrm{m}}{350} = 17.1\,\mathrm{mm}
$$

**Deflection against limit**

$$
w_{eff} = 14.6\,\mathrm{mm} \quad \le \quad w_{max} = 17.1\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{eff,w,\text{Feld}} = \frac{w_{max}}{w_{eff}} = \frac{17.1\,\mathrm{mm}}{14.6\,\mathrm{mm}} = 1.17 \quad \Rightarrow \quad \text{satisfied}
$$

### Detailing rules

> **Assumption:** Basic reinforcement and additional reinforcement alternate: each bar of the more widely spaced row lies midway between two bars of the more closely spaced one – by default, not looked up.

#### Bar spacing of the main reinforcement

**Largest bar spacing of the main reinforcement** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right) = \min\left(1.2 \cdot 300\,\mathrm{mm};\ 300\ \mathrm{mm}\right) = 300\,\mathrm{mm}
$$

**Maximum centre-to-centre spacing – layer 2**

$$
s_{2,x} = \frac{s_{2,x,g}}{2} = \frac{150\,\mathrm{mm}}{2} = 75\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{eff,KR,s,2} = \frac{s_{max}}{s_{2,x}} = \frac{300\,\mathrm{mm}}{75\,\mathrm{mm}} = 4.00 \quad \Rightarrow \quad \text{satisfied}
$$

**Bar spacing – layer 3**

$$
s_{3,x,g} = 150\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{eff,KR,s,3} = \frac{s_{max}}{s_{3,x,g}} = \frac{300\,\mathrm{mm}}{150\,\mathrm{mm}} = 2.00 \quad \Rightarrow \quad \text{satisfied}
$$

#### Clear spacing

**Clear spacing – layer 1**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Minimum clear spacing – layer 1** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,1,y} &= \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{1,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{eff,KR,a,1} = \frac{a_{1,y}}{a_{min,1,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{satisfied}
$$

**Clear spacing – layer 2**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2} = \frac{150\,\mathrm{mm}}{2} - \frac{18\,\mathrm{mm} + 12\,\mathrm{mm}}{2} = 60\,\mathrm{mm}
$$

**Minimum clear spacing – layer 2** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,2,x} &= \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 18\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{2,x} = 60\,\mathrm{mm}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{eff,KR,a,2} = \frac{a_{2,x}}{a_{min,2,x}} = \frac{60\,\mathrm{mm}}{32\,\mathrm{mm}} = 1.88 \quad \Rightarrow \quad \text{satisfied}
$$

**Clear spacing – layer 3**

$$
a_{3,x} = s_{3,x,g} - \varnothing_{3,x,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Minimum clear spacing – layer 3** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,3,x} &= \max\left(D_{max};\ \varnothing_{3,x,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{3,x} = 138\,\mathrm{mm}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{eff,KR,a,3} = \frac{a_{3,x}}{a_{min,3,x}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{satisfied}
$$

**Clear spacing – layer 4**

$$
a_{4,y} = s_{4,y,g} - \varnothing_{4,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Minimum clear spacing – layer 4** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,4,y} &= \max\left(D_{max};\ \varnothing_{4,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{4,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{eff,KR,a,4} = \frac{a_{4,y}}{a_{min,4,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Clear spacing layer 2 (smallest degree of compliance).

### Key figures

The vertices are given above, in the hand calculation of the interaction curve with design values.

#### Bending and axial force

**Moment resistance at N\_Ed = 0, tension at bottom**

$$
M_{Rd}^{+}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension at bottom**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}} = \frac{62.7\,\mathrm{mm}}{243.1\,\mathrm{mm}} = 0.258
$$

**Moment resistance at N\_Ed = 0, tension at top**

$$
M_{Rd}^{-}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension at top**

$$
\left(x/d\right)^{-} = \frac{x^{-}}{d_{3,x}} = \frac{19.3\,\mathrm{mm}}{247\,\mathrm{mm}} = 0.078
$$

**Tensile resistance at M\_Ed = 0**

$$
\begin{aligned}
  N_{Rd}^{+}(M_{Ed} = 0) &= N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right) \\
  &= 1393.2\,\mathrm{kN} + \frac{0\,\mathrm{kNm} - 67.4\,\mathrm{kNm}}{-78.3\,\mathrm{kNm} - 67.4\,\mathrm{kNm}} \cdot \left(0\,\mathrm{kN} - 1393.2\,\mathrm{kN}\right) \\
  &= 748.8\,\mathrm{kN}
\end{aligned}
$$

**Interpolation points**

| Point | $M\ [\mathrm{kNm}]$ | $N\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{+}$ | $67.4$ | $1393.2$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $-78.3$ | $0.0$ |

**Compressive resistance at M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-} = -6000\,\mathrm{kN}
$$

#### Shear resistance without stirrups at N\_Ed = 0

**Aggregate factor** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

**Centroid of the tension reinforcement, tension at bottom**

$$
\begin{aligned}
  z_s^{+} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Effective depth of the bottom layer, from the compressed top edge**

$$
d^{+} = z_s^{+} = 243.1\,\mathrm{mm}
$$

**Effective shear depth (embedded item not governing)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+} = 243.1\,\mathrm{mm}
$$

**Tension at bottom, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} = 266.3\,\mathrm{kN}/\mathrm{m}
$$

**Tension at bottom, M\_Ed = M\_Rd: strain at the onset of yielding** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Factor for the shear resistance** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 243.1 \cdot 1.2} = 0.612 \quad \left(d^{+}\ \text{in}\ \mathrm{mm}\right)
$$

**Tension at bottom, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) &= k_d^{+} \cdot \tau_{cd} \cdot d_v^{+} \\
  &= 0.612 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Effective depth of the top layer, from the compressed bottom edge**

$$
d^{-} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Effective shear depth (embedded item not governing)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{-} = d^{-} = 247\,\mathrm{mm}
$$

**Tension at top, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{-}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{-} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} = 270.6\,\mathrm{kN}/\mathrm{m}
$$

**Tension at top, M\_Ed = M\_Rd: strain at the onset of yielding** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{-} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Factor for the shear resistance** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{-} = \frac{1}{1 + \varepsilon_v^{-} \cdot d^{-} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 247 \cdot 1.2} = 0.6081 \quad \left(d^{-}\ \text{in}\ \mathrm{mm}\right)
$$

**Tension at top, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-}) &= k_d^{-} \cdot \tau_{cd} \cdot d_v^{-} \\
  &= 0.6081 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} \\
  &= 164.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Shear resistance without stirrups at M\_Ed = 0, the smaller of both sides** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
\begin{aligned}
  V_{Rd,max} &= \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right] \\
  &= \min\left[266.3\,\mathrm{kN}/\mathrm{m};\ 270.6\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 266.3\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Shear resistance without stirrups at M\_Ed = M\_Rd, the smaller of both sides** *(SIA 262:2025, 4.3.3.2.1, (35), (36); 4.3.3.2.2, (38))*

$$
\begin{aligned}
  V_{Rd,min} &= \min\left[V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+});\ V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-})\right] \\
  &= \min\left[162.9\,\mathrm{kN}/\mathrm{m};\ 164.5\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

### Cross-section analysis: Unterzug

**Area and centroid of a polygon (Gauss’s theorem)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Second moments of area of a polygon, about the centroid**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Polygons of the cross-section**

| Polygon | Material | lies in | Corners | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Polygon 1 | C30/37 | – | $4$ | $180000$ | $150.0$ | $300.0$ |

**Area of the gross cross-section**

$$
A = 180000\,\mathrm{mm}^{2}
$$

**Centroid, y**

$$
y_S = 150\,\mathrm{mm}
$$

**Centroid, z**

$$
z_S = 300\,\mathrm{mm}
$$

**Second moment of area about y**

$$
I_y = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Second moment of area about z**

$$
I_z = 1350\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Product of inertia**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Bar spacing of a bar line: equal intervals, rounded to the length**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Reinforcement**

| Element | $\text{Position}\ [\mathrm{mm}]$ | Reinforcement | Steel | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Line 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $4 \varnothing 20\ @\ 66.7$ | B500B | $1257$ |
| Line 2 | $(50;\ 550) \rightarrow (250;\ 550)$ | $2 \varnothing 12\ @\ 200.0$ | B500B | $226$ |

**Steel area of the reinforcement**

$$
A_{s,tot} = 1483\,\mathrm{mm}^{2}
$$

**Stirrup area per length of a shear wall (n legs)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

**Shear walls**

| Wall | $\text{Axis}\ [\mathrm{mm}]$ | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | Stirrups | $A_{sw}/s\ [\mathrm{mm}^2/\mathrm{m}]$ |
| :--- | :--- | ---: | ---: | :--- | ---: |
| Wall 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Wall 2 | $(250;\ 50) \rightarrow (250;\ 550)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Wall 3 | $(250;\ 550) \rightarrow (50;\ 550)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Wall 4 | $(50;\ 550) \rightarrow (50;\ 50)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |

### Locations from the beam system

From the beam system “Rahmen”: the members with this cross-section analysis as cross-section, L2. For each combination, over these members together, the locations with max M\_y, min M\_y, max M\_z, min M\_z, max N, min N, max \|V\_z\|, max \|V\_y\|, max \|T\| – what is zero everywhere gives none –, each with the other internal forces at the same location. Each one is a load case. Where something jumps, its name states the side – left towards the start of the member, right towards its end –, and if a quantity has its extreme value there on both sides, both count.

Structural safety: their locations go into every verification computed per load case.

Serviceability, quasi-permanent: their locations go into the steel stress check from the crack width.

Combinations under “Serviceability, characteristic” do not go into any verification of this analysis.

> **Assumption:** The axis of the member lies at the centroid of the cross-section, y\_S = 150 mm and z\_S = 300 mm: the internal forces of the system act there, as does every load case of the analysis.

> **Assumption:** The cross-section is viewed from the start of the member, its underside on the dashed fibre: N, V\_z, M\_y and T are those of the system, M\_z and V\_y have the opposite sign (by default, not looked up).

**The governing locations – Structural safety**

| Load case | governing for | $N\ [\mathrm{kN}]$ | $V_y\ [\mathrm{kN}]$ | $V_z\ [\mathrm{kN}]$ | $T\ [\mathrm{kNm}]$ | $M_y\ [\mathrm{kNm}]$ | $M_z\ [\mathrm{kNm}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT, L2 at x = 2.99 m | max M\_y | $0.00$ | $0.00$ | $0.00$ | $0.00$ | $150.11$ | $0.00$ |
| GZT, L2 at x = 6.00 m | max \|V\_z\| | $0.00$ | $0.00$ | $-99.65$ | $0.00$ | $0.00$ | $0.00$ |

**The governing locations – Serviceability, quasi-permanent**

| Load case | governing for | $N\ [\mathrm{kN}]$ | $V_y\ [\mathrm{kN}]$ | $V_z\ [\mathrm{kN}]$ | $T\ [\mathrm{kNm}]$ | $M_y\ [\mathrm{kNm}]$ | $M_z\ [\mathrm{kNm}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Quasi-permanent, L2 at x = 3.04 m | max M\_y | $0.00$ | $0.00$ | $0.00$ | $0.00$ | $107.03$ | $0.00$ |
| Quasi-permanent, L2 at x = 0.00 m | min M\_y, max \|V\_z\| | $0.00$ | $0.00$ | $74.58$ | $0.00$ | $-6.48$ | $0.00$ |

**Shear force via the springs of the walls**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsion in the cells (Bredt, multi-cell)** *(SIA 262:2025, 4.3.5.2, (55), figure 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Force of a wall: its shear flow over its length** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Resistance of a wall (truss, its length l as lever arm)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Compression field**

| Limit | Value |
| :--- | ---: |
| $\alpha_{min}$ | $30{}^{\circ}$ |
| $\alpha_{max}$ | $45{}^{\circ}$ |
| $k_c$ | $0.55$ |

**Shear walls and their stiffness**

| Wall | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | $k = b_w l\ [\mathrm{mm}^2]$ | $A_{sw}/s\ [\mathrm{mm^2/m}]$ | Cell |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Wall 1 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Wall 2 | $500$ | $100$ | $50000$ | $524$ | 1 |
| Wall 3 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Wall 4 | $500$ | $100$ | $50000$ | $524$ | 1 |

#### Feld

**Action**

| Action | Value |  |
| :--- | ---: | :--- |
| V\_y,Ed | $0.0$ | kN |
| V\_z,Ed | $150.0$ | kN |
| T\_Ed | $15.0$ | kNm |

**Offset: moment of the shear force components about the centroid**

$$
\Delta T = \sum_i V_i \cdot r_i = 0\,\mathrm{kNm}
$$

**What the cells carry**

$$
T_{Zellen} = T_{Ed} - \Delta T = 15\,\mathrm{kNm} - 0\,\mathrm{kNm} = 15\,\mathrm{kNm}
$$

**Circulating shear flow of the cells (Bredt)**

| Cell | $A_k\ [\mathrm{mm}^2]$ | $q_k\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: |
| Cell 1 | $100000$ | $75.0$ |

**For each wall: spring force, total force, resistance**

| Wall | $V_i\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd,s}\ [\mathrm{kN}]$ | $V_{Rd,c}\ [\mathrm{kN}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $\alpha_{eff}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wall 1 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Wall 2 | $75.0$ | $112.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $1.75$ |
| Wall 3 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Wall 4 | $-75.0$ | $37.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $5.26$ |

Governing: Wall 2.

**Degree of compliance**

$$
\alpha_{eff,V,\text{Feld}} = \frac{V_{Rd}}{V_{Ed}} = \frac{197.2\,\mathrm{kN}}{112.5\,\mathrm{kN}} = 1.75 \quad \Rightarrow \quad \text{satisfied}
$$

**Longitudinal tensile force from the compression field of the walls, per wall at its centre**

| Longitudinal tensile force | Value |  |
| :--- | ---: | :--- |
| $\Delta N = \sum \vert q\vert \, l \cot\alpha$ | $311.8$ | kN |
| $\Delta M_y = -\sum \Delta N_i (z_i - z_S)$ | $0.0$ | kNm |
| $\Delta M_z = -\sum \Delta N_i (y_i - y_S)$ | $-13.0$ | kNm |

For each wall ΔN\_i = \|q\|·l·cot α, half in each chord (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4).

#### GZT, L2 at x = 6.00 m

**Action**

| Action | Value |  |
| :--- | ---: | :--- |
| V\_y,Ed | $0.0$ | kN |
| V\_z,Ed | $-99.6$ | kN |
| T\_Ed | $0.0$ | kNm |

**Offset: moment of the shear force components about the centroid**

$$
\Delta T = \sum_i V_i \cdot r_i = 0\,\mathrm{kNm}
$$

**What the cells carry**

$$
T_{Zellen} = T_{Ed} - \Delta T = 0\,\mathrm{kNm} - \left(0\,\mathrm{kNm}\right) = 0\,\mathrm{kNm}
$$

**Circulating shear flow of the cells (Bredt)**

| Cell | $A_k\ [\mathrm{mm}^2]$ | $q_k\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: |
| Cell 1 | $100000$ | $0.0$ |

**For each wall: spring force, total force, resistance**

| Wall | $V_i\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd,s}\ [\mathrm{kN}]$ | $V_{Rd,c}\ [\mathrm{kN}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $\alpha_{eff}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wall 1 | $0.0$ | $0.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $\infty$ |
| Wall 2 | $-49.8$ | $49.8$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $3.96$ |
| Wall 3 | $0.0$ | $0.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $\infty$ |
| Wall 4 | $49.8$ | $49.8$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $3.96$ |

Governing: Wall 2.

**Degree of compliance**

$$
\alpha_{eff,V,\text{GZT, L2 bei x = 6.00 m}} = \frac{V_{Rd}}{V_{Ed}} = \frac{197.2\,\mathrm{kN}}{49.8\,\mathrm{kN}} = 3.96 \quad \Rightarrow \quad \text{satisfied}
$$

**Longitudinal tensile force from the compression field of the walls, per wall at its centre**

| Longitudinal tensile force | Value |  |
| :--- | ---: | :--- |
| $\Delta N = \sum \vert q\vert \, l \cot\alpha$ | $172.6$ | kN |
| $\Delta M_y = -\sum \Delta N_i (z_i - z_S)$ | $0.0$ | kNm |
| $\Delta M_z = -\sum \Delta N_i (y_i - y_S)$ | $0.0$ | kNm |

For each wall ΔN\_i = \|q\|·l·cot α, half in each chord (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4).

**Strain plane and inner forces** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Degree of compliance at fixed axial force and fixed direction**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Constitutive law C30/37, Design values: parabola coefficient** *(SIA 262:2025, 4.2.1.6, (27); lower bound 1 by default)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Constitutive law C30/37, Design values: Concrete, parabola-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{beyond the ultimate compressive strain}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{tension, cracked}) \end{cases}
$$

**Constitutive law C30/37, Design values: Values of concrete**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Constitutive law B500B, Design values: Steel, bilinear** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{beyond the ultimate strain}) \end{cases}
$$

**Constitutive law B500B, Design values: Values of the steel**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Pure axial force**

| Limit | Value |
| :--- | ---: |
| pure tension, uniform | $N_{Rd}^{+} = 644.7\,\mathrm{kN}$ |
| pure compression, uniform | $N_{Rd}^{-} = -4163.5\,\mathrm{kN}$ |

#### Feld

**Action**

| Action | Value |  |
| :--- | ---: | :--- |
| N\_Ed | $0.0$ | kN |
| M\_y,Ed | $150.0$ | kNm |
| M\_z,Ed | $0.0$ | kNm |
| ΔN from shear force and torsion | $311.8$ | kN |
| ΔM\_y | $0.0$ | kNm |
| ΔM\_z | $-13.0$ | kNm |
| N (verified) | $311.8$ | kN |
| M\_y (verified) | $150.0$ | kNm |
| M\_z (verified) | $-13.0$ | kNm |

Failure state: direction of tension n = (0.282; -0.959), -73.6° to the y-axis. The neutral axis is perpendicular to the direction of tension, 239.0 mm on the compression side of the centroid.

**Strain plane**

| $\varepsilon_0\ [\text{‰}]$ | $\kappa\ [\mathrm{1/m}]$ |
| ---: | ---: |
| $9.183$ | $0.03841$ |

**Forces in the failure state – concrete as a resultant, reinforcement per element**

| Part | $F\ [\mathrm{kN}]$ | $y\ [\mathrm{mm}]$ | $z\ [\mathrm{mm}]$ | $\varepsilon\ [\text{‰}]$ | $\sigma\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| C30/37 | $-235.3$ | $96.2$ | $571.6$ | – | – |
| Line 1 | $546.4$ | $150.0$ | $50.0$ | $17.31 \ldots 19.48$ | $435$ |
| Line 2 | $0.7$ | $7006.6$ | $550.0$ | $-1.12 \ldots 1.05$ | $-223 \ldots 211$ |

**Check: axial force**

$$
N_{Rd} = \sum F_i = 311.8\,\mathrm{kN}
$$

**Check: moment about y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S) = 200.3\,\mathrm{kNm}
$$

**Check: moment about z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S) = -17.3\,\mathrm{kNm}
$$

**Resistance in the direction of the action**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(200.3\,\mathrm{kNm}\right)^{2} + \left(-17.3\,\mathrm{kNm}\right)^{2}} = 201.1\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{eff,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{201.1\,\mathrm{kNm}}{150.6\,\mathrm{kNm}} = 1.34 \quad \Rightarrow \quad \text{satisfied}
$$

#### GZT, L2 at x = 2.99 m

Governing among 2 locations from the beam system: all are computed, only this one is written out.

**Action**

| Action | Value |  |
| :--- | ---: | :--- |
| N\_Ed | $0.0$ | kN |
| M\_y,Ed | $150.1$ | kNm |
| M\_z,Ed | $0.0$ | kNm |
| ΔN from shear force and torsion | $0.0$ | kN |
| ΔM\_y | $0.0$ | kNm |
| ΔM\_z | $0.0$ | kNm |
| N (verified) | $0.0$ | kN |
| M\_y (verified) | $150.1$ | kNm |
| M\_z (verified) | $0.0$ | kNm |

ΔN and ΔM are computed for this load case under “Shear force and torsion”; only the governing one is written out there.

Failure state: direction of tension n = (0.000; -1.000), -90.0° to the y-axis. The neutral axis is perpendicular to the direction of tension, 208.1 mm on the compression side of the centroid.

**Strain plane**

| $\varepsilon_0\ [\text{‰}]$ | $\kappa\ [\mathrm{1/m}]$ |
| ---: | ---: |
| $7.929$ | $0.03810$ |

**Forces in the failure state – concrete as a resultant, reinforcement per element**

| Part | $F\ [\mathrm{kN}]$ | $y\ [\mathrm{mm}]$ | $z\ [\mathrm{mm}]$ | $\varepsilon\ [\text{‰}]$ | $\sigma\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| C30/37 | $-478.7$ | $150.0$ | $559.4$ | – | – |
| Line 1 | $546.4$ | $150.0$ | $50.0$ | $17.45$ | $435$ |
| Line 2 | $-67.7$ | $150.0$ | $550.0$ | $-1.60$ | $-319$ |

**Check: axial force**

$$
N_{Rd} = \sum F_i = 0\,\mathrm{kN}
$$

**Check: moment about y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S) = 277.7\,\mathrm{kNm}
$$

**Check: moment about z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S) = 0\,\mathrm{kNm}
$$

**Resistance in the direction of the action**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(277.7\,\mathrm{kNm}\right)^{2} + \left(0\,\mathrm{kNm}\right)^{2}} = 277.7\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{eff,\text{GZT, L2 bei x = 2.99 m}} = \frac{M_{Rd}}{M_{Ed}} = \frac{277.7\,\mathrm{kNm}}{150.1\,\mathrm{kNm}} = 1.85 \quad \Rightarrow \quad \text{satisfied}
$$

### Steel stress under quasi-permanent action

**Calculation options**

$$
\varphi = 0 \qquad \text{characteristic}\ f_{ck},\ f_{yk} \qquad \text{Precise, without simplification}
$$

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Which values are used

**Effective modulus of elasticity C30/37** *(SIA 262:2025, 3.1.2.6.1, (12))*

$$
E_{c,eff} = \frac{E_{cm}}{1 + \varphi} = \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{1 + 0} = 33620\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Constitutive laws in the service state, C30/37: parabola coefficient** *(SIA 262:2025, 4.2.1.6, (27); lower bound 1 by default)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{c,eff}}{400 \cdot f_{ck}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 2.8
$$

**Constitutive laws in the service state, C30/37: Concrete, parabola-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{ck} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{ck} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{beyond the ultimate compressive strain}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{tension, cracked}) \end{cases}
$$

**Constitutive laws in the service state, C30/37: Values of concrete**

$$
f_{ck} = 30\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Constitutive laws in the service state, B500B: Steel, bilinear** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yk}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yk}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{beyond the ultimate strain}) \end{cases}
$$

**Constitutive laws in the service state, B500B: Values of the steel**

$$
f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yk}^{-} = 500\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

#### How the strain plane is found

**Strain plane and inner forces** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

#### Quasi-permanent load case – Quasi-permanent, L2 at x = 3.04 m

Governing among 2 locations from the beam system: all are computed, only this one is written out.

**Action**

$$
N_{Ed,\text{quasi-ständig}} = 0.0\ \mathrm{kN} \qquad M_{y,Ed,\text{quasi-ständig}} = 107.0\ \mathrm{kNm} \qquad M_{z,Ed,\text{quasi-ständig}} = 0.0\ \mathrm{kNm}
$$

**Strain plane found: tension direction, strain at the centroid, curvature**

$$
\psi = -90.0^\circ \qquad \varepsilon_0 = 0.3375\,\text{‰} \qquad \kappa = 0.00203\,\mathrm{m}^{-1}
$$

**Check: the plane produces the action**

$$
N_{int} = 0\,\mathrm{kN} \;\checkmark \qquad M_{y,int} = 107\,\mathrm{kNm} \;\checkmark \qquad M_{z,int} = 0\,\mathrm{kNm} \;\checkmark
$$

**Reinforcement in tension, per element the most unfavourable bar**

| Element | $\varepsilon_s\ [‰]$ | $\sigma_s\ [\mathrm{N/mm^2}]$ | $\sigma_{s,adm}\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: |
| Line 1 | $0.845$ | $169$ | $500$ |

Governing: Line 1 (y = 50 mm, z = 50 mm).

**Largest tensile stress in the reinforcement**

$$
\sigma_s = 169\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{s,adm} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\begin{aligned}
  \alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 3.04 m}} &= \frac{\sigma_{s,adm}}{\sigma_s} \\
  &= \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{169\,\mathrm{N}/\mathrm{mm}^{2}} \\
  &= 2.96 \quad \Rightarrow \quad \text{satisfied}
\end{aligned}
$$

### Key figures

**Reinforcement quantity per cubic metre of concrete, without stirrups**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{1483\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{180000\,\mathrm{mm}^{2}} = 65\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Bending and axial force

**Moment resistance at N\_Ed = 0, tension at bottom**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 277.7\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension at bottom**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{91.9\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.167
$$

**Moment resistance at N\_Ed = 0, tension at top**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -56.2\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension at top**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{43.6\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.079
$$

**Moment resistance at N\_Ed = 0, tension on the left**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 70.4\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension on the left**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Moment resistance at N\_Ed = 0, tension on the right**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -70.4\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension on the right**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Pure tension, uniform strain**

$$
N_{Rd}^{+} = 644.7\,\mathrm{kN}
$$

**Pure compression, uniform strain**

$$
N_{Rd}^{-} = -4163.5\,\mathrm{kN}
$$

#### Shear force and torsion of the shear walls

**Shear resistance in z: per wall**

| Wall | $V_1\ [\mathrm{kN}\ \text{per}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Wall 1 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Wall 2 | $0.500$ | $30$ | $197.2$ | $394.3$ |
| Wall 3 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Wall 4 | $0.500$ | $30$ | $197.2$ | $394.3$ |

**Shear resistance in z, alone – governing Wall 2** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{z,Rd} = 394.3\,\mathrm{kN}
$$

**Shear resistance in y: per wall**

| Wall | $V_1\ [\mathrm{kN}\ \text{per}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Wall 1 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Wall 2 | $0.000$ | $30$ | $197.2$ | $\infty$ |
| Wall 3 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Wall 4 | $0.000$ | $30$ | $197.2$ | $\infty$ |

**Shear resistance in y, alone – governing Wall 1** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{y,Rd} = 157.7\,\mathrm{kN}
$$

**Torsional resistance: per wall**

| Wall | $V_1\ [\mathrm{kN}\ \text{per}\ \mathrm{kNm}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Wall 1 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Wall 2 | $2.500$ | $30$ | $197.2$ | $78.9$ |
| Wall 3 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Wall 4 | $2.500$ | $30$ | $197.2$ | $78.9$ |

**Torsional resistance, alone – governing Wall 1** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5; 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
T_{Rd} = 78.9\,\mathrm{kNm}
$$

### Cross-section analysis: Kern aus vier Wänden

**Area and centroid of a polygon (Gauss’s theorem)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Second moments of area of a polygon, about the centroid**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Polygons of the cross-section**

| Polygon | Material | lies in | Corners | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Polygon 1 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $125.0$ |
| Polygon 2 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $9875.0$ |
| Polygon 3 | C30/37 | – | $4$ | $1250000$ | $125.0$ | $5000.0$ |
| Polygon 4 | C30/37 | – | $4$ | $1250000$ | $11875.0$ | $5000.0$ |

**Area of the gross cross-section**

$$
A = 5000000\,\mathrm{mm}^{2}
$$

**Centroid, y**

$$
y_S = 6000\,\mathrm{mm}
$$

**Centroid, z**

$$
z_S = 5000\,\mathrm{mm}
$$

**Second moment of area about y**

$$
I_y = 64635416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Second moment of area about z**

$$
I_z = 91510416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Product of inertia**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Bar spacing of a bar line: equal intervals, rounded to the length**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Reinforcement**

| Element | $\text{Position}\ [\mathrm{mm}]$ | Reinforcement | Steel | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Line 1 | $(3550;\ 50) \rightarrow (8450;\ 50)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |
| Line 2 | $(3550;\ 200) \rightarrow (8450;\ 200)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |
| Line 3 | $(3550;\ 9800) \rightarrow (8450;\ 9800)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |
| Line 4 | $(3550;\ 9950) \rightarrow (8450;\ 9950)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |
| Line 5 | $(50;\ 2550) \rightarrow (50;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |
| Line 6 | $(200;\ 2550) \rightarrow (200;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |
| Line 7 | $(11800;\ 2550) \rightarrow (11800;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |
| Line 8 | $(11950;\ 2550) \rightarrow (11950;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{chosen } 150)$ | B500B | $3845$ |

**Steel area of the reinforcement**

$$
A_{s,tot} = 30762\,\mathrm{mm}^{2}
$$

**Strain plane and inner forces** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Degree of compliance at fixed axial force and fixed direction**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Constitutive law C30/37, Design values: parabola coefficient** *(SIA 262:2025, 4.2.1.6, (27); lower bound 1 by default)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Constitutive law C30/37, Design values: Concrete, parabola-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{beyond the ultimate compressive strain}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{tension, cracked}) \end{cases}
$$

**Constitutive law C30/37, Design values: Values of concrete**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Constitutive law B500B, Design values: Steel, bilinear** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{beyond the ultimate strain}) \end{cases}
$$

**Constitutive law B500B, Design values: Values of the steel**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Pure axial force**

| Limit | Value |
| :--- | ---: |
| pure tension, uniform | $N_{Rd}^{+} = 13375.0\,\mathrm{kN}$ |
| pure compression, uniform | $N_{Rd}^{-} = -111689.7\,\mathrm{kN}$ |

### Key figures

**Reinforcement quantity per cubic metre of concrete, without stirrups**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{30762\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{5000000\,\mathrm{mm}^{2}} = 48\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Bending and axial force

**Moment resistance at N\_Ed = 0, tension at bottom**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 65766.6\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension at bottom**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Moment resistance at N\_Ed = 0, tension at top**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -65766.6\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension at top**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Moment resistance at N\_Ed = 0, tension on the left**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 79089.7\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension on the left**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Moment resistance at N\_Ed = 0, tension on the right**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -79089.7\,\mathrm{kNm}
$$

**Relative depth of the compression zone at N\_Ed = 0, tension on the right**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Pure tension, uniform strain**

$$
N_{Rd}^{+} = 13375\,\mathrm{kN}
$$

**Pure compression, uniform strain**

$$
N_{Rd}^{-} = -111689.7\,\mathrm{kN}
$$

### Snow and wind: Hall with duopitch roof

**Altitude of the site** *(SIA 261:2020, Annex D)*

$$
H_M = 600\,\mathrm{m}
$$

**Width of the building along the ridge**

$$
b = 30\,\mathrm{m}
$$

**Depth of the building across the ridge**

$$
d = 15\,\mathrm{m}
$$

**Height of the building up to the highest point** *(SIA 261:2020, 6.2.2.3)*

$$
h = 10\,\mathrm{m}
$$

**Pitch of the left roof side** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\alpha_1 = 20{}^{\circ}
$$

**Pitch of the right roof side** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\alpha_2 = 45{}^{\circ}
$$

**Thermal coefficient** *(SIA 261:2020, 5.2.5)*

$$
C_T = 1
$$

**Dynamic factor** *(SIA 261:2020, 6.3.5)*

$$
c_d = 1
$$

#### Snow on the terrain

> **Assumption:** The snow load acts vertically and applies per m² of plan view, not per m² of roof surface (SIA 261:2020, 5.2.2, eq. (9)). All values are characteristic, without a load factor.

> **Assumption:** The increment to the altitude is read off the map (SIA 261:2020, Annex D); the tool does not know the map and does not check it.

**Reference altitude** *(SIA 261:2020, Annex D)*

$$
h_0 = H_M + \Delta h_0 = 600\,\mathrm{m} + 0\,\mathrm{m} = 600\,\mathrm{m}
$$

**Snow load on horizontal terrain** *(SIA 261:2020, 5.2.6, eq. (10))*

$$
\begin{aligned}
  s_k &= \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= \max\left\{\left[1 + \left(\frac{600}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= 1.58\,\mathrm{kN}/\mathrm{m}^{2} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
\end{aligned}
$$

#### Snow on the roof

**Exposure coefficient, wind exposure normal** *(SIA 261:2020, 5.2.4)*

$$
C_e = 1
$$

**Roof shape coefficient: Roof, left** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\begin{aligned}
  \mu_{1,1} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 20}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Snow load: Roof, left** *(SIA 261:2020, 5.2.2, eq. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k = 0.8 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 1.26\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Roof shape coefficient: Roof, right** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\begin{aligned}
  \mu_{1,2} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_2}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 45}{30};\ 0\right);\ 1\right] \\
  &= 0.4 \quad \left(\alpha_2\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Snow load: Roof, right** *(SIA 261:2020, 5.2.2, eq. (9))*

$$
q_{k,2} = \mu_{1,2} \cdot C_e \cdot C_T \cdot s_k = 0.4 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 0.63\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Load models, q in kN/m²**

| Load model | Roof, left | Roof, right |
| ---: | ---: | ---: |
| 1, uniform | $1.26$ | $0.63$ |
| 2, left side blown off | $0.63$ | $0.63$ |
| 2, right side blown off | $1.26$ | $0.32$ |

#### Reduction factors

**Reduction factor, rare** *(SIA 260:2013, table 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) = \max\left(1 - \frac{60}{600};\ 0\right) = 0.9 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduction factor, frequent** *(SIA 260:2013, table 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) = \max\left(1 - \frac{250}{600};\ 0\right) = 0.58 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduction factor, quasi-permanent** *(SIA 260:2013, table 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) = \max\left(1 - \frac{1000}{600};\ 0\right) = 0 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

#### Not calculated

> **Note:** Not included are the load patterns of adjoining duopitch roofs and of curved roofs (SIA 261:2020, figure 3).

#### Velocity pressure

> **Assumption:** The reference value of the velocity pressure is read from the map (SIA 261:2020, Annex E); the tool does not know the map and does not check the value.

> **Assumption:** The velocity pressure is taken at the highest point of the building and is the same over its full height (SIA 261:2020, 6.2.2.3). All values are characteristic, without a load factor.

**Profile coefficient in terrain category III** *(SIA 261:2020, 6.2.1.2, eq. (12), table 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2 = 1.6 \cdot \left[\left(\frac{10\,\mathrm{m}}{450\,\mathrm{m}}\right)^{0.23} + 0.375\right]^2 = 1.003
$$

**Velocity pressure at the highest point** *(SIA 261:2020, 6.2.1.1, eq. (11))*

$$
q_p = c_h \cdot q_{p0} = 1.003 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Coefficients

The building has h : b : d = 0.67 : 2.00 : 1. The coefficients of table 36 for h : b : d = 0.5 : 2 : 1, duopitch roof 30° apply (SIA 261:2020, Annex C); there is no interpolation between the tables.

The wind from the right is the mirror image of that from the left.

**Pressure coefficients, pressure positive, suction negative**

| Area | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Left wall | $0.60$ | $0.35$ | $0.30$ | $-0.20$ | $-0.35$ |
| Right wall | $-0.35$ | $-0.35$ | $-0.35$ | $-0.20$ | $0.60$ |
| Gable wall, rear | $-0.30$ | $-0.20$ | $0.30$ | $0.65$ | $-0.30$ |
| Gable wall, front | $-0.30$ | $-0.30$ | $-0.35$ | $-0.25$ | $-0.30$ |
| Roof, left rear | $0.30$ | $0.30$ | $0.20\ /\ -0.20$ | $-0.45$ | $-0.55$ |
| Roof, left front | $0.30$ | $0.20\ /\ -0.20$ | $-0.15$ | $-0.20$ | $-0.55$ |
| Roof, right rear | $-0.55$ | $-0.55$ | $-0.80$ | $-0.45$ | $0.30$ |
| Roof, right front | $-0.55$ | $-0.55$ | $-0.55$ | $-0.20$ | $0.30$ |
| Roof strip m | $-0.65$ | $-0.85$ | $-1.10$ | $-0.25$ | $-0.65$ |
| Roof strip n | $-0.55$ | $-0.60$ | $-0.95$ | $-1.20$ | $-0.55$ |
| Wall strip o | $-0.90$ | $-1.00$ | $-0.65$ | $-0.50$ | $-0.90$ |
| Inside, leaky: the same everywhere | $0.10\ /\ -0.10$ | $-0.15$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ |

#### Wind pressure on the areas

**For example: Left wall, wind 0°, from the left** *(SIA 261:2020, 6.2.2.1, eq. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p = 0.6 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.54\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Wind pressure outside and inside, in kN/m²**

| Area | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Left wall | $0.54$ | $0.32$ | $0.27$ | $-0.18$ | $-0.32$ |
| Right wall | $-0.32$ | $-0.32$ | $-0.32$ | $-0.18$ | $0.54$ |
| Gable wall, rear | $-0.27$ | $-0.18$ | $0.27$ | $0.59$ | $-0.27$ |
| Gable wall, front | $-0.27$ | $-0.27$ | $-0.32$ | $-0.23$ | $-0.27$ |
| Roof, left rear | $0.27$ | $0.27$ | $0.18\ /\ -0.18$ | $-0.41$ | $-0.50$ |
| Roof, left front | $0.27$ | $0.18\ /\ -0.18$ | $-0.14$ | $-0.18$ | $-0.50$ |
| Roof, right rear | $-0.50$ | $-0.50$ | $-0.72$ | $-0.41$ | $0.27$ |
| Roof, right front | $-0.50$ | $-0.50$ | $-0.50$ | $-0.18$ | $0.27$ |
| Roof strip m | $-0.59$ | $-0.77$ | $-0.99$ | $-0.23$ | $-0.59$ |
| Roof strip n | $-0.50$ | $-0.54$ | $-0.86$ | $-1.08$ | $-0.50$ |
| Wall strip o | $-0.81$ | $-0.90$ | $-0.59$ | $-0.45$ | $-0.81$ |
| Inside | $0.09\ /\ -0.09$ | $-0.14$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ |

**Outside minus inside, in kN/m²: what the area carries**

| Area | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Left wall | $0.63\ /\ 0.45$ | $0.45$ | $0.36\ /\ 0.18$ | $-0.09\ /\ -0.27$ | $-0.23\ /\ -0.41$ |
| Right wall | $-0.23\ /\ -0.41$ | $-0.18$ | $-0.23\ /\ -0.41$ | $-0.09\ /\ -0.27$ | $0.63\ /\ 0.45$ |
| Gable wall, rear | $-0.18\ /\ -0.36$ | $-0.05$ | $0.36\ /\ 0.18$ | $0.68\ /\ 0.50$ | $-0.18\ /\ -0.36$ |
| Gable wall, front | $-0.18\ /\ -0.36$ | $-0.14$ | $-0.23\ /\ -0.41$ | $-0.14\ /\ -0.32$ | $-0.18\ /\ -0.36$ |
| Roof, left rear | $0.36\ /\ 0.18$ | $0.41$ | $0.27\ /\ -0.27$ | $-0.32\ /\ -0.50$ | $-0.41\ /\ -0.59$ |
| Roof, left front | $0.36\ /\ 0.18$ | $0.32\ /\ -0.05$ | $-0.05\ /\ -0.23$ | $-0.09\ /\ -0.27$ | $-0.41\ /\ -0.59$ |
| Roof, right rear | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.63\ /\ -0.81$ | $-0.32\ /\ -0.50$ | $0.36\ /\ 0.18$ |
| Roof, right front | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.41\ /\ -0.59$ | $-0.09\ /\ -0.27$ | $0.36\ /\ 0.18$ |
| Roof strip m | $-0.50\ /\ -0.68$ | $-0.63$ | $-0.90\ /\ -1.08$ | $-0.14\ /\ -0.32$ | $-0.50\ /\ -0.68$ |
| Roof strip n | $-0.41\ /\ -0.59$ | $-0.41$ | $-0.77\ /\ -0.95$ | $-0.99\ /\ -1.17$ | $-0.41\ /\ -0.59$ |
| Wall strip o | $-0.72\ /\ -0.90$ | $-0.77$ | $-0.50\ /\ -0.68$ | $-0.36\ /\ -0.54$ | $-0.72\ /\ -0.90$ |

At the strips m, n and o the pressure is locally higher; these strips are b/10 and d/10 wide, and the figure for table 36 shows where they lie. Their forces are not added to those of the large areas. For tiles, panes and their fixings, the coefficient −2.0 applies at unfavourable points (SIA 261:2020, Annex C, figure 22).

#### Wind forces on the whole building

Along an axis, the reduction factor of the wall hit by the wind applies, at an angle the less favourable of the two; for the force on the roof it is 1.0. It is read from the diagram in the standard (SIA 261:2020, 6.3.3, figure 9).

**Wind force across the ridge, wind 0°, from the left** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
\begin{aligned}
  Q_{k,1} &= c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1} \\
  &= 0.81 \cdot 1 \cdot 0.89 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 300\,\mathrm{m}^{2} \\
  &= 194.9\,\mathrm{kN}
\end{aligned}
$$

**Wind force along the ridge, wind 90°, from the rear** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
\begin{aligned}
  Q_{k,2} &= c_{red,2} \cdot c_d \cdot c_{f2} \cdot q_p \cdot A_{ref,2} \\
  &= 0.86 \cdot 1 \cdot 0.9 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 120\,\mathrm{m}^{2} \\
  &= 83.7\,\mathrm{kN}
\end{aligned}
$$

**Vertical wind force, wind 45°, obliquely from the left** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
\begin{aligned}
  Q_{k,3} &= c_{red,3} \cdot c_d \cdot c_{f3} \cdot q_p \cdot A_{ref,3} \\
  &= 1 \cdot 1 \cdot \left(-0.43\right) \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 450\,\mathrm{m}^{2} \\
  &= -174.6\,\mathrm{kN}
\end{aligned}
$$

**Forces in kN: across to the right, along to the front, downwards**

| Wind | $c_{red}$ | $Q_{k,1}$ | $Q_{k,2}$ | $Q_{k,3}$ |
| ---: | ---: | ---: | ---: | ---: |
| 0°, from the left | $0.81$ | $194.9$ | $0.0$ | $-52.8$ |
| 15°, obliquely from the left | $0.86$ | $176.8$ | $9.3$ | $-101.5$ |
| 45°, obliquely from the left | $0.86$ | $158.2$ | $60.5$ | $-174.6$ |
| 90°, from the rear | $0.86$ | $0.0$ | $83.7$ | $-134.0$ |
| 180°, from the right | $0.81$ | $-194.9$ | $0.0$ | $-52.8$ |

They act at least 5 % of the building length away from the centre and twist the building (SIA 261:2020, 6.2.3.4).

#### Reduction factors of the wind

$$
\psi_0 = 0.6
$$

$$
\psi_1 = 0.5
$$

$$
\psi_2 = 0
$$

#### Not calculated

> **Note:** Not included are open halls, canopies, sawtooth roofs and high-rises, friction along large areas, neighbouring buildings and a steep drop next to the building.

### Beam system: Rahmen

**Cross-section area, “Stütze 300×300” (Rectangle)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}} = 300\,\mathrm{mm} \cdot 300\,\mathrm{mm} = 90000\,\mathrm{mm}^{2}
$$

**Second moment of area about y, “Stütze 300×300” (Rectangle)**

$$
I_{y,\text{Q1}} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12} = \frac{300\,\mathrm{mm} \cdot \left(300\,\mathrm{mm}\right)^{3}}{12} = 675\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Cross-section area, “Unterzug” (gross cross-section of the Cross-section analysis “Unterzug”)**

$$
A_{\text{Q2}} = 180000\,\mathrm{mm}^{2}
$$

**Second moment of area, “Unterzug” (gross cross-section of the Cross-section analysis “Unterzug”)**

$$
I_{\text{Q2}} = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Axial stiffness, “Stütze 300×300” of C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 90000\,\mathrm{mm}^{2} = 3026\,\mathrm{MN}
$$

**Flexural stiffness, “Stütze 300×300” of C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y,\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 675\,\cdot 10^{6}\,\mathrm{mm}^{4} = 22693\,\mathrm{kNm}^{2}
$$

**Gravitational acceleration for the self-weight (as set by the user)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Self-weight, “Stütze 300×300” of C30/37**

$$
g_{k,\text{Q1}} = \rho_{sb} \cdot g \cdot A_{\text{Q1}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 90000\,\mathrm{mm}^{2} = 2.25\,\mathrm{kN}/\mathrm{m}
$$

**Axial stiffness, “Unterzug” of C30/37**

$$
EA_{\text{Q2}} = E_{cm} \cdot A_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 180000\,\mathrm{mm}^{2} = 6052\,\mathrm{MN}
$$

**Flexural stiffness, “Unterzug” of C30/37**

$$
EI_{\text{Q2}} = E_{cm} \cdot I_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 5400\,\cdot 10^{6}\,\mathrm{mm}^{4} = 181547\,\mathrm{kNm}^{2}
$$

**Self-weight, “Unterzug” of C30/37**

$$
g_{k,\text{Q2}} = \rho_{sb} \cdot g \cdot A_{\text{Q2}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 180000\,\mathrm{mm}^{2} = 4.5\,\mathrm{kN}/\mathrm{m}
$$

> **Assumption:** Stiffness: E\_cm of the concrete, E\_a of the structural steel or the E of a user-defined material; for a cross-section from a slab or a cross-section analysis, optionally its E\_eq at N and M, a secant stiffness (SIA 262:2025, 4.1.4.1.2). Calculated on the uncracked cross-section, as the standard generally provides for the analysis (4.1.4.1.3), but without the reinforcement and without shear deformation. Equilibrium on the undeformed system (first-order theory): this holds as long as second-order effects remain small (4.1.3.2.2). Slender structural members in compression are to be verified according to 4.3.7; an inclination according to 4.1.3.2.3, (17) can be applied as a horizontal load.

> **Assumption:** The deflection w is measured from the supports (SIA 262:2025, 4.4.3.1.1), for a cantilever over twice the length (SIA 260:2013, 1.2.2). Nodes within the span do not interrupt it. Where another member is attached to a node, the stricter reading applies: the span up to it or the one passing over it (by default, not looked up). w applies short-term, with the E entered and the uncracked cross-section, for concrete the lower bound (SIA 262:2025, 4.4.3.2.2); cracks and creep are not included.

**Bars**

| Member | Nodes | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Cross-section | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Hinge | Line support |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $4.000$ | $90.0$ | Stütze 300×300 | $3026$ | $22693$ | – | – |
| L2 | K2 – K3 | $6.000$ | $0.0$ | Unterzug | $6052$ | $181547$ | – | – |
| L3 | K3 – K4 | $4.000$ | $-90.0$ | Stütze 300×300 | $3026$ | $22693$ | Start | – |

**Support**

| Support | Nodes | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fixed | fixed | fixed |
| A2 | K4 | fixed | fixed | free |

**Stiffness matrix of a member, in its axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**From the axes of the system to those of the member**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Work-equivalent nodal forces of the loads on a member**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Global stiffness matrix and system of equations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

A hinge gives the end of the member its own rotation as an unknown; the node rotates independently of it.

**Stiffness matrix L1, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Stiffness matrix L2, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 1.009 \cdot 10^{6} & 0 & 0 & -1.009 \cdot 10^{6} & 0 & 0 \\ 0 & 10086 & 30258 & 0 & -10086 & 30258 \\ 0 & 30258 & 121031 & 0 & -30258 & 60516 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.009 \cdot 10^{6} & 0 & 0 \\ 0 & -10086 & -30258 & 0 & 10086 & -30258 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 \end{bmatrix}
$$

**Stiffness matrix L3, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Internal forces from the forces at the ends of the member**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Elastic curve and longitudinal displacement**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

8 unknowns: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. φ(L3, Start), 8. φ(K4).

**Global stiffness matrix (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 1.013 \cdot 10^{6} & 0 & 8510 & -1.009 \cdot 10^{6} & 0 & 0 & 0 & 0 \\ 0 & 766530 & 30258 & 0 & -10086 & 30258 & 0 & 0 \\ 8510 & 30258 & 143724 & 0 & -30258 & 60516 & 0 & 0 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.013 \cdot 10^{6} & 0 & 0 & 8510 & 8510 \\ 0 & -10086 & -30258 & 0 & 766530 & -30258 & 0 & 0 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 & 0 & 0 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 22693 & 11347 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 11347 & 22693 \end{bmatrix}
$$

#### Load case “Eigengewicht”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -18.00 \\ -13.50 \\ 0 \\ -18.00 \\ 13.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 4.198 \cdot 10^{-4} \\ -2.406 \cdot 10^{-5} \\ -2.099 \cdot 10^{-4} \\ 4.198 \cdot 10^{-4} \\ -2.353 \cdot 10^{-5} \\ 2.166 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.42$ | $-0.02$ | $-0.210$ |
| K3 | $0.42$ | $-0.02$ | $0.217$ |
| K4 | $0.00$ | $0.00$ | $-0.105$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-22.7$ | $0.0$ | $-1.2$ | $-13.7$ | $0.0$ | $-1.2$ |
| L2 | $0.0$ | $13.7$ | $-1.2$ | $0.0$ | $-13.3$ | $0.0$ |
| L3 | $-13.3$ | $0.0$ | $0.0$ | $-22.3$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $22.7$ | $1.2$ |
| A2 (K4) | $0.0$ | $22.3$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $0.40$ | $14869$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.10$ | $38117$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-45.000$ | $45.000$ | $0.000$ | kN |
| $\sum M_0$ | $-135.000$ | $135.000$ | $0.000$ | kNm |

#### Load case “Auflast”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -60.00 \\ -60.00 \\ 0 \\ -60.00 \\ 60.00 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001866 \\ -8.048 \cdot 10^{-5} \\ -9.328 \cdot 10^{-4} \\ 0.001866 \\ -7.815 \cdot 10^{-5} \\ 9.627 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.87$ | $-0.08$ | $-0.933$ |
| K3 | $1.87$ | $-0.08$ | $0.963$ |
| K4 | $0.00$ | $0.00$ | $-0.466$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-60.9$ | $0.0$ | $-5.3$ | $-60.9$ | $0.0$ | $-5.3$ |
| L2 | $0.0$ | $60.9$ | $-5.3$ | $0.0$ | $-59.1$ | $0.0$ |
| L3 | $-59.1$ | $0.0$ | $0.0$ | $-59.1$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $60.9$ | $5.3$ |
| A2 (K4) | $0.0$ | $59.1$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $1.79$ | $3345$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.47$ | $8576$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-120.000$ | $120.000$ | $0.000$ | kN |
| $\sum M_0$ | $-360.000$ | $360.000$ | $0.000$ | kNm |

#### Load case “Wind”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ 0 \\ 4.000 \\ 0 \\ 0 \\ 0 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001577 \\ 1.658 \cdot 10^{-6} \\ -8.347 \cdot 10^{-5} \\ 0.001577 \\ -1.658 \cdot 10^{-6} \\ 4.090 \cdot 10^{-5} \\ -3.943 \cdot 10^{-4} \\ -3.943 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.58$ | $0.00$ | $-0.083$ |
| K3 | $1.58$ | $0.00$ | $0.041$ |
| K4 | $0.00$ | $0.00$ | $-0.394$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $1.3$ | $12.0$ | $-16.5$ | $1.3$ | $0.0$ | $7.5$ |
| L2 | $0.0$ | $-1.3$ | $7.5$ | $0.0$ | $-1.3$ | $0.0$ |
| L3 | $-1.3$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $-1.3$ | $16.5$ |
| A2 (K4) | $0.0$ | $1.3$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $4.00$ | L1 | $3.00$ | $0.15$ | $26583$ |
| L2 | $6.00$ | L2 | $2.54$ | $0.10$ | $62669$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum M_0$ | $-24.000$ | $24.000$ | $0.000$ | kNm |

#### Combination “GZT”

1\.35 · Eigengewicht + 1.35 · Auflast + 1.5 · Wind

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 9.000 \\ -105.3 \\ -93.22 \\ 0 \\ -105.3 \\ 99.23 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.005451 \\ -1.386 \cdot 10^{-4} \\ -0.001668 \\ 0.005451 \\ -1.398 \cdot 10^{-4} \\ 0.001653 \\ -0.001363 \\ -0.001363 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $5.45$ | $-0.14$ | $-1.668$ |
| K3 | $5.45$ | $-0.14$ | $1.653$ |
| K4 | $0.00$ | $0.00$ | $-1.363$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-111.0$ | $18.0$ | $-33.5$ | $-98.8$ | $0.0$ | $2.5$ |
| L2 | $0.0$ | $98.8$ | $2.5$ | $0.0$ | $-99.6$ | $0.0$ |
| L3 | $-99.6$ | $0.0$ | $0.0$ | $-111.8$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-18.0$ | $111.0$ | $33.5$ |
| A2 (K4) | $0.0$ | $111.8$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $3.11$ | $1932$ |
| L1 | $4.00$ | L1 | $1.37$ | $-0.79$ | $5038$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $18.000$ | $-18.000$ | $0.000$ | kN |
| $\sum F_z$ | $-222.750$ | $222.750$ | $0.000$ | kN |
| $\sum M_0$ | $-704.250$ | $704.250$ | $0.000$ | kNm |

#### Combination “GZG”

1 · Eigengewicht + 1 · Auflast + 1 · Wind

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ -78.00 \\ -69.50 \\ 0 \\ -78.00 \\ 73.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.003862 \\ -1.029 \cdot 10^{-4} \\ -0.001226 \\ 0.003862 \\ -1.033 \cdot 10^{-4} \\ 0.001220 \\ -9.656 \cdot 10^{-4} \\ -9.656 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $3.86$ | $-0.10$ | $-1.226$ |
| K3 | $3.86$ | $-0.10$ | $1.220$ |
| K4 | $0.00$ | $0.00$ | $-0.966$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-82.3$ | $12.0$ | $-23.0$ | $-73.3$ | $0.0$ | $1.0$ |
| L2 | $0.0$ | $73.3$ | $1.0$ | $0.0$ | $-73.7$ | $0.0$ |
| L3 | $-73.7$ | $0.0$ | $0.0$ | $-82.7$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $82.3$ | $23.0$ |
| A2 (K4) | $0.0$ | $82.7$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $2.29$ | $2620$ |
| L1 | $4.00$ | L1 | $1.42$ | $-0.58$ | $6882$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $-165.000$ | $165.000$ | $0.000$ | kN |
| $\sum M_0$ | $-519.000$ | $519.000$ | $0.000$ | kNm |

#### Combination “Quasi-permanent”

1 · Eigengewicht + 1 · Auflast

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -78.00 \\ -73.50 \\ 0 \\ -78.00 \\ 73.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.002285 \\ -1.045 \cdot 10^{-4} \\ -0.001143 \\ 0.002285 \\ -1.017 \cdot 10^{-4} \\ 0.001179 \\ -5.713 \cdot 10^{-4} \\ -5.713 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $2.29$ | $-0.10$ | $-1.143$ |
| K3 | $2.29$ | $-0.10$ | $1.179$ |
| K4 | $0.00$ | $0.00$ | $-0.571$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-83.6$ | $0.0$ | $-6.5$ | $-74.6$ | $0.0$ | $-6.5$ |
| L2 | $0.0$ | $74.6$ | $-6.5$ | $0.0$ | $-72.4$ | $0.0$ |
| L3 | $-72.4$ | $0.0$ | $0.0$ | $-81.4$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $83.6$ | $6.5$ |
| A2 (K4) | $0.0$ | $81.4$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $2.20$ | $2731$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.57$ | $7001$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-165.000$ | $165.000$ | $0.000$ | kN |
| $\sum M_0$ | $-495.000$ | $495.000$ | $0.000$ | kNm |

### Beam system: Frame of a hall

**Cross-section area, “HEA 300” (HEA 300, about y, the strong axis)**

$$
\begin{aligned}
  A &= 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2} \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 14\,\mathrm{mm} + \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right) \cdot 8.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \\
  &= 112.53\,\mathrm{cm}^{2}
\end{aligned}
$$

**Second moment of area about y, “HEA 300” (HEA 300, about y, the strong axis)**

$$
\begin{aligned}
  I_y &= \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right) \\
  &= \frac{8.5\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right)^{3}}{12} + \frac{300\,\mathrm{mm} \cdot \left(14\,\mathrm{mm}\right)^{3}}{6} + \frac{300\,\mathrm{mm} \cdot 14\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 14\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(27\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \cdot \left(\frac{290\,\mathrm{mm}}{2} - 14\,\mathrm{mm} - 0.2234 \cdot 27\,\mathrm{mm}\right)^{2}\right) \\
  &= 18263.48\,\mathrm{cm}^{4}
\end{aligned}
$$

**Axial stiffness, “HEA 300” of S355**

$$
EA = E_a \cdot A = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 2363\,\mathrm{MN}
$$

**Flexural stiffness, “HEA 300” of S355**

$$
EI = E_a \cdot I_y = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 18263.48\,\mathrm{cm}^{4} = 38353\,\mathrm{kNm}^{2}
$$

**Gravitational acceleration for the self-weight (as set by the user)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Self-weight, “HEA 300” of S355**

$$
g_k = \rho_a \cdot g \cdot A = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 0.88\,\mathrm{kN}/\mathrm{m}
$$

> **Assumption:** Stiffness: E\_cm of the concrete, E\_a of the structural steel or the E of a user-defined material; for a cross-section from a slab or a cross-section analysis, optionally its E\_eq at N and M, a secant stiffness (SIA 262:2025, 4.1.4.1.2). Calculated on the uncracked cross-section, as the standard generally provides for the analysis (4.1.4.1.3), but without the reinforcement and without shear deformation. Equilibrium on the undeformed system (first-order theory): this holds as long as second-order effects remain small (4.1.3.2.2). Slender structural members in compression are to be verified according to 4.3.7; an inclination according to 4.1.3.2.3, (17) can be applied as a horizontal load.

> **Assumption:** The deflection w is measured from the supports (SIA 262:2025, 4.4.3.1.1), for a cantilever over twice the length (SIA 260:2013, 1.2.2). Nodes within the span do not interrupt it. Where another member is attached to a node, the stricter reading applies: the span up to it or the one passing over it (by default, not looked up). w applies short-term, with the E entered and the uncracked cross-section, for concrete the lower bound (SIA 262:2025, 4.4.3.2.2); cracks and creep are not included.

**Bars**

| Member | Nodes | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Cross-section | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Hinge | Line support |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $6.000$ | $90.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L2 | K2 – K3 | $11.705$ | $20.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L3 | K3 – K4 | $5.657$ | $-45.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L4 | K4 – K5 | $6.000$ | $-90.0$ | HEA 300 | $2363$ | $38353$ | – | – |

**Support**

| Support | Nodes | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fixed | fixed | fixed |
| A2 | K5 | fixed | fixed | fixed |

The line load is the area load times the tributary width. Snow and imposed load act vertically per m on plan, wind across the member: pressure is positive, suction negative.

**Loads from snow, wind and use**

| Load | Source | Area load [kN/m²] | Tributary width [m] | Line load [kN/m] |
| ---: | ---: | ---: | ---: | ---: |
| P5 | Hall with duopitch roof – Wind 0°, from the left: Left wall, greatest pressure | $0.63$ | $5.00$ | $3.16$ |
| P1 | Hall with duopitch roof – Snow, uniform: Roof, left | $1.26$ | $5.00$ | $6.30$ |
| P2 | Imposed load H: Roof | $0.40$ | $5.00$ | $2.00$ |
| P6 | Hall with duopitch roof – Wind 0°, from the left: Roof, left front, greatest pressure | $0.36$ | $5.00$ | $1.80$ |
| P3 | Hall with duopitch roof – Snow, uniform: Roof, right | $0.63$ | $5.00$ | $3.15$ |
| P4 | Imposed load H: Roof | $0.40$ | $5.00$ | $2.00$ |
| P7 | Hall with duopitch roof – Wind 0°, from the left: Roof, right front, greatest pressure | $-0.41$ | $5.00$ | $-2.03$ |
| P8 | Hall with duopitch roof – Wind 0°, from the left: Right wall, greatest pressure | $-0.23$ | $5.00$ | $-1.13$ |

The imposed loads are characteristic values per SIA 261:2020, table 8.

#### Combinations from the actions

The permanent loads all act with 1.35 or all with 0.8 (SIA 260:2013, table 1). One of the variable ones leads at a time, the others accompany it with ψ₀; one that relieves is left out. The leading one comes first in the name. Of snow, wind and temperature, only one load case ever acts at a time.

**Structural safety** *(SIA 260:2013, 4.4.3.4, eq. (16))*

$$
E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Serviceability, characteristic** *(SIA 260:2013, 4.4.4.4, eq. (20))*

$$
E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Serviceability, frequent** *(SIA 260:2013, 4.4.4.4, eq. (21))*

$$
E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Serviceability, quasi-permanent** *(SIA 260:2013, 4.4.4.4, eq. (22))*

$$
E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Factors per load case (SIA 260:2013, table 2)**

| Load case | Action | $\gamma$ | $\psi_0$ | $\psi_1$ | $\psi_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Self-weight | permanent | $1.35\ /\ 0.80$ | – | – | – |
| Snow | Snow, h₀ = 600 m from “Hall with duopitch roof” | $1.50$ | $0.90$ | $0.58$ | $0.00$ |
| Wind | Wind | $1.50$ | $0.60$ | $0.50$ | $0.00$ |
| Imposed load | Imposed load, Roof | $1.50$ | $0.00$ | $0.00$ | $0.00$ |

**Combinations: Structural safety**

| Combination | Self-weight | Snow | Wind | Imposed load |
| ---: | ---: | ---: | ---: | ---: |
| ULS: permanent loads only | $1.35$ | – | – | – |
| ULS: Snow | $1.35$ | $1.50$ | – | – |
| ULS: Wind | $1.35$ | – | $1.50$ | – |
| ULS: Imposed load | $1.35$ | – | – | $1.50$ |
| ULS: Snow + Wind | $1.35$ | $1.50$ | $0.60$ | – |
| ULS: Wind + Snow | $1.35$ | $0.90$ | $1.50$ | – |
| ULS: Imposed load + Snow | $1.35$ | $0.90$ | – | $1.50$ |
| ULS: Imposed load + Wind | $1.35$ | – | $0.60$ | $1.50$ |
| ULS: Imposed load + Snow + Wind | $1.35$ | $0.90$ | $0.60$ | $1.50$ |
| ULS favourable: permanent loads only | $0.80$ | – | – | – |
| ULS favourable: Snow | $0.80$ | $1.50$ | – | – |
| ULS favourable: Wind | $0.80$ | – | $1.50$ | – |
| ULS favourable: Imposed load | $0.80$ | – | – | $1.50$ |
| ULS favourable: Snow + Wind | $0.80$ | $1.50$ | $0.60$ | – |
| ULS favourable: Wind + Snow | $0.80$ | $0.90$ | $1.50$ | – |
| ULS favourable: Imposed load + Snow | $0.80$ | $0.90$ | – | $1.50$ |
| ULS favourable: Imposed load + Wind | $0.80$ | – | $0.60$ | $1.50$ |
| ULS favourable: Imposed load + Snow + Wind | $0.80$ | $0.90$ | $0.60$ | $1.50$ |

**Combinations: Serviceability, characteristic**

| Combination | Self-weight | Snow | Wind | Imposed load |
| ---: | ---: | ---: | ---: | ---: |
| SLS characteristic: permanent loads only | $1.00$ | – | – | – |
| SLS characteristic: Snow | $1.00$ | $1.00$ | – | – |
| SLS characteristic: Wind | $1.00$ | – | $1.00$ | – |
| SLS characteristic: Imposed load | $1.00$ | – | – | $1.00$ |
| SLS characteristic: Snow + Wind | $1.00$ | $1.00$ | $0.60$ | – |
| SLS characteristic: Wind + Snow | $1.00$ | $0.90$ | $1.00$ | – |
| SLS characteristic: Imposed load + Snow | $1.00$ | $0.90$ | – | $1.00$ |
| SLS characteristic: Imposed load + Wind | $1.00$ | – | $0.60$ | $1.00$ |
| SLS characteristic: Imposed load + Snow + Wind | $1.00$ | $0.90$ | $0.60$ | $1.00$ |

**Combinations: Serviceability, frequent**

| Combination | Self-weight | Snow | Wind | Imposed load |
| ---: | ---: | ---: | ---: | ---: |
| SLS frequent: permanent loads only | $1.00$ | – | – | – |
| SLS frequent: Snow | $1.00$ | $0.58$ | – | – |
| SLS frequent: Wind | $1.00$ | – | $0.50$ | – |

**Combinations: Serviceability, quasi-permanent**

| Combination | Self-weight | Snow | Wind | Imposed load |
| ---: | ---: | ---: | ---: | ---: |
| SLS quasi-permanent: permanent loads only | $1.00$ | – | – | – |

**Stiffness matrix of a member, in its axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**From the axes of the system to those of the member**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Work-equivalent nodal forces of the loads on a member**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Global stiffness matrix and system of equations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Stiffness matrix L1, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Stiffness matrix L2, L = 11.705 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 201892 & 0 & 0 & -201892 & 0 & 0 \\ 0 & 287.0 & 1680 & 0 & -287.0 & 1680 \\ 0 & 1680 & 13107 & 0 & -1680 & 6553 \\ -201892 & 0 & 0 & 201892 & 0 & 0 \\ 0 & -287.0 & -1680 & 0 & 287.0 & -1680 \\ 0 & 1680 & 6553 & 0 & -1680 & 13107 \end{bmatrix}
$$

**Stiffness matrix L3, L = 5.657 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 417738 & 0 & 0 & -417738 & 0 & 0 \\ 0 & 2542 & 7191 & 0 & -2542 & 7191 \\ 0 & 7191 & 27120 & 0 & -7191 & 13560 \\ -417738 & 0 & 0 & 417738 & 0 & 0 \\ 0 & -2542 & -7191 & 0 & 2542 & -7191 \\ 0 & 7191 & 13560 & 0 & -7191 & 27120 \end{bmatrix}
$$

**Stiffness matrix L4, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L4}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Internal forces from the forces at the ends of the member**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Elastic curve and longitudinal displacement**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

9 unknowns: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. u\_x(K4), 8. u\_z(K4), 9. φ(K4).

**Global stiffness matrix (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 180477 & 64749 & 5818 & -178347 & -64749 & -574.0 & 0 & 0 & 0 \\ 64749 & 417679 & 1579 & -64749 & -23832 & 1579 & 0 & 0 & 0 \\ 5818 & 1579 & 38676 & 574.0 & -1579 & 6553 & 0 & 0 & 0 \\ -178347 & -64749 & 574.0 & 388487 & -142849 & 5659 & -210140 & 207598 & 5085 \\ -64749 & -23832 & -1579 & -142849 & 233972 & 3506 & 207598 & -210140 & 5085 \\ -574.0 & 1579 & 6553 & 5659 & 3506 & 40227 & -5085 & -5085 & 13560 \\ 0 & 0 & 0 & -210140 & 207598 & -5085 & 212271 & -207598 & 1307 \\ 0 & 0 & 0 & 207598 & -210140 & -5085 & -207598 & 603987 & -5085 \\ 0 & 0 & 0 & 5085 & 5085 & 13560 & 1307 & -5085 & 52689 \end{bmatrix}
$$

#### ULS envelope

The smallest and the largest value from 18 combinations, each with the one it comes from. Values from different combinations do not act at the same time.

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | from | largest | $x\ [\mathrm{m}]$ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-91.5\ \mathrm{kN}$ | $0.00$ | ULS: Snow + Wind | $-5.9\ \mathrm{kN}$ | $6.00$ | ULS favourable: permanent loads only |
| L1 | $V$ | $-32.7\ \mathrm{kN}$ | $0.00$ | ULS: Snow | $31.7\ \mathrm{kN}$ | $0.00$ | ULS favourable: Wind |
| L1 | $M$ | $-124.4\ \mathrm{kNm}$ | $6.00$ | ULS: Snow | $71.8\ \mathrm{kNm}$ | $0.00$ | ULS: Snow |
| L2 | $N$ | $-58.1\ \mathrm{kN}$ | $0.00$ | ULS: Snow | $0.2\ \mathrm{kN}$ | $11.70$ | ULS favourable: Wind |
| L2 | $V$ | $-54.6\ \mathrm{kN}$ | $11.70$ | ULS: Snow + Wind | $68.9\ \mathrm{kN}$ | $0.00$ | ULS: Snow + Wind |
| L2 | $M$ | $-124.4\ \mathrm{kNm}$ | $0.00$ | ULS: Snow | $107.2\ \mathrm{kNm}$ | $6.53$ | ULS: Snow + Wind |
| L3 | $N$ | $-74.8\ \mathrm{kN}$ | $5.66$ | ULS: Snow + Wind | $-3.6\ \mathrm{kN}$ | $0.00$ | ULS favourable: permanent loads only |
| L3 | $V$ | $-23.4\ \mathrm{kN}$ | $5.66$ | ULS: Imposed load + Snow | $4.5\ \mathrm{kN}$ | $5.66$ | ULS favourable: Wind |
| L3 | $M$ | $-108.9\ \mathrm{kNm}$ | $5.66$ | ULS: Snow + Wind | $-0.9\ \mathrm{kNm}$ | $0.35$ | ULS favourable: permanent loads only |
| L4 | $N$ | $-74.4\ \mathrm{kN}$ | $6.00$ | ULS: Imposed load + Snow + Wind | $-6.4\ \mathrm{kN}$ | $0.00$ | ULS favourable: permanent loads only |
| L4 | $V$ | $2.6\ \mathrm{kN}$ | $0.00$ | ULS favourable: permanent loads only | $48.7\ \mathrm{kN}$ | $6.00$ | ULS: Wind + Snow |
| L4 | $M$ | $-108.9\ \mathrm{kNm}$ | $0.00$ | ULS: Snow + Wind | $161.8\ \mathrm{kNm}$ | $6.00$ | ULS: Wind + Snow |

**Support reactions, acting on the structure**

| Support | Quantity | smallest | from | largest | from |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-31.7\ \mathrm{kN}$ | ULS favourable: Wind | $32.7\ \mathrm{kN}$ | ULS: Snow |
| A1 (K1) | $R_z$ | $10.1\ \mathrm{kN}$ | ULS favourable: permanent loads only | $91.5\ \mathrm{kN}$ | ULS: Snow + Wind |
| A1 (K1) | $M$ | $-71.8\ \mathrm{kNm}$ | ULS: Snow | $98.1\ \mathrm{kNm}$ | ULS favourable: Wind |
| A2 (K5) | $R_x$ | $-48.7\ \mathrm{kN}$ | ULS: Wind + Snow | $-2.6\ \mathrm{kN}$ | ULS favourable: permanent loads only |
| A2 (K5) | $R_z$ | $10.6\ \mathrm{kN}$ | ULS favourable: permanent loads only | $74.4\ \mathrm{kN}$ | ULS: Imposed load + Snow + Wind |
| A2 (K5) | $M$ | $7.9\ \mathrm{kNm}$ | ULS favourable: permanent loads only | $161.8\ \mathrm{kNm}$ | ULS: Wind + Snow |

#### SLS envelope, characteristic

The smallest and the largest value from 9 combinations, each with the one it comes from. Values from different combinations do not act at the same time.

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | from | largest | $x\ [\mathrm{m}]$ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-74.3\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Imposed load + Snow + Wind | $-7.3\ \mathrm{kN}$ | $6.00$ | SLS characteristic: permanent loads only |
| L1 | $V$ | $-26.9\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Imposed load + Snow | $19.6\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Wind |
| L1 | $M$ | $-101.3\ \mathrm{kNm}$ | $6.00$ | SLS characteristic: Imposed load + Snow | $59.8\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: Imposed load + Snow |
| L1 | $w$ | $-4.00\ \mathrm{mm}$ | $3.32$ | SLS characteristic: Wind + Snow | $0.08\ \mathrm{mm}$ | $0.33$ | SLS characteristic: Imposed load + Snow |
| L2 | $N$ | $-47.4\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Imposed load + Snow | $-0.8\ \mathrm{kN}$ | $11.70$ | SLS characteristic: Wind |
| L2 | $V$ | $-45.2\ \mathrm{kN}$ | $11.70$ | SLS characteristic: Imposed load + Snow + Wind | $56.5\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Imposed load + Snow + Wind |
| L2 | $M$ | $-101.3\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: Imposed load + Snow | $88.9\ \mathrm{kNm}$ | $6.50$ | SLS characteristic: Imposed load + Snow + Wind |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS characteristic: permanent loads only | $27.95\ \mathrm{mm}$ | $6.22$ | SLS characteristic: Imposed load + Snow + Wind |
| L3 | $N$ | $-64.2\ \mathrm{kN}$ | $5.66$ | SLS characteristic: Imposed load + Snow + Wind | $-4.4\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only |
| L3 | $V$ | $-19.4\ \mathrm{kN}$ | $5.66$ | SLS characteristic: Imposed load + Snow | $1.4\ \mathrm{kN}$ | $5.66$ | SLS characteristic: Wind |
| L3 | $M$ | $-92.9\ \mathrm{kNm}$ | $5.66$ | SLS characteristic: Imposed load + Snow + Wind | $-1.1\ \mathrm{kNm}$ | $0.35$ | SLS characteristic: permanent loads only |
| L3 | $w$ | $-6.13\ \mathrm{mm}$ | $3.03$ | SLS characteristic: Wind + Snow | $0.00\ \mathrm{mm}$ | $0.00$ | SLS characteristic: permanent loads only |
| L4 | $N$ | $-62.4\ \mathrm{kN}$ | $6.00$ | SLS characteristic: Imposed load + Snow + Wind | $-8.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only | $38.4\ \mathrm{kN}$ | $6.00$ | SLS characteristic: Wind + Snow |
| L4 | $M$ | $-92.9\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: Imposed load + Snow + Wind | $126.7\ \mathrm{kNm}$ | $6.00$ | SLS characteristic: Wind + Snow |
| L4 | $w$ | $-0.98\ \mathrm{mm}$ | $1.15$ | SLS characteristic: Imposed load + Snow | $3.11\ \mathrm{mm}$ | $4.32$ | SLS characteristic: Wind + Snow |

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.22$ | $27.95$ | $419$ | SLS characteristic: Imposed load + Snow + Wind |
| L3 | $5.66$ | L3 | $3.03$ | $-6.13$ | $923$ | SLS characteristic: Wind + Snow |
| L1 | $6.00$ | L1 | $3.32$ | $-4.00$ | $1499$ | SLS characteristic: Wind + Snow |
| L4 | $6.00$ | L4 | $4.32$ | $3.11$ | $1928$ | SLS characteristic: Wind + Snow |

**Support reactions, acting on the structure**

| Support | Quantity | smallest | from | largest | from |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-19.6\ \mathrm{kN}$ | SLS characteristic: Wind | $26.9\ \mathrm{kN}$ | SLS characteristic: Imposed load + Snow |
| A1 (K1) | $R_z$ | $12.6\ \mathrm{kN}$ | SLS characteristic: permanent loads only | $74.3\ \mathrm{kN}$ | SLS characteristic: Imposed load + Snow + Wind |
| A1 (K1) | $M$ | $-59.8\ \mathrm{kNm}$ | SLS characteristic: Imposed load + Snow | $61.7\ \mathrm{kNm}$ | SLS characteristic: Wind |
| A2 (K5) | $R_x$ | $-38.4\ \mathrm{kN}$ | SLS characteristic: Wind + Snow | $-3.3\ \mathrm{kN}$ | SLS characteristic: permanent loads only |
| A2 (K5) | $R_z$ | $13.3\ \mathrm{kN}$ | SLS characteristic: permanent loads only | $62.4\ \mathrm{kN}$ | SLS characteristic: Imposed load + Snow + Wind |
| A2 (K5) | $M$ | $9.9\ \mathrm{kNm}$ | SLS characteristic: permanent loads only | $126.7\ \mathrm{kNm}$ | SLS characteristic: Wind + Snow |

#### SLS envelope, frequent

The smallest and the largest value from 3 combinations, each with the one it comes from. Values from different combinations do not act at the same time.

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | from | largest | $x\ [\mathrm{m}]$ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-40.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: Snow | $-7.3\ \mathrm{kN}$ | $6.00$ | SLS frequent: permanent loads only |
| L1 | $V$ | $-14.3\ \mathrm{kN}$ | $0.00$ | SLS frequent: Snow | $8.1\ \mathrm{kN}$ | $0.00$ | SLS frequent: Wind |
| L1 | $M$ | $-54.0\ \mathrm{kNm}$ | $6.00$ | SLS frequent: Snow | $31.7\ \mathrm{kNm}$ | $0.00$ | SLS frequent: Snow |
| L1 | $w$ | $-1.67\ \mathrm{mm}$ | $4.12$ | SLS frequent: Snow | $0.04\ \mathrm{mm}$ | $0.32$ | SLS frequent: Snow |
| L2 | $N$ | $-25.3\ \mathrm{kN}$ | $0.00$ | SLS frequent: Snow | $-1.4\ \mathrm{kN}$ | $11.70$ | SLS frequent: Wind |
| L2 | $V$ | $-20.0\ \mathrm{kN}$ | $11.70$ | SLS frequent: Snow | $27.7\ \mathrm{kN}$ | $0.00$ | SLS frequent: Snow |
| L2 | $M$ | $-54.0\ \mathrm{kNm}$ | $0.00$ | SLS frequent: Snow | $40.1\ \mathrm{kNm}$ | $6.79$ | SLS frequent: Snow |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS frequent: permanent loads only | $12.05\ \mathrm{mm}$ | $6.41$ | SLS frequent: Snow |
| L3 | $N$ | $-30.2\ \mathrm{kN}$ | $5.66$ | SLS frequent: Snow | $-4.4\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only |
| L3 | $V$ | $-10.0\ \mathrm{kN}$ | $5.66$ | SLS frequent: Snow | $0.2\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only |
| L3 | $M$ | $-41.1\ \mathrm{kNm}$ | $5.66$ | SLS frequent: Snow | $-1.1\ \mathrm{kNm}$ | $0.35$ | SLS frequent: permanent loads only |
| L3 | $w$ | $-2.12\ \mathrm{mm}$ | $3.21$ | SLS frequent: Snow | $0.00\ \mathrm{mm}$ | $0.00$ | SLS frequent: permanent loads only |
| L4 | $N$ | $-33.8\ \mathrm{kN}$ | $6.00$ | SLS frequent: Snow | $-8.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only | $14.3\ \mathrm{kN}$ | $0.00$ | SLS frequent: Snow |
| L4 | $M$ | $-41.1\ \mathrm{kNm}$ | $0.00$ | SLS frequent: Snow | $44.6\ \mathrm{kNm}$ | $6.00$ | SLS frequent: Snow |
| L4 | $w$ | $-0.51\ \mathrm{mm}$ | $1.14$ | SLS frequent: Snow | $1.15\ \mathrm{mm}$ | $4.20$ | SLS frequent: Wind |

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.41$ | $12.05$ | $972$ | SLS frequent: Snow |
| L3 | $5.66$ | L3 | $3.21$ | $-2.12$ | $2670$ | SLS frequent: Snow |
| L1 | $6.00$ | L1 | $4.12$ | $-1.67$ | $3598$ | SLS frequent: Snow |
| L4 | $6.00$ | L4 | $4.20$ | $1.15$ | $5235$ | SLS frequent: Wind |

**Support reactions, acting on the structure**

| Support | Quantity | smallest | from | largest | from |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-8.1\ \mathrm{kN}$ | SLS frequent: Wind | $14.3\ \mathrm{kN}$ | SLS frequent: Snow |
| A1 (K1) | $R_z$ | $12.6\ \mathrm{kN}$ | SLS frequent: permanent loads only | $40.0\ \mathrm{kN}$ | SLS frequent: Snow |
| A1 (K1) | $M$ | $-31.7\ \mathrm{kNm}$ | SLS frequent: Snow | $26.9\ \mathrm{kNm}$ | SLS frequent: Wind |
| A2 (K5) | $R_x$ | $-14.3\ \mathrm{kN}$ | SLS frequent: Snow | $-3.3\ \mathrm{kN}$ | SLS frequent: permanent loads only |
| A2 (K5) | $R_z$ | $13.3\ \mathrm{kN}$ | SLS frequent: permanent loads only | $33.8\ \mathrm{kN}$ | SLS frequent: Snow |
| A2 (K5) | $M$ | $9.9\ \mathrm{kNm}$ | SLS frequent: permanent loads only | $44.6\ \mathrm{kNm}$ | SLS frequent: Snow |

Written out are the load cases, the combinations entered by hand and those that determine something in the whole system: the smallest or largest value of an internal force or the most severe deflection. 24 further combinations appear only in the tables above.

#### Load case “Self-weight”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

#### Load case “Snow”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -34.66 \\ -63.55 \\ 0 \\ -40.96 \\ 59.34 \\ 0 \\ -6.302 \\ 4.201 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001470 \\ -1.189 \cdot 10^{-4} \\ -0.002455 \\ 0.001594 \\ -0.008863 \\ 0.003852 \\ 0.01025 \\ -8.911 \cdot 10^{-5} \\ -4.730 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.47$ | $-0.12$ | $-2.455$ |
| K3 | $1.59$ | $-8.86$ | $3.852$ |
| K4 | $10.25$ | $-0.09$ | $-0.473$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-46.8$ | $-18.8$ | $40.8$ | $-46.8$ | $-18.8$ | $-72.2$ |
| L2 | $-33.7$ | $37.6$ | $-72.2$ | $-10.0$ | $-27.6$ | $-13.6$ |
| L3 | $-29.2$ | $-2.6$ | $-13.6$ | $-38.1$ | $-11.5$ | $-53.5$ |
| L4 | $-35.1$ | $18.8$ | $-53.5$ | $-35.1$ | $18.8$ | $59.5$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $18.8$ | $46.8$ | $-40.8$ |
| A2 (K5) | $-18.8$ | $35.1$ | $59.5$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.39$ | $16.52$ | $708$ |
| L3 | $5.66$ | L3 | $3.16$ | $-2.99$ | $1892$ |
| L1 | $6.00$ | L1 | $4.09$ | $-2.29$ | $2615$ |
| L4 | $6.00$ | L4 | $4.58$ | $1.10$ | $5469$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-81.927$ | $81.927$ | $0.000$ | kN |
| $\sum M_0$ | $-545.127$ | $545.127$ | $0.000$ | kNm |

#### Load case “Wind”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 13.09 \\ -9.927 \\ -11.13 \\ 7.671 \\ -5.866 \\ 26.02 \\ 7.445 \\ 4.061 \\ -2.030 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.01565 \\ -1.783 \cdot 10^{-5} \\ -0.003122 \\ 0.01528 \\ 0.001027 \\ 0.001748 \\ 0.01420 \\ -1.196 \cdot 10^{-5} \\ -0.002415 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $15.65$ | $-0.02$ | $-3.122$ |
| K3 | $15.28$ | $1.03$ | $1.748$ |
| K4 | $14.20$ | $-0.01$ | $-2.415$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-7.0$ | $22.9$ | $-69.6$ | $-7.0$ | $3.9$ | $10.7$ |
| L2 | $1.3$ | $7.9$ | $10.7$ | $1.3$ | $-13.2$ | $-20.0$ |
| L3 | $-11.4$ | $-6.7$ | $-20.0$ | $-11.4$ | $4.8$ | $-25.6$ |
| L4 | $-4.7$ | $11.4$ | $-25.6$ | $-4.7$ | $18.2$ | $63.3$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-22.9$ | $7.0$ | $69.6$ |
| A2 (K5) | $-18.2$ | $4.7$ | $63.3$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.30$ | $9.54$ | $1227$ |
| L3 | $5.66$ | L3 | $2.87$ | $-3.09$ | $1833$ |
| L1 | $6.00$ | L1 | $2.08$ | $-2.33$ | $2575$ |
| L4 | $6.00$ | L4 | $4.03$ | $2.05$ | $2931$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $41.061$ | $-41.061$ | $0.000$ | kN |
| $\sum F_z$ | $-11.732$ | $11.732$ | $0.000$ | kN |
| $\sum M_0$ | $-203.500$ | $203.500$ | $0.000$ | kNm |

#### Load case “Imposed load”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -11.00 \\ -20.17 \\ 0 \\ -15.00 \\ 17.50 \\ 0 \\ -4.000 \\ 2.667 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -9.512 \cdot 10^{-4} \\ -3.892 \cdot 10^{-5} \\ -7.167 \cdot 10^{-4} \\ 1.550 \cdot 10^{-4} \\ -0.003192 \\ 0.001223 \\ 0.003269 \\ -3.725 \cdot 10^{-5} \\ -5.583 \cdot 10^{-5} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.95$ | $-0.04$ | $-0.717$ |
| K3 | $0.15$ | $-3.19$ | $1.223$ |
| K4 | $3.27$ | $-0.04$ | $-0.056$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-15.3$ | $-6.6$ | $15.2$ | $-15.3$ | $-6.6$ | $-24.4$ |
| L2 | $-11.4$ | $12.1$ | $-24.4$ | $-3.9$ | $-8.5$ | $-3.2$ |
| L3 | $-9.4$ | $0.0$ | $-3.2$ | $-15.0$ | $-5.7$ | $-19.5$ |
| L4 | $-14.7$ | $6.6$ | $-19.5$ | $-14.7$ | $6.6$ | $20.2$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $6.6$ | $15.3$ | $-15.2$ |
| A2 (K5) | $-6.6$ | $14.7$ | $20.2$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.46$ | $5.17$ | $2263$ |
| L3 | $5.66$ | L3 | $3.30$ | $-0.86$ | $6581$ |
| L1 | $6.00$ | L1 | $4.17$ | $-0.71$ | $8426$ |
| L4 | $6.00$ | L4 | $4.68$ | $0.33$ | $18363$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-30.000$ | $30.000$ | $0.000$ | kN |
| $\sum M_0$ | $-225.000$ | $225.000$ | $0.000$ | kNm |

#### Combination “ULS: Snow”

1\.35 · Eigengewicht + 1.5 · Schnee

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -62.55 \\ -108.1 \\ 0 \\ -71.80 \\ 99.56 \\ 0 \\ -16.40 \\ 8.551 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.003011 \\ -2.126 \cdot 10^{-4} \\ -0.004111 \\ 0.002343 \\ -0.01549 \\ 0.006554 \\ 0.01746 \\ -1.701 \cdot 10^{-4} \\ -7.056 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-3.01$ | $-0.21$ | $-4.111$ |
| K3 | $2.34$ | $-15.49$ | $6.554$ |
| K4 | $17.46$ | $-0.17$ | $-0.706$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-87.3$ | $-32.7$ | $71.8$ | $-80.2$ | $-32.7$ | $-124.4$ |
| L2 | $-58.1$ | $64.2$ | $-124.4$ | $-17.8$ | $-46.7$ | $-22.0$ |
| L3 | $-49.8$ | $-3.6$ | $-22.0$ | $-68.0$ | $-21.7$ | $-93.6$ |
| L4 | $-63.4$ | $32.7$ | $-93.6$ | $-70.6$ | $32.7$ | $102.6$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $32.7$ | $87.3$ | $-71.8$ |
| A2 (K5) | $-32.7$ | $70.6$ | $102.6$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.40$ | $28.03$ | $418$ |
| L3 | $5.66$ | L3 | $3.19$ | $-4.99$ | $1134$ |
| L1 | $6.00$ | L1 | $4.11$ | $-3.89$ | $1544$ |
| L4 | $6.00$ | L4 | $4.60$ | $1.84$ | $3256$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-157.904$ | $157.904$ | $0.000$ | kN |
| $\sum M_0$ | $-1089.481$ | $1089.481$ | $0.000$ | kNm |

#### Combination “ULS: Snow + Wind”

1\.35 · Eigengewicht + 1.5 · Schnee + 0.6 · Wind

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -68.50 \\ -114.8 \\ 4.602 \\ -75.32 \\ 115.2 \\ 4.467 \\ -13.97 \\ 7.332 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006379 \\ -2.233 \cdot 10^{-4} \\ -0.005985 \\ 0.01151 \\ -0.01487 \\ 0.007603 \\ 0.02598 \\ -1.773 \cdot 10^{-4} \\ -0.002155 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.38$ | $-0.22$ | $-5.985$ |
| K3 | $11.51$ | $-14.87$ | $7.603$ |
| K4 | $25.98$ | $-0.18$ | $-2.155$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-91.5$ | $-19.0$ | $30.0$ | $-84.4$ | $-30.3$ | $-117.9$ |
| L2 | $-57.4$ | $68.9$ | $-117.9$ | $-17.1$ | $-54.6$ | $-34.0$ |
| L3 | $-56.7$ | $-7.6$ | $-34.0$ | $-74.8$ | $-18.9$ | $-108.9$ |
| L4 | $-66.2$ | $39.6$ | $-108.9$ | $-73.4$ | $43.6$ | $140.6$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $19.0$ | $91.5$ | $-30.0$ |
| A2 (K5) | $-43.6$ | $73.4$ | $140.6$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.24$ | $33.54$ | $349$ |
| L3 | $5.66$ | L3 | $3.10$ | $-6.82$ | $829$ |
| L1 | $6.00$ | L1 | $3.81$ | $-4.74$ | $1265$ |
| L4 | $6.00$ | L4 | $4.45$ | $3.01$ | $1993$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-164.943$ | $164.943$ | $0.000$ | kN |
| $\sum M_0$ | $-1211.581$ | $1211.581$ | $0.000$ | kNm |

#### Combination “ULS: Wind + Snow”

1\.35 · Eigengewicht + 1.5 · Wind + 0.9 · Schnee

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -56.64 \\ -86.68 \\ 11.51 \\ -56.02 \\ 103.0 \\ 11.17 \\ -6.531 \\ 2.984 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02135 \\ -1.680 \cdot 10^{-4} \\ -0.007322 \\ 0.02430 \\ -0.008629 \\ 0.006866 \\ 0.03261 \\ -1.346 \cdot 10^{-4} \\ -0.004045 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $21.35$ | $-0.17$ | $-7.322$ |
| K3 | $24.30$ | $-8.63$ | $6.866$ |
| K4 | $32.61$ | $-0.13$ | $-4.045$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-69.8$ | $12.9$ | $-57.1$ | $-62.6$ | $-15.5$ | $-65.0$ |
| L2 | $-36.0$ | $53.5$ | $-65.0$ | $-9.9$ | $-49.9$ | $-43.8$ |
| L3 | $-49.4$ | $-12.1$ | $-43.8$ | $-62.2$ | $-7.7$ | $-99.9$ |
| L4 | $-49.4$ | $38.5$ | $-99.9$ | $-56.6$ | $48.7$ | $161.8$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.9$ | $69.8$ | $57.1$ |
| A2 (K5) | $-48.7$ | $56.6$ | $161.8$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.96$ | $32.03$ | $365$ |
| L3 | $5.66$ | L3 | $3.00$ | $-7.80$ | $725$ |
| L1 | $6.00$ | L1 | $3.05$ | $-5.08$ | $1182$ |
| L4 | $6.00$ | L4 | $4.27$ | $4.17$ | $1439$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-126.345$ | $126.345$ | $0.000$ | kN |
| $\sum M_0$ | $-1067.656$ | $1067.656$ | $0.000$ | kNm |

#### Combination “ULS favourable: Wind”

0\.8 · Eigengewicht + 1.5 · Wind

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -21.15 \\ -24.28 \\ 11.51 \\ -14.93 \\ 45.28 \\ 11.17 \\ 1.973 \\ -1.713 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02300 \\ -4.706 \cdot 10^{-5} \\ -0.004938 \\ 0.02289 \\ 2.413 \cdot 10^{-4} \\ 0.003083 \\ 0.02253 \\ -3.954 \cdot 10^{-5} \\ -0.003621 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $23.00$ | $-0.05$ | $-4.938$ |
| K3 | $22.89$ | $0.24$ | $3.083$ |
| K4 | $22.53$ | $-0.04$ | $-3.621$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-20.7$ | $31.7$ | $-98.1$ | $-16.4$ | $3.2$ | $6.5$ |
| L2 | $-2.6$ | $16.5$ | $6.5$ | $0.2$ | $-22.9$ | $-31.0$ |
| L3 | $-20.7$ | $-9.9$ | $-31.0$ | $-23.5$ | $4.5$ | $-46.4$ |
| L4 | $-13.5$ | $19.8$ | $-46.4$ | $-17.7$ | $29.9$ | $102.8$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-31.7$ | $20.7$ | $98.1$ |
| A2 (K5) | $-29.9$ | $17.7$ | $102.8$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.46$ | $16.13$ | $726$ |
| L3 | $5.66$ | L3 | $2.90$ | $-4.92$ | $1150$ |
| L1 | $6.00$ | L1 | $2.18$ | $-3.59$ | $1673$ |
| L4 | $6.00$ | L4 | $4.08$ | $3.16$ | $1896$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-38.347$ | $38.347$ | $0.000$ | kN |
| $\sum M_0$ | $-466.312$ | $466.312$ | $0.000$ | kNm |

#### Combination “SLS characteristic: Imposed load + Snow + Wind”

1 · Eigengewicht + 1 · Nutzlast + 0.9 · Schnee + 0.6 · Wind

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -55.97 \\ -93.51 \\ 4.602 \\ -63.05 \\ 94.33 \\ 4.467 \\ -12.38 \\ 6.895 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006519 \\ -1.820 \cdot 10^{-4} \\ -0.005117 \\ 0.01072 \\ -0.01218 \\ 0.006314 \\ 0.02256 \\ -1.516 \cdot 10^{-4} \\ -0.001928 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.52$ | $-0.18$ | $-5.117$ |
| K3 | $10.72$ | $-12.18$ | $6.314$ |
| K4 | $22.56$ | $-0.15$ | $-1.928$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-74.3$ | $-13.1$ | $18.1$ | $-69.0$ | $-24.5$ | $-94.9$ |
| L2 | $-46.6$ | $56.5$ | $-94.9$ | $-14.3$ | $-45.2$ | $-28.6$ |
| L3 | $-47.0$ | $-6.2$ | $-28.6$ | $-64.2$ | $-16.5$ | $-92.9$ |
| L4 | $-57.1$ | $33.7$ | $-92.9$ | $-62.4$ | $37.8$ | $121.6$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $13.1$ | $74.3$ | $-18.1$ |
| A2 (K5) | $-37.8$ | $62.4$ | $121.6$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.22$ | $27.95$ | $419$ |
| L3 | $5.66$ | L3 | $3.10$ | $-5.76$ | $983$ |
| L1 | $6.00$ | L1 | $3.76$ | $-3.97$ | $1512$ |
| L4 | $6.00$ | L4 | $4.44$ | $2.63$ | $2284$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-136.709$ | $136.709$ | $0.000$ | kN |
| $\sum M_0$ | $-1039.041$ | $1039.041$ | $0.000$ | kNm |

#### Combination “SLS frequent: Snow”

1 · Eigengewicht + 0.583333 · Schnee

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -28.04 \\ -46.55 \\ 0 \\ -31.56 \\ 42.43 \\ 0 \\ -8.825 \\ 4.116 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001455 \\ -9.475 \cdot 10^{-5} \\ -0.001750 \\ 8.943 \cdot 10^{-4} \\ -0.006795 \\ 0.002822 \\ 0.007522 \\ -7.899 \cdot 10^{-5} \\ -2.730 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.45$ | $-0.09$ | $-1.750$ |
| K3 | $0.89$ | $-6.79$ | $2.822$ |
| K4 | $7.52$ | $-0.08$ | $-0.273$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-40.0$ | $-14.3$ | $31.7$ | $-34.7$ | $-14.3$ | $-54.0$ |
| L2 | $-25.3$ | $27.7$ | $-54.0$ | $-7.9$ | $-20.0$ | $-9.1$ |
| L3 | $-21.5$ | $-1.3$ | $-9.1$ | $-30.2$ | $-10.0$ | $-41.1$ |
| L4 | $-28.5$ | $14.3$ | $-41.1$ | $-33.8$ | $14.3$ | $44.6$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $14.3$ | $40.0$ | $-31.7$ |
| A2 (K5) | $-14.3$ | $33.8$ | $44.6$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.41$ | $12.05$ | $972$ |
| L3 | $5.66$ | L3 | $3.21$ | $-2.12$ | $2670$ |
| L1 | $6.00$ | L1 | $4.12$ | $-1.67$ | $3598$ |
| L4 | $6.00$ | L4 | $4.61$ | $0.79$ | $7632$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-73.727$ | $73.727$ | $0.000$ | kN |
| $\sum M_0$ | $-519.317$ | $519.317$ | $0.000$ | kNm |

#### Combination “SLS quasi-permanent: permanent loads only”

1 · Eigengewicht

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

### Beam system: Steel frame

**Cross-section area, “HEA 200” (HEA 200, about y, the strong axis)**

$$
\begin{aligned}
  A_{\text{Q1}} &= 2 \cdot b_{\text{Q1}} \cdot t_{f,\text{Q1}} + \left(h_{\text{Q1}} - 2 \cdot t_{f,\text{Q1}}\right) \cdot t_{w,\text{Q1}} + 4 \cdot 0.2146 \cdot \left(r_{\text{Q1}}\right)^{2} \\
  &= 2 \cdot 200\,\mathrm{mm} \cdot 10\,\mathrm{mm} + \left(190\,\mathrm{mm} - 2 \cdot 10\,\mathrm{mm}\right) \cdot 6.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(18\,\mathrm{mm}\right)^{2} \\
  &= 53.83\,\mathrm{cm}^{2}
\end{aligned}
$$

**Second moment of area about y, “HEA 200” (HEA 200, about y, the strong axis)**

$$
\begin{aligned}
  I_{y,\text{Q1}} &= \frac{t_{w,\text{Q1}} \cdot \left(h_{\text{Q1}} - 2 \cdot t_{f,\text{Q1}}\right)^{3}}{12} + \frac{b_{\text{Q1}} \cdot \left(t_{f,\text{Q1}}\right)^{3}}{6} + \frac{b_{\text{Q1}} \cdot t_{f,\text{Q1}} \cdot \left(h_{\text{Q1}} - t_{f,\text{Q1}}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r_{\text{Q1}}\right)^{4} + 0.2146 \cdot \left(r_{\text{Q1}}\right)^{2} \cdot \left(\frac{h_{\text{Q1}}}{2} - t_{f,\text{Q1}} - 0.2234 \cdot r_{\text{Q1}}\right)^{2}\right) \\
  &= \frac{6.5\,\mathrm{mm} \cdot \left(190\,\mathrm{mm} - 2 \cdot 10\,\mathrm{mm}\right)^{3}}{12} + \frac{200\,\mathrm{mm} \cdot \left(10\,\mathrm{mm}\right)^{3}}{6} + \frac{200\,\mathrm{mm} \cdot 10\,\mathrm{mm} \cdot \left(190\,\mathrm{mm} - 10\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(18\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(18\,\mathrm{mm}\right)^{2} \cdot \left(\frac{190\,\mathrm{mm}}{2} - 10\,\mathrm{mm} - 0.2234 \cdot 18\,\mathrm{mm}\right)^{2}\right) \\
  &= 3692.15\,\mathrm{cm}^{4}
\end{aligned}
$$

**Cross-section area, “IPE 300” (IPE 300, about y, the strong axis)**

$$
\begin{aligned}
  A_{\text{Q2}} &= 2 \cdot b_{\text{Q2}} \cdot t_{f,\text{Q2}} + \left(h_{\text{Q2}} - 2 \cdot t_{f,\text{Q2}}\right) \cdot t_{w,\text{Q2}} + 4 \cdot 0.2146 \cdot \left(r_{\text{Q2}}\right)^{2} \\
  &= 2 \cdot 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} + \left(300\,\mathrm{mm} - 2 \cdot 10.7\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(15\,\mathrm{mm}\right)^{2} \\
  &= 53.81\,\mathrm{cm}^{2}
\end{aligned}
$$

**Second moment of area about y, “IPE 300” (IPE 300, about y, the strong axis)**

$$
\begin{aligned}
  I_{y,\text{Q2}} &= \frac{t_{w,\text{Q2}} \cdot \left(h_{\text{Q2}} - 2 \cdot t_{f,\text{Q2}}\right)^{3}}{12} + \frac{b_{\text{Q2}} \cdot \left(t_{f,\text{Q2}}\right)^{3}}{6} + \frac{b_{\text{Q2}} \cdot t_{f,\text{Q2}} \cdot \left(h_{\text{Q2}} - t_{f,\text{Q2}}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r_{\text{Q2}}\right)^{4} + 0.2146 \cdot \left(r_{\text{Q2}}\right)^{2} \cdot \left(\frac{h_{\text{Q2}}}{2} - t_{f,\text{Q2}} - 0.2234 \cdot r_{\text{Q2}}\right)^{2}\right) \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(300\,\mathrm{mm} - 2 \cdot 10.7\,\mathrm{mm}\right)^{3}}{12} + \frac{150\,\mathrm{mm} \cdot \left(10.7\,\mathrm{mm}\right)^{3}}{6} + \frac{150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(300\,\mathrm{mm} - 10.7\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(15\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(15\,\mathrm{mm}\right)^{2} \cdot \left(\frac{300\,\mathrm{mm}}{2} - 10.7\,\mathrm{mm} - 0.2234 \cdot 15\,\mathrm{mm}\right)^{2}\right) \\
  &= 8356.1\,\mathrm{cm}^{4}
\end{aligned}
$$

**Axial stiffness, “HEA 200” of S355**

$$
EA_{\text{Q1}} = E_a \cdot A_{\text{Q1}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 53.83\,\mathrm{cm}^{2} = 1130\,\mathrm{MN}
$$

**Flexural stiffness, “HEA 200” of S355**

$$
EI_{\text{Q1}} = E_a \cdot I_{y,\text{Q1}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 3692.15\,\mathrm{cm}^{4} = 7754\,\mathrm{kNm}^{2}
$$

**Gravitational acceleration for the self-weight (as set by the user)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Self-weight, “HEA 200” of S355**

$$
g_{k,\text{Q1}} = \rho_a \cdot g \cdot A_{\text{Q1}} = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 53.83\,\mathrm{cm}^{2} = 0.42\,\mathrm{kN}/\mathrm{m}
$$

**Axial stiffness, “IPE 300” of S355**

$$
EA_{\text{Q2}} = E_a \cdot A_{\text{Q2}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 53.81\,\mathrm{cm}^{2} = 1130\,\mathrm{MN}
$$

**Flexural stiffness, “IPE 300” of S355**

$$
EI_{\text{Q2}} = E_a \cdot I_{y,\text{Q2}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 8356.1\,\mathrm{cm}^{4} = 17548\,\mathrm{kNm}^{2}
$$

**Self-weight, “IPE 300” of S355**

$$
g_{k,\text{Q2}} = \rho_a \cdot g \cdot A_{\text{Q2}} = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 53.81\,\mathrm{cm}^{2} = 0.42\,\mathrm{kN}/\mathrm{m}
$$

> **Assumption:** Stiffness: E\_cm of the concrete, E\_a of the structural steel or the E of a user-defined material; for a cross-section from a slab or a cross-section analysis, optionally its E\_eq at N and M, a secant stiffness (SIA 262:2025, 4.1.4.1.2). Calculated on the uncracked cross-section, as the standard generally provides for the analysis (4.1.4.1.3), but without the reinforcement and without shear deformation. Equilibrium on the undeformed system (first-order theory): this holds as long as second-order effects remain small (4.1.3.2.2). Slender structural members in compression are to be verified according to 4.3.7; an inclination according to 4.1.3.2.3, (17) can be applied as a horizontal load.

> **Assumption:** The deflection w is measured from the supports (SIA 262:2025, 4.4.3.1.1), for a cantilever over twice the length (SIA 260:2013, 1.2.2). Nodes within the span do not interrupt it. Where another member is attached to a node, the stricter reading applies: the span up to it or the one passing over it (by default, not looked up). w applies short-term, with the E entered and the uncracked cross-section, for concrete the lower bound (SIA 262:2025, 4.4.3.2.2); cracks and creep are not included.

**Bars**

| Member | Nodes | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Cross-section | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Hinge | Line support |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $4.000$ | $90.0$ | HEA 200 | $1130$ | $7754$ | – | – |
| L2 | K2 – K3 | $6.000$ | $0.0$ | IPE 300 | $1130$ | $17548$ | both | – |
| L3 | K4 – K3 | $4.000$ | $90.0$ | HEA 200 | $1130$ | $7754$ | – | – |

**Support**

| Support | Nodes | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fixed | fixed | fixed |
| A2 | K4 | fixed | fixed | fixed |

#### Combinations from the actions

The permanent loads all act with 1.35 or all with 0.8 (SIA 260:2013, table 1). One of the variable ones leads at a time, the others accompany it with ψ₀; one that relieves is left out. The leading one comes first in the name. Of snow, wind and temperature, only one load case ever acts at a time.

**Structural safety** *(SIA 260:2013, 4.4.3.4, eq. (16))*

$$
E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Serviceability, characteristic** *(SIA 260:2013, 4.4.4.4, eq. (20))*

$$
E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Serviceability, frequent** *(SIA 260:2013, 4.4.4.4, eq. (21))*

$$
E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Serviceability, quasi-permanent** *(SIA 260:2013, 4.4.4.4, eq. (22))*

$$
E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Factors per load case (SIA 260:2013, table 2)**

| Load case | Action | $\gamma$ | $\psi_0$ | $\psi_1$ | $\psi_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Self-weight | permanent | $1.35\ /\ 0.80$ | – | – | – |
| Surcharge | permanent | $1.35\ /\ 0.80$ | – | – | – |
| Imposed load | Imposed load, housing | $1.50$ | $0.70$ | $0.50$ | $0.30$ |

**Combinations: Structural safety**

| Combination | Self-weight | Surcharge | Imposed load |
| ---: | ---: | ---: | ---: |
| ULS: permanent loads only | $1.35$ | $1.35$ | – |
| ULS: Imposed load | $1.35$ | $1.35$ | $1.50$ |
| ULS favourable: permanent loads only | $0.80$ | $0.80$ | – |
| ULS favourable: Imposed load | $0.80$ | $0.80$ | $1.50$ |

**Combinations: Serviceability, characteristic**

| Combination | Self-weight | Surcharge | Imposed load |
| ---: | ---: | ---: | ---: |
| SLS characteristic: permanent loads only | $1.00$ | $1.00$ | – |
| SLS characteristic: Imposed load | $1.00$ | $1.00$ | $1.00$ |

**Combinations: Serviceability, frequent**

| Combination | Self-weight | Surcharge | Imposed load |
| ---: | ---: | ---: | ---: |
| SLS frequent: permanent loads only | $1.00$ | $1.00$ | – |
| SLS frequent: Imposed load | $1.00$ | $1.00$ | $0.50$ |

**Combinations: Serviceability, quasi-permanent**

| Combination | Self-weight | Surcharge | Imposed load |
| ---: | ---: | ---: | ---: |
| SLS quasi-permanent: permanent loads only | $1.00$ | $1.00$ | – |
| SLS quasi-permanent: Imposed load | $1.00$ | $1.00$ | $0.30$ |

**Stiffness matrix of a member, in its axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**From the axes of the system to those of the member**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Work-equivalent nodal forces of the loads on a member**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Global stiffness matrix and system of equations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

A hinge gives the end of the member its own rotation as an unknown; the node rotates independently of it.

**Stiffness matrix L1, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 282614 & 0 & 0 & -282614 & 0 & 0 \\ 0 & 1454 & 2908 & 0 & -1454 & 2908 \\ 0 & 2908 & 7754 & 0 & -2908 & 3877 \\ -282614 & 0 & 0 & 282614 & 0 & 0 \\ 0 & -1454 & -2908 & 0 & 1454 & -2908 \\ 0 & 2908 & 3877 & 0 & -2908 & 7754 \end{bmatrix}
$$

**Stiffness matrix L2, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 188342 & 0 & 0 & -188342 & 0 & 0 \\ 0 & 974.9 & 2925 & 0 & -974.9 & 2925 \\ 0 & 2925 & 11699 & 0 & -2925 & 5849 \\ -188342 & 0 & 0 & 188342 & 0 & 0 \\ 0 & -974.9 & -2925 & 0 & 974.9 & -2925 \\ 0 & 2925 & 5849 & 0 & -2925 & 11699 \end{bmatrix}
$$

**Stiffness matrix L3, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 282614 & 0 & 0 & -282614 & 0 & 0 \\ 0 & 1454 & 2908 & 0 & -1454 & 2908 \\ 0 & 2908 & 7754 & 0 & -2908 & 3877 \\ -282614 & 0 & 0 & 282614 & 0 & 0 \\ 0 & -1454 & -2908 & 0 & 1454 & -2908 \\ 0 & 2908 & 3877 & 0 & -2908 & 7754 \end{bmatrix}
$$

**Internal forces from the forces at the ends of the member**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Elastic curve and longitudinal displacement**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

8 unknowns: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. φ(L2, Start), 5. u\_x(K3), 6. u\_z(K3), 7. φ(K3), 8. φ(L2, End).

**Global stiffness matrix (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 189796 & 0 & 2908 & 0 & -188342 & 0 & 0 & 0 \\ 0 & 283589 & 0 & 2925 & 0 & -974.9 & 0 & 2925 \\ 2908 & 0 & 7754 & 0 & 0 & 0 & 0 & 0 \\ 0 & 2925 & 0 & 11699 & 0 & -2925 & 0 & 5849 \\ -188342 & 0 & 0 & 0 & 189796 & 0 & 2908 & 0 \\ 0 & -974.9 & 0 & -2925 & 0 & 283589 & 0 & -2925 \\ 0 & 0 & 0 & 0 & 2908 & 0 & 7754 & 0 \\ 0 & 2925 & 0 & 5849 & 0 & -2925 & 0 & 11699 \end{bmatrix}
$$

#### ULS envelope

The smallest and the largest value from 4 combinations, each with the one it comes from. Values from different combinations do not act at the same time.

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | from | largest | $x\ [\mathrm{m}]$ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | ULS: Imposed load | $-20.2\ \mathrm{kN}$ | $4.00$ | ULS favourable: permanent loads only |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ULS: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | ULS: permanent loads only |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ULS: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | ULS: permanent loads only |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | ULS: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | ULS: permanent loads only |
| L2 | $V$ | $-88.1\ \mathrm{kN}$ | $6.00$ | ULS: Imposed load | $88.1\ \mathrm{kN}$ | $0.00$ | ULS: Imposed load |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ULS: permanent loads only | $132.2\ \mathrm{kNm}$ | $3.00$ | ULS: Imposed load |
| L3 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | ULS: Imposed load | $-20.2\ \mathrm{kN}$ | $4.00$ | ULS favourable: permanent loads only |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | ULS: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | ULS: permanent loads only |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | ULS: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | ULS: permanent loads only |

**Support reactions, acting on the structure**

| Support | Quantity | smallest | from | largest | from |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | ULS: permanent loads only | $0.0\ \mathrm{kN}$ | ULS: permanent loads only |
| A1 (K1) | $R_z$ | $21.6\ \mathrm{kN}$ | ULS favourable: permanent loads only | $90.4\ \mathrm{kN}$ | ULS: Imposed load |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | ULS: permanent loads only | $0.0\ \mathrm{kNm}$ | ULS: permanent loads only |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | ULS: permanent loads only | $0.0\ \mathrm{kN}$ | ULS: permanent loads only |
| A2 (K4) | $R_z$ | $21.6\ \mathrm{kN}$ | ULS favourable: permanent loads only | $90.4\ \mathrm{kN}$ | ULS: Imposed load |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | ULS: permanent loads only | $0.0\ \mathrm{kNm}$ | ULS: permanent loads only |

#### SLS envelope, characteristic

The smallest and the largest value from 2 combinations, each with the one it comes from. Values from different combinations do not act at the same time.

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | from | largest | $x\ [\mathrm{m}]$ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Imposed load | $-25.3\ \mathrm{kN}$ | $4.00$ | SLS characteristic: permanent loads only |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: permanent loads only |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS characteristic: permanent loads only | $0.00\ \mathrm{mm}$ | $0.00$ | SLS characteristic: permanent loads only |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only |
| L2 | $V$ | $-61.3\ \mathrm{kN}$ | $6.00$ | SLS characteristic: Imposed load | $61.3\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Imposed load |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: permanent loads only | $91.9\ \mathrm{kNm}$ | $3.00$ | SLS characteristic: Imposed load |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS characteristic: permanent loads only | $19.64\ \mathrm{mm}$ | $3.00$ | SLS characteristic: Imposed load |
| L3 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: Imposed load | $-25.3\ \mathrm{kN}$ | $4.00$ | SLS characteristic: permanent loads only |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS characteristic: permanent loads only |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS characteristic: permanent loads only |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS characteristic: permanent loads only | $0.00\ \mathrm{mm}$ | $0.00$ | SLS characteristic: permanent loads only |

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $19.64$ | $306$ | SLS characteristic: Imposed load |

**Support reactions, acting on the structure**

| Support | Quantity | smallest | from | largest | from |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kN}$ | SLS characteristic: permanent loads only |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | SLS characteristic: permanent loads only | $63.0\ \mathrm{kN}$ | SLS characteristic: Imposed load |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kNm}$ | SLS characteristic: permanent loads only |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kN}$ | SLS characteristic: permanent loads only |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | SLS characteristic: permanent loads only | $63.0\ \mathrm{kN}$ | SLS characteristic: Imposed load |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | SLS characteristic: permanent loads only | $0.0\ \mathrm{kNm}$ | SLS characteristic: permanent loads only |

#### SLS envelope, frequent

The smallest and the largest value from 2 combinations, each with the one it comes from. Values from different combinations do not act at the same time.

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | from | largest | $x\ [\mathrm{m}]$ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: Imposed load | $-25.3\ \mathrm{kN}$ | $4.00$ | SLS frequent: permanent loads only |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS frequent: permanent loads only |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS frequent: permanent loads only | $0.00\ \mathrm{mm}$ | $0.00$ | SLS frequent: permanent loads only |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only |
| L2 | $V$ | $-43.3\ \mathrm{kN}$ | $6.00$ | SLS frequent: Imposed load | $43.3\ \mathrm{kN}$ | $0.00$ | SLS frequent: Imposed load |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS frequent: permanent loads only | $64.9\ \mathrm{kNm}$ | $3.00$ | SLS frequent: Imposed load |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS frequent: permanent loads only | $13.87\ \mathrm{mm}$ | $3.00$ | SLS frequent: Imposed load |
| L3 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: Imposed load | $-25.3\ \mathrm{kN}$ | $4.00$ | SLS frequent: permanent loads only |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS frequent: permanent loads only |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS frequent: permanent loads only |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS frequent: permanent loads only | $0.00\ \mathrm{mm}$ | $0.00$ | SLS frequent: permanent loads only |

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $13.87$ | $433$ | SLS frequent: Imposed load |

**Support reactions, acting on the structure**

| Support | Quantity | smallest | from | largest | from |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kN}$ | SLS frequent: permanent loads only |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | SLS frequent: permanent loads only | $45.0\ \mathrm{kN}$ | SLS frequent: Imposed load |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kNm}$ | SLS frequent: permanent loads only |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kN}$ | SLS frequent: permanent loads only |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | SLS frequent: permanent loads only | $45.0\ \mathrm{kN}$ | SLS frequent: Imposed load |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | SLS frequent: permanent loads only | $0.0\ \mathrm{kNm}$ | SLS frequent: permanent loads only |

#### SLS envelope, quasi-permanent

The smallest and the largest value from 2 combinations, each with the one it comes from. Values from different combinations do not act at the same time.

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | from | largest | $x\ [\mathrm{m}]$ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: Imposed load | $-25.3\ \mathrm{kN}$ | $4.00$ | SLS quasi-permanent: permanent loads only |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: permanent loads only |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS quasi-permanent: permanent loads only |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $0.00\ \mathrm{mm}$ | $0.00$ | SLS quasi-permanent: permanent loads only |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: permanent loads only |
| L2 | $V$ | $-36.1\ \mathrm{kN}$ | $6.00$ | SLS quasi-permanent: Imposed load | $36.1\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: Imposed load |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $54.1\ \mathrm{kNm}$ | $3.00$ | SLS quasi-permanent: Imposed load |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $11.56\ \mathrm{mm}$ | $3.00$ | SLS quasi-permanent: Imposed load |
| L3 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: Imposed load | $-25.3\ \mathrm{kN}$ | $4.00$ | SLS quasi-permanent: permanent loads only |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kN}$ | $0.00$ | SLS quasi-permanent: permanent loads only |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kNm}$ | $0.00$ | SLS quasi-permanent: permanent loads only |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | SLS quasi-permanent: permanent loads only | $0.00\ \mathrm{mm}$ | $0.00$ | SLS quasi-permanent: permanent loads only |

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | from |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.56$ | $519$ | SLS quasi-permanent: Imposed load |

**Support reactions, acting on the structure**

| Support | Quantity | smallest | from | largest | from |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kN}$ | SLS quasi-permanent: permanent loads only |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | SLS quasi-permanent: permanent loads only | $37.8\ \mathrm{kN}$ | SLS quasi-permanent: Imposed load |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kNm}$ | SLS quasi-permanent: permanent loads only |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kN}$ | SLS quasi-permanent: permanent loads only |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | SLS quasi-permanent: permanent loads only | $37.8\ \mathrm{kN}$ | SLS quasi-permanent: Imposed load |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | SLS quasi-permanent: permanent loads only | $0.0\ \mathrm{kNm}$ | SLS quasi-permanent: permanent loads only |

Written out are the load cases, the combinations entered by hand and those that determine something in the whole system: the smallest or largest value of an internal force or the most severe deflection. 6 further combinations appear only in the tables above.

#### Load case “Self-weight”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -2.112 \\ 0 \\ -1.267 \\ 0 \\ -2.112 \\ 0 \\ 1.267 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -7.475 \cdot 10^{-6} \\ 0 \\ -2.167 \cdot 10^{-4} \\ 0 \\ -7.475 \cdot 10^{-6} \\ 0 \\ 2.167 \cdot 10^{-4} \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.01$ | $0.000$ |
| K3 | $0.00$ | $-0.01$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-3.0$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $1.3$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ |
| L3 | $-3.0$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $3.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $3.0$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $0.41$ | $14770$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-5.915$ | $5.915$ | $0.000$ | kN |
| $\sum M_0$ | $-17.745$ | $17.745$ | $0.000$ | kNm |

#### Load case “Surcharge”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -24.00 \\ 0 \\ -24.00 \\ 0 \\ -24.00 \\ 0 \\ 24.00 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -8.492 \cdot 10^{-5} \\ 0 \\ -0.004103 \\ 0 \\ -8.492 \cdot 10^{-5} \\ 0 \\ 0.004103 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.08$ | $0.000$ |
| K3 | $0.00$ | $-0.08$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ |
| L3 | $-24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $24.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $24.0$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $7.69$ | $780$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-48.000$ | $48.000$ | $0.000$ | kN |
| $\sum M_0$ | $-144.000$ | $144.000$ | $0.000$ | kNm |

#### Load case “Imposed load”

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -36.00 \\ 0 \\ -36.00 \\ 0 \\ -36.00 \\ 0 \\ 36.00 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.274 \cdot 10^{-4} \\ 0 \\ -0.006155 \\ 0 \\ -1.274 \cdot 10^{-4} \\ 0 \\ 0.006155 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.13$ | $0.000$ |
| K3 | $0.00$ | $-0.13$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ |
| L3 | $-36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $36.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $36.0$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.54$ | $520$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-72.000$ | $72.000$ | $0.000$ | kN |
| $\sum M_0$ | $-216.000$ | $216.000$ | $0.000$ | kNm |

#### Combination “ULS: Imposed load”

1\.35 · Eigengewicht + 1.35 · Auflast + 1.5 · Nutzlast

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -89.25 \\ 0 \\ -88.11 \\ 0 \\ -89.25 \\ 0 \\ 88.11 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -3.158 \cdot 10^{-4} \\ 0 \\ -0.01506 \\ 0 \\ -3.158 \cdot 10^{-4} \\ 0 \\ 0.01506 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.32$ | $0.000$ |
| K3 | $0.00$ | $-0.32$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-90.4$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $88.1$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ |
| L3 | $-90.4$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $90.4$ | $0.0$ |
| A2 (K4) | $0.0$ | $90.4$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $28.24$ | $212$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-180.785$ | $180.785$ | $0.000$ | kN |
| $\sum M_0$ | $-542.356$ | $542.356$ | $0.000$ | kNm |

#### Combination “SLS characteristic: Imposed load”

1 · Eigengewicht + 1 · Auflast + 1 · Nutzlast

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -62.11 \\ 0 \\ -61.27 \\ 0 \\ -62.11 \\ 0 \\ 61.27 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -2.198 \cdot 10^{-4} \\ 0 \\ -0.01047 \\ 0 \\ -2.198 \cdot 10^{-4} \\ 0 \\ 0.01047 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.22$ | $0.000$ |
| K3 | $0.00$ | $-0.22$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-63.0$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $61.3$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ |
| L3 | $-63.0$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $63.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $63.0$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $19.64$ | $306$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-125.915$ | $125.915$ | $0.000$ | kN |
| $\sum M_0$ | $-377.745$ | $377.745$ | $0.000$ | kNm |

#### Combination “SLS frequent: Imposed load”

1 · Eigengewicht + 1 · Auflast + 0.5 · Nutzlast

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -44.11 \\ 0 \\ -43.27 \\ 0 \\ -44.11 \\ 0 \\ 43.27 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.561 \cdot 10^{-4} \\ 0 \\ -0.007397 \\ 0 \\ -1.561 \cdot 10^{-4} \\ 0 \\ 0.007397 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.16$ | $0.000$ |
| K3 | $0.00$ | $-0.16$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-45.0$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $43.3$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ |
| L3 | $-45.0$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $45.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $45.0$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $13.87$ | $433$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-89.915$ | $89.915$ | $0.000$ | kN |
| $\sum M_0$ | $-269.745$ | $269.745$ | $0.000$ | kNm |

#### Combination “SLS quasi-permanent: Imposed load”

1 · Eigengewicht + 1 · Auflast + 0.3 · Nutzlast

**Load vector (kN, kNm) and solution (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -36.91 \\ 0 \\ -36.07 \\ 0 \\ -36.91 \\ 0 \\ 36.07 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.306 \cdot 10^{-4} \\ 0 \\ -0.006166 \\ 0 \\ -1.306 \cdot 10^{-4} \\ 0 \\ 0.006166 \end{bmatrix}
$$

**Displacements of the nodes**

| Nodes | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.13$ | $0.000$ |
| K3 | $0.00$ | $-0.13$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Internal forces at the ends of the members**

| Member | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-37.8$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $36.1$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ |
| L3 | $-37.8$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ | $0.0$ |

**Support reactions, acting on the structure**

| Support | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $37.8$ | $0.0$ |
| A2 (K4) | $0.0$ | $37.8$ | $0.0$ |

**Extreme values**

| Member | Quantity | smallest | $x\ [\mathrm{m}]$ | largest | $x\ [\mathrm{m}]$ |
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

**Deflection from the supports**

| Span | $L\ [\mathrm{m}]$ | Member | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.56$ | $519$ |

**Equilibrium check (moment about the origin)**

|  | Loads | Support | Sum |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-75.515$ | $75.515$ | $0.000$ | kN |
| $\sum M_0$ | $-226.545$ | $226.545$ | $0.000$ | kNm |

### Fin plate: Girder on column

**Bolts one above the other**

$$
n_1 = 3
$$

**Spacing of the bolts one above the other** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Edge distance in the plate at top and bottom** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Edge distance in the plate to its end** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Edge distance in the web to the end of the girder** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_T = 40\,\mathrm{mm}
$$

**Thickness of the fin plate**

$$
t = 10\,\mathrm{mm}
$$

**Gap between the girder and the supporting structural member**

$$
g = 10\,\mathrm{mm}
$$

**Throat thickness of the fillet weld, on each side of the plate**

$$
a = 7\,\mathrm{mm}
$$

**Tensile strength of the weld metal** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

IPE 300 to HEA 200, flange of the column: a fin plate with 3 bolts M20 8.8, in single shear.

**Height of the plate**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Lever arm from the weld to the bolts** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T = 10\,\mathrm{mm} + 40\,\mathrm{mm} = 50\,\mathrm{mm}
$$

> **Assumption:** The hinge can lie at the weld or in the bolts: both carry V · z, each on its own.

#### Not verified

The column itself, including its moment from the connection beside its axis.

The offset between the centre of the web and the centre of the plate.

Flexural buckling of the plate in compression.

Lateral-torsional buckling of the girder: the plate holds it only where it sits.

Fatigue, earthquake and fire.

### Shearing of the bolts

#### Shearing of the bolts – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 41.7\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{100\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 33.3\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(41.7\,\mathrm{kN}\right)^{2} + \left(33.3\,\mathrm{kN}\right)^{2}} = 53.4\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 53.4\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{53.4\,\mathrm{kN}} = 1.76 \quad \Rightarrow \quad \text{satisfied}
$$

### Bearing at the holes

#### Bearing at the holes – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 41.7\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{100\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 33.3\,\mathrm{kN}
$$

**Web of the girder: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: both directions together**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{41.7\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{33.3\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.556
$$

**Fin plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: both directions together**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{41.7\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{33.3\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.423
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.556} = 1.80 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

#### Tearing through the holes – GZT

**Web of the girder: Shear through the line of holes**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Web of the girder: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Web of the girder: a block tears out, under V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 206\,\mathrm{mm}^{2}
$$

**Web of the girder: shear area, without deducting the holes**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Web of the girder: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 206\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 307.6\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: Shear through the line of holes**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Fin plate: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Fin plate: a block tears out, under V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 290\,\mathrm{mm}^{2}
$$

**Fin plate: shear area, without deducting the holes**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Fin plate: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 290\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 368.8\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: section modulus without the holes**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Fin plate: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{284.1\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.84 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

#### Stress in the plate – GZT

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 75\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{100\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(75\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(50\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 114.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 114.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{114.6\,\mathrm{N}/\mathrm{mm}^{2}} = 2.95 \quad \Rightarrow \quad \text{satisfied}
$$

### Fillet weld

#### Fillet weld – GZT

**Per weld at the outermost point, from N and M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Per weld from V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{100\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 250\,\mathrm{N}/\mathrm{mm}
$$

**Resultant per length** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(375\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(250\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 451\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1714\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 2249\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{Ed} = 451\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1714\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1714\,\mathrm{N}/\mathrm{mm}}{451\,\mathrm{N}/\mathrm{mm}} = 3.80 \quad \Rightarrow \quad \text{satisfied}
$$

### Slotted-in plate: Tension member on a slotted-in plate

**Rows one above the other**

$$
n_1 = 3
$$

**One behind the other, parallel to the grain**

$$
n_2 = 4
$$

**Tensile strength of the dowel** *(SIA 265:2012, 6.1.4.4, (87))*

$$
f_{u,k} = 360\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spacing between them, parallel to the grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_1 = 85\,\mathrm{mm}
$$

**Spacing of the rows perpendicular to the grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_2 = 50\,\mathrm{mm}
$$

**From the foremost dowels to the end grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_3 = 85\,\mathrm{mm}
$$

**Width of the timber**

$$
b = 160\,\mathrm{mm}
$$

**Depth of the timber**

$$
h = 240\,\mathrm{mm}
$$

**From the hinge to the end grain**

$$
u = 20\,\mathrm{mm}
$$

**Thickness of a slotted-in plate**

$$
t = 8\,\mathrm{mm}
$$

**Width of a slot**

$$
s = 10\,\mathrm{mm}
$$

**Edge distance in the plate to its end**

$$
e_x = 40\,\mathrm{mm}
$$

**Edge distance in the plate at top and bottom**

$$
e_z = 40\,\mathrm{mm}
$$

**Diameter of the fasteners**

$$
d = 12\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

#### Shape

GL24h, 160 × 240 mm: 1 slotted-in plate with 12 dowels ⌀12.

**Thickness of the side timber**

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m} = \frac{160\,\mathrm{mm} - 1 \cdot 10\,\mathrm{mm}}{2 \cdot 1} = 75\,\mathrm{mm}
$$

**Lever arm from the hinge to the fasteners** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 20\,\mathrm{mm} + 85\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 85\,\mathrm{mm}}{2} = 232.5\,\mathrm{mm}
$$

> **Assumption:** The dowels are as long as the timber is wide, the timber is predrilled, and the hole in the plate is 1 mm larger than the dowel (SIA 265:2012, 8.5.4).

**Slip modulus per fastener and joint, parallel to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
\begin{aligned}
  K_{ser,1} &= 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 6 \cdot \sqrt{380} \cdot \left(12\right)^{1.7} \\
  &= 7992\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Of the whole connection, with the moisture of the timber – for a spring in the beam system** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 12 \cdot 2 \cdot 7992\,\mathrm{N}/\mathrm{mm} = 191.8\,\mathrm{MN}/\mathrm{m}
$$

#### Not verified

How the plates are fixed on the other side.

Flexural buckling of the plates in compression.

The timber beside the connection, including its flexural buckling and lateral-torsional buckling.

In a truss calculated with hinges, the reduction for the bending of the members (SIA 265:2012, 5.3.6.2.2).

Fatigue, earthquake and fire.

### Dowels in the timber

#### Dowels in the timber – GZT

**Component along the member, from N and M** *(by default)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{110\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 9.2\,\mathrm{kN}
$$

**Component across the member, from V and M** *(by default)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 127.5\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force of the most highly utilised fastener**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(9.2\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 9.17\,\mathrm{kN}
$$

**Embedment strength parallel to the grain, predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 360 \cdot \left(12\right)^{2.6} \\
  &= 69071\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**From this thickness on the side timber carries fully** *(SIA 265:2012, table 42, (129))*

$$
\begin{aligned}
  t_{1,2} &= 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 2.52 \cdot \sqrt{\frac{360}{27.42}} \cdot \left(12\right)^{0.8} \\
  &= 66.7\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**The side timber is thick enough** *(SIA 265:2012, table 42, (129))*

$$
k_{\beta,1} = 2
$$

**Two shear planes** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1} = 2 \cdot 2 = 4
$$

**Several one behind the other each carry less** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{85\,\mathrm{mm}}{10 \cdot 12\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.799
\end{aligned}
$$

**Resistance of a fastener, all joints together** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.799 \cdot 4 \cdot \sqrt{69071\,\mathrm{Nmm} \cdot 27.42\,\mathrm{N}/\mathrm{mm}^{2} \cdot 12\,\mathrm{mm}} \\
  &= 11.12\,\mathrm{kN}
\end{aligned}
$$

**Force against resistance of a fastener**

$$
F_{Ed} = 9.17\,\mathrm{kN} \quad \le \quad R_d = 11.12\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{11.12\,\mathrm{kN}}{9.17\,\mathrm{kN}} = 1.21 \quad \Rightarrow \quad \text{satisfied}
$$

### Timber in the connection

#### Timber in the connection – GZT

**Net cross-section, without slots and holes** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right) = 150\,\mathrm{mm} \cdot \left(240\,\mathrm{mm} - 3 \cdot 12\,\mathrm{mm}\right) = 30600\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 30600\,\mathrm{mm}^{2} = 367.2\,\mathrm{kN}
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot \left(3 - 1\right) \cdot \left(50\,\mathrm{mm} - 12\,\mathrm{mm}\right) \\
  &= 136.8\,\mathrm{kN}
\end{aligned}
$$

**Or on its two sides in shear, up to the end grain** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot 340\,\mathrm{mm} \\
  &= 146.9\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{146.9\,\mathrm{kN}}{110\,\mathrm{kN}} = 1.34 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

No action → no verification.

### Bearing at the holes

#### Bearing at the holes – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{110\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 9.2\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 127.5\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Slotted-in plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 12\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 94\,\mathrm{kN}
$$

**Slotted-in plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,p,z} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 12\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 94\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{94\,\mathrm{kN}}{9.2\,\mathrm{kN}} = 10.25 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

#### Tearing through the holes – GZT

**Slotted-in plate: a block tears out, under tension**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(100\,\mathrm{mm} - 2 \cdot 13\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 592\,\mathrm{mm}^{2}
$$

**Slotted-in plate: shear area, without deducting the holes**

$$
A_{v,p,N} = l_{v,p,N} \cdot t_p = 590\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 4720\,\mathrm{mm}^{2}
$$

**Slotted-in plate: a block tears out, under tension** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 592\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4720\,\mathrm{mm}^{2}}{1.25} \\
  &= 991.3\,\mathrm{kN}
\end{aligned}
$$

**Slotted-in plate: area without the holes**

$$
A_{net} = 1128\,\mathrm{mm}^{2}
$$

**Slotted-in plate: tension in the line of holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1128\,\mathrm{mm}^{2}}{1.25} = 414.2\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{414.2\,\mathrm{kN}}{110\,\mathrm{kN}} = 3.77 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

#### Stress in the plate – GZT

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{110\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 180\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{8\,\mathrm{mm} \cdot \left(180\,\mathrm{mm}\right)^{2}} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{0\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 180\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(76.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 76.4\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{76.4\,\mathrm{N}/\mathrm{mm}^{2}} = 4.43 \quad \Rightarrow \quad \text{satisfied}
$$

### Column base: Column base

**Length of the base plate, in the direction of the web**

$$
h_p = 300\,\mathrm{mm}
$$

**Width of the base plate, in the direction of the flanges**

$$
b_p = 300\,\mathrm{mm}
$$

**Thickness of the base plate**

$$
t = 25\,\mathrm{mm}
$$

**Throat thickness of the fillet weld all around the column**

$$
a = 6\,\mathrm{mm}
$$

**Tensile strength of the weld metal** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Thickness of the mortar joint** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 30\,\mathrm{mm}
$$

**Compressive strength of the mortar, characteristic** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Length of the concrete under the column, in the direction of the web**

$$
L = 1200\,\mathrm{mm}
$$

**Width of the concrete under the column, in the direction of the flanges**

$$
B = 1200\,\mathrm{mm}
$$

**Depth of the concrete under the column**

$$
H = 500\,\mathrm{mm}
$$

**Friction coefficient between base plate and mortar** *(by default)*

$$
\mu = 0.2
$$

#### Shape

HEB 200 on a base plate 300 × 300 × 25 mm, on 30 mm of mortar. N and V apply at the underside of the base plate.

**Side of the distribution area** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[1200\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 0.5\,\mathrm{m}
$$

**Area of the base plate**

$$
A_{c0} = 0.09\,\mathrm{m}^{2}
$$

**Distribution area, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.25\,\mathrm{m}^{2}
$$

**Local pressure coefficient** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.25\,\mathrm{m}^{2}}{0.09\,\mathrm{m}^{2}}}\right]\right] = 1.667
$$

> **Assumption:** Transverse compression or reinforcement takes up the transverse tension below the column, as 4.2.1.11 requires.

**Compressive strength of the mortar, calculated like concrete** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Permitted pressure under the base plate: concrete or mortar** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[1.667 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**How far beside flange and web the base plate presses, elastically** *(by default)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 25\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 61.6\,\mathrm{mm}
$$

**Strip under one flange, length** *(by default)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

**Strip under one flange, depth** *(by default)*

$$
\begin{aligned}
  d_f &= t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 15\,\mathrm{mm} + \min\left[61.6\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] + \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 126.6\,\mathrm{mm}
\end{aligned}
$$

**Strip under the web, width** *(by default)*

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 9\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 132.2\,\mathrm{mm}
$$

**Strip under the web, length between the strips of the flanges** *(by default)*

$$
\begin{aligned}
  l_s &= h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 46.8\,\mathrm{mm}
\end{aligned}
$$

**Effective area** *(by default)*

$$
\begin{aligned}
  A_{eff} &= 2 \cdot b_f \cdot d_f + b_s \cdot l_s \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 126.6\,\mathrm{mm} + 132.2\,\mathrm{mm} \cdot 46.8\,\mathrm{mm} \\
  &= 82144\,\mathrm{mm}^{2}
\end{aligned}
$$

**Weld all around the column**

$$
\begin{aligned}
  U_w &= 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r \\
  &= 4 \cdot 200\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} - 2 \cdot 9\,\mathrm{mm} - \left(8 - 2 \cdot \pi\right) \cdot 18\,\mathrm{mm} \\
  &= 1151\,\mathrm{mm}
\end{aligned}
$$

**Weld in the direction of V: on both sides of the web**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right) = 2 \cdot \left(200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot 18\,\mathrm{mm}\right) = 268\,\mathrm{mm}
$$

#### Not verified

The anchor bolts: they hold the base during erection and do not count here.

The column itself, including its flexural buckling.

The foundation itself: bending, punching shear and the reinforcement against the transverse tension under the base plate.

Fatigue, earthquake and fire.

### Compression under the base plate

#### Compression under the base plate – GZT

**What the effective area carries** *(by default)*

$$
N_{Rd} = A_{eff} \cdot f_{Rd} = 82144\,\mathrm{mm}^{2} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 1525.1\,\mathrm{kN}
$$

**Compression against resistance**

$$
N_{Ed} = 1100\,\mathrm{kN} \quad \le \quad N_{Rd} = 1525.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{N,\text{GZT}} = \frac{N_{Rd}}{N_{Ed}} = \frac{1525.1\,\mathrm{kN}}{1100\,\mathrm{kN}} = 1.39 \quad \Rightarrow \quad \text{satisfied}
$$

### Shear force at the base

#### Shear force at the base – GZT

**Friction under the base plate, with the compression of this combination** *(by default)*

$$
V_{Rd} = \mu \cdot N_{Ed} = 0.2 \cdot 1100\,\mathrm{kN} = 220\,\mathrm{kN}
$$

**Shear force against friction**

$$
V_{Ed} = 40\,\mathrm{kN} \quad \le \quad V_{Rd} = 220\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{220\,\mathrm{kN}}{40\,\mathrm{kN}} = 5.50 \quad \Rightarrow \quad \text{satisfied}
$$

### Fillet welds at the base

#### Fillet welds at the base – GZT

**Axial force per length, on the weld all around** *(by default)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w} = \frac{1100\,\mathrm{kN}}{1151\,\mathrm{mm}} = 956\,\mathrm{N}/\mathrm{mm}
$$

**Shear force per length, on the welds in its direction** *(by default)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V} = \frac{40\,\mathrm{kN}}{268\,\mathrm{mm}} = 149\,\mathrm{N}/\mathrm{mm}
$$

**Resultant per length** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{N,Ed}\right)^{2} + \left(q_{V,Ed}\right)^{2}} = \sqrt{\left(956\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(149\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 967\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{Ed} = 967\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{967\,\mathrm{N}/\mathrm{mm}} = 1.52 \quad \Rightarrow \quad \text{satisfied}
$$

### Fin plate: Girder in the steel frame

### Forces from the member end

From the beam system “Steel frame”: L2 at the start and L2 at the end. For each combination of structural safety, the internal forces right next to the node; each is a combination of this connection.

> **Assumption:** The hinge of the connection lies at the node of the system. Only the forces of this member count: whatever else pulls or pushes at the node, a load, a support or another member, does not pass through this connection.

> **Assumption:** V and M are seen from the node into the member, with the side of the dashed fibre at the bottom: at the end of the member, V changes sign.

**The extreme forces**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| ULS: Imposed load, L2 at the start | $88.11$ | $0.00$ |

These are the extreme values. All 8 are computed.

**Bolts one above the other**

$$
n_1 = 3
$$

**Spacing of the bolts one above the other** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Edge distance in the plate at top and bottom** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Edge distance in the plate to its end** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Edge distance in the web to the end of the girder** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_T = 40\,\mathrm{mm}
$$

**Thickness of the fin plate**

$$
t = 10\,\mathrm{mm}
$$

**Gap between the girder and the supporting structural member**

$$
g = 10\,\mathrm{mm}
$$

**Throat thickness of the fillet weld, on each side of the plate**

$$
a = 6\,\mathrm{mm}
$$

**Tensile strength of the weld metal** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

IPE 300 to HEA 200, flange of the column: a fin plate with 3 bolts M20 8.8, in single shear.

**Height of the plate**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Lever arm from the weld to the bolts** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T = 10\,\mathrm{mm} + 40\,\mathrm{mm} = 50\,\mathrm{mm}
$$

> **Assumption:** The hinge can lie at the weld or in the bolts: both carry V · z, each on its own.

#### Not verified

The column itself, including its moment from the connection beside its axis.

The offset between the centre of the web and the centre of the plate.

Flexural buckling of the plate in compression.

Lateral-torsional buckling of the girder: the plate holds it only where it sits.

Fatigue, earthquake and fire.

> **Note:** The weld is weaker than the plate: only from a = 6.9 mm does the plate yield before it. If the girder rotates strongly, the weld tears first.

### Shearing of the bolts

#### Shearing of the bolts – ULS: Imposed load, L2 at the start

Governing of 8 combinations from the beam system: all are computed, only this one is derived.

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 36.7\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{88.1\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 29.4\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(36.7\,\mathrm{kN}\right)^{2} + \left(29.4\,\mathrm{kN}\right)^{2}} = 47\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 47\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{47\,\mathrm{kN}} = 2.00 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: ULS: Imposed load, L2 at the start (smallest degree of compliance).

### Bearing at the holes

#### Bearing at the holes – ULS: Imposed load, L2 at the start

Governing of 8 combinations from the beam system: all are computed, only this one is derived.

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 36.7\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{88.1\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 29.4\,\mathrm{kN}
$$

**Web of the girder: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: both directions together**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{36.7\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{29.4\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.49
$$

**Fin plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: both directions together**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{36.7\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{29.4\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.373
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{1}{\eta_w} = \frac{1}{0.49} = 2.04 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: ULS: Imposed load, L2 at the start (smallest degree of compliance).

### Tearing through the holes

#### Tearing through the holes – ULS: Imposed load, L2 at the start

Governing of 8 combinations from the beam system: all are computed, only this one is derived.

**Web of the girder: Shear through the line of holes**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Web of the girder: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Web of the girder: a block tears out, under V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 206\,\mathrm{mm}^{2}
$$

**Web of the girder: shear area, without deducting the holes**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Web of the girder: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 206\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 307.6\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: Shear through the line of holes**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Fin plate: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Fin plate: a block tears out, under V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 290\,\mathrm{mm}^{2}
$$

**Fin plate: shear area, without deducting the holes**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Fin plate: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 290\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 368.8\,\mathrm{kN}
\end{aligned}
$$

**Fin plate: section modulus without the holes**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Fin plate: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{284.1\,\mathrm{kN}}{88.1\,\mathrm{kN}} = 3.22 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: ULS: Imposed load, L2 at the start (smallest degree of compliance).

### Stress in the plate

#### Stress in the plate – ULS: Imposed load, L2 at the start

Governing of 8 combinations from the beam system: all are computed, only this one is derived.

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.41\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 66.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{88.1\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 44.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(66.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(44.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 100.9\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 100.9\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{100.9\,\mathrm{N}/\mathrm{mm}^{2}} = 3.35 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: ULS: Imposed load, L2 at the start (smallest degree of compliance).

### Fillet weld

#### Fillet weld – ULS: Imposed load, L2 at the start

Governing of 8 combinations from the beam system: all are computed, only this one is derived.

**Per weld at the outermost point, from N and M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.41\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 330\,\mathrm{N}/\mathrm{mm}
$$

**Per weld from V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{88.1\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 220\,\mathrm{N}/\mathrm{mm}
$$

**Resultant per length** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(330\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(220\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 397\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{Ed} = 397\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Fw,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{397\,\mathrm{N}/\mathrm{mm}} = 3.70 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: ULS: Imposed load, L2 at the start (smallest degree of compliance).

### Member on a gusset plate: Bracing on a gusset plate

**Bolts in a row**

$$
n = 3
$$

**Spacing of the bolts along the member** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Edge distance to the end of the member** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Edge distance in the plate to its end** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_K = 40\,\mathrm{mm}
$$

**From the heel of the angle section to the bolts**

$$
w = 45\,\mathrm{mm}
$$

**Thickness of the gusset plate**

$$
t = 10\,\mathrm{mm}
$$

**Width of the plate at its end, across the member**

$$
b_K = 120\,\mathrm{mm}
$$

**Angle between member and weld**

$$
\alpha = 45{}^{\circ}
$$

**From the weld to the end of the member, on the system line**

$$
g = 60\,\mathrm{mm}
$$

**Length of the weld**

$$
l_K = 260\,\mathrm{mm}
$$

**From the system line to the middle of the weld, along the weld**

$$
e_N = 0\,\mathrm{mm}
$$

**Throat thickness of the fillet weld, on each side of the plate**

$$
a = 4\,\mathrm{mm}
$$

**Tensile strength of the weld metal** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

L 80 x 80 x 8 on a gusset plate of 10 mm, with 3 bolts M20 8.8 in a row, in single shear.

**From the heel of the angle section to its centroidal axis**

$$
e_s = 22.6\,\mathrm{mm}
$$

**Distance of the bolts from the centroidal axis**

$$
e_r = \left|w - e_s\right| = \left|45\,\mathrm{mm} - 22.6\,\mathrm{mm}\right| = 22.4\,\mathrm{mm}
$$

**Width that carries in the gusset plate at the rearmost bolt** *(by default)*

$$
\begin{aligned}
  b_{eff} &= 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right) \\
  &= 2 \cdot \min\left(\left(3 - 1\right) \cdot 60\,\mathrm{mm} \cdot \tan 30^{\circ};\ 69\,\mathrm{mm}\right) \\
  &= 138\,\mathrm{mm}
\end{aligned}
$$

> **Assumption:** The force of the member lies on its centroidal axis. The bolts sit beside it and also carry the moment N · e\_r.

> **Assumption:** In the gusset plate, the force spreads at 30° from the foremost bolt, at most to the nearer edge; c is the distance to it.

> **Assumption:** At the weld, N splits according to the angle α: N · sin α across it, N · cos α along it. If its centre lies beside the system line, the moment N · sin α · e\_N is added.

#### Not verified

The chord or the column at the weld.

The flexural buckling of the member.

Flexural buckling of the plate in compression.

Whether there is room for the spanner beside the root radius of the angle section.

Fatigue, earthquake and fire.

### Shearing of the bolts

#### Shearing of the bolts – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{130\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 43.3\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 24.3\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(43.3\,\mathrm{kN}\right)^{2} + \left(24.3\,\mathrm{kN}\right)^{2}} = 49.7\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 49.7\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{49.7\,\mathrm{kN}} = 1.89 \quad \Rightarrow \quad \text{satisfied}
$$

### Bearing at the holes

#### Bearing at the holes – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{130\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 43.3\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 24.3\,\mathrm{kN}
$$

**Angle section: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,x} &= 0.85 \cdot \frac{e_{1,s,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Angle section: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{e_{1,s,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{35\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 88.3\,\mathrm{kN}
\end{aligned}
$$

**Angle section: both directions together**

$$
\eta_s = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,s,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,s,z}}\right)^{2}} = \sqrt{\left(\frac{43.3\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{24.3\,\mathrm{kN}}{88.3\,\mathrm{kN}}\right)^{2}} = 0.51
$$

**Gusset plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Gusset plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,p,z} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Gusset plate: both directions together**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{43.3\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{24.3\,\mathrm{kN}}{195.8\,\mathrm{kN}}\right)^{2}} = 0.365
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_s} = \frac{1}{0.51} = 1.96 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

#### Tearing through the holes – GZT

**Angle section: the full cross-section yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}} = \frac{1227\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 414.8\,\mathrm{kN}
$$

**Angle section: Tear through the foremost bolt**

$$
\begin{aligned}
  A_{t,s,net} &= \left(l_{t,s,net} - n_{t,s,net} \cdot d_0\right) \cdot t_s \\
  &= \left(153.3\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} \\
  &= 1051\,\mathrm{mm}^{2}
\end{aligned}
$$

**Angle section: Tear through the foremost bolt** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,s,net} = \frac{0.9 \cdot f_u \cdot A_{t,s,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1051\,\mathrm{mm}^{2}}{1.25} = 385.8\,\mathrm{kN}
$$

**Angle section: a block tears out of the leg**

$$
A_{t,s,b} = \left(l_{t,s,b} - n_{t,s,b} \cdot d_0\right) \cdot t_s = \left(35\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 192\,\mathrm{mm}^{2}
$$

**Angle section: shear area, without deducting the holes**

$$
A_{v,s,b} = l_{v,s,b} \cdot t_s = 160\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1280\,\mathrm{mm}^{2}
$$

**Angle section: a block tears out of the leg** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,s,b} &= \frac{0.9 \cdot f_u \cdot A_{t,s,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,s,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 192\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1280\,\mathrm{mm}^{2}}{1.25} \\
  &= 280.4\,\mathrm{kN}
\end{aligned}
$$

**Gusset plate: Tear through the rearmost bolt**

$$
\begin{aligned}
  A_{t,p,net} &= \left(l_{t,p,net} - n_{t,p,net} \cdot d_0\right) \cdot t_p \\
  &= \left(138\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} \\
  &= 1160\,\mathrm{mm}^{2}
\end{aligned}
$$

**Gusset plate: Tear through the rearmost bolt** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,p,net} = \frac{0.9 \cdot f_u \cdot A_{t,p,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1160\,\mathrm{mm}^{2}}{1.25} = 426.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{R_{Rd,s,b}}{N_{Ed}} = \frac{280.4\,\mathrm{kN}}{130\,\mathrm{kN}} = 2.16 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

#### Stress in the plate – GZT

##### In the strip behind the bolts

**Largest normal stress in the plate**

$$
\begin{aligned}
  \sigma_{Ed} &= \frac{N_{Ed}}{t \cdot b_{eff}} + \frac{6 \cdot M_{Ed}}{t \cdot \left(b_{eff}\right)^{2}} \\
  &= \frac{130\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 138\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(138\,\mathrm{mm}\right)^{2}} \\
  &= 94.2\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot b_{eff}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 138\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(94.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 94.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 94.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### At the weld

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot l_K} + \frac{6 \cdot M_{Ed}}{t \cdot \left(l_K\right)^{2}} = \frac{91.9\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 260\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(260\,\mathrm{mm}\right)^{2}} = 35.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot l_K} = \frac{91.9\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 260\,\mathrm{mm}} = 35.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(35.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(35.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 70.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 70.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{94.2\,\mathrm{N}/\mathrm{mm}^{2}} = 3.59 \quad \Rightarrow \quad \text{satisfied}
$$

### Fillet weld

#### Fillet weld – GZT

**Per weld at the outermost point, from N and M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{91.9\,\mathrm{kN}}{2 \cdot 260\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{2 \cdot \left(260\,\mathrm{mm}\right)^{2}} = 177\,\mathrm{N}/\mathrm{mm}
$$

**Per weld from V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{91.9\,\mathrm{kN}}{2 \cdot 260\,\mathrm{mm}} = 177\,\mathrm{N}/\mathrm{mm}
$$

**Resultant per length** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(177\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(177\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 250\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{Ed} = 250\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{250\,\mathrm{N}/\mathrm{mm}} = 3.92 \quad \Rightarrow \quad \text{satisfied}
$$

### Short end plate: Girder with end plate

**Bolts one above the other, per side of the web**

$$
n_1 = 3
$$

**Spacing of the two vertical lines of bolts, across the web**

$$
w = 110\,\mathrm{mm}
$$

**Spacing of the bolts one above the other** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Edge distance in the end plate at the top and bottom** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Edge distance in the end plate to the side** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Thickness of the end plate**

$$
t = 10\,\mathrm{mm}
$$

**Throat thickness of the fillet weld, on each side of the web**

$$
a = 4\,\mathrm{mm}
$$

**Tensile strength of the weld metal** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

IPE 300 to HEA 200, flange of the column: a short end plate with 2 × 3 bolts M20 8.8, in single shear.

**Height of the end plate**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Width of the base plate**

$$
b_p = w + 2 \cdot e_2 = 110\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 190\,\mathrm{mm}
$$

**From the web to the bolts on one side**

$$
b_a = \frac{w - t_w}{2} = \frac{110\,\mathrm{mm} - 7.1\,\mathrm{mm}}{2} = 51.5\,\mathrm{mm}
$$

> **Assumption:** The end plate is welded only to the web and bends when the girder rotates: the hinge lies at it. V is distributed evenly over all bolts.

> **Assumption:** Each half of the end plate carries V/2 from the web to its bolts, with the moment V/2 · b\_a in its plane.

#### Not verified

The column itself, including its moment from the connection beside its axis.

Lateral-torsional buckling of the girder: the end plate holds it only where it sits.

Fatigue, earthquake and fire.

> **Note:** The weld is weaker than the web: only from a = 4.9 mm does the web yield before it. If the girder rotates strongly, the weld tears first.

### Shearing of the bolts

#### Shearing of the bolts – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{kN}\right)^{2} + \left(25\,\mathrm{kN}\right)^{2}} = 25\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 25\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{25\,\mathrm{kN}} = 3.76 \quad \Rightarrow \quad \text{satisfied}
$$

### Bearing at the holes

#### Bearing at the holes – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**End plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**End plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Flange of the column: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,s,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Flange of the column: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{p_{1,s,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 154.5\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,z}}{F_{z,Ed}} = \frac{126.1\,\mathrm{kN}}{25\,\mathrm{kN}} = 5.04 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

#### Tearing through the holes – GZT

**End plate: Shear through both lines of holes**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(400\,\mathrm{mm} - 6 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 2680\,\mathrm{mm}^{2}
$$

**End plate: Shear through both lines of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2680\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 568.2\,\mathrm{kN}
$$

**End plate: a block tears out on both sides, under V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(80\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 580\,\mathrm{mm}^{2}
$$

**End plate: shear area, without deducting the holes**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 320\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 3200\,\mathrm{mm}^{2}
$$

**End plate: a block tears out on both sides, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 580\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3200\,\mathrm{mm}^{2}}{1.25} \\
  &= 737.7\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{568.2\,\mathrm{kN}}{150\,\mathrm{kN}} = 3.79 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

#### Stress in the plate – GZT

##### In the end plate beside the web

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 3.86\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 57.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(57.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 87\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 87\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In the web of the girder beside the weld

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{7.1\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{7.1\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{150\,\mathrm{kN}}{7.1\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 105.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(105.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 183\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 183\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{183\,\mathrm{N}/\mathrm{mm}^{2}} = 1.85 \quad \Rightarrow \quad \text{satisfied}
$$

### Fillet weld

#### Fillet weld – GZT

**Per weld at the outermost point, from N and M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 0\,\mathrm{N}/\mathrm{mm}
$$

**Per weld from V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{150\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Resultant per length** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(375\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{Ed} = 375\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{375\,\mathrm{N}/\mathrm{mm}} = 2.61 \quad \Rightarrow \quad \text{satisfied}
$$

### Connection with angle sections: Girder on two angle sections

**Bolts one above the other, in each leg**

$$
n_1 = 3
$$

**Spacing of the bolts one above the other** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Edge distance in the angle section at the top and bottom** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**From the heel of the angle section to the bolts in the web of the girder**

$$
w_1 = 55\,\mathrm{mm}
$$

**From the heel of the angle section to the bolts at the supporting structural member**

$$
w_2 = 55\,\mathrm{mm}
$$

**Gap between the girder and the supporting structural member**

$$
g = 10\,\mathrm{mm}
$$

#### Shape

IPE 300 to HEA 200, flange of the column: two angle sections L 100 x 100 x 10, 3 bolts M20 8.8 per leg, in double shear at the web of the girder.

**Length of the angle sections**

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Edge distance in the web of the girder, up to its end**

$$
e_T = w_1 - g = 55\,\mathrm{mm} - 10\,\mathrm{mm} = 45\,\mathrm{mm}
$$

**Edge distance in the leg at the web of the girder**

$$
e_S = b_1 - w_1 = 100\,\mathrm{mm} - 55\,\mathrm{mm} = 45\,\mathrm{mm}
$$

**Edge distance in the leg at the supporting structural member**

$$
e_A = b_2 - w_2 = 100\,\mathrm{mm} - 55\,\mathrm{mm} = 45\,\mathrm{mm}
$$

> **Assumption:** The legs at the supporting structural member bend when the girder rotates: the hinge lies at them. The bolts at the web of the girder additionally carry the moment V · w\_1.

> **Assumption:** Each angle section carries V/2. Its bolts at the supporting structural member additionally get the moment V/2 · w\_2 in the plane of the leg and carry it alone.

#### Not verified

The column itself, including its moment from the connection beside its axis.

Whether the bolts of the two legs and the spanner clear each other.

Flexural buckling of the legs under compression.

Lateral-torsional buckling of the girder: the angle sections only hold it where they sit.

Fatigue, earthquake and fire.

### Shearing of the bolts

#### Shearing of the bolts – GZT

##### In the bolts at the web of the girder

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 68.8\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 50\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(68.8\,\mathrm{kN}\right)^{2} + \left(50\,\mathrm{kN}\right)^{2}} = 85\,\mathrm{kN}
$$

**Force per shear plane**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{85\,\mathrm{kN}}{2} = 42.5\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed,1} = 42.5\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### In the bolts of one angle section at the supporting structural member

**Horizontal component, from M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 34.4\,\mathrm{kN}
$$

**Vertical component, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{75\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(34.4\,\mathrm{kN}\right)^{2} + \left(25\,\mathrm{kN}\right)^{2}} = 42.5\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 42.5\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed,1}} = \frac{94.1\,\mathrm{kN}}{42.5\,\mathrm{kN}} = 2.21 \quad \Rightarrow \quad \text{satisfied}
$$

### Bearing at the holes

#### Bearing at the holes – GZT

##### In the bolts at the web of the girder

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 68.8\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 50\,\mathrm{kN}
$$

**Web of the girder: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 100.7\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: both directions together**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{68.8\,\mathrm{kN}}{100.7\,\mathrm{kN}}\right)^{2} + \left(\frac{50\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.821
$$

**Angle section at the web of the girder: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 141.9\,\mathrm{kN}
\end{aligned}
$$

**Angle section at the web of the girder: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Angle section at the web of the girder: force in one of 2**

$$
F_{x,Ed,p} = \frac{F_{x,Ed}}{m} = \frac{68.8\,\mathrm{kN}}{2} = 34.4\,\mathrm{kN}
$$

**Angle section at the web of the girder: force in one of 2**

$$
F_{z,Ed,p} = \frac{F_{z,Ed}}{m} = \frac{50\,\mathrm{kN}}{2} = 25\,\mathrm{kN}
$$

**Angle section at the web of the girder: both directions together**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed,p}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed,p}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{141.9\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.313
$$

##### In the bolts of one angle section at the supporting structural member

**Horizontal component, from M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 34.4\,\mathrm{kN}
$$

**Vertical component, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{75\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Angle section at the supporting structural member: bearing at the holes horizontal** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,a,x} &= 0.85 \cdot \frac{e_{1,a,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_a \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 141.9\,\mathrm{kN}
\end{aligned}
$$

**Angle section at the supporting structural member: bearing at the holes vertical** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,a,z} &= 0.85 \cdot \frac{e_{1,a,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_a \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Angle section at the supporting structural member: both directions together**

$$
\eta_a = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,a,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,a,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{141.9\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.313
$$

**Flange of the column: bearing at the holes horizontal** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,s,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Flange of the column: bearing at the holes vertical** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{p_{1,s,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 154.5\,\mathrm{kN}
\end{aligned}
$$

**Flange of the column: both directions together**

$$
\eta_s = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,s,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,s,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{195.8\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{154.5\,\mathrm{kN}}\right)^{2}} = 0.239
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.821} = 1.22 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

#### Tearing through the holes – GZT

##### In the bolts at the web of the girder

**Web of the girder: Shear through the line of holes**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Web of the girder: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Web of the girder: a block tears out, under V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 241\,\mathrm{mm}^{2}
$$

**Web of the girder: shear area, without deducting the holes**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Web of the girder: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 320.7\,\mathrm{kN}
\end{aligned}
$$

**Angle section at the web of the girder: force in one of 2**

$$
F_{V,Ed,p} = \frac{V_{Ed}}{m} = \frac{150\,\mathrm{kN}}{2} = 75\,\mathrm{kN}
$$

**Angle section at the web of the girder: Shear through the line of holes**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Angle section at the web of the girder: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Angle section at the web of the girder: a block tears out, under V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 340\,\mathrm{mm}^{2}
$$

**Angle section at the web of the girder: shear area, without deducting the holes**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Angle section at the web of the girder: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 340\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.2\,\mathrm{kN}
\end{aligned}
$$

**Angle section at the web of the girder: section modulus without the holes, all 2 together**

$$
W_{net} = 101.1\,\mathrm{cm}^{3}
$$

**Angle section at the web of the girder: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 101.1\,\mathrm{cm}^{3}}{1.25} = 37.13\,\mathrm{kNm}
$$

##### In the bolts of one angle section at the supporting structural member

**Angle section at the supporting structural member: Shear through the line of holes**

$$
A_{v,a,v} = \left(l_{v,a,v} - n_{v,a,v} \cdot d_0\right) \cdot t_a = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Angle section at the supporting structural member: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,a,v} = \frac{0.9 \cdot f_u \cdot A_{v,a,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Angle section at the supporting structural member: a block tears out, under V**

$$
A_{t,a,b} = \left(l_{t,a,b} - n_{t,a,b} \cdot d_0\right) \cdot t_a = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 340\,\mathrm{mm}^{2}
$$

**Angle section at the supporting structural member: shear area, without deducting the holes**

$$
A_{v,a,b} = l_{v,a,b} \cdot t_a = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Angle section at the supporting structural member: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,a,b} &= \frac{0.9 \cdot f_u \cdot A_{t,a,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,a,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 340\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.2\,\mathrm{kN}
\end{aligned}
$$

**Angle section at the supporting structural member: section modulus without the holes**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Angle section at the supporting structural member: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,w,v}}{V_{Ed}} = \frac{320\,\mathrm{kN}}{150\,\mathrm{kN}} = 2.13 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

#### Stress in the plate – GZT

##### In the leg at the web of the girder

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_W} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_W\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.12\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 61.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_W} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(61.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 89.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In the leg at the supporting structural member

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_W} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_W\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.12\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 61.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_W} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(61.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 89.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{89.7\,\mathrm{N}/\mathrm{mm}^{2}} = 3.77 \quad \Rightarrow \quad \text{satisfied}
$$

### Outside plates: Tension member between two plates

**Rows one above the other**

$$
n_1 = 2
$$

**One behind the other, parallel to the grain**

$$
n_2 = 3
$$

**Spacing between them, parallel to the grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_1 = 115\,\mathrm{mm}
$$

**Spacing of the rows perpendicular to the grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_2 = 65\,\mathrm{mm}
$$

**From the foremost dowels to the end grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_3 = 115\,\mathrm{mm}
$$

**Width of the timber**

$$
b = 120\,\mathrm{mm}
$$

**Depth of the timber**

$$
h = 200\,\mathrm{mm}
$$

**From the hinge to the end grain**

$$
u = 20\,\mathrm{mm}
$$

**Thickness of a plate**

$$
t = 8\,\mathrm{mm}
$$

**Edge distance in the plate to its end**

$$
e_x = 40\,\mathrm{mm}
$$

**Edge distance in the plate at top and bottom**

$$
e_z = 40\,\mathrm{mm}
$$

**Diameter of the fasteners**

$$
d = 16\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

**Tensile strength of the bolts** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

GL24h, 120 × 200 mm, between two plates of 8 mm, with 6 bolts M16 4.6.

The displacement is increased by the slip, half to all of the hole clearance (SIA 265:2012, 6.3.1.4).

**Lever arm from the hinge to the fasteners** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 20\,\mathrm{mm} + 115\,\mathrm{mm} + \frac{\left(3 - 1\right) \cdot 115\,\mathrm{mm}}{2} = 250\,\mathrm{mm}
$$

> **Assumption:** The timber and the plates are drilled together, the hole is everywhere 1 mm larger than the bolt (SIA 265:2012, 6.3.1.1), and the plain shank lies in the shear planes.

**Slip modulus per fastener and joint, parallel to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
\begin{aligned}
  K_{ser,1} &= 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 6 \cdot \sqrt{380} \cdot \left(16\right)^{1.7} \\
  &= 13033\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Of the whole connection, with the moisture of the timber – for a spring in the beam system** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 6 \cdot 2 \cdot 13033\,\mathrm{N}/\mathrm{mm} = 156.4\,\mathrm{MN}/\mathrm{m}
$$

#### Not verified

How the plates are fixed on the other side.

Flexural buckling of the plates in compression.

The timber beside the connection, including its flexural buckling and lateral-torsional buckling.

In a truss calculated with hinges, the reduction for the bending of the members (SIA 265:2012, 5.3.6.2.2).

Fatigue, earthquake and fire.

### Bolts in the timber

#### Bolts in the timber – GZT

**Component along the member, from N and M** *(by default)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{80\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 13.3\,\mathrm{kN}
$$

**Component across the member, from V and M** *(by default)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force of the most highly utilised fastener**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(13.3\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 13.33\,\mathrm{kN}
$$

**Embedment strength parallel to the grain, predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(16\right)^{2.6} \\
  &= 162141\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**From this thickness on the timber carries fully** *(SIA 265:2012, table 42, (128))*

$$
\begin{aligned}
  t_{2,2} &= 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.78 \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 63.9\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Auxiliary value per shear plane** *(SIA 265:2012, table 42, (128))*

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = \sqrt{2} \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{63.9\,\mathrm{mm}}\right) = 1.414
$$

**Two shear planes** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_\beta = 2 \cdot 1.414 = 2.828
$$

**Several one behind the other each carry less** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 3^{-0.1} \cdot \sqrt[4]{\frac{115\,\mathrm{mm}}{10 \cdot 16\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.825
\end{aligned}
$$

**Resistance of a fastener, all joints together** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.825 \cdot 2.828 \cdot \sqrt{162141\,\mathrm{Nmm} \cdot 26.17\,\mathrm{N}/\mathrm{mm}^{2} \cdot 16\,\mathrm{mm}} \\
  &= 14.04\,\mathrm{kN}
\end{aligned}
$$

**Force against resistance of a fastener**

$$
F_{Ed} = 13.33\,\mathrm{kN} \quad \le \quad R_d = 14.04\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{14.04\,\mathrm{kN}}{13.33\,\mathrm{kN}} = 1.05 \quad \Rightarrow \quad \text{satisfied}
$$

### Timber in the connection

#### Timber in the connection – GZT

**Net cross-section, without the holes** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 120\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 19920\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19920\,\mathrm{mm}^{2} = 239\,\mathrm{kN}
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 69.1\,\mathrm{kN}
\end{aligned}
$$

**Or on its two sides in shear, up to the end grain** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 119.2\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{119.2\,\mathrm{kN}}{80\,\mathrm{kN}} = 1.49 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

No action → no verification.

### Bearing at the holes

All forces here apply to the most heavily loaded plate: it takes 50 % of the total.

#### Bearing at the holes – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{40\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 6.7\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{17\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 16\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 104.4\,\mathrm{kN}
\end{aligned}
$$

**Plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{17\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 16\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 104.4\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{104.4\,\mathrm{kN}}{6.7\,\mathrm{kN}} = 15.67 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

All forces here apply to the most heavily loaded plate: it takes 50 % of the total.

#### Tearing through the holes – GZT

**Plate: a block tears out, under tension**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(65\,\mathrm{mm} - 1 \cdot 17\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 384\,\mathrm{mm}^{2}
$$

**Plate: shear area, without deducting the holes**

$$
A_{v,p,N} = l_{v,p,N} \cdot t_p = 540\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 4320\,\mathrm{mm}^{2}
$$

**Plate: a block tears out, under tension** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 384\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4320\,\mathrm{mm}^{2}}{1.25} \\
  &= 849.3\,\mathrm{kN}
\end{aligned}
$$

**Plate: area without the holes**

$$
A_{net} = 888\,\mathrm{mm}^{2}
$$

**Plate: tension in the line of holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 888\,\mathrm{mm}^{2}}{1.25} = 326.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{326.1\,\mathrm{kN}}{40\,\mathrm{kN}} = 8.15 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

All forces here apply to the most heavily loaded plate: it takes 50 % of the total.

#### Stress in the plate – GZT

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{40\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 145\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{8\,\mathrm{mm} \cdot \left(145\,\mathrm{mm}\right)^{2}} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{0\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 145\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(34.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 34.5\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{34.5\,\mathrm{N}/\mathrm{mm}^{2}} = 9.80 \quad \Rightarrow \quad \text{satisfied}
$$

### Splice with splice plates: Tension member with splice plates

**Rows one above the other**

$$
n_1 = 2
$$

**One behind the other, parallel to the grain**

$$
n_2 = 3
$$

**Spacing between them, parallel to the grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_1 = 115\,\mathrm{mm}
$$

**Spacing of the rows perpendicular to the grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_2 = 65\,\mathrm{mm}
$$

**From the foremost dowels to the end grain** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_3 = 115\,\mathrm{mm}
$$

**Width of the timber**

$$
b = 120\,\mathrm{mm}
$$

**Depth of the timber**

$$
h = 200\,\mathrm{mm}
$$

**From the middle of the splice to the end grain**

$$
u = 0\,\mathrm{mm}
$$

**Thickness of one splice plate**

$$
t_L = 80\,\mathrm{mm}
$$

**Diameter of the fasteners**

$$
d = 16\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

**Tensile strength of the bolts** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

GL24h, 120 × 200 mm, between two splice plates of GL24h, 80 mm thick, on each side of the splice with 6 bolts M16 4.6.

The displacement is increased by the slip, half to all of the hole clearance (SIA 265:2012, 6.3.1.4).

**Lever arm from the middle of the splice to the bolts** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 0\,\mathrm{mm} + 115\,\mathrm{mm} + \frac{\left(3 - 1\right) \cdot 115\,\mathrm{mm}}{2} = 230\,\mathrm{mm}
$$

> **Assumption:** Member and splice plates are drilled together, 1 mm larger than the bolt (SIA 265:2012, 6.3.1.1). The smooth shank lies in the interfaces, with a washer under head and nut. That the members press against each other does not count.

**Slip modulus per fastener and joint, parallel to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
\begin{aligned}
  K_{ser,1} &= 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 3 \cdot \sqrt{380} \cdot \left(16\right)^{1.7} \\
  &= 6517\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Of one side, with the moisture of the timber – the whole splice is half as stiff** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 6 \cdot 2 \cdot 6517\,\mathrm{N}/\mathrm{mm} = 78.2\,\mathrm{MN}/\mathrm{m}
$$

#### Not verified

Flexural buckling of the splice plates in compression.

The timber beside the connection, including its flexural buckling and lateral-torsional buckling.

In a truss calculated with hinges, the reduction for the bending of the members (SIA 265:2012, 5.3.6.2.2).

Fatigue, earthquake and fire.

### Bolts in the timber

#### Bolts in the timber – GZT

**Component along the member, from N and M** *(by default)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 10\,\mathrm{kN}
$$

**Component across the member, from V and M** *(by default)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force of the most highly utilised fastener**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(10\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 10\,\mathrm{kN}
$$

One splice plate

**Embedment strength parallel to the grain, predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,1,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

The member

**Embedment strength parallel to the grain, predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,2,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(16\right)^{2.6} \\
  &= 162141\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Middle timber to side timber** *(SIA 265:2012, table 41, (120))*

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}} = \frac{26.17\,\mathrm{N}/\mathrm{mm}^{2}}{26.17\,\mathrm{N}/\mathrm{mm}^{2}} = 1
$$

**Auxiliary value when both timbers are thick enough** *(SIA 265:2012, table 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}} = \sqrt{\frac{4 \cdot 1}{1 + 1}} = 1.414
$$

**From this thickness on the side timber carries fully** *(SIA 265:2012, table 41, (120))*

$$
\begin{aligned}
  t_{1,2} &= 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\sqrt{\frac{1}{1 + 1}} + 1\right) \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 77.3\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**The side timber is thick enough** *(SIA 265:2012, table 41, (120))*

$$
k_{\beta,1} = 1.414
$$

**From this thickness on the middle timber carries fully** *(SIA 265:2012, table 41, (121))*

$$
\begin{aligned}
  t_{2,2} &= \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= \frac{2.52}{\sqrt{1 + 1}} \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 64\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Auxiliary value per joint at the middle timber** *(SIA 265:2012, table 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 1.414 \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{64\,\mathrm{mm}}\right) = 1.414
$$

**Two shear planes, each with the smaller auxiliary value** *(SIA 265:2012, Annex A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right) = 2 \cdot \min\left(1.414;\ 1.414\right) = 2.828
$$

**Several one behind the other each carry less** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 3^{-0.1} \cdot \sqrt[4]{\frac{115\,\mathrm{mm}}{10 \cdot 16\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.825
\end{aligned}
$$

**Resistance of a fastener, all joints together** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,1,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.825 \cdot 2.828 \cdot \sqrt{162141\,\mathrm{Nmm} \cdot 26.17\,\mathrm{N}/\mathrm{mm}^{2} \cdot 16\,\mathrm{mm}} \\
  &= 14.04\,\mathrm{kN}
\end{aligned}
$$

**Force against resistance of a fastener**

$$
F_{Ed} = 10\,\mathrm{kN} \quad \le \quad R_d = 14.04\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{14.04\,\mathrm{kN}}{10\,\mathrm{kN}} = 1.40 \quad \Rightarrow \quad \text{satisfied}
$$

### Timber in the connection

#### Timber in the connection – GZT

##### One splice plate

**Net cross-section, without the holes** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 80\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 13280\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 13280\,\mathrm{mm}^{2} = 159.4\,\mathrm{kN}
$$

**The force acts at the interface: that bends the timber sideways** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 30\,\mathrm{kN} \cdot \frac{80\,\mathrm{mm}}{2} = 1.2\,\mathrm{kNm}
$$

**Bending resistance of the net cross-section, sideways** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{80\,\mathrm{mm} \cdot 13280\,\mathrm{mm}^{2}}{6} = 2.83\,\mathrm{kNm}
$$

**Both together, linearly**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{30\,\mathrm{kN}}{159.4\,\mathrm{kN}} + \frac{1.2\,\mathrm{kNm}}{2.83\,\mathrm{kNm}} = 0.612
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 46.1\,\mathrm{kN}
\end{aligned}
$$

**Or on its two sides in shear, up to the end grain** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 79.5\,\mathrm{kN}
\end{aligned}
$$

##### The member

**Net cross-section, without the holes** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 120\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 19920\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19920\,\mathrm{mm}^{2} = 239\,\mathrm{kN}
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 69.1\,\mathrm{kN}
\end{aligned}
$$

**Or on its two sides in shear, up to the end grain** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 119.2\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Hn,\text{GZT}} = \frac{1}{\eta_{net}} = \frac{1}{0.612} = 1.63 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

##### One splice plate

##### The member

No action → no verification.

### Crossed timbers: Pair on the column

**Rows one above the other**

$$
n_1 = 2
$$

**One behind the other, parallel to the grain**

$$
n_2 = 2
$$

**Distance between them, along the grain of the member** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_1 = 85\,\mathrm{mm}
$$

**Distance between the rows, perpendicular to the grain of the member** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_2 = 85\,\mathrm{mm}
$$

**From the outermost bolts to the end grain of the member** *(SIA 265:2012, 6.2.1.2, table 20)*

$$
a_3 = 85\,\mathrm{mm}
$$

**Width of the timber**

$$
b = 60\,\mathrm{mm}
$$

**Depth of the timber**

$$
h = 200\,\mathrm{mm}
$$

**Width of the second timber; where there are two, that of a single one**

$$
b_2 = 120\,\mathrm{mm}
$$

**Depth of the second timber, perpendicular to its grain**

$$
h_2 = 200\,\mathrm{mm}
$$

**Inclination between member and second timber**

$$
\gamma = 90{}^{\circ}
$$

**Diameter of the fasteners**

$$
d = 12\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

**Tensile strength of the bolts** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

A pair of GL24h, each 60 × 200 mm, around GL24h, 120 × 200 mm, at 90°, with 4 M12 4.6.

The displacement is increased by the slip, half to all of the hole clearance (SIA 265:2012, 6.3.1.4).

V, N and M apply where the axes cross. The centre of the bolts lies there: there is no lever arm.

> **Assumption:** The timbers are drilled together, 1 mm larger than the bolt (SIA 265:2012, 6.3.1.1). The smooth shank lies in the interfaces, with a washer under head and nut. Friction between the timbers does not count.

**Slip modulus per fastener and joint, parallel to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
\begin{aligned}
  K_{ser,1} &= 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 3 \cdot \sqrt{380} \cdot \left(12\right)^{1.7} \\
  &= 3996\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**In the second timber the force lies oblique or perpendicular to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
\begin{aligned}
  K_{ser,1,\gamma} &= K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right) \\
  &= 3996\,\mathrm{N}/\mathrm{mm} \cdot \left(1 - 0.5 \cdot \frac{90{}^{\circ}}{90^{\circ}}\right) \\
  &= 1998\,\mathrm{N}/\mathrm{mm}
\end{aligned}
$$

**Of the whole crossing along the member, with the moisture of the timber** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1,\gamma} = 1 \cdot 4 \cdot 2 \cdot 1998\,\mathrm{N}/\mathrm{mm} = 16\,\mathrm{MN}/\mathrm{m}
$$

#### Not verified

The second timber under its own forces, weakened by the holes; also that it continues far enough on both sides.

The timber beside the connection, including its flexural buckling and lateral-torsional buckling.

In a truss calculated with hinges, the reduction for the bending of the members (SIA 265:2012, 5.3.6.2.2).

Fatigue, earthquake and fire.

### Bolts in the timber

#### Bolts in the timber – GZT

**Component along the member, from N and M** *(by default)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{0\,\mathrm{kNm} \cdot 42.5\,\mathrm{mm}}{14450\,\mathrm{mm}^{2}} = 5\,\mathrm{kN}
$$

**Component across the member, from V and M** *(by default)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{0\,\mathrm{kNm} \cdot 42.5\,\mathrm{mm}}{14450\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force of the most highly utilised fastener**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(5\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 5\,\mathrm{kN}
$$

**Direction of the force, rotated upwards from the member**

$$
\varphi = 0{}^{\circ}
$$

**Its inclination to the grain of the second timber**

$$
\begin{aligned}
  \alpha_2 &= \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right) \\
  &= \min\left(\left|90{}^{\circ} - 0{}^{\circ}\right|;\ 180^{\circ} - \left|90{}^{\circ} - 0{}^{\circ}\right|\right) \\
  &= 90{}^{\circ}
\end{aligned}
$$

One timber of the member

**Embedment strength parallel to the grain, predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,1,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

The second timber

**Embedment strength parallel to the grain, predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,2,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Perpendicular to the grain** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,2,90,k} &= \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \\
  &= \frac{27.42}{1.35 + 0.015 \cdot 12} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Oblique to the grain, linear in between** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,2,\alpha,k} &= f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}} \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} + \left(17.92\,\mathrm{N}/\mathrm{mm}^{2} - 27.42\,\mathrm{N}/\mathrm{mm}^{2}\right) \cdot \frac{90{}^{\circ}}{90^{\circ}} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(12\right)^{2.6} \\
  &= 76745\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Middle timber to side timber** *(SIA 265:2012, table 41, (120))*

$$
\beta_f = \frac{f_{h,2,\alpha,k}}{f_{h,1,0,k}} = \frac{17.92\,\mathrm{N}/\mathrm{mm}^{2}}{27.42\,\mathrm{N}/\mathrm{mm}^{2}} = 0.654
$$

**Auxiliary value when both timbers are thick enough** *(SIA 265:2012, table 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}} = \sqrt{\frac{4 \cdot 0.654}{1 + 0.654}} = 1.257
$$

**From this thickness on the side timber carries fully** *(SIA 265:2012, table 41, (120))*

$$
\begin{aligned}
  t_{1,2} &= 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\sqrt{\frac{0.654}{1 + 0.654}} + 1\right) \cdot \sqrt{\frac{400}{27.42}} \cdot \left(12\right)^{0.8} \\
  &= 57.2\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**The side timber is thick enough** *(SIA 265:2012, table 41, (120))*

$$
k_{\beta,1} = 1.257
$$

**From this thickness on the middle timber carries fully** *(SIA 265:2012, table 41, (121))*

$$
\begin{aligned}
  t_{2,2} &= \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,\alpha,k}}} \cdot \left(d\right)^{0.8} \\
  &= \frac{2.52}{\sqrt{1 + 0.654}} \cdot \sqrt{\frac{400}{17.92}} \cdot \left(12\right)^{0.8} \\
  &= 67.6\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Auxiliary value per joint at the middle timber** *(SIA 265:2012, table 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 1.257 \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{67.6\,\mathrm{mm}}\right) = 1.257
$$

**Two shear planes, each with the smaller auxiliary value** *(SIA 265:2012, Annex A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right) = 2 \cdot \min\left(1.257;\ 1.257\right) = 2.515
$$

**Several one behind the other each carry less** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha_1}{90^{\circ}} + \frac{\alpha_1}{90^{\circ}}\right) \\
  &= \min\left(1;\ 2^{-0.1} \cdot \sqrt[4]{\frac{85\,\mathrm{mm}}{10 \cdot 12\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.856
\end{aligned}
$$

**Resistance of a fastener, all joints together** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,1,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.856 \cdot 2.515 \cdot \sqrt{76745\,\mathrm{Nmm} \cdot 27.42\,\mathrm{N}/\mathrm{mm}^{2} \cdot 12\,\mathrm{mm}} \\
  &= 7.9\,\mathrm{kN}
\end{aligned}
$$

**Force against resistance of a fastener**

$$
F_{Ed} = 5\,\mathrm{kN} \quad \le \quad R_d = 7.9\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{7.9\,\mathrm{kN}}{5\,\mathrm{kN}} = 1.58 \quad \Rightarrow \quad \text{satisfied}
$$

### Timber in the connection

#### Timber in the connection – GZT

##### One timber of the member

**Net cross-section, without the holes** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 60\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 13\,\mathrm{mm}\right) = 10440\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 10440\,\mathrm{mm}^{2} = 125.3\,\mathrm{kN}
$$

**The force acts at the interface: that bends the timber sideways** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 10\,\mathrm{kN} \cdot \frac{60\,\mathrm{mm}}{2} = 0.3\,\mathrm{kNm}
$$

**Bending resistance of the net cross-section, sideways** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{60\,\mathrm{mm} \cdot 10440\,\mathrm{mm}^{2}}{6} = 1.67\,\mathrm{kNm}
$$

**Both together, linearly**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{10\,\mathrm{kN}}{125.3\,\mathrm{kN}} + \frac{0.3\,\mathrm{kNm}}{1.67\,\mathrm{kNm}} = 0.259
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 60\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(85\,\mathrm{mm} - 13\,\mathrm{mm}\right) \\
  &= 51.8\,\mathrm{kN}
\end{aligned}
$$

**Or on its two sides in shear, up to the end grain** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 60\,\mathrm{mm} \cdot 170\,\mathrm{mm} \\
  &= 29.4\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Hn,\text{GZT}} = \frac{1}{\eta_{net}} = \frac{1}{0.259} = 3.85 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

##### One timber of the member

##### The second timber

**From the loaded edge to the furthest fastener** *(SIA 265:2012, Annex D.2, (140))*

$$
a = 142\,\mathrm{mm}
$$

**Share of the depth**

$$
a/h = \frac{a}{h_2} = \frac{142\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.713
$$

> **Assumption:** From a/h = 0.7 no strengthening against tension perpendicular to the grain is needed (as specified, inferred from Annex D.2).

No action → no verification.

### Column on sill: Column on the sill

**Width of the column, across the sill**

$$
b = 140\,\mathrm{mm}
$$

**Depth of the column, along the sill**

$$
h = 140\,\mathrm{mm}
$$

**Width of the sill**

$$
b_2 = 140\,\mathrm{mm}
$$

**Depth of the sill**

$$
h_2 = 140\,\mathrm{mm}
$$

**Projection of the sill to the left of the column**

$$
v_l = 200\,\mathrm{mm}
$$

**Projection of the sill to the right of the column**

$$
v_r = 200\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

#### Shape

Column 140 × 140 mm of GL24h on a sill 140 × 140 mm of GL24h. N acts on the axis of the column.

#### Not verified

The column itself, including its flexural buckling.

What holds the column sideways, and a force that lifts it off.

What lies under the sill.

Fatigue, earthquake and fire.

### Compression between the timbers

#### Compression between the timbers – GZT

##### The sill

**Compressive strength perpendicular to the grain, with a projection on both sides** *(SIA 265:2012, table 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the contact area carries, compressed perpendicular to the grain** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Compression against resistance**

$$
F_{Ed} = 40\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

##### The end face of the column

**What the end face carries, compressed along the grain** *(SIA 265:2012, 6.9.1.1)*

$$
\begin{aligned}
  R_{c,0,d} &= 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K \\
  &= 0.8 \cdot 1 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} \\
  &= 227.4\,\mathrm{kN}
\end{aligned}
$$

**Compression against resistance**

$$
F_{Ed} = 40\,\mathrm{kN} \quad \le \quad R_{c,0,d} = 227.4\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fc90,\text{GZT}} = \frac{R_{c,90,d}}{F_{Ed}} = \frac{49\,\mathrm{kN}}{40\,\mathrm{kN}} = 1.23 \quad \Rightarrow \quad \text{satisfied}
$$

### Support of a girder: Girder on the downstand beam

**Width of the girder**

$$
b = 140\,\mathrm{mm}
$$

**Depth of the girder**

$$
h = 240\,\mathrm{mm}
$$

**Support length, along the girder**

$$
l = 140\,\mathrm{mm}
$$

**Projection of the girder beyond the support**

$$
ü = 0\,\mathrm{mm}
$$

**Width of the downstand beam, along the girder**

$$
b_2 = 140\,\mathrm{mm}
$$

**Depth of the downstand beam**

$$
h_2 = 280\,\mathrm{mm}
$$

**Projection of the downstand beam on one side of the girder**

$$
v_l = 400\,\mathrm{mm}
$$

**Projection of the downstand beam on the other side of the girder**

$$
v_r = 400\,\mathrm{mm}
$$

**Depth of the notch**

$$
\Delta h = 40\,\mathrm{mm}
$$

**From the edge of the support to the corner of the notch**

$$
s = 10\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

#### Shape

Girder 140 × 240 mm of GL24h, resting over 140 mm on a downstand beam 140 × 280 mm of GL24h. V is the full force it transfers here.

#### Not verified

The girder itself, including its overturning at the support.

The bending in what is left of the girder at the corner of the notch.

What holds the girder sideways, and a force that lifts it off.

The downstand beam itself.

Fatigue, earthquake and fire.

### Compression between the timbers

#### Compression between the timbers – GZT

##### The girder

**Compressive strength perpendicular to the grain, at the end of a girder** *(SIA 265:2012, table 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the contact area carries, compressed perpendicular to the grain** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Compression against resistance**

$$
F_{Ed} = 20\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

##### The downstand beam

**Compressive strength perpendicular to the grain, with a projection on both sides** *(SIA 265:2012, table 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the contact area carries, compressed perpendicular to the grain** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Compression against resistance**

$$
F_{Ed} = 20\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fc90,\text{GZT}} = \frac{R_{c,90,d}}{F_{Ed}} = \frac{49\,\mathrm{kN}}{20\,\mathrm{kN}} = 2.45 \quad \Rightarrow \quad \text{satisfied}
$$

### Shear force at the notch

#### Shear force at the notch – GZT

**Depth left above the support**

$$
h_{ef} = h - \Delta h = 240\,\mathrm{mm} - 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**From the support reaction to the corner of the notch**

$$
c = \frac{l}{2} + s = \frac{140\,\mathrm{mm}}{2} + 10\,\mathrm{mm} = 80\,\mathrm{mm}
$$

**Constant of the timber species** *(SIA 265:2012, table 12)*

$$
\Delta h_0 = 45\,\mathrm{mm}
$$

**Reduction because the corner splits the timber perpendicular to the grain** *(SIA 265:2012, table 12, (58))*

$$
\begin{aligned}
  k_{red} &= \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right] \\
  &= \min\left[1;\ \frac{\sqrt{\frac{45\,\mathrm{mm}}{240\,\mathrm{mm}}}}{\sqrt{\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}} + 0.8 \cdot \frac{80\,\mathrm{mm}}{240\,\mathrm{mm}} \cdot \sqrt{\frac{240\,\mathrm{mm}}{200\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}}}\right] \\
  &= 0.77
\end{aligned}
$$

**Shear force carried by what is left of the girder** *(SIA 265:2012, 5.2.2.1, (57))*

$$
\begin{aligned}
  V_{Rd} &= \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5} \\
  &= \frac{1 \cdot 0.77 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 200\,\mathrm{mm}}{1.5} \\
  &= 25.9\,\mathrm{kN}
\end{aligned}
$$

**Shear force against shear resistance**

$$
V_{Ed} = 20\,\mathrm{kN} \quad \le \quad V_{Rd} = 25.9\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv90,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{25.9\,\mathrm{kN}}{20\,\mathrm{kN}} = 1.29 \quad \Rightarrow \quad \text{satisfied}
$$

### Step joint: Strut in a step joint

**Width of the strut**

$$
b = 140\,\mathrm{mm}
$$

**Depth of the strut, perpendicular to its axis**

$$
d = 160\,\mathrm{mm}
$$

**Inclination between strut and chord**

$$
\beta = 45{}^{\circ}
$$

**Width of the chord**

$$
b_2 = 140\,\mathrm{mm}
$$

**Depth of the chord**

$$
h = 200\,\mathrm{mm}
$$

**Projection of the chord, from its end to the cut**

$$
a_v = 250\,\mathrm{mm}
$$

**Depth of the cut**

$$
t_v = 40\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

#### Shape

Strut 140 × 160 mm of GL24h, at 45° on a chord 140 × 200 mm of GL24h. N is the force in the strut.

#### Not verified

The strut itself, including its flexural buckling.

The chord beside the cut, and what holds the force perpendicular to it: its support belongs under the point where the axes meet.

What holds the strut sideways and secures it against uplift, for example a bolt.

Fatigue, earthquake and fire.

### Compression at the step joint

#### Compression at the step joint – GZT

**Inclination between the force and the grain at the end face** *(SIA 265:2012, 6.9.2.1, (115))*

$$
\alpha = \frac{\beta}{2} = \frac{45{}^{\circ}}{2} = 22.5{}^{\circ}
$$

**Compressive strength at an inclination to the grain, timber on timber** *(SIA 265:2012, 6.9.1.2, (113))*

$$
\begin{aligned}
  f_{c,\alpha,d} &= \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha} \\
  &= \frac{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2}}{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin^{2} 22.5{}^{\circ} + 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cos^{2} 22.5{}^{\circ}} \\
  &= 6.64\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**What the end face of the cut carries** *(SIA 265:2012, 6.9.2.1, (115))*

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta} = \frac{1 \cdot 6.64\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 40\,\mathrm{mm}}{\cos 45{}^{\circ}} = 52.6\,\mathrm{kN}
$$

**Compressive strength at an inclination to the grain, timber on timber** *(SIA 265:2012, 6.9.1.2, (113))*

$$
\begin{aligned}
  f_{c,\alpha,d} &= \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \beta + f_{c,90,d} \cdot \cos^{2} \beta} \\
  &= \frac{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2}}{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin^{2} 45{}^{\circ} + 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cos^{2} 45{}^{\circ}} \\
  &= 3.27\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**What the chord carries under the full strut** *(SIA 265:2012, 6.9.2.1, (116))*

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d = 1 \cdot 3.27\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 73.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fca,\text{GZT}} = \frac{R_{S,d}}{F_{Ed}} = \frac{52.6\,\mathrm{kN}}{45\,\mathrm{kN}} = 1.17 \quad \Rightarrow \quad \text{satisfied}
$$

### Chord at the step joint

#### Chord at the step joint – GZT

**Length over which the projection fails in shear**

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2} = 250\,\mathrm{mm} + 40\,\mathrm{mm} \cdot \tan \frac{45{}^{\circ}}{2} = 267\,\mathrm{mm}
$$

**Force in the strut at which the projection fails in shear** *(SIA 265:2012, 6.9.2.1, (114))*

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta} = \frac{1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 267\,\mathrm{mm}}{\cos 45{}^{\circ}} = 76\,\mathrm{kN}
$$

**Tension that the strut brings into the chord**

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta = 45\,\mathrm{kN} \cdot \cos 45{}^{\circ} = 31.8\,\mathrm{kN}
$$

**Depth that remains below the cut** *(SIA 265:2012, 6.1.1.8)*

$$
h_{net} = h - t_v = 200\,\mathrm{mm} - 40\,\mathrm{mm} = 160\,\mathrm{mm}
$$

**Moment, because the tension acts in the axis of the full chord**

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2} = 31.8\,\mathrm{kN} \cdot \frac{40\,\mathrm{mm}}{2} = 0.64\,\mathrm{kNm}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 268.8\,\mathrm{kN}
$$

**Section modulus of the remaining cross-section**

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6} = \frac{140\,\mathrm{mm} \cdot \left(160\,\mathrm{mm}\right)^{2}}{6} = 597.3\,\mathrm{cm}^{3}
$$

**Bending resistance of the net cross-section** *(SIA 265:2012, 4.2.4.1, (21))*

$$
M_{Rd} = \eta_w \cdot f_{m,d} \cdot W_{net} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot 597.3\,\mathrm{cm}^{3} = 9.56\,\mathrm{kNm}
$$

**Both together, linearly**

$$
\eta_{net} = \frac{N_{x,Ed}}{N_{Rd}} + \frac{M_{x,Ed}}{M_{Rd}} = \frac{31.8\,\mathrm{kN}}{268.8\,\mathrm{kN}} + \frac{0.64\,\mathrm{kNm}}{9.56\,\mathrm{kNm}} = 0.185
$$

**Degree of compliance**

$$
\alpha_{Fva,\text{GZT}} = \frac{R_{a,d}}{F_{Ed}} = \frac{76\,\mathrm{kN}}{45\,\mathrm{kN}} = 1.69 \quad \Rightarrow \quad \text{satisfied}
$$

### Fixed column base: Fixed column

**Length of the base plate, in the direction of the web**

$$
h_p = 400\,\mathrm{mm}
$$

**Width of the base plate, in the direction of the flanges**

$$
b_p = 300\,\mathrm{mm}
$$

**Thickness of the base plate**

$$
t = 30\,\mathrm{mm}
$$

**Throat thickness of the fillet weld all around the column**

$$
a = 6\,\mathrm{mm}
$$

**Tensile strength of the weld metal** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Anchor bolts per side of the column**

$$
n_A = 2
$$

**Spacing of the anchor bolts from each other, along the flange** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_A = 150\,\mathrm{mm}
$$

**Distance of the anchor bolts from the edge of the base plate, in the direction of the web** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_A = 50\,\mathrm{mm}
$$

**Diameter of the ribbed bar**

$$
\varnothing_A = 20\,\mathrm{mm}
$$

**Length of the anchor bolts in the concrete, straight** *(SIA 262:2025, 5.2.6.6)*

$$
l_v = 900\,\mathrm{mm}
$$

**Clear distance of the anchor bolts to the bars in the foundation** *(SIA 262:2025, 5.2.6.3)*

$$
s_A = 0\,\mathrm{mm}
$$

**Thickness of the mortar joint** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 30\,\mathrm{mm}
$$

**Compressive strength of the mortar, characteristic** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Length of the concrete under the column, in the direction of the web**

$$
L = 1500\,\mathrm{mm}
$$

**Width of the concrete under the column, in the direction of the flanges**

$$
B = 1500\,\mathrm{mm}
$$

**Depth of the concrete under the column**

$$
H = 1000\,\mathrm{mm}
$$

**Friction coefficient between base plate and mortar** *(by default)*

$$
\mu = 0.2
$$

#### Shape

HEB 200 on a base plate 400 × 300 × 30 mm, on 30 mm of mortar, with 2 anchor bolts M20 on each side. N, V and M apply at the underside of the base plate, V along the web and M about the strong axis.

**Side of the distribution area** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[1500\,\mathrm{mm};\ 1000\,\mathrm{mm}\right] = 1\,\mathrm{m}
$$

**Area of the base plate**

$$
A_{c0} = 0.12\,\mathrm{m}^{2}
$$

**Distribution area, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.9\,\mathrm{m}^{2}
$$

**Local pressure coefficient** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.9\,\mathrm{m}^{2}}{0.12\,\mathrm{m}^{2}}}\right]\right] = 2.739
$$

> **Assumption:** Transverse compression or reinforcement takes up the transverse tension below the column, as 4.2.1.11 requires.

**Compressive strength of the mortar, calculated like concrete** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Permitted pressure under the base plate: concrete or mortar** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[2.739 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**How far beside flange and web the base plate presses, elastically** *(by default)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 30\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 73.9\,\mathrm{mm}
$$

**Strip under one flange, length** *(by default)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot 73.9\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

**Strip under one flange, depth** *(by default)*

$$
\begin{aligned}
  d_f &= t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 15\,\mathrm{mm} + \min\left[73.9\,\mathrm{mm};\ \frac{400\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] + \min\left[73.9\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 162.8\,\mathrm{mm}
\end{aligned}
$$

**From the axis of the column to the centre of the compression** *(by default)*

$$
\begin{aligned}
  z_c &= \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2} \\
  &= \frac{200\,\mathrm{mm}}{2} + \min\left[73.9\,\mathrm{mm};\ \frac{400\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] - \frac{162.8\,\mathrm{mm}}{2} \\
  &= 92.5\,\mathrm{mm}
\end{aligned}
$$

**From the axis of the column to the anchor bolts**

$$
z_t = \frac{h_p}{2} - e_A = \frac{400\,\mathrm{mm}}{2} - 50\,\mathrm{mm} = 150\,\mathrm{mm}
$$

> **Assumption:** N and M go into the concrete as a couple: compression under one flange, tension in the anchor bolts on the other side. What presses under the web does not count.

**From the flange to the anchor bolts: how far the base plate overhangs**

$$
m = z_t - \frac{h}{2} = 150\,\mathrm{mm} - \frac{200\,\mathrm{mm}}{2} = 50\,\mathrm{mm}
$$

**Width of the base plate that carries the tension to the flange: at 45° for each anchor bolt** *(by default)*

$$
\begin{aligned}
  b_t &= \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right] \\
  &= \min\left[200\,\mathrm{mm};\ \left(2 - 1\right) \cdot \min\left[150\,\mathrm{mm};\ 20\,\mathrm{mm} + 2 \cdot 50\,\mathrm{mm}\right] + 2 \cdot \min\left[\frac{20\,\mathrm{mm}}{2} + 50\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - \left(2 - 1\right) \cdot 150\,\mathrm{mm}}{2}\right]\right] \\
  &= 200\,\mathrm{mm}
\end{aligned}
$$

> **Assumption:** The base plate holds the anchor bolts on its own, as a cantilever from the flange. Its edge need not rest on anything for this: hence no prying forces in the anchor bolts.

> **Assumption:** The anchor bolts are ribbed bars made of B500B with a cut thread. Their yield strength is anchored, not only the tension that acts: this way the steel yields before the concrete (SIA 263:2013, 6.8.2.1).

**Weld all around the column**

$$
\begin{aligned}
  U_w &= 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r \\
  &= 4 \cdot 200\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} - 2 \cdot 9\,\mathrm{mm} - \left(8 - 2 \cdot \pi\right) \cdot 18\,\mathrm{mm} \\
  &= 1151\,\mathrm{mm}
\end{aligned}
$$

**Weld in the direction of V: on both sides of the web**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right) = 2 \cdot \left(200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot 18\,\mathrm{mm}\right) = 268\,\mathrm{mm}
$$

#### Not verified

A moment about the weak axis and a shear force along the flanges.

The transverse reinforcement at the splice of the anchor bolts (SIA 262:2025, 5.2.6.2), and how the foundation carries their tension onwards.

How far the base rotates: it is never perfectly rigid.

The column itself, including its flexural buckling.

The foundation itself: bending, punching shear and the reinforcement against the transverse tension under the base plate.

Fatigue, earthquake and fire.

### Compression under the flange

#### Compression under the flange – GZT

**Tension of the anchor bolts on one side: what the compression of the column does not hold** *(by default)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Compression under the flange, in equilibrium with the anchor bolts** *(by default)*

$$
C_{Ed} = T_{Ed} + N_{Ed} = 50.5\,\mathrm{kN} + 300\,\mathrm{kN} = 350.5\,\mathrm{kN}
$$

**What the strip under one flange carries** *(by default)*

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd} = 300\,\mathrm{mm} \cdot 162.8\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 906.9\,\mathrm{kN}
$$

**Compression against resistance**

$$
C_{Ed} = 350.5\,\mathrm{kN} \quad \le \quad C_{Rd} = 906.9\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{C,\text{GZT}} = \frac{C_{Rd}}{C_{Ed}} = \frac{906.9\,\mathrm{kN}}{350.5\,\mathrm{kN}} = 2.59 \quad \Rightarrow \quad \text{satisfied}
$$

### Anchor bolts in tension

#### Anchor bolts in tension – GZT

**Tension of the anchor bolts on one side: what the compression of the column does not hold** *(by default)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Tension per anchor bolt**

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A} = \frac{50.5\,\mathrm{kN}}{2} = 25.3\,\mathrm{kN}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Tensile strength of the reinforcing steel, at least** *(SIA 262:2025, 3.2.2.3, table 5)*

$$
f_{ub} = 1.05 \cdot f_{yk} = 1.05 \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 525\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the thread of an anchor bolt carries** *(SIA 263:2013, table 16, (77); 6.2.1.4; 6.2.2.7)*

$$
\begin{aligned}
  F_{t,Rd} &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} \\
  &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{525\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} \\
  &= 59\,\mathrm{kN}
\end{aligned}
$$

**Tension versus resistance**

$$
F_{t,Ed} = 25.3\,\mathrm{kN} \quad \le \quad F_{t,Rd} = 59\,\mathrm{kN}
$$

**Clear distance between the laps, both bars equally thick** *(SIA 262:2025, 5.2.6.4, figure 39)*

$$
c_s = p_A - 2 \cdot \varnothing_A = 150\,\mathrm{mm} - 2 \cdot 20\,\mathrm{mm} = 110\,\mathrm{mm}
$$

**Calculated concrete cover** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right] \\
  &= \min\left[0.5 \cdot 110\,\mathrm{mm};\ 590\,\mathrm{mm};\ 665\,\mathrm{mm};\ 3.75 \cdot 20\,\mathrm{mm}\right] \\
  &= 55\,\mathrm{mm}
\end{aligned}
$$

**Anchorage length of a straight bar** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 20 \cdot \left(\frac{435}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{20}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 20}{55}\right)^{1/2};\ 10 \cdot 20\right] \\
  &= 674\,\mathrm{mm} \quad \left(\varnothing_A\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Lap length with the reinforcement of the foundation** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right] = \max\left[1.2 \cdot 674\,\mathrm{mm};\ 15 \cdot 20\,\mathrm{mm}\right] = 808\,\mathrm{mm}
$$

**Required versus available length in the concrete**

$$
l_{sd} = 808\,\mathrm{mm} \quad \le \quad l_v = 900\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{T,\text{GZT}} = \frac{l_v}{l_{sd}} = \frac{900\,\mathrm{mm}}{808\,\mathrm{mm}} = 1.11 \quad \Rightarrow \quad \text{satisfied}
$$

### Bending of the base plate

#### Bending of the base plate – GZT

**Tension of the anchor bolts on one side: what the compression of the column does not hold** *(by default)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Moment in the base plate at the flange** *(by default)*

$$
M_{p,Ed} = T_{Ed} \cdot m = 50.5\,\mathrm{kN} \cdot 50\,\mathrm{mm} = 2.53\,\mathrm{kNm}
$$

**Moment that the base plate carries plastically** *(SIA 263:2013, 5.1.1.2; 5.1.3.1)*

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd} = \frac{200\,\mathrm{mm} \cdot \left(30\,\mathrm{mm}\right)^{2}}{4} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 15.21\,\mathrm{kNm}
$$

**Moment against bending resistance**

$$
M_{p,Ed} = 2.53\,\mathrm{kNm} \quad \le \quad M_{p,Rd} = 15.21\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{Mp,\text{GZT}} = \frac{M_{p,Rd}}{M_{p,Ed}} = \frac{15.21\,\mathrm{kNm}}{2.53\,\mathrm{kNm}} = 6.02 \quad \Rightarrow \quad \text{satisfied}
$$

### Shear force at the base

#### Shear force at the base – GZT

**Friction under the base plate, with the compression of this combination** *(by default)*

$$
V_{Rd} = \mu \cdot N_{Ed} = 0.2 \cdot 300\,\mathrm{kN} = 60\,\mathrm{kN}
$$

**Shear force against friction**

$$
V_{Ed} = 30\,\mathrm{kN} \quad \le \quad V_{Rd} = 60\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{60\,\mathrm{kN}}{30\,\mathrm{kN}} = 2.00 \quad \Rightarrow \quad \text{satisfied}
$$

### Fillet welds at the base

#### Fillet welds at the base – GZT

**Axial force per length, on the weld all around** *(by default)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w} = \frac{300\,\mathrm{kN}}{1151\,\mathrm{mm}} = 261\,\mathrm{N}/\mathrm{mm}
$$

**Force per length at one flange, from the moment** *(by default)*

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f} = \frac{40\,\mathrm{kNm}}{\left(200\,\mathrm{mm} - 15\,\mathrm{mm}\right) \cdot 355\,\mathrm{mm}} = 609\,\mathrm{N}/\mathrm{mm}
$$

**Together at the more heavily loaded flange** *(by default)*

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed} = 261\,\mathrm{N}/\mathrm{mm} + 609\,\mathrm{N}/\mathrm{mm} = 870\,\mathrm{N}/\mathrm{mm}
$$

**Shear force per length, on the welds in its direction** *(by default)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V} = \frac{30\,\mathrm{kN}}{268\,\mathrm{mm}} = 112\,\mathrm{N}/\mathrm{mm}
$$

**Resultant per length at the web** *(SIA 263:2013, 6.3.2.1)*

$$
F_{w,Ed} = \sqrt{\left(q_{N,Ed}\right)^{2} + \left(q_{V,Ed}\right)^{2}} = \sqrt{\left(261\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(112\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 284\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{f,Ed} = 870\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{w,Ed} = 284\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{f,Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{870\,\mathrm{N}/\mathrm{mm}} = 1.69 \quad \Rightarrow \quad \text{satisfied}
$$

### Connection with starter bars: Wall on foundation

**Width of the strip to which the forces apply**

$$
b = 1000\,\mathrm{mm}
$$

**Thickness of the joint, in the direction of V**

$$
d = 250\,\mathrm{mm}
$$

**Depth of the concrete below the joint**

$$
H = 500\,\mathrm{mm}
$$

**Diameter of the bars through the joint**

$$
\varnothing = 12\,\mathrm{mm}
$$

**Distance between the bars, centre to centre**

$$
s = 150\,\mathrm{mm}
$$

**Cover of the bars to the side**

$$
c = 35\,\mathrm{mm}
$$

**Length of the bars below the joint**

$$
l_u = 300\,\mathrm{mm}
$$

**Length of the bars above the joint**

$$
l_o = 650\,\mathrm{mm}
$$

#### Shape

Concrete C30/37 on C30/37, the joint 250 mm thick. N, V and M apply to a strip of 1000 mm, N at mid-thickness.

> **Assumption:** The surface of the older concrete is smooth, and also clean and moist (SIA 262:2025, 4.3.4.2).

> **Assumption:** The bars are perpendicular to the joint and have good bond. What is anchored is their yield strength, not only the force that acts.

> **Assumption:** The reinforcement above the joint has the same diameter and spacing and touches the bars.

#### Not verified

The transverse reinforcement at the lap (SIA 262:2025, 5.2.6.2), and how the lower concrete carries the tension of the bars onwards.

The parts next to the joint, including their shear force.

Shrinkage and temperature, the crack width and whether the joint is watertight.

Fatigue, earthquake and fire.

### Axial force and moment in the joint

#### Axial force and moment in the joint – GZT

**Compressive strength in the joint, with the weaker concrete** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd} = 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 10\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Tensile strength of the bars in the joint** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd} = 0.8 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 348\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compression in the joint, positive here**

$$
P_{Ed} = -N_{Ed} = -\left(-150\,\mathrm{kN}\right) = 150\,\mathrm{kN}
$$

**Bars of one layer in the strip**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s} = \frac{\pi \cdot \left(12\,\mathrm{mm}\right)^{2}}{4} \cdot \frac{1000\,\mathrm{mm}}{150\,\mathrm{mm}} = 754\,\mathrm{mm}^{2}
$$

**Tension of one layer: the compressed zone reaches at most to d\_s/2** *(by default)*

$$
\begin{aligned}
  Z_{Rd} &= \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right] \\
  &= \min\left[754\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2};\ \max\left[0;\ 0.5 \cdot 209\,\mathrm{mm} \cdot 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} - 150\,\mathrm{kN}\right]\right] \\
  &= 262.3\,\mathrm{kN}
\end{aligned}
$$

**Depth of the compressed zone when everything is fully used** *(by default)*

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}} = \frac{262.3\,\mathrm{kN} + 150\,\mathrm{kN}}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}} = 41.2\,\mathrm{mm}
$$

**Moment the joint carries with this axial force, about its middle** *(by default)*

$$
\begin{aligned}
  M_{Rd} &= \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s \\
  &= \left(262.3\,\mathrm{kN} + 150\,\mathrm{kN}\right) \cdot \frac{250\,\mathrm{mm} - 41.2\,\mathrm{mm}}{2} + 262.3\,\mathrm{kN} \cdot 84\,\mathrm{mm} \\
  &= 65.1\,\mathrm{kNm}
\end{aligned}
$$

**Moment against resistance of the joint**

$$
M_{Ed} = 35\,\mathrm{kNm} \quad \le \quad M_{Rd} = 65.1\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{MN,\text{GZT}} = \frac{M_{Rd}}{M_{Ed}} = \frac{65.1\,\mathrm{kNm}}{35\,\mathrm{kNm}} = 1.86 \quad \Rightarrow \quad \text{satisfied}
$$

### Shear in the joint

#### Shear in the joint – GZT

**Compressive strength in the joint, with the weaker concrete** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd} = 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 10\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Tensile strength of the bars in the joint** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd} = 0.8 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 348\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compression in the joint, positive here**

$$
P_{Ed} = -N_{Ed} = -\left(-150\,\mathrm{kN}\right) = 150\,\mathrm{kN}
$$

**Bars of one layer in the strip**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s} = \frac{\pi \cdot \left(12\,\mathrm{mm}\right)^{2}}{4} \cdot \frac{1000\,\mathrm{mm}}{150\,\mathrm{mm}} = 754\,\mathrm{mm}^{2}
$$

**Bars of both layers**

$$
A_s = 2 \cdot A_{s,1} = 2 \cdot 754\,\mathrm{mm}^{2} = 1508\,\mathrm{mm}^{2}
$$

**What the bars already need for moment and axial force** *(by default)*

$$
\begin{aligned}
  Z_{Ed} &= b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed} \\
  &= 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left[209\,\mathrm{mm} - \sqrt{\left(209\,\mathrm{mm}\right)^{2} - \frac{2 \cdot \left(35\,\mathrm{kNm} + 150\,\mathrm{kN} \cdot 84\,\mathrm{mm}\right)}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}}}\right] - 150\,\mathrm{kN} \\
  &= 91.7\,\mathrm{kN}
\end{aligned}
$$

**What presses the joint together: the compression, and what the bars have left** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
\begin{aligned}
  F_c &= \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed} \\
  &= \max\left[0;\ 150\,\mathrm{kN}\right] + 1508\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2} - 91.7\,\mathrm{kN} \\
  &= 582.8\,\mathrm{kN}
\end{aligned}
$$

**Compressed width: only there does the joint adhere** *(by default)*

$$
x = \frac{Z_{Ed} + P_{Ed}}{b \cdot f_{c,F}} = \frac{91.7\,\mathrm{kN} + 150\,\mathrm{kN}}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}} = 24.2\,\mathrm{mm}
$$

**Adhesion factor, construction joint: smooth** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
k_{c\tau} = 0.27
$$

**Friction factor, construction joint: smooth** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
k_{c\sigma} = 0.6
$$

**Adhesion and friction together, at most what the concrete next to the joint carries** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
\begin{aligned}
  V_{Rd} &= \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right] \\
  &= \min\left[0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 24.2\,\mathrm{mm} + 0.6 \cdot 582.8\,\mathrm{kN};\ 0.30 \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 209\,\mathrm{mm}\right] \\
  &= 356.8\,\mathrm{kN}
\end{aligned}
$$

**Shear against the resistance of the joint**

$$
V_{Ed} = 60\,\mathrm{kN} \quad \le \quad V_{Rd} = 356.8\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{356.8\,\mathrm{kN}}{60\,\mathrm{kN}} = 5.95 \quad \Rightarrow \quad \text{satisfied}
$$

### Length of the bars

#### Length of the bars – GZT

##### Below the joint

**Clear spacing of the bars**

$$
c_s = s - \varnothing = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Calculated concrete cover** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 138\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 12\,\mathrm{mm}\right] \\
  &= 35\,\mathrm{mm}
\end{aligned}
$$

**Anchorage length of a straight bar** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 12 \cdot \left(\frac{435}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{12}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 12}{35}\right)^{1/2};\ 10 \cdot 12\right] \\
  &= 331\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**With a hook at the end: 15 diameters shorter** *(SIA 262:2025, 5.2.5.8)*

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right] \\
  &= \max\left[331\,\mathrm{mm} - 15 \cdot 12\,\mathrm{mm};\ 10 \cdot 12\,\mathrm{mm}\right] \\
  &= 151\,\mathrm{mm}
\end{aligned}
$$

**Required length against length of the bars**

$$
l_{b,h} = 151\,\mathrm{mm} \quad \le \quad l_u = 300\,\mathrm{mm}
$$

##### Above the joint

**The steel could yield here: the lap holds more than its yield strength** *(SIA 262:2025, 5.2.6.6)*

$$
\sigma_{sd} = 1.2 \cdot f_{yd} = 1.2 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 522\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Clear distance between the laps, both bars equally thick** *(SIA 262:2025, 5.2.6.4, figure 39)*

$$
c_s = s - 2 \cdot \varnothing = 150\,\mathrm{mm} - 2 \cdot 12\,\mathrm{mm} = 126\,\mathrm{mm}
$$

**Calculated concrete cover** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 126\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 12\,\mathrm{mm}\right] \\
  &= 35\,\mathrm{mm}
\end{aligned}
$$

**Anchorage length of a straight bar** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 12 \cdot \left(\frac{522}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{12}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 12}{35}\right)^{1/2};\ 10 \cdot 12\right] \\
  &= 435\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Lap length with the reinforcement above the joint** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing\right] = \max\left[1.2 \cdot 435\,\mathrm{mm};\ 15 \cdot 12\,\mathrm{mm}\right] = 522\,\mathrm{mm}
$$

**Required length against length of the bars**

$$
l_{sd} = 522\,\mathrm{mm} \quad \le \quad l_o = 650\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{l,\text{GZT}} = \frac{l_o}{l_{sd}} = \frac{650\,\mathrm{mm}}{522\,\mathrm{mm}} = 1.24 \quad \Rightarrow \quad \text{satisfied}
$$

### Timber column on concrete: Timber column on concrete

**Width of the column**

$$
b = 140\,\mathrm{mm}
$$

**Depth of the column**

$$
h = 140\,\mathrm{mm}
$$

**Width of the base plate, along b**

$$
b_p = 180\,\mathrm{mm}
$$

**Length of the base plate, along h**

$$
h_p = 180\,\mathrm{mm}
$$

**Thickness of the base plate**

$$
t = 15\,\mathrm{mm}
$$

**Thickness of the mortar joint** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 20\,\mathrm{mm}
$$

**Compressive strength of the mortar, characteristic** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Width of the concrete under the column, along b**

$$
B = 500\,\mathrm{mm}
$$

**Length of the concrete under the column, along h**

$$
L = 500\,\mathrm{mm}
$$

**Depth of the concrete under the column**

$$
H = 500\,\mathrm{mm}
$$

**Resistance of the post base to the shear force** *(by default)*

$$
V_{R,d} = 12\,\mathrm{kN}
$$

**Resistance of the post base to tension** *(by default)*

$$
Z_{R,d} = 20\,\mathrm{kN}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 0.8
$$

#### Shape

Column 140 × 140 mm of GL24h on a base plate 180 × 180 × 15 mm, on 20 mm of mortar. N and V apply at the underside of the base plate, N on the axis of the column.

**End grain of the column**

$$
A_H = b \cdot h = 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 19600\,\mathrm{mm}^{2}
$$

**Side of the distribution area** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[500\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 0.5\,\mathrm{m}
$$

**Area of the base plate**

$$
A_{c0} = 0.032\,\mathrm{m}^{2}
$$

**Distribution area, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.25\,\mathrm{m}^{2}
$$

**Local pressure coefficient** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.25\,\mathrm{m}^{2}}{0.032\,\mathrm{m}^{2}}}\right]\right] = 2.778
$$

> **Assumption:** Transverse compression or reinforcement takes up the transverse tension below the column, as 4.2.1.11 requires.

**Compressive strength of the mortar, calculated like concrete** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Permitted pressure under the base plate: concrete or mortar** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[2.778 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**How far beside the column the base plate bears, elastically** *(by default)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 15\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 37\,\mathrm{mm}
$$

**Area in compression under the base plate** *(by default)*

$$
\begin{aligned}
  A_{eff} &= \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right] \\
  &= \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \cdot \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \\
  &= 32400\,\mathrm{mm}^{2}
\end{aligned}
$$

> **Assumption:** The end grain of the column is sawn flat and bears fully.

#### Not verified

The column itself, including its flexural buckling.

How the column is fixed to the post base: that is part of the resistance from the data sheet. The type “Slotted-in plate” calculates a plate in the timber with dowels.

A post base that raises the base plate off the concrete: its rod in compression.

The foundation itself: bending, punching shear and the reinforcement against the transverse tension under the base plate.

Fatigue, earthquake and fire.

### Compression in the timber

#### Compression in the timber – GZT

**What the end grain carries on steel, compressed along the grain** *(SIA 265:2012, 6.9.1.3)*

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H = 0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19600\,\mathrm{mm}^{2} = 227.4\,\mathrm{kN}
$$

**Compression against resistance**

$$
P_{Ed} = 120\,\mathrm{kN} \quad \le \quad R_{H,d} = 227.4\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fc,\text{GZT}} = \frac{R_{H,d}}{P_{Ed}} = \frac{227.4\,\mathrm{kN}}{120\,\mathrm{kN}} = 1.89 \quad \Rightarrow \quad \text{satisfied}
$$

#### Compression in the timber – Wind uplift

No action → no verification.

Governing: GZT (smallest degree of compliance).

### Compression on mortar and concrete

#### Compression on mortar and concrete – GZT

**What mortar and concrete carry under this area** *(by default)*

$$
R_{B,d} = f_{Rd} \cdot A_{eff} = 18.57\,\mathrm{N}/\mathrm{mm}^{2} \cdot 32400\,\mathrm{mm}^{2} = 601.5\,\mathrm{kN}
$$

**Compression against resistance**

$$
P_{Ed} = 120\,\mathrm{kN} \quad \le \quad R_{B,d} = 601.5\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{N,\text{GZT}} = \frac{R_{B,d}}{P_{Ed}} = \frac{601.5\,\mathrm{kN}}{120\,\mathrm{kN}} = 5.01 \quad \Rightarrow \quad \text{satisfied}
$$

#### Compression on mortar and concrete – Wind uplift

No action → no verification.

Governing: GZT (smallest degree of compliance).

### Shear force and uplift at the timber

#### Shear force and uplift at the timber – GZT

**Shear force against resistance**

$$
V_{Ed} = 5\,\mathrm{kN} \quad \le \quad V_{Rd} = 12\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{12\,\mathrm{kN}}{5\,\mathrm{kN}} = 2.40 \quad \Rightarrow \quad \text{satisfied}
$$

#### Shear force and uplift at the timber – Wind uplift

**How much of the resistance of the product shear force and tension need together** *(by default)*

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}} = \frac{6\,\mathrm{kN}}{12\,\mathrm{kN}} + \frac{8\,\mathrm{kN}}{20\,\mathrm{kN}} = 0.9
$$

**Shear force and tension together**

$$
n = 0.9 \quad \le \quad 1 = 1
$$

**Degree of compliance**

$$
\alpha_{V,\text{Wind hebt ab}} = \frac{1}{n} = \frac{1}{0.9} = 1.11 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Wind uplift (smallest degree of compliance).

### Frame joint: Girder rigidly joined to column

**Throat thickness of the fillet welds at the flanges of the girder**

$$
a_f = 6\,\mathrm{mm}
$$

**Throat thickness of the fillet welds at the web of the girder**

$$
a_w = 4\,\mathrm{mm}
$$

**Tensile strength of the weld metal** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Longitudinal compressive stress in the column at the joint, relative to f\_y/γ\_M1** *(SIA 263:2013, 4.6.3.1)*

$$
\eta_S = 1
$$

#### Shape

IPE 300, rigidly welded to the flange of a column HEA 200. N, V and M apply at the face of the column.

**Between the axes of the flanges of the girder**

$$
z = h_T - t_{f,T} = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

**What the web of the girder carries of the moment** *(SIA 263:2013, 6.6.2.3)*

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd} = \frac{7.1\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2}}{6} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 33.5\,\mathrm{kNm}
$$

##### At each flange of the girder

**Width over which the web of the column is effective** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S} = 10.7\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm} = 110.7\,\mathrm{mm}
$$

**The web of the column, until it yields** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd} = 110.7\,\mathrm{mm} \cdot 6.5\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 243.3\,\mathrm{kN}
$$

**Width over which the flange of the girder is effective** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
\begin{aligned}
  b_{f} &= \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right] \\
  &= \min\left[6.5\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm};\ 150\,\mathrm{mm};\ 200\,\mathrm{mm}\right] \\
  &= 106.5\,\mathrm{mm}
\end{aligned}
$$

**The flange of the girder, until it yields** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd} = 106.5\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 385.3\,\mathrm{kN}
$$

**Factor for the slenderness of the flange** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right] = \min\left[\sqrt[4]{\frac{200\,\mathrm{mm} / 2}{5 \cdot 10\,\mathrm{mm}}};\ 1.25\right] = 1.189
$$

**Factor for the slenderness of the web** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right] = \max\left[\sqrt{\frac{60 \cdot 6.5\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}}};\ 1\right] = 1.472
$$

**Factor for the length over which the force acts** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right] = \min\left[1 + \frac{10.7\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}};\ 1.5\right] = 1.059
$$

**Factor for the compressive stress in the column** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right] = \min\left[1.5 - 1;\ 1\right] = 0.5
$$

**The web of the column, until it buckles** *(SIA 263:2013, 4.6.3.1, (15))*

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4 \\
  &= \frac{0.5 \cdot \left(6.5\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10\,\mathrm{mm}}{6.5\,\mathrm{mm}}} \cdot 1.189 \cdot 1.472 \cdot 1.059 \cdot 0.5 \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

**In tension the flange transfers** *(SIA 263:2013, 6.6.2.4)*

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN}\right] = 243.3\,\mathrm{kN}
$$

**In compression the flange transfers** *(SIA 263:2013, 6.6.2.4)*

$$
\begin{aligned}
  H_{D,Rd} &= \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right] \\
  &= \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

##### Web panel in the column

**Shear area of the column** *(SIA 263:2013, 5.1.4.1, (41a))*

$$
A_v = 1808\,\mathrm{mm}^{2}
$$

**What the web of the column carries in the web panel** *(SIA 263:2013, 6.6.3.3, (89))*

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}} = \frac{205\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1808\,\mathrm{mm}^{2}}{1.05} = 353\,\mathrm{kN}
$$

> **Assumption:** The moment passes through the flanges as a couple, and the web contributes elastically. Half of an axial force passes through each flange, the shear force through the web.

> **Assumption:** The shear force of the column usually relieves the web panel. It is not deducted here.

#### Not verified

Girder and column themselves, including the moment the column gets from the girder.

A second girder on the other side of the column: the web panel then gets both moments, adding up or cancelling out depending on their direction.

Whether the flanges of girder and column are held laterally.

How far the joint rotates: it is fully rigid only with stiffeners and a strong web panel.

Fatigue, earthquake and fire.

> **Note:** Web panel and web of the column are both used to more than half. How the two affect each other at the same place is not calculated: stiffeners or a supplementary web plate give some margin.

### Bending in the joint

#### Bending in the joint – GZT

**The weaker of the two flanges**

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] = 199.8\,\mathrm{kN}
$$

**Bending resistance of the joint** *(SIA 263:2013, 6.6.2.3)*

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd} = 199.8\,\mathrm{kN} \cdot 289.3\,\mathrm{mm} + 33.5\,\mathrm{kNm} = 91.3\,\mathrm{kNm}
$$

**Moment against bending resistance**

$$
M_{Ed} = 60\,\mathrm{kNm} \quad \le \quad M_{Rd} = 91.3\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{M,\text{GZT}} = \frac{M_{Rd}}{M_{Ed}} = \frac{91.3\,\mathrm{kNm}}{60\,\mathrm{kNm}} = 1.52 \quad \Rightarrow \quad \text{satisfied}
$$

### Web panel in the column

#### Web panel in the column – GZT

**Shear in the web panel, without the shear force of the column** *(by default)*

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 207.4\,\mathrm{kN}
$$

**Shear against resistance**

$$
V_{Kn,Ed} = 207.4\,\mathrm{kN} \quad \le \quad V_{Rd} = 353\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{VKn,\text{GZT}} = \frac{V_{Rd}}{V_{Kn,Ed}} = \frac{353\,\mathrm{kN}}{207.4\,\mathrm{kN}} = 1.70 \quad \Rightarrow \quad \text{satisfied}
$$

### Fillet weld at the flange

#### Fillet weld at the flange – GZT

**Force in the more heavily loaded flange** *(SIA 263:2013, 6.6.2.5)*

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm} - 22\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 131.3\,\mathrm{kN}
$$

**Length of the two welds, on the outside and inside of the flange** *(SIA 263:2013, 6.3.4)*

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r = 2 \cdot 106.5\,\mathrm{mm} - 7.1\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} = 176\,\mathrm{mm}
$$

**Force per length in the welds**

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f} = \frac{131.3\,\mathrm{kN}}{1 \cdot 176\,\mathrm{mm}} = 747\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a_f \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a_f \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
q_{f,Ed} = 747\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Ff,\text{GZT}} = \frac{F_{w,Rd}}{q_{f,Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{747\,\mathrm{N}/\mathrm{mm}} = 1.97 \quad \Rightarrow \quad \text{satisfied}
$$

### Fillet weld at the web

#### Fillet weld at the web – GZT

The weld carries V and the part of the moment that passes through the web: 22.0 kNm of 60.0 kNm.

**Per weld at the outermost point, from N and M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 279\,\mathrm{mm}} + \frac{6 \cdot 22.01\,\mathrm{kNm}}{2 \cdot \left(279\,\mathrm{mm}\right)^{2}} = 851\,\mathrm{N}/\mathrm{mm}
$$

**Per weld from V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{80\,\mathrm{kN}}{2 \cdot 279\,\mathrm{mm}} = 144\,\mathrm{N}/\mathrm{mm}
$$

**Resultant per length** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(851\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(144\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 863\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a_w \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a_w \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Force per length against resistance of the weld**

$$
F_{Ed} = 863\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{863\,\mathrm{N}/\mathrm{mm}} = 1.14 \quad \Rightarrow \quad \text{satisfied}
$$

### Beam splice: Girder spliced with splice plates

**Bolts in line at the flange, in each of the two rows of one side**

$$
n_f = 3
$$

**Bolts one above the other at the web**

$$
n_w = 3
$$

**Bolts in line at the web, on one side of the splice**

$$
m_w = 2
$$

**Distance between the two rows at the flange, across the web**

$$
w = 90\,\mathrm{mm}
$$

**Spacing of the bolts at the web, one above the other**

$$
p_z = 70\,\mathrm{mm}
$$

**Spacing of the bolts in line, at the flange and at the web** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance to the end of the splice plates and the section, at the web also at top and bottom** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Gap between the two girders**

$$
g = 10\,\mathrm{mm}
$$

**Thickness of the splice plates outside the flange**

$$
t_L = 12\,\mathrm{mm}
$$

**Width of the splice plates outside the flange**

$$
b_L = 150\,\mathrm{mm}
$$

**Thickness of one splice plate at the web**

$$
t_S = 8\,\mathrm{mm}
$$

#### Shape

IPE 300, spliced with splice plates at both flanges and at the web. Per side of the splice 6 bolts M20 8.8 at each flange and 6 at the web.

**Length of the splice plates at the flange**

$$
\begin{aligned}
  L_f &= 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g \\
  &= 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} + 10\,\mathrm{mm} \\
  &= 410\,\mathrm{mm}
\end{aligned}
$$

**Length of the splice plates at the web**

$$
\begin{aligned}
  L_w &= 2 \cdot \left(m_w - 1\right) \cdot p_1 + 4 \cdot e_1 + g \\
  &= 2 \cdot \left(2 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} + 10\,\mathrm{mm} \\
  &= 290\,\mathrm{mm}
\end{aligned}
$$

**Height of the splice plates at the web**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1 = \left(3 - 1\right) \cdot 70\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 220\,\mathrm{mm}
$$

**Between the centre lines of the flanges**

$$
z = h - t_f = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

**Part of the moment that goes through the web** *(by default)*

$$
\begin{aligned}
  \kappa_M &= \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2} \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12}{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12 + 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2} / 2} \\
  &= 0.16
\end{aligned}
$$

**Part of the axial force that goes through the web** *(by default)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f} = \frac{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm}}{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm} + 2 \cdot 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm}} = 0.381
$$

**From the middle of the splice to the centroid of the bolts at the web**

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = \frac{10\,\mathrm{mm}}{2} + 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 75\,\mathrm{mm}
$$

> **Assumption:** Moment and axial force are shared between flanges and web by stiffness, the shear force goes through the web.

> **Assumption:** The bolts at the web sit beside the middle of the splice: the shear force adds the moment V · e\_S to them.

> **Assumption:** Compression too passes entirely through the splice plates: the pieces do not touch in the gap.

#### Not verified

The girder itself, including its lateral-torsional buckling: the splice belongs where it is held laterally or lightly loaded.

Slip within the hole clearance: the girder gets a slight kink at the splice. Where that matters, it takes preloaded bolts that do not slip.

Bending across the web and torsion.

Fatigue, earthquake and fire.

### Shearing of the bolts

#### Shearing of the bolts – GZT

##### At the flange in tension

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{203.2\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 45\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 33.9\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(33.9\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 33.9\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 33.9\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### At the web

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 70\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 44\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 28.8\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(44\,\mathrm{kN}\right)^{2} + \left(28.8\,\mathrm{kN}\right)^{2}} = 52.6\,\mathrm{kN}
$$

**Force per shear plane**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{52.6\,\mathrm{kN}}{2} = 26.3\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed,1} = 26.3\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{33.9\,\mathrm{kN}} = 2.78 \quad \Rightarrow \quad \text{satisfied}
$$

### Bearing at the holes

#### Bearing at the holes – GZT

##### At the flange in tension

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{203.2\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 45\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 33.9\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Outer splice plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Outer splice plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{30\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Flange of the girder: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \\
  &= 134.9\,\mathrm{kN}
\end{aligned}
$$

**Flange of the girder: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{30\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \\
  &= 101.2\,\mathrm{kN}
\end{aligned}
$$

##### At the web

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 70\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 44\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 28.8\,\mathrm{kN}
$$

**Splice plate at the web: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{e_{1,S,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: force in one of 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{44\,\mathrm{kN}}{2} = 22\,\mathrm{kN}
$$

**Splice plate at the web: force in one of 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{28.8\,\mathrm{kN}}{2} = 14.4\,\mathrm{kN}
$$

**Splice plate at the web: both directions together**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{22\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{14.4\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2}} = 0.261
$$

**Web of the girder: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{70\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 132.1\,\mathrm{kN}
\end{aligned}
$$

**Web of the girder: both directions together**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{44\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{28.8\,\mathrm{kN}}{132.1\,\mathrm{kN}}\right)^{2}} = 0.537
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.537} = 1.86 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

#### Tearing through the holes – GZT

##### At the flange in tension

**Outer splice plate: the full cross-section yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{1800\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 608.6\,\mathrm{kN}
$$

**Outer splice plate: Tearing through the first two bolts**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(150\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1272\,\mathrm{mm}^{2}
\end{aligned}
$$

**Outer splice plate: Tearing through the first two bolts** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1272\,\mathrm{mm}^{2}}{1.25} = 467.1\,\mathrm{kN}
$$

**Outer splice plate: the strips beside the bolts tear out**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(60\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 456\,\mathrm{mm}^{2}
$$

**Outer splice plate: shear area, without deducting the holes**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Outer splice plate: the strips beside the bolts tear out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 456\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 797.1\,\mathrm{kN}
\end{aligned}
$$

**Outer splice plate: the piece between the bolts tears out**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Outer splice plate: shear area, without deducting the holes**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Outer splice plate: the piece between the bolts tears out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Flange of the girder: the strips beside the bolts tear out**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(60\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10.7\,\mathrm{mm} = 407\,\mathrm{mm}^{2}
$$

**Flange of the girder: shear area, without deducting the holes**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} = 3424\,\mathrm{mm}^{2}
$$

**Flange of the girder: the strips beside the bolts tear out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 407\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3424\,\mathrm{mm}^{2}}{1.25} \\
  &= 710.7\,\mathrm{kN}
\end{aligned}
$$

##### At the web

**Splice plate at the web: force in one of 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{60\,\mathrm{kN}}{2} = 30\,\mathrm{kN}
$$

**Splice plate at the web: Shear through the line of holes**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(220\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 1232\,\mathrm{mm}^{2}
$$

**Splice plate at the web: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1232\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 261.2\,\mathrm{kN}
$$

**Splice plate at the web: a block tears out, under V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Splice plate at the web: shear area, without deducting the holes**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 180\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1440\,\mathrm{mm}^{2}
$$

**Splice plate at the web: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1440\,\mathrm{mm}^{2}}{1.25} \\
  &= 432.9\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: section modulus without the holes, all 2 together**

$$
W_{net} = 97.3\,\mathrm{cm}^{3}
$$

**Splice plate at the web: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 97.3\,\mathrm{cm}^{3}}{1.25} = 35.74\,\mathrm{kNm}
$$

**Web of the girder: Shear through the line of holes**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Web of the girder: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{M_{Rd,net}}{M_{Ed}} = \frac{35.74\,\mathrm{kNm}}{15.7\,\mathrm{kNm}} = 2.28 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

#### Stress in the plate – GZT

##### In the two splice plates at the web

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{0\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 11.2\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} = 86.8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{60\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 220\,\mathrm{mm}} = 17\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(86.8\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(17\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 91.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 91.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{91.7\,\mathrm{N}/\mathrm{mm}^{2}} = 3.69 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension in the flange at the splice

#### Tension in the flange at the splice – GZT

**Moment at the outermost hole, at most**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 70\,\mathrm{kNm} + 60\,\mathrm{kN} \cdot 165\,\mathrm{mm} = 79.9\,\mathrm{kNm}
$$

**Force in the flange in tension** *(by default)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 79.9\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 232\,\mathrm{kN}
$$

**The full flange yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 542.6\,\mathrm{kN}
$$

**Flange without the holes**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(150\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 10.7\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**The flange tears through the holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{1.25} = 416.5\,\mathrm{kN}
$$

**Force in the flange against resistance**

$$
F_{f,Ed} = 232\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 416.5\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Nf,\text{GZT}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{416.5\,\mathrm{kN}}{232\,\mathrm{kN}} = 1.80 \quad \Rightarrow \quad \text{satisfied}
$$

### Compression in the splice plates

#### Compression in the splice plates – GZT

##### In the outer splice plate

**Force in the flange in compression** *(by default)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 70\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 203.2\,\mathrm{kN}
$$

**Compressive stress in the splice plate**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{203.2\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 150\,\mathrm{mm}} = 112.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Relative slenderness between the bolts** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.34
$$

**Reduction by buckling curve c** *(SIA 263:2013, 4.5.1.4, (8); table 8)*

$$
\chi_{L} = 0.929
$$

**Compressive stress at which it buckles** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.929 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 314\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compressive stress against flexural buckling stress**

$$
\sigma_{L,Ed} = 112.9\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 314\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In the splice plates at the web

**Largest compressive stress in the two splice plates**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 11.2\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} \\
  &= 86.8\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Relative slenderness between the bolts** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.51
$$

**Reduction by buckling curve c** *(SIA 263:2013, 4.5.1.4, (8); table 8)*

$$
\chi_{S} = 0.837
$$

**Compressive stress at which it buckles** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.837 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 283.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compressive stress against flexural buckling stress**

$$
\sigma_{S,Ed} = 86.8\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 283.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{NL,\text{GZT}} = \frac{\sigma_{L,Rd}}{\sigma_{L,Ed}} = \frac{314\,\mathrm{N}/\mathrm{mm}^{2}}{112.9\,\mathrm{N}/\mathrm{mm}^{2}} = 2.78 \quad \Rightarrow \quad \text{satisfied}
$$

### Column splice: Column spliced with contact

**Bolts in line at the flange, in each of the two rows of one side**

$$
n_f = 3
$$

**Bolts one above the other at the web**

$$
n_w = 2
$$

**Bolts in line at the web, on one side of the splice**

$$
m_w = 2
$$

**Distance between the two rows at the flange, across the web**

$$
w = 110\,\mathrm{mm}
$$

**Spacing of the bolts at the web, one above the other**

$$
p_z = 50\,\mathrm{mm}
$$

**Spacing of the bolts in line, at the flange and at the web** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Distance to the end of the splice plates and the section, at the web also at top and bottom** *(SIA 263:2013, 6.2.6.2, table 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Thickness of the splice plates outside the flange**

$$
t_L = 12\,\mathrm{mm}
$$

**Width of the splice plates outside the flange**

$$
b_L = 200\,\mathrm{mm}
$$

**Thickness of one splice plate at the web**

$$
t_S = 8\,\mathrm{mm}
$$

#### Shape

HEB 200, spliced with splice plates at both flanges and at the web. Per side of the splice 6 bolts M20 8.8 at each flange and 4 at the web.

**Length of the splice plates at the flange**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 = 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} = 400\,\mathrm{mm}
$$

**Length of the splice plates at the web**

$$
L_w = 2 \cdot \left(m_w - 1\right) \cdot p_1 + 4 \cdot e_1 = 2 \cdot \left(2 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} = 280\,\mathrm{mm}
$$

**Height of the splice plates at the web**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1 = \left(2 - 1\right) \cdot 50\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 130\,\mathrm{mm}
$$

**Between the centre lines of the flanges**

$$
z = h - t_f = 200\,\mathrm{mm} - 15\,\mathrm{mm} = 185\,\mathrm{mm}
$$

**Part of the moment that goes through the web** *(by default)*

$$
\begin{aligned}
  \kappa_M &= \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2} \\
  &= \frac{9\,\mathrm{mm} \cdot \left(170\,\mathrm{mm}\right)^{3} / 12}{9\,\mathrm{mm} \cdot \left(170\,\mathrm{mm}\right)^{3} / 12 + 200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot \left(185\,\mathrm{mm}\right)^{2} / 2} \\
  &= 0.067
\end{aligned}
$$

**Part of the axial force that goes through the web** *(by default)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f} = \frac{9\,\mathrm{mm} \cdot 170\,\mathrm{mm}}{9\,\mathrm{mm} \cdot 170\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} \cdot 15\,\mathrm{mm}} = 0.203
$$

**From the middle of the splice to the centroid of the bolts at the web**

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 70\,\mathrm{mm}
$$

> **Assumption:** Moment and axial force are shared between flanges and web by stiffness, the shear force goes through the web.

> **Assumption:** The bolts at the web sit beside the middle of the splice: the shear force adds the moment V · e\_S to them.

> **Assumption:** Compression goes through the contact faces, from piece to piece. That is allowed only where the column is held laterally right next to the splice, and with flat ends.

> **Assumption:** The splice plates carry the whole moment, as if there were no compression to relieve it. Crosswise they hold at least 2.5 % of the compression in every direction.

#### Not verified

Whether the ends are flat enough and do not shift during erection: that has to be specified and inspected.

The column itself, including its flexural buckling: M and N at the splice are the values from the analysis that covers it, including second-order effects.

Slip within the hole clearance: the column gets a slight kink at the splice. Where that matters, it takes preloaded bolts that do not slip.

Bending across the web and torsion.

Fatigue, earthquake and fire.

### Shearing of the bolts

#### Shearing of the bolts – GZT

##### At the flange in tension

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{126.1\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 22.7\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{10\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 3.5\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(22.7\,\mathrm{kN}\right)^{2} + \left(3.5\,\mathrm{kN}\right)^{2}} = 23\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 23\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### At the web

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.6\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 20.1\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(12.6\,\mathrm{kN}\right)^{2} + \left(20.1\,\mathrm{kN}\right)^{2}} = 23.7\,\mathrm{kN}
$$

**Force per shear plane**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{23.7\,\mathrm{kN}}{2} = 11.9\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed,1} = 11.9\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{23\,\mathrm{kN}} = 4.10 \quad \Rightarrow \quad \text{satisfied}
$$

#### Shearing of the bolts – Wind uplift

##### At the flange in tension

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{99.6\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 16.6\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(16.6\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 16.6\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed} = 16.6\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### At the web

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{12.2\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.9\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 16.8\,\mathrm{kN}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(12.9\,\mathrm{kN}\right)^{2} + \left(16.8\,\mathrm{kN}\right)^{2}} = 21.2\,\mathrm{kN}
$$

**Force per shear plane**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{21.2\,\mathrm{kN}}{2} = 10.6\,\mathrm{kN}
$$

**Tensile strength of the bolt, class 8.8** *(SIA 263:2013, 3.4.2, table 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress area M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Bolt force against shear resistance**

$$
F_{v,Ed,1} = 10.6\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fv,\text{Wind hebt ab}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{16.6\,\mathrm{kN}} = 5.67 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: GZT (smallest degree of compliance).

### Bearing at the holes

#### Bearing at the holes – GZT

##### At the flange in tension

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{126.1\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 22.7\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{10\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 3.5\,\mathrm{kN}
$$

**Outer splice plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Outer splice plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 170.2\,\mathrm{kN}
\end{aligned}
$$

**Outer splice plate: both directions together**

$$
\eta_L = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,L,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,L,z}}\right)^{2}} = \sqrt{\left(\frac{22.7\,\mathrm{kN}}{151.3\,\mathrm{kN}}\right)^{2} + \left(\frac{3.5\,\mathrm{kN}}{170.2\,\mathrm{kN}}\right)^{2}} = 0.151
$$

**Flange of the column: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 189.2\,\mathrm{kN}
\end{aligned}
$$

**Flange of the column: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 212.8\,\mathrm{kN}
\end{aligned}
$$

**Flange of the column: both directions together**

$$
\eta_f = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,f,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,f,z}}\right)^{2}} = \sqrt{\left(\frac{22.7\,\mathrm{kN}}{189.2\,\mathrm{kN}}\right)^{2} + \left(\frac{3.5\,\mathrm{kN}}{212.8\,\mathrm{kN}}\right)^{2}} = 0.121
$$

##### At the web

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.6\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 20.1\,\mathrm{kN}
$$

**Splice plate at the web: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{p_{1,S,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 98.4\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: force in one of 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{12.6\,\mathrm{kN}}{2} = 6.3\,\mathrm{kN}
$$

**Splice plate at the web: force in one of 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{20.1\,\mathrm{kN}}{2} = 10.1\,\mathrm{kN}
$$

**Splice plate at the web: both directions together**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{6.3\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{10.1\,\mathrm{kN}}{98.4\,\mathrm{kN}}\right)^{2}} = 0.12
$$

**Web of the column: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Web of the column: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 110.7\,\mathrm{kN}
\end{aligned}
$$

**Web of the column: both directions together**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{12.6\,\mathrm{kN}}{113.5\,\mathrm{kN}}\right)^{2} + \left(\frac{20.1\,\mathrm{kN}}{110.7\,\mathrm{kN}}\right)^{2}} = 0.213
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.213} = 4.69 \quad \Rightarrow \quad \text{satisfied}
$$

#### Bearing at the holes – Wind uplift

##### At the flange in tension

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{99.6\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 16.6\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Outer splice plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Outer splice plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 170.2\,\mathrm{kN}
\end{aligned}
$$

**Flange of the column: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 189.2\,\mathrm{kN}
\end{aligned}
$$

**Flange of the column: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 212.8\,\mathrm{kN}
\end{aligned}
$$

##### At the web

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{12.2\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.9\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 16.8\,\mathrm{kN}
$$

**Splice plate at the web: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{p_{1,S,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 98.4\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: force in one of 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{12.9\,\mathrm{kN}}{2} = 6.5\,\mathrm{kN}
$$

**Splice plate at the web: force in one of 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{16.8\,\mathrm{kN}}{2} = 8.4\,\mathrm{kN}
$$

**Splice plate at the web: both directions together**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{6.5\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{8.4\,\mathrm{kN}}{98.4\,\mathrm{kN}}\right)^{2}} = 0.107
$$

**Web of the column: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Web of the column: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 110.7\,\mathrm{kN}
\end{aligned}
$$

**Web of the column: both directions together**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{12.9\,\mathrm{kN}}{113.5\,\mathrm{kN}}\right)^{2} + \left(\frac{16.8\,\mathrm{kN}}{110.7\,\mathrm{kN}}\right)^{2}} = 0.19
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{Wind hebt ab}} = \frac{1}{\eta_w} = \frac{1}{0.19} = 5.27 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: GZT (smallest degree of compliance).

### Tearing through the holes

#### Tearing through the holes – GZT

##### At the flange in tension

**Outer splice plate: Shear through the line of holes**

$$
A_{v,L,v} = \left(l_{v,L,v} - n_{v,L,v} \cdot d_0\right) \cdot t_L = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1872\,\mathrm{mm}^{2}
$$

**Outer splice plate: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,L,v} = \frac{0.9 \cdot f_u \cdot A_{v,L,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 396.9\,\mathrm{kN}
$$

**Outer splice plate: the full cross-section yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{2400\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 811.4\,\mathrm{kN}
$$

**Outer splice plate: Tearing through the first two bolts**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1872\,\mathrm{mm}^{2}
\end{aligned}
$$

**Outer splice plate: Tearing through the first two bolts** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{1.25} = 687.4\,\mathrm{kN}
$$

**Outer splice plate: the strips beside the bolts tear out**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Outer splice plate: shear area, without deducting the holes**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Outer splice plate: the strips beside the bolts tear out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Outer splice plate: the piece between the bolts tears out**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(110\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1056\,\mathrm{mm}^{2}
$$

**Outer splice plate: shear area, without deducting the holes**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Outer splice plate: the piece between the bolts tears out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1056\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 1017.4\,\mathrm{kN}
\end{aligned}
$$

**Both together, linearly**

$$
\eta_{L,net} = \frac{V_{Ed}}{V_{Rd,L,v}} + \frac{N_{Ed}}{N_{Rd,L,net}} = \frac{10\,\mathrm{kN}}{396.9\,\mathrm{kN}} + \frac{126.1\,\mathrm{kN}}{687.4\,\mathrm{kN}} = 0.209
$$

**Flange of the column: Shear through the line of holes**

$$
A_{v,f,v} = \left(l_{v,f,v} - n_{v,f,v} \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**Flange of the column: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,f,v} = \frac{0.9 \cdot f_u \cdot A_{v,f,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 496.1\,\mathrm{kN}
$$

**Flange of the column: the strips beside the bolts tear out**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 1020\,\mathrm{mm}^{2}
$$

**Flange of the column: shear area, without deducting the holes**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 15\,\mathrm{mm} = 4800\,\mathrm{mm}^{2}
$$

**Flange of the column: the strips beside the bolts tear out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1020\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4800\,\mathrm{mm}^{2}}{1.25} \\
  &= 1161.6\,\mathrm{kN}
\end{aligned}
$$

**Both together, linearly**

$$
\eta_{f,net} = \frac{V_{Ed}}{V_{Rd,f,v}} + \frac{N_{Ed}}{R_{Rd,f,b}} = \frac{10\,\mathrm{kN}}{496.1\,\mathrm{kN}} + \frac{126.1\,\mathrm{kN}}{1161.6\,\mathrm{kN}} = 0.129
$$

##### At the web

**Splice plate at the web: force in one of 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{20\,\mathrm{kN}}{2} = 10\,\mathrm{kN}
$$

**Splice plate at the web: Shear through the line of holes**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(130\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 688\,\mathrm{mm}^{2}
$$

**Splice plate at the web: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 688\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 145.9\,\mathrm{kN}
$$

**Splice plate at the web: a block tears out, under V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Splice plate at the web: shear area, without deducting the holes**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 90\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 720\,\mathrm{mm}^{2}
$$

**Splice plate at the web: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 720\,\mathrm{mm}^{2}}{1.25} \\
  &= 314.9\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: section modulus without the holes, all 2 together**

$$
W_{net} = 37.9\,\mathrm{cm}^{3}
$$

**Splice plate at the web: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 37.9\,\mathrm{cm}^{3}}{1.25} = 13.9\,\mathrm{kNm}
$$

**Web of the column: Shear through the line of holes**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w = \left(170\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**Web of the column: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 240.4\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{M_{Rd,net}}{M_{Ed}} = \frac{13.9\,\mathrm{kNm}}{3.07\,\mathrm{kNm}} = 4.52 \quad \Rightarrow \quad \text{satisfied}
$$

#### Tearing through the holes – Wind uplift

##### At the flange in tension

**Outer splice plate: the full cross-section yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{2400\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 811.4\,\mathrm{kN}
$$

**Outer splice plate: Tearing through the first two bolts**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1872\,\mathrm{mm}^{2}
\end{aligned}
$$

**Outer splice plate: Tearing through the first two bolts** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{1.25} = 687.4\,\mathrm{kN}
$$

**Outer splice plate: the strips beside the bolts tear out**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Outer splice plate: shear area, without deducting the holes**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Outer splice plate: the strips beside the bolts tear out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Outer splice plate: the piece between the bolts tears out**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(110\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1056\,\mathrm{mm}^{2}
$$

**Outer splice plate: shear area, without deducting the holes**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Outer splice plate: the piece between the bolts tears out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1056\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 1017.4\,\mathrm{kN}
\end{aligned}
$$

**Flange of the column: the strips beside the bolts tear out**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 1020\,\mathrm{mm}^{2}
$$

**Flange of the column: shear area, without deducting the holes**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 15\,\mathrm{mm} = 4800\,\mathrm{mm}^{2}
$$

**Flange of the column: the strips beside the bolts tear out** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1020\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4800\,\mathrm{mm}^{2}}{1.25} \\
  &= 1161.6\,\mathrm{kN}
\end{aligned}
$$

##### At the web

**Splice plate at the web: force in one of 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{20\,\mathrm{kN}}{2} = 10\,\mathrm{kN}
$$

**Splice plate at the web: Shear through the line of holes**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(130\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 688\,\mathrm{mm}^{2}
$$

**Splice plate at the web: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 688\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 145.9\,\mathrm{kN}
$$

**Splice plate at the web: a block tears out, under V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Splice plate at the web: shear area, without deducting the holes**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 90\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 720\,\mathrm{mm}^{2}
$$

**Splice plate at the web: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 720\,\mathrm{mm}^{2}}{1.25} \\
  &= 314.9\,\mathrm{kN}
\end{aligned}
$$

**Splice plate at the web: force in one of 2**

$$
F_{N,Ed,S} = \frac{N_{Ed}}{m} = \frac{12.2\,\mathrm{kN}}{2} = 6.1\,\mathrm{kN}
$$

**Splice plate at the web: a block tears out, under tension**

$$
A_{t,S,N} = \left(l_{t,S,N} - n_{t,S,N} \cdot d_0\right) \cdot t_S = \left(50\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 224\,\mathrm{mm}^{2}
$$

**Splice plate at the web: shear area, without deducting the holes**

$$
A_{v,S,N} = l_{v,S,N} \cdot t_S = 200\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Splice plate at the web: a block tears out, under tension** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,N} &= \frac{0.9 \cdot f_u \cdot A_{t,S,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 224\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 344.6\,\mathrm{kN}
\end{aligned}
$$

**Both together, linearly**

$$
\eta_{S,net} = \frac{F_{V,Ed,S}}{V_{Rd,S,v}} + \frac{F_{N,Ed,S}}{R_{Rd,S,N}} = \frac{10\,\mathrm{kN}}{145.9\,\mathrm{kN}} + \frac{6.1\,\mathrm{kN}}{344.6\,\mathrm{kN}} = 0.086
$$

**Splice plate at the web: area without the holes, all 2 together**

$$
A_{net} = 1376\,\mathrm{mm}^{2}
$$

**Splice plate at the web: tension in the line of holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1376\,\mathrm{mm}^{2}}{1.25} = 505.3\,\mathrm{kN}
$$

**Splice plate at the web: section modulus without the holes, all 2 together**

$$
W_{net} = 37.9\,\mathrm{cm}^{3}
$$

**Splice plate at the web: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 37.9\,\mathrm{cm}^{3}}{1.25} = 13.9\,\mathrm{kNm}
$$

**Both together, linearly**

$$
\eta_{S,M} = \frac{N_{Ed}}{N_{Rd,net}} + \frac{M_{Ed}}{M_{Rd,net}} = \frac{12.2\,\mathrm{kN}}{505.3\,\mathrm{kN}} + \frac{2.4\,\mathrm{kNm}}{13.9\,\mathrm{kNm}} = 0.197
$$

**Web of the column: Shear through the line of holes**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w = \left(170\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**Web of the column: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 240.4\,\mathrm{kN}
$$

**Web of the column: a block tears out, under tension**

$$
A_{t,w,N} = \left(l_{t,w,N} - n_{t,w,N} \cdot d_0\right) \cdot t_w = \left(50\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 252\,\mathrm{mm}^{2}
$$

**Web of the column: shear area, without deducting the holes**

$$
A_{v,w,N} = l_{v,w,N} \cdot t_w = 200\,\mathrm{mm} \cdot 9\,\mathrm{mm} = 1800\,\mathrm{mm}^{2}
$$

**Web of the column: a block tears out, under tension** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,N} &= \frac{0.9 \cdot f_u \cdot A_{t,w,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 252\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1800\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.7\,\mathrm{kN}
\end{aligned}
$$

**Both together, linearly**

$$
\eta_{w,net} = \frac{V_{Ed}}{V_{Rd,w,v}} + \frac{N_{Ed}}{R_{Rd,w,N}} = \frac{20\,\mathrm{kN}}{240.4\,\mathrm{kN}} + \frac{12.2\,\mathrm{kN}}{387.7\,\mathrm{kN}} = 0.115
$$

**Degree of compliance**

$$
\alpha_{net,\text{Wind hebt ab}} = \frac{1}{\eta_{S,M}} = \frac{1}{0.197} = 5.07 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: GZT (smallest degree of compliance).

### Stress in the plate

#### Stress in the plate – GZT

##### In the two splice plates at the web

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{0\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1.67\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} = 37.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{20\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} = 9.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(37.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(9.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 40.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 40.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In the outer splice plate

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot b_L} + \frac{6 \cdot M_{Ed}}{t \cdot \left(b_L\right)^{2}} = \frac{126.1\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{12\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot b_L} = \frac{10\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 4.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(52.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(4.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 53\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 53\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{53\,\mathrm{N}/\mathrm{mm}^{2}} = 6.38 \quad \Rightarrow \quad \text{satisfied}
$$

#### Stress in the plate – Wind uplift

##### In the two splice plates at the web

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{12.2\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} = 28.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{20\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} = 9.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(28.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(9.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 32.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 32.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{Wind hebt ab}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{32.7\,\mathrm{N}/\mathrm{mm}^{2}} = 10.34 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: GZT (smallest degree of compliance).

### Tension in the flange at the splice

#### Tension in the flange at the splice – GZT

**Moment at the outermost hole, at most**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 25\,\mathrm{kNm} + 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} = 28.2\,\mathrm{kNm}
$$

**Force in the flange in tension** *(by default)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.067\right) \cdot 28.2\,\mathrm{kNm}}{185\,\mathrm{mm}} = 142.2\,\mathrm{kN}
$$

**The full flange yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 1014.3\,\mathrm{kN}
$$

**Flange without the holes**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**The flange tears through the holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{1.25} = 859.2\,\mathrm{kN}
$$

**Force in the flange against resistance**

$$
F_{f,Ed} = 142.2\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 859.2\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Nf,\text{GZT}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{859.2\,\mathrm{kN}}{142.2\,\mathrm{kN}} = 6.04 \quad \Rightarrow \quad \text{satisfied}
$$

#### Tension in the flange at the splice – Wind uplift

**Moment at the outermost hole, at most**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 15\,\mathrm{kNm} + 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} = 18.2\,\mathrm{kNm}
$$

**Force in the flange in tension** *(by default)*

$$
\begin{aligned}
  F_{f,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 18.2\,\mathrm{kNm}}{185\,\mathrm{mm}} + \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 115.7\,\mathrm{kN}
\end{aligned}
$$

**The full flange yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 1014.3\,\mathrm{kN}
$$

**Flange without the holes**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**The flange tears through the holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{1.25} = 859.2\,\mathrm{kN}
$$

**Force in the flange against resistance**

$$
F_{f,Ed} = 115.7\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 859.2\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Nf,\text{Wind hebt ab}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{859.2\,\mathrm{kN}}{115.7\,\mathrm{kN}} = 7.43 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: GZT (smallest degree of compliance).

### Compression in the splice plates

#### Compression in the splice plates – GZT

##### In the outer splice plate

**Force in the flange in compression** *(by default)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} = \frac{\left(1 - 0.067\right) \cdot 25\,\mathrm{kNm}}{185\,\mathrm{mm}} = 126.1\,\mathrm{kN}
$$

**Compressive stress in the splice plate**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{126.1\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Relative slenderness between the bolts** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.302
$$

**Reduction by buckling curve c** *(SIA 263:2013, 4.5.1.4, (8); table 8)*

$$
\chi_{L} = 0.948
$$

**Compressive stress at which it buckles** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.948 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compressive stress against flexural buckling stress**

$$
\sigma_{L,Ed} = 52.5\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In the splice plates at the web

**Largest compressive stress in the two splice plates**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1.67\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} \\
  &= 37.1\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Relative slenderness between the bolts** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.453
$$

**Reduction by buckling curve c** *(SIA 263:2013, 4.5.1.4, (8); table 8)*

$$
\chi_{S} = 0.869
$$

**Compressive stress at which it buckles** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.869 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compressive stress against flexural buckling stress**

$$
\sigma_{S,Ed} = 37.1\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{NL,\text{GZT}} = \frac{\sigma_{L,Rd}}{\sigma_{L,Ed}} = \frac{320.5\,\mathrm{N}/\mathrm{mm}^{2}}{52.5\,\mathrm{N}/\mathrm{mm}^{2}} = 6.10 \quad \Rightarrow \quad \text{satisfied}
$$

#### Compression in the splice plates – Wind uplift

##### In the outer splice plate

**Force in the flange in compression** *(by default)*

$$
\begin{aligned}
  F_{D,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 15\,\mathrm{kNm}}{185\,\mathrm{mm}} - \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 51.7\,\mathrm{kN}
\end{aligned}
$$

**Compressive stress in the splice plate**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{51.7\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 21.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Relative slenderness between the bolts** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.302
$$

**Reduction by buckling curve c** *(SIA 263:2013, 4.5.1.4, (8); table 8)*

$$
\chi_{L} = 0.948
$$

**Compressive stress at which it buckles** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.948 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compressive stress against flexural buckling stress**

$$
\sigma_{L,Ed} = 21.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In the splice plates at the web

**Largest compressive stress in the two splice plates**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} \\
  &= 22.3\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Relative slenderness between the bolts** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.453
$$

**Reduction by buckling curve c** *(SIA 263:2013, 4.5.1.4, (8); table 8)*

$$
\chi_{S} = 0.869
$$

**Compressive stress at which it buckles** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.869 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Compressive stress against flexural buckling stress**

$$
\sigma_{S,Ed} = 22.3\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{NL,\text{Wind hebt ab}} = \frac{\sigma_{S,Rd}}{\sigma_{S,Ed}} = \frac{293.7\,\mathrm{N}/\mathrm{mm}^{2}}{22.3\,\mathrm{N}/\mathrm{mm}^{2}} = 13.18 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: GZT (smallest degree of compliance).

### Contact at the splice

#### Contact at the splice – GZT

**The pieces are in contact over the whole cross-section** *(SIA 263:2013, 6.5.2.1)*

$$
N_{K,Rd} = A \cdot f_{yd} = 7808\,\mathrm{mm}^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 2639.9\,\mathrm{kN}
$$

**The splice plates hold at least this much crosswise, in every direction** *(SIA 263:2013, 6.5.2.2)*

$$
V_{Q} = 0.025 \cdot N_{Ed} = 0.025 \cdot 800\,\mathrm{kN} = 20\,\mathrm{kN}
$$

**Compression at the contact against resistance**

$$
N_{Ed} = 800\,\mathrm{kN} \quad \le \quad N_{K,Rd} = 2639.9\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{NK,\text{GZT}} = \frac{N_{K,Rd}}{N_{Ed}} = \frac{2639.9\,\mathrm{kN}}{800\,\mathrm{kN}} = 3.30 \quad \Rightarrow \quad \text{satisfied}
$$

#### Contact at the splice – Wind uplift

No action → no verification.

Governing: GZT (smallest degree of compliance).

### Fully threaded screws: Secondary girder with inclined screws

**Width of the secondary girder**

$$
b = 140\,\mathrm{mm}
$$

**Height of the secondary girder**

$$
h = 200\,\mathrm{mm}
$$

**Width of the main girder**

$$
b_2 = 140\,\mathrm{mm}
$$

**Height of the main girder**

$$
h_2 = 240\,\mathrm{mm}
$$

**From the top of the main girder to the top of the secondary girder**

$$
o = 0\,\mathrm{mm}
$$

**Inclination of the screw to the axis of the secondary girder**

$$
\alpha = 45{}^{\circ}
$$

**Thread in the secondary girder, along the screw**

$$
l_1 = 120\,\mathrm{mm}
$$

**Thread in the main girder, along the screw**

$$
l_2 = 120\,\mathrm{mm}
$$

**Tensile resistance of a screw, as a design value**

$$
R_{t,d} = 12\,\mathrm{kN}
$$

**Resistance to flexural buckling of a screw in the timber, as a design value**

$$
R_{k,d} = 7\,\mathrm{kN}
$$

**Minimum distance between two screws that cross**

$$
a_{x,min} = 12\,\mathrm{mm}
$$

**Minimum distance from the end grain to the centre of the thread**

$$
a_{e,min} = 40\,\mathrm{mm}
$$

**Pairs side by side**

$$
n_y = 2
$$

**Spacing of screws with the same direction, side by side**

$$
a_y = 56\,\mathrm{mm}
$$

**Distance between the two screws of a pair where they cross**

$$
c = 12\,\mathrm{mm}
$$

**Pairs one above the other**

$$
n_z = 1
$$

**Spacing of the rows one above the other, measured in the joint**

$$
a_z = 70\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

**Nominal diameter of the screws**

$$
d = 8\,\mathrm{mm}
$$

#### Shape

Secondary girder 140 × 200 mm of GL24h, with its end face against a main girder 140 × 240 mm of GL24h. V and N act in the joint, at the middle of the screws.

4 fully threaded screws ⌀8, the thread at least 240 mm long: 120 mm in the secondary girder and 120 mm in the main girder.

> **Assumption:** The thread root measures 0.6 to 0.75 of the nominal diameter: the withdrawal strength of the standard is valid only for that.

> **Assumption:** Each screw acts only along its axis, and all with the same direction equally. Friction in the joint does not count.

#### Not verified

The main girder in torsion: the secondary girder hangs on one side only.

The timbers beside the connection, including the shear force in the secondary girder.

How far the main girder continues beside the screws: up to its end ten diameters are needed.

Fatigue, earthquake and fire.

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

##### The secondary girder

**From the loaded edge to the furthest fastener** *(SIA 265:2012, Annex D.2, (140))*

$$
a = 142\,\mathrm{mm}
$$

**Share of the depth**

$$
a/h = \frac{a}{h} = \frac{142\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.712
$$

> **Assumption:** From a/h = 0.7 no strengthening against tension perpendicular to the grain is needed (as specified, inferred from Annex D.2).

##### The main girder

**From the loaded edge to the furthest fastener** *(SIA 265:2012, Annex D.2, (140))*

$$
a = 182\,\mathrm{mm}
$$

**Share of the depth**

$$
a/h = \frac{a}{h_2} = \frac{182\,\mathrm{mm}}{240\,\mathrm{mm}} = 0.76
$$

> **Assumption:** From a/h = 0.7 no strengthening against tension perpendicular to the grain is needed (as specified, inferred from Annex D.2).

The connection extends over 71 % of the height: from 70 % on no strengthening is needed.

### Thread in the timber

#### Thread in the timber – GZT

**Force in the most heavily loaded screw**

$$
\begin{aligned}
  F_{ax,Ed} &= \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha} \\
  &= \frac{12\,\mathrm{kN}}{2 \cdot 2 \cdot \sin 45{}^{\circ}} + \frac{0\,\mathrm{kN}}{2 \cdot 2 \cdot \cos 45{}^{\circ}} \\
  &= 4.24\,\mathrm{kN}
\end{aligned}
$$

**All the screws of the connection** *(SIA 265:2012, 6.5.3.5, (103))*

$$
n_{tot} = 4
$$

##### The secondary girder

**Withdrawal strength perpendicular to the grain** *(SIA 265:2012, 6.5.3.7, (106))*

$$
\begin{aligned}
  f_{ax,k} &= 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \\
  &= 0.52 \cdot \left(8\right)^{-0.5} \cdot \left(120\right)^{-0.1} \cdot \left(380\right)^{0.8} \cdot \min\left(\frac{8}{8};\ 1\right) \\
  &= 13.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ l_1\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Inclination of the screw to the grain** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\alpha_F = 45{}^{\circ}
$$

**Shear strength at the thread, with this inclination** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\begin{aligned}
  f_{v,\alpha,d} &= \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)} \\
  &= \frac{0.62 \cdot 13.2\,\mathrm{N}/\mathrm{mm}^{2}}{\pi \cdot \left(\sin^{2} 45{}^{\circ} + 1.2 \cdot \cos^{2} 45{}^{\circ}\right)} \\
  &= 2.37\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**What the thread of a screw holds, against pulling out and pushing in** *(SIA 265:2012, 6.5.3.5, (103))*

$$
\begin{aligned}
  R_{ax,1,d} &= \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d} \\
  &= 1 \cdot \left(4\right)^{-0.1} \cdot \pi \cdot 8\,\mathrm{mm} \cdot 120\,\mathrm{mm} \cdot 2.37\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 6.21\,\mathrm{kN}
\end{aligned}
$$

**Force against resistance of a screw**

$$
F_{ax,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{ax,1,d} = 6.21\,\mathrm{kN}
$$

##### The main girder

**Withdrawal strength perpendicular to the grain** *(SIA 265:2012, 6.5.3.7, (106))*

$$
\begin{aligned}
  f_{ax,k} &= 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_2\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \\
  &= 0.52 \cdot \left(8\right)^{-0.5} \cdot \left(120\right)^{-0.1} \cdot \left(380\right)^{0.8} \cdot \min\left(\frac{8}{8};\ 1\right) \\
  &= 13.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ l_2\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Inclination of the screw to the grain** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\alpha_F = 90{}^{\circ}
$$

**Shear strength at the thread, with this inclination** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\begin{aligned}
  f_{v,\alpha,d} &= \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)} \\
  &= \frac{0.62 \cdot 13.2\,\mathrm{N}/\mathrm{mm}^{2}}{\pi \cdot \left(\sin^{2} 90{}^{\circ} + 1.2 \cdot \cos^{2} 90{}^{\circ}\right)} \\
  &= 2.6\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**What the thread of a screw holds, against pulling out and pushing in** *(SIA 265:2012, 6.5.3.5, (103))*

$$
\begin{aligned}
  R_{ax,1,d} &= \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_2 \cdot f_{v,\alpha,d} \\
  &= 1 \cdot \left(4\right)^{-0.1} \cdot \pi \cdot 8\,\mathrm{mm} \cdot 120\,\mathrm{mm} \cdot 2.6\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 6.84\,\mathrm{kN}
\end{aligned}
$$

**Force against resistance of a screw**

$$
F_{ax,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{ax,1,d} = 6.84\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Rax,\text{GZT}} = \frac{R_{ax,1,d}}{F_{ax,Ed}} = \frac{6.21\,\mathrm{kN}}{4.24\,\mathrm{kN}} = 1.46 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension and flexural buckling of the screws

#### Tension and flexural buckling of the screws – GZT

Resistances of the screw according to: angenommen, für das Beispiel.

**Largest tension in a screw against its tensile resistance**

$$
F_{ax,t,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{t,d} = 12\,\mathrm{kN}
$$

**Largest compression in a screw against its resistance to flexural buckling**

$$
F_{ax,c,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{k,d} = 7\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Rt,\text{GZT}} = \frac{R_{k,d}}{F_{ax,c,Ed}} = \frac{7\,\mathrm{kN}}{4.24\,\mathrm{kN}} = 1.65 \quad \Rightarrow \quad \text{satisfied}
$$

### Perforated plates: Tension member with perforated plates

**Length of a nail**

$$
l = 50\,\mathrm{mm}
$$

**Rows one above the other**

$$
n_1 = 5
$$

**One behind the other, parallel to the grain**

$$
n_2 = 4
$$

**Spacing between them, parallel to the grain** *(SIA 265:2012, 6.4.2.1.3, table 24)*

$$
a_1 = 40\,\mathrm{mm}
$$

**Spacing of the rows perpendicular to the grain** *(SIA 265:2012, 6.4.2.1.3, table 24)*

$$
a_2 = 20\,\mathrm{mm}
$$

**From the foremost dowels to the end grain** *(SIA 265:2012, 6.4.2.1.3, table 24)*

$$
a_3 = 60\,\mathrm{mm}
$$

**Width of the timber**

$$
b = 120\,\mathrm{mm}
$$

**Depth of the timber**

$$
h = 200\,\mathrm{mm}
$$

**From the hinge to the end grain**

$$
u = 5\,\mathrm{mm}
$$

**Thickness of a plate**

$$
t = 2\,\mathrm{mm}
$$

**Diameter of the holes in the plate**

$$
d_0 = 5\,\mathrm{mm}
$$

**Spacing of the holes in the plate, in both directions**

$$
a_L = 20\,\mathrm{mm}
$$

**Edge distance in the plate to its end**

$$
e_x = 10\,\mathrm{mm}
$$

**Edge distance in the plate at top and bottom**

$$
e_z = 10\,\mathrm{mm}
$$

**Diameter of the fasteners**

$$
d = 4\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

**Tensile strength of the nails, at least** *(SIA 265:2012, 6.4.1.1)*

$$
f_{u,k} = 600\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

GL24h, 120 × 200 mm, between two perforated plates of 2.0 mm, with 20 ringed nails 4.0 × 50 on each side.

**Lever arm from the hinge to the fasteners** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 5\,\mathrm{mm} + 60\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 40\,\mathrm{mm}}{2} = 125\,\mathrm{mm}
$$

> **Assumption:** The nails are driven without predrilling, at right angles to the grain. They have a tensile strength of at least 600 N/mm² and rings over 8 diameters (SIA 265:2012, 6.4.1.1).

**Slip modulus per nail and joint, parallel to the grain** *(SIA 265:2012, 6.4.2.1.5, table 25)*

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} = 120 \cdot \left(4\right)^{1.7} = 1267\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Of the whole connection, with the moisture of the timber – for a spring in the beam system** *(SIA 265:2012, 6.4.2.1.5, table 25)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 20 \cdot 2 \cdot 1267\,\mathrm{N}/\mathrm{mm} = 50.7\,\mathrm{MN}/\mathrm{m}
$$

#### Not verified

How the plates are fixed on the other side.

Flexural buckling of the plates in compression.

The timber beside the connection, including its flexural buckling and lateral-torsional buckling.

In a truss calculated with hinges, the reduction for the bending of the members (SIA 265:2012, 5.3.6.2.2).

Fatigue, earthquake and fire.

### Nails in the timber

#### Nails in the timber – GZT

**Component along the member, from N and M** *(by default)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{30\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 40\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 1.5\,\mathrm{kN}
$$

**Component across the member, from V and M** *(by default)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force at the most utilised position, for two nails**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(1.5\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 1.5\,\mathrm{kN}
$$

**This is how deep a nail goes into the timber**

$$
s = l - t = 50\,\mathrm{mm} - 2\,\mathrm{mm} = 48\,\mathrm{mm}
$$

**Parallel to the grain: from a depth of 12 diameters, with a thick plate** *(SIA 265:2012, 6.4.2.1.1, table 22)*

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} = 161 \cdot \left(4\right)^{1.7} = 1700\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Several one behind the other each carry less** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{40\,\mathrm{mm}}{10 \cdot 4\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.871
\end{aligned}
$$

**Resistance of one position: two nails, one from each side** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d} = 2 \cdot 1 \cdot 0.871 \cdot 1700\,\mathrm{N} = 2.96\,\mathrm{kN}
$$

**Force against resistance of one position**

$$
F_{Ed} = 1.5\,\mathrm{kN} \quad \le \quad R_d = 2.96\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{2.96\,\mathrm{kN}}{1.5\,\mathrm{kN}} = 1.97 \quad \Rightarrow \quad \text{satisfied}
$$

### Timber in the connection

#### Timber in the connection – GZT

**Cross-section: nails up to 5 mm without predrilling do not weaken it** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 120\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 24000\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 24000\,\mathrm{mm}^{2} = 288\,\mathrm{kN}
$$

**Embedment strength parallel to the grain, not predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**This is how deep the block goes that tears out on each side** *(by default)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 48\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Its width, beside the nails**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(5 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 64\,\mathrm{mm}
$$

**Both blocks hold at the back in tension** *(by default)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 2 \cdot 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 64\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 16\,\mathrm{kN}
$$

**Its length up to the end grain, beside the nails**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Or in shear, at the bottom and on both sides** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(64\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 40.5\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{40.5\,\mathrm{kN}}{30\,\mathrm{kN}} = 1.35 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

No action → no verification.

### Bearing at the holes

All forces here apply to the most heavily loaded plate: it takes 50 % of the total.

#### Bearing at the holes – GZT

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{15\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 40\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0.75\,\mathrm{kN}
$$

**Component across the member, from V and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{10\,\mathrm{mm}}{5\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 4\,\mathrm{mm} \cdot 2\,\mathrm{mm} \\
  &= 5.5\,\mathrm{kN}
\end{aligned}
$$

**Plate: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{10\,\mathrm{mm}}{5\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 4\,\mathrm{mm} \cdot 2\,\mathrm{mm} \\
  &= 5.5\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{5.5\,\mathrm{kN}}{0.75\,\mathrm{kN}} = 7.40 \quad \Rightarrow \quad \text{satisfied}
$$

### Tearing through the holes

All forces here apply to the most heavily loaded plate: it takes 50 % of the total.

#### Tearing through the holes – GZT

**Plate: a block tears out, under tension**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(80\,\mathrm{mm} - 4 \cdot 5\,\mathrm{mm}\right) \cdot 2\,\mathrm{mm} = 120\,\mathrm{mm}^{2}
$$

**Plate: a block tears out, under tension**

$$
A_{v,p,N} = \left(l_{v,p,N} - n_{v,p,N} \cdot d_0\right) \cdot t_p = \left(260\,\mathrm{mm} - 13 \cdot 5\,\mathrm{mm}\right) \cdot 2\,\mathrm{mm} = 390\,\mathrm{mm}^{2}
$$

**Plate: a block tears out, under tension** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 390\,\mathrm{mm}^{2}}{1.25} \\
  &= 108\,\mathrm{kN}
\end{aligned}
$$

**Plate: area without the holes**

$$
A_{net} = 150\,\mathrm{mm}^{2}
$$

**Plate: tension in the line of holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm}^{2}}{1.25} = 55.1\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{55.1\,\mathrm{kN}}{15\,\mathrm{kN}} = 3.67 \quad \Rightarrow \quad \text{satisfied}
$$

### Stress in the plate

All forces here apply to the most heavily loaded plate: it takes 50 % of the total.

#### Stress in the plate – GZT

**A perforated plate carries only between the holes** *(by default)*

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right) = 2\,\mathrm{mm} \cdot \left(1 - \frac{5\,\mathrm{mm}}{20\,\mathrm{mm}}\right) = 1.5\,\mathrm{mm}
$$

**Largest normal stress in the plate**

$$
\begin{aligned}
  \sigma_{Ed} &= \frac{N_{Ed}}{t_{ef} \cdot h_p} + \frac{6 \cdot M_{Ed}}{t_{ef} \cdot \left(h_p\right)^{2}} \\
  &= \frac{15\,\mathrm{kN}}{1.5\,\mathrm{mm} \cdot 100\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{1.5\,\mathrm{mm} \cdot \left(100\,\mathrm{mm}\right)^{2}} \\
  &= 100\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t_{ef} \cdot h_p} = \frac{0\,\mathrm{kN}}{1.5\,\mathrm{mm} \cdot 100\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(100\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 100\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Equivalent stress against yield strength**

$$
\sigma_{v,Ed} = 100\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Degree of compliance**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{N}/\mathrm{mm}^{2}} = 3.38 \quad \Rightarrow \quad \text{satisfied}
$$

### Nailed splice plates: Tension member with nailed splice plates

**Length of a nail**

$$
l = 100\,\mathrm{mm}
$$

**Rows one above the other**

$$
n_1 = 6
$$

**One behind the other, parallel to the grain**

$$
n_2 = 4
$$

**Spacing between them, parallel to the grain** *(SIA 265:2012, 6.4.2.1.3, table 24)*

$$
a_1 = 40\,\mathrm{mm}
$$

**Spacing of the rows perpendicular to the grain** *(SIA 265:2012, 6.4.2.1.3, table 24)*

$$
a_2 = 20\,\mathrm{mm}
$$

**From the foremost dowels to the end grain** *(SIA 265:2012, 6.4.2.1.3, table 24)*

$$
a_3 = 60\,\mathrm{mm}
$$

**Width of the timber**

$$
b = 100\,\mathrm{mm}
$$

**Depth of the timber**

$$
h = 200\,\mathrm{mm}
$$

**From the middle of the splice to the end grain**

$$
u = 0\,\mathrm{mm}
$$

**Thickness of one splice plate**

$$
t_L = 40\,\mathrm{mm}
$$

**Diameter of the fasteners**

$$
d = 4\,\mathrm{mm}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

**Tensile strength of the nails, at least** *(SIA 265:2012, 6.4.1.1)*

$$
f_{u,k} = 600\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Shape

GL24h, 100 × 200 mm, between two splice plates of GL24h, 40 mm thick. Through each splice plate go 24 smooth nails 4.0 × 100 on each side of the splice.

The displacement is increased by the slip, about 0.5 to 1 mm (SIA 265:2012, 6.4.2.1.4).

**Lever arm from the middle of the splice to the nails** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 0\,\mathrm{mm} + 60\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 40\,\mathrm{mm}}{2} = 120\,\mathrm{mm}
$$

> **Assumption:** The nails are driven without predrilling, at right angles to the grain, and have a tensile strength of at least 600 N/mm² (SIA 265:2012, 6.4.1.1). That the members press against each other does not count.

**Slip modulus per nail and joint, parallel to the grain** *(SIA 265:2012, 6.4.2.1.5, table 25)*

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} = 60 \cdot \left(4\right)^{1.7} = 633\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Of one side, with the moisture of the timber – the whole splice is half as stiff** *(SIA 265:2012, 6.4.2.1.5, table 25)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 24 \cdot 2 \cdot 633\,\mathrm{N}/\mathrm{mm} = 30.4\,\mathrm{MN}/\mathrm{m}
$$

#### Not verified

Flexural buckling of the splice plates in compression.

The timber beside the connection, including its flexural buckling and lateral-torsional buckling.

In a truss calculated with hinges, the reduction for the bending of the members (SIA 265:2012, 5.3.6.2.2).

Fatigue, earthquake and fire.

### Nails in the timber

#### Nails in the timber – GZT

**Component along the member, from N and M** *(by default)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{30\,\mathrm{kN}}{24} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{76000\,\mathrm{mm}^{2}} = 1.25\,\mathrm{kN}
$$

**Component across the member, from V and M** *(by default)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{24} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{76000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Force at the most utilised position, for two nails**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(1.25\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 1.25\,\mathrm{kN}
$$

**This is how deep a nail goes into the timber**

$$
s = l - t_L = 100\,\mathrm{mm} - 40\,\mathrm{mm} = 60\,\mathrm{mm}
$$

**The same in every direction to the grain** *(SIA 265:2012, 6.4.2.1.1, table 22)*

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} = 92 \cdot \left(4\right)^{1.7} = 971\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Several one behind the other each carry less** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{40\,\mathrm{mm}}{10 \cdot 4\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.871
\end{aligned}
$$

**Resistance of one position: two nails, one from each side** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d} = 2 \cdot 1 \cdot 0.871 \cdot 971\,\mathrm{N} = 1.69\,\mathrm{kN}
$$

**Force against resistance of one position**

$$
F_{Ed} = 1.25\,\mathrm{kN} \quad \le \quad R_d = 1.69\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{1.69\,\mathrm{kN}}{1.25\,\mathrm{kN}} = 1.35 \quad \Rightarrow \quad \text{satisfied}
$$

### Timber in the connection

#### Timber in the connection – GZT

##### One splice plate

**Cross-section: nails up to 5 mm without predrilling do not weaken it** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 40\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 8000\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 8000\,\mathrm{mm}^{2} = 96\,\mathrm{kN}
$$

**The force acts at the interface: that bends the timber sideways** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 15\,\mathrm{kN} \cdot \frac{40\,\mathrm{mm}}{2} = 0.3\,\mathrm{kNm}
$$

**Bending resistance of the net cross-section, sideways** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{40\,\mathrm{mm} \cdot 8000\,\mathrm{mm}^{2}}{6} = 0.85\,\mathrm{kNm}
$$

**Both together, linearly**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{15\,\mathrm{kN}}{96\,\mathrm{kN}} + \frac{0.3\,\mathrm{kNm}}{0.85\,\mathrm{kNm}} = 0.508
$$

**Embedment strength parallel to the grain, not predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**This is how deep the block goes that tears out** *(by default)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot t_L;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 40\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Its width, beside the nails**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(6 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 80\,\mathrm{mm}
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 10\,\mathrm{kN}
$$

**Its length up to the end grain, beside the nails**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Or in shear, at the bottom and on both sides** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(80\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 24.1\,\mathrm{kN}
\end{aligned}
$$

##### The member

**Cross-section: nails up to 5 mm without predrilling do not weaken it** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 100\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 20000\,\mathrm{mm}^{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 20000\,\mathrm{mm}^{2} = 240\,\mathrm{kN}
$$

**Embedment strength parallel to the grain, not predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**This is how deep the block goes that tears out on each side** *(by default)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 60\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Its width, beside the nails**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(6 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 80\,\mathrm{mm}
$$

**Both blocks hold at the back in tension** *(by default)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 2 \cdot 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 20\,\mathrm{kN}
$$

**Its length up to the end grain, beside the nails**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Or in shear, at the bottom and on both sides** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(80\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 48.2\,\mathrm{kN}
\end{aligned}
$$

**Degree of compliance**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{24.1\,\mathrm{kN}}{15\,\mathrm{kN}} = 1.61 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

##### One splice plate

##### The member

No action → no verification.

### Joist hanger: Secondary girder in a joist hanger

**Width of the secondary girder**

$$
b = 100\,\mathrm{mm}
$$

**Height of the secondary girder**

$$
h = 200\,\mathrm{mm}
$$

**Width of the main girder**

$$
b_2 = 140\,\mathrm{mm}
$$

**Height of the main girder**

$$
h_2 = 240\,\mathrm{mm}
$$

**From the top of the main girder to the top of the secondary girder**

$$
o = 0\,\mathrm{mm}
$$

**Height of the joist hanger, from its seat**

$$
h_S = 150\,\mathrm{mm}
$$

**From the bottom of the secondary girder to the highest nail**

$$
z_o = 130\,\mathrm{mm}
$$

**From the bottom of the secondary girder to the lowest nail**

$$
z_u = 20\,\mathrm{mm}
$$

**Resistance to a downward load** *(by default)*

$$
R_{ab,k} = 20\,\mathrm{kN}
$$

**Resistance to uplift** *(by default)*

$$
R_{auf,k} = 0\,\mathrm{kN}
$$

**Resistance to tension along the secondary girder** *(by default)*

$$
R_{N,k} = 0\,\mathrm{kN}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

#### Shape

Secondary girder 100 × 200 mm of GL24h, with its end in a joist hanger on a main girder 140 × 240 mm of GL24h. V and N act in the joint.

The hanger is 150 mm high, its nails sit 20 to 130 mm above the bottom of the secondary girder.

> **Assumption:** What the supplier of the hanger specifies applies (SIA 265:2012, 8.6): its resistances include the metal, the nails and the pressure on the seat of the hanger.

#### Not verified

Whether nails, timbers and installation are as the data sheet of the hanger requires.

The main girder in torsion: the secondary girder hangs on one side only.

A force sideways on the secondary girder.

The timbers beside the connection, including the shear force in the secondary girder.

Fatigue, earthquake and fire.

### Metal connector per data sheet

#### Metal connector per data sheet – GZT

Resistances according to: angenommen, für das Beispiel.

**What the hanger carries downwards** *(SIA 265:2012, 2.2.1, (1); table 1)*

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7} = \frac{1 \cdot 20\,\mathrm{kN}}{1.7} = 11.76\,\mathrm{kN}
$$

**Force against resistance**

$$
V_{Ed} = 8\,\mathrm{kN} \quad \le \quad R_{ab,d} = 11.76\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Rp,\text{GZT}} = \frac{R_{ab,d}}{V_{Ed}} = \frac{11.76\,\mathrm{kN}}{8\,\mathrm{kN}} = 1.47 \quad \Rightarrow \quad \text{satisfied}
$$

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – GZT

##### The main girder

**From the loaded edge to the furthest fastener** *(SIA 265:2012, Annex D.2, (140))*

$$
a = 170\,\mathrm{mm}
$$

**Share of the depth**

$$
a/h = \frac{a}{h_2} = \frac{170\,\mathrm{mm}}{240\,\mathrm{mm}} = 0.708
$$

> **Assumption:** From a/h = 0.7 no strengthening against tension perpendicular to the grain is needed (as specified, inferred from Annex D.2).

The connection extends over 71 % of the height: from 70 % on no strengthening is needed.

### Compression between the timbers

#### Compression between the timbers – GZT

No action → no verification.

### Angle brackets: Beam with two angle brackets

**Width of the upper timber**

$$
b = 100\,\mathrm{mm}
$$

**Height of the upper timber**

$$
h = 200\,\mathrm{mm}
$$

**Resistance of the strengthening against tension perpendicular to the grain, as a design value**

$$
R_{90,d} = 5\,\mathrm{kN}
$$

**Width of the lower timber**

$$
b_2 = 140\,\mathrm{mm}
$$

**Height of the lower timber**

$$
h_2 = 200\,\mathrm{mm}
$$

**From the joint between the timbers to the highest nail**

$$
z_o = 80\,\mathrm{mm}
$$

**How deep the nails reach into the lower timber from above**

$$
z_u = 60\,\mathrm{mm}
$$

**Resistance of one angle bracket to uplift** *(by default)*

$$
R_{auf,k} = 6\,\mathrm{kN}
$$

**Resistance of one angle bracket along the upper timber** *(by default)*

$$
R_{H,k} = 4\,\mathrm{kN}
$$

**Coefficient for the moisture content of timber** *(SIA 265:2012, 3.2.1.3, table 4)*

$$
\eta_w = 1
$$

#### Shape

On top 100 × 200 mm of GL24h, across 140 × 200 mm of GL24h, held by 2 angle brackets. V and N act in the joint.

> **Assumption:** What the supplier of the angle bracket specifies applies (SIA 265:2012, 8.6): its resistances include the metal and the nails. Where the upper timber presses down, this goes from timber to timber.

#### Not verified

Whether nails, timbers and installation are as the data sheet of the angle bracket requires.

A force sideways on the upper timber.

The tension perpendicular to the grain in the lower timber due to the force along the upper one.

The timbers beside the connection.

Fatigue, earthquake and fire.

### Metal connector per data sheet

#### Metal connector per data sheet – Full load

No action → no verification.

#### Metal connector per data sheet – Wind uplift

Resistances according to: angenommen, für das Beispiel.

**What one angle bracket holds against uplift** *(SIA 265:2012, 2.2.1, (1); table 1)*

$$
R_{auf,d} = \frac{\eta_w \cdot R_{auf,k}}{1.7} = \frac{1 \cdot 6\,\mathrm{kN}}{1.7} = 3.53\,\mathrm{kN}
$$

**All parts together** *(by default)*

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d} = 2 \cdot 3.53\,\mathrm{kN} = 7.06\,\mathrm{kN}
$$

**What one angle bracket holds along the upper timber** *(SIA 265:2012, 2.2.1, (1); table 1)*

$$
R_{H,d} = \frac{\eta_w \cdot R_{H,k}}{1.7} = \frac{1 \cdot 4\,\mathrm{kN}}{1.7} = 2.35\,\mathrm{kN}
$$

**All parts together** *(by default)*

$$
R_{H,d,ges} = 2 \cdot R_{H,d} = 2 \cdot 2.35\,\mathrm{kN} = 4.71\,\mathrm{kN}
$$

**How much of the resistance both directions use together** *(by default)*

$$
n = \frac{V_{Ed}}{R_{auf,d,ges}} + \frac{N_{Ed}}{R_{H,d,ges}} = \frac{4\,\mathrm{kN}}{7.06\,\mathrm{kN}} + \frac{1\,\mathrm{kN}}{4.71\,\mathrm{kN}} = 0.78
$$

**Both directions together**

$$
n = 0.78 \quad \le \quad 1 = 1
$$

**Degree of compliance**

$$
\alpha_{Rp,\text{Wind hebt ab}} = \frac{1}{n} = \frac{1}{0.78} = 1.28 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Wind uplift (smallest degree of compliance).

### Tension perpendicular to the grain in the timber

#### Tension perpendicular to the grain in the timber – Full load

No action → no verification.

#### Tension perpendicular to the grain in the timber – Wind uplift

##### The upper timber

**From the loaded edge to the furthest fastener** *(SIA 265:2012, Annex D.2, (140))*

$$
a = 80\,\mathrm{mm}
$$

**Share of the depth**

$$
a/h = \frac{a}{h} = \frac{80\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.4
$$

**What the connection brings perpendicular to the grain**

$$
F_{90,Ed} = 4\,\mathrm{kN}
$$

**Of this, the part that splits the timber** *(SIA 265:2012, Annex D.2, (140))*

$$
\begin{aligned}
  F_{t,90,Ed} &= \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed} \\
  &= \left(1 - 3 \cdot \left(0.4\right)^{2} + 2 \cdot \left(0.4\right)^{3}\right) \cdot 4\,\mathrm{kN} \\
  &= 2.59\,\mathrm{kN}
\end{aligned}
$$

**Tension perpendicular to the grain against the strengthening**

$$
F_{t,90,Ed} = 2.59\,\mathrm{kN} \quad \le \quad R_{90,d} = 5\,\mathrm{kN}
$$

##### The lower timber

**From the loaded edge to the furthest fastener** *(SIA 265:2012, Annex D.2, (140))*

$$
a = 60\,\mathrm{mm}
$$

**Share of the depth**

$$
a/h = \frac{a}{h_2} = \frac{60\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.3
$$

**What the connection brings perpendicular to the grain**

$$
F_{90,Ed} = 4\,\mathrm{kN}
$$

**Of this, the part that splits the timber** *(SIA 265:2012, Annex D.2, (140))*

$$
\begin{aligned}
  F_{t,90,Ed} &= \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed} \\
  &= \left(1 - 3 \cdot \left(0.3\right)^{2} + 2 \cdot \left(0.3\right)^{3}\right) \cdot 4\,\mathrm{kN} \\
  &= 3.14\,\mathrm{kN}
\end{aligned}
$$

**Tension perpendicular to the grain against the strengthening**

$$
F_{t,90,Ed} = 3.14\,\mathrm{kN} \quad \le \quad R_{90,d} = 5\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Ft90,\text{Wind hebt ab}} = \frac{R_{90,d}}{F_{t,90,Ed}} = \frac{5\,\mathrm{kN}}{3.14\,\mathrm{kN}} = 1.59 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Wind uplift (smallest degree of compliance).

### Compression between the timbers

#### Compression between the timbers – Full load

**What presses the timbers together**

$$
N_{K,Ed} = 12\,\mathrm{kN}
$$

**What the contact area carries, compressed perpendicular to the grain** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot h_K = 1 \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot 100\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 26.6\,\mathrm{kN}
$$

**Compression against resistance**

$$
N_{K,Ed} = 12\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 26.6\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Nc,\text{Volle Last}} = \frac{R_{c,90,d}}{N_{K,Ed}} = \frac{26.6\,\mathrm{kN}}{12\,\mathrm{kN}} = 2.22 \quad \Rightarrow \quad \text{satisfied}
$$

#### Compression between the timbers – Wind uplift

No action → no verification.

Governing: Full load (smallest degree of compliance).

### Girder on concrete: Girder on the wall

**Length of the bearing plate, along the girder**

$$
l_p = 150\,\mathrm{mm}
$$

**Width of the bearing plate, across the girder**

$$
b_p = 200\,\mathrm{mm}
$$

**Thickness of the bearing plate**

$$
t = 20\,\mathrm{mm}
$$

**How far the girder continues behind the bearing plate**

$$
ü = 0\,\mathrm{mm}
$$

**Thickness of the mortar joint** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 20\,\mathrm{mm}
$$

**Compressive strength of the mortar, characteristic** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Distance of the bearing plate from the front edge of the concrete**

$$
a_R = 40\,\mathrm{mm}
$$

**Depth of the concrete, along the girder**

$$
d = 250\,\mathrm{mm}
$$

**Width of the concrete, across the girder**

$$
B = 1000\,\mathrm{mm}
$$

**Height of the concrete below the bearing plate**

$$
H = 1000\,\mathrm{mm}
$$

**Friction coefficient between bearing plate and mortar** *(by default)*

$$
\mu = 0.2
$$

#### Shape

IPE 300 on a bearing plate 150 × 200 × 20 mm, on 20 mm of mortar. V is the support reaction, positive downwards; N acts along the girder.

**Depth of the concrete with the bearing plate in its middle** *(by default)*

$$
\begin{aligned}
  d_c &= l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right] \\
  &= 150\,\mathrm{mm} + 2 \cdot \min\left[40\,\mathrm{mm};\ 250\,\mathrm{mm} - 40\,\mathrm{mm} - 150\,\mathrm{mm}\right] \\
  &= 230\,\mathrm{mm}
\end{aligned}
$$

**Side of the distribution area** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[d_c;\ H\right] = \min\left[230\,\mathrm{mm};\ 1000\,\mathrm{mm}\right] = 0.23\,\mathrm{m}
$$

**Area of the bearing plate**

$$
A_{c0} = 0.03\,\mathrm{m}^{2}
$$

**Distribution area, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
A_{c1} = 0.064\,\mathrm{m}^{2}
$$

**Local pressure coefficient** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.064\,\mathrm{m}^{2}}{0.03\,\mathrm{m}^{2}}}\right]\right] = 1.465
$$

> **Assumption:** The splitting forces below the bearing plate are taken by transverse compression or reinforcement, as 4.2.1.11 requires.

**Compressive strength of the mortar, calculated like concrete** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Permitted pressure under the base plate: concrete or mortar** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[1.465 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**This far beside the web the flange and the bearing plate press together, elastic** *(by default)*

$$
\begin{aligned}
  c_w &= \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}} \\
  &= \sqrt{\frac{\left(10.7\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} + \left(20\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 55.9\,\mathrm{mm}
\end{aligned}
$$

**This far beside the flange the bearing plate presses alone, elastic** *(by default)*

$$
c_p = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 20\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 49.3\,\mathrm{mm}
$$

**Width over which the bearing plate presses** *(by default)*

$$
\begin{aligned}
  b_{eff} &= \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right] \\
  &= \min\left[200\,\mathrm{mm};\ 7.1\,\mathrm{mm} + 2 \cdot 55.9\,\mathrm{mm};\ 150\,\mathrm{mm} + 2 \cdot 49.3\,\mathrm{mm}\right] \\
  &= 118.9\,\mathrm{mm}
\end{aligned}
$$

**Length over which it presses: the girder rotates and presses more at the front** *(by default)*

$$
l_{eff} = \frac{2}{3} \cdot l_p = \frac{2}{3} \cdot 150\,\mathrm{mm} = 100\,\mathrm{mm}
$$

**Width over which the web helps carry, up to the end of the girder** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
\begin{aligned}
  b_w &= l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right] \\
  &= 100\,\mathrm{mm} + 5 \cdot 10.7\,\mathrm{mm} + \min\left[5 \cdot 10.7\,\mathrm{mm};\ 150\,\mathrm{mm} - 100\,\mathrm{mm} + 0\,\mathrm{mm}\right] \\
  &= 203.5\,\mathrm{mm}
\end{aligned}
$$

**The web, until it yields** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_w \cdot t_w \cdot f_{yd} = 203.5\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 488.5\,\mathrm{kN}
$$

**Factor for the slenderness of the flange** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b / 2}{5 \cdot t_f}};\ 1.25\right] = \min\left[\sqrt[4]{\frac{150\,\mathrm{mm} / 2}{5 \cdot 10.7\,\mathrm{mm}}};\ 1.25\right] = 1.088
$$

**Factor for the slenderness of the web** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_w}{h - t_f}};\ 1\right] = \max\left[\sqrt{\frac{60 \cdot 7.1\,\mathrm{mm}}{300\,\mathrm{mm} - 10.7\,\mathrm{mm}}};\ 1\right] = 1.213
$$

**Factor for the length over which the force acts** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{l_{eff}}{h - t_f};\ 1.5\right] = \min\left[1 + \frac{100\,\mathrm{mm}}{300\,\mathrm{mm} - 10.7\,\mathrm{mm}};\ 1.5\right] = 1.346
$$

**At the end of the girder a part applies: half at the edge, all of it from half its height on** *(SIA 263:2013, 4.6.3.2)*

$$
k_E = 0.833
$$

**The web, until it buckles** *(SIA 263:2013, 4.6.3.1, (15))*

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot k_E \\
  &= \frac{0.5 \cdot \left(7.1\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10.7\,\mathrm{mm}}{7.1\,\mathrm{mm}}} \cdot 1.088 \cdot 1.213 \cdot 1.346 \cdot 0.833 \\
  &= 376.7\,\mathrm{kN}
\end{aligned}
$$

> **Assumption:** The girder ends here: its flange has no longitudinal stress above the support. It has no stiffeners.

#### Not verified

The girder itself: bending, shear force and lateral-torsional buckling. At the support, something must keep it from twisting.

How the girder is fixed to the bearing plate, for example with two welds. A force along it must pass there too.

The concrete itself: the load beside the middle of the wall, the reinforcement against splitting, and the spalling of the edge in front of the bearing plate.

A force across the girder.

Fatigue, earthquake and fire.

### Pressure under the bearing plate

#### Pressure under the bearing plate – GZT

**What the area pressing under the bearing plate carries** *(by default)*

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd} = 100\,\mathrm{mm} \cdot 118.9\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 220.7\,\mathrm{kN}
$$

**Support reaction against resistance**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad R_{P,Rd} = 220.7\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{N,\text{GZT}} = \frac{R_{P,Rd}}{A_{Ed}} = \frac{220.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.21 \quad \Rightarrow \quad \text{satisfied}
$$

### Web above the support

#### Web above the support – GZT

**Until the web yields**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad F_{w,Rd} = 488.5\,\mathrm{kN}
$$

**Until the web buckles**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad F_{D,Rd} = 376.7\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{Fcw,\text{GZT}} = \frac{F_{D,Rd}}{A_{Ed}} = \frac{376.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 3.77 \quad \Rightarrow \quad \text{satisfied}
$$

### Force along the girder

#### Force along the girder – GZT

**Friction under the bearing plate, with the support reaction of this combination** *(by default)*

$$
H_{Rd} = \mu \cdot A_{Ed} = 0.2 \cdot 100\,\mathrm{kN} = 20\,\mathrm{kN}
$$

**Force along against friction**

$$
H_{Ed} = 5\,\mathrm{kN} \quad \le \quad H_{Rd} = 20\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{V,\text{GZT}} = \frac{H_{Rd}}{H_{Ed}} = \frac{20\,\mathrm{kN}}{5\,\mathrm{kN}} = 4.00 \quad \Rightarrow \quad \text{satisfied}
$$

### Console: Corbel on the column

**How far the corbel sticks out from the column**

$$
l_K = 300\,\mathrm{mm}
$$

**Depth of the corbel at the column**

$$
h = 400\,\mathrm{mm}
$$

**Depth of the corbel at the front**

$$
h_v = 250\,\mathrm{mm}
$$

**Width of the corbel**

$$
b = 300\,\mathrm{mm}
$$

**Thickness of the column, in the direction of the corbel**

$$
h_S = 400\,\mathrm{mm}
$$

**Distance of the load from the column**

$$
a_c = 150\,\mathrm{mm}
$$

**Length of the bearing plate, in the direction of the corbel**

$$
l_P = 150\,\mathrm{mm}
$$

**Width of the bearing plate, across the corbel**

$$
b_P = 200\,\mathrm{mm}
$$

**Bars of the tie**

$$
n = 4
$$

**Diameter of the bars of the tie**

$$
\varnothing = 14\,\mathrm{mm}
$$

**Cover of the tie, at the top, side and front**

$$
c = 35\,\mathrm{mm}
$$

**Length of the bars in the column**

$$
l_S = 350\,\mathrm{mm}
$$

#### Shape

A corbel projecting 300 mm from the column, 400 mm deep and 300 mm wide. V is the load on the bearing plate, positive downwards; N acts horizontally at the surface of the corbel.

**Depth from the tie to the bottom**

$$
d = h - c - \frac{\varnothing}{2} = 400\,\mathrm{mm} - 35\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 358\,\mathrm{mm}
$$

> **Assumption:** The load goes down into the column through an inclined strut; at the top the tie holds it.

> **Assumption:** N counts in both directions as a pull away from the column.

> **Assumption:** The tie lies at the top and has moderate bond.

#### Not verified

The column: its moment from the load beside its axis, how the tie is turned inside it, and its stirrups.

The horizontal stirrups that hold the strut together: usual is a total of at least a quarter of the tie, spread over the depth below it.

The spalling of the corner in front of the bearing plate and, where the bars are bent, the concrete inside the bend.

The crack width. How the load gets onto the bearing plate, and a force across the corbel.

Fatigue, earthquake and fire.

### Pressure at the bearing plate

#### Pressure at the bearing plate – GZT

**Strength at the bearing plate: the tie crosses the compression at a right angle** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,L} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the concrete at the bearing plate carries**

$$
F_{Rd} = l_P \cdot b_P \cdot f_{c,L} = 150\,\mathrm{mm} \cdot 200\,\mathrm{mm} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} = 480\,\mathrm{kN}
$$

**Load against resistance**

$$
F_{Ed} = 250\,\mathrm{kN} \quad \le \quad F_{Rd} = 480\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{N,\text{GZT}} = \frac{F_{Rd}}{F_{Ed}} = \frac{480\,\mathrm{kN}}{250\,\mathrm{kN}} = 1.92 \quad \Rightarrow \quad \text{satisfied}
$$

### Inclined strut

#### Inclined strut – GZT

**Strength of the strut: reinforcement crosses it obliquely** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd} = 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 11\,\mathrm{N}/\mathrm{mm}^{2}
$$

**This wide the strut presses into the column at the bottom** *(by default)*

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}} = \frac{250\,\mathrm{kN}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}} = 75.8\,\mathrm{mm}
$$

**Lever arm of the load to the middle of this pressure** *(by default)*

$$
\begin{aligned}
  a &= a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 150\,\mathrm{mm} + \frac{75.8\,\mathrm{mm}}{2} + \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \frac{50\,\mathrm{kN}}{250\,\mathrm{kN}} \\
  &= 196.3\,\mathrm{mm}
\end{aligned}
$$

**This deep it presses horizontally at the other end** *(by default)*

$$
\begin{aligned}
  y &= d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}} \\
  &= 358\,\mathrm{mm} - \sqrt{\left(358\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 250\,\mathrm{kN} \cdot 196.3\,\mathrm{mm}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 44.3\,\mathrm{mm}
\end{aligned}
$$

**Lever arm of the internal forces** *(by default)*

$$
z = d - \frac{y}{2} = 358\,\mathrm{mm} - \frac{44.3\,\mathrm{mm}}{2} = 335.9\,\mathrm{mm}
$$

**Inclination of the strut to the horizontal**

$$
\theta = \arctan\left[\frac{z}{a}\right] = \arctan\left[\frac{335.9\,\mathrm{mm}}{196.3\,\mathrm{mm}}\right] = 59.7{}^{\circ}
$$

**Compression in the strut**

$$
D_{Ed} = \frac{F_{Ed}}{\sin \theta} = \frac{250\,\mathrm{kN}}{\sin 59.7{}^{\circ}} = 289.6\,\mathrm{kN}
$$

**Thickness of the strut at the bearing plate, with the tie in the middle of the node** *(by default)*

$$
\begin{aligned}
  w_S &= l_P \cdot \sin \theta + 2 \cdot \left(h - d\right) \cdot \cos \theta \\
  &= 150\,\mathrm{mm} \cdot \sin 59.7{}^{\circ} + 2 \cdot \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \cos 59.7{}^{\circ} \\
  &= 171.9\,\mathrm{mm}
\end{aligned}
$$

**Its width: in the node it spreads 1 : 2** *(by default)*

$$
\begin{aligned}
  b_S &= \min\left[b;\ b_P + 2 \cdot \left(h - d\right)\right] \\
  &= \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right)\right] \\
  &= 284\,\mathrm{mm}
\end{aligned}
$$

**What the strut carries** *(SIA 262:2025, 4.2.1.7)*

$$
D_{Rd} = w_S \cdot b_S \cdot f_{c,S} = 171.9\,\mathrm{mm} \cdot 284\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2} = 537\,\mathrm{kN}
$$

**Compression against resistance of the strut**

$$
D_{Ed} = 289.6\,\mathrm{kN} \quad \le \quad D_{Rd} = 537\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{D,\text{GZT}} = \frac{D_{Rd}}{D_{Ed}} = \frac{537\,\mathrm{kN}}{289.6\,\mathrm{kN}} = 1.85 \quad \Rightarrow \quad \text{satisfied}
$$

### Tie

#### Tie – GZT

**Strength of the strut: reinforcement crosses it obliquely** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd} = 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 11\,\mathrm{N}/\mathrm{mm}^{2}
$$

**This wide the strut presses into the column at the bottom** *(by default)*

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}} = \frac{250\,\mathrm{kN}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}} = 75.8\,\mathrm{mm}
$$

**Lever arm of the load to the middle of this pressure** *(by default)*

$$
\begin{aligned}
  a &= a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 150\,\mathrm{mm} + \frac{75.8\,\mathrm{mm}}{2} + \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \frac{50\,\mathrm{kN}}{250\,\mathrm{kN}} \\
  &= 196.3\,\mathrm{mm}
\end{aligned}
$$

**This deep it presses horizontally at the other end** *(by default)*

$$
\begin{aligned}
  y &= d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}} \\
  &= 358\,\mathrm{mm} - \sqrt{\left(358\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 250\,\mathrm{kN} \cdot 196.3\,\mathrm{mm}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 44.3\,\mathrm{mm}
\end{aligned}
$$

**Lever arm of the internal forces** *(by default)*

$$
z = d - \frac{y}{2} = 358\,\mathrm{mm} - \frac{44.3\,\mathrm{mm}}{2} = 335.9\,\mathrm{mm}
$$

**Tension in the tie, plus the force along** *(by default)*

$$
\begin{aligned}
  T_{Ed} &= F_{Ed} \cdot \max\left[\frac{a}{z};\ 0.4\right] + H_{Ed} \\
  &= 250\,\mathrm{kN} \cdot \max\left[\frac{196.3\,\mathrm{mm}}{335.9\,\mathrm{mm}};\ 0.4\right] + 50\,\mathrm{kN} \\
  &= 196.1\,\mathrm{kN}
\end{aligned}
$$

**Area of the tie**

$$
A_s = n \cdot \frac{\pi \cdot \left(\varnothing\right)^{2}}{4} = 4 \cdot \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4} = 616\,\mathrm{mm}^{2}
$$

**What the bars hold**

$$
T_{Rd} = A_s \cdot f_{yd} = 616\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 267.7\,\mathrm{kN}
$$

**Tension against resistance of the bars**

$$
T_{Ed} = 196.1\,\mathrm{kN} \quad \le \quad T_{Rd} = 267.7\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{T,\text{GZT}} = \frac{T_{Rd}}{T_{Ed}} = \frac{267.7\,\mathrm{kN}}{196.1\,\mathrm{kN}} = 1.37 \quad \Rightarrow \quad \text{satisfied}
$$

### Anchorage of the tie

#### Anchorage of the tie – GZT

**Tension in the tie, as derived there**

$$
T_{Ed} = 196.1\,\mathrm{kN}
$$

**Steel stress in the tie**

$$
\sigma_{sd} = \frac{T_{Ed}}{A_s} = \frac{196.1\,\mathrm{kN}}{616\,\mathrm{mm}^{2}} = 318\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Clear spacing of the bars**

$$
c_s = \frac{b - 2 \cdot c - n \cdot \varnothing}{n - 1} = \frac{300\,\mathrm{mm} - 2 \cdot 35\,\mathrm{mm} - 4 \cdot 14\,\mathrm{mm}}{4 - 1} = 58\,\mathrm{mm}
$$

**Calculated concrete cover** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 58\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 14\,\mathrm{mm}\right] \\
  &= 29\,\mathrm{mm}
\end{aligned}
$$

**Anchorage length of a straight bar** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.2 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.2 \cdot 14 \cdot \left(\frac{318}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{14}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 14}{29}\right)^{1/2};\ 10 \cdot 14\right] \\
  &= 363\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**With a hook at the end: 15 diameters shorter** *(SIA 262:2025, 5.2.5.8)*

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right] \\
  &= \max\left[363\,\mathrm{mm} - 15 \cdot 14\,\mathrm{mm};\ 10 \cdot 14\,\mathrm{mm}\right] \\
  &= 153\,\mathrm{mm}
\end{aligned}
$$

##### In the corbel

**From the inner edge of the bearing plate to the end of the bars** *(by default)*

$$
l_{vorh} = l_K - a_c + \frac{l_P}{2} - c = 300\,\mathrm{mm} - 150\,\mathrm{mm} + \frac{150\,\mathrm{mm}}{2} - 35\,\mathrm{mm} = 190\,\mathrm{mm}
$$

**Required length against length of the bars**

$$
l_{b,h} = 153\,\mathrm{mm} \quad \le \quad l_{vorh} = 190\,\mathrm{mm}
$$

##### In the column

**Required length against length of the bars**

$$
l_{b,h} = 153\,\mathrm{mm} \quad \le \quad l_S = 350\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{l,\text{GZT}} = \frac{l_{vorh}}{l_{b,h}} = \frac{190\,\mathrm{mm}}{153\,\mathrm{mm}} = 1.24 \quad \Rightarrow \quad \text{satisfied}
$$

### Bearing capacity failure: Fundament Stütze

**Angle of internal friction, characteristic, “Gravel, sandy”**

$$
\varphi'_k = 32{}^{\circ}
$$

**Partial factor for the angle of internal friction** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angle of internal friction, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

**Cohesion, characteristic, “Gravel, sandy”**

$$
c'_k = 0\,\mathrm{kPa}
$$

**Partial factor for cohesion** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_c = 1.5
$$

**Cohesion, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{0\,\mathrm{kPa}}{1.5} = 0\,\mathrm{kPa}
$$

**Volume load of the soil, without partial factor, “Gravel, sandy”** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the soil below the groundwater, saturated, “Gravel, sandy”** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_g = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the groundwater, “Water”**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the soil under buoyancy**

$$
\gamma' = \gamma_g - \gamma_w = 22\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 12\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Permanent surcharge beside the foundation** *(ch. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Width of the foundation**

$$
b = 2\,\mathrm{m}
$$

**Length of the foundation**

$$
L = 2.5\,\mathrm{m}
$$

**Depth of the highest groundwater table below terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 5\,\mathrm{m}
$$

**Depth of the foundation base below terrain**

$$
t = 1.2\,\mathrm{m}
$$

**Inclination of the foundation base**

$$
\alpha = 0{}^{\circ}
$$

**Inclination of the terrain**

$$
\beta = 0{}^{\circ}
$$

**Resistance factor for bearing capacity failure and sliding** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Bearing capacity failure

**Extended bearing capacity failure formula** *(ch. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

> **Note:** General shear. Under pad and strip footings, flexible slabs and construction works without sufficient stiffness, the book advises assuming local shear or calculating with a width of about b/2: there the soil can fail on both sides at once (ch. 9.2.7).

#### Bearing capacity factors

**Bearing capacity factor for the lateral surcharge** *(ch. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 27.51{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) = 13.95
$$

**Bearing capacity factor for cohesion** *(ch. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{13.95 - 1}{\tan 27.51{}^{\circ}} = 24.86
$$

**Bearing capacity factor for the weight of the sliding mass** *(ch. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(13.95 - 1\right) \cdot \tan 27.51{}^{\circ} = 12.14
$$

#### Sliding mass and groundwater

**Extent of the sliding mass** *(ch. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 27.51{}^{\circ}} \\
  &= 7.47\,\mathrm{m}
\end{aligned}
$$

**Depth of the sliding mass** *(ch. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 27.51{}^{\circ}}{2 \cos\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \tan 27.51{}^{\circ}} \\
  &= 2.92\,\mathrm{m}
\end{aligned}
$$

> **Assumption:** The soil is uniform down to H\_Gl below the foundation base, as the book assumes (ch. 9.2.10). For layered soil, SIA 267:2013, 8.4.4.1, allows cautiously averaged values over the layers affected by the failure.

**Overburden at the level of the foundation base, groundwater deeper** *(ch. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed} = 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.2\,\mathrm{m} + 0\,\mathrm{kPa} = 25.2\,\mathrm{kPa}
$$

**Distance of the groundwater below the foundation base** *(ch. 9.2.8)*

$$
T = t_1 - t = 5\,\mathrm{m} - 1.2\,\mathrm{m} = 3.8\,\mathrm{m}
$$

**Case 3: groundwater below the sliding mass**

$$
T = 3.8\,\mathrm{m} \quad \ge \quad H_{Gl} = 2.92\,\mathrm{m}
$$

**Volume load in the sliding mass, above water** *(ch. 9.2.8)*

$$
\gamma_G = \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Shape, depth, terrain and base

**Shape factor for cohesion** *(ch. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \frac{13.95}{24.86} = 1.45
$$

**Shape factor for the lateral surcharge** *(ch. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \tan 27.51{}^{\circ} = 1.42
$$

**Shape factor for the weight of the sliding mass** *(ch. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L} = 1 - 0.4 \cdot \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} = 0.68
$$

**Angle of the embedment depth, in degrees** *(ch. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1.2\,\mathrm{m}}{2\,\mathrm{m}} = 31{}^{\circ}
$$

**Depth factor for cohesion** *(ch. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 31 = 1.22 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Depth factor for the lateral surcharge** *(ch. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 27.51{}^{\circ} \cdot \left(1 - \sin 27.51{}^{\circ}\right)^{2} \cdot 31 \\
  &= 1.16 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Depth factor for the weight of the sliding mass** *(ch. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Terrain inclination factor for cohesion** *(ch. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Terrain inclination factor for the surcharge and the sliding mass** *(ch. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

The same factor applies to the weight of the sliding mass: g\_γ = g\_q.

**Base inclination factor for cohesion** *(ch. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Base inclination factor for the lateral surcharge** *(ch. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Base inclination factor for the weight of the sliding mass** *(ch. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Assumption:** b\_γ with tan φ as in Table 9.2.18 – the text of the chapter says tan α; the table and the formula for b\_q use tan φ.

#### Bearing capacity failure – Tragsicherheit

**Inclination of the load** *(ch. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{150\,\mathrm{kN}}{1500\,\mathrm{kN}} = 5.7{}^{\circ}
$$

**Load inclination factor for the lateral surcharge** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.77
\end{aligned}
$$

**Load inclination factor for cohesion** *(ch. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.77 - \frac{1 - 0.77}{13.95 - 1} = 0.76
$$

**Load inclination factor for the weight of the sliding mass** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.7
\end{aligned}
$$

**Failure stress at the foundation base** *(ch. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 0\,\mathrm{kPa} \cdot 24.86 \cdot 1.45 \cdot 1.22 \cdot 0.76 \cdot 1 \cdot 1 + 25.2\,\mathrm{kPa} \cdot 13.95 \cdot 1.42 \cdot 1.16 \cdot 0.77 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2\,\mathrm{m} \cdot 12.14 \cdot 0.68 \cdot 1 \cdot 0.7 \cdot 1 \cdot 1 \\
  &= 568.8\,\mathrm{kPa}
\end{aligned}
$$

**Bearing capacity failure resistance** *(ch. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R} = \frac{\max\left[0;\ 568.8\,\mathrm{kPa}\right] \cdot 2\,\mathrm{m} \cdot 2.5\,\mathrm{m}}{1.2} = 2369.8\,\mathrm{kN}
$$

**Action against resistance**

$$
N_{Ed} = 1500\,\mathrm{kN} \quad \le \quad N_{Rd} = 2369.8\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{eff,GB,\text{Tragsicherheit}} = \frac{N_{Rd}}{N_{Ed}} = \frac{2369.8\,\mathrm{kN}}{1500\,\mathrm{kN}} = 1.58 \quad \Rightarrow \quad \text{satisfied}
$$

**Base friction angle relative to the angle of internal friction, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Sliding

**Base friction angle, characteristic** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 32{}^{\circ};\ 35^\circ\right] = 32{}^{\circ}
$$

**Base friction angle, design value** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

#### Sliding – Tragsicherheit

**Sliding resistance** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{1500\,\mathrm{kN} \cdot \tan 27.51{}^{\circ}}{1.2} = 650.9\,\mathrm{kN}
$$

**Action against resistance**

$$
T_{Ed} = 150\,\mathrm{kN} \quad \le \quad T_{Rd} = 650.9\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{eff,GL,\text{Tragsicherheit}} = \frac{T_{Rd}}{T_{Ed}} = \frac{650.9\,\mathrm{kN}}{150\,\mathrm{kN}} = 4.34 \quad \Rightarrow \quad \text{satisfied}
$$

### Overturning of the foundation

> **Assumption:** The combination applies to bearing capacity failure, sliding and overturning at once. For overturning it must be formed according to type 1 (SIA 260:2013, table 1): with values according to type 2, e.g. N with 1.35·G, the stabilising axial force would be too large.

#### Overturning – Tragsicherheit

Without a moment the load is centred → no verification.

### Settlement: Fundament Stütze

**Width of the foundation**

$$
B = 2\,\mathrm{m}
$$

**Length of the foundation**

$$
L = 2.5\,\mathrm{m}
$$

**Contact pressure from reloading** *(ch. 8.5)*

$$
q_W = 24\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Contact pressure from first loading** *(ch. 8.5)*

$$
q_E = 196\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Permissible settlement, to be specified for each construction works** *(SIA 267:2013, 8.5.4.1; ch. 8.12)*

$$
s_{zul} = 25\,\mathrm{mm}
$$

**Maximum thickness of a sublayer** *(ch. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Thickness of Layer 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**M\_E value of Layer 1, first loading, “Gravel, sandy”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E value of Layer 1, reloading, “Gravel, sandy”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Thickness of Layer 2**

$$
d_{2} = 3\,\mathrm{m}
$$

**M\_E value of Layer 2, first loading, “Silt, clayey”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,2} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E value of Layer 2, reloading, “Silt, clayey”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,2} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Thickness of Layer 3**

$$
d_{3} = 4\,\mathrm{m}
$$

**M\_E value of Layer 3, first loading, “Moraine”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,3} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E value of Layer 3, reloading, “Moraine”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,3} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Settlement

**Settlement of a sublayer** *(ch. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Influence factor below point K

Rigid foundation: it is calculated at the characteristic point K – there the flexible load settles as much as the rigid foundation settles on average.

**Distance of point K from the corner, along L** *(ch. 8.10, figure 8.15)*

$$
x_K = 0.13 \cdot L = 0.13 \cdot 2.5\,\mathrm{m} = 0.33\,\mathrm{m}
$$

**Distance of point K from the corner, along B** *(ch. 8.10, figure 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Influence factor according to Boussinesq at depth z: the four rectangles meeting at the point** *(ch. 3.7, figure 3.15; Annex, table A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

#### Sublayers

Each layer in sublayers of equal thickness of at most Δz\_max = 0.5 m; J at the top and bottom, averaged (ch. 8.3, table 8.4). z from the foundation base.

**Settlement per sublayer**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $0.00$ | $0.50$ | $1.000$ | $0.654$ | $0.827$ | $0.06$ | $1.35$ |
| Gravel, sandy | $0.50$ | $1.00$ | $0.654$ | $0.438$ | $0.546$ | $0.04$ | $0.89$ |
| Gravel, sandy | $1.00$ | $1.50$ | $0.438$ | $0.332$ | $0.385$ | $0.03$ | $0.63$ |
| Gravel, sandy | $1.50$ | $2.00$ | $0.332$ | $0.260$ | $0.296$ | $0.02$ | $0.48$ |
| Silt, clayey | $2.00$ | $2.50$ | $0.260$ | $0.206$ | $0.233$ | $0.06$ | $1.52$ |
| Silt, clayey | $2.50$ | $3.00$ | $0.206$ | $0.166$ | $0.186$ | $0.05$ | $1.22$ |
| Silt, clayey | $3.00$ | $3.50$ | $0.166$ | $0.135$ | $0.150$ | $0.04$ | $0.98$ |
| Silt, clayey | $3.50$ | $4.00$ | $0.135$ | $0.111$ | $0.123$ | $0.03$ | $0.80$ |
| Silt, clayey | $4.00$ | $4.50$ | $0.111$ | $0.093$ | $0.102$ | $0.03$ | $0.67$ |
| Silt, clayey | $4.50$ | $5.00$ | $0.093$ | $0.078$ | $0.085$ | $0.02$ | $0.56$ |
| Moraine | $5.00$ | $5.50$ | $0.078$ | $0.067$ | $0.072$ | $0.00$ | $0.07$ |
| Moraine | $5.50$ | $6.00$ | $0.067$ | $0.057$ | $0.062$ | $0.00$ | $0.06$ |
| Moraine | $6.00$ | $6.50$ | $0.057$ | $0.050$ | $0.054$ | $0.00$ | $0.05$ |
| Moraine | $6.50$ | $7.00$ | $0.050$ | $0.044$ | $0.047$ | $0.00$ | $0.05$ |
| Moraine | $7.00$ | $7.50$ | $0.044$ | $0.039$ | $0.041$ | $0.00$ | $0.04$ |
| Moraine | $7.50$ | $8.00$ | $0.039$ | $0.034$ | $0.036$ | $0.00$ | $0.04$ |
| Moraine | $8.00$ | $8.50$ | $0.034$ | $0.031$ | $0.032$ | $0.00$ | $0.03$ |
| Moraine | $8.50$ | $9.00$ | $0.031$ | $0.028$ | $0.029$ | $0.00$ | $0.03$ |

**Settlement per layer**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $0.00$ | $2.00$ | $180.0$ | $60.0$ | $0.14$ | $3.36$ | $3.49$ |
| Silt, clayey | $2.00$ | $5.00$ | $45.0$ | $15.0$ | $0.23$ | $5.75$ | $5.98$ |
| Moraine | $5.00$ | $9.00$ | $250.0$ | $100.0$ | $0.02$ | $0.37$ | $0.38$ |

At the bottom of the lowest layer, z = 9.00 m below the foundation base, J = 0.028 of the contact pressure still arrives; below that, the ground is taken as incompressible (ch. 8.4).

#### Settlement against admissible settlement

**Settlement from reloading** *(ch. 8.5)*

$$
s_W = \sum \Delta s_W = 0.4\,\mathrm{mm}
$$

**Settlement from first loading** *(ch. 8.5)*

$$
s_E = \sum \Delta s_E = 9.5\,\mathrm{mm}
$$

**Settlement** *(ch. 8.2, 8.5)*

$$
s = s_W + s_E = 0.4\,\mathrm{mm} + 9.5\,\mathrm{mm} = 9.9\,\mathrm{mm}
$$

**Settlement against admissible settlement**

$$
s = 9.9\,\mathrm{mm} \quad \le \quad s_{zul} = 25\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{25\,\mathrm{mm}}{9.9\,\mathrm{mm}} = 2.54 \quad \Rightarrow \quad \text{satisfied}
$$

### Pile: Pfahl Stütze

**Diameter of the pile** *(SIA 267:2013, 9.5.2.4.7)*

$$
D = 900\,\mathrm{mm}
$$

**Length of the pile**

$$
L = 12\,\mathrm{m}
$$

**Depth of the pile head below the soil surface**

$$
t_K = 1.5\,\mathrm{m}
$$

**Depth of the highest groundwater table below terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_w = 3\,\mathrm{m}
$$

**Conversion factor of the external resistance** *(SIA 267:2013, 9.5.2.2.5, (48))*

$$
\eta_a = 0.7
$$

**Thickness of Layer 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Volume load of Layer 1 above the groundwater, “Fill”**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 1 below the groundwater, “Fill”**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 1, characteristic, “Fill”**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Cohesion of Layer 1, characteristic, “Fill”**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Stiffness modulus of Layer 1, characteristic, “Fill”**

$$
E_{s,k,1} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Shaft friction in Layer 1, characteristic**

$$
q_{s,k,1} = 0\,\mathrm{kPa}
$$

**Thickness of Layer 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Volume load of Layer 2 above the groundwater, “Gravel, sandy”**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 2 below the groundwater, “Gravel, sandy”**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 2, characteristic, “Gravel, sandy”**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Cohesion of Layer 2, characteristic, “Gravel, sandy”**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Stiffness modulus of Layer 2, characteristic, “Gravel, sandy”**

$$
E_{s,k,2} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Earth pressure coefficient at the shaft in Layer 2** *(ch. 12.5)*

$$
K_{2} = 0.44
$$

**Pile–soil friction angle in Layer 2, as a fraction of φ'\_k** *(ch. 12.5)*

$$
k_{\delta,2} = 1
$$

**Thickness of Layer 3**

$$
d_{3} = 15\,\mathrm{m}
$$

**Volume load of Layer 3 above the groundwater, “Moraine”**

$$
\gamma_{3} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 3 below the groundwater, “Moraine”**

$$
\gamma_{g,3} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 3, characteristic, “Moraine”**

$$
\varphi'_{k,3} = 36{}^{\circ}
$$

**Cohesion of Layer 3, characteristic, “Moraine”**

$$
c'_{k,3} = 5\,\mathrm{kPa}
$$

**Stiffness modulus of Layer 3, characteristic, “Moraine”**

$$
E_{s,k,3} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Earth pressure coefficient at the shaft in Layer 3** *(ch. 12.5)*

$$
K_{3} = 0.41
$$

**Pile–soil friction angle in Layer 3, as a fraction of φ'\_k** *(ch. 12.5)*

$$
k_{\delta,3} = 1
$$

**Volume load of the groundwater, “Water”**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### External resistance

#### Shaft

**Perimeter of the pile**

$$
U = \pi \cdot D = \pi \cdot 900\,\mathrm{mm} = 2.827\,\mathrm{m}
$$

**Effective stress from the weight of the soil above, per layer with γ above the groundwater and with γ\_g below it** *(ch. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Drained shaft friction, σ'\_v at the middle of the segment** *(ch. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

The shaft extends from the head at 1.50 m to the toe at 13.50 m below the soil surface; one segment per layer, divided at the groundwater table. Above the head the soil acts only as a surcharge.

**Shaft friction per segment**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $h\ [\mathrm{m}]$ | $\sigma'_v\ [\mathrm{kPa}]$ | $q_{s,k}\ [\mathrm{kPa}]$ | $h \cdot q_{s,k}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $0.50$ | – | $0.0$ | $0.0$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $1.00$ | $48.5$ | $13.3$ | $13.3$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $5.00$ | $89.0$ | $24.5$ | $122.3$ |
| 3: Moräne | $8.00$ | $13.50$ | $5.50$ | $154.8$ | $46.1$ | $253.5$ |

**Shaft resistance** *(ch. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k} = 2.827\,\mathrm{m} \cdot 389.2\,\mathrm{kN}/\mathrm{m} = 1100\,\mathrm{kN}
$$

#### Toe

**Area of the toe**

$$
A_b = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 0.636\,\mathrm{m}^{2}
$$

The toe stands 13.50 m below the soil surface in layer 3, Moraine; it extends a further 9.50 m down.

> **Assumption:** The layer below the toe is thick enough that the toe does not punch through it – the prerequisite for the base resistance (ch. 12.5).

Local shear: before the soil at the toe fails completely, the pile would have to settle considerably. Therefore only 2/3 of φ'\_k and c'\_k count (ch. 9.2.7, 12.5).

> **Assumption:** According to the book, no further safety margin applies to the base resistance; here η\_a and γ\_M,a of the standard apply nonetheless. X is read with φ'\_k, not with 2/3 of it – both by default, not looked up.

**Angle of internal friction for local shear** *(ch. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3} = \tfrac{2}{3} \cdot 36{}^{\circ} = 24{}^{\circ}
$$

**Cohesion for local shear** *(ch. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3} = \tfrac{2}{3} \cdot 5\,\mathrm{kPa} = 3.3\,\mathrm{kPa}
$$

**Bearing capacity factor for the lateral surcharge** *(ch. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi^{*}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi^{*}}{2}\right) = e^{\pi \tan 24{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{24{}^{\circ}}{2}\right) = 9.6
$$

**Bearing capacity factor for cohesion** *(ch. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi^{*}} = \frac{9.6 - 1}{\tan 24{}^{\circ}} = 19.32
$$

**Embedment in the layer at the toe** *(ch. 12.4, figure 12.3)*

$$
h = z_F - z_{o,3} = 13.5\,\mathrm{m} - 8\,\mathrm{m} = 5.5\,\mathrm{m}
$$

**Shape and depth factor, read from φ'\_k and h/D** *(ch. 12.5, figure 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right) = X\left(36{}^{\circ}, \tfrac{5.5\,\mathrm{m}}{900\,\mathrm{mm}}\right) = 2.63
$$

**Effective stress at the toe** *(ch. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u = 190.5\,\mathrm{kPa}
$$

**Base resistance, drained** *(ch. 12.5, figure 12.4)*

$$
\begin{aligned}
  q_{b,k} &= \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X \\
  &= \left(3.3\,\mathrm{kPa} \cdot 19.32 + 190.5\,\mathrm{kPa} \cdot 9.6\right) \cdot 2.63 \\
  &= 4979\,\mathrm{kPa}
\end{aligned}
$$

**Toe resistance** *(ch. 12.5, figure 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k} = 0.636\,\mathrm{m}^{2} \cdot 4979\,\mathrm{kPa} = 3168\,\mathrm{kN}
$$

#### Characteristic external resistance

**External resistance in compression, characteristic** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k} = 3168\,\mathrm{kN} + 1100\,\mathrm{kN} = 4268\,\mathrm{kN}
$$

**External resistance in tension, characteristic: shaft only** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k} = 1100\,\mathrm{kN}
$$

> **Assumption:** In tension, only the shaft carries, with the same shaft friction as in compression – by default, not looked up. A tension pile must carry the tensile force over its whole length (SIA 267:2013, 9.5.3.4.2).

#### Design value in compression

> **Assumption:** η\_a is the limit for “Calculation”. The limit applies if R\_a,k is determined very reliably; otherwise η\_a is smaller (SIA 267:2013, 9.5.2.2.6).

**Resistance factor in compression** *(SIA 267:2013, 9.5.2.2.4, (43))*

$$
\gamma_{M,a} = 1.3
$$

**External resistance in compression, design value** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 4268\,\mathrm{kN}}{1.3} = 2298\,\mathrm{kN}
$$

#### Design value in tension

**Resistance factor in tension** *(SIA 267:2013, 9.5.2.2.4, (44))*

$$
\gamma_{M,a} = 1.6
$$

**External resistance in tension, design value** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d,Z} = \frac{\eta_a \cdot R_{a,k,Z}}{\gamma_{M,a}} = \frac{0.7 \cdot 1100\,\mathrm{kN}}{1.6} = 481\,\mathrm{kN}
$$

#### External resistance – Tragsicherheit

**Action against resistance in compression**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{a,d} = 2298\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{eff,a,\text{Tragsicherheit}} = \frac{R_{a,d}}{N_{Ed}} = \frac{2298\,\mathrm{kN}}{2000\,\mathrm{kN}} = 1.15 \quad \Rightarrow \quad \text{satisfied}
$$

**Number of longitudinal bars**

$$
n = 12
$$

**Diameter of the longitudinal bars**

$$
\varnothing_l = 20\,\mathrm{mm}
$$

**Concrete cover of the spiral**

$$
c = 75\,\mathrm{mm}
$$

**Diameter of the spiral**

$$
\varnothing_w = 10\,\mathrm{mm}
$$

**Pitch of the spiral** *(SIA 267:2013, 9.6.3.2.4)*

$$
s_w = 150\,\mathrm{mm}
$$

**Conversion factor of the internal resistance** *(SIA 267:2013, 9.5.2.4.4, (51); 9.5.2.4.9)*

$$
\eta_i = 0.8
$$

### Internal resistance

The smallest cross-section along the pile is to be entered (SIA 267:2013, 9.5.2.4.5).

#### Cross-section

**Area of the pile cross-section** *(SIA 267:2013, 9.5.2.4.7)*

$$
A_c = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 636173\,\mathrm{mm}^{2}
$$

**Area of the longitudinal reinforcement**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4} = 12 \cdot \frac{\pi \cdot \left(20\,\mathrm{mm}\right)^{2}}{4} = 3770\,\mathrm{mm}^{2}
$$

**Radius of the circle on which the longitudinal bars lie**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2} = \frac{900\,\mathrm{mm}}{2} - 75\,\mathrm{mm} - 10\,\mathrm{mm} - \frac{20\,\mathrm{mm}}{2} = 355\,\mathrm{mm}
$$

The 12 bars lie evenly spaced on this circle; they displace the concrete in which they lie.

**Constitutive law C30/37, Design values: parabola coefficient** *(SIA 262:2025, 4.2.1.6, (27); lower bound 1 by default)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Constitutive law C30/37, Design values: Concrete, parabola-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{beyond the ultimate compressive strain}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{tension, cracked}) \end{cases}
$$

**Constitutive law C30/37, Design values: Values of concrete**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Constitutive law B500B, Design values: Steel, bilinear** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{beyond the ultimate strain}) \end{cases}
$$

**Constitutive law B500B, Design values: Values of the steel**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

#### Material resistance in compression

**Strain at failure in compression, uniform over the cross-section**

$$
\varepsilon = -2\,\text{‰}
$$

**Stress in the steel in compression, absolute value**

$$
\sigma_s = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Stress in the concrete in compression, absolute value**

$$
\sigma_c = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Material resistance in compression: concrete without the bars, plus the bars** *(SIA 267:2013, 9.5.2.4.2)*

$$
\begin{aligned}
  R_{mat,d} &= \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s \\
  &= \left(636173\,\mathrm{mm}^{2} - 3770\,\mathrm{mm}^{2}\right) \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} + 3770\,\mathrm{mm}^{2} \cdot 400\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 14156\,\mathrm{kN}
\end{aligned}
$$

#### Material resistance in tension

**Strain at failure in tension, uniform over the cross-section**

$$
\varepsilon = 45\,\text{‰}
$$

**Stress in the steel in tension, absolute value**

$$
\sigma_s = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

In tension, the concrete carries nothing.

**Material resistance in tension: steel only** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s = 3770\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 1639\,\mathrm{kN}
$$

#### Design value

**Internal resistance in compression, design value** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d} = 0.8 \cdot 14156\,\mathrm{kN} = 11325\,\mathrm{kN}
$$

**Internal resistance in tension, design value** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d,Z} = \eta_i \cdot R_{mat,d,Z} = 0.8 \cdot 1639\,\mathrm{kN} = 1311\,\mathrm{kN}
$$

> **Note:** Flexural buckling is not verified. A slender pile that is not, or only weakly, embedded laterally – in very soft soil, free above the soil surface –, can buckle (SIA 267:2013, 9.5.1.1).

#### Internal resistance – Tragsicherheit

**Action against resistance in compression**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{i,d} = 11325\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{eff,i,\text{Tragsicherheit}} = \frac{R_{i,d}}{N_{Ed}} = \frac{11325\,\mathrm{kN}}{2000\,\mathrm{kN}} = 5.66 \quad \Rightarrow \quad \text{satisfied}
$$

**Conversion factor of the lateral external resistance** *(SIA 267:2013, 9.5.2.3.2; 9.5.2.2.5, (48))*

$$
\eta_{a,tr} = 0.7
$$

**Depth below the soil surface down to which the lateral elastic foundation grows from zero** *(SIA 267:2013, 9.5.4.5)*

$$
t_{red} = 2\,\mathrm{m}
$$

### Stiffness

#### Cross-section

> **Assumption:** The concrete uncracked and without the reinforcement, with E\_cm – by default, not looked up. Once cracked, the pile is softer: the displacements become larger, the moments somewhat smaller.

**Axial stiffness of the pile**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 21388\,\mathrm{MN}
$$

**Flexural stiffness of the pile**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{4}}{64} = 1082.8\,\mathrm{MNm}^{2}
$$

#### Elastic foundation

**Spring on the shaft per metre of pile, for bored piles** *(ch. 12.8, figure 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Lateral elastic foundation, per metre of pile** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Lateral elastic foundation reduced near the soil surface, z from the soil surface** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

> **Assumption:** The standard does not say how the elastic foundation decreases near the soil surface; here linear from zero at the soil surface to the full value at t\_red – by default, not looked up. At the surface, the soil does not hold the pile (ch. 12.10, figure 12.14).

**Springs per layer, characteristic, without reduction**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $E_{s,k}\ [\mathrm{MN/m^2}]$ | $k_l\ [\mathrm{MN/m^2}]$ | $k_s\ [\mathrm{MN/m^3}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $10$ | $0.0$ | $11.1$ |
| 2: Kies, sandig | $2.00$ | $8.00$ | $60$ | $71.3$ | $66.7$ |
| 3: Moräne | $8.00$ | $13.50$ | $120$ | $142.5$ | $133.3$ |

Layer 1: the shaft friction is entered as zero, the shaft does not carry there – no axial spring either. Cassan counts only the layer in which the pile carries (ch. 12.8, figure 12.9).

**Spring at the toe, in layer 3: A\_b · R / D with R = 4.5 · E\_s,k** *(ch. 12.8, figure 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4} = \frac{\pi \cdot 900\,\mathrm{mm} \cdot 4.5 \cdot 120\,\mathrm{MN}/\mathrm{m}^{2}}{4} = 381.7\,\mathrm{MN}/\mathrm{m}
$$

The toe only presses: in tension it has no spring.

#### Springs at the head

**Member on an elastic foundation: axially the settlement w, laterally the displacement y** *(ch. 12.8, figure 12.9; ch. 12.10, figure 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

Solved with finite elements: nodes at every layer boundary and at t\_red, equally spaced in between, with linear shape functions axially and cubic ones laterally; the reduced elastic foundation grows linearly in each element. With the characteristic stiffness modulus (SIA 267:2013, 5.3.2.8), under a test load of 1 MN at the head – the system is linear, every load gives the same spring.

**Length of the elements, at most**

$$
\Delta z = 0.1\,\mathrm{m}
$$

**Settlement of the head under 1 MN compression**

$$
w_0 = 0.913\,\mathrm{mm}
$$

**Axial spring in compression** *(ch. 12.8, figure 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0} = \frac{1\,\mathrm{MN}}{0.913\,\mathrm{mm}} = 1095\,\mathrm{MN}/\mathrm{m}
$$

**Settlement of the head under 1 MN tension**

$$
w_{0,Z} = 1.069\,\mathrm{mm}
$$

**Axial spring in tension** *(ch. 12.8, figure 12.9)*

$$
k_{v,Z} = \frac{1\,\mathrm{MN}}{w_{0,Z}} = \frac{1\,\mathrm{MN}}{1.069\,\mathrm{mm}} = 936\,\mathrm{MN}/\mathrm{m}
$$

**Displacement of the head free to rotate under H = 1 MN**

$$
y_0 = 15.092\,\mathrm{mm}
$$

**Lateral spring, head free to rotate** *(ch. 12.10, figure 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0} = \frac{1\,\mathrm{MN}}{15.092\,\mathrm{mm}} = 66.26\,\mathrm{MN}/\mathrm{m}
$$

**Displacement of the fixed head under H = 1 MN**

$$
y_{0,E} = 6.67\,\mathrm{mm}
$$

**Moment at the fixed head under H = 1 MN**

$$
M_{0,E} = -1.663\,\mathrm{MNm}
$$

**Lateral spring, head fixed** *(ch. 12.10, figure 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}} = \frac{1\,\mathrm{MN}}{6.67\,\mathrm{mm}} = 149.93\,\mathrm{MN}/\mathrm{m}
$$

**Coupling: the moment at the fixed head per displacement** *(ch. 12.10, figure 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}} = \frac{-1.663\,\mathrm{MNm}}{6.67\,\mathrm{mm}} = -249.35\,\mathrm{MN}
$$

**Rotational spring, head not displaced: from k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h} = \frac{\left(-249.35\,\mathrm{MN}\right)^{2}}{149.93\,\mathrm{MN}/\mathrm{m} - 66.26\,\mathrm{MN}/\mathrm{m}} = 743.14\,\mathrm{MNm}/\mathrm{rad}
$$

K\_HH, K\_HM and K\_MM form the stiffness matrix of the head: H = K\_HH · y + K\_HM · θ, M = K\_HM · y + K\_MM · θ. The moment turns in the same sense as H when it acts above the head; K\_HM is therefore negative.

#### Deformations and internal forces per combination

**Stiffness modulus for structural safety: here too little stiffness leads to failure** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

> **Assumption:** γ\_E = 1.5 is the smallest value the standard allows; it requires the value to be set case by case – by default, not looked up.

> **Assumption:** Axial and lateral separately: the axial force does not amplify the bending. If the effect does not grow in proportion to the load, for instance through second-order effects, the standard requires a separate investigation (SIA 267:2013, 9.5.3.4.3) – here by default, not looked up, without it.

**Axial: settlement of the head and force at the toe**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ | $w_0\ [\mathrm{mm}]$ | $N_b\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| Tragsicherheit | $2000$ | $2.46$ | $436$ |

**Lateral: at the head and the largest values over the depth, z from the soil surface**

| Combination | $H_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | $y_0\ [\mathrm{mm}]$ | $\theta_0\ [\mathrm{mrad}]$ | $M_{max}\ [\mathrm{kNm}]$ | $z\ [\mathrm{m}]$ | $\vert V\vert _{max}\ [\mathrm{kN}]$ | $\vert p\vert _{max}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tragsicherheit | $100.0$ | $0.0$ | $1.99$ | $0.60$ | $132.6$ | $4.10$ | $100.0$ | $75$ |

### Lateral external resistance

#### Passive earth pressure

**Drained earth pressure, passive in front and active behind: effective stresses, without friction on the pile** *(ch. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Passive earth pressure per metre of pile: in front of the narrow pile, over three times its width** *(ch. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

> **Assumption:** At the back, the soil follows with active pressure where e\_a is positive, otherwise a gap opens; both pressures act on 3 · D – by default, not looked up. The book gives this width for the passive pressure in front of a narrow girder. Thus, undrained, σ\_v cancels out between front and back, and p\_E,k does not grow without limit with depth.

**Passive earth pressure on the pile, characteristic, z from the soil surface – divided at the layers, at the water and where e\_a becomes zero**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $p_{E,k,o}\ [\mathrm{kN/m}]$ | $p_{E,k,u}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $205$ | $274$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $302$ | $470$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $470$ | $947$ |
| 3: Moräne | $8.00$ | $13.50$ | $1221$ | $1914$ |

#### Failures

**Head free to rotate: the whole pile rotated about s\_r, or a hinge at s\_h; s from the head, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**The whole pile displaced** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

For each mechanism, the load does the same work that the soil and the hinges dissipate. s\_r and s\_h lie where H becomes smallest, searched on nodes at most 1 cm apart; below a hinge the pile stands still. The smallest failure is R\_tr,k.

> **Assumption:** The mechanisms, as usual for short and long piles, are chosen by default, not looked up: the standard only requires R\_tr,k to be determined from the passive earth pressure and the internal resistance. The bending resistance counts as a characteristic value, multiplied by η\_i.

> **Assumption:** γ\_M,a = 1.4 is, laterally, as a rule the smallest value; the standard wants the design value determined case by case. The soil reaction is compared with the passive earth pressure using the same factors – both by default, not looked up.

#### Lateral external resistance – Tragsicherheit

**Bending resistance of the pile at failure, with f\_ck and f\_yk**

| Position | $N\ [\mathrm{kN}]$ | $\eta_i \cdot M_{R,k}(N / \eta_i)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| Head | $2000$ | $1100.4$ |
| Toe | $436$ | $687.5$ |

**Bending resistance at failure, the smaller one: in between it is not smaller, the surface of the resistances is convex** *(SIA 267:2013, 9.4.4.2.2; 9.5.2.4.1, (50))*

$$
M_R = 687.5\,\mathrm{kNm}
$$

**The failures at their most unfavourable position, s from the head**

| Failure | $s\ [\mathrm{m}]$ | $H\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| Rotation of the whole pile | $9.42$ | $3638.0$ |
| Hinge in the pile | $1.82$ | $659.9$ |
| Displacement of the whole pile | – | $12669.0$ |

**The smallest failure: Hinge in the pile** *(SIA 267:2013, 9.4.4.2.2)*

$$
R_{tr,k} = 659.9\,\mathrm{kN}
$$

**Lateral external resistance, design value** *(SIA 267:2013, 9.5.2.2.1, (42); 9.5.2.3.1, (49))*

$$
R_{tr,d} = \frac{\eta_{a,tr} \cdot R_{tr,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 659.9\,\mathrm{kN}}{1.4} = 330\,\mathrm{kN}
$$

**Shear force against lateral resistance**

$$
H_{Ed} = 100\,\mathrm{kN} \quad \le \quad R_{tr,d} = 330\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{eff,tr,\text{Tragsicherheit}} = \frac{R_{tr,d}}{H_{Ed}} = \frac{330\,\mathrm{kN}}{100\,\mathrm{kN}} = 3.30 \quad \Rightarrow \quad \text{satisfied}
$$

**Depth below the soil surface where the soil reaction comes closest to the passive earth pressure**

$$
z = 2\,\mathrm{m}
$$

**Passive earth pressure there, characteristic** *(ch. 10.8)*

$$
p_{E,k} = 274\,\mathrm{kN}/\mathrm{m}
$$

**Passive earth pressure there, design value** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 274\,\mathrm{kN}/\mathrm{m}}{1.4} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Soil reaction there, from the profiles with E\_s,d** *(SIA 267:2013, 9.5.4.5)*

$$
q_d = 68\,\mathrm{kN}/\mathrm{m}
$$

**Soil reaction against passive earth pressure**

$$
q_d = 68\,\mathrm{kN}/\mathrm{m} \quad \le \quad p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,E,\text{Tragsicherheit}} = \frac{p_{E,d}}{q_d} = \frac{137\,\mathrm{kN}/\mathrm{m}}{68\,\mathrm{kN}/\mathrm{m}} = 2.02 \quad \Rightarrow \quad \text{satisfied}
$$

### Lateral internal resistance

#### Shear resistance

The pile carries the shear force like the web of a beam: inclined compression diagonals in the concrete, the spiral as a tie, the longitudinal bars as a chord.

**Radius of the circle on which the longitudinal bars lie – from the internal resistance**

$$
r_s = 355\,\mathrm{mm}
$$

**Effective depth: to the centroid of the bars in the tension half** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi} = \frac{900\,\mathrm{mm}}{2} + \frac{2 \cdot 355\,\mathrm{mm}}{\pi} = 676\,\mathrm{mm}
$$

**Lever arm of the internal forces** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d = 0.9 \cdot 676\,\mathrm{mm} = 608.4\,\mathrm{mm}
$$

**Width of the web: the chord of the circle at the level of the compression chord, the smallest between the chords**

$$
\begin{aligned}
  b_w &= 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}} \\
  &= 2 \cdot \sqrt{\left(\frac{900\,\mathrm{mm}}{2}\right)^{2} - \left(\frac{900\,\mathrm{mm}}{2} - 676\,\mathrm{mm} + 608.4\,\mathrm{mm}\right)^{2}} \\
  &= 474.4\,\mathrm{mm}
\end{aligned}
$$

**Cross-section of the spiral: it crosses the section twice**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4} = 2 \cdot \frac{\pi \cdot \left(10\,\mathrm{mm}\right)^{2}}{4} = 157\,\mathrm{mm}^{2}
$$

**Reduction of the concrete compressive strength in the compression diagonals** *(SIA 262:2025, 4.2.1.7)*

$$
k_c = 0.55
$$

> **Assumption:** By default, not looked up: half of the reinforcement is in tension, the bars evenly distributed on the circle; b\_w is the chord at the level of the compression chord; the spiral is made of the steel of the longitudinal reinforcement; α\_min = 30° also under compression. The shear force counts at every depth, including where SIA 262:2025, 4.3.3.4.1, would allow the one at distance z · cot α to be used near the head.

**Inclination of the compression diagonals: in whole degrees between 30° and 45°, the one with the greatest resistance** *(SIA 262:2025, 4.3.3.3.2, (42); SIA 262:2025, 4.3.3.3.3)*

$$
\alpha = 30{}^{\circ}
$$

**Resistance of the spiral: 70 % of vertical stirrups** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
\begin{aligned}
  V_{Rd,s} &= 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha \\
  &= 0.7 \cdot \frac{157\,\mathrm{mm}^{2}}{150\,\mathrm{mm}} \cdot 608.4\,\mathrm{mm} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cot 30{}^{\circ} \\
  &= 335.9\,\mathrm{kN}
\end{aligned}
$$

**Resistance of the compression diagonals** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
\begin{aligned}
  V_{Rd,c} &= b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha \\
  &= 474.4\,\mathrm{mm} \cdot 608.4\,\mathrm{mm} \cdot 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin 30{}^{\circ} \cdot \cos 30{}^{\circ} \\
  &= 1374.8\,\mathrm{kN}
\end{aligned}
$$

**Shear resistance** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right] = 0.8 \cdot \min\left[335.9\,\mathrm{kN};\ 1374.8\,\mathrm{kN}\right] = 268.7\,\mathrm{kN}
$$

#### Lateral internal resistance – Tragsicherheit

**Bending resistance at interpolation points of the axial force, linear in between: it is concave in N, the straight line lies below it**

| $N_V\ [\mathrm{kN}]$ | $\eta_i \cdot M_{Rd}(N_V / \eta_i)\ [\mathrm{kNm}]$ |
| ---: | ---: |
| $436$ | $595.6$ |
| $670$ | $658.0$ |
| $903$ | $717.9$ |
| $1136$ | $775.3$ |
| $1370$ | $828.0$ |
| $1603$ | $876.9$ |
| $1836$ | $923.4$ |

**Depth below the soil surface where the moment comes closest to the bending resistance**

$$
z = 4.3\,\mathrm{m}
$$

**Axial force there, compression positive**

$$
N = 1747.1\,\mathrm{kN}
$$

**Shear force there, absolute value**

$$
\left|V\right| = 4.6\,\mathrm{kN}
$$

**Longitudinal tensile force from the shear force, half at each chord: a tension in the axis** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha = 4.6\,\mathrm{kN} \cdot \cot 30{}^{\circ} = 8\,\mathrm{kN}
$$

**Axial force with which the cross-section bends**

$$
N_V = N - F_{tVd} = 1747.1\,\mathrm{kN} - 8\,\mathrm{kN} = 1739.1\,\mathrm{kN}
$$

**Moment there, absolute value**

$$
\left|M\right| = 132.2\,\mathrm{kNm}
$$

**Bending resistance there, η\_i · M\_Rd(N\_V / η\_i), read between the interpolation points** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
M_{Rd} = 904\,\mathrm{kNm}
$$

**Moment against bending resistance**

$$
\left|M\right| = 132.2\,\mathrm{kNm} \quad \le \quad M_{Rd} = 904\,\mathrm{kNm}
$$

**Degree of compliance**

$$
\alpha_{eff,M,\text{Tragsicherheit}} = \frac{M_{Rd}}{\left|M\right|} = \frac{904\,\mathrm{kNm}}{132.2\,\mathrm{kNm}} = 6.84 \quad \Rightarrow \quad \text{satisfied}
$$

**Depth below the soil surface where the shear force comes closest to the resistance**

$$
z = 1.5\,\mathrm{m}
$$

**Shear force there, absolute value**

$$
\left|V\right| = 100\,\mathrm{kN}
$$

**Shear force against shear resistance**

$$
\left|V\right| = 100\,\mathrm{kN} \quad \le \quad V_{Rd} = 268.7\,\mathrm{kN}
$$

**Degree of compliance**

$$
\alpha_{eff,V,\text{Tragsicherheit}} = \frac{V_{Rd}}{\left|V\right|} = \frac{268.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.69 \quad \Rightarrow \quad \text{satisfied}
$$

### Earth pressure: Basement wall

**Height of the wall**

$$
H = 3\,\mathrm{m}
$$

**Inclination of the wall from the vertical** *(ch. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Inclination of the terrain behind the wall** *(ch. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Permanent surcharge on the terrain** *(ch. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Variable surcharge on the terrain** *(ch. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Depth of the groundwater table behind the wall**

$$
t_w = 1.8\,\mathrm{m}
$$

**Load factor of the earth pressure from soil and surcharge** *(SIA 260:2013, table 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Load factor of the water pressure** *(SIA 260:2013, table 1)*

$$
\gamma_W = 1.2
$$

**Thickness of Layer 1**

$$
d_{1} = 1\,\mathrm{m}
$$

**Volume load of Layer 1 above the groundwater, “Fill”**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 1 below the groundwater, “Fill”**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 1, characteristic, “Fill”**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Cohesion of Layer 1, characteristic, “Fill”**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Thickness of Layer 2**

$$
d_{2} = 2.5\,\mathrm{m}
$$

**Volume load of Layer 2 above the groundwater, “Gravel, sandy”**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 2 below the groundwater, “Gravel, sandy”**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 2, characteristic, “Gravel, sandy”**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Cohesion of Layer 2, characteristic, “Gravel, sandy”**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Volume load of the groundwater, “Water”**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Wall and soil

> **Assumption:** The wall in section, per metre of length. The depth z is measured vertically downwards from the top of the wall; the layers lie horizontally one below the other from the top, the terrain surface starts at the top and is inclined at β. The surcharge lies unlimited and uniform on the terrain surface, per square metre in plan view; below the groundwater table, the water is hydrostatic.

> **Assumption:** α is positive where the top of the wall overhangs the soil, β where the terrain surface rises away from the wall, δ where the soil settles along the wall (ch. 9.3.13, figure 9.3.12 and 9.3.13). e\_h presses against the wall, e\_v is positive where the soil drags the wall downwards.

> **Assumption:** The earth pressure is an action from the ground: calculated with the characteristic values of the soil (SIA 261:2020, 4.3.2.1, eq. (2)), factored with the load factor of SIA 260 (SIA 267:2013, 5.3.3.1). The partial factors γ\_φ and γ\_c (SIA 267:2013, table 1) therefore do not enter.

**Wall**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | $1.80$ | $10.0$ |

The earth pressure at rest is calculated. The wall is rough: δ = 2/3 · φ'\_k for active earth pressure, δ = β for earth pressure at rest, δ = −φ'\_k / 2 for passive earth pressure (SIA 267:2013, 12.4.2.2, eq. (74) to (76)).

**Layers**

| Layer | Behaviour | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fill | drained | $0.00$ | $1.00$ | $19.0$ | $20.0$ | $30.0$ | $0.0$ | – |
| Gravel, sandy | drained | $1.00$ | $3.50$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |

#### Coefficients

**Coefficient of earth pressure at rest for normally consolidated soil** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal and vertical** *(ch. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Earth pressure at rest**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Fill | $30.0$ | $0.0$ | $0.500$ | $0.500$ | $0.000$ |
| Gravel, sandy | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |

#### Distribution over the depth

**Stresses in the soil** *(ch. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Earth pressure at rest** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

The earth pressure at rest is calculated without cohesion.

What the variable surcharge contributes is the earth pressure with it minus that without it.

**Distribution, characteristic**

| $z\ [\mathrm{m}]$ | Layer | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Fill | $0.00$ | $0.00$ | $5.00$ | $0.00$ | $0.00$ |
| $1.00$ | Fill | $19.00$ | $0.00$ | $14.50$ | $0.00$ | $0.00$ |
| $1.00$ | Gravel, sandy | $19.00$ | $0.00$ | $13.63$ | $0.00$ | $0.00$ |
| $1.80$ | Gravel, sandy | $35.80$ | $0.00$ | $21.53$ | $0.00$ | $0.00$ |
| $3.00$ | Gravel, sandy | $62.20$ | $12.00$ | $28.30$ | $0.00$ | $12.00$ |

#### Resultants

**Force and point of application per metre of wall**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Characteristic values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $39.3$ | $0.0$ | $1.96$ | – |
| Variable surcharge | $14.4$ | $0.0$ | $1.48$ | – |
| Water | $7.2$ | $0.0$ | $2.60$ | – |
| Total | $60.9$ | $0.0$ | $1.92$ | – |

#### Design values

> **Assumption:** Each force with all its components with the same coefficient (SIA 267:2013, 5.4.1.2).

**Earth pressure, horizontal** *(SIA 260:2013, table 1)*

$$
\begin{aligned}
  E_{h,d} &= \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k}) \\
  &= 1.35 \cdot (39.3\,\mathrm{kN}/\mathrm{m} + 14.4\,\mathrm{kN}/\mathrm{m}) \\
  &= 72.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Earth pressure, vertical** *(SIA 260:2013, table 1)*

$$
E_{v,d} = \gamma_{G,Q} \cdot (E_{v,G,k} + E_{v,Q,k}) = 1.35 \cdot (0\,\mathrm{kN}/\mathrm{m} + 0\,\mathrm{kN}/\mathrm{m}) = 0\,\mathrm{kN}/\mathrm{m}
$$

**Water pressure, horizontal** *(SIA 260:2013, table 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k} = 1.2 \cdot 7.2\,\mathrm{kN}/\mathrm{m} = 8.6\,\mathrm{kN}/\mathrm{m}
$$

**Design values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $53.1$ | $0.0$ | $1.96$ | – |
| Variable surcharge | $19.4$ | $0.0$ | $1.48$ | – |
| Water | $8.6$ | $0.0$ | $2.60$ | – |
| Total | $81.2$ | $0.0$ | $1.91$ | – |

#### Not calculated

> **Note:** If the backfill behind the wall is compacted, the compaction pressure must also be considered; with heavy compaction it can exceed the earth pressure at rest (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Note:** The distribution is not redistributed; SIA 261:2020, 4.3.3.1, table 2 states how the propping of the wall redistributes it.

> **Note:** If the wall is embedded in the soil at its base, the load factor applies only above the excavation level; below it, the active earth pressure counts unfactored (SIA 267:2013, 12.5.2.1, eq. (77), (78), figure 9).

### Earth pressure: Retaining wall

**Height of the wall**

$$
H = 1.5\,\mathrm{m}
$$

**Inclination of the wall from the vertical** *(ch. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Inclination of the terrain behind the wall** *(ch. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Permanent surcharge on the terrain** *(ch. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Variable surcharge on the terrain** *(ch. 9.3.10)*

$$
q_Q = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Resistance factor of the passive earth pressure** *(SIA 267:2013, 5.3.5.5 to 5.3.5.7, eq. (13), (14))*

$$
\gamma_M = 1.4
$$

**Thickness of Layer 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Volume load of Layer 1 above the groundwater, “Moraine”**

$$
\gamma_{1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 1 below the groundwater, “Moraine”**

$$
\gamma_{g,1} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 1, characteristic, “Moraine”**

$$
\varphi'_{k,1} = 36{}^{\circ}
$$

**Cohesion of Layer 1, characteristic, “Moraine”**

$$
c'_{k,1} = 5\,\mathrm{kPa}
$$

#### Wall and soil

> **Assumption:** The wall in section, per metre of length. The depth z is measured vertically downwards from the top of the wall; the layers lie horizontally one below the other from the top, the terrain surface starts at the top and is inclined at β. The surcharge lies unlimited and uniform on the terrain surface, per square metre in plan view; below the groundwater table, the water is hydrostatic.

> **Assumption:** α is positive where the top of the wall overhangs the soil, β where the terrain surface rises away from the wall, δ where the soil settles along the wall (ch. 9.3.13, figure 9.3.12 and 9.3.13). e\_h presses against the wall, e\_v is positive where the soil drags the wall downwards.

> **Assumption:** The passive earth pressure is a resistance of the ground: calculated with the characteristic values of the soil (SIA 261:2020, 4.3.2.1, eq. (2)), factored with γ\_M (SIA 267:2013, 5.3.5.5 to 5.3.5.7, eq. (13), (14)). The partial factors γ\_φ and γ\_c (SIA 267:2013, table 1) therefore do not enter.

**Wall**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $1.50$ | $0.0$ | $0.0$ | $0.0$ | $0.0$ | no groundwater | – |

The passive earth pressure is calculated. The wall is rough: δ = 2/3 · φ'\_k for active earth pressure, δ = β for earth pressure at rest, δ = −φ'\_k / 2 for passive earth pressure (SIA 267:2013, 12.4.2.2, eq. (74) to (76)).

**Layers**

| Layer | Behaviour | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | drained | $0.00$ | $2.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Passive earth pressure according to Coulomb** *(ch. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Horizontal and vertical** *(ch. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Passive earth pressure**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $36.0$ | $-18.0$ | $8.022$ | $7.630$ | $-2.479$ |

**Comparison with a curved slip surface**

| Layer | $\varphi\ [^\circ]$ | $K_{ph}$ | $K_{ph,CK}$ | $K_{ph} / K_{ph,CK} - 1\ [\%]$ |
| ---: | ---: | ---: | ---: | ---: |
| Moraine | $36.0$ | $7.63$ | $7.13$ | $7.1$ |

K\_ph,CK is the passive earth pressure according to Caquot-Kérisel with a curved slip surface (ch. 10.3, table 10.6, read off, for φ' from 15° to 45°). With a plane slip surface, Coulomb gives more; up to \|δ\| ≤ φ'/2 the difference stays small, and Coulomb applies (ch. 9.3.8, 10.3).

#### Slip surface

**Wedge with a plane slip surface** *(ch. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Passive earth pressure of the wedge** *(ch. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

> **Note:** In the book, the denominator of l has cos α instead of cos ϑ (ch. 14.5) – a misprint: for α = β = 0 that would give H / tan ϑ, but the slip surface is H / sin ϑ long. Here cos ϑ is used.

For each layer, the inclination ϑ at which its wedge without cohesion gives the smallest passive earth pressure – the same wedge from which its K comes; the cohesion then counts separately.

**Inclination of the slip surface**

| Layer | $\vartheta\ [^\circ]$ |
| ---: | ---: |
| Moraine | $16.75$ |

Corners of the sliding wedge, x horizontally from the top of the wall into the soil, z downwards from the top, in m: (0.00; 0.00), (0.00; 1.50) and (4.98; 0.00).

#### Distribution over the depth

**Stresses in the soil** *(ch. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Passive earth pressure** *(SIA 261:2020, 4.3.2.5, eq. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Distribution, characteristic**

| $z\ [\mathrm{m}]$ | Layer | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Moraine | $0.00$ | $0.00$ | $27.62$ | $-8.97$ | $0.00$ |
| $1.50$ | Moraine | $33.00$ | $0.00$ | $279.40$ | $-90.78$ | $0.00$ |

#### Resultants

**Force and point of application per metre of wall**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Characteristic values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |
| Variable surcharge | $0.0$ | $0.0$ | – | – |
| Water | $0.0$ | $0.0$ | – | – |
| Total | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |

#### Design values

> **Assumption:** Each force with all its components with the same coefficient (SIA 267:2013, 5.4.1.2).

**Passive earth pressure, horizontal** *(SIA 267:2013, 5.3.5.5 to 5.3.5.7, eq. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M} = \frac{230.3\,\mathrm{kN}/\mathrm{m}}{1.4} = 164.5\,\mathrm{kN}/\mathrm{m}
$$

**Passive earth pressure, vertical** *(SIA 267:2013, 5.3.5.5 to 5.3.5.7, eq. (13), (14))*

$$
R_{v,d} = \frac{E_{pv,G,k}}{\gamma_M} = \frac{-74.8\,\mathrm{kN}/\mathrm{m}}{1.4} = -53.4\,\mathrm{kN}/\mathrm{m}
$$

The variable surcharge does not count in the passive earth pressure: it acts favourably and is not always present – by default, not looked up.

**Design values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $164.5$ | $-53.4$ | $0.96$ | $0.96$ |
| Variable surcharge | does not count | – | – | – |
| Water | $0.0$ | $0.0$ | – | – |

#### Not calculated

> **Note:** If the backfill behind the wall is compacted, the compaction pressure must also be considered; with heavy compaction it can exceed the earth pressure at rest (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Note:** The distribution is not redistributed; SIA 261:2020, 4.3.3.1, table 2 states how the propping of the wall redistributes it.

> **Note:** The passive earth pressure requires a displacement of the wall towards the soil that must suit the structure; if it does not, less counts, or the soil is calculated as part of the structure (SIA 261:2020, 4.3.1.5).

> **Note:** With δ \< 0, the passive earth pressure pushes the wall upwards: the vertical forces on the wall, including its weight, must point downwards, otherwise the wall friction is overestimated (ch. 10.3; SIA 267:2013, 12.4.2.2).

> **Note:** If the stability depends on the passive earth pressure, the excavation level in front of the wall lies Δa lower: for a free-standing wall 10 % of its height, for a propped one 10 % of the height between the lowest prop and the excavation level, at most 0.50 m in each case (SIA 267:2013, 12.4.2.1).

### Retaining wall: L-shaped retaining wall

**Height of the retaining wall from the foundation base to the top**

$$
H = 4\,\mathrm{m}
$$

**Thickness of the stem at the top**

$$
d_o = 0.3\,\mathrm{m}
$$

**Thickness of the stem at the bottom, at the base slab**

$$
d_u = 0.3\,\mathrm{m}
$$

**Thickness of the base slab**

$$
h_F = 0.4\,\mathrm{m}
$$

**Length of the base slab in front of the stem**

$$
l_V = 0.7\,\mathrm{m}
$$

**Length of the base slab behind the stem**

$$
l_H = 2.1\,\mathrm{m}
$$

**Inclination of the terrain behind the retaining wall** *(ch. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Permanent surcharge on the terrain** *(ch. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Variable surcharge on the terrain** *(ch. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Depth of the foundation base below the terrain in front**

$$
t = 1\,\mathrm{m}
$$

**Permanent axial force at the head of the retaining wall**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Permanent horizontal force at the head of the retaining wall**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Permanent moment at the head of the retaining wall**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Variable axial force at the head of the retaining wall**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Variable horizontal force at the head of the retaining wall**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Variable moment at the head of the retaining wall**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Share of the earth pressure at rest in the increased active earth pressure**

$$
\mu = 0.5
$$

**Concrete cover of the stem, front and rear**

$$
c_W = 40\,\mathrm{mm}
$$

**Concrete cover at the top of the base slab**

$$
c_o = 40\,\mathrm{mm}
$$

**Concrete cover at the bottom of the base slab**

$$
c_u = 50\,\mathrm{mm}
$$

**Diameter of the reinforcement at the rear face of the stem**

$$
\varnothing_{W,h} = 18\,\mathrm{mm}
$$

**Bar spacing of the reinforcement at the rear face of the stem**

$$
s_{W,h} = 150\,\mathrm{mm}
$$

**Diameter of the reinforcement at the front face of the stem**

$$
\varnothing_{W,v} = 14\,\mathrm{mm}
$$

**Bar spacing of the reinforcement at the front face of the stem**

$$
s_{W,v} = 150\,\mathrm{mm}
$$

**Diameter of the reinforcement at the top of the base slab**

$$
\varnothing_{F,o} = 18\,\mathrm{mm}
$$

**Bar spacing of the reinforcement at the top of the base slab**

$$
s_{F,o} = 150\,\mathrm{mm}
$$

**Diameter of the reinforcement at the bottom of the base slab**

$$
\varnothing_{F,u} = 14\,\mathrm{mm}
$$

**Bar spacing of the reinforcement at the bottom of the base slab**

$$
s_{F,u} = 150\,\mathrm{mm}
$$

**Diameter of the longitudinal bars**

$$
\varnothing_l = 14\,\mathrm{mm}
$$

**Bar spacing of the longitudinal bars**

$$
s_l = 150\,\mathrm{mm}
$$

**Load factor of the weight, unfavourable** *(SIA 260:2013, table 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Load factor of the weight, favourable, for bearing capacity failure and sliding** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Load factor of the weight, favourable, for overturning** *(SIA 260:2013, 4.4.3.2, table 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Load factor of the variable loads other than the earth pressure** *(SIA 260:2013, table 1)*

$$
\gamma_Q = 1.5
$$

**Load factor of the earth pressure from soil and surcharge** *(SIA 260:2013, table 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Share of the variable loads in service**

$$
\psi = 1
$$

**Maximum aggregate size**

$$
D_{max} = 32\,\mathrm{mm}
$$

**Thickness of Layer 1**

$$
d_{1} = 3.4\,\mathrm{m}
$$

**Volume load of Layer 1 above the groundwater, “Gravel, sandy”**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 1 below the groundwater, “Gravel, sandy”**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 1, characteristic, “Gravel, sandy”**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Cohesion of Layer 1, characteristic, “Gravel, sandy”**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Thickness of Layer 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Volume load of Layer 2 above the groundwater, “Moraine”**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 2 below the groundwater, “Moraine”**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 2, characteristic, “Moraine”**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Cohesion of Layer 2, characteristic, “Moraine”**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Constrained modulus of the ground, “Moraine”** *(ch. 11.3)*

$$
M_E = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Gravitational acceleration for the self-weight (as set by the user)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Shape

> **Assumption:** The retaining wall in section, per metre of length. x counts from the front edge of the foundation base backwards, the depth from the top of the retaining wall downwards; the layers are horizontal, in front as well as behind.

**Width of the foundation base**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

#### Weights

**Weight density of the reinforced concrete**

$$
\gamma_c = \rho_{sb} \cdot g = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 25\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Weight of the stem**

$$
\begin{aligned}
  G_W &= \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right) \\
  &= 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.3\,\mathrm{m} + 0.3\,\mathrm{m}}{2} \cdot \left(4\,\mathrm{m} - 0.4\,\mathrm{m}\right) \\
  &= 27\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Weight of the base slab**

$$
G_F = \gamma_c \cdot B \cdot h_F = 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot 3.1\,\mathrm{m} \cdot 0.4\,\mathrm{m} = 31\,\mathrm{kN}/\mathrm{m}
$$

The soil on the base slab counts as weight, above the groundwater with γ, below it with γ\_g. A weight at the distance x from the front edge turns with G · (B/2 − x) about the middle of the foundation base.

**Weights and their position**

| Body | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Wall | $G_W$ | $27.0$ | $0.850$ |
| Base slab | $G_F$ | $31.0$ | $1.550$ |
| Soil on the base slab behind | $G_B$ | $159.2$ | $2.050$ |
| Soil on the base slab in front | $G_V$ | $9.0$ | $0.350$ |

### Earth pressure for stability

> **Assumption:** The earth pressure acts on an imaginary vertical plane at the rear end of the base slab, from the foundation base up to the terrain above it, parallel to the terrain; the soil in front of it counts as weight (by default, not looked up). The book uses an inclined plane instead (ch. 9.3.17): with a long base slab both give the same, with a short one the vertical plane is on the safe side.

> **Assumption:** The wall in section, per metre of length. The depth z is measured vertically downwards from the top of the wall; the layers lie horizontally one below the other from the top, the terrain surface starts at the top and is inclined at β. The surcharge lies unlimited and uniform on the terrain surface, per square metre in plan view; below the groundwater table, the water is hydrostatic.

> **Assumption:** α is positive where the top of the wall overhangs the soil, β where the terrain surface rises away from the wall, δ where the soil settles along the wall (ch. 9.3.13, figure 9.3.12 and 9.3.13). e\_h presses against the wall, e\_v is positive where the soil drags the wall downwards.

> **Assumption:** The earth pressure is an action from the ground: calculated with the characteristic values of the soil (SIA 261:2020, 4.3.2.1, eq. (2)), factored with the load factor of SIA 260 (SIA 267:2013, 5.3.3.1). The partial factors γ\_φ and γ\_c (SIA 267:2013, table 1) therefore do not enter.

#### Wall and soil

**Wall**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | no groundwater | – |

The active earth pressure is calculated. The “wall” is an imaginary plane in the soil: soil rubs against soil there, and the earth pressure acts parallel to the terrain, δ = β (ch. 9.3.17).

**Layers**

| Layer | Behaviour | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | drained | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drained | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Active earth pressure according to Coulomb** *(ch. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Horizontal and vertical** *(ch. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Active earth pressure**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Moraine | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

#### Distribution over the depth

**Stresses in the soil** *(ch. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Active earth pressure** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Where the active earth pressure with cohesion would be below 5 kN/m², 5 kN/m² applies (SIA 261:2020, 4.3.2.2). How far down is by default, not looked up: until the computed value reaches 5 kN/m² – so the distribution does not jump.

What the variable surcharge contributes is the earth pressure with it minus that without it; where it shifts the tension zone, this can be negative in places.

**Distribution, characteristic**

| $z\ [\mathrm{m}]$ | Layer | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravel, sandy | $0.00$ | $0.00$ | $3.07$ | $0.00$ | $0.00$ |
| $3.40$ | Gravel, sandy | $71.40$ | $0.00$ | $25.01$ | $0.00$ | $0.00$ |
| $3.40$ | Moraine | $71.40$ | $0.00$ | $16.04$ | $0.00$ | $0.00$ |
| $4.00$ | Moraine | $84.60$ | $0.00$ | $19.46$ | $0.00$ | $0.00$ |

#### Resultants

**Force and point of application per metre of wall**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Characteristic values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $46.4$ | $0.0$ | $2.55$ | – |
| Variable surcharge | $12.0$ | $0.0$ | $1.96$ | – |
| Water | $0.0$ | $0.0$ | – | – |
| Total | $58.4$ | $0.0$ | $2.43$ | – |

### Earth pressure for concrete and service

In service, the retaining wall moves less, and the backfill is compacted: as a rule, at least the increased active earth pressure applies there (SIA 267:2013, 12.4.3.2, 12.4.3.3). The concrete is computed with it too.

#### Wall and soil

**Wall**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | no groundwater | – |

The increased active earth pressure is calculated, with μ = 0.5 between active earth pressure and earth pressure at rest. The “wall” is an imaginary plane in the soil: soil rubs against soil there, and the earth pressure acts parallel to the terrain, δ = β (ch. 9.3.17).

**Layers**

| Layer | Behaviour | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | drained | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drained | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Active earth pressure according to Coulomb** *(ch. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Coefficient of earth pressure at rest for normally consolidated soil** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal and vertical** *(ch. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Active earth pressure**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Moraine | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

**Earth pressure at rest**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |
| Moraine | $36.0$ | $0.0$ | $0.412$ | $0.412$ | $0.000$ |

#### Distribution over the depth

**Stresses in the soil** *(ch. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Active earth pressure** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Earth pressure at rest** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Increased active, per component** *(by default, not looked up)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Assumption:** The share μ is by default, not looked up; the default is μ = 0.5, the mean of active earth pressure and earth pressure at rest.

The earth pressure at rest is calculated without cohesion.

Where the active earth pressure with cohesion would be below 5 kN/m², 5 kN/m² applies (SIA 261:2020, 4.3.2.2). How far down is by default, not looked up: until the computed value reaches 5 kN/m² – so the distribution does not jump.

What the variable surcharge contributes is the earth pressure with it minus that without it; where it shifts the tension zone, this can be negative in places.

**Distribution, characteristic**

| $z\ [\mathrm{m}]$ | Layer | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravel, sandy | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Gravel, sandy | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Moraine | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $4.00$ | Moraine | $84.60$ | $0.00$ | $29.23$ | $0.00$ | $0.00$ |

#### Resultants

**Force and point of application per metre of wall**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Characteristic values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $61.4$ | $0.0$ | $2.60$ | – |
| Variable surcharge | $15.2$ | $0.0$ | $1.96$ | – |
| Water | $0.0$ | $0.0$ | – | – |
| Total | $76.6$ | $0.0$ | $2.47$ | – |

> **Assumption:** Without groundwater: a drain keeps the water behind the retaining wall below the foundation base. The bearing capacity failure is computed with a water level at its height.

### Forces at the foundation base

N presses downwards, T pushes forwards, M turns about the middle of the foundation base and is positive where it raises the contact pressure at the front edge. All forces per metre of retaining wall.

**Sum at the foundation base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Weight unfavourable, γ\_G,sup

For bearing capacity failure and sliding: the weight unfavourable, with the variable vertical loads.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wall | $27.0$ | $0.0$ | $18.9$ | $1.35$ |
| Base slab | $31.0$ | $0.0$ | $0.0$ | $1.35$ |
| Soil on the base slab behind | $159.2$ | $0.0$ | $-79.6$ | $1.35$ |
| Soil on the base slab in front | $9.0$ | $0.0$ | $10.8$ | $1.35$ |
| Variable surcharge on the base slab | $21.0$ | $0.0$ | $-10.5$ | $1.50$ |
| Earth pressure from soil and permanent surcharge | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Earth pressure from variable surcharge | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Axial force at the foundation base**

$$
N_S = 336.8\,\mathrm{kN}/\mathrm{m}
$$

**Shear in the foundation base**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 134.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 83.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Weight favourable, γ\_G,inf

For bearing capacity failure and sliding: the weight favourable, without the variable vertical loads.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wall | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Base slab | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Soil on the base slab behind | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Soil on the base slab in front | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Variable surcharge on the base slab | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Earth pressure from soil and permanent surcharge | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Earth pressure from variable surcharge | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Axial force at the foundation base**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Shear in the foundation base**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 119.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 26.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Overturning, type 1

For overturning, limit state type 1: the weight favourable; a variable vertical load counts only where it increases the eccentricity.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wall | $27.0$ | $0.0$ | $18.9$ | $0.90$ |
| Base slab | $31.0$ | $0.0$ | $0.0$ | $0.90$ |
| Soil on the base slab behind | $159.2$ | $0.0$ | $-79.6$ | $0.90$ |
| Soil on the base slab in front | $9.0$ | $0.0$ | $10.8$ | $0.90$ |
| Variable surcharge on the base slab | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Earth pressure from soil and permanent surcharge | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Earth pressure from variable surcharge | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Axial force at the foundation base**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 16.4\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, for the kern

In service, for the kern: everything with a factor of 1, the variable loads times ψ; a variable vertical load counts only where it increases the eccentricity.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wall | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Base slab | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Soil on the base slab behind | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Soil on the base slab in front | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Variable surcharge on the base slab | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Earth pressure from soil and permanent surcharge | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Earth pressure from variable surcharge | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Axial force at the foundation base**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 31.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, for the settlement

In service, for the settlement: everything with a factor of 1, the variable loads times ψ.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wall | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Base slab | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Soil on the base slab behind | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Soil on the base slab in front | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Variable surcharge on the base slab | $21.0$ | $0.0$ | $-10.5$ | $1.00$ |
| Earth pressure from soil and permanent surcharge | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Earth pressure from variable surcharge | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Axial force at the foundation base**

$$
N_S = 247.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 56.5\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 115\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 44.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Forces in the stem and the base slab

> **Assumption:** The stem rises freely from the base slab. On its rear face acts the earth pressure for concrete and service, from the top of the retaining wall downwards and parallel to the terrain, together with the water behind and what acts at the top. Soil and water in front of the stem and its axial force help and do not count – by default, not looked up.

> **Assumption:** The base slab extends freely in front of and behind the stem. Its weight, the soil, the surcharge and, at the rear end, the vertical part of the earth pressure press from above; the contact pressure and the uplift act from below. The calculation uses γ\_G,sup = 1.35 and γ\_G,inf = 1.00, each with and without every variable vertical load with γ\_Q = 1.50. Horizontal forces in the base do not count – by default, not looked up.

**Earth pressure on the rear face of the stem, characteristic, z from the top**

| $z\ [\mathrm{m}]$ | Layer | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravel, sandy | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Gravel, sandy | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Moraine | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $3.60$ | Moraine | $75.80$ | $0.00$ | $26.27$ | $0.00$ | $0.00$ |

**The cases of the base slab: forces at the foundation base and their contact pressure**

| Case | $N\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Weight unfavourable, γ\_G,sup, without variable vertical load | $305.3$ | $90.4$ | $154.9$ | $42.0$ |
| Weight unfavourable, γ\_G,sup, with: Variable surcharge on the base slab | $336.8$ | $74.6$ | $155.2$ | $62.0$ |
| Weight favourable, γ\_G,inf, without variable vertical load | $226.1$ | $107.9$ | $140.3$ | $5.6$ |
| Weight favourable, γ\_G,inf, with: Variable surcharge on the base slab | $257.6$ | $92.1$ | $140.6$ | $25.6$ |

#### Stiffness relative to the soil

**Relative stiffness** *(ch. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3} = \frac{1}{12} \cdot \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{MN}/\mathrm{m}^{2}} \cdot \left(\frac{0.4\,\mathrm{m}}{3.1\,\mathrm{m}}\right)^{3} = 0.0602
$$

#### Not calculated

> **Note:** The base slab is not rigid relative to the soil, K \< 0.1 (ch. 11.3): the contact pressure is not linear, and the settlement is computed as flexible, below the middle.

> **Note:** Not computed are the pressure caused by compacting behind the stem (SIA 267:2013, 12.4.3.6), and the corner: how the bars of the stem are anchored in the base slab.

> **Note:** Whether the whole hillside slides together with the retaining wall is not checked by this app: the app “Slope” computes that.

### Overturning

At the foundation base, from the calculation of the retaining wall – Overturning, type 1.

**Axial force at the foundation base**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e = \frac{M_S}{N_S} = \frac{78.9\,\mathrm{kNm}/\mathrm{m}}{203.5\,\mathrm{kN}/\mathrm{m}} = 0.388\,\mathrm{m}
$$

**Width of the foundation base**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Limit eccentricity: twice the kern radius** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{3.1\,\mathrm{m}}{3} = 1.033\,\mathrm{m}
$$

**The base joint opens at most up to the axis**

$$
\left|e\right| = 0.388\,\mathrm{m} \quad \le \quad e_{gr} = 1.033\,\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{1.033\,\mathrm{m}}{0.388\,\mathrm{m}} = 2.66 \quad \Rightarrow \quad \text{satisfied}
$$

### Resultant within the kern

At the foundation base, from the calculation of the retaining wall – Service, for the kern.

**Axial force at the foundation base**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e = \frac{M_S}{N_S} = \frac{67\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.296\,\mathrm{m}
$$

**Width of the foundation base**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Kern radius** *(ch. 11.4)*

$$
e_K = \frac{B}{6} = \frac{3.1\,\mathrm{m}}{6} = 0.517\,\mathrm{m}
$$

**The resultant lies within the kern**

$$
\left|e\right| = 0.296\,\mathrm{m} \quad \le \quad e_K = 0.517\,\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.517\,\mathrm{m}}{0.296\,\mathrm{m}} = 1.74 \quad \Rightarrow \quad \text{satisfied}
$$

### Bending

#### Bending – wall

Checked at the face and at 8 places up to the free end; the governing one is shown here.

**Section through the stem, above the top of the base slab**

$$
s = 0\,\mathrm{m}
$$

**What acts beyond the section; positive where it causes tension at “rear face of the stem”**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Earth pressure from soil and permanent surcharge | $51.6$ | $63.3$ | $1.35$ |
| Earth pressure from variable surcharge | $13.9$ | $25.2$ | $1.35$ |

**Moment at the section, with the factors**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}
$$

**Effective depth**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Reinforcement per metre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensile force of the yielding reinforcement**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Depth of the rectangular stress block, per metre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Depth of the compression zone** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Internal lever arm**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Bending resistance** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Moment against bending resistance**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{M,\text{Wand}} = \frac{M_{Rd}}{M_{Ed}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{119.5\,\mathrm{kNm}/\mathrm{m}} = 1.44 \quad \Rightarrow \quad \text{satisfied}
$$

#### Bending – base slab in front

Checked at the face and at 8 places up to the free end; the governing one is shown here.

Governing: Weight unfavourable, γ\_G,sup, with: Variable surcharge on the base slab. The contact pressure for it is given under “Forces in the stem and the base slab”.

**Section through the base slab, in front of the front face of the stem**

$$
s = 0\,\mathrm{m}
$$

**What acts beyond the section; positive where it causes tension at “base slab, bottom”**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Weight of the base slab | $-7.0$ | $-2.4$ | $1.35$ |
| Soil on the base slab in front | $-9.0$ | $-3.1$ | $1.35$ |
| Contact pressure below the foundation base, with the factors | $101.3$ | $36.3$ | $1.00$ |

**Moment at the section, with the factors**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m}
$$

**Effective depth**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Reinforcement per metre**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensile force of the yielding reinforcement**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Depth of the rectangular stress block, per metre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Depth of the compression zone** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Internal lever arm**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Bending resistance** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Moment against bending resistance**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{M,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{Ed}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{28.8\,\mathrm{kNm}/\mathrm{m}} = 5.15 \quad \Rightarrow \quad \text{satisfied}
$$

#### Bending – base slab behind

Checked at the face and at 8 places up to the free end; the governing one is shown here.

Governing: Weight favourable, γ\_G,inf, without variable vertical load. The contact pressure for it is given under “Forces in the stem and the base slab”.

**Section through the base slab, behind the rear face of the stem**

$$
s = 0\,\mathrm{m}
$$

**What acts beyond the section; positive where it causes tension at “base slab, top”**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Weight of the base slab | $21.0$ | $22.1$ | $1.00$ |
| Soil on the base slab behind | $159.2$ | $167.1$ | $1.00$ |
| Contact pressure below the foundation base, with the factors | $-107.6$ | $-79.4$ | $1.00$ |

**Moment at the section, with the factors**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m}
$$

**Effective depth**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Reinforcement per metre**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensile force of the yielding reinforcement**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Depth of the rectangular stress block, per metre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Depth of the compression zone** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Internal lever arm**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Bending resistance** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Moment against bending resistance**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{M,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{Ed}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{109.8\,\mathrm{kNm}/\mathrm{m}} = 2.23 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: wall (smallest degree of compliance).

### Shear force

**Aggregate factor** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

#### Shear force – wall

Checked at d\_v/2 from the face and at 8 places further out; the governing one is shown here.

**Section through the stem, above the top of the base slab** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.126\,\mathrm{m}
$$

**What acts beyond the section; positive where it causes tension at “rear face of the stem”**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Earth pressure from soil and permanent surcharge | $48.8$ | $57.0$ | $1.35$ |
| Earth pressure from variable surcharge | $13.5$ | $23.5$ | $1.35$ |

**Shear force at the section, with the factors**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}
$$

**Effective depth**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Moment at the section**

$$
m_{Ed} = 108.7\,\mathrm{kNm}/\mathrm{m}
$$

**Bending resistance at the section, per metre of width** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
m_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Strain of the reinforcement** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{108.7\,\mathrm{kNm}/\mathrm{m}}{171.5\,\mathrm{kNm}/\mathrm{m}} = 1.38\,\text{‰}
$$

**Factor for the shear resistance** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 1.38\,\text{‰} \cdot 251 \cdot 1.2} = 0.7068 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Shear resistance** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7068 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 251\,\mathrm{mm} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Shear force against resistance**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{V,\text{Wand}} = \frac{v_{Rd}}{V_{Ed}} = \frac{194.3\,\mathrm{kN}/\mathrm{m}}{84.1\,\mathrm{kN}/\mathrm{m}} = 2.31 \quad \Rightarrow \quad \text{satisfied}
$$

#### Shear force – base slab in front

Checked at d\_v/2 from the face and at 8 places further out; the governing one is shown here.

Governing: Weight unfavourable, γ\_G,sup, with: Variable surcharge on the base slab. The contact pressure for it is given under “Forces in the stem and the base slab”.

**Section through the base slab, in front of the front face of the stem** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.172\,\mathrm{m}
$$

**What acts beyond the section; positive where it causes tension at “base slab, bottom”**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Weight of the base slab | $-5.3$ | $-1.4$ | $1.35$ |
| Soil on the base slab in front | $-6.8$ | $-1.8$ | $1.35$ |
| Contact pressure below the foundation base, with the factors | $77.8$ | $20.9$ | $1.00$ |

**Shear force at the section, with the factors**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m}
$$

**Effective depth**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Moment at the section**

$$
m_{Ed} = 16.6\,\mathrm{kNm}/\mathrm{m}
$$

**Bending resistance at the section, per metre of width** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
m_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Strain of the reinforcement** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{16.6\,\mathrm{kNm}/\mathrm{m}}{148.1\,\mathrm{kNm}/\mathrm{m}} = 0.24\,\text{‰}
$$

**Factor for the shear resistance** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.24\,\text{‰} \cdot 343 \cdot 1.2} = 0.9086 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Shear resistance** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.9086 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 343\,\mathrm{mm} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Shear force against resistance**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{V,\text{Fussplatte vorn}} = \frac{v_{Rd}}{V_{Ed}} = \frac{341.4\,\mathrm{kN}/\mathrm{m}}{61.6\,\mathrm{kN}/\mathrm{m}} = 5.54 \quad \Rightarrow \quad \text{satisfied}
$$

#### Shear force – base slab behind

> **Assumption:** The rear base slab hangs from the stem instead of resting on it: it is therefore checked right at the face and not only d\_v/2 from it (by default, not looked up), and at 8 places further out; the governing one is shown here.

Governing: Weight unfavourable, γ\_G,sup, with: Variable surcharge on the base slab. The contact pressure for it is given under “Forces in the stem and the base slab”.

**Section through the base slab, behind the rear face of the stem** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0\,\mathrm{m}
$$

**What acts beyond the section; positive where it causes tension at “base slab, top”**

| Action | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Weight of the base slab | $21.0$ | $22.1$ | $1.35$ |
| Soil on the base slab behind | $159.2$ | $167.1$ | $1.35$ |
| Variable surcharge on the base slab | $21.0$ | $22.1$ | $1.50$ |
| Contact pressure below the foundation base, with the factors | $-196.6$ | $-183.2$ | $1.00$ |

**Shear force at the section, with the factors**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m}
$$

**Effective depth**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Moment at the section**

$$
m_{Ed} = 105.3\,\mathrm{kNm}/\mathrm{m}
$$

**Bending resistance at the section, per metre of width** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
m_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Strain of the reinforcement** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{105.3\,\mathrm{kNm}/\mathrm{m}}{245.3\,\mathrm{kNm}/\mathrm{m}} = 0.93\,\text{‰}
$$

**Factor for the shear resistance** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.93\,\text{‰} \cdot 351 \cdot 1.2} = 0.7179 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Shear resistance** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7179 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 351\,\mathrm{mm} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Shear force against resistance**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{V,\text{Fussplatte hinten}} = \frac{v_{Rd}}{V_{Ed}} = \frac{276\,\mathrm{kN}/\mathrm{m}}{78.2\,\mathrm{kN}/\mathrm{m}} = 3.53 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: wall (smallest degree of compliance).

### Depth of the compression zone

#### Depth of the compression zone – wall

**Effective depth**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Depth of the compression zone at the face, from the rectangular stress block in bending** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Relative depth of the compression zone**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{251\,\mathrm{mm}} = 0.173
$$

**Limit of the relative depth of the compression zone** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Depth of the compression zone against its limit**

$$
\left(x/d\right) = 0.173 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Degree of compliance**

$$
\alpha_{x/d,\text{Wand}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.173} = 2.03 \quad \Rightarrow \quad \text{satisfied}
$$

#### Depth of the compression zone – base slab in front

**Effective depth**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Depth of the compression zone at the face, from the rectangular stress block in bending** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = 26.2\,\mathrm{mm}
$$

**Relative depth of the compression zone**

$$
\left(x/d\right) = \frac{x}{d} = \frac{26.2\,\mathrm{mm}}{343\,\mathrm{mm}} = 0.077
$$

**Limit of the relative depth of the compression zone** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Depth of the compression zone against its limit**

$$
\left(x/d\right) = 0.077 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Degree of compliance**

$$
\alpha_{x/d,\text{Fussplatte vorn}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.077} = 4.58 \quad \Rightarrow \quad \text{satisfied}
$$

#### Depth of the compression zone – base slab behind

**Effective depth**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Depth of the compression zone at the face, from the rectangular stress block in bending** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Relative depth of the compression zone**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{351\,\mathrm{mm}} = 0.124
$$

**Limit of the relative depth of the compression zone** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Depth of the compression zone against its limit**

$$
\left(x/d\right) = 0.124 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Degree of compliance**

$$
\alpha_{x/d,\text{Fussplatte hinten}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.124} = 2.83 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: wall (smallest degree of compliance).

### Brittle failure

#### Brittle failure – wall

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} = \frac{1}{1 + 0.5 \cdot 0.3/3} = 0.952 \quad \left(d_u\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.952 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.76\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking moment, per metre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6} = 2.76\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.3\,\mathrm{m}\right)^{2}}{6} = 41.4\,\mathrm{kNm}/\mathrm{m}
$$

**Effective depth**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Reinforcement per metre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensile force of the yielding reinforcement**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Depth of the rectangular stress block, per metre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Depth of the compression zone** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Internal lever arm**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Bending resistance** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Bending resistance at least the cracking moment**

$$
M_{r} = 41.4\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{SV,\text{Wand}} = \frac{M_{Rd}}{M_{r}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{41.4\,\mathrm{kNm}/\mathrm{m}} = 4.14 \quad \Rightarrow \quad \text{satisfied}
$$

#### Brittle failure – base slab in front

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking moment, per metre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Effective depth**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Reinforcement per metre**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensile force of the yielding reinforcement**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Depth of the rectangular stress block, per metre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Depth of the compression zone** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Internal lever arm**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Bending resistance** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Bending resistance at least the cracking moment**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{SV,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{r}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 2.04 \quad \Rightarrow \quad \text{satisfied}
$$

#### Brittle failure – base slab behind

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking moment, per metre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Effective depth**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Reinforcement per metre**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensile force of the yielding reinforcement**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Depth of the rectangular stress block, per metre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Depth of the compression zone** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Internal lever arm**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Bending resistance** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Bending resistance at least the cracking moment**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{SV,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{r}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 3.38 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: base slab in front (smallest degree of compliance).

### Minimum reinforcement against cracking

#### Minimum reinforcement against cracking – rear face of the stem

**Thickness active in cracking, at most 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking force of the half in tension, per metre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement per metre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the reinforcement carries at the admissible stress**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement against cracking force**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{MB,\text{Wand hinten}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 2.24 \quad \Rightarrow \quad \text{satisfied}
$$

#### Minimum reinforcement against cracking – front face of the stem

**Thickness active in cracking, at most 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking force of the half in tension, per metre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement per metre**

$$
a_{s,W,v} = \frac{\pi \cdot \varnothing_{W,v}^{2}}{4 \cdot s_{W,v}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the reinforcement carries at the admissible stress**

$$
n_s = a_{s,W,v} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement against cracking force**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{MB,\text{Wand vorn}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{satisfied}
$$

#### Minimum reinforcement against cracking – base slab, top

**Thickness active in cracking, at most 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking force of the half in tension, per metre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement per metre**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the reinforcement carries at the admissible stress**

$$
n_s = a_{s,F,o} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement against cracking force**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{MB,\text{Fussplatte oben}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.75 \quad \Rightarrow \quad \text{satisfied}
$$

#### Minimum reinforcement against cracking – base slab, bottom

**Thickness active in cracking, at most 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking force of the half in tension, per metre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement per metre**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the reinforcement carries at the admissible stress**

$$
n_s = a_{s,F,u} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement against cracking force**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{MB,\text{Fussplatte unten}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{satisfied}
$$

#### Minimum reinforcement against cracking – stem, longitudinal

**Thickness active in cracking, at most 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking force of the half in tension, per metre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement per metre**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the reinforcement carries at the admissible stress**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement against cracking force**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{MB,\text{Wand längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{satisfied}
$$

#### Minimum reinforcement against cracking – base slab, longitudinal

**Thickness active in cracking, at most 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Cracking force of the half in tension, per metre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement per metre**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**What the reinforcement carries at the admissible stress**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Reinforcement against cracking force**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{MB,\text{Fussplatte längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: base slab, bottom (smallest degree of compliance).

### Bearing capacity failure: L-shaped retaining wall

### From the retaining wall “L-shaped retaining wall”

This entry belongs to the retaining wall “L-shaped retaining wall”: every calculation recreates it from the wall, and it can only be changed there. Two combinations of the retaining wall: its weight once with γ\_G,sup = 1.35 and with the variable vertical loads, once with γ\_G,inf = 1.00 and without them (SIA 267:2013, 12.5.2.4, (82)); the less favourable one governs. The earth pressure carries γ\_G,Q in both. The depth t counts from the terrain in front. How large the forces are is shown in the derivation of the wall. For the lateral surcharge, the bearing capacity failure check uses the soil below the foundation base, “Moraine”, even where “Gravel, sandy” lies above it (by default, not looked up).

> **Note:** The retaining wall checks overturning itself, according to type 1 with γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, table 1); the table shows it as well.

**Angle of internal friction, characteristic, “Moraine”**

$$
\varphi'_k = 36{}^{\circ}
$$

**Partial factor for the angle of internal friction** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angle of internal friction, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Cohesion, characteristic, “Moraine”**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Partial factor for cohesion** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_c = 1.5
$$

**Cohesion, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Volume load of the soil, without partial factor, “Moraine”** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the soil below the groundwater, saturated, “Moraine”** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the groundwater, “Water”**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the soil under buoyancy**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Permanent surcharge beside the foundation** *(ch. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Width of the foundation**

$$
b = 3.1\,\mathrm{m}
$$

**Depth of the highest groundwater table below terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Depth of the foundation base below terrain**

$$
t = 1\,\mathrm{m}
$$

**Inclination of the foundation base**

$$
\alpha = 0{}^{\circ}
$$

**Inclination of the terrain**

$$
\beta = 0{}^{\circ}
$$

**Resistance factor for bearing capacity failure and sliding** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Bearing capacity failure

**Extended bearing capacity failure formula** *(ch. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Note:** General shear. Under pad and strip footings, flexible slabs and construction works without sufficient stiffness, the book advises assuming local shear or calculating with a width of about b/2: there the soil can fail on both sides at once (ch. 9.2.7).

> **Assumption:** If the load is eccentric, the full b still applies in the depth factor and for the sliding mass: the book does not say which one. With b the depth factor is smaller and the sliding mass larger, so that the groundwater reaches into it sooner – both on the safe side (by default, not looked up).

#### Bearing capacity factors

**Bearing capacity factor for the lateral surcharge** *(ch. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Bearing capacity factor for cohesion** *(ch. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Bearing capacity factor for the weight of the sliding mass** *(ch. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Sliding mass and groundwater

**Extent of the sliding mass** *(ch. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 14.24\,\mathrm{m}
\end{aligned}
$$

**Depth of the sliding mass** *(ch. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 5.12\,\mathrm{m}
\end{aligned}
$$

> **Assumption:** The soil is uniform down to H\_Gl below the foundation base, as the book assumes (ch. 9.2.10). For layered soil, SIA 267:2013, 8.4.4.1, allows cautiously averaged values over the layers affected by the failure.

**Overburden at the level of the foundation base, Case 2: groundwater at the level of the foundation base** *(ch. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Volume load in the sliding mass, below water** *(ch. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Shape, depth, terrain and base

Strip: L tends to infinity and b/L to zero – the shape factors are 1.

**Shape factor for cohesion** *(ch. 9.2.12, table 9.2.13)*

$$
s_c = 1
$$

**Shape factor for the lateral surcharge** *(ch. 9.2.12, table 9.2.13)*

$$
s_q = 1
$$

**Shape factor for the weight of the sliding mass** *(ch. 9.2.12, table 9.2.13)*

$$
s_{\gamma} = 1
$$

**Angle of the embedment depth, in degrees** *(ch. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{3.1\,\mathrm{m}} = 17.9{}^{\circ}
$$

**Depth factor for cohesion** *(ch. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 17.9 = 1.13 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Depth factor for the lateral surcharge** *(ch. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 17.9 \\
  &= 1.09 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Depth factor for the weight of the sliding mass** *(ch. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Terrain inclination factor for cohesion** *(ch. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Terrain inclination factor for the surcharge and the sliding mass** *(ch. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

The same factor applies to the weight of the sliding mass: g\_γ = g\_q.

**Base inclination factor for cohesion** *(ch. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Base inclination factor for the lateral surcharge** *(ch. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Base inclination factor for the weight of the sliding mass** *(ch. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Assumption:** b\_γ with tan φ as in Table 9.2.18 – the text of the chapter says tan α; the table and the formula for b\_q use tan φ.

#### Bearing capacity failure – Weight unfavourable, γ\_G,sup

The load acts eccentrically: the calculation uses the effective area on which it is centred (SIA 267:2013, figure 4; ch. 9.2.11).

**Moment about the longitudinal axis; it shifts the load transversely**

$$
M_b = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{40.7\,\mathrm{kNm}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 0.121\,\mathrm{m}
$$

**Effective width** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.121\,\mathrm{m}\right| = 2.86\,\mathrm{m}
$$

**Inclination of the load** *(ch. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 13.2{}^{\circ}
$$

**Load inclination factor for the lateral surcharge** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.55
\end{aligned}
$$

**Load inclination factor for cohesion** *(ch. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.55 - \frac{1 - 0.55}{21.1 - 1} = 0.53
$$

**Load inclination factor for the weight of the sliding mass** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.43
\end{aligned}
$$

**Failure stress at the foundation base** *(ch. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.53 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.55 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.86\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.43 \cdot 1 \cdot 1 \\
  &= 518.9\,\mathrm{kPa}
\end{aligned}
$$

**Bearing capacity failure resistance** *(ch. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 518.9\,\mathrm{kPa}\right] \cdot 2.86\,\mathrm{m}}{1.2} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
N_{Ed} = 336.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{1235.9\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 3.67 \quad \Rightarrow \quad \text{satisfied}
$$

#### Bearing capacity failure – Weight favourable, γ\_G,inf

The load acts eccentrically: the calculation uses the effective area on which it is centred (SIA 267:2013, figure 4; ch. 9.2.11).

**Moment about the longitudinal axis; it shifts the load transversely**

$$
M_b = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{73.9\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.327\,\mathrm{m}
$$

**Effective width** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.327\,\mathrm{m}\right| = 2.45\,\mathrm{m}
$$

**Inclination of the load** *(ch. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 19.2{}^{\circ}
$$

**Load inclination factor for the lateral surcharge** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.41
\end{aligned}
$$

**Load inclination factor for cohesion** *(ch. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.41 - \frac{1 - 0.41}{21.1 - 1} = 0.38
$$

**Load inclination factor for the weight of the sliding mass** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.27
\end{aligned}
$$

**Failure stress at the foundation base** *(ch. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.38 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.41 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.45\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.27 \cdot 1 \cdot 1 \\
  &= 346.7\,\mathrm{kPa}
\end{aligned}
$$

**Bearing capacity failure resistance** *(ch. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 346.7\,\mathrm{kPa}\right] \cdot 2.45\,\mathrm{m}}{1.2} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{706.6\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 3.12 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Weight favourable, γ\_G,inf (smallest degree of compliance).

**Base friction angle relative to the angle of internal friction, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Sliding

**Base friction angle, characteristic** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Base friction angle, design value** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

The cohesion does not count in the base joint: SIA 267:2013, 8.4.1.2, permits it only where it is certain to remain permanently.

#### Sliding – Weight unfavourable, γ\_G,sup

**Sliding resistance** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{336.8\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{163.8\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 2.08 \quad \Rightarrow \quad \text{satisfied}
$$

#### Sliding – Weight favourable, γ\_G,inf

**Sliding resistance** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{226.1\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{110\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 1.39 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Weight favourable, γ\_G,inf (smallest degree of compliance).

### Settlement: L-shaped retaining wall

### From the retaining wall “L-shaped retaining wall”

This entry belongs to the retaining wall “L-shaped retaining wall”: every calculation recreates it from the wall, and it can only be changed there. From the wall in service: the mean contact pressure in the foundation base, σ = 79.7 kN/m². Up to the effective stress that the soil carried there before excavation, measured from the terrain in front, σ'\_v = 21.6 kN/m², it presses the soil again, q\_W = 21.6 kN/m²; the rest presses it for the first time, q\_E = 58.1 kN/m². The backfill also presses on the ground; the app does not compute its settlement.

> **Note:** The base slab is not rigid, K \< 0.1 (Kap. 11.3): the settlement is computed as flexible, below the middle.

> **Assumption:** The eccentricity of the load tilts the foundation; the settlement is calculated with the mean contact pressure (by default, not looked up).

**Width of the foundation**

$$
B = 3.1\,\mathrm{m}
$$

**Contact pressure from reloading** *(ch. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Contact pressure from first loading** *(ch. 8.5)*

$$
q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Permissible settlement, to be specified for each construction works** *(SIA 267:2013, 8.5.4.1; ch. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Maximum thickness of a sublayer** *(ch. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Thickness of Layer 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**M\_E value of Layer 1, first loading, “Moraine”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E value of Layer 1, reloading, “Moraine”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Settlement

**Settlement of a sublayer** *(ch. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Influence factor below the centre

Flexible strip: calculated below the centre, where the settlement trough is deepest.

**Distance of the centre from the edge** *(ch. 8.10)*

$$
y_M = \frac{B}{2} = \frac{3.1\,\mathrm{m}}{2} = 1.55\,\mathrm{m}
$$

**Influence factor of the strip: the corner formula as the length a tends to infinity – on each side of the point two rectangles, extending lengthwise in both directions** *(ch. 3.5; Annex, table A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Sublayers

Each layer in sublayers of equal thickness of at most Δz\_max = 0.5 m; J at the top and bottom, averaged (ch. 8.3, table 8.4). z from the foundation base.

**Settlement per sublayer**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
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

**Settlement per layer**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.30$ | $2.03$ | $2.34$ |

At the bottom of the lowest layer, z = 5.40 m below the foundation base, J = 0.347 of the contact pressure still arrives; below that, the ground is taken as incompressible (ch. 8.4).

#### Settlement against admissible settlement

**Settlement from reloading** *(ch. 8.5)*

$$
s_W = \sum \Delta s_W = 0.3\,\mathrm{mm}
$$

**Settlement from first loading** *(ch. 8.5)*

$$
s_E = \sum \Delta s_E = 2\,\mathrm{mm}
$$

**Settlement** *(ch. 8.2, 8.5)*

$$
s = s_W + s_E = 0.3\,\mathrm{mm} + 2\,\mathrm{mm} = 2.3\,\mathrm{mm}
$$

**Settlement against admissible settlement**

$$
s = 2.3\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{2.3\,\mathrm{mm}} = 8.56 \quad \Rightarrow \quad \text{satisfied}
$$

### Retaining wall: Gravity wall

**Height of the retaining wall from the foundation base to the top**

$$
H = 3\,\mathrm{m}
$$

**Width of the retaining wall at the top**

$$
d_o = 0.5\,\mathrm{m}
$$

**Projection of the front face towards the bottom**

$$
a_V = 1.1\,\mathrm{m}
$$

**Projection of the rear face towards the bottom**

$$
a_H = 0.4\,\mathrm{m}
$$

**Inclination of the terrain behind the retaining wall** *(ch. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Permanent surcharge on the terrain** *(ch. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Variable surcharge on the terrain** *(ch. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Depth of the foundation base below the terrain in front**

$$
t = 1\,\mathrm{m}
$$

**Permanent axial force at the head of the retaining wall**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Permanent horizontal force at the head of the retaining wall**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Permanent moment at the head of the retaining wall**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Variable axial force at the head of the retaining wall**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Variable horizontal force at the head of the retaining wall**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Variable moment at the head of the retaining wall**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Share of the earth pressure at rest in the increased active earth pressure**

$$
\mu = 0.5
$$

**Load factor of the weight, unfavourable** *(SIA 260:2013, table 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Load factor of the weight, favourable, for bearing capacity failure and sliding** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Load factor of the weight, favourable, for overturning** *(SIA 260:2013, 4.4.3.2, table 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Load factor of the variable loads other than the earth pressure** *(SIA 260:2013, table 1)*

$$
\gamma_Q = 1.5
$$

**Load factor of the earth pressure from soil and surcharge** *(SIA 260:2013, table 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Share of the variable loads in service**

$$
\psi = 1
$$

**Thickness of Layer 1**

$$
d_{1} = 2.4\,\mathrm{m}
$$

**Volume load of Layer 1 above the groundwater, “Gravel, sandy”**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 1 below the groundwater, “Gravel, sandy”**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 1, characteristic, “Gravel, sandy”**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Cohesion of Layer 1, characteristic, “Gravel, sandy”**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Thickness of Layer 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Volume load of Layer 2 above the groundwater, “Moraine”**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of Layer 2 below the groundwater, “Moraine”**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angle of internal friction of Layer 2, characteristic, “Moraine”**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Cohesion of Layer 2, characteristic, “Moraine”**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Gravitational acceleration for the self-weight (as set by the user)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Shape

> **Assumption:** The retaining wall in section, per metre of length. x counts from the front edge of the foundation base backwards, the depth from the top of the retaining wall downwards; the layers are horizontal, in front as well as behind.

**Width of the foundation base**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

#### Weights

**Weight density of the unreinforced concrete**

$$
\gamma_c = \rho_c \cdot g = 2400\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 24\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Weight of the retaining wall**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H = 24\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.5\,\mathrm{m} + 2\,\mathrm{m}}{2} \cdot 3\,\mathrm{m} = 90\,\mathrm{kN}/\mathrm{m}
$$

The soil on an inclined front face counts as weight, above the groundwater with γ, below it with γ\_g. A weight at the distance x from the front edge turns with G · (B/2 − x) about the middle of the foundation base.

**Weights and their position**

| Body | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Retaining wall | $G_M$ | $90.0$ | $1.140$ |
| Soil on the front face | $G_V$ | $3.9$ | $0.121$ |

### Earth pressure for stability

> **Assumption:** The earth pressure acts directly on the rear face of the retaining wall, inclined where the face is, with the friction of a rough wall (SIA 267:2013, 12.4.2.2).

> **Assumption:** The wall in section, per metre of length. The depth z is measured vertically downwards from the top of the wall; the layers lie horizontally one below the other from the top, the terrain surface starts at the top and is inclined at β. The surcharge lies unlimited and uniform on the terrain surface, per square metre in plan view; below the groundwater table, the water is hydrostatic.

> **Assumption:** α is positive where the top of the wall overhangs the soil, β where the terrain surface rises away from the wall, δ where the soil settles along the wall (ch. 9.3.13, figure 9.3.12 and 9.3.13). e\_h presses against the wall, e\_v is positive where the soil drags the wall downwards.

> **Assumption:** The earth pressure is an action from the ground: calculated with the characteristic values of the soil (SIA 261:2020, 4.3.2.1, eq. (2)), factored with the load factor of SIA 260 (SIA 267:2013, 5.3.3.1). The partial factors γ\_φ and γ\_c (SIA 267:2013, table 1) therefore do not enter.

#### Wall and soil

**Wall**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | no groundwater | – |

The active earth pressure is calculated. The wall is rough: δ = 2/3 · φ'\_k for active earth pressure, δ = β for earth pressure at rest, δ = −φ'\_k / 2 for passive earth pressure (SIA 267:2013, 12.4.2.2, eq. (74) to (76)).

**Layers**

| Layer | Behaviour | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | drained | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drained | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Active earth pressure according to Coulomb** *(ch. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Horizontal and vertical** *(ch. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Active earth pressure**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Moraine | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

#### Distribution over the depth

**Stresses in the soil** *(ch. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Active earth pressure** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Where the active earth pressure with cohesion would be below 5 kN/m², 5 kN/m² applies (SIA 261:2020, 4.3.2.2). How far down is by default, not looked up: until the computed value reaches 5 kN/m² – so the distribution does not jump.

What the variable surcharge contributes is the earth pressure with it minus that without it; where it shifts the tension zone, this can be negative in places.

**Distribution, characteristic**

| $z\ [\mathrm{m}]$ | Layer | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravel, sandy | $0.00$ | $0.00$ | $2.92$ | $1.61$ | $0.00$ |
| $2.40$ | Gravel, sandy | $50.40$ | $0.00$ | $17.64$ | $9.75$ | $0.00$ |
| $2.40$ | Moraine | $50.40$ | $0.00$ | $10.08$ | $6.20$ | $0.00$ |
| $3.00$ | Moraine | $63.60$ | $0.00$ | $13.37$ | $8.22$ | $0.00$ |

#### Resultants

**Force and point of application per metre of wall**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Characteristic values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $23.2$ | $13.2$ | $1.87$ | $1.89$ |
| Variable surcharge | $8.5$ | $4.8$ | $1.46$ | $1.49$ |
| Water | $0.0$ | $0.0$ | – | – |
| Total | $31.7$ | $18.0$ | $1.76$ | $1.78$ |

### Earth pressure for concrete and service

In service, the retaining wall moves less, and the backfill is compacted: as a rule, at least the increased active earth pressure applies there (SIA 267:2013, 12.4.3.2, 12.4.3.3). The concrete is computed with it too.

#### Wall and soil

**Wall**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | no groundwater | – |

The increased active earth pressure is calculated, with μ = 0.5 between active earth pressure and earth pressure at rest. The wall is rough: δ = 2/3 · φ'\_k for active earth pressure, δ = β for earth pressure at rest, δ = −φ'\_k / 2 for passive earth pressure (SIA 267:2013, 12.4.2.2, eq. (74) to (76)).

**Layers**

| Layer | Behaviour | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | drained | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moraine | drained | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficients

**Active earth pressure according to Coulomb** *(ch. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Coefficient of earth pressure at rest for normally consolidated soil** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal and vertical** *(ch. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Active earth pressure**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Moraine | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

**Earth pressure at rest**

| Layer | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $32.0$ | $0.0$ | $0.470$ | $0.466$ | $0.062$ |
| Moraine | $36.0$ | $0.0$ | $0.412$ | $0.409$ | $0.054$ |

#### Distribution over the depth

**Stresses in the soil** *(ch. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Active earth pressure** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Earth pressure at rest** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Increased active, per component** *(by default, not looked up)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Assumption:** The share μ is by default, not looked up; the default is μ = 0.5, the mean of active earth pressure and earth pressure at rest.

The earth pressure at rest is calculated without cohesion.

On the inclined wall, K\_0 applies as on a vertical one, at δ to the normal of the wall – by default, not looked up.

Where the active earth pressure with cohesion would be below 5 kN/m², 5 kN/m² applies (SIA 261:2020, 4.3.2.2). How far down is by default, not looked up: until the computed value reaches 5 kN/m² – so the distribution does not jump.

What the variable surcharge contributes is the earth pressure with it minus that without it; where it shifts the tension zone, this can be negative in places.

**Distribution, characteristic**

| $z\ [\mathrm{m}]$ | Layer | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Gravel, sandy | $0.00$ | $0.00$ | $3.79$ | $1.12$ | $0.00$ |
| $2.40$ | Gravel, sandy | $50.40$ | $0.00$ | $22.89$ | $6.75$ | $0.00$ |
| $2.40$ | Moraine | $50.40$ | $0.00$ | $17.38$ | $4.74$ | $0.00$ |
| $3.00$ | Moraine | $63.60$ | $0.00$ | $21.72$ | $6.12$ | $0.00$ |

#### Resultants

**Force and point of application per metre of wall**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Characteristic values**

| Cause | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Soil with permanent surcharge | $32.7$ | $9.4$ | $1.93$ | $1.91$ |
| Variable surcharge | $11.1$ | $3.3$ | $1.47$ | $1.48$ |
| Water | $0.0$ | $0.0$ | – | – |
| Total | $43.7$ | $12.7$ | $1.81$ | $1.80$ |

> **Assumption:** Without groundwater: a drain keeps the water behind the retaining wall below the foundation base. The bearing capacity failure is computed with a water level at its height.

### Forces at the foundation base

N presses downwards, T pushes forwards, M turns about the middle of the foundation base and is positive where it raises the contact pressure at the front edge. All forces per metre of retaining wall.

**Sum at the foundation base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Weight unfavourable, γ\_G,sup

For bearing capacity failure and sliding: the weight unfavourable, with the variable vertical loads.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $1.35$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $1.35$ |
| Earth pressure from soil and permanent surcharge | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Earth pressure from variable surcharge | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Axial force at the foundation base**

$$
N_S = 151\,\mathrm{kN}/\mathrm{m}
$$

**Shear in the foundation base**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 106.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 44.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Weight favourable, γ\_G,inf

For bearing capacity failure and sliding: the weight favourable, without the variable vertical loads.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Earth pressure from soil and permanent surcharge | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Earth pressure from variable surcharge | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Axial force at the foundation base**

$$
N_S = 118.2\,\mathrm{kN}/\mathrm{m}
$$

**Shear in the foundation base**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 94.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 23.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Overturning, type 1

For overturning, limit state type 1: the weight favourable; a variable vertical load counts only where it increases the eccentricity.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $0.90$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $0.90$ |
| Earth pressure from soil and permanent surcharge | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Earth pressure from variable surcharge | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Axial force at the foundation base**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 91.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 17.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, for the kern

In service, for the kern: everything with a factor of 1, the variable loads times ψ; a variable vertical load counts only where it increases the eccentricity.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Earth pressure from soil and permanent surcharge | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Earth pressure from variable surcharge | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Axial force at the foundation base**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Service, for the settlement

In service, for the settlement: everything with a factor of 1, the variable loads times ψ.

**Actions, characteristic, and their factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Earth pressure from soil and permanent surcharge | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Earth pressure from variable surcharge | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Axial force at the foundation base**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Forces in the retaining wall

> **Assumption:** Unreinforced concrete suits massive parts that mainly carry compression, without a significant earthquake and without restraint (SIA 262:2025, 5.5.1.1). Its tensile strength does not count.

> **Assumption:** The retaining wall is checked at 10 evenly spaced horizontal joints. Above each one acts what acts on the whole wall at the foundation base, with the earth pressure for concrete and service; the water also presses into the joint. It is computed with γ\_G,sup = 1.35 and γ\_G,inf = 1.00, each with and without the variable axial force at the head with γ\_Q = 1.50 – as specified, not looked up.

**The joints, z from the top: thickness, forces in the case with the largest eccentricity, and the eccentricity in service**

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

#### Not calculated

> **Note:** Without reinforcement, nothing distributes the cracks from shrinkage and temperature: movement joints across the retaining wall help (SIA 262:2025, 5.4.1).

> **Note:** Not computed is the pressure caused by compacting behind the retaining wall (SIA 267:2013, 12.4.3.6).

> **Note:** Whether the whole hillside slides together with the retaining wall is not checked by this app: the app “Slope” computes that.

### Overturning

At the foundation base, from the calculation of the retaining wall – Overturning, type 1.

**Axial force at the foundation base**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e = \frac{M_S}{N_S} = \frac{24.6\,\mathrm{kNm}/\mathrm{m}}{108.8\,\mathrm{kN}/\mathrm{m}} = 0.226\,\mathrm{m}
$$

**Width of the foundation base**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Limit eccentricity: twice the kern radius** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**The base joint opens at most up to the axis**

$$
\left|e\right| = 0.226\,\mathrm{m} \quad \le \quad e_{gr} = 0.667\,\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.226\,\mathrm{m}} = 2.95 \quad \Rightarrow \quad \text{satisfied}
$$

### Resultant within the kern

At the foundation base, from the calculation of the retaining wall – Service, for the kern.

**Axial force at the foundation base**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the foundation base, positive forwards**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e = \frac{M_S}{N_S} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

**Width of the foundation base**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Kern radius** *(ch. 11.4)*

$$
e_K = \frac{B}{6} = \frac{2\,\mathrm{m}}{6} = 0.333\,\mathrm{m}
$$

**The resultant lies within the kern**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_K = 0.333\,\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.333\,\mathrm{m}}{0.3\,\mathrm{m}} = 1.11 \quad \Rightarrow \quad \text{satisfied}
$$

### Eccentric compression in the retaining wall

Checked at 10 evenly spaced horizontal joints, the lowest one at the foundation base; the governing one is shown here.

Governing: Weight favourable, γ\_G,inf, without variable vertical load.

**Depth of the joint below the top of the retaining wall**

$$
z = 3\,\mathrm{m}
$$

**What acts above the joint, characteristic, and the factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Earth pressure from soil and permanent surcharge | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Earth pressure from variable surcharge | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Thickness of the retaining wall at the joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Axial force in the joint**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the joint, positive forwards**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity in the joint**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Compressive strength of the unreinforced concrete** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

The concrete carries no tension: the compression zone lies centrally about the resultant and is d − 2·\|e\| wide. At its full strength, this gives the largest eccentricity.

**Largest eccentricity the concrete can carry** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right) = \frac{2\,\mathrm{m}}{2} \cdot \left(1 - \frac{111.1\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 0.997\,\mathrm{m}
$$

**Eccentricity at most as large as the concrete can carry**

$$
\left|e\right| = 0.418\,\mathrm{m} \quad \le \quad e_{Rd} = 0.997\,\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,M-N} = \frac{e_{Rd}}{\left|e\right|} = \frac{0.997\,\mathrm{m}}{0.418\,\mathrm{m}} = 2.38 \quad \Rightarrow \quad \text{satisfied}
$$

### Open joint in the retaining wall

Checked at 10 evenly spaced horizontal joints, the lowest one at the foundation base; the governing one is shown here.

**Depth of the joint below the top of the retaining wall**

$$
z = 3\,\mathrm{m}
$$

**What acts above the joint, characteristic, and the factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Earth pressure from soil and permanent surcharge | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Earth pressure from variable surcharge | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Thickness of the retaining wall at the joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Axial force in the joint**

$$
N_{ser} = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the joint, positive forwards**

$$
M_{ser} = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity in the joint**

$$
e = \frac{M_{ser}}{N_{ser}} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

> **Assumption:** In service, a joint in the retaining wall may open at most up to its middle – as specified, not looked up: for unreinforced concrete (SIA 262:2025, 5.5.1), no limit is given.

**Limit of the eccentricity in service**

$$
e_{max} = \frac{d}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**The joint opens at most up to its middle**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_{max} = 0.667\,\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,KL} = \frac{e_{max}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.3\,\mathrm{m}} = 2.22 \quad \Rightarrow \quad \text{satisfied}
$$

### Shear in the retaining wall

Checked at 10 evenly spaced horizontal joints, the lowest one at the foundation base; the governing one is shown here.

Governing: Weight favourable, γ\_G,inf, without variable vertical load.

**Depth of the joint below the top of the retaining wall**

$$
z = 3\,\mathrm{m}
$$

**What acts above the joint, characteristic, and the factors**

| Action | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Retaining wall | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Soil on the front face | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Earth pressure from soil and permanent surcharge | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Earth pressure from variable surcharge | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Thickness of the retaining wall at the joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Shear in the joint**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}
$$

**Axial force in the joint**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment about the middle of the joint, positive forwards**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity in the joint**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Compressed width of the joint** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right| = 2\,\mathrm{m} - 2 \cdot 0.418\,\mathrm{m} = 1.164\,\mathrm{m}
$$

**Compression in the joint, positive here**

$$
\sigma_d = \frac{N_{Ed}}{d_c} = \frac{111.1\,\mathrm{kN}/\mathrm{m}}{1.164\,\mathrm{m}} = 0.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Adhesion factor, construction joint: smooth** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
k_{c\tau} = 0.27
$$

**Friction factor, construction joint: smooth** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
k_{c\sigma} = 0.6
$$

**Shear strength of the joint** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
\begin{aligned}
  \tau_{cd,red} &= \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right) \\
  &= \min\left(0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} + 0.6 \cdot 0.1\,\mathrm{N}/\mathrm{mm}^{2};\; 0.30 \cdot 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}\right) \\
  &= 0.35\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Shear resistance of the joint**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c = 0.35\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.164\,\mathrm{m} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Shear against the resistance of the joint**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,V} = \frac{V_{Rd}}{V_{Ed}} = \frac{410.8\,\mathrm{kN}/\mathrm{m}}{59.1\,\mathrm{kN}/\mathrm{m}} = 6.96 \quad \Rightarrow \quad \text{satisfied}
$$

### Bearing capacity failure: Gravity wall

### From the retaining wall “Gravity wall”

This entry belongs to the retaining wall “Gravity wall”: every calculation recreates it from the wall, and it can only be changed there. Two combinations of the retaining wall: its weight once with γ\_G,sup = 1.35 and with the variable vertical loads, once with γ\_G,inf = 1.00 and without them (SIA 267:2013, 12.5.2.4, (82)); the less favourable one governs. The earth pressure carries γ\_G,Q in both. The depth t counts from the terrain in front. How large the forces are is shown in the derivation of the wall. For the lateral surcharge, the bearing capacity failure check uses the soil below the foundation base, “Moraine”, even where “Gravel, sandy” lies above it (by default, not looked up).

> **Note:** The retaining wall checks overturning itself, according to type 1 with γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, table 1); the table shows it as well.

**Angle of internal friction, characteristic, “Moraine”**

$$
\varphi'_k = 36{}^{\circ}
$$

**Partial factor for the angle of internal friction** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angle of internal friction, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Cohesion, characteristic, “Moraine”**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Partial factor for cohesion** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_c = 1.5
$$

**Cohesion, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Volume load of the soil, without partial factor, “Moraine”** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the soil below the groundwater, saturated, “Moraine”** *(SIA 267:2013, 5.3.2.2, table 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the groundwater, “Water”**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Volume load of the soil under buoyancy**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Permanent surcharge beside the foundation** *(ch. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Width of the foundation**

$$
b = 2\,\mathrm{m}
$$

**Depth of the highest groundwater table below terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Depth of the foundation base below terrain**

$$
t = 1\,\mathrm{m}
$$

**Inclination of the foundation base**

$$
\alpha = 0{}^{\circ}
$$

**Inclination of the terrain**

$$
\beta = 0{}^{\circ}
$$

**Resistance factor for bearing capacity failure and sliding** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Bearing capacity failure

**Extended bearing capacity failure formula** *(ch. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Note:** General shear. Under pad and strip footings, flexible slabs and construction works without sufficient stiffness, the book advises assuming local shear or calculating with a width of about b/2: there the soil can fail on both sides at once (ch. 9.2.7).

> **Assumption:** If the load is eccentric, the full b still applies in the depth factor and for the sliding mass: the book does not say which one. With b the depth factor is smaller and the sliding mass larger, so that the groundwater reaches into it sooner – both on the safe side (by default, not looked up).

#### Bearing capacity factors

**Bearing capacity factor for the lateral surcharge** *(ch. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Bearing capacity factor for cohesion** *(ch. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Bearing capacity factor for the weight of the sliding mass** *(ch. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Sliding mass and groundwater

**Extent of the sliding mass** *(ch. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 9.19\,\mathrm{m}
\end{aligned}
$$

**Depth of the sliding mass** *(ch. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 3.31\,\mathrm{m}
\end{aligned}
$$

> **Assumption:** The soil is uniform down to H\_Gl below the foundation base, as the book assumes (ch. 9.2.10). For layered soil, SIA 267:2013, 8.4.4.1, allows cautiously averaged values over the layers affected by the failure.

**Overburden at the level of the foundation base, Case 2: groundwater at the level of the foundation base** *(ch. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Volume load in the sliding mass, below water** *(ch. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Shape, depth, terrain and base

Strip: L tends to infinity and b/L to zero – the shape factors are 1.

**Shape factor for cohesion** *(ch. 9.2.12, table 9.2.13)*

$$
s_c = 1
$$

**Shape factor for the lateral surcharge** *(ch. 9.2.12, table 9.2.13)*

$$
s_q = 1
$$

**Shape factor for the weight of the sliding mass** *(ch. 9.2.12, table 9.2.13)*

$$
s_{\gamma} = 1
$$

**Angle of the embedment depth, in degrees** *(ch. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{2\,\mathrm{m}} = 26.6{}^{\circ}
$$

**Depth factor for cohesion** *(ch. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 26.6 = 1.19 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Depth factor for the lateral surcharge** *(ch. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 26.6 \\
  &= 1.13 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Depth factor for the weight of the sliding mass** *(ch. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Terrain inclination factor for cohesion** *(ch. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Terrain inclination factor for the surcharge and the sliding mass** *(ch. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

The same factor applies to the weight of the sliding mass: g\_γ = g\_q.

**Base inclination factor for cohesion** *(ch. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Base inclination factor for the lateral surcharge** *(ch. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Base inclination factor for the weight of the sliding mass** *(ch. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Assumption:** b\_γ with tan φ as in Table 9.2.18 – the text of the chapter says tan α; the table and the formula for b\_q use tan φ.

#### Bearing capacity failure – Weight unfavourable, γ\_G,sup

The load acts eccentrically: the calculation uses the effective area on which it is centred (SIA 267:2013, figure 4; ch. 9.2.11).

**Moment about the longitudinal axis; it shifts the load transversely**

$$
M_b = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{20.5\,\mathrm{kNm}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 0.135\,\mathrm{m}
$$

**Effective width** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.135\,\mathrm{m}\right| = 1.73\,\mathrm{m}
$$

**Inclination of the load** *(ch. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 15.8{}^{\circ}
$$

**Load inclination factor for the lateral surcharge** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.49
\end{aligned}
$$

**Load inclination factor for cohesion** *(ch. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.49 - \frac{1 - 0.49}{21.1 - 1} = 0.46
$$

**Load inclination factor for the weight of the sliding mass** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.36
\end{aligned}
$$

**Failure stress at the foundation base** *(ch. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.46 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.49 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.73\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.36 \cdot 1 \cdot 1 \\
  &= 405.1\,\mathrm{kPa}
\end{aligned}
$$

**Bearing capacity failure resistance** *(ch. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 405.1\,\mathrm{kPa}\right] \cdot 1.73\,\mathrm{m}}{1.2} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
N_{Ed} = 151\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{583.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 3.87 \quad \Rightarrow \quad \text{satisfied}
$$

#### Bearing capacity failure – Weight favourable, γ\_G,inf

The load acts eccentrically: the calculation uses the effective area on which it is centred (SIA 267:2013, figure 4; ch. 9.2.11).

**Moment about the longitudinal axis; it shifts the load transversely**

$$
M_b = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricity**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{23.7\,\mathrm{kNm}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 0.2\,\mathrm{m}
$$

**Effective width** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.2\,\mathrm{m}\right| = 1.6\,\mathrm{m}
$$

**Inclination of the load** *(ch. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 19.9{}^{\circ}
$$

**Load inclination factor for the lateral surcharge** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.4
\end{aligned}
$$

**Load inclination factor for cohesion** *(ch. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.4 - \frac{1 - 0.4}{21.1 - 1} = 0.37
$$

**Load inclination factor for the weight of the sliding mass** *(ch. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.26
\end{aligned}
$$

**Failure stress at the foundation base** *(ch. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.37 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.4 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.6\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.26 \cdot 1 \cdot 1 \\
  &= 316\,\mathrm{kPa}
\end{aligned}
$$

**Bearing capacity failure resistance** *(ch. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 316\,\mathrm{kPa}\right] \cdot 1.6\,\mathrm{m}}{1.2} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{421.2\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 3.56 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Weight favourable, γ\_G,inf (smallest degree of compliance).

**Base friction angle relative to the angle of internal friction, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Sliding

**Base friction angle, characteristic** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Base friction angle, design value** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

The cohesion does not count in the base joint: SIA 267:2013, 8.4.1.2, permits it only where it is certain to remain permanently.

#### Sliding – Weight unfavourable, γ\_G,sup

**Sliding resistance** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{151\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{73.4\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.72 \quad \Rightarrow \quad \text{satisfied}
$$

#### Sliding – Weight favourable, γ\_G,inf

**Sliding resistance** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{118.2\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Action against resistance**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Degree of compliance**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{57.5\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.34 \quad \Rightarrow \quad \text{satisfied}
$$

Governing: Weight favourable, γ\_G,inf (smallest degree of compliance).

### Settlement: Gravity wall

### From the retaining wall “Gravity wall”

This entry belongs to the retaining wall “Gravity wall”: every calculation recreates it from the wall, and it can only be changed there. From the wall in service: the mean contact pressure in the foundation base, σ = 53.3 kN/m². Up to the effective stress that the soil carried there before excavation, measured from the terrain in front, σ'\_v = 21.6 kN/m², it presses the soil again, q\_W = 21.6 kN/m²; the rest presses it for the first time, q\_E = 31.7 kN/m². The backfill also presses on the ground; the app does not compute its settlement.

> **Assumption:** The eccentricity of the load tilts the foundation; the settlement is calculated with the mean contact pressure (by default, not looked up).

**Width of the foundation**

$$
B = 2\,\mathrm{m}
$$

**Contact pressure from reloading** *(ch. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Contact pressure from first loading** *(ch. 8.5)*

$$
q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Permissible settlement, to be specified for each construction works** *(SIA 267:2013, 8.5.4.1; ch. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Maximum thickness of a sublayer** *(ch. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Thickness of Layer 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**M\_E value of Layer 1, first loading, “Moraine”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E value of Layer 1, reloading, “Moraine”** *(ch. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Settlement

**Settlement of a sublayer** *(ch. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Influence factor below point K

Rigid strip: calculated at the characteristic point K, 0.13 B from the edge, as for a rectangle whose length tends to infinity.

**Distance of point K from the edge** *(ch. 8.10, figure 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Influence factor of the strip: the corner formula as the length a tends to infinity – on each side of the point two rectangles, extending lengthwise in both directions** *(ch. 3.5; Annex, table A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Sublayers

Each layer in sublayers of equal thickness of at most Δz\_max = 0.5 m; J at the top and bottom, averaged (ch. 8.3, table 8.4). z from the foundation base.

**Settlement per sublayer**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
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

**Settlement per layer**

| Layer | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.21$ | $0.77$ | $0.98$ |

At the bottom of the lowest layer, z = 5.40 m below the foundation base, J = 0.223 of the contact pressure still arrives; below that, the ground is taken as incompressible (ch. 8.4).

#### Settlement against admissible settlement

**Settlement from reloading** *(ch. 8.5)*

$$
s_W = \sum \Delta s_W = 0.2\,\mathrm{mm}
$$

**Settlement from first loading** *(ch. 8.5)*

$$
s_E = \sum \Delta s_E = 0.8\,\mathrm{mm}
$$

**Settlement** *(ch. 8.2, 8.5)*

$$
s = s_W + s_E = 0.2\,\mathrm{mm} + 0.8\,\mathrm{mm} = 1\,\mathrm{mm}
$$

**Settlement against admissible settlement**

$$
s = 1\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Degree of compliance**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{1\,\mathrm{mm}} = 20.41 \quad \Rightarrow \quad \text{satisfied}
$$

### Earthquake: Wohnhaus

**Behaviour factor in x** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_x = 1.5
$$

**Behaviour factor in y** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_y = 1.5
$$

**Storey height**

$$
h_{1} = 3\,\mathrm{m}
$$

**Permanent load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,1} = 2500\,\mathrm{kN}
$$

**Imposed load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,1} = 800\,\mathrm{kN}
$$

**Coefficient of the imposed load, quasi-permanent** *(SIA 260:2013, Annex A, table 2)*

$$
\psi_{2,1} = 0.3
$$

**Share of the uncracked flexural stiffness** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,1} = 0.5
$$

**Storey height**

$$
h_{2} = 3\,\mathrm{m}
$$

**Permanent load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,2} = 2500\,\mathrm{kN}
$$

**Imposed load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,2} = 800\,\mathrm{kN}
$$

**Coefficient of the imposed load, quasi-permanent** *(SIA 260:2013, Annex A, table 2)*

$$
\psi_{2,2} = 0.3
$$

**Share of the uncracked flexural stiffness** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,2} = 0.5
$$

**Storey height**

$$
h_{3} = 3\,\mathrm{m}
$$

**Permanent load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,3} = 2500\,\mathrm{kN}
$$

**Imposed load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,3} = 800\,\mathrm{kN}
$$

**Coefficient of the imposed load, quasi-permanent** *(SIA 260:2013, Annex A, table 2)*

$$
\psi_{2,3} = 0.3
$$

**Share of the uncracked flexural stiffness** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,3} = 0.5
$$

**Storey height**

$$
h_{4} = 3\,\mathrm{m}
$$

**Permanent load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,4} = 2000\,\mathrm{kN}
$$

**Imposed load of the storey** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,4} = 0\,\mathrm{kN}
$$

**Coefficient of the imposed load, quasi-permanent** *(SIA 260:2013, Annex A, table 2)*

$$
\psi_{2,4} = 0.3
$$

**Share of the uncracked flexural stiffness** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,4} = 0.5
$$

#### Core “Kern aus vier Wänden”

4 separate parts – polygons that share no edge: each counts about its own centroid.

**Second moments of area of the core, per part about its centroid** *(by default, not looked up)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Parts of the core – area and centroid in the drawing, the second moments of area about their own centroid**

| Part | Polygons | $A\ [\mathrm{m}^2]$ | $y_S\ [\mathrm{m}]$ | $z_S\ [\mathrm{m}]$ | $I_y\ [\mathrm{m}^4]$ | $I_z\ [\mathrm{m}^4]$ | $I_{yz}\ [\mathrm{m}^4]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Polygon 1 | $1.250$ | $6.000$ | $0.125$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 2 | Polygon 2 | $1.250$ | $6.000$ | $9.875$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 3 | Polygon 3 | $1.250$ | $0.125$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |
| 4 | Polygon 4 | $1.250$ | $11.875$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |

**Second moment of area about y of the core “Kern aus vier Wänden”**

$$
I_y = 5.2214\,\mathrm{m}^{4}
$$

**Second moment of area about z of the core “Kern aus vier Wänden”**

$$
I_z = 5.2214\,\mathrm{m}^{4}
$$

**Product of inertia of the core “Kern aus vier Wänden”**

$$
I_{yz} = 0\,\mathrm{m}^{4}
$$

### Equivalent static force method

#### Site and construction works

**Seismic zone Z1b** *(SIA 261:2020, 16.2.1.2)*

$$
a_{gd} = 0.8\,\mathrm{m}/\mathrm{s}^{2}
$$

**Subsoil class C** *(SIA 261:2020, 16.2.2, table 24)*

$$
S = 1.45
$$

**structure class I** *(SIA 261:2020, 16.3, table 25)*

$$
\gamma_f = 1
$$

**Subsoil class C** *(SIA 261:2020, 16.2.2, table 24)*

$$
T_B = 0.1\,\mathrm{s}
$$

**Subsoil class C** *(SIA 261:2020, 16.2.2, table 24)*

$$
T_C = 0.4\,\mathrm{s}
$$

**Subsoil class C** *(SIA 261:2020, 16.2.2, table 24)*

$$
T_D = 2\,\mathrm{s}
$$

**Acceleration due to gravity, as for the self-weight** *(by default, not looked up)*

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Weights of the storeys

**Weight and height of a storey** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Storeys, from the bottom**

| Storey | $h\ [\mathrm{m}]$ | $z\ [\mathrm{m}]$ | $G_k\ [\mathrm{kN}]$ | $Q_k\ [\mathrm{kN}]$ | $\psi_2$ | $W\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $3.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 2: 1. OG | $3.00$ | $6.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 3: 2. OG | $3.00$ | $9.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 4: Dach | $3.00$ | $12.00$ | $2000$ | $0$ | $0.3$ | $2000$ |

**Weight of the building** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i = 10220\,\mathrm{kN}
$$

> **Note:** Not calculated: torsion (16.5.2.7), the vertical component (16.5.4) and secondary structural members (16.7).

#### Direction x

**Flexural stiffness of the core in one storey** *(SIA 261:2020, 16.5.5.2; by default, not looked up)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Flexural stiffness of the core in x, from the bottom – a force in x bends it about z, with I\_z**

| Storey | Core | $I_z\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Displacement of the roof from one storey – by the principle of virtual work, M from the weights, a from a force of 1 at the roof** *(SIA 261:2020, 16.5.2.3, (40); by default, not looked up)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Displacement per storey in x, from the bottom – u: at the floor slab below, o: at its own**

| Storey | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Displacement of the roof, the weights acting horizontally in x on the core** *(SIA 261:2020, 16.5.2.3, (40); by default, not looked up)*

$$
u_x = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Fundamental period of vibration in x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_x\ \text{in}\ \mathrm{m}\right)
$$

**Design spectrum at T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Equivalent static force in x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Distribution over the storeys** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Forces per storey in x – V and M: shear force and moment below the storey, at the level of the floor slab beneath**

| Storey | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Overturning moment at the base in x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Per part of the core at the base in x – according to its share of the flexural stiffness; E\_cm and η\_EI are the same for all (by default, not looked up)**

| Part | $I_z\ [\mathrm{m}^4]$ | $I_z / \sum I_z$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 2 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 3 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 4 | $0.0065$ | $0.001$ | $2.5$ | $21$ |

##### Uplift and overturning in x, with q = 1.0

**Design spectrum at T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Equivalent static force for uplift and overturning** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,x}(q = 1) = S_{d,x}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Overturning moment for uplift and overturning** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,x}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### Direction y

**Flexural stiffness of the core in one storey** *(SIA 261:2020, 16.5.5.2; by default, not looked up)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Flexural stiffness of the core in y, from the bottom – a force in y bends it about y, with I\_y**

| Storey | Core | $I_y\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Displacement of the roof from one storey – by the principle of virtual work, M from the weights, a from a force of 1 at the roof** *(SIA 261:2020, 16.5.2.3, (40); by default, not looked up)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Displacement per storey in y, from the bottom – u: at the floor slab below, o: at its own**

| Storey | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Displacement of the roof, the weights acting horizontally in y on the core** *(SIA 261:2020, 16.5.2.3, (40); by default, not looked up)*

$$
u_y = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Fundamental period of vibration in y** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,y} = 2 \cdot \sqrt{u_y} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_y\ \text{in}\ \mathrm{m}\right)
$$

**Design spectrum at T₁ in y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_y} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Equivalent static force in y** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,y} = S_{d,y} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Distribution over the storeys** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Forces per storey in y – V and M: shear force and moment below the storey, at the level of the floor slab beneath**

| Storey | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Overturning moment at the base in y**

$$
M_{0,y} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Per part of the core at the base in y – according to its share of the flexural stiffness; E\_cm and η\_EI are the same for all (by default, not looked up)**

| Part | $I_y\ [\mathrm{m}^4]$ | $I_y / \sum I_y$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 2 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 3 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 4 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |

##### Uplift and overturning in y, with q = 1.0

**Design spectrum at T₁ in y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Equivalent static force for uplift and overturning** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,y}(q = 1) = S_{d,y}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Overturning moment for uplift and overturning** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,y}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### Does the method apply?

**Limit of the fundamental period of vibration** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C = 4 \cdot 0.4\,\mathrm{s} = 1.6\,\mathrm{s}
$$

**Fundamental period of vibration in x**

$$
T_{1,x} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Degree of compliance**

$$
\alpha_{eff,x} = \frac{T_{1,max}}{T_{1,x}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{satisfied}
$$

**Fundamental period of vibration in y**

$$
T_{1,y} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Degree of compliance**

$$
\alpha_{eff,y} = \frac{T_{1,max}}{T_{1,y}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{satisfied}
$$

Plan and elevation are regular, as stated, and the weight does not increase upwards (16.5.1.3, 16.5.1.4).

## Formulas used

### Cross-section

**Reinforcement area over the width b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Reinforcement quantity per cubic metre of concrete**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h}
$$

**Height of the spacers**

$$
h_{Dist} = \text{Top of inner bottom layer of reinforcement} - \text{Bottom of inner top layer of reinforcement}
$$

### Concrete

**Coefficient accounting for the reduction in strength** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right]
$$

**Design value of the concrete compressive strength** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c}
$$

**Mean value of the cylinder compressive strength** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Mean value of the modulus of elasticity** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} \quad \left(f_{cm}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Design value of the limiting shear stress** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Design value of the modulus of elasticity** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}}
$$

### Reinforcing steel

**Design value of the yield strength** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s}
$$

**Design value of the yield strength in compression** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s}
$$

### Bending and axial force

Compression zone as a rectangular stress block of depth 0.85·x with f\_cd throughout; steel in compression is disregarded. The reinforcement is combined into one layer per side, and the moment refers to half the depth of the cross-section.

**Centroid of the combined layer – layer 2 Basic reinforcement + layer 2 Additional reinforcement**

$$
z_{2,x} = \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}}
$$

**Reinforcement area of the combined layer**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z}
$$

**Uniform compression, without reinforcement** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd}
$$

**Both layers yield in tension** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
N_{Rd}^{+} = A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd}
$$

**Forces times lever arm about mid-depth**

$$
M_{Rd}(N_{Rd}^{+}) = A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right)
$$

**Effective depth of the bottom layer, from the compressed top edge**

$$
d_{2,x} = z_{2,x}
$$

**Depth of the compression zone from the equilibrium of forces** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}}
$$

**Moment resistance under pure bending**

$$
M_{Rd}(N_{Ed}=0)^{+} = A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right)
$$

**Neutral axis at mid-height**

$$
x^{+} = \frac{h}{2}
$$

**Strain of the tension reinforcement** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, table 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}}
$$

**Steel stress, at most the yield strength** *(SIA 262:2025, 4.2.2.2, figure 16)*

$$
\sigma_{sd} = \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right]
$$

**Equilibrium of forces**

$$
N_{Rd}^{+} = -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd}
$$

**Moment equilibrium about mid-height**

$$
M_{Rd}^{+} = \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right]
$$

**Effective depth of the top layer, from the compressed bottom edge**

$$
d_{3,x} = h - z_{3,x}
$$

**Resistance at N\_Ed – a vertex lies exactly there**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+}
$$

**Degree of compliance**

$$
\alpha_{eff,x} = \frac{M_{Rd}}{M_{Ed}}
$$

**Resistance at fixed N\_Ed**

$$
M_{Rd} = M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right)
$$

### Deformation

A deflection determined with the stiffness E\_cm applies to the uncracked slab. The cracked one is softer, and under sustained load the concrete undergoes creep; the factor ω\_w estimates by how much both increase the deflection. It depends only on the slab and on the side in tension: ω\_w for tension at the bottom, ω\_w′ for tension at the top.

Uncracked, only creep increases the deflection: ω\_I = 1 + φ. For the largely cracked slab, ω\_II applies. The extent of cracking is not known exactly; the true deflection lies between the two, and the larger factor is used.

Calculated in x, for each side with reinforcement in x – once per slab, not per case. ρ is the ratio of the side in tension, ρ′ that of the opposite side; both refer to the effective depth d of the side in tension. The reinforcement in x of one side counts together, at its centroid. The creep coefficient is to be chosen according to 3.1.2.6; the default is 2.

The deflection w is determined with the stiffness E\_cm: elastically, on the uncracked cross-section. The factor ω\_w of the side in tension adds cracking and creep under sustained load; the verification compares the deflection thus increased with L/350.

**Amplification factor, cracked – general** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Amplification factor, uncracked** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi
$$

**Reinforcement ratio at bottom** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}}
$$

**Reinforcement ratio of the opposite side, tension at bottom** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}}
$$

**Amplification factor, cracked, tension at bottom** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3}
$$

**Amplification factor, tension at bottom** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right)
$$

**Effective deflection, tension at bottom** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w
$$

**Limit of the deflection** *(SIA 260:2013, Annex A, table 3)*

$$
w_{max} = \frac{L}{350}
$$

### Detailing rules

The reinforcement of a slab complies with three rules of the standard, however it is loaded: the bars of the main reinforcement are not too far apart, no two bars of one layer are too close together, and where there are stirrups, there are not too few. The bar spacing applies in the region of highest demand; this region is taken to be the cross-section of the slab – where it is not, the rules are switched off.

**Largest bar spacing of the main reinforcement** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right)
$$

**Maximum centre-to-centre spacing – layer 2**

$$
s_{2,x} = \frac{s_{2,x,g}}{2}
$$

**Clear spacing – layer 1**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g}
$$

**Minimum clear spacing – layer 1** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,1,y} = \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right)
$$

**Clear spacing – layer 2**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2}
$$

**Minimum clear spacing – layer 2** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,2,x} = \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right)
$$

### Key figures

What the slab resists in x, without reference to an action: the values at the vertices of the hand calculation with design values and the shear resistance without axial force. Where one side governs, the smaller of both sides applies.

Without stirrups the resistance depends on the moment: largest at M\_Ed = 0, where the strain is zero. As long as the reinforcement remains elastic, it is smallest at M\_Ed = M\_Rd, where the steel starts to yield and the strain reaches f\_yd/E\_s; if the reinforcement may become plastic, 1.5·f\_yd/E\_s applies, and the resistance is lower. For each side, its effective depth applies.

What the cross-section resists, without reference to a load case: the reinforcement quantity, the resistances at N = 0 and under pure axial force, the relative depth of the compression zone and, with shear walls, the resistance against shear force and torsion, each on its own. Calculated in the calculation mode of the structural safety, with design values.

Each load alone, without axial force, distributed to the shear walls as in the verification. The distribution is linear: a wall with the resistance V\_Rd that receives the force V₁ under a load of magnitude 1 carries V\_Rd/V₁. The wall that first reaches its resistance governs.

**Relative depth of the compression zone at N\_Ed = 0, tension at bottom**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}}
$$

**Tensile resistance at M\_Ed = 0**

$$
N_{Rd}^{+}(M_{Ed} = 0) = N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right)
$$

**Compressive resistance at M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-}
$$

**Aggregate factor** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
k_g = \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Effective shear depth (embedded item not governing)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+}
$$

**Tension at bottom, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+}
$$

**Tension at bottom, M\_Ed = M\_Rd: strain at the onset of yielding** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s}
$$

**Factor for the shear resistance** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} \quad \left(d^{+}\ \text{in}\ \mathrm{mm}\right)
$$

**Tension at bottom, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) = k_d^{+} \cdot \tau_{cd} \cdot d_v^{+}
$$

**Shear resistance without stirrups at M\_Ed = 0, the smaller of both sides** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd,max} = \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right]
$$

**Reinforcement quantity per cubic metre of concrete, without stirrups**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A}
$$

### Cross-section analysis

The cross-section is drawn: polygons, each with its material. If a polygon lies entirely inside another, it replaces it there – a recess removes the area. y points to the right, z upwards; all dimensions in millimetres.

**Area and centroid of a polygon (Gauss’s theorem)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Second moments of area of a polygon, about the centroid**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Bar spacing of a bar line: equal intervals, rounded to the length**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Stirrup area per length of a shear wall (n legs)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

### Shear force and torsion

Each shear wall carries a force along its axis; its length is the lever arm of the truss. The distribution is elastic: the cross-section displaces, and each wall resists like a spring with the stiffness b\_w·l. The moment of these shear force shares about the centroid is the offset ΔT; the rest of the torsion is carried by the closed cells as circulating shear flow according to Bredt, for several cells with equal twist of all cells. Without a cell, the torsion is carried by the same springs with rotation. The wall forces thus always give V\_y, V\_z and, about the centroid, T. A drawn wall is divided where another one ends on it or crosses it (Wall 1.1, Wall 1.2 …): each thus carries the same flow everywhere and is verified on its own, with its whole force, not per metre – for a cell, the force from the shear force and that from the torsion together. The summary shows the governing wall.

**Shear force via the springs of the walls**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsion in the cells (Bredt, multi-cell)** *(SIA 262:2025, 4.3.5.2, (55), figure 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Force of a wall: its shear flow over its length** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Resistance of a wall (truss, its length l as lever arm)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Offset: moment of the shear force components about the centroid**

$$
\Delta T = \sum_i V_i \cdot r_i
$$

**What the cells carry**

$$
T_{Zellen} = T_{Ed} - \Delta T
$$

### Biaxial bending

The cross-section remains plane (Bernoulli). The strain depends only on the distance v in the direction of tension n, measured from the centroid; the neutral axis is perpendicular to n and may be inclined. For each strain plane, N, M\_y and M\_z follow by integration over the area – as a sum over strips across n whose boundaries fall on every polygon corner, and bar by bar.

The failure state: every strain plane at which one material is at its limit and none beyond it. The concrete is shortened at its most compressed point down to -ε\_c2d, when entirely in compression at point C down to -ε\_c1d; the reinforcement up to ±ε\_ud. The plane sought has N = N\_Ed and a moment pointing in the direction of the action. What is verified is not the search but its check: the forces of each part and their sums.

**Strain plane and inner forces** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Degree of compliance at fixed axial force and fixed direction**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Constitutive law C30/37, Design values: parabola coefficient** *(SIA 262:2025, 4.2.1.6, (27); lower bound 1 by default)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right)
$$

**Constitutive law C30/37, Design values: Concrete, parabola-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{beyond the ultimate compressive strain}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{tension, cracked}) \end{cases}
$$

**Constitutive law B500B, Design values: Steel, bilinear** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{beyond the ultimate strain}) \end{cases}
$$

**Check: axial force**

$$
N_{Rd} = \sum F_i
$$

**Check: moment about y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S)
$$

**Check: moment about z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S)
$$

**Resistance in the direction of the action**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}}
$$

### Steel stress from crack width

Under quasi-permanent action, the steel stress limits the crack width – the same limit as for restraint, except that the stress here comes from the loads and not from an imposed deformation. The calculation uses the cracked cross-section: the concrete takes no tension (SIA 262:2025, 4.1.4.1.4), the reinforcement acts in tension and in compression. Each bar in tension is checked against its limit; the one with the smallest degree of compliance governs.

Three choices are in every number below, and all three are interpretation of the standard, not calculation. First, creep: the φ of this chapter is applied. A larger φ softens the concrete, the compression zone grows, the lever arm becomes smaller and the steel stress thus larger; with φ = 0 the stresses decrease and the verification is satisfied more easily. With the rectangular stress block no law depends on the modulus – there φ has no effect.

Second, the constitutive laws: they are used without partial factors. The steel is linear up to f\_yk and then yields; the concrete carries at most f\_ck. For serviceability, the standard requires mean values (SIA 262:2025, 4.4.1.2). It gives no mean value of the yield strength, hence f\_yk. For the concrete it would be f\_cm, which is higher: with f\_ck the concrete reaches its limit earlier, and the steel stress tends to be larger – this is on the safe side. If the plateau of the steel were at f\_yd, every steel stress would stay below it, and a limit above it could never be exceeded.

Third, the limit: the same as for restraint, with f\_yk and, for increased and high requirements, additionally limited by the crack width. Each bar in tension is checked against its own limit, with its diameter and the f\_ctm of the concrete in which it lies; the bar with the smallest degree of compliance governs.

When the reinforcement yields, its stress stays on the plateau while the strain keeps growing. The strain is then compared: ε\_s against ε\_s,adm = σ\_s,adm / E\_s. As long as the steel remains elastic, this is exactly the comparison of stresses; if it yields, the verification fails, and the more clearly the further it is strained.

The plane sought is the one that carries N, M\_y and M\_z at the same time. For a fixed tension direction n it is the same task as for the slab: two nested searches find ε\_0 and κ for which N and the moment about the neutral axis match, both with the Illinois method, a secant that approaches alternately from both sides; both start from the plane found last and narrow down the location from there in growing steps. What remains is the moment along the neutral axis; the tension direction is rotated until it matches too – for a symmetrical cross-section it is perpendicular to the moment, for an unsymmetrical one it is not. The result is verified: the check that the plane produces the action.

If the plane found does not produce the action, there is no plane for it, and the verification says so instead of ticking off the check. This happens where a constitutive law jumps, like the rectangular stress block: with much compression and little moment, the block always lies entirely at one edge and gives more moment than is acting.

**Permissible steel stress (normal requirement)** *(SIA 262:2025, table 17)*

$$
\sigma_{s,adm} = f_{yk}
$$

**Effective modulus of elasticity C30/37** *(SIA 262:2025, 3.1.2.6.1, (12))*

$$
E_{c,eff} = \frac{E_{cm}}{1 + \varphi}
$$

**Constitutive laws in the service state, C30/37: Concrete, parabola-rectangle** *(SIA 262:2025, 4.2.1.5, figure 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{ck} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{ck} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{beyond the ultimate compressive strain}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{tension, cracked}) \end{cases}
$$

**Constitutive laws in the service state, B500B: Steel, bilinear** *(SIA 262:2025, 4.2.2.2, figure 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yk}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yk}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{beyond the ultimate strain}) \end{cases}
$$

### Snow and wind

**Reference altitude** *(SIA 261:2020, Annex D)*

$$
h_0 = H_M + \Delta h_0
$$

**Snow load on horizontal terrain** *(SIA 261:2020, 5.2.6, eq. (10))*

$$
s_k = \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Roof shape coefficient: Roof, left** *(SIA 261:2020, 5.2.3, figure 2)*

$$
\mu_{1,1} = 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
$$

**Snow load: Roof, left** *(SIA 261:2020, 5.2.2, eq. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k
$$

**Reduction factor, rare** *(SIA 260:2013, table 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduction factor, frequent** *(SIA 260:2013, table 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduction factor, quasi-permanent** *(SIA 260:2013, table 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Profile coefficient in terrain category III** *(SIA 261:2020, 6.2.1.2, eq. (12), table 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2
$$

**Velocity pressure at the highest point** *(SIA 261:2020, 6.2.1.1, eq. (11))*

$$
q_p = c_h \cdot q_{p0}
$$

**For example: Left wall, wind 0°, from the left** *(SIA 261:2020, 6.2.2.1, eq. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p
$$

**Wind force across the ridge, wind 0°, from the left** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
Q_{k,1} = c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1}
$$

### Cross-sections of the members

**Cross-section area, “Stütze 300×300” (Rectangle)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}}
$$

**Second moment of area about y, “Stütze 300×300” (Rectangle)**

$$
I_{y} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12}
$$

**Axial stiffness, “Stütze 300×300” of C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}}
$$

**Flexural stiffness, “Stütze 300×300” of C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y}
$$

**Self-weight, “Stütze 300×300” of C30/37**

$$
g_{k} = \rho_{sb} \cdot g \cdot A_{\text{Q1}}
$$

**Cross-section area, “HEA 300” (HEA 300, about y, the strong axis)**

$$
A = 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2}
$$

**Second moment of area about y, “HEA 300” (HEA 300, about y, the strong axis)**

$$
I_y = \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right)
$$

### Direct stiffness method

**Stiffness matrix of a member, in its axes**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**From the axes of the system to those of the member**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Work-equivalent nodal forces of the loads on a member**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Global stiffness matrix and system of equations**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Internal forces from the forces at the ends of the member**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Elastic curve and longitudinal displacement**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

### Structural steel

**Design value of the yield strength** *(SIA 263:2013, 4.1.1, (1); 4.1.3)*

$$
f_{yd} = \frac{f_y}{\gamma_{M1}}
$$

### Connections

**Height of the plate**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

**Lever arm from the weld to the bolts** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T
$$

**Thickness of the side timber**

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m}
$$

**Lever arm from the hinge to the fasteners** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2}
$$

**Slip modulus per fastener and joint, parallel to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser,1} = 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Of the whole connection, with the moisture of the timber – for a spring in the beam system** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1}
$$

**Side of the distribution area** *(SIA 262:2025, 4.2.1.11, figure 15)*

$$
a_1 = \min\left[L;\ H\right]
$$

**Local pressure coefficient** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right]
$$

**Compressive strength of the mortar, calculated like concrete** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd,m} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c}
$$

**Permitted pressure under the base plate: concrete or mortar** *(SIA 262:2025, 4.3.4.3.2)*

$$
f_{Rd} = \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right]
$$

**How far beside flange and web the base plate presses, elastically** *(by default)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}}
$$

**Strip under one flange, length** *(by default)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right]
$$

**Strip under one flange, depth** *(by default)*

$$
d_f = t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right]
$$

**Strip under the web, width** *(by default)*

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right]
$$

**Strip under the web, length between the strips of the flanges** *(by default)*

$$
l_s = h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right]
$$

**Effective area** *(by default)*

$$
A_{eff} = 2 \cdot b_f \cdot d_f + b_s \cdot l_s
$$

**Weld all around the column**

$$
U_w = 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r
$$

**Weld in the direction of V: on both sides of the web**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right)
$$

**Distance of the bolts from the centroidal axis**

$$
e_r = \left|w - e_s\right|
$$

**Width that carries in the gusset plate at the rearmost bolt** *(by default)*

$$
b_{eff} = 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right)
$$

**Width of the base plate**

$$
b_p = w + 2 \cdot e_2
$$

**From the web to the bolts on one side**

$$
b_a = \frac{w - t_w}{2}
$$

**Length of the angle sections**

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

**Edge distance in the web of the girder, up to its end**

$$
e_T = w_1 - g
$$

**Edge distance in the leg at the web of the girder**

$$
e_S = b_1 - w_1
$$

**Slip modulus per fastener and joint, parallel to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser,1} = 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**In the second timber the force lies oblique or perpendicular to the grain** *(SIA 265:2012, 6.2.1.4, table 21)*

$$
K_{ser,1,\gamma} = K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right)
$$

**From the axis of the column to the centre of the compression** *(by default)*

$$
z_c = \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2}
$$

**From the axis of the column to the anchor bolts**

$$
z_t = \frac{h_p}{2} - e_A
$$

**From the flange to the anchor bolts: how far the base plate overhangs**

$$
m = z_t - \frac{h}{2}
$$

**Width of the base plate that carries the tension to the flange: at 45° for each anchor bolt** *(by default)*

$$
b_t = \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right]
$$

**End grain of the column**

$$
A_H = b \cdot h
$$

**Area in compression under the base plate** *(by default)*

$$
A_{eff} = \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right]
$$

**Between the axes of the flanges of the girder**

$$
z = h_T - t_{f,T}
$$

**What the web of the girder carries of the moment** *(SIA 263:2013, 6.6.2.3)*

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd}
$$

**Width over which the web of the column is effective** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S}
$$

**The web of the column, until it yields** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd}
$$

**Width over which the flange of the girder is effective** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_{f} = \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right]
$$

**The flange of the girder, until it yields** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd}
$$

**Factor for the slenderness of the flange** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right]
$$

**Factor for the slenderness of the web** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right]
$$

**Factor for the length over which the force acts** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right]
$$

**Factor for the compressive stress in the column** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right]
$$

**The web of the column, until it buckles** *(SIA 263:2013, 4.6.3.1, (15))*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4
$$

**In tension the flange transfers** *(SIA 263:2013, 6.6.2.4)*

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right]
$$

**In compression the flange transfers** *(SIA 263:2013, 6.6.2.4)*

$$
H_{D,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right]
$$

**What the web of the column carries in the web panel** *(SIA 263:2013, 6.6.3.3, (89))*

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}}
$$

**Length of the splice plates at the flange**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g
$$

**Height of the splice plates at the web**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1
$$

**Between the centre lines of the flanges**

$$
z = h - t_f
$$

**Part of the moment that goes through the web** *(by default)*

$$
\kappa_M = \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2}
$$

**Part of the axial force that goes through the web** *(by default)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f}
$$

**From the middle of the splice to the centroid of the bolts at the web**

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

**Length of the splice plates at the flange**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1
$$

**From the middle of the splice to the centroid of the bolts at the web**

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

**Slip modulus per nail and joint, parallel to the grain** *(SIA 265:2012, 6.4.2.1.5, table 25)*

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Slip modulus per nail and joint, parallel to the grain** *(SIA 265:2012, 6.4.2.1.5, table 25)*

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Depth of the concrete with the bearing plate in its middle** *(by default)*

$$
d_c = l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right]
$$

**This far beside the web the flange and the bearing plate press together, elastic** *(by default)*

$$
c_w = \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}}
$$

**Width over which the bearing plate presses** *(by default)*

$$
b_{eff} = \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right]
$$

**Length over which it presses: the girder rotates and presses more at the front** *(by default)*

$$
l_{eff} = \frac{2}{3} \cdot l_p
$$

**Width over which the web helps carry, up to the end of the girder** *(SIA 263:2013, 4.6.2.1, figure 10)*

$$
b_w = l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right]
$$

**The web, until it buckles** *(SIA 263:2013, 4.6.3.1, (15))*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot k_E
$$

**Depth from the tie to the bottom**

$$
d = h - c - \frac{\varnothing}{2}
$$

### Shearing of the bolts

**Component along the member, from N and M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}}
$$

**Force of the most heavily loaded bolt**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}}
$$

**Shear resistance of a bolt, per shear plane** *(SIA 263:2013, table 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

**Force per shear plane**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m}
$$

### Bearing at the holes

**Web of the girder: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,w,x} = 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

**Web of the girder: bearing at the holes across the member** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,w,z} = 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

**Web of the girder: both directions together**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}}
$$

**Slotted-in plate: bearing at the holes along the member** *(SIA 263:2013, table 16, (76))*

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p
$$

### Tearing through the holes

**Web of the girder: Shear through the line of holes**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w
$$

**Web of the girder: Shear through the line of holes** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}}
$$

**Web of the girder: shear area, without deducting the holes**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w
$$

**Web of the girder: a block tears out, under V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
R_{Rd,w,b} = \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}}
$$

**Fin plate: bending in the line of holes** *(by default)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}}
$$

**Slotted-in plate: tension in the line of holes** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}}
$$

**Angle section: the full cross-section yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}}
$$

### Stress in the plate

**Largest normal stress in the plate**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}}
$$

**Shear stress in the plate, uniformly distributed**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p}
$$

**Equivalent stress** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}}
$$

**A perforated plate carries only between the holes** *(by default)*

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right)
$$

### Fillet weld

**Per weld at the outermost point, from N and M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}}
$$

**Per weld from V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w}
$$

**Resultant per length** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}}
$$

**Resistance of a fillet weld per length, measured through the throat** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}}
$$

**Resistance of a fillet weld per length, measured along the leg** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}}
$$

### Dowels in the timber

**Embedment strength parallel to the grain, predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
f_{h,0,k} = 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**Yield moment of the fastener** *(SIA 265:2012, 6.1.4.4, (87))*

$$
M_{u,k} = 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**From this thickness on the side timber carries fully** *(SIA 265:2012, table 42, (129))*

$$
t_{1,2} = 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Two shear planes** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1}
$$

**Several one behind the other each carry less** *(SIA 265:2012, 6.1.4.2, (86))*

$$
k_{red} = \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right)
$$

**Resistance of a fastener, all joints together** *(SIA 265:2012, 6.2.1.1, (88))*

$$
R_d = 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d}
$$

### Timber in the connection

**Net cross-section, without slots and holes** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right)
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net}
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right)
$$

**Or on its two sides in shear, up to the end grain** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l
$$

**The force acts at the interface: that bends the timber sideways** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2}
$$

**Bending resistance of the net cross-section, sideways** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6}
$$

**Both together, linearly**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}}
$$

**Cross-section: nails up to 5 mm without predrilling do not weaken it** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h
$$

**Embedment strength parallel to the grain, not predrilled** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
f_{h,k} = 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**This is how deep the block goes that tears out on each side** *(by default)*

$$
t_{ef} = \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right)
$$

**Its width, beside the nails**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right)
$$

**Both blocks hold at the back in tension** *(by default)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

**Its length up to the end grain, beside the nails**

$$
l_n = a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d
$$

**Or in shear, at the bottom and on both sides** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

**The block holds at the back in tension, between the rows** *(by default)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

**Or in shear, at the bottom and on both sides** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

### Tension perpendicular to the grain in the timber

**Share of the depth**

$$
a/h = \frac{a}{h_2}
$$

**Of this, the part that splits the timber** *(SIA 265:2012, Annex D.2, (140))*

$$
F_{t,90,Ed} = \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed}
$$

### Compression under the base plate

**What the effective area carries** *(by default)*

$$
N_{Rd} = A_{eff} \cdot f_{Rd}
$$

### Shear force at the base

**Friction under the base plate, with the compression of this combination** *(by default)*

$$
V_{Rd} = \mu \cdot N_{Ed}
$$

### Fillet welds at the base

**Axial force per length, on the weld all around** *(by default)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w}
$$

**Shear force per length, on the welds in its direction** *(by default)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V}
$$

**Force per length at one flange, from the moment** *(by default)*

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f}
$$

**Together at the more heavily loaded flange** *(by default)*

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed}
$$

### Bolts in the timber

**From this thickness on the timber carries fully** *(SIA 265:2012, table 42, (128))*

$$
t_{2,2} = 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Auxiliary value per shear plane** *(SIA 265:2012, table 42, (128))*

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

**Middle timber to side timber** *(SIA 265:2012, table 41, (120))*

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}}
$$

**Auxiliary value when both timbers are thick enough** *(SIA 265:2012, table 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}}
$$

**From this thickness on the side timber carries fully** *(SIA 265:2012, table 41, (120))*

$$
t_{1,2} = 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**From this thickness on the middle timber carries fully** *(SIA 265:2012, table 41, (121))*

$$
t_{2,2} = \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Auxiliary value per joint at the middle timber** *(SIA 265:2012, table 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

**Two shear planes, each with the smaller auxiliary value** *(SIA 265:2012, Annex A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right)
$$

**Its inclination to the grain of the second timber**

$$
\alpha_2 = \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right)
$$

**Perpendicular to the grain** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
f_{h,2,90,k} = \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \quad \left(f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Oblique to the grain, linear in between** *(SIA 265:2012, 6.1.4.3, table 18)*

$$
f_{h,2,\alpha,k} = f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}}
$$

### Compression between the timbers

**What the contact area carries, compressed perpendicular to the grain** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K
$$

**What the end face carries, compressed along the grain** *(SIA 265:2012, 6.9.1.1)*

$$
R_{c,0,d} = 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K
$$

### Shear force at the notch

**Depth left above the support**

$$
h_{ef} = h - \Delta h
$$

**From the support reaction to the corner of the notch**

$$
c = \frac{l}{2} + s
$$

**Reduction because the corner splits the timber perpendicular to the grain** *(SIA 265:2012, table 12, (58))*

$$
k_{red} = \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right]
$$

**Shear force carried by what is left of the girder** *(SIA 265:2012, 5.2.2.1, (57))*

$$
V_{Rd} = \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5}
$$

### Compression at the step joint

**Inclination between the force and the grain at the end face** *(SIA 265:2012, 6.9.2.1, (115))*

$$
\alpha = \frac{\beta}{2}
$$

**Compressive strength at an inclination to the grain, timber on timber** *(SIA 265:2012, 6.9.1.2, (113))*

$$
f_{c,\alpha,d} = \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha}
$$

**What the end face of the cut carries** *(SIA 265:2012, 6.9.2.1, (115))*

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta}
$$

**What the chord carries under the full strut** *(SIA 265:2012, 6.9.2.1, (116))*

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d
$$

### Chord at the step joint

**Length over which the projection fails in shear**

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2}
$$

**Force in the strut at which the projection fails in shear** *(SIA 265:2012, 6.9.2.1, (114))*

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta}
$$

**Tension that the strut brings into the chord**

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta
$$

**Depth that remains below the cut** *(SIA 265:2012, 6.1.1.8)*

$$
h_{net} = h - t_v
$$

**Moment, because the tension acts in the axis of the full chord**

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2}
$$

**Tensile resistance of the net cross-section** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net}
$$

**Section modulus of the remaining cross-section**

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6}
$$

**Bending resistance of the net cross-section** *(SIA 265:2012, 4.2.4.1, (21))*

$$
M_{Rd} = \eta_w \cdot f_{m,d} \cdot W_{net}
$$

### Compression under the flange

**Tension of the anchor bolts on one side: what the compression of the column does not hold** *(by default)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c}
$$

**Compression under the flange, in equilibrium with the anchor bolts** *(by default)*

$$
C_{Ed} = T_{Ed} + N_{Ed}
$$

**What the strip under one flange carries** *(by default)*

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd}
$$

### Anchor bolts in tension

**Tension per anchor bolt**

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A}
$$

**Tensile strength of the reinforcing steel, at least** *(SIA 262:2025, 3.2.2.3, table 5)*

$$
f_{ub} = 1.05 \cdot f_{yk}
$$

**What the thread of an anchor bolt carries** *(SIA 263:2013, table 16, (77); 6.2.1.4; 6.2.2.7)*

$$
F_{t,Rd} = 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

**Clear distance between the laps, both bars equally thick** *(SIA 262:2025, 5.2.6.4, figure 39)*

$$
c_s = p_A - 2 \cdot \varnothing_A
$$

**Calculated concrete cover** *(SIA 262:2025, 5.2.5.3, (105))*

$$
c_d = \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right]
$$

**Anchorage length of a straight bar** *(SIA 262:2025, 5.2.5.6, (108))*

$$
l_{bd} = \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \quad \left(\varnothing_A\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
$$

**Lap length with the reinforcement of the foundation** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right]
$$

### Bending of the base plate

**Moment in the base plate at the flange** *(by default)*

$$
M_{p,Ed} = T_{Ed} \cdot m
$$

**Moment that the base plate carries plastically** *(SIA 263:2013, 5.1.1.2; 5.1.3.1)*

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd}
$$

### Axial force and moment in the joint

**Compressive strength in the joint, with the weaker concrete** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd}
$$

**Tensile strength of the bars in the joint** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd}
$$

**Compression in the joint, positive here**

$$
P_{Ed} = -N_{Ed}
$$

**Bars of one layer in the strip**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Tension of one layer: the compressed zone reaches at most to d\_s/2** *(by default)*

$$
Z_{Rd} = \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right]
$$

**Depth of the compressed zone when everything is fully used** *(by default)*

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}}
$$

**Moment the joint carries with this axial force, about its middle** *(by default)*

$$
M_{Rd} = \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s
$$

### Shear in the joint

**Bars of both layers**

$$
A_s = 2 \cdot A_{s,1}
$$

**What the bars already need for moment and axial force** *(by default)*

$$
Z_{Ed} = b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed}
$$

**What presses the joint together: the compression, and what the bars have left** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
F_c = \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed}
$$

**Adhesion and friction together, at most what the concrete next to the joint carries** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
V_{Rd} = \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right]
$$

### Length of the bars

**Clear spacing of the bars**

$$
c_s = s - \varnothing
$$

**With a hook at the end: 15 diameters shorter** *(SIA 262:2025, 5.2.5.8)*

$$
l_{b,h} = \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right]
$$

**The steel could yield here: the lap holds more than its yield strength** *(SIA 262:2025, 5.2.6.6)*

$$
\sigma_{sd} = 1.2 \cdot f_{yd}
$$

### Compression in the timber

**What the end grain carries on steel, compressed along the grain** *(SIA 265:2012, 6.9.1.3)*

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H
$$

### Compression on mortar and concrete

**What mortar and concrete carry under this area** *(by default)*

$$
R_{B,d} = f_{Rd} \cdot A_{eff}
$$

### Shear force and uplift at the timber

**How much of the resistance of the product shear force and tension need together** *(by default)*

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}}
$$

### Bending in the joint

**The weaker of the two flanges**

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right]
$$

**Bending resistance of the joint** *(SIA 263:2013, 6.6.2.3)*

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd}
$$

### Web panel in the column

**Shear in the web panel, without the shear force of the column** *(by default)*

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2}
$$

### Fillet weld at the flange

**Force in the more heavily loaded flange** *(SIA 263:2013, 6.6.2.5)*

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2}
$$

**Length of the two welds, on the outside and inside of the flange** *(SIA 263:2013, 6.3.4)*

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r
$$

**Force per length in the welds**

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f}
$$

### Tension in the flange at the splice

**Moment at the outermost hole, at most**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a
$$

**Force in the flange in tension** *(by default)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z}
$$

**The full flange yields** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}}
$$

**Flange without the holes**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f
$$

**Force in the flange in tension** *(by default)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

### Compression in the splice plates

**Compressive stress in the splice plate**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}}
$$

**Relative slenderness between the bolts** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}}
$$

**Compressive stress at which it buckles** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd}
$$

**Largest compressive stress in the two splice plates**

$$
\sigma_{S,Ed} = \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}}
$$

**Force in the flange in compression** *(by default)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

### Contact at the splice

**The pieces are in contact over the whole cross-section** *(SIA 263:2013, 6.5.2.1)*

$$
N_{K,Rd} = A \cdot f_{yd}
$$

**The splice plates hold at least this much crosswise, in every direction** *(SIA 263:2013, 6.5.2.2)*

$$
V_{Q} = 0.025 \cdot N_{Ed}
$$

### Thread in the timber

**Force in the most heavily loaded screw**

$$
F_{ax,Ed} = \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha}
$$

**Withdrawal strength perpendicular to the grain** *(SIA 265:2012, 6.5.3.7, (106))*

$$
f_{ax,k} = 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \quad \left(d\ \text{in}\ \mathrm{mm},\ l_1\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**Shear strength at the thread, with this inclination** *(SIA 265:2012, 6.5.3.6, (104))*

$$
f_{v,\alpha,d} = \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)}
$$

**What the thread of a screw holds, against pulling out and pushing in** *(SIA 265:2012, 6.5.3.5, (103))*

$$
R_{ax,1,d} = \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d}
$$

### Nails in the timber

**This is how deep a nail goes into the timber**

$$
s = l - t
$$

**Parallel to the grain: from a depth of 12 diameters, with a thick plate** *(SIA 265:2012, 6.4.2.1.1, table 22)*

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Resistance of one position: two nails, one from each side** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d}
$$

**The same in every direction to the grain** *(SIA 265:2012, 6.4.2.1.1, table 22)*

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

### Metal connector per data sheet

**What the hanger carries downwards** *(SIA 265:2012, 2.2.1, (1); table 1)*

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7}
$$

**All parts together** *(by default)*

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d}
$$

### Pressure under the bearing plate

**What the area pressing under the bearing plate carries** *(by default)*

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd}
$$

### Force along the girder

**Friction under the bearing plate, with the support reaction of this combination** *(by default)*

$$
H_{Rd} = \mu \cdot A_{Ed}
$$

### Pressure at the bearing plate

**Strength at the bearing plate: the tie crosses the compression at a right angle** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,L} = 0.8 \cdot f_{cd}
$$

**What the concrete at the bearing plate carries**

$$
F_{Rd} = l_P \cdot b_P \cdot f_{c,L}
$$

### Inclined strut

**Strength of the strut: reinforcement crosses it obliquely** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd}
$$

**This wide the strut presses into the column at the bottom** *(by default)*

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}}
$$

**Lever arm of the load to the middle of this pressure** *(by default)*

$$
a = a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}}
$$

**This deep it presses horizontally at the other end** *(by default)*

$$
y = d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}}
$$

**Lever arm of the internal forces** *(by default)*

$$
z = d - \frac{y}{2}
$$

**Inclination of the strut to the horizontal**

$$
\theta = \arctan\left[\frac{z}{a}\right]
$$

**Compression in the strut**

$$
D_{Ed} = \frac{F_{Ed}}{\sin \theta}
$$

**Thickness of the strut at the bearing plate, with the tie in the middle of the node** *(by default)*

$$
w_S = l_P \cdot \sin \theta + 2 \cdot \left(h - d\right) \cdot \cos \theta
$$

**Its width: in the node it spreads 1 : 2** *(by default)*

$$
b_S = \min\left[b;\ b_P + 2 \cdot \left(h - d\right)\right]
$$

**What the strut carries** *(SIA 262:2025, 4.2.1.7)*

$$
D_{Rd} = w_S \cdot b_S \cdot f_{c,S}
$$

### Tie

**Tension in the tie, plus the force along** *(by default)*

$$
T_{Ed} = F_{Ed} \cdot \max\left[\frac{a}{z};\ 0.4\right] + H_{Ed}
$$

**Area of the tie**

$$
A_s = n \cdot \frac{\pi \cdot \left(\varnothing\right)^{2}}{4}
$$

**What the bars hold**

$$
T_{Rd} = A_s \cdot f_{yd}
$$

### Anchorage of the tie

**Steel stress in the tie**

$$
\sigma_{sd} = \frac{T_{Ed}}{A_s}
$$

**Clear spacing of the bars**

$$
c_s = \frac{b - 2 \cdot c - n \cdot \varnothing}{n - 1}
$$

**Anchorage length of a straight bar** *(SIA 262:2025, 5.2.5.6, (108))*

$$
l_{bd} = \max\left[50 \cdot 1.2 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
$$

**From the inner edge of the bearing plate to the end of the bars** *(by default)*

$$
l_{vorh} = l_K - a_c + \frac{l_P}{2} - c
$$

### Foundation

**Angle of internal friction, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right)
$$

**Cohesion, design value** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c}
$$

**Volume load of the groundwater, “Water”**

$$
\gamma_w = \gamma_{fl}
$$

**Volume load of the soil under buoyancy**

$$
\gamma' = \gamma_g - \gamma_w
$$

### Liquid

**Volume load of the liquid**

$$
\gamma_{fl} = \rho_{fl} \cdot g
$$

### Bearing capacity failure

In a bearing capacity failure, a sliding mass forms below the foundation base and pushes the soil sideways and upwards. The extended bearing capacity failure formula composes its resistance from three parts: the cohesion, the lateral surcharge beside the foundation and the weight of the sliding mass – each with a bearing capacity factor and the corrections for shape, depth, load inclination, terrain inclination and base inclination.

**Extended bearing capacity failure formula** *(ch. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

**Bearing capacity factor for the lateral surcharge** *(ch. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right)
$$

**Bearing capacity factor for cohesion** *(ch. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}}
$$

**Bearing capacity factor for the weight of the sliding mass** *(ch. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff}
$$

**Extent of the sliding mass** *(ch. 9.2.10)*

$$
L_{Gl} = b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}}
$$

**Depth of the sliding mass** *(ch. 9.2.10)*

$$
H_{Gl} = b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}}
$$

**Overburden at the level of the foundation base, groundwater deeper** *(ch. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed}
$$

**Distance of the groundwater below the foundation base** *(ch. 9.2.8)*

$$
T = t_1 - t
$$

**Volume load in the sliding mass, above water** *(ch. 9.2.8)*

$$
\gamma_G = \gamma
$$

**Shape factor for cohesion** *(ch. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c}
$$

**Shape factor for the lateral surcharge** *(ch. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff}
$$

**Shape factor for the weight of the sliding mass** *(ch. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L}
$$

**Angle of the embedment depth, in degrees** *(ch. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b}
$$

**Depth factor for cohesion** *(ch. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Depth factor for the lateral surcharge** *(ch. 9.2.13)*

$$
d_q = 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Terrain inclination factor for cohesion** *(ch. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ}
$$

**Terrain inclination factor for the surcharge and the sliding mass** *(ch. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5}
$$

**Base inclination factor for cohesion** *(ch. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ}
$$

**Base inclination factor for the lateral surcharge** *(ch. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Base inclination factor for the weight of the sliding mass** *(ch. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Inclination of the load** *(ch. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}}
$$

**Load inclination factor for the lateral surcharge** *(ch. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Load inclination factor for cohesion** *(ch. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1}
$$

**Load inclination factor for the weight of the sliding mass** *(ch. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Failure stress at the foundation base** *(ch. 9.2.10)*

$$
\sigma_f = c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma}
$$

**Bearing capacity failure resistance** *(ch. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R}
$$

**Extended bearing capacity failure formula** *(ch. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

**Overburden at the level of the foundation base, Case 2: groundwater at the level of the foundation base** *(ch. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed}
$$

**Volume load in the sliding mass, below water** *(ch. 9.2.8)*

$$
\gamma_G = \gamma'
$$

**Effective width** *(SIA 267:2013, figure 4)*

$$
b' = b - 2 \cdot \left|e_b\right|
$$

**Load inclination factor for the lateral surcharge** *(ch. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Load inclination factor for the weight of the sliding mass** *(ch. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Bearing capacity failure resistance** *(ch. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R}
$$

### Sliding

The base joint must resist the force T at the foundation base: drained through friction between foundation and soil, undrained through the shear strength of the soil. No passive earth pressure in front of the foundation is considered.

**Base friction angle, characteristic** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right]
$$

**Base friction angle, design value** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right)
$$

**Sliding resistance** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R}
$$

### Overturning

Overturning is a limit state of type 1: the load must act so close to the centre of the foundation base that the joint opens at most up to the axis of the foundation. Its eccentricity is therefore at most the limit eccentricity, twice the kern radius.

**Eccentricity**

$$
e = \frac{M_S}{N_S}
$$

**Limit eccentricity: twice the kern radius** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3}
$$

### Settlement

Under the load, the soil skeleton compresses. For each sublayer, what counts is the additional stress that still arrives at its depth from the contact pressure at the foundation base, and the M\_E value of its layer: whatever only reloads the soil to the level it has already carried, with the reloading modulus M'\_E; whatever goes beyond that, with the first-loading modulus M\_E. Below the lowest layer, the ground is taken as incompressible.

**Settlement of a sublayer** *(ch. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

**Distance of point K from the corner, along L** *(ch. 8.10, figure 8.15)*

$$
x_K = 0.13 \cdot L
$$

**Distance of point K from the corner, along B** *(ch. 8.10, figure 8.15)*

$$
y_K = 0.13 \cdot B
$$

**Influence factor according to Boussinesq at depth z: the four rectangles meeting at the point** *(ch. 3.7, figure 3.15; Annex, table A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

**Settlement from reloading** *(ch. 8.5)*

$$
s_W = \sum \Delta s_W
$$

**Settlement from first loading** *(ch. 8.5)*

$$
s_E = \sum \Delta s_E
$$

**Settlement** *(ch. 8.2, 8.5)*

$$
s = s_W + s_E
$$

**Distance of the centre from the edge** *(ch. 8.10)*

$$
y_M = \frac{B}{2}
$$

**Influence factor of the strip: the corner formula as the length a tends to infinity – on each side of the point two rectangles, extending lengthwise in both directions** *(ch. 3.5; Annex, table A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

### External resistance of the pile

The pile transfers its load to the soil through the shaft and the toe. Along the shaft it rubs against every layer it passes through; at the toe it presses on the layer in which it stands. The sum is the characteristic external resistance. In tension, only the shaft carries. The design value follows with two factors of the standard: the conversion factor η\_a states how reliably the resistance is determined – least from a calculation, most from a static test –, the resistance factor γ\_M,a covers the scatter of the soil and of the execution.

**Perimeter of the pile**

$$
U = \pi \cdot D
$$

**Effective stress from the weight of the soil above, per layer with γ above the groundwater and with γ\_g below it** *(ch. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Drained shaft friction, σ'\_v at the middle of the segment** *(ch. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

**Shaft resistance** *(ch. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k}
$$

**Area of the toe**

$$
A_b = \frac{\pi \cdot D^{2}}{4}
$$

**Angle of internal friction for local shear** *(ch. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3}
$$

**Cohesion for local shear** *(ch. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3}
$$

**Embedment in the layer at the toe** *(ch. 12.4, figure 12.3)*

$$
h = z_F - z_{o,3}
$$

**Shape and depth factor, read from φ'\_k and h/D** *(ch. 12.5, figure 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right)
$$

**Effective stress at the toe** *(ch. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u
$$

**Base resistance, drained** *(ch. 12.5, figure 12.4)*

$$
q_{b,k} = \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X
$$

**Toe resistance** *(ch. 12.5, figure 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k}
$$

**External resistance in compression, characteristic** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k}
$$

**External resistance in tension, characteristic: shaft only** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k}
$$

**External resistance in compression, design value** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}}
$$

### Internal resistance of the pile

The pile itself must carry the force it transfers to the soil. Its cross-section carries it according to SIA 262: fully compressed or fully elongated, each material with its law and up to its limit. Under full compression, the concrete may only be shortened to −ε\_c1d, and the steel within it no further. The conversion factor η\_i covers what the installation in the soil can do to the cross-section without it being visible: defects in the concrete, displaced reinforcement.

**Area of the longitudinal reinforcement**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4}
$$

**Radius of the circle on which the longitudinal bars lie**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2}
$$

**Material resistance in compression: concrete without the bars, plus the bars** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d} = \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s
$$

**Material resistance in tension: steel only** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s
$$

**Internal resistance in compression, design value** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d}
$$

### Pile stiffness

The pile stands in the soil like a member on springs. Axially it is held by the friction on the shaft and the pressure at the toe; laterally it presses against the soil beside it. How stiff the springs are follows from the stiffness modulus of the layers: at the shaft and the toe according to Cassan, laterally according to the standard. The springs at the head – how far it settles, moves and rotates under a load – are needed by the model of the structure above; they apply with the characteristic modulus. For the internal forces the standard uses a smaller one: in softer soil the pile gives way further and bends more.

**Axial stiffness of the pile**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4}
$$

**Flexural stiffness of the pile**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64}
$$

**Spring on the shaft per metre of pile, for bored piles** *(ch. 12.8, figure 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Lateral elastic foundation, per metre of pile** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Lateral elastic foundation reduced near the soil surface, z from the soil surface** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

**Spring at the toe, in layer 3: A\_b · R / D with R E\_s,k** *(ch. 12.8, figure 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4}
$$

**Member on an elastic foundation: axially the settlement w, laterally the displacement y** *(ch. 12.8, figure 12.9; ch. 12.10, figure 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

**Axial spring in compression** *(ch. 12.8, figure 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0}
$$

**Lateral spring, head free to rotate** *(ch. 12.10, figure 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0}
$$

**Lateral spring, head fixed** *(ch. 12.10, figure 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}}
$$

**Coupling: the moment at the fixed head per displacement** *(ch. 12.10, figure 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}}
$$

**Rotational spring, head not displaced: from k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h}
$$

**Stiffness modulus for structural safety: here too little stiffness leads to failure** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

### Lateral external resistance of the pile

Transverse to its axis, the pile is held by the soil beside it. If the soil gives way, the whole pile rotates or moves, or it kinks at a hinge where the moment becomes as large as it can carry. The shear force at which this happens first is the characteristic lateral resistance; the design value follows as for the axial case with η\_a and γ\_M,a. In addition, the pile must nowhere press the soil harder than it can hold: the soil reaction from the stiffness against the passive earth pressure, at every depth.

**Drained earth pressure, passive in front and active behind: effective stresses, without friction on the pile** *(ch. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Passive earth pressure per metre of pile: in front of the narrow pile, over three times its width** *(ch. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

**Head free to rotate: the whole pile rotated about s\_r, or a hinge at s\_h; s from the head, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**The whole pile displaced** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

**Passive earth pressure there, design value** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}}
$$

### Lateral internal resistance of the pile

Loaded laterally, the pile bends: at every depth a moment and a shear force act, as the stiffness analysis has computed them. The cross-section must carry both – the moment together with the axial force at the same depth, the shear force in the concrete with the spiral or in the steel element. η\_i reduces both resistances, as in the longitudinal direction.

**Effective depth: to the centroid of the bars in the tension half** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi}
$$

**Lever arm of the internal forces** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d
$$

**Width of the web: the chord of the circle at the level of the compression chord, the smallest between the chords**

$$
b_w = 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}}
$$

**Cross-section of the spiral: it crosses the section twice**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4}
$$

**Resistance of the spiral: 70 % of vertical stirrups** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
V_{Rd,s} = 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha
$$

**Resistance of the compression diagonals** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
V_{Rd,c} = b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha
$$

**Shear resistance** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right]
$$

**Longitudinal tensile force from the shear force, half at each chord: a tension in the axis** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha
$$

**Axial force with which the cross-section bends**

$$
N_V = N - F_{tVd}
$$

### Earth pressure

**Coefficient of earth pressure at rest for normally consolidated soil** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Horizontal and vertical** *(ch. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Stresses in the soil** *(ch. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Earth pressure at rest** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Force and point of application per metre of wall**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Earth pressure, horizontal** *(SIA 260:2013, table 1)*

$$
E_{h,d} = \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k})
$$

**Water pressure, horizontal** *(SIA 260:2013, table 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k}
$$

**Passive earth pressure according to Coulomb** *(ch. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Wedge with a plane slip surface** *(ch. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Passive earth pressure of the wedge** *(ch. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

**Passive earth pressure** *(SIA 261:2020, 4.3.2.5, eq. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Passive earth pressure, horizontal** *(SIA 267:2013, 5.3.5.5 to 5.3.5.7, eq. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M}
$$

### Retaining wall

**Width of the foundation base**

$$
B = l_V + d_u + l_H
$$

**Weight density of the reinforced concrete**

$$
\gamma_c = \rho_{sb} \cdot g
$$

**Weight of the stem**

$$
G_W = \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right)
$$

**Weight of the base slab**

$$
G_F = \gamma_c \cdot B \cdot h_F
$$

**Active earth pressure according to Coulomb** *(ch. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Active earth pressure** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Increased active, per component** *(by default, not looked up)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

**Sum at the foundation base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

**Maximum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Minimum contact pressure** *(SIA 267:2013, 8.4.4.5; ch. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Relative stiffness** *(ch. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3}
$$

**Width of the foundation base**

$$
B = a_V + d_o + a_H
$$

**Weight density of the unreinforced concrete**

$$
\gamma_c = \rho_c \cdot g
$$

**Weight of the retaining wall**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H
$$

### Resultant within the kern

**Kern radius** *(ch. 11.4)*

$$
e_K = \frac{B}{6}
$$

### Bending

**Effective depth**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2}
$$

**Reinforcement per metre**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}}
$$

**Tensile force of the yielding reinforcement**

$$
F_s = a_{s,W,h} \cdot f_{yd}
$$

**Depth of the rectangular stress block, per metre** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
a = \frac{F_s}{f_{cd}}
$$

**Depth of the compression zone** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
x = \frac{a}{0.85}
$$

**Internal lever arm**

$$
z = d - \frac{a}{2}
$$

**Bending resistance** *(SIA 262:2025, 4.2.1.5, figure 12)*

$$
M_{Rd} = F_s \cdot z
$$

### Shear force

**Strain of the reinforcement** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}}
$$

**Shear resistance** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d
$$

### Depth of the compression zone

**Limit of the relative depth of the compression zone** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}}
$$

### Brittle failure

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} \quad \left(d_u\ \text{in}\ \mathrm{m}\right)
$$

**Effective tensile strength** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm}
$$

**Cracking moment, per metre** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6}
$$

### Minimum reinforcement against cracking

**Thickness active in cracking, at most 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right]
$$

**Coefficient for the slab thickness** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Cracking force of the half in tension, per metre** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff}
$$

**What the reinforcement carries at the admissible stress**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm}
$$

### Eccentric compression in the retaining wall

**Thickness of the retaining wall at the joint**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H}
$$

**Eccentricity in the joint**

$$
e = \frac{M_{Ed}}{N_{Ed}}
$$

**Compressive strength of the unreinforced concrete** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd}
$$

**Largest eccentricity the concrete can carry** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right)
$$

### Open joint in the retaining wall

**Limit of the eccentricity in service**

$$
e_{max} = \frac{d}{3}
$$

### Shear in the retaining wall

**Compressed width of the joint** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right|
$$

**Compression in the joint, positive here**

$$
\sigma_d = \frac{N_{Ed}}{d_c}
$$

**Shear strength of the joint** *(SIA 262:2025, 4.3.4.3.2, (54), table 11)*

$$
\tau_{cd,red} = \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right)
$$

**Shear resistance of the joint**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c
$$

### Earthquake

Separate parts of the core are connected only by the floor slabs: each bends about its own centroid, and their second moments of area are added without a Steiner term between them. Within one part it remains – its walls are rigidly connected and bend together.

The earthquake is replaced by horizontal forces: per principal direction an equivalent static force from the design spectrum at the fundamental period of vibration, distributed over the storeys by height and weight. The core carries them as a cantilever, fixed at the base, in each storey with its flexural stiffness; separate parts at the base according to their share of it.

**Second moments of area of the core, per part about its centroid** *(by default, not looked up)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Weight and height of a storey** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Weight of the building** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i
$$

**Flexural stiffness of the core in one storey** *(SIA 261:2020, 16.5.5.2; by default, not looked up)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Displacement of the roof from one storey – by the principle of virtual work, M from the weights, a from a force of 1 at the roof** *(SIA 261:2020, 16.5.2.3, (40); by default, not looked up)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Displacement of the roof, the weights acting horizontally in x on the core** *(SIA 261:2020, 16.5.2.3, (40); by default, not looked up)*

$$
u_x = \sum_i \Delta u_i
$$

**Fundamental period of vibration in x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} \quad \left(u_x\ \text{in}\ \mathrm{m}\right)
$$

**Design spectrum at T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x}
$$

**Equivalent static force in x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W
$$

**Distribution over the storeys** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Overturning moment at the base in x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i
$$

**Limit of the fundamental period of vibration** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C
$$

## Verifications

### Decke über EG

**Slab data**

$$
\text{Concrete C30/37} \qquad \text{Reinforcing steel B500B} \qquad h = 300\,\mathrm{mm} \qquad b_x = 1000\,\mathrm{mm}
$$

**Reinforcement from top to bottom**

| Layer of reinforcement | Direction | Reinforcement | $A_s\ [\mathrm{mm}^2]$ | Height above the underside [mm] |
| :--- | :--- | :--- | ---: | ---: |
| Concrete cover at top | – | $35\,\mathrm{mm}$ | – | – |
| Layer 4 | y | $\varnothing 12@150$ | $754$ | $259$ |
| Layer 3 | x | $\varnothing 12@150$ | $754$ | $247$ |
| Layer 2 | x | $\varnothing 18@150 + \varnothing 12@150$ | $2450$ | $56 / 59$ |
| Layer 1 | y | $\varnothing 12@150$ | $754$ | $41$ |
| Concrete cover at bottom | – | $35\,\mathrm{mm}$ | – | – |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bending and axial force | Feld | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = 230.6\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.31$ |
| Bending and axial force | Feld mit Druck | $M_{Rd,x}(N_{Ed} = -300\,\mathrm{kN}) = 248.5\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.48$ |
| Bending and axial force | Stütze | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = -78.3\,\mathrm{kNm}$ | $M_{Ed,x} = -50.0\,\mathrm{kNm}$ | $1.57$ |
| Deformation | Feld | $w_{max} = 17.1\,\mathrm{mm}$ | $w_{eff} = 14.6\,\mathrm{mm}$ | $1.17$ |
| Detailing rules | Clear spacing layer 2 | $a_{2,x} = 60.0\,\mathrm{mm}$ | $a_{min,2,x} = 32.0\,\mathrm{mm}$ | $1.88$ |

> **Note:** Cracks: restraint, axial force – Layer 3: not satisfied (α\_eff = 0.996), switched off. N\_s,adm = 754 mm² · 500 N/mm² = 377.0 kN \< N\_Riss = 378.3 kN.

> **Note:** Brittle failure in tension – Layer 3: not satisfied (α\_eff = 0.87), switched off. N\_Rd = 754 mm² · 435 N/mm² = 327.8 kN \< N\_Riss = 378.3 kN.

**Key figures**

| Key figure | Symbol | Value |
| :--- | :--- | ---: |
| Reinforcement quantity | $\mu_s$ | $123\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Height of the spacers | $h_{Dist}$ | $176\,\mathrm{mm}$ |
| Amplification factor, tension at bottom | $\omega_w$ | $4.18$ |
| Amplification factor, tension at top | $\omega_w'$ | $7.86$ |
| Moment resistance, tension at bottom | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6\,\mathrm{kNm}$ |
| Moment resistance, tension at top | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3\,\mathrm{kNm}$ |
| Tensile resistance | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8\,\mathrm{kN}$ |
| Compressive resistance | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000\,\mathrm{kN}$ |
| Relative depth of the compression zone, tension at bottom | $\left(x/d\right)^{+}$ | $0.258$ |
| Relative depth of the compression zone, tension at top | $\left(x/d\right)^{-}$ | $0.078$ |
| Shear resistance without stirrups, maximum | $V_{Rd,max}$ | $266.3\,\mathrm{kN}/\mathrm{m}$ |
| Shear resistance without stirrups, minimum with elastic reinforcement | $V_{Rd,min}$ | $162.9\,\mathrm{kN}/\mathrm{m}$ |

### Unterzug

**Cross-section data**

$$
\text{C30/37} \qquad A = 180000\,\mathrm{mm}^2 \qquad y_S = 150.0\,\mathrm{mm} \qquad z_S = 300.0\,\mathrm{mm}
$$

**Reinforcement and shear walls**

| Element | Reinforcement | Steel |
| :--- | :--- | :--- |
| Line 1 | $4 \varnothing 20$ | B500B |
| Line 2 | $2 \varnothing 12$ | B500B |
| Wall 1 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Wall 2 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Wall 3 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Wall 4 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shear force and torsion | Feld | $V_{Rd} = 197.2\,\mathrm{kN}$ | $V_{Ed} = 112.5\,\mathrm{kN}$ | $1.75$ |
| Shear force and torsion | GZT, L2 at x = 6.00 m | $V_{Rd} = 197.2\,\mathrm{kN}$ | $V_{Ed} = 49.8\,\mathrm{kN}$ | $3.96$ |
| Bending and axial force | Feld | $M_{Rd} = 201.1\,\mathrm{kNm}$ | $M_{Ed} = 150.6\,\mathrm{kNm}$ | $1.34$ |
| Bending and axial force | GZT, L2 at x = 2.99 m | $M_{Rd} = 277.7\,\mathrm{kNm}$ | $M_{Ed} = 150.1\,\mathrm{kNm}$ | $1.85$ |
| Cracks: quasi-permanent load cases | Quasi-permanent, L2 at x = 3.04 m | $\sigma_{s,adm} = 500\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_s = 169\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.96$ |

**Key figures**

| Key figure | Symbol | Value |
| :--- | :--- | ---: |
| Reinforcement quantity | $\mu_s$ | $65\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Moment resistance, tension at bottom | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7\,\mathrm{kNm}$ |
| Moment resistance, tension at top | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2\,\mathrm{kNm}$ |
| Moment resistance, tension on the left | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4\,\mathrm{kNm}$ |
| Moment resistance, tension on the right | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4\,\mathrm{kNm}$ |
| Tensile resistance | $N_{Rd}^{+}$ | $644.7\,\mathrm{kN}$ |
| Compressive resistance | $N_{Rd}^{-}$ | $-4163.5\,\mathrm{kN}$ |
| Relative depth of the compression zone, tension at bottom | $\left(x/d\right)_{y}^{+}$ | $0.167$ |
| Relative depth of the compression zone, tension at top | $\left(x/d\right)_{y}^{-}$ | $0.079$ |
| Relative depth of the compression zone, tension on the left | $\left(x/d\right)_{z}^{+}$ | $0.317$ |
| Relative depth of the compression zone, tension on the right | $\left(x/d\right)_{z}^{-}$ | $0.317$ |
| Shear resistance in z | $V_{z,Rd}$ | $394.3\,\mathrm{kN}$ |
| Shear resistance in y | $V_{y,Rd}$ | $157.7\,\mathrm{kN}$ |
| Torsional resistance | $T_{Rd}$ | $78.9\,\mathrm{kNm}$ |

### Kern aus vier Wänden

No verification carried out.

**Key figures**

| Key figure | Symbol | Value |
| :--- | :--- | ---: |
| Reinforcement quantity | $\mu_s$ | $48\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Moment resistance, tension at bottom | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6\,\mathrm{kNm}$ |
| Moment resistance, tension at top | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6\,\mathrm{kNm}$ |
| Moment resistance, tension on the left | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7\,\mathrm{kNm}$ |
| Moment resistance, tension on the right | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7\,\mathrm{kNm}$ |
| Tensile resistance | $N_{Rd}^{+}$ | $13375\,\mathrm{kN}$ |
| Compressive resistance | $N_{Rd}^{-}$ | $-111689.7\,\mathrm{kN}$ |
| Relative depth of the compression zone, tension at bottom | $\left(x/d\right)_{y}^{+}$ | $0.023$ |
| Relative depth of the compression zone, tension at top | $\left(x/d\right)_{y}^{-}$ | $0.023$ |
| Relative depth of the compression zone, tension on the left | $\left(x/d\right)_{z}^{+}$ | $0.021$ |
| Relative depth of the compression zone, tension on the right | $\left(x/d\right)_{z}^{-}$ | $0.021$ |

### Hall with duopitch roof

**Key figures**

| Key figure | Symbol | Value |
| :--- | :--- | ---: |
| Snow load on the terrain | $s_k$ | $1.58\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Snow: Roof, left | $q_{k,1}$ | $1.26\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Snow: Roof, right | $q_{k,2}$ | $0.63\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Reduction factor, rare | $\psi_0$ | $0.9$ |
| Reduction factor, frequent | $\psi_1$ | $0.58$ |
| Reduction factor, quasi-permanent | $\psi_2$ | $0$ |
| Velocity pressure of the wind | $q_p$ | $0.9\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Wind, across | $Q_{k,1}$ | $194.9\,\mathrm{kN}$ |
| Wind, along | $Q_{k,2}$ | $83.7\,\mathrm{kN}$ |
| Wind, vertical | $Q_{k,3}$ | $-174.6\,\mathrm{kN}$ |

### Girder on column

**Data for the connection**

$$
t = 10\,\mathrm{mm} \qquad a = 7\,\mathrm{mm} \qquad g = 10\,\mathrm{mm} \qquad e_T = 40\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the bolts [kNm] | M at the weld [kNm] |
| :--- | ---: | ---: | ---: | ---: |
| GZT | $100.0$ | $0.0$ | $5.00$ | $5.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shearing of the bolts | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 53.4\,\mathrm{kN}$ | $1.76$ |
| Bearing at the holes | GZT | $1 = 1$ | $\eta_w = 0.556$ | $1.80$ |
| Tearing through the holes | GZT | $V_{Rd,p,v} = 284.1\,\mathrm{kN}$ | $V_{Ed} = 100.0\,\mathrm{kN}$ | $2.84$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 114.6\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.95$ |
| Fillet weld | GZT | $F_{w,Rd} = 1714\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 451\,\mathrm{N}/\mathrm{mm}$ | $3.80$ |

### Tension member on a slotted-in plate

**Data for the connection**

$$
b = 160\,\mathrm{mm} \qquad h = 240\,\mathrm{mm} \qquad n_1 = 3 \qquad n_2 = 4 \qquad a_1 = 85\,\mathrm{mm} \qquad a_2 = 50\,\mathrm{mm} \qquad a_3 = 85\,\mathrm{mm} \qquad t = 8\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the fasteners [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $110.0$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Dowels in the timber | GZT | $R_d = 11.12\,\mathrm{kN}$ | $F_{Ed} = 9.17\,\mathrm{kN}$ | $1.21$ |
| Timber in the connection | GZT | $R_{v,d} = 146.9\,\mathrm{kN}$ | $N_{Ed} = 110.0\,\mathrm{kN}$ | $1.34$ |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |
| Bearing at the holes | GZT | $F_{b,Rd,p,x} = 94.0\,\mathrm{kN}$ | $F_{x,Ed} = 9.2\,\mathrm{kN}$ | $10.25$ |
| Tearing through the holes | GZT | $N_{Rd,net} = 414.2\,\mathrm{kN}$ | $N_{Ed} = 110.0\,\mathrm{kN}$ | $3.77$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}$ | $4.43$ |

> **Note:** Tension perpendicular to the grain in the timber – GZT: No action → no verification.

### Column base

**Data for the connection**

$$
h_p = 300\,\mathrm{mm} \qquad b_p = 300\,\mathrm{mm} \qquad t = 25\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad t_m = 30\,\mathrm{mm} \qquad \mu = 0.2
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | M from the shear key [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $-1100.0$ | $40.0$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression under the base plate | GZT | $N_{Rd} = 1525.1\,\mathrm{kN}$ | $N_{Ed} = 1100.0\,\mathrm{kN}$ | $1.39$ |
| Shear force at the base | GZT | $V_{Rd} = 220.0\,\mathrm{kN}$ | $V_{Ed} = 40.0\,\mathrm{kN}$ | $5.50$ |
| Fillet welds at the base | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 967\,\mathrm{N}/\mathrm{mm}$ | $1.52$ |

### Girder in the steel frame

**Data for the connection**

$$
t = 10\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad g = 10\,\mathrm{mm} \qquad e_T = 40\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the bolts [kNm] | M at the weld [kNm] |
| :--- | ---: | ---: | ---: | ---: |
| ULS: Imposed load, L2 at the start | $88.1$ | $0.0$ | $4.41$ | $4.41$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shearing of the bolts | ULS: Imposed load, L2 at the start | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 47.0\,\mathrm{kN}$ | $2.00$ |
| Bearing at the holes | ULS: Imposed load, L2 at the start | $1 = 1$ | $\eta_w = 0.490$ | $2.04$ |
| Tearing through the holes | ULS: Imposed load, L2 at the start | $V_{Rd,p,v} = 284.1\,\mathrm{kN}$ | $V_{Ed} = 88.1\,\mathrm{kN}$ | $3.22$ |
| Stress in the plate | ULS: Imposed load, L2 at the start | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 100.9\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.35$ |
| Fillet weld | ULS: Imposed load, L2 at the start | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 397\,\mathrm{N}/\mathrm{mm}$ | $3.70$ |

> **Note:** The weld is weaker than the plate: only from a = 6.9 mm does the plate yield before it. If the girder rotates strongly, the weld tears first.

### Bracing on a gusset plate

**Data for the connection**

$$
n = 3 \qquad t = 10\,\mathrm{mm} \qquad a = 4\,\mathrm{mm} \qquad l_K = 260\,\mathrm{mm} \qquad \alpha = 45{}^{\circ} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ | M in the bolts [kNm] | Across the weld [kN] | Along the weld [kN] | M at the weld [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $130.0$ | $2.92$ | $91.9$ | $91.9$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shearing of the bolts | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 49.7\,\mathrm{kN}$ | $1.89$ |
| Bearing at the holes | GZT | $1 = 1$ | $\eta_s = 0.510$ | $1.96$ |
| Tearing through the holes | GZT | $R_{Rd,s,b} = 280.4\,\mathrm{kN}$ | $N_{Ed} = 130.0\,\mathrm{kN}$ | $2.16$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 94.2\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.59$ |
| Fillet weld | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 250\,\mathrm{N}/\mathrm{mm}$ | $3.92$ |

### Girder with end plate

**Data for the connection**

$$
t = 10\,\mathrm{mm} \qquad a = 4\,\mathrm{mm} \qquad w = 110\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad e_2 = 40\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the end plate [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $150.0$ | $0.0$ | $3.86$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shearing of the bolts | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 25.0\,\mathrm{kN}$ | $3.76$ |
| Bearing at the holes | GZT | $F_{b,Rd,p,z} = 126.1\,\mathrm{kN}$ | $F_{z,Ed} = 25.0\,\mathrm{kN}$ | $5.04$ |
| Tearing through the holes | GZT | $V_{Rd,p,v} = 568.2\,\mathrm{kN}$ | $V_{Ed} = 150.0\,\mathrm{kN}$ | $3.79$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 183.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $1.85$ |
| Fillet weld | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 375\,\mathrm{N}/\mathrm{mm}$ | $2.61$ |

> **Note:** The weld is weaker than the web: only from a = 4.9 mm does the web yield before it. If the girder rotates strongly, the weld tears first.

### Girder on two angle sections

**Data for the connection**

$$
n_1 = 3 \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad w_1 = 55\,\mathrm{mm} \qquad w_2 = 55\,\mathrm{mm} \qquad g = 10\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the bolts at the web of the girder [kNm] | V per angle section [kN] | M in its bolts at the supporting structural member [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $150.0$ | $0.0$ | $8.25$ | $75.0$ | $4.12$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shearing of the bolts | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed,1} = 42.5\,\mathrm{kN}$ | $2.21$ |
| Bearing at the holes | GZT | $1 = 1$ | $\eta_w = 0.821$ | $1.22$ |
| Tearing through the holes | GZT | $V_{Rd,w,v} = 320.0\,\mathrm{kN}$ | $V_{Ed} = 150.0\,\mathrm{kN}$ | $2.13$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.77$ |

### Tension member between two plates

**Data for the connection**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 3 \qquad a_1 = 115\,\mathrm{mm} \qquad a_2 = 65\,\mathrm{mm} \qquad a_3 = 115\,\mathrm{mm} \qquad t = 8\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the fasteners [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $80.0$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bolts in the timber | GZT | $R_d = 14.04\,\mathrm{kN}$ | $F_{Ed} = 13.33\,\mathrm{kN}$ | $1.05$ |
| Timber in the connection | GZT | $R_{v,d} = 119.2\,\mathrm{kN}$ | $N_{Ed} = 80.0\,\mathrm{kN}$ | $1.49$ |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |
| Bearing at the holes | GZT | $F_{b,Rd,p,x} = 104.4\,\mathrm{kN}$ | $F_{x,Ed} = 6.7\,\mathrm{kN}$ | $15.67$ |
| Tearing through the holes | GZT | $N_{Rd,net} = 326.1\,\mathrm{kN}$ | $N_{Ed} = 40.0\,\mathrm{kN}$ | $8.15$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $9.80$ |

> **Note:** Tension perpendicular to the grain in the timber – GZT: No action → no verification.

### Tension member with splice plates

**Data for the connection**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 3 \qquad a_1 = 115\,\mathrm{mm} \qquad a_2 = 65\,\mathrm{mm} \qquad a_3 = 115\,\mathrm{mm} \qquad t_L = 80\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the fasteners [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $60.0$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bolts in the timber | GZT | $R_d = 14.04\,\mathrm{kN}$ | $F_{Ed} = 10.00\,\mathrm{kN}$ | $1.40$ |
| Timber in the connection | GZT | $1 = 1$ | $\eta_{net} = 0.612$ | $1.63$ |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |

> **Note:** Tension perpendicular to the grain in the timber – GZT: No action → no verification.

### Pair on the column

**Data for the connection**

$$
b = 60\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 2 \qquad a_1 = 85\,\mathrm{mm} \qquad a_2 = 85\,\mathrm{mm} \qquad a_3 = 85\,\mathrm{mm} \qquad b_2 = 120\,\mathrm{mm} \qquad h_2 = 200\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the fasteners [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $20.0$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bolts in the timber | GZT | $R_d = 7.90\,\mathrm{kN}$ | $F_{Ed} = 5.00\,\mathrm{kN}$ | $1.58$ |
| Timber in the connection | GZT | $1 = 1$ | $\eta_{net} = 0.259$ | $3.85$ |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |

> **Note:** Tension perpendicular to the grain in the timber – GZT: No action → no verification.

### Column on the sill

**Data for the connection**

$$
b = 140\,\mathrm{mm} \qquad h = 140\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 140\,\mathrm{mm} \qquad v_l = 200\,\mathrm{mm} \qquad v_r = 200\,\mathrm{mm}
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $-40.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression between the timbers | GZT | $R_{c,90,d} = 49.0\,\mathrm{kN}$ | $F_{Ed} = 40.0\,\mathrm{kN}$ | $1.23$ |

### Girder on the downstand beam

**Data for the connection**

$$
b = 140\,\mathrm{mm} \qquad h = 240\,\mathrm{mm} \qquad l = 140\,\mathrm{mm} \qquad ü = 0\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 280\,\mathrm{mm} \qquad v_l = 400\,\mathrm{mm} \qquad v_r = 400\,\mathrm{mm} \qquad \Delta h = 40\,\mathrm{mm} \qquad s = 10\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $20.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression between the timbers | GZT | $R_{c,90,d} = 49.0\,\mathrm{kN}$ | $F_{Ed} = 20.0\,\mathrm{kN}$ | $2.45$ |
| Shear force at the notch | GZT | $V_{Rd} = 25.9\,\mathrm{kN}$ | $V_{Ed} = 20.0\,\mathrm{kN}$ | $1.29$ |

### Strut in a step joint

**Data for the connection**

$$
b = 140\,\mathrm{mm} \qquad d = 160\,\mathrm{mm} \qquad \beta = 45{}^{\circ} \qquad b_2 = 140\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad a_v = 250\,\mathrm{mm} \qquad t_v = 40\,\mathrm{mm}
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $-45.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression at the step joint | GZT | $R_{S,d} = 52.6\,\mathrm{kN}$ | $F_{Ed} = 45.0\,\mathrm{kN}$ | $1.17$ |
| Chord at the step joint | GZT | $R_{a,d} = 76.0\,\mathrm{kN}$ | $F_{Ed} = 45.0\,\mathrm{kN}$ | $1.69$ |

### Fixed column

**Data for the connection**

$$
h_p = 400\,\mathrm{mm} \qquad b_p = 300\,\mathrm{mm} \qquad t = 30\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad n_A = 2 \qquad e_A = 50\,\mathrm{mm} \qquad l_v = 900\,\mathrm{mm}
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | M under the base plate [kNm] | C at the flange [kN] | T of the anchor bolts [kN] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $-300.0$ | $30.0$ | $40.00$ | $350.5$ | $50.5$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression under the flange | GZT | $C_{Rd} = 906.9\,\mathrm{kN}$ | $C_{Ed} = 350.5\,\mathrm{kN}$ | $2.59$ |
| Anchor bolts in tension | GZT | $l_v = 900\,\mathrm{mm}$ | $l_{sd} = 808\,\mathrm{mm}$ | $1.11$ |
| Bending of the base plate | GZT | $M_{p,Rd} = 15.21\,\mathrm{kNm}$ | $M_{p,Ed} = 2.53\,\mathrm{kNm}$ | $6.02$ |
| Shear force at the base | GZT | $V_{Rd} = 60.0\,\mathrm{kN}$ | $V_{Ed} = 30.0\,\mathrm{kN}$ | $2.00$ |
| Fillet welds at the base | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{f,Ed} = 870\,\mathrm{N}/\mathrm{mm}$ | $1.69$ |

### Wall on foundation

**Data for the connection**

$$
b = 1000\,\mathrm{mm} \qquad d = 250\,\mathrm{mm} \qquad H = 500\,\mathrm{mm} \qquad \varnothing = 12\,\mathrm{mm} \qquad s = 150\,\mathrm{mm} \qquad l_u = 300\,\mathrm{mm} \qquad l_o = 650\,\mathrm{mm}
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: |
| GZT | $-150.0$ | $60.0$ | $35.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Axial force and moment in the joint | GZT | $M_{Rd} = 65.1\,\mathrm{kNm}$ | $M_{Ed} = 35.0\,\mathrm{kNm}$ | $1.86$ |
| Shear in the joint | GZT | $V_{Rd} = 356.8\,\mathrm{kN}$ | $V_{Ed} = 60.0\,\mathrm{kN}$ | $5.95$ |
| Length of the bars | GZT | $l_o = 650\,\mathrm{mm}$ | $l_{sd} = 522\,\mathrm{mm}$ | $1.24$ |

### Timber column on concrete

**Data for the connection**

$$
b = 140\,\mathrm{mm} \qquad h = 140\,\mathrm{mm} \qquad b_p = 180\,\mathrm{mm} \qquad h_p = 180\,\mathrm{mm} \qquad t = 15\,\mathrm{mm} \qquad t_m = 20\,\mathrm{mm} \qquad V_{R,d} = 12\,\mathrm{kN} \qquad Z_{R,d} = 20\,\mathrm{kN}
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| GZT | $-120.0$ | $5.0$ |
| Wind uplift | $8.0$ | $6.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Compression in the timber | GZT | $R_{H,d} = 227.4\,\mathrm{kN}$ | $P_{Ed} = 120.0\,\mathrm{kN}$ | $1.89$ |
| Compression on mortar and concrete | GZT | $R_{B,d} = 601.5\,\mathrm{kN}$ | $P_{Ed} = 120.0\,\mathrm{kN}$ | $5.01$ |
| Shear force and uplift at the timber | Wind uplift | $1 = 1$ | $n = 0.90$ | $1.11$ |

### Girder rigidly joined to column

**Data for the connection**

$$
a_f = 6\,\mathrm{mm} \qquad a_w = 4\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | Force in the flange [kN] | Shear in the web panel [kN] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $80.0$ | $0.0$ | $-60.0$ | $131.3$ | $207.4$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bending in the joint | GZT | $M_{Rd} = 91.3\,\mathrm{kNm}$ | $M_{Ed} = 60.0\,\mathrm{kNm}$ | $1.52$ |
| Web panel in the column | GZT | $V_{Rd} = 353.0\,\mathrm{kN}$ | $V_{Kn,Ed} = 207.4\,\mathrm{kN}$ | $1.70$ |
| Fillet weld at the flange | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $q_{f,Ed} = 747\,\mathrm{N}/\mathrm{mm}$ | $1.97$ |
| Fillet weld at the web | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 863\,\mathrm{N}/\mathrm{mm}$ | $1.14$ |

> **Note:** Web panel and web of the column are both used to more than half. How the two affect each other at the same place is not calculated: stiffeners or a supplementary web plate give some margin.

### Girder spliced with splice plates

**Data for the connection**

$$
t_L = 12\,\mathrm{mm} \qquad b_L = 150\,\mathrm{mm} \qquad t_S = 8\,\mathrm{mm} \qquad w = 90\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad p_z = 70\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad g = 10\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | Tension in the flange [kN] | Compression in the flange [kN] | M in the bolts at the web [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT | $60.0$ | $0.0$ | $70.0$ | $203.2$ | $203.2$ | $15.7$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shearing of the bolts | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 33.9\,\mathrm{kN}$ | $2.78$ |
| Bearing at the holes | GZT | $1 = 1$ | $\eta_w = 0.537$ | $1.86$ |
| Tearing through the holes | GZT | $M_{Rd,net} = 35.74\,\mathrm{kNm}$ | $M_{Ed} = 15.70\,\mathrm{kNm}$ | $2.28$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 91.7\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.69$ |
| Tension in the flange at the splice | GZT | $N_{f,net,Rd} = 416.5\,\mathrm{kN}$ | $F_{f,Ed} = 232.0\,\mathrm{kN}$ | $1.80$ |
| Compression in the splice plates | GZT | $\sigma_{L,Rd} = 314.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{L,Ed} = 112.9\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.78$ |

### Column spliced with contact

**Data for the connection**

$$
t_L = 12\,\mathrm{mm} \qquad b_L = 200\,\mathrm{mm} \qquad t_S = 8\,\mathrm{mm} \qquad w = 110\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad p_z = 50\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**What acts where**

| Combination | $N_{Ed}\ [\mathrm{kN}]$ | Compression through contact [kN] | V in the splice plates [kN] | $M_{Ed}\ [\mathrm{kNm}]$ | Tension in the flange [kN] | Compression in the flange [kN] | M in the bolts at the web [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT | $-800.0$ | $800.0$ | $20.0$ | $25.0$ | $126.1$ | $126.1$ | $3.1$ |
| Wind uplift | $60.0$ | $0.0$ | $20.0$ | $15.0$ | $99.6$ | $51.7$ | $2.4$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Shearing of the bolts | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 23.0\,\mathrm{kN}$ | $4.10$ |
| Bearing at the holes | GZT | $1 = 1$ | $\eta_w = 0.213$ | $4.69$ |
| Tearing through the holes | GZT | $M_{Rd,net} = 13.90\,\mathrm{kNm}$ | $M_{Ed} = 3.07\,\mathrm{kNm}$ | $4.52$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 53.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $6.38$ |
| Tension in the flange at the splice | GZT | $N_{f,net,Rd} = 859.2\,\mathrm{kN}$ | $F_{f,Ed} = 142.2\,\mathrm{kN}$ | $6.04$ |
| Compression in the splice plates | GZT | $\sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{L,Ed} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $6.10$ |
| Contact at the splice | GZT | $N_{K,Rd} = 2639.9\,\mathrm{kN}$ | $N_{Ed} = 800.0\,\mathrm{kN}$ | $3.30$ |

### Secondary girder with inclined screws

**Data for the connection**

$$
b = 140\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 240\,\mathrm{mm} \qquad \alpha = 45{}^{\circ} \qquad l_1 = 120\,\mathrm{mm} \qquad l_2 = 120\,\mathrm{mm}
$$

**What acts where**

| Combination | Tension per screw [kN] | Compression per screw [kN] |
| :--- | ---: | ---: |
| GZT | $4.24$ | $4.24$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |
| Thread in the timber | GZT | $R_{ax,1,d} = 6.21\,\mathrm{kN}$ | $F_{ax,Ed} = 4.24\,\mathrm{kN}$ | $1.46$ |
| Tension and flexural buckling of the screws | GZT | $R_{k,d} = 7.0\,\mathrm{kN}$ | $F_{ax,c,Ed} = 4.24\,\mathrm{kN}$ | $1.65$ |

> **Note:** Tension perpendicular to the grain in the timber – GZT: The connection extends over 71 % of the height: from 70 % on no strengthening is needed.

### Tension member with perforated plates

**Data for the connection**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 5 \qquad n_2 = 4 \qquad a_1 = 40\,\mathrm{mm} \qquad a_2 = 20\,\mathrm{mm} \qquad a_3 = 60\,\mathrm{mm} \qquad t = 2\,\mathrm{mm} \qquad l = 50\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the fasteners [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $30.0$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Nails in the timber | GZT | $R_d = 2.96\,\mathrm{kN}$ | $F_{Ed} = 1.50\,\mathrm{kN}$ | $1.97$ |
| Timber in the connection | GZT | $R_{v,d} = 40.5\,\mathrm{kN}$ | $N_{Ed} = 30.0\,\mathrm{kN}$ | $1.35$ |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |
| Bearing at the holes | GZT | $F_{b,Rd,p,x} = 5.5\,\mathrm{kN}$ | $F_{x,Ed} = 0.75\,\mathrm{kN}$ | $7.40$ |
| Tearing through the holes | GZT | $N_{Rd,net} = 55.1\,\mathrm{kN}$ | $N_{Ed} = 15.0\,\mathrm{kN}$ | $3.67$ |
| Stress in the plate | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 100.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.38$ |

> **Note:** Tension perpendicular to the grain in the timber – GZT: No action → no verification.

### Tension member with nailed splice plates

**Data for the connection**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 6 \qquad n_2 = 4 \qquad a_1 = 40\,\mathrm{mm} \qquad a_2 = 20\,\mathrm{mm} \qquad a_3 = 60\,\mathrm{mm} \qquad t_L = 40\,\mathrm{mm} \qquad l = 100\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in the fasteners [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $30.0$ | $0.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Nails in the timber | GZT | $R_d = 1.69\,\mathrm{kN}$ | $F_{Ed} = 1.25\,\mathrm{kN}$ | $1.35$ |
| Timber in the connection | GZT | $R_{v,d} = 24.1\,\mathrm{kN}$ | $N_{Ed} = 15.0\,\mathrm{kN}$ | $1.61$ |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |

> **Note:** Tension perpendicular to the grain in the timber – GZT: No action → no verification.

### Secondary girder in a joist hanger

**Data for the connection**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 240\,\mathrm{mm} \qquad h_S = 150\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | Tension on hanger [kN] |
| :--- | ---: | ---: |
| GZT | $8.0$ | $0.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Metal connector per data sheet | GZT | $R_{ab,d} = 11.76\,\mathrm{kN}$ | $V_{Ed} = 8.0\,\mathrm{kN}$ | $1.47$ |
| Tension perpendicular to the grain in the timber | GZT | – | – | – |
| Compression between the timbers | GZT | – | – | – |

> **Note:** Tension perpendicular to the grain in the timber – GZT: The connection extends over 71 % of the height: from 70 % on no strengthening is needed.

> **Note:** Compression between the timbers – GZT: No action → no verification.

### Beam with two angle brackets

**Data for the connection**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 200\,\mathrm{mm} \qquad z_o = 80\,\mathrm{mm}
$$

**What acts where**

| Combination | $V_{Ed}\ [\mathrm{kN}]$ | Lengthwise on angle brackets [kN] |
| :--- | ---: | ---: |
| Full load | $12.0$ | $0.0$ |
| Wind uplift | $-4.0$ | $1.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Metal connector per data sheet | Wind uplift | $1 = 1$ | $n = 0.78$ | $1.28$ |
| Tension perpendicular to the grain in the timber | Wind uplift | $R_{90,d} = 5.0\,\mathrm{kN}$ | $F_{t,90,Ed} = 3.14\,\mathrm{kN}$ | $1.59$ |
| Compression between the timbers | Full load | $R_{c,90,d} = 26.6\,\mathrm{kN}$ | $N_{K,Ed} = 12.0\,\mathrm{kN}$ | $2.22$ |

### Girder on the wall

**Data for the connection**

$$
l_p = 150\,\mathrm{mm} \qquad b_p = 200\,\mathrm{mm} \qquad t = 20\,\mathrm{mm} \qquad t_m = 20\,\mathrm{mm} \qquad a_R = 40\,\mathrm{mm} \qquad \mu = 0.2
$$

**What acts where**

| Combination | $A_{Ed}\ [\mathrm{kN}]$ | $H_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| GZT | $100.0$ | $5.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Pressure under the bearing plate | GZT | $R_{P,Rd} = 220.7\,\mathrm{kN}$ | $A_{Ed} = 100.0\,\mathrm{kN}$ | $2.21$ |
| Web above the support | GZT | $F_{D,Rd} = 376.7\,\mathrm{kN}$ | $A_{Ed} = 100.0\,\mathrm{kN}$ | $3.77$ |
| Force along the girder | GZT | $H_{Rd} = 20.0\,\mathrm{kN}$ | $H_{Ed} = 5.0\,\mathrm{kN}$ | $4.00$ |

### Corbel on the column

**Data for the connection**

$$
l_K = 300\,\mathrm{mm} \qquad h = 400\,\mathrm{mm} \qquad b = 300\,\mathrm{mm} \qquad a_c = 150\,\mathrm{mm} \qquad n = 4 \qquad \varnothing = 14\,\mathrm{mm}
$$

**What acts where**

| Combination | $F_{Ed}\ [\mathrm{kN}]$ | $H_{Ed}\ [\mathrm{kN}]$ | $T_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| GZT | $250.0$ | $50.0$ | $196.1$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Pressure at the bearing plate | GZT | $F_{Rd} = 480.0\,\mathrm{kN}$ | $F_{Ed} = 250.0\,\mathrm{kN}$ | $1.92$ |
| Inclined strut | GZT | $D_{Rd} = 537.0\,\mathrm{kN}$ | $D_{Ed} = 289.6\,\mathrm{kN}$ | $1.85$ |
| Tie | GZT | $T_{Rd} = 267.7\,\mathrm{kN}$ | $T_{Ed} = 196.1\,\mathrm{kN}$ | $1.37$ |
| Anchorage of the tie | GZT | $l_{vorh} = 190\,\mathrm{mm}$ | $l_{b,h} = 153\,\mathrm{mm}$ | $1.24$ |

### Fundament Stütze

**Foundation data**

$$
\begin{aligned} & \varphi_{eff} = 27.51{}^{\circ} \qquad c_{eff} = 0\,\mathrm{kPa} \qquad \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 12\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad t = 1.2\,\mathrm{m} \qquad t_1 = 5\,\mathrm{m} \end{aligned}
$$

**Bearing capacity factors**

| Cohesion |  | Lateral surcharge |  | Weight of the sliding mass |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $24.86$ | $N_{q}$ | $13.95$ | $N_{\gamma}$ | $12.14$ |
| $s_{c}$ | $1.45$ | $s_{q}$ | $1.42$ | $s_{\gamma}$ | $0.68$ |
| $d_{c}$ | $1.22$ | $d_{q}$ | $1.16$ | $d_{\gamma}$ | $1.00$ |
| $i_{c}$ | $0.76$ | $i_{q}$ | $0.77$ | $i_{\gamma}$ | $0.70$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bearing capacity failure | Tragsicherheit | $N_{Rd} = 2369.8\,\mathrm{kN}$ | $N_{Ed} = 1500.0\,\mathrm{kN}$ | $1.58$ |
| Sliding | Tragsicherheit | $T_{Rd} = 650.9\,\mathrm{kN}$ | $T_{Ed} = 150.0\,\mathrm{kN}$ | $4.34$ |
| Overturning of the foundation | Tragsicherheit | – | – | – |

> **Note:** Overturning of the foundation – Tragsicherheit: Without a moment the load is centred → no verification.

### Fundament Stütze

**Foundation data**

$$
B = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad q_W = 24\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 196\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{rigid, point K}
$$

**Layers**

| Layer | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gravel, sandy | $0.00 – 2.00$ | $60.0$ | $180.0$ | $0.1$ | $3.4$ | $3.5$ |
| Silt, clayey | $2.00 – 5.00$ | $15.0$ | $45.0$ | $0.2$ | $5.7$ | $6.0$ |
| Moraine | $5.00 – 9.00$ | $100.0$ | $250.0$ | $0.0$ | $0.4$ | $0.4$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Settlement | rigid, point K | $s_{zul} = 25.0\,\mathrm{mm}$ | $s = 9.9\,\mathrm{mm}$ | $2.54$ |

### Pfahl Stütze

**Pile data**

$$
\begin{aligned} & \text{Bored pile} \qquad D = 900\,\mathrm{mm} \qquad L = 12\,\mathrm{m} \qquad t_K = 1.5\,\mathrm{m} \qquad t_w = 3\,\mathrm{m} \\ & n = 12 \qquad \varnothing_l = 20\,\mathrm{mm} \qquad c = 75\,\mathrm{mm} \qquad \varnothing_w = 10\,\mathrm{mm} \qquad s_w = 150\,\mathrm{mm} \qquad \eta_i = 0.8 \qquad \text{Calculation} \qquad \eta_a = 0.7 \end{aligned}
$$

**Resistances**

| Resistance |  | $\text{Compression}\ [\mathrm{kN}]$ | $\text{Tension}\ [\mathrm{kN}]$ |
| :--- | :--- | ---: | ---: |
| Shaft | $R_{s,k}$ | $1100$ | $1100$ |
| Toe | $R_{b,k}$ | $3168$ | – |
| External, characteristic | $R_{a,k}$ | $4268$ | $1100$ |
| External, design value | $R_{a,d}$ | $2298$ | $481$ |
| Cross-section | $R_{mat,d}$ | $14156$ | $1639$ |
| Internal, design value | $R_{i,d}$ | $11325$ | $1311$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| External resistance of the pile | Tragsicherheit | $R_{a,d} = 2298\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $1.15$ |
| Internal resistance of the pile | Tragsicherheit | $R_{i,d} = 11325\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $5.66$ |
| Lateral external resistance of the pile | Tragsicherheit | $R_{tr,d} = 330.0\,\mathrm{kN}$ | $H_{Ed} = 100.0\,\mathrm{kN}$ | $3.30$ |
| Soil reaction on the pile | Tragsicherheit | $p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}$ | $q_d = 68\,\mathrm{kN}/\mathrm{m}$ | $2.02$ |
| Bending in the pile | Tragsicherheit | $M_{Rd} = 904.0\,\mathrm{kNm}$ | $\left\vert M\right\vert  = 132.2\,\mathrm{kNm}$ | $6.84$ |
| Shear force in the pile | Tragsicherheit | $V_{Rd} = 268.7\,\mathrm{kN}$ | $\left\vert V\right\vert  = 100.0\,\mathrm{kN}$ | $2.69$ |

**Key figures**

| Key figure | Symbol | Value |
| :--- | :--- | ---: |
| Axial spring in compression | $k_v$ | $1095\,\mathrm{MN}/\mathrm{m}$ |
| Axial spring in tension | $k_{v,Z}$ | $936\,\mathrm{MN}/\mathrm{m}$ |
| Lateral spring, head free to rotate | $k_h$ | $66.26\,\mathrm{MN}/\mathrm{m}$ |
| Lateral spring, head fixed | $K_{HH}$ | $149.93\,\mathrm{MN}/\mathrm{m}$ |
| Coupling at the head | $K_{HM}$ | $-249.35\,\mathrm{MN}$ |
| Rotational spring, head not displaced | $K_{MM}$ | $743.14\,\mathrm{MNm}/\mathrm{rad}$ |

### Basement wall

**Key figures**

| Key figure | Symbol | Value |
| :--- | :--- | ---: |
| Earth pressure, horizontal | $E_{h,d}$ | $72.5\,\mathrm{kN}/\mathrm{m}$ |
| Earth pressure, vertical | $E_{v,d}$ | $0\,\mathrm{kN}/\mathrm{m}$ |
| Water pressure, horizontal | $W_{h,d}$ | $8.6\,\mathrm{kN}/\mathrm{m}$ |

### Retaining wall

**Key figures**

| Key figure | Symbol | Value |
| :--- | :--- | ---: |
| Passive earth pressure, horizontal | $R_{h,d}$ | $164.5\,\mathrm{kN}/\mathrm{m}$ |
| Passive earth pressure, vertical | $R_{v,d}$ | $-53.4\,\mathrm{kN}/\mathrm{m}$ |

### L-shaped retaining wall

**Data of the retaining wall**

$$
H = 4\,\mathrm{m} \qquad l_V = 0.7\,\mathrm{m} \qquad d_u = 0.3\,\mathrm{m} \qquad l_H = 2.1\,\mathrm{m} \qquad h_F = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Forces and contact pressure at the foundation base**

| Coefficients | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Weight unfavourable, γ\_G,sup | $337$ | $79$ | $41$ | $0.12$ | $134$ | $83$ |
| Weight favourable, γ\_G,inf | $226$ | $79$ | $74$ | $0.33$ | $119$ | $27$ |
| Overturning, type 1 | $204$ | $79$ | $79$ | $0.39$ | $115$ | $16$ |
| Service, for the kern | $226$ | $77$ | $67$ | $0.30$ | $115$ | $31$ |
| Service, for the settlement | $247$ | $77$ | $56$ | $0.23$ | $115$ | $44$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Overturning of the retaining wall | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |
| Resultant within the kern | – | $e_K = 0.517\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.296\,\mathrm{m}$ | $1.74$ |
| Bending | Wall | $M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}$ | $M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}$ | $1.44$ |
| Shear force | Wall | $v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}$ | $2.31$ |
| Depth of the compression zone | Wall | $\left(x/d\right)_{max} = 0.350$ | $\left(x/d\right) = 0.173$ | $2.03$ |
| Brittle failure | Base slab in front | $M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}$ | $M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m}$ | $2.04$ |
| Minimum reinforcement against cracking | Base slab, bottom | $n_s = 513.1\,\mathrm{kN}/\mathrm{m}$ | $n_r = 483.3\,\mathrm{kN}/\mathrm{m}$ | $1.06$ |
| Bearing capacity failure | Weight favourable, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Sliding | Weight favourable, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Settlement | flexible, centre | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

> **Note:** The base slab is not rigid relative to the soil, K \< 0.1 (ch. 11.3): the contact pressure is not linear, and the settlement is computed as flexible, below the middle.

> **Note:** Not computed are the pressure caused by compacting behind the stem (SIA 267:2013, 12.4.3.6), and the corner: how the bars of the stem are anchored in the base slab.

> **Note:** Whether the whole hillside slides together with the retaining wall is not checked by this app: the app “Slope” computes that.

### L-shaped retaining wall

**Foundation data**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 3.1\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Strip, per metre} \end{aligned}
$$

**Bearing capacity factors**

| Cohesion |  | Lateral surcharge |  | Weight of the sliding mass |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.13$ | $d_{q}$ | $1.09$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.53$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.55$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.43$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.38$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.41$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.27$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bearing capacity failure | Weight favourable, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Sliding | Weight favourable, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Overturning of the retaining wall | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |

### L-shaped retaining wall

**Foundation data**

$$
B = 3.1\,\mathrm{m} \qquad \text{Strip} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{flexible, centre}
$$

**Layers**

| Layer | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.3$ | $2.0$ | $2.3$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Settlement | flexible, centre | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

### Gravity wall

**Data of the retaining wall**

$$
H = 3\,\mathrm{m} \qquad d_o = 0.5\,\mathrm{m} \qquad a_V = 1.1\,\mathrm{m} \qquad a_H = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Forces and contact pressure at the foundation base**

| Coefficients | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Weight unfavourable, γ\_G,sup | $151$ | $43$ | $20$ | $0.14$ | $106$ | $45$ |
| Weight favourable, γ\_G,inf | $118$ | $43$ | $24$ | $0.20$ | $95$ | $24$ |
| Overturning, type 1 | $109$ | $43$ | $25$ | $0.23$ | $91$ | $18$ |
| Service, for the kern | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |
| Service, for the settlement | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Overturning of the retaining wall | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |
| Resultant within the kern | – | $e_K = 0.333\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $1.11$ |
| Eccentric compression in the retaining wall | – | $e_{Rd} = 0.997\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.418\,\mathrm{m}$ | $2.38$ |
| Open joint in the retaining wall | – | $e_{max} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $2.22$ |
| Shear in the retaining wall | – | $V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}$ | $6.96$ |
| Bearing capacity failure | Weight favourable, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Sliding | Weight favourable, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Settlement | rigid, point K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

> **Note:** Without reinforcement, nothing distributes the cracks from shrinkage and temperature: movement joints across the retaining wall help (SIA 262:2025, 5.4.1).

> **Note:** Not computed is the pressure caused by compacting behind the retaining wall (SIA 267:2013, 12.4.3.6).

> **Note:** Whether the whole hillside slides together with the retaining wall is not checked by this app: the app “Slope” computes that.

### Gravity wall

**Foundation data**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Strip, per metre} \end{aligned}
$$

**Bearing capacity factors**

| Cohesion |  | Lateral surcharge |  | Weight of the sliding mass |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.19$ | $d_{q}$ | $1.13$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.46$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.49$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.36$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.37$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.40$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.26$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bearing capacity failure | Weight favourable, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Sliding | Weight favourable, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Overturning of the retaining wall | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |

### Gravity wall

**Foundation data**

$$
B = 2\,\mathrm{m} \qquad \text{Strip} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{rigid, point K}
$$

**Layers**

| Layer | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Moraine | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.2$ | $0.8$ | $1.0$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Settlement | rigid, point K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

### Wohnhaus

**Building data**

$$
\begin{aligned} & \text{Zone Z1b, subsoil class C, structure class I} \\ & a_{gd} = 0.8\ \mathrm{m/s^2} \qquad \gamma_f = 1.0 \qquad q_x = 1.5 \qquad q_y = 1.5 \end{aligned}
$$

**Equivalent static forces**

| Direction | $T_1\ [\mathrm{s}]$ | $S_d$ | $F_d\ [\mathrm{kN}]$ | $M_0\ [\mathrm{kNm}]$ | $F_d(q = 1)\ [\mathrm{kN}]$ | $M_0(q = 1)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| x | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |
| y | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |

| Verification | Designation | Resistance | Action | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Equivalent static force method | Direction x | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,x} = 0.356\,\mathrm{s}$ | $4.50$ |
| Equivalent static force method | Direction y | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,y} = 0.356\,\mathrm{s}$ | $4.50$ |

All verifications performed are satisfied.

## Values

| Designation | Symbol | Value | Unit | Origin |
| :--- | :--- | ---: | :--- | :--- |
| Cross-section area, Stütze 300×300 | $A_{\text{Q1}}$ | $90000$ | mm² | calculated |
| Second moment of area about y, Stütze 300×300 | $I_{y,\text{Q1}}$ | $675$ | ·10⁶ mm⁴ | calculated |
| Axial stiffness, Stütze 300×300, C30/37 | $EA_{\text{Q1}}$ | $3026$ | MN | calculated |
| Flexural stiffness, Stütze 300×300, C30/37 | $EI_{\text{Q1}}$ | $22693$ | kNm² | calculated |
| Self-weight per metre, Stütze 300×300, C30/37 | $g_{k,\text{Q1}}$ | $2.25$ | kN/m | calculated |
| Width, Stütze 300×300 | $b_{\text{Q1}}$ | $300$ | mm | Default |
| Height, Stütze 300×300 | $h_{\text{Q1}}$ | $300$ | mm | Default |
| Cross-section area, Unterzug | $A_{\text{Q2}}$ | $180000$ | mm² | calculated |
| Second moment of area, Unterzug | $I_{\text{Q2}}$ | $5400$ | ·10⁶ mm⁴ | calculated |
| Axial stiffness, Unterzug, C30/37 | $EA_{\text{Q2}}$ | $6052$ | MN | calculated |
| Flexural stiffness, Unterzug, C30/37 | $EI_{\text{Q2}}$ | $181547$ | kNm² | calculated |
| Self-weight per metre, Unterzug, C30/37 | $g_{k,\text{Q2}}$ | $4.5$ | kN/m | calculated |
| Acceleration due to gravity | $g$ | $10$ | m/s² | Default |
| Cross-section area, HEA 300 | $A$ | $112.53$ | cm² | calculated |
| Second moment of area about y, HEA 300 | $I_y$ | $18263.48$ | cm⁴ | calculated |
| Axial stiffness, HEA 300, S355 | $EA$ | $2363$ | MN | calculated |
| Flexural stiffness, HEA 300, S355 | $EI$ | $38353$ | kNm² | calculated |
| Self-weight per metre, HEA 300, S355 | $g_k$ | $0.88$ | kN/m | calculated |
| Width, HEA 300 | $b$ | $300$ | mm | Default |
| Height, HEA 300 | $h$ | $290$ | mm | Default |
| Root radius, HEA 300 | $r$ | $27$ | mm | Default |
| Flange thickness, HEA 300 | $t_f$ | $14$ | mm | Default |
| Web thickness, HEA 300 | $t_w$ | $8.5$ | mm | Default |
| Acceleration due to gravity | $g$ | $10$ | m/s² | Default |
| Cross-section area, HEA 200 | $A_{\text{Q1}}$ | $53.83$ | cm² | calculated |
| Second moment of area about y, HEA 200 | $I_{y,\text{Q1}}$ | $3692.15$ | cm⁴ | calculated |
| Axial stiffness, HEA 200, S355 | $EA_{\text{Q1}}$ | $1130$ | MN | calculated |
| Flexural stiffness, HEA 200, S355 | $EI_{\text{Q1}}$ | $7754$ | kNm² | calculated |
| Self-weight per metre, HEA 200, S355 | $g_{k,\text{Q1}}$ | $0.42$ | kN/m | calculated |
| Width, HEA 200 | $b_{\text{Q1}}$ | $200$ | mm | Default |
| Height, HEA 200 | $h_{\text{Q1}}$ | $190$ | mm | Default |
| Root radius, HEA 200 | $r_{\text{Q1}}$ | $18$ | mm | Default |
| Flange thickness, HEA 200 | $t_{f,\text{Q1}}$ | $10$ | mm | Default |
| Web thickness, HEA 200 | $t_{w,\text{Q1}}$ | $6.5$ | mm | Default |
| Cross-section area, IPE 300 | $A_{\text{Q2}}$ | $53.81$ | cm² | calculated |
| Second moment of area about y, IPE 300 | $I_{y,\text{Q2}}$ | $8356.1$ | cm⁴ | calculated |
| Axial stiffness, IPE 300, S355 | $EA_{\text{Q2}}$ | $1130$ | MN | calculated |
| Flexural stiffness, IPE 300, S355 | $EI_{\text{Q2}}$ | $17548$ | kNm² | calculated |
| Self-weight per metre, IPE 300, S355 | $g_{k,\text{Q2}}$ | $0.42$ | kN/m | calculated |
| Width, IPE 300 | $b_{\text{Q2}}$ | $150$ | mm | Default |
| Height, IPE 300 | $h_{\text{Q2}}$ | $300$ | mm | Default |
| Root radius, IPE 300 | $r_{\text{Q2}}$ | $15$ | mm | Default |
| Flange thickness, IPE 300 | $t_{f,\text{Q2}}$ | $10.7$ | mm | Default |
| Web thickness, IPE 300 | $t_{w,\text{Q2}}$ | $7.1$ | mm | Default |
| Acceleration due to gravity | $g$ | $10$ | m/s² | Default |
| Modulus of elasticity of structural steel | $E_a$ | $210000$ | N/mm² | Default |
| Tensile strength | $f_u$ | $510$ | N/mm² | Default |
| Yield strength | $f_y$ | $355$ | N/mm² | Default |
| Design value of the yield strength | $f_{yd}$ | $338$ | N/mm² | calculated |
| Resistance factor for strength and stability verifications | $\gamma_{M1}$ | $1.05$ |  | Default |
| Resistance factor for fasteners and net cross-section | $\gamma_{M2}$ | $1.25$ |  | Default |
| Density of structural steel | $\rho_a$ | $7850$ | kg/m³ | Default |
| Yield shear stress | $\tau_y$ | $205$ | N/mm² | Default |
| Design value of the modulus of elasticity | $E_{cd}$ | $28016$ | N/mm² | calculated |
| Mean value of the modulus of elasticity | $E_{cm}$ | $33620$ | N/mm² | calculated |
| Strain at the end of the ascending branch | $\varepsilon_{c1d}$ | $2$ | ‰ | Default |
| Ultimate strain of concrete | $\varepsilon_{c2d}$ | $3.5$ | ‰ | Default |
| Coefficient accounting for the reduction in strength | $\eta_{fc}$ | $1$ |  | calculated |
| Coefficient for the duration of the action | $\eta_t$ | $1$ |  | Default |
| Design value of the concrete compressive strength | $f_{cd}$ | $20$ | N/mm² | calculated |
| Characteristic cylinder compressive strength | $f_{ck}$ | $30$ | N/mm² | Default |
| Mean value of the cylinder compressive strength | $f_{cm}$ | $38$ | N/mm² | calculated |
| Mean value of the tensile strength | $f_{ctm}$ | $2.9$ | N/mm² | Default |
| Partial factor for concrete | $\gamma_c$ | $1.5$ |  | Default |
| Partial factor for the modulus of elasticity, compression members with second-order effects | $\gamma_{cE}$ | $1.2$ |  | Default |
| Coefficient for the modulus of elasticity depending on the aggregate | $k_E$ | $10000$ |  | Default |
| Density of concrete, unreinforced | $\rho_c$ | $2400$ | kg/m³ | Default |
| Density of reinforced concrete | $\rho_{sb}$ | $2500$ | kg/m³ | Default |
| Design value of the limiting shear stress | $\tau_{cd}$ | $1.1$ | N/mm² | calculated |
| Modulus of elasticity of reinforcing steel | $E_s$ | $200000$ | N/mm² | Default |
| Design value of the strain at maximum load | $\varepsilon_{ud}$ | $4.5$ | % | Default |
| Design value of the yield strength | $f_{yd}$ | $435$ | N/mm² | calculated |
| Design value of the yield strength in compression | $f_{yd}^{-}$ | $435$ | N/mm² | calculated |
| Characteristic yield strength | $f_{yk}$ | $500$ | N/mm² | Default |
| Characteristic yield strength in compression | $f_{yk}^{-}$ | $500$ | N/mm² | Default |
| Partial factor for reinforcing steel | $\gamma_s$ | $1.15$ |  | Default |
| Stiffness modulus, characteristic | $E_{s,k,\text{Auffüllung}}$ | $10$ | MN/m² | Default |
| Cohesion, characteristic | $c'_{k,\text{Auffüllung}}$ | $0$ | kPa | Default |
| Volume load above the groundwater, moist | $\gamma_{\text{Auffüllung}}$ | $19$ | kN/m³ | Default |
| Volume load below the groundwater, saturated | $\gamma_{g,\text{Auffüllung}}$ | $20$ | kN/m³ | Default |
| Angle of internal friction, characteristic | $\varphi'_{k,\text{Auffüllung}}$ | $30$ | ° | Default |
| Stiffness modulus, characteristic | $E_{s,k,\text{Kies, sandig}}$ | $60$ | MN/m² | Default |
| Modulus of compressibility, first loading | $M_{E,\text{Kies, sandig}}$ | $60$ | MN/m² | Default |
| Modulus of compressibility, reloading | $M'_{E,\text{Kies, sandig}}$ | $180$ | MN/m² | Default |
| Cohesion, characteristic | $c'_{k,\text{Kies, sandig}}$ | $0$ | kPa | Default |
| Volume load above the groundwater, moist | $\gamma_{\text{Kies, sandig}}$ | $21$ | kN/m³ | Default |
| Volume load below the groundwater, saturated | $\gamma_{g,\text{Kies, sandig}}$ | $22$ | kN/m³ | Default |
| Angle of internal friction, characteristic | $\varphi'_{k,\text{Kies, sandig}}$ | $32$ | ° | Default |
| Modulus of compressibility, first loading | $M_{E,\text{Silt, tonig}}$ | $15$ | MN/m² | Default |
| Modulus of compressibility, reloading | $M'_{E,\text{Silt, tonig}}$ | $45$ | MN/m² | Default |
| Stiffness modulus, characteristic | $E_{s,k,\text{Moräne}}$ | $120$ | MN/m² | Default |
| Modulus of compressibility, first loading | $M_{E,\text{Moräne}}$ | $100$ | MN/m² | Default |
| Modulus of compressibility, reloading | $M'_{E,\text{Moräne}}$ | $250$ | MN/m² | Default |
| Cohesion, characteristic | $c'_{k,\text{Moräne}}$ | $5$ | kPa | Default |
| Volume load above the groundwater, moist | $\gamma_{\text{Moräne}}$ | $22$ | kN/m³ | Default |
| Volume load below the groundwater, saturated | $\gamma_{g,\text{Moräne}}$ | $23$ | kN/m³ | Default |
| Angle of internal friction, characteristic | $\varphi'_{k,\text{Moräne}}$ | $36$ | ° | Default |
| Permanent load of the storey | $G_{k,1}$ | $2500$ | kN | Default |
| Permanent load of the storey | $G_{k,2}$ | $2500$ | kN | Default |
| Permanent load of the storey | $G_{k,3}$ | $2500$ | kN | Default |
| Permanent load of the storey | $G_{k,4}$ | $2000$ | kN | Default |
| Imposed load of the storey | $Q_{k,1}$ | $800$ | kN | Default |
| Imposed load of the storey | $Q_{k,2}$ | $800$ | kN | Default |
| Imposed load of the storey | $Q_{k,3}$ | $800$ | kN | Default |
| Imposed load of the storey | $Q_{k,4}$ | $0$ | kN | Default |
| Share of the uncracked flexural stiffness | $\eta_{EI,1}$ | $0.5$ |  | Default |
| Share of the uncracked flexural stiffness | $\eta_{EI,2}$ | $0.5$ |  | Default |
| Share of the uncracked flexural stiffness | $\eta_{EI,3}$ | $0.5$ |  | Default |
| Share of the uncracked flexural stiffness | $\eta_{EI,4}$ | $0.5$ |  | Default |
| Storey height | $h_{1}$ | $3$ | m | Default |
| Storey height | $h_{2}$ | $3$ | m | Default |
| Storey height | $h_{3}$ | $3$ | m | Default |
| Storey height | $h_{4}$ | $3$ | m | Default |
| Second moment of area about y of the core “Kern aus vier Wänden” | $I_y$ | $5.2214$ | m⁴ | calculated |
| Second moment of area about y of part 1 of the core “Kern aus vier Wänden” | $I_{y,1}$ | $0.0065$ | m⁴ | calculated |
| Second moment of area about y of part 2 of the core “Kern aus vier Wänden” | $I_{y,2}$ | $0.0065$ | m⁴ | calculated |
| Second moment of area about y of part 3 of the core “Kern aus vier Wänden” | $I_{y,3}$ | $2.6042$ | m⁴ | calculated |
| Second moment of area about y of part 4 of the core “Kern aus vier Wänden” | $I_{y,4}$ | $2.6042$ | m⁴ | calculated |
| Product of inertia of the core “Kern aus vier Wänden” | $I_{yz}$ | $0$ | m⁴ | calculated |
| Second moment of area about z of the core “Kern aus vier Wänden” | $I_z$ | $5.2214$ | m⁴ | calculated |
| Second moment of area about z of part 1 of the core “Kern aus vier Wänden” | $I_{z,1}$ | $2.6042$ | m⁴ | calculated |
| Second moment of area about z of part 2 of the core “Kern aus vier Wänden” | $I_{z,2}$ | $2.6042$ | m⁴ | calculated |
| Second moment of area about z of part 3 of the core “Kern aus vier Wänden” | $I_{z,3}$ | $0.0065$ | m⁴ | calculated |
| Second moment of area about z of part 4 of the core “Kern aus vier Wänden” | $I_{z,4}$ | $0.0065$ | m⁴ | calculated |
| Degree of compliance of the equivalent static force method in x | $\alpha_{eff,x}$ | $4.50$ |  | calculated |
| Degree of compliance of the equivalent static force method in y | $\alpha_{eff,y}$ | $4.50$ |  | calculated |
| Coefficient of the imposed load, quasi-permanent | $\psi_{2,1}$ | $0.3$ |  | Default |
| Coefficient of the imposed load, quasi-permanent | $\psi_{2,2}$ | $0.3$ |  | Default |
| Coefficient of the imposed load, quasi-permanent | $\psi_{2,3}$ | $0.3$ |  | Default |
| Coefficient of the imposed load, quasi-permanent | $\psi_{2,4}$ | $0.3$ |  | Default |
| Behaviour factor in x | $q_x$ | $1.5$ |  | Default |
| Behaviour factor in y | $q_y$ | $1.5$ |  | Default |
| Height of the wall | $H$ | $3$ | m | Default |
| Inclination of the wall from the vertical | $\alpha$ | $0$ | ° | Default |
| Inclination of the terrain behind the wall | $\beta$ | $0$ | ° | Default |
| Cohesion of Layer 1, characteristic | $c'_{k,1}$ | $0$ | kPa | calculated |
| Cohesion of Layer 2, characteristic | $c'_{k,2}$ | $0$ | kPa | calculated |
| Thickness of Layer 1 | $d_{1}$ | $1$ | m | Default |
| Thickness of Layer 2 | $d_{2}$ | $2.5$ | m | Default |
| Earth pressure, horizontal, design value | $E_{h,d}$ | $72.5$ | kN/m | calculated |
| Earth pressure, vertical, design value | $E_{v,d}$ | $0$ | kN/m | calculated |
| Water pressure, horizontal, design value | $W_{h,d}$ | $8.6$ | kN/m | calculated |
| Volume load of Layer 1 above the groundwater | $\gamma_{1}$ | $19$ | kN/m³ | calculated |
| Volume load of Layer 2 above the groundwater | $\gamma_{2}$ | $21$ | kN/m³ | calculated |
| Load factor of the earth pressure from soil and surcharge | $\gamma_{G,Q}$ | $1.35$ |  | Default |
| Load factor of the water pressure | $\gamma_W$ | $1.2$ |  | Default |
| Volume load of Layer 1 below the groundwater | $\gamma_{g,1}$ | $20$ | kN/m³ | calculated |
| Volume load of Layer 2 below the groundwater | $\gamma_{g,2}$ | $22$ | kN/m³ | calculated |
| Volume load of the groundwater | $\gamma_w$ | $10$ | kN/m³ | calculated |
| Angle of internal friction of Layer 1, characteristic | $\varphi'_{k,1}$ | $30$ | ° | calculated |
| Angle of internal friction of Layer 2, characteristic | $\varphi'_{k,2}$ | $32$ | ° | calculated |
| Permanent surcharge on the terrain | $q_G$ | $0$ | kN/m² | Default |
| Variable surcharge on the terrain | $q_Q$ | $10$ | kN/m² | Default |
| Depth of the groundwater table behind the wall | $t_w$ | $1.8$ | m | Default |
| Height of the wall | $H$ | $1.5$ | m | Default |
| Inclination of the wall from the vertical | $\alpha$ | $0$ | ° | Default |
| Inclination of the terrain behind the wall | $\beta$ | $0$ | ° | Default |
| Cohesion of Layer 1, characteristic | $c'_{k,1}$ | $5$ | kPa | calculated |
| Thickness of Layer 1 | $d_{1}$ | $2$ | m | Default |
| Passive earth pressure, horizontal, design value | $R_{h,d}$ | $164.5$ | kN/m | calculated |
| Passive earth pressure, vertical, design value | $R_{v,d}$ | $-53.4$ | kN/m | calculated |
| Volume load of Layer 1 above the groundwater | $\gamma_{1}$ | $22$ | kN/m³ | calculated |
| Resistance factor of the passive earth pressure | $\gamma_M$ | $1.4$ |  | Default |
| Volume load of Layer 1 below the groundwater | $\gamma_{g,1}$ | $23$ | kN/m³ | calculated |
| Angle of internal friction of Layer 1, characteristic | $\varphi'_{k,1}$ | $36$ | ° | calculated |
| Permanent surcharge on the terrain | $q_G$ | $0$ | kN/m² | Default |
| Variable surcharge on the terrain | $q_Q$ | $0$ | kN/m² | Default |
| Acceleration due to gravity | $g$ | $10$ | m/s² | Default |
| Volume load of the liquid | $\gamma_{fl}$ | $10$ | kN/m³ | calculated |
| Density of the liquid | $\rho_{fl}$ | $1000$ | kg/m³ | Default |
| Length of the foundation | $L$ | $2.5$ | m | Default |
| Inclination of the foundation base | $\alpha$ | $0$ | ° | Default |
| Width of the foundation | $b$ | $2$ | m | Default |
| Inclination of the terrain | $\beta$ | $0$ | ° | Default |
| Cohesion, design value | $c_{eff}$ | $0$ | kPa | calculated |
| Cohesion, characteristic | $c'_k$ | $0$ | kPa | calculated |
| Base friction angle relative to the angle of internal friction, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Default |
| Volume load of the soil, without partial factor | $\gamma$ | $21$ | kN/m³ | calculated |
| Resistance factor for bearing capacity failure and sliding | $\gamma_R$ | $1.2$ |  | Default |
| Volume load of the soil under buoyancy | $\gamma'$ | $12$ | kN/m³ | calculated |
| Partial factor for cohesion | $\gamma_c$ | $1.5$ |  | Default |
| Volume load of the soil below the groundwater, saturated | $\gamma_g$ | $22$ | kN/m³ | calculated |
| Partial factor for the angle of internal friction | $\gamma_{\varphi}$ | $1.2$ |  | Default |
| Volume load of the groundwater | $\gamma_w$ | $10$ | kN/m³ | calculated |
| Degree of compliance Sliding – Tragsicherheit | $\alpha_{eff,GL,\text{Tragsicherheit}}$ | $4.34$ |  | calculated |
| Degree of compliance Bearing capacity failure – Tragsicherheit | $\alpha_{eff,GB,\text{Tragsicherheit}}$ | $1.58$ |  | calculated |
| Angle of internal friction, design value | $\varphi_{eff}$ | $27.51$ | ° | calculated |
| Angle of internal friction, characteristic | $\varphi'_k$ | $32$ | ° | calculated |
| Permanent surcharge beside the foundation | $q_{Ed}$ | $0$ | kPa | Default |
| Depth of the foundation base below terrain | $t$ | $1.2$ | m | Default |
| Depth of the highest groundwater table below terrain | $t_1$ | $5$ | m | Default |
| Inclination of the foundation base | $\alpha$ | $0$ | ° | Default |
| Width of the foundation | $b$ | $3.1$ | m | Default |
| Inclination of the terrain | $\beta$ | $0$ | ° | Default |
| Cohesion, design value | $c_{eff}$ | $3.3$ | kPa | calculated |
| Cohesion, characteristic | $c'_k$ | $5$ | kPa | calculated |
| Base friction angle relative to the angle of internal friction, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Default |
| Volume load of the soil, without partial factor | $\gamma$ | $22$ | kN/m³ | calculated |
| Resistance factor for bearing capacity failure and sliding | $\gamma_R$ | $1.2$ |  | Default |
| Volume load of the soil under buoyancy | $\gamma'$ | $13$ | kN/m³ | calculated |
| Partial factor for cohesion | $\gamma_c$ | $1.5$ |  | Default |
| Volume load of the soil below the groundwater, saturated | $\gamma_g$ | $23$ | kN/m³ | calculated |
| Partial factor for the angle of internal friction | $\gamma_{\varphi}$ | $1.2$ |  | Default |
| Volume load of the groundwater | $\gamma_w$ | $10$ | kN/m³ | calculated |
| Degree of compliance Sliding – Weight favourable, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.39$ |  | calculated |
| Degree of compliance Sliding – Weight unfavourable, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $2.08$ |  | calculated |
| Degree of compliance Bearing capacity failure – Weight favourable, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.12$ |  | calculated |
| Degree of compliance Bearing capacity failure – Weight unfavourable, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.67$ |  | calculated |
| Angle of internal friction, design value | $\varphi_{eff}$ | $31.19$ | ° | calculated |
| Angle of internal friction, characteristic | $\varphi'_k$ | $36$ | ° | calculated |
| Permanent surcharge beside the foundation | $q_{Ed}$ | $0$ | kPa | Default |
| Depth of the foundation base below terrain | $t$ | $1$ | m | Default |
| Depth of the highest groundwater table below terrain | $t_1$ | $1$ | m | Default |
| Inclination of the foundation base | $\alpha$ | $0$ | ° | Default |
| Width of the foundation | $b$ | $2$ | m | Default |
| Inclination of the terrain | $\beta$ | $0$ | ° | Default |
| Cohesion, design value | $c_{eff}$ | $3.3$ | kPa | calculated |
| Cohesion, characteristic | $c'_k$ | $5$ | kPa | calculated |
| Base friction angle relative to the angle of internal friction, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Default |
| Volume load of the soil, without partial factor | $\gamma$ | $22$ | kN/m³ | calculated |
| Resistance factor for bearing capacity failure and sliding | $\gamma_R$ | $1.2$ |  | Default |
| Volume load of the soil under buoyancy | $\gamma'$ | $13$ | kN/m³ | calculated |
| Partial factor for cohesion | $\gamma_c$ | $1.5$ |  | Default |
| Volume load of the soil below the groundwater, saturated | $\gamma_g$ | $23$ | kN/m³ | calculated |
| Partial factor for the angle of internal friction | $\gamma_{\varphi}$ | $1.2$ |  | Default |
| Volume load of the groundwater | $\gamma_w$ | $10$ | kN/m³ | calculated |
| Degree of compliance Sliding – Weight favourable, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.34$ |  | calculated |
| Degree of compliance Sliding – Weight unfavourable, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $1.72$ |  | calculated |
| Degree of compliance Bearing capacity failure – Weight favourable, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.56$ |  | calculated |
| Degree of compliance Bearing capacity failure – Weight unfavourable, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.87$ |  | calculated |
| Angle of internal friction, design value | $\varphi_{eff}$ | $31.19$ | ° | calculated |
| Angle of internal friction, characteristic | $\varphi'_k$ | $36$ | ° | calculated |
| Permanent surcharge beside the foundation | $q_{Ed}$ | $0$ | kPa | Default |
| Depth of the foundation base below terrain | $t$ | $1$ | m | Default |
| Depth of the highest groundwater table below terrain | $t_1$ | $1$ | m | Default |
| Design value of the compressive strength parallel to the grain | $f_{c,0,d}$ | $14.5$ | N/mm² | Default |
| Design value of the compressive strength perpendicular to the grain | $f_{c,90,d}$ | $1.9$ | N/mm² | Default |
| Design value of the bending strength | $f_{m,d}$ | $16$ | N/mm² | Default |
| Design value of the tensile strength parallel to the grain | $f_{t,0,d}$ | $12$ | N/mm² | Default |
| Design value of the shear strength | $f_{v,d}$ | $1.8$ | N/mm² | Default |
| Density, 5% fractile | $\rho_k$ | $380$ | kg/m³ | Default |
| Diameter of the pile | $D$ | $900$ | mm | Default |
| Stiffness modulus of Layer 1, characteristic | $E_{s,k,1}$ | $10$ | MN/m² | calculated |
| Stiffness modulus of Layer 2, characteristic | $E_{s,k,2}$ | $60$ | MN/m² | calculated |
| Stiffness modulus of Layer 3, characteristic | $E_{s,k,3}$ | $120$ | MN/m² | calculated |
| Earth pressure coefficient at the shaft in Layer 2 | $K_{2}$ | $0.44$ |  | Default |
| Earth pressure coefficient at the shaft in Layer 3 | $K_{3}$ | $0.41$ |  | Default |
| Length of the pile | $L$ | $12$ | m | Default |
| Concrete cover of the spiral | $c$ | $75$ | mm | Default |
| Cohesion of Layer 1, characteristic | $c'_{k,1}$ | $0$ | kPa | calculated |
| Cohesion of Layer 2, characteristic | $c'_{k,2}$ | $0$ | kPa | calculated |
| Cohesion of Layer 3, characteristic | $c'_{k,3}$ | $5$ | kPa | calculated |
| Thickness of Layer 1 | $d_{1}$ | $2$ | m | Default |
| Thickness of Layer 2 | $d_{2}$ | $6$ | m | Default |
| Thickness of Layer 3 | $d_{3}$ | $15$ | m | Default |
| Pile–soil friction angle in Layer 2, as a fraction of φ'\_k | $k_{\delta,2}$ | $1$ |  | Default |
| Pile–soil friction angle in Layer 3, as a fraction of φ'\_k | $k_{\delta,3}$ | $1$ |  | Default |
| Conversion factor of the external resistance | $\eta_a$ | $0.7$ |  | Default |
| Conversion factor of the internal resistance | $\eta_i$ | $0.8$ |  | Default |
| Conversion factor of the lateral external resistance | $\eta_{a,tr}$ | $0.7$ |  | Default |
| Volume load of Layer 1 above the groundwater | $\gamma_{1}$ | $19$ | kN/m³ | calculated |
| Volume load of Layer 2 above the groundwater | $\gamma_{2}$ | $21$ | kN/m³ | calculated |
| Volume load of Layer 3 above the groundwater | $\gamma_{3}$ | $22$ | kN/m³ | calculated |
| Volume load of Layer 1 below the groundwater | $\gamma_{g,1}$ | $20$ | kN/m³ | calculated |
| Volume load of Layer 2 below the groundwater | $\gamma_{g,2}$ | $22$ | kN/m³ | calculated |
| Volume load of Layer 3 below the groundwater | $\gamma_{g,3}$ | $23$ | kN/m³ | calculated |
| Volume load of the groundwater | $\gamma_w$ | $10$ | kN/m³ | calculated |
| Number of longitudinal bars | $n$ | $12$ |  | Default |
| Degree of compliance external resistance – Tragsicherheit | $\alpha_{eff,a,\text{Tragsicherheit}}$ | $1.15$ |  | calculated |
| Degree of compliance internal resistance – Tragsicherheit | $\alpha_{eff,i,\text{Tragsicherheit}}$ | $5.66$ |  | calculated |
| Degree of compliance, bending in the pile – Tragsicherheit | $\alpha_{eff,M,\text{Tragsicherheit}}$ | $6.84$ |  | calculated |
| Degree of compliance, shear force in the pile – Tragsicherheit | $\alpha_{eff,V,\text{Tragsicherheit}}$ | $2.69$ |  | calculated |
| Degree of compliance, soil reaction – Tragsicherheit | $\alpha_{eff,E,\text{Tragsicherheit}}$ | $2.02$ |  | calculated |
| Degree of compliance, lateral external resistance – Tragsicherheit | $\alpha_{eff,tr,\text{Tragsicherheit}}$ | $3.30$ |  | calculated |
| Angle of internal friction of Layer 1, characteristic | $\varphi'_{k,1}$ | $30$ | ° | calculated |
| Angle of internal friction of Layer 2, characteristic | $\varphi'_{k,2}$ | $32$ | ° | calculated |
| Angle of internal friction of Layer 3, characteristic | $\varphi'_{k,3}$ | $36$ | ° | calculated |
| Diameter of the longitudinal bars | $\varnothing_l$ | $20$ | mm | Default |
| Diameter of the spiral | $\varnothing_w$ | $10$ | mm | Default |
| Shaft friction in Layer 1, characteristic | $q_{s,k,1}$ | $0$ | kPa | Default |
| Pitch of the spiral | $s_w$ | $150$ | mm | Default |
| Lateral spring, head fixed | $K_{HH}$ | $149.93$ | MN/m | calculated |
| Coupling at the head | $K_{HM}$ | $-249.35$ | MN | calculated |
| Rotational spring, head not displaced | $K_{MM}$ | $743.14$ | MNm/rad | calculated |
| Lateral spring, head free to rotate | $k_h$ | $66.26$ | MN/m | calculated |
| Axial spring in compression | $k_v$ | $1095$ | MN/m | calculated |
| Axial spring in tension | $k_{v,Z}$ | $936$ | MN/m | calculated |
| Depth of the pile head below the soil surface | $t_K$ | $1.5$ | m | Default |
| Depth below the soil surface down to which the lateral elastic foundation grows from zero | $t_{red}$ | $2$ | m | Default |
| Depth of the highest groundwater table below terrain | $t_w$ | $3$ | m | Default |
| Maximum aggregate size | $D_{max}$ | $32$ | mm | Default |
| Considered width (x) | $b$ | $1000$ | mm | Default |
| Considered width (y) | $b_y$ | $1000$ | mm | Default |
| Reinforcement quantity per cubic metre of concrete | $\mu_s$ | $123$ | kg/m³ | calculated |
| Concrete cover at top | $c_{nom,o}$ | $35$ | mm | Default |
| Concrete cover at bottom | $c_{nom,u}$ | $35$ | mm | Default |
| Height of the spacers (top of the inner bottom layer to underside of the inner top layer) | $h_{Dist}$ | $176$ | mm | calculated |
| Largest dimension of the embedded item (width or height) | $e_{Einlage}$ | $0$ | mm | Default |
| Slab thickness | $h$ | $300$ | mm | Default |
| Moment resistance at N\_Ed = 0, tension at top | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3$ | kNm | calculated |
| Moment resistance at N\_Ed = 0, tension at bottom | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6$ | kNm | calculated |
| Compressive resistance at M\_Ed = 0 | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000$ | kN | calculated |
| Tensile resistance at M\_Ed = 0 | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8$ | kN | calculated |
| Shear resistance without stirrups at M\_Ed = 0 and N\_Ed = 0 | $V_{Rd,max}$ | $266.3$ | kN/m | calculated |
| Shear resistance without stirrups at M\_Ed = M\_Rd and N\_Ed = 0 | $V_{Rd,min}$ | $162.9$ | kN/m | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension at top | $\left(x/d\right)^{-}$ | $0.078$ |  | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension at bottom | $\left(x/d\right)^{+}$ | $0.258$ |  | calculated |
| Reinforcement area layer 1 Basic reinforcement | $A_{s,1,y,g}$ | $754$ | mm² | calculated |
| Bar diameter layer 1 Basic reinforcement | $\varnothing_{1,y,g}$ | $12$ | mm | Default |
| Bar spacing layer 1 Basic reinforcement | $s_{1,y,g}$ | $150$ | mm | Default |
| Depth layer 1 Basic reinforcement from the top | $z_{1,y,g}$ | $259$ | mm | calculated |
| Reinforcement area layer 2 Basic reinforcement | $A_{s,2,x,g}$ | $1696$ | mm² | calculated |
| Bar diameter layer 2 Basic reinforcement | $\varnothing_{2,x,g}$ | $18$ | mm | Default |
| Bar spacing layer 2 Basic reinforcement | $s_{2,x,g}$ | $150$ | mm | Default |
| Depth layer 2 Basic reinforcement from the top | $z_{2,x,g}$ | $244$ | mm | calculated |
| Reinforcement area layer 2 Additional reinforcement | $A_{s,2,x,z}$ | $754$ | mm² | calculated |
| Bar diameter layer 2 Additional reinforcement | $\varnothing_{2,x,z}$ | $12$ | mm | Default |
| Bar spacing layer 2 Additional reinforcement | $s_{2,x,z}$ | $150$ | mm | Default |
| Depth layer 2 Additional reinforcement from the top | $z_{2,x,z}$ | $241$ | mm | calculated |
| Reinforcement area layer 3 Basic reinforcement | $A_{s,3,x,g}$ | $754$ | mm² | calculated |
| Bar diameter layer 3 Basic reinforcement | $\varnothing_{3,x,g}$ | $12$ | mm | Default |
| Bar spacing layer 3 Basic reinforcement | $s_{3,x,g}$ | $150$ | mm | Default |
| Depth layer 3 Basic reinforcement from the top | $z_{3,x,g}$ | $53$ | mm | calculated |
| Reinforcement area layer 4 Basic reinforcement | $A_{s,4,y,g}$ | $754$ | mm² | calculated |
| Bar diameter layer 4 Basic reinforcement | $\varnothing_{4,y,g}$ | $12$ | mm | Default |
| Bar spacing layer 4 Basic reinforcement | $s_{4,y,g}$ | $150$ | mm | Default |
| Depth layer 4 Basic reinforcement from the top | $z_{4,y,g}$ | $41$ | mm | calculated |
| Degree of compliance, Ductility – layer 2 | $\alpha_{eff,D,2}$ | $1.36$ |  | calculated |
| Relative depth of the compression zone – layer 2 | $\left(x/d\right)_{2}$ | $0.258$ |  | calculated |
| Degree of compliance, Ductility – layer 3 | $\alpha_{eff,D,3}$ | $4.49$ |  | calculated |
| Relative depth of the compression zone – layer 3 | $\left(x/d\right)_{3}$ | $0.078$ |  | calculated |
| Degree of compliance, clear spacing – layer 1 | $\alpha_{eff,KR,a,1}$ | $4.31$ |  | calculated |
| Degree of compliance, clear spacing – layer 2 | $\alpha_{eff,KR,a,2}$ | $1.88$ |  | calculated |
| Degree of compliance, clear spacing – layer 3 | $\alpha_{eff,KR,a,3}$ | $4.31$ |  | calculated |
| Degree of compliance, clear spacing – layer 4 | $\alpha_{eff,KR,a,4}$ | $4.31$ |  | calculated |
| Degree of compliance, bar spacing – layer 2 | $\alpha_{eff,KR,s,2}$ | $4.00$ |  | calculated |
| Degree of compliance, bar spacing – layer 3 | $\alpha_{eff,KR,s,3}$ | $2.00$ |  | calculated |
| Moment resistance at N\_Ed (x direction) – Feld | $M_{Rd,x}(N_{Ed})_{\text{Feld}}$ | $230.6$ | kNm | calculated |
| Degree of compliance x direction – Feld | $\alpha_{eff,x,\text{Feld}}$ | $2.31$ |  | calculated |
| Moment resistance at N\_Ed (x direction) – Feld mit Druck | $M_{Rd,x}(N_{Ed})_{\text{Feld mit Druck}}$ | $248.5$ | kNm | calculated |
| Degree of compliance x direction – Feld mit Druck | $\alpha_{eff,x,\text{Feld mit Druck}}$ | $2.48$ |  | calculated |
| Moment resistance at N = 0, negative (x direction) | $M_{Rd,x}(N=0)^{-}$ | $-78.3$ | kNm | calculated |
| Moment resistance at N = 0, positive (x direction) | $M_{Rd,x}(N=0)^{+}$ | $230.6$ | kNm | calculated |
| Largest positive moment resistance (x direction) | $M_{Rd,x}^{+}$ | $319$ | kNm | calculated |
| Largest negative moment resistance (x direction) | $M_{Rd,x}^{-}$ | $-251.7$ | kNm | calculated |
| Maximum compressive force that can be resisted (x direction) | $N_{Rd,x}^{-}$ | $-6000$ | kN | calculated |
| Maximum tensile force that can be resisted (x direction) | $N_{Rd,x}^{+}$ | $1393.2$ | kN | calculated |
| Moment resistance at N\_Ed (x direction) – Stütze | $M_{Rd,x}(N_{Ed})_{\text{Stütze}}$ | $78.3$ | kNm | calculated |
| Degree of compliance x direction – Stütze | $\alpha_{eff,x,\text{Stütze}}$ | $1.57$ |  | calculated |
| Degree of compliance, Cracking axial force – layer 2 x | $\alpha_{eff,NR,2,x}$ | $3.24$ |  | calculated |
| Degree of compliance, Cracking axial force – layer 3 x | $\alpha_{eff,NR,3,x}$ | $0.996$ |  | calculated |
| Degree of compliance, Steel stress from crack width x direction – Feld (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld (60 \%)}}$ | $4.47$ |  | calculated |
| Degree of compliance, Steel stress from crack width x direction – Feld mit Druck (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld mit Druck (60 \%)}}$ | $6.74$ |  | calculated |
| Degree of compliance, Steel stress from crack width x direction – Stütze (60 %) | $\alpha_{eff,\sigma,w,x,\text{Stütze (60 \%)}}$ | $3.03$ |  | calculated |
| Degree of compliance, brittle failure – layer 2 x | $\alpha_{eff,SV,2,x}$ | $5.57$ |  | calculated |
| Degree of compliance, brittle failure – layer 3 x | $\alpha_{eff,SV,3,x}$ | $1.89$ |  | calculated |
| Degree of compliance, brittle failure in tension – layer 2 x | $\alpha_{eff,SZ,2,x}$ | $2.82$ |  | calculated |
| Degree of compliance, brittle failure in tension – layer 3 x | $\alpha_{eff,SZ,3,x}$ | $0.87$ |  | calculated |
| Degree of compliance, deformation – Feld | $\alpha_{eff,w,\text{Feld}}$ | $1.17$ |  | calculated |
| Degree of compliance, Restraint in bending – layer 2 x | $\alpha_{eff,ZB,2,x}$ | $6.49$ |  | calculated |
| Degree of compliance, Restraint in bending – layer 3 x | $\alpha_{eff,ZB,3,x}$ | $2.12$ |  | calculated |
| Amplification factor of the deflection, tension at top | $\omega_w'$ | $7.86$ |  | calculated |
| Amplification factor of the deflection, tension at bottom | $\omega_w$ | $4.18$ |  | calculated |
| Area of the gross cross-section | $A$ | $180000$ | mm² | calculated |
| Steel area of the reinforcement | $A_{s,tot}$ | $1483$ | mm² | calculated |
| Second moment of area about y | $I_y$ | $5400$ | ·10⁶ mm⁴ | calculated |
| Product of inertia | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | calculated |
| Second moment of area about z | $I_z$ | $1350$ | ·10⁶ mm⁴ | calculated |
| Largest inclination of the compression diagonals | $\alpha_{max}$ | $45$ | ° | Default |
| Smallest inclination of the compression diagonals | $\alpha_{min}$ | $30$ | ° | Default |
| Reduction of the concrete compressive strength in the compression diagonals | $k_c$ | $0.55$ |  | Default |
| Moment resistance at N\_Ed = 0, tension on the left | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4$ | kNm | calculated |
| Moment resistance at N\_Ed = 0, tension at top | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2$ | kNm | calculated |
| Moment resistance at N\_Ed = 0, tension on the right | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4$ | kNm | calculated |
| Moment resistance at N\_Ed = 0, tension at bottom | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7$ | kNm | calculated |
| Compressive resistance at uniform strain | $N_{Rd}^{-}$ | $-4163.5$ | kN | calculated |
| Tensile resistance at uniform strain | $N_{Rd}^{+}$ | $644.7$ | kN | calculated |
| Torsional resistance of the shear walls, alone | $T_{Rd}$ | $78.9$ | kNm | calculated |
| Shear resistance in y of the shear walls, alone | $V_{y,Rd}$ | $157.7$ | kN | calculated |
| Shear resistance in z of the shear walls, alone | $V_{z,Rd}$ | $394.3$ | kN | calculated |
| Reinforcement quantity per cubic metre of concrete | $\mu_s$ | $65$ | kg/m³ | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension on the left | $\left(x/d\right)_{z}^{+}$ | $0.317$ |  | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension at top | $\left(x/d\right)_{y}^{-}$ | $0.079$ |  | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension on the right | $\left(x/d\right)_{z}^{-}$ | $0.317$ |  | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension at bottom | $\left(x/d\right)_{y}^{+}$ | $0.167$ |  | calculated |
| Degree of compliance, ductility – tension on the left | $\alpha_{eff,x/d,\text{Zug links}}$ | $1.10$ |  | calculated |
| Degree of compliance, ductility – tension at top | $\alpha_{eff,x/d,\text{Zug oben}}$ | $4.41$ |  | calculated |
| Degree of compliance, ductility – tension on the right | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $1.10$ |  | calculated |
| Degree of compliance, ductility – tension at bottom | $\alpha_{eff,x/d,\text{Zug unten}}$ | $2.10$ |  | calculated |
| Degree of compliance, bending and axial force – Feld | $\alpha_{eff,\text{Feld}}$ | $1.34$ |  | calculated |
| Degree of compliance, bending and axial force – GZT, L2 at x = 2.99 m | $\alpha_{eff,\text{GZT, L2 bei x = 2.99 m}}$ | $1.85$ |  | calculated |
| Degree of compliance, bending and axial force – GZT, L2 at x = 6.00 m | $\alpha_{eff,\text{GZT, L2 bei x = 6.00 m}}$ | $3.74$ |  | calculated |
| Maximum compressive force that can be resisted | $N_{Rd}^{-}$ | $-4163.5$ | kN | calculated |
| Maximum tensile force that can be resisted | $N_{Rd}^{+}$ | $644.7$ | kN | calculated |
| Degree of compliance, Cracking axial force – whole cross-section | $\alpha_{eff,NR}$ | $1.63$ |  | calculated |
| Degree of compliance, Steel stress from crack width – Feld (60 %) | $\alpha_{eff,\sigma,w,\text{Feld (60 \%)}}$ | $3.52$ |  | calculated |
| Degree of compliance, Steel stress from crack width – Quasi-permanent, L2 at x = 0.00 m | $\alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 0.00 m}}$ | $9.22$ |  | calculated |
| Degree of compliance, Steel stress from crack width – Quasi-permanent, L2 at x = 3.04 m | $\alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 3.04 m}}$ | $2.96$ |  | calculated |
| Degree of compliance, brittle failure – tension on the left | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.83$ |  | calculated |
| Degree of compliance, brittle failure – tension at top | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.18$ |  | calculated |
| Degree of compliance, brittle failure – tension on the right | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.83$ |  | calculated |
| Degree of compliance, brittle failure – tension at bottom | $\alpha_{eff,Riss,\text{Zug unten}}$ | $5.85$ |  | calculated |
| Degree of compliance, brittle failure in tension – whole cross-section | $\alpha_{eff,SZ}$ | $1.42$ |  | calculated |
| Moment of the longitudinal tensile force about y – Feld | $\Delta M_y$ | $0$ | kNm | calculated |
| Moment of the longitudinal tensile force about z – Feld | $\Delta M_z$ | $-13$ | kNm | calculated |
| Longitudinal tensile force from shear force and torsion – Feld | $\Delta N$ | $311.8$ | kN | calculated |
| Degree of compliance, shear force and torsion – Feld | $\alpha_{eff,V,\text{Feld}}$ | $1.75$ |  | calculated |
| Moment of the longitudinal tensile force about y – GZT, L2 at x = 2.99 m | $\Delta M_y$ | $0$ | kNm | calculated |
| Moment of the longitudinal tensile force about z – GZT, L2 at x = 2.99 m | $\Delta M_z$ | $0$ | kNm | calculated |
| Longitudinal tensile force from shear force and torsion – GZT, L2 at x = 2.99 m | $\Delta N$ | $0$ | kN | calculated |
| Moment of the longitudinal tensile force about y – GZT, L2 at x = 6.00 m | $\Delta M_y$ | $0$ | kNm | calculated |
| Moment of the longitudinal tensile force about z – GZT, L2 at x = 6.00 m | $\Delta M_z$ | $0$ | kNm | calculated |
| Longitudinal tensile force from shear force and torsion – GZT, L2 at x = 6.00 m | $\Delta N$ | $172.6$ | kN | calculated |
| Degree of compliance, shear force and torsion – GZT, L2 at x = 6.00 m | $\alpha_{eff,V,\text{GZT, L2 bei x = 6.00 m}}$ | $3.96$ |  | calculated |
| Degree of compliance, Restraint in bending – tension on the left | $\alpha_{eff,ZB,\text{Zug links}}$ | $2.21$ |  | calculated |
| Degree of compliance, Restraint in bending – tension at top | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.26$ |  | calculated |
| Degree of compliance, Restraint in bending – tension on the right | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $2.21$ |  | calculated |
| Degree of compliance, Restraint in bending – tension at bottom | $\alpha_{eff,ZB,\text{Zug unten}}$ | $6.70$ |  | calculated |
| Centroid, y | $y_S$ | $150$ | mm | calculated |
| Centroid, z | $z_S$ | $300$ | mm | calculated |
| Area of the gross cross-section | $A$ | $5000000$ | mm² | calculated |
| Steel area of the reinforcement | $A_{s,tot}$ | $30762$ | mm² | calculated |
| Second moment of area about y | $I_y$ | $64635416.7$ | ·10⁶ mm⁴ | calculated |
| Product of inertia | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | calculated |
| Second moment of area about z | $I_z$ | $91510416.7$ | ·10⁶ mm⁴ | calculated |
| Largest inclination of the compression diagonals | $\alpha_{max}$ | $45$ | ° | Default |
| Smallest inclination of the compression diagonals | $\alpha_{min}$ | $30$ | ° | Default |
| Reduction of the concrete compressive strength in the compression diagonals | $k_c$ | $0.55$ |  | Default |
| Moment resistance at N\_Ed = 0, tension on the left | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7$ | kNm | calculated |
| Moment resistance at N\_Ed = 0, tension at top | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6$ | kNm | calculated |
| Moment resistance at N\_Ed = 0, tension on the right | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7$ | kNm | calculated |
| Moment resistance at N\_Ed = 0, tension at bottom | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6$ | kNm | calculated |
| Compressive resistance at uniform strain | $N_{Rd}^{-}$ | $-111689.7$ | kN | calculated |
| Tensile resistance at uniform strain | $N_{Rd}^{+}$ | $13375$ | kN | calculated |
| Reinforcement quantity per cubic metre of concrete | $\mu_s$ | $48$ | kg/m³ | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension on the left | $\left(x/d\right)_{z}^{+}$ | $0.021$ |  | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension at top | $\left(x/d\right)_{y}^{-}$ | $0.023$ |  | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension on the right | $\left(x/d\right)_{z}^{-}$ | $0.021$ |  | calculated |
| Relative depth of the compression zone at N\_Ed = 0, tension at bottom | $\left(x/d\right)_{y}^{+}$ | $0.023$ |  | calculated |
| Degree of compliance, ductility – tension on the left | $\alpha_{eff,x/d,\text{Zug links}}$ | $17.06$ |  | calculated |
| Degree of compliance, ductility – tension at top | $\alpha_{eff,x/d,\text{Zug oben}}$ | $15.32$ |  | calculated |
| Degree of compliance, ductility – tension on the right | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $17.06$ |  | calculated |
| Degree of compliance, ductility – tension at bottom | $\alpha_{eff,x/d,\text{Zug unten}}$ | $15.32$ |  | calculated |
| Maximum compressive force that can be resisted | $N_{Rd}^{-}$ | $-111689.7$ | kN | calculated |
| Maximum tensile force that can be resisted | $N_{Rd}^{+}$ | $13375$ | kN | calculated |
| Degree of compliance, Cracking axial force – whole cross-section | $\alpha_{eff,NR}$ | $1.19$ |  | calculated |
| Degree of compliance, brittle failure – tension on the left | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.01$ |  | calculated |
| Degree of compliance, brittle failure – tension at top | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.97$ |  | calculated |
| Degree of compliance, brittle failure – tension on the right | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.01$ |  | calculated |
| Degree of compliance, brittle failure – tension at bottom | $\alpha_{eff,Riss,\text{Zug unten}}$ | $1.97$ |  | calculated |
| Degree of compliance, brittle failure in tension – whole cross-section | $\alpha_{eff,SZ}$ | $1.04$ |  | calculated |
| Degree of compliance, Restraint in bending – tension on the left | $\alpha_{eff,ZB,\text{Zug links}}$ | $1.72$ |  | calculated |
| Degree of compliance, Restraint in bending – tension at top | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.70$ |  | calculated |
| Degree of compliance, Restraint in bending – tension on the right | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $1.72$ |  | calculated |
| Degree of compliance, Restraint in bending – tension at bottom | $\alpha_{eff,ZB,\text{Zug unten}}$ | $1.70$ |  | calculated |
| Centroid, y | $y_S$ | $6000$ | mm | calculated |
| Centroid, z | $z_S$ | $5000$ | mm | calculated |
| Thermal coefficient | $C_T$ | $1$ |  | Default |
| Altitude of the site | $H_M$ | $600$ | m | Default |
| Pitch of the left roof side | $\alpha_1$ | $20$ | ° | Default |
| Pitch of the right roof side | $\alpha_2$ | $45$ | ° | Default |
| Width of the building along the ridge | $b$ | $30$ | m | Default |
| Dynamic factor | $c_d$ | $1$ |  | Default |
| Depth of the building across the ridge | $d$ | $15$ | m | Default |
| Height of the building up to the highest point | $h$ | $10$ | m | Default |
| Reduction factor, rare | $\psi_0$ | $0.9$ |  | calculated |
| Reduction factor, frequent | $\psi_1$ | $0.58$ |  | calculated |
| Reduction factor, quasi-permanent | $\psi_2$ | $0$ |  | calculated |
| Snow load: Roof, left | $q_{k,1}$ | $1.26$ | kN/m² | calculated |
| Snow load: Roof, right | $q_{k,2}$ | $0.63$ | kN/m² | calculated |
| Snow load on horizontal terrain | $s_k$ | $1.58$ | kN/m² | calculated |
| Wind force across the ridge | $Q_{k,1}$ | $194.9$ | kN | calculated |
| Wind force along the ridge | $Q_{k,2}$ | $83.7$ | kN | calculated |
| Vertical wind force | $Q_{k,3}$ | $-174.6$ | kN | calculated |
| Velocity pressure at the highest point | $q_p$ | $0.9$ | kN/m² | calculated |
| Width of the foundation | $B$ | $2$ | m | Default |
| Length of the foundation | $L$ | $2.5$ | m | Default |
| M\_E value of Layer 1, first loading | $M_{E,1}$ | $60$ | MN/m² | calculated |
| M\_E value of Layer 2, first loading | $M_{E,2}$ | $15$ | MN/m² | calculated |
| M\_E value of Layer 3, first loading | $M_{E,3}$ | $100$ | MN/m² | calculated |
| M\_E value of Layer 1, reloading | $M'_{E,1}$ | $180$ | MN/m² | calculated |
| M\_E value of Layer 2, reloading | $M'_{E,2}$ | $45$ | MN/m² | calculated |
| M\_E value of Layer 3, reloading | $M'_{E,3}$ | $250$ | MN/m² | calculated |
| Thickness of Layer 1 | $d_{1}$ | $2$ | m | Default |
| Thickness of Layer 2 | $d_{2}$ | $3$ | m | Default |
| Thickness of Layer 3 | $d_{3}$ | $4$ | m | Default |
| Maximum thickness of a sublayer | $\Delta z_{max}$ | $0.5$ | m | Default |
| Degree of compliance for settlement | $\alpha_{eff,s}$ | $2.54$ |  | calculated |
| Contact pressure from first loading | $q_E$ | $196$ | kN/m² | Default |
| Contact pressure from reloading | $q_W$ | $24$ | kN/m² | Default |
| Permissible settlement, to be specified for each construction works | $s_{zul}$ | $25$ | mm | Default |
| Width of the foundation | $B$ | $3.1$ | m | Default |
| M\_E value of Layer 1, first loading | $M_{E,1}$ | $100$ | MN/m² | calculated |
| M\_E value of Layer 1, reloading | $M'_{E,1}$ | $250$ | MN/m² | calculated |
| Thickness of Layer 1 | $d_{1}$ | $5.4$ | m | Default |
| Maximum thickness of a sublayer | $\Delta z_{max}$ | $0.5$ | m | Default |
| Degree of compliance for settlement | $\alpha_{eff,s}$ | $8.56$ |  | calculated |
| Contact pressure from first loading | $q_E$ | $58.1$ | kN/m² | Default |
| Contact pressure from reloading | $q_W$ | $21.6$ | kN/m² | Default |
| Permissible settlement, to be specified for each construction works | $s_{zul}$ | $20$ | mm | Default |
| Width of the foundation | $B$ | $2$ | m | Default |
| M\_E value of Layer 1, first loading | $M_{E,1}$ | $100$ | MN/m² | calculated |
| M\_E value of Layer 1, reloading | $M'_{E,1}$ | $250$ | MN/m² | calculated |
| Thickness of Layer 1 | $d_{1}$ | $5.4$ | m | Default |
| Maximum thickness of a sublayer | $\Delta z_{max}$ | $0.5$ | m | Default |
| Degree of compliance for settlement | $\alpha_{eff,s}$ | $20.41$ |  | calculated |
| Contact pressure from first loading | $q_E$ | $31.7$ | kN/m² | Default |
| Contact pressure from reloading | $q_W$ | $21.6$ | kN/m² | Default |
| Permissible settlement, to be specified for each construction works | $s_{zul}$ | $20$ | mm | Default |
| Maximum aggregate size | $D_{max}$ | $32$ | mm | Default |
| Height of the retaining wall from the foundation base to the top | $H$ | $4$ | m | Default |
| Permanent horizontal force at the head of the retaining wall | $H_G$ | $0$ | kN/m | Default |
| Variable horizontal force at the head of the retaining wall | $H_Q$ | $0$ | kN/m | Default |
| Constrained modulus of the ground | $M_E$ | $100$ | MN/m² | calculated |
| Permanent moment at the head of the retaining wall | $M_G$ | $0$ | kNm/m | Default |
| Variable moment at the head of the retaining wall | $M_Q$ | $0$ | kNm/m | Default |
| Permanent axial force at the head of the retaining wall | $N_G$ | $0$ | kN/m | Default |
| Variable axial force at the head of the retaining wall | $N_Q$ | $0$ | kN/m | Default |
| Inclination of the terrain behind the retaining wall | $\beta$ | $0$ | ° | Default |
| Concrete cover of the stem, front and rear | $c_W$ | $40$ | mm | Default |
| Cohesion of Layer 1, characteristic | $c'_{k,1}$ | $0$ | kPa | calculated |
| Cohesion of Layer 2, characteristic | $c'_{k,2}$ | $5$ | kPa | calculated |
| Concrete cover at the top of the base slab | $c_o$ | $40$ | mm | Default |
| Concrete cover at the bottom of the base slab | $c_u$ | $50$ | mm | Default |
| Thickness of Layer 1 | $d_{1}$ | $3.4$ | m | Default |
| Thickness of Layer 2 | $d_{2}$ | $6$ | m | Default |
| Thickness of the stem at the top | $d_o$ | $0.3$ | m | Default |
| Thickness of the stem at the bottom, at the base slab | $d_u$ | $0.3$ | m | Default |
| Acceleration due to gravity | $g$ | $10$ | m/s² | Default |
| Volume load of Layer 1 above the groundwater | $\gamma_{1}$ | $21$ | kN/m³ | calculated |
| Volume load of Layer 2 above the groundwater | $\gamma_{2}$ | $22$ | kN/m³ | calculated |
| Load factor of the earth pressure from soil and surcharge | $\gamma_{G,Q}$ | $1.35$ |  | Default |
| Load factor of the weight, favourable, for bearing capacity failure and sliding | $\gamma_{G,inf}$ | $1$ |  | Default |
| Load factor of the weight, favourable, for overturning | $\gamma_{G,inf,1}$ | $0.9$ |  | Default |
| Load factor of the weight, unfavourable | $\gamma_{G,sup}$ | $1.35$ |  | Default |
| Load factor of the variable loads other than the earth pressure | $\gamma_Q$ | $1.5$ |  | Default |
| Volume load of Layer 1 below the groundwater | $\gamma_{g,1}$ | $22$ | kN/m³ | calculated |
| Volume load of Layer 2 below the groundwater | $\gamma_{g,2}$ | $23$ | kN/m³ | calculated |
| Thickness of the base slab | $h_F$ | $0.4$ | m | Default |
| Length of the base slab behind the stem | $l_H$ | $2.1$ | m | Default |
| Length of the base slab in front of the stem | $l_V$ | $0.7$ | m | Default |
| Share of the earth pressure at rest in the increased active earth pressure | $\mu$ | $0.5$ |  | Default |
| Degree of compliance Bending – base slab behind | $\alpha_{M,\text{Fussplatte hinten}}$ | $2.23$ |  | calculated |
| Degree of compliance Bending – base slab in front | $\alpha_{M,\text{Fussplatte vorn}}$ | $5.15$ |  | calculated |
| Degree of compliance Bending – wall | $\alpha_{M,\text{Wand}}$ | $1.44$ |  | calculated |
| Degree of compliance Depth of the compression zone – base slab behind | $\alpha_{x/d,\text{Fussplatte hinten}}$ | $2.83$ |  | calculated |
| Degree of compliance Depth of the compression zone – base slab in front | $\alpha_{x/d,\text{Fussplatte vorn}}$ | $4.58$ |  | calculated |
| Degree of compliance Depth of the compression zone – wall | $\alpha_{x/d,\text{Wand}}$ | $2.03$ |  | calculated |
| Degree of compliance Resultant within the kern | $\alpha_{eff,KW}$ | $1.74$ |  | calculated |
| Degree of compliance Overturning | $\alpha_{eff,KF}$ | $2.66$ |  | calculated |
| Degree of compliance Minimum reinforcement against cracking – base slab, longitudinal | $\alpha_{MB,\text{Fussplatte längs}}$ | $1.06$ |  | calculated |
| Degree of compliance Minimum reinforcement against cracking – base slab, top | $\alpha_{MB,\text{Fussplatte oben}}$ | $1.75$ |  | calculated |
| Degree of compliance Minimum reinforcement against cracking – base slab, bottom | $\alpha_{MB,\text{Fussplatte unten}}$ | $1.06$ |  | calculated |
| Degree of compliance Minimum reinforcement against cracking – rear face of the stem | $\alpha_{MB,\text{Wand hinten}}$ | $2.24$ |  | calculated |
| Degree of compliance Minimum reinforcement against cracking – stem, longitudinal | $\alpha_{MB,\text{Wand längs}}$ | $1.36$ |  | calculated |
| Degree of compliance Minimum reinforcement against cracking – front face of the stem | $\alpha_{MB,\text{Wand vorn}}$ | $1.36$ |  | calculated |
| Degree of compliance Shear force – base slab behind | $\alpha_{V,\text{Fussplatte hinten}}$ | $3.53$ |  | calculated |
| Degree of compliance Shear force – base slab in front | $\alpha_{V,\text{Fussplatte vorn}}$ | $5.54$ |  | calculated |
| Degree of compliance Shear force – wall | $\alpha_{V,\text{Wand}}$ | $2.31$ |  | calculated |
| Degree of compliance Brittle failure – base slab behind | $\alpha_{SV,\text{Fussplatte hinten}}$ | $3.38$ |  | calculated |
| Degree of compliance Brittle failure – base slab in front | $\alpha_{SV,\text{Fussplatte vorn}}$ | $2.04$ |  | calculated |
| Degree of compliance Brittle failure – wall | $\alpha_{SV,\text{Wand}}$ | $4.14$ |  | calculated |
| Angle of internal friction of Layer 1, characteristic | $\varphi'_{k,1}$ | $32$ | ° | calculated |
| Angle of internal friction of Layer 2, characteristic | $\varphi'_{k,2}$ | $36$ | ° | calculated |
| Diameter of the longitudinal bars | $\varnothing_l$ | $14$ | mm | Default |
| Diameter of the reinforcement at the top of the base slab | $\varnothing_{F,o}$ | $18$ | mm | Default |
| Diameter of the reinforcement at the bottom of the base slab | $\varnothing_{F,u}$ | $14$ | mm | Default |
| Diameter of the reinforcement at the rear face of the stem | $\varnothing_{W,h}$ | $18$ | mm | Default |
| Diameter of the reinforcement at the front face of the stem | $\varnothing_{W,v}$ | $14$ | mm | Default |
| Share of the variable loads in service | $\psi$ | $1$ |  | Default |
| Permanent surcharge on the terrain | $q_G$ | $0$ | kN/m² | Default |
| Variable surcharge on the terrain | $q_Q$ | $10$ | kN/m² | Default |
| Bar spacing of the longitudinal bars | $s_l$ | $150$ | mm | Default |
| Bar spacing of the reinforcement at the top of the base slab | $s_{F,o}$ | $150$ | mm | Default |
| Bar spacing of the reinforcement at the bottom of the base slab | $s_{F,u}$ | $150$ | mm | Default |
| Bar spacing of the reinforcement at the rear face of the stem | $s_{W,h}$ | $150$ | mm | Default |
| Bar spacing of the reinforcement at the front face of the stem | $s_{W,v}$ | $150$ | mm | Default |
| Depth of the foundation base below the terrain in front | $t$ | $1$ | m | Default |
| Height of the retaining wall from the foundation base to the top | $H$ | $3$ | m | Default |
| Permanent horizontal force at the head of the retaining wall | $H_G$ | $0$ | kN/m | Default |
| Variable horizontal force at the head of the retaining wall | $H_Q$ | $0$ | kN/m | Default |
| Permanent moment at the head of the retaining wall | $M_G$ | $0$ | kNm/m | Default |
| Variable moment at the head of the retaining wall | $M_Q$ | $0$ | kNm/m | Default |
| Permanent axial force at the head of the retaining wall | $N_G$ | $0$ | kN/m | Default |
| Variable axial force at the head of the retaining wall | $N_Q$ | $0$ | kN/m | Default |
| Projection of the rear face towards the bottom | $a_H$ | $0.4$ | m | Default |
| Projection of the front face towards the bottom | $a_V$ | $1.1$ | m | Default |
| Inclination of the terrain behind the retaining wall | $\beta$ | $0$ | ° | Default |
| Cohesion of Layer 1, characteristic | $c'_{k,1}$ | $0$ | kPa | calculated |
| Cohesion of Layer 2, characteristic | $c'_{k,2}$ | $5$ | kPa | calculated |
| Thickness of Layer 1 | $d_{1}$ | $2.4$ | m | Default |
| Thickness of Layer 2 | $d_{2}$ | $6$ | m | Default |
| Width of the retaining wall at the top | $d_o$ | $0.5$ | m | Default |
| Acceleration due to gravity | $g$ | $10$ | m/s² | Default |
| Volume load of Layer 1 above the groundwater | $\gamma_{1}$ | $21$ | kN/m³ | calculated |
| Volume load of Layer 2 above the groundwater | $\gamma_{2}$ | $22$ | kN/m³ | calculated |
| Load factor of the earth pressure from soil and surcharge | $\gamma_{G,Q}$ | $1.35$ |  | Default |
| Load factor of the weight, favourable, for bearing capacity failure and sliding | $\gamma_{G,inf}$ | $1$ |  | Default |
| Load factor of the weight, favourable, for overturning | $\gamma_{G,inf,1}$ | $0.9$ |  | Default |
| Load factor of the weight, unfavourable | $\gamma_{G,sup}$ | $1.35$ |  | Default |
| Load factor of the variable loads other than the earth pressure | $\gamma_Q$ | $1.5$ |  | Default |
| Volume load of Layer 1 below the groundwater | $\gamma_{g,1}$ | $22$ | kN/m³ | calculated |
| Volume load of Layer 2 below the groundwater | $\gamma_{g,2}$ | $23$ | kN/m³ | calculated |
| Share of the earth pressure at rest in the increased active earth pressure | $\mu$ | $0.5$ |  | Default |
| Degree of compliance Shear in the retaining wall | $\alpha_{eff,V}$ | $6.96$ |  | calculated |
| Degree of compliance Eccentric compression in the retaining wall | $\alpha_{eff,M-N}$ | $2.38$ |  | calculated |
| Degree of compliance Resultant within the kern | $\alpha_{eff,KW}$ | $1.11$ |  | calculated |
| Degree of compliance Overturning | $\alpha_{eff,KF}$ | $2.95$ |  | calculated |
| Degree of compliance Open joint in the retaining wall | $\alpha_{eff,KL}$ | $2.22$ |  | calculated |
| Angle of internal friction of Layer 1, characteristic | $\varphi'_{k,1}$ | $32$ | ° | calculated |
| Angle of internal friction of Layer 2, characteristic | $\varphi'_{k,2}$ | $36$ | ° | calculated |
| Share of the variable loads in service | $\psi$ | $1$ |  | Default |
| Permanent surcharge on the terrain | $q_G$ | $0$ | kN/m² | Default |
| Variable surcharge on the terrain | $q_Q$ | $10$ | kN/m² | Default |
| Depth of the foundation base below the terrain in front | $t$ | $1$ | m | Default |
| Throat thickness of the fillet weld, on each side of the plate | $a$ | $7$ | mm | Default |
| Edge distance in the plate at top and bottom | $e_1$ | $40$ | mm | Default |
| Edge distance in the plate to its end | $e_2$ | $40$ | mm | Default |
| Edge distance in the web to the end of the girder | $e_T$ | $40$ | mm | Default |
| Tensile strength of the weld metal | $f_{uE}$ | $510$ | N/mm² | Default |
| Gap between the girder and the supporting structural member | $g$ | $10$ | mm | Default |
| Degree of compliance Shearing of the bolts – GZT | $\alpha_{Fv,\text{GZT}}$ | $1.76$ |  | calculated |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $2.95$ |  | calculated |
| Degree of compliance Fillet weld – GZT | $\alpha_{Fw,\text{GZT}}$ | $3.80$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.80$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $2.84$ |  | calculated |
| Spacing of the bolts one above the other | $p_1$ | $60$ | mm | Default |
| Bolts one above the other | $n_1$ | $3$ |  | Default |
| Thickness of the fin plate | $t$ | $10$ | mm | Default |
| Distance between them, along the grain of the member | $a_1$ | $85$ | mm | Default |
| Distance between the rows, perpendicular to the grain of the member | $a_2$ | $85$ | mm | Default |
| From the outermost bolts to the end grain of the member | $a_3$ | $85$ | mm | Default |
| Width of the timber | $b$ | $60$ | mm | Default |
| Width of the second timber; where there are two, that of a single one | $b_2$ | $120$ | mm | Default |
| Diameter of the fasteners | $d$ | $12$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Tensile strength of the bolts | $f_{u,k}$ | $400$ | N/mm² | Default |
| Inclination between member and second timber | $\gamma$ | $90$ | ° | Default |
| Depth of the timber | $h$ | $200$ | mm | Default |
| Depth of the second timber, perpendicular to its grain | $h_2$ | $200$ | mm | Default |
| Degree of compliance Timber in the connection – GZT | $\alpha_{Hn,\text{GZT}}$ | $3.85$ |  | calculated |
| Degree of compliance Bolts in the timber – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.58$ |  | calculated |
| Rows one above the other | $n_1$ | $2$ |  | Default |
| One behind the other, parallel to the grain | $n_2$ | $2$ |  | Default |
| Width of the column, across the sill | $b$ | $140$ | mm | Default |
| Width of the sill | $b_2$ | $140$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Depth of the column, along the sill | $h$ | $140$ | mm | Default |
| Depth of the sill | $h_2$ | $140$ | mm | Default |
| Degree of compliance Compression between the timbers – GZT | $\alpha_{Fc90,\text{GZT}}$ | $1.23$ |  | calculated |
| Projection of the sill to the left of the column | $v_l$ | $200$ | mm | Default |
| Projection of the sill to the right of the column | $v_r$ | $200$ | mm | Default |
| Width of the girder | $b$ | $140$ | mm | Default |
| Width of the downstand beam, along the girder | $b_2$ | $140$ | mm | Default |
| Depth of the notch | $\Delta h$ | $40$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Depth of the girder | $h$ | $240$ | mm | Default |
| Depth of the downstand beam | $h_2$ | $280$ | mm | Default |
| Support length, along the girder | $l$ | $140$ | mm | Default |
| Degree of compliance Shear force at the notch – GZT | $\alpha_{Fv90,\text{GZT}}$ | $1.29$ |  | calculated |
| Degree of compliance Compression between the timbers – GZT | $\alpha_{Fc90,\text{GZT}}$ | $2.45$ |  | calculated |
| From the edge of the support to the corner of the notch | $s$ | $10$ | mm | Default |
| Projection of the girder beyond the support | $ü$ | $0$ | mm | Default |
| Projection of the downstand beam on one side of the girder | $v_l$ | $400$ | mm | Default |
| Projection of the downstand beam on the other side of the girder | $v_r$ | $400$ | mm | Default |
| Projection of the chord, from its end to the cut | $a_v$ | $250$ | mm | Default |
| Width of the strut | $b$ | $140$ | mm | Default |
| Width of the chord | $b_2$ | $140$ | mm | Default |
| Inclination between strut and chord | $\beta$ | $45$ | ° | Default |
| Depth of the strut, perpendicular to its axis | $d$ | $160$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Depth of the chord | $h$ | $200$ | mm | Default |
| Degree of compliance Compression at the step joint – GZT | $\alpha_{Fca,\text{GZT}}$ | $1.17$ |  | calculated |
| Degree of compliance Chord at the step joint – GZT | $\alpha_{Fva,\text{GZT}}$ | $1.69$ |  | calculated |
| Depth of the cut | $t_v$ | $40$ | mm | Default |
| Width of the concrete under the column, in the direction of the flanges | $B$ | $1500$ | mm | Default |
| Diameter of the ribbed bar | $\varnothing_A$ | $20$ | mm | Default |
| Depth of the concrete under the column | $H$ | $1000$ | mm | Default |
| Length of the concrete under the column, in the direction of the web | $L$ | $1500$ | mm | Default |
| Throat thickness of the fillet weld all around the column | $a$ | $6$ | mm | Default |
| Width of the base plate, in the direction of the flanges | $b_p$ | $300$ | mm | Default |
| Distance of the anchor bolts from the edge of the base plate, in the direction of the web | $e_A$ | $50$ | mm | Default |
| Compressive strength of the mortar, characteristic | $f_{ck,m}$ | $50$ | N/mm² | Default |
| Tensile strength of the weld metal | $f_{uE}$ | $510$ | N/mm² | Default |
| Length of the base plate, in the direction of the web | $h_p$ | $400$ | mm | Default |
| Length of the anchor bolts in the concrete, straight | $l_v$ | $900$ | mm | Default |
| Friction coefficient between base plate and mortar | $\mu$ | $0.2$ |  | Default |
| Anchor bolts per side of the column | $n_A$ | $2$ |  | Default |
| Degree of compliance Anchor bolts in tension – GZT | $\alpha_{T,\text{GZT}}$ | $1.11$ |  | calculated |
| Degree of compliance Compression under the flange – GZT | $\alpha_{C,\text{GZT}}$ | $2.59$ |  | calculated |
| Degree of compliance Fillet welds at the base – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.69$ |  | calculated |
| Degree of compliance Shear force at the base – GZT | $\alpha_{V,\text{GZT}}$ | $2.00$ |  | calculated |
| Degree of compliance Bending of the base plate – GZT | $\alpha_{Mp,\text{GZT}}$ | $6.02$ |  | calculated |
| Spacing of the anchor bolts from each other, along the flange | $p_A$ | $150$ | mm | Default |
| Clear distance of the anchor bolts to the bars in the foundation | $s_A$ | $0$ | mm | Default |
| Thickness of the base plate | $t$ | $30$ | mm | Default |
| Thickness of the mortar joint | $t_m$ | $30$ | mm | Default |
| Diameter of the bars through the joint | $\varnothing$ | $12$ | mm | Default |
| Depth of the concrete below the joint | $H$ | $500$ | mm | Default |
| Width of the strip to which the forces apply | $b$ | $1000$ | mm | Default |
| Cover of the bars to the side | $c$ | $35$ | mm | Default |
| Thickness of the joint, in the direction of V | $d$ | $250$ | mm | Default |
| Length of the bars above the joint | $l_o$ | $650$ | mm | Default |
| Length of the bars below the joint | $l_u$ | $300$ | mm | Default |
| Degree of compliance Axial force and moment in the joint – GZT | $\alpha_{MN,\text{GZT}}$ | $1.86$ |  | calculated |
| Degree of compliance Shear in the joint – GZT | $\alpha_{V,\text{GZT}}$ | $5.95$ |  | calculated |
| Degree of compliance Length of the bars – GZT | $\alpha_{l,\text{GZT}}$ | $1.24$ |  | calculated |
| Distance between the bars, centre to centre | $s$ | $150$ | mm | Default |
| Width of the concrete under the column, along b | $B$ | $500$ | mm | Default |
| Depth of the concrete under the column | $H$ | $500$ | mm | Default |
| Length of the concrete under the column, along h | $L$ | $500$ | mm | Default |
| Resistance of the post base to the shear force | $V_{R,d}$ | $12$ | kN | Default |
| Resistance of the post base to tension | $Z_{R,d}$ | $20$ | kN | Default |
| Width of the column | $b$ | $140$ | mm | Default |
| Width of the base plate, along b | $b_p$ | $180$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $0.8$ |  | Default |
| Compressive strength of the mortar, characteristic | $f_{ck,m}$ | $50$ | N/mm² | Default |
| Depth of the column | $h$ | $140$ | mm | Default |
| Length of the base plate, along h | $h_p$ | $180$ | mm | Default |
| Degree of compliance Compression on mortar and concrete – GZT | $\alpha_{N,\text{GZT}}$ | $5.01$ |  | calculated |
| Degree of compliance Compression in the timber – GZT | $\alpha_{Fc,\text{GZT}}$ | $1.89$ |  | calculated |
| Degree of compliance Shear force and uplift at the timber – GZT | $\alpha_{V,\text{GZT}}$ | $2.40$ |  | calculated |
| Degree of compliance Shear force and uplift at the timber – Wind uplift | $\alpha_{V,\text{Wind hebt ab}}$ | $1.11$ |  | calculated |
| Thickness of the base plate | $t$ | $15$ | mm | Default |
| Thickness of the mortar joint | $t_m$ | $20$ | mm | Default |
| Throat thickness of the fillet welds at the web of the girder | $a_w$ | $4$ | mm | Default |
| Throat thickness of the fillet welds at the flanges of the girder | $a_f$ | $6$ | mm | Default |
| Longitudinal compressive stress in the column at the joint, relative to f\_y/γ\_M1 | $\eta_S$ | $1$ |  | Default |
| Tensile strength of the weld metal | $f_{uE}$ | $510$ | N/mm² | Default |
| Degree of compliance Fillet weld at the flange – GZT | $\alpha_{Ff,\text{GZT}}$ | $1.97$ |  | calculated |
| Degree of compliance Bending in the joint – GZT | $\alpha_{M,\text{GZT}}$ | $1.52$ |  | calculated |
| Degree of compliance Web panel in the column – GZT | $\alpha_{VKn,\text{GZT}}$ | $1.70$ |  | calculated |
| Degree of compliance Fillet weld at the web – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.14$ |  | calculated |
| Width of the splice plates outside the flange | $b_L$ | $150$ | mm | Default |
| Distance to the end of the splice plates and the section, at the web also at top and bottom | $e_1$ | $40$ | mm | Default |
| Gap between the two girders | $g$ | $10$ | mm | Default |
| Bolts in line at the web, on one side of the splice | $m_w$ | $2$ |  | Default |
| Bolts in line at the flange, in each of the two rows of one side | $n_f$ | $3$ |  | Default |
| Bolts one above the other at the web | $n_w$ | $3$ |  | Default |
| Degree of compliance Shearing of the bolts – GZT | $\alpha_{Fv,\text{GZT}}$ | $2.78$ |  | calculated |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $3.69$ |  | calculated |
| Degree of compliance Tension in the flange at the splice – GZT | $\alpha_{Nf,\text{GZT}}$ | $1.80$ |  | calculated |
| Degree of compliance Compression in the splice plates – GZT | $\alpha_{NL,\text{GZT}}$ | $2.78$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.86$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $2.28$ |  | calculated |
| Spacing of the bolts in line, at the flange and at the web | $p_1$ | $60$ | mm | Default |
| Spacing of the bolts at the web, one above the other | $p_z$ | $70$ | mm | Default |
| Thickness of the splice plates outside the flange | $t_L$ | $12$ | mm | Default |
| Thickness of one splice plate at the web | $t_S$ | $8$ | mm | Default |
| Distance between the two rows at the flange, across the web | $w$ | $90$ | mm | Default |
| Width of the splice plates outside the flange | $b_L$ | $200$ | mm | Default |
| Distance to the end of the splice plates and the section, at the web also at top and bottom | $e_1$ | $40$ | mm | Default |
| Bolts in line at the web, on one side of the splice | $m_w$ | $2$ |  | Default |
| Bolts in line at the flange, in each of the two rows of one side | $n_f$ | $3$ |  | Default |
| Bolts one above the other at the web | $n_w$ | $2$ |  | Default |
| Degree of compliance Shearing of the bolts – GZT | $\alpha_{Fv,\text{GZT}}$ | $4.10$ |  | calculated |
| Degree of compliance Shearing of the bolts – Wind uplift | $\alpha_{Fv,\text{Wind hebt ab}}$ | $5.67$ |  | calculated |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $6.38$ |  | calculated |
| Degree of compliance Stress in the plate – Wind uplift | $\alpha_{sig,\text{Wind hebt ab}}$ | $10.34$ |  | calculated |
| Degree of compliance Tension in the flange at the splice – GZT | $\alpha_{Nf,\text{GZT}}$ | $6.04$ |  | calculated |
| Degree of compliance Tension in the flange at the splice – Wind uplift | $\alpha_{Nf,\text{Wind hebt ab}}$ | $7.43$ |  | calculated |
| Degree of compliance Contact at the splice – GZT | $\alpha_{NK,\text{GZT}}$ | $3.30$ |  | calculated |
| Degree of compliance Compression in the splice plates – GZT | $\alpha_{NL,\text{GZT}}$ | $6.10$ |  | calculated |
| Degree of compliance Compression in the splice plates – Wind uplift | $\alpha_{NL,\text{Wind hebt ab}}$ | $13.18$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $4.69$ |  | calculated |
| Degree of compliance Bearing at the holes – Wind uplift | $\alpha_{Fb,\text{Wind hebt ab}}$ | $5.27$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $4.52$ |  | calculated |
| Degree of compliance Tearing through the holes – Wind uplift | $\alpha_{net,\text{Wind hebt ab}}$ | $5.07$ |  | calculated |
| Spacing of the bolts in line, at the flange and at the web | $p_1$ | $60$ | mm | Default |
| Spacing of the bolts at the web, one above the other | $p_z$ | $50$ | mm | Default |
| Thickness of the splice plates outside the flange | $t_L$ | $12$ | mm | Default |
| Thickness of one splice plate at the web | $t_S$ | $8$ | mm | Default |
| Distance between the two rows at the flange, across the web | $w$ | $110$ | mm | Default |
| Spacing between them, parallel to the grain | $a_1$ | $85$ | mm | Default |
| Spacing of the rows perpendicular to the grain | $a_2$ | $50$ | mm | Default |
| From the foremost dowels to the end grain | $a_3$ | $85$ | mm | Default |
| Width of the timber | $b$ | $160$ | mm | Default |
| Diameter of the fasteners | $d$ | $12$ | mm | Default |
| Edge distance in the plate to its end | $e_x$ | $40$ | mm | Default |
| Edge distance in the plate at top and bottom | $e_z$ | $40$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Tensile strength of the dowel | $f_{u,k}$ | $360$ | N/mm² | Default |
| Depth of the timber | $h$ | $240$ | mm | Default |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $4.43$ |  | calculated |
| Degree of compliance Timber in the connection – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.34$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $10.25$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $3.77$ |  | calculated |
| Degree of compliance Dowels in the timber – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.21$ |  | calculated |
| Rows one above the other | $n_1$ | $3$ |  | Default |
| Width of a slot | $s$ | $10$ | mm | Default |
| One behind the other, parallel to the grain | $n_2$ | $4$ |  | Default |
| Thickness of a slotted-in plate | $t$ | $8$ | mm | Default |
| From the hinge to the end grain | $u$ | $20$ | mm | Default |
| Resistance to flexural buckling of a screw in the timber, as a design value | $R_{k,d}$ | $7$ | kN | Default |
| Tensile resistance of a screw, as a design value | $R_{t,d}$ | $12$ | kN | Default |
| Minimum distance from the end grain to the centre of the thread | $a_{e,min}$ | $40$ | mm | Default |
| Minimum distance between two screws that cross | $a_{x,min}$ | $12$ | mm | Default |
| Spacing of screws with the same direction, side by side | $a_y$ | $56$ | mm | Default |
| Spacing of the rows one above the other, measured in the joint | $a_z$ | $70$ | mm | Default |
| Inclination of the screw to the axis of the secondary girder | $\alpha$ | $45$ | ° | Default |
| Width of the secondary girder | $b$ | $140$ | mm | Default |
| Width of the main girder | $b_2$ | $140$ | mm | Default |
| Distance between the two screws of a pair where they cross | $c$ | $12$ | mm | Default |
| Nominal diameter of the screws | $d$ | $8$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Height of the secondary girder | $h$ | $200$ | mm | Default |
| Height of the main girder | $h_2$ | $240$ | mm | Default |
| Thread in the secondary girder, along the screw | $l_1$ | $120$ | mm | Default |
| Thread in the main girder, along the screw | $l_2$ | $120$ | mm | Default |
| Degree of compliance Thread in the timber – GZT | $\alpha_{Rax,\text{GZT}}$ | $1.46$ |  | calculated |
| Degree of compliance Tension and flexural buckling of the screws – GZT | $\alpha_{Rt,\text{GZT}}$ | $1.65$ |  | calculated |
| From the top of the main girder to the top of the secondary girder | $o$ | $0$ | mm | Default |
| Pairs one above the other | $n_z$ | $1$ |  | Default |
| Pairs side by side | $n_y$ | $2$ |  | Default |
| Spacing between them, parallel to the grain | $a_1$ | $40$ | mm | Default |
| Spacing of the rows perpendicular to the grain | $a_2$ | $20$ | mm | Default |
| From the foremost dowels to the end grain | $a_3$ | $60$ | mm | Default |
| Width of the timber | $b$ | $120$ | mm | Default |
| Diameter of the fasteners | $d$ | $4$ | mm | Default |
| Diameter of the holes in the plate | $d_0$ | $5$ | mm | Default |
| Edge distance in the plate to its end | $e_x$ | $10$ | mm | Default |
| Edge distance in the plate at top and bottom | $e_z$ | $10$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Tensile strength of the nails, at least | $f_{u,k}$ | $600$ | N/mm² | Default |
| Depth of the timber | $h$ | $200$ | mm | Default |
| Length of a nail | $l$ | $50$ | mm | Default |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $3.38$ |  | calculated |
| Degree of compliance Timber in the connection – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.35$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $7.40$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $3.67$ |  | calculated |
| Degree of compliance Nails in the timber – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.97$ |  | calculated |
| Spacing of the holes in the plate, in both directions | $a_L$ | $20$ | mm | Default |
| Rows one above the other | $n_1$ | $5$ |  | Default |
| One behind the other, parallel to the grain | $n_2$ | $4$ |  | Default |
| Thickness of a plate | $t$ | $2$ | mm | Default |
| From the hinge to the end grain | $u$ | $5$ | mm | Default |
| Spacing between them, parallel to the grain | $a_1$ | $40$ | mm | Default |
| Spacing of the rows perpendicular to the grain | $a_2$ | $20$ | mm | Default |
| From the foremost dowels to the end grain | $a_3$ | $60$ | mm | Default |
| Width of the timber | $b$ | $100$ | mm | Default |
| Diameter of the fasteners | $d$ | $4$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Tensile strength of the nails, at least | $f_{u,k}$ | $600$ | N/mm² | Default |
| Depth of the timber | $h$ | $200$ | mm | Default |
| Length of a nail | $l$ | $100$ | mm | Default |
| Degree of compliance Timber in the connection – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.61$ |  | calculated |
| Degree of compliance Nails in the timber – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.35$ |  | calculated |
| Rows one above the other | $n_1$ | $6$ |  | Default |
| One behind the other, parallel to the grain | $n_2$ | $4$ |  | Default |
| Thickness of one splice plate | $t_L$ | $40$ | mm | Default |
| From the middle of the splice to the end grain | $u$ | $0$ | mm | Default |
| Resistance to tension along the secondary girder | $R_{N,k}$ | $0$ | kN | Default |
| Resistance to a downward load | $R_{ab,k}$ | $20$ | kN | Default |
| Resistance to uplift | $R_{auf,k}$ | $0$ | kN | Default |
| Width of the secondary girder | $b$ | $100$ | mm | Default |
| Width of the main girder | $b_2$ | $140$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Height of the secondary girder | $h$ | $200$ | mm | Default |
| Height of the main girder | $h_2$ | $240$ | mm | Default |
| Height of the joist hanger, from its seat | $h_S$ | $150$ | mm | Default |
| Degree of compliance Metal connector per data sheet – GZT | $\alpha_{Rp,\text{GZT}}$ | $1.47$ |  | calculated |
| From the top of the main girder to the top of the secondary girder | $o$ | $0$ | mm | Default |
| From the bottom of the secondary girder to the highest nail | $z_o$ | $130$ | mm | Default |
| From the bottom of the secondary girder to the lowest nail | $z_u$ | $20$ | mm | Default |
| Resistance of the strengthening against tension perpendicular to the grain, as a design value | $R_{90,d}$ | $5$ | kN | Default |
| Resistance of one angle bracket along the upper timber | $R_{H,k}$ | $4$ | kN | Default |
| Resistance of one angle bracket to uplift | $R_{auf,k}$ | $6$ | kN | Default |
| Width of the upper timber | $b$ | $100$ | mm | Default |
| Width of the lower timber | $b_2$ | $140$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Height of the upper timber | $h$ | $200$ | mm | Default |
| Height of the lower timber | $h_2$ | $200$ | mm | Default |
| Degree of compliance Metal connector per data sheet – Wind uplift | $\alpha_{Rp,\text{Wind hebt ab}}$ | $1.28$ |  | calculated |
| Degree of compliance Compression between the timbers – Full load | $\alpha_{Nc,\text{Volle Last}}$ | $2.22$ |  | calculated |
| Degree of compliance Tension perpendicular to the grain in the timber – Wind uplift | $\alpha_{Ft90,\text{Wind hebt ab}}$ | $1.59$ |  | calculated |
| From the joint between the timbers to the highest nail | $z_o$ | $80$ | mm | Default |
| How deep the nails reach into the lower timber from above | $z_u$ | $60$ | mm | Default |
| Width of the concrete, across the girder | $B$ | $1000$ | mm | Default |
| Height of the concrete below the bearing plate | $H$ | $1000$ | mm | Default |
| Distance of the bearing plate from the front edge of the concrete | $a_R$ | $40$ | mm | Default |
| Width of the bearing plate, across the girder | $b_p$ | $200$ | mm | Default |
| Depth of the concrete, along the girder | $d$ | $250$ | mm | Default |
| Compressive strength of the mortar, characteristic | $f_{ck,m}$ | $50$ | N/mm² | Default |
| Length of the bearing plate, along the girder | $l_p$ | $150$ | mm | Default |
| Friction coefficient between bearing plate and mortar | $\mu$ | $0.2$ |  | Default |
| Degree of compliance Pressure under the bearing plate – GZT | $\alpha_{N,\text{GZT}}$ | $2.21$ |  | calculated |
| Degree of compliance Force along the girder – GZT | $\alpha_{V,\text{GZT}}$ | $4.00$ |  | calculated |
| Degree of compliance Web above the support – GZT | $\alpha_{Fcw,\text{GZT}}$ | $3.77$ |  | calculated |
| Thickness of the bearing plate | $t$ | $20$ | mm | Default |
| Thickness of the mortar joint | $t_m$ | $20$ | mm | Default |
| How far the girder continues behind the bearing plate | $ü$ | $0$ | mm | Default |
| Diameter of the bars of the tie | $\varnothing$ | $14$ | mm | Default |
| Distance of the load from the column | $a_c$ | $150$ | mm | Default |
| Width of the corbel | $b$ | $300$ | mm | Default |
| Width of the bearing plate, across the corbel | $b_P$ | $200$ | mm | Default |
| Cover of the tie, at the top, side and front | $c$ | $35$ | mm | Default |
| Depth of the corbel at the column | $h$ | $400$ | mm | Default |
| Thickness of the column, in the direction of the corbel | $h_S$ | $400$ | mm | Default |
| Depth of the corbel at the front | $h_v$ | $250$ | mm | Default |
| How far the corbel sticks out from the column | $l_K$ | $300$ | mm | Default |
| Length of the bearing plate, in the direction of the corbel | $l_P$ | $150$ | mm | Default |
| Length of the bars in the column | $l_S$ | $350$ | mm | Default |
| Bars of the tie | $n$ | $4$ |  | Default |
| Degree of compliance Pressure at the bearing plate – GZT | $\alpha_{N,\text{GZT}}$ | $1.92$ |  | calculated |
| Degree of compliance Inclined strut – GZT | $\alpha_{D,\text{GZT}}$ | $1.85$ |  | calculated |
| Degree of compliance Tie – GZT | $\alpha_{T,\text{GZT}}$ | $1.37$ |  | calculated |
| Degree of compliance Anchorage of the tie – GZT | $\alpha_{l,\text{GZT}}$ | $1.24$ |  | calculated |
| Width of the concrete under the column, in the direction of the flanges | $B$ | $1200$ | mm | Default |
| Depth of the concrete under the column | $H$ | $500$ | mm | Default |
| Length of the concrete under the column, in the direction of the web | $L$ | $1200$ | mm | Default |
| Throat thickness of the fillet weld all around the column | $a$ | $6$ | mm | Default |
| Width of the base plate, in the direction of the flanges | $b_p$ | $300$ | mm | Default |
| Compressive strength of the mortar, characteristic | $f_{ck,m}$ | $50$ | N/mm² | Default |
| Tensile strength of the weld metal | $f_{uE}$ | $510$ | N/mm² | Default |
| Length of the base plate, in the direction of the web | $h_p$ | $300$ | mm | Default |
| Friction coefficient between base plate and mortar | $\mu$ | $0.2$ |  | Default |
| Degree of compliance Compression under the base plate – GZT | $\alpha_{N,\text{GZT}}$ | $1.39$ |  | calculated |
| Degree of compliance Fillet welds at the base – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.52$ |  | calculated |
| Degree of compliance Shear force at the base – GZT | $\alpha_{V,\text{GZT}}$ | $5.50$ |  | calculated |
| Thickness of the base plate | $t$ | $25$ | mm | Default |
| Thickness of the mortar joint | $t_m$ | $30$ | mm | Default |
| Throat thickness of the fillet weld, on each side of the plate | $a$ | $6$ | mm | Default |
| Edge distance in the plate at top and bottom | $e_1$ | $40$ | mm | Default |
| Edge distance in the plate to its end | $e_2$ | $40$ | mm | Default |
| Edge distance in the web to the end of the girder | $e_T$ | $40$ | mm | Default |
| Tensile strength of the weld metal | $f_{uE}$ | $510$ | N/mm² | Default |
| Gap between the girder and the supporting structural member | $g$ | $10$ | mm | Default |
| Degree of compliance Shearing of the bolts – ULS: Imposed load, L2 at the start | $\alpha_{Fv,\text{GZT: Nutzlast, L2 am Anfang}}$ | $2.00$ |  | calculated |
| Degree of compliance Shearing of the bolts – ULS: Imposed load, L2 at the end | $\alpha_{Fv,\text{GZT: Nutzlast, L2 am Ende}}$ | $2.00$ |  | calculated |
| Degree of compliance Shearing of the bolts – ULS: permanent loads only, L2 at the start | $\alpha_{Fv,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $5.17$ |  | calculated |
| Degree of compliance Shearing of the bolts – ULS: permanent loads only, L2 at the end | $\alpha_{Fv,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $5.17$ |  | calculated |
| Degree of compliance Shearing of the bolts – ULS favourable: Imposed load, L2 at the start | $\alpha_{Fv,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $2.38$ |  | calculated |
| Degree of compliance Shearing of the bolts – ULS favourable: Imposed load, L2 at the end | $\alpha_{Fv,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $2.38$ |  | calculated |
| Degree of compliance Shearing of the bolts – ULS favourable: permanent loads only, L2 at the start | $\alpha_{Fv,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $8.72$ |  | calculated |
| Degree of compliance Shearing of the bolts – ULS favourable: permanent loads only, L2 at the end | $\alpha_{Fv,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $8.72$ |  | calculated |
| Degree of compliance Stress in the plate – ULS: Imposed load, L2 at the start | $\alpha_{sig,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.35$ |  | calculated |
| Degree of compliance Stress in the plate – ULS: Imposed load, L2 at the end | $\alpha_{sig,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.35$ |  | calculated |
| Degree of compliance Stress in the plate – ULS: permanent loads only, L2 at the start | $\alpha_{sig,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $8.65$ |  | calculated |
| Degree of compliance Stress in the plate – ULS: permanent loads only, L2 at the end | $\alpha_{sig,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $8.65$ |  | calculated |
| Degree of compliance Stress in the plate – ULS favourable: Imposed load, L2 at the start | $\alpha_{sig,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $3.98$ |  | calculated |
| Degree of compliance Stress in the plate – ULS favourable: Imposed load, L2 at the end | $\alpha_{sig,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $3.98$ |  | calculated |
| Degree of compliance Stress in the plate – ULS favourable: permanent loads only, L2 at the start | $\alpha_{sig,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $14.60$ |  | calculated |
| Degree of compliance Stress in the plate – ULS favourable: permanent loads only, L2 at the end | $\alpha_{sig,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $14.60$ |  | calculated |
| Degree of compliance Fillet weld – ULS: Imposed load, L2 at the start | $\alpha_{Fw,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.70$ |  | calculated |
| Degree of compliance Fillet weld – ULS: Imposed load, L2 at the end | $\alpha_{Fw,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.70$ |  | calculated |
| Degree of compliance Fillet weld – ULS: permanent loads only, L2 at the start | $\alpha_{Fw,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $9.55$ |  | calculated |
| Degree of compliance Fillet weld – ULS: permanent loads only, L2 at the end | $\alpha_{Fw,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $9.55$ |  | calculated |
| Degree of compliance Fillet weld – ULS favourable: Imposed load, L2 at the start | $\alpha_{Fw,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $4.39$ |  | calculated |
| Degree of compliance Fillet weld – ULS favourable: Imposed load, L2 at the end | $\alpha_{Fw,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $4.39$ |  | calculated |
| Degree of compliance Fillet weld – ULS favourable: permanent loads only, L2 at the start | $\alpha_{Fw,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $16.12$ |  | calculated |
| Degree of compliance Fillet weld – ULS favourable: permanent loads only, L2 at the end | $\alpha_{Fw,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $16.12$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS: Imposed load, L2 at the start | $\alpha_{Fb,\text{GZT: Nutzlast, L2 am Anfang}}$ | $2.04$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS: Imposed load, L2 at the end | $\alpha_{Fb,\text{GZT: Nutzlast, L2 am Ende}}$ | $2.04$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS: permanent loads only, L2 at the start | $\alpha_{Fb,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $5.27$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS: permanent loads only, L2 at the end | $\alpha_{Fb,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $5.27$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS favourable: Imposed load, L2 at the start | $\alpha_{Fb,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $2.42$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS favourable: Imposed load, L2 at the end | $\alpha_{Fb,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $2.42$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS favourable: permanent loads only, L2 at the start | $\alpha_{Fb,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $8.90$ |  | calculated |
| Degree of compliance Bearing at the holes – ULS favourable: permanent loads only, L2 at the end | $\alpha_{Fb,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $8.90$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS: Imposed load, L2 at the start | $\alpha_{net,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.22$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS: Imposed load, L2 at the end | $\alpha_{net,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.22$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS: permanent loads only, L2 at the start | $\alpha_{net,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $8.33$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS: permanent loads only, L2 at the end | $\alpha_{net,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $8.33$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS favourable: Imposed load, L2 at the start | $\alpha_{net,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $3.83$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS favourable: Imposed load, L2 at the end | $\alpha_{net,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $3.83$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS favourable: permanent loads only, L2 at the start | $\alpha_{net,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $14.05$ |  | calculated |
| Degree of compliance Tearing through the holes – ULS favourable: permanent loads only, L2 at the end | $\alpha_{net,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $14.05$ |  | calculated |
| Spacing of the bolts one above the other | $p_1$ | $60$ | mm | Default |
| Bolts one above the other | $n_1$ | $3$ |  | Default |
| Thickness of the fin plate | $t$ | $10$ | mm | Default |
| Throat thickness of the fillet weld, on each side of the plate | $a$ | $4$ | mm | Default |
| Angle between member and weld | $\alpha$ | $45$ | ° | Default |
| Bolts in a row | $n$ | $3$ |  | Default |
| Width of the plate at its end, across the member | $b_K$ | $120$ | mm | Default |
| Edge distance to the end of the member | $e_1$ | $40$ | mm | Default |
| Edge distance in the plate to its end | $e_K$ | $40$ | mm | Default |
| From the system line to the middle of the weld, along the weld | $e_N$ | $0$ | mm | Default |
| Tensile strength of the weld metal | $f_{uE}$ | $510$ | N/mm² | Default |
| From the weld to the end of the member, on the system line | $g$ | $60$ | mm | Default |
| Length of the weld | $l_K$ | $260$ | mm | Default |
| Degree of compliance Shearing of the bolts – GZT | $\alpha_{Fv,\text{GZT}}$ | $1.89$ |  | calculated |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $3.59$ |  | calculated |
| Degree of compliance Fillet weld – GZT | $\alpha_{Fw,\text{GZT}}$ | $3.92$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.96$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $2.16$ |  | calculated |
| Spacing of the bolts along the member | $p_1$ | $60$ | mm | Default |
| Thickness of the gusset plate | $t$ | $10$ | mm | Default |
| From the heel of the angle section to the bolts | $w$ | $45$ | mm | Default |
| Throat thickness of the fillet weld, on each side of the web | $a$ | $4$ | mm | Default |
| Edge distance in the end plate at the top and bottom | $e_1$ | $40$ | mm | Default |
| Edge distance in the end plate to the side | $e_2$ | $40$ | mm | Default |
| Tensile strength of the weld metal | $f_{uE}$ | $510$ | N/mm² | Default |
| Degree of compliance Shearing of the bolts – GZT | $\alpha_{Fv,\text{GZT}}$ | $3.76$ |  | calculated |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $1.85$ |  | calculated |
| Degree of compliance Fillet weld – GZT | $\alpha_{Fw,\text{GZT}}$ | $2.61$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $5.04$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $3.79$ |  | calculated |
| Spacing of the bolts one above the other | $p_1$ | $60$ | mm | Default |
| Bolts one above the other, per side of the web | $n_1$ | $3$ |  | Default |
| Thickness of the end plate | $t$ | $10$ | mm | Default |
| Spacing of the two vertical lines of bolts, across the web | $w$ | $110$ | mm | Default |
| Edge distance in the angle section at the top and bottom | $e_1$ | $40$ | mm | Default |
| Gap between the girder and the supporting structural member | $g$ | $10$ | mm | Default |
| Degree of compliance Shearing of the bolts – GZT | $\alpha_{Fv,\text{GZT}}$ | $2.21$ |  | calculated |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $3.77$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.22$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $2.13$ |  | calculated |
| Spacing of the bolts one above the other | $p_1$ | $60$ | mm | Default |
| Bolts one above the other, in each leg | $n_1$ | $3$ |  | Default |
| From the heel of the angle section to the bolts in the web of the girder | $w_1$ | $55$ | mm | Default |
| From the heel of the angle section to the bolts at the supporting structural member | $w_2$ | $55$ | mm | Default |
| Spacing between them, parallel to the grain | $a_1$ | $115$ | mm | Default |
| Spacing of the rows perpendicular to the grain | $a_2$ | $65$ | mm | Default |
| From the foremost dowels to the end grain | $a_3$ | $115$ | mm | Default |
| Width of the timber | $b$ | $120$ | mm | Default |
| Diameter of the fasteners | $d$ | $16$ | mm | Default |
| Edge distance in the plate to its end | $e_x$ | $40$ | mm | Default |
| Edge distance in the plate at top and bottom | $e_z$ | $40$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Tensile strength of the bolts | $f_{u,k}$ | $400$ | N/mm² | Default |
| Depth of the timber | $h$ | $200$ | mm | Default |
| Degree of compliance Stress in the plate – GZT | $\alpha_{sig,\text{GZT}}$ | $9.80$ |  | calculated |
| Degree of compliance Timber in the connection – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.49$ |  | calculated |
| Degree of compliance Bearing at the holes – GZT | $\alpha_{Fb,\text{GZT}}$ | $15.67$ |  | calculated |
| Degree of compliance Tearing through the holes – GZT | $\alpha_{net,\text{GZT}}$ | $8.15$ |  | calculated |
| Degree of compliance Bolts in the timber – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.05$ |  | calculated |
| Rows one above the other | $n_1$ | $2$ |  | Default |
| One behind the other, parallel to the grain | $n_2$ | $3$ |  | Default |
| Thickness of a plate | $t$ | $8$ | mm | Default |
| From the hinge to the end grain | $u$ | $20$ | mm | Default |
| Spacing between them, parallel to the grain | $a_1$ | $115$ | mm | Default |
| Spacing of the rows perpendicular to the grain | $a_2$ | $65$ | mm | Default |
| From the foremost dowels to the end grain | $a_3$ | $115$ | mm | Default |
| Width of the timber | $b$ | $120$ | mm | Default |
| Diameter of the fasteners | $d$ | $16$ | mm | Default |
| Coefficient for the moisture content of timber | $\eta_w$ | $1$ |  | Default |
| Tensile strength of the bolts | $f_{u,k}$ | $400$ | N/mm² | Default |
| Depth of the timber | $h$ | $200$ | mm | Default |
| Degree of compliance Timber in the connection – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.63$ |  | calculated |
| Degree of compliance Bolts in the timber – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.40$ |  | calculated |
| Rows one above the other | $n_1$ | $2$ |  | Default |
| One behind the other, parallel to the grain | $n_2$ | $3$ |  | Default |
| Thickness of one splice plate | $t_L$ | $80$ | mm | Default |
| From the middle of the splice to the end grain | $u$ | $0$ | mm | Default |
