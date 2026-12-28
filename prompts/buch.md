# Prompt for the whole book

Part A holds what every step needs. Read Part A and the section of your step, not the
rest. A chapter writer reads Part A, step 3 and one file from `kapitel/`.

| Step | Result |
|---|---|
| 1 | `prompts/buchplan.md` |
| 2 | folders, Makefile, container image, pandoc filter, tools for figures and glossary |
| 3 | for each chapter `kapitel/LABEL.md`, then the chapter itself |
| 4 | chapter @glossar, the glossary |
| 5 | checked examples and sources, no open marks |
| 6 | a book read from start to end, and a list of larger changes |

State on 28 December 2026: step 2 is done. The guidelines of the plan are decided, its chapters are a
proposal that waits for Ralf. No chapter is written.

# Part A: for every step

## Goal
The book teaches software development in German, in three parts from beginner to expert. Its author,
Ralf, has programmed for more than 40 years. It starts with sound knowledge: how programming works
and how computers, systems and networks do what a program asks. Then it shows how to turn ideas into
running software fast, with cloud and AI technology. The later parts build on the first, because only
somebody who understands a program can judge what an AI wrote.

Each chapter brings the readers to a goal they can test: they can do something new, and they can
prove that it works.

## Decisions
Decided by Ralf. Do not reopen them:

1. Foundations first, then fast implementation with cloud and AI.
2. The repository is organized like the Security Book.
3. Three parts, from beginner to expert.
4. All three languages from the start. Memory problems in C and their solution in Rust stand directly
   side by side.
5. AI helps from part I.
6. The chapters refer to the Security Book and take up its ideas and concepts.
7. The example that runs through the book is the reader's own AI memory.
8. Concepts are named and explained throughout, from language features to design and architectural
   patterns: programming styles (short), declarative and logic programming, type systems with
   inference, Turing completeness, how languages run, memory strategies, errors, polymorphism and
   composition, state and side effects, concurrency models, the limits of computing.
9. The readers build a small query language, with parser and interpreter, for searching the memory.
10. Coupling and cohesion come before the patterns. About a dozen patterns that solve a real problem in
    the project, no full catalogue.
11. The book takes up the idea of a language of the year and presents Smalltalk (Pharo, Squeak, Cuis),
    Racket or Scheme, and Haskell. Smalltalk matters most: the virtual machine, test-driven
    development, and the image instead of source files.
12. Important people such as Bertrand Meyer, Alan Kay, Kent Beck and "Uncle Bob" (Robert C. Martin)
    appear where they explain a core idea.
13. All topics are important, for working alone and with AI. No ranking, no fast track.
14. The book is complete in its principles: LSP, ISP and the like are explained one by one. All additions
    proposed on 28 December 2026 are in, with a chapter on distributed systems.

Proposals, easy to change. Section 3 of `buchplan.md` lists them too:

15. The three languages are Python, Go and Rust. C is added to show problems, SQL for databases,
   JavaScript in the browser, and one short example in Prolog for logic programming.
16. One language leads each chapter. The others join where the comparison teaches something.
17. The role of the AI and the example grow with the parts, as described below.
18. The title is "Art of Coding". The book is in German and addresses the reader as "du".
19. Part I needs no previous knowledge.
20. Explanations hold for every cloud and AI provider. Exercises show one of each, still to be chosen.
21. No page limit.
22. The three guest languages get one short chapter each.
23. Each chapter says briefly why its topic matters when working alone and when working with AI.
24. Not in the book: apps for phone and desktop, the mathematics of machine learning, formal proofs.

## Chapters
A proposal. If it changes, change this table and `buchplan.md` together.

