# Programming styles: imperative, object-oriented, functional

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can name the great programming styles, recognize them in other people's code, and choose one for a task with reasons.
- **Prerequisites:** chapters @types and @algorithms. You need your folder `aimee` with the state of chapter @algorithms and the folder `collection` in it. Go and Rust are needed only for one comparison.
- **Why it matters:** Alone: a second style makes some tasks suddenly small. With AI: with the right word you get the style you want.
- **Languages:** Python leads because it allows several styles. Go and Rust show in one comparison how a language suggests one.
- **Aimee:** before: `correct` in `aimee.py` prints while it calculates. After: `ranking.py` has `score`, `best_first`, `rank`, `distance`, `similar` and `correct(index, words)`, which returns the words and the messages. All of them are pure, and `aimee.py` prints. The answers stay the same.
- **People:** Edsger Dijkstra.
- **Security Book:** `untrusted-input`: validate, encode, sanitize as three pure functions, in two sentences with `borders.py`, which stays in the repository. In the section on functional style.
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, mypy 1.19.1, Go 1.26.8, Rust 1.93.1). On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Jasper asks an AI for the same small search four times and gets four programs that find the same and do not look related. Three must be bad, but which? The summary returns to it.

## Outline and content
- One task, four solutions: what a programming style is
  Paradigm, Floyd, and the task: notes with all words, most occurrences first.
- Imperative: step by step
  `imperative.py`, and a reset in the wrong place.
- Procedural: steps with names
  The same steps in functions. Price: data and functions live apart.
- Object-oriented: classes, objects, inheritance
  `Entry`, `Archive`, `Document`. Encapsulation, inheritance and polymorphism, each with its limit. Simula, and Alan Kay's messages.
  - Encapsulation: hands off the inside
  - Inheritance and polymorphism: same question, different answers
  - Where objects come from
- Functional: pure functions, map and filter
  Higher-order functions, the one-line form, pure functions.
  - Pure functions
- State, side effects and immutable data
  A function that turns the week around, frozen data, pure core and thin edge, then Aimee.
  - Data that cannot change
  - The edge does, the core calculates
- Most languages mix the styles
  The family, and the same search in Go and Rust.
- Choose a style for a task
  A table for choosing, two questions, and a table for recognizing.
- Exercise: the bills of a shared flat

## Figures
- `styles.svg`: the styles as a family, and which languages are built for which. Caption: "Hardly any language stands in one column only. The entries are our rough judgment, and an empty field means "only against the grain". The last column is the subject of the next chapter."

## Exercise
- Part A: assign (10 minutes)
- Part B: predict (10 minutes)
- Part C: rewrite (25 minutes)
- Part D: ask by name (10 minutes)

## Take care
- None of the styles is the best one. Each has its price in the text.
- The small search counts words. Aimee's `rank` uses TF-IDF, so the order for "the terrace" differs.
- Purity is judged from outside: `correct` and `distance` change their own lists and are pure.
- Inheritance is not needed for polymorphism, and Kay did not count it among the essentials.
- Smalltalk is only mentioned here. The guest chapter follows in part II.

## New terms
programming paradigm (Programmierparadigma), imperative programming (Imperative Programmierung), procedural programming (Prozedurale Programmierung), object-oriented programming (Objektorientierte Programmierung), class (Klasse), object (Objekt), encapsulation (Kapselung), inheritance (Vererbung), polymorphism (Polymorphie), functional programming (Funktionale Programmierung), pure function (Reine Funktion), state (Zustand), side effect (Seiteneffekt), immutability (Unveränderlichkeit), higher-order function (Funktion höherer Ordnung)

## Sources
- Robert W. Floyd: "The Paradigms of Programming", Turing Award lecture 1978, Communications of the ACM 22(8), August 1979, <https://courses.cs.umbc.edu/undergraduate/331/fall17/park/resources/papers/floydParadigmsOfProgramming.pdf>
- Edsger W. Dijkstra: "A Case against the GO TO Statement" (EWD215), printed as "Go To Statement Considered Harmful", Communications of the ACM, March 1968, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD02xx/EWD215.html>
- Python tutorial, "Classes", section "Private Variables", <https://docs.python.org/3/tutorial/classes.html#private-variables>
- Go documentation, "Frequently Asked Questions", "Is Go an object-oriented language?" and "Why is there no type inheritance?", <https://go.dev/doc/faq>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Characteristics of Object-Oriented Languages", <https://doc.rust-lang.org/book/ch18-01-what-is-oo.html>
- University of Oslo, Department of Informatics, "Ole-Johan Dahl", <https://www.mn.uio.no/ifi/english/about/ole-johan-dahl/index.html>
- Alan Kay, mail to Stefan Ram, 23 July 2003, <https://userpage.fu-berlin.de/~ram/pub/pub_jf47ht81Ht/doc_kay_oop_en>
- Destroy All Software, "Functional Core, Imperative Shell", screencast, 12 July 2012, <https://www.destroyallsoftware.com/screencasts/catalog/functional-core-imperative-shell>
- Python documentation, "Functional Programming HOWTO", <https://docs.python.org/3/howto/functional.html>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Functional Language Features: Iterators and Closures", <https://doc.rust-lang.org/book/ch13-00-functional-features.html>
