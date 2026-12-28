# Buchplan: Art of Coding

Stand: 28. Dezember 2026. **Vorschlag, noch nicht entschieden.** Teile, Kapitel, Titel und Reihenfolge darf Ralf umwerfen. `[PRÜFEN]` heißt: Version, Lizenz oder Eigenschaft habe ich nicht an einer Quelle geprüft.

Der Weg durch das Buch: erst verstehen, wie Programme und Rechner arbeiten, dann das Handwerk lernen, dann Ideen mit Cloud und KI schnell umsetzen.

Kapitel und Abschnitte stehen hier ohne Nummern. `@speicher` meint das Kapitel in `chapters/speicher/`. Die vier Teile stehen schon in `chapters/order.txt`. Ein Kapitel kommt dort erst hinzu, wenn es geschrieben ist. Bis dahin gilt die Reihenfolge hier.

## 1. Kapitelplan

**Teil I: Programmieren von Grund auf**

### Das erste Programm
- Datei: chapters/erstes-programm/content/erstes-programm.md
- Lernziel: Der Leser kann ein kleines Programm schreiben, starten und erklären, was zwischen dem Start und der Ausgabe geschieht.
- Inhalte: Text wird zu Handlung, Interpreter, Eingabe und Ausgabe, Fehlermeldungen lesen, der erste Test, Einrichten der Arbeitsumgebung
- Voraussetzungen: keine
- Übung: Die Ausleihe als Skript mit einer festen Liste; vorhersagen, was es bei einer falschen Eingabe tut, und es nachprüfen
- Diagramme: vom-text-zur-ausgabe.svg zeigt die Stationen vom Quelltext bis zum Bildschirm, weil man davon nur Anfang und Ende sieht
- Umfang: 12 Seiten

### Die Bausteine jeder Sprache
- Datei: chapters/bausteine/content/bausteine.md
- Lernziel: Der Leser kann eine Aufgabe mit Werten, Bedingungen, Schleifen und Funktionen lösen und erkennt dieselben Bausteine in einer fremden Sprache wieder.
- Inhalte: Werte und Namen, Bedingungen, Schleifen, Funktionen, Gültigkeitsbereich, dieselbe Aufgabe in zwei Sprachen
- Voraussetzungen: Kapitel @erstes-programm
- Übung: Ausleihen und Zurückgeben als Funktionen schreiben; zu jeder Funktion einen Fall, der gelingt, und einen, der scheitert
- Diagramme: aufruf.svg zeigt, wohin ein Funktionsaufruf springt und was er zurückbringt, weil der Text nur untereinander steht
- Umfang: 14 Seiten

### Zahlen und Text im Rechner
- Datei: chapters/zahlen-und-text/content/zahlen-und-text.md
- Lernziel: Der Leser kann erklären, warum 0,1 + 0,2 nicht genau 0,3 ergibt und warum Umlaute kaputtgehen, und vermeidet beides.
- Inhalte: Bits und Bytes, Ganzzahlen und Überlauf, Gleitkommazahlen, Geldbeträge, Unicode und UTF-8, Datum und Zeitzone
- Voraussetzungen: Kapitel @bausteine
- Übung: Eine Datei mit Umlauten falsch und richtig einlesen; einen Betrag mit zwei Zahlenarten aufsummieren und vergleichen
- Diagramme: ein-byte.svg zeigt dasselbe Byte als Zahl, Zeichen und Farbe, weil erst die Deutung den Unterschied macht
- Umfang: 14 Seiten

### Wo die Daten liegen
- Datei: chapters/speicher/content/speicher.md
- Lernziel: Der Leser kann für ein kurzes Programm aufzeichnen, was auf dem Stapel und was auf der Halde liegt, und Fehler durch geteilte Daten erklären.
- Inhalte: Adressen, Stapel und Halde, Wert und Verweis, Kopie und gemeinsame Daten, Freigabe von Hand und durch die Speicherbereinigung, ein Blick in C
- Voraussetzungen: Kapitel @bausteine, @zahlen-und-text
- Übung: Einen Fehler suchen, bei dem zwei Namen dieselbe Liste meinen; das Speicherbild vorher zeichnen, dann nachmessen
- Diagramme: stapel.svg zeigt Stapel und Halde während eines Aufrufs, weil der Zustand im Quelltext unsichtbar ist
- Umfang: 16 Seiten

