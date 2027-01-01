# Functions, lists and maps

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can keep many values in lists and maps, and divide a program into functions with parameters and return values.
- **Prerequisites:** chapter @building-blocks. You need your folder `aimee` with the finished `aimee.py`. Go and Rust are needed only in [the last section](#functions-lists-and-maps-in-go-and-rust), and Go in part D of the exercise.
- **Why it matters:** Alone: a function is a piece you can finish, test and then forget about. With AI: a function with a clear name, parameters and return value is the smallest piece you can order and check.
- **Languages:** Python leads. Go and Rust show the same small function `count` and what fixed types change in lists, maps and functions.
- **Aimee:** before: `python3 aimee.py TEXT...` stores one note and counts all. After: the commands `add TEXT...` (asks without text), `list`, `find WORD`, `words`, with the functions `read_notes()`, `add_note(text)`, `clean_word(word)`, `split_words(text)`, `find(notes, word)`, `count_words(notes)` and `main()`. One line of `notes.txt` is one note.
- **Security Book:** `untrusted-input`: accept only what you expect. In the section on checking input.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, Go 1.26.8, Rust 1.93.1). On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
A shelf waits to be put up, the drill is lent out, and Aimee knows only that there are twenty notes. The recursion section goes to the attic for the drill bits, the summary returns to the shelf.

## Outline and content
- Twenty notes, one variable: why single values are not enough
  The loop of the last chapter forgets every line. The four commands. `notes.txt` with twenty notes from the repository, so that outputs match.
- Lists: many values in order
  Index from 0, `IndexError`, -1, slices (explains `sys.argv[1:]`), `append` changes the list and returns `None`.
  - A list can change
- Looping through a list
  `show.py`: build a list, `enumerate` and its tuples. Searching with `in`: a part of a string, a complete value of a list. `split`.
  - Looking for something
  - A list from a list, in one line
    The list comprehension beside its loop, its price, and half a sentence on the generator expression. The chapter itself goes on with loops.
- Maps: find a value by its key
  Lent things. A key exists once. A missing key: ask, or `get`. Counting with a map. When a list, when a map.
  - When the key is not there
  - Counting with a map
- Functions: parameters and return values
  Functions and methods. `shorten`. Returning is not printing. Aimee gets `read_notes`, `add_note`, `clean_word`, `split_words`.
  - Returning is not printing
  - Aimee in functions
  - Functions that use functions
- Scope: where a name is valid
  A local variable with the same name, `NameError`, `UnboundLocalError`. Values go in as parameters and out with `return`. A list as a parameter is not copied.
  - Looking out, but not reaching out
- Recursion: a function that calls itself
  Boxes in boxes. The end, `RecursionError`, two questions. When a loop is better.
  - Every recursion needs an end
- Standard library: use what is already there
  `string.punctuation`, `textwrap.shorten`, `Counter`. A function that sounds right and does not exist. A file with the name of a library part. `__name__`.
  - Finding out whether it exists
    Keyword arguments and defaults. A list as a default is shared by all calls.
  - Your own files can be imported too
- Checking input before you use it
  `main` with `match` on the list of words: name what is allowed. The line break from the last chapter. Repair or refuse.
  - Repair or refuse
- Functions, lists and maps in Go and Rust
  `drinks`: the first line of a function, the missing key, one type per list, the order of a map.
  - What fixed types change
- Exercise: find the drill
  See below.

## Figures
- `function-call.svg`: where a call jumps to and what it brings back. Caption: "A call jumps away and comes back to the same place, with a value. In the program text, the lines only stand below each other."
- `boxes.svg`: three nested boxes with the number that each reports. Caption: "Every box does the same work and reports one number to the box around it. The smallest one is the first to finish."

## Exercise
- Part A: predict four outputs (10 minutes)
- Part B: `find` as a function, with one case that succeeds and one that must fail, then as a command (30 minutes)
- Part C: count words with a map, then the command `words` (20 minutes)
- Part D: `countWords` in Go, with a given test (20 minutes). `count.go` is the start, `count_solution.go` the solution

## Take care
- `find` compares whole words: `art` must not find "Start".
- Outputs of Aimee belong to the twenty notes in `code/notes.txt`. The file also has five empty lines from chapter @first-program.
- `string.punctuation` holds only ASCII characters. `text.py` replaces `split_words` in chapter "Numbers and text in the machine".
- A missing `notes.txt` still ends with a `FileNotFoundError`. That is for "Files and errors: what can go wrong".
- How a map works inside belongs to "Data structures", why a list is not copied to "Memory: where the data lives".
- In Go, printing a whole map with `fmt` sorts the keys. Only a loop shows the changing order.

## New terms
list (Liste), index (Position), tuple (Tupel), list comprehension (List Comprehension), map (Map), key (Schlüssel), function (Funktion), method (Methode), parameter (Parameter), return value (Rückgabewert), scope (Gültigkeitsbereich), recursion (Rekursion), standard library (Standardbibliothek)

## Sources
- Python tutorial, "Data Structures", <https://docs.python.org/3/tutorial/datastructures.html>
- Python tutorial, "More Control Flow Tools", <https://docs.python.org/3/tutorial/controlflow.html>
- Python documentation, "Programming FAQ", "What are the rules for local and global variables in Python?" and "Why are default values shared between objects?", <https://docs.python.org/3/faq/programming.html>
- Python documentation, "sys: System-specific parameters and functions", <https://docs.python.org/3/library/sys.html>
- Python documentation, "string: Common string operations", <https://docs.python.org/3/library/string.html>
- Python documentation, "The Python Standard Library", <https://docs.python.org/3/library/index.html>
- Python documentation, "textwrap: Text wrapping and filling", <https://docs.python.org/3/library/textwrap.html>
- Python documentation, "collections: Container datatypes", <https://docs.python.org/3/library/collections.html>
- Python tutorial, "Modules", <https://docs.python.org/3/tutorial/modules.html>
- Andrew Gerrand: "Go maps in action", The Go Blog, <https://go.dev/blog/maps>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Storing Keys with Associated Values in Hash Maps", <https://doc.rust-lang.org/book/ch08-03-hash-maps.html>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Storing Lists of Values with Vectors", <https://doc.rust-lang.org/book/ch08-01-vectors.html>
- The Go Programming Language Specification, "For statements", <https://go.dev/ref/spec#For_statements>
