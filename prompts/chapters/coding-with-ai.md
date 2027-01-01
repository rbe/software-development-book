# Coding with AI

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can have an AI write a function and prove yourself that it is right.
- **Prerequisites:** chapters @ai-as-tutor, @first-tests, @versions and @clean-code, and your folder `aimee` with the Go module from chapter @query-language. An AI assistant of your choice is useful. Without one, you work with the answers printed here.
- **Why it matters:** Alone: you get done what would otherwise need a second person. With AI: a precise request and a check replace hoping.
- **Languages:** Go leads, for the importers. One small task in Python, Go and Rust shows which faults each compiler reports.
- **Aimee:** before: the module of @query-language. After: package `importer` for `.md`, `.csv` and `.ics`, and `cmd/aimee-import`, which the exercise completes.
- **People:** Andrej Karpathy.
- **Security Book:** `own-scripts`: code from others, and package names that an AI invented. In the section on the review.
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS. The code by the AI is real, with name and date: from small local models, and one answer of `claude-sonnet-5-6` on 31 December 2026. No other rented service. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
The book club has moved into a calendar app. One vague sentence brings 134 lines that never ran, and a package that does not exist. The summary returns to the club.

## Outline and content
- Four minutes, 134 lines: who checks them?
  The vague request. "iCalendar is essentially a CSV". Two models, two invented packages. Code generation, old and new.
- Specification: say exactly what you want
  Goal, material, acceptance. Acceptance criterion. The type `Note`, front matter, seven rules.
- Tests as a contract
  Tests before the answer, some kept back. The 0 that means "not found". A function that refuses everything passes the tests for refusal. Tests by the AI.
  - What about tests written by the AI?
- Small steps, small commits
  A second round changes nothing that matters. `splitFrontMatter` is right at the first attempt. A branch, a commit for each part. `entry` and the single quote.
- Review what you did not write
  Six points in a fixed order. The CSV answer goes the wrong way (without its last fault in code). Invented packages, with a study.
  - Packages that do not exist
- What the compiler already rejects
  The same task in three languages. `20260514-05-14` compiles in Rust. A message silenced with `rune()`.
  - Do not silence the compiler
- When you write it yourself
  The answer that argues with itself. `unfold` in three lines. What to give away. Two studies on time. The alarm that the specification forgot. `Import`.
  - The gap in our own specification
  - The same request, a stronger model
  `requests/ics.txt` once more, to a large rented model: 16 seconds, compiles, knows the alarm that we forgot. One test is red, because the request contradicts itself about an event without a day. The checking moves from "does it compile?" to "did we say what we want?".
  - A million lines at once: the case of Bun
  Rules, a trial, and tests that existed before. 19 faults with all tests green, `debug_assert!`. Kelley's objection. Say who has an interest: Anthropic owns Bun and makes the model, Kelley makes Zig (Ralf, 29 December 2026).
- Exercise: the same function twice

## Figures
- `request-and-check.svg`: the cycle of request, result and check. Caption: "The AI sees the specification, the check does not see the AI. Under time pressure, people like to draw the arrow from "AI" straight to "Commit"."

## Exercise
- Part A: read before you run (10 minutes)
- Part B: write it yourself (25 minutes)
- Part C: have it written (25 minutes)
- Part D: bring the book club home (10 minutes)

## Take care
- The answers in `code/answers` and the requests in `code/requests` are word for word. Do not polish them. `test.py` compiles and runs them again.
- Models: Qwen3.5 4B (`ai/qwen3.5:4b-q4_K_M`) and Granite 4.1 8B (`ai/granite4.1:8b-q4_K_M`) from Docker Hub, llama.cpp b8681 from Ubuntu, temperature 0, seed 0, without thinking, at most 2200 tokens. There is no `ai/qwen2.5-coder` on Docker Hub.
- `answers/ics-sonnet.txt` is the answer of `claude-sonnet-5-6` (16 seconds, one answer without tools). `test.py` proves that it compiles, that `go vet` is silent and that only "no day" is red. Keep the contradiction in `requests/ics.txt`: the section lives on it. Say that the draft was written with a Claude model, and recommend none.
- Granite was asked only the vague question, and its answer is not in `answers`.
- Name no single product as the one to use. Say that the models are small, and give for the large one only what the one run showed.
- What is in Aimee from the model: `splitFrontMatter` without three dead lines, `unescape` with two repairs. The rest was written for the book.
- The 19 percent of METR are from early 2025, and METR itself calls the later data weak. Name both.
- Check the invented package names again before a release: somebody may have registered them. Do not tell readers to install them.

## New terms
specification (Spezifikation), acceptance criterion (Abnahmekriterium), code generation (Codeerzeugung), vibe coding (Vibe Coding)

## Sources
- Simon Willison: "Not all AI-assisted programming is vibe coding (but vibe coding rocks)", 19 March 2025, with the text by Andrej Karpathy, <https://simonwillison.net/2025/Mar/19/vibe-coding/>
- Joseph Spracklen and others: "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", 2024, version of March 2025, <https://arxiv.org/abs/2406.10279>
- Bernard Desruisseaux (editor): RFC 5545, "Internet Calendaring and Scheduling Core Object Specification (iCalendar)", September 2009, sections 3.1, 3.3.11 and 3.6.6, <https://www.rfc-editor.org/rfc/rfc5545>
- METR: "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity", 10 July 2025, <https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/>
- METR: "We are Changing our Developer Productivity Experiment Design", 24 February 2026, <https://metr.org/blog/2026-02-24-uplift-update/>
- Jarred Sumner: "Rewriting Bun in Rust", Bun Blog, 8 July 2026, <https://bun.com/blog/bun-in-rust>. The date of version 1.4.0 is from <https://registry.npmjs.org/bun>
- Andrew Kelley: "My Thoughts on the Bun Rust Rewrite", 9 July 2026, <https://andrewkelley.me/post/my-thoughts-bun-rust-rewrite.html>