### Daten ordnen
- Datei: chapters/datenstrukturen/content/datenstrukturen.md
- Lernziel: Der Leser kann für eine Aufgabe eine passende Datenstruktur wählen und die Wahl mit einer Messung begründen.
- Inhalte: Liste, Stapel und Warteschlange, Hashtabelle, Baum, Graph, was jede gut und was sie schlecht kann
- Voraussetzungen: Kapitel @speicher
- Übung: Dieselbe Suche mit Liste und Hashtabelle; erst schätzen, dann bei drei Größen messen
- Diagramme: hashtabelle.svg zeigt den Weg vom Schlüssel zum Fach, weil daraus folgt, warum die Größe kaum zählt
- Umfang: 16 Seiten

### Rechenwege und ihr Preis
- Datei: chapters/algorithmen/content/algorithmen.md
- Lernziel: Der Leser kann abschätzen, wie die Laufzeit eines Programms mit der Datenmenge wächst, und das messen.
- Inhalte: Suchen und Sortieren, Rekursion, Wachstum und O-Notation, wann es egal ist, fertige Verfahren statt eigener
- Voraussetzungen: Kapitel @datenstrukturen
- Übung: Ein langsames Programm finden, schätzen, beschleunigen und den Gewinn messen
- Diagramme: wachstum.svg zeigt vier Wachstumskurven, weil kleine Datenmengen den Unterschied verbergen
- Umfang: 14 Seiten

### Vom Quelltext zur Maschine
- Datei: chapters/quelltext-zur-maschine/content/quelltext-zur-maschine.md
- Lernziel: Der Leser kann den Weg vom Quelltext bis zum Prozessorbefehl beschreiben und erklären, warum zwei gleichwertige Programme verschieden schnell sind.
- Inhalte: Übersetzer, Interpreter und JIT, Maschinenbefehle, Register, Zwischenspeicher des Prozessors, Typen als Hilfe des Übersetzers
- Voraussetzungen: Kapitel @speicher, @algorithmen
- Übung: Eine kleine C-Funktion übersetzen und ihre Befehle lesen; Spalten und Zeilen einer Tabelle durchlaufen und die Zeiten vergleichen
- Diagramme: uebersetzung.svg stellt Übersetzer, Interpreter und JIT nebeneinander, weil die drei Wege oft verwechselt werden
- Umfang: 16 Seiten

**Teil II: Wie die Dinge zusammenhängen**

### Was das Betriebssystem für dich tut
- Datei: chapters/betriebssystem/content/betriebssystem.md
- Lernziel: Der Leser kann einem laufenden Programm zusehen und erklären, welche Dateien, Rechte und Prozesse es benutzt.
- Inhalte: Prozess, Systemaufruf, Dateien und Rechte, Umgebungsvariablen, Ein- und Ausgabe verketten, die Kommandozeile als Werkzeug
- Voraussetzungen: Kapitel @quelltext-zur-maschine
- Übung: Die Systemaufrufe des ersten Programms mitlesen und die Stelle finden, an der es seine Datei öffnet
- Diagramme: systemaufruf.svg zeigt die Grenze zwischen Programm und Kern, weil dort Rechte geprüft werden
- Umfang: 14 Seiten

### Mehreres zugleich
- Datei: chapters/gleichzeitigkeit/content/gleichzeitigkeit.md
- Lernziel: Der Leser kann einen Wettlauf zwischen zwei Abläufen herbeiführen, erklären und beheben.
- Inhalte: Prozesse und Threads, Wettlauf, Sperre, Verklemmung, asynchrone Abläufe, wann es sich lohnt
- Voraussetzungen: Kapitel @betriebssystem
- Übung: Zwei Ausleihen desselben Geräts gleichzeitig starten, bis eine verloren geht; dann beheben und den Versuch wiederholen
- Diagramme: wettlauf.svg zeigt zwei Abläufe auf einer Zeitachse, weil der Fehler nur in der Reihenfolge steckt
- Umfang: 14 Seiten

