# Numbers and text in the machine

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can explain why 0.1 + 0.2 is not exactly 0.3 and why "Müller" turns into garbage, and you avoid both in your own programs.
- **Prerequisites:** chapter @functions-and-lists. You need your folder `aimee` with the finished `aimee.py`. Go, Rust and a C compiler are needed only in [the section on integers](#integers-and-overflow).
- **Why it matters:** Alone: these faults show up only with real data, and then you search alone. With AI: generated code is tried out with "John" and 10.0 and fails at the first umlaut or the price 19.99.
- **Languages:** Python leads. C appears for the first time and shows overflow, with Go and Rust beside it. No other section needs a compiler.
- **Aimee:** before: the state of chapter @functions-and-lists, with `clean_word` and `split_words`. After: the module `text.py` with `normalize(text)`, `trim(part)` and `split(text)`; `find` and `words` use it; `list` sorts by the date at the start of a note, with `date_of(note)`. `add` stores the text unchanged.
- **Security Book:** `urgent-mail`: an address can look right and be wrong, so go there yourself. In the section on characters that look alike.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, Go 1.26.8, Rust 1.93.1, GCC 15.2.0). The steps for installing on macOS and Windows come from the manuals. On 1 January 2027, the tests also passed on macOS and Windows, the programs in C on Windows only under WSL.

## Opening scene
The stove is cold, Müller came on another day than expected, and the search showed only one of two notes. The section on strings repairs the search, the summary returns to the stove.

## Outline and content
- Müller, twice: the same word, stored differently
  Two words that look the same, `==` says no, the lengths are 6 and 7. Why such faults hide from sample data.
- Bits and bytes
  256 patterns, place values, hexadecimal, `open(..., "rb")`. A byte means what its reader takes it for.
  - Flags: several answers in one number
    `|`, `&` and `<<`, and the line with `os.O_APPEND` from @first-program.
- Integers and overflow
  Sizes of types, two's complement. Installing and calling the C compiler. `days` in C, Go and Rust: 24, 25 and 50 days in milliseconds. `grows.c`: the opposite answer with `-O2`. `-fsanitize=undefined`. `checked_mul`. Python has no limit.
  - In C: anything
  - In Go: wrapped, but always the same
  - In Rust: it depends on how you build it
  - In Python: no limit, for a price
- Floating-point numbers: why 0.1 + 0.2 is not 0.3
  Konrad Zuse's Z3 of 1941. One third in decimal, one tenth in binary. The stored values with 20 digits. The loop that misses 1.0. `int(19.99 * 100)`. Cents, `Decimal`, tolerance.
  - Where it hurts
- Character encoding: Unicode and UTF-8
  ASCII, one-byte encodings, code points, UTF-8 and its origin. Garbage and `UnicodeDecodeError`. Three rules. `look.py` finds the separate dots.
  - How Müller turns into garbage
  - Look at it the way the machine does
- Working with strings: cut, join, compare, format
  A table of tools. NFC and NFD, `casefold`, categories. `text.py`, and Aimee with it. Keep the original, compare a normalized copy.
  - Compare what is meant
  - The module text.py
    Ends with a check of the state: functions in their order, one command with its output, the folder with the finished files.
- Characters that look alike
  Latin and Cyrillic, invisible characters. No normalization helps, and Aimee does not repair them.
- Dates and time zones
  `2026-05-14` sorts as a string. `date_of`, `sorted` with `key`. UTC, zones, the day with 23 hours, what to store, the year 2038.
  - Aimee sorts by date
  - What time is it, and where?
- Exercise: the guest list from the old computer
  See below.

## Figures
- `one-byte.svg`: one byte as number, character and brightness. Caption: "Nothing in the byte says which reading is right. The program that reads it has to know."
- `two-readings.svg`: Müller, its seven bytes, and the reading as Windows-1252. Caption: "The bytes in the middle are undamaged. Only the lower reading is wrong."

