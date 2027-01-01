# Model checking: try every order

**Learning goal:** After this chapter you can describe a design as states and steps, let a program try every order of events, and read the shortest way to a mistake, in Python and in TLA+.

**Prerequisites:** chapter @distributed-systems, with its two laptops, and @reasoning, for the word invariant. You need Python. For the second half, you need Java 11 or newer and one file of the TLA+ tools.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, OpenJDK 25.0.5.1 and `tla2tools.jar` from the page of releases, in its version of 31 December 2026. The output of TLC is shortened. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. The extension for Visual Studio Code was not tried out. State: December 2026.

## A thousand green tests, one lost note

Kaja and Ulf, the two organ builders, are back. Their laptops exchange notes now, and Ulf finds the exchange wordy: each time, the two compare what they know about every single note. "Most of the time, nothing has changed. The train should simply remember what it has not delivered yet."

So Ulf designs something simpler, an **outbox**. When Kaja writes on the train, the note goes into the outbox. The train sends it, again and again, because the line fails in tunnels. When the workshop has the note, it sends back a receipt. When the receipt arrives, the outbox is emptied, and there is silence on the line.

This sounds right. Ulf builds it, writes a test that plays it by chance, and lets it run a thousand times. All green. Three weeks later, a sentence of Kaja's is missing in the workshop. The train is sure that it was delivered.

