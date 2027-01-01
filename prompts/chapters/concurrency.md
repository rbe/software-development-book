# Concurrency: several things at once

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can cause a race between two activities, explain it and fix it.
- **Prerequisites:** chapter @operating-system, with the state of `aimee` that it leaves: `aimeed`, its folder `watch` and the splitter as a library. You need Go, Rust with Cargo, Python and a C compiler. Elixir is needed for one short example only, which you can also just read.
- **Why it matters:** Alone: these faults come rarely, and never while you are looking. With AI: neither reading nor a simple test shows a race.
- **Languages:** Go leads. C shows the data race and what the compiler makes of it, Rust refuses it, Python shows `async` and `await`.
- **Aimee:** before: `aimeed` prints changes and opens no note. After: the simple splitter goes (`split.rs`, `split.c`, `bin/split`), only the library stays. Package `reader` reads with a fixed number of workers, package `index` holds the inverted index behind a lock, `aimeed` keeps it up to date and answers queries from standard input. Setting `AIMEE_WORKERS`. `make race`.
- **People:** Edsger Dijkstra, Per Brinch Hansen, with Tony Hoare.
- **Security Book:** `owasp`, A06, insecure design: two clicks at the same time. In the section on locks.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. On 1 January 2027, the tests also passed on macOS and Windows, the programs in C on Windows only under WSL.

## Opening scene
Open day at the fire station. Two helpers add names to the same file, and Matteo is not on the list. The summary returns to it. The pen, the list and the two doors carry through the chapter.

## Outline and content
- The entry that vanished: a first race condition
  The scene, the smallest race in Go, four steps on a timeline. A small number is right in 196 of 200 runs.
- Concurrency and parallelism
  One cook with three pots, three cooks. `GOMAXPROCS=1`. Computing gains from cores, waiting does not need them. The scheduler and the context switch, in three sentences.
- Threads, shared memory and locks
  - The same doors in C
  - The race detector
  - One pen
  - Two clicks at the same time
  - An index for several workers
  - The simplest protection: change nothing
  Half a sentence on goroutines, where the race detector names them first. The C program with `-O1` and `-O2`: undefined behavior. Data race against race condition. Package `index` with one lock. Immutable data.
- Deadlock
  Two locks in opposite orders. Go reports it only when everybody waits. The rule: one order for all.
- Goroutines and channels: passing messages
  Hoare. One goroutine keeps the number. Who closes a channel. When a lock is better.
  - Let it crash: processes and supervisors in Erlang and Elixir
  A desk that dies of the word "two" and is replaced, without the old number. Compared with a panic in Go, a skipped note, and `Restart=on-failure`. Short: no guest chapter (Ralf, 29 December 2026).
- Async and await: waiting without blocking
  Three seconds become one, and a blocking call makes three of them again. Table of the three models.
- Why Rust refuses the data race
  The rule of borrowing, `Mutex` that contains the number, and what Rust does not prevent.
- Limit the work in progress
  - How many workers?
  Too many open files. Package `reader`, backpressure. `aimeed` answers queries while it watches. Two measurements, Amdahl's law.
- Exercise: lose an entry on purpose
  See below.

## Figures
- `race.svg`: the same four steps in two orders, without and with a lock. Caption: "Above and below, the same four steps are carried out. Only their order differs, and one child is missing."

## Exercise
- Part A: a small index that loses entries although every access is locked (15 minutes)
- Part B: repair it and repeat the experiment (15 minutes)
- Part C: take the lock out of Aimee's index and compare what the tools say (10 minutes)
- Part D: the race between processes in `aimee.py add`, alone (30 minutes)

## Take care
- With few steps the first goroutine is finished before the second starts, so a small number hides the race.
- With `-race`, the runtime of Go does not report the deadlock, and the program hangs.
- The race detector finds data races only. `lost.go` must stay without one.
- With the files in the cache, more workers gain little. Do not promise more.
- In `aimeed`, look at the folder first and read afterwards, so that a change in between is noticed at the next look.
- The race in `new_path` and `save` of `notes.py` stays in Aimee, because the reader repairs it in part D.

## New terms
race condition (Wettlauf), concurrency (Nebenläufigkeit), parallelism (Parallelität), thread, scheduler (Scheduler), context switch (Kontextwechsel), shared memory (Gemeinsamer Speicher), data race (Datenwettlauf), lock (Sperre), deadlock (Verklemmung), goroutine, message passing (Nachrichtenaustausch), channel (Kanal), asynchronous programming (Asynchrone Programmierung)

## Sources
- Andrew Gerrand: "Concurrency is not parallelism", The Go Blog, 2013, on a talk by Rob Pike, <https://go.dev/blog/waza-talk>
- Linux man-pages, sched(7), <https://man7.org/linux/man-pages/man7/sched.7.html>
- David Young: "C11 Fails to Define Data Races Involving Interrupts", 2017, on section 5.1.2.4 of the C standard, <https://runtimeverification.com/blog/c11-fails-to-define-data-races-involving-interrupts>
- "The Go Memory Model", <https://go.dev/ref/mem>
- Go documentation, "Data Race Detector", <https://go.dev/doc/articles/race_detector>
- Edsger W. Dijkstra: "Cooperating sequential processes" (EWD123), <https://www.cs.utexas.edu/~EWD/transcriptions/EWD01xx/EWD123.html>
- C. A. R. Hoare: "Monitors: An Operating System Structuring Concept", Communications of the ACM, October 1974, <https://www.engineering.upenn.edu/~cis5050/hoare-monitors.pdf>
- Go documentation, "Frequently Asked Questions", section "Why goroutines instead of threads?", <https://go.dev/doc/faq>
- C. A. R. Hoare: "Communicating Sequential Processes", Communications of the ACM, volume 21, number 8, August 1978, <https://www.cis.upenn.edu/~lee/07cis505/Lec/78Hoa.pdf>
- Go documentation, "Effective Go", section "Concurrency", <https://go.dev/doc/effective_go>
- Elixir documentation, "Processes", <https://hexdocs.pm/elixir/processes.html>, read in the source text at <https://github.com/elixir-lang/elixir>
- Joe Armstrong: "Let some other process fix the error (Long)", mailing list erlang-questions, 24 April 2003, <https://erlang.org/pipermail/erlang-questions/2003-April/008648.html>
- Erlang/OTP documentation, "OTP Design Principles", section "Supervision Trees", <https://www.erlang.org/doc/system/design_principles.html>, read in the source text at <https://github.com/erlang/otp>
- Elixir documentation, "Supervisor", <https://hexdocs.pm/elixir/Supervisor.html>, read in the source text at <https://github.com/elixir-lang/elixir>
- Python documentation, "Developing with asyncio", section "Running Blocking Code", <https://docs.python.org/3/library/asyncio-dev.html>
- Python documentation, "threading: Thread-based parallelism", <https://docs.python.org/3/library/threading.html>
- The Rustonomicon, "Data Races and Race Conditions", <https://doc.rust-lang.org/nomicon/races.html>
