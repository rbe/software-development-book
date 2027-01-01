# Book plan: Art of Coding

As of 31 December 2026. All chapters are written in English. The table of contents is approved, and Ralf's later wishes are in. Ralf is reading the book, so the details of the single chapters can still change. [Section 3](#3-decisions) separates what Ralf decided from proposals and open points. `[CHECK]` means that a version, license or property has not been checked against a source.

The table of contents with the sections of every chapter is in [`CONTENTS.md`](../CONTENTS.md). This plan says what each chapter must achieve.

The way through the book: part I is for beginners and ends with a search that is useful without the cloud and without an AI service. Part II is for advanced readers and turns it into a service on the network. Part III is for experienced readers and brings it to other people quickly, with AI and the cloud.

Chapters and sections stand here without numbers. `@memory` means the chapter in `chapters/memory/`. `chapters/order.txt` has the same order. A new chapter is added there once it is written. All chapters matter, whether you work alone or with AI. The line "Why" gives the reason for both. The line "Concepts" lists what a chapter names and explains, with the German term in brackets where it differs. Each concept stands with the chapter that explains it. "Security Book" means `IT Security in Germany` (`IT-Sicherheit für das eigene Netz`), which has an English and a German edition. The name in backticks is the chapter in [rbe/security-book](https://github.com/rbe/security-book).

### How Aimee grows

Aimee, the "AI Memory Engine for Everyone", is the reader's own AI memory, the example that runs through the book. In German it is called Aimee too.

| Part | What exists at the end | Languages | What the AI does for the reader |
|---|---|---|---|
| I | `aimee`, a command-line program that searches your own notes and documents | Python, with one component in Rust | explains code and errors, the reader writes |
| II | a query language of its own, and a service with database, search page and login for several people | Go, with Python and Rust | writes code that the reader checks |
| III | a service in the cloud that answers questions and names its sources | all three | agents build whole features, the reader accepts or refuses them |

### The five SOLID principles in Aimee

For chapter @solid. Each principle gets a name, one sentence, an example and a violation. Go has no inheritance, and all five hold there too, because they are about interfaces.

| Principle | In one sentence | Violation in Aimee |
|---|---|---|
| Single responsibility (SRP) | A component has only one reason to change | The importer for files also formats the display |
| Open-closed (OCP) | Extend without changing what exists | Every new file type needs a change in the search |
| Liskov substitution (LSP) | Every implementation keeps what the interface promises | A read-only storage pretends to be a normal one and fails when somebody writes |
| Interface segregation (ISP) | Nobody depends on functions they do not use | The search page gets an interface with which it could also delete |
| Dependency inversion (DIP) | The core knows an interface, and the technology follows it | The search calls the database directly |

### Twelve patterns and their job in Aimee

For chapter @design-patterns. A pattern appears only if it solves a problem here. The number is Ralf's decision, about a dozen, and the selection is a proposal.

| Pattern | German | Problem it solves |
|---|---|---|
| Factory | Fabrik | Choose the right importer for each file type |
| Adapter | Adapter | A foreign library for PDF does not fit our interface |
| Facade | Fassade | Whoever wants to search should not have to know index, database and query language |
| Decorator | Dekorierer | Measure and log every search without changing it |
| Proxy | Stellvertreter | Keep expensive answers of the AI service for reuse |
| Composite | Kompositum | A query consists of queries: the tree of the query language |
| Strategy | Strategie | Switch between word search and search by meaning |
| Observer | Beobachter | A new note has to reach both index and display |
| Iterator | Iterator | Read thousands of documents one by one without holding all in memory |
| Visitor | Besucher | Evaluate the same tree, print it and translate it to SQL |
| Command | Kommando | Bring back a deleted note |
| Dependency injection | Abhängigkeitsinjektion | Use a fixed clock and a throwaway database in a test |

### Guests: the language of the year

Learn a new language every year, to learn to think differently: the advice comes from "The Pragmatic Programmer", and programmers call it LOTY (language of the year). The book does it itself. Python, Go and Rust stay the main languages. Three guests get a short chapter each and show the idea that is clearest in them. At the end, the readers choose their own language of the year.

| Guest | Shows most clearly | Chapter | Deepens |
|---|---|---|---|
| Racket, the youngest in the line Lisp, Scheme, Racket | code as data, macros | @racket | @query-language |
| Smalltalk with Pharo, and Squeak and Cuis | objects as messages, virtual machine, image instead of files, test-driven development | @smalltalk | @styles, @first-tests, @source-to-machine |
| Haskell | pure functions, lazy evaluation, type inference | @haskell | @types, @styles, @concurrency |

The guests are no decoration. What they show sharpens the judgment in every other language, see the line "Why" in their chapters.

### The people behind the ideas

Each person appears where their idea is explained, in a few sentences and without a biography. Ralf named Bertrand Meyer, Alan Kay, Kent Beck and Robert C. Martin first. On 29 December 2026 Ralf wished that important people in informatics and their work are mentioned throughout the book, and asked for the ones that were missing. More were chosen on 30 December from the list in Ralf's notebook. That list is a lead and no source: open the original before writing, above all before every quote. Quotes, titles and years were compared with the originals on 29 December 2026, and the people added later when they were written. A mark `[CHECK]` in this table says what could not be confirmed; the chapters do not claim it.

| Who | Idea | Source | Chapter |
|---|---|---|---|
| Dave Thomas and Andy Hunt | Learn a new language every year | The Pragmatic Programmer, 1999; second edition 2019 | @first-program |
| Guido van Rossum | Python, a successor to ABC | Foreword to Programming Python, 1996 | @first-program |
| Robert Griesemer, Rob Pike, Ken Thompson | Go | Go FAQ, "What is the history of the project?" | @first-program |
| Graydon Hoare | Rust | rust-prehistory, 2016 | @first-program |
| Peter Landin | Syntactic sugar | The Mechanical Evaluation of Expressions, 1964 | @reading-code |
| Niklaus Wirth | Stepwise refinement | Program Development by Stepwise Refinement, April 1971 | @building-blocks |
| Ada Lovelace | The cycle, and a plan for a machine that repeats steps | Notes E and G on the Analytical Engine, 1843; whether it was the first program is disputed | @building-blocks |
| Konrad Zuse | A program-controlled machine with binary floating-point numbers | Z3, 1941; after the IEEE Computer Society | @numbers-and-text |
| Barbara Liskov | Abstract data types | with Stephen Zilles: Programming with Abstract Data Types, 1974 | @data-structures |
| Tony Hoare | The null reference, which Hoare called a "billion dollar mistake" | Talk "Null References: The Billion Dollar Mistake", QCon London 2009 | @types |
| Robin Milner | Type inference with polymorphism | A Theory of Type Polymorphism in Programming, 1978 | @types |
| Claude Shannon | Information can be measured | A Mathematical Theory of Communication, 1948; the word bit is by John Tukey | @information, and as the first language model in @understanding-ai |
| David Huffman | The shortest codes for single characters | A Method for the Construction of Minimum-Redundancy Codes, September 1952 | @information |
| Jacob Ziv and Abraham Lempel | Pointers to what was there before | A Universal Algorithm for Sequential Data Compression, May 1977 | @information |
| Phil Katz | Deflate, the format behind ZIP and gzip | RFC 1951, May 1996, which names Katz as its designer | @information |
| Richard Hamming | A code that repairs errors | Error Detecting and Error Correcting Codes, April 1950 | @information |
| Edsger Dijkstra | Tests show the presence of faults, never their absence | The Humble Programmer, 1972 | @first-tests |
| Alan Turing | Limits of the computable | On Computable Numbers, 1936 | @query-language |
| John McCarthy | Lisp: programs as data | Recursive Functions of Symbolic Expressions, 1960 | @racket |
| Guy L. Steele and Gerald Jay Sussman | Scheme: a small core from which everything else can be built | SCHEME: An Interpreter for Extended Lambda Calculus, AI Memo 349, December 1975 | @racket |
| John von Neumann | The stored program | First Draft of a Report on the EDVAC, 1945, not opened itself; Eckert, Mauchly and others had the idea too | @source-to-machine |
| Grace Hopper | The machine writes the machine code itself | A-0, 1951 to 1952; whether it was the first compiler is disputed | @source-to-machine |
| Alan Kay | Objects that know each other only through messages | The Early History of Smalltalk, 1993; Kay names Dan Ingalls and Adele Goldberg there as those who made it work | @smalltalk |
| Kent Beck | Test-driven development, which Beck rediscovered and made known | Test-Driven Development by Example, 2002; Simple Smalltalk Testing: With Patterns [CHECK: year] | @smalltalk |
| Tony Hoare | Activities that work together through messages | Communicating Sequential Processes, 1978 | @concurrency |
| John Hughes | Why pure functions and lazy evaluation divide programs better | Why Functional Programming Matters, 1989 | @haskell |
| Koen Claessen and John Hughes | Property-based tests | QuickCheck, ICFP 2000 | @haskell |
| Tim Berners-Lee | The web and HTTP | Proposal at CERN, March 1989; The Original HTTP as defined in 1991 | @networking |
| Edgar F. Codd | The relational model | A Relational Model of Data for Large Shared Data Banks, June 1970 | @databases |
| Donald Norman | The error of the user is an error of the design | The Design of Everyday Things, 1988, revised 2013 | @usability |
| Ivan Sutherland | Drawing directly on the screen | Sketchpad, dissertation, January 1963 | @usability |
| Douglas Engelbart and Bill English | The mouse, and a computer for thinking together | Demonstration in San Francisco, 9 December 1968 | @usability |
| Larry Tesler | No modes, copy and paste | A Personal History of Modeless Text Editing and Cut/Copy-Paste, 2012 | @usability |
| Jef Raskin | Undo instead of a warning | The Humane Interface, 2000, read only in a review by Simson Garfinkel | @usability |
| T. V. Raman | Speak the content, not the screen | Emacspeak: A Speech Interface, CHI 1996 | @usability |
| Paul Fitts | Large and near targets are hit faster | 1954; today's form by MacKenzie | @usability |
| Jakob Nielsen | Three limits for answers, tests with few people | Articles of 2000 and 2010; objection by Laura Faulkner, 2003 | @usability |
| The six programmers of ENIAC | A program of cables and switches | First calculation 10 December 1945; research by Kathy Kleiman | @history |
| John Backus | The machine translates formulas itself | The History of FORTRAN I, II, and III, 1978 | @history |
| Jean Sammet | A common language for business | COBOL, 1959 | @history |
| Fernando Corbató | Time sharing | CTSS, first shown in November 1961 | @history |
| John Kemeny and Thomas Kurtz | Programming for everybody | BASIC, 1 May 1964 | @history |
| Gordon Moore | The number of components on a chip doubles | 1965, corrected in 1975 | @history |
| Gary Kildall | An operating system for the computers of many makers | CP/M, 1974 | @history |
| Dan Bricklin and Bob Frankston | The spreadsheet | VisiCalc, 1979 | @history |
| Richard Stallman | Free software | Announcement of GNU, 27 September 1983 | @history |
| Edsger Dijkstra | The shortest path | Designed 1956, published 1959 | @algorithms |
| Tony Hoare | Quicksort | Hoare's own account in an interview of 2006; it names no year | @algorithms |
| Stephen Cook and Richard Karp | NP-complete problems | 1971 and 1972 | @algorithms |
| Tim Peters | Timsort | 2002 | @algorithms |
| Edsger Dijkstra | Structured programming instead of goto | Go To Statement Considered Harmful, March 1968 | @styles |
| John Backus and Peter Naur | A notation for grammars | Report on Algol 60 | @query-language |
| Alfred Aho and Jeffrey Ullman | How a compiler is divided | Principles of Compiler Design, 1977 | @query-language |
| Dennis Ritchie | C, close to the machine | The Development of the C Language, 1993 | @memory |
| Edsger Dijkstra | The semaphore | Cooperating sequential processes (EWD123) | @concurrency |
| Per Brinch Hansen, with Tony Hoare | The monitor | Hoare's paper of October 1974 | @concurrency |
| Ken Thompson and Dennis Ritchie | Unix, a kernel that can be moved | Kernel in C, 1973 | @operating-system |
| Linus Torvalds | Linux | Announced in August 1991 | @operating-system |
| Vint Cerf and Robert Kahn | TCP and IP: a simple middle, clever ends | Design of 1974 | @networking |
| Håkon Wium Lie and Bert Bos | Style sheets that flow together | Proposal, October 1994 | @web-application |
| Brendan Eich | JavaScript | Ten days in May 1995 | @web-application |
| Lou Montulli | The cookie | 1994 | @login |
| Charles Bachman | The programmer as navigator | Turing Award lecture, 1973 | @databases |
| Jim Gray | The transaction | The Transaction Concept, 1981 | @databases |
| Michael Stonebraker | POSTGRES | From 1986 | @databases |
| Richard Hipp | SQLite | 2000 | @databases |
| Phil Zimmermann | Encryption for everybody | PGP, 1991 | @secure-programs |
| Ron Rivest, Adi Shamir and Leonard Adleman | RSA: keys that can be public | 1977, printed 1978 | @secure-programs |
| Robert Tappan Morris | The first famous worm | 2 November 1988 | @secure-programs |
| Robert Metcalfe and David Boggs | Wait at random after a collision | Ethernet, 1976 | @distributed-systems |
| Leslie Lamport, Robert Shostak and Marshall Pease | Byzantine faults | The Byzantine Generals Problem, 1982 | @distributed-systems |
| Miguel Castro and Barbara Liskov | Byzantine faults in real systems | 1999 | @distributed-systems |
| Diego Ongaro and John Ousterhout | Consensus that can be understood | Raft, 2014 | @distributed-systems |
| Jeffrey Dean and Sanjay Ghemawat | Work for many machines | MapReduce, 2004 | @distributed-systems |
| Richard Stallman | Free software and copyleft | GNU, 1983 | @other-peoples-code |
| Bruce Perens | The definition of open source | Debian guidelines 1997, definition 1998 | @other-peoples-code |
| Eric Raymond | Building in the open | The Cathedral and the Bazaar, 1997 | @other-peoples-code |
| Marvin Minsky and Seymour Papert | Limits of a single layer | Perceptrons, 1969 | @understanding-ai |
| Yann LeCun and Yoshua Bengio | Neural networks when few believed in them | Turing Award 2018 | @understanding-ai |
| Fei-Fei Li | The examples | ImageNet, 2009 | @understanding-ai |
| Alan Turing | The imitation game | Computing Machinery and Intelligence, 1950 | @understanding-ai |
| Joseph Weizenbaum | A program that seems to understand | ELIZA, 1966 | @understanding-ai |
| Andrej Karpathy | Vibe coding | February 2025; objection by Simon Willison | @coding-with-ai |
| Doug Cutting | Word search for everybody | Lucene, written 1997 and 1998, free since 2000 | @semantic-search |
| Barry Boehm | The greatest risk decides | A Spiral Model, May 1988 | @scoping |
| The seventeen authors of the Agile Manifesto | Working software, and change | February 2001 | @scoping |
| Tom DeMarco and Tim Lister | Quiet, and people before technology | Peopleware, 1987 | @teams |
| Ken Schwaber and Jeff Sutherland | Rounds of fixed length | Scrum, first shown in 1995; The Scrum Guide, 2020 | @teams |
| David J. Anderson | A limit on what is in work | A Brief History of Kanban for Knowledge Work, 2014 | @teams |
| Ralph Merkle | The hash tree | Patent of 1979 | @versions |
| Alan Turing | Checking a large routine | Talk in Cambridge, 1949 | @reasoning |
| Robert Floyd | A sentence at every arrow of a program, and why it ends | Assigning Meanings to Programs, 1967 | @reasoning |
| Tony Hoare | Rules for proving programs | An Axiomatic Basis for Computer Programming, October 1969 | @reasoning |
| Edsger Dijkstra | Weakest precondition; the Dutch flag | Guarded commands (EWD472), 1975; A Discipline of Programming, 1976 | @reasoning |
| Stijn de Gouw, Frank de Boer | A failed proof finds the fault in TimSort | Fixing the Sorting Algorithm for Android, Java and Python, 2015 | @reasoning |
| Leslie Lamport, Yuan Yu | Safety and liveness; TLA+ and its checker TLC | Proving the Correctness of Multiprocess Programs, March 1977; Specifying Concurrent Systems with TLA+, 1999 | @model-checking |
| Edmund Clarke, Allen Emerson, Joseph Sifakis, Jean-Pierre Queille | Model checking | 1981 and 1982; Turing Award for 2007 | @model-checking |
| Gary Peterson | A lock for two without a device | Myths About the Mutual Exclusion Problem, 1981 | @model-checking |
| Daniel Jackson | Many bugs have small counterexamples | Talk in York, February 2004 | @model-checking |
| Chris Newcombe and colleagues | TLA+ at Amazon, a fault 35 steps deep | How Amazon Web Services Uses Formal Methods, April 2015 | @model-checking |
| K. Rustan M. Leino | Dafny | Microsoft Research, around 2008 | @machine-proofs |
| Xavier Leroy | CompCert, a compiler with a proof | Formal Certification of a Compiler Back-end, 2006 | @machine-proofs |
| Gerwin Klein and colleagues | seL4, a kernel with a proof | seL4: Formal Verification of an OS Kernel, 2009 | @machine-proofs |
| Leonardo de Moura | Z3 and Lean | Lean, since 2013 | @machine-proofs |
| Robert C. Martin ("Uncle Bob") | Rules for readable code | Clean Code, 2008; second edition 2025 | @clean-code |
| John Ousterhout | The objection: a few deep functions instead of many small ones, and more comments | A Philosophy of Software Design, second edition July 2021; debate with Martin, September 2024 to February 2025, <https://github.com/johnousterhout/aposd-vs-clean-code> | @clean-code |
| Phil Karlton | "There are only two hard things in Computer Science: cache invalidation and naming things" | A saying, no text by Karlton known; collected by Martin Fowler: Two Hard Things, 14 July 2009, <https://martinfowler.com/bliki/TwoHardThings.html> | @clean-code, @distributed-systems |
| Martin Fowler | Refactoring in small steps | Refactoring, 1999 | @clean-code |
| David Parnas | Information hiding | On the Criteria To Be Used in Decomposing Systems into Modules, 1972 | @design |
| Edsger Dijkstra | Separation of concerns | On the role of scientific thought (EWD447), 1974 | @design |
| Bertrand Meyer | Design by contract, command-query separation | Object-Oriented Software Construction, 1988 [CHECK: both there] | @design |
| Robert C. Martin ("Uncle Bob") | The SOLID principles | Design Principles and Design Patterns, 2000, for all but single responsibility; Michael Feathers coined the word SOLID | @solid |
| Bertrand Meyer | Open-closed principle | Object-Oriented Software Construction, 1988, page 23, as Martin cites it | @solid |
| Barbara Liskov | Substitution principle | Data Abstraction and Hierarchy, talk at OOPSLA, October 1987 | @solid |
| Kent Beck and Ward Cunningham | Patterns come to software | Using Pattern Languages for Object-Oriented Programs, 1987 | @design-patterns |
| Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides | The best-known catalog of patterns | Design Patterns, October 1994 | @design-patterns |
| Robert C. Martin ("Uncle Bob") | Dependency inversion on a large scale | Clean Architecture, 2017 | @architecture |
| Eric Evans | Domain-driven design | Domain-Driven Design, 2004 by Evans's own count; it was on sale in 2003 [CHECK] | @architecture |
| Fred Brooks | More people make a late project later | The Mythical Man-Month, 1975 | @teams |
| Meir Lehman | Laws of software evolution | Programs, Life Cycles, and Laws of Software Evolution, September 1980 | @teams |
| Leslie Lamport | Order without a common clock | Time, Clocks, and the Ordering of Events in a Distributed System, July 1978 | @distributed-systems |
| Eric Brewer | The CAP theorem | Talk, 2000 [CHECK: title]; proof by Seth Gilbert and Nancy Lynch, 2002 | @distributed-systems |
| Geoffrey Hinton, with David Rumelhart and Ronald Williams | Backpropagation for neural networks | Learning representations by back-propagating errors, 1986; the calculation itself is by Seppo Linnainmaa, 1970 | @understanding-ai |
| Margaret Hamilton | Software that recovers and drops the less important | Computer Got Loaded, letter in Datamation, 1 March 1971, read only as quoted; the priorities were designed by Hal Laning | @operations |

## 1. Chapters

**Part I: Programming from the ground up** (Teil I: Programmieren von Grund auf)

### Your first program (Das erste Programm)
- File: chapters/first-program/content/first-program.md
- Learning goal: The reader can run the same small program in three languages and explain what happens between the start and the output.
- Why: Alone: If you can start and try things yourself, you need nobody to set up your machine. With AI: a suggestion from an AI is worth something only once you have run it.
- Must cover: installing as little as possible; reading an error message from top to bottom; what each of the three languages is good at; the idea of learning a language every year
- Concepts: source code (Quelltext), comment (Kommentar), statement (Anweisung), syntax, semantics (Semantik), interpreter, compiler (Übersetzer), command line (Kommandozeile), language of the year (Sprache des Jahres), editor
- People: Dave Thomas and Andy Hunt (Learn a new language every year); Guido van Rossum (Python); Robert Griesemer, Rob Pike and Ken Thompson (Go); Graydon Hoare (Rust)
- Prerequisites: none
- Languages: Python leads; the same program in Go and Rust beside it
- Aimee: `aimee` takes a note and puts it into a text file
- Security Book: "Keys and Certificates in Operation" (`keys-and-certificates`), check a downloaded program first, then run it
- Exercise: Predict what the program does with empty input, then check it in all three languages
- Figures: from-text-to-output.svg shows the stations from source code to screen for interpreter and compiler, because you see only the beginning and the end
- Length: 14 pages

### The building blocks: variables, conditions and loops (Die Bausteine: Variablen, Bedingungen und Schleifen)
- File: chapters/building-blocks/content/building-blocks.md
- Learning goal: The reader can solve a small task with variables, conditions and loops, and recognizes these blocks in all three languages.
- Why: Alone: A few building blocks are enough for every small task. With AI: recognizing them in three languages means being able to read generated code.
- Must cover: comparison and logical operators; how a loop ends, and what an endless one looks like; conversion between text and number; arguments on the command line; what fixed types change in Go and Rust
- Concepts: stepwise refinement (schrittweise Verfeinerung), variable, assignment (Zuweisung), value (Wert), Boolean value (Wahrheitswert), string (Zeichenkette), expression (Ausdruck), operator, condition (Bedingung), loop (Schleife), input and output (Eingabe und Ausgabe)
- People: Niklaus Wirth (Stepwise refinement); Ada Lovelace (The cycle)
- Prerequisites: chapter @first-program
- Languages: Python leads; Go and Rust show what fixed types change
- Aimee: `aimee` asks for a note, refuses an empty one and counts the notes in the text file
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), input is always text at first, and it can be anything
- Exercise: Predict how often three loops run, then check it; write one that counts the notes, and one that never ends, and stop it
- Figures: loop.svg shows the way through a loop with its condition, because in the text the way back is invisible
- Length: 16 pages

