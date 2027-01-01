# Guest: Haskell, pure and lazy

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can read a short Haskell program and explain what is gained when functions have no side effects.
- **Prerequisites:** chapters @types, @styles, @first-tests, @query-language and @concurrency, and the folder `aimee` with the folder `collection` in it. You install Haskell at the start. Part D of the exercise needs Python and Aimee's `ranking.py`.
- **Why it matters:** Alone: a pure function can be understood, tested and reused by itself. With AI: what has no side effects can only be wrong, and one line of property checks it, whoever wrote it.
- **Languages:** Haskell leads. Rust, Python and Go appear in words and in a table: what they took over, and what can be used there.
- **Aimee:** unchanged. The query tree and a small ranking in Haskell, in a folder of its own beside `aimee`. The rule taken home: `not since:D` is not `before:D`, because a note may have no date.
- **Security Book:** `cryptography`: the hash function, same input and same result. In the section on pure functions.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with GHC 9.10.3, QuickCheck 2.15.0.1 and Python 3.14.4. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
An AI suggests that `not since:2026-06` is the same as `before:2026-06`. Five tests are green. Solveig asks: the same for which notes? The section on property-based tests answers it.

## Outline and content
- Nothing ever changes: programming without assignment
  The scene, installation, `=` as an equation: `numbers = 0 : numbers`. Recursion in place of a loop.
  - Install it
  - An equation is no order
- Pure functions as the rule
  Referential transparency. The hash function. Hughes: two kinds of glue.
- Side effects are visible in the type
  `IO String` against `String`, `do`, the core and the edge drawn by the compiler. The back doors. Two short passages: the most general type of `swap` and `count`, with the type class `Eq`; the chain of `lookup` with `>>=`, and one sentence on `IO`, `do` and lists.
  - What the compiler works out by itself
  - A chain of steps: the monad
- Lazy evaluation: only when needed
  An endless list, `:sprint`, the figure. Why laziness forced purity.
- Pattern matching and currying
  The query tree and `matches`. One input at a time. A small ranking from pure functions, with a fault for the exercise.
  - One input at a time
- Property-based tests: let the machine find the counterexample
  `simplify`, equal on forty notes; QuickCheck finds the note without a date. Shrinking. A generator without missing dates finds nothing.
  - What a hundred green cases say
- The price of purity
  The memory of a lazy sum. What other languages can use, in a table that also covers inference, type classes and steps that may find nothing.
- Exercise: types, endless lists and a ranking with a fault
  See below.

## Figures
- `lazy-evaluation.svg`: the list `squares` at three moments, with computed and open cells. Caption: "Each question computes only the cells that it needs. What is there already is used again."

## Exercise
- Part A: predict five types (15 minutes)
- Part B: endless lists without hanging (10 minutes)
- Part C: a property finds the fault in the ranking (25 minutes)
- Part D: a property for `distance` in Python, without a solution, but with a line on how to know that it is right (20 minutes)

## Take care
- It is a guest chapter: seven sections besides the exercise. Type classes and monads get one short passage each, no more.
- Symmetry alone does not notice a fault in `distance` that treats both words alike. The checks say so.
- The faulty `simplify` and the faulty `rank` have no file name. `test.py` rebuilds them.
- QuickCheck draws at random: numbers and dates in the output differ, the missing date does not.
- A hundred green cases are no proof.
- With `-O`, the lazy sum needs little memory too.

## New terms
referential transparency (Referenzielle Transparenz), lazy evaluation (Bedarfsauswertung), pattern matching (Musterabgleich), currying, type class (Typklasse), monad (Monade), property-based testing (Eigenschaftsbasierter Test)

## Sources
- Haskell 2010 Language Report, "Preface", <https://www.haskell.org/onlinereport/haskell2010/haskellli2.html>
- GHCup, "Installation" and "First steps", <https://www.haskell.org/ghcup/install/>
- John Hughes: "Why Functional Programming Matters", written in 1984, published in The Computer Journal in 1989, <https://www.cse.chalmers.se/~rjmh/Papers/whyfp.html>
- The Rust Reference, chapter "Influences", <https://doc.rust-lang.org/reference/influences.html>
- Paul Hudak, John Hughes, Simon Peyton Jones, Philip Wadler: "A History of Haskell: Being Lazy With Class", 2007, sections 3.1 to 3.3, <https://www.cse.sc.edu/~mgv/csce590f20/haskell/historyOfHaskell2007.pdf>
- Philip Wadler: "Monads for functional programming", <https://plv.mpi-sws.org/plerg/papers/monads-for-fp.pdf>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Processing a Series of Items with Iterators", <https://doc.rust-lang.org/book/ch13-02-iterators.html>
- Koen Claessen, John Hughes: "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs", ICFP 2000, <https://www.cs.tufts.edu/comp/150FP/archive/john-hughes/quick.pdf>
- Hypothesis, README, <https://github.com/HypothesisWorks/hypothesis>
- quickcheck for Rust, README, <https://github.com/BurntSushi/quickcheck>
- Go documentation, "Go Fuzzing", <https://go.dev/doc/security/fuzz/>
