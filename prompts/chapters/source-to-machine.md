# Compilers and build tools: from source code to the machine

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can describe the way from source code to processor instruction and build a program of several parts from scratch.
- **Prerequisites:** chapters @memory, @algorithms and @query-language, and your folder `aimee` as a Git repository with `collection` and `splitter` in it. You need Go, Rust, the C compiler and pytest, all of which you have used before. [The section on build tools](#build-tools-for-python-go-rust-and-c) installs `make`.
- **Why it matters:** Alone: whoever knows what happens during a build can repeat it on the next computer. With AI: an AI builds all day and gets stuck on messages, and the reader must know which step is speaking.
- **Languages:** Go leads as the main part of the build, with cross compilation and reproducible files. C shows compiling and linking as single steps. Python shows bytecode, JavaScript in Node the JIT compiler, Rust a second program in the build.
- **Aimee:** before: `go build` typed by hand, the splitter not built at all. After: `make` builds `bin/aimee-query` and `bin/split`, `make test` runs all tests, `make clean` deletes `bin`. New: `Makefile`, `test_splitter.py`, `README.md` with the versions.
- **Security Book:** `common-attacks`: what compiler and system do against the buffer overflow, and where that ends. In the section on linking.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS (x86-64). ARM instructions were produced, not run. On 1 January 2027, the tests also passed on macOS and Windows, the steps with the C compiler on Windows only under WSL.

## Opening scene
Thea from the repair café clones Aimee, and the query program is missing. "It works on my machine." The summary returns to Thea.

## Outline and content
- Works on my machine: what a build does
  What a build is. It must stand in a file and not in somebody's memory.
- Compiler, interpreter, bytecode, JIT
  One function through several languages. Bytecode with `dis`, a **virtual machine** (term of this chapter) with a stack in Python as proof, what it buys and costs. JIT with Node, and `--jitless` as the counter-check. @smalltalk builds on this.
  - Bytecode, and a machine made of software
  - JIT: translate what is worth it
- Machine instructions and registers
  John von Neumann and the stored program, with the share of Eckert and Mauchly. Assembly language of the same function on x86-64 and ARM. The agreement about registers. Cross compilation with Go.
  - Another processor, another language
- Linking: many files, one program
  Object files, `nm`, the linker. Grace Hopper. A wrong announcement that nobody notices. Protections against the buffer overflow and their limits.
  - The linker believes in names
  - What a build does against a buffer overflow
- Libraries and dependencies
  Static and dynamic, a library that is missing at the start. Runtime. Dependencies of dependencies, files with exact versions.
  - What is there while the program runs
  - Code from other people
- Build tools for Python, Go, Rust and C
  Table of the tools. A Makefile for Aimee, step by step. macOS and Windows. Messages read from the inside out. What make does not see. How a new state of Aimee is copied without losing the reader's own work: commit, branch, copy, `git diff --stat`. The later chapters point here.
  - A Makefile for Aimee
- Copy a new state and keep your own
  - What make does not see
- Reproducible builds
  Time and folder as hidden inputs. Aimee built in two folders.
- Exercise: take the build apart
  See below.

## Figures
- `compilation.svg`: compiler, interpreter and JIT side by side, divided into "before the start" and "while the program runs". Caption: "The three ways differ in what is left to do while the program runs. In the third, the translation goes on while the program is already working."
- `build-graph.svg`: what make knows about Aimee after a change in `split.rs`. Caption: "Make goes from the goal back to the sources and compares times. Only the red path is work."

## Exercise
- Part A: read the instructions of a small function with an `if`, with and without optimization (15 minutes)
- Part B: a piece too few and a piece too many when linking (10 minutes)
- Part C: a source file disappears, and make does not notice (10 minutes)
- Part D: merge the branch, build and test a fresh clone; a target `check`, without a solution, which the reader keeps in the next chapters (15 minutes)

## Take care
- Name the Go packages one by one. `./...` includes the loose `.go` files in the folder of the reader, which do not compile together.
- `bin/aimee-query` from the chapter before is newer than its sources, so make would leave it. The text begins with `make clean`.
- A source file that is deleted does not make a target old.
- The `Makefile` must work with GNU Make 3.81.
- `careless.c` has undefined behavior, so its number varies.
- Python passes on source code, not bytecode: the bytecode fits only one version. Table and text say the same.
- The draft report on the EDVAC carries only von Neumann's name. Say that others had a share.

## New terms
machine instruction (Maschinenbefehl), assembly language (Assembler), stored program (Speicherprogrammierung), register (Register), bytecode (Zwischencode), virtual machine (Virtuelle Maschine), just-in-time compilation (JIT-Übersetzung), runtime (Laufzeitumgebung), library (Bibliothek), dependency (Abhängigkeit), build system (Bauwerkzeug), linker (Binder), reproducible build (Reproduzierbarer Bau)

## Sources
- Python documentation, "Glossary", entries "bytecode" and "virtual machine", <https://docs.python.org/3/glossary.html>
- Ross McIlroy: "Firing up the Ignition interpreter", V8, 23 August 2016, <https://v8.dev/blog/ignition-interpreter>
- Python documentation, "What's new in Python 3.14", section "Binary releases for the experimental just-in-time compiler", <https://docs.python.org/3/whatsnew/3.14.html>
- John von Neumann: "First Draft of a Report on the EDVAC", 30 June 1945, edited by Michael D. Godfrey, <https://ia801606.us.archive.org/10/items/vnedvac/vnedvac.pdf>
- Michael D. Godfrey, David F. Hendry: "The Computer as von Neumann Planned It", IEEE Annals of the History of Computing, volume 15, number 1, 1993, <https://ia800609.us.archive.org/24/items/vonneumann_computer/vonneumann_computer.pdf>
- Grace Murray Hopper: "The Education of a Computer", Association for Computing Machinery, Pittsburgh, 1952, <https://fermatslibrary.com/s/the-education-of-a-computer>
- GCC documentation, "Program Instrumentation Options", <https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html>
- Go documentation, "Frequently Asked Questions", section "Does Go have a runtime?", <https://go.dev/doc/faq>
- The Cargo Book, "Cargo.toml vs Cargo.lock", <https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html>
- Go documentation, "Managing dependencies", <https://go.dev/doc/modules/managing-dependencies>
- Stuart I. Feldman: "Make: A Program for Maintaining Computer Programs", Bell Laboratories, 1978, <https://john.cs.olemiss.edu/~hcc/csci450/notes/localcopy/make.pdf>
- Reproducible Builds, "Definitions", <https://reproducible-builds.org/docs/definition/>
- Russ Cox: "Perfectly Reproducible, Verified Go Toolchains", The Go Blog, 28 August 2023, <https://go.dev/blog/rebuild>
