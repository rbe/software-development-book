# Your first program

**Learning goal:** After this chapter you can run the same small program in three languages and explain what happens between the start and the output.

**Prerequisites:** none. You need a computer with Linux, macOS or Windows on which you are allowed to install programs.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8 and Rust 1.93.1, all from the packages of Ubuntu. The steps for macOS and Windows are taken from the manuals and were not tried out. State: December 2026.

Each command in this book has a mark at its side that says where it works: on Linux, on macOS, on Windows, or on all systems. Each program carries its language and the name of its file there.

## A note that got lost: what a program is for

Sunday evening. The hose of the washing machine has come off, and water is running across the bathroom floor. Somewhere in this apartment is the main valve that turns the water off. The plumber showed it to you two years ago. You even wrote it down, on the back of an envelope, because it was important.

The envelope has not been seen since. It is probably somewhere dry.

The note was fine. What was missing is a place where every note goes and stays, whatever paper is lying around. That is a dull job, it has to be done the same way every time, and nobody wants to do it. This is the kind of work we give to a computer.

A **program** is a list of instructions that a computer carries out. Ours will need four:

1. Ask what it should remember.
2. Read the answer.
3. Add the answer to the end of a file.
4. Say that it is done.

This little program will grow through the whole book. By the end of part I it finds your notes again, later it serves several people, and in part III it answers questions about them. It is called **Aimee**, the "AI Memory Engine for Everyone". Right now there is no AI in it, no engine, and "everyone" is you. The name is ahead of the program, which happens in this trade.

You will write it three times, in Python, Go and Rust. If you work alone, you need nobody to set up your computer or to tell you whether something works, because you can start it and look. If you work with an AI, it matters just as much: what an AI suggests is only a suggestion until you have run it.

## Set up your workshop: editor, command line, three languages

You need three things: a place to write, a place to start programs, and the languages.

### The editor

Programs are plain text: letters, digits and punctuation, without fonts or page margins. A word processor such as Word is the wrong tool, because it stores the layout as well and likes to turn straight quotes into curly ones. You need an **editor**, a program for writing plain text.

Any editor will do. The one that came with your system is enough for this chapter: Text Editor on Ubuntu, Notepad on Windows. TextEdit on macOS works too, after you choose "Make Plain Text" in the "Format" menu. If you already have a favorite editor, keep it.

### The command line

The **command line** is the place where you start programs by typing their names. It lives in a window that is called Terminal on Linux and macOS. On Windows, open PowerShell. You type a line, press Enter, and the computer answers in text.

It looks old because it is old. It is still in daily use because a typed command can be written down, repeated, and sent to somebody else. "Click on the third icon from the left" does not travel nearly as well.

Make a folder for Aimee and go into it:

```console {os=all}
$ mkdir aimee
$ cd aimee
```

The `$` only shows that a command follows. Do not type it. `mkdir` makes a folder, `cd` changes into it. Both commands print nothing, and that is good news: many commands speak only when something goes wrong. Three more are enough for this chapter, and all five also work in PowerShell:

| Command | What it does |
|---|---|
| `mkdir aimee` | makes the folder `aimee` |
| `cd aimee` | goes into the folder `aimee`, and `cd ..` goes back out |
| `ls` | lists the files in the folder you are in |
| `cat notes.txt` | shows what is in the file `notes.txt` |
| `mv a.txt b` | moves the file `a.txt` into the folder `b` |

> **Tip:** Much trouble on the command line has one simple cause: you are in a different folder from your file. When a file "does not exist" although you can see it, type `ls` and check where you are.

### The three languages

