---
erzeugt: 6a69f5c40be5
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/__init__.py
> die Nachweise der Platte und des gezeichneten Querschnitts.
> Paket [[opencivil]] · [Quelltext](../../opencivil/nachweis/__init__.py)

Jeder Nachweis ist eine Berechnung im Rechenwerk: er liest Werte, schreibt
seine Herleitung ins Protokoll und faellt je Fall ein Urteil mit
Erfuellungsgrad. Dazu die Bausteine, die mehrere teilen: der
Querschnittsloeser, die Resistenzlinien und die Rechenwahl, mit der jedes
Kapitel waehlt, womit es rechnet.

## Module

- [[opencivil.nachweis.bauteilnachweis]] – ein Nachweis an einem Bauteil, das seine Rechnung selbst führt.
- [[opencivil.nachweis.biegung_normalkraft]] – Nachweis für Biegung mit Normalkraft.
- [[opencivil.nachweis.duktilitaet]] – Duktilitaetsnachweis ueber die Druckzonenhoehe.
- [[opencivil.nachweis.fehlende_bewehrung]] – Nachweise, die mangels Bewehrung entfallen.
- [[opencivil.nachweis.gebrauchsebene]] – die Dehnungsebene des gezeichneten Querschnitts unter Gebrauchslast.
- [[opencivil.nachweis.groessen]] – Kraft, Moment und Länge als Zwischenwert einer Herleitung.
- [[opencivil.nachweis.handrechnung]] – Eckpunkte der Resistenzlinie von Hand.
- [[opencivil.nachweis.kennzahlen]] – was eine Platte aufnimmt, ohne Einwirkung.
- [[opencivil.nachweis.knicken]] – Nachweis am verformten System.
- [[opencivil.nachweis.konstruktive_regeln]] – die konstruktiven Regeln der Platte.
- [[opencivil.nachweis.lagennachweis]] – ein Nachweis je Platte, ein Urteil je Bewehrungslage.
- [[opencivil.nachweis.lastfallnachweis]] – was die Nachweise je Fall der Querschnittsanalyse teilen.
- [[opencivil.nachweis.linie]] – Geometrie einer geschlossenen M-N-Linie.
- [[opencivil.nachweis.mindestbewehrung]] – Mindestbewehrung gegen breite Risse bei Zwang.
- [[opencivil.nachweis.oertliche_pressung]] – die örtliche Pressung unter einer Teilfläche (SIA 262:2025, 4.2.1.11).
- [[opencivil.nachweis.qa_blechverbund]] – eine Blechverbunddecke nach SIA 264:2014, 5.4.
- [[opencivil.nachweis.qa_gebrauch]] – Gebrauchsnachweise des gezeichneten Querschnitts.
- [[opencivil.nachweis.qa_holz]] – die Lastfaelle eines Holzquerschnitts nach SIA 265:2012.
- [[opencivil.nachweis.qa_holz_kennzahlen]] – was ein Holzquerschnitt aufnimmt, ohne Einwirkung.
- [[opencivil.nachweis.qa_holz_stabilitaet]] – Knicken und Kippen eines Holzstabs nach SIA 265:2012.
- [[opencivil.nachweis.qa_holz_werte]] – die Werte eines Holzquerschnitts, einmal fuer alle Nachweise.
- [[opencivil.nachweis.qa_kennzahlen]] – was ein gezeichneter Querschnitt aufnimmt, ohne Einwirkung.
- [[opencivil.nachweis.qa_knicken]] – Knicken am gezeichneten Querschnitt.
- [[opencivil.nachweis.qa_schubfluss]] – der Schubfluss in den Schnitten eines Querschnitts.
- [[opencivil.nachweis.qa_stahl]] – die Lastfaelle eines Stahlquerschnitts nach SIA 263:2013.
- [[opencivil.nachweis.qa_stahl_kennzahlen]] – was ein gezeichneter Stahlquerschnitt aufnimmt, ohne Einwirkung.
- [[opencivil.nachweis.qa_stahl_stabilitaet]] – Knicken und Kippen eines Stahlstabs nach SIA 263:2013.
- [[opencivil.nachweis.qa_stahl_werte]] – was Kennzahlen und Nachweise eines Stahlquerschnitts teilen.
- [[opencivil.nachweis.qa_verbund]] – die Lastfaelle eines Verbundquerschnitts nach SIA 264:2014.
- [[opencivil.nachweis.qa_verbund_kennzahlen]] – was ein Verbundquerschnitt aufnimmt, ohne Einwirkung.
- [[opencivil.nachweis.qa_verbund_stuetze]] – eine Verbundstuetze nach SIA 264:2014, 5.3.
- [[opencivil.nachweis.qa_verbund_werte]] – was Kennzahlen und Nachweise im Verbund teilen.
- [[opencivil.nachweis.querkraft]] – Querkraftnachweis, was beide Ansaetze teilen.
- [[opencivil.nachweis.querkraft_buegel]] – Querkraft mit Querkraftbewehrung.
- [[opencivil.nachweis.querkraft_ohne_buegel]] – Querkraft ohne Querkraftbewehrung.
- [[opencivil.nachweis.querschnittsloeser]] – Dehnungsebene zu gegebenen Schnittgrössen.
- [[opencivil.nachweis.rechenwahl]] – womit ein Kapitel rechnet.
- [[opencivil.nachweis.resistenzlinie]] – die Linie, gegen die der M-N-Nachweis haelt.
- [[opencivil.nachweis.richtungsnachweise]] – Duktilitaet und sproedes Versagen des gezeichneten Querschnitts.
- [[opencivil.nachweis.rissanforderung]] – die Anforderung an die Rissbildung.
- [[opencivil.nachweis.rissgroessen]] – wann der Beton reisst.
- [[opencivil.nachweis.risskraftnachweis]] – der ganze gezeichnete Querschnitt reisst unter Zug.
- [[opencivil.nachweis.schiefe_biegung]] – Biegung und Normalkraft am gezeichneten Querschnitt.
- [[opencivil.nachweis.schubwandnachweis]] – Querkraft und Torsion am gezeichneten Querschnitt.
- [[opencivil.nachweis.spannungsbegrenzung]] – Stahlspannung unter Gebrauchslasten.
- [[opencivil.nachweis.spannungsgrenzen]] – wogegen die Stahlspannung gehalten wird.
- [[opencivil.nachweis.sproedes_versagen]] – Mindestbewehrung gegen sprödes Versagen.
- [[opencivil.nachweis.sproedes_versagen_zug]] – sproedes Versagen unter Zug.
- [[opencivil.nachweis.stabgrenzen]] – die zulaessige Stahlspannung je Stab des gezeichneten Querschnitts.
- [[opencivil.nachweis.ueberdeckung]] – welche Überdeckung c_nom die Norm für einen Betonstahl verlangt.
- [[opencivil.nachweis.verankerung]] – die Verankerungslänge eines Betonstahls (SIA 262:2025, 5.2.5).
- [[opencivil.nachweis.verformung]] – die Durchbiegung der Platte.
- [[opencivil.nachweis.zustand2]] – Der gerissene Querschnitt, linear elastisch.
