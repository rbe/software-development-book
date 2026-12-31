# Types: find mistakes before the program runs

**Learning goal:** After this chapter you can place the type system of a language and choose types so that wrong states cannot arise.

**Prerequisites:** chapters @memory and @data-structures. You need your folder `aimee` with the state of chapter @data-structures, the folder `collection` in it, and Go, Rust and a C compiler. Two small programs are in Kotlin, and reading them is enough.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, mypy 1.19.1, Go 1.26.8, Rust 1.93.1, Kotlin 2.5.0, gcc 15.2.0 (called `cc` there), clang 21.1.8 and Node.js for the one line of JavaScript. The steps for macOS and Windows are taken from the manuals and were not tried out, and neither was what an editor shows while you type. State: December 2026.

## A date where a title should be: what a type is

Forty posters hang in the stairwells of your street. They were printed overnight, in color, on good paper, and you wrote the program that made them. At the top, in letters as high as a hand, they say:

```console {os=all}
$ python3 poster.py
2026-07-18
When: Summer party
```

Nobody noticed, the program least of all. This is the whole of it. (The small programs of this chapter are in the folder `types` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). Copy the ones you want to try into `aimee`.)

```python {file=poster.py}
def poster(title, day):
    print(title.upper())
    print("When:", day)


poster("2026-07-18", "Summer party")
```

The two values in the last line are in the wrong order. You see that at once, because you know that one is a date and the other is not. Python was not told. For Python both are strings, and a string is a string.

A **type** is a set of values together with the operations that are possible with them. An integer can be divided, a string can be written in capitals, a date has a year. "2026-07-18" as a string is ten characters. You can write it in capitals, which is pointless, and you cannot ask it for its year, which would be useful. So give the date the type of a date, and see what changes:

```python {file=poster_typed.py}
from datetime import date


def poster(title: str, day: date) -> None:
    print("When:", day)
    print(title.upper())


poster(date(2026, 7, 18), "Summer party")
```

The words after the colons are *type hints*: `title` should be a string, `day` a date. `-> None` says that nothing comes back. The mistake in the last line is still there. Predict what Python does with it.

```console {os=all}
$ python3 poster_typed.py
When: Summer party
Traceback (most recent call last):
...
AttributeError: 'datetime.date' object has no attribute 'upper'
```

A date cannot be written in capitals, so now somebody complains. That is progress, but half of the poster is already printed. The hint `day: date` did not help either: a string arrived there, and `print` took it. Python's documentation says plainly that the running program does not enforce the hints [1]. They are written for people and for other programs that read them.

## Static and dynamic typing

One of these programs is **mypy**. It reads your source code, compares the hints with every call, and never starts the program.

**Linux:** On Ubuntu, it comes from the package manager.

```console {os=Linux}
$ sudo apt install mypy
```

**macOS and Windows:** `python3 -m pip install mypy` fetches it [2]. If the command `mypy` is not found afterwards, write `python3 -m mypy` instead.

`--strict` switches on its stricter rules. Among other things, every function must then have hints:

```console {os=all}
$ mypy --strict poster_typed.py
poster_typed.py:10: error: Argument 1 to "poster" has incompatible type "date"; expected "str"  [arg-type]
poster_typed.py:10: error: Argument 2 to "poster" has incompatible type "str"; expected "date"  [arg-type]
Found 2 errors in 1 file (checked 1 source file)
```

Both mistakes, in the line where they were made, and no poster was printed. In Rust, no additional tool is needed. `poster.rs` has a struct `Date` with three numbers and makes the same mistake:

```rust {file=poster.rs}
fn poster(title: &str, day: Date) {
    println!("{}", title.to_uppercase());
    println!("When: {}-{:02}-{:02}", day.year, day.month, day.day);
}

fn main() {
    let day = Date { year: 2026, month: 7, day: 18 };
    poster(day, "Summer party");
}
```

```console {os=all}
$ rustc --edition 2024 poster.rs
error[E0308]: arguments to this function are incorrect
  --> poster.rs:15:5
   |
15 |     poster(day, "Summer party");
   |     ^^^^^^ ---  -------------- expected `Date`, found `&'static str`
   |            |
   |            expected `&str`, found `Date`
...
help: swap these arguments
...
```

(`&'static str` is a string that is part of the program and lives as long as it does.)

The rules by which a language gives everything a type and refuses what does not fit are its **type system**. The first question to ask about one is: *when* does it check?

- **Static typing**: the types are known from the source code and checked before the program runs. A variable has one type for its whole life. Go, Rust and C do this.
- **Dynamic typing**: the types belong to the values. The check happens during the run, at the moment of each operation. `x = 35` and in the next line `x = "bins"` is fine. Python does this.

Python with mypy lies in between. The language stays dynamic, and the check in advance is voluntary, for as many functions as you like.

