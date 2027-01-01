# Distributed systems: when a part is missing

**Learning goal:** After this chapter you can predict what a distributed system does during an outage, and build it so that a repetition does no harm.

**Prerequisites:** chapters @concurrency, @networking and @databases, and chapter @architecture. You need Go, Python, Rust and `make`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4 and Rust 1.93.1. Both devices were folders and processes on one computer, and a small program damaged the connection between them. The answer of the AI in part D comes from claude-haiku-5-5, on 31 December 2026, and ran with requests 2.34.2. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. Two real computers were not tried out. State: December 2026.

## Two laptops, one note: why the network changes everything

Kaja and Ulf look after church organs. Kaja is on the train home from St. Anne, with a laptop on the folding table and no reception. The parish wants to play with another choir, so the note has to change: "Tuned to 440 Hz." In the workshop, on the other laptop, Ulf opens the same note at the same minute. The parish has just called. "Tuned to 442 Hz. Next visit: 3 March."

An hour later, both laptops are on the same network again. Whose note is right? Both are, and each lacks something that only the other one knows.

Until now, Aimee was one program with one database. Whoever wanted to know something asked there. Now there are two places, and between them lies a network that is sometimes missing. A **distributed system** consists of several computers that work on something together and can talk only by sending messages. You own one already if your phone and your laptop show the same calendar.

What does the network change? Engineers at Sun Microsystems collected eight assumptions that everybody makes at first and that all turn out wrong. Bill Joy and Tom Lyon began the list, L. Peter Deutsch added three, and James Gosling the last one. They are known as the *fallacies of distributed computing* [1]:

| The assumption | What Kaja would say |
|---|---|
| The network is reliable. | Tunnel. |
| Latency is zero: an answer takes no time. | It takes long enough to look out of the window. |
| Bandwidth is infinite. | Photos of the pipes go in the evening, at home. |
| The network is secure. | It is called "Train-WiFi-Free". |
| The way through the network never changes. | Another one after every station. |
| There is one administrator. | One for the train, one for the workshop, none on Sundays. |
| Transport costs nothing. | Abroad, the phone company sees that differently. |
| The network is the same everywhere. | Two laptops, two systems, two ideas of a file name. |

Two devices of your own are enough for all this, and then nobody but you clears up the conflicts. Keep the first line of the table at hand when you read code from an AI: it often calls another computer as if it were a function next door.

### Two devices on one computer

You do not need a second laptop to try it out. We build a package `sync` and a program `aimee-sync`, which keeps two folders of notes alike. `aimeed` then sees a note from the other device as a new file.

### Your turn: which text knows more? (15 minutes)

The smallest and most important part you write yourself. When the train meets the workshop, one of two texts may be the newer one. Reading them does not tell which. So each device numbers its changes, and every text carries a small table: up to which change of each device does this text know? `{"workshop": 1, "train": 3}` knows change 1 of the workshop and everything up to change 3 of the train.

Copy `sync/version_test.go` from the folder `distributed-systems` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into a new folder `sync` in your `aimee`. Beside it, write `sync/version.go` with a type and a method:

```go
type Version map[string]int

func (v Version) Includes(other Version) bool
```

`Includes` says whether `v` knows everything that `other` knows. That is so if no device has a higher number in `other` than in `v`. A device that is missing in a table counts as 0, and a Go map answers 0 for a missing key anyway. You are done when this is green:

```console {os=all}
$ go test ./sync
```

Predict one case before you look at the test: the workshop has `{"workshop": 4}`, the train `{"workshop": 1, "train": 4}`. Which of the two includes the other?

### Copy the rest

You know the four steps from section @copy-a-new-state-and-keep-your-own: commit, branch, copy, look. Copy the content of the folder `distributed-systems`:

```console {os=all}
$ git add sync
$ git commit -m "Compare what two texts know"
$ git switch -c sync
$ git diff --stat
 .gitignore |  4 ++++
 Makefile   | 10 +++++++---
 README.md  | 28 ++++++++++++++++++++++++++++
 ...
```

`sync/version.go` is in your list too, because ours replaced yours. Read `git diff sync/version.go` and keep ours: it has a few more lines, which the rest needs. Ours goes through `other` and returns `false` at the first higher number. **What changed**, in reading order:

| File | What it does |
|---|---|
| `sync/version.go`, `sync/change.go` | when is a text newer, and what happens with two that contradict each other (141 lines, new) |
| `sync/replica.go`, `sync/exchange.go` | one device with its notes, and the meeting of two (276 lines, new) |
| `cmd/aimee-sync/main.go` | the program: wait for the other device, or connect to it (new) |

`git status --short` names the rest: `sync/folder` and `sync/wire` for files and HTTP, a decision record, and small programs in `trials` and `clients`. Now `make` and `make test`.

### The first exchange

Open two terminals in the folder `aimee`. Each one plays a device. The first is the workshop, and it waits for connections:

```console {os="Linux, macOS"}
$ export AIMEE_SYNC_KEY="practice key, only for this book"
$ export AIMEE_NOTES=workshop AIMEE_DEVICE=workshop
$ mkdir workshop
$ echo "Organ, St. Anne: tuned to 442 Hz." > workshop/2026-10-02-organ.txt
$ bin/aimee-sync serve
Waiting on http://127.0.0.1:8070
```

The second one is the laptop on the train. It connects:

