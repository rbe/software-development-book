# Table of contents

"Art of Coding" has three parts, from beginner to expert, and a glossary. What each one must achieve is in the [book plan](prompts/plan.md).

Each chapter opens with the scene that its first section names. After the sections listed here, every chapter ends with an exercise, a summary with review questions, the new terms and its sources. The book is written in English and then translated into German. The code name of a chapter, such as `memory`, is the name of its folder and the same in both editions. The numbers of the chapters are counted when the book is built.

## Part I: Programming from the ground up

*Teil I: Programmieren von Grund auf*

### Your first program

`first-program`, German: Das erste Programm

- A note that got lost: what a program is for
- Set up your workshop: editor, command line, three languages
- Ten lines of Python: statements and output
- Comments
- The same program in Go and Rust
- Interpreter and compiler: what happens between start and output
- Reading error messages: syntax and semantics
- What Python, Go and Rust are good at
- A new language every year

### The building blocks: variables, conditions and loops

`building-blocks`, German: Die Bausteine: Variablen, Bedingungen und Schleifen

- Where is that note? From a task to single steps
- Variables and assignment
- Basic types: numbers, strings, true and false
- Expressions and operators
- Conditions: if, else and match
- Loops: for, while and when to stop
- Input and output
- The same blocks in Go and Rust

### Functions, lists and maps

`functions-and-lists`, German: Funktionen, Listen und Maps

- Twenty notes, one variable: why single values are not enough
- Lists: many values in order
- Looping through a list
- Maps: find a value by its key
- Functions: parameters and return values
- Scope: where a name is valid
- Recursion: a function that calls itself
- Standard library: use what is already there
- Checking input before you use it
- Functions, lists and maps in Go and Rust

### Reading any language: the rules behind the signs

`reading-code`, German: Jede Sprache lesen: die Regeln hinter den Zeichen

- A language you never learned: read it anyway
- The pieces of a program: names, keywords, literals, signs
- What belongs together: brackets, indentation, parentheses
- Who goes first: precedence and parentheses
- Calls and declarations: the same content in another order
- False friends: the same sign, another meaning
- Little syntax, much syntax: what each one costs
- Read the rules themselves: a grammar
- How to read a program you have never seen
- Write it as its people do

### AI as your tutor

`ai-as-tutor`, German: Die KI als Lernhilfe

- A very confident wrong answer: hallucination
- Prompts: ask so that you learn something
- Let it explain code and error messages
- Let it test you
- Check an explanation by experiment
- What you do not paste

### Numbers and text in the machine

`numbers-and-text`, German: Zahlen und Text im Rechner

- Müller, twice: the same word, stored differently
- Bits and bytes
- Integers and overflow
- Floating-point numbers: why 0.1 + 0.2 is not 0.3
- Character encoding: Unicode and UTF-8
- Working with strings: cut, join, compare, format
- Characters that look alike
- Dates and time zones

### Files and errors: what can go wrong

`files-and-errors`, German: Dateien und Fehler: was schiefgehen kann

- Half a file: when writing is interrupted
- Paths and folders
- Reading and writing files
- Exceptions in Python
- Errors as values in Go
- Result in Rust
- Handle an error or pass it on
- Aimee reads a folder: an option, two outputs, an exit code
- Replace a file safely

### Memory: where the data lives

`memory`, German: Speicher: wo die Daten liegen

- The word that was too long: a first buffer overflow
- Addresses and pointers
- Stack and heap
- Value and reference
- Three ways to break memory in C
- Ownership: Rust's answer
- Borrowing and lifetimes
- Garbage collection: Python and Go
- Three strategies, three prices

### Data structures: arrays, lists, hash tables, trees, graphs

`data-structures`, German: Datenstrukturen: Felder, Listen, Hashtabellen, Bäume, Graphen

- Ten thousand notes: when a list gets slow
- Records and structs: fields that belong together
- Arrays and dynamic lists
- Linked lists
- Stacks and queues
- Hash tables: what is inside a map
- Sets: every value once
- Trees
- Graphs
- Build an inverted index for the notes
- Abstract data types: what a structure promises
- Which structure for which task?

### Types: find mistakes before the program runs

