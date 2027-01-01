# Coding with AI

**Learning goal:** After this chapter you can have an AI write a function and prove yourself that it is right.

**Prerequisites:** chapters @ai-as-tutor, @first-tests, @versions and @clean-code, and your folder `aimee` with the Go module from chapter @query-language. An AI assistant of your choice is useful. Without one, you work with the answers printed here.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4 and Rust 1.93.1. All code by an AI is real. Most of it comes from small models that ran on the test machine with llama.cpp on 28 December 2026, at the setting that varies least (temperature 0): Qwen3.5 4B, and in one named place Granite 4.1 8B, both from the registry Docker Hub. The machine had four processor cores and no graphics card. One request also went to a large rented model, `claude-sonnet-5-6` of Anthropic, on 31 December 2026. Each request was sent once, and the first answer counts. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. Other rented services were not tried out.

## Four minutes, 134 lines: who checks them?

Your book club has moved into a calendar app. No more slips of paper, no more messages at midnight, and nobody asks Aimee any more when the next meeting is, because Aimee does not know. The app can export everything as one file, `club.ics`. You open it, see lines such as `DTSTART;TZID=Europe/Berlin:20260514T190000`, and close it again.

This is work for a machine. So you ask one, in one sentence:

```text
Write a Go function that imports an .ics calendar file.
```

Qwen3.5 4B, a small model on an ordinary computer, answers in just under four minutes. The program has 134 lines, tidy names, a comment above every step, and it checks every error. Above it stands how it works:

```text
The most robust way to do this in Go is by using the standard `encoding/csv`
package (since iCalendar is essentially a CSV with quoted fields) or a dedicated
library like `github.com/jordan-wright/go-ical`.
```

Two statements, both in a tone of long experience. Check the first with the line you saw: `DTSTART;TZID=...:2026...` has no commas and no quotes. The format has nothing to do with CSV. Then the second:

```console {os=all}
$ go get github.com/jordan-wright/go-ical
go: module github.com/jordan-wright/go-ical: git ls-remote ...
...
Confirm the import path was entered correctly.
```

There is no such package. The model made it up. We put the same sentence to another model, Granite 4.1 8B. It recommended `github.com/robfig/go-ics`, with instructions for the installation. That one does not exist either.

And the program itself? Saved as `main.go` in a folder of its own, it gives this:

```console {os=all}
$ go build .
...
./main.go:34:29: cannot use scanner (variable of type *bufio.Scanner) as io.Reader value in argument to csv.NewReader: *bufio.Scanner does not implement io.Reader (missing method Read)
```

It has never run, because nobody ran it. Having a program written by another program is called **code generation**. That is much older than AI: a compiler generates machine code, by fixed rules, and with the same input it always does the same. A language model generates what usually stands in such a place. The result can be right, and it looks the same when it is wrong.

