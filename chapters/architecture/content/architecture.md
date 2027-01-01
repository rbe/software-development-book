# Software architecture: arranging the whole

**Learning goal:** After this chapter you can name common architectural patterns, choose one for a project and record the decision with its drawbacks.

**Prerequisites:** chapters @design-patterns, @networking and @databases. You need Go, Python, Git and `make`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8 and Python 3.14.4. The answers in part D of the exercise are real: `claude-haiku-5-5`, a small rented model of Anthropic, got each request once on 31 December 2026. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. The parts about data protection were not checked by a lawyer and are no legal advice. State: December 2026.

## Expensive to change: what architecture is

Sunniva runs a campsite with forty pitches. The booking program was written two years ago by Eskil, a nephew, in a single weekend. One morning in March, Sunniva asks for two changes. From this summer on, dogs cost three euros a night. And the bookings have to move, because the online service with the spreadsheet in which they lie closes at the end of the month.

The dogs take Eskil four minutes. The move takes the rest of March. The spreadsheet turns up in sixty-one places of the program: the page for new bookings writes to column F, the invoice reads column F, and the list for the cleaners counts the rows in which column F is empty. "Why did we use a spreadsheet at all?" asks Sunniva. Eskil thinks for a while. "There must have been a reason."

Nobody can tell in advance that dogs are cheap and spreadsheets are expensive, unless they know how the program is arranged. This arrangement is the **software architecture**: the large parts of a system, who knows whom, and the decisions behind it that are expensive to take back. Where the boundary to design lies is a matter of taste. A useful test is the price: what you can change in an afternoon is design.

From this follows what good architecture is for. Martin Fowler wrote in 2003 that one of the most important tasks of an architect is "to remove architecture by finding ways to eliminate irreversibility in software designs" [1]. Had one single part of Eskil's program known the spreadsheet, moving would have been a design question, too.

In a project of your own, you are the architect, whether you like the word or not, and in two years nobody but you will pay. You cannot hand the title to an AI. It builds any architecture you name, in minutes, and one of its own choice if you name none, and it cannot see whether that fits forty pitches or forty countries.

An **architectural pattern** is a proven arrangement for a whole system, as a design pattern is one for a few functions. This chapter shows five of them. They do not exclude each other, and Aimee uses three at the same time.

## Hidden requirements: what nobody writes down

Ask Sunniva what the program must do, and you hear: take bookings, write invoices. That could be built in a hundred ways. The choice between them is made by requirements that nobody mentions, because they seem too obvious or because nobody has thought of them. They describe *how well* the program does its work, and an international standard sorts them: ISO/IEC 25010 names nine groups, among them reliability, security, maintainability and flexibility [2].

Nine nouns do not decide anything yet. Questions about a bad day do:

| Question | At the campsite | For Aimee |
|---|---|---|
| Who looks after it, and when? | Eskil, on Sundays | you, in the evening |
| How many use it at the same moment? | two, in August five | a few |
| What happens if it is down for a day? | a paper list, and swearing | you search by hand |
| What must never be lost, and what never seen? | bookings; who is here with whom | notes; notes |
| What will probably change? | prices, the place of the data | the ways to search, the AI model |
| What will probably stay? | forty pitches | a note is a text with a title |

Write a number behind the answer wherever you can. "Fast" is a wish. "With 2,000 notes, a search answers within half a second" can be tested, and it can turn out to be unnecessary.

