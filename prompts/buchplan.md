# Buchplan: Art of Coding

Stand: 28. Dezember 2026. Die Leitlinien stehen fest, die einzelnen Kapitel sind ein **Vorschlag**. Was Ralf entschieden hat und was noch leicht zu ändern ist, steht in [Abschnitt 3](#3-entscheidungen). `[PRÜFEN]` heißt: Version, Lizenz oder Eigenschaft habe ich nicht an einer Quelle geprüft.

Der Weg durch das Buch: Teil I ist für Einsteiger und endet mit einer Suche, die ohne Cloud und ohne KI-Dienst nützlich ist. Teil II ist für Fortgeschrittene und macht daraus einen Dienst im Netz. Teil III ist für Erfahrene und bringt ihn mit KI und Cloud schnell zu anderen Menschen.

Kapitel und Abschnitte stehen hier ohne Nummern. `@speicher` meint das Kapitel in `chapters/speicher/`. Die drei Teile stehen schon in `chapters/order.txt`. Ein Kapitel kommt dort erst hinzu, wenn es geschrieben ist. Bis dahin gilt die Reihenfolge hier. Alle Kapitel sind wichtig, ob man allein arbeitet oder mit KI. Die Zeile „Wozu“ sagt für beides, warum. Die Zeile „Begriffe“ nennt, was ein Kapitel beim Namen nennt und erklärt, mit der englischen Bezeichnung, wo sie abweicht. Jeder Begriff steht bei dem Kapitel, das ihn erklärt. „Security Book“ meint `IT-Sicherheit für das eigene Netz`, der Name in Klammern ist das Kapitel in [rbe/security-book](https://github.com/rbe/security-book).

### So wächst das Gedächtnis

| Teil | Was am Ende da ist | Sprachen | Rolle der KI beim Lernen |
|---|---|---|---|
| I | `merk`, ein Programm für die Kommandozeile, das eigene Notizen und Dokumente durchsucht | Python, dazu ein Baustein in Rust | erklärt Code und Fehler, der Leser schreibt selbst |
| II | eine eigene Abfragesprache und ein Dienst mit Datenbank, Suchseite und Anmeldung für mehrere Menschen | Go, dazu Python und Rust | schreibt Code, den der Leser prüft |
| III | ein Dienst in der Cloud, der Fragen beantwortet und seine Quellen nennt | alle drei | Agenten bauen ganze Funktionen, der Leser nimmt sie ab |

### Die fünf SOLID-Prinzipien am Gedächtnis

Für Kapitel @solid. Jedes Prinzip bekommt einen Namen, einen Satz, ein Beispiel und einen Verstoß. Go hat keine Vererbung, trotzdem gelten alle fünf, denn sie handeln von Schnittstellen.

| Prinzip | In einem Satz | Verstoß im Gedächtnis |
|---|---|---|
| Eine Zuständigkeit (SRP) | Ein Baustein hat nur einen Grund, sich zu ändern | Der Einleser gestaltet auch die Anzeige |
| Offen-geschlossen (OCP) | Erweitern, ohne Bestehendes zu ändern | Jede neue Dateiart verlangt eine Änderung in der Suche |
| Liskovsche Substitution (LSP) | Was eine Schnittstelle verspricht, hält jede Umsetzung ein | Eine Ablage nur zum Lesen gibt sich als normale Ablage aus und bricht beim Schreiben ab |
| Trennung der Schnittstellen (ISP) | Niemand hängt von Funktionen ab, die er nicht benutzt | Die Suchseite bekommt eine Schnittstelle, mit der sie auch löschen könnte |
| Umkehr der Abhängigkeit (DIP) | Der Kern kennt eine Schnittstelle, die Technik richtet sich danach | Die Suche ruft die Datenbank direkt auf |

### Zwölf Muster und ihr Zweck im Gedächtnis

Für Kapitel @entwurfsmuster. Ein Muster kommt nur vor, wenn es hier ein Problem löst. Die Auswahl ist ein Vorschlag.

| Muster | Problem, das es löst |
|---|---|
| Fabrik (factory) | Zu jeder Dateiart den passenden Einleser wählen |
| Adapter | Eine fremde Bibliothek für PDF passt nicht zur eigenen Schnittstelle |
| Fassade (facade) | Wer suchen will, soll Index, Datenbank und Abfragesprache nicht kennen müssen |
| Dekorierer (decorator) | Jede Suche messen und protokollieren, ohne sie zu ändern |
| Stellvertreter (proxy) | Teure Antworten des KI-Dienstes zwischenspeichern |
| Kompositum (composite) | Eine Anfrage besteht aus Anfragen: der Baum der Abfragesprache |
| Strategie (strategy) | Zwischen Wortsuche und Suche nach Bedeutung wechseln |
| Beobachter (observer) | Eine neue Notiz soll Index und Anzeige erreichen |
| Iterator | Tausende Dokumente nacheinander lesen, ohne alle im Speicher zu halten |
| Besucher (visitor) | Denselben Baum auswerten, anzeigen und in SQL übersetzen |
| Kommando (command) | Eine gelöschte Notiz zurückholen |
| Abhängigkeitsinjektion (dependency injection) | Im Test eine feste Uhr und eine Datenbank zum Wegwerfen einsetzen |

### Zu Gast: die Sprache des Jahres

Jedes Jahr eine neue Sprache zu lernen, um anders denken zu lernen: Der Rat stammt aus „The Pragmatic Programmer“, unter Programmierern heißt er LOTY (language of the year). Das Buch macht es vor. Python, Go und Rust bleiben die Hauptsprachen. Drei Gäste bekommen je ein kurzes Kapitel und zeigen die Idee, die bei ihnen am klarsten ist. Am Ende wählt der Leser die eigene Sprache des Jahres.

| Gast | Zeigt am klarsten | Kapitel | Vertieft |
|---|---|---|---|
| Racket, als jüngstes Glied der Linie Lisp, Scheme, Racket | Code als Daten, Makros | @racket | @abfragesprache |
| Smalltalk mit Pharo, dazu Squeak und Cuis | Objekte als Nachrichten, virtuelle Maschine, Image statt Dateien, testgetriebene Entwicklung | @smalltalk | @denkweisen, @erste-tests, @quelltext-zur-maschine |
| Haskell | reine Funktionen, Bedarfsauswertung, Typinferenz | @haskell | @typen, @denkweisen, @gleichzeitigkeit |

Die Gäste sind kein Beiwerk. Was sie zeigen, schärft das Urteil in jeder anderen Sprache, siehe die Zeile „Wozu“ in ihren Kapiteln.

### Die Menschen hinter den Ideen

Jede Person kommt dort vor, wo ihre Idee erklärt wird, in wenigen Sätzen und ohne Lebenslauf. Ralf hat Bertrand Meyer, Alan Kay, Kent Beck und Robert C. Martin genannt, die übrigen sind Vorschläge. Titel und Jahre sind am 28. Dezember 2026 nachgeschlagen, meist nicht am Original. Vor dem Schreiben das Original öffnen, besonders vor jedem Zitat.

| Wer | Idee | Quelle | Kapitel |
|---|---|---|---|
| Barbara Liskov | Abstrakte Datentypen | mit Stephen Zilles: Programming with Abstract Data Types, 1974 | @datenstrukturen |
| Tony Hoare | Der Nullverweis, von ihm selbst „Milliardenfehler“ genannt | Vortrag „Null References: The Billion Dollar Mistake“, QCon London 2009 | @typen |
| Robin Milner | Typinferenz mit Polymorphie | A Theory of Type Polymorphism in Programming, 1978 | @typen |
| Edsger Dijkstra | Tests zeigen Fehler, nie ihre Abwesenheit | The Humble Programmer, 1972 | @erste-tests |
| Alan Turing | Grenzen des Berechenbaren | On Computable Numbers, 1936 [PRÜFEN] | @abfragesprache |
| John McCarthy | Lisp: Programme als Daten | Recursive Functions of Symbolic Expressions, 1960 | @racket |
| Guy L. Steele und Gerald Jay Sussman | Scheme: ein kleiner Kern, aus dem sich alles andere bauen lässt | Scheme, 1975 [PRÜFEN: erste Veröffentlichung] | @racket |
| Grace Hopper | Der Rechner schreibt den Maschinencode selbst | A-0, 1951 bis 1952; ob es der erste Übersetzer war, ist umstritten | @quelltext-zur-maschine |
| Alan Kay | Objekte, die sich nur über Nachrichten kennen | The Early History of Smalltalk, 1993; Kay nennt dort Dan Ingalls und Adele Goldberg als die, die es zum Laufen brachten | @smalltalk |
| Kent Beck | Testgetriebene Entwicklung, die Beck wiederentdeckt und bekannt gemacht hat | Test-Driven Development by Example, 2002; Simple Smalltalk Testing: With Patterns [PRÜFEN: Jahr] | @smalltalk |
| Tony Hoare | Abläufe, die über Nachrichten zusammenarbeiten | Communicating Sequential Processes, 1978 | @gleichzeitigkeit |
| John Hughes | Warum reine Funktionen und Bedarfsauswertung Programme besser zerlegen | Why Functional Programming Matters, 1989 | @haskell |
| Koen Claessen und John Hughes | Eigenschaftsbasierte Tests | QuickCheck, 2000 [PRÜFEN] | @haskell |
| Edgar F. Codd | Das relationale Modell | A Relational Model of Data for Large Shared Data Banks, 1970 [PRÜFEN] | @datenbanken |
| Robert C. Martin („Uncle Bob“) | Regeln für lesbaren Code | Clean Code, 2008 [PRÜFEN: Jahr, neuere Auflage] | @clean-code |
| John Ousterhout | Der Einwand: wenige tiefe Funktionen statt vieler kleiner, und mehr Kommentare | A Philosophy of Software Design [PRÜFEN: Jahr]; Streitgespräch mit Martin, September 2024 bis Februar 2025, <https://github.com/johnousterhout/aposd-vs-clean-code> | @clean-code |
| Martin Fowler | Umbau in kleinen Schritten | Refactoring, 1999 | @clean-code |
| David Parnas | Geheimnisprinzip | On the Criteria To Be Used in Decomposing Systems into Modules, 1972 | @entwurf |
| Edsger Dijkstra | Trennung der Belange | On the role of scientific thought (EWD447), 1974 | @entwurf |
| Bertrand Meyer | Entwurf durch Vertrag, Trennung von Frage und Befehl | Object-Oriented Software Construction, 1988 [PRÜFEN: beide dort] | @entwurf |
| Bertrand Meyer | Offen-geschlossen-Prinzip | Object-Oriented Software Construction, 1988 [PRÜFEN: dort] | @solid |
| Barbara Liskov | Substitutionsprinzip | Data Abstraction and Hierarchy, 1988 | @solid |
| Robert C. Martin („Uncle Bob“) | Die SOLID-Regeln | Design Principles and Design Patterns, 2000; das Wort SOLID prägte Michael Feathers | @solid |
| Kent Beck und Ward Cunningham | Muster kommen in die Software | Using Pattern Languages for Object-Oriented Programs, 1987 | @entwurfsmuster |
| Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides | Der bekannteste Katalog von Mustern | Design Patterns, 1994 [PRÜFEN] | @entwurfsmuster |
| Robert C. Martin („Uncle Bob“) | Umkehr der Abhängigkeit im Großen | Clean Architecture, 2017 | @architektur |
| Eric Evans | Domänengetriebener Entwurf | Domain-Driven Design, 2003 [PRÜFEN] | @architektur |
| Leslie Lamport | Ordnung ohne gemeinsame Uhr | Time, Clocks, and the Ordering of Events in a Distributed System, 1978 [PRÜFEN] | @verteilte-systeme |
| Eric Brewer | Das CAP-Theorem | Vortrag, 2000 [PRÜFEN: Titel; Beweis von Gilbert und Lynch] | @verteilte-systeme |
| Dave Thomas und Andy Hunt | Jedes Jahr eine neue Sprache lernen | The Pragmatic Programmer, 1999 [PRÜFEN: Jahr] | @ein-wochenende |

## 1. Kapitelplan

**Teil I: Programmieren von Grund auf**

### Das erste Programm
- Datei: chapters/erstes-programm/content/erstes-programm.md
- Lernziel: Der Leser kann dasselbe kleine Programm in drei Sprachen starten und erklären, was zwischen dem Start und der Ausgabe geschieht.
- Wozu: Allein: Wer selbst starten und ausprobieren kann, braucht niemanden, der die Umgebung einrichtet. Mit KI: Ein Vorschlag der KI ist erst etwas wert, wenn man ihn ausführt.
- Inhalte: Text wird zu Handlung, Interpreter und Übersetzer, Eingabe und Ausgabe, Fehlermeldungen lesen, Einrichten der Arbeitsumgebung, wofür jede der drei Sprachen gut ist, warum sich jedes Jahr eine neue Sprache lohnt
- Begriffe: Quelltext (source code), Anweisung (statement), Syntax, Semantik (semantics), Interpreter, Übersetzer (compiler), Kommandozeile (command line), Sprache des Jahres (language of the year)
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
- Wozu: Allein: Mit wenigen Bausteinen lässt sich jede kleine Aufgabe lösen. Mit KI: Wer sie in drei Sprachen erkennt, kann erzeugten Code lesen.
- Inhalte: Werte und Namen, Typen, Bedingungen, Schleifen, Funktionen, Gültigkeitsbereich, Eingaben prüfen
- Begriffe: Variable, Wert (value), Ausdruck (expression), Bedingung (condition), Schleife (loop), Funktion (function), Parameter, Rückgabewert (return value), Gültigkeitsbereich (scope)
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
- Wozu: Allein: Es sitzt kein Kollege daneben, den man fragen könnte. Mit KI: Man lernt früh, eine überzeugende Erklärung von einer richtigen zu unterscheiden.
- Inhalte: Gute Fragen stellen, Fehlermeldungen erklären lassen, sich abfragen lassen, Erklärungen durch Ausprobieren prüfen, warum man den Code hier noch selbst schreibt, was man nicht hineinkopiert
- Begriffe: KI-Assistent (AI assistant), Prompt, Kontext (context), Halluzination (hallucination)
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
- Wozu: Allein: Solche Fehler zeigen sich erst mit echten Daten, und dann sucht man allein. Mit KI: Erzeugter Code klappt mit den Beispieldaten und scheitert am Umlaut.
- Inhalte: Bits und Bytes, Ganzzahlen und Überlauf, Gleitkommazahlen, Unicode und UTF-8, Datum und Zeitzone, ähnlich aussehende Zeichen
- Begriffe: Bit, Byte, Ganzzahl (integer), Überlauf (overflow), Gleitkommazahl (floating-point number), Zeichenkodierung (character encoding), Unicode, UTF-8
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
- Wozu: Allein: Niemand sonst rettet die verlorene Datei. Mit KI: Die KI schreibt den glatten Weg gern zuerst, nach den Fehlern muss man fragen.
- Inhalte: Pfade und Ordner, Lesen und Schreiben; Fehler als Konzept: Ausnahmen in Python, Fehlerwerte in Go, `Result` in Rust, weitergeben oder behandeln, erwartete Fehler und Programmierfehler; sicher ersetzen statt überschreiben
- Begriffe: Dateipfad (path), Ausnahme (exception), Fehlerwert (error value), Ergebnistyp (result type), Fehlerweitergabe (error propagation), Atomarer Vorgang (atomic operation), Idempotenz (idempotence)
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
- Wozu: Allein: Abstürze und schleichende Fehler lassen sich nur erklären, wenn man das Bild vom Speicher hat. Mit KI: Ob erzeugter C-Code sicher ist, sieht man ihm nicht an; bei Rust prüft der Übersetzer mit.
- Inhalte: Adressen, Stapel und Halde, Wert und Verweis; Pufferüberlauf, Zugriff nach der Freigabe und doppelte Freigabe in C; Besitz und Ausleihe (borrowing) in Rust als Antwort; drei Strategien im Vergleich: von Hand in C, Speicherbereinigung in Python und Go, Besitz in Rust, jede mit ihrem Preis
- Begriffe: Speicher (memory), Adresse (address), Zeiger (pointer), Verweis (reference), Stapel (stack), Halde (heap), Pufferüberlauf (buffer overflow), Zugriff nach Freigabe (use after free), Besitz (ownership), Ausleihe (borrowing), Lebensdauer (lifetime), Manuelle Speicherverwaltung (manual memory management), Speicherbereinigung (garbage collection)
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
- Wozu: Allein: Die passende Struktur spart mehr Arbeit als jede spätere Verbesserung. Mit KI: Man kann die Struktur vorgeben, statt die erstbeste zu nehmen.
- Inhalte: Liste, Stapel und Warteschlange, Hashtabelle, Baum, Graph, der umgekehrte Index, Zugriff über die Grenze hinaus in allen Sprachen
- Begriffe: Liste (list), Feld (array), Warteschlange (queue), Hashtabelle (hash table), Baum (tree), Graph, Umgekehrter Index (inverted index), Abstrakter Datentyp (abstract data type)
- Menschen: Barbara Liskov (Abstrakte Datentypen)
- Voraussetzungen: Kapitel @speicher
- Sprachen: Python führt; Go und Rust bei Hashtabelle und Zugriffen außerhalb der Grenzen
- Gedächtnis: Ein Index sagt zu jedem Wort, in welchen Notizen es steht
- Security Book: „Kryptografie verstehen und anwenden“ (`kryptografie`), die Hashfunktion als Fingerabdruck, und warum die der Hashtabelle dafür nicht taugt
- Übung: Suche mit und ohne Index; erst schätzen, dann bei drei Größen messen
- Diagramme: index.svg zeigt den Weg vom Wort zu den Notizen, weil daraus folgt, warum die Zahl der Notizen kaum zählt
- Umfang: 16 Seiten

### Typen: Fehler finden, bevor das Programm läuft
- Datei: chapters/typen/content/typen.md
- Lernziel: Der Leser kann das Typsystem einer Sprache einordnen und Typen so wählen, dass falsche Zustände gar nicht erst entstehen.
- Wozu: Allein: Der Übersetzer ist der Kollege, der jede Zeile liest. Mit KI: Typen sind Vorgaben, an die sich auch die KI halten muss.
- Inhalte: Was ein Typ ist, statisch und dynamisch, stark und schwach, Typinferenz, zusammengesetzte Typen, Generics, fehlende Werte, gemeinsames Verhalten über Schnittstelle und Trait
- Begriffe: Typ (type), Typsystem (type system), Statische Typisierung (static typing), Dynamische Typisierung (dynamic typing), Starke Typisierung (strong typing), Schwache Typisierung (weak typing), Typinferenz (type inference), Generischer Typ (generic type), Summentyp (sum type), Schnittstelle (interface), Trait, Strukturelle Typisierung (structural typing), Nullwert (null)
- Menschen: Tony Hoare (Der Nullverweis, von ihm selbst „Milliardenfehler“ genannt); Robin Milner (Typinferenz mit Polymorphie)
- Voraussetzungen: Kapitel @speicher, @datenstrukturen
- Sprachen: Rust führt, weil sein Typsystem am meisten zeigt; Go und Python als Gegenstücke, C für die schwache Typisierung
- Gedächtnis: Notiz, Dokument und Treffer bekommen eigene Typen; ein Treffer ohne Quelle lässt sich nicht mehr bauen
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), wer hält Text für einen Befehl? Eigene Typen halten beides auseinander
- Übung: Denselben Tippfehler in alle drei Sprachen einbauen und vorhersagen, wann er auffällt: beim Schreiben, beim Übersetzen oder erst beim Benutzer
- Diagramme: typsysteme.svg ordnet Python, C, Go und Rust nach statisch und dynamisch, stark und schwach, weil die zwei Achsen oft verwechselt werden
- Umfang: 16 Seiten

### Rechenwege und ihr Preis
- Datei: chapters/algorithmen/content/algorithmen.md
- Lernziel: Der Leser kann abschätzen, wie die Laufzeit eines Programms mit der Datenmenge wächst, und das messen.
- Wozu: Allein: Man merkt vor dem Bauen, was mit mehr Daten zu langsam wird. Mit KI: Ein richtiges Ergebnis kann einen unbezahlbaren Rechenweg haben.
- Inhalte: Suchen und Sortieren, Rekursion, Wachstum und O-Notation, wann es egal ist, Aufgaben, für die niemand einen schnellen Weg kennt; drei Wege zu einer Lösung: teile und herrsche, gierig, dynamische Programmierung; Treffer bewerten, fertige Verfahren statt eigener
- Begriffe: Algorithmus (algorithm), Rekursion (recursion), Laufzeitkomplexität (time complexity), O-Notation (big O notation), Binäre Suche (binary search), Heuristik (heuristic), Teile und herrsche (divide and conquer), Gieriges Verfahren (greedy algorithm), Dynamische Programmierung (dynamic programming)
- Voraussetzungen: Kapitel @datenstrukturen
- Sprachen: Python führt; derselbe Rechenweg in Go und Rust zeigt, was die Sprache ausmacht und was nicht
- Gedächtnis: `merk` ordnet die Treffer, die besten stehen oben, und findet ein Wort auch mit Tippfehler
- Security Book: „Ein Passwort für alles“ (`ein-passwort`), warum ein längeres Passwort das Raten unbezahlbar macht
- Übung: Ein langsames Programm finden, schätzen, beschleunigen und den Gewinn messen
- Diagramme: wachstum.svg zeigt vier Wachstumskurven, weil kleine Datenmengen den Unterschied verbergen
- Umfang: 18 Seiten

### Denkweisen des Programmierens
- Datei: chapters/denkweisen/content/denkweisen.md
- Lernziel: Der Leser kann die großen Programmierstile benennen, in fremdem Code erkennen und für eine Aufgabe begründet wählen.
- Wozu: Allein: Ein zweiter Stil macht manche Aufgabe plötzlich klein. Mit KI: Mit dem richtigen Wort bekommt man den Stil, den man will.
- Inhalte: Dieselbe kleine Aufgabe in jedem Stil, jeder kurz: imperativ, prozedural, objektorientiert, funktional; Zustand und Seiteneffekte, und was reine Funktionen und unveränderliche Daten erleichtern
- Begriffe: Programmierparadigma (programming paradigm), Imperative Programmierung (imperative programming), Prozedurale Programmierung (procedural programming), Objektorientierte Programmierung (object-oriented programming), Klasse (class), Objekt (object), Kapselung (encapsulation), Vererbung (inheritance), Polymorphie (polymorphism), Funktionale Programmierung (functional programming), Reine Funktion (pure function), Zustand (state), Seiteneffekt (side effect), Unveränderlichkeit (immutability), Funktion höherer Ordnung (higher-order function)
- Voraussetzungen: Kapitel @typen, @algorithmen
- Sprachen: Python führt, weil es mehrere Stile zulässt; Go und Rust zeigen, wie eine Sprache einen Stil nahelegt
- Gedächtnis: Die Suche in `merk` entsteht in vier Stilen, einer bleibt
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), prüfen, umwandeln, bereinigen: drei reine Funktionen, die sich einzeln testen lassen
- Übung: Fünf kurze Programme einem Stil zuordnen und eines davon in einen anderen umschreiben, bei gleichem Ergebnis
- Diagramme: stile.svg zeigt die Stile als Familie mit den Sprachen des Buchs darin, weil die meisten Sprachen mehrere mischen
- Umfang: 18 Seiten

