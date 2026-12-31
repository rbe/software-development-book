# From the idea to the first version

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can cut an idea down to a first version that is finished in days and answers a question.
- **Prerequisites:** chapter @design, and your folder `aimee` with the folder `collection`. An AI assistant of your choice is useful. Without one, you work with the answers printed here.
- **Why it matters:** Alone: your own time is the scarcest thing you have. With AI: building is fast now, so it matters all the more what you build.
- **Languages:** none. Choosing the language is part of "Build or take". No `code/`.
- **Aimee:** its code stays the same. The step from searching to answering is planned on one sheet: five evenings, three iterations (find, answer, pass on), which are the chapters @semantic-search, @answers-with-sources and @ai-agents.
- **People:** Barry Boehm, The seventeen authors of the Agile Manifesto.
- **Security Book:** `data-protection`: seven principles, collect only what the purpose needs, in "What you leave out on purpose".
- **Box "Tested with":** the searches on Ubuntu 26.04 LTS, Python 3.14.4, Go 1.26.8, state of @coding-with-ai; Qwen3 4B Instruct 2507 with llama.cpp 8681. Not tried: rented AI, macOS, Windows, AnythingLLM.

## Opening scene
Selma's app for four families that drive to swimming practice. It gets a login, a map and a logo, and never says who drives on Tuesday. The summary and the exercise return to it.

## Outline and content
- The idea that never got finished: why small wins
  The scene, and why speed with an AI makes the choice harder.
- For whom, and what for? Requirements
  Person, situation, result. The twenty questions typed as they stand find nothing, 0 of 20. Wish against requirement.
- The first useful version: a thin slice through everything
  The figure, MVP with the limit that Ries names.
  - A prototype for the riskiest question
    All notes and a question pasted into a small local model: 18 of 20, one invented file name, 54 seconds; with five notes "I don't know".
  - Iterations: which slice comes next?
- What you leave out on purpose
  Appetite, the sheet, "Not now" with a condition for the return.
  - Leave out data too
- Build or take
  A finished program for the whole idea, then part by part, then the language.
- Let the AI argue against you
  The same sheet and model twice: praise, then objections. Each objection is checked.
- How you know it worked
  Metric with today's value, counter-check, two halves measured separately, a date for the decision.
- Exercise: strike out until it fits a weekend
  See below.

## Figures
- `first-cut.svg`: five layers, once with one finished layer, once with a thin slice through all. Caption: "Both sides took the same time. Only on the right can somebody try it and tell you what is wrong."

## Exercise
- Part A: the sheet for an idea of the reader's own (20 minutes)
- Part B: strike out until the doubled hours fit into 16 (20 minutes)
- Part C: an AI as opponent (15 minutes)
- Part D: test the riskiest assumption without programming (30 minutes)

Chapter @one-weekend builds this sheet and compares.
- Last line of the exercise: a note about what surprised the reader, into their own folder of notes. @one-weekend searches them.

## Take care
- The numbers 17, 2 and 1, 0 of 20 and 18 of 20 hold for the collection and the model named. If the collection or `aimee.py` changes, count again.
- The sheet in the text is word for word the one that the model got.
- Semantic search, tokens and vectors are explained later. Here they appear only in plain words.
- The target of 15 of 20 is a choice of this chapter. The later chapters measure against it.
- Look at the README of AnythingLLM again before every release.

## New terms
requirement (Anforderung), minimum viable product (Kleinstes nützliches Produkt), prototype (Prototyp), iteration (Iteration), success metric (Erfolgsmaß)

## Sources
- Ryan Singer: Shape Up, Basecamp, chapter "Set Boundaries", <https://basecamp.com/shapeup/1.2-chapter-03>
- Frederick P. Brooks: "No Silver Bullet: Essence and Accidents of Software Engineering", IEEE Computer 20, April 1987, pages 10 to 19, <https://www.cgl.ucsf.edu/Outreach/pc204/NoSilverBullet>
- Eric Ries: "Minimum Viable Product: a guide", 3 August 2009, <http://www.startuplessonslearned.com/2009/08/minimum-viable-product-guide.html>
- Barry W. Boehm: "A Spiral Model of Software Development and Enhancement", IEEE Computer, May 1988, <https://faculty.washington.edu/hazeline/misc/reserve/boehm_spiralmodel.pdf>
- "Manifesto for Agile Software Development", 2001, <https://agilemanifesto.org/>, with the history by Jim Highsmith, <https://agilemanifesto.org/history.html>
- Regulation (EU) 2016/679 (General Data Protection Regulation), article 5(1)(c), text as adopted, <https://www.legislation.gov.uk/eur/2016/679/article/5/adopted>
- AnythingLLM, README and license, as of 29 December 2026, <https://github.com/Mintplex-Labs/anything-llm>
