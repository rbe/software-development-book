# Parsers and interpreters: a small language of your own

**Learning goal:** After this chapter you can design a small language, turn its input into a tree and evaluate it.

**Prerequisites:** chapters @types, @declarative and @first-tests, and your folder `aimee` with the folder `collection` in it. From here on you need Go, which chapter @first-program installs. Rust is needed for one comparison.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4, pytest 9.0.2 and Rust 1.93.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## Terrace, but not in winter: why Aimee needs a query language

Friends are coming on the first warm weekend of June, and you want to sit outside with them. You remember that there were places. So you ask Aimee:

```console {os=all}
$ python3 aimee.py --notes collection search terrace
2026-01-25-winter-terrace.txt: Terrace in winter
2026-05-23-terrace-boards.txt: Terrace boards
2026-06-11-roof-cafe.txt: Café on the roof
Found: 3
```

The first one has heat lamps and cold feet. You would like to say "but not in winter", as you would to a person. Predict what Aimee makes of that:

```console {os=all}
$ python3 aimee.py --notes collection search terrace not winter
Found: 0
```

It looked for notes that contain all three words, "not" among them. Aimee has no idea that one of the words is meant as an instruction. For this, it needs a language, in which some words are searched for and others say how.

A language with one narrow purpose is called a **domain-specific language**, DSL for short. You have used one already: SQL in chapter @declarative is made for questions to tables. Ours is much smaller, and at the end of this chapter it understands this:

```text
terrace and not winter since:2026-05
```

Three programs stand between this line and the answer. The first cuts it into pieces, the second finds out what belongs together, the third works out the result. The tools that run your Python and Go programs begin with the same first two steps. Once you have built them yourself, a strange file format is something you can take apart, without waiting for somebody who knows it. And for an AI, a small language is a fence: a model that may only send such queries can ask for notes and do nothing else.

## Regular expressions and their limits

For patterns in text there is a ready-made tool. A **regular expression** describes what a text must look like, and a program searches for places that fit. Save this as `pattern.py`:

```python {file=pattern.py}
import re

DATE = r"since:(\d{4}-\d{2})"
print(re.findall(DATE, "terrace since:2026-05"))
print(re.findall(DATE, "terrace since:May"))
print(re.findall(DATE, "terrace since:2026-13"))
```

Read the pattern from the left: the letters `since:`, then `\d{4}`, four digits, a hyphen, and two digits. The parentheses mark the part we want back. The `r` before the quotes tells Python to leave the backslashes alone.

```console {os=all}
$ python3 pattern.py
['2026-05']
[]
['2026-13']
```

One line replaces a loop with many conditions. The third answer shows where the pattern stops: it knows the form of a date and nothing about its meaning. There is no month 13.

A second limit lies deeper. Add a pattern that takes out what stands in parentheses. `.*?` means "any characters, as few as possible":

```python {file=pattern.py}
GROUP = r"\((.*?)\)"
print(re.findall(GROUP, "terrace and (river or garden)"))
print(re.findall(GROUP, "terrace and (river or (garden and tree))"))
```

```text
['river or garden']
['river or (garden and tree']
```

The second result breaks off at the first closing parenthesis. To get it right, you must count how many are open, and a regular expression in the strict sense cannot count without limit. Some tools add extensions for this, but the patterns become hard to read. Python's manual gives the same advice for HTML, where everything is nested: take a parser [1].

So use regular expressions for flat things: a date, a line of a log, a number with a unit. As soon as something can contain another one of its kind, you need the tools of [the next sections](#grammar-write-down-the-rules).

## Grammar: write down the rules

Before a line of code, decide what is allowed. A **grammar** is the list of rules that says which sentences belong to a language. Ours has four:

```text
query  = all
all    = part { [ "and" ] part }
part   = "not" part | single
single = WORD | "since:" DATE | "before:" DATE
```

On the left is a name, on the right what it is made of. The signs are few, and the manual of Go uses the same ones for its own grammar [2]:

| Sign | Meaning |
|---|---|
| `"and"` | exactly this text |
| a &#124; b | a or b |
| `[ a ]` | a may be missing |
| `{ a }` | a any number of times, or not at all |

Read the second rule aloud: "all" is a part, followed by any number of further parts, each with or without an `and` in front. So `terrace winter` still means both words, as before. The third rule contains itself, which allows `not not terrace`. This is recursion, and it ends, because each round uses up one word.

The first rule is a place we keep free for the exercise.

Writing down a language in this way was an idea of John Backus, whom you will meet again with Fortran in chapter @history. Peter Naur improved the notation and used it for the report on the language Algol 60. It is therefore called *Backus-Naur form*, BNF for short [3]. Before that, a language was described in sentences, and two compilers could understand the same sentence in two ways.

What stands in the grammar is a decision. `not` belongs only to the one part after it, so `not terrace winter` means "without terrace, but with winter".

## Lexer: from characters to tokens

### A module and a package

Now to Go. So far your Go programs were single files. A larger one is organized in two layers. A Go *module* is a folder with everything that belongs to one project, and a *package* is one folder of files inside it. In your folder `aimee`:

```console {os=all}
$ go mod init example.org/aimee
$ mkdir query
$ mkdir cmd
$ mkdir cmd/aimee-query
```

The first command writes the file `go.mod`, with the name of the module and the version of Go. The name looks like a web address, because other people could fetch a published module from there. `example.org` is reserved for examples, so ours stays at home. The language goes into the package `query`, and `cmd` is the usual place for programs that can be started [4].

Copy `query/words.go` and `query/error.go` from the folder `query-language` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) to the same places here. `words.go` is a copy of `text.py` in Go, with small helpers, and `error.go` holds the type for our error messages. Leave out the other files for now: they use what you have not written yet, and the package would not compile.

