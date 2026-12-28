# Art of Coding

Ein deutschsprachiges Buch über Softwareentwicklung in drei Teilen, von Einsteiger bis Experte: „Programmieren von Grund auf“, „Vom Programm zum Dienst“ und „Ideen schnell umsetzen“. Es beginnt mit solidem Wissen darüber, wie Programmieren und die Technik darunter funktionieren, und zeigt dann, wie sich Ideen mit Cloud und KI schnell umsetzen lassen. Python, Go und Rust kommen von Anfang an vor, dazu C, wo es Probleme mit dem Speicher zeigt. Smalltalk, Racket und Haskell sind mit je einem kurzen Kapitel zu Gast. Durch das Buch wächst ein eigenes KI-Gedächtnis, das Notizen und Dokumente durchsucht und Fragen dazu beantwortet.

## Stand

- Das Gerüst steht: Bau, Prüfungen, Prompts und Glossar. Aufbau und viele Gedanken stammen aus dem [Security Book](https://github.com/rbe/security-book), auf das die Kapitel verweisen.
- Noch ist kein Kapitel geschrieben. Das gebaute Buch enthält nur das leere Glossar.
- Die Leitlinien im [Buchplan](prompts/buchplan.md) sind entschieden, die einzelnen Kapitel sind ein Vorschlag. Abschnitt 3 dort trennt beides.
- Mit `[PRÜFEN: ...]` markierte Stellen in den Kapiteln sind noch nicht bestätigt. `make open-marks` listet sie auf. Zurzeit gibt es eine: den Selbsttest im Glossar.

## Bauen

Nötig sind nur `make` und [Podman](https://podman.io). Alle anderen Werkzeuge (pandoc, XeLaTeX, `rsvg-convert`, Python, Schriften) stecken in einem Container-Image, das `Containerfile` beschreibt. Auf macOS und Windows braucht Podman eine laufende Linux-Maschine: einmal `podman machine init`, danach `podman machine start`.

Der erste Aufruf baut das Image. Das dauert einige Minuten und belegt rund 1 GB. Danach arbeitet der Bau ohne Netz.

```console
$ make            # HTML, Word, LibreOffice und PDF nach build/, dazu ein PDF je Teil
$ make pdf        # nur ein Format
$ make parts      # ein PDF je Teil, jeweils mit einem Glossar seiner Begriffe
$ make check      # Kapitel, Quellen, Bilder und erzeugte Dateien prüfen
$ make open-marks # offene Prüfstellen anzeigen
$ make diagrams   # Diagramme neu zeichnen
$ make glossary   # Glossar neu erzeugen
$ make image      # nur das Image bauen
$ make help       # alle Ziele
$ make -j4        # alles, vier Formate gleichzeitig
```

`make release` bricht ab, solange noch Prüfstellen offen sind.

Das Image beruht auf Ubuntu 26.04 LTS mit den normalen Paketen dieser Version. Damit bleiben die Versionen von pandoc und LaTeX gleich, und Ubuntu liefert nur Fehlerkorrekturen nach. Wer sie holen will, löscht das Image und ruft `make image` auf. Nach jeder Änderung am `Containerfile` baut `make` ein neues Image. Alte Images zeigt `podman images`, `podman rmi` löscht sie.

Mit `make RUN=` laufen stattdessen die Werkzeuge, die auf dem Rechner installiert sind.

## Aufbau

Alles, was zu einem Kapitel gehört, liegt in einem Verzeichnis. So wird das Kapitel `speicher` aussehen:

```text
chapters/speicher/
├── content/speicher.md            Text mit Übung, Kontrollfragen und Quellen
├── images/                        Diagramme, im Text als ../images/stapel-und-halde.svg verlinkt
└── scripts/diagrams.py            zeichnet die Diagramme dieses Kapitels
```

| Pfad | Inhalt |
|---|---|
| `chapters/` | Die Kapitel, je eines in einem Verzeichnis |
| `chapters/order.txt` | Reihenfolge der Kapitel und die Teile des Buchs |
| `Containerfile` | Das Image mit allen Werkzeugen für den Bau |
| `ROADMAP.md` | Ideen für weitere Themen, wird nicht ins Buch übernommen |
| `prompts/` | Prompts, mit denen das Buch entsteht, und der Buchplan `buchplan.md` |
| `tools/` | Was alle Kapitel gemeinsam nutzen: Filter, Formatvorlagen, Zeichenhilfe `svg.py`, Prüfung `check.py` |

### Ein neues Kapitel

1. Den Prompt `prompts/kapitel/NAME.md` schreiben. Die Vorlage steht in Schritt 3 von [`prompts/buch.md`](prompts/buch.md).
2. Den Text in `chapters/NAME/content/NAME.md` anlegen, dazu bei Bedarf `scripts/diagrams.py` und das Verzeichnis `images/`.
3. `NAME` in `chapters/order.txt` unter seinen Teil setzen.
4. Neue Begriffe in `chapters/glossar/scripts/glossary.txt` eintragen.
5. `make diagrams glossary check` aufrufen, danach `make`.

### Reihenfolge, Teile und Nummern

Die Reihenfolge der geschriebenen Kapitel und ihre Teile stehen in `chapters/order.txt`. In den Texten stehen keine Nummern, erst der Bau zählt:

| Im Text | Im Buch |
|---|---|
| `Kapitel @speicher` | Nummer des Kapitels in `chapters/speicher/` |
| `Abschnitt @wert-und-verweis` | Nummer des Abschnitts mit der Überschrift „Wert und Verweis“ |
| `Abbildung @stapel-und-halde` | Nummer der Abbildung `stapel-und-halde.svg` |

Wer ein Kapitel verschiebt, ändert nur seine Zeile in `order.txt` und ruft danach `make diagrams` auf, weil Diagramme Kapitelnummern zeigen können. `make check` erinnert daran. Bei einem unbekannten oder mehrdeutigen Verweis bricht der Bau ab.

Skripte sind durchgehend englisch, mit Namen, Kommentaren und Meldungen. Texte, die im Buch erscheinen, bleiben deutsch, auch wenn sie in einem Skript stehen.

Zwei Dateigruppen werden erzeugt und nicht von Hand geändert:

- Diagramme: `scripts/diagrams.py` im Kapitel ändern, dann `make diagrams`.
- Das Glossar: `chapters/glossar/scripts/glossary.txt` ändern, dann `make glossary`. Das Skript prüft, ob die Begriffe zu den Kapiteln passen.
