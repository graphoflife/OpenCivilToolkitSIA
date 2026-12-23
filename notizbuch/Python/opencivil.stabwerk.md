---
erzeugt: 10b2dc78e8b8
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/__init__.py
> Stabwerke nach der Steifigkeitsmethode, eben und im Raum.
> Paket [[opencivil]] · [Quelltext](../../opencivil/stabwerk/__init__.py)

Der Rechenkern der Apps «2D Balkensysteme» und «3D Balkensysteme»: ein
Rahmen in der Ebene oder im Raum, gerechnet mit Euler-Bernoulli-Staeben –
im Raum dazu Torsion nach St. Venant – nach Theorie 1. Ordnung. Heraus
kommen Verschiebungen und Drehungen, Schnittgroessen und Lagerkraefte, je
Lastfall und je Kombination. Ein ebenes System rechnet derselbe Kern wie
eines im Raum: als System im Raum, das in seiner x-z-Ebene liegt.

* [[opencivil.stabwerk.matrix|matrix]] – das Gleichungssystem: im Profil
  gespeichert, umgekehrt nach Cuthill-McKee nummeriert, und was geschieht,
  wenn es singulaer ist.
* [[opencivil.stabwerk.raum|raum]] – Vektoren, Richtungen und Strecken im Raum.
* [[opencivil.stabwerk.stab|stab]] – der ebene Stab: Steifigkeit,
  arbeitsgleiche Lasten, Bettung. Ein Stab im Raum besteht aus drei solchen
  ([[opencivil.stabwerk.raumstab|raumstab]]): seine Achsen und wie er zerfaellt.
* [[opencivil.stabwerk.modell|modell]] – was gerechnet wird, in SI: Knoten,
  Staebe, Lager, Lasten, im Raum. [[opencivil.stabwerk.eben|eben]] – ein
  System in der Ebene, und wie es eines im Raum wird.
* [[opencivil.stabwerk.art|art]] – eben oder im Raum: was die beiden
  unterscheidet, wie ihre Groessen heissen und was ihre Herleitung sagt.
* [[opencivil.stabwerk.system|system]] – das ganze System, eben oder im Raum:
  Unbekannte, Zusammenbau, Loesen, Lagerkraefte.
* [[opencivil.stabwerk.verlauf|verlauf]] – Schnittgroessen und Biegelinien
  laengs jedes Stabs.
* [[opencivil.stabwerk.rechnung|rechnung]] und [[opencivil.stabwerk.herleitung|herleitung]]
  – beide Balkensysteme im Rechenwerk und wie sie ihre Rechnung
  aufschreiben, eine Herleitung fuer beide. Bis 2026-12-11 stand der Raum in
  einem eigenen Paket `stabwerk3d`.

Nur die Standardbibliothek: das Werkzeug rechnet auch im Browser.

## Module

- [[opencivil.stabwerk.art]] – eben oder im Raum: was die beiden Balkensysteme unterscheidet.
- [[opencivil.stabwerk.eben]] – das ebene Stabwerk in SI, und wie es eines im Raum wird.
- [[opencivil.stabwerk.felder]] – die Felder, ueber die sich ein Balken durchbiegt.
- [[opencivil.stabwerk.herleitung]] – wie ein Balkensystem seine Rechnung aufschreibt.
- [[opencivil.stabwerk.matrix]] – das Gleichungssystem eines Stabwerks.
- [[opencivil.stabwerk.modell]] – was gerechnet wird: das Stabwerk in SI, im Raum.
- [[opencivil.stabwerk.querschnitte]] – die Querschnitte der Staebe, nach Vorlage.
- [[opencivil.stabwerk.raum]] – Vektoren, Richtungen und Strecken im Raum.
- [[opencivil.stabwerk.raumstab]] – der raeumliche Stab: drei ebene in einem.
- [[opencivil.stabwerk.rechnung]] – das Balkensystem im Rechenwerk.
- [[opencivil.stabwerk.stab]] – der ebene Stab: Steifigkeit, Lasten, Bettung.
- [[opencivil.stabwerk.stabende]] – die Kräfte an den Enden eines Stabs, für eine Verbindung.
- [[opencivil.stabwerk.stabquerschnitt]] – woher A und I eines Stabs kommen.
- [[opencivil.stabwerk.stellen]] – die massgebenden Stellen eines Balkensystems fuer einen Querschnitt.
- [[opencivil.stabwerk.system]] – das Stabwerk, eben und im Raum: Unbekannte, Zusammenbau, Loesen.
- [[opencivil.stabwerk.umhuellende]] – der kleinste und der grösste Wert über mehrere Kombinationen.
- [[opencivil.stabwerk.verlauf]] – Schnittgroessen und Biegelinien laengs eines Stabs, eben und im Raum.
