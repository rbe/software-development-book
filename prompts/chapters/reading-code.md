# Reading any language: the rules behind the signs

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can take a short program in a language that you have never learned, divide it into its parts, say what it does, and look up only what is really new.
- **Prerequisites:** chapter @functions-and-lists. You need Python, Go and Rust as before. The other languages of this chapter are only read, so you do not install them.
- **Why it matters:** Alone: you live on other people's examples, and they are not always in your language. With AI: it writes in any language, and reading is your part of the work.
- **Languages:** Python leads, because the reader can watch it cut a line into pieces. Go shows precedence and grammar. The same function in JavaScript, Python, Go, Rust, C, Haskell and Racket.
- **Aimee:** unchanged.
- **Security Book:** `setting-up-pf`: a list of rules can look alike and be read in another order; in "False friends".
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS. The languages that the reader does not install are only read. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Edda's cheese shop promises free shipping from 50, and a customer with exactly 50 paid. The reader finds the fault in JavaScript, a language they never learned. The summary returns to the shop.

## Outline and content
- A language you never learned: read it anyway
  `shipping.js` and its fault, `>` in place of `>=`. Most languages share a few ideas.
- The pieces of a program: names, keywords, literals, signs
  `pieces.py` cuts a line into pieces. Keyword or name? The names carry the meaning.
- What belongs together: brackets, indentation, parentheses
  The figure, the function in Racket, where a statement ends.
- Who goes first: precedence and parentheses
  Go's table with five levels. `7 - 3 - 2`, `2 ** 3 ** 2`, `-3 ** 2`. `3 > 2 > 1` has opposite answers in Python and JavaScript.
- Calls and declarations: the same content in another order
  The first line of the function in seven languages. Type before or after the name.
- False friends: the same sign, another meaning
  A table: `=`, `//`, `;`, `'a'`, `!`, `^`, `7 / 2`.
- Little syntax, much syntax: what each one costs
  Racket and Smalltalk against Rust. Syntactic sugar, Peter Landin.
- Read the rules themselves: a grammar
  Go's rule for `if`, what it answers, and an error message that is the rule from the other side.
- How to read a program you have never seen
  Seven steps, tried on a program in Haskell. What to leave to an AI.
- Write it as its people do
  Names with `_`, capitals or hyphens. `gofmt`, `rustfmt`.
- Exercise: four languages in one hour

## Figures
- `blocks.svg`: the same decision in Go, Python and Racket, the inner part as a box in a box. Caption: "Three spellings, one structure. When you read, look for the boxes first and for the words later."

## Exercise
- Part A: count the pieces (10 minutes)
- Part B: who goes first? (10 minutes)
- Part C: the bill (15 minutes)
- Part D: ask the rule (15 minutes)
- Part E: on your own (20 minutes)

## Take care
- The reader knows only the first three chapters: no pointers, no classes, no bits.
- Grammar, token and parser are explained in full in @query-language. Here a grammar is only read.
- Newer versions of clang refuse `3 > 2 > 1` in C; gcc accepts it.
- The guest languages have chapters of their own. Here they are only examples.

## New terms
keyword (Schlüsselwort), literal (Literal), block (Block), precedence (Operatorrangfolge), declaration (Deklaration), syntactic sugar (Syntaktischer Zucker)

## Sources
- The Go Programming Language Specification, "Keywords", <https://go.dev/ref/spec#Keywords>
- The Go Programming Language Specification, "Operator precedence", "If statements" and "For statements", <https://go.dev/ref/spec#Operator_precedence>
- The Python Language Reference, "Expressions", <https://docs.python.org/3/reference/expressions.html>
- P. J. Landin: "The mechanical evaluation of expressions", The Computer Journal, volume 6, number 4, 1964, <https://jhc.sjtu.edu.cn/~yutingwang/files/fp/landin-1964.pdf>
- The Python Language Reference, "Full Grammar specification", <https://docs.python.org/3/reference/grammar.html>
- Python, PEP 8, "Style Guide for Python Code", section "Function and Variable Names", <https://peps.python.org/pep-0008/>
- Rust API Guidelines, "Naming", <https://rust-lang.github.io/api-guidelines/naming.html>
