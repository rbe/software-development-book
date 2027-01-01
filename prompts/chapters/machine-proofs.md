# Proofs a machine checks

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can write a promise for a function, let a tool prove that the program keeps it, and judge what a proof written by an AI is worth.
- **Prerequisites:** chapter @reasoning, whose sentences return here word for word, and @coding-with-ai. You need Dafny. Lean is only looked at.
- **Why it matters:** Alone: the tool checks what you only believed on paper. With AI: nobody has to trust the author of a proof, but the promise must be read.
- **Languages:** Dafny; a look at Lean.
- **Aimee:** unchanged.
- **People:** K. Rustan M. Leino, Xavier Leroy, John Regehr and colleagues, Gerwin Klein and colleagues, Leonardo de Moura.
- **Security Book:** `cryptography`: attackers do not break the encryption, they go around it; in "What has been proved".
- **Box "Tested with":** Dafny 4.11.0 from the ZIP file with its own Z3, and Lean 4.33.0, on Ubuntu 26.04 LTS. Not tried out: Visual Studio Code, the exercise with an AI. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Zofia, Marek and Hanne share the bill for a hut. An AI proves that no cent gets lost, and Zofia pays everything. The summary returns to it.

## Outline and content
- Proved, and still wrong
  `lazy.dfy` runs and prints [10000, 0, 0].
- Dafny: a language that asks for reasons
  Two ways to install it. `larger.dfy`, and its refusal.
- The search again, and now a machine reads along
  `search.dfy`, broken in three ways.
  - The sum that is too large
    `overflow.dfy` with a type that has borders.
- How a machine finds a proof
  Z3. `assert`, lemma, stronger invariant. Proofs can break.
- The sentence that was missing
  What fair means. `fair.dfy`.
  - From the proof to your program
    Translation, or the ten lines by hand. Verus for Rust.
- What has been proved, and what has not
  CompCert, seL4, the permission check of AWS, each with its limits. Table from types to proofs.
- Lean: proofs like programs
  `Reverse.lean`. The small kernel.
- An AI writes the proof, the machine checks it
  The figure, numbers of 2025, `trick.dfy`, `dafny audit`, four rules.
- Exercise: a promise that nobody can cheat
  See below.

## Figures
- `trust.svg`: promise, program with proof, checker, two results. Caption: "Blue has to be trusted, gray does not."

## Exercise
- Part A: describe before you program (30 minutes)
- Part B: read the messages (20 minutes)
- Part C: let an AI prove it (45 minutes)
- Part D: where would it pay? (15 minutes)

## Take care
- Ralf chose the big version of "Proving programs right" on 30 December 2026.
- Every example of a real proof stands with what the proof assumes.
- The number of theorems in mathlib grows. Look it up again before a release.
- Success rates of AI models grow old. Give their date.
- Nobody should think that web pages get proved. The table says where a proof pays.
- The program `test.py` tries the proofs only where Dafny or Lean is installed (`DAFNY`, `LEAN`), and ends with 77 if neither is there.

## New terms
formal verification (Formale Verifikation), Dafny (Dafny), solver (Solver), lemma (Lemma), proof assistant (Beweisassistent), Lean (Lean)

## Sources
- Microsoft Research: "Dafny: A Language and Program Verifier for Functional Correctness", project page, <https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/>
- The Dafny project, <https://dafny.org/>
- Dafny documentation: "Installation", <https://dafny.org/dafny/Installation>
- Xavier Leroy: "Formal Certification of a Compiler Back-end, or: Programming a Compiler with a Proof Assistant", POPL 2006, <https://www.cs.tufts.edu/~nr/cs257/archive/xavier-leroy/compcert.pdf>
- Xuejun Yang, Yang Chen, Eric Eide, John Regehr: "Finding and Understanding Bugs in C Compilers", PLDI 2011, <https://www-old.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf>
- Gerwin Klein and others: "seL4: Formal Verification of an OS Kernel", SOSP 2009, <https://www.read.seas.harvard.edu/~kohler/class/cs260r-s17/klein10sel4.pdf>
- The seL4 project: "What the Proofs Assume", <https://sel4.systems/Verification/assumptions.html>
- Aleks Chakarov and others: "Formally Verified Cloud-Scale Authorization", <https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf>
- Leonardo de Moura: slides on the history of Lean, ItaLean 2025, <https://leodemoura.github.io/static/files/ItaLean2025.pdf>
- Leonardo de Moura, Nikolaj Bjørner: "Z3: An Efficient SMT Solver", TACAS 2008, <https://www.microsoft.com/en-us/research/publication/z3-an-efficient-smt-solver/>
- mathlib statistics, <https://mathlib.org/mathlib_stats.html>
- Sergiu Bursuc and others: "A benchmark for vericoding: formally verified program synthesis", September 2025, <https://arxiv.org/abs/2509.22908>