The answers contradict each other. A program that keeps running when one computer fails needs a second computer, and with it the troubles of [the next chapter](#chapter-distributed-systems). For a campsite with a paper list, that is a bad deal. So put the answers in order and cross out what you can do without.

These answers belong in a request to an AI as well. "Build a booking program" leaves all six questions open, and the program you get will have answered them silently.

## Client and server

The first pattern is already running on your computer. In the **client-server model**, one side has the data and the rules, and any number of others ask it. Chapter @networking introduced the two roles. As an architecture, the model decides where the truth lives: there is one memory, and what the server says is valid.

In Aimee, `aimeed` is the server. The browser, `clients/ask.py` and the small program in Rust are clients. Remember one rule when you review generated code: a client can be changed by whoever holds it. The form in the browser limits the length of a title, and that is a courtesy. The check that counts happens in the server.

Without the server, or without the way to it, no client can do anything. On a hike without a network, Aimee knows nothing. The alternative is that every device has all the notes. Then nobody has to ask, and two devices may hold two different truths. That is the subject of [the next chapter](#chapter-distributed-systems).

## Layers

The second pattern arranges the inside of a program. In a **layered architecture**, the parts lie on top of each other, and each uses only what lies below. The usual order is: pages on top, rules in the middle, database at the bottom.

Most programs you will meet look like this, for good reasons. Everybody understands the drawing, and there is an answer to "where does this belong?". Aimee took this step in chapter @design, when all imports began to lead downwards.

The pattern has two costs. The first is the walk through all floors: a new field, say a color for each note, changes the page, the rules, the database and everything that passes the color on. The second is less visible. What lies at the bottom is what everything else stands on. In the usual order, the rules of the campsite stand on the spreadsheet. That is exactly Eskil's March.

Chapter @solid turned this arrow around at one place: the search asks an interface, and the database follows it. So the next step is to do on purpose, for the whole program, what was done there once.

## Ports and adapters (hexagonal architecture)

In the **hexagonal architecture**, the rules stand in the middle, and everything technical stands around them. Alistair Cockburn described it in 2005. A program should work the same whether people, other programs or tests drive it, and it should be possible to develop and test it "in isolation from its eventual run-time devices and databases" [3]. The six sides have no meaning. The drawing only needed room for several neighbors, so Cockburn's second name says more: **ports and adapters**.

- A *port* is a conversation that the inside is ready to have, written down in its own words: "store this document", "which notes match?". It has nothing to do with port 8080.
- An *adapter* translates between a port and a technology: HTTP, SQL, the folder of notes. It is the pattern of chapter @design-patterns, one size larger.

![Three drawings of the same parts. In layers, the arrows lead from the pages to the rules and on to the database. With ports and adapters, the pages and the database both point at the rules. As services, pages, search and login are separate programs, and two databases stand below.](../images/architecture-patterns.svg)
*Figure: The same Aimee, arranged three times. Compare the arrow at the blue box: on the left the rules need the database, in the middle the database follows the rules. Dashed lines go over a network.*

Robert C. Martin, "Uncle Bob", drew several related ideas together in 2012 under the name "The Clean Architecture", hexagons included. What they share is one rule: "source code dependencies can only point inwards" [4]. It is dependency inversion from chapter @solid on a large scale. There it held for one interface, here it holds for the border around everything that makes the program what it is. For Martin, "The Web is a detail. The database is a detail" [4]. That is worded sharply, and you may disagree: whoever has ever moved a database under a running service will not call it a detail. The rule is still useful, because it keeps such a move away from the rules.

### Where Aimee broke the rule

Look for the inside of Aimee as chapter @design-patterns left it. The rules for notes are there, but they lie around:

- Is this title allowed? `api` and `web` each asked that for themselves.
- What is a new note called, and what if the name is taken? A helper in `store` knew it, and every store had to call it correctly.
- A file that has become unreadable: does its old version stay? That was decided in `cmd/aimeed`.
- And the query language, the innermost part of all, contained SQL.

Every test was green, and the next change would have hurt in each of the four places.

The new package `core` collects them. It is the inside, so it has to work without everything outside, and you can try that out: build the inside first, and write its most important rule yourself.

Commit your work and make a branch. From the folder `architecture` of [software-development-examples](https://github.com/rbe/software-development-examples), copy only the folder `core`, the file `store/memory/memory.go` and the file `parts/your_turn.patch`. The patch empties one function in `core/aimee.go`, so apply it before you look:

```console {os=all}
$ git switch -c architecture
$ git apply parts/your_turn.patch
$ go test ./core
--- FAIL: TestNoteIsNeverReplaced (0.00s)
    aimee_test.go:33: got , <nil>, want 2026-05-14-wash-the-car.txt
...
```

Pages, interface and database do not compile at the moment, and the core does not mind. Write `Add`, which stores a new note and returns its name (20 minutes):

1. `document.CleanTitle` checks the title. If it objects, return its text as a `Refused`.
2. A text that is not valid UTF-8 is `Refused` too.
3. The name comes from `document.FileName`, with today's date from `a.clock()`.
4. `a.Restore(Note{name, title, text})` stores the note. If the error is `fs.ErrExist`, the name is taken: try again with `-2` in front of `.txt`, then with `-3`, until one is free.
5. Any other error goes back to the caller.

You are done when `go test ./core` is green. Commit, and only then copy the whole folder `architecture` over your `aimee`. The old homes of the rules have to go, or their tests will no longer compile:

```console {os=all}
$ git rm -r search
$ git rm store/store.go store/user.go store/write.go store/sqlite/clock_test.go
$ git rm query/sql.go query/sql_test.go web/password.go web/bench_test.go
$ git rm cmd/aimeed/follow.go cmd/aimeed/follow_test.go
$ git diff --stat
$ git status --short
```

As in section @copy-a-new-state-and-keep-your-own, look for work of your own among the files that were replaced. **What changed**, in reading order:

| File | What it does |
|---|---|
| `core/ports.go` | new, 63 lines: what the core expects of a place for notes |
| `core/aimee.go` | new, 93 lines: the rules, and your `Add` |
| `store/sqlite/users.go` | answers whether a password is right, and keeps the hash to itself |
| `web/pages.go`, `api/api.go` | only translate between the web and the core |
| `cmd/aimeed/main.go` | puts the parts together |

Then `make` and `make test`, and commit. This is one of the ports of `core`, in full:

```go {file=core/ports.go}
type Writer interface {
	// Put stores a document from the folder, or replaces its older version.
	// The error is fs.ErrExist if the name belongs to a note without a file
	// and with another content.
	Put(d *document.Document) error
	// Insert stores a document that has no file.
	// The error is fs.ErrExist if the name is taken.
	Insert(d *document.Document) error
	// Delete removes a note. A name that is not there is no error.
	Delete(name string) error
}
```

No table, no transaction, no file name with `.db`. The port speaks of documents and names, because it was written from the inside. A `Reader` finds notes, a `Remover` takes away those without a file, and `core.Notes` is all three together. The two adapters `store/sqlite` and `store/memory` now only keep things.

The rules are methods of one type, `core.Aimee`. This is how our `Add` finds the name, after the title and the text have been checked. Compare it with yours, or ask `git diff core/aimee.go`:

```go {file=core/aimee.go}
	first := document.FileName(a.clock().Format("2006-01-02"), title)
	name := first
	for number := 2; ; number++ {
		err := a.Restore(Note{name, title, text})
		if !errors.Is(err, fs.ErrExist) {
			return name, err
		}
		name = fmt.Sprintf("%s-%d.txt", strings.TrimSuffix(first, ".txt"), number)
	}
```

The core asks the clock, builds the name and tries the next one if the place for notes says "taken". A third store would need nothing of this.

On the other side of the core, the pages and the JSON interface have become translators. This is all that `api` still does with a new note, apart from reading and writing JSON:

```go {file=api/api.go}
	name, err := s.aimee.Add(note.Title, note.Text)
	var refused core.Refused
	if errors.As(err, &refused) {
		send(w, http.StatusBadRequest, Problem{Error: refused.Error()})
		return
	}
```

The core says "refused, because a note needs a title". That this is a `400` is knowledge of the web, and it stays there.

One place has to know everybody, or nothing would ever be connected. That is `cmd/aimeed`, and this line does the work:

```go {file=cmd/aimeed/main.go}
	aimee := core.New(ways(notes), notes, time.Now)
```

### A border that is guarded

A rule that lives only in a drawing lasts until the first tired evening. So a test in `core` asks Go for all packages that the core needs, directly or through others:

```go {file=core/aimee_test.go}
	const own = "example.org/aimee/"
	inside := []string{own + "core", own + "document", own + "query"}
	taboo := []string{"net", "net/http", "html/template", "encoding/json",
		"database/sql"}
	for _, name := range strings.Fields(string(list)) {
		first, _, _ := strings.Cut(name, "/")
		library := strings.Contains(first, ".") // such as modernc.org or example.org
		if library && !slices.Contains(inside, name) || slices.Contains(taboo, name) {
			t.Errorf("the core knows %s", name)
		}
	}
```

Predict what happens if you add the line `_ "net/http"` to the imports in `core/aimee.go`, then run the test:

```console {os=all}
$ go test ./core
--- FAIL: TestTheCoreKnowsNothingOutside (0.04s)
    aimee_test.go:110: the core knows net
    aimee_test.go:110: the core knows net/http
```

Take the line out again. With `_ "example.org/aimee/store/sqlite"` in its place, no test is needed: `store/sqlite` already imports the core, and Go refuses a circle with "import cycle not allowed".

Would this test have found the SQL in the query language? It would not. `query/sql.go` imported nothing suspicious. It put texts together, and that these texts were SQL is visible only to a reader. The function has moved to `store/sqlite`. The visitor from [the last chapter](#chapter-design-patterns) made that easy: a visitor may stand in another package. A test guards the border that somebody has thought of. For the rest, somebody has to read.

In Rust, the border can be stricter: put the core into a crate of its own, and leave the database out of its `Cargo.toml`. Then the core cannot name it. Python checks nothing by itself, so there a test has to read the imports, as it does here.

### What it costs

The core has a method such as `Get` that only passes a question on. Whoever reads the code for the first time has to follow a call through an interface to find the SQL. And the port is a narrow door: if SQLite can do something special, the core gets it only after you have found words for it that a list in memory can fulfill as well.

For a program that takes a form and writes a row, all this is a waste. There are no rules that need protection. The pattern pays when the rules are worth testing by themselves, when a technology is likely to be replaced, or when a second way in is coming. Aimee has all three ahead of it.

## Privacy by design: answers instead of data

An architecture also decides who gets to see what. Data protection law asks for this early: under article 25 of the European GDPR, whoever is responsible must take measures "both at the time of the determination of the means for processing" and while the data is processed [5]. In plain words: think of it while you draw, and keep to it later. The idea is called **privacy by design**, and two of its tools are arrangements that you can build.

### The first tool: ask a question

Until now, `web` asked the store for a user at every page and received a number, a name and the hash of the password. It needed the hash once, at the login, and there only for a yes or no. On every other page the hash lay around in the memory of a part that writes HTML. One careless line in a template would have been enough to print it.

The remedy changes the question. This is what the pages may ask now:

```go {file=web/web.go}
type Users interface {
	UserByPassword(name, password string) (login.User, error)
```

The part that has the data does the work and gives the smallest answer that helps:

```go {file=store/sqlite/users.go}
	hash := login.Nobody
	err := s.db.QueryRow("SELECT password FROM users WHERE name = ?", name).Scan(&hash)
	if err != nil && !errors.Is(err, sql.ErrNoRows) {
		return login.User{}, err
	}
	if !login.Check(password, hash) {
		return login.User{}, fmt.Errorf("user: %w", fs.ErrNotExist)
	}
	return s.user("name = ?", name)
```

A `login.User` consists of a number and a name, so there is no hash to leak. And the answer to a wrong password is the same as to an unknown name. `login.Nobody` is a hash that fits no password: with it, the calculation takes about as long for a name that does not exist. The pages could not even betray who has an account, because they do not know.

This is **answers instead of data**: a part offers named questions and never the whole record. The Security Book builds a shop on this idea, in ["A Shop That Does Not Know Its Customers"](https://github.com/rbe/security-book/blob/main/chapters/online-shop/content/online-shop.md). The price is work. Every new wish needs a new question, and somebody has to decide whether it may be asked. With the whole record at hand, that decision is made silently, by whoever writes the next page.

### The second tool: a number for each purpose

At the campsite, a barrier opens for guests at night, and the bar writes drinks on their bill. Both have to recognize a guest, and the obvious way is one guest number for everything. Then somebody steals two harmless lists, puts them side by side, and reads: guest 17 came home at 03:40, after eleven beers.

The register in `parts/campsite.py` gives each guest a random number for each purpose, and keeps the table that translates them to itself:

```python {file=parts/campsite.py}
    def add(self, name, first, last):
        self.guests.append((name, first, last))
        given = {}
        for purpose in ("gate", "bar"):
            given[purpose] = secrets.token_hex(4)
            self.ids[purpose, given[purpose]] = len(self.guests) - 1
        return given
```

The bar has to know only whether Runa is still a guest and may pay later. So it does not get the dates of the stay, it gets an answer:

```python {file=parts/campsite.py}
    def is_here(self, purpose, guest_id, day):
        place = self.ids.get((purpose, guest_id))
        if place is None:
            return False
        _, first, last = self.guests[place]
        return first <= day <= last
```

The program then plays the thief: `join` puts two lists together wherever they have the same number. Predict the four lines:

```console {os=all}
$ python3 parts/campsite.py
may pay later: True
the bar with the number of the gate: False
one number: {17: ('back at 03:40', 'eleven beers')}
one number for each purpose: {}
```

With one number, the lists fit together. With a number for each purpose, nothing is left over. An identifier that stands for a person and can be translated back only with a separate table or key is a **pseudonym**. The login through another service, from chapter @login, knows the idea as well: OpenID Connect describes identifiers that differ for each application, so that two applications cannot compare them [6].

The idea has limits:

- The number has to be random. A hash of the e-mail address looks random, but anybody with a list of addresses can calculate it too.
- The lists can still betray people by other means. If only one guest came home at 03:40 and only one bill grew until 03:30, no number is needed.
- A pseudonym makes nobody anonymous. As long as the table exists, this remains personal data [7], with all duties.

In Aimee there is only one purpose so far, so it has no such numbers. The first occasion will be the day on which something about its users goes to another service.

### What the border does not hold

Both tools work against mistakes and against stolen lists. They do not stop somebody who has broken into `aimeed` itself, because pages, core and store share one memory. The Security Book sorts networks into zones for this, in ["Understanding and Planning Firewalls"](https://github.com/rbe/security-book/blob/main/chapters/planning-firewalls/content/planning-firewalls.md): things that deserve different trust are separated, so that a break-in ends at a border. For programs, this means: if the register of guests has to survive a break-in at the bar, it must be a program of its own, on a computer of its own, and still answer only questions. That is one good reason for the pattern that comes next.

## Monolith and microservices

`aimeed` is a **monolith**: one program that is built, started and updated as a whole. The word sounds like a reproach, but it only describes the delivery. Inside, a monolith can be in excellent order.

The other end is an arrangement of **microservices**. James Lewis and Martin Fowler described the style in 2014 as developing one application "as a suite of small services" [8]. Each runs by itself, can be replaced without the others, and keeps its own data. They talk over the network.

The network is where the bill comes from. `parts/calls` asks for the same note twice, once by a call inside the program and once over HTTP on the same computer. Guess the ratio before you look:

```console {os=all}
$ go test -bench . ./parts/calls
BenchmarkInside-4     	44148872	        26.77 ns/op
BenchmarkOverHTTP-4   	   18714	     61479 ns/op
```

That was on a virtual machine with four CPUs of an Intel Xeon at 2.1 GHz. The call took 27 nanoseconds, the request 61 microseconds, about two thousand times as long. In a second run it was 38 microseconds, still more than a thousand times. And no cable was involved yet. One such request bothers nobody. A page that needs forty of them, one after the other, is slow. Worse, a call inside the program arrives, and a request may not. What to do then fills [the next chapter](#chapter-distributed-systems).

| | Monolith | Microservices |
|---|---|---|
| Start, update, watch | one program | each one, and the network between them |
| A change through several parts | one commit | an agreement, and old and new side by side |
| A part crashes | often everything stops | the rest may go on, if it was built for that |
| Languages and hardware | the same for all | each part its own |
| Wrong border between two parts | move some functions | move a border between programs, data included |

Microservices solve above all a problem of people: many teams that would otherwise wait for each other. Melvin Conway observed in 1968 that organizations produce designs which are copies of their own communication structure [8]. Read it backwards for yourself: one person with twelve services has the meetings of twelve teams, alone.

Fowler's advice from 2015 is to start with a monolith. Almost all successful stories with microservices that he had heard of began with one that had grown too large. The objection is there as well: splitting later is hard, and whoever starts with services gets used to the work with them early [9]. The last row of the table supports Fowler. You do not know the right borders at the beginning, and in a monolith a wrong one is cheap.

So Aimee stays one program with borders inside. If a part ever has to leave, `core` shows where to cut. And there is a candidate: the AI models of part III run best in Python and may want another computer. That is a reason. "Large companies do it" is none.

## Event-driven architecture

So far, whoever wanted something asked for it and waited. In an **event-driven architecture**, a part announces that something *has happened*, and does not know who listens. The announcement is an *event*. "Send Noor a mail!" is an order. "A note was added" is an event, and mails, statistics and backups can each make of it what they like.

You know the seed of this. In chapter @design-patterns it was the observer. As an architecture, a queue is added between both sides, and so the listener does not even have to be there. In `parts/events/main.go`, two notes are announced:

```go {file=parts/events/main.go}
	events := make(chan Added, 10) // the queue: up to ten events wait here
	var mails atomic.Int32

	for _, title := range []string{"Ladder", "Heating"} {
		fmt.Println("stored:", title)
		events <- Added{title}
	}
	fmt.Println("mails sent:", mails.Load())
```

The part that sends the mails is started only after that:

```go {file=parts/events/main.go}
	done := make(chan bool)
	go func() { // the part that sends mails starts late
		for range events {
			mails.Add(1)
		}
		done <- true
	}()
```

At the end, the program closes the queue, waits for `done` and prints the number again. What stands in the output?

```console {os=all}
$ go run ./parts/events
stored: Ladder
stored: Heating
mails sent: 0
mails sent: 2
```

Both notes were stored although nobody could send a mail, and no mail was lost. That is the gain: the parts need each other neither by name nor at the same time.

The zero in the third line is the price. For a while, the parts of the system know different things. Somebody who asks at the wrong moment gets an old answer. And the way of a note through the program stands nowhere any more. Fowler names this as the danger: such a flow can be hard to see, because it is "not explicit in any program text" [10]. If the mails stay away one day, nothing turns red. You have to notice that something did *not* happen.

Use events where the announcer really does not care about the outcome. Where the answer is needed to go on, ask. Our queue also forgets everything when the program ends. How a queue survives that comes in [the next chapter](#chapter-distributed-systems).

In Aimee, the folder of notes is the source of events: `watch` announces new, changed and deleted files. The core does not listen to `watch`, though. `cmd/aimeed` stands between them and calls `Take` or `Forget`, so that you can still read in one place what happens.

## Domain-driven design: speak the language of the subject

All patterns up to here say how the parts are connected. They do not say *which* parts there should be. For that you have to leave the computer and listen to Sunniva.

Sunniva says "pitch", "arrival day" and "long-term guest". Eskil's program says `row`, `column F` and `type 3`. Every conversation between the two needs a translator, and everything that gets lost there becomes a fault in the program. When a long-term guest leaves for a week, is the pitch free? Sunniva knows the answer at once. The program has no word for the question.

**Domain-driven design** starts here. Eric Evans described it in the book of the same title, from 2004 by Evans's own count [11]. The domain is the field in which the program is used, here the running of a campsite. The code should be built around a model of it, and the most important tool costs nothing: a **ubiquitous language**, one language that people use when they talk about the subject and that the code uses too. In Evans's words, "a change in the language is a change to the model" [11]. If Sunniva starts saying "seasonal pitch", something should be renamed.

A test for your own code: read a function aloud to somebody who knows the subject and cannot program. In `core` you find `Add`, `Remove`, `Restore`, `Note`. `Forget` for a note whose file is gone will be understood. At `Insert` it becomes technical, but there we are at the port.

### One word, two meanings

A language has borders. At the reception, a "guest" is somebody with an address and a bill. At the bar, it is an open tab. At the gate, it is something with a license plate. A single type `Guest` for all three would have twenty fields, and each of the three would trip over those of the others. Evans calls the area in which a word has exactly one meaning a **bounded context**. In each one, "guest" is small and clear, and at the border somebody translates. The register from [the section on privacy](#privacy-by-design-answers-instead-of-data) did that, with a pseudonym as its dictionary.

Aimee has the same situation with "note":

| Where | What a note is there |
|---|---|
| `importer.Note` | a date, a title and a text, freshly taken from a foreign file, still without a name |
| `core.Note` | a name, a title and a text, stored and found |
| `api.Note` | what programs are promised in JSON; it may not change when the core does |

Three types with nearly the same fields look like a repetition that wants to be tidied up. They change for different reasons, and that is why they stay apart. A user does not appear in the table at all: who may come in is a subject of its own, so `login` has become a package beside the core, and neither knows the other.

The price of all this is conversation. It is worth it where the subject is difficult and the rules are many. If a program only stores and shows forms, the names of the fields are model enough. With an AI, the language pays twice: a short list of your words with their meanings, given along with the request, keeps it from calling the same thing `item`, `entry` and `record` in three files.

## Record the decision

Back to the most expensive sentence of this chapter: "There must have been a reason." Whoever finds an old decision without its reason can only believe in it or overturn it, both blindly. That is how Michael Nygard put it in 2011, together with a remedy [12].

An **architecture decision record** is a short text about one decision, kept in the repository beside the code. It has a title, a date and a status, and then three parts: the context, the decision, the consequences. This is Aimee's first one, `docs/decisions/0001-one-program.md`, without its title and date:

```text
Context
Aimee has pages, an interface for programs, a search and a database.
One person looks after it, on one computer. A few people use it.

Decision
We build all of it into one program, aimeed, and separate the parts
by packages.

Consequences
- One thing to start, to watch and to update. A search is a function
  call and cannot get lost on the way.
- All parts stop and start together. A fault that ends the program
  ends all of it.
- All parts in the program share a language, Go. A part in Python
  needs a program of its own.
- We look at this again when one part needs other hardware than the
  rest, or when somebody else looks after it.
```

What makes it useful:

- **The context has facts.** "One person, one computer" can be compared with the present in two years. If it no longer holds, the decision is open again.
- **The drawbacks are in it.** A record that names only advantages is an advertisement. Two of the four points here hurt.
- **It says when to think again.** Without that line, you argue about the same question every spring.
- **It is never rewritten.** If you decide otherwise, write a new record and set the status of the old one to "superseded by 7". The mistake of the past was a decision too, and it explains the code from that time.

Not every choice deserves one. Ask whether it would be expensive to take back, and whether somebody will ask "why?". For Aimee that gave three records: one program, the core without technology, and the login that gets only answers.

Give the records to an AI along with the request. The code shows it what you did, and only these files say why. Do not let it invent the reasons afterwards, though: it can write a convincing context for any decision, the spreadsheet included.

## Exercise: take away the database

Make a branch first, so that you can go back.

**Part A: predict (5 minutes).** The notes are to live in a list in memory. Users and logins stay in SQLite. Write down which files under `core/`, `web/`, `api/`, `store/` and `cmd/` you will have to change.

**Part B: exchange (25 minutes).** Do it. The adapter is there: `memory.New()`. When everything runs again, let Git show the result:

```console {os=all}
$ go build -o bin/ ./cmd/aimeed
$ git diff --stat
```

Start `bin/aimeed`, search for something, add a note on the page, and restart.

**Part C: record (20 minutes).** Would you want to keep it that way? Write `docs/decisions/0004-....md`, at most half a page, about where Aimee keeps its notes: SQLite or memory. ([The next chapter](#chapter-distributed-systems) brings its own record 0004. Give yours the next free number if you keep it.) Name at least two drawbacks of what you choose, and the condition under which you would decide again.

**Part D: a foreign plan (15 minutes).** Ask an AI: "Suggest an architecture for the booking program of a campsite." Then answer the six questions from [the section on hidden requirements](#hidden-requirements-what-nobody-writes-down) for Sunniva's campsite, and ask again with your answers in the request. Compare the two suggestions, and the number of programs in them. Does either one name a drawback of its own?

<details>
<summary>Hints for the solution</summary>

**Part A and B.** Only `cmd/aimeed/main.go` changes. `parts/in_memory.patch` has a complete solution, and `git apply parts/in_memory.patch` puts it in. The heart of it are four lines:

```go
	users, err := sqlite.Open(database, time.Now)
	// ... the check of err as before
	defer users.Close()
	notes := memory.New()
```

Then `web.New` gets `users` in place of `notes`. The block about files that went missing while the service was not running can go, because after a start the memory is empty. `Len` is missing in `store/memory`. The number of files that `watch.Look` found does as well.

**Part C.** There is no single right answer. For SQLite speaks that notes from the page have no file: in memory they are gone after a restart, and you have just seen it. For memory speaks that there is one file less to back up. A good condition would be: "again, as soon as every note has a file".

**Part D.** Look at whether the second answer has become smaller, and whether it names drawbacks. If it still suggests several services for two users and Eskil's Sundays, ask which of your answers calls for them.

Our two answers came from `claude-haiku-5-5`. Without the six answers, it drew seven components: an application, a PostgreSQL database and a queue for the mails, so three programs, and outside of them a payment service. With them, it says near its beginning:

```text
Forty pitches and two to five users at once do not need microservices, a
message queue or a cluster. The hard parts are not load. They are double
bookings, nobody being on call, and a system that is still usable on a bad day.
```

One application and one database are left, or even a single program if the database is a file. The queue and the payment while booking are gone. In exchange came a printed list of arrivals, a backup and a restore to practice once a season. Both answers thought of something that Sunniva had not said: the *database* must refuse the same pitch twice for the same night.

What is missing in both is the price. Neither says what speaks against its own plan, although the second adds at its end that buying a finished program is often better. And one sentence of the second cannot work: the list is to be printed "on the morning of any day the program is down". By then it is too late for that.

</details>

### How to check your solution

- Part B: `git diff --stat` shows one file, `cmd/aimeed/main.go`, and `git diff --stat -- core` shows nothing. The search finds the same notes in the same order as before. `make test` is green.
- Counter-check: put `_ "database/sql"` into the imports of `core/aimee.go`. `go test ./core` must now fail with "the core knows database/sql". Take the line out again.
- Part C: somebody who does not know Aimee can say after reading what speaks *against* your decision.
- Part D: each part in the second suggestion is there because of one of your six answers.

## Summary

- Software architecture is the arrangement of the large parts, and the decisions that are expensive to take back. Good architecture keeps their number small.
- The choice depends on requirements that nobody mentions. Ask about the bad day, and put the answers in order.
- Client and server: one place has the truth. Layers: each uses the one below. Ports and adapters: everything technical points at the rules. A monolith is delivered as a whole, microservices one by one. Events announce and do not wait.
- Aimee is a client-server system and a monolith with a core that knows neither database nor web. A test guards the border.
- Give answers instead of data, and a random identifier for each purpose. Then a mistake or a stolen list tells little.
- Use the words of the subject in the code, and separate the areas in which a word means something else.
- Write down the decision, its reasons and its drawbacks on half a page, beside the code.

Sunniva's bookings now lie in a database, and one single file in the program knows it. Beside it lies Eskil's first decision record, about the old spreadsheet. The context consists of one sentence: "It was already open in the browser."

### Review questions

1. In a layered architecture and in a hexagonal one, a page calls the rules and the rules cause the database to store something. What is the difference?
2. Why did the test for the imports not notice that the query language contained SQL?
3. A program for deliveries asks the customer file: "Give me customer 4711." How would you change the question?
4. An AI suggests seven microservices for a program that you look after alone. Which costs do you ask about first?
5. What must be in a decision record so that it is still useful in two years?

<details>
<summary>Answers</summary>

1. The direction in which the code depends. In layers, the rules import the database. In the hexagon, the rules contain an interface, and the database adapter imports the rules. The calls run the same way in both.
2. It compares imports. The SQL consisted of texts, for which nothing has to be imported.
3. For example: "Where does parcel c41 go?" The answer is an address, without the date of birth, orders or bank details, and the number is one that is used only for deliveries.
4. Who starts, updates and watches seven programs, and what does each one do when another does not answer? Then: which of your requirements needs this?
5. The facts at the time, the decision, the consequences including the bad ones, and best of all the condition under which it is to be looked at again.

</details>

### New terms

software architecture, architectural pattern, client-server model, layered architecture, hexagonal architecture, privacy by design, answers instead of data, pseudonym, monolith, microservice, event-driven architecture, domain-driven design, ubiquitous language, bounded context, architecture decision record. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee is one program on one computer, and that was a decision with a reason. Now put the notes on a second laptop and take it on a train. Two people write in the same note, neither can ask the other, and somewhere after the third tunnel the network comes back. Which of them is right? Chapter @distributed-systems begins there.

## Sources {-}

1. Martin Fowler: "Who Needs an Architect?", IEEE Software, 2003, <https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf>
2. arc42 Quality Model, "ISO/IEC 25010", with the nine characteristics of the edition of 2023, <https://quality.arc42.org/standards/iso-25010>
3. Alistair Cockburn: "Hexagonal architecture", 4 September 2005, <https://alistair.cockburn.us/hexagonal-architecture/>
4. Robert C. Martin: "The Clean Architecture", 13 August 2012, <https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html>
5. Regulation (EU) 2016/679 (GDPR), article 25, <https://legislation.gov.uk/eur/2016/679/article/25/2016-04-27>
6. OpenID Foundation: "OpenID Connect Core 1.0", definition of "Pairwise Pseudonymous Identifier", <https://openid.net/specs/openid-connect-core-1_0-29.txt>
7. European Data Protection Board: summary of the Guidelines 01/2025 on pseudonymisation, February 2025, <https://edpb.europa.eu/system/files/2025-02/edpb_summary_202501_pseudonymisation_en.pdf>
8. James Lewis and Martin Fowler: "Microservices", 25 March 2014, with the quote by Melvin Conway, <https://www.martinfowler.com/articles/microservices.html>
9. Martin Fowler: "MonolithFirst", 3 June 2015, <https://martinfowler.com/bliki/MonolithFirst.html>
10. Martin Fowler: "What do you mean by 'Event-Driven'?", 7 February 2017, <https://www.martinfowler.com/articles/201701-event-driven.html>
11. Eric Evans: "Domain-Driven Design Reference", 2015, a summary of the patterns in the book "Domain-Driven Design", <https://domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf>
12. Michael Nygard: "Documenting Architecture Decisions", 15 November 2011, <https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions>

Sunniva, Eskil, Runa and the campsite are invented.