### Sagen, was man will
- Datei: chapters/deklarativ/content/deklarativ.md
- Lernziel: Der Leser kann eine Aufgabe als Beschreibung des Ergebnisses statt als Folge von Schritten ausdrücken und sagen, was er dafür aus der Hand gibt.
- Wozu: Allein: Man beschreibt das Ergebnis und spart sich den Weg dorthin. Mit KI: Ein Auftrag an die KI ist auch eine Beschreibung des Ergebnisses, nur ohne feste Regeln, wie sie verstanden wird.
- Inhalte: Deklarativ im Alltag des Programmierens, eine erste Abfrage in SQL, logische Programmierung mit Fakten und Regeln in Prolog, wer den Weg zum Ergebnis findet, wann man ihn doch selbst vorgibt
- Begriffe: Deklarative Programmierung (declarative programming), Logische Programmierung (logic programming), Fakt (fact), Regel (rule), Unifikation (unification)
- Voraussetzungen: Kapitel @denkweisen
- Sprachen: SQL und Prolog führen mit je einem kurzen Beispiel; dieselbe Aufgabe in Python Schritt für Schritt daneben
- Gedächtnis: Regeln sagen, welche Notizen zusammengehören, ohne zu sagen, wie man sie findet
- Security Book: „pf auf OpenBSD einrichten“ (`pf-einrichten`), ein Regelwerk beschreibt, was gelten soll
- Übung: Drei Regeln über verwandte Notizen schreiben, das Ergebnis vorhersagen und eine Regel ergänzen, ohne die anderen anzufassen
- Diagramme: was-und-wie.svg stellt Beschreibung und Schrittfolge derselben Aufgabe nebeneinander, weil der Gewinn erst im Vergleich auffällt
- Umfang: 10 Seiten

