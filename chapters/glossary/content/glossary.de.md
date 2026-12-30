# Glossar

**Lernziel:** Nach diesem Kapitel kannst du jeden Fachbegriff des Buches nachschlagen und ähnliche Begriffe voneinander abgrenzen.

**Voraussetzungen:** keine. Du kannst jederzeit hierher blättern.

Jeder Eintrag nennt den deutschen Begriff, die englische Bezeichnung und das Kapitel mit der ausführlichen Erklärung. Die englische Form brauchst du, sobald du Handbücher oder Fehlermeldungen liest. Umlaute sind wie der Grundbuchstabe einsortiert.

## Begriffe von A bis Z {#terms-from-a-to-z}

### A

**Abfrage** (query). A question to a collection of data that describes the wanted answer. *Kapitel @declarative*

**Abfrageplaner** (query planner). The part of a database that chooses the steps with which a query is answered. *Kapitel @declarative*

**Abgegrenzter Kontext** (bounded context). The area in which a word of the subject has exactly one meaning. *Kapitel @architecture*

**Abgeschottete Umgebung** (sandbox). An environment in which a program finds only what was put there, so that it can do no harm outside. *Kapitel @ai-agents*

**Abhängigkeit** (dependency). Something that a program cannot be built or run without, often a library from other people. *Kapitel @source-to-machine*

**Abhängigkeitsinjektion** (dependency injection). A part receives from outside what it needs, such as a clock or a database, and does not get it itself. *Kapitel @design-patterns*

**Abkündigung** (deprecation). Marking something as still working but no longer to be used, because it will be removed. *Kapitel @teams*

**Abnahmekriterium** (acceptance criterion). A condition with a clear yes or no that a result must meet before it is accepted. *Kapitel @coding-with-ai*

**Abrufgestützte Erzeugung** (retrieval-augmented generation). A way to answer questions in which a search first finds fitting texts and a language model then writes the answer from them, RAG for short. *Kapitel @answers-with-sources*

**Abstrakter Datentyp** (abstract data type). A kind of data described only by its operations and what they promise, while the way it is stored stays hidden. *Kapitel @data-structures*

**Abstraktion** (abstraction). A description that keeps what matters to the user of a thing and leaves out how it works inside. *Kapitel @design*

**Abwärtskompatibilität** (backward compatibility). A new version still works with everything that was made for the old one. *Kapitel @networking*

**ACID**. Four promises of a transaction: all or nothing, within the rules, not seen half done, and lasting. *Kapitel @databases*

**Adapter** (adapter). A thin part between two others that do not fit together; it translates the calls of one into the form of the other. *Kapitel @design-patterns*

**Adresse** (address). The number of a place in the computer's memory. *Kapitel @memory*

**Agentenschleife** (agent loop). The repeated sequence in which a model is asked, its request is carried out and the result goes back to it. *Kapitel @ai-agents*

**Ähnlichkeitsmaß** (similarity measure). A calculation that turns two vectors into one number that says how alike they are. *Kapitel @semantic-search*

**Alarm** (alert). A message to a human that a program sends because a rule has been broken. *Kapitel @operations*

**Algorithmus** (algorithm). A series of exact steps that leads from an input to a result and comes to an end. *Kapitel @algorithms*

**Allgegenwärtige Sprache** (ubiquitous language). The same words for the same things in conversations about the subject and in the code. *Kapitel @architecture*

**Altsystem** (legacy system). Software that somebody depends on and that nobody dares to change any more, often because it has no tests. *Kapitel @other-peoples-code*