A large rented model makes fewer mistakes, and you wait seconds. [We tried that too](#the-same-request-a-stronger-model), and one of our tests stayed red all the same. The machine can write for you, but it cannot accept the result for you, and this chapter is about doing that well.

There is a name for the opposite. In February 2025, Andrej Karpathy, who had worked on AI for many years, called it **vibe coding**: say what you want, accept everything without reading it, and paste each error message back in until it runs. Karpathy meant projects for a weekend that are thrown away afterwards. The word was soon used for all programming with AI, and Simon Willison objected: whoever checks, tests and can explain the code is developing software, no matter who typed it. Willison's rule is simple: do not commit code that you could not explain to somebody else [1]. For a party game, vibe coding is great fun. Aimee has your notes in it.

By the end, Aimee imports three kinds of files: Markdown with a head of data, tables in CSV, and calendars.

## Specification: say exactly what you want

What was wrong with our one sentence? It leaves open what the function gets, what it returns, and what counts as a mistake. The model filled every gap with something usual.

A **specification** says what a program must do, precisely enough that two people would agree whether it does. How it does it stays open. A good request to an AI has three parts:

| Part | Question | In our case |
|---|---|---|
| Goal | What is it for, and what is the function called? | `func Markdown(text string) (Note, error)` |
| Material | What is already there, and what does the input look like? | the type `Note`, a typical file |
| Acceptance | How do we decide whether it is done? | seven rules |

An **acceptance criterion** is a condition that can be answered with yes or no. "Handles errors well" is none. "Returns an error if the date is not a real day" is one, because you can try 30 February.

We begin with the simplest format. Many programs for notes write Markdown files with *front matter*, a few lines of data between two lines `---`:

```text
---
title: "Raised beds: the plan"
date: 2026-03-15
tags: garden
---
# Raised beds

Two along the fence.
```

Everything an importer returns has one shape. In your folder `aimee`, make a folder `importer`, and in it the file `importer.go` with the line `package importer` and this type:

```go {file=importer/importer.go}
// Note is one note, before it gets a file name.
type Note struct {
	Date  string // like 2026-05-14, or "" if there is none
	Title string
	Text  string
}
```

You decide on such shapes yourself. They are the seam between the parts, and every later importer has to fit them. Then the request. After the goal, this type and the file above come the rules:

```text
1. Front matter exists only if the first line is exactly ---. It ends at the
   next line that is exactly ---.
2. Of the front matter, use title and date. Ignore all other lines.
3. A value is everything after the first colon, without spaces around it and
   without one pair of double quotes around it.
4. If there is no title, the title is the first line of the body that is not
   empty, without the # signs and spaces before it.
5. Text is the body, without empty lines at its start and end. A line --- in
   the body stays in it.
6. \r\n at the end of a line counts like \n.
7. Return an error if the second --- is missing, or if the date is not a real
   day in the form 2026-03-15.
```

At the end stands what is not wanted: "uses only the standard library of Go. Do not add other exported names. Answer with the complete file, package importer, without explanation."

Writing this may take you longer than the answer takes to arrive. It is not lost time. Rule 5 answers a question that turns up only while writing: may a line `---` stand in the text? Whoever writes the function has to decide that sooner or later. Without the rule, the model would have decided it, and told nobody.

All requests of this chapter are in the folder `coding-with-ai/requests` of the repository [software-development-examples](https://github.com/rbe/software-development-examples), and the answers, word for word, in `answers`. The requests contain an invented file and no private note. If you use a rented service, that is all it gets.

![You write the specification and your own tests. The AI writes code from the specification. The code goes through compiler, tests and review, and only then becomes a commit. From the check, a way leads back to the specification.](../images/request-and-check.svg)
*Figure: The AI sees the specification, the check does not see the AI. Under time pressure, people like to draw the arrow from "AI" straight to "Commit".*

## Tests as a contract

Before you look at the answer, write down what you will accept. Once you have seen code, you begin to think its way, and you test what it does instead of what it should do.

The seven rules turn into a table of cases, as in chapter @first-tests:

```go {file=importer/md_test.go}
		{"no front matter", "# Hedge\n\nCut it in March.", Note{"", "Hedge", "# Hedge\n\nCut it in March."}},
		{"no title", "---\ndate: 2026-03-15\n---\n\n## Hedge\nCut it.", Note{"2026-03-15", "Hedge", "## Hedge\nCut it."}},
		{"a line in the body", "Before\n---\nAfter", Note{"", "Before", "Before\n---\nAfter"}},
```

There are seven such cases, and three more files that must be refused. The model was not shown them. It knows the rules and one example. This is on purpose: whoever knows all the questions of an exam can pass it without understanding the subject, and a model that is told to turn a test green may write something that fits just this test.

Now the answer, `markdown.txt`. It has 121 lines, and at each place a comment names the rule it fulfills. This is the first one:

```go {file=answers/markdown.txt}
	// Rule 1: Find front matter boundaries
	for i, line := range lines {
		if line == "---" {
			if frontMatterStart == 0 {
				frontMatterStart = i
			} else {
				frontMatterEnd = i
				break
			}
		}
	}
```

`frontMatterStart` is 0 at the beginning, which is to mean "not found yet". Go through it with our typical file, in which `---` stands in line 0. What is in the two variables at the end?

First the compiler has its say. The answer began with `package main`, three imports were unused, and one variable was declared twice. We repaired these by hand and ran the tests:

```console {os=all}
$ go test ./importer
--- FAIL: TestMarkdown (0.00s)
    --- FAIL: TestMarkdown/the_typical_file (0.00s)
        md_test.go:24:
            got  {"" "" ""}, missing closing front matter delimiter
            want {"2026-03-15" "Raised beds: the plan" "# Raised beds\n\nTwo along the fence."}
...
```

All seven cases are red, even the example from the request. The first `---` sets `frontMatterStart` to 0, which still means "not found", so the second one is taken for the first, and an end is never found. For each file without front matter, the function returns an error too, in spite of the comment about rule 1.

Something else is instructive here. `TestMarkdownRefuses`, with its three broken files, is *green*. A function that refuses everything passes every test that expects a refusal. So a contract needs both kinds: what must succeed, and what must fail.

### What about tests written by the AI?

It can suggest cases, and it is good at that: "Which inputs could break these rules?" is a useful request. What must come out, you decide from the specification. If the same model writes the function and the expected results, one misunderstanding goes into both, and everything is green.

> **Remember:** Tests written after the code from the same head say "it does what it does". The expected result has to come from somewhere else.

## Small steps, small commits

We sent the model everything back: the messages of the compiler, the failed example with `got` and `want`, and the sentence "Check each of the seven rules again."

After three minutes, a new file came. The unused imports were gone. The loop above was the same, letter for letter, and so was the variable declared twice. The model had repaired what was easy to see and left the rest.

You can now go on like this: a third round, a fourth, each one longer than the last. With a strong model this often leads to the goal. When two rounds bring no progress, the request is usually too big. So ask for less. What was hard here is one step, finding the borders of the front matter:

```text
func splitFrontMatter(text string) (front []string, body string, err error)

It separates the front matter of a Markdown file from its body.
```

Below it stood four rules and two examples. The answer took 45 seconds:

```go {file=answers/split.txt}
	endIndex := -1
	for i := 1; i < len(lines); i++ {
		if lines[i] == "---" {
			endIndex = i
			break
		}
	}
```

This time "not found" is `-1`, a number that no line has, and the search begins below the first line. Save the answer in `importer/markdown.go`, copy `split_test.go` from the repository, and check it:

```console {os=all}
$ go test ./importer
ok  	example.org/aimee/importer	0.002s
```

The same model that got lost in 121 lines solves the hard part in 34. A small function has another advantage: *you* can keep all of it in your head.

Then read it once more. At its start stands this:

```go {file=answers/split.txt}
	if len(lines) == 0 {
		return nil, "", nil
	}
```

`strings.Split` returns at least one line here, even for an empty text. These three lines can never run, so delete them, test again, and keep what you have:

```console {os=all}
$ git switch -c importer
$ git add importer
$ git commit -m "Split front matter from the body"
```

One branch for the whole attempt, one commit for each accepted part. If the next answer spoils something, `git restore .` takes you back to the last state that you have checked. Without these commits, you would have to find out by hand which of the many lines were the good ones.

The next step was a function `entry`, which takes a line such as `date: 2026-03-15` apart. Its answer left the space after the colon in the value, although the request had an example for exactly that. A `strings.TrimSpace` repairs it, and then this condition comes into play:

```go {file=answers/entry.txt}
	if len(value) > 0 && value[0] == '"' && value[len(value)-1] == '"' {
		value = value[1 : len(value)-1]
	}
```

The request also said that a single quote sign alone stays. What happens with a value that consists of just one `"`? It begins with a quote and ends with one, the same. Our test for it:

```text
panic: runtime error: slice bounds out of range [1:0]
```

A title with one quote would have brought the program down. The repair is `len(value) >= 2`. That was quick to do by hand, and a new request would have taken longer.

`Markdown` itself now only connects the parts, and we wrote it ourselves. This is its middle:

```go {file=importer/markdown.go}
	note := Note{Text: strings.Trim(body, "\n")}
	for _, line := range front {
		switch key, value := entry(line); key {
		case "title":
			note.Title = value
		case "date":
			note.Date = value
		}
	}
```

Take the complete file and `md_test.go` from the repository, compare it with your own version, and commit it once all cases are green.

## Review what you did not write

Tests show what happens in the cases you thought of. A review looks for the rest. In a file of your own, you know why each line is there. In generated code, nobody knows, so you need an order in which to read:

1. **Direction.** Is this the right way to solve it? If not, stop reading here.
2. **Border.** What goes in, what comes out, which names can others use? Does it match the specification?
3. **Foreign things.** Which packages does it import? Do you know each of them?
4. **Errors and ends.** What happens with nothing, with one, with the last one? Where is an error swallowed?
5. **Effects.** Does it write, delete, send, or start something?
6. **Too much.** What is there that nobody asked for?

Here is the test of the first point. For the CSV importer we had written six rules. One of them says that a field in quotes may contain commas and line breaks:

```text
date,title,text
2026-04-02,Hall paint,"Chalk white, two coats."
,Ladder,Lent to Vera.
```

The answer had 195 lines. It read the text line by line and split each line with a function of its own, `parseCSVFields`. You can stop at this point. Go through the list again: a field with a line break cannot be read line by line, whatever the rest looks like. And Go has a package for this format, `encoding/csv`, which the same model had recommended for calendars, of all things.

If you read on out of curiosity, you find that it also forgets the last column of every line, and so refuses every normal table. That would have been quick to repair. The repair would have been a mistake, because the wrong direction would have stayed.

This was partly our own fault. The specification did not say what we knew. We added a rule, "Read the rows with the package encoding/csv", and threw the first answer away. The second one used the package, and it looked for the names of the columns in *every* row. Our typical file ended with `line 1: invalid date format 'date'`: it had taken the heading for a note.

Then we wrote the loop ourselves. `encoding/csv` does the hard part, and it even knows in which line of the file a row begins:

```go {file=importer/csv.go}
		note := Note{value("date"), value("title"), value("text")}
		line, _ := reader.FieldPos(0)
		if note.Title == "" {
			return nil, fmt.Errorf("line %d: the title is missing", line)
		}
```

`value` is a small function that finds the field for the name of a column. The whole file has 52 lines. Copy `csv.go` and `csv_test.go`, and commit.

### Packages that do not exist

Point 3 deserves a closer look, since two of our models had each invented a package. Researchers had 16 models write 576,000 programs in Python and JavaScript. Of all the packages that were recommended, 19.7 percent did not exist: about 5 percent with the commercial models, almost 22 with the open ones. In a second experiment, they repeated 500 of the requests that had led to an invented name, ten times each. 43 percent of the invented names came back all ten times [2].

The last number is the dangerous one. If a model keeps recommending the same invented name, somebody can register a package under this name and put into it what they like. Whoever then follows the advice installs it. The error message at the beginning of this chapter was the *good* outcome.

> **Careful:** Before you install a package that an AI names, look it up yourself: does it exist, who maintains it, since when, and who else uses it? "It could be installed" is no answer to any of this.

And ask first whether you need it. Our three importers get along with what Go brings with it. The chapter ["Scripts of Your Own That Give Nothing Away"](https://github.com/rbe/security-book/blob/main/chapters/own-scripts/content/own-scripts.md) of the Security Book shows how to pin a foreign package to one checked version.

## What the compiler already rejects

A part of the check costs you nothing. How large it is depends on the language, so we gave the same task three times:

```text
It takes the start of a calendar event and returns the day.
day_of("20260514"), day_of("20260514T190000") and day_of("20260514T190000Z")
all give "2026-05-14".
```

Every other form and every day that does not exist must be refused. Here is the heart of the Python answer, without its comments:

```python
        dt = datetime.strptime(value, "%Y-%m-%dT%H:%M:%S%z")
```

After it, the function tries `"%Y%m%d"` and then `"%Y-%m-%d"`. Compare the first pattern with the values above. It wants hyphens and colons, and there are none. The Go answer had one attempt only:

```go {file=answers/day.txt}
	t, err := time.Parse("20060102", value)
	if err != nil {
		return "", errors.New("invalid date format")
	}
	return t.Format("2006-01-02"), nil
```

This accepts the day alone and refuses the other two forms. The Rust answer came in two versions. The first one used `chrono`, a real and well-known package that does not belong to the standard library. Below it, the model noticed this by itself and wrote a second version that calculates with numbers:

```rust {file=answers/day2.rs}
    if let Ok(year) = s.parse::<u32>() {
        if let Ok(month) = s[4..6].parse::<u32>() {
            if let Ok(day) = s[6..8].parse::<u32>() {
```

For the month it takes characters 4 and 5, for the day 6 and 7. And for the year? Predict what comes out for `20260514`, then compare with what we got:

| Answer | Before the start | `20260514` | `20260514T190000` |
|---|---|---|---|
| Python | nothing | right | refused, wrong |
| Go | refused: `"fmt" imported and not used` | right after the repair | refused, wrong |
| Rust, first | refused: `use of unresolved module or unlinked crate` | never ran | never ran |
| Rust, second | one warning | `20260514-05-14` | refused, wrong |

The compilers found an unused import and a missing package. That is worth something, because it happens at once and costs no thought. Python would have reported a missing package only at the start.

But no compiler found the real fault, and all three languages have it: two of the three examples in the request do not work. The third answer even turns the whole number into the year. For Rust this is fine, since the types fit. `20260514` is a perfectly good `u32`, and the function promises some text, which it delivers.

### Do not silence the compiler

There is a trap in repairing such messages. For the calendar we need a function `unescape`, because commas are written there as `\,` and line breaks as `\n` [3]. The logic of the answer was right at the first attempt, but the types were not:

```console {os=all}
$ go test ./importer
...
importer/ics.go:102:23: cannot use next (variable of type byte) as rune value in argument to result.WriteRune
importer/ics.go:109:21: cannot use value[i] (value of type byte) as rune value in argument to result.WriteRune
```

The first idea is to give the compiler what it asks for: `result.WriteRune(rune(value[i]))`. The compiler is content, and most cases are green. One is not:

```text
Café\; roof: got "CafÃ©; roof", want "Café; roof"
```

You know this from chapter @numbers-and-text. `value[i]` is a byte, and the `é` consists of two. Each of them was turned into a letter of its own. The right repair is `WriteByte`, which passes the bytes on as they are. The message was a question: do you mean bytes or letters? `rune(...)` answered it without having thought about it. An AI that is asked to get rid of a message likes to answer in the same way.

| Check | Finds | Does not find |
|---|---|---|
| Compiler | wrong types, missing names and packages | a wrong result of the right type |
| Tests | wrong results in the cases you thought of | the case nobody thought of |
| Review | wrong direction, foreign packages, too much | what a tired reader skips |

## When you write it yourself

The calendar was the reason for all this, and we did ask for the whole importer at once, with eight rules. The answer has 183 lines and no end. In the middle of the last check, the model began to argue with itself in comments:

```go {file=answers/ics.txt}
		// But wait, the check inside the loop for END:VEVENT is:
		// if strings.HasPrefix(line, "END:VEVENT") { ... currentEvent = nil }
		// So if we exit the loop, currentEvent is nil only if the last event was closed.
		// If the last event was not closed, currentEvent is not nil.
		// So we need to check if currentEvent is not nil.
```

This paragraph repeats until the permitted length of the answer is used up. "But wait" occurs eleven times.

So we took small steps again. One of them is `unfold`. Calendar files break long lines: the rest goes to the next line, which then begins with a space [3]. The function has to join them. The answer had 48 lines with two loops, and the compiler refused it, because it put the joined line into a variable and never used it. Before you repair 48 lines, ask what the thing would look like if you wrote it yourself:

```go {file=importer/ics.go}
func unfold(text string) []string {
	text = strings.ReplaceAll(text, "\r\n", "\n")
	text = strings.NewReplacer("\n ", "", "\n\t", "").Replace(text)
	return strings.Split(text, "\n")
}
```

A line break with a space after it disappears. That is the whole rule, in three lines. Our request for it had fourteen.

This leads to a rule of thumb for what to give away:

| Give it to the AI | Write it yourself |
|---|---|
| you can say exactly what is right, and check it quickly | describing it takes longer than writing it |
| much dull work of a known kind | the core, on which everything else rests |
| a throwaway program, a first draft | something you want to learn |
| a language in which you can still read the result | something whose mistakes you would not notice |

Does it save time at all? That is harder to say than it feels. In early 2025, 16 experienced developers did 246 real tasks in projects they knew well, with and without AI by lot. With AI they took 19 percent *longer*. Afterwards, they believed that it had made them 20 percent faster [4]. A repetition with newer tools a year later suggested a gain, but the authors themselves call the data weak, partly because many developers no longer wanted to do tasks without AI [5]. So do not carry the 19 percent around as a law. Keep the gap between feeling and stopwatch in mind, and in the exercise, measure.

### The gap in our own specification

With `unfold`, `unescape` and a small `property` that takes a line apart, we wrote `ICS` ourselves. All cases from the eight rules are green, and nothing in them mentions a reminder. So give that function an event with one:

```text
BEGIN:VEVENT
DTSTART:20260514
SUMMARY:Dentist
DESCRIPTION:Bring the X-ray.
BEGIN:VALARM
ACTION:DISPLAY
DESCRIPTION:Reminder
END:VALARM
END:VEVENT
```

Inside the event stands an alarm, which has a `DESCRIPTION` of its own [3]. The note that comes out does not say "Bring the X-ray." It says "Reminder". No model is to blame. Our specification knew nothing of alarms, so neither did the tests, and the code did exactly what we had asked for.

This is the limit of the whole procedure. Tests compare code with your specification. Only real files, and the document in which the format is laid down, compare your specification with the world. The case is now in `ics_test.go`, and the loop remembers which part of an event it is in:

```go {file=importer/ics.go}
		case inside != "":
			if name == "END" && value == inside {
				inside = ""
			}
		case name == "BEGIN":
			inside = value
		default:
			event[name] = value
		}
```

Copy `ics.go`, `ics_test.go`, `unescape_test.go`, and then the complete `importer.go` with `importer_test.go`. It has one function for everybody who does not want to know about formats:

```go {file=importer/importer.go}
// Import returns the notes in a file. The ending of the name decides how the
// data is read. With an error, it returns no notes.
func Import(name string, data []byte) ([]Note, error) {
```

It also takes over what all three need: it refuses files that are too large or not in UTF-8, and it puts the name of the file in front of every error. It opens no file and writes none, so it is easy to test, and a web page can use it later just as well as a command.

### The same request, a stronger model

Would all this have been unnecessary with a better model? We sent `requests/ics.txt`, the eight rules for the whole importer, once more and unchanged, this time to `claude-sonnet-5-6`, a large rented model of Anthropic. (The draft of this chapter was written with a Claude model too. Take this as one measurement, not as a recommendation.) It had one answer, without a compiler and without a second try.

After 16 seconds, 99 lines were there. They compile, `go vet` has nothing to say, and there is no "But wait". And look at this piece:

```go {file=answers/ics-sonnet.txt}
		case name == "BEGIN":
			nested++
		case name == "END":
			if nested > 0 {
				nested--
			}
		case nested == 0:
			props[name] = value
		}
```

It counts how deep it is inside the event, and takes only what belongs to the event itself. This is the alarm, about which our request says nothing. The model had thought of what we had forgotten. Then we put the file in the place of our `ics.go`, moved `unescape_test.go` aside, because it tests a function that is now gone, and ran our tests for calendars:

```console {os=all}
$ go test ./importer
--- FAIL: TestICSRefuses (0.00s)
    ics_test.go:55: no day: got [{"" "Bins" ""}], <nil>, want only an error
```

All other cases are green. An event without a day has become a note without a date. Is that wrong? Read the request again. Rule 6 says of the date: "It must be a real day, otherwise return an error." The type `Note`, a few lines above, says: `"" if there is none`. Both sentences are ours, and for this event they contradict each other. The model chose one of them. That is allowed, but neither a comment nor a word beside the code says that there was a choice.

So the better model has not ended the checking. It has moved it. With the small one, we asked "does it compile?" and "does it do what we said?". With the large one, a harder question is left: *did we say what we want?* No compiler asks it. This time a test did, because it was written by somebody who had an opinion on the matter. The repair belongs in the request: "An event without DTSTART is an error."

### A million lines at once: the case of Bun

Does the procedure hold for something large? Bun, a program that runs JavaScript outside the browser, was written in Zig, a language in which you free memory by hand, as in C. In May 2026 it was moved to Rust, by one developer with an AI, in eleven days from the first line to the merge. This is what Jarred Sumner, who started Bun, reports [6].

First, who is speaking? Bun belongs to Anthropic, the company that makes Claude, and the code was written with a Claude model. The report comes from the seller, so to speak.

The reason was a long list of crashes and leaks, many of them memory used after it was freed, or never freed. Safe Rust refuses most of the first kind when compiling, as you saw in chapter @memory. The team had 535,496 lines of Zig. Look at what came before the first translated line:

- **Rules.** A guide said which pattern in Zig becomes which one in Rust.
- **A trial.** Three files of 1,448 were translated and checked before the others.
- **A contract that already existed.** The tests, with over a million checks, are written in TypeScript. So they did not care in which language Bun is written, and they were older than the new code.

At the peak, about 64 agents worked at the same time. Some wrote, and others had the single task of finding faults in the result. At API prices, all this would have cost about 165,000 dollars. The first Rust version, 1.4.0, came out in August.

All tests were green, and still 19 known faults had come in, by the team's own count. One of them looks harmless. In Zig, the argument of `assert` is always calculated. In Rust, `debug_assert!(...)` disappears from the finished program, with everything in its brackets, and here an important call stood in them. The same words, another meaning: no compiler objects to that.

Andrew Kelley, who created Zig, objected the next day [7]. The tests had not been enough to find the faults in the Zig code, so why should they be enough for a million lines that nobody had reviewed? Kelley also says that the features of the two languages had nothing to do with the matter. Kelley has an interest as well: Bun was a well-known user of Zig and gave money to its foundation, until the payments stopped. On the reviewing, the report says that Sumner checked how the agents did it and read a lot of the code as well. "A lot" is not all.

You need not decide who is right. Take two things home: the tests came from before and from other heads, and that made the attempt possible at all. And whether a green test suite replaces a reader is a question that you answer anew for each program, by what happens if it is wrong.

## Exercise: the same function twice

One part is missing: a note needs a file name. `FileName(note)` makes `2026-05-14-book-club.txt` from a date and a title. The complete specification is in `requests/name.txt`. The most important rules are these: small letters, each run of other characters becomes one hyphen, at most 60 characters, and nothing in the title may lead to another folder.

### Part A: read before you run (10 minutes)

This is the answer to our request for `property`, complete below its first line. It was to return the name in front of the first colon *or semicolon*, and the value after the first colon. Find three faults by reading. Which of them does the compiler report?

```go {file=answers/property.txt}
func property(line string) (name, value string) {
	if idx := strings.Index(line, ":"); idx == -1 {
		return "", ""
	}
	name = strings.ToUpper(line[:idx])
	value = line[idx+1:]
	return name, value
}
```

### Part B: write it yourself (25 minutes)

Look at the clock. Write `FileName` in `importer/name.go`, only from the specification. Then copy `name_test.go` and run it. Write down the time, and how many cases were red at the first run.

### Part C: have it written (25 minutes)

Rename your file to `name-mine.txt`, so that Go does not see it. Look at the clock again. Send the specification to an assistant, without the tests, or take our answer in `answers/name.txt`. Count everything until you accept it: waiting, reading, repairing.

Then write down, without looking: what does each version do with a title that is one word of 80 letters? For which one did you know the answer?

### Part D: bring the book club home (10 minutes)

Commit the version you trust more. Copy `cmd/aimee-import/main.go` and the folder `samples` from the repository, and import into a new folder, so that your own notes stay as they are. Add `/imported/` to `.gitignore`:

```console {os="Linux, macOS"}
$ mkdir imported
$ go build -o bin/ ./cmd/aimee-import
$ bin/aimee-import imported samples/club.ics samples/lists.csv samples/beds.md
2026-05-14-book-club.txt
2026-06-11-picnic-at-the-river.txt
2026-04-02-hall-paint.txt
ladder.txt
2026-03-15-raised-beds-the-plan.txt
```

Predict what a second run prints. For your own calendar, look at the exported file first: it says a lot about other people too. The time of day is lost in the import. If you want to keep it, begin with the specification. For this there is no solution here.

<details>
<summary>Hints for the solution</summary>

**Part A.** The import of `strings` is missing. `idx` exists only inside the `if`, so the lines below do not know it. The compiler reports both. The third fault it cannot see: the name is not cut at the semicolon, so `DTSTART;TZID=Europe/Berlin` never equals `DTSTART`.

**Part B.** `strings.FieldsFunc` splits a text wherever a function says so, and it leaves out empty pieces. `strings.Join` puts the hyphens in. Cut a `[]rune`, not the string.

**Part C.** The answer of our small model compiled at once, which none of its long ones had done. Then:

```text
name_test.go:20: "Book club": got "2026-05-14-Bookclub.txt", want "2026-05-14-book-club.txt"
name_test.go:20: "Ladder": got "Ladder.txt", want "ladder.txt"
panic: runtime error: slice bounds out of range [14:12]
```

The small letters are forgotten. A function `cleanRunes`, which nobody asked for, removes the spaces before they can become hyphens. It also deletes from a list while going through it, and crashes at `../../secret`. And `title[:60]` counts bytes, so it can cut an `é` in half. We would throw this answer away.

**Part D.** Every name appears again with `(already there)`, and no file changes. If two notes have the same date and title, only the first one is imported, and the message is the only sign of it.

</details>

### How to check your solution

- `go test ./importer` is green, and `go vet ./...` prints nothing.
- `python3 aimee.py --notes imported search "book club"` finds one note, and it says "Bring the book" and not "Reminder".
- Counter-check: replace `len(value) >= 2` in `markdown.go` with `len(value) > 0`. `TestEntry` must stop with a panic.
- You have two times on paper, and one sentence about which version you could explain to somebody.

## Summary

- A model writes what is usual. Whether it is right, you find out by running it.
- A specification names goal, material and acceptance. Every criterion can be answered with yes or no.
- Expected results come from the specification and from you, before you see the code. Keep some cases back.
- If two rounds bring no progress, ask for less. Commit every accepted part.
- Review the direction first. Look up every foreign package yourself.
- The compiler checks types, tests check results, a review checks sense. None of them notices a gap in the specification. Real files do.
- A stronger model moves the checking from "does it compile?" to "did we say what we want?". Where a request contradicts itself, it chooses, and may not mention it.
- What is quicker to write than to describe, write yourself.
- A large translation needs rules, a trial and tests that existed before. Even then, faults come in with all tests green.

Aimee knows about the book club now. The next meeting is in the kitchen at Vera's, and something to eat would be welcome. Of the 134 lines from the beginning, not one is left.

### Review questions

1. What is the difference between "robust error handling" and an acceptance criterion?
2. The tests for broken files are green, all others red. What kind of function does that?
3. Why should the AI not see all of your tests?
4. An AI recommends a package, and the installation works. Why is that no proof of anything?
5. The Rust answer compiles and returns `20260514-05-14`. Why does Rust not object?
6. All tests are green, and still "Reminder" was in the note. Where was the fault?
7. The large model turned an event without a day into a note without a date. Why was that not simply its mistake?

<details>
<summary>Answers</summary>

1. The criterion can be tried out and answered with yes or no. About the other one, two people can argue for a long time.
2. One that refuses everything. This is why a contract needs cases that must succeed as well.
3. So that they test whether it followed the rules. Code can be made to fit known cases and be wrong in all others.
4. Anybody can publish a package, also under a name that models like to invent. You want to know who is behind it.
5. The types are right: a number was read and a text returned. What the text should say stands only in the specification.
6. In the specification. It did not mention alarms, so neither the code nor the tests did.
7. The request said both: a date must be a real day, and it is empty if there is none. What can be held against the model is that it did not point out the contradiction.

</details>

### New terms

specification, acceptance criterion, code generation, vibe coding. Short explanations are in the glossary (chapter @glossary).

### What comes next

The type `Note` was the one thing in this chapter that no model was asked about. It has three fields, and all importers, the file name and the command depend on it. Add a fourth, such as the time of day, and count the files you have to open. Why this number is small in some programs and frightening in others is the subject of chapter @design.

## Sources {-}

1. Simon Willison: "Not all AI-assisted programming is vibe coding (but vibe coding rocks)", 19 March 2025, with the text by Andrej Karpathy, <https://simonwillison.net/2025/Mar/19/vibe-coding/>
2. Joseph Spracklen and others: "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", 2024, version of March 2025, <https://arxiv.org/abs/2406.10279>
3. Bernard Desruisseaux (editor): RFC 5545, "Internet Calendaring and Scheduling Core Object Specification (iCalendar)", September 2009, sections 3.1, 3.3.11 and 3.6.6, <https://www.rfc-editor.org/rfc/rfc5545>
4. METR: "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity", 10 July 2025, <https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/>
5. METR: "We are Changing our Developer Productivity Experiment Design", 24 February 2026, <https://metr.org/blog/2026-02-24-uplift-update/>
6. Jarred Sumner: "Rewriting Bun in Rust", Bun Blog, 8 July 2026, <https://bun.com/blog/bun-in-rust>. The date of version 1.4.0 is from <https://registry.npmjs.org/bun>
7. Andrew Kelley: "My Thoughts on the Bun Rust Rewrite", 9 July 2026, <https://andrewkelley.me/post/my-thoughts-bun-rust-rewrite.html>

The book club, its members and all notes are invented.
