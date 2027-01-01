# Prompt for the whole book

Part A holds what every step needs. Read Part A and the section of your step, not the
rest. A chapter writer reads Part A, step 3, the entry of the chapter in `plan.md` and `CONTENTS.md`, and
its file in `chapters/` if there is one.

| Step | Result |
|---|---|
| 1 | `prompts/plan.md` and `CONTENTS.md` |
| 2 | folders, Makefile, container image, pandoc filter, tools for figures, glossary and translation |
| 3 | for each chapter `prompts/chapters/LABEL.md`, then the chapter itself in English |
| 4 | the German edition, after Ralf has read the English book |
| 5 | chapter @glossary, the glossary |
| 6 | checked examples and sources, no open marks |
| 7 | a book read from start to end in both languages, and a list of larger changes |

State on 31 December 2026: step 2 is done, all chapters exist in English (step 3), and chapter
@glossary has its English self-test (step 5). Quotes and facts were compared with the originals on 29 December (part of
step 6). Section 3 of the plan says what is decided and what is open. Ralf reads the book now, and corrections and
additions go into the English book first. Step 4, the German edition, waits: see "Two editions". Ralf also
decides on the name Aimee before it starts.

# Part A: for every step

## Goal
The book teaches software development in three parts, from beginner to expert. Its author, Ralf, has
programmed for more than 40 years. It starts with sound knowledge: how programming works and how
computers, systems and networks do what a program asks. Then it shows how to turn ideas into running
software fast, with cloud and AI technology. The later parts build on the first, because only
somebody who understands a program can judge what an AI wrote.

Each chapter brings the readers to a goal they can test: they can do something new, and they can
prove that it works.

## Decisions
Section 3 of `plan.md` lists them, those of Ralf first. Do not reopen Ralf's decisions. The others are
proposals and easy to change, and below them stands what is open. Write every new decision by Ralf there, with its date. If one changes, change `plan.md`, `CONTENTS.md` and this file together.
A topic that is added later also goes into the entry of its chapter in `plan.md`, the table of required
items, the prompt of the chapter and, for a new chapter, `README.md` and `aimee.md`.
What a chapter writer needs of them is in the rules below.

## Two editions
The book is written in English. Then it is translated into German. English is the source: a change of
content starts there and reaches the German edition by translation, never the other way round. If a
mistake shows up while translating, correct the English chapter first.

This order holds for the first translation and for every update after it (rule by Ralf for both books, 31 December
2026), because the books are updated regularly: first change the English chapter with its figures and terms, then
carry the change over to the German one. Step 4 says how, under "Updates".

- `content/LABEL.md` is the English chapter, `content/LABEL.de.md` the German one.
- Labels, file names, code and its comments are English in both editions, so that one set of programs
  is tested once. Texts that a program shows to its user are English too.
- **State: no German texts for now** (Ralf, 31 December 2026). The whole book is written in English first, and the
  translation starts after Ralf has read it, with chapter @first-program. Until then `LANGS` in the `Makefile` names
  only `en`, and there are no German files, only the German titles and terms that the translation needs. The other
  documents link to this place and do not repeat it. When the translation starts, change this point, `LANGS`, and
  "The German edition" in `README.md`.
- The build can make a German edition at any time, with `LANGS="en de"`. A chapter without a translation then shows
  the English text with a note.
- A German chapter ends with a hidden line that names the English version it follows. `make status`
  lists the chapters that are missing or behind.

## Chapters
`CONTENTS.md` has the parts, the chapters with label and German title, and the sections of each. `plan.md`
says what each chapter must achieve. If a title or the order changes, change both together; if a section
changes, change `CONTENTS.md`. `make check` compares them with each other and with the chapters.

Part I explains a single program, part II turns it into a service, part III brings AI and the cloud
to it and gets ideas to users quickly.

The label is also the name of the chapter's prompt in `prompts/chapters/` and of its folder: the
text is `chapters/LABEL/content/LABEL.md`.

## Numbers are labels
No file holds the number of a chapter, section or figure. The build counts them.
- `chapters/order.txt` lists the labels of the written chapters in reading order. A line that starts
  with `#` opens a part and has both titles, for example
  `# Part II: From program to service | Teil II: Vom Programm zum Dienst`. To move a chapter, move its
  line and its entries in `CONTENTS.md` and `plan.md`. Afterwards run `make diagrams`, because figures may show chapter numbers; `make check` reminds you.
- "chapter @memory" becomes "chapter N". The label of a chapter is the name of its folder.
- "section @value-and-reference" becomes "section N.M". The label of a section is its English heading
  in lower case with hyphens. If two headings have the same text, or a long one
  is referred to, give it its own label:
  `## The steps {#steps-of-delivery}`.
- "figure @stack-and-heap" becomes the number of the figure `stack-and-heap.svg`.
- In tables with a column "Chapter" or "Section", the label stands alone: `@memory`.
- German chapters use the same labels: "Kapitel @memory", "Abschnitt @value-and-reference",
  "Abbildung @stack-and-heap".
- The build stops at a label that does not exist or fits several places. A chapter can therefore
  refer to a later one only after that one is written.
- Chapter and section numbers in other people's documents stay as they are.

The files in `prompts/`, the plan included, use the same labels.

## Every reference is a link
A rule by Ralf for all books (30 December 2026): whatever refers to something can be followed, in the PDF and
in every other format. Most of it happens by itself, if the text is written like this:

