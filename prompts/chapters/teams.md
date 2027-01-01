# Writing software in a team: stable and maintainable programs

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can organize work on a program so that several people change it without breaking it for each other, and say what makes a program stable and what keeps it maintainable.
- **Prerequisites:** chapters @versions, @clean-code and @other-peoples-code. You need Python 3.13 or newer with pytest, and Git. Rust is needed only to try one example.
- **Why it matters:** Alone: you work with somebody who will have forgotten everything in half a year. With AI: it starts every task without having been there, and it writes faster than anybody can understand.
- **Languages:** Python leads. Rust and Go only for the mark "deprecated".
- **Aimee:** unchanged. The chapter uses `rounds`, a small program with a history by four people.
- **People:** Fred Brooks (more people make a late project later), Meir Lehman (laws of software evolution); also Tom DeMarco and Tim Lister, Kent Beck and Ron Jeffries (user stories), Ken Schwaber and Jeff Sutherland (Scrum), David J. Anderson (Kanban).
- **Security Book:** `own-scripts`: a script of the predecessor that nobody has read; in "The bus factor".
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. The history of `rounds` is made by a script. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Levin has moved away, and nobody knows why the pause is seven seconds. Adaeze changes it, all tests are green, and no driver gets a message. The summary returns to it.

## Outline and content
- Do not change! When one person knows
  The scene, and what the seven seconds were for.
- Stable and maintainable: what the words mean
  A table of the two words. Lehman's first two laws. Neither lasts by itself, and each needs the other.
- The bus factor: who knows what?
  `history.py` makes the repository `rounds`, `knows.py` asks it. The numbers of the study, and what the list cannot say. Four ways to raise the number.
- Agreements: decide once, then let a machine check
  One page in the repository, the definition of done. `agreed.py` checks the prefix `maybe_` of the chapters @files-and-errors and @types with the syntax tree. Its gaps.
  - Which wish comes first?
    Issues, a user story of the kitchen, a board. Scrum and Kanban in a table: where from, how, what each solves and costs. The limit of two is reached by the branches `meters` and `minutes`, which collide in the next section.
- Small changes, merged often
  Two green branches, one red merge: kilometers and meters. Test the result of the merge, merge often, cut the work.
- Change what others use
  Hyrum's law. Parallel change inside a program, with `deprecated` in Python and Rust and the convention in Go.
- Code review in a team
  What reviews achieve according to a study at Microsoft. Advice for author and reader. A table of hard and better remarks.
- Ownership, pairs and new people
  - Whose code is this? Code ownership
    Strong, weak, collective.
  - Two people, one keyboard: pair programming
    Driver and navigator, and when it is worth it.
  - Quiet, and a door that closes
    DeMarco and Lister: hours without questions.
  - The first day of somebody new: onboarding
    Brooks's law, the figure, onboarding as a test of maintainability.
- What makes a program stable
  A table of threats and protections that points to the chapters. Fail loudly, stay boring.
- What keeps a program maintainable
  Six questions with a number as an answer. Four habits.
- An AI in the team
  An amplifier. What is not written down it does not know. Whoever merges must be able to explain.
- Exercise: hand it over

## Figures
- `semantic-conflict.svg`: two branches with green tests and the red merge. Caption: "Each branch was tested against the main of the past. Only the last test, after the merge, has seen both changes."
- `ways.svg`: 3, 5 and 10 people with all their connections. Caption: "Each line is a pair of people who may misunderstand each other. For n people there are n times (n - 1) divided by 2."

## Exercise
- Part A: raise the number (20 minutes)
- Part B: keep the agreement (15 minutes)
- Part C: the change without a bad day (30 minutes)
- Part D: somebody else tries (30 minutes)

## Take care
- Ralf asked for this chapter on 29 December 2026: how to write software in teams, and how to write stable and maintainable programs.
- The chapter collects what others explain. It points to them and does not explain it again.
- `knows.py` counts commits. It must never look like a way to compare people.
- The board fits the history in `history.py`: 13 and 14 are the open branches. Change both together.
- Scrum and Kanban stand side by side with their price. Neither is recommended for everybody.
- The names, dates and e-mail addresses in `history.py` are fixed, so that every reader gets the same history.
- `warnings.deprecated` needs Python 3.13.
- The numbers of the survey by DORA show that things occur together, and no cause.

