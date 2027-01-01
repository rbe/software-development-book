# Operations: running and watching

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you learn about an outage before the users do, find the cause in the records, and can put the questions of famous failures to your own program.
- **Prerequisites:** chapters @delivery and @debugging. Start with your state from chapter @delivery, with the practice server running and Aimee on it. On Windows, go on in Ubuntu under WSL, as in chapter @cloud.
- **Why it matters:** Alone: you cannot watch all the time, so the service has to report to you. With AI: some faults in generated code and in answers show up only in operation.
- **Languages:** Go leads (`measure`, `trace`, `cmd/aimee-alarm`), Python for the analysis (`operations/report.py`), shell between the computers.
- **Aimee:** before: the state of chapter @delivery. After: it reports outages, rising cost and answers that get worse, and a deleted note does not come back with a copy. `measure/`, `trace/`, `cmd/aimee-alarm`, `operations/`, the jobs `numbers`, `copy`, `deleted` and `forget` of `aimeed`, migration 7, `docs/alarms.md`, `docs/deleting.md`, `docs/reviews/`, decision record 11. `parts/` holds the faulty copy, the full disk and the invented weeks and is not carried over.
- **Security Book:** `monitoring`: every rule needs an action, a low number of false alarms and a trial. `server-backup`: fetch and do not deliver, a second place that only accepts additions. `data-protection`: the deletion policy and the list of deleted identifiers. `responding`: causes and no culprits.
- **Provider:** none is named for the exercises. The telephone is `operations/phone.py`; ntfy is named as one possibility, from its documentation.
- **Box "Tested with":** Podman 5.7.0, podman-compose 1.5.0 on Ubuntu 26.04, all in containers. Not tried out: a real server, a real telephone, ntfy, Prometheus as a collector, macOS. On 1 January 2027, the tests also passed on Windows, in Ubuntu under WSL.

## Opening scene
Wiebke looks after Aimee for an animal shelter. On Friday, a volunteer mentions over cake that nobody could save a note since Monday. "We thought you knew." The page `/health` says that all is well. The section on the postmortem explains it, the summary returns to the shelter.

## Outline and content
- Nobody told me: how you learn about an outage
  The scene, why users are bad reporters, availability in hours.
  - Bring your Aimee up to date
    Commit, branch, the migration delivered alone, then copy the rest, look, and the table "What changed". Two keys with one word each.
- Logs, metrics and traces
  Three questions, three kinds of records. No names in the log. Numbers only through SSH. Observability.
- Alerts worth waking up for
  The figure: the way from the fault to the human.
  - Eight rules
    From outside and from inside. Each rule has a paragraph that says what to do.
  - Let it ring
    A stop of Aimee, measured. The sign of life in the morning.
- Backup, and the restore that proves it
  GitLab 2017.
  - Fetch it
    `VACUUM INTO`, the server has no key for the copies, each copy is tried out.
  - Bring it back
    `restore.sh`, how much may be lost and how long may it take.
- Personal data in backups and logs: a plan for deleting
  Copies are never changed and expire. Random numbers of deleted notes, kept by a trigger. The table of deadlines.
- Watch the cost and the answers
  The report by week, questions with known answers, what is not counted.
- Postmortem: learn from an outage
  The month of the shelter played in seconds, the review, why `/health` does not write.
- Famous failures, and what they have in common
  Six cases from the reports of their investigations, short, each with a question in bold for the reader's own program. Part D of the exercise uses the questions. At most about 1,700 words together. No sum of money without the name of whoever calculated it.
  - Therac-25: the locks that were taken out
  - Ariane 5: code that had always worked
  - Patriot: a tenth of a second, cut off
  - Mars Climate Orbiter: a number without a unit
  - Knight Capital: seven servers out of eight
  - CrowdStrike: everywhere at once
  - Expensive without a crash
    Pentium, the year 2000, the English health service, as a table.
  - Apollo 11: the computer that let go of the right things
    The counterpart that held: priorities, restart, Margaret Hamilton, with Hal Laning's design.
  - The same causes, again and again
    A table with the chapters that help, canary release, invariants checked in a second place.
- Exercise: break it, and bring it back

## Figures
- `alarm-path.svg`: the way from the fault to the human, how each station can fail, and the message in the morning. Caption: "Every station can fail, and then it is silent. So the alarm reports each morning that it works."

## Exercise
- Part A: how long until it rings? (30 minutes)
- Part B: the server is gone (40 minutes)
- Part C: somebody leaves (60 minutes)
- Part D: the bold questions (30 minutes): answer them for Aimee, each with the file or test that proves it. At the end, one note into the reader's own Aimee about what was surprising.

