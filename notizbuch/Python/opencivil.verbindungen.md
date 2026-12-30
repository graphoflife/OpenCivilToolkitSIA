---
erzeugt: 017ed29ba0f9
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/__init__.py
> Verbindungen: wie Träger, Stützen und Bleche zusammenhängen.
> Paket [[opencivil]] · [Quelltext](../../opencivil/verbindungen/__init__.py)

## VERANTWORTUNG

Die Verbindungsmittel mit ihren Tabellen ([[opencivil.verbindungen.mittel|.mittel]]), das Schraubenbild
([[opencivil.verbindungen.gruppe|.gruppe]]), die Bausteine ([[opencivil.verbindungen.bausteine|.bausteine]]) und die Nachweise, die nur
sie kennen ([[opencivil.verbindungen.nachweise|.nachweise]]), und je Art ein Modul, das sie zusammenstellt
([[opencivil.verbindungen.arten|.arten]]). Was ein Anschluss im Rechenwerk ist, steht in [[opencivil.verbindungen.bauteil|.bauteil]].

Eine neue Art ist ein Modul in [[opencivil.verbindungen.arten|.arten]]; ein neuer Nachweis fragt einen
Baustein, nie die Art.

## Module

- [[opencivil.verbindungen.ankerplatte]] – woraus eine Ankerplatte für ihre Nachweise besteht.
- [[opencivil.verbindungen.arten]] – je Art einer Verbindung ein Modul.
- [[opencivil.verbindungen.auflager]] – woraus das Auflager eines Stahlträgers auf Beton für seine Nachweise besteht.
- [[opencivil.verbindungen.bausteine]] – woraus eine Verbindung für ihre Nachweise besteht.
- [[opencivil.verbindungen.bauteil]] – eine Verbindung im Rechenwerk.
- [[opencivil.verbindungen.druckstoss]] – woraus ein Druckstoss zweier Hölzer für seine Nachweise besteht.
- [[opencivil.verbindungen.einspannung]] – woraus ein eingespannter Stützenfuss für seine Nachweise besteht.
- [[opencivil.verbindungen.frei]] – ein Stahlknoten, den man aus Teilen selbst zusammensetzt.
- [[opencivil.verbindungen.fuge]] – woraus eine Fuge zwischen zwei Betonen für ihre Nachweise besteht.
- [[opencivil.verbindungen.fuss]] – woraus der Fuss einer Stahlstütze auf Beton für seine Nachweise besteht.
- [[opencivil.verbindungen.fusskraefte]] – was von einem Stahlknoten in den Stützenfuss darunter geht.
- [[opencivil.verbindungen.gruppe]] – ein Schraubenbild: wo die Schrauben stehen und wie sie sich die Kraft teilen.
- [[opencivil.verbindungen.hilfe]] – was die Hilfe mehrerer Arten einer Verbindung teilt.
- [[opencivil.verbindungen.holzfuss]] – woraus ein Holz auf Beton für seine Nachweise besteht.
- [[opencivil.verbindungen.knoten]] – woraus ein geschweisster Rahmenknoten für seine Nachweise besteht.
- [[opencivil.verbindungen.koecher]] – eine Stütze, die in einem Köcher aus Beton steckt.
- [[opencivil.verbindungen.legende]] – was die Sätze unter dem Bild einer Verbindung teilen.
- [[opencivil.verbindungen.mittel]] – die Verbindungsmittel: je Mittel seine Tabelle und was es trägt.
- [[opencivil.verbindungen.nachweise]] – die Nachweise einer Verbindung im Stahlbau (SIA 263:2013).
- [[opencivil.verbindungen.nachweise_ankerplatte]] – die Nachweise an einer Ankerplatte im Beton.
- [[opencivil.verbindungen.nachweise_auflager]] – die Nachweise am Auflager eines Stahlträgers auf Beton.
- [[opencivil.verbindungen.nachweise_ausklinkung]] – die Nachweise eines ausgeklinkten Trägerendes aus Beton.
- [[opencivil.verbindungen.nachweise_druck]] – die Nachweise, wo Holz auf Holz drückt (SIA 265:2012).
- [[opencivil.verbindungen.nachweise_einleitung]] – wie ein Anschluss die Stütze eines Knotens örtlich beansprucht.
- [[opencivil.verbindungen.nachweise_einspannung]] – die Nachweise am eingespannten Fuss einer Stahlstütze.
- [[opencivil.verbindungen.nachweise_formteil]] – die Nachweise an einem Formteil nach Datenblatt.
- [[opencivil.verbindungen.nachweise_frei]] – die Nachweise eines freien Stahlknotens (SIA 263:2013).
- [[opencivil.verbindungen.nachweise_fuge]] – die Nachweise in einer Fuge zwischen zwei Betonen (SIA 262:2025).
- [[opencivil.verbindungen.nachweise_fuss]] – die Nachweise am Fuss einer Stahlstütze auf Beton.
- [[opencivil.verbindungen.nachweise_holz]] – die Nachweise am Holz einer Verbindung (SIA 265:2012).
- [[opencivil.verbindungen.nachweise_holzfuss]] – die Nachweise für ein Holz auf Beton (SIA 265:2012, SIA 262:2025).
- [[opencivil.verbindungen.nachweise_knoten]] – die Nachweise eines geschweissten Rahmenknotens (SIA 263:2013, 6.6).
- [[opencivil.verbindungen.nachweise_knotenblech]] – ein Knotenblech unter Druck.
- [[opencivil.verbindungen.nachweise_koecher]] – die Nachweise eines Köchers (SIA 262:2025).
- [[opencivil.verbindungen.nachweise_nagel]] – die Nachweise am genagelten Holz (SIA 265:2012, 6.4).
- [[opencivil.verbindungen.nachweise_rohr]] – was ein geschlitztes Rohr an seinem Blech trägt.
- [[opencivil.verbindungen.nachweise_stabwerk]] – die Nachweise einer kurzen Konsole aus Beton (SIA 262:2025).
- [[opencivil.verbindungen.nachweise_stahlknoten]] – die Nachweise einer Stütze an einem Knoten (SIA 263:2013).
- [[opencivil.verbindungen.nachweise_stoss]] – was ein Stoss mit Laschen neben Schrauben und Löchern braucht.
- [[opencivil.verbindungen.nachweise_versatz]] – die Nachweise eines Versatzes (SIA 265:2012, 6.9.2).
- [[opencivil.verbindungen.nachweise_vollgewinde]] – die Nachweise an schrägen Vollgewindeschrauben.
- [[opencivil.verbindungen.raumbild]] – woraus die drehbare Ansicht einer Verbindung besteht.
- [[opencivil.verbindungen.rohrschlitz]] – das geschlitzte Ende eines Rohrs an einem Blech.
- [[opencivil.verbindungen.stabwerk]] – eine Last nahe an einem Rand: eine schräge Strebe und ein Zugband.
- [[opencivil.verbindungen.stoss]] – woraus der Stoss eines I-Profils mit Laschen für seine Nachweise besteht.
- [[opencivil.verbindungen.stuetzenknoten]] – eine Stütze aus Stahl unter allem, was an einem Knoten an ihr hängt.
- [[opencivil.verbindungen.uebersicht]] – was über der Nachweistabelle einer Verbindung steht.
- [[opencivil.verbindungen.zeichnung]] – woraus das Bild einer Verbindung besteht.
