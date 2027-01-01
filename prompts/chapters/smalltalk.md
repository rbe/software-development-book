# Guest: Smalltalk, the living system

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can develop a small program test-first in Pharo and explain how an image differs from source files.
- **Prerequisites:** chapters @styles, @first-tests, @versions and @source-to-machine, and the folder `collection` with the invented notes. You install Pharo at the start. Python is needed for one comparison.
- **Why it matters:** Alone: seeing at once what a change does is the fastest feedback you can have. With AI: a test written first is the clearest request.
- **Languages:** Smalltalk leads, in Pharo. Python, Go and Rust are the counter-image with files; Python also shows late binding and reflection.
- **Aimee:** unchanged. A prototype in its own package shows the notes related to a note. The idea returns in chapter @semantic-search.
- **Security Book:** `lab`: virtual machines for whole computers, unlike the one of a language. In the section on the virtual machine.
- **Box "Tested with":** all programs, commands and outputs on Ubuntu 26.04 LTS with Pharo 14.0 and Python 3.14.4, the windows on a virtual screen (Xvfb). On 1 January 2027, the tests also passed on macOS and Windows, without the windows.

## Opening scene
A pumpkin contest at a village fair. A small Python program dies at pumpkin 42, because somebody types "over 150", and 41 weights are gone. In the debugging section the same thing happens in Pharo, and nothing is lost. The summary returns to the fair.

## Outline and content
- A program that never stops
  The scene, Kay, Ingalls and Goldberg, install Pharo.
  - Install Pharo
- Everything is an object, everything is a message
  Three forms of messages, `ifTrue:ifFalse:` as a message, late binding with `7 applaud`, the first class `Contest`, reflection.
  - Ask for something that does not exist
  - Your first class
- The virtual machine
  The term comes from @source-to-machine. Bytecode of a method of one's own, the machine as a border drawn on purpose, the same image for all processors, a machine written in Smalltalk. The other meaning of the word.
- The image: a living world instead of source files
  A number that survives the end of the program, with the counter-check without saving. The figure. `.sources` and `.changes`.
- Debugging: change the program while it runs
  A loop that writes on while its method is changed; the demonstration of 1979; pumpkin forty-two. The warning about servers.
  - Pumpkin forty-two
- Test-driven development in small steps
  Beck, SUnit, JUnit, five steps. Related notes in three steps, each red first. An honest failure on the collection. The objection of Hansson.
  - The task: related notes
  - Step 1: a missing method is no accident
  - Step 2: the order
  - Step 3: "the" is no relationship
  - What TDD costs, and where it ends
- Image and Git
  Tonel and Iceberg. What does not come along. Images are for throwing away.
- Pharo, Squeak, Cuis
- What stayed behind when files won
- Exercise: loners
  See below.

## Figures
- `image-and-files.svg`: the way through files above, the image below. Caption: "With files, a program is a text that comes to life for a moment. In the image, it is alive, and the text is something you can export."
- `debugger.png`: screenshot, pumpkin 42 in the debugger.
- `missing-method.png`: screenshot, the debugger offers to create a method.

The screenshots were taken from Pharo 14 with `PharoLightTheme beCurrent` on a virtual screen of 1280 by 860 points and cut to the window.

## Exercise
- Part A: a red test for notes without relatives (10 minutes)
- Part B: save and quit with the debugger open, predict what comes back (10 minutes)
- Part C: create the method in the debugger that came back (10 minutes)
- Part D: should a number make two notes relatives? Without a solution, but with a line on how to know that it is right (20 minutes)

## Take care
- `/image/stable` on files.pharo.org still holds Pharo 13. Pharo 14 is in `/get-files/140`.
- A file for `CodeImporter` needs a heading for every method in Pharo 14.
- Loading a package over changed methods with `TonelReader` waits for an answer and hangs without a window. `test.py` takes a fresh image instead.
- After a method was created in the debugger, the test still counts as red. A second click makes it green.
- Pharo compiles `ifTrue:ifFalse:` without sending a message.
- The year in which Beck wrote SUnit is not in the paper, so the text gives none.

## New terms
message (Nachricht), late binding (Späte Bindung), reflection (Reflexion), Smalltalk image (Smalltalk-Image), live programming (Live-Programmierung), test-driven development (Testgetriebene Entwicklung)

## Sources
- Alan C. Kay: "The Early History of Smalltalk", 1993, <https://worrydream.com/EarlyHistoryOfSmalltalk/>
- Pharo, "Pharo 14 released", 26 October 2026, <https://pharo.org/news/2026-10-26-Pharo14Release.html>
- Pharo Launcher documentation, "Installation", <https://pharo-project.github.io/pharo-launcher/installation>
- Pharo VM, README and wiki pages "Slang" and "Glossary", <https://github.com/pharo-project/pharo-vm>
- Daniel H. H. Ingalls: "Design Principles Behind Smalltalk", BYTE, August 1981, <https://www.cs.virginia.edu/~evans/cs655/readings/smalltalk.html>
- Dan Ingalls, Ted Kaehler, John Maloney, Scott Wallace, Alan Kay: "Back to the Future: The Story of Squeak, A Practical Smalltalk Written in Itself", <https://ftp.squeak.org/docs/OOPSLA.Squeak.html>
- "Pharo by Example 9", preface, chapters "Getting Started with Pharo" and "Publishing and packaging your first Pharo project", <https://github.com/SquareBracketAssociates/PharoByExample9>
- Kent Beck: "Simple Smalltalk Testing: With Patterns", <https://swing.fit.cvut.cz/projects/stx/doc/online/english/tools/misc/testfram.htm>
- Martin Fowler: "Xunit", <https://martinfowler.com/bliki/Xunit.html>
- Python documentation, "unittest: Unit testing framework", <https://docs.python.org/3/library/unittest.html>
- The Pragmatic Engineer, "How Kent Beck shapes the software engineering industry", interview, <https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software>
- Kent Beck: "Canon TDD", 11 December 2023, <https://newsletter.kentbeck.com/p/canon-tdd>
- Martin Fowler: "Is TDD Dead?", conversations with Kent Beck and David Heinemeier Hansson, May and June 2014, <https://www.martinfowler.com/articles/is-tdd-dead>
- Tonel, README, <https://github.com/pharo-vcs/tonel>
- The Weekly Squeak, "Squeak 6.1 released", 16 August 2026, <https://news.squeak.org/2026/08/16/squeak-6-1-released/>
- "A short history of Cuis", <https://mmontone.github.io/Cuis-Website/CuisHistory>
- Cuis Smalltalk, README of version 7.11, <https://github.com/Cuis-Smalltalk/Cuis-Smalltalk-Dev>
