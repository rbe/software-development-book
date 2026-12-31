# Programming styles: imperative, object-oriented, functional

**Learning goal:** After this chapter you can name the great programming styles, recognize them in other people's code, and choose one for a task with reasons.

**Prerequisites:** chapters @types and @algorithms. You need your folder `aimee` with the state of chapter @algorithms and the folder `collection` in it. Go and Rust are needed only for one comparison.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, mypy 1.19.1, Go 1.26.8 and Rust 1.93.1. macOS and Windows were not tried out. State: December 2026.

## One task, four solutions: what a programming style is

Jasper wants to search some notes and asks an AI for a small program. The browser tab gets closed by accident, so Jasper asks again. And again the next day, and once more on the phone. By Thursday there are four programs. All of them find the same notes. Apart from that, they do not look related: one is a single long run of lines, one consists of small functions, one says `self` in every other line, and one seems to be written from the inside out.

Three of them must be bad, thinks Jasper. But which three?

None. They are written in four styles. A **programming paradigm** is a basic way to think about a program and to build it, and most people simply say *programming style*. Robert Floyd made the word the subject of a Turing Award lecture in 1978. One of its points: languages should support the ways of thinking that their users need, and programmers get better by collecting more of these ways [1].

If you work alone, a second style makes some tasks suddenly small. If you work with an AI, the name of the style is the shortest way to get the one you want. Without a name, you take what comes, like Jasper.

We give the same task to all four: *find the notes that contain all wanted words, and put those first in which the words occur most often.* This is Aimee's search before it learned about rare words. Copy the programs of this chapter from the folder `styles` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into `aimee`. The files `search.go` and `search.rs` take the place of those from chapter @algorithms.

## Imperative: step by step

```python {file=imperative.py}
hits = []
for name, text in notes.items():
    found = split(text)
    count = 0
    complete = True
    for word in wanted:
        if word not in found:
            complete = False
        count += found.count(word)
    if complete:
        hits.append((-count, name))

hits.sort()
for count, name in hits:
    print(-count, name)
```

Above this stand only the imports and two lines that read the notes and the wanted words. The minus is a small trick: `sort` puts the smallest number first, so the highest count has to become the smallest.

Predict which of the three notes about terraces comes first, then run it:

```console {os=all}
$ python3 imperative.py the terrace
5 2026-06-11-roof-cafe.txt
4 2026-05-23-terrace-boards.txt
3 2026-01-25-winter-terrace.txt
```

The café wins with four times "the", as you know from chapter @algorithms. Good enough for a comparison of styles.