You write three files yourself, a little over 200 lines: `lexer.go`, `node.go` and `parser.go`. There is a run after the lexer and one after the parser, so a slip does not stay hidden for long. If that is too much typing, copy `query/lexer.go` as well, read it with [the next section](#cut-the-text-into-pieces), and type the parser. That is where a grammar becomes a program.

### Cut the text into pieces

A **token** is a piece of the text that belongs together, along with its kind. The part of a program that finds them is the **lexer**. This is the head of `query/lexer.go`, and all pieces up to the end of this section follow below it in the same file:

```go {file=query/lexer.go}
package query

import (
	"fmt"
	"strings"
)
```

First come the kinds:

```go {file=query/lexer.go}
type kind int

const (
	word kind = iota
	since
	before
	and
	or
	not
	open
	shut
	end
)
```

You know `iota` from chapter @types: it counts up from 0. `open` and `shut` are the parentheses. They and `or` are not in the grammar yet, but the lexer may already know them.

```go {file=query/lexer.go}
type token struct {
	kind     kind
	text     string
	position int
}

var keywords = map[string]kind{"and": and, "or": or, "not": not}
var filters = map[string]kind{"since": since, "before": before}
```

A token remembers where it stood. All good error messages will come from that one number. The two maps list the words of the language itself.

A query has a limit, and the lexer checks it first:

```go {file=query/lexer.go}
// The parser calls itself for every parenthesis. The limit keeps that harmless.
const longest = 1000
```

```go {file=query/lexer.go}
func tokens(text string) ([]token, error) {
	characters := []rune(text)
	if len(characters) > longest {
		return nil, &Error{longest + 1, fmt.Sprintf("a query may have at most %d characters", longest)}
	}
```

`[]rune(text)` turns the bytes into characters, so that the `é` in `café` counts as one. `[]token` is a list of tokens, which Go calls a *slice*. The function returns two things, the list and an error, and `nil` stands for "none".

Then comes the loop. `i` is always the next character that has not been looked at:

```go {file=query/lexer.go}
	var found []token
	i := 0
	for i < len(characters) {
		start := i
		i++
		switch characters[start] {
		case ' ', '\t', '\n', '\r':
			// Spaces only separate.
		case '(':
			found = append(found, token{open, "(", start + 1})
		case ')':
			found = append(found, token{shut, ")", start + 1})
```

`switch` compares one value with several, like Python's `match`. `append` returns the slice with one more entry. Positions count from 1, because people do.

Everything else begins a longer piece, which runs up to the next space or parenthesis:

```go {file=query/lexer.go}
		default:
			for i < len(characters) && !separates(characters[i]) {
				i++
			}
			t, err := classify(string(characters[start:i]), start+1)
			if err != nil {
				return nil, err
			}
			found = append(found, t)
		}
	}
	return append(found, token{end, "", len(characters) + 1}), nil
}
```

The last token marks the end. So the parser never has to ask whether there is anything left. `classify` decides what a piece is. First it looks for a filter:

```go {file=query/lexer.go}
func classify(text string, position int) (token, error) {
	name, value, colon := strings.Cut(normalize(text), ":")
	if filter, known := filters[name]; known && colon {
		if !isDate(value) {
			message := fmt.Sprintf("%q is not a date, write %s:2026-05 or %s:2026-05-14", value, name, name)
			return token{}, &Error{position + len(name) + 1, message}
		}
		return token{filter, value, position}, nil
	}
	if colon && value != "" && isName(name) {
		return token{}, &Error{position, fmt.Sprintf(`I do not know "%s:", only "since:" and "before:"`, name)}
	}
```

`strings.Cut` splits at the first colon, and `colon` says whether there was one. A look into a map gives two answers in Go, the value and whether the key was there. `isDate` asks the calendar, so month 13 is refused. The last `if` catches typing mistakes such as `sinse:2026-05`. Without it, Aimee would search for that as a word and find nothing.

What is left is a word of our language or a word to search for:

```go {file=query/lexer.go}
	plain := trim(normalize(text))
	if plain == "" {
		return token{}, &Error{position, fmt.Sprintf("%q has no letter and no digit", text)}
	}
	if keyword, known := keywords[plain]; known {
		return token{keyword, plain, position}, nil
	}
	return token{word, plain, position}, nil
}
```

`Terrace?` becomes `terrace` and `AND` becomes `and`, by the same rules as in `text.py`. This has a price: nobody can search for the word "not" any more. Every language that reserves words takes them away from its users.

### Look at the tokens

The lexer is complete, and nothing calls it yet. A test can. Save this as `query/look_test.go`:

```go {file=query/look_test.go}
package query

import "testing"

func TestLookAtTokens(t *testing.T) {
	found, err := tokens("terrace and not winter since:2026-05")
	if err != nil {
		t.Fatal(err)
	}
	for _, piece := range found {
		t.Logf("%+v", piece)
	}
}
```

It expects nothing, it only shows. `%+v` prints a struct with the names of its fields, and `-v` makes `go test` show what a green test has logged. How many tokens will there be, and which number does each kind have?

```console {os=all}
$ go test -v ./query
=== RUN   TestLookAtTokens
    look_test.go:11: {kind:0 text:terrace position:1}
    look_test.go:11: {kind:3 text:and position:9}
    look_test.go:11: {kind:5 text:not position:13}
    look_test.go:11: {kind:0 text:winter position:17}
    look_test.go:11: {kind:1 text:2026-05 position:24}
    look_test.go:11: {kind:8 text: position:37}
--- PASS: TestLookAtTokens (0.00s)
```

Six, with the end. The numbers are those of `iota`: 0 is `word`, 3 is `and`. If the compiler reports something instead, it names the line, and only one file can be at fault.

## Parser: from tokens to a syntax tree

A row of tokens does not yet say what `not` refers to. A tree does.

![Three rows. The text "terrace and not winter since:2026-05" becomes six tokens with their positions. Below it the tree: at the top an "and", on its right since:2026-05, on its left another "and" with terrace and a "not", and winter below the "not".](../images/syntax-tree.svg)
*Figure: The tokens stand side by side. Only the tree shows that `not` belongs to "winter" alone, and that the date applies to everything.*

Such a tree is called an **abstract syntax tree**, AST for short. *Abstract* means that it leaves out what only helped with reading, such as spaces and, later, parentheses. This goes into `query/node.go`, below `package query` and `import "fmt"`:

```go {file=query/node.go}
// Node is one node of the syntax tree. String prints the tree below it.
type Node interface {
	String() string
}

// Word matches a note that contains this word.
type Word struct{ Text string }

// Since matches a note from this month or day, or later.
type Since struct{ Date string }

// Before matches a note from before this month or day.
type Before struct{ Date string }

// Not matches what the node below it does not match.
type Not struct{ Inner Node }

// And matches what both sides match.
type And struct{ Left, Right Node }
```

A node is an interface: whatever has a method `String` fits. `Not` contains another node and `And` two, and so the structs join up into a tree. The names begin with a capital letter, and in Go that has a meaning. `Word` can be used by other packages, `word` in the lexer cannot.

The methods at the end of the file print a tree in one line, with a pair of parentheses for each node that has something below it:

```go {file=query/node.go}
func (n Word) String() string   { return n.Text }
func (n Since) String() string  { return "since:" + n.Date }
func (n Before) String() string { return "before:" + n.Date }
func (n Not) String() string    { return fmt.Sprintf("(not %s)", n.Inner) }
func (n And) String() string    { return fmt.Sprintf("(%s and %s)", n.Left, n.Right) }
```

`(n Word)` before the name says to which type the method belongs. `%s` in `Sprintf` calls `String` of the node below, which calls the next one.

### One function for each rule

The **parser** checks the tokens against the grammar and builds the tree. Ours is of the kind you can write by hand: each rule of the grammar becomes a function, and where a rule names another rule, the function calls that function. This is called *recursive descent*, because the calls lead down from the whole query to the single word.

`query/parser.go` also begins with `package query` and `import "fmt"`. The parser keeps the tokens and its place in them:

```go {file=query/parser.go}
type parser struct {
	tokens []token
	next   int
}
```

Two small methods move through them:

```go {file=query/parser.go}
func (p *parser) peek() token {
	return p.tokens[p.next]
}

func (p *parser) take() token {
	t := p.tokens[p.next]
	p.next++
	return t
}
```

`peek` looks at the next token, `take` uses it up. The `*` stands for a pointer, so the method can change `next`. Now the rules, still in `query/parser.go`. The first is short for the moment, because the exercise will change it:

```go
// query = all
func (p *parser) query() (Node, error) {
	return p.all()
}
```

The second has the loop, for the curly brackets in the grammar:

```go {file=query/parser.go}
// all = part { [ "and" ] part }
func (p *parser) all() (Node, error) {
	left, err := p.part()
	if err != nil {
		return nil, err
	}
	for {
		switch p.peek().kind {
		case and:
			p.take()
		case or, shut, end:
			return left, nil
		}
```

`for` without a condition runs until a `return`. An `and` is skipped, since it may be missing anyway. After the end, or after something that cannot begin a part, the rule is done. Otherwise one more part must follow:

```go {file=query/parser.go}
		right, err := p.part()
		if err != nil {
			return nil, err
		}
		left = And{left, right}
	}
}
```

What has been built so far becomes the left side of a new `And`. That is how the two levels in the figure came about. The third rule contains itself, and so does its function:

```go {file=query/parser.go}
// part = "not" part | single
func (p *parser) part() (Node, error) {
	if p.peek().kind != not {
		return p.single()
	}
	p.take()
	inner, err := p.part()
	if err != nil {
		return nil, err
	}
	return Not{inner}, nil
}
```

At the bottom are the leaves. This function will grow in the exercise as well. Its first half in `query/parser.go`:

```go
// single = WORD | "since:" DATE | "before:" DATE
func (p *parser) single() (Node, error) {
	t := p.peek()
	switch t.kind {
	case word:
		p.take()
		return Word{t.text}, nil
	case since:
		p.take()
		return Since{t.text}, nil
	case before:
		p.take()
		return Before{t.text}, nil
```

The second half follows directly. If none of these stands there, the query is wrong:

```go {file=query/parser.go}
	case end:
		return nil, &Error{t.position, "expected a word or a date, but the query ends here"}
	}
	return nil, &Error{t.position, fmt.Sprintf("expected a word or a date, found %q", t.text)}
}
```

`Parse` is the only function that other packages see. It has one more duty at the end:

```go {file=query/parser.go}
// Parse turns a query into its syntax tree. Its error is an *Error.
func Parse(text string) (Node, error) {
	found, err := tokens(text)
	if err != nil {
		return nil, err
	}
	p := &parser{tokens: found}
	node, err := p.query()
	if err != nil {
		return nil, err
	}
	if t := p.peek(); t.kind != end {
		return nil, &Error{t.position, fmt.Sprintf("%q does not fit here", t.text)}
	}
	return node, nil
}
```

If tokens are left over, the parser understood only the beginning. Silently dropping the rest would be the worst answer, because the user would get hits for a question nobody asked.

Look at your first tree. Add this to `query/look_test.go`:

```go {file=query/look_test.go}
func TestLookAtTree(t *testing.T) {
	node, err := Parse("terrace and not winter since:2026-05")
	if err != nil {
		t.Fatal(err)
	}
	t.Log(node)
}
```

```console {os=all}
$ go test -v -run Tree ./query
=== RUN   TestLookAtTree
    look_test.go:20: ((terrace and (not winter)) and since:2026-05)
--- PASS: TestLookAtTree (0.00s)
```

That is the tree of the figure in one line. `-run Tree` picks the tests with this word in their name. Change the query a few times. What becomes of `not not terrace`, and what of `terrace and`?

First tokens, then a tree, then the work: compilers are divided in the same way, and it took years until this was clear. Alfred Aho and Jeffrey Ullman brought together what was known about it in a textbook in 1977, and methods for reading patterns and grammars quickly are partly their own [5]. Aho's work is also in `egrep`, the tool that searches files with regular expressions.

## Interpreter: evaluate the tree

You have been running programs with an interpreter since chapter @first-program. Now you write one. To work out the result of a tree is its **evaluation**, and it happens from the bottom up: a word is there or not, `not` turns that around, `and` joins two answers. `query/match.go`, with the same two lines at its head, first says what a query needs to know of a note:

```go {file=query/match.go}
// Note is what a query looks at: the words of a note, and its date or "".
type Note struct {
	Date  string
	Words map[string]bool
}

// NewNote splits the text into its words. The date looks like 2026-05-14.
func NewNote(date, text string) Note {
	words := map[string]bool{}
	for _, word := range Split(text) {
		words[word] = true
	}
	return Note{date, words}
}
```

Go has no type for sets, so a map from the word to `true` does the job. A missing key gives `false`. Then the interpreter itself:

```go {file=query/match.go}
// Match evaluates the tree for one note.
func Match(node Node, note Note) bool {
	switch n := node.(type) {
	case Word:
		return note.Words[n.Text]
	case Since:
		return note.Date != "" && note.Date >= n.Date
	case Before:
		return note.Date != "" && note.Date < n.Date
	case Not:
		return !Match(n.Inner, note)
	case And:
		return Match(n.Left, note) && Match(n.Right, note)
```

The function ends with a line that should never be reached. It stops the program at a type without a case:

```go {file=query/match.go}
	}
	panic(fmt.Sprintf("no rule for a node of type %T", node))
}
```

`switch` with `.(type)` asks which type is inside the interface, and `n` then has that type. The dates are compared as strings. That works because year, month and day stand in this order with a fixed number of digits: `2026-05-14` comes after `2026-05`, and `2026-04-30` before it. So `since:2026-05` includes May, and `before:2026-05` ends with April. A document without a date matches neither.

That is the whole interpreter. Now the rest of the package is there, so copy the two files that had to wait, `query/query_test.go` and `cmd/aimee-query/main.go`. You can delete `look_test.go`. Test the package:

```console {os=all}
$ go test ./query
ok  	example.org/aimee/query	0.002s
```

`./query` names the folder. The tests in `query_test.go` are tables, as in chapter @first-tests. Do the counter-check: write `>` instead of `>=` in `Since`, and see which case turns red.

### The forgotten case

What if a language grows, and somebody forgets one of the places? Here is the evaluation in Python, with tuples as nodes:

```python {file=small.py}
def matches(node, words):
    match node:
        case ("not", inner):
            return not matches(inner, words)
        case ("and", left, right):
            return matches(left, words) and matches(right, words)
        case word:
            return word in words
```

It is the shortest version. Give it `("or", "terrace", "garden")` and a note with the word "terrace", and it answers `False`. There is no case for `or`, so the last one takes the whole tuple for a word. Nobody is told.

Our version in Go stops with `panic: no rule for a node of type query.Or`. That is honest, but it takes such a query to see it. Go cannot warn earlier, because any type with a `String` method may be a `Node`. In Rust, the nodes are an `enum`, a sum type:

```rust {file=forgotten.rs}
fn matches(node: &Node, words: &HashSet<String>) -> bool {
    match node {
        Node::Word(text) => words.contains(text),
        Node::Not(inner) => !matches(inner, words),
        Node::And(left, right) => matches(left, words) && matches(right, words),
    }
}
```

The type also has a case `Or`, and the program does not even get built:

```console {os=all}
$ rustc --edition 2024 forgotten.rs
error[E0004]: non-exhaustive patterns: `&Node::Or(_, _)` not covered
  --> forgotten.rs:12:11
   |
12 |     match node {
   |           ^^^^ pattern `&Node::Or(_, _)` not covered
```

### Aimee asks the new program

`cmd/aimee-query/main.go` is a thin shell around the package. It reads the query and the folder, calls `Parse` once and `Match` for each note, and prints the names that match. Build it into a folder `bin`:

```console {os=all}
$ go build -o bin/ ./cmd/aimee-query
```

Add `/bin/` to `.gitignore`. What a command can make again does not belong in the repository, as chapter @versions explains.

Now commit what you have, because the next step replaces two files of yours: copy `aimee.py`, `ranking.py` and `test_query.py` from the repository. `git diff` then shows what is new in the first two. In `aimee.py`, this function calls the program:

```python {file=aimee.py}
def ask(folder: Path, query: str) -> list[str]:
    # Returns the names of the notes that match.
    program = which(Path(__file__).parent / "bin" / "aimee-query")
    if program is None:
        sys.exit("Build the query program first: go build -o bin/ ./cmd/aimee-query")
    result = subprocess.run([program, str(folder), query], capture_output=True, encoding="utf-8")
    if result.returncode != 0:
        sys.exit(result.stderr.rstrip())
    return result.stdout.splitlines()
```

`which` finds a program, on Windows also with `.exe`. The command is a list, so the query arrives as one piece, whatever characters are in it. In `ranking.py`, the new function `order` puts given notes in order, and `rank` now uses it. The correction of typing mistakes still works.

```console {os=all}
$ python3 aimee.py --notes collection search "terrace and not winter"
2026-05-23-terrace-boards.txt: Terrace boards
2026-06-11-roof-cafe.txt: Café on the roof
Found: 2
$ python3 aimee.py --notes collection search "tarrace not winter since:2026-06"
No note has "tarrace". Searching for "terrace".
2026-06-11-roof-cafe.txt: Café on the roof
Found: 1
```

The quotes keep the query together. For words alone you do not need them, for parentheses you will, because the command line gives those a meaning of its own.

Does the old search still work? `test_query.py` asks both ways for all twenty questions of the collection and compares the sets of names:

```console {os=all}
$ python3 -m pytest -q test_query.py
...                                                                      [100%]
3 passed in 0.08s
```

One difference remains. Go's standard library cannot join an accent that is stored separately from its letter, so a note written that way is missed, as with the splitter in chapter @memory.

## Error messages that help

A program that says "syntax error" has given up too early. It knows more: what it expected, what it found, and where. The type for this is small:

```go {file=query/error.go}
// Error says what is wrong with a query, and where.
type Error struct {
	Position int // counted in characters, from 1
	Message  string
}

func (e *Error) Error() string {
	return fmt.Sprintf("character %d: %s", e.Position, e.Message)
}
```

In Go, everything with a method `Error() string` is an error, so `Parse` can return ours like any other. A second method draws a mark below the place:

```go {file=query/error.go}
// Explain shows the query again, with a mark below the place of the mistake.
func (e *Error) Explain(text string) string {
	mark := strings.Repeat(" ", e.Position-1) + "^"
	return text + "\n" + mark + "\n" + e.Error()
}
```

`main.go` prints that. With `--tree` instead of a folder, the program only parses and prints the tree. In these examples, `go run` builds and starts it in one step:

```console {os=all}
$ go run ./cmd/aimee-query --tree "terrace and not winter since:2026-05"
((terrace and (not winter)) and since:2026-05)
$ go run ./cmd/aimee-query --tree "terrace and and winter"
terrace and and winter
            ^
character 13: expected a word or a date, found "and"
exit status 1
$ go run ./cmd/aimee-query --tree "terrace since:2026-13"
terrace since:2026-13
              ^
character 15: "2026-13" is not a date, write since:2026-05 or since:2026-05-14
exit status 1
```

`exit status 1` comes from `go run`. A good message says where, what, and if possible, what to do instead. The last one shows the right spelling, and that is all the manual most people will ever read.

An AI profits from this as well. When a model writes a wrong query, the message goes back to it and gives it something to work with.

> **Tip:** Write wrong inputs down as tests too, with the position. In `query_test.go` they are the table in `TestMistakes`.

## Turing completeness: what every language can do

Python, Go, Rust, C and Prolog look very different. Is there something that one of them can calculate and another cannot?

The answer is older than all of them. In 1936, the mathematician Alan Turing wanted to know which questions can be decided by following fixed rules. For this he had to say exactly what "following rules" means. He looked at what a person does who calculates on paper, and boiled it down to a machine that exists only on paper itself [6]. A **Turing machine** has an endless tape with one symbol in each square, a place on the tape where it stands, a state, and a table of rules. A rule says: in this state, at this symbol, write that, go one square left or right or stay, and change to that state.

You can build one in a few lines. This table adds 1 to a binary number:

```python {file=turing.py}
RULES = {
    # (state, symbol read): (symbol to write, step, next state)
    ("find end", "0"): ("0", 1, "find end"),
    ("find end", "1"): ("1", 1, "find end"),
    ("find end", " "): (" ", -1, "add"),
    ("add", "0"): ("1", 0, "stop"),
    ("add", "1"): ("0", -1, "add"),
    ("add", " "): ("1", 0, "stop"),
}
```

It runs to the right end, then goes back: a 1 becomes 0 and carries over, the first 0 or empty square becomes 1. And this is the machine for *any* table:

```python {file=turing.py}
def run(rules, text):
    tape = dict(enumerate(text))
    position = 0
    state = "find end"
    while state != "stop":
        symbol = tape.get(position, " ")
        tape[position], step, state = rules[state, symbol]
        position += step
    return "".join([tape[place] for place in sorted(tape)]).strip()
```

The tape is a map, so it can grow in both directions. Follow `111` with a pencil before you run it:

```console {os=all}
$ python3 turing.py
1011 -> 1100
111 -> 1000
```

`run` is an interpreter again, and its programs are tables. Turing described such a machine too: a single one that can do the work of every other, if it finds their rules on its tape [6]. That is the idea of a computer that can run any program.

A language that can calculate everything a Turing machine can is **Turing complete**. You have just seen the proof for Python: a language in which you can write `run` can imitate every such machine. You could write the same function in Go, Rust or C. Strictly speaking, this needs memory without limit, which no real computer has.

Nobody has found a way of calculating that gets beyond this. That there is none is called the *Church-Turing thesis*, after Turing and Alonzo Church, who reached the same border at the same time by another road [7]. It is well supported, but it cannot be proved.

So the answer to the question above is no. What one of these languages can calculate, the others can too. They differ in how much you must write, how fast it runs, and which mistakes they notice.

It takes little: a decision, a loop or recursion without a fixed limit, and memory that can grow. Our query language does not have this.

## The halting problem: what no program can decide

The loop without a limit has a price. Here is a program of a few lines:

```python {file=collatz.py}
number = int(sys.argv[1])
steps = 0
while number != 1:
    if number % 2 == 0:
        number = number // 2
    else:
        number = 3 * number + 1
    steps += 1
print("Reached 1 after", steps, "steps")
```

With 27 it takes 111 steps. Does it stop for every whole number from 1 on? Every start up to 2^71^ has been tried, and it always did. That it always will, nobody has been able to prove [8].

Can a program answer such questions: take any program, and say whether it will ever stop? This is the **halting problem**. Suppose somebody sells you such a function, `halts`. Then write this:

```python {file=contrary.py}
def halts(program):
    return False


def contrary():
    if halts(contrary):
        while True:
            pass


print("Will it stop?", halts(contrary))
contrary()
print("It has stopped.")
```

`contrary` asks what is said about itself and does the opposite. Our `halts` is only a stand-in that always says "no, it never stops":

```console {os=all}
$ python3 contrary.py
Will it stop? False
It has stopped.
```

Wrong. Now let `halts` return `True`, predict, and run it again. This time it says that `contrary` will stop, and you will have to press Ctrl and C.

A clever `halts` would look at the program closely, you may object. So go through it once more, without asking how `halts` works. If it answers "stops", `contrary` runs forever. If it answers "runs forever", `contrary` stops. Whatever is inside, one of the two answers must come, and it is wrong. So a `halts` that is right about every program cannot exist. An AI is a program too, and the proof holds for it as well.

Turing's paper of 1936 proves this for a closely related question about his machines. The name "halting problem" came later, with Martin Davis in 1958 [9], and Christopher Strachey published the short form with a contrary program as a letter in 1965 [10].

The proof says less than it may seem to:

- It speaks of *all* programs. For many single ones the question is easy, and `while True: pass` needs no genius.
- A tool may answer "I don't know", and many useful checkers do.
- In practice, you do not wait for the answer. You set a time limit, and part II will use many of them.

## Why your language does less, on purpose

The shortest interpreter for queries would have been Python itself. Its function `eval` carries out any text as Python code, `and`, `or`, `not` and parentheses included. But then, whoever types a query could also delete your files or start a loop without end.

Our language cannot do that. Look at what is missing: there are no loops, no variables, no functions and no way to name a file. This gives us guarantees that no Turing complete language has:

| Question | Python with `eval` | our query language |
|---|---|---|
| Does it always end? | cannot be decided in general | yes, a tree has finitely many nodes, and each is visited at most once per note |
| How long can it take? | unknown | at most the number of nodes times the number of notes |
| What can it touch? | everything you can | nothing, it answers yes or no |

The halting problem is not solved here, it does not arise. This is why Aimee can later take queries from strangers and from an AI model.

> **Remember:** Give a language only the power its task needs. What it cannot express, nobody can misuse.

### Your language can be injected into

One danger remains, even in a small language. Suppose a program wants to hide your notes about the bank from a visitor and puts the query together as text: `"not bank and " + input`. The visitor types `terrace or bank`. As soon as your language knows `or`, which is the exercise, this comes out:

```console {os=all}
$ go run ./cmd/aimee-query --tree "not bank and terrace or bank"
(((not bank) and terrace) or bank)
```

The bank is back. The input was meant as a value and changed the sentence around it. This is called *injection*. The Security Book shows it for databases, command lines and web pages, in the section "Injection speaks many languages" of the chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md). Your language is now one of the many.

