# Memory: where the data lives

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can cause three typical memory errors in C, explain them with a drawing, and show how Rust rejects them, two of them before the program exists.
- **Prerequisites:** chapters @functions-and-lists and @files-and-errors. You need your folder `aimee`, the folder `collection` in it, and the C compiler from chapter @numbers-and-text.
- **Why it matters:** Alone: faults that show up far from their cause can be explained only with a picture of memory in mind. With AI: generated C can look tidy, pass its tests and still be wrong; with Rust the compiler checks too.
- **Languages:** C shows the problem and Rust the solution right beside it, with explanation between the two blocks. Python and Go for value and reference and for garbage collection.
- **Aimee:** before: the state of @files-and-errors. After: the same Python programs, and `splitter/` with `split.c` (faulty) and `split.rs`, which prints one normalized word per line. Aimee does not call it before @faster.
- **People:** Dennis Ritchie.
- **Security Book:** `common-attacks`: the buffer overflow as an attack. One paragraph after the three mistakes, no exploitation here.
- **Box "Tested with":** all programs, commands and outputs on Ubuntu 26.04 LTS, x86-64, with its packages. The steps for installing on macOS and Windows come from the manuals. On 1 January 2027, the tests also passed on macOS and Windows, the programs in C on Windows only under WSL.

## Opening scene
Bruno, who programmed elevators, counted that no word has more than fourteen characters and gave the buffer sixteen. A letter from a German insurance company proves him wrong. The summary returns to him.

## Outline and content
- The word that was too long: a first buffer overflow
  Bruno's splitter works for the whole collection and fails at a word of 36 letters. Whether it crashes depends on length, compiler and options: a table. The neighbor in a struct gets a wrong value. Right beside it the same mistake in Rust, which stops while running.
  - Whether it crashes is a matter of luck
  - What the neighbor gets
  - The same mistake in Rust
- Addresses and pointers
  Memory as a row of numbered bytes, `&` and `*`, what `word[16]` calculates.
- Stack and heap
  Blocks for calls, `malloc` and `free`, addresses as proof. Who clears up? Memory leak.
- Value and reference
  Pays the debts of @building-blocks and @functions-and-lists: two names, one list. Python, then Go. Rust is left open until the section on ownership.
- Three ways to break memory in C
  The tools and what each one sees. Use after free and double free, each with the Rust version and the message of the compiler beside it. Why it is more than a crash, without instructions for attacks.
  - The tools that look for you
  - Use after free
  - Double free
  - Why this is more than a crash
- Ownership: Rust's answer
  Three rules, move, `drop`, `clone`. One line in three languages.
- Borrowing and lifetimes
  `&` and `&mut`. C and Rust side by side: a list that moves, a reference to a local variable. `first_word`, `'a`. Then `split.rs`, compared with `text.py`.
  - A list that moves house
  - How long a reference is valid
  - The splitter in Rust
- Garbage collection: Python and Go
  Reachable or not. Python counts and has a second collector for circles, Go searches. How such programs leak.
  - Python counts
  - Go searches
- Three strategies, three prices
  The table. What Rust does not prevent, and what `unsafe` allows.
  - What Rust does not prevent
- Exercise: draw it, break it, let the compiler read it
  See below.

## Figures
- `overflow.svg`: the bytes of `word` and `count` before and after the overflow. Caption: "The seventeenth letter has no place of its own. It lands in the first byte of `count`, and an `m` read as a number is 109."
- `stack-and-heap.svg`: stack and heap before `free`, after it, and after the next `malloc`. Caption: "`free` changes nothing on the stack. The address in `title` stays, and from the second picture on it leads to a place that no longer belongs to it."

## Exercise
- Part A: draw the memory of three faulty programs (15 minutes)
- Part B: run them, plain and with a checking tool (15 minutes)
- Part C: the same mistakes in Rust (35 minutes). `start_a.rs` to `start_c.rs` have `main` and the data and can be built, only the mistake is written by the reader. A small table C to Rust
- Part D: repair the splitter in C (45 minutes). `splitter/split_start.c` has `resize`, only the condition, the growth and the `free` are missing

## Take care
- The output of a faulty C program is not guaranteed. Name compiler and options, and let `test.py` check only the reports of the sanitizers.
- An overflow in Rust is usually found while the program runs, not by the compiler. Do not claim more.
- AddressSanitizer does not see an overflow inside a struct, and valgrind none on the stack.
- `split.rs` uses only the standard library, so it does not join separate accents as `text.py` does. For the collection both give the same 747 words.
- `unsafe` does not switch off the borrow checker.

## New terms
computer memory (Speicher), address (Adresse), pointer (Zeiger), reference (Verweis), call stack (Aufrufstapel), heap (Halde), buffer overflow (Pufferüberlauf), use after free (Zugriff nach Freigabe), memory leak (Speicherleck), manual memory management (Manuelle Speicherverwaltung), ownership (Besitz), borrowing (Ausleihe), lifetime (Lebensdauer), garbage collection (Speicherbereinigung)

## Sources
- GCC documentation, "Program Instrumentation Options", <https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html>
- Clang documentation, "AddressSanitizer", <https://clang.llvm.org/docs/AddressSanitizer.html>
- Valgrind, "Frequently Asked Questions", <https://valgrind.org/docs/manual/faq.html>
- Valgrind, "Supported Platforms", <https://valgrind.org/info/platforms.html>
- Microsoft, C++ documentation, "/fsanitize (Enable sanitizers)", <https://learn.microsoft.com/en-us/cpp/build/reference/fsanitize>
- Microsoft, "How to install Linux on Windows with WSL", <https://learn.microsoft.com/windows/wsl/install>
- Linux manual page malloc(3), <https://man7.org/linux/man-pages/man3/malloc.3.html>
- Dennis M. Ritchie: "The Development of the C Language", 1993, <https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "What Is Ownership?", <https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "References and Borrowing", <https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html>
- Go documentation, "Frequently Asked Questions", "How do I know whether a variable is allocated on the heap or the stack?", <https://go.dev/doc/faq#stack_or_heap>
- Python documentation, "Data model", section "Objects, values and types", <https://docs.python.org/3/reference/datamodel.html>
- Go documentation, "A Guide to the Go Garbage Collector", <https://go.dev/doc/gc-guide>
- Jeff Vander Stoep: "Rust in Android: move fast and fix things", Google, 13 November 2025, <https://blog.google/security/rust-in-android-move-fast-fix-things/>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Reference Cycles Can Leak Memory", <https://doc.rust-lang.org/book/ch15-06-reference-cycles.html>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Unsafe Rust", <https://doc.rust-lang.org/book/ch20-01-unsafe-rust.html>
