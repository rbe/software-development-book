# Prompts

Mit diesen Prompts entsteht das Buch, und mit ihnen lässt es sich später neu erstellen. Es gibt zwei Arten, dazu den Buchplan:

| Datei | Inhalt |
|---|---|
| [`buch.md`](buch.md) | Der Prompt für das ganze Buch: Teil A mit Entscheidungen, Regeln, durchgehendem Beispiel und festen Begriffen, danach die Schritte 1 bis 6 vom Buchplan bis zum Lektorat |
| [`kapitel/NAME.md`](kapitel/) | Je ein Prompt für jedes geschriebene Kapitel außer dem Glossar: Lernziel, Gliederung mit Inhalt, Abbildungen, Übung, Begriffe und Quellen. Noch gibt es keinen |
| [`buchplan.md`](buchplan.md) | Der Buchplan, das Ergebnis von Schritt 1. Zurzeit ein Vorschlag |

Hier liegt von jedem Prompt nur die aktuelle Fassung. Ältere stehen in der Git-Geschichte.

## Ein Kapitel schreiben

Am besten geht das mit einem Modell, das Dateien schreiben und Befehle ausführen kann, etwa Claude Code. Ein Aufruf als Beispiel:

```text
Read Part A and step 3 of prompts/buch.md, then the entry for `erstes-programm`
in prompts/buchplan.md, and write its chapter file and the chapter.
```

## Aktuell halten

Ändert sich das Buch, ändert sich im selben Pull Request auch der passende Prompt, sodass er das Ergebnis beschreibt: was ein Kapitel betrifft, in dessen Datei, alles andere in `buch.md`. `make check` meldet, wenn Lernziel, Voraussetzungen, Gliederung oder Quellen in einer Kapiteldatei nicht mehr zum Kapitel passen. Eigene Prompts für einzelne Änderungen und alte Fassungen kommen nicht dazu. Interne Kennungen, Links zu Sitzungen und E-Mail-Adressen gehören nicht hinein, denn das Repository kann öffentlich werden.
