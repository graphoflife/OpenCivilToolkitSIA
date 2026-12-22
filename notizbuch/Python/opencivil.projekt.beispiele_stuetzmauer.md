---
erzeugt: 9fe1fa8c10e2
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele_stuetzmauer.py
> die Stützmauern des Prüfprojekts.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele_stuetzmauer.py)

## VERANTWORTUNG

Die Stützmauern, die «Jeder Nachweis»
([[opencivil.projekt.beispiele#jeder_nachweis|opencivil.projekt.beispiele.jeder_nachweis]]) einmal laut führt, und
aus denen die Sandbox ihre Beispiele lädt – in einer eigenen Datei wie die
Fundamente ([[opencivil.projekt.beispiele_fundament]]). Ihre Böden legen
sie selbst an, nach allen anderen Materialien.

## Inhalt

### stuetzmauern

```python
def stuetzmauern(p: Projekt) -> None
```

Was die Mauer des Beispiels nie zeigt.

Eine Mauer von 5 m am Hang, der um 10° steigt, mit Wasser: 2.5 m unter
ihrer Oberkante, vorn auf der Höhe von 0.4 m unter dem Gelände, zwei
Schichten hinter ihr, eine Wand mit geneigter Vorderseite, ein Geländer
am Kopf und eine ständige Auflast. Der Erdwiderstand vor dem Fuss zählt,
mit Δa = 0.50 m. Die Resultierende liegt im Gebrauch im Kern. Ihre
Längseisen liegen aussen, und die Anforderung an die Risse ist erhöht.

Eine niedrige Mauer mit kurzer, dünner Platte auf steifem Lehm, der
undrainiert trägt: sie ist gegenüber dem Boden nicht starr genug, die
Setzung rechnet schlaff, und im Ruhedruck. Eine Schwergewichtsmauer, die
sich an den Boden lehnt, mit Wasser, das auch in ihre Fugen drückt, und
einer Last am Kopf. Und eine Mauer ohne Schicht, die sagt, was fehlt.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