### Functions, lists and maps (Funktionen, Listen und Maps)
- File: chapters/functions-and-lists/content/functions-and-lists.md
- Learning goal: The reader can keep many values in lists and maps, and divide a program into functions with parameters and return values.
- Why: Alone: With functions you solve a task once and use it again. With AI: a function with a clear name, parameters and return value is the smallest piece you can order from an AI and check.
- Must cover: lists and maps as tools, how they work inside comes in chapter @data-structures; positions are counted from 0; every recursion needs an end; import from the standard library; default values and their trap; accept only expected input
- Concepts: list (Liste), index (Position), tuple (Tupel), list comprehension (List Comprehension), map, key (Schlüssel), function (Funktion), method (Methode), parameter, return value (Rückgabewert), scope (Gültigkeitsbereich), recursion (Rekursion), standard library (Standardbibliothek)
- Prerequisites: chapter @building-blocks
- Languages: Python leads; Go and Rust show what fixed types change in lists and functions
- Aimee: `aimee` lists all notes, finds those with a certain word and counts how often each word occurs
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), accept only what you expect
- Exercise: Write the search as a function, with one case that succeeds and one that must fail; then count words with a map, in Python and in Go
- Figures: function-call.svg shows where a call jumps to and what it brings back, because the text only stands line below line
- Length: 18 pages

### Reading any language: the rules behind the signs (Jede Sprache lesen: die Regeln hinter den Zeichen)
- File: chapters/reading-code/content/reading-code.md
- Learning goal: The reader can take a short program in a language they never learned, divide it into its parts, say what it does, and look up only what is really new.
- Why: Alone: Other people's examples are not always in your language. With AI: it writes in any language, and reading is your part of the work.
- Must cover: what all languages share and where they differ; little and much syntax; how to read a grammar in a manual; a method for a program one has never seen
- Concepts: keyword (Schlüsselwort), literal (Literal), block, precedence (Operatorrangfolge), declaration (Deklaration), syntactic sugar (Syntaktischer Zucker)
- People: Peter Landin (Syntactic sugar)
- Prerequisites: chapter @functions-and-lists
- Languages: Python leads; the same function in JavaScript, Go, Rust, C, Haskell and Racket, only to read
- Aimee: unchanged
- Security Book: "Setting Up pf on OpenBSD" (`setting-up-pf`), a list of rules can look alike and be read in another order
- Exercise: Predict what programs in Racket and Haskell print; decide with a rule from Go's manual what is allowed
- Figures: blocks.svg shows the same structure in three spellings, because the signs hide that it is the same
- Length: 16 pages

### AI as your tutor (Die KI als Lernhilfe)
- File: chapters/ai-as-tutor/content/ai-as-tutor.md
- Learning goal: The reader can have an AI explain code and error messages, and finds out whether the explanation is right.
- Why: Alone: There is no colleague beside you to ask. With AI: you learn early to tell a convincing explanation from a correct one.
- Must cover: why the readers still write the code themselves here; what not to paste into an AI service
- Concepts: AI assistant (KI-Assistent), prompt, context (Kontext), hallucination (Halluzination), sycophancy (Schmeichelei)
- Prerequisites: chapter @functions-and-lists
- Languages: Python leads; the AI translates a known function to Go and Rust, and the reader checks it
- Aimee: `aimee` itself stays free of AI; the AI only explains its code
- Security Book: "What Others Know About You" (`what-others-know`), what happens to the things you type into an AI service
- Exercise: Confirm or refute three explanations of your own program by trying them out
- Figures: none, because the conversation and the experiment are the example
- Length: 10 pages

### Numbers and text in the machine (Zahlen und Text im Rechner)
- File: chapters/numbers-and-text/content/numbers-and-text.md
- Learning goal: The reader can explain why 0.1 + 0.2 is not exactly 0.3 and why "Müller" turns into garbage, and avoids both.
- Why: Alone: These faults show up only with real data, and then you search alone. With AI: generated code works with the sample data and fails at the first umlaut.
- Must cover: bit operators and flags; overflow in C, Go and Rust compared; characters that look alike and are different
- Concepts: bit, byte, flag, integer (Ganzzahl), two's complement (Zweierkomplement), overflow (Überlauf), floating-point number (Gleitkommazahl), character encoding (Zeichenkodierung), Unicode, UTF-8
- People: Konrad Zuse (Binary floating-point numbers in a program-controlled machine)
- Prerequisites: chapter @functions-and-lists
- Languages: Python leads; C, Go and Rust for overflow
- Aimee: Notes with umlauts and dates are read, found and sorted correctly
- Security Book: "The Mail That Is in a Hurry" (`urgent-mail`), an address can look right and be wrong
- Exercise: Read a file with umlauts the wrong and the right way; find two words that look the same and differ for the machine
- Figures: one-byte.svg shows the same byte as number, character and color, because only the reading makes the difference
- Length: 14 pages

### Files and errors: what can go wrong (Dateien und Fehler: was schiefgehen kann)
- File: chapters/files-and-errors/content/files-and-errors.md
- Learning goal: The reader can read and write files so that nothing is lost when something fails and the message helps.
- Why: Alone: Nobody else will rescue the lost file. With AI: an AI tends to write the smooth path first, so you have to ask about the failures.
- Must cover: expected failures and programming mistakes are different things; pass on or handle; raise an exception of one's own; names that say that a function can fail (`maybe`, `try`, `must`); replace safely instead of overwriting
- Concepts: path (Dateipfad), exception (Ausnahme), error value (Fehlerwert), result type (Ergebnistyp), error propagation (Fehlerweitergabe), atomic operation (Atomarer Vorgang)
- Prerequisites: chapter @numbers-and-text
- Languages: Python leads; Go and Rust return errors as values, and Rust does not let you overlook them
- Aimee: `aimee` reads a whole folder of notes and documents
- Security Book: "The Day the Photos Are Gone" (`photos-gone`), syncing is not a backup; "Web Applications and OWASP" (`owasp`), A10, mishandling exceptional conditions
- Exercise: Interrupt the writing halfway and show that the old version is still there; return an error in Go
- Figures: safe-replace.svg shows the order of steps when replacing a file, because only one moment is dangerous
- Length: 14 pages

### Memory: where the data lives (Speicher: wo die Daten liegen)
- File: chapters/memory/content/memory.md
- Learning goal: The reader can cause three typical memory errors in C, explain them, and show how Rust rejects them at compile time.
- Why: Alone: Crashes and creeping faults can be explained only with a picture of memory in mind. With AI: you cannot see whether generated C is safe; with Rust the compiler checks too.
- Must cover: buffer overflow, use after free and double free; three strategies and their price: by hand in C, garbage collection in Python and Go, ownership in Rust; what Rust does not prevent
- Concepts: computer memory (Speicher), address (Adresse), pointer (Zeiger), reference (Verweis), call stack (Aufrufstapel), heap (Halde), buffer overflow (Pufferüberlauf), use after free (Zugriff nach Freigabe), ownership (Besitz), borrowing (Ausleihe), lifetime (Lebensdauer), manual memory management (Manuelle Speicherverwaltung), garbage collection (Speicherbereinigung), memory leak (Speicherleck)
- People: Dennis Ritchie (C, close to the machine)
- Prerequisites: chapters @functions-and-lists, @files-and-errors
- Languages: C shows the problem and Rust the solution right beside it; Python and Go for comparison
- Aimee: The splitter that cuts notes into words crashes in C at a long word and is rewritten in Rust
- Security Book: "Understanding Common Attacks" (`common-attacks`), the buffer overflow as an attack
- Exercise: For each error, draw the memory first, then run the C program with a checking tool, then read the message of the Rust compiler; start files for Rust and C
- Figures: stack-and-heap.svg shows memory before and after the release, because the source code does not show its state
- Length: 20 pages

