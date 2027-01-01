# Writing software in a team: stable and maintainable programs

**Learning goal:** After this chapter you can organize work on a program so that several people change it without breaking it for each other, and say what makes a program stable and what keeps it maintainable.

**Prerequisites:** chapters @versions, @clean-code and @other-peoples-code. You need Python 3.13 or newer with pytest, and Git. Rust is needed only to try one example.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, pytest 9.0.2, Git 2.53.0 and Rust 1.93.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. The history of the program `rounds` is made by a script, and nobody has lived it. State: December 2026.

## Do not change! When one person knows

A kitchen in the north of the city cooks for people who cannot go out. Every noon, somebody loads the meals on a cargo bike, and a program called `rounds` works out the order of the stops and sends it to the driver. Four people wrote it on their evenings: Marit, Joon, Adaeze and Levin.

In June, Levin moves away. In July, a driver complains that the message comes too late when the first attempt fails. Adaeze opens the file and finds this:

```python
def pause(attempt):
    # Do not change!
    return 7 * attempt
```

Seven seconds, then fourteen, then twenty-one. Why seven? Adaeze makes it two. All tests are green, and on the next day no driver gets a message at all. Levin calls back in the evening: the service that sends the messages drops everything that comes within five seconds of the last one. "I found that out in April. It took me two nights."

Everything in this function is correct, and the name is good. The comment even warned. What Levin knew was in one head, and the head has moved to another city.

So far, the chapters of this part asked how to build a program well. This one asks how it survives the people who build it, and how those people get along with each other's changes. A team is smaller than you may think. You and yourself in half a year are two people, and the second one has forgotten everything. Add an AI, which starts every task without having been there, and you are three.

## Stable and maintainable: what the words mean

"Software engineering is programming integrated over time" is a saying at Google, and the authors of a book about the work there build their first chapter on it [1]. A script for one evening has to be right on that evening. `rounds` has to be right in three years, with another message service, on another computer, in the hands of people who do not know Levin.

Two words describe that, and they are often used as if they were one:

| | Stable | Maintainable |
|---|---|---|
| The question | does it keep doing what people rely on? | can we change it without fear? |
| Who notices | the driver, at noon | the team, on the evening of a change |
| Looks bad when | it stops, or yesterday's behavior is gone | a small wish takes three weeks |

A program is **stable** if those who use it can rely on it: it survives bad input, a broken network and a restart, and its behavior changes only when it was meant to. It is **maintainable** if a person who did not write it can understand it, change it and prove that the change is right, in a time that fits the size of the wish.

Neither lasts by itself. Meir Lehman studied how large programs grow, and in 1980 he wrote down what he had seen as laws. The first one says that a program that is used in the real world must be changed again and again, or it becomes less and less useful. The second one says that with these changes it gets more and more complex, unless somebody works against it [2]. Leaving `rounds` alone is therefore no way to keep it stable. The message service will change its rules whether you touch the program or not.

And the two need each other. A team that cannot change a program with confidence stops repairing it. A program that breaks every week leaves no evening for tidying up.

## The bus factor: who knows what?

