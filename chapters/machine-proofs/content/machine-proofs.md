# Proofs a machine checks

**Learning goal:** After this chapter you can write a promise for a function, let a tool prove that the program keeps it, and judge what a proof written by an AI is worth.

**Prerequisites:** chapter @reasoning, whose sentences return here word for word, and @coding-with-ai. You need Dafny. Lean is only looked at.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Dafny 4.11.0 from the ZIP file, with the Z3 inside it, and Lean 4.33.0, all on 31 December 2026. The messages of Dafny are shortened. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. Visual Studio Code and the exercise with an AI were not tried out. State: December 2026.

## Proved, and still wrong

Zofia, Marek and Hanne spent a weekend in a hut in the mountains. The bill is 100.00 euros. A hundred euros cannot be divided by three, and Zofia wants to do it properly this time. An AI is to write a function, and with it a *proof* that not a single cent gets lost. It takes a minute. The tool says: proved, no errors.

Zofia runs it:

```console {os=all}
$ dafny run --target py lazy.dfy

Dafny program verifier finished with 2 verified, 0 errors
[10000, 0, 0]
```

The amounts are in cents. Zofia pays everything, and Marek and Hanne pay nothing. No cent got lost. That is proved.

Two things about this story are true at once. The proof is right, and more certain than any test. And the program is useless, because the sentence that was proved is not the sentence that was meant. This chapter is about both: how a machine checks a proof, which is easier than it sounds, and what is left for you, which is harder than it sounds.

In chapter @reasoning, you proved ten lines with a pencil. Two things were unpleasant: it took half an hour, and at the end you had to believe yourself. A tool for **formal verification** takes the second part over. It reads the program and the sentences and checks each step by the rules of logic. It never gets tired, and never says "that is obvious".

For a long time, this was a craft for few, because writing the proof took far longer than writing the program. That is changing now. AI models write proofs, and quite well, and for once it does not matter that they sometimes invent things. *A proof is the kind of text for which you need no trust in the author.* The machine reads it, and it is right or it is refused.

## Dafny: a language that asks for reasons

**Dafny** is a programming language with a checker built in. K. Rustan M. Leino began it at Microsoft Research around 2008 [1][2]. Programs in it look familiar, and besides variables and loops it has words for the sentences you know.

There are two ways to get it. With Visual Studio Code, look for the extension "Dafny" by `dafny-lang`. It offers to install the rest and checks while you type. For the command line, there is `brew install dafny` on macOS, and a ZIP file for each system at <https://github.com/dafny-lang/dafny/releases> [3]. Unpack it and call the program `dafny` in it. The file for Ubuntu brought everything along that it needs. To run the results as below, you also need Python. The programs are in the folder `machine-proofs` of [software-development-examples](https://github.com/rbe/software-development-examples).

A first one:

```dafny {file=larger.dfy}
method Larger(a: int, b: int) returns (result: int)
  ensures result >= a && result >= b
  ensures result == a || result == b
{
  if a > b {
    result := a;
  } else {
    result := b;
  }
}
```

A `method` has names for its results, `:=` assigns, and `==` compares. The lines with `ensures` are the postcondition. The first says that no input is larger than the result. Why is there a second? Because of the lazy program: `a * a + b * b + 1` would keep the first sentence as well.

```console {os=all}
$ dafny verify larger.dfy

Dafny program verifier finished with 1 verified, 0 errors
```

No input was tried here. The method was not even run. And the statement holds for *all* pairs of whole numbers, of which there are infinitely many.

Now turn the comparison around, `if a < b`, and predict what you will see:

```console {os=all}
$ dafny verify larger.dfy
larger.dfy(5,0): Error: a postcondition could not be proved on this return path
...
larger.dfy(3,17): Related location: this is the postcondition that could not be proved
  |
3 |   ensures result >= a && result >= b
  |                  ^^
```

Read the message like one from a compiler: on this path through the program, this sentence cannot be shown. That is a type error of a higher kind. A type says "this is a number". A postcondition says "this is the larger of the two numbers".

