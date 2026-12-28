# Buchplan: Art of Coding

Stand: 28. Dezember 2026. Die Leitlinien stehen fest, die einzelnen Kapitel sind ein **Vorschlag**. Was Ralf entschieden hat und was noch leicht zu ändern ist, steht in [Abschnitt 3](#3-entscheidungen). `[PRÜFEN]` heißt: Version, Lizenz oder Eigenschaft habe ich nicht an einer Quelle geprüft.

Der Weg durch das Buch: Teil I ist für Einsteiger und endet mit einer Suche, die ohne Cloud und ohne KI-Dienst nützlich ist. Teil II ist für Fortgeschrittene und macht daraus einen Dienst im Netz. Teil III ist für Erfahrene und bringt ihn mit KI und Cloud schnell zu anderen Menschen.

Kapitel und Abschnitte stehen hier ohne Nummern. `@speicher` meint das Kapitel in `chapters/speicher/`. Die drei Teile stehen schon in `chapters/order.txt`. Ein Kapitel kommt dort erst hinzu, wenn es geschrieben ist. Bis dahin gilt die Reihenfolge hier. „Security Book“ meint `IT-Sicherheit für das eigene Netz`, der Name in Klammern ist das Kapitel in [rbe/security-book](https://github.com/rbe/security-book).

### So wächst das Gedächtnis

| Teil | Was am Ende da ist | Sprachen | Rolle der KI beim Lernen |
|---|---|---|---|
| I | `merk`, ein Programm für die Kommandozeile, das eigene Notizen und Dokumente durchsucht | Python, dazu ein Baustein in Rust | erklärt Code und Fehler, der Leser schreibt selbst |
| II | ein Dienst mit Datenbank, Suchseite und Anmeldung für mehrere Menschen | Go, dazu Python und Rust | schreibt Code, den der Leser prüft |
| III | ein Dienst in der Cloud, der Fragen beantwortet und seine Quellen nennt | alle drei | Agenten bauen ganze Funktionen, der Leser nimmt sie ab |

## 1. Kapitelplan

**Teil I: Programmieren von Grund auf**

### Das erste Programm
- Datei: chapters/erstes-programm/content/erstes-programm.md
- Lernziel: Der Leser kann dasselbe kleine Programm in drei Sprachen starten und erklären, was zwischen dem Start und der Ausgabe geschieht.
- Inhalte: Text wird zu Handlung, Interpreter und Übersetzer, Eingabe und Ausgabe, Fehlermeldungen lesen, Einrichten der Arbeitsumgebung, wofür jede der drei Sprachen gut ist
- Voraussetzungen: keine
- Sprachen: Python führt; dasselbe Programm in Go und Rust daneben
- Gedächtnis: `merk` nimmt eine Notiz entgegen und legt sie in eine Textdatei
- Security Book: „Schlüssel und Zertifikate im Betrieb“ (`schluessel-und-zertifikate`), ein heruntergeladenes Programm erst prüfen, dann starten
- Übung: Vorhersagen, was das Programm bei einer leeren Eingabe tut, und es in allen drei Sprachen nachprüfen
- Diagramme: vom-text-zur-ausgabe.svg zeigt die Stationen vom Quelltext zum Bildschirm für Interpreter und Übersetzer, weil man davon nur Anfang und Ende sieht
- Umfang: 14 Seiten

### Die Bausteine jeder Sprache
- Datei: chapters/bausteine/content/bausteine.md
- Lernziel: Der Leser kann eine Aufgabe mit Werten, Bedingungen, Schleifen und Funktionen lösen und erkennt die Bausteine in allen drei Sprachen wieder.
- Inhalte: Werte und Namen, Typen, Bedingungen, Schleifen, Funktionen, Gültigkeitsbereich, Eingaben prüfen
- Voraussetzungen: Kapitel @erstes-programm
- Sprachen: Python führt; Go und Rust zeigen, was sich durch feste Typen ändert
- Gedächtnis: `merk` zeigt alle Notizen an und findet die mit einem bestimmten Wort
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), Prüfen: nur annehmen, was erwartet wird
- Übung: Die Suche als Funktion schreiben; einen Fall, der gelingt, und einen, der scheitern muss
- Diagramme: aufruf.svg zeigt, wohin ein Funktionsaufruf springt und was er zurückbringt, weil der Text nur untereinander steht
- Umfang: 16 Seiten

### Die KI als Lernhilfe
- Datei: chapters/ki-als-lernhilfe/content/ki-als-lernhilfe.md
- Lernziel: Der Leser kann sich Code und Fehlermeldungen von einer KI erklären lassen und findet heraus, ob die Erklärung stimmt.
- Inhalte: Gute Fragen stellen, Fehlermeldungen erklären lassen, sich abfragen lassen, Erklärungen durch Ausprobieren prüfen, warum man den Code hier noch selbst schreibt, was man nicht hineinkopiert
- Voraussetzungen: Kapitel @bausteine
- Sprachen: Python führt; die KI übersetzt eine bekannte Funktion nach Go und Rust, der Leser prüft sie
- Gedächtnis: `merk` bleibt ohne KI; die KI erklärt nur seinen Code
- Security Book: „Was andere über dich wissen“ (`andere-wissen`), was mit Eingaben an einen KI-Dienst geschieht
- Übung: Drei Erklärungen einer KI zum eigenen Programm durch einen Versuch bestätigen oder widerlegen
- Diagramme: keine, weil Gespräch und Versuch das Beispiel sind
- Umfang: 10 Seiten

### Zahlen und Text im Rechner
- Datei: chapters/zahlen-und-text/content/zahlen-und-text.md
- Lernziel: Der Leser kann erklären, warum 0,1 + 0,2 nicht genau 0,3 ergibt und warum Umlaute kaputtgehen, und vermeidet beides.
- Inhalte: Bits und Bytes, Ganzzahlen und Überlauf, Gleitkommazahlen, Unicode und UTF-8, Datum und Zeitzone, ähnlich aussehende Zeichen
- Voraussetzungen: Kapitel @bausteine
- Sprachen: Python führt; Überlauf in C, Go und Rust im Vergleich
- Gedächtnis: Notizen mit Umlauten und Datum werden richtig gelesen, gefunden und sortiert
- Security Book: „Die Mail, die es eilig hat“ (`eilige-mail`), eine Adresse kann richtig aussehen und falsch sein
- Übung: Eine Datei mit Umlauten falsch und richtig einlesen; zwei gleich aussehende Wörter finden, die der Rechner für verschieden hält
- Diagramme: ein-byte.svg zeigt dasselbe Byte als Zahl, Zeichen und Farbe, weil erst die Deutung den Unterschied macht
- Umfang: 14 Seiten

### Dateien, und was schiefgehen kann
- Datei: chapters/dateien-und-fehler/content/dateien-und-fehler.md
- Lernziel: Der Leser kann Dateien so lesen und schreiben, dass bei einem Fehler nichts verloren geht und die Meldung weiterhilft.
- Inhalte: Pfade und Ordner, Lesen und Schreiben, Ausnahmen in Python, Fehlerwerte in Go, Result in Rust, sicher ersetzen statt überschreiben
- Voraussetzungen: Kapitel @zahlen-und-text
- Sprachen: Python führt; Go und Rust geben Fehler als Werte zurück, und Rust lässt sie nicht übersehen
- Gedächtnis: `merk` liest einen ganzen Ordner mit Notizen und Dokumenten
- Security Book: „Der Tag, an dem die Fotos weg sind“ (`fotos-weg`), ein Abgleich ist keine Sicherung; „Webanwendungen und OWASP“ (`owasp`), A10, der falsche Umgang mit Ausnahmefällen
- Übung: Das Schreiben mittendrin abbrechen und zeigen, dass die alte Fassung noch da ist
- Diagramme: sicher-ersetzen.svg zeigt die Reihenfolge beim Ersetzen einer Datei, weil nur ein Zeitpunkt gefährlich ist
- Umfang: 14 Seiten

### Wo die Daten liegen
- Datei: chapters/speicher/content/speicher.md
- Lernziel: Der Leser kann drei typische Speicherfehler in C herbeiführen, erklären und zeigen, wie Rust sie schon beim Übersetzen verhindert.
- Inhalte: Adressen, Stapel und Halde, Wert und Verweis; Pufferüberlauf, Zugriff nach der Freigabe und doppelte Freigabe in C; Besitz und Ausleihe (borrowing) in Rust als Antwort; Speicherbereinigung in Python und Go als anderer Weg
- Voraussetzungen: Kapitel @bausteine, @dateien-und-fehler
- Sprachen: C zeigt das Problem, Rust direkt daneben die Lösung; Python und Go zum Vergleich
- Gedächtnis: Der Zerleger, der Notizen in Wörter teilt, stürzt in C bei einem langen Wort ab und wird in Rust neu geschrieben
- Security Book: „Häufige Angriffe verstehen“ (`haeufige-angriffe`), der Pufferüberlauf als Angriff
- Übung: Zu jedem Fehler erst das Speicherbild zeichnen, dann das C-Programm mit einem Prüfwerkzeug starten, dann die Meldung des Rust-Übersetzers lesen
- Diagramme: stapel-und-halde.svg zeigt den Speicher vor und nach der Freigabe, weil der Zustand im Quelltext unsichtbar ist
- Umfang: 20 Seiten

### Daten ordnen
- Datei: chapters/datenstrukturen/content/datenstrukturen.md
- Lernziel: Der Leser kann für eine Aufgabe eine passende Datenstruktur wählen und die Wahl mit einer Messung begründen.
- Inhalte: Liste, Stapel und Warteschlange, Hashtabelle, Baum, Graph, der umgekehrte Index, Zugriff über die Grenze hinaus in allen Sprachen
- Voraussetzungen: Kapitel @speicher
- Sprachen: Python führt; Go und Rust bei Hashtabelle und Zugriffen außerhalb der Grenzen
- Gedächtnis: Ein Index sagt zu jedem Wort, in welchen Notizen es steht
- Security Book: „Kryptografie verstehen und anwenden“ (`kryptografie`), die Hashfunktion als Fingerabdruck, und warum die der Hashtabelle dafür nicht taugt
- Übung: Suche mit und ohne Index; erst schätzen, dann bei drei Größen messen
- Diagramme: index.svg zeigt den Weg vom Wort zu den Notizen, weil daraus folgt, warum die Zahl der Notizen kaum zählt
- Umfang: 16 Seiten

### Rechenwege und ihr Preis
- Datei: chapters/algorithmen/content/algorithmen.md
- Lernziel: Der Leser kann abschätzen, wie die Laufzeit eines Programms mit der Datenmenge wächst, und das messen.
- Inhalte: Suchen und Sortieren, Rekursion, Wachstum und O-Notation, wann es egal ist, Treffer bewerten, fertige Verfahren statt eigener
- Voraussetzungen: Kapitel @datenstrukturen
- Sprachen: Python führt; derselbe Rechenweg in Go und Rust zeigt, was die Sprache ausmacht und was nicht
- Gedächtnis: `merk` ordnet die Treffer, die besten stehen oben
- Security Book: „Ein Passwort für alles“ (`ein-passwort`), warum ein längeres Passwort das Raten unbezahlbar macht
- Übung: Ein langsames Programm finden, schätzen, beschleunigen und den Gewinn messen
- Diagramme: wachstum.svg zeigt vier Wachstumskurven, weil kleine Datenmengen den Unterschied verbergen
- Umfang: 14 Seiten

### Tests, die etwas beweisen
- Datei: chapters/erste-tests/content/erste-tests.md
- Lernziel: Der Leser kann Tests schreiben, die bei einem echten Fehler rot werden, und das zeigen.
- Inhalte: Was ein Test beweist und was nicht, Erwartung zuerst, Grenzfälle, Gegenprobe, Testwerkzeuge der drei Sprachen
- Voraussetzungen: Kapitel @algorithmen
- Sprachen: Python führt; derselbe Test in Go und Rust
- Gedächtnis: Eine kleine Sammlung mit bekannten Antworten prüft die Suche
- Security Book: „Angriffe im Labor simulieren“ (`angriffe-simulieren`), mit einer Behauptung beginnen und sie prüfen
- Übung: Absichtlich Fehler in `merk` einbauen und zählen, wie viele die Tests finden
- Diagramme: testarten.svg zeigt, wie viel vom Programm jede Art von Test berührt, weil daraus Tempo und Aussagekraft folgen
- Umfang: 14 Seiten

### Versionen verwalten mit Git
- Datei: chapters/versionen/content/versionen.md
- Lernziel: Der Leser kann mit Git arbeiten, einen Fehler rückgängig machen und finden, welche Änderung ihn eingeführt hat.
- Inhalte: Was ein Commit wirklich ist, Zweige, Zusammenführen und Konflikte, Pull Request und Durchsicht, was nie ins Repository gehört
- Voraussetzungen: Kapitel @erste-tests
- Sprachen: keine führt; Git behandelt alle gleich
- Gedächtnis: Der Quelltext bekommt eine Geschichte; die eigenen Notizen bleiben draußen
- Security Book: „Kryptografie verstehen und anwenden“ (`kryptografie`), Hashfunktion und digitale Signatur, die beide in Commits stecken
- Übung: Einen Konflikt herbeiführen und lösen; mit git bisect die Änderung finden, die einen Test bricht
- Diagramme: commits.svg zeigt Commits und Zweige als Graph, weil die Befehle erst damit verständlich werden
- Umfang: 14 Seiten

**Teil II: Vom Programm zum Dienst**

### Vom Quelltext zur Maschine
- Datei: chapters/quelltext-zur-maschine/content/quelltext-zur-maschine.md
- Lernziel: Der Leser kann den Weg vom Quelltext bis zum Prozessorbefehl beschreiben und erklären, warum zwei gleichwertige Programme verschieden schnell sind.
- Inhalte: Übersetzer, Interpreter und JIT, Maschinenbefehle, Register, Zwischenspeicher des Prozessors, wie eine Sprache die andere aufruft, was `unsafe` in Rust bedeutet
- Voraussetzungen: Kapitel @speicher, @algorithmen
- Sprachen: Rust führt; C für den Blick auf die Befehle, Python ruft Rust auf
- Gedächtnis: Python benutzt den Zerleger aus Rust; der Gewinn wird gemessen
- Security Book: „Häufige Angriffe verstehen“ (`haeufige-angriffe`), was das Betriebssystem gegen den Pufferüberlauf tut und wo das endet
- Übung: Eine kleine Funktion übersetzen und ihre Befehle lesen; dieselbe Suche in Python und mit Rust messen
- Diagramme: uebersetzung.svg stellt Übersetzer, Interpreter und JIT nebeneinander, weil die drei Wege oft verwechselt werden
- Umfang: 16 Seiten

### Was das Betriebssystem für dich tut
- Datei: chapters/betriebssystem/content/betriebssystem.md
- Lernziel: Der Leser kann einem laufenden Programm zusehen und erklären, welche Dateien, Rechte und Prozesse es benutzt.
- Inhalte: Prozess, Systemaufruf, Dateien und Rechte, Umgebungsvariablen, Dienste, die Kommandozeile als Werkzeug
- Voraussetzungen: Kapitel @quelltext-zur-maschine
- Sprachen: Go führt; Python und Rust beim Vergleich der Systemaufrufe
- Gedächtnis: Ein kleiner Dienst in Go bemerkt neue Notizen von selbst
- Security Book: „Server härten“ (`systeme-haerten`), Angriffsfläche und minimale Rechte; „Dienste und Container einsperren“ (`dienste-einsperren`), einem Dienst nur geben, was er braucht
- Übung: Dem Dienst alle Rechte nehmen, die er nicht braucht; zeigen, dass er noch arbeitet und eine fremde Datei nicht lesen kann
- Diagramme: systemaufruf.svg zeigt die Grenze zwischen Programm und Kern, weil dort Rechte geprüft werden
- Umfang: 16 Seiten

### Mehreres zugleich
- Datei: chapters/gleichzeitigkeit/content/gleichzeitigkeit.md
- Lernziel: Der Leser kann einen Wettlauf zwischen zwei Abläufen herbeiführen, erklären und beheben.
- Inhalte: Prozesse und Threads, Goroutinen und Kanäle, Wettlauf, Sperre, Verklemmung, warum Rust den Datenwettlauf beim Übersetzen ablehnt, Grenzen für gleichzeitige Arbeit
- Voraussetzungen: Kapitel @betriebssystem
- Sprachen: Go führt; C zeigt den Datenwettlauf, Rust verhindert ihn, Python zeigt asynchrone Abläufe
- Gedächtnis: Viele Dokumente werden gleichzeitig eingelesen
- Security Book: „Häufige Angriffe verstehen“ (`haeufige-angriffe`), Überlastung als Angriff auf die Erreichbarkeit
- Übung: Zwei Abläufe denselben Index ändern lassen, bis ein Eintrag verloren geht; dann beheben und den Versuch wiederholen
- Diagramme: wettlauf.svg zeigt zwei Abläufe auf einer Zeitachse, weil der Fehler nur in der Reihenfolge steckt
- Umfang: 16 Seiten

### Programme reden miteinander
- Datei: chapters/programme-im-netz/content/programme-im-netz.md
- Lernziel: Der Leser kann eine Webanfrage von Hand stellen und jede Zeile der Antwort erklären.
- Inhalte: Adresse und Port, DNS, TCP in Kürze, HTTP, TLS im Überblick, JSON, Schnittstellen (APIs), Zeitgrenzen und Ausfälle
- Voraussetzungen: Kapitel @betriebssystem
- Sprachen: Go führt; Python fragt an, Rust liest dieselbe Antwort
- Gedächtnis: Das Gedächtnis antwortet über das Netz, zuerst nur auf dem eigenen Rechner
- Security Book: „Netzwerk und Kommandozeile“ (`netzwerk-und-kommandozeile`), Schichten, Adressen und Ports; „Netzverkehr analysieren“ (`netzverkehr-analysieren`), was ein Lauscher sieht
- Übung: Den Dienst mit curl ansprechen und die Anfrage mitschneiden; danach den Dienst mitten in der Antwort beenden
- Diagramme: anfrage.svg zeigt den Weg einer Anfrage und ihrer Antwort, weil jede Station anders ausfallen kann
- Umfang: 16 Seiten

### Daten, die bleiben
- Datei: chapters/datenbanken/content/datenbanken.md
- Lernziel: Der Leser kann ein kleines Datenmodell entwerfen, in SQL abfragen und erklären, was eine Transaktion garantiert.
- Inhalte: Warum keine Datei, Tabellen und Schlüssel, SQL, Index, Transaktion, Änderungen am Schema, Werte nie in den Befehl kleben
- Voraussetzungen: Kapitel @datenstrukturen, @gleichzeitigkeit
- Sprachen: Go führt, dazu SQL; dieselbe Abfrage in Python und Rust
- Gedächtnis: Notizen, Dokumente und Index ziehen in eine Datenbank um
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), SQL-Injection; „Datensicherung, die niemand löschen kann“ (`datensicherung`), Datenbanken sichern und zurückspielen
- Übung: Mitten im Schreiben abbrechen und zeigen, dass nichts Halbes bleibt; danach eine SQL-Injection versuchen, die scheitern muss
- Diagramme: datenmodell.svg zeigt Notizen, Dokumente und Wörter mit ihren Beziehungen, weil sie sich als Text schlecht überblicken lassen
- Umfang: 18 Seiten

