# Table of contents

"Art of Coding" has three parts, from beginner to expert, and a glossary. The chapters are a proposal until they are written. What each one must achieve is in the [book plan](prompts/plan.md).

Each chapter opens with the scene that its first section names. After the sections listed here, every chapter ends with an exercise, a summary with review questions, the new terms and its sources. The book is written in English and then translated into German. The code name of a chapter, such as `memory`, is the name of its folder and the same in both editions. The numbers of the chapters are counted when the book is built.

## Part I: Programming from the ground up

*Teil I: Programmieren von Grund auf*

### Your first program

`first-program`, German: Das erste Programm

- A note that got lost
- Set up your workshop
- Ten lines of Python
- The same in Go and Rust
- What happens between start and output
- Reading error messages
- Three languages, three jobs
- A new language every year

### The building blocks of every language

`building-blocks`, German: Die Bausteine jeder Sprache

- Where is that note?
- Names and values
- Decisions
- Repeating
- Functions: give a task a name
- Where a name is valid
- Check what comes in
- The same blocks in Go and Rust

### AI as your tutor

`ai-as-tutor`, German: Die KI als Lernhilfe

- A very confident wrong answer
- Ask so that you learn something
- Let it explain an error message
- Let it test you
- Check an explanation by experiment
- What you do not paste

### Numbers and text in the machine

`numbers-and-text`, German: Zahlen und Text im Rechner

- Müller, twice
- Bits and bytes
- Whole numbers and their limits
- Why 0.1 + 0.2 is not 0.3
- Text is numbers too: Unicode and UTF-8
- Characters that look alike
- Dates and time zones

### Files, and what can go wrong

`files-and-errors`, German: Dateien, und was schiefgehen kann

- Half a file
- Paths and folders
- Reading and writing
- Exceptions in Python
- Errors as values in Go
- Result in Rust
- Handle it or pass it on
- Replace a file safely

### Where the data lives

`memory`, German: Wo die Daten liegen

- The word that was too long
- Addresses
- Stack and heap
- Value and reference
- Three ways to break memory in C
- Ownership: Rust's answer
- Borrowing and lifetimes
- Garbage collection: Python and Go
- Three strategies, three prices

### Putting data in order

`data-structures`, German: Daten ordnen

- Ten thousand notes
- Lists and arrays
- Stack and queue
- Hash tables
- Trees
- Graphs
- Build an index
- What a structure promises: abstract data types

### Types: find mistakes before the program runs

`types`, German: Typen: Fehler finden, bevor das Programm läuft

- A date where a title should be
- What a type is
- Static or dynamic, strong or weak
- Type inference: the compiler works it out
- One of several: sum types
- When a value is missing
- Generics: one function for many types
- Interfaces and traits
- Make wrong states impossible

### Ways to a result, and their price

`algorithms`, German: Rechenwege und ihr Preis

- It was fast yesterday
- Searching and sorting
- Recursion
- How work grows: Big O
- Divide and conquer
- Greedy: take the best now
- Dynamic programming: never compute twice
- When nobody knows a fast way
- Rank the hits

### Styles of programming

`styles`, German: Denkweisen des Programmierens

- One task, four solutions
- Imperative: step by step
- Procedural: steps with names
- Object-oriented: data and behavior together
- Functional: values instead of changes
- State and side effects
- Most languages mix
- Choose a style

### Say what you want

`declarative`, German: Sagen, was man will

- Not how, but what
- A first question in SQL
- Facts and rules in Prolog
- Who finds the way?
- What you give up

### Tests that prove something

`first-tests`, German: Tests, die etwas beweisen

- All green, and still broken
- What a test proves
- Write down the expectation first
- Edge cases
- The counter-check
- Small and large tests
- Stand-ins: test doubles and mocks
- Break it on purpose

### Keeping versions with Git

`versions`, German: Versionen verwalten mit Git

- final_v3_really_final
- What a commit really is
- Branches
- Merging and conflicts
- Undo
- Find the guilty change
- Pull requests and review
- What stays out

## Part II: From program to service

*Teil II: Vom Programm zum Dienst*

### A small language of your own