### Tests, die etwas beweisen
- Datei: chapters/erste-tests/content/erste-tests.md
- Lernziel: Der Leser kann Tests schreiben, die bei einem echten Fehler rot werden, und das zeigen.
- Wozu: Allein: Tests sind die zweite Meinung, wenn keine Person da ist. Mit KI: Sie prüfen das Ergebnis, ohne dass man jeder Zeile glauben muss.
- Inhalte: Was ein Test beweist und was nicht, Erwartung zuerst, Grenzfälle, Gegenprobe, warum sich reine Funktionen leicht testen lassen, Testdoppel wie Mocks und wann sie täuschen, Testwerkzeuge der drei Sprachen
- Begriffe: Unittest (unit test), Integrationstest (integration test), Zusicherung (assertion), Grenzfall (edge case), Regression, Gegenprobe (counter-check), Testdoppel (test double), Mock (mock object)
- Menschen: Edsger Dijkstra (Tests zeigen Fehler, nie ihre Abwesenheit)
- Voraussetzungen: Kapitel @algorithmen
- Sprachen: Python führt; derselbe Test in Go und Rust
- Gedächtnis: Eine kleine Sammlung mit bekannten Antworten prüft die Suche
- Security Book: „Angriffe im Labor simulieren“ (`angriffe-simulieren`), mit einer Behauptung beginnen und sie prüfen
- Übung: Absichtlich Fehler in `merk` einbauen und zählen, wie viele die Tests finden
- Diagramme: testarten.svg zeigt, wie viel vom Programm jede Art von Test berührt, weil daraus Tempo und Aussagekraft folgen
- Umfang: 16 Seiten

### Versionen verwalten mit Git
- Datei: chapters/versionen/content/versionen.md
- Lernziel: Der Leser kann mit Git arbeiten, einen Fehler rückgängig machen und finden, welche Änderung ihn eingeführt hat.
- Wozu: Allein: Man kann alles ausprobieren und kommt immer zurück. Mit KI: Kleine Commits machen jede Änderung der KI sichtbar und umkehrbar.
- Inhalte: Was ein Commit wirklich ist, Zweige, Zusammenführen und Konflikte, Pull Request und Durchsicht, was nie ins Repository gehört
- Begriffe: Repository, Commit, Zweig (branch), Zusammenführung (merge), Konflikt (conflict), Pull Request, Codedurchsicht (code review)
- Voraussetzungen: Kapitel @erste-tests
- Sprachen: keine führt; Git behandelt alle gleich
- Gedächtnis: Der Quelltext bekommt eine Geschichte; die eigenen Notizen bleiben draußen
- Security Book: „Kryptografie verstehen und anwenden“ (`kryptografie`), Hashfunktion und digitale Signatur, die beide in Commits stecken
- Übung: Einen Konflikt herbeiführen und lösen; mit git bisect die Änderung finden, die einen Test bricht
- Diagramme: commits.svg zeigt Commits und Zweige als Graph, weil die Befehle erst damit verständlich werden
- Umfang: 14 Seiten

**Teil II: Vom Programm zum Dienst**

### Eine eigene kleine Sprache
- Datei: chapters/abfragesprache/content/abfragesprache.md
- Lernziel: Der Leser kann eine kleine Sprache entwerfen, ihre Eingaben in einen Baum verwandeln und ihn auswerten.
- Wozu: Allein: Wer einmal einen Parser gebaut hat, fürchtet kein Dateiformat mehr. Mit KI: Eine enge eigene Sprache begrenzt, was ein Modell überhaupt verlangen kann, und manche Frage beantwortet kein Programm.
- Inhalte: Reguläre Ausdrücke und warum sie an verschachtelten Klammern scheitern; Grammatik, Lexer, Parser und Syntaxbaum, Auswertung durch einen selbst gebauten Interpreter, gute Fehlermeldungen, deklarativ von der anderen Seite; Turing-Vollständigkeit und Halteproblem: was alle großen Sprachen können, was keine kann, und warum die eigene Sprache mit Absicht weniger kann
- Begriffe: Domänenspezifische Sprache (domain-specific language), Regulärer Ausdruck (regular expression), Grammatik (grammar), Lexer, Parser, Syntaxbaum (abstract syntax tree), Auswertung (evaluation), Turing-Vollständigkeit (Turing completeness), Halteproblem (halting problem)
- Menschen: Alan Turing (Grenzen des Berechenbaren)
- Voraussetzungen: Kapitel @typen, @deklarativ, @erste-tests
- Sprachen: Go führt, denn der Parser zieht später in den Dienst ein; Rust zeigt, wie Summentypen einen vergessenen Fall melden, Python die kürzeste Fassung
- Gedächtnis: Das Gedächtnis versteht Anfragen wie `terrasse und nicht winter seit:2026-05`; `merk` ruft dafür den neuen Baustein in Go auf
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), Injection hat viele Sprachen, und die eigene ist jetzt eine davon
- Übung: Die Sprache um `oder` und Klammern erweitern; vorher den Baum zu drei Anfragen zeichnen und danach mit dem ausgegebenen Baum vergleichen; eine fehlerhafte Anfrage muss die Stelle des Fehlers nennen
- Diagramme: syntaxbaum.svg zeigt eine Anfrage als Text, als Folge von Zeichen mit Bedeutung und als Baum, weil erst der Baum zeigt, was zusammengehört
- Umfang: 22 Seiten

### Zu Gast: Lisp, Scheme und Racket
- Datei: chapters/racket/content/racket.md
- Lernziel: Der Leser kann ein kleines Racket-Programm lesen, mit einem Makro die Sprache selbst erweitern und sagen, was andere Sprachen von Lisp übernommen haben.
- Wozu: Allein: Man lernt, sich Schreibarbeit von der Sprache abnehmen zu lassen. Mit KI: Code, der Code erzeugt, ist eine alte Idee, und ihre Tücken kennt man dann schon.
- Inhalte: Ein kurzes Gastkapitel: die Familie von Lisp (McCarthy, ab 1958) über Scheme (Steele und Sussman, 1975) zu Racket (bis 2010 PLT Scheme), dazu Common Lisp und Clojure als Verwandte; was heute fast jede Sprache davon hat: Speicherbereinigung, bedingte Ausdrücke, Rekursion, Funktionen als Werte, das Ausprobieren im Gespräch (REPL); Klammern als sichtbarer Syntaxbaum, Closures und der Gültigkeitsbereich in Scheme, Makros, Sprachen für einen Zweck bauen, wo Makros schaden
- Begriffe: S-Ausdruck (S-expression), Homoikonizität (homoiconicity), Makro (macro), Closure, REPL (read-eval-print loop)
- Menschen: John McCarthy (Lisp: Programme als Daten); Guy L. Steele und Gerald Jay Sussman (Scheme: ein kleiner Kern, aus dem sich alles andere bauen lässt)
- Voraussetzungen: Kapitel @denkweisen, @abfragesprache
- Sprachen: Racket führt; Rust zeigt Makros in einer Sprache mit anderer Syntax, Python und Go kommen ohne sie aus
- Gedächtnis: Die Abfragesprache entsteht in Racket noch einmal, in wenigen Zeilen; daraus kommt die Idee, häufige Anfragen unter einem Namen zu speichern
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), wer hält Text für einen Befehl? Warum man fremde Daten nie als Code auswertet
- Übung: Ein Makro schreiben, das eine Anfrage benennt; vorher aufschreiben, zu welchem Code es wird, und es mit der Ausgabe vergleichen
- Diagramme: code-als-daten.svg legt einen Racket-Ausdruck neben den Syntaxbaum aus dem Kapitel davor, weil beide dieselbe Form haben
- Umfang: 12 Seiten