### Eine Webanwendung von vorn bis hinten
- Datei: chapters/webanwendung/content/webanwendung.md
- Lernziel: Der Leser kann eine kleine Webanwendung bauen und zu jeder Zeile sagen, ob sie im Browser oder auf dem Server läuft.
- Inhalte: HTML, CSS und JavaScript im Überblick, Server und Browser, Formulare, Sitzung und Anmeldung, sichere Cookies, Bedienung ohne Maus
- Voraussetzungen: Kapitel @programme-im-netz, @datenbanken
- Sprachen: Go führt, dazu JavaScript im Browser; Python und Rust kommen nicht vor
- Gedächtnis: Das Gedächtnis bekommt eine Suchseite mit Anmeldung
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), XSS, CSRF und Cookies; „Ein Passwort für alles“ (`ein-passwort`), Passkeys
- Übung: Eine Notiz mit einem Skript darin speichern und zeigen, dass der Browser sie nur anzeigt; ohne Anmeldung kommt keine Antwort
- Diagramme: browser-und-server.svg zeigt, welcher Teil wo läuft, weil man es dem Quelltext nicht ansieht
- Umfang: 20 Seiten

### Mit KI programmieren
- Datei: chapters/mit-ki-programmieren/content/mit-ki-programmieren.md
- Lernziel: Der Leser kann eine Funktion von einer KI schreiben lassen und selbst belegen, dass sie stimmt.
- Inhalte: Auftrag mit Ziel, Material und Abnahme, kleine Schritte, Tests als Vertrag, Durchsicht von erzeugtem Code, wie viel der Übersetzer in Go und Rust schon ablehnt, wann man selbst schreibt
- Voraussetzungen: Kapitel @ki-als-lernhilfe, @erste-tests, @versionen
- Sprachen: alle drei; dieselbe Aufgabe in Python, Go und Rust zeigt, welche Fehler wann auffallen
- Gedächtnis: Die Einleser für weitere Dateiarten schreibt die KI, der Leser nimmt sie ab
- Security Book: „Schwachstellen und Warnmeldungen“ (`schwachstellen`), fremde Bausteine auf bekannte Lücken prüfen
- Übung: Dieselbe Funktion einmal selbst und einmal mit KI schreiben; Zeit, Fehler und Verständnis vergleichen
- Diagramme: auftrag-und-pruefung.svg zeigt den Kreislauf aus Auftrag, Ergebnis und Prüfung, weil die Prüfung sonst wegfällt
- Umfang: 16 Seiten