`types`, German: Typen: Fehler finden, bevor das Programm läuft

- A date where a title should be: what a type is
- Static and dynamic typing
- Strong and weak typing
- Type inference: the compiler works it out
- Enumerations and sum types: one of several
- Null and optional values: when a value is missing
- Designing functions: where may a value be missing?
- Generics: one function for many types
- Interfaces and traits: shared behavior
- Make wrong states impossible

### Algorithms: ways to a result, and their price

`algorithms`, German: Algorithmen: Rechenwege und ihr Preis

- It was fast yesterday: what an algorithm is
- Searching: linear and binary
- Sorting
- Big O notation: how the work grows
- Divide and conquer
- Greedy algorithms: take the best now
- Dynamic programming: never compute twice
- Hard problems and heuristics: when nobody knows a fast way
- Ranking the hits, and finding a word with a typo

### Information: make it smaller, keep it correct

`information`, German: Information: kleiner machen, richtig halten

- Too long, and sometimes wrong: a message by radio
- How much information is in a message?
- Huffman coding: short codes for frequent characters
- Say it once: repetition
- ZIP, gzip and their limits
- Checksums: notice that something is wrong
- Hamming code: repair the wrong bit
- First smaller, then protected: the order matters

### Programming styles: imperative, object-oriented, functional

`styles`, German: Programmierstile: imperativ, objektorientiert, funktional

- One task, four solutions: what a programming style is
- Imperative: step by step
- Procedural: steps with names
- Object-oriented: classes, objects, inheritance
- Functional: pure functions, map and filter
- State, side effects and immutable data
- Most languages mix the styles
- Choose a style for a task

### Declarative and logic programming: say what you want

`declarative`, German: Deklarativ und logisch programmieren: sagen, was man will

- Not how, but what: the declarative style
- A first query in SQL
- Logic programming: facts and rules in Prolog
- Who finds the way?
- What you give up

### Testing: tests that prove something

`first-tests`, German: Testen: Tests, die etwas beweisen

- All green, and still broken: what a test proves
- Your first unit test
- Write down the expectation first
- Edge cases
- The counter-check: a test must be able to fail
- Unit tests and integration tests
- Test doubles and mocks
- Break it on purpose

### Git: keeping versions

`versions`, German: Git: Versionen verwalten

- final_v3_really_final: why you need versions
- Commits: what they really are
- Branches
- Merging and conflicts
- Undo a change
- Find the guilty change with git bisect
- Pull requests and code review
- What stays out of the repository

## Part II: From program to service

*Teil II: Vom Programm zum Dienst*

### Parsers and interpreters: a small language of your own

`query-language`, German: Parser und Interpreter: eine eigene kleine Sprache

- Terrace, but not in winter: why Aimee needs a query language
- Regular expressions and their limits
- Grammar: write down the rules
- Lexer: from characters to tokens
- Parser: from tokens to a syntax tree
- Interpreter: evaluate the tree
- Error messages that help
- Turing completeness: what every language can do
- The halting problem: what no program can decide
- Why your language does less, on purpose

### Guest: Lisp, Scheme and Racket

`racket`, German: Zu Gast: Lisp, Scheme und Racket

- The Lisp family since 1958
- S-expressions: the parentheses are the tree
- The REPL: try it in conversation
- Closures: functions that remember
- Code as data
- Macros: extend the language
- What other languages took from Lisp

### Compilers and build tools: from source code to the machine

`source-to-machine`, German: Übersetzer und Bauwerkzeuge: vom Quelltext zur Maschine

- Works on my machine: what a build does
- Compiler, interpreter, bytecode, JIT
- Machine instructions and registers
- Linking: many files, one program
- Libraries and dependencies
- Build tools for Python, Go, Rust and C
- Copy a new state and keep your own
- Reproducible builds

### Performance: faster, but measured

`faster`, German: Leistung: schneller, aber gemessen

- The wrong suspect: why guessing fails
- Measuring running time and its spread
- Reading a profile
- The processor cache: close is fast
- One language calls another: Python and Rust
- What unsafe means in Rust
- When to stop

### Guest: Smalltalk, the living system

`smalltalk`, German: Zu Gast: Smalltalk, die lebende Umgebung