What do you pay for the static check? You write more, and the compiler refuses programs that would have worked, because it cannot see that they would. For a script of ten lines that runs once, this is hardly worth it. What you get is a check of *all* lines, also of those that run once a year. If you work alone, this is the colleague who reads everything you write. If an AI writes, the types are rules that hold for it as well, and it cannot talk its way out of them.

## Strong and weak typing

The second question is another one: what happens when types do *not* fit together? Take the string "35" and add the number 1. Python refuses:

```python
>>> "35" + 1
Traceback (most recent call last):
  ...
TypeError: can only concatenate str (not "int") to str
```

Does C, which checks before the start, refuse it even earlier? Read `weak.c`, and write down two numbers:

```c {file=weak.c}
int main(void) {
    int price = 35.9;
    printf("%d\n", price);
    puts("35" + 1);
}
```

```console {os="Linux, macOS"}
$ cc weak.c -o weak
$ ./weak
35
5
```

The 90 cents have disappeared without a word. The second line is odder still. In C, a string is the address of its first character. Address plus 1 is the address of the next character, and from there on the string reads "5". C had a rule for both cases and applied it. clang warns about both lines, and our gcc said nothing, not even with `-Wall -Wextra`.

This is **weak typing**: values that do not fit are converted silently, even if the result makes no sense. With **strong typing**, the language refuses. Go refuses `"35" + 1`, and it does not even add an `int` to a `float64` until you convert one of them. Rust is equally strict.

*When* a language checks and *how strictly* it does are independent of each other. The figure adds JavaScript, the language of web pages, because it fills the last corner: `"35" + 1` is `"351"` there, and `"35" - 1` is `34`.

![Four fields. Top left, static and strong: Rust and Go, "35" + 1 is not compiled. Top right, dynamic and strong: Python, the program stops. Bottom left, static and weak: C gives 5. Bottom right, dynamic and weak: JavaScript gives 351.](../images/type-systems.svg)
*Figure: Left or right decides when you hear of a mistake. Top or bottom decides whether you hear of it at all.*

People often say "strong" when they mean "static", and the word has no standard definition anyway [3]. Treat it as a scale. Python adds `True + 1` and says 2. When somebody praises a language as strongly typed, ask what it does with `"35" + 1`, and when.

## Type inference: the compiler works it out

Look back at `let day = Date { ... }`. No type is written beside `day`. Rust sees what is on the right and knows it. This is **type inference**: the compiler works out the types that you did not write down, from the way the values are used. It can take several lines into account:

```rust {file=infer.rs}
    let mut words = Vec::new();
    words.push("terrace");
    words.push(14);
```

The first line makes an empty list and does not say of what. Which line will the compiler complain about?

```console {os=all}
$ rustc --edition 2024 infer.rs
error[E0308]: mismatched types
 --> infer.rs:5:16
  |
4 |     words.push("terrace");
  |     -----      --------- this argument has type `&str`...
  |     |
  |     ... which causes `words` to have type `Vec<&str>`
5 |     words.push(14);
  |           ---- ^^ expected `&str`, found integer
...
```

The word in line 4 has settled the type of the list in line 3. So "no type written" does not mean "no type", and this is where inference and dynamic typing are often confused. In Python, a list may contain both. In Rust, the type is fixed before the program runs, only you did not have to write it.

The idea was worked out by Robin Milner in Edinburgh. His group needed a language called ML, for a program that helps with mathematical proofs. In 1978 he described how a compiler can find the types of a whole program by itself, including functions that work for many types, and proved that a program that passes the check contains no type error. He pointed out that Roger Hindley had noticed the decisive step before him [4].

Go infers with `:=`, and mypy does it inside functions. All three want the types written at the edge of a function, for the parameters and the result. That is useful for you too: the first line says what the function expects, and a mistake inside it is reported inside it.

> **Tip:** Write types where somebody else reads them, in parameters, results and fields. Leave them out where the value beside them says it already.

## Enumerations and sum types: one of several

Some types have only a few values. A `bool` has two, a day of the week seven. A type whose values are all listed by name is an **enumeration**. In C and Go, it is a row of numbered constants:

```go {file=kind.go}
type Kind int

const (
	Note Kind = iota
	Document
)

func main() {
	var kind Kind = 7
	fmt.Println(Note, Document, kind)
}
```

`iota` counts up from 0. The program prints `0 1 7`. A `Kind` with the value 7 is neither a note nor a document, and Go has no objection, because underneath it is just an integer.

Rust's `enum` accepts only the cases in the list. And each case can carry data of its own:

```rust {file=entry.rs}
enum Entry {
    Note { title: String, date: String },
    Document { title: String },
}
```

An `Entry` is a note with title and date, *or* a document with a title only. A struct says "this *and* that", such an enum says "this *or* that". This is a **sum type**, a type whose value is exactly one of several cases. You have been using one since chapter @files-and-errors: `Result` is either `Ok` with a value or `Err` with an error. (The date is a string here only to keep the example short. You know what that leads to.)

