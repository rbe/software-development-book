# SOLID: five principles and their price

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can explain each of the five principles, recognize a violation and say when the repair is not worth it.
- **Prerequisites:** chapters @types, @styles and @design. You need Go, Python, Rust and `make`.
- **Why it matters:** Alone: five questions replace the colleague who frowns during the review. With AI: they say exactly what is wrong with a generated design, and reveal an overdone one.
- **Languages:** Go leads, which has no inheritance. Python shows inheritance and its trap, Rust the two kinds of polymorphism side by side.
- **Aimee:** before: the state of @design, one package `store` with SQLite. After: `store` holds only `Reader`, `Writer` and their words, `store/sqlite` and `store/memory` pass the contract test in `store/storetest`, and `web` sees only what it needs. Same answers.
- **Security Book:** `hardening-servers`: least privilege; a narrow interface is the same idea in code. In the section on interface segregation.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. Part D with one real answer of `claude-haiku-5-5`, 31 December 2026. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
A page that prints a waiting list has the whole list object in its hands and empties it with `Flush()`. The summary returns to it.

## Outline and content
- Five letters: where SOLID comes from
  The scene. The five questions in a table. Martin, Feathers, and what is older. Before the new state: what `search` needs, measured with `go list -deps`. The doubt about `web` comes from the end of @design. How to get the new state.
  - Before you take over the new state
  - Write the heart of a second store
  `Matches` in `store/memory`, 20 minutes, before the rest is copied. `parts/your_turn.patch` empties the function, the contract test judges.
  - Copy the rest
  "What changed" with the files to read first.
- S: single responsibility
  `read` in `parts/jobs` makes a date pretty and breaks the search. People as reasons. In Aimee: `follower` comes out of `run`. Price: jumps while reading.
- O: open for extension, closed for change
  A `switch` over kinds of files against a map of functions. Meyer. In Aimee: `search` did not change for a second store; the `switch` in `importer.Import` stays. Price: you must know the direction of growth.
- L: Liskov substitution
  A frozen store that pretends to be a normal one. Liskov 1987, the square. The contract as a test for both stores. The gap that the second store revealed in the first. Price and limit of tests.
  - A contract that can be run
- I: interface segregation
  The page that could delete, before and now. Least privilege. The views of one object. Price: names.
- D: dependency inversion
  An interface whose words were in the wrong package. 141 and 66 packages. Who puts the parts together. Price: the longest of the five.
- Four ways to polymorphism
  Inheritance, interface, trait, gap for a type. Subtype and parametric polymorphism in Rust, and in Aimee. A trait is subtype-like only behind `dyn`, otherwise a bound. Ad hoc polymorphism, with overloading, in two sentences.
- Composition over inheritance
  A dictionary with a log: `update` goes around the method. The same as a part. Embedding in Go.
- When a principle does harm
  Dan North. The overdone kind. The bill for our own rebuilding. Three questions.
- Exercise: match, repair, let it be

## Figures
- `solid-storage.svg`: `search`, the interfaces and the two stores behind them, before and now. Caption: "The green arrows point up. On the left, everything the search relies on ends at the driver. On the right, the search ends at an agreement, and the driver hangs on one of two stores."

## Exercise
- Part A: match (15 minutes)
- Part B: repair two (30 minutes)
- Part C: let one be (10 minutes)
- Part D: break the contract (15 minutes). The hints print a real answer, whole in `parts/from-ai/`.

## Take care
- Each principle needs its sentence, an example, a violation in Aimee and its price.
- The paper of 2000 has four of the five principles. Single responsibility is missing there.
- The origin of the word SOLID rests on what Martin says in a conversation: "I think it was 2004".
- Meyer's book was not opened. What it says comes from Martin, so the text says nothing about Meyer and inheritance.
- After a change of `store/memory/memory.go`, make `parts/your_turn.patch` again.
- The counts of lines and packages belong to the code of this chapter. Count again after a change.
- The line numbers of `storetest.go` stand in the text.

## New terms
SOLID principles (SOLID-Prinzipien), single responsibility principle (Eine Zuständigkeit), open-closed principle (Offen-geschlossen-Prinzip), Liskov substitution principle (Liskovsches Substitutionsprinzip), interface segregation principle (Trennung der Schnittstellen), dependency inversion principle (Umkehr der Abhängigkeit), subtype polymorphism (Subtyp-Polymorphie), parametric polymorphism (Parametrische Polymorphie), ad hoc polymorphism (Ad-hoc-Polymorphie), composition (Komposition)

## Sources
- Robert C. Martin: "Design Principles and Design Patterns", 2000, <https://eli.sdsu.edu/courses/fall19/cs635/Principles_and_Patterns.pdf>
- InfoQ: "Uncle Bob on SOLID, DDD", a conversation with Robert C. Martin, <https://www.infoq.com/podcasts/uncle-bob-solid-ddd>
- Robert C. Martin: "The Single Responsibility Principle", 8 May 2014, <https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html>
- Robert C. Martin: "The Open-Closed Principle", The C++ Report, 1996, <https://www.cs.utexas.edu/~downing/papers/OCP-1996.pdf>
- Barbara Liskov: "Data Abstraction and Hierarchy", OOPSLA '87, Addendum to the Proceedings, October 1987, <https://john.cs.olemiss.edu/~hcc/csci555/notes/localcopy/Liskov_Data_Abstraction_and_Hierarchy_1987.pdf>
- Robert C. Martin: "The Liskov Substitution Principle", The C++ Report, 1996, <https://cs.utexas.edu/~downing/papers/LSP-1996.pdf>
- Robert C. Martin: "The Interface Segregation Principle", The C++ Report, 1996, <https://cs.utexas.edu/~downing/papers/ISP-1996.pdf>
- Go Wiki, "Go Code Review Comments", section "Interfaces", <https://go.dev/wiki/CodeReviewComments#interfaces>
- Daniel Terhorst-North (Dan North): "Why Every Element of SOLID is Wrong", slides of a talk at PubConf London 2016, <https://speakerdeck.com/tastapod/why-every-element-of-solid-is-wrong>
- Luca Cardelli and Peter Wegner: "On Understanding Types, Data Abstraction, and Polymorphism", Computing Surveys 17 (4), December 1985, <https://classes.cs.uchicago.edu/archive/2012/spring/22300-1/papers/Cardelli-Wegner.pdf>
- Bill Venners: "Design Principles from Design Patterns", a conversation with Erich Gamma, 6 June 2005, <https://www.artima.com/articles/design-principles-from-design-patterns>
- Go, "Frequently Asked Questions", "Why is there no type inheritance?", <https://go.dev/doc/faq#inheritance>
