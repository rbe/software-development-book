# Guest: Lisp, Scheme and Racket

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can read a small Racket program, extend the language with a macro and say what other languages took from Lisp.
- **Prerequisites:** chapters @styles and @query-language, and your folder `aimee` with the folder `collection` in it. You install Racket at the start. Rust and Python are needed for one comparison each.
- **Why it matters:** Alone: the language takes over typing that no function can take over. With AI: code that creates code is an old idea, and its traps are known: look at what it turns into.
- **Languages:** Racket leads. Rust shows the same macro in a language with another syntax. Python shows a syntax tree that looks different from the code, and a feature that only its makers could add. Python and Go have no macros.
- **Aimee:** unchanged. A sketch of the query language in Racket, and the idea of saving a frequent query under a name.
- **Security Book:** `untrusted-input`: who takes text for a command? In the section on code as data: `read` is harmless, `eval` is not.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with Racket 8.18, Rust 1.93.1 and Python 3.14.4. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Five programmers draw their language of the year from a helmet. The reader gets Racket and sees only parentheses. The summary returns to it in December.

## Outline and content
- The Lisp family since 1958
  The scene, the language of the year, a table of relatives with years, the name PLT Scheme until 2010. Install Racket.
  - Install it
- S-expressions: the parentheses are the tree
  First expressions. The tree that `String` printed in chapter @query-language is an S-expression, and `read` turns it into a list. The figure.
- The REPL: try it in conversation
  Read, eval, print, loop. Two mistakes that everybody makes.
- Closures: functions that remember
  Two counters. Scheme 1975, by Sussman and Steele. Tail calls with a real run: ten million steps in Racket, and the same function in Python, which stops with a `RecursionError`.
  - Recursion that does not run out
- Code as data
  Quote, `eval`, a program changed as a list. Homoiconicity, with Python's `ast` as the contrast. McCarthy's `eval`, and Russell who made it run. The query language in Racket, with its limits. `read` against `eval` for foreign text.
  - Aimee's query language, once more
  - Reading is harmless, evaluating is not
- Macros: extend the language
  `show` prints code and value. The first version runs its code twice. `either` decides what is evaluated, and names do not clash. The same in Rust. The price of macros, and the comparison with code from an AI.
  - The trap: code that runs twice
  - What functions cannot do
  - The same idea in another syntax
- What other languages took from Lisp
  A table: idea, in Lisp, today.
- Exercise: give a query a name
  See below.

## Figures
- `code-as-data.svg`: the tree of the query from the chapter before, beside the Racket expression drawn as boxes in boxes, with the same numbers. Caption: "Each pair of parentheses on the right is one node on the left. Whoever writes Racket types the tree directly."

## Exercise
- Part A: write the expansion of `define-query` on paper (10 minutes)
- Part B: write the macro and compare (15 minutes)
- Part C: try it with a function (10 minutes)
- Part D: `and` with any number of parts, without a solution, but with a line on how to know that it is right (20 minutes)

## Take care
- The version in Racket has no good error messages and refuses numbers. It is a sketch, and the text says so.
- The first version of `show` is faulty on purpose and has no file name. `test.py` rebuilds it.
- Sussman and Steele say in 1975 that they do not strive for a minimal language. The rule of few parts stands in the later reports.
- What "homoiconic" covers is disputed.
- A saved query is data. It never goes to `eval`.

## New terms
S-expression (S-Ausdruck), REPL, closure, tail call (Endaufruf), homoiconicity (Homoikonizität), macro (Makro)

## Sources
- John McCarthy: "History of Lisp", 1979, sections "Introduction", "LISP prehistory" and "The implementation of LISP", <https://www-formal.stanford.edu/jmc/history/lisp/lisp.html>
- Gerald Jay Sussman, Guy Lewis Steele Jr.: "SCHEME: An Interpreter for Extended Lambda Calculus", MIT, AI Memo 349, December 1975, <https://research.scheme.org/lambda-papers/lambda-papers-scheme-report.html>
- Common Lisp HyperSpec, section 1.1.2 "History", <https://cs.colostate.edu/meps/HyperSpec/Body/sec_1-1-2.html>
- Matthias Felleisen, Robert Bruce Findler, Matthew Flatt, Shriram Krishnamurthi, Eli Barzilay, Jay McCarthy, Sam Tobin-Hochstadt: "The Racket Manifesto", SNAPL 2015, <https://users.cs.northwestern.edu/~robby/pubs/papers/manifesto.pdf>
- Rich Hickey: "A History of Clojure", abstract, 2020, <https://hopl4.sigplan.org/details/hopl-4-papers/9/A-History-of-Clojure>
- Clojure, "Rationale", <https://clojure.org/rationale>
- Racket, "PLT Scheme is a Racket", <https://www.racket-lang.org/new-name.html>
- Racket, download page of version 8.18, <https://download.racket-lang.org/releases/8.18/>
- "Revised(5) Report on the Algorithmic Language Scheme", section "Introduction", <https://people.csail.mit.edu/jaffer/r5rs/Introduction.html>
- The Go Programming Language Specification, section "Function literals", <https://go.dev/ref/spec>
- "Revised(5) Report on the Algorithmic Language Scheme", section 3.5 "Proper tail recursion", <https://groups.csail.mit.edu/mac/ftpdir/scheme-reports/r5rs-html.old/r5rs_22.html>
- "Don't say 'Homoiconic'", 2018, <https://www.expressionsofchange.org/dont-say-homoiconic/>
- Python documentation, "ast: Abstract syntax trees", <https://docs.python.org/3/library/ast.html>
- John McCarthy: "Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I", Communications of the ACM, April 1960, reprint of 1995, <https://informatik.uni-bremen.de/agbkb/lehre/pi3/folien/McCarthy-60.pdf>
- The Racket Guide, section "Pattern-Based Macros", <https://docs.racket-lang.org/guide/pattern-macros.html>
- The Rust Reference, chapters "Influences" and "Macros By Example", <https://doc.rust-lang.org/reference/influences.html>