The way to get at the data is `match`, with an answer for each case:

```rust {file=entry.rs}
fn line(entry: &Entry) -> String {
    match entry {
        Entry::Note { title, date } => format!("{date}: {title}"),
        Entry::Document { title } => format!("document: {title}"),
    }
}
```

Inside the first case there is a date, inside the second there is none, and you cannot ask for it by mistake. Suppose that in half a year Aimee learns to handle photos. Add a third case below `Document`, `Photo { place: String },`, and change nothing else:

```console {os=all}
$ rustc --edition 2024 entry.rs
error[E0004]: non-exhaustive patterns: `&Entry::Photo { .. }` not covered
 --> entry.rs:9:11
  |
9 |     match entry {
  |           ^^^^^ pattern `&Entry::Photo { .. }` not covered
...
```

You know *exhaustive* from chapter @building-blocks. In a large program, you get one such message for each `match` that has forgotten the photos. It is a to-do list that nobody had to write.

In Python, `Note | Document` is a type hint and means "one of these two", and mypy checks a `match` over it in the same way if the function has to return something. Go has no sum types. Its authors considered them and left them out, because they overlap with interfaces in confusing ways [5]. Interfaces come later in this chapter.

## Null and optional values: when a value is missing

Which is the latest note in an empty folder? There is none, and a program needs a way to say so. Many languages have a special value for this, **null**, which stands for "nothing here" and may take the place of any reference. In Go it is called `nil`, in C `NULL`:

```go {file=null.go}
func latest(notes []Note) *Note {
	if len(notes) == 0 {
		return nil
	}
	return &notes[len(notes)-1]
}

func main() {
	notes := []Note{{Title: "Bins"}}
	fmt.Println(latest(notes).Title)
	fmt.Println(latest(notes[:0]).Title)
}
```

`*Note` is a pointer to a note. The compiler accepts both of the last lines, since both ask a `*Note` for its title. `notes[:0]` is the empty beginning of the list.

```console {os=all}
$ go run null.go
Bins
panic: runtime error: invalid memory address or nil pointer dereference
...
```

A type system that promises "here is a note" and lets nothing through has a hole.

### The billion-dollar mistake

The man who made the hole said so himself. In 1965, Tony Hoare, who also invented the sorting method Quicksort, designed the references of the language ALGOL W. The compiler was supposed to guarantee that every use of them was safe. Then Hoare put in the null reference, "simply because it was so easy to implement". In a talk in 2009 he called it "my billion-dollar mistake": it had led to "innumerable errors, vulnerabilities, and system crashes" and had probably caused a billion dollars of damage in forty years [6][7]. The sum is an estimate, and nobody has measured it.

What exactly is the mistake? Programs do need a way to say "nothing". But with null, "nothing" belongs to *every* reference type, and the type does not show it. `*Note` may mean "always a note" or "perhaps a note". So you have to check at each use, or know that you need not, and the compiler reminds you of neither.

One missing check can be expensive. On 12 June 2025, many services of Google's cloud failed for hours. A new piece of code in the program that checks every request had met a rule with blank fields. It followed a null pointer and crashed, was started again, read the same rule and crashed again, all over the world. Google's report names what was missing: the code had no proper handling of errors, and no switch to turn it on step by step [8].

### Put the missing value into the type

The need for "nothing" remains. The repair is to put it into the type. In Rust, `Option<&Note>` is a sum type with the cases `Some` and `None`, and it is another type than `&Note`:

```rust {file=null.rs}
fn latest(notes: &[Note]) -> Option<&Note> {
    notes.last()
}

fn main() {
    let notes = [Note { title: "Bins".to_string() }];
    println!("{}", latest(&notes).title);
}
```

This list is not even empty. The compiler refuses all the same: ``no field `title` on type `Option<&Note>` ``. An `Option` has no title. Whoever wants one has to open the package with `match` and say what happens if it is empty. A type that says openly that the value may be missing is called an **optional type**.

Kotlin, a language that works together with Java, kept null and closed the hole all the same. There, `Note` is always a note, and only `Note?` may be null [10]:

```kotlin {file=null.kt}
fun latest(notes: List<Note>): Note? = notes.lastOrNull()

fun main() {
    val notes = listOf(Note("Bins"))
    println(latest(notes).title)
}
```

The answer of the compiler is the one from Rust in other words: `unsafe call on receiver of nullable type 'Note?'`. Two short signs say what should happen instead. `?.` goes on only if there is a note, and `?:` gives a value for the other case:

```kotlin {file=latest.kt}
    println(latest(notes)?.title ?: "no note yet")
```

With hints, Python can do this too. In `notes.py`, `date_of` returned the date as a string, or `""` if there was none. Now it returns a real date or `None`, and the first line says so:

