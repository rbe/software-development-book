# Declarative and logic programming: say what you want

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can express a task as a description of the result instead of a series of steps, and say what is given up for it.
- **Prerequisites:** chapter @styles. From chapter @algorithms you need the idea that work can grow with the square of the data. This chapter does not touch your folder `aimee`.
- **Why it matters:** Alone: you describe the result and save yourself the way there. With AI: a request is also a description of a result, only without fixed rules for how it is understood.
- **Languages:** SQL and Prolog lead with the same task, related notes. Python does it step by step beside them.
- **Aimee:** unchanged. A side experiment with facts written by hand from the collection: `related.py`, `related.sql`, `related.pl`.
- **Security Book:** `setting-up-pf`: a rule set describes what shall hold, and the order counts there too. One sentence in "Logic and control".
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS with SQLite 3.46.1, SWI-Prolog 9.2.9 and Python 3.14.4. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Hedda sends two helpers to the hardware store: one with directions, one with a slip of paper that describes the screws. The shelves were rearranged. The second helper finds the screws, an hour later. The section on the price and the summary return to it.

## Outline and content
- Not how, but what: the declarative style
  `related.py`: five steps for one sentence. Figure.
- A first query in SQL
  The same seven pairs. What is left out is open: the order, doubles.
- Logic programming: facts and rules in Prolog
  Questions in every direction, one answer per proof, unification.
  - Facts
  - Rules
  - Unification: making two sides equal
- Who finds the way?
  Query plan of SQLite, backtracking in Prolog, Kowalski's "logic" and "control". One sentence with a link on the rule set of pf, without the words that chapter @networking explains.
  - SQLite makes a plan
  - Prolog searches, and turns back
  - Logic and control
- What you give up
  Cost (`slow.sql`), order (`A \= B` first), endless search (`connected.pl`) and `table`, silent `false`, when to prescribe, requests to an AI.
  - You no longer see what it costs
  - The order can matter after all
  - It may never end
  - Silence instead of an error
  - When to prescribe the way after all
  - A request to an AI is a description too
- Exercise: rules about related notes

## Figures
- `what-and-how.svg`: description and steps of the same task side by side. Caption: "The five steps on the right are your work. On the left, a program that others wrote chooses its own, and the dashed box does not say which."
- `search-tree.svg`: how Prolog walks through the choices. Caption: "Prolog walks through the tree from left to right. At a red cross, the condition `A \= B` failed, and Prolog turned back."

## Exercise
- Part A: write three rules (20 minutes)
- Part B: predict, then ask (10 minutes)
- Part C: one more rule, and nothing else changes (10 minutes)
- Part D: let an AI translate (15 minutes)

## Take care
- `\=` belongs behind the conditions that fill its variables.
- `related(A, B) :- related(B, A).` never ends. A second name does it.
- A question about a fact that does not exist at all gives an error, one about an unknown value gives `false`. So the counter-check changes the fact instead of deleting it.
- Joins and indexes are explained in the chapter about databases. Here half a sentence is enough.

## New terms
declarative programming (Deklarative Programmierung), query (Abfrage), logic programming (Logische Programmierung), fact (Fakt), rule (Regel), unification (Unifikation), query planner (Abfrageplaner), backtracking (Rücksetzverfahren)

## Sources
- SQLite, "SQLite Download Page", <https://www.sqlite.org/download.html>
- SQLite documentation, "SELECT", section 4, "The ORDER BY clause", <https://www.sqlite.org/lang_select.html>
- Philipp Körner, Michael Leuschel, João Barbosa and others: "Fifty Years of Prolog and Beyond", 2022, <https://arxiv.org/abs/2201.10816>
- SWI-Prolog, "Download SWI-Prolog stable versions", <https://www.swi-prolog.org/download/stable>
- SWI-Prolog manual, section 2.1, "Getting started quickly", <https://www.swi-prolog.org/man/quickstart.html>
- SQLite documentation, "Query Planning", <https://www.sqlite.org/queryplanner.html>
- SQLite documentation, "EXPLAIN QUERY PLAN", <https://www.sqlite.org/eqp.html>
- Robert Kowalski: "Algorithm = Logic + Control", Communications of the ACM 22(7), 1979, pages 424 to 436, <https://www.doc.ic.ac.uk/~rak/papers/algorithm%20=%20logic%20+%20control.pdf>
- OpenBSD manual pages, `pf.conf(5)`, <https://man.openbsd.org/pf.conf>
- SWI-Prolog manual, section 7, "Tabled execution (SLG resolution)", <https://www.swi-prolog.org/pldoc/man?section=tabling>