Parentheses around the input do not help, because a visitor can type those too: `terrace) or (bank`. The remedy is to join trees and never texts. Parse the input alone, then put its tree into a new one:

```go {file=query/or_test.go}
	node := And{Not{Word{"bank"}}, input}
```

Now the result is `((not bank) and (terrace or bank))`, whatever was typed. The visitor's tree sits below the `and` and cannot climb out. When chapter @secure-programs limits each person to their own notes, it also parses the query by itself first.

## Exercise: teach your language "or"

Try `terrace or garden` first. The parser stops at character 9. Copy `query/or_test.go` from the repository. Its tests are red until you are done.

### Part A: draw first (15 minutes)

`or` should bind more loosely than `and`, and parentheses should override that. Draw the trees for these three queries on paper:

1. `terrace or garden winter`
2. `(terrace or garden) winter`
3. `not terrace or garden`

Then change two rules of the grammar, `query` and `single`. The code comes after that.

### Part B: build it (30 minutes)

You need a node `Or` with its method `String`, a case in `Match`, and changes in the two functions that belong to your two rules. Begin with node and parser, leave out the case in `Match`, and run `go test ./query` once to see the forgotten case.

Compare your drawings with the output of `--tree`.

### Part C: wrong on purpose (10 minutes)

What should Aimee say to `(terrace or garden`, to `terrace or garden)` and to `terrace ()`? Write down the character for each, then try it. For the first one there are two good places. Which one helps more?

