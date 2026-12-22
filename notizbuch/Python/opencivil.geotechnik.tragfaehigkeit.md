---
erzeugt: ef3a003c5fef
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/tragfaehigkeit.py
> die Tragfähigkeitsfaktoren N_q und N_c, das Abscheren.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/tragfaehigkeit.py)

## VERANTWORTUNG

N_q und N_c für einen Reibungswinkel phi, nach Kap. 9.2.6 in Lang, Huder,
Amann, Puzrin: Bodenmechanik und Grundbau, 8. Aufl. 2007:

```
N_q = e^(pi tan phi) · tan²(45° + phi/2)
N_c = (N_q - 1) / tan phi
```

Dazu, wie der Boden bricht ([[opencivil.geotechnik.tragfaehigkeit#Abscheren|Abscheren]], Kap. 9.2.7): allgemein, mit
dem ganzen Gleitkörper, oder örtlich – dann zählen φ'_k und c'_k nur zu
2/3 ([[opencivil.geotechnik.tragfaehigkeit#Konstanten|ABSCHEREN]]), wie Terzaghi es empfahl. Der Teil gilt für den
Winkel selbst, nicht für seinen Tangens: so rechnet das Buch im Beispiel
17.14, 36° werden 24°.

Unter einem Fundament ([[opencivil.geotechnik.grundbruch|grundbruch]]) und am Fuss
eines Pfahls ([[opencivil.pfahl.aussen|aussen]]) dieselben Formeln und dieselbe
Wahl – darum in einem Modul, das keinem der beiden gehört. Bis 2026-12-18
standen Wahl und Teil beim Pfahl.


## EINHEITEN

SI-Basis; der Winkel in rad.

## Inhalt

### Abscheren

```python
class Abscheren(Wahl)
```

Wie der Boden bricht, wo er drainiert trägt – unter einem Fundament
oder am Fuss eines Pfahls (Dateikopf). Örtlich bricht er schon an der
Kante, bevor sich der Gleitkörper bis zur Oberfläche ausbildet: in
weichen Tonen und locker gelagerten Böden, neben einem Graben, am Fuss
eines Pfahls, wo der volle Spitzendruck erst bei grossen Setzungen
käme (Kap. 9.2.7, 12.5).

- `OERTLICH = ('oertlich', T('örtlich'), T("Örtliches Abscheren: 2/3 von φ'_k und c…`
- `ALLGEMEIN = ('allgemein', T('allgemein'), T("Allgemeines Abscheren: φ'_k und c'_k…`

### tragfaehigkeitsfaktoren

```python
def tragfaehigkeitsfaktoren(p: Protokoll, werte: Zwischenwerte, phi: Wert) -> Tuple[Wert, Wert]
```

N_q und N_c für den Reibungswinkel `phi` (Kap. 9.2.6), in die
Herleitung geschrieben – unter einem Fundament und am Fuss eines Pfahls
dieselben Formeln ([[opencivil.pfahl.aussen]]). `phi` grösser als null.


## Konstanten

- `KAP_FAKTOREN = 'Kap. 9.2.6'` – Die Tragfähigkeitsfaktoren im Buch.
- `KAP_ABSCHEREN = 'Kap. 9.2.7'` – Allgemeines und örtliches Abscheren im Buch.
- `ABSCHEREN = 2.0 / 3.0` – Örtliches Abscheren: φ'_k und c'_k zählen nur zu diesem Teil (Kap. 9.2.7).
- `HOECHSTENS = math.radians(89.0)` – Darüber wüchse N_q über jede Zahl: e^(π·tan φ).

## Braucht

- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.buch]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.stuetzmauer]]

## Formeln aus diesem Modul

- [[Tragfähigkeitsfaktor N_c]] · `tragfaehigkeitsfaktoren`
- [[Tragfähigkeitsfaktor N_q]] · `tragfaehigkeitsfaktoren`