### Lesbar schreiben, sauber trennen
- Datei: chapters/entwurf/content/entwurf.md
- Lernziel: Der Leser kann ein Programm so aufteilen, dass eine absehbare Änderung nur einen Teil trifft.
- Inhalte: Namen und kleine Funktionen, Umbau in Schritten (Refactoring), Module und Schnittstellen, Kopplung, Objekte und Funktionen als zwei Denkweisen, Monolith und Dienste, Entscheidungen festhalten
- Voraussetzungen: Kapitel @erste-tests, @webanwendung
- Sprachen: Go führt; Schnittstellen in Python und Rust im Vergleich
- Gedächtnis: Einlesen, Suchen und Anzeigen werden getrennt, damit später eine andere Suche hineinpasst
- Security Book: „Firewalls verstehen und planen“ (`firewalls-planen`), Zonen: trennen, was verschieden viel Vertrauen verdient
- Übung: Vorhersagen, welche Dateien eine neue Art der Suche ändert, sie einbauen und vergleichen
- Diagramme: grenzen.svg zeigt die Teile des Gedächtnisses und ihre Abhängigkeiten, weil unerwünschte Pfeile dort auffallen
- Umfang: 18 Seiten

### Fehler finden
- Datei: chapters/fehlersuche/content/fehlersuche.md
- Lernziel: Der Leser kann einen Fehler planmäßig eingrenzen, statt zu raten, und belegt die Ursache.
- Inhalte: Nachstellen, Vermutung und Versuch, Halbieren, Debugger, Protokolle, zufällige Eingaben (Fuzzing), die KI als zweite Meinung, der Test zum Fehler
- Voraussetzungen: Kapitel @entwurf
- Sprachen: Go führt; je ein typischer Fehler aus Python, C und Rust
- Gedächtnis: Die Suche übersieht eine Notiz, und der Leser findet heraus, warum
- Security Book: „pf betreiben“ (`pf-betreiben`), Fehlersuche mit System; „Netzverkehr analysieren“ (`netzverkehr-analysieren`), eine Störung Schritt für Schritt eingrenzen
- Übung: Einen vorbereiteten Fehler suchen und Buch über Vermutung, Versuch und Ergebnis führen
- Diagramme: eingrenzen.svg zeigt den Kreislauf aus Vermutung und Versuch, weil Ungeübte ihn an derselben Stelle verlassen
- Umfang: 14 Seiten