| In the text | Leads to |
|---|---|
| `chapter @memory`, `section @value-and-reference`, `figure @stack-and-heap` | the chapter, the section, the figure |
| `[the next section](#ownership-rusts-answer)`, `[the section on loops](#...)` | a heading of the same chapter, named by its label |
| `[the last chapter](#chapter-memory)` | another chapter, in words of your own |
| `[3]`, `[1, 4]` | the entry in the sources of the chapter |
| part II, part B of the exercise, `**B:**` in front of a check | the part of the book, the part of the exercise |
| a term under "New terms", or in bold in the chapter that explains it | its entry in the glossary, which leads back to the chapter |
| the mark beside a program, and the first mention of a file in each section | the file in the repository `software-development-examples` |
| ``the folder `memory` of the repository`` | the folder of the chapter there |
| `["Title"](https://github.com/rbe/security-book/...)` | the chapter of the Security Book |

- Never write "the next section", "the last chapter", "the section on ..." or "a later chapter" as plain text.
  `@label` is the better choice for another chapter, because it stays right when a chapter moves in between.
- Every mention of a chapter of the Security Book and every document on the web has its address.
- `make check` reports a reference that is only text, and one that leads nowhere.

## Rules for the whole book
**Evidence**
- Wikipedia is no source for a fact, a quote or the idea of a person. Open the original and cite that.
- Take syntax, versions, numbers and legal statements from the original sources named in
  the chapter file. Open each source again and check whether there is a newer version. An
  article about a source is not enough, because it is often older than the source.
- Where you cannot check something, write `[CHECK: what and where]` in the text, because
  a visible gap is better than a confident mistake.
- Do not state in the text that something was run, unless you ran it. The box "Tested with"
  says what ran on which version, what was only taken from a manual, and what was not checked.
- Run every program exactly as it is printed. If a correction changes it, run it again or say that it
  was not run.
- Name the machine and the version next to every measurement, because times differ elsewhere.
- Attribute a statement to an author only if you have the source, because invented quotes
  would damage the book's credibility.

**Ralf's experience**
- Ralf's 40 years are what sets the book apart. Ask Ralf for a story where a chapter needs one.
- Never invent a memory, a project or an opinion for Ralf. Where a story would fit, write
  `[CHECK: story from Ralf about ...]`. Mark invented scenes as invented below the sources.

**Concepts**
- Call every concept by its proper name. The reader who knows the name can look it up, ask an AI for
  it and recognize it in another language.
- Show it first, then name it: a small piece of code with the problem, the name in bold, one sentence
  that says what it is, then where it ends or what it costs.
- Say how Python, Go and Rust each express it, and say so when one of them does not have it.
- The line "Concepts" in `plan.md` names the chapter that explains a concept. An earlier chapter
  that needs it gives half a sentence and does not define it. A later one uses it without explaining
  it again.
- Later chapters point out known concepts where they return, for example the declarative style in
  SQL and in infrastructure as code.
- Every concept in that line gets an entry in the glossary.
- Explain an umbrella term such as SOLID part by part, each with its own name, example and violation.
- The programming styles stay short: the same small task in each. Coupling and cohesion come before the
  patterns, because they explain what a pattern is good for.
- Describe styles and patterns with their price. None is the best one, and a pattern that solves no
  problem here is left out.

**Building Aimee along with the reader**
Rules from the review of the whole book (31 December 2026). They hold for every chapter that changes Aimee.
- A reader who copies a new state must not lose their own work. The steps are always the same: commit, make a
  branch, copy, look at `git diff --stat` and `git status --short`. Section @copy-a-new-state-and-keep-your-own
  shows them in full, and other chapters refer to it.
- After the copy stands "What changed": a short table with the few files to read first, in reading order, and the
  numbers of a real diff between the folders `code/` of the two chapters. Count again when the code changes.
- Before the reader copies much, they write one function of the new state themselves: signature, rules, a given
  test, 10 to 20 minutes. It really stands in the code.
- Where the reader types much, or changes a program by instructions, a checkpoint follows at the latest after about
  100 lines: a command with its output, the functions that must be there now, and a link to the finished file.
- An exercise in C, Go or Rust that the reader has only copied so far comes with a start file. The files lie side
  by side in `code/`, without a folder of their own: `NAME.go` is the start, which can be built and does not solve
  anything yet, `NAME_test.go` the given test, `NAME_solution.go` our solution. The reader runs
  `go test NAME.go NAME_test.go`, and `code/test.py` checks that the start is red and the solution green. If the
  name already belongs to a program of the chapter, the start file has `start` in its name, as in @memory.
- What one state of Aimee ignores in `.gitignore`, all later ones ignore too, because the files of earlier
  experiments are still in the reader's folder. Lines that a chapter no longer needs itself stand at the end,
  under "Left over from the experiments of earlier chapters".

**Alone and with AI**
- Each chapter says in one or two sentences why its topic matters to somebody who works alone, and why
  to somebody who works with an AI. That holds for theory and guest languages too. The line "Why" in
  `plan.md` gives the reasons. Put them where they fit, in the scene or the summary, in new words
  each time and without a fixed heading.
- Never call a chapter optional or less important.

**People**
- Introduce a person where the idea is explained, in two or three sentences: who, when, which problem
  the idea solved. No biographies, no hero worship. The plan lists who stands where. Ralf
  wants important people and their work mentioned throughout the book, and
  named Bertrand Meyer, Alan Kay, Kent Beck and Robert C. Martin ("Uncle Bob"), so these four must appear.
- Attribute an idea only after opening the original. Say so where several people had it, or where
  somebody rediscovered it. Quote word for word with the source, or not at all.
- Where an idea is disputed, give the strongest objection too. That holds for the rules of "Clean
  Code", which John Ousterhout contradicts.

**Guest languages**
- The book takes up the idea of a language of the year: learn a new one every year, to learn to think
  differently. Chapter @first-program introduces it, the guests are Racket with its line from Lisp and Scheme,
  Smalltalk and Haskell, and in @one-weekend the readers choose their own.
