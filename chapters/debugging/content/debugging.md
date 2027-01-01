# Debugging: finding faults

**Learning goal:** After this chapter you can narrow down a fault by plan instead of guessing, and prove its cause.

**Prerequisites:** chapter @design, for the idea that a type makes promises, and chapter @versions for `git bisect`. You need Go and Python, for one part each also Rust and gcc with `gdb`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Delve 1.28.0, Python 3.14.4, gcc 15.2, gdb 17.1 and Rust 1.93.1. The answers of the AI come from Qwen3 4B on our own computer, on 29 December 2026. On 1 January 2027, the programs also passed their tests on macOS and Windows, the programs in C on Windows only under WSL. Nobody has followed the steps there by hand. State: December 2026.

## It cannot be: begin with what you know

In November, Imke wants to take her brother out to dinner, outside, because he insists. There is a restaurant that keeps its terrace open in winter. She asks Aimee for `terrace winter`, as she did at breakfast. Aimee says that no such note exists.

It cannot be. She changed that very note at noon and added the opening hours. She searches for `terrace`, and there it is. She searches for `winter`, and there it is again. Both words together: nothing. She restarts the service, and everything works. The brother calls it solved. Two days later, the note is gone again.

"It cannot be" is a useful sentence, if you read it slowly. The computer has just shown you that it can. So at least one thing you take for granted is wrong, and the way to find it begins with two columns:

| Seen with my own eyes | Only believed |
|---|---|
| `terrace` finds the note, `winter` finds it | the search for two words works |
| `terrace winter` does not | it has to do with the word "winter" |
| in the morning it did, and after a restart it does | the restart repaired something |

Everything on the left can be shown to somebody else. Everything on the right sounded like a fact a minute ago.

What Imke sees is only the end of a chain. Somewhere in the source code stands a mistake. When the program reaches it, some value becomes wrong. The wrong value travels on, perhaps for hours, until somebody notices. Andreas Zeller, who has written a free book about this, calls the visible end a *failure* and the mistake in the code a *defect* [1]. The **root cause** is the beginning of the chain: the place that you have to change so that the failure can never come from there again. The restart changed the other end.

Perhaps you have no colleague to whom you can pass this on. An AI will name a cause within seconds, and later in this chapter you will see what such a cause is worth. You need a plan that does not depend on having the right idea.

## Make it happen again