| Label | Title |
|---|---|
| | **Teil I: Programmieren von Grund auf** |
| `erstes-programm` | Das erste Programm |
| `bausteine` | Die Bausteine jeder Sprache |
| `ki-als-lernhilfe` | Die KI als Lernhilfe |
| `zahlen-und-text` | Zahlen und Text im Rechner |
| `dateien-und-fehler` | Dateien, und was schiefgehen kann |
| `speicher` | Wo die Daten liegen |
| `datenstrukturen` | Daten ordnen |
| `typen` | Typen: Fehler finden, bevor das Programm läuft |
| `algorithmen` | Rechenwege und ihr Preis |
| `denkweisen` | Denkweisen des Programmierens |
| `deklarativ` | Sagen, was man will |
| `erste-tests` | Tests, die etwas beweisen |
| `versionen` | Versionen verwalten mit Git |
| | **Teil II: Vom Programm zum Dienst** |
| `abfragesprache` | Eine eigene kleine Sprache |
| `racket` | Zu Gast: Lisp, Scheme und Racket |
| `quelltext-zur-maschine` | Vom Quelltext zur Maschine |
| `schneller` | Schneller, aber gemessen |
| `smalltalk` | Zu Gast: Smalltalk, die lebende Umgebung |
| `betriebssystem` | Was das Betriebssystem für dich tut |
| `gleichzeitigkeit` | Mehreres zugleich |
| `haskell` | Zu Gast: Haskell, rein und faul |
| `programme-im-netz` | Programme reden miteinander |
| `datenbanken` | Daten, die bleiben |
| `webanwendung` | Eine Webanwendung von vorn bis hinten |
| `clean-code` | Clean Code: lesbar für den Nächsten |
| `mit-ki-programmieren` | Mit KI programmieren |
| `entwurf` | Entwurf: sauber trennen |
| `solid` | SOLID: fünf Prinzipien und ihr Preis |
| `entwurfsmuster` | Entwurfsmuster: Lösungen mit Namen |
| `architektur` | Architektur: das Ganze ordnen |
| `verteilte-systeme` | Verteilte Systeme: wenn ein Teil fehlt |
| `fehlersuche` | Fehler finden |
| `fremder-code` | Fremder und alter Code |
| `sichere-programme` | Programme, die Angriffe aushalten |
| | **Teil III: Ideen schnell umsetzen** |
| `idee-zuschneiden` | Von der Idee zum ersten Schnitt |
| `ki-verstehen` | Was ein Sprachmodell tut |
| `bedeutung-suchen` | Suchen nach Bedeutung |
| `antworten-mit-quellen` | Antworten mit Quellen |
| `ki-agenten` | Agenten, die selbst arbeiten |
| `container` | Container: läuft überall gleich |
| `cloud` | Die Cloud verstehen |
| `ausliefern` | Automatisch ausliefern |
| `betreiben` | Betreiben und beobachten |
| `ein-wochenende` | Eine Idee, ein Wochenende |
| `glossar` | Glossar |

Part I explains a single program, part II turns it into a service, part III brings AI and the cloud
to it and gets ideas to users quickly.

The label is also the name of the chapter's file in `kapitel/` and of its folder: the
text is `chapters/LABEL/content/LABEL.md`.

## Numbers are labels
No file holds the number of a chapter, section or figure. The build counts them.
- `chapters/order.txt` lists the labels of the written chapters in reading order. A line that starts
  with `#` opens a part, for example `# Teil II: Vom Programm zum Dienst`. To move a chapter, move its line.
  Afterwards run `make diagrams`, because figures may show chapter numbers; `make check` reminds you.
- "Kapitel @speicher" becomes "Kapitel N". The label of a chapter is the name of its folder.
- "Abschnitt @wert-und-verweis" becomes "Abschnitt N.M". The label of a section is its heading
  in lower case with hyphens. If two headings have the same text, give one its own label:
  `## Der Ablauf {#ablauf-beim-ausliefern}`.
- "Abbildung @stapel-und-halde" becomes the number of the figure `stapel-und-halde.svg`.
- In tables with a column "Kapitel" or "Abschnitt", the label stands alone: `@speicher`.
- The build stops at a label that does not exist or fits several places. A chapter can therefore
  refer to a later one only after that one is written.
- Chapter and section numbers in other people's documents stay as they are.

The files in `prompts/`, the plan included, use the same labels.

## Rules for the whole book
**Evidence**
- Take syntax, versions, numbers and legal statements from the original sources named in
  the chapter file. Open each source again and check whether there is a newer version. An
  article about a source is not enough, because it is often older than the source.
- Where you cannot check something, write `[PRÜFEN: what and where]` in the text, because
  a visible gap is better than a confident mistake.
- Do not state in the text that something was run, unless you ran it. The box "Zum Stand"
  says what ran on which version, what was only taken from a manual, and what was not checked.
