---
erzeugt: e07b668d4a15
art: modul
tags: [modul]
---
> [!abstract] opencivil/erddruck/hilfe.py
> was hinter dem Fragezeichen eines Erddrucks steht.
> Paket [[opencivil.erddruck]] · [Quelltext](../../opencivil/erddruck/hilfe.py)

## VERANTWORTUNG

Die Hilfe je Kapitel der Maske eines Erddrucks – Wand, Gelände und
Auflast, Schichten, Grundwasser, Erddruck, Bemessung –, je mit ihren
Zeilen und, wo es eine gibt, der Formel. Die Seite zeigt sie nur
(web/js/erddruck.js, `katalog.erddruck.hilfe`), wie beim Pfahl.


## EINE STELLE

Jede Zahl darin ist die Konstante, mit der der Kern rechnet, jeder Verweis
der aus [[opencivil.geotechnik.erddruck]] oder
[[opencivil.erddruck.wand]].

## Konstanten

- `HILFE = {'wand': {'zeilen': [['H', T('lotrecht vom Kopf bis zum Fuss; gerechn…` – Was ein Kapitel zeigt: `zeilen` je Zeichen und Satz, dazu `formel`.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.erddruck.wand]]
- [[opencivil.geotechnik.erddruck]]

## Gebraucht von

- [[opencivil.web.erddruckdaten]]