### Vom Quelltext zur Maschine
- Datei: chapters/quelltext-zur-maschine/content/quelltext-zur-maschine.md
- Lernziel: Der Leser kann den Weg vom Quelltext bis zum Prozessorbefehl beschreiben und ein Programm aus mehreren Teilen von Grund auf bauen.
- Wozu: Allein: Wer weiß, was beim Bauen geschieht, bekommt sein Programm auch auf dem nächsten Rechner zum Laufen. Mit KI: Man versteht die Meldungen von Übersetzer und Bauwerkzeug selbst, wenn die KI daran hängen bleibt.
- Inhalte: Wie Sprachen laufen: Go und Rust werden übersetzt, Python wird in Zwischencode verwandelt und interpretiert, JIT als dritter Weg; Maschinenbefehle und Register; mehrere Dateien bauen und binden, Bauwerkzeuge der drei Sprachen, derselbe Bau auf jedem Rechner
- Begriffe: Maschinenbefehl (machine instruction), Assembler (assembly language), Register, Zwischencode (bytecode), JIT-Übersetzung (just-in-time compilation), Laufzeitumgebung (runtime), Bibliothek (library), Abhängigkeit (dependency), Bauwerkzeug (build system), Binder (linker), Reproduzierbarer Bau (reproducible build)
- Menschen: Grace Hopper (Der Rechner schreibt den Maschinencode selbst)
- Voraussetzungen: Kapitel @speicher, @algorithmen, @abfragesprache
- Sprachen: Go führt; C zeigt Übersetzen und Binden als einzelne Schritte, Rust und Python zeigen ihre Bauwerkzeuge
- Gedächtnis: `merk` und sein Baustein in Go werden mit einem einzigen Befehl gebaut
- Security Book: „Häufige Angriffe verstehen“ (`haeufige-angriffe`), was Übersetzer und Betriebssystem gegen den Pufferüberlauf tun und wo das endet
- Übung: Eine kleine Funktion übersetzen und ihre Befehle lesen; beim Binden ein Stück weglassen und die Fehlermeldung vorhersagen
- Diagramme: uebersetzung.svg stellt Übersetzer, Interpreter und JIT nebeneinander, weil die drei Wege oft verwechselt werden
- Umfang: 16 Seiten

### Schneller, aber gemessen
- Datei: chapters/schneller/content/schneller.md
- Lernziel: Der Leser kann die langsamste Stelle eines Programms durch Messen finden, sie verbessern und den Gewinn belegen.
- Wozu: Allein: Niemand sagt einem, dass man an der falschen Stelle schraubt, außer der Messung. Mit KI: Die KI macht Code auf Zuruf schneller, ob es stimmt, zeigt erst der Vergleich.
- Inhalte: Erst messen, dann ändern, Laufzeit und Streuung, Profiler lesen, Zwischenspeicher des Prozessors, eine Sprache ruft die andere auf, was `unsafe` in Rust bedeutet, wann man aufhört
- Begriffe: Profiler, Vergleichsmessung (benchmark), Prozessorcache (CPU cache), Lokalität (locality), Fremdschnittstelle (foreign function interface)
- Voraussetzungen: Kapitel @speicher, @algorithmen, @quelltext-zur-maschine
- Sprachen: Rust führt; Python ruft Rust auf, die Profiler von Go und Python im Vergleich
- Gedächtnis: Python benutzt den Zerleger aus Rust; der Gewinn wird gemessen
- Security Book: „Risiken einschätzen“ (`risiken`), Nutzen und Aufwand abwägen
- Übung: Vorhersagen, welche Funktion die meiste Zeit braucht, mit dem Profiler nachsehen, eine verbessern und mehrfach messen
- Diagramme: profil.svg zeigt die Laufzeit nach Funktionen als Balken, weil die Vermutung fast nie zur Messung passt
- Umfang: 14 Seiten

### Zu Gast: Smalltalk, die lebende Umgebung
- Datei: chapters/smalltalk/content/smalltalk.md
- Lernziel: Der Leser kann in Pharo ein kleines Programm testgetrieben entwickeln und erklären, was ein Image von Quelltextdateien unterscheidet.
- Wozu: Allein: Sofort sehen, was eine Änderung bewirkt, ist die schnellste Rückmeldung, die man allein haben kann. Mit KI: Der Test zuerst ist der klarste Auftrag, den man einer KI geben kann.
- Inhalte: Ein kurzes Gastkapitel mit etwas mehr Platz als die anderen: Objekte, die nur Nachrichten austauschen; die virtuelle Maschine; das Image, in dem Programm, Werkzeuge und Daten zusammen leben, im Vergleich zu einzelnen Dateien; ein laufendes Programm ändern; testgetriebene Entwicklung in kleinen Schritten; wie Git und Image zusammenkommen; Pharo zum Installieren, Squeak und Cuis als Verwandte
- Begriffe: Nachricht (message), Virtuelle Maschine (virtual machine), Smalltalk-Image (Smalltalk image), Live-Programmierung (live programming), Späte Bindung (late binding), Reflexion (reflection), Debugger, Testgetriebene Entwicklung (test-driven development)
- Menschen: Alan Kay (Objekte, die sich nur über Nachrichten kennen); Kent Beck (Testgetriebene Entwicklung, die Beck wiederentdeckt und bekannt gemacht hat)
- Voraussetzungen: Kapitel @denkweisen, @erste-tests, @versionen, @quelltext-zur-maschine
- Sprachen: Smalltalk führt; Go, Rust und Python als Gegenbild mit Dateien und Übersetzer oder Interpreter
- Gedächtnis: Ein Prototyp in Pharo zeigt zu einer Notiz die verwandten Notizen; was sich bewährt, wandert später in den Dienst
- Security Book: „Das Labor“ (`labor`), virtuelle Maschinen für ganze Rechner, im Unterschied zu der einer Sprache
- Übung: Eine Funktion zuerst als roten Test schreiben und die fehlende Methode im Debugger ergänzen, während das Programm läuft; danach das Image schließen, öffnen und zeigen, was noch da ist
- Diagramme: image-und-dateien.svg stellt das Image neben den Weg über Dateien, Übersetzer und Programm, weil der Unterschied sonst abstrakt bleibt
- Umfang: 16 Seiten

### Was das Betriebssystem für dich tut
- Datei: chapters/betriebssystem/content/betriebssystem.md
- Lernziel: Der Leser kann einem laufenden Programm zusehen und erklären, welche Dateien, Rechte und Prozesse es benutzt.
- Wozu: Allein: Man betreibt den Dienst selbst und muss ihm zusehen können. Mit KI: Rechte begrenzen, was ein erzeugtes Programm anrichten kann.
- Inhalte: Prozess, Systemaufruf, Dateien und Rechte, Umgebungsvariablen, Dienste, die Kommandozeile als Werkzeug
- Begriffe: Betriebssystemkern (kernel), Prozess (process), Systemaufruf (system call), Umgebungsvariable (environment variable), Dienst (service), Minimale Rechte (least privilege)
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
- Wozu: Allein: Diese Fehler kommen selten und nie, wenn man hinsieht. Mit KI: Ein Wettlauf fällt weder beim Lesen noch in einem einfachen Test auf.
- Inhalte: Drei Modelle im Vergleich: Threads mit Sperren, Nachrichten über Kanäle, asynchrone Abläufe; Wettlauf und Verklemmung, unveränderliche Daten als einfachster Schutz, warum Rust den Datenwettlauf beim Übersetzen ablehnt, Grenzen für gleichzeitige Arbeit
- Begriffe: Nebenläufigkeit (concurrency), Parallelität (parallelism), Thread, Goroutine, Gemeinsamer Speicher (shared memory), Nachrichtenaustausch (message passing), Kanal (channel), Wettlauf (race condition), Datenwettlauf (data race), Sperre (lock), Verklemmung (deadlock), Asynchrone Programmierung (asynchronous programming)
- Menschen: Tony Hoare (Abläufe, die über Nachrichten zusammenarbeiten)
- Voraussetzungen: Kapitel @betriebssystem
- Sprachen: Go führt; C zeigt den Datenwettlauf, Rust verhindert ihn, Python zeigt asynchrone Abläufe
- Gedächtnis: Viele Dokumente werden gleichzeitig eingelesen
- Security Book: „Häufige Angriffe verstehen“ (`haeufige-angriffe`), Überlastung als Angriff auf die Erreichbarkeit
- Übung: Zwei Abläufe denselben Index ändern lassen, bis ein Eintrag verloren geht; dann beheben und den Versuch wiederholen
- Diagramme: wettlauf.svg zeigt zwei Abläufe auf einer Zeitachse, weil der Fehler nur in der Reihenfolge steckt
- Umfang: 16 Seiten

### Zu Gast: Haskell, rein und faul
- Datei: chapters/haskell/content/haskell.md
- Lernziel: Der Leser kann ein kurzes Haskell-Programm lesen und erklären, was es gewinnt, wenn Funktionen keine Seiteneffekte haben.
- Wozu: Allein: Reine Funktionen lassen sich einzeln verstehen, prüfen und wiederverwenden. Mit KI: Was keine Seiteneffekte hat, kann man gefahrlos erzeugen lassen und vollständig prüfen.
- Inhalte: Ein kurzes Gastkapitel: reine Funktionen als Regel, Seiteneffekte im Typ sichtbar, Bedarfsauswertung, Typinferenz in voller Stärke, Typklassen und Traits, eigenschaftsbasierte Tests: Der Rechner sucht das Gegenbeispiel, eine Monade ohne Mystik, der Preis der Reinheit
- Begriffe: Referenzielle Transparenz (referential transparency), Bedarfsauswertung (lazy evaluation), Musterabgleich (pattern matching), Currying, Typklasse (type class), Monade (monad), Eigenschaftsbasierter Test (property-based testing)
- Menschen: John Hughes (Warum reine Funktionen und Bedarfsauswertung Programme besser zerlegen); Koen Claessen und John Hughes (Eigenschaftsbasierte Tests)
- Voraussetzungen: Kapitel @typen, @denkweisen, @erste-tests, @gleichzeitigkeit
- Sprachen: Haskell führt; Rust zeigt, was es davon übernommen hat, Python und Go, was sich auch dort nutzen lässt
- Gedächtnis: Die Bewertung der Treffer wird aus kleinen reinen Funktionen zusammengesetzt; die Idee kehrt in Kapitel @bedeutung-suchen zurück
- Security Book: „Kryptografie verstehen und anwenden“ (`kryptografie`), die Hashfunktion: gleiche Eingabe, gleiches Ergebnis, wie bei jeder reinen Funktion
- Übung: Zu fünf Funktionen den Typ vorhersagen und mit der Antwort des Übersetzers vergleichen; eine unendliche Liste benutzen, ohne dass das Programm hängt; eine Eigenschaft der Bewertung mit hundert zufälligen Fällen prüfen
- Diagramme: bedarfsauswertung.svg zeigt, welche Teile einer Liste wirklich berechnet werden, weil man es dem Programm nicht ansieht
- Umfang: 14 Seiten