### Programme reden miteinander
- Datei: chapters/programme-im-netz/content/programme-im-netz.md
- Lernziel: Der Leser kann eine Webanfrage von Hand stellen und jede Zeile der Antwort erklären.
- Inhalte: Adresse und Port, DNS, TCP in Kürze, HTTP, TLS im Überblick, JSON, Schnittstellen (APIs), was bei Ausfall geschieht
- Voraussetzungen: Kapitel @betriebssystem
- Übung: Einen kleinen HTTP-Dienst schreiben und mit curl ansprechen; danach den Dienst mitten in der Antwort beenden
- Diagramme: anfrage.svg zeigt den Weg einer Anfrage und ihrer Antwort, weil jede Station anders ausfallen kann
- Umfang: 16 Seiten

### Daten, die bleiben
- Datei: chapters/datenbanken/content/datenbanken.md
- Lernziel: Der Leser kann ein kleines Datenmodell entwerfen, in SQL abfragen und erklären, was eine Transaktion garantiert.
- Inhalte: Warum keine Datei, Tabellen und Schlüssel, SQL, Index, Transaktion, Änderungen am Schema, andere Arten von Datenbanken
- Voraussetzungen: Kapitel @datenstrukturen, @gleichzeitigkeit
- Übung: Die Ausleihe in eine Datenbank umziehen; mitten im Schreiben abbrechen und zeigen, dass nichts Halbes bleibt
- Diagramme: datenmodell.svg zeigt Geräte, Mitglieder und Ausleihen mit ihren Beziehungen, weil sie sich als Text schlecht überblicken lassen
- Umfang: 18 Seiten

### Eine Webanwendung von vorn bis hinten
- Datei: chapters/webanwendung/content/webanwendung.md
- Lernziel: Der Leser kann eine kleine Webanwendung bauen und zu jeder Zeile sagen, ob sie im Browser oder auf dem Server läuft.
- Inhalte: HTML, CSS und JavaScript im Überblick, Server und Browser, Formulare, Sitzung und Anmeldung, Eingaben nie vertrauen
- Voraussetzungen: Kapitel @programme-im-netz, @datenbanken
- Übung: Die Ausleihe bekommt eine Weboberfläche; die Prüfung im Browser umgehen und zeigen, dass der Server trotzdem ablehnt
- Diagramme: browser-und-server.svg zeigt, welcher Teil wo läuft, weil man es dem Quelltext nicht ansieht
- Umfang: 18 Seiten

**Teil III: Das Handwerk**

### Code für den Nächsten
- Datei: chapters/lesbarer-code/content/lesbarer-code.md
- Lernziel: Der Leser kann ein unverständliches Programm in kleinen Schritten lesbar machen, ohne sein Verhalten zu ändern.
- Inhalte: Namen, kleine Funktionen, Kommentare, die das Warum nennen, Einheitlichkeit, Umbau in Schritten (Refactoring)
- Voraussetzungen: Kapitel @bausteine
- Übung: Ein altes Skript umbauen und nach jedem Schritt zeigen, dass die Ausgabe gleich bleibt
- Diagramme: keine, weil der Quelltext selbst das Beispiel ist
- Umfang: 12 Seiten

### Versionen verwalten mit Git
- Datei: chapters/versionen/content/versionen.md
- Lernziel: Der Leser kann mit Git arbeiten, einen Fehler rückgängig machen und finden, welche Änderung ihn eingeführt hat.
- Inhalte: Was ein Commit wirklich ist, Zweige, Zusammenführen und Konflikte, Pull Request und Durchsicht, gute Commit-Nachrichten
- Voraussetzungen: Kapitel @betriebssystem
- Übung: Einen Konflikt herbeiführen und lösen; mit git bisect die Änderung finden, die einen Test bricht
- Diagramme: commits.svg zeigt Commits und Zweige als Graph, weil die Befehle erst damit verständlich werden
- Umfang: 14 Seiten