**Amdahlsches Gesetz** (Amdahl's law). The rule that the part of a program that stays as it is limits how much faster the whole can become. *Kapitel @faster*

**Anbieterbindung** (vendor lock-in). The state in which leaving a provider has become so expensive that you stay. *Kapitel @cloud*

**Anforderung** (requirement). A statement about what a program must do or be, written so that somebody can check whether it holds. *Kapitel @scoping*

**Anfragebegrenzung** (rate limiting). Accepting only a certain number of requests in a certain time. *Kapitel @web-application*

**Antimuster** (anti-pattern). A solution that looks good at first, is chosen again and again, and does more harm than good. *Kapitel @design-patterns*

**Antworten statt Daten** (answers instead of data). A part of a system answers a question, such as yes or no, and does not hand over the data behind it. *Kapitel @architecture*

**Anweisung** (statement). One step in a program that tells the computer to do something. *Kapitel @first-program*

**API-Versionierung** (API versioning). Offering the old and the new form of an interface side by side for a while. *Kapitel @networking*

**Architekturentscheidung** (architecture decision record). A short text beside the code that records a decision with its reasons and its drawbacks. *Kapitel @architecture*

**Architekturmuster** (architectural pattern). A proven arrangement for a whole system, such as layers or services. *Kapitel @architecture*

**Assembler** (assembly language). A way to write machine instructions with short names instead of numbers. *Kapitel @source-to-machine*

**Asynchrone Programmierung** (asynchronous programming). A style in which a function gives up its turn while it waits, so that others can continue. *Kapitel @concurrency*

**Atomarer Vorgang** (atomic operation). An operation that happens completely or not at all, so that nobody ever sees it half done. *Kapitel @files-and-errors*

**Attention** (attention). The part of a language model that works out, for each token, how much each earlier token matters to it. *Kapitel @understanding-ai*

**Aufrufstapel** (call stack). The area of memory with the variables of all functions that are running, from which a function's block disappears when it returns. *Kapitel @memory*

**Aufzählung** (enumeration). A type whose few possible values are all listed by name. *Kapitel @types*

**Ausdruck** (expression). A piece of code that is worked out to one value, such as a sum or a comparison. *Kapitel @building-blocks*

**Ausleihe** (borrowing). Handing over a reference to a value in Rust while its owner stays the owner. *Kapitel @memory*

**Ausnahme** (exception). A report that a step could not be done, which leaves the normal course of the program until some place catches it, or ends the program if none does. *Kapitel @files-and-errors*

**Auswertung** (evaluation). Working out the result of an expression or a tree, usually from the bottom to the top. *Kapitel @query-language*

**Authentifizierung** (authentication). Checking who somebody is, for example with a password. *Kapitel @web-application*

**Autorisierung** (authorization). Deciding what somebody is allowed to do. *Kapitel @web-application*

### B

**Backend** (backend). The part of a web application that runs on the server, out of reach of the visitor, who can change everything in the browser. *Kapitel @web-application*

**Barrierefreiheit** (accessibility). The property of a program that people can use it whatever they see, hear or type with. *Kapitel @web-application*

**Baum** (tree). A structure of points, called nodes, in which every node except the topmost has exactly one parent, like folders in folders. *Kapitel @data-structures*

**Bauwerkzeug** (build system). A tool that knows what each part of a program is made from and builds only what is necessary. *Kapitel @source-to-machine*

**Bedarfsauswertung** (lazy evaluation). A way to run programs in which an expression is calculated only when its value is needed, and only as far as needed. *Kapitel @haskell*

**Bedingung** (condition). An expression that is true or false and decides whether a part of the program runs. *Kapitel @building-blocks*

**Bedrohungsmodell** (threat model). An ordered answer to the question who could do harm to a program, in which way, and what stops it. *Kapitel @secure-programs*

**Beobachtbarkeit** (observability). The property of a system that you can find out from outside what happens inside it, also for questions that nobody had planned. *Kapitel @operations*

**Beobachter** (observer). A part that is told when something happens, without the reporting part knowing who it is. *Kapitel @design-patterns*

**Besitz** (ownership). Rust's rule that every value has exactly one owner and is cleared away when that owner goes out of scope. *Kapitel @memory*

**Besucher** (visitor). An operation on a tree, with one function for each kind of node, that stands outside the nodes. *Kapitel @design-patterns*

**Betriebssystemkern** (kernel). The innermost part of an operating system, which alone works with the hardware and decides what each program may do. *Kapitel @operating-system*

**Beweisassistent** (proof assistant). A tool in which a person or an AI writes a proof step by step and the machine checks each step, such as Lean, Rocq or Isabelle. *Kapitel @machine-proofs*

**Bewertung** (answer evaluation). Asking a fixed set of questions with known right answers, and counting separately how often the search, the source and the content were right. *Kapitel @answers-with-sources*

**Bibliothek** (library). A collection of finished code that other programs use. *Kapitel @source-to-machine*

**Binäre Suche** (binary search). A search in sorted data that looks into the middle and rules out half of the rest with each step. *Kapitel @algorithms*

**Binder** (linker). The tool that joins the translated pieces of a program into one file and fills in the addresses. *Kapitel @source-to-machine*

**Bit** (bit). The smallest piece of information in a computer, either 0 or 1. *Kapitel @numbers-and-text*

**Block** (block). A group of statements that belong together, marked by brackets, indentation or parentheses. *Kapitel @reading-code*

**Bus-Faktor** (bus factor). The number of people who would have to leave before a project is in serious trouble. *Kapitel @teams*

**Byte** (byte). A group of eight bits, which can hold 256 different patterns. *Kapitel @numbers-and-text*

### C

**Cache-Invalidierung** (cache invalidation). Throwing away a kept copy, or marking it as wrong, when the original has changed. *Kapitel @distributed-systems*

**Canary Release** (canary release). A new version goes to a few computers or users first, and to the others only if these stay well. *Kapitel @operations*

**CAP-Theorem** (CAP theorem). If messages between copies can get lost, no system can guarantee both that all copies behave like one and that every request gets an answer. *Kapitel @distributed-systems*

**Charakterisierungstest** (characterization test). A test that records what an existing program does, right or wrong, so that a change cannot alter it unnoticed. *Kapitel @other-peoples-code*

**Clean Code**. A name for code that is easy to read and to change, after a book by Robert C. Martin. *Kapitel @clean-code*

**Client** (client). A program that asks another program for something, usually over a network. *Kapitel @networking*

**Client-Server-Modell** (client-server model). An arrangement in which one side has the data and the rules, and any number of others ask it. *Kapitel @architecture*

**Closure** (closure). A function together with the variables that were around it when it was made; it keeps them as long as it lives. *Kapitel @racket*

**Cloud** (cloud). Computers and services of a provider that you rent over the network within minutes and pay for by use. *Kapitel @cloud*

**Code-Eigentum** (code ownership). The agreement in a team about who may change which part of a program, and who looks after it. *Kapitel @teams*

**Codedurchsicht** (code review). Reading a change to a program carefully before it is merged, usually by somebody other than its author. *Kapitel @versions*

**Codeerzeugung** (code generation). Having source code or machine instructions written by a program, by fixed rules or by an AI. *Kapitel @coding-with-ai*

**Codegeruch** (code smell). Something on the surface of a program that often, but not always, points to a deeper problem. *Kapitel @clean-code*

**Commit** (commit). A kept state of all files in a repository, with author, time, message and a reference to the state before it. *Kapitel @versions*

**Container** (container). A process, or a few of them, to which the kernel shows a world of its own, with separate files, network and users. *Kapitel @containers*

**Container-Image** (container image). A packed folder tree with a program, everything that it needs and a note on how to start it, from which any number of containers can be started. *Kapitel @containers*

**Cookie** (cookie). A small value that a server gives to a browser and that the browser sends back to it with every request. *Kapitel @web-application*

**Copyleft** (copyleft). A condition in some licenses: whoever passes the program on, also a changed one, must do so under the same license and with the source code. *Kapitel @other-peoples-code*

**Cross-Site-Request-Forgery** (cross-site request forgery). An attack, CSRF for short, in which a foreign web page makes the browser of a logged-in visitor send a request. *Kapitel @web-application*

**Cross-Site-Scripting** (cross-site scripting). An attack, XSS for short, in which a stranger's text runs as a program in somebody else's web page. *Kapitel @web-application*

**CSS**. Cascading Style Sheets, the rules that say how the parts of a web page look. *Kapitel @web-application*

**Currying** (currying). Treating a function with several inputs as one that takes the first input and returns a function for the rest. *Kapitel @haskell*

### D

**Dafny**. A programming language in which conditions and invariants stand beside the code, and a tool proves or refuses them. *Kapitel @machine-proofs*

**Dateipfad** (path). The description of where a file or folder is, with the names of the folders on the way. *Kapitel @files-and-errors*

**Dateirechte** (file permissions). The notes on a file or folder that say who may read, change or start it. *Kapitel @operating-system*

**Datenbankindex** (database index). An extra, sorted structure that leads quickly from a value to the rows that contain it. *Kapitel @databases*

**Datensatz** (record). A value made of a fixed number of named fields that belong together. *Kapitel @data-structures*

**Datenschutz durch Technikgestaltung** (privacy by design). Protecting personal data through the way a system is arranged, from the first drawing on. *Kapitel @architecture*

**Datenstruktur** (data structure). A way of arranging data so that certain operations on it are fast. *Kapitel @data-structures*

**Datenwettlauf** (data race). Two activities use the same place in memory without an agreed order, and at least one of them writes. *Kapitel @concurrency*

**Debugger** (debugger). A tool that carries out another program step by step, stops it and shows its variables. *Kapitel @debugging*

**Deklaration** (declaration). The place in a program where a name is introduced and gets its meaning, such as a variable or a function. *Kapitel @reading-code*

**Deklarative Programmierung** (declarative programming). A style in which the program describes the result and other software finds the steps that lead there. *Kapitel @declarative*

**Dekorierer** (decorator). A wrapper that looks from outside like the thing inside, passes every call on and adds something of its own. *Kapitel @design-patterns*

**Delta-Debugging** (delta debugging). A method that makes the input of a failing program smaller by taking parts away and trying again, until every part left is needed. *Kapitel @debugging*

**Dienst** (service). A program that the system starts, watches and keeps running in the background, without a window of its own. *Kapitel @operating-system*

**Digitale Signatur** (digital signature). A value calculated from a text with a private key, with which everybody who has the public key can check who signed the text and that it is unchanged. *Kapitel @secure-programs*

**Direkte Manipulation** (direct manipulation). To see things on the screen, touch and change them at once, instead of describing the change in a command. *Kapitel @usability*

**DNS**. The Domain Name System, a worldwide directory that leads from names such as www.example.org to addresses. *Kapitel @networking*

**Dokumentation** (documentation). Texts that explain a program to the people who use, call or change it. *Kapitel @clean-code*

**DOM**. The Document Object Model, the tree of objects into which a browser turns a page and which programs can change. *Kapitel @web-application*

**Domänengetriebener Entwurf** (domain-driven design). Building the code around a model of the subject, together with people who know the subject. *Kapitel @architecture*

**Domänenspezifische Sprache** (domain-specific language). A small language made for one single task, such as asking for notes. *Kapitel @query-language*

**DRY-Prinzip** (DRY principle). The advice "don't repeat yourself": every piece of knowledge has one place in the program that decides it. *Kapitel @clean-code*

**Dynamische Programmierung** (dynamic programming). A way to build algorithms that solves a large task from the stored answers to smaller ones, so that none is computed twice. *Kapitel @algorithms*

**Dynamische Typisierung** (dynamic typing). The types belong to the values and are checked while the program runs, at the moment of each operation. *Kapitel @types*

### E

**Editor** (editor). A program for writing plain text without fonts or layout, such as source code. *Kapitel @first-program*

**Eigenschaftsbasierter Test** (property-based testing). Testing a statement that must hold for all inputs with many random inputs, in search of one that breaks it. *Kapitel @haskell*

**Einarbeitung** (onboarding). The way of a new person in a team to the first change of their own. *Kapitel @teams*

**Eine Zuständigkeit** (single responsibility principle). The rule that a part of a program should have only one reason to change. *Kapitel @solid*

**Eingabe und Ausgabe** (input and output). Everything that comes into a program from outside, and everything that it gives away. *Kapitel @building-blocks*

**Embedding** (embedding). A row of numbers that a model calculates from a text, so that texts with a similar meaning get similar rows. *Kapitel @semantic-search*

**Entropie** (entropy). The average information of one character or message, in bits: the more predictable, the less. *Kapitel @information*

**Entwurf durch Vertrag** (design by contract). A way of building programs in which each function states what it needs from its caller and what it promises in return. *Kapitel @design*

**Entwurfsmuster** (design pattern). A proven solution for a problem of design that keeps returning, described with its name, its use and its price. *Kapitel @design-patterns*

**Ereignisgesteuerte Architektur** (event-driven architecture). An arrangement in which parts announce what has happened and do not know who reacts to it. *Kapitel @architecture*

**Erfolgsmaß** (success metric). A number that is chosen before building, together with the value from which on the result counts as a success. *Kapitel @scoping*

**Ergebnistyp** (result type). A type whose value is either a result or an error, such as Result in Rust. *Kapitel @files-and-errors*

### F

**Fabrik** (factory). The one place in a program that decides which thing is made or chosen, so that the others need not know. *Kapitel @design-patterns*

**Fairness** (fairness). The assumption that a step which stays possible, or becomes possible again and again, happens at some point. *Kapitel @model-checking*

**Fakt** (fact). In logic programming, a statement that is taken as true without conditions. *Kapitel @declarative*

**Fassade** (facade). A simple entrance to several parts that belong together, so that a user need not know them one by one. *Kapitel @design-patterns*

**Fehlerkorrektur** (error correction). Extra bits that are chosen so that the receiver can find and repair errors without asking again. *Kapitel @information*

**Fehlermeldung** (error message). The text by which a program says what went wrong and, if it is a good one, what to do now. *Kapitel @usability*

**Fehlerrückführung** (backpropagation). A method of training: calculate backwards from the error, layer by layer, how much each weight contributed to it. *Kapitel @understanding-ai*

**Fehlerursache** (root cause). The first place in the chain that leads to a fault: if it is changed, the fault cannot come from there again. *Kapitel @debugging*

**Fehlerweitergabe** (error propagation). The way of an error from the function where it happens to its caller, and on until somebody handles it. *Kapitel @files-and-errors*

**Fehlerwert** (error value). An ordinary value that a function returns to say what went wrong, as usual in Go. *Kapitel @files-and-errors*

**Feld** (array). A row of values of the same size that lie directly behind each other in memory, so that each is reached at once by its number. *Kapitel @data-structures*

**Fitts' Gesetz** (Fitts's law). The time to hit a target grows with its distance and shrinks with its size. *Kapitel @usability*

