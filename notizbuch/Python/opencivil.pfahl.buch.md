---
erzeugt: 54f0230a9984
art: modul
tags: [modul]
---
> [!abstract] opencivil/pfahl/buch.py
> die Zahlen des Buches zum Einzelpfahl.
> Paket [[opencivil.pfahl]] · [Quelltext](../../opencivil/pfahl/buch.py)

## VERANTWORTUNG

Was Lang, Huder, Amann und Puzrin für Pfähle als Bild oder Beiwert geben,
als Zahlen: der Form- und Tiefenfaktor X am Pfahlfuss (Bild 12.4), der
Tragfähigkeitsfaktor N_c undrainiert (Bild 12.5), der Anteil von φ und c beim
örtlichen Abscheren (Kap. 9.2.7), der Ruhedruckbeiwert (Kap. 2.7), die
Federn nach Cassan am Mantel und am Fuss (Kap. 12.8) und die wirksame
Breite vor einer schmalen Druckfläche (Kap. 10.8). Die Bilder sind
abgelesen, nicht nachgerechnet: auf etwa ±0.02 genau.


## AUSSERHALB DER BILDER

Bild 12.4 reicht von h/D = 2.5 bis 30 und von φ' = 15° bis 40°, Bild 12.5 bis
L/D = 12. Ausserhalb gilt der Wert am Rand des Bildes – nach Vorgabe, nicht
nachgeschlagen; [[opencivil.pfahl.buch#ausserhalb|ausserhalb]] sagt, wo das greift. Bild 12.5 endet bei
N_c = 9: höchstens so viel, sagt der Text dazu.


## QUELLE

Lang, H.-J., Huder, J., Amann, P., Puzrin, A. M.: Bodenmechanik und
Grundbau. 8. Aufl., Springer, Berlin 2007.


## EINHEITEN

Winkel in Grad, Verhältnisse ohne Einheit.

## Inhalt

### _stelle

```python
def _stelle(achse: Sequence[float], wert: float) -> Tuple[int, float]
```

Der Abschnitt der Achse und der Anteil darin; am Rand festgehalten.

### faktor_x

```python
def faktor_x(phi_grad: float, h_durch_d: float) -> float
```

X aus Bild 12.4, zwischen den Kurven und Stützstellen linear.

### faktor_n_c_undrainiert

```python
def faktor_n_c_undrainiert(l_durch_d: float) -> float
```

N_c aus Bild 12.5.

### ruhedruckbeiwert

```python
def ruhedruckbeiwert(phi: float) -> float
```

K_0 ≈ 1 − sin φ (Kap. 2.7) – `phi` in rad.

### ausserhalb

```python
def ausserhalb(phi_grad: float, h_durch_d: float) -> List[str]
```

Wo X die Grenzen von Bild 12.4 verlässt, je als Satz für eine Warnung.
Unter den Grenzen ist der Wert am Rand zu gross, über ihnen zu klein.


## Konstanten

- `KAP_RUHEDRUCK = normstelle('Kap. 2.7')`
- `KAP_LASTTRANSPORT = normstelle('Kap. 12.4, Bild 12.3')`
- `KAP_SPITZE = normstelle('Kap. 12.5, Bild 12.4')`
- `KAP_SPITZE_UNDRAINIERT = normstelle('Kap. 12.5, Bild 12.5')`
- `KAP_MANTEL = normstelle('Kap. 12.5')`
- `KAP_ABSCHEREN = normstelle('Kap. 9.2.7, 12.5')`
- `KAP_FEDERN = normstelle('Kap. 12.8, Bild 12.9')`
- `KAP_QUER = normstelle('Kap. 12.10, Bild 12.14')`
- `KAP_ERDDRUCK = normstelle('Kap. 9.3.5')`
- `KAP_ERDDRUCK_UNDRAINIERT = normstelle('Kap. 9.3.6')`
- `KAP_SCHMAL = normstelle('Kap. 10.8')`
- `X_H_D = (2.5, 3.0, 4.0, 5.0, 7.5, 10.0, 12.5, 15.0, 20.0, 25.0, 30.0)`
- `X_PHI = (15.0, 25.0, 30.0, 32.5, 35.0, 37.5, 40.0)`
- `X_WERTE = ((1.6, 1.63, 1.68, 1.73, 1.8, 1.83, 1.84, 1.85, 1.87, 1.89, 1.91), (1…`
- `NC_L_D = (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0, 12…`
- `NC_WERTE = (6.2, 6.6, 7.0, 7.3, 7.6, 7.8, 8.1, 8.35, 8.55, 8.7, 8.8, 8.9, 9.0, 9…`
- `ABSCHEREN = tragfaehigkeit.ABSCHEREN` – Auf diesen Teil sinken φ und c, wenn der Boden am Fuss nur örtlich abschert – derselbe wie unter einem Fundament, darum dort ([[opencivil.geotechnik.tragfaehigkeit]]).
- `CASSAN_MANTEL = 0.42` – Die Feder am Mantel, B ≈ 0.42 · E: Schubspannung je Setzung, in kN/m³ bei E in kN/m².
- `CASSAN_FUSS = 4.5` – Die Feder am Fuss, R ≈ 4.5 · E: Spannung mal D je Setzung, σ_F = R · s / D.
- `BREITE_SCHMAL = 3.0` – Der Erdwiderstand vor einem schmalen Körper wirkt auf einer breiteren Fläche als dieser – grob genähert auf der dreifachen Breite.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.geotechnik.tragfaehigkeit]]

## Gebraucht von

- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.hilfe]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.quer]]
- [[opencivil.pfahl.steifigkeit]]