## New terms
maintainability (Wartbarkeit), stability (Stabilität), bus factor (Bus-Faktor), user story, Scrum, Kanban, semantic conflict (Semantischer Konflikt), deprecation (Abkündigung), code ownership (Code-Eigentum), pair programming (Paarprogrammierung), onboarding (Einarbeitung)

## Sources
- Titus Winters, Tom Manshreck, Hyrum Wright (editors): "Software Engineering at Google", O'Reilly 2020, chapter 1, "What Is Software Engineering?", <https://abseil.io/resources/swe-book/html/ch01.html>
- Meir M. Lehman: "Programs, Life Cycles, and Laws of Software Evolution", Proceedings of the IEEE 68, September 1980, pages 1060 to 1076, <https://gwern.net/doc/cs/1980-lehman.pdf>
- Brian Fitzpatrick: "How to Work Well on Teams", chapter 2 of the book in [1], <https://abseil.io/resources/swe-book/html/ch02.html>
- Guilherme Avelino, Leonardo Passos, Andre Hora, Marco Tulio Valente: "A Novel Approach for Estimating Truck Factors", 22 April 2016, <https://arxiv.org/abs/1604.06766>
- Martin Fowler: "UserStory", 22 April 2013, <https://www.martinfowler.com/bliki/UserStory.html>
- Ron Jeffries: "Essential XP: Card, Conversation, Confirmation", 30 August 2001, <https://ronjeffries.com/xprog/articles/expcardconversationconfirmation>
- Ken Schwaber, Jeff Sutherland: "The Scrum Guide", November 2020, <https://scrumguides.org/scrum-guide>
- Toyota UK Magazine: "Kanban - Toyota Production System guide", <https://mag.toyota.co.uk/kanban-toyota-production-system/>
- David J. Anderson: "A Brief History of Kanban for Knowledge Work", 21 July 2014, <https://djaa.com/?p=9477>
- Martin Fowler: "Semantic Conflict", 4 August 2011, <https://martinfowler.com/bliki/SemanticConflict.html>
- DORA: "Trunk-based development", <https://dora.dev/capabilities/trunk-based-development/>
- "Hyrum's Law", <https://www.hyrumslaw.com/>
- Danilo Sato: "Parallel Change", 13 May 2014, <https://martinfowler.com/bliki/ParallelChange.html>
- Python documentation, "warnings: Warning control", <https://docs.python.org/3/library/warnings.html>
- Go Wiki, "Deprecated", <https://go.dev/wiki/Deprecated>
- Alberto Bacchelli, Christian Bird: "Expectations, Outcomes, and Challenges of Modern Code Review", ICSE 2013, <https://2013.icse-conferences.org/content/expectations-outcomes-and-challenges-modern-code-review.html>
- Google Engineering Practices, "Speed of Code Reviews", <https://google.github.io/eng-practices/review/reviewer/speed.html>
- Google Engineering Practices, "The Standard of Code Review", <https://google.github.io/eng-practices/review/reviewer/standard.html>
- Martin Fowler: "Code Ownership", 12 May 2006, <https://martinfowler.com/bliki/CodeOwnership.html>
- Birgitta Böckeler, Nina Siessegger: "On Pair Programming", 15 January 2020, <https://martinfowler.com/articles/on-pair-programming.html>
- Tom DeMarco, Tim Lister: "Peopleware: Productive Projects and Teams", first edition 1987, preface and contents of the third edition of 2013, <https://ptgmedia.pearsoncmg.com/images/9780321934116/samplepages/0321934113.pdf>
- Frederick P. Brooks: "The Mythical Man-Month: Essays on Software Engineering", Addison-Wesley 1975, chapter 2, <https://courses.cs.duke.edu/compsci408/fall16/readings/mythical_man_month.pdf>
- Dan McKinley: "Choose Boring Technology", 30 March 2015, <https://mcfunley.com/choose-boring-technology>
- DORA: "State of AI-assisted Software Development", 2025, <https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf>