`query-language`, German: Eine eigene kleine Sprache

- Terrace, but not in winter
- Regular expressions and their limits
- Write down the grammar
- From characters to tokens
- From tokens to a tree
- Evaluate the tree
- Error messages that help
- What every language can do: Turing completeness
- What no program can decide
- Why your language does less, on purpose

### Guest: Lisp, Scheme and Racket

`racket`, German: Zu Gast: Lisp, Scheme und Racket

- A family since 1958
- Parentheses are the tree
- Try it in conversation: the REPL
- Functions that remember: closures
- Code as data
- Macros: extend the language
- What everybody took from Lisp

### From source code to the machine

`source-to-machine`, German: Vom Quelltext zur Maschine

- Works on my machine
- Compiler, interpreter, bytecode, JIT
- Reading machine instructions
- Many files, one program: linking
- Libraries and dependencies
- Build tools
- The same build everywhere

### Faster, but measured

`faster`, German: Schneller, aber gemessen

- The wrong suspect
- Measure first
- Read a profile
- Close is fast: the processor cache
- One language calls another
- What unsafe means
- When to stop

### Guest: Smalltalk, the living system

`smalltalk`, German: Zu Gast: Smalltalk, die lebende Umgebung

- A program that never stops
- Everything is an object, everything is a message
- The virtual machine
- The image: no files, a world
- Change it while it runs
- Test first, in small steps
- Image and Git
- Pharo, Squeak, Cuis
- What stayed behind when files won

### What the operating system does for you

`operating-system`, German: Was das Betriebssystem für dich tut

- Who is allowed to read this?
- Programs and processes
- Asking the kernel: system calls
- Files and rights
- Environment and settings
- Small tools, combined
- A program that stays: services

### Several things at once

`concurrency`, German: Mehreres zugleich

- The entry that vanished
- At once or in turns
- Sharing memory: threads and locks
- Deadlock
- Passing messages: goroutines and channels
- Waiting without blocking: async
- Why Rust refuses the data race
- Limit the work in progress

### Guest: Haskell, pure and lazy

`haskell`, German: Zu Gast: Haskell, rein und faul

- Nothing ever changes
- Pure by rule
- The type tells you about effects
- Lazy: only when needed
- Types without writing them
- Type classes and traits
- A monad without mystery
- Let the machine find the counterexample
- The price of purity

### Programs talk to each other

`networking`, German: Programme reden miteinander

- A question goes on a journey
- Addresses, ports and names
- TCP in brief
- HTTP by hand
- TLS: who is listening?
- JSON and other formats
- Design an interface
- Change it without breaking others
- When nobody answers

### Data that stays

`databases`, German: Daten, die bleiben

- Why not simply a file?
- Tables and keys
- Asking with SQL
- Every fact once: normalization
- All or nothing: transactions
- Never paste values into a command
- From your language to SQL
- Change the schema later
- When a table does not fit

### A web application from front to back

`web-application`, German: Eine Webanwendung von vorn bis hinten

- Two programs, one page
- HTML, CSS and JavaScript
- What the server does
- Forms, and why you never trust them
- Logging in and staying in
- Foreign code in your page
- Usable without a mouse

### Clean Code: readable for the next person

`clean-code`, German: Clean Code: lesbar für den Nächsten

- Who wrote this?
- Names that say it
- One function, one task
- Comments that say why
- DRY, KISS, YAGNI
- The other side: Ousterhout's objections
- Refactoring in small steps
- Documentation somebody reads
- Readable for an AI too

### Coding with AI

`coding-with-ai`, German: Mit KI programmieren

- Forty lines in four seconds
- Say exactly what you want
- Tests as a contract
- Small steps, small commits
- Review what you did not write
- What the compiler already rejects
- When you write it yourself

### Design: clean cuts

`design`, German: Entwurf: sauber trennen

- One small change, eleven files
- Coupling and cohesion
- Hide what may change
- Talk only to neighbors: the Law of Demeter
- Ask or command, not both
- Contracts between parts
- State machines
- Where to cut Mnemo

### SOLID: five principles and their price

`solid`, German: SOLID: fünf Prinzipien und ihr Preis