### Data structures: arrays, lists, hash tables, trees, graphs (Datenstrukturen: Felder, Listen, Hashtabellen, Bäume, Graphen)
- File: chapters/data-structures/content/data-structures.md
- Learning goal: The reader can choose a fitting data structure for a task and justify the choice with a measurement.
- Why: Alone: The right structure saves more work than any later improvement. With AI: you can prescribe the structure instead of taking the first one offered.
- Must cover: each structure with what it is good at and what it costs; what lists and maps from chapter @functions-and-lists do inside; walking through a tree with recursion; access beyond the end in all languages; why the hash function of a hash table is no cryptographic one
- Concepts: record (Datensatz), struct, array (Feld), linked list (Verkettete Liste), stack (Stapel), queue (Warteschlange), priority queue (Prioritätswarteschlange), hash table (Hashtabelle), set (Menge), tree (Baum), search tree (Suchbaum), graph, inverted index (Umgekehrter Index), abstract data type (Abstrakter Datentyp), cryptographic hash function (Kryptografische Hashfunktion)
- People: Barbara Liskov (Abstract data types)
- Prerequisites: chapter @memory
- Languages: Python leads; Go and Rust for hash tables and access out of bounds
- Aimee: An index says for every word which notes contain it
- Security Book: "Understanding and Using Cryptography" (`cryptography`), the hash function as a fingerprint, and why the one in a hash table will not do for that
- Exercise: Search with and without the index; estimate first, then measure at three sizes; write a set in Go for a given test
- Figures: balanced-tree.svg shows the same words in a balanced and in a degenerate search tree, because sorted input turns the tree into a list; index.svg shows the way from the word to the notes, because it explains why the number of notes hardly matters
- Length: 20 pages

### Types: find mistakes before the program runs (Typen: Fehler finden, bevor das Programm läuft)
- File: chapters/types/content/types.md
- Learning goal: The reader can place the type system of a language and choose types so that wrong states cannot arise.
- Why: Alone: The compiler is the colleague who reads every line. With AI: types are rules that the AI has to follow too.
- Must cover: static and dynamic, strong and weak as two separate axes; shared behavior through interface and trait; null as the "billion dollar mistake", Kotlin's nullable types, and where a value may be missing in an interface; `maybe` as a prefix where the language has no type for it
- Concepts: type (Typ), type system (Typsystem), static typing (Statische Typisierung), dynamic typing (Dynamische Typisierung), strong typing (Starke Typisierung), weak typing (Schwache Typisierung), type inference (Typinferenz), generic type (Generischer Typ), enumeration (Aufzählung), sum type (Summentyp), interface (Schnittstelle), trait, structural typing (Strukturelle Typisierung), null (Nullwert), optional type (Optionaler Typ)
- People: Tony Hoare (The null reference, which Hoare called a "billion dollar mistake"); Robin Milner (Type inference with polymorphism)
- Prerequisites: chapters @memory, @data-structures
- Languages: Rust leads because its type system shows the most; Go and Python as counterparts, C for weak typing
- Aimee: Note, document and hit get types of their own; a hit without a source can no longer be built
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), who takes text for a command? Separate types keep the two apart
- Exercise: Put the same typo into all three languages and predict when it shows: while writing, while compiling, or at the user's desk
- Figures: type-systems.svg places Python, C, Go and Rust by static and dynamic, strong and weak, because the two axes are often confused
- Length: 16 pages

### Algorithms: ways to a result, and their price (Algorithmen: Rechenwege und ihr Preis)
- File: chapters/algorithms/content/algorithms.md
- Learning goal: The reader can estimate how the running time of a program grows with the data, and measure it.
- Why: Alone: You notice before building what will be too slow with more data. With AI: a correct result can come from a way you cannot afford.
- Must cover: tasks for which nobody knows a fast way; ready-made procedures instead of your own
- Concepts: algorithm (Algorithmus), time complexity (Laufzeitkomplexität), sorting algorithm (Sortierverfahren), big O notation (O-Notation), binary search (Binäre Suche), heuristic (Heuristik), divide and conquer (Teile und herrsche), greedy algorithm (Gieriges Verfahren), dynamic programming (Dynamische Programmierung)
- People: Edsger Dijkstra (The shortest path); Tony Hoare (Quicksort); Stephen Cook and Richard Karp (NP-complete problems); Tim Peters (Timsort)
- Prerequisites: chapter @data-structures
- Languages: Python leads; the same way in Go and Rust shows what the language changes and what it does not
- Aimee: `aimee` puts the best hits first and finds a word despite a typo
- Security Book: "One Password for Everything" (`one-password`), why a longer password makes guessing unaffordable
- Exercise: Find a slow program, estimate, speed it up and measure the gain; write the fast version again in Go for a given test
- Figures: growth.svg shows four growth curves, because small amounts of data hide the difference
- Length: 18 pages

### Information: make it smaller, keep it correct (Information: kleiner machen, richtig halten)
- File: chapters/information/content/information.md
- Learning goal: The reader can measure how much information is in a text, make a file smaller without loss, and notice and repair errors on the way.
- Why: Alone: Backups, downloads and web pages all go through these methods, and a damaged packed file is lost as a whole. With AI: it may promise a method that packs everything, and one calculation shows that this cannot be.
- Must cover: why no method makes every file smaller; with and without loss; a limit when unpacking files from others; a checksum is no protection against forgery; first pack, then protect
- Concepts: information (Information), entropy (Entropie), lossless compression (verlustfreie Kompression), lossy compression (verlustbehaftete Kompression), Huffman coding (Huffman-Kodierung), parity bit (Paritätsbit), checksum (Prüfsumme), error correction (Fehlerkorrektur)
- People: Claude Shannon (Information can be measured); David Huffman (The shortest codes); Jacob Ziv and Abraham Lempel (Pointers to what was there before); Phil Katz (Deflate and ZIP); Richard Hamming (A code that repairs)
- Prerequisites: chapters @numbers-and-text, @algorithms
- Languages: Python alone, because the ideas are the same everywhere
- Aimee: unchanged; the programs work with the invented log of a weather hut
- Security Book: "Understanding and Using Cryptography" (`cryptography`), a hash shows that something changed, a signature shows who it comes from
- Exercise: Predict what can be packed, repair the coder for a text of one letter, and make the Hamming code survive a long disturbance
- Figures: huffman-tree.svg shows the way to each character as its code, because in the program the tree is hidden; hamming.svg shows which check watches which place, because the failing checks add up to the wrong place
- Length: 16 pages

### Programming styles: imperative, object-oriented, functional (Programmierstile: imperativ, objektorientiert, funktional)
- File: chapters/styles/content/styles.md
- Learning goal: The reader can name the great programming styles, recognize them in other people's code and choose one for a task with reasons.
- Why: Alone: A second style makes some tasks suddenly small. With AI: with the right word you get the style you want.
- Must cover: every style short, with the same small task; state and side effects, and what pure functions and immutable data make easier
- Concepts: programming paradigm (Programmierparadigma), imperative programming (Imperative Programmierung), procedural programming (Prozedurale Programmierung), object-oriented programming (Objektorientierte Programmierung), class (Klasse), object (Objekt), encapsulation (Kapselung), inheritance (Vererbung), polymorphism (Polymorphie), functional programming (Funktionale Programmierung), pure function (Reine Funktion), state (Zustand), side effect (Seiteneffekt), immutability (Unveränderlichkeit), higher-order function (Funktion höherer Ordnung)
- People: Edsger Dijkstra (Structured programming instead of goto)
- Prerequisites: chapters @types, @algorithms
- Languages: Python leads because it allows several styles; Go and Rust show how a language suggests one
- Aimee: The search in `aimee` is written in four styles, and one stays
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), validate, encode, sanitize: three pure functions that can be tested one by one
- Exercise: Assign five short programs to a style and rewrite one of them in another, with the same result
- Figures: styles.svg shows the styles as a family with the languages of the book, because most languages mix several
- Length: 18 pages

### Declarative and logic programming: say what you want (Deklarativ und logisch programmieren: sagen, was man will)
- File: chapters/declarative/content/declarative.md
- Learning goal: The reader can express a task as a description of the result instead of a sequence of steps, and say what is given up for it.
- Why: Alone: You describe the result and save yourself the way there. With AI: a request to an AI is also a description of a result, only without fixed rules for how it is understood.
- Must cover: one short example each in SQL and Prolog; who finds the way, and when to prescribe it after all
- Concepts: declarative programming (Deklarative Programmierung), logic programming (Logische Programmierung), fact (Fakt), rule (Regel), unification (Unifikation), query (Abfrage), query planner (Abfrageplaner), backtracking (Rücksetzverfahren)
- Prerequisites: chapter @styles
- Languages: SQL and Prolog lead with one short example each; the same task step by step in Python beside them
- Aimee: Rules say which notes belong together without saying how to find them
- Security Book: "Setting Up pf on OpenBSD" (`setting-up-pf`), a rule set describes what shall hold
- Exercise: Write three rules about related notes, predict the result, and add a rule without touching the others
- Figures: what-and-how.svg puts description and steps of the same task side by side, because the gain shows only in comparison
- Length: 10 pages

### Testing: tests that prove something (Testen: Tests, die etwas beweisen)
- File: chapters/first-tests/content/first-tests.md
- Learning goal: The reader can write tests that turn red at a real fault, and show it.
- Why: Alone: Tests are the second opinion when no other person is there. With AI: they check the result without you having to trust every line.
- Must cover: expectation first; why pure functions are easy to test; when mocks deceive; code coverage says what was run, not what was checked
- Concepts: unit test (Unittest), integration test (Integrationstest), assertion (Zusicherung), edge case (Grenzfall), regression, counter-check (Gegenprobe), test double (Testdoppel), mock object (Mock), code coverage (Testabdeckung), mutation testing (Mutationstest)
- People: Edsger Dijkstra (Tests show the presence of faults, never their absence)
- Prerequisites: chapter @algorithms
- Languages: Python leads; the same test in Go and Rust
- Aimee: A small collection with known answers checks the search
- Security Book: "Simulating Attacks in the Lab" (`simulating-attacks`), begin with a claim and test it
- Exercise: Build faults into `aimee` on purpose and count how many the tests find
- Figures: kinds-of-tests.svg shows how much of the program each kind of test touches, because speed and meaning follow from it
- Length: 16 pages

### Git: keeping versions (Git: Versionen verwalten)
- File: chapters/versions/content/versions.md
- Learning goal: The reader can work with Git, undo a mistake and find the change that introduced it.
- Why: Alone: You can try anything and always get back. With AI: small commits make every change by an AI visible and reversible.
- Must cover: what never belongs in a repository; a remote without a service; stash; rebase and its rule; the habit for every new state in part II: commit, branch, copy, read the difference
- Concepts: repository, commit, branch (Zweig), merge (Zusammenführung), conflict (Konflikt), remote (Entferntes Repository), rebase, pull request, code review (Codedurchsicht), version control system (Versionsverwaltung)
- People: Ralph Merkle (The hash tree)
- Prerequisites: chapter @first-tests
- Languages: none leads; Git treats all languages alike
- Aimee: The source code gets a history; your own notes stay out of it
- Security Book: "Understanding and Using Cryptography" (`cryptography`), hash function and digital signature, both of which are inside commits; "Scripts of Your Own That Give Nothing Away" (`own-scripts`), a secret that was in Git once is burnt
- Exercise: Cause a conflict and solve it; use git bisect to find the change that breaks a test
- Figures: commits.svg shows commits and branches as a graph, because only then do the commands make sense
- Length: 14 pages

**Part II: From program to service** (Teil II: Vom Programm zum Dienst)

### Parsers and interpreters: a small language of your own (Parser und Interpreter: eine eigene kleine Sprache)
- File: chapters/query-language/content/query-language.md
- Learning goal: The reader can design a small language, turn its input into a tree and evaluate it.
- Why: Alone: Once you have built a parser, no file format scares you. With AI: a narrow language of your own limits what a model can ask for, and some questions no program can answer.
- Must cover: good error messages with the place of the mistake; why the language is not Turing complete, on purpose; Turing completeness: what all big languages can do
- Concepts: domain-specific language (Domänenspezifische Sprache), regular expression (Regulärer Ausdruck), grammar (Grammatik), lexer, parser, abstract syntax tree (Syntaxbaum), evaluation (Auswertung), Turing completeness (Turing-Vollständigkeit), halting problem (Halteproblem), Turing machine (Turingmaschine)
- People: Alan Turing (Limits of the computable); John Backus and Peter Naur (A notation for grammars); Alfred Aho and Jeffrey Ullman (How a compiler is divided)
- Prerequisites: chapters @types, @declarative, @first-tests
- Languages: Go leads, because the parser moves into the service later; Rust shows how sum types report a forgotten case, Python the shortest version
- Aimee: Aimee understands queries such as `terrace and not winter since:2026-05`; `aimee` calls the new component in Go for it
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), injection speaks many languages, and yours is now one of them
- Exercise: Extend the language by `or` and parentheses; draw the tree for three queries first, then compare it with the printed one; a wrong query must name the place of the mistake
- Figures: syntax-tree.svg shows a query as text, as tokens and as a tree, because only the tree shows what belongs together
- Length: 22 pages

### Guest: Lisp, Scheme and Racket (Zu Gast: Lisp, Scheme und Racket)
- File: chapters/racket/content/racket.md
- Learning goal: The reader can read a small Racket program, extend the language with a macro and say what other languages took from Lisp.
- Why: Alone: You learn to let the language take over the typing. With AI: code that creates code is an old idea, and you already know its traps.
- Must cover: short guest chapter; McCarthy from 1958, Scheme by Steele and Sussman 1975, Racket called PLT Scheme until 2010, Common Lisp and Clojure as relatives; garbage collection, conditionals, recursion and functions as values came from here; tail calls with a real run
- Concepts: S-expression (S-Ausdruck), homoiconicity (Homoikonizität), macro (Makro), closure, tail call (Endaufruf), REPL
- People: John McCarthy (Lisp: programs as data); Guy L. Steele and Gerald Jay Sussman (Scheme: a small core from which everything else can be built)
- Prerequisites: chapters @styles, @query-language
- Languages: Racket leads; Rust shows macros in a language with another syntax, Python and Go do without
- Aimee: The query language is built once more in Racket, in a few lines; this brings the idea of saving frequent queries under a name
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), who takes text for a command? Why you never evaluate foreign data as code
- Exercise: Write a macro that names a query; write down which code it turns into, then compare
- Figures: code-as-data.svg puts a Racket expression beside the syntax tree of the chapter before, because both have the same shape
- Length: 12 pages

