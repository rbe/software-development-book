# Software design: modules, coupling, contracts

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can divide a program so that a foreseeable change touches only one part, and justify the cut in technical terms.
- **Prerequisites:** chapters @types, @styles, @login and @clean-code, and the package `importer` from chapter @coding-with-ai. You need Go, Python, Rust and `make`.
- **Why it matters:** Alone: you can change one part without having the rest in your head. With AI: borders decide how much it reads and how much you check.
- **Languages:** Go leads. Python and Rust show who enforces a border, Rust also the states as a sum type.
- **Aimee:** before: two lines, the service of @login and the importers of @coding-with-ai. After: one base for all later chapters, with the new packages `document` and `search`, the same answers, and imports that lead only downwards.
- **Security Book:** `owasp`: A06, insecure design. In the section on contracts: a kept contract does not make a sensible agreement.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. Part D with one real answer of `claude-haiku-5-5`, 31 December 2026. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Tove's open-air cinema raises the price from 8 to 8.50 euros. Eleven files know that a price is a whole number, the twelfth shows up when it rains. The summary returns to it.

## Outline and content
- One small change, eleven files: why design matters
  The scene. A fourth field in `Note`, the question left by @coding-with-ai: what the compiler reports. How to get the new state.
  - Count for yourself
  - Write one rule yourself
  `document.CleanTitle`, 15 minutes, before the rest is copied: the rule for titles had two homes, `api` and `web`. The test is `document/document_test.go`.
  - The new state
  Commit, branch, copy, look. "What changed" with the files to read first.
- Coupling and cohesion
  Strengths of coupling, from the inside to a common form. The rule with two homes: file names of 50 and of 60 characters. The drawer `utils`.
- Modules and information hiding
  Parnas: decisions that are likely to change. Abstraction. A price in Python and Rust. Who enforces a border.
- Separation of concerns
  Dijkstra. `store.Search` answered three questions, now `search.Find` and `store.Matches`. Tests without a database. The price of a border.
- The law of Demeter: talk only to neighbors
  A page that reaches through the store into the database. Origin, and the objection.
- Command-query separation: ask or command
  A check that loses notes. Meyer. Two justified exceptions in Aimee.
- Design by contract: preconditions and invariants
  `store.Put` as a contract. Who is to blame. Mistakes of strangers against mistakes of the program. Insecure design.
  - Written down or enforced?
- State machines
  The five states, the map of steps, twenty cases. Rust's `enum`.
  - In Rust, the compiler keeps the list
- Where to cut Aimee
  The method in four steps, a table of changes before and after, the arrows. What was left out on purpose.
  - What we did not do
- Exercise: predict, change, count

## Figures
- `states.svg`: the states of a document and the steps between them. Caption: "What matters most is what is missing: no arrow from "new" to "searchable", and none that leads out of "failed"."
- `borders.svg`: the packages and who uses whom, with the arrow that has gone. Caption: "All arrows lead down. The red one led up: the database knew the JSON."

## Exercise
- Part A: predict (15 minutes)
- Part B: build it in (30 minutes)
- Part C: a forbidden step (15 minutes)
- Part D: the narrow view (15 minutes). The hints print a real answer, whole in `parts/from-ai/`; `test.py` puts it in.

## Take care
- The first experiment needs the importer of @coding-with-ai, before the reader takes over the new state. There, `csv.go` and `ics.go` write their notes without field names.
- The answers of Aimee must stay the same as in @login. This was compared once for all words with four or more letters in the collection.
- A panic in a worker of `aimeed` ends the service, one in a web request only the request.
- Meyer speaks against testing a precondition again in the body. Do not claim Meyer's support for the check in `store.write`.
- The law of Demeter is not about the number of dots.
- The two names in the section on coupling come from the old states of both chapters.

## New terms
module (Modul), abstraction (Abstraktion), information hiding (Geheimnisprinzip), coupling (Kopplung), cohesion (Kohäsion), separation of concerns (Trennung der Belange), law of Demeter (Gesetz von Demeter), command-query separation (Trennung von Frage und Befehl), design by contract (Entwurf durch Vertrag), precondition (Vorbedingung), postcondition (Nachbedingung), invariant (Invariante), state machine (Zustandsautomat)

## Sources
- Edward Yourdon and Larry L. Constantine: "Structured Design", 1979, definitions of coupling and cohesion, quoted by Tom Verhoeff, <https://wstomv.win.tue.nl/quotes/structured-design.html>
- IEEE Computer Society, "Computer Pioneers": "Larry L. Constantine", <https://history.computer.org/pioneers/pdfs/C/Constantine.pdf>
- David L. Parnas: "On the Criteria To Be Used in Decomposing Systems into Modules", Communications of the ACM 15 (12), December 1972, <https://www.laputan.org/pub/papers/p1053-parnas.pdf>
- Python, PEP 8, "Style Guide for Python Code", section "Descriptive: Naming Styles", <https://peps.python.org/pep-0008/>
- The Go Programming Language Specification, "Exported identifiers", <https://go.dev/ref/spec#Exported_identifiers>
- The Rust Reference, "Visibility and privacy", <https://doc.rust-lang.org/reference/visibility-and-privacy.html>
- Edsger W. Dijkstra: "On the role of scientific thought" (EWD447), 30 August 1974, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD447.html>
- Karl Lieberherr, Ian Holland and Arthur Riel: "Object-Oriented Programming: An Objective Sense of Style", OOPSLA '88, September 1988, <https://www2.ccs.neu.edu/research/demeter/papers/law-of-demeter/oopsla88-law-of-demeter.pdf>
- The Python Language Reference, "The assert statement", <https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement>
- Bertrand Meyer: "Principles of Library Design: The Eiffel Experience", slides, 2003, <https://conferences.mpi-inf.mpg.de/adfocs-03/Slides/Meyer_1.pdf>
- Martin Fowler: "CommandQuerySeparation", 5 December 2005, <https://martinfowler.com/bliki/CommandQuerySeparation.html>
- Bertrand Meyer: "Applying 'Design by Contract'", Computer (IEEE), October 1992, <https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf>
- Go, "Frequently Asked Questions", "Why does Go not have assertions?", <https://go.dev/doc/faq#assertions>
- Go, package net/http, type `Handler`, <https://pkg.go.dev/net/http#Handler>