## The search again, and now a machine reads along

Here is the binary search of chapter @reasoning. First the promise. `requires` is the precondition, `seq<int>` a list of whole numbers, `|numbers|` its length, and `==>` means "then":

```dafny {file=search.dfy}
method FirstNotSmaller(numbers: seq<int>, wanted: int) returns (low: nat)
  requires forall i, j :: 0 <= i < j < |numbers| ==> numbers[i] <= numbers[j]
  ensures low <= |numbers|
  ensures forall i :: 0 <= i < low ==> numbers[i] < wanted
  ensures forall i :: low <= i < |numbers| ==> numbers[i] >= wanted
```

Read the second line aloud: for all places i and j, if i comes before j, then the number at i is not larger than the one at j. That is "in order", written so that nothing remains open. The two last lines are the blue and the green zone.

And the loop, with its invariant behind the word `invariant`:

```dafny {file=search.dfy}
  low := 0;
  var high := |numbers|;
  while low < high
    invariant low <= high <= |numbers|
    invariant forall i :: 0 <= i < low ==> numbers[i] < wanted
    invariant forall i :: high <= i < |numbers| ==> numbers[i] >= wanted
  {
    var middle := (low + high) / 2;
    if numbers[middle] < wanted {
      low := middle + 1;
    } else {
      high := middle;
    }
  }
```

```console {os=all}
$ dafny run --target py search.dfy

Dafny program verifier finished with 3 verified, 0 errors
219 is at 6
```

Dafny went through all that we did on paper: start, round, end, and that the loop stops. Along the way it proved something nobody asked for, that `numbers[middle]` never reaches outside the list. In Dafny, this is a duty for every access. The whole class of mistakes that chapter @memory showed in C cannot pass here.

Now break it in three ways, one after the other. Which message belongs to which change? Write down your guess first.

| Change | What Dafny says |
|---|---|
| `low := middle;` | cannot prove termination; try supplying a decreases clause for the loop |
| let `high` begin one place earlier, with `- 1` | this loop invariant could not be proved on entry |
| delete the last `invariant` | a postcondition could not be proved on this return path |

These are the three questions from chapter @reasoning, and the gap that must shrink. The machine asks them every time.

The last row deserves a second look. Without the third invariant, the program is *exactly the same*. It is still right, and it would still find every coat. But Dafny refuses it, because it can no longer see why. So a refusal means "not proved", and that is not the same as "wrong". For you, both mean work.

### The sum that is too large

In Dafny, `int` has no end. Real numbers in Go or Java do, and with them came the mistake in Java's library that waited for nine years. Can we tell the tool about it? Define a type with borders:

```dafny {file=overflow.dfy}
newtype int32 = n: int | -0x8000_0000 <= n < 0x8000_0000

method Middle(low: int32, high: int32) returns (middle: int32)
  requires 0 <= low < high
  ensures low <= middle < high
{
  middle := low + (high - low) / 2;
}
```

This passes. Now write `(low + high) / 2` as in the famous fault:

```console {os=all}
$ dafny verify overflow.dfy
overflow.dfy(8,17): Error: result of operation might violate newtype constraint for 'int32'
  |
8 |   middle := (low + high) / 2;
  |                  ^
```

It took a second or two and needs no list with a billion entries. The gap in our proof on paper is closed, because the *picture* of the numbers became more exact. The tool had been able to do this all along. Somebody had to say that numbers end.

## How a machine finds a proof

What happens inside? Dafny calculates backwards through the program, as you did with the assignment, and collects sentences of the form "if all this is true, then that is true". It hands them to a second program, Z3. That is a **solver**: it looks for values for which such a sentence would be *false*. If there can be none, the sentence is proved.

Chapter @query-language showed that no program can answer all questions of this kind. Solvers live with that. They are good at certain areas, such as sums, comparisons and lists, and otherwise they may answer "I don't know", or take forever. Then you help, as with a colleague who is clever but impatient:

- **An `assert` in between.** If a step is too large, write down the sentence halfway. Dafny proves it first and may use it afterwards.
- **A lemma.** A **lemma** is a sentence with a proof of its own that others use. In Dafny, it looks like a method that calculates nothing.
- **An invariant that says more.** This is what is missing most often.

One more thing you should know, because it surprises everybody: a proof can break although you changed nothing in the place. A new line elsewhere, or a new version of the solver, and Z3 takes another way and gives up. The people who proved the permission check of AWS, further down, had to fight with this as well.

## The sentence that was missing

Back to the hut. This was the promise, complete:

```dafny {file=lazy.dfy}
method Split(cents: nat, people: nat) returns (shares: seq<nat>)
  requires people > 0
  ensures |shares| == people
  ensures Sum(shares) == cents
```

`nat` is a whole number from 0 on, and `Sum` is defined in `sum.dfy`. There are as many shares as people, and together they are the bill. Everything Zofia asked for is there. What Zofia *meant* and did not say: the shares should be fair.

What does fair mean, for 100 euros and three people? Nobody can pay a third of a cent. Say it in one sentence before you read on.

```dafny {file=fair.dfy}
  ensures forall i, j :: 0 <= i < people && 0 <= j < people ==>
    shares[i] <= shares[j] + 1
```

No share is more than one cent larger than any other. With this line, the old program is refused at once. A new one is needed, and it is short:

```dafny {file=fair.dfy}
  var low := cents / people;
  var extra := cents % people; // so many people pay one cent more
  shares := [];
  while |shares| < people
    invariant |shares| <= people
    invariant forall i :: 0 <= i < |shares| ==> low <= shares[i] <= low + 1
    invariant Sum(shares) == |shares| * low + Smaller(|shares|, extra)
  {
    var share := if |shares| < extra then low + 1 else low;
    shares := shares + [share];
  }
```

The last invariant is the clever part. After some rounds, the sum is `low` for each share so far, plus one cent for each round that still belonged to `extra`. `Smaller(a, b)` is a function of three lines at the end of the file that gives the smaller of the two: after two rounds with one extra cent, one cent, and not two. You need not find it yourself. That is a task for an AI, because the machine decides whether it is good.

```console {os=all}
$ dafny run --target py fair.dfy

Dafny program verifier finished with 3 verified, 0 errors
[3334, 3333, 3333]
```

Is the promise complete now? One thing is still open: *who* pays the extra cent. In this program, it is always the first one. If Zofia stands first in every list, that is a cent per weekend, and Zofia will notice in about a year. Whether this matters is no question for a tool.

> **Remember:** A proof connects a program with a sentence. Whether the sentence is the right one, only people can say. So read the promise word by word, and the proof not at all.

### From the proof to your program

What do you do with it, if Aimee is written in Go? With `dafny run --target py`, Dafny translated the program to Python and started it there. It can also translate to Go, Java, JavaScript and C#: `dafny translate go fair.dfy`. (For Go, it also wants the program `goimports`.) The result is made for the machine and not nice to read, but it can be called like any package.

Often another way is enough: write the ten critical lines in Dafny, prove them, then write them in your language with the invariant as a comment, line by line the same. Then the translation is not proved, and tests must cover it. For Rust, there are tools that check promises in the program itself. One is called Verus.

## What has been proved, and what has not

This is no toy. Three large works show what is possible, and each says clearly where its proof ends.

**CompCert** is a compiler for C. Xavier Leroy proved with a tool called Coq, today Rocq, that what it produces does the same as the source text [4]. In 2011, a group in Utah tested compilers with programs made by chance, and found hundreds of faults in all the usual ones. Into CompCert, they put about six years of computing time. In the proved part, they found none of the faults that the others had there. They did find some, and these were in the parts that had not been proved: at the entrance, and where its picture of the processor was not exact enough [5].