```python {file=notes.py}
def date_of(text: str) -> date | None:
    # The date at the start, such as 2026-05-14, or None if there is none.
    start = text[:10]
    if len(start) != 10 or start[4] + start[7] != "--":
        return None
    try:
        return date.fromisoformat(start)
    except ValueError:
        return None
```

The old version accepted "2026-02-30", because it only looked at the form. The type `date` has no such value, so the thirtieth of February ends in `None`. If you write `date_of(note).year` somewhere, mypy answers:

```text
error: Item "None" of "date | None" has no attribute "year"  [union-attr]
```

After `if day is None: return ...`, mypy knows that `day` is a date in the rest of the function, and accepts it.

> **Careful:** `add_note` in `aimee.py` asked `date_of(note) == ""`. This comparison is now always false, and our mypy does *not* report it, not even with `--strict`. When you change what a function returns for "nothing", search for all its callers yourself. The right question is now `date_of(note) is None`.

Here are the four side by side:

| | "Always a note" | "Perhaps a note" | If you forget the case |
|---|---|---|---|
| Go | `Note` | `*Note`, or `(Note, bool)` | with the pointer, a panic while running |
| Python | `Note` | `Note` or `None` | mypy reports it, Python itself only while running |
| Rust | `&Note` | `Option<&Note>` | does not compile |
| Kotlin | `Note` | `Note?` | does not compile |

The checks can be got around: `unwrap()` in Rust, `!!` in Kotlin, `cast` in Python. Each says "I know better", and if you are wrong, the old crash is back. When an AI repairs a type error, look for exactly these.

## Designing functions: where may a value be missing?

An optional type makes the caller think about the missing value. If every function returns one, the caller thinks of nothing else, and soon writes `!!` everywhere. So the better question comes earlier: does it have to be possible at all? Whoever offers a function to others, an *API* in the language of the trade (more on it in chapter @networking), decides that for all its callers. Five rules help:

1. **Return an empty list, not null.** "No hits" is a list with nothing in it, and a loop over it simply runs zero times. The coding standard for safe Java from Carnegie Mellon University recommends this too, because callers forget the check [9].
2. **Say "perhaps" only where nothing is normal.** An empty folder has no latest note, and that is no fault. A file that cannot be read *is* one, so return an error that says why, as in chapter @files-and-errors.
3. **Do not accept null.** A function that needs a date asks for a date. Then the check stands once, where the value comes in, and not in every function below.
4. **Give "nothing" one meaning.** If `None` can mean "not found", "not loaded yet" and "no permission", the caller has to guess. Three reasons are three cases of a sum type.
5. **Make the case hard to overlook.** An optional type does that, and in Go a second result. Where the language has neither, use the name, as you will see below.

Rules 1 and 3 together look like this. `days_left` insists on a `date`, and the only check is in the function that reads the notes:

```python {file=upcoming.py}
def days_left(day: date, today: date) -> int:
    return (day - today).days


def upcoming(notes: list[str], today: date) -> list[str]:
    lines = []
    for note in notes:
        day = date_of(note)
        if day is not None and day >= today:
            lines.append(f"in {days_left(day, today)} days: {note[11:]}")
    return lines
```

Take the check out, and mypy refuses to hand the `date | None` on to `days_left`. With no notes at all, `upcoming` returns `[]`, and whoever prints the lines needs no special case.

Here is rule 5 in Go, which has no optional type. The function returns the note and says beside it whether there is one:

```go {file=latest.go}
func latest(notes []Note) (Note, bool) {
	if len(notes) == 0 {
		return Note{}, false
	}
	return notes[len(notes)-1], true
}
```

Whoever writes `note := latest(notes)` learns from the compiler that two values come back. The second one can still be thrown away with `_`, but that has to be written down, where a reviewer sees it.

### When the language has no word for it: call it "maybe"

C has neither an optional type nor a second result, and Python without hints does not tell you either. There you can put the warning into the name. A prefix such as `maybe` reminds the caller, and you too in half a year:

```c {file=maybe.c}
// The latest note, or NULL if there is none.
const char *maybe_latest(const char *notes[], int count) {
    if (count == 0) {
        return NULL;
    }
    return notes[count - 1];
}
```

Give the variable the same prefix, and it warns at every place where it is used:

```c {file=maybe.c}
        const char *maybe_note = maybe_latest(notes, count);
        if (maybe_note != NULL) {
            printf("%s\n", maybe_note);
```

Now `printf("%s\n", maybe_note)` without the `if` looks wrong at first sight, to you, to a reviewer and to an AI that continues your code. After the check, you can store the value under the name `note`, and the "maybe" is gone. The library of Kotlin does something similar: `lastOrNull`, which you saw above, has a sister called `last` that throws an exception if the list is empty.