### Programme reden miteinander
- Datei: chapters/programme-im-netz/content/programme-im-netz.md
- Lernziel: Der Leser kann eine Webanfrage von Hand stellen und jede Zeile der Antwort erklären.
- Wozu: Allein: Bei einer Störung findet man selbst heraus, welche Station schuld ist. Mit KI: KI-Dienste sind auch nur Dienste im Netz: Sie antworten langsam, falsch oder gar nicht.
- Inhalte: Adresse und Port, DNS, TCP in Kürze, HTTP, TLS im Überblick, JSON, eine Schnittstelle (API) entwerfen und später ändern, ohne andere zu brechen, Zeitgrenzen und Ausfälle
- Begriffe: Protokoll (protocol), Port, HTTP, Programmierschnittstelle (API), REST, Serialisierung (serialization), JSON, Zustandslosigkeit (statelessness), Zeitgrenze (timeout), API-Versionierung (API versioning), Abwärtskompatibilität (backward compatibility)
- Voraussetzungen: Kapitel @betriebssystem
- Sprachen: Go führt; Python fragt an, Rust liest dieselbe Antwort
- Gedächtnis: Das Gedächtnis antwortet über das Netz, zuerst nur auf dem eigenen Rechner
- Security Book: „Netzwerk und Kommandozeile“ (`netzwerk-und-kommandozeile`), Schichten, Adressen und Ports; „Netzverkehr analysieren“ (`netzverkehr-analysieren`), was ein Lauscher sieht
- Übung: Den Dienst mit curl ansprechen und die Anfrage mitschneiden; danach den Dienst mitten in der Antwort beenden
- Diagramme: anfrage.svg zeigt den Weg einer Anfrage und ihrer Antwort, weil jede Station anders ausfallen kann
- Umfang: 18 Seiten

### Daten, die bleiben
- Datei: chapters/datenbanken/content/datenbanken.md
- Lernziel: Der Leser kann ein kleines Datenmodell entwerfen, in SQL abfragen und erklären, was eine Transaktion garantiert.
- Wozu: Allein: Daten überleben jedes Programm, ein schlechtes Modell auch. Mit KI: Eine erzeugte Änderung am Schema muss man verstehen, bevor sie echte Daten trifft.
- Inhalte: Warum keine Datei, Tabellen und Schlüssel, SQL, Index, Transaktion, Änderungen am Schema, Werte nie in den Befehl kleben, wann eine nichtrelationale Datenbank passt
- Begriffe: Relationale Datenbank (relational database), Schema, Primärschlüssel (primary key), Fremdschlüssel (foreign key), Normalisierung (normalization), Datenbankindex (database index), Transaktion (transaction), ACID, Vorbereitete Anweisung (prepared statement), Migration, Nichtrelationale Datenbank (NoSQL database)
- Menschen: Edgar F. Codd (Das relationale Modell)
- Voraussetzungen: Kapitel @datenstrukturen, @abfragesprache, @gleichzeitigkeit
- Sprachen: Go führt, dazu SQL; dieselbe Abfrage in Python und Rust
- Gedächtnis: Notizen, Dokumente und Index ziehen in eine Datenbank um; die Abfragesprache wird in SQL übersetzt
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), SQL-Injection; „Datensicherung, die niemand löschen kann“ (`datensicherung`), Datenbanken sichern und zurückspielen
- Übung: Mitten im Schreiben abbrechen und zeigen, dass nichts Halbes bleibt; danach eine SQL-Injection versuchen, die scheitern muss
- Diagramme: datenmodell.svg zeigt Notizen, Dokumente und Wörter mit ihren Beziehungen, weil sie sich als Text schlecht überblicken lassen
- Umfang: 20 Seiten

### Eine Webanwendung von vorn bis hinten
- Datei: chapters/webanwendung/content/webanwendung.md
- Lernziel: Der Leser kann eine kleine Webanwendung bauen und zu jeder Zeile sagen, ob sie im Browser oder auf dem Server läuft.
- Wozu: Allein: Eine Person kann heute alles bauen, von der Seite bis zur Datenbank, wenn sie den Überblick hat. Mit KI: Eine Oberfläche ist schnell erzeugt; ob der Server prüft, sieht man ihr nicht an.
- Inhalte: HTML, CSS und JavaScript im Überblick, Server und Browser, Formulare, Sitzung und Anmeldung, sichere Cookies, Bedienung ohne Maus
- Begriffe: Frontend, Backend, DOM, Sitzung (session), Cookie, Authentifizierung (authentication), Autorisierung (authorization), Barrierefreiheit (accessibility)
- Voraussetzungen: Kapitel @programme-im-netz, @datenbanken
- Sprachen: Go führt, dazu JavaScript im Browser; Python und Rust kommen nicht vor
- Gedächtnis: Das Gedächtnis bekommt eine Suchseite mit Anmeldung, die auch die Abfragesprache versteht
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), XSS, CSRF und Cookies; „Ein Passwort für alles“ (`ein-passwort`), Passkeys
- Übung: Eine Notiz mit einem Skript darin speichern und zeigen, dass der Browser sie nur anzeigt; ohne Anmeldung kommt keine Antwort
- Diagramme: browser-und-server.svg zeigt, welcher Teil wo läuft, weil man es dem Quelltext nicht ansieht
- Umfang: 20 Seiten

### Clean Code: lesbar für den Nächsten
- Datei: chapters/clean-code/content/clean-code.md
- Lernziel: Der Leser kann ein unübersichtliches Programm in kleinen Schritten lesbar machen, ohne sein Verhalten zu ändern, und zu jeder Regel sagen, wann er sie bricht.
- Wozu: Allein: In einem halben Jahr ist man selbst der Fremde, der den Code liest. Mit KI: Man ist der einzige Mensch, der erzeugten Code beurteilt, und die KI arbeitet mit klarem Code besser weiter.
- Inhalte: Das Buch „Clean Code“ und seine Kerngedanken: sprechende Namen, Funktionen mit einer Aufgabe, Kommentare für das Warum, Fehler sauber behandeln, keine Wiederholung (DRY), einfach halten (KISS), nichts auf Vorrat bauen (YAGNI), Aufräumen im Vorbeigehen; der Einwand: zu viele kleine Funktionen machen es schwerer, Kommentare sagen, was der Code nicht sagen kann; Umbau in Schritten; Dokumentation, die jemand liest; lesbar auch für eine KI
- Begriffe: Clean Code, Sprechender Name (meaningful name), Codegeruch (code smell), DRY-Prinzip (don't repeat yourself), KISS-Prinzip (keep it simple, stupid), YAGNI-Prinzip (you aren't gonna need it), Dokumentation (documentation), Pfadfinderregel (boy scout rule), Refactoring, Technische Schuld (technical debt), Formatierer (formatter), Linter
- Menschen: Robert C. Martin („Uncle Bob“) (Regeln für lesbaren Code); John Ousterhout (Der Einwand: wenige tiefe Funktionen statt vieler kleiner, und mehr Kommentare); Martin Fowler (Umbau in kleinen Schritten)
- Voraussetzungen: Kapitel @denkweisen, @erste-tests, @versionen
- Sprachen: Python führt; derselbe Umbau in Go und Rust, wo Formatierer und Prüfwerkzeuge einen Teil der Regeln übernehmen
- Gedächtnis: Die gewachsene Suche wird lesbar umgebaut, und die Tests bleiben nach jedem Schritt grün
- Security Book: „pf betreiben“ (`pf-betreiben`), Aufräumen gehört dazu
- Übung: Dieselbe Funktion einmal nach „Clean Code“ und einmal nach Ousterhout umbauen; jemand, der sie nicht kennt, sagt, welche schneller zu verstehen ist
- Diagramme: keine, weil der Quelltext selbst das Beispiel ist
- Umfang: 18 Seiten

### Mit KI programmieren
- Datei: chapters/mit-ki-programmieren/content/mit-ki-programmieren.md
- Lernziel: Der Leser kann eine Funktion von einer KI schreiben lassen und selbst belegen, dass sie stimmt.
- Wozu: Allein: Man schafft mehr, als eine Person sonst könnte. Mit KI: Ein genauer Auftrag und eine Abnahme ersetzen das Hoffen.
- Inhalte: Auftrag mit Ziel, Material und Abnahme, kleine Schritte, Tests als Vertrag, Durchsicht von erzeugtem Code, wie viel der Übersetzer in Go und Rust schon ablehnt, wann man selbst schreibt
- Begriffe: Spezifikation (specification), Abnahmekriterium (acceptance criterion), Codeerzeugung (code generation)
- Voraussetzungen: Kapitel @ki-als-lernhilfe, @erste-tests, @versionen, @clean-code
- Sprachen: alle drei; dieselbe Aufgabe in Python, Go und Rust zeigt, welche Fehler wann auffallen
- Gedächtnis: Die Einleser für weitere Dateiarten schreibt die KI, der Leser nimmt sie ab
- Security Book: „Schwachstellen und Warnmeldungen“ (`schwachstellen`), fremde Bausteine auf bekannte Lücken prüfen
- Übung: Dieselbe Funktion einmal selbst und einmal mit KI schreiben; Zeit, Fehler und Verständnis vergleichen
- Diagramme: auftrag-und-pruefung.svg zeigt den Kreislauf aus Auftrag, Ergebnis und Prüfung, weil die Prüfung sonst wegfällt
- Umfang: 16 Seiten

### Entwurf: sauber trennen
- Datei: chapters/entwurf/content/entwurf.md
- Lernziel: Der Leser kann ein Programm so aufteilen, dass eine absehbare Änderung nur einen Teil trifft, und den Schnitt mit Fachbegriffen begründen.
- Wozu: Allein: Klare Grenzen halten ein Projekt so klein, dass es in einen Kopf passt. Mit KI: Dieselben Grenzen halten eine Änderung klein und passen zu dem, was die KI auf einmal überblickt.
- Inhalte: Kopplung und Kohäsion als Maß für jeden Schnitt, Module und Geheimnisprinzip, nur mit direkten Nachbarn reden, Fragen und Befehle trennen, Verträge mit Vorbedingung, Nachbedingung und Invariante, Zustandsautomaten für alles, was Phasen hat
- Begriffe: Modul (module), Abstraktion (abstraction), Geheimnisprinzip (information hiding), Kopplung (coupling), Kohäsion (cohesion), Trennung der Belange (separation of concerns), Gesetz von Demeter (law of Demeter), Trennung von Frage und Befehl (command-query separation), Entwurf durch Vertrag (design by contract), Vorbedingung (precondition), Nachbedingung (postcondition), Invariante (invariant), Zustandsautomat (state machine)
- Menschen: David Parnas (Geheimnisprinzip); Edsger Dijkstra (Trennung der Belange); Bertrand Meyer (Entwurf durch Vertrag, Trennung von Frage und Befehl)
- Voraussetzungen: Kapitel @typen, @denkweisen, @webanwendung, @clean-code
- Sprachen: Go führt; Module und Sichtbarkeit in Python und Rust im Vergleich, Zustände als Summentyp in Rust
- Gedächtnis: Einlesen, Suchen und Anzeigen werden getrennt; ein Dokument durchläuft feste Zustände von „neu“ bis „durchsuchbar“
- Security Book: „Webanwendungen und OWASP“ (`owasp`), A06, der unsichere Entwurf
- Übung: Vorhersagen, welche Dateien eine Änderung trifft, sie einbauen und vergleichen; danach einen verbotenen Zustandswechsel versuchen, der scheitern muss
- Diagramme: grenzen.svg zeigt die Teile des Gedächtnisses und ihre Abhängigkeiten, weil unerwünschte Pfeile dort auffallen
- Umfang: 18 Seiten

