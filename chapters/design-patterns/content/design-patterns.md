# Design patterns: solutions with names

**Learning goal:** After this chapter you can recognize and name common design patterns in code and decide whether one helps here or only gets in the way.

**Prerequisites:** chapters @styles, @query-language, @design and @solid. You need Go, Python, Rust and `make`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4 and Rust 1.93.1. The new pages were tested by programs that send the same requests as a browser, so the changed line in `search.js` was not run. The answers in part D of the exercise are real: `claude-haiku-5-5`, a small rented model of Anthropic, got each request once on 31 December 2026. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand.

## Solved before: what a pattern is, and what it is not

A small toy museum lends its puzzles and wooden trains to other museums. The program for it was written by two volunteers, Oda and Femi, in the evenings. Oda has had an idea and writes to Femi:

"You know the part that lends a toy? I would build a second one around it. It has the same method, so nobody notices the difference. When somebody calls it, it first passes the call on to the real one, and then it writes a line into a file, who took what. The real one stays as it is and knows nothing about the file. And if we want to know how long it takes, we put a third one around the second."

Femi's answer arrives a minute later: "A decorator. Fine, go ahead."

Oda had found something that others had found before, and they gave it a name. A **design pattern** is a proven solution for a problem of design that keeps returning. Its description has four parts: the name, the problem, the arrangement that solves it, and what it costs. It contains no finished code, and there is nothing to install. You write it anew each time, to fit your program.

The idea comes from buildings. In 1977 the architect Christopher Alexander and several colleagues published "A Pattern Language", a book with more than 250 patterns for towns, houses and rooms [1]. Alexander wanted the people who live in a house to be able to design it. Ten years later Kent Beck and Ward Cunningham carried this over to software. They wrote five patterns for the windows of Smalltalk programs, with names such as "Few Panes Per Window", and gave them to specialists who knew their own subject but not Smalltalk's way of building windows. After a day, the group had designed quite reasonable ones [2].

The best-known catalog appeared in 1994: "Design Patterns" by Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides, with 23 patterns in three groups: for creating objects, for connecting them, and for their behavior [3]. A year before, they had described what they were after: "Design patterns identify, name, and abstract common themes in object-oriented design" [4]. Among the uses they listed, a common vocabulary came up early. That is what happened between Oda and Femi.

Without an Oda to talk to, a name is still an address: under "decorator" you find the experience of thousands of others, including the regrets. And whoever knows the names recognizes an abstract factory when an AI has built one, and can ask what for.

And Alexander? In 1996 the architect spoke at a conference on object-oriented programming, polite and skeptical. The format was neat, and useful for communication. But a pattern language was supposed to make whole things that are good for people, and of that Alexander had not seen much in software [5]. The doubt is healthy: a program made of patterns is not good because of it.

### Twelve patterns, and what each one hides

Chapter @design measured a design by its coupling: how much does one part have to know about another? Every pattern here takes a piece of knowledge away from somebody. So for each one, ask *who no longer has to know what*:

| Pattern | Who need not know what | In Aimee |
|---|---|---|
| factory | the caller: which importer reads this file | new |
| dependency injection | the store: where the time comes from | new |
| adapter | each side: what the other one looks like | new, small |
| facade | the pages: that a parser, a store and an order exist | was there |
| decorator | the search: that somebody measures it | new |
| proxy | the page: whether a login was checked | was there |
| composite | the program: whether a query is one word or a tree | was there |
| strategy | the pages: how the hits are found and ordered | new |
| observer | the watcher: who wants to hear about a new note | was there |
| iterator | the loop: how and when the files are read | example |
| visitor | the nodes: which questions are asked about them | new |
| command | the button: what exactly it takes back | new |

Eleven of them are in the catalog, the factory even in two forms. Dependency injection came later.

"Was there" means that you wrote it in earlier chapters without knowing a name. Patterns are found in programs first, and only then written into books.

### Write one before you know its name

One of the twelve you can build now, before its section gives it away. In your `importer/importer.go`, the three cases of the `switch` do not look alike. A calendar and a table give many notes, `Markdown` gives one, and so its case needs six lines where the others need one. Commit your work and make a branch. Then replace the six lines by a single one that has the same form as the others:

```go
	case ".md":
		notes, err = one(Markdown)(text)
```

`one` does not exist yet. It takes a function that returns one note, and gives back a function that returns many. Write it at the end of the file (15 minutes):

```go {file=importer/importer.go}
func one(read func(string) (Note, error)) func(string) ([]Note, error) {
```

1. The new function calls `read` with its text.
2. If `read` reports an error, it passes this on and returns no notes.
3. A note without a title is an error too: `no title and no text`.
4. Otherwise it returns a list with this one note.

The test exists already, because the behavior is to stay the same. First comes `undefined: one`, and at the end `ok`:

```console {os=all}
$ git switch -c patterns
$ go test ./importer
```