### Fremder und alter Code
- Datei: chapters/fremder-code/content/fremder-code.md
- Lernziel: Der Leser kann sich in ein fremdes Projekt einarbeiten und über eine fremde Bibliothek begründet entscheiden.
- Inhalte: Lesen mit einer Frage, Bibliotheken auswählen, Paketverwaltung der drei Sprachen, Versionen und Updates, Lizenzen, Altsysteme ändern, ohne sie zu brechen
- Voraussetzungen: Kapitel @entwurf, @fehlersuche
- Sprachen: alle drei bei der Paketverwaltung; altes C als Beispiel für ein Altsystem
- Gedächtnis: Eine fremde Bibliothek liest PDF-Dateien ein, nach begründeter Auswahl
- Security Book: „Häufige Angriffe verstehen“ (`haeufige-angriffe`), der Umweg über den Lieferanten; „Schwachstellen und Warnmeldungen“ (`schwachstellen`), CVE und CVSS lesen
- Übung: Drei Bibliotheken vergleichen und eine wählen; danach ihre Abhängigkeiten auflisten und auf bekannte Lücken prüfen
- Diagramme: abhaengigkeiten.svg zeigt, was eine einzige Bibliothek mitbringt, weil man nur die oberste sieht
- Umfang: 14 Seiten

