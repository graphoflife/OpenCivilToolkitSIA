# Beispiel

432 calcoli eseguiti, 573 valori determinati.

## Sviluppo

### Calcestruzzo: C30/37

**Valore caratteristico della resistenza alla compressione cilindrica** *(SIA 262:2025, 3.1.2.2.1, tabella 3)*

$$
f_{ck} = 30\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Coefficiente che tiene conto della riduzione della resistenza** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right] = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{30\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] = 1
$$

**Coefficiente per la durata dell’azione** *(SIA 262:2025, 4.2.1.3)*

$$
\eta_t = 1
$$

**Fattore parziale per il calcestruzzo** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_c = 1.5
$$

**Valore di dimensionamento della resistenza alla compressione del calcestruzzo** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c} = \frac{1 \cdot 1 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Deformazione specifica alla fine del ramo ascendente** *(SIA 262:2025, 4.2.1.4, tabella 8)*

$$
\varepsilon_{c1d} = 2\,\text{‰}
$$

**Deformazione specifica ultima del calcestruzzo** *(SIA 262:2025, 4.2.1.4, tabella 8)*

$$
\varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Coefficiente del modulo di elasticità secondo l’aggregato** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
k_E = 10000
$$

**Valore medio della resistenza alla compressione cilindrica** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 30\,\mathrm{N}/\mathrm{mm}^{2} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 38\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valore medio del modulo di elasticità** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} = 10000 \cdot \sqrt[3]{38} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{cm}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valore di dimensionamento della tensione tangenziale limite** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} = \frac{0.3 \cdot \sqrt{30}}{1.5} = 1.1\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valore medio della resistenza alla trazione** *(SIA 262:2025, 3.1.2.2.4, tabella 3)*

$$
f_{ctm} = 2.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Fattore parziale per il modulo di elasticità, elementi compressi con effetti del secondo ordine** *(SIA 262:2025, 4.2.1.17)*

$$
\gamma_{cE} = 1.2
$$

**Valore di dimensionamento del modulo di elasticità** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}} = \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{1.2} = 28016\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Massa volumica del calcestruzzo armato**

$$
\rho_{sb} = 2500\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Massa volumica del calcestruzzo, non armato**

$$
\rho_c = 2400\,\mathrm{kg}/\mathrm{m}^{3}
$$

### Acciaio d’armatura: B500B

**Modulo di elasticità dell’acciaio d’armatura** *(SIA 262:2025, 3.2.2.4)*

$$
E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valore caratteristico del limite di snervamento** *(SIA 262:2025, 3.2.2.2, tabella 5)*

$$
f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Fattore parziale per l’acciaio d’armatura** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_s = 1.15
$$

**Valore di dimensionamento del limite di snervamento** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valore caratteristico del limite di snervamento a compressione** *(SIA 262:2025, 4.2.2.2, figura 16)*

$$
f_{yk}^{-} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valore di dimensionamento del limite di snervamento a compressione** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valore di dimensionamento della deformazione specifica sotto carico massimo** *(SIA 262:2025, 4.2.2.1, tabella 9)*

$$
\varepsilon_{ud} = 4.5\,\%
$$

### Acciaio da costruzione: S355

**Modulo di elasticità dell’acciaio da costruzione** *(SIA 263:2013, 3.2.2.1)*

$$
E_a = 210000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Massa volumica dell’acciaio da costruzione** *(SIA 263:2013, 3.2.2.1)*

$$
\rho_a = 7850\,\mathrm{kg}/\mathrm{m}^{3}
$$

### Liquido: Acqua

**Massa volumica del liquido**

$$
\rho_{fl} = 1000\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Accelerazione di gravità**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Carico volumico del liquido**

$$
\gamma_{fl} = \rho_{fl} \cdot g = 1000\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### Terreno: Riporto

**Carico volumico sopra l’acqua sotterranea, umido** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{\text{Auffüllung}} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico sotto l’acqua sotterranea, saturo** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{g,\text{Auffüllung}} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno, caratteristico** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Auffüllung}} = 30{}^{\circ}
$$

**Coesione, caratteristica** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Auffüllung}} = 0\,\mathrm{kPa}
$$

**Modulo di rigidezza, caratteristico** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Auffüllung}} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Terreno: Ghiaia sabbiosa

**Angolo di attrito interno, caratteristico** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Kies, sandig}} = 32{}^{\circ}
$$

**Coesione, caratteristica** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Kies, sandig}} = 0\,\mathrm{kPa}
$$

**Carico volumico sopra l’acqua sotterranea, umido** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{\text{Kies, sandig}} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico sotto l’acqua sotterranea, saturo** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{g,\text{Kies, sandig}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Modulo di compressibilità, primo carico** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Modulo di compressibilità, ricarico** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Kies, sandig}} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Modulo di rigidezza, caratteristico** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Terreno: Limo argilloso

**Modulo di compressibilità, primo carico** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Silt, tonig}} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Modulo di compressibilità, ricarico** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Silt, tonig}} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Terreno: Morena

**Modulo di compressibilità, primo carico** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Moräne}} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Modulo di compressibilità, ricarico** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Moräne}} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Carico volumico sopra l’acqua sotterranea, umido** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{\text{Moräne}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico sotto l’acqua sotterranea, saturo** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{g,\text{Moräne}} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno, caratteristico** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Moräne}} = 36{}^{\circ}
$$

**Coesione, caratteristica** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Moräne}} = 5\,\mathrm{kPa}
$$

**Modulo di rigidezza, caratteristico** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Moräne}} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Analisi della piastra: Decke über EG

**Spessore della piastra**

$$
h = 300\,\mathrm{mm}
$$

**Larghezza considerata (x)**

$$
b = 1000\,\mathrm{mm}
$$

**Larghezza considerata (y)**

$$
b_y = 1000\,\mathrm{mm}
$$

**Copriferro inferiore** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, tabella 18)*

$$
c_{nom,u} = 35\,\mathrm{mm}
$$

**Copriferro superiore** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, tabella 18)*

$$
c_{nom,o} = 35\,\mathrm{mm}
$$

**Area di armatura sulla larghezza b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Quantità di armatura per metro cubo di calcestruzzo**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h} = \frac{4712\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{1000\,\mathrm{mm} \cdot 300\,\mathrm{mm}} = 123\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Altezza dei distanziatori**

$$
\begin{aligned}
  h_{Dist} &= \text{Lembo superiore dello strato di armatura inferiore interno} - \text{Lembo inferiore dello strato di armatura superiore interno} \\
  &= 235\,\mathrm{mm} - 59\,\mathrm{mm} \\
  &= 176\,\mathrm{mm}
\end{aligned}
$$

**Distanze dal bordo, profondità dal lembo superiore e aree di armatura**

| Armatura | Direzione | Acciaio | $\varnothing\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ | Distanza dal bordo [mm] | $z\ [\mathrm{mm}]$ | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| strato 1 Armatura di base | y | B500B | $12$ | $150$ | $41$ | $259$ | $754$ |
| strato 2 Armatura di base | x | B500B | $18$ | $150$ | $56$ | $244$ | $1696$ |
| strato 2 Armatura aggiuntiva | x | B500B | $12$ | $150$ | $59$ | $241$ | $754$ |
| strato 3 Armatura di base | x | B500B | $12$ | $150$ | $53$ | $53$ | $754$ |
| strato 4 Armatura di base | y | B500B | $12$ | $150$ | $41$ | $41$ | $754$ |

### Curva di interazione dal calcolo manuale – direzione x

**Opzioni di calcolo**

$$
\text{Valori di dimensionamento}\ f_{cd},\ f_{yd} \qquad \text{Calcolo manuale}
$$

**Baricentro dello strato riunito – strato 2 Armatura di base + strato 2 Armatura aggiuntiva**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Area di armatura dello strato riunito**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Armatura raggruppata**

| Lato | $A_s\ [\mathrm{mm}^2]$ | $z\ [\mathrm{mm}]$ | $f_{yd}\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: |
| strato 2 Armatura di base + strato 2 Armatura aggiuntiva | $2450$ | $243.1$ | $435$ |
| strato 3 Armatura di base | $754$ | $53.0$ | $435$ |

#### Forza di compressione massima

**Compressione uniforme, senza armatura** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd} = -1000\,\mathrm{mm} \cdot 300\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = -6000\,\mathrm{kN}
$$

**Momento associato**

$$
M_{Rd}(N_{Rd}^{-}) = 0\,\mathrm{kNm}
$$

#### Forza di trazione massima

**Entrambi gli strati snervano a trazione** *(SIA 262:2025, 4.2.2.2, figura 16)*

$$
\begin{aligned}
  N_{Rd}^{+} &= A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd} \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 1393.2\,\mathrm{kN}
\end{aligned}
$$

**Forze per braccio di leva rispetto a metà altezza**

$$
\begin{aligned}
  M_{Rd}(N_{Rd}^{+}) &= A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(53\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) \\
  &= 67.4\,\mathrm{kNm}
\end{aligned}
$$

#### Momento positivo (trazione in basso)

**Altezza statica dello strato inferiore, dal bordo superiore compresso**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Altezza della zona compressa dall’equilibrio delle forze** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 62.7\,\mathrm{mm}
$$

**Momento resistente a flessione pura**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{+} &= A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \frac{0.85 \cdot 62.7\,\mathrm{mm}}{2}\right) \\
  &= 230.6\,\mathrm{kNm}
\end{aligned}
$$

**Asse neutro a metà altezza**

$$
x^{+} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Deformazione specifica dell’armatura tesa** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, tabella 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}} = \left(243.1\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.17\,\text{‰}
$$

**Tensione nell’acciaio, al massimo il limite di snervamento** *(SIA 262:2025, 4.2.2.2, figura 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.17\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 434\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equilibrio delle forze**

$$
\begin{aligned}
  N_{Rd}^{+} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -1485.6\,\mathrm{kN}
\end{aligned}
$$

**Equilibrio dei momenti attorno a metà altezza**

$$
\begin{aligned}
  M_{Rd}^{+} &= \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right] \\
  &= \left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= 319\,\mathrm{kNm}
\end{aligned}
$$

#### Momento negativo (trazione in alto)

**Altezza statica dello strato superiore, dal bordo inferiore compresso**

$$
d_{3,x} = h - z_{3,x} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Altezza della zona compressa dall’equilibrio delle forze** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x^{-} = \frac{A_{s,3,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 19.3\,\mathrm{mm}
$$

**Momento resistente a flessione pura**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{-} &= -A_{s,3,x} \cdot f_{yd} \cdot \left(d_{3,x} - \frac{0.85 \cdot x^{-}}{2}\right) \\
  &= -754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \frac{0.85 \cdot 19.3\,\mathrm{mm}}{2}\right) \\
  &= -78.3\,\mathrm{kNm}
\end{aligned}
$$

**Asse neutro a metà altezza**

$$
x^{-} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Deformazione specifica dell’armatura tesa** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, tabella 8)*

$$
\varepsilon_s^{-} = \left(d_{3,x} - x^{-}\right) \cdot \frac{\varepsilon_{c2d}}{x^{-}} = \left(247\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.26\,\text{‰}
$$

**Tensione nell’acciaio, al massimo il limite di snervamento** *(SIA 262:2025, 4.2.2.2, figura 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{-};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.26\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 435\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Equilibrio delle forze**

$$
\begin{aligned}
  N_{Rd}^{-} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{-} + A_{s,3,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -2222.2\,\mathrm{kN}
\end{aligned}
$$

**Equilibrio dei momenti attorno a metà altezza**

$$
\begin{aligned}
  M_{Rd}^{-} &= -\left[f_{cd} \cdot b \cdot 0.85 \cdot x^{-} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{-}}{2}\right) + A_{s,3,x} \cdot \sigma_{sd} \cdot \left(d_{3,x} - \tfrac{h}{2}\right)\right] \\
  &= -\left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= -251.7\,\mathrm{kNm}
\end{aligned}
$$

**Vertici della curva di interazione dal calcolo manuale**

| Vertice | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{-}$ | $-6000.0$ | $0.0$ |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |
| $N_{Rd}^{+}$ | $1393.2$ | $67.4$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $0.0$ | $-78.3$ |
| $M_{Rd}(x=\tfrac{h}{2})^{-}$ | $-2222.2$ | $-251.7$ |

#### Verifica – Feld

**Azione**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Resistenza con N\_Ed = 0.0 kN – un vertice si trova esattamente lì**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Grado di conformità**

$$
\alpha_{eff,x,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{230.6\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.31 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Verifica – Feld mit Druck

**Azione**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = -300\,\mathrm{kN}
$$

**Resistenza con N\_Ed fissato = -300.0 kN**

$$
\begin{aligned}
  M_{Rd} &= M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right) \\
  &= 319\,\mathrm{kNm} + \frac{-300\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)}{0\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)} \cdot \left(230.6\,\mathrm{kNm} - 319\,\mathrm{kNm}\right) \\
  &= 248.5\,\mathrm{kNm}
\end{aligned}
$$

**Punti di interpolazione**

| Punto | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |

**Grado di conformità**

$$
\alpha_{eff,x,\text{Feld mit Druck}} = \frac{M_{Rd}}{M_{Ed}} = \frac{248.5\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.48 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Verifica – Stütze

**Azione**

$$
M_{Ed} = -50\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Resistenza con N\_Ed = 0.0 kN – un vertice si trova esattamente lì**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Grado di conformità**

$$
\alpha_{eff,x,\text{Stütze}} = \frac{M_{Rd}}{M_{Ed}} = \frac{-78.3\,\mathrm{kNm}}{-50\,\mathrm{kNm}} = 1.57 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Fattore di amplificazione della freccia

**Fattore di amplificazione, stato fessurato – generale** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Coefficiente di viscosità** *(SIA 262:2025, 3.1.2.6)*

$$
\varphi = 2
$$

**Fattore di amplificazione, stato non fessurato** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi = 1 + 2 = 3
$$

**Armatura dello strato**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Baricentro comune dello strato**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Altezza statica dello strato inferiore, dal bordo superiore compresso**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Percentuale di armatura in basso** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.01008
$$

**Altezza statica dello strato superiore, dal bordo inferiore compresso**

$$
d_{3,x,g} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Percentuale di armatura in alto** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{o} = \frac{A_{s,3,x,g}}{b \cdot d_{3,x,g}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00305
$$

**Percentuale di armatura del lato opposto, trazione in basso** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.0031
$$

**Fattore di amplificazione, stato fessurato, trazione in basso** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II} &= \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.0031}{10 \cdot 0.01008^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{243.1\,\mathrm{mm}}\right)^{3} \\
  &= 4.18
\end{aligned}
$$

**Fattore di amplificazione, trazione in basso** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right) = \max\left(3;\ 4.18\right) = 4.18
$$

**Percentuale di armatura del lato opposto, trazione in alto** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{o} = \frac{A_{s,2,x}}{b \cdot d_{3,x,g}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00992
$$

**Fattore di amplificazione, stato fessurato, trazione in alto** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II}' &= \frac{1 - 20 \cdot \rho'_{o}}{10 \cdot \rho_{o}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{3,x,g}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.00992}{10 \cdot 0.00305^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{247\,\mathrm{mm}}\right)^{3} \\
  &= 7.86
\end{aligned}
$$

**Fattore di amplificazione, trazione in alto** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w' = \max\left(\omega_{I};\ \omega_{II}'\right) = \max\left(3;\ 7.86\right) = 7.86
$$

### Deformazione

> **Ipotesi:** w è determinato con la rigidezza E\_cm, quindi con γ\_cE = 1.0 (SIA 262:2025, 4.2.1.16). Valore limite w\_max = L/350 secondo SIA 260:2013, allegato A, tabella 3: sotto carico frequente, per la funzionalità e il comfort. La tabella intende lì solo una parte della freccia, quanto si aggiunge dopo la posa o quanto provocano i carichi variabili; si limita quella totale, compresa la viscosità, il che è a favore della sicurezza. Quale criterio valga lo stabilisce il progetto (SIA 262:2025, 4.4.3.2.1).

#### Deformazione – Feld

**Freccia efficace, trazione in basso** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w = 4.18 \cdot 3.5\,\mathrm{mm} = 14.6\,\mathrm{mm}
$$

**Valore limite della freccia** *(SIA 260:2013, allegato A, tabella 3)*

$$
w_{max} = \frac{L}{350} = \frac{6\,\mathrm{m}}{350} = 17.1\,\mathrm{mm}
$$

**Freccia rispetto al valore limite**

$$
w_{eff} = 14.6\,\mathrm{mm} \quad \le \quad w_{max} = 17.1\,\mathrm{mm}
$$

**Grado di conformità**

$$
\alpha_{eff,w,\text{Feld}} = \frac{w_{max}}{w_{eff}} = \frac{17.1\,\mathrm{mm}}{14.6\,\mathrm{mm}} = 1.17 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Regole costruttive

> **Ipotesi:** Armatura di base e armatura aggiuntiva si alternano: ogni barra della fila più distanziata sta a metà tra due barre di quella più fitta – per impostazione, non verificato nella norma.

#### Interasse dell’armatura principale

**Interasse massimo dell’armatura principale** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right) = \min\left(1.2 \cdot 300\,\mathrm{mm};\ 300\ \mathrm{mm}\right) = 300\,\mathrm{mm}
$$

**Interasse massimo – strato 2**

$$
s_{2,x} = \frac{s_{2,x,g}}{2} = \frac{150\,\mathrm{mm}}{2} = 75\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Grado di conformità**

$$
\alpha_{eff,KR,s,2} = \frac{s_{max}}{s_{2,x}} = \frac{300\,\mathrm{mm}}{75\,\mathrm{mm}} = 4.00 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Interasse – strato 3**

$$
s_{3,x,g} = 150\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Grado di conformità**

$$
\alpha_{eff,KR,s,3} = \frac{s_{max}}{s_{3,x,g}} = \frac{300\,\mathrm{mm}}{150\,\mathrm{mm}} = 2.00 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Distanza libera

**Distanza libera – strato 1**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Distanza libera minima – strato 1** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,1,y} &= \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{1,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Grado di conformità**

$$
\alpha_{eff,KR,a,1} = \frac{a_{1,y}}{a_{min,1,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Distanza libera – strato 2**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2} = \frac{150\,\mathrm{mm}}{2} - \frac{18\,\mathrm{mm} + 12\,\mathrm{mm}}{2} = 60\,\mathrm{mm}
$$

**Distanza libera minima – strato 2** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,2,x} &= \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 18\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{2,x} = 60\,\mathrm{mm}
\end{aligned}
$$

**Grado di conformità**

$$
\alpha_{eff,KR,a,2} = \frac{a_{2,x}}{a_{min,2,x}} = \frac{60\,\mathrm{mm}}{32\,\mathrm{mm}} = 1.88 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Distanza libera – strato 3**

$$
a_{3,x} = s_{3,x,g} - \varnothing_{3,x,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Distanza libera minima – strato 3** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,3,x} &= \max\left(D_{max};\ \varnothing_{3,x,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{3,x} = 138\,\mathrm{mm}
\end{aligned}
$$

**Grado di conformità**

$$
\alpha_{eff,KR,a,3} = \frac{a_{3,x}}{a_{min,3,x}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Distanza libera – strato 4**

$$
a_{4,y} = s_{4,y,g} - \varnothing_{4,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Distanza libera minima – strato 4** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,4,y} &= \max\left(D_{max};\ \varnothing_{4,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{4,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Grado di conformità**

$$
\alpha_{eff,KR,a,4} = \frac{a_{4,y}}{a_{min,4,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: Distanza libera strato 2 (il grado di conformità minimo).

### Indicatori

I vertici figurano più sopra, nel calcolo manuale della curva di interazione con i valori di dimensionamento.

#### Flessione e sforzo normale

**Momento resistente con N\_Ed = 0, trazione in basso**

$$
M_{Rd}^{+}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione in basso**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}} = \frac{62.7\,\mathrm{mm}}{243.1\,\mathrm{mm}} = 0.258
$$

**Momento resistente con N\_Ed = 0, trazione in alto**

$$
M_{Rd}^{-}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione in alto**

$$
\left(x/d\right)^{-} = \frac{x^{-}}{d_{3,x}} = \frac{19.3\,\mathrm{mm}}{247\,\mathrm{mm}} = 0.078
$$

**Resistenza a trazione con M\_Ed = 0**

$$
\begin{aligned}
  N_{Rd}^{+}(M_{Ed} = 0) &= N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right) \\
  &= 1393.2\,\mathrm{kN} + \frac{0\,\mathrm{kNm} - 67.4\,\mathrm{kNm}}{-78.3\,\mathrm{kNm} - 67.4\,\mathrm{kNm}} \cdot \left(0\,\mathrm{kN} - 1393.2\,\mathrm{kN}\right) \\
  &= 748.8\,\mathrm{kN}
\end{aligned}
$$

**Punti di interpolazione**

| Punto | $M\ [\mathrm{kNm}]$ | $N\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{+}$ | $67.4$ | $1393.2$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $-78.3$ | $0.0$ |

**Resistenza a compressione con M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-} = -6000\,\mathrm{kN}
$$

#### Resistenza al taglio senza staffe con N\_Ed = 0

**Coefficiente dell’aggregato** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

**Baricentro dell’armatura tesa, trazione in basso**

$$
\begin{aligned}
  z_s^{+} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Altezza statica dello strato inferiore, dal bordo superiore compresso**

$$
d^{+} = z_s^{+} = 243.1\,\mathrm{mm}
$$

**Altezza efficace (inserto non determinante)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+} = 243.1\,\mathrm{mm}
$$

**Trazione in basso, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} = 266.3\,\mathrm{kN}/\mathrm{m}
$$

**Trazione in basso, M\_Ed = M\_Rd: deformazione specifica all’inizio dello snervamento** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Coefficiente per la resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 243.1 \cdot 1.2} = 0.612 \quad \left(d^{+}\ \text{in}\ \mathrm{mm}\right)
$$

**Trazione in basso, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) &= k_d^{+} \cdot \tau_{cd} \cdot d_v^{+} \\
  &= 0.612 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Altezza statica dello strato superiore, dal bordo inferiore compresso**

$$
d^{-} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Altezza efficace (inserto non determinante)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{-} = d^{-} = 247\,\mathrm{mm}
$$

**Trazione in alto, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{-}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{-} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} = 270.6\,\mathrm{kN}/\mathrm{m}
$$

**Trazione in alto, M\_Ed = M\_Rd: deformazione specifica all’inizio dello snervamento** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{-} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Coefficiente per la resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{-} = \frac{1}{1 + \varepsilon_v^{-} \cdot d^{-} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 247 \cdot 1.2} = 0.6081 \quad \left(d^{-}\ \text{in}\ \mathrm{mm}\right)
$$

**Trazione in alto, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-}) &= k_d^{-} \cdot \tau_{cd} \cdot d_v^{-} \\
  &= 0.6081 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} \\
  &= 164.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Resistenza al taglio senza staffe con M\_Ed = 0, la minore dei due lati** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
\begin{aligned}
  V_{Rd,max} &= \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right] \\
  &= \min\left[266.3\,\mathrm{kN}/\mathrm{m};\ 270.6\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 266.3\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Resistenza al taglio senza staffe con M\_Ed = M\_Rd, la minore dei due lati** *(SIA 262:2025, 4.3.3.2.1, (35), (36); 4.3.3.2.2, (38))*

$$
\begin{aligned}
  V_{Rd,min} &= \min\left[V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+});\ V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-})\right] \\
  &= \min\left[162.9\,\mathrm{kN}/\mathrm{m};\ 164.5\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

### Analisi della sezione: Unterzug

**Area e baricentro di un poligono (teorema di Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Momenti d’inerzia di un poligono, rispetto al baricentro**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Poligoni della sezione**

| Poligono | Materiale | giace in | Angoli | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Poligono 1 | C30/37 | – | $4$ | $180000$ | $150.0$ | $300.0$ |

**Area della sezione lorda**

$$
A = 180000\,\mathrm{mm}^{2}
$$

**Baricentro, y**

$$
y_S = 150\,\mathrm{mm}
$$

**Baricentro, z**

$$
z_S = 300\,\mathrm{mm}
$$

**Momento d’inerzia attorno a y**

$$
I_y = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Momento d’inerzia attorno a z**

$$
I_z = 1350\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Prodotto d’inerzia**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Interasse di una linea di barre: intervalli uguali, arrotondati alla lunghezza**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Armatura**

| Elemento | $\text{Posizione}\ [\mathrm{mm}]$ | Armatura | Acciaio | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Linea 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $4 \varnothing 20\ @\ 66.7$ | B500B | $1257$ |
| Linea 2 | $(50;\ 550) \rightarrow (250;\ 550)$ | $2 \varnothing 12\ @\ 200.0$ | B500B | $226$ |

**Area d’acciaio dell’armatura**

$$
A_{s,tot} = 1483\,\mathrm{mm}^{2}
$$

**Area delle staffe per lunghezza di parete di taglio (n bracci)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

**Pareti di taglio**

| Parete | $\text{Asse}\ [\mathrm{mm}]$ | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | Staffe | $A_{sw}/s\ [\mathrm{mm}^2/\mathrm{m}]$ |
| :--- | :--- | ---: | ---: | :--- | ---: |
| Parete 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Parete 2 | $(250;\ 50) \rightarrow (250;\ 550)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Parete 3 | $(250;\ 550) \rightarrow (50;\ 550)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Parete 4 | $(50;\ 550) \rightarrow (50;\ 50)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |

**Forza di taglio tramite le molle delle pareti**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsione nelle celle (Bredt, pluricellulare)** *(SIA 262:2025, 4.3.5.2, (55), figura 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Forza di una parete: il suo flusso di taglio sulla sua lunghezza** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Resistenza di una parete (travatura reticolare, la sua lunghezza l come braccio di leva)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Campo di compressione**

| Limite | Valore |
| :--- | ---: |
| $\alpha_{min}$ | $30{}^{\circ}$ |
| $\alpha_{max}$ | $45{}^{\circ}$ |
| $k_c$ | $0.55$ |

**Pareti di taglio e la loro rigidezza**

| Parete | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | $k = b_w l\ [\mathrm{mm}^2]$ | $A_{sw}/s\ [\mathrm{mm^2/m}]$ | Cella |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Parete 1 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Parete 2 | $500$ | $100$ | $50000$ | $524$ | 1 |
| Parete 3 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Parete 4 | $500$ | $100$ | $50000$ | $524$ | 1 |

#### Feld

**Azione**

| Azione | Valore |  |
| :--- | ---: | :--- |
| V\_y,Ed | $0.0$ | kN |
| V\_z,Ed | $150.0$ | kN |
| T\_Ed | $15.0$ | kNm |

**Scostamento: momento delle componenti della forza di taglio attorno al baricentro**

$$
\Delta T = \sum_i V_i \cdot r_i = 0\,\mathrm{kNm}
$$

**Ciò che portano le celle**

$$
T_{Zellen} = T_{Ed} - \Delta T = 15\,\mathrm{kNm} - 0\,\mathrm{kNm} = 15\,\mathrm{kNm}
$$

**Flusso di taglio circolatorio delle celle (Bredt)**

| Cella | $A_k\ [\mathrm{mm}^2]$ | $q_k\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: |
| Cella 1 | $100000$ | $75.0$ |

**Per ogni parete: forza della molla, forza totale, resistenza**

| Parete | $V_i\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd,s}\ [\mathrm{kN}]$ | $V_{Rd,c}\ [\mathrm{kN}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $\alpha_{eff}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Parete 1 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Parete 2 | $75.0$ | $112.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $1.75$ |
| Parete 3 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Parete 4 | $-75.0$ | $37.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $5.26$ |

Determinante: Parete 2.

**Grado di conformità**

$$
\alpha_{eff,V,\text{Feld}} = \frac{V_{Rd}}{V_{Ed}} = \frac{197.2\,\mathrm{kN}}{112.5\,\mathrm{kN}} = 1.75 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Forza di trazione longitudinale dovuta al campo di compressione delle pareti, per parete nella sua mezzeria**

| Forza di trazione longitudinale | Valore |  |
| :--- | ---: | :--- |
| $\Delta N = \sum \vert q\vert \, l \cot\alpha$ | $311.8$ | kN |
| $\Delta M_y = -\sum \Delta N_i (z_i - z_S)$ | $0.0$ | kNm |
| $\Delta M_z = -\sum \Delta N_i (y_i - y_S)$ | $-13.0$ | kNm |

Per ogni parete ΔN\_i = \|q\|·l·cot α, metà in ogni corrente (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4).

**Distribuzione piana delle deformazioni specifiche e forze interne** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Grado di conformità con sforzo normale fisso e direzione fissa**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Legame costitutivo C30/37, Valori di dimensionamento: coefficiente della parabola** *(SIA 262:2025, 4.2.1.6, (27); limite inferiore 1 per impostazione)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Legame costitutivo C30/37, Valori di dimensionamento: Calcestruzzo, parabola-rettangolo** *(SIA 262:2025, 4.2.1.5, figura 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{oltre la deformazione specifica ultima a compressione}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{trazione, fessurato}) \end{cases}
$$

**Legame costitutivo C30/37, Valori di dimensionamento: Valori del calcestruzzo**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Legame costitutivo B500B, Valori di dimensionamento: Acciaio, bilineare** *(SIA 262:2025, 4.2.2.2, figura 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{oltre l’allungamento a rottura}) \end{cases}
$$

**Legame costitutivo B500B, Valori di dimensionamento: Valori dell’acciaio**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Sforzo normale puro**

| Limite | Valore |
| :--- | ---: |
| trazione pura, uniforme | $N_{Rd}^{+} = 644.7\,\mathrm{kN}$ |
| compressione pura, uniforme | $N_{Rd}^{-} = -4163.5\,\mathrm{kN}$ |

#### Feld

**Azione**

| Azione | Valore |  |
| :--- | ---: | :--- |
| N\_Ed | $0.0$ | kN |
| M\_y,Ed | $150.0$ | kNm |
| M\_z,Ed | $0.0$ | kNm |
| ΔN dovuto alla forza di taglio e alla torsione | $311.8$ | kN |
| ΔM\_y | $0.0$ | kNm |
| ΔM\_z | $-13.0$ | kNm |
| N (verificato) | $311.8$ | kN |
| M\_y (verificato) | $150.0$ | kNm |
| M\_z (verificato) | $-13.0$ | kNm |

Stato di rottura: direzione di trazione n = (0.282; -0.959), -73.6° rispetto all’asse y. L’asse neutro è perpendicolare alla direzione di trazione, 239.0 mm sul lato compresso del baricentro.

**Distribuzione piana delle deformazioni specifiche**

| $\varepsilon_0\ [\text{‰}]$ | $\kappa\ [\mathrm{1/m}]$ |
| ---: | ---: |
| $9.183$ | $0.03841$ |

**Forze allo stato di rottura – calcestruzzo come risultante, armatura per elemento**

| Parte | $F\ [\mathrm{kN}]$ | $y\ [\mathrm{mm}]$ | $z\ [\mathrm{mm}]$ | $\varepsilon\ [\text{‰}]$ | $\sigma\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| C30/37 | $-235.3$ | $96.2$ | $571.6$ | – | – |
| Linea 1 | $546.4$ | $150.0$ | $50.0$ | $17.31 \ldots 19.48$ | $435$ |
| Linea 2 | $0.7$ | $7006.6$ | $550.0$ | $-1.12 \ldots 1.05$ | $-223 \ldots 211$ |

**Controllo: sforzo normale**

$$
N_{Rd} = \sum F_i = 311.8\,\mathrm{kN}
$$

**Controllo: momento attorno a y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S) = 200.3\,\mathrm{kNm}
$$

**Controllo: momento attorno a z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S) = -17.3\,\mathrm{kNm}
$$

**Resistenza nella direzione dell’azione**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(200.3\,\mathrm{kNm}\right)^{2} + \left(-17.3\,\mathrm{kNm}\right)^{2}} = 201.1\,\mathrm{kNm}
$$

**Grado di conformità**

$$
\alpha_{eff,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{201.1\,\mathrm{kNm}}{150.6\,\mathrm{kNm}} = 1.34 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Indicatori

**Quantità di armatura per metro cubo di calcestruzzo, senza staffe**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{1483\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{180000\,\mathrm{mm}^{2}} = 65\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Flessione e sforzo normale

**Momento resistente con N\_Ed = 0, trazione in basso**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 277.7\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione in basso**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{91.9\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.167
$$

**Momento resistente con N\_Ed = 0, trazione in alto**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -56.2\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione in alto**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{43.6\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.079
$$

**Momento resistente con N\_Ed = 0, trazione a sinistra**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 70.4\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione a sinistra**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Momento resistente con N\_Ed = 0, trazione a destra**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -70.4\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione a destra**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Trazione pura, deformazione specifica uniforme**

$$
N_{Rd}^{+} = 644.7\,\mathrm{kN}
$$

**Compressione pura, deformazione specifica uniforme**

$$
N_{Rd}^{-} = -4163.5\,\mathrm{kN}
$$

#### Forza di taglio e torsione delle pareti di taglio

**Resistenza al taglio in z: per parete**

| Parete | $V_1\ [\mathrm{kN}\ \text{per}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Parete 1 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Parete 2 | $0.500$ | $30$ | $197.2$ | $394.3$ |
| Parete 3 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Parete 4 | $0.500$ | $30$ | $197.2$ | $394.3$ |

**Resistenza al taglio in z, da solo – determinante Parete 2** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{z,Rd} = 394.3\,\mathrm{kN}
$$

**Resistenza al taglio in y: per parete**

| Parete | $V_1\ [\mathrm{kN}\ \text{per}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Parete 1 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Parete 2 | $0.000$ | $30$ | $197.2$ | $\infty$ |
| Parete 3 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Parete 4 | $0.000$ | $30$ | $197.2$ | $\infty$ |

**Resistenza al taglio in y, da solo – determinante Parete 1** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{y,Rd} = 157.7\,\mathrm{kN}
$$

**Resistenza alla torsione: per parete**

| Parete | $V_1\ [\mathrm{kN}\ \text{per}\ \mathrm{kNm}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Parete 1 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Parete 2 | $2.500$ | $30$ | $197.2$ | $78.9$ |
| Parete 3 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Parete 4 | $2.500$ | $30$ | $197.2$ | $78.9$ |

**Resistenza alla torsione, da solo – determinante Parete 1** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5; 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
T_{Rd} = 78.9\,\mathrm{kNm}
$$

### Analisi della sezione: Kern aus vier Wänden

**Area e baricentro di un poligono (teorema di Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Momenti d’inerzia di un poligono, rispetto al baricentro**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Poligoni della sezione**

| Poligono | Materiale | giace in | Angoli | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Poligono 1 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $125.0$ |
| Poligono 2 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $9875.0$ |
| Poligono 3 | C30/37 | – | $4$ | $1250000$ | $125.0$ | $5000.0$ |
| Poligono 4 | C30/37 | – | $4$ | $1250000$ | $11875.0$ | $5000.0$ |

**Area della sezione lorda**

$$
A = 5000000\,\mathrm{mm}^{2}
$$

**Baricentro, y**

$$
y_S = 6000\,\mathrm{mm}
$$

**Baricentro, z**

$$
z_S = 5000\,\mathrm{mm}
$$

**Momento d’inerzia attorno a y**

$$
I_y = 64635416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Momento d’inerzia attorno a z**

$$
I_z = 91510416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Prodotto d’inerzia**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Interasse di una linea di barre: intervalli uguali, arrotondati alla lunghezza**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Armatura**

| Elemento | $\text{Posizione}\ [\mathrm{mm}]$ | Armatura | Acciaio | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Linea 1 | $(3550;\ 50) \rightarrow (8450;\ 50)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |
| Linea 2 | $(3550;\ 200) \rightarrow (8450;\ 200)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |
| Linea 3 | $(3550;\ 9800) \rightarrow (8450;\ 9800)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |
| Linea 4 | $(3550;\ 9950) \rightarrow (8450;\ 9950)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |
| Linea 5 | $(50;\ 2550) \rightarrow (50;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |
| Linea 6 | $(200;\ 2550) \rightarrow (200;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |
| Linea 7 | $(11800;\ 2550) \rightarrow (11800;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |
| Linea 8 | $(11950;\ 2550) \rightarrow (11950;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{scelta } 150)$ | B500B | $3845$ |

**Area d’acciaio dell’armatura**

$$
A_{s,tot} = 30762\,\mathrm{mm}^{2}
$$

**Distribuzione piana delle deformazioni specifiche e forze interne** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Grado di conformità con sforzo normale fisso e direzione fissa**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Legame costitutivo C30/37, Valori di dimensionamento: coefficiente della parabola** *(SIA 262:2025, 4.2.1.6, (27); limite inferiore 1 per impostazione)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Legame costitutivo C30/37, Valori di dimensionamento: Calcestruzzo, parabola-rettangolo** *(SIA 262:2025, 4.2.1.5, figura 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{oltre la deformazione specifica ultima a compressione}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{trazione, fessurato}) \end{cases}
$$

**Legame costitutivo C30/37, Valori di dimensionamento: Valori del calcestruzzo**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Legame costitutivo B500B, Valori di dimensionamento: Acciaio, bilineare** *(SIA 262:2025, 4.2.2.2, figura 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{oltre l’allungamento a rottura}) \end{cases}
$$

**Legame costitutivo B500B, Valori di dimensionamento: Valori dell’acciaio**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Sforzo normale puro**

| Limite | Valore |
| :--- | ---: |
| trazione pura, uniforme | $N_{Rd}^{+} = 13375.0\,\mathrm{kN}$ |
| compressione pura, uniforme | $N_{Rd}^{-} = -111689.7\,\mathrm{kN}$ |

### Indicatori

**Quantità di armatura per metro cubo di calcestruzzo, senza staffe**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{30762\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{5000000\,\mathrm{mm}^{2}} = 48\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Flessione e sforzo normale

**Momento resistente con N\_Ed = 0, trazione in basso**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 65766.6\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione in basso**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Momento resistente con N\_Ed = 0, trazione in alto**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -65766.6\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione in alto**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Momento resistente con N\_Ed = 0, trazione a sinistra**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 79089.7\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione a sinistra**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Momento resistente con N\_Ed = 0, trazione a destra**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -79089.7\,\mathrm{kNm}
$$

**Altezza della zona compressa relativa con N\_Ed = 0, trazione a destra**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Trazione pura, deformazione specifica uniforme**

$$
N_{Rd}^{+} = 13375\,\mathrm{kN}
$$

**Compressione pura, deformazione specifica uniforme**

$$
N_{Rd}^{-} = -111689.7\,\mathrm{kN}
$$

### Neve e vento: Capannone con tetto a due falde

**Altitudine del sito** *(SIA 261:2020, allegato D)*

$$
H_M = 600\,\mathrm{m}
$$

**Larghezza dell’edificio lungo il colmo**

$$
b = 30\,\mathrm{m}
$$

**Profondità dell’edificio perpendicolarmente al colmo**

$$
d = 15\,\mathrm{m}
$$

**Altezza dell’edificio fino al punto più alto** *(SIA 261:2020, 6.2.2.3)*

$$
h = 10\,\mathrm{m}
$$

**Pendenza del lato sinistro del tetto** *(SIA 261:2020, 5.2.3, figura 2)*

$$
\alpha_1 = 20{}^{\circ}
$$

**Pendenza del lato destro del tetto** *(SIA 261:2020, 5.2.3, figura 2)*

$$
\alpha_2 = 45{}^{\circ}
$$

**Coefficiente termico** *(SIA 261:2020, 5.2.5)*

$$
C_T = 1
$$

**Fattore dinamico** *(SIA 261:2020, 6.3.5)*

$$
c_d = 1
$$

#### Neve sul terreno

> **Ipotesi:** Il carico da neve agisce verticalmente e vale per m² in pianta, non per m² di superficie del tetto (SIA 261:2020, 5.2.2, eq. (9)). Tutti i valori sono caratteristici, senza fattore di carico.

> **Ipotesi:** Il supplemento all’altitudine è letto sulla carta (SIA 261:2020, allegato D); lo strumento non la conosce e non lo controlla.

**Altitudine di riferimento** *(SIA 261:2020, allegato D)*

$$
h_0 = H_M + \Delta h_0 = 600\,\mathrm{m} + 0\,\mathrm{m} = 600\,\mathrm{m}
$$

**Carico da neve su terreno orizzontale** *(SIA 261:2020, 5.2.6, eq. (10))*

$$
\begin{aligned}
  s_k &= \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= \max\left\{\left[1 + \left(\frac{600}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= 1.58\,\mathrm{kN}/\mathrm{m}^{2} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
\end{aligned}
$$

#### Neve sul tetto

**Coefficiente di esposizione, posizione normale rispetto al vento** *(SIA 261:2020, 5.2.4)*

$$
C_e = 1
$$

**Coefficiente di forma del tetto: Tetto, lato sinistro** *(SIA 261:2020, 5.2.3, figura 2)*

$$
\begin{aligned}
  \mu_{1,1} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 20}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Carico da neve: Tetto, lato sinistro** *(SIA 261:2020, 5.2.2, eq. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k = 0.8 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 1.26\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Coefficiente di forma del tetto: Tetto, lato destro** *(SIA 261:2020, 5.2.3, figura 2)*

$$
\begin{aligned}
  \mu_{1,2} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_2}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 45}{30};\ 0\right);\ 1\right] \\
  &= 0.4 \quad \left(\alpha_2\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Carico da neve: Tetto, lato destro** *(SIA 261:2020, 5.2.2, eq. (9))*

$$
q_{k,2} = \mu_{1,2} \cdot C_e \cdot C_T \cdot s_k = 0.4 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 0.63\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Schemi di carico, q in kN/m²**

| Schema di carico | Tetto, lato sinistro | Tetto, lato destro |
| ---: | ---: | ---: |
| 1, uniforme | $1.26$ | $0.63$ |
| 2, lato sinistro spazzato | $0.63$ | $0.63$ |
| 2, lato destro spazzato | $1.26$ | $0.32$ |

#### Coefficienti di riduzione

**Coefficiente di riduzione, raro** *(SIA 260:2013, tabella 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) = \max\left(1 - \frac{60}{600};\ 0\right) = 0.9 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Coefficiente di riduzione, frequente** *(SIA 260:2013, tabella 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) = \max\left(1 - \frac{250}{600};\ 0\right) = 0.58 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Coefficiente di riduzione, quasi permanente** *(SIA 260:2013, tabella 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) = \max\left(1 - \frac{1000}{600};\ 0\right) = 0 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

#### Non calcolato

> **Nota:** Non sono compresi gli schemi di carico dei tetti a due falde affiancati e dei tetti curvi (SIA 261:2020, figura 3).

#### Pressione dinamica

> **Ipotesi:** Il valore di riferimento della pressione dinamica è letto sulla carta (SIA 261:2020, allegato E); lo strumento non conosce la carta e non controlla il valore.

> **Ipotesi:** La pressione dinamica è calcolata nel punto più alto dell’edificio e resta uguale su tutta l’altezza (SIA 261:2020, 6.2.2.3). Tutti i valori sono caratteristici, senza fattore di carico.

**Coefficiente di profilo della velocità nella categoria di terreno III** *(SIA 261:2020, 6.2.1.2, eq. (12), tabella 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2 = 1.6 \cdot \left[\left(\frac{10\,\mathrm{m}}{450\,\mathrm{m}}\right)^{0.23} + 0.375\right]^2 = 1.003
$$

**Pressione dinamica nel punto più alto** *(SIA 261:2020, 6.2.1.1, eq. (11))*

$$
q_p = c_h \cdot q_{p0} = 1.003 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Coefficienti

L’edificio ha h : b : d = 0.67 : 2.00 : 1. Valgono i coefficienti della tabella 36 per h : b : d = 0.5 : 2 : 1, tetto a due falde 30° (SIA 261:2020, allegato C); tra le tabelle non si interpola.

Il vento da destra è l’immagine speculare di quello da sinistra.

**Coefficienti di pressione, pressione positiva, depressione negativa**

| Superficie | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Parete sinistra | $0.60$ | $0.35$ | $0.30$ | $-0.20$ | $-0.35$ |
| Parete destra | $-0.35$ | $-0.35$ | $-0.35$ | $-0.20$ | $0.60$ |
| Parete di testata, dietro | $-0.30$ | $-0.20$ | $0.30$ | $0.65$ | $-0.30$ |
| Parete di testata, davanti | $-0.30$ | $-0.30$ | $-0.35$ | $-0.25$ | $-0.30$ |
| Tetto, sinistra, dietro | $0.30$ | $0.30$ | $0.20\ /\ -0.20$ | $-0.45$ | $-0.55$ |
| Tetto, sinistra, davanti | $0.30$ | $0.20\ /\ -0.20$ | $-0.15$ | $-0.20$ | $-0.55$ |
| Tetto, destra, dietro | $-0.55$ | $-0.55$ | $-0.80$ | $-0.45$ | $0.30$ |
| Tetto, destra, davanti | $-0.55$ | $-0.55$ | $-0.55$ | $-0.20$ | $0.30$ |
| Striscia del tetto m | $-0.65$ | $-0.85$ | $-1.10$ | $-0.25$ | $-0.65$ |
| Striscia del tetto n | $-0.55$ | $-0.60$ | $-0.95$ | $-1.20$ | $-0.55$ |
| Striscia della parete o | $-0.90$ | $-1.00$ | $-0.65$ | $-0.50$ | $-0.90$ |
| Interno, non ermetico: uguale ovunque | $0.10\ /\ -0.10$ | $-0.15$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ |

#### Pressione del vento sulle superfici

**Per esempio: Parete sinistra, vento 0°, da sinistra** *(SIA 261:2020, 6.2.2.1, eq. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p = 0.6 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.54\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione del vento all’esterno e all’interno, in kN/m²**

| Superficie | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Parete sinistra | $0.54$ | $0.32$ | $0.27$ | $-0.18$ | $-0.32$ |
| Parete destra | $-0.32$ | $-0.32$ | $-0.32$ | $-0.18$ | $0.54$ |
| Parete di testata, dietro | $-0.27$ | $-0.18$ | $0.27$ | $0.59$ | $-0.27$ |
| Parete di testata, davanti | $-0.27$ | $-0.27$ | $-0.32$ | $-0.23$ | $-0.27$ |
| Tetto, sinistra, dietro | $0.27$ | $0.27$ | $0.18\ /\ -0.18$ | $-0.41$ | $-0.50$ |
| Tetto, sinistra, davanti | $0.27$ | $0.18\ /\ -0.18$ | $-0.14$ | $-0.18$ | $-0.50$ |
| Tetto, destra, dietro | $-0.50$ | $-0.50$ | $-0.72$ | $-0.41$ | $0.27$ |
| Tetto, destra, davanti | $-0.50$ | $-0.50$ | $-0.50$ | $-0.18$ | $0.27$ |
| Striscia del tetto m | $-0.59$ | $-0.77$ | $-0.99$ | $-0.23$ | $-0.59$ |
| Striscia del tetto n | $-0.50$ | $-0.54$ | $-0.86$ | $-1.08$ | $-0.50$ |
| Striscia della parete o | $-0.81$ | $-0.90$ | $-0.59$ | $-0.45$ | $-0.81$ |
| Interno | $0.09\ /\ -0.09$ | $-0.14$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ |

**Esterno meno interno, in kN/m²: ciò che la superficie sopporta**

| Superficie | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Parete sinistra | $0.63\ /\ 0.45$ | $0.45$ | $0.36\ /\ 0.18$ | $-0.09\ /\ -0.27$ | $-0.23\ /\ -0.41$ |
| Parete destra | $-0.23\ /\ -0.41$ | $-0.18$ | $-0.23\ /\ -0.41$ | $-0.09\ /\ -0.27$ | $0.63\ /\ 0.45$ |
| Parete di testata, dietro | $-0.18\ /\ -0.36$ | $-0.05$ | $0.36\ /\ 0.18$ | $0.68\ /\ 0.50$ | $-0.18\ /\ -0.36$ |
| Parete di testata, davanti | $-0.18\ /\ -0.36$ | $-0.14$ | $-0.23\ /\ -0.41$ | $-0.14\ /\ -0.32$ | $-0.18\ /\ -0.36$ |
| Tetto, sinistra, dietro | $0.36\ /\ 0.18$ | $0.41$ | $0.27\ /\ -0.27$ | $-0.32\ /\ -0.50$ | $-0.41\ /\ -0.59$ |
| Tetto, sinistra, davanti | $0.36\ /\ 0.18$ | $0.32\ /\ -0.05$ | $-0.05\ /\ -0.23$ | $-0.09\ /\ -0.27$ | $-0.41\ /\ -0.59$ |
| Tetto, destra, dietro | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.63\ /\ -0.81$ | $-0.32\ /\ -0.50$ | $0.36\ /\ 0.18$ |
| Tetto, destra, davanti | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.41\ /\ -0.59$ | $-0.09\ /\ -0.27$ | $0.36\ /\ 0.18$ |
| Striscia del tetto m | $-0.50\ /\ -0.68$ | $-0.63$ | $-0.90\ /\ -1.08$ | $-0.14\ /\ -0.32$ | $-0.50\ /\ -0.68$ |
| Striscia del tetto n | $-0.41\ /\ -0.59$ | $-0.41$ | $-0.77\ /\ -0.95$ | $-0.99\ /\ -1.17$ | $-0.41\ /\ -0.59$ |
| Striscia della parete o | $-0.72\ /\ -0.90$ | $-0.77$ | $-0.50\ /\ -0.68$ | $-0.36\ /\ -0.54$ | $-0.72\ /\ -0.90$ |

Sulle strisce m, n e o la pressione è localmente più alta; queste strisce sono larghe b/10 e d/10, e la figura della tabella 36 mostra dove si trovano. Le loro forze non si sommano a quelle delle grandi superfici. Per tegole, vetri e i loro fissaggi, nei punti sfavorevoli vale il coefficiente −2.0 (SIA 261:2020, allegato C, figura 22).

#### Forze del vento sull’insieme dell’edificio

Lungo un asse vale il fattore di riduzione della parete colpita dal vento, in obliquo il più sfavorevole dei due; per la forza sul tetto è 1.0. È letto dal diagramma della norma (SIA 261:2020, 6.3.3, figura 9).

**Forza del vento perpendicolare al colmo, vento 0°, da sinistra** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
\begin{aligned}
  Q_{k,1} &= c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1} \\
  &= 0.81 \cdot 1 \cdot 0.89 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 300\,\mathrm{m}^{2} \\
  &= 194.9\,\mathrm{kN}
\end{aligned}
$$

**Forza del vento lungo il colmo, vento 90°, da dietro** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
\begin{aligned}
  Q_{k,2} &= c_{red,2} \cdot c_d \cdot c_{f2} \cdot q_p \cdot A_{ref,2} \\
  &= 0.86 \cdot 1 \cdot 0.9 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 120\,\mathrm{m}^{2} \\
  &= 83.7\,\mathrm{kN}
\end{aligned}
$$

**Forza verticale del vento, vento 45°, in obliquo da sinistra** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
\begin{aligned}
  Q_{k,3} &= c_{red,3} \cdot c_d \cdot c_{f3} \cdot q_p \cdot A_{ref,3} \\
  &= 1 \cdot 1 \cdot \left(-0.43\right) \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 450\,\mathrm{m}^{2} \\
  &= -174.6\,\mathrm{kN}
\end{aligned}
$$

**Forze in kN: trasversale verso destra, longitudinale verso il davanti, verso il basso**

| Vento | $c_{red}$ | $Q_{k,1}$ | $Q_{k,2}$ | $Q_{k,3}$ |
| ---: | ---: | ---: | ---: | ---: |
| 0°, da sinistra | $0.81$ | $194.9$ | $0.0$ | $-52.8$ |
| 15°, in obliquo da sinistra | $0.86$ | $176.8$ | $9.3$ | $-101.5$ |
| 45°, in obliquo da sinistra | $0.86$ | $158.2$ | $60.5$ | $-174.6$ |
| 90°, da dietro | $0.86$ | $0.0$ | $83.7$ | $-134.0$ |
| 180°, da destra | $0.81$ | $-194.9$ | $0.0$ | $-52.8$ |

Agiscono ad almeno il 5 % della lunghezza dell’edificio dal centro e fanno ruotare l’insieme (SIA 261:2020, 6.2.3.4).

#### Coefficienti di riduzione del vento

$$
\psi_0 = 0.6
$$

$$
\psi_1 = 0.5
$$

$$
\psi_2 = 0
$$

#### Non calcolato

> **Nota:** Non sono compresi i capannoni aperti, le pensiline, le coperture a shed e i grattacieli, l’attrito lungo le grandi superfici, le costruzioni vicine e un dirupo accanto all’edificio.

### Sistema di travi: Rahmen

**Area della sezione, «Stütze 300×300» (Rettangolo)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}} = 300\,\mathrm{mm} \cdot 300\,\mathrm{mm} = 90000\,\mathrm{mm}^{2}
$$

**Momento d’inerzia attorno a y, «Stütze 300×300» (Rettangolo)**

$$
I_{y,\text{Q1}} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12} = \frac{300\,\mathrm{mm} \cdot \left(300\,\mathrm{mm}\right)^{3}}{12} = 675\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Area della sezione, «Unterzug» (sezione lorda di Analisi della sezione «Unterzug»)**

$$
A_{\text{Q2}} = 180000\,\mathrm{mm}^{2}
$$

**Momento d’inerzia, «Unterzug» (sezione lorda di Analisi della sezione «Unterzug»)**

$$
I_{\text{Q2}} = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Rigidezza assiale, «Stütze 300×300» in C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 90000\,\mathrm{mm}^{2} = 3026\,\mathrm{MN}
$$

**Rigidezza flessionale, «Stütze 300×300» in C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y,\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 675\,\cdot 10^{6}\,\mathrm{mm}^{4} = 22693\,\mathrm{kNm}^{2}
$$

**Accelerazione di gravità per il peso proprio (secondo l’utente)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Peso proprio, «Stütze 300×300» in C30/37**

$$
g_{k,\text{Q1}} = \rho_{sb} \cdot g \cdot A_{\text{Q1}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 90000\,\mathrm{mm}^{2} = 2.25\,\mathrm{kN}/\mathrm{m}
$$

**Rigidezza assiale, «Unterzug» in C30/37**

$$
EA_{\text{Q2}} = E_{cm} \cdot A_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 180000\,\mathrm{mm}^{2} = 6052\,\mathrm{MN}
$$

**Rigidezza flessionale, «Unterzug» in C30/37**

$$
EI_{\text{Q2}} = E_{cm} \cdot I_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 5400\,\cdot 10^{6}\,\mathrm{mm}^{4} = 181547\,\mathrm{kNm}^{2}
$$

**Peso proprio, «Unterzug» in C30/37**

$$
g_{k,\text{Q2}} = \rho_{sb} \cdot g \cdot A_{\text{Q2}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 180000\,\mathrm{mm}^{2} = 4.5\,\mathrm{kN}/\mathrm{m}
$$

> **Ipotesi:** Rigidezza: E\_cm del calcestruzzo, E\_a dell’acciaio da costruzione o l’E di un materiale proprio; per una sezione da una piastra o da un’analisi della sezione, a scelta il suo E\_eq con N e M, una rigidezza secante (SIA 262:2025, 4.1.4.1.2). Calcolato sulla sezione non fessurata, come la norma lo prevede di regola per l’analisi (4.1.4.1.3), ma senza l’armatura e senza deformazione a taglio. Equilibrio sul sistema indeformato (teoria del 1° ordine): ciò vale finché gli effetti del 2° ordine restano piccoli (4.1.3.2.2). Gli elementi compressi snelli vanno verificati secondo 4.3.7; un’inclinazione secondo 4.1.3.2.3, (17) si può applicare come un carico orizzontale.

> **Ipotesi:** La freccia w si misura dagli appoggi (SIA 262:2025, 4.4.3.1.1), per uno sbalzo sul doppio della lunghezza (SIA 260:2013, 1.2.2). I nodi nella campata non la interrompono. Se a un nodo è collegato un altro elemento, vale la lettura più severa: la campata fino a esso o quella che lo supera (per impostazione, non verificato nella norma). w vale a breve termine, con l’E inserito e la sezione non fessurata, per il calcestruzzo il limite inferiore (SIA 262:2025, 4.4.3.2.2); le fessure e la viscosità non sono considerate.

**Barre**

| Asta | Nodi | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Sezione | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Cerniera | Appoggio lineare |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $4.000$ | $90.0$ | Stütze 300×300 | $3026$ | $22693$ | – | – |
| L2 | K2 – K3 | $6.000$ | $0.0$ | Unterzug | $6052$ | $181547$ | – | – |
| L3 | K3 – K4 | $4.000$ | $-90.0$ | Stütze 300×300 | $3026$ | $22693$ | Inizio | – |

**Appoggio**

| Appoggio | Nodi | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fissa | fissa | fissa |
| A2 | K4 | fissa | fissa | libero |

**Matrice di rigidezza di un’asta, nei suoi assi**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Dagli assi del sistema a quelli dell’asta**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Forze nodali equivalenti in lavoro dei carichi su un’asta**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Matrice di rigidezza globale e sistema di equazioni**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

Una cerniera dà all’estremità dell’asta una propria rotazione come incognita; il nodo ruota indipendentemente.

**Matrice di rigidezza L1, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Matrice di rigidezza L2, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 1.009 \cdot 10^{6} & 0 & 0 & -1.009 \cdot 10^{6} & 0 & 0 \\ 0 & 10086 & 30258 & 0 & -10086 & 30258 \\ 0 & 30258 & 121031 & 0 & -30258 & 60516 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.009 \cdot 10^{6} & 0 & 0 \\ 0 & -10086 & -30258 & 0 & 10086 & -30258 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 \end{bmatrix}
$$

**Matrice di rigidezza L3, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Sollecitazioni dalle forze alle estremità dell’asta**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Linea elastica e spostamento longitudinale**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

8 incognite: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. φ(L3, Inizio), 8. φ(K4).

**Matrice di rigidezza globale (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 1.013 \cdot 10^{6} & 0 & 8510 & -1.009 \cdot 10^{6} & 0 & 0 & 0 & 0 \\ 0 & 766530 & 30258 & 0 & -10086 & 30258 & 0 & 0 \\ 8510 & 30258 & 143724 & 0 & -30258 & 60516 & 0 & 0 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.013 \cdot 10^{6} & 0 & 0 & 8510 & 8510 \\ 0 & -10086 & -30258 & 0 & 766530 & -30258 & 0 & 0 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 & 0 & 0 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 22693 & 11347 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 11347 & 22693 \end{bmatrix}
$$

#### Caso di carico «Eigengewicht»

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -18.00 \\ -13.50 \\ 0 \\ -18.00 \\ 13.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 4.198 \cdot 10^{-4} \\ -2.406 \cdot 10^{-5} \\ -2.099 \cdot 10^{-4} \\ 4.198 \cdot 10^{-4} \\ -2.353 \cdot 10^{-5} \\ 2.166 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.42$ | $-0.02$ | $-0.210$ |
| K3 | $0.42$ | $-0.02$ | $0.217$ |
| K4 | $0.00$ | $0.00$ | $-0.105$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-22.7$ | $0.0$ | $-1.2$ | $-13.7$ | $0.0$ | $-1.2$ |
| L2 | $0.0$ | $13.7$ | $-1.2$ | $0.0$ | $-13.3$ | $0.0$ |
| L3 | $-13.3$ | $0.0$ | $0.0$ | $-22.3$ | $0.0$ | $0.0$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $22.7$ | $1.2$ |
| A2 (K4) | $0.0$ | $22.3$ | $0.0$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $0.40$ | $14869$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.10$ | $38117$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-45.000$ | $45.000$ | $0.000$ | kN |
| $\sum M_0$ | $-135.000$ | $135.000$ | $0.000$ | kNm |

#### Caso di carico «Auflast»

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -60.00 \\ -60.00 \\ 0 \\ -60.00 \\ 60.00 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001866 \\ -8.048 \cdot 10^{-5} \\ -9.328 \cdot 10^{-4} \\ 0.001866 \\ -7.815 \cdot 10^{-5} \\ 9.627 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.87$ | $-0.08$ | $-0.933$ |
| K3 | $1.87$ | $-0.08$ | $0.963$ |
| K4 | $0.00$ | $0.00$ | $-0.466$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-60.9$ | $0.0$ | $-5.3$ | $-60.9$ | $0.0$ | $-5.3$ |
| L2 | $0.0$ | $60.9$ | $-5.3$ | $0.0$ | $-59.1$ | $0.0$ |
| L3 | $-59.1$ | $0.0$ | $0.0$ | $-59.1$ | $0.0$ | $0.0$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $60.9$ | $5.3$ |
| A2 (K4) | $0.0$ | $59.1$ | $0.0$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $1.79$ | $3345$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.47$ | $8576$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-120.000$ | $120.000$ | $0.000$ | kN |
| $\sum M_0$ | $-360.000$ | $360.000$ | $0.000$ | kNm |

#### Caso di carico «Wind»

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ 0 \\ 4.000 \\ 0 \\ 0 \\ 0 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001577 \\ 1.658 \cdot 10^{-6} \\ -8.347 \cdot 10^{-5} \\ 0.001577 \\ -1.658 \cdot 10^{-6} \\ 4.090 \cdot 10^{-5} \\ -3.943 \cdot 10^{-4} \\ -3.943 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.58$ | $0.00$ | $-0.083$ |
| K3 | $1.58$ | $0.00$ | $0.041$ |
| K4 | $0.00$ | $0.00$ | $-0.394$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $1.3$ | $12.0$ | $-16.5$ | $1.3$ | $0.0$ | $7.5$ |
| L2 | $0.0$ | $-1.3$ | $7.5$ | $0.0$ | $-1.3$ | $0.0$ |
| L3 | $-1.3$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $-1.3$ | $16.5$ |
| A2 (K4) | $0.0$ | $1.3$ | $0.0$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $4.00$ | L1 | $3.00$ | $0.15$ | $26583$ |
| L2 | $6.00$ | L2 | $2.54$ | $0.10$ | $62669$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum M_0$ | $-24.000$ | $24.000$ | $0.000$ | kNm |

#### Combinazione «GZT»

1\.35 · Eigengewicht + 1.35 · Auflast + 1.5 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 9.000 \\ -105.3 \\ -93.22 \\ 0 \\ -105.3 \\ 99.23 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.005451 \\ -1.386 \cdot 10^{-4} \\ -0.001668 \\ 0.005451 \\ -1.398 \cdot 10^{-4} \\ 0.001653 \\ -0.001363 \\ -0.001363 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $5.45$ | $-0.14$ | $-1.668$ |
| K3 | $5.45$ | $-0.14$ | $1.653$ |
| K4 | $0.00$ | $0.00$ | $-1.363$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-111.0$ | $18.0$ | $-33.5$ | $-98.8$ | $0.0$ | $2.5$ |
| L2 | $0.0$ | $98.8$ | $2.5$ | $0.0$ | $-99.6$ | $0.0$ |
| L3 | $-99.6$ | $0.0$ | $0.0$ | $-111.8$ | $0.0$ | $0.0$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-18.0$ | $111.0$ | $33.5$ |
| A2 (K4) | $0.0$ | $111.8$ | $0.0$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $3.11$ | $1932$ |
| L1 | $4.00$ | L1 | $1.37$ | $-0.79$ | $5038$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $18.000$ | $-18.000$ | $0.000$ | kN |
| $\sum F_z$ | $-222.750$ | $222.750$ | $0.000$ | kN |
| $\sum M_0$ | $-704.250$ | $704.250$ | $0.000$ | kNm |

#### Combinazione «GZG»

1 · Eigengewicht + 1 · Auflast + 1 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ -78.00 \\ -69.50 \\ 0 \\ -78.00 \\ 73.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.003862 \\ -1.029 \cdot 10^{-4} \\ -0.001226 \\ 0.003862 \\ -1.033 \cdot 10^{-4} \\ 0.001220 \\ -9.656 \cdot 10^{-4} \\ -9.656 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $3.86$ | $-0.10$ | $-1.226$ |
| K3 | $3.86$ | $-0.10$ | $1.220$ |
| K4 | $0.00$ | $0.00$ | $-0.966$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-82.3$ | $12.0$ | $-23.0$ | $-73.3$ | $0.0$ | $1.0$ |
| L2 | $0.0$ | $73.3$ | $1.0$ | $0.0$ | $-73.7$ | $0.0$ |
| L3 | $-73.7$ | $0.0$ | $0.0$ | $-82.7$ | $0.0$ | $0.0$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $82.3$ | $23.0$ |
| A2 (K4) | $0.0$ | $82.7$ | $0.0$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $2.29$ | $2620$ |
| L1 | $4.00$ | L1 | $1.42$ | $-0.58$ | $6882$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $-165.000$ | $165.000$ | $0.000$ | kN |
| $\sum M_0$ | $-519.000$ | $519.000$ | $0.000$ | kNm |

### Sistema di travi: Telaio di capannone

**Area della sezione, «HEA 300» (HEA 300, attorno a y, l’asse forte)**

$$
\begin{aligned}
  A &= 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2} \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 14\,\mathrm{mm} + \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right) \cdot 8.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \\
  &= 112.53\,\mathrm{cm}^{2}
\end{aligned}
$$

**Momento d’inerzia attorno a y, «HEA 300» (HEA 300, attorno a y, l’asse forte)**

$$
\begin{aligned}
  I_y &= \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right) \\
  &= \frac{8.5\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right)^{3}}{12} + \frac{300\,\mathrm{mm} \cdot \left(14\,\mathrm{mm}\right)^{3}}{6} + \frac{300\,\mathrm{mm} \cdot 14\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 14\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(27\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \cdot \left(\frac{290\,\mathrm{mm}}{2} - 14\,\mathrm{mm} - 0.2234 \cdot 27\,\mathrm{mm}\right)^{2}\right) \\
  &= 18263.48\,\mathrm{cm}^{4}
\end{aligned}
$$

**Rigidezza assiale, «HEA 300» in S355**

$$
EA = E_a \cdot A = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 2363\,\mathrm{MN}
$$

**Rigidezza flessionale, «HEA 300» in S355**

$$
EI = E_a \cdot I_y = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 18263.48\,\mathrm{cm}^{4} = 38353\,\mathrm{kNm}^{2}
$$

**Accelerazione di gravità per il peso proprio (secondo l’utente)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Peso proprio, «HEA 300» in S355**

$$
g_k = \rho_a \cdot g \cdot A = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 0.88\,\mathrm{kN}/\mathrm{m}
$$

> **Ipotesi:** Rigidezza: E\_cm del calcestruzzo, E\_a dell’acciaio da costruzione o l’E di un materiale proprio; per una sezione da una piastra o da un’analisi della sezione, a scelta il suo E\_eq con N e M, una rigidezza secante (SIA 262:2025, 4.1.4.1.2). Calcolato sulla sezione non fessurata, come la norma lo prevede di regola per l’analisi (4.1.4.1.3), ma senza l’armatura e senza deformazione a taglio. Equilibrio sul sistema indeformato (teoria del 1° ordine): ciò vale finché gli effetti del 2° ordine restano piccoli (4.1.3.2.2). Gli elementi compressi snelli vanno verificati secondo 4.3.7; un’inclinazione secondo 4.1.3.2.3, (17) si può applicare come un carico orizzontale.

> **Ipotesi:** La freccia w si misura dagli appoggi (SIA 262:2025, 4.4.3.1.1), per uno sbalzo sul doppio della lunghezza (SIA 260:2013, 1.2.2). I nodi nella campata non la interrompono. Se a un nodo è collegato un altro elemento, vale la lettura più severa: la campata fino a esso o quella che lo supera (per impostazione, non verificato nella norma). w vale a breve termine, con l’E inserito e la sezione non fessurata, per il calcestruzzo il limite inferiore (SIA 262:2025, 4.4.3.2.2); le fessure e la viscosità non sono considerate.

**Barre**

| Asta | Nodi | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Sezione | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Cerniera | Appoggio lineare |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $6.000$ | $90.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L2 | K2 – K3 | $11.705$ | $20.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L3 | K3 – K4 | $5.657$ | $-45.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L4 | K4 – K5 | $6.000$ | $-90.0$ | HEA 300 | $2363$ | $38353$ | – | – |

**Appoggio**

| Appoggio | Nodi | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fissa | fissa | fissa |
| A2 | K5 | fissa | fissa | fissa |

Il carico lineare è il carico superficiale moltiplicato per la larghezza d’influenza. La neve e il carico utile agiscono in verticale per m in pianta, il vento trasversalmente all’asta: la pressione è positiva, l’aspirazione negativa.

**Carichi da neve, vento e uso**

| Carico | Origine | Carico superficiale [kN/m²] | Larghezza d’influenza [m] | Carico lineare [kN/m] |
| ---: | ---: | ---: | ---: | ---: |
| P5 | Capannone con tetto a due falde – Vento 0°, da sinistra: Parete sinistra, pressione massima | $0.63$ | $5.00$ | $3.16$ |
| P1 | Capannone con tetto a due falde – Neve, uniforme: Tetto, lato sinistro | $1.26$ | $5.00$ | $6.30$ |
| P2 | Carico utile H: Tetto | $0.40$ | $5.00$ | $2.00$ |
| P6 | Capannone con tetto a due falde – Vento 0°, da sinistra: Tetto, sinistra, davanti, pressione massima | $0.36$ | $5.00$ | $1.80$ |
| P3 | Capannone con tetto a due falde – Neve, uniforme: Tetto, lato destro | $0.63$ | $5.00$ | $3.15$ |
| P4 | Carico utile H: Tetto | $0.40$ | $5.00$ | $2.00$ |
| P7 | Capannone con tetto a due falde – Vento 0°, da sinistra: Tetto, destra, davanti, pressione massima | $-0.41$ | $5.00$ | $-2.03$ |
| P8 | Capannone con tetto a due falde – Vento 0°, da sinistra: Parete destra, pressione massima | $-0.23$ | $5.00$ | $-1.13$ |

I carichi utili sono valori caratteristici secondo SIA 261:2020, tabella 8.

#### Combinazioni dalle azioni

I carichi permanenti agiscono tutti con 1.35 o tutti con 0.8 (SIA 260:2013, tabella 1). Tra quelli variabili domina sempre uno solo, gli altri lo accompagnano con ψ₀; quello che scarica viene omesso. Nel nome il dominante viene per primo. Per la neve, il vento e la temperatura agisce sempre solo un caso di carico.

**Sicurezza strutturale** *(SIA 260:2013, 4.4.3.4, eq. (16))*

$$
E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Efficienza funzionale, raro** *(SIA 260:2013, 4.4.4.4, eq. (20))*

$$
E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Efficienza funzionale, frequente** *(SIA 260:2013, 4.4.4.4, eq. (21))*

$$
E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Efficienza funzionale, quasi permanente** *(SIA 260:2013, 4.4.4.4, eq. (22))*

$$
E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Fattori per caso di carico (SIA 260:2013, tabella 2)**

| Caso di carico | Azione | $\gamma$ | $\psi_0$ | $\psi_1$ | $\psi_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Peso proprio | permanente | $1.35\ /\ 0.80$ | – | – | – |
| Neve | Neve, h₀ = 600 m da «Capannone con tetto a due falde» | $1.50$ | $0.90$ | $0.58$ | $0.00$ |
| Vento | Vento | $1.50$ | $0.60$ | $0.50$ | $0.00$ |
| Carico utile | Carico utile, Tetto | $1.50$ | $0.00$ | $0.00$ | $0.00$ |

**Combinazioni: Sicurezza strutturale**

| Combinazione | Peso proprio | Neve | Vento | Carico utile |
| ---: | ---: | ---: | ---: | ---: |
| SLU: solo carichi permanenti | $1.35$ | – | – | – |
| SLU: Neve | $1.35$ | $1.50$ | – | – |
| SLU: Vento | $1.35$ | – | $1.50$ | – |
| SLU: Carico utile | $1.35$ | – | – | $1.50$ |
| SLU: Neve + Vento | $1.35$ | $1.50$ | $0.60$ | – |
| SLU: Vento + Neve | $1.35$ | $0.90$ | $1.50$ | – |
| SLU: Carico utile + Neve | $1.35$ | $0.90$ | – | $1.50$ |
| SLU: Carico utile + Vento | $1.35$ | – | $0.60$ | $1.50$ |
| SLU: Carico utile + Neve + Vento | $1.35$ | $0.90$ | $0.60$ | $1.50$ |
| SLU favorevole: solo carichi permanenti | $0.80$ | – | – | – |
| SLU favorevole: Neve | $0.80$ | $1.50$ | – | – |
| SLU favorevole: Vento | $0.80$ | – | $1.50$ | – |
| SLU favorevole: Carico utile | $0.80$ | – | – | $1.50$ |
| SLU favorevole: Neve + Vento | $0.80$ | $1.50$ | $0.60$ | – |
| SLU favorevole: Vento + Neve | $0.80$ | $0.90$ | $1.50$ | – |
| SLU favorevole: Carico utile + Neve | $0.80$ | $0.90$ | – | $1.50$ |
| SLU favorevole: Carico utile + Vento | $0.80$ | – | $0.60$ | $1.50$ |
| SLU favorevole: Carico utile + Neve + Vento | $0.80$ | $0.90$ | $0.60$ | $1.50$ |

**Combinazioni: Efficienza funzionale, raro**

| Combinazione | Peso proprio | Neve | Vento | Carico utile |
| ---: | ---: | ---: | ---: | ---: |
| SLE raro: solo carichi permanenti | $1.00$ | – | – | – |
| SLE raro: Neve | $1.00$ | $1.00$ | – | – |
| SLE raro: Vento | $1.00$ | – | $1.00$ | – |
| SLE raro: Carico utile | $1.00$ | – | – | $1.00$ |
| SLE raro: Neve + Vento | $1.00$ | $1.00$ | $0.60$ | – |
| SLE raro: Vento + Neve | $1.00$ | $0.90$ | $1.00$ | – |
| SLE raro: Carico utile + Neve | $1.00$ | $0.90$ | – | $1.00$ |
| SLE raro: Carico utile + Vento | $1.00$ | – | $0.60$ | $1.00$ |
| SLE raro: Carico utile + Neve + Vento | $1.00$ | $0.90$ | $0.60$ | $1.00$ |

**Combinazioni: Efficienza funzionale, frequente**

| Combinazione | Peso proprio | Neve | Vento | Carico utile |
| ---: | ---: | ---: | ---: | ---: |
| SLE frequente: solo carichi permanenti | $1.00$ | – | – | – |
| SLE frequente: Neve | $1.00$ | $0.58$ | – | – |
| SLE frequente: Vento | $1.00$ | – | $0.50$ | – |

**Combinazioni: Efficienza funzionale, quasi permanente**

| Combinazione | Peso proprio | Neve | Vento | Carico utile |
| ---: | ---: | ---: | ---: | ---: |
| SLE quasi permanente: solo carichi permanenti | $1.00$ | – | – | – |

**Matrice di rigidezza di un’asta, nei suoi assi**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Dagli assi del sistema a quelli dell’asta**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Forze nodali equivalenti in lavoro dei carichi su un’asta**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Matrice di rigidezza globale e sistema di equazioni**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Matrice di rigidezza L1, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Matrice di rigidezza L2, L = 11.705 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 201892 & 0 & 0 & -201892 & 0 & 0 \\ 0 & 287.0 & 1680 & 0 & -287.0 & 1680 \\ 0 & 1680 & 13107 & 0 & -1680 & 6553 \\ -201892 & 0 & 0 & 201892 & 0 & 0 \\ 0 & -287.0 & -1680 & 0 & 287.0 & -1680 \\ 0 & 1680 & 6553 & 0 & -1680 & 13107 \end{bmatrix}
$$

**Matrice di rigidezza L3, L = 5.657 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 417738 & 0 & 0 & -417738 & 0 & 0 \\ 0 & 2542 & 7191 & 0 & -2542 & 7191 \\ 0 & 7191 & 27120 & 0 & -7191 & 13560 \\ -417738 & 0 & 0 & 417738 & 0 & 0 \\ 0 & -2542 & -7191 & 0 & 2542 & -7191 \\ 0 & 7191 & 13560 & 0 & -7191 & 27120 \end{bmatrix}
$$

**Matrice di rigidezza L4, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L4}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Sollecitazioni dalle forze alle estremità dell’asta**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Linea elastica e spostamento longitudinale**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

9 incognite: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. u\_x(K4), 8. u\_z(K4), 9. φ(K4).

**Matrice di rigidezza globale (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 180477 & 64749 & 5818 & -178347 & -64749 & -574.0 & 0 & 0 & 0 \\ 64749 & 417679 & 1579 & -64749 & -23832 & 1579 & 0 & 0 & 0 \\ 5818 & 1579 & 38676 & 574.0 & -1579 & 6553 & 0 & 0 & 0 \\ -178347 & -64749 & 574.0 & 388487 & -142849 & 5659 & -210140 & 207598 & 5085 \\ -64749 & -23832 & -1579 & -142849 & 233972 & 3506 & 207598 & -210140 & 5085 \\ -574.0 & 1579 & 6553 & 5659 & 3506 & 40227 & -5085 & -5085 & 13560 \\ 0 & 0 & 0 & -210140 & 207598 & -5085 & 212271 & -207598 & 1307 \\ 0 & 0 & 0 & 207598 & -210140 & -5085 & -207598 & 603987 & -5085 \\ 0 & 0 & 0 & 5085 & 5085 & 13560 & 1307 & -5085 & 52689 \end{bmatrix}
$$

#### Caso di carico «Peso proprio»

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

#### Caso di carico «Neve»

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -34.66 \\ -63.55 \\ 0 \\ -40.96 \\ 59.34 \\ 0 \\ -6.302 \\ 4.201 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001470 \\ -1.189 \cdot 10^{-4} \\ -0.002455 \\ 0.001594 \\ -0.008863 \\ 0.003852 \\ 0.01025 \\ -8.911 \cdot 10^{-5} \\ -4.730 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.47$ | $-0.12$ | $-2.455$ |
| K3 | $1.59$ | $-8.86$ | $3.852$ |
| K4 | $10.25$ | $-0.09$ | $-0.473$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-46.8$ | $-18.8$ | $40.8$ | $-46.8$ | $-18.8$ | $-72.2$ |
| L2 | $-33.7$ | $37.6$ | $-72.2$ | $-10.0$ | $-27.6$ | $-13.6$ |
| L3 | $-29.2$ | $-2.6$ | $-13.6$ | $-38.1$ | $-11.5$ | $-53.5$ |
| L4 | $-35.1$ | $18.8$ | $-53.5$ | $-35.1$ | $18.8$ | $59.5$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $18.8$ | $46.8$ | $-40.8$ |
| A2 (K5) | $-18.8$ | $35.1$ | $59.5$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.39$ | $16.52$ | $708$ |
| L3 | $5.66$ | L3 | $3.16$ | $-2.99$ | $1892$ |
| L1 | $6.00$ | L1 | $4.09$ | $-2.29$ | $2615$ |
| L4 | $6.00$ | L4 | $4.58$ | $1.10$ | $5469$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-81.927$ | $81.927$ | $0.000$ | kN |
| $\sum M_0$ | $-545.127$ | $545.127$ | $0.000$ | kNm |

#### Caso di carico «Vento»

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 13.09 \\ -9.927 \\ -11.13 \\ 7.671 \\ -5.866 \\ 26.02 \\ 7.445 \\ 4.061 \\ -2.030 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.01565 \\ -1.783 \cdot 10^{-5} \\ -0.003122 \\ 0.01528 \\ 0.001027 \\ 0.001748 \\ 0.01420 \\ -1.196 \cdot 10^{-5} \\ -0.002415 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $15.65$ | $-0.02$ | $-3.122$ |
| K3 | $15.28$ | $1.03$ | $1.748$ |
| K4 | $14.20$ | $-0.01$ | $-2.415$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-7.0$ | $22.9$ | $-69.6$ | $-7.0$ | $3.9$ | $10.7$ |
| L2 | $1.3$ | $7.9$ | $10.7$ | $1.3$ | $-13.2$ | $-20.0$ |
| L3 | $-11.4$ | $-6.7$ | $-20.0$ | $-11.4$ | $4.8$ | $-25.6$ |
| L4 | $-4.7$ | $11.4$ | $-25.6$ | $-4.7$ | $18.2$ | $63.3$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-22.9$ | $7.0$ | $69.6$ |
| A2 (K5) | $-18.2$ | $4.7$ | $63.3$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.30$ | $9.54$ | $1227$ |
| L3 | $5.66$ | L3 | $2.87$ | $-3.09$ | $1833$ |
| L1 | $6.00$ | L1 | $2.08$ | $-2.33$ | $2575$ |
| L4 | $6.00$ | L4 | $4.03$ | $2.05$ | $2931$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $41.061$ | $-41.061$ | $0.000$ | kN |
| $\sum F_z$ | $-11.732$ | $11.732$ | $0.000$ | kN |
| $\sum M_0$ | $-203.500$ | $203.500$ | $0.000$ | kNm |

#### Caso di carico «Carico utile»

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -11.00 \\ -20.17 \\ 0 \\ -15.00 \\ 17.50 \\ 0 \\ -4.000 \\ 2.667 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -9.512 \cdot 10^{-4} \\ -3.892 \cdot 10^{-5} \\ -7.167 \cdot 10^{-4} \\ 1.550 \cdot 10^{-4} \\ -0.003192 \\ 0.001223 \\ 0.003269 \\ -3.725 \cdot 10^{-5} \\ -5.583 \cdot 10^{-5} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.95$ | $-0.04$ | $-0.717$ |
| K3 | $0.15$ | $-3.19$ | $1.223$ |
| K4 | $3.27$ | $-0.04$ | $-0.056$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-15.3$ | $-6.6$ | $15.2$ | $-15.3$ | $-6.6$ | $-24.4$ |
| L2 | $-11.4$ | $12.1$ | $-24.4$ | $-3.9$ | $-8.5$ | $-3.2$ |
| L3 | $-9.4$ | $0.0$ | $-3.2$ | $-15.0$ | $-5.7$ | $-19.5$ |
| L4 | $-14.7$ | $6.6$ | $-19.5$ | $-14.7$ | $6.6$ | $20.2$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $6.6$ | $15.3$ | $-15.2$ |
| A2 (K5) | $-6.6$ | $14.7$ | $20.2$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.46$ | $5.17$ | $2263$ |
| L3 | $5.66$ | L3 | $3.30$ | $-0.86$ | $6581$ |
| L1 | $6.00$ | L1 | $4.17$ | $-0.71$ | $8426$ |
| L4 | $6.00$ | L4 | $4.68$ | $0.33$ | $18363$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-30.000$ | $30.000$ | $0.000$ | kN |
| $\sum M_0$ | $-225.000$ | $225.000$ | $0.000$ | kNm |

#### Combinazione «SLU: solo carichi permanenti»

1\.35 · Eigengewicht

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -10.56 \\ -12.79 \\ 0 \\ -10.35 \\ 10.55 \\ 0 \\ -6.950 \\ 2.249 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -8.058 \cdot 10^{-4} \\ -3.427 \cdot 10^{-5} \\ -4.286 \cdot 10^{-4} \\ -4.825 \cdot 10^{-5} \\ -0.002193 \\ 7.767 \cdot 10^{-4} \\ 0.002080 \\ -3.646 \cdot 10^{-5} \\ 3.952 \cdot 10^{-6} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.81$ | $-0.03$ | $-0.429$ |
| K3 | $-0.05$ | $-2.19$ | $0.777$ |
| K4 | $2.08$ | $-0.04$ | $0.004$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-17.1$ | $-4.5$ | $10.6$ | $-9.9$ | $-4.5$ | $-16.1$ |
| L2 | $-7.6$ | $7.8$ | $-16.1$ | $-2.8$ | $-5.3$ | $-1.6$ |
| L3 | $-6.0$ | $0.3$ | $-1.6$ | $-10.8$ | $-4.5$ | $-13.4$ |
| L4 | $-10.8$ | $4.5$ | $-13.4$ | $-17.9$ | $4.5$ | $13.3$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $4.5$ | $17.1$ | $-10.6$ |
| A2 (K5) | $-4.5$ | $17.9$ | $13.3$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-17.1\ \mathrm{kN}$ | $0.00$ | $-9.9\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-4.5\ \mathrm{kN}$ | $0.00$ | $-4.5\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-16.1\ \mathrm{kNm}$ | $6.00$ | $10.6\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.45\ \mathrm{mm}$ | $4.22$ | $0.04\ \mathrm{mm}$ | $0.55$ |
| L2 | $N$ | $-7.6\ \mathrm{kN}$ | $0.00$ | $-2.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-5.3\ \mathrm{kN}$ | $11.70$ | $7.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-16.1\ \mathrm{kNm}$ | $0.00$ | $11.0\ \mathrm{kNm}$ | $6.96$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $3.25\ \mathrm{mm}$ | $6.52$ |
| L3 | $N$ | $-10.8\ \mathrm{kN}$ | $5.66$ | $-6.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-4.5\ \mathrm{kN}$ | $5.66$ | $0.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-13.4\ \mathrm{kNm}$ | $5.66$ | $-1.5\ \mathrm{kNm}$ | $0.35$ |
| L3 | $w$ | $-0.51\ \mathrm{mm}$ | $3.41$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-17.9\ \mathrm{kN}$ | $6.00$ | $-10.8\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $4.5\ \mathrm{kN}$ | $0.00$ | $4.5\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-13.4\ \mathrm{kNm}$ | $0.00$ | $13.3\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.20\ \mathrm{mm}$ | $1.27$ | $0.20\ \mathrm{mm}$ | $4.74$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $3.25$ | $3597$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.51$ | $11092$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.45$ | $13460$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.20$ | $29521$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-35.014$ | $35.014$ | $0.000$ | kN |
| $\sum M_0$ | $-271.791$ | $271.791$ | $0.000$ | kNm |

#### Combinazione «SLU: Neve»

1\.35 · Eigengewicht + 1.5 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -62.55 \\ -108.1 \\ 0 \\ -71.80 \\ 99.56 \\ 0 \\ -16.40 \\ 8.551 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.003011 \\ -2.126 \cdot 10^{-4} \\ -0.004111 \\ 0.002343 \\ -0.01549 \\ 0.006554 \\ 0.01746 \\ -1.701 \cdot 10^{-4} \\ -7.056 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-3.01$ | $-0.21$ | $-4.111$ |
| K3 | $2.34$ | $-15.49$ | $6.554$ |
| K4 | $17.46$ | $-0.17$ | $-0.706$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-87.3$ | $-32.7$ | $71.8$ | $-80.2$ | $-32.7$ | $-124.4$ |
| L2 | $-58.1$ | $64.2$ | $-124.4$ | $-17.8$ | $-46.7$ | $-22.0$ |
| L3 | $-49.8$ | $-3.6$ | $-22.0$ | $-68.0$ | $-21.7$ | $-93.6$ |
| L4 | $-63.4$ | $32.7$ | $-93.6$ | $-70.6$ | $32.7$ | $102.6$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $32.7$ | $87.3$ | $-71.8$ |
| A2 (K5) | $-32.7$ | $70.6$ | $102.6$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.40$ | $28.03$ | $418$ |
| L3 | $5.66$ | L3 | $3.19$ | $-4.99$ | $1134$ |
| L1 | $6.00$ | L1 | $4.11$ | $-3.89$ | $1544$ |
| L4 | $6.00$ | L4 | $4.60$ | $1.84$ | $3256$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-157.904$ | $157.904$ | $0.000$ | kN |
| $\sum M_0$ | $-1089.481$ | $1089.481$ | $0.000$ | kNm |

#### Combinazione «SLU: Vento»

1\.35 · Eigengewicht + 1.5 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -25.45 \\ -29.49 \\ 11.51 \\ -19.15 \\ 49.58 \\ 11.17 \\ -0.8590 \\ -0.7971 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02267 \\ -6.102 \cdot 10^{-5} \\ -0.005112 \\ 0.02287 \\ -6.521 \cdot 10^{-4} \\ 0.003399 \\ 0.02338 \\ -5.440 \cdot 10^{-5} \\ -0.003619 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $22.67$ | $-0.06$ | $-5.112$ |
| K3 | $22.87$ | $-0.65$ | $3.399$ |
| K4 | $23.38$ | $-0.05$ | $-3.619$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-27.6$ | $29.8$ | $-93.8$ | $-20.5$ | $1.4$ | $0.0$ |
| L2 | $-5.7$ | $19.7$ | $0.0$ | $-0.9$ | $-25.1$ | $-31.6$ |
| L3 | $-23.1$ | $-9.8$ | $-31.6$ | $-27.9$ | $2.7$ | $-51.8$ |
| L4 | $-17.8$ | $21.6$ | $-51.8$ | $-25.0$ | $31.8$ | $108.2$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-29.8$ | $27.6$ | $93.8$ |
| A2 (K5) | $-31.8$ | $25.0$ | $108.2$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-27.6\ \mathrm{kN}$ | $0.00$ | $-20.5\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $1.4\ \mathrm{kN}$ | $6.00$ | $29.8\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-93.8\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $6.00$ |
| L1 | $w$ | $-3.66\ \mathrm{mm}$ | $2.26$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-5.7\ \mathrm{kN}$ | $0.00$ | $-0.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-25.1\ \mathrm{kN}$ | $11.70$ | $19.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-31.6\ \mathrm{kNm}$ | $11.70$ | $50.7\ \mathrm{kNm}$ | $5.15$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $17.39\ \mathrm{mm}$ | $5.54$ |
| L3 | $N$ | $-27.9\ \mathrm{kN}$ | $5.66$ | $-23.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-9.8\ \mathrm{kN}$ | $0.00$ | $2.7\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-53.4\ \mathrm{kNm}$ | $4.45$ | $-31.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-5.12\ \mathrm{mm}$ | $2.92$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-25.0\ \mathrm{kN}$ | $6.00$ | $-17.8\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $21.6\ \mathrm{kN}$ | $0.00$ | $31.8\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-51.8\ \mathrm{kNm}$ | $0.00$ | $108.2\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.03\ \mathrm{mm}$ | $0.21$ | $3.23\ \mathrm{mm}$ | $4.12$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.54$ | $17.39$ | $673$ |
| L3 | $5.66$ | L3 | $2.92$ | $-5.12$ | $1104$ |
| L1 | $6.00$ | L1 | $2.26$ | $-3.66$ | $1640$ |
| L4 | $6.00$ | L4 | $4.12$ | $3.23$ | $1857$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-52.612$ | $52.612$ | $0.000$ | kN |
| $\sum M_0$ | $-577.042$ | $577.042$ | $0.000$ | kNm |

#### Combinazione «SLU: Carico utile»

1\.35 · Eigengewicht + 1.5 · Nutzlast

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -27.06 \\ -43.04 \\ 0 \\ -32.85 \\ 36.80 \\ 0 \\ -12.95 \\ 6.249 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.002233 \\ -9.265 \cdot 10^{-5} \\ -0.001504 \\ 1.842 \cdot 10^{-4} \\ -0.006981 \\ 0.002612 \\ 0.006983 \\ -9.234 \cdot 10^{-5} \\ -7.979 \cdot 10^{-5} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-2.23$ | $-0.09$ | $-1.504$ |
| K3 | $0.18$ | $-6.98$ | $2.612$ |
| K4 | $6.98$ | $-0.09$ | $-0.080$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-40.1$ | $-14.4$ | $33.5$ | $-32.9$ | $-14.4$ | $-52.7$ |
| L2 | $-24.8$ | $26.0$ | $-52.7$ | $-8.7$ | $-18.1$ | $-6.4$ |
| L3 | $-20.1$ | $0.2$ | $-6.4$ | $-33.3$ | $-13.0$ | $-42.6$ |
| L4 | $-32.8$ | $14.4$ | $-42.6$ | $-39.9$ | $14.4$ | $43.6$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $14.4$ | $40.1$ | $-33.5$ |
| A2 (K5) | $-14.4$ | $39.9$ | $43.6$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-40.1\ \mathrm{kN}$ | $0.00$ | $-32.9\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-14.4\ \mathrm{kN}$ | $0.00$ | $-14.4\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-52.7\ \mathrm{kNm}$ | $6.00$ | $33.5\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-1.51\ \mathrm{mm}$ | $4.19$ | $0.08\ \mathrm{mm}$ | $0.47$ |
| L2 | $N$ | $-24.8\ \mathrm{kN}$ | $0.00$ | $-8.7\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-18.1\ \mathrm{kN}$ | $11.70$ | $26.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-52.7\ \mathrm{kNm}$ | $0.00$ | $37.1\ \mathrm{kNm}$ | $6.90$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $11.01\ \mathrm{mm}$ | $6.48$ |
| L3 | $N$ | $-33.3\ \mathrm{kN}$ | $5.66$ | $-20.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-13.0\ \mathrm{kN}$ | $5.66$ | $0.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-42.6\ \mathrm{kNm}$ | $5.66$ | $-6.4\ \mathrm{kNm}$ | $0.10$ |
| L3 | $w$ | $-1.80\ \mathrm{mm}$ | $3.33$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-39.9\ \mathrm{kN}$ | $6.00$ | $-32.8\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $14.4\ \mathrm{kN}$ | $0.00$ | $14.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-42.6\ \mathrm{kNm}$ | $0.00$ | $43.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.61\ \mathrm{mm}$ | $1.23$ | $0.69\ \mathrm{mm}$ | $4.70$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.48$ | $11.01$ | $1063$ |
| L3 | $5.66$ | L3 | $3.33$ | $-1.80$ | $3145$ |
| L1 | $6.00$ | L1 | $4.19$ | $-1.51$ | $3964$ |
| L4 | $6.00$ | L4 | $4.70$ | $0.69$ | $8706$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-80.014$ | $80.014$ | $0.000$ | kN |
| $\sum M_0$ | $-609.291$ | $609.291$ | $0.000$ | kNm |

#### Combinazione «SLU: Neve + Vento»

1\.35 · Eigengewicht + 1.5 · Schnee + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -68.50 \\ -114.8 \\ 4.602 \\ -75.32 \\ 115.2 \\ 4.467 \\ -13.97 \\ 7.332 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006379 \\ -2.233 \cdot 10^{-4} \\ -0.005985 \\ 0.01151 \\ -0.01487 \\ 0.007603 \\ 0.02598 \\ -1.773 \cdot 10^{-4} \\ -0.002155 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.38$ | $-0.22$ | $-5.985$ |
| K3 | $11.51$ | $-14.87$ | $7.603$ |
| K4 | $25.98$ | $-0.18$ | $-2.155$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-91.5$ | $-19.0$ | $30.0$ | $-84.4$ | $-30.3$ | $-117.9$ |
| L2 | $-57.4$ | $68.9$ | $-117.9$ | $-17.1$ | $-54.6$ | $-34.0$ |
| L3 | $-56.7$ | $-7.6$ | $-34.0$ | $-74.8$ | $-18.9$ | $-108.9$ |
| L4 | $-66.2$ | $39.6$ | $-108.9$ | $-73.4$ | $43.6$ | $140.6$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $19.0$ | $91.5$ | $-30.0$ |
| A2 (K5) | $-43.6$ | $73.4$ | $140.6$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.24$ | $33.54$ | $349$ |
| L3 | $5.66$ | L3 | $3.10$ | $-6.82$ | $829$ |
| L1 | $6.00$ | L1 | $3.81$ | $-4.74$ | $1265$ |
| L4 | $6.00$ | L4 | $4.45$ | $3.01$ | $1993$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-164.943$ | $164.943$ | $0.000$ | kN |
| $\sum M_0$ | $-1211.581$ | $1211.581$ | $0.000$ | kNm |

#### Combinazione «SLU: Vento + Neve»

1\.35 · Eigengewicht + 1.5 · Wind + 0.9 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -56.64 \\ -86.68 \\ 11.51 \\ -56.02 \\ 103.0 \\ 11.17 \\ -6.531 \\ 2.984 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02135 \\ -1.680 \cdot 10^{-4} \\ -0.007322 \\ 0.02430 \\ -0.008629 \\ 0.006866 \\ 0.03261 \\ -1.346 \cdot 10^{-4} \\ -0.004045 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $21.35$ | $-0.17$ | $-7.322$ |
| K3 | $24.30$ | $-8.63$ | $6.866$ |
| K4 | $32.61$ | $-0.13$ | $-4.045$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-69.8$ | $12.9$ | $-57.1$ | $-62.6$ | $-15.5$ | $-65.0$ |
| L2 | $-36.0$ | $53.5$ | $-65.0$ | $-9.9$ | $-49.9$ | $-43.8$ |
| L3 | $-49.4$ | $-12.1$ | $-43.8$ | $-62.2$ | $-7.7$ | $-99.9$ |
| L4 | $-49.4$ | $38.5$ | $-99.9$ | $-56.6$ | $48.7$ | $161.8$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.9$ | $69.8$ | $57.1$ |
| A2 (K5) | $-48.7$ | $56.6$ | $161.8$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.96$ | $32.03$ | $365$ |
| L3 | $5.66$ | L3 | $3.00$ | $-7.80$ | $725$ |
| L1 | $6.00$ | L1 | $3.05$ | $-5.08$ | $1182$ |
| L4 | $6.00$ | L4 | $4.27$ | $4.17$ | $1439$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-126.345$ | $126.345$ | $0.000$ | kN |
| $\sum M_0$ | $-1067.656$ | $1067.656$ | $0.000$ | kNm |

#### Combinazione «SLU: Carico utile + Neve»

1\.35 · Eigengewicht + 1.5 · Nutzlast + 0.9 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -58.25 \\ -100.2 \\ 0 \\ -69.72 \\ 90.21 \\ 0 \\ -18.62 \\ 10.03 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.003556 \\ -1.997 \cdot 10^{-4} \\ -0.003713 \\ 0.001619 \\ -0.01496 \\ 0.006078 \\ 0.01621 \\ -1.725 \cdot 10^{-4} \\ -5.055 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-3.56$ | $-0.20$ | $-3.713$ |
| K3 | $1.62$ | $-14.96$ | $6.078$ |
| K4 | $16.21$ | $-0.17$ | $-0.505$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-82.2$ | $-31.3$ | $70.2$ | $-75.1$ | $-31.3$ | $-117.7$ |
| L2 | $-55.1$ | $59.8$ | $-117.7$ | $-17.7$ | $-42.9$ | $-18.6$ |
| L3 | $-46.4$ | $-2.1$ | $-18.6$ | $-67.7$ | $-23.4$ | $-90.7$ |
| L4 | $-64.4$ | $31.3$ | $-90.7$ | $-71.5$ | $31.3$ | $97.2$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $31.3$ | $82.2$ | $-70.2$ |
| A2 (K5) | $-31.3$ | $71.5$ | $97.2$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-82.2\ \mathrm{kN}$ | $0.00$ | $-75.1\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-31.3\ \mathrm{kN}$ | $0.00$ | $-31.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-117.7\ \mathrm{kNm}$ | $6.00$ | $70.2\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.58\ \mathrm{mm}$ | $4.13$ | $0.10\ \mathrm{mm}$ | $0.35$ |
| L2 | $N$ | $-55.1\ \mathrm{kN}$ | $0.00$ | $-17.7\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-42.9\ \mathrm{kN}$ | $11.70$ | $59.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-117.7\ \mathrm{kNm}$ | $0.00$ | $86.3\ \mathrm{kNm}$ | $6.82$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $25.88\ \mathrm{mm}$ | $6.43$ |
| L3 | $N$ | $-67.7\ \mathrm{kN}$ | $5.66$ | $-46.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-23.4\ \mathrm{kN}$ | $5.66$ | $-2.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-90.7\ \mathrm{kNm}$ | $5.66$ | $-18.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-4.48\ \mathrm{mm}$ | $3.23$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-71.5\ \mathrm{kN}$ | $6.00$ | $-64.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $31.3\ \mathrm{kN}$ | $0.00$ | $31.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-90.7\ \mathrm{kNm}$ | $0.00$ | $97.2\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-1.17\ \mathrm{mm}$ | $1.16$ | $1.67\ \mathrm{mm}$ | $4.63$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.43$ | $25.88$ | $452$ |
| L3 | $5.66$ | L3 | $3.23$ | $-4.48$ | $1261$ |
| L1 | $6.00$ | L1 | $4.13$ | $-3.58$ | $1677$ |
| L4 | $6.00$ | L4 | $4.63$ | $1.67$ | $3584$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-153.748$ | $153.748$ | $0.000$ | kN |
| $\sum M_0$ | $-1099.905$ | $1099.905$ | $0.000$ | kNm |

#### Combinazione «SLU: Carico utile + Vento»

1\.35 · Eigengewicht + 1.5 · Nutzlast + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -33.01 \\ -49.72 \\ 4.602 \\ -36.37 \\ 52.41 \\ 4.467 \\ -10.51 \\ 5.030 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.007157 \\ -1.034 \cdot 10^{-4} \\ -0.003377 \\ 0.009350 \\ -0.006365 \\ 0.003661 \\ 0.01550 \\ -9.951 \cdot 10^{-5} \\ -0.001529 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $7.16$ | $-0.10$ | $-3.377$ |
| K3 | $9.35$ | $-6.37$ | $3.661$ |
| K4 | $15.50$ | $-0.10$ | $-1.529$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-44.3$ | $-0.7$ | $-8.3$ | $-37.1$ | $-12.0$ | $-46.3$ |
| L2 | $-24.0$ | $30.8$ | $-46.3$ | $-7.9$ | $-26.0$ | $-18.4$ |
| L3 | $-26.9$ | $-3.8$ | $-18.4$ | $-40.2$ | $-10.2$ | $-58.0$ |
| L4 | $-35.6$ | $21.2$ | $-58.0$ | $-42.8$ | $25.3$ | $81.6$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.7$ | $44.3$ | $8.3$ |
| A2 (K5) | $-25.3$ | $42.8$ | $81.6$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-44.3\ \mathrm{kN}$ | $0.00$ | $-37.1\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-12.0\ \mathrm{kN}$ | $6.00$ | $-0.7\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-46.3\ \mathrm{kNm}$ | $6.00$ | $-8.3\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-2.43\ \mathrm{mm}$ | $3.47$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-24.0\ \mathrm{kN}$ | $0.00$ | $-7.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-26.0\ \mathrm{kN}$ | $11.70$ | $30.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-46.3\ \mathrm{kNm}$ | $0.00$ | $51.4\ \mathrm{kNm}$ | $6.34$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $16.53\ \mathrm{mm}$ | $6.12$ |
| L3 | $N$ | $-40.2\ \mathrm{kN}$ | $5.66$ | $-26.9\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-10.2\ \mathrm{kN}$ | $5.66$ | $-3.8\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-58.0\ \mathrm{kNm}$ | $5.66$ | $-18.4\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.62\ \mathrm{mm}$ | $3.10$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-42.8\ \mathrm{kN}$ | $6.00$ | $-35.6\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $21.2\ \mathrm{kN}$ | $0.00$ | $25.3\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-58.0\ \mathrm{kNm}$ | $0.00$ | $81.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.41\ \mathrm{mm}$ | $0.82$ | $1.86\ \mathrm{mm}$ | $4.39$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.12$ | $16.53$ | $708$ |
| L3 | $5.66$ | L3 | $3.10$ | $-3.62$ | $1561$ |
| L1 | $6.00$ | L1 | $3.47$ | $-2.43$ | $2474$ |
| L4 | $6.00$ | L4 | $4.39$ | $1.86$ | $3231$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-87.053$ | $87.053$ | $0.000$ | kN |
| $\sum M_0$ | $-731.392$ | $731.392$ | $0.000$ | kNm |

#### Combinazione «SLU: Carico utile + Neve + Vento»

1\.35 · Eigengewicht + 1.5 · Nutzlast + 0.9 · Schnee + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -64.21 \\ -106.9 \\ 4.602 \\ -73.24 \\ 105.8 \\ 4.467 \\ -16.19 \\ 8.812 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.005834 \\ -2.104 \cdot 10^{-4} \\ -0.005587 \\ 0.01079 \\ -0.01434 \\ 0.007127 \\ 0.02473 \\ -1.797 \cdot 10^{-4} \\ -0.001955 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $5.83$ | $-0.21$ | $-5.587$ |
| K3 | $10.79$ | $-14.34$ | $7.127$ |
| K4 | $24.73$ | $-0.18$ | $-1.955$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-86.4$ | $-17.6$ | $28.4$ | $-79.3$ | $-29.0$ | $-111.2$ |
| L2 | $-54.3$ | $64.6$ | $-111.2$ | $-16.9$ | $-50.8$ | $-30.6$ |
| L3 | $-53.2$ | $-6.1$ | $-30.6$ | $-74.5$ | $-20.5$ | $-106.1$ |
| L4 | $-67.2$ | $38.2$ | $-106.1$ | $-74.4$ | $42.2$ | $135.1$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $17.6$ | $86.4$ | $-28.4$ |
| A2 (K5) | $-42.2$ | $74.4$ | $135.1$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-86.4\ \mathrm{kN}$ | $0.00$ | $-79.3\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-29.0\ \mathrm{kN}$ | $6.00$ | $-17.6\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-111.2\ \mathrm{kNm}$ | $6.00$ | $28.4\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-4.42\ \mathrm{mm}$ | $3.82$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-54.3\ \mathrm{kN}$ | $0.00$ | $-16.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-50.8\ \mathrm{kN}$ | $11.70$ | $64.6\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-111.2\ \mathrm{kNm}$ | $0.00$ | $100.4\ \mathrm{kNm}$ | $6.55$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $31.37\ \mathrm{mm}$ | $6.25$ |
| L3 | $N$ | $-74.5\ \mathrm{kN}$ | $5.66$ | $-53.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-20.5\ \mathrm{kN}$ | $5.66$ | $-6.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-106.1\ \mathrm{kNm}$ | $5.66$ | $-30.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-6.31\ \mathrm{mm}$ | $3.12$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-74.4\ \mathrm{kN}$ | $6.00$ | $-67.2\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $38.2\ \mathrm{kN}$ | $0.00$ | $42.2\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-106.1\ \mathrm{kNm}$ | $0.00$ | $135.1\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.95\ \mathrm{mm}$ | $0.95$ | $2.84\ \mathrm{mm}$ | $4.46$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.25$ | $31.37$ | $373$ |
| L3 | $5.66$ | L3 | $3.12$ | $-6.31$ | $896$ |
| L1 | $6.00$ | L1 | $3.82$ | $-4.42$ | $1356$ |
| L4 | $6.00$ | L4 | $4.46$ | $2.84$ | $2116$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-160.787$ | $160.787$ | $0.000$ | kN |
| $\sum M_0$ | $-1222.005$ | $1222.005$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: solo carichi permanenti»

0\.8 · Eigengewicht

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -6.256 \\ -7.582 \\ 0 \\ -6.134 \\ 6.250 \\ 0 \\ -4.119 \\ 1.333 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -4.775 \cdot 10^{-4} \\ -2.031 \cdot 10^{-5} \\ -2.540 \cdot 10^{-4} \\ -2.859 \cdot 10^{-5} \\ -0.001300 \\ 4.603 \cdot 10^{-4} \\ 0.001232 \\ -2.161 \cdot 10^{-5} \\ 2.342 \cdot 10^{-6} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.48$ | $-0.02$ | $-0.254$ |
| K3 | $-0.03$ | $-1.30$ | $0.460$ |
| K4 | $1.23$ | $-0.02$ | $0.002$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-10.1$ | $-2.6$ | $6.3$ | $-5.9$ | $-2.6$ | $-9.5$ |
| L2 | $-4.5$ | $4.6$ | $-9.5$ | $-1.7$ | $-3.2$ | $-0.9$ |
| L3 | $-3.6$ | $0.2$ | $-0.9$ | $-6.4$ | $-2.7$ | $-7.9$ |
| L4 | $-6.4$ | $2.6$ | $-7.9$ | $-10.6$ | $2.6$ | $7.9$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $2.6$ | $10.1$ | $-6.3$ |
| A2 (K5) | $-2.6$ | $10.6$ | $7.9$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-10.1\ \mathrm{kN}$ | $0.00$ | $-5.9\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-2.6\ \mathrm{kN}$ | $0.00$ | $-2.6\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-9.5\ \mathrm{kNm}$ | $6.00$ | $6.3\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.26\ \mathrm{mm}$ | $4.22$ | $0.02\ \mathrm{mm}$ | $0.55$ |
| L2 | $N$ | $-4.5\ \mathrm{kN}$ | $0.00$ | $-1.7\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-3.2\ \mathrm{kN}$ | $11.70$ | $4.6\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-9.5\ \mathrm{kNm}$ | $0.00$ | $6.5\ \mathrm{kNm}$ | $6.96$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $1.93\ \mathrm{mm}$ | $6.52$ |
| L3 | $N$ | $-6.4\ \mathrm{kN}$ | $5.66$ | $-3.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-2.7\ \mathrm{kN}$ | $5.66$ | $0.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-7.9\ \mathrm{kNm}$ | $5.66$ | $-0.9\ \mathrm{kNm}$ | $0.35$ |
| L3 | $w$ | $-0.30\ \mathrm{mm}$ | $3.41$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-10.6\ \mathrm{kN}$ | $6.00$ | $-6.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $2.6\ \mathrm{kN}$ | $0.00$ | $2.6\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-7.9\ \mathrm{kNm}$ | $0.00$ | $7.9\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.12\ \mathrm{mm}$ | $1.27$ | $0.12\ \mathrm{mm}$ | $4.74$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $1.93$ | $6071$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.30$ | $18717$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.26$ | $22713$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.12$ | $49816$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-20.749$ | $20.749$ | $0.000$ | kN |
| $\sum M_0$ | $-161.062$ | $161.062$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Neve»

0\.8 · Eigengewicht + 1.5 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -58.25 \\ -102.9 \\ 0 \\ -67.58 \\ 95.27 \\ 0 \\ -13.57 \\ 7.635 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.002683 \\ -1.987 \cdot 10^{-4} \\ -0.003937 \\ 0.002363 \\ -0.01459 \\ 0.006238 \\ 0.01661 \\ -1.553 \cdot 10^{-4} \\ -7.072 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-2.68$ | $-0.20$ | $-3.937$ |
| K3 | $2.36$ | $-14.59$ | $6.238$ |
| K4 | $16.61$ | $-0.16$ | $-0.707$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-80.4$ | $-30.9$ | $67.5$ | $-76.1$ | $-30.9$ | $-117.8$ |
| L2 | $-55.0$ | $61.0$ | $-117.8$ | $-16.7$ | $-44.5$ | $-21.3$ |
| L3 | $-47.4$ | $-3.7$ | $-21.3$ | $-63.6$ | $-19.9$ | $-88.1$ |
| L4 | $-59.0$ | $30.9$ | $-88.1$ | $-63.3$ | $30.9$ | $97.2$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $30.9$ | $80.4$ | $-67.5$ |
| A2 (K5) | $-30.9$ | $63.3$ | $97.2$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-80.4\ \mathrm{kN}$ | $0.00$ | $-76.1\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-30.9\ \mathrm{kN}$ | $0.00$ | $-30.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-117.8\ \mathrm{kNm}$ | $6.00$ | $67.5\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.71\ \mathrm{mm}$ | $4.10$ | $0.06\ \mathrm{mm}$ | $0.27$ |
| L2 | $N$ | $-55.0\ \mathrm{kN}$ | $0.00$ | $-16.7\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-44.5\ \mathrm{kN}$ | $11.70$ | $61.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-117.8\ \mathrm{kNm}$ | $0.00$ | $88.6\ \mathrm{kNm}$ | $6.77$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $26.71\ \mathrm{mm}$ | $6.40$ |
| L3 | $N$ | $-63.6\ \mathrm{kN}$ | $5.66$ | $-47.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-19.9\ \mathrm{kN}$ | $5.66$ | $-3.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-88.1\ \mathrm{kNm}$ | $5.66$ | $-21.3\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-4.78\ \mathrm{mm}$ | $3.18$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-63.3\ \mathrm{kN}$ | $6.00$ | $-59.0\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $30.9\ \mathrm{kN}$ | $0.00$ | $30.9\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-88.1\ \mathrm{kNm}$ | $0.00$ | $97.2\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-1.06\ \mathrm{mm}$ | $1.12$ | $1.76\ \mathrm{mm}$ | $4.59$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.40$ | $26.71$ | $438$ |
| L3 | $5.66$ | L3 | $3.18$ | $-4.78$ | $1182$ |
| L1 | $6.00$ | L1 | $4.10$ | $-3.71$ | $1619$ |
| L4 | $6.00$ | L4 | $4.59$ | $1.76$ | $3405$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-143.639$ | $143.639$ | $0.000$ | kN |
| $\sum M_0$ | $-978.751$ | $978.751$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Vento»

0\.8 · Eigengewicht + 1.5 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -21.15 \\ -24.28 \\ 11.51 \\ -14.93 \\ 45.28 \\ 11.17 \\ 1.973 \\ -1.713 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02300 \\ -4.706 \cdot 10^{-5} \\ -0.004938 \\ 0.02289 \\ 2.413 \cdot 10^{-4} \\ 0.003083 \\ 0.02253 \\ -3.954 \cdot 10^{-5} \\ -0.003621 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $23.00$ | $-0.05$ | $-4.938$ |
| K3 | $22.89$ | $0.24$ | $3.083$ |
| K4 | $22.53$ | $-0.04$ | $-3.621$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-20.7$ | $31.7$ | $-98.1$ | $-16.4$ | $3.2$ | $6.5$ |
| L2 | $-2.6$ | $16.5$ | $6.5$ | $0.2$ | $-22.9$ | $-31.0$ |
| L3 | $-20.7$ | $-9.9$ | $-31.0$ | $-23.5$ | $4.5$ | $-46.4$ |
| L4 | $-13.5$ | $19.8$ | $-46.4$ | $-17.7$ | $29.9$ | $102.8$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-31.7$ | $20.7$ | $98.1$ |
| A2 (K5) | $-29.9$ | $17.7$ | $102.8$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.46$ | $16.13$ | $726$ |
| L3 | $5.66$ | L3 | $2.90$ | $-4.92$ | $1150$ |
| L1 | $6.00$ | L1 | $2.18$ | $-3.59$ | $1673$ |
| L4 | $6.00$ | L4 | $4.08$ | $3.16$ | $1896$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-38.347$ | $38.347$ | $0.000$ | kN |
| $\sum M_0$ | $-466.312$ | $466.312$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Carico utile»

0\.8 · Eigengewicht + 1.5 · Nutzlast

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -22.76 \\ -37.83 \\ 0 \\ -28.63 \\ 32.50 \\ 0 \\ -10.12 \\ 5.333 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001904 \\ -7.869 \cdot 10^{-5} \\ -0.001329 \\ 2.039 \cdot 10^{-4} \\ -0.006088 \\ 0.002296 \\ 0.006135 \\ -7.748 \cdot 10^{-5} \\ -8.140 \cdot 10^{-5} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.90$ | $-0.08$ | $-1.329$ |
| K3 | $0.20$ | $-6.09$ | $2.296$ |
| K4 | $6.14$ | $-0.08$ | $-0.081$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-33.1$ | $-12.6$ | $29.2$ | $-28.9$ | $-12.6$ | $-46.2$ |
| L2 | $-21.7$ | $22.8$ | $-46.2$ | $-7.6$ | $-15.9$ | $-5.8$ |
| L3 | $-17.6$ | $0.1$ | $-5.8$ | $-29.0$ | $-11.2$ | $-37.1$ |
| L4 | $-28.4$ | $12.6$ | $-37.1$ | $-32.6$ | $12.6$ | $38.2$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $12.6$ | $33.1$ | $-29.2$ |
| A2 (K5) | $-12.6$ | $32.6$ | $38.2$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-33.1\ \mathrm{kN}$ | $0.00$ | $-28.9\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-12.6\ \mathrm{kN}$ | $0.00$ | $-12.6\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-46.2\ \mathrm{kNm}$ | $6.00$ | $29.2\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-1.33\ \mathrm{mm}$ | $4.18$ | $0.07\ \mathrm{mm}$ | $0.46$ |
| L2 | $N$ | $-21.7\ \mathrm{kN}$ | $0.00$ | $-7.6\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-15.9\ \mathrm{kN}$ | $11.70$ | $22.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-46.2\ \mathrm{kNm}$ | $0.00$ | $32.6\ \mathrm{kNm}$ | $6.89$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $9.69\ \mathrm{mm}$ | $6.47$ |
| L3 | $N$ | $-29.0\ \mathrm{kN}$ | $5.66$ | $-17.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-11.2\ \mathrm{kN}$ | $5.66$ | $0.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-37.1\ \mathrm{kNm}$ | $5.66$ | $-5.8\ \mathrm{kNm}$ | $0.05$ |
| L3 | $w$ | $-1.59\ \mathrm{mm}$ | $3.32$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-32.6\ \mathrm{kN}$ | $6.00$ | $-28.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $12.6\ \mathrm{kN}$ | $0.00$ | $12.6\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-37.1\ \mathrm{kNm}$ | $0.00$ | $38.2\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.53\ \mathrm{mm}$ | $1.23$ | $0.61\ \mathrm{mm}$ | $4.69$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.47$ | $9.69$ | $1208$ |
| L3 | $5.66$ | L3 | $3.32$ | $-1.59$ | $3555$ |
| L1 | $6.00$ | L1 | $4.18$ | $-1.33$ | $4504$ |
| L4 | $6.00$ | L4 | $4.69$ | $0.61$ | $9867$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-65.749$ | $65.749$ | $0.000$ | kN |
| $\sum M_0$ | $-498.562$ | $498.562$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Neve + Vento»

0\.8 · Eigengewicht + 1.5 · Schnee + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -64.20 \\ -109.6 \\ 4.602 \\ -71.10 \\ 110.9 \\ 4.467 \\ -11.14 \\ 6.416 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006707 \\ -2.094 \cdot 10^{-4} \\ -0.005810 \\ 0.01153 \\ -0.01398 \\ 0.007287 \\ 0.02513 \\ -1.624 \cdot 10^{-4} \\ -0.002156 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.71$ | $-0.21$ | $-5.810$ |
| K3 | $11.53$ | $-13.98$ | $7.287$ |
| K4 | $25.13$ | $-0.16$ | $-2.156$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-84.6$ | $-17.2$ | $25.7$ | $-80.3$ | $-28.5$ | $-111.4$ |
| L2 | $-54.3$ | $65.8$ | $-111.4$ | $-15.9$ | $-52.4$ | $-33.3$ |
| L3 | $-54.2$ | $-7.8$ | $-33.3$ | $-70.4$ | $-17.1$ | $-103.5$ |
| L4 | $-61.9$ | $37.7$ | $-103.5$ | $-66.1$ | $41.8$ | $135.1$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $17.2$ | $84.6$ | $-25.7$ |
| A2 (K5) | $-41.8$ | $66.1$ | $135.1$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-84.6\ \mathrm{kN}$ | $0.00$ | $-80.3\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-28.5\ \mathrm{kN}$ | $6.00$ | $-17.2\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-111.4\ \mathrm{kNm}$ | $6.00$ | $25.7\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-4.57\ \mathrm{mm}$ | $3.79$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-54.3\ \mathrm{kN}$ | $0.00$ | $-15.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-52.4\ \mathrm{kN}$ | $11.70$ | $65.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-111.4\ \mathrm{kNm}$ | $0.00$ | $102.7\ \mathrm{kNm}$ | $6.51$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $32.21\ \mathrm{mm}$ | $6.23$ |
| L3 | $N$ | $-70.4\ \mathrm{kN}$ | $5.66$ | $-54.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-17.1\ \mathrm{kN}$ | $5.66$ | $-7.8\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-103.5\ \mathrm{kNm}$ | $5.66$ | $-33.3\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-6.62\ \mathrm{mm}$ | $3.09$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-66.1\ \mathrm{kN}$ | $6.00$ | $-61.9\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $37.7\ \mathrm{kN}$ | $0.00$ | $41.8\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-103.5\ \mathrm{kNm}$ | $0.00$ | $135.1\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.86\ \mathrm{mm}$ | $0.90$ | $2.93\ \mathrm{mm}$ | $4.44$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.23$ | $32.21$ | $363$ |
| L3 | $5.66$ | L3 | $3.09$ | $-6.62$ | $855$ |
| L1 | $6.00$ | L1 | $3.79$ | $-4.57$ | $1314$ |
| L4 | $6.00$ | L4 | $4.44$ | $2.93$ | $2046$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-150.678$ | $150.678$ | $0.000$ | kN |
| $\sum M_0$ | $-1100.851$ | $1100.851$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Vento + Neve»

0\.8 · Eigengewicht + 1.5 · Wind + 0.9 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -52.34 \\ -81.47 \\ 11.51 \\ -51.80 \\ 98.69 \\ 11.17 \\ -3.699 \\ 2.068 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02167 \\ -1.541 \cdot 10^{-4} \\ -0.007147 \\ 0.02432 \\ -0.007736 \\ 0.006549 \\ 0.03176 \\ -1.197 \cdot 10^{-4} \\ -0.004047 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $21.67$ | $-0.15$ | $-7.147$ |
| K3 | $24.32$ | $-7.74$ | $6.549$ |
| K4 | $31.76$ | $-0.12$ | $-4.047$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-62.8$ | $14.7$ | $-61.4$ | $-58.6$ | $-13.7$ | $-58.4$ |
| L2 | $-32.9$ | $50.3$ | $-58.4$ | $-8.8$ | $-47.7$ | $-43.2$ |
| L3 | $-47.0$ | $-12.3$ | $-43.2$ | $-57.8$ | $-5.9$ | $-94.5$ |
| L4 | $-45.0$ | $36.7$ | $-94.5$ | $-49.3$ | $46.9$ | $156.4$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-14.7$ | $62.8$ | $61.4$ |
| A2 (K5) | $-46.9$ | $49.3$ | $156.4$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-62.8\ \mathrm{kN}$ | $0.00$ | $-58.6\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-13.7\ \mathrm{kN}$ | $6.00$ | $14.7\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-61.4\ \mathrm{kNm}$ | $0.00$ | $-38.6\ \mathrm{kNm}$ | $3.10$ |
| L1 | $w$ | $-4.94\ \mathrm{mm}$ | $2.98$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-32.9\ \mathrm{kN}$ | $0.00$ | $-8.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-47.7\ \mathrm{kN}$ | $11.70$ | $50.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-58.4\ \mathrm{kNm}$ | $0.00$ | $92.8\ \mathrm{kNm}$ | $6.01$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $30.73\ \mathrm{mm}$ | $5.93$ |
| L3 | $N$ | $-57.8\ \mathrm{kN}$ | $5.66$ | $-47.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-12.3\ \mathrm{kN}$ | $0.00$ | $-5.9\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-94.5\ \mathrm{kNm}$ | $5.66$ | $-43.2\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-7.60\ \mathrm{mm}$ | $2.99$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-49.3\ \mathrm{kN}$ | $6.00$ | $-45.0\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $36.7\ \mathrm{kN}$ | $0.00$ | $46.9\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-94.5\ \mathrm{kNm}$ | $0.00$ | $156.4\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.34\ \mathrm{mm}$ | $0.57$ | $4.10\ \mathrm{mm}$ | $4.25$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.93$ | $30.73$ | $381$ |
| L3 | $5.66$ | L3 | $2.99$ | $-7.60$ | $745$ |
| L1 | $6.00$ | L1 | $2.98$ | $-4.94$ | $1214$ |
| L4 | $6.00$ | L4 | $4.25$ | $4.10$ | $1465$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-112.081$ | $112.081$ | $0.000$ | kN |
| $\sum M_0$ | $-956.926$ | $956.926$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Carico utile + Neve»

0\.8 · Eigengewicht + 1.5 · Nutzlast + 0.9 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -53.95 \\ -95.02 \\ 0 \\ -65.50 \\ 85.91 \\ 0 \\ -15.79 \\ 9.114 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.003227 \\ -1.857 \cdot 10^{-4} \\ -0.003539 \\ 0.001639 \\ -0.01406 \\ 0.005762 \\ 0.01536 \\ -1.577 \cdot 10^{-4} \\ -5.071 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-3.23$ | $-0.19$ | $-3.539$ |
| K3 | $1.64$ | $-14.06$ | $5.762$ |
| K4 | $15.36$ | $-0.16$ | $-0.507$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-75.3$ | $-29.5$ | $65.9$ | $-71.0$ | $-29.5$ | $-111.1$ |
| L2 | $-52.0$ | $56.7$ | $-111.1$ | $-16.6$ | $-40.8$ | $-18.0$ |
| L3 | $-43.9$ | $-2.2$ | $-18.0$ | $-63.3$ | $-21.6$ | $-85.2$ |
| L4 | $-60.0$ | $29.5$ | $-85.2$ | $-64.2$ | $29.5$ | $91.7$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $29.5$ | $75.3$ | $-65.9$ |
| A2 (K5) | $-29.5$ | $64.2$ | $91.7$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-75.3\ \mathrm{kN}$ | $0.00$ | $-71.0\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-29.5\ \mathrm{kN}$ | $0.00$ | $-29.5\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-111.1\ \mathrm{kNm}$ | $6.00$ | $65.9\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.40\ \mathrm{mm}$ | $4.13$ | $0.09\ \mathrm{mm}$ | $0.34$ |
| L2 | $N$ | $-52.0\ \mathrm{kN}$ | $0.00$ | $-16.6\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-40.8\ \mathrm{kN}$ | $11.70$ | $56.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-111.1\ \mathrm{kNm}$ | $0.00$ | $81.8\ \mathrm{kNm}$ | $6.81$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $24.55\ \mathrm{mm}$ | $6.42$ |
| L3 | $N$ | $-63.3\ \mathrm{kN}$ | $5.66$ | $-43.9\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-21.6\ \mathrm{kN}$ | $5.66$ | $-2.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-85.2\ \mathrm{kNm}$ | $5.66$ | $-18.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-4.28\ \mathrm{mm}$ | $3.22$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-64.2\ \mathrm{kN}$ | $6.00$ | $-60.0\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $29.5\ \mathrm{kN}$ | $0.00$ | $29.5\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-85.2\ \mathrm{kNm}$ | $0.00$ | $91.7\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-1.09\ \mathrm{mm}$ | $1.15$ | $1.59\ \mathrm{mm}$ | $4.63$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.42$ | $24.55$ | $477$ |
| L3 | $5.66$ | L3 | $3.22$ | $-4.28$ | $1322$ |
| L1 | $6.00$ | L1 | $4.13$ | $-3.40$ | $1767$ |
| L4 | $6.00$ | L4 | $4.63$ | $1.59$ | $3766$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-139.483$ | $139.483$ | $0.000$ | kN |
| $\sum M_0$ | $-989.175$ | $989.175$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Carico utile + Vento»

0\.8 · Eigengewicht + 1.5 · Nutzlast + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -28.71 \\ -44.51 \\ 4.602 \\ -32.15 \\ 48.11 \\ 4.467 \\ -7.682 \\ 4.114 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.007486 \\ -8.939 \cdot 10^{-5} \\ -0.003202 \\ 0.009370 \\ -0.005472 \\ 0.003345 \\ 0.01465 \\ -8.466 \cdot 10^{-5} \\ -0.001531 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $7.49$ | $-0.09$ | $-3.202$ |
| K3 | $9.37$ | $-5.47$ | $3.345$ |
| K4 | $14.65$ | $-0.08$ | $-1.531$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-37.3$ | $1.2$ | $-12.6$ | $-33.1$ | $-10.2$ | $-39.7$ |
| L2 | $-20.9$ | $27.6$ | $-39.7$ | $-6.8$ | $-23.9$ | $-17.8$ |
| L3 | $-24.5$ | $-3.9$ | $-17.8$ | $-35.8$ | $-8.4$ | $-52.5$ |
| L4 | $-31.2$ | $19.4$ | $-52.5$ | $-35.5$ | $23.5$ | $76.1$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-1.2$ | $37.3$ | $12.6$ |
| A2 (K5) | $-23.5$ | $35.5$ | $76.1$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-37.3\ \mathrm{kN}$ | $0.00$ | $-33.1\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-10.2\ \mathrm{kN}$ | $6.00$ | $1.2\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-39.7\ \mathrm{kNm}$ | $6.00$ | $-12.2\ \mathrm{kNm}$ | $0.61$ |
| L1 | $w$ | $-2.27\ \mathrm{mm}$ | $3.37$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-20.9\ \mathrm{kN}$ | $0.00$ | $-6.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-23.9\ \mathrm{kN}$ | $11.70$ | $27.6\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-39.7\ \mathrm{kNm}$ | $0.00$ | $47.0\ \mathrm{kNm}$ | $6.28$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $15.21\ \mathrm{mm}$ | $6.08$ |
| L3 | $N$ | $-35.8\ \mathrm{kN}$ | $5.66$ | $-24.5\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-8.4\ \mathrm{kN}$ | $5.66$ | $-3.9\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-52.5\ \mathrm{kNm}$ | $5.66$ | $-17.8\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.42\ \mathrm{mm}$ | $3.08$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-35.5\ \mathrm{kN}$ | $6.00$ | $-31.2\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $19.4\ \mathrm{kN}$ | $0.00$ | $23.5\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-52.5\ \mathrm{kNm}$ | $0.00$ | $76.1\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.34\ \mathrm{mm}$ | $0.78$ | $1.78\ \mathrm{mm}$ | $4.36$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.08$ | $15.21$ | $769$ |
| L3 | $5.66$ | L3 | $3.08$ | $-3.42$ | $1654$ |
| L1 | $6.00$ | L1 | $3.37$ | $-2.27$ | $2646$ |
| L4 | $6.00$ | L4 | $4.36$ | $1.78$ | $3370$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-72.788$ | $72.788$ | $0.000$ | kN |
| $\sum M_0$ | $-620.662$ | $620.662$ | $0.000$ | kNm |

#### Combinazione «SLU favorevole: Carico utile + Neve + Vento»

0\.8 · Eigengewicht + 1.5 · Nutzlast + 0.9 · Schnee + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -59.91 \\ -101.7 \\ 4.602 \\ -69.02 \\ 101.5 \\ 4.467 \\ -13.35 \\ 7.895 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006163 \\ -1.964 \cdot 10^{-4} \\ -0.005412 \\ 0.01080 \\ -0.01345 \\ 0.006811 \\ 0.02388 \\ -1.649 \cdot 10^{-4} \\ -0.001956 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.16$ | $-0.20$ | $-5.412$ |
| K3 | $10.80$ | $-13.45$ | $6.811$ |
| K4 | $23.88$ | $-0.16$ | $-1.956$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-79.5$ | $-15.8$ | $24.1$ | $-75.2$ | $-27.1$ | $-104.7$ |
| L2 | $-51.2$ | $61.4$ | $-104.7$ | $-15.8$ | $-48.7$ | $-30.0$ |
| L3 | $-50.8$ | $-6.3$ | $-30.0$ | $-70.1$ | $-18.7$ | $-100.6$ |
| L4 | $-62.8$ | $36.4$ | $-100.6$ | $-67.0$ | $40.4$ | $129.7$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $15.8$ | $79.5$ | $-24.1$ |
| A2 (K5) | $-40.4$ | $67.0$ | $129.7$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-79.5\ \mathrm{kN}$ | $0.00$ | $-75.2\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-27.1\ \mathrm{kN}$ | $6.00$ | $-15.8\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-104.7\ \mathrm{kNm}$ | $6.00$ | $24.1\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-4.25\ \mathrm{mm}$ | $3.80$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-51.2\ \mathrm{kN}$ | $0.00$ | $-15.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-48.7\ \mathrm{kN}$ | $11.70$ | $61.4\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-104.7\ \mathrm{kNm}$ | $0.00$ | $95.9\ \mathrm{kNm}$ | $6.53$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $30.05\ \mathrm{mm}$ | $6.24$ |
| L3 | $N$ | $-70.1\ \mathrm{kN}$ | $5.66$ | $-50.8\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-18.7\ \mathrm{kN}$ | $5.66$ | $-6.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-100.6\ \mathrm{kNm}$ | $5.66$ | $-30.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-6.11\ \mathrm{mm}$ | $3.11$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-67.0\ \mathrm{kN}$ | $6.00$ | $-62.8\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $36.4\ \mathrm{kN}$ | $0.00$ | $40.4\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-100.6\ \mathrm{kNm}$ | $0.00$ | $129.7\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.88\ \mathrm{mm}$ | $0.93$ | $2.76\ \mathrm{mm}$ | $4.45$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.24$ | $30.05$ | $389$ |
| L3 | $5.66$ | L3 | $3.11$ | $-6.11$ | $926$ |
| L1 | $6.00$ | L1 | $3.80$ | $-4.25$ | $1412$ |
| L4 | $6.00$ | L4 | $4.45$ | $2.76$ | $2176$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-146.522$ | $146.522$ | $0.000$ | kN |
| $\sum M_0$ | $-1111.276$ | $1111.276$ | $0.000$ | kNm |

#### Combinazione «SLE raro: solo carichi permanenti»

1 · Eigengewicht

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Neve»

1 · Eigengewicht + 1 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -42.48 \\ -73.02 \\ 0 \\ -48.63 \\ 67.16 \\ 0 \\ -11.45 \\ 5.867 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.002067 \\ -1.443 \cdot 10^{-4} \\ -0.002773 \\ 0.001559 \\ -0.01049 \\ 0.004427 \\ 0.01179 \\ -1.161 \cdot 10^{-4} \\ -4.701 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-2.07$ | $-0.14$ | $-2.773$ |
| K3 | $1.56$ | $-10.49$ | $4.427$ |
| K4 | $11.79$ | $-0.12$ | $-0.470$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-59.5$ | $-22.1$ | $48.7$ | $-54.2$ | $-22.1$ | $-84.1$ |
| L2 | $-39.3$ | $43.4$ | $-84.1$ | $-12.1$ | $-31.5$ | $-14.8$ |
| L3 | $-33.7$ | $-2.4$ | $-14.8$ | $-46.1$ | $-14.8$ | $-63.4$ |
| L4 | $-43.1$ | $22.1$ | $-63.4$ | $-48.4$ | $22.1$ | $69.4$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $22.1$ | $59.5$ | $-48.7$ |
| A2 (K5) | $-22.1$ | $48.4$ | $69.4$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-59.5\ \mathrm{kN}$ | $0.00$ | $-54.2\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-22.1\ \mathrm{kN}$ | $0.00$ | $-22.1\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-84.1\ \mathrm{kNm}$ | $6.00$ | $48.7\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-2.62\ \mathrm{mm}$ | $4.11$ | $0.05\ \mathrm{mm}$ | $0.29$ |
| L2 | $N$ | $-39.3\ \mathrm{kN}$ | $0.00$ | $-12.1\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-31.5\ \mathrm{kN}$ | $11.70$ | $43.4\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-84.1\ \mathrm{kNm}$ | $0.00$ | $62.8\ \mathrm{kNm}$ | $6.78$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $18.93\ \mathrm{mm}$ | $6.40$ |
| L3 | $N$ | $-46.1\ \mathrm{kN}$ | $5.66$ | $-33.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-14.8\ \mathrm{kN}$ | $5.66$ | $-2.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-63.4\ \mathrm{kNm}$ | $5.66$ | $-14.8\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.36\ \mathrm{mm}$ | $3.19$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-48.4\ \mathrm{kN}$ | $6.00$ | $-43.1\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $22.1\ \mathrm{kN}$ | $0.00$ | $22.1\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-63.4\ \mathrm{kNm}$ | $0.00$ | $69.4\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.77\ \mathrm{mm}$ | $1.13$ | $1.24\ \mathrm{mm}$ | $4.60$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.40$ | $18.93$ | $618$ |
| L3 | $5.66$ | L3 | $3.19$ | $-3.36$ | $1681$ |
| L1 | $6.00$ | L1 | $4.11$ | $-2.62$ | $2287$ |
| L4 | $6.00$ | L4 | $4.60$ | $1.24$ | $4827$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-107.863$ | $107.863$ | $0.000$ | kN |
| $\sum M_0$ | $-746.454$ | $746.454$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Vento»

1 · Eigengewicht + 1 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 13.09 \\ -17.75 \\ -20.61 \\ 7.671 \\ -13.53 \\ 33.83 \\ 7.445 \\ -1.088 \\ -0.3648 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.01505 \\ -4.322 \cdot 10^{-5} \\ -0.003440 \\ 0.01524 \\ -5.972 \cdot 10^{-4} \\ 0.002324 \\ 0.01574 \\ -3.897 \cdot 10^{-5} \\ -0.002413 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $15.05$ | $-0.04$ | $-3.440$ |
| K3 | $15.24$ | $-0.60$ | $2.324$ |
| K4 | $15.74$ | $-0.04$ | $-2.413$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-19.7$ | $19.6$ | $-61.7$ | $-14.4$ | $0.6$ | $-1.2$ |
| L2 | $-4.3$ | $13.7$ | $-1.2$ | $-0.8$ | $-17.1$ | $-21.2$ |
| L3 | $-15.9$ | $-6.5$ | $-21.2$ | $-19.4$ | $1.4$ | $-35.5$ |
| L4 | $-12.7$ | $14.7$ | $-35.5$ | $-18.0$ | $21.5$ | $73.2$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-19.6$ | $19.7$ | $61.7$ |
| A2 (K5) | $-21.5$ | $18.0$ | $73.2$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-19.7\ \mathrm{kN}$ | $0.00$ | $-14.4\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $0.6\ \mathrm{kN}$ | $6.00$ | $19.6\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-61.7\ \mathrm{kNm}$ | $0.00$ | $-1.2\ \mathrm{kNm}$ | $6.00$ |
| L1 | $w$ | $-2.45\ \mathrm{mm}$ | $2.28$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-4.3\ \mathrm{kN}$ | $0.00$ | $-0.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-17.1\ \mathrm{kN}$ | $11.70$ | $13.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-21.2\ \mathrm{kNm}$ | $11.70$ | $34.5\ \mathrm{kNm}$ | $5.20$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $11.83\ \mathrm{mm}$ | $5.57$ |
| L3 | $N$ | $-19.4\ \mathrm{kN}$ | $5.66$ | $-15.9\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-6.5\ \mathrm{kN}$ | $0.00$ | $1.4\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-36.3\ \mathrm{kNm}$ | $4.63$ | $-21.2\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.45\ \mathrm{mm}$ | $2.93$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-18.0\ \mathrm{kN}$ | $6.00$ | $-12.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $14.7\ \mathrm{kN}$ | $0.00$ | $21.5\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-35.5\ \mathrm{kNm}$ | $0.00$ | $73.2\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.02\ \mathrm{mm}$ | $0.24$ | $2.17\ \mathrm{mm}$ | $4.12$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.57$ | $11.83$ | $990$ |
| L3 | $5.66$ | L3 | $2.93$ | $-3.45$ | $1639$ |
| L1 | $6.00$ | L1 | $2.28$ | $-2.45$ | $2447$ |
| L4 | $6.00$ | L4 | $4.12$ | $2.17$ | $2769$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $41.061$ | $-41.061$ | $0.000$ | kN |
| $\sum F_z$ | $-37.668$ | $37.668$ | $0.000$ | kN |
| $\sum M_0$ | $-404.827$ | $404.827$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Carico utile»

1 · Eigengewicht + 1 · Nutzlast

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -18.82 \\ -29.64 \\ 0 \\ -22.67 \\ 25.31 \\ 0 \\ -9.148 \\ 4.332 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001548 \\ -6.431 \cdot 10^{-5} \\ -0.001034 \\ 1.192 \cdot 10^{-4} \\ -0.004817 \\ 0.001799 \\ 0.004809 \\ -6.426 \cdot 10^{-5} \\ -5.290 \cdot 10^{-5} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.55$ | $-0.06$ | $-1.034$ |
| K3 | $0.12$ | $-4.82$ | $1.799$ |
| K4 | $4.81$ | $-0.06$ | $-0.053$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-28.0$ | $-9.9$ | $23.1$ | $-22.7$ | $-9.9$ | $-36.3$ |
| L2 | $-17.1$ | $17.9$ | $-36.3$ | $-6.0$ | $-12.5$ | $-4.4$ |
| L3 | $-13.8$ | $0.2$ | $-4.4$ | $-23.0$ | $-9.0$ | $-29.4$ |
| L4 | $-22.7$ | $9.9$ | $-29.4$ | $-28.0$ | $9.9$ | $30.1$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $9.9$ | $28.0$ | $-23.1$ |
| A2 (K5) | $-9.9$ | $28.0$ | $30.1$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-28.0\ \mathrm{kN}$ | $0.00$ | $-22.7\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-9.9\ \mathrm{kN}$ | $0.00$ | $-9.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-36.3\ \mathrm{kNm}$ | $6.00$ | $23.1\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-1.04\ \mathrm{mm}$ | $4.19$ | $0.06\ \mathrm{mm}$ | $0.48$ |
| L2 | $N$ | $-17.1\ \mathrm{kN}$ | $0.00$ | $-6.0\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-12.5\ \mathrm{kN}$ | $11.70$ | $17.9\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-36.3\ \mathrm{kNm}$ | $0.00$ | $25.5\ \mathrm{kNm}$ | $6.90$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $7.58\ \mathrm{mm}$ | $6.48$ |
| L3 | $N$ | $-23.0\ \mathrm{kN}$ | $5.66$ | $-13.8\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-9.0\ \mathrm{kN}$ | $5.66$ | $0.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-29.4\ \mathrm{kNm}$ | $5.66$ | $-4.4\ \mathrm{kNm}$ | $0.11$ |
| L3 | $w$ | $-1.24\ \mathrm{mm}$ | $3.34$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-28.0\ \mathrm{kN}$ | $6.00$ | $-22.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $9.9\ \mathrm{kN}$ | $0.00$ | $9.9\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-29.4\ \mathrm{kNm}$ | $0.00$ | $30.1\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.42\ \mathrm{mm}$ | $1.23$ | $0.47\ \mathrm{mm}$ | $4.70$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.48$ | $7.58$ | $1544$ |
| L3 | $5.66$ | L3 | $3.34$ | $-1.24$ | $4573$ |
| L1 | $6.00$ | L1 | $4.19$ | $-1.04$ | $5757$ |
| L4 | $6.00$ | L4 | $4.70$ | $0.47$ | $12653$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-55.936$ | $55.936$ | $0.000$ | kN |
| $\sum M_0$ | $-426.327$ | $426.327$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Neve + Vento»

1 · Eigengewicht + 1 · Schnee + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -48.44 \\ -79.70 \\ 4.602 \\ -52.15 \\ 82.77 \\ 4.467 \\ -9.014 \\ 4.649 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.007323 \\ -1.550 \cdot 10^{-4} \\ -0.004646 \\ 0.01072 \\ -0.009871 \\ 0.005476 \\ 0.02031 \\ -1.233 \cdot 10^{-4} \\ -0.001919 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $7.32$ | $-0.15$ | $-4.646$ |
| K3 | $10.72$ | $-9.87$ | $5.476$ |
| K4 | $20.31$ | $-0.12$ | $-1.919$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-63.7$ | $-8.4$ | $6.9$ | $-58.4$ | $-19.8$ | $-77.7$ |
| L2 | $-38.5$ | $48.1$ | $-77.7$ | $-11.3$ | $-39.4$ | $-26.8$ |
| L3 | $-40.5$ | $-6.4$ | $-26.8$ | $-53.0$ | $-12.0$ | $-78.7$ |
| L4 | $-45.9$ | $29.0$ | $-78.7$ | $-51.2$ | $33.0$ | $107.3$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $8.4$ | $63.7$ | $-6.9$ |
| A2 (K5) | $-33.0$ | $51.2$ | $107.3$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-63.7\ \mathrm{kN}$ | $0.00$ | $-58.4\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-19.8\ \mathrm{kN}$ | $6.00$ | $-8.4\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-77.7\ \mathrm{kNm}$ | $6.00$ | $6.9\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.51\ \mathrm{mm}$ | $3.67$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-38.5\ \mathrm{kN}$ | $0.00$ | $-11.3\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-39.4\ \mathrm{kN}$ | $11.70$ | $48.1\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-77.7\ \mathrm{kNm}$ | $0.00$ | $77.1\ \mathrm{kNm}$ | $6.43$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $24.45\ \mathrm{mm}$ | $6.18$ |
| L3 | $N$ | $-53.0\ \mathrm{kN}$ | $5.66$ | $-40.5\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-12.0\ \mathrm{kN}$ | $5.66$ | $-6.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-78.7\ \mathrm{kNm}$ | $5.66$ | $-26.8\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-5.20\ \mathrm{mm}$ | $3.07$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-51.2\ \mathrm{kN}$ | $6.00$ | $-45.9\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $29.0\ \mathrm{kN}$ | $0.00$ | $33.0\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-78.7\ \mathrm{kNm}$ | $0.00$ | $107.3\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.58\ \mathrm{mm}$ | $0.85$ | $2.42\ \mathrm{mm}$ | $4.40$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.18$ | $24.45$ | $479$ |
| L3 | $5.66$ | L3 | $3.07$ | $-5.20$ | $1088$ |
| L1 | $6.00$ | L1 | $3.67$ | $-3.51$ | $1709$ |
| L4 | $6.00$ | L4 | $4.40$ | $2.42$ | $2481$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-114.902$ | $114.902$ | $0.000$ | kN |
| $\sum M_0$ | $-868.554$ | $868.554$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Vento + Neve»

1 · Eigengewicht + 1 · Wind + 0.9 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 13.09 \\ -48.94 \\ -77.80 \\ 7.671 \\ -50.40 \\ 87.24 \\ 7.445 \\ -6.759 \\ 3.416 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.01373 \\ -1.502 \cdot 10^{-4} \\ -0.005650 \\ 0.01668 \\ -0.008574 \\ 0.005790 \\ 0.02497 \\ -1.192 \cdot 10^{-4} \\ -0.002838 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $13.73$ | $-0.15$ | $-5.650$ |
| K3 | $16.68$ | $-8.57$ | $5.790$ |
| K4 | $24.97$ | $-0.12$ | $-2.838$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-61.8$ | $2.6$ | $-25.0$ | $-56.5$ | $-16.3$ | $-66.2$ |
| L2 | $-34.7$ | $47.5$ | $-66.2$ | $-9.8$ | $-41.9$ | $-33.4$ |
| L3 | $-42.2$ | $-8.8$ | $-33.4$ | $-53.7$ | $-8.9$ | $-83.6$ |
| L4 | $-44.3$ | $31.7$ | $-83.6$ | $-49.6$ | $38.4$ | $126.7$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-2.6$ | $61.8$ | $25.0$ |
| A2 (K5) | $-38.4$ | $49.6$ | $126.7$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-61.8\ \mathrm{kN}$ | $0.00$ | $-56.5\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-16.3\ \mathrm{kN}$ | $6.00$ | $2.6\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-66.2\ \mathrm{kNm}$ | $6.00$ | $-23.9\ \mathrm{kNm}$ | $0.83$ |
| L1 | $w$ | $-4.00\ \mathrm{mm}$ | $3.32$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-34.7\ \mathrm{kN}$ | $0.00$ | $-9.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-41.9\ \mathrm{kN}$ | $11.70$ | $47.5\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-66.2\ \mathrm{kNm}$ | $0.00$ | $81.6\ \mathrm{kNm}$ | $6.22$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $26.52\ \mathrm{mm}$ | $6.05$ |
| L3 | $N$ | $-53.7\ \mathrm{kN}$ | $5.66$ | $-42.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-8.9\ \mathrm{kN}$ | $5.66$ | $-8.8\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-83.6\ \mathrm{kNm}$ | $5.66$ | $-33.4\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-6.13\ \mathrm{mm}$ | $3.03$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-49.6\ \mathrm{kN}$ | $6.00$ | $-44.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $31.7\ \mathrm{kN}$ | $0.00$ | $38.4\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-83.6\ \mathrm{kNm}$ | $0.00$ | $126.7\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.44\ \mathrm{mm}$ | $0.70$ | $3.11\ \mathrm{mm}$ | $4.32$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.05$ | $26.52$ | $441$ |
| L3 | $5.66$ | L3 | $3.03$ | $-6.13$ | $923$ |
| L1 | $6.00$ | L1 | $3.32$ | $-4.00$ | $1499$ |
| L4 | $6.00$ | L4 | $4.32$ | $3.11$ | $1928$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $41.061$ | $-41.061$ | $0.000$ | kN |
| $\sum F_z$ | $-111.402$ | $111.402$ | $0.000$ | kN |
| $\sum M_0$ | $-895.441$ | $895.441$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Carico utile + Neve»

1 · Eigengewicht + 1 · Nutzlast + 0.9 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -50.01 \\ -86.84 \\ 0 \\ -59.54 \\ 78.72 \\ 0 \\ -14.82 \\ 8.114 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.002871 \\ -1.713 \cdot 10^{-4} \\ -0.003244 \\ 0.001554 \\ -0.01279 \\ 0.005265 \\ 0.01404 \\ -1.445 \cdot 10^{-4} \\ -4.786 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-2.87$ | $-0.17$ | $-3.244$ |
| K3 | $1.55$ | $-12.79$ | $5.265$ |
| K4 | $14.04$ | $-0.14$ | $-0.479$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-70.1$ | $-26.9$ | $59.8$ | $-64.8$ | $-26.9$ | $-101.3$ |
| L2 | $-47.4$ | $51.7$ | $-101.3$ | $-15.0$ | $-37.3$ | $-16.6$ |
| L3 | $-40.1$ | $-2.2$ | $-16.6$ | $-57.3$ | $-19.4$ | $-77.5$ |
| L4 | $-54.2$ | $26.9$ | $-77.5$ | $-59.5$ | $26.9$ | $83.6$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $26.9$ | $70.1$ | $-59.8$ |
| A2 (K5) | $-26.9$ | $59.5$ | $83.6$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-70.1\ \mathrm{kN}$ | $0.00$ | $-64.8\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-26.9\ \mathrm{kN}$ | $0.00$ | $-26.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-101.3\ \mathrm{kNm}$ | $6.00$ | $59.8\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.11\ \mathrm{mm}$ | $4.12$ | $0.08\ \mathrm{mm}$ | $0.33$ |
| L2 | $N$ | $-47.4\ \mathrm{kN}$ | $0.00$ | $-15.0\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-37.3\ \mathrm{kN}$ | $11.70$ | $51.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-101.3\ \mathrm{kNm}$ | $0.00$ | $74.7\ \mathrm{kNm}$ | $6.80$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $22.45\ \mathrm{mm}$ | $6.42$ |
| L3 | $N$ | $-57.3\ \mathrm{kN}$ | $5.66$ | $-40.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-19.4\ \mathrm{kN}$ | $5.66$ | $-2.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-77.5\ \mathrm{kNm}$ | $5.66$ | $-16.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.92\ \mathrm{mm}$ | $3.22$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-59.5\ \mathrm{kN}$ | $6.00$ | $-54.2\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $26.9\ \mathrm{kN}$ | $0.00$ | $26.9\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-77.5\ \mathrm{kNm}$ | $0.00$ | $83.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.98\ \mathrm{mm}$ | $1.15$ | $1.46\ \mathrm{mm}$ | $4.62$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.42$ | $22.45$ | $521$ |
| L3 | $5.66$ | L3 | $3.22$ | $-3.92$ | $1442$ |
| L1 | $6.00$ | L1 | $4.12$ | $-3.11$ | $1932$ |
| L4 | $6.00$ | L4 | $4.62$ | $1.46$ | $4111$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-129.670$ | $129.670$ | $0.000$ | kN |
| $\sum M_0$ | $-916.941$ | $916.941$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Carico utile + Vento»

1 · Eigengewicht + 1 · Nutzlast + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -24.78 \\ -36.32 \\ 4.602 \\ -26.19 \\ 40.92 \\ 4.467 \\ -6.712 \\ 3.114 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.007842 \\ -7.501 \cdot 10^{-5} \\ -0.002908 \\ 0.009285 \\ -0.004200 \\ 0.002848 \\ 0.01333 \\ -7.143 \cdot 10^{-5} \\ -0.001502 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $7.84$ | $-0.08$ | $-2.908$ |
| K3 | $9.29$ | $-4.20$ | $2.848$ |
| K4 | $13.33$ | $-0.07$ | $-1.502$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-32.2$ | $3.8$ | $-18.6$ | $-26.9$ | $-7.6$ | $-29.9$ |
| L2 | $-16.3$ | $22.7$ | $-29.9$ | $-5.2$ | $-20.4$ | $-16.4$ |
| L3 | $-20.7$ | $-3.9$ | $-16.4$ | $-29.9$ | $-6.2$ | $-44.8$ |
| L4 | $-25.5$ | $16.8$ | $-44.8$ | $-30.8$ | $20.8$ | $68.0$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-3.8$ | $32.2$ | $18.6$ |
| A2 (K5) | $-20.8$ | $30.8$ | $68.0$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-32.2\ \mathrm{kN}$ | $0.00$ | $-26.9\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-7.6\ \mathrm{kN}$ | $6.00$ | $3.8\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-29.9\ \mathrm{kNm}$ | $6.00$ | $-14.8\ \mathrm{kNm}$ | $2.01$ |
| L1 | $w$ | $-2.02\ \mathrm{mm}$ | $3.18$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-16.3\ \mathrm{kN}$ | $0.00$ | $-5.2\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-20.4\ \mathrm{kN}$ | $11.70$ | $22.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-29.9\ \mathrm{kNm}$ | $0.00$ | $40.0\ \mathrm{kNm}$ | $6.17$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $13.12\ \mathrm{mm}$ | $6.02$ |
| L3 | $N$ | $-29.9\ \mathrm{kN}$ | $5.66$ | $-20.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-6.2\ \mathrm{kN}$ | $5.66$ | $-3.9\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-44.8\ \mathrm{kNm}$ | $5.66$ | $-16.4\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.07\ \mathrm{mm}$ | $3.05$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-30.8\ \mathrm{kN}$ | $6.00$ | $-25.5\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $16.8\ \mathrm{kN}$ | $0.00$ | $20.8\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-44.8\ \mathrm{kNm}$ | $0.00$ | $68.0\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.24\ \mathrm{mm}$ | $0.71$ | $1.65\ \mathrm{mm}$ | $4.33$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.02$ | $13.12$ | $892$ |
| L3 | $5.66$ | L3 | $3.05$ | $-3.07$ | $1844$ |
| L1 | $6.00$ | L1 | $3.18$ | $-2.02$ | $2970$ |
| L4 | $6.00$ | L4 | $4.33$ | $1.65$ | $3631$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-62.975$ | $62.975$ | $0.000$ | kN |
| $\sum M_0$ | $-548.427$ | $548.427$ | $0.000$ | kNm |

#### Combinazione «SLE raro: Carico utile + Neve + Vento»

1 · Eigengewicht + 1 · Nutzlast + 0.9 · Schnee + 0.6 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -55.97 \\ -93.51 \\ 4.602 \\ -63.05 \\ 94.33 \\ 4.467 \\ -12.38 \\ 6.895 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006519 \\ -1.820 \cdot 10^{-4} \\ -0.005117 \\ 0.01072 \\ -0.01218 \\ 0.006314 \\ 0.02256 \\ -1.516 \cdot 10^{-4} \\ -0.001928 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.52$ | $-0.18$ | $-5.117$ |
| K3 | $10.72$ | $-12.18$ | $6.314$ |
| K4 | $22.56$ | $-0.15$ | $-1.928$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-74.3$ | $-13.1$ | $18.1$ | $-69.0$ | $-24.5$ | $-94.9$ |
| L2 | $-46.6$ | $56.5$ | $-94.9$ | $-14.3$ | $-45.2$ | $-28.6$ |
| L3 | $-47.0$ | $-6.2$ | $-28.6$ | $-64.2$ | $-16.5$ | $-92.9$ |
| L4 | $-57.1$ | $33.7$ | $-92.9$ | $-62.4$ | $37.8$ | $121.6$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $13.1$ | $74.3$ | $-18.1$ |
| A2 (K5) | $-37.8$ | $62.4$ | $121.6$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.22$ | $27.95$ | $419$ |
| L3 | $5.66$ | L3 | $3.10$ | $-5.76$ | $983$ |
| L1 | $6.00$ | L1 | $3.76$ | $-3.97$ | $1512$ |
| L4 | $6.00$ | L4 | $4.44$ | $2.63$ | $2284$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-136.709$ | $136.709$ | $0.000$ | kN |
| $\sum M_0$ | $-1039.041$ | $1039.041$ | $0.000$ | kNm |

#### Combinazione «SLE frequente: solo carichi permanenti»

1 · Eigengewicht

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

#### Combinazione «SLE frequente: Neve»

1 · Eigengewicht + 0.583333 · Schnee

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -28.04 \\ -46.55 \\ 0 \\ -31.56 \\ 42.43 \\ 0 \\ -8.825 \\ 4.116 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001455 \\ -9.475 \cdot 10^{-5} \\ -0.001750 \\ 8.943 \cdot 10^{-4} \\ -0.006795 \\ 0.002822 \\ 0.007522 \\ -7.899 \cdot 10^{-5} \\ -2.730 \cdot 10^{-4} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.45$ | $-0.09$ | $-1.750$ |
| K3 | $0.89$ | $-6.79$ | $2.822$ |
| K4 | $7.52$ | $-0.08$ | $-0.273$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-40.0$ | $-14.3$ | $31.7$ | $-34.7$ | $-14.3$ | $-54.0$ |
| L2 | $-25.3$ | $27.7$ | $-54.0$ | $-7.9$ | $-20.0$ | $-9.1$ |
| L3 | $-21.5$ | $-1.3$ | $-9.1$ | $-30.2$ | $-10.0$ | $-41.1$ |
| L4 | $-28.5$ | $14.3$ | $-41.1$ | $-33.8$ | $14.3$ | $44.6$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $14.3$ | $40.0$ | $-31.7$ |
| A2 (K5) | $-14.3$ | $33.8$ | $44.6$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.41$ | $12.05$ | $972$ |
| L3 | $5.66$ | L3 | $3.21$ | $-2.12$ | $2670$ |
| L1 | $6.00$ | L1 | $4.12$ | $-1.67$ | $3598$ |
| L4 | $6.00$ | L4 | $4.61$ | $0.79$ | $7632$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-73.727$ | $73.727$ | $0.000$ | kN |
| $\sum M_0$ | $-519.317$ | $519.317$ | $0.000$ | kNm |

#### Combinazione «SLE frequente: Vento»

1 · Eigengewicht + 0.5 · Wind

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.543 \\ -12.78 \\ -15.04 \\ 3.835 \\ -10.60 \\ 20.82 \\ 3.723 \\ -3.118 \\ 0.6504 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.007228 \\ -3.430 \cdot 10^{-5} \\ -0.001879 \\ 0.007603 \\ -0.001111 \\ 0.001450 \\ 0.008640 \\ -3.299 \cdot 10^{-5} \\ -0.001205 \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $7.23$ | $-0.03$ | $-1.879$ |
| K3 | $7.60$ | $-1.11$ | $1.450$ |
| K4 | $8.64$ | $-0.03$ | $-1.205$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-16.2$ | $8.1$ | $-26.9$ | $-10.9$ | $-1.3$ | $-6.6$ |
| L2 | $-5.0$ | $9.7$ | $-6.6$ | $-1.4$ | $-10.5$ | $-11.2$ |
| L3 | $-10.2$ | $-3.1$ | $-11.2$ | $-13.7$ | $-0.9$ | $-22.7$ |
| L4 | $-10.3$ | $9.0$ | $-22.7$ | $-15.6$ | $12.4$ | $41.5$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-8.1$ | $16.2$ | $26.9$ |
| A2 (K5) | $-12.4$ | $15.6$ | $41.5$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-16.2\ \mathrm{kN}$ | $0.00$ | $-10.9\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-1.3\ \mathrm{kN}$ | $6.00$ | $8.1\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-26.9\ \mathrm{kNm}$ | $0.00$ | $-6.0\ \mathrm{kNm}$ | $5.15$ |
| L1 | $w$ | $-1.30\ \mathrm{mm}$ | $2.52$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-5.0\ \mathrm{kN}$ | $0.00$ | $-1.4\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-10.5\ \mathrm{kN}$ | $11.70$ | $9.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-11.2\ \mathrm{kNm}$ | $11.70$ | $20.8\ \mathrm{kNm}$ | $5.63$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $7.08\ \mathrm{mm}$ | $5.74$ |
| L3 | $N$ | $-13.7\ \mathrm{kN}$ | $5.66$ | $-10.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-3.1\ \mathrm{kN}$ | $0.00$ | $-0.9\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-22.7\ \mathrm{kNm}$ | $5.66$ | $-11.2\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-1.91\ \mathrm{mm}$ | $2.97$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-15.6\ \mathrm{kN}$ | $6.00$ | $-10.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $9.0\ \mathrm{kN}$ | $0.00$ | $12.4\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-22.7\ \mathrm{kNm}$ | $0.00$ | $41.5\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.05\ \mathrm{mm}$ | $0.43$ | $1.15\ \mathrm{mm}$ | $4.20$ |

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.74$ | $7.08$ | $1653$ |
| L3 | $5.66$ | L3 | $2.97$ | $-1.91$ | $2963$ |
| L1 | $6.00$ | L1 | $2.52$ | $-1.30$ | $4605$ |
| L4 | $6.00$ | L4 | $4.20$ | $1.15$ | $5235$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $20.530$ | $-20.530$ | $0.000$ | kN |
| $\sum F_z$ | $-31.802$ | $31.802$ | $0.000$ | kN |
| $\sum M_0$ | $-303.077$ | $303.077$ | $0.000$ | kNm |

#### Combinazione «SLE quasi permanente: solo carichi permanenti»

1 · Eigengewicht

**Vettore dei carichi (kN, kNm) e soluzione (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Spostamenti dei nodi**

| Nodi | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Sollecitazioni alle estremità delle aste**

| Asta | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Reazioni vincolari, agenti sulla struttura portante**

| Appoggio | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Valori estremi**

| Asta | Grandezza | minimo | $x\ [\mathrm{m}]$ | più grande | $x\ [\mathrm{m}]$ |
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

**Freccia dagli appoggi**

| Campata | $L\ [\mathrm{m}]$ | Asta | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Controllo dell’equilibrio (momento rispetto all’origine)**

|  | Carichi | Appoggio | Somma |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

### Rottura del terreno di fondazione: Fundament Stütze

**Angolo di attrito interno, caratteristico, «Ghiaia sabbiosa»**

$$
\varphi'_k = 32{}^{\circ}
$$

**Fattore parziale dell’angolo di attrito interno** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angolo di attrito interno, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

**Coesione, caratteristica, «Ghiaia sabbiosa»**

$$
c'_k = 0\,\mathrm{kPa}
$$

**Fattore parziale della coesione** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_c = 1.5
$$

**Coesione, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{0\,\mathrm{kPa}}{1.5} = 0\,\mathrm{kPa}
$$

**Carico volumico del terreno, senza fattore parziale, «Ghiaia sabbiosa»** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico del terreno sciolto sotto l’acqua sotterranea, saturo, «Ghiaia sabbiosa»** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_g = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico dell’acqua sotterranea, «Acqua»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico del terreno immerso**

$$
\gamma' = \gamma_g - \gamma_w = 22\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 12\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Sovraccarico permanente accanto alla fondazione** *(cap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Larghezza della fondazione**

$$
b = 2\,\mathrm{m}
$$

**Lunghezza della fondazione**

$$
L = 2.5\,\mathrm{m}
$$

**Profondità del livello della falda più alto sotto il terreno** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 5\,\mathrm{m}
$$

**Profondità del piano di posa della fondazione sotto il terreno**

$$
t = 1.2\,\mathrm{m}
$$

**Inclinazione del piano di posa della fondazione**

$$
\alpha = 0{}^{\circ}
$$

**Inclinazione del terreno**

$$
\beta = 0{}^{\circ}
$$

**Coefficiente di resistenza per la rottura del terreno di fondazione e lo scorrimento** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Rottura del terreno di fondazione

**Formula estesa della capacità portante** *(cap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

> **Nota:** Taglio generale. Sotto plinti e fondazioni nastriformi, piastre flessibili e opere senza rigidezza sufficiente, il libro consiglia di assumere un taglio locale o di calcolare con una larghezza di circa b/2: lì il terreno sciolto può rompersi su entrambi i lati contemporaneamente (cap. 9.2.7).

#### Fattori di capacità portante

**Fattore di capacità portante del sovraccarico laterale** *(cap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 27.51{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) = 13.95
$$

**Fattore di capacità portante della coesione** *(cap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{13.95 - 1}{\tan 27.51{}^{\circ}} = 24.86
$$

**Fattore di capacità portante del peso della massa scivolante** *(cap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(13.95 - 1\right) \cdot \tan 27.51{}^{\circ} = 12.14
$$

#### Massa scivolante e acqua sotterranea

**Estensione della massa scivolante** *(cap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 27.51{}^{\circ}} \\
  &= 7.47\,\mathrm{m}
\end{aligned}
$$

**Profondità della massa scivolante** *(cap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 27.51{}^{\circ}}{2 \cos\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \tan 27.51{}^{\circ}} \\
  &= 2.92\,\mathrm{m}
\end{aligned}
$$

> **Ipotesi:** Il terreno è omogeneo fino a H\_Gl sotto il piano di posa della fondazione, come presuppone il libro (cap. 9.2.10). In presenza di strati, SIA 267:2013, 8.4.4.1, ammette valori mediati con prudenza sugli strati interessati dalla rottura.

**Sovrapressione litostatica alla quota del piano di posa della fondazione, acqua sotterranea più profonda** *(cap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed} = 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.2\,\mathrm{m} + 0\,\mathrm{kPa} = 25.2\,\mathrm{kPa}
$$

**Distanza dell’acqua sotterranea sotto il piano di posa della fondazione** *(cap. 9.2.8)*

$$
T = t_1 - t = 5\,\mathrm{m} - 1.2\,\mathrm{m} = 3.8\,\mathrm{m}
$$

**Caso 3: acqua sotterranea più in basso della massa scivolante**

$$
T = 3.8\,\mathrm{m} \quad \ge \quad H_{Gl} = 2.92\,\mathrm{m}
$$

**Carico volumico nella massa scivolante, sopra falda** *(cap. 9.2.8)*

$$
\gamma_G = \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Forma, profondità, terreno e base

**Fattore di forma della coesione** *(cap. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \frac{13.95}{24.86} = 1.45
$$

**Fattore di forma del sovraccarico laterale** *(cap. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \tan 27.51{}^{\circ} = 1.42
$$

**Fattore di forma del peso della massa scivolante** *(cap. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L} = 1 - 0.4 \cdot \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} = 0.68
$$

**Misura angolare della profondità di incastro, in gradi** *(cap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1.2\,\mathrm{m}}{2\,\mathrm{m}} = 31{}^{\circ}
$$

**Fattore di profondità della coesione** *(cap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 31 = 1.22 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di profondità del sovraccarico laterale** *(cap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 27.51{}^{\circ} \cdot \left(1 - \sin 27.51{}^{\circ}\right)^{2} \cdot 31 \\
  &= 1.16 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Fattore di profondità del peso della massa scivolante** *(cap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Fattore di inclinazione del terreno della coesione** *(cap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Fattore di inclinazione del terreno del sovraccarico e della massa scivolante** *(cap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Per il peso della massa scivolante vale lo stesso fattore: g\_γ = g\_q.

**Fattore di inclinazione della base della coesione** *(cap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Fattore di inclinazione della base del sovraccarico laterale** *(cap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di inclinazione della base del peso della massa scivolante** *(cap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Ipotesi:** b\_γ con tan φ come nella tabella 9.2.18 – il testo del capitolo riporta tan α; la tabella e la formula di b\_q usano tan φ.

#### Rottura del terreno di fondazione – Tragsicherheit

**Inclinazione del carico** *(cap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{150\,\mathrm{kN}}{1500\,\mathrm{kN}} = 5.7{}^{\circ}
$$

**Fattore di inclinazione del carico del sovraccarico laterale** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.77
\end{aligned}
$$

**Fattore di inclinazione del carico della coesione** *(cap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.77 - \frac{1 - 0.77}{13.95 - 1} = 0.76
$$

**Fattore di inclinazione del carico del peso della massa scivolante** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.7
\end{aligned}
$$

**Tensione di rottura sul piano di posa della fondazione** *(cap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 0\,\mathrm{kPa} \cdot 24.86 \cdot 1.45 \cdot 1.22 \cdot 0.76 \cdot 1 \cdot 1 + 25.2\,\mathrm{kPa} \cdot 13.95 \cdot 1.42 \cdot 1.16 \cdot 0.77 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2\,\mathrm{m} \cdot 12.14 \cdot 0.68 \cdot 1 \cdot 0.7 \cdot 1 \cdot 1 \\
  &= 568.8\,\mathrm{kPa}
\end{aligned}
$$

**Resistenza alla rottura del terreno di fondazione** *(cap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R} = \frac{\max\left[0;\ 568.8\,\mathrm{kPa}\right] \cdot 2\,\mathrm{m} \cdot 2.5\,\mathrm{m}}{1.2} = 2369.8\,\mathrm{kN}
$$

**Azione rispetto alla resistenza**

$$
N_{Ed} = 1500\,\mathrm{kN} \quad \le \quad N_{Rd} = 2369.8\,\mathrm{kN}
$$

**Grado di conformità**

$$
\alpha_{eff,GB,\text{Tragsicherheit}} = \frac{N_{Rd}}{N_{Ed}} = \frac{2369.8\,\mathrm{kN}}{1500\,\mathrm{kN}} = 1.58 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Attrito alla base rispetto all’angolo di attrito interno, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Scorrimento

**Attrito alla base, valore caratteristico** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 32{}^{\circ};\ 35^\circ\right] = 32{}^{\circ}
$$

**Attrito alla base, valore di dimensionamento** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

#### Scorrimento – Tragsicherheit

**Resistenza allo scorrimento** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{1500\,\mathrm{kN} \cdot \tan 27.51{}^{\circ}}{1.2} = 650.9\,\mathrm{kN}
$$

**Azione rispetto alla resistenza**

$$
T_{Ed} = 150\,\mathrm{kN} \quad \le \quad T_{Rd} = 650.9\,\mathrm{kN}
$$

**Grado di conformità**

$$
\alpha_{eff,GL,\text{Tragsicherheit}} = \frac{T_{Rd}}{T_{Ed}} = \frac{650.9\,\mathrm{kN}}{150\,\mathrm{kN}} = 4.34 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Ribaltamento della fondazione

> **Ipotesi:** La combinazione vale insieme per la rottura del terreno di fondazione, lo scorrimento e il ribaltamento. Per il ribaltamento va formata secondo il tipo 1 (SIA 260:2013, tabella 1): con valori secondo il tipo 2, per esempio N con 1.35·G, lo sforzo normale stabilizzante sarebbe troppo grande.

#### Ribaltamento – Tragsicherheit

Senza momento il carico è centrato → nessuna verifica.

### Cedimento: Fundament Stütze

**Larghezza della fondazione**

$$
B = 2\,\mathrm{m}
$$

**Lunghezza della fondazione**

$$
L = 2.5\,\mathrm{m}
$$

**Pressione da ricarico** *(cap. 8.5)*

$$
q_W = 24\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione da primo carico** *(cap. 8.5)*

$$
q_E = 196\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Cedimento ammissibile, da stabilire per ogni opera** *(SIA 267:2013, 8.5.4.1; cap. 8.12)*

$$
s_{zul} = 25\,\mathrm{mm}
$$

**Spessore massimo di uno strato parziale** *(cap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Spessore di Strato 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Valore M\_E di Strato 1, primo carico, «Ghiaia sabbiosa»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valore M\_E di Strato 1, ricarico, «Ghiaia sabbiosa»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Spessore di Strato 2**

$$
d_{2} = 3\,\mathrm{m}
$$

**Valore M\_E di Strato 2, primo carico, «Limo argilloso»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,2} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valore M\_E di Strato 2, ricarico, «Limo argilloso»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,2} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Spessore di Strato 3**

$$
d_{3} = 4\,\mathrm{m}
$$

**Valore M\_E di Strato 3, primo carico, «Morena»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,3} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valore M\_E di Strato 3, ricarico, «Morena»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,3} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Cedimento

**Cedimento di uno strato parziale** *(cap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Fattore d’influenza sotto il punto K

Fondazione rigida: si calcola nel punto caratteristico K – lì il carico flessibile cede quanto cede in media la fondazione rigida.

**Distanza del punto K dall’angolo, lungo L** *(cap. 8.10, figura 8.15)*

$$
x_K = 0.13 \cdot L = 0.13 \cdot 2.5\,\mathrm{m} = 0.33\,\mathrm{m}
$$

**Distanza del punto K dall’angolo, lungo B** *(cap. 8.10, figura 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Fattore d’influenza secondo Boussinesq alla profondità z: i quattro rettangoli che si incontrano nel punto** *(cap. 3.7, figura 3.15; allegato, tabella A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

#### Strati parziali

Ogni strato in strati parziali di uguale spessore di al massimo Δz\_max = 0.5 m; J al limite superiore e inferiore, mediato (cap. 8.3, tabella 8.4). z a partire dal piano di posa della fondazione.

**Cedimento per strato parziale**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $0.00$ | $0.50$ | $1.000$ | $0.654$ | $0.827$ | $0.06$ | $1.35$ |
| Ghiaia sabbiosa | $0.50$ | $1.00$ | $0.654$ | $0.438$ | $0.546$ | $0.04$ | $0.89$ |
| Ghiaia sabbiosa | $1.00$ | $1.50$ | $0.438$ | $0.332$ | $0.385$ | $0.03$ | $0.63$ |
| Ghiaia sabbiosa | $1.50$ | $2.00$ | $0.332$ | $0.260$ | $0.296$ | $0.02$ | $0.48$ |
| Limo argilloso | $2.00$ | $2.50$ | $0.260$ | $0.206$ | $0.233$ | $0.06$ | $1.52$ |
| Limo argilloso | $2.50$ | $3.00$ | $0.206$ | $0.166$ | $0.186$ | $0.05$ | $1.22$ |
| Limo argilloso | $3.00$ | $3.50$ | $0.166$ | $0.135$ | $0.150$ | $0.04$ | $0.98$ |
| Limo argilloso | $3.50$ | $4.00$ | $0.135$ | $0.111$ | $0.123$ | $0.03$ | $0.80$ |
| Limo argilloso | $4.00$ | $4.50$ | $0.111$ | $0.093$ | $0.102$ | $0.03$ | $0.67$ |
| Limo argilloso | $4.50$ | $5.00$ | $0.093$ | $0.078$ | $0.085$ | $0.02$ | $0.56$ |
| Morena | $5.00$ | $5.50$ | $0.078$ | $0.067$ | $0.072$ | $0.00$ | $0.07$ |
| Morena | $5.50$ | $6.00$ | $0.067$ | $0.057$ | $0.062$ | $0.00$ | $0.06$ |
| Morena | $6.00$ | $6.50$ | $0.057$ | $0.050$ | $0.054$ | $0.00$ | $0.05$ |
| Morena | $6.50$ | $7.00$ | $0.050$ | $0.044$ | $0.047$ | $0.00$ | $0.05$ |
| Morena | $7.00$ | $7.50$ | $0.044$ | $0.039$ | $0.041$ | $0.00$ | $0.04$ |
| Morena | $7.50$ | $8.00$ | $0.039$ | $0.034$ | $0.036$ | $0.00$ | $0.04$ |
| Morena | $8.00$ | $8.50$ | $0.034$ | $0.031$ | $0.032$ | $0.00$ | $0.03$ |
| Morena | $8.50$ | $9.00$ | $0.031$ | $0.028$ | $0.029$ | $0.00$ | $0.03$ |

**Cedimento per strato**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $0.00$ | $2.00$ | $180.0$ | $60.0$ | $0.14$ | $3.36$ | $3.49$ |
| Limo argilloso | $2.00$ | $5.00$ | $45.0$ | $15.0$ | $0.23$ | $5.75$ | $5.98$ |
| Morena | $5.00$ | $9.00$ | $250.0$ | $100.0$ | $0.02$ | $0.37$ | $0.38$ |

Alla base dello strato più profondo, z = 9.00 m sotto il piano di posa della fondazione, arriva ancora J = 0.028 della pressione; al di sotto il terreno di fondazione è considerato incomprimibile (cap. 8.4).

#### Cedimento rispetto al cedimento ammissibile

**Cedimento da ricarico** *(cap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.4\,\mathrm{mm}
$$

**Cedimento da primo carico** *(cap. 8.5)*

$$
s_E = \sum \Delta s_E = 9.5\,\mathrm{mm}
$$

**Cedimento** *(cap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.4\,\mathrm{mm} + 9.5\,\mathrm{mm} = 9.9\,\mathrm{mm}
$$

**Cedimento rispetto al cedimento ammissibile**

$$
s = 9.9\,\mathrm{mm} \quad \le \quad s_{zul} = 25\,\mathrm{mm}
$$

**Grado di conformità**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{25\,\mathrm{mm}}{9.9\,\mathrm{mm}} = 2.54 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Palo: Pfahl Stütze

**Diametro del palo** *(SIA 267:2013, 9.5.2.4.7)*

$$
D = 900\,\mathrm{mm}
$$

**Lunghezza del palo**

$$
L = 12\,\mathrm{m}
$$

**Profondità della testa del palo sotto la superficie del terreno**

$$
t_K = 1.5\,\mathrm{m}
$$

**Profondità del livello della falda più alto sotto il terreno** *(SIA 267:2013, 4.2.2.3)*

$$
t_w = 3\,\mathrm{m}
$$

**Fattore di conversione della resistenza esterna** *(SIA 267:2013, 9.5.2.2.5, (48))*

$$
\eta_a = 0.7
$$

**Spessore di Strato 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Carico volumico di Strato 1 sopra l’acqua sotterranea, «Riporto»**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 1 sotto l’acqua sotterranea, «Riporto»**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 1, caratteristico, «Riporto»**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Coesione di Strato 1, caratteristica, «Riporto»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Modulo di rigidezza di Strato 1, caratteristico, «Riporto»**

$$
E_{s,k,1} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Attrito laterale in Strato 1, caratteristico**

$$
q_{s,k,1} = 0\,\mathrm{kPa}
$$

**Spessore di Strato 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Carico volumico di Strato 2 sopra l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 2 sotto l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 2, caratteristico, «Ghiaia sabbiosa»**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Coesione di Strato 2, caratteristica, «Ghiaia sabbiosa»**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Modulo di rigidezza di Strato 2, caratteristico, «Ghiaia sabbiosa»**

$$
E_{s,k,2} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Coefficiente di spinta delle terre sul fusto in Strato 2** *(cap. 12.5)*

$$
K_{2} = 0.44
$$

**Attrito palo–terreno in Strato 2, come quota di φ'\_k** *(cap. 12.5)*

$$
k_{\delta,2} = 1
$$

**Spessore di Strato 3**

$$
d_{3} = 15\,\mathrm{m}
$$

**Carico volumico di Strato 3 sopra l’acqua sotterranea, «Morena»**

$$
\gamma_{3} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 3 sotto l’acqua sotterranea, «Morena»**

$$
\gamma_{g,3} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 3, caratteristico, «Morena»**

$$
\varphi'_{k,3} = 36{}^{\circ}
$$

**Coesione di Strato 3, caratteristica, «Morena»**

$$
c'_{k,3} = 5\,\mathrm{kPa}
$$

**Modulo di rigidezza di Strato 3, caratteristico, «Morena»**

$$
E_{s,k,3} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Coefficiente di spinta delle terre sul fusto in Strato 3** *(cap. 12.5)*

$$
K_{3} = 0.41
$$

**Attrito palo–terreno in Strato 3, come quota di φ'\_k** *(cap. 12.5)*

$$
k_{\delta,3} = 1
$$

**Carico volumico dell’acqua sotterranea, «Acqua»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### Resistenza esterna

#### Fusto

**Perimetro del palo**

$$
U = \pi \cdot D = \pi \cdot 900\,\mathrm{mm} = 2.827\,\mathrm{m}
$$

**Tensione efficace dovuta al peso del terreno sciolto soprastante, per strato con γ sopra l’acqua sotterranea e con γ\_g al di sotto** *(cap. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Attrito laterale drenato, σ'\_v al centro del tratto** *(cap. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

Il fusto va dalla testa a 1.50 m fino al piede a 13.50 m sotto la superficie del terreno; un tratto per strato, diviso al livello della falda. Sopra la testa il terreno agisce solo come sovraccarico.

**Attrito laterale per tratto**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $h\ [\mathrm{m}]$ | $\sigma'_v\ [\mathrm{kPa}]$ | $q_{s,k}\ [\mathrm{kPa}]$ | $h \cdot q_{s,k}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $0.50$ | – | $0.0$ | $0.0$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $1.00$ | $48.5$ | $13.3$ | $13.3$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $5.00$ | $89.0$ | $24.5$ | $122.3$ |
| 3: Moräne | $8.00$ | $13.50$ | $5.50$ | $154.8$ | $46.1$ | $253.5$ |

**Resistenza del fusto** *(cap. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k} = 2.827\,\mathrm{m} \cdot 389.2\,\mathrm{kN}/\mathrm{m} = 1100\,\mathrm{kN}
$$

#### Piede

**Area del piede**

$$
A_b = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 0.636\,\mathrm{m}^{2}
$$

Il piede si trova 13.50 m sotto la superficie del terreno nello strato 3, Morena; esso prosegue ancora 9.50 m più in basso.

> **Ipotesi:** Lo strato sotto il piede è abbastanza spesso perché il piede non lo punzoni – il presupposto della resistenza alla punta (cap. 12.5).

Taglio locale: prima che il terreno al piede si rompa del tutto, il palo dovrebbe cedere fortemente. Per questo contano solo 2/3 di φ'\_k e c'\_k (cap. 9.2.7, 12.5).

> **Ipotesi:** Il libro non prevede poi alcuna ulteriore sicurezza sulla resistenza alla punta; qui valgono comunque η\_a e γ\_M,a della norma. X viene letto con φ'\_k, non con i suoi 2/3 – entrambi per impostazione, non verificati nella norma.

**Angolo di attrito interno per il taglio locale** *(cap. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3} = \tfrac{2}{3} \cdot 36{}^{\circ} = 24{}^{\circ}
$$

**Coesione per il taglio locale** *(cap. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3} = \tfrac{2}{3} \cdot 5\,\mathrm{kPa} = 3.3\,\mathrm{kPa}
$$

**Fattore di capacità portante del sovraccarico laterale** *(cap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi^{*}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi^{*}}{2}\right) = e^{\pi \tan 24{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{24{}^{\circ}}{2}\right) = 9.6
$$

**Fattore di capacità portante della coesione** *(cap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi^{*}} = \frac{9.6 - 1}{\tan 24{}^{\circ}} = 19.32
$$

**Penetrazione nello strato al piede** *(cap. 12.4, figura 12.3)*

$$
h = z_F - z_{o,3} = 13.5\,\mathrm{m} - 8\,\mathrm{m} = 5.5\,\mathrm{m}
$$

**Fattore di forma e di profondità, letto in funzione di φ'\_k e h/D** *(cap. 12.5, figura 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right) = X\left(36{}^{\circ}, \tfrac{5.5\,\mathrm{m}}{900\,\mathrm{mm}}\right) = 2.63
$$

**Tensione efficace al piede** *(cap. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u = 190.5\,\mathrm{kPa}
$$

**Resistenza alla punta, drenata** *(cap. 12.5, figura 12.4)*

$$
\begin{aligned}
  q_{b,k} &= \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X \\
  &= \left(3.3\,\mathrm{kPa} \cdot 19.32 + 190.5\,\mathrm{kPa} \cdot 9.6\right) \cdot 2.63 \\
  &= 4979\,\mathrm{kPa}
\end{aligned}
$$

**Resistenza al piede** *(cap. 12.5, figura 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k} = 0.636\,\mathrm{m}^{2} \cdot 4979\,\mathrm{kPa} = 3168\,\mathrm{kN}
$$

#### Resistenza esterna caratteristica

**Resistenza esterna a compressione, caratteristica** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k} = 3168\,\mathrm{kN} + 1100\,\mathrm{kN} = 4268\,\mathrm{kN}
$$

**Resistenza esterna a trazione, caratteristica: solo il fusto** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k} = 1100\,\mathrm{kN}
$$

> **Ipotesi:** A trazione porta solo il fusto, con lo stesso attrito laterale che a compressione – per impostazione, non verificato nella norma. Un palo a trazione deve portare la forza di trazione su tutta la sua lunghezza (SIA 267:2013, 9.5.3.4.2).

#### Valore di dimensionamento a compressione

> **Ipotesi:** η\_a è il valore limite per «Calcolo». Il valore limite vale se R\_a,k è determinato in modo molto affidabile; altrimenti η\_a è minore (SIA 267:2013, 9.5.2.2.6).

**Coefficiente di resistenza a compressione** *(SIA 267:2013, 9.5.2.2.4, (43))*

$$
\gamma_{M,a} = 1.3
$$

**Resistenza esterna a compressione, valore di dimensionamento** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 4268\,\mathrm{kN}}{1.3} = 2298\,\mathrm{kN}
$$

#### Valore di dimensionamento a trazione

**Coefficiente di resistenza a trazione** *(SIA 267:2013, 9.5.2.2.4, (44))*

$$
\gamma_{M,a} = 1.6
$$

**Resistenza esterna a trazione, valore di dimensionamento** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d,Z} = \frac{\eta_a \cdot R_{a,k,Z}}{\gamma_{M,a}} = \frac{0.7 \cdot 1100\,\mathrm{kN}}{1.6} = 481\,\mathrm{kN}
$$

#### Resistenza esterna – Tragsicherheit

**Azione rispetto alla resistenza a compressione**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{a,d} = 2298\,\mathrm{kN}
$$

**Grado di conformità**

$$
\alpha_{eff,a,\text{Tragsicherheit}} = \frac{R_{a,d}}{N_{Ed}} = \frac{2298\,\mathrm{kN}}{2000\,\mathrm{kN}} = 1.15 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Numero di barre longitudinali**

$$
n = 12
$$

**Diametro della barra longitudinale**

$$
\varnothing_l = 20\,\mathrm{mm}
$$

**Copriferro della spirale**

$$
c = 75\,\mathrm{mm}
$$

**Diametro della spirale**

$$
\varnothing_w = 10\,\mathrm{mm}
$$

**Passo della spirale** *(SIA 267:2013, 9.6.3.2.4)*

$$
s_w = 150\,\mathrm{mm}
$$

**Fattore di conversione della resistenza interna** *(SIA 267:2013, 9.5.2.4.4, (51); 9.5.2.4.9)*

$$
\eta_i = 0.8
$$

### Resistenza interna

Va inserita la sezione minima lungo il palo (SIA 267:2013, 9.5.2.4.5).

#### Sezione

**Area della sezione del palo** *(SIA 267:2013, 9.5.2.4.7)*

$$
A_c = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 636173\,\mathrm{mm}^{2}
$$

**Area dell’armatura longitudinale**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4} = 12 \cdot \frac{\pi \cdot \left(20\,\mathrm{mm}\right)^{2}}{4} = 3770\,\mathrm{mm}^{2}
$$

**Raggio del cerchio su cui si trovano le barre longitudinali**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2} = \frac{900\,\mathrm{mm}}{2} - 75\,\mathrm{mm} - 10\,\mathrm{mm} - \frac{20\,\mathrm{mm}}{2} = 355\,\mathrm{mm}
$$

Le 12 barre sono distribuite uniformemente su questo cerchio; esse sostituiscono il calcestruzzo in cui si trovano.

**Legame costitutivo C30/37, Valori di dimensionamento: coefficiente della parabola** *(SIA 262:2025, 4.2.1.6, (27); limite inferiore 1 per impostazione)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Legame costitutivo C30/37, Valori di dimensionamento: Calcestruzzo, parabola-rettangolo** *(SIA 262:2025, 4.2.1.5, figura 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{oltre la deformazione specifica ultima a compressione}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{trazione, fessurato}) \end{cases}
$$

**Legame costitutivo C30/37, Valori di dimensionamento: Valori del calcestruzzo**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Legame costitutivo B500B, Valori di dimensionamento: Acciaio, bilineare** *(SIA 262:2025, 4.2.2.2, figura 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{oltre l’allungamento a rottura}) \end{cases}
$$

**Legame costitutivo B500B, Valori di dimensionamento: Valori dell’acciaio**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

#### Resistenza del materiale a compressione

**Deformazione specifica a rottura a compressione, uniforme sulla sezione**

$$
\varepsilon = -2\,\text{‰}
$$

**Tensione nell’acciaio a compressione, in valore assoluto**

$$
\sigma_s = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Tensione nel calcestruzzo a compressione, in valore assoluto**

$$
\sigma_c = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Resistenza del materiale a compressione: calcestruzzo senza le barre, più le barre** *(SIA 267:2013, 9.5.2.4.2)*

$$
\begin{aligned}
  R_{mat,d} &= \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s \\
  &= \left(636173\,\mathrm{mm}^{2} - 3770\,\mathrm{mm}^{2}\right) \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} + 3770\,\mathrm{mm}^{2} \cdot 400\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 14156\,\mathrm{kN}
\end{aligned}
$$

#### Resistenza del materiale a trazione

**Deformazione specifica a rottura a trazione, uniforme sulla sezione**

$$
\varepsilon = 45\,\text{‰}
$$

**Tensione nell’acciaio a trazione, in valore assoluto**

$$
\sigma_s = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

A trazione il calcestruzzo non porta nulla.

**Resistenza del materiale a trazione: solo l’acciaio** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s = 3770\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 1639\,\mathrm{kN}
$$

#### Valore di dimensionamento

**Resistenza interna a compressione, valore di dimensionamento** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d} = 0.8 \cdot 14156\,\mathrm{kN} = 11325\,\mathrm{kN}
$$

**Resistenza interna a trazione, valore di dimensionamento** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d,Z} = \eta_i \cdot R_{mat,d,Z} = 0.8 \cdot 1639\,\mathrm{kN} = 1311\,\mathrm{kN}
$$

> **Nota:** L’instabilità flessionale non è verificata. Un palo snello, non o solo debolmente trattenuto lateralmente dal terreno – in terreno molto molle, libero sopra la superficie del terreno –, può sbandare (SIA 267:2013, 9.5.1.1).

#### Resistenza interna – Tragsicherheit

**Azione rispetto alla resistenza a compressione**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{i,d} = 11325\,\mathrm{kN}
$$

**Grado di conformità**

$$
\alpha_{eff,i,\text{Tragsicherheit}} = \frac{R_{i,d}}{N_{Ed}} = \frac{11325\,\mathrm{kN}}{2000\,\mathrm{kN}} = 5.66 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Fattore di conversione della resistenza esterna trasversale** *(SIA 267:2013, 9.5.2.3.2; 9.5.2.2.5, (48))*

$$
\eta_{a,tr} = 0.7
$$

**Profondità sotto la superficie del terreno fino alla quale la fondazione elastica trasversale cresce da zero** *(SIA 267:2013, 9.5.4.5)*

$$
t_{red} = 2\,\mathrm{m}
$$

### Rigidezza

#### Sezione

> **Ipotesi:** Il calcestruzzo non fessurato e senza l’armatura, con E\_cm – per impostazione, non verificato nella norma. Fessurato, il palo è più cedevole: gli spostamenti aumentano, i momenti diminuiscono leggermente.

**Rigidezza assiale del palo**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 21388\,\mathrm{MN}
$$

**Rigidezza flessionale del palo**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{4}}{64} = 1082.8\,\mathrm{MNm}^{2}
$$

#### Fondazione elastica

**Molla sul fusto per metro di palo, per i pali trivellati** *(cap. 12.8, figura 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Fondazione elastica trasversale, per metro di palo** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Fondazione elastica trasversale ridotta vicino alla superficie del terreno, z dalla superficie del terreno** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

> **Ipotesi:** La norma non dice come la fondazione elastica diminuisca vicino alla superficie del terreno; qui lineare da zero in superficie fino al valore pieno in t\_red – per impostazione, non verificato nella norma. In superficie il terreno non trattiene il palo (cap. 12.10, figura 12.14).

**Molle per strato, caratteristiche, senza riduzione**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $E_{s,k}\ [\mathrm{MN/m^2}]$ | $k_l\ [\mathrm{MN/m^2}]$ | $k_s\ [\mathrm{MN/m^3}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $10$ | $0.0$ | $11.1$ |
| 2: Kies, sandig | $2.00$ | $8.00$ | $60$ | $71.3$ | $66.7$ |
| 3: Moräne | $8.00$ | $13.50$ | $120$ | $142.5$ | $133.3$ |

Strato 1: l’attrito laterale è inserito pari a zero, il fusto lì non porta – nemmeno una molla assiale. Cassan conta solo lo strato in cui il palo porta (cap. 12.8, figura 12.9).

**Molla al piede, nello strato 3: A\_b · R / D con R = 4.5 · E\_s,k** *(cap. 12.8, figura 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4} = \frac{\pi \cdot 900\,\mathrm{mm} \cdot 4.5 \cdot 120\,\mathrm{MN}/\mathrm{m}^{2}}{4} = 381.7\,\mathrm{MN}/\mathrm{m}
$$

Il piede lavora solo a compressione: a trazione non ha alcuna molla.

#### Molle in testa

**Asta su una fondazione elastica: in senso assiale il cedimento w, in senso trasversale lo spostamento y** *(cap. 12.8, figura 12.9; cap. 12.10, figura 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

Risolto con elementi finiti: nodi a ogni limite di strato e a t\_red, equidistanti nel mezzo, con funzioni di forma lineari in senso assiale e cubiche in senso trasversale; la fondazione elastica ridotta cresce linearmente in ogni elemento. Con il modulo di rigidezza caratteristico (SIA 267:2013, 5.3.2.8), sotto un carico di prova di 1 MN in testa – il sistema è lineare, ogni carico dà la stessa molla.

**Lunghezza degli elementi, al massimo**

$$
\Delta z = 0.1\,\mathrm{m}
$$

**Cedimento della testa sotto 1 MN compressione**

$$
w_0 = 0.913\,\mathrm{mm}
$$

**Molla assiale a compressione** *(cap. 12.8, figura 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0} = \frac{1\,\mathrm{MN}}{0.913\,\mathrm{mm}} = 1095\,\mathrm{MN}/\mathrm{m}
$$

**Cedimento della testa sotto 1 MN trazione**

$$
w_{0,Z} = 1.069\,\mathrm{mm}
$$

**Molla assiale a trazione** *(cap. 12.8, figura 12.9)*

$$
k_{v,Z} = \frac{1\,\mathrm{MN}}{w_{0,Z}} = \frac{1\,\mathrm{MN}}{1.069\,\mathrm{mm}} = 936\,\mathrm{MN}/\mathrm{m}
$$

**Spostamento della testa libera di ruotare sotto H = 1 MN**

$$
y_0 = 15.092\,\mathrm{mm}
$$

**Molla trasversale, testa libera di ruotare** *(cap. 12.10, figura 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0} = \frac{1\,\mathrm{MN}}{15.092\,\mathrm{mm}} = 66.26\,\mathrm{MN}/\mathrm{m}
$$

**Spostamento della testa incastrata sotto H = 1 MN**

$$
y_{0,E} = 6.67\,\mathrm{mm}
$$

**Momento in testa incastrata sotto H = 1 MN**

$$
M_{0,E} = -1.663\,\mathrm{MNm}
$$

**Molla trasversale, testa incastrata** *(cap. 12.10, figura 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}} = \frac{1\,\mathrm{MN}}{6.67\,\mathrm{mm}} = 149.93\,\mathrm{MN}/\mathrm{m}
$$

**Accoppiamento: il momento in testa incastrata per spostamento unitario** *(cap. 12.10, figura 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}} = \frac{-1.663\,\mathrm{MNm}}{6.67\,\mathrm{mm}} = -249.35\,\mathrm{MN}
$$

**Molla rotazionale, testa non spostata: da k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h} = \frac{\left(-249.35\,\mathrm{MN}\right)^{2}}{149.93\,\mathrm{MN}/\mathrm{m} - 66.26\,\mathrm{MN}/\mathrm{m}} = 743.14\,\mathrm{MNm}/\mathrm{rad}
$$

K\_HH, K\_HM e K\_MM formano la matrice di rigidezza della testa: H = K\_HH · y + K\_HM · θ, M = K\_HM · y + K\_MM · θ. Il momento ruota nello stesso verso di H quando agisce sopra la testa; K\_HM è quindi negativo.

#### Deformazioni e sollecitazioni per combinazione

**Modulo di rigidezza per la sicurezza strutturale: qui una rigidezza troppo bassa porta alla rottura** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

> **Ipotesi:** γ\_E = 1.5 è il valore minimo ammesso dalla norma; essa lo richiede fissato caso per caso – per impostazione, non verificato nella norma.

> **Ipotesi:** Assiale e trasversale separati: lo sforzo normale non amplifica la flessione. Se l’effetto non cresce in proporzione al carico, ad esempio per effetti del secondo ordine, la norma richiede un’indagine specifica (SIA 267:2013, 9.5.3.4.3) – qui per impostazione, non verificato nella norma, senza di essa.

**Assiale: cedimento della testa e forza al piede**

| Combinazione | $N_{Ed}\ [\mathrm{kN}]$ | $w_0\ [\mathrm{mm}]$ | $N_b\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| Tragsicherheit | $2000$ | $2.46$ | $436$ |

**Trasversale: in testa e i valori massimi lungo la profondità, z dalla superficie del terreno**

| Combinazione | $H_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | $y_0\ [\mathrm{mm}]$ | $\theta_0\ [\mathrm{mrad}]$ | $M_{max}\ [\mathrm{kNm}]$ | $z\ [\mathrm{m}]$ | $\vert V\vert _{max}\ [\mathrm{kN}]$ | $\vert p\vert _{max}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tragsicherheit | $100.0$ | $0.0$ | $1.99$ | $0.60$ | $132.6$ | $4.10$ | $100.0$ | $75$ |

### Resistenza esterna trasversale

#### Spinta passiva

**Spinta delle terre drenata, passiva davanti e attiva dietro: tensioni efficaci, senza attrito sul palo** *(cap. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Spinta passiva per metro di palo: davanti al palo stretto, su una larghezza tripla** *(cap. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

> **Ipotesi:** Dietro, il terreno spinge attivamente dove e\_a è positivo, altrimenti si apre un distacco; entrambe le pressioni agiscono su 3 · D – per impostazione, non verificato nella norma. Il libro indica questa larghezza per la pressione passiva davanti a una trave stretta. Così, in condizioni non drenate, σ\_v si annulla tra davanti e dietro, e p\_E,k non cresce senza limite con la profondità.

**Spinta passiva sul palo, caratteristica, z dalla superficie del terreno – suddivisa agli strati, all’acqua e dove e\_a si annulla**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $p_{E,k,o}\ [\mathrm{kN/m}]$ | $p_{E,k,u}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $205$ | $274$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $302$ | $470$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $470$ | $947$ |
| 3: Moräne | $8.00$ | $13.50$ | $1221$ | $1914$ |

#### Rotture

**Testa libera di ruotare: tutto il palo ruotato attorno a s\_r, oppure una cerniera in s\_h; s dalla testa, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**Tutto il palo spostato** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

Per ogni meccanismo il carico compie lo stesso lavoro che il terreno e le cerniere dissipano. s\_r e s\_h si trovano dove H diventa minimo, cercati su nodi distanti al massimo 1 cm; sotto una cerniera il palo resta fermo. La rottura minima è R\_tr,k.

> **Ipotesi:** I meccanismi, usuali per i pali corti e lunghi, sono scelti per impostazione, non verificati nella norma: la norma chiede solo di determinare R\_tr,k dalla spinta passiva e dalla resistenza interna. La resistenza alla flessione vi conta come valore caratteristico, moltiplicata per η\_i.

> **Ipotesi:** γ\_M,a = 1.4 è, trasversalmente, di regola il valore minimo; la norma chiede di determinare il valore di dimensionamento caso per caso. La reazione del terreno è confrontata con la spinta passiva con gli stessi coefficienti – entrambi per impostazione, non verificati nella norma.

#### Resistenza esterna trasversale – Tragsicherheit

**Resistenza alla flessione del palo a rottura, con f\_ck e f\_yk**

| Posizione | $N\ [\mathrm{kN}]$ | $\eta_i \cdot M_{R,k}(N / \eta_i)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| Testa | $2000$ | $1100.4$ |
| Piede | $436$ | $687.5$ |

**Resistenza alla flessione a rottura, la minore: nel mezzo non è minore, la superficie delle resistenze è convessa** *(SIA 267:2013, 9.4.4.2.2; 9.5.2.4.1, (50))*

$$
M_R = 687.5\,\mathrm{kNm}
$$

**Le rotture nella loro posizione più sfavorevole, s dalla testa**

| Rottura | $s\ [\mathrm{m}]$ | $H\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| Rotazione di tutto il palo | $9.42$ | $3638.0$ |
| Cerniera nel palo | $1.82$ | $659.9$ |
| Spostamento di tutto il palo | – | $12669.0$ |

**La rottura minima: Cerniera nel palo** *(SIA 267:2013, 9.4.4.2.2)*

$$
R_{tr,k} = 659.9\,\mathrm{kN}
$$

**Resistenza esterna trasversale, valore di dimensionamento** *(SIA 267:2013, 9.5.2.2.1, (42); 9.5.2.3.1, (49))*

$$
R_{tr,d} = \frac{\eta_{a,tr} \cdot R_{tr,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 659.9\,\mathrm{kN}}{1.4} = 330\,\mathrm{kN}
$$

**Forza di taglio rispetto alla resistenza trasversale**

$$
H_{Ed} = 100\,\mathrm{kN} \quad \le \quad R_{tr,d} = 330\,\mathrm{kN}
$$

**Grado di conformità**

$$
\alpha_{eff,tr,\text{Tragsicherheit}} = \frac{R_{tr,d}}{H_{Ed}} = \frac{330\,\mathrm{kN}}{100\,\mathrm{kN}} = 3.30 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Profondità sotto la superficie del terreno dove la reazione del terreno si avvicina di più alla spinta passiva**

$$
z = 2\,\mathrm{m}
$$

**Spinta passiva in quel punto, caratteristica** *(cap. 10.8)*

$$
p_{E,k} = 274\,\mathrm{kN}/\mathrm{m}
$$

**Spinta passiva in quel punto, valore di dimensionamento** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 274\,\mathrm{kN}/\mathrm{m}}{1.4} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Reazione del terreno in quel punto, dai profili con E\_s,d** *(SIA 267:2013, 9.5.4.5)*

$$
q_d = 68\,\mathrm{kN}/\mathrm{m}
$$

**Reazione del terreno rispetto alla spinta passiva**

$$
q_d = 68\,\mathrm{kN}/\mathrm{m} \quad \le \quad p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,E,\text{Tragsicherheit}} = \frac{p_{E,d}}{q_d} = \frac{137\,\mathrm{kN}/\mathrm{m}}{68\,\mathrm{kN}/\mathrm{m}} = 2.02 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Resistenza interna trasversale

#### Resistenza al taglio

Il palo porta la forza di taglio come l’anima di una trave: diagonali compresse inclinate nel calcestruzzo, la spirale come tirante, le barre longitudinali come corrente.

**Raggio del cerchio su cui si trovano le barre longitudinali – dalla resistenza interna**

$$
r_s = 355\,\mathrm{mm}
$$

**Altezza statica: fino al baricentro delle barre nella metà tesa** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi} = \frac{900\,\mathrm{mm}}{2} + \frac{2 \cdot 355\,\mathrm{mm}}{\pi} = 676\,\mathrm{mm}
$$

**Braccio di leva delle forze interne** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d = 0.9 \cdot 676\,\mathrm{mm} = 608.4\,\mathrm{mm}
$$

**Larghezza dell’anima: la corda del cerchio all’altezza del corrente compresso, la minore tra i correnti**

$$
\begin{aligned}
  b_w &= 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}} \\
  &= 2 \cdot \sqrt{\left(\frac{900\,\mathrm{mm}}{2}\right)^{2} - \left(\frac{900\,\mathrm{mm}}{2} - 676\,\mathrm{mm} + 608.4\,\mathrm{mm}\right)^{2}} \\
  &= 474.4\,\mathrm{mm}
\end{aligned}
$$

**Sezione della spirale: essa taglia la sezione in due punti**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4} = 2 \cdot \frac{\pi \cdot \left(10\,\mathrm{mm}\right)^{2}}{4} = 157\,\mathrm{mm}^{2}
$$

**Riduzione della resistenza alla compressione del calcestruzzo nelle diagonali compresse** *(SIA 262:2025, 4.2.1.7)*

$$
k_c = 0.55
$$

> **Ipotesi:** Per impostazione, non verificato nella norma: è tesa metà dell’armatura, le barre distribuite uniformemente sul cerchio; b\_w è la corda all’altezza del corrente compresso; la spirale è dell’acciaio dell’armatura longitudinale; α\_min = 30° anche a compressione. La forza di taglio conta a ogni profondità, anche dove SIA 262:2025, 4.3.3.4.1, vicino alla testa ammetterebbe quella a distanza z · cot α.

**Inclinazione delle diagonali compresse: a gradi interi tra 30° e 45°, quella con la resistenza maggiore** *(SIA 262:2025, 4.3.3.3.2, (42); SIA 262:2025, 4.3.3.3.3)*

$$
\alpha = 30{}^{\circ}
$$

**Resistenza della spirale: 70 % di staffe verticali** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
\begin{aligned}
  V_{Rd,s} &= 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha \\
  &= 0.7 \cdot \frac{157\,\mathrm{mm}^{2}}{150\,\mathrm{mm}} \cdot 608.4\,\mathrm{mm} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cot 30{}^{\circ} \\
  &= 335.9\,\mathrm{kN}
\end{aligned}
$$

**Resistenza delle diagonali compresse** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
\begin{aligned}
  V_{Rd,c} &= b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha \\
  &= 474.4\,\mathrm{mm} \cdot 608.4\,\mathrm{mm} \cdot 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin 30{}^{\circ} \cdot \cos 30{}^{\circ} \\
  &= 1374.8\,\mathrm{kN}
\end{aligned}
$$

**Resistenza al taglio** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right] = 0.8 \cdot \min\left[335.9\,\mathrm{kN};\ 1374.8\,\mathrm{kN}\right] = 268.7\,\mathrm{kN}
$$

#### Resistenza interna trasversale – Tragsicherheit

**Resistenza alla flessione nei punti di interpolazione dello sforzo normale, lineare nel mezzo: è concava in N, la retta sta al di sotto**

| $N_V\ [\mathrm{kN}]$ | $\eta_i \cdot M_{Rd}(N_V / \eta_i)\ [\mathrm{kNm}]$ |
| ---: | ---: |
| $436$ | $595.6$ |
| $670$ | $658.0$ |
| $903$ | $717.9$ |
| $1136$ | $775.3$ |
| $1370$ | $828.0$ |
| $1603$ | $876.9$ |
| $1836$ | $923.4$ |

**Profondità sotto la superficie del terreno dove il momento si avvicina di più alla resistenza alla flessione**

$$
z = 4.3\,\mathrm{m}
$$

**Sforzo normale in quel punto, compressione positiva**

$$
N = 1747.1\,\mathrm{kN}
$$

**Forza di taglio in quel punto, in valore assoluto**

$$
\left|V\right| = 4.6\,\mathrm{kN}
$$

**Forza di trazione longitudinale dovuta alla forza di taglio, per metà a ciascun corrente: una trazione nell’asse** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha = 4.6\,\mathrm{kN} \cdot \cot 30{}^{\circ} = 8\,\mathrm{kN}
$$

**Sforzo normale con cui la sezione si inflette**

$$
N_V = N - F_{tVd} = 1747.1\,\mathrm{kN} - 8\,\mathrm{kN} = 1739.1\,\mathrm{kN}
$$

**Momento in quel punto, in valore assoluto**

$$
\left|M\right| = 132.2\,\mathrm{kNm}
$$

**Resistenza alla flessione in quel punto, η\_i · M\_Rd(N\_V / η\_i), letta tra i punti di interpolazione** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
M_{Rd} = 904\,\mathrm{kNm}
$$

**Momento rispetto alla resistenza alla flessione**

$$
\left|M\right| = 132.2\,\mathrm{kNm} \quad \le \quad M_{Rd} = 904\,\mathrm{kNm}
$$

**Grado di conformità**

$$
\alpha_{eff,M,\text{Tragsicherheit}} = \frac{M_{Rd}}{\left|M\right|} = \frac{904\,\mathrm{kNm}}{132.2\,\mathrm{kNm}} = 6.84 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Profondità sotto la superficie del terreno dove la forza di taglio si avvicina di più alla resistenza**

$$
z = 1.5\,\mathrm{m}
$$

**Forza di taglio in quel punto, in valore assoluto**

$$
\left|V\right| = 100\,\mathrm{kN}
$$

**Forza di taglio rispetto alla resistenza al taglio**

$$
\left|V\right| = 100\,\mathrm{kN} \quad \le \quad V_{Rd} = 268.7\,\mathrm{kN}
$$

**Grado di conformità**

$$
\alpha_{eff,V,\text{Tragsicherheit}} = \frac{V_{Rd}}{\left|V\right|} = \frac{268.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.69 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Spinta delle terre: Parete di cantina

**Altezza della parete**

$$
H = 3\,\mathrm{m}
$$

**Inclinazione della parete rispetto alla verticale** *(cap. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Inclinazione del terreno dietro la parete** *(cap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Sovraccarico permanente sul terreno** *(cap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Sovraccarico variabile sul terreno** *(cap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Profondità del livello della falda dietro la parete**

$$
t_w = 1.8\,\mathrm{m}
$$

**Coefficiente di carico della spinta delle terre dovuta al terreno sciolto e al sovraccarico** *(SIA 260:2013, tabella 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Coefficiente di carico della pressione dell’acqua** *(SIA 260:2013, tabella 1)*

$$
\gamma_W = 1.2
$$

**Spessore di Strato 1**

$$
d_{1} = 1\,\mathrm{m}
$$

**Carico volumico di Strato 1 sopra l’acqua sotterranea, «Riporto»**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 1 sotto l’acqua sotterranea, «Riporto»**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 1, caratteristico, «Riporto»**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Coesione di Strato 1, caratteristica, «Riporto»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Spessore di Strato 2**

$$
d_{2} = 2.5\,\mathrm{m}
$$

**Carico volumico di Strato 2 sopra l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 2 sotto l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 2, caratteristico, «Ghiaia sabbiosa»**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Coesione di Strato 2, caratteristica, «Ghiaia sabbiosa»**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Carico volumico dell’acqua sotterranea, «Acqua»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Parete e terreno sciolto

> **Ipotesi:** La parete in sezione, per metro di lunghezza. La profondità z si misura in verticale verso il basso dalla testa della parete; gli strati giacciono orizzontali uno sotto l’altro a partire dalla testa, il terreno inizia alla testa ed è inclinato di β. Il sovraccarico è illimitato e uniforme sul terreno, per metro quadrato in pianta; sotto il livello della falda l’acqua è idrostatica.

> **Ipotesi:** α è positivo dove la testa della parete sporge sopra il terreno sciolto, β dove il terreno sale allontanandosi dalla parete, δ dove il terreno sciolto scende lungo la parete (cap. 9.3.13, figura 9.3.12 e 9.3.13). e\_h spinge contro la parete, e\_v è positivo dove il terreno sciolto trascina la parete verso il basso.

> **Ipotesi:** La spinta delle terre è un’azione del terreno di fondazione: calcolata con i valori caratteristici del terreno sciolto (SIA 261:2020, 4.3.2.1, eq. (2)), dimensionata con il coefficiente di carico della SIA 260 (SIA 267:2013, 5.3.3.1). I fattori parziali γ\_φ e γ\_c (SIA 267:2013, tabella 1) quindi non intervengono.

**Parete**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | $1.80$ | $10.0$ |

Si calcola la spinta delle terre a riposo. La parete è scabra: δ = 2/3 · φ'\_k per la spinta delle terre attiva, δ = β per la spinta delle terre a riposo, δ = −φ'\_k / 2 per la spinta passiva (SIA 267:2013, 12.4.2.2, eq. (74) a (76)).

**Strati**

| Strato | Comportamento | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Riporto | drenato | $0.00$ | $1.00$ | $19.0$ | $20.0$ | $30.0$ | $0.0$ | – |
| Ghiaia sabbiosa | drenato | $1.00$ | $3.50$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |

#### Coefficienti

**Coefficiente di spinta delle terre a riposo per un terreno sciolto normalmente consolidato** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Orizzontale e verticale** *(cap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Spinta delle terre a riposo**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Riporto | $30.0$ | $0.0$ | $0.500$ | $0.500$ | $0.000$ |
| Ghiaia sabbiosa | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |

#### Distribuzione lungo la profondità

**Tensioni nel terreno sciolto** *(cap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Spinta delle terre a riposo** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

La spinta delle terre a riposo si calcola senza coesione.

Il contributo del sovraccarico variabile è la spinta delle terre con esso meno quella senza di esso.

**Distribuzione, caratteristica**

| $z\ [\mathrm{m}]$ | Strato | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Riporto | $0.00$ | $0.00$ | $5.00$ | $0.00$ | $0.00$ |
| $1.00$ | Riporto | $19.00$ | $0.00$ | $14.50$ | $0.00$ | $0.00$ |
| $1.00$ | Ghiaia sabbiosa | $19.00$ | $0.00$ | $13.63$ | $0.00$ | $0.00$ |
| $1.80$ | Ghiaia sabbiosa | $35.80$ | $0.00$ | $21.53$ | $0.00$ | $0.00$ |
| $3.00$ | Ghiaia sabbiosa | $62.20$ | $12.00$ | $28.30$ | $0.00$ | $12.00$ |

#### Risultanti

**Forza e punto di applicazione per metro di parete**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valori caratteristici**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $39.3$ | $0.0$ | $1.96$ | – |
| Sovraccarico variabile | $14.4$ | $0.0$ | $1.48$ | – |
| Acqua | $7.2$ | $0.0$ | $2.60$ | – |
| Totale | $60.9$ | $0.0$ | $1.92$ | – |

#### Valori di dimensionamento

> **Ipotesi:** Ogni forza con tutte le sue componenti con lo stesso coefficiente (SIA 267:2013, 5.4.1.2).

**Spinta delle terre, orizzontale** *(SIA 260:2013, tabella 1)*

$$
\begin{aligned}
  E_{h,d} &= \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k}) \\
  &= 1.35 \cdot (39.3\,\mathrm{kN}/\mathrm{m} + 14.4\,\mathrm{kN}/\mathrm{m}) \\
  &= 72.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Spinta delle terre, verticale** *(SIA 260:2013, tabella 1)*

$$
E_{v,d} = \gamma_{G,Q} \cdot (E_{v,G,k} + E_{v,Q,k}) = 1.35 \cdot (0\,\mathrm{kN}/\mathrm{m} + 0\,\mathrm{kN}/\mathrm{m}) = 0\,\mathrm{kN}/\mathrm{m}
$$

**Pressione dell’acqua, orizzontale** *(SIA 260:2013, tabella 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k} = 1.2 \cdot 7.2\,\mathrm{kN}/\mathrm{m} = 8.6\,\mathrm{kN}/\mathrm{m}
$$

**Valori di dimensionamento**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $53.1$ | $0.0$ | $1.96$ | – |
| Sovraccarico variabile | $19.4$ | $0.0$ | $1.48$ | – |
| Acqua | $8.6$ | $0.0$ | $2.60$ | – |
| Totale | $81.2$ | $0.0$ | $1.91$ | – |

#### Non calcolato

> **Nota:** Se dietro la parete si compatta, occorre considerare anche la pressione di costipamento; con un forte costipamento può superare la spinta delle terre a riposo (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Nota:** La distribuzione non è ridistribuita; SIA 261:2020, 4.3.3.1, tabella 2 indica come la puntellazione della parete la ridistribuisce.

> **Nota:** Se la parete è infissa nel terreno sciolto alla base, il coefficiente di carico vale solo sopra la quota di scavo; al di sotto la spinta delle terre attiva conta senza coefficiente (SIA 267:2013, 12.5.2.1, eq. (77), (78), figura 9).

### Spinta delle terre: Muro di sostegno

**Altezza della parete**

$$
H = 1.5\,\mathrm{m}
$$

**Inclinazione della parete rispetto alla verticale** *(cap. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Inclinazione del terreno dietro la parete** *(cap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Sovraccarico permanente sul terreno** *(cap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Sovraccarico variabile sul terreno** *(cap. 9.3.10)*

$$
q_Q = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Coefficiente di resistenza della spinta passiva** *(SIA 267:2013, 5.3.5.5 a 5.3.5.7, eq. (13), (14))*

$$
\gamma_M = 1.4
$$

**Spessore di Strato 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Carico volumico di Strato 1 sopra l’acqua sotterranea, «Morena»**

$$
\gamma_{1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 1 sotto l’acqua sotterranea, «Morena»**

$$
\gamma_{g,1} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 1, caratteristico, «Morena»**

$$
\varphi'_{k,1} = 36{}^{\circ}
$$

**Coesione di Strato 1, caratteristica, «Morena»**

$$
c'_{k,1} = 5\,\mathrm{kPa}
$$

#### Parete e terreno sciolto

> **Ipotesi:** La parete in sezione, per metro di lunghezza. La profondità z si misura in verticale verso il basso dalla testa della parete; gli strati giacciono orizzontali uno sotto l’altro a partire dalla testa, il terreno inizia alla testa ed è inclinato di β. Il sovraccarico è illimitato e uniforme sul terreno, per metro quadrato in pianta; sotto il livello della falda l’acqua è idrostatica.

> **Ipotesi:** α è positivo dove la testa della parete sporge sopra il terreno sciolto, β dove il terreno sale allontanandosi dalla parete, δ dove il terreno sciolto scende lungo la parete (cap. 9.3.13, figura 9.3.12 e 9.3.13). e\_h spinge contro la parete, e\_v è positivo dove il terreno sciolto trascina la parete verso il basso.

> **Ipotesi:** La spinta passiva è una resistenza del terreno di fondazione: calcolata con i valori caratteristici del terreno sciolto (SIA 261:2020, 4.3.2.1, eq. (2)), dimensionata con γ\_M (SIA 267:2013, 5.3.5.5 a 5.3.5.7, eq. (13), (14)). I fattori parziali γ\_φ e γ\_c (SIA 267:2013, tabella 1) quindi non intervengono.

**Parete**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $1.50$ | $0.0$ | $0.0$ | $0.0$ | $0.0$ | nessun’acqua sotterranea | – |

Si calcola la spinta passiva. La parete è scabra: δ = 2/3 · φ'\_k per la spinta delle terre attiva, δ = β per la spinta delle terre a riposo, δ = −φ'\_k / 2 per la spinta passiva (SIA 267:2013, 12.4.2.2, eq. (74) a (76)).

**Strati**

| Strato | Comportamento | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | drenato | $0.00$ | $2.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficienti

**Spinta passiva secondo Coulomb** *(cap. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Orizzontale e verticale** *(cap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Spinta passiva**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | $36.0$ | $-18.0$ | $8.022$ | $7.630$ | $-2.479$ |

**Confronto con una superficie di scorrimento curva**

| Strato | $\varphi\ [^\circ]$ | $K_{ph}$ | $K_{ph,CK}$ | $K_{ph} / K_{ph,CK} - 1\ [\%]$ |
| ---: | ---: | ---: | ---: | ---: |
| Morena | $36.0$ | $7.63$ | $7.13$ | $7.1$ |

K\_ph,CK è la spinta passiva secondo Caquot-Kérisel con una superficie di scorrimento curva (cap. 10.3, tabella 10.6, letta, per φ' da 15° a 45°). Con una superficie di scorrimento piana Coulomb dà di più; fino a \|δ\| ≤ φ'/2 la differenza resta piccola, e vale Coulomb (cap. 9.3.8, 10.3).

#### Superficie di scorrimento

**Cuneo con una superficie di scorrimento piana** *(cap. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Spinta passiva del cuneo** *(cap. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

> **Nota:** Nel libro il denominatore di l contiene cos α invece di cos ϑ (cap. 14.5) – un refuso: per α = β = 0 darebbe H / tan ϑ, ma la superficie di scorrimento è lunga H / sin ϑ. Qui si usa cos ϑ.

Per ogni strato l’inclinazione ϑ con cui il suo cuneo senza coesione dà la spinta passiva minima – lo stesso cuneo da cui viene il suo K; la coesione conta poi a parte.

**Inclinazione della superficie di scorrimento**

| Strato | $\vartheta\ [^\circ]$ |
| ---: | ---: |
| Morena | $16.75$ |

Angoli del cuneo di scorrimento, x in orizzontale dalla testa della parete verso il terreno sciolto, z verso il basso dalla testa, in m: (0.00; 0.00), (0.00; 1.50) e (4.98; 0.00).

#### Distribuzione lungo la profondità

**Tensioni nel terreno sciolto** *(cap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Spinta passiva** *(SIA 261:2020, 4.3.2.5, eq. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Distribuzione, caratteristica**

| $z\ [\mathrm{m}]$ | Strato | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Morena | $0.00$ | $0.00$ | $27.62$ | $-8.97$ | $0.00$ |
| $1.50$ | Morena | $33.00$ | $0.00$ | $279.40$ | $-90.78$ | $0.00$ |

#### Risultanti

**Forza e punto di applicazione per metro di parete**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valori caratteristici**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |
| Sovraccarico variabile | $0.0$ | $0.0$ | – | – |
| Acqua | $0.0$ | $0.0$ | – | – |
| Totale | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |

#### Valori di dimensionamento

> **Ipotesi:** Ogni forza con tutte le sue componenti con lo stesso coefficiente (SIA 267:2013, 5.4.1.2).

**Spinta passiva, orizzontale** *(SIA 267:2013, 5.3.5.5 a 5.3.5.7, eq. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M} = \frac{230.3\,\mathrm{kN}/\mathrm{m}}{1.4} = 164.5\,\mathrm{kN}/\mathrm{m}
$$

**Spinta passiva, verticale** *(SIA 267:2013, 5.3.5.5 a 5.3.5.7, eq. (13), (14))*

$$
R_{v,d} = \frac{E_{pv,G,k}}{\gamma_M} = \frac{-74.8\,\mathrm{kN}/\mathrm{m}}{1.4} = -53.4\,\mathrm{kN}/\mathrm{m}
$$

Il sovraccarico variabile non conta nella spinta passiva: agisce in modo favorevole e non è sempre presente – per impostazione, non verificato nella norma.

**Valori di dimensionamento**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $164.5$ | $-53.4$ | $0.96$ | $0.96$ |
| Sovraccarico variabile | non conta | – | – | – |
| Acqua | $0.0$ | $0.0$ | – | – |

#### Non calcolato

> **Nota:** Se dietro la parete si compatta, occorre considerare anche la pressione di costipamento; con un forte costipamento può superare la spinta delle terre a riposo (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Nota:** La distribuzione non è ridistribuita; SIA 261:2020, 4.3.3.1, tabella 2 indica come la puntellazione della parete la ridistribuisce.

> **Nota:** La spinta passiva presuppone uno spostamento della parete verso il terreno sciolto compatibile con la struttura portante; altrimenti conta di meno, oppure il terreno sciolto è calcolato come parte della struttura portante (SIA 261:2020, 4.3.1.5).

> **Nota:** Con δ \< 0 la spinta passiva spinge la parete verso l’alto: le forze verticali sulla parete, compreso il suo peso, devono essere dirette verso il basso, altrimenti l’attrito sulla parete è sovrastimato (cap. 10.3; SIA 267:2013, 12.4.2.2).

> **Nota:** Se la stabilità dipende dalla spinta passiva, il fondo dello scavo davanti alla parete si trova Δa più in basso: per una parete autoportante 10 % della sua altezza, per una parete puntellata 10 % dell’altezza tra il puntello più basso e il fondo dello scavo, al massimo 0.50 m in ciascun caso (SIA 267:2013, 12.4.2.1).

### Muro di sostegno: Muro a L

**Altezza del muro dal piano di posa della fondazione alla sommità**

$$
H = 4\,\mathrm{m}
$$

**Spessore della parete in alto**

$$
d_o = 0.3\,\mathrm{m}
$$

**Spessore della parete in basso, alla soletta di base**

$$
d_u = 0.3\,\mathrm{m}
$$

**Spessore della soletta di base**

$$
h_F = 0.4\,\mathrm{m}
$$

**Lunghezza della soletta di base davanti alla parete**

$$
l_V = 0.7\,\mathrm{m}
$$

**Lunghezza della soletta di base dietro la parete**

$$
l_H = 2.1\,\mathrm{m}
$$

**Inclinazione del terreno dietro il muro** *(cap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Sovraccarico permanente sul terreno** *(cap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Sovraccarico variabile sul terreno** *(cap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Profondità del piano di posa della fondazione sotto il terreno davanti**

$$
t = 1\,\mathrm{m}
$$

**Sforzo normale permanente in testa al muro**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Forza orizzontale permanente in testa al muro**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Momento permanente in testa al muro**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Sforzo normale variabile in testa al muro**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Forza orizzontale variabile in testa al muro**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Momento variabile in testa al muro**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Quota della spinta delle terre a riposo nella spinta delle terre attiva maggiorata**

$$
\mu = 0.5
$$

**Copriferro della parete, davanti e dietro**

$$
c_W = 40\,\mathrm{mm}
$$

**Copriferro della soletta di base in alto**

$$
c_o = 40\,\mathrm{mm}
$$

**Copriferro della soletta di base in basso**

$$
c_u = 50\,\mathrm{mm}
$$

**Diametro dell’armatura della parete, dietro**

$$
\varnothing_{W,h} = 18\,\mathrm{mm}
$$

**Interasse dell’armatura della parete, dietro**

$$
s_{W,h} = 150\,\mathrm{mm}
$$

**Diametro dell’armatura della parete, davanti**

$$
\varnothing_{W,v} = 14\,\mathrm{mm}
$$

**Interasse dell’armatura della parete, davanti**

$$
s_{W,v} = 150\,\mathrm{mm}
$$

**Diametro dell’armatura nella soletta di base in alto**

$$
\varnothing_{F,o} = 18\,\mathrm{mm}
$$

**Interasse dell’armatura nella soletta di base in alto**

$$
s_{F,o} = 150\,\mathrm{mm}
$$

**Diametro dell’armatura nella soletta di base in basso**

$$
\varnothing_{F,u} = 14\,\mathrm{mm}
$$

**Interasse dell’armatura nella soletta di base in basso**

$$
s_{F,u} = 150\,\mathrm{mm}
$$

**Diametro delle barre longitudinali**

$$
\varnothing_l = 14\,\mathrm{mm}
$$

**Interasse delle barre longitudinali**

$$
s_l = 150\,\mathrm{mm}
$$

**Coefficiente di carico del peso, sfavorevole** *(SIA 260:2013, tabella 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Coefficiente di carico del peso, favorevole, per la rottura del terreno di fondazione e lo scorrimento** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Coefficiente di carico del peso, favorevole, per il ribaltamento** *(SIA 260:2013, 4.4.3.2, tabella 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Coefficiente di carico dei carichi variabili diversi dalla spinta delle terre** *(SIA 260:2013, tabella 1)*

$$
\gamma_Q = 1.5
$$

**Coefficiente di carico della spinta delle terre dovuta al terreno sciolto e al sovraccarico** *(SIA 260:2013, tabella 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Quota dei carichi variabili in esercizio**

$$
\psi = 1
$$

**Diametro massimo dell’aggregato**

$$
D_{max} = 32\,\mathrm{mm}
$$

**Spessore di Strato 1**

$$
d_{1} = 3.4\,\mathrm{m}
$$

**Carico volumico di Strato 1 sopra l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 1 sotto l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 1, caratteristico, «Ghiaia sabbiosa»**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Coesione di Strato 1, caratteristica, «Ghiaia sabbiosa»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Spessore di Strato 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Carico volumico di Strato 2 sopra l’acqua sotterranea, «Morena»**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 2 sotto l’acqua sotterranea, «Morena»**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 2, caratteristico, «Morena»**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Coesione di Strato 2, caratteristica, «Morena»**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Modulo di compressibilità del terreno di fondazione, «Morena»** *(cap. 11.3)*

$$
M_E = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Accelerazione di gravità per il peso proprio (secondo l’utente)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Forma

> **Ipotesi:** Il muro in sezione, per metro di lunghezza. x conta dallo spigolo anteriore del piano di posa della fondazione verso il retro, la profondità dalla sommità del muro verso il basso; gli strati sono orizzontali, davanti come dietro.

**Larghezza del piano di posa della fondazione**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

#### Pesi

**Peso per volume del calcestruzzo armato**

$$
\gamma_c = \rho_{sb} \cdot g = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 25\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Peso della parete**

$$
\begin{aligned}
  G_W &= \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right) \\
  &= 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.3\,\mathrm{m} + 0.3\,\mathrm{m}}{2} \cdot \left(4\,\mathrm{m} - 0.4\,\mathrm{m}\right) \\
  &= 27\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Peso della soletta di base**

$$
G_F = \gamma_c \cdot B \cdot h_F = 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot 3.1\,\mathrm{m} \cdot 0.4\,\mathrm{m} = 31\,\mathrm{kN}/\mathrm{m}
$$

Il terreno sciolto sulla soletta di base conta come peso, sopra l’acqua sotterranea con γ, sotto con γ\_g. Un peso alla distanza x dallo spigolo anteriore ruota con G · (B/2 − x) attorno al centro del piano di posa della fondazione.

**I pesi e la loro posizione**

| Corpo | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Parete | $G_W$ | $27.0$ | $0.850$ |
| Soletta di base | $G_F$ | $31.0$ | $1.550$ |
| Terreno sciolto sulla soletta di base dietro | $G_B$ | $159.2$ | $2.050$ |
| Terreno sciolto sulla soletta di base davanti | $G_V$ | $9.0$ | $0.350$ |

### Spinta delle terre per la stabilità

> **Ipotesi:** La spinta delle terre agisce su una superficie verticale fittizia all’estremità posteriore della soletta di base, dal piano di posa della fondazione fino al terreno soprastante, parallelamente al terreno; il terreno sciolto davanti a essa conta come peso (per impostazione, non verificato nella norma). Il libro usa invece una superficie inclinata (cap. 9.3.17): con una soletta di base lunga entrambe danno lo stesso, con una corta quella verticale è a favore di sicurezza.

> **Ipotesi:** La parete in sezione, per metro di lunghezza. La profondità z si misura in verticale verso il basso dalla testa della parete; gli strati giacciono orizzontali uno sotto l’altro a partire dalla testa, il terreno inizia alla testa ed è inclinato di β. Il sovraccarico è illimitato e uniforme sul terreno, per metro quadrato in pianta; sotto il livello della falda l’acqua è idrostatica.

> **Ipotesi:** α è positivo dove la testa della parete sporge sopra il terreno sciolto, β dove il terreno sale allontanandosi dalla parete, δ dove il terreno sciolto scende lungo la parete (cap. 9.3.13, figura 9.3.12 e 9.3.13). e\_h spinge contro la parete, e\_v è positivo dove il terreno sciolto trascina la parete verso il basso.

> **Ipotesi:** La spinta delle terre è un’azione del terreno di fondazione: calcolata con i valori caratteristici del terreno sciolto (SIA 261:2020, 4.3.2.1, eq. (2)), dimensionata con il coefficiente di carico della SIA 260 (SIA 267:2013, 5.3.3.1). I fattori parziali γ\_φ e γ\_c (SIA 267:2013, tabella 1) quindi non intervengono.

#### Parete e terreno sciolto

**Parete**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | nessun’acqua sotterranea | – |

Si calcola la spinta delle terre attiva. «La parete» è una superficie fittizia nel terreno sciolto: lì il terreno sciolto sfrega sul terreno sciolto, e la spinta delle terre agisce parallelamente al terreno, δ = β (cap. 9.3.17).

**Strati**

| Strato | Comportamento | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | drenato | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Morena | drenato | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficienti

**Spinta delle terre attiva secondo Coulomb** *(cap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Orizzontale e verticale** *(cap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Spinta delle terre attiva**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Morena | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

#### Distribuzione lungo la profondità

**Tensioni nel terreno sciolto** *(cap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Spinta delle terre attiva** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Dove la spinta delle terre attiva con coesione sarebbe sotto 5 kN/m², vale 5 kN/m² (SIA 261:2020, 4.3.2.2). Fin dove è per impostazione, non verificato nella norma: finché il valore calcolato raggiunge 5 kN/m² – così la distribuzione non salta.

Il contributo del sovraccarico variabile è la spinta delle terre con esso meno quella senza di esso; dove esso sposta la zona di trazione, può essere localmente negativo.

**Distribuzione, caratteristica**

| $z\ [\mathrm{m}]$ | Strato | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Ghiaia sabbiosa | $0.00$ | $0.00$ | $3.07$ | $0.00$ | $0.00$ |
| $3.40$ | Ghiaia sabbiosa | $71.40$ | $0.00$ | $25.01$ | $0.00$ | $0.00$ |
| $3.40$ | Morena | $71.40$ | $0.00$ | $16.04$ | $0.00$ | $0.00$ |
| $4.00$ | Morena | $84.60$ | $0.00$ | $19.46$ | $0.00$ | $0.00$ |

#### Risultanti

**Forza e punto di applicazione per metro di parete**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valori caratteristici**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $46.4$ | $0.0$ | $2.55$ | – |
| Sovraccarico variabile | $12.0$ | $0.0$ | $1.96$ | – |
| Acqua | $0.0$ | $0.0$ | – | – |
| Totale | $58.4$ | $0.0$ | $2.43$ | – |

### Spinta delle terre per il calcestruzzo e l’esercizio

In esercizio il muro si sposta meno, e dietro di esso si compatta: lì vale di regola almeno la spinta delle terre attiva maggiorata (SIA 267:2013, 12.4.3.2, 12.4.3.3). Con essa si calcola anche il calcestruzzo.

#### Parete e terreno sciolto

**Parete**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | nessun’acqua sotterranea | – |

Si calcola la spinta delle terre attiva maggiorata, con μ = 0.5 tra la spinta delle terre attiva e la spinta delle terre a riposo. «La parete» è una superficie fittizia nel terreno sciolto: lì il terreno sciolto sfrega sul terreno sciolto, e la spinta delle terre agisce parallelamente al terreno, δ = β (cap. 9.3.17).

**Strati**

| Strato | Comportamento | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | drenato | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Morena | drenato | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficienti

**Spinta delle terre attiva secondo Coulomb** *(cap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Coefficiente di spinta delle terre a riposo per un terreno sciolto normalmente consolidato** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Orizzontale e verticale** *(cap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Spinta delle terre attiva**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Morena | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

**Spinta delle terre a riposo**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |
| Morena | $36.0$ | $0.0$ | $0.412$ | $0.412$ | $0.000$ |

#### Distribuzione lungo la profondità

**Tensioni nel terreno sciolto** *(cap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Spinta delle terre attiva** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Spinta delle terre a riposo** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Attiva maggiorata, per componente** *(per impostazione, non verificato nella norma)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Ipotesi:** La quota μ è per impostazione, non verificata nella norma; l’impostazione è μ = 0.5, la media tra la spinta delle terre attiva e la spinta delle terre a riposo.

La spinta delle terre a riposo si calcola senza coesione.

Dove la spinta delle terre attiva con coesione sarebbe sotto 5 kN/m², vale 5 kN/m² (SIA 261:2020, 4.3.2.2). Fin dove è per impostazione, non verificato nella norma: finché il valore calcolato raggiunge 5 kN/m² – così la distribuzione non salta.

Il contributo del sovraccarico variabile è la spinta delle terre con esso meno quella senza di esso; dove esso sposta la zona di trazione, può essere localmente negativo.

**Distribuzione, caratteristica**

| $z\ [\mathrm{m}]$ | Strato | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Ghiaia sabbiosa | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Ghiaia sabbiosa | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Morena | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $4.00$ | Morena | $84.60$ | $0.00$ | $29.23$ | $0.00$ | $0.00$ |

#### Risultanti

**Forza e punto di applicazione per metro di parete**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valori caratteristici**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $61.4$ | $0.0$ | $2.60$ | – |
| Sovraccarico variabile | $15.2$ | $0.0$ | $1.96$ | – |
| Acqua | $0.0$ | $0.0$ | – | – |
| Totale | $76.6$ | $0.0$ | $2.47$ | – |

> **Ipotesi:** Senza acqua sotterranea: un drenaggio mantiene l’acqua dietro il muro sotto il piano di posa della fondazione. La rottura del terreno di fondazione si calcola con un livello dell’acqua alla sua altezza.

### Forze alla base

N preme verso il basso, T spinge in avanti, M ruota attorno al centro del piano di posa della fondazione ed è positivo dove aumenta la pressione allo spigolo anteriore. Tutte le forze per metro di muro.

**Somma alla base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Peso sfavorevole, γ\_G,sup

Per la rottura del terreno di fondazione e lo scorrimento: il peso sfavorevole, con i carichi verticali variabili.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Parete | $27.0$ | $0.0$ | $18.9$ | $1.35$ |
| Soletta di base | $31.0$ | $0.0$ | $0.0$ | $1.35$ |
| Terreno sciolto sulla soletta di base dietro | $159.2$ | $0.0$ | $-79.6$ | $1.35$ |
| Terreno sciolto sulla soletta di base davanti | $9.0$ | $0.0$ | $10.8$ | $1.35$ |
| Sovraccarico variabile sulla soletta di base | $21.0$ | $0.0$ | $-10.5$ | $1.50$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 336.8\,\mathrm{kN}/\mathrm{m}
$$

**Taglio alla base**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 134.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 83.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Peso favorevole, γ\_G,inf

Per la rottura del terreno di fondazione e lo scorrimento: il peso favorevole, senza i carichi verticali variabili.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Parete | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Soletta di base | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Terreno sciolto sulla soletta di base dietro | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Terreno sciolto sulla soletta di base davanti | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Sovraccarico variabile sulla soletta di base | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Taglio alla base**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 119.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 26.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Ribaltamento, tipo 1

Per il ribaltamento, stato limite di tipo 1: il peso favorevole; un carico verticale variabile conta solo dove aumenta l’eccentricità.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Parete | $27.0$ | $0.0$ | $18.9$ | $0.90$ |
| Soletta di base | $31.0$ | $0.0$ | $0.0$ | $0.90$ |
| Terreno sciolto sulla soletta di base dietro | $159.2$ | $0.0$ | $-79.6$ | $0.90$ |
| Terreno sciolto sulla soletta di base davanti | $9.0$ | $0.0$ | $10.8$ | $0.90$ |
| Sovraccarico variabile sulla soletta di base | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 16.4\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Esercizio, per il nocciolo centrale d’inerzia

In esercizio, per il nocciolo centrale d’inerzia: tutto con coefficiente 1, i carichi variabili moltiplicati per ψ; un carico verticale variabile conta solo dove aumenta l’eccentricità.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Parete | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Soletta di base | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Terreno sciolto sulla soletta di base dietro | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Terreno sciolto sulla soletta di base davanti | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Sovraccarico variabile sulla soletta di base | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Spinta delle terre dovuta al sovraccarico variabile | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 31.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Esercizio, per il cedimento

In esercizio, per il cedimento: tutto con coefficiente 1, i carichi variabili moltiplicati per ψ.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Parete | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Soletta di base | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Terreno sciolto sulla soletta di base dietro | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Terreno sciolto sulla soletta di base davanti | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Sovraccarico variabile sulla soletta di base | $21.0$ | $0.0$ | $-10.5$ | $1.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Spinta delle terre dovuta al sovraccarico variabile | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 247.1\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 56.5\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 115\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 44.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Forze nella parete e nella soletta di base

> **Ipotesi:** La parete si alza liberamente dalla soletta di base, in cui è incastrata. Sulla sua faccia posteriore agisce la spinta delle terre per il calcestruzzo e l’esercizio, dalla sommità del muro e parallelamente al terreno, più l’acqua dietro e ciò che agisce in testa. Il terreno sciolto e l’acqua davanti alla parete e il suo sforzo normale aiutano e non contano – per impostazione, non verificato nella norma.

> **Ipotesi:** La soletta di base sporge liberamente davanti e dietro la parete. Dall’alto agiscono il suo peso, il terreno sciolto, il sovraccarico e, all’estremità posteriore, la parte verticale della spinta delle terre; dal basso la pressione e la sottospinta. Si calcola con γ\_G,sup = 1.35 e γ\_G,inf = 1.00, sempre con e senza ciascun carico verticale variabile con γ\_Q = 1.50. Le forze orizzontali nella soletta non contano – per impostazione, non verificato nella norma.

**Spinta delle terre sulla faccia posteriore della parete, caratteristica, z dalla sommità**

| $z\ [\mathrm{m}]$ | Strato | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Ghiaia sabbiosa | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Ghiaia sabbiosa | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Morena | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $3.60$ | Morena | $75.80$ | $0.00$ | $26.27$ | $0.00$ | $0.00$ |

**I casi della soletta di base: forze alla base e la loro pressione**

| Caso | $N\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Peso sfavorevole, γ\_G,sup, senza carico verticale variabile | $305.3$ | $90.4$ | $154.9$ | $42.0$ |
| Peso sfavorevole, γ\_G,sup, con: Sovraccarico variabile sulla soletta di base | $336.8$ | $74.6$ | $155.2$ | $62.0$ |
| Peso favorevole, γ\_G,inf, senza carico verticale variabile | $226.1$ | $107.9$ | $140.3$ | $5.6$ |
| Peso favorevole, γ\_G,inf, con: Sovraccarico variabile sulla soletta di base | $257.6$ | $92.1$ | $140.6$ | $25.6$ |

#### Rigidezza rispetto al terreno sciolto

**Rigidezza relativa** *(cap. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3} = \frac{1}{12} \cdot \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{MN}/\mathrm{m}^{2}} \cdot \left(\frac{0.4\,\mathrm{m}}{3.1\,\mathrm{m}}\right)^{3} = 0.0602
$$

#### Non calcolato

> **Nota:** La soletta di base non è rigida rispetto al terreno sciolto, K \< 0.1 (cap. 11.3): la pressione non è lineare, e il cedimento si calcola come flessibile, sotto il centro.

> **Nota:** Non sono calcolati la pressione dovuta alla compattazione dietro la parete (SIA 267:2013, 12.4.3.6) né l’angolo: come le barre della parete sono ancorate nella soletta di base.

> **Nota:** Questa app non controlla se l’intero pendio scivola con il muro: lo calcola l’app «Scarpata».

### Ribaltamento

Alla base, dal calcolo del muro – Ribaltamento, tipo 1.

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e = \frac{M_S}{N_S} = \frac{78.9\,\mathrm{kNm}/\mathrm{m}}{203.5\,\mathrm{kN}/\mathrm{m}} = 0.388\,\mathrm{m}
$$

**Larghezza del piano di posa della fondazione**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Eccentricità limite: il doppio del raggio del nocciolo centrale d’inerzia** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{3.1\,\mathrm{m}}{3} = 1.033\,\mathrm{m}
$$

**Il giunto alla base si apre al massimo fino all’asse**

$$
\left|e\right| = 0.388\,\mathrm{m} \quad \le \quad e_{gr} = 1.033\,\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{1.033\,\mathrm{m}}{0.388\,\mathrm{m}} = 2.66 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Risultante nel nocciolo centrale d’inerzia

Alla base, dal calcolo del muro – Esercizio, per il nocciolo centrale d’inerzia.

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e = \frac{M_S}{N_S} = \frac{67\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.296\,\mathrm{m}
$$

**Larghezza del piano di posa della fondazione**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Raggio del nocciolo centrale d’inerzia** *(cap. 11.4)*

$$
e_K = \frac{B}{6} = \frac{3.1\,\mathrm{m}}{6} = 0.517\,\mathrm{m}
$$

**La risultante sta nel nocciolo centrale d’inerzia**

$$
\left|e\right| = 0.296\,\mathrm{m} \quad \le \quad e_K = 0.517\,\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.517\,\mathrm{m}}{0.296\,\mathrm{m}} = 1.74 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Flessione

#### Flessione – parete

Esaminato al filo e in 8 punti fino all’estremità libera; qui quello determinante.

**Sezione nella parete, sopra la faccia superiore della soletta di base**

$$
s = 0\,\mathrm{m}
$$

**Ciò che agisce oltre la sezione; positivo dove tende «faccia posteriore della parete»**

| Azione | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $51.6$ | $63.3$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $13.9$ | $25.2$ | $1.35$ |

**Momento alla sezione, con i coefficienti**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}
$$

**Altezza statica**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Armatura per metro**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Forza di trazione dell’armatura snervata**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Altezza del diagramma rettangolare delle tensioni, per metro** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Altezza della zona compressa** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Braccio di leva interno**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Resistenza alla flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Momento rispetto alla resistenza alla flessione**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{M,\text{Wand}} = \frac{M_{Rd}}{M_{Ed}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{119.5\,\mathrm{kNm}/\mathrm{m}} = 1.44 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Flessione – soletta di base davanti

Esaminato al filo e in 8 punti fino all’estremità libera; qui quello determinante.

Determinante: Peso sfavorevole, γ\_G,sup, con: Sovraccarico variabile sulla soletta di base. La pressione corrispondente è indicata sotto «Forze nella parete e nella soletta di base».

**Sezione nella soletta di base, davanti alla faccia anteriore della parete**

$$
s = 0\,\mathrm{m}
$$

**Ciò che agisce oltre la sezione; positivo dove tende «soletta di base in basso»**

| Azione | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Peso della soletta di base | $-7.0$ | $-2.4$ | $1.35$ |
| Terreno sciolto sulla soletta di base davanti | $-9.0$ | $-3.1$ | $1.35$ |
| Pressione sotto il piano di posa della fondazione, con i coefficienti | $101.3$ | $36.3$ | $1.00$ |

**Momento alla sezione, con i coefficienti**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m}
$$

**Altezza statica**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Armatura per metro**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Forza di trazione dell’armatura snervata**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Altezza del diagramma rettangolare delle tensioni, per metro** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Altezza della zona compressa** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Braccio di leva interno**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Resistenza alla flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Momento rispetto alla resistenza alla flessione**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{M,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{Ed}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{28.8\,\mathrm{kNm}/\mathrm{m}} = 5.15 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Flessione – soletta di base dietro

Esaminato al filo e in 8 punti fino all’estremità libera; qui quello determinante.

Determinante: Peso favorevole, γ\_G,inf, senza carico verticale variabile. La pressione corrispondente è indicata sotto «Forze nella parete e nella soletta di base».

**Sezione nella soletta di base, dietro la faccia posteriore della parete**

$$
s = 0\,\mathrm{m}
$$

**Ciò che agisce oltre la sezione; positivo dove tende «soletta di base in alto»**

| Azione | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Peso della soletta di base | $21.0$ | $22.1$ | $1.00$ |
| Terreno sciolto sulla soletta di base dietro | $159.2$ | $167.1$ | $1.00$ |
| Pressione sotto il piano di posa della fondazione, con i coefficienti | $-107.6$ | $-79.4$ | $1.00$ |

**Momento alla sezione, con i coefficienti**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m}
$$

**Altezza statica**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Armatura per metro**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Forza di trazione dell’armatura snervata**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Altezza del diagramma rettangolare delle tensioni, per metro** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Altezza della zona compressa** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Braccio di leva interno**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Resistenza alla flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Momento rispetto alla resistenza alla flessione**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{M,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{Ed}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{109.8\,\mathrm{kNm}/\mathrm{m}} = 2.23 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: parete (il grado di conformità minimo).

### Forza di taglio

**Coefficiente dell’aggregato** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

#### Forza di taglio – parete

Esaminato a d\_v/2 dal filo e in 8 punti più all’esterno; qui quello determinante.

**Sezione nella parete, sopra la faccia superiore della soletta di base** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.126\,\mathrm{m}
$$

**Ciò che agisce oltre la sezione; positivo dove tende «faccia posteriore della parete»**

| Azione | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $48.8$ | $57.0$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $13.5$ | $23.5$ | $1.35$ |

**Forza di taglio alla sezione, con i coefficienti**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}
$$

**Altezza statica**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Momento nella sezione**

$$
m_{Ed} = 108.7\,\mathrm{kNm}/\mathrm{m}
$$

**Resistenza alla flessione nella sezione, per metro di larghezza** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
m_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Deformazione specifica dell’armatura** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{108.7\,\mathrm{kNm}/\mathrm{m}}{171.5\,\mathrm{kNm}/\mathrm{m}} = 1.38\,\text{‰}
$$

**Coefficiente per la resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 1.38\,\text{‰} \cdot 251 \cdot 1.2} = 0.7068 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7068 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 251\,\mathrm{mm} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Forza di taglio rispetto alla resistenza**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{V,\text{Wand}} = \frac{v_{Rd}}{V_{Ed}} = \frac{194.3\,\mathrm{kN}/\mathrm{m}}{84.1\,\mathrm{kN}/\mathrm{m}} = 2.31 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Forza di taglio – soletta di base davanti

Esaminato a d\_v/2 dal filo e in 8 punti più all’esterno; qui quello determinante.

Determinante: Peso sfavorevole, γ\_G,sup, con: Sovraccarico variabile sulla soletta di base. La pressione corrispondente è indicata sotto «Forze nella parete e nella soletta di base».

**Sezione nella soletta di base, davanti alla faccia anteriore della parete** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.172\,\mathrm{m}
$$

**Ciò che agisce oltre la sezione; positivo dove tende «soletta di base in basso»**

| Azione | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Peso della soletta di base | $-5.3$ | $-1.4$ | $1.35$ |
| Terreno sciolto sulla soletta di base davanti | $-6.8$ | $-1.8$ | $1.35$ |
| Pressione sotto il piano di posa della fondazione, con i coefficienti | $77.8$ | $20.9$ | $1.00$ |

**Forza di taglio alla sezione, con i coefficienti**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m}
$$

**Altezza statica**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Momento nella sezione**

$$
m_{Ed} = 16.6\,\mathrm{kNm}/\mathrm{m}
$$

**Resistenza alla flessione nella sezione, per metro di larghezza** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
m_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Deformazione specifica dell’armatura** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{16.6\,\mathrm{kNm}/\mathrm{m}}{148.1\,\mathrm{kNm}/\mathrm{m}} = 0.24\,\text{‰}
$$

**Coefficiente per la resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.24\,\text{‰} \cdot 343 \cdot 1.2} = 0.9086 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.9086 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 343\,\mathrm{mm} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Forza di taglio rispetto alla resistenza**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{V,\text{Fussplatte vorn}} = \frac{v_{Rd}}{V_{Ed}} = \frac{341.4\,\mathrm{kN}/\mathrm{m}}{61.6\,\mathrm{kN}/\mathrm{m}} = 5.54 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Forza di taglio – soletta di base dietro

> **Ipotesi:** La soletta di base dietro è appesa alla parete invece di appoggiarvi: si esamina perciò già al filo e non solo a d\_v/2 da esso (per impostazione, non verificato nella norma), e in 8 punti più all’esterno; qui quello determinante.

Determinante: Peso sfavorevole, γ\_G,sup, con: Sovraccarico variabile sulla soletta di base. La pressione corrispondente è indicata sotto «Forze nella parete e nella soletta di base».

**Sezione nella soletta di base, dietro la faccia posteriore della parete** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0\,\mathrm{m}
$$

**Ciò che agisce oltre la sezione; positivo dove tende «soletta di base in alto»**

| Azione | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Peso della soletta di base | $21.0$ | $22.1$ | $1.35$ |
| Terreno sciolto sulla soletta di base dietro | $159.2$ | $167.1$ | $1.35$ |
| Sovraccarico variabile sulla soletta di base | $21.0$ | $22.1$ | $1.50$ |
| Pressione sotto il piano di posa della fondazione, con i coefficienti | $-196.6$ | $-183.2$ | $1.00$ |

**Forza di taglio alla sezione, con i coefficienti**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m}
$$

**Altezza statica**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Momento nella sezione**

$$
m_{Ed} = 105.3\,\mathrm{kNm}/\mathrm{m}
$$

**Resistenza alla flessione nella sezione, per metro di larghezza** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
m_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Deformazione specifica dell’armatura** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{105.3\,\mathrm{kNm}/\mathrm{m}}{245.3\,\mathrm{kNm}/\mathrm{m}} = 0.93\,\text{‰}
$$

**Coefficiente per la resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.93\,\text{‰} \cdot 351 \cdot 1.2} = 0.7179 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7179 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 351\,\mathrm{mm} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Forza di taglio rispetto alla resistenza**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{V,\text{Fussplatte hinten}} = \frac{v_{Rd}}{V_{Ed}} = \frac{276\,\mathrm{kN}/\mathrm{m}}{78.2\,\mathrm{kN}/\mathrm{m}} = 3.53 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: parete (il grado di conformità minimo).

### Altezza della zona compressa

#### Altezza della zona compressa – parete

**Altezza statica**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Altezza della zona compressa al filo, dal diagramma rettangolare delle tensioni a flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Altezza della zona compressa relativa**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{251\,\mathrm{mm}} = 0.173
$$

**Limite dell’altezza della zona compressa relativa** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Altezza della zona compressa rispetto al suo limite**

$$
\left(x/d\right) = 0.173 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Grado di conformità**

$$
\alpha_{x/d,\text{Wand}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.173} = 2.03 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Altezza della zona compressa – soletta di base davanti

**Altezza statica**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Altezza della zona compressa al filo, dal diagramma rettangolare delle tensioni a flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = 26.2\,\mathrm{mm}
$$

**Altezza della zona compressa relativa**

$$
\left(x/d\right) = \frac{x}{d} = \frac{26.2\,\mathrm{mm}}{343\,\mathrm{mm}} = 0.077
$$

**Limite dell’altezza della zona compressa relativa** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Altezza della zona compressa rispetto al suo limite**

$$
\left(x/d\right) = 0.077 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Grado di conformità**

$$
\alpha_{x/d,\text{Fussplatte vorn}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.077} = 4.58 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Altezza della zona compressa – soletta di base dietro

**Altezza statica**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Altezza della zona compressa al filo, dal diagramma rettangolare delle tensioni a flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Altezza della zona compressa relativa**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{351\,\mathrm{mm}} = 0.124
$$

**Limite dell’altezza della zona compressa relativa** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Altezza della zona compressa rispetto al suo limite**

$$
\left(x/d\right) = 0.124 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Grado di conformità**

$$
\alpha_{x/d,\text{Fussplatte hinten}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.124} = 2.83 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: parete (il grado di conformità minimo).

### Rottura fragile

#### Rottura fragile – parete

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} = \frac{1}{1 + 0.5 \cdot 0.3/3} = 0.952 \quad \left(d_u\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.952 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.76\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Momento di fessurazione, per metro** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6} = 2.76\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.3\,\mathrm{m}\right)^{2}}{6} = 41.4\,\mathrm{kNm}/\mathrm{m}
$$

**Altezza statica**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Armatura per metro**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Forza di trazione dell’armatura snervata**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Altezza del diagramma rettangolare delle tensioni, per metro** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Altezza della zona compressa** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Braccio di leva interno**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Resistenza alla flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Resistenza alla flessione almeno pari al momento di fessurazione**

$$
M_{r} = 41.4\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{SV,\text{Wand}} = \frac{M_{Rd}}{M_{r}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{41.4\,\mathrm{kNm}/\mathrm{m}} = 4.14 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Rottura fragile – soletta di base davanti

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Momento di fessurazione, per metro** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Altezza statica**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Armatura per metro**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Forza di trazione dell’armatura snervata**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Altezza del diagramma rettangolare delle tensioni, per metro** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Altezza della zona compressa** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Braccio di leva interno**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Resistenza alla flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Resistenza alla flessione almeno pari al momento di fessurazione**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{SV,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{r}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 2.04 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Rottura fragile – soletta di base dietro

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Momento di fessurazione, per metro** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Altezza statica**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Armatura per metro**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Forza di trazione dell’armatura snervata**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Altezza del diagramma rettangolare delle tensioni, per metro** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Altezza della zona compressa** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Braccio di leva interno**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Resistenza alla flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Resistenza alla flessione almeno pari al momento di fessurazione**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{SV,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{r}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 3.38 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: soletta di base davanti (il grado di conformità minimo).

### Armatura minima contro la fessurazione

#### Armatura minima contro la fessurazione – faccia posteriore della parete

**Spessore attivo ai fini della fessurazione, al massimo 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Forza di fessurazione della metà tesa, per metro** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Armatura per metro**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensione ammissibile nell’acciaio (requisito normale)** *(SIA 262:2025, tabella 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ciò che l’armatura porta con la tensione ammissibile**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Armatura rispetto alla forza di fessurazione**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{MB,\text{Wand hinten}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 2.24 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Armatura minima contro la fessurazione – faccia anteriore della parete

**Spessore attivo ai fini della fessurazione, al massimo 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Forza di fessurazione della metà tesa, per metro** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Armatura per metro**

$$
a_{s,W,v} = \frac{\pi \cdot \varnothing_{W,v}^{2}}{4 \cdot s_{W,v}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensione ammissibile nell’acciaio (requisito normale)** *(SIA 262:2025, tabella 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ciò che l’armatura porta con la tensione ammissibile**

$$
n_s = a_{s,W,v} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armatura rispetto alla forza di fessurazione**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{MB,\text{Wand vorn}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Armatura minima contro la fessurazione – soletta di base in alto

**Spessore attivo ai fini della fessurazione, al massimo 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Forza di fessurazione della metà tesa, per metro** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Armatura per metro**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensione ammissibile nell’acciaio (requisito normale)** *(SIA 262:2025, tabella 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ciò che l’armatura porta con la tensione ammissibile**

$$
n_s = a_{s,F,o} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Armatura rispetto alla forza di fessurazione**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{MB,\text{Fussplatte oben}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.75 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Armatura minima contro la fessurazione – soletta di base in basso

**Spessore attivo ai fini della fessurazione, al massimo 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Forza di fessurazione della metà tesa, per metro** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Armatura per metro**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensione ammissibile nell’acciaio (requisito normale)** *(SIA 262:2025, tabella 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ciò che l’armatura porta con la tensione ammissibile**

$$
n_s = a_{s,F,u} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armatura rispetto alla forza di fessurazione**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{MB,\text{Fussplatte unten}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Armatura minima contro la fessurazione – parete, longitudinale

**Spessore attivo ai fini della fessurazione, al massimo 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Forza di fessurazione della metà tesa, per metro** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Armatura per metro**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensione ammissibile nell’acciaio (requisito normale)** *(SIA 262:2025, tabella 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ciò che l’armatura porta con la tensione ammissibile**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armatura rispetto alla forza di fessurazione**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{MB,\text{Wand längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Armatura minima contro la fessurazione – soletta di base, longitudinale

**Spessore attivo ai fini della fessurazione, al massimo 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Forza di fessurazione della metà tesa, per metro** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Armatura per metro**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Tensione ammissibile nell’acciaio (requisito normale)** *(SIA 262:2025, tabella 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Ciò che l’armatura porta con la tensione ammissibile**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Armatura rispetto alla forza di fessurazione**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{MB,\text{Fussplatte längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: soletta di base in basso (il grado di conformità minimo).

### Rottura del terreno di fondazione: Muro a L

### Dal muro di sostegno «Muro a L»

Questa voce appartiene al muro di sostegno «Muro a L»: ogni calcolo la ricrea a partire dal muro, e si può modificare solo lì. Due combinazioni del muro: il suo peso prima con γ\_G,sup = 1.35 e con i carichi verticali variabili, poi con γ\_G,inf = 1.00 e senza di essi (SIA 267:2013, 12.5.2.4, (82)); è determinante la più sfavorevole. La spinta delle terre porta γ\_G,Q in entrambe. La profondità t conta dal terreno davanti. Quanto sono grandi le forze lo dice lo sviluppo del muro. Per il sovraccarico laterale, la rottura del terreno di fondazione è calcolata con il terreno sotto il piano di posa della fondazione, «Morena», anche dove sopra si trova «Ghiaia sabbiosa» (per impostazione, non verificato nella norma).

> **Nota:** Il muro controlla da sé il ribaltamento, secondo il tipo 1 con γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, tabella 1); la tabella lo mostra pure.

**Angolo di attrito interno, caratteristico, «Morena»**

$$
\varphi'_k = 36{}^{\circ}
$$

**Fattore parziale dell’angolo di attrito interno** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angolo di attrito interno, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Coesione, caratteristica, «Morena»**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Fattore parziale della coesione** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_c = 1.5
$$

**Coesione, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Carico volumico del terreno, senza fattore parziale, «Morena»** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico del terreno sciolto sotto l’acqua sotterranea, saturo, «Morena»** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico dell’acqua sotterranea, «Acqua»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico del terreno immerso**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Sovraccarico permanente accanto alla fondazione** *(cap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Larghezza della fondazione**

$$
b = 3.1\,\mathrm{m}
$$

**Profondità del livello della falda più alto sotto il terreno** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Profondità del piano di posa della fondazione sotto il terreno**

$$
t = 1\,\mathrm{m}
$$

**Inclinazione del piano di posa della fondazione**

$$
\alpha = 0{}^{\circ}
$$

**Inclinazione del terreno**

$$
\beta = 0{}^{\circ}
$$

**Coefficiente di resistenza per la rottura del terreno di fondazione e lo scorrimento** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Rottura del terreno di fondazione

**Formula estesa della capacità portante** *(cap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Nota:** Taglio generale. Sotto plinti e fondazioni nastriformi, piastre flessibili e opere senza rigidezza sufficiente, il libro consiglia di assumere un taglio locale o di calcolare con una larghezza di circa b/2: lì il terreno sciolto può rompersi su entrambi i lati contemporaneamente (cap. 9.2.7).

> **Ipotesi:** Se il carico è eccentrico, nel fattore di profondità e per la massa scivolante vale ancora l’intero b: il libro non dice quale. Con b il fattore di profondità è più piccolo e la massa scivolante più grande, così che l’acqua sotterranea vi arriva prima – entrambi a favore di sicurezza (per impostazione, non verificato nella norma).

#### Fattori di capacità portante

**Fattore di capacità portante del sovraccarico laterale** *(cap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Fattore di capacità portante della coesione** *(cap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Fattore di capacità portante del peso della massa scivolante** *(cap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Massa scivolante e acqua sotterranea

**Estensione della massa scivolante** *(cap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 14.24\,\mathrm{m}
\end{aligned}
$$

**Profondità della massa scivolante** *(cap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 5.12\,\mathrm{m}
\end{aligned}
$$

> **Ipotesi:** Il terreno è omogeneo fino a H\_Gl sotto il piano di posa della fondazione, come presuppone il libro (cap. 9.2.10). In presenza di strati, SIA 267:2013, 8.4.4.1, ammette valori mediati con prudenza sugli strati interessati dalla rottura.

**Sovrapressione litostatica alla quota del piano di posa della fondazione, Caso 2: acqua sotterranea al livello del piano di posa della fondazione** *(cap. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Carico volumico nella massa scivolante, sotto falda** *(cap. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Forma, profondità, terreno e base

Fondazione nastriforme: L tende all’infinito e b/L a zero – i fattori di forma valgono 1.

**Fattore di forma della coesione** *(cap. 9.2.12, tabella 9.2.13)*

$$
s_c = 1
$$

**Fattore di forma del sovraccarico laterale** *(cap. 9.2.12, tabella 9.2.13)*

$$
s_q = 1
$$

**Fattore di forma del peso della massa scivolante** *(cap. 9.2.12, tabella 9.2.13)*

$$
s_{\gamma} = 1
$$

**Misura angolare della profondità di incastro, in gradi** *(cap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{3.1\,\mathrm{m}} = 17.9{}^{\circ}
$$

**Fattore di profondità della coesione** *(cap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 17.9 = 1.13 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di profondità del sovraccarico laterale** *(cap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 17.9 \\
  &= 1.09 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Fattore di profondità del peso della massa scivolante** *(cap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Fattore di inclinazione del terreno della coesione** *(cap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Fattore di inclinazione del terreno del sovraccarico e della massa scivolante** *(cap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Per il peso della massa scivolante vale lo stesso fattore: g\_γ = g\_q.

**Fattore di inclinazione della base della coesione** *(cap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Fattore di inclinazione della base del sovraccarico laterale** *(cap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di inclinazione della base del peso della massa scivolante** *(cap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Ipotesi:** b\_γ con tan φ come nella tabella 9.2.18 – il testo del capitolo riporta tan α; la tabella e la formula di b\_q usano tan φ.

#### Rottura del terreno di fondazione – Peso sfavorevole, γ\_G,sup

Il carico è eccentrico: si calcola sulla superficie efficace su cui è centrato (SIA 267:2013, figura 4; cap. 9.2.11).

**Momento attorno all’asse longitudinale; sposta il carico trasversalmente**

$$
M_b = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{40.7\,\mathrm{kNm}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 0.121\,\mathrm{m}
$$

**Larghezza efficace** *(SIA 267:2013, figura 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.121\,\mathrm{m}\right| = 2.86\,\mathrm{m}
$$

**Inclinazione del carico** *(cap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 13.2{}^{\circ}
$$

**Fattore di inclinazione del carico del sovraccarico laterale** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.55
\end{aligned}
$$

**Fattore di inclinazione del carico della coesione** *(cap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.55 - \frac{1 - 0.55}{21.1 - 1} = 0.53
$$

**Fattore di inclinazione del carico del peso della massa scivolante** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.43
\end{aligned}
$$

**Tensione di rottura sul piano di posa della fondazione** *(cap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.53 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.55 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.86\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.43 \cdot 1 \cdot 1 \\
  &= 518.9\,\mathrm{kPa}
\end{aligned}
$$

**Resistenza alla rottura del terreno di fondazione** *(cap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 518.9\,\mathrm{kPa}\right] \cdot 2.86\,\mathrm{m}}{1.2} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
N_{Ed} = 336.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{1235.9\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 3.67 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Rottura del terreno di fondazione – Peso favorevole, γ\_G,inf

Il carico è eccentrico: si calcola sulla superficie efficace su cui è centrato (SIA 267:2013, figura 4; cap. 9.2.11).

**Momento attorno all’asse longitudinale; sposta il carico trasversalmente**

$$
M_b = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{73.9\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.327\,\mathrm{m}
$$

**Larghezza efficace** *(SIA 267:2013, figura 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.327\,\mathrm{m}\right| = 2.45\,\mathrm{m}
$$

**Inclinazione del carico** *(cap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 19.2{}^{\circ}
$$

**Fattore di inclinazione del carico del sovraccarico laterale** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.41
\end{aligned}
$$

**Fattore di inclinazione del carico della coesione** *(cap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.41 - \frac{1 - 0.41}{21.1 - 1} = 0.38
$$

**Fattore di inclinazione del carico del peso della massa scivolante** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.27
\end{aligned}
$$

**Tensione di rottura sul piano di posa della fondazione** *(cap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.38 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.41 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.45\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.27 \cdot 1 \cdot 1 \\
  &= 346.7\,\mathrm{kPa}
\end{aligned}
$$

**Resistenza alla rottura del terreno di fondazione** *(cap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 346.7\,\mathrm{kPa}\right] \cdot 2.45\,\mathrm{m}}{1.2} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{706.6\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 3.12 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: Peso favorevole, γ\_G,inf (il grado di conformità minimo).

**Attrito alla base rispetto all’angolo di attrito interno, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Scorrimento

**Attrito alla base, valore caratteristico** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Attrito alla base, valore di dimensionamento** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

La coesione non conta nel giunto alla base: SIA 267:2013, 8.4.1.2, la ammette solo dove è certo che permanga stabilmente.

#### Scorrimento – Peso sfavorevole, γ\_G,sup

**Resistenza allo scorrimento** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{336.8\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{163.8\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 2.08 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Scorrimento – Peso favorevole, γ\_G,inf

**Resistenza allo scorrimento** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{226.1\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{110\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 1.39 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: Peso favorevole, γ\_G,inf (il grado di conformità minimo).

### Cedimento: Muro a L

### Dal muro di sostegno «Muro a L»

Questa voce appartiene al muro di sostegno «Muro a L»: ogni calcolo la ricrea a partire dal muro, e si può modificare solo lì. Dal muro in esercizio: la pressione media nel piano di posa della fondazione, σ = 79.7 kN/m². Fino alla tensione efficace che il terreno sciolto vi portava prima dello scavo, contata dal terreno davanti, σ'\_v = 21.6 kN/m², essa lo comprime di nuovo, q\_W = 21.6 kN/m²; il resto lo comprime come primo caricamento, q\_E = 58.1 kN/m². Anche il rinterro preme sul terreno di fondazione; l’app non calcola il suo cedimento.

> **Nota:** La soletta di base non è rigida, K \< 0.1 (Kap. 11.3): il cedimento si calcola come flessibile, sotto il centro.

> **Ipotesi:** L’eccentricità del carico inclina la fondazione; il cedimento è calcolato con la pressione media (per impostazione, non verificato nella norma).

**Larghezza della fondazione**

$$
B = 3.1\,\mathrm{m}
$$

**Pressione da ricarico** *(cap. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione da primo carico** *(cap. 8.5)*

$$
q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Cedimento ammissibile, da stabilire per ogni opera** *(SIA 267:2013, 8.5.4.1; cap. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Spessore massimo di uno strato parziale** *(cap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Spessore di Strato 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**Valore M\_E di Strato 1, primo carico, «Morena»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valore M\_E di Strato 1, ricarico, «Morena»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Cedimento

**Cedimento di uno strato parziale** *(cap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Fattore d’influenza sotto il centro

Fondazione nastriforme flessibile: si calcola sotto il centro, dove il bacino di cedimento è più profondo.

**Distanza del centro dal bordo** *(cap. 8.10)*

$$
y_M = \frac{B}{2} = \frac{3.1\,\mathrm{m}}{2} = 1.55\,\mathrm{m}
$$

**Fattore d’influenza della fondazione nastriforme: la formula dell’angolo quando la lunghezza a tende all’infinito – da ogni lato del punto due rettangoli, in lungo nelle due direzioni** *(cap. 3.5; allegato, tabella A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Strati parziali

Ogni strato in strati parziali di uguale spessore di al massimo Δz\_max = 0.5 m; J al limite superiore e inferiore, mediato (cap. 8.3, tabella 8.4). z a partire dal piano di posa della fondazione.

**Cedimento per strato parziale**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | $0.00$ | $0.49$ | $1.000$ | $0.988$ | $0.994$ | $0.04$ | $0.28$ |
| Morena | $0.49$ | $0.98$ | $0.988$ | $0.928$ | $0.958$ | $0.04$ | $0.27$ |
| Morena | $0.98$ | $1.47$ | $0.928$ | $0.834$ | $0.881$ | $0.04$ | $0.25$ |
| Morena | $1.47$ | $1.96$ | $0.834$ | $0.735$ | $0.785$ | $0.03$ | $0.22$ |
| Morena | $1.96$ | $2.45$ | $0.735$ | $0.646$ | $0.690$ | $0.03$ | $0.20$ |
| Morena | $2.45$ | $2.95$ | $0.646$ | $0.571$ | $0.608$ | $0.03$ | $0.17$ |
| Morena | $2.95$ | $3.44$ | $0.571$ | $0.508$ | $0.540$ | $0.02$ | $0.15$ |
| Morena | $3.44$ | $3.93$ | $0.508$ | $0.457$ | $0.483$ | $0.02$ | $0.14$ |
| Morena | $3.93$ | $4.42$ | $0.457$ | $0.414$ | $0.435$ | $0.02$ | $0.12$ |
| Morena | $4.42$ | $4.91$ | $0.414$ | $0.377$ | $0.396$ | $0.02$ | $0.11$ |
| Morena | $4.91$ | $5.40$ | $0.377$ | $0.347$ | $0.362$ | $0.02$ | $0.10$ |

**Cedimento per strato**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.30$ | $2.03$ | $2.34$ |

Alla base dello strato più profondo, z = 5.40 m sotto il piano di posa della fondazione, arriva ancora J = 0.347 della pressione; al di sotto il terreno di fondazione è considerato incomprimibile (cap. 8.4).

#### Cedimento rispetto al cedimento ammissibile

**Cedimento da ricarico** *(cap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.3\,\mathrm{mm}
$$

**Cedimento da primo carico** *(cap. 8.5)*

$$
s_E = \sum \Delta s_E = 2\,\mathrm{mm}
$$

**Cedimento** *(cap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.3\,\mathrm{mm} + 2\,\mathrm{mm} = 2.3\,\mathrm{mm}
$$

**Cedimento rispetto al cedimento ammissibile**

$$
s = 2.3\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Grado di conformità**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{2.3\,\mathrm{mm}} = 8.56 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Muro di sostegno: Muro a gravità

**Altezza del muro dal piano di posa della fondazione alla sommità**

$$
H = 3\,\mathrm{m}
$$

**Larghezza del muro in alto**

$$
d_o = 0.5\,\mathrm{m}
$$

**Sporgenza della faccia anteriore verso il basso**

$$
a_V = 1.1\,\mathrm{m}
$$

**Sporgenza della faccia posteriore verso il basso**

$$
a_H = 0.4\,\mathrm{m}
$$

**Inclinazione del terreno dietro il muro** *(cap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Sovraccarico permanente sul terreno** *(cap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Sovraccarico variabile sul terreno** *(cap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Profondità del piano di posa della fondazione sotto il terreno davanti**

$$
t = 1\,\mathrm{m}
$$

**Sforzo normale permanente in testa al muro**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Forza orizzontale permanente in testa al muro**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Momento permanente in testa al muro**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Sforzo normale variabile in testa al muro**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Forza orizzontale variabile in testa al muro**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Momento variabile in testa al muro**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Quota della spinta delle terre a riposo nella spinta delle terre attiva maggiorata**

$$
\mu = 0.5
$$

**Coefficiente di carico del peso, sfavorevole** *(SIA 260:2013, tabella 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Coefficiente di carico del peso, favorevole, per la rottura del terreno di fondazione e lo scorrimento** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Coefficiente di carico del peso, favorevole, per il ribaltamento** *(SIA 260:2013, 4.4.3.2, tabella 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Coefficiente di carico dei carichi variabili diversi dalla spinta delle terre** *(SIA 260:2013, tabella 1)*

$$
\gamma_Q = 1.5
$$

**Coefficiente di carico della spinta delle terre dovuta al terreno sciolto e al sovraccarico** *(SIA 260:2013, tabella 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Quota dei carichi variabili in esercizio**

$$
\psi = 1
$$

**Spessore di Strato 1**

$$
d_{1} = 2.4\,\mathrm{m}
$$

**Carico volumico di Strato 1 sopra l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 1 sotto l’acqua sotterranea, «Ghiaia sabbiosa»**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 1, caratteristico, «Ghiaia sabbiosa»**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Coesione di Strato 1, caratteristica, «Ghiaia sabbiosa»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Spessore di Strato 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Carico volumico di Strato 2 sopra l’acqua sotterranea, «Morena»**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico di Strato 2 sotto l’acqua sotterranea, «Morena»**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Angolo di attrito interno di Strato 2, caratteristico, «Morena»**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Coesione di Strato 2, caratteristica, «Morena»**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Accelerazione di gravità per il peso proprio (secondo l’utente)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Forma

> **Ipotesi:** Il muro in sezione, per metro di lunghezza. x conta dallo spigolo anteriore del piano di posa della fondazione verso il retro, la profondità dalla sommità del muro verso il basso; gli strati sono orizzontali, davanti come dietro.

**Larghezza del piano di posa della fondazione**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

#### Pesi

**Peso per volume del calcestruzzo non armato**

$$
\gamma_c = \rho_c \cdot g = 2400\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 24\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Peso del muro**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H = 24\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.5\,\mathrm{m} + 2\,\mathrm{m}}{2} \cdot 3\,\mathrm{m} = 90\,\mathrm{kN}/\mathrm{m}
$$

Il terreno sciolto su una faccia anteriore inclinata conta come peso, sopra l’acqua sotterranea con γ, sotto con γ\_g. Un peso alla distanza x dallo spigolo anteriore ruota con G · (B/2 − x) attorno al centro del piano di posa della fondazione.

**I pesi e la loro posizione**

| Corpo | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Muro | $G_M$ | $90.0$ | $1.140$ |
| Terreno sciolto sulla faccia anteriore | $G_V$ | $3.9$ | $0.121$ |

### Spinta delle terre per la stabilità

> **Ipotesi:** La spinta delle terre agisce direttamente sulla faccia posteriore del muro, inclinata dove lo è la faccia, con l’attrito di un muro ruvido (SIA 267:2013, 12.4.2.2).

> **Ipotesi:** La parete in sezione, per metro di lunghezza. La profondità z si misura in verticale verso il basso dalla testa della parete; gli strati giacciono orizzontali uno sotto l’altro a partire dalla testa, il terreno inizia alla testa ed è inclinato di β. Il sovraccarico è illimitato e uniforme sul terreno, per metro quadrato in pianta; sotto il livello della falda l’acqua è idrostatica.

> **Ipotesi:** α è positivo dove la testa della parete sporge sopra il terreno sciolto, β dove il terreno sale allontanandosi dalla parete, δ dove il terreno sciolto scende lungo la parete (cap. 9.3.13, figura 9.3.12 e 9.3.13). e\_h spinge contro la parete, e\_v è positivo dove il terreno sciolto trascina la parete verso il basso.

> **Ipotesi:** La spinta delle terre è un’azione del terreno di fondazione: calcolata con i valori caratteristici del terreno sciolto (SIA 261:2020, 4.3.2.1, eq. (2)), dimensionata con il coefficiente di carico della SIA 260 (SIA 267:2013, 5.3.3.1). I fattori parziali γ\_φ e γ\_c (SIA 267:2013, tabella 1) quindi non intervengono.

#### Parete e terreno sciolto

**Parete**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | nessun’acqua sotterranea | – |

Si calcola la spinta delle terre attiva. La parete è scabra: δ = 2/3 · φ'\_k per la spinta delle terre attiva, δ = β per la spinta delle terre a riposo, δ = −φ'\_k / 2 per la spinta passiva (SIA 267:2013, 12.4.2.2, eq. (74) a (76)).

**Strati**

| Strato | Comportamento | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | drenato | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Morena | drenato | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficienti

**Spinta delle terre attiva secondo Coulomb** *(cap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Orizzontale e verticale** *(cap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Spinta delle terre attiva**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Morena | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

#### Distribuzione lungo la profondità

**Tensioni nel terreno sciolto** *(cap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Spinta delle terre attiva** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Dove la spinta delle terre attiva con coesione sarebbe sotto 5 kN/m², vale 5 kN/m² (SIA 261:2020, 4.3.2.2). Fin dove è per impostazione, non verificato nella norma: finché il valore calcolato raggiunge 5 kN/m² – così la distribuzione non salta.

Il contributo del sovraccarico variabile è la spinta delle terre con esso meno quella senza di esso; dove esso sposta la zona di trazione, può essere localmente negativo.

**Distribuzione, caratteristica**

| $z\ [\mathrm{m}]$ | Strato | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Ghiaia sabbiosa | $0.00$ | $0.00$ | $2.92$ | $1.61$ | $0.00$ |
| $2.40$ | Ghiaia sabbiosa | $50.40$ | $0.00$ | $17.64$ | $9.75$ | $0.00$ |
| $2.40$ | Morena | $50.40$ | $0.00$ | $10.08$ | $6.20$ | $0.00$ |
| $3.00$ | Morena | $63.60$ | $0.00$ | $13.37$ | $8.22$ | $0.00$ |

#### Risultanti

**Forza e punto di applicazione per metro di parete**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valori caratteristici**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $23.2$ | $13.2$ | $1.87$ | $1.89$ |
| Sovraccarico variabile | $8.5$ | $4.8$ | $1.46$ | $1.49$ |
| Acqua | $0.0$ | $0.0$ | – | – |
| Totale | $31.7$ | $18.0$ | $1.76$ | $1.78$ |

### Spinta delle terre per il calcestruzzo e l’esercizio

In esercizio il muro si sposta meno, e dietro di esso si compatta: lì vale di regola almeno la spinta delle terre attiva maggiorata (SIA 267:2013, 12.4.3.2, 12.4.3.3). Con essa si calcola anche il calcestruzzo.

#### Parete e terreno sciolto

**Parete**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | nessun’acqua sotterranea | – |

Si calcola la spinta delle terre attiva maggiorata, con μ = 0.5 tra la spinta delle terre attiva e la spinta delle terre a riposo. La parete è scabra: δ = 2/3 · φ'\_k per la spinta delle terre attiva, δ = β per la spinta delle terre a riposo, δ = −φ'\_k / 2 per la spinta passiva (SIA 267:2013, 12.4.2.2, eq. (74) a (76)).

**Strati**

| Strato | Comportamento | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | drenato | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Morena | drenato | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Coefficienti

**Spinta delle terre attiva secondo Coulomb** *(cap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Coefficiente di spinta delle terre a riposo per un terreno sciolto normalmente consolidato** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Orizzontale e verticale** *(cap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Spinta delle terre attiva**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Morena | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

**Spinta delle terre a riposo**

| Strato | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $32.0$ | $0.0$ | $0.470$ | $0.466$ | $0.062$ |
| Morena | $36.0$ | $0.0$ | $0.412$ | $0.409$ | $0.054$ |

#### Distribuzione lungo la profondità

**Tensioni nel terreno sciolto** *(cap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Spinta delle terre attiva** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Spinta delle terre a riposo** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Attiva maggiorata, per componente** *(per impostazione, non verificato nella norma)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Ipotesi:** La quota μ è per impostazione, non verificata nella norma; l’impostazione è μ = 0.5, la media tra la spinta delle terre attiva e la spinta delle terre a riposo.

La spinta delle terre a riposo si calcola senza coesione.

Sulla parete inclinata K\_0 vale come su una parete verticale, a δ dalla normale alla parete – per impostazione, non verificato nella norma.

Dove la spinta delle terre attiva con coesione sarebbe sotto 5 kN/m², vale 5 kN/m² (SIA 261:2020, 4.3.2.2). Fin dove è per impostazione, non verificato nella norma: finché il valore calcolato raggiunge 5 kN/m² – così la distribuzione non salta.

Il contributo del sovraccarico variabile è la spinta delle terre con esso meno quella senza di esso; dove esso sposta la zona di trazione, può essere localmente negativo.

**Distribuzione, caratteristica**

| $z\ [\mathrm{m}]$ | Strato | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Ghiaia sabbiosa | $0.00$ | $0.00$ | $3.79$ | $1.12$ | $0.00$ |
| $2.40$ | Ghiaia sabbiosa | $50.40$ | $0.00$ | $22.89$ | $6.75$ | $0.00$ |
| $2.40$ | Morena | $50.40$ | $0.00$ | $17.38$ | $4.74$ | $0.00$ |
| $3.00$ | Morena | $63.60$ | $0.00$ | $21.72$ | $6.12$ | $0.00$ |

#### Risultanti

**Forza e punto di applicazione per metro di parete**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Valori caratteristici**

| Causa | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Terreno sciolto con sovraccarico permanente | $32.7$ | $9.4$ | $1.93$ | $1.91$ |
| Sovraccarico variabile | $11.1$ | $3.3$ | $1.47$ | $1.48$ |
| Acqua | $0.0$ | $0.0$ | – | – |
| Totale | $43.7$ | $12.7$ | $1.81$ | $1.80$ |

> **Ipotesi:** Senza acqua sotterranea: un drenaggio mantiene l’acqua dietro il muro sotto il piano di posa della fondazione. La rottura del terreno di fondazione si calcola con un livello dell’acqua alla sua altezza.

### Forze alla base

N preme verso il basso, T spinge in avanti, M ruota attorno al centro del piano di posa della fondazione ed è positivo dove aumenta la pressione allo spigolo anteriore. Tutte le forze per metro di muro.

**Somma alla base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Peso sfavorevole, γ\_G,sup

Per la rottura del terreno di fondazione e lo scorrimento: il peso sfavorevole, con i carichi verticali variabili.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $1.35$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $1.35$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 151\,\mathrm{kN}/\mathrm{m}
$$

**Taglio alla base**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 106.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 44.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Peso favorevole, γ\_G,inf

Per la rottura del terreno di fondazione e lo scorrimento: il peso favorevole, senza i carichi verticali variabili.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 118.2\,\mathrm{kN}/\mathrm{m}
$$

**Taglio alla base**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 94.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 23.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Ribaltamento, tipo 1

Per il ribaltamento, stato limite di tipo 1: il peso favorevole; un carico verticale variabile conta solo dove aumenta l’eccentricità.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $0.90$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $0.90$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 91.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 17.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Esercizio, per il nocciolo centrale d’inerzia

In esercizio, per il nocciolo centrale d’inerzia: tutto con coefficiente 1, i carichi variabili moltiplicati per ψ; un carico verticale variabile conta solo dove aumenta l’eccentricità.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Spinta delle terre dovuta al sovraccarico variabile | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Esercizio, per il cedimento

In esercizio, per il cedimento: tutto con coefficiente 1, i carichi variabili moltiplicati per ψ.

**Azioni, caratteristiche, e i loro coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Spinta delle terre dovuta al sovraccarico variabile | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Forze nel muro

> **Ipotesi:** Il calcestruzzo non armato è adatto a elementi massicci soprattutto compressi, senza terremoto rilevante e senza coazione (SIA 262:2025, 5.5.1.1). La resistenza alla trazione non conta.

> **Ipotesi:** Il muro si esamina in 10 giunti equidistanti e orizzontali. Sopra ciascuno agisce ciò che agisce alla base su tutto il muro, con la spinta delle terre per il calcestruzzo e l’esercizio; l’acqua preme anche nel giunto. Si calcola con γ\_G,sup = 1.35 e γ\_G,inf = 1.00, sia con sia senza lo sforzo normale variabile in testa con γ\_Q = 1.50 – secondo indicazione, non cercato nella fonte.

**I giunti, z dall’alto: spessore, forze nel caso con la massima eccentricità e eccentricità in esercizio**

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

#### Non calcolato

> **Nota:** Senza armatura nulla distribuisce le fessure dovute al ritiro e alla temperatura: aiutano giunti di dilatazione trasversali al muro (SIA 262:2025, 5.4.1).

> **Nota:** Non è calcolata la pressione dovuta alla compattazione dietro il muro (SIA 267:2013, 12.4.3.6).

> **Nota:** Questa app non controlla se l’intero pendio scivola con il muro: lo calcola l’app «Scarpata».

### Ribaltamento

Alla base, dal calcolo del muro – Ribaltamento, tipo 1.

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e = \frac{M_S}{N_S} = \frac{24.6\,\mathrm{kNm}/\mathrm{m}}{108.8\,\mathrm{kN}/\mathrm{m}} = 0.226\,\mathrm{m}
$$

**Larghezza del piano di posa della fondazione**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Eccentricità limite: il doppio del raggio del nocciolo centrale d’inerzia** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**Il giunto alla base si apre al massimo fino all’asse**

$$
\left|e\right| = 0.226\,\mathrm{m} \quad \le \quad e_{gr} = 0.667\,\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.226\,\mathrm{m}} = 2.95 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Risultante nel nocciolo centrale d’inerzia

Alla base, dal calcolo del muro – Esercizio, per il nocciolo centrale d’inerzia.

**Sforzo normale sul piano di posa della fondazione**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del piano di posa della fondazione, positivo in avanti**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e = \frac{M_S}{N_S} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

**Larghezza del piano di posa della fondazione**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Raggio del nocciolo centrale d’inerzia** *(cap. 11.4)*

$$
e_K = \frac{B}{6} = \frac{2\,\mathrm{m}}{6} = 0.333\,\mathrm{m}
$$

**La risultante sta nel nocciolo centrale d’inerzia**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_K = 0.333\,\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.333\,\mathrm{m}}{0.3\,\mathrm{m}} = 1.11 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Compressione eccentrica nel muro

Esaminato in 10 giunti equidistanti e orizzontali, il più basso alla base; qui quello determinante.

Determinante: Peso favorevole, γ\_G,inf, senza carico verticale variabile.

**Profondità del giunto sotto la sommità del muro**

$$
z = 3\,\mathrm{m}
$$

**Ciò che agisce sopra il giunto, caratteristico, e i coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Spessore del muro al giunto**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Sforzo normale nel giunto**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del giunto, positivo in avanti**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità nel giunto**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Resistenza alla compressione del calcestruzzo non armato** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

Il calcestruzzo non porta trazione: la zona compressa è centrata sulla risultante ed è larga d − 2·\|e\|. Con la sua piena resistenza alla compressione ne segue la massima eccentricità.

**Massima eccentricità che il calcestruzzo può portare** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right) = \frac{2\,\mathrm{m}}{2} \cdot \left(1 - \frac{111.1\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 0.997\,\mathrm{m}
$$

**Eccentricità al massimo quanto il calcestruzzo può portare**

$$
\left|e\right| = 0.418\,\mathrm{m} \quad \le \quad e_{Rd} = 0.997\,\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,M-N} = \frac{e_{Rd}}{\left|e\right|} = \frac{0.997\,\mathrm{m}}{0.418\,\mathrm{m}} = 2.38 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Giunto aperto nel muro

Esaminato in 10 giunti equidistanti e orizzontali, il più basso alla base; qui quello determinante.

**Profondità del giunto sotto la sommità del muro**

$$
z = 3\,\mathrm{m}
$$

**Ciò che agisce sopra il giunto, caratteristico, e i coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Spinta delle terre dovuta al sovraccarico variabile | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Spessore del muro al giunto**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Sforzo normale nel giunto**

$$
N_{ser} = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del giunto, positivo in avanti**

$$
M_{ser} = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità nel giunto**

$$
e = \frac{M_{ser}}{N_{ser}} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

> **Ipotesi:** In esercizio un giunto nel muro può aprirsi al massimo fino a metà – secondo indicazione, non cercato nella fonte: per il calcestruzzo non armato (SIA 262:2025, 5.5.1) non è dato alcun limite.

**Limite dell’eccentricità in esercizio**

$$
e_{max} = \frac{d}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**Il giunto si apre al massimo fino a metà**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_{max} = 0.667\,\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,KL} = \frac{e_{max}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.3\,\mathrm{m}} = 2.22 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Taglio nel muro

Esaminato in 10 giunti equidistanti e orizzontali, il più basso alla base; qui quello determinante.

Determinante: Peso favorevole, γ\_G,inf, senza carico verticale variabile.

**Profondità del giunto sotto la sommità del muro**

$$
z = 3\,\mathrm{m}
$$

**Ciò che agisce sopra il giunto, caratteristico, e i coefficienti**

| Azione | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Muro | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Terreno sciolto sulla faccia anteriore | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Spinta delle terre dovuta al terreno sciolto e al sovraccarico permanente | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Spinta delle terre dovuta al sovraccarico variabile | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Spessore del muro al giunto**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Taglio nel giunto**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}
$$

**Sforzo normale nel giunto**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Momento attorno al centro del giunto, positivo in avanti**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità nel giunto**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Larghezza compressa del giunto** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right| = 2\,\mathrm{m} - 2 \cdot 0.418\,\mathrm{m} = 1.164\,\mathrm{m}
$$

**Compressione nel giunto, qui positiva**

$$
\sigma_d = \frac{N_{Ed}}{d_c} = \frac{111.1\,\mathrm{kN}/\mathrm{m}}{1.164\,\mathrm{m}} = 0.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Coefficiente di adesione, giunto di ripresa liscio** *(SIA 262:2025, 4.3.4.3.2, (54), tabella 11)*

$$
k_{c\tau} = 0.27
$$

**Coefficiente di attrito, giunto di ripresa liscio** *(SIA 262:2025, 4.3.4.3.2, (54), tabella 11)*

$$
k_{c\sigma} = 0.6
$$

**Resistenza al taglio del giunto** *(SIA 262:2025, 4.3.4.3.2, (54), tabella 11)*

$$
\begin{aligned}
  \tau_{cd,red} &= \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right) \\
  &= \min\left(0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} + 0.6 \cdot 0.1\,\mathrm{N}/\mathrm{mm}^{2};\; 0.30 \cdot 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}\right) \\
  &= 0.35\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Resistenza del giunto al taglio**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c = 0.35\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.164\,\mathrm{m} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Taglio contro la resistenza del giunto**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,V} = \frac{V_{Rd}}{V_{Ed}} = \frac{410.8\,\mathrm{kN}/\mathrm{m}}{59.1\,\mathrm{kN}/\mathrm{m}} = 6.96 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Rottura del terreno di fondazione: Muro a gravità

### Dal muro di sostegno «Muro a gravità»

Questa voce appartiene al muro di sostegno «Muro a gravità»: ogni calcolo la ricrea a partire dal muro, e si può modificare solo lì. Due combinazioni del muro: il suo peso prima con γ\_G,sup = 1.35 e con i carichi verticali variabili, poi con γ\_G,inf = 1.00 e senza di essi (SIA 267:2013, 12.5.2.4, (82)); è determinante la più sfavorevole. La spinta delle terre porta γ\_G,Q in entrambe. La profondità t conta dal terreno davanti. Quanto sono grandi le forze lo dice lo sviluppo del muro. Per il sovraccarico laterale, la rottura del terreno di fondazione è calcolata con il terreno sotto il piano di posa della fondazione, «Morena», anche dove sopra si trova «Ghiaia sabbiosa» (per impostazione, non verificato nella norma).

> **Nota:** Il muro controlla da sé il ribaltamento, secondo il tipo 1 con γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, tabella 1); la tabella lo mostra pure.

**Angolo di attrito interno, caratteristico, «Morena»**

$$
\varphi'_k = 36{}^{\circ}
$$

**Fattore parziale dell’angolo di attrito interno** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Angolo di attrito interno, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Coesione, caratteristica, «Morena»**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Fattore parziale della coesione** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_c = 1.5
$$

**Coesione, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Carico volumico del terreno, senza fattore parziale, «Morena»** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico del terreno sciolto sotto l’acqua sotterranea, saturo, «Morena»** *(SIA 267:2013, 5.3.2.2, tabella 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico dell’acqua sotterranea, «Acqua»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Carico volumico del terreno immerso**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Sovraccarico permanente accanto alla fondazione** *(cap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Larghezza della fondazione**

$$
b = 2\,\mathrm{m}
$$

**Profondità del livello della falda più alto sotto il terreno** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Profondità del piano di posa della fondazione sotto il terreno**

$$
t = 1\,\mathrm{m}
$$

**Inclinazione del piano di posa della fondazione**

$$
\alpha = 0{}^{\circ}
$$

**Inclinazione del terreno**

$$
\beta = 0{}^{\circ}
$$

**Coefficiente di resistenza per la rottura del terreno di fondazione e lo scorrimento** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Rottura del terreno di fondazione

**Formula estesa della capacità portante** *(cap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Nota:** Taglio generale. Sotto plinti e fondazioni nastriformi, piastre flessibili e opere senza rigidezza sufficiente, il libro consiglia di assumere un taglio locale o di calcolare con una larghezza di circa b/2: lì il terreno sciolto può rompersi su entrambi i lati contemporaneamente (cap. 9.2.7).

> **Ipotesi:** Se il carico è eccentrico, nel fattore di profondità e per la massa scivolante vale ancora l’intero b: il libro non dice quale. Con b il fattore di profondità è più piccolo e la massa scivolante più grande, così che l’acqua sotterranea vi arriva prima – entrambi a favore di sicurezza (per impostazione, non verificato nella norma).

#### Fattori di capacità portante

**Fattore di capacità portante del sovraccarico laterale** *(cap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Fattore di capacità portante della coesione** *(cap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Fattore di capacità portante del peso della massa scivolante** *(cap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Massa scivolante e acqua sotterranea

**Estensione della massa scivolante** *(cap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 9.19\,\mathrm{m}
\end{aligned}
$$

**Profondità della massa scivolante** *(cap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 3.31\,\mathrm{m}
\end{aligned}
$$

> **Ipotesi:** Il terreno è omogeneo fino a H\_Gl sotto il piano di posa della fondazione, come presuppone il libro (cap. 9.2.10). In presenza di strati, SIA 267:2013, 8.4.4.1, ammette valori mediati con prudenza sugli strati interessati dalla rottura.

**Sovrapressione litostatica alla quota del piano di posa della fondazione, Caso 2: acqua sotterranea al livello del piano di posa della fondazione** *(cap. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Carico volumico nella massa scivolante, sotto falda** *(cap. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Forma, profondità, terreno e base

Fondazione nastriforme: L tende all’infinito e b/L a zero – i fattori di forma valgono 1.

**Fattore di forma della coesione** *(cap. 9.2.12, tabella 9.2.13)*

$$
s_c = 1
$$

**Fattore di forma del sovraccarico laterale** *(cap. 9.2.12, tabella 9.2.13)*

$$
s_q = 1
$$

**Fattore di forma del peso della massa scivolante** *(cap. 9.2.12, tabella 9.2.13)*

$$
s_{\gamma} = 1
$$

**Misura angolare della profondità di incastro, in gradi** *(cap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{2\,\mathrm{m}} = 26.6{}^{\circ}
$$

**Fattore di profondità della coesione** *(cap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 26.6 = 1.19 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di profondità del sovraccarico laterale** *(cap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 26.6 \\
  &= 1.13 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Fattore di profondità del peso della massa scivolante** *(cap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Fattore di inclinazione del terreno della coesione** *(cap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Fattore di inclinazione del terreno del sovraccarico e della massa scivolante** *(cap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Per il peso della massa scivolante vale lo stesso fattore: g\_γ = g\_q.

**Fattore di inclinazione della base della coesione** *(cap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Fattore di inclinazione della base del sovraccarico laterale** *(cap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di inclinazione della base del peso della massa scivolante** *(cap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Ipotesi:** b\_γ con tan φ come nella tabella 9.2.18 – il testo del capitolo riporta tan α; la tabella e la formula di b\_q usano tan φ.

#### Rottura del terreno di fondazione – Peso sfavorevole, γ\_G,sup

Il carico è eccentrico: si calcola sulla superficie efficace su cui è centrato (SIA 267:2013, figura 4; cap. 9.2.11).

**Momento attorno all’asse longitudinale; sposta il carico trasversalmente**

$$
M_b = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{20.5\,\mathrm{kNm}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 0.135\,\mathrm{m}
$$

**Larghezza efficace** *(SIA 267:2013, figura 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.135\,\mathrm{m}\right| = 1.73\,\mathrm{m}
$$

**Inclinazione del carico** *(cap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 15.8{}^{\circ}
$$

**Fattore di inclinazione del carico del sovraccarico laterale** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.49
\end{aligned}
$$

**Fattore di inclinazione del carico della coesione** *(cap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.49 - \frac{1 - 0.49}{21.1 - 1} = 0.46
$$

**Fattore di inclinazione del carico del peso della massa scivolante** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.36
\end{aligned}
$$

**Tensione di rottura sul piano di posa della fondazione** *(cap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.46 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.49 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.73\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.36 \cdot 1 \cdot 1 \\
  &= 405.1\,\mathrm{kPa}
\end{aligned}
$$

**Resistenza alla rottura del terreno di fondazione** *(cap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 405.1\,\mathrm{kPa}\right] \cdot 1.73\,\mathrm{m}}{1.2} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
N_{Ed} = 151\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{583.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 3.87 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Rottura del terreno di fondazione – Peso favorevole, γ\_G,inf

Il carico è eccentrico: si calcola sulla superficie efficace su cui è centrato (SIA 267:2013, figura 4; cap. 9.2.11).

**Momento attorno all’asse longitudinale; sposta il carico trasversalmente**

$$
M_b = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Eccentricità**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{23.7\,\mathrm{kNm}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 0.2\,\mathrm{m}
$$

**Larghezza efficace** *(SIA 267:2013, figura 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.2\,\mathrm{m}\right| = 1.6\,\mathrm{m}
$$

**Inclinazione del carico** *(cap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 19.9{}^{\circ}
$$

**Fattore di inclinazione del carico del sovraccarico laterale** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.4
\end{aligned}
$$

**Fattore di inclinazione del carico della coesione** *(cap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.4 - \frac{1 - 0.4}{21.1 - 1} = 0.37
$$

**Fattore di inclinazione del carico del peso della massa scivolante** *(cap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.26
\end{aligned}
$$

**Tensione di rottura sul piano di posa della fondazione** *(cap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.37 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.4 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.6\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.26 \cdot 1 \cdot 1 \\
  &= 316\,\mathrm{kPa}
\end{aligned}
$$

**Resistenza alla rottura del terreno di fondazione** *(cap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 316\,\mathrm{kPa}\right] \cdot 1.6\,\mathrm{m}}{1.2} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{421.2\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 3.56 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: Peso favorevole, γ\_G,inf (il grado di conformità minimo).

**Attrito alla base rispetto all’angolo di attrito interno, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Scorrimento

**Attrito alla base, valore caratteristico** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Attrito alla base, valore di dimensionamento** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

La coesione non conta nel giunto alla base: SIA 267:2013, 8.4.1.2, la ammette solo dove è certo che permanga stabilmente.

#### Scorrimento – Peso sfavorevole, γ\_G,sup

**Resistenza allo scorrimento** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{151\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{73.4\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.72 \quad \Rightarrow \quad \text{soddisfatto}
$$

#### Scorrimento – Peso favorevole, γ\_G,inf

**Resistenza allo scorrimento** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{118.2\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Azione rispetto alla resistenza**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Grado di conformità**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{57.5\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.34 \quad \Rightarrow \quad \text{soddisfatto}
$$

Determinante: Peso favorevole, γ\_G,inf (il grado di conformità minimo).

### Cedimento: Muro a gravità

### Dal muro di sostegno «Muro a gravità»

Questa voce appartiene al muro di sostegno «Muro a gravità»: ogni calcolo la ricrea a partire dal muro, e si può modificare solo lì. Dal muro in esercizio: la pressione media nel piano di posa della fondazione, σ = 53.3 kN/m². Fino alla tensione efficace che il terreno sciolto vi portava prima dello scavo, contata dal terreno davanti, σ'\_v = 21.6 kN/m², essa lo comprime di nuovo, q\_W = 21.6 kN/m²; il resto lo comprime come primo caricamento, q\_E = 31.7 kN/m². Anche il rinterro preme sul terreno di fondazione; l’app non calcola il suo cedimento.

> **Ipotesi:** L’eccentricità del carico inclina la fondazione; il cedimento è calcolato con la pressione media (per impostazione, non verificato nella norma).

**Larghezza della fondazione**

$$
B = 2\,\mathrm{m}
$$

**Pressione da ricarico** *(cap. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressione da primo carico** *(cap. 8.5)*

$$
q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Cedimento ammissibile, da stabilire per ogni opera** *(SIA 267:2013, 8.5.4.1; cap. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Spessore massimo di uno strato parziale** *(cap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Spessore di Strato 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**Valore M\_E di Strato 1, primo carico, «Morena»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Valore M\_E di Strato 1, ricarico, «Morena»** *(cap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Cedimento

**Cedimento di uno strato parziale** *(cap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Fattore d’influenza sotto il punto K

Fondazione nastriforme rigida: si calcola nel punto caratteristico K, a 0.13 B dal bordo, come per un rettangolo la cui lunghezza tende all’infinito.

**Distanza del punto K dal bordo** *(cap. 8.10, figura 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Fattore d’influenza della fondazione nastriforme: la formula dell’angolo quando la lunghezza a tende all’infinito – da ogni lato del punto due rettangoli, in lungo nelle due direzioni** *(cap. 3.5; allegato, tabella A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Strati parziali

Ogni strato in strati parziali di uguale spessore di al massimo Δz\_max = 0.5 m; J al limite superiore e inferiore, mediato (cap. 8.3, tabella 8.4). z a partire dal piano di posa della fondazione.

**Cedimento per strato parziale**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | $0.00$ | $0.49$ | $1.000$ | $0.782$ | $0.891$ | $0.04$ | $0.14$ |
| Morena | $0.49$ | $0.98$ | $0.782$ | $0.634$ | $0.708$ | $0.03$ | $0.11$ |
| Morena | $0.98$ | $1.47$ | $0.634$ | $0.544$ | $0.589$ | $0.02$ | $0.09$ |
| Morena | $1.47$ | $1.96$ | $0.544$ | $0.472$ | $0.508$ | $0.02$ | $0.08$ |
| Morena | $1.96$ | $2.45$ | $0.472$ | $0.413$ | $0.443$ | $0.02$ | $0.07$ |
| Morena | $2.45$ | $2.95$ | $0.413$ | $0.365$ | $0.389$ | $0.02$ | $0.06$ |
| Morena | $2.95$ | $3.44$ | $0.365$ | $0.325$ | $0.345$ | $0.01$ | $0.05$ |
| Morena | $3.44$ | $3.93$ | $0.325$ | $0.293$ | $0.309$ | $0.01$ | $0.05$ |
| Morena | $3.93$ | $4.42$ | $0.293$ | $0.265$ | $0.279$ | $0.01$ | $0.04$ |
| Morena | $4.42$ | $4.91$ | $0.265$ | $0.242$ | $0.254$ | $0.01$ | $0.04$ |
| Morena | $4.91$ | $5.40$ | $0.242$ | $0.223$ | $0.233$ | $0.01$ | $0.04$ |

**Cedimento per strato**

| Strato | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.21$ | $0.77$ | $0.98$ |

Alla base dello strato più profondo, z = 5.40 m sotto il piano di posa della fondazione, arriva ancora J = 0.223 della pressione; al di sotto il terreno di fondazione è considerato incomprimibile (cap. 8.4).

#### Cedimento rispetto al cedimento ammissibile

**Cedimento da ricarico** *(cap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.2\,\mathrm{mm}
$$

**Cedimento da primo carico** *(cap. 8.5)*

$$
s_E = \sum \Delta s_E = 0.8\,\mathrm{mm}
$$

**Cedimento** *(cap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.2\,\mathrm{mm} + 0.8\,\mathrm{mm} = 1\,\mathrm{mm}
$$

**Cedimento rispetto al cedimento ammissibile**

$$
s = 1\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Grado di conformità**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{1\,\mathrm{mm}} = 20.41 \quad \Rightarrow \quad \text{soddisfatto}
$$

### Terremoto: Wohnhaus

**Fattore di comportamento in x** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_x = 1.5
$$

**Fattore di comportamento in y** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_y = 1.5
$$

**Altezza del piano**

$$
h_{1} = 3\,\mathrm{m}
$$

**Carico permanente del piano** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,1} = 2500\,\mathrm{kN}
$$

**Carico utile del piano** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,1} = 800\,\mathrm{kN}
$$

**Coefficiente del carico utile, quasi permanente** *(SIA 260:2013, allegato A, tabella 2)*

$$
\psi_{2,1} = 0.3
$$

**Quota della rigidezza flessionale non fessurata** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,1} = 0.5
$$

**Altezza del piano**

$$
h_{2} = 3\,\mathrm{m}
$$

**Carico permanente del piano** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,2} = 2500\,\mathrm{kN}
$$

**Carico utile del piano** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,2} = 800\,\mathrm{kN}
$$

**Coefficiente del carico utile, quasi permanente** *(SIA 260:2013, allegato A, tabella 2)*

$$
\psi_{2,2} = 0.3
$$

**Quota della rigidezza flessionale non fessurata** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,2} = 0.5
$$

**Altezza del piano**

$$
h_{3} = 3\,\mathrm{m}
$$

**Carico permanente del piano** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,3} = 2500\,\mathrm{kN}
$$

**Carico utile del piano** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,3} = 800\,\mathrm{kN}
$$

**Coefficiente del carico utile, quasi permanente** *(SIA 260:2013, allegato A, tabella 2)*

$$
\psi_{2,3} = 0.3
$$

**Quota della rigidezza flessionale non fessurata** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,3} = 0.5
$$

**Altezza del piano**

$$
h_{4} = 3\,\mathrm{m}
$$

**Carico permanente del piano** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,4} = 2000\,\mathrm{kN}
$$

**Carico utile del piano** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,4} = 0\,\mathrm{kN}
$$

**Coefficiente del carico utile, quasi permanente** *(SIA 260:2013, allegato A, tabella 2)*

$$
\psi_{2,4} = 0.3
$$

**Quota della rigidezza flessionale non fessurata** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,4} = 0.5
$$

#### Nucleo «Kern aus vier Wänden»

4 parti separate – poligoni che non condividono nessuno spigolo: ciascuna conta attorno al proprio baricentro.

**Momenti d’inerzia del nucleo, per parte attorno al proprio baricentro** *(per impostazione, non verificato nella norma)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Parti del nucleo – area e baricentro nel disegno, i momenti d’inerzia attorno al proprio baricentro**

| Parte | Poligoni | $A\ [\mathrm{m}^2]$ | $y_S\ [\mathrm{m}]$ | $z_S\ [\mathrm{m}]$ | $I_y\ [\mathrm{m}^4]$ | $I_z\ [\mathrm{m}^4]$ | $I_{yz}\ [\mathrm{m}^4]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Poligono 1 | $1.250$ | $6.000$ | $0.125$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 2 | Poligono 2 | $1.250$ | $6.000$ | $9.875$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 3 | Poligono 3 | $1.250$ | $0.125$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |
| 4 | Poligono 4 | $1.250$ | $11.875$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |

**Momento d’inerzia attorno a y del nucleo «Kern aus vier Wänden»**

$$
I_y = 5.2214\,\mathrm{m}^{4}
$$

**Momento d’inerzia attorno a z del nucleo «Kern aus vier Wänden»**

$$
I_z = 5.2214\,\mathrm{m}^{4}
$$

**Prodotto d’inerzia del nucleo «Kern aus vier Wänden»**

$$
I_{yz} = 0\,\mathrm{m}^{4}
$$

### Metodo delle forze sostitutive

#### Sito e opera

**Zona sismica Z1b** *(SIA 261:2020, 16.2.1.2)*

$$
a_{gd} = 0.8\,\mathrm{m}/\mathrm{s}^{2}
$$

**Classe del suolo di fondazione C** *(SIA 261:2020, 16.2.2, tabella 24)*

$$
S = 1.45
$$

**classe d’opera I** *(SIA 261:2020, 16.3, tabella 25)*

$$
\gamma_f = 1
$$

**Classe del suolo di fondazione C** *(SIA 261:2020, 16.2.2, tabella 24)*

$$
T_B = 0.1\,\mathrm{s}
$$

**Classe del suolo di fondazione C** *(SIA 261:2020, 16.2.2, tabella 24)*

$$
T_C = 0.4\,\mathrm{s}
$$

**Classe del suolo di fondazione C** *(SIA 261:2020, 16.2.2, tabella 24)*

$$
T_D = 2\,\mathrm{s}
$$

**Accelerazione di gravità, come per il peso proprio** *(per impostazione, non verificato nella norma)*

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Pesi dei piani

**Peso e altezza di un piano** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Piani, dal basso**

| Piano | $h\ [\mathrm{m}]$ | $z\ [\mathrm{m}]$ | $G_k\ [\mathrm{kN}]$ | $Q_k\ [\mathrm{kN}]$ | $\psi_2$ | $W\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $3.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 2: 1. OG | $3.00$ | $6.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 3: 2. OG | $3.00$ | $9.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 4: Dach | $3.00$ | $12.00$ | $2000$ | $0$ | $0.3$ | $2000$ |

**Peso dell’edificio** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i = 10220\,\mathrm{kN}
$$

> **Nota:** Non calcolati: la torsione (16.5.2.7), la componente verticale (16.5.4) e gli elementi costruttivi secondari (16.7).

#### Direzione x

**Rigidezza flessionale del nucleo in un piano** *(SIA 261:2020, 16.5.5.2; per impostazione, non verificato nella norma)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Rigidezza flessionale del nucleo in x, dal basso – una forza in x lo inflette attorno a z, con I\_z**

| Piano | Nucleo | $I_z\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Spostamento della copertura dovuto a un piano – secondo il principio dei lavori virtuali, M dai pesi, a da una forza unitaria alla copertura** *(SIA 261:2020, 16.5.2.3, (40); per impostazione, non verificato nella norma)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Spostamento per piano in x, dal basso – u: al solaio sottostante, o: al proprio**

| Piano | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Spostamento della copertura, i pesi agenti orizzontalmente in x sul nucleo** *(SIA 261:2020, 16.5.2.3, (40); per impostazione, non verificato nella norma)*

$$
u_x = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Periodo fondamentale di vibrazione in x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_x\ \text{in}\ \mathrm{m}\right)
$$

**Spettro di dimensionamento a T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Forza sostitutiva in x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Ripartizione sui piani** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Forze per piano in x – V e M: forza di taglio e momento sotto il piano, alla quota del solaio sottostante**

| Piano | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Momento ribaltante al piede in x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Per ogni parte del nucleo alla base in x – secondo la sua quota della rigidezza flessionale; E\_cm e η\_EI valgono uguali per tutte (per impostazione, non verificato nella norma)**

| Parte | $I_z\ [\mathrm{m}^4]$ | $I_z / \sum I_z$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 2 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 3 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 4 | $0.0065$ | $0.001$ | $2.5$ | $21$ |

##### Sollevamento e ribaltamento in x, con q = 1.0

**Spettro di dimensionamento a T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Forza sostitutiva per sollevamento e ribaltamento** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,x}(q = 1) = S_{d,x}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Momento ribaltante per sollevamento e ribaltamento** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,x}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### Direzione y

**Rigidezza flessionale del nucleo in un piano** *(SIA 261:2020, 16.5.5.2; per impostazione, non verificato nella norma)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Rigidezza flessionale del nucleo in y, dal basso – una forza in y lo inflette attorno a y, con I\_y**

| Piano | Nucleo | $I_y\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Spostamento della copertura dovuto a un piano – secondo il principio dei lavori virtuali, M dai pesi, a da una forza unitaria alla copertura** *(SIA 261:2020, 16.5.2.3, (40); per impostazione, non verificato nella norma)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Spostamento per piano in y, dal basso – u: al solaio sottostante, o: al proprio**

| Piano | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Spostamento della copertura, i pesi agenti orizzontalmente in y sul nucleo** *(SIA 261:2020, 16.5.2.3, (40); per impostazione, non verificato nella norma)*

$$
u_y = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Periodo fondamentale di vibrazione in y** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,y} = 2 \cdot \sqrt{u_y} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_y\ \text{in}\ \mathrm{m}\right)
$$

**Spettro di dimensionamento a T₁ in y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_y} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Forza sostitutiva in y** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,y} = S_{d,y} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Ripartizione sui piani** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Forze per piano in y – V e M: forza di taglio e momento sotto il piano, alla quota del solaio sottostante**

| Piano | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Momento ribaltante al piede in y**

$$
M_{0,y} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Per ogni parte del nucleo alla base in y – secondo la sua quota della rigidezza flessionale; E\_cm e η\_EI valgono uguali per tutte (per impostazione, non verificato nella norma)**

| Parte | $I_y\ [\mathrm{m}^4]$ | $I_y / \sum I_y$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 2 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 3 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 4 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |

##### Sollevamento e ribaltamento in y, con q = 1.0

**Spettro di dimensionamento a T₁ in y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Forza sostitutiva per sollevamento e ribaltamento** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,y}(q = 1) = S_{d,y}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Momento ribaltante per sollevamento e ribaltamento** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,y}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### Il metodo è applicabile?

**Limite del periodo fondamentale di vibrazione** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C = 4 \cdot 0.4\,\mathrm{s} = 1.6\,\mathrm{s}
$$

**Periodo fondamentale di vibrazione in x**

$$
T_{1,x} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Grado di conformità**

$$
\alpha_{eff,x} = \frac{T_{1,max}}{T_{1,x}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{soddisfatto}
$$

**Periodo fondamentale di vibrazione in y**

$$
T_{1,y} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Grado di conformità**

$$
\alpha_{eff,y} = \frac{T_{1,max}}{T_{1,y}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{soddisfatto}
$$

La pianta e il prospetto sono regolari, come indicato, e il peso non aumenta verso l’alto (16.5.1.3, 16.5.1.4).

## Formule utilizzate

### Sezione

**Area di armatura sulla larghezza b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Quantità di armatura per metro cubo di calcestruzzo**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h}
$$

**Altezza dei distanziatori**

$$
h_{Dist} = \text{Lembo superiore dello strato di armatura inferiore interno} - \text{Lembo inferiore dello strato di armatura superiore interno}
$$

### Calcestruzzo

**Coefficiente che tiene conto della riduzione della resistenza** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right]
$$

**Valore di dimensionamento della resistenza alla compressione del calcestruzzo** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c}
$$

**Valore medio della resistenza alla compressione cilindrica** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Valore medio del modulo di elasticità** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} \quad \left(f_{cm}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valore di dimensionamento della tensione tangenziale limite** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Valore di dimensionamento del modulo di elasticità** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}}
$$

### Acciaio d’armatura

**Valore di dimensionamento del limite di snervamento** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s}
$$

**Valore di dimensionamento del limite di snervamento a compressione** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s}
$$

### Flessione e sforzo normale

Zona compressa come un diagramma rettangolare delle tensioni di altezza 0.85·x con f\_cd costante; l’acciaio compresso non è considerato. L’armatura è riunita in un solo strato per lato, e il momento è riferito a metà altezza della sezione.

**Baricentro dello strato riunito – strato 2 Armatura di base + strato 2 Armatura aggiuntiva**

$$
z_{2,x} = \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}}
$$

**Area di armatura dello strato riunito**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z}
$$

**Compressione uniforme, senza armatura** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd}
$$

**Entrambi gli strati snervano a trazione** *(SIA 262:2025, 4.2.2.2, figura 16)*

$$
N_{Rd}^{+} = A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd}
$$

**Forze per braccio di leva rispetto a metà altezza**

$$
M_{Rd}(N_{Rd}^{+}) = A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right)
$$

**Altezza statica dello strato inferiore, dal bordo superiore compresso**

$$
d_{2,x} = z_{2,x}
$$

**Altezza della zona compressa dall’equilibrio delle forze** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}}
$$

**Momento resistente a flessione pura**

$$
M_{Rd}(N_{Ed}=0)^{+} = A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right)
$$

**Asse neutro a metà altezza**

$$
x^{+} = \frac{h}{2}
$$

**Deformazione specifica dell’armatura tesa** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, tabella 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}}
$$

**Tensione nell’acciaio, al massimo il limite di snervamento** *(SIA 262:2025, 4.2.2.2, figura 16)*

$$
\sigma_{sd} = \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right]
$$

**Equilibrio delle forze**

$$
N_{Rd}^{+} = -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd}
$$

**Equilibrio dei momenti attorno a metà altezza**

$$
M_{Rd}^{+} = \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right]
$$

**Altezza statica dello strato superiore, dal bordo inferiore compresso**

$$
d_{3,x} = h - z_{3,x}
$$

**Resistenza con N\_Ed – un vertice si trova esattamente lì**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+}
$$

**Grado di conformità**

$$
\alpha_{eff,x} = \frac{M_{Rd}}{M_{Ed}}
$$

**Resistenza con N\_Ed fissato**

$$
M_{Rd} = M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right)
$$

### Deformazione

Una freccia determinata con la rigidezza E\_cm vale per la piastra non fessurata. Quella fessurata è più deformabile, e sotto un carico di lunga durata il calcestruzzo subisce viscosità; il fattore ω\_w stima di quanto entrambi aumentano la freccia. Dipende solo dalla piastra e dal lato teso: ω\_w per trazione in basso, ω\_w′ per trazione in alto.

Allo stato non fessurato solo la viscosità aumenta la freccia: ω\_I = 1 + φ. Per la piastra in gran parte fessurata vale ω\_II. Quanto si fessuri non è noto con esattezza; la freccia reale sta fra i due, e si calcola con il fattore maggiore.

Calcolato in x, per ogni lato con armatura in x – per piastra e non per caso. ρ è la percentuale del lato teso, ρ′ quella del lato opposto; entrambe si riferiscono all’altezza statica d del lato teso. L’armatura in x di un lato conta come un tutto, nel suo baricentro. Il coefficiente di viscosità va scelto secondo 3.1.2.6; il valore predefinito è 2.

La freccia w è determinata con la rigidezza E\_cm: in modo elastico, sulla sezione non fessurata. Il fattore ω\_w del lato teso vi aggiunge la fessurazione e la viscosità sotto un carico di lunga durata; la verifica confronta la freccia così aumentata con L/350.

**Fattore di amplificazione, stato fessurato – generale** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Fattore di amplificazione, stato non fessurato** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi
$$

**Percentuale di armatura in basso** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}}
$$

**Percentuale di armatura del lato opposto, trazione in basso** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}}
$$

**Fattore di amplificazione, stato fessurato, trazione in basso** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3}
$$

**Fattore di amplificazione, trazione in basso** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right)
$$

**Freccia efficace, trazione in basso** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w
$$

**Valore limite della freccia** *(SIA 260:2013, allegato A, tabella 3)*

$$
w_{max} = \frac{L}{350}
$$

### Regole costruttive

L’armatura della piastra rispetta tre regole della norma, comunque sia caricata: le barre dell’armatura principale non sono troppo distanti, nessuna coppia di barre di uno strato è troppo vicina, e dove ci sono staffe, sono in numero sufficiente. L’interasse vale nella zona più sollecitata; come tale zona vale la sezione della piastra – dove non lo è, si disattivano le regole.

**Interasse massimo dell’armatura principale** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right)
$$

**Interasse massimo – strato 2**

$$
s_{2,x} = \frac{s_{2,x,g}}{2}
$$

**Distanza libera – strato 1**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g}
$$

**Distanza libera minima – strato 1** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,1,y} = \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right)
$$

**Distanza libera – strato 2**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2}
$$

**Distanza libera minima – strato 2** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,2,x} = \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right)
$$

### Indicatori

Ciò che la piastra riprende in x, senza riferimento a un’azione: i valori ai vertici del calcolo manuale con i valori di dimensionamento e la resistenza al taglio senza sforzo normale. Dove un lato è determinante, vale il minore dei due lati.

Senza staffe la resistenza dipende dal momento: è massima con M\_Ed = 0, dove la deformazione specifica è nulla. Finché l’armatura resta elastica, è minima con M\_Ed = M\_Rd, dove l’acciaio inizia a snervarsi e la deformazione specifica raggiunge f\_yd/E\_s; se l’armatura può plasticizzarsi, vale 1.5·f\_yd/E\_s, e la resistenza è più bassa. Per ogni lato vale la sua altezza statica.

Ciò che la sezione riprende, senza riferimento a un caso di carico: la quantità di armatura, le resistenze con N = 0 e con solo sforzo normale, l’altezza della zona compressa relativa e, con pareti di taglio, la resistenza alla forza di taglio e alla torsione, ciascuna da sola. Calcolato con la modalità di calcolo scelta per la sicurezza strutturale e con i valori di dimensionamento.

Ogni carico da solo, senza sforzo normale, ripartito sulle pareti di taglio come nella verifica. La ripartizione è lineare: una parete con resistenza V\_Rd, sulla quale per carico unitario cade la forza V₁, porta V\_Rd/V₁. È determinante la parete che raggiunge per prima la sua resistenza.

**Altezza della zona compressa relativa con N\_Ed = 0, trazione in basso**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}}
$$

**Resistenza a trazione con M\_Ed = 0**

$$
N_{Rd}^{+}(M_{Ed} = 0) = N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right)
$$

**Resistenza a compressione con M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-}
$$

**Coefficiente dell’aggregato** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
k_g = \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Altezza efficace (inserto non determinante)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+}
$$

**Trazione in basso, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+}
$$

**Trazione in basso, M\_Ed = M\_Rd: deformazione specifica all’inizio dello snervamento** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s}
$$

**Coefficiente per la resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} \quad \left(d^{+}\ \text{in}\ \mathrm{mm}\right)
$$

**Trazione in basso, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) = k_d^{+} \cdot \tau_{cd} \cdot d_v^{+}
$$

**Resistenza al taglio senza staffe con M\_Ed = 0, la minore dei due lati** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd,max} = \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right]
$$

**Quantità di armatura per metro cubo di calcestruzzo, senza staffe**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A}
$$

### Analisi della sezione

La sezione è disegnata: poligoni, ciascuno con il proprio materiale. Se un poligono giace interamente in un altro, lo sostituisce lì – un foro toglie l’area. y punta verso destra, z verso l’alto; tutte le quote in millimetri.

**Area e baricentro di un poligono (teorema di Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Momenti d’inerzia di un poligono, rispetto al baricentro**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Interasse di una linea di barre: intervalli uguali, arrotondati alla lunghezza**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Area delle staffe per lunghezza di parete di taglio (n bracci)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

### Forza di taglio e torsione

Ogni parete di taglio porta una forza lungo il proprio asse; la sua lunghezza è il braccio di leva della travatura reticolare. La ripartizione è elastica: la sezione si sposta, e ogni parete reagisce come una molla con rigidezza b\_w·l. Il momento di queste quote della forza di taglio rispetto al baricentro è lo scostamento ΔT; il resto della torsione è portato dalle celle chiuse come flusso di taglio circolatorio secondo Bredt, con più celle con uguale torsione unitaria per tutte. Senza cella la torsione è portata dalle stesse molle con rotazione. Le forze delle pareti danno così sempre V\_y, V\_z e, rispetto al baricentro, T. Una parete disegnata è suddivisa dove un’altra termina su di essa o la incrocia (Parete 1.1, Parete 1.2 …): ciascuna porta così ovunque lo stesso flusso e viene verificata a sé, con tutta la sua forza, non per metro – per una cella, la forza dovuta alla forza di taglio e quella dovuta alla torsione insieme. Il riepilogo indica la parete determinante.

**Forza di taglio tramite le molle delle pareti**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsione nelle celle (Bredt, pluricellulare)** *(SIA 262:2025, 4.3.5.2, (55), figura 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Forza di una parete: il suo flusso di taglio sulla sua lunghezza** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Resistenza di una parete (travatura reticolare, la sua lunghezza l come braccio di leva)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Scostamento: momento delle componenti della forza di taglio attorno al baricentro**

$$
\Delta T = \sum_i V_i \cdot r_i
$$

**Ciò che portano le celle**

$$
T_{Zellen} = T_{Ed} - \Delta T
$$

### Flessione deviata

La sezione resta piana (Bernoulli). La deformazione specifica dipende solo dalla distanza v nella direzione di trazione n, misurata dal baricentro; l’asse neutro è perpendicolare a n e può essere inclinato. Per ogni distribuzione piana delle deformazioni specifiche N, M\_y e M\_z risultano per integrazione sull’area – come somma su strisce trasversali a n, i cui limiti cadono su ogni angolo del poligono, e barra per barra.

Lo stato di rottura: ogni distribuzione piana delle deformazioni specifiche in cui un materiale è al suo limite e nessuno lo supera. Il calcestruzzo è accorciato nel suo punto più compresso fino a -ε\_c2d, interamente compresso nel punto C fino a -ε\_c1d; l’armatura fino a ±ε\_ud. Si cerca la distribuzione con N = N\_Ed il cui momento è rivolto nella direzione dell’azione. Ciò che si dimostra non è la ricerca, ma la sua prova: le forze di ogni parte e le loro somme.

**Distribuzione piana delle deformazioni specifiche e forze interne** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Grado di conformità con sforzo normale fisso e direzione fissa**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Legame costitutivo C30/37, Valori di dimensionamento: coefficiente della parabola** *(SIA 262:2025, 4.2.1.6, (27); limite inferiore 1 per impostazione)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right)
$$

**Legame costitutivo C30/37, Valori di dimensionamento: Calcestruzzo, parabola-rettangolo** *(SIA 262:2025, 4.2.1.5, figura 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{oltre la deformazione specifica ultima a compressione}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{trazione, fessurato}) \end{cases}
$$

**Legame costitutivo B500B, Valori di dimensionamento: Acciaio, bilineare** *(SIA 262:2025, 4.2.2.2, figura 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{oltre l’allungamento a rottura}) \end{cases}
$$

**Controllo: sforzo normale**

$$
N_{Rd} = \sum F_i
$$

**Controllo: momento attorno a y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S)
$$

**Controllo: momento attorno a z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S)
$$

**Resistenza nella direzione dell’azione**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}}
$$

### Neve e vento

**Altitudine di riferimento** *(SIA 261:2020, allegato D)*

$$
h_0 = H_M + \Delta h_0
$$

**Carico da neve su terreno orizzontale** *(SIA 261:2020, 5.2.6, eq. (10))*

$$
s_k = \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Coefficiente di forma del tetto: Tetto, lato sinistro** *(SIA 261:2020, 5.2.3, figura 2)*

$$
\mu_{1,1} = 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
$$

**Carico da neve: Tetto, lato sinistro** *(SIA 261:2020, 5.2.2, eq. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k
$$

**Coefficiente di riduzione, raro** *(SIA 260:2013, tabella 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Coefficiente di riduzione, frequente** *(SIA 260:2013, tabella 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Coefficiente di riduzione, quasi permanente** *(SIA 260:2013, tabella 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Coefficiente di profilo della velocità nella categoria di terreno III** *(SIA 261:2020, 6.2.1.2, eq. (12), tabella 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2
$$

**Pressione dinamica nel punto più alto** *(SIA 261:2020, 6.2.1.1, eq. (11))*

$$
q_p = c_h \cdot q_{p0}
$$

**Per esempio: Parete sinistra, vento 0°, da sinistra** *(SIA 261:2020, 6.2.2.1, eq. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p
$$

**Forza del vento perpendicolare al colmo, vento 0°, da sinistra** *(SIA 261:2020, 6.2.3.2, eq. (15))*

$$
Q_{k,1} = c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1}
$$

### Sezioni delle aste

**Area della sezione, «Stütze 300×300» (Rettangolo)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}}
$$

**Momento d’inerzia attorno a y, «Stütze 300×300» (Rettangolo)**

$$
I_{y} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12}
$$

**Rigidezza assiale, «Stütze 300×300» in C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}}
$$

**Rigidezza flessionale, «Stütze 300×300» in C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y}
$$

**Peso proprio, «Stütze 300×300» in C30/37**

$$
g_{k} = \rho_{sb} \cdot g \cdot A_{\text{Q1}}
$$

**Area della sezione, «HEA 300» (HEA 300, attorno a y, l’asse forte)**

$$
A = 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2}
$$

**Momento d’inerzia attorno a y, «HEA 300» (HEA 300, attorno a y, l’asse forte)**

$$
I_y = \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right)
$$

### Metodo degli spostamenti

**Matrice di rigidezza di un’asta, nei suoi assi**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Dagli assi del sistema a quelli dell’asta**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Forze nodali equivalenti in lavoro dei carichi su un’asta**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Matrice di rigidezza globale e sistema di equazioni**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Sollecitazioni dalle forze alle estremità dell’asta**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Linea elastica e spostamento longitudinale**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

### Fondazione

**Angolo di attrito interno, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right)
$$

**Coesione, valore di dimensionamento** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c}
$$

**Carico volumico dell’acqua sotterranea, «Acqua»**

$$
\gamma_w = \gamma_{fl}
$$

**Carico volumico del terreno immerso**

$$
\gamma' = \gamma_g - \gamma_w
$$

### Liquido

**Carico volumico del liquido**

$$
\gamma_{fl} = \rho_{fl} \cdot g
$$

### Rottura del terreno di fondazione

Nella rottura del terreno di fondazione si forma sotto il piano di posa della fondazione una massa scivolante che spinge il terreno lateralmente e verso l’alto. La formula estesa della capacità portante compone la sua resistenza di tre parti: la coesione, il sovraccarico laterale accanto alla fondazione e il peso della massa scivolante – ciascuna con un fattore di capacità portante e le correzioni per forma, profondità, inclinazione del carico, inclinazione del terreno e inclinazione della base.

**Formula estesa della capacità portante** *(cap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

**Fattore di capacità portante del sovraccarico laterale** *(cap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right)
$$

**Fattore di capacità portante della coesione** *(cap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}}
$$

**Fattore di capacità portante del peso della massa scivolante** *(cap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff}
$$

**Estensione della massa scivolante** *(cap. 9.2.10)*

$$
L_{Gl} = b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}}
$$

**Profondità della massa scivolante** *(cap. 9.2.10)*

$$
H_{Gl} = b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}}
$$

**Sovrapressione litostatica alla quota del piano di posa della fondazione, acqua sotterranea più profonda** *(cap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed}
$$

**Distanza dell’acqua sotterranea sotto il piano di posa della fondazione** *(cap. 9.2.8)*

$$
T = t_1 - t
$$

**Carico volumico nella massa scivolante, sopra falda** *(cap. 9.2.8)*

$$
\gamma_G = \gamma
$$

**Fattore di forma della coesione** *(cap. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c}
$$

**Fattore di forma del sovraccarico laterale** *(cap. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff}
$$

**Fattore di forma del peso della massa scivolante** *(cap. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L}
$$

**Misura angolare della profondità di incastro, in gradi** *(cap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b}
$$

**Fattore di profondità della coesione** *(cap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di profondità del sovraccarico laterale** *(cap. 9.2.13)*

$$
d_q = 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di inclinazione del terreno della coesione** *(cap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ}
$$

**Fattore di inclinazione del terreno del sovraccarico e della massa scivolante** *(cap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5}
$$

**Fattore di inclinazione della base della coesione** *(cap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ}
$$

**Fattore di inclinazione della base del sovraccarico laterale** *(cap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Fattore di inclinazione della base del peso della massa scivolante** *(cap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Inclinazione del carico** *(cap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}}
$$

**Fattore di inclinazione del carico del sovraccarico laterale** *(cap. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Fattore di inclinazione del carico della coesione** *(cap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1}
$$

**Fattore di inclinazione del carico del peso della massa scivolante** *(cap. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Tensione di rottura sul piano di posa della fondazione** *(cap. 9.2.10)*

$$
\sigma_f = c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma}
$$

**Resistenza alla rottura del terreno di fondazione** *(cap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R}
$$

**Formula estesa della capacità portante** *(cap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

**Sovrapressione litostatica alla quota del piano di posa della fondazione, Caso 2: acqua sotterranea al livello del piano di posa della fondazione** *(cap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed}
$$

**Carico volumico nella massa scivolante, sotto falda** *(cap. 9.2.8)*

$$
\gamma_G = \gamma'
$$

**Larghezza efficace** *(SIA 267:2013, figura 4)*

$$
b' = b - 2 \cdot \left|e_b\right|
$$

**Fattore di inclinazione del carico del sovraccarico laterale** *(cap. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Fattore di inclinazione del carico del peso della massa scivolante** *(cap. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Resistenza alla rottura del terreno di fondazione** *(cap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R}
$$

### Scorrimento

Il giunto alla base deve assorbire la forza T sul piano di posa della fondazione: in condizioni drenate per attrito tra fondazione e terreno, in condizioni non drenate per la resistenza al taglio del terreno. Non si considera nessuna spinta passiva davanti alla fondazione.

**Attrito alla base, valore caratteristico** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right]
$$

**Attrito alla base, valore di dimensionamento** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right)
$$

**Resistenza allo scorrimento** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R}
$$

### Ribaltamento

Il ribaltamento è uno stato limite di tipo 1: il carico deve agire così vicino al centro del piano di posa della fondazione che il giunto si apre al massimo fino all’asse della fondazione. La sua eccentricità è quindi al massimo l’eccentricità limite, il doppio del raggio del nocciolo centrale d’inerzia.

**Eccentricità**

$$
e = \frac{M_S}{N_S}
$$

**Eccentricità limite: il doppio del raggio del nocciolo centrale d’inerzia** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3}
$$

### Cedimento

Sotto il carico lo scheletro granulare del terreno si comprime. Per ogni strato parziale contano la tensione aggiuntiva che arriva ancora alla sua profondità dalla pressione sul piano di posa della fondazione, e il valore M\_E del suo strato: ciò che ricarica il terreno solo fino al livello già sopportato, con il modulo di ricarico M'\_E; ciò che va oltre, con quello di primo carico M\_E. Sotto lo strato più profondo il terreno di fondazione è considerato incomprimibile.

**Cedimento di uno strato parziale** *(cap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

**Distanza del punto K dall’angolo, lungo L** *(cap. 8.10, figura 8.15)*

$$
x_K = 0.13 \cdot L
$$

**Distanza del punto K dall’angolo, lungo B** *(cap. 8.10, figura 8.15)*

$$
y_K = 0.13 \cdot B
$$

**Fattore d’influenza secondo Boussinesq alla profondità z: i quattro rettangoli che si incontrano nel punto** *(cap. 3.7, figura 3.15; allegato, tabella A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

**Cedimento da ricarico** *(cap. 8.5)*

$$
s_W = \sum \Delta s_W
$$

**Cedimento da primo carico** *(cap. 8.5)*

$$
s_E = \sum \Delta s_E
$$

**Cedimento** *(cap. 8.2, 8.5)*

$$
s = s_W + s_E
$$

**Distanza del centro dal bordo** *(cap. 8.10)*

$$
y_M = \frac{B}{2}
$$

**Fattore d’influenza della fondazione nastriforme: la formula dell’angolo quando la lunghezza a tende all’infinito – da ogni lato del punto due rettangoli, in lungo nelle due direzioni** *(cap. 3.5; allegato, tabella A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

### Resistenza esterna del palo

Il palo trasmette il suo carico al terreno attraverso il fusto e il piede. Lungo il fusto attrita contro ogni strato che attraversa; al piede preme sullo strato in cui si trova. La somma è la resistenza esterna caratteristica. A trazione porta solo il fusto. Il valore di dimensionamento risulta da due fattori della norma: il fattore di conversione η\_a dice quanto affidabilmente è determinata la resistenza – meno da un calcolo, più da una prova statica –, il coefficiente di resistenza γ\_M,a copre la dispersione del terreno e dell’esecuzione.

**Perimetro del palo**

$$
U = \pi \cdot D
$$

**Tensione efficace dovuta al peso del terreno sciolto soprastante, per strato con γ sopra l’acqua sotterranea e con γ\_g al di sotto** *(cap. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Attrito laterale drenato, σ'\_v al centro del tratto** *(cap. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

**Resistenza del fusto** *(cap. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k}
$$

**Area del piede**

$$
A_b = \frac{\pi \cdot D^{2}}{4}
$$

**Angolo di attrito interno per il taglio locale** *(cap. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3}
$$

**Coesione per il taglio locale** *(cap. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3}
$$

**Penetrazione nello strato al piede** *(cap. 12.4, figura 12.3)*

$$
h = z_F - z_{o,3}
$$

**Fattore di forma e di profondità, letto in funzione di φ'\_k e h/D** *(cap. 12.5, figura 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right)
$$

**Tensione efficace al piede** *(cap. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u
$$

**Resistenza alla punta, drenata** *(cap. 12.5, figura 12.4)*

$$
q_{b,k} = \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X
$$

**Resistenza al piede** *(cap. 12.5, figura 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k}
$$

**Resistenza esterna a compressione, caratteristica** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k}
$$

**Resistenza esterna a trazione, caratteristica: solo il fusto** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k}
$$

**Resistenza esterna a compressione, valore di dimensionamento** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}}
$$

### Resistenza interna del palo

Il palo stesso deve portare la forza che trasmette al terreno. La sua sezione la porta secondo la SIA 262: interamente accorciata o interamente allungata, ogni materiale con la sua legge e fino al suo limite. Interamente compresso, il calcestruzzo può essere accorciato solo fino a −ε\_c1d, e l’acciaio al suo interno non oltre. Il fattore di conversione η\_i copre ciò che la realizzazione nel terreno può causare alla sezione senza che lo si veda: difetti nel calcestruzzo, armatura spostata.

**Area dell’armatura longitudinale**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4}
$$

**Raggio del cerchio su cui si trovano le barre longitudinali**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2}
$$

**Resistenza del materiale a compressione: calcestruzzo senza le barre, più le barre** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d} = \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s
$$

**Resistenza del materiale a trazione: solo l’acciaio** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s
$$

**Resistenza interna a compressione, valore di dimensionamento** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d}
$$

### Rigidezza del palo

Il palo sta nel terreno come un’asta su molle. In senso assiale lo trattengono l’attrito sul fusto e la pressione al piede; in senso trasversale preme contro il terreno accanto. La rigidità delle molle deriva dal modulo di rigidezza degli strati: al fusto e al piede secondo Cassan, in senso trasversale secondo la norma. Le molle in testa – quanto essa cede, si sposta e ruota sotto un carico – servono alla modellazione della struttura portante soprastante; valgono con il modulo caratteristico. Per le sollecitazioni la norma usa un modulo minore: in un terreno più tenero il palo cede di più e si inflette maggiormente.

**Rigidezza assiale del palo**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4}
$$

**Rigidezza flessionale del palo**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64}
$$

**Molla sul fusto per metro di palo, per i pali trivellati** *(cap. 12.8, figura 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Fondazione elastica trasversale, per metro di palo** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Fondazione elastica trasversale ridotta vicino alla superficie del terreno, z dalla superficie del terreno** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

**Molla al piede, nello strato 3: A\_b · R / D con R E\_s,k** *(cap. 12.8, figura 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4}
$$

**Asta su una fondazione elastica: in senso assiale il cedimento w, in senso trasversale lo spostamento y** *(cap. 12.8, figura 12.9; cap. 12.10, figura 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

**Molla assiale a compressione** *(cap. 12.8, figura 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0}
$$

**Molla trasversale, testa libera di ruotare** *(cap. 12.10, figura 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0}
$$

**Molla trasversale, testa incastrata** *(cap. 12.10, figura 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}}
$$

**Accoppiamento: il momento in testa incastrata per spostamento unitario** *(cap. 12.10, figura 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}}
$$

**Molla rotazionale, testa non spostata: da k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h}
$$

**Modulo di rigidezza per la sicurezza strutturale: qui una rigidezza troppo bassa porta alla rottura** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

### Resistenza esterna trasversale del palo

Trasversalmente all’asse, il palo è trattenuto dal terreno accanto. Se il terreno cede, tutto il palo ruota o si sposta, oppure si piega in una cerniera dove il momento raggiunge quanto può portare. La forza di taglio alla quale ciò avviene per primo è la resistenza trasversale caratteristica; il valore di dimensionamento segue come in senso assiale con η\_a e γ\_M,a. Inoltre il palo non deve premere in nessun punto il terreno più di quanto esso regga: la reazione del terreno dalla rigidezza rispetto alla spinta passiva, a ogni profondità.

**Spinta delle terre drenata, passiva davanti e attiva dietro: tensioni efficaci, senza attrito sul palo** *(cap. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Spinta passiva per metro di palo: davanti al palo stretto, su una larghezza tripla** *(cap. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

**Testa libera di ruotare: tutto il palo ruotato attorno a s\_r, oppure una cerniera in s\_h; s dalla testa, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**Tutto il palo spostato** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

**Spinta passiva in quel punto, valore di dimensionamento** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}}
$$

### Resistenza interna trasversale del palo

Caricato trasversalmente, il palo si flette: a ogni profondità agiscono un momento e una forza di taglio, come li ha calcolati la rigidezza. La sezione deve portare entrambi – il momento insieme allo sforzo normale alla stessa profondità, la forza di taglio nel calcestruzzo con la spirale o nell’acciaio dell’elemento portante. η\_i riduce entrambe le resistenze, come in direzione longitudinale.

**Altezza statica: fino al baricentro delle barre nella metà tesa** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi}
$$

**Braccio di leva delle forze interne** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d
$$

**Larghezza dell’anima: la corda del cerchio all’altezza del corrente compresso, la minore tra i correnti**

$$
b_w = 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}}
$$

**Sezione della spirale: essa taglia la sezione in due punti**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4}
$$

**Resistenza della spirale: 70 % di staffe verticali** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
V_{Rd,s} = 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha
$$

**Resistenza delle diagonali compresse** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
V_{Rd,c} = b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha
$$

**Resistenza al taglio** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right]
$$

**Forza di trazione longitudinale dovuta alla forza di taglio, per metà a ciascun corrente: una trazione nell’asse** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha
$$

**Sforzo normale con cui la sezione si inflette**

$$
N_V = N - F_{tVd}
$$

### Spinta delle terre

**Coefficiente di spinta delle terre a riposo per un terreno sciolto normalmente consolidato** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Orizzontale e verticale** *(cap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Tensioni nel terreno sciolto** *(cap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Spinta delle terre a riposo** *(SIA 261:2020, 4.3.2.4, eq. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Forza e punto di applicazione per metro di parete**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Spinta delle terre, orizzontale** *(SIA 260:2013, tabella 1)*

$$
E_{h,d} = \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k})
$$

**Pressione dell’acqua, orizzontale** *(SIA 260:2013, tabella 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k}
$$

**Spinta passiva secondo Coulomb** *(cap. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Cuneo con una superficie di scorrimento piana** *(cap. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Spinta passiva del cuneo** *(cap. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

**Spinta passiva** *(SIA 261:2020, 4.3.2.5, eq. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Spinta passiva, orizzontale** *(SIA 267:2013, 5.3.5.5 a 5.3.5.7, eq. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M}
$$

### Muro di sostegno

**Larghezza del piano di posa della fondazione**

$$
B = l_V + d_u + l_H
$$

**Peso per volume del calcestruzzo armato**

$$
\gamma_c = \rho_{sb} \cdot g
$$

**Peso della parete**

$$
G_W = \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right)
$$

**Peso della soletta di base**

$$
G_F = \gamma_c \cdot B \cdot h_F
$$

**Spinta delle terre attiva secondo Coulomb** *(cap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Spinta delle terre attiva** *(SIA 261:2020, 4.3.2.3, eq. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Attiva maggiorata, per componente** *(per impostazione, non verificato nella norma)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

**Somma alla base**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

**Pressione massima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Pressione minima** *(SIA 267:2013, 8.4.4.5; cap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Rigidezza relativa** *(cap. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3}
$$

**Larghezza del piano di posa della fondazione**

$$
B = a_V + d_o + a_H
$$

**Peso per volume del calcestruzzo non armato**

$$
\gamma_c = \rho_c \cdot g
$$

**Peso del muro**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H
$$

### Risultante nel nocciolo centrale d’inerzia

**Raggio del nocciolo centrale d’inerzia** *(cap. 11.4)*

$$
e_K = \frac{B}{6}
$$

### Flessione

**Altezza statica**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2}
$$

**Armatura per metro**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}}
$$

**Forza di trazione dell’armatura snervata**

$$
F_s = a_{s,W,h} \cdot f_{yd}
$$

**Altezza del diagramma rettangolare delle tensioni, per metro** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
a = \frac{F_s}{f_{cd}}
$$

**Altezza della zona compressa** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
x = \frac{a}{0.85}
$$

**Braccio di leva interno**

$$
z = d - \frac{a}{2}
$$

**Resistenza alla flessione** *(SIA 262:2025, 4.2.1.5, figura 12)*

$$
M_{Rd} = F_s \cdot z
$$

### Forza di taglio

**Deformazione specifica dell’armatura** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}}
$$

**Resistenza al taglio** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d
$$

### Altezza della zona compressa

**Limite dell’altezza della zona compressa relativa** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}}
$$

### Rottura fragile

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} \quad \left(d_u\ \text{in}\ \mathrm{m}\right)
$$

**Resistenza alla trazione efficace** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm}
$$

**Momento di fessurazione, per metro** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6}
$$

### Armatura minima contro la fessurazione

**Spessore attivo ai fini della fessurazione, al massimo 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right]
$$

**Coefficiente per lo spessore della piastra** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Forza di fessurazione della metà tesa, per metro** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff}
$$

**Tensione ammissibile nell’acciaio (requisito normale)** *(SIA 262:2025, tabella 17)*

$$
\sigma_{s,adm} = f_{yk}
$$

**Ciò che l’armatura porta con la tensione ammissibile**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm}
$$

### Compressione eccentrica nel muro

**Spessore del muro al giunto**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H}
$$

**Eccentricità nel giunto**

$$
e = \frac{M_{Ed}}{N_{Ed}}
$$

**Resistenza alla compressione del calcestruzzo non armato** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd}
$$

**Massima eccentricità che il calcestruzzo può portare** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right)
$$

### Giunto aperto nel muro

**Limite dell’eccentricità in esercizio**

$$
e_{max} = \frac{d}{3}
$$

### Taglio nel muro

**Larghezza compressa del giunto** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right|
$$

**Compressione nel giunto, qui positiva**

$$
\sigma_d = \frac{N_{Ed}}{d_c}
$$

**Resistenza al taglio del giunto** *(SIA 262:2025, 4.3.4.3.2, (54), tabella 11)*

$$
\tau_{cd,red} = \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right)
$$

**Resistenza del giunto al taglio**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c
$$

### Terremoto

Parti separate del nucleo sono collegate solo dai solai: ciascuna si inflette attorno al proprio baricentro e i loro momenti d’inerzia si sommano, senza termine di Steiner tra di esse. All’interno di una parte esso rimane – le sue pareti sono collegate rigidamente e si inflettono insieme.

Il terremoto è sostituito da forze orizzontali: per ogni direzione principale una forza sostitutiva dallo spettro di dimensionamento al periodo fondamentale di vibrazione, ripartita sui piani secondo altezza e peso. Il nucleo le porta come uno sbalzo, incastrato al piede, in ogni piano con la sua rigidezza flessionale; al piede, parti separate secondo la loro quota di essa.

**Momenti d’inerzia del nucleo, per parte attorno al proprio baricentro** *(per impostazione, non verificato nella norma)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Peso e altezza di un piano** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Peso dell’edificio** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i
$$

**Rigidezza flessionale del nucleo in un piano** *(SIA 261:2020, 16.5.5.2; per impostazione, non verificato nella norma)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Spostamento della copertura dovuto a un piano – secondo il principio dei lavori virtuali, M dai pesi, a da una forza unitaria alla copertura** *(SIA 261:2020, 16.5.2.3, (40); per impostazione, non verificato nella norma)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Spostamento della copertura, i pesi agenti orizzontalmente in x sul nucleo** *(SIA 261:2020, 16.5.2.3, (40); per impostazione, non verificato nella norma)*

$$
u_x = \sum_i \Delta u_i
$$

**Periodo fondamentale di vibrazione in x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} \quad \left(u_x\ \text{in}\ \mathrm{m}\right)
$$

**Spettro di dimensionamento a T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x}
$$

**Forza sostitutiva in x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W
$$

**Ripartizione sui piani** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Momento ribaltante al piede in x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i
$$

**Limite del periodo fondamentale di vibrazione** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C
$$

## Verifiche

### Decke über EG

**Dati della piastra**

$$
\text{Calcestruzzo C30/37} \qquad \text{Acciaio d’armatura B500B} \qquad h = 300\,\mathrm{mm} \qquad b_x = 1000\,\mathrm{mm}
$$

**Armatura dall’alto verso il basso**

| Strato di armatura | Direzione | Armatura | $A_s\ [\mathrm{mm}^2]$ | Altezza dal lembo inferiore [mm] |
| :--- | :--- | :--- | ---: | ---: |
| Copriferro superiore | – | $35\,\mathrm{mm}$ | – | – |
| Strato 4 | y | $\varnothing 12@150$ | $754$ | $259$ |
| Strato 3 | x | $\varnothing 12@150$ | $754$ | $247$ |
| Strato 2 | x | $\varnothing 18@150 + \varnothing 12@150$ | $2450$ | $56 / 59$ |
| Strato 1 | y | $\varnothing 12@150$ | $754$ | $41$ |
| Copriferro inferiore | – | $35\,\mathrm{mm}$ | – | – |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Flessione e sforzo normale | Feld | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = 230.6\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.31$ |
| Flessione e sforzo normale | Feld mit Druck | $M_{Rd,x}(N_{Ed} = -300\,\mathrm{kN}) = 248.5\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.48$ |
| Flessione e sforzo normale | Stütze | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = -78.3\,\mathrm{kNm}$ | $M_{Ed,x} = -50.0\,\mathrm{kNm}$ | $1.57$ |
| Deformazione | Feld | $w_{max} = 17.1\,\mathrm{mm}$ | $w_{eff} = 14.6\,\mathrm{mm}$ | $1.17$ |
| Regole costruttive | Distanza libera strato 2 | $a_{2,x} = 60.0\,\mathrm{mm}$ | $a_{min,2,x} = 32.0\,\mathrm{mm}$ | $1.88$ |

> **Nota:** Fessure: coazione, sforzo normale – Strato 3: non soddisfatta (α\_eff = 0.996), disattivata. N\_s,adm = 754 mm² · 500 N/mm² = 377.0 kN \< N\_Riss = 378.3 kN.

> **Nota:** Rottura fragile a trazione – Strato 3: non soddisfatta (α\_eff = 0.87), disattivata. N\_Rd = 754 mm² · 435 N/mm² = 327.8 kN \< N\_Riss = 378.3 kN.

**Indicatori**

| Indicatore | Simbolo | Valore |
| :--- | :--- | ---: |
| Quantità di armatura | $\mu_s$ | $123\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Altezza dei distanziatori | $h_{Dist}$ | $176\,\mathrm{mm}$ |
| Fattore di amplificazione, trazione in basso | $\omega_w$ | $4.18$ |
| Fattore di amplificazione, trazione in alto | $\omega_w'$ | $7.86$ |
| Momento resistente, trazione in basso | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6\,\mathrm{kNm}$ |
| Momento resistente, trazione in alto | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3\,\mathrm{kNm}$ |
| Resistenza a trazione | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8\,\mathrm{kN}$ |
| Resistenza a compressione | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000\,\mathrm{kN}$ |
| Altezza della zona compressa relativa, trazione in basso | $\left(x/d\right)^{+}$ | $0.258$ |
| Altezza della zona compressa relativa, trazione in alto | $\left(x/d\right)^{-}$ | $0.078$ |
| Resistenza al taglio senza staffe, massima | $V_{Rd,max}$ | $266.3\,\mathrm{kN}/\mathrm{m}$ |
| Resistenza al taglio senza staffe, minima con armatura elastica | $V_{Rd,min}$ | $162.9\,\mathrm{kN}/\mathrm{m}$ |

### Unterzug

**Dati della sezione**

$$
\text{C30/37} \qquad A = 180000\,\mathrm{mm}^2 \qquad y_S = 150.0\,\mathrm{mm} \qquad z_S = 300.0\,\mathrm{mm}
$$

**Armatura e pareti di taglio**

| Elemento | Armatura | Acciaio |
| :--- | :--- | :--- |
| Linea 1 | $4 \varnothing 20$ | B500B |
| Linea 2 | $2 \varnothing 12$ | B500B |
| Parete 1 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Parete 2 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Parete 3 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Parete 4 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Forza di taglio e torsione | Feld | $V_{Rd} = 197.2\,\mathrm{kN}$ | $V_{Ed} = 112.5\,\mathrm{kN}$ | $1.75$ |
| Flessione e sforzo normale | Feld | $M_{Rd} = 201.1\,\mathrm{kNm}$ | $M_{Ed} = 150.6\,\mathrm{kNm}$ | $1.34$ |

**Indicatori**

| Indicatore | Simbolo | Valore |
| :--- | :--- | ---: |
| Quantità di armatura | $\mu_s$ | $65\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Momento resistente, trazione in basso | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7\,\mathrm{kNm}$ |
| Momento resistente, trazione in alto | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2\,\mathrm{kNm}$ |
| Momento resistente, trazione a sinistra | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4\,\mathrm{kNm}$ |
| Momento resistente, trazione a destra | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4\,\mathrm{kNm}$ |
| Resistenza a trazione | $N_{Rd}^{+}$ | $644.7\,\mathrm{kN}$ |
| Resistenza a compressione | $N_{Rd}^{-}$ | $-4163.5\,\mathrm{kN}$ |
| Altezza della zona compressa relativa, trazione in basso | $\left(x/d\right)_{y}^{+}$ | $0.167$ |
| Altezza della zona compressa relativa, trazione in alto | $\left(x/d\right)_{y}^{-}$ | $0.079$ |
| Altezza della zona compressa relativa, trazione a sinistra | $\left(x/d\right)_{z}^{+}$ | $0.317$ |
| Altezza della zona compressa relativa, trazione a destra | $\left(x/d\right)_{z}^{-}$ | $0.317$ |
| Resistenza al taglio in z | $V_{z,Rd}$ | $394.3\,\mathrm{kN}$ |
| Resistenza al taglio in y | $V_{y,Rd}$ | $157.7\,\mathrm{kN}$ |
| Resistenza alla torsione | $T_{Rd}$ | $78.9\,\mathrm{kNm}$ |

### Kern aus vier Wänden

Nessuna verifica eseguita.

**Indicatori**

| Indicatore | Simbolo | Valore |
| :--- | :--- | ---: |
| Quantità di armatura | $\mu_s$ | $48\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Momento resistente, trazione in basso | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6\,\mathrm{kNm}$ |
| Momento resistente, trazione in alto | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6\,\mathrm{kNm}$ |
| Momento resistente, trazione a sinistra | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7\,\mathrm{kNm}$ |
| Momento resistente, trazione a destra | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7\,\mathrm{kNm}$ |
| Resistenza a trazione | $N_{Rd}^{+}$ | $13375\,\mathrm{kN}$ |
| Resistenza a compressione | $N_{Rd}^{-}$ | $-111689.7\,\mathrm{kN}$ |
| Altezza della zona compressa relativa, trazione in basso | $\left(x/d\right)_{y}^{+}$ | $0.023$ |
| Altezza della zona compressa relativa, trazione in alto | $\left(x/d\right)_{y}^{-}$ | $0.023$ |
| Altezza della zona compressa relativa, trazione a sinistra | $\left(x/d\right)_{z}^{+}$ | $0.021$ |
| Altezza della zona compressa relativa, trazione a destra | $\left(x/d\right)_{z}^{-}$ | $0.021$ |

### Capannone con tetto a due falde

**Indicatori**

| Indicatore | Simbolo | Valore |
| :--- | :--- | ---: |
| Carico da neve sul terreno | $s_k$ | $1.58\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Neve: Tetto, lato sinistro | $q_{k,1}$ | $1.26\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Neve: Tetto, lato destro | $q_{k,2}$ | $0.63\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Coefficiente di riduzione, raro | $\psi_0$ | $0.9$ |
| Coefficiente di riduzione, frequente | $\psi_1$ | $0.58$ |
| Coefficiente di riduzione, quasi permanente | $\psi_2$ | $0$ |
| Pressione dinamica del vento | $q_p$ | $0.9\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Vento, trasversale | $Q_{k,1}$ | $194.9\,\mathrm{kN}$ |
| Vento, longitudinale | $Q_{k,2}$ | $83.7\,\mathrm{kN}$ |
| Vento, verticale | $Q_{k,3}$ | $-174.6\,\mathrm{kN}$ |

### Fundament Stütze

**Dati della fondazione**

$$
\begin{aligned} & \varphi_{eff} = 27.51{}^{\circ} \qquad c_{eff} = 0\,\mathrm{kPa} \qquad \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 12\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad t = 1.2\,\mathrm{m} \qquad t_1 = 5\,\mathrm{m} \end{aligned}
$$

**Fattori di capacità portante**

| Coesione |  | Sovraccarico laterale |  | Peso della massa scivolante |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $24.86$ | $N_{q}$ | $13.95$ | $N_{\gamma}$ | $12.14$ |
| $s_{c}$ | $1.45$ | $s_{q}$ | $1.42$ | $s_{\gamma}$ | $0.68$ |
| $d_{c}$ | $1.22$ | $d_{q}$ | $1.16$ | $d_{\gamma}$ | $1.00$ |
| $i_{c}$ | $0.76$ | $i_{q}$ | $0.77$ | $i_{\gamma}$ | $0.70$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Rottura del terreno di fondazione | Tragsicherheit | $N_{Rd} = 2369.8\,\mathrm{kN}$ | $N_{Ed} = 1500.0\,\mathrm{kN}$ | $1.58$ |
| Scorrimento | Tragsicherheit | $T_{Rd} = 650.9\,\mathrm{kN}$ | $T_{Ed} = 150.0\,\mathrm{kN}$ | $4.34$ |
| Ribaltamento della fondazione | Tragsicherheit | – | – | – |

> **Nota:** Ribaltamento della fondazione – Tragsicherheit: Senza momento il carico è centrato → nessuna verifica.

### Fundament Stütze

**Dati della fondazione**

$$
B = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad q_W = 24\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 196\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{rigida, punto K}
$$

**Strati**

| Strato | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ghiaia sabbiosa | $0.00 – 2.00$ | $60.0$ | $180.0$ | $0.1$ | $3.4$ | $3.5$ |
| Limo argilloso | $2.00 – 5.00$ | $15.0$ | $45.0$ | $0.2$ | $5.7$ | $6.0$ |
| Morena | $5.00 – 9.00$ | $100.0$ | $250.0$ | $0.0$ | $0.4$ | $0.4$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cedimento | rigida, punto K | $s_{zul} = 25.0\,\mathrm{mm}$ | $s = 9.9\,\mathrm{mm}$ | $2.54$ |

### Pfahl Stütze

**Dati del palo**

$$
\begin{aligned} & \text{Palo trivellato} \qquad D = 900\,\mathrm{mm} \qquad L = 12\,\mathrm{m} \qquad t_K = 1.5\,\mathrm{m} \qquad t_w = 3\,\mathrm{m} \\ & n = 12 \qquad \varnothing_l = 20\,\mathrm{mm} \qquad c = 75\,\mathrm{mm} \qquad \varnothing_w = 10\,\mathrm{mm} \qquad s_w = 150\,\mathrm{mm} \qquad \eta_i = 0.8 \qquad \text{Calcolo} \qquad \eta_a = 0.7 \end{aligned}
$$

**Resistenze**

| Resistenza |  | $\text{Compressione}\ [\mathrm{kN}]$ | $\text{Trazione}\ [\mathrm{kN}]$ |
| :--- | :--- | ---: | ---: |
| Fusto | $R_{s,k}$ | $1100$ | $1100$ |
| Piede | $R_{b,k}$ | $3168$ | – |
| Esterna, caratteristica | $R_{a,k}$ | $4268$ | $1100$ |
| Esterna, valore di dimensionamento | $R_{a,d}$ | $2298$ | $481$ |
| Sezione | $R_{mat,d}$ | $14156$ | $1639$ |
| Interna, valore di dimensionamento | $R_{i,d}$ | $11325$ | $1311$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Resistenza esterna del palo | Tragsicherheit | $R_{a,d} = 2298\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $1.15$ |
| Resistenza interna del palo | Tragsicherheit | $R_{i,d} = 11325\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $5.66$ |
| Resistenza esterna trasversale del palo | Tragsicherheit | $R_{tr,d} = 330.0\,\mathrm{kN}$ | $H_{Ed} = 100.0\,\mathrm{kN}$ | $3.30$ |
| Reazione del terreno sul palo | Tragsicherheit | $p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}$ | $q_d = 68\,\mathrm{kN}/\mathrm{m}$ | $2.02$ |
| Flessione nel palo | Tragsicherheit | $M_{Rd} = 904.0\,\mathrm{kNm}$ | $\left\vert M\right\vert  = 132.2\,\mathrm{kNm}$ | $6.84$ |
| Forza di taglio nel palo | Tragsicherheit | $V_{Rd} = 268.7\,\mathrm{kN}$ | $\left\vert V\right\vert  = 100.0\,\mathrm{kN}$ | $2.69$ |

**Indicatori**

| Indicatore | Simbolo | Valore |
| :--- | :--- | ---: |
| Molla assiale a compressione | $k_v$ | $1095\,\mathrm{MN}/\mathrm{m}$ |
| Molla assiale a trazione | $k_{v,Z}$ | $936\,\mathrm{MN}/\mathrm{m}$ |
| Molla trasversale, testa libera di ruotare | $k_h$ | $66.26\,\mathrm{MN}/\mathrm{m}$ |
| Molla trasversale, testa incastrata | $K_{HH}$ | $149.93\,\mathrm{MN}/\mathrm{m}$ |
| Accoppiamento in testa | $K_{HM}$ | $-249.35\,\mathrm{MN}$ |
| Molla rotazionale, testa non spostata | $K_{MM}$ | $743.14\,\mathrm{MNm}/\mathrm{rad}$ |

### Parete di cantina

**Indicatori**

| Indicatore | Simbolo | Valore |
| :--- | :--- | ---: |
| Spinta delle terre, orizzontale | $E_{h,d}$ | $72.5\,\mathrm{kN}/\mathrm{m}$ |
| Spinta delle terre, verticale | $E_{v,d}$ | $0\,\mathrm{kN}/\mathrm{m}$ |
| Pressione dell’acqua, orizzontale | $W_{h,d}$ | $8.6\,\mathrm{kN}/\mathrm{m}$ |

### Muro di sostegno

**Indicatori**

| Indicatore | Simbolo | Valore |
| :--- | :--- | ---: |
| Spinta passiva, orizzontale | $R_{h,d}$ | $164.5\,\mathrm{kN}/\mathrm{m}$ |
| Spinta passiva, verticale | $R_{v,d}$ | $-53.4\,\mathrm{kN}/\mathrm{m}$ |

### Muro a L

**Dati del muro di sostegno**

$$
H = 4\,\mathrm{m} \qquad l_V = 0.7\,\mathrm{m} \qquad d_u = 0.3\,\mathrm{m} \qquad l_H = 2.1\,\mathrm{m} \qquad h_F = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Forze e pressione sul piano di posa della fondazione**

| Coefficienti | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Peso sfavorevole, γ\_G,sup | $337$ | $79$ | $41$ | $0.12$ | $134$ | $83$ |
| Peso favorevole, γ\_G,inf | $226$ | $79$ | $74$ | $0.33$ | $119$ | $27$ |
| Ribaltamento, tipo 1 | $204$ | $79$ | $79$ | $0.39$ | $115$ | $16$ |
| Esercizio, per il nocciolo centrale d’inerzia | $226$ | $77$ | $67$ | $0.30$ | $115$ | $31$ |
| Esercizio, per il cedimento | $247$ | $77$ | $56$ | $0.23$ | $115$ | $44$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Ribaltamento del muro | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |
| Risultante nel nocciolo centrale d’inerzia | – | $e_K = 0.517\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.296\,\mathrm{m}$ | $1.74$ |
| Flessione | Parete | $M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}$ | $M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}$ | $1.44$ |
| Forza di taglio | Parete | $v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}$ | $2.31$ |
| Altezza della zona compressa | Parete | $\left(x/d\right)_{max} = 0.350$ | $\left(x/d\right) = 0.173$ | $2.03$ |
| Rottura fragile | Soletta di base davanti | $M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}$ | $M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m}$ | $2.04$ |
| Armatura minima contro la fessurazione | Soletta di base in basso | $n_s = 513.1\,\mathrm{kN}/\mathrm{m}$ | $n_r = 483.3\,\mathrm{kN}/\mathrm{m}$ | $1.06$ |
| Rottura del terreno di fondazione | Peso favorevole, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Scorrimento | Peso favorevole, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Cedimento | flessibile, centro | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

> **Nota:** La soletta di base non è rigida rispetto al terreno sciolto, K \< 0.1 (cap. 11.3): la pressione non è lineare, e il cedimento si calcola come flessibile, sotto il centro.

> **Nota:** Non sono calcolati la pressione dovuta alla compattazione dietro la parete (SIA 267:2013, 12.4.3.6) né l’angolo: come le barre della parete sono ancorate nella soletta di base.

> **Nota:** Questa app non controlla se l’intero pendio scivola con il muro: lo calcola l’app «Scarpata».

### Muro a L

**Dati della fondazione**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 3.1\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Fondazione nastriforme, per metro} \end{aligned}
$$

**Fattori di capacità portante**

| Coesione |  | Sovraccarico laterale |  | Peso della massa scivolante |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.13$ | $d_{q}$ | $1.09$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.53$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.55$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.43$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.38$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.41$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.27$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Rottura del terreno di fondazione | Peso favorevole, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Scorrimento | Peso favorevole, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Ribaltamento del muro | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |

### Muro a L

**Dati della fondazione**

$$
B = 3.1\,\mathrm{m} \qquad \text{Fondazione nastriforme} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{flessibile, centro}
$$

**Strati**

| Strato | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.3$ | $2.0$ | $2.3$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cedimento | flessibile, centro | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

### Muro a gravità

**Dati del muro di sostegno**

$$
H = 3\,\mathrm{m} \qquad d_o = 0.5\,\mathrm{m} \qquad a_V = 1.1\,\mathrm{m} \qquad a_H = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Forze e pressione sul piano di posa della fondazione**

| Coefficienti | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Peso sfavorevole, γ\_G,sup | $151$ | $43$ | $20$ | $0.14$ | $106$ | $45$ |
| Peso favorevole, γ\_G,inf | $118$ | $43$ | $24$ | $0.20$ | $95$ | $24$ |
| Ribaltamento, tipo 1 | $109$ | $43$ | $25$ | $0.23$ | $91$ | $18$ |
| Esercizio, per il nocciolo centrale d’inerzia | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |
| Esercizio, per il cedimento | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Ribaltamento del muro | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |
| Risultante nel nocciolo centrale d’inerzia | – | $e_K = 0.333\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $1.11$ |
| Compressione eccentrica nel muro | – | $e_{Rd} = 0.997\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.418\,\mathrm{m}$ | $2.38$ |
| Giunto aperto nel muro | – | $e_{max} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $2.22$ |
| Taglio nel muro | – | $V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}$ | $6.96$ |
| Rottura del terreno di fondazione | Peso favorevole, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Scorrimento | Peso favorevole, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Cedimento | rigida, punto K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

> **Nota:** Senza armatura nulla distribuisce le fessure dovute al ritiro e alla temperatura: aiutano giunti di dilatazione trasversali al muro (SIA 262:2025, 5.4.1).

> **Nota:** Non è calcolata la pressione dovuta alla compattazione dietro il muro (SIA 267:2013, 12.4.3.6).

> **Nota:** Questa app non controlla se l’intero pendio scivola con il muro: lo calcola l’app «Scarpata».

### Muro a gravità

**Dati della fondazione**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Fondazione nastriforme, per metro} \end{aligned}
$$

**Fattori di capacità portante**

| Coesione |  | Sovraccarico laterale |  | Peso della massa scivolante |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.19$ | $d_{q}$ | $1.13$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.46$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.49$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.36$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.37$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.40$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.26$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Rottura del terreno di fondazione | Peso favorevole, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Scorrimento | Peso favorevole, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Ribaltamento del muro | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |

### Muro a gravità

**Dati della fondazione**

$$
B = 2\,\mathrm{m} \qquad \text{Fondazione nastriforme} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{rigida, punto K}
$$

**Strati**

| Strato | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Morena | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.2$ | $0.8$ | $1.0$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Cedimento | rigida, punto K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

### Wohnhaus

**Dati dell’edificio**

$$
\begin{aligned} & \text{Zona Z1b, classe del suolo di fondazione C, classe d’opera I} \\ & a_{gd} = 0.8\ \mathrm{m/s^2} \qquad \gamma_f = 1.0 \qquad q_x = 1.5 \qquad q_y = 1.5 \end{aligned}
$$

**Forze sostitutive**

| Direzione | $T_1\ [\mathrm{s}]$ | $S_d$ | $F_d\ [\mathrm{kN}]$ | $M_0\ [\mathrm{kNm}]$ | $F_d(q = 1)\ [\mathrm{kN}]$ | $M_0(q = 1)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| x | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |
| y | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |

| Verifica | Designazione | Resistenza | Azione | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Metodo delle forze sostitutive | Direzione x | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,x} = 0.356\,\mathrm{s}$ | $4.50$ |
| Metodo delle forze sostitutive | Direzione y | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,y} = 0.356\,\mathrm{s}$ | $4.50$ |

Tutte le verifiche eseguite sono soddisfatte.

## Valori

| Designazione | Simbolo | Valore | Unità | Origine |
| :--- | :--- | ---: | :--- | :--- |
| Area della sezione, Stütze 300×300 | $A_{\text{Q1}}$ | $90000$ | mm² | calcolato |
| Momento d’inerzia attorno a y, Stütze 300×300 | $I_{y,\text{Q1}}$ | $675$ | ·10⁶ mm⁴ | calcolato |
| Rigidezza assiale, Stütze 300×300, C30/37 | $EA_{\text{Q1}}$ | $3026$ | MN | calcolato |
| Rigidezza flessionale, Stütze 300×300, C30/37 | $EI_{\text{Q1}}$ | $22693$ | kNm² | calcolato |
| Peso proprio per metro, Stütze 300×300, C30/37 | $g_{k,\text{Q1}}$ | $2.25$ | kN/m | calcolato |
| Larghezza, Stütze 300×300 | $b_{\text{Q1}}$ | $300$ | mm | Valore predefinito |
| Altezza, Stütze 300×300 | $h_{\text{Q1}}$ | $300$ | mm | Valore predefinito |
| Area della sezione, Unterzug | $A_{\text{Q2}}$ | $180000$ | mm² | calcolato |
| Momento d’inerzia, Unterzug | $I_{\text{Q2}}$ | $5400$ | ·10⁶ mm⁴ | calcolato |
| Rigidezza assiale, Unterzug, C30/37 | $EA_{\text{Q2}}$ | $6052$ | MN | calcolato |
| Rigidezza flessionale, Unterzug, C30/37 | $EI_{\text{Q2}}$ | $181547$ | kNm² | calcolato |
| Peso proprio per metro, Unterzug, C30/37 | $g_{k,\text{Q2}}$ | $4.5$ | kN/m | calcolato |
| Accelerazione di gravità | $g$ | $10$ | m/s² | Valore predefinito |
| Area della sezione, HEA 300 | $A$ | $112.53$ | cm² | calcolato |
| Momento d’inerzia attorno a y, HEA 300 | $I_y$ | $18263.48$ | cm⁴ | calcolato |
| Rigidezza assiale, HEA 300, S355 | $EA$ | $2363$ | MN | calcolato |
| Rigidezza flessionale, HEA 300, S355 | $EI$ | $38353$ | kNm² | calcolato |
| Peso proprio per metro, HEA 300, S355 | $g_k$ | $0.88$ | kN/m | calcolato |
| Larghezza, HEA 300 | $b$ | $300$ | mm | Valore predefinito |
| Altezza, HEA 300 | $h$ | $290$ | mm | Valore predefinito |
| Raggio di raccordo, HEA 300 | $r$ | $27$ | mm | Valore predefinito |
| Spessore dell’ala, HEA 300 | $t_f$ | $14$ | mm | Valore predefinito |
| Spessore dell’anima, HEA 300 | $t_w$ | $8.5$ | mm | Valore predefinito |
| Accelerazione di gravità | $g$ | $10$ | m/s² | Valore predefinito |
| Modulo di elasticità dell’acciaio da costruzione | $E_a$ | $210000$ | N/mm² | Valore predefinito |
| Massa volumica dell’acciaio da costruzione | $\rho_a$ | $7850$ | kg/m³ | Valore predefinito |
| Valore di dimensionamento del modulo di elasticità | $E_{cd}$ | $28016$ | N/mm² | calcolato |
| Valore medio del modulo di elasticità | $E_{cm}$ | $33620$ | N/mm² | calcolato |
| Deformazione specifica alla fine del ramo ascendente | $\varepsilon_{c1d}$ | $2$ | ‰ | Valore predefinito |
| Deformazione specifica ultima del calcestruzzo | $\varepsilon_{c2d}$ | $3.5$ | ‰ | Valore predefinito |
| Coefficiente che tiene conto della riduzione della resistenza | $\eta_{fc}$ | $1$ |  | calcolato |
| Coefficiente per la durata dell’azione | $\eta_t$ | $1$ |  | Valore predefinito |
| Valore di dimensionamento della resistenza alla compressione del calcestruzzo | $f_{cd}$ | $20$ | N/mm² | calcolato |
| Valore caratteristico della resistenza alla compressione cilindrica | $f_{ck}$ | $30$ | N/mm² | Valore predefinito |
| Valore medio della resistenza alla compressione cilindrica | $f_{cm}$ | $38$ | N/mm² | calcolato |
| Valore medio della resistenza alla trazione | $f_{ctm}$ | $2.9$ | N/mm² | Valore predefinito |
| Fattore parziale per il calcestruzzo | $\gamma_c$ | $1.5$ |  | Valore predefinito |
| Fattore parziale per il modulo di elasticità, elementi compressi con effetti del secondo ordine | $\gamma_{cE}$ | $1.2$ |  | Valore predefinito |
| Coefficiente del modulo di elasticità secondo l’aggregato | $k_E$ | $10000$ |  | Valore predefinito |
| Massa volumica del calcestruzzo, non armato | $\rho_c$ | $2400$ | kg/m³ | Valore predefinito |
| Massa volumica del calcestruzzo armato | $\rho_{sb}$ | $2500$ | kg/m³ | Valore predefinito |
| Valore di dimensionamento della tensione tangenziale limite | $\tau_{cd}$ | $1.1$ | N/mm² | calcolato |
| Modulo di elasticità dell’acciaio d’armatura | $E_s$ | $200000$ | N/mm² | Valore predefinito |
| Valore di dimensionamento della deformazione specifica sotto carico massimo | $\varepsilon_{ud}$ | $4.5$ | % | Valore predefinito |
| Valore di dimensionamento del limite di snervamento | $f_{yd}$ | $435$ | N/mm² | calcolato |
| Valore di dimensionamento del limite di snervamento a compressione | $f_{yd}^{-}$ | $435$ | N/mm² | calcolato |
| Valore caratteristico del limite di snervamento | $f_{yk}$ | $500$ | N/mm² | Valore predefinito |
| Valore caratteristico del limite di snervamento a compressione | $f_{yk}^{-}$ | $500$ | N/mm² | Valore predefinito |
| Fattore parziale per l’acciaio d’armatura | $\gamma_s$ | $1.15$ |  | Valore predefinito |
| Modulo di rigidezza, caratteristico | $E_{s,k,\text{Auffüllung}}$ | $10$ | MN/m² | Valore predefinito |
| Coesione, caratteristica | $c'_{k,\text{Auffüllung}}$ | $0$ | kPa | Valore predefinito |
| Carico volumico sopra l’acqua sotterranea, umido | $\gamma_{\text{Auffüllung}}$ | $19$ | kN/m³ | Valore predefinito |
| Carico volumico sotto l’acqua sotterranea, saturo | $\gamma_{g,\text{Auffüllung}}$ | $20$ | kN/m³ | Valore predefinito |
| Angolo di attrito interno, caratteristico | $\varphi'_{k,\text{Auffüllung}}$ | $30$ | ° | Valore predefinito |
| Modulo di rigidezza, caratteristico | $E_{s,k,\text{Kies, sandig}}$ | $60$ | MN/m² | Valore predefinito |
| Modulo di compressibilità, primo carico | $M_{E,\text{Kies, sandig}}$ | $60$ | MN/m² | Valore predefinito |
| Modulo di compressibilità, ricarico | $M'_{E,\text{Kies, sandig}}$ | $180$ | MN/m² | Valore predefinito |
| Coesione, caratteristica | $c'_{k,\text{Kies, sandig}}$ | $0$ | kPa | Valore predefinito |
| Carico volumico sopra l’acqua sotterranea, umido | $\gamma_{\text{Kies, sandig}}$ | $21$ | kN/m³ | Valore predefinito |
| Carico volumico sotto l’acqua sotterranea, saturo | $\gamma_{g,\text{Kies, sandig}}$ | $22$ | kN/m³ | Valore predefinito |
| Angolo di attrito interno, caratteristico | $\varphi'_{k,\text{Kies, sandig}}$ | $32$ | ° | Valore predefinito |
| Modulo di compressibilità, primo carico | $M_{E,\text{Silt, tonig}}$ | $15$ | MN/m² | Valore predefinito |
| Modulo di compressibilità, ricarico | $M'_{E,\text{Silt, tonig}}$ | $45$ | MN/m² | Valore predefinito |
| Modulo di rigidezza, caratteristico | $E_{s,k,\text{Moräne}}$ | $120$ | MN/m² | Valore predefinito |
| Modulo di compressibilità, primo carico | $M_{E,\text{Moräne}}$ | $100$ | MN/m² | Valore predefinito |
| Modulo di compressibilità, ricarico | $M'_{E,\text{Moräne}}$ | $250$ | MN/m² | Valore predefinito |
| Coesione, caratteristica | $c'_{k,\text{Moräne}}$ | $5$ | kPa | Valore predefinito |
| Carico volumico sopra l’acqua sotterranea, umido | $\gamma_{\text{Moräne}}$ | $22$ | kN/m³ | Valore predefinito |
| Carico volumico sotto l’acqua sotterranea, saturo | $\gamma_{g,\text{Moräne}}$ | $23$ | kN/m³ | Valore predefinito |
| Angolo di attrito interno, caratteristico | $\varphi'_{k,\text{Moräne}}$ | $36$ | ° | Valore predefinito |
| Carico permanente del piano | $G_{k,1}$ | $2500$ | kN | Valore predefinito |
| Carico permanente del piano | $G_{k,2}$ | $2500$ | kN | Valore predefinito |
| Carico permanente del piano | $G_{k,3}$ | $2500$ | kN | Valore predefinito |
| Carico permanente del piano | $G_{k,4}$ | $2000$ | kN | Valore predefinito |
| Carico utile del piano | $Q_{k,1}$ | $800$ | kN | Valore predefinito |
| Carico utile del piano | $Q_{k,2}$ | $800$ | kN | Valore predefinito |
| Carico utile del piano | $Q_{k,3}$ | $800$ | kN | Valore predefinito |
| Carico utile del piano | $Q_{k,4}$ | $0$ | kN | Valore predefinito |
| Quota della rigidezza flessionale non fessurata | $\eta_{EI,1}$ | $0.5$ |  | Valore predefinito |
| Quota della rigidezza flessionale non fessurata | $\eta_{EI,2}$ | $0.5$ |  | Valore predefinito |
| Quota della rigidezza flessionale non fessurata | $\eta_{EI,3}$ | $0.5$ |  | Valore predefinito |
| Quota della rigidezza flessionale non fessurata | $\eta_{EI,4}$ | $0.5$ |  | Valore predefinito |
| Altezza del piano | $h_{1}$ | $3$ | m | Valore predefinito |
| Altezza del piano | $h_{2}$ | $3$ | m | Valore predefinito |
| Altezza del piano | $h_{3}$ | $3$ | m | Valore predefinito |
| Altezza del piano | $h_{4}$ | $3$ | m | Valore predefinito |
| Momento d’inerzia attorno a y del nucleo «Kern aus vier Wänden» | $I_y$ | $5.2214$ | m⁴ | calcolato |
| Momento d’inerzia attorno a y della parte 1 del nucleo «Kern aus vier Wänden» | $I_{y,1}$ | $0.0065$ | m⁴ | calcolato |
| Momento d’inerzia attorno a y della parte 2 del nucleo «Kern aus vier Wänden» | $I_{y,2}$ | $0.0065$ | m⁴ | calcolato |
| Momento d’inerzia attorno a y della parte 3 del nucleo «Kern aus vier Wänden» | $I_{y,3}$ | $2.6042$ | m⁴ | calcolato |
| Momento d’inerzia attorno a y della parte 4 del nucleo «Kern aus vier Wänden» | $I_{y,4}$ | $2.6042$ | m⁴ | calcolato |
| Prodotto d’inerzia del nucleo «Kern aus vier Wänden» | $I_{yz}$ | $0$ | m⁴ | calcolato |
| Momento d’inerzia attorno a z del nucleo «Kern aus vier Wänden» | $I_z$ | $5.2214$ | m⁴ | calcolato |
| Momento d’inerzia attorno a z della parte 1 del nucleo «Kern aus vier Wänden» | $I_{z,1}$ | $2.6042$ | m⁴ | calcolato |
| Momento d’inerzia attorno a z della parte 2 del nucleo «Kern aus vier Wänden» | $I_{z,2}$ | $2.6042$ | m⁴ | calcolato |
| Momento d’inerzia attorno a z della parte 3 del nucleo «Kern aus vier Wänden» | $I_{z,3}$ | $0.0065$ | m⁴ | calcolato |
| Momento d’inerzia attorno a z della parte 4 del nucleo «Kern aus vier Wänden» | $I_{z,4}$ | $0.0065$ | m⁴ | calcolato |
| Grado di conformità del metodo delle forze sostitutive in x | $\alpha_{eff,x}$ | $4.50$ |  | calcolato |
| Grado di conformità del metodo delle forze sostitutive in y | $\alpha_{eff,y}$ | $4.50$ |  | calcolato |
| Coefficiente del carico utile, quasi permanente | $\psi_{2,1}$ | $0.3$ |  | Valore predefinito |
| Coefficiente del carico utile, quasi permanente | $\psi_{2,2}$ | $0.3$ |  | Valore predefinito |
| Coefficiente del carico utile, quasi permanente | $\psi_{2,3}$ | $0.3$ |  | Valore predefinito |
| Coefficiente del carico utile, quasi permanente | $\psi_{2,4}$ | $0.3$ |  | Valore predefinito |
| Fattore di comportamento in x | $q_x$ | $1.5$ |  | Valore predefinito |
| Fattore di comportamento in y | $q_y$ | $1.5$ |  | Valore predefinito |
| Altezza della parete | $H$ | $3$ | m | Valore predefinito |
| Inclinazione della parete rispetto alla verticale | $\alpha$ | $0$ | ° | Valore predefinito |
| Inclinazione del terreno dietro la parete | $\beta$ | $0$ | ° | Valore predefinito |
| Coesione di Strato 1, caratteristica | $c'_{k,1}$ | $0$ | kPa | calcolato |
| Coesione di Strato 2, caratteristica | $c'_{k,2}$ | $0$ | kPa | calcolato |
| Spessore di Strato 1 | $d_{1}$ | $1$ | m | Valore predefinito |
| Spessore di Strato 2 | $d_{2}$ | $2.5$ | m | Valore predefinito |
| Spinta delle terre, orizzontale, valore di dimensionamento | $E_{h,d}$ | $72.5$ | kN/m | calcolato |
| Spinta delle terre, verticale, valore di dimensionamento | $E_{v,d}$ | $0$ | kN/m | calcolato |
| Pressione dell’acqua, orizzontale, valore di dimensionamento | $W_{h,d}$ | $8.6$ | kN/m | calcolato |
| Carico volumico di Strato 1 sopra l’acqua sotterranea | $\gamma_{1}$ | $19$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sopra l’acqua sotterranea | $\gamma_{2}$ | $21$ | kN/m³ | calcolato |
| Coefficiente di carico della spinta delle terre dovuta al terreno sciolto e al sovraccarico | $\gamma_{G,Q}$ | $1.35$ |  | Valore predefinito |
| Coefficiente di carico della pressione dell’acqua | $\gamma_W$ | $1.2$ |  | Valore predefinito |
| Carico volumico di Strato 1 sotto l’acqua sotterranea | $\gamma_{g,1}$ | $20$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sotto l’acqua sotterranea | $\gamma_{g,2}$ | $22$ | kN/m³ | calcolato |
| Carico volumico dell’acqua sotterranea | $\gamma_w$ | $10$ | kN/m³ | calcolato |
| Angolo di attrito interno di Strato 1, caratteristico | $\varphi'_{k,1}$ | $30$ | ° | calcolato |
| Angolo di attrito interno di Strato 2, caratteristico | $\varphi'_{k,2}$ | $32$ | ° | calcolato |
| Sovraccarico permanente sul terreno | $q_G$ | $0$ | kN/m² | Valore predefinito |
| Sovraccarico variabile sul terreno | $q_Q$ | $10$ | kN/m² | Valore predefinito |
| Profondità del livello della falda dietro la parete | $t_w$ | $1.8$ | m | Valore predefinito |
| Altezza della parete | $H$ | $1.5$ | m | Valore predefinito |
| Inclinazione della parete rispetto alla verticale | $\alpha$ | $0$ | ° | Valore predefinito |
| Inclinazione del terreno dietro la parete | $\beta$ | $0$ | ° | Valore predefinito |
| Coesione di Strato 1, caratteristica | $c'_{k,1}$ | $5$ | kPa | calcolato |
| Spessore di Strato 1 | $d_{1}$ | $2$ | m | Valore predefinito |
| Spinta passiva, orizzontale, valore di dimensionamento | $R_{h,d}$ | $164.5$ | kN/m | calcolato |
| Spinta passiva, verticale, valore di dimensionamento | $R_{v,d}$ | $-53.4$ | kN/m | calcolato |
| Carico volumico di Strato 1 sopra l’acqua sotterranea | $\gamma_{1}$ | $22$ | kN/m³ | calcolato |
| Coefficiente di resistenza della spinta passiva | $\gamma_M$ | $1.4$ |  | Valore predefinito |
| Carico volumico di Strato 1 sotto l’acqua sotterranea | $\gamma_{g,1}$ | $23$ | kN/m³ | calcolato |
| Angolo di attrito interno di Strato 1, caratteristico | $\varphi'_{k,1}$ | $36$ | ° | calcolato |
| Sovraccarico permanente sul terreno | $q_G$ | $0$ | kN/m² | Valore predefinito |
| Sovraccarico variabile sul terreno | $q_Q$ | $0$ | kN/m² | Valore predefinito |
| Accelerazione di gravità | $g$ | $10$ | m/s² | Valore predefinito |
| Carico volumico del liquido | $\gamma_{fl}$ | $10$ | kN/m³ | calcolato |
| Massa volumica del liquido | $\rho_{fl}$ | $1000$ | kg/m³ | Valore predefinito |
| Lunghezza della fondazione | $L$ | $2.5$ | m | Valore predefinito |
| Inclinazione del piano di posa della fondazione | $\alpha$ | $0$ | ° | Valore predefinito |
| Larghezza della fondazione | $b$ | $2$ | m | Valore predefinito |
| Inclinazione del terreno | $\beta$ | $0$ | ° | Valore predefinito |
| Coesione, valore di dimensionamento | $c_{eff}$ | $0$ | kPa | calcolato |
| Coesione, caratteristica | $c'_k$ | $0$ | kPa | calcolato |
| Attrito alla base rispetto all’angolo di attrito interno, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Valore predefinito |
| Carico volumico del terreno, senza fattore parziale | $\gamma$ | $21$ | kN/m³ | calcolato |
| Coefficiente di resistenza per la rottura del terreno di fondazione e lo scorrimento | $\gamma_R$ | $1.2$ |  | Valore predefinito |
| Carico volumico del terreno immerso | $\gamma'$ | $12$ | kN/m³ | calcolato |
| Fattore parziale della coesione | $\gamma_c$ | $1.5$ |  | Valore predefinito |
| Carico volumico del terreno sciolto sotto l’acqua sotterranea, saturo | $\gamma_g$ | $22$ | kN/m³ | calcolato |
| Fattore parziale dell’angolo di attrito interno | $\gamma_{\varphi}$ | $1.2$ |  | Valore predefinito |
| Carico volumico dell’acqua sotterranea | $\gamma_w$ | $10$ | kN/m³ | calcolato |
| Grado di conformità Scorrimento – Tragsicherheit | $\alpha_{eff,GL,\text{Tragsicherheit}}$ | $4.34$ |  | calcolato |
| Grado di conformità Rottura del terreno di fondazione – Tragsicherheit | $\alpha_{eff,GB,\text{Tragsicherheit}}$ | $1.58$ |  | calcolato |
| Angolo di attrito interno, valore di dimensionamento | $\varphi_{eff}$ | $27.51$ | ° | calcolato |
| Angolo di attrito interno, caratteristico | $\varphi'_k$ | $32$ | ° | calcolato |
| Sovraccarico permanente accanto alla fondazione | $q_{Ed}$ | $0$ | kPa | Valore predefinito |
| Profondità del piano di posa della fondazione sotto il terreno | $t$ | $1.2$ | m | Valore predefinito |
| Profondità del livello della falda più alto sotto il terreno | $t_1$ | $5$ | m | Valore predefinito |
| Inclinazione del piano di posa della fondazione | $\alpha$ | $0$ | ° | Valore predefinito |
| Larghezza della fondazione | $b$ | $3.1$ | m | Valore predefinito |
| Inclinazione del terreno | $\beta$ | $0$ | ° | Valore predefinito |
| Coesione, valore di dimensionamento | $c_{eff}$ | $3.3$ | kPa | calcolato |
| Coesione, caratteristica | $c'_k$ | $5$ | kPa | calcolato |
| Attrito alla base rispetto all’angolo di attrito interno, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Valore predefinito |
| Carico volumico del terreno, senza fattore parziale | $\gamma$ | $22$ | kN/m³ | calcolato |
| Coefficiente di resistenza per la rottura del terreno di fondazione e lo scorrimento | $\gamma_R$ | $1.2$ |  | Valore predefinito |
| Carico volumico del terreno immerso | $\gamma'$ | $13$ | kN/m³ | calcolato |
| Fattore parziale della coesione | $\gamma_c$ | $1.5$ |  | Valore predefinito |
| Carico volumico del terreno sciolto sotto l’acqua sotterranea, saturo | $\gamma_g$ | $23$ | kN/m³ | calcolato |
| Fattore parziale dell’angolo di attrito interno | $\gamma_{\varphi}$ | $1.2$ |  | Valore predefinito |
| Carico volumico dell’acqua sotterranea | $\gamma_w$ | $10$ | kN/m³ | calcolato |
| Grado di conformità Scorrimento – Peso favorevole, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.39$ |  | calcolato |
| Grado di conformità Scorrimento – Peso sfavorevole, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $2.08$ |  | calcolato |
| Grado di conformità Rottura del terreno di fondazione – Peso favorevole, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.12$ |  | calcolato |
| Grado di conformità Rottura del terreno di fondazione – Peso sfavorevole, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.67$ |  | calcolato |
| Angolo di attrito interno, valore di dimensionamento | $\varphi_{eff}$ | $31.19$ | ° | calcolato |
| Angolo di attrito interno, caratteristico | $\varphi'_k$ | $36$ | ° | calcolato |
| Sovraccarico permanente accanto alla fondazione | $q_{Ed}$ | $0$ | kPa | Valore predefinito |
| Profondità del piano di posa della fondazione sotto il terreno | $t$ | $1$ | m | Valore predefinito |
| Profondità del livello della falda più alto sotto il terreno | $t_1$ | $1$ | m | Valore predefinito |
| Inclinazione del piano di posa della fondazione | $\alpha$ | $0$ | ° | Valore predefinito |
| Larghezza della fondazione | $b$ | $2$ | m | Valore predefinito |
| Inclinazione del terreno | $\beta$ | $0$ | ° | Valore predefinito |
| Coesione, valore di dimensionamento | $c_{eff}$ | $3.3$ | kPa | calcolato |
| Coesione, caratteristica | $c'_k$ | $5$ | kPa | calcolato |
| Attrito alla base rispetto all’angolo di attrito interno, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Valore predefinito |
| Carico volumico del terreno, senza fattore parziale | $\gamma$ | $22$ | kN/m³ | calcolato |
| Coefficiente di resistenza per la rottura del terreno di fondazione e lo scorrimento | $\gamma_R$ | $1.2$ |  | Valore predefinito |
| Carico volumico del terreno immerso | $\gamma'$ | $13$ | kN/m³ | calcolato |
| Fattore parziale della coesione | $\gamma_c$ | $1.5$ |  | Valore predefinito |
| Carico volumico del terreno sciolto sotto l’acqua sotterranea, saturo | $\gamma_g$ | $23$ | kN/m³ | calcolato |
| Fattore parziale dell’angolo di attrito interno | $\gamma_{\varphi}$ | $1.2$ |  | Valore predefinito |
| Carico volumico dell’acqua sotterranea | $\gamma_w$ | $10$ | kN/m³ | calcolato |
| Grado di conformità Scorrimento – Peso favorevole, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.34$ |  | calcolato |
| Grado di conformità Scorrimento – Peso sfavorevole, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $1.72$ |  | calcolato |
| Grado di conformità Rottura del terreno di fondazione – Peso favorevole, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.56$ |  | calcolato |
| Grado di conformità Rottura del terreno di fondazione – Peso sfavorevole, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.87$ |  | calcolato |
| Angolo di attrito interno, valore di dimensionamento | $\varphi_{eff}$ | $31.19$ | ° | calcolato |
| Angolo di attrito interno, caratteristico | $\varphi'_k$ | $36$ | ° | calcolato |
| Sovraccarico permanente accanto alla fondazione | $q_{Ed}$ | $0$ | kPa | Valore predefinito |
| Profondità del piano di posa della fondazione sotto il terreno | $t$ | $1$ | m | Valore predefinito |
| Profondità del livello della falda più alto sotto il terreno | $t_1$ | $1$ | m | Valore predefinito |
| Diametro del palo | $D$ | $900$ | mm | Valore predefinito |
| Modulo di rigidezza di Strato 1, caratteristico | $E_{s,k,1}$ | $10$ | MN/m² | calcolato |
| Modulo di rigidezza di Strato 2, caratteristico | $E_{s,k,2}$ | $60$ | MN/m² | calcolato |
| Modulo di rigidezza di Strato 3, caratteristico | $E_{s,k,3}$ | $120$ | MN/m² | calcolato |
| Coefficiente di spinta delle terre sul fusto in Strato 2 | $K_{2}$ | $0.44$ |  | Valore predefinito |
| Coefficiente di spinta delle terre sul fusto in Strato 3 | $K_{3}$ | $0.41$ |  | Valore predefinito |
| Lunghezza del palo | $L$ | $12$ | m | Valore predefinito |
| Copriferro della spirale | $c$ | $75$ | mm | Valore predefinito |
| Coesione di Strato 1, caratteristica | $c'_{k,1}$ | $0$ | kPa | calcolato |
| Coesione di Strato 2, caratteristica | $c'_{k,2}$ | $0$ | kPa | calcolato |
| Coesione di Strato 3, caratteristica | $c'_{k,3}$ | $5$ | kPa | calcolato |
| Spessore di Strato 1 | $d_{1}$ | $2$ | m | Valore predefinito |
| Spessore di Strato 2 | $d_{2}$ | $6$ | m | Valore predefinito |
| Spessore di Strato 3 | $d_{3}$ | $15$ | m | Valore predefinito |
| Attrito palo–terreno in Strato 2, come quota di φ'\_k | $k_{\delta,2}$ | $1$ |  | Valore predefinito |
| Attrito palo–terreno in Strato 3, come quota di φ'\_k | $k_{\delta,3}$ | $1$ |  | Valore predefinito |
| Fattore di conversione della resistenza esterna | $\eta_a$ | $0.7$ |  | Valore predefinito |
| Fattore di conversione della resistenza interna | $\eta_i$ | $0.8$ |  | Valore predefinito |
| Fattore di conversione della resistenza esterna trasversale | $\eta_{a,tr}$ | $0.7$ |  | Valore predefinito |
| Carico volumico di Strato 1 sopra l’acqua sotterranea | $\gamma_{1}$ | $19$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sopra l’acqua sotterranea | $\gamma_{2}$ | $21$ | kN/m³ | calcolato |
| Carico volumico di Strato 3 sopra l’acqua sotterranea | $\gamma_{3}$ | $22$ | kN/m³ | calcolato |
| Carico volumico di Strato 1 sotto l’acqua sotterranea | $\gamma_{g,1}$ | $20$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sotto l’acqua sotterranea | $\gamma_{g,2}$ | $22$ | kN/m³ | calcolato |
| Carico volumico di Strato 3 sotto l’acqua sotterranea | $\gamma_{g,3}$ | $23$ | kN/m³ | calcolato |
| Carico volumico dell’acqua sotterranea | $\gamma_w$ | $10$ | kN/m³ | calcolato |
| Numero di barre longitudinali | $n$ | $12$ |  | Valore predefinito |
| Grado di conformità resistenza esterna – Tragsicherheit | $\alpha_{eff,a,\text{Tragsicherheit}}$ | $1.15$ |  | calcolato |
| Grado di conformità resistenza interna – Tragsicherheit | $\alpha_{eff,i,\text{Tragsicherheit}}$ | $5.66$ |  | calcolato |
| Grado di conformità, flessione nel palo – Tragsicherheit | $\alpha_{eff,M,\text{Tragsicherheit}}$ | $6.84$ |  | calcolato |
| Grado di conformità, forza di taglio nel palo – Tragsicherheit | $\alpha_{eff,V,\text{Tragsicherheit}}$ | $2.69$ |  | calcolato |
| Grado di conformità, reazione del terreno – Tragsicherheit | $\alpha_{eff,E,\text{Tragsicherheit}}$ | $2.02$ |  | calcolato |
| Grado di conformità, resistenza esterna trasversale – Tragsicherheit | $\alpha_{eff,tr,\text{Tragsicherheit}}$ | $3.30$ |  | calcolato |
| Angolo di attrito interno di Strato 1, caratteristico | $\varphi'_{k,1}$ | $30$ | ° | calcolato |
| Angolo di attrito interno di Strato 2, caratteristico | $\varphi'_{k,2}$ | $32$ | ° | calcolato |
| Angolo di attrito interno di Strato 3, caratteristico | $\varphi'_{k,3}$ | $36$ | ° | calcolato |
| Diametro della barra longitudinale | $\varnothing_l$ | $20$ | mm | Valore predefinito |
| Diametro della spirale | $\varnothing_w$ | $10$ | mm | Valore predefinito |
| Attrito laterale in Strato 1, caratteristico | $q_{s,k,1}$ | $0$ | kPa | Valore predefinito |
| Passo della spirale | $s_w$ | $150$ | mm | Valore predefinito |
| Molla trasversale, testa incastrata | $K_{HH}$ | $149.93$ | MN/m | calcolato |
| Accoppiamento in testa | $K_{HM}$ | $-249.35$ | MN | calcolato |
| Molla rotazionale, testa non spostata | $K_{MM}$ | $743.14$ | MNm/rad | calcolato |
| Molla trasversale, testa libera di ruotare | $k_h$ | $66.26$ | MN/m | calcolato |
| Molla assiale a compressione | $k_v$ | $1095$ | MN/m | calcolato |
| Molla assiale a trazione | $k_{v,Z}$ | $936$ | MN/m | calcolato |
| Profondità della testa del palo sotto la superficie del terreno | $t_K$ | $1.5$ | m | Valore predefinito |
| Profondità sotto la superficie del terreno fino alla quale la fondazione elastica trasversale cresce da zero | $t_{red}$ | $2$ | m | Valore predefinito |
| Profondità del livello della falda più alto sotto il terreno | $t_w$ | $3$ | m | Valore predefinito |
| Diametro massimo dell’aggregato | $D_{max}$ | $32$ | mm | Valore predefinito |
| Larghezza considerata (x) | $b$ | $1000$ | mm | Valore predefinito |
| Larghezza considerata (y) | $b_y$ | $1000$ | mm | Valore predefinito |
| Quantità di armatura per metro cubo di calcestruzzo | $\mu_s$ | $123$ | kg/m³ | calcolato |
| Copriferro superiore | $c_{nom,o}$ | $35$ | mm | Valore predefinito |
| Copriferro inferiore | $c_{nom,u}$ | $35$ | mm | Valore predefinito |
| Altezza dei distanziatori (dal lato superiore dello strato inferiore interno al lato inferiore dello strato superiore interno) | $h_{Dist}$ | $176$ | mm | calcolato |
| Dimensione massima dell’elemento annegato (larghezza o altezza) | $e_{Einlage}$ | $0$ | mm | Valore predefinito |
| Spessore della piastra | $h$ | $300$ | mm | Valore predefinito |
| Momento resistente con N\_Ed = 0, trazione in alto | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3$ | kNm | calcolato |
| Momento resistente con N\_Ed = 0, trazione in basso | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6$ | kNm | calcolato |
| Resistenza a compressione con M\_Ed = 0 | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000$ | kN | calcolato |
| Resistenza a trazione con M\_Ed = 0 | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8$ | kN | calcolato |
| Resistenza al taglio senza staffe con M\_Ed = 0 e N\_Ed = 0 | $V_{Rd,max}$ | $266.3$ | kN/m | calcolato |
| Resistenza al taglio senza staffe con M\_Ed = M\_Rd e N\_Ed = 0 | $V_{Rd,min}$ | $162.9$ | kN/m | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione in alto | $\left(x/d\right)^{-}$ | $0.078$ |  | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione in basso | $\left(x/d\right)^{+}$ | $0.258$ |  | calcolato |
| Sezione di armatura strato 1 Armatura di base | $A_{s,1,y,g}$ | $754$ | mm² | calcolato |
| Diametro della barra strato 1 Armatura di base | $\varnothing_{1,y,g}$ | $12$ | mm | Valore predefinito |
| Interasse strato 1 Armatura di base | $s_{1,y,g}$ | $150$ | mm | Valore predefinito |
| Profondità strato 1 Armatura di base dal lembo superiore | $z_{1,y,g}$ | $259$ | mm | calcolato |
| Sezione di armatura strato 2 Armatura di base | $A_{s,2,x,g}$ | $1696$ | mm² | calcolato |
| Diametro della barra strato 2 Armatura di base | $\varnothing_{2,x,g}$ | $18$ | mm | Valore predefinito |
| Interasse strato 2 Armatura di base | $s_{2,x,g}$ | $150$ | mm | Valore predefinito |
| Profondità strato 2 Armatura di base dal lembo superiore | $z_{2,x,g}$ | $244$ | mm | calcolato |
| Sezione di armatura strato 2 Armatura aggiuntiva | $A_{s,2,x,z}$ | $754$ | mm² | calcolato |
| Diametro della barra strato 2 Armatura aggiuntiva | $\varnothing_{2,x,z}$ | $12$ | mm | Valore predefinito |
| Interasse strato 2 Armatura aggiuntiva | $s_{2,x,z}$ | $150$ | mm | Valore predefinito |
| Profondità strato 2 Armatura aggiuntiva dal lembo superiore | $z_{2,x,z}$ | $241$ | mm | calcolato |
| Sezione di armatura strato 3 Armatura di base | $A_{s,3,x,g}$ | $754$ | mm² | calcolato |
| Diametro della barra strato 3 Armatura di base | $\varnothing_{3,x,g}$ | $12$ | mm | Valore predefinito |
| Interasse strato 3 Armatura di base | $s_{3,x,g}$ | $150$ | mm | Valore predefinito |
| Profondità strato 3 Armatura di base dal lembo superiore | $z_{3,x,g}$ | $53$ | mm | calcolato |
| Sezione di armatura strato 4 Armatura di base | $A_{s,4,y,g}$ | $754$ | mm² | calcolato |
| Diametro della barra strato 4 Armatura di base | $\varnothing_{4,y,g}$ | $12$ | mm | Valore predefinito |
| Interasse strato 4 Armatura di base | $s_{4,y,g}$ | $150$ | mm | Valore predefinito |
| Profondità strato 4 Armatura di base dal lembo superiore | $z_{4,y,g}$ | $41$ | mm | calcolato |
| Grado di conformità, Duttilità – strato 2 | $\alpha_{eff,D,2}$ | $1.36$ |  | calcolato |
| Altezza della zona compressa relativa – strato 2 | $\left(x/d\right)_{2}$ | $0.258$ |  | calcolato |
| Grado di conformità, Duttilità – strato 3 | $\alpha_{eff,D,3}$ | $4.49$ |  | calcolato |
| Altezza della zona compressa relativa – strato 3 | $\left(x/d\right)_{3}$ | $0.078$ |  | calcolato |
| Grado di conformità, distanza libera – strato 1 | $\alpha_{eff,KR,a,1}$ | $4.31$ |  | calcolato |
| Grado di conformità, distanza libera – strato 2 | $\alpha_{eff,KR,a,2}$ | $1.88$ |  | calcolato |
| Grado di conformità, distanza libera – strato 3 | $\alpha_{eff,KR,a,3}$ | $4.31$ |  | calcolato |
| Grado di conformità, distanza libera – strato 4 | $\alpha_{eff,KR,a,4}$ | $4.31$ |  | calcolato |
| Grado di conformità, interasse – strato 2 | $\alpha_{eff,KR,s,2}$ | $4.00$ |  | calcolato |
| Grado di conformità, interasse – strato 3 | $\alpha_{eff,KR,s,3}$ | $2.00$ |  | calcolato |
| Momento resistente con N\_Ed (direzione x) – Feld | $M_{Rd,x}(N_{Ed})_{\text{Feld}}$ | $230.6$ | kNm | calcolato |
| Grado di conformità direzione x – Feld | $\alpha_{eff,x,\text{Feld}}$ | $2.31$ |  | calcolato |
| Momento resistente con N\_Ed (direzione x) – Feld mit Druck | $M_{Rd,x}(N_{Ed})_{\text{Feld mit Druck}}$ | $248.5$ | kNm | calcolato |
| Grado di conformità direzione x – Feld mit Druck | $\alpha_{eff,x,\text{Feld mit Druck}}$ | $2.48$ |  | calcolato |
| Momento resistente con N = 0, negativo (direzione x) | $M_{Rd,x}(N=0)^{-}$ | $-78.3$ | kNm | calcolato |
| Momento resistente con N = 0, positivo (direzione x) | $M_{Rd,x}(N=0)^{+}$ | $230.6$ | kNm | calcolato |
| Momento resistente positivo massimo (direzione x) | $M_{Rd,x}^{+}$ | $319$ | kNm | calcolato |
| Momento resistente negativo massimo (direzione x) | $M_{Rd,x}^{-}$ | $-251.7$ | kNm | calcolato |
| Forza di compressione massima sopportabile (direzione x) | $N_{Rd,x}^{-}$ | $-6000$ | kN | calcolato |
| Forza di trazione massima sopportabile (direzione x) | $N_{Rd,x}^{+}$ | $1393.2$ | kN | calcolato |
| Momento resistente con N\_Ed (direzione x) – Stütze | $M_{Rd,x}(N_{Ed})_{\text{Stütze}}$ | $78.3$ | kNm | calcolato |
| Grado di conformità direzione x – Stütze | $\alpha_{eff,x,\text{Stütze}}$ | $1.57$ |  | calcolato |
| Grado di conformità, Sforzo normale di fessurazione – strato 2 x | $\alpha_{eff,NR,2,x}$ | $3.24$ |  | calcolato |
| Grado di conformità, Sforzo normale di fessurazione – strato 3 x | $\alpha_{eff,NR,3,x}$ | $0.996$ |  | calcolato |
| Grado di conformità, Tensione nell’acciaio in base all’ampiezza delle fessure direzione x – Feld (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld (60 \%)}}$ | $4.47$ |  | calcolato |
| Grado di conformità, Tensione nell’acciaio in base all’ampiezza delle fessure direzione x – Feld mit Druck (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld mit Druck (60 \%)}}$ | $6.74$ |  | calcolato |
| Grado di conformità, Tensione nell’acciaio in base all’ampiezza delle fessure direzione x – Stütze (60 %) | $\alpha_{eff,\sigma,w,x,\text{Stütze (60 \%)}}$ | $3.03$ |  | calcolato |
| Grado di conformità, rottura fragile – strato 2 x | $\alpha_{eff,SV,2,x}$ | $5.57$ |  | calcolato |
| Grado di conformità, rottura fragile – strato 3 x | $\alpha_{eff,SV,3,x}$ | $1.89$ |  | calcolato |
| Grado di conformità, rottura fragile a trazione – strato 2 x | $\alpha_{eff,SZ,2,x}$ | $2.82$ |  | calcolato |
| Grado di conformità, rottura fragile a trazione – strato 3 x | $\alpha_{eff,SZ,3,x}$ | $0.87$ |  | calcolato |
| Grado di conformità, deformazione – Feld | $\alpha_{eff,w,\text{Feld}}$ | $1.17$ |  | calcolato |
| Grado di conformità, Coazione a flessione – strato 2 x | $\alpha_{eff,ZB,2,x}$ | $6.49$ |  | calcolato |
| Grado di conformità, Coazione a flessione – strato 3 x | $\alpha_{eff,ZB,3,x}$ | $2.12$ |  | calcolato |
| Fattore di amplificazione della freccia, trazione in alto | $\omega_w'$ | $7.86$ |  | calcolato |
| Fattore di amplificazione della freccia, trazione in basso | $\omega_w$ | $4.18$ |  | calcolato |
| Area della sezione lorda | $A$ | $180000$ | mm² | calcolato |
| Area d’acciaio dell’armatura | $A_{s,tot}$ | $1483$ | mm² | calcolato |
| Momento d’inerzia attorno a y | $I_y$ | $5400$ | ·10⁶ mm⁴ | calcolato |
| Prodotto d’inerzia | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | calcolato |
| Momento d’inerzia attorno a z | $I_z$ | $1350$ | ·10⁶ mm⁴ | calcolato |
| Inclinazione massima delle diagonali compresse | $\alpha_{max}$ | $45$ | ° | Valore predefinito |
| Inclinazione minima delle diagonali compresse | $\alpha_{min}$ | $30$ | ° | Valore predefinito |
| Riduzione della resistenza alla compressione del calcestruzzo nelle diagonali compresse | $k_c$ | $0.55$ |  | Valore predefinito |
| Momento resistente con N\_Ed = 0, trazione a sinistra | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4$ | kNm | calcolato |
| Momento resistente con N\_Ed = 0, trazione in alto | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2$ | kNm | calcolato |
| Momento resistente con N\_Ed = 0, trazione a destra | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4$ | kNm | calcolato |
| Momento resistente con N\_Ed = 0, trazione in basso | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7$ | kNm | calcolato |
| Resistenza a compressione con deformazione specifica uniforme | $N_{Rd}^{-}$ | $-4163.5$ | kN | calcolato |
| Resistenza a trazione con deformazione specifica uniforme | $N_{Rd}^{+}$ | $644.7$ | kN | calcolato |
| Resistenza alla torsione delle pareti di taglio, da sole | $T_{Rd}$ | $78.9$ | kNm | calcolato |
| Resistenza al taglio in y delle pareti di taglio, da sole | $V_{y,Rd}$ | $157.7$ | kN | calcolato |
| Resistenza al taglio in z delle pareti di taglio, da sole | $V_{z,Rd}$ | $394.3$ | kN | calcolato |
| Quantità di armatura per metro cubo di calcestruzzo | $\mu_s$ | $65$ | kg/m³ | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione a sinistra | $\left(x/d\right)_{z}^{+}$ | $0.317$ |  | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione in alto | $\left(x/d\right)_{y}^{-}$ | $0.079$ |  | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione a destra | $\left(x/d\right)_{z}^{-}$ | $0.317$ |  | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione in basso | $\left(x/d\right)_{y}^{+}$ | $0.167$ |  | calcolato |
| Grado di conformità, duttilità – trazione a sinistra | $\alpha_{eff,x/d,\text{Zug links}}$ | $1.10$ |  | calcolato |
| Grado di conformità, duttilità – trazione in alto | $\alpha_{eff,x/d,\text{Zug oben}}$ | $4.41$ |  | calcolato |
| Grado di conformità, duttilità – trazione a destra | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $1.10$ |  | calcolato |
| Grado di conformità, duttilità – trazione in basso | $\alpha_{eff,x/d,\text{Zug unten}}$ | $2.10$ |  | calcolato |
| Grado di conformità, flessione e sforzo normale – Feld | $\alpha_{eff,\text{Feld}}$ | $1.34$ |  | calcolato |
| Forza di compressione massima sopportabile | $N_{Rd}^{-}$ | $-4163.5$ | kN | calcolato |
| Forza di trazione massima sopportabile | $N_{Rd}^{+}$ | $644.7$ | kN | calcolato |
| Grado di conformità, Sforzo normale di fessurazione – sezione intera | $\alpha_{eff,NR}$ | $1.63$ |  | calcolato |
| Grado di conformità, Tensione nell’acciaio in base all’ampiezza delle fessure – Feld (60 %) | $\alpha_{eff,\sigma,w,\text{Feld (60 \%)}}$ | $3.52$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione a sinistra | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.83$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione in alto | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.18$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione a destra | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.83$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione in basso | $\alpha_{eff,Riss,\text{Zug unten}}$ | $5.85$ |  | calcolato |
| Grado di conformità, rottura fragile a trazione – sezione intera | $\alpha_{eff,SZ}$ | $1.42$ |  | calcolato |
| Momento della forza di trazione longitudinale attorno a y – Feld | $\Delta M_y$ | $0$ | kNm | calcolato |
| Momento della forza di trazione longitudinale attorno a z – Feld | $\Delta M_z$ | $-13$ | kNm | calcolato |
| Forza di trazione longitudinale da forza di taglio e torsione – Feld | $\Delta N$ | $311.8$ | kN | calcolato |
| Grado di conformità, forza di taglio e torsione – Feld | $\alpha_{eff,V,\text{Feld}}$ | $1.75$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione a sinistra | $\alpha_{eff,ZB,\text{Zug links}}$ | $2.21$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione in alto | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.26$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione a destra | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $2.21$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione in basso | $\alpha_{eff,ZB,\text{Zug unten}}$ | $6.70$ |  | calcolato |
| Baricentro, y | $y_S$ | $150$ | mm | calcolato |
| Baricentro, z | $z_S$ | $300$ | mm | calcolato |
| Area della sezione lorda | $A$ | $5000000$ | mm² | calcolato |
| Area d’acciaio dell’armatura | $A_{s,tot}$ | $30762$ | mm² | calcolato |
| Momento d’inerzia attorno a y | $I_y$ | $64635416.7$ | ·10⁶ mm⁴ | calcolato |
| Prodotto d’inerzia | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | calcolato |
| Momento d’inerzia attorno a z | $I_z$ | $91510416.7$ | ·10⁶ mm⁴ | calcolato |
| Inclinazione massima delle diagonali compresse | $\alpha_{max}$ | $45$ | ° | Valore predefinito |
| Inclinazione minima delle diagonali compresse | $\alpha_{min}$ | $30$ | ° | Valore predefinito |
| Riduzione della resistenza alla compressione del calcestruzzo nelle diagonali compresse | $k_c$ | $0.55$ |  | Valore predefinito |
| Momento resistente con N\_Ed = 0, trazione a sinistra | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7$ | kNm | calcolato |
| Momento resistente con N\_Ed = 0, trazione in alto | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6$ | kNm | calcolato |
| Momento resistente con N\_Ed = 0, trazione a destra | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7$ | kNm | calcolato |
| Momento resistente con N\_Ed = 0, trazione in basso | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6$ | kNm | calcolato |
| Resistenza a compressione con deformazione specifica uniforme | $N_{Rd}^{-}$ | $-111689.7$ | kN | calcolato |
| Resistenza a trazione con deformazione specifica uniforme | $N_{Rd}^{+}$ | $13375$ | kN | calcolato |
| Quantità di armatura per metro cubo di calcestruzzo | $\mu_s$ | $48$ | kg/m³ | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione a sinistra | $\left(x/d\right)_{z}^{+}$ | $0.021$ |  | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione in alto | $\left(x/d\right)_{y}^{-}$ | $0.023$ |  | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione a destra | $\left(x/d\right)_{z}^{-}$ | $0.021$ |  | calcolato |
| Altezza della zona compressa relativa con N\_Ed = 0, trazione in basso | $\left(x/d\right)_{y}^{+}$ | $0.023$ |  | calcolato |
| Grado di conformità, duttilità – trazione a sinistra | $\alpha_{eff,x/d,\text{Zug links}}$ | $17.06$ |  | calcolato |
| Grado di conformità, duttilità – trazione in alto | $\alpha_{eff,x/d,\text{Zug oben}}$ | $15.32$ |  | calcolato |
| Grado di conformità, duttilità – trazione a destra | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $17.06$ |  | calcolato |
| Grado di conformità, duttilità – trazione in basso | $\alpha_{eff,x/d,\text{Zug unten}}$ | $15.32$ |  | calcolato |
| Forza di compressione massima sopportabile | $N_{Rd}^{-}$ | $-111689.7$ | kN | calcolato |
| Forza di trazione massima sopportabile | $N_{Rd}^{+}$ | $13375$ | kN | calcolato |
| Grado di conformità, Sforzo normale di fessurazione – sezione intera | $\alpha_{eff,NR}$ | $1.19$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione a sinistra | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.01$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione in alto | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.97$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione a destra | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.01$ |  | calcolato |
| Grado di conformità, rottura fragile – trazione in basso | $\alpha_{eff,Riss,\text{Zug unten}}$ | $1.97$ |  | calcolato |
| Grado di conformità, rottura fragile a trazione – sezione intera | $\alpha_{eff,SZ}$ | $1.04$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione a sinistra | $\alpha_{eff,ZB,\text{Zug links}}$ | $1.72$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione in alto | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.70$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione a destra | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $1.72$ |  | calcolato |
| Grado di conformità, Coazione a flessione – trazione in basso | $\alpha_{eff,ZB,\text{Zug unten}}$ | $1.70$ |  | calcolato |
| Baricentro, y | $y_S$ | $6000$ | mm | calcolato |
| Baricentro, z | $z_S$ | $5000$ | mm | calcolato |
| Coefficiente termico | $C_T$ | $1$ |  | Valore predefinito |
| Altitudine del sito | $H_M$ | $600$ | m | Valore predefinito |
| Pendenza del lato sinistro del tetto | $\alpha_1$ | $20$ | ° | Valore predefinito |
| Pendenza del lato destro del tetto | $\alpha_2$ | $45$ | ° | Valore predefinito |
| Larghezza dell’edificio lungo il colmo | $b$ | $30$ | m | Valore predefinito |
| Fattore dinamico | $c_d$ | $1$ |  | Valore predefinito |
| Profondità dell’edificio perpendicolarmente al colmo | $d$ | $15$ | m | Valore predefinito |
| Altezza dell’edificio fino al punto più alto | $h$ | $10$ | m | Valore predefinito |
| Coefficiente di riduzione, raro | $\psi_0$ | $0.9$ |  | calcolato |
| Coefficiente di riduzione, frequente | $\psi_1$ | $0.58$ |  | calcolato |
| Coefficiente di riduzione, quasi permanente | $\psi_2$ | $0$ |  | calcolato |
| Carico da neve: Tetto, lato sinistro | $q_{k,1}$ | $1.26$ | kN/m² | calcolato |
| Carico da neve: Tetto, lato destro | $q_{k,2}$ | $0.63$ | kN/m² | calcolato |
| Carico da neve su terreno orizzontale | $s_k$ | $1.58$ | kN/m² | calcolato |
| Forza del vento perpendicolare al colmo | $Q_{k,1}$ | $194.9$ | kN | calcolato |
| Forza del vento lungo il colmo | $Q_{k,2}$ | $83.7$ | kN | calcolato |
| Forza verticale del vento | $Q_{k,3}$ | $-174.6$ | kN | calcolato |
| Pressione dinamica nel punto più alto | $q_p$ | $0.9$ | kN/m² | calcolato |
| Larghezza della fondazione | $B$ | $2$ | m | Valore predefinito |
| Lunghezza della fondazione | $L$ | $2.5$ | m | Valore predefinito |
| Valore M\_E di Strato 1, primo carico | $M_{E,1}$ | $60$ | MN/m² | calcolato |
| Valore M\_E di Strato 2, primo carico | $M_{E,2}$ | $15$ | MN/m² | calcolato |
| Valore M\_E di Strato 3, primo carico | $M_{E,3}$ | $100$ | MN/m² | calcolato |
| Valore M\_E di Strato 1, ricarico | $M'_{E,1}$ | $180$ | MN/m² | calcolato |
| Valore M\_E di Strato 2, ricarico | $M'_{E,2}$ | $45$ | MN/m² | calcolato |
| Valore M\_E di Strato 3, ricarico | $M'_{E,3}$ | $250$ | MN/m² | calcolato |
| Spessore di Strato 1 | $d_{1}$ | $2$ | m | Valore predefinito |
| Spessore di Strato 2 | $d_{2}$ | $3$ | m | Valore predefinito |
| Spessore di Strato 3 | $d_{3}$ | $4$ | m | Valore predefinito |
| Spessore massimo di uno strato parziale | $\Delta z_{max}$ | $0.5$ | m | Valore predefinito |
| Grado di conformità del cedimento | $\alpha_{eff,s}$ | $2.54$ |  | calcolato |
| Pressione da primo carico | $q_E$ | $196$ | kN/m² | Valore predefinito |
| Pressione da ricarico | $q_W$ | $24$ | kN/m² | Valore predefinito |
| Cedimento ammissibile, da stabilire per ogni opera | $s_{zul}$ | $25$ | mm | Valore predefinito |
| Larghezza della fondazione | $B$ | $3.1$ | m | Valore predefinito |
| Valore M\_E di Strato 1, primo carico | $M_{E,1}$ | $100$ | MN/m² | calcolato |
| Valore M\_E di Strato 1, ricarico | $M'_{E,1}$ | $250$ | MN/m² | calcolato |
| Spessore di Strato 1 | $d_{1}$ | $5.4$ | m | Valore predefinito |
| Spessore massimo di uno strato parziale | $\Delta z_{max}$ | $0.5$ | m | Valore predefinito |
| Grado di conformità del cedimento | $\alpha_{eff,s}$ | $8.56$ |  | calcolato |
| Pressione da primo carico | $q_E$ | $58.1$ | kN/m² | Valore predefinito |
| Pressione da ricarico | $q_W$ | $21.6$ | kN/m² | Valore predefinito |
| Cedimento ammissibile, da stabilire per ogni opera | $s_{zul}$ | $20$ | mm | Valore predefinito |
| Larghezza della fondazione | $B$ | $2$ | m | Valore predefinito |
| Valore M\_E di Strato 1, primo carico | $M_{E,1}$ | $100$ | MN/m² | calcolato |
| Valore M\_E di Strato 1, ricarico | $M'_{E,1}$ | $250$ | MN/m² | calcolato |
| Spessore di Strato 1 | $d_{1}$ | $5.4$ | m | Valore predefinito |
| Spessore massimo di uno strato parziale | $\Delta z_{max}$ | $0.5$ | m | Valore predefinito |
| Grado di conformità del cedimento | $\alpha_{eff,s}$ | $20.41$ |  | calcolato |
| Pressione da primo carico | $q_E$ | $31.7$ | kN/m² | Valore predefinito |
| Pressione da ricarico | $q_W$ | $21.6$ | kN/m² | Valore predefinito |
| Cedimento ammissibile, da stabilire per ogni opera | $s_{zul}$ | $20$ | mm | Valore predefinito |
| Diametro massimo dell’aggregato | $D_{max}$ | $32$ | mm | Valore predefinito |
| Altezza del muro dal piano di posa della fondazione alla sommità | $H$ | $4$ | m | Valore predefinito |
| Forza orizzontale permanente in testa al muro | $H_G$ | $0$ | kN/m | Valore predefinito |
| Forza orizzontale variabile in testa al muro | $H_Q$ | $0$ | kN/m | Valore predefinito |
| Modulo di compressibilità del terreno di fondazione | $M_E$ | $100$ | MN/m² | calcolato |
| Momento permanente in testa al muro | $M_G$ | $0$ | kNm/m | Valore predefinito |
| Momento variabile in testa al muro | $M_Q$ | $0$ | kNm/m | Valore predefinito |
| Sforzo normale permanente in testa al muro | $N_G$ | $0$ | kN/m | Valore predefinito |
| Sforzo normale variabile in testa al muro | $N_Q$ | $0$ | kN/m | Valore predefinito |
| Inclinazione del terreno dietro il muro | $\beta$ | $0$ | ° | Valore predefinito |
| Copriferro della parete, davanti e dietro | $c_W$ | $40$ | mm | Valore predefinito |
| Coesione di Strato 1, caratteristica | $c'_{k,1}$ | $0$ | kPa | calcolato |
| Coesione di Strato 2, caratteristica | $c'_{k,2}$ | $5$ | kPa | calcolato |
| Copriferro della soletta di base in alto | $c_o$ | $40$ | mm | Valore predefinito |
| Copriferro della soletta di base in basso | $c_u$ | $50$ | mm | Valore predefinito |
| Spessore di Strato 1 | $d_{1}$ | $3.4$ | m | Valore predefinito |
| Spessore di Strato 2 | $d_{2}$ | $6$ | m | Valore predefinito |
| Spessore della parete in alto | $d_o$ | $0.3$ | m | Valore predefinito |
| Spessore della parete in basso, alla soletta di base | $d_u$ | $0.3$ | m | Valore predefinito |
| Accelerazione di gravità | $g$ | $10$ | m/s² | Valore predefinito |
| Carico volumico di Strato 1 sopra l’acqua sotterranea | $\gamma_{1}$ | $21$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sopra l’acqua sotterranea | $\gamma_{2}$ | $22$ | kN/m³ | calcolato |
| Coefficiente di carico della spinta delle terre dovuta al terreno sciolto e al sovraccarico | $\gamma_{G,Q}$ | $1.35$ |  | Valore predefinito |
| Coefficiente di carico del peso, favorevole, per la rottura del terreno di fondazione e lo scorrimento | $\gamma_{G,inf}$ | $1$ |  | Valore predefinito |
| Coefficiente di carico del peso, favorevole, per il ribaltamento | $\gamma_{G,inf,1}$ | $0.9$ |  | Valore predefinito |
| Coefficiente di carico del peso, sfavorevole | $\gamma_{G,sup}$ | $1.35$ |  | Valore predefinito |
| Coefficiente di carico dei carichi variabili diversi dalla spinta delle terre | $\gamma_Q$ | $1.5$ |  | Valore predefinito |
| Carico volumico di Strato 1 sotto l’acqua sotterranea | $\gamma_{g,1}$ | $22$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sotto l’acqua sotterranea | $\gamma_{g,2}$ | $23$ | kN/m³ | calcolato |
| Spessore della soletta di base | $h_F$ | $0.4$ | m | Valore predefinito |
| Lunghezza della soletta di base dietro la parete | $l_H$ | $2.1$ | m | Valore predefinito |
| Lunghezza della soletta di base davanti alla parete | $l_V$ | $0.7$ | m | Valore predefinito |
| Quota della spinta delle terre a riposo nella spinta delle terre attiva maggiorata | $\mu$ | $0.5$ |  | Valore predefinito |
| Grado di conformità Flessione – soletta di base dietro | $\alpha_{M,\text{Fussplatte hinten}}$ | $2.23$ |  | calcolato |
| Grado di conformità Flessione – soletta di base davanti | $\alpha_{M,\text{Fussplatte vorn}}$ | $5.15$ |  | calcolato |
| Grado di conformità Flessione – parete | $\alpha_{M,\text{Wand}}$ | $1.44$ |  | calcolato |
| Grado di conformità Altezza della zona compressa – soletta di base dietro | $\alpha_{x/d,\text{Fussplatte hinten}}$ | $2.83$ |  | calcolato |
| Grado di conformità Altezza della zona compressa – soletta di base davanti | $\alpha_{x/d,\text{Fussplatte vorn}}$ | $4.58$ |  | calcolato |
| Grado di conformità Altezza della zona compressa – parete | $\alpha_{x/d,\text{Wand}}$ | $2.03$ |  | calcolato |
| Grado di conformità Risultante nel nocciolo centrale d’inerzia | $\alpha_{eff,KW}$ | $1.74$ |  | calcolato |
| Grado di conformità Ribaltamento | $\alpha_{eff,KF}$ | $2.66$ |  | calcolato |
| Grado di conformità Armatura minima contro la fessurazione – soletta di base, longitudinale | $\alpha_{MB,\text{Fussplatte längs}}$ | $1.06$ |  | calcolato |
| Grado di conformità Armatura minima contro la fessurazione – soletta di base in alto | $\alpha_{MB,\text{Fussplatte oben}}$ | $1.75$ |  | calcolato |
| Grado di conformità Armatura minima contro la fessurazione – soletta di base in basso | $\alpha_{MB,\text{Fussplatte unten}}$ | $1.06$ |  | calcolato |
| Grado di conformità Armatura minima contro la fessurazione – faccia posteriore della parete | $\alpha_{MB,\text{Wand hinten}}$ | $2.24$ |  | calcolato |
| Grado di conformità Armatura minima contro la fessurazione – parete, longitudinale | $\alpha_{MB,\text{Wand längs}}$ | $1.36$ |  | calcolato |
| Grado di conformità Armatura minima contro la fessurazione – faccia anteriore della parete | $\alpha_{MB,\text{Wand vorn}}$ | $1.36$ |  | calcolato |
| Grado di conformità Forza di taglio – soletta di base dietro | $\alpha_{V,\text{Fussplatte hinten}}$ | $3.53$ |  | calcolato |
| Grado di conformità Forza di taglio – soletta di base davanti | $\alpha_{V,\text{Fussplatte vorn}}$ | $5.54$ |  | calcolato |
| Grado di conformità Forza di taglio – parete | $\alpha_{V,\text{Wand}}$ | $2.31$ |  | calcolato |
| Grado di conformità Rottura fragile – soletta di base dietro | $\alpha_{SV,\text{Fussplatte hinten}}$ | $3.38$ |  | calcolato |
| Grado di conformità Rottura fragile – soletta di base davanti | $\alpha_{SV,\text{Fussplatte vorn}}$ | $2.04$ |  | calcolato |
| Grado di conformità Rottura fragile – parete | $\alpha_{SV,\text{Wand}}$ | $4.14$ |  | calcolato |
| Angolo di attrito interno di Strato 1, caratteristico | $\varphi'_{k,1}$ | $32$ | ° | calcolato |
| Angolo di attrito interno di Strato 2, caratteristico | $\varphi'_{k,2}$ | $36$ | ° | calcolato |
| Diametro delle barre longitudinali | $\varnothing_l$ | $14$ | mm | Valore predefinito |
| Diametro dell’armatura nella soletta di base in alto | $\varnothing_{F,o}$ | $18$ | mm | Valore predefinito |
| Diametro dell’armatura nella soletta di base in basso | $\varnothing_{F,u}$ | $14$ | mm | Valore predefinito |
| Diametro dell’armatura della parete, dietro | $\varnothing_{W,h}$ | $18$ | mm | Valore predefinito |
| Diametro dell’armatura della parete, davanti | $\varnothing_{W,v}$ | $14$ | mm | Valore predefinito |
| Quota dei carichi variabili in esercizio | $\psi$ | $1$ |  | Valore predefinito |
| Sovraccarico permanente sul terreno | $q_G$ | $0$ | kN/m² | Valore predefinito |
| Sovraccarico variabile sul terreno | $q_Q$ | $10$ | kN/m² | Valore predefinito |
| Interasse delle barre longitudinali | $s_l$ | $150$ | mm | Valore predefinito |
| Interasse dell’armatura nella soletta di base in alto | $s_{F,o}$ | $150$ | mm | Valore predefinito |
| Interasse dell’armatura nella soletta di base in basso | $s_{F,u}$ | $150$ | mm | Valore predefinito |
| Interasse dell’armatura della parete, dietro | $s_{W,h}$ | $150$ | mm | Valore predefinito |
| Interasse dell’armatura della parete, davanti | $s_{W,v}$ | $150$ | mm | Valore predefinito |
| Profondità del piano di posa della fondazione sotto il terreno davanti | $t$ | $1$ | m | Valore predefinito |
| Altezza del muro dal piano di posa della fondazione alla sommità | $H$ | $3$ | m | Valore predefinito |
| Forza orizzontale permanente in testa al muro | $H_G$ | $0$ | kN/m | Valore predefinito |
| Forza orizzontale variabile in testa al muro | $H_Q$ | $0$ | kN/m | Valore predefinito |
| Momento permanente in testa al muro | $M_G$ | $0$ | kNm/m | Valore predefinito |
| Momento variabile in testa al muro | $M_Q$ | $0$ | kNm/m | Valore predefinito |
| Sforzo normale permanente in testa al muro | $N_G$ | $0$ | kN/m | Valore predefinito |
| Sforzo normale variabile in testa al muro | $N_Q$ | $0$ | kN/m | Valore predefinito |
| Sporgenza della faccia posteriore verso il basso | $a_H$ | $0.4$ | m | Valore predefinito |
| Sporgenza della faccia anteriore verso il basso | $a_V$ | $1.1$ | m | Valore predefinito |
| Inclinazione del terreno dietro il muro | $\beta$ | $0$ | ° | Valore predefinito |
| Coesione di Strato 1, caratteristica | $c'_{k,1}$ | $0$ | kPa | calcolato |
| Coesione di Strato 2, caratteristica | $c'_{k,2}$ | $5$ | kPa | calcolato |
| Spessore di Strato 1 | $d_{1}$ | $2.4$ | m | Valore predefinito |
| Spessore di Strato 2 | $d_{2}$ | $6$ | m | Valore predefinito |
| Larghezza del muro in alto | $d_o$ | $0.5$ | m | Valore predefinito |
| Accelerazione di gravità | $g$ | $10$ | m/s² | Valore predefinito |
| Carico volumico di Strato 1 sopra l’acqua sotterranea | $\gamma_{1}$ | $21$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sopra l’acqua sotterranea | $\gamma_{2}$ | $22$ | kN/m³ | calcolato |
| Coefficiente di carico della spinta delle terre dovuta al terreno sciolto e al sovraccarico | $\gamma_{G,Q}$ | $1.35$ |  | Valore predefinito |
| Coefficiente di carico del peso, favorevole, per la rottura del terreno di fondazione e lo scorrimento | $\gamma_{G,inf}$ | $1$ |  | Valore predefinito |
| Coefficiente di carico del peso, favorevole, per il ribaltamento | $\gamma_{G,inf,1}$ | $0.9$ |  | Valore predefinito |
| Coefficiente di carico del peso, sfavorevole | $\gamma_{G,sup}$ | $1.35$ |  | Valore predefinito |
| Coefficiente di carico dei carichi variabili diversi dalla spinta delle terre | $\gamma_Q$ | $1.5$ |  | Valore predefinito |
| Carico volumico di Strato 1 sotto l’acqua sotterranea | $\gamma_{g,1}$ | $22$ | kN/m³ | calcolato |
| Carico volumico di Strato 2 sotto l’acqua sotterranea | $\gamma_{g,2}$ | $23$ | kN/m³ | calcolato |
| Quota della spinta delle terre a riposo nella spinta delle terre attiva maggiorata | $\mu$ | $0.5$ |  | Valore predefinito |
| Grado di conformità Taglio nel muro | $\alpha_{eff,V}$ | $6.96$ |  | calcolato |
| Grado di conformità Compressione eccentrica nel muro | $\alpha_{eff,M-N}$ | $2.38$ |  | calcolato |
| Grado di conformità Risultante nel nocciolo centrale d’inerzia | $\alpha_{eff,KW}$ | $1.11$ |  | calcolato |
| Grado di conformità Ribaltamento | $\alpha_{eff,KF}$ | $2.95$ |  | calcolato |
| Grado di conformità Giunto aperto nel muro | $\alpha_{eff,KL}$ | $2.22$ |  | calcolato |
| Angolo di attrito interno di Strato 1, caratteristico | $\varphi'_{k,1}$ | $32$ | ° | calcolato |
| Angolo di attrito interno di Strato 2, caratteristico | $\varphi'_{k,2}$ | $36$ | ° | calcolato |
| Quota dei carichi variabili in esercizio | $\psi$ | $1$ |  | Valore predefinito |
| Sovraccarico permanente sul terreno | $q_G$ | $0$ | kN/m² | Valore predefinito |
| Sovraccarico variabile sul terreno | $q_Q$ | $10$ | kN/m² | Valore predefinito |
| Profondità del piano di posa della fondazione sotto il terreno davanti | $t$ | $1$ | m | Valore predefinito |