## Take care
- Show no title or name of a note in a log line or a metric. A test checks it.
- `/health` stays read-only, because chapter @delivery decides with it whether to go back.
- Copies from before migration 7 know no random numbers and must be deleted.
- A deletion in the last minutes before a loss of the server is not on the list yet. Say so.
- This is no legal advice.
- The cases are told in full only here. Other chapters point to them in one sentence.
- Patriot: the value was cut off to 24 bits. It was no rounding error of floating-point numbers, as is often written.
- On macOS, Go ignores `SSL_CERT_FILE`.

## New terms
observability (Beobachtbarkeit), metric (Messwert), trace (Trace), alert (Alarm), availability (Verfügbarkeit), recovery (Wiederherstellung), postmortem (Nachbetrachtung), deletion policy (Löschkonzept), canary release (Canary Release)

## Sources
- Prometheus documentation, "Overview", <https://prometheus.io/docs/introduction/overview/>, and "Exposition formats", <https://prometheus.io/docs/instrumenting/exposition_formats/>
- W3C, "Trace Context", Recommendation of 23 November 2021, <https://www.w3.org/TR/trace-context/>
- OpenTelemetry documentation, "Observability primer", <https://opentelemetry.io/docs/concepts/observability-primer>
- Rob Ewaschuk: "Monitoring Distributed Systems", chapter 6 of "Site Reliability Engineering", Google, <https://sre.google/sre-book/monitoring-distributed-systems/>
- ntfy documentation, "Publishing", <https://docs.ntfy.sh/publish>
- GitLab, "Postmortem of database outage of January 31", 10 February 2017, <https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/>
- SQLite, "VACUUM", <https://www.sqlite.org/lang_vacuum.html>
- European Data Protection Board, report on the right to erasure, coordinated enforcement of 2025, <https://www.edpb.europa.eu/system/files/2026-02/edpb_cef-report_2025_right-to-erasure_en.pdf>
- John Allspaw: "Blameless PostMortems and a Just Culture", 22 May 2012, <https://www.etsy.com/codeascraft/blameless-postmortems>
- Nancy G. Leveson, Clark S. Turner: "An Investigation of the Therac-25 Accidents", IEEE Computer, July 1993, <https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_1.html> and the following parts
- J. L. Lions and others: "Ariane 5: Flight 501 Failure", report by the inquiry board, 19 July 1996, <https://www-users.cse.umn.edu/~arnold/disasters/ariane5rep.html>
- United States General Accounting Office: "Patriot Missile Defense: Software Problem Led to System Failure at Dhahran, Saudi Arabia", February 1992, <https://www.gao.gov/assets/imtec-92-26.pdf>
- NASA: "Mars Climate Orbiter Mishap Investigation Board, Phase I Report", 10 November 1999, <https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf>
- United States Securities and Exchange Commission: order against Knight Capital Americas LLC, 16 October 2013, <https://contracts.justia.com/companies/kcg-holdings-inc-18985/contract/555902>; press release, <https://www.sec.gov/news/press-release/2013-222>
- CrowdStrike: "Channel File 291 Incident: Root Cause Analysis", 6 August 2024, <https://crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf>; for the times, "Preliminary Post Incident Review", <https://www.crowdstrike.com/en-us/blog/falcon-content-update-preliminary-post-incident-report/>
- Microsoft: "Helping our customers through the CrowdStrike outage", 20 July 2024, <https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/>
- Intel, annual report for 1994, <https://www.intel.com/content/www/us/en/history/history-1994-annual-report.html>; for the cause, Ken Shirriff: "Intel's $475 million error: the silicon behind the Pentium division bug", December 2024, <https://www.righto.com/2024/12/this-die-photo-of-pentium-shows.html>
- United States Department of Commerce: "The Economics of Y2K and the Impact on the United States", 17 November 1999, <https://2017-2021.commerce.gov/sites/default/files/migrated/reports/y2k_1.pdf>
- National Audit Office: "The National Programme for IT in the NHS: an update on the delivery of detailed care records systems", 18 May 2011, <https://www.nao.org.uk/wp-content/uploads/2011/05/1012888.pdf>
- Don Eyles: "Tales from the Lunar Module Guidance Computer", 2004, <https://klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004_z.htm>
- Computer History Museum: "2017 CHM Fellow Margaret Hamilton", <https://computerhistory.org/blog/2017-chm-fellow-margaret-hamilton/>; the letter, in Datamation of 1 March 1971, is quoted there
