# Operations: running and watching

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you learn about an outage before the users do, and find the cause in the records.
- **Prerequisites:** chapters @delivery and @debugging. Start with your state from chapter @delivery, with the practice server running and Aimee on it.
- **Why it matters:** Alone: you cannot watch all the time, so the service has to report to you. With AI: some faults in generated code and in answers show up only in operation.
- **Languages:** Go leads (`measure`, `trace`, `cmd/aimee-alarm`), Python for the analysis (`operations/report.py`), shell between the computers.
- **Aimee:** before: the state of chapter @delivery. After: it reports outages, rising cost and answers that get worse, and a deleted note does not come back with a copy. `measure/`, `trace/`, `cmd/aimee-alarm`, `operations/`, the jobs `numbers`, `copy`, `deleted` and `forget` of `aimeed`, migration 7, `docs/alarms.md`, `docs/deleting.md`, `docs/reviews/`, decision record 11. `parts/` holds the faulty copy, the full disk and the invented weeks and is not carried over.
- **Security Book:** `monitoring`: every rule needs an action, a low number of false alarms and a trial. `server-backup`: fetch and do not deliver, a second place that only accepts additions. `data-protection`: the deletion policy and the list of deleted identifiers. `responding`: causes and no culprits.
- **Provider:** none is named for the exercises. The telephone is `operations/phone.py`; ntfy is named as one possibility, from its documentation.
- **Box "Tested with":** Podman 5.7.0, podman-compose 1.5.0 on Ubuntu 26.04, all in containers. Not tried out: a real server, a real telephone, ntfy, Prometheus as a collector, macOS, Windows.

## Opening scene
Wiebke looks after Aimee for an animal shelter. On Friday, a volunteer mentions over cake that nobody could save a note since Monday. "We thought you knew." The page `/health` says that all is well. The section on the postmortem explains it, the summary returns to the shelter.

## Outline and content
- Nobody told me: how you learn about an outage
  The scene, why users are bad reporters, availability in hours.
  - Bring your Aimee up to date
    The migration is delivered alone, then the rest. Two keys with one word each.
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
- Exercise: break it, and bring it back

## Figures
- `alarm-path.svg`: the way from the fault to the human, how each station can fail, and the message in the morning. Caption: "Every station can fail, and then it is silent. So the alarm reports each morning that it works."

## Exercise
- Part A: how long until it rings? (30 minutes)
- Part B: the server is gone (40 minutes)
- Part C: somebody leaves (60 minutes)

## Take care
- Show no title or name of a note in a log line or a metric. A test checks it.
- `/health` stays read-only, because chapter @delivery decides with it whether to go back.
- Copies from before migration 7 know no random numbers and must be deleted.
- A deletion in the last minutes before a loss of the server is not on the list yet. Say so.
- This is no legal advice.
- On macOS, Go ignores `SSL_CERT_FILE`.

## New terms
observability (Beobachtbarkeit), metric (Messwert), trace (Trace), alert (Alarm), availability (Verfügbarkeit), recovery (Wiederherstellung), postmortem (Nachbetrachtung), deletion policy (Löschkonzept)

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
