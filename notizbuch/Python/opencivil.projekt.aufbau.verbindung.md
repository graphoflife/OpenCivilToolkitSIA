---
erzeugt: 1d8bc7958795
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/verbindung.py
> eine Verbindung wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/verbindung.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.verbindung#VerbindungEintrag|VerbindungEintrag]] die
Verbindung des Kerns, je nach ihrer Art
([[opencivil.verbindungen.arten#Verbindungsart|klasse]]), mit ihren Nachweisen je
Kombination ([[opencivil.projekt.aufbau.verbindung#bauen|bauen]]). Passen die Masse nicht zusammen – ein Blech
höher als der Steg, ein Abstand unter dem kleinsten –, rechnet sie nicht,
rot, mit den Sätzen des Kerns.

Ein Stahlknoten fasst andere Verbindungen des Projekts zusammen: seine Teile und
Kombinationen kommen aus ihnen ([[opencivil.projekt.aufbau.stahlknoten|.stahlknoten]]).

Neben den Kombinationen von Hand stehen die aus einem Balkensystem
([[opencivil.projekt.aufbau.von_stabenden|.von_stabenden]]) oder, an einem Stützenfuss, die aus dem Stahlknoten über ihm
([[opencivil.projekt.aufbau.vom_knoten|.vom_knoten]]); ihre Herleitung steht vor den Nachweisen, und jeder
Nachweis zeigt von ihnen die massgebende.

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: VerbindungEintrag, aufbau: Aufbau) -> Bauteil
```

Die Verbindung des Kerns und ihre Nachweise – siehe Dateikopf.


## Konstanten

- `FELDER = tuple((f'verbindung_{k.FELD}' for k in (am_blech.Abscheren, am_formte…` – Die Felder der Nachweise aller Arten, in der Folge der Herleitung: zuerst die Verbindungsmittel, dann das Holz, das Rohr, dann der Stahl, der Stoss, der Rahmenknoten, der Stützenfuss, der Träger auf Beton, die Ankerplatte, die Fuge im Beton, die Konsole, das ausgeklinkte Auflager, der Köcher die Stütze an einem Knoten mit mehreren Anschlüssen und der freie Knoten.
- `STOFFE = {'stahl_traeger': ('traeger', T('Stahl des Trägers')), 'stahl_tragend…` – Je Materialfeld des Eintrags die Rolle des Stoffs im Kern und wie ihn die Maske nennt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.aufbau.vom_knoten]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.nachweise_auflager]]
- [[opencivil.verbindungen.nachweise_ausklinkung]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_einspannung]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.verbindungen.nachweise_fuss]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_holzfuss]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.nachweise_knotenblech]]
- [[opencivil.verbindungen.nachweise_koecher]]
- [[opencivil.verbindungen.nachweise_rohr]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.nachweise_stoss]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