### Programme, die Angriffe aushalten
- Datei: chapters/sichere-programme/content/sichere-programme.md
- Lernziel: Der Leser kann für das eigene Programm ein Bedrohungsmodell aufstellen und zu jeder Bedrohung einen Test zeigen.
- Inhalte: Vier Fragen an das eigene Programm, Passwörter speichern, Geheimnisse außerhalb des Quelltexts, Zugriff prüfen, Schwachstellen melden und beheben
- Voraussetzungen: Kapitel @webanwendung, @fremder-code
- Sprachen: Go führt; Rust und Python bei Bibliotheken für Kryptografie
- Gedächtnis: Mehrere Menschen benutzen das Gedächtnis, und jeder sieht nur seine Notizen
- Security Book: „Risiken einschätzen“ (`risiken`), das Bedrohungsmodell; „Webanwendungen und OWASP“ (`owasp`), A01, die fehlerhafte Zugriffskontrolle; „Was du testen darfst“ (`erlaubnis`), was man testen darf
- Übung: Als zweiter Nutzer eine fremde Notiz abrufen; den Fehler schließen und den Versuch mit einer eigenen Notiz als Gegenprobe wiederholen
- Diagramme: vertrauen.svg zeigt, an welchen Stellen fremde Daten hereinkommen, weil dort geprüft werden muss
- Umfang: 16 Seiten

**Teil III: Ideen schnell umsetzen**

### Von der Idee zum ersten Schnitt
- Datei: chapters/idee-zuschneiden/content/idee-zuschneiden.md
- Lernziel: Der Leser kann eine Idee auf eine erste Fassung zuschneiden, die in Tagen fertig ist und eine Frage beantwortet.
- Inhalte: Für wen und wozu, die kleinste nützliche Fassung, was bewusst fehlt, bauen oder fertig nehmen, woran man den Erfolg misst, eine KI als Gegenspieler
- Voraussetzungen: Kapitel @entwurf
- Sprachen: keine; die Wahl der Sprache ist Teil der Entscheidung
- Gedächtnis: Der Schritt vom Suchen zum Antworten wird geplant und zugeschnitten
- Security Book: „Datenschutz im Büro“ (`datenschutz`), sieben Grundsätze: nur sammeln, was der Zweck braucht
- Übung: Eine eigene Idee auf einer Seite beschreiben und streichen, bis sie an ein Wochenende passt
- Diagramme: erster-schnitt.svg zeigt eine dünne Scheibe durch alle Schichten, weil viele stattdessen eine Schicht fertig bauen
- Umfang: 10 Seiten

