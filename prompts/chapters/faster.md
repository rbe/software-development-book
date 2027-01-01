# Performance: faster, but measured

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can find the slowest place in a program by measuring, improve it and prove the gain.
- **Prerequisites:** chapters @memory, @algorithms and @source-to-machine, and your folder `aimee` as chapter @source-to-machine left it, with `collection` in it. You need Go, Rust with Cargo, make and pytest, and a connection to the internet for the first build.
- **Why it matters:** Alone: nobody tells you that you are working on the wrong place, except the measurement. With AI: an AI makes code faster on request, and only the comparison shows whether that is true.
- **Languages:** Rust leads with the splitter as a library and with `grid.rs` for the cache. Python calls it through `ctypes`; its profiler counts calls, the one of Go takes samples.
- **Aimee:** before: `text.py` splits in Python, `bin/split` is built and never called. After: `splitter/` is a Cargo project, `make` builds `bin/splitter.so` beside `bin/split`, which stays until @concurrency, `text.py` loads it with `ctypes` and falls back to `python_split`. Same words, separate accents included. New: `bench.py`, `big.py`, `test_splitter.py` over all characters and over the words of both programs. The reader copies this state on a branch of its own, as @source-to-machine shows.
- **Security Book:** `risks`: weigh benefit against effort. In the section on stopping.
- **Box "Tested with":** all programs, commands and outputs ran on Ubuntu 26.04 LTS (x86-64), on a rented virtual machine with other work on it. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
The electricity bill has doubled. The new television is suspected, the power meter finds the old freezer in the cellar. Milan's sailing club has 2,000 reports in Aimee, and Milan suspects the disk.

## Outline and content
- The wrong suspect: why guessing fails
  A big folder, and a guess in writing. Knuth on guesses.
- Measuring running time and its spread
  One run says little. Many runs in turn, fastest, middle, slowest. The twin as counter-check. Traps.
- Reading a profile
  `cProfile`, own time and total time. The profiler distorts. Amdahl's law with our numbers. Sampling in Go.
  - The profiler changes what it measures
  - Asking from time to time
- The processor cache: close is fast
  Rows and columns, with the small table as counter-check. Cache lines, locality.
- One language calls another: Python and Rust
  Cargo project, C interface, `ctypes`, fallback. The first version gains almost nothing. The way for plain ASCII. The test over all characters. The price of each call.
  - A library with Cargo
  - The first version
  - The Python side
  - The result, and a disappointment
  - Are the words still the same?
  - Every call has a price
- What unsafe means in Rust
  What it allows, what stays on, the contract, giving memory back twice.
- When to stop
  How far Python alone comes: one line with `isalnum` (`quick.py`), one and a half times as fast. Whole search in three versions, forty notes, benefit and effort.
- Exercise: the next suspect
  See below.

## Figures
- `profile.svg`: running time by function as bars. Caption: "Milan's suspect takes about four percent. The splitter was not on anybody's list."
- `cache-line.svg`: the same table by rows and by columns. Caption: "Green is used, yellow was loaded for nothing. A line holds 16 numbers of 4 bytes."

## Exercise
- Part A: predict the new profile and look (10 minutes)
- Part B: another line of Python, a memory for the answers of `trim` (`cached.py`) (30 minutes)
- Part C: with which version would you have stopped? With numbers (10 minutes)
- Part D: let an AI speed up `build` and judge it (15 minutes)

## Take care
- Measured numbers come from a machine with other work on it. Give ratios, and compare in turn.
- cProfile makes functions with many small calls look worse than they are: 74 percent for the splitting against about half in the clock.
- Rust is not fast by itself: the first library was only about 7 percent faster than Python.
- The line with `isalnum` stands in the text, because the reader must see that Rust was not the only way. The exercise needs another idea.
- The reports of `big.py` repeat few words, which favors `cached.py`. Part C asks for this.
- With forty notes, loading the library costs more than it saves. Say so.
- The Rust tables must have the Unicode version of Python (3.14: Unicode 16), so the versions are pinned with `=`.
- Python separates words at U+001C to U+001F as well, `split_whitespace` in Rust does not.

## New terms
profiler, benchmark (Vergleichsmessung), CPU cache (Prozessorcache), locality (Lokalität), foreign function interface (Fremdschnittstelle), Amdahl's law (Amdahlsches Gesetz)

## Sources
- Donald E. Knuth: "Structured Programming with go to Statements", Computing Surveys, volume 6, number 4, December 1974, page 268, <https://www.gwern.net/doc/cs/algorithm/1974-knuth.pdf>
- Python documentation, "timeit", <https://docs.python.org/3/library/timeit.html>
- Python documentation, "The Python Profilers", <https://docs.python.org/3.14/library/profile.html>
- Gene M. Amdahl: "Validity of the single processor approach to achieving large scale computing capabilities", AFIPS Spring Joint Computer Conference, 1967, <https://www3.cs.stonybrook.edu/~rezaul/Spring-2019/CSE613/reading/Amdahl-1967.pdf>
- Russ Cox, Shenghou Ma: "Profiling Go Programs", The Go Blog, <https://go.dev/blog/pprof>
- Python documentation, "What's new in Python 3.15", section "Tachyon", <https://docs.python.org/3/whatsnew/3.15.html>
- Ulrich Drepper: "Memory part 2: CPU caches", LWN.net, 2007, <https://lwn.net/Articles/252125/>
- Python documentation, "ctypes: A foreign function library for Python", <https://docs.python.org/3/library/ctypes.html>
- Go documentation, "cgo", <https://pkg.go.dev/cmd/cgo>
- Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Unsafe Rust", <https://doc.rust-lang.org/book/ch20-01-unsafe-rust.html>
- The Rustonomicon, "Foreign Function Interface", <https://doc.rust-lang.org/nomicon/ffi.html>