### Tests, die etwas beweisen
- Datei: chapters/tests/content/tests.md
- Lernziel: Der Leser kann Tests schreiben, die bei einem echten Fehler rot werden, und das zeigen.
- Inhalte: Was ein Test beweist und was nicht, Arten von Tests, Grenzfälle, Ersatzobjekte, Abdeckung, Tests zuerst
- Voraussetzungen: Kapitel @lesbarer-code, @versionen
- Übung: Tests für die Ausleihe schreiben; dann absichtlich Fehler einbauen und zählen, wie viele die Tests finden
- Diagramme: testarten.svg zeigt, wie viel vom Programm jede Art von Test berührt, weil daraus Tempo und Aussagekraft folgen
- Umfang: 16 Seiten

### Fehler finden
- Datei: chapters/fehlersuche/content/fehlersuche.md
- Lernziel: Der Leser kann einen Fehler planmäßig eingrenzen, statt zu raten, und belegt die Ursache.
- Inhalte: Nachstellen, Vermutung und Versuch, Halbieren, Debugger, Protokolle, Messen statt Ahnen, der Test zum Fehler
- Voraussetzungen: Kapitel @tests
- Übung: Einen vorbereiteten Fehler suchen und Buch über Vermutung, Versuch und Ergebnis führen
- Diagramme: eingrenzen.svg zeigt den Kreislauf aus Vermutung und Versuch, weil Ungeübte ihn an derselben Stelle verlassen
- Umfang: 12 Seiten

### Entwerfen: Teile und Grenzen
- Datei: chapters/entwurf/content/entwurf.md
- Lernziel: Der Leser kann ein Programm so aufteilen, dass eine absehbare Änderung nur einen Teil trifft.
- Inhalte: Module und Schnittstellen, Kopplung, Objekte und Funktionen als zwei Denkweisen, Schichten, Monolith und Dienste, Entscheidungen festhalten
- Voraussetzungen: Kapitel @tests, @webanwendung
- Übung: Die Ausleihe soll zusätzlich Mails verschicken; vorher vorhersagen, welche Dateien sich ändern, danach vergleichen
- Diagramme: grenzen.svg zeigt die Teile der Ausleihe und ihre Abhängigkeiten, weil unerwünschte Pfeile dort auffallen
- Umfang: 16 Seiten

### Fremder und alter Code
- Datei: chapters/fremder-code/content/fremder-code.md
- Lernziel: Der Leser kann sich in ein fremdes Projekt einarbeiten und über eine fremde Bibliothek begründet entscheiden.
- Inhalte: Lesen mit einer Frage, Bibliotheken auswählen, Versionen und Updates, Lizenzen, Altsysteme ändern, ohne sie zu brechen
- Voraussetzungen: Kapitel @entwurf, @fehlersuche
- Übung: In einem freien Projekt die Stelle finden, die eine bestimmte Meldung ausgibt, und den Weg dorthin aufschreiben
- Diagramme: keine, weil jedes Projekt anders aussieht
- Umfang: 12 Seiten

### Programme, die Angriffe aushalten
- Datei: chapters/sichere-programme/content/sichere-programme.md
- Lernziel: Der Leser kann in eigenem Code fremde Eingaben und Geheimnisse sicher behandeln und das nachweisen.
- Inhalte: Wem ein Programm vertraut, SQL-Injection und Ausgabe im Browser, Passwörter speichern, Geheimnisse außerhalb des Quelltexts, Schwachstellen in Bibliotheken
- Voraussetzungen: Kapitel @webanwendung, @tests
- Übung: Eine eingebaute Lücke in der eigenen Übungsanwendung mit einem Test sichtbar machen, schließen und den Test wiederholen
- Diagramme: vertrauen.svg zeigt, an welchen Stellen fremde Daten hereinkommen, weil dort geprüft werden muss
- Umfang: 14 Seiten

**Teil IV: Ideen schnell umsetzen**

### Von der Idee zum ersten Schnitt
- Datei: chapters/idee-zuschneiden/content/idee-zuschneiden.md
- Lernziel: Der Leser kann eine Idee auf eine erste Fassung zuschneiden, die in Tagen fertig ist und eine Frage beantwortet.
- Inhalte: Für wen und wozu, die kleinste nützliche Fassung, was bewusst fehlt, bauen oder fertig nehmen, woran man den Erfolg misst
- Voraussetzungen: Kapitel @entwurf
- Übung: Eine eigene Idee auf einer Seite beschreiben und streichen, bis sie an ein Wochenende passt
- Diagramme: erster-schnitt.svg zeigt eine dünne Scheibe durch alle Schichten, weil viele stattdessen eine Schicht fertig bauen
- Umfang: 10 Seiten