The price: only people read names. No compiler complains if somebody leaves the check out, or if a function learns to return `NULL` one day and keeps its old name. So the prefix works only if *all* such functions have it, because then a name without it is a promise as well. Chapter @teams shows a program of a few lines that checks this. And where the type already says it, as in Rust, Kotlin or Python with mypy, leave the prefix out. It would say the same thing twice.

Do these rules make programs more stable? They remove one kind of crash, or move it to a place where you see it before the start. They do not decide *what* should happen when something is missing. That was the other half of the trouble at Google: when a check itself fails, should the service refuse everything, or let requests pass? Google chose the second for the future [8]. For a login, it would be the wrong answer. No compiler knows that.

## Generics: one function for many types

You need the largest number in a list, and then the word that comes last in the alphabet. The steps are the same, only the types differ. Two copies of a function are one too many, because someday you will repair only one of them.

A **generic type** has a gap for another type. You have met many: `Vec<String>`, `Option<&Note>`, `list[str]`. A function can have such a gap too:

```rust {file=largest.rs}
fn largest<T: Ord>(items: &[T]) -> Option<&T> {
    let mut best = items.first()?;
    for item in items {
        if item > best {
            best = item;
        }
    }
    Some(best)
}

fn main() {
    println!("{:?}", largest(&[35, 240, 19]));
    println!("{:?}", largest(&["bins", "terrace", "hedge"]));
}
```

`<T: Ord>` declares the gap and calls it `T`. Read the first line like this: for any type `T` whose values can be ordered, take a list of `T` and return perhaps one `T`. The `?` works for `Option` as it does for `Result`: with an empty list, the function returns `None` at once. The output is `Some(240)` and `Some("terrace")`.

Delete `: Ord`, and the compiler objects to the `>`: ``binary operation `>` cannot be applied to type `&T` ``. It checks the function for *every* possible `T`, and not every type can be ordered. Which of two notes is larger?

In Python, the gap stands in square brackets:

```python {file=first.py}
def first[T](items: list[T]) -> T | None:
    if len(items) == 0:
        return None
    return items[0]
```

You may ask why Python needs this, since `first` works with any list even without hints. It is for the caller. What goes in comes out: from a `list[int]` you get an `int` or nothing. If the program then calls `price.upper()`, mypy says `"int" has no attribute "upper"`. Without the `T`, that knowledge would be lost on the way through the function.

Go writes `func First[T any](items []T)`. Do not make a function generic because it might come in handy one day. With the second type that needs it, you know where the gap belongs.

## Interfaces and traits: shared behavior

`Ord` was a first example of a type described by what it *can do*. The poster printer needs something similar for labels. It does not care whether it gets a note or a document, as long as the thing can say what to print on its label.

A list of operations that a type must offer is an **interface**. This is how Go writes it:

```go {file=label.go}
type Labeler interface {
	Label() string
}

type Note struct {
	Title, Date string
}

func (n Note) Label() string {
	return n.Title + " (" + n.Date + ")"
}
```

The brackets in front of `Label` say to which type the function belongs. Such a function is called a *method*, and you call it with a dot: `note.Label()`. `Document` has a `Label` of its own, which returns only the title. This function accepts both, and every type that somebody will write next year:

```go {file=label.go}
func printLabel(item Labeler) {
	fmt.Println("[", item.Label(), "]")
}
```

```console {os=all}
$ go run label.go
[ Bins (2026-08-30) ]
[ Lease ]
```

Search `Note` for a word about `Labeler`, and you will not find one. In Go, a type fits an interface as soon as it has the right methods. This is **structural typing**: only the shape counts.

In Rust, the counterpart is a **trait**, and there the shape is not enough. A type has to declare that it fits:

```rust {file=label.rs}
trait Label {
    fn label(&self) -> String;
}

impl Label for Note {
    fn label(&self) -> String {
        format!("{} ({})", self.title, self.date)
    }
}
```