### Compilers and build tools: from source code to the machine (Übersetzer und Bauwerkzeuge: vom Quelltext zur Maschine)
- File: chapters/source-to-machine/content/source-to-machine.md
- Learning goal: The reader can describe the way from source code to processor instruction and build a program of several parts from scratch.
- Why: Alone: If you know what happens during a build, your program also runs on the next machine. With AI: you understand the messages of compiler and build tool yourself when the AI gets stuck on them.
- Must cover: Go and Rust are compiled, Python turns into bytecode and is interpreted, JIT is the third way; how a new state of Aimee is copied without losing one's own
- Concepts: stored program (Speicherprogrammierung), machine instruction (Maschinenbefehl), assembly language (Assembler), register, bytecode (Zwischencode), virtual machine (Virtuelle Maschine), just-in-time compilation (JIT-Übersetzung), runtime (Laufzeitumgebung), library (Bibliothek), dependency (Abhängigkeit), build system (Bauwerkzeug), linker (Binder), reproducible build (Reproduzierbarer Bau)
- People: John von Neumann (The stored program); Grace Hopper (The machine writes the machine code itself)
- Prerequisites: chapters @memory, @algorithms, @query-language
- Languages: Go leads; C shows compiling and linking as single steps, Rust and Python show their build tools
- Aimee: `aimee` and its component in Go are built with a single command
- Security Book: "Understanding Common Attacks" (`common-attacks`), what compiler and operating system do against the buffer overflow, and where that ends
- Exercise: Compile a small function and read its instructions; leave out a piece when linking and predict the error message
- Figures: compilation.svg puts compiler, interpreter and JIT side by side, because the three ways are often confused
- Length: 16 pages

### Performance: faster, but measured (Leistung: schneller, aber gemessen)
- File: chapters/faster/content/faster.md
- Learning goal: The reader can find the slowest place in a program by measuring, improve it and prove the gain.
- Why: Alone: Nobody tells you that you are working on the wrong place, except the measurement. With AI: an AI makes code faster on request, and only the comparison shows whether that is true.
- Must cover: running time and its spread; what `unsafe` means in Rust; how far one line of Python comes; when to stop
- Concepts: profiler, benchmark (Vergleichsmessung), CPU cache (Prozessorcache), locality (Lokalität), foreign function interface (Fremdschnittstelle), Amdahl's law (Amdahlsches Gesetz)
- Prerequisites: chapters @memory, @algorithms, @source-to-machine
- Languages: Rust leads; Python calls Rust, the profilers of Go and Python for comparison
- Aimee: Python uses the splitter written in Rust, and the gain is measured; the simple program `bin/split` stays until @concurrency
- Security Book: "Assessing Risks" (`risks`), weigh benefit against effort
- Exercise: Predict which function takes the most time, look with the profiler, give one a memory in Python and measure several times, then decide which version was enough
- Figures: profile.svg shows running time by function as bars, because the guess rarely fits the measurement
- Length: 14 pages

### Guest: Smalltalk, the living system (Zu Gast: Smalltalk, die lebende Umgebung)
- File: chapters/smalltalk/content/smalltalk.md
- Learning goal: The reader can develop a small program test-first in Pharo and explain how an image differs from source files.
- Why: Alone: Seeing at once what a change does is the fastest feedback you can have alone. With AI: the test written first is the clearest request you can give an AI.
- Must cover: guest chapter with more room than the others; objects that only exchange messages; the virtual machine; the image instead of single source files; test-driven development in small steps; Pharo to install, Squeak and Cuis as relatives; how Git and image come together
- Concepts: message (Nachricht), Smalltalk image (Smalltalk-Image), live programming (Live-Programmierung), late binding (Späte Bindung), reflection (Reflexion), test-driven development (Testgetriebene Entwicklung)
- People: Alan Kay (Objects that know each other only through messages); Kent Beck (Test-driven development, which Beck rediscovered and made known)
- Prerequisites: chapters @styles, @first-tests, @versions, @source-to-machine
- Languages: Smalltalk leads; Go, Rust and Python as the counter-image with files and compiler or interpreter
- Aimee: A prototype in Pharo shows the notes related to a note; what proves itself moves into the service later
- Security Book: "The Lab" (`lab`), virtual machines for whole computers, unlike the one of a language
- Exercise: Write a function as a red test first and add the missing method in the debugger while the program runs; then close the image, open it and show what is still there
- Figures: image-and-files.svg puts the image beside the way through files, compiler and program, because the difference stays abstract otherwise
- Length: 16 pages

### The operating system: processes, files, rights (Das Betriebssystem: Prozesse, Dateien, Rechte)
- File: chapters/operating-system/content/operating-system.md
- Learning goal: The reader can watch a running program and explain which files, rights and processes it uses.
- Why: Alone: You run the service yourself and must be able to watch it. With AI: rights limit what a generated program can do.
- Must cover: combining small tools on the command line
- Concepts: kernel (Betriebssystemkern), process (Prozess), virtual memory (Virtueller Speicher), file descriptor (Dateideskriptor), system call (Systemaufruf), environment variable (Umgebungsvariable), service (Dienst), least privilege (Minimale Rechte), signal, file permissions (Dateirechte), shell, pipe
- People: Ken Thompson and Dennis Ritchie (Unix, a kernel that can be moved); Linus Torvalds (Linux)
- Prerequisites: chapters @source-to-machine, @faster
- Languages: Go leads; Python and Rust when comparing the system calls
- Aimee: A small service in Go notices new notes by itself
- Security Book: "Hardening Servers" (`hardening-servers`), attack surface and least privilege; "Confining Services and Containers" (`confining-services`), give a service only what it needs
- Exercise: Take away all rights the service does not need; show that it still works and cannot read somebody else's file
- Figures: system-call.svg shows the border between program and kernel, because rights are checked there
- Length: 16 pages

### Concurrency: several things at once (Nebenläufigkeit: mehreres zugleich)
- File: chapters/concurrency/content/concurrency.md
- Learning goal: The reader can cause a race between two activities, explain it and fix it.
- Why: Alone: These faults come rarely, and never while you are looking. With AI: you notice a race neither by reading nor in a simple test.
- Must cover: three models compared; "let it crash" in Elixir, in short; why Rust rejects the data race at compile time; immutable data as the simplest protection
- Concepts: concurrency (Nebenläufigkeit), parallelism (Parallelität), thread, scheduler (Scheduler), context switch (Kontextwechsel), goroutine, shared memory (Gemeinsamer Speicher), message passing (Nachrichtenaustausch), channel (Kanal), race condition (Wettlauf), data race (Datenwettlauf), lock (Sperre), deadlock (Verklemmung), asynchronous programming (Asynchrone Programmierung)
- People: Tony Hoare (Activities that work together through messages); Edsger Dijkstra (The semaphore); Per Brinch Hansen, with Tony Hoare (The monitor)
- Prerequisites: chapter @operating-system
- Languages: Go leads; C shows the data race, Rust prevents it, Python shows asynchronous code
- Aimee: Many documents are read at the same time; the simple splitter goes, the library stays
- Security Book: "Web Applications and OWASP" (`owasp`), A06, insecure design: two clicks at the same time
- Exercise: Let two activities change the same index until an entry gets lost; then fix it and repeat the experiment
- Figures: race.svg shows two activities on a timeline, because the fault lies only in the order
- Length: 16 pages

### Guest: Haskell, pure and lazy (Zu Gast: Haskell, rein und faul)
- File: chapters/haskell/content/haskell.md
- Learning goal: The reader can read a short Haskell program and explain what is gained when functions have no side effects.
- Why: Alone: Pure functions can be understood, tested and reused one by one. With AI: what has no side effects can be generated without danger and checked more easily.
- Must cover: short guest chapter; pure functions as the rule; `IO` in the type; lazy evaluation; type inference and type classes in one passage; the monad with `Maybe` only; property-based tests
- Concepts: referential transparency (Referenzielle Transparenz), lazy evaluation (Bedarfsauswertung), pattern matching (Musterabgleich), currying, type class (Typklasse), monad (Monade), property-based testing (Eigenschaftsbasierter Test)
- People: John Hughes (Why pure functions and lazy evaluation divide programs better); Koen Claessen and John Hughes (Property-based tests)
- Prerequisites: chapters @types, @styles, @first-tests, @concurrency
- Languages: Haskell leads; Rust shows what it took from there, Python and Go what can be used there too
- Aimee: The ranking of the hits is put together from small pure functions; the idea returns in chapter @semantic-search
- Security Book: "Understanding and Using Cryptography" (`cryptography`), the hash function: same input, same result, like every pure function
- Exercise: Predict the type of five functions and compare with the compiler; use an infinite list without the program hanging; test a property of the ranking with a hundred random cases
- Figures: lazy-evaluation.svg shows which parts of a list are really computed, because you cannot see it in the program
- Length: 14 pages

### Networking: programs talk to each other (Netzwerk: Programme reden miteinander)
- File: chapters/networking/content/networking.md
- Learning goal: The reader can make a web request by hand, explain every line of the answer and change an interface without breaking others.
- Why: Alone: When something fails, you find out yourself which station is to blame. With AI: AI services are services on a network too: they answer slowly, wrongly or not at all.
- Must cover: TCP in brief; IPv4 and IPv6; UDP and HTTP/3 in a few sentences; TLS as an overview; time limits
- Concepts: protocol (Protokoll), IP address (IP-Adresse), port, TCP, UDP, TLS, HTTP, API (Programmierschnittstelle), REST, serialization (Serialisierung), JSON, statelessness (Zustandslosigkeit), timeout (Zeitgrenze), API versioning (API-Versionierung), backward compatibility (Abwärtskompatibilität), client, server, DNS
- People: Tim Berners-Lee (The web and HTTP); Vint Cerf and Robert Kahn (TCP and IP: a simple middle, clever ends)
- Prerequisites: chapter @operating-system
- Languages: Go leads; Python asks, Rust reads the same answer
- Aimee: Aimee answers over the network, at first only on your own machine
- Security Book: "Network and Command Line" (`network-and-command-line`), layers, addresses and ports; "Analyzing Network Traffic" (`traffic-analysis`), what an eavesdropper sees
- Exercise: Talk to the service with curl and record the request; then stop the service in the middle of the answer
- Figures: request.svg shows the way of a request and its answer, because every station can fail in its own way
- Length: 18 pages

### Databases: data that stays (Datenbanken: Daten, die bleiben)
- File: chapters/databases/content/databases.md
- Learning goal: The reader can design a small data model, query it in SQL and explain what a transaction guarantees.
- Why: Alone: Data outlives every program, and so does a bad model. With AI: you must understand a generated change to the schema before it meets real data.
- Must cover: never paste values into a command; an update that gets lost, and isolation; what an ORM costs (N+1 queries); the reader writes `ToSQL` before copying the rest
- Concepts: relational database (Relationale Datenbank), schema, primary key (Primärschlüssel), foreign key (Fremdschlüssel), join (Verbund), normalization (Normalisierung), database index (Datenbankindex), transaction (Transaktion), ACID, isolation level (Isolationsstufe), SQL injection (SQL-Injection), prepared statement (Vorbereitete Anweisung), object-relational mapper (Objektrelationaler Mapper), N+1 problem (N+1-Problem), migration, NoSQL database (Nichtrelationale Datenbank)
- People: Edgar F. Codd (The relational model); Charles Bachman (The programmer as navigator); Jim Gray (The transaction); Michael Stonebraker (POSTGRES); Richard Hipp (SQLite)
- Prerequisites: chapters @data-structures, @query-language, @concurrency
- Languages: Go leads, together with SQL; the same query in Python and Rust
- Aimee: Notes, documents and index move into a database; the query language is translated to SQL
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), SQL injection; "Backups That Nobody Can Delete" (`server-backup`), back up databases and restore them
- Exercise: Break off in the middle of writing and show that nothing half-done remains; then try an SQL injection that must fail
- Figures: data-model.svg shows notes, documents and words with their relations, because they are hard to survey as text
- Length: 20 pages

### A web application from front to back (Eine Webanwendung von vorn bis hinten)
- File: chapters/web-application/content/web-application.md
- Learning goal: The reader can build a small web application and say for every line whether it runs in the browser or on the server.
- Why: Alone: One person can build everything today, from page to database, if they keep the overview. With AI: an interface is generated quickly, but you cannot see whether the server checks anything.
- Must cover: a first page built by hand, with a check after each step; HTML, CSS and JavaScript as an overview; the real CORS error, what the same-origin policy protects, and why the star is dangerous for Aimee
- Concepts: frontend, backend, HTML, template (Vorlage), DOM, CSS, JavaScript, same-origin policy, CORS, accessibility (Barrierefreiheit)
- People: Håkon Wium Lie and Bert Bos (Style sheets that flow together); Brendan Eich (JavaScript)
- Prerequisites: chapters @networking, @databases
- Languages: Go leads, with JavaScript in the browser; Python and Rust do not appear
- Aimee: Aimee gets a search page that also understands the query language, a page for each note and one for a new note; without login, for this computer only
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), what a visitor sends is only a claim
- Exercise: Get past the checks in the browser; open Aimee to another origin and close it again, with a test; use the page without a mouse
- Figures: browser-and-server.svg shows which part runs where, because the source code does not tell
- Length: 16 pages

### Login and its attacks (Anmeldung und ihre Angriffe)
- File: chapters/login/content/login.md
- Learning goal: The reader can explain what a login proves and what a session is, send a login through another service and check its proof, and show that four common attacks on their own Aimee fail.
- Why: Alone: with the second user, your program needs a door. With AI: a login that lets everybody in looks like one that works.
- Must cover: secure cookies; the login through another service first as a whole, then in detail; what this service learns and vouches for; slow down guessing without locking out the owner
- Concepts: authentication (Authentifizierung), authorization (Autorisierung), session (Sitzung), cookie, OAuth 2.0, OpenID Connect, rate limiting (Anfragebegrenzung), cross-site scripting (Cross-Site-Scripting), cross-site request forgery (Cross-Site-Request-Forgery)
- People: Lou Montulli (The cookie)
- Prerequisites: chapters @data-structures, @networking, @web-application
- Languages: Go leads; Python and Rust do not appear
- Aimee: Aimee gets a login, by password or through another service; everybody who is logged in sees all notes
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), XSS, CSRF and cookies; "One Password for Everything" (`one-password`), passkeys; "The Web Proxy as a Doorkeeper" (`web-proxy`), put the login in front, limit requests
- Exercise: Save a note with a script in it and show that the browser only displays it; without a login there is no answer; after too many wrong passwords, the next attempt has to wait
- Figures: login-flow.svg shows who talks to whom in a login through another service, because the order is what makes it safe
- Length: 16 pages