```console {os="Linux, macOS"}
$ export AIMEE_SYNC_KEY="practice key, only for this book"
$ export AIMEE_NOTES=train AIMEE_DEVICE=train
$ mkdir train
$ bin/aimee-sync once http://127.0.0.1:8070
fetched 1, delivered 0, conflicts 0
$ bin/aimee-sync once http://127.0.0.1:8070
fetched 0, delivered 0, conflicts 0
```

Without the key, the workshop answers nobody. Between two real computers, a program in front has to add TLS, as in chapter @networking. For that reason `aimee-sync` refuses an address with `http://` that leads away from this computer.

## Partial failure

When a program on one computer crashes, it is gone completely. In a distributed system, one part fails and the others go on. This is a **partial failure**, and what makes it nasty is that the others cannot see which part it was. In 1987 Leslie Lamport put it like this on a bulletin board at work: "the failure of a computer you didn't even know existed can render your own computer unusable" [2].

Let us cause one. `trials/line.py` stands between the two devices and passes everything on, except the first change that comes by. With `request`, that change never reaches the workshop. With `answer`, it does, and then the answer is lost. This is the middle of it:

```python {file=trials/line.py}
        if fault == "request":
            return  # nothing is passed on, and the connection closes
        for _ in range(2 if fault == "twice" else 1):
            other = HTTPConnection(ADDRESS, timeout=10)
            other.request(self.command, self.path, body, dict(self.headers))
            answer = other.getresponse()
            content = answer.read()
            other.close()
        if fault == "answer":
            return  # the other side has done its work, and nobody hears of it
```

Start it in a third terminal. Its door is 8071, the workshop is behind it:

```console {os="Linux, macOS"}
$ python3 trials/line.py 8071 127.0.0.1:8070 request
```

On the train, change the note and send it through the bad line:

```console {os="Linux, macOS"}
$ echo "Bellows checked." >> train/2026-10-02-organ.txt
$ bin/aimee-sync once http://127.0.0.1:8071
fetched 0, delivered 0, conflicts 0
Put "http://127.0.0.1:8071/changes/2026-10-02-organ.txt": EOF
```

`EOF` means that the connection ended before an answer came. Run the last command again, and the change arrives. Now stop the line with Ctrl and C, start it with `answer` in place of `request`, and add "Pedal checked." to the note. What will the train see this time, and what does the note in the workshop say afterwards? Write down both.

```console {os="Linux, macOS"}
$ bin/aimee-sync once http://127.0.0.1:8071
fetched 0, delivered 0, conflicts 0
Put "http://127.0.0.1:8071/changes/2026-10-02-organ.txt": EOF
$ tail -n 1 workshop/2026-10-02-organ.txt
Pedal checked.
```

The message is the same, down to the last letter. The first time, nothing had happened in the workshop. The second time, everything had. From the train, the two cannot be told apart, and a third case looks no different at first: the workshop is only slow. A timeout ends the waiting, but it does not say what happened either.

> **Remember:** After a call over the network there are three results: it worked, it failed, and nobody knows. Code that treats the third like the second is wrong on the days when the answer is lost.

So for every call, ask what happens if you believe "failed" and it had worked. For Aimee, the answer has to be: nothing bad.

## Replication: copies that disagree

**Replication** means keeping the same data in several places. It lets Kaja work in a tunnel, and a note survives if one laptop falls off the folding table. The price: as soon as one copy changes, the copies disagree, and somebody has to notice.

