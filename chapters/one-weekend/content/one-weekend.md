# One idea, one weekend

**Learning goal:** After this chapter you have built an idea of your own, published it and shown it to a person who uses it.

**Prerequisites:** chapters @scoping to @operations, and the sheet with your own idea from chapter @scoping. An agent of your choice is useful. Without one, you write the program yourself and plan twice the time for it.

> **Tested with:** The program of this chapter was written on 29 December 2026 by an AI assistant working as an agent (Claude Opus 5.6). It also wrote the rules and the tests, reviewed the result and delivered it. No human checked its work while it was being built. A second agent, with the model `claude-sonnet-5-6`, built the same program on 31 December 2026, and its times come from its Git log. All programs ran on Ubuntu 26.04 LTS with Go 1.26.8, Podman 5.7.0 and podman-compose 1.5.0, on the practice server from chapter @operations. The language in [the last section](#your-language-of-the-year) was tried out as printed there. Not tried out: a real server, and a real telephone and its calendar. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. And nobody has baked by it. The hours in the figure are a plan. Only the building was measured.

## Friday evening: cut the idea down

Anneli bakes six loaves for the Sunday market. The bread takes a day and a half, and most of that time it needs nobody. But when it does need somebody, it is particular about the hour. So on Thursday Anneli takes a pencil and calculates backwards from Sunday at eight: an hour to cool, fifty minutes to bake, fourteen hours in the refrigerator. From then on, a kitchen timer says when each step is over. That works on most Sundays. On the last one in March, the clocks went forward during the night. The timer did not know that, and the first customers got their bread hot and an hour late.

You could help, and you know what happens to such ideas. First comes a page for recipes, then a database for flour.

You have a sheet of your own from chapter @scoping. Take it out now. We carry out a second idea beside yours, Anneli's, so that you can see each step on a real thing. Hers looks like this:

```text {file=sheet.txt}
Idea: The oven tells Anneli when to do what.
For whom: Anneli, who bakes six loaves for the Sunday market.
Situation: Thursday evening, with the telephone in hand, before going to bed.
Question it answers: "The bread has to be ready on Sunday at eight. When do I feed the starter?"
Result: six times, and an alarm on the telephone for each of them.
Time: one weekend, 16 hours. After that Anneli uses it, or we stop.
Slice: one page with one field, the times below it, a file for the calendar.
Already there: a rented server, a calendar on the telephone that can ring.
Not now: other breads, amounts of flour, a login, a list of old plans, an app.
Success: for four Sundays, no step is late because of a wrong time.
  Today: at least one of the last four was.
```

The line that saves the weekend is "Already there". An alarm that rings at night, even when the telephone is locked, would be a project of its own. Every calendar can do it, and chapter @coding-with-ai has taken calendar files apart. Now we write one.

One assumption carries all of this: the telephone accepts such a file and rings. The test for it takes ten minutes. Write a file with two events by hand, send it to a real telephone, and wait for the ringing. If it stays silent, you have saved a weekend. We have not made this test, because we have no telephone, and no Anneli either. So our program stands on an assumption that nobody has checked. Yours should not, and the exercise begins with these ten minutes.

### Divide the hours before you begin

![Three rows for Friday, Saturday and Sunday with blocks as long as the planned hours. Friday: cut down, 2 hours. Saturday: rules and examples, 3 hours, and build, 4 hours. Sunday: check, 2 hours, deliver, 2 hours, show, 1 hour, and a reserve of 2 hours.](../images/schedule.svg)
*Figure: The plan for 16 hours. Building gets four of them. Whoever plans twelve for it delivers on Monday, or never. With a strong agent, it takes minutes, and the other blocks stay.*

The end of each block is fixed, and its content shrinks if necessary. If building takes longer than four hours, something goes to the list "Not now".

### How careful do you have to be?

Not every project needs what Aimee has. The chapter ["Assessing Risks"](https://github.com/rbe/security-book/blob/main/chapters/risks/content/risks.md) of the Security Book asks two questions about everything that can go wrong: how often, and how bad? Only then do you decide what to do about it:

| What can happen | How often | How bad | What we do |
|---|---|---|---|
| a time is wrong | hardly noticed in a test | six loaves, a morning at the market | the most careful tests of the weekend |
| the page is down on Thursday | rarely | the pencil comes out again | nothing at night, no watcher |
| a stranger opens the page | certainly | they see when bread gets baked | no login |
| somebody breaks into the server | rarely | bad, others are on it too | everything from chapter @cloud, without exception |

Aimee needs a login, copies and a plan for deleting. This program stores nothing, so there is nothing to copy, to steal or to delete. That was a decision, too: the list of old plans would have brought all of it into the house.

## Saturday morning: design

### Choose the language with reasons

It is easy to choose the language that you used last. So write down what this program has to do, and ask each candidate. For ours, that is calculating with a time zone, serving a page, and running on a server that nobody wants to look after:

| | Python | Go | Rust |
|---|---|---|---|
| Minus 14 hours, in the night in which the clocks change | trap: with a time zone, `-` moves the hands of the clock and ignores the change [1] | right, `Add` counts real time | right, with a package |
| Serving a page | the server in the standard library is not meant for production [2], so a package | in the standard library | with packages |
| What goes to the server | Python, packages, program | one file | one file |
| Packages to keep up to date | a few | none | several |

We took Go, because of the last two rows. A page that is used once a week gets no care, so there should be little that could need it. The first row alone would not have decided it. You can avoid the trap in Python by calculating in UTC, but you have to know it. This is what it looks like, with all steps of the bread, on that Sunday in March:

```python
berlin = ZoneInfo("Europe/Berlin")
ready = datetime(2027, 3, 28, 8, 0, tzinfo=berlin)
print(ready - timedelta(minutes=2015))
```

It prints `2027-03-26 22:25:00+01:00`, which is Friday, 22:25. The right answer is 21:25. That is Anneli's Sunday in March, in three lines.

Python would have been the better choice if the page read recipes from a table and drew curves. For Rust we found no reason here, since nothing has to be fast and no memory is short. And a page that calculates in the browser with JavaScript would need no server program at all. We have one already, and in this book you have learned to test in Go and not in the browser. A reason may be that simple, as long as you say it.

### Three parts, three sheets of rules

The program falls into three parts, and only one of them knows the web:

| File | Task | Knows about |
|---|---|---|
| `plan.go` | reads the steps, calculates the starts | time |
| `calendar.go` | turns the starts into a calendar file | the format |
| `page.go` | shows the form, the starts and the link | HTTP |

The steps stand in a file of their own, `bread.txt`. If Anneli wants a shorter night in the refrigerator, no program changes. The numbers are the minutes until the next step:

```text {file=bread.txt}
720 Feed the starter
300 Mix the dough
840 Shape the loaves, into the refrigerator
45 Heat the oven
50 Loaves into the oven
60 Take the loaves out, let them cool
```

Each part gets a file in `tasks/`, as in chapter @ai-agents: the names of the functions, the rules, an example. These are the rules for the calculation:

```text {file=tasks/plan.md}
4. The last step ends at `ready`. Every other step ends when the next one begins.
5. Minutes are real minutes, also in the night in which the clocks change.
6. The starts are given in the time zone of `ready`, in the order of the steps.
```

Rule 5 is the reason for the whole program, and it is one line. The page has nine rules. Two of them will matter in a moment: "The time in the address is meant in `zone`, whatever zone the server lives in", and "The program is one file. It needs no other file on the server."

### Ask Aimee first

You have learned something in the last months, and forgotten part of it. Since chapter @scoping, each chapter has asked you for a note about what surprised you. They are in Aimee now, and this is the moment for which you wrote them. Before the first line of code, search for the words that stand in your rules. We show it with six invented notes in the folder `notes`, such as a reader might have written:

```console {os="Linux, macOS"}
$ python3 aimee.py --notes ../bread/notes search container
2026-11-14-container-time.txt: Time in a container
Found: 1
$ cat ../bread/notes/2026-11-14-container-time.txt
Time in a container

A container knows no time zone and lives in UTC. A note at half past midnight
got the date of yesterday. Say the zone, and try it in the container, because
at my desk it always works.
```

An agent can ask the same through `aimee-mcp` from chapter @ai-agents. We tried that, and it got the same note. Invented notes prove only that the search works. Yours are worth more, because they name the places where *you* went wrong once. Remember the last sentence of this one, it will come back.

## Saturday: build with agents

The tests come first, and their results come from paper, not from the program. An ordinary Sunday is not enough. We wrote four cases, for three steps of 300, 45 and 60 minutes:

```go {file=plan_test.go}
		"an ordinary Sunday":  {"2027-03-07 08:00", "Sun 01:15, Sun 06:15, Sun 07:00"},
		"clocks go forward":   {"2027-03-28 08:00", "Sun 00:15, Sun 06:15, Sun 07:00"},
		"clocks go back":      {"2027-10-31 08:00", "Sun 02:15, Sun 06:15, Sun 07:00"},
		"across the new year": {"2028-01-01 05:00", "Fri 22:15, Sat 03:15, Sat 04:00"},
```

Then the calculation. It goes through the steps from the last to the first:

```go {file=plan.go}
func Plan(ready time.Time, steps []Step) []Event {
	events := make([]Event, len(steps))
	for i := len(steps) - 1; i >= 0; i-- {
		ready = ready.Add(-time.Duration(steps[i].Minutes) * time.Minute)
		events[i] = Event{ready, steps[i].Text}
	}
	return events
}
```

It is a pure function: no clock, no page, no file. The calendar is one as well. It gets the present time as a parameter, because the format wants a time stamp, and a function that looks at the clock itself cannot be tested. For each step, it writes these lines:

```go {file=calendar.go}
			"BEGIN:VEVENT",
			fmt.Sprintf("UID:%s-%d@bread.example.org", start, i+1),
			"DTSTAMP:"+now.UTC().Format(utc),
			"DTSTART:"+start,
			"SUMMARY:"+text,
			"BEGIN:VALARM",
			"ACTION:DISPLAY",
			"TRIGGER:PT0S",
			"DESCRIPTION:"+text,
			"END:VALARM",
			"END:VEVENT")
```

`start` is in UTC, with a `Z` at the end [3]. So the file does not have to explain any time zone, and the telephone turns it into local time. `PT0S` means: zero seconds after the start.

The page came last, with a form, a list and a link, all in seventeen lines of HTML. After each part, all tests were green, and there was a commit. This is the whole weekend in Git:

```console {os=all}
$ git log --oneline --reverse
1e26dc0 Say what the three parts have to do
ea34d16 Calculate the starts backwards
09b1f9b Write the plan as a calendar
0cb13b4 Show the plan on a page
27c474d Bring the time zones along
f5229bf Say when it is too late
cf78439 Take out /health, because nobody asks it
ac9b409 Deliver to a server
40d4236 Show the last words of the trial
```

Four commits to build it, five for checking and delivering. The program has a little over 200 lines, and the tests have as many again. Fetch it from the folder `one-weekend` of the [examples](https://github.com/rbe/software-development-examples), call the folder `bread`, and try it:

```console {os=all}
$ go test .
ok  	example.org/bread	0.006s
$ go run .
2026/12/29 12:42:40 Listening on http://127.0.0.1:8085
```

Open the address in the browser, and choose Sunday, 28 March 2027, 8:00. The first step must be on Friday at 21:25.

### Less than three minutes

Our figure gives four hours to building. How long does it really take? We gave a second agent the sheet, `bread.txt` and the three files in `tasks/`, and nothing else. It got the rules in their corrected form. (The model was `claude-sonnet-5-6` of Anthropic. This book was drafted with a Claude model too, so do not take it for a recommendation.) This is its log:

```console {os=all}
$ git log --reverse --format="%ad  %s" --date=format:%H:%M:%S
12:21:25  Start
12:23:01  Plan the starts of the bread from the ready time
12:23:02  Write the plan as a calendar file with alarms
12:24:00  Serve the page with the times and the calendar file
12:24:12  Add a Containerfile for an image from scratch
```

167 seconds from the first line to the last, for 297 lines of Go and 464 lines of tests. Then we ran *our* tests against its program. What do you expect? The plan and the calendar were green, the night in March included. Three tests of the page were red:

| What our test asked | Ours | The second agent's |
|---|---|---|
| How does a date look? | `Sunday, 14 March, 01:15` | `Sunday 14 March 2027, 01:15 CET` |
| It is Sunday, 7:59. Which day is "next Sunday, 8:00"? | today, in a minute | the Sunday a week later |
| What do you say to somebody who is late? | "The earliest is Monday, 1 March, 18:45" | the same time, in other words |

Neither of the two is wrong. Each red test points to a place that the rules leave open, and each program contains an answer to a question that nobody had asked. We found a fourth place by hand. In the night in March, there is no half past two. Ours takes bread for 2:30 and quietly calculates with 3:30. The second one says: "The clocks skip this time that night. Choose another time." That is better, and our tests had not noticed the difference, because we had not thought of it.

What does this mean for the 16 hours? The blue block shrinks to minutes. The others do not. Somebody must still know that a night has a missing hour, decide what "next Sunday" means, try the thing in its real place, and sit beside Anneli. Give the hours that you gain to these blocks, and not to more features.

## Sunday morning: check and deliver

On Saturday evening, everything was green. On Sunday, you look at it as if somebody else had written it, which is easy this time.

### The program that needed one more file

The image is to be as small as possible. So its second stage begins with nothing at all:

```text {file=Containerfile}
FROM scratch
COPY --from=build /bread /bread
USER 65532:65532
ENV BREAD_LISTEN=0.0.0.0:8085
ENTRYPOINT ["/bread"]
```

`scratch` is an empty image. It has no shell and no folder, only our file. "Try it in the container", said the note. What do you expect?

```text
2026/12/29 12:40:03 unknown time zone Europe/Berlin
```

The program stopped at once. Go itself does not know when the clocks change in Berlin. It reads that from files of the system, and an empty image has none. Our own rule said that the program needs no other file. Why was no test red?

The agent had known about this. In the *test* file, it had written this line, so that the tests would also run on Windows, where these files are missing:

```go
	_ "time/tzdata"
```

This package puts the list of time zones into the program [4]. It was in the tests and not in the program, so the tests brought along exactly what the program lacked. They could not have noticed on any computer. The repair moves the line to `main.go`:

```go {file=main.go}
	_ "time/tzdata" // the image has no list of time zones, and Windows has none either
```

And `deliver.sh` now starts each image once before it travels, and asks for the night in March. For the counter-check, we took the line out again and delivered. `go test` said `ok`, and then the trial stopped it:

```text
ok  	example.org/bread	0.005s
...
2026/12/29 12:52:32 unknown time zone Europe/Berlin
```

> **Remember:** A test runs in its own surroundings. Try the thing that you deliver, in the place where it will live, at least once.

### What was missing, and what was too much

Then came the review, with the list from chapter @coding-with-ai. It found the first two of these. The third had shown up while building:

- **A gap in the rules.** We asked on Tuesday at noon for bread on Tuesday at six in the evening. The page politely answered that the starter should be fed on Monday morning. All rules were kept, and none of them had thought of somebody who is late. The new rule: the page says so, and names the earliest time that is possible. Its test has two cases, one minute apart, and it was red before the code was written.
- **Something that nobody needs.** The page had an address `/health`, because Aimee has one. Who asks it? There is no watcher. We took it out. Our delivery looks at the real page, which says more anyway.
- **A test that was wrong.** It was red although the program was right: it looked for `08:00` in the link, and Go's templates write `08%3a00` there, which is the same address. The test now follows the link, as a visitor does.

Look at where these faults were: one in the program, two in the rules, one in the tests. And all came from the same head. So we let two strangers read the calendar file. `icalendar`, a library for Python, found six events with one alarm each, at the right times. `aimee-import` from chapter @coding-with-ai made six notes from it. Neither of them was written with our program in mind.

### Deliver it

You need a server, a name and Caddy in front, as in chapter @cloud, from any provider. There are two containers. This is ours:

```yaml {file=compose.yaml}
  bread: # no ports, no data
    <<: *fence
    image: localhost/bread:${BREAD_VERSION}
```

The script that follows delivers commits, so the folder must be a Git repository. If you copied ours, begin with `git init` and a first commit. Then make the folder on the server and copy two things:

```console {os="Linux, macOS"}
$ ssh server mkdir bread
$ scp -r compose.yaml front server:bread/
```

If Aimee runs on the same server, its Caddy already has the ports. Then leave out the service `front`, connect both to one network, and add three lines for the new name to Aimee's `Caddyfile`. We tried only the version with a Caddy of its own.

Does this program need a pipeline? One person changes it, a few times a year. A script that you start yourself has the same stations, and nothing to look after between two deliveries. After the trial of the image, it goes on like this:

```sh {file=deliver.sh}
printf 'BREAD_NAME=%s\nBREAD_VERSION=%s\n' "$BREAD_NAME" "$id" |
	ssh server "cd bread && cat > .env && podman compose up -d bread front"
# The proof comes from outside.
curl ${BREAD_CURL:-} --silent --show-error --retry 5 --retry-all-errors "https://$BREAD_NAME$question" | grep "$answer"
echo "$id is what visitors get"
```

`question` is the night in March, and `answer` is Friday, 21:25. If a later version ever forgets the time zone, this line finds nothing, and the script ends with an error. Here it is on the practice server (`README.md` says what to set for it):

```console {os="Linux, macOS"}
$ export BREAD_NAME=aimee.test
$ sh deliver.sh
ok  	example.org/bread	0.005s
...
<li><strong>Friday, 26 March, 21:25</strong><br>Feed the starter</li>
2cc114959c3b is what visitors get
```

Try the way back while nobody needs it. We delivered a second version, in which the loaves go into the oven "with steam", and then returned to the first one. With the number of an older commit, the script only switches:

```console {os="Linux, macOS"}
$ sh deliver.sh 2cc114959c3b
...
2cc114959c3b is what visitors get
```

It took two seconds. (The number is not in the list above, because we delivered from a copy with one more commit for the practice server.) The image has 12.4 MB, and nearly all of that is Go with its standard library.

> **Careful:** A small program on a server is still a program on a server. Put the updates of the system and of Caddy into your own calendar, or take the page off the net when it is no longer used.

## Sunday afternoon: show it to somebody

This section has no output. We have no Anneli, and an AI that plays a baker would tell us what we like to hear. You have a real person on your sheet, so from here on, you know more than this book.

Go there, if you can. Hand over the telephone with the page open, and say one sentence: "This tells you when to begin." Then be quiet, which is the hardest part of the weekend. Whatever you explain now, the page has not explained. Write down what happens:

| Look for | At Anneli's, for example |
|---|---|
| the first thing they touch | the button, or the big heading? |
| where they stop, and for how long | does "ready" mean out of the oven, or cool? |
| what they say while doing it, word for word | "And on Saturday I am not at home at half past two." |
| what they do afterwards | is the calendar file really in the calendar, and does it ring? |

The third line is invented, and you can expect something like it. It is a new wish, and it is a good one, because it comes from a life and not from a list. Write it down, thank them, and do not begin on Sunday evening. It goes to "Not now" with its condition. If it returns next week, it is the next iteration.

Ask at the end: "When will you use it next?" A day is a good answer. "It's really nice!" is a kind one. Then look at the date that you wrote on your sheet. For Anneli, that is after four Sundays. Until then, you repair what is broken, and add nothing.

If they do not use it, you have lost one weekend and learned what it was that they needed. If they do use it, ask yourself one more thing: what will they do if you stop? Anneli still has the pencil. It should stay in the drawer.

## What you decided yourself

Take a sheet and draw a line down the middle. On the left goes everything that an agent wrote, on the right what you decided. For the bread, the left side is much longer:

| Written by the agent | To be decided by you |
|---|---|
| about 200 lines of Go and HTML | that it is worth a weekend at all, and for whom |
| about 200 lines of tests | what counts as right, in the night in March too |
| rules, from the sheet | that nothing is stored, and that no login is needed |
| container, script, commits | when it is good enough for somebody else |

For our program, the heading of the right column is not true, and you should know it. No human stood at the right side while this program was being built. The agent decided both columns, from the plan for this chapter. It found four faults of its own, because it ran the image in an empty place, tried the page with odd times, and let foreign programs read its file. What it did not find, it could not tell us. The second agent answered three open questions in its own way, and said a word about only one of them. Perhaps nobody wants to be woken by the telephone at 5:25 to heat an oven that has a timer.

This is the kind of fault that no test finds, no compiler and no second AI. It takes somebody who has stood in that kitchen. So the right side does not get shorter when the agents get better. It is where you spend the hours that they save you.

If you built your idea with an agent, compare your right side with your memory of Saturday: did you *decide* each line, or did you nod? The language, for example. If you cannot give a reason for a line, look at it once more, now, while you still know what the program does.

## Your language of the year

Chapter @first-program promised that you would choose one yourself. You have written Python, Go and Rust, and visited Racket, Smalltalk and Haskell. Each guest brought one idea that you took home. So do not ask which language is popular. Ask which idea you do not have yet.

| If you want to know | Look at | Its idea |
|---|---|---|
| how a service goes on although parts of it crash | Elixir or Erlang | processes that watch other processes and start them again [5] |
| what goes on in memory, without Rust's rules | Zig | no hidden allocation, no hidden way through the program [6] |
| whether a program can be *proved* right | Lean | types so exact that a type can contain a proof [7] |
| how far you get without a single loop | Uiua | operations on whole lists at once [8] |

These four are suggestions. Your own candidate belongs in the table as soon as you can fill in the third column.

### One hour for each candidate

Choose two or three, and give each of them one hour, with the same small task. Take the heart of this chapter: from the six durations, calculate how many minutes before the end each step begins. In Python, that would be a loop with a sum. In Uiua, it is one line. If you have Rust, you have what you need to install it. Allow four minutes for that:

```console {os="Linux, macOS"}
$ cargo install uiua --locked --no-default-features --features binary
$ uiua eval "reverse \+ reverse [720 300 840 45 50 60]"
[2015 1295 995 155 110 60]
```

Read it from right to left: take the list, turn it around, add it up step by step (`\+`), and turn it around again. There is no loop, no counter and no name for anything. 2,015 minutes before the end, the starter gets fed. If you save this in a file and run it, Uiua replaces the word `reverse` with a sign of its own, `⇌`.

After the hour, answer three questions in writing. What was easy here that is laborious elsewhere? What did the language forbid me, or what did it lack? Would I like to come back tomorrow? Take the one that annoyed you in an *interesting* way. If it felt like Python with other brackets, it has little to teach you, however nice it is.

### A plan for the year

Pat Eyler, who reported on the group with the language of the year in chapter @first-program, had a plan of two parts: work through an introduction in January, then look for projects [9]. A year is longer than that, and good intentions are shorter. So here are four parts, each with an end that you can see. Two hours a week are enough:

| Months | What you do | It is done when |
|---|---|---|
| 1 to 3 | the official introduction, all exercises by hand, the AI only explains | you can write the search for a word in a folder of notes from an empty file |
| 4 to 6 | one weekend like this one, with a sheet | somebody else has used the program |
| 7 to 9 | read a program that others wrote, and repair or explain something small in it | your change or your question was answered |
| 10 to 12 | bring one idea home into a program in your old language | there is a commit, and half a page about the idea in your notes |

In the first quarter, let no agent write for you, because the goal is not the program. And allow yourself to stop: if after the first three months you cannot name the idea that you came for, change the language and keep the rhythm. Write the name of the language and the date of the first evening into your calendar today. You own a program that can make it ring.

## Exercise: your own weekend

There is one exercise left, and it takes 16 hours. You need the sheet from chapter @scoping.

**Part A: Friday (2 hours).** Begin with ten minutes on a real device. If your idea needs a telephone, a printer or somebody else's computer, make the smallest file or page that can prove the riskiest assumption, and try it there. For Anneli's idea, that is a calendar file with two events, on your own telephone: does it ring, also when it is locked? Only then read your sheet as if a stranger had written it. Draw your own figure with seven blocks. Fill in the table about risks, and strike out all protection for which you find no damage, and nothing else. Search your notes in Aimee for three words from the sheet, and read what you noted at the end of the chapters since @scoping.

**Part B: Saturday (7 hours).** Fill in the table of languages with the questions of *your* program, and write your reason in one sentence. Write the rules for each part, then tests with results from paper, then let the program be written. Make a commit for each accepted part. In the evening, stop.

**Part C: Sunday (7 hours).** Run the program in the place where it will live, before you review it. Deliver it, go back once, and deliver it again. If your idea needs no server, delivering means: it runs on the other person's computer, without you. Then show it, and be quiet.

**Part D: compare (30 minutes).** Put the first sheet beside the finished thing. Go through it line by line, and write down what became of it: kept, changed, dropped. For each change, write who caused it: the person, the program, or your own pleasure in building.

<details>
<summary>Hints for the solution</summary>

**It does not fit.** On Saturday at noon, look at the slice again. Something must work from one end to the other by then, however ugly. If it does not, drop a feature and not the check.

**The agent goes in circles.** Two rounds, then a smaller task or your own hands.

**Part D, for Anneli.** This is how our comparison looked:

| Line of the sheet | What became of it |
|---|---|
| For whom, situation, question | kept |
| Result | kept, and one more sentence on the page for somebody who is late. Caused by the program: we tried it |
| Slice | kept. In between, it had a `/health`, out of habit |
| Already there | the server, yes. That the calendar rings is still a claim |
| Not now | nothing came back |
| Success | open. It takes four Sundays and a person |

Two lines are open, and they are the ones about the person. We could not close them. You can.

</details>

### How to check your solution

- The ten minutes on the real device are done, and you know the result, before the first rule was written.
- A person who is not you has used it for the question on the sheet, without help. You have one sentence of theirs, word for word.
- You can go back to the version from before with one command, and you have done it.
- Counter-check: put a fault into the most important calculation, commit it, and try to deliver it. Something other than you must stop it.
- The comparison names at least one line that changed. If none did, look again, or ask the person.
- A date for the verdict stands in your calendar, with the number from the line "Success".

## Summary

- Fix the hours first. Building gets a quarter of them at most, and with a strong agent only minutes. Thinking, checking, delivering and showing keep theirs.
- Two agents with the same rules give different answers wherever the rules are silent. Tests from another head show you these places.
- Choose the language by the questions of this program, and write the reason down.
- What you leave out has a value that you can see: whoever stores nothing needs no copies and no plan for deleting.
- Tests can bring along what the program lacks. Try the finished thing where it will live.
- A program that others wrote is an independent check. A second look from the same head is a weak one.
- Whether it is of any use, only the person can say, and only after the date you agreed on.
- For the year: one language, chosen for an idea that you do not have yet, with an end for each quarter.

On Thursday evening, Anneli types in Sunday at eight. Friday, 22:25, says the page. The pencil goes back into the drawer, and the drawer stays half open.

### Review questions

1. All tests were green, and the image did not start. How could the tests miss that, although they used the same time zone?
2. Why does Anneli's page have no login, and what would have to change so that it needs one?
3. You ask the agent that wrote a program to review it. What is that good for, and what do you need besides it?
4. The person you built it for says "Great!" and asks for a second bread. What do you do on Sunday evening?
5. Why is "it is the most popular one" a poor reason for your language of the year?

<details>
<summary>Answers</summary>

1. The test file itself loaded the list of time zones into the test program. The delivered program did not have it. Only a run of the finished image could show the difference.
2. It stores nothing and shows nothing that would harm anybody. As soon as it keeps plans, names or other people's recipes, somebody could read, change or delete them.
3. It finds what contradicts the rules or common habits. It shares its assumptions with the author. You need checks that come from elsewhere: results from paper, foreign programs, the real place, and a person.
4. Nothing. Write the wish down with a condition, and wait for the date. "Great!" is no use of the program yet.
5. The year is there to teach you an idea that you do not have. A popular language may well be one that thinks like those you know.

</details>

### What comes next

This chapter had no new terms, and it was the last one. When an old term slips away, chapter @glossary explains it in one sentence and names the chapter that it comes from.

Aimee is yours now. Change it, take parts out, or let it rest and build something else. The dates in this book will age, the names of the models first. How you find out whether something is true does not depend on them: write down what you expect, run it, and look.

If you find a mistake in the book, tell us in its repository. Say what you expected and what happened.

## Sources {-}

1. Python documentation, "datetime: Basic date and time types", notes on the operations of `datetime`, <https://docs.python.org/3/library/datetime.html>, read in the source text at <https://github.com/python/cpython>
2. Python documentation, "http.server: HTTP servers", <https://docs.python.org/3/library/http.server.html>, read in the source text at <https://github.com/python/cpython>
3. Bernard Desruisseaux (editor): RFC 5545, "Internet Calendaring and Scheduling Core Object Specification (iCalendar)", September 2009, section 3.3.5, <https://www.rfc-editor.org/rfc/rfc5545>
4. Go, package `time/tzdata`, <https://pkg.go.dev/time/tzdata>, read in the source text at <https://github.com/golang/go>
5. Erlang/OTP documentation, "OTP Design Principles", section "Supervision Trees", <https://www.erlang.org/doc/system/design_principles.html>, read in the source text at <https://github.com/erlang/otp>
6. Zig, "Overview", <https://ziglang.org/learn/overview/>, read in the source text at <https://github.com/ziglang/www.ziglang.org>
7. David Thrane Christiansen: "Functional Programming in Lean", introduction, <https://lean-lang.org/functional_programming_in_lean/>
8. Uiua, README, <https://github.com/uiua-lang/uiua>
9. Pat Eyler: "New Year, New Language", Linux Journal, 2 January 2003, <https://www.linuxjournal.com/node/6536>

Anneli, the bread with its times, and the notes in the folder `notes` are invented. Both programs, their faults, times and outputs are real.