Copy the folder `debugging` from the repository [software-development-examples](https://github.com/rbe/software-development-examples) into `aimee` and name it `practice`. (If a folder `practice` from part I is still there, rename that one first.) It holds the search as Aimee had it before the database, with the index in memory, cut down to two packages, `query` and `index`. It also holds two faults that were put in for this chapter, so nothing in it goes back into your own Aimee, with one exception that we will come to.

A fault that comes and goes cannot be examined. The first aim is a command that shows it every time. Imke's service keeps a record of what it did, `service.log`. This is how it ends:

```text
time=2026-11-12T08:22:02.911+01:00 level=INFO msg=search words=2 found=1
time=2026-11-12T12:47:55.026+01:00 level=INFO msg=changed name=2026-01-25-winter-terrace.txt
time=2026-11-12T12:49:18.733+01:00 level=INFO msg=changed name=2026-06-15-backup.txt
time=2026-11-12T17:30:09.154+01:00 level=INFO msg=search words=1 found=2
time=2026-11-12T17:31:44.802+01:00 level=INFO msg=changed name=2026-04-02-router.txt
time=2026-11-12T19:40:21.569+01:00 level=INFO msg=search words=2 found=0
```

Above these lines are forty with `msg=new`, one for each note at the start. So the log knows the whole life of the index. The program `cmd/replay` lives it again: for each `new` or `changed`, it reads the note and calls `Put`, and at the end it asks one query:

```console {os="Linux, macOS"}
$ cd practice
$ go build -o bin/ ./cmd/replay
$ bin/replay ../collection service.log "terrace winter"
Found: 0
Missed: 2026-01-25-winter-terrace.txt
```

**Windows:** The program is called `bin\replay.exe` there. Put this name into the commands that follow.

There it is, and it comes every time, in a fraction of a second and without waiting for two days. Predict what happens with only the first forty lines, which is what a restart does:

```console {os="Linux, macOS"}
$ head -n 40 service.log > start.log
$ bin/replay ../collection start.log "terrace winter"
2026-01-25-winter-terrace.txt
Found: 1
```

How does `replay` know that something was missed? It asks twice. `Search` uses the index, and `Slowly` puts the question to every single note. The slow way is too simple to be wrong in the same manner. If the two disagree, `replay` ends with exit code 1, and we will need that soon.

If a fault does not come back, something differs between then and now. Go through these: the input, the order of events, the time and the time zone, the settings, the versions, and whether two things happen at once. For the last one, chapter @concurrency has the race detector.

## Guess, test, write down

Now for the part that most people begin with: having an idea. An idea is welcome, as long as it is treated as a guess. A good guess can be wrong, and you can say beforehand how you would notice.

![A cycle: facts lead to one guess, the guess to an experiment with a prediction, the experiment to a line in the notebook, and a refuted guess is a new fact. A confirmed guess leads to the question whether the fault can be switched on and off, and from there to the repair with a test. A dashed red line leads straight from the guess to the repair.](../images/narrowing.svg)
*Figure: The way to the repair leads through the lower row. The red shortcut is the usual one, and it brings you back to the same place again and again.*

Whoever takes the red line changes something, starts the program, sees no fault, and is done until it returns. After three such rounds the program contains three changes, and nobody knows what each of them is for. So write each round down, on paper or in a file. This is Imke's notebook:

| Guess | If it is true, I will see | Experiment | Result |
|---|---|---|---|
| The order of the words matters | `winter terrace` finds the note | search | also missed: refuted |
| Changed notes get lost | the changed tomato note is missed too | `tomatoes wall` | found: refuted |
| The note is not in the index | one of the two words alone does not find it | `terrace`, `winter` | both find it: refuted |

You can repeat all three with `bin/replay ../collection service.log`. Four habits are hidden in this table:

- **The prediction comes first.** Afterwards, any result fits any guess.
- **One change at a time.** If you change two things and the fault is gone, you have learned half as much as you think.
- **A refuted guess is a result.** It is a fact now, and it stays crossed out, also at midnight.
- **Look for what would refute the guess.** The second one sounds excellent, because the note had been changed. A search that confirms it was already there. The tomatoes were the test.

After three refuted guesses in the same corner, stop guessing. There is a method that needs no ideas at all.

## Halve the search

In chapter @algorithms you found an entry in a sorted list by looking in the middle. A fault can be hunted in the same way, because there is always something to cut in two:

| Halve | Ask in the middle | Usable when |
|---|---|---|
| the way of the data | is the value still right here? | you know the stations |
| the input | does the fault come with half of it? | a large input shows the fault |
| the history | was it already there in this commit? | it used to work: `git bisect`, chapter @versions |

### The way

A note takes this way: log, `Put`, the lists of the index, the search for each word, the joining of both results, the answer. The middle is the lists. Each word alone finds the note, so its name stands in both lists. The first half *seems* to be in order, and the note gets lost after it. Remember the word "seems".

The same method finds a fault between two computers. There, the stations are cable, firewall and server, and you measure at each of them whether the message still arrives. The Security Book shows it in the chapters ["Running pf"](https://github.com/rbe/security-book/blob/main/chapters/running-pf/content/running-pf.md) and ["Analyzing Network Traffic"](https://github.com/rbe/security-book/blob/main/chapters/traffic-analysis/content/traffic-analysis.md), with the advice to note time, place and result at every step.

### The input

The log has 51 lines. Which of them does the fault need? Trying it by hand is dull, so we leave it to a program. `halve.py` takes lines away and runs a command after each attempt:

```python {file=halve.py}
def fails(lines, command):
    Path("small.log").write_text("".join(lines), encoding="utf-8")
    return subprocess.run(command, capture_output=True).returncode == 1
```

The fault is there if the command ends with 1. Every other code means "no fault" or "could not try", such as 2 for a wrong query. The search itself first takes away halves, then smaller and smaller pieces:

```python {file=halve.py}
def smallest(lines, command):
    size = len(lines) // 2
    while size > 0:
        for start in range(0, len(lines), size):
            rest = lines[:start] + lines[start + size:]
            if fails(rest, command):
                print(f"{len(rest)} lines are enough")
                lines = rest
                break
        else:
            size //= 2
        size = min(size, len(lines) // 2)
    return lines
```

If the fault stays without a piece, the piece is thrown away for good. The `else` belongs to the `for`: it runs when no `break` happened, so when every piece was needed. Then the pieces get smaller. How many of the 51 lines will be left?

```console {os="Linux, macOS"}
$ python3 halve.py service.log bin/replay ../collection small.log "terrace winter"
26 lines are enough
20 lines are enough
...
3 lines are enough
2 lines are enough
time=2026-11-12T07:58:03.128+01:00 level=INFO msg=new name=2026-06-11-roof-cafe.txt
time=2026-11-12T12:47:55.026+01:00 level=INFO msg=changed name=2026-01-25-winter-terrace.txt
```

Two lines. This is a **minimal example**: a case that shows the fault and from which nothing more can be taken away. It is worth more than any idea we had so far. The searches are not needed, nor the other 38 notes. The café on the roof is needed, though nobody asked for it. And it has to come *first*.

The method is called **delta debugging**. Zeller and Ralf Hildebrandt described it in 2002 [2]. A page of 896 lines made the browser Mozilla crash, and their program cut it down to a single line. Ours is a simple relative of theirs. It promises only that no single line can be left out. A quite different, even shorter example may exist.

> **Careful:** A program that cuts away blindly may end up with another fault that has the same exit code. Look at the small case and ask whether it is still yours.

## Debugger, breakpoints and stack traces

Now we know when it happens. To see *why*, we stop the program in the middle and look around. A **debugger** is a tool that carries out another program step by step and shows its variables. For Go it is called Delve:

```console {os=all}
$ go install github.com/go-delve/delve/cmd/dlv@v1.28.0
```

This puts `dlv` into the folder `go/bin` in your home folder. If the command line does not find it, write the whole path, or add the folder to `PATH`.

A **breakpoint** is a mark at a line: when the program gets there, it stops before carrying it out. The note was lost while two lists are joined. This is the place in `index/index.go`:

```go {file=index/index.go}
// both returns the names that are in both lists.
func both(short, long []string) []string {
	if len(short) > len(long) {
		short, long = long, short
	}
	var found []string
	for _, name := range short {
		if _, known := slices.BinarySearch(long, name); known {
			found = append(found, name)
		}
	}
	return found
}
```

It goes through the shorter list and looks up each name in the longer one. We stop at the loop, line 83, and start with the two lines of `small.log`:

```console {os="Linux, macOS"}
$ dlv debug ./cmd/replay -- ../collection small.log "terrace winter"
(dlv) break index.go:83
Breakpoint 1 set at 0x535f6e for example.org/practice/index.both() ./index/index.go:83
(dlv) continue
...
=>  83:		for _, name := range short {
...
(dlv) print short
[]string len: 1, cap: 1, [
	"2026-01-25-winter-terrace.txt",
]
(dlv) print long
[]string len: 2, cap: 2, [
	"2026-06-11-roof-cafe.txt",
	"2026-01-25-winter-terrace.txt",
]
```

Look at the second list for a moment before you read on. The note is in it. What is wrong?

June stands before January. `slices.BinarySearch` looks in the middle and throws one half away, and that works only in a sorted list. It throws away the half with our note.

### From the failure back to the cause

`both` is where the note disappears. Is it the root cause? It relies on a promise, which stands at the type `Index`: "the sorted names of its notes". Who breaks it? The lists are filled in one place, in `Put`. We stop there, but only for the word that interests us:

```console {os="Linux, macOS"}
(dlv) clearall
(dlv) break index.go:30
(dlv) condition 2 word == "terrace"
(dlv) restart
(dlv) continue
(dlv) continue
...
=>  30:			x.names[word] = append(x.names[word], name)
...
(dlv) print name
"2026-01-25-winter-terrace.txt"
(dlv) print x.names[word]
[]string len: 1, cap: 1, [
	"2026-06-11-roof-cafe.txt",
]
```

`append` puts the new name at the end, wherever it belongs. `exit` leaves the debugger. Now every fact from the beginning has an explanation. At the start, the notes come sorted by name, so "at the end" happens to be right. A changed note is taken out and put back in the last place. The tomatoes survived because their note is the last one in its lists anyway. The restart sorted everything again, until the next change. And the check in [the last section](#halve-the-search), whether the name stands in the list, was too weak a question. It should have been: is the list what it promises to be?

### Stack traces

How did the program get into `both`? The debugger answers with `stack`, shortened here:

```text
0  index.both                ./index/index.go:83
1  index.(*Index).look       ./index/index.go:70
2  index.(*Index).find       ./index/index.go:60
3  index.(*Index).Search     ./index/index.go:44
4  main.main                 ./cmd/replay/main.go:45
```

A **stack trace** lists the calls that are under way, with file and line, the newest one on top here. It is the call stack of chapter @memory in print. A program that crashes often prints one by itself. Here are three classics, one per language.

**C.** `setting.c` asks for a setting and measures how long the path will be. Without the setting, it says only "Segmentation fault". `gdb` tells more, if the program was built with `-g`:

```console {os=Linux}
$ gcc -g -o setting setting.c
$ gdb -q ./setting
(gdb) run
...
Program received signal SIGSEGV, Segmentation fault.
(gdb) backtrace
#0  __strlen_evex () at ../sysdeps/x86_64/multiarch/strlen-evex-base.S:81
#1  0x000055c1dd05b1a5 in room (folder=0x0) at setting.c:7
#2  0x000055c1dd05b1d6 in main () at setting.c:12
```

The crash happened in the C library. Millions of programs use its `strlen`, so suspect yourself first: go down the list to the first line that is your own file. There stands `folder=0x0`, the null pointer. It comes from line 11, one call further down, where nobody asked whether `getenv` found anything. As in the search, the place of the crash and the place of the mistake are two places.

**Rust.** `newest.rs` prints the last name of a list, and the second list is empty. Rust shows the calls if you ask through an environment variable:

```console {os="Linux, macOS"}
$ rustc --edition 2024 -g newest.rs
$ RUST_BACKTRACE=1 ./newest
...
attempt to subtract with overflow
stack backtrace:
...
   3: newest::newest
             at ./newest.rs:3:11
   4: newest::main
             at ./newest.rs:8:20
```

Line 3 says `names[names.len() - 1]`, and 0 minus 1 does not exist for a length. Built with `-O`, the program does not check the subtraction and reports `the index is 18446744073709551615` instead. A gigantic number like that is nearly always a small number that went below zero. `names.last()` returns an `Option` and makes you answer the question of the empty list. For stepping through a Rust program there is `rust-gdb`, which prints Rust's values readably.

**Python.** `gather.py` does not crash. It searches twice, and the second search also returns the hits of the first. Python brings its debugger along:

```console {os=all}
$ python3 -m pdb gather.py
(Pdb) break 7
(Pdb) continue
(Pdb) continue
...
-> found.extend(matching)
(Pdb) args
word = 'seven'
found = ['winter.txt', 'boards.txt']
```

The second call has only just begun, and `found` is already full. The function starts with `def gather(word, found=[])`: the trap from chapter @functions-and-lists, a list as a default, made once and shared by all calls. The cure is the same too, `found=None` and a new list inside the function [3].

The three tools speak nearly the same language, which is good for your memory:

| | Delve | pdb | gdb |
|---|---|---|---|
| stop at a line | `break index.go:83` | `break 7` | `break setting.c:7` |
| only if | `condition 1 word == "terrace"` | `condition 1 word == 'seven'` | `condition 1 folder == 0` |
| go on, next line | `continue`, `next` | `continue`, `next` | `continue`, `next` |
| into the function | `step` | `step` | `step` |
| show | `print name` | `p name` | `print folder` |
| the calls | `stack` | `where` | `backtrace` |

Editors offer the same with a click beside the line number.

## Logging

A debugger stops the program. You cannot do that to a service that others are using, and you cannot stop yesterday at all. **Logging** means that a program writes down, while it runs, what it does. Without `service.log`, we would have had nothing but Imke's story.

Go's package `log/slog` writes lines from a message and pairs of name and value [4]. Such lines can be read by a person and taken apart by a program, as `replay` does. Each one has a level:

| Level | For | Example |
|---|---|---|
| `DEBUG` | the search for a fault, normally switched off | the result of each step |
| `INFO` | the normal events you will ask about later | a note was changed |
| `WARN` | odd, but the program goes on | a file is not in UTF-8 |
| `ERROR` | something was not done | the database cannot be opened |

In the search, one line at the right place is enough. `find` is called for every node of the query tree, because `look` calls it again for both sides:

```go {file=index/index.go}
func (x *Index) find(node query.Node) []string {
	found := x.look(node)
	slog.Debug("find", "node", node, "found", len(found))
	return found
}
```

With `AIMEE_LOG=debug`, `replay` switches the level on. The times are left out here:

```console {os="Linux, macOS"}
$ AIMEE_LOG=debug bin/replay ../collection small.log "terrace winter"
... level=DEBUG msg=find node=terrace found=2
... level=DEBUG msg=find node=winter found=1
... level=DEBUG msg=find node="(terrace and winter)" found=0
```

This is "halve the way" in a single run: 2, 1, and then 0, where 1 was due. It also proves that the parser built the right tree. If you prefer `print` to a debugger, you are in good company, as long as the lines are removed afterwards or become debug lines like this one.

What should be in a log? Whatever you need to repeat an event: time, what happened, to which thing, with what result. What should not? Passwords, session tickets and keys never, and personal data only for a good reason [5]. The normal log of Imke's service says `words=2 found=0`, but not which words. What somebody searches for at night is nobody's business, not even that of the person who looks after the service. The names of the notes are in the log, and that is already a compromise.

## Fuzzing: feed it nonsense

So far a fault had to find Imke. You can also go looking for faults. **Fuzzing** means running a program with masses of generated input until something breaks.

"It started on a dark and stormy night." This is how the first study begins, and it is true: Barton Miller was connected to his computer by telephone line, the rain disturbed the line, and the stray characters made ordinary programs crash. In 1990, he and two others published what random characters do to 88 Unix programs. On each system, about a quarter to a third of them crashed or hung [6].

A fuzzer needs a rule that must hold for *every* input. For the parser of Aimee there is a good one: a tree that is printed and read again must be the same tree. This is `query/fuzz_test.go`:

```go {file=query/fuzz_test.go}
	f.Fuzz(func(t *testing.T, text string) {
		node, err := Parse(text)
		if err != nil {
			return // a query may be refused
		}
		again, err := Parse(node.String())
		if err != nil {
			t.Fatalf("Parse(%q) = %s, which is refused: %v", text, node, err)
		}
		if !reflect.DeepEqual(again, node) {
			t.Fatalf("Parse(%q) = %#v, then %#v", text, node, again)
		}
	})
```

Above it, two calls of `f.Add` give examples to begin with. Go changes them and prefers inputs that reach new parts of the code [7]. The ordinary tests of this parser are all green, and no fault was put into it for this chapter. How long will it hold out?

```console {os=all}
$ go test ./query -fuzz FuzzParse
...
        fuzz_test.go:19: Parse("!A:0") = a:0, which is refused: character 1: I do not know "a:", only "since:" and "before:"

    Failing input written to testdata/fuzz/FuzzParse/225452215be8d8ea
```

That took less than a second. Your input will look different. `!A:0` is nonsense, and nobody types that. So translate it: what is a sensible query with a character in front and a colon in the middle?

```console {os="Linux, macOS"}
$ bin/replay ../collection service.log 'terrace "since:2026-05"'
Found: 0
```

Quotes around a filter, as people are used to from search engines. Two notes should come. Instead of a date, Aimee looks for the *word* `since:2026-05`, which is in no note, and says nothing about it. This fault is real. It has been in your Aimee since chapter @query-language, and neither its author nor its tests noticed. `classify` in `lexer.go` looks for the filter first and cuts off the quote afterwards. The repair turns that around:

```go {file=_repaired/lexer.go}
	// Cut the left end first, or a quote in front hides the filter.
	whole := normalize(text)
	rest := strings.TrimLeftFunc(whole, func(c rune) bool {
		return !unicode.IsLetter(c) && !unicode.IsNumber(c)
	})
	at := position + utf8.RuneCountInString(whole) - utf8.RuneCountInString(rest)
	name, value, colon := strings.Cut(rest, ":")
```

The two messages below it now use `at`, so that the mark still points to the right character. The whole file is in `_repaired/lexer.go`. (Go ignores folders whose names begin with `_`.) Copy it over `query/lexer.go` and build `replay` again:

```console {os="Linux, macOS"}
$ cp _repaired/lexer.go query/
$ go build -o bin/ ./cmd/replay
$ bin/replay ../collection service.log 'terrace "since:2026-05"'
character 16: "2026-05\"" is not a date, write since:2026-05 or since:2026-05-14
```

Aimee now refuses and says where. That is less than some would wish, and much better than a wrong "nothing found". With the repair, the fuzzer ran for half a minute without finding anything, about 377,000 inputs. That is a good sign and no proof: fuzzing shows that a fault is there, never that none is left.

## Ask the AI, but check

An AI has read about more faults than you will ever meet. That makes it a good second opinion and a bad judge. We told a small model what Imke would tell a friend: two words, the note is gone, after a restart it is back, what is the cause? Part of the answer, word for word:

> **Root Cause (Most Likely):** The search service is performing a case-sensitive, exact-word-order match, and the note contains "winter terrace" (reversed order), which does not match the query "terrace winter".

It continued with advice to enable a full-text search. The answer is fluent, confident, and refuted by a line in the notebook: `winter terrace` is missed too. It does not even fit the question, because a restart does not change the order of words. A model finds the *usual* cause for a description, and with a vague description that is all it can do.

So give it what a colleague would want: the facts, the minimal example, the code, and a task that it cannot answer with a cure. Our request, slightly shortened:

```text
A search in our Go program misses a note. Facts, each one checked:
- "terrace" finds the note, and so does "winter".
  "terrace winter" finds nothing.
- The query is parsed correctly as (terrace and winter).
- After a restart, all three searches find the note.
- The fault needs only these two events, in this order: ...
Name three possible causes. For each one, give an experiment that could
refute it, and say what I would see. Do not repair anything.
```

With `Put`, `Delete` and `both` below it, the same model named a race condition, then a moment in which the note is deleted and not yet added again, then once more a race, until our limit on the length cut the answer off. All three are wrong: `replay` does one thing after the other, and ten runs gave ten times the same result. A larger model may do better. But its first experiment ended with a look into both lists after the second event, to see whether the name is there. Whoever takes that look sees June before January.

This is the right use. The guesses go into the notebook with the others, the experiments you carry out yourself, and nothing is repaired because an answer sounds good. If the AI proposes the same corner for the third time, more questions will not help. A new fact will.

> **Remember:** An explanation is confirmed when it predicts something that you did not know yet, and not when it sounds plausible.

## A regression test for every fault

We believe we know the cause. The proof is that we can switch the fault on and off. Before the repair, we write the test that shows it, in the words of the minimal example. It is already in `_repaired/order_test.go`:

```go {file=_repaired/order_test.go}
func TestChangedNoteIsFound(t *testing.T) {
	x := New()
	x.Put("2026-06-11-roof-cafe.txt", "a terrace with a view")
	x.Put("2026-01-25-winter-terrace.txt", "the terrace in winter")
	node, _ := query.Parse("terrace winter")
	want := []string{"2026-01-25-winter-terrace.txt"}
	if got := x.Search(node); !slices.Equal(got, want) {
		t.Errorf("got %v, want %v", got, want)
	}
}
```

Type it into a new file `index/order_test.go`, with the head of `index_test.go`. It must be red first:

```console {os=all}
$ go test ./index
--- FAIL: TestChangedNoteIsFound (0.00s)
    order_test.go:17: got [], want [2026-01-25-winter-terrace.txt]
```

A test like this is a regression test, as you know it from chapter @first-tests: it guards against the return of a fault. Now, where do we repair? There are several places:

| Repair | What it does |
|---|---|
| restart every night | hides the failure until noon |
| sort in `both`, before every search | right results, but it makes every search pay, and the next function that trusts the lists is wrong again |
| go through the whole list instead of halving it | right too, and the promise "sorted" is still a lie |
| insert at the right place in `Put` | the promise holds, for all who rely on it |

Repair where the wrong value is made, not where it hurts. In `Put`, one line becomes three:

```go {file=_repaired/index.go}
		names := x.names[word]
		place, _ := slices.BinarySearch(names, name)
		x.names[word] = slices.Insert(names, place, name)
```

`BinarySearch` also returns the place where a missing name belongs. After the change, the test is green, and `bin/replay` with the whole `service.log` finds the terrace, once you have built it again. The counter-check: put the old line back, and the test must turn red. If it stays green, you repaired something else.

Two questions close the case. *Where else?* A mistake that somebody made once was often made twice, so look for other functions that trust a sorted list. *Why did nobody notice?* The old tests put all notes in sorted order. The comment said "sorted", and nobody checked the comment. That answer improves more than one line of code.

## Exercise: the passport

You need the folder `practice` with `Put` repaired and `replay` built again.

Imke's next complaint: "I looked for `winter or passport` and got one note. Two should come. My brother typed `passport or winter` and got both. He says it is me."

### Part A: facts and notebook (15 minutes)

Make a file `notebook.md` with four columns: guess, prediction, experiment, result. Repeat the fault with `replay` and `service.log`. Then write down at least two guesses, and carry out an experiment for each that could refute it.

### Part B: narrow it down (15 minutes)

Let `halve.py` find a minimal example. What does it tell you that you did not know? Then stop at the right function with Delve, step with `next`, and look at both lists at the end of the loop.

### Part C: repair and prove it (20 minutes)

Write a test that is red, repair the root cause, and do the counter-check. Then ask your two closing questions.

### Part D: your own Aimee (15 minutes)

Bring `fuzz_test.go` into the folder `query` of your own Aimee. Let it find the fault with the quote there, and take over the repaired `lexer.go`. Run all your tests. If your parser has grown since chapter @query-language, change only `classify`.

<details>
<summary>Hints for the solution</summary>

**Part A.** `passport or winter` finds two, `winter or passport` one, and `replay` reports the passport as missed. A guess such as "it is the fault with the sorting again" is refuted by `start.log`: there every list is sorted, and the note is missed all the same.

**Part B.** A single line remains, the one with the passport. The note about the terrace is not needed! So the fault does not lie in two hits that disturb each other. It is enough that the left word has no hits. In `either`, the loop ends as soon as *one* list is empty. The last line then adds what is left of the left list, and what is left of the right one is forgotten:

```go
	return append(found, left...)
```

**Part C.** At most one of the two lists still has names, so both may be added:

```go {file=_repaired/index.go}
	// At most one of the two still has names.
	return append(append(found, left...), right...)
```

The test asks in both directions, see `TestOrInBothDirections` in `_repaired/order_test.go`. Where else? Every function that goes through two lists at once has such an end. Why did nobody notice? The old test has `garden or winter`, and there the longer end happens to be on the left.

**Part D.** After the failure, a file lies in `query/testdata/fuzz/FuzzParse`. A normal `go test` runs it every time from now on. Commit it: the fuzzer has written your regression test for you.

</details>

### How to check your solution

- `bin/replay` prints no line with `Missed:` for `terrace winter`, `winter or passport` and `passport or winter`.
- Your notebook has at least one refuted guess. If every guess was right at once, look at whether you wrote them down afterwards.
- Counter-check: with the old line in `either`, your new test is red and `TestChangedNoteIsFound` is still green. So each test guards its own fault.
- In your own Aimee, `terrace "since:2026-05"` is refused with a position.

## Summary

- Separate what you have seen from what you believe. "It cannot be" means that one of your beliefs is wrong.
- First make the fault come back with one command. Then make the case smaller until nothing more can go.
- Guess, predict, try, write down. A guess that nothing could refute is of no use.
- When ideas run out, halve: the way of the data, the input, the history.
- A debugger shows one moment exactly, a log shows what happened when you were not there. A stack trace shows the way to the crash, and the mistake often lies further back.
- Fuzzing finds faults before your users do. An AI supplies guesses, and the experiment decides.
- Repair the root cause, with a test that was red before.

Imke got her dinner outside. It had two degrees and there were blankets. The brother was right about the terrace and wrong about the restart.

### Review questions

1. A restart makes a fault disappear. What do you know now, and what not?
2. Why do you write down the prediction before the experiment?
3. The top line of a stack trace is in a library that the whole world uses. Where do you look first?
4. The fault would also be gone if `both` sorted its lists. Why is `Put` the better place?
5. A fuzzer ran for an hour and found nothing. What does that prove?

<details>
<summary>Answers</summary>

1. The fault depends on something that the running program had collected: its state. You know neither what is wrong with it nor who made it wrong, and the fault will return.
2. Because afterwards almost every result can be made to fit. Only a prediction that could fail tests the guess.
3. At the first line below it that belongs to your own program, and at the values that it handed over.
4. `Put` breaks the promise that the lists are sorted. Repaired there, it holds for every function that relies on it, and no search pays for sorting.
5. That the inputs of this hour did not break the rule you gave it. Other inputs may, and a fault that your rule does not cover would not be noticed at all.

</details>

### New terms

root cause, minimal example, delta debugging, debugger, breakpoint, stack trace, logging, fuzzing. Short explanations are in the glossary (chapter @glossary).

### What comes next

This time you had two packages, a log and the author's comments. [The next chapter](#chapter-other-peoples-code) hands you forty thousand lines by strangers, some of whom have long since changed jobs. In "Libraries, legacy code and open source" you learn to find your way there, and to decide which of these strangers' programs you want to depend on.

## Sources {-}

1. Andreas Zeller: The Debugging Book, chapter "Introduction to Debugging", <https://www.debuggingbook.org/html/Intro_Debugging.html>
2. Andreas Zeller, Ralf Hildebrandt: "Simplifying and Isolating Failure-Inducing Input", IEEE Transactions on Software Engineering, volume 28, number 2, February 2002, <https://www.st.cs.uni-saarland.de/papers/tse2002/tse2002.pdf>
3. Python documentation, "Programming FAQ", section "Why are default values shared between objects?", <https://docs.python.org/3/faq/programming.html>
4. Go, package log/slog, <https://pkg.go.dev/log/slog>
5. OWASP Cheat Sheet Series, "Logging Cheat Sheet", section "Data to exclude", <https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html>
6. Barton P. Miller, Lars Fredriksen, Bryan So: "An Empirical Study of the Reliability of UNIX Utilities", Communications of the ACM, 1990, <https://users.cs.northwestern.edu/~robby/courses/395-495-2009-fall/fuzz.pdf>
7. Go documentation, "Go Fuzzing", <https://go.dev/doc/security/fuzz/>

Further reading: the manual of Delve, <https://github.com/go-delve/delve/tree/master/Documentation/cli>, and that of pdb, <https://docs.python.org/3/library/pdb.html>.

Imke, the brother, the dinner and `service.log` are invented.
