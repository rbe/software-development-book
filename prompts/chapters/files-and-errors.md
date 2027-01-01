# Files and errors: what can go wrong

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can read and write files so that nothing is lost when something fails, and so that the message helps the person who reads it.
- **Prerequisites:** chapter @numbers-and-text. You need your folder `aimee` with `aimee.py`, `text.py` and the file `guests.txt`. Go and Rust are needed only in their two sections, [Go](#errors-as-values-in-go) and [Rust](#result-in-rust), and Go in part D of the exercise.
- **Why it matters:** Alone: nobody else has a copy of the lost file. With AI: an AI tends to write the smooth path first, so the question "what if it stops here?" has to come from the reader.
- **Languages:** Python leads. Go and Rust solve one small task, the first line of several files, because they return errors as values.
- **Aimee:** before: the state of chapter @numbers-and-text, one file `notes.txt`. After: the module `notes.py` with `read_folder`, `title_of`, `date_of`, `new_path` and `save`; the option `--notes FOLDER`, by default `notes`; `list` and `find` print the file name and the title; `add` makes one file per note; `move.py` moves the lines of `notes.txt` into the folder.
- **Security Book:** `owasp`: A10, if you cannot check, refuse. In the section on handling errors. `photos-gone`: synchronizing is no backup. In the section on replacing.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, Go 1.26.8, Rust 1.93.1). The steps for installing on macOS and Windows come from the manuals. No real power failure, only programs that were stopped without warning. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
A robot vacuum cleaner pulls the cable of a laptop without a battery, while a program overwrites `notes.txt`. The section on replacing goes back to the kitchen, and so does the summary.

## Outline and content
- Half a file: when writing is interrupted
  `change.py`, stopped with Ctrl and C at line 4 of 8. Half of the notes are gone, and the rest looks healthy.
- Paths and folders
  Absolute and relative, `.` and `..`. The relative path starts where the program was started. The collection: where to get it, how it is built. `pathlib`.
  - The collection
  - Paths in Python
- Reading and writing files
  The modes. `"w"` empties when it opens. The buffer, shown at the prompt. What `with` does.
  - Written is not yet stored
- Exceptions in Python
  `ask.py`: `ValueError` asks again, `EOFError` goes to the caller. The family of `OSError`. `except Exception` hides a misspelled name. `title.py`.
  - On the way up
  - Catch by name
  - Raise one yourself
    `parse_price` in `price.py` with `PriceError`, a kind of `ValueError`. When to raise, when to return `None`.
- Errors as values in Go
  `title.go`. `nil`, `fmt.Errorf`, `%w`. The underscore throws an error away.
  - What Go lets you overlook
- Result in Rust
  `title.rs`. `Ok`, `Err`, `?`. What the compiler refuses, what it only warns about, `unwrap`. A table of the three languages.
  - Can you overlook it here?
- Handle an error or pass it on
  Expected failure or programming mistake. Who handles an error. When in doubt, no.
  - Let the name say that it can fail
    `maybe_price`. The prefixes `maybe`, `try` and `must`, one meaning each, one line for Python, Rust and Go. @types explains `maybe` in full.
  - When in doubt, no
- Aimee reads a folder: an option, two outputs, an exit code
  `read_folder` reports and goes on. `glob` on a missing folder gives an empty list. The option `--notes`, the new `main`, messages. Ends with a check of the state, as in @numbers-and-text.
  - Aimee gets an option
  - The last one who can say something
  - Two outputs and a number
- Replace a file safely
  The temporary file, `flush`, `fsync`, `os.replace`, `finally`. The price and the limits. File names from foreign text. `add` and `move.py`.
  - What it costs, and what it does not do
  - A file name from foreign text
  - Your own notes move
- Exercise: pull the plug
  See below.

## Figures
- `safe-replace.svg`: the states of the file over time, overwritten and replaced. Caption: "Pull the plug at any point. In the upper row, two of the four states are damaged. In the lower one, `dentist.txt` is complete in every state, the old version or the new one."