### Was ein Sprachmodell tut
- Datei: chapters/ki-verstehen/content/ki-verstehen.md
- Lernziel: Der Leser kann erklären, wie ein Sprachmodell Text erzeugt, und vorhersagen, wo es sich irrt.
- Inhalte: Token und Wahrscheinlichkeit, Training und Kontext, warum Modelle Dinge erfinden, Modell beim Anbieter oder auf dem eigenen Rechner, Kosten, Daten und Urheberrecht
- Voraussetzungen: Kapitel @algorithmen, @programme-im-netz
- Sprachen: Python führt; ein winziges Wortmodell zum Nachbauen
- Gedächtnis: Ein winziges Wortmodell lernt aus den eigenen Notizen und erfindet neue, sichtbar falsche
- Security Book: „Was andere über dich wissen“ (`andere-wissen`), Fragen an die Maschine; „Datenschutz im Büro“ (`datenschutz`), KI-Dienste im Büro
- Übung: Einem Modell zehn Fragen stellen, vorher tippen, welche es falsch beantwortet, und jede Antwort nachprüfen
- Diagramme: naechstes-token.svg zeigt die Auswahl des nächsten Tokens, weil sich viele Eigenheiten daraus erklären
- Umfang: 16 Seiten

### Suchen nach Bedeutung
- Datei: chapters/bedeutung-suchen/content/bedeutung-suchen.md
- Lernziel: Der Leser kann eine Suche bauen, die passende Notizen auch ohne das gesuchte Wort findet, und ihren Nutzen messen.
- Inhalte: Texte als Zahlenreihen (Embeddings), Ähnlichkeit, Texte in Abschnitte teilen, Wortsuche und Bedeutungssuche verbinden, Güte messen
- Voraussetzungen: Kapitel @ki-verstehen, @datenbanken
- Sprachen: Python führt; der Vergleich der Zahlenreihen in Rust, eingebunden in den Dienst in Go
- Gedächtnis: „Wo war das Lokal mit der Terrasse?“ findet die Notiz über den Biergarten
- Security Book: „Datenschutz im Büro“ (`datenschutz`), was als personenbezogen gilt, auch wenn kein Name dasteht
- Übung: Zwanzig Fragen mit bekannter Antwort; vergleichen, wie oft Wortsuche und Bedeutungssuche richtig liegen
- Diagramme: bedeutung.svg zeigt Notizen als Punkte in einer Ebene, weil Ähnlichkeit als Abstand sofort einleuchtet
- Umfang: 16 Seiten

### Antworten mit Quellen
- Datei: chapters/antworten-mit-quellen/content/antworten-mit-quellen.md
- Lernziel: Der Leser kann ein Sprachmodell mit eigenen Dokumenten antworten lassen und messen, wie oft die Antwort stimmt und belegt ist.
- Inhalte: Modell über eine Schnittstelle aufrufen, gefundene Abschnitte mitgeben (RAG), Quellen anzeigen, „Das weiß ich nicht“ zulassen, Bewertung mit Beispielen, Ausfall und Kosten, untergeschobene Anweisungen
- Voraussetzungen: Kapitel @bedeutung-suchen, @sichere-programme
- Sprachen: Go führt; Python für die Bewertung
- Gedächtnis: Das Gedächtnis beantwortet Fragen und nennt die Notizen, aus denen die Antwort stammt
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), Prompt Injection; „Was andere über dich wissen“ (`andere-wissen`), Fragen an die Maschine
- Übung: Eine Notiz mit einer untergeschobenen Anweisung ablegen und zeigen, was sie höchstens anrichten kann
- Diagramme: antwortweg.svg zeigt, wo das Modell sitzt und wo gewöhnlicher Code prüft, weil dazwischen die Verantwortung liegt
- Umfang: 18 Seiten

### Agenten, die selbst arbeiten
- Datei: chapters/ki-agenten/content/ki-agenten.md
- Lernziel: Der Leser kann einem Agenten eine größere Aufgabe übergeben, seine Rechte begrenzen und das Ergebnis abnehmen.
- Inhalte: Vom Chat zum Agenten, Anweisungen im Repository, Rechte und abgeschottete Umgebung, mehrere Aufgaben nebeneinander, Abnahme großer Änderungen
- Voraussetzungen: Kapitel @mit-ki-programmieren, @sichere-programme
- Sprachen: alle drei, je nach Teil des Gedächtnisses
- Gedächtnis: Ein Agent baut eine ganze Funktion als Pull Request, etwa Erinnerungen an Termine aus den Notizen
- Security Book: „Dienste und Container einsperren“ (`dienste-einsperren`), Zäune um ein Programm, dem man nicht ganz traut; „Angriffe im Labor simulieren“ (`angriffe-simulieren`), Umfang und Abbruchkriterien vorher festlegen
- Übung: Vorher festlegen, was der Agent nicht darf; danach versuchen, ihn dazu zu bringen, und zeigen, dass die Grenze hält
- Diagramme: agentenschleife.svg zeigt Modell, Werkzeuge und Grenzen, weil Rechte an den Werkzeugen hängen
- Umfang: 16 Seiten