**Formale Verifikation** (formal verification). To prove by the rules of logic, and let a tool check it, that a program keeps a precisely written promise. *Kapitel @machine-proofs*

**Formatierer** (formatter). A program that rewrites the layout of source code according to fixed rules without changing its meaning. *Kapitel @clean-code*

**Framework** (framework). A foundation of ready-made code that has the main program and calls the parts that you fill in, where a library waits to be called. *Kapitel @other-peoples-code*

**Fremdschlüssel** (foreign key). A column whose value is the primary key of a row in another table. *Kapitel @databases*

**Fremdschnittstelle** (foreign function interface). The way in which a program calls functions that were written in another language. *Kapitel @faster*

**Frontend** (frontend). The part of a web application that runs in the browser of the visitor. *Kapitel @web-application*

**Funktion** (function). A named part of a program that does one task and can be called from many places. *Kapitel @functions-and-lists*

**Funktion höherer Ordnung** (higher-order function). A function that takes another function as an input or returns one. *Kapitel @styles*

**Funktionale Programmierung** (functional programming). A style in which a program consists of functions that calculate new values and change nothing. *Kapitel @styles*

**Funktionsschalter** (feature flag). A switch that decides while a program runs whether a new part is visible, and for whom. *Kapitel @delivery*

### G

**Ganzzahl** (integer). A whole number, positive, negative or zero. *Kapitel @numbers-and-text*

**Gebrauchstauglichkeit** (usability). How well certain people reach their goal with a program in a certain situation, with how much effort, and how content they are. *Kapitel @usability*

**Gegenbeispiel** (counterexample). A series of steps that leads to a state in which a claimed rule is broken. *Kapitel @model-checking*

**Gegenprobe** (counter-check). A trial that should fail, for example a fault put in on purpose, to show that a test can turn red at all. *Kapitel @first-tests*

**Geheimnis** (secret). A short text such as a password or key that gives power to whoever has it. *Kapitel @secure-programs*

**Geheimnisprinzip** (information hiding). Giving each decision that may change to one module, so that no other part of the program relies on it. *Kapitel @design*

**Gemeinsamer Speicher** (shared memory). Memory that several activities read and change. *Kapitel @concurrency*

**Genauigkeit** (precision). The share of right results among all results that a search returns. *Kapitel @semantic-search*

**Generischer Typ** (generic type). A type or function with a gap for another type, such as a list of anything, that is filled in when it is used. *Kapitel @types*

**Gesetz von Demeter** (law of Demeter). The rule that a function should call only functions of its own object, of what it was given and of what it has made itself. *Kapitel @design*

**Gewicht** (weight). One of the many numbers inside a model that are set during training and decide what it calculates. *Kapitel @understanding-ai*

**Gieriges Verfahren** (greedy algorithm). An algorithm that takes what looks best at each step and never takes a decision back. *Kapitel @algorithms*

**Gleitkommazahl** (floating-point number). A number with a point that is stored with limited accuracy, so that 0.1 is only nearly a tenth. *Kapitel @numbers-and-text*

**Goroutine** (goroutine). A function in the language Go that takes turns with others or runs beside them, and costs very little. *Kapitel @concurrency*

**Grammatik** (grammar). The rules that say which sentences belong to a language and how they are built. *Kapitel @query-language*

**Graph** (graph). A structure of points, called nodes, and any connections between them, circles included, like a network of paths. *Kapitel @data-structures*

**Grenzfall** (edge case). An input at a place where something begins, ends or is missing, such as an empty text or the last free day. *Kapitel @first-tests*

**Großrechner** (mainframe). A large computer that many users share and that runs without a break for many years. *Kapitel @history*

**Gültigkeitsbereich** (scope). The part of a program in which a name is valid. *Kapitel @functions-and-lists*

### H

**Halde** (heap). The area of memory for data that outlives a function call or whose size is not known in advance. *Kapitel @memory*

**Halluzination** (hallucination). A statement by an AI that sounds plausible and is false. *Kapitel @ai-as-tutor*

**Halteproblem** (halting problem). The question whether a given program will ever stop, which no program can answer for all programs. *Kapitel @query-language*

**Haltepunkt** (breakpoint). A mark at a line of a program at which the debugger stops before the line is carried out. *Kapitel @debugging*

**Hashtabelle** (hash table). An array of places in which a number calculated from the key says where a value is stored. *Kapitel @data-structures*

**Heuristik** (heuristic). A rule that usually gives a good result quickly and does not promise the best one. *Kapitel @algorithms*

**Hexagonale Architektur** (hexagonal architecture). An arrangement with the rules in the middle and everything technical, such as web and database, connected from outside; also called ports and adapters. *Kapitel @architecture*

**Hoare-Tripel** (Hoare triple). A program between two sentences: if the first is true and the program comes to an end, the second is true afterwards. *Kapitel @reasoning*

**Homoikonizität** (homoiconicity). The property of a language that its programs are written in the form of its own ordinary data, so that a program can read and build programs. *Kapitel @racket*

**HTML**. The HyperText Markup Language, which says what the parts of a web page are: headings, paragraphs, links, forms. *Kapitel @web-application*

**HTTP**. The Hypertext Transfer Protocol of the web: one request, one answer, with a status that says whether it worked. *Kapitel @networking*

**Huffman-Kodierung** (Huffman coding). A way to give frequent characters short codes and rare ones long codes, so that the text gets as short as possible. *Kapitel @information*

