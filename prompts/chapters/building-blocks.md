# The building blocks: variables, conditions and loops

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can solve a small task with variables, conditions and loops, and you recognize these blocks in Python, Go and Rust.
- **Prerequisites:** chapter @first-program. You need your folder `aimee` with the repaired `aimee.py` and the file `notes.txt`. Go and Rust are needed only in [the last section](#the-same-blocks-in-go-and-rust) and for one loop of the exercise.
- **Why it matters:** Alone: every small task can be taken apart into these blocks. With AI: they are what you look for first in generated code: what it remembers, decides and repeats, and when it stops.
- **Languages:** Python leads. Go and Rust show the core of the same small program, and what fixed types change.
- **Aimee:** before: `aimee.py` asks for one note and accepts an empty one. After: `python3 aimee.py TEXT...`, or it asks; it refuses an empty note and says how many notes there are. Go and Rust only in `saving` and `bins`, small examples of their own.
- **Security Book:** `untrusted-input`: input is always text at first, and it can be anything. In the section on input and output.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, Go 1.26.8, Rust 1.93.1). The command line of macOS and PowerShell were not tried out.

## Opening scene
At the counter of the library, the note about the library card turns out to be an empty line that Aimee had confirmed. The summary returns to it.

## Outline and content
- Where is that note? From a task to single steps
  Three wishes for Aimee. Niklaus Wirth's stepwise refinement. Counting notes on a strip of paper, in words: variable, condition, loop.
- Variables and assignment
  The prompt `>>>`. `=` stores and does not state equality. A second name does not follow the first. A table for walking through a program with a pencil. Names are promises.
  - Names
- Basic types: numbers, strings, true and false
  `240` and `"240"`. Conversion in both directions, `TypeError` and `ValueError`. 0.1 + 0.2 only as a warning.
  - The same sign, another meaning
  - From text to number and back
- Expressions and operators
  `//` and `%`, brackets, comparison, `and`, `or`, `not`. The trap `day == "Saturday" or "Sunday"`.
  - Comparing
  - Combining: and, or, not
- Conditions: if, else and match
  Aimee refuses an empty note: clean, check, use. Test at the border. Indentation is part of the program. `match` and the case for everything else.
  - Two ways, or more
  - What the indentation does
  - match: one value, many cases
- Loops: for, while and when to stop
  Ada Lovelace's cycle of 1843, and that the title "first program" is disputed. `for` over numbers and over the lines of a file, `while` for the telescope. Zero rounds. The endless loop, Ctrl and C, and the two questions that find it. Aimee counts lines, which is wrong on purpose until the exercise.
  - for: once for each
  - while: as long as
  - When it does not stop
- Input and output
  `sys.argv` only as far as needed. What the command line does with quotes and special characters. Input is text and can be anything.
  - Arguments: say it when you start
  - The command line reads first
  - Input is text, and it can be anything
- The same blocks in Go and Rust
  The core of `saving`, the conversion, what the compiler refuses, `match` without a gap, a table of the blocks.
  - What fixed types change
  - match in Rust: no case left out
  - The blocks side by side
- Exercise: how often, and does it stop?
  See below.

## Figures
- `loop.svg`: the way through the loop of `saving.py` with its question, the round and the way back. Caption: "The way back leads to the question, and only the question leads out. In the program text, the way back is invisible."

## Exercise
- Part A: predict how often three loops run, one of them in Rust (10 minutes)
- Part B: make Aimee count notes and not lines (15 minutes)
- Part C: write a loop that never ends, and stop it (10 minutes)

## Take care
- `notes.txt` has empty lines from the exercise of chapter @first-program. The counts in the text belong to the example file with four notes and five empty lines.
- `"9" < "10"` is false.
- A line break inside a quoted argument makes two lines out of one note. The chapter says so and leaves it open for @functions-and-lists.
- At the end of input, `aimee.py` still stops with an `EOFError` and writes nothing. That is for @files-and-errors.
- Error messages at the prompt `>>>` are shortened to their last line, because the lines above differ between terminals.
- An endless loop in the exercise must not write to a file.

## New terms
stepwise refinement (Schrittweise Verfeinerung), value (Wert), variable (Variable), assignment (Zuweisung), string (Zeichenkette), Boolean value (Wahrheitswert), expression (Ausdruck), operator (Operator), condition (Bedingung), loop (Schleife), input and output (Eingabe und Ausgabe)

## Sources
- Niklaus Wirth: "Program Development by Stepwise Refinement", Communications of the ACM, volume 14, number 4, April 1971, <https://john.cs.olemiss.edu/~hcc/csci658/notes/localcopy/WirthStepwiseRefinement.pdf>
- Python Language Reference, "Expressions", section "Operator precedence", <https://docs.python.org/3/reference/expressions.html>
- Python documentation, "sys: System-specific parameters and functions", <https://docs.python.org/3/library/sys.html>
- Python tutorial, "More Control Flow Tools", <https://docs.python.org/3/tutorial/controlflow.html>
- Ada Lovelace: notes E and G to her translation of L. F. Menabrea, "Sketch of the Analytical Engine Invented by Charles Babbage", Scientific Memoirs, volume 3, 1843, <https://www.yorku.ca/pclassic/Lovelace/lovelace.htm>
- Wikipedia, "Note G", <https://en.wikipedia.org/wiki/Note_G>; against the title, and for Lovelace as the author, Thomas J. Misa: comment on "Was Ada Lovelace Actually the First Programmer?", 2022, <https://arxiv.org/pdf/2402.00749>
- Microsoft, PowerShell documentation, "about_Quoting_Rules", <https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_quoting_rules>
- The Go Programming Language Specification, "For statements", <https://go.dev/ref/spec#For_statements>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Variables and Mutability", <https://doc.rust-lang.org/book/ch03-01-variables-and-mutability.html>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "The match Control Flow Construct", <https://doc.rust-lang.org/book/ch06-02-match.html>
