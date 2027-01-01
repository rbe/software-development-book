# One idea, one weekend

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you have built an idea of your own, published it and shown it to a person who uses it.
- **Prerequisites:** chapters @scoping to @operations, and the sheet with your own idea from chapter @scoping. An agent of your choice is useful. Without one, you write the program yourself and plan twice the time for it.
- **Why it matters:** Alone: having gone the whole way once takes the fear out of the next idea. With AI: it shows what you hand over and what you decide yourself.
- **Languages:** the reader's choice, with reasons. The worked example compares Python, Go and Rust and takes Go. One line of Uiua as a trial for the language of the year.
- **Aimee:** unchanged. It holds the reader's notes about the book and is asked before building, by command and through `aimee-mcp`. `code/` holds only the new program `bread`.
- **Security Book:** `risks`: weigh how often and how bad before deciding on protection, in the first section.
- **Provider:** none is named. Delivery to the server of chapter @cloud, tried out on the practice server.
- **Box "Tested with":** written by an AI assistant as an agent, delivered to the practice server. No person, no telephone, no real server. The hours are a plan, only the building was measured: a second agent (`claude-sonnet-5-6`, 31 December 2026) needed 167 seconds. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Anneli bakes for the Sunday market and calculates the steps backwards with a pencil. In the night in which the clocks change, the bread was an hour late. The summary returns to the pencil.

## Outline and content
- Friday evening: cut the idea down
  The sheet, the riskiest assumption, what stores nothing needs no protection.
  - Divide the hours before you begin
    The figure.
  - How careful do you have to be?
    Four risks: how often, how bad, what we do.
- Saturday morning: design
  - Choose the language with reasons
    Questions of this program to Python, Go and Rust. The trap with time zones in Python.
  - Three parts, three sheets of rules
  - Ask Aimee first
    Each chapter since @scoping has asked for one note. This is where they are used.
- Saturday: build with agents
  Tests from paper, the calculation, the calendar, the list of commits.
  - Less than three minutes
    A second agent builds the same program from the same rules: its log with times, our tests against it (plan and calendar green, three tests of the page red), and the questions that nobody had asked. Building shrinks to minutes, the other blocks stay.
- Sunday morning: check and deliver
  - The program that needed one more file
    The real fault: the time zones were loaded in the test file only.
  - What was missing, and what was too much
    A gap in the rules, a superfluous address, a wrong test. Two foreign programs read the file.
  - Deliver it
    A script in place of a pipeline, the proof from outside, the way back.
- Sunday afternoon: show it to somebody
  What to look for, and what to do with a new wish.
- What you decided yourself
  Two columns, and what is wrong with them in our case.
- Your language of the year
  Choose by the idea that you do not have yet.
  - One hour for each candidate
  - A plan for the year
- Exercise: your own weekend

## Figures
- `schedule.svg`: the 16 hours in blocks, because beginners underestimate checking and delivering. Caption: "The plan for 16 hours. Building gets four of them. Whoever plans twelve for it delivers on Monday, or never. With a strong agent, it takes minutes, and the other blocks stay."

## Exercise
- Part A: Friday (2 hours). It begins with ten minutes on a real device, a fixed step
- Part B: Saturday (7 hours)
- Part C: Sunday (7 hours)
- Part D: compare the result with the first sheet (30 minutes)

## Take care
- Say plainly that no human has tried the program. Do not invent a reaction.
- The hours are a plan. Do not turn them into a measurement. Only the 167 seconds in the log are one (the tool itself reported 152 seconds of work).
- We had no telephone and no Anneli. Say so.
- A calculation by the hands of the clock gives other results than one in real minutes, only in two nights of the year.
- The end is short and sober, without a list of all chapters.

## New terms
None. The chapter applies the known ones.

## Sources
- Python documentation, "datetime: Basic date and time types", notes on the operations of `datetime`, <https://docs.python.org/3/library/datetime.html>, read in the source text at <https://github.com/python/cpython>
- Python documentation, "http.server: HTTP servers", <https://docs.python.org/3/library/http.server.html>, read in the source text at <https://github.com/python/cpython>
- Bernard Desruisseaux (editor): RFC 5545, "Internet Calendaring and Scheduling Core Object Specification (iCalendar)", September 2009, section 3.3.5, <https://www.rfc-editor.org/rfc/rfc5545>
- Go, package `time/tzdata`, <https://pkg.go.dev/time/tzdata>, read in the source text at <https://github.com/golang/go>
- Erlang/OTP documentation, "OTP Design Principles", section "Supervision Trees", <https://www.erlang.org/doc/system/design_principles.html>, read in the source text at <https://github.com/erlang/otp>
- Zig, "Overview", <https://ziglang.org/learn/overview/>, read in the source text at <https://github.com/ziglang/www.ziglang.org>
- David Thrane Christiansen: "Functional Programming in Lean", introduction, <https://lean-lang.org/functional_programming_in_lean/>
- Uiua, README, <https://github.com/uiua-lang/uiua>
- Pat Eyler: "New Year, New Language", Linux Journal, 2 January 2003, <https://www.linuxjournal.com/node/6536>
