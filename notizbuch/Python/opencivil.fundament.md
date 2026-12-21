---
erzeugt: 058e24c3182f
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/__init__.py
> Einzel- und Streifenfundamente aus Stahlbeton.
> Paket [[opencivil]] · [Quelltext](../../opencivil/fundament/__init__.py)

## VERANTWORTUNG

Der Rechenkern der Apps «Einzelfundamente» und «Streifenfundamente»: die
Form ([[opencivil.fundament.geometrie|.geometrie]]), die Sohlpressung eines steifen Fundaments
([[opencivil.fundament.pressung|.pressung]]), die Schnitte für Biegung, Querkraft und Durchstanzen
([[opencivil.fundament.schnitte|.schnitte]]), das Bauteil im Rechenwerk mit seinen Vorgaben und
Lastkombinationen ([[opencivil.fundament.bauteil|.bauteil]]), die Nachweise ([[opencivil.fundament.nachweise|.nachweise]]) und
was ihre Herleitung gemeinsam schreibt ([[opencivil.fundament.herleitung|.herleitung]]).

Grundbruch, Gleiten und Setzung rechnet das Fundament nicht selbst: es
gibt je Kombination die Kräfte an der Sohle weiter ([[opencivil.fundament.bauteil#Sohlkraefte|.bauteil.Sohlkraefte]]),
mit denen die Apps der Geotechnik rechnen sollen.

## Module

- [[opencivil.fundament.ausbildung]] – was am Fundament gewählt ist, statt es nachzuweisen.
- [[opencivil.fundament.baugrund]] – die Nachweise eines Fundaments am Baugrund.
- [[opencivil.fundament.bauteil]] – ein Fundament aus Stahlbeton im Rechenwerk.
- [[opencivil.fundament.biegung]] – die Biegung eines Fundaments aus Stahlbeton.
- [[opencivil.fundament.durchstanzen]] – das Durchstanzen am Einzelfundament.
- [[opencivil.fundament.gemeinsam]] – was die Nachweise eines Fundaments teilen.
- [[opencivil.fundament.geometrie]] – die Form eines Fundaments: Volumen, Höhe, Querschnitte.
- [[opencivil.fundament.herleitung]] – was die Rechnung des Fundaments aufschreibt.
- [[opencivil.fundament.konstruktiv]] – örtliche Pressung, sprödes Versagen und Mindestbewehrung.
- [[opencivil.fundament.nachweise]] – die Nachweise eines Fundaments aus Stahlbeton.
- [[opencivil.fundament.pressung]] – die Sohlpressung eines steifen Fundaments: eben, mit klaffender Fuge.
- [[opencivil.fundament.querkraft]] – die Querkraft ohne Bügel in einem Fundament.
- [[opencivil.fundament.schnitte]] – die Schnitte im Fundament: Biegung, Querkraft, Durchstanzen.
- [[opencivil.fundament.uebersicht]] – was über der Nachweistabelle eines Fundaments steht.
