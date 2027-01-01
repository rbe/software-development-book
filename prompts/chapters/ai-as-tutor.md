# AI as your tutor

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can have an AI explain code and error messages to you, and find out whether the explanation is right.
- **Prerequisites:** chapter @functions-and-lists. You need your folder `aimee` with the finished `aimee.py` and with `shorten.py`. An AI assistant of your choice is useful, but you can do most of the chapter without one. Go and Rust are needed for [one section](#a-known-function-in-go-and-rust).
- **Why it matters:** Alone: an AI is the colleague at the next desk whom you do not have. With AI: telling a convincing explanation from a correct one is needed every day later, and is easiest to learn on ten lines of your own.
- **Languages:** Python leads. An AI translates the known function `shorten` to Go and Rust. The compilers find the first mistakes, two more calls find the others, and one in the Python original.
- **Aimee:** before and after: `aimee.py` from @functions-and-lists, unchanged and free of AI. The AI only explains it.
- **Security Book:** `what-others-know`: what happens to the things you type into an AI service. In the section on what you do not paste.
- **Box "Tested with":** programs, commands and outputs ran on Ubuntu 26.04 LTS (Python 3.14.4, Go 1.26.8, Rust 1.93.1). The answers of the AI are real, from four small local models, with name and date. No rented service. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
`find mother` does not find the note about the mother-in-law's soup recipe. A small model explains why, politely and wrongly. The summary returns to the soup.

## Outline and content
- A very confident wrong answer: hallucination
  SmolLM2 says that `clean_word("mother-in-law!")` gives `motherinlaw`. Two searches refute it. What an AI assistant is: it writes what fits, it runs nothing. Hallucination. Asking five times gives five wrong answers. A right result with a false reason (Qwen3 4B).
- Prompts: ask so that you learn something
  Prompt and context. `tasks.py` with and without its context. Which kind of answer to ask for. Three models ignored "do not write the corrected program". Why the readers still write the code themselves, with a study.
  - Why you still write the code yourself
- Let it explain code and error messages
  What code does and what it is for. A repair that works with an explanation that is wrong. `print` before the failing line. Change one thing at a time.
- Let it test you
  Three good questions, two wrong answers in the key. Python is the examiner.
- Check an explanation by experiment
  Claim, prediction, run, counter-check. Confirmed, refuted, not decided. Sycophancy: "Are you sure?" A known function in Go and Rust. An output in an answer is only text.
  - Do not ask it whether it is sure
  - A known function in Go and Rust
- What you do not paste
  Where a prompt goes, with a study. A table of what stays and what to send instead. Invented examples are the better question. Local models. Aimee stays free of AI.
- Exercise: three claims on trial
  See below.

## Figures
None, because the conversation and the experiment are the example.

## Exercise
- Part A: decide three real claims of small models about `aimee.py` (15 minutes)
- Part B: three claims about your own program, from an assistant or from memory (25 minutes)
- Part C: write `count_words` again without help (15 minutes)

## Take care
- The answers of the models are quoted word for word. Do not polish them. Line breaks were added, and three dots mark what is missing.
- Name no single AI product as the one to use. The models are named only as the origin of an answer.
- The models are small on purpose. Say that large ones are wrong less often, and do not state how often.
- In `shorten`, a length below 3 is a mistake in our own function. It is named here and not repaired.
- The Go output contains half of an `é`, a byte that is no valid UTF-8. @numbers-and-text explains it.
- The 17 percent come from one study with high school students and mathematics.
- `code/` holds `aimee.py` and `notes.txt` unchanged, the faulty `tasks.py`, and `shorten` in three languages. `test.py` also puts back the two mistakes of the AI translation.

## New terms
AI assistant (KI-Assistent), hallucination (Halluzination), prompt (Prompt), context (Kontext), sycophancy (Schmeichelei)

## Sources
- Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala, Edwin Zhang: "Why Language Models Hallucinate", 2025, <https://arxiv.org/abs/2509.04664>
- Hamsa Bastani, Osbert Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı, Rei Mariman: "Generative AI without guardrails can harm learning: Evidence from high school mathematics", Proceedings of the National Academy of Sciences 122 (26), 2025, abstract, <https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html>
- Mrinank Sharma and others: "Towards Understanding Sycophancy in Language Models", 2023, version of May 2025, <https://arxiv.org/abs/2310.13548>
- Jennifer King, Kevin Klyman, Emily Capstick, Tiffany Saade, Victoria Hsieh: "User Privacy and Large Language Models: An Analysis of Frontier Developers' Privacy Policies", 2025, <https://arxiv.org/abs/2509.05382>
