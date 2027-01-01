# Types: find mistakes before the program runs

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can place the type system of a language and choose types so that wrong states cannot arise.
- **Prerequisites:** chapters @memory and @data-structures. You need your folder `aimee` with the state of chapter @data-structures, the folder `collection` in it, and Go, Rust and a C compiler. Two small programs are in Kotlin, and reading them is enough.
- **Why it matters:** Alone: the compiler is the colleague who reads every line. With AI: types are rules that the AI has to follow too.
- **Languages:** Rust leads, because its type system shows the most. Go and Python with mypy are the counterparts, C stands for weak typing. One line of JavaScript fills the last corner of the figure.
- **Aimee:** before: the state of chapter @data-structures. After: `model.py` with the frozen dataclasses `Note(name, date, title, text)`, `Document(name, title, text)` and `Hit(source, score, excerpt)`; `date_of(text)` returns `date | None`; `entry_of(name, text)` returns `Note | Document`; `search(notes, index, words)` returns a list of `Hit`; type hints in all modules, checked with `mypy --strict aimee.py`.
- **Security Book:** `untrusted-input`: who takes text for a command? Separate types keep the two apart. In the last section, with `page.rs`.
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, mypy 1.19.1, Go 1.26.8, Rust 1.93.1, gcc 15.2.0, clang 21.1.8). Editors were not tried. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Forty posters for a summer party with the date as the title. Both values were strings, so nobody noticed. The summary returns to the poster.

## Outline and content
- A date where a title should be: what a type is
  `poster.py`, then with type hints, which Python does not enforce.
- Static and dynamic typing
  mypy, the same mistake in Rust, the price of the static check.
- Strong and weak typing
  "35" + 1 in Python, C, Go, Rust and JavaScript. Two separate axes. No standard definition.
- Type inference: the compiler works it out
  An empty list whose type is settled by the next line. Robin Milner.
- Enumerations and sum types: one of several
  `iota` in Go accepts 7. `enum` in Rust with data, `match`, a new case.
- Null and optional values: when a value is missing
  - The billion-dollar mistake
  - Put the missing value into the type
  `nil` in Go, Tony Hoare, the outage of Google's cloud in 2025, `Option`, `Note?` in Kotlin, `date | None`. A table of the four, and the ways around the check. Kotlin is a comparison, not a guest (Ralf, 29 December 2026).
- Designing functions: where may a value be missing?
  Five rules for an API. `upcoming.py` checks once at the border, `latest.go` returns two values. What types do not decide.
  - When the language has no word for it: call it "maybe"
    `maybe.c`: a prefix for functions and variables, and its limits.
- Generics: one function for many types
- Interfaces and traits: shared behavior
  Structural typing in Go and with `Protocol`, declared in Rust.
- Make wrong states impossible
  `model.py`, a hit without a source. HTML and text as separate types. What types do not find.
  - Aimee gets types of its own
  - Text is not a command
  - What types do not find
- Exercise: one typo, three languages

## Figures
- `type-systems.svg`: Python, C, Go, Rust and JavaScript by static and dynamic, strong and weak. Caption: "Left or right decides when you hear of a mistake. Top or bottom decides whether you hear of it at all."

## Exercise
- Part A: predict when the typo shows (10 minutes)
- Part B: make the typo, also with mypy, which looks only into functions with hints (25 minutes)
- Part C: a parcel that contradicts itself (30 minutes)

## Take care
- Python does not check type hints. mypy does, and without `--strict` it skips functions without hints.
- mypy 1.19.1 does not report `date_of(note) == ""` after the change to `date | None`.
- Inference is not dynamic typing. Strong is not static.
- An empty source is a valid string: `__post_init__` refuses it, not mypy.

## New terms
type (Typ), type system (Typsystem), static typing (Statische Typisierung), dynamic typing (Dynamische Typisierung), strong typing (Starke Typisierung), weak typing (Schwache Typisierung), type inference (Typinferenz), enumeration (Aufzählung), sum type (Summentyp), null (Nullwert), optional type (Optionaler Typ), generic type (Generischer Typ), interface (Schnittstelle), structural typing (Strukturelle Typisierung), trait

## Sources
- Python documentation, "typing: Support for type hints", <https://docs.python.org/3/library/typing.html>
- mypy documentation, "Getting started", <https://mypy.readthedocs.io/en/stable/getting_started.html>
- Glenn G. Chappell: "A Primer on Type Systems", University of Alaska Fairbanks, 2026, <https://www.cs.uaf.edu/~chappell/class/2026_spr/cs331/read/types_primer.html>
- Robin Milner: "A Theory of Type Polymorphism in Programming", Journal of Computer and System Sciences 17, 1978, <https://prl.khoury.northeastern.edu/img/m-jcss-1978.pdf>
- Go documentation, "Frequently Asked Questions", "Why does Go not have variant types?", <https://go.dev/doc/faq#variant_types>
- Tony Hoare: "Null References: The Billion Dollar Mistake", talk at QCon London, 2009, announcement <https://qconlondon.com/london-2009/qconlondon.com/london-2009/presentation/Null%2BReferences_%2BThe%2BBillion%2BDollar%2BMistake.html>, recording <https://www.infoq.com/presentations/Null-References-The-Billion-Dollar-Mistake-Tony-Hoare/>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Defining an Enum", which quotes Hoare's talk, <https://doc.rust-lang.org/book/ch06-01-defining-an-enum.html>
- Google Cloud: incident report on the outage of 12 June 2025, <https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW>
- SEI CERT Oracle Coding Standard for Java, recommendation MET55-J, <https://cmu-sei.github.io/secure-coding-standards/sei-cert-oracle-coding-standard-for-java/recommendations/methods-met/met55-j>
- Kotlin documentation, "Null safety", <https://kotlinlang.org/docs/null-safety.html>, read in the source text at <https://github.com/JetBrains/kotlin-web-site>