### Usability: programs people understand (Usability: Programme, die man versteht)
- File: chapters/usability/content/usability.md
- Learning goal: The reader can find the places where people fail with a program, explain why, repair them, and has watched somebody use it.
- Why: Alone: You know where everything is, so you are the worst judge of your own program. With AI: it builds pages that look like all others, and has never stood in the kitchen where they are used.
- Must cover: whose fault a wrong click is; undo instead of a question; limits for answers; a model that counts steps, and its error; a test with three people; why "five users are enough" is no promise
- Concepts: usability (Gebrauchstauglichkeit), signifier (Signifikator), feedback (Rückmeldung), mental model (mentales Modell), direct manipulation (direkte Manipulation), mode (Modus), Fitts's law (Fitts' Gesetz), error message (Fehlermeldung), usability test (Usability-Test)
- People: Donald Norman (The error is in the design); Ivan Sutherland (Drawing on the screen); Douglas Engelbart and Bill English (The mouse, and a system for thinking together); Larry Tesler (No modes); Jef Raskin (Undo instead of a warning); T. V. Raman (Speak the content, not the screen); Stuart Card, Thomas Moran and Allen Newell (Count keystrokes); Paul Fitts (Large and near); Jakob Nielsen (Limits for answers, tests with few people), with the objection by Laura Faulkner
- Prerequisites: chapters @web-application, @login, @information
- Languages: JavaScript in the browser, Python for the calculations
- Aimee: unchanged; the exercise watches people use the search page
- Security Book: "The Mail That Is in a Hurry" (`urgent-mail`), a confirmation that names the amount is read, and it stops a fraud
- Exercise: Write down five guesses, watch three people, compare, and repair one thing
- Figures: gulfs.svg shows the two ways between person and program, because every problem lies on one of them
- Length: 16 pages

### Clean Code: readable for the next person (Clean Code: lesbar für den Nächsten)
- File: chapters/clean-code/content/clean-code.md
- Learning goal: The reader can make a messy program readable in small steps without changing what it does, and say for each rule when to break it.
- Why: Alone: In half a year you are the stranger who reads the code. With AI: you are the only human who judges generated code, and the AI works better with clear code too.
- Must cover: what "human readable code" means; the book and its core ideas; naming as one of the two hard things; the objection that too many small functions make it harder and that comments say what code cannot
- Concepts: Clean Code, meaningful name (Sprechender Name), code smell (Codegeruch), DRY principle (DRY-Prinzip), KISS principle (KISS-Prinzip), YAGNI principle (YAGNI-Prinzip), documentation (Dokumentation), boy scout rule (Pfadfinderregel), refactoring, technical debt (Technische Schuld), formatter (Formatierer), linter
- People: Robert C. Martin ("Uncle Bob") (Rules for readable code); John Ousterhout (The objection: a few deep functions instead of many small ones, and more comments); Phil Karlton (the two hard things, naming); Martin Fowler (Refactoring in small steps)
- Prerequisites: chapters @styles, @first-tests, @versions
- Languages: Python leads; the same rework in Go and Rust, where formatter and linter take over part of the rules
- Aimee: The search that has grown is reworked, and the tests stay green after every step
- Security Book: "Running pf" (`running-pf`), tidying up is part of it
- Exercise: Rework the same function once following "Clean Code" and once following Ousterhout; somebody who does not know it says which is faster to understand
- Figures: none, because the source code itself is the example
- Length: 18 pages

### Coding with AI (Mit KI programmieren)
- File: chapters/coding-with-ai/content/coding-with-ai.md
- Learning goal: The reader can have an AI write a function and prove themselves that it is right.
- Why: Alone: You get more done than one person otherwise could. With AI: a precise request and an acceptance check replace hoping.
- Must cover: request with goal, material and acceptance; how much the compilers of Go and Rust already reject; a million lines at once: the case of Bun, with the objection; the same request to a stronger model, and what is left to check
- Concepts: specification (Spezifikation), acceptance criterion (Abnahmekriterium), code generation (Codeerzeugung), vibe coding (Vibe Coding)
- People: Andrej Karpathy (Vibe coding)
- Prerequisites: chapters @ai-as-tutor, @first-tests, @versions, @clean-code
- Languages: all three; the same task in Python, Go and Rust shows which faults show up when
- Aimee: The AI writes the importers for further file types, and the reader accepts them after a check
- Security Book: "Scripts of Your Own That Give Nothing Away" (`own-scripts`), code from others, and package names that an AI invented
- Exercise: Write the same function once yourself and once with AI; compare time, faults and understanding
- Figures: request-and-check.svg shows the cycle of request, result and check, because the check is what gets skipped
- Length: 16 pages

### Software design: modules, coupling, contracts (Softwareentwurf: Module, Kopplung, Verträge)
- File: chapters/design/content/design.md
- Learning goal: The reader can divide a program so that a foreseeable change touches only one part, and justify the cut in technical terms.
- Why: Alone: Clear borders keep a project small enough to fit in one head. With AI: the same borders keep a change small and suit what the AI can take in at once.
- Must cover: coupling and cohesion before any pattern; precondition, postcondition and invariant
- Concepts: module (Modul), abstraction (Abstraktion), information hiding (Geheimnisprinzip), coupling (Kopplung), cohesion (Kohäsion), separation of concerns (Trennung der Belange), law of Demeter (Gesetz von Demeter), command-query separation (Trennung von Frage und Befehl), design by contract (Entwurf durch Vertrag), precondition (Vorbedingung), postcondition (Nachbedingung), invariant (Invariante), state machine (Zustandsautomat)
- People: David Parnas (Information hiding); Edsger Dijkstra (Separation of concerns); Bertrand Meyer (Design by contract, command-query separation)
- Prerequisites: chapters @types, @styles, @login, @clean-code
- Languages: Go leads; modules and visibility in Python and Rust for comparison, states as a sum type in Rust
- Aimee: Reading, searching and displaying are separated; a document passes through fixed states from "new" to "searchable"
- Security Book: "Web Applications and OWASP" (`owasp`), A06, insecure design
- Exercise: In the text, write `CleanTitle` before copying the new state. Predict which files a change will touch, build it in and compare; then try a forbidden change of state that must fail
- Figures: borders.svg shows the parts of Aimee and their dependencies, because unwanted arrows stand out there
- Length: 18 pages

### SOLID: five principles and their price (SOLID: fünf Prinzipien und ihr Preis)
- File: chapters/solid/content/solid.md
- Learning goal: The reader can explain each of the five principles, recognize a violation and say when the repair is not worth it.
- Why: Alone: The five questions replace the colleague who frowns during the review. With AI: with them you can say exactly what is wrong with a generated design, and recognize an overdone one too.
- Must cover: each principle with its own example, violation and objection, see the table above
- Concepts: SOLID principles (SOLID-Prinzipien), single responsibility principle (Eine Zuständigkeit), open-closed principle (Offen-geschlossen-Prinzip), Liskov substitution principle (Liskovsches Substitutionsprinzip), interface segregation principle (Trennung der Schnittstellen), dependency inversion principle (Umkehr der Abhängigkeit), subtype polymorphism (Subtyp-Polymorphie), parametric polymorphism (Parametrische Polymorphie), ad hoc polymorphism (Ad-hoc-Polymorphie), composition (Komposition)
- People: Robert C. Martin ("Uncle Bob") (The SOLID principles); Bertrand Meyer (Open-closed principle); Barbara Liskov (Substitution principle)
- Prerequisites: chapters @types, @styles, @design
- Languages: Go leads, which does without inheritance; inheritance in Python and traits in Rust for comparison
- Aimee: The storage of the notes can be exchanged, and the search page sees only what it needs
- Security Book: "Hardening Servers" (`hardening-servers`), least privilege: a narrow interface is the same thing in code
- Exercise: In the text, write `Matches` of the store in memory before copying the rest, judged by the contract test. Match five short programs to the violated principle, repair two and justify for one why it may stay
- Figures: solid-storage.svg shows the core, its interface and two storages behind it, because the inverted direction of the dependency is hard to see in text
- Length: 16 pages

### Design patterns: solutions with names (Entwurfsmuster: Lösungen mit Namen)
- File: chapters/design-patterns/content/design-patterns.md
- Learning goal: The reader can recognize and name common design patterns in code and decide whether one helps here or only gets in the way.
- Why: Alone: A name saves you from inventing a solution again. With AI: a name tells the AI in one word what otherwise takes a paragraph, and you recognize a pattern nobody needs.
- Must cover: twelve patterns, each with a problem that Aimee really has, see the table above; how each lowers coupling
- Concepts: design pattern (Entwurfsmuster), factory (Fabrik), adapter, facade (Fassade), decorator (Dekorierer), proxy (Stellvertreter), composite (Kompositum), strategy (Strategie), observer (Beobachter), iterator, visitor (Besucher), command (Kommando), dependency injection (Abhängigkeitsinjektion), anti-pattern (Antimuster)
- People: Kent Beck and Ward Cunningham (Patterns come to software); Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides (The best-known catalog of patterns)
- Prerequisites: chapters @styles, @query-language, @design, @solid
- Languages: Go leads; the same pattern in Python and Rust shows what the language already brings along
- Aimee: The kind of search becomes exchangeable, every file type gets its importer, and the tree of the query language is walked cleanly
- Security Book: "The Web Proxy as a Doorkeeper" (`web-proxy`), the proxy pattern, built large
- Exercise: In the text, write the adapter `one` before it has a name. Find and name three patterns in a foreign library; then remove one from your own code and show that the tests stay green
- Figures: strategy.svg shows one interface with three exchangeable searches, because the common connection is scattered in the source code
- Length: 16 pages

### Software architecture: arranging the whole (Softwarearchitektur: das Ganze ordnen)
- File: chapters/architecture/content/architecture.md
- Learning goal: The reader can name common architectural patterns, choose one for a project and record the decision with its drawbacks.
- Why: Alone: There is nobody to share the burden of an expensive decision later. With AI: an AI builds any architecture; which one fits, and why, you record yourself.
- Must cover: requirements you cannot see; ports and adapters as dependency inversion on a large scale; one part answers a question instead of handing over the data; a random identifier for each purpose, so that stolen data sets cannot simply be joined
- Concepts: software architecture (Softwarearchitektur), architectural pattern (Architekturmuster), layered architecture (Schichtenarchitektur), hexagonal architecture (Hexagonale Architektur), client-server model (Client-Server-Modell), monolith, microservice, event-driven architecture (Ereignisgesteuerte Architektur), domain-driven design (Domänengetriebener Entwurf), ubiquitous language (Allgegenwärtige Sprache), bounded context (Abgegrenzter Kontext), architecture decision record (Architekturentscheidung), pseudonym, privacy by design (Datenschutz durch Technikgestaltung)
- People: Robert C. Martin ("Uncle Bob") (Dependency inversion on a large scale); Eric Evans (Domain-driven design)
- Prerequisites: chapters @design-patterns, @networking, @databases
- Languages: none leads; the drawing comes before the code, examples from the service in Go
- Aimee: Aimee gets an architecture with reasons: one service whose core knows neither database nor web interface
- Security Book: "Understanding and Planning Firewalls" (`planning-firewalls`), zones: separate what deserves different trust; "A Shop That Does Not Know Its Customers" (`online-shop`), answers instead of data, an identifier for every purpose
- Exercise: In the text, build the core alone and write its `Add` before copying the rest. Replace the database by a list in memory and show that the core stays unchanged; record the decision on half a page
- Figures: architecture-patterns.svg puts the same Aimee side by side in three architectures, because the difference lies only in the arrangement
- Length: 20 pages

### Distributed systems: when a part is missing (Verteilte Systeme: wenn ein Teil fehlt)
- File: chapters/distributed-systems/content/distributed-systems.md
- Learning goal: The reader can predict what a distributed system does during an outage, and build it so that a repetition does no harm.
- Why: Alone: Two devices of your own are already a distributed system, and nobody else clears up the conflicts. With AI: generated code often assumes that the network works, so you have to ask about the outage.
- Must cover: what the CAP theorem does not say; how a majority decides (Raft by name); cache invalidation as the other hard thing
- Concepts: distributed system (Verteiltes System), partial failure (Teilausfall), replication (Replikation), CAP theorem (CAP-Theorem), consensus (Konsens), eventual consistency (Letztendliche Konsistenz), idempotence (Idempotenz), cache (Zwischenspeicher), cache invalidation (Cache-Invalidierung), message queue (Nachrichtenwarteschlange), exponential backoff (Wartezeit mit Zuwachs), logical clock (Logische Uhr)
- People: Leslie Lamport (Order without a common clock); Eric Brewer (The CAP theorem); Phil Karlton (the two hard things, cache invalidation); Robert Metcalfe and David Boggs (Wait at random after a collision); Leslie Lamport, Robert Shostak and Marshall Pease (Byzantine faults); Miguel Castro and Barbara Liskov (Byzantine faults in real systems); Jeffrey Dean and Sanjay Ghemawat (Work for many machines); Diego Ongaro and John Ousterhout (Raft)
- Prerequisites: chapters @concurrency, @networking, @databases, @architecture
- Languages: Go leads; Rust and Python as further participants, because the protocol knows no language
- Aimee: Two devices sync their notes, even if one was without a network for a while
- Security Book: "The Day the Photos Are Gone" (`photos-gone`), a sync also spreads the deletion
- Exercise: Separate both devices, change the same note on both and predict what stands there after connecting; then deliver the same message twice and show that only one note arises
- Figures: sync.svg shows two devices and their messages on a timeline, because the conflict becomes visible only in the order
- Length: 18 pages

### Reasoning about programs: why it is right (Über Programme nachdenken: warum es stimmt)
- File: chapters/reasoning/content/reasoning.md
- Learning goal: The reader can say what must be true before, during and after a loop, show on paper that a small program is right, and let the program watch these sentences while it runs.
- Why: Alone: you stop shifting `+ 1` until the tests are green. With AI: you read code whose author cannot be asked, and the invariant is the question to put to it.
- Must cover: Hoare's triple; the lazy program as a test of a postcondition; backwards through an assignment; the three questions for an invariant; binary search on paper; why a loop ends; sorting; the same sentences as `assert`, with their price; the limit of a proof (Bloch and Bentley)
- Concepts: Hoare triple (Hoare-Tripel), weakest precondition (schwächste Vorbedingung), loop invariant (Schleifeninvariante), loop variant (Schleifenvariante)
- People: Alan Turing (Checking a large routine, 1949); Robert Floyd (A sentence at every arrow, and termination); Tony Hoare (Rules for programs); Edsger Dijkstra (Weakest precondition, the flag); Stijn de Gouw and Frank de Boer (The fault in TimSort); Joshua Bloch and Jon Bentley (A proof with a gap)
- Prerequisites: chapters @algorithms, @design
- Languages: Python, Rust for `debug_assert!`
- Aimee: unchanged
- Security Book: "Running pf" (`running-pf`), after a change, prove what works now and what is still blocked
- Exercise: Write the invariant before the loop: the largest number, Dijkstra's flag, a loop of your own
- Figures: zones.svg shows the invariant of the binary search as three zones
- Length: 14 pages

