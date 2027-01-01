# SOLID: five principles and their price

**Learning goal:** After this chapter you can explain each of the five principles, recognize a violation and say when the repair is not worth it.

**Prerequisites:** chapters @types, @styles and @design. You need Go, Python, Rust and `make`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4 and Rust 1.93.1. The answer in part D of the exercise is real: `claude-haiku-5-5`, a small rented model of Anthropic, got the request once on 31 December 2026. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand.

## Five letters: where SOLID comes from

An allotment association has 31 people on its waiting list for a garden. The list is in a small program, and on Saturday Birte adds a page to it: "Print the waiting list". The page receives the object `list`. Birte types `list.` and the editor offers everything that `list` can do. After printing, one should probably empty the printer's buffer. `Flush()` sounds right.

It was the list that got flushed.

Birte could have read the documentation. But another question is more useful: why was a page for printing able to empty the list at all? A colleague would have frowned at that during a review. At your own desk, nobody frowns, and "somehow this is wrong" is a poor request for a correction, whoever is to do the correcting.

Five questions can take the place of the frown. Behind each stands a principle, and their first letters make the word **SOLID principles**:

| | Principle | The question |
|---|---|---|
| S | single responsibility | How many reasons does this part have to change? |
| O | open-closed | What must I touch to add one more of the same kind? |
| L | Liskov substitution | Does every implementation keep what the interface promises? |
| I | interface segregation | Does somebody get more than they need? |
| D | dependency inversion | Who has to follow whom when the technology changes? |

The collection comes from Robert C. Martin, known as "Uncle Bob". Martin explained O, L, I and D in magazine columns in 1996, and again in the paper "Design Principles and Design Patterns" of 2000 [1]. Single responsibility is not among them. Two of the ideas are older and belong to others, Bertrand Meyer and Barbara Liskov, as you will see. The word came later: Martin remembers an e-mail by Michael Feathers, probably in 2004, which said that the principles spell SOLID if you rearrange them [2]. The order of the letters is therefore no ranking. It makes a word.

All five were written down for languages with classes and inheritance. Go has no inheritance, and they hold there too, because they are about who relies on what.

### Before you take over the new state

Chapter @design ended with a doubt: the pages in `web` hold the whole store in their hands. Here is a second one. Does the search, which only sorts numbers, need a database? Write down your guess. Then ask in your folder, in the old state:

```console {os="Linux, macOS"}
$ go list -deps ./search | grep sqlite
modernc.org/sqlite/lib
modernc.org/sqlite/vtab
modernc.org/sqlite
```

`-deps` lists everything that a package needs, directly or through others. We get back to this under the letter D.

### Write the heart of a second store