- A program that never stops
- Everything is an object, everything is a message
- The virtual machine
- The image: a living world instead of source files
- Debugging: change the program while it runs
- Test-driven development in small steps
- Image and Git
- Pharo, Squeak, Cuis
- What stayed behind when files won

### The operating system: processes, files, rights

`operating-system`, German: Das Betriebssystem: Prozesse, Dateien, Rechte

- Who is allowed to read this? What the operating system decides
- Programs and processes
- System calls: asking the kernel
- Files and permissions
- Environment variables and settings
- The command line: small tools, combined
- Services: programs that stay

### Concurrency: several things at once

`concurrency`, German: Nebenläufigkeit: mehreres zugleich

- The entry that vanished: a first race condition
- Concurrency and parallelism
- Threads, shared memory and locks
- Deadlock
- Goroutines and channels: passing messages
- Async and await: waiting without blocking
- Why Rust refuses the data race
- Limit the work in progress

### Guest: Haskell, pure and lazy

`haskell`, German: Zu Gast: Haskell, rein und faul

- Nothing ever changes: programming without assignment
- Pure functions as the rule
- Side effects are visible in the type
- Lazy evaluation: only when needed
- Pattern matching and currying
- Property-based tests: let the machine find the counterexample
- The price of purity

### Networking: programs talk to each other

`networking`, German: Netzwerk: Programme reden miteinander

- A question goes on a journey: client and server
- Addresses, ports and names (DNS)
- TCP in brief
- HTTP by hand
- TLS: who is listening?
- JSON and other formats
- Design an API: REST
- Change an API without breaking others
- Timeouts and errors: when nobody answers

### Databases: data that stays

`databases`, German: Datenbanken: Daten, die bleiben

- Why not simply a file?
- Tables and keys
- SQL: ask and change
- Joins: put tables together
- Normalization: every fact once
- Indexes: find rows quickly
- Transactions (ACID): all or nothing
- SQL injection: never paste values into a command
- From your query language to SQL
- Migrations: change the schema later
- NoSQL: when a table does not fit

### A web application from front to back

`web-application`, German: Eine Webanwendung von vorn bis hinten

- Two programs, one page: browser and server
- Your first page, by hand
- HTML: the content
- CSS: the look
- JavaScript: the behavior
- The server: routes, templates, answers
- Forms, and why you never trust them
- The same-origin policy and CORS: who may read your answers
- Accessibility: usable without a mouse

### Login and its attacks

`login`, German: Anmeldung und ihre Angriffe

- A boat for somebody who cannot swim: who is there?
- Login, sessions and cookies
- Login through another service: OAuth 2.0 and OpenID Connect
- Limit the attempts to log in
- XSS and CSRF: foreign code in your page

### Usability: programs people understand

`usability`, German: Usability: Programme, die man versteht

- The wrong button: whose fault is it?
- What people see, and what they think it does
- From typing to pointing: Sketchpad and the mouse
- Modes: the same key, another effect
- Undo is better than "Are you sure?"
- How fast is fast enough?
- Count before you build: keystrokes and targets
- Words on the screen
- Watch somebody: the usability test

### Clean Code: readable for the next person

`clean-code`, German: Clean Code: lesbar für den Nächsten

- Who wrote this? What makes code readable
- Names that say it
- Functions with one task
- Comments that say why
- DRY, KISS, YAGNI
- Code smells and technical debt
- Refactoring in small steps
- The other side: Ousterhout's objections
- Formatters and linters
- Documentation somebody reads
- Readable for an AI too

### Coding with AI

`coding-with-ai`, German: Mit KI programmieren

- Four minutes, 134 lines: who checks them?
- Specification: say exactly what you want
- Tests as a contract
- Small steps, small commits
- Review what you did not write
- What the compiler already rejects
- When you write it yourself

### Software design: modules, coupling, contracts

`design`, German: Softwareentwurf: Module, Kopplung, Verträge

- One small change, eleven files: why design matters
- Coupling and cohesion
- Modules and information hiding
- Separation of concerns
- The law of Demeter: talk only to neighbors
- Command-query separation: ask or command
- Design by contract: preconditions and invariants
- State machines
- Where to cut Aimee