### Was ein Sprachmodell tut
- Datei: chapters/ki-verstehen/content/ki-verstehen.md
- Lernziel: Der Leser kann erklären, wie ein Sprachmodell Text erzeugt, und vorhersagen, wo es sich irrt.
- Inhalte: Token und Wahrscheinlichkeit, Training und Kontext, warum Modelle Dinge erfinden, Werkzeuge und Suche, Kosten, Daten und Urheberrecht
- Voraussetzungen: Kapitel @algorithmen, @programme-im-netz
- Übung: Einem Modell zehn Fragen stellen, vorher tippen, welche es falsch beantwortet, und jede Antwort nachprüfen
- Diagramme: naechstes-token.svg zeigt die Auswahl des nächsten Tokens, weil sich viele Eigenheiten daraus erklären
- Umfang: 14 Seiten

### Mit KI programmieren
- Datei: chapters/mit-ki-programmieren/content/mit-ki-programmieren.md
- Lernziel: Der Leser kann mit einem KI-Assistenten eine Funktion bauen lassen und selbst belegen, dass sie stimmt.
- Inhalte: Auftrag mit Ziel, Material und Abnahme, kleine Schritte, Tests als Vertrag, Durchsicht von erzeugtem Code, wann man selbst schreibt
- Voraussetzungen: Kapitel @ki-verstehen, @tests, @versionen
- Übung: Dieselbe Funktion einmal selbst und einmal mit KI schreiben; Zeit, Fehler und Verständnis vergleichen
- Diagramme: auftrag-und-pruefung.svg zeigt den Kreislauf aus Auftrag, Ergebnis und Prüfung, weil die Prüfung sonst wegfällt
- Umfang: 16 Seiten

### Agenten, die selbst arbeiten
- Datei: chapters/ki-agenten/content/ki-agenten.md
- Lernziel: Der Leser kann einem Agenten eine größere Aufgabe übergeben, seine Rechte begrenzen und das Ergebnis abnehmen.
- Inhalte: Vom Chat zum Agenten, Anweisungen im Repository, Rechte und abgeschottete Umgebung, mehrere Aufgaben nebeneinander, untergeschobene Anweisungen
- Voraussetzungen: Kapitel @mit-ki-programmieren, @sichere-programme
- Übung: Einen Agenten eine Änderung an der Ausleihe als Pull Request bauen lassen; vorher festlegen, was er nicht darf, und das prüfen
- Diagramme: agentenschleife.svg zeigt Modell, Werkzeuge und Grenzen, weil Rechte an den Werkzeugen hängen
- Umfang: 16 Seiten

### Container: läuft überall gleich
- Datei: chapters/container/content/container.md
- Lernziel: Der Leser kann ein Programm samt Umgebung in ein Image packen, das auf einem anderen Rechner genauso läuft.
- Inhalte: Was ein Container ist und was nicht, Image und Schichten, Containerfile, Daten außerhalb des Containers, mehrere Container zusammen
- Voraussetzungen: Kapitel @betriebssystem, @webanwendung
- Übung: Die Ausleihe in ein Image packen, den Container löschen und zeigen, dass die Daten noch da sind
- Diagramme: schichten.svg zeigt die Schichten eines Images, weil ihre Reihenfolge über Bauzeit und Größe entscheidet
- Umfang: 14 Seiten

### Die Cloud verstehen
- Datei: chapters/cloud/content/cloud.md
- Lernziel: Der Leser kann für ein Vorhaben passende Cloud-Dienste wählen und die monatlichen Kosten vorher schätzen.
- Inhalte: Was man mietet, vom Server bis zur Funktion ohne Server, verwaltete Datenbank, Rechte, Kosten und Obergrenzen, Ort der Daten, Wechsel des Anbieters
- Voraussetzungen: Kapitel @container, @programme-im-netz
- Übung: Die Ausleihe öffentlich betreiben, eine Kostengrenze setzen, danach alles löschen und prüfen, dass nichts weiterläuft
- Diagramme: wer-macht-was.svg zeigt, was der Anbieter und was man selbst betreibt, weil daran Preis und Aufwand hängen
- Umfang: 18 Seiten