### Model checking: try every order (Model Checking: jede Reihenfolge ausprobieren)
- File: chapters/model-checking/content/model-checking.md
- Learning goal: The reader can describe a design as states and steps, let a program try every order of events, and read the shortest way to a mistake, in Python and in TLA+.
- Why: Alone: nobody else thinks of the order in which it goes wrong. With AI: code for a design is there in a minute, so a mistake in the design spreads faster, and the checker cannot be convinced.
- Must cover: a design with a mistake that a test by chance finds only after thousands of runs; a checker in Python; the second mistake behind the first; safety and liveness; the lazy design; TLA+ and TLC; fairness; a lock; state explosion; Amazon; the gap between model and program
- Concepts: model checking, model of a design (Modell eines Entwurfs), counterexample (Gegenbeispiel), safety property (Sicherheitseigenschaft), liveness property (Lebendigkeitseigenschaft), TLA+, fairness (Fairness), state explosion (Zustandsexplosion), outbox (Postausgang)
- People: Leslie Lamport (Safety and liveness, TLA+); Yuan Yu (The checker TLC); Edmund Clarke, Allen Emerson, Joseph Sifakis and Jean-Pierre Queille (Model checking); Gary Peterson (A lock for two); Daniel Jackson (Small scope); Chris Newcombe and colleagues (TLA+ at Amazon)
- Prerequisites: chapters @distributed-systems, @reasoning
- Languages: Python, TLA+
- Aimee: unchanged; a simpler exchange with an outbox is modeled
- Security Book: "Web Applications and OWASP" (`owasp`), two clicks redeem one voucher, until looking and marking are one step
- Exercise: Extend the exchange by a power failure and repair it until the checker finds nothing
- Figures: orders.svg shows the one way of a test and another order that loses a text
- Length: 18 pages

### Debugging: finding faults (Debugging: Fehler finden)
- File: chapters/debugging/content/debugging.md
- Learning goal: The reader can narrow down a fault by plan instead of guessing, and proves the cause.
- Why: Alone: You cannot pass the fault on to anybody. With AI: when the AI guesses in circles, only a planned experiment helps.
- Must cover: the AI as a second opinion
- Concepts: debugger, breakpoint (Haltepunkt), stack trace (Stacktrace), logging (Protokollierung), fuzzing (Zufallstest), root cause (Fehlerursache), minimal example (Minimalbeispiel), delta debugging (Delta-Debugging)
- Prerequisites: chapter @design
- Languages: Go leads; one typical fault each from Python, C and Rust
- Aimee: The search misses a note, and the reader finds out why
- Security Book: "Running pf" (`running-pf`), finding faults with a system; "Analyzing Network Traffic" (`traffic-analysis`), narrow down a disturbance step by step
- Exercise: Search for a prepared fault and keep a log of guess, experiment and result
- Figures: narrowing.svg shows the cycle of guess and experiment, because beginners leave it at the same place
- Length: 14 pages

### Libraries, legacy code and open source (Bibliotheken, Altsysteme und Open Source)
- File: chapters/other-peoples-code/content/other-peoples-code.md
- Learning goal: The reader can find their way into a foreign project and decide about a foreign library with reasons.
- Why: Alone: Every library is a promise that you have to keep up yourself. With AI: an AI suggests libraries quickly, also outdated ones or some that do not exist.
- Must cover: package managers of the three languages; changing old systems without breaking them
- Concepts: framework, package manager (Paketverwaltung), semantic versioning (Semantische Versionierung), license (Lizenz), open source, legacy system (Altsystem), supply chain (Lieferkette), copyleft, characterization test (Charakterisierungstest)
- People: Richard Stallman (Free software and copyleft); Bruce Perens (The definition of open source); Eric Raymond (Building in the open)
- Prerequisites: chapters @design, @debugging
- Languages: all three for package management; old C as an example of a legacy system
- Aimee: A foreign library reads PDF files, after a choice with reasons
- Security Book: "Understanding Common Attacks" (`common-attacks`), the detour through the supplier; "Vulnerabilities and Advisories" (`vulnerabilities`), read CVE and CVSS
- Exercise: Compare three libraries and choose one; then list its dependencies and check them for known holes
- Figures: dependencies.svg shows what a single library brings along, because you see only the topmost one
- Length: 16 pages

### Security: programs that withstand attacks (Sicherheit: Programme, die Angriffe aushalten)
- File: chapters/secure-programs/content/secure-programs.md
- Learning goal: The reader can draw up a threat model for their own program and show a test for every threat, and choose between hash, encryption and signature with reasons.
- Why: Alone: No security team looks it over again. With AI: generated code can look good and still have a hole.
- Must cover: storing passwords; secrets outside the source code; encrypt data at rest and on the way, and where the key lives; what a certificate proves and what it does not; all explained in full, because the German reference is no help to an English reader
- Concepts: threat model (Bedrohungsmodell), trust boundary (Vertrauensgrenze), access control (Zugriffskontrolle), password hash (Passwort-Hash), secret (Geheimnis), encryption (Verschlüsselung), digital signature (Digitale Signatur), certificate (Zertifikat), side channel (Seitenkanal), coordinated disclosure (Koordinierte Offenlegung)
- People: Phil Zimmermann (Encryption for everybody); Ron Rivest, Adi Shamir and Leonard Adleman (RSA: keys that can be public); Robert Tappan Morris (The first famous worm)
- Prerequisites: chapters @login, @other-peoples-code
- Languages: Go leads; Rust and Python for cryptographic libraries
- Aimee: Several people use Aimee, and each sees only their own notes
- Security Book: "Assessing Risks" (`risks`), the threat model; "Web Applications and OWASP" (`owasp`), A01, broken access control; "What You May Test" (`permission`), what you may test; "Understanding and Using Cryptography" (`cryptography`), storing passwords, encryption and signatures; "Keys and Certificates in Operation" (`keys-and-certificates`), certificates for your own services; "Scripts of Your Own That Give Nothing Away" (`own-scripts`), where secrets go
- Exercise: As a second user, fetch somebody else's note; close the hole and repeat the attempt, with a note of your own as counter-check; then change one byte of a signed file and show that the check of the signature fails
- Figures: trust.svg shows the places where foreign data comes in, because checks belong there
- Length: 20 pages

### Proofs a machine checks (Beweise, die eine Maschine prüft)
- File: chapters/machine-proofs/content/machine-proofs.md
- Learning goal: The reader can write a promise for a function, let a tool prove that the program keeps it, and judge what a proof written by an AI is worth.
- Why: Alone: the tool checks what you only believed on paper. With AI: a proof is the kind of text for which nobody has to trust the author, but the promise must be read.
- Must cover: a proved and useless program; `requires`, `ensures`, `invariant`; three refusals and what they mean; "not proved" is not "wrong"; the overflow of `low + high`; the missing sentence; what CompCert, seL4 and the AWS permission check prove and assume; Lean; `assume` and the audit; four rules for proofs by an AI; where a proof pays
- Concepts: formal verification (formale Verifikation), Dafny, solver (Solver), lemma (Lemma), proof assistant (Beweisassistent), Lean
- People: K. Rustan M. Leino (Dafny); Xavier Leroy (CompCert); John Regehr and colleagues (Testing compilers with programs made by chance); Gerwin Klein and colleagues (seL4); Leonardo de Moura (Z3, Lean)
- Prerequisites: chapters @reasoning, @coding-with-ai
- Languages: Dafny; a look at Lean
- Aimee: unchanged
- Security Book: "Understanding and Using Cryptography" (`cryptography`), attackers do not break the encryption, they go around it
- Exercise: Write a promise that no lazy program can keep, and let an AI prove it
- Figures: trust.svg shows who has to be trusted when a machine checks the proof
- Length: 15 pages

### Writing software in a team: stable and maintainable programs (Software im Team schreiben: stabile und wartbare Programme)
- File: chapters/teams/content/teams.md
- Learning goal: The reader can organize work on a program so that several people change it without breaking it for each other, and say what makes a program stable and what keeps it maintainable.
- Why: Alone: In half a year you are the colleague who has forgotten everything. With AI: it starts every task without having been there, and writes faster than anybody can understand.
- Must cover: what stable and maintainable mean, and what threatens both, with pointers to the chapters that explain the protection; agreements that a program checks, among them the prefix `maybe`; how a team decides what comes next, with Scrum and Kanban and their price; small changes merged often; review as a conversation; ownership, pairs and new people; changing what others use
- Concepts: maintainability (Wartbarkeit), stability (Stabilität), bus factor (Bus-Faktor), user story, Scrum, Kanban, semantic conflict (Semantischer Konflikt), deprecation (Abkündigung), code ownership (Code-Eigentum), pair programming (Paarprogrammierung), onboarding (Einarbeitung)
- People: Fred Brooks (More people make a late project later); Meir Lehman (Laws of software evolution); Tom DeMarco and Tim Lister (Quiet, and people before technology); Ken Schwaber and Jeff Sutherland (Scrum); David J. Anderson (Kanban); Kent Beck and Ron Jeffries (user stories)
- Prerequisites: chapters @versions, @clean-code, @other-peoples-code
- Languages: Python leads; Rust and Go only for the mark "deprecated"
- Aimee: unchanged; the chapter uses `rounds`, a small program with a history by four people
- Security Book: "Scripts of Your Own That Give Nothing Away" (`own-scripts`), a script of the predecessor that nobody has read
- Exercise: Raise the bus factor of a file, keep an agreement that a program checks, change a unit without a red test in between, and hand a program of your own to somebody else
- Figures: semantic-conflict.svg shows two green branches and their red merge, because Git reports no conflict; ways.svg shows how the number of pairs grows with the team
- Length: 18 pages

### How we got here: seventy years of programming in one chapter (Wie wir hierher kamen: siebzig Jahre Programmieren in einem Kapitel)
- File: chapters/history/content/history.md
- Learning goal: The reader can judge a new way of programming by the problem it solves and the one it brings, and can read a program that is older than they are.
- Why: Alone: You can tell a fashion from a step forward. With AI: The end of programming has been announced before, and it helps to know what happened then.
- Must cover: one scarcity per era and what came after it; the same task in Fortran, COBOL and BASIC, really run; data whose form is only in the program; the swing between shared and own computers; the years from 2007 to 2015 in one paragraph; a look back at all of part II; five questions for the next revolution; how a compiler differs from a language model
- Concepts: punched card (Lochkarte), batch processing (Stapelverarbeitung), time sharing (Time-Sharing), software crisis (Softwarekrise), spreadsheet (Tabellenkalkulation), mainframe (Großrechner)
- People: The six programmers of ENIAC, Eckert and Mauchly (Programs of cables); John Backus (Automatic programming); Jean Sammet and Grace Hopper (A common language for business); Fernando Corbató (Time sharing); John Kemeny and Thomas Kurtz (Programming for everybody); Gordon Moore (Doubling); Ken Thompson and Dennis Ritchie (Unix in C); Gary Kildall (An operating system for many machines); Dan Bricklin and Bob Frankston (The spreadsheet); Richard Stallman (Free software)
- Prerequisites: chapters @source-to-machine, @teams
- Languages: Fortran, COBOL and BASIC to read, Python to run
- Aimee: not touched
- Exercise: Read a COBOL program, accept a point on a card, judge a promise with five questions, ask somebody who was there
- Figures: pendulum.svg shows the computer moving between shared and own, because the pattern is hard to see in the text
- Length: 16 pages

**Part III: Turning ideas into software fast** (Teil III: Ideen schnell umsetzen)

### From the idea to the first version (Von der Idee zur ersten Fassung)
- File: chapters/scoping/content/scoping.md
- Learning goal: The reader can cut an idea down to a first version that is finished in days and answers a question.
- Why: Alone: Your own time is the scarcest thing you have. With AI: building is fast now, so it matters all the more what you build.
- Must cover: an AI as opponent for the idea
- Concepts: requirement (Anforderung), minimum viable product (Kleinstes nützliches Produkt), prototype (Prototyp), iteration, success metric (Erfolgsmaß)
- People: Barry Boehm (The greatest risk decides); The seventeen authors of the Agile Manifesto (Working software, and change)
- Prerequisites: chapter @design
- Languages: none; choosing the language is part of the decision
- Aimee: The step from searching to answering is planned and cut to size
- Security Book: "Data Protection in the Office" (`data-protection`), seven principles: collect only what the purpose needs
- Exercise: Describe an idea of your own on one page and strike things out until it fits a weekend
- Figures: first-cut.svg shows a thin slice through all layers, because many finish one layer instead
- Length: 10 pages

### How a language model works (Wie ein Sprachmodell arbeitet)
- File: chapters/understanding-ai/content/understanding-ai.md
- Learning goal: The reader can explain how a language model produces text, and predict where it goes wrong.
- Why: Alone: You can judge without outside advice what a model will do for you. With AI: if you know how mistakes arise, you look for them in the right place.
- Must cover: model at a provider or on your own machine; copyright; fine-tuning in brief
- Concepts: backpropagation (Fehlerrückführung), machine learning (Maschinelles Lernen), language model (Sprachmodell), token, training, inference (Inferenz), context window (Kontextfenster), temperature (Temperatur), fine-tuning (Nachtrainieren), bias (Verzerrung), tokenizer, weight (Gewicht), attention
- People: Geoffrey Hinton, with David Rumelhart and Ronald Williams (Backpropagation); Marvin Minsky and Seymour Papert (Limits of a single layer); Yann LeCun and Yoshua Bengio (Neural networks when few believed in them); Fei-Fei Li (The examples); Alan Turing (The imitation game); Joseph Weizenbaum (A program that seems to understand)
- Prerequisites: chapters @algorithms, @networking
- Languages: Python leads; a tiny word model to rebuild
- Aimee: A tiny word model learns from your own notes and invents new ones, visibly wrong
- Security Book: "What Others Know About You" (`what-others-know`), questions to the machine; "Data Protection in the Office" (`data-protection`), AI services in the office
- Exercise: Ask a model ten questions, guess first which it gets wrong, and check every answer
- Figures: next-token.svg shows the choice of the next token, because many oddities follow from it
- Length: 18 pages

### Semantic search: searching by meaning (Semantische Suche: Suchen nach Bedeutung)
- File: chapters/semantic-search/content/semantic-search.md
- Learning goal: The reader can build a search that finds fitting notes without the exact word, and measure its benefit.
- Why: Alone: A small search of your own is often enough and keeps the data at home. With AI: an assistant too finds only what a good search delivers.
- Must cover: combining word search and search by meaning; an embedding of a note is personal data too; a deleted note has to leave index and embeddings as well
- Concepts: embedding, vector (Vektor), similarity measure (Ähnlichkeitsmaß), vector index (Vektorindex), hybrid search (Hybride Suche), precision (Genauigkeit), recall (Trefferquote), personal data (Personenbezogene Daten)
- People: Doug Cutting (Word search for everybody)
- Prerequisites: chapters @understanding-ai, @databases
- Languages: Python leads; comparing the vectors in Rust, tied into the service in Go
- Aimee: "Where was that place with the terrace?" finds the note about the beer garden; related notes stand beside it, as in the prototype from @smalltalk
- Security Book: "Data Protection in the Office" (`data-protection`), what counts as personal data even without a name, and a plan for deleting
- Exercise: Twenty questions with known answers; compare how often word search and search by meaning are right; then delete a note and prove that neither search finds it any more
- Figures: meaning.svg shows notes as points on a plane, because similarity as distance is clear at once
- Length: 18 pages