`by_chance.py` is such a test. In it, the line is quick and Kaja writes slowly, as in real life. Copy the folder `model-checking` from [software-development-examples](https://github.com/rbe/software-development-examples):

```console {os=all}
$ python3 by_chance.py
2783 good runs, and then a lost text
```

Try to find the mistake in Ulf's design before you read on. It is in the description above, and no line of code is needed.

A test by chance takes *one* order of events per run. Unusual orders come up as rarely in the test as they do in life, and in life there are more days than you have test runs. This chapter turns the question around. Leave the network, the files and the speed aside, keep only what can happen, and try *every* order. That is **model checking**.

It fits a time in which an AI writes the code for a design in a minute. The faster code is written, the more a mistake in the design costs, because it is quickly in five places. And an AI can explain convincingly why Ulf's outbox is safe. The program of [the section after next](#try-every-order-a-checker-in-thirty-lines) cannot be convinced.

## States and steps

To try everything, we need to say what "everything" is. A **model** of a design consists of two parts:

- a **state**: all that matters at one moment, as a few plain values,
- the **steps**: what can happen next, and which state follows.

You know this from the state machine in chapter @design. There, one document moved through five states. Here, the state describes the *whole system*: train, workshop and the line between them.

```python {file=exchange.py}
# A state is a tuple: written, outbox, workshop, line.
#   written    number of the newest text on the train
#   outbox     True: the train still has something to deliver
#   workshop   number of the text that the workshop has
#   line       every message ever sent, notes and receipts
START = (0, False, 0, frozenset())
TEXTS = 2
```

There is one note, and its texts are numbered: Kaja writes text 1 and later text 2. Two are enough, as you will see. What stands in the text does not matter, so it is not in the model.

The line is a trick that Leslie Lamport's models often use. It is a set of messages, and nothing is ever taken out. A message in the set *can* arrive, at any time. If it never does, it was lost. If it arrives late, it was overtaken. If it arrives twice, it was repeated. So a plain set describes everything a bad network does.

Now the steps. Each `yield` is one thing that can happen, with its name and the state after it:

```python {file=exchange.py}
def steps(state):
    """Yield every step that is possible now: its name and the state after it."""
    written, outbox, workshop, line = state
    if written < TEXTS:
        yield f"train writes text {written + 1}", (written + 1, True, workshop, line)
    if outbox:
        yield f"train sends text {written}", (
            written, outbox, workshop, line | {("note", written)})
```

Kaja can write as long as there are texts left. If something is in the outbox, the train can send it. The rest is about messages that arrive:

```python {file=exchange.py}
    for kind, number in sorted(line):
        if kind == "note":
            yield f"workshop receives text {number}", (
                written, outbox, number, line | {("receipt", 0)})
        else:
            yield "train receives a receipt", (written, False, workshop, line)
```

This is Ulf's design, complete, on less than a page. It has no loops that wait, no error handling and no format for the messages. All the more clearly you see what it claims.

And what should always be true? You know the word for it from chapter @reasoning: an invariant. In a loop, one kind of round had to keep it. Here every step has to keep it, whoever takes it and whenever:

```python {file=exchange.py}
def nothing_lost(state):
    """An empty outbox means that the workshop has the newest text."""
    written, outbox, workshop, _ = state
    return outbox or workshop == written
```

## Try every order: a checker in thirty lines

The checker begins with the start, follows every step from there, then every step from the new states, and so on. It remembers each state it has seen, so it looks at none twice. This is the search that found the shortest way to the bees in chapter @data-structures: a queue, and a dictionary for what is known.

```python {file=checker.py}
    came_from = {start: None}
    waiting = deque([start])
    while waiting:
        state = waiting.popleft()
        possible = [(name, after) for name, after in steps(state) if after != state]
        if not always(state) or not possible and not at_the_end(state):
            return len(came_from), way_to(state, came_from)
        for name, after in possible:
            if after not in came_from:
                came_from[after] = (name, state)
                waiting.append(after)
    return len(came_from), None
```

For every state, `came_from` holds the step that led there. If a state is bad, `way_to` goes back from it to the start. And because the queue first takes everything that is one step away, then two steps, then three, the first way found is the shortest. (`at_the_end` has its turn later.)

How many states do you expect for Ulf's design? And will the checker find anything?

```console {os=all}
$ python3 first_try.py
receipt without a number: 17 states, a bad one:
  1. train writes text 1
  2. train sends text 1
  3. train writes text 2
  4. workshop receives text 1
  5. train receives a receipt
```

There it is, in a fiftieth of a second. Kaja corrects the note while the first text is still on its way. The receipt arrives, and the train takes it for the new text. The outbox is empty, and text 2 was never sent.

![Above, the usual order: text 1 on its way, workshop has it, confirmed, then text 2. Below, another order: text 2 is written before the receipt for text 1 arrives, and the outbox is emptied although text 2 was never sent.](../images/orders.svg)
*Figure: A test walks along one row of arrows. The checker takes every arrow that there is.*

Such a list is called a **counterexample**. It is what makes this method so pleasant. The checker does not say "somewhere there is a mistake". It tells a story of five sentences that you can read aloud to Ulf.

In the test by chance, Kaja had to press the key within the short time between sending and receipt. That happened once in some thousand runs. In the checker there is no "rare". There is only possible and impossible.

### One repair, and another mistake

The repair seems clear: the receipt says for which text it is, and the train ignores all others. In `numbered.py`, `("receipt", number)` takes the place of the receipt without a number, and `elif number == written` stands before the emptying. Would you ship this version?

```console {os=all}
$ python3 numbered.py
receipt with a number: 19 states, a bad one:
  1. train writes text 1
  2. train sends text 1
  3. train writes text 2
  4. train sends text 2
  5. workshop receives text 2
  6. workshop receives text 1
  7. train receives receipt 2
and never an older text: 17 states, nothing bad
```

The second mistake was there all the time, behind the first. Text 1 was late in a tunnel and arrives after text 2, and the workshop replaces the new text with the old one. The second repair is a `max`: the workshop never goes back to an older number.

```python {file=numbered.py}
        if kind == "note":
            newest = max(workshop, number) if keep_newer else number
            yield f"workshop receives text {number}", (
                written, outbox, newest, line | {("receipt", number)})
        elif number == written:
            yield f"train receives receipt {number}", (written, False, workshop, line)
```

Now 17 states, and nothing bad in any of them. This is a different sentence from "a thousand runs were green". For this model, there *is* no order that loses a text.

By the way, `aimee-sync` from chapter @distributed-systems never had these two mistakes. Every change there carries its device and its time, and `Receive` answers `Known` to anything older. What Ulf found wordy were the two repairs.

> **Remember:** After a repair, let the checker run again. The first mistake often hides the second, and a design that has been repaired twice deserves a third look.

## Nothing bad, and something good in the end

There is a cheap way to lose no notes. The train never sends any. The outbox stays full, and `nothing_lost` is true forever. It is the lazy program from chapter @reasoning, in a new coat.

So one kind of sentence is not enough. In 1977, Leslie Lamport separated two kinds and gave them their names. A **safety property** states "that something will not happen", a **liveness property** states "that something must happen" [1]:

| | Safety | Liveness |
|---|---|---|
| says | nothing bad ever happens | something good happens in the end |
| Aimee | an empty outbox means: delivered | each text arrives at last |
| a door with a lock | never two at once inside | whoever waits gets in |
| is broken by | a way to a bad state | a way that goes on forever without the good |
| cheapest way to keep it | do nothing | do anything |

Each is easy alone. Only both together make a promise. For our small model, "in the end" is simple: a state from which no step leads to a new one. That is what `at_the_end` in the checker is for. `lazy.py` tries a train that never sends, and then the real one:

```console {os=all}
$ python3 lazy.py
lazy, nothing lost: 3 states, nothing bad
lazy, delivered in the end: 3 states, a bad one:
  1. train writes text 1
  2. train writes text 2
not lazy, delivered in the end: 17 states, nothing bad
```

The checker makes an assumption here that you should say aloud: whatever remains possible will happen at some point. On a line that swallows every message forever, no design in the world delivers a note. We will have to say this more exactly in a moment.

## TLA+: a language for designs

Our checker is good enough to learn with, and for small designs of your own. Two things are missing: a clear way to talk about "in the end", and a language made for models. **TLA+** has both. It comes from Lamport. Yuan Yu wrote TLC for it, a checker like ours, only grown up, "despite my warning him that it would be impossible", as Lamport remembers. They described it in 1999 [2]. The language is mathematics more than programming: sets, "and", "or", "there is", "for all".

Its tools are a single file, `tla2tools.jar`, from the page of releases at <https://github.com/tlaplus/tlaplus/releases>. Put it into the folder `model-checking`. They need Java 11 or newer [3]. There is an extension for Visual Studio Code as well. We stay at the command line:

```console {os=all}
$ java -version
openjdk version "25.0.5.1" 2026-11-17
```

### The exchange once more

Here is Ulf's repaired design. The file is `Exchange.tla`, and it begins with the names:

```tla {file=Exchange.tla}
CONSTANT Texts                          \* how many texts the train writes

VARIABLES written, outbox, workshop, notes, receipts
vars == <<written, outbox, workshop, notes, receipts>>

Init == /\ written = 0
        /\ outbox = FALSE
        /\ workshop = 0
        /\ notes = {}
        /\ receipts = {}
```

`==` means "is defined as", and `/\` means "and". With a little imagination, it is a pointed A. `\/` is "or". So `Init` is one sentence, and it is true for exactly one state: the start. `\*` begins a comment, and `<<…>>` is a tuple. The line became two sets, one for notes and one for receipts.

A step is a sentence as well, about two moments. `written` is the value before the step, and `written'`, with a mark, the value after it:

```tla {file=Exchange.tla}
Write == /\ written < Texts
         /\ written' = written + 1
         /\ outbox' = TRUE
         /\ UNCHANGED <<workshop, notes, receipts>>

Send == /\ outbox
        /\ notes' = notes \union {written}
        /\ UNCHANGED <<written, outbox, workshop, receipts>>
```

Compare `Write` with the first `yield` in `steps`. The line without a mark is the `if`: when can this happen? The lines with a mark say what is new, and `UNCHANGED` says what stays. You must say it, because mathematics does not assume that things you do not mention stay the same. If you forget it, the checker complains.

```tla {file=Exchange.tla}
Receive(n) ==
        /\ n \in notes
        /\ workshop' = IF n > workshop THEN n ELSE workshop
        /\ receipts' = receipts \union {n}
        /\ UNCHANGED <<written, outbox, notes>>

Confirm(r) ==
        /\ r \in receipts
        /\ r = written
        /\ outbox' = FALSE
        /\ UNCHANGED <<written, workshop, notes, receipts>>
```

Both repairs are here: `IF n > workshop` and `r = written`. A step `Lose` is new. It takes a message out of its set, so that a loss can be seen in the counterexample. At the end, everything is joined. A step of the system is one of these steps, for some number:

```tla {file=Exchange.tla}
Numbers == 1..Texts
Next == Write \/ Send \/ Lose \/ \E n \in Numbers : Receive(n) \/ Confirm(n)

\* Nothing bad happens: an empty outbox means that the workshop has the newest text.
NothingLost == outbox \/ workshop = written
```

`\E n \in Numbers` is read as "there is an n among the numbers for which". A small second file, `Exchange.cfg`, tells the checker what to do: how many texts, and which sentence must always be true. Then let it run:

```console {os=all}
$ java -jar tla2tools.jar Exchange
...
Model checking completed. No error has been found.
...
204 states generated, 55 distinct states found, 0 states left on queue.
```

There are 55 states and not 17, because messages can now disappear as well. "0 states left on queue" is the important part: it has seen everything.

A checker that never finds anything proves little. So break the model. Replace `r = written` by `TRUE`, which is Ulf's first design, and run it again:

```console {os=all}
$ java -jar tla2tools.jar Exchange
...
Error: Invariant NothingLost is violated.
Error: The behavior up to this point is:
...
State 6: <Confirm(1) line 31, col 9 to line 34, col 59 of module Exchange>
/\ outbox = FALSE
/\ notes = {1}
/\ workshop = 1
/\ receipts = {1}
/\ written = 2
```

It is the same story in the same five steps, and before each one stands the complete state. Put `r = written` back.

### Say what the network owes you

Now the good end. In TLA+, `[]` means "always" and `<>` means "at some point". Together, `<>[]` says: from some moment on, it stays that way.

```tla {file=Exchange.tla}
\* Something good happens in the end: from some moment on, all is delivered.
Delivered == <>[](workshop = written /\ ~outbox)

Spec == Init /\ [][Next]_vars
Fair == /\ Spec
        /\ WF_vars(Send)
        /\ \A n \in Numbers : SF_vars(Receive(n)) /\ SF_vars(Confirm(n))
```

`Spec` says what *can* happen: begin with `Init`, and then take steps of `Next`. It does not say that anything ever happens. For all it knows, the train may stand in the tunnel until the end of time. `Fair` adds what we expect of the world. This is called **fairness**, and there are two strengths:

- `WF`, weak fairness: if a step remains possible without a break, it happens at some point. This is enough for sending, which depends on the train alone.
- `SF`, strong fairness: if a step becomes possible again and again, it happens at some point, even if it was impossible in between. The messages need this one.

Why? Turn every `SF` into `WF`, and ask for `Delivered`:

```console {os=all}
$ java -jar tla2tools.jar -config Delivered.cfg Exchange
...
Error: Temporal property Delivered was violated.
...
State 8: <Send line 20, col 9 to line 22, col 60 of module Exchange>
...
Back to state 5: <Receive(2) line 25, col 9 to line 28, col 47 of module Exchange>
```

This counterexample has no end, it goes in a circle: send, lose, send, lose, forever. (The order in the circle varies from run to run.) No message is on the line without a break, so weak fairness demands nothing. Strong fairness says what we silently assumed: *whoever tries again and again gets through at some point.* With `SF`, the same command finds no error.

That is worth more than it looks. You now know exactly what the design needs of the network. If a line loses *some* messages, all is well. If a firewall blocks *every* receipt, the train will send until its battery is empty, and that is a case for a limit and a message to Kaja.

## A lock: the cook, the waiter, and one door

The same method works inside a single computer. In chapter @concurrency, two workers shared a list. Here they share a storeroom with room for one. Each looks whether it is free, and then goes in:

```tla {file=Lock.tla}
Look(w) == /\ at[w] = "outside"
           /\ busy = FALSE
           /\ at' = [at EXCEPT ![w] = "saw it free"]
           /\ UNCHANGED busy

Enter(w) == /\ at[w] = "saw it free"
            /\ busy' = TRUE
            /\ at' = [at EXCEPT ![w] = "inside"]
```

`at` is a table with one entry for the cook and one for the waiter. `[at EXCEPT ![w] = "inside"]` is the same table with one entry changed. `OnlyOne` demands that never both are inside.

```console {os=all}
$ java -jar tla2tools.jar Lock
...
Error: Invariant OnlyOne is violated.
...
State 3: <Look("waiter") line 9, col 12 to line 12, col 28 of module Lock>
/\ at = [cook |-> "saw it free", waiter |-> "saw it free"]
/\ busy = FALSE
```

You know this picture: check, then act, and in between comes somebody else. What counts is how the steps are cut. Had we written looking and entering as *one* step, the model would be free of errors, and it would describe a door that does not exist. A real lock is a device that makes exactly this one step out of two. A database can do it too. In the chapter ["Web Applications and OWASP"](https://github.com/rbe/security-book/blob/main/chapters/owasp/content/owasp.md) of the Security Book, two clicks redeem the same voucher, until a single `UPDATE` both looks whether it is unused and marks it as used.

> **Remember:** A step in the model must be something that nobody can interrupt in reality. If you cut the steps too coarse, the checker finds nothing, and the mistake stays in the program.

In 1981, Gary Peterson published a way to do it for two workers without any device, with three variables: raise your flag, let the other one go first, and then wait until the other's flag is down or it is your turn. `Peterson.tla` describes it in four steps. It has 20 states, and TLC confirms both kinds of sentences, that never two are inside and that whoever waits gets in. Part C of the exercise takes it apart. Do not build it into a program, though. Many processors keep what they write in a buffer for a moment, for speed. Then each worker can read the other's old flag, and both go in [4]. This belongs to the picture again: the model has a memory that everybody sees at once.

## The price: when the states explode

So why not check the whole program like this? Look at how the number of states grows:

```console {os=all}
$ python3 growth.py
1 texts:      5 states, with two trains       25
2 texts:     17 states, with two trains      289
3 texts:     53 states, with two trains     2809
4 texts:    161 states
5 texts:    485 states
6 texts:   1457 states
```

One more text means three times as many states. A second train does not double the number, it *squares* it, because each state of the one can meet each state of the other. With six texts and two trains, it would be over two million. The inventors of the method call this the **state explosion** and "the major problem in model checking" [5].

They were Edmund Clarke and Allen Emerson in the United States and, independently of them, Jean-Pierre Queille and Joseph Sifakis in France, in 1981 and 1982. Clarke, Emerson and Sifakis received the Turing Award for 2007. Large parts of their work are about not visiting every state one by one. With such methods, they write, circuits with more than 10^120^ states can be checked [5]. Listed one by one, no computer in the world would have room for them.

For us, a simpler way out is enough: stay small. Two texts, two devices, one note. Daniel Jackson, who built another such tool, calls the hope behind this the *small scope hypothesis*: many bugs have small counterexamples [6]. It is a rule from experience, and no proof. Both of Ulf's mistakes needed two texts, and with one text the checker finds neither. So go up one more until you lose patience, and note in the file how far you got.

## What Amazon found, and what a model does not say

Is this used? In 2015, engineers at Amazon Web Services described their experience. They had used TLA+ on ten large systems. In DynamoDB, a database on which many companies depend, the checker found a mistake that could lose data. The shortest way to it had 35 steps. It had passed reviews, tests, and the thinking of people who were very good at this. "Human intuition is poor at estimating the true probability" of such rare events, was one of their conclusions, and newcomers needed two to three weeks before it paid off [7].

The same report asks how they know that the program does what the checked design says. The answer: "we do not know" [7]. This is the limit of the method, and three things help:

- **Make a test from every counterexample.** Its five lines are the plan of a test for the real program: write, send, write, receive, confirm. This is how a mistake from the model gets into `make test`.
- **Use the same words.** If the step is called `Confirm` in the model, call the function that way, and put a line with the name of the model beside it.
- **Keep the tests by chance.** They run the real program, with real files. Chapter @distributed-systems has 3,000 runs of them, and they found what no model had asked for.

### With an AI

An AI writes TLA+ quite usefully, and here you have something that you lack elsewhere: a judge that does not tire. A good order is this. *You* write the two sentences, what must never happen and what must happen in the end. The AI writes the steps. TLC judges. Then ask for three small mistakes built into the model on purpose, one at a time. If the checker does not find them, the model or the sentence is worthless.

And read the steps yourself. An AI likes to write a step that is too coarse, or a network that never loses anything. The checker then proves that the world is fine, in a world where nothing goes wrong.

## Exercise: repair the exchange until nothing is found

### Part A: a second look (20 minutes)

In `exchange.py`, set `TEXTS = 1` and run `first_try.py`. Predict the result. Then set it to 3. Does the counterexample get longer?

### Part B: the power fails (45 minutes)

The workshop keeps a note in memory first and writes it to its disk a little later. When the power fails, only what is on the disk remains. Extend `steps` in a copy of `numbered.py`: the state gets one more place, `disk`, and there are two more steps, "workshop saves" and "the power fails". What does the checker say? Repair the design. You may not forbid the power failure.

### Part C: take something away from Peterson (20 minutes)

In `Peterson.tla`, delete `\/ turn = w` and run it. Then put it back and exchange the order: first give way, then raise the flag. Which kind of sentence is broken each time, safety or liveness?

### Part D: a design of your own (60 minutes)

Take something from your life or your program with two parties and a line between them: an order and its confirmation, a login with a code by mail, a shared shopping list. Write down the state in at most five values, then the steps, and then the two sentences. Let `checker.py` run it.

<details>
<summary>Hints for the solution</summary>

**Part A.** With one text, there is nothing to confuse, and the checker finds nothing. With three, it is still the same five steps, because it always shows the shortest way.

**Part B.** With the receipt sent on arrival, five steps are enough: write, send, receive, receipt, power failure. The repair: the receipt goes out only after saving, and only for what is on the disk. This is the rule that databases follow, too (chapter @databases). A solution is in `power.py`.

**Part C.** Without the turn, both can wait for each other's flag. TLC reports "Deadlock reached": a deadlock as in chapter @concurrency. With the order exchanged, both can get in, and `OnlyOne` is broken. For this, change what `Raise` and `GiveWay` expect and leave behind in `at`.

**Part D.** If the number of states does not stop growing, something in your state counts without a limit. Limit it, as `TEXTS` does.

</details>

### How to check your solution

- For each sentence, you have seen the checker find a mistake at least once, because you built one in. This is the counter-check.
- Your sentence about the good end is broken by a design that does nothing.
- In part B, the checker finds nothing, *and* the step "the power fails" is still possible in every state.
- You can tell somebody the shortest counterexample without looking at the code.

## Summary

- A test tries one order of events. A model checker tries all of them, for a small picture of the system.
- A model consists of a state and of steps. The network can be a set of messages from which anything may arrive, at any time, or never.
- A counterexample is the shortest way to the mistake. Make a test from it.
- Safety says that nothing bad happens, liveness that something good happens in the end. A design that does nothing keeps every safety property.
- "In the end" needs an assumption about the world. Fairness writes it down.
- The number of states explodes. Stay small, and go up one step to be surer.
- The model is not the program. Whether both agree, tests and people must find out.

Ulf put both repairs in, looked at the result for a while, and compared it with `aimee-sync`. "Now it is just as wordy as before." It is, and now both know what each word is for.

### Review questions

1. Why does a test by chance find Ulf's mistake so rarely, and the checker at once?
2. How can a set that nothing is ever taken from describe lost messages?
3. "Every order is delivered at some point." "No order is delivered twice." Which one is safety, which one liveness?
4. The checker finds nothing. Name three reasons, only one of which is pleasant.
5. Why is weak fairness not enough for a line that loses messages?
6. What do you do with a counterexample after the repair?

<details>
<summary>Answers</summary>

1. By chance, Kaja's correction must fall into the short time before the receipt. The checker does not know "rare" and follows this order like every other.
2. A message in the set can arrive, but it does not have to. If it never does, it is lost, and for all others nothing changes.
3. The first is liveness, the second safety. A counterexample for the second is a state with two deliveries. For the first, it is a way without end.
4. The design is right for this size. Or the sentence is too weak. Or the model leaves out what goes wrong, with steps that are too coarse or a network that is too good. (Or the size is too small, that makes four.)
5. It demands only what remains possible without a break. If each message disappears before it arrives, receiving is possible again and again, but never without a break.
6. Make a test for the real program from it, so that the mistake cannot come back there.

</details>

### New terms

model checking, model of a design, counterexample, safety property, liveness property, TLA+, fairness, state explosion, outbox. Short explanations are in the glossary (chapter @glossary).

### What comes next

A checker finds faults in a design. In the finished program, others wait. The fault behind the 1,500 good runs of `aimee-sync` did not find itself: we had a red test, a number that repeats it, and three folders that did not match. From there to the cause was a search, and one can search by guessing or by plan. Chapter @debugging takes the second way.

## Sources {-}

1. Leslie Lamport: "Proving the Correctness of Multiprocess Programs", IEEE Transactions on Software Engineering, March 1977, <https://www.microsoft.com/en-us/research/publication/proving-correctness-multiprocess-programs/>
2. Yuan Yu, Panagiotis Manolios, Leslie Lamport: "Model Checking TLA+ Specifications", CHARME '99, with a comment by Lamport, <https://www.microsoft.com/en-us/research/publication/model-checking-tla-specifications/>
3. The TLA+ tools, <https://github.com/tlaplus/tlaplus>
4. Sun Microsystems: "Multithreaded Programming Guide", on Peterson's algorithm and store buffers, <https://docs.oracle.com/cd/E19455-01/806-5257/guide-16/index.html>
5. Edmund M. Clarke, E. Allen Emerson, Joseph Sifakis: "Model Checking: Algorithmic Verification and Debugging", Communications of the ACM, November 2009, <https://www.inf.ed.ac.uk/teaching/courses/coc/p74-clarke.pdf>
6. Daniel Jackson: "Analyzable Models for Software Design", talk at the University of York, 4 February 2004, <https://people.csail.mit.edu/dnj/talks/york04/york-04.ppt.pdf>
7. Chris Newcombe and others: "How Amazon Web Services Uses Formal Methods", Communications of the ACM, April 2015; excerpts, <https://lamport.azurewebsites.net/tla/amazon-excerpt.html>

Kaja, Ulf, their outbox, the cook and the waiter are invented.