### Container: läuft überall gleich
- Datei: chapters/container/content/container.md
- Lernziel: Der Leser kann ein Programm samt Umgebung in ein Image packen, das auf einem anderen Rechner genauso läuft.
- Inhalte: Was ein Container ist und was nicht, Image und Schichten, Containerfile, Daten außerhalb des Containers, mehrere Container zusammen
- Voraussetzungen: Kapitel @betriebssystem, @webanwendung
- Sprachen: alle drei; warum die Images von Go und Rust klein sind und das von Python nicht
- Gedächtnis: Dienst, Datenbank und KI-Teil laufen in eigenen Containern
- Security Book: „Dienste und Container einsperren“ (`dienste-einsperren`), Container sicher betreiben; „Kubernetes: viele Container, ein Cluster“ (`kubernetes`), viele Container, ein Cluster
- Übung: Das Gedächtnis in Images packen, die Container löschen und zeigen, dass die Notizen noch da sind
- Diagramme: schichten.svg zeigt die Schichten eines Images, weil ihre Reihenfolge über Bauzeit und Größe entscheidet
- Umfang: 14 Seiten

### Die Cloud verstehen
- Datei: chapters/cloud/content/cloud.md
- Lernziel: Der Leser kann für ein Vorhaben passende Cloud-Dienste wählen und die monatlichen Kosten vorher schätzen.
- Inhalte: Was man mietet, vom Server bis zur Funktion ohne Server, verwaltete Datenbank, Rechte, Kosten und Obergrenzen, Ort der Daten, Wechsel des Anbieters
- Voraussetzungen: Kapitel @container, @programme-im-netz
- Sprachen: Go führt; ein kleiner Auftrag in Python als Funktion ohne Server
- Gedächtnis: Das Gedächtnis ist von unterwegs erreichbar, mit der erfundenen Beispielsammlung
- Security Book: „Das Büro in der Cloud“ (`buero-cloud`), wer macht was, und wie zieht man wieder aus; „Zentrale Anmeldung und Administratorkonten“ (`zentrale-anmeldung`), getrennte Konten für Verwaltung und Alltag
- Übung: Öffentlich betreiben, eine Kostengrenze setzen, danach alles löschen und prüfen, dass nichts weiterläuft
- Diagramme: wer-macht-was.svg zeigt, was der Anbieter und was man selbst betreibt, weil daran Preis und Aufwand hängen
- Umfang: 18 Seiten

### Automatisch ausliefern
- Datei: chapters/ausliefern/content/ausliefern.md
- Lernziel: Der Leser kann jede Änderung automatisch testen und ausliefern lassen und eine schlechte zurücknehmen.
- Inhalte: Pipeline, Infrastruktur als Code, Testumgebung, schrittweises Ausliefern, Rückweg, Änderungen an der Datenbank, Geheimnisse in der Pipeline
- Voraussetzungen: Kapitel @versionen, @erste-tests, @cloud
- Sprachen: alle drei in einer Pipeline
- Gedächtnis: Jede angenommene Änderung kommt von selbst beim Gedächtnis an
- Security Book: „pf betreiben“ (`pf-betreiben`), ändern ohne Angst: Ablauf und Rückfallplan; „Schlüssel und Zertifikate im Betrieb“ (`schluessel-und-zertifikate`), ein Verzeichnis für Schlüssel
- Übung: Eine fehlerhafte Änderung einreichen und zeigen, dass die Pipeline sie aufhält; dann eine ausgelieferte zurücknehmen
- Diagramme: pipeline.svg zeigt die Stationen vom Commit bis zum Betrieb, weil man sonst nicht sieht, wo sie anhält
- Umfang: 14 Seiten

### Betreiben und beobachten
- Datei: chapters/betreiben/content/betreiben.md
- Lernziel: Der Leser erfährt von einem Ausfall vor seinen Nutzern und kann die Ursache in den Aufzeichnungen finden.
- Inhalte: Protokolle, Messwerte und Spuren, sinnvolle Alarme, Datensicherung und Wiederherstellung, Kosten und Güte der KI im Blick, Lehren aus Störungen
- Voraussetzungen: Kapitel @ausliefern, @fehlersuche
- Sprachen: Go führt; Python für die Auswertung
- Gedächtnis: Das Gedächtnis meldet Ausfälle, steigende Kosten und schlechter werdende Antworten
- Security Book: „Überwachen und erkennen“ (`ueberwachen`), vom Alarm zum Menschen; „Datensicherung, die niemand löschen kann“ (`datensicherung`), die Sicherung, die niemand löschen kann; „Reagieren und verbessern“ (`reagieren`), der Ablauf bei Vorfällen
- Übung: Den Dienst absichtlich ausfallen lassen und messen, wie lange es bis zum Alarm dauert; eine Sicherung zurückspielen
- Diagramme: alarmweg.svg zeigt den Weg von der Störung bis zum Menschen, weil jede Station ausfallen kann
- Umfang: 16 Seiten

### Eine Idee, ein Wochenende
- Datei: chapters/ein-wochenende/content/ein-wochenende.md
- Lernziel: Der Leser hat eine eigene Idee gebaut, veröffentlicht und einem Menschen gezeigt, der sie benutzt.
- Inhalte: Der ganze Weg an einer neuen Idee: zuschneiden, Sprache wählen, entwerfen, mit Agenten bauen, prüfen, ausliefern, beobachten; was danach kommt
- Voraussetzungen: Kapitel @idee-zuschneiden bis @betreiben
- Sprachen: die Wahl des Lesers, mit Begründung
- Gedächtnis: Das Gedächtnis hilft mit: Es enthält inzwischen die eigenen Aufzeichnungen aus dem ganzen Buch
- Security Book: „Risiken einschätzen“ (`risiken`), Nutzen und Aufwand abwägen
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
- Umfang: 12 Seiten

**Geschätzter Gesamtumfang: 490 Seiten**, nur zur Information.

## 2. Abdeckung der Pflichtinhalte

