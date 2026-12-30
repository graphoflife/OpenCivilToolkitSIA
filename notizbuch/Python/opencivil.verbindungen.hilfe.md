---
erzeugt: a82799643cc8
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/hilfe.py
> was die Hilfe mehrerer Arten einer Verbindung teilt.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/hilfe.py)

## VERANTWORTUNG

Was hinter dem Fragezeichen eines Kapitels steht, sagt jede Art selbst
([[opencivil.verbindungen.bauteil#Verbindung|HILFE]]): was seine Zahlen
heissen und woher die Vorgaben kommen. Hier stehen die Kapitel und Zeilen, die
bei mehreren gleich sind.

## Konstanten

- `HOLZENDE = {'zeilen': [[T('Gelenk'), T('der Punkt auf der Achse des Holzes, an d…` – Das Holz an Blechen, in Schlitzen oder aussen.
- `STIFTABSTAENDE = {'zeilen': [[T('Eigene Abstände'), T('dürfen kleiner sein als die übl…` – Die Abstände von Stabdübeln und Bolzen.
- `BOLZEN = {'zeilen': [[T('Üblich'), T('M12 bis M20 in 4.6 oder 8.8. Ein Passbol…` – Bolzen im Holz.
- `VORGEBOHRT = [T('Vorgebohrt'), T('nötig in schwerem Holz, etwa Eiche oder Buche. D…` – Wann das Holz für Nägel vorgebohrt ist.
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
- `KNOTENBLECH = {'zeilen': [[T('Stahl an der Naht'), T('der Gurt oder die Stütze, an …` – Was am Knotenblech und an seiner Naht gleich ist, welcher Stab auch daran sitzt.
- `KNOTENBLECH_KRAFT = {'zeilen': [[T('Was'), T('je Kombination die Bemessungswerte der Kraf…` – Die Kraft in einem Stab an einem Knotenblech.

## Braucht

- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
