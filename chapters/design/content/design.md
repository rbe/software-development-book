# Software design: modules, coupling, contracts

**Learning goal:** After this chapter you can divide a program so that a foreseeable change touches only one part, and justify the cut in technical terms.

**Prerequisites:** chapters @types, @styles, @login and @clean-code, and the package `importer` from chapter @coding-with-ai. You need Go, Python, Rust and `make`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4 and Rust 1.93.1. The answer in part D of the exercise is real: `claude-haiku-5-5`, a small rented model of Anthropic, got the request once on 31 December 2026. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand.

## One small change, eleven files: why design matters

Tove runs the open-air cinema behind the old gasworks. A ticket has cost 8 euros for years. This summer it will cost 8.50, and Tove, who wrote the ticket program, sets aside ten minutes.

The price is in the settings. It is also in the web form, in the receipt, in the evening report and in the group discount. Every one of them knows that a price is a whole number of euros. The database has a column for whole numbers. The till adds them up without a point. After eleven files and two evenings, everything is right.

On the third evening it rains. The show is called off, everybody gets their money back, and the program pays out 8 euros. That was the twelfth file.

No line in this program was badly written. The fault lies between the files: twelve places had to know how a price is stored, and nobody had a list. **Software design** decides which part of a program knows what. Good borders let you change one part without having the rest in your head. The narrower they are, the less anybody has to read before a change and check after it, and it makes no difference whether that is you, on a tired evening, or an AI.

### Count for yourself

Chapter @coding-with-ai left you with a question: what happens if `Note` gets a fourth field? Try it in your folder. Add a line for the time of day in `importer/importer.go`, below `Date`:

```go
	Time  string // like 19:00, or "" if there is none
```

Write down which files will complain. Then ask the compiler:

```console {os=all}
$ go build ./importer
# example.org/aimee/importer
importer/csv.go:42:60: too few values in struct literal of type Note
importer/ics.go:65:72: too few values in struct literal of type Note
```

`markdown.go` creates notes too and says nothing. The difference is in the way the notes are written down:

```go
note := Note{value("date"), value("title"), value("text")}
note := Note{Date: value("date"), Title: value("title"), Text: value("text")}
```

The first line knows how many fields there are and in which order. The second knows only the names of those it fills. Both work today, and a new field breaks only the first. Take the new line out again.

### Write one rule yourself

Both lines of Aimee come together in this chapter: the service from chapter @login and the importers. Before you copy our version, build one piece of it. What may a title look like? In your folder, two places know the answer:

```console {os="Linux, macOS"}
$ grep -n maxTitle api/api.go web/pages.go
api/api.go:55:	maxTitle = 200      // characters
api/api.go:114:	if err != nil || title == "" || utf8.RuneCountInString(title) > maxTitle {
web/pages.go:20:	maxTitle = 200       // characters
web/pages.go:82:	if n := utf8.RuneCountInString(title); n == 0 || n > maxTitle || !utf8.ValidString(title+text) {
```