### Automatisch ausliefern
- Datei: chapters/ausliefern/content/ausliefern.md
- Lernziel: Der Leser kann jede Änderung automatisch testen und ausliefern lassen und eine schlechte zurücknehmen.
- Inhalte: Pipeline, Infrastruktur als Code, Testumgebung, schrittweises Ausliefern, Rückweg, Änderungen an der Datenbank
- Voraussetzungen: Kapitel @versionen, @tests, @cloud
- Übung: Eine fehlerhafte Änderung einreichen und zeigen, dass die Pipeline sie aufhält; dann eine ausgelieferte zurücknehmen
- Diagramme: pipeline.svg zeigt die Stationen vom Commit bis zum Betrieb mit den Stellen, an denen sie anhält
- Umfang: 14 Seiten

### Betreiben und beobachten
- Datei: chapters/betreiben/content/betreiben.md
- Lernziel: Der Leser erfährt von einem Ausfall vor seinen Nutzern und kann die Ursache in den Aufzeichnungen finden.
- Inhalte: Protokolle, Messwerte und Spuren, sinnvolle Alarme, Datensicherung und Wiederherstellung, Kosten im Blick, Lehren aus Störungen
- Voraussetzungen: Kapitel @ausliefern, @fehlersuche
- Übung: Die Ausleihe absichtlich ausfallen lassen und messen, wie lange es bis zum Alarm dauert; eine Sicherung zurückspielen
- Diagramme: keine, bis die Werkzeuge feststehen
- Umfang: 14 Seiten

### KI als Teil des Programms
- Datei: chapters/ki-im-produkt/content/ki-im-produkt.md
- Lernziel: Der Leser kann ein Sprachmodell in ein eigenes Programm einbauen und messen, wie oft es richtig liegt.
- Inhalte: Modell über eine Schnittstelle aufrufen, strukturierte Antworten, eigene Dokumente einbeziehen, Bewertung mit Beispielen, Ausfall, Kosten und Datenschutz
- Voraussetzungen: Kapitel @ki-agenten, @cloud
- Übung: Die Ausleihe beantwortet Fragen in normaler Sprache; mit zwanzig Beispielen messen, wie viele Antworten stimmen
- Diagramme: ki-im-ablauf.svg zeigt, wo das Modell sitzt und wo gewöhnlicher Code prüft, weil dazwischen die Verantwortung liegt
- Umfang: 16 Seiten

### Eine Idee, ein Wochenende
- Datei: chapters/ein-wochenende/content/ein-wochenende.md
- Lernziel: Der Leser hat eine eigene Idee gebaut, veröffentlicht und einem Menschen gezeigt, der sie benutzt.
- Inhalte: Der ganze Weg an einem neuen Beispiel: zuschneiden, entwerfen, mit KI bauen, prüfen, ausliefern, beobachten; was danach kommt
- Voraussetzungen: Kapitel @idee-zuschneiden bis @ki-im-produkt
- Übung: Die eigene Idee aus Kapitel @idee-zuschneiden umsetzen und das Ergebnis mit dem ersten Blatt vergleichen
- Diagramme: zeitplan.svg zeigt die Stunden des Wochenendes, weil Ungeübte das Prüfen und Ausliefern unterschätzen
- Umfang: 14 Seiten

### Glossar
- Datei: chapters/glossar/content/glossar.md
- Lernziel: Der Leser kann jeden Begriff in einem Satz erklären und die Fundstelle im Buch finden.
- Inhalte: alle Begriffe des Buchs mit englischer Entsprechung, Erklärung und Kapitelverweis
- Voraussetzungen: keine
- Übung: Selbsttest mit leicht verwechselbaren Begriffspaaren, nach Teilen geordnet
- Diagramme: keine, weil eine Begriffsliste dadurch nicht klarer wird
- Umfang: 10 Seiten

**Geschätzter Gesamtumfang: 434 Seiten**, nur zur Information.

## 2. Abdeckung der Pflichtinhalte

