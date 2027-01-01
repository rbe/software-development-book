# Distributed systems: when a part is missing

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can predict what a distributed system does during an outage, and build it so that a repetition does no harm.
- **Prerequisites:** chapters @concurrency, @networking and @databases, and chapter @architecture. You need Go, Python, Rust and `make`.
- **Why it matters:** Alone: two devices of your own are already a distributed system, and nobody else clears up the conflicts. With AI: generated code often calls another computer like a function next door, so ask about the outage.
- **Languages:** Go leads, because `sync` is in Go. Python damages the connection, keeps copies and plays a queue. Rust delivers a change three times, to show that the protocol knows no language.
- **Aimee:** before: the state of "Software architecture: arranging the whole" without `parts/`. After: package `sync` with `sync/folder` and `sync/wire`, program `aimee-sync`, decision record 4. `aimeed` is unchanged and sees a note from another device as a new file.
- **People:** Robert Metcalfe and David Boggs, Leslie Lamport, Robert Shostak and Marshall Pease, Miguel Castro and Barbara Liskov, Jeffrey Dean and Sanjay Ghemawat.
- **Security Book:** `photos-gone`: a sync also spreads the deletion. In the section on replication.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS, with both devices as folders on one computer. The answer in part D comes from claude-haiku-5-5, 31 December 2026, and ran. Not two real computers. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Kaja and Ulf look after organs and change the same note, one in a train without reception, one in the workshop. Both are right. In the summary, a sentence joins the two notes.

## Outline and content
- Two laptops, one note: why the network changes everything
  The scene, distributed system, the eight fallacies as a table, the first exchange in two terminals.
  - Two devices on one computer
  - Your turn: which text knows more?
    The reader writes `Version.Includes` before copying, with `sync/version_test.go` as the given test (15 minutes).
  - Copy the rest
    Commit, branch, copy, `git diff --stat`, "What changed".
  - The first exchange
- Partial failure
  A lost request and a lost answer give the same message. Three results: worked, failed, nobody knows.
- Replication: copies that disagree
  A version per device, the two rules of the counter in two lines, the three results of a comparison, `merge`, the conflict as a trial with the figure.
  - Both are kept
  - Fifteen hundred good runs
  - A sync is no backup
- The CAP theorem, and what it does not say
  The strict terms, the idea of the proof with the two laptops, four wrong readings, the cash machine.
  - Choose C: let the majority decide
    Consensus on half a page: a table of majorities, two majorities always share a server, Raft by name, the price. No implementation.
- Eventual consistency
  The promise without a deadline, and what the program has to add.
- Retries and idempotence: repeat without harm
  `POST` twice makes two notes, `PUT` with a version one. A number for each order. Backoff with jitter.
  - Wait longer each time
- Caches and stale data
  `peek.py`: fresh, a copy that is out of date, a copy because nobody answers.
  - Cache invalidation: the other hard thing
    `kept.py`: an answer that was empty and stays wrong after a new note. A name made from the content instead, as in Git, and its price.
- Message queues
  A worker dies before it reports "done". At least once, at most once.
- Logical clocks: no common time
  `cp -u` with a clock that is ahead. Lamport, before and concurrent. The counter of the replication section gets its name.
  - And if a device lies?
    Byzantine faults, and why Aimee does not need protection from them.
- When one machine is enough
  The bill for our own code, and four questions.
- Exercise: cut the line

## Figures
- `sync.svg`: two devices on a line of time, with the interruption and the messages. Caption: "In the gray area, neither side does anything wrong. The conflict arises there, and nobody can see it before the connection is back."

## Exercise
- Part A: predict the meeting (20 minutes)
- Part B: twice (15 minutes)
- Part C: a phone in a drawer (15 minutes)
- Part D: ask about the outage (15 minutes): `trials/inbox.py` behind `trials/line.py`, and the unchanged answer of an AI in `trials/retry_ai.py`, which stores a note twice

## Take care
- Karlton's saying stands in full in @clean-code and here. Its origin is told only there.
- Two states with equal versions can have different texts (three devices, a deletion). So a state is the version and the ID. Without this, `TestABadLine` fails at seed 1582 of the first version.
- Write the note first and the journal second. The other way round, an old text looks like a new change after a crash.
- `trials/retry_ai.py` is an unchanged answer of a model. `test.py` tries it only where the library `requests` is there.
- `sync/version_test.go` is also in @other-peoples-code and @secure-programs.
- The numbers in the output (`train 4`) follow from the order of the commands. Replay all after a change.
- The 852 lines are `sync`, `sync/folder`, `sync/wire` and `cmd/aimee-sync` without tests. Count again after a change.
- Notes that were added in the browser have no file and are not exchanged. The README says so.
- Under the strict model of Gilbert and Lynch, nobody can tell a lost message from a slow one. So the text says "as long as messages arrive in time".

