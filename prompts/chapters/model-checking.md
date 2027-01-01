# Model checking: try every order

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can describe a design as states and steps, let a program try every order of events, and read the shortest way to a mistake, in Python and in TLA+.
- **Prerequisites:** chapter @distributed-systems, with its two laptops, and @reasoning, for the word invariant. You need Python. For the second half, you need Java 11 or newer and one file of the TLA+ tools.
- **Why it matters:** Alone: nobody else thinks of the order in which it goes wrong. With AI: the code for a wrong design is there in a minute, and the checker cannot be convinced.
- **Languages:** Python, TLA+.
- **Aimee:** unchanged. The models show a simpler exchange with an outbox.
- **People:** Leslie Lamport, Yuan Yu, Edmund Clarke, Allen Emerson, Joseph Sifakis, Jean-Pierre Queille, Gary Peterson, Daniel Jackson, Chris Newcombe and colleagues.
- **Security Book:** `owasp`: two clicks redeem one voucher, until looking and marking are one step; in "A lock".
- **Box "Tested with":** Python 3.14.4, OpenJDK 25.0.5.1 and `tla2tools.jar` from the page of releases, version of 31 December 2026, on Ubuntu 26.04 LTS. Not tried out: the extension for Visual Studio Code. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Kaja and Ulf from @distributed-systems. Ulf designs an outbox for the exchange. A thousand test runs are green, and three weeks later a sentence is missing. The summary returns to it.

## Outline and content
- A thousand green tests, one lost note
  The design in words. `by_chance.py` needs 2,783 runs.
- States and steps
  `exchange.py`. The line is a set from which nothing is taken.
- Try every order: a checker in thirty lines
  `checker.py`. The counterexample with five steps, the figure.
  - One repair, and another mistake
    `numbered.py`. Both repairs are in `aimee-sync` already.
- Nothing bad, and something good in the end
  Lamport 1977. The lazy train, `lazy.py`.
- TLA+: a language for designs
  Lamport, Yuan Yu. One file and Java.
  - The exchange once more
    `Exchange.tla` in parts, each beside its Python. Broken on purpose.
  - Say what the network owes you
    Weak and strong fairness. A counterexample that goes in a circle.
- A lock: the cook, the waiter, and one door
  `Lock.tla`, how to cut the steps, Peterson's lock.
- The price: when the states explode
  `growth.py`. Clarke, Emerson, Sifakis, Queille. Small scope.
- What Amazon found, and what a model does not say
  35 steps. A test from every counterexample.
  - With an AI
    You write the two sentences, the AI writes the steps, TLC judges.
- Exercise: repair the exchange until nothing is found
  See below.

## Figures
- `orders.svg`: above, the order of a usual test; below, another order in which text 2 is never sent. Caption: "A test walks along one row of arrows. The checker takes every arrow that there is."

## Exercise
- Part A: a second look, with one and three texts (20 minutes)
- Part B: the power fails (45 minutes)
- Part C: take something away from Peterson (20 minutes)
- Part D: a design of your own (60 minutes)

## Take care
- Ralf chose the big version of "Proving programs right" on 30 December 2026.
- Say clearly that the outbox is Ulf's idea and that `aimee-sync` works in another way.
- TLA+ comes after the checker in Python, and every new sign is explained where it appears.
- The circle that TLC prints for `Delivered` with weak fairness varies from run to run. Every version that sends and loses in turn is right.
- A model never proves the program. Say it more than once.
- The program `test.py` tries the models only where Java and `tla2tools.jar` are there (`TLA2TOOLS`).

## New terms
model checking (Model Checking), model of a design (Modell eines Entwurfs), counterexample (Gegenbeispiel), safety property (Sicherheitseigenschaft), liveness property (Lebendigkeitseigenschaft), TLA+ (TLA+), fairness (Fairness), state explosion (Zustandsexplosion), outbox (Postausgang)

## Sources
- Leslie Lamport: "Proving the Correctness of Multiprocess Programs", IEEE Transactions on Software Engineering, March 1977, <https://www.microsoft.com/en-us/research/publication/proving-correctness-multiprocess-programs/>
- Yuan Yu, Panagiotis Manolios, Leslie Lamport: "Model Checking TLA+ Specifications", CHARME '99, with a comment by Lamport, <https://www.microsoft.com/en-us/research/publication/model-checking-tla-specifications/>
- The TLA+ tools, <https://github.com/tlaplus/tlaplus>
- Sun Microsystems: "Multithreaded Programming Guide", on Peterson's algorithm and store buffers, <https://docs.oracle.com/cd/E19455-01/806-5257/guide-16/index.html>
- Edmund M. Clarke, E. Allen Emerson, Joseph Sifakis: "Model Checking: Algorithmic Verification and Debugging", Communications of the ACM, November 2009, <https://www.inf.ed.ac.uk/teaching/courses/coc/p74-clarke.pdf>
- Daniel Jackson: "Analyzable Models for Software Design", talk at the University of York, 4 February 2004, <https://people.csail.mit.edu/dnj/talks/york04/york-04.ppt.pdf>
- Chris Newcombe and others: "How Amazon Web Services Uses Formal Methods", Communications of the ACM, April 2015; excerpts, <https://lamport.azurewebsites.net/tla/amazon-excerpt.html>