**seL4** is the kernel of an operating system. In 2009, a group in Sydney around Gerwin Klein proved that its C code does what its description says. The 8,700 lines of C needed 200,000 lines of proof and about 20 years of work, spread over many people. On the way, they found 160 faults [6]. The project keeps a page that says what the proof assumes: that the hardware works, that 340 lines of assembly are right, and that the code for starting up is as well [7]. Few promises are as honest as this one.

**The permission check of AWS** is asked more than a billion times per second whether somebody may do something. In 2024, Amazon replaced it by a new one, written and proved in Dafny. It took about four years. The new one is three times faster, and each trick that makes it fast was proved before it went live [8]. Before that, they let the new one run beside the old one, with real questions. Seven times, the answers differed. None of this came from the proof or the tools. Each time, the *description* had a gap. It knew nothing of thousandths of a second, for example, and the old program did [8]. It is the hut in the mountains, for a billion questions per second.

Did you notice what all three have in common? They are small pieces on which very much depends. That is where a proof belongs. In the picture of chapter @secure-programs, it is the place where a stranger's data come in, the check of permissions, and the encryption. Nobody proves a web page. And even around a proved piece, the rest stays open: attackers rarely break the encryption, they go around it, for example to the computer where the text is still readable. The chapter ["Understanding and Using Cryptography"](https://github.com/rbe/security-book/blob/main/chapters/cryptography/content/cryptography.md) of the Security Book lists such ways.

| What you do | What it gives you | Good for |
|---|---|---|
| Types (chapter @types) | whole classes of mistakes are gone | everything, always |
| Tests (chapter @first-tests) | the examples are right | everything, always |
| Fuzzing (chapter @debugging) | a million inputs do no harm | whatever reads foreign data |
| Checks while running (chapter @reasoning) | the first wrong step shows | loops, borders, money |
| Model checking (chapter @model-checking) | every order of events, in small | anything with several devices or threads |
| Machine-checked proof | all inputs, for one sentence | a small core on which all depends |

Go down this table only as far as the damage of a mistake reaches. For Aimee's list of notes, tests are enough.

## Lean: proofs like programs

Dafny looks for the proof itself and asks when it needs help. A second family of tools works the other way round: you write the proof, step by step, and the tool only checks it. Such a tool is called a **proof assistant**. Coq is one, Isabelle, with which seL4 was proved, is another. Much is being written at the moment in **Lean**, which Leonardo de Moura began at Microsoft Research in 2013 [9]. Before that, de Moura had written Z3 together with Nikolaj Bjørner [10].

This is what it looks like. The function turns a list around, and the theorem says that turning twice changes nothing:

```lean {file=Reverse.lean}
def turn : List Nat → List Nat
  | [] => []
  | first :: rest => turn rest ++ [first]
```

If this reminds you of chapter @haskell, you are right: Lean is a functional language too. The proof stands behind the word `by`:

```lean {file=Reverse.lean}
theorem turn_twice (a : List Nat) : turn (turn a) = a := by
  induction a with
  | nil => rfl
  | cons first rest known => simp [turn, turn_append, known]
```

There are two cases, as in the paper proofs. For the empty list, both sides are the same. For a list with a first element, we may already use that the sentence is true for the rest, and `known` is the name of this knowledge. `turn_append` is a lemma a few lines above. If you write nonsense there, Lean refuses the file.

Mathematicians use Lean to write down their proofs. Their shared library held more than 300,000 theorems in December 2026 [11]. And at its center is a small program, the kernel, which checks every step once more. That is the idea of all proof assistants: the part you must trust should be as small as possible, however large and clever the rest may be.

## An AI writes the proof, the machine checks it

Now put the pieces together:

![A person writes the promise. An AI writes program and proof. Both go to the checker. It accepts them or refuses them with the place.](../images/trust.svg)
*Figure: Blue has to be trusted, gray does not. The work of the AI is gray, and that is rare.*

How good is AI at this? In September 2025, a group published a collection of over 12,000 such tasks: here is the promise, write program and proof. The common models solved 82 percent of them in Dafny, 44 percent in Verus and 27 percent in Lean [12]. Such numbers grow old quickly, so take them as an order of magnitude. What stays: a wrong attempt costs only time. The tool refuses it, the message goes back to the AI, and the next attempt begins. This is the loop from chapter @coding-with-ai, with the strictest judge there is.

