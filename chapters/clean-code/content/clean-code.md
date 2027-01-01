# Clean Code: readable for the next person

**Learning goal:** After this chapter you can make a messy program readable in small steps without changing what it does, and say for each rule when to break it.

**Prerequisites:** chapters @styles and @first-tests, chapter @versions, and your folder `aimee` with its tests and the folder `collection` in it. Go and Rust are needed only for [one section](#the-same-in-go-and-rust).

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, pytest 9.0.2, black 26.3.1, flake8 7.3.0, Go 1.26.8 and Rust 1.93.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. The request to an AI was not sent to one. The second edition of "Clean Code" we know from its table of contents and from the discussion that is printed in its appendix, not from the whole book. State: December 2026.

## Who wrote this? What makes code readable

You want to add one small thing to the search. You open `ranking.py`, and this is what you see:

```python {file=ranking_messy.py}
def rank(n, ix, w, flag=True):
    # get the names
    l = lookup(ix, w)
    if len(l) > 0:
        res = []
        for x in l:
            # split the text
            t = split(n[x])
            s = 0
            for y in w:
                c = 0
                for z in t:
                    if z == y:
                        c = c + 1
                s = s + c / len(t) * log(len(n) / len(ix[y]))
            res.append((-s, x, n[x].strip().split("\n")[0]))
```

Who writes something like that? You ask Git, which knows the author of every line. It was you, on a Tuesday in June, at 23:48. The message says "quick fix, tidy up later".

This is an invented Tuesday, but the file is real enough. It does exactly what your search from chapter @first-tests does, only written the way a tired person writes, or an AI in a hurry. We will work on it for the whole chapter.

Your own `aimee.py` has learned the query language since then, and it needs a function `order` that this file does not have. So practice on the state from the end of part I. Copy the folder `versions` from the repository [software-development-examples](https://github.com/rbe/software-development-examples) beside your `aimee`, and add `ranking_messy.py` and `compare.py` from the folder `clean-code` and your folder `collection`. Run `git init` in it and commit everything. Then keep a copy of the good file, and let the mess take its place:

```console {os=all}
$ cp ranking.py ranking_mine.py
$ cp ranking_messy.py ranking.py
$ python3 -m pytest -q
35 passed, 3 xfailed in 0.24s
```

All green. The three expected failures are the old ones, and the test that came with chapter @versions gives you one more dot than us. Tests ask whether a program is right, not whether anybody can still understand it.

What makes code **readable** is that a person who does not know it finds out quickly and correctly what it does, and where to change it. That person is rarely the one who has just written it. More often it is you in half a year, when you have forgotten everything except the feeling that it was easy. And code from an AI arrives without anybody having understood it on the way: you are the only human being who will ever judge it.

### What "human readable code" means

You will also hear the term *human readable code*, and it is used in two senses. In the weak sense, something is human readable if you can open it in an editor and see words: source code, a JSON file, a letter in Markdown. Machine code, a photo or a database file is not. In this sense, the mess above is human readable, every line of it.

The strong sense is the one of this chapter: written *for* a human being. The preface of a famous textbook by Harold Abelson and Gerald Jay Sussman with Julie Sussman, from 1985, puts it like this: "programs must be written for people to read, and only incidentally for machines to execute" [1]. Martin Fowler said it more rudely in a column in 1998: "Any damn fool can write code that a computer can understand, the trick is to write code that humans can understand" [2].

The computer gives you no help with that. The names `n`, `ix` and `w` are as good to it as any others, and the 35 dots just proved it. So a green test is no answer to the question whether code is human readable. Only a human being can give one. The cheapest check takes two minutes: show a function to somebody who has never seen it, and ask them to tell you what it does. Do not explain anything. Where they hesitate, there is something to repair. If nobody is there, wait until next week and be that person yourself.

**Clean Code** is the best-known name for this goal. It is the title of a book by Robert C. Martin, whom many call "Uncle Bob". He wanted to break the habit of very large functions, as he later said, which were common in the early days of the web [3]. The first edition came in 2008, the second, a complete rewrite, in the autumn of 2025 [4]. Its rules have also met with strong contradiction, which gets [its own section](#the-other-side-ousterhouts-objections).

## Names that say it

Cover the right column of this table, and say what each name stands for:

| Name in the mess | What it holds |
|---|---|
| `n` | the notes, a map from file name to text |
| `ix` | the index |
| `x` | in `rank` a file name, in `correct` a word |
| `s` | the score of one note |
| `m` | the messages for the user |

You can find out all of it by reading the whole function. A **meaningful name** says it at the place where you stand: what is in there, in the words that the rest of the program uses. With such names, the same lines read like this:

```python {file=steps/step1_names.py}
        for name in names:
            # split the text
            found = split(notes[name])
            score = 0
            for word in words:
                count = 0
                for other in found:
                    if other == word:
                        count = count + 1
                rarity = log(len(notes) / len(index[word]))
                score = score + count / len(found) * rarity
```

Nothing has changed except the names, and one intermediate result that got a name of its own, `rarity`. The formula that you met as TF-IDF is suddenly visible: how much of the text is this word, times how rare it is.

A few questions help to find a name:

- **What would I call it in a conversation?** Nobody says "the res2".
- **Is there a word for it already?** Aimee says "hits" everywhere. A second word, such as `results`, makes the reader look for a difference that does not exist.
- **Does it promise too much or too little?** A function `find_note` that also creates one is a trap.

When is a short name right? When its life is short. In `row[j]`, the `j` lives for two lines, and everybody knows it from mathematics. As a rule of thumb, the further away a name is used, the more it has to say by itself.

### One of the two hard things

> "There are only two hard things in Computer Science: cache invalidation and naming things."

This is a saying of Phil Karlton, who worked at Netscape, the maker of one of the first popular browsers. Nobody knows exactly when it was first said. Martin Fowler has collected its versions. The oldest one that anybody found on the internet is from 2005, in the blog of Tim Bray, who had heard it around 1996 [5]. Somebody else remembers it from about 1970 [6].

Why should naming be hard? Typing `count` is easy. But you can only name what you have understood, and a good name also says where the thing ends. If you find none for a function, it often has no single task. Then the search for a name has found a fault in the design, and you should change the function and not look for a cleverer word.

And a name gets old. It was right on the day when you chose it, then the function learned something new, and nobody touched the name. Like a comment, it is a copy of what you knew then. With that, we are close to the other hard thing: a *cache* also keeps copies, and somebody has to notice when they are no longer true. Chapter @distributed-systems shows it, and there the two hard things meet.

The saying has a well-known extension by Leon Bambrick: "There are 2 hard problems in computer science: cache invalidation, naming things, and off-by-1 errors" [5]. Count them. You know the third one from chapter @building-blocks.

## Functions with one task

Now look at `correct`, which repairs a misspelled word of the search. This piece lies in the middle of it:

```python {file=ranking_messy.py}
            for k in ix:
                if len(k) - len(x) <= 1 and len(x) - len(k) <= 1:
                    d = list(range(len(k) + 1))
                    for i in range(len(x)):
                        d2 = [i + 1]
                        for j in range(len(k)):
                            if x[i] == k[j]:
                                d2.append(min(d[j], d[j + 1] + 1, d2[j] + 1))
                            else:
                                d2.append(min(d[j] + 1, d[j + 1] + 1, d2[j] + 1))
                        d = d2
                    if d[len(k)] == 1:
                        c.append(k)
```

It is the edit distance from chapter @algorithms, wrapped in a search for similar words, wrapped in a loop over the words of the user. To understand one of the three, you have to keep the other two in your head.

Give each task a function of its own, and `correct` shrinks to what it is about:

```python {file=ranking.py}
    for word in words:
        if word not in index:
            close = similar(word, list(index))
            if len(close) == 1:
                messages.append(f'No note has "{word}". Searching for "{close[0]}".')
                word = close[0]
            elif len(close) > 1:
                several = ", ".join(close)
                messages.append(f'No note has "{word}". Similar words: {several}')
        corrected.append(word)
```

`similar` in turn calls `distance`. You can read `correct` without knowing how a distance is calculated, because the name `similar` tells you enough to go on.

This is the core of Martin's advice on functions: they should be small, and each should do *one thing*. His test is a question. Can you take a piece out and give it a meaningful name, so that the piece does less than the whole? Then the function did more than one thing [3].

Other signs are a description that needs the word "and", a parameter such as `flag` that switches between two behaviors, and a function that calculates something and also prints it.

One more habit makes `rank` easier. The mess wraps everything in `if len(l) > 0:` and has the answer for the empty case at the very end, twenty lines later. Say it at the beginning and be done with it:

```python {file=ranking.py}
    names = lookup(index, words)
    # Without a hit, a word may be missing from the index and have no rarity.
    if len(names) == 0:
        return []
```

Such an early `return` is called a *guard*. After it, the reader has one case less to remember.

How small is small enough? On that, the experts disagree, as you will see.

## Comments that say why

Judge the comments of the messy file before you read on:

| Comment | What it stands above |
|---|---|
| `# get the names` | `l = lookup(ix, w)` |
| `# split the text` | `t = split(n[x])` |
| `# newest first` | `res.sort()` |
| `# old version, maybe we need it again` | a line of code that is itself switched off with a `#` |
| `# tell the user` | `m.append(...)` |

Most of them repeat the line below. They teach the reader to skip comments, and one day an important one will be skipped too.

The third one is worse. The list is sorted by score, and the best hit comes first. Perhaps it was sorted by date once. Somebody changed the line and left the comment, and nobody noticed, because no test reads comments.

Now one that earns its place:

```python {file=ranking.py}
def best_first(hit: Hit) -> tuple[float, str]:
    # Equal scores: by name. The names come from a set,
    # and its order can change with every start.
    return (-hit.score, hit.source)
```

*That* the name is part of the order, the code says. *Why* it must be there, no name could tell you. Without the comment, somebody will take it for superfluous. We will do so ourselves in a moment.

A comment is worth writing when it holds something the code cannot say: a reason, a warning, a source, a unit, or why the obvious way does not work. Before you write one that explains *what* a line does, try to find a better name.

## DRY, KISS, YAGNI

Behind each of these three abbreviations is a useful idea that is easy to misuse.

### DRY: don't repeat yourself

The mess fetches the title of a note with `n[x].strip().split("\n")[0]`. In `notes.py`, the function `title_of` does the same. If titles ever change, somebody has to change two places, and will know of one.

The **DRY principle** comes from Dave Thomas and Andy Hunt, whose advice about a new language every year you know from chapter @first-program. It says that every piece of knowledge has one place in the system that decides it. Thomas complained later that most people take it to mean that you should not duplicate code: "That's not its intention" [7]. The difference matters:

```python
file_name = title[:60]
line_on_screen = title[:60]
```

Is this a repetition? The first 60 keeps file names short, the second fits the title into the window. These are two decisions that happen to have the same number today. If you join them in one function `shorten_title`, the next change of the window will rename files.

So ask: *if one of them changes, must the other change too?* If yes, join them. If no, leave them alone.

### KISS: keep it simple, stupid

The **KISS principle** comes from engineering, not from programming. Kelly Johnson designed aircraft at Lockheed, and his successor Ben Rich reports "Keep it simple, stupid" as the constant reminder of their department [8]. Of two solutions that do the job, take the one with fewer things to understand.

In the mess, a loop with a counter finds out how often a word occurs. Python has `found.count(word)`. But simple does not mean short. You could squeeze `similar` and `distance` into one long line, and nobody would thank you. Simple is what the next reader understands without a pencil.

### YAGNI: you aren't gonna need it

Who calls `rank` with `flag=False`? You can search the whole folder: nobody. Somebody thought that it might be needed one day, and since then everyone who reads the function reads that case as well.

The **YAGNI principle** says: do not build something now because you presume that you will need it later. The phrase goes back to Kent Beck, who gave this answer to a colleague's list of future features, one after the other [9]. An AI is generous with such extras. Each parameter and each setting that nobody asked for has to be read, tested and kept alive.

Martin Fowler, who tells the story, adds the limit: YAGNI does not apply to work that makes the software easier to change [9]. Tests and good names are not presumed features.

And the line that is switched off "because we may need it again"? Delete it. Git has it. People who run firewalls have to be more careful. The chapter ["Running pf"](https://github.com/rbe/security-book/blob/main/chapters/running-pf/content/running-pf.md) of the Security Book gives tidying up a date twice a year, and an unused rule is first switched off with a `#` and the date, and deleted after four quiet weeks. A firewall rule can be needed by somebody you do not know. In your own program, the tests answer at once.

## Code smells and technical debt

You have now seen several places where something seems off. Kent Beck found the word for them, when he helped Fowler with a book: a **code smell** is something on the surface that usually points to a deeper problem [10]. Usually, not always. If the kitchen smells, you go and look, and sometimes it is just the cheese.

| Smell | In the mess | What often helps |
|---|---|---|
| names that say nothing | `n`, `x`, `res2` | rename |
| long function, deep nesting | `correct`, seven levels deep | take a task out |
| the same knowledge twice | the title | call the one place that knows it |
| a switch as a parameter | `flag` | two functions, or delete it |
| dead code | the old version | delete it |
| a comment that contradicts the code | `# newest first` | correct or delete it |

Why is that a problem, if everything works? Because the next change takes longer. Ward Cunningham, who was building a program for managing investments, found a comparison for it in 1992: "Shipping first time code is like going into debt" [11]. A little debt speeds things up, as long as you pay it back soon. If you do not, every change costs interest.

**Technical debt** is this gap between the code as it is and the code as it should be for easy changes. The interest is the extra time you need because of it. Fowler draws a useful conclusion from the picture: you pay interest only where you work [12]. An ugly function that is correct and that nobody has touched for three years costs nothing. Leave it in peace. The ugly function you open every week is the expensive one.

When do you pay back? Hardly ever in a big cleaning week, because that week never comes. Martin recommends the **boy scout rule**, after the scouts who leave a campground cleaner than they found it: with every change, make one small thing better [13]. One name, one dead line.

> **Careful:** Clean up and change the behavior in separate steps, and commit them separately. In a mixed change, nobody can see which of forty lines was meant to alter something.

## Refactoring in small steps

**Refactoring** means changing the inner structure of a program so that it is easier to understand and to change, without changing what it does as seen from outside. Martin Fowler wrote the book of the same name in the late 1990s [14]. If the behavior changes, it may be a good idea, but it is no refactoring.

### A stronger check

"Without changing what it does" is a claim, so it needs a proof. The tests are the first one, but they ask only about some thirty searches. When you refactor, there is a second source of right answers: the old program. The question is no longer "is this right?" but "is it the same as before?" The rule that an expected value never comes from the program does not apply here, because sameness is what we claim.

That is what `compare.py` does. It collects thousands of searches from the collection, every word, every pair of words from the same note, and every word with its second letter missing, and gives them to both versions:

```python {file=compare.py}
def answer(module, words):
    corrected, messages = module.correct(index, list(words))
    hits = module.rank(notes, index, corrected)
    return messages, [(hit.source, hit.excerpt, round(hit.score, 12)) for hit in hits]


different = [words for words in sorted(searches) if answer(old, words) != answer(new, words)]
```

`round` is there because adding in another order may change the last digit of a floating-point number. The name of the older version stands behind the command:

```console {os=all}
$ python3 compare.py ranking_messy
5150 searches, 0 different
```

No surprise, since the two files are still the same.

### The steps

Now repeat this: one small change, tests, comparison, commit. If something is red, do not search for long. Go back to the last commit and take a smaller step.

| Step | What changes | Lines |
|---|---|---|
| 0 | the mess | 68 |
| 1 | names in `rank` and `correct` | 70 |
| 2 | delete `flag`, the dead line and the empty comments, use `title_of` | 62 |
| 3 | take `distance` and `similar` out of `correct`, with type hints | 73 |
| 4 | in `rank`: the guard, `score`, `best_first`, sorting with a key | 77 |

Do them yourself in your `ranking.py`, in this order. The states after steps 1 to 3 are in the folder `steps` of the repository, in case you get lost. After every step:

```console {os=all}
$ python3 -m pytest -q
35 passed, 3 xfailed in 0.21s
$ python3 compare.py ranking_messy
5150 searches, 0 different
```

The order has a reason. Renaming and deleting come first, because they are almost free of risk and let you see where to cut. The file did not get shorter: the new lines are mostly signatures and explanations.

### The step that goes wrong

This is the end of `rank` after step 4:

```python {file=ranking.py}
    rarity = {word: log(len(notes) / len(index[word])) for word in words}
    hits = [Hit(name, score(notes[name], words, rarity), title_of(notes[name])) for name in names]
    return sorted(hits, key=best_first)
```

`best_first` returns the negative score and the name. We only want the best score first, so the name looks superfluous. KISS! Shorten it, and predict what the two checks will say:

```python
def best_first(hit: Hit) -> float:
    return -hit.score
```

```console {os=all}
$ python3 -m pytest -q
35 passed, 3 xfailed in 0.20s
$ python3 compare.py ranking_messy
Different: at
Different: at in
Different: at is
5150 searches, 20 different
```

The tests are green, and the behavior has changed. Run the comparison again, and the number is another one: 28 the next time, then 35. When two notes have the same score, their order now depends on the order in a set, and Python mixes that anew at every start. A user would see hits change places, and you could never reproduce it.

Put the name back, and the comment with it. Then follow the rule from chapter @first-tests, that every fault found gets a test. Eight notes with the same text are enough:

```python {file=test_ranking.py}
def test_equal_scores_are_ordered_by_name():
    notes = {f"{letter}.txt": "The same text." for letter in "hcfaebgd"}
    hits = rank(notes, build(notes), ["same"])
    assert [hit.source for hit in hits] == sorted(notes)
```

It is green now. For the counter-check, shorten `best_first` once more and see it turn red.

> **Remember:** Green tests tell you that nothing broke which somebody thought of. After a refactoring, also compare with the old version, on as many inputs as you can.

## The other side: Ousterhout's objections

Let us go on with "small functions, each with one task", further than we did. This is the same search again, and it also gives the same 5150 answers:

```python {file=ranking_chopped.py}
def make_hit(name, notes, index, words):
    return Hit(name, score_note(name, notes, index, words), title_of(notes[name]))


def score_note(name, notes, index, words):
    return add_scores(split(notes[name]), notes, index, words)


def add_scores(found, notes, index, words):
    return sum([score_word(word, found, notes, index) for word in words])


def score_word(word, found, notes, index):
    return share_of(word, found) * rarity_of(word, notes, index)
```

There are seven more. Every function is tiny, every name is honest, and to find out how a score comes about, you jump through six of them. Nearly the same four parameters are passed along the whole way, like a bucket at a fire.

John Ousterhout, who teaches software design at Stanford and wrote "A Philosophy of Software Design", objects to this in principle. His measure is how much a person has to know in order to work on a piece of code. A good function takes work off you: it does a lot, and you need to know little to use it. He calls that **deep**. A *shallow* function does so little that you could as well have read its content [3].

![Two functions. distance has a narrow bar on top, two words in and a number out, and a tall body: a table of rows, three kinds of change, the cheapest way. score_word has a wide bar with four parameters and the condition that a hit exists, and a flat body with one multiplication.](../images/deep-and-shallow.svg)
*Figure: Yellow is what you must know, blue is what you get for it. Taking `distance` out was a good trade. Taking `score_word` out was not.*

Worse, pieces that belong together are now apart. Ousterhout calls functions *entangled* when you cannot understand one without reading the other. In the chopped version, `rarity_of` breaks with an error if the word is in no note. It is safe only because `rank`, six jumps away, asks first whether there are any hits. In a version with a single long function, `ranking_deep.py`, the reason stands right where you need it:

```python {file=ranking_deep.py}
    # Without a hit, a word may be missing from the index and have no rarity.
    if len(names) == 0:
        return []

    # A word that is in every note gets 0, a word in a single note the most.
    rarity = {word: log(len(notes) / len(index[word])) for word in words}
```

His second objection concerns comments. Martin treats every comment as possible misinformation, and would rather put the information into a name. Ousterhout replies that code cannot say everything: not what a caller may rely on, and not why. In his experience, missing comments cost far more time than wrong ones [3].

### What the two said to each other

From September 2024 to February 2025, the two discussed this, partly online and partly in person, and published the text [3]. Both rewrote the same program, a generator of prime numbers from the first edition of "Clean Code".

| Question | Martin | Ousterhout |
|---|---|---|
| How far to divide? | "if I must err, I'd rather err on the side of decomposition" | stop when a piece no longer hides anything |
| Comments inside a team | rarely, good names are mostly enough | needed for every interface |
| Can you trust a comment? | only after checking it against the code | mostly yes, and it saves the reading |

Both agree that dividing can be overdone, and that the first edition said little about how to notice. Martin writes that he has been "more balanced" in the second edition [3], and its appendix prints the discussion in full under the title "The Clean Code Debate" [4].

Then something happened that neither of them had planned. Martin came back to his own program after 18 years and could not follow it. Then he read Ousterhout's version and could not follow that one either. He called it much better than his own, and yet: "my names didn't help me 18 years later", and "your comments didn't help me" [3]. Both had written for a reader who already understood the algorithm.

So what should you do? Our own advice, not theirs:

| Rule | Break it when |
|---|---|
| long, meaningful names | the name lives for three lines, or mathematics has one |
| small functions | the piece makes sense only together with its caller |
| few comments | there is a reason, a warning or a promise that no name can hold |
| do not repeat yourself | two things look alike and change for different reasons |
| keep it simple | the simple way is wrong at the edges. Then simplify what is right |
| you aren't gonna need it | adding it later would be much more expensive than now |
| always leave it cleaner | nobody touches the place, or you have no tests for it yet |

For Aimee, we stop in the middle: `distance`, `similar` and `score` stand alone, and the rest of `rank` stays in one piece. With chapter @design, your own Aimee gets them in this form, together with `order`.

## Formatters and linters

Where do the spaces go, single quotes or double ones, how long may a line be? Let a program decide. A **formatter** rewrites the layout of source code according to fixed rules and leaves its meaning alone. The Go manual says why that is worth having: people can get used to any style, "but it's better if they don't have to" [15].

A **linter** reads code and reports suspicious places: a variable that is never used, a comparison that is always true. It does not run the program.

| | Formatter | Linter |
|---|---|---|
| Python | `black` | `flake8` |
| Go | `gofmt`, comes with Go | `go vet`, comes with Go |
| Rust | `rustfmt` | `clippy` |

**Linux:** On Ubuntu, all of them are packages:

```console {os=Linux}
$ sudo apt install black flake8 rustfmt rust-clippy
```

**macOS and Windows:** `python3 -m pip install black flake8` fetches the two for Python.

What will they say about the mess? Think of your own list first. `--max-complexity` reports functions with too many branches:

```console {os=all}
$ black --line-length 100 --check ranking_messy.py
1 file would be left unchanged.
$ flake8 --max-line-length 100 --max-complexity 10 ranking_messy.py
ranking_messy.py:9:5: E741 ambiguous variable name 'l'
ranking_messy.py:27:21: E712 comparison to True should be 'if cond is True:' or 'if cond:'
ranking_messy.py:36:1: C901 'correct' is too complex (11)
```

The formatter is content: the mess is perfectly formatted. The linter finds three things, and all of them are real. It does not find the comment that lies, the title that is fetched twice, or that `x` says nothing. An AI always delivers neat code, so do not take neat for good.

### The same in Go and Rust

Here is the counting loop in Go, in the same bad mood. With `flag` turned off, it returns something that nobody needs:

```go {file=languages/tally.go}
func tally(t []string, w string, flag bool) int {
	c := 0
	for i := 0; i < len(t); i++ {
	  if t[i]==w { c = c+1 }
	}
	if flag == true { return c } else { return len(t) }
}
```

Its `main` calls `fmt.Printf` with one value too many.

`gofmt -d` shows what it would change, and `gofmt -w` does it. `go vet` looks further:

```console {os=all}
$ go vet tally.go
tally.go:15:2: fmt.Printf call needs 2 args but has 3 args
```

The compiler had let this fault pass. About the names and the flag, both are silent.

The Rust version, `tally.rs`, is the same function with the same bad habits. For a single file, clippy is called `clippy-driver`:

```console {os=all}
$ clippy-driver --edition 2024 tally.rs
```

It finds six places, among them these, shortened:

```text
warning: the loop variable `i` is only used to index `t`
warning: manual implementation of an assign operation
warning: equality checks against true are unnecessary
warning: 6 warnings emitted
```

Clippy also proposes what to write instead. If you follow it, and then do by hand what it cannot see, this remains:

```rust {file=languages/count.rs}
fn count(words: &[&str], wanted: &str) -> usize {
    words.iter().filter(|word| **word == wanted).count()
}
```

In Go, the clean version `count.go` keeps its loop, and that is right there. Go prefers an ordinary loop that everybody can read.

Format in a commit of its own, or your real change drowns in moved brackets. And if a linter reports something that you want to keep, say why in the code.

## Documentation somebody reads

**Documentation** is everything that explains a program to people beyond the code itself. It gets read if it answers a question that somebody has:

| Who asks | What | Where the answer belongs |
|---|---|---|
| somebody who wants to use Aimee | How do I start it? | `README.md` |
| somebody who calls a function | What do I give, what do I get? | at the function |
| somebody who changes the code | Why is it like this? | a comment, a commit message, a list of decisions |

For the second question, Python has the *docstring*, a text as the first thing in a function. The function `distance` has one:

```python {file=ranking.py}
def distance(first: str, second: str) -> int:
    """Count the letters to insert, delete or replace to turn first into second.

    >>> distance("celar", "cellar")
    1
    """
```

`help(distance)` at the prompt `>>>` shows it, and so do most editors. In Go, a comment directly above a function does this job, and `go doc` shows it. In Rust, it is a comment with three slashes, `///`.

A docstring says what a caller can rely on. For `rank`, it holds a condition that the types do not show: the words must come from `split`.

All of this has the weakness of every comment: nobody notices when it is no longer true. The two lines with `>>>` have an answer to that. They are an example that Python can run and compare:

```console {os=all}
$ python3 -m doctest ranking.py
```

No output means that the example is right. Counter-check: write 2 instead of 1, and it reports `Expected: 2` and `Got: 1`.

And the `README.md`? It is the first file that a stranger opens, and in half a year that is you. Ours has 25 lines: what Aimee is, how to start it, how to run the tests, and two decisions with their reasons. Take it from the repository and adapt it.

## Readable for an AI too

An AI reads your code before it changes it. Does it care about good names?

There is an experiment on this from May 2026, by two people from a company that sells tools for code quality [16]. They built pairs of programs that behave the same, one tidy, one messy, and let the same AI do the same 33 tasks in both, 660 runs in all. It succeeded equally often: 91.3 percent with the tidy code, 92.1 with the messy one. But with the tidy code, it needed 7 to 8 percent fewer *tokens*, the pieces of text by which such work is measured and paid, and went back to files it had already read a third less often. That is one model, and the authors chose the tasks themselves, so do not carry the numbers too far.

So the mess cost this AI what it costs you, namely reading things twice, but tidy code did not make it right more often. The check stays with you, and for that you must be able to read the code. Ask for a refactoring as precisely as you would do it yourself:

```text
Refactor the function correct in ranking.py. Its behavior must not change.
Take the calculation of the distance between two words into a function of its own.
Do not change any other function, any test, or any message to the user.
Do not add parameters, settings or features.
Comments only where the reason cannot be seen from the code.
List anything that looks like a fault, but do not repair it.
```

The last line keeps two steps apart that an AI likes to mix. Then do what you did with your own steps: run the tests, compare, look at the difference in Git.

## Exercise: one function, two schools

In the folder `clean-code/overview` of the repository is a function `overview`. It counts notes by month, and it is a mess. Copy `overview.py` and `test_overview.py` into a new folder `overview` beside `aimee`.

### Part A: understand it (10 minutes)

Read the function and write down in two sentences what it does, without starting it. Then read the tests. What did you miss?

### Part B: after "Clean Code" (20 minutes)

Rework it in small steps: names first, then functions with one task each, as small as you can still name them well. No comments, unless you cannot do without. Run `python3 -m pytest` after every step. Save the result as `small.py`.

### Part C: after Ousterhout (20 minutes)

Start from the mess again. This time, keep one function. Give it a docstring that tells a caller everything, and comments where a reader would stop and wonder. Save it as `deep.py`.

### Part D: let somebody else judge (10 minutes)

Find a person who has seen neither version and can read a little Python. Show one version, ask the three questions, and take the time. Then show the other version and ask which one they would rather change. With a second person, begin with the other version.

1. Which line gets a star?
2. What happens if two months have the same number of notes?
3. Why does "no date" always come last?

<details>
<summary>Hints for the solution</summary>

**Part A.** Easy to miss: several months can get a star, "no date" never gets one, and it stands at the end only because digits sort before letters.

**Part B.** Our version has six functions. The main one reads like a table of contents:

```python {file=overview/small.py}
def overview(names):
    counts = Counter(month_of(name) for name in names)
    most = highest_count(counts)
    return [line_for(month, counts[month], most) for month in sorted(counts)]
```

**Part C.** Ours has one function, with a docstring and two comments. One of them answers the third question:

```python {file=overview/deep.py}
    # Digits sort before letters, which puts "no date" at the end.
    for month in sorted(counts):
```

Both versions are complete in the repository.

**Part D.** There is no right result. Look at question 3. The small version answers it nowhere, unless you left a comment, because no name can hold that reason. For question 1, a name such as `is_busiest` may be quicker than reading the whole function.

</details>

### How to check your solution

- All five tests are green with each of your two versions, saved under the name `overview.py`.
- Counter-check: delete ` and m != "no date"` in the last loop of the mess, or its counterpart in your versions. A test must turn red.
- You have two times and one opinion, and you can say which rule you would break in this function, and why.

## Summary

- Readable code lets a person who does not know it find out quickly and correctly what it does. That person is usually you, later. Such code is called human readable, and no test can tell you whether it is.
- Names say what something is, and they get old like comments. Whoever finds no name for a function should look at the function. Functions take a task off the reader. Comments hold the reasons that neither of them can.
- DRY is about knowledge and not about similar lines. KISS and YAGNI keep things out that somebody would have to understand.
- A smell is a reason to look. Technical debt costs interest where you work, so tidy up there.
- Refactoring never changes behavior. Tests, a comparison with the old version and small commits prove it.
- Martin divides further, Ousterhout comments more. Ask in each case how much the reader must know.
- Formatters settle the layout, linters find known patterns. Neither notices a comment that is wrong.

The quick fix of that Tuesday night is gone from `ranking.py`. If you ask Git now who wrote this, it is you again, and this time you may leave the message as it is.

### Review questions

1. All tests are green after a refactoring. Why did we compare with the old version as well?
2. Two functions contain the same three lines. How do you decide whether to join them?
3. What is wrong with the comment `# newest first`, and why did no tool report it?
4. When is it right to leave ugly code alone?
5. How do you notice that a function is too small?
6. An AI "tidied up" a file and repaired a fault on the way. Why do you send it back?

<details>
<summary>Answers</summary>

1. Tests cover only what somebody thought of. The comparison found that equal scores no longer had a fixed order, which no test had asked about.
2. Ask whether a change in one must always lead to the same change in the other.
3. It contradicts the code, which sorts by score. No tool reads what a comment means.
4. When it is correct and nobody has to work on it. Then it costs no interest, and every change is a risk. Also when there are no tests yet: write those first.
5. You must read its content anyway to understand the caller, or you must know the caller to understand it.
6. The change can no longer be checked as "the same as before". You want two steps, the refactoring and the repair, each with its own check and its own commit.

</details>

### New terms

Clean Code, meaningful name, code smell, DRY principle, KISS principle, YAGNI principle, documentation, boy scout rule, refactoring, technical debt, formatter, linter. Short explanations are in the glossary (chapter @glossary).

### What comes next

So far, you wrote the code or cleaned up what was there. In chapter @coding-with-ai, a machine writes forty lines while you are still reading the first one. Whether they are any good is your decision, and neat they will certainly be.

## Sources {-}

1. Harold Abelson, Gerald Jay Sussman, Julie Sussman: "Structure and Interpretation of Computer Programs", 1985, preface, quoted by the MIT Libraries, <https://libraries.mit.edu/150books/2011/05/11/1985/>
2. Martin Fowler: "Refactoring: Doing Design", in: Distributed Computing, September 1998, <https://www.martinfowler.com/distributedComputing/refactoring.pdf>
3. John Ousterhout, Robert C. Martin: "A Philosophy of Software Design vs Clean Code", discussion from September 2024 to February 2025, <https://github.com/johnousterhout/aposd-vs-clean-code>
4. Pearson: "Clean Code: A Handbook of Agile Software Craftsmanship, 2nd Edition" by Robert C. Martin, description and table of contents, <https://www.pearson.com/en-us/subject-catalog/p/clean-code-a-handbook-of-agile-software-craftsmanship-2nd-edition/P200000013239/9780135398548>
5. Martin Fowler: "Two Hard Things", 14 July 2009, with later additions, <https://martinfowler.com/bliki/TwoHardThings.html>
6. dkarlton, a child of Phil Karlton: "Naming things is hard", karlton.org, with the comments below it, stored copy, <https://gwern.net/doc/www/www.karlton.org/f920c9742ba6f8f497115b2b2932ac719f5c49f4.html>
7. Bill Venners: "Orthogonality and the DRY Principle", a conversation with Andy Hunt and Dave Thomas, 10 March 2003, <https://www.artima.com/intv/dry.html>
8. Ben R. Rich: "Clarence Leonard (Kelly) Johnson", in: Biographical Memoirs, volume 67, National Academy of Sciences, 1995, <https://www.nap.edu/read/4894/chapter/12>
9. Martin Fowler: "Yagni", 26 May 2015, <https://www.martinfowler.com/bliki/Yagni.html>
10. Martin Fowler: "Code Smell", 9 February 2006, <https://www.martinfowler.com/bliki/CodeSmell.html>
11. Ward Cunningham: "The WyCash Portfolio Management System", OOPSLA '92, 26 March 1992, <https://c2.com/doc/oopsla92.html>
12. Martin Fowler: "Technical Debt", 21 May 2019, <https://martinfowler.com/bliki/TechnicalDebt.html>
13. Robert C. Martin: "The Boy Scout Rule", in: 97 Things Every Programmer Should Know, <https://97-things-every-x-should-know.gitbook.io/97-things-every-programmer-should-know/en/thing_08>
14. Martin Fowler: "Refactoring", home page of the book, <https://refactoring.com/>
15. Go documentation, "Effective Go", section "Formatting", <https://go.dev/doc/effective_go#formatting>
16. Priyansh Trivedi, Olivier Schmitt: "Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study", 19 May 2026, <https://arxiv.org/abs/2605.20049>

Further reading: John Ousterhout, "A Philosophy of Software Design", second edition, July 2021, <https://web.stanford.edu/~ouster/cgi-bin/aposd.php>

The Tuesday in June, the messy versions of the programs and all notes are invented.
