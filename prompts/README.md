# Prompts

The book is made with these prompts, and can be made again with them later. There are two kinds, the book plan, and a file on the code of Aimee:

| File | Content |
|---|---|
| [`book.md`](book.md) | The prompt for the whole book: Part A with rules, the two editions, the running example and links to the Security Book, then steps 1 to 7 from the plan to the final edit |
| [`chapters/LABEL.md`](chapters/) | One prompt for each written chapter except the glossary: learning goal, outline with content, figures, exercise, terms and sources |
| [`plan.md`](plan.md) | The book plan, the result of step 1 together with the [table of contents](../CONTENTS.md). Its section 3 separates decisions, proposals and open points |
| [`aimee.md`](aimee.md) | How the code of the chapters fits together: what one chapter hands to the next |

Only the current version of each prompt is here. Older ones are in the Git history.

## Write a chapter

This works best with a model that can write files and run commands, for example Claude Code:

```text
Read Part A and step 3 of prompts/book.md, then the entry for `first-program` in
prompts/plan.md and in CONTENTS.md, and write its chapter file and the chapter.
```

## Translate a chapter

After Ralf has read the whole English book:

```text
Read Part A and step 4 of prompts/book.md, then translate chapter `first-program`.
```

After a later change of an English chapter that is translated already:

```text
Read Part A and step 4 of prompts/book.md. Run `make status`, and carry the
changes of the English chapters over to the German ones.
```

## Keep them up to date

This is a general rule by Ralf: after every new idea or change, docs and prompts are updated. [`CLAUDE.md`](../CLAUDE.md) lists all files to go through. When the book changes, the matching prompt changes in the same pull request, so that it describes the result: what concerns one chapter goes into its file, everything else into `book.md`. `make check` reports when the learning goal, prerequisites, outline or sources in a chapter file no longer match the chapter, and when a chapter is missing in the list of required items in `plan.md` or under "Topics" in the README of the repository. Prompts for single changes and old versions are not added. Internal identifiers, links to sessions and email addresses do not belong here, because the repository may become public.
