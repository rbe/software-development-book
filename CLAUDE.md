# Rules for work in this repository

For everybody who changes the book, people and AI alike. The full rules are in [`prompts/book.md`](prompts/book.md), Part A.

- **Always update docs and prompts after implementing a new idea or a change** (rule by Ralf, 29 December 2026). It belongs to the same pull request. Go through this list:
  - `CONTENTS.md`: titles, sections, order
  - `prompts/plan.md`: the entry of the chapter, people, required items, tools, and in section 3 the decisions with their date, later additions and open points
  - `prompts/chapters/LABEL.md`: outline, figures, exercise, terms, sources
  - `prompts/aimee.md`: what the chapter does with the code of Aimee
  - `prompts/book.md`: rules that hold for every chapter
  - `README.md`: table of topics, number of chapters, state, the way from a change to green tests, structure
  - `ROADMAP.md`: remove an idea that is now in the book
- **Every reference is a link** (rule by Ralf for all books, 30 December 2026): chapters, sections, figures, sources, terms, programs, the Security Book. Write `@label`, or `[the next section](#its-heading)`, never plain text. See "Every reference is a link" in `prompts/book.md`.
- **English first, then the translation** (rule by Ralf for both books, 31 December 2026): every change goes into `LABEL.md` first and is carried over to `LABEL.de.md` afterwards, never the other way round. Write no German files yet: ["Two editions" in `prompts/book.md`](prompts/book.md#two-editions) says until when.
- Compare with the chapter itself, not with memory. Then run `make diagrams glossary check`. The check finds differences in titles, sections, goals, terms and sources, and a chapter that is missing in the topics or the required items, but not a single topic that is missing there.
- Change programs only here, in `chapters/LABEL/code/`. The repository [software-development-examples](https://github.com/rbe/software-development-examples) is generated with `make export`. [Export the programs](README.md#export-the-programs) says how, and that both pull requests are merged right after each other.
- Figures and the glossary are generated too. Change their sources.
