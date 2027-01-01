# Parsers and interpreters: a small language of your own

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can design a small language, turn its input into a tree and evaluate it.
- **Prerequisites:** chapters @types, @declarative and @first-tests, and your folder `aimee` with the folder `collection` in it. From here on you need Go, which chapter @first-program installs. Rust is needed for one comparison.
- **Why it matters:** Alone: whoever has built a parser is not afraid of any file format. With AI: a narrow language limits what a model can ask for, and some questions no program can answer.
- **Languages:** Go leads, in the reader's first larger program: module, package, struct with methods, interface, `go test`. Rust shows that a sum type reports a forgotten case, Python the shortest version. Python also has the Turing machine and the halting problem, because they need few lines there.
- **Aimee:** before: `search` finds notes with all words. After: package `query` (`Parse`, node types, `Match`, `String`, `*Error` with the position) and `cmd/aimee-query`, which `aimee.py search` calls. The order of the hits and the correction of words stay in Python.
- **People:** John Backus and Peter Naur, Alfred Aho and Jeffrey Ullman.
- **Security Book:** `untrusted-input`: injection speaks many languages, and the reader's is now one of them. In the section on why the language does less.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4, pytest 9.0.2 and Rust 1.93.1. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Friends come on a warm weekend in June. Aimee offers a terrace with heat lamps, and "not winter" finds nothing. The summary returns to it.

## Outline and content
- Terrace, but not in winter: why Aimee needs a query language
  The old search takes "not" for a word. What a DSL is.
- Regular expressions and their limits
  A date: good at the form, blind to the meaning. Nested parentheses: cannot count.
- Grammar: write down the rules
  Four rules and the signs of EBNF. Precedence is a decision. The rule `query` is a place kept free for the exercise.
- Lexer: from characters to tokens
  Module and package, `go mod init`. Tokens with positions. Typing mistakes in filters are refused. The first run comes right after the lexer, with a small test that prints the tokens.
  - A module and a package
  - Cut the text into pieces
  - Look at the tokens
- Parser: from tokens to a syntax tree
  Node types, `String`, recursive descent with one function for each rule, tokens that are left over. The second run, with a test that prints the tree.
  - One function for each rule
- Interpreter: evaluate the tree
  `Match`, dates compared as strings, `go test`. The forgotten case in Python, Go and Rust. The way from Python to Go, and the proof that plain words find what they found before.
  - The forgotten case
  - Aimee asks the new program
- Error messages that help
  Position, mark under the query, right spelling. Useful for a model as well.
- Turing completeness: what every language can do
  Turing 1936, a Turing machine in Python as proof, the Church-Turing thesis, what completeness does not say.
- The halting problem: what no program can decide
  Collatz as an open question, the contrary program, what the proof does not say.
- Why your language does less, on purpose
  Comparison with `eval`. Guarantees. Injection into the reader's own language, and trees instead of texts.
  - Your language can be injected into
- Exercise: teach your language "or"
  See below.

## Figures
- `syntax-tree.svg`: a query as text, as tokens with positions and as a tree. Caption: "The tokens stand side by side. Only the tree shows that `not` belongs to "winter" alone, and that the date applies to everything."

## Exercise
- Part A: draw three trees, change two rules of the grammar (15 minutes)
- Part B: build `or` and parentheses (30 minutes)
- Part C: three wrong queries, predict the character (10 minutes)
- Part D: `-winter` as "not winter", without a solution, but with a line on how to know that it is right (20 minutes)

## Take care
- `code/` holds the state after the exercise. The two functions of the parser that change are shown in their older form without a file name, the text says that they belong to `query/parser.go`, and `test.py` rebuilds that older form and tests it.
- The text says at each point which files may be copied: `words.go` and `error.go` first, `lexer.go` if you like, the tests and `main.go` after the interpreter. The reader writes the parser.
- `look_test.go` prints and checks nothing. Its line number in the output comes from the file.
- Turing did not state the halting problem in 1936, but a closely related one. The name came with Martin Davis in 1958.
- The proof speaks of all programs. For single programs the question is often easy.
- Regular expressions "in the strict sense" cannot count. Some tools have extensions that can.
- Go's standard library has no NFC. A note with separate accents is missed, and the text says so.
- `and`, `or` and `not` can no longer be searched for.

## New terms
domain-specific language (Domänenspezifische Sprache), regular expression (Regulärer Ausdruck), grammar (Grammatik), token, lexer, parser, abstract syntax tree (Syntaxbaum), evaluation (Auswertung), Turing machine (Turingmaschine), Turing completeness (Turing-Vollständigkeit), halting problem (Halteproblem)

## Sources
- Python documentation, "Regular Expression HOWTO", <https://docs.python.org/3/howto/regex.html>
- The Go Programming Language Specification, section "Notation", <https://go.dev/ref/spec>
- Pete Jinks: "BNF/EBNF variants", with a section on the history, University of Manchester, <https://www.cs.man.ac.uk/~pjj/bnf/bnf.html>
- Go documentation, "Organizing a Go module", <https://go.dev/doc/modules/layout>
- Association for Computing Machinery: "ACM Turing Award Honors Innovators Who Shaped the Foundations of Programming Language Compilers and Algorithms", 2020, <https://awards.acm.org/about/2020-turing>
- Alan M. Turing: "On Computable Numbers, with an Application to the Entscheidungsproblem", 1936, sections 1, 6 and 8, <https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf>
- Liesbeth De Mol: "Turing Machines", Stanford Encyclopedia of Philosophy, <https://plato.stanford.edu/archives/sum2024/entries/turing-machine/>
- David Barina: "Improved verification limit for the convergence of the Collatz conjecture", The Journal of Supercomputing 81, article 810, 2025, <https://link.springer.com/article/10.1007/s11227-025-07337-0>
- Joel David Hamkins, Theodor Nenu: "Did Turing prove the undecidability of the halting problem?", 2024, <https://arxiv.org/abs/2407.00680>
- Christopher Strachey: "An impossible program", letter in The Computer Journal, 1965, page 313, <https://cs.tau.ac.il/~nachumd/term/The%20Computer%20Journal-1965-Strachey-313.pdf>