For the counter-check, leave out the third rule: `TestImportRefuses` complains about `empty.md`. Commit your function. [The section on the adapter](#adapter-make-it-fit) shows ours, and what this is called.

### Get the new state

Commit and branch are done, so copy the content of the folder `design-patterns` from [software-development-examples](https://github.com/rbe/software-development-examples) over your `aimee`. Nothing has moved. Then look, as in section @copy-a-new-state-and-keep-your-own:

```console {os=all}
$ git diff --stat
$ git status --short
```

`git diff importer/importer.go` has your `one` in it. **What changed**, in reading order:

| File | What it does |
|---|---|
| `importer/importer.go` | the `switch` is gone, a map of formats has taken its place |
| `search/ways.go` | new, 55 lines: two ways to search, and a stopwatch around them |
| `query/visit.go` | new, 32 lines: the form that every question to the tree fills in |
| `web/undo.go` | new, 83 lines: delete a note and bring it back |
| `cmd/aimeed/main.go` | puts ways, stopwatch and clock together |

Then `make` and `make test`, and when everything is green, commit.

## Creating: factory and dependency injection

### Factory: who chooses?

**The problem.** `importer.Import` chooses with a `switch` who reads a file. Chapter @solid left it alone, because three cases fit on one screen. Now there is news: in chapter @other-peoples-code Aimee is going to read PDF. A PDF is not text, but `Import` turned every file into text before it looked at the ending. The choice has to come first.

A **factory** is the one place that decides which thing is made or chosen. Whoever uses the thing does not know the decision:

```go {file=importer/importer.go}
// A format turns the content of a file into notes.
type format func(data []byte) ([]Note, error)

// formats has the format for each ending. A new kind of file needs one more line.
var formats = map[string]format{
	".md":  text(one(Markdown)),
	".csv": text(CSV),
	".ics": text(ICS),
}
```

This is the map of formats from chapter @solid, now at home in Aimee. Such a map is also called a *registry*. `text(CSV)` is a function that checks for UTF-8 and then lets `CSV` read. A format for PDF will stand there without `text`. The choice itself is short:

```go {file=importer/importer.go}
// formatFor chooses by the ending of the name.
func formatFor(name string) (format, error) {
	ending := strings.ToLower(filepath.Ext(name))
	if read, known := formats[ending]; known {
		return read, nil
	}
	return nil, fmt.Errorf("no importer for %q", ending)
}
```

`Import` calls it and then the function that comes back. Proof: the old tests of `Import` pass unchanged. Counter-check: take the line for `.csv` out, and `go test ./importer` complains `no importer for ".csv"`. Put it back.

**When not:** if there is nothing to choose. A function `NewNote` that always makes a `Note` needs no factory in front of it.

### Dependency injection: bring your own clock

**The problem.** A session is valid for seven days. How do you test that it really ends? And a note is named after the day on which it was added. How do you test that at one minute to midnight?

Until now, the store asked the operating system for the time, by calling `time.Now()` in three places. A test had no say in it. Now somebody else has to bring the clock:

```go
func Open(path string, clock func() time.Time) (*Store, error)
```

`clock` is a function that returns a time. The service passes `time.Now`, without parentheses, so it hands over the function and not a time. The test brings a clock whose hands it can move, and a database in a folder that is thrown away afterwards:

```go {file=store/sqlite/clock_test.go}
	now := time.Date(2026, time.May, 14, 23, 59, 0, 0, time.UTC)
	s, err := Open(filepath.Join(t.TempDir(), "test.db"), func() time.Time { return now })
```

Then a week passes, in less than a millisecond:

```go {file=store/sqlite/clock_test.go}
	now = now.Add(7*24*time.Hour - time.Second)
	if user, err := s.UserByToken(store.Session, token); user.Name != "noor" || err != nil {
		t.Errorf("a second before the end: %v %v", user, err)
	}
	now = now.Add(time.Second)
	if _, err := s.UserByToken(store.Session, token); !errors.Is(err, fs.ErrNotExist) {
		t.Errorf("at the end: %v", err)
	}
```

**Dependency injection** means that a part receives from outside what it needs, and does not get it itself. The name is from 2004, when Martin Fowler and others looked for a clearer one than "inversion of control" [6]. You know the relative from chapter @solid: dependency *inversion* says who has to follow whom, in the source code. *Injection* is only the way in which a part gets hold of the other one, while the program starts. A function is passed as a parameter, and that is the entire pattern. `income` in the exercise of chapter @solid got its prices the same way.

Somebody has to do the bringing. In Aimee it is `run` in `cmd/aimeed`, the only function that knows all the parts. There are large frameworks that do this work from a configuration. For a handful of parts, a handful of lines is clearer.

**When not:** a parameter that has the same value in the service, in every test and in every imaginable future is only one more thing to read.

## Connecting: adapter, facade, decorator, proxy, composite

### Adapter: make it fit

**The problem.** A format returns many notes, because a calendar has many entries. But `Markdown` returns one, `(Note, error)`, because a Markdown file is one note. They do not fit.

An **adapter** stands between two parts and translates the calls of one into the form of the other. Neither of them has to change. You have written one already. This is ours:

```go {file=importer/importer.go}
// one fits a function that returns one note to a place that expects many.
func one(read func(string) (Note, error)) func(string) ([]Note, error) {
	return func(text string) ([]Note, error) {
		note, err := read(text)
		if err != nil {
			return nil, err
		}
		if note.Title == "" {
			return nil, errors.New("no title and no text")
		}
		return []Note{note}, nil
	}
}
```

The usual reason for an adapter is foreign code, which you cannot change and do not want all over your program. Chapter @other-peoples-code puts one in front of a library for PDF: a package that takes bytes and returns text, and is the only one that knows the library's name.

**When not:** if both sides belong to you and one of them is used only here. Then change it.

### Facade: one door for many rooms

**The problem.** Whoever wants to search should not have to parse a query, ask the store, calculate scores and cut out excerpts, in the right order.

A **facade** is a simple entrance to several parts that belong together. You built it in chapter @design, as the package `search`. A page passes on what somebody typed and gets hits. What is behind the door may be rebuilt, and we do that in this chapter.

The other doors stay open. `aimee-query` still uses the parser directly, because it wants the tree and no hits.

**When not:** a door in front of a single room. If every function of the facade calls exactly one function behind it, you have made a second list of names for the same things.

### Decorator: around it, and nobody notices

**The problem.** We want to know how long searches take in daily use. But no search should contain a stopwatch.

A **decorator** looks from outside like the thing inside, passes every call on, and adds something of its own. In Aimee, a way to search is a function from a query to hits (the type `Way` comes in [the section on strategy](#strategy-the-same-question-another-way)). So a decorator takes such a function and returns another:

```go {file=search/ways.go}
// Measured searches like way. Afterwards it reports the number of hits and the time.
func Measured(way Way, report func(hits int, took time.Duration)) Way {
	return func(text string) ([]Hit, error) {
		start := time.Now()
		hits, err := way(text)
		report(len(hits), time.Since(start))
		return hits, err
	}
}
```

Start the service with the collection, log in, and search for `terrace`. Before you do: what should *not* be in the log?

```console {os="Linux, macOS"}
$ AIMEE_NOTES=collection bin/aimeed
Watching collection: 40 notes
Stored in aimee.db: 40 notes, after 20 ms
Listening on http://127.0.0.1:8080
Search, best: 3 hits in 0.3 ms
```

The words are missing on purpose. What people search for is private, and a log is read by those who run the service. `Measured` could not betray them by accident either: `report` only gets a number and a time.

**The price:** in a debugger you now step through a function that does nothing for the result. With four wrappers around each other, the question "where does this value change?" takes a while, and their order matters: a cache outside the stopwatch gives other times than a cache inside.

### Proxy: the stand-in who decides

A **proxy** looks from outside like the real thing, too. What differs is the intention. A proxy stands in for the real thing and decides whether, when and how a call reaches it. The frozen store of chapter @solid was one, with a broken promise.

You have two of them already. `s.members` in `web` stands in front of every page, and without a login the page never learns that somebody asked. `trials/front.go` from chapter @networking stands in front of the whole service and speaks TLS in its place. The Security Book builds the large version in ["The Web Proxy as a Doorkeeper"](https://github.com/rbe/security-book/blob/main/chapters/web-proxy/content/web-proxy.md): it guards an old application that nobody can change any more, checks every request, and limits their number. Its main condition holds for small ones too: no way leads past the proxy.

**The problem** for a third one is waiting in part III: answers of a rented AI cost money, and the same question is asked twice. A *caching proxy* keeps the answers. In Python this proxy is one line, `@cache` from the standard library [7]:

```python {file=parts/answers.py}
@cache
def ask(question):
    return ask_service(question)
```

`ask_service` stands in for the expensive service. It returns what the note about the ladder says, and counts its calls. The program asks twice, then the note changes, then it asks again:

```python {file=parts/answers.py}
print(ask("Where is the ladder?"))
print(ask("Where is the ladder?"))
notes["ladder.txt"] = "Somebody has borrowed the ladder."
print(ask("Where is the ladder?"))
print("paid for:", calls)
```

Predict all four lines:

```console {os=all}
$ python3 parts/answers.py
The ladder is in the shed.
The ladder is in the shed.
The ladder is in the shed.
paid for: 1
```

The third answer is wrong, delivered at once and free of charge. This is the price of every cache: somebody has to decide when an answer is too old. In Aimee, the answers would have to go whenever a note changes. Why this is harder than it sounds is shown in chapter @distributed-systems.

### Composite: a whole made of the same parts

**The problem.** A query consists of queries. `ladder and not cellar` is an `and` of a word and a `not`, and in the `not` sits another word.

In a **composite**, the whole and its parts have the same type, so that nobody has to ask which of the two they are holding. The trick is one line long and has been in Aimee since chapter @query-language:

```go {file=query/node.go}
type And struct{ Left, Right Node }
```

An `And` is a `Node` and contains two `Node`s. Folders with folders in them work like this, and so do the elements of a web page.

**When not:** if the depth is always one. A shopping list is a list.

## Acting: strategy, observer, iterator, visitor, command

### Strategy: the same question, another way

**The problem.** The best hits come first. But whoever is looking for the note from last week wants the newest first. And in part III, a third kind joins that finds notes by their meaning, even if not a single word matches. The pages should not have to care.

You have used the solution many times. `slices.SortFunc` can sort anything, because the comparison comes from you. A **strategy** is one of several interchangeable ways to do the same job, chosen from outside. In Aimee, this is the form that all ways share:

```go {file=search/ways.go}
// Way is one way to search. It turns a query into hits, the one to show first in front.
type Way func(text string) ([]Hit, error)
```

And these are the first two:

```go {file=search/ways.go}
// Best begins with the documents in which the words stand out most, like ranking.py. Equal scores go by name.
func Best(source Source) Way {
	return func(text string) ([]Hit, error) { return find(source, text, byScore) }
}

// Newest begins with the latest date. Documents without a date come last.
func Newest(source Source) Way {
	return func(text string) ([]Hit, error) { return find(source, text, byDate) }
}
```

`find` is the old `search.Find`. It has a strategy as well: `byScore` or `byDate` is the comparison for `SortFunc`.

![At the top, the pages and the JSON interface lead down to search.Way: a query goes in, hits come out. From below, Best and Newest lead up to it, and dashed, a search by meaning. Best and Newest use the query language and the store, the search by meaning a model.](../images/strategy.svg)
*Figure: Nobody above the white box knows how many boxes there are below it. The dashed way does not exist yet. The pages will need one more entry in their choice for it.*

Why did we cut at `Way`, and not simply hand over the comparison? Because the search by meaning will not parse a query at all, and there will be nothing to compare by TF-IDF. The line has to run where the third one still fits, and for that you must know the third one roughly. If you do not, wait.

In `cmd/aimeed`, the parts are put together. Each way gets its stopwatch there:

```go {file=cmd/aimeed/main.go}
	ways := search.Ways{"best": search.Best(source), "newest": search.Newest(source)}
	for name, way := range ways {
		ways[name] = search.Measured(way, func(hits int, took time.Duration) {
			log.Printf("Search, %s: %d hits in %.1f ms", name, hits, float64(took.Microseconds())/1000)
		})
	}
	return ways
```

On the search page there is now a choice under "Show first", and programs write `&by=newest`. Search for `terrace` in both ways:

| the best hits | the newest notes |
|---|---|
| Terrace in winter | Café on the roof |
| Terrace boards | Terrace boards |
| Café on the roof | Terrace in winter |

The counter-check is a way that does not exist: `/search?q=terrace&by=moon` answers with status 400 and `choose "best" or "newest"`.

**When not:** if nobody ever chooses. One strategy is a function with a detour.

### Observer: tell me when something happens

**The problem.** A new file in the folder has to reach the store, and a line about it the screen. The package `watch` should know neither of the two.

An **observer** leaves word with somebody: call me when something happens. The other one calls it without knowing who is behind it. You have had this since chapter @operating-system, as the last parameter of `watch.Folder`:

```go {file=cmd/aimeed/main.go}
	err = watch.Folder(ctx, path, every, state, func(change watch.Change) {
		if change.Kind == "deleted" {
			folder.remove(change.Name)
		} else {
			reader.Read(ctx, path, []string{change.Name}, 1, folder.take)
		}
		fmt.Printf("%s: %s\n", change.Kind, change.Name)
	})
```

The catalog lets any number of observers register, in a list that the reporting part goes through. We have two reactions and write them one below the other in one function. That way everybody can see that the note is stored *before* the line appears. With a list, this order would be an accident of who registered first.

**The price** of the list is higher than it looks. Reading `watch`, you no longer see what happens after a change. An observer that hangs holds up all those behind it. And one that forgets to sign off keeps being called and never leaves the memory. The browser has this pattern everywhere (`addEventListener` in `search.js`), and these are the well-known troubles with it.

### Iterator: one at a time, please

**The problem.** Thousands of documents are to be looked through, and the first right one is enough. Reading them all into a list first is work for nothing.

An **iterator** hands out the elements of a collection one after the other, without showing how they are kept. All three languages have built it into their `for`. In Python, a function with `yield` is enough. Go has had it since version 1.23 [8]: an iterator is a function to which the loop gives its own body, under the name `yield`.

```go {file=parts/walk/main.go}
func documents(folder string, names []string) iter.Seq[*document.Document] {
	return func(yield func(*document.Document) bool) {
		for _, name := range names {
			d := document.Start(name)
			fmt.Println("opened:", name)
			if content, err := os.ReadFile(filepath.Join(folder, name)); err != nil {
				d.Fail(err)
			} else {
				d.Read(string(content))
			}
			if !yield(d) {
				return // the loop has seen enough
			}
		}
	}
}
```

The user writes a normal loop:

```go {file=parts/walk/main.go}
	for d := range documents("collection", names) {
		if d.State() == document.Read && strings.Contains(d.Text(), "terrace") {
			fmt.Printf("found: %s, %d files in the folder\n", d.Title(), len(names))
			break
		}
	}
```

The collection has forty files. Write down what the number of opened ones depends on, then look:

```console {os=all}
$ go run ./parts/walk
opened: 2026-01-06-heating.txt
opened: 2026-01-11-soup-recipe.md
opened: 2026-01-19-dentist.txt
opened: 2026-01-25-winter-terrace.txt
found: Terrace in winter, 40 files in the folder
```

In Aimee itself, `rows.Next()` in `store/sqlite` is an iterator. Files are read by several workers in the package `reader`, and a loop that asks for one at a time would only slow them down.

**When not:** if you need the elements twice. Many iterators can be used only once, and the second loop then finds nothing, without an error.

### Visitor: a new question for an old tree

**The problem.** Three questions are asked about the tree of a query: does it match this note (`Match`), what is it in SQL (`ToSQL`), and which words does it want (`Wanted`)? Each was a function with its own `switch` over the kinds of nodes. Suppose we add `title:ladder` to the language, with a new kind of node. Which of the three must learn it? All. Who tells us if we forget one?

We tried it in the old state. With a new type `Title` in `node.go`, the program compiled, `go vet` was content, and the tests were green. `Match` and `ToSQL` would have stopped with a panic at the first such query. `Wanted` would have said nothing at all, and such notes would have ended up at the bottom of the hits.

A **visitor** is an operation on a tree with one method for each kind of node. All visitors have to fill in the same form:

```go {file=query/visit.go}
// Visitor answers one question about a tree. It has a method for each kind of node.
type Visitor[T any] interface {
	Word(Word) T
	Since(Since) T
	Before(Before) T
	Not(Not) T
	And(And) T
	Or(Or) T
}
```

`T` is the type of the answer: `bool` for `Match`, a list of words for `Wanted`. The function `Visit` below it contains the only `switch` that is left, and calls the method that fits the node. This is the whole of `Match`:

```go {file=query/match.go}
func (m matcher) Word(n Word) bool     { return m.note.Words[n.Text] }
func (m matcher) Since(n Since) bool   { return m.note.Date != "" && m.note.Date >= n.Date }
func (m matcher) Before(n Before) bool { return m.note.Date != "" && m.note.Date < n.Date }
func (m matcher) Not(n Not) bool       { return !Visit(n.Inner, m) }
func (m matcher) And(n And) bool       { return Visit(n.Left, m) && Visit(n.Right, m) }
func (m matcher) Or(n Or) bool         { return Visit(n.Left, m) || Visit(n.Right, m) }
```

Now for the proof. Add the type `Title` to `node.go`, like `Word`, with its `String`, and the line `Title(Title) T` to the interface. Then ask the compiler for all its complaints and pick out the clear ones:

```console {os="Linux, macOS"}
$ go build -gcflags=-e ./query 2>&1 | grep -o "[a-z]* does not implement.*"
matcher does not implement Visitor[bool] (missing method Title)
translator does not implement Visitor[condition] (missing method Title)
collector does not implement Visitor[[]string] (missing method Title)
```

Three questions, three gaps. Take the changes back with `git restore query`. One hole remains: the compiler does not notice a kind of node that is missing in the interface or in `Visit`. Instead of three places that can be forgotten there is one, with its form right above it.

**The price:** `query` has grown by 40 lines, and the way from `Match` through `Visit` to `And` and back takes some getting used to. The pattern also has a direction, as the letter O in chapter @solid demands. A new *question* is easy, one more visitor. A new *kind of node* touches every visitor. That suits a language that is meant to stay small. If new kinds arrive all the time and the questions are few, put the answers into the nodes, as methods. `String` is made that way.

### Command: do it, and be able to undo it

**The problem.** So far, nobody could delete a note in the browser. Now there is a button for it, and buttons get pressed by mistake.

A **command** is an action kept as a value. It can be stored, carried out later, or taken back. This is what Aimee remembers about each deletion:

```go {file=web/undo.go}
// command is something that a user has done and can take back.
type command struct {
	label string // for the button
	page  string // where to go afterwards
	undo  func() error
}
```

The button "Bring back: Ladder" leads to `undo`, and the page has no idea what that does. Tomorrow the command could be a changed title. When a note is deleted, this is stored for the user:

```go {file=web/undo.go}
	s.done.add(user.ID, command{
		label: note.Title,
		page:  "/note/" + url.PathEscape(note.Name),
		undo:  func() error { return s.notes.Restore(note) },
	})
```

`undo` is a closure, a function that keeps the variables around it: the deleted note lives on inside it. Try it with a note of your own from "New note": delete it, press the button, and it is back under its old name.

`Remove` and `Restore` are new in the store, as a third interface `store.Remover`, and the contract test checks both stores for them. It checks one trap in particular. Bringing the note back with the existing `Put` would have looked right, but `Put` is for documents from the folder. At the next start, Aimee would have looked for the file, not found it, and deleted the note for good. For the same reason, a note that does have a file cannot be deleted in the browser: its page says that the file has to go.

**The price:** taking back is harder than doing. If somebody has used the name in the meantime, `Restore` refuses. Aimee keeps only the last command of each user, and only until `aimeed` stops. And "deleted" means here that the text is still in the memory. If somebody demands that their data disappears for good, this button is no answer.

## Patterns the language swallowed

Look back at how small many of these patterns were. In the catalog, each one has several classes. In 1996 Peter Norvig looked at why. Norvig, then chief designer at the company Harlequin, went through all 23 patterns and found that 16 of them become simpler or invisible in Lisp or Dylan, at least for some of their uses [9]. *Invisible* means: so much a part of the language that you do not notice it. Command, strategy and visitor were among them, because functions can be passed around as values.

This is where our three languages stand today:

| Pattern | Python | Go | Rust |
|---|---|---|---|
| factory | a dict of functions or classes | a map of functions | a function with `match` |
| strategy | a function as parameter | a function as parameter | a closure, or a trait |
| command | a closure | a closure | a closure, `Box<dyn FnOnce()>` |
| iterator | `for` and `yield` | `for ... range` over a function | the trait `Iterator` |
| decorator | `@` above a function | a function that returns a function; embedding | a struct around a value, with the same trait |
| visitor | `match` | an interface, as above | `match` over an enum, checked for gaps |
| observer | a list of functions | a function or a channel | a closure or a channel |

Adapter, facade, proxy and composite are not in the table. No language takes them off your hands, because they are about where a border runs.

The visitor in Rust deserves a look, because our form with six methods is not needed there:

```rust {file=parts/tree.rs}
fn matches(node: &Node, text: &str) -> bool {
    match node {
        Word(word) => text.contains(word.as_str()),
        Not(inner) => !matches(inner, text),
        And(left, right) => matches(left, text) && matches(right, text),
    }
}
```

Add `Title(String)` to the enum, and `rustc` refuses with "non-exhaustive patterns: `&Node::Title(_)` not covered". In Rust, a `match` has to cover every case [10]. What we built in Go with an interface is here a property of the language.

A word about a name that misleads. Python has decorators with an `@`:

```python {file=parts/measured.py}
@measured
def slow_search(words):
    time.sleep(0.2)
    return ["2026-05-14-beer-garden.txt"]
```

`measured` is a function that takes a function and returns another, like our `Measured` in Go. `@measured` only saves the line `slow_search = measured(slow_search)`. So you can build the pattern with it. But `@` can also do things that are not a decorator in the sense of the catalog, such as entering the function in a list. The proposal of 2003 itself mentions complaints about the name for that very reason, and says that a better one might turn up [11]. The name has stayed.

Even so, the names keep their use. "Pass the order in as a function" and "make the order a strategy" lead to the same line in Go, and the second also says why it is there. What you can drop is the scaffolding of classes. Ralph Johnson, one of the four authors, said in 2009 that their patterns were made for languages between C++ and Smalltalk, and that functional languages need different ones [12]. So if an AI supplies `SortStrategy`, `AbstractSortStrategy` and `SortStrategyContext` in Python, it has brought the scaffolding along with the idea.

## Anti-patterns: the pattern nobody needed

Femi has read the whole catalog over the holidays. The museum needs labels for its boxes, with the name and the number of parts. Femi's program does it. Here is the middle of it:

```python {file=parts/labels.py}
class LabelStrategyFactory:
    def create(self):
        return DefaultLabelStrategy()


class LabelPrinter:
    _instance = None

    @classmethod
    def instance(cls):
        if cls._instance is None:
            cls._instance = cls(LabelStrategyFactory())
        return cls._instance
```

Four classes, three patterns, 35 lines. Oda sends back another version:

```python {file=parts/label.py}
def print_label(toy):
    print(toy["name"])
    print(toy["parts"], "parts")
```

Both print "Wooden train" and "42 parts". Each of Femi's patterns is built correctly. What is missing is a problem: there is one kind of label, nobody chooses, and nothing is expensive to create.

An **anti-pattern** is a solution that looks good at first, is chosen again and again, and does more harm than good. Andrew Koenig brought up the word in 1995 [13]. Anti-patterns have names too, and for the same reason: "this is becoming a *god object*" is quicker to say than a page about the class that controls everything and that everybody has to change.

One anti-pattern comes straight from the catalog. A *singleton* makes sure that there is only one object of its class, and lets everybody reach it from everywhere: `LabelPrinter.instance()`. The first half is harmless. The second is a global variable in a suit. Whoever calls `Clock.instance()` in the middle of a function depends on this clock, without a trace in the parameters, and the test at one minute to midnight is impossible again. Erich Gamma would drop the singleton from the book today: "Its use is almost always a design smell" [12]. If you need just one object, make one in `main` and pass it on.

### Four questions before you build one

1. **Which problem do I have today?** Say it without the name of the pattern. If you cannot, stop.
2. **Who no longer has to know what afterwards?**
3. **Is a function enough?** In Python, Go and Rust, it is for factory, strategy, command and often the decorator.
4. **How do I get rid of it again?** If you can do that in an hour, build it. If not, wait for the second or third case.

The bill for our own rebuilding: without the tests, the packages concerned have grown from 2,540 to 2,837 lines. For that, the user got two things, the newest notes first and a button that brings a note back. We got a measurement and a week that passes in a test. Whether the visitor pays off is the closest call, and the exercise leaves it to you.

> **Tip:** Ask an AI to describe your design without using the name of any pattern, and to say what would get worse if it were left out. "It would be less flexible" does not count. "The test could not set the time" does.

## Exercise: find three, remove one

**Part A: name them (15 minutes).** Go's standard library is foreign code full of patterns. Read the descriptions and find at least three. For each, write down who no longer has to know what:

```console {os=all}
$ go doc io.TeeReader
$ go doc net/http.HandlerFunc
$ go doc net/http.Get
$ go doc net/http.TimeoutHandler
$ go doc path/filepath.WalkDir
$ go doc database/sql.Register
$ go doc bufio.Scanner
```

**Part B: remove one (25 minutes).** Take the visitor out of `Wanted`: write `query/wanted.go` as one function with a `switch`, with nothing else in the file. Predict which tests turn red. Then run `make test`.

**Part C: decide (10 minutes).** Add the kind of node `Title` once more, as in [the section on the visitor](#visitor-a-new-question-for-an-old-tree), and look at what the compiler now says about `Wanted`. Then decide which version stays, and justify it in two sentences.

**Part D: a pattern on request (15 minutes).** Ask an AI: "Write a Python program that prints a shopping list sorted by shop. Use suitable design patterns." Then ask for the same without the last sentence. Compare the lines, and go through the four questions for each pattern in the first version.

<details>
<summary>Hints for the solution</summary>

**Part A.** `TeeReader`: a decorator, it reads like the reader inside and writes a copy along the way. `HandlerFunc`: an adapter, its description says so itself; it fits a function to an interface. `Get`: a facade, one line in front of connections, redirects and headers. `TimeoutHandler`: a decorator, or a proxy, because after the deadline it answers in place of the handler. `WalkDir`: the function that you hand over is called for each file, like an observer or a simple visitor; the order of the walk is hidden. `Register`: the registry of a factory, `sql.Open` then chooses the driver by name. `Scanner`: an iterator.

You can argue about some of the names. The form is often the same, and the intention decides.

**Part B.** `parts/without/wanted.go` is one solution, in a package of its own. No test turns red.

```go {file=parts/without/wanted.go}
	switch n := node.(type) {
	case query.Word:
		return []string{n.Text}
	case query.And:
		return append(Wanted(n.Left), Wanted(n.Right)...)
	case query.Or:
		return append(Wanted(n.Left), Wanted(n.Right)...)
	}
	return nil
```

**Part C.** The compiler names `matcher` and `translator`, and is silent about `Wanted`. For the visitor speaks that this gap would be hard to notice: the notes are found and only stand in the wrong place. For the `switch` speaks that it is shorter and says at a glance what matters: words, and nothing after a `not`.

**Part D.** `claude-haiku-5-5` needed 74 lines with patterns and 19 without. It named three, here shortened:

```text
- Strategy: the way items are grouped and sorted is a replaceable object [...]
- Builder-style list object: `ShoppingList` collects items [...]
- Template-free printing: the printer only formats output [...]
```

The first is a strategy, built correctly, for a single way to sort. The other two are no patterns at all, only names that sound like some. Then the answer puts our first question to itself: "the program is short, so a single function would do." It wrote the 74 lines all the same, because we had asked for patterns.

We ran both programs. They print the same list, and yet each answer shows a wrong output: "Milk" above "Eggs". The programs sort by name, so the eggs come first. The model had not run them, it had written down what usually comes out.

</details>

### How to check your solution

- Part A: for each name, you can say what the caller would have to do without the pattern.
- Part B: `make test` is green, and `grep -c collector query/wanted.go` prints 0. Counter-check: leave out the case `Or`, and `go test ./search` fails, because the word "ladder" in "ladder or old" no longer counts.
- Part C: your two sentences name a change that is likely, and the direction in which the language will grow.
- Part D: both programs print the same list, when *you* run them. For each pattern that you keep, question 1 has an answer without the name of the pattern.

## Summary

- A design pattern is a proven solution with a name. The name saves the explanation, in a message to a colleague and in a request to an AI.
- Every useful pattern takes knowledge away from somebody. Ask who no longer has to know what.
- Factory and dependency injection move decisions to the edge: which importer, which clock.
- Adapter, facade, decorator and proxy all stand in front of something. The adapter translates, the facade simplifies, the decorator adds, the proxy decides.
- Strategy, command and visitor turn something you do into something you can hold: a way, an action, a question.
- In Python, Go and Rust, many patterns are a function that gets passed around. Rust's `match` replaces the visitor.
- A pattern without a problem is an anti-pattern. Global objects such as the singleton hide what a function depends on.

Oda's decorator still writes one line per loan. Femi's label printer was replaced after it turned out that some boxes needed a second line, and nobody could say in which of the four classes it belonged.

### Review questions

1. A function takes a reader and returns a reader that counts the bytes. Decorator, proxy or adapter?
2. What is the difference between dependency inversion and dependency injection?
3. Why does our strategy begin at the text of the query, and not at the order of the hits?
4. A new kind of node joins the query language. What does Go's compiler tell you with a visitor, what without one, and what does Rust's?
5. A colleague wants to make the database a singleton, "because there must be only one". What do you suggest?

<details>
<summary>Answers</summary>

1. A decorator. It passes every call on and adds something. An adapter would change the form, a proxy could refuse the call.
2. Inversion is about the source code: core and technology both follow an interface. Injection is about how a part gets hold of another: it is handed over from outside. You can have either without the other.
3. The search by meaning does not use the query language. A strategy that only orders hits would not fit it.
4. With a visitor: every visitor in which the method is missing, as soon as it is in the interface. Without: nothing. Rust names every `match` that does not cover the new case, unless it has a branch for "everything else".
5. Open it once in `main` and pass it on. There is still only one, everybody can see who uses it, and a test can bring another.

</details>

### New terms

design pattern, factory, adapter, facade, decorator, proxy, composite, strategy, observer, iterator, visitor, command, dependency injection, anti-pattern. Short explanations are in the glossary (chapter @glossary).

### What comes next

All twelve patterns answered questions of one size: a few functions, a border between two packages. Nobody has asked yet why Aimee is one program and not three, why its notes lie in SQLite, or who will still know the reasons in two years. Such decisions are made early and are expensive to take back, and there is no undo button for them. Chapter @architecture makes them on purpose, and writes the reasons down.

## Sources {-}

1. Christopher Alexander, Sara Ishikawa and Murray Silverstein: "A Pattern Language", Oxford University Press, 1977, page of the book, <https://www.patternlanguage.com/bookstore/pattern-language.html>
2. Kent Beck and Ward Cunningham: "Using Pattern Languages for Object-Oriented Programs", Technical Report CR-87-43, 17 September 1987, <https://c2.com/doc/oopsla87.html>
3. Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides: "Design Patterns: Elements of Reusable Object-Oriented Software", Addison-Wesley, 31 October 1994, page of the publisher with description and contents, <https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-software-9780201633610>
4. Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides: "Design Patterns: Abstraction and Reuse of Object-Oriented Design", ECOOP '93, abstract, <https://link.springer.com/content/pdf/10.1007%2F3-540-47910-4_21.pdf>
5. Christopher Alexander: "The Origins of Pattern Theory, the Future of the Theory, and the Generation of a Living World", talk at OOPSLA, San Jose, October 1996, <https://www.patternlanguage.com/archive/ieee.html>
6. Martin Fowler: "Inversion of Control Containers and the Dependency Injection pattern", January 2004, <https://martinfowler.com/articles/injection.html>
7. Python, "functools", section on `cache`, <https://docs.python.org/3/library/functools.html#functools.cache>
8. Go, "Go 1.23 Release Notes", section "Changes to the language", <https://go.dev/doc/go1.23>, and the package `iter`, <https://pkg.go.dev/iter>
9. Peter Norvig: "Design Patterns in Dynamic Programming", slides, Object World, 5 May 1996, <https://www.norvig.com/design-patterns/>, read in the copy at <https://slidetodoc.com/design-patterns-in-dynamic-programming-peter-norvig-chief/>
10. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "The match Control Flow Construct", section "Matches Are Exhaustive", <https://doc.rust-lang.org/book/ch06-02-match.html>
11. Kevin D. Smith, Jim J. Jewett, Skip Montanaro, Anthony Baxter: PEP 318, "Decorators for Functions and Methods", section "On the name 'Decorator'", <https://peps.python.org/pep-0318/>
12. Larry O'Brien: "Design Patterns 15 Years Later", an interview with Erich Gamma, Richard Helm and Ralph Johnson, 22 October 2009, <https://www.informit.com/articles/article.aspx?p=1404056>
13. Martin Fowler: "AntiPattern", with the definition by Andrew Koenig from the Journal of Object-Oriented Programming, March/April 1995, <https://www.martinfowler.com/bliki/AntiPattern.html>

Oda, Femi and the toy museum are invented.