**Hybride Suche** (hybrid search). A search that joins the hits for the words of a question with the hits for its meaning. *Kapitel @semantic-search*

### I

**Idempotenz** (idempotence). The property of an operation that doing it several times has the same effect as doing it once. *Kapitel @distributed-systems*

**Image-Schicht** (image layer). The files that one step in building a container image has added, changed or deleted; an image is a stack of such layers. *Kapitel @containers*

**Imperative Programmierung** (imperative programming). A style in which a program is a series of steps that change variables. *Kapitel @styles*

**Inferenz** (inference). Using a finished model to calculate an answer, without changing its weights. *Kapitel @understanding-ai*

**Information** (information). What the receiver of a message could not have known before, measured in bits. *Kapitel @information*

**Infrastruktur als Code** (infrastructure as code). Describing servers, networks and settings in files under version control, from which a tool sets them up. *Kapitel @delivery*

**Infrastruktur als Dienst** (infrastructure as a service). Renting servers, disks and networks, while you look after everything from the operating system up yourself. *Kapitel @cloud*

**Integrationstest** (integration test). A test that checks whether several parts of a program work together. *Kapitel @first-tests*

**Interpreter** (interpreter). A program that reads source code and carries it out right away, at every start. *Kapitel @first-program*

**Invariante** (invariant). A statement about an object that is true whenever somebody looks at it from outside. *Kapitel @design*

**Iteration** (iteration). One round of building, trying out and deciding what comes next, with something usable at its end. *Kapitel @scoping*

**Iterator** (iterator). Something that hands out the elements of a collection one after the other, without showing how they are kept. *Kapitel @design-patterns*

### J

**JavaScript**. The programming language that every web browser runs. *Kapitel @web-application*

**JIT-Übersetzung** (just-in-time compilation). Translating the parts of a program that are used often into machine instructions while the program is running. *Kapitel @source-to-machine*

**JSON**. A text format for data with named fields and lists, which nearly every language can read. *Kapitel @networking*

### K

**Kanal** (channel). A connection through which one activity hands values to another, one after the other. *Kapitel @concurrency*

**Kapselung** (encapsulation). Hiding the inside of an object, so that others use only its functions and the inside can change. *Kapitel @styles*

**KI-Agent** (AI agent). A program that lets a language model decide on the next step, carries it out and shows the model the result, until a goal is reached. *Kapitel @ai-agents*

**KI-Assistent** (AI assistant). A program that answers questions and requests in ordinary language by writing a text that fits them. *Kapitel @ai-as-tutor*

**KISS-Prinzip** (KISS principle). The advice "keep it simple, stupid": of two solutions that work, take the one with less to understand. *Kapitel @clean-code*

**Klasse** (class). The plan for objects of one kind: which data they keep and which functions work on it. *Kapitel @styles*

**Kleinstes nützliches Produkt** (minimum viable product). The smallest version of a program that is already of use to somebody and shows whether the idea is right, MVP for short. *Kapitel @scoping*

**Kohäsion** (cohesion). How closely the things inside one part of a program belong together. *Kapitel @design*

**Kommando** (command). An action kept as a value, so that it can be stored, carried out later or taken back. *Kapitel @design-patterns*

**Kommandozeile** (command line). The place where you start programs by typing their names, one line at a time. *Kapitel @first-program*

**Kommentar** (comment). A line in a program that is there for people and that the computer skips. *Kapitel @first-program*

**Komposition** (composition). Building an object by giving it other objects as parts, in place of inheriting from them. *Kapitel @solid*

**Kompositum** (composite). A structure in which a whole is made of parts of the same kind, so that both are treated alike. *Kapitel @design-patterns*

**Konflikt** (conflict). A place that both sides of a merge have changed in different ways, so that a person must decide. *Kapitel @versions*

**Kontext** (context). Everything an AI has in front of it for an answer: the prompt, the earlier conversation and attached files. *Kapitel @ai-as-tutor*

**Kontextfenster** (context window). The largest number of tokens that a language model can take into account at once, including its own answer. *Kapitel @understanding-ai*

**Kontinuierliche Auslieferung** (continuous delivery). Keeping software in a state in which it can be delivered at any time, in one step. *Kapitel @delivery*

**Kontinuierliche Integration** (continuous integration). Bringing everybody's work together in small pieces at least once a day, with a machine that builds and tests each piece. *Kapitel @delivery*

**Koordinierte Offenlegung** (coordinated disclosure). An agreement to report a hole in private first and to publish the details once the repair is out. *Kapitel @secure-programs*

**Kopplung** (coupling). How much one part of a program has to know about another, and so how easily a change in one breaks the other. *Kapitel @design*

**Kryptografische Hashfunktion** (cryptographic hash function). A calculation that gives every content a number of fixed length, for which nobody can practically find two contents with the same result. *Kapitel @data-structures*

### L

**Laufzeitkomplexität** (time complexity). How the running time of an algorithm depends on the size of its input. *Kapitel @algorithms*

**Laufzeitumgebung** (runtime). The code that a language needs to be present whenever one of its programs runs, for example to clear up memory. *Kapitel @source-to-machine*

**Lean**. A functional language and proof assistant, used for mathematics and for proofs about programs. *Kapitel @machine-proofs*

**Lebendigkeitseigenschaft** (liveness property). A rule that says that something good happens in the end. *Kapitel @model-checking*

**Lebensdauer** (lifetime). The part of a program in which a reference may be used, because the value it leads to still exists. *Kapitel @memory*

**Lemma** (lemma). A sentence with a proof of its own that serves other proofs as a step. *Kapitel @machine-proofs*

**Letztendliche Konsistenz** (eventual consistency). The promise that all copies become the same in the end, once nobody changes anything and messages get through again. *Kapitel @distributed-systems*

**Lexer** (lexer). The part of a program that cuts a text into pieces and says of what kind each one is. *Kapitel @query-language*

**Lieferkette** (supply chain). Everything through which foreign code reaches a program: authors, accounts, repositories, package servers and build tools. *Kapitel @other-peoples-code*

**Linter** (linter). A program that reads source code and reports suspicious places without running it. *Kapitel @clean-code*

**Liskovsches Substitutionsprinzip** (Liskov substitution principle). The rule that every implementation keeps what its interface promises, so that one can take the place of another. *Kapitel @solid*

**Liste** (list). Many values in a fixed order under one name. *Kapitel @functions-and-lists*

**Literal** (literal). A value that is written down in the program as it is, such as 50 or "tea". *Kapitel @reading-code*

**Live-Programmierung** (live programming). Changing a program while it runs and seeing the effect at once, without a restart. *Kapitel @smalltalk*

**Lizenz** (license). The text in which authors allow others to use their work, and under which conditions. *Kapitel @other-peoples-code*

**Lochkarte** (punched card). A piece of cardboard with 80 columns, in which holes stood for characters; one line of a program or of data. *Kapitel @history*

**Logische Programmierung** (logic programming). A style in which a program consists of facts and rules, and running it means looking for a proof for a question. *Kapitel @declarative*

**Logische Uhr** (logical clock). A counter that orders events by who could have known of what, without asking the time of day. *Kapitel @distributed-systems*

**Lokalität** (locality). The habit of programs to use the same data again soon, or data that lies close to it in memory. *Kapitel @faster*

**Löschkonzept** (deletion policy). A plan that says for each kind of data how long it is kept, what starts the clock and what deletes it. *Kapitel @operations*

### M

**Makro** (macro). A rule that turns a piece of code into other code before the program runs. *Kapitel @racket*

**Manuelle Speicherverwaltung** (manual memory management). The program itself must ask for memory and give each piece back exactly once, as in C. *Kapitel @memory*

**Map** (map). A collection that finds a value by its key instead of by its position, called a dictionary in Python. *Kapitel @functions-and-lists*

**Maschinelles Lernen** (machine learning). Setting the numbers in a program with the help of many examples, instead of writing the rules by hand. *Kapitel @understanding-ai*

**Maschinenbefehl** (machine instruction). A single step that a processor can carry out itself, stored as a number of a few bytes. *Kapitel @source-to-machine*

