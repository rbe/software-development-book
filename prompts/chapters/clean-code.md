# Clean Code: readable for the next person

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can make a messy program readable in small steps without changing what it does, and say for each rule when to break it.
- **Prerequisites:** chapters @styles and @first-tests, chapter @versions, and your folder `aimee` with its tests and the folder `collection` in it. Go and Rust are needed only for [one section](#the-same-in-go-and-rust).
- **Why it matters:** Alone: in half a year you are the stranger who reads the code. With AI: you are the only human who judges generated code.
- **Languages:** Python leads. Go and Rust show one small function each, because formatter and linter come with the language there.
- **Aimee:** before: the modules and tests from @first-tests. In between, `ranking_messy.py` takes the place of `ranking.py`. The reader works in a copy of the state of @versions, because their own `ranking.py` has had `order` since @query-language. After: the same behavior, docstrings in `ranking.py`, one more test in `test_ranking.py`, `compare.py` and `README.md`.
- **Security Book:** `running-pf`: tidying up on a date, and switching a rule off before deleting it. In the section on YAGNI.
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS. The request to an AI was not sent. The second edition of Clean Code was not read in full. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
The reader curses the author of `ranking.py`, asks Git, and finds their own name. The summary returns to it.

## Outline and content
- Who wrote this? What makes code readable
  A messy ranking.py, green tests, the author is the reader. What readable means. The book and Martin in a few sentences.
  - What "human readable code" means
    Weak sense: words in an editor. Strong sense: written for people. The two-minute check with another person.
- Names that say it
  A table of names from the mess, the same lines with good names, questions that help, when a short name is right.
  - One of the two hard things
    Karlton's saying, what is known of its origin, why naming is hard, a name as a copy that gets old, Bambrick's extension.
- Functions with one task
  correct with the edit distance inside, then with similar and distance taken out. One thing, guard.
- Comments that say why
  Judge the comments of the mess: echo, lie, dead code. One comment that earns its place.
- DRY, KISS, YAGNI
  DRY is about knowledge: two equal lines that must stay apart. KISS from engineering. YAGNI with its limit. Security Book: tidying up.
  - DRY: don't repeat yourself
  - KISS: keep it simple, stupid
  - YAGNI: you aren't gonna need it
- Code smells and technical debt
  A table of smells in the mess. Cunningham, Fowler on interest, the boy scout rule.
- Refactoring in small steps
  compare.py as a second proof, four steps with tests, and a step that the tests do not notice.
  - A stronger check
  - The steps
  - The step that goes wrong
- The other side: Ousterhout's objections
  The same search chopped too far, deep and shallow, entangled, comments. What both said, and a table that says when to break each rule.
  - What the two said to each other
- Formatters and linters
  black and flake8 on the mess: what they find and what they miss. gofmt, go vet, rustfmt, clippy on the same small function.
  - The same in Go and Rust
- Documentation somebody reads
  Who asks what. Docstring, doctest with counter-check, README.md.
- Readable for an AI too
  A study with its limits. A request for a refactoring that can be checked.
- Exercise: one function, two schools

## Figures
- `deep-and-shallow.svg`: what the caller must know and what the function does for it, for `distance` and `score_word`. Caption: "Yellow is what you must know, blue is what you get for it."

## Exercise
- Part A: understand it (10 minutes)
- Part B: after "Clean Code" (20 minutes)
- Part C: after Ousterhout (20 minutes)
- Part D: let somebody else judge (10 minutes)

## Take care
- Quote Martin and Ousterhout only from their public discussion. The second edition has it as an appendix.
- All versions of `ranking.py` give the same 5150 answers. Without the name in `best_first`, the number of differences changes with every start.
- `-hit.score` and `<= 1]` must occur exactly once in `ranking.py`, because `faults.py` of @first-tests looks for them.
- black runs only on the files of this chapter. It would change the layout of `aimee.py`.
- The study on AI was written by a maker of code quality tools: say so, and give the pass rate too.

## New terms
Clean Code, meaningful name (Sprechender Name), code smell (Codegeruch), DRY principle (DRY-Prinzip), KISS principle (KISS-Prinzip), YAGNI principle (YAGNI-Prinzip), documentation (Dokumentation), boy scout rule (Pfadfinderregel), refactoring, technical debt (Technische Schuld), formatter (Formatierer), linter

## Sources
- Harold Abelson, Gerald Jay Sussman, Julie Sussman: "Structure and Interpretation of Computer Programs", 1985, preface, quoted by the MIT Libraries, <https://libraries.mit.edu/150books/2011/05/11/1985/>
- Martin Fowler: "Refactoring: Doing Design", in: Distributed Computing, September 1998, <https://www.martinfowler.com/distributedComputing/refactoring.pdf>
- John Ousterhout, Robert C. Martin: "A Philosophy of Software Design vs Clean Code", discussion from September 2024 to February 2025, <https://github.com/johnousterhout/aposd-vs-clean-code>
- Pearson: "Clean Code: A Handbook of Agile Software Craftsmanship, 2nd Edition" by Robert C. Martin, description and table of contents, <https://www.pearson.com/en-us/subject-catalog/p/clean-code-a-handbook-of-agile-software-craftsmanship-2nd-edition/P200000013239/9780135398548>
- Martin Fowler: "Two Hard Things", 14 July 2009, with later additions, <https://martinfowler.com/bliki/TwoHardThings.html>
- dkarlton, a child of Phil Karlton: "Naming things is hard", karlton.org, with the comments below it, stored copy, <https://gwern.net/doc/www/www.karlton.org/f920c9742ba6f8f497115b2b2932ac719f5c49f4.html>
- Bill Venners: "Orthogonality and the DRY Principle", a conversation with Andy Hunt and Dave Thomas, 10 March 2003, <https://www.artima.com/intv/dry.html>
- Ben R. Rich: "Clarence Leonard (Kelly) Johnson", in: Biographical Memoirs, volume 67, National Academy of Sciences, 1995, <https://www.nap.edu/read/4894/chapter/12>
- Martin Fowler: "Yagni", 26 May 2015, <https://www.martinfowler.com/bliki/Yagni.html>
- Martin Fowler: "Code Smell", 9 February 2006, <https://www.martinfowler.com/bliki/CodeSmell.html>
- Ward Cunningham: "The WyCash Portfolio Management System", OOPSLA '92, 26 March 1992, <https://c2.com/doc/oopsla92.html>
- Martin Fowler: "Technical Debt", 21 May 2019, <https://martinfowler.com/bliki/TechnicalDebt.html>
- Robert C. Martin: "The Boy Scout Rule", in: 97 Things Every Programmer Should Know, <https://97-things-every-x-should-know.gitbook.io/97-things-every-programmer-should-know/en/thing_08>
- Martin Fowler: "Refactoring", home page of the book, <https://refactoring.com/>
- Go documentation, "Effective Go", section "Formatting", <https://go.dev/doc/effective_go#formatting>
- Priyansh Trivedi, Olivier Schmitt: "Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study", 19 May 2026, <https://arxiv.org/abs/2605.20049>