- Smalltalk matters most to Ralf and gets more room: the virtual machine, test-driven development, and the
  image instead of single source files. Pharo is installed, Squeak and Cuis are named.
- A guest chapter shows one idea that is clearest in that language, and what Python, Go or Rust took
  from it. It is no language course. It is short, and it says how to install as little as possible.
- No later chapter depends on having done it. A later chapter that uses a concept from a guest chapter
  explains it again in half a sentence.
- A guest chapter brings a prototype or an idea for Aimee. The service stays in Python, Go and Rust.

**Languages**
- Python, Go and Rust are there from the first chapter. C joins to show problems, JavaScript in the browser,
  SQL for databases, and Prolog for one short example. Chapter @reading-code shows the same program in seven
  languages, only to read. Chapter @history shows one small task in Fortran, COBOL and BASIC, only to read.
- Elixir and Kotlin, and in a few words Java, Swift, C# and Zig, appear only as short comparisons where they
  show an idea most clearly. They are no guest languages, and nothing has to be installed for them.
- Chapters @model-checking and @machine-proofs bring TLA+ and Dafny, one tool each, and a look at Lean.
  No other chapter needs them. Their tests try them only where they are installed.
- Name the leading language at the start of the chapter. Show another one only where the comparison
  teaches something, and say what.
- A comparison solves the same task, with the same input and the same output.
- C code with a fault is marked as faulty. The Rust version stands next to it, with the real message
  of the compiler. Say too what Rust does not prevent, and what `unsafe` switches off.
- Every language is written the way its own community writes it. No Python in Go clothes.
- The prefix `maybe` marks a value that may be missing, or a function that may return none, where the type
  does not say it. Chapters @types and @files-and-errors explain it.

**AI and cloud**
- Products, models, prices and menus change fast. Explain the principle in the text, and put what
  ages into the exercise with its date.
- Show outputs of an AI as they came, shortened, with model and date. Show the mistakes too.
  Where the text shows a small local model at work, it also shows a strong one, so that readers can judge both.
  Say whose model it is, and that no recommendation is meant.
- Name no cloud provider to rent from, and show steps that work with any of them. The rented AI service of the book is
  Mistral, always beside a local model and behind the same interface. Both are decided by Ralf.
- Every exercise in the cloud names its cost, sets a limit and ends with deleting everything.
- An AI's result is accepted only after a check that does not depend on the same AI.
- The AI's role grows. In part I it explains code and error messages, and the readers write
  themselves. In part II it writes code that the readers check. In part III agents build whole
  features, and the readers accept or refuse them.

**Safety**
- Attacks on programs run only against the reader's own practice application.
- Keep keys, addresses of real systems and personal data out of the repository.
- Say in legal parts that they are no legal advice.

**Wording**
- Use your own structure, words, examples and diagrams, because books are protected by copyright.
  Name the license where you use code or text from an open project.
- American spelling: color, behavior, license.

**Files**
- After every new idea or change, update the docs and prompts in the same pull request (rule by Ralf).
  `CLAUDE.md` in the root lists the files to go through.
- Everything of a chapter (content, images, scripts) lies in its folder.
- Everything in the repository is in English, except the German edition: files with `.de.` in their
  name, German titles and terms, and titles of Security Book chapters.
- Change generated files at their source: figures in `diagrams.py` and `diagrams.de.txt`, chapter
  @glossary in `glossary.txt`, the intro or the self-test.
- Change a term everywhere: text, figures, glossary, plan, both editions.

## The idea that runs through the book
Predict, then run. Before a program starts, the reader writes down what it will do. If something
else happens, there is something to learn. Every claim about a program ends with a *proof*
(*Nachweis*): a test, a measurement or an output. Every test that should succeed has a
*counter-check* (*Gegenprobe*) that should fail. The same habit carries over to code written by an AI.

## The example that grows: Aimee
The readers build an AI memory of their own: it searches their notes and documents and later answers
questions about them. It is called Aimee, the command `aimee`, in both editions. The name stands for
"AI Memory Engine for Everyone", which chapter @first-program says once. The text calls Aimee "it", never "she",
because a program is not a person. In German: "Aimee" without an article, and "es" or "das Programm".

- **Part I:** a program for the command line. It stores notes, reads a folder, finds words and puts
  the best hits first. A component in Rust splits texts into words. It is useful without any AI service and
  without the cloud.
- **Part II:** a query language of its own, then a service in Go with a database, a search page and a
  login. Several people use it, and each one sees only their own notes.
- **Part III:** it finds by meaning, answers questions and names the notes it used, runs in the
  cloud and is delivered automatically.

The line "Aimee" of each chapter in `plan.md` says how far it gets there. A chapter leaves it
in a state that the next one can use.

- The query language is built in chapter @query-language and stays: chapter @databases translates it
  to SQL, @web-application offers it on the search page, @design-patterns walks its tree, and in
  @answers-with-sources the AI model searches through it. It stays small and is not Turing complete, on
  purpose.
- The book brings an invented collection of notes with known answers, so that searches can be tested
  and outputs printed. The notes are in English, some in German and other languages, so that
  umlauts and accents occur naturally. Both editions use the same collection. The readers add their
  own notes when they like.
- Others use the name Aimee too. Ralf decides after reading the book whether it stays; until then nothing is renamed.
- Private notes stay on the reader's computer. Before a chapter sends anything to a service, it says
  what is sent and to whom, and the exercise uses the invented collection.
- "Memory" always means the memory of the computer. The example is called Aimee.

## Links to the Security Book
The other book is "IT Security in Germany", in German "IT-Sicherheit für das eigene Netz", in
`rbe/security-book`. It is in English for now, and its German edition is translated again later. It is only read from here, never changed.