| Pflichtinhalt | Kapitel |
|---|---|
| Programmieren ohne Vorkenntnisse | @erstes-programm, @bausteine |
| Python, Go und Rust von Anfang an | ab @erstes-programm, Überblick in @bausteine |
| Speicherfehler in C und ihre Lösung in Rust | @speicher, dazu @datenstrukturen, @quelltext-zur-maschine und @gleichzeitigkeit |
| Wie Daten im Rechner liegen | @zahlen-und-text, @speicher, @datenstrukturen |
| Laufzeit schätzen und messen | @datenstrukturen, @algorithmen, @quelltext-zur-maschine |
| Betriebssystem und Netz | @dateien-und-fehler, @betriebssystem, @gleichzeitigkeit, @programme-im-netz |
| Datenbanken und SQL | @datenbanken |
| Webanwendungen | @webanwendung |
| Lesbarer Code und Entwurf | @entwurf |
| Git und Zusammenarbeit | @versionen, @fremder-code |
| Tests und Fehlersuche | @erste-tests, @fehlersuche |
| KI ab Teil I | @ki-als-lernhilfe (erklären), @mit-ki-programmieren (schreiben lassen), @ki-agenten (übergeben) |
| KI im eigenen Programm | @ki-verstehen, @bedeutung-suchen, @antworten-mit-quellen |
| Gedanken aus dem Security Book | jedes Kapitel, Zeile „Security Book“; zusammengeführt in @sichere-programme |
| Von der Idee zur ersten Fassung | @idee-zuschneiden, @ein-wochenende |
| Cloud und Container | @container, @cloud |
| Ausliefern und Betrieb | @ausliefern, @betreiben |
| Glossar | @glossar |

## 3. Entscheidungen

Von Ralf vorgegeben:

1. **Aufbau:** erst solides Wissen über Programmieren und darüber, wie die Dinge funktionieren, dann Ideen schnell umsetzen mit Cloud und KI.
2. **Repository:** gleicher Aufbau wie beim Security Book.
3. **Drei Teile:** von Einsteiger bis Experte, wie im Security Book.
4. **Sprachen:** alle drei von Anfang an. Probleme mit dem Speicher in C und ihre Lösung in Rust stehen direkt nebeneinander.
5. **KI:** hilft schon ab Teil I.
6. **Security Book:** Die Kapitel verweisen darauf und nehmen seine Gedanken und Begriffe auf.
7. **Durchgehendes Beispiel:** das eigene KI-Gedächtnis. Es durchsucht die Notizen und Dokumente des Lesers und beantwortet später Fragen dazu.

Vorschläge, leicht zu ändern:

8. **Die drei Sprachen** sind Python, Go und Rust. C kommt dazu, um Probleme zu zeigen. Im Browser JavaScript, für Datenbanken SQL.
9. **Eine führende Sprache je Kapitel.** Die anderen kommen dazu, wo der Vergleich etwas lehrt.
10. **Die KI wächst mit:** Sie erklärt in Teil I, schreibt in Teil II Code zum Prüfen und baut in Teil III als Agent ganze Funktionen.
11. **Das Gedächtnis wächst** vom Skript über den Dienst im Netz zu Cloud und KI. Der Befehl heißt `merk`.
12. **Titel:** „Art of Coding“, nach dem Namen des Projekts.
13. **Sprache des Buchs:** Deutsch mit der Anrede „du“, wie im Security Book.
14. **Leser:** Teil I beginnt ohne Vorkenntnisse. Wer schon programmiert, kann mit @speicher oder Teil II anfangen.
15. **Cloud und KI:** Erklärungen gelten für alle Anbieter, die Übungen zeigen je einen. Welche das sind, ist offen.
16. **Umfang:** kein Seitenlimit.

## 4. Werkzeuge

Versionen, Systeme und Lizenzen werden beim Schreiben des jeweiligen Kapitels geprüft und dann hier ergänzt.

| Werkzeug | Gruppe | Zweck | Systeme | Lizenz | Kapitel |
|---|---|---|---|---|---|
| Python | Sprache | Skripte, Auswertung, KI | [PRÜFEN] | [PRÜFEN] | ab @erstes-programm |
| Go | Sprache | Dienste im Netz | [PRÜFEN] | [PRÜFEN] | ab @erstes-programm |
| Rust mit Cargo | Sprache | Bausteine, die schnell und sicher sein müssen | [PRÜFEN] | [PRÜFEN] | ab @erstes-programm |
| C-Compiler (gcc oder clang) mit AddressSanitizer | Sprache | Speicherfehler zeigen und melden | [PRÜFEN] | [PRÜFEN] | ab @speicher |
| strace | Analyse | Systemaufrufe mitlesen | Linux; anderswo Ersatz [PRÜFEN] | [PRÜFEN] | @betriebssystem |
| curl | Analyse | Webanfragen von Hand stellen | [PRÜFEN] | [PRÜFEN] | @programme-im-netz |
| SQLite | Daten | Datenbank ohne eigenen Server | [PRÜFEN] | [PRÜFEN] | @datenbanken |
| Git | Handwerk | Versionen verwalten | [PRÜFEN] | [PRÜFEN] | @versionen |
| pytest, go test, cargo test | Handwerk | Tests ausführen | [PRÜFEN] | [PRÜFEN] | ab @erste-tests |
| Podman | Betrieb | Container bauen und starten | [PRÜFEN] | [PRÜFEN] | @container |
| KI-Assistent und Agent | KI | Code erklären, erzeugen und ändern | offen | offen | @ki-als-lernhilfe, @mit-ki-programmieren, @ki-agenten |
| Sprachmodell und Embeddings | KI | Bedeutung suchen, Fragen beantworten | offen | offen | @bedeutung-suchen, @antworten-mit-quellen |
| Cloud-Anbieter | Betrieb | Öffentlich betreiben | offen | offen | @cloud, @ausliefern, @betreiben |
