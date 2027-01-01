# Art of Coding

A book on software development in three parts, from beginner to expert: "Programming from the ground up", "From program to service" and "Turning ideas into software fast". It starts with sound knowledge of how programming and the technology below it work, and then shows how to turn ideas into software fast with cloud and AI. Python, Go and Rust appear from the start, with C where it shows problems with memory. Smalltalk, Racket and Haskell are guests with one short chapter each. Through the book grows Aimee, the reader's own AI memory, which searches notes and documents and answers questions about them.

The book is written in English. A German translation [follows later](#the-german-edition).

## Topics

The [table of contents](CONTENTS.md) lists every section. The names in the last column are the folders in `chapters/`.

| Part | Topic | Chapter |
|---|---|---|
| I | What a program is, reading errors, a new language every year | `first-program` |
| I | Variables, types, conditions, loops, input and output | `building-blocks` |
| I | Functions, scope, recursion, lists and maps, comprehensions | `functions-and-lists` |
| I | Reading the syntax of any language | `reading-code` |
| I | AI as a tutor, and how to check it | `ai-as-tutor` |
| I | Bits, flags, overflow, floating point, Unicode, date and time | `numbers-and-text` |
| I | Files, exceptions, error values, names that warn of errors, safe replacing | `files-and-errors` |
| I | Stack and heap, memory errors in C, ownership in Rust, garbage collection | `memory` |
| I | Arrays, linked lists, stacks, queues, priority queues, hash tables, sets, search trees, graphs | `data-structures` |
| I | Type systems, type inference, generics, null and the "billion dollar mistake", `maybe` | `types` |
| I | Running time, searching and sorting, dynamic programming, ranking | `algorithms` |
| I | Entropy, compression, ZIP, checksums, error correction | `information` |
| I | Imperative, procedural, object-oriented and functional style | `styles` |
| I | SQL and Prolog: declarative and logic programming | `declarative` |
| I | Unit and integration tests, test doubles, counter-checks, code coverage | `first-tests` |
| I | Git: commits, branches, conflicts, `bisect`, `stash`, `rebase`, remotes, pull requests | `versions` |
| II | Parser, syntax tree, interpreter, Turing completeness | `query-language` |
| II | Lisp, Scheme and Racket: code as data, macros | `racket` |
| II | Compiler, bytecode, JIT, linker, build tools | `source-to-machine` |
| II | Profiler, caches, one language calling another | `faster` |
| II | Smalltalk: messages, virtual machine, image, test-driven development | `smalltalk` |
| II | Processes, virtual memory, system calls, file descriptors, signals, file permissions | `operating-system` |
| II | Scheduler, threads, races, locks, channels, async, "let it crash" in Elixir | `concurrency` |
| II | Haskell: pure functions, lazy evaluation, property-based tests | `haskell` |
| II | TCP, HTTP, TLS, JSON, design of interfaces | `networking` |
| II | Relational databases, transactions and isolation, indexes, object-relational mappers, NoSQL | `databases` |
| II | Web pages, forms, templates, same-origin policy and CORS, accessibility | `web-application` |
| II | Login, sessions, OAuth 2.0 and OpenID Connect, attacks on web applications | `login` |
| II | Usability: signifiers, modes, undo, response times, tests with people | `usability` |
| II | Clean Code and its critics, human readable code, naming, refactoring | `clean-code` |
| II | Coding with an AI, invented packages, the move of Bun to Rust | `coding-with-ai` |
| II | Coupling and cohesion, contracts, state machines | `design` |
| II | Reasoning about programs: conditions, loop invariants, why a loop ends | `reasoning` |
| II | SRP, OCP, LSP, ISP and DIP, one by one | `solid` |
| II | Twelve design patterns | `design-patterns` |
| II | Layers, hexagons, events, domain-driven design, decision records, answers instead of data | `architecture` |
| II | CAP, consensus, eventual consistency, idempotence, queues, cache invalidation | `distributed-systems` |
| II | Model checking: states and steps, safety and liveness, TLA+ | `model-checking` |
| II | Debugger, logs, fuzzing, regression tests | `debugging` |
| II | Choosing libraries, licenses, supply chain, legacy code, open source | `other-peoples-code` |
| II | Threat model, access control, passwords, encryption, signatures | `secure-programs` |
| II | Machine-checked proofs: Dafny, a look at Lean, CompCert and seL4, proofs by an AI | `machine-proofs` |
| II | Working in teams, user stories, Scrum and Kanban, stable and maintainable programs | `teams` |
| II | How we got here: from cables and punched cards to AI, Fortran, COBOL and BASIC to read | `history` |
| III | From an idea to a small first version | `scoping` |
| III | Tokens, training, context, probability, limits and bias of a language model | `understanding-ai` |
| III | Embeddings, vector search, deleting for real | `semantic-search` |
| III | Answers with sources (RAG), local and rented models | `answers-with-sources` |
| III | Agents, tools, permissions, sandbox, MCP | `ai-agents` |
| III | Images and containers | `containers` |
| III | Rented computers and services, tunnel and VPN to your own computer, cost, choice of provider | `cloud` |
| III | Continuous delivery, tests of the merge result, infrastructure as code, feature flags, rollback | `delivery` |
| III | Logs, metrics, alarms, backups, postmortems, famous failures, and Apollo 11 | `operations` |
| III | A project of your own from idea to users | `one-weekend` |

Terms from all chapters, in English and German, are in `glossary`.

## State

- The [table of contents](CONTENTS.md) and the single chapters of the [book plan](prompts/plan.md) say what the book contains. The table of contents is approved, with nine chapters that Ralf asked for or chose later: `reading-code`, `teams`, `information`, `usability`, `history`, `reasoning`, `model-checking`, `machine-proofs` and `login`. Section 3 of the plan separates what is decided, proposed and open.
- All 54 chapters and the glossary are written in English. The PDF has about 1,070 pages. ["Your first program"](chapters/first-program/content/first-program.md) is approved as the model for the others. A second reader, an AI like the author of the draft, read the first 47 chapters again. The quotes and facts of the first version were compared with the original sources, those of later chapters when they were written. On 31 December 2026, four reviewers, AIs too, read all chapters, and at Ralf's wish all points of their report went into the book. Ralf is reading the book now. The German translation starts after that, with Ralf's corrections in it. Its first files, those of the glossary, were taken out again on 31 December 2026 and are in the Git history.
- The framework is ready: build, checks, prompts and glossary. Structure and many ideas come from the [Security Book](https://github.com/rbe/security-book), to which the chapters refer. Its German translation follows later as well.
- All programs of the book are also in [software-development-examples](https://github.com/rbe/software-development-examples), one folder per chapter, and GitHub tests them there on Linux, macOS and Windows. [Change a chapter or a program](#change-a-chapter-or-a-program) and the sections after it say how this works.
- Places marked `[CHECK: ...]` in the chapters are not confirmed yet. `make open-marks` lists them. In the English edition, they wait for three stories from Ralf: one in "Your first program" and two in the chapter on history.
- Before the book is published, some points need a decision, among them the name Aimee and a license for the text. The list is at the end of section 3 of the plan.

## Change a chapter or a program

Two repositories belong to the book. This one is the source of everything. [software-development-examples](https://github.com/rbe/software-development-examples) holds the programs of all chapters, and it is generated: a change made there is lost with the next export. GitHub tests the programs there.

The whole way of a change, with chapter `memory` as the example:

1. Clone both repositories side by side. In this one, make a branch from the current `main`.
2. Change the text in `chapters/memory/content/memory.md` and the programs in `chapters/memory/code/`. A block in the text with `{file=NAME}` is an exact excerpt of `code/NAME`, so change both.
3. Aimee grows from chapter to chapter, and each chapter has its own copy of the code. Look for the same lines in the later chapters: `grep -rl "SOME LINE" chapters/*/code`.
4. Change `code/test.py` if the chapter now promises something else.
5. Update the docs and prompts. [`CLAUDE.md`](CLAUDE.md) lists the files to go through.
6. Run `make diagrams glossary check`, then [build the book](#build-the-book) and look at the pages you changed.
7. [Run the tests](#run-the-tests) of the chapter. Afterwards, correct its box "Tested with" if it no longer says what was tried.
8. Commit, push the branch and open a pull request. It shows no checks, because GitHub runs nothing for this repository.
9. If programs changed, [export them](#export-the-programs). That gives a second pull request, in `software-development-examples`, where [GitHub tests them](#what-github-tests). When it is green, merge the two right after each other.

For a chapter that does not exist yet, start with [A new chapter](#a-new-chapter).

## Build the book

You need only `make` and [Podman](https://podman.io). All other tools (pandoc, XeLaTeX, `rsvg-convert`, Python, fonts) are in a container image that `Containerfile` describes. On macOS and Windows, Podman needs a running Linux machine: `podman machine init` once, then `podman machine start`.

The first call builds the image. That takes some minutes and about 1 GB. After that, the build works without a network.

```console
$ make            # the book as HTML, Word, LibreOffice and PDF in build/, and one PDF per part
$ make pdf        # only one format
$ make parts      # one PDF per part, each with a glossary of its terms
$ make check      # check chapters, contents, translations, sources, images and generated files
$ make status     # which chapters are not translated yet, or behind
$ make open-marks # show open marks
$ make diagrams   # redraw the figures
$ make glossary   # rebuild the glossary
$ make test LABEL=memory  # run the tests of a chapter
$ make code       # generate the programs of all chapters in build/code/
$ make export EXAMPLES=../software-development-examples  # the same, and update your clone
$ make image      # only build the image
$ make help       # all targets
$ make -j4        # everything, four files at the same time
```

`make release` stops as long as marks are open.

The line `LANGS` in the `Makefile` says which editions are built. With `en de`, `make en` and `make de` build one edition each, and `make release` also stops at translations that are missing or behind.

The image is based on Ubuntu 26.04 LTS with the normal packages of this version. So the versions of pandoc and LaTeX stay the same, and Ubuntu only delivers fixes. To get them, delete the image and run `make image`. After every change to `Containerfile`, `make` builds a new image. `podman images` shows old images, `podman rmi` deletes them.

With `make RUN=`, the tools installed on your machine are used instead.

## Run the tests

Each chapter with programs has a `code/test.py`. It runs the programs in a temporary folder and compares the results with what the chapter prints. `make check` does not start it, it only compares the text with the files.

```console
$ make test LABEL=memory                 # one chapter
$ make test LABEL="memory types"         # several
$ make test                              # all of them, which takes about half an hour
$ make test LABEL=memory RUN=            # with the tools of your own machine
```

Every line begins with `ok`, or with `FAILED` or `FAIL`, followed by what was expected and what came instead. At the end stand the chapters that failed, and those that were skipped, because a tool is missing. The test names the tool.

The tests run in an image of their own, from `tools/lab/`. It has Ubuntu 26.04 with nearly all languages of the book, and the first `make test` builds it. Many chapters fetch libraries, so this needs a network. Behind a proxy, `PODMAN_OPTIONS` passes further options to the container, for example a certificate of your own. The image skips what it has no tools for: the containers in `containers`, `cloud`, `delivery` and `operations`, the chapters `smalltalk` and `machine-proofs`, and the models in TLA+ in `model-checking`. They run where Podman, Pharo, Dafny, Lean or TLA+ is installed, and [on GitHub](#what-github-tests).

With `RUN=`, use Python 3.14, because some results depend on its version. On Windows without `make`, go to the folder `code/` of the chapter and run `python test.py`.

How to write a test, and what to do where Linux, macOS and Windows differ, is in [`prompts/aimee.md`](prompts/aimee.md#where-the-code-is).

## Export the programs

`make code` generates the programs of all chapters in `build/code/` and changes nothing else: the folders `code/`, the `collection/` and the files in `tools/examples/`. `make export` does the same and then makes your clone of `software-development-examples` equal to it. Make a branch there first:

```console
$ git -C ../software-development-examples switch main
$ git -C ../software-development-examples pull
$ git -C ../software-development-examples switch -c my-change
$ make export EXAMPLES=../software-development-examples
```

A file that left the book leaves the clone too, so there is nothing to delete by hand. At the end stands a list of what is different. An empty list means that the repository is up to date already. Otherwise look through the list, then commit it, push the branch and open a pull request that links the one of the book.

- The target stops if the folder is not a clone of that repository or has changes that are not committed. It commits nothing itself.
- If a program changes again during the review, export again after committing what is there.
- Merge both pull requests right after each other. The book links its programs to `main` of `software-development-examples`, and until both are merged, the link to a new file leads nowhere.
- The README, the license, the workflow and `systems.py` over there are generated as well, from [`tools/examples/`](tools/examples/). The table of chapters is made from the titles and from the first line of each `test.py`.

## What GitHub tests

The [workflow](tools/examples/.github/workflows/test.yml) runs in software-development-examples: for every pull request, after every push to `main`, and by hand for any branch, with "Run workflow" on [its page](https://github.com/rbe/software-development-examples/actions/workflows/test.yml). A complete run takes about half an hour, because few machines with macOS are free.

| Job | Runs on | Tests |
|---|---|---|
| `test` | Linux, macOS, Windows | all chapters, in four parts |
| `tools` | Linux | `cloud`, `delivery`, `operations`, `haskell`, `smalltalk`, `model-checking` and `machine-proofs`, with tools that the machines of GitHub lack |
| `tools-elsewhere` | macOS, Windows | `haskell`, `smalltalk`, `model-checking` and `machine-proofs` |
| `wsl` | Ubuntu under WSL on Windows | `containers`, `cloud`, `delivery`, `operations`, and the chapters with C or other steps for Linux |

What is left out:

- `containers`, `cloud`, `delivery` and `operations` need Linux. On Windows they run under WSL, on macOS not at all, because the machines of GitHub cannot start the Linux that Podman needs there.
- Single steps that a system cannot do, such as C programs on Windows without WSL. The log says `left out:` with the reason, and the box "Tested with" of the chapter names the larger ones.
- Everything that is no program: installing by hand, windows and pages, real servers and rented services. The boxes say that too.

A skipped chapter turns the job red, unless another job tests it or it needs Linux.

## When a job is red

On GitHub, open the job and look for `FAILED`, `FAIL` or `skipped`. The last lines name the chapters.

| What is red | What to do |
|---|---|
| `make check` | Each line names a file and what is wrong with it. For a figure or a glossary that is out of date, run `make diagrams glossary`. Change the source of a generated file, never the file |
| The build stops at a reference | The label does not exist or fits several places. [Order, parts and numbers](#order-parts-and-numbers) shows how labels work |
| `make test` | Look for `FAILED` or `FAIL`. If the program is wrong, correct it, and the text with it. If the test is wrong, correct the test. Then run the whole test of the chapter again |
| `make export` | It names the reason: no folder, the wrong one, or changes in the clone that are not committed. Commit them or throw them away, then export again |
| A job without any steps, and the message "The job was not acquired by Runner" | GitHub had no free machine, mostly with macOS. Press "Re-run failed jobs" |
| `FAILED` with `expected` and `found`, only on your branch | The program, the test or the text is wrong. Correct it here, run the test of this chapter, and [export](#export-the-programs) again |
| The same, but only on macOS or Windows | A reader there would see it too. Correct the program, or say in the chapter what is different. Leave a step out only if the system cannot do it |
| The same, also on `main`, or in a chapter that you did not touch | Something outside has changed: Go, Rust, Pharo and the TLA+ tools come in their newest version. Start the workflow on `main` to compare, then correct the chapter and its box "Tested with" |
| A failure that is gone in the next run | The result depends on chance or time. Correct the test so that it checks only what the chapter promises. Do not just run it again |
| `-- LABEL skipped` | A tool is missing. The line above names it. Add it to the job in `tools/examples/.github/workflows/test.yml` |

A test that fails is never switched off to get a green result. If something cannot be checked, the box "Tested with" of the chapter says so.

## Structure

Everything that belongs to a chapter is in one folder. This is what chapter `memory` looks like once it is translated:

```text
chapters/memory/
├── content/memory.md              English text with exercise, review questions and sources
├── content/memory.de.md           German text
├── code/                          programs, and test.py that proves them
├── images/                        figures: stack-and-heap.svg and stack-and-heap.de.svg
└── scripts/
    ├── diagrams.py                draws the figures of this chapter
    └── diagrams.de.txt            the German words in them
```

| Path | Content |
|---|---|
| `CONTENTS.md` | Table of contents: parts, chapters with German titles, sections |
| `chapters/` | The chapters, one folder each |
| `chapters/order.txt` | The parts of the book, and the written chapters in order |
| `collection/` | The invented notes that Aimee searches in the book, with questions and known answers |
| `metadata*.yaml` | Titles of both editions, and settings for the formats |
| `Containerfile` | The image with all tools for the build |
| `CLAUDE.md` | Rules for everybody who changes the book, above all: update docs and prompts with every change |
| `ROADMAP.md` | Ideas for more topics, not part of the book |
| `prompts/` | The prompts the book is made with, the book plan `plan.md`, and `aimee.md`, which says how the code of the chapters fits together |
| `tools/` | What all chapters share: filter, style templates, drawing helper `svg.py`, checks `check.py` and `translation.py`, `code.py` for the programs, `examples/` with the files that only their repository has, such as its tests for GitHub, `odt.py` for table borders, and `lab/` with the machine for testing the programs |

### A new chapter

1. Write the prompt `prompts/chapters/LABEL.md`. The template is in step 3 of [`prompts/book.md`](prompts/book.md).
2. Write the text in `chapters/LABEL/content/LABEL.md`, with `scripts/diagrams.py` and the folder `images/` where needed.
3. Add `LABEL` to `chapters/order.txt` under its part.
4. Add new terms to `chapters/glossary/scripts/glossary.txt`, with their German names.
5. If the sections differ from `CONTENTS.md`, change it there. Add the chapter to `prompts/plan.md`, there also to the table of required items, and to the table of topics above.
6. Run `make diagrams glossary check`, then `make`.

### The German edition

There are no German texts yet, only German titles and terms. ["Two editions" in `prompts/book.md`](prompts/book.md#two-editions) says why and until when, and [step 4](prompts/book.md#step-4-the-german-edition) has the rules.

1. For the first chapter, set `LANGS := en de` in the `Makefile`, and write `intro.de.md` and `self-test.de.md` for the glossary. Without them, `make glossary` builds only the English one.
2. Write the text in `content/LABEL.de.md`. Headings name the English label: `## Wert und Verweis {#value-and-reference}`. Programs stay the same.
3. Put the German words of the figures into `scripts/diagrams.de.txt`, one `English = German` per line.
4. Add the German explanations to `glossary.txt`.
5. Run `make diagrams glossary`, then `make translated CHAPTER=LABEL`. This notes in the German file which English version it follows.

Later updates follow the same order: first the English chapter, then the translation. When the English chapter has changed, `make status` reports the German one as behind and names the command that shows the change. As long as a chapter is not translated, the German edition shows the English text with a note.

### Order, parts and numbers

There are no numbers in the texts. The build counts, and turns every reference into a link:

| In the text | In the book |
|---|---|
| `chapter @memory`, `Kapitel @memory` | number of the chapter in `chapters/memory/` |
| `section @value-and-reference` | number of the section with the English heading "Value and reference" |
| `figure @stack-and-heap` | number of the figure `stack-and-heap.svg` |
| `[the next section](#some-heading)`, `[the last chapter](#chapter-memory)` | the same words, as a link |

Sources, terms, parts of an exercise and names of programs become links by themselves. The table in [`prompts/book.md`](prompts/book.md), "Every reference is a link", shows all of them.

To move a chapter, move its line in `order.txt` and its entries in `CONTENTS.md` and `prompts/plan.md`, then run `make diagrams`, because figures can show chapter numbers. `make check` reminds you. The build stops at an unknown or ambiguous reference.

Two groups of files are generated and never changed by hand:

- Figures: change `scripts/diagrams.py` or `scripts/diagrams.de.txt` in the chapter, then run `make diagrams`.
- The glossary: change `chapters/glossary/scripts/glossary.txt`, then run `make glossary`. The script checks that the terms match the chapters.