In the new state, there are two places for notes: the database, and one in the memory of the program, for tests. You write the most important function of the second one, before you copy the rest. Commit your work and make a branch. Then copy only the folder `store` and the file `parts/your_turn.patch` from the folder `solid` of [software-development-examples](https://github.com/rbe/software-development-examples). Four files have moved, so take the old ones away. The last command cuts our solution out of `store/memory/memory.go`, so do not look at that file earlier:

```console {os=all}
$ git switch -c solid
$ git rm store/search.go store/schema.go store/users.go store/store_test.go
$ git apply parts/your_turn.patch
```

Now open the file. The notes are in `s.notes`, a map from the name to an `entry` with the note and its counted words. `Matches` is empty (20 minutes):

1. Hold `s.lock` for reading, as `Get` does.
2. `Documents` is the number of all notes.
3. `With` has, for each word in `query.Wanted(node)`, the number of notes that contain it.
4. `Found` has each note that matches, with its shares. `query.Match` decides. It wants a `query.NewNote`, made from `query.DateOf(name)` and from title and text together. `e.shares(words)` calculates the shares.

The rest of Aimee does not compile at the moment, and that is no problem. Test only this package:

```console {os=all}
$ go test ./store/memory
--- FAIL: TestContract (0.00s)
    --- FAIL: TestContract/same_answers_as_query.Match (0.00s)
        storetest.go:129: since:2026-03: got [], want [2026-05-14-garden.txt 2026-05-23-boards.txt]
...
```

The queries are random, so yours is another one. What this test is, you will see [under the letter L](#a-contract-that-can-be-run). When it is green, commit, and compare with our loop for the third rule:

<details>
<summary>Our version</summary>

```go {file=store/memory/memory.go}
	for _, word := range words {
		matches.With[word] = 0
		for _, e := range s.notes {
			if e.counts[word] > 0 {
				matches.With[word]++
			}
		}
	}
```

The fourth rule is one loop more:

```go {file=store/memory/memory.go}
	for name, e := range s.notes {
		if query.Match(node, query.NewNote(query.DateOf(name), e.note.Title+"\n"+e.note.Text)) {
			matches.Found = append(matches.Found, store.Match{Note: e.note, Shares: e.shares(words)})
		}
	}
```

</details>

### Copy the rest

Now copy the whole content of the folder `solid` over your `aimee`, and look, as in section @copy-a-new-state-and-keep-your-own:

```console {os=all}
$ git diff --stat
$ git status --short
```

`git diff store/memory/memory.go` is your function against ours. Put your target `check` back into the `Makefile`. **What changed**, in reading order:

| File | What it does |
|---|---|
| `store/store.go` | was 160 lines with SQL, is 45 lines without: what Aimee expects of a place for notes |
| `store/sqlite/`, `store/memory/` | the two places that fulfill it |
| `store/storetest/storetest.go` | the test that both have to pass |
| `cmd/aimeed/follow.go` | new, 30 lines: what happens when a file in the folder changes |
| `web/web.go` | the pages say what they need, and get no more |

Then `make` and `make test`. Aimee answers as before. Commit the new state.

## S: single responsibility

This function reads a line from a calendar file. Somebody found "2026-05-14" ugly on the page and improved it:

```go {file=parts/jobs/main.go}
// read turns a line of the file into an entry.
func read(line string) entry {
	day, title, _ := strings.Cut(line, ";")
	when, err := time.Parse(time.DateOnly, day)
	if err != nil {
		return entry{"", line}
	}
	return entry{when.Format("2 January"), title} // nicer on the page
}
```

`"2 January"` is how Go describes a format: with an example. The rest of the program prints three entries and asks for each whether its date is June 2026 or later, by comparing text, as Aimee does: `e.date >= "2026-06"`. Predict the three answers for 14 May, 3 July and 14 July:

```console {os=all}
$ go run ./parts/jobs
14 May: Book club, since June: false
3 July: Ferry, since June: true
14 July: Picnic, since June: false
```

The picnic in July is not since June. The text "14 July" begins with a 1, which comes before the 2 of "2026". And "3 July" is right by pure luck. The page has become prettier, and the search has broken.

The **single responsibility principle** (SRP) says: a part of a program has only one reason to change. `read` had two. If the calendar program changes its file, `read` must change. If the page is to look different, `read` must change too, and whoever does that is not thinking about searches.

What counts as "one reason"? That is the weak spot of the sentence. Martin's own answer from 2014 is to look at people: who asks for the change? And in another wording: "Gather together the things that change for the same reasons. Separate those things that change for different reasons" [3]. You know this from chapter @design, as cohesion and coupling. Martin says so too. The principle adds a handy question.

It is also widely misread as "a function does one thing" or "a file is short". Length is not the question. `importer/ics.go` in Aimee does quite a lot, and all of it changes for one reason: the calendar format.

**In Aimee:** the importers return a `Note` with the date as `2026-05-14`, and only `web` knows how a page looks. One violation was left. The function `run` in `cmd/aimeed` started the service, and in passing it also decided what happens to a note whose file has become unreadable. This now has a type of its own:

```go {file=cmd/aimeed/follow.go}
// follower carries changes in the folder over to a store.
type follower struct{ notes store.Writer }

// take stores a document that has been read. If it could not be read, its old version goes too.
func (f follower) take(d *document.Document) {
	if d.State() == document.Failed {
		log.Println("Skipped:", d.Problem())
		f.remove(d.Name())
		return
	}
	d.Index()
	if err := f.notes.Put(d); err != nil {
		log.Println("Not stored:", err)
	}
}
```

The gain can be measured. In the exercise of chapter @design you deleted the line `d.Index()`, and every test stayed green, because none of them could start `run`. Delete it now, and `go test ./cmd/aimeed` stops with "store: document a.txt is read and not indexed".

**The price:** more parts, more names, more jumps while reading. Cut a program at every *imaginable* reason and you get forty files with one function each, and to understand one search you open twelve of them. Separate when two reasons have really shown up, or when you can name the two people who will ask.

## O: open for extension, closed for change

Every kind of file writes its title in another way. In a first version, the search itself could find it out:

```go {file=parts/formats/main.go}
// titleOf has to change for every new kind of file.
func titleOf(name, text string) string {
	first, _, _ := strings.Cut(text, "\n")
	switch filepath.Ext(name) {
	case ".md":
		return strings.TrimLeft(first, "# ")
	case ".csv":
		return strings.Split(first, ",")[0]
	}
	return first
}
```

Next month mails are to be found too. So you open a function that works and add a case. The month after that, it is web pages. Each time, all the old kinds of files pass through a function that somebody has just changed.

The **open-closed principle** (OCP) says: extend a part without changing what exists. In the same program, the second version receives its knowledge from outside:

```go {file=parts/formats/main.go}
// title does not change for a new kind of file. The map does.
func title(formats map[string]format, name, text string) string {
	first, _, _ := strings.Cut(text, "\n")
	if read, known := formats[filepath.Ext(name)]; known {
		return read(first)
	}
	return first
}
```

A `format` is a function that gets the first line and returns the title. Mails need one more entry in the map, and `title` stays as it is. The program adds this entry and asks both versions:

```console {os=all}
$ go run ./parts/formats
beds.md     Raised beds           Raised beds
ferry.mail  Subject: Ferry times  Ferry times
```

The idea is Bertrand Meyer's, from the book "Object-Oriented Software Construction" of 1988. The problem was a contradiction. Others can rely on a module only when it is finished, and it is never finished, because the wishes go on. Martin's column of 1996 names Meyer as the origin and gives the rule the form in which it is mostly quoted: open for extension, but closed for modification [4]. In that column, an abstract class does the work: the old code calls it, and each new kind is one more class that inherits from it. Today an interface or a function handed over does the same job.

**In Aimee:** `search.Find` asks for a `Source`. In this chapter a second place for notes joins the database, and you can check what that did to the search. Compare the branches, with the name of your old one:

```console {os=all}
$ git diff --stat design -- search
```

Nothing. The search was open to a source that did not exist when it was written.

The violation is in Aimee as well: `importer.Import` chooses the importer with a `switch` over the ending of the file name, just like `titleOf`. We leave it there for now. It is the only place that has to change, it is in the package that knows the formats, and three cases fit on one screen.

**The price:** you have to know *in which direction* the program will grow. `title` is open for new kinds of files. If somebody wants the date of each file next to its title, every single `format` must change. The `switch` is easier to follow too, because it shows all cases in one place. Martin wrote that no significant program can be completely closed, and that the closing has to be a deliberate choice [4]. The cheapest way to choose: write the `switch`. When the third or fourth case arrives, you no longer need to guess.

## L: Liskov substitution

Interfaces promise that one thing can take the place of another. Suppose Aimee is to run once with notes that nobody may change, for an exhibition. This store has all the methods of a real one:

```go {file=parts/frozen/frozen.go}
// Store passes every reading call on to the store inside.
type Store struct{ store.Reader }

func (Store) Put(*document.Document) error       { return errFrozen }
func (Store) Add(string, string) (string, error) { return "", errFrozen }
func (Store) Delete(string) error                { return errFrozen }
```

`errFrozen` says "this store is read-only". The compiler is satisfied, because names and types are right. But whoever carries the forty files of the collection into it calls `Put` forty times and gets forty errors. And the page for new notes shows its form and then answers "Something went wrong".

The **Liskov substitution principle** (LSP) says: every implementation keeps what the interface promises, so that nobody who uses it has to ask which one it is. As soon as a caller needs an `if` such as "unless it is the frozen one", the principle is broken.

Barbara Liskov described the idea in 1987, in a talk at a conference on object-oriented programming. Inheritance was used for two different things: to take over code, and to say that something *is* a kind of something else. Liskov separated the two. A type S is a subtype of T only if a program written for T behaves just the same with an object of type S [5]. Whether S has inherited anything does not matter.

The well-known example is a square. In geometry each square is a rectangle. In a program, somebody sets the width of a rectangle to 5 and relies on the height staying as it was. With a square it changes too. What decides is what the users of a rectangle rely on [6].

You already have the tool for this: the contract from chapter @design. An implementation may ask *less* of its caller than the contract says, and may deliver *more*, never the other way round. Martin took this rule from Meyer [6].

### A contract that can be run

A comment can state a contract, and nobody notices when it is broken. If there are two implementations, one test can check both. The package `store` now contains only what Aimee expects of a place for notes:

```go {file=store/store.go}
// Reader finds and shows notes. Several goroutines may use it at once.
type Reader interface {
	// Matches returns the documents that match the query, in no particular order.
	Matches(node query.Node) (Matches, error)
	// Get returns one note. The error is fs.ErrNotExist if there is none.
	Get(name string) (Note, error)
}
```

Below it stands `Writer` with `Put`, `Add` and `Delete`, each with its contract in a comment. SQLite has moved to `store/sqlite`. New is `store/memory`, 110 lines around a map, whose notes are gone when the program ends. And `store/storetest` holds the contract as a test. It does not know which store it is checking:

```go {file=store/storetest/storetest.go}
// Test checks a kind of store. The function open returns a new, empty one each time.
func Test(t *testing.T, open func(*testing.T) Store) {
```

It runs six checks, from "same answers as query.Match" with a thousand random queries to twenty notes added at the same moment. Most of them come from the old tests of the database. A store that wants to take part needs this much:

```go {file=store/memory/memory_test.go}
func TestContract(t *testing.T) {
	storetest.Test(t, func(*testing.T) storetest.Store { return New() })
}
```

Both stores pass. Now the frozen one, which has the same test. Predict which of the checks fail:

```console {os=all}
$ go test ./parts/frozen
--- FAIL: TestContract (0.00s)
    --- FAIL: TestContract/same_answers_as_query.Match (0.00s)
        storetest.go:117: indexed this store is read-only
    --- FAIL: TestContract/numbers_for_the_order (0.00s)
        storetest.go:136: indexed this store is read-only
```

All six, and the output goes on. "indexed" is the state of the document: neither searchable nor failed, although the contract allows only these two.

The repair is honest and short. A store for reading is a `Reader` and nothing more. Delete the three methods, and the test does not even compile, because a store without `Put` is no complete store. Whoever wants to write gets the refusal from the compiler, today, and not from the visitors of the exhibition.

Writing the second store also showed us a gap in the first. According to its comment, `Put` returned `fs.ErrExist` whenever the name belonged to a note from the network. In fact, the database did so only if the content was different. Since chapter @databases, code and comment had disagreed, and nobody had noticed. The contract now says "with another content", and a test checks it in both stores.

**The price:** a contract has to be written down before anybody can keep it, and the test is longer than the store in memory. For an interface with one implementation, nobody can be substituted, so this work can wait. There is also a limit. A test tries examples. It cannot prove that two programs behave the same in every case.

> **Remember:** The compiler checks whether a type *has* the methods. Whether they do what was agreed is checked by nobody, unless you write that test.

## I: interface segregation

This is what happened to Birte, inside Aimee. In the old state, `web` held a `*store.Store`, and this line would have been accepted in the function `search` in `web/pages.go`:

```go
s.store.Delete("a.txt")
```

We tried it, and it compiles. The page that shows hits could delete notes, make users, and close the database. Now it stands like this:

```go {file=web/web.go}
type server struct {
	notes    api.Notes
	users    Users
	host     string // of our own address, such as 127.0.0.1:8080
	https    bool
	other    *Other // nil if there is no other service
	attempts *limiter
}
```

Put the same line into the new state, now as `s.notes.Delete("a.txt")`:

```console {os=all}
$ go build ./web
# example.org/aimee/web
web/pages.go:38:10: s.notes.Delete undefined (type api.Notes has no field or method Delete)
```

The object behind it is still the database, and it still has a `Delete`. The page just does not see it. Take the line out again.

The **interface segregation principle** (ISP) says: nobody depends on functions they do not use. Martin wrote it down in 1996, and at that time a very practical reason was building: change a method that only one user needs, and all the others must be compiled again [7]. Go compiles fast enough to make this reason weak. Two others have stayed.

The first is safety. In the Security Book, the chapter ["Hardening Servers"](https://github.com/rbe/security-book/blob/main/chapters/hardening-servers/content/hardening-servers.md) explains *least privilege*: each person and each program gets just the rights that the task needs, so that a break-in stays small. A narrow interface is the same idea inside a program. Its limit has to be said as well: it protects against mistakes, not against an attacker who already runs code in the service.

The second is testing. Whoever asks for little is easy to satisfy. `search.Source` has one method, so its stand-in in the tests is one line long.

**In Aimee**, these are now the views of one and the same object:

| Who | sees | and so can |
|---|---|---|
| `search` | `search.Source` | find |
| pages and JSON interface | `api.Notes` | find, show, add |
| login | `web.Users` | look up users, make and drop logins |
| `follower` | `store.Writer` | store, add, delete |
| `main` of `aimeed` | `*sqlite.Store` | everything |

`follower` never calls `Add`, so strictly speaking its view is too wide. We left it. The part whose job is to delete notes gains no safety from not being able to add one, and one more interface would need one more name.

That Go makes this cheap has to do with structural typing. The database does not have to declare that it is a `Source`. The user writes down what it needs, next to its own code, and the Go project recommends just that: an interface belongs in the package that uses it [8]. In Rust, the type has to say `impl Source for ...`, in one of the two packages.

**The price:** many small interfaces are many names for one thing. Martin's paper warns of a class with hundreds of them [1]. Dan North, the sharpest critic of SOLID in this chapter, asks another question: if an object needs five interfaces, is it perhaps simply too big [9]? Look at our table and you will see that this hits something. Notes and users are two topics in one store. They share it only because they share a file.

## D: dependency inversion

Back to the guess from the beginning. In the old state, `search` needed three packages of SQLite. How is that possible? `search.Source` was an interface already, and `search.go` contains not one word of SQL. Look at the interface again:

```go {file=search/search.go}
// Source is where the documents are.
type Source interface {
	Matches(node query.Node) (store.Matches, error)
}
```

The answer is in the word `store.Matches`. This type stood in the package `store`, next to the tables, and whoever imports a package gets all of it. The interface was in the right place. Its words were in the wrong one.

The **dependency inversion principle** (DIP) says: the core knows an interface, and the technology follows it. In Martin's words of 2000: "Depend upon Abstractions. Do not depend upon concretions" [1]. The *core* is what the program exists for, in our case finding notes. The *technology* is what it happens to use for that.

Why "inversion"? Without thinking about it, you build from the top down: the search calls the store, the store calls the driver, and each arrow of the dependency points the same way as the call. The principle turns one of them around. At run time, `search` still calls the database. In the source code, the database now depends on an agreement that `search` can read without it:

![Two pictures. Before: search leads down to store with words, tables and SQL, and store leads down to the SQLite driver. Now: search leads to store, which holds only Reader, Writer and their words. store/sqlite and store/memory lead up to store, and only store/sqlite leads on to the SQLite driver.](../images/solid-storage.svg)
*Figure: The green arrows point up. On the left, everything the search relies on ends at the driver. On the right, the search ends at an agreement, and the driver hangs on one of two stores.*

The proof is the same command as before:

```console {os="Linux, macOS"}
$ go list -deps ./search | grep sqlite
$ go list -deps ./search | wc -l
66
```

The first prints nothing. The second counts the packages: it was 141 in the old state. The pages and the JSON interface have lost SQLite as well.

Somebody must still know both sides. In `cmd/aimeed`, three lines put the parts together, here without the checks for errors:

```go
notes, err := sqlite.Open(database)
folder := follower{notes}
pages, err := web.New(notes, notes, address, other(address))
```

`notes` appears twice in the last line, once as the notes and once as the users. In `web_test.go`, a test passes two different things there: notes in memory, users in SQLite. The pages do not notice.

**The price** is more than the other four cost. In your editor, "go to definition" on `Matches` now leads to a line in an interface, and the reader has to find out which of the two stores is meant. Each exchangeable part needs a contract and a test for it. And most programs never exchange their database. So do not justify this with "maybe we will switch some day". Aimee gets something for it today: the tests of `follower` need no database, and in part III the search by meaning can use the notes without knowing where they are.

What you do not turn around: things that change less often than your own program. Nobody needs an interface in front of `strings.Cut`.

## Four ways to polymorphism

All five letters live on the fact that one call can do different things. Chapter @styles called this polymorphism and chapter @types showed the tools. You now know four ways to it, and they differ in who has to say what:

| Way | Language | Who agrees | Decided |
|---|---|---|---|
| a class inherits | Python | the new class names the old one, and takes over its code | at run time |
| an interface that fits by itself | Go, Python's `Protocol` | the user of a type says what it needs | at run time |
| a trait that is declared | Rust | the type says `impl ... for` | either |
| a gap for a type | Rust, Go, Python with mypy | nobody: any type fits, or any with a given ability | before the start |

The first two are **subtype polymorphism**: several types can stand where one common type is expected, and each brings its own behavior. The last is **parametric polymorphism**: the code is the same for all types, and the type is a parameter. A Rust trait serves both. Behind `dyn` it works like a common type, and otherwise it is a bound: `T: Source` is a gap for any type that has the trait, and the compiler fills it before the start.

Luca Cardelli and Peter Wegner put the kinds in order in 1985, building on a distinction by Christopher Strachey from 1967 [10]. They name a third kind, **ad hoc polymorphism**: one name stands for several unrelated functions, and the types decide which one is meant. Its best-known form is *overloading*. In Python, `+` adds numbers and joins strings.

Rust has both, and lets you see the difference. This function takes a list in which the types are mixed:

```rust {file=parts/ways.rs}
// Subtype polymorphism: the list may mix the types, and each element decides at run time.
fn total(sources: &[Box<dyn Source>]) -> usize {
    sources.iter().map(|source| source.count()).sum()
}
```

`dyn Source` means "something that has the trait `Source`, and which type it is will turn out". Such things have different sizes, so each sits in a `Box` on the heap. The second function never asks an element for anything:

```rust {file=parts/ways.rs}
// Parametric polymorphism: T is any type, but the same one in the whole list.
fn last<T>(items: &[T]) -> Option<&T> {
    items.last()
}
```

The program puts a folder of two files and a fixed source of forty into one list, and calls `last` with numbers and with words:

```console {os="Linux, macOS"}
$ rustc --edition 2024 parts/ways.rs
$ ./ways
42 notes
Some(2) Some("bank")
```

Leave out `dyn` and `Box` and write both sources directly into a list, and the compiler refuses with "expected `Folder`, found `Fixed`". One list, one `T`.

Aimee uses both within a few lines. `Find` accepts any `Source`: subtype polymorphism, because each finds in its own way. `slices.SortFunc` sorts hits, names or dates: parametric, because sorting is always the same. This gives you a rule for the choice. If the *behavior* differs, take an interface. If only the *type* differs, take a gap.

Is a `map` from names to functions, as in [the section on the letter O](#o-open-for-extension-closed-for-change), a fifth way? You could call it that. Often it is the shortest.

## Composition over inheritance

The class way has a trap that cost it much of its popularity. A dictionary is to keep a log of its changes. What could be simpler than to inherit from `dict` and replace the one method that writes?

```python {file=parts/log_dict.py}
    def __setitem__(self, name, text):
        self.log.append(name)
        super().__setitem__(name, text)


notes = Logged()
notes["a.txt"] = "Ladder"
notes.update({"b.txt": "Chairs", "c.txt": "Ferry"})
print(len(notes), "notes, in the log:", notes.log)
```

`notes["a.txt"] = ...` calls `__setitem__`. How many names will be in the log?

```console {os=all}
$ python3 parts/log_dict.py
3 notes, in the log: ['a.txt']
```

`update` belongs to `dict` and writes directly, without going through our method. Nothing in the call shows it. To inherit safely, you would have to know how the other class works inside, for each method, and in the next version too. Erich Gamma, one of the authors of the best-known book on design patterns, calls inheritance brittle for this reason, and prefers composition [11].

**Composition** means that an object *has* another one as a part, and does not claim to *be* one:

```python {file=parts/log_field.py}
    def __init__(self):
        self._notes = {}
        self.log = []

    def put(self, name, text):
        self.log.append(name)
        self._notes[name] = text
```

There is one way in, `put`, and it writes the log. This version prints all three names. The price is visible at once: everything that others need must be written down, such as `__len__` for the number of notes. That is typing work, and it is also a list of what is allowed.

Go has only composition, by decision of its makers [12]. For the typing work there is a shortcut, *embedding*, and you have already seen it: `type Store struct{ store.Reader }` in the frozen store has a reader as a part and passes `Get` and `Matches` on. It looks like inheritance. The difference is that the inner object never learns that it is inside another one.

Inheritance is still right where a library expects it, and where the child passes the question of the letter L. Then keep it to one level.

## When a principle does harm

In 2016, Dan North gave a talk of five minutes with the title "Why Every Element of SOLID is Wrong" [9]. North's advice is to write simple code. "One reason to change" is vague, because nobody knows the reasons in advance. Instead of keeping old code closed, you can replace it when it no longer fits. And dependency inversion has made many programs depend on frameworks whose only job is to put objects together.

These are strong objections, and each has a true core. Our answer is modest: "simple" is no question that you can ask a piece of code. The five questions are. What comes out of them is a reason to think, and no order to rebuild.

You recognize the overdone kind quickly, and an AI that has been asked for "clean architecture" likes to supply it. For a program that prints one title:

```text
TitleProvider            interface, one implementation
DefaultTitleProvider     calls TitleFormatter
TitleFormatter           interface, one implementation
TitleProviderFactory     makes DefaultTitleProvider
```

Each of the five questions gets a good answer here, and nobody finds the line that prints the title. The Go project warns against it: do not define an interface before there is a use for it, because without a real example you cannot tell whether you need it, let alone which methods [8].

So this is the bill for our own rebuilding, the package `store` before and after, without tests:

| | Before | Now |
|---|---|---|
| Packages | 1 | 4, with the contract test |
| Lines of Go | 446 | 611, of which 110 for the store in memory |
| Packages that `search` needs | 141 | 66 |
| What a page can do with the notes | everything | find, show, add |
| Tests of what happens to a broken file | none | one |

165 more lines have to be read by everybody who works on Aimee from now on. We think that is justified, because the search by meaning is still to come, and it will need the notes too. For a program of 200 lines that you alone use, it would be decoration.

Three questions help with the decision. Has the change that the principle prepares for already happened once? What does it cost if you do the rebuilding only when it happens? Does the code become easier to read for somebody who does not know the plan? With two bad answers, leave the violation where it is, and write a comment that says why.

> **Tip:** Ask an AI for the violation first, and only then for the repair: "Which of the five SOLID principles does this break? Show the line, and describe a change that would hurt because of it." If it can name no such change, there is nothing to repair.

## Exercise: match, repair, let it be

A small ferry has five small programs. They are in `parts/puzzles`.

**Part A: match (15 minutes).** Each program breaks one principle, each a different one. Write down the letter and a change that would hurt.

`a.py` knows the prices:

```python {file=parts/puzzles/a.py}
def price(kind):
    match kind:
        case "car":
            return 12
        case "bicycle":
            return 3
    return 2
```

`b.py` lets passengers on board. The crew only knows that `board` answers yes or no:

```python {file=parts/puzzles/b.py}
class NightFerry(Ferry):
    def board(self, kind):
        if kind == "car":
            raise RuntimeError("no cars at night")
        return True
```

`c.py` adds up the income of a day. Without a `ferry.db` that has tickets in it, it stops with an error, which already tells you something:

```python {file=parts/puzzles/c.py}
def income(day):
    database = sqlite3.connect("ferry.db")
    rows = database.execute("SELECT price FROM tickets WHERE day = ?", (day,))
    return sum(price for (price,) in rows)
```

`d.py` shows the next departure at the pier:

```python {file=parts/puzzles/d.py}
class Office:
    def next_ferry(self): return "14:30"
    def sell(self, kind): return "ticket"
    def cancel_day(self): return "all ferries cancelled"


def sign_at_the_pier(office):
    return "Next ferry: " + office.next_ferry()
```

`e.py` prints a ticket:

```python {file=parts/puzzles/e.py}
def ticket(kind, price):
    tax = round(price * 0.07, 2)
    return f"{kind:<12}{price:>6.2f}\n{'tax':<12}{tax:>6.2f}"
```

**Part B: repair two (30 minutes).** Repair `b.py` and `c.py`. Afterwards, `b.py` runs to its end without a change in the loop, and `income` can be tested without a database.

**Part C: let one be (10 minutes).** Choose one of the other three, and justify in two sentences why it may stay. Then name the event that would change your mind.

**Part D: break the contract (15 minutes).** In `store/memory/memory.go`, let `Get` return `store.Note{}, nil` for a missing note. Predict: does it compile, and which of the six checks fails? Then let an AI look at the changed file alone, without the contract, and ask whether it is correct.

<details>
<summary>Hints for the solution</summary>

**Part A.** `a`: O, each new kind of passenger changes `price`. `b`: L, `NightFerry` does not keep the promise of `Ferry`. `c`: D, the sum depends on SQLite and on the name of a file. `d`: I, the sign holds an object with which it could cancel the day. `e`: S, the tax office and the width of the paper are two reasons.

**Part B.** `b_repaired.py` returns `kind != "car"`. For `c`, the sum gets its prices from a function that is handed over:

```python {file=parts/puzzles/c_repaired.py}
def income(prices, day):
    return sum(prices(day))
```

`from_database` in the same file is one such function. A test hands over another: `lambda day: [12, 3, 2]`.

**Part C.** For `a`: three prices on one screen are easier to check than any construction. It changes when the prices come from the harbor office, or when a second function also asks for the kind. For `d`, in Python, the sign could still call everything, whatever you write in a type hint, so the gain is small. It changes when the sign becomes a device of its own.

**Part D.** It compiles. The check "replace and delete" fails:

```text
storetest.go:185: after Delete: <nil>
```

`claude-haiku-5-5` got the changed file with the question "Is this file correct?" and listed seven points. This is the first, shortened:

```text
1. `Get` (line 36-44) returns `store.Note{}, nil` for a missing name. If
   `store.Reader` promises an error for a missing note (for example
   `fs.ErrNotExist`, as `insert` uses `fs.ErrExist` for conflicts), this is
   a bug. Check the contract in `store`.
```

It found the place, and it could not say more: whether this is a mistake stands in no line of the file. Points 4 and 6 end in the same way, at files it had not read. We looked them up, and there Aimee is right: the words are counted from the same text that `Match` reads, and deleting a name that is not there is no error. So one fault stands among six harmless points, in the same tone, and only the contract tells them apart. The test needs no such list. It names the broken promise.

</details>

### How to check your solution

- Part A: all five letters occur once.
- Part B: `b.py` prints "Come in" and "Please wait". Counter-check for `c`: with the prices 12, 3 and 2 from your test, the sum is 17, and there was no need for tickets in a `ferry.db`.
- Part C: your event is something that you would notice. "If it gets more complicated" is not one.
- Part D: you can name the sentence of the contract that `Get` breaks. `git restore store/memory/memory.go`, and `make test` is green again.

## Summary

- Single responsibility: one reason to change. Ask who wants the change.
- Open-closed: add the next case beside the old ones. You have to know in which direction the program grows.
- Liskov substitution: keep the whole promise, or do not make it. A contract test checks this for every implementation.
- Interface segregation: give each user only what it needs, also as protection against mistakes.
- Dependency inversion: core and technology both rely on an agreement. Check which package its words are in.
- If the behavior differs, take an interface. If only the type differs, take a gap for a type.
- Prefer a part to a parent: composition says what is allowed, inheritance takes everything.
- Each principle costs names, files and jumps. Without a change that would hurt, leave the violation alone.

Birte's waiting list came back, by the way. It was typed in again from the printout, all 31 names. The print page receives a list with one method now, `Names()`.

### Review questions

1. A function reads a file, sorts it and prints it. How do you find out whether it has one responsibility or three?
2. Why does `errors.New("read-only")` in a method not repair a broken contract, although the method reports its error properly?
3. `search` used an interface and depended on SQLite all the same. How could that be?
4. You need one function that reverses a list of notes and also a list of numbers. Interface or generic type?
5. An AI proposes an interface for the only class that sends mails, "to be flexible". What do you ask?

<details>
<summary>Answers</summary>

1. Ask who would want a change: of the file, of the order, of the output. If it is always the same person for the same reason, it is one. The number of steps does not decide.
2. The contract promises that the document is searchable afterwards or has failed. The caller has prepared for these two cases and gets a third.
3. A type in the signature of the interface stood in the package with the SQL. Whoever used the interface imported the package, and with it the driver.
4. A generic type. Reversing is the same for all types, no element has to do anything of its own.
5. Which second implementation there is or soon will be. A stand-in for the tests is a good answer. "One day, maybe" is not.

</details>

### New terms

SOLID principles, single responsibility principle, open-closed principle, Liskov substitution principle, interface segregation principle, dependency inversion principle, subtype polymorphism, parametric polymorphism, ad hoc polymorphism, composition. Short explanations are in the glossary (chapter @glossary).

### What comes next

The `switch` in `importer.Import` is still there, and the store that passes everything on to another store returned in several places without being given a name. It has one. So has the map of formats, and the function handed over to `income`. Programmers have collected such solutions, and chapter @design-patterns goes through twelve of them, with the question of which ones Aimee needs.

## Sources {-}

1. Robert C. Martin: "Design Principles and Design Patterns", 2000, <https://eli.sdsu.edu/courses/fall19/cs635/Principles_and_Patterns.pdf>
2. InfoQ: "Uncle Bob on SOLID, DDD", a conversation with Robert C. Martin, <https://www.infoq.com/podcasts/uncle-bob-solid-ddd>
3. Robert C. Martin: "The Single Responsibility Principle", 8 May 2014, <https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html>
4. Robert C. Martin: "The Open-Closed Principle", The C++ Report, 1996, <https://www.cs.utexas.edu/~downing/papers/OCP-1996.pdf>
5. Barbara Liskov: "Data Abstraction and Hierarchy", OOPSLA '87, Addendum to the Proceedings, October 1987, <https://john.cs.olemiss.edu/~hcc/csci555/notes/localcopy/Liskov_Data_Abstraction_and_Hierarchy_1987.pdf>
6. Robert C. Martin: "The Liskov Substitution Principle", The C++ Report, 1996, <https://cs.utexas.edu/~downing/papers/LSP-1996.pdf>
7. Robert C. Martin: "The Interface Segregation Principle", The C++ Report, 1996, <https://cs.utexas.edu/~downing/papers/ISP-1996.pdf>
8. Go Wiki, "Go Code Review Comments", section "Interfaces", <https://go.dev/wiki/CodeReviewComments#interfaces>
9. Daniel Terhorst-North (Dan North): "Why Every Element of SOLID is Wrong", slides of a talk at PubConf London 2016, <https://speakerdeck.com/tastapod/why-every-element-of-solid-is-wrong>
10. Luca Cardelli and Peter Wegner: "On Understanding Types, Data Abstraction, and Polymorphism", Computing Surveys 17 (4), December 1985, <https://classes.cs.uchicago.edu/archive/2012/spring/22300-1/papers/Cardelli-Wegner.pdf>
11. Bill Venners: "Design Principles from Design Patterns", a conversation with Erich Gamma, 6 June 2005, <https://www.artima.com/articles/design-principles-from-design-patterns>
12. Go, "Frequently Asked Questions", "Why is there no type inheritance?", <https://go.dev/doc/faq#inheritance>

Birte, the allotment association and the ferry are invented.
