# Reasoning about programs: why it is right

**Learning goal:** After this chapter you can say what must be true before, during and after a loop, show with it on paper that a small program is right, and let the program watch these sentences while it runs.

**Prerequisites:** chapters @algorithms, for searching and sorting, and @design, for preconditions and invariants. You need Python, and Rust for one example.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4 and Rust 1.93.1. All times come from one machine and vary from run to run. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## The coat that is not there: what four good tests say

Nadia works in the cloakroom of a theater. In the evening there are 400 coats on numbered hooks, and after the first act some people go home. A small program knows which numbers are still hanging. An AI wrote it, with a binary search, because Nadia had once read that this is the fast one. Nadia tried four numbers. All four answers were right.

At half past ten, a man with number 219 stands at the counter. "219 is not here," says the program. The man looks past Nadia. The coat hangs behind them, and it is green.

Here is the function. The numbers are in order, as a binary search needs them:

```python {file=cloakroom.py}
def find(tags, wanted):
    low = 0
    high = len(tags) - 1
    while low < high:
        middle = (low + high) // 2
        if tags[middle] == wanted:
            return middle
        if tags[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return None
```

Do you see the mistake? Take a minute. Then run it, with the programs of the folder `reasoning` from [software-development-examples](https://github.com/rbe/software-development-examples). These were Nadia's four tests:

```console {os=all}
$ python3 cloakroom.py
212 4
207 1
220 7
230 None
```

Three coats are found at the right place, and 230 was picked up long ago. So how bad can it be? `every_place.py` takes short rows of coats and asks for every single one:

```console {os=all}
$ python3 every_place.py
 1 coats, not found: [0]
 2 coats, not found: [1]
 3 coats, not found: [0, 2]
 4 coats, not found: [0, 3]
 5 coats, not found: [1, 4]
 6 coats, not found: [1, 3, 5]
 7 coats, not found: [0, 2, 4, 6]
 8 coats, not found: [0, 2, 4, 7]
 9 coats, not found: [0, 3, 5, 8]
10 coats, not found: [0, 3, 6, 9]
```

Of ten coats, four are missing. Nadia's tests happened to ask for the others. And if the row has a single coat, it is never found.

Trying out all small cases is a strong kind of test, and you will use it again below. It shows *that* something is wrong. It does not say *why*, and it says nothing about rows of 400. For that we need another tool, and it works without a computer: **reasoning** about the program, one sentence at a time, until you know why it must be right, or until you find the place where the sentence breaks.

You know the evening on which a loop works for nine and fails for ten, and somebody shifts a `+ 1` until the tests are green. An AI can shift faster, and it cannot be asked afterwards what it was thinking. In both cases, the sentences of this chapter are what is missing.

## Before and after: what a program promises

You know the two ends from chapter @design. The *precondition* says what must be true before a piece of program begins. The *postcondition* says what is true when it has ended. There they were a contract between two functions. Here they get a second job: they are the beginning and the end of a proof.

The idea is almost as old as the computer. In 1949, Alan Turing gave a talk in Cambridge with the question "How can one check a routine in the sense of making sure that it is right?" The answer was to write sentences beside the program that can be checked one by one. Turing did it for a program that calculates factorials [1]. Hardly anybody noticed. In 1967, Robert Floyd did the same for flowcharts in general: every arrow gets a sentence that is true whenever the program passes there [2]. In 1969, Tony Hoare turned it into rules for the text of a program. The paper begins with the claim that "computer programming is an exact science" [3]. On the evening of the green coat, that sounds bold.

Hoare's notation is still in use, with the sentences in braces around the program:

```text
{ before }  program  { after }

{ numbers is in order }  low = first_not_smaller(numbers, wanted)  { ... }
```

Read it like this: if the first sentence is true, and the program runs and comes to an end, then the last sentence is true. Such a line is called a **Hoare triple**. Note the words "and comes to an end". A program that runs forever breaks no such promise. We get to that below.

### Say all that you want

What should stand in the second pair of braces? Try this for the cloakroom: "If the result is a place, the wanted coat hangs there." That sounds good, and it is true of Nadia's program. It is also true of this one:

```python
def find(tags, wanted):
    return None
```

A promise can be kept without any use to you. With sorting, it is the same. "The result is in order" is true for a function that always returns `[]`. The second half is missing: the result holds the same values as the input, each as often as before.

> **Remember:** Test your postcondition with the laziest program you can think of. If the lazy program keeps the promise, a sentence is missing.

The same gap opens when you change a firewall. "The new service can be reached" is also true if you let everything through. The missing half is: what was blocked before is still blocked. The chapter ["Running pf"](https://github.com/rbe/security-book/blob/main/chapters/running-pf/content/running-pf.md) of the Security Book therefore checks both after every change.

For the search we choose a sentence that leaves no way out. It does not ask for the wanted number, but for the border: the place of the first number that is not smaller. Everything before the result is smaller than `wanted`, and everything from the result on is not smaller. For every row in order there is exactly one such place, even if the number itself is missing. Then `find` has little left to do:

```python {file=search.py}
def find(numbers, wanted):
    place = first_not_smaller(numbers, wanted)
    if place < len(numbers) and numbers[place] == wanted:
        return place
    return None
```

## Backwards through an assignment

How do you get from one sentence to the next? For a line that changes a variable, there is a trick that seems the wrong way round at first. Start with what you want to be true *after* the line, and ask what must have been true *before* it.

Say the line is `low = middle + 1`, and afterwards this should hold: "all numbers before `low` are smaller than `wanted`". Then replace `low` by what it gets:

| | Sentence |
|---|---|
| after | all numbers before `low` are smaller |
| the line | `low = middle + 1` |
| before | all numbers before `middle + 1` are smaller |

The lower sentence is what the line needs. Is it true at this place in the program? The line stands behind `if numbers[middle] < wanted`. So the number at `middle` is smaller. The numbers are in order, so all before it are smaller as well. Together, these are exactly the numbers before `middle + 1`. Done, and we did not run anything.

Hoare's rule for assignments works like this [3]. Edsger Dijkstra, whom you met in chapter @first-tests with a remark about tests, made it the center of a whole method in 1975: for each statement, calculate the weakest sentence that is enough to reach the goal, and go through the program from the back to the front [4]. It is called the **weakest precondition**. Weakest means: it demands nothing beyond what is needed.

An `if` adds what you have just used. In the first branch, you know the condition is true, and in the second that it is false. Many programs with a mistake in them have an `else` whose author never said aloud what is known there.

### Try it: what does this line need?

After the line `rest = rest - coin`, the sentence "`rest` is at least 0" should be true. What must be true before it? Replace `rest`: "`rest - coin` is at least 0", in other words `coin` is at most `rest`. That is the `if` that belongs in front of it. You have calculated a line of the program.

## What is true in every round: the loop invariant

Loops are harder. You cannot go through all rounds one by one, because you do not know how many there will be. The way out is a sentence that is true in *every* round. It is called a **loop invariant**: it is true before the first round, and each round keeps it true. The word invariant is the one from chapter @design, where a document had to keep its promise after every method. Here the loop has to keep it after every round.

A proof with an invariant answers three questions:

1. **Start:** Is the sentence true before the first round?
2. **Round:** If it is true at the beginning of a round, is it still true at the end?
3. **End:** When the loop stops, does the sentence, together with the reason for stopping, give what we wanted?

The first two together reach every round. The start is good, so round one begins well and ends well, so round two begins well, and so on, for ten rounds or ten million. Mathematicians call this induction. Chapter @functions-and-lists used the same thought for functions that call themselves.

The third question is the one people skip. An invariant can be true and useless. "`low` is not negative" is an invariant of the search and helps nobody.

### Finding the sentence

How do you find a good invariant? Stop the loop in the middle, in your head, and describe what has been achieved. For the binary search, three zones lie side by side:

![Ten numbers in four rows, one for each state of the search for 214. At the start all are gray. After round 1 the five on the right are green, after round 2 the first three are blue, and at the end five are blue and five are green.](../images/zones.svg)
*Figure: The invariant in one picture: blue is always smaller, green never is. The gray zone holds what nobody knows yet, and the search is over when it is empty.*

In words: *all numbers before `low` are smaller than `wanted`, and all from `high` on are not smaller.* The gray zone is everything from `low` up to, but not including, `high`. Now write the loop so that the sentence stays true:

```python {file=search.py}
    low = 0
    high = len(numbers)
    # In every round: all before low are smaller, all from high on are not.
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < wanted:
            low = middle + 1
        else:
            high = middle
    return low
```

This is the search from chapter @algorithms. There you had to take it on trust that `high = middle` has no `- 1` and `low = middle + 1` has a `+ 1`. Now each of them has a reason.

## The proof on paper: a binary search

Take a sheet of paper and answer the three questions yourself before you read on.

**Start.** `low` is 0, and before place 0 there are no numbers. Of no numbers at all, you may say anything, so "all are smaller" is true. `high` is the length, and from there on there are no numbers either. True.

**Round.** The loop runs, so `low < high`, and `middle` lies in the gray zone: at least `low` and less than `high`. There are two cases.

- `numbers[middle]` is smaller. Then all before it are smaller too, and `low` may move behind `middle`. That is the assignment from above.
- It is not smaller. Then all behind it are not smaller either, because the row is in order. So the green zone may begin at `middle` itself. `middle` belongs to it, and that is why there is no `- 1`.

**End.** The loop has stopped, so `low < high` is false. `low` never gets past `high`, so the two are equal. The gray zone is empty. Everything before `low` is smaller, and everything from `low` on is not smaller. This is, word for word, the postcondition.

Where did we use that the numbers are in order? Twice, in the two cases. That is a useful by-product: a proof tells you what each precondition is good for. If you never need one, delete it.

### What was wrong in the cloakroom

Now put the three questions to Nadia's program. Its `high` begins at the *last* number, so its gray zone includes `high`. The sentence is: "If the coat is there at all, it hangs between `low` and `high`, both included."

The start is fine. Each round is fine: `middle` has been looked at, so both borders may jump over it. The end is the problem. The loop stops when `low` equals `high`. Then the gray zone still holds one number, at which nobody has looked, and the program says `None`.

The repair is one character: `while low <= high`. But look at how we got there. We did not shift signs until the tests were green. We asked which sentence was meant, and found the only line that does not fit it. Half-open zones like ours, with `high` just behind the last gray number, avoid this trap, and Python's own slices work the same way.

> **Remember:** If you are not sure whether it is `<` or `<=`, `middle` or `middle + 1`, do not try both. Write the invariant, and it decides.

## Why does it end?

So far we have proved: *if* the loop ends, the result is right. The version with this one change keeps the invariant as well:

```python
        if numbers[middle] < wanted:
            low = middle  # was: middle + 1
```

Look for 2 in the list `[1]`: `low` is 0, `high` is 1, `middle` is 0. The number is smaller, and `low` becomes 0. It already was. Next round, same thing, until somebody pulls the plug.

Floyd had the argument for this too: show that "each step of a program decreases some entity which cannot decrease indefinitely" [2]. For us, that is the width of the gray zone, `high - low`. It is a whole number and never below 0. In each round, either `low` jumps past `middle`, or `high` comes down to `middle`, which is less than `high`. Both make the zone smaller by at least one. A whole number that falls in every round and cannot fall below 0 must stop falling. So the loop ends.

Such a number is called a **loop variant**. For a `for` loop over a list, you need not look for one, because the list has an end. For a `while`, always ask for it. Good candidates are the length of the rest, the number of open tasks, or the attempts that are left. If you find none, write a limit into the loop.

That you do not always find one is no fault of yours. For the few lines of `collatz.py` in chapter @query-language, nobody has found a proof so far, and a program that decides it for all programs cannot exist.

## The same for sorting

Insertion sort takes one value after the other and puts it in its place among those that are already sorted. The invariant is almost this very sentence, and this time it stands in the program as a check:

```python {file=sorting.py}
def insertion_sort(values):
    done = []
    for number, value in enumerate(values):
        # In every round: done is in order and holds the first `number` values.
        assert in_order(done) and Counter(done) == Counter(values[:number])
        place = len(done)
        while place > 0 and done[place - 1] > value:
            place -= 1
        done.insert(place, value)
    assert in_order(done) and Counter(done) == Counter(values)
    return done
```

`Counter` counts how often each value occurs, so equal counters mean: the same values, each as often. At the end, `number` has reached the length of the list, and the invariant turns into the postcondition. Both halves are needed. If you drop the second, `done = []` in every round would do.

There is a loop inside the loop, and it has its own invariant. Everything from `place` on is larger than `value`. When it stops, either `place` is 0, or the number before it is not larger. In both cases `value` fits exactly there.

### A sentence that was almost true

Does anybody do this with real programs? In 2015, a group around Stijn de Gouw and Frank de Boer wanted to prove that TimSort is right. TimSort is the sorting method that came with Python, Java and Android. The program sorts pieces of the list and keeps notes of their lengths, and a comment stated an invariant about these lengths. The proof would not work out. The code checked the sentence only for the last three pieces, and with a cleverly built list it became false for an older one. Then the array for the notes was too short, and the program crashed [5].

So a method that so many used for years had a fault that no test had shown. The attempt to write down why it is right found it, and the authors could say exactly what to change: check one more piece. A proof that fails at a certain line is one of the best bug reports there is.

## Let the program watch the proof

A sentence on paper can be wrong like any other sentence. But most of ours can be calculated, and then the program can watch them. This is the search once more, with each sentence as an `assert`:

```python {file=checked.py}
    while low < high:
        assert smaller(numbers[:low], wanted), "left of low"
        assert not_smaller(numbers[high:], wanted), "from high on"
        width = high - low
        middle = (low + high) // 2
        if numbers[middle] < wanted:
            low = middle + 1
        else:
            high = middle
        assert 0 <= high - low < width, "the gap must shrink"
```

Before the loop, another `assert` checks the precondition, and after it, two check the postcondition. Then we run it on *every* row of up to seven numbers with values from 0 to 5, and look for each number from -1 to 6:

```console {os=all}
$ python3 checked.py
13728 calls, every sentence was true
```

Now break it. Change `low = middle + 1` to `low = middle`, and predict what happens. Without the checks, the program would hang and say nothing. With them, it takes a moment:

```console {os=all}
$ python3 checked.py
...
AssertionError: the gap must shrink
```

Put it back, and let `high` begin at `len(numbers) - 1`. Now the message is `after: right`. It says which sentence is no longer true, and so it says which thought was wrong. Compare this with "219 is not here".

### What the checks cost

Every `assert` in the loop walks through the whole list. Nothing is left of the speed of a binary search:

| 10,000 numbers | One search |
|---|---|
| `search.py` | about 0.9 microseconds |
| `checked.py` | about 2,800 microseconds |

That is a factor of 3,000. So checks of this kind belong in tests and into the days when you write the program. Python drops every `assert` when it is started with `-O`. In Rust, you decide for each check. `assert!` always stays, and `debug_assert!` disappears when the program is built with optimization [6]:

```rust {file=search.rs}
    debug_assert!(numbers.is_sorted(), "before: in order");
    let mut low = 0;
    let mut high = numbers.len();
    while low < high {
        debug_assert!(numbers[..low].iter().all(|n| *n < wanted));
        debug_assert!(numbers[high..].iter().all(|n| *n >= wanted));
```

The last line of `main` looks for 214 in the list `[214, 203]`, which is not in order. Once with the checks, once without:

```console {os="Linux, macOS"}
$ rustc --edition 2024 search.rs && ./search
214 at 5
999 at 10

thread 'main' (23) panicked at search.rs:4:5:
before: in order
$ rustc -O --edition 2024 search.rs && ./search
214 at 5
999 at 10
214 at 2
```

Place 2 does not even exist in a list of two. Without its check, the function calculates on, and somebody far away gets a strange result. Garbage in, garbage out, and very politely.

Go has no `assert`, on purpose, as you saw in chapter @design. There, such checks stand in the test, which calls the function on all small lists.

## What a proof on paper does not say

In chapter @algorithms you read that the binary search in Java's library had a mistake for about nine years. It is time to add a detail. Joshua Bloch, who reported it, had taken the method from a well-known book by Jon Bentley, and Bentley had *proved* it there [7]. The proof was right, about whole numbers. A computer's integers end at some point, and `low + high` went past that end.

So a proof is always about a picture of the program, in which some things are left out: numbers without a limit, memory that never runs out, nobody else who changes the list meanwhile. Our proof above has the same gap. In Python it does no harm, because the integers there really have no end. In Go and Rust, we write `low + (high - low) / 2`.

Bloch's conclusion: "It is not sufficient merely to prove a program correct; you have to test it too" [7]. Together with Dijkstra's remark that tests show only the presence of bugs, this makes a pair. Tests ask the real program a few questions. A proof answers all questions about a picture of it.

| | Test | Check while running | Proof on paper |
|---|---|---|---|
| Speaks about | the real program | the real program | a picture of it |
| Covers | the inputs you tried | the inputs that occur | all inputs |
| Finds | wrong results | the first wrong step | a thought that was never thought through |
| Costs | little | time in every run | half an hour for ten lines |

Half an hour for ten lines is a lot. Nobody should do this for a whole program. Do it for the ten lines that matter: a loop with borders, a calculation with money, code that deletes. For the rest, it is enough to know the three questions and to hear when one has no answer.

### Ask an AI for the sentence

An AI knows the vocabulary well, because the literature is full of it. Use that, but ask for something you can check:

> Here is a loop. Write its invariant as one sentence and as an `assert` that calculates it. Then answer: why is it true before the first round, why does each round keep it, and why does it give the postcondition together with the end of the loop? Which number gets smaller in every round?

Do not believe the answer because it sounds like mathematics. Three things often go wrong. The sentence is true but too weak, such as "`low` and `high` are valid positions". The answer repeats in words what the code does. Or the proof is about the program the AI expected, and yours differs by one character. The `assert` finds the last one in a second. For the first, put the third question once more: does it follow, or do you only hope so?

## Exercise: write the sentence first

### Part A: the largest number (15 minutes)

This function returns the largest number of a list:

```python
def largest(numbers):
    best = numbers[0]
    for number in numbers[1:]:
        if number > best:
            best = number
    return best
```

Write down the precondition, the postcondition and the invariant. Test your postcondition with a lazy program.

### Part B: Dijkstra's flag (45 minutes)

A list holds the words "red", "white" and "blue" in any order. Sort it in a single pass, only by swapping two places, so that all red ones stand first, then the white, then the blue. Dijkstra used this task to teach how a program and its proof grow together, and it is named after the flag of the Netherlands [8].

Before you write a line of code, draw the list as it looks in the *middle* of the work. How many zones are there? Give their borders names and write the invariant. Then write the loop, with the invariant as `assert`.

### Part C: one round too few (15 minutes)

Change `while low < high` in `checked.py` to `while low < high - 1`. Predict which of the messages appears, and for which smallest list.

### Part D: a loop of your own (30 minutes)

Look for a `while` in one of your programs or in Aimee. Write its invariant and its variant beside it. If you find none, ask an AI with the text from above, and check its answer.

<details>
<summary>Hints for the solution</summary>

**Part A.** Before: the list is not empty. After: `best` is in the list, and no number in it is larger. Without the first half, a lazy program could return a million. In every round: `best` is the largest of all numbers seen so far.

**Part B.** There are four zones: red, white, not looked at yet, blue. Three borders are enough. Always look at the first stone of the unknown zone. If it is blue, swap it with the last unknown one, and do *not* move on, because nobody has looked at the stone that came back. The solution is in `flag.py`.

**Part C.** The loop ends with a gray zone of one number, as in the cloakroom. For the list `[0]` and a wanted 1, `low` stays 0, and the message is `after: right`. An empty list is still fine.

**Part D.** Typical variants: the number of lines not read yet, the attempts that are left, the length of a queue. With a queue, watch out: if a round can also add something, its length is no variant. Then count what has been visited.

</details>

### How to check your solution

- Your function in part B passes for *every* list of up to six stones. `itertools.product(["red", "white", "blue"], repeat=6)` supplies them.
- Break your own program on purpose, for example with a `white += 1` in the blue case. This is the counter-check: does an `assert` stop, and does it name the right zone?
- In part C, you wrote your prediction down before you ran it.
- For part D you can say in one sentence why the loop ends.

## Summary

- Precondition and postcondition are the two ends of a proof. Test the postcondition with the laziest program you can think of.
- For an assignment, go backwards: replace the variable in the sentence that should be true afterwards.
- A loop invariant is true before the first round and is kept by each round. Together with the end of the loop, it must give the result.
- A loop variant is a whole number that falls in every round and cannot fall forever. It shows that the loop ends.
- What can be calculated can be checked while the program runs. In tests, these checks show the first wrong step.
- A proof speaks about a picture of the program. So prove the ten lines that matter, and test all of them.

Nadia now has the program with the zones, and above the loop stands its sentence. The man with number 219 got his coat. He had been able to point at it the whole time, and that was the fastest search of the evening.

### Review questions

1. "If the result is a place, the coat hangs there." Why is this postcondition too weak?
2. After `count = count + 1`, `count` should be at most 10. What must be true before?
3. Name the three questions for a loop invariant.
4. A loop has a correct invariant, and still the program delivers nothing. What may be missing?
5. Why does the search need `high = middle` and not `high = middle - 1`?
6. A binary search was proved and still failed with a billion numbers. Was the proof wrong?

<details>
<summary>Answers</summary>

1. A function that always returns "not there" keeps it. The other half is missing: if the coat is there, the result is its place.
2. `count + 1` is at most 10, so `count` is at most 9.
3. Is it true at the start? Does each round keep it? Does it give the postcondition together with the reason for stopping?
4. The proof that it ends. An invariant says nothing about a loop that runs forever.
5. The green zone begins at `high`, and `numbers[middle]` belongs to it: it is not smaller. With `- 1`, the zone would take in a number at which nobody has looked.
6. No, but it spoke of whole numbers without a limit. The numbers of the computer had one. The picture did not fit in this point.

</details>

### New terms

Hoare triple, weakest precondition, loop invariant, loop variant. Short explanations are in the glossary (chapter @glossary).

### What comes next

Every loop in this chapter had its list to itself. The two laptops of chapter @distributed-systems do not: while one compares, the other writes, and in between a message gets lost. An invariant still helps, but now every step of everybody has to keep it, in every order in which the steps can happen. Those are too many for a pencil. In chapter @model-checking, a small program goes through all of them. Later, in chapter @machine-proofs, a machine also reads the kind of proof that you have just written.

## Sources {-}

1. Krzysztof R. Apt, Ernst-Rüdiger Olderog: "Fifty Years of Hoare's Logic", 2019, with Turing's talk "Checking a Large Routine" of 1949, <https://arxiv.org/abs/1904.03917>
2. Robert W. Floyd: "Assigning Meanings to Programs", 1967, <https://www.i2m.univ-amu.fr/perso/lionel.vaux/ens/imd-seminaire/Floyd-AssigningMeanings1967.pdf>
3. C. A. R. Hoare: "An Axiomatic Basis for Computer Programming", Communications of the ACM, October 1969, <https://www.diag.uniroma1.it/degiacom/didattica/metodiformali/aa2011-12/materiale/3-Pre-Post-program-analysis/references/Hoare-CACM-69.pdf>
4. Edsger W. Dijkstra: "Guarded commands, non-determinacy and formal derivation of programs" (EWD472), 1975, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD472.html>
5. Stijn de Gouw, Frank de Boer: "Fixing the Sorting Algorithm for Android, Java and Python", <https://ir.cwi.nl/pub/23712/23712A.pdf>
6. Rust documentation, `debug_assert!`, <https://doc.rust-lang.org/std/macro.debug_assert.html>
7. Joshua Bloch: "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research Blog, 2 June 2006, <https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/>
8. NIST, Dictionary of Algorithms and Data Structures: "Dutch national flag", which names Edsger W. Dijkstra: A Discipline of Programming, 1976, <https://xlinux.nist.gov/dads/HTML/DutchNationalFlag.html>

Nadia, the theater and the green coat are invented.