### SOLID: fünf Prinzipien und ihr Preis
- Datei: chapters/solid/content/solid.md
- Lernziel: Der Leser kann jedes der fünf Prinzipien erklären, einen Verstoß erkennen und begründen, wann sich die Reparatur nicht lohnt.
- Wozu: Allein: Die fünf Fragen ersetzen den Kollegen, der bei der Durchsicht die Stirn runzelt. Mit KI: Mit ihnen sagt man genau, was an einem erzeugten Entwurf nicht stimmt, und erkennt auch den übertriebenen.
- Inhalte: Die fünf Prinzipien einzeln, jedes mit eigenem Beispiel, Verstoß und Einwand, siehe die Tabelle oben; Polymorphie auf vier Wegen: Vererbung, Schnittstelle, Trait und Generics; warum Komposition oft besser ist als Vererbung
- Begriffe: SOLID-Prinzipien (SOLID principles), Eine Zuständigkeit (single responsibility principle, SRP), Offen-geschlossen-Prinzip (open-closed principle, OCP), Liskovsches Substitutionsprinzip (Liskov substitution principle, LSP), Trennung der Schnittstellen (interface segregation principle, ISP), Umkehr der Abhängigkeit (dependency inversion principle, DIP), Subtyp-Polymorphie (subtype polymorphism), Parametrische Polymorphie (parametric polymorphism), Komposition (composition)
- Menschen: Bertrand Meyer (Offen-geschlossen-Prinzip); Barbara Liskov (Substitutionsprinzip); Robert C. Martin („Uncle Bob“) (Die SOLID-Regeln)
- Voraussetzungen: Kapitel @typen, @denkweisen, @entwurf
- Sprachen: Go führt, das ohne Vererbung auskommt; Vererbung in Python und Traits in Rust im Vergleich
- Gedächtnis: Die Ablage der Notizen lässt sich austauschen, und die Suchseite sieht nur noch, was sie braucht
- Security Book: „Server härten“ (`systeme-haerten`), minimale Rechte: Eine schmale Schnittstelle ist dasselbe im Code
- Übung: Fünf kurze Programme dem verletzten Prinzip zuordnen, zwei reparieren und bei einem begründen, warum es so bleiben darf
- Diagramme: solid-ablage.svg zeigt den Kern, seine Schnittstelle und zwei Ablagen dahinter, weil die umgekehrte Richtung der Abhängigkeit im Text schwer zu sehen ist
- Umfang: 16 Seiten

### Entwurfsmuster: Lösungen mit Namen
- Datei: chapters/entwurfsmuster/content/entwurfsmuster.md
- Lernziel: Der Leser kann häufige Entwurfsmuster im Code erkennen, benennen und entscheiden, ob eines hier hilft oder nur Umstände macht.
- Wozu: Allein: Ein Name erspart es, eine Lösung neu zu erfinden. Mit KI: Ein Name sagt der KI in einem Wort, was sonst einen Absatz braucht, und man erkennt ein Muster, das niemand braucht.
- Inhalte: Was ein Muster ist und was nicht; zwölf Muster, jedes an einem Problem, das das Gedächtnis wirklich hat, siehe die Tabelle oben; wie jedes die Kopplung verringert; welche Muster in Go, Rust und Python zu einer Funktion oder einem Sprachmittel schrumpfen; Muster am falschen Platz
- Begriffe: Entwurfsmuster (design pattern), Fabrik (factory), Adapter, Fassade (facade), Dekorierer (decorator), Stellvertreter (proxy), Kompositum (composite), Strategie (strategy), Beobachter (observer), Iterator, Besucher (visitor), Kommando (command), Abhängigkeitsinjektion (dependency injection), Antimuster (anti-pattern)
- Menschen: Kent Beck und Ward Cunningham (Muster kommen in die Software); Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides (Der bekannteste Katalog von Mustern)
- Voraussetzungen: Kapitel @denkweisen, @abfragesprache, @entwurf, @solid
- Sprachen: Go führt; dasselbe Muster in Python und Rust zeigt, was die Sprache schon mitbringt
- Gedächtnis: Die Art der Suche wird austauschbar, jede Dateiart bekommt ihren Einleser, und der Baum der Abfragesprache wird sauber durchlaufen
- Security Book: „Webanwendungen und OWASP“ (`owasp`), der Webproxy: das Muster Stellvertreter, im Großen gebaut
- Übung: In einer fremden Bibliothek drei Muster finden und benennen; danach eines aus dem eigenen Code wieder entfernen und zeigen, dass die Tests grün bleiben
- Diagramme: strategie.svg zeigt eine Schnittstelle mit drei austauschbaren Suchen, weil der gemeinsame Anschluss im Quelltext verstreut ist
- Umfang: 16 Seiten

### Architektur: das Ganze ordnen
- Datei: chapters/architektur/content/architektur.md
- Lernziel: Der Leser kann gängige Architekturmuster benennen, für ein Vorhaben eines wählen und die Entscheidung mit ihren Nachteilen festhalten.
- Wozu: Allein: Es gibt niemanden, der eine teure Entscheidung später mitträgt. Mit KI: Die KI baut jede Architektur; welche passt und warum, hält man selbst fest.
- Inhalte: Anforderungen, die man nicht sieht, Schichten, Anschlüsse und Adapter als Umkehr der Abhängigkeit im Großen, Client und Server, Monolith und Microservices, Ereignisse; die Fachsprache als Grundlage: domänengetriebener Entwurf; Entscheidungen festhalten
- Begriffe: Softwarearchitektur (software architecture), Architekturmuster (architectural pattern), Schichtenarchitektur (layered architecture), Hexagonale Architektur (hexagonal architecture), Client-Server-Modell (client-server model), Monolith, Microservice, Ereignisgesteuerte Architektur (event-driven architecture), Domänengetriebener Entwurf (domain-driven design), Allgegenwärtige Sprache (ubiquitous language), Abgegrenzter Kontext (bounded context), Architekturentscheidung (architecture decision record)
- Menschen: Robert C. Martin („Uncle Bob“) (Umkehr der Abhängigkeit im Großen); Eric Evans (Domänengetriebener Entwurf)
- Voraussetzungen: Kapitel @entwurfsmuster, @programme-im-netz, @datenbanken
- Sprachen: keine führt; die Zeichnung steht vor dem Code, Beispiele aus dem Dienst in Go
- Gedächtnis: Das Gedächtnis bekommt eine begründete Architektur: ein Dienst, dessen Kern weder Datenbank noch Weboberfläche kennt
- Security Book: „Firewalls verstehen und planen“ (`firewalls-planen`), Zonen: trennen, was verschieden viel Vertrauen verdient
- Übung: Die Datenbank durch eine Liste im Speicher ersetzen und zeigen, dass der Kern unverändert bleibt; die Entscheidung auf einer halben Seite festhalten
- Diagramme: architekturmuster.svg stellt dasselbe Gedächtnis in drei Architekturen nebeneinander, weil der Unterschied nur in der Anordnung liegt
- Umfang: 18 Seiten

### Verteilte Systeme: wenn ein Teil fehlt
- Datei: chapters/verteilte-systeme/content/verteilte-systeme.md
- Lernziel: Der Leser kann vorhersagen, was ein verteiltes System bei einem Ausfall tut, und es so bauen, dass eine Wiederholung keinen Schaden anrichtet.
- Wozu: Allein: Schon zwei eigene Geräte sind ein verteiltes System, und niemand sonst räumt die Konflikte auf. Mit KI: Erzeugter Code nimmt oft an, dass das Netz funktioniert; nach dem Ausfall muss man fragen.
- Inhalte: Warum ein Netz alles schwieriger macht, Teilausfälle, Kopien und ihre Abweichungen, das CAP-Theorem und was es nicht sagt, letztendliche Konsistenz, gefahrlos wiederholen, Zwischenspeicher und veraltete Daten, Warteschlangen für Nachrichten, warum es keine gemeinsame Uhr gibt, und wann ein einzelner Rechner genügt
- Begriffe: Verteiltes System (distributed system), Teilausfall (partial failure), Replikation (replication), CAP-Theorem (CAP theorem), Letztendliche Konsistenz (eventual consistency), Zwischenspeicher (cache), Nachrichtenwarteschlange (message queue), Wartezeit mit Zuwachs (exponential backoff), Logische Uhr (logical clock)
- Menschen: Leslie Lamport (Ordnung ohne gemeinsame Uhr); Eric Brewer (Das CAP-Theorem)
- Voraussetzungen: Kapitel @gleichzeitigkeit, @programme-im-netz, @datenbanken, @architektur
- Sprachen: Go führt; Rust und Python als weitere Teilnehmer, weil das Protokoll keine Sprache kennt
- Gedächtnis: Zwei Geräte gleichen ihre Notizen ab, auch wenn eines zeitweise ohne Netz war
- Security Book: „Der Tag, an dem die Fotos weg sind“ (`fotos-weg`), ein Abgleich verteilt auch das Löschen
- Übung: Beide Geräte trennen, dieselbe Notiz auf beiden ändern und vorhersagen, was nach dem Verbinden dasteht; danach dieselbe Nachricht zweimal zustellen und zeigen, dass nur eine Notiz entsteht
- Diagramme: abgleich.svg zeigt zwei Geräte und ihre Nachrichten auf einer Zeitachse, weil der Konflikt erst in der Reihenfolge sichtbar wird
- Umfang: 18 Seiten

