# Reasoning about programs: why it is right

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can say what must be true before, during and after a loop, show with it on paper that a small program is right, and let the program watch these sentences while it runs.
- **Prerequisites:** chapters @algorithms, for searching and sorting, and @design, for preconditions and invariants. You need Python, and Rust for one example.
- **Why it matters:** Alone: you stop shifting `+ 1` until the tests are green. With AI: the invariant is the question to put to code whose author cannot be asked.
- **Languages:** Python, Rust for `debug_assert!`; one sentence on Go.
- **Aimee:** unchanged.
- **People:** Alan Turing, Robert Floyd, Tony Hoare, Edsger Dijkstra, Stijn de Gouw and Frank de Boer, Joshua Bloch, Jon Bentley.
- **Security Book:** `running-pf`: after a change, prove what works now and what is still blocked; in "Say all that you want".
- **Box "Tested with":** Python 3.14.4 and Rust 1.93.1 on Ubuntu 26.04 LTS. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Nadia works in the cloakroom of a theater. Four tests were right, and the program does not find coat 219, which hangs behind the counter. The summary returns to it.

## Outline and content
- The coat that is not there: what four good tests say
  `cloakroom.py`, a binary search with `<` in place of `<=`. `every_place.py` finds that four of ten are missing, but not why.
- Before and after: what a program promises
  Turing 1949, Floyd 1967, Hoare 1969. The Hoare triple.
  - Say all that you want
    The laziest program tests a postcondition.
- Backwards through an assignment
  Replace the variable. Dijkstra's weakest precondition.
  - Try it: what does this line need?
- What is true in every round: the loop invariant
  Three questions: start, round, end.
  - Finding the sentence
    Stop the loop in the middle and draw the zones.
- The proof on paper: a binary search
  The three questions answered, then put to the program of the cloakroom.
  - What was wrong in the cloakroom
- Why does it end?
  The loop variant. Floyd's sentence. A pointer to the halting problem.
- The same for sorting
  Insertion sort, and the fault in TimSort that a failed proof found in 2015.
  - A sentence that was almost true
- Let the program watch the proof
  `checked.py`: all small lists. Broken on purpose twice. The price, measured. `debug_assert!`.
  - What the checks cost
- What a proof on paper does not say
  A proof is about a picture of the program. Table: test, check, proof.
  - Ask an AI for the sentence
    What to ask, and three ways in which the answer goes wrong.
- Exercise: write the sentence first
  See below.

## Figures
- `zones.svg`: the search for 214 in four rows, with a blue, a gray and a green zone. Caption: "The invariant in one picture: blue is always smaller, green never is."

## Exercise
- Part A: the largest number (15 minutes)
- Part B: Dijkstra's flag (45 minutes)
- Part C: one round too few (15 minutes)
- Part D: a loop of your own (30 minutes)

## Take care
- Ralf chose the big version of "Proving programs right" on 30 December 2026: this chapter, @model-checking and @machine-proofs.
- No symbols of logic. Every sentence stands in plain words.
- The word invariant comes from @design. Here it is the invariant of a loop.
- The chapter stands between @distributed-systems and @model-checking (since 31 December 2026): first a loop alone, then many programs at once. "What comes next" makes this bridge.
- Do not say that everybody should prove everything. Ten lines that matter are enough.

## New terms
Hoare triple (Hoare-Tripel), weakest precondition (Schwächste Vorbedingung), loop invariant (Schleifeninvariante), loop variant (Schleifenvariante)

## Sources
- Krzysztof R. Apt, Ernst-Rüdiger Olderog: "Fifty Years of Hoare's Logic", 2019, with Turing's talk "Checking a Large Routine" of 1949, <https://arxiv.org/abs/1904.03917>
- Robert W. Floyd: "Assigning Meanings to Programs", 1967, <https://www.i2m.univ-amu.fr/perso/lionel.vaux/ens/imd-seminaire/Floyd-AssigningMeanings1967.pdf>
- C. A. R. Hoare: "An Axiomatic Basis for Computer Programming", Communications of the ACM, October 1969, <https://www.diag.uniroma1.it/degiacom/didattica/metodiformali/aa2011-12/materiale/3-Pre-Post-program-analysis/references/Hoare-CACM-69.pdf>
- Edsger W. Dijkstra: "Guarded commands, non-determinacy and formal derivation of programs" (EWD472), 1975, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD472.html>
- Stijn de Gouw, Frank de Boer: "Fixing the Sorting Algorithm for Android, Java and Python", <https://ir.cwi.nl/pub/23712/23712A.pdf>
- Rust documentation, `debug_assert!`, <https://doc.rust-lang.org/std/macro.debug_assert.html>
- Joshua Bloch: "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research Blog, 2 June 2006, <https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/>
- NIST, Dictionary of Algorithms and Data Structures: "Dutch national flag", which names Edsger W. Dijkstra: A Discipline of Programming, 1976, <https://xlinux.nist.gov/dads/HTML/DutchNationalFlag.html>
