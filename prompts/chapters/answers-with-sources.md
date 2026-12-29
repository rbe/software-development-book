# Retrieval (RAG): answers with sources

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can have a language model answer from your own documents, and measure how often the answer is right and backed by a source.
- **Prerequisites:** chapters @query-language, @semantic-search and @secure-programs. Start with your state from chapter @semantic-search, without its folder `parts/`, and with its two servers running. You also need the language model from chapter @understanding-ai: a file of 2.5 GB and about 4 GB of free memory.
- **Why it matters:** Alone: a tool that knows your documents and keeps them at home. With AI: a source makes an answer checkable, and you see what it does not prove.
- **Languages:** Go leads. Python for the evaluation (`clients/judge.py`).
- **Aimee:** before: finds five notes for a whole question. After: `POST /ask` and the page `/question` answer in one sentence with note and quote, or "I don't know". The model writes queries with dates, which the parser checks. Questions are counted, not stored.
- **Security Book:** `what-others-know`: what to leave out of a question to a machine, in the section on calling a model. `untrusted-input`: prompt injection and its relatives, in the section on planted instructions.
- **Box "Tested with":** Ubuntu 26.04 LTS, Go, Python, llama.cpp 8681, Qwen3 4B Instruct 2507, 29 December 2026. Rented services only from their documentation. Not run: macOS, Windows.

## Opening scene
Henrike wants to lend the disk in the drawer and asks Aimee whether the photos are safe. The answer is a friendly, wrong yes, with a true quote below it. The section on sources and the summary return to it.

## Outline and content
- Who says so? Why an answer needs a source
  The scene with a real answer. The goals from chapter @scoping.
- Call a model from your program
  One request by hand, the interface `core.Model`, the package `chat`. Three settings for a rented model, a table of what differs elsewhere, and what is sent to whom.
- System prompt and structured output
  Rules ask, the form is enforced. Two surprises: spaces, and the order of the fields.
- Retrieval: hand it the right pieces
  The figure. Five notes. The model writes a query with a date, and the parser refuses nonsense; measured with and without.
- Retrieval or fine-tuning?
  A table, and one study.
- Name the source, and allow "I don't know"
  Ordinary code checks number and quote. What a source does not prove.
- Prompt injection: planted instructions
  Short, because chapter @ai-agents explains the attack: what a planted note can do to an answer, and no links from the model.
- Measure the answers
  Search, source, content and honesty counted separately. Where the program that counts is wrong. Fresh questions. Five models.
- When the service is down or gets expensive
  What remains without the model, a time limit of its own, tokens and a limit for each day.
- Exercise: a note that gives orders

## Figures
- `answer-path.svg`: where the model sits and where ordinary code checks, because the responsibility lies in between. Caption: "Yellow writes, green decides. The model never has the last word."

## Exercise
- Part A: the most that a planted note can do (30 minutes)
- Part B: take the escaping away (15 minutes)
- Part C: ten questions of your own (30 minutes)
- Part D: a second form of request (30 minutes)

## Take care
- No service is recommended. A local model is the default, and nothing is sent without `AIMEE_CHAT`.
- The rules were changed while looking at `known.tsv`. `fresh.tsv` was written before and used at the end.
- The count of `judge.py` and our own reading disagree. Report both.
- The goal of 15 seconds holds only on a quiet machine: 14 seconds at the longest, 16 in another run.
- Prices in the text are made up and marked so.

## New terms
retrieval-augmented generation (Abrufgestützte Erzeugung), system prompt (Systemprompt), structured output (Strukturierte Ausgabe), answer evaluation (Bewertung)

## Sources
- llama.cpp, README of `llama-server`, sections on `/v1/chat/completions` and `/v1/messages`, <https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md>
- Google, Gemini API, "OpenAI compatibility", <https://ai.google.dev/gemini-api/docs/openai>
- OpenAI, "Migrate to the Responses API", <https://developers.openai.com/api/docs/guides/migrate-to-responses>
- OpenAI, parameters of chat completions and of Responses, read in the source text of the official library for Python, <https://github.com/openai/openai-python>
- Anthropic, "Structured outputs", <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>, and the parameters of Messages in the official library for Python, <https://github.com/anthropics/anthropic-sdk-python>
- Patrick Lewis and others: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", 2020, <https://arxiv.org/abs/2005.11401>
- Oded Ovadia, Menachem Brief, Moshik Mishaeli, Oren Elisha: "Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs", 2023, <https://arxiv.org/abs/2312.05934>
- Nelson F. Liu, Tianyi Zhang, Percy Liang: "Evaluating Verifiability in Generative Search Engines", 2023, <https://arxiv.org/abs/2304.09848>
- OWASP Gen AI Security Project: "LLM01:2026 Prompt Injection", <https://genai.owasp.org/llm2026/llm012026-prompt-injection/>
- Lianmin Zheng and others: "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023, <https://arxiv.org/abs/2306.05685>