- Five letters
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

- Solved before
- What a pattern is, and what it is not
- Creating: factory and dependency injection
- Connecting: adapter, facade, decorator, proxy, composite
- Acting: strategy, observer, iterator, visitor, command
- Patterns the language swallowed
- The pattern nobody needed

### Architecture: arranging the whole

`architecture`, German: Architektur: das Ganze ordnen

- Expensive to change
- What nobody writes down: hidden requirements
- Client and server
- Layers
- Ports and adapters
- One service or many
- Events
- Speak the language of the subject: domain-driven design
- Record the decision

### Distributed systems: when a part is missing

`distributed-systems`, German: Verteilte Systeme: wenn ein Teil fehlt

- Two laptops, one note
- Why the network changes everything
- Copies that disagree
- The CAP theorem, and what it does not say
- Eventual consistency
- Repeat without harm
- Caches and stale data
- Message queues
- No common clock
- When one machine is enough

### Finding faults

`debugging`, German: Fehler finden

- It cannot be
- Make it happen again
- Guess, test, write down
- Halve the search
- Look inside: debugger and logs
- Feed it nonsense: fuzzing
- Ask the AI, but check
- A test for every fault

### Other people's code, and old code

`other-peoples-code`, German: Fremder und alter Code

- Forty thousand lines you did not write
- Read with a question
- Choose a library
- Versions and updates
- Licenses
- Change old code safely
- Publish your own code

### Programs that withstand attacks

`secure-programs`, German: Programme, die Angriffe aushalten

- Somebody else's note
- Four questions to your program
- Where trust ends
- Who may do what
- Storing passwords
- Keeping secrets out of the code
- Reporting and fixing holes

## Part III: Turning ideas into software fast

*Teil III: Ideen schnell umsetzen*

### From the idea to the first cut

`scoping`, German: Von der Idee zum ersten Schnitt

- The idea that never got finished
- For whom, and what for?
- A thin slice through everything
- What you leave out on purpose
- Build or take
- Let the AI argue against you
- How you know it worked

### What a language model does

`understanding-ai`, German: Was ein Sprachmodell tut

- The next word
- Build a tiny model
- Tokens and probability
- Training and fine-tuning
- The context window
- Why models make things up
- Bias, and who is responsible
- In the cloud or on your desk
- Cost, data and copyright

### Searching by meaning

`semantic-search`, German: Suchen nach Bedeutung

- The place with the terrace
- Text as a row of numbers
- Near means similar
- Cut documents into pieces
- Words and meaning together
- Measure how good it is

### Answers with sources

`answers-with-sources`, German: Antworten mit Quellen

- Who says so?
- Call a model from your program
- Hand it the right pieces: retrieval
- Look it up or train it in
- Name the source
- Allow "I don't know"
- Planted instructions
- Measure the answers
- When the service is down or gets expensive

### Agents that work on their own

`ai-agents`, German: Agenten, die selbst arbeiten

- Done while you were at lunch
- From chat to agent
- Write instructions it can follow
- Tools and rights
- A fenced playground
- Mnemo as a tool: MCP
- Several at once
- Accept or refuse

### Containers: it runs the same everywhere

`containers`, German: Container: läuft überall gleich

- It worked yesterday
- What a container is, and what it is not
- Write the Containerfile
- Layers and size
- Data lives outside
- Several containers together

### Understanding the cloud

`cloud`, German: Die Cloud verstehen

- Somebody else's computer
- What you can rent
- From server to function
- A managed database
- Who may do what
- Estimate the bill, set a limit
- Where the data lies
- Moving out again

### Delivering automatically

`delivery`, German: Automatisch ausliefern

- Friday, 5 p.m.
- Every change is tested
- The pipeline
- Infrastructure as code
- Deliver step by step
- The way back
- When the database changes too

### Running and watching

`operations`, German: Betreiben und beobachten

- Nobody told me
- Logs, metrics and traces
- Alarms worth waking up for
- Backup, and the restore that proves it
- Watch the cost and the answers
- Learn from an outage

### One idea, one weekend

`one-weekend`, German: Eine Idee, ein Wochenende

- Friday evening: cut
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
