---
erzeugt: d4d376e882e7
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/hilfe.py
> die Hilfe je Kapitel der Maske einer Verbindung.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/hilfe.py)

## VERANTWORTUNG

Was hinter dem Fragezeichen eines Kapitels steht, je Art: was seine Zahlen
heissen und woher die Vorgaben kommen. Was die Oberfläche dazu setzt, steht dort.

## Konstanten

- `HOLZENDE = {'zeilen': [[T('Gelenk'), T('der Punkt auf der Achse des Holzes, an d…` – Das Holz an Blechen, in Schlitzen oder aussen.
- `STIFTABSTAENDE = {'zeilen': [[T('Eigene Abstände'), T('dürfen kleiner sein als die übl…` – Die Abstände von Stabdübeln und Bolzen.
- `BOLZEN = {'zeilen': [[T('Üblich'), T('M12 bis M20 in 4.6 oder 8.8. Ein Passbol…` – Bolzen im Holz.
- `VORGEBOHRT = [T('Vorgebohrt'), T('nötig in schwerem Holz, etwa Eiche oder Buche. D…` – Wann das Holz für Nägel vorgebohrt ist.
- `VORHOLZ = [T('Vorholz'), T('geht das Holz auf beiden Seiten mindestens 100 mm w…` – Was das Holz neben einer gedrückten Fläche hilft.
- `QUERDRUCK = ([T('Verfahren'), T('beide stehen in der Norm. Mit dem Anhang C zählt…` – Wie der Querdruck gerechnet wird.
- `KOMBINATIONEN_AM_HOLZ = {'zeilen': [[T('Was'), T('je Kombination die Bemessungswerte am Gelen…` – Was am Gelenk eines Holzes an Blechen wirkt.
- `VERDREHEN = [T('Verdrehen'), T('der Nebenträger hängt an einer Seite und dreht de…` – Was ein Nebenträger mit seinem Hauptträger macht, und wo er sitzt.
- `BUENDIG = [T('Nebenträger tiefer um'), T('null, wo beide oben bündig sind')]`
- `WERT_IM_DATENBLATT = [T('Wert'), T('europäische Bewertungen (ETA) nennen R_k, Schweizer Ta…` – Was für ein Wert im Datenblatt eines Formteils steht.
- `KOMBINATIONEN_IN_DER_FUGE = {'zeilen': [[T('Was'), T('je Kombination die Bemessungswerte in der F…` – Je Kombination, was ein Nebenträger bringt.
- `STOSS_ABSTAENDE = {'zeilen': [[T('Eigene Abstände'), T('dürfen kleiner sein als die übl…` – Was ein Trägerstoss und ein Stützenstoss gleich haben.
- `STOSS_AM_STEG = {'zeilen': [[T('Moment'), T('der Steg trägt je nach Profil 5 bis 20 %…`
- `FUSS_BETON = {'zeilen': [[T('Mörtel'), T('er zählt mit 60 % seiner Festigkeit und …` – Was der gelenkige und der eingespannte Stützenfuss gleich haben: der Beton, und was V hält.
- `FUSS_VOM_KNOTEN = {'zeilen': [[T('Wozu'), T('Streben oder Träger gleich über der Fusspl…`
- `FUSS_SCHUB = [[T('Reibung'), T('sie zählt nur mit dem Druck derselben Kombination:…`
- `FEUCHTE_AM_FUSS = [T('Feuchteklasse'), T('am Boden wird Holz leicht nass: feucht trägt …` – Holz auf Beton: wie nass es wird, was es hält, und was in der Fuge wirkt.
- `HOLZFUSS_HALT = [[T('Reibung'), T('sie zählt nur mit dem Druck derselben Kombination:…`
- `KOMBINATIONEN_AUF_BETON = {'zeilen': [[T('Was'), T('je Kombination die Bemessungswerte in der F…`
- `AUSKLINKUNG = {'zeilen': [[T('Wozu'), T('liegen Neben- und Hauptträger oben bündig,…` – Bei jeder Art mit einem Träger dieselbe.
- `FUGE = [[T('Oberfläche'), T('glatt heisst: abgezogen und nicht weiter behand…` – Die beiden Betone und die Fläche dazwischen.
- `FUGENSTAEBE = [[T('Wozu'), T('sie halten die Fuge zusammen: je mehr sie drücken, de…` – Was für die Stäbe in jeder Fuge gilt.
- `_KNOTENBLECH = {'zeilen': [[T('Stahl an der Naht'), T('der Gurt oder die Stütze, an …` – Was am Knotenblech und an seiner Naht gleich ist, welcher Stab auch daran sitzt.
- `_KNOTENBLECH_KRAFT = {'zeilen': [[T('Was'), T('je Kombination die Bemessungswerte der Kraf…` – Die Kraft in einem Stab an einem Knotenblech.
- `HILFE = {'fahnenblech': {'bauteile': {'zeilen': [[T('Träger'), T('was angesch…`

## Braucht

- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.web.verbindungsdaten]]