### Fehler finden
- Datei: chapters/fehlersuche/content/fehlersuche.md
- Lernziel: Der Leser kann einen Fehler planmäßig eingrenzen, statt zu raten, und belegt die Ursache.
- Wozu: Allein: Man kann den Fehler an niemanden weitergeben. Mit KI: Wenn die KI im Kreis rät, hilft nur ein planmäßiger Versuch.
- Inhalte: Nachstellen, Vermutung und Versuch, Halbieren, Debugger, Protokolle, zufällige Eingaben (Fuzzing), die KI als zweite Meinung, der Test zum Fehler
- Begriffe: Haltepunkt (breakpoint), Stacktrace (stack trace), Protokollierung (logging), Zufallstest (fuzzing), Fehlerursache (root cause)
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
- Wozu: Allein: Jede Bibliothek ist ein Versprechen, das man selbst pflegen muss. Mit KI: Die KI schlägt Bibliotheken schnell vor, auch veraltete oder solche, die es nicht gibt.
- Inhalte: Lesen mit einer Frage, Bibliotheken auswählen, Paketverwaltung der drei Sprachen, Versionen und Updates, Lizenzen, Altsysteme ändern, ohne sie zu brechen, eigenen Code als Open Source veröffentlichen
- Begriffe: Framework, Paketverwaltung (package manager), Semantische Versionierung (semantic versioning), Lizenz (license), Open Source, Altsystem (legacy system), Lieferkette (supply chain)
- Voraussetzungen: Kapitel @entwurf, @fehlersuche
- Sprachen: alle drei bei der Paketverwaltung; altes C als Beispiel für ein Altsystem
- Gedächtnis: Eine fremde Bibliothek liest PDF-Dateien ein, nach begründeter Auswahl
- Security Book: „Häufige Angriffe verstehen“ (`haeufige-angriffe`), der Umweg über den Lieferanten; „Schwachstellen und Warnmeldungen“ (`schwachstellen`), CVE und CVSS lesen
- Übung: Drei Bibliotheken vergleichen und eine wählen; danach ihre Abhängigkeiten auflisten und auf bekannte Lücken prüfen
- Diagramme: abhaengigkeiten.svg zeigt, was eine einzige Bibliothek mitbringt, weil man nur die oberste sieht
- Umfang: 16 Seiten

### Programme, die Angriffe aushalten
- Datei: chapters/sichere-programme/content/sichere-programme.md
- Lernziel: Der Leser kann für das eigene Programm ein Bedrohungsmodell aufstellen und zu jeder Bedrohung einen Test zeigen.
- Wozu: Allein: Kein Sicherheitsteam sieht noch einmal darüber. Mit KI: Erzeugter Code kann gut aussehen und trotzdem eine Lücke haben.
- Inhalte: Vier Fragen an das eigene Programm, Passwörter speichern, Geheimnisse außerhalb des Quelltexts, Zugriff prüfen, Schwachstellen melden und beheben
- Begriffe: Bedrohungsmodell (threat model), Vertrauensgrenze (trust boundary), Zugriffskontrolle (access control), Passwort-Hash (password hash), Geheimnis (secret)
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
- Wozu: Allein: Die eigene Zeit ist das Knappste, was man hat. Mit KI: Bauen geht schnell, also zählt umso mehr, was man baut.
- Inhalte: Für wen und wozu, die kleinste nützliche Fassung, was bewusst fehlt, bauen oder fertig nehmen, woran man den Erfolg misst, eine KI als Gegenspieler
- Begriffe: Anforderung (requirement), Kleinstes nützliches Produkt (minimum viable product), Prototyp (prototype), Iteration, Erfolgsmaß (success metric)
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
- Wozu: Allein: Man kann ohne fremden Rat beurteilen, was ein Modell leisten wird. Mit KI: Wer weiß, wie Fehler entstehen, sucht sie an der richtigen Stelle.
- Inhalte: Token und Wahrscheinlichkeit, Training und Kontext, warum Modelle Dinge erfinden, Modell beim Anbieter oder auf dem eigenen Rechner, Nachtrainieren (Fine-Tuning), Verzerrung, wer für ein Ergebnis verantwortlich ist, Kosten, Daten und Urheberrecht
- Begriffe: Maschinelles Lernen (machine learning), Sprachmodell (language model), Token, Training, Inferenz (inference), Kontextfenster (context window), Temperatur (temperature), Nachtrainieren (fine-tuning), Verzerrung (bias)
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
- Wozu: Allein: Eine kleine eigene Suche genügt oft und hält die Daten im Haus. Mit KI: Auch ein Assistent findet nur, was eine gute Suche ihm liefert.
- Inhalte: Texte als Zahlenreihen (Embeddings), Ähnlichkeit, Texte in Abschnitte teilen, Wortsuche und Bedeutungssuche verbinden, Güte messen
- Begriffe: Embedding, Vektor (vector), Ähnlichkeitsmaß (similarity measure), Vektorindex (vector index), Hybride Suche (hybrid search), Genauigkeit (precision), Trefferquote (recall)
- Voraussetzungen: Kapitel @ki-verstehen, @datenbanken
- Sprachen: Python führt; der Vergleich der Zahlenreihen in Rust, eingebunden in den Dienst in Go
- Gedächtnis: „Wo war das Lokal mit der Terrasse?“ findet die Notiz über den Biergarten; dazu stehen verwandte Notizen, wie im Prototyp aus @smalltalk
- Security Book: „Datenschutz im Büro“ (`datenschutz`), was als personenbezogen gilt, auch wenn kein Name dasteht
- Übung: Zwanzig Fragen mit bekannter Antwort; vergleichen, wie oft Wortsuche und Bedeutungssuche richtig liegen
- Diagramme: bedeutung.svg zeigt Notizen als Punkte in einer Ebene, weil Ähnlichkeit als Abstand sofort einleuchtet
- Umfang: 16 Seiten

### Antworten mit Quellen
- Datei: chapters/antworten-mit-quellen/content/antworten-mit-quellen.md
- Lernziel: Der Leser kann ein Sprachmodell mit eigenen Dokumenten antworten lassen und messen, wie oft die Antwort stimmt und belegt ist.
- Wozu: Allein: Man kann allein ein Werkzeug bauen, das die eigenen Unterlagen kennt. Mit KI: Quellen machen eine Antwort nachprüfbar.
- Inhalte: Modell über eine Schnittstelle aufrufen, gefundene Abschnitte mitgeben (RAG) im Vergleich zum Nachtrainieren, Quellen anzeigen, „Das weiß ich nicht“ zulassen, Bewertung mit Beispielen, Ausfall und Kosten, untergeschobene Anweisungen
- Begriffe: Abrufgestützte Erzeugung (retrieval-augmented generation), Systemprompt (system prompt), Strukturierte Ausgabe (structured output), Prompt Injection, Bewertung (evaluation)
- Voraussetzungen: Kapitel @abfragesprache, @bedeutung-suchen, @sichere-programme
- Sprachen: Go führt; Python für die Bewertung
- Gedächtnis: Das Gedächtnis beantwortet Fragen und nennt die Notizen, aus denen die Antwort stammt; das Modell sucht über die Abfragesprache, und der Parser weist Unsinn ab
- Security Book: „Fremde Eingaben und Cookies“ (`fremde-eingaben`), Prompt Injection; „Was andere über dich wissen“ (`andere-wissen`), Fragen an die Maschine
- Übung: Eine Notiz mit einer untergeschobenen Anweisung ablegen und zeigen, was sie höchstens anrichten kann
- Diagramme: antwortweg.svg zeigt, wo das Modell sitzt und wo gewöhnlicher Code prüft, weil dazwischen die Verantwortung liegt
- Umfang: 18 Seiten

### Agenten, die selbst arbeiten
- Datei: chapters/ki-agenten/content/ki-agenten.md
- Lernziel: Der Leser kann einem Agenten eine größere Aufgabe übergeben, seine Rechte begrenzen und das Ergebnis abnehmen.
- Wozu: Allein: Mehrere Aufgaben laufen, während man an einer arbeitet. Mit KI: Ohne Grenzen und Abnahme übernimmt man Arbeit, die niemand geprüft hat.
- Inhalte: Vom Chat zum Agenten, Anweisungen im Repository, Rechte und abgeschottete Umgebung, eigene Werkzeuge über das Model Context Protocol (MCP) anbieten, mehrere Aufgaben nebeneinander, Abnahme großer Änderungen
- Begriffe: KI-Agent (AI agent), Werkzeugaufruf (tool use), Agentenschleife (agent loop), Abgeschottete Umgebung (sandbox), Mensch in der Schleife (human in the loop), Model Context Protocol (MCP)
- Voraussetzungen: Kapitel @mit-ki-programmieren, @sichere-programme
- Sprachen: alle drei, je nach Teil des Gedächtnisses
- Gedächtnis: Über MCP wird das Gedächtnis zum Werkzeug für andere Assistenten, zuerst nur lesend; ein Agent baut eine ganze Funktion als Pull Request, etwa Erinnerungen an Termine aus den Notizen
- Security Book: „Dienste und Container einsperren“ (`dienste-einsperren`), Zäune um ein Programm, dem man nicht ganz traut; „Angriffe im Labor simulieren“ (`angriffe-simulieren`), Umfang und Abbruchkriterien vorher festlegen
- Übung: Vorher festlegen, was der Agent nicht darf; danach versuchen, ihn dazu zu bringen, und zeigen, dass die Grenze hält
- Diagramme: agentenschleife.svg zeigt Modell, Werkzeuge und Grenzen, weil Rechte an den Werkzeugen hängen
- Umfang: 18 Seiten