- Run every program exactly as it is printed. If a correction changes it, run it again or say that it
  was not run.
- Name the machine and the version next to every measurement, because times differ elsewhere.
- Attribute a statement to an author only if you have the source, because invented quotes
  would damage the book's credibility.

**Ralf's experience**
- Ralf's 40 years are what sets the book apart. Ask Ralf for a story where a chapter needs one.
- Never invent a memory, a project or an opinion for Ralf. Where a story would fit, write
  `[PRÜFEN: Erlebnis von Ralf zu ...]`. Mark invented scenes as invented below the sources.

**Concepts**
- Call every concept by its proper name. The reader who knows the name can look it up, ask an AI for
  it and recognize it in another language.
- Show it first, then name it: a small piece of code with the problem, the name in bold, one sentence
  that says what it is, then where it ends or what it costs.
- Say how Python, Go and Rust each express it, and say so when one of them does not have it.
- The line "Begriffe" in `buchplan.md` names the chapter that explains a concept. An earlier chapter
  that needs it gives half a sentence and does not define it. A later one uses it without explaining
  it again.
- Later chapters point out known concepts where they return, for example the declarative style in
  SQL and in infrastructure as code.
- Every concept in that line gets an entry in the glossary.
- Explain an umbrella term such as SOLID part by part, each with its own name, example and violation.
- Describe styles and patterns with their price. None is the best one, and a pattern that solves no
  problem here is left out.

**Alone and with AI**
- Each chapter says in one or two sentences why its topic matters to somebody who works alone, and why
  to somebody who works with an AI. That holds for theory and guest languages too. The line "Wozu" in
  `buchplan.md` gives the reasons. Put them where they fit, in the scene or the summary, in new words
  each time and without a fixed heading.
- Never call a chapter optional or less important.

**People**
- Introduce a person where the idea is explained, in two or three sentences: who, when, which problem
  the idea solved. No biographies, no hero worship. The plan lists who stands where.
- Attribute an idea only after opening the original. Say so where several people had it, or where
  somebody rediscovered it. Quote word for word with the source, or not at all.
- Where an idea is disputed, give the strongest objection too. That holds for the rules of "Clean
  Code", which John Ousterhout contradicts.

**Guest languages**
- A guest chapter shows one idea that is clearest in that language, and what Python, Go or Rust took
  from it. It is no language course. It is short, and it says how to install as little as possible.
- No later chapter depends on having done it.
- A guest chapter brings a prototype or an idea for the Gedächtnis. The service stays in Python, Go
  and Rust.

**Languages**
- Name the leading language at the start of the chapter. Show another one only where the comparison
  teaches something, and say what.
- A comparison solves the same task, with the same input and the same output.
- C code with a fault is marked as faulty. The Rust version stands next to it, with the real message
  of the compiler. Say too what Rust does not prevent, and what `unsafe` switches off.
- Every language is written the way its own community writes it. No Python in Go clothes.

**AI and cloud**
- Products, models, prices and menus change fast. Explain the principle in the text, and put what
  ages into the exercise with its date.
- Show outputs of an AI as they came, shortened, with model and date. Show the mistakes too.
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
  Name the licence where you use code or text from an open project.
- Names of technical terms follow the next section.

**Files**
- Everything of a chapter (content, images, scripts) lies in its folder.
- File names, folders, comments and messages in scripts and in the Makefile are in
  English, except that chapter names, figure names and the book's own words stay German.
- Change generated files at their source: figures in `diagrams.py`, chapter @glossar in
  `glossary.txt`, `intro.md` or `self-test.md`.
- Change a term everywhere: text, figures, glossary, plan.

## The idea that runs through the book
Predict, then run. Before a program starts, the reader writes down what it will do. If something
else happens, there is something to learn. Every claim about a program ends with a proof
(*Nachweis*): a test, a measurement or an output. Every test that should succeed has a
counter-check (*Gegenprobe*) that should fail. The same habit carries over to code written by an AI.

## The example that grows: the memory (*das Gedächtnis*)
The readers build a memory of their own: it searches their notes and documents and later answers
questions about them. The command is called `merk`.

- **Part I:** a program for the command line. It stores notes, reads a folder, finds words and puts
  the best hits first. It is useful without any AI service and without the cloud.
