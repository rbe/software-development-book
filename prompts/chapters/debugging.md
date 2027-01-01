# Debugging: finding faults

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can narrow down a fault by plan instead of guessing, and prove its cause.
- **Prerequisites:** chapter @design, for the idea that a type makes promises, and chapter @versions for `git bisect`. You need Go and Python, for one part each also Rust and gcc with `gdb`.
- **Why it matters:** Alone: you cannot pass the fault on to anybody. With AI: it names a cause within seconds, and only an experiment that could refute it tells what the cause is worth.
- **Languages:** Go leads, with Delve. One classic fault each from C (null pointer from `getenv`, gdb), Rust (`len() - 1` of nothing, backtrace) and Python (list as default value, pdb).
- **Aimee:** a practice copy with the packages `query` and `index` and two prepared faults, not carried over. One real fault is carried over to the reader's Aimee: a quote in front of `since:` hides the filter, repaired in `query/lexer.go`, with `query/fuzz_test.go`.
- **Security Book:** `running-pf`: walk along the way instead of guessing; `traffic-analysis`: narrow down step by step, note time, place and result. Both in the section on halving.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. Answers of the AI from Qwen3 4B. On 1 January 2027, the tests also passed on macOS and Windows, the programs in C on Windows only under WSL.

## Opening scene
Imke searches for the restaurant with the terrace that is open in winter. Each word alone finds the note, both together do not, and a restart repairs it for two days. The summary returns to the dinner.

## Outline and content
- It cannot be: begin with what you know
  Seen against believed. The chain from the mistake to the failure, and the root cause at its beginning.
- Make it happen again
  The log knows the life of the index, `replay` lives it again. A restart is the first forty lines. `Slowly` as the second opinion.
- Guess, test, write down
  The figure. A notebook with three refuted guesses. Four habits.
- Halve the search
  - The way
  - The input
  Three things to halve. The check "is the name in the list" is too weak, which shows later. `halve.py` cuts 51 lines down to two. Delta debugging.
- Debugger, breakpoints and stack traces
  - From the failure back to the cause
  - Stack traces
  The unsorted list in `both`, then the breakpoint with a condition in `Put`. One classic each in C, Rust and Python. A table of commands.
- Logging
  Levels, one debug line that halves the way, what does not belong in a log.
- Fuzzing: feed it nonsense
  Barton Miller. A tree that is printed and read again. The real fault in the parser of Aimee.
- Ask the AI, but check
  Two real answers: a vague question, and one with facts and minimal example. Guesses with experiments, no cure.
- A regression test for every fault
  Red first. Four places to repair. The counter-check. Where else, and why did nobody notice?
- Exercise: the passport
  See below.

## Figures
- `narrowing.svg`: the cycle of guess and experiment with the shortcut to the repair. Caption: "The way to the repair leads through the lower row. The red shortcut is the usual one, and it brings you back to the same place again and again."

## Exercise
- Part A: facts and notebook for `winter or passport` (15 minutes)
- Part B: minimal example and debugger (15 minutes)
- Part C: test, repair, counter-check (20 minutes)
- Part D: fuzz the parser of the own Aimee and repair it (15 minutes)

## Take care
- `append(x.names[word], name)` in `Put` and the last line of `either` are the prepared faults. Do not repair them in `code/index/`.
- The shared default list of `gather.py` was explained in @functions-and-lists, in the section "Finding out whether it exists". Refer to it and do not explain it again.
- The line numbers 83 and 30 of `index.go`, 17 of `order_test.go` and 7 of `gather.py` are printed in the text.
- `halve.py` promises only that no single line can be left out, not the shortest case of all.
- The input that the fuzzer finds differs from run to run.
- Delve 1.24 from Ubuntu's packages is older than Go 1.26. The text installs 1.28.0.
- Go ignores the folder `_repaired`, because its name begins with `_`.

## New terms
root cause (Fehlerursache), minimal example (Minimalbeispiel), delta debugging (Delta-Debugging), debugger (Debugger), breakpoint (Haltepunkt), stack trace (Stacktrace), logging (Protokollierung), fuzzing (Zufallstest)

## Sources
- Andreas Zeller: The Debugging Book, chapter "Introduction to Debugging", <https://www.debuggingbook.org/html/Intro_Debugging.html>
- Andreas Zeller, Ralf Hildebrandt: "Simplifying and Isolating Failure-Inducing Input", IEEE Transactions on Software Engineering, volume 28, number 2, February 2002, <https://www.st.cs.uni-saarland.de/papers/tse2002/tse2002.pdf>
- Python documentation, "Programming FAQ", section "Why are default values shared between objects?", <https://docs.python.org/3/faq/programming.html>
- Go, package log/slog, <https://pkg.go.dev/log/slog>
- OWASP Cheat Sheet Series, "Logging Cheat Sheet", section "Data to exclude", <https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html>
- Barton P. Miller, Lars Fredriksen, Bryan So: "An Empirical Study of the Reliability of UNIX Utilities", Communications of the ACM, 1990, <https://users.cs.northwestern.edu/~robby/courses/395-495-2009-fall/fuzz.pdf>
- Go documentation, "Go Fuzzing", <https://go.dev/doc/security/fuzz/>
