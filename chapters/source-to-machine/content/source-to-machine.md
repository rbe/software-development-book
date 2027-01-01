# Compilers and build tools: from source code to the machine

**Learning goal:** After this chapter you can describe the way from source code to processor instruction and build a program of several parts from scratch.

**Prerequisites:** chapters @memory, @algorithms and @query-language, and your folder `aimee` as a Git repository with `collection` and `splitter` in it. You need Go, Rust, the C compiler and pytest, all of which you have used before. [The section on build tools](#build-tools-for-python-go-rust-and-c) installs `make`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS on a 64-bit PC (x86-64) with gcc 15.2.0 (called `cc` there), clang 21.1.8, Go 1.26.8, Rust 1.93.1, Python 3.14.4, pytest 9.0.2, Node.js 22.22.1 and GNU Make 4.4.1. The Makefile also ran with GNU Make 3.81. The instructions for ARM were produced there but not run. On 1 January 2027, the programs also passed their tests on macOS and Windows, the steps with the C compiler on Windows only under WSL. Nobody has followed the steps there by hand. State: December 2026.

## Works on my machine: what a build does

Thea runs the repair café in the parish hall. Forty people have written down how they brought a toaster back to life, and nobody finds anything. You offer Aimee. Thea clones your repository, as chapter @versions shows, and asks it for the ladder:

```console {os=all}
$ python3 aimee.py --notes collection search ladder
Build the query program first: go build -o bin/ ./cmd/aimee-query
$ go build -o bin/ ./cmd/aimee-query
go: command not found
```

"It works on my machine", you say. That is true, and it is no use to Thea. On your computer there is a folder `bin` with a program that you built weeks ago. Git ignores it, for good reasons. There is also Go, installed in chapter @first-program and long forgotten.

A *build* is everything that happens between the source code and the program you can start: translating, joining the pieces, putting the result in its place. Yours lives in your memory and in the history of your command line. By the end of this chapter it is in a file, and one command does it, for Thea or for you on the next computer.

As long as you are the only programmer, nobody else can say how your program is built, and in half a year you will have forgotten it too. An AI that works for you starts builds all day, and now and then it gets stuck on a message from a compiler or a linker. You can only help if you know which of the many steps has failed. So we take the build apart first and put it together afterwards.

## Compiler, interpreter, bytecode, JIT

Make a folder `parts` in `aimee` for the experiments of this chapter, and go into it. We follow one small function through several languages. Here it is in C:

```c {file=parts/minutes.c}
int minutes(int hours, int rest) {
    return hours * 60 + rest;
}
```

There are three ways to get from here to a processor:

![Three rows, divided into "before the start" and "while the program runs". Go, Rust and C: a compiler makes machine code before the start, and the processor carries it out. Python: the source code becomes bytecode, and a virtual machine reads each step. JavaScript in Node: the same, but a JIT compiler makes machine code from busy functions.](../images/compilation.svg)
*Figure: The three ways differ in what is left to do while the program runs. In the third, the translation goes on while the program is already working.*

Go, Rust and C go the first way, which you know from chapter @first-program: a compiler does all of the translation in advance. The other two need a closer look.

### Bytecode, and a machine made of software

Save the function in Python as `minutes.py`:

```python {file=parts/minutes.py}
def minutes(hours, rest):
    return hours * 60 + rest
```

The module `dis` shows what Python makes of it. This is the part that belongs to the function:

```console {os=all}
$ python3 -m dis minutes.py
...
  2           LOAD_FAST_BORROW         0 (hours)
              LOAD_SMALL_INT          60
              BINARY_OP                5 (*)
              LOAD_FAST_BORROW         1 (rest)
              BINARY_OP                0 (+)
              RETURN_VALUE
```

This is **bytecode**: a list of small steps, made for a program to read. No processor understands it. The steps are carried out by a **virtual machine**, a computer that exists only as software [1]. The program `python3` contains both: a compiler that turns your text into bytecode, and the virtual machine that works through it. What we have called the interpreter is these two together.

Where are `hours` and 60 multiplied? On a stack. Each `LOAD` puts a value on top. An operation takes the top two away and puts its result there. You can build such a machine yourself. Its program is a list:

```python {file=parts/tiny.py}
MINUTES = [
    ("LOAD", "hours"),
    ("NUMBER", 60),
    ("MULTIPLY", None),
    ("LOAD", "rest"),
    ("ADD", None),
    ("RETURN", None),
]
```

And this is the whole machine:

```python {file=parts/tiny.py}
def run(program, variables):
    stack = []
    for name, operand in program:
        match name:
            case "LOAD":
                stack.append(variables[operand])
            case "NUMBER":
                stack.append(operand)
            case "MULTIPLY":
                stack.append(stack.pop() * stack.pop())
            case "ADD":
                stack.append(stack.pop() + stack.pop())
            case "RETURN":
                return stack.pop()
```

Write down the stack after each of the six steps for 2 hours and 15 minutes. The last line of the file prints the result:

```console {os=all}
$ python3 tiny.py
135
```

In chapter @query-language, your interpreter walked over a tree. This one walks along a list, which is shorter to store and quicker to follow. Real machines of this kind also have steps that jump, for `if` and loops.

Bytecode buys something. The same list runs on every computer that has the same virtual machine, whatever processor is in it. And the machine can look after the program: it checks indexes, clears up memory, and can say in which line something went wrong. Java and Smalltalk are built this way too. It costs time, because every step is first read and decided on before anything is multiplied.

Python's bytecode is private to one version of Python, and nobody promises that it stays the same [1]. So you pass on the source code, and each computer makes its own bytecode. The files that you find in `__pycache__` hold it. They save the translation at the next start, and they can always be made again.

### JIT: translate what is worth it

A program spends most of its time in few places. So a virtual machine can count which functions are called often and translate only those into machine code, while the program is running. This is **just-in-time compilation**, JIT for short. JavaScript in the browser gets its speed this way [2].

The program `loop.js` calls `minutes` a hundred million times and measures the time. The function is the same as before:

```javascript {file=parts/loop.js}
let sum = 0;
for (let i = 0; i < 100_000_000; i++) {
  sum += minutes(i % 24, i % 60);
}
```

Node.js runs JavaScript outside the browser. You need it only for this measurement (`sudo apt install nodejs` on Ubuntu), so reading along is fine. The option `--jitless` switches the JIT off. That is our counter-check:

```console {os=all}
$ node loop.js
71949995760 in 266 ms
$ node --jitless loop.js
71949995760 in 4915 ms
```

The sum is the same, and without the JIT it took about eighteen times as long on our test machine. (Node prints a warning about another option, left out here.)

A JIT compiler even knows something that an ordinary compiler does not: how the program has been used so far. If `hours` was a number in the first thousands of calls, it writes machine code for numbers, with a quick check in front. If a text arrives one day, the check fails, and the machine goes back to the bytecode. The price is a slow start, more memory for the translations, and running times that are harder to predict.

And Python? Since version 3.13 it has had a JIT compiler, which is still marked as experimental. The manual of 3.14 speaks of anything between 10 percent slower and 20 percent faster [3]. On Ubuntu it is built in and switched off.

| | Compiler | Bytecode only | Bytecode and JIT |
|---|---|---|---|
| In this book | Go, Rust, C | Python | JavaScript |
| You pass on | machine code for one kind of system | source code; the bytecode fits only one version | source code |
| Start | at once | short translation | short translation, then warming up |
| Long calculations | fast | slow | fast after a while |

"Compiled" and "interpreted" thus describe a tool more than a language. There are interpreters for C, and nobody forbids a compiler for Python.

## Machine instructions and registers

What does a processor get to see? Ask the C compiler for its result in readable form. `-S` stops before the numbers, `-O1` cleans up a little, and `-masm=intel` chooses the notation of the manufacturer:

```console {os="Linux, macOS"}
$ cc -O1 -S -masm=intel minutes.c
```

The file `minutes.s` has many lines that begin with a dot. Those are notes for other tools. Without them, this is left on our PC:

```text
minutes:
	endbr64
	imul	edi, edi, 60
	lea	eax, [rdi+rsi]
	ret
```

Each line is one **machine instruction**, a single step that the processor itself can carry out. In memory it is a number of a few bytes. This way of writing it, with a short name for each instruction, is called **assembly language**, and the program that turns it into numbers is an *assembler*.

That an instruction is a number in memory, just like the data, is what lets a compiler write a program as if it were a text. The idea is called the **stored program**. John von Neumann described it in 1945 in the draft of a report on a planned computer, the EDVAC [4], and many books speak of the *von Neumann architecture*. The draft went around with von Neumann's name alone. The computer was being planned by a group at the Moore School in Philadelphia, with J. Presper Eckert and John Mauchly, and the draft is "often described as the collective work" of that group [5].

`edi`, `esi` and `eax` are **registers**: places for a single value inside the processor. A 64-bit PC has sixteen of them for general use. They have no address, and nothing is closer to where the calculation takes place, so compilers try to keep everything in them that is needed at the moment. `rdi` and `rsi` are the same places as `edi` and `esi`, seen in their full width of 64 bits.

| Instruction | What it does |
|---|---|
| `endbr64` | marks an allowed target for jumps, a protection against attacks |
| `imul edi, edi, 60` | multiplies `edi` by 60, result in `edi` |
| `lea eax, [rdi+rsi]` | adds the two, result in `eax` |
| `ret` | goes back to the caller |

Nobody has told you that `hours` is in `edi`. It is an agreement among all programs on the system: the first whole number goes into `edi`, the second into `esi`, and the result comes back in `eax`. Without such an agreement, code from two compilers could not work together.

The names `hours` and `rest` have gone, and so has `int`. The processor knows no types and no variables. It adds what is in the registers, whether that makes sense or not. You know the consequences from chapter @memory.

### Another processor, another language

Phones, and Macs with Apple's own chips, have ARM processors. `clang` can write for those on a PC too. This is the same function for ARM, produced with `clang --target=aarch64-linux-gnu -O1 -S minutes.c`:

```text
minutes:
	mov	w8, #60
	madd	w0, w0, w8, w1
	ret
```

There are other registers and other instructions. `madd` multiplies and adds in one go. So a program for one of the two processors means nothing to the other.

To write a program for a computer you do not have is called *cross compilation*, and in Go it takes two settings. Back in `aimee`, build the query program for a Windows computer with an ARM processor, and ask `file` what it is:

```console {os="Linux, macOS"}
$ cd ..
$ GOOS=windows GOARCH=arm64 go build -o query.exe ./cmd/aimee-query
$ file query.exe
query.exe: PE32+ executable for MS Windows 6.01 (console), ARM64, 14 sections
```

Two things had to fit: the processor, and the operating system with its own form of file. Now you can explain what the table in chapter @first-program only claimed: a finished program runs on the same kind of system and on no other.

You will rarely write assembly language. Reading a few lines of it is useful when you want to know what a compiler has really done, and the exercise has a surprise of that sort.

## Linking: many files, one program

`minutes.c` has no `main`, so it is not a program yet. The other half is in `show.c`:

```c {file=parts/show.c}
#include <stdio.h>

int minutes(int hours, int rest);

int main(void) {
    printf("%d minutes\n", minutes(2, 15));
    return 0;
}
```

The line above `main` only announces the function: there will be one with this name, these parameters and this result. So the compiler can translate a call to something it has never seen. Compile each file by itself. `-c` means "compile only", and `nm` lists the names in the result:

```console {os=Linux}
$ cd parts
$ cc -c minutes.c
$ cc -c show.c
$ nm minutes.o
0000000000000000 T minutes
$ nm show.o
0000000000000000 T main
                 U minutes
                 U printf
```

The two new files are *object files*: machine code with gaps. `T` stands for a function that is here, `U` for one that is undefined. In `show.o`, the call to `minutes` leads nowhere for now.

The **linker** joins object files into one program. It gives every function its place and fills each gap with the address of the function that has the right name:

```console {os="Linux, macOS"}
$ cc minutes.o show.o -o show
$ ./show
135 minutes
```

`cc` calls the linker for you, which is why you have never seen it. What it says when a piece is missing is a question for the exercise. Remember for now that its messages look different from those of the compiler: they name a function and an object file, and usually no line.

### The linker believes in names

In 1952, Grace Hopper presented a paper with the title "The Education of a Computer" [6]. Programs were assembled from proven pieces of code, and every address in a piece had to fit its new place. That took weeks and invited mistakes. Hopper gave the work to the machine itself. From a short description, it fetched the pieces from a library, corrected the addresses, and put a finished program together: "the compiling routine is the programmer" [6]. Hopper called this compiling. In today's words, much of it is the work of a linker.

A machine that joins pieces does not understand them. In C you can see how little it knows. This file is faulty on purpose, because it announces `minutes` with only one parameter:

```c {file=parts/careless.c}
int minutes(int hours);

int main(void) {
    printf("%d minutes\n", minutes(2));
    return 0;
}
```

```console {os="Linux, macOS"}
$ cc careless.c minutes.o -o careless
$ ./careless
321385200 minutes
```

No message at all. The compiler saw only the announcement, and the linker compares only names. `minutes` took its second number from `esi`, where something else was lying around. Your number will differ. In C, one remedy is to write the announcement once, in a *header file* that both sides include. Go and Rust record the types of each package along with its code, so there this program would not be built.

### What a build does against a buffer overflow

Chapter @memory ended a buffer overflow with the message `stack smashing detected`. The guard behind that is put in by the compiler [7]. Let us build Bruno's splitter without it:

```console {os=Linux}
$ cd ../splitter
$ cc -fno-stack-protector split.c -o split-open
$ ./split-open < ../new.txt
pay
the
kraftfahrzeughaftpflicht
by
friday.
$ cd ..
```

It does not even crash. The word is cut off, because the overflow has changed the variable `length`, and the program carries on with a wrong number. With the guard, you at least got a loud stop. Three protections usually work together:

| Who | What | What it makes harder |
|---|---|---|
| Compiler | a guard value behind the buffers on the stack | returning to an address that was overwritten |
| Compiler and system | code, stack and heap at a new random place at each start | knowing where to jump to |
| Linker and system | data cannot be carried out as code | bringing instructions along in the input |

None of them repairs the mistake. The guard notices the damage only when the function ends, and in `neighbor.c` it noticed nothing, because the overflow stayed inside the struct. An attack turns into a crash, and for a service that others rely on, a crash is damage too. How attackers proceed, and what is left to do then, is in the chapter ["Understanding Common Attacks"](https://github.com/rbe/security-book/blob/main/chapters/common-attacks/content/common-attacks.md) of the Security Book.

## Libraries and dependencies

Where did `printf` come from? We did not write it, and `nm` lists it as undefined. It is in the C library. A **library** is a collection of finished code that other programs use, and it has no `main` of its own. It can get into a program in two ways:

- *Static*: the linker copies the code into the program. The file is larger and needs nothing else.
- *Dynamic*: the program only notes the name of the library. The system looks for it at every start. Many programs share one copy, and an update repairs all of them at once.

`ldd` shows which libraries a program will ask for:

```console {os=Linux}
$ ldd parts/show
	linux-vdso.so.1 (0x00007fd33cfa7000)
	libc.so.6 => /usr/lib/x86_64-linux-gnu/libc.so.6 (0x00007fd33cd75000)
	/lib64/ld-linux-x86-64.so.2 (0x00007fd33cfa9000)
$ ldd bin/aimee-query
	not a dynamic executable
```

The Go program has everything inside. You can copy it to another Linux computer with the same kind of processor, and it runs. The dynamic one can be caught out. Turn `minutes.c` into a library of its own, link against it, and predict what happens at the start:

```console {os=Linux}
$ cd parts
$ cc -shared -fPIC minutes.c -o libminutes.so
$ cc show.c -L. -lminutes -o show-lib
$ ./show-lib
./show-lib: error while loading shared libraries: libminutes.so: cannot open shared object file: No such file or directory
$ LD_LIBRARY_PATH=. ./show-lib
135 minutes
$ cd ..
```

The build went well, and the program does not start. The linker found the library, because `-L.` told it to look here. At the start, the system looks only in its own places. `LD_LIBRARY_PATH` adds one for this call.

**macOS:** `show-lib` starts at once there, because the linker has noted the name `libminutes.so`, and the system looks for it in the folder in which you stand. Start it from one folder higher, with `parts/show-lib`, and it stops with `Library not loaded: libminutes.so`.

A program that runs for you and reports a missing `.so` on another computer (on Windows a `.dll`) has exactly this problem.

### What is there while the program runs

A language brings some code that has to be present whenever a program runs: it starts `main`, provides memory, clears it up. This is the **runtime**.

| | The runtime | Where it is |
|---|---|---|
| C | a little code around `main` and the C library | mostly on the system |
| Rust | also small, no garbage collection | in the program |
| Go | garbage collection, goroutines (a later topic), checks | in every program [8] |
| Python | the virtual machine and the garbage collection | in `python3`, which must be installed |

That explains the sizes on our machine: `show` has 16 kilobytes, `aimee-query` 2.8 megabytes. It also explains Thea's trouble. With Python, the *user* needs the runtime. With Go and Rust, only whoever *builds* needs the tools.

### Code from other people

A **dependency** is something your program cannot be built or run without. Often this means other people's libraries, and those have dependencies of their own. Ask Python what pytest needs:

```console {os=all}
$ python3 -c "from importlib.metadata import requires; print(requires('pytest'))"
[..., 'iniconfig>=1.0.1', 'packaging>=22', 'pluggy<2,>=1.5', 'pygments>=2.7.2', ...]
```

You wanted one package and got five. `>=22` means "version 22 or newer", so the same command brings something else next year. That is why tools keep two files. In one, you write what you want. In the other, the tool notes the exact versions it chose. In Rust they are `Cargo.toml` and `Cargo.lock` [9]. In Go, `go.mod` holds the exact versions, and `go.sum` the checksums of what was fetched [10]. Both belong in the repository, so that others build with the same pieces.

Aimee in Go and Rust has got by with the standard libraries so far. Each new dependency saves work and lets somebody else write part of your program, at their pace and with their mistakes. An AI adds one with a single line. Ask what it is needed for before you accept that line.

## Build tools for Python, Go, Rust and C

A **build system** knows the parts of a program, what each one is made from, and which command makes it. Then it does only what is necessary. Each of our languages has its own habit:

| | Tool | It reads | Typical commands |
|---|---|---|---|
| Go | the command `go` | `go.mod` | `go build`, `go test` |
| Rust | Cargo | `Cargo.toml` | `cargo build`, `cargo test` |
| Python | `venv` and `pip` | `pyproject.toml` | `python3 -m venv .venv`, then `pip install` in it |
| C | none that comes with the language, often `make` | `Makefile` | `make` |

`venv` makes a folder with its own set of packages for one project, so that two projects can need different versions. On Ubuntu, `sudo apt install python3-venv` adds the part of Python that it needs. Aimee needs no package while it runs, so it can wait. So can Cargo, since our splitter is a single file for now.

Aimee has parts in three languages, and no tool of a single language covers them all. **make** does not care about languages. It appeared at Bell Laboratories in the 1970s, where Stuart Feldman wrote it because people lost track of which files had to be compiled again after a change [11].

**Linux:** `sudo apt install make` installs it.

**macOS:** It comes with Apple's developer tools, which you have since chapter @first-program. It is the old version 3.81 there, and our file works with that. It compares the times of files in whole seconds only, so a change within the same second as the last build goes unnoticed.

**Windows:** There is no `make`, and our file also uses commands that PowerShell does not know. The simplest way is the Linux inside Windows from chapter @memory, with Go, Rust and pytest installed in it. Without it, run the two build commands by hand and call the second program `bin/split.exe`. They are also in the file `README.md` of this chapter.

### A Makefile for Aimee

Make reads a file called `Makefile`. Begin with this one in the folder `aimee`:

```make {file=Makefile}
GO_FILES := go.mod $(wildcard query/*.go cmd/aimee-query/*.go)

.PHONY: all test clean

all: bin/aimee-query bin/split
```

The heart of a Makefile is the *rule*. Before the colon stands the *target*, what is to be made. After it are the *prerequisites*, what it is made from. The first target is the one that a plain `make` aims for, here `all`, and it needs two programs. `$(wildcard ...)` lists the files that exist, and `GO_FILES` is a name for the list. `.PHONY` says that `all`, `test` and `clean` are only names and no files.

Below the first line of a rule come the commands, the *recipe*:

```make {file=Makefile}
bin/aimee-query: $(GO_FILES)
	go build -trimpath -o bin/ ./cmd/aimee-query

bin/split: splitter/split.rs
	mkdir -p bin
	rustc --edition 2024 -O -o bin/split splitter/split.rs
```

Read the second rule aloud: `bin/split` is made from `split.rs`, and if it is missing or older than that file, run these two commands. `-trimpath` is explained in [the next section](#reproducible-builds). `mkdir -p` makes the folder unless it is there.

> **Careful:** Each command begins with a tab. Four spaces look the same and give `*** missing separator. Stop.` Many editors turn a tab into spaces unless you tell them not to.

The last two rules make nothing. They do something:

```make {file=Makefile}
test: all
	go test ./query ./cmd/aimee-query
	python3 -m pytest -q

clean:
	rm -rf bin
```

`test` needs `all`, so nobody can test an old program by accident. The packages are named one by one. `./...` would mean all of them, and that would include the loose `.go` files from earlier chapters in your folder, several of which have a `main`. `rm -rf bin` deletes the folder `bin` without asking, and what is in it can be made again.

## Copy a new state and keep your own

One part had no test yet, the splitter in Rust. We have written one, and you copy it. From now on you will often copy new files into `aimee`, and some of them replace files in which your own work is. So make a habit of four steps: commit your work, make a branch, copy, and look at what was replaced.

```console {os=all}
$ git add Makefile parts/*.c parts/*.py parts/*.js
$ git commit -m "Makefile, and experiments with compilers"
$ git switch -c build
```

Now copy `test_splitter.py`, `README.md` and `.gitignore` from the folder `source-to-machine` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). Then look:

```console {os=all}
$ git diff --stat
 .gitignore |  7 +++++++
 README.md  | 14 ++++++++++----
 2 files changed, 17 insertions(+), 4 deletions(-)
```

This list has only files that were there before and are different now. Your numbers depend on what you had in them. New files appear in `git status`. `git diff README.md` shows with a minus what has gone. If a line of your own is among it, type it in again below, or take your whole file back with `git restore README.md`. **What changed:**

| File | What it does |
|---|---|
| `test_splitter.py` | new: compares the words of `bin/split` with those of `text.py`, for all forty notes |
| `README.md` | says how Aimee is built, with make and without |
| `.gitignore` | keeps object files and the programs in `parts` out of the repository |

Your `bin` still holds the program from chapter @query-language, so begin by clearing it away:

```console {os="Linux, macOS"}
$ make clean
rm -rf bin
$ make
go build -trimpath -o bin/ ./cmd/aimee-query
mkdir -p bin
rustc --edition 2024 -O -o bin/split splitter/split.rs
```

Make shows each command before it runs it. Now predict what a second `make` does, and then a third one after a change in `split.rs`. `touch` sets the time of a file to now, which is enough of a change for make:

```console {os="Linux, macOS"}
$ make
make: Nothing to be done for 'all'.
$ touch splitter/split.rs
$ make
mkdir -p bin
rustc --edition 2024 -O -o bin/split splitter/split.rs
```

![On the left the sources, on the right the goals. go.mod and the Go files lead to bin/aimee-query, which is newer than they are. splitter/split.rs has just been changed, so bin/split is older and is built again. Both programs lead to all, and all leads to test.](../images/build-graph.svg)
*Figure: Make goes from the goal back to the sources and compares times. Only the red path is work.*

You wrote no sequence here. You said what depends on what, and make worked out the order. This is the declarative style from chapter @declarative, and the picture is a graph, as in chapter @data-structures.

```console {os="Linux, macOS"}
$ make test
go test ./query ./cmd/aimee-query
ok  	example.org/aimee/query	0.009s
?   	example.org/aimee/cmd/aimee-query	[no test files]
python3 -m pytest -q
...............x.x...x.....................                              [100%]
40 passed, 3 xfailed in 0.75s
```

A test needs its counter-check. Write `Wrds` for `Words` in the first case of `query/match.go`, and run `make`:

```console {os="Linux, macOS"}
$ make
go build -trimpath -o bin/ ./cmd/aimee-query
# example.org/aimee/query
query/match.go:24:15: note.Wrds undefined (type Note has no field or method Wrds)
make: *** [Makefile:8: bin/aimee-query] Error 1
```

Read this from the inside out. The third line is from the Go compiler and holds the reason. The last one is from make: the recipe in line 8 failed, for this target. Make stops there. People often send only the last line to a colleague or an AI, and it is the one that says least. Repair the word.

### What make does not see

Make compares times and nothing else. If you change an option in the `Makefile` or install a newer compiler, no source file is newer, and it does nothing. The exercise shows a worse case. When a result seems impossible, start with `make clean`, then `make`. If that helps, a line is missing among the prerequisites.

## Reproducible builds

Thea has a program now. Can Thea check that it was really made from the source code in the repository, with nothing added? Yes, if everybody who builds the same source code in the same way gets the same file, byte for byte. That is a **reproducible build** [12].

You might expect that of any compiler. Try it with `parts/built.c`, whose `main` has one interesting line:

```c {file=parts/built.c}
    puts("Built at " __TIME__);
```

The compiler replaces `__TIME__` with the time of the build. Compile the file twice, with a few seconds between, and compare the checksums:

```console {os=Linux}
$ cc parts/built.c -o parts/built
$ sha256sum parts/built
28d46b4a082fc205a94f31320bee1d80b77b72d1a92fefb27d4d909e6b0dfc3d  parts/built
$ cc parts/built.c -o parts/built
$ sha256sum parts/built
2e2c08b1f76e366f650f50ef10b883fb8ab0db3b0648e5f203a2dd64fb7b5faf  parts/built
```

Same source code, same compiler, two programs. The time was an input that nobody had thought of. The folder is another: Go writes the paths of the source files into the program, so that error messages can name them. Your `/home/you/aimee` is then in there, and Thea's folder has another name. `-trimpath` leaves the paths out. The developers of Go removed such hidden inputs from their own build one after another, until everybody could rebuild their published files exactly [13].

Is Aimee reproducible? Copy the whole folder, build in both places, and compare:

```console {os=Linux}
$ cp -r ../aimee ../other
$ make clean
$ make
$ sha256sum bin/aimee-query bin/split
$ cd ../other
$ make clean
$ make
$ sha256sum bin/aimee-query bin/split
$ cd ../aimee
```

On our machine the sums agree in pairs. Yours will be different from ours, but the same in your two folders. For the counter-check, build in both without the option, with `go build -o bin/query-paths ./cmd/aimee-query`, and the sums differ.

What still counts as an input is the version of the compiler, the options, and the versions of all dependencies. Go also writes the commit into the program when it builds in a Git repository. `go version -m bin/aimee-query` shows it, so you can always find out which state a program was made from. Write the needed versions into `README.md`, as our example does.

> **Remember:** A build is a program too. Its inputs are the source code, the tools and their versions. Whatever else it depends on is a mistake waiting for another computer.

## Exercise: take the build apart

### Part A: where is the `if`? (15 minutes)

At the repair café, people come and chairs run out. Save this as `parts/missing.c`:

```c {file=parts/missing.c}
int missing(int people, int chairs) {
    if (people > chairs) {
        return people - chairs;
    }
    return 0;
}
```

1. Guess how many instructions it becomes, and how the processor decides between the two answers.
2. Build it with `cc -O0 -S -masm=intel missing.c` and read `missing.s`. Then do it again with `-O1`. On a computer with an ARM processor, leave out `-masm=intel`.
3. Find the comparison in both. Which one jumps? Where is the 0?

### Part B: a piece too few, a piece too many (10 minutes)

Write down what each command will say, and which name it will mention, before you run it in `parts`:

1. `cc show.o -o show`
2. `cc minutes.o minutes.o show.o -o show`
3. Delete the line in `show.c` that announces `minutes`, then `cc -c show.c`

Who is speaking in each case, the compiler or the linker?

### Part C: a file disappears (10 minutes)

Build Aimee with `make`. Then move `query/words.go` out of the way with `mv query/words.go parts`. What will `make` say now? And `make test`? And `make clean` followed by `make`? Move the file back at the end.

### Part D: Thea's computer (15 minutes)

Commit everything that `git status` lists and that belongs to Aimee, above all `test_splitter.py` and `splitter/split.rs`. Bring it to the main line with `git switch main` and `git merge build`. Clone your repository into a new folder with `git clone aimee fresh`, one level above `aimee`, and run `make test` there. Then add a target `check` that looks at the code without running it, with `go vet ./query ./cmd/aimee-query` and `mypy --strict aimee.py`. For this target there is no solution here, but keep it: the next chapters will replace the `Makefile`, and you carry it over.

<details>
<summary>Hints for the solution</summary>

**Part A.** With `-O0`, the compiler follows your text. It stores both numbers on the stack, compares with `cmp`, and `jle` jumps to the second answer if the first number is "less or equal". With `-O1`, our gcc wrote this:

```text
missing:
	endbr64
	mov	eax, edi
	sub	eax, esi
	cmp	edi, esi
	mov	edx, 0
	cmovle	eax, edx
	ret
```

The `if` has gone. The processor calculates the difference in any case, puts a 0 beside it, and `cmovle` takes the 0 over if the comparison says so. No jump is needed. The compiler may rearrange your program as it likes, as long as the result is the same.

**Part B.** The first two messages come from the linker (`ld`), shortened here:

```text
show.c:(.text+0x13): undefined reference to `minutes'
minutes.c:(.text+0x0): multiple definition of `minutes'; ...
```

On macOS, the linker says it in other words: `Undefined symbols`, with `"_minutes", referenced from`, and `duplicate symbol '_minutes'`.

The third comes from the compiler, with a line number: `implicit declaration of function ‘minutes’`. For the third one, the missing function does not matter yet, since nothing is linked.

**Part C.** `make` says `Nothing to be done for 'all'`. A file that is gone is not newer than anything, and `$(wildcard ...)` no longer lists it. `make test` fails, because `go test` compiles for itself: `undefined: normalize` and more. After `make clean`, `make` fails with the same message. The old program in `bin` had hidden the fault.

</details>

### How to check your solution

- Part A: `-O0` has a jump that begins with `j`, `-O1` has none with our gcc. With another compiler the instructions may differ, and you can explain yours line by line.
- Part B: your notes say who speaks and why. After you restore `show.c` and build again, `./show` prints 135.
- Part D: `make test` in `fresh` ends with `40 passed, 3 xfailed`. Counter-check: if it complains about a missing file, that file was only on your machine. You have found the fault before Thea did.
- Part D, `make check`: it ends with `Success: no issues found`. Counter-check: write `return 1` in a function of `text.py` that promises a text. Make must report an error.

## Summary

- A compiler translates everything before the start. Python turns source code into bytecode, which a virtual machine carries out. A JIT compiler translates the busy parts while the program runs.
- A processor knows only machine instructions and registers. Another kind of processor needs another translation.
- The compiler works on one piece at a time, the linker joins the pieces by name. Their messages look different.
- Libraries come into the program when it is built, or are looked for at every start. Each dependency brings its own.
- A Makefile says what is made from what. Make builds what is missing or older than its sources, and it does not see everything.
- A build is reproducible if the same source code gives the same bytes everywhere.

Thea installs Go and Rust, types `make`, and searches for "toaster". There are eleven notes. Nine of them say that it was the crumbs.

### Review questions

1. What is the difference between bytecode and machine code?
2. Why can a JIT compiler make better machine code than a compiler that works before the start, and what does it cost?
3. The message says `undefined reference to 'minutes'` and names no line. Which tool is speaking, and what do you look for?
4. A program runs on your computer. On another Linux computer it reports that a `.so` file is missing. What happened?
5. An AI changed an option in the `Makefile`, `make` reports that there is nothing to do, and the AI says that it is done. What do you do?

<details>
<summary>Answers</summary>

1. Machine code is carried out by the processor and fits only one kind. Bytecode is carried out by a virtual machine and runs wherever that machine is available.
2. It knows how the program has been used, for example with which types. It costs a slow start and memory.
3. The linker. A piece that contains `minutes` was not passed to it, or the name is spelled differently there.
4. The program was linked dynamically, and the library is not installed there, or not where the system looks.
5. `make clean` and `make test`. Make compares the times of the files, and nothing has been built with the new option yet.

</details>

### New terms

machine instruction, assembly language, stored program, register, bytecode, virtual machine, just-in-time compilation, runtime, library, dependency, build system, linker, reproducible build. Short explanations are in the glossary (chapter @glossary).

### What comes next

Now `make` builds a fast splitter that Aimee never calls. Would it help? Python would first have to call a function in Rust, and the splitting would have to be what takes the time. In chapter @faster, you guess first, then look at the clock, and in all likelihood you will have suspected the wrong function.

## Sources {-}

1. Python documentation, "Glossary", entries "bytecode" and "virtual machine", <https://docs.python.org/3/glossary.html>
2. Ross McIlroy: "Firing up the Ignition interpreter", V8, 23 August 2016, <https://v8.dev/blog/ignition-interpreter>
3. Python documentation, "What's new in Python 3.14", section "Binary releases for the experimental just-in-time compiler", <https://docs.python.org/3/whatsnew/3.14.html>
4. John von Neumann: "First Draft of a Report on the EDVAC", 30 June 1945, edited by Michael D. Godfrey, <https://ia801606.us.archive.org/10/items/vnedvac/vnedvac.pdf>
5. Michael D. Godfrey, David F. Hendry: "The Computer as von Neumann Planned It", IEEE Annals of the History of Computing, volume 15, number 1, 1993, <https://ia800609.us.archive.org/24/items/vonneumann_computer/vonneumann_computer.pdf>
6. Grace Murray Hopper: "The Education of a Computer", Association for Computing Machinery, Pittsburgh, 1952, <https://fermatslibrary.com/s/the-education-of-a-computer>
7. GCC documentation, "Program Instrumentation Options", <https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html>
8. Go documentation, "Frequently Asked Questions", section "Does Go have a runtime?", <https://go.dev/doc/faq>
9. The Cargo Book, "Cargo.toml vs Cargo.lock", <https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html>
10. Go documentation, "Managing dependencies", <https://go.dev/doc/modules/managing-dependencies>
11. Stuart I. Feldman: "Make: A Program for Maintaining Computer Programs", Bell Laboratories, 1978, <https://john.cs.olemiss.edu/~hcc/csci450/notes/localcopy/make.pdf>
12. Reproducible Builds, "Definitions", <https://reproducible-builds.org/docs/definition/>
13. Russ Cox: "Perfectly Reproducible, Verified Go Toolchains", The Go Blog, 28 August 2023, <https://go.dev/blog/rebuild>

Further reading: GNU Make manual, "Rule Syntax", <https://www.gnu.org/software/make/manual/html_node/Rule-Syntax.html>

Thea, the repair café and its notes are invented.