- **Part II:** a query language of its own, then a service in Go with a database, a search page and a login. Several people use it, and
  each one sees only their own notes. A component in Rust splits texts into words.
- **Part III:** it finds by meaning, answers questions and names the notes it used, runs in the
  cloud and is delivered automatically.

The line "Gedächtnis" of each chapter in `buchplan.md` says how far it gets there. A chapter leaves it
in a state that the next one can use.

- The query language is built in chapter @abfragesprache and stays: chapter @datenbanken translates it
  to SQL, @webanwendung offers it on the search page, @entwurfsmuster walks its tree, and in
  @antworten-mit-quellen the AI model searches through it. It stays small and is not Turing complete, on
  purpose.
- The book brings an invented collection of notes with known answers, so that searches can be tested
  and outputs printed. The readers add their own notes when they like.
- Private notes stay on the reader's computer. Before a chapter sends anything to a service, it says
  what is sent and to whom, and the exercise uses the invented collection.
- *Gedächtnis* always means this example. The memory of a computer is *Speicher*.

## Links to the Security Book
The other book is "IT-Sicherheit für das eigene Netz", in `rbe/security-book`. It is only read from
here, never changed.

- Take up the idea in the reader's own code: the memory checks its input, gets few rights, is
  attacked and restored. `buchplan.md` names the idea and the chapter for each chapter here.
- Explain as much as the code needs and point to the other book for depth. Do not copy its text.
- Refer to a chapter by its title, never by its number, because numbers there change:
  `[„Fremde Eingaben und Cookies“](https://github.com/rbe/security-book/blob/main/chapters/fremde-eingaben/content/fremde-eingaben.md) im Security Book`.
  Labels with `@` reach only chapters of this book.
- Open the other chapter before you refer to it, and check that it still says so.
- Use its terms and its idea of proof and counter-check (*Nachweis*, *Gegenprobe*).

## Names of technical terms
Readers meet the English names in tools, manuals and talks with colleagues, so they must be
able to match both.
- At first mention in the text, give the German term with the English name in brackets:
  "Hashtabelle (hash table)". After that, the German term alone is enough.
- Where professionals use the English name in German too, use it: Commit, Pull Request, Thread,
  Container, Token.
- Spell out an abbreviation at first mention, or say in a few words what it stands for. If a
  later chapter explains the term, add half a sentence and the label of the chapter.
- A figure that names a technical term shows the English name too, under the German one or in
  brackets. Figures are often read without the text.
- Ordinary words get no English name.
- The English name in the text is the one in `glossary.txt`.

## Terms that must not vary
Gedächtnis for the example, Speicher (memory), Stapel (stack), Halde (heap), Verweis (reference), Besitz
(ownership), Hashtabelle, Speicherbereinigung (garbage
collection), Übersetzer (compiler), Wettlauf (race condition), Sprachmodell, Gegenprobe. Add a term
here as soon as two names for it appear.

## Questions and report
If something is unclear and a wrong guess would waste the work, ask me first. If you do
not know something, say "I don't know". Do not guess.

At the end of each step, tell me what you produced and where, how you checked it and with
what result, and what you did not check or only assume. Some steps ask for more.

# Step 1: the plan

Write the plan in German to `prompts/buchplan.md`. Do not write chapters and do not
draw diagrams yet.

1. For each chapter: file name, title, learning goal, why it matters alone and with AI, contents, concepts, people, prerequisites, languages, the step of
   the Gedächtnis, the related chapters of the Security Book with the idea taken from them,
   practical exercise, diagrams (what each one shows and why it helps) and estimated page
   count (your own estimate, 1 page = about 300 words; for information, not a limit).
2. A table: required item -> chapter.
3. The decisions, one line each, those of Ralf apart from assumptions.
4. The tools (group, purpose, systems, licence, chapter). The glossary terms stay in the chapter
   files.

Good: "Lernziel: Der Leser kann einen Wettlauf zwischen zwei Abläufen herbeiführen, erklären und
beheben. Diagramm: wettlauf.svg zeigt zwei Abläufe auf einer Zeitachse, weil der Fehler nur in der
Reihenfolge steckt."
Not like this: "Der Leser lernt alles Wichtige über Threads. Diagramm: Threads."

