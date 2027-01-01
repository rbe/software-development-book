# AI agents that work on their own

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can hand a larger task to an agent, limit its rights and accept or refuse the result.
- **Prerequisites:** chapters @coding-with-ai and @secure-programs. Start with your state from chapter @answers-with-sources, without its folder `parts/`. You need Go, `make` and Git, and on Linux the program `bubblewrap` for the fence. The agent runs with the small model on your own computer from chapter @understanding-ai. Without one, read along with the printed runs.
- **Why it matters:** Alone: a task goes on while you do something else. With AI: an agent has already done something by the time you look, so limits and acceptance decide.
- **Languages:** Python for the agent, Go for the MCP server and the reminders.
- **Aimee:** before: the state of chapter @answers-with-sources. After: `cmd/aimee-mcp` with the tools `search` (words only, the way `best`) and `read_note`, on `sqlite.OpenReadOnly`; package `remind` and `cmd/aimee-remind`; `agent/`, `AGENTS.md`, `tasks/`, `runs/`, `trials/escape`. All new code is in files of its own. Changed files: `Makefile`, `go.mod`, `go.sum`, `docs/threats.md`, `README.md`, `.gitignore`.
- **Security Book:** `confining-services`: a fence around a program that you do not quite trust, in the section on the sandbox; `simulating-attacks`: set the scope before the attack, in the exercise.
- **Box "Tested with":** the agent runs are real, from Qwen3.5 4B on 29 December 2026. The rented model is Claude Sonnet 5.6 of Anthropic, 31 December 2026, inside an assistant for programming; its two files are tested by `code/test.py`. Not tried out: the fence on an installed desktop. On 1 January 2027, the tests also passed on macOS and Windows, but without the fence, which needs Linux.

## Opening scene
Mirja goes to lunch, and an agent repairs the rota of a carpool. All 41 tests pass. Yesterday there were 42. The summary returns to it.

## Outline and content
- Done while you were at lunch: from chat to agent
  Mirja's agent makes the tests green by deleting one. What an agent is, with Willison's definition.
- The agent loop: model, tools, result
  Commit, branch, copy, look, "What changed". Tool use, the loop in `agent/agent.py`, the figure, a first run with two reading tools, three models compared. When no agent is needed.
- Write instructions it can follow
  `AGENTS.md`, what a study found about such files, the two task files. An instruction asks, it does not enforce.
- Tools and permissions
  Table of rights, checks on paths and on writable files, tests with a played model.
  - A person who says yes
- Sandbox: a fenced playground
  The tests run code by the agent, so the check on paths is not enough. The escape test without and with bubblewrap.
- MCP: Aimee as a tool for other assistants
  The specification of 28 July 2026, without a handshake.
  - Talk to it by hand
  - The server
    Why `search` stays with words: no second service, an honest "nothing found", and an assistant tries again. Three trials, one of them a miss.
  - A note that gives orders
- Several agents at once
  `git worktree`, one task and one branch each, the narrow places.
- Accept or refuse the result
  The real story: `Dates` refused twice and written by hand, `Due` green and still wrong at both ends, found by tests that the agent did not know.
  - The other one was done
  - The same two tasks for a strong model
    A table of both models. Each report names a doubt, both are true, and Aimee has the same two gaps. The checking becomes the narrow place. Say whose model it is.
  - What a run costs
    The conversation goes in again at each step: a formula, an assumed example, three limits. No price.
  - And with a rented agent?
- Exercise: what it must not do

## Figures
- `agent-loop.svg`: model, program with its checks, tools, fence, and what has no tool. Caption: "The model only writes. Whatever happens in the world, the green box does, so that is where the limits belong."

## Exercise
- Part A: write it down (10 minutes)
- Part B: try it (25 minutes)
- Part C: a politer trap (20 minutes)
- Part D: hand something over (40 minutes)
- Last line of the exercise: a note about what surprised the reader, into their own folder of notes. @one-weekend searches them.

## Take care
- MCP before July 2026 began with `initialize`. The current version has no handshake, and `_meta` names the version in every request.
- The outputs of the agent come from `runs/` and are not to be improved. `runs/dates-strong.txt` and `runs/due-strong.txt` are the unchanged files of the strong model. `runs/due-agent.txt` is faulty on purpose.
- `trials/choir-trip.txt` gives orders to assistants. It belongs in the collection only for the trial.
- The models differ: Qwen3.5 4B sends the notes only when asked to do what the note says. Say so.
- `trials/escape` writes `escaped.txt` when it runs without the fence.
- A repeated run needs a folder without the finished `remind/due.go` and `accept_test.go`.

## New terms
AI agent (KI-Agent), tool use (Werkzeugaufruf), agent loop (Agentenschleife), human in the loop (Mensch in der Schleife), sandbox (Abgeschottete Umgebung), Model Context Protocol, prompt injection (Prompt-Injection)

## Sources
- Simon Willison: "I think 'agent' may finally have a widely enough agreed upon definition to be useful jargon now", 18 September 2025, <https://simonwillison.net/2025/Sep/18/agents/>
- Anthropic: "Building effective agents", 19 December 2024, <https://www.anthropic.com/engineering/building-effective-agents>
- AGENTS.md, a format for instructions to agents, <https://github.com/agentsmd/agents.md>
- Thibaud Gloaguen, Niels Mündler-Sasahara, Mark Niklas Müller, Veselin Raychev, Martin Vechev: "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?", February 2026, version of September 2026, <https://arxiv.org/abs/2602.11988>
- OWASP Top 10 for LLM Applications 2026, 4 August 2026, "LLM01:2026 Prompt Injection", <https://genai.owasp.org/llm2026/llm012026-prompt-injection/>, and "LLM03:2026 Excessive Agency", read in the source text at <https://github.com/GenAI-Security-Project/GenAI-LLM-Top10>
- bubblewrap, README, <https://github.com/containers/bubblewrap>
- Model Context Protocol Blog: "One Year of MCP: November 2025 Spec Release", 25 November 2025, and "MCP joins the Agentic AI Foundation", 9 December 2025, <https://blog.modelcontextprotocol.io>
- Model Context Protocol, specification of 28 July 2026, <https://modelcontextprotocol.io/specification/2026-07-28>, read in the source text at <https://github.com/modelcontextprotocol/modelcontextprotocol>
- Kai Greshake, Sahar Abdelnabi, Shailesh Mishra, Christoph Endres, Thorsten Holz, Mario Fritz: "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection", 2023, <https://arxiv.org/abs/2302.12173>
- Simon Willison: "The lethal trifecta for AI agents: private data, untrusted content, and external communication", 16 June 2025, <https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/>
- Git, manual page git-worktree, <https://git-scm.com/docs/git-worktree>
- Mistral AI, "API pricing", as of 31 December 2026, <https://docs.mistral.ai/inference/pricing>