### Part D: on your own (20 minutes)

Many search engines understand `-winter` as "not winter". Aimee reads it as `winter`, which is the opposite. Add the minus, with a test first. It should need a change in only one of your files. For this part there is no solution here, but [the checks](#how-to-check-your-solution) say when it is right.

<details>
<summary>Hints for the solution</summary>

**Part A.** The two rules:

```text
query  = all { "or" all }
single = WORD | "since:" DATE | "before:" DATE | "(" query ")"
```

What stands deeper in the grammar binds more tightly. `all` is below `query`, so `and` comes before `or`. The parentheses lead from the bottom rule back to the top one.

**Part B.** The function `query` gets the same loop as `all`, only simpler: as long as the next token is `or`, take it, call `p.all()` again and set `left = Or{left, right}`. In `single`, there is one more case:

```go {file=query/parser.go}
	case open:
		p.take()
		node, err := p.query()
		if err != nil {
			return nil, err
		}
		if p.peek().kind != shut {
			return nil, &Error{t.position, "this \"(\" is never closed"}
		}
		p.take()
		return node, nil
```

The parentheses leave no node behind. Their work is done once the tree has the right shape. The node and its evaluation are one line each, modeled on `And`, with `||` in place of `&&`.

**Part C.** The characters are 1, 18 and 10. The missing parenthesis is noticed only at the end, at character 19. But `t` still holds the opening one, and that is the one that has no partner.

</details>

### How to check your solution

- `go test ./query` is green, including the test that parses each printed tree again and expects the same one.
- `--tree` prints `(terrace or (garden and winter))`, `((terrace or garden) and winter)` and `((not terrace) or garden)`, and your drawings agree.
- After `go build -o bin/ ./cmd/aimee-query`, `python3 aimee.py --notes collection search "(café or beer) and not lyon"` finds two places.
- Counter-check: call `p.all()` instead of `p.query()` in the new case. The parentheses must stop accepting an `or`, and the tests must notice.
- Part D: `--tree "terrace -winter"` prints `(terrace and (not winter))`, `--tree well-known` still prints `well-known`, and all older tests are green.

## Summary

- A domain-specific language serves one purpose. Its grammar is written down before the code.
- Regular expressions fit flat patterns. For anything nested, you need a parser.
- The lexer makes tokens, the parser makes a tree, the interpreter evaluates it from the bottom up.
- In recursive descent, each rule of the grammar is one function. A token that knows its position makes an error message that shows the place.
- All Turing complete languages can calculate the same things. No program can tell of every program whether it stops.
- A small language always ends and touches nothing. Join trees, never texts.

Your friends sat on the roof of the library until six, when it closes. That was in the note too. You had only searched it, not read it.

### Review questions

1. Why is a regular expression right for `since:2026-05`, and wrong for nested parentheses?
2. A new node type is added and forgotten in the evaluation. When do Python, Go and Rust tell you?
3. Somebody says: "Go is more powerful than Python, because it can calculate more." What do you answer?
4. An AI offers you a tool that decides for every program whether it will stop. How do you know that it cannot work?
5. Why does every query in our language end?

<details>
<summary>Answers</summary>

1. A date has a fixed form. For nested parentheses you must count how many are open, and there is no upper limit to that.
2. The short version in Python never does and gives a wrong answer. Go does so when such a node is evaluated, thanks to our `panic`. Rust does so when compiling.
3. Both are Turing complete, so they can calculate the same things. Go is often faster and notices some mistakes earlier.
4. A program can ask the tool about itself and do the opposite. Then the tool's answer is wrong, however it works inside.
5. The query is finite, so its tree is too. Each node is visited at most once per note, and there are no loops.

</details>

### New terms

domain-specific language, regular expression, grammar, token, lexer, parser, abstract syntax tree, evaluation, Turing machine, Turing completeness, halting problem. Short explanations are in the glossary (chapter @glossary).

### What comes next

You had to write a lexer and a parser before the tree was there. There is a family of languages in which the programmer types the tree directly, with all its parentheses, and in which a program can take another program apart like a list. Chapter @racket pays it a visit and builds your query language once more, in a fraction of the lines.

## Sources {-}

1. Python documentation, "Regular Expression HOWTO", <https://docs.python.org/3/howto/regex.html>
2. The Go Programming Language Specification, section "Notation", <https://go.dev/ref/spec>
3. Pete Jinks: "BNF/EBNF variants", with a section on the history, University of Manchester, <https://www.cs.man.ac.uk/~pjj/bnf/bnf.html>
4. Go documentation, "Organizing a Go module", <https://go.dev/doc/modules/layout>
5. Association for Computing Machinery: "ACM Turing Award Honors Innovators Who Shaped the Foundations of Programming Language Compilers and Algorithms", 2020, <https://awards.acm.org/about/2020-turing>
6. Alan M. Turing: "On Computable Numbers, with an Application to the Entscheidungsproblem", 1936, sections 1, 6 and 8, <https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf>
7. Liesbeth De Mol: "Turing Machines", Stanford Encyclopedia of Philosophy, <https://plato.stanford.edu/archives/sum2024/entries/turing-machine/>
8. David Barina: "Improved verification limit for the convergence of the Collatz conjecture", The Journal of Supercomputing 81, article 810, 2025, <https://link.springer.com/article/10.1007/s11227-025-07337-0>
9. Joel David Hamkins, Theodor Nenu: "Did Turing prove the undecidability of the halting problem?", 2024, <https://arxiv.org/abs/2407.00680>
10. Christopher Strachey: "An impossible program", letter in The Computer Journal, 1965, page 313, <https://cs.tau.ac.il/~nachumd/term/The%20Computer%20Journal-1965-Strachey-313.pdf>

The friends, their visit and all notes are invented.