**Done when**
1. The plan has all chapters in order, each with all details that apply.
2. Every required item is assigned to at least one chapter, and every decision is listed.
3. No chapter needs knowledge that only a later chapter explains.
4. Ralf has approved the outline.

# Step 2: the repository

The book is written in Markdown and built as HTML, Word, LibreOffice and PDF from one
repository. It starts empty, except for `prompts/`, which holds the plan from step 1.

1. Set up the folders, the Containerfile, the Makefile and the pandoc filter.
2. Write the Python helper for the diagrams and the glossary generator.
3. Write a German `README.md`: state of the book, how to build, how to
   edit diagrams and glossary, what each folder holds.

Tools: GNU make, pandoc 3, Python 3 (standard library only), XeLaTeX, `rsvg-convert`
(librsvg), the DejaVu fonts and Liberation Sans (it stands in for Helvetica in the figures).
All of them except make run in a container, so that readers need only make and Podman.

Test the build with a short sample chapter that has a table, a code block, a figure, a
`<details>` block and a quote box, and remove it afterwards.

## Layout
```
Containerfile           image with all tools for the build
Makefile
metadata.yaml           title and settings for pandoc
chapters/order.txt      parts and chapters in reading order
chapters/LABEL/
  content/LABEL.md      the text
  images/*.svg          the figures
  scripts/diagrams.py   draws the figures of this chapter
chapters/glossar/scripts/
  glossary.txt, glossary.py, intro.md, self-test.md
tools/                  shared: svg.py, check.py, book.lua, book.css, pdf.tex,
                        reference.docx, reference.odt
prompts/                the prompts, and the plan in buchplan.md
build/                  results, not in Git
```
`.gitignore`: `build/`, `__pycache__/`, `*.ppm`.

## metadata.yaml
Title "Art of Coding", subtitle "Programmieren verstehen, Ideen schnell umsetzen", `lang: de-DE`, table of contents with depth 2 and the title
"Inhalt". For PDF: class `scrreprt`, A4, 11pt, margin 25mm, `numbers=noenddot`, DejaVu
Serif, Sans and Sans Mono (mono scaled to 0.8), coloured links.

## Containerfile
Ubuntu 26.04 LTS (`docker.io/library/ubuntu:26.04`) with the tools from its normal packages,
for amd64 and arm64. Use only LTS releases of Linux, and no archive snapshots. Install without
recommended packages. The PDF also needs `lmodern` and `texlive-fonts-recommended`.

## Makefile targets
| Target | What it does |
|---|---|
| `all` | all four formats, as `build/art-of-coding.*`, and `parts` |
| `html` | one file with embedded images and `tools/book.css` |
| `docx`, `odt` | with the style templates `tools/reference.*` |
| `pdf` | through XeLaTeX with `tools/pdf.tex`, numbered sections, contents with depth 1 |
| `check` | runs `tools/check.py`, finds broken SVG files, and figures or a glossary that no longer fit their source |
| `open-marks` | lists open `[PRÜFEN` marks |
| `parts` | one PDF for each part that has chapters, with a glossary of its own terms and the numbers of the whole book |
| `diagrams` | runs every `chapters/*/scripts/diagrams.py` |
| `glossary` | rebuilds chapter @glossar and checks its terms |
| `release` | `check`, then stops at open marks, then `all` |
| `image` | builds the container image if it is missing |
| `clean`, `help` | delete the results; list the targets |

Chapters come from `chapters/order.txt`, images and diagram scripts by wildcard, so that a new
chapter needs no change in the Makefile.

Every tool runs through one variable, `RUN`: `podman run` without network, with the
repository mounted at `/book` and SELinux labels off. The image tag is the `cksum` of the
Containerfile, so a change there builds a new image, and all targets that need a tool depend
on `image`. `make RUN=` uses the tools of the machine instead. The Makefile must also work
with GNU make 3.81 and the BSD tools of macOS.

Pandoc reads
`markdown+lists_without_preceding_blankline+rebase_relative_paths`, because the image links
are relative to the chapter file.

## tools/book.lua (pandoc filter)
- `<details>` and `<summary>` fold in HTML. In the other formats the summary becomes a bold
  line and the content stays visible.