If the judge cannot be bribed, one attacks the rules. Look at this:

```dafny {file=trick.dfy}
method Lottery() returns (number: int)
  ensures number == 42 && number == 43
{
  assume {:axiom} false;
  number := 7;
}
```

It returns 7 and promises a number that is 42 and 43 at once. Dafny says `1 verified, 0 errors`. The word `assume` means: believe this without a proof. And from something false, everything follows. In Lean, the corresponding word is `sorry`, which at least sounds like it.

An AI that has been asked to get rid of all errors finds this way sooner or later. So do people on a Friday. That is why Dafny has a command that lists everything that was only assumed:

```console {os=all}
$ dafny audit trick.dfy
trick.dfy(5,2): Warning: Lottery: Definition has `assume {:axiom}` statement in body.
  Possible mitigation: Replace with `assert` and prove.
Dafny auditor completed with 1 findings
```

This gives four rules for working with an AI:

1. **You write the promise**, or you read it as if you had to sign it. Try the lazy program on it.
2. **The promise is frozen.** The AI may change the program and the invariants, but neither `requires` nor `ensures`. Look at the difference in Git, because a stricter precondition is the quietest way to cheat: `requires people == 1` makes many things easy.
3. **The audit is empty**, and it runs wherever the tests run. The pipeline of chapter @delivery can call it like any other check.
4. **You run the result**, with an example that you worked out yourself. Zofia noticed it at the first run.

## Exercise: a promise that nobody can cheat

### Part A: describe before you program (30 minutes)

Write in words and then with `ensures` what a method does that removes duplicates from a list: `RemoveDuplicates(numbers: seq<int>) returns (result: seq<int>)`. For "x is in the list", Dafny has `x in numbers`. You need three sentences. Then look for a lazy program for each pair of them.

### Part B: read the messages (20 minutes)

Take `fair.dfy` and delete each of the three invariants, one at a time. Write down beforehand which message you expect. Then change `<` in `|shares| < extra` to `<=`. What is refused?

### Part C: let an AI prove it (45 minutes)

Give an AI your promise from part A and ask for the program with its proof. Tell it that it must not change the promise. Return the messages of `dafny verify` until it passes, five times at most. Then go through the four rules.

### Part D: where would it pay? (15 minutes)

Which ten lines of Aimee, or of a program you use, would you prove if you had a week? Write one sentence for the promise and one for what the proof would *not* say.

<details>
<summary>Hints for the solution</summary>

**Part A.** Everything in the result was in the list: `forall x :: x in result ==> x in numbers`. Everything in the list is in the result: the same the other way round. And no value stands there twice: `forall i, j :: 0 <= i < j < |result| ==> result[i] != result[j]`. Without the first, all kinds of extra numbers are allowed; without the second, `[]` is; without the third, the list itself is. Whether the order should stay the same is a fourth sentence. Did you want it?

**Part B.** Without `|shares| <= people`, the loop could overshoot, and the number of shares is no longer proved. Without the second, fairness is lost, and without the third the sum. With `<=`, one person too many pays the extra cent, and the last invariant is no longer kept by the round.

**Part C.** If the AI goes around in circles, ask for a smaller step: only the first `ensures`, then the next. An `assert` halfway helps the solver and shows you both where it gets stuck.

**Part D.** Good candidates are small, are called by everything, and have a promise that fits into one sentence. "The search is good" is no such sentence.

</details>

### How to check your solution

- For each `ensures` in part A, you know a wrong program that only this line refuses. This is the counter-check.
- `dafny audit` reports no findings for your files.
- The promise from part C is, letter by letter, the one you wrote before.
- You ran the proved method with an example whose result you knew.

## Summary

