# Design patterns: solutions with names

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can recognize and name common design patterns in code and decide whether one helps here or only gets in the way.
- **Prerequisites:** chapters @styles, @query-language, @design and @solid. You need Go, Python, Rust and `make`.
- **Why it matters:** Alone: a name is an address under which the experience of others can be found. With AI: one word replaces a paragraph in the request, and the reader recognizes a pattern nobody needs.
- **Languages:** Go leads, because Aimee's service is in Go. Python shows a caching proxy, `@` and an overdone design. Rust shows that `match` over an enum makes the visitor unnecessary.
- **Aimee:** before: the state of @solid without `parts/`. After: a map of formats in `importer`, a clock from outside in both stores, `search.Way` with `Best`, `Newest` and `Measured`, `query.Visitor`, and deletion with undo in `web`, with `store.Remover`. Searches without `by` answer as before.
- **Security Book:** `web-proxy`: the proxy, built large. In the section on the proxy.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. Not macOS, Windows, or part D with an AI. The pages were tested by programs.

## Opening scene
Two volunteers write the program of a small toy museum. Oda describes a wrapper around the part that lends toys in a long message. Femi answers with one word: "decorator". Femi returns with a label printer made of three patterns, and in the summary.

## Outline and content
- Solved before: what a pattern is, and what it is not
  The scene. Alexander, Beck and Cunningham, the four authors, Alexander's doubt. A table of all twelve: who need not know what, and whether it is new in Aimee.
  - Twelve patterns, and what each one hides
- Creating: factory and dependency injection
  Each pattern: problem, name, code, price or "when not".
  - Factory: who chooses?
  - Dependency injection: bring your own clock
- Connecting: adapter, facade, decorator, proxy, composite
  Decorator and proxy have the same shape and another intention. The cache gives an old answer.
  - Adapter: make it fit
  - Facade: one door for many rooms
  - Decorator: around it, and nobody notices
  - Proxy: the stand-in who decides
  - Composite: a whole made of the same parts
- Acting: strategy, observer, iterator, visitor, command
  Strategy with the figure. The visitor makes the compiler name what is missing. The command brings a deleted note back.
  - Strategy: the same question, another way
  - Observer: tell me when something happens
  - Iterator: one at a time, please
  - Visitor: a new question for an old tree
  - Command: do it, and be able to undo it
- Patterns the language swallowed
  Norvig, a table for Python, Go and Rust, `match` in Rust, the misleading name of Python's `@`.
- Anti-patterns: the pattern nobody needed
  The label printer, the singleton, four questions, the bill for our own rebuilding.
  - Four questions before you build one
- Exercise: find three, remove one

## Figures
- `strategy.svg`: `search.Way` with two ways to search and a third, dashed. Caption: "Nobody above the white box knows how many boxes there are below it. The dashed way does not exist yet. The pages will need one more entry in their choice for it."

## Exercise
- Part A: name them (15 minutes)
- Part B: remove one (25 minutes)
- Part C: decide (10 minutes)
- Part D: a pattern on request (15 minutes)

## Take care
- The query never goes into the log.
- `Put` must not bring back a note from the network: it would become a note with a file and disappear at the next start.
- The books of Alexander and of the four authors were not opened. What the text says comes from the sources named.
- Norvig speaks of 16 of 23 patterns "for at least some uses", in Lisp or Dylan compared with C++.
- The lines in the bill: `web`, `store`, `search`, `api`, `importer`, `query`, `cmd` without tests and `storetest`. Count again after a change.
- @other-peoples-code was written on the state with the `switch`. Its PDF importer becomes one line in `formats`.

## New terms
design pattern (Entwurfsmuster), factory (Fabrik), adapter, facade (Fassade), decorator (Dekorierer), proxy (Stellvertreter), composite (Kompositum), strategy (Strategie), observer (Beobachter), iterator, visitor (Besucher), command (Kommando), dependency injection (Abhängigkeitsinjektion), anti-pattern (Antimuster)

## Sources
- Wikipedia, "A Pattern Language", on the book by Christopher Alexander, Sara Ishikawa and Murray Silverstein, 1977, <https://en.wikipedia.org/wiki/A_Pattern_Language>
- Kent Beck and Ward Cunningham: "Using Pattern Languages for Object-Oriented Programs", Technical Report CR-87-43, 17 September 1987, <https://c2.com/doc/oopsla87.html>
- Wikipedia, "Design Patterns", with the list of the 23 patterns in the book by Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides, Addison-Wesley, October 1994, <https://en.wikipedia.org/wiki/Design_Patterns>
- Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides: "Design Patterns: Abstraction and Reuse of Object-Oriented Design", ECOOP '93, abstract, <https://link.springer.com/content/pdf/10.1007%2F3-540-47910-4_21.pdf>
- Christopher Alexander: "The Origins of Pattern Theory, the Future of the Theory, and the Generation of a Living World", talk at OOPSLA, San Jose, October 1996, <https://www.patternlanguage.com/archive/ieee.html>
- Martin Fowler: "Inversion of Control Containers and the Dependency Injection pattern", January 2004, <https://martinfowler.com/articles/injection.html>
- Python, "functools", section on `cache`, <https://docs.python.org/3/library/functools.html#functools.cache>
- Go, "Go 1.23 Release Notes", section "Changes to the language", <https://go.dev/doc/go1.23>, and the package `iter`, <https://pkg.go.dev/iter>
- Peter Norvig: "Design Patterns in Dynamic Programming", slides, Object World, 5 May 1996, <https://www.norvig.com/design-patterns/>, read in the copy at <https://slidetodoc.com/design-patterns-in-dynamic-programming-peter-norvig-chief/>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "The match Control Flow Construct", section "Matches Are Exhaustive", <https://doc.rust-lang.org/book/ch06-02-match.html>
- Kevin D. Smith, Jim J. Jewett, Skip Montanaro, Anthony Baxter: PEP 318, "Decorators for Functions and Methods", section "On the name 'Decorator'", <https://peps.python.org/pep-0318/>
- Larry O'Brien: "Design Patterns 15 Years Later", an interview with Erich Gamma, Richard Helm and Ralph Johnson, 22 October 2009, <https://www.informit.com/articles/article.aspx?p=1404056>
- Martin Fowler: "AntiPattern", with the definition by Andrew Koenig from the Journal of Object-Oriented Programming, March/April 1995, <https://www.martinfowler.com/bliki/AntiPattern.html>