They do not even agree: only one of them asks whether the title is valid UTF-8. In the new state, one function decides for both. Commit your work, make a branch, and copy just two files, `document.go` and `document_test.go`, from the folder `design/document` of [software-development-examples](https://github.com/rbe/software-development-examples) into a new folder `document`. Beside them, write `name.go`, with the line `package document` and this function (15 minutes):

```go {file=document/name.go}
// CleanTitle checks a title that comes from outside and returns it in one line, without extra spaces.
func CleanTitle(title string) (string, error) {
```

1. Line breaks and several spaces in a row become one space. At both ends there is none.
2. A title has 1 to 200 characters. Letters count, not bytes.
3. A title that is not valid UTF-8 is refused.
4. The text of the error is for the person who typed the title, so it says what is allowed.

```console {os=all}
$ git switch -c design
$ go test ./document
```

The test begins with `undefined: CleanTitle` and is your judge. If "é" two hundred times is refused, you have counted bytes. When it is green, commit your file. Then compare:

<details>
<summary>Our version</summary>

```go {file=document/name.go}
	title = strings.Join(strings.Fields(title), " ")
	if n := utf8.RuneCountInString(title); n == 0 || n > maxTitle || !utf8.ValidString(title) {
		return "", fmt.Errorf("a note needs a title of up to %d characters", maxTitle)
	}
	return title, nil
```

</details>

### The new state

Now the rest, in the four steps from section @copy-a-new-state-and-keep-your-own. Your commit and your branch are there already. Take away what has become unnecessary (you will see why), and copy the content of the folder `design` over your `aimee`:

```console {os=all}
$ git rm -r index store/text.go
$ git diff --stat
$ git status --short
```

`git diff document/name.go` shows how your function differs from ours. Your own target `check` has to go back into the `Makefile`. `importer/name.go` now only calls `document.FileName`. If you kept a `FileName` of your own in chapter @coding-with-ai, it is in your last commit. **What changed**, in reading order:

| File | What it does |
|---|---|
| `document/document.go` | new, 94 lines: the way of a note from its name to a hit |
| `search/search.go` | new, 89 lines: puts hits in order and cuts out the excerpt, which the store did before |
| `store/search.go` | finds what matches, and says nothing about the order any more |
| `api/api.go`, `web/pages.go` | ask the two packages above, and have lost their own limits |

Then `make` and `make test`, and commit. Aimee gives the same answers as before. What has changed is who knows what.

## Coupling and cohesion

What you have just measured has a name. **Coupling** says how strongly two parts of a program depend on each other. The book "Structured Design" by Edward Yourdon and Larry Constantine makes it something you can ask: how much must we know of module B in order to understand module A [1]? Constantine had developed the idea in the mid-1960s and published it in 1968 [2].

Coupling comes in several strengths. In Aimee you can find them all:

| A knows of B | Example | What breaks it |
|---|---|---|
| its inside | a page sends SQL to the tables of the store | every change inside |
| the order of its fields | `Note{"", "Ladder", ""}` | a new field |
| its names | `importer.Import(name, data)` | a new name or type |
| only a common form | `aimee-import` writes text files, `aimeed` reads them | a new form of the files |

Further down in the table, less can go wrong. `aimee-import` and `aimeed` never call each other, and you can stop one while the other runs.

In the first three rows, a compiler helps. The most expensive coupling stands in no line of code, because two places know the same thing without knowing of each other. Until this chapter, Aimee made a file name out of a title in two packages. This is what they made of "Everything that has to go to the holiday home before we leave":

```text
store:     2026-12-29-everything-that-has-to-go-to-the-holiday-home-befo.txt
importer:  2026-12-29-everything-that-has-to-go-to-the-holiday-home-before-we-leav.txt
```

One cut off after 50 characters, the other after 60. The same note, entered once by hand and once through an import, would have been in Aimee twice. Nobody had decided that. Now both ask the same function, `document.FileName`.

**Cohesion** looks inside: how closely do the things in one module belong together [1]? A quick test is to describe the module in one sentence. "Reads calendar files" is cohesive. "Reads calendar files, checks passwords and rounds numbers" is a drawer for leftovers, and such drawers often carry the name `utils`. Everybody needs something from them, so everything becomes coupled to them.

You want low coupling and high cohesion: what changes together stands together. Neither can be driven to the end. Without any coupling, the parts do not form a program. And one single file with everything in it has no coupling to other files at all.

> **Remember:** The compiler shows you who uses a name. Nobody shows you who else knows a rule. Give each rule one home.

## Modules and information hiding

A **module** is a part of a program with a border: on the outside what others may use, on the inside the rest. In Go it is a package, in Python a file or a folder of files, in Rust a `mod`. (Go also calls the whole of Aimee a "module", the thing with the `go.mod`. In this chapter we mean the packages.)

Where should the borders run? The obvious answer is to follow the steps of the program: one module reads, one calculates, one prints. In 1972, David Parnas compared this with another cut, using a small program that builds an index of lines of text. In the version cut by steps, every module knew how the lines are stored. A change of the storage would touch all of them. In the other version, one module knew it. Parnas' advice is to begin "with a list of difficult design decisions or design decisions which are likely to change" [3], and to give each decision a module that hides it from the others. This is **information hiding**.

Hiding has nothing to do with secrecy. Everybody may read the code. They may only not rely on it.

What the outside sees instead is an **abstraction**: a description that keeps what matters to the user and leaves out the rest. For Tove's program, a price could be something you can multiply and print:

```python {file=parts/price.py}
class Price:
    def __init__(self, text):
        euros, _, cents = text.partition(".")
        self._cents = int(euros) * 100 + int(cents.ljust(2, "0"))

    def times(self, number):
        total = self._cents * number
        return f"{total // 100}.{total % 100:02}"
```

Whether it counts in euros or in cents, one class knows. But will the others respect it? Predict both outputs:

```python {file=parts/price.py}
ticket = Price("8.50")
print("Three tickets:", ticket.times(3))

ticket._cents = 8  # somebody outside remembers whole euros
print("Three tickets:", ticket.times(3))
```

```console {os=all}
$ python3 parts/price.py
Three tickets: 25.50
Three tickets: 0.24
```

In Python, the underscore in front of `_cents` is a request: internal use, please keep out [4]. Nobody enforces it. `price.rs` does the same in Rust, with the class in a module and the field without the word `pub`. There, the last assignment does not get through:

```console {os=all}
$ rustc --edition 2024 parts/price.rs
error[E0616]: field `cents` of struct `Price` is private
  --> parts/price.rs:22:12
   |
22 |     ticket.cents = 8;
   |            ^^^^^ private field
```

| | Visible outside | Hidden | Who enforces it |
|---|---|---|---|
| Python | every name | by agreement: `_name` | nobody |
| Go | names with a capital letter | all others, outside of the package [5] | the compiler |
| Rust | what is marked `pub` | everything else, outside of its module [6] | the compiler |

A compiler can guard names. It cannot tell whether the visible part gives too much away. A public function `CentsAsInteger()` would be perfectly legal, and Tove would be back where the story began.

## Separation of concerns

In 1974, Edsger Dijkstra described how to think about something difficult: look at one aspect at a time, and know that you are leaving the others aside for now. Dijkstra called this "the separation of concerns" [7]. **Separation of concerns** means that a program follows this way of thinking: each part deals with one question.

Until now, `store.Search` answered three. Which documents match? Which comes first? Which line of the text is shown? To see whether the order was right, you needed a database, and its hits were of the type `api.Hit`. The store, of all things, knew what the JSON for foreign programs looks like.

Now `store.Matches` answers the first question, and the new package `search` the other two:

```go {file=search/search.go}
func Find(source Source, text string) ([]Hit, error) {
	node, err := query.Parse(text)
	if err != nil {
		return nil, err
	}
	matches, err := source.Matches(node)
	if err != nil {
		return nil, err
	}
	hits := rank(matches, query.Wanted(node))
	return hits[:min(len(hits), most)], nil
}
```

Understand the query, find what matches, put it in order, keep the first hundred. Page and interface each used to do this themselves, and each had its own limit of 100. `rank` receives numbers and returns hits, so it is a pure function in the sense of chapter @styles.

`Source` is an interface with one method:

```go {file=search/search.go}
// Source is where the documents are.
type Source interface {
	Matches(node query.Node) (store.Matches, error)
}
```

The proof that the concerns are separate is in `search_test.go`. There, a type of a few lines takes the place of the database and always "finds" the same three documents. The tests check the order without a file and without SQL. If a part cannot be tried without starting half of the program, the cut is in the wrong place.

The separation costs something: `Matches` has to hand over numbers that used to stay in the store, the share of each word and how many documents have it. Every border needs something that crosses it. If that something becomes larger than what it hides, leave the two together.

## The law of Demeter: talk only to neighbors

The search page is to show how many notes there are. The page has a store, the store has a database, and the database can count. So somebody writes in the package `web`:

```go
s.store.db.QueryRow("SELECT count(*) FROM documents")
```

Predict what Go says, then put the line into the function `search` in `web/pages.go`:

```console {os=all}
$ go build ./web
# example.org/aimee/web
web/pages.go:38:10: s.store.db undefined (cannot refer to unexported field db)
```

A colleague in a hurry, or an AI that has been told to make the message disappear, adds a method `DB()` to the store that returns the database. It compiles. From this day on, the page knows that there is a table `documents`, and the store cannot rename it any more.

The **law of Demeter** forbids such chains. It comes from the Demeter project at Northeastern University in Boston, and Karl Lieberherr, Ian Holland and Arthur Riel published it in 1988 [8]. A function should call methods only on

- the object to which it belongs, and the fields of that object,
- the values it was given,
- and those it has made itself.

`s.store` is a neighbor. `s.store.db` is the neighbor's neighbor. Instead of asking for the database and doing the work yourself, ask the store for the result. It already has a method for it: `s.store.Len()`.

"Law" is a big word for a rule of thumb. The authors themselves name the price: there will be more methods, and more arguments for them [8]. And counting the dots does not help. `hits[0].Title` reads a value that was made to be read, and `strings.TrimSpace(line)` asks nobody for a stranger. The question is whether you walk through objects whose inside is none of your business.

Remove the line from `pages.go` before you go on.

## Command-query separation: ask or command

`parts/tray.py` files four notes from a tray. Before that, it makes sure that none is empty:

```python {file=parts/tray.py}
    def next(self):
        return self.notes.pop(0)


tray = Tray(["Ladder", "Valve", "Hedge", "Bin day"])
while tray.notes:
    assert tray.next() != "", "a note is empty"
    print("Filed:", tray.next())
```

`pop(0)` takes the first element out and returns it. What will be printed?

```console {os=all}
$ python3 parts/tray.py
Filed: Valve
Filed: Bin day
```

Half of the notes are gone, and the line that lost them is the one that was there for safety. Now with the option `-O`, with which Python leaves out every `assert` [9]:

```console {os=all}
$ python3 -O parts/tray.py
Filed: Ladder
Filed: Valve
Filed: Hedge
Filed: Bin day
```

Without the check, the program is right. A `print` added while looking for a mistake would do the same damage: whoever looks changes what there is to see.

The cause is a method that answers and acts at once. **Command-query separation** demands a decision: a *query* returns something and changes nothing, a *command* changes something and returns nothing. The principle comes from Bertrand Meyer, who built it into the libraries of the language Eiffel, and puts it like this: "Asking a question shouldn't change the answer" [10].

`tray_fixed.py` has two methods, and looking is free:

```python {file=parts/tray_fixed.py}
    def first(self):
        return self.notes[0]

    def drop_first(self):
        del self.notes[0]
```

With and without `-O`, it files all four. Aimee's new type `Document`, which you will meet in a moment, follows the same rule: `Title()`, `Text()` and `State()` answer, `Read`, `Index` and `Fail` act.

Two methods of Aimee break the rule, for the same reason. `take` in `web/limit.go` counts an attempt to log in and says at once whether it is allowed. If it were two steps, a hundred guesses could ask at the same moment and all hear "yes" before the first is counted. That is the race of chapter @concurrency. `store.Add` returns the name that it has found for a new note, because between "which name is free?" and "take it" somebody else could take it. Martin Fowler, too, breaks the principle for `pop` on a stack [11]. Whatever both acts and answers should at least have a name that sounds like an action. `next` sounded harmless.

## Design by contract: preconditions and invariants

`store.Put` stores a document. What if its words have not been counted yet? The database would accept it. The note would be there, and no search for one of its words would ever find it. There would be no error either, only somebody who wonders in November where the note from May is.

Whose job is it to prevent this? If everybody relies on everybody else, nobody checks. If everybody checks everything, half of the program consists of doubt. Meyer's answer is **design by contract**: caller and function have a contract, as two companies do. Each has duties, and each may rely on the other's.

| `store.Put(d)` | Duty | May rely on |
|---|---|---|
| Caller | hands over a document that is indexed | afterwards it is searchable, or it has failed and says why |
| `Put` | stores everything or nothing, and sets the state | the words are counted |

What must hold before the call is the **precondition**. What the function promises for afterwards is the **postcondition**. The comment above `Put` states both. The contract also says who has to repair what: "A precondition violation indicates a bug in the client (caller)", and "A postcondition violation is a bug in the supplier (routine)" [12].

The third part holds between the calls. An **invariant** is a statement about an object that is true whenever somebody from outside looks at it. `Document` has one, at the end of its comment:

```go {file=document/document.go}
// Document is one version of a note. Only the methods below change it.
//
// Always true: it has a Problem exactly if it has failed,
// and Counts only from Indexed on.
type Document struct {
	name        string
	state       State
	title, text string
	counts      map[string]int
	problem     error
}
```

All fields begin with a small letter. Information hiding makes the invariant possible: if every package could set `state`, nobody could promise anything about it.

### Written down or enforced?

Eiffel has words for all three parts and checks them while the program runs. The languages of this book offer less:

| | What there is | Its limit |
|---|---|---|
| Python | `assert condition, "message"` | gone with `-O`, so never for input from outside |
| Rust | `assert!`, and types that rule out wrong values | a check at run time stops with a panic |
| Go | `if` and `panic` | on purpose no `assert`: programmers would use it instead of proper error handling [13] |

The Go project has a point: a service should not fall over because somebody typed nonsense. So keep two cases apart.

**A stranger makes a mistake.** The title of a note comes from a form or from a foreign program. Nobody there has signed a contract. `document.CleanTitle` checks it and returns an error, page and interface both call it at the border, and the visitor reads what is wrong.

**The program makes a mistake.** A document reaches the store without its words. No visitor can cause that, only we can. Then `write`, which `Put` calls, stops:

```go {file=store/store.go}
	if d.State() != document.Indexed {
		panic(fmt.Sprintf("store: document %s is %s and not indexed", d.Name(), d.State()))
	}
```

A panic is harsh. In the part of `aimeed` that reads the folder, it ends the whole service. In a web request it ends only this request, because Go's HTTP server catches it and writes it to the log [14]. We accept the first, because the fault then shows up at the first start on our desk and not in November.

Meyer goes further and says that a function should not test its own precondition a second time in its body, which is the opposite of "defensive programming" [12]. In Eiffel, the language can do the checking. In Go we do it once, at the one place through which every document passes.

A contract has a limit: it says whether the program does what was agreed. It does not say whether the agreement was sensible. A login that asks for the place of birth can keep every contract and is still open to all school friends. The list of the most common weaknesses in web applications calls this "insecure design", and correct programming does not cure it. The chapter ["Web Applications and OWASP"](https://github.com/rbe/security-book/blob/main/chapters/owasp/content/owasp.md) of the Security Book advises writing down, next to each requirement, what must *not* be possible. Aimee's version of such a sentence is: no document that skipped a step may ever be stored.

## State machines

"Skipped a step" assumes that there are steps. Between a file in the folder and a hit on the page, a document is only partly finished, and each part of Aimee used to have its own idea of how far it had come. Now there is one list:

```go {file=document/document.go}
const (
	New        State = "new"        // only its name is known
	Read       State = "read"       // its text is here
	Indexed    State = "indexed"    // its words are counted
	Searchable State = "searchable" // it is stored, and searches find it
	Failed     State = "failed"     // it goes no further, and Problem says why
)
```

A **state machine** consists of a fixed number of states and the steps that are allowed between them. A traffic light is one: from green there is a way to yellow and none to red. The drawing for a document has six arrows:

![Four boxes in a row: new, read, indexed, searchable, joined by the steps Read, Index and Stored. From the first three, a red arrow Fail leads down to the box failed. No arrow leaves searchable or failed.](../images/states.svg)
*Figure: What matters most is what is missing: no arrow from "new" to "searchable", and none that leads out of "failed".*

In the program, the drawing is a map:

```go {file=document/document.go}
// next holds every allowed step. Searchable and Failed are ends:
// a changed file is a new Document.
var next = map[State][]State{
	New:     {Read, Failed},
	Read:    {Indexed, Failed},
	Indexed: {Searchable, Failed},
}
```

Only one function changes the state, and it looks at the map first:

```go {file=document/document.go}
func (d *Document) moveTo(state State) {
	if !slices.Contains(next[d.state], state) {
		panic(fmt.Sprintf("document %s: no way from %s to %s", d.name, d.state, state))
	}
	d.state = state
}
```

Each step of a document calls it. Its precondition is therefore checked without another line:

```go {file=document/document.go}
// Index counts the words of title and text. The document must be read.
func (d *Document) Index() {
	d.moveTo(Indexed)
	d.counts = map[string]int{}
	for _, word := range query.Split(d.title + "\n" + d.text) {
		d.counts[word]++
	}
}
```

Compare this with three fields `isRead`, `isIndexed` and `hasFailed`. Three yes-or-no fields allow eight combinations, among them nonsense such as "indexed but not read". Each new field doubles the number, and nothing in the program says which ones are allowed.

A small machine can be tested completely. Five states times four steps are twenty cases. `TestOnlyAllowedSteps` tries them all: six must succeed, and fourteen must be refused without changing the document.

### In Rust, the compiler keeps the list

Rust can go one step further. An `enum` gives each state exactly the data that belongs to it:

```rust {file=parts/states.rs}
enum Document {
    New { name: String },
    Read { name: String, text: String },
    Indexed { name: String, words: usize },
    Failed { name: String, reason: String },
}
```

A new document does not have an empty text, it has none. Asking for it does not compile. In the program, change `Failed { name, reason: error.to_string() }` to `Failed { name }`, so that a document fails without a reason:

```console {os=all}
$ rustc --edition 2024 parts/states.rs
error[E0063]: missing field `reason` in initializer of `Document`
  --> parts/states.rs:15:27
   |
15 |             Err(error) => Failed { name },
   |                           ^^^^^^ missing `reason`
```

In Go, `Fail` checks this invariant while the program runs. Here a program that breaks it cannot be built. This is the sum type of chapter @types doing design work. Go and Python do not have it in this form, so there the map and the tests do the job.

## Where to cut Aimee

Now put it all together. The method fits on a slip of paper:

1. List the changes that you foresee. Guess, but guess in writing.
2. Give each one a home, one module that knows the decision.
3. Draw the arrows: who uses whom? They should lead to the parts that need to know the least about the rest, and never in a circle.
4. Check it with a real change.

For Aimee, the list looked like this. The files are those of the program, without tests:

| Change | Before | Now |
|---|---|---|
| show at most 20 hits | `api/api.go`, `web/pages.go` | `search/search.go` |
| a word in the title counts more | `store/search.go`, `index/index.go` | `search/search.go` |
| longer file names | `store/text.go`, `importer/name.go` | `document/name.go` |

![At the top aimeed and aimee-import. Below aimeed: web, api, reader and watch; below aimee-import: importer. web and api use search and store, search uses store. store, reader and importer use document, and document uses query. A red dashed arrow from store up to api is crossed out.](../images/borders.svg)
*Figure: All arrows lead down. The red one led up: the database knew the JSON. Left out are the direct ways of `aimeed` to the store and of the upper parts to `document` and `query`, and the small program `aimee-query`.*

You do not have to believe the figure. `go list` prints what a package imports:

```console {os="Linux, macOS"}
$ go list -f '{{join .Imports "\n"}}' ./store | grep aimee
example.org/aimee/document
example.org/aimee/query
```

Before this chapter, `example.org/aimee/api` was in this list. Go refuses circles between packages, but an arrow that merely points the wrong way is allowed. For that you need eyes, or a test. `test.py` in the examples checks every arrow.

What happened to `index`, the search in memory from chapter @concurrency? Only the tests of the store still used it, to compare answers. `query.Match` can do that in a loop of a few lines, and a second copy of the ranking would have been a second home for the same rule. So it went.

### What we did not do

There were more ideas on the slip: an interface around every package, a central place for all messages, a package of its own for the excerpts. We left them out, because no change on our list needs them. Each border costs a jump while reading and a type that crosses it. Cut where you expect a change, and wait with the rest until it comes. The next chapters will find reasons for some of it.

We tried the second change of the table before this chapter was finished. The program needed one file, as planned. But a test of `api` failed: it had been comparing the exact score, although the interface only passes it on. Tests are coupled to what they mention, too.

> **Tip:** If an AI is to change something, name the one package it may touch and give it the comments of the packages around it. `git diff --stat` shows whether it stayed inside. A change that has to leave the package tells you something about the task, or about your borders.

## Exercise: predict, change, count

You need the new state on its own branch, with everything committed, and the folder `collection`.

**Part A: predict (15 minutes).** Which files must change? Write them down before you search. Leave the tests out.

1. The excerpt of a hit may have 300 characters.
2. A title may have 300 characters.
3. A calendar entry brings its time of day along, and a search for `19:00` finds it.

**Part B: build it in (30 minutes).** Make a user and start the service as in chapter @login, and search for `river`:

```console {os="Linux, macOS"}
$ make
$ bin/aimeed user noor
$ AIMEE_NOTES=collection bin/aimeed
```

"Bank" comes before "Beer garden by the river", which has the word in its title. Change this: if at least one of the wanted words is in the title, the score counts double. Predict the files, write a test, make the change, and compare with `git diff --stat`.

**Part C: a forbidden step (15 minutes).** Delete the line `d.Index()` in `cmd/aimeed/main.go`. Predict: does it compile? What do the tests say? What happens at the start, and what would have happened without the state machine? Use a new database, so that all notes are read again:

```console {os="Linux, macOS"}
$ make
$ AIMEE_DB=other.db AIMEE_NOTES=collection bin/aimeed
```

**Part D: the narrow view (15 minutes).** Give an AI only `search/search.go` and the output of `go doc -all ./store`, and ask for the change of part B. Does it ask for more, or say what it could not see? Which of your borders does the answer respect? Then run it.

<details>
<summary>Hints for the solution</summary>

**Part A.** 1: only `search/search.go`, the constant `longest`. 2: `document/name.go`, and `web/templates/new.html`, where the browser has a `maxlength="200"` of its own. The rule has two homes because one of them is on somebody else's computer. 3: only `importer/ics.go`. The time goes into the first line of the text, where the search finds it. A field of its own is worth its price once something calculates with the time.

**Part B.** In `score` in `search/search.go`, before `return sum`:

```go
	if hasOne(match.Title, words) {
		sum *= 2
	}
```

**Part C.** It compiles, and `make test` is green: no test starts `aimeed` itself. The start ends with a message that begins like this:

```text
panic: store: document 2026-01-06-heating.txt is read and not indexed
```

Without the state machine, Aimee would have reported 40 stored notes, and `river` would have found none of them. If you want to know before the start, `cmd/aimeed` needs a test.

**Part D.** This is what `claude-haiku-5-5` answered to us, shortened:

```text
Only `score` in `search/search.go` changes. [...] `hasOne` already does this
check for an excerpt line, so it is reused for the title. [...]
- [...] I did not read the `query` package, so I have not checked how `Split`
  normalizes case or punctuation.
- [...] The `store` documentation does not say whether `Matches` fills `Title`
  for every match, so this assumes it does, as `rank` already does.
- No test was run. I read only the two files you named.
```

The three new lines are the same as ours. We put its `score` in, all tests stay green, and "Beer garden by the river" moves up. One file of 89 lines and one page of descriptions were enough for it. What is missing is a test: the answer does not propose one. The doubt about `Title` is useful too, because it points at a gap in *our* contract. The comment above `Matches` should say that every match carries its whole note.

</details>

### How to check your solution

- Part B: `git diff --stat` names `search/search.go`, your test, and nothing else. The search for `river` now shows "Beer garden by the river" first. `make test` is green.
- Counter-check: take the `if` out again. Your new test must fail.
- Part C: put the line back, and the start reports `Stored in other.db: 40 notes`.
- Part D: the answer changes `search/search.go` and nothing else, and passes the test that you wrote for part B.
- `git restore .` brings back what you do not want to keep.

## Summary

- Coupling is what one part has to know about another. Cohesion is how well the things in one part belong together.
- The most dangerous coupling is a rule with two homes, because no tool shows it.
- Hide decisions that are likely to change, one per module. The abstraction outside stays the same when the inside changes.
- Talk to neighbors, not to the neighbors' neighbors.
- Ask or command. Break this rule only where the two must not be separated, and give the thing a name that sounds like an action.
- A contract says who is responsible: the caller for the precondition, the function for the postcondition, and the methods together for the invariant.
- Mistakes of strangers get an error message. Mistakes of the program stop the program.
- A state machine lists what is allowed. Everything else is refused.

Tove's program now has a type `Price`, and one file knows about cents. Next summer a ticket will cost 9 euros, and it will take the ten minutes.

### Review questions

1. Two packages contain the same constant, 200. When is this coupling, and when is it chance?
2. A colleague cuts a program into `input.py`, `processing.py` and `output.py`. What would Parnas ask?
3. Why is `assert tray.next() != ""` wrong even if no note is ever empty?
4. `Put` receives a document whose name already belongs to another note. Is this a broken precondition?
5. An AI proposes the fields `is_sent`, `is_paid` and `is_cancelled` for an order. What do you suggest instead, and why?

<details>
<summary>Answers</summary>

1. It is coupling if both must change together, because they stand for the same rule. If one limits titles and the other excerpts, it is chance, and a common constant would only tie them together.
2. Which decisions are likely to change, and which file hides each one. If all three know what a record looks like, every change of the record touches all three.
3. The check itself takes a note away. With `-O` the program behaves differently than without.
4. No. The caller cannot know it in advance, and a different note could arrive between question and call. `Put` names this case in its postcondition: the document has failed, and the error is `fs.ErrExist`.
5. One field `state` and a list of allowed steps. Three yes-or-no fields allow eight combinations, among them "cancelled, unpaid and sent". The list forces somebody to decide what is allowed.

</details>

### New terms

module, abstraction, information hiding, coupling, cohesion, separation of concerns, law of Demeter, command-query separation, design by contract, precondition, postcondition, invariant, state machine. Short explanations are in the glossary (chapter @glossary).

### What comes next

One doubt is left. The pages in `web` search, show and add notes, and for that they hold the whole store in their hands. The same line of code that shows a note could delete it, and no border of this chapter would object. How narrow should a border be, and what does it cost to draw it there? Chapter @solid has five questions for that, and a price for each answer.

## Sources {-}

1. Edward Yourdon and Larry L. Constantine: "Structured Design", 1979, definitions of coupling and cohesion, quoted by Tom Verhoeff, <https://wstomv.win.tue.nl/quotes/structured-design.html>
2. IEEE Computer Society, "Computer Pioneers": "Larry L. Constantine", <https://history.computer.org/pioneers/pdfs/C/Constantine.pdf>
3. David L. Parnas: "On the Criteria To Be Used in Decomposing Systems into Modules", Communications of the ACM 15 (12), December 1972, <https://www.laputan.org/pub/papers/p1053-parnas.pdf>
4. Python, PEP 8, "Style Guide for Python Code", section "Descriptive: Naming Styles", <https://peps.python.org/pep-0008/>
5. The Go Programming Language Specification, "Exported identifiers", <https://go.dev/ref/spec#Exported_identifiers>
6. The Rust Reference, "Visibility and privacy", <https://doc.rust-lang.org/reference/visibility-and-privacy.html>
7. Edsger W. Dijkstra: "On the role of scientific thought" (EWD447), 30 August 1974, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD447.html>
8. Karl Lieberherr, Ian Holland and Arthur Riel: "Object-Oriented Programming: An Objective Sense of Style", OOPSLA '88, September 1988, <https://www2.ccs.neu.edu/research/demeter/papers/law-of-demeter/oopsla88-law-of-demeter.pdf>
9. The Python Language Reference, "The assert statement", <https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement>
10. Bertrand Meyer: "Principles of Library Design: The Eiffel Experience", slides, 2003, <https://conferences.mpi-inf.mpg.de/adfocs-03/Slides/Meyer_1.pdf>
11. Martin Fowler: "CommandQuerySeparation", 5 December 2005, <https://martinfowler.com/bliki/CommandQuerySeparation.html>
12. Bertrand Meyer: "Applying 'Design by Contract'", Computer (IEEE), October 1992, <https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf>
13. Go, "Frequently Asked Questions", "Why does Go not have assertions?", <https://go.dev/doc/faq#assertions>
14. Go, package net/http, type `Handler`, <https://pkg.go.dev/net/http#Handler>

Tove and the open-air cinema are invented.
