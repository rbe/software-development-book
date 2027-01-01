# Software architecture: arranging the whole

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can name common architectural patterns, choose one for a project and record the decision with its drawbacks.
- **Prerequisites:** chapters @design-patterns, @networking and @databases. You need Go, Python, Git and `make`.
- **Why it matters:** Alone: nobody shares the burden of an expensive decision, and nobody else remembers the reason. With AI: it builds any architecture; which one fits, and why, you decide and record.
- **Languages:** none leads, the drawing comes before the code. Examples from the service in Go, one small program in Python. Rust and Python are compared in how strictly they guard a border.
- **Aimee:** before: the state of @design-patterns without `parts/`. After: package `core` with all rules for notes and the ports, package `login` beside it, adapters outside, a test that guards the imports, three decision records in `docs/decisions/`. Same answers as before.
- **Security Book:** `online-shop`: answers instead of data, an identifier for each purpose. `planning-firewalls`: zones, separate what deserves different trust. Both in the section on privacy.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. Part D with two real answers of `claude-haiku-5-5`, 31 December 2026. No legal advice. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Sunniva's campsite: a new price for dogs takes Eskil four minutes, moving the bookings out of a spreadsheet takes the rest of March, and nobody remembers why it was a spreadsheet. The campsite returns in every section, and the reason at the end.

## Outline and content
- Expensive to change: what architecture is
  The scene. Architecture as what is expensive to take back, Fowler's sentence, architectural pattern.
- Hidden requirements: what nobody writes down
  ISO/IEC 25010 in one sentence, then six questions about a bad day, for the campsite and for Aimee.
- Client and server
  The model as an architecture: where the truth lives. A client cannot be trusted.
- Layers
  The usual order and its two costs.
- Ports and adapters (hexagonal architecture)
  Cockburn, Martin, the figure. What was in the wrong place, one port, one rule, one adapter.
  - Where Aimee broke the rule
  The reader builds the inside first: copies only `core` and the store in memory, and writes `Add` (20 minutes, `parts/your_turn.patch` empties it). Then commit, copy the rest, look, and "What changed".
  - A border that is guarded
  - What it costs
- Privacy by design: answers instead of data
  Explained in full here for the whole book. The login without the hash, the register of the campsite, pseudonyms and their limits, zones.
  - The first tool: ask a question
  - The second tool: a number for each purpose
  - What the border does not hold
- Monolith and microservices
  Lewis and Fowler, a measurement, Conway, Fowler's advice and the objection.
- Event-driven architecture
  Event against order, a small program in which the listener starts late, the invisible flow.
- Domain-driven design: speak the language of the subject
  Evans. The language of the campsite, three kinds of note, why similar types stay apart.
  - One word, two meanings
- Record the decision
  Nygard. Aimee's first record, what makes one useful.
- Exercise: take away the database

## Figures
- `architecture-patterns.svg`: pages, rules and database as layers, as ports and adapters, and as services. Caption: "The same Aimee, arranged three times. Compare the arrow at the blue box: on the left the rules need the database, in the middle the database follows the rules. Dashed lines go over a network."

## Exercise
- Part A: predict (5 minutes)
- Part B: exchange (25 minutes)
- Part C: record (20 minutes)
- Part D: a foreign plan (15 minutes). The hints use two real answers, whole in `parts/from-ai/`.

## Take care
- The test of the imports does not see SQL in a text. The chapter says so, and `test.py` looks for the words.
- Answers instead of data help against mistakes and stolen lists. They do not stop somebody who controls the process.
- Pseudonyms do not make data anonymous.
- The line number in the output of the test of the imports changes with `core/aimee_test.go`.
- After a change of `core/aimee.go`, make `parts/your_turn.patch` again.
- The times of `parts/calls` belong to the test machine. `test.py` does not check them.

## New terms
software architecture (Softwarearchitektur), architectural pattern (Architekturmuster), client-server model (Client-Server-Modell), layered architecture (Schichtenarchitektur), hexagonal architecture (Hexagonale Architektur), privacy by design (Datenschutz durch Technikgestaltung), answers instead of data (Antworten statt Daten), pseudonym, monolith, microservice, event-driven architecture (Ereignisgesteuerte Architektur), domain-driven design (Domänengetriebener Entwurf), ubiquitous language (Allgegenwärtige Sprache), bounded context (Abgegrenzter Kontext), architecture decision record (Architekturentscheidung)

## Sources
- Martin Fowler: "Who Needs an Architect?", IEEE Software, 2003, <https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf>
- arc42 Quality Model, "ISO/IEC 25010", with the nine characteristics of the edition of 2023, <https://quality.arc42.org/standards/iso-25010>
- Alistair Cockburn: "Hexagonal architecture", 4 September 2005, <https://alistair.cockburn.us/hexagonal-architecture/>
- Robert C. Martin: "The Clean Architecture", 13 August 2012, <https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html>
- Regulation (EU) 2016/679 (GDPR), article 25, <https://legislation.gov.uk/eur/2016/679/article/25/2016-04-27>
- OpenID Foundation: "OpenID Connect Core 1.0", definition of "Pairwise Pseudonymous Identifier", <https://openid.net/specs/openid-connect-core-1_0-29.txt>
- European Data Protection Board: summary of the Guidelines 01/2025 on pseudonymisation, February 2025, <https://edpb.europa.eu/system/files/2025-02/edpb_summary_202501_pseudonymisation_en.pdf>
- James Lewis and Martin Fowler: "Microservices", 25 March 2014, with the quote by Melvin Conway, <https://www.martinfowler.com/articles/microservices.html>
- Martin Fowler: "MonolithFirst", 3 June 2015, <https://martinfowler.com/bliki/MonolithFirst.html>
- Martin Fowler: "What do you mean by 'Event-Driven'?", 7 February 2017, <https://www.martinfowler.com/articles/201701-event-driven.html>
- Eric Evans: "Domain-Driven Design Reference", 2015, a summary of the patterns in the book "Domain-Driven Design", <https://domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf>
- Michael Nygard: "Documenting Architecture Decisions", 15 November 2011, <https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions>