### Retrieval (RAG): answers with sources (Retrieval (RAG): Antworten mit Quellen)
- File: chapters/answers-with-sources/content/answers-with-sources.md
- Learning goal: The reader can have a language model answer from their own documents, and measure how often the answer is right and backed by a source.
- Why: Alone: You can build a tool on your own that knows your documents. With AI: sources make an answer checkable.
- Must cover: retrieval compared with fine-tuning; planted instructions; outages and cost; what the user sees while the model works
- Concepts: retrieval-augmented generation (Abrufgestützte Erzeugung), system prompt (Systemprompt), structured output (Strukturierte Ausgabe), prompt injection, answer evaluation (Bewertung), streaming
- Prerequisites: chapters @query-language, @semantic-search, @secure-programs
- Languages: Go leads; Python for the evaluation
- Aimee: Aimee answers questions and names the notes the answer comes from; the model searches through the query language, and the parser rejects nonsense
- Security Book: "Untrusted Input and Cookies" (`untrusted-input`), prompt injection; "What Others Know About You" (`what-others-know`), questions to the machine
- Exercise: Store a note with a planted instruction and show the most it can do
- Figures: answer-path.svg shows where the model sits and where ordinary code checks, because the responsibility lies in between
- Length: 18 pages

### AI agents that work on their own (KI-Agenten, die selbst arbeiten)
- File: chapters/ai-agents/content/ai-agents.md
- Learning goal: The reader can hand a larger task to an agent, limit its rights and accept or refuse the result.
- Why: Alone: Several tasks run while you work on one. With AI: without limits and acceptance you take over work that nobody has checked.
- Must cover: instructions in the repository; several tasks side by side; the same tasks for a small and a strong model; what a run costs
- Concepts: AI agent (KI-Agent), tool use (Werkzeugaufruf), agent loop (Agentenschleife), sandbox (Abgeschottete Umgebung), human in the loop (Mensch in der Schleife), Model Context Protocol (MCP), prompt injection (Prompt-Injection)
- Prerequisites: chapters @coding-with-ai, @secure-programs
- Languages: all three, depending on the part of Aimee
- Aimee: Through MCP, Aimee becomes a tool for other assistants, read-only at first; an agent builds a whole feature as a pull request, such as reminders for dates in the notes
- Security Book: "Confining Services and Containers" (`confining-services`), fences around a program you do not quite trust; "Simulating Attacks in the Lab" (`simulating-attacks`), set scope and stop criteria first
- Exercise: Set down what the agent must not do; then try to get it to do so, and show that the limit holds
- Figures: agent-loop.svg shows model, tools and limits, because rights hang on the tools
- Length: 18 pages

### Containers: it runs the same everywhere (Container: läuft überall gleich)
- File: chapters/containers/content/containers.md
- Learning goal: The reader can pack a program and its environment into an image that runs the same on another machine.
- Why: Alone: The environment is written down and does not have to stay in your head. With AI: an agent gets a room in which it can break nothing important.
- Must cover: what a container is not; why the images of Go and Rust are small and that of Python is not
- Concepts: container, container image (Image), image layer (Image-Schicht), registry, volume, orchestration (Orchestrierung)
- Prerequisites: chapters @operating-system, @login
- Languages: all three
- Aimee: Service, database and AI part run in containers of their own
- Security Book: "Confining Services and Containers" (`confining-services`), running containers safely; "Kubernetes: Many Containers, One Cluster" (`kubernetes`), many containers, one cluster
- Exercise: Pack Aimee into images, delete the containers and show that the notes are still there
- Figures: layers.svg shows the layers of an image, because their order decides build time and size
- Length: 14 pages

### Understanding the cloud (Die Cloud verstehen)
- File: chapters/cloud/content/cloud.md
- Learning goal: The reader can choose fitting cloud services for a project and estimate the monthly cost beforehand.
- Why: Alone: You rent the operations of a whole team, and get the bill too. With AI: a generated setup can be expensive or open without anyone noticing.
- Must cover: where the data lies; what the public Aimee can do without models; reaching the reader's own Aimee at home without making it public (SSH tunnel, WireGuard)
- Concepts: infrastructure as a service (Infrastruktur als Dienst), managed service (Verwalteter Dienst), serverless, tunnel (Tunnel), virtual private network (Virtuelles privates Netz), scaling (Skalierung), region, vendor lock-in (Anbieterbindung)
- Prerequisites: chapters @containers, @networking
- Languages: Go leads; one small job in Python as a function without a server
- Aimee: Aimee can be reached on the road: in public with the invented sample collection and without models, and through a tunnel at home with the reader's own notes
- Security Book: "The Office in the Cloud" (`office-cloud`), who does what, and how do you move out again; "Central Login and Administrator Accounts" (`central-login`), separate accounts for administration and daily work; "Rented Servers in the Cloud" (`rented-servers`), what is different from a server of your own; "Setting Up and Running a VPN" (`vpn`), all steps of WireGuard
- Exercise: Run it in public, set a cost limit, then delete everything and check that nothing keeps running
- Figures: who-does-what.svg shows what the provider runs and what you run, because price and effort hang on it
- Length: 18 pages

### Continuous delivery: from commit to user (Kontinuierliche Auslieferung: vom Commit zum Benutzer)
- File: chapters/delivery/content/delivery.md
- Learning goal: The reader can have every change tested and delivered automatically, and take back a bad one.
- Why: Alone: The pipeline forgets no step, not even at midnight. With AI: every change goes through the same check, no matter who wrote it.
- Must cover: secrets in the pipeline; a pull request is tested in the merged state (promised by @teams); known holes with the Go that builds the image
- Concepts: continuous integration (Kontinuierliche Integration), continuous delivery (Kontinuierliche Auslieferung), pipeline, branch protection (Branch-Schutz), infrastructure as code (Infrastruktur als Code), rollback (Rücknahme), feature flag (Funktionsschalter)
- Prerequisites: chapters @versions, @first-tests, @cloud
- Languages: all three in one pipeline
- Aimee: Every accepted change reaches Aimee by itself
- Security Book: "Running pf" (`running-pf`), change without fear: procedure and fallback; "Keys and Certificates in Operation" (`keys-and-certificates`), a register of keys
- Exercise: Hand in a faulty change and show that the pipeline stops it; then take back one that was delivered
- Figures: pipeline.svg shows the stations from commit to operation, because otherwise you do not see where it stops
- Length: 14 pages

### Operations: running and watching (Betrieb: laufen lassen und beobachten)
- File: chapters/operations/content/operations.md
- Learning goal: The reader learns about an outage before the users do, finds the cause in the records, and can put the questions of famous failures to their own program.
- Why: Alone: You cannot watch all the time, so the service has to report to you. With AI: some faults in generated code and in answers show up only in operation.
- Must cover: watching cost and quality of the AI; a deadline for every kind of data; a deleted note leaves the backups in time, and does not come back with a restore; famous failures (Therac-25, Ariane 5, Patriot, Mars Climate Orbiter, Knight Capital, CrowdStrike), Apollo 11 as the case that held, and their common causes
- Concepts: observability (Beobachtbarkeit), metric (Messwert), trace, alert (Alarm), availability (Verfügbarkeit), recovery (Wiederherstellung), postmortem (Nachbetrachtung), deletion policy (Löschkonzept), canary release (Canary Release)
- People: Margaret Hamilton (Software that recovers and drops the less important)
- Prerequisites: chapters @delivery, @debugging
- Languages: Go leads; Python for the analysis
- Aimee: Aimee reports outages, rising cost and answers that get worse
- Security Book: "Monitoring and Detecting" (`monitoring`), from the alarm to the human; "Backups That Nobody Can Delete" (`server-backup`), the backup nobody can delete; "Responding and Improving" (`responding`), what to do in an incident; "Data Protection in the Office" (`data-protection`), the plan for deleting
- Exercise: Let the service fail on purpose and measure how long the alarm takes; restore a backup and show that a deleted note does not come back; answer the questions of the famous failures for Aimee
- Figures: alarm-path.svg shows the way from the fault to the human, because every station can fail
- Length: 18 pages

### One idea, one weekend (Eine Idee, ein Wochenende)
- File: chapters/one-weekend/content/one-weekend.md
- Learning goal: The reader has built an idea of their own, published it and shown it to a person who uses it.
- Why: Alone: Having gone the whole way once takes the fear out of the next idea. With AI: here it shows what you hand over and what you decide yourself.
- Must cover: choosing the language with reasons; building with agents, with a measured second run; the ten minutes on a real device; the notes of part III; the reader's own language of the year
- Concepts: no new ones, the chapter applies the known ones
- Prerequisites: chapters @scoping to @operations
- Languages: the reader's choice, with reasons
- Aimee: Aimee helps along: by now it holds your own notes from the whole book
- Security Book: "Assessing Risks" (`risks`), weigh benefit against effort
- Exercise: Carry out your own idea from chapter @scoping and compare the result with the first sheet
- Figures: schedule.svg shows the hours of the weekend, because beginners underestimate checking and delivering
- Length: 14 pages

### Glossary (Glossar)
- File: chapters/glossary/content/glossary.md
- Learning goal: The reader can explain every term in one sentence and find the place in the book.
- Must cover: all terms from the lines "Concepts", in both languages, with explanation and chapter
- Prerequisites: none
- Exercise: self-test with pairs of terms that are easy to confuse, grouped by part
- Figures: none, because a list of terms does not get clearer with one
- Length: 12 pages

**Estimated total: 750 pages** in English, for information only.

## 2. Required items