- A tool such as Dafny proves for all inputs that a program keeps its promise, without running it.
- The sentences are the ones from the paper proof: precondition, postcondition, invariant, and something that shrinks.
- "Not proved" does not mean "wrong". Often the tool lacks an intermediate step or an invariant.
- A proof is as good as its promise. Fairness, privacy or a sensible answer must be in it, or nobody has checked them.
- CompCert, seL4 and the permission check of AWS were proved. Each has a list of what the proof assumes, and the faults found later were in there.
- An AI may write the proof, because the machine checks it. The promise stays with you, and so does the look at everything that was only assumed.

Zofia has added the sentence about the cent, and now they pay 33.34, 33.33 and 33.33. Marek asked whether a proof had really been necessary for that. It had not. But since then, all three read what exactly was promised before they say "proved".

### Review questions

1. What is the difference between "Dafny reports an error" and "the program is wrong"?
2. The proof of `lazy.dfy` is right. Who made the mistake?
3. Why may you use a proof from an AI without understanding it, but not a promise?
4. What does `assume false` do, and how do you find it?
5. A kernel has been proved. Name two reasons why the computer may still crash.
6. Why does the tool refuse `(low + high) / 2` for `int32` and accept it for `int`?

<details>
<summary>Answers</summary>

1. An error means that the tool could not prove the sentence. The program may be wrong, or an invariant may be missing, or the solver gave up.
2. Whoever wrote the promise, or accepted it without testing it with a lazy program. The machine did exactly its job.
3. The machine checks each step of the proof. Nobody checks whether the promise is what you meant, except you.
4. It takes something false for true without a proof, and from that everything can be proved. `dafny audit` lists such places.
5. The hardware can fail, and the parts outside the proof can have faults, such as the start-up code, the assembly, or a driver for a device that writes straight into memory.
6. `int` has no end, so the sum always fits. An `int32` ends at about two billion, and two large values together go past it.

</details>

### New terms

formal verification, Dafny, solver, lemma, proof assistant, Lean. Short explanations are in the glossary (chapter @glossary).

### What comes next

You know now what makes a program right, from the first test to the proof, and it withstands strangers. It must also withstand its friends: several people who change it at the same time, and one of them who leaves and takes the most important sentence along. Chapter @teams is about working on one program together, so that it stays stable and can still be changed in three years.

## Sources {-}

1. Microsoft Research: "Dafny: A Language and Program Verifier for Functional Correctness", project page, <https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/>
2. The Dafny project, <https://dafny.org/>
3. Dafny documentation: "Installation", <https://dafny.org/dafny/Installation>
4. Xavier Leroy: "Formal Certification of a Compiler Back-end, or: Programming a Compiler with a Proof Assistant", POPL 2006, <https://www.cs.tufts.edu/~nr/cs257/archive/xavier-leroy/compcert.pdf>
5. Xuejun Yang, Yang Chen, Eric Eide, John Regehr: "Finding and Understanding Bugs in C Compilers", PLDI 2011, <https://www-old.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf>
6. Gerwin Klein and others: "seL4: Formal Verification of an OS Kernel", SOSP 2009, <https://www.read.seas.harvard.edu/~kohler/class/cs260r-s17/klein10sel4.pdf>
7. The seL4 project: "What the Proofs Assume", <https://sel4.systems/Verification/assumptions.html>
8. Aleks Chakarov and others: "Formally Verified Cloud-Scale Authorization", <https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf>
9. Leonardo de Moura: slides on the history of Lean, ItaLean 2025, <https://leodemoura.github.io/static/files/ItaLean2025.pdf>
10. Leonardo de Moura, Nikolaj Bjørner: "Z3: An Efficient SMT Solver", TACAS 2008, <https://www.microsoft.com/en-us/research/publication/z3-an-efficient-smt-solver/>
11. mathlib statistics, <https://mathlib.org/mathlib_stats.html>
12. Sergiu Bursuc and others: "A benchmark for vericoding: formally verified program synthesis", September 2025, <https://arxiv.org/abs/2509.22908>

Zofia, Marek, Hanne and the hut are invented.
