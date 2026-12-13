---
erzeugt: 080cdc5dae21
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/boden.py
> womit ein Boden traegt, wie die Oberflaeche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/boden.py)

## VERANTWORTUNG

Die Festigkeit eines Bodens als Felder eines Eintrags ([[opencivil.projekt.boden#Festigkeitswerte|Festigkeitswerte]]):
das Verhalten und je nachdem phi'_k und c'_k oder s_u,k – geerbt von der
Schicht eines Pfahls, vom Boden unter einem Fundament und vom Boden einer
Boeschung. Bis 2026-12-11 standen die vier Felder dreimal da, mit drei
Beschriftungen: «φ'_k», «φ_k» und «Reibungswinkel φ'_k», «c'_k» und
«Kohäsion c». Die Raumlast bleibt bei jeder App: ihre Vorgabe und was sie
unter dem Wasser bedeutet, sind verschieden.

## Inhalt

### Festigkeitswerte

```python
@dataclass(kw_only=True)
class Festigkeitswerte(Beschreibung)
```

Womit der Boden traegt ([[opencivil.geotechnik.verhalten#Verhalten|Verhalten]]):
drainiert mit phi'_k und c'_k, undrainiert mit s_u,k – die Felder des
anderen Verhaltens stehen da und gehen nicht ein. Was einem Boden
fehlt, damit er traegt, sagt
[[opencivil.geotechnik.verhalten#fehlende_festigkeit|fehlende_festigkeit]]. Nur mit
Namen anzugeben: sonst kaemen sie den Feldern der Erben in die Quere.

- `verhalten: Verhalten = Verhalten.DRAINIERT`
- `phi_k: float = bereich(30.0, heisst=T("Reibungswinkel φ'_k"), einheit=GRAD, ab=0.0, …` – Der effektive Reibungswinkel, charakteristisch, in Grad – drainiert.
- `c_k: float = bereich(0.0, heisst=T("Kohäsion c'_k"), einheit=KPA, ab=0.0, zeichen=…` – Die effektive Kohaesion, charakteristisch, in kPa – drainiert.
- `s_u: float = bereich(50.0, heisst=T('Scherfestigkeit s_u,k'), einheit=KPA, ab=0.0,…` – Die undrainierte Scherfestigkeit, charakteristisch, in kPa – undrainiert.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]

## Gebraucht von

- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.pfahl]]