| Required item | Chapter |
|---|---|
| Programming without previous knowledge | @first-program, @building-blocks, @functions-and-lists |
| Variables, operators, conditions, loops, input and output | @building-blocks |
| Functions, scope, recursion | @functions-and-lists |
| Reading the syntax of any language | @reading-code, a grammar of one's own in @query-language |
| Lists and maps as tools | @functions-and-lists, how they work inside in @data-structures |
| Data structures: records, arrays, linked lists, stacks, queues, hash tables, sets, trees, graphs | @data-structures |
| Searching and sorting | @algorithms |
| Python, Go and Rust from the start | from @first-program, overview in @building-blocks and @functions-and-lists |
| Concepts named and explained | every chapter, line "Concepts"; all together in @glossary |
| Programming styles: imperative, procedural, object-oriented, functional | @styles |
| Declarative and logic programming | @declarative, also in @databases (SQL) and @delivery (infrastructure as code) |
| Type systems and type inference | @types |
| How languages run: compiler, interpreter, bytecode, JIT | @first-program (overview), @source-to-machine |
| Three strategies for memory | @memory |
| Errors as a concept: exception, error value, result | @files-and-errors |
| Polymorphism, composition over inheritance | @types (interface, trait, generics), @styles (inheritance), comparison in @solid |
| State, side effects, immutability | @styles, applied in @first-tests and @concurrency |
| Models of concurrency | @concurrency |
| Limits of the computable and of running time | @query-language (Turing completeness, halting problem), @algorithms (big O notation) |
| Coupling and cohesion before the patterns | @design, then @design-patterns |
| A query language with parser and interpreter | @query-language, used in @databases, @web-application, @design-patterns and @answers-with-sources |
| Language of the year | @first-program (the idea), @racket, @smalltalk, @haskell, @one-weekend (the reader's own choice) |
| Virtual machine, image and test-driven development | @smalltalk, the virtual machine also in @source-to-machine |
| The people behind the ideas | line "People" in the chapters, overview above |
| Design patterns | @design-patterns |
| Architectural patterns | @architecture |
| Memory errors in C and their solution in Rust | @memory, also @data-structures, @source-to-machine and @concurrency |
| How data lies in the machine | @numbers-and-text, @memory, @data-structures |
| Estimate and measure running time | @data-structures, @algorithms, @faster |
| Operating system and network | @files-and-errors, @operating-system, @concurrency, @networking |
| Databases and SQL, isolation, ORM and the N+1 problem | @databases |
| Web applications, same-origin policy and CORS | @web-application |
| Clean Code: core ideas and objections | @clean-code, applied in @coding-with-ai |
| Human readable code: what the term means | @clean-code |
| The two hard things: naming, and cache invalidation | @clean-code, @distributed-systems |
| Writing software in teams | @teams, with @versions (pull requests, reviews) and @architecture (decision records) |
| Stable and maintainable programs | @teams, which points to the chapters with the single protections |
| Null, the "billion dollar mistake", and interfaces without null | @types |
| Names that warn: `maybe`, `try`, `must` | @types (missing values), @files-and-errors (errors), checked by a program in @teams |
| Famous failures and their common causes | @operations |
| "Let it crash" in Elixir | @concurrency |
| A large rewrite by an AI: Bun | @coding-with-ai |
| Law of Demeter, command-query separation, invariants, state machines | @design |
| DRY, KISS, YAGNI, documentation | @clean-code |
| Divide and conquer, greedy algorithms, dynamic programming | @algorithms |
| Compression, checksums, error correction | @information |
| History: what each step made easy, and what became scarce afterwards | @history |
| Proving programs right: invariants on paper, model checking with TLA+, machine-checked proofs with Dafny | @reasoning, @model-checking, @machine-proofs |
| Usability: undo, modes, response times, tests with people | @usability; use without a mouse in @web-application |
| Regular expressions and their limits | @query-language |
| Test doubles and property-based tests | @first-tests, @haskell |
| Build tools, linking, profilers | @source-to-machine, @faster |
| Design and version interfaces | @networking |
| Non-relational databases | @databases |
| Domain-driven design | @architecture |
| Distributed systems: CAP, eventual consistency, idempotence, caches, queues | @distributed-systems |
| Publish your own work as open source | @other-peoples-code |
| Bias, responsibility, fine-tuning or retrieval | @understanding-ai, comparison in @answers-with-sources |
| Aimee as a tool for other assistants (MCP) | @ai-agents |
| SOLID: SRP, OCP, LSP, ISP, DIP | @solid, DIP on a large scale in @architecture |
| Git and working together | @versions, @other-peoples-code, @teams |
| Tests and finding faults | @first-tests, @debugging |
| AI from part I | @ai-as-tutor (explains), @coding-with-ai (writes), @ai-agents (takes over tasks) |
| AI inside your own program | @understanding-ai, @semantic-search, @answers-with-sources |
| Ideas from the Security Book | every chapter, line "Security Book"; brought together in @secure-programs |
| From the idea to a first version | @scoping, @one-weekend |
| Encryption, digital signatures, certificates | @secure-programs |
| Login, sessions, attacks on web applications | @login |
| Login through another service, limits on attempts | @login |
| Personal data and deleting for real | @semantic-search, @operations |
| Privacy by design: answers instead of data | @architecture |
| Cloud and containers | @containers, @cloud |
| Delivery and operations | @delivery, @operations |
| Glossary | @glossary |

## 3. Decisions

Decided by Ralf:

1. **Order:** first sound knowledge about programming and how things work, then implementing ideas fast with cloud and AI technology.
2. **Repository:** the same structure as the Security Book.
3. **Three parts:** from beginner to expert, as in the Security Book.
4. **Languages:** all three from the start. Memory problems in C and their solution in Rust stand directly side by side.
5. **AI:** helps from part I.
6. **Security Book:** the chapters refer to it and take up its ideas and concepts. A chapter where nothing fits has no reference, for example @history.
7. **Running example:** the reader's own AI memory. It searches the reader's notes and documents and later answers questions about them.
8. **Concepts:** named and explained throughout, from the means of the languages to design and architectural patterns. This includes the programming styles (short), declarative and logic programming, type systems with type inference, and Turing completeness.
9. **Further topics:** how languages run, strategies for memory, errors as a concept, polymorphism and composition, state and side effects, models of concurrency, limits of the computable, coupling and cohesion before the patterns.
10. **A query language of its own:** the readers build parser and interpreter for the search in Aimee.
11. **Patterns:** about a dozen that solve a real problem in the project, instead of a complete catalog.
12. **Language of the year:** the book takes up the idea and presents further languages: Smalltalk (Pharo, Squeak, Cuis), Racket or Scheme, and Haskell. Smalltalk is especially important, with its virtual machine, test-driven development and the image instead of single source files.
13. **People:** important minds such as Bertrand Meyer, Alan Kay, Kent Beck and "Uncle Bob" appear to explain core ideas.
14. **Everything counts:** all topics are important, for working alone and with AI. There is no ranking and no shortcut through the book.
15. **Completeness:** the book explains principles such as LSP and ISP one by one. All additions proposed on 28 December 2026 are in, among them the chapter @distributed-systems.
16. **Two languages of the book:** the whole book is written in English first and then translated into German, chapter 1 included. The translation starts after Ralf has read the English book, and Ralf's corrections go in first (29 December 2026). The same order holds for every later update, in both books: first the English edition, then the translation, because the books are updated regularly (31 December 2026).
17. **Topics from the Security Book:** encryption, signatures and certificates, personal data and deletion, login through another service, limits on login attempts, and answers instead of data are sections of their own, explained in full.
18. **Basics by name:** variables, loops, functions, data structures and the like stand by name in the table of contents.
19. **Table of contents:** approved by Ralf on 28 December 2026. Nine chapters came later at Ralf's wish, see points 25 and 35.
20. **The name of the example** is Aimee, short for "AI Memory Engine for Everyone", and the command is `aimee`. The text calls Aimee "it", because a program is not a person. Whether the name stays is open, see the end of this section.
21. **Marks at the side:** every program shows its language and file, every command its operating system.
22. **Tables** have a border around every cell.
23. **Code in pieces:** no page full of code. Two languages are separated by explanations.
24. **Programs in a repository of their own:** all code of the book is in `rbe/software-development-examples`. It has the MIT license (decided by Ralf on 29 December 2026).
25. **Later additions (29 and 30 December 2026),** all wished for or chosen by Ralf and written:
    - a chapter on reading and understanding the syntax of any language (@reading-code)
    - a chapter on writing software in teams, and on stable and maintainable programs (@teams)
    - null as the "billion dollar mistake", with Kotlin's nullable types and interfaces without null (@types)
    - `maybe` as a prefix for values that may be missing (@types), and names that warn of errors (@files-and-errors)
    - what "human readable code" means (@clean-code)
    - the two hard things (@clean-code, @distributed-systems)
    - famous software failures and their common causes (@operations)
    - "let it crash" in Elixir (@concurrency)
    - the creators of Python, Go and Rust (@first-program), Niklaus Wirth and Ada Lovelace (@building-blocks), Konrad Zuse (@numbers-and-text), John von Neumann (@source-to-machine), Tim Berners-Lee (@networking), Geoffrey Hinton (@understanding-ai), Margaret Hamilton and Apollo 11 (@operations)
    - the move of Bun from Zig to Rust with an AI (@coding-with-ai)
    - chapters on information (@information), usability (@usability) and the history of programming (@history), chosen on 30 December 2026 from the proposals that followed from the list of people in Ralf's notebook
    - people from that list in 18 chapters that existed already, see "The people behind the ideas"
    - three chapters on proving programs right (@reasoning, @model-checking, @machine-proofs), chosen on 30 December 2026 as the "big version" of the fourth proposal from the notebook
26. **Docs and prompts follow every change (29 December 2026):** after a new idea or a change, README, contents, plan and prompts are updated in the same pull request. `CLAUDE.md` lists the files.
27. **Both books look the same (29 December 2026):** the Security Book takes over the borders of the tables and the colored marks at the side from this book. So these stay as they are here.

28. **Every reference is a link (30 December 2026),** in all books: chapters, sections, figures, sources, terms, programs. `prompts/book.md` says how to write them, and `make check` finds the ones that are only text.
29. **The model:** chapter @first-program, revised after Ralf's remarks, is the model for all others (28 December 2026).
30. **Cloud:** the chapters name no provider to rent from. They explain and show general steps that work with any of them (29 December 2026). A provider may appear as an example of a fact, with its source.
31. **AI service:** beside the local models, Mistral is the rented one that the book shows, behind the same small interface (29 December 2026).
32. **Titles of the Security Book** stand in English in the English edition (28 December 2026).
33. **Facts and quotes** are compared with the original sources. This was done for the whole book on 29 December 2026 at Ralf's wish, and it holds for everything that is added.
34. **Old modules on purpose:** `other-peoples-code` brings modules with known holes. A file in both repositories tells Dependabot to leave them alone, after a question by Ralf.
35. **Review of the whole book (31 December 2026).** Ralf asked for a review and then: "Fix all in docs, prompts and English version only." So all points of the report are in the book:
    - **A chapter of its own for the login** (@login), split off from @web-application, which now has a guided build and the same-origin policy.
    - **Order:** @reasoning stands directly before @model-checking.
    - **Copying a new state:** commit, make a branch, copy, look, then "What changed". Chapter @source-to-machine shows it, all later chapters do it. In @databases, @networking and from @design to @distributed-systems, the reader first writes one function of the new state.
    - **Checkpoints** where Aimee is rebuilt or much is typed (@numbers-and-text, @files-and-errors, @algorithms, @query-language), start files in @memory, and small tasks in Go from part I on.
    - **Added:** exceptions of one's own, comprehensions, bit flags, priority queue, search tree, code coverage, remotes and rebase, tail calls, virtual memory, file descriptor, scheduler, isolation, object-relational mappers, consensus, user stories with Scrum and Kanban, the years 2007 to 2015, a tunnel and a VPN to the Aimee at home, tests of the merge result, and early hits while the AI still answers.
    - **A strong model beside the small one:** real runs in @coding-with-ai, @ai-agents and @one-weekend, and real answers in the exercises of @design, @solid, @design-patterns, @architecture and @distributed-systems. They come from Claude models, and the text says so.
    - **Shorter:** @haskell, the famous failures in @operations, `maybe` in @files-and-errors.
    - **No Wikipedia** as a source for facts, quotes or ideas.
36. **No German texts for now (31 December 2026):** Ralf translates later. "Two editions" in [`book.md`](book.md#two-editions) says what that means.
37. **Second review, of the programs (31 December 2026).** Ralf asked for a review of what the first one had changed, and then to fix every point:
    - **One rule for the notes:** the page and the model of @answers-with-sources get them from the same function, `core.Fitting`.
    - **Settings instead of fixed ports** in `servers.py` of @semantic-search.
    - **`.gitignore`** never loses a line from one state of Aimee to the next, and `make check` compares them.
    - **Files of an exercise** are called `NAME.go`, `NAME_test.go` and `NAME_solution.go`, side by side.
    - **Search trees** in @data-structures say how long planting takes.
    - **Two jobs for an open pull request** stay in @delivery, because they test different things. The chapter says so, and how to save one.
    - **The state of the German edition** stands in one place, "Two editions" in [`book.md`](book.md#two-editions).
38. **All repositories are public (1 January 2027)**, so the links of the book lead somewhere for every reader, and GitHub runs the tests of [software-development-examples](https://github.com/rbe/software-development-examples).
39. **The tests run on macOS and Windows too (1 January 2027).** Ralf was asked whether more chapters should run their tests there, and chose: "Yes, extend the tests." Before, 28 chapters were skipped on macOS and 31 on Windows.
    - **Only a subject that needs Linux stays there:** the containers in @containers, @cloud, @delivery and @operations. On Windows, they and the other chapters that send the reader to WSL are tested under WSL.
    - **What differs between the systems** stands in one file, `tools/examples/systems.py`. The rules for tests are in [`aimee.md`](aimee.md), the jobs in the [README](../README.md#what-github-tests).
    - **Found and corrected in the book:** in @haskell, the step that installs QuickCheck on macOS and Windows hid the library `directory`. @source-to-machine now names the messages of the linker of macOS, the library that is not found there, and the old make, which compares whole seconds. @secure-programs shows how to look into the environment of a process on macOS. @source-to-machine and @secure-programs name the package that `venv` needs on Ubuntu. @containers, @delivery and @operations now send readers with Windows to WSL, as @cloud did.
    - **Found and corrected in the programs:** a test of the fence for PDF files that proved nothing on Windows, a test with a file name that Windows forbids, and `peek.py`, which did not understand the line ends of Windows.
    - **Corrected later that day:** the test that adds notes with the same title at the same moment waited too long for the database on a slow Windows machine. It adds five instead of twenty, in @databases, @web-application, @login, @design, @solid and @design-patterns.
    - **The boxes "Tested with"** say for each chapter what passed there and what was left out.
40. **How to work with the book and its programs (1 January 2027)** stands in the [README](../README.md#change-a-chapter-or-a-program), at Ralf's wish: "Document how to work with the book and example pipeline in appropriate place like README.md", and in step with the Security Book. Both use the same six sections in the same order: "Change a chapter or a program", "Build the book", "Run the tests", "Export the programs", "What GitHub tests", "When a job is red". The README of the programs says that it is generated and links there.
41. **The same Make targets in both books (1 January 2027).** Ralf: "Both books should use same Make targets (prefer `make code` for generating code, target should clearly tell what it does), no deleting by hand should be necessary." So `make code` only generates, `make export EXAMPLES=FOLDER` also updates the clone, and `make test` is new here. The list is in [`book.md`](book.md#makefile-targets).

Proposals. The book follows them, and Ralf can still change them:

42. **The three languages** are Python, Go and Rust. C joins to show problems. JavaScript in the browser, SQL for databases, a short example in Prolog for logic programming.
43. **One leading language per chapter.** The others join where the comparison teaches something.
44. **The AI grows with the reader:** it explains in part I, writes code to be checked in part II, and builds whole features as an agent in part III.
45. **The example grows** from a script to a service on the network, then to the cloud and AI.
46. **German edition:** it shares the code, the sources of the figures and the references with the English one. It reads as if written in German, and addresses the reader as "du".
47. **Title:** "Art of Coding", after the name of the project, in both editions.
48. **Readers:** part I starts without previous knowledge. The parts build on each other.
49. **Length:** no page limit. The PDF has about 1,070 pages. The lengths in section 1 are the estimates from before the writing.
50. **Guest chapters:** Smalltalk, Racket and Haskell get one short chapter each, and Pharo is installed. The line from Lisp through Scheme to Racket stands in @racket.
51. **The line "Why":** each chapter says briefly why its topic matters alone and with AI.
52. **Not in the book:** apps for phone and desktop, and the mathematics of machine learning. Each of them needs a book of its own. (Formal proofs stood here too, until Ralf chose three chapters on them, see point 25.)
53. **Larger new topics** go to Ralf as a proposal, with chapters and content, before they are written.

Open:

- **The name Aimee:** others use it too, above all [RakuenSoftware/aimee](https://github.com/RakuenSoftware/aimee), a memory for AI tools with the same command. Ralf decides after reading the book. Ask before the German translation starts. Until then the name stays everywhere. If it is kept, the book gets one sentence saying that the two have nothing to do with each other.
- **Later updates:** whether Ralf reads each change of the English text before it is translated.
- **Stories from Ralf:** one in @first-program, two in @history, each marked `[CHECK: story from Ralf ...]`.
- **A license for the text of the book.** Only the programs have one, MIT.
- **AI as author:** @coding-with-ai says that its draft was written with a Claude model, and @one-weekend that an AI agent built its program. Ralf was asked whether the first sentence stays.
- **Not tried out:** the programs pass their tests on Linux, macOS and Windows, but nobody has followed the steps on macOS and Windows by hand, above all those that install tools. The containers were not tried on macOS at all. Nor were a rented server, a real telephone with the calendar file of @one-weekend, and the service of Mistral. The pipeline of @delivery ran in Gitea on 31 December 2026, for pushes and for two pull requests, with settings for our network; protecting the branch, a pull request from a stranger, and GitHub were not tried out. The boxes "Tested with" say so for each chapter.

## 4. Tools

The versions are those of the tests, on Ubuntu 26.04 LTS in December 2026. "All" means Linux, macOS and Windows according to the makers. The licenses come from the packages of Ubuntu or from the repository of the maker. Only the tools that a reader installs stand here; each chapter names the rest in its box "Tested with".

| Tool | Group | Purpose | Systems | License | Chapter |
|---|---|---|---|---|---|
| Python 3.14.4 | language | scripts, analysis, AI | all | Python Software Foundation License | from @first-program |
| Go 1.26.8 | language | services on the network | all | BSD, 3 clauses | from @first-program |
| Rust with Cargo 1.93.1 | language | components that must be fast and safe | all | MIT or Apache 2.0 | from @first-program |
| C compiler (gcc 15.2.0 or clang 21.1.8) with AddressSanitizer | language | show and report memory errors | all, on Windows easiest under WSL | gcc: GPL 3; clang: Apache 2.0 with LLVM exceptions | from @numbers-and-text |
| SWI-Prolog 9.2.9 | language | a short example of logic programming | all | BSD, 2 clauses | @declarative |
| Racket 8.18 | guest language | code as data, and macros | all | MIT or Apache 2.0, parts of the runtime under others | @racket |
| Pharo 14.0 | guest language | Smalltalk with image and virtual machine | all | MIT, parts Apache 2.0 | @smalltalk |
| GHC 9.10.3 | guest language | compile and try out Haskell | all | BSD, 3 clauses | @haskell |
| strace 6.19 | analysis | watch system calls | Linux; Process Monitor on Windows | LGPL 2.1 or later | @operating-system |
| curl 8.18.0 | analysis | make web requests by hand | all | curl license, similar to MIT | @networking |
| SQLite 3.46.1 | data | a database without a server of its own | all | public domain | from @declarative |
| Git 2.53.0 | craft | manage versions | all | GPL 2 | @versions |
| pytest 9.0.2, go test, cargo test | craft | run tests | all | pytest: MIT; the others belong to their language | from @first-tests |
| TLA+ tools (TLC), with Java | craft | check every order of steps in a model | all | MIT | @model-checking |
| Dafny 4.11.0 | craft | proofs that a machine checks | all | MIT | @machine-proofs |
| govulncheck | craft | find known holes in the libraries of a Go program | all | BSD, 3 clauses | from @other-peoples-code |
| WireGuard | operations | a private network between your own devices | all | GPL 2 on Linux, other parts MIT and others | @cloud |
| Podman 5.7.0 with podman-compose 1.5.0 | operations | build and start containers | all, on macOS and Windows through a Linux machine | Apache 2.0; podman-compose: GPL 2 | from @containers |
| AI assistant and agent | AI | explain, create and change code | the reader's choice | depends on the maker | @ai-as-tutor, @coding-with-ai, @ai-agents |
| llama.cpp 8681 with small open models | AI | search by meaning, answer questions, on the reader's own computer | all | MIT; each model has its own | from @understanding-ai |
| Mistral | AI | the same, as a rented service | any | depends on the contract | @answers-with-sources |
| A rented server of any provider | operations | run in public | Linux | depends on the provider | @cloud, @delivery, @operations |