- Every chapter refers to it where an idea fits. If nothing fits, the chapter has none, and its description says so.
- Take up the idea in the reader's own code: Aimee checks its input, gets few rights, is
  attacked and restored. `plan.md` names the idea and the chapter for each chapter here.
- Not every reader has the other book. Explain the idea completely as far as the
  code needs it, and point to the other book only for depth. Do not copy its text. Encryption, signatures and
  certificates, login through another service, limits on login attempts, answers instead of data, and real
  deletion of personal data are sections of this book and explained in full.
- Refer to a chapter by its title, never by its number, because numbers there change. In English:
  `the chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book`.
  In German: `[„Fremde Eingaben und Cookies“](….de.md) im Security Book`.
  `plan.md` has the English titles and the labels, and `CONTENTS.md` of the other book has the titles in both
  languages. Compare title and link with it before every release.
  Labels with `@` reach only chapters of this book.
- Open the other chapter before you refer to it, and check that it still says so.
- Use its terms in the German edition.

## Questions and report
If something is unclear and a wrong guess would waste the work, ask me first. If you do
not know something, say "I don't know". Do not guess.

At the end of each step, tell me what you produced and where, how you checked it and with
what result, and what you did not check or only assume. Some steps ask for more.

# Step 1: the plan and the table of contents

Write the plan to `prompts/plan.md` and the table of contents to `CONTENTS.md`. Do not write chapters and
do not draw diagrams yet.

1. For each chapter in the plan: English and German title, file name, learning goal, why it matters alone
   and with AI, details it must cover, concepts, people, prerequisites, languages, the step of Aimee, the
   related chapters of the Security Book with the idea taken from them, practical exercise, figures (what
   each one shows and why it helps) and estimated page count (your own estimate, 1 page = about 300 words;
   for information, not a limit).
2. In the table of contents: the parts, and for each chapter its label, both titles and its sections. The
   first section names the scene that opens the chapter and its topic. Exercise, summary and sources are not
   listed. Headings name what they teach in the words a reader would look for: "Loops: for, while and when to
   stop", not "Doing it again". A playful half is welcome beside the plain one. Chapter titles follow the
   same rule.
3. In the plan, a table: required item -> chapter.
4. The decisions, one line each, those of Ralf apart from proposals.
   Below them what is open.
5. The tools (group, purpose, systems, license, chapter).

Good: "Learning goal: The reader can cause a race between two activities, explain it and fix it. Figure:
race.svg shows two activities on a timeline, because the fault lies only in the order."
Not like this: "The reader learns everything important about threads. Figure: threads."

**Done when**
1. The plan has all chapters in order, each with all details that apply, and `CONTENTS.md` agrees with it.
2. Every required item is assigned to at least one chapter, and every decision is listed.
3. No chapter needs knowledge that only a later chapter explains.
4. Ralf has approved the table of contents.

# Step 2: the repository

The book is written in Markdown and built in two editions, each as HTML, Word, LibreOffice and PDF, from
one repository.

1. Set up the folders, the Containerfile, the Makefile and the pandoc filter.
2. Write the Python helpers for figures, glossary, checks and translation.
3. Write `README.md`: state of the book, the way from a change to green tests (sections shared with the Security Book, see point 40 in section 3 of `plan.md`), how to build, how to edit figures and glossary, how to
   translate, what each folder holds.

Tools: GNU make, pandoc 3, Python 3 (standard library only), XeLaTeX, `rsvg-convert`
(librsvg), the DejaVu fonts and Liberation Sans (it stands in for Helvetica in the figures).
All of them except make run in a container, so that readers need only make and Podman.

Test the build in a copy with short sample chapters: one translated, one not, in different parts, with a
table, a code block, a figure, a `<details>` block, a quote box and references to each other.

## Layout
```
Containerfile           image with all tools for the build
Makefile
CONTENTS.md             table of contents
metadata.yaml           settings for pandoc, both editions
metadata.en.yaml        title and language of the English edition
metadata.de.yaml        title and language of the German edition
chapters/order.txt      parts and written chapters in reading order
chapters/LABEL/
  content/LABEL.md      the English text
  content/LABEL.de.md   the German text
  images/*.svg          the English figures
  images/*.de.svg       the German figures
  scripts/diagrams.py   draws the figures of this chapter
  scripts/diagrams.de.txt   the German words in them
chapters/glossary/scripts/
  glossary.txt, glossary.py, intro.md, intro.de.md, self-test.md, self-test.de.md
tools/                  shared: svg.py, check.py, translation.py, code.py, odt.py, book.lua, book.css, pdf.tex,
                        reference.docx, reference.odt
prompts/                the prompts, and the plan in plan.md
build/                  results, not in Git
```
`.gitignore`: `build/`, `__pycache__/`, `*.ppm`.

## Metadata
Title "Art of Coding". English: subtitle "Understand programming, turn ideas into software fast", `en-US`,
contents titled "Contents". German: "Programmieren verstehen, Ideen schnell umsetzen", `de-DE`, "Inhalt".
Table of contents with depth 2. For PDF: class `scrreprt`, A4, 11pt, margin 25mm, `numbers=noenddot`,
DejaVu Serif, Sans and Sans Mono (mono scaled to 0.8), colored links.

## Containerfile
Ubuntu 26.04 LTS (`docker.io/library/ubuntu:26.04`) with the tools from its normal packages,
for amd64 and arm64. Use only LTS releases of Linux, and no archive snapshots. Install without
recommended packages. The PDF also needs `lmodern`, `texlive-fonts-recommended` and `texlive-lang-german`.

