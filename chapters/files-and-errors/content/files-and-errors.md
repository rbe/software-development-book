# Files and errors: what can go wrong

**Learning goal:** After this chapter you can read and write files so that nothing is lost when something fails, and so that the message helps the person who reads it.

**Prerequisites:** chapter @numbers-and-text. You need your folder `aimee` with `aimee.py`, `text.py` and the file `guests.txt`. Go and Rust are needed only in their two sections, [Go](#errors-as-values-in-go) and [Rust](#result-in-rust), and Go in part D of the exercise.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8 and Rust 1.93.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. The steps for installing and typing there are taken from the manuals, and nobody has followed them by hand. A real power failure was not tried out either: the programs were stopped without warning instead. State: December 2026.

## Half a file: when writing is interrupted

You have cleaned up your papers, and everything from the blue folder is in a green one now. Many of your notes say "blue folder", so you write a small program that corrects them. The laptop stands on the kitchen table. Its battery gave up two years ago, but it has a cable. The robot vacuum cleaner finds the cable, eats it, and pulls.

The screen goes black at line 4 of 8. What is in `notes.txt` now?

Try it without the vacuum cleaner. Put your own notes aside with `mv notes.txt my-notes.txt`, and copy `notes.txt` and `change.py` from the folder `files-and-errors` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into your folder. The program is short:

```python {file=change.py}
# FAULTY on purpose: overwrites the only copy of the notes.
import sys
import time

old, new = sys.argv[1:]
with open("notes.txt", encoding="utf-8") as file:
    notes = file.readlines()

with open("notes.txt", "w", encoding="utf-8") as file:
    for number, note in enumerate(notes, start=1):
        file.write(note.replace(old, new))
        print("Line", number)
        time.sleep(1)
```

`readlines` puts all lines into a list. Then the program writes them back, one by one, with the new text in place of the old one. `time.sleep(1)` waits a second after each line, which gives you time to play the vacuum cleaner.

First make a copy, because this will end badly. `cp` copies a file. Then start the program, and press Ctrl and C when `Line 4` appears:

```console {os=all}
$ cp notes.txt copy.txt
$ python3 change.py blue green
Line 1
Line 2
Line 3
Line 4
^CTraceback (most recent call last):
  File "/home/you/aimee/change.py", line 13, in <module>
    time.sleep(1)
    ~~~~~~~~~~^^^
KeyboardInterrupt
$ cat notes.txt
The bike lock code is in the green folder.
2026-05-04 Müller repairs the stove on Thursday, 14 May.
2026-03-02 Café by the station: closed on Monday.
2026-05-11 Müller called: comes on Wednesday, not Thursday!
```

Half of the notes are gone, and the four that remain look perfectly healthy. If you did not know that there were eight, you would not miss anything. Bring the old state back with `cp copy.txt notes.txt`.

And this was the gentle version. Python noticed the Ctrl and C and still had time to put things in order. A power failure gives nobody time, and you will try that in the exercise. Write down now what you expect to find in the file.

The program is correct. Leave it alone, and it does what it should. So a test run on your desk will not show you this kind of fault. Nobody else has a copy to help you out either. And whoever writes the program, an AI above all, tends to write the smooth path, on which every file exists and every disk has room. The question "And what if it stops here?" has to come from you.

This chapter puts that question to every line that touches a file. At the end, Aimee keeps each note in a file of its own, copes with a damaged one, and never leaves half a note behind.

## Paths and folders

A **path** says where a file or a folder is. It names the folders on the way, one after the other, and between them stands a `/`. Windows writes a `\` there, and Python accepts the `/` on Windows too.

| Path | Where it leads |
|---|---|
| `/home/you/aimee/notes.txt` | begins with `/`, so it starts at the top of the whole system. This is an *absolute* path. On Windows it begins with a drive, `C:\Users\you\aimee\notes.txt` |
| `notes.txt`, `notes/tea.txt` | starts in the folder in which you are. This is a *relative* path |
| `../notes.txt` | goes up one folder first |
| `./title` | `.` is the folder in which you are |

The relative path has a trap in it. "The folder in which you are" is the folder where you *started* the program, and not the one in which the program lies. If you go up one folder and start Aimee with `python3 aimee/aimee.py list`, it will look for your notes in the wrong place, although you did not change a letter.

### The collection

For trying things out you need more than eight notes, and it is better if they are not yours. The book has a collection: forty invented notes from an invented year. Later chapters use it for every search, so that your results can be compared with the text.

You find it as the folder `collection` in the repository [software-development-examples](https://github.com/rbe/software-development-examples), beside the folders of the chapters. If you have not downloaded the whole repository yet, do it now: on its page, the button "Code" has the entry "Download ZIP". Unpack the file, and copy the folder `collection` into your folder `aimee`. Then look inside:

```console {os=all}
$ ls collection
2026-01-06-heating.txt
2026-01-11-soup-recipe.md
...
2026-08-30-bins.txt
questions.tsv
```

Every note is a file. Its name begins with the date, so the names in alphabetical order are also in the order of time. The first line is the title, then come an empty line and the text. `.md` stands for Markdown, plain text with a few signs for headings and lists. `questions.tsv` is not a note. It will test the search in chapter @first-tests.

### Paths in Python

The standard library has a type of its own for paths [1]:

```python
>>> from pathlib import Path
>>> folder = Path("collection")
>>> path = folder / "2026-08-30-bins.txt"
>>> path.name, path.suffix
('2026-08-30-bins.txt', '.txt')
>>> path.exists()
True
>>> path.resolve()
PosixPath('/home/you/aimee/collection/2026-08-30-bins.txt')
```

The `/` between a `Path` and a string joins them. `resolve` shows the absolute path. It is the first thing to print when a program insists that a file is not there and you can see it. (On Windows, the answer begins with `WindowsPath`.)

A `Path` is only a name, and making one creates nothing. Systems disagree about small and capital letters: for Linux, `Bins.txt` and `bins.txt` are two files, for Windows they are normally one [2]. So never let two files differ only in that, and write a name as it is stored.

## Reading and writing files

You have used `open` since [the first chapter](#chapter-first-program). The second argument, the *mode*, decides what happens to a file that already exists [3]:

| Mode | Meaning | File exists | File is missing |
|---|---|---|---|
| `"r"`, or nothing | read | is read | error |
| `"w"` | write | **is emptied at once** | is created |
| `"a"` | append | stays, new text goes to the end | is created |
| `"x"` | create | error | is created |

The word in bold is the first half of the disaster in the kitchen. `"w"` empties the file when it is *opened*, long before the first new line is written. From that moment until the end, the only complete version of your notes is in the memory of the program. If the program ends, so do the notes.

`"x"` is the careful relative of `"w"`. It refuses to touch a file that is there:

```python
>>> file = open("notes.txt", "x", encoding="utf-8")
FileExistsError: [Errno 17] File exists: 'notes.txt'
```

### Written is not yet stored

The second half of the disaster is easier to miss. Predict what the third line shows:

```python
>>> file = open("try.txt", "w", encoding="utf-8")
>>> file.write("Milk\n")
5
>>> open("try.txt", encoding="utf-8").read()
''
>>> file.close()
>>> open("try.txt", encoding="utf-8").read()
'Milk\n'
```

`write` reported five characters, and the file was empty. Going to the disk for every word would be slow, so Python collects the text in memory first, in a *buffer*, and writes it when there is enough of it or when the file is closed.

This is why the files in this book are opened with `with`. It closes the file at the end of its block, also when the block ends with an error [4]. In the kitchen experiment, Ctrl and C raised such an error, `with` closed the file, and the four lines in the buffer were saved. A power failure closes nothing.

For a small file, there is a shorter way to read everything at once. It opens, reads and closes:

```python
>>> path.read_text(encoding="utf-8")
'Bins\n\nBin day is Thursday now. Paper every second week.\n'
```

The opposite, `write_text`, is just as short, and it does the same as `"w"`: empty first, then write. [The last section of this chapter](#replace-a-file-safely) shows what to take in its place.

## Exceptions in Python

Two debts from earlier chapters are still open. A price such as `35 euros` ended the savings program with a `ValueError`. And whoever closes the input, with Ctrl and D or on Windows with Ctrl and Z and Enter, gets an `EOFError`. Here is a program that has both problems at the same place. Save it as `ask.py`:

```python
def ask_price():
    while True:
        answer = input("Price in euros: ")
        return int(answer)


price = ask_price()
print("Price:", price)
```

An **exception** is Python's way of reporting that a step could not be done. It interrupts the normal course of the program. Python leaves the current line and looks for a place that has said it can deal with this kind of exception. If there is none, the program ends with the traceback that you know.

You announce such a place with `try` and `except`. Put them into the function, and `import sys` with a comment at the top:

```python {file=ask.py}
def ask_price():
    while True:
        answer = input("Price in euros: ")
        try:
            return int(answer)
        except ValueError:
            print("Please type a whole number, such as 240.")
```

Python tries the lines below `try`. If one of them raises a `ValueError`, it continues below `except ValueError`. If none does, the `except` block is skipped. Here a good answer leaves the loop with `return`. After a bad one, the loop asks again:

```console {os=all}
$ python3 ask.py
Price in euros: 35 euros
Please type a whole number, such as 240.
Price in euros: 240
Price: 240
```

The 30th of February from [the last chapter](#chapter-numbers-and-text) is the same case. `date.fromisoformat("2026-02-30")` raises a `ValueError`, and with `except ValueError` you can ask for another date.

### On the way up

Now start it again and end the input with Ctrl and D, or on Windows with Ctrl and Z and Enter:

```console {os=all}
$ python3 ask.py
Price in euros: Traceback (most recent call last):
  File "/home/you/aimee/ask.py", line 14, in <module>
    price = ask_price()
  File "/home/you/aimee/ask.py", line 7, in ask_price
    answer = input("Price in euros: ")
EOFError
```

`input` had nothing left to read and raised an `EOFError` [5]. In `ask_price`, nobody feels responsible for that: the `except` there names only the `ValueError`. So the exception leaves the function and appears at the place of the call, in line 14. Nobody there either, so the program ends. The traceback shows this way, from the outermost call to the place where it happened.

This wandering from the called function to its caller is **error propagation**. It is useful, because a function does not have to know what should happen. `ask_price` can repeat a question, but with a closed input that would help nobody. The caller can decide:

```python {file=ask.py}
try:
    price = ask_price()
except EOFError:
    sys.exit("\nNo price, nothing to calculate.")
print("Price:", price)
```

The `\n` ends the line in which the question still stands. Now the same Ctrl and D gives one sentence that everybody understands.

### Catch by name

Exceptions have families. These are the ones that you meet when you work with files [5]:

| Exception | When | Belongs to |
|---|---|---|
| `FileNotFoundError` | the path leads nowhere | `OSError` |
| `PermissionError` | you are not allowed to | `OSError` |
| `FileExistsError` | mode `"x"`, and the file is there | `OSError` |
| `OSError` | anything else the system refuses, such as a full disk | `Exception` |
| `UnicodeDecodeError` | the bytes are not in this encoding | `ValueError` |
| `KeyboardInterrupt` | somebody pressed Ctrl and C | not to `Exception`, on purpose |

`except OSError` catches the whole family, `except FileNotFoundError` only this one member. If you write several `except` blocks below each other, the first one that fits is taken, so the narrow ones belong on top.

The widest net is `except Exception`, and it is a bad idea. This function has a fault. Can you see it?

```python
def title(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.readlin().strip()
    except Exception:
        return ""
```

It says `readlin`, not `readline`. Without the `try`, the first start would tell you so. With it, the function returns an empty title for every file, forever, and you search for the reason in your files. The net was made for missing files and caught your own typing error.

The repaired version names what can really happen to a file. This is `title.py`, which prints the first line of every file that you name. It needs `import sys` at the top:

```python {file=title.py}
def title(path):
    with open(path, encoding="utf-8") as file:
        return file.readline().strip()


for path in sys.argv[1:]:
    try:
        print(title(path))
    except (OSError, UnicodeDecodeError) as error:
        print(f"Skipped: {path}: {error}", file=sys.stderr)
```

Several kinds stand in brackets. `as error` gives the exception a name, and in a string it shows its message. What `sys.stderr` means comes in section @aimee-reads-a-folder. Predict how many of these four files give a title. The second one is the guest list in the old encoding:

```console {os=all}
$ python3 title.py collection/2026-08-30-bins.txt guests.txt nope.txt collection/2026-02-28-tax.txt
Bins
Skipped: guests.txt: 'utf-8' codec can't decode byte 0xeb in position 2: invalid continuation byte
Skipped: nope.txt: [Errno 2] No such file or directory: 'nope.txt'
Tax papers
```

Two failures, and the fourth file still got its turn. Notice where the `try` stands: inside the loop. Around the loop, the first failure would have ended all the work.

> **Remember:** Catch only what you expect, by name, and put as few lines as possible between `try` and `except`. Everything else should be loud.

### Raise one yourself

Your own functions can report in the same way. `parse_price` wants a price in whole euros. `int` refuses `35 euros`, but it has nothing against -5, so the function has to say it:

```python {file=price.py}
class PriceError(ValueError):
    pass


def parse_price(text):
    # Raises ValueError if the text is not a price in whole euros.
    price = int(text)
    if price < 0:
        raise PriceError(f"a price cannot be {price}")
    return price
```

```python
>>> from price import parse_price
>>> parse_price("-5")
price.PriceError: a price cannot be -5
```

`raise` leaves the function at this line, and the exception travels up like any other [6]. The first two lines make a kind of our own: `class` gives it a name, the brackets name its family, and `pass` says that there is nothing to add. (What else a class can do is shown in chapter @styles.) So `except ValueError` catches both failures, and `except PriceError` only this one. If no caller needs the difference, `raise ValueError("...")` is enough.

When do you raise, and when do you return `None`? Raise if the caller cannot go on without the answer. Return `None` if "there is none" is an ordinary answer, such as the newest note in an empty folder. A forgotten exception stops the program at once, whereas a forgotten `None` travels on until some innocent line trips over it.

## Errors as values in Go

Look at the function `title` in Python once more. Nothing in it tells you that it can fail. You have to know. Go was made by people who did not like that. Its makers say that exceptions make the course of a program hard to follow, and that they tempt programmers to treat ordinary errors, such as a file that does not open, as something exceptional [7].

In Go, a function that can fail returns two things: the result and an error. Here is the same task. The complete `title.go` is in the folder of this chapter in the repository, and so is `title.rs` for [the next section](#result-in-rust):

```go {file=title.go}
func title(path string) (string, error) {
	data, err := os.ReadFile(path)
	if err != nil {
		return "", err
	}
	if !utf8.Valid(data) {
		return "", fmt.Errorf("read %s: not UTF-8", path)
	}
	first, _, _ := strings.Cut(string(data), "\n")
	return strings.TrimSpace(first), nil
}
```

The first line already says it: `(string, error)`. An **error value** is an ordinary value that describes what went wrong. `nil` means that there is none. You can store it, compare it, or hand it on with `return`, and it never jumps anywhere by itself. Rob Pike, one of the makers of Go, summed it up in the title of an article in 2015: "Errors are values" [8].

`os.ReadFile` reads bytes and does not care about encodings, so the function checks that itself. With `fmt.Errorf` it makes an error of its own. `strings.Cut` cuts at the first line break. It returns three things, and we need one.

The caller has the same shape again, ask and check:

```go {file=title.go}
	for _, path := range os.Args[1:] {
		line, err := title(path)
		if err != nil {
			fmt.Fprintln(os.Stderr, "Skipped:", err)
			continue
		}
		fmt.Println(line)
	}
```

`continue` goes on with the next round of the loop. The same four files:

```console {os=all}
$ go run title.go collection/2026-08-30-bins.txt guests.txt nope.txt collection/2026-02-28-tax.txt
Bins
Skipped: read guests.txt: not UTF-8
Skipped: open nope.txt: no such file or directory
Tax papers
```

The price is plain to see: three extra lines for every step that can fail. In return, you can follow every way through the function with your finger.

When an error travels through several functions, each one can add what it was doing: `fmt.Errorf("reading the notes: %w", err)`. The `%w` packs the old error into the new one, so that a caller can still ask with `errors.Is(err, fs.ErrNotExist)` whether a missing file was behind it [9].

### What Go lets you overlook

If you receive the error in `err` and never look at it, the program is not built: `declared and not used: err`. The way around it is one character long. Write an underscore, and leave out the check:

```go
		line, _ := title(path)
		fmt.Println(line)
```

For `nope.txt`, this prints an empty line, and that is all. A function whose results you do not take at all, such as `os.Remove("old.txt")` alone on its line, gives no complaint either. In Go code, whoever wrote it, look for `_` in front of `:=` or `=`, and ask each time what is being thrown away.

## Result in Rust

Rust also returns errors as values, but it puts the two into one package:

```rust {file=title.rs}
fn title(path: &str) -> Result<String, io::Error> {
    let text = fs::read_to_string(path)?;
    let first = text.lines().next().unwrap_or("");
    Ok(first.trim().to_string())
}
```

A **result type** is a type whose value is *either* a result *or* an error, never both and never neither. In Rust it is called `Result`. A success is wrapped in `Ok`, an error in `Err`. You know the idea from `Some` and `None`, only that `Err` can say why there is nothing.

The `?` in the second line is short for the three lines in Go. If the step failed, the function returns the error at once. If not, the `?` unwraps the text, and the work goes on [10]. This is error propagation again. In Python it is invisible, in Go it takes three lines, and in Rust it is one character that you can see and search for.

`lines().next()` is the first line, or `None` in an empty file. `unwrap_or("")` puts in an empty text for that case.

To get at the text, the caller has to open the package, and `match` demands an answer for both cases:

```rust {file=title.rs}
        match title(&path) {
            Ok(line) => println!("{line}"),
            Err(error) => eprintln!("Skipped: {path}: {error}"),
        }
```

```console {os="Linux, macOS"}
$ rustc --edition 2024 title.rs
$ ./title collection/2026-08-30-bins.txt guests.txt nope.txt collection/2026-02-28-tax.txt
Bins
Skipped: guests.txt: stream did not contain valid UTF-8
Skipped: nope.txt: No such file or directory (os error 2)
Tax papers
```

### Can you overlook it here?

Let us try. First, use the package as if it were the text:

```rust
    let text = fs::read_to_string("notes.txt");
    println!("{}", text.len());
```

```console {os=all}
$ rustc --edition 2024 forget.rs
error[E0599]: no method named `len` found for enum `Result<T, E>` in the current scope
 --> forget.rs:5:25
  |
5 |     println!("{}", text.len());
  |                         ^^^ method not found in `Result<String, std::io::Error>`
...
```

A text has a length, a package has none. Second, ignore the answer of a function altogether:

```console {os=all}
$ rustc --edition 2024 ignore.rs
warning: unused `Result` that must be used
 --> ignore.rs:4:5
  |
4 |     fs::remove_file("old.txt");
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
...
```

This time it is only a warning, and the program is built. With `let _ =` in front, you declare that you mean it.

The third way is `unwrap()`. It takes the text out and stops the whole program with a panic if there is none. In a short experiment that is fine. The Rust book advises a `Result` wherever a failure is to be expected [11], as with a missing file. Read `unwrap` in finished code as "I am sure", and ask for the reason.

| | Python | Go | Rust |
|---|---|---|---|
| An error is | an exception that jumps | a second return value | one of two contents of a `Result` |
| Can you see at the first line of the function that it may fail? | no | yes | yes |
| Pass it on | do nothing | `if err != nil { return ..., err }` | `?` |
| If you forget it | the program stops, loudly | it goes on with an empty value | not built, or a warning |

None of the three finds out for you what *should* happen. That is [the next section](#handle-an-error-or-pass-it-on).

## Handle an error or pass it on

Before the question of who takes care of an error, there is another one: is it an error of the world or an error of the program?

| | Expected failure | Programming mistake |
|---|---|---|
| Examples | file missing, disk full, wrong encoding, somebody types `35 euros` | misspelled name, index beyond the list, `None` where a list should be |
| Whose fault? | nobody's, it happens | yours, or that of the AI |
| What helps | handle it: ask again, skip, explain | repair the program |
| What the user should see | a sentence | the traceback, for the person who repairs it |

The program with `readlin` treated a mistake of the second kind like one of the first. Researchers looked at 198 failures that users of five large systems for storing and processing data had reported. Of the catastrophic ones, 92 percent went back to an error that the software had noticed correctly and then handled wrongly. In a quarter of the catastrophes, the program had simply ignored the error, or had written it into a log and gone on [12].

For expected failures, one question decides: **does this function know what to do?** If yes, it handles the error. If not, it passes it on to its caller, who knows more. At the top is `main`, the last one who can say something sensible to the person at the screen.

### Let the name say that it can fail

The caller can only decide if they know that there is something to decide. In Go and Rust, the first line of the function tells them. In Python nothing does, so tell them yourself: in a comment, as in `parse_price`, and where it matters, in the name. `maybe_price` stands beside it:

```python {file=price.py}
def maybe_price(text):
    # The price, or None if the text is not a price.
    try:
        return parse_price(text)
    except ValueError:
        return None
```

The prefix `maybe` says: you may get nothing. So whoever writes `price = maybe_price(text)` is reminded to ask before calculating:

```python {file=price.py}
    price = maybe_price(text)
    if price is None:
        print(f"Not a price: {text}", file=sys.stderr)
    else:
        print("Price:", price)
```

```console {os=all}
$ python3 price.py 240 0 "35 euros"
Price: 240
Price: 0
Not a price: 35 euros
```

What would change if the check were `if not price`? The price 0 would be refused, because `0` counts as "no" too. Ask for `None` by name.

Three such prefixes are common:

| Prefix | What it tells the caller | Where you meet it |
|---|---|---|
| `maybe` | the result may be missing | an agreement in your own Python code |
| `try` | it may fail, and you are told by the return value | `try_from` in Rust, which returns a `Result` [13] |
| `must` | if it fails, the program stops | `regexp.MustCompile` in Go, the sister of `Compile`, which returns an error [14] |

Nothing stops a caller who ignores a name. So choose one meaning for each prefix and use it everywhere. In Go and Rust you rarely need `maybe`, because the type already says it. Chapter @types returns to it, and chapter @teams lets a program check that everybody keeps the agreement.

### When in doubt, no

Skipping one file, as `title.py` does, is harmless, as long as the reader learns of it. Now suppose a program asks another one whether a person may open a file, and gets no answer. If the `except` block goes on as if the answer had been yes, a failure has opened the door. The OWASP Top 10, a list of the most serious risks for web applications, has had an entry for this since 2025, "Mishandling of Exceptional Conditions" [15]. The rule against it is short: if you cannot check, refuse. The chapter ["Web Applications and OWASP"](https://github.com/rbe/security-book/blob/main/chapters/owasp/content/owasp.md) of the Security Book goes through the whole list.

## Aimee reads a folder: an option, two outputs, an exit code {#aimee-reads-a-folder}

Now all of this goes into Aimee. The new module is `notes.py`. What should it do with a note that cannot be read? Stopping would be wrong, because one damaged file would block the other thirty-nine. Skipping in silence would be worse, because a search that leaves something out and does not say so is lying. So it goes on *and* reports:

```python {file=notes.py}
def read_folder(folder):
    # Returns the notes as a map from file name to text, and a list of problems.
    notes = {}
    problems = []
    for path in sorted(folder.iterdir()):
        if path.suffix in (".txt", ".md"):
            try:
                notes[path.name] = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as error:
                problems.append(f"{path.name}: {error}")
    return notes, problems
```

`iterdir` delivers a `Path` for everything in the folder, in no particular order, hence the `sorted`. The two endings decide what counts as a note. The function returns two values, and the caller takes them with `notes, problems = read_folder(folder)`. It does not print anything. A module cannot know whether anybody is looking at a screen.

What if the folder itself is missing? Then `iterdir` raises a `FileNotFoundError` outside the `try`, and it goes on to the caller. That is intended. The shorter way to list files, which an AI may well offer you, hides the failure. Try it with a misspelled folder:

```python
>>> from pathlib import Path
>>> list(Path("colection").glob("*.txt"))
[]
```

No error, just an empty list. Aimee would answer `Found: 0`, and you would believe that you never wrote the note. Whenever a program reports "nothing", ask whether it was able to look.

One more function goes below it. The title of a note is its first line:

```python {file=notes.py}
def title_of(text):
    return text.strip().split("\n")[0]
```

### Aimee gets an option

The folder should be `notes`, unless you name another one: `python3 aimee.py --notes collection find terrace`. Words that begin with `--` and change how a command works are called *options*.

In `aimee.py`, the function `main` becomes `run(folder, command)`, and its `match` now looks at `command`. The case for `add` has to wait until [the next section](#replace-a-file-safely), so do not use it until then. The other cases change a little, because a note now has a name:

```python {file=aimee.py}
        case ["list"]:
            # The names begin with the date, so they are already in order.
            for number, (name, text) in enumerate(read_notes(folder).items(), start=1):
                print(number, f"{name}: {title_of(text)}")
```

`enumerate` delivers a number and a pair, and the brackets take the pair apart. `date_of` is no longer needed for sorting. In the case for `find`, only the last lines are new:

```python {file=aimee.py}
            notes = read_notes(folder)
            hits = find(notes, wanted[0])
            for name in hits:
                print(f"{name}: {title_of(notes[name])}")
            print("Found:", len(hits))
```

`find` returns names instead of whole notes, and both it and `count_words` go through a map now:

```python {file=aimee.py}
def find(notes, word):
    wanted = normalize(word)
    hits = []
    for name, text in notes.items():
        if wanted in split(text):
            hits.append(name)
    return hits
```

In `count_words`, the first loop becomes `for text in notes.values():`, and `split(note)` becomes `split(text)`. `values()` delivers only the values of a map. The case for `words` calls `read_notes(folder)`.

At the top, add `from pathlib import Path` and `from notes import read_folder, title_of`. Then replace the old `read_notes` by a small one, which knows what the module does not know, namely where to report:

```python {file=aimee.py}
def read_notes(folder):
    notes, problems = read_folder(folder)
    for problem in problems:
        print("Skipped:", problem, file=sys.stderr)
    return notes
```

### The last one who can say something

What remains is a new `main`. First it finds out which folder is meant:

```python {file=aimee.py}
def main():
    match sys.argv[1:]:
        case ["--notes", name, *command]:
            folder = Path(name)
        case command:
            folder = Path("notes")
```

A name alone after `case` fits everything and keeps it, so without the option, `command` is the whole list. Then `main` runs the command and deals with what the others have passed on:

```python {file=aimee.py}
    try:
        run(folder, command)
    except EOFError:
        sys.exit("\nThe input ended. Nothing was saved.")
    except FileNotFoundError:
        sys.exit(f"I cannot find the folder {folder}. Make it with mkdir, or name another one with --notes.")
    except OSError as error:
        sys.exit(f"That did not work: {error}")
```

A `NameError` is not in this list, and it never should be. If you made a mistake in `run`, you want to see the traceback.

```console {os=all}
$ python3 aimee.py --notes collection find terrace
2026-01-25-winter-terrace.txt: Terrace in winter
2026-05-23-terrace-boards.txt: Terrace boards
2026-06-11-roof-cafe.txt: Café on the roof
Found: 3
$ python3 aimee.py --notes colection find terrace
I cannot find the folder colection. Make it with mkdir, or name another one with --notes.
```

The message says what Aimee wanted, with the name it used, and what you can do. With the name in front of you, the missing `l` is found in a second. Aimee does not create the folder by itself, because then a typing error would turn into an empty folder.

Now the damaged note. Make a second copy of the collection for experiments, and put the old guest list into it:

```console {os=all}
$ cp -r collection practice
$ cp guests.txt practice
$ python3 aimee.py --notes practice find terrace
Skipped: guests.txt: 'utf-8' codec can't decode byte 0xeb in position 2: invalid continuation byte
2026-01-25-winter-terrace.txt: Terrace in winter
...
Found: 3
```

### Two outputs and a number

A program has two ways out for text. *Standard output* is for the result, and `print` writes there. *Standard error* is for messages about the work, and `file=sys.stderr` leads there. On the screen, both look the same. The difference shows when you send the result into a file with `>`:

```console {os=all}
$ python3 aimee.py --notes practice find terrace > hits.txt
Skipped: guests.txt: 'utf-8' codec can't decode byte 0xeb in position 2: invalid continuation byte
```

The hits are in `hits.txt`, and the warning still reaches you.

Besides the text, every program leaves behind a number, the *exit code*. 0 means that all went well, and anything else means that it did not. `sys.exit` with a text writes the text to standard error and sets the code to 1. An exception that nobody catches does the same with its traceback [16]. You can ask for the code of the last command:

```console {os="Linux, macOS"}
$ python3 aimee.py --notes collection find banana
Found: 0
$ echo $?
0
$ python3 aimee.py --notes colection find banana
I cannot find the folder colection. Make it with mkdir, or name another one with --notes.
$ echo $?
1
```

**Windows:** In PowerShell, the number is in `$LASTEXITCODE`.

People read the sentence. Other programs read the number, and so do an AI that runs your program and the automatic tests later in this book. A program that prints "failed" and ends with 0 has told them that all is well.

**Is everything in its place?** `notes.py` holds `read_folder` and `title_of`. In `aimee.py` follow one another `read_notes`, the old `add_note`, the old `date_of`, `find`, `count_words`, `run` and `main`. Then this must come out:

```console {os=all}
$ python3 aimee.py --notes collection words
99 the
25 in
14 is
...
```

If not, compare your files with the finished ones in the folder [`files-and-errors`](https://github.com/rbe/software-development-examples/tree/main/files-and-errors) of the repository. They have the new `add` of [the next section](#replace-a-file-safely) already.

## Replace a file safely

Back to the kitchen. The program destroyed the old version before the new one was finished. So turn the order around: write the new version completely, into another file beside the old one. Only when it is safe on the disk does it take over the name.

![Two sequences over time. Overwriting: dentist.txt is old, then empty, then half written, then new. Replacing: dentist.txt.tmp is half written, then complete, while dentist.txt stays old. At the switch, dentist.txt becomes new, and the temporary file is gone.](../images/safe-replace.svg)
*Figure: Pull the plug at any point. In the upper row, two of the four states are damaged. In the lower one, `dentist.txt` is complete in every state, the old version or the new one.*

All of it depends on the switch in the lower row. An **atomic operation** is one that happens completely or not at all. Nobody can see it half done, and nothing can interrupt it in the middle. Renaming a file is such an operation on Linux and macOS: if the new name is already taken, the file behind it is replaced in one step, and at no moment is the name without a file [17]. The contents are not moved at all. Only the entry in the folder, which says what belongs to this name, is changed.

This goes into `notes.py`, with `import os` at the top:

```python {file=notes.py}
def save(path, text):
    # Write a complete new file beside the old one, then switch in one step.
    temporary = path.with_name(path.name + ".tmp")
    try:
        with open(temporary, "w", encoding="utf-8") as file:
            file.write(text)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary, path)
    finally:
        # After a success, there is nothing left to remove.
        temporary.unlink(missing_ok=True)
```

Every line has a reason:

| Line | Why it is there |
|---|---|
| `with_name(...)` | the second file lies in the same folder. A rename from one disk to another is not possible in one step |
| `.tmp` at the end | Aimee reads only `.txt` and `.md`, so a leftover is never taken for a note |
| `flush()` | empties Python's buffer. Now the operating system has the text |
| `os.fsync(...)` | asks the operating system to bring the text to the disk now. It has a buffer of its own [18] |
| `os.replace(...)` | the switch |

`finally` is new. Its block runs in any case, after a success, after an error, and also when `return` leaves the function [6]. It does not catch the exception, which goes on to the caller afterwards. So `save` cleans up and passes on. It does not know whether to ask again or to give up. `unlink` deletes a file, and `missing_ok=True` says that it is all right if there is none.

If the disk is full, `write` or `flush` fails, the half-written file is deleted, the old note stays untouched, and `main` says `That did not work: ...`. After a power failure, a `.tmp` file may be left over. It does no harm, and the next `save` for this note overwrites it.

### What it costs, and what it does not do

- It needs room for both versions, and `fsync` waits for the disk. For a note, you will not notice. For a million small files, you would.
- The new file is a new file. Special permissions of the old one are lost, and if the name was only a link to another file, the link is replaced and not the file behind it.
- On Windows and macOS, the promise is weaker. Python's manual calls the replacement atomic with a reference to the Unix standard [19], and Go's says that renaming is not atomic outside of Unix [20]. On macOS, the disk may keep the data in a buffer of its own after `fsync` [21]. The order is still right there: the new text is complete before the old one goes.
- It protects against half a file. It does not protect you from a complete file with the wrong content.

If you replace "blue" with "green" in the wrong notes, `save` will store the nonsense very reliably, and a synchronized folder will hand it to all your devices. That is one version in several places. A *backup* is an older version in another place, which your program cannot reach. The chapter ["The Day the Photos Are Gone"](https://github.com/rbe/security-book/blob/main/chapters/photos-gone/content/photos-gone.md) of the Security Book shows how to set one up.

### A file name from foreign text

`add` now has to make a file for each note, and the name should say something. For `Jana likes tulips.` we want `2026-12-28-jana-likes-tulips.txt`, with today's date. Before you use the text of a note in a path, think of a note that begins with `../../`. A `/` in a name is not a character like the others. It leads to another folder. Windows forbids several more, such as `:` and `?` [2].

You know the principle: name what is allowed. Here, those are letters and digits:

```python {file=notes.py}
def new_path(folder, title):
    # Only letters and digits, so that no character of a note leads to another folder.
    plain = ""
    for char in normalize(title):
        if char.isalnum():
            plain += char
        else:
            plain += " "
    name = "-".join(plain.split()[:7])[:60]
```

Everything else becomes a space, `split` cuts there, and `join` puts hyphens between the first seven words. Three of them are the year, the month and the day. The limit of 60 characters is for people who write without spaces, since systems do not accept names of any length. `normalize` comes from `text.py`, so `notes.py` needs `from text import normalize`.

The rest of the function makes sure that nobody is run over:

```python {file=notes.py}
    path = folder / f"{name}.txt"
    number = 2
    while path.exists():
        path = folder / f"{name}-{number}.txt"
        number += 1
    return path
```

`save` replaces an existing file without asking. That is its job. So a *new* note must get a name that is still free. (Between the question and the writing, another program could take the name. With one person at one keyboard, that does not happen. When several people use Aimee in part II, it will.)

Move `date_of` from `aimee.py` to `notes.py`, where the names are made, and call its parameter `text` there. Then complete the imports in `aimee.py`:

```python {file=aimee.py}
import sys
from collections import Counter
from datetime import date
from pathlib import Path

from notes import date_of, new_path, read_folder, save, title_of
from text import normalize, split

USAGE = "Aimee knows these commands: [--notes FOLDER] add TEXT..., list, find WORD, words"
```

The new `add_note` puts today's date in front of the title, unless the note brings its own:

```python {file=aimee.py}
    # The file name begins with the date of the note, or else with today.
    title = note
    if date_of(note) == "":
        title = f"{date.today()} {note}"
    path = new_path(folder, title)
    save(path, note + "\n")
    return path.name
```

The lines above it, with the check for an empty note, stay. Only the first line becomes `def add_note(folder, text):`. The date goes into the file name. The text of the note stays as you typed it.

The case for `add` has one line whose place matters:

```python {file=aimee.py}
        case ["add", *words]:
            # Read first: a missing folder shows before anybody types a note.
            count = len(read_notes(folder))
            if len(words) == 0:
                text = input("What should I remember? ")
            else:
                text = " ".join(words)
            print("Noted in", add_note(folder, text))
            print("Notes so far:", count + 1)
```

If Aimee noticed the missing folder only while saving, you would have typed your note for nothing.

```console {os=all}
$ python3 aimee.py --notes practice add Jana likes tulips.
Skipped: guests.txt: 'utf-8' codec can't decode byte 0xeb in position 2: invalid continuation byte
Noted in 2026-12-28-jana-likes-tulips.txt
Notes so far: 41
```

The date in your output will be a later one, and the guest list is still in `practice`, so Aimee goes on mentioning it. Try `add` only there. The folder `collection` should keep its forty notes, because later chapters count on them.

### Your own notes move

`notes.txt` retires. Each of its lines becomes a file in the folder `notes`. This is the most dangerous step of the chapter, because now it concerns your real notes. `move.py` begins with caution:

```python {file=move.py}
folder = Path("notes")
folder.mkdir(exist_ok=True)
notes, problems = read_folder(folder)
if notes or problems:
    sys.exit("The folder notes is not empty. Nothing was moved.")
```

`mkdir` makes the folder, and `exist_ok=True` accepts that it is already there. An empty map and an empty list count as false, like an empty string. Without this check, a second start after an interruption would store the first notes twice. The rest does the work:

```python {file=move.py}
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        note = line.strip()
        if note != "":
            path = new_path(folder, note)
            save(path, note + "\n")
            print(path.name)
```

The program never writes to `notes.txt`, so the original is still there whatever goes wrong. Above these pieces stand the imports: `sys`, `Path`, and `new_path`, `read_folder` and `save` from `notes`.

Bring your own notes back with `mv my-notes.txt notes.txt`, and run it. Here you see the eight notes of the book:

```console {os=all}
$ python3 move.py
the-bike-lock-code-is-in-the.txt
2026-05-04-müller-repairs-the-stove.txt
2026-03-02-café-by-the-station.txt
...
drill-bits-are-in-the-red-tin.txt
$ python3 aimee.py list
1 2025-12-28-buy-a-new-calendar.txt: 2025-12-28 Buy a new calendar.
2 2026-03-02-café-by-the-station.txt: 2026-03-02 Café by the station: closed on Monday.
...
8 the-bike-lock-code-is-in-the.txt: The bike lock code is in the blue folder.
```

A note without a date gets a name without a date. Today's date would be wrong, and a wrong date is worse than none.

Compare the last number with the number of notes in the old file, and look for a few that you know by heart. Then put the old file out of the way, but keep it for a while: `mv notes.txt old-notes.txt`. From now on you can also write notes with your editor. Every `.txt` or `.md` file in UTF-8 that you put into `notes` belongs to Aimee, with as many lines as you like.

> **Careful:** The folder `notes` holds your private notes. Use `collection` or a copy of it when you try something, and when you show anything to an AI service.

## Exercise: pull the plug

You will interrupt programs at the worst moment, on purpose, and show what is left. You need `change.py` with `copy.txt` from the beginning of the chapter, the finished `notes.py`, and a fresh copy of the collection. To get one, delete the folder `practice` in your file manager, or with `rm -r practice`, which asks no questions and has no trash can. Then type `cp -r collection practice`.

Pulling a real plug is bad for the computer. Python has a function that comes close: `os._exit(1)` ends the program at once. No `finally`, no `with`, no buffer gets another chance [19].

### Part A: the empty file (10 minutes)

1. Get the notes of the book back with `cp copy.txt notes.txt`.
2. In `change.py`, add `import os`, and replace `time.sleep(1)` with these lines:

   ```python
           if number == 4:
               os._exit(1)
   ```

3. Compare with what you wrote down in [the first section](#half-a-file-when-writing-is-interrupted), or predict now: how many lines are in `notes.txt` afterwards? Then run `python3 change.py blue green` and look.

### Part B: a program that replaces safely (35 minutes)

Write `change_all.py`. `python3 change_all.py FOLDER OLD NEW` replaces a text in all notes of a folder.

1. Use `read_folder` and `save`. Write only those notes that contain the old text, and print the name of each.
2. What should it do if the command line has too few words, or if `OLD` is empty? What does `"Tea".replace("", "x")` give?
3. What should it do if `read_folder` reports a problem? Decide, and write down your reason in one sentence.
4. Try it with `python3 change_all.py practice "Mill Street" "Station Road"`. The dentist and the garage have moved. Two notes must change.

### Part C: three places for the plug (25 minutes)

Make a fresh copy of `practice`. Then put the line `os._exit(1)` into `save`, first after `file.write(text)`, then after the line with `os.fsync`, then after `os.replace(temporary, path)`. Mind the indentation: it is always that of the line above. For each place, predict first, then run the command from part B, look, and set up `practice` anew.

| The plug is pulled | `2026-01-19-dentist.txt` | `2026-01-19-dentist.txt.tmp` |
|---|---|---|
| after `file.write(text)` | | |
| after `os.fsync(...)` | | |
| after `os.replace(...)` | | |

Finally: in the third case, what about the note on the car, the second one with "Mill Street"? What do you have to do to finish the work?

### Part D: an error as a value (15 minutes)

Copy `price.go` and `price_test.go` from the folder `files-and-errors` of the repository. In `price.go`, write `parsePrice`, the sister of `parse_price`: it returns the price and `nil`, or 0 and an error, for a text that is no number and for a price below 0. `strconv.Atoi` makes the number, and `strconv` belongs in the list of imports. Pack its error into yours with `%w`. You are finished when `go test price.go price_test.go` says `ok`. Then try `go run price.go 240 "35 euros" -5`.

<details>
<summary>Hints for the solution</summary>

**Part A.** None. The file has 0 bytes. `"w"` emptied it, the four lines were still in the buffer, and nobody was left to write them.

**Part B.** One possible solution begins with the checks:

```python {file=change_all.py}
if len(sys.argv) != 4 or sys.argv[2] == "":
    sys.exit("Usage: python3 change_all.py FOLDER OLD NEW")
folder = Path(sys.argv[1])
old, new = sys.argv[2:]
```

`"Tea".replace("", "x")` gives `'xTxexax'`. An empty text is found between all characters, so an empty `OLD` would ruin every note.

```python {file=change_all.py}
notes, problems = read_folder(folder)
if problems:
    sys.exit("Nothing was changed. First repair " + ", ".join(problems))
for name, text in notes.items():
    if old in text:
        save(folder / name, text.replace(old, new))
        print("Changed:", name)
```

This solution refuses to start if a note cannot be read. A search may skip a note and say so. For a change, "all notes are corrected except one" is a state that you will have forgotten by next week. Skipping with a clear message is defensible too. Skipping in silence is not.

**Part C.**

| The plug is pulled | `2026-01-19-dentist.txt` | `2026-01-19-dentist.txt.tmp` |
|---|---|---|
| after `file.write(text)` | old, complete | there, 0 bytes |
| after `os.fsync(...)` | old, complete | there, complete and new |
| after `os.replace(...)` | new, complete | gone |

In the third case, the car still has the old address. Each *file* is replaced atomically, the folder as a whole is not. Take the `os._exit(1)` out and run the same command again: the dentist is done already, so only the car is left. A program that you can simply repeat after a failure is worth a lot. (From "tin" to "red tin" it would fail: a second run makes "red red tin".) How to change several things together or not at all is a strength of databases, and a topic in part II.

**Part D.** One possible solution:

```go {file=price_solution.go}
	price, err := strconv.Atoi(text)
	if err != nil {
		return 0, fmt.Errorf("not a price: %w", err)
	}
	if price < 0 {
		return 0, fmt.Errorf("not a price: %d is less than 0", price)
	}
	return price, nil
```

</details>

### How to check your solution

- After part A, `notes.txt` is empty, and `cp copy.txt notes.txt` brings it back. Delete both when you are finished. Your own notes are in `notes`.
- In part C, the note about the dentist is complete at every place, the old or the new one. You have looked, and did not just believe it.
- Counter-check: replace the line with `save(...)` in `change_all.py` by `(folder / name).write_text(text.replace(old, new), encoding="utf-8")`. Then `save` is no longer used, and an `os._exit(1)` in it changes nothing. Where would the plug have to be pulled now to lose the note? You cannot put a line there, because the dangerous moment is inside `write_text`.
- In part D, the test must complain again when you return `nil` in place of one of the two errors.
- Remove every `os._exit(1)` from `notes.py`. Then `python3 aimee.py --notes practice add Test` must work, and afterwards no `.tmp` file may be left in `practice`.

## Summary

- A relative path starts in the folder where you started the program. `resolve` shows where it really leads.
- `"w"` empties a file at once, and what `write` gets is only in a buffer at first.
- Python raises exceptions, which travel up until somebody catches them. Go returns an error beside the result, and Rust packs one of the two into a `Result`.
- Catch expected failures by name, and raise one yourself when the caller cannot go on. Let your own mistakes be loud.
- Handle an error where somebody knows what to do, and pass it on everywhere else. Whoever skips something says so.
- A message names what was tried, with which name, and what helps. The exit code tells other programs.
- To replace a file, write a complete second one beside it, force it to the disk, and switch with one atomic step.

When you read a program that touches files, your own or that of an AI, go through it with a finger and stop at every line: the plug is pulled here. What is left? With an AI, you can also ask exactly that. "Is this robust?" gets you a friendly yes.

The vacuum cleaner has meanwhile come back for the charging cable of the phone. The notes about the green folder are complete.

### Review questions

1. A program opens a file with `"w"`, writes three lines and is killed at once. Why may the file be empty, although `write` was called three times?
2. You start `python3 aimee/aimee.py list` one folder further up, and Aimee cannot find the folder `notes`. Why?
3. An AI has written `except Exception: pass` around the reading of a file. Name two things that you will no longer notice.
4. What is the difference between `line, _ := title(path)` in Go and `title(&path).unwrap()` in Rust when the file is missing?
5. Why must the temporary file lie in the same folder as the old one?
6. Your notes are in a folder that is synchronized with three devices. Why is that no backup?

<details>
<summary>Answers</summary>

1. The lines were in the buffer in memory. They get to the file when the buffer is full or when the file is closed, and neither happened. Opening it had already emptied the file.
2. `notes` is a relative path. It starts in the folder where you started the program, and there is no `notes` there.
3. That the file is missing, unreadable or in another encoding, and also your own mistakes in these lines, such as a misspelled name.
4. The Go program throws the error away and goes on with an empty text. The Rust program stops with a message.
5. The switch is a rename, and a rename works in one step only within the same disk. The same folder is certain to be on the same disk.
6. Every change goes to all devices, including the deletion of a note and any nonsense a program wrote. An older version is nowhere.

</details>

### New terms

path, exception, error value, result type, error propagation, atomic operation. Short explanations are in the glossary (chapter @glossary).

### What comes next

An exception is a polite failure. It has a name, it says where it happened, and the program can answer. In C there is a kind that has no manners at all: a word that is one letter too long is written over whatever lies next to it, and the program carries on for a while with damaged data. To understand that, you have to know where a program keeps its values, and who clears them away. That is the subject of chapter @memory.

## Sources {-}

1. Python documentation, "pathlib: Object-oriented filesystem paths", <https://docs.python.org/3/library/pathlib.html>
2. Microsoft, Windows documentation, "Naming Files, Paths, and Namespaces", <https://learn.microsoft.com/windows/win32/fileio/naming-a-file>
3. Python documentation, "Built-in Functions", function `open`, <https://docs.python.org/3/library/functions.html#open>
4. Python tutorial, "Input and Output", <https://docs.python.org/3/tutorial/inputoutput.html>
5. Python documentation, "Built-in Exceptions", <https://docs.python.org/3/library/exceptions.html>
6. Python tutorial, "Errors and Exceptions", <https://docs.python.org/3/tutorial/errors.html>
7. Go documentation, "Frequently Asked Questions", "Why does Go not have exceptions?", <https://go.dev/doc/faq#exceptions>
8. Rob Pike: "Errors are values", The Go Blog, 12 January 2015, <https://go.dev/blog/errors-are-values>
9. Damien Neil, Jonathan Amsterdam: "Working with Errors in Go 1.13", The Go Blog, 2019, <https://go.dev/blog/go1.13-errors>
10. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Recoverable Errors with Result", <https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html>
11. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "To panic! or Not to panic!", <https://doc.rust-lang.org/book/ch09-03-to-panic-or-not-to-panic.html>
12. Ding Yuan and others: "Simple Testing Can Prevent Most Critical Failures", OSDI 2014, <https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan>
13. Rust, standard library, trait `TryFrom`, <https://doc.rust-lang.org/std/convert/trait.TryFrom.html>
14. Go documentation, package `regexp`, function `MustCompile`, <https://pkg.go.dev/regexp#MustCompile>
15. OWASP Top 10:2025, "A10:2025 Mishandling of Exceptional Conditions", <https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/>
16. Python documentation, "sys: System-specific parameters and functions", <https://docs.python.org/3/library/sys.html>
17. Linux manual page rename(2), <https://man7.org/linux/man-pages/man2/rename.2.html>
18. Linux manual page fsync(2), <https://man7.org/linux/man-pages/man2/fsync.2.html>
19. Python documentation, "os: Miscellaneous operating system interfaces", <https://docs.python.org/3/library/os.html>
20. Go documentation, package `os`, function `Rename`, <https://pkg.go.dev/os#Rename>
21. Apple, manual page fsync(2) of macOS, <https://github.com/apple-oss-distributions/xnu/blob/main/bsd/man/man2/fsync.2>

The kitchen, the vacuum cleaner, Jana and all notes are invented.