### Container: läuft überall gleich
- Datei: chapters/container/content/container.md
- Lernziel: Der Leser kann ein Programm samt Umgebung in ein Image packen, das auf einem anderen Rechner genauso läuft.
- Wozu: Allein: Die Umgebung ist beschrieben und muss nicht im Kopf bleiben. Mit KI: Ein Agent bekommt einen Raum, in dem er nichts Wichtiges beschädigt.
- Inhalte: Was ein Container ist und was nicht, Image und Schichten, Containerfile, Daten außerhalb des Containers, mehrere Container zusammen
- Begriffe: Container, Image, Image-Schicht (image layer), Registry, Volume, Orchestrierung (orchestration)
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
- Wozu: Allein: Man bekommt den Betrieb eines ganzen Teams zur Miete, die Rechnung auch. Mit KI: Eine erzeugte Einrichtung kann teuer oder offen sein, ohne dass es auffällt.
- Inhalte: Was man mietet, vom Server bis zur Funktion ohne Server, verwaltete Datenbank, Rechte, Kosten und Obergrenzen, Ort der Daten, Wechsel des Anbieters
- Begriffe: Infrastruktur als Dienst (infrastructure as a service), Verwalteter Dienst (managed service), Serverless, Skalierung (scaling), Region, Anbieterbindung (vendor lock-in)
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
- Wozu: Allein: Die Pipeline vergisst keinen Schritt, auch nicht um Mitternacht. Mit KI: Jede Änderung geht durch dieselbe Prüfung, egal wer sie geschrieben hat.
- Inhalte: Pipeline, Infrastruktur als Code, Testumgebung, schrittweises Ausliefern, Rückweg, Änderungen an der Datenbank, Geheimnisse in der Pipeline
- Begriffe: Kontinuierliche Integration (continuous integration), Kontinuierliche Auslieferung (continuous delivery), Pipeline, Infrastruktur als Code (infrastructure as code), Rücknahme (rollback), Funktionsschalter (feature flag)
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
- Wozu: Allein: Man kann nicht ständig hinsehen, also muss sich der Dienst melden. Mit KI: Manche Fehler in erzeugtem Code und in Antworten zeigen sich erst im Betrieb.
- Inhalte: Protokolle, Messwerte und Spuren, sinnvolle Alarme, Datensicherung und Wiederherstellung, Kosten und Güte der KI im Blick, Lehren aus Störungen
- Begriffe: Beobachtbarkeit (observability), Messwert (metric), Trace, Alarm (alert), Verfügbarkeit (availability), Wiederherstellung (recovery), Nachbetrachtung (postmortem)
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
- Wozu: Allein: Einmal den ganzen Weg gegangen zu sein, nimmt der nächsten Idee den Schrecken. Mit KI: Hier zeigt sich, was man abgibt und was man selbst entscheidet.
- Inhalte: Der ganze Weg an einer neuen Idee: zuschneiden, Sprache wählen, entwerfen, mit Agenten bauen, prüfen, ausliefern, beobachten; was danach kommt: die eigene Sprache des Jahres wählen und lernen
- Begriffe: keine neuen, das Kapitel wendet die bekannten an
- Menschen: Dave Thomas und Andy Hunt (Jedes Jahr eine neue Sprache lernen)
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
- Inhalte: alle Begriffe aus den Zeilen „Begriffe“ mit englischer Entsprechung, Erklärung und Kapitelverweis
- Voraussetzungen: keine
- Übung: Selbsttest mit leicht verwechselbaren Begriffspaaren, nach Teilen geordnet
- Diagramme: keine, weil eine Begriffsliste dadurch nicht klarer wird
- Umfang: 12 Seiten

**Geschätzter Gesamtumfang: 712 Seiten**, nur zur Information.

## 2. Abdeckung der Pflichtinhalte

| Pflichtinhalt | Kapitel |
|---|---|
| Programmieren ohne Vorkenntnisse | @erstes-programm, @bausteine |
| Python, Go und Rust von Anfang an | ab @erstes-programm, Überblick in @bausteine |
| Begriffe beim Namen nennen und erklären | jedes Kapitel, Zeile „Begriffe“; alle zusammen in @glossar |
| Programmierstile: imperativ, prozedural, objektorientiert, funktional | @denkweisen |
| Deklarative und logische Programmierung | @deklarativ, dazu in @datenbanken (SQL) und @ausliefern (Infrastruktur als Code) |
| Typsysteme und Typinferenz | @typen |
| Wie Sprachen laufen: Übersetzer, Interpreter, Zwischencode, JIT | @erstes-programm (Überblick), @quelltext-zur-maschine |
| Drei Strategien für den Speicher | @speicher |
| Fehler als Konzept: Ausnahme, Fehlerwert, Result | @dateien-und-fehler |
| Polymorphie, Komposition statt Vererbung | @typen (Schnittstelle, Trait, Generics), @denkweisen (Vererbung), Vergleich in @solid |
| Zustand, Seiteneffekte, Unveränderlichkeit | @denkweisen, angewandt in @erste-tests und @gleichzeitigkeit |
| Modelle der Nebenläufigkeit | @gleichzeitigkeit |
| Grenzen des Berechenbaren und der Laufzeit | @abfragesprache (Turing-Vollständigkeit, Halteproblem), @algorithmen (O-Notation) |
| Kopplung und Kohäsion vor den Mustern | @entwurf, danach @entwurfsmuster |
| Eigene Abfragesprache mit Parser und Interpreter | @abfragesprache, benutzt in @datenbanken, @webanwendung, @entwurfsmuster und @antworten-mit-quellen |
| Sprache des Jahres | @erstes-programm (Idee), @racket, @smalltalk, @haskell, @ein-wochenende (die eigene Wahl) |
| Virtuelle Maschine, Image und testgetriebene Entwicklung | @smalltalk |
| Menschen hinter den Ideen | Zeile „Menschen“ in den Kapiteln, Übersicht oben |
| Entwurfsmuster | @entwurfsmuster |
| Architekturmuster | @architektur |
| Speicherfehler in C und ihre Lösung in Rust | @speicher, dazu @datenstrukturen, @quelltext-zur-maschine und @gleichzeitigkeit |
| Wie Daten im Rechner liegen | @zahlen-und-text, @speicher, @datenstrukturen |
| Laufzeit schätzen und messen | @datenstrukturen, @algorithmen, @quelltext-zur-maschine |
| Betriebssystem und Netz | @dateien-und-fehler, @betriebssystem, @gleichzeitigkeit, @programme-im-netz |
| Datenbanken und SQL | @datenbanken |
| Webanwendungen | @webanwendung |
| Clean Code: Kerngedanken und Einwände | @clean-code, angewandt in @mit-ki-programmieren |
| Gesetz von Demeter, Trennung von Frage und Befehl, Invarianten, Zustandsautomaten | @entwurf |
| DRY, KISS, YAGNI, Dokumentation | @clean-code |
| Teile und herrsche, gierige Verfahren, dynamische Programmierung | @algorithmen |
| Reguläre Ausdrücke und ihre Grenzen | @abfragesprache |
| Testdoppel und eigenschaftsbasierte Tests | @erste-tests, @haskell |
| Bauwerkzeuge, Binden, Profiler | @quelltext-zur-maschine, @schneller |
| Schnittstellen entwerfen und versionieren | @programme-im-netz |
| Nichtrelationale Datenbanken | @datenbanken |
| Domänengetriebener Entwurf | @architektur |
| Verteilte Systeme: CAP, letztendliche Konsistenz, Wiederholung, Zwischenspeicher, Warteschlangen | @verteilte-systeme |
| Eigenes als Open Source veröffentlichen | @fremder-code |
| Verzerrung, Verantwortung, Nachtrainieren oder Nachschlagen | @ki-verstehen, Vergleich in @antworten-mit-quellen |
| Das Gedächtnis als Werkzeug für andere Assistenten (MCP) | @ki-agenten |
| Entwurf | @entwurf |
| SOLID: SRP, OCP, LSP, ISP, DIP | @solid, DIP im Großen in @architektur |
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
8. **Begriffe:** Konzepte werden durchgehend benannt und erklärt, von den Mitteln der Sprachen bis zu Entwurfs- und Architekturmustern. Dazu gehören die Programmierstile (kurz), deklarative und logische Programmierung, Typsysteme mit Typinferenz und Turing-Vollständigkeit.
9. **Weitere Themen:** wie Sprachen laufen, Strategien für den Speicher, Fehler als Konzept, Polymorphie und Komposition, Zustand und Seiteneffekte, Modelle der Nebenläufigkeit, Grenzen des Berechenbaren, Kopplung und Kohäsion vor den Mustern.
10. **Eigene Abfragesprache:** Die Leser bauen Parser und Interpreter für die Suche im Gedächtnis.
11. **Muster:** etwa ein Dutzend, die im Projekt ein echtes Problem lösen, statt eines vollständigen Katalogs.
12. **Sprache des Jahres:** Das Buch nimmt die Idee auf und stellt weitere Sprachen vor: Smalltalk (Pharo, Squeak, Cuis), Racket oder Scheme, und Haskell. Smalltalk ist besonders wichtig, mit virtueller Maschine, testgetriebener Entwicklung und dem Image statt einzelner Quelltextdateien.
13. **Menschen:** Wichtige Köpfe wie Bertrand Meyer, Alan Kay, Kent Beck und „Uncle Bob“ kommen vor, um Kernideen zu erklären.
14. **Alles zählt:** Alle Themen sind wichtig, für die Arbeit allein und mit KI. Es gibt keine Rangfolge und keine Abkürzung durch das Buch.
15. **Vollständigkeit:** Das Buch erklärt auch Prinzipien wie LSP und ISP einzeln. Alle am 28. Dezember 2026 vorgeschlagenen Ergänzungen kommen hinein, darunter das Kapitel @verteilte-systeme.

Vorschläge, leicht zu ändern:

16. **Die drei Sprachen** sind Python, Go und Rust. C kommt dazu, um Probleme zu zeigen. Im Browser JavaScript, für Datenbanken SQL, für logische Programmierung ein kurzes Beispiel in Prolog.
17. **Eine führende Sprache je Kapitel.** Die anderen kommen dazu, wo der Vergleich etwas lehrt.
18. **Die KI wächst mit:** Sie erklärt in Teil I, schreibt in Teil II Code zum Prüfen und baut in Teil III als Agent ganze Funktionen.
19. **Das Gedächtnis wächst** vom Skript über den Dienst im Netz zu Cloud und KI. Der Befehl heißt `merk`.
20. **Titel:** „Art of Coding“, nach dem Namen des Projekts.
21. **Sprache des Buchs:** Deutsch mit der Anrede „du“, wie im Security Book.
22. **Leser:** Teil I beginnt ohne Vorkenntnisse. Wer schon programmiert, kann mit @speicher oder Teil II anfangen.
23. **Cloud und KI:** Erklärungen gelten für alle Anbieter, die Übungen zeigen je einen. Welche das sind, ist offen.
24. **Umfang:** kein Seitenlimit.
25. **Gastkapitel:** Smalltalk, Racket und Haskell bekommen je ein kurzes Kapitel, Pharo wird installiert. Die Linie von Lisp über Scheme zu Racket steht in @racket.
26. **Weitere Menschen** neben den vier genannten, siehe die Übersicht oben.
27. **Zeile „Wozu“:** Jedes Kapitel sagt kurz, warum sein Thema allein und mit KI wichtig ist.
28. **Nicht im Buch:** Apps für Telefon und Schreibtisch, die Mathematik des maschinellen Lernens und formale Beweise. Jedes davon braucht ein eigenes Buch.

## 4. Werkzeuge

Versionen, Systeme und Lizenzen werden beim Schreiben des jeweiligen Kapitels geprüft und dann hier ergänzt.

| Werkzeug | Gruppe | Zweck | Systeme | Lizenz | Kapitel |
|---|---|---|---|---|---|
| Python | Sprache | Skripte, Auswertung, KI | [PRÜFEN] | [PRÜFEN] | ab @erstes-programm |
| Racket | Gastsprache | Code als Daten und Makros | [PRÜFEN] | [PRÜFEN] | @racket |
| Pharo (Version 14 seit Oktober 2026) | Gastsprache | Smalltalk mit Image und virtueller Maschine | [PRÜFEN] | MIT, Teile Apache 2.0 | @smalltalk |
| GHC | Gastsprache | Haskell übersetzen und ausprobieren | [PRÜFEN] | [PRÜFEN] | @haskell |
| SWI-Prolog | Sprache | Ein kurzes Beispiel für logische Programmierung | [PRÜFEN] | [PRÜFEN] | @deklarativ |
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