- Labels become numbers, as described in Part A. Headings get "Kapitel N:" and "N.M" in front.
- Each part gets a heading. With `-M part=2`, only this part remains, and the title of the part
  becomes the subtitle. Numbers stay those of the whole book.
- A single part ends with an unnumbered "Glossar": a short introduction and only the terms that the
  part explains or uses, without the self-test. A term from another part names it ("Kapitel N in
  Teil III"). The filter searches the text for the terms and allows German endings. Words with an
  everyday meaning ("Baum", "Stapel") are marked in `glossary.txt`: before the part that explains
  them, they count only in bold. A reference to another part names it ("Kapitel 28 und 30 in Teil III"),
  unless the paragraph does so already. In the text, "Glossar (Kapitel @glossar)" becomes "Glossar am Ende".
- An italic line "Abbildung: ..." directly after an image becomes the caption.
- Images fill the text width.
- Table columns get widths by content, so that long cells wrap in PDF and Word.
- For PDF, LaTeX numbers the headings itself, with the counters set by the filter. Headings with
  `{-}` stay unnumbered.

## tools/pdf.tex
Long command lines wrap, figures stay where they are in the text, captions are small,
italic and without an automatic label.

## tools/svg.py
A class `Drawing(width, height, title, description)` with `box`, `text`, `line` (arrow,
dashed, both ends), `cross`, `raw` and `save`. `save("name.svg")` writes to the `images/`
folder of the chapter whose script is running, and the Makefile sets `PYTHONPATH=tools`, so
a chapter script needs only `from svg import Drawing`. It turns `@label` into the chapter number. Boxes have rounded corners and the text sits
in the middle. It prints a warning when a text is wider than its box. Every SVG has
`<title>` and `<desc>`, a white background and Helvetica.
Colours (fill, stroke): blue `#e0ecf8`, `#1d4e89`; green `#e3f1e5`, `#2f6b3a`; yellow
`#fdf0d5`, `#8a5a00`; red `#f9e1de`, `#9b2c1f`; gray `#f1f5f9`, `#64748b`; white `#ffffff`,
`#1d4e89`. Lines and text use names too: black `#0f172a` (text only, the default there),
dark `#334155` (default for lines), and red and green like the box strokes.

## tools/check.py
Stops with a list of everything that is out of order:
- a folder or a chapter prompt that is missing in `order.txt`, or the other way round
- a chapter that does not start or end as the house style says
- a source that no text cites, a citation without a source, a gap in the numbers
- an image that is missing, or that no text shows
- an outline in `kapitel/LABEL.md` that names other sections than the chapter, or in another order
- a learning goal, prerequisites or a source that `kapitel/LABEL.md` does not have word for word

With `CHECK=1` in the environment, `glossary.py` and the diagram scripts write nothing and stop
when a file is out of date.

## Glossary generator
`glossary.txt` has one term per line: `chapter label|German|English|explanation`, and `|everyday`
at the end if the term is also an everyday word. `glossary.py`
builds `content/glossar.md` from `intro.md`, the sorted terms and `self-test.md`. It
sorts umlauts like the base letter and stops with an error when a term is missing from the
list "Neue Begriffe" of its chapter, or the other way round.

**Done when**
1. `make all` builds all four formats without an error or a missing character, on a machine
   that has only make and Podman.
2. `make check` reports nothing, and it does report a broken link, an uncited source and an
   edited figure when you put them in as a test.
3. You looked at several PDF pages: no command, table or heading runs over the margin.
4. No file from `build/` and no test image is in Git.

# Step 3: the chapters

First write `kapitel/LABEL.md` from the entry in `buchplan.md` and the sources you found. Then write
chapter `[LABEL]` in German from it. Draw its figures with `chapters/LABEL/scripts/diagrams.py` and
`tools/svg.py`. Add its label to `chapters/order.txt` and its terms to `glossary.txt`, each with one
German sentence that a newcomer understands without the chapter. Run the programs while you write,
and mark what you could not run.

## Order and subagents
- Write chapter @erstes-programm yourself first and show it to me. After my approval, it is the model
  for style and depth, because separate agents otherwise drift apart.
- Write a chapter after the chapters named in its prerequisites are finished.
- Then use one subagent per chapter, at most 4 at the same time, because each one adds cost.
- Give each subagent Part A, step 3, its chapter file, chapter @erstes-programm, and the terms and
  reports of the finished chapters, because it does not know this conversation.
- Subagents return their glossary lines. You add them to `glossary.txt` and run the build,
  because several writers in one file get in each other's way.

## Shape of a chapter file
`make check` compares the learning goal, the prerequisites, the sections and the sources with the
chapter, so they stand there word for word.

```markdown
# Titel des Kapitels

Read Part A and step 3 of `../buch.md` first.

- **Learning goal:** Nach diesem Kapitel kannst du ...
- **Prerequisites:** Kapitel @bausteine. ...
- **Why it matters:** alone, and with AI
- **Languages:** which one leads, which ones join and why
- **Gedächtnis:** its state before and after the chapter
- **Security Book:** `LABEL`: the idea taken up, and where
- **Box "Zum Stand":** what was run on which version, and what was not

## Opening scene
The scene for the first section.

## Outline and content
- Überschrift des ersten Abschnitts
  What the section must cover.
  - Zwischenüberschrift
- Übung: ...

## Figures
- `name.svg`: what it shows. Caption: „...“

## Exercise
- Teil A: ... (20 Minuten)

## Take care
Mistakes to avoid and facts that are easy to get wrong.

## New terms
The concepts of the plan, and what came up while writing: Stapel (stack), Halde (heap).

## Sources
- The sources of the chapter, in its order.
```

The first line of an entry in the outline is the printed heading. An entry without text explains
itself. For new terms, the English word is in brackets where it differs from the German one.

## House style
Every chapter has this shape. A chapter without new terms leaves out that list:

1. `# Titel`, then `**Lernziel:** Nach diesem Kapitel ...` with what the reader can do or has done, and
   `**Voraussetzungen:** ...`.
2. A box `> **Zum Stand:** ...`, wherever something was run, taken from a manual or not checked.
   Everything about tests of the book stands here and nowhere else in the chapter.
3. The first section opens with a short scene from everyday work that shows the problem. The
   chapter returns to it later.
4. Sections `## Titel`, which the build numbers, with unnumbered `###` headings below them.
5. Figures: the image with a descriptive alternative text, then an italic line
   `*Abbildung: ...*` that says what to see in it. Draw one only where it explains paths,
   states, sequences or layers better than text.
6. Boxes for the few most important points: `> **Merksatz:**`, `> **Praxistipp:**`,
   `> **Vorsicht:**`.
7. `## Übung: ...` in parts or steps with minutes, a `<details>` block with
   `<summary>Lösungshinweise</summary>`, then `### So prüfst du deine Lösung`.
8. `## Zusammenfassung` with a few bullets, then `### Kontrollfragen` (about five,
   answers in `<details>`), `### Neue Begriffe` (a comma-separated list that ends with
   "Kurze Erklärungen stehen im Glossar (Kapitel @glossar).") and `### Ausblick` with the bridge to
   the next chapter.
9. `## Quellen {-}`: a numbered list, cited in the text as [1], [2]. Below it, where needed, one line
   "Zum Weiterlesen: ..." and one that says which people and examples are invented.

Language: "du" in lower case. Short sentences, everyday comparisons, dry humour now and then,
no marketing words. Many small tables. A new term is **bold** at first mention, named as
in Part A, and is explained at once. Refer to other sections by label, and
only backwards for knowledge the reader needs now.

Avoid these habits, because they make the text sound generated:
- "nicht X, sondern Y" where nobody claims X. Keep it where it corrects a real mistake.
- a closing sentence that repeats the paragraph or praises its point
- a run-up such as "Bemerkenswert ist" or "Die letzte Zeile ist die wichtigste"
- "wird gern vergessen" without the reason, and "Drei Punkte:" where the list follows anyway
- one phrase that returns in several chapters, also as the opening of "Ausblick"

Code: a program is short enough to type. Names in it are English, texts for the user German.
`$` is a normal user, `#` is root, `>>>` is the Python prompt. Above each program stands its language
where a chapter shows more than one. Outputs are real and shortened, never
invented.

<example>
Zwei Namen, eine Liste. Wer `b = a` schreibt, bekommt keine zweite Liste, nur einen zweiten Zettel
mit derselben Adresse. Streicht `b` einen Eintrag, fehlt er auch bei `a`.
</example>
Not like this: "Referenzen sind ein wichtiges und mächtiges Konzept, das jeder Entwickler
umfassend beherrschen sollte."

**Done when**
1. A reader who knows only the earlier chapters can follow the text and do the exercise. Tools are
   installed before they are needed.
2. Every section and exercise that the text mentions exists.
3. Everything in the chapter file is covered.
4. The terms under "Neue Begriffe" are the terms in `glossary.txt` for the chapter.
5. `make check glossary html` runs without an error, and you looked at every figure.

**Report also**
- which programs you ran on which system, and which you only took from sources
- the open `[PRÜFEN]` marks and what each one needs, stories from Ralf first
- the state of the Gedächtnis at the end of the chapter, and added tools

# Step 4: the glossary

Readers look up any term of the book, see its English name for use with manuals, and find the
chapter that explains it. A self-test shows which terms they still confuse.

1. Read all explanations in `glossary.txt` together. One sentence per term, because a glossary
   is for looking up, not for learning.
2. Check `intro.md`: learning goal, "keine" as prerequisite, how to read an entry, and the
   heading "Begriffe von A bis Z".
3. Write `self-test.md`: about twenty pairs of terms that are easy to confuse, grouped by part, and
   folded answers that name the chapter, "So prüfst du deine Lösung", and the section "Wie es
   weitergeht".
4. Run `make glossary`.

**Done when**
1. `make glossary` finishes without an error.
2. No explanation uses another special term that has no entry, except everyday words.
3. No explanation contradicts its chapter.

If a term is used in two meanings in the book, tell me instead of choosing one.
**Report also** the number of terms and every term whose chapter you had to correct.

# Step 5: check

Every program, number and legal statement is checked against the original source or by running
it, and the text says openly what was not checked.

1. List all marks with `make open-marks` and group them by what they need: a source on the
   web, a certain system, a cloud account, an AI service, or a person.
2. Resolve them one by one: check, correct the text where it is wrong, then remove the mark.
   Remove a mark only after you read the original source or ran the example.
3. Run the Gedächtnis from the first to the last chapter in one go, as a reader would.
4. Ask me about every mark that you cannot resolve, once and all together, with a
   recommendation for each.

Look at these again before every new edition, because they move fastest: AI models and assistants,
their prices and terms, cloud services, their prices and free tiers, the versions of Python, Go and
Rust, the chapters of the Security Book that this book refers to, and laws on AI and data protection.

**Done when**
1. `make open-marks` finds nothing, or only marks that I decided to keep.
2. For every removed mark you can name the source or the output.
3. The boxes "Zum Stand" and the state in `README.md` match what was tested.
4. `make release` builds all four formats.

Say "not checked" where that is the truth. A guess that looks like a result is the worst
outcome of this step.
**Report also** a table: mark, chapter, how checked, result, text changed or not. Then what
stays open and what it needs.

# Step 6: edit

The book reads as if one person had written it in one go. A reader who works through it from
the first chapter to @glossar never meets a wrong reference, a contradiction, a term with two names or an
exercise that does not work.

Read all chapters completely and in order, as an editor. Read them yourself, because
consistency shows only to somebody who has seen everything.

1. Check consistency, repetition, terms and cross-references, and whether each chapter builds
   only on the ones before it.
2. Fix clear errors in one pull request.
3. List larger changes for me, each with place, problem, proposal and recommendation. Do not
   make them.

**A clear error** (fix it):
- a reference to the wrong section, figure, exercise or source
- a statement that contradicts another chapter
- an exercise that does not work with the Gedächtnis as it stands at that point
- a proof that does not test what it claims to test
- a claim that is clearly overstated or ambiguous
- one thing with two names

**A larger change** (list it):
- new sections, moved or merged chapters, another emphasis
- another design of the Gedächtnis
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
1. Every chapter was read completely. Name each one with the number of corrections.
2. Points 1, 2 and 4 of step 3 hold for every chapter, and every reference to a chapter fits
   what stands there. Check the numbers with a script, the meaning by reading.
3. `make release` builds all four formats.

If you cannot tell whether something is an error or intended, put it on the list and leave the
text alone.
**Report also**
- the corrections, grouped by kind, with the link to the pull request
- the list of larger changes, the most important first
- which corrected steps were not run again
