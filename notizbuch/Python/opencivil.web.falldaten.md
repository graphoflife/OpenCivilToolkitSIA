---
erzeugt: 8247a8e4d0c3
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/falldaten.py
> Lastfälle und Kombinationen, wie die Fenster beider sie zeigen.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/falldaten.py)

## VERANTWORTUNG

Was die Seite an einem Lastfall, einer Kombination und einem Diagramm wählen
lässt ([[opencivil.web.falldaten#katalog|katalog]]), und was sich an einem Bauteil selbst bildete
([[opencivil.web.falldaten#automatik|automatik]]): je Lastfall seine Beiwerte und je Kombination ihr Name,
wofür sie gilt und ihre Beiwerte. Die Seite rechnet davon nichts, sie zeigt
es nur; gespeichert ist es nirgends.

## Inhalt

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Stellungen der Schalter: Einwirkung und Kategorie am Lastfall, Art an der Kombination.

### automatik

```python
def automatik(gebildet: Optional[Gebildet], arten: Mapping[Grenzzustand, Wahl]) -> Optional[Dict[str, Any]]
```

`None`, wo alle Kombinationen von Hand sind. Sonst `grund`, warum
sich keine bilden – leer, wo nichts fehlt –, `lastfaelle` je Kennung
`{text, gebaeude}`: ihre Beiwerte und das Gebäude, von dem die Höhe des
Schnees kommt; und `kombinationen`, je ``{kennung, name, art, gruppe,
faktoren}` -- `art`, wie dieses Bauteil sie nennt, `gruppe``, unter
welchem Titel sie steht.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.nutzlast]]
- [[opencivil.stabwerk.umhuellende]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