## Makefile targets
| Target | What it does |
|---|---|
| `all` | both editions: `build/art-of-coding.*` in English, `build/art-of-coding-de.*` in German |
| `en`, `de` | one edition in all four formats, with one PDF per part |
| `html` | one file per edition with embedded images and `tools/book.css` |
| `docx`, `odt` | with the style templates `tools/reference.*` |
| `pdf` | through XeLaTeX with `tools/pdf.tex`, numbered sections, contents with depth 1 |
| `parts` | one PDF for each part that has chapters, with a glossary of its own terms and the numbers of the whole book |
| `check` | runs `tools/check.py`, finds broken SVG files, and figures or a glossary that no longer fit their source |
| `status` | lists chapters whose translation is missing or behind |
| `translated CHAPTER=LABEL` | notes that the German chapter follows the current English one |
| `open-marks` | lists open `[CHECK` marks |
| `diagrams` | runs every `chapters/*/scripts/diagrams.py` for the editions in `LANGS` |
| `code` | generates the programs of all chapters in `build/code/`, and nothing else |
| `export EXAMPLES=FOLDER` | runs `code`, then makes a clone of the repository with the programs the same, and removes what is no longer generated. Stops at a wrong folder or at changes that are not committed |
| `test` | runs `code/test.py` of all chapters, or of those in `LABEL`, in the image from `tools/lab/` |
| `glossary` | rebuilds chapter @glossary in every edition that has its introduction, and checks its terms |
| `release` | `check`, then stops at open marks and at missing or old translations, then `all`. With `LANGS=en`, only the English edition |
| `image` | builds the container image if it is missing |
| `clean`, `help` | delete the results; list the targets |

Chapters come from `chapters/order.txt`, images and diagram scripts by wildcard, so that a new
chapter needs no change in the Makefile. The German edition takes `LABEL.de.md`, or the English file where
there is none yet.

The Security Book has the same targets with the same names, meanings and lines in `make help` (Ralf, 1 January 2027).
A target says clearly what it does, and leaves nothing to delete by hand. Change a target in both books. Only
`links` exists in the Security Book alone, because it lists references to numbered steps and rules.

Every tool runs through one variable, `RUN`: `podman run` without network, with the
repository mounted at `/book` and SELinux labels off. The image tag is the `cksum` of the
Containerfile, so a change there builds a new image, and all targets that need a tool depend
on `image`. `make RUN=` uses the tools of the machine instead. The Makefile must also work
with GNU make 3.81 and the BSD tools of macOS.

Pandoc reads
`markdown+lists_without_preceding_blankline+rebase_relative_paths`, because the image links
are relative to the chapter file.

## tools/book.lua (pandoc filter)
- It takes the language of its own words from `lang` in the metadata.
- `<details>` and `<summary>` fold in HTML. In the other formats the summary becomes a bold
  line and the content stays visible.
- Labels become numbers, as described in Part A. Headings get "Chapter N:" or "Kapitel N:" and "N.M" in
  front.
- References become links, as described in Part A under "Every reference is a link". The ids are `chapter-LABEL`,
  the label of a heading, `figure-NAME`, `LABEL-source-3`, `term-NAME` and `part-2`. A heading and the table of contents
  contain no links of their own. The build stops at a link without a target. The PDF of a single part has
  no link where the target is in another part.
- Each part gets a heading. With `-M part=2`, only this part remains, and the title of the part
  becomes the subtitle. Numbers stay those of the whole book.