**Menge** (set). A collection in which every value occurs only once. *Kapitel @data-structures*

**Mensch in der Schleife** (human in the loop). A person without whose decision a certain step of an automatic process does not happen. *Kapitel @ai-agents*

**Mentales Modell** (mental model). What a user believes about how a program works inside. *Kapitel @usability*

**Messwert** (metric). A number that a program keeps counting while it runs, such as answered requests or used tokens. *Kapitel @operations*

**Microservice** (microservice). A small program with its own data that does one part of a larger application and can be replaced by itself. *Kapitel @architecture*

**Migration** (migration). A step that brings the schema of a database with all its data from one version to the next. *Kapitel @databases*

**Minimalbeispiel** (minimal example). A case that shows a fault and from which nothing more can be taken away without losing it. *Kapitel @debugging*

**Minimale Rechte** (least privilege). The rule that every person and every program gets only the rights that the task needs. *Kapitel @operating-system*

**Mock** (mock object). A test double that knows which calls to expect and checks whether they were made. *Kapitel @first-tests*

**Model Checking** (model checking). To let a program visit every state that a model can reach, and look for one that breaks a rule. *Kapitel @model-checking*

**Model Context Protocol**. An open agreement, MCP for short, on how an assistant finds and uses the tools of other programs. *Kapitel @ai-agents*

**Modell eines Entwurfs** (model of a design). A small picture of a system for a checker: a state of a few values, and the steps that can follow. *Kapitel @model-checking*

**Modul** (module). A part of a program with a border: outside, what others may use, and inside, the rest. *Kapitel @design*

**Modus** (mode). A state of a program in which the same action has another effect than usual. *Kapitel @usability*

**Monade** (monad). A type with a rule for chaining steps in which each step uses the result of the one before, for example steps that may find nothing. *Kapitel @haskell*

**Monolith** (monolith). A program that is built, started and updated as a whole. *Kapitel @architecture*

**Musterabgleich** (pattern matching). Choosing a case by the shape of a value and giving names to its parts in the same step. *Kapitel @haskell*

**Mutationstest** (mutation testing). A way to judge tests: change the program in one small place and see whether the tests notice. *Kapitel @first-tests*

### N

**Nachbedingung** (postcondition). What a function promises to be true after it has ended. *Kapitel @design*

**Nachbetrachtung** (postmortem). A written review after an outage: what happened, what made it possible, and who changes what by when. *Kapitel @operations*

**Nachricht** (message). A request to an object, with a name and sometimes further objects; the object itself decides which code answers it. *Kapitel @smalltalk*

**Nachrichtenaustausch** (message passing). A way of working together in which activities share no data and send each other messages. *Kapitel @concurrency*

**Nachrichtenwarteschlange** (message queue). A store between two programs in which one leaves messages or jobs and the other takes them out when it has time. *Kapitel @distributed-systems*

**Nachtrainieren** (fine-tuning). Training a finished model a little further with examples for one purpose. *Kapitel @understanding-ai*

**Nebenläufigkeit** (concurrency). Several activities are under way in the same period of time and may take turns. *Kapitel @concurrency*

**Nichtrelationale Datenbank** (NoSQL database). A database that does not arrange its data in tables with fixed columns, for example by key or as whole documents. *Kapitel @databases*

**Normalisierung** (normalization). Splitting tables until each fact is stored in one place only. *Kapitel @databases*

**Nullwert** (null). A special value that stands for a missing one and that many languages accept in place of any reference. *Kapitel @types*

### O

**O-Notation** (big O notation). A short way to say how the number of steps grows at most with the amount of data, such as O(n²) for four times the work with twice the data. *Kapitel @algorithms*

**OAuth 2.0**. A standard with which an application gets limited access to somebody's data at another service without knowing the password. *Kapitel @web-application*

**Objekt** (object). Data together with the functions that work on it, made from a class in most languages. *Kapitel @styles*

**Objektorientierte Programmierung** (object-oriented programming). A style in which a program consists of objects that keep their own data and are asked to do things. *Kapitel @styles*

**Offen-geschlossen-Prinzip** (open-closed principle). The rule that a part of a program should be built so that it can be extended without changing what exists. *Kapitel @solid*

**Open Source** (open source). Software under a license that lets everybody get the source, change it and pass it on, for any purpose. *Kapitel @other-peoples-code*

**OpenID Connect**. A standard on top of OAuth 2.0 in which one service tells another, with a signature, who has logged in. *Kapitel @web-application*

**Operator** (operator). A sign or word that combines or compares values, such as + or and. *Kapitel @building-blocks*

**Operatorrangfolge** (precedence). The rule that says which operator takes its neighbors first, such as multiplication before addition. *Kapitel @reading-code*

**Optionaler Typ** (optional type). A type that says openly that a value may be missing, so that the case cannot be forgotten. *Kapitel @types*

**Orchestrierung** (orchestration). The work of a program that runs many containers on several computers and keeps them in the state that somebody has described. *Kapitel @containers*

### P

**Paarprogrammierung** (pair programming). Two people work on the same change at the same time, one typing, the other watching and thinking ahead. *Kapitel @teams*

**Paketverwaltung** (package manager). A program that finds libraries, chooses their versions, fetches them together with everything they need, and notes the result. *Kapitel @other-peoples-code*

**Parallelität** (parallelism). Several activities are carried out at the same instant, for example on several cores, the calculating units of a processor. *Kapitel @concurrency*

**Parameter** (parameter). A name in a function for a value that the caller hands over. *Kapitel @functions-and-lists*

**Parametrische Polymorphie** (parametric polymorphism). The same code works for many types because the type is a gap that is filled in when it is used. *Kapitel @solid*

**Paritätsbit** (parity bit). An extra bit that says whether the number of ones in the data is odd or even. *Kapitel @information*

**Parser** (parser). The part of a program that checks the pieces of a text against the grammar and builds a tree from them. *Kapitel @query-language*

**Passwort-Hash** (password hash). The result of a slow one-way calculation, which is stored in place of the password and is enough to check it. *Kapitel @secure-programs*

**Personenbezogene Daten** (personal data). All information about a person who is known or could be found out, even if no name is given. *Kapitel @semantic-search*

**Pfadfinderregel** (boy scout rule). The habit of leaving the code a little cleaner with every change than you found it. *Kapitel @clean-code*

**Pipe** (pipe). A connection that passes the output of one running program to the next one as its input. *Kapitel @operating-system*

**Pipeline** (pipeline). The way of a change from the commit to the user, station by station, each of which can stop it. *Kapitel @delivery*

**Polymorphie** (polymorphism). The same call works with different kinds of objects, and each one answers in its own way. *Kapitel @styles*

**Port** (port). A number that says for which program on a computer the data is meant. *Kapitel @networking*

**Position** (index). The number of a place in a list, counted from 0 in most languages. *Kapitel @functions-and-lists*

**Postausgang** (outbox). A place where a program keeps messages until their arrival has been confirmed. *Kapitel @model-checking*

**Primärschlüssel** (primary key). The column, or the columns together, whose value identifies one row of a table. *Kapitel @databases*

**Profiler** (profiler). A tool that shows in which functions a running program spends its time. *Kapitel @faster*

**Programm** (program). A list of instructions that a computer carries out. *Kapitel @first-program*

**Programmierparadigma** (programming paradigm). A basic way to think about a program and build it, such as the object-oriented or the functional one; also called a programming style. *Kapitel @styles*

**Programmierschnittstelle** (API). The agreed way in which one program uses another; short for application programming interface. *Kapitel @networking*

**Prompt** (prompt). The text that a person or a program sends to an AI, such as a question or an order. *Kapitel @ai-as-tutor*

**Prompt-Injection** (prompt injection). An attack in which text that was meant as data is followed by a language model as an instruction. *Kapitel @ai-agents*

**Protokoll** (protocol). An agreement about who sends what, when and in which form. *Kapitel @networking*

