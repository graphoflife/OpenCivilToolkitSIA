---
erzeugt: 0c0df2ef42fc
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/__init__.py
> je Art einer Verbindung ein Modul.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/arten/__init__.py)

Eine Art sagt, welche Zahlen sie hat (`VORGABEN`), wie aus ihnen ihre Form
wird, welche Bausteine die Nachweise bekommen und was in ihnen wirkt.
[[opencivil.verbindungen.arten#Konstanten|ARTEN]] gibt je [[opencivil.verbindungen.arten#Verbindungsart|Verbindungsart]] ihre Klasse.

Gewählt wird in zwei Schritten: was verbunden wird ([[opencivil.verbindungen.arten#Paarung|Paarung]]), und
wie. Gespeichert ist nur die Art; sie kennt ihre Paarung.

## Module

- [[opencivil.verbindungen.arten.ankerplatte]] – ein Blech an einer Ankerplatte im Beton.
- [[opencivil.verbindungen.arten.ankerplatte_bild]] – Schnitt und Ansicht einer Ankerplatte.
- [[opencivil.verbindungen.arten.auflage]] – woran ein Träger geschraubt ist, und ob dort Platz ist.
- [[opencivil.verbindungen.arten.aussenbleche]] – ein Holz zwischen zwei Blechen, mit Bolzen.
- [[opencivil.verbindungen.arten.balkenschuh]] – ein Nebenträger in einem Balkenschuh.
- [[opencivil.verbindungen.arten.betonauflager]] – das ausgeklinkte Ende eines Trägers aus Beton.
- [[opencivil.verbindungen.arten.betonauflager_bild]] – Ansicht und Schnitt eines ausgeklinkten Trägerendes.
- [[opencivil.verbindungen.arten.betonierfuge]] – eine Betonierfuge unter Schub, mit oder ohne Stäbe.
- [[opencivil.verbindungen.arten.bewehrungsanschluss]] – eine Wand auf ihrem Fundament, mit Anschlussbewehrung.
- [[opencivil.verbindungen.arten.blechform]] – das Knotenblech, an dem ein Stab sitzt.
- [[opencivil.verbindungen.arten.blechform_bild]] – das Knotenblech im Bild, mit seiner Naht und dem Gurt.
- [[opencivil.verbindungen.arten.druck]] – was Verbindungen teilen, in denen Holz auf Holz drückt.
- [[opencivil.verbindungen.arten.druck_bild]] – Ansicht und Schnitt, wo Holz auf Holz drückt.
- [[opencivil.verbindungen.arten.einspannung]] – eine Stahlstütze, im Beton eingespannt.
- [[opencivil.verbindungen.arten.einspannung_bild]] – Ansicht und Grundriss eines eingespannten Stützenfusses.
- [[opencivil.verbindungen.arten.fahnenblech]] – ein Träger an einem Fahnenblech.
- [[opencivil.verbindungen.arten.fahnenblech_bild]] – Ansicht und Schnitt eines Fahnenblechs.
- [[opencivil.verbindungen.arten.feuchte]] – eine Verbindung im Holz, die η_w und f_c,90,d braucht.
- [[opencivil.verbindungen.arten.formteil_bild]] – Formteile zwischen zwei Hölzern.
- [[opencivil.verbindungen.arten.freierknoten]] – ein Stahlknoten, den man selbst zusammensetzt.
- [[opencivil.verbindungen.arten.freierknoten_bild]] – Ansichten eines selbst zusammengesetzten Knotens.
- [[opencivil.verbindungen.arten.fuge]] – was Verbindungen teilen, in denen Beton an Beton betoniert ist.
- [[opencivil.verbindungen.arten.fuge_bild]] – Schnitt und Aufsicht einer Fuge zwischen zwei Betonen.
- [[opencivil.verbindungen.arten.gekreuzt]] – zwei Hölzer kreuzen sich, mit Bolzen verbunden.
- [[opencivil.verbindungen.arten.genagelt]] – was genagelte Verbindungen gemeinsam haben.
- [[opencivil.verbindungen.arten.gewinde_bild]] – schräge Schrauben zwischen zwei Trägern.
- [[opencivil.verbindungen.arten.holz_an_blech]] – ein Holz, das an Blechen hängt.
- [[opencivil.verbindungen.arten.holz_beton]] – was eine Holzstütze und eine Schwelle auf Beton teilen.
- [[opencivil.verbindungen.arten.holz_beton_bild]] – Ansicht und Grundriss eines Holzes auf Beton.
- [[opencivil.verbindungen.arten.holz_bild]] – Ansicht und Schnitt eines Holzes mit Stiften.
- [[opencivil.verbindungen.arten.holzauflager]] – ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze.
- [[opencivil.verbindungen.arten.holzende]] – was das Ende eines Holzes mit Stiften gemeinsam hat.
- [[opencivil.verbindungen.arten.holzstuetze]] – eine Stütze aus Holz auf Beton.
- [[opencivil.verbindungen.arten.knotenblech]] – ein Stab an einem Knotenblech.
- [[opencivil.verbindungen.arten.knotenblech_bild]] – Ansicht und Schnitt eines Stabs am Knotenblech.
- [[opencivil.verbindungen.arten.koecher]] – eine Stütze aus Beton, eingespannt in einem Köcher.
- [[opencivil.verbindungen.arten.koecher_bild]] – Schnitt und Grundriss einer Stütze im Köcher.
- [[opencivil.verbindungen.arten.konsole]] – eine kurze Konsole aus Beton an einer Stütze.
- [[opencivil.verbindungen.arten.konsole_bild]] – Ansicht und Grundriss einer Konsole aus Beton.
- [[opencivil.verbindungen.arten.kreuz_bild]] – Ansicht und Schnitt zweier gekreuzter Hölzer.
- [[opencivil.verbindungen.arten.laschenstoss]] – zwei Hölzer, mit Laschen aus Holz gestossen.
- [[opencivil.verbindungen.arten.lochblech]] – ein Holz zwischen zwei Lochblechen, genagelt.
- [[opencivil.verbindungen.arten.mit_bolzen]] – was die Verbindungen mit Bolzen im Holz teilen.
- [[opencivil.verbindungen.arten.nagelstoss]] – zwei Hölzer, mit genagelten Laschen gestossen.
- [[opencivil.verbindungen.arten.nebentraeger]] – ein Nebenträger, der stirnseitig an einem Hauptträger hängt.
- [[opencivil.verbindungen.arten.profilstoss]] – ein I-Profil, mit geschraubten Laschen gestossen.
- [[opencivil.verbindungen.arten.profilstoss_bild]] – Ansicht, Blick von oben und Schnitt eines Stosses mit Laschen.
- [[opencivil.verbindungen.arten.rahmenknoten]] – ein Träger, biegesteif an den Flansch einer Stütze geschweisst.
- [[opencivil.verbindungen.arten.rahmenknoten_bild]] – Ansicht und Schnitt eines geschweissten Rahmenknotens.
- [[opencivil.verbindungen.arten.rohr]] – ein geschlitztes Rohr an einem Knotenblech.
- [[opencivil.verbindungen.arten.rohr_bild]] – Ansicht und Schnitt eines geschlitzten Rohrs am Knotenblech.
- [[opencivil.verbindungen.arten.schlitzblech]] – ein Holz an Schlitzblechen mit Stabdübeln.
- [[opencivil.verbindungen.arten.schwelle]] – eine Stütze aus Holz steht auf einer Schwelle.
- [[opencivil.verbindungen.arten.schwellebeton]] – eine Schwelle aus Holz auf Beton.
- [[opencivil.verbindungen.arten.stahlauflager]] – ein Stahlträger liegt mit seinem Ende auf Beton.
- [[opencivil.verbindungen.arten.stahlauflager_bild]] – Ansicht und Grundriss eines Stahlträgers auf Beton.
- [[opencivil.verbindungen.arten.stahlknoten]] – mehrere Anschlüsse an einer Stütze aus Stahl.
- [[opencivil.verbindungen.arten.stahlknoten_bild]] – Ansichten eines Knotens mit mehreren Anschlüssen.
- [[opencivil.verbindungen.arten.stirnplatte]] – ein Träger mit einer kurzen Stirnplatte.
- [[opencivil.verbindungen.arten.stirnplatte_bild]] – Ansicht und Schnitt einer kurzen Stirnplatte.
- [[opencivil.verbindungen.arten.stuetzenfuss]] – eine Stahlstütze auf Beton.
- [[opencivil.verbindungen.arten.stuetzenfuss_bild]] – Ansicht und Grundriss eines Stützenfusses.
- [[opencivil.verbindungen.arten.stuetzenstoss]] – eine Stütze, mit geschraubten Laschen gestossen.
- [[opencivil.verbindungen.arten.traegerende]] – das Ende eines Trägers, voll oder ausgeklinkt.
- [[opencivil.verbindungen.arten.versatz]] – eine Strebe aus Holz drückt in einem Versatz auf einen Gurt.
- [[opencivil.verbindungen.arten.vollgewinde]] – ein Nebenträger, mit schrägen Schrauben am Hauptträger.
- [[opencivil.verbindungen.arten.winkelanschluss]] – der Winkelanschluss: ein Träger an ein oder zwei Winkeln.
- [[opencivil.verbindungen.arten.winkelanschluss_bild]] – Ansicht und Schnitt eines Winkelanschlusses.
- [[opencivil.verbindungen.arten.winkelverbinder]] – ein Holz auf einem anderen, mit Winkeln gehalten.

## Inhalt

### Paarung

```python
class Paarung(Wahl)
```

Was verbunden wird – jede hat mindestens eine Art.

- `STAHL_STAHL = ('stahl_stahl', T('Stahl–Stahl'), T('Zwei Stahlprofile'))`
- `STAHL_HOLZ = ('stahl_holz', T('Stahl–Holz'), T('Ein Holz an Blechen aus Stahl'))`
- `HOLZ_HOLZ = ('holz_holz', T('Holz–Holz'), T('Zwei Hölzer, ohne Bleche dazwischen'…`
- `STAHL_BETON = ('stahl_beton', T('Stahl–Beton'), T('Ein Bauteil aus Stahl auf oder a…`
- `HOLZ_BETON = ('holz_beton', T('Holz–Beton'), T('Ein Holz, das auf Beton steht oder…`
- `BETON_BETON = ('beton_beton', T('Beton–Beton'), T('Beton an Beton: Fugen, Anschlüss…`

#### Paarung.arten

```python
@property
def arten(self) -> 'List[Verbindungsart]'
```

### Verbindungsart

```python
class Verbindungsart(Wahl)
```

Womit verbunden wird.

- `FAHNENBLECH = ('fahnenblech', beschriftung(T('Fahnenblech')), T('Gelenkig: ein Blec…`
- `STIRNPLATTE = ('stirnplatte', beschriftung(T('Kurze Stirnplatte')), T('Gelenkig: ei…`
- `WINKELANSCHLUSS = ('winkelanschluss', beschriftung(T('Winkelanschluss')), T('Gelenkig: …`
- `KNOTENBLECH = ('knotenblech', beschriftung(T('Stab an Knotenblech')), T('Ein Winkel…`
- `ROHRANSCHLUSS = ('rohranschluss', beschriftung(T('Rohr an Knotenblech')), T('Eine Str…`
- `RAHMENKNOTEN = ('rahmenknoten', beschriftung(T('Rahmenknoten')), T('Biegesteif: Flan…`
- `TRAEGERSTOSS = ('traegerstoss', beschriftung(T('Trägerstoss')), T('Biegesteif: zwei …`
- `STUETZENSTOSS = ('stuetzenstoss', beschriftung(T('Stützenstoss')), T('Zwei Stücke der…`
- `STAHLKNOTEN = ('stahlknoten', beschriftung(T('Stahlknoten')), T('Mehrere Anschlüsse…`
- `FREIERKNOTEN = ('freierknoten', beschriftung(T('Freier Knoten')), T('Stäbe und Blech…`
- `SCHLITZBLECH = ('schlitzblech', beschriftung(T('Schlitzblech')), T('Ein bis vier Ble…`
- `AUSSENBLECHE = ('aussenbleche', beschriftung(T('Bleche aussen')), T('Zwei Bleche aus…`
- `LOCHBLECH = ('lochblech', beschriftung(T('Lochbleche')), T('Zwei dünne Lochbleche…`
- `LASCHENSTOSS = ('laschenstoss', beschriftung(T('Laschenstoss')), T('Ein Stab in der …`
- `NAGELSTOSS = ('nagelstoss', beschriftung(T('Genagelte Laschen')), T('Ein Stab in d…`
- `GEKREUZT = ('gekreuzt', beschriftung(T('Gekreuzte Hölzer')), T('Zwei Hölzer unte…`
- `SCHWELLE = ('schwelle', beschriftung(T('Stütze auf Schwelle')), T('Eine Stütze a…`
- `HOLZAUFLAGER = ('holzauflager', beschriftung(T('Trägerauflager')), T('Ein Träger aus…`
- `VERSATZ = ('versatz', beschriftung(T('Versatz')), T('Eine Strebe aus Holz drück…`
- `VOLLGEWINDE = ('vollgewinde', beschriftung(T('Vollgewinde\xadschrauben')), T('Ein N…`
- `BALKENSCHUH = ('balkenschuh', beschriftung(T('Balkenschuh')), T('Ein Nebenträger li…`
- `WINKELVERBINDER = ('winkelverbinder', beschriftung(T('Winkel\xadverbinder')), T('Ein Ho…`
- `STUETZENFUSS = ('stuetzenfuss', beschriftung(T('Stützenfuss')), T('Gelenkig: eine Fu…`
- `EINSPANNUNG = ('einspannung', beschriftung(T('Eingespannter Stützenfuss')), T('Bieg…`
- `STAHLAUFLAGER = ('stahlauflager', beschriftung(T('Träger auf Beton')), T('Ein Träger …`
- `ANKERPLATTE = ('ankerplatte', beschriftung(T('Ankerplatte')), T('Eine Platte mit Ko…`
- `HOLZSTUETZE = ('holzstuetze', beschriftung(T('Holzstütze auf Beton')), T('Gelenkig:…`
- `SCHWELLE_BETON = ('schwellebeton', beschriftung(T('Schwelle auf Beton')), T('Ein liege…`
- `BETONIERFUGE = ('betonierfuge', beschriftung(T('Betonierfuge')), T('Eine Fuge unter …`
- `BEWEHRUNGSANSCHLUSS = ('bewehrungsanschluss', beschriftung(T('Bewehrungs\xadanschluss')), T…`
- `KONSOLE = ('konsole', beschriftung(T('Konsole')), T('Eine kurze Konsole an eine…`
- `BETONAUFLAGER = ('betonauflager', beschriftung(T('Ausgeklinktes Auflager')), T('Ein T…`
- `KOECHER = ('koecher', beschriftung(T('Köcher')), T('Eine vorgefertigte Stütze s…`

#### Verbindungsart.paarung

```python
@property
def paarung(self) -> Paarung
```


## Konstanten

- `ARTEN = {Verbindungsart.FAHNENBLECH: Fahnenblech, Verbindungsart.STIRNPLATTE:…` – Je Art ihre Klasse im Rechenwerk.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.bauteil]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.aufbau.vom_knoten]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.web.verbindungsdaten]]