- A single part ends with an unnumbered glossary: a short introduction and only the terms that the
  part explains or uses, without the self-test. A term from another part names it ("Chapter N in
  part III"). The filter searches the text for the terms and allows endings. Words with an
  everyday meaning ("tree", "stack") are marked in `glossary.txt`: before the part that explains
  them, they count only in bold. A reference to another part names it ("chapters 28 and 30 in part III"),
  unless the paragraph does so already. In the text, "glossary (chapter @glossary)" becomes "glossary at
  the end".
- An italic line "Figure: ..." or "Abbildung: ..." directly after an image becomes the caption.
- In the German edition, a chapter without a translation starts with a note that says so.
- Images fill the text width.
- Table columns get widths by content, so that long cells wrap in PDF and Word. Every cell has a border, in all
  formats. For LibreOffice, `tools/odt.py` adds it afterwards.
- Marks for language, file and operating system stand at the side, see the house style in step 3.
- For PDF, LaTeX numbers the headings itself, with the counters set by the filter. Headings with
  `{-}` stay unnumbered. A long path in a sentence may break after a slash.

## tools/pdf.tex
Long command lines wrap, figures stay where they are in the text, captions are small,
italic and without an automatic label. Links are dark blue.

## tools/svg.py
A class `Drawing(width, height, title, description)` with `box`, `text`, `line` (arrow,
dashed, both ends), `cross`, `raw` and `save`. `save("name.svg")` writes to the `images/`
folder of the chapter whose script is running, and the Makefile sets `PYTHONPATH=tools`, so
a chapter script needs only `from svg import Drawing`. It turns `@label` into the chapter number. Boxes
have rounded corners and the text sits in the middle. It prints a warning when a text is wider than its
box. Every SVG has `<title>` and `<desc>`, a white background and Helvetica.

With `BOOK_LANG=de`, the same script writes `name.de.svg`, once the chapter has a German text. Every text
with letters is looked up in `diagrams.de.txt`, one `English = German` per line, and a missing one stops the
run.

Colors (fill, stroke): blue `#e0ecf8`, `#1d4e89`; green `#e3f1e5`, `#2f6b3a`; yellow
`#fdf0d5`, `#8a5a00`; red `#f9e1de`, `#9b2c1f`; gray `#f1f5f9`, `#64748b`; white `#ffffff`,
`#1d4e89`. Lines and text use names too: black `#0f172a` (text only, the default there),
dark `#334155` (default for lines), and red and green like the box strokes.

## tools/check.py
Stops with a list of everything that is out of order:
- a folder or a chapter prompt that is missing in `order.txt`, or the other way round
- in `plan.md`, a label that does not exist, a prerequisite that comes later, or a concept explained twice
- a chapter that is missing in the table of required items in `plan.md`, or under "Topics" in `README.md`
- parts, chapters, titles or an order in `CONTENTS.md` that differ from `plan.md` or `order.txt`, and
  sections that differ from the written chapter
- a chapter that does not start or end as the house style says, or a German section without its English label
- a source that no text cites, a citation without a source, a gap in the numbers
- a line of `.gitignore` in one state of Aimee that a later state lacks, or that stands there twice
- an image that is missing, or that no text shows
- an unknown `@label`, a link to a heading that does not exist, a part that the exercise does not have
- "the next section", "the last chapter", "section 3" and the like without a link, "the last chapter" with a link to
  a chapter that no longer is the last one, and a mention of the Security Book without a link in its paragraph
- an outline in `prompts/chapters/LABEL.md` that names other sections than the chapter, or in another order
- a learning goal, prerequisites or a source that `prompts/chapters/LABEL.md` does not have word for word
- an up-to-date translation with other section labels, code or citations than the English chapter

With `CHECK=1` in the environment, `glossary.py` and the diagram scripts write nothing and stop
when a file is out of date.

## tools/translation.py
The last line of a German chapter is `<!-- translated from ID -->`. ID is what Git calls the content of the
English file, so `git diff ID chapters/LABEL/content/LABEL.md` shows what changed since. A chapter is
missing, unmarked, behind or current. If all are missing, one line says that there is no German edition. A chapter that is behind is reported but does not stop `make check`,
because the English edition may move ahead.

## Glossary generator
`glossary.txt` has one term per line: `chapter label|English|German|English explanation|German
explanation`. A sixth field names the languages (`en`, `de` or `both`) in which the term is also an everyday
word. `glossary.py` builds `content/glossary.md` and `content/glossary.de.md` from the intro, the terms sorted
in that language and the self-test. It sorts umlauts like the base letter and stops with an error when a term
is missing from the list "New terms" or "Neue Begriffe" of its chapter, or the other way round.

**Done when**
1. `make all` builds both editions in all four formats without an error or a missing character, on a
   machine that has only make and Podman.
2. `make check` reports nothing, and it does report a missing image, an uncited source, an edited figure,
   changed code in a translation and an old translation when you put them in as a test.
3. You looked at several PDF pages: no command, table or heading runs over the margin.
4. No file from `build/` and no test image is in Git.

# Step 3: the chapters

First write `prompts/chapters/LABEL.md` from the entry in `plan.md`, the sections in `CONTENTS.md` and the
sources you found. Then write chapter `[LABEL]` in English from it. Draw its figures with
`chapters/LABEL/scripts/diagrams.py` and `tools/svg.py`. Add its label to `chapters/order.txt` and its terms
to `glossary.txt`, each with its German name and one English sentence that a newcomer understands without
the chapter. The German explanation stays empty until step 4. If the sections change while you write, change
`CONTENTS.md` too. Run the programs while you write, and mark
what you could not run.

## Order and subagents
- Chapter @first-program is the model for style and depth, approved by Ralf. Later chapters do not wait for
  an approval.
- Write a chapter after the chapters named in its prerequisites are finished.
- Use one subagent per chapter, at most 4 at the same time, because each one adds cost.
- Give each subagent Part A, step 3, `aimee.md`, its chapter file, chapter @first-program, and the terms and
  reports of the finished chapters, because it does not know this conversation.
- Subagents return their glossary lines. You add them to `glossary.txt` and run the build,
  because several writers in one file get in each other's way.

## Shape of a chapter file
`make check` compares the learning goal, the prerequisites, the sections and the sources with the
chapter, so they stand there word for word.

```markdown
# Title of the chapter

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can ...
- **Prerequisites:** chapter @building-blocks. ...
- **Why it matters:** alone, and with AI
- **Languages:** which one leads, which ones join and why
- **Aimee:** its state before and after the chapter
- **Security Book:** `LABEL`: the idea taken up, and where
- **Box "Tested with":** what was run on which version, and what was not

## Opening scene
The scene for the first section.

## Outline and content
- Heading of the first section
  What the section must cover.
  - Subheading
- Exercise: ...

## Figures
- `name.svg`: what it shows. Caption: "..."

## Exercise
- Part A: ... (20 minutes)

## Take care
Mistakes to avoid and facts that are easy to get wrong.

## New terms
The concepts of the plan, and what came up while writing: stack (Stapel), heap (Halde).

## Sources
- The sources of the chapter, in its order.
```

The first line of an entry in the outline is the printed heading. An entry without text explains
itself. For new terms, the German word is in brackets where it differs from the English one.

## House style
Every chapter has this shape. A chapter without new terms leaves out that list:

1. `# Title`, then `**Learning goal:** After this chapter ...` with what the reader can do or has done, and
   `**Prerequisites:** ...`.
2. A box `> **Tested with:** ...`, wherever something was run, taken from a manual or not checked.
   Everything about tests of the book stands here and nowhere else in the chapter.
3. The first section opens with a short scene from everyday work that shows the problem. The
   chapter returns to it later.
4. Sections `## Title`, which the build numbers, with unnumbered `###` headings below them. A heading names
   what it teaches, as described in step 1.
5. Figures: the image with a descriptive alternative text, then an italic line
   `*Figure: ...*` that says what to see in it. Draw one only where it explains paths,
   states, sequences or layers better than text.
6. Boxes for the few most important points: `> **Remember:**`, `> **Tip:**`, `> **Careful:**`.
7. `## Exercise: ...` in parts or steps with minutes, a `<details>` block with
   `<summary>Hints for the solution</summary>`, then `### How to check your solution`.
8. `## Summary` with a few bullets, then `### Review questions` (about five,
   answers in `<details>`), `### New terms` (a comma-separated list that ends with
   "Short explanations are in the glossary (chapter @glossary).") and `### What comes next` with the bridge
   to the next chapter.
9. `## Sources {-}`: a numbered list, cited in the text as [1], [2]. Below it, where needed, one line
   "Further reading: ..." and one that says which people and examples are invented.

Language: address the reader as "you". Short sentences, plain words that a reader whose first language is
not English knows, everyday comparisons, dry humor now and then, no marketing words. No idioms that only
work in English, because the text will be translated. Many small tables. A new term is **bold** at first
mention and is explained at once. Spell out an abbreviation at first mention, or say in a few words what it
stands for. If a later chapter explains the term, add half a sentence and the label of the chapter. Refer to
other sections by label, and only backwards for knowledge the reader needs now.

Avoid these habits, because they make the text sound generated:
- "not X but Y" where nobody claims X. Keep it where it corrects a real mistake.
- a closing sentence that repeats the paragraph or praises its point
- a run-up such as "It is worth noting that" or "Here is the interesting part"
- groups of three for the rhythm, and dashes where a full stop will do
- "often overlooked" without the reason, and "Three points:" where the list follows anyway
- words such as delve, crucial, seamless, robust, leverage, landscape
- one phrase that returns in several chapters, also as the opening of "What comes next"

Code: a program is short enough to type. `$` is a normal user, `#` is root, `>>>` is the Python prompt.
Outputs are real and
shortened, never invented.

A mark at the side of the page says where a block belongs. Every program names its file, and every command the
systems on which it works. `make check` finds a block without them:

| In the Markdown file | Mark |
|---|---|
| ```` ```go {file=aimee.go} ```` | Go, and below it `aimee.go` |
| ```` ```python ```` | Python, for an excerpt that is no file |
| ```` ```console {os=all} ```` | all systems: works the same in PowerShell |
| ```` ```console {os="Linux, macOS"} ```` | Linux, macOS |
| a paragraph that starts with `**Windows:**` | Windows |

- Give the command for Windows in a block of its own where it differs. Instructions for one system stand in
  a paragraph of their own, not in the middle of a sentence about all three.
- Show no more than about 15 lines of a program at once. Cut a longer one at its empty lines into pieces with the
  same `file`, and explain each piece before the next one. Never put two languages directly below each other
  without text between them.
- Every program is complete in `chapters/LABEL/code/`, with `test.py`, and the text shows exact excerpts of it.
  `aimee.md` has the rules for this folder and says how the code of the chapters fits together. `make export`
  brings the folders into the repository `rbe/software-development-examples`.
- Run programs and tests in the image from `tools/lab/Containerfile`, Ubuntu 26.04 with all languages of the book.

A block marked `text` holds words for the reader, such as a drawing or a request to an AI,
and may be translated. Every other block is the same in both editions.

<example>
Two names, one list. If you write `b = a`, you get no second list, only a second slip of paper with the
same address. Strike an entry from `b`, and it is gone from `a` too.
</example>
Not like this: "References are an important and powerful concept that every developer should master."

**Done when**
1. A reader who knows only the earlier chapters can follow the text and do the exercise. Tools are
   installed before they are needed.
2. Every section and exercise that the text mentions exists.
3. Everything in the chapter file is covered.
4. The terms under "New terms" are the terms in `glossary.txt` for the chapter.
5. `make diagrams glossary`, then `make check html` runs without an error, and you looked at every figure.

**Report also**
- which programs you ran on which system, and which you only took from sources
- the open `[CHECK]` marks and what each one needs, stories from Ralf first
- the state of Aimee at the end of the chapter, and added tools

# Step 4: the German edition

Start when Ralf has read the English book, the corrections are in, and the name Aimee is decided. The German reader should not notice that the text was
translated.

1. Read the whole English chapter first. Then write `content/LABEL.de.md` paragraph by paragraph: the same
   statements in the same order, in sentences that a German author would write. Split, join and turn
   sentences around as German needs it. Replace a comparison or joke that does not work in German.
2. Address the reader as "du", in lower case.
3. Give the headings their English labels: `## Wert und Verweis {#value-and-reference}`. The sections from
   the exercise on need none, except where the text refers to one. The title is the one in `CONTENTS.md`.
4. Copy every program, command and output unchanged. Translate only blocks marked `text`. Explain an English
   message or output in the text if a reader needs it.
5. Translate the figures in `scripts/diagrams.de.txt`, link `name.de.svg`, and look at every figure, because
   German words are longer.
6. Add the German explanations to `glossary.txt`.
7. Every link of the English chapter stays a link. A heading of a lower level that a link leads to needs its English
   label too: `### Titel {#english-label}`. Keep citations, numbers and `[CHECK]` marks. Leave titles of sources in their language.
8. Run `make diagrams glossary`, then `make translated CHAPTER=LABEL`, then `make check`.

The fixed parts are called in German:

| English | German |
|---|---|
| Learning goal, Prerequisites | Lernziel, Voraussetzungen |
| Tested with | Zum Stand |
| Remember, Tip, Careful | Merksatz, Praxistipp, Vorsicht |
| Figure: | Abbildung: |
| Exercise, Hints for the solution, How to check your solution | Übung, Lösungshinweise, So prüfst du deine Lösung |
| Summary, Review questions, New terms, What comes next | Zusammenfassung, Kontrollfragen, Neue Begriffe, Ausblick |
| Sources, Further reading | Quellen, Zum Weiterlesen |
| Short explanations are in the glossary (chapter @glossary). | Kurze Erklärungen stehen im Glossar (Kapitel @glossary). |

## German terms
- Take the German term from `glossary.txt`, and for terms that are not there yet from the line "Concepts" in
  `plan.md`. One term, one translation, in all chapters.
- At first mention in the text, give the English name in brackets: "Hashtabelle (hash table)". Readers meet
  it in tools, manuals and talks with colleagues. After that, the German term alone is enough.
- Where German professionals use the English name, use it: Commit, Pull Request, Thread, Container, Token.
- A figure that names a technical term shows the English name too, under the German one or in brackets.
- Ordinary words get no English name.
- Never vary: Speicher (memory), Stapel (stack), Aufrufstapel (call stack), Halde (heap), Verweis (reference), Besitz (ownership),
  Übersetzer (compiler), Speicherbereinigung (garbage collection), Wettlauf (race condition), Sprachmodell
  (language model), Gegenprobe (counter-check).

Avoid in German: „nicht X, sondern Y“ where nobody claims X, run-ups such as „Bemerkenswert ist“, „wird gern
vergessen“ without the reason, nouns where a verb will do, and English word order.

<example>
Zwei Namen, eine Liste. Wer `b = a` schreibt, bekommt keine zweite Liste, nur einen zweiten Zettel
mit derselben Adresse. Streicht `b` einen Eintrag, fehlt er auch bei `a`.
</example>

**Updates.** The book is updated regularly, and each update goes into the English edition first. When the English
chapter has changed, `make status` names it and the `git diff` that shows the change. Carry only that change over,
then run `make translated CHAPTER=LABEL` again. Never run it without having looked at the difference.

**Done when**
1. Every statement of the English chapter is there, and none is new.
2. Read aloud without the English text beside it, no sentence sounds translated.
3. `make check` reports nothing, and `make status` does not name the chapter.

**Report also** terms you translated for the first time, and mistakes you corrected in the English chapter.

# Step 5: the glossary

Readers look up any term of the book, see its name in the other language, and find the
chapter that explains it. A self-test shows which terms they still confuse.

1. Read all explanations in `glossary.txt` together. One sentence per term, because a glossary
   is for looking up, not for learning.
2. Check `intro.md`: learning goal, "none" as prerequisite, how to read an entry, and the
   heading "Terms from A to Z".
3. Write `self-test.md`: about twenty pairs of terms that are easy to confuse, grouped by part, and
   folded answers that name the chapter, "How to check your solution", and the section "Where to go from
   here". Add that section to `CONTENTS.md`.
4. Translate both into `intro.de.md` and `self-test.de.md` as in step 4. Choose other pairs where German
   terms are confused more easily.
5. Run `make glossary`.

**Done when**
1. `make glossary` finishes without an error.
2. No explanation uses another special term that has no entry, except everyday words.
3. No explanation contradicts its chapter, in either language.

If a term is used in two meanings in the book, tell me instead of choosing one.
**Report also** the number of terms and every term whose chapter you had to correct.

# Step 6: check

Every program, number and legal statement is checked against the original source or by running
it, and the text says openly what was not checked.

1. List all marks with `make open-marks` and group them by what they need: a source on the
   web, a certain system, a cloud account, an AI service, or a person.
2. Resolve them one by one: check, correct the English text where it is wrong, remove the mark, and carry the
   change over to the German chapter. Remove a mark only after you read the original source or ran the
   example.
3. Run Aimee from the first to the last chapter in one go, as a reader would.
4. Ask me about every mark that you cannot resolve, once and all together, with a
   recommendation for each.

Look at these again before every new edition, because they move fastest: AI models and assistants,
their prices and terms, cloud services, their prices and free tiers, the versions of Python, Go and
Rust, the chapters of the Security Book that this book refers to, and laws on AI and data protection.

**Done when**
1. `make open-marks` finds nothing, or only marks that I decided to keep.
2. For every removed mark you can name the source or the output.
3. The boxes "Tested with" and the state in `README.md` match what was tested.
4. `make release` builds both editions.

Say "not checked" where that is the truth. A guess that looks like a result is the worst
outcome of this step.
**Report also** a table: mark, chapter, how checked, result, text changed or not. Then what
stays open and what it needs.

# Step 7: edit

The book reads as if one person had written it in one go. A reader who works through it from
the first chapter to @glossary never meets a wrong reference, a contradiction, a term with two names or an
exercise that does not work.

Read all English chapters completely and in order, as an editor. Then read the German edition the same way,
as a German book. Read them yourself, because consistency shows only to somebody who has seen everything.

1. Check consistency, repetition, terms and cross-references, and whether each chapter builds
   only on the ones before it.
2. Fix clear errors in one pull request, in both editions.
3. List larger changes for me, each with place, problem, proposal and recommendation. Do not
   make them.

**A clear error** (fix it):
- a reference to the wrong section, figure, exercise or source
- a statement that contradicts another chapter, or the other edition
- an exercise that does not work with Aimee as it stands at that point
- a proof that does not test what it claims to test
- a claim that is clearly overstated or ambiguous
- one thing with two names

**A larger change** (list it):
- new sections, moved or merged chapters, another emphasis
- another design of Aimee
- anything that needs a new run in the cloud

**Deliberate, leave as it is:**
- the order of the chapters and the house style
- the notes on what was not tested
- programs and outputs that ran: do not reword them for the sake of style, because then they are
  no longer tested
- Ralf's stories
- sentences that are only a matter of taste, because I want to see the real corrections in the
  difference

**Done when**
1. Every chapter was read completely in both languages. Name each one with the number of corrections.
2. Points 1, 2 and 4 of step 3 hold for every chapter, and every reference to a chapter fits
   what stands there. Check the numbers with a script, the meaning by reading.
3. `make release` builds both editions.

If you cannot tell whether something is an error or intended, put it on the list and leave the
text alone.
**Report also**
- the corrections, grouped by kind, with the link to the pull request
- the list of larger changes, the most important first
- which corrected steps were not run again