In **imperative programming**, a program is a series of steps that change variables. The name comes from the imperative in grammar, the form for commands: do this, then that. It is the style you have used since [the first chapter](#chapter-first-program), and it is close to how a processor works.

To read such a program, you play computer. You keep `hits`, `found`, `count` and `complete` in your head and update them line by line. With four variables that is easy.

The price is that the order carries the meaning, and nothing on the page says so. Move `count = 0` two lines up, so that it stands before the outer loop. It still sits above everything that uses it, and it still looks tidy:

```console {os=all}
$ python3 imperative.py the terrace
63 2026-06-11-roof-cafe.txt
55 2026-05-23-terrace-boards.txt
10 2026-01-25-winter-terrace.txt
```

The café does not contain 63 of anything. `count` now carries the words of all earlier notes along. This time even the order of the hits is still right, so without the numbers you would never have noticed. Put the line back.

It was once much worse. Older languages had a command `goto`, which jumps to any other line, and a program could go back and forth like a ball of wool. In 1968, Edsger Dijkstra wrote that the quality of programmers falls with the number of `goto` in their programs, and gave the reason: we are good at understanding what stands still, and bad at imagining what happens over time. The text of a program should therefore look as much as possible like the process that runs [2]. Sequence, `if` and loops, each with one entrance and one exit, are what remained. This is called *structured programming*. You have never known anything else, and Python has no `goto`.

## Procedural: steps with names

The program above does three things: it counts, it selects and it prints. Nothing tells you where one ends and the next begins. So give the steps names:

```python {file=procedural.py}
def count_wanted(found, wanted):
    count = 0
    for word in wanted:
        if word not in found:
            return 0
        count += found.count(word)
    return count
```

This is the inner loop. The flag `complete` is gone, because a function can simply leave when a word is missing. The next step uses it:

```python {file=procedural.py}
def search(notes, wanted):
    hits = []
    for name, text in notes.items():
        count = count_wanted(split(text), wanted)
        if count > 0:
            hits.append((-count, name))
    hits.sort()
    return hits
```

And the main program says what happens in which order:

```python {file=procedural.py}
def main():
    notes, _ = read_folder(Path("collection"))
    show(search(notes, split(" ".join(sys.argv[1:]))))
```

In **procedural programming**, the steps are divided into functions with names, which call each other. An older word for such a function is *procedure*. It is still imperative: variables change inside, and the order counts. But `count` now lives only inside `count_wanted`, and it starts at zero with every call. The mistake from [the last section](#imperative-step-by-step) has no place left where it could happen.

You have been doing this since chapter @functions-and-lists. Aimee is a procedural program, and so are most small tools, in C and Go above all.

What does it cost? Data and functions live apart. `notes`, and in Aimee the index as well, are handed from function to function. Any function that gets them can change them, and somebody has to know that a new note must go into both. In a program of one page, that somebody is you. In a large one, it is nobody in particular.

## Object-oriented: classes, objects, inheritance

This is the object-oriented answer: put the data and the functions that belong to it into one thing, and let the others only ask.

```python {file=objects.py}
class Entry:
    def __init__(self, name, text):
        self.name = name
        self._words = split(text)

    def count(self, wanted):
        total = 0
        for word in wanted:
            if word not in self._words:
                return 0
            total += self._words.count(word)
        return total
```

An **object** is data together with the functions that work on it. A **class** is the plan for objects of one kind. `Entry` is a class, and `Entry("bins.txt", "Bins on Thursday.")` makes an object from it. You can make as many as you like, each with its own name and its own words.

You know methods from chapter @types: functions that belong to a type. `__init__` is a special one, which Python calls when the object is made. `self` is the object itself. When you write `entry.count(wanted)`, Python puts `entry` in the place of `self`. That explains the many `self` in Jasper's third program: each one says "mine".

A second class keeps the entries:

```python {file=objects.py}
class Archive:
    def __init__(self):
        self._entries = []

    def add(self, entry):
        self._entries.append(entry)

    def search(self, wanted):
        hits = []
        for entry in self._entries:
            count = entry.count(wanted)
            if count > 0:
                hits.append((-count, entry.name))
        return sorted(hits)
```

`main` makes an `Archive`, adds an `Entry` for each note and calls `search`. `python3 objects.py the terrace` prints the same three lines as before.

In **object-oriented programming**, a program consists of objects that keep their own data and ask each other to do things. `Archive` does not look into the words of an entry. It asks the entry.

### Encapsulation: hands off the inside

Why does it matter who looks where? Suppose that counting is too slow. You replace the list of words by a `Counter`, the counting map from the standard library. Two lines change, both in `Entry` (and one import):

```python
        self._words = Counter(split(text))
```

```python
            total += self._words[word]
```

The output is the same, and `Archive` did not have to know. That is **encapsulation**: the inside of an object is hidden, others use only its methods, and so the inside can change. It also gives data one guardian. If the archive had an index too, `add` would update both, and nobody could forget one of them.

In Python, the wall is a sign. The underscore in `_words` says "private, please", and by convention people keep to it [3]. Nothing stops `archive._entries.append("nonsense")`. The mistake shows only at the next search, as `TypeError: count() argument 1 must be str, not list`, far from the line that caused it. Go and Rust have real walls: a lower-case name in Go stays inside its package, and a field without `pub` in Rust inside its module.

### Inheritance and polymorphism: same question, different answers

A lease of thirty pages contains nearly every word many times. It would always push your short notes down. For documents, once should be enough:

```python {file=objects.py}
class Document(Entry):
    def count(self, wanted):
        # A long lease contains nearly every word many times, so once is enough.
        return min(super().count(wanted), 1)
```

`class Document(Entry)` means: a `Document` is an `Entry`, with everything an entry has. This is **inheritance**. The class takes over all methods of the other one and may replace some. Here it replaces `count`, and `super().count` calls the version it inherited.

Now put one of each into an archive. Which one comes first?

```python {file=messages.py}
archive = Archive()
archive.add(Entry("note.txt", "Rent: the rent rises in May."))
archive.add(Document("lease.txt", "Rent. The rent is due monthly. Late rent costs extra. Rent, rent, rent."))
print(archive.search(["rent"]))
```

```console {os=all}
$ python3 messages.py
[(-2, 'note.txt'), (-1, 'lease.txt')]
```

`Archive` was not changed, and it contains no `if` that asks for the kind of entry. The same call, `entry.count(wanted)`, ran two different functions. This is **polymorphism**, from the Greek for "many shapes": the same call works with different kinds of objects, and each one answers in its own way. An invoice or a recipe can join next year without a change in `Archive`.

Polymorphism does not need inheritance. The interfaces of Go and the traits of Rust in chapter @types gave you the same thing, each type with its own `Label`. Inheritance adds that code is taken over, and that is also its price. A `Document` depends on every detail of `Entry`. If somebody adds a method `delete` to `Entry` tomorrow, every `Document` has it too, wanted or not. Go and Rust have no inheritance between types [4][5]. So use it when the one really *is* a kind of the other. To save a few lines, call a function.

### Where objects come from

Classes, objects and inheritance were first developed in Norway in the 1960s. Ole-Johan Dahl and Kristen Nygaard built the language Simula, to imitate processes from the real world on a computer [6]. A ship in the program should have its own data and its own behavior, like a ship in the harbor.

The name came from Alan Kay, one of the people behind the language Smalltalk. In a mail from 2003, Kay remembers saying "object-oriented programming" for the first time around 1967, when somebody asked what they were working on. Kay knew Simula and had something else in mind than classes: objects like biological cells, or like computers in a network, each closed in itself, and connected only by the *messages* they send each other. The mail says what matters: "OOP to me means only messaging, local retention and protection and hiding of state-process", and that what a message triggers is decided as late as possible. Inheritance is missing from the list. Kay did not like the way Simula did it and left it out at first [7].

Read `entry.count(["rent"])` in this way: the archive sends the message `count` to an entry and does not know what will happen there. Then `Document` is no special case at all, only another receiver. If you remember one thing about objects, let it be the message, more than the class. Chapter @smalltalk in part II shows a language in which everything works like this.

## Functional: pure functions, map and filter

In the fourth program, only the printing at the end needs a loop, and no variable ever changes:

```python {file=functional.py}
def count_wanted(found, wanted):
    counts = [found.count(word) for word in wanted]
    if 0 in counts:
        return 0
    return sum(counts)
```

The first line you know from chapter @algorithms: a list built in one line, here with one number for each wanted word. The search looks stranger:

```python {file=functional.py}
def search(notes, wanted, count=count_wanted):
    counted = map(lambda name: (-count(split(notes[name]), wanted), name), notes)
    hits = filter(lambda hit: hit[0] < 0, counted)
    return sorted(hits)
```

`map` applies a function to every value and delivers the results. (It has nothing to do with the map that finds a value by its key. Two ideas, one word.) From each name it makes a pair of count and name. `filter` lets through only the values for which the function says `True`, here those with a count. `sorted` returns a new list.

Read it as a pipe: notes go in, pairs come out, some of them are dropped, the rest is sorted. At no point does a value change. Every line makes new ones from old ones. In **functional programming**, a program consists of functions that calculate new values and change nothing.

A function that receives another function, or returns one, is a **higher-order function**. `map` and `filter` are of this kind, `sorted` with its `key` too, and so is our `search`: it has a parameter `count`. It holds the function that does the counting, and `count_wanted` is only the default. In chapter @data-structures, `milliseconds` already took a function to measure.

This is how the functional style solves the problem of the long lease. No new class is needed, you pass another function:

```python
>>> from pathlib import Path
>>> from functional import count_wanted, search
>>> from notes import read_folder
>>> notes, problems = read_folder(Path("collection"))
>>> search(notes, ["terrace"], lambda found, wanted: min(count_wanted(found, wanted), 1))
[(-1, '2026-01-25-winter-terrace.txt'), (-1, '2026-05-23-terrace-boards.txt'), (-1, '2026-06-11-roof-cafe.txt')]
```

In Python, many people write the list in one line where others use `map` and `filter`. The style is the same, and it often reads better:

```python
counted = [(-count(split(notes[name]), wanted), name) for name in notes]
hits = [hit for hit in counted if hit[0] < 0]
```

> **Careful:** `map` and `filter` calculate a value only when somebody asks for it, and they deliver each one once. If you walk through `hits` a second time, it is empty, without an error. A list does not have this trap.

### Pure functions

`count_wanted` has two properties that are easy to miss. With the same inputs, it always returns the same result. And it changes nothing outside itself: no list of the caller, no file, no screen. Such a function is called a **pure function**.

What do you gain?

- You can understand it alone. All that matters stands between `def` and `return`.
- You can test it in one line: inputs, expected result, done. Nothing has to be set up or cleaned away.
- You can call it twice, remember its result, or run two calls at the same time. The remembered answers of dynamic programming in chapter @algorithms were allowed only because of this.

Pure functions suit places where a mistake is expensive. Text from outside has to pass three kinds of protection that are often confused, and each of them is a small pure function:

```python {file=borders.py}
def is_word(text):
    # Validate: is this what we asked for? Yes or no.
    return text.isalpha() and len(text) <= 40


def encode(text):
    # Encode: the same text, written so that a browser shows it and does not obey it.
    return escape(text)


def sanitize(text):
    # Sanitize: keep what is allowed, drop the rest.
    return "".join([char for char in text if char.isalnum() or char == " "])
```

`escape` comes from the module `html`. For the title `Bins <b>today</b>`, `is_word` returns `False`, `encode` gives `Bins &lt;b&gt;today&lt;/b&gt;`, and `sanitize` gives `Bins btodayb`. The last one is safe and ugly, and you see it at once, because nothing else is mixed in. Which protection belongs where is explained in the chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book.

The functional style has its price as well. Nested calls are read from the inside out, which takes practice. New values instead of changed ones cost memory and time. And one sort of work does not fit in at all, as [the next section](#state-side-effects-and-immutable-data) shows.

## State, side effects and immutable data

**State** is everything that a program remembers at one moment and that can change later: the variable `count`, the list in an `Archive`, the files in the folder `notes`. A **side effect** is anything that a function does besides returning its result: print, write a file, change a list of its caller.

Here are two functions that find the longest name. Both are right:

```python {file=top.py}
def longest(names):
    names.sort(key=len, reverse=True)
    return names[0]


def longest_pure(names):
    return sorted(names, key=len, reverse=True)[0]
```

The program gives each of them the list `["Monday", "Tuesday", "Wednesday"]` and prints the result, then the list. What do you expect in the second line, and what in the first?

```console {os=all}
$ python3 top.py
Wednesday ['Wednesday', 'Tuesday', 'Monday']
Wednesday ['Monday', 'Tuesday', 'Wednesday']
```

The first function answered the question and turned the week around. Its name does not mention it, and nobody will look there when the calendar is wrong three screens later. This is why side effects are treated with suspicion: you cannot see them in the place where they do harm.

### Data that cannot change

One protection is data that nobody can change. This property is called **immutability**. If `longest` gets a tuple, `("Monday", "Tuesday", "Wednesday")`, it stops with `AttributeError: 'tuple' object has no attribute 'sort'`. Text and numbers in Python are immutable too, and so are the frozen dataclasses of chapter @types. If you try to change the score of a `Hit`, you read `cannot assign to field 'score'`. Instead of changing it, you make a new one.

An immutable value can be passed to anybody without a second thought. In chapter @memory, two names for one list were a source of surprises. With two names for one immutable value, there is nothing to be surprised about. When several activities run at the same time, in chapter @concurrency, this will be worth even more.

> **Careful:** Python protects only the outer layer. In `("a", ["x"])` you cannot replace the list, but you can still append to it.

Rust turns the rule around: everything is immutable until you write `mut`. Go has constants and immutable strings, but no keyword that locks a slice or a struct.

### The edge does, the core calculates

A program without any side effect would be useless. It would calculate the answer and tell nobody. So the question is where the effects should be, and one arrangement has proved itself: a core of pure functions that calculates, and a thin edge around it that reads, prints and writes. Destroy All Software described it in a screencast in 2012 under the name "functional core, imperative shell" [8].

Look at Aimee with this in mind. `ranking.py` calculates. But `correct` in `aimee.py` does two things: it finds the similar word, and it prints a message in the middle. You cannot try it out without text appearing on the screen, and a web page in part II could not use it at all. So `correct` moves to `ranking.py` and *returns* its messages:

```python {file=ranking.py}
def correct(index: dict[str, set[str]], words: list[str]) -> tuple[list[str], list[str]]:
    # Returns the words to search for, and what the user should be told.
    corrected = []
    messages = []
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
    return corrected, messages
```

There is a loop in it, and two lists grow. Is it still pure? Yes. Both lists are made inside the function, and nobody else has seen them before the `return`. Purity is judged from outside. `distance` changes its rows all the time and is pure for the same reason.

Printing is now the job of `aimee.py`:

```python {file=aimee.py}
            corrected, messages = correct(index, wanted)
            for message in messages:
                print(message)
            hits = rank(notes, index, corrected)
```

The score gets a function of its own, and `rank` becomes a pipe:

```python {file=ranking.py}
def score(text: str, words: list[str], rarity: dict[str, float]) -> float:
    # How much of this text is each word, and how rare is the word in all notes?
    found = split(text)
    return sum([found.count(word) / len(found) * rarity[word] for word in words])
```

```python {file=ranking.py}
def rank(notes: dict[str, str], index: dict[str, set[str]], words: list[str]) -> list[Hit]:
    names = lookup(index, words)
    # Without a hit, a word may be missing from the index and have no rarity.
    if len(names) == 0:
        return []
    rarity = {word: log(len(notes) / len(index[word])) for word in words}
    hits = [Hit(name, score(notes[name], words, rarity), title_of(notes[name])) for name in names]
    return sorted(hits, key=best_first)
```

In curly brackets, the one-line form builds a map. `best_first` is the old `lambda` with a name: it returns `(-hit.score, hit.source)`. `similar` changes in the same way. The complete files are in the repository, and you import `correct` and `rank` in `aimee.py`.

The proof is that nobody notices:

```console {os=all}
$ mypy --strict aimee.py
Success: no issues found in 1 source file
$ python3 aimee.py --notes collection search terace
No note has "terace". Searching for "terrace".
2026-01-25-winter-terrace.txt: Terrace in winter
2026-05-23-terrace-boards.txt: Terrace boards
2026-06-11-roof-cafe.txt: Café on the roof
Found: 3
```

This version stays. In Aimee, `text.py`, `index.py` and `ranking.py` now only calculate, `notes.py` reads and writes files, and `aimee.py` talks to the user. One more hidden input is worth knowing: `add_note` asks the clock for today's date. It gives a different result tomorrow, so it is not pure, and it belongs at the edge.

## Most languages mix the styles

Python let us write all four programs, and its documentation says openly that it supports several styles [9]. Other languages have a stronger opinion.

![Two branches, imperative and declarative, with four styles: procedural, object-oriented, functional, and logic and queries. Below, a table shows for C, Go, Rust, Python, Smalltalk, Haskell, SQL and Prolog which styles each is built for and which are possible.](../images/styles.svg)
*Figure: Hardly any language stands in one column only. The entries are our rough judgment, and an empty field means "only against the grain". The last column is the subject of [the next chapter](#chapter-declarative).*

Go suggests the plain way. Its FAQ answers the question whether it is an object-oriented language with "Yes and no" [4]. It has methods and interfaces but no classes that inherit. This is the core of the same search:

```go {file=search.go}
func search(entries []Entry, wanted []string) []hit {
	var hits []hit
	for _, entry := range entries {
		if count := entry.count(wanted); count > 0 {
			hits = append(hits, hit{count, entry.name})
		}
	}
	slices.SortFunc(hits, func(a, b hit) int {
		return cmp.Or(cmp.Compare(b.count, a.count), cmp.Compare(a.name, b.name))
	})
	return hits
}
```

`entry.count` is a method, the loop is procedural, and `SortFunc` is a higher-order function. All three styles meet in one function, and nobody minds. What you will not find in the package `slices` of Go 1.26 is `map` or `filter`. In Go you write the loop, and your colleagues expect it.

Rust also has methods without inheritance, but here you are expected to build a chain:

```rust {file=search.rs}
fn search<'a>(entries: &'a [Entry], wanted: &[String]) -> Vec<(usize, &'a str)> {
    let mut hits: Vec<_> = entries
        .iter()
        .map(|entry| (entry.count(wanted), entry.name.as_str()))
        .filter(|(count, _)| *count > 0)
        .collect();
    hits.sort_by_key(|(count, name)| (usize::MAX - count, *name));
    hits
}
```

`iter` walks through the entries, `map` and `filter` do what they do in Python, and `collect` gathers the results in a list. `|entry| ...` is Rust's way to write a small function without a name. `usize` cannot be negative, so the minus trick becomes `usize::MAX - count`. The Rust book names functional programming as a significant influence on the language [10]. The `mut` admits that the list is sorted in place. From outside, the function is pure all the same.

```console {os=all}
$ go run search.go the terrace
5 2026-06-11-roof-cafe.txt
4 2026-05-23-terrace-boards.txt
3 2026-01-25-winter-terrace.txt
```

```console {os="Linux, macOS"}
$ rustc --edition 2024 search.rs
$ ./search the terrace
5 2026-06-11-roof-cafe.txt
4 2026-05-23-terrace-boards.txt
3 2026-01-25-winter-terrace.txt
```

**Windows:** The program is called `search.exe` there, and you start it with `.\search.exe the terrace`.

Write each language the way its own people write it. A chain of homemade `map` calls in Go is as odd as a class for every trifle in Python. An AI needs the hint too, if it has just spent an hour with you on another language.

## Choose a style for a task

There is no best style. There are tasks that suit one:

| The task | Suits | Because |
|---|---|---|
| A script of twenty lines, used twice | imperative | Names and classes would be longer than the work |
| A tool that does its steps one after the other | procedural | The main function reads like a list of what happens |
| Things that live long, remember something and change: a connection, a window, an archive | object-oriented | Each state has one guardian |
| New *kinds* of things join often | object-oriented | A new class, and the old code stays |
| Calculating, converting, sorting, ranking | functional | Input and result say everything, and tests are short |
| Several activities at the same time | functional | What nobody changes, nobody can spoil for others |

Two questions help when you hesitate. *What has to be remembered between two calls?* If the answer is "nothing", you need no object. A class with one method and no data of its own is a function in a costume. *What will change later?* For another kind of entry, `objects.py` needs one more class. For another operation on all entries, such as measuring their length, `functional.py` needs one more function, while in `objects.py` every class may need a new method. Each style makes one direction easy.

And you may mix. Aimee has a procedural main program, frozen records, and a functional core. The `Archive` was right as well and did not stay, for a simple reason: Aimee starts, answers and ends. It has nothing to guard between two questions. The service in part II will run for weeks, and there the question comes up again.

> **Remember:** Look at the style by asking where the state is: spread over variables, handed from function to function, guarded by objects, or avoided.

To recognize a style in other people's code, look for its traces. Dots alone prove nothing, since even the imperative program calls `hits.append(...)`:

| You see | It is probably |
|---|---|
| Variables that change in a long run of lines | imperative |
| Functions that call each other and pass the same data along or change it | procedural |
| Classes with data of their own, `self`, methods that change it | object-oriented |
| `map`, `filter`, functions as arguments, every line a new value | functional |

## Exercise: the bills of a shared flat

`flat.py` contains five short programs about the same bills: who paid how much for the flat.

```python {file=flat.py}
BILLS = [("Ada", 30), ("Ben", 12), ("Ada", 8), ("Cem", 25)]

print("Program 1")
total = 0
for name, amount in BILLS:
    total += amount
print(total)
```

The second one is about the purse in the kitchen:

```python {file=flat.py}
class Purse:
    def __init__(self):
        self._amount = 0

    def pay_in(self, amount):
        self._amount += amount

    def report(self):
        return f"{self._amount} in the purse"

purse = Purse()
purse.pay_in(30)
purse.pay_in(12)
print(purse.report())
```

Number three fits on one line:

```python {file=flat.py}
print(sum(map(lambda bill: bill[1], filter(lambda bill: bill[0] == "Ada", BILLS))))
```

Number four fills a map:

```python {file=flat.py}
def add_bill(sums, name, amount):
    if name not in sums:
        sums[name] = 0
    sums[name] += amount

def add_all(sums, bills):
    for name, amount in bills:
        add_bill(sums, name, amount)

sums = {}
add_all(sums, BILLS)
print(sums)
```

And number five, where the curly brackets build a set:

```python {file=flat.py}
print(", ".join(sorted({name for name, amount in BILLS})).upper())
```

### Part A: assign (10 minutes)

Give each program a style and one line of the code as the reason. One of them wears a disguise.

### Part B: predict (10 minutes)

Write down the five outputs, then run `python3 flat.py`. After that, a harder one: what does program 4 print if you write the line `add_all(sums, BILLS)` twice?

### Part C: rewrite (25 minutes)

Write program 4 in functional style, as `sums_of(bills)`. No value may change, and the result must be the same map.

### Part D: ask by name (10 minutes)

Ask an AI for the same program twice. First without a style, then with this sentence added:

```text
Write it as pure functions without side effects. Only the main function may print.
```

Judge both answers with the second table of [the last section](#choose-a-style-for-a-task). Did it keep to the sentence? Search for every `print`, `append` and `+=`.

<details>
<summary>Hints for the solution</summary>

**Part A.** 1 is imperative: `total += amount`. 2 is object-oriented: `self._amount` is guarded by two methods. 3 is functional: `map` and `filter` with functions as arguments. 4 is procedural: named steps that pass `sums` along and change it. 5 is the disguised one. It is full of dots like an object-oriented program, but it holds no state. Each step makes a new value from the last one, so it is functional.

**Part B.** The outputs are `75`, `42 in the purse`, `38`, `{'Ada': 38, 'Ben': 12, 'Cem': 25}` and `ADA, BEN, CEM`. With the line twice, program 4 prints `{'Ada': 76, 'Ben': 24, 'Cem': 50}`. The map remembers the first call.

**Part C.** One solution:

```python {file=flat_functional.py}
def sum_of(bills, person):
    return sum([amount for name, amount in bills if name == person])


def sums_of(bills):
    return {name: sum_of(bills, name) for name, _ in bills}
```

You can call `sums_of` as often as you like, and Ada still has 38. The price is time: for every bill, `sum_of` walks through all bills, which is O(n²). For a flat, that is fine. For a bank, keep the loop inside one function, as `correct` does: changing inside, pure from outside.

</details>

### How to check your solution

- Your reasons in part A name a line, and it shows where the state is.
- `assert sums_of(BILLS) == {"Ada": 38, "Ben": 12, "Cem": 25}` passes, twice in a row, and so does `assert sums_of([]) == {}`.
- Counter-check: change one amount in the expected map. The `assert` must stop the program.

## Summary

- A programming paradigm, or style, is a way to think about a program and build it. The same task can be solved in each of them.
- Imperative means steps that change variables. Procedural means that the steps have names and call each other.
- Object-oriented means objects that guard their data and receive messages. Encapsulation hides the inside, polymorphism lets each object answer in its own way, and inheritance takes over code, at the price of a close tie.
- Functional means values that go through functions. A pure function depends only on its inputs and changes nothing outside.
- State and side effects are necessary and hard to follow. Keep the core pure and put the effects at the edge.
- Most languages and most programs mix the styles. Ask what must be remembered and what will change.

Jasper has kept the fourth program, because its functions could be tried out one at a time. The other three went into a folder named `not-wrong`.

### Review questions

1. In `imperative.py` and in `procedural.py`, a variable counts up from zero. Why could it keep an old value in only one of them?
2. `Archive` treats a `Document` differently from an `Entry` without knowing about it. Who decides, and what is this called?
3. A function appends to a list and is still pure. When is that so?
4. An AI writes a class `Calculator` with a single method `add(a, b)` and no fields. What do you say?
5. What did Alan Kay consider more important than classes?
6. Why does `correct` return its messages now?

<details>
<summary>Answers</summary>

1. In the procedural one, the variable lives inside `count_wanted` and is new with every call. In the imperative one, it outlives the round of the loop.
2. The object that receives the call decides. This is polymorphism.
3. When the function made the list itself, so that nobody outside can see it change.
4. It remembers nothing, so it needs no object. A function `add` is enough.
5. The messages that objects send each other, and that each object hides its state.
6. So that it only calculates. It can be tested without a screen, and another program can show the messages in its own way.

</details>

### New terms

programming paradigm, imperative programming, procedural programming, object-oriented programming, class, object, encapsulation, inheritance, polymorphism, functional programming, pure function, state, side effect, immutability, higher-order function. Short explanations are in the glossary (chapter @glossary).

### What comes next

`map` and `filter` say what should happen to each value and leave the walking to somebody else. You can take this further, until only the description of the result is left and the computer looks for the way itself. Chapter @declarative tries this with a query in SQL and a few rules in Prolog.

## Sources {-}

1. Robert W. Floyd: "The Paradigms of Programming", Turing Award lecture 1978, Communications of the ACM 22(8), August 1979, <https://courses.cs.umbc.edu/undergraduate/331/fall17/park/resources/papers/floydParadigmsOfProgramming.pdf>
2. Edsger W. Dijkstra: "A Case against the GO TO Statement" (EWD215), printed as "Go To Statement Considered Harmful", Communications of the ACM, March 1968, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD02xx/EWD215.html>
3. Python tutorial, "Classes", section "Private Variables", <https://docs.python.org/3/tutorial/classes.html#private-variables>
4. Go documentation, "Frequently Asked Questions", "Is Go an object-oriented language?" and "Why is there no type inheritance?", <https://go.dev/doc/faq>
5. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Characteristics of Object-Oriented Languages", <https://doc.rust-lang.org/book/ch18-01-what-is-oo.html>
6. University of Oslo, Department of Informatics, "Ole-Johan Dahl", <https://www.mn.uio.no/ifi/english/about/ole-johan-dahl/index.html>
7. Alan Kay, mail to Stefan Ram, 23 July 2003, <https://userpage.fu-berlin.de/~ram/pub/pub_jf47ht81Ht/doc_kay_oop_en>
8. Destroy All Software, "Functional Core, Imperative Shell", screencast, 12 July 2012, <https://www.destroyallsoftware.com/screencasts/catalog/functional-core-imperative-shell>
9. Python documentation, "Functional Programming HOWTO", <https://docs.python.org/3/howto/functional.html>
10. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Functional Language Features: Iterators and Closures", <https://doc.rust-lang.org/book/ch13-00-functional-features.html>

Jasper, the flat with its bills and all notes are invented.