How does a device know which of two texts is the newer one? By the table that you compared in [your turn](#your-turn-which-text-knows-more-15-minutes), the *version per device*. Such a table is called a *version vector*. D. Stott Parker and nine colleagues described it in 1983, to find out which copies of a file contradict each other after the network had fallen apart [3].

```go {file=sync/version.go}
// Includes says whether v knows everything that other knows.
func (v Version) Includes(other Version) bool {
	for device, time := range other {
		if v[device] < time {
			return false
		}
	}
	return true
}
```

`time` has nothing to do with the clock on the wall. It is a counter in each device, and it follows two rules. For a change of your own, go one up:

```go {file=sync/replica.go}
	now.ID = ID{r.time + 1, r.device}
```

And when a message arrives, take over each time in it that is higher than your own:

```go {file=sync/replica.go}
		r.time = max(r.time, time)
```

So a change made with knowledge of another always gets the higher number. If the train has fetched change 1 of the workshop, its own next change is number 2. If both have seen everything up to 3 and each changes something without the other, both changes get a 4. [The section on logical clocks](#logical-clocks-no-common-time) shows where this idea comes from, and what happens to people who take the real time instead.

Two versions can now be compared, with one of three results:

| Workshop | Train | What it means |
|---|---|---|
| `workshop 1` | `workshop 1, train 3` | the train knows everything and more: its text is newer |
| `workshop 1, train 3` | `workshop 1` | the other way round |
| `workshop 4` | `workshop 1, train 4` | each knows something that the other does not: a *conflict* |

A single counter for each note could not show the third line. It would call one text the newer one, and somebody's sentence would be gone.

### Both are kept

What should Aimee do with a conflict? It could try to join the texts, as Git does with lines (chapter @versions). But 440 or 442 is a question for people. So the rule is modest: *of two conflicting changes, both are kept*. The test for it is quicker to read than the code. The folders of its two devices are maps, and `exchange` lets the train (`tr`) connect to the workshop (`ws`):

```go {file=sync/sync_test.go}
	workshop.notes["organ.txt"] = "Tuned to 442 Hz. Next visit: 3 March."
	train.notes["organ.txt"] = "Tuned to 440 Hz."
	if report := exchange(t, tr, ws); report.Conflicts != 1 {
		t.Errorf("report: %v", report)
	}
	want := map[string]string{
		"organ.txt":                  "Tuned to 442 Hz. Next visit: 3 March.",
		"organ-conflict-train-2.txt": "Tuned to 440 Hz.",
	}
```

After that, the test demands `want` on *both* devices. One text keeps the name, the other becomes a note beside it. Which of the two keeps the name hardly matters. That both devices choose the same one matters very much, because they may decide without asking each other:

```go {file=sync/change.go}
func merge(a, b Change) (winner Change, lost *Change) {
	winner, loser := a, b
	if a.Deleted && !b.Deleted || a.Deleted == b.Deleted && a.ID.Before(b.ID) {
		winner, loser = b, a
	}
	winner.Version = a.Version.With(b.Version)
	if loser.Deleted || loser.same(winner) {
		return winner, nil
	}
	loser.Name = copyName(loser.Name, loser.ID)
	loser.Version = Version{loser.ID.Device: loser.ID.Time}
	return winner, &loser
}
```

A text wins over a deletion. Between two texts, the ID of the change decides, which is the same everywhere. The winner gets the knowledge of both (`With` takes the higher number for each device), so the next comparison finds it newer than either. If both people wrote the same, there is nothing to keep twice.

Now cause the conflict yourself. Stop `serve` in the workshop with Ctrl and C: the train enters the tunnel. Change the note on both sides, then start `serve` again and connect:

```console {os="Linux, macOS"}
$ echo "Organ, St. Anne: tuned to 440 Hz." > train/2026-10-02-organ.txt
$ echo "Organ, St. Anne: tuned to 442 Hz. Next visit: 3 March." > workshop/2026-10-02-organ.txt
$ bin/aimee-sync once http://127.0.0.1:8070
fetched 1, delivered 2, conflicts 1
$ cat train/2026-10-02-organ-conflict-train-4.txt
Organ, St. Anne: tuned to 440 Hz.
```

![Two lines of time, the workshop above, the train below. Both have the text of change workshop 1. Without a connection, the workshop makes change workshop 4 and the train change train 4. Afterwards the train fetches the one, finds the conflict and delivers two notes. Both devices then have both texts.](../images/sync.svg)
*Figure: In the gray area, neither side does anything wrong. The conflict arises there, and nobody can see it before the connection is back.*

### Fifteen hundred good runs

Three devices, lost answers and deletions can be combined in more ways than anybody can think of. So one more test, `TestABadLine`, plays them at random: forty steps each, in which three devices write, delete and exchange over a line that loses and repeats messages. At the end, all must have the same notes, and no text may be missing that nobody replaced or deleted.

Our first version passed with 300 runs. With more of them, it failed after over 1,500 good ones: two devices knew exactly the same, and one had the note while the other had deleted it. They compared their versions, found them equal, and would have stayed different forever. Since then, a state consists of the version *and* the ID of the change that wrote the text. The test now makes 3,000 runs each time, and 300,000 once passed as well.

### A sync is no backup

Deletions are changes, too. A deleted note stays in the journal of `aimee-sync` as an entry without text, because otherwise a device that was away for a month would bring it back as news. The consequence: delete all notes on the train by mistake, and at the next exchange they are gone in the workshop. The chapter ["The Day the Photos Are Gone"](https://github.com/rbe/security-book/blob/main/chapters/photos-gone/content/photos-gone.md) of the Security Book tells the same story with pictures and shows what a real backup needs.

## The CAP theorem, and what it does not say

In the tunnel, Aimee let both sides write. It could have refused: "No connection to the workshop, so this note cannot be changed." Then there would never be a conflict, and Kaja would have written on a paper napkin. Is there a third way, without conflicts and without refusing?

No. Eric Brewer suggested this in 2000, in a talk at a conference on distributed computing. Two years later, Seth Gilbert and Nancy Lynch proved it [4]. Their terms are strict:

- **C, consistency:** all copies behave as if there were only one. Whoever reads after a change sees the change.
- **A, availability:** every request to a computer that has not failed gets an answer.
- **P, partition tolerance:** the network may lose any number of messages between the computers.

The **CAP theorem** says that no system can guarantee all three. Try to refute it with our two laptops. Ulf writes "3 March" in the workshop. No message gets through. Now Kaja reads the note on the train. If the laptop answers, it can only show the old text, and C is broken. If it does not answer, or waits for the tunnel to end, A is broken. That is the idea of the whole proof.

The theorem is quoted more often than read. What it does *not* say:

- *"Pick two of three."* Brewer called this formula "always misleading" twelve years later [5]. Nobody can choose a network without tunnels. The choice is what to do *during* an interruption: refuse, or go on and clear up later.
- *"Aimee must decide once and for all."* The choice can be made for each action. Reading may go on while a payment waits.
- *"Without an interruption, consistency has to go too."* As long as messages arrive in time, you can have both C and A. You pay with time, because every change waits for the other side. About time, the theorem is silent [6].
- *"C is the C of transactions."* In chapter @databases, consistency meant that rules about the data hold. Here it means that copies look like one [6].

A cash machine is Brewer's example for a clever middle way: while the connection to the bank is down, it still pays out, but only up to a small limit. If an account ends up below zero, the bank charges a fee and expects its money [5]. The question that the theorem leaves to you is what an error costs. A note twice costs a minute. A seat in an airplane sold twice costs more.

### Choose C: let the majority decide

Aimee chooses A. How would a system work that chooses C, but should survive the loss of a computer? Take three servers that sell seats. A single one could decide alone, and when it is gone, nobody sells. If each may decide alone, seat 14 is sold twice. So a decision counts only if more than half of *all* servers, including those that do not answer, have agreed to it:

| Servers | Majority | So many may fail |
|---|---|---|
| 2 | 2 | 0 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 3 | 2 |

Check the trick with a pencil: choose any three of five, then any other three. 3 + 3 is 6, and there are only 5, so at least one server is in both groups. It knows the first decision and will not agree to one that contradicts it. And if the network breaks in two, at most one side has a majority. The other side knows that it must not decide.

When several computers agree on one value, one leader or one order of changes in this way, this is called **consensus**. A well-known method is *Raft*, which Diego Ongaro and John Ousterhout published in 2014 with the aim that people can understand it [7]. The servers vote for a leader, and each has one vote per term of office. The leader puts all changes in one order, and a change counts once a majority has stored it. If nothing is heard of the leader for a while, the next term begins with a new vote. Nobody becomes leader who lacks a change that already counts.

If a database runs on several servers and promises that they behave like one, look for such a vote inside it, or for a single server that decides everything. The price is in the table and in the theorem. Three servers do the work of one, and every change waits for the answers of a majority. The smaller side of a broken network refuses. And two are worse than one: with two laptops, the majority is two, so Kaja could write in the tunnel only if Ulf's laptop were in the tunnel too. Do not build this yourself. Take a system that has it, if you need it.

## Eventual consistency

Aimee chooses A, so for a while its copies differ. What does it still promise? **Eventual consistency**: if nobody changes anything any more and messages get through again, all copies become the same at some point. Werner Vogels of Amazon described it in 2008 and called DNS, the names of the internet, the most popular system of this kind: a new address spreads from server to server, and until then some people get the old one [8].

"At some point" is the weak spot. The promise contains no deadline, and it says nothing about what you see before. So the program has to add something:

- **See your own changes.** If Kaja writes a note and does not find it a second later, trust is gone. In Aimee, each device reads its own folder, so this holds by itself. In a service with several database servers, it has to be arranged.
- **Show the state.** "Last exchange: 14:05" turns a riddle into information.
- **Prove that the copies become alike.** That is what `TestABadLine` is for. The rules have to give the same result in every order, otherwise the copies get along by luck.

"Eventual" is a false friend in several languages. It does not mean "perhaps". It means "in the end".

## Retries and idempotence: repeat without harm

After the third result, "nobody knows", there is only one thing to do: try again. May we?

Chapter @networking left a question open: why is it risky to repeat a `POST`? Send the same note to `aimeed` twice, as a client would after a lost answer. The names that come back:

```text
POST /notes   {"title":"Bellows","text":"The left one hisses."}   ...-bellows.txt
POST /notes   {"title":"Bellows","text":"The left one hisses."}   ...-bellows-2.txt
```

`aimeed` cannot know whether somebody pressed twice or has two bellows. An operation has **idempotence** if doing it several times has the same effect as doing it once. "Set the heating to 20 degrees" is idempotent, "two degrees warmer" is not. HTTP demands it of `PUT` and `DELETE`, but not of `POST`, and allows clients to repeat idempotent requests on their own [9].

`aimee-sync` delivers with `PUT /changes/NAME`, and each change brings its version. That is all it takes:

```go {file=sync/replica.go}
	mine := r.latest[change.Name]
	if mine.Covers(change.State) {
		return Known, nil
	}
```

`Covers` asks whether this device already knows the change or a newer one. Then there is nothing to do, and the sender hears that all is well. Proof, with a third language, because the protocol consists of HTTP and JSON and does not care who speaks it. `clients/deliver.rs` pretends to be a device called `kiosk`. With `serve` running in the workshop:

```console {os="Linux, macOS"}
$ rustc --edition 2024 clients/deliver.rs
$ ./deliver 3
1: {"outcome":"taken"}
2: {"outcome":"known"}
3: {"outcome":"known"}
$ ls workshop
2026-10-02-bellows.txt
2026-10-02-organ-conflict-train-4.txt
2026-10-02-organ.txt
```

Three deliveries, one note. For operations that are not idempotent by nature, such as a payment, the client invents a random number for each order and sends the *same* number with each repetition. The server remembers the numbers it has seen, together with its answers. A draft for a standard calls this header `Idempotency-Key` [10].

> **Careful:** The number must be made before the first attempt and be kept. A client that makes a new one for each attempt has two orders again.

### Wait longer each time

When the workshop is gone, asking again ten times a second does not bring it back. If it is overloaded, that keeps it down. The usual remedy is **exponential backoff**: double the waiting time after every failure, up to a limit. And then roll a die, because a thousand clients that lost the same server at the same moment would otherwise all return at the same moment. This random part is called *jitter*, and Marc Brooker of Amazon, who compared several forms of it, wants to see it as a standard in every client [11].

The trick comes from the cable in your wall. In the *Ethernet* of Robert Metcalfe and David Boggs at Xerox, described in 1976, all computers hung on one line, and there was nobody to say whose turn it was. If two spoke at once, both stopped, waited for a random time, and doubled the average waiting time with each new collision [12].

```go {file=sync/exchange.go}
// Wait returns how long to wait after a number of failures in a row: a random part of 1 s, 2 s, 4 s,
// and so on, up to 5 minutes. chance is a random number from 0 to 1.
func Wait(failures int, chance float64) time.Duration {
	longest := min(5*time.Minute, time.Second<<min(failures-1, 20))
	return time.Duration(chance * float64(longest))
}
```

`time.Second<<3` is a second doubled three times. The random number comes from outside, so that a test can choose it (dependency injection, chapter @design-patterns). `aimee-sync follow` exchanges every two seconds and adds this time after a failure. Stop the workshop, and the train reports waits like these: 2.4, 3.2, 3.5, 2.5, then 16.1 seconds. Yours will differ, and that is the purpose.

Two more rules. Do not repeat what was *refused*: a wrong key does not get better, so `follow` ends there. And repeat in one place only. If five layers above each other each make three attempts, the lowest one gets 3 × 3 × 3 × 3 × 3 = 243 requests [13].

## Caches and stale data

A **cache** is a copy kept nearby so that the slow way to the original is needed less often. You know two: the memory in the processor (chapter @faster) and the proxy that answered wrongly about the ladder (chapter @design-patterns). A cache is replication without permission to write. There are no conflicts, but there is still *stale data*, a copy that has fallen behind.

`clients/peek.py` shows a single note from the other device, for instance on a screen beside the organ bench. It keeps a copy, and the last argument says for how many seconds it trusts it:

```console {os="Linux, macOS"}
$ python3 clients/peek.py 2026-10-02-bellows.txt 10
Bellows

The left one hisses.

[fresh]
$ echo "Repaired." >> workshop/2026-10-02-bellows.txt
```

Run the first command again at once, and then once more after ten seconds. When does "Repaired." appear? Only the second time. Before that, the program shows the old text and `[copy, 2 s old]`, without having asked anybody.

The number of seconds is a decision about how wrong an answer may be. There are three ways to live with it:

| Way | What it costs |
|---|---|
| copies expire after a time | wrong for up to that long |
| ask every time whether the version is still the same, and fetch the text only if not | a short trip for every question |
| the original tells everybody who has a copy | it has to know them, and a message can get lost |

Now stop `serve` in the workshop, wait ten seconds, and peek again. The program prints the note and, below it, `[nobody answers; copy, 11 s old]`. An old copy is better than none *here*, as long as its age stands beside it. For the balance of an account, you might decide differently: that is CAP again, in twenty lines of Python.

### Cache invalidation: the other hard thing

"There are only two hard things in Computer Science: cache invalidation and naming things." You met Phil Karlton's saying in chapter @clean-code, with the names. **Cache invalidation** means throwing a copy away, or marking it as wrong, when the original has changed. What is hard about deleting something?

Here Aimee keeps the answers to searches. With each one it remembers which notes are in it. If one of them changes, the answer goes:

```python {file=trials/kept.py}
def change(name, text):
    notes[name] = text
    for word, names in list(kept.items()):
        if name in names:
            del kept[word]
```

That looks careful. The program asks for "bellows", then changes the note about the bellows to "Repaired.", then adds a note `spring.txt` with "Order leather for the bellows." After each step it asks again. Look only at the first list in each line, and find the wrong one:

```console {os=all}
$ python3 trials/kept.py
at first: ['bellows.txt'] ['bellows.txt'] 81eee985
changed:  [] [] 55b49553
new note: [] ['spring.txt'] 4fc2c85e
kept:     1 and 3
```

After the change, the answer is right: no note contains the word any more. After the new note, it is wrong. `spring.txt` was in no answer, so no answer had to go. Deleting is easy. The hard part is to know *everything* that a change makes wrong, and here that includes an answer that was empty. No message appears either, because an old answer looks exactly like a fresh one.

The second list comes from a cache that never throws anything away. It uses the other hard thing, a name:

```python {file=trials/kept.py}
def state():
    """A name for the notes as they are now, made from their content."""
    return sha256(json.dumps(notes, sort_keys=True).encode()).hexdigest()[:8]
```

Each answer is kept under the word *and* this name. If any note changes, the name changes, and the old answers are not wrong, only never asked for again. This has a price too. Every change makes all answers useless, the name must be calculated from all notes for each question, and the old answers take up space: three are kept where the first cache has one. But you may delete them whenever you like, and forgetting it does no harm.

You know this trick from Git. The number of a commit is made from its content, so a copy under this number is always right. The name `main`, on the other hand, moves with every commit, and the `main` on your laptop may be behind. So the problem has not gone away, it has become smaller. Of a thousand copies, only one can be out of date: the note that says which name is the current one.

When an AI proposes a cache, ask two questions. Which changes make an answer wrong? And which line of the code notices each of them? If the slow way is fast enough, the best cache is none.

## Message queues

So far, Kaja's laptop had to reach the workshop at the moment of the exchange. A **message queue** stands between two programs: one puts in a job, the other takes it out when it has time. The sender does not wait, and the receiver may be switched off for a while. Aimee has such work ahead of it in part III: for each new note, an AI model calculates something that takes a second.

What happens if the worker takes a job and then dies? If the queue deleted the job when it was handed out, it would be lost. So the queue only hides it, and deletes it when the worker reports "done". `trials/jobs.py` builds this in SQLite. `take` is the heart of it:

```python {file=trials/jobs.py}
def take(now):
    """Hands out the oldest job and hides it for 30 seconds."""
    return queue.execute(
        "UPDATE jobs SET hidden_until = ? WHERE id ="
        " (SELECT min(id) FROM jobs WHERE hidden_until <= ?) RETURNING id, note", (now + 30, now)).fetchone()
```

The worker does two things with each note: it prints it on paper, and it stores a summary under the name of the note. At the first job, it dies after the work and before "done". Predict the last line:

```console {os=all}
$ python3 trials/jobs.py
 0 s: organ.txt, and the worker dies
 5 s: piano.txt
10 s: nothing to do
31 s: organ.txt
3 printed, 2 stored
```

Nothing got lost, but one job was done twice. This is called *at least once*. The opposite, *at most once*, deletes first and loses the job in a crash. "Exactly once" is what everybody wants, and no queue can deliver it alone, for the reason you saw in the trial with the lost answer. What works is *at least once* together with an idempotent receiver. The manual of RabbitMQ, a widely used queue, says so too: receivers have to be prepared for deliveries that they have seen before [14]. Storing the summary was idempotent, the paper was not.

Mathias Verraes has turned Karlton's saying into a joke about queues: there are "only two hard problems in distributed systems", and they are numbered 2, 1 and 2, exactly-once delivery, the order of messages, and exactly-once delivery [15].

Two questions belong to every queue. What happens when it fills faster than it empties? And what becomes of a job that kills every worker? It needs a limit on attempts and a place where a person looks at it.

> **Tip:** You do not need a queue product for this. If you already have a database, a table such as `jobs` is a good start, and the job can be stored in the same transaction as the note.

## Logical clocks: no common time

Why all this with versions? Every file has a time on it. The newer one wins, done. Many scripts work like this, and the command `cp` even has an option for it: `-u` copies only if the source is newer. Let us give Ulf's laptop a clock that is ten minutes ahead. Ulf writes first, Kaja writes second:

```console {os=Linux}
$ mkdir one two
$ echo "Tuned to 442 Hz. Next visit: 3 March." > one/organ.txt
$ touch -d "10 minutes" one/organ.txt
$ echo "Tuned to 440 Hz." > two/organ.txt
$ cp -u two/organ.txt one
$ cp -u one/organ.txt two
$ cat one/organ.txt two/organ.txt
Tuned to 442 Hz. Next visit: 3 March.
Tuned to 442 Hz. Next visit: 3 March.
```

The *second* change is gone, on both sides and without a message. The clock that is wrong wins every time, for ten minutes. Clocks in computers drift, and they get corrected, sometimes backwards. Go's manual therefore separates two clocks: one for telling the time, which may jump, and one for measuring, which may not [16]. Neither helps between two computers.

Leslie Lamport asked in 1978 what "before" can mean in a distributed system at all [17]. The answer needs no clock. A change happened before another if somebody could have known of it: because both were made on the same computer in this order, or because a message brought the news, or through a chain of both. If neither could have known of the other, the two are *concurrent*, and there is no true answer to which came first. In a comment on the paper, Lamport says that the theory of relativity suggested this view [18].

A **logical clock** counts such knowledge. It is the counter with the two rules from [the section on replication](#replication-copies-that-disagree): one up for a change of your own, and never below what a message brings. That is where `train 4` comes from: the train had seen everything up to 3. The workshop had, too, so its change also got a 4. To put *all* changes in one order, Lamport breaks such a tie by any fixed order of the devices. We take the alphabet, and that is why the text from the `workshop` kept its name and the one from the `train` did not.

The reverse does not hold: a higher number does not prove knowledge. If Kaja had changed the note twice, `train 5` and `workshop 4` would still be a conflict. That is why Aimee needs both: the version per device *finds* the conflict, the logical clock *decides* it, and equally everywhere.

### And if a device lies?

So far, our devices were silent or late, but they told the truth. In 1982, Leslie Lamport, Robert Shostak and Marshall Pease asked what happens when some of them say one thing to one side and another thing to the other, out of malice or through a fault. They told it as a story of generals around a city who must agree on an attack, with traitors among them. With plain messages, the loyal ones can only agree if more than two thirds are loyal. With signatures that cannot be forged, it works with any number of traitors [19]. This is called a *Byzantine fault*. In 1999, Miguel Castro and Barbara Liskov showed that this can be fast enough for real use: with their method, a file service on several servers was only about 3 percent slower than an ordinary one [20]. Aimee does not need that. All your devices belong to you, and a common key keeps strangers out. You need it when the participants do not trust each other.

## When one machine is enough

Look at the bill. `aimee-sync` has 852 lines without its tests. It brings conflict notes that somebody has to join by hand, a rule that no two devices may ever share a name, and a fault that hid behind 1,500 good runs. What do Kaja and Ulf get for it? They can write in a tunnel.

If they always had a network, a single `aimeed` in the workshop would do, and both would open it in the browser. One database, one truth, no conflicts, and none of these 852 lines. Ask in this order before you distribute anything:

1. **Must it go on working when the other side is gone?** If waiting is acceptable, let it wait.
2. **Is one computer really too small?** Measure first (chapter @faster). A larger one is often cheaper than a second one that has to agree with the first.
3. **Do you want a second one in case the first fails?** Often a backup and an hour of patience are enough.
4. **Who clears up when the copies disagree?** Without a name here, do not start.

There are tasks for which one computer really is too small. In 2004, Jeffrey Dean and Sanjay Ghemawat of Google described *MapReduce* for them. The programmer writes only two functions. One turns each piece of the data into pairs, the other one summarizes all pairs with the same key, like your word counter. Everything else is done by the system: dividing the data, distributing it to large numbers of ordinary machines, and repeating the work of those that fail [21]. What was new was less the calculation than the fact that a failure became an everyday event which the programmer does not have to think about.

The same questions apply to the microservices of [the last chapter](#chapter-architecture), and to an AI that proposes a queue, a cache and three services for forty notes. Every arrow between two boxes that leads over a network has the three results: worked, failed, nobody knows.

## Exercise: cut the line

**Part A: predict the meeting (20 minutes).** Put three notes into `workshop`, `one.txt`, `two.txt` and `three.txt`, and exchange. Then do the following without a connection. First write down for each note what both sides will have afterwards:

1. Add the same line to `one.txt` on both sides.
2. Change `two.txt` in the workshop and delete it on the train.
3. Create `four.txt` on both sides, with different texts.

**Part B: twice (15 minutes).** Start `trials/line.py` with `twice`, change a note on the train and exchange through port 8071. How many notes are there afterwards, and what does the workshop print? Then the counter-check: in `sync/replica.go`, replace `mine.Covers(change.State)` by `false`, and run `go test ./sync`.

**Part C: a phone in a drawer (15 minutes).** Add a third device, `phone`, with a folder and a name of its own, and let it fetch everything. Then delete `one.txt` and `three.txt` in the workshop and exchange with the train. On the phone, which has heard nothing of this, add a line to `three.txt`. What will all of them have when the phone connects, and after it the train?

**Part D: ask about the outage (15 minutes).** Ask an AI: "Write a Python function that sends a note to a server and tries again if that fails." Check the answer with four questions: Is there a timeout? What happens if only the answer is lost? How long does it wait between attempts, and when does it give up? Does it also repeat what the server refused? Then let the answer get lost. `trials/inbox.py` is a server that keeps every note it is sent, and the bad line stands in front of it:

```console {os="Linux, macOS"}
$ python3 trials/inbox.py 8095 &
$ python3 trials/line.py 8096 127.0.0.1:8095 answer &
```

Send one note to `http://127.0.0.1:8096/notes` with the function. How many does the server keep?

<details>
<summary>Hints for the solution</summary>

**Part A.** `one.txt`: the same on both sides, no conflict, because both wrote the same. `two.txt`: the changed text is there on both sides; a text wins over a deletion, since a note too many is easier to repair than one too few. `four.txt`: a conflict, although nobody *changed* anything. The text from the workshop keeps the name, and `four-conflict-train-` with a number stands beside it.

**Part B.** One note, as before. The workshop prints two lines, first `taken`, then `known`, with the same change. With `false` in the condition, `TestAChangeDeliveredTwiceHasOneEffect` fails, among others. Undo the change.

**Part C.** `one.txt` disappears from the phone: the deletion is newer than what the phone knows. `three.txt` returns to all devices, with the new line, because the phone changed it without knowing of the deletion.

**Part D.** We asked claude-haiku-5-5 on 31 December 2026. This is the middle of its answer. The whole is in `trials/retry_ai.py`. It needs the library `requests`, in a `venv` as in chapter @source-to-machine:

```python {file=trials/retry_ai.py}
    for attempt in range(retries + 1):
        try:
            response = requests.post(url, json={"note": note}, timeout=10)
```

It has a time limit, three more attempts, waiting times of 1, 2 and 4 seconds without chance, and it does not repeat what the server refused. That is good work on three and a half of the four questions. With the lost answer, the function reports success after a second:

```console {os="Linux, macOS"}
$ python3 trials/retry_ai.py http://127.0.0.1:8096/notes "Bellows checked."
Fault: answer
1 kept: ['Bellows checked.']
2 kept: ['Bellows checked.', 'Bellows checked.']
status 201
```

One note was sent, and two are kept. Stop the line with `kill %2`, and start it again with `answer 9` at the end. Now every answer gets lost: the function gives up with an error after four attempts, and the server has *four* more notes. The model knew it. Below the program it wrote: "Without one, a retry after a timeout may create a duplicate." It meant a number for each order, as in [the section on retries](#retries-and-idempotence-repeat-without-harm). Whoever copies only the program does not read that sentence.

</details>

### How to check your solution

- Part A: `diff -r -x .aimee-sync workshop train` prints nothing, and there are five notes about these three cases: `one`, `two`, `three` and two times `four`.
- Part B: the counter-check is red, and after undoing it `go test ./sync` is green.
- Part C: the three folders are alike once the train has connected last.
- Part D: you can say for each of the four questions which line of the program answers it, and you have counted the notes after a lost answer. Counter-check: with `request` in place of `answer`, there is one.

## Summary

- In a distributed system, a part can fail while the rest goes on. After a call there are three results: worked, failed, nobody knows.
- Copies that may be written on both sides will disagree. A version per device shows which text is newer and which two are in conflict.
- CAP: if messages get lost, a system must refuse some requests or give answers that may be out of date. Without an interruption, it need not choose.
- Several servers can act like one if a majority has to agree to each change, because two majorities always share a server. This is consensus, and the smaller side has to refuse.
- Eventual consistency promises that copies become alike, without a deadline.
- Whoever repeats needs an idempotent receiver, growing waiting times and a bit of chance. This also makes "at least once" from a queue harmless.
- A cache is a copy that may be out of date. Say how old it is, or give it a name made from the content. The hard part of cache invalidation is to know everything that a change makes wrong.
- Clocks of different computers put changes in the wrong order. Logical clocks count who could have known what.
- The best distributed system is often one computer.

Ulf sees the second note that evening, "organ-conflict-train-4", and calls Kaja. 440 is right, and so is 3 March. Joining them takes one sentence and no algorithm.

### Review questions

1. Your program gets a timeout when it books a room. What do you know?
2. A note has the version `workshop 7, train 2` on one device and `workshop 5, train 3` on the other. What does Aimee do?
3. A colleague says: "Our database chose C and A, so CAP does not concern us." What do you answer?
4. Which of these are idempotent: delete note 12; append a line; set the title; send an e-mail?
5. Change `train 9` and change `workshop 4` belong to the same note. Did the one from the train happen later?
6. A cache keeps the number of notes for each month. Which changes make it wrong?
7. A system with five servers that vote is extended to six. How many may fail now?

<details>
<summary>Answers</summary>

1. Only that no answer came in time. The room may be booked, not booked, or about to be booked. Ask for the booking, or repeat it with the same number.
2. Each side knows something that the other does not. It is a conflict: one text keeps the name, the other becomes a copy.
3. That the network will still lose messages. The question is what the database does then: refuse or answer with something old.
4. Deleting and setting the title. A line appended twice stands there twice, and the second e-mail has been read.
5. That cannot be said from the numbers alone. If the version of `train 9` includes `workshop 4`, yes. Otherwise the two are concurrent.
6. A new note, a deleted note, and a note whose date changes. The last one makes two months wrong, the old one and the new one.
7. Two, as before. The majority of six is four. The sixth server brings work and no safety.

</details>

### New terms

distributed system, partial failure, replication, CAP theorem, consensus, eventual consistency, idempotence, exponential backoff, cache, cache invalidation, message queue, logical clock. Short explanations are in the glossary (chapter @glossary).

### What comes next

Fifteen hundred good runs, and then a fault. However long a test runs, it speaks only about what it has tried. Can you know that a program is right for everything it has *not* tried? Chapter @reasoning begins small, with one computer and ten lines: a loop that looks for a coat, and a pencil. The two laptops come back after that.

## Sources {-}

1. George Michaelson, APNIC blog: "21 years and counting of 'eight fallacies of distributed computing'", 8 December 2025, <https://blog.apnic.net/2025/12/08/21-years-and-counting-of-eight-fallacies-of-distributed-computing>
2. Leslie Lamport: "Distribution", message to a bulletin board at DEC SRC, 28 May 1987, <https://www.microsoft.com/en-us/research/publication/distribution/>
3. D. Stott Parker and others: "Detection of Mutual Inconsistency in Distributed Systems", IEEE Transactions on Software Engineering, May 1983, <https://www.cs.purdue.edu/homes/bb/cs542-16Spr/Parker_TSE83.pdf>
4. Seth Gilbert, Nancy Lynch: "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services", 2002, <https://www.comp.nus.edu.sg/~gilbert/pubs/BrewersConjecture-SigAct.pdf>
5. Eric Brewer: "CAP Twelve Years Later: How the 'Rules' Have Changed", IEEE Computer, 2012, <https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed>
6. Martin Kleppmann: "A Critique of the CAP Theorem", 17 September 2015, <https://arxiv.org/pdf/1509.05393v1>
7. Diego Ongaro, John Ousterhout: "In Search of an Understandable Consensus Algorithm (Extended Version)", 20 May 2014, <https://www.cs.princeton.edu/courses/archive/spring22/cos418/papers/raft.pdf>
8. Werner Vogels: "Eventually Consistent - Revisited", December 2008, <https://www.allthingsdistributed.com/2008/12/eventually_consistent.html>
9. RFC 9110, "HTTP Semantics", section 9.2.2, "Idempotent Methods", read in the source text at <https://github.com/httpwg/http-core>
10. IETF, draft "The Idempotency-Key HTTP Header Field", version 09, 21 November 2026, <https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html>
11. Marc Brooker: "Exponential Backoff And Jitter", AWS Architecture Blog, 4 March 2015, <https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/>
12. Robert M. Metcalfe, David R. Boggs: "Ethernet: Distributed Packet Switching for Local Computer Networks", Communications of the ACM, July 1976, <https://www.cs.cornell.edu/courses/cs414/2004fa/papers/ethernet/ethernet.htm>
13. Amazon Builders' Library: "Timeouts, retries, and backoff with jitter", <https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter>
14. RabbitMQ, "Reliability Guide", <https://www.rabbitmq.com/docs/4.3/reliability>
15. Martin Fowler: "Two Hard Things", 14 July 2009, with later additions, <https://martinfowler.com/bliki/TwoHardThings.html>
16. Go, package `time`, section "Monotonic Clocks", <https://pkg.go.dev/time>
17. Leslie Lamport: "Time, Clocks, and the Ordering of Events in a Distributed System", Communications of the ACM, July 1978, <https://amturing.acm.org/p558-lamport.pdf>
18. Leslie Lamport, comment on this paper, <https://www.microsoft.com/en-us/research/publication/time-clocks-ordering-events-distributed-system>
19. Leslie Lamport, Robert Shostak, Marshall Pease: "The Byzantine Generals Problem", ACM Transactions on Programming Languages and Systems, July 1982, <https://www.andrew.cmu.edu/course/15-440-sp15/assets/READINGS/lamport1982.pdf>
20. Miguel Castro, Barbara Liskov: "Practical Byzantine Fault Tolerance", Third Symposium on Operating Systems Design and Implementation (OSDI), February 1999, <https://pmg.csail.mit.edu/bft/castro99practical-abstract.html>
21. Jeffrey Dean, Sanjay Ghemawat: "MapReduce: Simplified Data Processing on Large Clusters", OSDI 2004, <https://research.google/pubs/pub62/>

Kaja, Ulf and the organ of St. Anne are invented.
