# Retrieval (RAG): answers with sources

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can have a language model answer from your own documents, and measure how often the answer is right and backed by a source.
- **Prerequisites:** chapters @query-language, @semantic-search and @secure-programs. Start with your state from chapter @semantic-search, without its folder `parts/`, and with its two servers. You also need the language model from chapter @understanding-ai: a file of 2.5 GB and about 4 GB of free memory.
- **Why it matters:** Alone: a tool that knows your documents and keeps them at home. With AI: a source makes an answer checkable, and you see what it does not prove.
- **Languages:** Go leads. Python for the evaluation (`clients/judge.py`).
- **Aimee:** before: finds five notes for a whole question. After: `POST /ask` and the page `/question` answer in one sentence with note and quote, or "I don't know". The model writes queries with dates, which the parser checks. Questions are counted, not stored.
- **Security Book:** `what-others-know`: what to leave out of a question to a machine, in the section on calling a model. `untrusted-input`: prompt injection and its relatives, in the section on planted instructions.
- **Box "Tested with":** Ubuntu 26.04 LTS, Go, Python, llama.cpp 8681, Qwen3 4B Instruct 2507, 29 December 2026. No rented service was called; the request was compared with Mistral's client library 3.14.0. The page `/question` was tried in Chromium with a stand-in, 31 December 2026. On 1 January 2027, the tests also passed on macOS and Windows, with the same small programs.

## Opening scene
Henrike wants to lend the disk in the drawer and asks Aimee whether the photos are safe. The answer is a friendly, wrong yes, with a true quote below it. The section on sources and the summary return to it.

## Outline and content
- Who says so? Why an answer needs a source
  The scene with a real answer. The goals from chapter @scoping.
- Call a model from your program
  One request by hand, the interface `core.Model`, the package `chat`. Commit, branch, copy, look, "What changed". The rented model: address, name, key in a file, and five questions about privacy and cost. What ages (Mistral's answers, models, prices, names of panels, field names of three vendors) stands only in the section "State: December 2026".
  - One narrow door
  - If you rent the model
  - State: December 2026
- System prompt and structured output
  Rules ask, the form is enforced. Two surprises: spaces, and the order of the fields.
  - Two surprises
- Retrieval: hand it the right pieces
  The figure. Five notes. The model writes a query with a date, and the parser refuses nonsense; measured with and without.
  - The model writes a query
- Retrieval or fine-tuning?
  A table, and one study.
- Name the source, and allow "I don't know"
  Ordinary code checks number and quote. What a source does not prove.
  - What a source does not prove
- Prompt injection: planted instructions
  Short, because chapter @ai-agents explains the attack: what a planted note can do to an answer, and no links from the model.
- Measure the answers
  Search, source, content and honesty counted separately. Where the program that counts is wrong. Fresh questions. Five models.
  - Now read them
  - Questions that the prompt has never seen
  - Which model?
- When the service is down or gets expensive
  What remains without the model, a time limit of its own, tokens and a limit for each day.
  - Ten seconds were too few
  - What the page shows meanwhile
    `/question/found` brings the notes at once, a small script shows them. They come from `core.Fitting`, which also chooses for the model, so there is one rule. Only a query with a date can change the list later. Why Aimee does not stream: it checks the draft first.
  - What does it cost?
- Exercise: fool Aimee with a note

## Figures
- `answer-path.svg`: where the model sits and where ordinary code checks, because the responsibility lies in between. Caption: "Yellow writes, green decides. The model never has the last word."

## Exercise
- Part A: the most that a planted note can do (30 minutes)
- Part B: take the escaping away (15 minutes)
- Part C: ten questions of your own (30 minutes)
- Part D: a second form of request (30 minutes)
- Last line of the exercise: a note about what surprised the reader, into their own folder of notes. @one-weekend searches them.

## Take care
- Mistral is the rented service that the book shows (decision of 29 December 2026). No praise and no comparison with others. The local model stays the default and the way without an account, and nothing is sent without `AIMEE_CHAT`.
- No answer and no measurement of Mistral, as long as nobody has run it. Before every release, look up its models, prices and terms again.
- The rules were changed while looking at `known.tsv`. `fresh.tsv` was written before and used at the end.
- The count of `judge.py` and our own reading disagree. Report both.
- The goal of 15 seconds holds only on a quiet machine: 14 seconds at the longest, 16 in another run.
- The cost per month is calculated from our token counts and Mistral's prices, and marked so.

## New terms
retrieval-augmented generation (Abrufgestützte Erzeugung), system prompt (Systemprompt), structured output (Strukturierte Ausgabe), answer evaluation (Bewertung), streaming (Streaming)

## Sources
- llama.cpp, README of `llama-server`, sections on `/v1/chat/completions` and `/v1/messages`, <https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md>
- Google, Gemini API, "OpenAI compatibility", <https://ai.google.dev/gemini-api/docs/openai>
- Mistral AI, client library for Python, version 3.14.0, <https://github.com/mistralai/client-python>, and "Chat", <https://docs.mistral.ai/api/endpoint/chat>
- Mistral AI, terms of service for consumers, in the European Economic Area, 8 October 2026, <https://legal.mistral.ai/terms/eu-consumers-terms-of-service/>, and outside of it, 12 October 2026, <https://legal.mistral.ai/terms/row-consumer-terms/>
- Mistral AI, "Regional inference", <https://docs.mistral.ai/inference/regional-inference>, and "Where do you store my data or my Organization's data?", <https://help.mistral.ai/en/articles/347629-where-do-you-store-my-data-or-my-organization-s-data>
- Mistral AI, "Privacy Policy", 3 September 2026, <https://legal.mistral.ai/terms/privacy-policy>, and "Zero data retention", <https://docs.mistral.ai/admin/monitor-comply/zero-data-retention>
- Mistral AI, "Commercial Terms of Service", 25 September 2026, sections 4.2 and 4.3, <https://legal.mistral.ai/terms/commercial-terms-of-service/>, and "Can I opt out of my input or output data being used for training?", <https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training>
- Mistral AI, documentation: "Subscription", <https://docs.mistral.ai/admin/billing-usage/subscriptions>, "Limits", <https://docs.mistral.ai/admin/billing-usage/limits>, and "API keys", <https://docs.mistral.ai/admin/identity-access/api-keys>
- Mistral AI, "API pricing", <https://docs.mistral.ai/inference/pricing>, "Models", <https://docs.mistral.ai/models>, and "Release notes", <https://docs.mistral.ai/resources/changelogs>
- OpenAI, "Migrate to the Responses API", <https://developers.openai.com/api/docs/guides/migrate-to-responses>
- OpenAI, parameters of chat completions and of Responses, read in the source text of the official library for Python, <https://github.com/openai/openai-python>
- Anthropic, "Structured outputs", <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>, and the parameters of Messages in the official library for Python, <https://github.com/anthropics/anthropic-sdk-python>
- Patrick Lewis and others: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", 2020, <https://arxiv.org/abs/2005.11401>
- Oded Ovadia, Menachem Brief, Moshik Mishaeli, Oren Elisha: "Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs", 2023, <https://arxiv.org/abs/2312.05934>
- Nelson F. Liu, Tianyi Zhang, Percy Liang: "Evaluating Verifiability in Generative Search Engines", 2023, <https://arxiv.org/abs/2304.09848>
- OWASP Gen AI Security Project: "LLM01:2026 Prompt Injection", <https://genai.owasp.org/llm2026/llm012026-prompt-injection/>
- Lianmin Zheng and others: "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023, <https://arxiv.org/abs/2306.05685>