### SOLID: five principles and their price

`solid`, German: SOLID: fünf Prinzipien und ihr Preis

- Five letters: where SOLID comes from
- S: single responsibility
- O: open for extension, closed for change
- L: Liskov substitution
- I: interface segregation
- D: dependency inversion
- Four ways to polymorphism
- Composition over inheritance
- When a principle does harm

### Design patterns: solutions with names

`design-patterns`, German: Entwurfsmuster: Lösungen mit Namen

- Solved before: what a pattern is, and what it is not
- Creating: factory and dependency injection
- Connecting: adapter, facade, decorator, proxy, composite
- Acting: strategy, observer, iterator, visitor, command
- Patterns the language swallowed
- Anti-patterns: the pattern nobody needed

### Software architecture: arranging the whole

`architecture`, German: Softwarearchitektur: das Ganze ordnen

- Expensive to change: what architecture is
- Hidden requirements: what nobody writes down
- Client and server
- Layers
- Ports and adapters (hexagonal architecture)
- Privacy by design: answers instead of data
- Monolith and microservices
- Event-driven architecture
- Domain-driven design: speak the language of the subject
- Record the decision

### Distributed systems: when a part is missing

`distributed-systems`, German: Verteilte Systeme: wenn ein Teil fehlt

- Two laptops, one note: why the network changes everything
- Partial failure
- Replication: copies that disagree
- The CAP theorem, and what it does not say
- Eventual consistency
- Retries and idempotence: repeat without harm
- Caches and stale data
- Message queues
- Logical clocks: no common time
- When one machine is enough

### Reasoning about programs: why it is right

`reasoning`, German: Über Programme nachdenken: warum es stimmt

- The coat that is not there: what four good tests say
- Before and after: what a program promises
- Backwards through an assignment
- What is true in every round: the loop invariant
- The proof on paper: a binary search
- Why does it end?
- The same for sorting
- Let the program watch the proof
- What a proof on paper does not say

### Model checking: try every order

`model-checking`, German: Model Checking: jede Reihenfolge ausprobieren

- A thousand green tests, one lost note
- States and steps
- Try every order: a checker in thirty lines
- Nothing bad, and something good in the end
- TLA+: a language for designs
- A lock: the cook, the waiter, and one door
- The price: when the states explode
- What Amazon found, and what a model does not say

### Debugging: finding faults

`debugging`, German: Debugging: Fehler finden

- It cannot be: begin with what you know
- Make it happen again
- Guess, test, write down
- Halve the search
- Debugger, breakpoints and stack traces
- Logging
- Fuzzing: feed it nonsense
- Ask the AI, but check
- A regression test for every fault

### Libraries, legacy code and open source

`other-peoples-code`, German: Bibliotheken, Altsysteme und Open Source

- Forty thousand lines you did not write: read with a question
- Choose a library
- Package managers of the three languages
- Versions, updates and the supply chain
- Licenses
- Legacy code: change it safely
- Publish your own code as open source

### Security: programs that withstand attacks

`secure-programs`, German: Sicherheit: Programme, die Angriffe aushalten

- Somebody else's note: a first hole
- Threat model: four questions to your program
- Trust boundaries
- Access control: who may do what
- Storing passwords
- Encryption: keep it unreadable
- Digital signatures and certificates: who sent this?
- Keeping secrets out of the code
- Reporting and fixing holes

### Proofs a machine checks

`machine-proofs`, German: Beweise, die eine Maschine prüft

- Proved, and still wrong
- Dafny: a language that asks for reasons
- The search again, and now a machine reads along
- How a machine finds a proof
- The sentence that was missing
- What has been proved, and what has not
- Lean: proofs like programs
- An AI writes the proof, the machine checks it

### Writing software in a team: stable and maintainable programs

`teams`, German: Software im Team schreiben: stabile und wartbare Programme

- Do not change! When one person knows
- Stable and maintainable: what the words mean
- The bus factor: who knows what?
- Agreements: decide once, then let a machine check
- Small changes, merged often
- Change what others use
- Code review in a team
- Ownership, pairs and new people
- What makes a program stable
- What keeps a program maintainable
- An AI in the team

### How we got here: seventy years of programming in one chapter