How many people have to leave before a program is in serious trouble? This number is called the **bus factor** or truck factor, after the unfriendly picture of people being hit by one [3]. Leaving for another city is enough. For `pause`, it was one. For the small scripts on a server, it is often one as well. The chapter ["Scripts of Your Own That Give Nothing Away"](https://github.com/rbe/security-book/blob/main/chapters/own-scripts/content/own-scripts.md) of the Security Book opens a script that a former service provider has left behind. It has run every night for years, and it holds a password that every account on the server can read.

You do not have to guess. Git knows who has worked on which file. Copy the folder `teams` from the repository [software-development-examples](https://github.com/rbe/software-development-examples), go into it, and let `history.py` make the program of the kitchen with its history:

```console {os=all}
$ python3 history.py
rounds: 14 commits on main, and the branches meters and minutes
```

The heart of `knows.py` asks Git for the author and the files of each commit, and counts:

```python {file=knows.py}
def who_changed(folder):
    people = defaultdict(Counter)
    for line in git(folder, "log", "--no-merges", "--format=@%an", "--name-only").splitlines():
        if line.startswith("@"):
            author = line[1:]
        elif line:
            people[line][author] += 1
    return people
```

`%an` is the name of the author, and the `@` in front of it tells names and files apart. Predict which file has the problem, then look:

```console {os=all}
$ python3 knows.py rounds
rounds.py       Joon 2, Adaeze 1, Marit 1
send.py         Levin 4   <- one person only
stops.py        Adaeze 1, Marit 1
test_rounds.py  Joon 2, Marit 1, Adaeze 1
```

Something else about `send.py` is worth a look. It is the only file without a test, and two of its four messages say "Quick fix" and "Really fix it". The reason for the seven could have stood there.

The kitchen is in good company. In 2016, researchers estimated the number for 133 popular projects on GitHub. For 65 percent of them, it was one or two [4]. Not all of these projects were in danger. When asked, many developers answered that others could take over, because the code was open and could be understood. Knowledge that is written down counts too.

So a list like this is a reason to ask, and no judgment. It does not know who has *read* a file, and it is useless for comparing people: whoever makes many small commits looks busy. These things raise the number:

- **Write the reason where the next person stands.** `# The service drops a second message within 5 seconds.` is one line, and it would have saved a day of meals.
- **Make it a test.** A test called `test_first_pause_is_longer_than_five_seconds` turns red *before* the drivers wait.
- **Let the second person do it.** The next change in `send.py` belongs to somebody who has never touched it, with Levin beside them.
- **Try the absence.** For one week, whoever knows most answers no questions about it. Everything that then goes wrong is a list of what is missing in the README.

## Agreements: decide once, then let a machine check

Four people have four habits. One writes `find_stop`, one `get_stop` and one `stop_lookup`, and everyone who reads has to learn that all three do the same. None of the names is wrong. What costs time is that there are three.

A team therefore agrees on a few things. The agreements belong in the repository, on one page, where a newcomer finds them. Many projects call the file `CONTRIBUTING.md`. This is the one of the kitchen:

```text
Setup      python3 -m pytest must be green on a fresh copy. If it is not, that is the first repair.
Names      We say stop, round and order. Distances carry their unit in the name.
           A function that may return None is called maybe_...
Changes    One purpose for each branch, and it lives two days at most.
           A repair begins with a test that was red.
Review     Somebody else reads every change. An answer comes on the next day at the latest.
Messages   The first line says what changes, the text below says why.
Finished   Tests green, read by a second person, README still true, merged.
```

The last line looks like the least important one, and it prevents the most disputes. If "finished" means "it runs on my computer" to one and "the drivers have it" to another, both are right and annoyed. In Scrum, which you will meet [in a moment](#which-wish-comes-first), this line is called the *definition of done*.

How do you get people to keep to a page like that? Reminding each other is unpleasant, and in a review it uses up the attention that the hard questions need. So let a machine do it wherever it can. A formatter ends every discussion about spaces, a linter finds known patterns, and chapter @clean-code introduced both. For an agreement of your own, you sometimes need a tool of your own.

Take the prefix `maybe` from the chapters @files-and-errors and @types. Its weak point was that only people read names. Python can read its own programs: the module `ast` turns source code into a syntax tree, like the one that you built in chapter @query-language. The core of `agreed.py` looks at every function in that tree:

```python {file=agreed.py}
        returns = [node for node in ast.walk(function) if isinstance(node, ast.Return)]
        nothing = [node for node in returns if is_none(node)]
        may_miss = 0 < len(nothing) < len(returns)
        promises = function.name.startswith("maybe_")
```

If some of its `return` lines give nothing and others give something, the caller may go away empty-handed. If all of them give nothing, it is a function that only does something, and that is fine. Then the tree is compared with the name:

```python {file=agreed.py}
        if may_miss and not promises:
            yield nothing[0].lineno, f"{function.name} can return None, so call it maybe_{function.name}"
        if promises and not nothing:
            yield function.lineno, f"{function.name} never returns None, so drop the maybe_"
```

The second half matters as much as the first. It catches the name that has grown old, because the function has changed and the name has not.

```console {os=all}
$ cd rounds
$ python3 ../agreed.py rounds.py send.py stops.py
stops.py:20: find_stop can return None, so call it maybe_find_stop
```

The exit code is 1, so a script or a server that tests every change can stop there. The tool has gaps. A function that simply ends without a `return` also gives back `None`, and it does not notice that. Nor does it follow a function that hands on the `None` of another one. The type checker mypy from chapter @types sees both, if you write type hints. Where a ready tool does the job, take it. Twenty lines of your own are for the agreements that only your team has.

> **Remember:** What a machine can check, no person should have to say. What no machine can check belongs into the review: is this the right change, and will the next person understand it?

Keep the page short. An agreement that nobody can give a reason for is deleted, and whoever wants a new one brings the case in which it would have helped. A decision that is expensive to take back gets more than a line: the decision record from chapter @architecture, with its context and its drawbacks.

### Which wish comes first?

The agreements say how the four work. They do not say on what. The drivers want one thing, the kitchen another, and Joon has an idea. So far, the loudest wish won, and a test for `send.py` is never the loudest.

The first step is one place for all wishes. Most teams use the *issues* of the service that holds their repository: each wish or fault gets a number, a title and a discussion. A good entry says who needs something and what for, because then somebody may find a simpler way to it. This is number 12 of the kitchen:

```text
12  As a driver, I want the message soon, even if the first attempt fails,
    so that I do not stand at the ramp and wait.
    Done when: a test shows that the second attempt comes after more than
    5 seconds and less than 10.
```

An entry of this kind is a **user story**. The term comes from Extreme Programming, the method of Kent Beck [5]. In 2001, Ron Jeffries described the three parts of a story: a card, a conversation and a confirmation [6]. The card only reminds everybody to talk, and the confirmation is a test. The price: a wish that nobody talks about remains two lines, from which everybody understands something else.

Then somebody has to choose. Put the issues on a *board*, with the next one on top:

```text
Next                           In work (at most 2)              Done
12 message after a failed try  13 distances in meters (Marit)   10 find a stop by its name
15 more than one bike          14 minutes of a round (Joon)     11 test an empty round
```

Two methods for this have a name that you will hear in every job interview:

| | **Scrum** | **Kanban** |
|---|---|---|
| Where from | Ken Schwaber and Jeff Sutherland, first shown in 1995 [7] | a card that orders new parts in the factories of Toyota [8]. David J. Anderson set up something like it for a software team at Microsoft in 2004, and later gave it this name [9] |
| How | rounds of fixed length, a month at most. At the start, the team takes from an ordered list what it can finish. At the end, it shows the result and talks about its way of working | no rounds. A limit for each column of the board. Whoever finishes something pulls the next one |
| What it solves | plans that change every day, and a year in which nobody outside sees a result | much is begun and little gets done |
| What it costs | several meetings in each round, and a fault that cannot wait breaks the plan | nobody promises a date, and somebody has to say "not yet" when the column is full |

For a team this small, with one evening a week, the board and the limit are enough. Numbers 13 and 14 are open branches in `rounds`, and both places are taken. So Adaeze, who is free this evening, does not begin number 12. Adaeze reads what the other two have written and helps to finish it. That feels like waiting. But [the next section](#small-changes-merged-often) shows what two open branches do to each other, and three would not be better.

Working in short rounds is older than both names, and chapter @scoping uses it for a program of one person. Be careful with the names themselves. A team that holds all the meetings and shows nobody a result has the costs and not the use.

## Small changes, merged often

Since June, two branches have been open in `rounds`. Marit is tired of kilometers with a decimal point and has changed `distance` to meters, together with the test. Joon has written `times.py`, which says how long a round takes. Look at both, and test each one:

```console {os=all}
$ git switch meters
$ python3 -m pytest -q
4 passed in 0.01s
$ git switch minutes
$ python3 -m pytest -q
5 passed in 0.01s
```

Both are green. They touch different files, and both have been reviewed and praised. Now merge first one, then the other. Will there be a conflict?

```console {os=all}
$ git switch main
$ git merge minutes
$ git merge --no-edit meters
Merge made by the 'ort' strategy.
...
$ python3 -m pytest -q
...
FAILED test_times.py::test_minutes - AssertionError: assert 12010 == 22
1 failed, 4 passed in 0.02s
```

No conflict, and yet the round now takes 12,010 minutes, which is more than eight days. Joon calculates four minutes for each kilometer, and since the merge gets meters. Git compares lines, and no line was changed twice. This is a **semantic conflict**: two changes that fit together as text and contradict each other in their meaning [10]. You met the same slip on a larger scale if you have heard of the Mars Climate Orbiter, and chapter @operations tells that story.

![Two branches leave main. On the branch meters, the function distance changes its unit, and the tests are green. On the branch minutes, a new file relies on kilometers, and the tests are green. After the merge there is no conflict in Git, and the tests are red.](../images/semantic-conflict.svg)
*Figure: Each branch was tested against the main of the past. Only the last test, after the merge, has seen both changes.*

Nobody was careless here. Marit even looked for every use of `distance`, and found all of them. Joon's was not there yet. Three habits make such days rare:

1. **Test the result of the merge, and not only the branch.** Chapter @delivery builds a step that tests the result of the merge before it goes into `main`.
2. **Merge often.** What is on `main` after one day, everybody sees on the next. A branch of three weeks is three weeks of changes that nobody knows. The research program DORA found that teams deliver better which have at most three active branches and merge into `main` at least once a day [11].
3. **Cut the work so that it can be merged often.** Half a feature may go into `main` if nobody calls it yet, or if a switch keeps it off.

The third point is the hard one. A large task becomes a chain of steps, and after each step the program works. "Rebuild the sending" is no step. "Send through a function that we can replace in the test" is one, and it is useful even if the rest never comes.

This is a finding about teams that work together all day. Four volunteers with one evening a week will not merge daily. For them, the rule translates into: merge every evening on which you work, and start the evening with `git pull`.

Take the second merge back for now. `ORIG_HEAD` is where `main` stood before it:

```console {os=all}
$ git reset --hard ORIG_HEAD
```

## Change what others use

How should Marit have done it? The unit was a promise to everybody who calls `distance`, also to those whose code did not exist yet. Hyrum Wright, who works at Google, noticed that it goes further than promises: with enough users, somebody will depend on everything that can be observed about your system, whether you promised it or not. This is known as *Hyrum's law* [12].

You know the way out from chapter @networking, where a field got a new name: add the new, move everybody over, remove the old. It is called parallel change [13], and it works in the same way inside a program. The new function gets a new name, and this time the name carries the unit:

```python {file=expand/stops.py}
def distance_in_meters(a, b):
    # The bike follows the streets, so there is no shortcut.
    return abs(a.east - b.east) + abs(a.north - b.north)


@deprecated("use distance_in_meters")
def distance(a, b):
    # In kilometers.
    return distance_in_meters(a, b) / 1000
```

Something is **deprecated** if it still works, but should no longer be used and will be removed. The decorator `deprecated` from Python's module `warnings` says so to everybody who calls it [14]. Copy the file over the old one and test:

```console {os="Linux, macOS"}
$ cp ../expand/stops.py stops.py
$ python3 -m pytest -q
...
  /home/you/teams/rounds/rounds.py:11: DeprecationWarning: use distance_in_meters
    nearest = min(stops, key=lambda stop: distance(order[-1], stop))
...
  /home/you/teams/rounds/rounds.py:18: DeprecationWarning: use distance_in_meters
    return sum(distance(a, b) for a, b in zip(order, order[1:]))
...
5 passed, 17 warnings in 0.02s
```

**Windows:** In PowerShell, the first command is `copy ..\expand\stops.py stops.py`.

All green, Joon's new file included, and you get the list of the places that have to move, with their line numbers. They can move one after the other, in small changes, by whoever works there anyway. When the last one is done, this command proves it, because it turns each such warning into an error:

```console {os=all}
$ python3 -m pytest -q -W error::DeprecationWarning
```

Now it still ends with `5 failed`. On the day when it is green, delete `distance`. Outside of tests, Python mostly keeps such warnings to itself, so do not expect the users of your program to see them.

Rust has the same mark, and there the compiler reports it at every build:

```rust {file=deprecated.rs}
#[deprecated(note = "use distance_in_meters")]
fn distance(a: &Stop, b: &Stop) -> f64 {
    f64::from(distance_in_meters(a, b)) / 1000.0
}
```

```console {os=all}
$ rustc --edition 2024 deprecated.rs
warning: use of deprecated function `distance`: use distance_in_meters
...
```

In Go it is a convention: a paragraph in the comment of the function that begins with `Deprecated:`. The compiler ignores it, and tools such as Staticcheck and the documentation pages read it [15].

The price of all this is that both versions exist for a while, and somebody must remember to take the old one away. Write the date of the removal into the message. If all callers are in your own repository and nobody has an open branch, change them all at once, and spare yourself the detour.

## Code review in a team

Chapter @versions showed what to look for in a change. In a team, a review is also a conversation between people who want to work together next week.

What does it achieve? Alberto Bacchelli and Christian Bird asked developers at Microsoft what they expected from it, and then looked at 570 comments from real reviews. Finding faults was the first reason that people gave. In the comments, only 14 percent were about faults. The largest group, 29 percent, was about improving the code, and understanding the change came second [16]. In return, the reviews did something that nobody had put first: people learned what the others were doing. For `send.py`, a second reader in April would have asked "why seven?", and the answer would have been in two heads.

For the person who wrote the change:

- **Keep it small.** The reader's attention is the most expensive thing in the process.
- **Say why, and say where to look.** "I am not sure about the way back" saves the other one ten minutes of searching.
- **Read it yourself first**, in the view in which the others will see it.

For the person who reads it:

- **Answer soon.** Google's advice for its reviewers asks for an answer within one working day, and says that most complaints about reviews disappear when the answers get faster [17].
- **Ask about the code, and leave the person out.** "What happens here with an empty list?" can be answered. "You never think of empty lists" cannot.
- **Say how serious it is.** Mark what must change before the merge, and what is only an idea. Otherwise the author has to guess, and usually guesses the worse one.
- **Do not wait for perfect.** The same advice says that a change may go in when it clearly improves the state of the program, even if it could be better still [18].

| Hard to answer | Better |
|---|---|
| "This is ugly." | "I needed three attempts to follow the loop. Would a function of its own help?" |
| "Why didn't you use a map?" | "With a map, the search in line 12 would go away. Did you try it?" |
| "LGTM" after ten seconds on 900 lines | "I have read the first two files. Can we split off the rest?" |

`LGTM` stands for "looks good to me". It is a signature: from then on, two people are responsible for the change.

If a discussion goes back and forth three times, stop writing and talk. Afterwards, one of you puts the result into the pull request, because the next person to ask was not there.

## Ownership, pairs and new people

### Whose code is this? Code ownership

Who may change `send.py`? Martin Fowler describes three kinds of **code ownership** [19]:

| Kind | Who may change a part | What it costs |
|---|---|---|
| strong | only its owner | the others wait, or build detours around it |
| weak | everybody, but the owner is asked | the owner must have time to answer |
| collective | everybody | everybody must keep to the agreements, and somebody must still feel responsible |

Fowler prefers the collective kind and dislikes the strong one most. Services such as GitHub and GitLab support the weak one: a file `CODEOWNERS` lists who is asked for a review when a certain folder changes. Whichever you choose, avoid the fourth kind, in which everybody assumes that somebody else takes care of it. `send.py` had been of that kind since June.

### Two people, one keyboard: pair programming

**Pair programming** means that two people work on the same change at the same time. The *driver* types and thinks about the next lines. The *navigator* watches, thinks further ahead and asks questions, and they change places often. It is review while writing, and the knowledge is in two heads from the first line. Birgitta Böckeler and Nina Siessegger, who describe it in detail, also say that it is exhausting, and advise against more than six hours of it a day [20].

It is worth the two chairs when a part is risky, when nobody knows how to begin, or when one of the two is new. For a change of a label it is not.

### Quiet, and a door that closes

On a long night flight, one of two consultants said to the other that perhaps "the major problems of systems work are not so much technological as sociological". Out of that, Tom DeMarco and Tim Lister made the book "Peopleware" in 1987 [21]. A whole part of it is about the office, with chapters on the telephone and on doors that close. Whoever thinks about a program holds many things in their head at once, and a short question lets all of it fall down. So agree on hours without questions, write down what can wait, and do not count the messages answered. An AI that reports every two minutes interrupts just as well as a colleague.

### The first day of somebody new: onboarding

More people do not mean more work done, at least not at once. Fred Brooks led the development of an operating system at IBM in the 1960s, and drew from it the sentence that is now called *Brooks's law*: "Adding manpower to a late software project makes it later" [22]. The newcomers have to be taught by those who know the program, who are the same people that are already late. And if everybody has to agree with everybody, the number of conversations grows much faster than the team:

![Three groups of dots on circles, each dot joined with every other. 3 people have 3 lines, 5 people have 10 lines, 10 people have 45 lines.](../images/ways.svg)
*Figure: Each line is a pair of people who may misunderstand each other. For n people there are n times (n - 1) divided by 2.*

This is why large projects are divided into parts with narrow interfaces, and why chapter @design is also about people. Whoever can work behind an interface does not have to be in every conversation.

**Onboarding** is the way of a new person to the first change of their own. It is also the best test of maintainability that you can get, because it cannot be repeated with the same person. Give the newcomer three things: the README, a small task that is really needed, and one person who may be asked anything. Then watch where they get stuck, and do not explain it away. A step that is missing in the README is a fault in the README, and the newcomer repairs it. That is their first pull request.

## What makes a program stable

"It has been running for a year" is a good sign and no reason. Most of the reasons have had a chapter of their own, and this is where they meet:

| What threatens it | What protects it | Chapter |
|---|---|---|
| A value is missing, or has the wrong kind | types that say so, checks at the border | @types, @design |
| A step fails, such as writing a file | handle it by name or pass it on, never swallow it | @files-and-errors |
| The power goes in the middle of a change | replace files in one step, transactions | @files-and-errors, @databases |
| Two things happen at the same time | do not share, or lock | @concurrency |
| The other side does not answer | time limits, a second attempt that does no harm | @networking, @distributed-systems |
| Somebody sends nonsense on purpose | access control, limits, distrust | @secure-programs |
| A repair breaks something else | tests, and one for each fault that was found | @first-tests, @debugging |
| A library changes | fixed versions, updates on purpose | @other-peoples-code |
| An interface changes under its users | add, move over, then remove | @networking, this chapter |
| The new version is worse | a way back, and somebody who notices | @delivery, @operations |

Read the table once with a program of your own in mind, and write "yes", "no" or "does not concern us" behind each line. For `rounds`, two lines get a "no": nobody notices when the message service refuses, and there is no test for `send.py`. That is the order for the next two evenings.

Two rules hold for all lines. First, **fail loudly and early**. A program that stops with a clear sentence gets repaired. One that goes on with a wrong number is believed. If `text_for` meets a round without stops, a message to Marit is better than an empty one to the driver.

Second, **stay boring**. Each additional language, service and library is something that can break, and something that a new person must learn. Dan McKinley's advice to choose proven technology is known by the words "choose boring technology": a team can afford only a few adventures, so spend them where they make a difference for the users [23]. For the kitchen, that would be the message to the driver, and certainly not a new database.

## What keeps a program maintainable

Maintainability cannot be seen in the finished product, which is why it is the first thing to be saved on. But it can be measured roughly, with questions that have a number as an answer:

| Question | A good answer | If it is bad, look at |
|---|---|---|
| How long from a fresh copy to green tests? | minutes, with what the README says | the README, the build |
| How many files does a small wish touch? | one or two | coupling and cohesion in chapter @design |
| How long do the tests take? | shorter than your patience | kinds of tests in chapter @first-tests |
| How long is a change under way until the users have it? | days | the size of the changes, the reviews |
| How many people can change each part? | two at least | `knows.py`, pairs |
| Which part do you avoid? | none | that part first, with the method for legacy code from chapter @other-peoples-code |

The last question is the most honest one. Ask it aloud in the team, and everybody names the same file.

The answers get worse by themselves. Lehman's second law works on every evening on which somebody is in a hurry. What helps against it is dull and regular:

- **Leave each place a little better** when you are there anyway, in a commit of its own.
- **Delete.** Code that nobody calls still gets read, tested and translated into the next version of the language. Git keeps it for you.
- **Update in small steps.** Five libraries that are each a month behind are an evening. Five that are four years behind are a project.
- **Repair the reason too.** After the day without messages, the team did more than write 7 again. The comment got its reason, the pause got a test, and the README got a line about the message service.

And sometimes the right answer is to stop. A program that nobody uses does not need to be maintained. It needs somebody who switches it off and says so.

## An AI in the team

An AI writes changes faster than any of the four. What does it do to a team? DORA's report of 2025 calls it an amplifier: it makes a well-organized team better and shows the weaknesses of the others more clearly. In their survey, more use of AI came with more changes delivered, and also with more delivered changes that caused trouble [24]. That is an answer from a questionnaire, and it does not prove a cause. But it fits what you have seen in this chapter. Writing was never the narrow place. Understanding, checking and agreeing are.

For everything above, an AI is a new colleague on the first day, every day:

- **It was not there.** It does not know about the five seconds unless they are written down. If the reason is in the comment, the test and the README, it helps the AI as much as Adaeze.
- **It keeps to what is checked.** An agreement on a page is read, perhaps. One that turns a test red is kept. `agreed.py` stops an AI as well as a person.
- **It writes large changes.** A thousand lines in one go are as unreadable as from a human being. Ask for the chain of small steps, and merge each one.
- **It does not raise the bus factor.** If the AI wrote it, and a person said "looks good" without understanding it, then nobody knows it. The number is zero.

So hold on to one rule: whoever merges a change can explain it, and will answer when the driver calls. Chapter @ai-agents gives an AI tasks of its own. It builds on this rule.

## Exercise: hand it over

You need the folder `teams` with a fresh `rounds`: delete the old one and run `python3 history.py` again.

### Part A: raise the number (20 minutes)

You are Adaeze, on the evening after the call. Repair `send.py` so that the next person cannot fall into the same hole: the reason in a comment, a file `test_send.py` with a test, and a commit whose message says why. Then change the 7 to a 2, and look whether the test turns red.

### Part B: keep the agreement (15 minutes)

Rename `find_stop` as `agreed.py` asks for. Then write a function that breaks the agreement and that `agreed.py` does not notice.

### Part C: the change without a bad day (30 minutes)

Merge `minutes`, copy `expand/stops.py` over `stops.py`, and move all callers to meters, one commit for each file. Take care with `length`: it is used by others too. At the end, delete `distance`. The tests must be green after *every* commit.

### Part D: somebody else tries (30 minutes)

Give a program of your own to another person, with nothing but the address of the repository. Ask them to start it, to run the tests and to change one word that the user sees. Say nothing, and write down each place where they stop. If nobody is there, do it yourself on another computer or in an empty folder. Then run `knows.py` on a project that several people work on.

<details>
<summary>Hints for the solution</summary>

**Part A.** The test can be a single line: `assert pause(1) > 5`. A test that says `== 7` would be worse, because then the seven is the rule again and not the five seconds. A name such as `SILENCE = 5  # seconds in which the service drops a second message` is even better than a comment alone.

**Part B.** The gaps are named in the text. A function that ends without `return` when nothing is found is enough:

```python
def first_far_stop(stops):
    for stop in stops:
        if stop.east > 5000:
            return stop
```

**Part C.** `length` needs the same treatment as `distance`: first a `length_in_meters` beside it, then the callers, then the old one goes. In `times.py`, the line becomes `length_in_meters(order) * 4 / 1000`. `plan` only compares distances, so for it the unit does not matter.

**Part D.** Most people get stuck on something that you did years ago and forgot: a tool that has to be installed, a folder that must exist, a setting in your own shell.

</details>

### How to check your solution

- Part A: with `return 2 * attempt`, exactly your new test is red. `python3 ../knows.py .` no longer marks `send.py`, if you committed under your own name.
- Part B: `agreed.py` is silent and ends with 0 after the renaming, and stays silent about your new function, although calling it can give `None`.
- Part C: `python3 -m pytest -q -W error::DeprecationWarning` is green, and a search for `distance(` finds nothing any more. `test_minutes` still expects 22.
- Part D: you have a list, and the README has become longer or, better, the setup shorter.

## Summary

- Stable means that users can rely on a program. Maintainable means that a person who did not write it can change it and prove that the change is right. Both get lost without work.
- The bus factor counts how many people may leave. Comments with reasons, tests, reviews and pairs raise it.
- Agreements stand in the repository, on one page. Whatever a program can check is checked by a program.
- One ordered list says what comes next. Scrum works in rounds of fixed length, Kanban limits what is in work. Both pay off only if things get finished.
- Two green branches can be red together. Small changes that are merged often keep the surprise small.
- Whatever others use is changed in three steps: add the new, move everybody over, remove the old.
- A review spreads knowledge and improves code, more than it finds faults. It needs a quick answer and a friendly question.
- More people need more agreement. Interfaces and a good first day keep that within bounds.
- An AI amplifies what is there. Whoever merges a change has to be able to explain it.

`pause` still returns seven times the attempt. Above it now stands why, a test keeps watch, and Levin's telephone is quiet at noon.

### Review questions

1. A program has not been changed for three years and runs without a fault. Is it stable? Is it maintainable?
2. `knows.py` marks a file with "one person only". Give a case in which that is no problem.
3. Marit's and Joon's branches were both green. Why did Git not warn at the merge?
4. Why does `agreed.py` also complain about a `maybe_` that is not needed?
5. When may you change a function and all of its callers in a single step?
6. A project is late, and somebody offers three more programmers. What do you ask?
7. Five of six issues on a board are "in work", and none has been finished for three weeks. What would you change?
8. An AI has written a change, all tests are green, and nobody on the team understands it. What speaks against merging it?

<details>
<summary>Answers</summary>

1. It may be stable, as long as everything around it stays the same. Whether it is maintainable, you do not know until somebody tries. Lehman's first law says that it has probably become less useful.
2. The file is small, has a test and can be understood by anybody who reads it, or it is about to be deleted.
3. Git compares lines, and the two changed different ones. That a number has another unit is in the meaning, which Git does not read.
4. A name without `maybe_` is a promise only if the prefix is used exactly. A needless one leads to needless checks, and soon nobody believes the others either.
5. If you can reach all callers, that is, if they are in your repository and nobody has an open branch with new ones.
6. Who will teach them, and what will those people not get done meanwhile? Is there a part with a narrow interface that they can work on without asking about everything?
7. Set a limit, and finish before you begin. Ask at each of the five what is missing, and let two people do that one thing.
8. When it breaks, nobody can repair it, and nobody can say whether the tests ask the right thing. Its bus factor is zero from the first day.

</details>

### New terms

maintainability, stability, bus factor, user story, Scrum, Kanban, semantic conflict, deprecation, code ownership, pair programming, onboarding. Short explanations are in the glossary (chapter @glossary).

### What comes next

You can now build a program that lasts, and work on it with others. Before part III speeds things up with AI and the cloud, it is worth turning around once. Chapter @history shows how programming became what it is, which promises were made on the way, and what you can learn from them for the next one.

## Sources {-}

1. Titus Winters, Tom Manshreck, Hyrum Wright (editors): "Software Engineering at Google", O'Reilly 2020, chapter 1, "What Is Software Engineering?", <https://abseil.io/resources/swe-book/html/ch01.html>
2. Meir M. Lehman: "Programs, Life Cycles, and Laws of Software Evolution", Proceedings of the IEEE 68, September 1980, pages 1060 to 1076, <https://gwern.net/doc/cs/1980-lehman.pdf>
3. Brian Fitzpatrick: "How to Work Well on Teams", chapter 2 of the book in [1], <https://abseil.io/resources/swe-book/html/ch02.html>
4. Guilherme Avelino, Leonardo Passos, Andre Hora, Marco Tulio Valente: "A Novel Approach for Estimating Truck Factors", 22 April 2016, <https://arxiv.org/abs/1604.06766>
5. Martin Fowler: "UserStory", 22 April 2013, <https://www.martinfowler.com/bliki/UserStory.html>
6. Ron Jeffries: "Essential XP: Card, Conversation, Confirmation", 30 August 2001, <https://ronjeffries.com/xprog/articles/expcardconversationconfirmation>
7. Ken Schwaber, Jeff Sutherland: "The Scrum Guide", November 2020, <https://scrumguides.org/scrum-guide>
8. Toyota UK Magazine: "Kanban - Toyota Production System guide", <https://mag.toyota.co.uk/kanban-toyota-production-system/>
9. David J. Anderson: "A Brief History of Kanban for Knowledge Work", 21 July 2014, <https://djaa.com/?p=9477>
10. Martin Fowler: "Semantic Conflict", 4 August 2011, <https://martinfowler.com/bliki/SemanticConflict.html>
11. DORA: "Trunk-based development", <https://dora.dev/capabilities/trunk-based-development/>
12. "Hyrum's Law", <https://www.hyrumslaw.com/>
13. Danilo Sato: "Parallel Change", 13 May 2014, <https://martinfowler.com/bliki/ParallelChange.html>
14. Python documentation, "warnings: Warning control", <https://docs.python.org/3/library/warnings.html>
15. Go Wiki, "Deprecated", <https://go.dev/wiki/Deprecated>
16. Alberto Bacchelli, Christian Bird: "Expectations, Outcomes, and Challenges of Modern Code Review", ICSE 2013, <https://2013.icse-conferences.org/content/expectations-outcomes-and-challenges-modern-code-review.html>
17. Google Engineering Practices, "Speed of Code Reviews", <https://google.github.io/eng-practices/review/reviewer/speed.html>
18. Google Engineering Practices, "The Standard of Code Review", <https://google.github.io/eng-practices/review/reviewer/standard.html>
19. Martin Fowler: "Code Ownership", 12 May 2006, <https://martinfowler.com/bliki/CodeOwnership.html>
20. Birgitta Böckeler, Nina Siessegger: "On Pair Programming", 15 January 2020, <https://martinfowler.com/articles/on-pair-programming.html>
21. Tom DeMarco, Tim Lister: "Peopleware: Productive Projects and Teams", first edition 1987, preface and contents of the third edition of 2013, <https://ptgmedia.pearsoncmg.com/images/9780321934116/samplepages/0321934113.pdf>
22. Frederick P. Brooks: "The Mythical Man-Month: Essays on Software Engineering", Addison-Wesley 1975, chapter 2, <https://courses.cs.duke.edu/compsci408/fall16/readings/mythical_man_month.pdf>
23. Dan McKinley: "Choose Boring Technology", 30 March 2015, <https://mcfunley.com/choose-boring-technology>
24. DORA: "State of AI-assisted Software Development", 2025, <https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf>

The kitchen, its program and its history, Marit, Joon, Adaeze and Levin are invented.
