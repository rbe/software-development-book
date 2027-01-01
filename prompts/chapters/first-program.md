# Your first program

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can run the same small program in three languages and explain what happens between the start and the output.
- **Prerequisites:** none. You need a computer with Linux, macOS or Windows on which you are allowed to install programs.
- **Why it matters:** Alone: if you can start and try things yourself, you need nobody to set up your machine. With AI: a suggestion from an AI is worth something only once you have run it.
- **Languages:** Python leads, with ten lines. Go and Rust show the same program, so that the common steps stand out.
- **Aimee:** before: nothing. After: `aimee.py`, `aimee.go` and `aimee.rs` in the folder `aimee` each ask for one note and append it to `notes.txt`. They accept empty notes, which the next chapter changes.
- **Security Book:** `keys-and-certificates`: check a download first, then run it; a checksum from the same source is not enough. In a box in the section on the workshop, explained before Go and Rust are installed.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, Go 1.26.8, Rust 1.93.1). The steps for installing on macOS and Windows come from the manuals. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Water runs across the bathroom floor, and the note that says where the main valve is has gone. The summary returns to it.

## Outline and content
- A note that got lost: what a program is for
  What a program is. The four steps of `aimee`. What the name stands for, once in the whole book. Why running matters, alone and with AI.
- Set up your workshop: editor, command line, three languages
  As little as possible: Python now, Go and Rust when they are needed. Five commands that also work in PowerShell. One paragraph for each operating system. A box: take an installer only from the makers. Not more, because the reader has not run anything yet.
  - The editor
  - The command line
  - The three languages
  - Is everything there?
- Ten lines of Python: statements and output
  Predict, then run. The proof is a look into `notes.txt`. Statements line by line. No passwords in the file.
  - Line by line
- Comments
  Switching a line off. A comment gives the reason. Nobody checks a comment, also not the ones from an AI.
- The same program in Go and Rust
  Each language in four pieces, with an explanation after each piece: tools, ask and read, append, confirm. One shared file. Why Go and Rust need more lines.
  - Check a download first
    Checksum and signature, what each one proves, one command per system.
  - Go, piece by piece
  - Rust, piece by piece
  - One file, three writers
  - What is the same, what is different
- Interpreter and compiler: what happens between start and output
  Two times to translate. The proof: move the source code away. Python translates to bytecode too.
  - The proof: take the source code away
  - It is not quite that simple
- Reading error messages: syntax and semantics
  One missing bracket, one misspelled name, `"w"` instead of `"a"`. Each one in all languages where it teaches something. How to ask an AI: explain, do not solve.
  - When the form is wrong
  - When a name has no meaning
  - When the meaning is wrong
  - Ask an AI about the message
- What Python, Go and Rust are good at
  What each was built for and who created it, with sources, and what you pay with, marked as an opinion.
- A new language every year
  Dave Thomas and Andy Hunt, LOTY, a story from Ralf, the three guests.
- Exercise: say nothing and see what happens
  See below.

## Figures
- `from-text-to-output.svg`: the stations from source code to screen, for interpreter and compiler, with the line between "once" and "at every start". Caption: "Both ways lead from the text to the same output. In the lower row, everything to the left of the dashed line happens only once."

## Exercise
- Part A: predict what the three programs do with only Enter and with the end of input (5 minutes)
- Part B: run all six cases (15 minutes)
- Part C: judge which behavior is right, and compare with the answer of an AI (10 minutes)

## Take care
- With only Enter, all three behave alike. At the end of input, Python stops with an error and writes nothing, while Go and Rust write an empty line.
- Without `--edition`, `rustc` 1.101 prints a reminder that 1.93 does not. So the commands name the edition.
- `go build aimee.go` without `-o` overwrites the program that `rustc` made.
- With the misspelled name, Python writes the note first and fails afterwards.
- The exact words of "The Pragmatic Programmer" were not seen in the original. The chapter gives the advice in its own words, with a second source.
- Paths in the outputs show the invented user `you`.

## New terms
program (Programm), editor (Editor), command line (Kommandozeile), source code (Quelltext), statement (Anweisung), comment (Kommentar), interpreter (Interpreter), compiler (Übersetzer), syntax (Syntax), semantics (Semantik), language of the year (Sprache des Jahres)

## Sources
- Python documentation, "Using Python on Windows", <https://docs.python.org/3/using/windows.html>
- Python documentation, "Using Python on macOS", <https://docs.python.org/3/using/mac.html>
- Go documentation, "Download and install", <https://go.dev/doc/install>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, section "Installation", <https://doc.rust-lang.org/book/ch01-01-installation.html>
- Debian, manual page apt-secure(8), <https://manpages.debian.org/stable/apt/apt-secure.8.en.html>
- Microsoft, PowerShell documentation, "Get-FileHash", <https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/get-filehash>
- Python tutorial, "Errors and Exceptions", <https://docs.python.org/3/tutorial/errors.html>
- Python documentation, "Glossary", entries "bytecode" and "interpreted", <https://docs.python.org/3/glossary.html>
- Python tutorial, "Whetting Your Appetite", <https://docs.python.org/3/tutorial/appetite.html>
- Go documentation, "Frequently Asked Questions", <https://go.dev/doc/faq>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Introduction", <https://doc.rust-lang.org/book/ch00-00-introduction.html>
- Guido van Rossum: foreword to "Programming Python", first edition, 1996, <https://python.org/doc/essays/foreword/>
- Graydon Hoare: "rust-prehistory", the early history of Rust, published in 2016, <https://github.com/graydon/rust-prehistory>; for Hoare's work at Mozilla, Clive Thompson: "How Rust went from a side project to the world's most-loved programming language", MIT Technology Review, 14 February 2023, <https://www.technologyreview.com/2023/02/14/1067869/rust-worlds-fastest-growing-programming-language/>
- Andrew Hunt, David Thomas: The Pragmatic Programmer, Addison-Wesley, 1999, second edition 2019, topic "Your Knowledge Portfolio"
- Pat Eyler: "New Year, New Language", Linux Journal, 2 January 2003, <https://www.linuxjournal.com/node/6536>