`history`, German: Wie wir hierher kamen: siebzig Jahre Programmieren in einem Kapitel

- The end of programming, once again
- 1945: a program is a pile of cables
- 1957: the machine shall write the numbers itself
- 1961: waiting is worse than calculating
- 1968: the software crisis
- 1979: a computer of one's own
- 1983 to 2015: sharing and renting
- 2022: the scarce thing is no longer the text
- Five questions for the next revolution

## Part III: Turning ideas into software fast

*Teil III: Ideen schnell umsetzen*

### From the idea to the first version

`scoping`, German: Von der Idee zur ersten Fassung

- The idea that never got finished: why small wins
- For whom, and what for? Requirements
- The first useful version: a thin slice through everything
- What you leave out on purpose
- Build or take
- Let the AI argue against you
- How you know it worked

### How a language model works

`understanding-ai`, German: Wie ein Sprachmodell arbeitet

- The next word: what a model predicts
- Machine learning in brief
- Build a tiny language model
- Tokens, probability and temperature
- Training and fine-tuning
- The context window
- Why models make things up
- Bias, and who is responsible
- In the cloud or on your desk
- Cost, data and copyright

### Semantic search: searching by meaning

`semantic-search`, German: Semantische Suche: Suchen nach Bedeutung

- The place with the terrace: when words are not enough
- Embeddings: text as a row of numbers
- Similarity: near means alike
- Cut documents into pieces
- Vector index: find neighbors quickly
- Hybrid search: words and meaning together
- Precision and recall: measure how good it is
- Personal data, and deleting for real: note, index, embeddings

### Retrieval (RAG): answers with sources

`answers-with-sources`, German: Retrieval (RAG): Antworten mit Quellen

- Who says so? Why an answer needs a source
- Call a model from your program
- System prompt and structured output
- Retrieval: hand it the right pieces
- Retrieval or fine-tuning?
- Name the source, and allow "I don't know"
- Prompt injection: planted instructions
- Measure the answers
- When the service is down or gets expensive

### AI agents that work on their own

`ai-agents`, German: KI-Agenten, die selbst arbeiten

- Done while you were at lunch: from chat to agent
- The agent loop: model, tools, result
- Write instructions it can follow
- Tools and permissions
- Sandbox: a fenced playground
- MCP: Aimee as a tool for other assistants
- Several agents at once
- Accept or refuse the result

### Containers: it runs the same everywhere

`containers`, German: Container: läuft überall gleich

- It worked yesterday: why the environment matters
- What a container is, and what it is not
- Write the Containerfile
- Image layers and size
- Volumes: data lives outside
- Registries: share an image
- Several containers together

### Understanding the cloud

`cloud`, German: Die Cloud verstehen

- Somebody else's computer: what the cloud is
- Servers, managed services, serverless
- Run Aimee in public
- Reach it without making it public
- A managed database
- Accounts and permissions: who may do what
- Scaling
- Estimate the bill, set a limit
- Regions: where the data lies
- Vendor lock-in: moving out again

### Continuous delivery: from commit to user

`delivery`, German: Kontinuierliche Auslieferung: vom Commit zum Benutzer

- Friday, 5 p.m.: why delivery by hand goes wrong
- Continuous integration: every change is tested
- The pipeline
- Infrastructure as code
- Feature flags: deliver step by step
- Rollback: the way back
- When the database changes too

### Operations: running and watching

`operations`, German: Betrieb: laufen lassen und beobachten

- Nobody told me: how you learn about an outage
- Logs, metrics and traces
- Alerts worth waking up for
- Backup, and the restore that proves it
- Personal data in backups and logs: a plan for deleting
- Watch the cost and the answers
- Postmortem: learn from an outage
- Famous failures, and what they have in common

### One idea, one weekend

`one-weekend`, German: Eine Idee, ein Wochenende

- Friday evening: cut the idea down
- Saturday morning: design
- Saturday: build with agents
- Sunday morning: check and deliver
- Sunday afternoon: show it to somebody
- What you decided yourself
- Your language of the year

## Glossary

### Glossary

`glossary`, German: Glossar

- Terms from A to Z
- Self-test: pairs that are easy to confuse
- Where to go from here
