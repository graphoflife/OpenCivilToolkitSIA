---
erzeugt: 639244e79c99
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/zeichnung.py
> was die Zeichnungen in der Ebene gleich lesen.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/zeichnung.py)

## VERANTWORTUNG

Decke, Mauerwerk, Fachwerkmodell und Boeschung lesen ihre Zeichnung gleich
([[opencivil.projekt.aufbau.zeichnung#verortet|verortet]]): je Teil die Lagen der Knoten, auf die es zeigt, in der
Form seiner Art (`TEILE`, [[opencivil.projekt.netz#Teilart|Teilart]]). Ein
Teil, das auf einen Knoten zeigt, den es nicht gibt, fehlt im Modell; zwei
Teile der Zeichnung mit derselben Kennung halten das Bauteil an, auch in
verschiedenen Listen. Beides sagt eine Meldung. Bis 2026-12-11 stand das in
jeder der vier Apps, die Meldung woertlich gleich, die Liste der
Mehrzahlwoerter je App von Hand.

## Inhalt

### verortet

```python
def verortet(eintrag: ZeichnungInDerEbene) -> Tuple[Verortet, List[Meldung]]
```

Je gezeichnete Liste ihre Teile mit den Lagen ihrer Knoten – ohne die,
die auf einen Knoten zeigen, den es nicht gibt. Dazu die Meldungen:
zuerst doppelte Kennungen, dann jeder Verweis ins Leere.


## Konstanten

- `Punkt = Tuple[float, float]` – Ein Punkt der Zeichnung, `(x, y)` in m.
- `Verortet = Dict[str, List[Tuple[Any, Tuple[Punkt, ...]]]]` – Je Liste ihre Teile, jedes mit den Lagen seiner Knoten, der Reihe nach.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.netz]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.fachwerkmodell]]
- [[opencivil.projekt.aufbau.mauerwerk]]