**Protokollierung** (logging). Writing down, while a program runs, what it does and what happens to it. *Kapitel @debugging*

**Prototyp** (prototype). Something quickly put together that answers one question about an idea and is thrown away afterwards. *Kapitel @scoping*

**Prozedurale Programmierung** (procedural programming). An imperative style that divides the steps into functions with names, which call each other. *Kapitel @styles*

**Prozess** (process). A program that is running, with its own memory, its open files and a user in whose name it works. *Kapitel @operating-system*

**Prozessorcache** (CPU cache). A small, fast memory in the processor that keeps copies of what was used last and of its neighbors. *Kapitel @faster*

**Prüfsumme** (checksum). A number calculated from data, by which the receiver notices that something has changed. *Kapitel @information*

**Pseudonym** (pseudonym). An identifier that stands for a person and can be translated back only with a separate table or key. *Kapitel @architecture*

**Pufferüberlauf** (buffer overflow). A program writes or reads beyond the end of the memory reserved for some data and hits whatever lies next to it. *Kapitel @memory*

**Pull Request** (pull request). A proposal on a service such as GitHub to merge a branch, with a page where others can see and discuss the changes. *Kapitel @versions*

### Q

**Quelltext** (source code). The text of a program as people write and read it. *Kapitel @first-program*

### R

**Refactoring** (refactoring). Changing the inner structure of a program without changing what it does. *Kapitel @clean-code*

**Referenzielle Transparenz** (referential transparency). The property of an expression that it can be replaced by its value without changing what the program does. *Kapitel @haskell*

**Reflexion** (reflection). The ability of a program to look at itself and change itself while it runs, for example to ask a class for its functions. *Kapitel @smalltalk*

**Regel** (rule). In logic programming, a statement that is true if its conditions are true. *Kapitel @declarative*

**Region** (region). An area in which a provider has data centers, chosen when you order. *Kapitel @cloud*

**Register** (register). A place inside the processor that holds one value for the calculation going on at the moment. *Kapitel @source-to-machine*

**Registry** (registry). A server that keeps container images and hands them out by name. *Kapitel @containers*

**Regression** (regression). A fault in which something that used to work stops working after a change. *Kapitel @first-tests*

**Regulärer Ausdruck** (regular expression). A pattern that describes texts, such as four digits, a hyphen and two digits. *Kapitel @query-language*

**Reine Funktion** (pure function). A function whose result depends only on its inputs and that changes nothing outside itself. *Kapitel @styles*

**Rekursion** (recursion). A function that calls itself, each time with a smaller part of the task. *Kapitel @functions-and-lists*

**Relationale Datenbank** (relational database). A program or library that keeps data in tables and answers questions about them in the language SQL. *Kapitel @databases*

**REPL**. A program that reads what you type, evaluates it, prints the result and waits for the next line. *Kapitel @racket*

**Replikation** (replication). Keeping the same data in several places, so that it is near and survives the loss of one place. *Kapitel @distributed-systems*

**Repository** (repository). A folder whose history is kept by the version control system Git, together with that history. *Kapitel @versions*

**Reproduzierbarer Bau** (reproducible build). A build that gives the same file, byte for byte, whenever the same source code is built in the same way. *Kapitel @source-to-machine*

**REST**. A style for interfaces on the web: everything has an address, and a few fixed operations such as GET and POST work on all of them. *Kapitel @networking*

**Rückgabewert** (return value). The value that a function hands back to the place where it was called. *Kapitel @functions-and-lists*

**Rückmeldung** (feedback). The answer of a program to an action, by which the user sees that and how it worked. *Kapitel @usability*

**Rücknahme** (rollback). Putting the version from before back in place after a bad delivery. *Kapitel @delivery*

**Rücksetzverfahren** (backtracking). A way of searching that goes back to the last choice when it gets stuck and tries the next possibility. *Kapitel @declarative*

### S

**S-Ausdruck** (S-expression). The notation of the language Lisp and its relatives: a single thing, such as a number or a name, or a pair of parentheses with more such expressions inside. *Kapitel @racket*

**Schema** (schema). The description of a database: its tables and columns, and the rules that the data must follow. *Kapitel @databases*

**Schichtenarchitektur** (layered architecture). An arrangement in which the parts lie on top of each other and each uses only what lies below. *Kapitel @architecture*

**Schleife** (loop). A part of a program that is repeated, once for each thing in a collection or as long as a condition is true. *Kapitel @building-blocks*

**Schleifeninvariante** (loop invariant). A sentence that is true before the first round of a loop and is kept true by each round. *Kapitel @reasoning*

**Schleifenvariante** (loop variant). A whole number that gets smaller in every round and cannot do so forever. It shows that the loop ends. *Kapitel @reasoning*

**Schlüssel** (key). The value under which a map finds something, such as a word in a dictionary. *Kapitel @functions-and-lists*

**Schlüsselwort** (keyword). A word that belongs to a programming language and cannot be used as a name, such as if. *Kapitel @reading-code*

**Schmeichelei** (sycophancy). The tendency of an AI to agree with the user even against the facts. *Kapitel @ai-as-tutor*

**Schnittstelle** (interface). A list of the operations that a type must offer so that other code can use it without knowing anything else about it. *Kapitel @types*

**Schrittweise Verfeinerung** (stepwise refinement). To replace each instruction of a rough plan by more detailed ones, until everything can be said in a programming language. *Kapitel @building-blocks*

**Schwache Typisierung** (weak typing). A language converts values of types that do not fit together without being asked, even if the result makes no sense. *Kapitel @types*

**Schwächste Vorbedingung** (weakest precondition). The sentence that must be true before a statement so that a goal holds after it, and that demands nothing beyond that. *Kapitel @reasoning*

**Seiteneffekt** (side effect). Anything a function does besides returning its result, such as printing, writing a file or changing a list of its caller. *Kapitel @styles*

**Seitenkanal** (side channel). A way in which a program gives away information as a by-product, for example through a number, a name or the time it takes. *Kapitel @secure-programs*

**Semantik** (semantics). What a piece of source code means, that is, what happens when it runs. *Kapitel @first-program*

**Semantische Versionierung** (semantic versioning). A rule for version numbers with three parts, which say whether a new version breaks something, adds something or only repairs. *Kapitel @other-peoples-code*

**Semantischer Konflikt** (semantic conflict). Two changes that can be merged as text without a complaint, but contradict each other in their meaning. *Kapitel @teams*

**Serialisierung** (serialization). Turning data from memory into a sequence of bytes that can be sent or stored. *Kapitel @networking*

**Server** (server). A program that waits for requests and answers them; the word is also used for the computer it runs on. *Kapitel @networking*

**Serverless** (serverless). A way of running code in which the provider starts it only when a request arrives and charges for the time it runs. *Kapitel @cloud*

**Shell** (shell). The program that reads the commands you type and starts other programs for them. *Kapitel @operating-system*

**Sicherheitseigenschaft** (safety property). A rule that says that something bad never happens. One bad state is enough to break it. *Kapitel @model-checking*

**Signal** (signal). A short message that the kernel delivers to a running program, for example the request to stop. *Kapitel @operating-system*

**Signifikator** (signifier). A sign on a thing that says what can be done with it, such as a label on a button. *Kapitel @usability*

**Sitzung** (session). The time between login and logout, during which a server recognizes the same visitor. *Kapitel @web-application*

**Skalierung** (scaling). Fitting the power of a service to the demand, with a bigger server or with more of them. *Kapitel @cloud*

**Smalltalk-Image** (Smalltalk image). A file with all objects of a running Smalltalk system, including classes, data and open windows, which goes on at the next start exactly where it was saved. *Kapitel @smalltalk*

**Softwarearchitektur** (software architecture). The large parts of a system, how they depend on each other, and the decisions behind it that are expensive to take back. *Kapitel @architecture*

**Softwarekrise** (software crisis). The insight of the 1960s that large programs came too late, cost too much and were full of errors. *Kapitel @history*