## Exercise
- Part A: `change.py` ends without warning at line 4, and the file is empty (10 minutes)
- Part B: write `change_all.py`, which changes a text in all notes of a folder with `save` (35 minutes)
- Part C: stop `save` at three places, predict and look (25 minutes)
- Part D: `parsePrice` in Go, with a given test (15 minutes). `price.go` is the start, `price_solution.go` the solution

## Take care
- This is the longest chapter of part I. What is added must replace something.
- After Ctrl and C, `with` still closes the file, so four lines are left. After `os._exit(1)` or a power failure, the file has 0 bytes, because the text was still in the buffer.
- `os._exit` skips `finally`, so the temporary file stays. That is intended in part C.
- `Path.glob` and `iterdir` differ for a missing folder: an empty list, and a `FileNotFoundError`.
- The rename is atomic on POSIX systems. For Windows, the manuals of Python and Go do not promise the same.
- `guests.txt` is Windows-1252 and `notes.txt` has separate accents on purpose, as in chapter @numbers-and-text.
- The collection has forty notes. `add` is tried out in the copy `practice`.
- `test.py` finds the collection at `../collection` (examples) or `../../../collection` (book). Later chapters copy these lines.

## New terms
path (Dateipfad), exception (Ausnahme), error value (Fehlerwert), result type (Ergebnistyp), error propagation (Fehlerweitergabe), atomic operation (Atomarer Vorgang)

## Sources
- Python documentation, "pathlib: Object-oriented filesystem paths", <https://docs.python.org/3/library/pathlib.html>
- Microsoft, Windows documentation, "Naming Files, Paths, and Namespaces", <https://learn.microsoft.com/windows/win32/fileio/naming-a-file>
- Python documentation, "Built-in Functions", function `open`, <https://docs.python.org/3/library/functions.html#open>
- Python tutorial, "Input and Output", <https://docs.python.org/3/tutorial/inputoutput.html>
- Python documentation, "Built-in Exceptions", <https://docs.python.org/3/library/exceptions.html>
- Python tutorial, "Errors and Exceptions", <https://docs.python.org/3/tutorial/errors.html>
- Go documentation, "Frequently Asked Questions", "Why does Go not have exceptions?", <https://go.dev/doc/faq#exceptions>
- Rob Pike: "Errors are values", The Go Blog, 12 January 2015, <https://go.dev/blog/errors-are-values>
- Damien Neil, Jonathan Amsterdam: "Working with Errors in Go 1.13", The Go Blog, 2019, <https://go.dev/blog/go1.13-errors>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Recoverable Errors with Result", <https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "To panic! or Not to panic!", <https://doc.rust-lang.org/book/ch09-03-to-panic-or-not-to-panic.html>
- Ding Yuan and others: "Simple Testing Can Prevent Most Critical Failures", OSDI 2014, <https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan>
- Rust, standard library, trait `TryFrom`, <https://doc.rust-lang.org/std/convert/trait.TryFrom.html>
- Go documentation, package `regexp`, function `MustCompile`, <https://pkg.go.dev/regexp#MustCompile>
- OWASP Top 10:2025, "A10:2025 Mishandling of Exceptional Conditions", <https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/>
- Python documentation, "sys: System-specific parameters and functions", <https://docs.python.org/3/library/sys.html>
- Linux manual page rename(2), <https://man7.org/linux/man-pages/man2/rename.2.html>
- Linux manual page fsync(2), <https://man7.org/linux/man-pages/man2/fsync.2.html>
- Python documentation, "os: Miscellaneous operating system interfaces", <https://docs.python.org/3/library/os.html>
- Go documentation, package `os`, function `Rename`, <https://pkg.go.dev/os#Rename>
- Apple, manual page fsync(2) of macOS, <https://github.com/apple-oss-distributions/xnu/blob/main/bsd/man/man2/fsync.2>