## Exercise
- Part A: read `guests.txt` with three encodings, convert it to UTF-8, predict its size (15 minutes)
- Part B: find two pairs of words in `words.txt` that look the same (10 minutes)
- Part C: sort the names so that accents do not matter (25 minutes)

## Take care
- `notes.txt` and `words.txt` contain separate accents (NFD) and a Cyrillic letter on purpose, `guests.txt` is Windows-1252. An editor or a tool that "cleans" them breaks the chapter. In the Markdown file, all accents are single characters.
- The result of the overflow in C is what GCC 15.2 gave. The language promises nothing, so `test.py` compares only the report of the compiler's own check.
- `sum([0.1] * 10)` gives 1.0 in Python 3.14. The loop with `+=` does not.
- `casefold` makes "Maße" and "Masse" equal. The collection has the word "Straße".
- `date_of` checks the form only. Catching the `ValueError` for 30 February belongs to "Files and errors: what can go wrong".
- Adding a `timedelta` to a `datetime` with a time zone moves the local clock. Convert to UTC for elapsed time.

## New terms
bit (Bit), byte (Byte), flag (Flag), integer (Ganzzahl), two's complement (Zweierkomplement), overflow (Überlauf), floating-point number (Gleitkommazahl), character encoding (Zeichenkodierung), Unicode (Unicode), UTF-8 (UTF-8)

## Sources
- Microsoft, C++ documentation, "Walkthrough: Compile a C program on the command line", <https://learn.microsoft.com/en-gb/cpp/build/walkthrough-compile-a-c-program-on-the-command-line>
- GNU Autoconf manual, "Basics of Integer Overflow", <https://www.gnu.org/software/autoconf/manual/autoconf-2.69/html_node/Integer-Overflow-Basics.html>
- GCC documentation, "Program Instrumentation Options", <https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html>
- The Go Programming Language Specification, "Integer overflow" and "Constants", <https://go.dev/ref/spec#Integer_overflow>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Data Types", <https://doc.rust-lang.org/book/ch03-02-data-types.html>
- Python documentation, "Built-in Types", section "Numeric Types", <https://docs.python.org/3/library/stdtypes.html>
- Python tutorial, "Floating-Point Arithmetic: Issues and Limitations", <https://docs.python.org/3/tutorial/floatingpoint.html>
- IEEE Computer Society, Computer Pioneers, "Konrad Zuse", <https://history.computer.org/pioneers/zuse.html>
- Python documentation, "decimal: Decimal fixed-point and floating-point arithmetic", <https://docs.python.org/3/library/decimal.html>
- The Unicode Consortium, "Unicode 18.0.0", 16 September 2026, <https://www.unicode.org/versions/Unicode18.0.0/>
- Rob Pike: "UTF-8 history", e-mail of 30 April 2003, <https://www.cl.cam.ac.uk/~mgk25/ucs/utf-8-history.txt>
- F. Yergeau: RFC 3629, "UTF-8, a transformation format of ISO 10646", 2003, <https://www.rfc-editor.org/rfc/rfc3629.html>
- Inada Naoki: PEP 686, "Make UTF-8 mode default", <https://peps.python.org/pep-0686/>
- Unicode Standard Annex #15, "Unicode Normalization Forms", <https://www.unicode.org/reports/tr15/>
- Python documentation, "Unicode HOWTO", section "Comparing Strings", <https://docs.python.org/3/howto/unicode.html>
- Unicode Technical Standard #39, "Unicode Security Mechanisms", <https://www.unicode.org/reports/tr39/>
- G. Klyne, C. Newman: RFC 3339, "Date and Time on the Internet: Timestamps", 2002, <https://www.rfc-editor.org/rfc/rfc3339.html>
- Python documentation, "zoneinfo: IANA time zone support", <https://docs.python.org/3/library/zoneinfo.html>
- Python documentation, "datetime: Basic date and time types", <https://docs.python.org/3/library/datetime.html>
- GNU Gnulib manual, "Avoiding the year 2038 problem", <https://www.gnu.org/software/gnulib/manual/html_node/Avoiding-the-year-2038-problem.html>