## New terms
distributed system (Verteiltes System), partial failure (Teilausfall), replication (Replikation), CAP theorem (CAP-Theorem), consensus (Konsens), eventual consistency (Letztendliche Konsistenz), idempotence (Idempotenz), exponential backoff (Wartezeit mit Zuwachs), cache (Zwischenspeicher), cache invalidation (Cache-Invalidierung), message queue (Nachrichtenwarteschlange), logical clock (Logische Uhr)

## Sources
- George Michaelson, APNIC blog: "21 years and counting of 'eight fallacies of distributed computing'", 8 December 2025, <https://blog.apnic.net/2025/12/08/21-years-and-counting-of-eight-fallacies-of-distributed-computing>
- Leslie Lamport: "Distribution", message to a bulletin board at DEC SRC, 28 May 1987, <https://www.microsoft.com/en-us/research/publication/distribution/>
- D. Stott Parker and others: "Detection of Mutual Inconsistency in Distributed Systems", IEEE Transactions on Software Engineering, May 1983, <https://www.cs.purdue.edu/homes/bb/cs542-16Spr/Parker_TSE83.pdf>
- Seth Gilbert, Nancy Lynch: "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services", 2002, <https://www.comp.nus.edu.sg/~gilbert/pubs/BrewersConjecture-SigAct.pdf>
- Eric Brewer: "CAP Twelve Years Later: How the 'Rules' Have Changed", IEEE Computer, 2012, <https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed>
- Martin Kleppmann: "A Critique of the CAP Theorem", 17 September 2015, <https://arxiv.org/pdf/1509.05393v1>
- Diego Ongaro, John Ousterhout: "In Search of an Understandable Consensus Algorithm (Extended Version)", 20 May 2014, <https://www.cs.princeton.edu/courses/archive/spring22/cos418/papers/raft.pdf>
- Werner Vogels: "Eventually Consistent - Revisited", December 2008, <https://www.allthingsdistributed.com/2008/12/eventually_consistent.html>
- RFC 9110, "HTTP Semantics", section 9.2.2, "Idempotent Methods", read in the source text at <https://github.com/httpwg/http-core>
- IETF, draft "The Idempotency-Key HTTP Header Field", version 09, 21 November 2026, <https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.html>
- Marc Brooker: "Exponential Backoff And Jitter", AWS Architecture Blog, 4 March 2015, <https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/>
- Robert M. Metcalfe, David R. Boggs: "Ethernet: Distributed Packet Switching for Local Computer Networks", Communications of the ACM, July 1976, <https://www.cs.cornell.edu/courses/cs414/2004fa/papers/ethernet/ethernet.htm>
- Amazon Builders' Library: "Timeouts, retries, and backoff with jitter", <https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter>
- RabbitMQ, "Reliability Guide", <https://www.rabbitmq.com/docs/4.3/reliability>
- Martin Fowler: "Two Hard Things", 14 July 2009, with later additions, <https://martinfowler.com/bliki/TwoHardThings.html>
- Go, package `time`, section "Monotonic Clocks", <https://pkg.go.dev/time>
- Leslie Lamport: "Time, Clocks, and the Ordering of Events in a Distributed System", Communications of the ACM, July 1978, <https://amturing.acm.org/p558-lamport.pdf>
- Leslie Lamport, comment on this paper, <https://www.microsoft.com/en-us/research/publication/time-clocks-ordering-events-distributed-system>
- Leslie Lamport, Robert Shostak, Marshall Pease: "The Byzantine Generals Problem", ACM Transactions on Programming Languages and Systems, July 1982, <https://www.andrew.cmu.edu/course/15-440-sp15/assets/READINGS/lamport1982.pdf>
- Miguel Castro, Barbara Liskov: "Practical Byzantine Fault Tolerance", Third Symposium on Operating Systems Design and Implementation (OSDI), February 1999, <https://pmg.csail.mit.edu/bft/castro99practical-abstract.html>
- Jeffrey Dean, Sanjay Ghemawat: "MapReduce: Simplified Data Processing on Large Clusters", OSDI 2004, <https://research.google/pubs/pub62/>