**SOLID-Prinzipien** (SOLID principles). Five rules for dividing programs into parts that rely on each other as little as possible; the word is made of their first letters. *Kapitel @solid*

**Solver** (solver). A program that looks for values that make a logical sentence true, or shows that there are none. Dafny uses the solver Z3. *Kapitel @machine-proofs*

**Sortierverfahren** (sorting algorithm). An algorithm that brings values into order, for example by merging sorted parts. *Kapitel @algorithms*

**Späte Bindung** (late binding). Which code a call leads to is decided only at the moment of the call, while the program runs. *Kapitel @smalltalk*

**Speicher** (computer memory). The long row of numbered bytes in which a running program keeps its data, and whose content is lost without power. *Kapitel @memory*

**Speicherbereinigung** (garbage collection). A part of the running program finds values that can no longer be reached and gives their memory back. *Kapitel @memory*

**Speicherleck** (memory leak). Memory that is no longer needed is never given back, so the program uses more and more of it. *Kapitel @memory*

**Speicherprogrammierung** (stored program). A program that lies in memory as numbers, like its data, so that another program can write or load it. *Kapitel @source-to-machine*

**Sperre** (lock). A sign that only one activity can hold at a time, so that the others wait before they touch the same data. *Kapitel @concurrency*

**Spezifikation** (specification). A description of what a program must do, precise enough to decide whether it does. *Kapitel @coding-with-ai*

**Sprache des Jahres** (language of the year). The habit of learning one new programming language every year to get to know other ways of thinking. *Kapitel @first-program*

**Sprachmodell** (language model). A program that calculates, for a given text, how probable each possible next piece is. *Kapitel @understanding-ai*

**Sprechender Name** (meaningful name). A name in a program that tells the reader what is behind it without having to look. *Kapitel @clean-code*

**SQL-Injection** (SQL injection). Input that was meant as a value is carried out by the database as a part of the command. *Kapitel @databases*

**Stabilität** (stability). How far users can rely on a program: it copes with trouble, and what it does changes only on purpose. *Kapitel @teams*

**Stacktrace** (stack trace). A list of the function calls that are under way at one moment, with file and line, often printed when a program crashes. *Kapitel @debugging*

**Standardbibliothek** (standard library). The collection of ready-made functions and tools that comes with a programming language. *Kapitel @functions-and-lists*

**Stapel** (stack). A collection that hands out the value that was put in last. *Kapitel @data-structures*

**Stapelverarbeitung** (batch processing). Working through a pile of tasks one after the other, without anybody sitting in front of the machine. *Kapitel @history*

**Starke Typisierung** (strong typing). A language refuses an operation whose types do not fit together and does not convert silently. *Kapitel @types*

**Statische Typisierung** (static typing). The types are checked in the source code, before the program runs. *Kapitel @types*

**Stellvertreter** (proxy). A stand-in that looks like the real thing and decides whether, when and how a call reaches it. *Kapitel @design-patterns*

**Strategie** (strategy). One of several interchangeable ways to do the same job, chosen from outside. *Kapitel @design-patterns*

**Struct** (struct). The record type of C, Go and Rust, whose fields lie one behind the other in memory. *Kapitel @data-structures*

**Strukturelle Typisierung** (structural typing). A type fits as soon as it has the required fields and operations, without declaring it. *Kapitel @types*

**Strukturierte Ausgabe** (structured output). An answer of a language model in a fixed form with named fields, so that a program can read it. *Kapitel @answers-with-sources*

**Subtyp-Polymorphie** (subtype polymorphism). Values of several types can stand where one common type is expected, and each brings its own behavior. *Kapitel @solid*

**Summentyp** (sum type). A type whose value is exactly one of several listed cases, each of which can carry data of its own. *Kapitel @types*

**Syntaktischer Zucker** (syntactic sugar). A more comfortable spelling for something that the language can also express without it. *Kapitel @reading-code*

**Syntax** (syntax). The rules for the form of a programming language, such as which brackets belong where. *Kapitel @first-program*

**Syntaxbaum** (abstract syntax tree). A tree that shows which parts of a text belong together, without spaces, parentheses and other signs that only separate. *Kapitel @query-language*

**Systemaufruf** (system call). The way in which a program asks the operating system to do something, such as opening a file. *Kapitel @operating-system*

**Systemprompt** (system prompt). The part of a request to a language model in which the program, and not its user, sets the rules for the answer. *Kapitel @answers-with-sources*

### T

**Tabellenkalkulation** (spreadsheet). A table whose cells can contain formulas and are calculated again when another cell changes. *Kapitel @history*

**TCP**. The Transmission Control Protocol, which makes a reliable connection out of small pieces of data that can get lost on the way. *Kapitel @networking*

**Technische Schuld** (technical debt). The gap between the code as it is and the code as it should be, which makes every later change take longer. *Kapitel @clean-code*

**Teilausfall** (partial failure). One part of a distributed system fails while the others go on, and they cannot see which part it was. *Kapitel @distributed-systems*

**Teile und herrsche** (divide and conquer). A way to build algorithms that splits a task into smaller ones of the same kind, solves those and puts the results together. *Kapitel @algorithms*

**Temperatur** (temperature). A setting that decides how often a language model takes a less probable token instead of the most probable one. *Kapitel @understanding-ai*

**Test** (test). A small program that runs a piece of another program and compares the result with an expected one. *Kapitel @first-tests*

**Testdoppel** (test double). A stand-in that takes the place of a real part during a test, such as a calendar that always shows the same day. *Kapitel @first-tests*

**Testgetriebene Entwicklung** (test-driven development). A way of working in small steps: first a test that fails, then just enough code to make it pass, then tidying up. *Kapitel @smalltalk*

**Thread** (thread). One of several activities inside a running program, which all use the same variables. *Kapitel @concurrency*

**Time-Sharing** (time sharing). One computer gives each of many users a small piece of time in turn, so that each seems to have it alone. *Kapitel @history*

**TLA+**. A language by Leslie Lamport for describing designs as states and steps. The program TLC checks them. *Kapitel @model-checking*

**TLS**. Transport Layer Security, which protects a connection against strangers who read or change it, and proves who is at the other end. *Kapitel @networking*

**Token** (token). A piece of a text that belongs together, with its kind, such as a word or an opening parenthesis. *Kapitel @query-language*

**Tokenizer** (tokenizer). The part around a language model that cuts a text into tokens, which are words, parts of words or signs, and gives each one its number. *Kapitel @understanding-ai*

**Trace** (trace). The way of one request through all programs involved, put together from log lines with the same random number. *Kapitel @operations*

**Training** (training). Changing the weights of a model step by step until its predictions fit the examples better. *Kapitel @understanding-ai*

**Trait** (trait). Rust's form of an interface, which a type has to declare expressly. *Kapitel @types*

**Transaktion** (transaction). A group of changes that takes effect as a whole or not at all. *Kapitel @databases*

**Trefferquote** (recall). The share of all right results that a search finds. *Kapitel @semantic-search*

**Trennung der Belange** (separation of concerns). Dividing a program so that each part deals with one question and leaves the others aside. *Kapitel @design*

**Trennung der Schnittstellen** (interface segregation principle). The rule that no part of a program should depend on functions it does not use. *Kapitel @solid*

**Trennung von Frage und Befehl** (command-query separation). The rule that a function either answers a question or changes something, but does not do both. *Kapitel @design*

**Turing-Vollständigkeit** (Turing completeness). The property of a language that it can calculate everything a Turing machine can, if there is enough memory. *Kapitel @query-language*

**Turingmaschine** (Turing machine). An imagined machine with an endless tape and a table of rules, used to say exactly what can be calculated. *Kapitel @query-language*

**Typ** (type). A set of values together with the operations that are possible with them, such as numbers with adding and dividing. *Kapitel @types*

**Typinferenz** (type inference). The compiler works out the types that nobody wrote down from the way in which the values are used. *Kapitel @types*

**Typklasse** (type class). A set of operations that a type can promise to have, so that one function works for all types with that promise; the model for Rust's traits. *Kapitel @haskell*