| Pflichtinhalt | Kapitel |
|---|---|
| Programmieren ohne Vorkenntnisse | @erstes-programm, @bausteine |
| Wie Daten im Rechner liegen | @zahlen-und-text, @speicher, @datenstrukturen |
| Laufzeit schätzen und messen | @datenstrukturen, @algorithmen, @quelltext-zur-maschine |
| Betriebssystem und Netz | @betriebssystem, @gleichzeitigkeit, @programme-im-netz |
| Datenbanken und SQL | @datenbanken |
| Webanwendungen | @webanwendung |
| Lesbarer Code und Entwurf | @lesbarer-code, @entwurf |
| Git und Zusammenarbeit | @versionen, @fremder-code |
| Tests und Fehlersuche | @tests, @fehlersuche |
| Sicherheit im eigenen Code | @sichere-programme, dazu @webanwendung und @ki-agenten |
| Von der Idee zur ersten Fassung | @idee-zuschneiden, @ein-wochenende |
| KI verstehen und zum Programmieren nutzen | @ki-verstehen, @mit-ki-programmieren, @ki-agenten |
| KI im eigenen Programm | @ki-im-produkt |
| Cloud und Container | @container, @cloud |
| Ausliefern und Betrieb | @ausliefern, @betreiben |
| Glossar | @glossar |

## 3. Entscheidungen

Von Ralf vorgegeben:

1. **Aufbau:** erst solides Wissen über Programmieren und darüber, wie die Dinge funktionieren, dann Ideen schnell umsetzen mit Cloud und KI.
2. **Repository:** gleicher Aufbau wie beim Security Book.

Vorläufig angenommen, leicht zu ändern:

3. **Titel:** „Art of Coding“, nach dem Namen des Projekts.
4. **Sprache des Buchs:** Deutsch mit der Anrede „du“, wie im Security Book.
5. **Leser:** Menschen, die ernsthaft programmieren lernen wollen, und solche, die schon programmieren und verstehen wollen, was darunter geschieht. Teil I beginnt ohne Vorkenntnisse.
6. **Sprache der Beispiele:** Python. C erscheint nur dort, wo man Speicher und Maschine sehen soll, dazu SQL und im Browser JavaScript.
7. **Durchgehendes Beispiel:** die Ausleihe, eine Liste, mit der ein Verein Werkzeug verleiht. Sie wächst vom Skript zur Webanwendung in der Cloud.
8. **Cloud und KI:** Erklärungen gelten für alle Anbieter, die Übungen zeigen je einen. Welche das sind, ist offen.
9. **Umfang:** kein Seitenlimit.

## 4. Werkzeuge

Versionen, Systeme und Lizenzen werden beim Schreiben des jeweiligen Kapitels geprüft und dann hier ergänzt.

| Werkzeug | Gruppe | Zweck | Systeme | Lizenz | Kapitel |
|---|---|---|---|---|---|
| Python | Sprache | Hauptsprache der Beispiele | [PRÜFEN] | [PRÜFEN] | ab @erstes-programm |
| C-Compiler (gcc oder clang) | Sprache | Speicher und Maschinenbefehle zeigen | [PRÜFEN] | [PRÜFEN] | @speicher, @quelltext-zur-maschine |
| strace | Analyse | Systemaufrufe mitlesen | Linux; anderswo Ersatz [PRÜFEN] | [PRÜFEN] | @betriebssystem |
| curl | Analyse | Webanfragen von Hand stellen | [PRÜFEN] | [PRÜFEN] | @programme-im-netz |
| SQLite | Daten | Datenbank ohne eigenen Server | [PRÜFEN] | [PRÜFEN] | @datenbanken |
| Git | Handwerk | Versionen verwalten | [PRÜFEN] | [PRÜFEN] | @versionen |
| pytest | Handwerk | Tests ausführen | [PRÜFEN] | [PRÜFEN] | @tests |
| Podman | Betrieb | Container bauen und starten | [PRÜFEN] | [PRÜFEN] | @container |
| KI-Assistent und Agent | KI | Code erzeugen und ändern | offen | offen | @mit-ki-programmieren, @ki-agenten, @ki-im-produkt |
| Cloud-Anbieter | Betrieb | Öffentlich betreiben | offen | offen | @cloud, @ausliefern, @betreiben |