`impl Label for Note` is the declaration, and `self` is the note itself. The function that uses it has a gap with a condition, as in [the last section](#generics-one-function-for-many-types):

```rust {file=label.rs}
fn print_label<T: Label>(item: &T) {
    println!("[ {} ]", item.label());
}
```

The output is the same as in Go. The difference shows when a name fits by accident. A door has a `Close()` and a bank account has one too, and Go will accept either where something is to be closed. Rust wants to be told. On the other hand, Go lets you write an interface for types that you did not write and cannot change, without asking anybody.

| | Go: interface | Rust: trait | Python with mypy: `Protocol` |
|---|---|---|---|
| A type fits when | it has the methods | it says `impl ... for` | it has the methods and fields |
| Checked | before the start | before the start | by mypy |
| Good at | types from other people | no accidental fit | code that worked without types |

Python without hints lives by the same idea as Go, only it finds out during the run: call `label()`, and see whether it is there. `label.py` in the repository shows a protocol. For Aimee, we will not need one yet.

## Make wrong states impossible

You can use types only to describe what you have. You can also choose them so that what must not exist cannot be written down. A date type without a thirtieth of February is one example, an enum without a seventh case is another.

### Aimee gets types of its own

Until now, everything in Aimee is a string: name, title, text, search word. Save this as `model.py`:

```python {file=model.py}
@dataclass(frozen=True)
class Note:
    name: str
    date: datetime.date
    title: str
    text: str


@dataclass(frozen=True)
class Document:
    name: str
    title: str
    text: str
```

Above it stand `import datetime` and `from dataclasses import dataclass`. A *dataclass* is Python's way to write a record with types. `class` makes a new type, a word that chapter @styles explains fully. `frozen=True` forbids changing a field later, so nobody can swap the date of a finished note.

A note always has a date. A lease or a manual has none, so it is a `Document`. The alternative would be one type with a date that is sometimes `None`, and then every line that uses it would have to ask. Here the question is asked once, in `notes.py`:

```python {file=notes.py}
def entry_of(name: str, text: str) -> Note | Document:
    # A file whose name begins with a date is a note, every other one a document.
    day = date_of(name)
    if day is None:
        return Document(name, title_of(text), text)
    return Note(name, day, title_of(text), text)
```

This is the pattern to remember: at the border of the program, turn loose text into a type that is right by construction. Behind the border, nobody has to check again. `aimee.py list` now prints what this function returns:

```python {file=aimee.py}
def line_for(entry: Note | Document) -> str:
    match entry:
        case Note():
            return f"{entry.name}: {entry.title}"
        case Document():
            return f"{entry.name}: {entry.title} (document)"
```

The loop in the case `["list"]` calls `print(number, line_for(entry_of(name, text)))`. A file `lease.txt` then appears as `lease.txt: Lease (document)`.

The third type is the hit of a search. Later in the book, an AI model will answer from such hits, and an answer that cannot say where it comes from is worthless. So a hit without a source must not exist:

```python {file=model.py}
@dataclass(frozen=True)
class Hit:
    source: str
    score: float
    excerpt: str

    def __post_init__(self) -> None:
        if self.source.strip() == "":
            raise ValueError("a hit needs a source")
```

If you leave the source out, mypy says `Missing positional argument "source" in call to "Hit"`, and Python refuses as well. An *empty* source is a string like any other, and no type hint can see it. For this there is `__post_init__`, which Python calls directly after filling the fields. It checks during the run, but it sits at the only entrance.

In `aimee.py`, a function of its own now does the searching:

```python {file=aimee.py}
def search(notes: dict[str, str], index: dict[str, set[str]], words: list[str]) -> list[Hit]:
    hits = []
    for name in sorted(lookup(index, words)):
        # The score is only the number of times that the words occur.
        found = split(notes[name])
        score = 0.0
        for word in words:
            score += found.count(word)
        hits.append(Hit(source=name, score=score, excerpt=title_of(notes[name])))
    return hits
```

`dict[str, set[str]]` reads as "a map from strings to sets of strings". The excerpt is the title for now, and nobody uses the score yet. In the case `["search", *words]`, the last lines become:

```python {file=aimee.py}
            hits = search(notes, build(notes), wanted)
            for hit in hits:
                print(f"{hit.source}: {hit.excerpt}")
            print("Found:", len(hits))
```

Then give every other function its hints: `split(text: str) -> list[str]`, `save(path: Path, text: str) -> None`, and so on. An empty map needs one too, `index: dict[str, set[str]] = {}`, because mypy cannot guess what will go in. The complete files are in the folder `types` of the repository. One command checks `aimee.py` and everything it imports:

```console {os=all}
$ mypy --strict aimee.py
Success: no issues found in 1 source file
$ python3 aimee.py --notes collection search terrace
2026-01-25-winter-terrace.txt: Terrace in winter
2026-05-23-terrace-boards.txt: Terrace boards
2026-06-11-roof-cafe.txt: Café on the roof
Found: 3
```

The search answers as before. And the counter-check? Chapter @data-structures ended with a trap: a string in place of the list of words found nothing, without an error. Write `"terrace"` instead of `wanted` in the call, and ask again:

```console {os=all}
$ mypy --strict aimee.py
aimee.py:87: error: Argument 3 to "search" has incompatible type "str"; expected "list[str]"  [arg-type]
Found 1 error in 1 file (checked 1 source file)
```

The comment has become a rule. Put `wanted` back.

### Text is not a command

In part II, Aimee shows notes on a web page. A page is written in HTML, where a `<` begins an instruction to the browser. A note may contain a `<` as well, and if it gets onto the page unchanged, the browser obeys the note. Whoever wrote the note then gives orders on your page. The protection is to *escape* the text, to write `&lt;` for each `<`, so that the browser shows the character.

The hard part is never forgetting it, since escaped and raw text are both strings. So do not make them both strings:

```rust {file=page.rs}
mod page {
    pub struct Html(String);

    pub fn escape(text: &str) -> Html {
        Html(text.replace('&', "&amp;").replace('<', "&lt;").replace('>', "&gt;"))
    }

    pub fn show(part: &Html) {
        println!("<p>{}</p>", part.0);
    }
}
```

`Html` is a struct with one field without a name, reached with `.0`. `mod` puts a wall around the three, and `pub` lets through what may be used outside. The field has no `pub`. So outside the wall, `escape` is the only way to get an `Html`, and `show` takes nothing else. For the title `Bins <b>today</b>`, `page::show(&page::escape(title))` prints:

```text
<p>Bins &lt;b&gt;today&lt;/b&gt;</p>
```

Now forget it: `page::show(title)` is refused with ``expected `&Html`, found `&str` ``. Try to cheat with `page::Html(title.to_string())`, and you read ``tuple struct constructor `Html` is private``. Forgetting has become a message at your desk.

This pattern, a thin type around another one, works wherever text could be taken for a command, in databases and on the command line too. Which receivers there are, and what protects each, is the subject of the chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book.

### What types do not find

`Hit(source=title, score=score, excerpt=name)` passes every check in Aimee, because title and name are both strings. A score that is added up wrongly is still a `float`. You could go on and give each string a type of its own, and at some point you would write more types than program. Spend the effort where a mix-up is likely or expensive. Units of measurement are such a place: two of them were mixed up, and NASA lost a spacecraft (chapter @operations).

> **Remember:** A type check proves that the pieces fit together. It does not prove that you have built the right thing. For that you still predict, run and look.

## Exercise: one typo, three languages

### Part A: predict (10 minutes)

`typo.py`, `typo.go` and `typo.rs` from the repository print the title of a note and cut it off if it is longer than 20 characters. This is the heart of the Python version:

```python {file=typo.py}
def show(note):
    if len(note.title) > 20:
        print(note.title[:20] + "...")
    else:
        print(note.title)
```

You will write `titel` for `title` in the line with the `"..."`, in all three. When will each language notice? Fill in the table before you touch anything:

| | While writing, in the editor | Before the start | At the user's desk |
|---|---|---|---|
| Python | | | |
| Python with mypy | | | |
| Go | | | |
| Rust | | | |

### Part B: make the typo (25 minutes)

1. Put the typo into the three files. In Go, the field is called `Title`, so write `Titel`.
2. Run each with the title `Bins`, then with `"Where the spare key is hidden"`.
3. Run `mypy typo.py`, without `--strict`. Is the answer the one you predicted? Find out what is going on, and change one line so that mypy finds the typo.
4. If your editor marks mistakes, look at which of the three it marks before you save.

### Part C: a parcel that contradicts itself (30 minutes)

A program for parcels has this struct:

```rust
struct Parcel {
    delivered: bool,
    signed_by: Option<String>,
    neighbor: Option<String>,
}
```

A parcel is on its way, or it was delivered and signed for, or it is with a neighbor. Write down three states that this struct allows and that make no sense. Then design a type that allows only the three real ones, and a function `message` that returns a sentence for each. Prove with the compiler that one of your nonsensical states can no longer be written.

<details>
<summary>Hints for the solution</summary>

**Part B.** Python prints `Bins` as if nothing were wrong, and stops with the long title: `'Note' object has no attribute 'titel'`. So it depends on the title whether anybody notices, and the first long title may come from a user in March. Go (`note.Titel undefined`) and Rust (``no field `titel` ``) refuse to build at all, also for `Bins`.

mypy says `Success`. The function `show` has no hints, and without `--strict` mypy does not look inside such functions. With `def show(note: Note) -> None:` it reports `"Note" has no attribute "titel"; maybe "title"?`. `mypy --strict` would have told you that hints are missing. A "Success" is worth only as much as what was checked.

What an editor shows depends on the editor. Many use the compiler or a type checker in the background, and then they can mark the typo while you write.

**Part C.** Nonsense that the struct allows: delivered without a signature, not delivered but signed for, with a neighbor and signed for at the same time. Two answers for `bool` and two for each `Option` make eight combinations, and three are wanted. One solution:

```rust {file=parcel.rs}
enum Parcel {
    OnTheWay,
    Delivered { signed_by: String },
    WithNeighbor { name: String },
}
```

There is no `bool` left. The state is the case itself, and each case has only the data that belongs to it. So `message` has nothing to check:

```rust {file=parcel.rs}
fn message(parcel: &Parcel) -> String {
    match parcel {
        Parcel::OnTheWay => "Your parcel is on the way.".to_string(),
        Parcel::Delivered { signed_by } => format!("Delivered, signed by {signed_by}."),
        Parcel::WithNeighbor { name } => format!("Please ring at {name}'s door."),
    }
}
```

</details>

### How to check your solution

- Your table has a cross in each row, and you have seen the message that belongs to it.
- With the typo repaired, all three programs print `Where the spare key ...` for the long title.
- For the parcel, `Parcel::Delivered {}` does not compile, and the message names the missing field. Counter-check: with a `signed_by`, it does.
- Remove one case from your `match`. If the compiler does not complain, there is a `_ =>` in it that swallows everything new.

## Summary

- A type is a set of values with their operations. Two values of the same type can be swapped without anybody noticing.
- Static or dynamic says when types are checked. Strong or weak says what happens if they do not fit.
- With type inference, the compiler works out what you leave out. The types are there all the same.
- A sum type is one of several cases, and `match` makes sure that you answer for all of them. `Option` is one of them and replaces null.
- Null belongs to every reference type and shows in none. An optional type says where a value may be missing. Good functions need it rarely: they return empty lists, ask for what they need, and check once, at the border. Where the type cannot say it, a prefix such as `maybe` in the name can.
- A generic type has a gap for another type. An interface or trait says what a type must be able to do.
- Turn loose text into fitting types at the border, and choose the types so that nonsense cannot be written.

Of the forty posters, thirty-nine were thrown away. One is still hanging, by popular request. The party began at three, and several guests asked to be introduced to 2026-07-18.

### Review questions

1. In Python, `"35" + 1` ends with an error. Somebody concludes that Python is statically typed. What do you answer?
2. In Rust, you write `let mut words = Vec::new();` without a type. Is `words` dynamically typed?
3. A function returns the string `""` if it finds no address. What is the disadvantage compared with `str | None`?
4. You add a case to an enum, and the compiler reports twelve places. Is this good or bad news?
5. A type in Go fits an interface that its author has never heard of. How is that possible, and what does Rust do differently?
6. An AI has written 300 lines of Python. `mypy` says `Success`. What do you check next?

<details>
<summary>Answers</summary>

1. The error shows strong typing: Python does not convert silently. But it came when the line ran, so the typing is dynamic.
2. No. The compiler works out the type from the first use, and it is fixed before the program runs.
3. `""` is an ordinary string, so a caller who forgets the case goes on with an empty address. With `str | None`, the type checker insists on an answer.
4. Good news. These are the places that did not know the new case, and you have found them without running anything.
5. Go looks only at the methods, which is structural typing. In Rust, `impl ... for` has to state it.
6. Whether the functions have hints at all, best with `--strict`. After that, whether the program does the right thing, by running it with inputs for which you know the answer.

</details>

### New terms

type, type system, static typing, dynamic typing, strong typing, weak typing, type inference, enumeration, sum type, null, optional type, generic type, interface, structural typing, trait. Short explanations are in the glossary (chapter @glossary).

### What comes next

Every `Hit` carries a score, and Aimee ignores it: the hits still come in the order of their file names. With three hits, you find the best one yourself. With three hundred, you want it at the top, and quickly. Chapter @algorithms is about such procedures, and about how to tell in advance which of them will still be fast with a hundred times as many notes.

## Sources {-}

1. Python documentation, "typing: Support for type hints", <https://docs.python.org/3/library/typing.html>
2. mypy documentation, "Getting started", <https://mypy.readthedocs.io/en/stable/getting_started.html>
3. Glenn G. Chappell: "A Primer on Type Systems", University of Alaska Fairbanks, 2026, <https://www.cs.uaf.edu/~chappell/class/2026_spr/cs331/read/types_primer.html>
4. Robin Milner: "A Theory of Type Polymorphism in Programming", Journal of Computer and System Sciences 17, 1978, <https://prl.khoury.northeastern.edu/img/m-jcss-1978.pdf>
5. Go documentation, "Frequently Asked Questions", "Why does Go not have variant types?", <https://go.dev/doc/faq#variant_types>
6. Tony Hoare: "Null References: The Billion Dollar Mistake", talk at QCon London, 2009, announcement <https://qconlondon.com/london-2009/qconlondon.com/london-2009/presentation/Null%2BReferences_%2BThe%2BBillion%2BDollar%2BMistake.html>, recording <https://www.infoq.com/presentations/Null-References-The-Billion-Dollar-Mistake-Tony-Hoare/>
7. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Defining an Enum", which quotes Hoare's talk, <https://doc.rust-lang.org/book/ch06-01-defining-an-enum.html>
8. Google Cloud: incident report on the outage of 12 June 2025, <https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW>
9. SEI CERT Oracle Coding Standard for Java, recommendation MET55-J, <https://cmu-sei.github.io/secure-coding-standards/sei-cert-oracle-coding-standard-for-java/recommendations/methods-met/met55-j>
10. Kotlin documentation, "Null safety", <https://kotlinlang.org/docs/null-safety.html>, read in the source text at <https://github.com/JetBrains/kotlin-web-site>

The summer party, its posters and all notes are invented.