**Typsystem** (type system). The rules by which a language gives every value or expression a type and refuses what does not fit. *Kapitel @types*

### U

**Überlauf** (overflow). What happens when the result of a calculation does not fit into the space reserved for it. *Kapitel @numbers-and-text*

**Übersetzer** (compiler). A program that translates source code completely, before the program runs for the first time. *Kapitel @first-program*

**Umgebungsvariable** (environment variable). A name with a text that a program receives from outside when it starts, often used for settings. *Kapitel @operating-system*

**Umgekehrter Index** (inverted index). A table that says for every word which documents contain it. *Kapitel @data-structures*

**Umkehr der Abhängigkeit** (dependency inversion principle). The rule that the core of a program knows only an interface, and that technical parts such as a database are built to fit it. *Kapitel @solid*

**Unicode**. A standard that gives every character of every script a number of its own. *Kapitel @numbers-and-text*

**Unifikation** (unification). Finding values for variables so that two sides, such as a question and a fact, become the same. *Kapitel @declarative*

**Unittest** (unit test). A test that checks one small piece of a program by itself, usually a single function. *Kapitel @first-tests*

**Unveränderlichkeit** (immutability). The property of a value that nobody can change after it was made. *Kapitel @styles*

**Usability-Test** (usability test). To watch people doing a task with a program, without helping them, to find out where they fail. *Kapitel @usability*

**UTF-8**. The usual encoding for Unicode, which stores each character in one to four bytes. *Kapitel @numbers-and-text*

### V

**Variable** (variable). A name under which a program stores a value and finds it again. *Kapitel @building-blocks*

**Vektor** (vector). A row of numbers that can be read as a point or a direction in space. *Kapitel @semantic-search*

**Vektorindex** (vector index). A data structure that finds the nearest vectors without comparing all of them, and may miss some. *Kapitel @semantic-search*

**Verbund** (join). A query that puts together rows of two tables that belong together. *Kapitel @databases*

**Vererbung** (inheritance). Building a class from another one: it takes over all its functions and may replace some of them. *Kapitel @styles*

**Verfügbarkeit** (availability). The share of the time in which a service does its job. *Kapitel @operations*

**Vergleichsmessung** (benchmark). A measurement that is repeated under the same conditions to compare the speed of programs or versions. *Kapitel @faster*

**Verkettete Liste** (linked list). A list in which every value is stored together with a reference to the next one. *Kapitel @data-structures*

**Verklemmung** (deadlock). Several activities wait for each other, so that none of them ever continues. *Kapitel @concurrency*

**Verlustbehaftete Kompression** (lossy compression). To make data much smaller by throwing away for good what people hardly notice. *Kapitel @information*

**Verlustfreie Kompression** (lossless compression). To make data smaller so that unpacking gives back exactly the original. *Kapitel @information*

**Verschlüsselung** (encryption). Turning data into something unreadable that only the right key turns back. *Kapitel @secure-programs*

**Versionsverwaltung** (version control system). A program that keeps every state of a folder that you tell it to keep, with date, author and reason, and can bring any of them back. *Kapitel @versions*

**Verteiltes System** (distributed system). Several computers that work on something together and can talk only by sending messages. *Kapitel @distributed-systems*

**Vertrauensgrenze** (trust boundary). The line around everything you control yourself; whatever crosses it from outside has to be checked. *Kapitel @secure-programs*

**Verwalteter Dienst** (managed service). A finished program, such as a database, that a provider runs, updates and repairs for you. *Kapitel @cloud*

**Verweis** (reference). A value that leads to another value stored elsewhere, without letting you calculate with its address. *Kapitel @memory*

**Verzerrung** (bias). A lean to one side in the results of a model, usually taken over from its training texts. *Kapitel @understanding-ai*

**Vibe Coding** (vibe coding). Letting an AI write a program without reading the code, which is fine for things you throw away. *Kapitel @coding-with-ai*

**Virtuelle Maschine** (virtual machine). A computer that exists only as a program: it carries out the bytecode of a language, or it imitates a whole computer with its own operating system. *Kapitel @smalltalk*

**Volume** (volume). A folder that is kept outside of all containers and put into one, so that data stays when the container is deleted. *Kapitel @containers*

**Vorbedingung** (precondition). What must be true before a function is called; the caller is responsible for it. *Kapitel @design*

**Vorbereitete Anweisung** (prepared statement). A command that the database reads first, with placeholders whose values arrive separately. *Kapitel @databases*

### W

**Wahrheitswert** (Boolean value). A value that is either true or false, for example the answer to a comparison. *Kapitel @building-blocks*

**Wartbarkeit** (maintainability). How easily a person who did not write a program can understand it, change it and show that the change is right. *Kapitel @teams*

**Warteschlange** (queue). A collection that hands out the value that has been waiting longest. *Kapitel @data-structures*

**Wartezeit mit Zuwachs** (exponential backoff). Waiting longer after every failed attempt, usually twice as long, up to a limit. *Kapitel @distributed-systems*

**Werkzeugaufruf** (tool use). A language model writes a request for a function, such as reading a file, and the program around it carries it out. *Kapitel @ai-agents*

**Wert** (value). A piece of data that a program works with, such as a number or a text. *Kapitel @building-blocks*

**Wettlauf** (race condition). A fault in which the result depends on which of several activities is faster. *Kapitel @concurrency*

**Wiederherstellung** (recovery). The way from a loss back to a service that works, with the help of a copy that has been tried out before. *Kapitel @operations*

### Y

**YAGNI-Prinzip** (YAGNI principle). The advice "you aren't gonna need it": do not build something now only because it might be needed later. *Kapitel @clean-code*

### Z

**Zeichenkette** (string). A text in a program, that is, characters in a row. *Kapitel @building-blocks*

**Zeichenkodierung** (character encoding). An agreement about which bytes stand for which characters. *Kapitel @numbers-and-text*

**Zeiger** (pointer). A variable whose value is an address in memory. *Kapitel @memory*

**Zeitgrenze** (timeout). The longest time that a program waits for something before it gives up. *Kapitel @networking*

**Zertifikat** (certificate). A statement, signed by an authority, that a public key belongs to a certain name for a certain time. *Kapitel @secure-programs*

**Zufallstest** (fuzzing). Running a program with masses of generated input until something breaks. *Kapitel @debugging*

**Zugriff nach Freigabe** (use after free). A program uses memory that it has already given back, where other data may lie by now. *Kapitel @memory*

**Zugriffskontrolle** (access control). Deciding for every request who may do what with which thing. *Kapitel @secure-programs*

**Zusammenführung** (merge). Bringing two lines of work in a repository together again. *Kapitel @versions*

**Zusicherung** (assertion). A statement in a program or test about what must be true at this point, and if it is not, the program or test stops with an error. *Kapitel @first-tests*

**Zustand** (state). Everything a program remembers at one moment and that can change later. *Kapitel @styles*

**Zustandsautomat** (state machine). A fixed number of states and a list of the steps that are allowed between them. *Kapitel @design*

**Zustandsexplosion** (state explosion). The rapid growth of the number of states with every part that is added to a model. *Kapitel @model-checking*

**Zustandslosigkeit** (statelessness). The server keeps nothing about earlier requests, so each request carries everything needed to understand it. *Kapitel @networking*

**Zuweisung** (assignment). A statement that stores a value under a name, written with = in many languages. *Kapitel @building-blocks*

**Zweig** (branch). A line of work of its own in a repository, in fact a name that points to its latest commit. *Kapitel @versions*

**Zwischencode** (bytecode). A compact list of small steps into which source code is translated and which a virtual machine carries out. *Kapitel @source-to-machine*

**Zwischenspeicher** (cache). A copy kept nearby so that the slow way to the original is needed less often; it may be out of date. *Kapitel @distributed-systems*

## Selbsttest: Paare zum Verwechseln {#self-test-pairs-that-are-easy-to-confuse}

[CHECK: aus dem Englischen übersetzen, sobald der Selbsttest dort steht]