Install as little as possible. Every program you install wants updates, takes up space, and is one more thing that can break. Python is enough to begin. You need Go and Rust only when you reach [their section](#the-same-program-in-go-and-rust), so you can also come back here then.

**Linux:** On Ubuntu, Python is already there. Go and Rust come from the package manager, the part of the system that installs and updates programs. `sudo` runs a command with the rights of the administrator, so it asks for your password. In our test, the two languages took up just under 1 GB. Other Linux systems have packages for them too, but the names may differ.

```console {os=Linux}
$ sudo apt install golang-go rustc
```

**macOS:** Python and Go each have an installer, on python.org [2] and go.dev [3]. For Rust, first install Apple's developer tools with the command below. Then run the command that rust-lang.org shows [4].

```console {os=macOS}
$ xcode-select --install
```

**Windows:** Python comes with the Python install manager, from python.org or the Microsoft Store [1]. Go has an installer on go.dev [3]. The installer of Rust, on rust-lang.org, also offers to install Visual Studio [4]. Say yes to that.

Rust brings company because it needs a *linker*, a tool that joins the parts of a finished program into one file. On macOS it comes with Apple's developer tools, on Windows with Visual Studio. On Ubuntu, it was installed along with `rustc`.

### Check first, then run

An installer is somebody else's program, and it often runs with full rights over your computer. So check it before the first start. Two checks sound alike and answer different questions:

- A *checksum* is a long number calculated from the content of a file. If one letter in the file changes, the number changes too. Compare it with the number on the download page, and you know that the file arrived complete. You do not know who made it: whoever can swap the file on the page can swap the number beside it as well.
- A *signature* tells you who published the file and that nobody has changed it since. Only the publisher can make it, with a secret key.

You rarely have to do this by hand. Ubuntu's package manager checks a signature that covers all packages, and refuses packages without one unless you insist [5]. On macOS, the installer of Python is signed, and the system checks that when you open it [2]. For a file with a checksum on its download page, as with Go, one command calculates the number:

| System | Command |
|---|---|
| Linux | `sha256sum FILE` |
| macOS | `shasum -a 256 FILE` |
| Windows, in PowerShell [6] | `Get-FileHash FILE` |

Rust's instructions for macOS use a shortcut that you will meet often: one line that downloads a program and runs it at once. That is convenient, and it takes away the moment in which you could have looked. At the least, make sure that you copied the line from rust-lang.org itself and not from a forum or an AI's answer.

How such a check works with real keys, and how you find out whether the key itself is genuine, is shown in the chapter ["Keys and Certificates in Operation"](https://github.com/rbe/security-book/blob/main/chapters/keys-and-certificates/content/keys-and-certificates.md) of the Security Book.

Close the terminal, open a new one, go back into the folder with `cd aimee`, and ask each language for its version. If you install Go and Rust later, ask only Python for now:

```console {os=all}
$ python3 --version
Python 3.14.4
$ go version
go version go1.26.8 linux/amd64
$ rustc --version
rustc 1.93.1 (01f6ddf75 2026-02-11) (built from a source tarball)
```

Your numbers may be higher.

**Windows:** The usual name there is `python`. The install manager also accepts `python3` [1], so that the commands of this chapter work as they stand.

## Ten lines of Python: statements and output

Open your editor, type these ten lines, and save them in the folder `aimee` as `aimee.py`. Do type them. Copying is faster, but typing makes you look at every character, and you will make your first mistakes while they are still cheap.

```python {file=aimee.py}
# Aimee, step 1: put one note into a text file.

print("What should I remember?")
note = input("> ")

# "a" means append: add at the end, keep what is there.
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write(note + "\n")

print("Noted:", note)
```

The four spaces before `file.write` belong to the program. In Python, they show that this line belongs to the one above.

All programs of this book are also in the repository [software-development-examples](https://github.com/rbe/software-development-examples), in one folder per chapter. This one is in `first-program`. Look there when your program refuses to work and you cannot find the difference.

What you have just typed is **source code**: the text of a program as people write and read it. Before you start it, write down what you think will happen. One sentence on paper is enough. Then run it:

```console {os=all}
$ python3 aimee.py
What should I remember?
> The main water valve is behind the washing machine.
Noted: The main water valve is behind the washing machine.
```

The sentence after `>` is what you type yourself. Did the program do what you wrote down? If so, you understood it. If not, you have just found something to learn, and that is worth more. This habit, *predict, then run*, goes through the whole book.

The program claims that it noted something. Do not take its word for it. Look:

```console {os=all}
$ cat notes.txt
The main water valve is behind the washing machine.
```

There is the proof. The file did not exist before, and now it holds your note.

### Line by line

A program is made of **statements**. Each statement is one step that tells the computer to do something, and Python carries them out from top to bottom:

| Statement | What it does |
|---|---|
| `print("What should I remember?")` | writes the text between the quotes on the screen |
| `note = input("> ")` | shows `> `, waits until you press Enter, and keeps what you typed under the name `note` |
| `with open("notes.txt", "a", ...) as file:` | opens the file for appending, creates it if it is missing, and closes it at the end |
| `file.write(note + "\n")` | writes the note and an end of line, which is spelled `\n` |
| `print("Noted:", note)` | writes `Noted:` and then the note on the screen |

Look at the quotes in the last line. `"Noted:"` with quotes is text and appears as it stands. `note` without quotes is a name, and Python puts in what is stored under it. Mixing up the two is a mistake that everybody makes once.

`encoding="utf-8"` says how letters are stored as numbers in the file. It makes sure that an `é` or an `ü` is still there when you open the file on another computer.

Run the program a second time with another note, and predict first what `notes.txt` will contain:

```console {os=all}
$ python3 aimee.py
What should I remember?
> Paint in the hall: chalk white, two coats.
Noted: Paint in the hall: chalk white, two coats.
```

If you expected two lines, you read the `"a"` correctly. What happens with a different letter there comes later in this chapter, and it is not pretty.

> **Careful:** `notes.txt` is a plain file. Everybody who can open it can read it, so passwords do not belong in it.

## Comments

Two lines in the program begin with `#`. They are **comments**: text for people, which Python skips. You can test this. Put a `#` in front of the first `print`, save, and run the program:

```console {os=all}
$ python3 aimee.py
> The library card is in the desk drawer.
Noted: The library card is in the desk drawer.
```

The question is gone. The statement is still in the file, but to Python it is now a comment. Programmers do this often when they look for a mistake: they switch a line off without deleting it. Remove the `#` again before you go on.

What belongs in a comment? Compare these two:

```python
# Open the file notes.txt.
# "a" means append: add at the end, keep what is there.
```

The first one repeats what the line below it says anyway. The second one tells you something that is easy to overlook and expensive to get wrong. A good comment gives the reason, or a warning, or something the code cannot say itself.

Comments have one weakness: nobody checks them. If you change the `"a"` and leave the comment, the program does one thing and the comment promises another. Python will not complain. So whoever changes a line also reads the comment above it.

This is especially true of code written by an AI, which usually comes with plenty of friendly comments. They tell you what the code is supposed to do. What it really does, you learn from the code and from running it.

## The same program in Go and Rust

If you have not installed Go and Rust yet, now is the time. The program stays the same: ask, read, append, confirm. You will meet these four steps again in both languages, in the same order. You do not have to understand every character.

### Go, piece by piece

Make a new file `aimee.go` in the same folder. Type the four pieces one below the other, with an empty line between them. The first one does nothing yet:

```go {file=aimee.go}
// Aimee, step 1: put one note into a text file.
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
)
```

`package main` says that this file is a program you can start. Under `import` stands the list of tools that Go should fetch: `bufio` reads line by line, `fmt` writes text, `log` reports errors, and `os` talks to the operating system, which looks after the files. Python has `print`, `input` and `open` always at hand. Go wants to know in advance.

Now the first two steps, ask and read:

```go {file=aimee.go}
func main() {
	fmt.Println("What should I remember?")
	fmt.Print("> ")

	input := bufio.NewScanner(os.Stdin)
	input.Scan()
	note := input.Text()
```

A Go program begins at `func main()`, wherever that stands in the file. The curly bracket opens what belongs to it, and the last line of the program closes it. `Println` ends the line, `Print` does not, so that you type your note right after the `> `. `os.Stdin` is the input from your keyboard. `input.Scan()` waits for one line, and `input.Text()` hands it over.

The third step takes the most space:

```go {file=aimee.go}
	file, err := os.OpenFile("notes.txt", os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
	if err != nil {
		log.Fatal(err)
	}
	defer file.Close()

	_, err = fmt.Fprintln(file, note)
	if err != nil {
		log.Fatal(err)
	}
```

`os.O_APPEND` is Python's `"a"`. The two words after it say: create the file if it is missing, and open it for writing only. `0o644` sets who may read the file on Linux and macOS: everybody may read it, only you may change it.

Opening returns two things, the file and `err`, a possible error. `if err != nil` means "if there was an error", and `log.Fatal` prints it and stops the program. The same check follows after writing, because the disk may be full by then. `defer file.Close()` closes the file at the end, whatever happens before that.

The last piece confirms, and the bracket closes `main`:

```go {file=aimee.go}
	fmt.Println("Noted:", note)
}
```

Predict what you will see, then run it:

```console {os=all}
$ go run aimee.go
What should I remember?
> The dentist moved to Mill Street 4.
Noted: The dentist moved to Mill Street 4.
```

### Rust, piece by piece

The file is called `aimee.rs`. It begins with a list of tools as well:

```rust {file=aimee.rs}
// Aimee, step 1: put one note into a text file.
use std::fs::OpenOptions;
use std::io::{self, Write};
```

`std` is the collection of tools that comes with Rust. From `fs`, the part for files, we take what opens a file, and from `io` what reads and writes.

Then ask and read:

```rust {file=aimee.rs}
fn main() -> io::Result<()> {
    println!("What should I remember?");
    print!("> ");
    io::stdout().flush()?;

    let mut line = String::new();
    io::stdin().read_line(&mut line)?;
    let note = line.trim_end();
```

Here too, everything begins at `main`. `io::Result` announces that the program may end with an error. Three things are new:

- Rust collects output and shows it only when a line is complete. `flush` says "show it now", because the line with `> ` is not complete.
- `line` is an empty text at first, and `read_line` fills it. `mut` allows that: in Rust, nothing changes unless you say so beforehand.
- `read_line` also delivers the end of the line, your press on Enter. `trim_end` cuts it off.

The small `?` at the end of a line does the same work as `if err != nil` in Go: if this step fails, `main` ends right here and passes the error on.

Append:

```rust {file=aimee.rs}
    let mut file = OpenOptions::new()
        .append(true)
        .create(true)
        .open("notes.txt")?;
    writeln!(file, "{note}")?;
```

This reads almost like a sentence: append, create if missing, open `notes.txt`. `writeln!` writes the note and an end of line. Rust closes the file by itself as soon as nobody needs it any more.

And confirm:

```rust {file=aimee.rs}
    println!("Noted: {note}");
    Ok(())
}
```

In the curly brackets, Rust puts in what is stored under the name `note`. `Ok(())` is the answer to the announcement in the first line of `main`: no error.

Rust takes two commands. The first one translates and leaves a new file named `aimee` in the folder. Every few years, Rust gets a new edition with slightly changed rules. `--edition 2024` names the one we use, so that the program still works when the next one comes:

```console {os=all}
$ rustc --edition 2024 aimee.rs
```

The second one starts it. The `./` means "in this folder":

```console {os="Linux, macOS"}
$ ls
aimee  aimee.go  aimee.py  aimee.rs  notes.txt
$ ./aimee
What should I remember?
> Bin day is Thursday now.
Noted: Bin day is Thursday now.
```

**Windows:** The new file is called `aimee.exe` there.

```console {os=Windows}
$ .\aimee.exe
```

### One file, three writers

All three programs have written to the same file. If you followed along, it now holds notes from every language:

```console {os=all}
$ cat notes.txt
The main water valve is behind the washing machine.
Paint in the hall: chalk white, two coats.
The library card is in the desk drawer.
The dentist moved to Mill Street 4.
Bin day is Thursday now.
```

The file does not say which language wrote which line. To the person using it, a program is what it does.

### What is the same, what is different

| Step | Python | Go | Rust |
|---|---|---|---|
| Ask | `print(...)` | `fmt.Println(...)` | `println!(...)` |
| Read | `input("> ")` | `input.Scan()` | `read_line(...)` |
| Open for appending | `"a"` | `os.O_APPEND` | `.append(true)` |
| Write | `file.write(...)` | `fmt.Fprintln(file, ...)` | `writeln!(file, ...)` |
| Comment | `# ...` | `// ...` | `// ...` |

The steps are the same, the spelling differs. That is good news for everything that follows: you learn an idea once, and in the next language you only look up how to write it.

Go and Rust need more lines because they want to know more from you: where the program begins, which tools it should fetch, and what should happen when something fails. Python can fail in the same places, but the ten lines do not show it.

The last difference is the biggest one. Python lets you forget that a file can refuse to open. Go and Rust put it in front of you.

## Interpreter and compiler: what happens between start and output

A processor understands neither Python nor Go nor Rust. It knows only *machine code*: very small instructions, stored as numbers. Somebody has to translate your source code, and there are two usual times to do it.

An **interpreter** is like a guide who travels with you and translates sentence by sentence, on every trip again. A **compiler** is like a translator who takes the whole book home and gives you a finished translation. After that you can read without the translator.

![Two rows. Python: at every start, python3 checks aimee.py, translates it and carries it out. Rust: rustc translates aimee.rs once into the file aimee, and at every start the processor carries out this file.](../images/from-text-to-output.svg)
*Figure: Both ways lead from the text to the same output. In the lower row, everything to the left of the dashed line happens only once.*

`python3` is an interpreter. `rustc` is a compiler, and so is the one inside `go`. `go run` hides it: it compiles, starts the result, and leaves no program behind in your folder. If you want to keep the program, tell Go so:

```console {os="Linux, macOS"}
$ go build -o aimee-go aimee.go
$ ./aimee-go
```

```console {os=Windows}
$ go build -o aimee-go.exe aimee.go
$ .\aimee-go.exe
```

> **Careful:** `-o aimee-go` sets the name of the finished file. Without it, Go would also call the file `aimee` and replace the one from Rust.

### The proof: take the source code away

If the figure is right, a compiled program must run without its source code, and a Python program must not. Move the three texts away:

```console {os=all}
$ mkdir away
$ mv aimee.py away
$ mv aimee.go away
$ mv aimee.rs away
```

Then start the compiled program, and after it the Python program:

```console {os="Linux, macOS"}
$ ./aimee
What should I remember?
> The main water valve is behind the washing machine.
Noted: The main water valve is behind the washing machine.
$ python3 aimee.py
python3: can't open file '/home/you/aimee/aimee.py': [Errno 2] No such file or directory
```

`./aimee-go` runs as well, and on Windows `.\aimee.exe` and `.\aimee-go.exe`. Now bring the texts back, with a dot for "this folder":

```console {os=all}
$ mv away/aimee.py .
$ mv away/aimee.go .
$ mv away/aimee.rs .
```

This has consequences in everyday work:

| | Interpreter | Compiler |
|---|---|---|
| After a change | just start again | translate again, then start |
| To run it elsewhere, you pass on | the source code, and the other person needs the interpreter | the finished program, for the same kind of system |
| Many mistakes show up | when the program reaches the line | before the program exists |

The second row has a trap. A program compiled for Linux does not run on Windows, because each system expects another kind of file. And if you change `aimee.rs` but forget `rustc`, you start the old program and wonder why your change does nothing. Everybody has lost an afternoon to that at some point.

### It is not quite that simple

Python also translates. Before it carries out the first line, it turns the whole file into *bytecode*, a compact intermediate form, and then works through that. Python's own manual calls the line between the two kinds of language "blurry" [8]. For now, this rule is enough: Python translates at the start, Go and Rust before it. What the intermediate form looks like is the subject of chapter @source-to-machine.

## Reading error messages: syntax and semantics

An error message feels like a bad grade. It is closer to a note from a colleague who looked at your program and tells you the line. You only have to read it, from top to bottom and all of it.

So let us make mistakes, on purpose and in a controlled way. Undo each one before you go on to the next.

### When the form is wrong

Delete the closing bracket at the end of line 4 in `aimee.py`, so that it reads `note = input("> "`:

```console {os=all}
$ python3 aimee.py
  File "/home/you/aimee/aimee.py", line 4
    note = input("> "
                ^
SyntaxError: '(' was never closed
```

Read it from the top:

1. **Where?** In the file `aimee.py`, line 4.
2. **Which place exactly?** The line is repeated, and the `^` points to the bracket that was opened.
3. **What?** `SyntaxError: '(' was never closed`. This bracket has no partner.

**Syntax** is the set of rules for the form of a language: which brackets come in pairs, where a colon goes, which words have a fixed meaning. "The valve is behind the" breaks the syntax of English. You can tell without knowing anything about valves.

Notice what is missing: the question "What should I remember?" did not appear, although it stands in line 3, before the mistake. Python checks the form of the whole file before it carries out the first line.

Repair it and make the same mistake in Go, in the line `fmt.Print("> ")`:

```console {os=all}
$ go run aimee.go
# command-line-arguments
./aimee.go:13:16: syntax error: unexpected newline in argument list; possibly missing comma or )
```

Go is brief: file, line 13, character 16, then the reason. The first line is only a heading. And in Rust, in the line `print!("> ");`, where both the bracket and the semicolon are now missing:

```console {os=all}
$ rustc --edition 2024 aimee.rs
error: mismatched closing delimiter: `}`
  --> aimee.rs:7:11
   |
 5 | fn main() -> io::Result<()> {
   |                             - closing delimiter possibly meant for this
 6 |     println!("What should I remember?");
 7 |     print!("> "
   |           ^ unclosed delimiter
...
22 | }
   | ^ mismatched closing delimiter

error: aborting due to 1 previous error
```

Rust draws a map. It noticed the problem in line 22, where a bracket of the wrong kind arrived, but its arrow leads you back to line 7, to the "unclosed delimiter" (a *delimiter* is a bracket here). This happens in every language: the computer reports the place where it could not go on, and the cause is often a little further up. If the line in the message looks fine, look at the one above it.

### When a name has no meaning

Repair the brackets. Then write `nite` instead of `note` in the very last `print` of `aimee.py`. The form is perfect now. Predict what will happen, and pay attention to the *file*:

```console {os=all}
$ python3 aimee.py
What should I remember?
> The spare key is with the neighbors.
Traceback (most recent call last):
  File "/home/you/aimee/aimee.py", line 10, in <module>
    print("Noted:", nite)
                    ^^^^
NameError: name 'nite' is not defined. Did you mean: 'note'?
```

A *traceback* shows the way to the place where the program stopped. Here the way is short. In long ones, read the last line first, because it says what happened, and then go through the rest from the top [7].

This time the program started. It asked, read and wrote, and stumbled only in line 10. Is the note in the file? Look:

```console {os="Linux, macOS"}
$ tail -n 1 notes.txt
The spare key is with the neighbors.
```

It is. (`tail -n 1` shows the last line of a file. PowerShell does not know it, but `cat notes.txt` does the job.) The program ended with an error *and* had already done half of its work. Somebody who sees only the message will type the note again and have it twice.

Now the same mistake in Go and Rust:

```console {os=all}
$ go run aimee.go
# command-line-arguments
./aimee.go:30:24: undefined: nite
$ rustc --edition 2024 aimee.rs
error[E0425]: cannot find value `nite` in this scope
  --> aimee.rs:20:23
   |
20 |     println!("Noted: {nite}");
   |                       ^^^^ help: a local variable with a similar name exists: `note`

error: aborting due to 1 previous error

For more information about this error, try `rustc --explain E0425`.
```

No question, no half-done work. The compiler refuses to make a program that contains a name without a meaning. That is what the third row of the table in [the last section](#interpreter-and-compiler-what-happens-between-start-and-output) was about.

### When the meaning is wrong

**Semantics** is what a piece of source code means, that is, what happens when it runs. The misspelled name was a mistake in the meaning that the computer could still notice. The worst mistakes are the ones it cannot notice.

Repair `nite`. Now replace the `"a"` in `aimee.py` with `"w"`. Both are allowed. Think of the notes you have collected so far, make a prediction, and run it:

```console {os=all}
$ python3 aimee.py
What should I remember?
> The bike lock code is in the blue folder.
Noted: The bike lock code is in the blue folder.
$ cat notes.txt
The bike lock code is in the blue folder.
```

All other notes are gone. `"w"` stands for write, and it empties the file first. There is no error message, because from Python's point of view there was no error. It did exactly what the program says, and it even confirmed it politely. Put the `"a"` back.

| Kind of mistake | Example | Who notices |
|---|---|---|
| Syntax | missing bracket | all three languages, before the first line runs |
| Semantics, a name without a meaning | `nite` | Go and Rust before the start, Python when it gets there |
| Semantics, a different meaning than you wanted | `"w"` instead of `"a"` | only you, by looking |

> **Remember:** No error message means that the computer was able to carry out the program. Whether it was the right program, you find out by looking at the result.

### Ask an AI about the message

An AI is good at explaining error messages, as long as it gets the whole story. Send the complete message, the program, and what you expected:

```text
I am learning Python. Below are my program and the complete error message.
I expected the program to print my note.
Explain what each line of the message means and which line of my program I
should look at. Do not write the corrected program. I want to fix it myself.
```

The last two sentences make the difference between a fixed program and a programmer who can fix programs. The answer may be wrong, so treat it as a prediction: change the line, run it, look at the file.

The third row of the table is where you need help most and where an AI has the least to go on. There is no message to send, so you have to say yourself what is wrong: "I expected the old notes to stay, and they are gone." For that, you must have looked.

> **Careful:** Read what you send before you send it. A message contains the names of your folders and often your own name, and a program that works with your notes can bring some of them along.

## What Python, Go and Rust are good at

Three languages for one file full of notes are two too many. They are in this book because each was built to solve a different annoyance:

| | Python | Go | Rust |
|---|---|---|---|
| Built for | getting something done quickly, in short programs that are easy to read [9] | the ease of a language like Python with the speed and safety of a compiled one [10] | fast programs with full control over memory, and a compiler that catches the dangerous mistakes [11] |
| Typical work | automating chores, working with data, trying out an idea | services on the network that do many things at once | command-line tools, parts that must be fast, small devices |
| You pay with | mistakes that appear only while the program runs | more lines, above all for errors | a strict compiler and a longer time to learn |
| In this book | leads in part I | leads in part II | joins wherever speed or memory matter |

Behind each of them stand people who were missing something. Guido van Rossum was looking for a hobby project for the week around Christmas in 1989, and began a successor to ABC, a language for teaching that could not be extended easily. That became Python [12]. Robert Griesemer, Rob Pike and Ken Thompson wrote the goals for Go on a whiteboard at Google in September 2007 [10]. Rust began in 2006 as a private project of Graydon Hoare, who worked for Mozilla, and Mozilla took it on in 2009 [13]. None of the three stayed the work of so few: by now, large communities develop them.

The row "You pay with" is an opinion, though one that you have just been able to check in three small programs. Every language costs something, and people who claim otherwise are usually selling theirs.

So which one is best? Best for what? For our four steps, it is Python: ten lines, no waiting. If the same program should run on a hundred computers without Python, that looks different. Later chapters say each time which language takes the lead and why.

The choice stays yours when an AI writes the code. Ask it for "a program that stores notes", and it will pick a language without asking you. You then have to install it, run it, and live with it.

## A new language every year

In 1999, Andy Hunt and Dave Thomas gave programmers a piece of advice in their book "The Pragmatic Programmer": learn a new programming language every year [14][15]. They compare knowledge to money that you invest: regularly, in different things, and with an eye on what has become outdated.

A group of programmers took it up together. They called it the **language of the year**, LOTY for short, and in 2002 they learned Haskell [15].

A new language every year sounds like collecting stamps. The gain lies somewhere else. You saw it in this chapter: only when you had seen Go and Rust did it become visible what Python had kept quiet about, namely that opening a file can fail. You go back to your old language with other eyes.

[CHECK: story from Ralf about a language that changed the way Ralf writes programs in all the others]

With an AI at hand, the advice has changed a little. A first program in an unknown language now takes a minute, including the parts you do not understand. That makes starting easier and fooling yourself easier too. The useful question is still the old one: what does this language make easy that was hard before, and what does it forbid?

The book follows the advice itself. Python, Go and Rust stay from beginning to end. Three guests come for a chapter each: Racket, Smalltalk and Haskell. At the end you choose your own language of the year.

## Exercise: say nothing and see what happens

You know what Aimee does with a note. What does it do with *no* note? You need the three programs in their repaired form. Make sure that `aimee.py` contains `"a"` again.

### Part A: predict (5 minutes)

There are two ways to say nothing:

1. You press only Enter.
2. You end the input without typing anything. On Linux and macOS, press Ctrl and D. On Windows, press Ctrl and Z, then Enter.

Copy this table onto paper and fill it in *before* you run anything. What appears on the screen, and what is added to `notes.txt`?

| | Python | Go | Rust |
|---|---|---|---|
| Only Enter: screen | | | |
| Only Enter: file | | | |
| End of input: screen | | | |
| End of input: file | | | |

### Part B: run (15 minutes)

Run all six cases, and look at the file after each one. With numbers in front, you can see empty lines too:

```console {os="Linux, macOS"}
$ cat -n notes.txt
```

**Windows:** Open `notes.txt` in the editor and look where the cursor can go.

### Part C: judge (10 minutes)

1. In which cases are the three programs not "the same program"?
2. Which behavior do you find right, and what should Aimee do instead? Write down one sentence for each of the two ways.
3. Send one of the programs to an AI and ask what it does when the input ends at once. Compare the answer with your table, not with your feeling.

<details>
<summary>Hints for the solution</summary>

**Only Enter.** All three behave alike. They show `Noted: ` with nothing after it and add an empty line to the file. An empty text is a text. Nobody told the programs that they should refuse it.

**End of input.** Here they differ. Python stops with an error, and nothing is written:

```console {os=all}
$ python3 aimee.py
What should I remember?
> Traceback (most recent call last):
  File "/home/you/aimee/aimee.py", line 4, in <module>
    note = input("> ")
EOFError
```

EOF stands for "end of file", here the end of the input. Your version may add a few words. Go and Rust print `Noted: ` and add an empty line, as if you had pressed Enter:

```console {os=all}
$ go run aimee.go
What should I remember?
> Noted: 
```

In Go, the call `input.Scan()` does report that nothing came. The program ignores it. In Rust, `read_line` returns the number of bytes it has read, here 0, and the program ignores that too. Both languages would have told us. We did not ask.

**Judge.** There is more than one good answer. One of them: with only Enter, Aimee says that a note needs some text, and writes nothing. At the end of input, it stops without an error message and without a new line. Either way, no empty line belongs in the file.

</details>

### How to check your solution

- Your table has twelve predictions, and beside each one stands what really happened.
- After all six runs, `notes.txt` has exactly five new empty lines: three from Enter, two from the end of input.
- Counter-check: run each program once more with a real note. All three must still store it.

If a prediction was wrong, write down in one sentence what you had assumed. That sentence is the result of this exercise. The table is only the way to it.

## Summary

- A program is a list of instructions, and source code is its text. The statements run from top to bottom.
- Comments are for people. Nobody checks whether they are true.
- An interpreter translates at every start. A compiler translates once and leaves a finished program that runs without the source code.
- Syntax is the form, semantics the meaning. The computer finds all mistakes in the form, some in the meaning, and never the difference between what you wrote and what you wanted.
- Read an error message completely: where, which place, what. The cause is often a little further up.
- Check a program before its first start, and look at the result after every run.

In the end, back to the bathroom. The water is still running, but this time you open `notes.txt`, and there it stands: behind the washing machine. You could of course have thought of that yourself. One does not, at such moments.

### Review questions

1. You change `aimee.rs`, start `./aimee`, and nothing is different. Why?
2. In `aimee.py`, the last line contains a misspelled name, and in another copy a bracket is missing there. In which of the two cases does a note still get into the file?
3. What does a matching checksum tell you about a downloaded file, and what does it not tell you?
4. An AI has written a program for you. It runs without an error message. What do you know now?
5. Why does Aimee need more lines in Go than in Python, although it does the same?

<details>
<summary>Answers</summary>

1. You started the old finished program. `rustc` has to translate the new text first.
2. With the misspelled name. Python notices it only when it reaches the last line, and by then the note is written. The missing bracket is a mistake in the form, and Python finds it before the first line runs.
3. The file is the same as the one the number was calculated from, so it arrived complete. It does not tell you who made it, if the number comes from the same page as the file.
4. That the computer was able to carry it out, this time and with this input. Whether it does what you wanted, only a look at the result shows.
5. Go wants to know where the program begins, which tools it should fetch, and what should happen when something fails. Python has the same questions but does not make you answer them.

</details>

### New terms

program, editor, command line, source code, statement, comment, interpreter, compiler, syntax, semantics, language of the year. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee accepts everything, even nothing, and it cannot do anything twice. In [the next chapter](#chapter-building-blocks), "The building blocks: variables, conditions and loops", it learns to refuse an empty note and to count the ones it has. That takes three building blocks, and most programs in the world are made of little else.

## Sources {-}

1. Python documentation, "Using Python on Windows", <https://docs.python.org/3/using/windows.html>
2. Python documentation, "Using Python on macOS", <https://docs.python.org/3/using/mac.html>
3. Go documentation, "Download and install", <https://go.dev/doc/install>
4. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, section "Installation", <https://doc.rust-lang.org/book/ch01-01-installation.html>
5. Debian, manual page apt-secure(8), <https://manpages.debian.org/stable/apt/apt-secure.8.en.html>
6. Microsoft, PowerShell documentation, "Get-FileHash", <https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/get-filehash>
7. Python tutorial, "Errors and Exceptions", <https://docs.python.org/3/tutorial/errors.html>
8. Python documentation, "Glossary", entries "bytecode" and "interpreted", <https://docs.python.org/3/glossary.html>
9. Python tutorial, "Whetting Your Appetite", <https://docs.python.org/3/tutorial/appetite.html>
10. Go documentation, "Frequently Asked Questions", <https://go.dev/doc/faq>
11. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Introduction", <https://doc.rust-lang.org/book/ch00-00-introduction.html>
12. Guido van Rossum: foreword to "Programming Python", first edition, 1996, <https://python.org/doc/essays/foreword/>
13. Graydon Hoare: "rust-prehistory", the early history of Rust, published in 2016, <https://github.com/graydon/rust-prehistory>; for Hoare's work at Mozilla, Clive Thompson: "How Rust went from a side project to the world's most-loved programming language", MIT Technology Review, 14 February 2023, <https://www.technologyreview.com/2023/02/14/1067869/rust-worlds-fastest-growing-programming-language/>
14. Andrew Hunt, David Thomas: The Pragmatic Programmer, Addison-Wesley, 1999, second edition 2019, topic "Your Knowledge Portfolio"
15. Pat Eyler: "New Year, New Language", Linux Journal, 2 January 2003, <https://www.linuxjournal.com/node/6536>

The scene with the washing machine and all notes are invented.
